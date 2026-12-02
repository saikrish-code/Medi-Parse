"""Load a data split, running OCR once per file and caching the result."""

import json
from dataclasses import asdict, dataclass
from functools import lru_cache
from pathlib import Path

from medi_parse.ocr.loader import load_document
from medi_parse.ocr.rapid import RapidOCREngine
from medi_parse.schema import Page, Segment


@dataclass
class Document:
    truth: dict
    page: Page
    source: Path


@lru_cache
def _engine() -> RapidOCREngine:
    return RapidOCREngine()


def _read_page(source: Path) -> Page:
    cache = source.with_name(source.name + ".cache.json")
    if cache.exists():
        saved = json.loads(cache.read_text(encoding="utf-8"))
        saved["segments"] = [Segment(**s) for s in saved["segments"]]
        return Page(**saved)
    page = load_document(source.read_bytes(), _engine())
    cache.write_text(json.dumps(asdict(page)), encoding="utf-8")
    return page


def load_split(folder: Path, suffix: str = ".png") -> list[Document]:
    """suffix=".png" goes through OCR; ".pdf" takes the text-layer fast path."""
    if not folder.exists():
        raise FileNotFoundError(f"{folder} not found. Run: python -m medi_parse data")
    documents = []
    for truth_path in sorted(folder.glob("*.json")):
        if truth_path.name.endswith(".cache.json"):
            continue
        source = truth_path.with_suffix(suffix)
        truth = json.loads(truth_path.read_text(encoding="utf-8"))
        documents.append(Document(truth, _read_page(source), source))
    return documents
