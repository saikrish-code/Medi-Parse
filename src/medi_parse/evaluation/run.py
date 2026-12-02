"""Score every extractor on every condition and write results/."""

import json
import platform

import pymupdf

from medi_parse.config import DATA_DIR, FIELDS, RESULTS_DIR
from medi_parse.evaluation.corpus import Document, load_split
from medi_parse.evaluation.metrics import line_cer, matches, score
from medi_parse.evaluation.report import embed_in_readme, markdown_report
from medi_parse.extractors import EXTRACTORS, build_extractor
from medi_parse.extractors.base import run_extractor
from medi_parse.ocr.pdf import text_layer

# name -> (image folder, file type, folder holding the matching PDFs)
CONDITIONS = {
    "dev": ("dev", ".png", "dev"),
    "test_textlayer": ("test", ".pdf", "test"),
    "test_clean": ("test", ".png", "test"),
    "test_noisy": ("test_noisy", ".png", "test"),
    "unseen_clean": ("unseen", ".png", "unseen"),
    "unseen_noisy": ("unseen_noisy", ".png", "unseen"),
}


def _compact(text: str) -> str:
    return "".join(text.split()).lower()


def _page_text(document: Document) -> str:
    return " ".join(s.text for s in document.page.segments)


def _value_was_read(document: Document, field: str) -> bool | None:
    """Is the printed value present in the OCR text (ignoring spaces)?"""
    surface = document.truth["surface"].get(field)
    return None if surface is None else _compact(surface) in _compact(_page_text(document))


def ocr_quality(documents: list[Document], pdf_split: str) -> dict:
    """Line CER against the PDF text, and how many field values survive OCR."""
    edits = characters = 0
    read, confidences = [], []
    for document in documents:
        with pymupdf.open(DATA_DIR / pdf_split / f"{document.truth['id']}.pdf") as pdf:
            reference = [s.text for s in text_layer(pdf[0], 72)]
        doc_edits, doc_characters = line_cer(reference, _page_text(document))
        edits += doc_edits
        characters += doc_characters
        read += [_value_was_read(document, field) for field in document.truth["surface"]]
        confidences += [s.confidence for s in document.page.segments]
    return {
        "line_cer": edits / characters,
        "reference_characters": characters,
        "field_values_read_exactly": sum(read) / len(read),
        "field_values": len(read),
        "mean_confidence": sum(confidences) / len(confidences) if confidences else 0.0,
    }


def evaluate() -> None:
    RESULTS_DIR.mkdir(exist_ok=True)
    extractors = {name: build_extractor(name) for name in EXTRACTORS}
    metrics: dict = {"python": platform.python_version(), "conditions": {}}
    errors = []
    for condition, (folder, suffix, pdf_split) in CONDITIONS.items():
        documents = load_split(DATA_DIR / folder, suffix)
        entry: dict = {"documents": len(documents), "extractors": {}}
        entry["path_used"] = sorted({d.page.path_used for d in documents})
        if suffix == ".png":
            entry["ocr"] = ocr_quality(documents, pdf_split)
        gold = [d.truth["fields"] for d in documents]
        for name, extractor in extractors.items():
            results = [run_extractor(extractor, d.page) for d in documents]
            entry["extractors"][name] = score(gold, [r.fields for r in results])
            for document, result in zip(documents, results, strict=True):
                for field in FIELDS:
                    expected, got = document.truth["fields"][field], result.fields[field]
                    if not matches(field, expected, got):
                        errors.append({
                            "condition": condition, "extractor": name, "field": field,
                            "id": document.truth["id"], "layout": document.truth["layout"],
                            "gold": expected, "predicted": got,
                            "ocr_has_value": _value_was_read(document, field),
                            "image": document.source.with_suffix(".png")
                            .relative_to(DATA_DIR.parent).as_posix(),
                        })
        metrics["conditions"][condition] = entry
        print(f"evaluated {condition}", flush=True)
    (RESULTS_DIR / "metrics.json").write_text(json.dumps(metrics, indent=2), encoding="utf-8")
    (RESULTS_DIR / "errors.json").write_text(json.dumps(errors, indent=2), encoding="utf-8")
    table = markdown_report(metrics)
    (RESULTS_DIR / "results.md").write_text(table, encoding="utf-8")
    embed_in_readme(table)
    print(table)
