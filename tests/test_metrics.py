import pytest

from medi_parse.config import FIELDS
from medi_parse.evaluation.metrics import line_cer, matches, score, substring_distance


def doc(**values):
    return {field: values.get(field) for field in FIELDS}


def test_counts_for_right_wrong_missing_and_spurious():
    gold = [doc(tax_amount=1.0), doc(tax_amount=2.0), doc(tax_amount=3.0), doc()]
    predicted = [doc(tax_amount=1.0), doc(tax_amount=9.0), doc(), doc(tax_amount=4.0)]
    tax = score(gold, predicted)["fields"]["tax_amount"]
    assert (tax["tp"], tax["fp"], tax["fn"]) == (1, 2, 2)
    assert tax["precision"] == pytest.approx(1 / 3)
    assert tax["recall"] == pytest.approx(1 / 3)
    assert tax["accuracy"] == pytest.approx(1 / 4)


def test_correctly_predicting_nothing_counts_for_accuracy_only():
    tax = score([doc()], [doc()])["fields"]["tax_amount"]
    assert tax["accuracy"] == 1.0
    assert tax["f1"] == 0.0


def test_macro_is_mean_over_fields():
    result = score([doc(tax_amount=1.0)], [doc(tax_amount=1.0)])
    assert result["macro"]["f1"] == pytest.approx(1 / len(FIELDS))


def test_name_matching_ignores_spacing_and_case():
    assert matches("patient_name", "Jordan Blake", "jordanblake")
    assert not matches("patient_name", "Jordan Blake", "Jordan Blak")


def test_character_error_rate():
    assert substring_distance("abc", "xxabcxx") == 0
    assert substring_distance("abc", "xxabdxx") == 1
    assert line_cer(["Total 10", "Tax"], "Tax Tota1 10") == (1, 10)
