"""Write the synthetic dataset: PDF, PNG and ground-truth JSON per document."""

import json
import random
import shutil
from pathlib import Path

import pymupdf
from faker import Faker
from PIL import Image
from reportlab.pdfgen.canvas import Canvas

from medi_parse.config import DATA_DIR, DPI, SEED
from medi_parse.data.augment import augment, sample_params
from medi_parse.data.fake import make_invoice
from medi_parse.data.layouts import (
    LAYOUTS,
    PAGE_HEIGHT,
    PAGE_WIDTH,
    TRAIN_LAYOUTS,
    UNSEEN_LAYOUT,
    Sheet,
)
from medi_parse.ocr.pdf import render_page

SPLIT_SIZES = {"train": 240, "dev": 45, "test": 60, "unseen": 30}
NOISY_SPLITS = ("test", "unseen")
FONTS = (("Helvetica", "Helvetica-Bold"), ("Times-Roman", "Times-Bold"),
         ("Courier", "Courier-Bold"))


def write_document(folder: Path, doc_id: str, layout: str, rng: random.Random,
                   faker: Faker) -> None:
    invoice = make_invoice(rng, faker)
    pdf_path = folder / f"{doc_id}.pdf"
    canvas = Canvas(str(pdf_path), pagesize=(PAGE_WIDTH, PAGE_HEIGHT), invariant=1)
    sheet = Sheet(canvas, *rng.choice(FONTS))
    LAYOUTS[layout](sheet, invoice, rng)
    canvas.save()
    with pymupdf.open(pdf_path) as document:
        render_page(document[0], DPI).save(folder / f"{doc_id}.png")

    scale = DPI / 72
    truth = {
        "id": doc_id,
        "layout": layout,
        "fields": {
            "patient_name": invoice.patient_name,
            "provider_name": invoice.provider_name,
            "invoice_number": invoice.invoice_number,
            "invoice_date": invoice.invoice_date.isoformat(),
            "total_amount": invoice.total,
            "tax_amount": invoice.tax,
        },
        "surface": sheet.texts,  # each value exactly as printed
        "boxes": {name: [v * scale for v in box] for name, box in sheet.boxes.items()},
    }
    (folder / f"{doc_id}.json").write_text(json.dumps(truth, indent=2), encoding="utf-8")


def write_noisy(source: Path, target: Path, seed: int) -> None:
    target.mkdir(parents=True)
    rng = random.Random(seed)
    for index, truth_path in enumerate(sorted(source.glob("*.json"))):
        truth = json.loads(truth_path.read_text(encoding="utf-8"))
        params = sample_params(rng)
        with Image.open(truth_path.with_suffix(".png")) as image:
            augment(image, params, seed + index).save(target / f"{truth['id']}.png")
        truth["augmentation"] = params
        del truth["boxes"]  # boxes no longer line up after rotation and resizing
        (target / truth_path.name).write_text(json.dumps(truth, indent=2), encoding="utf-8")


def generate(out_dir: Path = DATA_DIR, seed: int = SEED) -> None:
    if out_dir.exists():
        shutil.rmtree(out_dir)
    for split_index, (split, count) in enumerate(SPLIT_SIZES.items()):
        # One seed per split: changing one split's size leaves the others unchanged.
        rng = random.Random(seed + split_index)
        faker = Faker("en_US")
        faker.seed_instance(seed + split_index)
        folder = out_dir / split
        folder.mkdir(parents=True)
        for index in range(count):
            layout = (UNSEEN_LAYOUT if split == "unseen"
                      else TRAIN_LAYOUTS[index % len(TRAIN_LAYOUTS)])
            write_document(folder, f"{split}_{index:04d}", layout, rng, faker)
        if split in NOISY_SPLITS:
            write_noisy(folder, out_dir / f"{split}_noisy", seed + 100 + split_index)
        print(f"{split}: {count} documents")
