# Error analysis

## Failure modes by condition and extractor

| Condition | Extractor | Failure mode | Count |
|---|---|---|---|
| test_clean | layout | value read correctly but nothing extracted | 3 |
| test_clean | ml | value read correctly but nothing extracted | 1 |
| test_clean | regex | value read correctly but nothing extracted | 76 |
| test_clean | regex | value read correctly but wrong text picked | 42 |
| test_noisy | layout | value read correctly but nothing extracted | 75 |
| test_noisy | layout | OCR misread the value | 48 |
| test_noisy | layout | value read correctly but wrong text picked | 2 |
| test_noisy | ml | OCR misread the value | 50 |
| test_noisy | ml | value read correctly but nothing extracted | 31 |
| test_noisy | ml | value read correctly but wrong text picked | 5 |
| test_noisy | regex | value read correctly but nothing extracted | 105 |
| test_noisy | regex | OCR misread the value | 48 |
| test_noisy | regex | value read correctly but wrong text picked | 19 |
| test_textlayer | regex | value read correctly but nothing extracted | 75 |
| test_textlayer | regex | value read correctly but wrong text picked | 40 |
| unseen_clean | layout | value read correctly but nothing extracted | 144 |
| unseen_clean | layout | value read correctly but wrong text picked | 8 |
| unseen_clean | layout | OCR misread the value | 1 |
| unseen_clean | ml | value read correctly but nothing extracted | 99 |
| unseen_clean | ml | value read correctly but wrong text picked | 31 |
| unseen_clean | ml | OCR misread the value | 1 |
| unseen_clean | regex | value read correctly but nothing extracted | 144 |
| unseen_clean | regex | value read correctly but wrong text picked | 11 |
| unseen_clean | regex | OCR misread the value | 1 |
| unseen_noisy | layout | value read correctly but nothing extracted | 120 |
| unseen_noisy | layout | OCR misread the value | 25 |
| unseen_noisy | layout | value read correctly but wrong text picked | 3 |
| unseen_noisy | ml | value read correctly but nothing extracted | 74 |
| unseen_noisy | ml | value read correctly but wrong text picked | 28 |
| unseen_noisy | ml | OCR misread the value | 25 |
| unseen_noisy | regex | value read correctly but nothing extracted | 120 |
| unseen_noisy | regex | OCR misread the value | 25 |
| unseen_noisy | regex | value read correctly but wrong text picked | 10 |

## Top 8 failure modes

### 1. regex / invoice_number: value read correctly but nothing extracted (125 errors)

Example `test_0002` (test_textlayer, layout claim_form): gold `INV-2022-02577`, predicted `None`.

![example](examples/mode1_test_textlayer_test_0002.png)

### 2. regex / invoice_date: value read correctly but nothing extracted (122 errors)

Example `test_0002` (test_textlayer, layout claim_form): gold `2022-09-11`, predicted `None`.

![example](examples/mode2_test_textlayer_test_0002.png)

### 3. regex / total_amount: value read correctly but nothing extracted (112 errors)

Example `test_0002` (test_textlayer, layout claim_form): gold `3016.76`, predicted `None`.

![example](examples/mode3_test_textlayer_test_0002.png)

### 4. regex / tax_amount: value read correctly but nothing extracted (92 errors)

Example `test_0002` (test_textlayer, layout claim_form): gold `323.22`, predicted `None`.

![example](examples/mode4_test_textlayer_test_0002.png)

### 5. layout / invoice_date: value read correctly but nothing extracted (78 errors)

Example `test_0039` (test_clean, layout classic): gold `2022-04-04`, predicted `None`.

![example](examples/mode5_test_clean_test_0039.png)

### 6. layout / invoice_number: value read correctly but nothing extracted (77 errors)

Example `test_0005` (test_noisy, layout claim_form): gold `CLM008740`, predicted `None`.

![example](examples/mode6_test_noisy_test_0005.png)

### 7. regex / provider_name: value read correctly but wrong text picked (70 errors)

Example `test_0002` (test_textlayer, layout claim_form): gold `Roberts Diagnostics`, predicted `Policy Number`.

![example](examples/mode7_test_textlayer_test_0002.png)

### 8. regex / patient_name: value read correctly but nothing extracted (69 errors)

Example `test_0005` (test_noisy, layout claim_form): gold `David White`, predicted `None`.

![example](examples/mode8_test_noisy_test_0005.png)

## All false positives and false negatives

