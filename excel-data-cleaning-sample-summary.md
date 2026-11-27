# Excel Data Cleaning — Before / After Sample Summary

**Sample work — created as a portfolio sample, not client work**
Author: Ayesha Madni — BS IT
Related gig: I will clean Excel data, remove duplicates and organize Google Sheets
https://www.fiverr.com/ashu1239/clean-excel-data-and-organize-your-spreadsheets-professionally

This summary describes a small fictional sample file made to demonstrate data cleaning. The names and emails are made-up sample data (example.com addresses) — not a real client file. No client, review, or earnings claims are made.

Source files (actual, on disk):
- Before: `excel-sample-before.csv` (254 bytes)
- After: `excel-sample-after.csv` (153 bytes)
- Before/after image: `fiverr-excel-before-after-sample.jpg` (131K, 1280×769)
- Generator script: `make_excel_sample.py`

## Actual numbers (counted from the CSV files)

- Before file: 6 lines total = 1 header row + **5 data rows**, 4 columns (Name, Email, Date, Amount)
- After file: 4 lines total = 1 header row + **3 data rows**, same 4 columns
- **Duplicates removed: 2** — "Ali Raza / ali@example.com" appeared twice and "Sara Khan / sara@example.com" appeared twice in the before file; each is kept once in the after file
- Result: 5 messy rows → 3 clean, unique rows

## What was cleaned

1. **Duplicates removed (2)** — repeated Ali Raza and Sara Khan rows merged to one row each.
2. **Extra spaces trimmed** — " ali raza " (leading/trailing spaces) and "Sara  Khan" (double space) fixed.
3. **Names in proper case** — "ali raza" → "Ali Raza", "OMAR FAROOQ" → "Omar Farooq".
4. **Emails fixed and lowercased** — "ALI@EXAMPLE.COM" → "ali@example.com"; typo "omar@@example.com" (double @) → "omar@example.com".
5. **Dates standardized to YYYY-MM-DD** — before file had 5 different date formats in 5 rows: `01/02/2026`, `2026-02-03`, `02-01-2026`, `Feb 4 2026`, `03/02/2026`. After file: `2026-02-01`, `2026-02-04`, `2026-02-03` — one consistent format.
6. **Amounts made numeric** — before: `Rs 1,500`, `1500`, `1500.00`, (blank), `Rs.1500`. After: plain numbers `1500`, with the blank amount shown as `-` so the empty value is visible instead of silently missing.
7. **Sorted alphabetically by name** in the after file: Ali Raza, Omar Farooq, Sara Khan.

## Before (5 data rows, as in the file)

| Name | Email | Date | Amount |
|---|---|---|---|
|  ali raza  | ALI@EXAMPLE.COM | 01/02/2026 | Rs 1,500 |
| Sara Khan | sara@example.com | 2026-02-03 | 1500 |
| ali raza | ali@example.com | 02-01-2026 | 1500.00 |
| OMAR FAROOQ | omar@@example.com | Feb 4 2026 | (blank) |
| Sara  Khan | sara@example.com | 03/02/2026 | Rs.1500 |

## After (3 data rows, as in the file)

| Name | Email | Date | Amount |
|---|---|---|---|
| Ali Raza | ali@example.com | 2026-02-01 | 1500 |
| Omar Farooq | omar@example.com | 2026-02-04 | - |
| Sara Khan | sara@example.com | 2026-02-03 | 1500 |

## Note on scale

This is a deliberately small 5-row demo so every fix is visible at a glance. The same cleaning steps (dedupe, trim, case, email fixes, date standardization, numeric amounts, sorting) apply to larger Excel/Google Sheets files in the gig.

*Sample work — created as a portfolio sample, not client work.*
*Author: Ayesha Madni — BS IT*
