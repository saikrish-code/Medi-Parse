"""Field-level precision / recall / F1 / accuracy, and character error rate."""

import re

from medi_parse.config import FIELDS


def squash(text: str) -> str:
    return re.sub(r"[^a-z0-9]", "", str(text).lower())


def matches(field: str, gold, predicted) -> bool:
    """Compare normalised values. Names and IDs ignore case, spaces and punctuation."""
    if gold is None or predicted is None:
        return gold is None and predicted is None
    if field.endswith("_amount"):
        return abs(float(gold) - float(predicted)) < 0.005
    if field == "invoice_date":
        return gold == predicted
    return squash(gold) == squash(predicted)


def _ratio(top: float, bottom: float) -> float:
    return top / bottom if bottom else 0.0


def score(gold: list[dict], predicted: list[dict]) -> dict:
    """A wrong value counts as both a false positive and a false negative."""
    per_field = {}
    for field in FIELDS:
        tp = fp = fn = correct = 0
        for truth, guess in zip(gold, predicted, strict=True):
            expected, got = truth.get(field), guess.get(field)
            right = matches(field, expected, got)
            correct += right
            tp += right and expected is not None
            fp += got is not None and not right
            fn += expected is not None and not right
        precision, recall = _ratio(tp, tp + fp), _ratio(tp, tp + fn)
        per_field[field] = {
            "tp": tp, "fp": fp, "fn": fn,
            "precision": precision,
            "recall": recall,
            "f1": _ratio(2 * precision * recall, precision + recall),
            "accuracy": _ratio(correct, len(gold)),
        }
    macro = {key: sum(f[key] for f in per_field.values()) / len(FIELDS)
             for key in ("precision", "recall", "f1", "accuracy")}
    return {"documents": len(gold), "fields": per_field, "macro": macro}


def substring_distance(needle: str, haystack: str) -> int:
    """Fewest edits that turn `needle` into some substring of `haystack`."""
    previous = [0] * (len(haystack) + 1)  # a match may start anywhere
    for i, a in enumerate(needle, 1):
        current = [i]
        for j, b in enumerate(haystack, 1):
            current.append(min(previous[j] + 1, current[j - 1] + 1, previous[j - 1] + (a != b)))
        previous = current
    return min(previous)  # and end anywhere


def line_cer(reference_lines: list[str], hypothesis: str) -> tuple[int, int]:
    """Return (edits, reference characters), matching each reference line on its own.

    Ignores whitespace and reading order. It does not count extra text that the
    OCR invented elsewhere on the page.
    """
    compact = "".join(hypothesis.split())
    lines = ["".join(line.split()) for line in reference_lines]
    return sum(substring_distance(line, compact) for line in lines), sum(map(len, lines))
