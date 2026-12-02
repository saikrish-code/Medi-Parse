# Design decisions

## OCR: RapidOCR (`rapidocr-onnxruntime==1.4.4`)
- Installs with pip, and its three ONNX models ship inside the wheel. Verified by running it with Python sockets blocked.
- No Tesseract or Poppler. Runs on CPU, no PyTorch.
- EasyOCR was the fallback and was not needed.
- Quirks found: it often drops spaces (`InvoiceNo:INV-...`) and sometimes emits full-width punctuation. The engine applies Unicode NFKC, patterns treat spaces as optional, and name matching ignores spaces.
- `OCREngine` is one method, `read(image) -> list[Segment]`, so another engine can replace it.

## PDFs: PyMuPDF
Renders pages without Poppler and reads the text layer with boxes. A PDF page with at least 20 characters of text skips OCR; the response reports `ocr_path`. PyMuPDF is AGPL-licensed, which matters for commercial use.

## Data: synthetic, four layouts
- reportlab writes the PDF, PyMuPDF renders the PNG, so both share one ground truth.
- Distractors on purpose: date of birth, due date, subtotal, policy number, line items. About 15% of invoices have no tax line.
- `compact` is a held-out layout, used in no training, tuning or rule writing. It measures generalisation.
- One fixed seed per split.

## Extractors
- **Regex**: the baseline. Cheap and explainable. Cannot follow a label to a value in another position.
- **Layout rules**: look inside the label's box, then right, then below. Same label list as regex, so the comparison isolates the value of using positions.
- **ML**: logistic regression over each token with hand-written features (shape, nearby words, position). `C` is chosen on dev.
- **Why not spaCy**: it was the first choice, but Windows Application Control blocked one of its DLLs on the development machine. A linear token classifier was an allowed alternative, and its weights can be inspected.
- **LLM extractor**: optional in the brief; not built.

## Post-processing
Numeric dates are read day-first. Validation only flags values (for example total less than tax); it never changes them.

## Metrics
- **Precision, recall, F1 per field**: a wrong value counts as one false positive and one false negative, because a claims system both received a bad value and missed the good one.
- **Exact-match accuracy**: also credits correctly predicting that a field is absent.
- **Macro average**: each field counts equally.
- **Matching**: amounts to the cent, dates as ISO strings, names and invoice numbers ignoring case, spaces and punctuation. This is lenient about spacing.
- **Line CER**: each reference line is matched to its closest substring in the OCR text, whitespace ignored. Reading order does not distort it, but invented extra text is not penalised.
- **Field values read exactly**: share of printed values present in the OCR text. It shows how much loss is due to OCR rather than extraction.

## Process honesty
After the first full run, two bugs visible on dev were fixed: full-width punctuation breaking dates, and the layout rules accepting a neighbouring caption ("Date of Birth") as a name. Test results from the first run had already been seen, so the test set is not perfectly untouched.

## Not done
SROIE evaluation, line items, LLM extractor.

## How to explain this in 2 minutes
"Medi-Parse reads synthetic healthcare invoices and extracts six fields. All data is generated, so I have exact ground truth and no privacy risk. OCR is RapidOCR, which installs with pip. PDFs with a text layer skip OCR.

I compare three extractors behind one interface: regex, layout-aware rules, and a logistic-regression token classifier. I score precision, recall and F1 per field on clean scans, degraded scans, and a layout none of them had seen. I also measure OCR error separately, so I can say whether a miss came from reading or from extracting.

The main lessons are that scores on familiar templates are optimistic, noise costs accuracy, and a new layout breaks all three approaches. The next step would be real documents and far more layout variety."
