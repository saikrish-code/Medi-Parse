"""Layout-aware rules: find a label box, then look inside it, right of it, then below it."""

import re

from medi_parse.config import FIELDS
from medi_parse.extractors.patterns import PROVIDER_WORDS, VALUES, label_regex
from medi_parse.schema import Page, Prediction, Segment

# Neighbouring captions that would otherwise pass the name pattern.
OTHER_LABEL = re.compile(r"(?i)^\s*(?:date\s*of|policy\s*(?:number|no))")


def right_of(label: Segment, segments: list[Segment]) -> list[Segment]:
    """The nearest segment to the right on the same row."""
    same_row = [s for s in segments
                if s is not label and s.x0 >= label.x1 - label.height
                and abs(s.cy - label.cy) < 0.7 * label.height]
    return sorted(same_row, key=lambda s: s.x0)[:1]


def below(label: Segment, segments: list[Segment]) -> list[Segment]:
    """The nearest left-aligned segment underneath."""
    under = [s for s in segments
             if 0.5 * label.height < s.cy - label.cy < 3 * label.height
             and abs(s.x0 - label.x0) < 2 * label.height]
    return sorted(under, key=lambda s: s.cy)[:1]


class LayoutExtractor:
    def extract(self, page: Page) -> dict[str, Prediction]:
        found = {}
        for field in FIELDS:
            if prediction := self._find(field, page.segments):
                found[field] = prediction
        if "provider_name" not in found and (heading := self._heading(page)):
            found["provider_name"] = heading
        return found

    def _find(self, field: str, segments: list[Segment]) -> Prediction | None:
        label_pattern = label_regex(field)
        value_pattern = re.compile(rf"^\s*({VALUES[field]})\s*$")
        for label in sorted(segments, key=lambda s: (s.cy, s.x0)):
            match = label_pattern.match(label.text)
            if not match:
                continue
            rest = label.text[match.end():]
            if rest:  # the value shares a box with its label
                if value := value_pattern.match(rest):
                    return Prediction(value.group(1), label.confidence)
                continue
            for candidate in right_of(label, segments) + below(label, segments):
                if OTHER_LABEL.match(candidate.text):
                    continue
                if value := value_pattern.match(candidate.text):
                    return Prediction(value.group(1), min(label.confidence, candidate.confidence))
        return None

    def _heading(self, page: Page) -> Prediction | None:
        """An unlabelled provider: the tallest segment that looks like one."""
        candidates = [s for s in page.segments if re.search(PROVIDER_WORDS, s.text)]
        if not candidates:
            return None
        best = max(candidates, key=lambda s: s.height)
        return Prediction(best.text, best.confidence)
