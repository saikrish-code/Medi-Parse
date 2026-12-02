"""Error analysis: false positives, false negatives and the main failure modes."""

import json
from collections import Counter, defaultdict

from PIL import Image

from medi_parse.config import RESULTS_DIR, ROOT

TOP_MODES = 8


def failure_mode(error: dict) -> str:
    if error["gold"] is None:
        return "false alarm (field is absent)"
    if error["ocr_has_value"] is False:
        return "OCR misread the value"
    if error["predicted"] is None:
        return "value read correctly but nothing extracted"
    return "value read correctly but wrong text picked"


def kind(error: dict) -> str:
    """A wrong value is both a false positive and a false negative."""
    if error["gold"] is None:
        return "FP"
    return "FN" if error["predicted"] is None else "FP+FN"


def analyse() -> None:
    errors = json.loads((RESULTS_DIR / "errors.json").read_text(encoding="utf-8"))
    errors = [e for e in errors if e["condition"] != "dev"]
    by_run: dict[tuple, Counter] = defaultdict(Counter)
    modes: dict[tuple, list] = defaultdict(list)
    for error in errors:
        mode = failure_mode(error)
        by_run[(error["condition"], error["extractor"])][mode] += 1
        modes[(error["extractor"], error["field"], mode)].append(error)

    lines = ["# Error analysis", "", "## Failure modes by condition and extractor", "",
             "| Condition | Extractor | Failure mode | Count |", "|---|---|---|---|"]
    for (condition, extractor), counts in sorted(by_run.items()):
        for mode, count in counts.most_common():
            lines.append(f"| {condition} | {extractor} | {mode} | {count} |")

    examples = RESULTS_DIR / "examples"
    examples.mkdir(exist_ok=True)
    for old in examples.glob("*.png"):
        old.unlink()
    lines += ["", f"## Top {TOP_MODES} failure modes", ""]
    ranked = sorted(modes.items(), key=lambda item: -len(item[1]))[:TOP_MODES]
    for rank, ((extractor, field, mode), group) in enumerate(ranked, 1):
        example = group[0]
        name = f"mode{rank}_{example['condition']}_{example['id']}.png"
        with Image.open(ROOT / example["image"]) as image:
            image.thumbnail((700, 1000))
            image.save(examples / name)
        lines += [f"### {rank}. {extractor} / {field}: {mode} ({len(group)} errors)", "",
                  f"Example `{example['id']}` ({example['condition']}, layout {example['layout']}): "
                  f"gold `{example['gold']}`, predicted `{example['predicted']}`.", "",
                  f"![example](examples/{name})", ""]

    summary = "\n".join(lines)
    lines += ["## All false positives and false negatives", "",
              "| Type | Condition | Extractor | Document | Field | Gold | Predicted |",
              "|---|---|---|---|---|---|---|"]
    for e in errors:
        lines.append(f"| {kind(e)} | {e['condition']} | {e['extractor']} | {e['id']} "
                     f"| {e['field']} | {e['gold']} | {e['predicted']} |")
    (RESULTS_DIR / "error_analysis.md").write_text("\n".join(lines) + "\n", encoding="utf-8")
    print(summary)
