"""Fake invoice contents. All names and numbers are invented."""

import random
from dataclasses import dataclass
from datetime import date, timedelta

from faker import Faker

PROVIDER_SUFFIXES = (
    "Medical Center", "Clinic", "Hospital", "Health Partners", "Diagnostics",
    "Family Practice", "Dental Care", "Physiotherapy",
)
SERVICES = (
    "Consultation", "Blood panel", "X-ray imaging", "Physiotherapy session",
    "Vaccination", "Dental cleaning", "MRI scan", "Wound dressing", "ECG test",
)
DATE_FORMATS = ("%Y-%m-%d", "%d/%m/%Y", "%d %b %Y", "%B %d, %Y", "%d-%m-%Y")


@dataclass
class Invoice:
    patient_name: str
    provider_name: str
    address: str
    invoice_number: str
    invoice_date: date
    date_text: str
    birth_date_text: str
    due_date_text: str
    policy_number: str
    items: list[tuple[str, float]]
    subtotal: float
    tax: float | None
    total: float


def money(value: float) -> str:
    return f"${value:,.2f}"


def make_invoice(rng: random.Random, faker: Faker) -> Invoice:
    issued = date(2022, 1, 1) + timedelta(days=rng.randrange(1000))
    date_format = rng.choice(DATE_FORMATS)
    born = date(1950, 1, 1) + timedelta(days=rng.randrange(18000))
    items = [(name, rng.randrange(1500, 90000) / 100)
             for name in rng.sample(SERVICES, rng.randint(2, 5))]
    subtotal = round(sum(price for _, price in items), 2)
    # Some invoices have no tax line, so "predict nothing" must be possible.
    tax = None if rng.random() < 0.15 else round(subtotal * rng.choice((0.05, 0.08, 0.12, 0.18)), 2)
    number = rng.choice(("INV-{y}-{n:05d}", "CLM{n:06d}", "MP/{y}/{n:04d}", "B-{n:07d}"))
    return Invoice(
        patient_name=f"{faker.first_name()} {faker.last_name()}",
        provider_name=f"{faker.last_name()} {rng.choice(PROVIDER_SUFFIXES)}",
        address=f"{faker.street_address()}, {faker.city()}",
        invoice_number=number.format(y=issued.year, n=rng.randrange(1, 9999)),
        invoice_date=issued,
        date_text=issued.strftime(date_format),
        birth_date_text=born.strftime(date_format),
        due_date_text=(issued + timedelta(days=30)).strftime(date_format),
        policy_number=f"POL-{rng.randrange(10**7, 10**8)}",
        items=items,
        subtotal=subtotal,
        tax=tax,
        total=round(subtotal + (tax or 0), 2),
    )
