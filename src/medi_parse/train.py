"""Build token labels from ground-truth boxes, train, and pick C on the dev split."""

import json

from medi_parse.config import DATA_DIR, RESULTS_DIR
from medi_parse.evaluation.corpus import load_split
from medi_parse.evaluation.metrics import score
from medi_parse.extractors.base import run_extractor
from medi_parse.extractors.token_classifier import (
    OUTSIDE,
    Token,
    TokenClassifierExtractor,
    featurise,
    tokenise,
)

C_VALUES = (0.3, 1.0, 3.0, 10.0)


def _squash(text: str) -> str:
    return "".join(c for c in text.lower() if c.isalnum())


def label_token(token: Token, truth: dict) -> str:
    """A token gets a field label if it lies in that value's box and is part of the value."""
    segment, text = token.segment, _squash(token.text)
    # Estimate the token's horizontal centre from its character position.
    share = (token.start + token.end) / 2 / max(len(segment.text), 1)
    x = segment.x0 + share * (segment.x1 - segment.x0)
    for field, (x0, y0, x1, y1) in truth["boxes"].items():
        inside = x0 - 4 <= x <= x1 + 4 and y0 - 4 <= segment.cy <= y1 + 4
        if inside and text and text in _squash(truth["surface"][field]):
            return field
    return OUTSIDE


def train() -> None:
    features, labels = [], []
    for document in load_split(DATA_DIR / "train"):
        tokens = tokenise(document.page)
        features += featurise(document.page, tokens)
        labels += [label_token(token, document.truth) for token in tokens]
    print(f"training tokens: {len(labels)}")

    dev = load_split(DATA_DIR / "dev")
    trials, best = [], None
    for c in C_VALUES:
        model = TokenClassifierExtractor.train(features, labels, c)
        predictions = [run_extractor(model, d.page).fields for d in dev]
        macro = score([d.truth["fields"] for d in dev], predictions)["macro"]["f1"]
        print(f"C={c}: dev macro F1 = {macro:.4f}")
        trials.append({"C": c, "dev_macro_f1": macro})
        if best is None or macro > best[0]:
            best = (macro, c, model)
    best[2].save()
    print(f"saved model with C={best[1]}")
    RESULTS_DIR.mkdir(exist_ok=True)
    summary = {"training_tokens": len(labels), "chosen_C": best[1], "trials": trials}
    (RESULTS_DIR / "training.json").write_text(json.dumps(summary, indent=2), encoding="utf-8")
