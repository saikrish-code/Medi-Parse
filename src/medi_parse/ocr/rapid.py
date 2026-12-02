"""RapidOCR (PaddleOCR models on ONNX Runtime, bundled in the pip wheel)."""

import unicodedata

import numpy as np
from PIL import Image
from rapidocr_onnxruntime import RapidOCR

from medi_parse.schema import Segment


class RapidOCREngine:
    def __init__(self) -> None:
        self._engine = RapidOCR()

    def read(self, image: Image.Image) -> list[Segment]:
        bgr = np.asarray(image.convert("RGB"))[:, :, ::-1]
        results, _ = self._engine(bgr)
        segments = []
        for corners, text, score in results or []:
            xs = [point[0] for point in corners]
            ys = [point[1] for point in corners]
            # The recognition model sometimes emits full-width punctuation (U+FF0C etc).
            text = unicodedata.normalize("NFKC", text)
            segments.append(Segment(text, min(xs), min(ys), max(xs), max(ys), float(score)))
        return segments
