"""Data types shared by OCR engines and extractors."""

from dataclasses import dataclass, field


@dataclass(frozen=True)
class Segment:
    """One piece of text on the page (a word group or short line)."""

    text: str
    x0: float
    y0: float
    x1: float
    y1: float
    confidence: float = 1.0

    @property
    def height(self) -> float:
        return self.y1 - self.y0

    @property
    def cy(self) -> float:
        return (self.y0 + self.y1) / 2


@dataclass
class Page:
    """All text found in a document, plus the page size in pixels."""

    segments: list[Segment]
    width: float
    height: float
    path_used: str = "ocr"  # "ocr" or "text_layer"


@dataclass
class Prediction:
    """A raw value picked by an extractor, before normalisation."""

    raw: str
    confidence: float


@dataclass
class Extraction:
    """Normalised fields, confidences and validation flags for one document."""

    fields: dict[str, str | float | None]
    confidences: dict[str, float]
    flags: list[str] = field(default_factory=list)
