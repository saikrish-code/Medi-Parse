"""PDF handling with PyMuPDF: rendering and the text-layer fast path."""

import pymupdf
from PIL import Image

from medi_parse.schema import Segment

MIN_TEXT_CHARS = 20  # fewer than this and we treat the PDF as a scan


def render_page(page: pymupdf.Page, dpi: int) -> Image.Image:
    pixmap = page.get_pixmap(dpi=dpi, alpha=False)
    return Image.frombytes("RGB", (pixmap.width, pixmap.height), pixmap.samples)


def text_layer(page: pymupdf.Page, dpi: int) -> list[Segment]:
    """Read text lines and boxes directly, scaled to the same pixels as a render."""
    scale = dpi / 72
    segments = []
    for block in page.get_text("dict")["blocks"]:
        for line in block.get("lines", []):
            text = "".join(span["text"] for span in line["spans"]).strip()
            if text:
                x0, y0, x1, y1 = (value * scale for value in line["bbox"])
                segments.append(Segment(text, x0, y0, x1, y1, 1.0))
    return segments


def has_text_layer(segments: list[Segment]) -> bool:
    return sum(len(segment.text) for segment in segments) >= MIN_TEXT_CHARS
