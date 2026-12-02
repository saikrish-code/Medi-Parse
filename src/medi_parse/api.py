"""FastAPI service. MEDI_PARSE_EXTRACTOR selects the default: regex, layout or ml."""

import os
from functools import lru_cache

from fastapi import FastAPI, HTTPException, UploadFile

from medi_parse.extractors import EXTRACTORS, build_extractor
from medi_parse.extractors.base import Extractor
from medi_parse.ocr.loader import DocumentError
from medi_parse.ocr.rapid import RapidOCREngine
from medi_parse.pipeline import process

MAX_BYTES = 10 * 1024 * 1024
DEFAULT_EXTRACTOR = os.getenv("MEDI_PARSE_EXTRACTOR", "ml")

app = FastAPI(title="Medi-Parse")


@lru_cache
def get_engine() -> RapidOCREngine:
    return RapidOCREngine()


@lru_cache
def get_extractor(name: str) -> Extractor:
    return build_extractor(name)


@app.get("/health")
def health() -> dict:
    return {"status": "ok", "default_extractor": DEFAULT_EXTRACTOR}


@app.post("/extract")
def extract(file: UploadFile, extractor: str = DEFAULT_EXTRACTOR,
            use_text_layer: bool = True) -> dict:
    if extractor not in EXTRACTORS:
        raise HTTPException(422, f"extractor must be one of {sorted(EXTRACTORS)}")
    content = file.file.read(MAX_BYTES + 1)
    if len(content) > MAX_BYTES:
        raise HTTPException(413, "file is larger than 10 MB")
    try:
        result, path_used = process(content, get_engine(), get_extractor(extractor), use_text_layer)
    except DocumentError as error:
        raise HTTPException(400, str(error)) from error
    return {
        "fields": result.fields,
        "confidences": result.confidences,
        "ocr_path": path_used,
        "extractor": extractor,
        "flags": result.flags,
    }
