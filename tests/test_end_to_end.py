"""Generate one invoice and read it back through the API, with real OCR."""

import json
import random

import pytest
from faker import Faker
from fastapi.testclient import TestClient

from medi_parse.api import app
from medi_parse.data.generate import write_document
from medi_parse.evaluation.metrics import matches


@pytest.fixture(scope="module")
def sample(tmp_path_factory):
    folder = tmp_path_factory.mktemp("docs")
    faker = Faker("en_US")
    faker.seed_instance(7)
    write_document(folder, "sample", "two_column", random.Random(7), faker)
    truth = json.loads((folder / "sample.json").read_text(encoding="utf-8"))
    return folder, truth["fields"]


@pytest.mark.parametrize(("suffix", "path_used"), [(".png", "ocr"), (".pdf", "text_layer")])
def test_extract_endpoint(sample, suffix, path_used):
    folder, gold = sample
    content = (folder / f"sample{suffix}").read_bytes()
    response = TestClient(app).post("/extract?extractor=layout",
                                    files={"file": (f"sample{suffix}", content)})
    assert response.status_code == 200
    body = response.json()
    assert body["ocr_path"] == path_used
    for field in ("invoice_number", "invoice_date", "total_amount", "patient_name"):
        assert matches(field, gold[field], body["fields"][field]), field


def test_health_and_bad_input():
    client = TestClient(app)
    assert client.get("/health").json()["status"] == "ok"
    assert client.post("/extract?extractor=layout",
                       files={"file": ("x.png", b"not an image")}).status_code == 400
    assert client.post("/extract?extractor=nope",
                       files={"file": ("x.png", b"x")}).status_code == 422