| Type | Condition | Extractor | Document | Field | Gold | Predicted |
|---|---|---|---|---|---|---|
| FP+FN | test_textlayer | regex | test_0002 | patient_name | Sherry Underwood | Date of Birth |
| FP+FN | test_textlayer | regex | test_0002 | provider_name | Roberts Diagnostics | Policy Number |
| FN | test_textlayer | regex | test_0002 | invoice_number | INV-2022-02577 | None |
| FN | test_textlayer | regex | test_0002 | invoice_date | 2022-09-11 | None |
| FN | test_textlayer | regex | test_0002 | total_amount | 3016.76 | None |
| FN | test_textlayer | regex | test_0002 | tax_amount | 323.22 | None |
| FP+FN | test_textlayer | regex | test_0005 | patient_name | David White | Date of Birth |
| FP+FN | test_textlayer | regex | test_0005 | provider_name | Day Diagnostics | Policy Number |
| FN | test_textlayer | regex | test_0005 | invoice_number | CLM008740 | None |
| FN | test_textlayer | regex | test_0005 | invoice_date | 2022-09-16 | None |
| FN | test_textlayer | regex | test_0005 | total_amount | 1931.99 | None |
| FP+FN | test_textlayer | regex | test_0008 | patient_name | Joshua Johnston | Date of Birth |
| FP+FN | test_textlayer | regex | test_0008 | provider_name | Anderson Medical Center | Policy Number |
| FN | test_textlayer | regex | test_0008 | invoice_number | INV-2023-03369 | None |
| FN | test_textlayer | regex | test_0008 | invoice_date | 2023-02-17 | None |
| FN | test_textlayer | regex | test_0008 | total_amount | 2348.37 | None |
| FN | test_textlayer | regex | test_0008 | tax_amount | 251.61 | None |
| FP+FN | test_textlayer | regex | test_0011 | patient_name | David Mora | Date of Birth |
| FP+FN | test_textlayer | regex | test_0011 | provider_name | Welch Physiotherapy | Policy Number |
| FN | test_textlayer | regex | test_0011 | invoice_number | B-0000090 | None |
| FN | test_textlayer | regex | test_0011 | invoice_date | 2022-08-24 | None |
| FN | test_textlayer | regex | test_0011 | total_amount | 1485.21 | None |
| FN | test_textlayer | regex | test_0011 | tax_amount | 159.13 | None |
| FP+FN | test_textlayer | regex | test_0014 | patient_name | Timothy May | Date of Birth |
| FP+FN | test_textlayer | regex | test_0014 | provider_name | Thompson Dental Care | Policy Number |
| FN | test_textlayer | regex | test_0014 | invoice_number | INV-2023-01847 | None |
| FN | test_textlayer | regex | test_0014 | invoice_date | 2023-10-16 | None |
| FN | test_textlayer | regex | test_0014 | total_amount | 1358.59 | None |
| FN | test_textlayer | regex | test_0014 | tax_amount | 100.64 | None |
| FP+FN | test_textlayer | regex | test_0017 | patient_name | Brian Arnold | Date of Birth |
| FP+FN | test_textlayer | regex | test_0017 | provider_name | Marquez Hospital | Policy Number |
| FN | test_textlayer | regex | test_0017 | invoice_number | MP/2023/4503 | None |
| FN | test_textlayer | regex | test_0017 | invoice_date | 2023-06-28 | None |
| FN | test_textlayer | regex | test_0017 | total_amount | 1163.76 | None |
| FN | test_textlayer | regex | test_0017 | tax_amount | 86.2 | None |
| FP+FN | test_textlayer | regex | test_0020 | patient_name | Matthew Montgomery | Date of Birth |
| FP+FN | test_textlayer | regex | test_0020 | provider_name | James Clinic | Policy Number |
| FN | test_textlayer | regex | test_0020 | invoice_number | B-0004906 | None |
| FN | test_textlayer | regex | test_0020 | invoice_date | 2024-09-01 | None |
| FN | test_textlayer | regex | test_0020 | total_amount | 1183.9 | None |
| FN | test_textlayer | regex | test_0020 | tax_amount | 126.85 | None |
| FP+FN | test_textlayer | regex | test_0023 | patient_name | Adrian Herrera | Date of Birth |
| FP+FN | test_textlayer | regex | test_0023 | provider_name | Gutierrez Physiotherapy | Policy Number |
| FN | test_textlayer | regex | test_0023 | invoice_number | INV-2024-06084 | None |
| FN | test_textlayer | regex | test_0023 | invoice_date | 2024-07-25 | None |
| FN | test_textlayer | regex | test_0023 | total_amount | 616.76 | None |
| FP+FN | test_textlayer | regex | test_0026 | patient_name | Dawn Stevens | Date of Birth |
| FP+FN | test_textlayer | regex | test_0026 | provider_name | Travis Hospital | Policy Number |
| FN | test_textlayer | regex | test_0026 | invoice_number | CLM004720 | None |
| FN | test_textlayer | regex | test_0026 | invoice_date | 2022-03-15 | None |
| FN | test_textlayer | regex | test_0026 | total_amount | 3236.18 | None |
| FN | test_textlayer | regex | test_0026 | tax_amount | 239.72 | None |
| FP+FN | test_textlayer | regex | test_0029 | patient_name | Heather Williams | Date of Birth |
| FP+FN | test_textlayer | regex | test_0029 | provider_name | Martinez Dental Care | Policy Number |
| FN | test_textlayer | regex | test_0029 | invoice_number | CLM002606 | None |
| FN | test_textlayer | regex | test_0029 | invoice_date | 2023-03-20 | None |
| FN | test_textlayer | regex | test_0029 | total_amount | 3793.25 | None |
| FN | test_textlayer | regex | test_0029 | tax_amount | 578.63 | None |
| FP+FN | test_textlayer | regex | test_0032 | patient_name | Brittany Bauer | Date of Birth |
| FP+FN | test_textlayer | regex | test_0032 | provider_name | Rollins Health Partners | Policy Number |
| FN | test_textlayer | regex | test_0032 | invoice_number | INV-2024-06788 | None |
| FN | test_textlayer | regex | test_0032 | invoice_date | 2024-05-15 | None |
| FN | test_textlayer | regex | test_0032 | total_amount | 3506.21 | None |
| FP+FN | test_textlayer | regex | test_0035 | patient_name | Kimberly Stewart | Date of Birth |
| FP+FN | test_textlayer | regex | test_0035 | provider_name | Ingram Diagnostics | Policy Number |
| FN | test_textlayer | regex | test_0035 | invoice_number | INV-2023-00209 | None |
| FN | test_textlayer | regex | test_0035 | invoice_date | 2023-07-28 | None |
| FN | test_textlayer | regex | test_0035 | total_amount | 1736.34 | None |
| FN | test_textlayer | regex | test_0035 | tax_amount | 186.04 | None |
| FP+FN | test_textlayer | regex | test_0038 | patient_name | Douglas Robertson | Date of Birth |
| FP+FN | test_textlayer | regex | test_0038 | provider_name | Walton Clinic | Policy Number |
| FN | test_textlayer | regex | test_0038 | invoice_number | B-0001305 | None |
| FN | test_textlayer | regex | test_0038 | invoice_date | 2024-03-24 | None |
| FN | test_textlayer | regex | test_0038 | total_amount | 994.13 | None |
| FP+FN | test_textlayer | regex | test_0041 | patient_name | Steven Martin | Date of Birth |
| FP+FN | test_textlayer | regex | test_0041 | provider_name | Glover Health Partners | Policy Number |
| FN | test_textlayer | regex | test_0041 | invoice_number | MP/2022/5364 | None |
| FN | test_textlayer | regex | test_0041 | invoice_date | 2022-10-26 | None |
| FN | test_textlayer | regex | test_0041 | total_amount | 904.31 | None |
| FN | test_textlayer | regex | test_0041 | tax_amount | 43.06 | None |
| FP+FN | test_textlayer | regex | test_0044 | patient_name | Amanda Thompson | Date of Birth |
| FP+FN | test_textlayer | regex | test_0044 | provider_name | Beard Diagnostics | Policy Number |
| FN | test_textlayer | regex | test_0044 | invoice_number | INV-2023-08809 | None |
| FN | test_textlayer | regex | test_0044 | invoice_date | 2023-05-29 | None |
| FN | test_textlayer | regex | test_0044 | total_amount | 2956.75 | None |
| FN | test_textlayer | regex | test_0044 | tax_amount | 451.03 | None |
| FP+FN | test_textlayer | regex | test_0047 | patient_name | Bailey Short | Date of Birth |
| FP+FN | test_textlayer | regex | test_0047 | provider_name | Ferguson Health Partners | Policy Number |
| FN | test_textlayer | regex | test_0047 | invoice_number | INV-2022-09491 | None |
| FN | test_textlayer | regex | test_0047 | invoice_date | 2022-07-14 | None |
| FN | test_textlayer | regex | test_0047 | total_amount | 1036.72 | None |
| FN | test_textlayer | regex | test_0047 | tax_amount | 111.08 | None |
| FP+FN | test_textlayer | regex | test_0050 | patient_name | Michelle Andrews | Date of Birth |
| FP+FN | test_textlayer | regex | test_0050 | provider_name | Turner Diagnostics | Policy Number |
| FN | test_textlayer | regex | test_0050 | invoice_number | MP/2023/7007 | None |
| FN | test_textlayer | regex | test_0050 | invoice_date | 2023-02-17 | None |
| FN | test_textlayer | regex | test_0050 | total_amount | 373.94 | None |
| FN | test_textlayer | regex | test_0050 | tax_amount | 17.81 | None |
| FP+FN | test_textlayer | regex | test_0053 | patient_name | Kelly Nelson | Date of Birth |
| FP+FN | test_textlayer | regex | test_0053 | provider_name | Johnson Diagnostics | Policy Number |
| FN | test_textlayer | regex | test_0053 | invoice_number | INV-2022-09078 | None |
| FN | test_textlayer | regex | test_0053 | invoice_date | 2022-09-27 | None |
| FN | test_textlayer | regex | test_0053 | total_amount | 1803.71 | None |
| FP+FN | test_textlayer | regex | test_0056 | patient_name | Nina Carter | Date of Birth |
| FP+FN | test_textlayer | regex | test_0056 | provider_name | Johnson Diagnostics | Policy Number |
| FN | test_textlayer | regex | test_0056 | invoice_number | B-0004874 | None |
| FN | test_textlayer | regex | test_0056 | invoice_date | 2024-01-30 | None |
| FN | test_textlayer | regex | test_0056 | total_amount | 1202.33 | None |
| FN | test_textlayer | regex | test_0056 | tax_amount | 128.82 | None |
| FP+FN | test_textlayer | regex | test_0059 | patient_name | Ryan Hall | Date of Birth |
| FP+FN | test_textlayer | regex | test_0059 | provider_name | Wilkerson Medical Center | Policy Number |
| FN | test_textlayer | regex | test_0059 | invoice_number | B-0000178 | None |
| FN | test_textlayer | regex | test_0059 | invoice_date | 2023-06-29 | None |
| FN | test_textlayer | regex | test_0059 | total_amount | 3838.43 | None |
| FN | test_textlayer | regex | test_0059 | tax_amount | 411.26 | None |
| FP+FN | test_clean | regex | test_0002 | patient_name | Sherry Underwood | Date of Birth |
| FP+FN | test_clean | regex | test_0002 | provider_name | Roberts Diagnostics | Policy Number |
| FN | test_clean | regex | test_0002 | invoice_number | INV-2022-02577 | None |
| FN | test_clean | regex | test_0002 | invoice_date | 2022-09-11 | None |
| FN | test_clean | regex | test_0002 | total_amount | 3016.76 | None |
| FN | test_clean | regex | test_0002 | tax_amount | 323.22 | None |
| FP+FN | test_clean | regex | test_0005 | patient_name | David White | Date of Birth |
| FP+FN | test_clean | regex | test_0005 | provider_name | Day Diagnostics | Policy Number |
| FN | test_clean | regex | test_0005 | invoice_number | CLM008740 | None |
| FN | test_clean | regex | test_0005 | invoice_date | 2022-09-16 | None |
| FN | test_clean | regex | test_0005 | total_amount | 1931.99 | None |
| FP+FN | test_clean | regex | test_0008 | patient_name | Joshua Johnston | Date of Birth |
| FP+FN | test_clean | regex | test_0008 | provider_name | Anderson Medical Center | Policy Number |
| FN | test_clean | regex | test_0008 | invoice_number | INV-2023-03369 | None |
| FN | test_clean | regex | test_0008 | invoice_date | 2023-02-17 | None |
| FN | test_clean | regex | test_0008 | total_amount | 2348.37 | None |
| FN | test_clean | regex | test_0008 | tax_amount | 251.61 | None |
| FP+FN | test_clean | regex | test_0011 | patient_name | David Mora | Date of Birth |
| FP+FN | test_clean | regex | test_0011 | provider_name | Welch Physiotherapy | Policy Number |
| FN | test_clean | regex | test_0011 | invoice_number | B-0000090 | None |
| FN | test_clean | regex | test_0011 | invoice_date | 2022-08-24 | None |
| FN | test_clean | regex | test_0011 | total_amount | 1485.21 | None |
| FN | test_clean | regex | test_0011 | tax_amount | 159.13 | None |
| FP+FN | test_clean | regex | test_0014 | patient_name | Timothy May | Date of Birth |
| FP+FN | test_clean | regex | test_0014 | provider_name | Thompson Dental Care | Policy Number |
| FN | test_clean | regex | test_0014 | invoice_number | INV-2023-01847 | None |
| FN | test_clean | regex | test_0014 | invoice_date | 2023-10-16 | None |
| FN | test_clean | regex | test_0014 | total_amount | 1358.59 | None |
| FN | test_clean | regex | test_0014 | tax_amount | 100.64 | None |
| FP+FN | test_clean | regex | test_0017 | patient_name | Brian Arnold | Date of Birth |
| FP+FN | test_clean | regex | test_0017 | provider_name | Marquez Hospital | Policy Number |
| FN | test_clean | regex | test_0017 | invoice_number | MP/2023/4503 | None |
| FN | test_clean | regex | test_0017 | invoice_date | 2023-06-28 | None |
| FN | test_clean | regex | test_0017 | total_amount | 1163.76 | None |
| FN | test_clean | regex | test_0017 | tax_amount | 86.2 | None |
| FP+FN | test_clean | regex | test_0020 | patient_name | Matthew Montgomery | Date of Birth |
| FP+FN | test_clean | regex | test_0020 | provider_name | James Clinic | Policy Number |
| FN | test_clean | regex | test_0020 | invoice_number | B-0004906 | None |
| FN | test_clean | regex | test_0020 | invoice_date | 2024-09-01 | None |
| FN | test_clean | regex | test_0020 | total_amount | 1183.9 | None |
| FN | test_clean | regex | test_0020 | tax_amount | 126.85 | None |
| FP+FN | test_clean | regex | test_0023 | patient_name | Adrian Herrera | Date of Birth |
| FP+FN | test_clean | regex | test_0023 | provider_name | Gutierrez Physiotherapy | Policy Number |
| FN | test_clean | regex | test_0023 | invoice_number | INV-2024-06084 | None |
| FN | test_clean | regex | test_0023 | invoice_date | 2024-07-25 | None |
| FN | test_clean | regex | test_0023 | total_amount | 616.76 | None |
| FP+FN | test_clean | regex | test_0026 | patient_name | Dawn Stevens | Date of Birth |
| FP+FN | test_clean | regex | test_0026 | provider_name | Travis Hospital | Policy Number |
| FN | test_clean | regex | test_0026 | invoice_number | CLM004720 | None |
| FN | test_clean | regex | test_0026 | invoice_date | 2022-03-15 | None |
| FN | test_clean | regex | test_0026 | total_amount | 3236.18 | None |
| FN | test_clean | regex | test_0026 | tax_amount | 239.72 | None |
| FP+FN | test_clean | regex | test_0029 | patient_name | Heather Williams | Date of Birth |
| FP+FN | test_clean | regex | test_0029 | provider_name | Martinez Dental Care | Policy Number |
| FN | test_clean | regex | test_0029 | invoice_number | CLM002606 | None |
| FN | test_clean | regex | test_0029 | invoice_date | 2023-03-20 | None |
| FN | test_clean | regex | test_0029 | total_amount | 3793.25 | None |
| FN | test_clean | regex | test_0029 | tax_amount | 578.63 | None |
| FP+FN | test_clean | regex | test_0032 | patient_name | Brittany Bauer | Date of Birth |
| FP+FN | test_clean | regex | test_0032 | provider_name | Rollins Health Partners | Policy Number |
| FN | test_clean | regex | test_0032 | invoice_number | INV-2024-06788 | None |
| FN | test_clean | regex | test_0032 | invoice_date | 2024-05-15 | None |
| FN | test_clean | regex | test_0032 | total_amount | 3506.21 | None |
| FP+FN | test_clean | regex | test_0035 | patient_name | Kimberly Stewart | Date of Birth |
| FP+FN | test_clean | regex | test_0035 | provider_name | Ingram Diagnostics | Policy Number |
| FN | test_clean | regex | test_0035 | invoice_number | INV-2023-00209 | None |
| FN | test_clean | regex | test_0035 | invoice_date | 2023-07-28 | None |
| FN | test_clean | regex | test_0035 | total_amount | 1736.34 | None |
| FN | test_clean | regex | test_0035 | tax_amount | 186.04 | None |
| FP+FN | test_clean | regex | test_0038 | patient_name | Douglas Robertson | Date of Birth |
| FP+FN | test_clean | regex | test_0038 | provider_name | Walton Clinic | Policy Number |
| FN | test_clean | regex | test_0038 | invoice_number | B-0001305 | None |
| FN | test_clean | regex | test_0038 | invoice_date | 2024-03-24 | None |
| FN | test_clean | regex | test_0038 | total_amount | 994.13 | None |
| FP+FN | test_clean | regex | test_0039 | invoice_date | 2022-04-04 | 2022-05-04 |
| FP+FN | test_clean | regex | test_0041 | patient_name | Steven Martin | Date of Birth |
| FP+FN | test_clean | regex | test_0041 | provider_name | Glover Health Partners | Policy Number |
| FN | test_clean | regex | test_0041 | invoice_number | MP/2022/5364 | None |
| FN | test_clean | regex | test_0041 | invoice_date | 2022-10-26 | None |
| FN | test_clean | regex | test_0041 | total_amount | 904.31 | None |
| FN | test_clean | regex | test_0041 | tax_amount | 43.06 | None |
| FP+FN | test_clean | regex | test_0042 | invoice_date | 2023-12-08 | 2024-01-07 |
| FP+FN | test_clean | regex | test_0044 | patient_name | Amanda Thompson | Date of Birth |
| FP+FN | test_clean | regex | test_0044 | provider_name | Beard Diagnostics | Policy Number |
| FN | test_clean | regex | test_0044 | invoice_number | INV-2023-08809 | None |
| FN | test_clean | regex | test_0044 | invoice_date | 2023-05-29 | None |
| FN | test_clean | regex | test_0044 | total_amount | 2956.75 | None |
| FN | test_clean | regex | test_0044 | tax_amount | 451.03 | None |
| FP+FN | test_clean | regex | test_0047 | patient_name | Bailey Short | Date of Birth |
| FP+FN | test_clean | regex | test_0047 | provider_name | Ferguson Health Partners | Policy Number |
| FN | test_clean | regex | test_0047 | invoice_number | INV-2022-09491 | None |
| FN | test_clean | regex | test_0047 | invoice_date | 2022-07-14 | None |
| FN | test_clean | regex | test_0047 | total_amount | 1036.72 | None |
| FN | test_clean | regex | test_0047 | tax_amount | 111.08 | None |
| FP+FN | test_clean | regex | test_0050 | patient_name | Michelle Andrews | Date of Birth |
| FP+FN | test_clean | regex | test_0050 | provider_name | Turner Diagnostics | Policy Number |
| FN | test_clean | regex | test_0050 | invoice_number | MP/2023/7007 | None |
| FN | test_clean | regex | test_0050 | invoice_date | 2023-02-17 | None |
| FN | test_clean | regex | test_0050 | total_amount | 373.94 | None |
| FN | test_clean | regex | test_0050 | tax_amount | 17.81 | None |
| FP+FN | test_clean | regex | test_0053 | patient_name | Kelly Nelson | Date of Birth |
| FP+FN | test_clean | regex | test_0053 | provider_name | Johnson Diagnostics | Policy Number |
| FN | test_clean | regex | test_0053 | invoice_number | INV-2022-09078 | None |
| FN | test_clean | regex | test_0053 | invoice_date | 2022-09-27 | None |
| FN | test_clean | regex | test_0053 | total_amount | 1803.71 | None |
| FP+FN | test_clean | regex | test_0056 | patient_name | Nina Carter | Date of Birth |
| FP+FN | test_clean | regex | test_0056 | provider_name | Johnson Diagnostics | Policy Number |
| FN | test_clean | regex | test_0056 | invoice_number | B-0004874 | None |
| FN | test_clean | regex | test_0056 | invoice_date | 2024-01-30 | None |
| FN | test_clean | regex | test_0056 | total_amount | 1202.33 | None |
| FN | test_clean | regex | test_0056 | tax_amount | 128.82 | None |
| FN | test_clean | regex | test_0058 | invoice_date | 2023-04-23 | None |
| FP+FN | test_clean | regex | test_0059 | patient_name | Ryan Hall | Date of Birth |
| FP+FN | test_clean | regex | test_0059 | provider_name | Wilkerson Medical Center | Policy Number |
| FN | test_clean | regex | test_0059 | invoice_number | B-0000178 | None |
| FN | test_clean | regex | test_0059 | invoice_date | 2023-06-29 | None |
| FN | test_clean | regex | test_0059 | total_amount | 3838.43 | None |
| FN | test_clean | regex | test_0059 | tax_amount | 411.26 | None |
| FN | test_clean | layout | test_0039 | invoice_date | 2022-04-04 | None |
| FN | test_clean | layout | test_0042 | invoice_date | 2023-12-08 | None |
| FN | test_clean | layout | test_0058 | invoice_date | 2023-04-23 | None |
| FN | test_clean | ml | test_0058 | invoice_date | 2023-04-23 | None |
| FN | test_noisy | regex | test_0000 | invoice_number | INV-2023-01642 | None |
| FN | test_noisy | regex | test_0000 | invoice_date | 2023-02-23 | None |
| FP+FN | test_noisy | regex | test_0000 | total_amount | 704.66 | 3704.66 |
| FP+FN | test_noisy | regex | test_0002 | patient_name | Sherry Underwood | Name |
| FP+FN | test_noisy | regex | test_0002 | provider_name | Roberts Diagnostics | Name |
| FN | test_noisy | regex | test_0002 | invoice_number | INV-2022-02577 | None |
| FN | test_noisy | regex | test_0002 | invoice_date | 2022-09-11 | None |
| FN | test_noisy | regex | test_0002 | total_amount | 3016.76 | None |
| FN | test_noisy | regex | test_0002 | tax_amount | 323.22 | None |
| FN | test_noisy | regex | test_0003 | tax_amount | 126.81 | None |
| FN | test_noisy | regex | test_0004 | total_amount | 514.27 | None |
| FN | test_noisy | regex | test_0005 | patient_name | David White | None |
| FP+FN | test_noisy | regex | test_0005 | provider_name | Day Diagnostics | Physiotherapy session |
| FN | test_noisy | regex | test_0005 | invoice_number | CLM008740 | None |
| FN | test_noisy | regex | test_0005 | invoice_date | 2022-09-16 | None |
| FN | test_noisy | regex | test_0005 | total_amount | 1931.99 | None |
| FP+FN | test_noisy | regex | test_0008 | patient_name | Joshua Johnston | Name |
| FN | test_noisy | regex | test_0008 | invoice_number | INV-2023-03369 | None |
| FN | test_noisy | regex | test_0008 | invoice_date | 2023-02-17 | None |
| FN | test_noisy | regex | test_0008 | total_amount | 2348.37 | None |
| FP+FN | test_noisy | regex | test_0008 | tax_amount | 251.61 | 2348.37 |
| FN | test_noisy | regex | test_0009 | patient_name | Daniel Coffey | None |
| FN | test_noisy | regex | test_0009 | invoice_number | CLM002929 | None |
| FN | test_noisy | regex | test_0009 | invoice_date | 2023-07-30 | None |
| FP+FN | test_noisy | regex | test_0009 | total_amount | 2306.2 | 2306.3 |
| FN | test_noisy | regex | test_0009 | tax_amount | 170.83 | None |
| FP+FN | test_noisy | regex | test_0010 | provider_name | Terry Medical Center | Tery Medical Center |
| FP+FN | test_noisy | regex | test_0011 | patient_name | David Mora | Nane |
| FP+FN | test_noisy | regex | test_0011 | provider_name | Welch Physiotherapy | Hane |
| FN | test_noisy | regex | test_0011 | invoice_number | B-0000090 | None |
| FN | test_noisy | regex | test_0011 | invoice_date | 2022-08-24 | None |
| FN | test_noisy | regex | test_0011 | total_amount | 1485.21 | None |
| FN | test_noisy | regex | test_0011 | tax_amount | 159.13 | None |
| FN | test_noisy | regex | test_0012 | patient_name | Gabriel Thompson | None |
| FN | test_noisy | regex | test_0012 | invoice_number | MP/2024/1983 | None |
| FN | test_noisy | regex | test_0012 | total_amount | 1036.16 | None |
| FP+FN | test_noisy | regex | test_0012 | tax_amount | 49.34 | 549.34 |
| FP+FN | test_noisy | regex | test_0014 | patient_name | Timothy May | Name |
| FP+FN | test_noisy | regex | test_0014 | provider_name | Thompson Dental Care | Name |
| FN | test_noisy | regex | test_0014 | invoice_number | INV-2023-01847 | None |
| FN | test_noisy | regex | test_0014 | invoice_date | 2023-10-16 | None |
| FN | test_noisy | regex | test_0014 | total_amount | 1358.59 | None |
| FN | test_noisy | regex | test_0016 | patient_name | Katherine Peterson | None |
| FN | test_noisy | regex | test_0016 | invoice_number | MP/2022/0689 | None |
| FN | test_noisy | regex | test_0016 | invoice_date | 2022-09-10 | None |
| FP+FN | test_noisy | regex | test_0016 | tax_amount | 199.79 | 5199.79 |
| FP+FN | test_noisy | regex | test_0017 | patient_name | Brian Arnold | Date of Birth |
| FP+FN | test_noisy | regex | test_0017 | provider_name | Marquez Hospital | Policy Number |
| FN | test_noisy | regex | test_0017 | invoice_number | MP/2023/4503 | None |
| FN | test_noisy | regex | test_0017 | invoice_date | 2023-06-28 | None |
| FN | test_noisy | regex | test_0017 | total_amount | 1163.76 | None |
| FN | test_noisy | regex | test_0017 | tax_amount | 86.2 | None |
| FN | test_noisy | regex | test_0019 | total_amount | 2082.35 | None |
| FP+FN | test_noisy | regex | test_0020 | patient_name | Matthew Montgomery | Name |
| FN | test_noisy | regex | test_0020 | invoice_number | B-0004906 | None |
| FN | test_noisy | regex | test_0020 | invoice_date | 2024-09-01 | None |
| FN | test_noisy | regex | test_0020 | total_amount | 1183.9 | None |
| FN | test_noisy | regex | test_0020 | tax_amount | 126.85 | None |
| FN | test_noisy | regex | test_0021 | patient_name | Ashley Simmons | None |
| FN | test_noisy | regex | test_0021 | invoice_number | MP/2023/0808 | None |
| FN | test_noisy | regex | test_0021 | invoice_date | 2023-04-04 | None |
| FP+FN | test_noisy | regex | test_0021 | tax_amount | 122.84 | 8122.84 |
| FN | test_noisy | regex | test_0023 | patient_name | Adrian Herrera | None |
| FN | test_noisy | regex | test_0023 | provider_name | Gutierrez Physiotherapy | None |
| FN | test_noisy | regex | test_0023 | invoice_number | INV-2024-06084 | None |
| FN | test_noisy | regex | test_0023 | invoice_date | 2024-07-25 | None |
| FN | test_noisy | regex | test_0023 | total_amount | 616.76 | None |
| FN | test_noisy | regex | test_0025 | provider_name | Smith Dental Care | None |
| FN | test_noisy | regex | test_0025 | tax_amount | 318.16 | None |
| FN | test_noisy | regex | test_0026 | patient_name | Dawn Stevens | None |
| FP+FN | test_noisy | regex | test_0026 | provider_name | Travis Hospital | POL |
| FN | test_noisy | regex | test_0026 | invoice_number | CLM004720 | None |
| FN | test_noisy | regex | test_0026 | invoice_date | 2022-03-15 | None |
| FN | test_noisy | regex | test_0026 | total_amount | 3236.18 | None |
| FN | test_noisy | regex | test_0026 | tax_amount | 239.72 | None |
| FN | test_noisy | regex | test_0027 | patient_name | Alexis Galvan | None |
| FP+FN | test_noisy | regex | test_0027 | invoice_date | 2022-11-15 | 2022-12-15 |
| FP+FN | test_noisy | regex | test_0027 | tax_amount | 59.0 | 559.0 |
| FN | test_noisy | regex | test_0028 | patient_name | Brandon Flynn | None |
| FN | test_noisy | regex | test_0028 | provider_name | Larson Medical Center | None |
| FN | test_noisy | regex | test_0028 | invoice_number | CLM008266 | None |
| FN | test_noisy | regex | test_0028 | invoice_date | 2022-11-20 | None |
| FN | test_noisy | regex | test_0028 | total_amount | 1985.41 | None |
| FN | test_noisy | regex | test_0029 | patient_name | Heather Williams | None |
| FP+FN | test_noisy | regex | test_0029 | provider_name | Martinez Dental Care | Policy Number |
| FN | test_noisy | regex | test_0029 | invoice_number | CLM002606 | None |
| FN | test_noisy | regex | test_0029 | invoice_date | 2023-03-20 | None |
| FN | test_noisy | regex | test_0029 | total_amount | 3793.25 | None |
| FN | test_noisy | regex | test_0029 | tax_amount | 578.63 | None |
| FN | test_noisy | regex | test_0032 | patient_name | Brittany Bauer | None |
| FN | test_noisy | regex | test_0032 | invoice_number | INV-2024-06788 | None |
| FN | test_noisy | regex | test_0032 | invoice_date | 2024-05-15 | None |
| FN | test_noisy | regex | test_0032 | total_amount | 3506.21 | None |
| FN | test_noisy | regex | test_0033 | patient_name | Tanya Grimes | None |
| FN | test_noisy | regex | test_0033 | provider_name | Morrison Diagnostics | None |
| FN | test_noisy | regex | test_0033 | invoice_number | MP/2023/2609 | None |
| FN | test_noisy | regex | test_0033 | invoice_date | 2023-04-24 | None |
| FN | test_noisy | regex | test_0033 | total_amount | 1173.36 | None |
| FN | test_noisy | regex | test_0033 | tax_amount | 55.87 | None |
| FN | test_noisy | regex | test_0034 | invoice_number | CLM002997 | None |
| FN | test_noisy | regex | test_0034 | invoice_date | 2024-01-05 | None |
| FN | test_noisy | regex | test_0035 | patient_name | Kimberly Stewart | None |
| FN | test_noisy | regex | test_0035 | invoice_number | INV-2023-00209 | None |
| FN | test_noisy | regex | test_0035 | invoice_date | 2023-07-28 | None |
| FN | test_noisy | regex | test_0035 | total_amount | 1736.34 | None |
| FN | test_noisy | regex | test_0035 | tax_amount | 186.04 | None |
| FN | test_noisy | regex | test_0036 | patient_name | Austin Smith | None |
| FN | test_noisy | regex | test_0036 | invoice_number | B-0006482 | None |
| FN | test_noisy | regex | test_0036 | invoice_date | 2024-03-19 | None |
| FN | test_noisy | regex | test_0036 | total_amount | 2860.41 | None |
| FN | test_noisy | regex | test_0036 | tax_amount | 306.47 | None |
| FN | test_noisy | regex | test_0037 | patient_name | Brian Liu | None |
| FN | test_noisy | regex | test_0037 | provider_name | Hayes Hospital | None |
| FN | test_noisy | regex | test_0037 | invoice_number | MP/2023/4803 | None |
| FN | test_noisy | regex | test_0037 | invoice_date | 2023-04-15 | None |
| FN | test_noisy | regex | test_0037 | total_amount | 1179.04 | None |
| FN | test_noisy | regex | test_0037 | tax_amount | 179.85 | None |
| FN | test_noisy | regex | test_0038 | patient_name | Douglas Robertson | None |
| FP+FN | test_noisy | regex | test_0038 | provider_name | Walton Clinic | Policy Number |
| FN | test_noisy | regex | test_0038 | invoice_number | B-0001305 | None |
| FN | test_noisy | regex | test_0038 | invoice_date | 2024-03-24 | None |
| FN | test_noisy | regex | test_0038 | total_amount | 994.13 | None |
| FN | test_noisy | regex | test_0039 | patient_name | William Miller | None |
| FN | test_noisy | regex | test_0039 | invoice_date | 2022-04-04 | None |
| FP+FN | test_noisy | regex | test_0039 | total_amount | 957.24 | 8957.24 |
| FN | test_noisy | regex | test_0040 | invoice_number | MP/2023/8359 | None |
| FN | test_noisy | regex | test_0040 | invoice_date | 2023-12-09 | None |
| FN | test_noisy | regex | test_0041 | patient_name | Steven Martin | None |
| FN | test_noisy | regex | test_0041 | invoice_number | MP/2022/5364 | None |
| FN | test_noisy | regex | test_0041 | invoice_date | 2022-10-26 | None |
| FN | test_noisy | regex | test_0041 | total_amount | 904.31 | None |
| FN | test_noisy | regex | test_0041 | tax_amount | 43.06 | None |
| FP+FN | test_noisy | regex | test_0044 | patient_name | Amanda Thompson | Date of Birth |
| FP+FN | test_noisy | regex | test_0044 | provider_name | Beard Diagnostics | Name |
| FN | test_noisy | regex | test_0044 | invoice_number | INV-2023-08809 | None |
| FN | test_noisy | regex | test_0044 | invoice_date | 2023-05-29 | None |
| FN | test_noisy | regex | test_0044 | total_amount | 2956.75 | None |
| FN | test_noisy | regex | test_0044 | tax_amount | 451.03 | None |
| FN | test_noisy | regex | test_0046 | invoice_number | MP/2024/4006 | None |
| FN | test_noisy | regex | test_0047 | patient_name | Bailey Short | None |
| FN | test_noisy | regex | test_0047 | invoice_number | INV-2022-09491 | None |
| FN | test_noisy | regex | test_0047 | invoice_date | 2022-07-14 | None |
| FN | test_noisy | regex | test_0047 | total_amount | 1036.72 | None |
| FN | test_noisy | regex | test_0047 | tax_amount | 111.08 | None |
| FN | test_noisy | regex | test_0049 | invoice_number | B-0008487 | None |
| FN | test_noisy | regex | test_0050 | patient_name | Michelle Andrews | None |
| FN | test_noisy | regex | test_0050 | provider_name | Turner Diagnostics | None |
| FN | test_noisy | regex | test_0050 | invoice_number | MP/2023/7007 | None |
| FN | test_noisy | regex | test_0050 | invoice_date | 2023-02-17 | None |
| FN | test_noisy | regex | test_0050 | total_amount | 373.94 | None |
| FN | test_noisy | regex | test_0050 | tax_amount | 17.81 | None |
| FN | test_noisy | regex | test_0051 | patient_name | Guy Green | None |
| FN | test_noisy | regex | test_0051 | invoice_number | INV-2024-09222 | None |
| FN | test_noisy | regex | test_0051 | invoice_date | 2024-08-07 | None |
| FP+FN | test_noisy | regex | test_0053 | patient_name | Kelly Nelson | Date of Birth |
| FP+FN | test_noisy | regex | test_0053 | provider_name | Johnson Diagnostics | Policy Number |
| FN | test_noisy | regex | test_0053 | invoice_number | INV-2022-09078 | None |
| FN | test_noisy | regex | test_0053 | invoice_date | 2022-09-27 | None |
| FN | test_noisy | regex | test_0053 | total_amount | 1803.71 | None |
| FN | test_noisy | regex | test_0054 | patient_name | Erica Williams | None |
| FN | test_noisy | regex | test_0055 | invoice_number | MP/2023/8619 | None |
| FN | test_noisy | regex | test_0055 | invoice_date | 2023-12-01 | None |
| FN | test_noisy | regex | test_0056 | patient_name | Nina Carter | None |
| FN | test_noisy | regex | test_0056 | invoice_number | B-0004874 | None |
| FN | test_noisy | regex | test_0056 | invoice_date | 2024-01-30 | None |
| FN | test_noisy | regex | test_0056 | total_amount | 1202.33 | None |
| FN | test_noisy | regex | test_0056 | tax_amount | 128.82 | None |
| FN | test_noisy | regex | test_0059 | patient_name | Ryan Hall | None |
| FN | test_noisy | regex | test_0059 | invoice_number | B-0000178 | None |
| FN | test_noisy | regex | test_0059 | invoice_date | 2023-06-29 | None |
| FN | test_noisy | regex | test_0059 | total_amount | 3838.43 | None |
| FN | test_noisy | regex | test_0059 | tax_amount | 411.26 | None |
| FN | test_noisy | layout | test_0000 | invoice_number | INV-2023-01642 | None |
| FN | test_noisy | layout | test_0000 | invoice_date | 2023-02-23 | None |
| FP+FN | test_noisy | layout | test_0000 | total_amount | 704.66 | 3704.66 |
| FN | test_noisy | layout | test_0002 | invoice_date | 2022-09-11 | None |
| FN | test_noisy | layout | test_0002 | total_amount | 3016.76 | None |
| FN | test_noisy | layout | test_0004 | total_amount | 514.27 | None |
| FN | test_noisy | layout | test_0005 | patient_name | David White | None |
| FP+FN | test_noisy | layout | test_0005 | provider_name | Day Diagnostics | Physiotherapy session |
| FN | test_noisy | layout | test_0005 | invoice_number | CLM008740 | None |
| FN | test_noisy | layout | test_0005 | invoice_date | 2022-09-16 | None |
| FN | test_noisy | layout | test_0005 | total_amount | 1931.99 | None |
| FN | test_noisy | layout | test_0008 | invoice_number | INV-2023-03369 | None |
| FN | test_noisy | layout | test_0008 | invoice_date | 2023-02-17 | None |
| FN | test_noisy | layout | test_0008 | total_amount | 2348.37 | None |
| FN | test_noisy | layout | test_0009 | patient_name | Daniel Coffey | None |
| FN | test_noisy | layout | test_0009 | invoice_number | CLM002929 | None |
| FN | test_noisy | layout | test_0009 | invoice_date | 2023-07-30 | None |
| FP+FN | test_noisy | layout | test_0009 | total_amount | 2306.2 | 2306.3 |
| FN | test_noisy | layout | test_0009 | tax_amount | 170.83 | None |
| FP+FN | test_noisy | layout | test_0010 | provider_name | Terry Medical Center | Tery Medical Center |
| FP+FN | test_noisy | layout | test_0011 | patient_name | David Mora | Nane |
| FP+FN | test_noisy | layout | test_0011 | provider_name | Welch Physiotherapy | Hane |
| FN | test_noisy | layout | test_0011 | invoice_number | B-0000090 | None |
| FN | test_noisy | layout | test_0011 | total_amount | 1485.21 | None |
| FN | test_noisy | layout | test_0012 | patient_name | Gabriel Thompson | None |
| FN | test_noisy | layout | test_0012 | invoice_number | MP/2024/1983 | None |
| FN | test_noisy | layout | test_0012 | total_amount | 1036.16 | None |
| FP+FN | test_noisy | layout | test_0012 | tax_amount | 49.34 | 549.34 |
| FN | test_noisy | layout | test_0016 | patient_name | Katherine Peterson | None |
| FN | test_noisy | layout | test_0016 | invoice_number | MP/2022/0689 | None |
| FN | test_noisy | layout | test_0016 | invoice_date | 2022-09-10 | None |
| FP+FN | test_noisy | layout | test_0016 | tax_amount | 199.79 | 5199.79 |
| FN | test_noisy | layout | test_0019 | total_amount | 2082.35 | None |
| FN | test_noisy | layout | test_0020 | invoice_number | B-0004906 | None |
| FN | test_noisy | layout | test_0020 | invoice_date | 2024-09-01 | None |
| FN | test_noisy | layout | test_0020 | total_amount | 1183.9 | None |
| FN | test_noisy | layout | test_0021 | patient_name | Ashley Simmons | None |
| FN | test_noisy | layout | test_0021 | invoice_number | MP/2023/0808 | None |
| FN | test_noisy | layout | test_0021 | invoice_date | 2023-04-04 | None |
| FN | test_noisy | layout | test_0021 | tax_amount | 122.84 | None |
| FN | test_noisy | layout | test_0023 | patient_name | Adrian Herrera | None |
| FN | test_noisy | layout | test_0023 | provider_name | Gutierrez Physiotherapy | None |
| FN | test_noisy | layout | test_0023 | invoice_number | INV-2024-06084 | None |
| FN | test_noisy | layout | test_0023 | invoice_date | 2024-07-25 | None |
| FN | test_noisy | layout | test_0023 | total_amount | 616.76 | None |
| FN | test_noisy | layout | test_0025 | provider_name | Smith Dental Care | None |
| FN | test_noisy | layout | test_0025 | tax_amount | 318.16 | None |
| FN | test_noisy | layout | test_0026 | patient_name | Dawn Stevens | None |
| FN | test_noisy | layout | test_0026 | invoice_number | CLM004720 | None |
| FN | test_noisy | layout | test_0026 | invoice_date | 2022-03-15 | None |
| FN | test_noisy | layout | test_0026 | total_amount | 3236.18 | None |
| FN | test_noisy | layout | test_0026 | tax_amount | 239.72 | None |
| FN | test_noisy | layout | test_0027 | patient_name | Alexis Galvan | None |
| FN | test_noisy | layout | test_0027 | invoice_date | 2022-11-15 | None |
| FP+FN | test_noisy | layout | test_0027 | tax_amount | 59.0 | 559.0 |
| FN | test_noisy | layout | test_0028 | patient_name | Brandon Flynn | None |
| FN | test_noisy | layout | test_0028 | provider_name | Larson Medical Center | None |
| FN | test_noisy | layout | test_0028 | invoice_number | CLM008266 | None |
| FN | test_noisy | layout | test_0028 | invoice_date | 2022-11-20 | None |
| FN | test_noisy | layout | test_0028 | total_amount | 1985.41 | None |
| FN | test_noisy | layout | test_0029 | patient_name | Heather Williams | None |
| FN | test_noisy | layout | test_0029 | invoice_date | 2023-03-20 | None |
| FN | test_noisy | layout | test_0032 | patient_name | Brittany Bauer | None |
| FN | test_noisy | layout | test_0032 | invoice_number | INV-2024-06788 | None |
| FN | test_noisy | layout | test_0032 | invoice_date | 2024-05-15 | None |
| FN | test_noisy | layout | test_0032 | total_amount | 3506.21 | None |
| FN | test_noisy | layout | test_0033 | patient_name | Tanya Grimes | None |
| FN | test_noisy | layout | test_0033 | provider_name | Morrison Diagnostics | None |
| FN | test_noisy | layout | test_0033 | invoice_number | MP/2023/2609 | None |
| FN | test_noisy | layout | test_0033 | invoice_date | 2023-04-24 | None |
| FN | test_noisy | layout | test_0033 | total_amount | 1173.36 | None |
| FN | test_noisy | layout | test_0033 | tax_amount | 55.87 | None |
| FN | test_noisy | layout | test_0034 | invoice_number | CLM002997 | None |
| FN | test_noisy | layout | test_0034 | invoice_date | 2024-01-05 | None |
| FN | test_noisy | layout | test_0035 | patient_name | Kimberly Stewart | None |
| FN | test_noisy | layout | test_0035 | invoice_number | INV-2023-00209 | None |
| FN | test_noisy | layout | test_0035 | invoice_date | 2023-07-28 | None |
| FN | test_noisy | layout | test_0035 | total_amount | 1736.34 | None |
| FN | test_noisy | layout | test_0036 | patient_name | Austin Smith | None |
| FN | test_noisy | layout | test_0036 | invoice_number | B-0006482 | None |
| FN | test_noisy | layout | test_0036 | invoice_date | 2024-03-19 | None |
| FN | test_noisy | layout | test_0036 | total_amount | 2860.41 | None |
| FN | test_noisy | layout | test_0036 | tax_amount | 306.47 | None |
| FN | test_noisy | layout | test_0037 | patient_name | Brian Liu | None |
| FN | test_noisy | layout | test_0037 | provider_name | Hayes Hospital | None |
| FN | test_noisy | layout | test_0037 | invoice_number | MP/2023/4803 | None |
| FN | test_noisy | layout | test_0037 | invoice_date | 2023-04-15 | None |
| FN | test_noisy | layout | test_0037 | total_amount | 1179.04 | None |
| FN | test_noisy | layout | test_0037 | tax_amount | 179.85 | None |
| FN | test_noisy | layout | test_0038 | patient_name | Douglas Robertson | None |
| FN | test_noisy | layout | test_0039 | patient_name | William Miller | None |
| FN | test_noisy | layout | test_0039 | invoice_date | 2022-04-04 | None |
| FP+FN | test_noisy | layout | test_0039 | total_amount | 957.24 | 8957.24 |
| FN | test_noisy | layout | test_0040 | invoice_number | MP/2023/8359 | None |
| FN | test_noisy | layout | test_0040 | invoice_date | 2023-12-09 | None |
| FN | test_noisy | layout | test_0041 | patient_name | Steven Martin | None |
| FN | test_noisy | layout | test_0041 | invoice_number | MP/2022/5364 | None |
| FN | test_noisy | layout | test_0041 | invoice_date | 2022-10-26 | None |
| FN | test_noisy | layout | test_0041 | total_amount | 904.31 | None |
| FN | test_noisy | layout | test_0041 | tax_amount | 43.06 | None |
| FN | test_noisy | layout | test_0046 | invoice_number | MP/2024/4006 | None |
| FN | test_noisy | layout | test_0047 | patient_name | Bailey Short | None |
| FN | test_noisy | layout | test_0047 | invoice_number | INV-2022-09491 | None |
| FN | test_noisy | layout | test_0047 | invoice_date | 2022-07-14 | None |
| FN | test_noisy | layout | test_0047 | total_amount | 1036.72 | None |
| FN | test_noisy | layout | test_0047 | tax_amount | 111.08 | None |
| FN | test_noisy | layout | test_0049 | invoice_number | B-0008487 | None |
| FN | test_noisy | layout | test_0050 | patient_name | Michelle Andrews | None |
| FN | test_noisy | layout | test_0050 | provider_name | Turner Diagnostics | None |
| FN | test_noisy | layout | test_0050 | invoice_number | MP/2023/7007 | None |
| FN | test_noisy | layout | test_0050 | invoice_date | 2023-02-17 | None |
| FN | test_noisy | layout | test_0050 | total_amount | 373.94 | None |
| FN | test_noisy | layout | test_0051 | patient_name | Guy Green | None |
| FN | test_noisy | layout | test_0051 | invoice_number | INV-2024-09222 | None |
| FN | test_noisy | layout | test_0051 | invoice_date | 2024-08-07 | None |
| FN | test_noisy | layout | test_0054 | patient_name | Erica Williams | None |
| FN | test_noisy | layout | test_0056 | patient_name | Nina Carter | None |
| FN | test_noisy | layout | test_0056 | invoice_number | B-0004874 | None |
| FN | test_noisy | layout | test_0056 | invoice_date | 2024-01-30 | None |
| FN | test_noisy | layout | test_0056 | total_amount | 1202.33 | None |
| FN | test_noisy | layout | test_0056 | tax_amount | 128.82 | None |
| FN | test_noisy | layout | test_0059 | patient_name | Ryan Hall | None |
| FN | test_noisy | layout | test_0059 | invoice_number | B-0000178 | None |
| FN | test_noisy | layout | test_0059 | invoice_date | 2023-06-29 | None |
| FN | test_noisy | layout | test_0059 | total_amount | 3838.43 | None |
| FP+FN | test_noisy | ml | test_0000 | patient_name | Ricky Weaver | Ricky |
| FP+FN | test_noisy | ml | test_0000 | invoice_number | INV-2023-01642 | I-2023-01642 |
| FN | test_noisy | ml | test_0000 | invoice_date | 2023-02-23 | None |
| FP+FN | test_noisy | ml | test_0000 | total_amount | 704.66 | 3704.66 |
| FN | test_noisy | ml | test_0004 | total_amount | 514.27 | None |
| FN | test_noisy | ml | test_0005 | patient_name | David White | None |
| FN | test_noisy | ml | test_0005 | provider_name | Day Diagnostics | None |
| FN | test_noisy | ml | test_0006 | tax_amount | 215.82 | None |
| FN | test_noisy | ml | test_0009 | patient_name | Daniel Coffey | None |
| FN | test_noisy | ml | test_0009 | invoice_date | 2023-07-30 | None |
| FN | test_noisy | ml | test_0009 | total_amount | 2306.2 | None |
| FN | test_noisy | ml | test_0009 | tax_amount | 170.83 | None |
| FP+FN | test_noisy | ml | test_0010 | provider_name | Terry Medical Center | Tery Medical Center |
| FN | test_noisy | ml | test_0010 | invoice_date | 2024-06-18 | None |
| FP+FN | test_noisy | ml | test_0011 | patient_name | David Mora | Nane |
| FN | test_noisy | ml | test_0012 | patient_name | Gabriel Thompson | None |
| FN | test_noisy | ml | test_0012 | invoice_number | MP/2024/1983 | None |
| FN | test_noisy | ml | test_0012 | invoice_date | 2024-02-16 | None |
| FN | test_noisy | ml | test_0012 | total_amount | 1036.16 | None |
| FP+FN | test_noisy | ml | test_0012 | tax_amount | 49.34 | 549.34 |
| FN | test_noisy | ml | test_0016 | patient_name | Katherine Peterson | None |
| FP+FN | test_noisy | ml | test_0016 | tax_amount | 199.79 | 5199.79 |
| FN | test_noisy | ml | test_0018 | tax_amount | 212.1 | None |
| FN | test_noisy | ml | test_0019 | invoice_date | 2023-10-13 | None |
| FN | test_noisy | ml | test_0019 | total_amount | 2082.35 | None |
| FN | test_noisy | ml | test_0021 | patient_name | Ashley Simmons | None |
| FP+FN | test_noisy | ml | test_0021 | tax_amount | 122.84 | 8122.84 |
| FN | test_noisy | ml | test_0023 | patient_name | Adrian Herrera | None |
| FN | test_noisy | ml | test_0023 | provider_name | Gutierrez Physiotherapy | None |
| FN | test_noisy | ml | test_0023 | total_amount | 616.76 | None |
| FN | test_noisy | ml | test_0025 | provider_name | Smith Dental Care | None |
| FN | test_noisy | ml | test_0025 | total_amount | 2085.7 | None |
| FN | test_noisy | ml | test_0025 | tax_amount | 318.16 | None |
| FN | test_noisy | ml | test_0026 | patient_name | Dawn Stevens | None |
| FP+FN | test_noisy | ml | test_0026 | provider_name | Travis Hospital | Travis |
| FN | test_noisy | ml | test_0026 | tax_amount | 239.72 | None |
| FN | test_noisy | ml | test_0027 | patient_name | Alexis Galvan | None |
| FP+FN | test_noisy | ml | test_0027 | tax_amount | 59.0 | 559.0 |
| FN | test_noisy | ml | test_0028 | patient_name | Brandon Flynn | None |
| FN | test_noisy | ml | test_0028 | provider_name | Larson Medical Center | None |
| FN | test_noisy | ml | test_0028 | invoice_number | CLM008266 | None |
| FN | test_noisy | ml | test_0028 | invoice_date | 2022-11-20 | None |
| FN | test_noisy | ml | test_0028 | total_amount | 1985.41 | None |
| FN | test_noisy | ml | test_0032 | patient_name | Brittany Bauer | None |
| FN | test_noisy | ml | test_0033 | patient_name | Tanya Grimes | None |
| FN | test_noisy | ml | test_0033 | provider_name | Morrison Diagnostics | None |
| FN | test_noisy | ml | test_0033 | invoice_number | MP/2023/2609 | None |
| FN | test_noisy | ml | test_0033 | invoice_date | 2023-04-24 | None |
| FN | test_noisy | ml | test_0033 | tax_amount | 55.87 | None |
| FN | test_noisy | ml | test_0035 | patient_name | Kimberly Stewart | None |
| FN | test_noisy | ml | test_0036 | patient_name | Austin Smith | None |
| FN | test_noisy | ml | test_0036 | invoice_number | B-0006482 | None |
| FN | test_noisy | ml | test_0036 | invoice_date | 2024-03-19 | None |
| FP+FN | test_noisy | ml | test_0036 | total_amount | 2860.41 | 52860.41 |
| FN | test_noisy | ml | test_0036 | tax_amount | 306.47 | None |
| FN | test_noisy | ml | test_0037 | patient_name | Brian Liu | None |
| FN | test_noisy | ml | test_0037 | provider_name | Hayes Hospital | None |
| FN | test_noisy | ml | test_0037 | invoice_number | MP/2023/4803 | None |
| FN | test_noisy | ml | test_0037 | invoice_date | 2023-04-15 | None |
| FN | test_noisy | ml | test_0037 | total_amount | 1179.04 | None |
| FN | test_noisy | ml | test_0037 | tax_amount | 179.85 | None |
| FN | test_noisy | ml | test_0038 | patient_name | Douglas Robertson | None |
| FN | test_noisy | ml | test_0039 | patient_name | William Miller | None |
| FN | test_noisy | ml | test_0039 | invoice_date | 2022-04-04 | None |
| FP+FN | test_noisy | ml | test_0039 | total_amount | 957.24 | 8957.24 |
| FP+FN | test_noisy | ml | test_0040 | patient_name | Gary Lyons | Policy No |
| FN | test_noisy | ml | test_0041 | patient_name | Steven Martin | None |
| FN | test_noisy | ml | test_0041 | total_amount | 904.31 | None |
| FN | test_noisy | ml | test_0041 | tax_amount | 43.06 | None |
| FN | test_noisy | ml | test_0047 | patient_name | Bailey Short | None |
| FP+FN | test_noisy | ml | test_0047 | invoice_date | 2022-07-14 | 1963-02-12 |
| FN | test_noisy | ml | test_0047 | tax_amount | 111.08 | None |
| FN | test_noisy | ml | test_0050 | patient_name | Michelle Andrews | None |
| FN | test_noisy | ml | test_0050 | provider_name | Turner Diagnostics | None |
| FP+FN | test_noisy | ml | test_0050 | invoice_number | MP/2023/7007 | MP/2023/7000 |
| FN | test_noisy | ml | test_0050 | invoice_date | 2023-02-17 | None |
| FN | test_noisy | ml | test_0050 | total_amount | 373.94 | None |
| FN | test_noisy | ml | test_0051 | patient_name | Guy Green | None |
| FN | test_noisy | ml | test_0051 | invoice_date | 2024-08-07 | None |
| FN | test_noisy | ml | test_0052 | tax_amount | 291.25 | None |
| FN | test_noisy | ml | test_0054 | patient_name | Erica Williams | None |
| FN | test_noisy | ml | test_0054 | tax_amount | 202.7 | None |
| FN | test_noisy | ml | test_0056 | patient_name | Nina Carter | None |
| FN | test_noisy | ml | test_0056 | total_amount | 1202.33 | None |
| FN | test_noisy | ml | test_0056 | tax_amount | 128.82 | None |
| FN | test_noisy | ml | test_0059 | patient_name | Ryan Hall | None |
| FN | unseen_clean | regex | unseen_0000 | patient_name | Joseph Freeman | None |
| FN | unseen_clean | regex | unseen_0000 | invoice_number | MP/2022/1092 | None |
| FN | unseen_clean | regex | unseen_0000 | invoice_date | 2022-10-06 | None |
| FN | unseen_clean | regex | unseen_0000 | total_amount | 1002.23 | None |
| FN | unseen_clean | regex | unseen_0000 | tax_amount | 47.73 | None |
| FN | unseen_clean | regex | unseen_0001 | patient_name | Jason Charles | None |
| FN | unseen_clean | regex | unseen_0001 | invoice_number | MP/2022/6337 | None |
| FN | unseen_clean | regex | unseen_0001 | invoice_date | 2022-08-05 | None |
| FN | unseen_clean | regex | unseen_0001 | total_amount | 1953.99 | None |
| FN | unseen_clean | regex | unseen_0002 | patient_name | Clayton Davis | None |
| FP+FN | unseen_clean | regex | unseen_0002 | provider_name | Potter Dental Care | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0002 | invoice_number | B-0006227 | None |
| FN | unseen_clean | regex | unseen_0002 | invoice_date | 2023-08-31 | None |
| FN | unseen_clean | regex | unseen_0002 | total_amount | 2032.29 | None |
| FN | unseen_clean | regex | unseen_0002 | tax_amount | 150.54 | None |
| FN | unseen_clean | regex | unseen_0003 | patient_name | Roger Clark | None |
| FN | unseen_clean | regex | unseen_0003 | invoice_number | MP/2023/2755 | None |
| FN | unseen_clean | regex | unseen_0003 | invoice_date | 2023-07-22 | None |
| FN | unseen_clean | regex | unseen_0003 | total_amount | 1747.52 | None |
| FN | unseen_clean | regex | unseen_0003 | tax_amount | 187.23 | None |
| FN | unseen_clean | regex | unseen_0004 | patient_name | Ian Dean | None |
| FN | unseen_clean | regex | unseen_0004 | invoice_number | CLM008091 | None |
| FN | unseen_clean | regex | unseen_0004 | invoice_date | 2022-02-20 | None |
| FN | unseen_clean | regex | unseen_0004 | total_amount | 1346.07 | None |
| FN | unseen_clean | regex | unseen_0004 | tax_amount | 144.22 | None |
| FN | unseen_clean | regex | unseen_0005 | patient_name | Stephanie Walker | None |
| FP+FN | unseen_clean | regex | unseen_0005 | provider_name | Johnson Dental Care | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0005 | invoice_number | CLM009877 | None |
| FN | unseen_clean | regex | unseen_0005 | invoice_date | 2023-09-04 | None |
| FN | unseen_clean | regex | unseen_0005 | total_amount | 232.71 | None |
| FN | unseen_clean | regex | unseen_0006 | patient_name | Tiffany Norton | None |
| FN | unseen_clean | regex | unseen_0006 | invoice_number | CLM005971 | None |
| FN | unseen_clean | regex | unseen_0006 | invoice_date | 2024-05-26 | None |
| FN | unseen_clean | regex | unseen_0006 | total_amount | 2647.34 | None |
| FN | unseen_clean | regex | unseen_0006 | tax_amount | 403.83 | None |
| FN | unseen_clean | regex | unseen_0007 | patient_name | Olivia Lewis | None |
| FN | unseen_clean | regex | unseen_0007 | invoice_number | CLM003696 | None |
| FN | unseen_clean | regex | unseen_0007 | invoice_date | 2024-04-12 | None |
| FN | unseen_clean | regex | unseen_0007 | total_amount | 1555.64 | None |
| FN | unseen_clean | regex | unseen_0007 | tax_amount | 74.08 | None |
| FN | unseen_clean | regex | unseen_0008 | patient_name | Christopher Cobb | None |
| FN | unseen_clean | regex | unseen_0008 | invoice_number | CLM001022 | None |
| FN | unseen_clean | regex | unseen_0008 | invoice_date | 2023-09-29 | None |
| FN | unseen_clean | regex | unseen_0008 | total_amount | 3016.47 | None |
| FN | unseen_clean | regex | unseen_0008 | tax_amount | 460.14 | None |
| FN | unseen_clean | regex | unseen_0009 | patient_name | Bryan Cox | None |
| FP+FN | unseen_clean | regex | unseen_0009 | provider_name | Dominguez Hospital | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0009 | invoice_number | INV-2022-03977 | None |
| FN | unseen_clean | regex | unseen_0009 | invoice_date | 2022-03-25 | None |
| FN | unseen_clean | regex | unseen_0009 | total_amount | 3301.0 | None |
| FN | unseen_clean | regex | unseen_0009 | tax_amount | 503.54 | None |
| FN | unseen_clean | regex | unseen_0010 | patient_name | Christina Manning | None |
| FN | unseen_clean | regex | unseen_0010 | invoice_number | CLM001583 | None |
| FN | unseen_clean | regex | unseen_0010 | invoice_date | 2024-09-25 | None |
| FN | unseen_clean | regex | unseen_0010 | total_amount | 2238.43 | None |
| FN | unseen_clean | regex | unseen_0010 | tax_amount | 106.59 | None |
| FN | unseen_clean | regex | unseen_0011 | patient_name | Courtney Thomas | None |
| FN | unseen_clean | regex | unseen_0011 | invoice_number | CLM008766 | None |
| FN | unseen_clean | regex | unseen_0011 | invoice_date | 2022-02-19 | None |
| FN | unseen_clean | regex | unseen_0011 | total_amount | 1271.63 | None |
| FN | unseen_clean | regex | unseen_0011 | tax_amount | 136.25 | None |
| FN | unseen_clean | regex | unseen_0012 | patient_name | Scott Burton | None |
| FP+FN | unseen_clean | regex | unseen_0012 | provider_name | Shaw Dental Care | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0012 | invoice_number | CLM003117 | None |
| FN | unseen_clean | regex | unseen_0012 | invoice_date | 2024-03-14 | None |
| FN | unseen_clean | regex | unseen_0012 | total_amount | 2469.78 | None |
| FN | unseen_clean | regex | unseen_0012 | tax_amount | 376.75 | None |
| FN | unseen_clean | regex | unseen_0013 | patient_name | Rachel Hunter | None |
| FP+FN | unseen_clean | regex | unseen_0013 | provider_name | Barnes Hospital | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0013 | invoice_number | MP/2023/5998 | None |
| FN | unseen_clean | regex | unseen_0013 | invoice_date | 2023-10-01 | None |
| FN | unseen_clean | regex | unseen_0013 | total_amount | 1952.25 | None |
| FN | unseen_clean | regex | unseen_0013 | tax_amount | 297.8 | None |
| FN | unseen_clean | regex | unseen_0014 | patient_name | James Thompson | None |
| FP+FN | unseen_clean | regex | unseen_0014 | provider_name | Scott Clinic | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0014 | invoice_number | B-0002855 | None |
| FN | unseen_clean | regex | unseen_0014 | invoice_date | 2023-08-11 | None |
| FN | unseen_clean | regex | unseen_0014 | total_amount | 2751.47 | None |
| FN | unseen_clean | regex | unseen_0014 | tax_amount | 294.8 | None |
| FN | unseen_clean | regex | unseen_0015 | patient_name | Matthew Carter | None |
| FN | unseen_clean | regex | unseen_0015 | invoice_number | B-0008382 | None |
| FN | unseen_clean | regex | unseen_0015 | invoice_date | 2023-01-20 | None |
| FN | unseen_clean | regex | unseen_0015 | total_amount | 826.46 | None |
| FN | unseen_clean | regex | unseen_0015 | tax_amount | 126.07 | None |
| FN | unseen_clean | regex | unseen_0016 | patient_name | Keith Garcia | None |
| FN | unseen_clean | regex | unseen_0016 | invoice_number | INV-2022-01346 | None |
| FN | unseen_clean | regex | unseen_0016 | invoice_date | 2022-04-08 | None |
| FN | unseen_clean | regex | unseen_0016 | total_amount | 1369.95 | None |
| FN | unseen_clean | regex | unseen_0016 | tax_amount | 146.78 | None |
| FN | unseen_clean | regex | unseen_0017 | patient_name | Sheena Griffin | None |
| FN | unseen_clean | regex | unseen_0017 | invoice_number | CLM007512 | None |
| FN | unseen_clean | regex | unseen_0017 | invoice_date | 2024-02-18 | None |
| FN | unseen_clean | regex | unseen_0017 | total_amount | 2419.0 | None |
| FN | unseen_clean | regex | unseen_0018 | patient_name | Christopher Daniel | None |
| FN | unseen_clean | regex | unseen_0018 | invoice_number | CLM002278 | None |
| FN | unseen_clean | regex | unseen_0018 | invoice_date | 2023-10-31 | None |
| FN | unseen_clean | regex | unseen_0018 | total_amount | 1950.29 | None |
| FN | unseen_clean | regex | unseen_0019 | patient_name | Marissa Delgado | None |
| FN | unseen_clean | regex | unseen_0019 | invoice_number | B-0009300 | None |
| FN | unseen_clean | regex | unseen_0019 | invoice_date | 2023-04-30 | None |
| FN | unseen_clean | regex | unseen_0019 | total_amount | 2622.84 | None |
| FN | unseen_clean | regex | unseen_0019 | tax_amount | 194.28 | None |
| FN | unseen_clean | regex | unseen_0020 | patient_name | Grace Nelson | None |
| FN | unseen_clean | regex | unseen_0020 | invoice_number | INV-2024-03349 | None |
| FN | unseen_clean | regex | unseen_0020 | invoice_date | 2024-08-13 | None |
| FN | unseen_clean | regex | unseen_0020 | total_amount | 2701.24 | None |
| FN | unseen_clean | regex | unseen_0020 | tax_amount | 412.05 | None |
| FN | unseen_clean | regex | unseen_0021 | patient_name | James Anderson | None |
| FP+FN | unseen_clean | regex | unseen_0021 | provider_name | Bauer Hospital | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0021 | invoice_number | B-0003784 | None |
| FN | unseen_clean | regex | unseen_0021 | invoice_date | 2024-03-07 | None |
| FN | unseen_clean | regex | unseen_0021 | total_amount | 3152.76 | None |
| FN | unseen_clean | regex | unseen_0021 | tax_amount | 233.54 | None |
| FN | unseen_clean | regex | unseen_0022 | patient_name | Tony Moran | None |
| FP+FN | unseen_clean | regex | unseen_0022 | provider_name | Cunningham Physiotherapy | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0022 | invoice_number | INV-2023-03984 | None |
| FN | unseen_clean | regex | unseen_0022 | invoice_date | 2023-05-11 | None |
| FN | unseen_clean | regex | unseen_0022 | total_amount | 1760.25 | None |
| FN | unseen_clean | regex | unseen_0022 | tax_amount | 268.51 | None |
| FN | unseen_clean | regex | unseen_0023 | patient_name | Cynthia Taylor | None |
| FP+FN | unseen_clean | regex | unseen_0023 | provider_name | Gallagher Dental Care | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0023 | invoice_number | MP/2023/5769 | None |
| FN | unseen_clean | regex | unseen_0023 | invoice_date | 2023-03-06 | None |
| FN | unseen_clean | regex | unseen_0023 | total_amount | 1884.2 | None |
| FN | unseen_clean | regex | unseen_0023 | tax_amount | 139.57 | None |
| FN | unseen_clean | regex | unseen_0024 | patient_name | John Schultz | None |
| FP+FN | unseen_clean | regex | unseen_0024 | provider_name | Whitaker Physiotherapy | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0024 | invoice_number | CLM004669 | None |
| FN | unseen_clean | regex | unseen_0024 | invoice_date | 2023-07-23 | None |
| FN | unseen_clean | regex | unseen_0024 | total_amount | 1366.1 | None |
| FN | unseen_clean | regex | unseen_0024 | tax_amount | 65.05 | None |
| FN | unseen_clean | regex | unseen_0025 | patient_name | John Austin | None |
| FN | unseen_clean | regex | unseen_0025 | invoice_number | B-0002197 | None |
| FN | unseen_clean | regex | unseen_0025 | invoice_date | 2023-05-17 | None |
| FN | unseen_clean | regex | unseen_0025 | total_amount | 649.59 | None |
| FN | unseen_clean | regex | unseen_0026 | patient_name | David Mitchell | None |
| FP+FN | unseen_clean | regex | unseen_0026 | provider_name | Wilson Medical Center | Physiotherapy session |
| FN | unseen_clean | regex | unseen_0026 | invoice_number | MP/2023/2716 | None |
| FN | unseen_clean | regex | unseen_0026 | invoice_date | 2023-12-13 | None |
| FN | unseen_clean | regex | unseen_0026 | total_amount | 3437.42 | None |
| FN | unseen_clean | regex | unseen_0026 | tax_amount | 254.62 | None |
| FN | unseen_clean | regex | unseen_0027 | patient_name | Peter Sharp | None |
| FN | unseen_clean | regex | unseen_0027 | invoice_number | B-0007398 | None |
| FN | unseen_clean | regex | unseen_0027 | invoice_date | 2023-05-25 | None |
| FN | unseen_clean | regex | unseen_0027 | total_amount | 1501.87 | None |
| FN | unseen_clean | regex | unseen_0027 | tax_amount | 71.52 | None |
| FN | unseen_clean | regex | unseen_0028 | patient_name | Beth Morgan | None |
| FN | unseen_clean | regex | unseen_0028 | invoice_number | CLM007822 | None |
| FN | unseen_clean | regex | unseen_0028 | invoice_date | 2024-05-25 | None |
| FN | unseen_clean | regex | unseen_0028 | total_amount | 2363.06 | None |
| FN | unseen_clean | regex | unseen_0028 | tax_amount | 360.47 | None |
| FN | unseen_clean | regex | unseen_0029 | patient_name | Lauren Nguyen | None |
| FN | unseen_clean | regex | unseen_0029 | invoice_number | INV-2022-04021 | None |
| FN | unseen_clean | regex | unseen_0029 | invoice_date | 2022-12-15 | None |
| FN | unseen_clean | regex | unseen_0029 | total_amount | 1416.77 | None |
| FN | unseen_clean | regex | unseen_0029 | tax_amount | 216.12 | None |
| FN | unseen_clean | layout | unseen_0000 | patient_name | Joseph Freeman | None |
| FN | unseen_clean | layout | unseen_0000 | invoice_number | MP/2022/1092 | None |
| FN | unseen_clean | layout | unseen_0000 | invoice_date | 2022-10-06 | None |
| FN | unseen_clean | layout | unseen_0000 | total_amount | 1002.23 | None |
| FN | unseen_clean | layout | unseen_0000 | tax_amount | 47.73 | None |
| FN | unseen_clean | layout | unseen_0001 | patient_name | Jason Charles | None |
| FN | unseen_clean | layout | unseen_0001 | invoice_number | MP/2022/6337 | None |
| FN | unseen_clean | layout | unseen_0001 | invoice_date | 2022-08-05 | None |
| FN | unseen_clean | layout | unseen_0001 | total_amount | 1953.99 | None |
| FN | unseen_clean | layout | unseen_0002 | patient_name | Clayton Davis | None |
| FP+FN | unseen_clean | layout | unseen_0002 | provider_name | Potter Dental Care | Physiotherapy session |
| FN | unseen_clean | layout | unseen_0002 | invoice_number | B-0006227 | None |
| FN | unseen_clean | layout | unseen_0002 | invoice_date | 2023-08-31 | None |
| FN | unseen_clean | layout | unseen_0002 | total_amount | 2032.29 | None |
| FN | unseen_clean | layout | unseen_0002 | tax_amount | 150.54 | None |
| FN | unseen_clean | layout | unseen_0003 | patient_name | Roger Clark | None |
| FN | unseen_clean | layout | unseen_0003 | invoice_number | MP/2023/2755 | None |
| FN | unseen_clean | layout | unseen_0003 | invoice_date | 2023-07-22 | None |
| FN | unseen_clean | layout | unseen_0003 | total_amount | 1747.52 | None |
| FN | unseen_clean | layout | unseen_0003 | tax_amount | 187.23 | None |
| FN | unseen_clean | layout | unseen_0004 | patient_name | Ian Dean | None |
| FN | unseen_clean | layout | unseen_0004 | invoice_number | CLM008091 | None |
| FN | unseen_clean | layout | unseen_0004 | invoice_date | 2022-02-20 | None |
| FN | unseen_clean | layout | unseen_0004 | total_amount | 1346.07 | None |
| FN | unseen_clean | layout | unseen_0004 | tax_amount | 144.22 | None |
| FN | unseen_clean | layout | unseen_0005 | patient_name | Stephanie Walker | None |
| FP+FN | unseen_clean | layout | unseen_0005 | provider_name | Johnson Dental Care | Physiotherapy session |
| FN | unseen_clean | layout | unseen_0005 | invoice_number | CLM009877 | None |
| FN | unseen_clean | layout | unseen_0005 | invoice_date | 2023-09-04 | None |
| FN | unseen_clean | layout | unseen_0005 | total_amount | 232.71 | None |
| FN | unseen_clean | layout | unseen_0006 | patient_name | Tiffany Norton | None |
| FN | unseen_clean | layout | unseen_0006 | invoice_number | CLM005971 | None |
| FN | unseen_clean | layout | unseen_0006 | invoice_date | 2024-05-26 | None |
| FN | unseen_clean | layout | unseen_0006 | total_amount | 2647.34 | None |
| FN | unseen_clean | layout | unseen_0006 | tax_amount | 403.83 | None |
| FN | unseen_clean | layout | unseen_0007 | patient_name | Olivia Lewis | None |
| FN | unseen_clean | layout | unseen_0007 | invoice_number | CLM003696 | None |
| FN | unseen_clean | layout | unseen_0007 | invoice_date | 2024-04-12 | None |
| FN | unseen_clean | layout | unseen_0007 | total_amount | 1555.64 | None |
| FN | unseen_clean | layout | unseen_0007 | tax_amount | 74.08 | None |
| FN | unseen_clean | layout | unseen_0008 | patient_name | Christopher Cobb | None |
| FN | unseen_clean | layout | unseen_0008 | invoice_number | CLM001022 | None |
| FN | unseen_clean | layout | unseen_0008 | invoice_date | 2023-09-29 | None |
| FN | unseen_clean | layout | unseen_0008 | total_amount | 3016.47 | None |
| FN | unseen_clean | layout | unseen_0008 | tax_amount | 460.14 | None |
| FN | unseen_clean | layout | unseen_0009 | patient_name | Bryan Cox | None |
| FN | unseen_clean | layout | unseen_0009 | invoice_number | INV-2022-03977 | None |
| FN | unseen_clean | layout | unseen_0009 | invoice_date | 2022-03-25 | None |
| FN | unseen_clean | layout | unseen_0009 | total_amount | 3301.0 | None |
| FN | unseen_clean | layout | unseen_0009 | tax_amount | 503.54 | None |
| FN | unseen_clean | layout | unseen_0010 | patient_name | Christina Manning | None |
| FN | unseen_clean | layout | unseen_0010 | invoice_number | CLM001583 | None |
| FN | unseen_clean | layout | unseen_0010 | invoice_date | 2024-09-25 | None |
| FN | unseen_clean | layout | unseen_0010 | total_amount | 2238.43 | None |
| FN | unseen_clean | layout | unseen_0010 | tax_amount | 106.59 | None |
| FN | unseen_clean | layout | unseen_0011 | patient_name | Courtney Thomas | None |
| FN | unseen_clean | layout | unseen_0011 | invoice_number | CLM008766 | None |
| FN | unseen_clean | layout | unseen_0011 | invoice_date | 2022-02-19 | None |
| FN | unseen_clean | layout | unseen_0011 | total_amount | 1271.63 | None |
| FN | unseen_clean | layout | unseen_0011 | tax_amount | 136.25 | None |
| FN | unseen_clean | layout | unseen_0012 | patient_name | Scott Burton | None |
| FP+FN | unseen_clean | layout | unseen_0012 | provider_name | Shaw Dental Care | Physiotherapy session |
| FN | unseen_clean | layout | unseen_0012 | invoice_number | CLM003117 | None |
| FN | unseen_clean | layout | unseen_0012 | invoice_date | 2024-03-14 | None |
| FN | unseen_clean | layout | unseen_0012 | total_amount | 2469.78 | None |
| FN | unseen_clean | layout | unseen_0012 | tax_amount | 376.75 | None |
| FN | unseen_clean | layout | unseen_0013 | patient_name | Rachel Hunter | None |
| FP+FN | unseen_clean | layout | unseen_0013 | provider_name | Barnes Hospital | Physiotherapy session |
| FN | unseen_clean | layout | unseen_0013 | invoice_number | MP/2023/5998 | None |
| FN | unseen_clean | layout | unseen_0013 | invoice_date | 2023-10-01 | None |
| FN | unseen_clean | layout | unseen_0013 | total_amount | 1952.25 | None |
| FN | unseen_clean | layout | unseen_0013 | tax_amount | 297.8 | None |
| FN | unseen_clean | layout | unseen_0014 | patient_name | James Thompson | None |
| FP+FN | unseen_clean | layout | unseen_0014 | provider_name | Scott Clinic | Physiotherapy session |
| FN | unseen_clean | layout | unseen_0014 | invoice_number | B-0002855 | None |
| FN | unseen_clean | layout | unseen_0014 | invoice_date | 2023-08-11 | None |
| FN | unseen_clean | layout | unseen_0014 | total_amount | 2751.47 | None |
| FN | unseen_clean | layout | unseen_0014 | tax_amount | 294.8 | None |
| FN | unseen_clean | layout | unseen_0015 | patient_name | Matthew Carter | None |
| FN | unseen_clean | layout | unseen_0015 | invoice_number | B-0008382 | None |
| FN | unseen_clean | layout | unseen_0015 | invoice_date | 2023-01-20 | None |
| FN | unseen_clean | layout | unseen_0015 | total_amount | 826.46 | None |
| FN | unseen_clean | layout | unseen_0015 | tax_amount | 126.07 | None |
| FN | unseen_clean | layout | unseen_0016 | patient_name | Keith Garcia | None |
| FN | unseen_clean | layout | unseen_0016 | invoice_number | INV-2022-01346 | None |
| FN | unseen_clean | layout | unseen_0016 | invoice_date | 2022-04-08 | None |
| FN | unseen_clean | layout | unseen_0016 | total_amount | 1369.95 | None |
| FN | unseen_clean | layout | unseen_0016 | tax_amount | 146.78 | None |
| FN | unseen_clean | layout | unseen_0017 | patient_name | Sheena Griffin | None |
| FN | unseen_clean | layout | unseen_0017 | invoice_number | CLM007512 | None |
| FN | unseen_clean | layout | unseen_0017 | invoice_date | 2024-02-18 | None |
| FN | unseen_clean | layout | unseen_0017 | total_amount | 2419.0 | None |
| FN | unseen_clean | layout | unseen_0018 | patient_name | Christopher Daniel | None |
| FN | unseen_clean | layout | unseen_0018 | invoice_number | CLM002278 | None |
| FN | unseen_clean | layout | unseen_0018 | invoice_date | 2023-10-31 | None |
| FN | unseen_clean | layout | unseen_0018 | total_amount | 1950.29 | None |
| FN | unseen_clean | layout | unseen_0019 | patient_name | Marissa Delgado | None |
| FN | unseen_clean | layout | unseen_0019 | invoice_number | B-0009300 | None |
| FN | unseen_clean | layout | unseen_0019 | invoice_date | 2023-04-30 | None |
| FN | unseen_clean | layout | unseen_0019 | total_amount | 2622.84 | None |
| FN | unseen_clean | layout | unseen_0019 | tax_amount | 194.28 | None |
| FN | unseen_clean | layout | unseen_0020 | patient_name | Grace Nelson | None |
| FN | unseen_clean | layout | unseen_0020 | invoice_number | INV-2024-03349 | None |
| FN | unseen_clean | layout | unseen_0020 | invoice_date | 2024-08-13 | None |
| FN | unseen_clean | layout | unseen_0020 | total_amount | 2701.24 | None |
| FN | unseen_clean | layout | unseen_0020 | tax_amount | 412.05 | None |
| FN | unseen_clean | layout | unseen_0021 | patient_name | James Anderson | None |
| FP+FN | unseen_clean | layout | unseen_0021 | provider_name | Bauer Hospital | Physiotherapy session |
| FN | unseen_clean | layout | unseen_0021 | invoice_number | B-0003784 | None |
| FN | unseen_clean | layout | unseen_0021 | invoice_date | 2024-03-07 | None |
| FN | unseen_clean | layout | unseen_0021 | total_amount | 3152.76 | None |
| FN | unseen_clean | layout | unseen_0021 | tax_amount | 233.54 | None |
| FN | unseen_clean | layout | unseen_0022 | patient_name | Tony Moran | None |
| FN | unseen_clean | layout | unseen_0022 | invoice_number | INV-2023-03984 | None |
| FN | unseen_clean | layout | unseen_0022 | invoice_date | 2023-05-11 | None |
| FN | unseen_clean | layout | unseen_0022 | total_amount | 1760.25 | None |
| FN | unseen_clean | layout | unseen_0022 | tax_amount | 268.51 | None |
| FN | unseen_clean | layout | unseen_0023 | patient_name | Cynthia Taylor | None |
| FP+FN | unseen_clean | layout | unseen_0023 | provider_name | Gallagher Dental Care | Physiotherapy session |
| FN | unseen_clean | layout | unseen_0023 | invoice_number | MP/2023/5769 | None |
| FN | unseen_clean | layout | unseen_0023 | invoice_date | 2023-03-06 | None |
| FN | unseen_clean | layout | unseen_0023 | total_amount | 1884.2 | None |
| FN | unseen_clean | layout | unseen_0023 | tax_amount | 139.57 | None |
| FN | unseen_clean | layout | unseen_0024 | patient_name | John Schultz | None |
| FN | unseen_clean | layout | unseen_0024 | invoice_number | CLM004669 | None |
| FN | unseen_clean | layout | unseen_0024 | invoice_date | 2023-07-23 | None |
| FN | unseen_clean | layout | unseen_0024 | total_amount | 1366.1 | None |
| FN | unseen_clean | layout | unseen_0024 | tax_amount | 65.05 | None |
| FN | unseen_clean | layout | unseen_0025 | patient_name | John Austin | None |
| FN | unseen_clean | layout | unseen_0025 | invoice_number | B-0002197 | None |
| FN | unseen_clean | layout | unseen_0025 | invoice_date | 2023-05-17 | None |
| FN | unseen_clean | layout | unseen_0025 | total_amount | 649.59 | None |
| FN | unseen_clean | layout | unseen_0026 | patient_name | David Mitchell | None |
| FP+FN | unseen_clean | layout | unseen_0026 | provider_name | Wilson Medical Center | Physiotherapy session |
| FN | unseen_clean | layout | unseen_0026 | invoice_number | MP/2023/2716 | None |
| FN | unseen_clean | layout | unseen_0026 | invoice_date | 2023-12-13 | None |
| FN | unseen_clean | layout | unseen_0026 | total_amount | 3437.42 | None |
| FN | unseen_clean | layout | unseen_0026 | tax_amount | 254.62 | None |
| FN | unseen_clean | layout | unseen_0027 | patient_name | Peter Sharp | None |
| FN | unseen_clean | layout | unseen_0027 | invoice_number | B-0007398 | None |
| FN | unseen_clean | layout | unseen_0027 | invoice_date | 2023-05-25 | None |
| FN | unseen_clean | layout | unseen_0027 | total_amount | 1501.87 | None |
| FN | unseen_clean | layout | unseen_0027 | tax_amount | 71.52 | None |
| FN | unseen_clean | layout | unseen_0028 | patient_name | Beth Morgan | None |
| FN | unseen_clean | layout | unseen_0028 | invoice_number | CLM007822 | None |
| FN | unseen_clean | layout | unseen_0028 | invoice_date | 2024-05-25 | None |
| FN | unseen_clean | layout | unseen_0028 | total_amount | 2363.06 | None |
| FN | unseen_clean | layout | unseen_0028 | tax_amount | 360.47 | None |
| FN | unseen_clean | layout | unseen_0029 | patient_name | Lauren Nguyen | None |
| FN | unseen_clean | layout | unseen_0029 | invoice_number | INV-2022-04021 | None |
| FN | unseen_clean | layout | unseen_0029 | invoice_date | 2022-12-15 | None |
| FN | unseen_clean | layout | unseen_0029 | total_amount | 1416.77 | None |
| FN | unseen_clean | layout | unseen_0029 | tax_amount | 216.12 | None |
| FN | unseen_clean | ml | unseen_0000 | patient_name | Joseph Freeman | None |
| FP+FN | unseen_clean | ml | unseen_0000 | provider_name | Miller Medical Center | Center |
| FN | unseen_clean | ml | unseen_0000 | invoice_date | 2022-10-06 | None |
| FN | unseen_clean | ml | unseen_0000 | tax_amount | 47.73 | None |
| FN | unseen_clean | ml | unseen_0001 | patient_name | Jason Charles | None |
| FN | unseen_clean | ml | unseen_0001 | provider_name | Love Family Practice | None |
| FN | unseen_clean | ml | unseen_0001 | invoice_date | 2022-08-05 | None |
| FN | unseen_clean | ml | unseen_0002 | patient_name | Clayton Davis | None |
| FN | unseen_clean | ml | unseen_0002 | provider_name | Potter Dental Care | None |
| FP+FN | unseen_clean | ml | unseen_0002 | total_amount | 2032.29 | 1881.75 |
| FN | unseen_clean | ml | unseen_0002 | tax_amount | 150.54 | None |
| FN | unseen_clean | ml | unseen_0003 | patient_name | Roger Clark | None |
| FN | unseen_clean | ml | unseen_0003 | provider_name | Cruz Diagnostics | None |
| FN | unseen_clean | ml | unseen_0003 | invoice_date | 2023-07-22 | None |
| FP+FN | unseen_clean | ml | unseen_0003 | total_amount | 1747.52 | 1560.29 |
| FN | unseen_clean | ml | unseen_0003 | tax_amount | 187.23 | None |
| FN | unseen_clean | ml | unseen_0004 | patient_name | Ian Dean | None |
| FN | unseen_clean | ml | unseen_0004 | provider_name | Williams Health Partners | None |
| FN | unseen_clean | ml | unseen_0004 | invoice_date | 2022-02-20 | None |
| FP+FN | unseen_clean | ml | unseen_0004 | total_amount | 1346.07 | 1201.85 |
| FN | unseen_clean | ml | unseen_0004 | tax_amount | 144.22 | None |
| FN | unseen_clean | ml | unseen_0005 | patient_name | Stephanie Walker | None |
| FP+FN | unseen_clean | ml | unseen_0005 | provider_name | Johnson Dental Care | Care |
| FN | unseen_clean | ml | unseen_0005 | invoice_date | 2023-09-04 | None |
| FN | unseen_clean | ml | unseen_0005 | total_amount | 232.71 | None |
| FN | unseen_clean | ml | unseen_0006 | patient_name | Tiffany Norton | None |
| FN | unseen_clean | ml | unseen_0006 | provider_name | Martin Family Practice | None |
| FP+FN | unseen_clean | ml | unseen_0006 | total_amount | 2647.34 | 2243.51 |
| FN | unseen_clean | ml | unseen_0006 | tax_amount | 403.83 | None |
| FN | unseen_clean | ml | unseen_0007 | patient_name | Olivia Lewis | None |
| FN | unseen_clean | ml | unseen_0007 | provider_name | Finley Health Partners | None |
| FN | unseen_clean | ml | unseen_0007 | invoice_date | 2024-04-12 | None |
| FP+FN | unseen_clean | ml | unseen_0007 | total_amount | 1555.64 | 1481.56 |
| FN | unseen_clean | ml | unseen_0007 | tax_amount | 74.08 | None |
| FN | unseen_clean | ml | unseen_0008 | patient_name | Christopher Cobb | None |
| FP+FN | unseen_clean | ml | unseen_0008 | provider_name | Hudson Dental Care | Care |
| FN | unseen_clean | ml | unseen_0008 | invoice_date | 2023-09-29 | None |
| FP+FN | unseen_clean | ml | unseen_0008 | total_amount | 3016.47 | 2556.33 |
| FN | unseen_clean | ml | unseen_0008 | tax_amount | 460.14 | None |
| FN | unseen_clean | ml | unseen_0009 | patient_name | Bryan Cox | None |
| FN | unseen_clean | ml | unseen_0009 | provider_name | Dominguez Hospital | None |
| FP+FN | unseen_clean | ml | unseen_0009 | total_amount | 3301.0 | 2797.46 |
| FN | unseen_clean | ml | unseen_0009 | tax_amount | 503.54 | None |
| FN | unseen_clean | ml | unseen_0010 | patient_name | Christina Manning | None |
| FN | unseen_clean | ml | unseen_0010 | provider_name | Franklin Clinic | None |
| FN | unseen_clean | ml | unseen_0010 | invoice_date | 2024-09-25 | None |
| FP+FN | unseen_clean | ml | unseen_0010 | total_amount | 2238.43 | 2131.84 |
| FN | unseen_clean | ml | unseen_0010 | tax_amount | 106.59 | None |
| FN | unseen_clean | ml | unseen_0011 | patient_name | Courtney Thomas | None |
| FN | unseen_clean | ml | unseen_0011 | provider_name | Cunningham Physiotherapy | None |
| FN | unseen_clean | ml | unseen_0011 | invoice_date | 2022-02-19 | None |
| FP+FN | unseen_clean | ml | unseen_0011 | total_amount | 1271.63 | 1135.38 |
| FN | unseen_clean | ml | unseen_0011 | tax_amount | 136.25 | None |
| FN | unseen_clean | ml | unseen_0012 | patient_name | Scott Burton | None |
| FN | unseen_clean | ml | unseen_0012 | provider_name | Shaw Dental Care | None |
| FN | unseen_clean | ml | unseen_0012 | invoice_date | 2024-03-14 | None |
| FP+FN | unseen_clean | ml | unseen_0012 | total_amount | 2469.78 | 2093.03 |
| FN | unseen_clean | ml | unseen_0012 | tax_amount | 376.75 | None |
| FN | unseen_clean | ml | unseen_0013 | patient_name | Rachel Hunter | None |
| FN | unseen_clean | ml | unseen_0013 | provider_name | Barnes Hospital | None |
| FN | unseen_clean | ml | unseen_0013 | invoice_date | 2023-10-01 | None |
| FP+FN | unseen_clean | ml | unseen_0013 | total_amount | 1952.25 | 1654.45 |
| FN | unseen_clean | ml | unseen_0013 | tax_amount | 297.8 | None |
| FN | unseen_clean | ml | unseen_0014 | patient_name | James Thompson | None |
| FN | unseen_clean | ml | unseen_0014 | provider_name | Scott Clinic | None |
| FN | unseen_clean | ml | unseen_0014 | invoice_date | 2023-08-11 | None |
| FP+FN | unseen_clean | ml | unseen_0014 | total_amount | 2751.47 | 2456.67 |
| FN | unseen_clean | ml | unseen_0014 | tax_amount | 294.8 | None |
| FN | unseen_clean | ml | unseen_0015 | patient_name | Matthew Carter | None |
| FP+FN | unseen_clean | ml | unseen_0015 | provider_name | Fry Dental Care | Care |
| FN | unseen_clean | ml | unseen_0015 | invoice_date | 2023-01-20 | None |
| FN | unseen_clean | ml | unseen_0015 | total_amount | 826.46 | None |
| FN | unseen_clean | ml | unseen_0015 | tax_amount | 126.07 | None |
| FN | unseen_clean | ml | unseen_0016 | patient_name | Keith Garcia | None |
| FP+FN | unseen_clean | ml | unseen_0016 | provider_name | Randall Medical Center | Center |
| FN | unseen_clean | ml | unseen_0016 | invoice_date | 2022-04-08 | None |
| FP+FN | unseen_clean | ml | unseen_0016 | total_amount | 1369.95 | 1223.17 |
| FN | unseen_clean | ml | unseen_0016 | tax_amount | 146.78 | None |
| FN | unseen_clean | ml | unseen_0017 | patient_name | Sheena Griffin | None |
| FN | unseen_clean | ml | unseen_0017 | provider_name | Ramos Dental Care | None |
| FN | unseen_clean | ml | unseen_0018 | patient_name | Christopher Daniel | None |
| FN | unseen_clean | ml | unseen_0018 | provider_name | Hamilton Medical Center | None |
| FN | unseen_clean | ml | unseen_0019 | patient_name | Marissa Delgado | None |
| FP+FN | unseen_clean | ml | unseen_0019 | provider_name | Jackson Health Partners | Health Partners |
| FP+FN | unseen_clean | ml | unseen_0019 | total_amount | 2622.84 | 2428.56 |
| FN | unseen_clean | ml | unseen_0019 | tax_amount | 194.28 | None |
| FN | unseen_clean | ml | unseen_0020 | patient_name | Grace Nelson | None |
| FN | unseen_clean | ml | unseen_0020 | provider_name | Nunez Family Practice | None |
| FN | unseen_clean | ml | unseen_0020 | invoice_date | 2024-08-13 | None |
| FP+FN | unseen_clean | ml | unseen_0020 | total_amount | 2701.24 | 2289.19 |
| FN | unseen_clean | ml | unseen_0020 | tax_amount | 412.05 | None |
| FN | unseen_clean | ml | unseen_0021 | patient_name | James Anderson | None |
| FN | unseen_clean | ml | unseen_0021 | provider_name | Bauer Hospital | None |
| FP+FN | unseen_clean | ml | unseen_0021 | total_amount | 3152.76 | 2919.22 |
| FN | unseen_clean | ml | unseen_0021 | tax_amount | 233.54 | None |
| FN | unseen_clean | ml | unseen_0022 | patient_name | Tony Moran | None |
| FN | unseen_clean | ml | unseen_0022 | provider_name | Cunningham Physiotherapy | None |
| FN | unseen_clean | ml | unseen_0022 | invoice_date | 2023-05-11 | None |
| FP+FN | unseen_clean | ml | unseen_0022 | total_amount | 1760.25 | 1491.74 |
| FN | unseen_clean | ml | unseen_0022 | tax_amount | 268.51 | None |
| FN | unseen_clean | ml | unseen_0023 | patient_name | Cynthia Taylor | None |
| FN | unseen_clean | ml | unseen_0023 | provider_name | Gallagher Dental Care | None |
| FN | unseen_clean | ml | unseen_0023 | invoice_date | 2023-03-06 | None |
| FP+FN | unseen_clean | ml | unseen_0023 | total_amount | 1884.2 | 1744.63 |
| FN | unseen_clean | ml | unseen_0023 | tax_amount | 139.57 | None |
| FN | unseen_clean | ml | unseen_0024 | patient_name | John Schultz | None |
| FN | unseen_clean | ml | unseen_0024 | provider_name | Whitaker Physiotherapy | None |
| FN | unseen_clean | ml | unseen_0024 | invoice_date | 2023-07-23 | None |
| FP+FN | unseen_clean | ml | unseen_0024 | total_amount | 1366.1 | 1301.05 |
| FN | unseen_clean | ml | unseen_0024 | tax_amount | 65.05 | None |
| FN | unseen_clean | ml | unseen_0025 | patient_name | John Austin | None |
| FP+FN | unseen_clean | ml | unseen_0025 | provider_name | Bell Family Practice | Family Practice |
| FN | unseen_clean | ml | unseen_0025 | invoice_date | 2023-05-17 | None |
| FN | unseen_clean | ml | unseen_0025 | total_amount | 649.59 | None |
| FN | unseen_clean | ml | unseen_0026 | patient_name | David Mitchell | None |
| FN | unseen_clean | ml | unseen_0026 | provider_name | Wilson Medical Center | None |
| FP+FN | unseen_clean | ml | unseen_0026 | total_amount | 3437.42 | 3182.8 |
| FN | unseen_clean | ml | unseen_0026 | tax_amount | 254.62 | None |
| FN | unseen_clean | ml | unseen_0027 | patient_name | Peter Sharp | None |
| FN | unseen_clean | ml | unseen_0027 | provider_name | Jones Medical Center | None |
| FP+FN | unseen_clean | ml | unseen_0027 | total_amount | 1501.87 | 1430.35 |
| FN | unseen_clean | ml | unseen_0027 | tax_amount | 71.52 | None |
| FN | unseen_clean | ml | unseen_0028 | patient_name | Beth Morgan | None |
| FP+FN | unseen_clean | ml | unseen_0028 | provider_name | Hicks Medical Center | Center |
| FP+FN | unseen_clean | ml | unseen_0028 | total_amount | 2363.06 | 2002.59 |
| FN | unseen_clean | ml | unseen_0028 | tax_amount | 360.47 | None |
| FN | unseen_clean | ml | unseen_0029 | patient_name | Lauren Nguyen | None |
| FN | unseen_clean | ml | unseen_0029 | provider_name | Velazquez Hospital | None |
| FN | unseen_clean | ml | unseen_0029 | invoice_date | 2022-12-15 | None |
| FP+FN | unseen_clean | ml | unseen_0029 | total_amount | 1416.77 | 1200.65 |
| FN | unseen_clean | ml | unseen_0029 | tax_amount | 216.12 | None |
| FN | unseen_noisy | regex | unseen_0000 | patient_name | Joseph Freeman | None |
| FN | unseen_noisy | regex | unseen_0000 | invoice_number | MP/2022/1092 | None |
| FN | unseen_noisy | regex | unseen_0000 | invoice_date | 2022-10-06 | None |
| FN | unseen_noisy | regex | unseen_0000 | total_amount | 1002.23 | None |
| FN | unseen_noisy | regex | unseen_0000 | tax_amount | 47.73 | None |
| FN | unseen_noisy | regex | unseen_0001 | patient_name | Jason Charles | None |
| FN | unseen_noisy | regex | unseen_0001 | invoice_number | MP/2022/6337 | None |
| FN | unseen_noisy | regex | unseen_0001 | invoice_date | 2022-08-05 | None |
| FN | unseen_noisy | regex | unseen_0001 | total_amount | 1953.99 | None |
| FN | unseen_noisy | regex | unseen_0002 | patient_name | Clayton Davis | None |
| FP+FN | unseen_noisy | regex | unseen_0002 | provider_name | Potter Dental Care | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0002 | invoice_number | B-0006227 | None |
| FN | unseen_noisy | regex | unseen_0002 | invoice_date | 2023-08-31 | None |
| FN | unseen_noisy | regex | unseen_0002 | total_amount | 2032.29 | None |
| FN | unseen_noisy | regex | unseen_0002 | tax_amount | 150.54 | None |
| FN | unseen_noisy | regex | unseen_0003 | patient_name | Roger Clark | None |
| FN | unseen_noisy | regex | unseen_0003 | invoice_number | MP/2023/2755 | None |
| FN | unseen_noisy | regex | unseen_0003 | invoice_date | 2023-07-22 | None |
| FN | unseen_noisy | regex | unseen_0003 | total_amount | 1747.52 | None |
| FN | unseen_noisy | regex | unseen_0003 | tax_amount | 187.23 | None |
| FN | unseen_noisy | regex | unseen_0004 | patient_name | Ian Dean | None |
| FN | unseen_noisy | regex | unseen_0004 | invoice_number | CLM008091 | None |
| FN | unseen_noisy | regex | unseen_0004 | invoice_date | 2022-02-20 | None |
| FN | unseen_noisy | regex | unseen_0004 | total_amount | 1346.07 | None |
| FN | unseen_noisy | regex | unseen_0004 | tax_amount | 144.22 | None |
| FN | unseen_noisy | regex | unseen_0005 | patient_name | Stephanie Walker | None |
| FP+FN | unseen_noisy | regex | unseen_0005 | provider_name | Johnson Dental Care | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0005 | invoice_number | CLM009877 | None |
| FN | unseen_noisy | regex | unseen_0005 | invoice_date | 2023-09-04 | None |
| FN | unseen_noisy | regex | unseen_0005 | total_amount | 232.71 | None |
| FN | unseen_noisy | regex | unseen_0006 | patient_name | Tiffany Norton | None |
| FN | unseen_noisy | regex | unseen_0006 | invoice_number | CLM005971 | None |
| FN | unseen_noisy | regex | unseen_0006 | invoice_date | 2024-05-26 | None |
| FN | unseen_noisy | regex | unseen_0006 | total_amount | 2647.34 | None |
| FN | unseen_noisy | regex | unseen_0006 | tax_amount | 403.83 | None |
| FN | unseen_noisy | regex | unseen_0007 | patient_name | Olivia Lewis | None |
| FN | unseen_noisy | regex | unseen_0007 | invoice_number | CLM003696 | None |
| FN | unseen_noisy | regex | unseen_0007 | invoice_date | 2024-04-12 | None |
| FN | unseen_noisy | regex | unseen_0007 | total_amount | 1555.64 | None |
| FN | unseen_noisy | regex | unseen_0007 | tax_amount | 74.08 | None |
| FN | unseen_noisy | regex | unseen_0008 | patient_name | Christopher Cobb | None |
| FN | unseen_noisy | regex | unseen_0008 | invoice_number | CLM001022 | None |
| FN | unseen_noisy | regex | unseen_0008 | invoice_date | 2023-09-29 | None |
| FN | unseen_noisy | regex | unseen_0008 | total_amount | 3016.47 | None |
| FN | unseen_noisy | regex | unseen_0008 | tax_amount | 460.14 | None |
| FN | unseen_noisy | regex | unseen_0009 | patient_name | Bryan Cox | None |
| FP+FN | unseen_noisy | regex | unseen_0009 | provider_name | Dominguez Hospital | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0009 | invoice_number | INV-2022-03977 | None |
| FN | unseen_noisy | regex | unseen_0009 | invoice_date | 2022-03-25 | None |
| FN | unseen_noisy | regex | unseen_0009 | total_amount | 3301.0 | None |
| FN | unseen_noisy | regex | unseen_0009 | tax_amount | 503.54 | None |
| FN | unseen_noisy | regex | unseen_0010 | patient_name | Christina Manning | None |
| FN | unseen_noisy | regex | unseen_0010 | invoice_number | CLM001583 | None |
| FN | unseen_noisy | regex | unseen_0010 | invoice_date | 2024-09-25 | None |
| FN | unseen_noisy | regex | unseen_0010 | total_amount | 2238.43 | None |
| FN | unseen_noisy | regex | unseen_0010 | tax_amount | 106.59 | None |
| FN | unseen_noisy | regex | unseen_0011 | patient_name | Courtney Thomas | None |
| FN | unseen_noisy | regex | unseen_0011 | invoice_number | CLM008766 | None |
| FN | unseen_noisy | regex | unseen_0011 | invoice_date | 2022-02-19 | None |
| FN | unseen_noisy | regex | unseen_0011 | total_amount | 1271.63 | None |
| FN | unseen_noisy | regex | unseen_0011 | tax_amount | 136.25 | None |
| FN | unseen_noisy | regex | unseen_0012 | patient_name | Scott Burton | None |
| FN | unseen_noisy | regex | unseen_0012 | invoice_number | CLM003117 | None |
| FN | unseen_noisy | regex | unseen_0012 | invoice_date | 2024-03-14 | None |
| FN | unseen_noisy | regex | unseen_0012 | total_amount | 2469.78 | None |
| FN | unseen_noisy | regex | unseen_0012 | tax_amount | 376.75 | None |
| FN | unseen_noisy | regex | unseen_0013 | patient_name | Rachel Hunter | None |
| FP+FN | unseen_noisy | regex | unseen_0013 | provider_name | Barnes Hospital | Physiotherapy sesion |
| FN | unseen_noisy | regex | unseen_0013 | invoice_number | MP/2023/5998 | None |
| FN | unseen_noisy | regex | unseen_0013 | invoice_date | 2023-10-01 | None |
| FN | unseen_noisy | regex | unseen_0013 | total_amount | 1952.25 | None |
| FN | unseen_noisy | regex | unseen_0013 | tax_amount | 297.8 | None |
| FN | unseen_noisy | regex | unseen_0014 | patient_name | James Thompson | None |
| FP+FN | unseen_noisy | regex | unseen_0014 | provider_name | Scott Clinic | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0014 | invoice_number | B-0002855 | None |
| FN | unseen_noisy | regex | unseen_0014 | invoice_date | 2023-08-11 | None |
| FN | unseen_noisy | regex | unseen_0014 | total_amount | 2751.47 | None |
| FN | unseen_noisy | regex | unseen_0014 | tax_amount | 294.8 | None |
| FN | unseen_noisy | regex | unseen_0015 | patient_name | Matthew Carter | None |
| FN | unseen_noisy | regex | unseen_0015 | invoice_number | B-0008382 | None |
| FN | unseen_noisy | regex | unseen_0015 | invoice_date | 2023-01-20 | None |
| FN | unseen_noisy | regex | unseen_0015 | total_amount | 826.46 | None |
| FN | unseen_noisy | regex | unseen_0015 | tax_amount | 126.07 | None |
| FN | unseen_noisy | regex | unseen_0016 | patient_name | Keith Garcia | None |
| FN | unseen_noisy | regex | unseen_0016 | invoice_number | INV-2022-01346 | None |
| FN | unseen_noisy | regex | unseen_0016 | invoice_date | 2022-04-08 | None |
| FN | unseen_noisy | regex | unseen_0016 | total_amount | 1369.95 | None |
| FN | unseen_noisy | regex | unseen_0016 | tax_amount | 146.78 | None |
| FN | unseen_noisy | regex | unseen_0017 | patient_name | Sheena Griffin | None |
| FN | unseen_noisy | regex | unseen_0017 | invoice_number | CLM007512 | None |
| FN | unseen_noisy | regex | unseen_0017 | invoice_date | 2024-02-18 | None |
| FN | unseen_noisy | regex | unseen_0017 | total_amount | 2419.0 | None |
| FN | unseen_noisy | regex | unseen_0018 | patient_name | Christopher Daniel | None |
| FN | unseen_noisy | regex | unseen_0018 | invoice_number | CLM002278 | None |
| FN | unseen_noisy | regex | unseen_0018 | invoice_date | 2023-10-31 | None |
| FN | unseen_noisy | regex | unseen_0018 | total_amount | 1950.29 | None |
| FN | unseen_noisy | regex | unseen_0019 | patient_name | Marissa Delgado | None |
| FN | unseen_noisy | regex | unseen_0019 | invoice_number | B-0009300 | None |
| FN | unseen_noisy | regex | unseen_0019 | invoice_date | 2023-04-30 | None |
| FN | unseen_noisy | regex | unseen_0019 | total_amount | 2622.84 | None |
| FN | unseen_noisy | regex | unseen_0019 | tax_amount | 194.28 | None |
| FN | unseen_noisy | regex | unseen_0020 | patient_name | Grace Nelson | None |
| FN | unseen_noisy | regex | unseen_0020 | invoice_number | INV-2024-03349 | None |
| FN | unseen_noisy | regex | unseen_0020 | invoice_date | 2024-08-13 | None |
| FN | unseen_noisy | regex | unseen_0020 | total_amount | 2701.24 | None |
| FN | unseen_noisy | regex | unseen_0020 | tax_amount | 412.05 | None |
| FN | unseen_noisy | regex | unseen_0021 | patient_name | James Anderson | None |
| FP+FN | unseen_noisy | regex | unseen_0021 | provider_name | Bauer Hospital | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0021 | invoice_number | B-0003784 | None |
| FN | unseen_noisy | regex | unseen_0021 | invoice_date | 2024-03-07 | None |
| FN | unseen_noisy | regex | unseen_0021 | total_amount | 3152.76 | None |
| FN | unseen_noisy | regex | unseen_0021 | tax_amount | 233.54 | None |
| FN | unseen_noisy | regex | unseen_0022 | patient_name | Tony Moran | None |
| FP+FN | unseen_noisy | regex | unseen_0022 | provider_name | Cunningham Physiotherapy | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0022 | invoice_number | INV-2023-03984 | None |
| FN | unseen_noisy | regex | unseen_0022 | invoice_date | 2023-05-11 | None |
| FN | unseen_noisy | regex | unseen_0022 | total_amount | 1760.25 | None |
| FN | unseen_noisy | regex | unseen_0022 | tax_amount | 268.51 | None |
| FN | unseen_noisy | regex | unseen_0023 | patient_name | Cynthia Taylor | None |
| FP+FN | unseen_noisy | regex | unseen_0023 | provider_name | Gallagher Dental Care | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0023 | invoice_number | MP/2023/5769 | None |
| FN | unseen_noisy | regex | unseen_0023 | invoice_date | 2023-03-06 | None |
| FN | unseen_noisy | regex | unseen_0023 | total_amount | 1884.2 | None |
| FN | unseen_noisy | regex | unseen_0023 | tax_amount | 139.57 | None |
| FN | unseen_noisy | regex | unseen_0024 | patient_name | John Schultz | None |
| FP+FN | unseen_noisy | regex | unseen_0024 | provider_name | Whitaker Physiotherapy | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0024 | invoice_number | CLM004669 | None |
| FN | unseen_noisy | regex | unseen_0024 | invoice_date | 2023-07-23 | None |
| FN | unseen_noisy | regex | unseen_0024 | total_amount | 1366.1 | None |
| FN | unseen_noisy | regex | unseen_0024 | tax_amount | 65.05 | None |
| FN | unseen_noisy | regex | unseen_0025 | patient_name | John Austin | None |
| FN | unseen_noisy | regex | unseen_0025 | invoice_number | B-0002197 | None |
| FN | unseen_noisy | regex | unseen_0025 | invoice_date | 2023-05-17 | None |
| FN | unseen_noisy | regex | unseen_0025 | total_amount | 649.59 | None |
| FN | unseen_noisy | regex | unseen_0026 | patient_name | David Mitchell | None |
| FP+FN | unseen_noisy | regex | unseen_0026 | provider_name | Wilson Medical Center | Physiotherapy session |
| FN | unseen_noisy | regex | unseen_0026 | invoice_number | MP/2023/2716 | None |
| FN | unseen_noisy | regex | unseen_0026 | invoice_date | 2023-12-13 | None |
| FN | unseen_noisy | regex | unseen_0026 | total_amount | 3437.42 | None |
| FN | unseen_noisy | regex | unseen_0026 | tax_amount | 254.62 | None |
| FN | unseen_noisy | regex | unseen_0027 | patient_name | Peter Sharp | None |
| FN | unseen_noisy | regex | unseen_0027 | invoice_number | B-0007398 | None |
| FN | unseen_noisy | regex | unseen_0027 | invoice_date | 2023-05-25 | None |
| FN | unseen_noisy | regex | unseen_0027 | total_amount | 1501.87 | None |
| FN | unseen_noisy | regex | unseen_0027 | tax_amount | 71.52 | None |
| FN | unseen_noisy | regex | unseen_0028 | patient_name | Beth Morgan | None |
| FN | unseen_noisy | regex | unseen_0028 | invoice_number | CLM007822 | None |
| FN | unseen_noisy | regex | unseen_0028 | invoice_date | 2024-05-25 | None |
| FN | unseen_noisy | regex | unseen_0028 | total_amount | 2363.06 | None |
| FN | unseen_noisy | regex | unseen_0028 | tax_amount | 360.47 | None |
| FN | unseen_noisy | regex | unseen_0029 | patient_name | Lauren Nguyen | None |
| FN | unseen_noisy | regex | unseen_0029 | invoice_number | INV-2022-04021 | None |
| FN | unseen_noisy | regex | unseen_0029 | invoice_date | 2022-12-15 | None |
| FN | unseen_noisy | regex | unseen_0029 | total_amount | 1416.77 | None |
| FN | unseen_noisy | regex | unseen_0029 | tax_amount | 216.12 | None |
| FN | unseen_noisy | layout | unseen_0000 | patient_name | Joseph Freeman | None |
| FN | unseen_noisy | layout | unseen_0000 | invoice_number | MP/2022/1092 | None |
| FN | unseen_noisy | layout | unseen_0000 | invoice_date | 2022-10-06 | None |
| FN | unseen_noisy | layout | unseen_0000 | total_amount | 1002.23 | None |
| FN | unseen_noisy | layout | unseen_0000 | tax_amount | 47.73 | None |
| FN | unseen_noisy | layout | unseen_0001 | patient_name | Jason Charles | None |
| FN | unseen_noisy | layout | unseen_0001 | invoice_number | MP/2022/6337 | None |
| FN | unseen_noisy | layout | unseen_0001 | invoice_date | 2022-08-05 | None |
| FN | unseen_noisy | layout | unseen_0001 | total_amount | 1953.99 | None |
| FN | unseen_noisy | layout | unseen_0002 | patient_name | Clayton Davis | None |
| FN | unseen_noisy | layout | unseen_0002 | invoice_number | B-0006227 | None |
| FN | unseen_noisy | layout | unseen_0002 | invoice_date | 2023-08-31 | None |
| FN | unseen_noisy | layout | unseen_0002 | total_amount | 2032.29 | None |
| FN | unseen_noisy | layout | unseen_0002 | tax_amount | 150.54 | None |
| FN | unseen_noisy | layout | unseen_0003 | patient_name | Roger Clark | None |
| FN | unseen_noisy | layout | unseen_0003 | invoice_number | MP/2023/2755 | None |
| FN | unseen_noisy | layout | unseen_0003 | invoice_date | 2023-07-22 | None |
| FN | unseen_noisy | layout | unseen_0003 | total_amount | 1747.52 | None |
| FN | unseen_noisy | layout | unseen_0003 | tax_amount | 187.23 | None |
| FN | unseen_noisy | layout | unseen_0004 | patient_name | Ian Dean | None |
| FN | unseen_noisy | layout | unseen_0004 | invoice_number | CLM008091 | None |
| FN | unseen_noisy | layout | unseen_0004 | invoice_date | 2022-02-20 | None |
| FN | unseen_noisy | layout | unseen_0004 | total_amount | 1346.07 | None |
| FN | unseen_noisy | layout | unseen_0004 | tax_amount | 144.22 | None |
| FN | unseen_noisy | layout | unseen_0005 | patient_name | Stephanie Walker | None |
| FP+FN | unseen_noisy | layout | unseen_0005 | provider_name | Johnson Dental Care | Physiotherapy session |
| FN | unseen_noisy | layout | unseen_0005 | invoice_number | CLM009877 | None |
| FN | unseen_noisy | layout | unseen_0005 | invoice_date | 2023-09-04 | None |
| FN | unseen_noisy | layout | unseen_0005 | total_amount | 232.71 | None |
| FN | unseen_noisy | layout | unseen_0006 | patient_name | Tiffany Norton | None |
| FN | unseen_noisy | layout | unseen_0006 | invoice_number | CLM005971 | None |
| FN | unseen_noisy | layout | unseen_0006 | invoice_date | 2024-05-26 | None |
| FN | unseen_noisy | layout | unseen_0006 | total_amount | 2647.34 | None |
| FN | unseen_noisy | layout | unseen_0006 | tax_amount | 403.83 | None |
| FN | unseen_noisy | layout | unseen_0007 | patient_name | Olivia Lewis | None |
| FN | unseen_noisy | layout | unseen_0007 | invoice_number | CLM003696 | None |
| FN | unseen_noisy | layout | unseen_0007 | invoice_date | 2024-04-12 | None |
| FN | unseen_noisy | layout | unseen_0007 | total_amount | 1555.64 | None |
| FN | unseen_noisy | layout | unseen_0007 | tax_amount | 74.08 | None |
| FN | unseen_noisy | layout | unseen_0008 | patient_name | Christopher Cobb | None |
| FN | unseen_noisy | layout | unseen_0008 | invoice_number | CLM001022 | None |
| FN | unseen_noisy | layout | unseen_0008 | invoice_date | 2023-09-29 | None |
| FN | unseen_noisy | layout | unseen_0008 | total_amount | 3016.47 | None |
| FN | unseen_noisy | layout | unseen_0008 | tax_amount | 460.14 | None |
| FN | unseen_noisy | layout | unseen_0009 | patient_name | Bryan Cox | None |
| FN | unseen_noisy | layout | unseen_0009 | invoice_number | INV-2022-03977 | None |
| FN | unseen_noisy | layout | unseen_0009 | invoice_date | 2022-03-25 | None |
| FN | unseen_noisy | layout | unseen_0009 | total_amount | 3301.0 | None |
| FN | unseen_noisy | layout | unseen_0009 | tax_amount | 503.54 | None |
| FN | unseen_noisy | layout | unseen_0010 | patient_name | Christina Manning | None |
| FN | unseen_noisy | layout | unseen_0010 | invoice_number | CLM001583 | None |
| FN | unseen_noisy | layout | unseen_0010 | invoice_date | 2024-09-25 | None |
| FN | unseen_noisy | layout | unseen_0010 | total_amount | 2238.43 | None |
| FN | unseen_noisy | layout | unseen_0010 | tax_amount | 106.59 | None |
| FN | unseen_noisy | layout | unseen_0011 | patient_name | Courtney Thomas | None |
| FN | unseen_noisy | layout | unseen_0011 | invoice_number | CLM008766 | None |
| FN | unseen_noisy | layout | unseen_0011 | invoice_date | 2022-02-19 | None |
| FN | unseen_noisy | layout | unseen_0011 | total_amount | 1271.63 | None |
| FN | unseen_noisy | layout | unseen_0011 | tax_amount | 136.25 | None |
| FN | unseen_noisy | layout | unseen_0012 | patient_name | Scott Burton | None |
| FN | unseen_noisy | layout | unseen_0012 | invoice_number | CLM003117 | None |
| FN | unseen_noisy | layout | unseen_0012 | invoice_date | 2024-03-14 | None |
| FN | unseen_noisy | layout | unseen_0012 | total_amount | 2469.78 | None |
| FN | unseen_noisy | layout | unseen_0012 | tax_amount | 376.75 | None |
| FN | unseen_noisy | layout | unseen_0013 | patient_name | Rachel Hunter | None |
| FN | unseen_noisy | layout | unseen_0013 | invoice_number | MP/2023/5998 | None |
| FN | unseen_noisy | layout | unseen_0013 | invoice_date | 2023-10-01 | None |
| FN | unseen_noisy | layout | unseen_0013 | total_amount | 1952.25 | None |
| FN | unseen_noisy | layout | unseen_0013 | tax_amount | 297.8 | None |
| FN | unseen_noisy | layout | unseen_0014 | patient_name | James Thompson | None |
| FP+FN | unseen_noisy | layout | unseen_0014 | provider_name | Scott Clinic | Physiotherapy session |
| FN | unseen_noisy | layout | unseen_0014 | invoice_number | B-0002855 | None |
| FN | unseen_noisy | layout | unseen_0014 | invoice_date | 2023-08-11 | None |
| FN | unseen_noisy | layout | unseen_0014 | total_amount | 2751.47 | None |
| FN | unseen_noisy | layout | unseen_0014 | tax_amount | 294.8 | None |
| FN | unseen_noisy | layout | unseen_0015 | patient_name | Matthew Carter | None |
| FN | unseen_noisy | layout | unseen_0015 | invoice_number | B-0008382 | None |
| FN | unseen_noisy | layout | unseen_0015 | invoice_date | 2023-01-20 | None |
| FN | unseen_noisy | layout | unseen_0015 | total_amount | 826.46 | None |
| FN | unseen_noisy | layout | unseen_0015 | tax_amount | 126.07 | None |
| FN | unseen_noisy | layout | unseen_0016 | patient_name | Keith Garcia | None |
| FN | unseen_noisy | layout | unseen_0016 | invoice_number | INV-2022-01346 | None |
| FN | unseen_noisy | layout | unseen_0016 | invoice_date | 2022-04-08 | None |
| FN | unseen_noisy | layout | unseen_0016 | total_amount | 1369.95 | None |
| FN | unseen_noisy | layout | unseen_0016 | tax_amount | 146.78 | None |
| FN | unseen_noisy | layout | unseen_0017 | patient_name | Sheena Griffin | None |
| FN | unseen_noisy | layout | unseen_0017 | invoice_number | CLM007512 | None |
| FN | unseen_noisy | layout | unseen_0017 | invoice_date | 2024-02-18 | None |
| FN | unseen_noisy | layout | unseen_0017 | total_amount | 2419.0 | None |
| FN | unseen_noisy | layout | unseen_0018 | patient_name | Christopher Daniel | None |
| FN | unseen_noisy | layout | unseen_0018 | invoice_number | CLM002278 | None |
| FN | unseen_noisy | layout | unseen_0018 | invoice_date | 2023-10-31 | None |
| FN | unseen_noisy | layout | unseen_0018 | total_amount | 1950.29 | None |
| FN | unseen_noisy | layout | unseen_0019 | patient_name | Marissa Delgado | None |
| FN | unseen_noisy | layout | unseen_0019 | invoice_number | B-0009300 | None |
| FN | unseen_noisy | layout | unseen_0019 | invoice_date | 2023-04-30 | None |
| FN | unseen_noisy | layout | unseen_0019 | total_amount | 2622.84 | None |
| FN | unseen_noisy | layout | unseen_0019 | tax_amount | 194.28 | None |
| FN | unseen_noisy | layout | unseen_0020 | patient_name | Grace Nelson | None |
| FN | unseen_noisy | layout | unseen_0020 | invoice_number | INV-2024-03349 | None |
| FN | unseen_noisy | layout | unseen_0020 | invoice_date | 2024-08-13 | None |
| FN | unseen_noisy | layout | unseen_0020 | total_amount | 2701.24 | None |
| FN | unseen_noisy | layout | unseen_0020 | tax_amount | 412.05 | None |
| FN | unseen_noisy | layout | unseen_0021 | patient_name | James Anderson | None |
| FN | unseen_noisy | layout | unseen_0021 | invoice_number | B-0003784 | None |
| FN | unseen_noisy | layout | unseen_0021 | invoice_date | 2024-03-07 | None |
| FN | unseen_noisy | layout | unseen_0021 | total_amount | 3152.76 | None |
| FN | unseen_noisy | layout | unseen_0021 | tax_amount | 233.54 | None |
| FN | unseen_noisy | layout | unseen_0022 | patient_name | Tony Moran | None |
| FN | unseen_noisy | layout | unseen_0022 | invoice_number | INV-2023-03984 | None |
| FN | unseen_noisy | layout | unseen_0022 | invoice_date | 2023-05-11 | None |
| FN | unseen_noisy | layout | unseen_0022 | total_amount | 1760.25 | None |
| FN | unseen_noisy | layout | unseen_0022 | tax_amount | 268.51 | None |
| FN | unseen_noisy | layout | unseen_0023 | patient_name | Cynthia Taylor | None |
| FN | unseen_noisy | layout | unseen_0023 | invoice_number | MP/2023/5769 | None |
| FN | unseen_noisy | layout | unseen_0023 | invoice_date | 2023-03-06 | None |
| FN | unseen_noisy | layout | unseen_0023 | total_amount | 1884.2 | None |
| FN | unseen_noisy | layout | unseen_0023 | tax_amount | 139.57 | None |
| FN | unseen_noisy | layout | unseen_0024 | patient_name | John Schultz | None |
| FN | unseen_noisy | layout | unseen_0024 | invoice_number | CLM004669 | None |
| FN | unseen_noisy | layout | unseen_0024 | invoice_date | 2023-07-23 | None |
| FN | unseen_noisy | layout | unseen_0024 | total_amount | 1366.1 | None |
| FN | unseen_noisy | layout | unseen_0024 | tax_amount | 65.05 | None |
| FN | unseen_noisy | layout | unseen_0025 | patient_name | John Austin | None |
| FN | unseen_noisy | layout | unseen_0025 | invoice_number | B-0002197 | None |
| FN | unseen_noisy | layout | unseen_0025 | invoice_date | 2023-05-17 | None |
| FN | unseen_noisy | layout | unseen_0025 | total_amount | 649.59 | None |
| FN | unseen_noisy | layout | unseen_0026 | patient_name | David Mitchell | None |
| FP+FN | unseen_noisy | layout | unseen_0026 | provider_name | Wilson Medical Center | Physiotherapy session |
| FN | unseen_noisy | layout | unseen_0026 | invoice_number | MP/2023/2716 | None |
| FN | unseen_noisy | layout | unseen_0026 | invoice_date | 2023-12-13 | None |
| FN | unseen_noisy | layout | unseen_0026 | total_amount | 3437.42 | None |
| FN | unseen_noisy | layout | unseen_0026 | tax_amount | 254.62 | None |
| FN | unseen_noisy | layout | unseen_0027 | patient_name | Peter Sharp | None |
| FN | unseen_noisy | layout | unseen_0027 | invoice_number | B-0007398 | None |
| FN | unseen_noisy | layout | unseen_0027 | invoice_date | 2023-05-25 | None |
| FN | unseen_noisy | layout | unseen_0027 | total_amount | 1501.87 | None |
| FN | unseen_noisy | layout | unseen_0027 | tax_amount | 71.52 | None |
| FN | unseen_noisy | layout | unseen_0028 | patient_name | Beth Morgan | None |
| FN | unseen_noisy | layout | unseen_0028 | invoice_number | CLM007822 | None |
| FN | unseen_noisy | layout | unseen_0028 | invoice_date | 2024-05-25 | None |
| FN | unseen_noisy | layout | unseen_0028 | total_amount | 2363.06 | None |
| FN | unseen_noisy | layout | unseen_0028 | tax_amount | 360.47 | None |
| FN | unseen_noisy | layout | unseen_0029 | patient_name | Lauren Nguyen | None |
| FN | unseen_noisy | layout | unseen_0029 | invoice_number | INV-2022-04021 | None |
| FN | unseen_noisy | layout | unseen_0029 | invoice_date | 2022-12-15 | None |
| FN | unseen_noisy | layout | unseen_0029 | total_amount | 1416.77 | None |
| FN | unseen_noisy | layout | unseen_0029 | tax_amount | 216.12 | None |
| FN | unseen_noisy | ml | unseen_0000 | patient_name | Joseph Freeman | None |
| FN | unseen_noisy | ml | unseen_0000 | invoice_date | 2022-10-06 | None |
| FN | unseen_noisy | ml | unseen_0000 | tax_amount | 47.73 | None |
| FN | unseen_noisy | ml | unseen_0001 | patient_name | Jason Charles | None |
| FP+FN | unseen_noisy | ml | unseen_0001 | provider_name | Love Family Practice | Family Practice |
| FN | unseen_noisy | ml | unseen_0001 | invoice_number | MP/2022/6337 | None |
| FN | unseen_noisy | ml | unseen_0001 | invoice_date | 2022-08-05 | None |
| FN | unseen_noisy | ml | unseen_0001 | total_amount | 1953.99 | None |
| FN | unseen_noisy | ml | unseen_0002 | patient_name | Clayton Davis | None |
| FP+FN | unseen_noisy | ml | unseen_0002 | provider_name | Potter Dental Care | Dental Care |
| FP+FN | unseen_noisy | ml | unseen_0002 | total_amount | 2032.29 | 1881.75 |
| FN | unseen_noisy | ml | unseen_0002 | tax_amount | 150.54 | None |
| FN | unseen_noisy | ml | unseen_0003 | patient_name | Roger Clark | None |
| FP+FN | unseen_noisy | ml | unseen_0003 | provider_name | Cruz Diagnostics | Diagnostics |
| FN | unseen_noisy | ml | unseen_0003 | invoice_date | 2023-07-22 | None |
| FP+FN | unseen_noisy | ml | unseen_0003 | total_amount | 1747.52 | 1560.29 |
| FN | unseen_noisy | ml | unseen_0003 | tax_amount | 187.23 | None |
| FN | unseen_noisy | ml | unseen_0004 | patient_name | Ian Dean | None |
| FN | unseen_noisy | ml | unseen_0004 | provider_name | Williams Health Partners | None |
| FN | unseen_noisy | ml | unseen_0004 | invoice_date | 2022-02-20 | None |
| FP+FN | unseen_noisy | ml | unseen_0004 | total_amount | 1346.07 | 1201.85 |
| FN | unseen_noisy | ml | unseen_0004 | tax_amount | 144.22 | None |
| FN | unseen_noisy | ml | unseen_0005 | patient_name | Stephanie Walker | None |
| FP+FN | unseen_noisy | ml | unseen_0005 | provider_name | Johnson Dental Care | Dental Care |
| FN | unseen_noisy | ml | unseen_0005 | invoice_date | 2023-09-04 | None |
| FN | unseen_noisy | ml | unseen_0005 | total_amount | 232.71 | None |
| FN | unseen_noisy | ml | unseen_0006 | patient_name | Tiffany Norton | None |
| FP+FN | unseen_noisy | ml | unseen_0006 | provider_name | Martin Family Practice | Family Practice |
| FN | unseen_noisy | ml | unseen_0006 | total_amount | 2647.34 | None |
| FN | unseen_noisy | ml | unseen_0006 | tax_amount | 403.83 | None |
| FN | unseen_noisy | ml | unseen_0007 | patient_name | Olivia Lewis | None |
| FP+FN | unseen_noisy | ml | unseen_0007 | provider_name | Finley Health Partners | Health Partners |
| FN | unseen_noisy | ml | unseen_0007 | invoice_date | 2024-04-12 | None |
| FP+FN | unseen_noisy | ml | unseen_0007 | total_amount | 1555.64 | 1481.56 |
| FN | unseen_noisy | ml | unseen_0007 | tax_amount | 74.08 | None |
| FN | unseen_noisy | ml | unseen_0008 | patient_name | Christopher Cobb | None |
| FP+FN | unseen_noisy | ml | unseen_0008 | provider_name | Hudson Dental Care | Dental Care |
| FN | unseen_noisy | ml | unseen_0008 | invoice_date | 2023-09-29 | None |
| FN | unseen_noisy | ml | unseen_0008 | tax_amount | 460.14 | None |
| FN | unseen_noisy | ml | unseen_0009 | patient_name | Bryan Cox | None |
| FN | unseen_noisy | ml | unseen_0009 | provider_name | Dominguez Hospital | None |
| FP+FN | unseen_noisy | ml | unseen_0009 | total_amount | 3301.0 | 2797.46 |
| FN | unseen_noisy | ml | unseen_0009 | tax_amount | 503.54 | None |
| FN | unseen_noisy | ml | unseen_0010 | patient_name | Christina Manning | None |
| FP+FN | unseen_noisy | ml | unseen_0010 | provider_name | Franklin Clinic | Clinic |
| FN | unseen_noisy | ml | unseen_0010 | invoice_date | 2024-09-25 | None |
| FP+FN | unseen_noisy | ml | unseen_0010 | total_amount | 2238.43 | 2131.84 |
| FN | unseen_noisy | ml | unseen_0010 | tax_amount | 106.59 | None |
| FN | unseen_noisy | ml | unseen_0011 | patient_name | Courtney Thomas | None |
| FN | unseen_noisy | ml | unseen_0011 | provider_name | Cunningham Physiotherapy | None |
| FN | unseen_noisy | ml | unseen_0011 | invoice_date | 2022-02-19 | None |
| FP+FN | unseen_noisy | ml | unseen_0011 | total_amount | 1271.63 | 1135.38 |
| FN | unseen_noisy | ml | unseen_0011 | tax_amount | 136.25 | None |
| FN | unseen_noisy | ml | unseen_0012 | patient_name | Scott Burton | None |
| FP+FN | unseen_noisy | ml | unseen_0012 | provider_name | Shaw Dental Care | Dental Care |
| FN | unseen_noisy | ml | unseen_0012 | invoice_date | 2024-03-14 | None |
| FN | unseen_noisy | ml | unseen_0012 | total_amount | 2469.78 | None |
| FN | unseen_noisy | ml | unseen_0012 | tax_amount | 376.75 | None |
| FN | unseen_noisy | ml | unseen_0013 | patient_name | Rachel Hunter | None |
| FN | unseen_noisy | ml | unseen_0013 | provider_name | Barnes Hospital | None |
| FN | unseen_noisy | ml | unseen_0013 | invoice_date | 2023-10-01 | None |
| FP+FN | unseen_noisy | ml | unseen_0013 | total_amount | 1952.25 | 1654.45 |
| FN | unseen_noisy | ml | unseen_0013 | tax_amount | 297.8 | None |
| FN | unseen_noisy | ml | unseen_0014 | patient_name | James Thompson | None |
| FP+FN | unseen_noisy | ml | unseen_0014 | provider_name | Scott Clinic | Clinic |
| FN | unseen_noisy | ml | unseen_0014 | invoice_date | 2023-08-11 | None |
| FN | unseen_noisy | ml | unseen_0014 | tax_amount | 294.8 | None |
| FN | unseen_noisy | ml | unseen_0015 | patient_name | Matthew Carter | None |
| FP+FN | unseen_noisy | ml | unseen_0015 | provider_name | Fry Dental Care | Dental Care |
| FN | unseen_noisy | ml | unseen_0015 | invoice_date | 2023-01-20 | None |
| FN | unseen_noisy | ml | unseen_0015 | total_amount | 826.46 | None |
| FN | unseen_noisy | ml | unseen_0015 | tax_amount | 126.07 | None |
| FN | unseen_noisy | ml | unseen_0016 | patient_name | Keith Garcia | None |
| FP+FN | unseen_noisy | ml | unseen_0016 | provider_name | Randall Medical Center | Center |
| FN | unseen_noisy | ml | unseen_0016 | total_amount | 1369.95 | None |
| FN | unseen_noisy | ml | unseen_0016 | tax_amount | 146.78 | None |
| FN | unseen_noisy | ml | unseen_0017 | patient_name | Sheena Griffin | None |
| FP+FN | unseen_noisy | ml | unseen_0017 | provider_name | Ramos Dental Care | Dental Care |
| FN | unseen_noisy | ml | unseen_0018 | patient_name | Christopher Daniel | None |
| FN | unseen_noisy | ml | unseen_0018 | invoice_number | CLM002278 | None |
| FN | unseen_noisy | ml | unseen_0018 | invoice_date | 2023-10-31 | None |
| FN | unseen_noisy | ml | unseen_0018 | total_amount | 1950.29 | None |
| FN | unseen_noisy | ml | unseen_0019 | patient_name | Marissa Delgado | None |
| FP+FN | unseen_noisy | ml | unseen_0019 | provider_name | Jackson Health Partners | Health Partners |
| FP+FN | unseen_noisy | ml | unseen_0019 | total_amount | 2622.84 | 2428.56 |
| FN | unseen_noisy | ml | unseen_0019 | tax_amount | 194.28 | None |
| FN | unseen_noisy | ml | unseen_0020 | patient_name | Grace Nelson | None |
| FN | unseen_noisy | ml | unseen_0020 | provider_name | Nunez Family Practice | None |
| FN | unseen_noisy | ml | unseen_0020 | invoice_date | 2024-08-13 | None |
| FN | unseen_noisy | ml | unseen_0020 | total_amount | 2701.24 | None |
| FN | unseen_noisy | ml | unseen_0020 | tax_amount | 412.05 | None |
| FN | unseen_noisy | ml | unseen_0021 | patient_name | James Anderson | None |
| FN | unseen_noisy | ml | unseen_0021 | provider_name | Bauer Hospital | None |
| FP+FN | unseen_noisy | ml | unseen_0021 | total_amount | 3152.76 | 2919.22 |
| FN | unseen_noisy | ml | unseen_0021 | tax_amount | 233.54 | None |
| FN | unseen_noisy | ml | unseen_0022 | patient_name | Tony Moran | None |
| FN | unseen_noisy | ml | unseen_0022 | provider_name | Cunningham Physiotherapy | None |
| FN | unseen_noisy | ml | unseen_0022 | invoice_number | INV-2023-03984 | None |
| FN | unseen_noisy | ml | unseen_0022 | invoice_date | 2023-05-11 | None |
| FN | unseen_noisy | ml | unseen_0022 | total_amount | 1760.25 | None |
| FN | unseen_noisy | ml | unseen_0022 | tax_amount | 268.51 | None |
| FN | unseen_noisy | ml | unseen_0023 | patient_name | Cynthia Taylor | None |
| FP+FN | unseen_noisy | ml | unseen_0023 | provider_name | Gallagher Dental Care | Care |
| FN | unseen_noisy | ml | unseen_0023 | invoice_date | 2023-03-06 | None |
| FN | unseen_noisy | ml | unseen_0023 | tax_amount | 139.57 | None |
| FN | unseen_noisy | ml | unseen_0024 | patient_name | John Schultz | None |
| FP+FN | unseen_noisy | ml | unseen_0024 | provider_name | Whitaker Physiotherapy | Whitaker |
| FN | unseen_noisy | ml | unseen_0024 | invoice_date | 2023-07-23 | None |
| FN | unseen_noisy | ml | unseen_0024 | tax_amount | 65.05 | None |
| FN | unseen_noisy | ml | unseen_0025 | patient_name | John Austin | None |
| FN | unseen_noisy | ml | unseen_0025 | provider_name | Bell Family Practice | None |
| FN | unseen_noisy | ml | unseen_0025 | invoice_date | 2023-05-17 | None |
| FN | unseen_noisy | ml | unseen_0025 | total_amount | 649.59 | None |
| FN | unseen_noisy | ml | unseen_0026 | patient_name | David Mitchell | None |
| FP+FN | unseen_noisy | ml | unseen_0026 | provider_name | Wilson Medical Center | Center |
| FP+FN | unseen_noisy | ml | unseen_0026 | total_amount | 3437.42 | 3182.8 |
| FN | unseen_noisy | ml | unseen_0026 | tax_amount | 254.62 | None |
| FN | unseen_noisy | ml | unseen_0027 | patient_name | Peter Sharp | None |
| FN | unseen_noisy | ml | unseen_0027 | invoice_date | 2023-05-25 | None |
| FN | unseen_noisy | ml | unseen_0027 | tax_amount | 71.52 | None |
| FN | unseen_noisy | ml | unseen_0028 | patient_name | Beth Morgan | None |
| FP+FN | unseen_noisy | ml | unseen_0028 | provider_name | Hicks Medical Center | Medical Center |
| FP+FN | unseen_noisy | ml | unseen_0028 | total_amount | 2363.06 | 2002.59 |
| FN | unseen_noisy | ml | unseen_0028 | tax_amount | 360.47 | None |
| FN | unseen_noisy | ml | unseen_0029 | patient_name | Lauren Nguyen | None |
| FN | unseen_noisy | ml | unseen_0029 | invoice_date | 2022-12-15 | None |
| FN | unseen_noisy | ml | unseen_0029 | tax_amount | 216.12 | None |
