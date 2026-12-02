"""Four page layouts. "compact" is never used for training or tuning."""

import random

from reportlab.lib.pagesizes import A5
from reportlab.pdfgen.canvas import Canvas

from medi_parse.data.fake import Invoice, money

PAGE_WIDTH, PAGE_HEIGHT = A5  # points
Box = tuple[float, float, float, float]


class Sheet:
    """Thin canvas wrapper using a top-left origin that records field boxes."""

    def __init__(self, canvas: Canvas, font: str, bold: str):
        self.canvas = canvas
        self.font = font
        self.bold = bold
        self.boxes: dict[str, Box] = {}
        self.texts: dict[str, str] = {}

    def text(self, x: float, y: float, value: str, size: float = 9, bold: bool = False,
             field: str | None = None, right: bool = False) -> float:
        """Draw text and return the x coordinate where it ends."""
        name = self.bold if bold else self.font
        width = self.canvas.stringWidth(value, name, size)
        left = x - width if right else x
        self.canvas.setFont(name, size)
        self.canvas.drawString(left, PAGE_HEIGHT - y, value)
        if field:
            self.boxes[field] = (left, y - size, left + width, y + size * 0.25)
            self.texts[field] = value
        return left + width

    def rule(self, y: float) -> None:
        self.canvas.line(30, PAGE_HEIGHT - y, PAGE_WIDTH - 30, PAGE_HEIGHT - y)

    def box(self, x: float, y: float, width: float, height: float) -> None:
        self.canvas.rect(x, PAGE_HEIGHT - y - height, width, height)


def _items(sheet: Sheet, invoice: Invoice, y: float) -> float:
    sheet.text(30, y, "Description", bold=True)
    sheet.text(390, y, "Amount", bold=True, right=True)
    sheet.rule(y + 5)
    for name, price in invoice.items:
        y += 18
        sheet.text(30, y, name)
        sheet.text(390, y, money(price), right=True)
    return y + 12


def _totals(sheet: Sheet, invoice: Invoice, y: float, labels: tuple[str, str, str],
            label_x: float = 220) -> None:
    subtotal_label, tax_label, total_label = labels
    rows = [(subtotal_label, invoice.subtotal, None)]
    if invoice.tax is not None:
        rows.append((tax_label, invoice.tax, "tax_amount"))
    rows.append((total_label, invoice.total, "total_amount"))
    for label, value, field in rows:
        y += 18
        sheet.text(label_x, y, label, bold=field == "total_amount")
        sheet.text(390, y, money(value), right=True, field=field)


def classic(sheet: Sheet, invoice: Invoice, rng: random.Random) -> None:
    """Provider as an unlabelled heading, "Label: value" lines."""
    sheet.text(30, 45, invoice.provider_name, size=15, bold=True, field="provider_name")
    sheet.text(30, 62, invoice.address, size=8)
    sheet.text(390, 62, rng.choice(("INVOICE", "TAX INVOICE", "BILL")), size=12, right=True)
    sheet.rule(75)
    rows = [
        (rng.choice(("Invoice No", "Invoice Number", "Bill No")), invoice.invoice_number,
         "invoice_number"),
        (rng.choice(("Date", "Invoice Date")), invoice.date_text, "invoice_date"),
        (rng.choice(("Patient Name", "Patient")), invoice.patient_name, "patient_name"),
        ("Date of Birth", invoice.birth_date_text, None),
        ("Due Date", invoice.due_date_text, None),
    ]
    y = 80
    for label, value, field in rows:
        y += 18
        end = sheet.text(30, y, f"{label}: ")
        sheet.text(end + 3, y, value, field=field)
    y = _items(sheet, invoice, y + 35)
    total_label = rng.choice(("Total", "Total Amount", "Grand Total"))
    _totals(sheet, invoice, y, ("Subtotal", rng.choice(("Tax", "GST", "Sales Tax")), total_label))


