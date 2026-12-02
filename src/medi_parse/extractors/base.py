"""Extractor interface and the shared post-processing step."""

from typing import Protocol

from medi_parse.config import FIELDS
from medi_parse.normalise import NORMALISERS, validate
from medi_parse.schema import Extraction, Page, Prediction


class Extractor(Protocol):
    def extract(self, page: Page) -> dict[str, Prediction]:
        """Return raw predictions for the fields that were found."""
        ...


def run_extractor(extractor: Extractor, page: Page) -> Extraction:
    predictions = extractor.extract(page)
    fields, confidences = {}, {}
    for name in FIELDS:
        prediction = predictions.get(name)
        value = NORMALISERS[name](prediction.raw) if prediction else None
        fields[name] = value
        confidences[name] = round(prediction.confidence, 4) if value is not None else 0.0
    return Extraction(fields, confidences, validate(fields))
