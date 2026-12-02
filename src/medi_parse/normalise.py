"""Turn raw strings into canonical values, and flag impossible ones."""

import re
from datetime import date, datetime

# Day-first for numeric dates. US month-first input would be read wrongly.
DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d-%m-%Y", "%d%b%Y", "%B%d%Y", "%b%d%Y", "%d%B%Y")


def normalise_date(raw: str) -> str | None:
    compact = re.sub(r"[\s,.]", "", raw)  # OCR often drops or adds spaces
    for date_format in DATE_FORMATS:
        try:
            return datetime.strptime(compact, date_format).date().isoformat()
        except ValueError:
            continue
    return None


def normalise_amount(raw: str) -> float | None:
    text = re.sub(r"(?i)usd|inr|rs\.?|[$₹€£\s]", "", raw)
    # Accept 1,234.50 and also OCR confusions between "," and "." as separators.
    if not re.fullmatch(r"-?\d{1,3}(?:[.,]?\d{3})*[.,]\d{2}|-?\d+", text):
        return None
    if re.search(r"[.,]\d{2}$", text):
        whole, cents = text[:-3], text[-2:]
        return float(re.sub(r"[.,]", "", whole) + "." + cents)
    return float(text)


def normalise_name(raw: str) -> str | None:
    text = raw.strip(" :;.,-|")
    text = re.sub(r"(?<=[a-z]{2})(?=[A-Z])", " ", text)  # "JordanBlake" -> "Jordan Blake"
    text = re.sub(r"\s+", " ", text)
    return text if len(text) > 2 and any(c.isalpha() for c in text) else None


def normalise_invoice_number(raw: str) -> str | None:
    text = re.sub(r"\s", "", raw).strip(":;.,#|").upper()
    return text if len(text) >= 4 and any(c.isdigit() for c in text) else None


NORMALISERS = {
    "patient_name": normalise_name,
    "provider_name": normalise_name,
    "invoice_number": normalise_invoice_number,
    "invoice_date": normalise_date,
    "total_amount": normalise_amount,
    "tax_amount": normalise_amount,
}


def validate(fields: dict, today: date | None = None) -> list[str]:
    today = today or date.today()
    flags = [f"missing_{name}" for name, value in fields.items()
             if value is None and name != "tax_amount"]
    total, tax = fields.get("total_amount"), fields.get("tax_amount")
    if total is not None and total <= 0:
        flags.append("non_positive_total")
    if tax is not None and tax < 0:
        flags.append("negative_tax")
    if total is not None and tax is not None:
        if total < tax:
            flags.append("total_less_than_tax")
        elif tax > 0.5 * total:
            flags.append("tax_over_half_of_total")
    if fields.get("invoice_date"):
        issued = date.fromisoformat(fields["invoice_date"])
        if issued > today:
            flags.append("date_in_future")
        if issued.year < 2000:
            flags.append("date_before_2000")
    return flags
