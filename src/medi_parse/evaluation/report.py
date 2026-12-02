"""Render metrics.json as markdown tables and embed them in the README."""

import re
from pathlib import Path

from medi_parse.config import FIELDS, ROOT

MARKERS = re.compile(r"(<!-- results:start -->\n).*?(<!-- results:end -->)", re.DOTALL)


def embed_in_readme(table: str, readme: Path = ROOT / "README.md") -> None:
    text = readme.read_text(encoding="utf-8")
    updated = MARKERS.sub(lambda m: m.group(1) + table + m.group(2), text)
    readme.write_text(updated, encoding="utf-8", newline="\n")


def markdown_report(metrics: dict) -> str:
    conditions = metrics["conditions"]
    names = list(next(iter(conditions.values()))["extractors"])
    lines = ["### Macro-averaged scores", "",
             "| Condition | Docs | Extractor | Precision | Recall | F1 | Exact-match accuracy |",
             "|---|---|---|---|---|---|---|"]
    for condition, entry in conditions.items():
        for name in names:
            m = entry["extractors"][name]["macro"]
            lines.append(f"| {condition} | {entry['documents']} | {name} | {m['precision']:.3f} "
                         f"| {m['recall']:.3f} | {m['f1']:.3f} | {m['accuracy']:.3f} |")
    lines += ["", "### OCR quality", "",
              "| Condition | Line CER | Field values read exactly | Mean OCR confidence |",
              "|---|---|---|---|"]
    for condition, entry in conditions.items():
        if ocr := entry.get("ocr"):
            lines.append(f"| {condition} | {ocr['line_cer']:.4f} "
                         f"| {ocr['field_values_read_exactly']:.3f} | {ocr['mean_confidence']:.3f} |")
    for condition, entry in conditions.items():
        lines += ["", f"### Per field: {condition} (precision / recall / F1 / accuracy)", "",
                  "| Field | " + " | ".join(names) + " |",
                  "|---|" + "---|" * len(names)]
        for field in FIELDS:
            cells = []
            for name in names:
                f = entry["extractors"][name]["fields"][field]
                cells.append(f"{f['precision']:.3f} / {f['recall']:.3f} / "
                             f"{f['f1']:.3f} / {f['accuracy']:.3f}")
            lines.append(f"| {field} | " + " | ".join(cells) + " |")
    return "\n".join(lines) + "\n"