def two_column(sheet: Sheet, invoice: Invoice, rng: random.Random) -> None:
    """Labels in a left column, values in an aligned right column."""
    sheet.text(30, 40, rng.choice(("Medical Invoice", "Statement of Charges")), size=14, bold=True)
    sheet.rule(52)
    rows = [
        (rng.choice(("Provider", "Provider Name", "Hospital")), invoice.provider_name,
         "provider_name"),
        (rng.choice(("Patient", "Patient Name")), invoice.patient_name, "patient_name"),
        ("Policy No", invoice.policy_number, None),
        (rng.choice(("Invoice #", "Invoice No", "Reference No")), invoice.invoice_number,
         "invoice_number"),
        (rng.choice(("Invoice Date", "Billing Date")), invoice.date_text, "invoice_date"),
        ("Payment Due", invoice.due_date_text, None),
    ]
    y = 58
    for label, value, field in rows:
        y += 20
        sheet.text(30, y, label)
        sheet.text(165, y, value, field=field)
    y = _items(sheet, invoice, y + 35)
    total_label = rng.choice(("Total Due", "Amount Payable", "Total Amount"))
    _totals(sheet, invoice, y, ("Net Amount", rng.choice(("Tax Amount", "VAT", "GST")), total_label))


def claim_form(sheet: Sheet, invoice: Invoice, rng: random.Random) -> None:
    """Boxed claim form with each label above its value."""
    sheet.text(30, 40, "HEALTH INSURANCE CLAIM FORM", size=13, bold=True)
    cells = [
        (30, 55, "Patient Name", invoice.patient_name, "patient_name"),
        (215, 55, "Date of Birth", invoice.birth_date_text, None),
        (30, 100, "Provider Name", invoice.provider_name, "provider_name"),
        (215, 100, "Policy Number", invoice.policy_number, None),
        (30, 145, rng.choice(("Claim Number", "Invoice Number")), invoice.invoice_number,
         "invoice_number"),
        (215, 145, rng.choice(("Date of Issue", "Invoice Date")), invoice.date_text, "invoice_date"),
    ]
    for x, y, label, value, field in cells:
        sheet.box(x, y, 175, 38)
        sheet.text(x + 5, y + 12, label, size=7)
        sheet.text(x + 5, y + 29, value, size=10, field=field)
    y = _items(sheet, invoice, 215) + 15
    columns = [("Subtotal", invoice.subtotal, None, 30)]
    if invoice.tax is not None:
        columns.append((rng.choice(("Tax", "GST")), invoice.tax, "tax_amount", 155))
    total_label = rng.choice(("Total Claimed", "Total Amount"))
    columns.append((total_label, invoice.total, "total_amount", 280))
    for label, value, field, x in columns:
        sheet.box(x, y, 110, 38)
        sheet.text(x + 5, y + 12, label, size=7)
        sheet.text(x + 5, y + 29, money(value), size=10, field=field)


def compact(sheet: Sheet, invoice: Invoice, rng: random.Random) -> None:
    """Held-out layout: new label wording and positions."""
    sheet.text(390, 35, rng.choice(("Receipt", "Account Summary")), size=14, bold=True, right=True)
    sheet.text(30, 60, "Ref:")
    sheet.text(58, 60, invoice.invoice_number, field="invoice_number")
    sheet.text(240, 60, "Issued:")
    sheet.text(285, 60, invoice.date_text, field="invoice_date")
    sheet.text(30, 85, "Billed To")
    sheet.text(30, 99, invoice.patient_name, size=11, field="patient_name")
    y = _items(sheet, invoice, 140)
    _totals(sheet, invoice, y, ("Charges", "Levy", "Balance Due"), label_x=200)
    sheet.rule(520)
    sheet.text(30, 540, "Services rendered by")
    sheet.text(30, 556, invoice.provider_name, size=11, bold=True, field="provider_name")
    sheet.text(30, 570, invoice.address, size=8)


LAYOUTS = {"classic": classic, "two_column": two_column, "claim_form": claim_form,
           "compact": compact}
TRAIN_LAYOUTS = ("classic", "two_column", "claim_form")
UNSEEN_LAYOUT = "compact"
