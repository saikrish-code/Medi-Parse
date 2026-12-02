"""The interface every OCR engine implements."""

from typing import Protocol

from PIL import Image

from medi_parse.schema import Segment


class OCREngine(Protocol):
    def read(self, image: Image.Image) -> list[Segment]:
        """Return the text segments found in the image."""
        ...
