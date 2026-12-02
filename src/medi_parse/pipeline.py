"""File bytes in, validated fields out."""

from medi_parse.extractors.base import Extractor, run_extractor
from medi_parse.ocr.base import OCREngine
from medi_parse.ocr.loader import load_document
from medi_parse.schema import Extraction


def process(content: bytes, engine: OCREngine, extractor: Extractor,
            use_text_layer: bool = True) -> tuple[Extraction, str]:
    page = load_document(content, engine, use_text_layer=use_text_layer)
    return run_extractor(extractor, page), page.path_used
