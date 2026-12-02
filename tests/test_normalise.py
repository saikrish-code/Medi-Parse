from datetime import date

import pytest

from medi_parse.normalise import (
    normalise_amount,
    normalise_date,
    normalise_invoice_number,
    normalise_name,
    validate,
)


@pytest.mark.parametrize("raw", ["2024-03-05", "05/03/2024", "05-03-2024", "05 Mar 2024",
                                 "05Mar2024", "March 05, 2024", "March05,2024"])
def test_dates(raw):
    assert normalise_date(raw) == "2024-03-05"


def test_impossible_date_is_rejected():
    assert normalise_date("31/02/2024") is None


@pytest.mark.parametrize(("raw", "value"), [("$1,284.50", 1284.5), ("$1.284,50", 1284.5),
                                            ("1284.50", 1284.5), ("$ 47.73", 47.73),
                                            ("Rs. 100", 100.0)])
def test_amounts(raw, value):
    assert normalise_amount(raw) == value


def test_garbage_amount_is_rejected():
    assert normalise_amount("12a.4") is None


def test_text_fields():
    assert normalise_name(" JordanBlake: ") == "Jordan Blake"
    assert normalise_name("McDonald") == "McDonald"
    assert normalise_invoice_number("inv-2024 -001") == "INV-2024-001"
    assert normalise_invoice_number("ABCDE") is None


def test_validation_flags():
    fields = {"patient_name": "A B", "provider_name": None, "invoice_number": "X1234",
              "invoice_date": "2030-01-01", "total_amount": 5.0, "tax_amount": 9.0}
    flags = validate(fields, today=date(2025, 1, 1))
    assert set(flags) == {"missing_provider_name", "total_less_than_tax", "date_in_future"}
