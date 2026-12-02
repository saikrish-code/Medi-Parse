"""Turn an image or PDF into a Page of text segments."""

import io
from dataclasses import replace

import pymupdf
from PIL import Image

from medi_parse.config import DPI
from medi_parse.ocr.base import OCREngine
from medi_parse.ocr.pdf import has_text_layer, render_page, text_layer
from medi_parse.schema import Page, Segment

MAX_PAGES = 5
MAX_PIXELS = 40_000_000


class DocumentError(ValueError):
    """The input is not a readable image or PDF."""


def load_document(content: bytes, engine: OCREngine, dpi: int = DPI,
                  use_text_layer: bool = True) -> Page:
    if content[:5] == b"%PDF-":
        return _load_pdf(content, engine, dpi, use_text_layer)
    try:
        image = Image.open(io.BytesIO(content))
        if image.width * image.height > MAX_PIXELS:
            raise DocumentError("image is too large")
        image.load()
    except (OSError, Image.DecompressionBombError) as error:
        raise DocumentError("file is not a readable image or PDF") from error
    return Page(engine.read(image), image.width, image.height, "ocr")


def _load_pdf(content: bytes, engine: OCREngine, dpi: int, use_text_layer: bool) -> Page:
    """Pages are stacked vertically so extractors see one long page."""
    segments: list[Segment] = []
    width, height = 0.0, 0.0
    paths = set()
    try:
        with pymupdf.open(stream=content, filetype="pdf") as document:
            for page in list(document)[:MAX_PAGES]:
                if page.rect.width * page.rect.height * (dpi / 72) ** 2 > MAX_PIXELS:
                    raise DocumentError("PDF page is too large")
                found = text_layer(page, dpi) if use_text_layer else []
                if has_text_layer(found):
                    paths.add("text_layer")
                else:
                    found = engine.read(render_page(page, dpi))
                    paths.add("ocr")
                segments += [replace(s, y0=s.y0 + height, y1=s.y1 + height) for s in found]
                width = max(width, page.rect.width * dpi / 72)
                height += page.rect.height * dpi / 72
    except (pymupdf.FileDataError, RuntimeError) as error:
        raise DocumentError("could not read PDF") from error
    if not paths:
        raise DocumentError("PDF has no pages")
    return Page(segments, width, height, "+".join(sorted(paths)))
