"""Swappable extractors. Each takes a Page and returns raw field predictions."""

from medi_parse.extractors.base import Extractor
from medi_parse.extractors.layout_rules import LayoutExtractor
from medi_parse.extractors.regex_rules import RegexExtractor
from medi_parse.extractors.token_classifier import TokenClassifierExtractor

EXTRACTORS = {
    "regex": RegexExtractor,
    "layout": LayoutExtractor,
    "ml": TokenClassifierExtractor.load,
}


def build_extractor(name: str) -> Extractor:
    return EXTRACTORS[name]()
