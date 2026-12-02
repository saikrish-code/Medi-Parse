"""Baseline: keyword + regex on plain text rows, with no use of positions inside a row."""

import re

from medi_parse.config import FIELDS
from medi_parse.extractors.patterns import LABELS, PROVIDER_WORDS, VALUES
from medi_parse.lines import group_rows, row_text
from medi_parse.schema import Page, Prediction


class RegexExtractor:
    def extract(self, page: Page) -> dict[str, Prediction]:
        rows = [(row_text(row), min(s.confidence for s in row)) for row in group_rows(page.segments)]
        found = {}
        for field in FIELDS:
            # (?<![A-Za-z]) stops "total" matching inside "Subtotal".
            pattern = re.compile(
                rf"(?<![A-Za-z])(?i:{LABELS[field]})(?![A-Za-z])\s*[:\-]?\s*({VALUES[field]})"
            )
            for text, confidence in rows:
                if match := pattern.search(text):
                    found[field] = Prediction(match.group(1).split("  ")[0], confidence)
                    break
        if "provider_name" not in found:
            for text, confidence in rows:
                if re.search(PROVIDER_WORDS, text):
                    found["provider_name"] = Prediction(text.split("  ")[0], confidence)
                    break
        return found
