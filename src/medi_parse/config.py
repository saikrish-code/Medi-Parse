"""Project-wide constants."""

from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DATA_DIR = ROOT / "data"
RESULTS_DIR = ROOT / "results"
MODEL_PATH = ROOT / "models" / "token_classifier.joblib"

SEED = 42
DPI = 150

FIELDS = (
    "patient_name",
    "provider_name",
    "invoice_number",
    "invoice_date",
    "total_amount",
    "tax_amount",
)
