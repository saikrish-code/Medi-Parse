"""ML extractor: logistic regression that labels each token with a field name or "O".

Features are readable on purpose: the token's shape, the words around it
(in its segment, to its left, above it) and where it sits on the page.
"""

import re
from dataclasses import dataclass
from pathlib import Path

import joblib
from sklearn.feature_extraction import DictVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.pipeline import Pipeline, make_pipeline

from medi_parse.config import MODEL_PATH, SEED
from medi_parse.extractors.patterns import DATE, MONEY, NUMBER, PROVIDER_WORDS
from medi_parse.schema import Page, Prediction, Segment

OUTSIDE = "O"


@dataclass
class Token:
    text: str
    segment: Segment
    segment_index: int
    start: int  # character offsets inside the segment text
    end: int


def tokenise(page: Page) -> list[Token]:
    """Split on spaces and after colons ("InvoiceNo:INV-1" becomes two tokens)."""
    tokens = []
    for index, segment in enumerate(page.segments):
        for match in re.finditer(r"[^\s:]+:?|:", segment.text):
            tokens.append(Token(match.group(), segment, index, match.start(), match.end()))
    return tokens


def _words(text: str) -> list[str]:
    return re.findall(r"[a-z#]+", text.lower())


def _shape(text: str) -> str:
    """"INV-2024" -> "A-9": character classes with repeats collapsed."""
    classes = re.sub(r"\d", "9", re.sub(r"[a-z]", "a", re.sub(r"[A-Z]", "A", text)))
    return re.sub(r"(.)\1+", r"\1", classes)


def _left_text(segment: Segment, segments: list[Segment]) -> str:
    options = [s for s in segments
               if s is not segment and s.x1 <= segment.x0 + segment.height
               and abs(s.cy - segment.cy) < 0.7 * segment.height]
    return max(options, key=lambda s: s.x1).text if options else ""


def _above_text(segment: Segment, segments: list[Segment]) -> str:
    options = [s for s in segments
               if 0.5 * segment.height < segment.cy - s.cy < 3 * segment.height
               and abs(s.x0 - segment.x0) < 2 * segment.height]
    return max(options, key=lambda s: s.cy).text if options else ""


def featurise(page: Page, tokens: list[Token]) -> list[dict]:
    rows = []
    for token in tokens:
        segment, text = token.segment, token.text
        before = segment.text[:token.start]
        features: dict = {
            "shape": _shape(text),
            "is_money": bool(re.fullmatch(MONEY, text)),
            "is_date": bool(re.fullmatch(DATE, text)),
            "is_number_like": bool(re.fullmatch(NUMBER, text)),
            "has_digit": any(c.isdigit() for c in text),
            "capitalised": text[:1].isupper(),
            "provider_word_in_segment": bool(re.search(PROVIDER_WORDS, segment.text)),
            "x": segment.x0 / page.width,
            "y": segment.cy / page.height,
            "relative_height": 50 * segment.height / page.height,
            "position_in_segment": min(len(before.split()), 4),
        }
        contexts = {
            "own": text,
            "before": before,
            "left": _left_text(segment, page.segments),
            "above": _above_text(segment, page.segments),
        }
        for name, value in contexts.items():
            for word in _words(value):
                features[f"{name}={word}"] = 1
        rows.append(features)
    return rows


class TokenClassifierExtractor:
    def __init__(self, model: Pipeline):
        self.model = model

    @classmethod
    def train(cls, features: list[dict], labels: list[str], c: float) -> "TokenClassifierExtractor":
        model = make_pipeline(
            DictVectorizer(),
            LogisticRegression(C=c, max_iter=3000, random_state=SEED),
        )
        model.fit(features, labels)
        return cls(model)

    @classmethod
    def load(cls, path: Path = MODEL_PATH) -> "TokenClassifierExtractor":
        # joblib files are pickles: only load models you trained yourself.
        if not path.exists():
            raise FileNotFoundError(f"{path} not found. Run: python -m medi_parse train")
        return cls(joblib.load(path))

    def save(self, path: Path = MODEL_PATH) -> None:
        path.parent.mkdir(parents=True, exist_ok=True)
        joblib.dump(self.model, path, compress=3)

    def extract(self, page: Page) -> dict[str, Prediction]:
        """Merge neighbouring tokens with the same label, keep the most confident span."""
        tokens = tokenise(page)
        if not tokens:
            return {}
        probabilities = self.model.predict_proba(featurise(page, tokens))
        spans: list[tuple[str, list[Token], list[float]]] = []
        for token, row in zip(tokens, probabilities, strict=True):
            label = str(self.model.classes_[row.argmax()])
            if label == OUTSIDE:
                continue
            last = spans[-1] if spans else None
            if last and last[0] == label and last[1][-1].segment_index == token.segment_index:
                last[1].append(token)
                last[2].append(float(row.max()))
            else:
                spans.append((label, [token], [float(row.max())]))
        found: dict[str, Prediction] = {}
        for label, members, scores in spans:
            segment = members[0].segment
            raw = segment.text[members[0].start:members[-1].end]
            confidence = sum(scores) / len(scores) * segment.confidence
            if label not in found or confidence > found[label].confidence:
                found[label] = Prediction(raw, confidence)
        return found
