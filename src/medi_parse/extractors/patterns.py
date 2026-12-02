"""Label wording and value patterns shared by the extractors.

Written from the train/dev layouts only, never the held-out layout.
Spaces are optional everywhere because OCR often drops them.
"""

import re

LABELS = {
    "patient_name": r"patient\s*name|patient",
    "provider_name": r"provider\s*name|provider|hospital",
    "invoice_number": r"(?:invoice|bill|claim|reference)\s*(?:number|no\.?|#)",
    "invoice_date": r"invoice\s*date|billing\s*date|date\s*of\s*issue|date(?!\s*of)",
    "total_amount": r"grand\s*total|total\s*(?:amount|due|claimed)|amount\s*payable|total",
    "tax_amount": r"(?:sales\s*)?tax\s*amount|sales\s*tax|tax(?!\s*invoice)|gst|vat",
}

MONEY = r"[$₹€£]?\s?\d{1,3}(?:[.,]?\d{3})*[.,]\d{2}"
DATE = (r"\d{4}-\d{2}-\d{2}|\d{2}[/-]\d{2}[/-]\d{4}|\d{1,2}\s*[A-Za-z]{3,9}\s*\d{4}"
        r"|[A-Za-z]{3,9}\s*\d{1,2}[,.]?\s*\d{4}")
NAME = r"[A-Z][A-Za-z.'\- ]{2,}"
NUMBER = r"(?=[A-Za-z/\-]*\d)[A-Z0-9][A-Za-z0-9/\-]{3,}"

VALUES = {
    "patient_name": NAME,
    "provider_name": NAME,
    "invoice_number": NUMBER,
    "invoice_date": DATE,
    "total_amount": MONEY,
    "tax_amount": MONEY,
}

PROVIDER_WORDS = (r"(?i)medical\s*center|clinic|hospital|health\s*partners|diagnostics"
                  r"|practice|dental\s*care|physio")


def label_regex(field: str) -> re.Pattern[str]:
    """A label at the start of a segment (so "Subtotal" is not "Total")."""
    return re.compile(rf"(?i)^\s*(?:{LABELS[field]})(?![A-Za-z])\s*[:\-]?\s*")
