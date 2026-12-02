# Medi-Parse

OCR and field extraction for healthcare-style invoices and claim forms, with a per-field evaluation harness.

> All data is synthetic. No real personal or medical information is used. This is a portfolio prototype, not a production system.

**Stack:** Python 3.11, RapidOCR (ONNX Runtime), PyMuPDF, scikit-learn, FastAPI, reportlab, Faker, pytest, ruff, Docker, GitHub Actions.

## Contents

- [Problem](#problem)
- [Demo](#demo)
- [Architecture](#architecture)
- [Quickstart](#quickstart)
- [Commands](#commands)
- [API](#api)
- [Docker](#docker)
- [Data](#data)
- [Extractors](#extractors)
- [Evaluation method](#evaluation-method)
- [Results](#results)
- [Error analysis](#error-analysis)
- [Project structure](#project-structure)
- [Tests and CI](#tests-and-ci)
- [Limitations](#limitations)
- [Possible next steps](#possible-next-steps)

## Problem

Claims teams receive invoices as scans and PDFs, and someone has to type the details into a system. Medi-Parse extracts six fields automatically and measures how often each one is right: on clean pages, on degraded scans, and on a layout it has never seen.

| Field | Example | Normalised form |
|---|---|---|
| `patient_name` | Veronica Steele | text |
| `provider_name` | Gray Medical Center | text |
| `invoice_number` | MP/2022/5646 | upper case, no spaces |
| `invoice_date` | 30 Nov 2022 | ISO `YYYY-MM-DD` |
| `total_amount` | $1,471.32 | number |
| `tax_amount` | $70.06 | number, or `null` when absent |

## Demo

### A clean page: all six fields correct

<img src="docs/sample_clean.png" alt="Synthetic clean invoice" width="380">

Response from `POST /extract`:

```json
{
  "fields": {
    "patient_name": "Veronica Steele",
    "provider_name": "Gray Medical Center",
    "invoice_number": "MP/2022/5646",
    "invoice_date": "2022-11-30",
    "total_amount": 1471.32,
    "tax_amount": 70.06
  },
  "confidences": {
    "patient_name": 0.9958,
    "provider_name": 0.9917,
    "invoice_number": 0.9586,
    "invoice_date": 0.9204,
    "total_amount": 0.9992,
    "tax_amount": 0.9896
  },
  "ocr_path": "ocr",
  "extractor": "ml",
  "flags": []
}
```

### A noisy page: where it fails

<img src="docs/sample_noisy.png" alt="Synthetic noisy invoice" width="280">

| Field | True value | Extracted | Confidence |
|---|---|---|---|
| `patient_name` | Ricky Weaver | Ricky | 0.4712 |
| `provider_name` | Atkins Medical Center | Atkins Medical Center | 0.9677 |
| `invoice_number` | INV-2023-01642 | I-2023-01642 | 0.4981 |
| `invoice_date` | 2023-02-23 | not found (flagged) | 0.0 |
| `total_amount` | 704.66 | **3704.66** | 0.9264 |
| `tax_amount` | none | none | 0.0 |

The total is wrong with high confidence and no flag: OCR read `$` as `3`. This is the most dangerous kind of error in claims processing.

## Architecture

```mermaid
flowchart LR
    F[Image or PDF] --> T{PDF with text layer?}
    T -- yes --> L[PyMuPDF text and boxes]
    T -- no --> O[RapidOCR]
    L --> S[Text segments with boxes]
    O --> S
    S --> E[Extractor: regex, layout or ml]
    E --> N[Normalise and validate]
    N --> R[JSON via FastAPI]
    N --> M[Evaluation harness]
```

## Quickstart

Requires **Python 3.11**. Everything installs with pip.

```bash
git clone https://github.com/saikrish-code/Medi-Parse.git
cd Medi-Parse
python -m venv .venv
```

Activate the environment:

```bash
source .venv/bin/activate        # macOS / Linux
.venv\Scripts\Activate.ps1       # Windows PowerShell
```

Install, create the data, and start the API:

```bash
pip install -r requirements.txt
python -m medi_parse data
python -m medi_parse serve
```

Then open <http://127.0.0.1:8000/docs>, expand `POST /extract`, and upload `data/test/test_0001.png`.

A trained model is included in `models/`, so training is not needed to try the API.

No system packages were needed on the development machine (Windows 11). Minimal Linux images need two libraries; see [Docker](#docker).

## Commands

Run them with the virtualenv active.

| Step | Make | Any OS | Windows script |
|---|---|---|---|
| Generate data (replaces `data/`) | `make data` | `python -m medi_parse data` | `scripts/data.ps1` |
| Train the ML extractor (replaces the model) | `make train` | `python -m medi_parse train` | `scripts/train.ps1` |
| Evaluate and analyse errors | `make eval` | `python -m medi_parse eval` then `python -m medi_parse errors` | `scripts/eval.ps1` |
| Lint and test | `make test` | `ruff check .` then `pytest` | `scripts/test.ps1` |
| Serve the API | `make serve` | `python -m medi_parse serve` | `scripts/serve.ps1` |

To reproduce the results, run `data`, `train`, then `eval`. OCR output is cached next to each file, so later evaluations are faster. `eval` rewrites the results section of this README.

## API

### `GET /health`

```json
{"status": "ok", "default_extractor": "ml"}
```

### `POST /extract`

Multipart upload with the field name `file`: an image, or a PDF (first 5 pages), up to 10 MB.

| Query parameter | Values | Default |
|---|---|---|
| `extractor` | `regex`, `layout`, `ml` | `ml` (environment variable `MEDI_PARSE_EXTRACTOR`) |
| `use_text_layer` | `true`, `false` (force OCR on PDFs) | `true` |

```bash
curl -F "file=@data/test/test_0001.pdf" "http://127.0.0.1:8000/extract?extractor=layout"
```

In Windows PowerShell, use `curl.exe`.

| Response key | Meaning |
|---|---|
| `fields` | normalised values, `null` when not found |
| `confidences` | 0 to 1 per field, not calibrated |
| `ocr_path` | `ocr`, `text_layer`, or both for mixed PDFs |
| `extractor` | extractor used |
| `flags` | validation warnings |

Flags: `missing_<field>` (except tax), `non_positive_total`, `negative_tax`, `total_less_than_tax`, `tax_over_half_of_total`, `date_in_future`, `date_before_2000`.

| Status | Cause |
|---|---|
| 400 | not a readable image or PDF, or page too large |
| 413 | file over 10 MB |
| 422 | unknown extractor or missing file |

## Docker

```bash
docker compose up --build
```

The API listens on `127.0.0.1:8000`.

**This is the one non-pip requirement.** `opencv-python`, a dependency of RapidOCR, needs system libraries that `python:3.11-slim` lacks. Without them `import cv2` fails (`libxcb.so.1: cannot open shared object file`). The Dockerfile therefore installs `libgl1` and `libglib2.0-0` with apt, and the CI workflow does the same.

## Data

| Split | Documents | Layouts | Used for |
|---|---|---|---|
| train | 240 | classic, two_column, claim_form | training the classifier |
| dev | 45 | same three | choosing `C`, fixing bugs |
| test / test_noisy | 60 | same three | reporting |
| unseen / unseen_noisy | 30 | compact (held out) | generalisation |

- Each document is saved as PDF, PNG and ground-truth JSON.
- Label wording, fonts and date formats vary. Date of birth, due date, subtotal, policy number and line items act as distractors. Some invoices have no tax line.
- Noisy copies get random rotation (up to 3 degrees), downscaling to 50-75% of 150 DPI, blur and Gaussian noise.
- The seed is 42, so the splits are reproducible. `data/` is not committed.

## Extractors

All three share one interface and the same normalisers.

| Name | How it works | Strength | Weakness |
|---|---|---|---|
| `regex` | label keyword followed by a value pattern on each text row | simple baseline | cannot find a value below its label |
| `layout` | finds the label box, then looks inside it, to the right, then below | uses positions | depends on reading the label correctly |
| `ml` | logistic regression on each token: shape, nearby words, position | tolerates some garbled labels | learns the training templates |

The OCR engine sits behind a small `OCREngine` interface, so it can be swapped without changing extractors. Design reasoning is in [DECISIONS.md](DECISIONS.md).

## Evaluation method

| Term | Definition here |
|---|---|
| Precision | share of extracted values that are correct |
| Recall | share of true values that were extracted correctly |
| F1 | harmonic mean of precision and recall |
| Exact-match accuracy | share of documents where the field is right, including correctly absent |
| Macro average | unweighted mean over the six fields |
| Line CER | character error rate, each printed line matched to its closest OCR substring, whitespace ignored |
| Field values read exactly | share of printed values present in the OCR text |

- A wrong value counts as both a false positive and a false negative.
- Amounts match to the cent, dates as ISO strings. Names and invoice numbers ignore case, spaces and punctuation.
- Conditions: `test_textlayer` (PDF, no OCR), `test_clean`, `test_noisy`, `unseen_clean`, `unseen_noisy`, plus `dev`.

## Results

Generated by `python -m medi_parse eval`. Raw numbers are in [results/metrics.json](results/metrics.json).

<!-- results:start -->
### Macro-averaged scores

| Condition | Docs | Extractor | Precision | Recall | F1 | Exact-match accuracy |
|---|---|---|---|---|---|---|
| dev | 45 | regex | 0.883 | 0.666 | 0.753 | 0.674 |
| dev | 45 | layout | 1.000 | 0.993 | 0.996 | 0.993 |
| dev | 45 | ml | 1.000 | 0.989 | 0.994 | 0.989 |
| test_textlayer | 60 | regex | 0.889 | 0.671 | 0.759 | 0.681 |
| test_textlayer | 60 | layout | 1.000 | 1.000 | 1.000 | 1.000 |
| test_textlayer | 60 | ml | 1.000 | 1.000 | 1.000 | 1.000 |
| test_clean | 60 | regex | 0.880 | 0.663 | 0.750 | 0.672 |
| test_clean | 60 | layout | 1.000 | 0.992 | 0.996 | 0.992 |
| test_clean | 60 | ml | 1.000 | 0.997 | 0.999 | 0.997 |
| test_noisy | 60 | regex | 0.880 | 0.507 | 0.634 | 0.522 |
| test_noisy | 60 | layout | 0.960 | 0.645 | 0.765 | 0.653 |
| test_noisy | 60 | ml | 0.942 | 0.751 | 0.832 | 0.761 |
| unseen_clean | 30 | regex | 0.106 | 0.106 | 0.106 | 0.133 |
| unseen_clean | 30 | layout | 0.122 | 0.122 | 0.122 | 0.150 |
| unseen_clean | 30 | ml | 0.358 | 0.244 | 0.273 | 0.272 |
| unseen_noisy | 30 | regex | 0.111 | 0.111 | 0.111 | 0.139 |
| unseen_noisy | 30 | layout | 0.150 | 0.150 | 0.150 | 0.178 |
| unseen_noisy | 30 | ml | 0.430 | 0.267 | 0.314 | 0.294 |

### OCR quality

| Condition | Line CER | Field values read exactly | Mean OCR confidence |
|---|---|---|---|
| dev | 0.0002 | 0.996 | 0.991 |
| test_clean | 0.0002 | 1.000 | 0.991 |
| test_noisy | 0.0740 | 0.842 | 0.927 |
| unseen_clean | 0.0003 | 0.994 | 0.991 |
| unseen_noisy | 0.0514 | 0.857 | 0.944 |

### Per field: dev (precision / recall / F1 / accuracy)

| Field | regex | layout | ml |
|---|---|---|---|
| patient_name | 0.667 / 0.667 / 0.667 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| provider_name | 0.667 / 0.667 / 0.667 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| invoice_number | 1.000 / 0.667 / 0.800 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| invoice_date | 0.967 / 0.644 / 0.773 / 0.644 | 1.000 / 0.956 / 0.977 / 0.956 | 1.000 / 0.956 / 0.977 / 0.956 |
| total_amount | 1.000 / 0.667 / 0.800 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 0.978 / 0.989 / 0.978 |
| tax_amount | 1.000 / 0.684 / 0.813 / 0.733 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |

### Per field: test_textlayer (precision / recall / F1 / accuracy)

| Field | regex | layout | ml |
|---|---|---|---|
| patient_name | 0.667 / 0.667 / 0.667 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| provider_name | 0.667 / 0.667 / 0.667 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| invoice_number | 1.000 / 0.667 / 0.800 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| invoice_date | 1.000 / 0.667 / 0.800 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| total_amount | 1.000 / 0.667 / 0.800 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| tax_amount | 1.000 / 0.694 / 0.819 / 0.750 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |

### Per field: test_clean (precision / recall / F1 / accuracy)

| Field | regex | layout | ml |
|---|---|---|---|
| patient_name | 0.667 / 0.667 / 0.667 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| provider_name | 0.667 / 0.667 / 0.667 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| invoice_number | 1.000 / 0.667 / 0.800 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| invoice_date | 0.949 / 0.617 / 0.747 / 0.617 | 1.000 / 0.950 / 0.974 / 0.950 | 1.000 / 0.983 / 0.992 / 0.983 |
| total_amount | 1.000 / 0.667 / 0.800 / 0.667 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| tax_amount | 1.000 / 0.694 / 0.819 / 0.750 | 1.000 / 1.000 / 1.000 / 1.000 | 1.000 / 1.000 / 1.000 / 1.000 |

### Per field: test_noisy (precision / recall / F1 / accuracy)

| Field | regex | layout | ml |
|---|---|---|---|
| patient_name | 0.778 / 0.467 / 0.583 / 0.467 | 0.972 / 0.583 / 0.729 / 0.583 | 0.919 / 0.567 / 0.701 / 0.567 |
| provider_name | 0.796 / 0.717 / 0.754 / 0.717 | 0.944 / 0.850 / 0.895 / 0.850 | 0.962 / 0.850 / 0.903 / 0.850 |
| invoice_number | 1.000 / 0.417 / 0.588 / 0.417 | 1.000 / 0.550 / 0.710 / 0.550 | 0.964 / 0.883 / 0.922 / 0.883 |
| invoice_date | 0.963 / 0.433 / 0.598 / 0.433 | 1.000 / 0.550 / 0.710 / 0.550 | 0.979 / 0.783 / 0.870 / 0.783 |
| total_amount | 0.909 / 0.500 / 0.645 / 0.500 | 0.923 / 0.600 / 0.727 / 0.600 | 0.939 / 0.767 / 0.844 / 0.767 |
| tax_amount | 0.833 / 0.510 / 0.633 / 0.600 | 0.923 / 0.735 / 0.818 / 0.783 | 0.889 / 0.653 / 0.753 / 0.717 |

### Per field: unseen_clean (precision / recall / F1 / accuracy)

| Field | regex | layout | ml |
|---|---|---|---|
| patient_name | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 |
| provider_name | 0.633 / 0.633 / 0.633 / 0.633 | 0.733 / 0.733 / 0.733 / 0.733 | 0.000 / 0.000 / 0.000 / 0.000 |
| invoice_number | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 | 1.000 / 1.000 / 1.000 / 1.000 |
| invoice_date | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 | 1.000 / 0.333 / 0.500 / 0.333 |
| total_amount | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 | 0.148 / 0.133 / 0.140 / 0.133 |
| tax_amount | 0.000 / 0.000 / 0.000 / 0.167 | 0.000 / 0.000 / 0.000 / 0.167 | 0.000 / 0.000 / 0.000 / 0.167 |

### Per field: unseen_noisy (precision / recall / F1 / accuracy)

| Field | regex | layout | ml |
|---|---|---|---|
| patient_name | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 |
| provider_name | 0.667 / 0.667 / 0.667 / 0.667 | 0.900 / 0.900 / 0.900 / 0.900 | 0.182 / 0.133 / 0.154 / 0.133 |
| invoice_number | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 | 1.000 / 0.900 / 0.947 / 0.900 |
| invoice_date | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 | 1.000 / 0.300 / 0.462 / 0.300 |
| total_amount | 0.000 / 0.000 / 0.000 / 0.000 | 0.000 / 0.000 / 0.000 / 0.000 | 0.400 / 0.267 / 0.320 / 0.267 |
| tax_amount | 0.000 / 0.000 / 0.000 / 0.167 | 0.000 / 0.000 / 0.000 / 0.167 | 0.000 / 0.000 / 0.000 / 0.167 |
<!-- results:end -->

## Error analysis

All errors and example images: [results/error_analysis.md](results/error_analysis.md).

- **Noise breaks labels before it breaks values.** On `test_noisy`, the layout extractor had 75 misses where the value had been read correctly. For 71 of them no segment matched the field's label pattern, because OCR garbled the caption (for example `Imvoice Date`, `Daeot lae`). The classifier uses several weaker clues and scores higher there (macro F1 0.832 against 0.765).
- **The classifier is not best everywhere.** On `test_noisy` tax amount, layout rules beat it (F1 0.818 against 0.753).
- **OCR sets a ceiling.** Printed values present exactly in the OCR text fall from 1.000 on `test_clean` to 0.842 on `test_noisy`; line CER rises from 0.0002 to 0.0740.
- **A new layout breaks all extractors.** The best macro F1 on `unseen_clean` is 0.273 (ml), although OCR read 0.994 of the values there. The failure is extraction, not reading. The rules do not know labels such as `Ref`, `Balance Due` or `Levy`. The classifier still gets invoice numbers (F1 1.000) but no patient names.
- **The regex baseline** fails mostly on the claim form, where values sit below their labels.
- **Stray characters.** The three layout misses on `test_clean` are dates. In the inspected cases OCR added a `(` after the colon, or garbled the date segment.

## Project structure

```text
Medi-Parse/
├── src/medi_parse/
│   ├── data/            synthetic generator, layouts, augmentation
│   ├── ocr/             OCR interface, RapidOCR, PDF handling
│   ├── extractors/      regex, layout, token classifier
│   ├── evaluation/      metrics, runner, error analysis, report
│   ├── normalise.py     normalisers and validation flags
│   ├── train.py         token labelling and training
│   ├── api.py           FastAPI service
│   └── __main__.py      command line
├── tests/               normaliser, metric and end-to-end tests
├── models/              trained classifier
├── results/             metrics, error analysis, example images
├── docs/                sample images for this README
├── scripts/             Windows equivalents of the Makefile
├── .github/workflows/   CI: ruff and pytest
├── Dockerfile, docker-compose.yml
├── requirements.txt, pyproject.toml
└── DECISIONS.md         design notes and 2-minute explanation
```

## Tests and CI

```bash
ruff check .
pytest
```

The tests cover the normalisers, validation flags, metric counting, character error rate, and an end-to-end run through the API with real OCR on a generated image and PDF. GitHub Actions runs ruff and pytest on every push and pull request.

## Limitations

- **Synthetic data only.** The same author wrote the generator, the rules and the features. Near-perfect scores on `test_clean` reflect three fixed templates and say little about real invoices.
- **The test set was seen once before two fixes.** Both bugs were visible on dev (see [DECISIONS.md](DECISIONS.md)). Failures found only on test were left unfixed.
- **Small test sets** (60 and 30 documents), one seed, no confidence intervals.
- **Lenient name and invoice number matching**, because OCR often drops spaces.
- **Narrow formats:** English, `$`, day-first numeric dates. US month-first dates would be misread.
- **Mild noise model:** no skew correction, handwriting, stamps, folds or photographs.
- **Confidences are not calibrated.**
- **No authentication or rate limiting.** Do not expose the API publicly or send it real patient data.
- **The model file is a pickle** (joblib): only load one you trust.
- **Licence:** PyMuPDF is AGPL.
- **Platforms:** developed on Windows 11 and run in Linux Docker. macOS was not tested.
- **Not built:** SROIE evaluation, line items, LLM extractor, dashboard. spaCy NER was replaced by a token classifier after Windows Application Control blocked a spaCy DLL.

## Possible next steps

- Train on many more layouts, including noisy copies.
- Check that subtotal plus tax equals total, to catch errors like the `3704.66` example.
- Deskew pages before layout analysis.
- Match labels fuzzily to survive OCR typos.
- Calibrate confidences and route low-confidence documents to human review.
- Evaluate on a public receipt dataset such as SROIE.
