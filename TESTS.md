# Tests

Run: python -m pytest -q. Counts and sums are exact; money tolerance 0.01.

| feature | case | check | expected |
|---------|------|-------|----------|
| 1 | normal | Load samples/invoices.csv | 5 rows, 5 columns |
| 1 | normal | Load samples/invoice.pdf | Text contains "INV-1006" and "480.00" |
| 1 | edge | CSV row with amount 0 (INV-1003) | Kept as 0, not treated as missing |
| 1 | edge | CSV row with empty currency (INV-1004) | Reported as missing, not guessed |
| 1 | failure | Empty file | Clear error |
| 2 | normal | Fake client returns text | Same text and token counts returned |
| 2 | edge | First call fails, second works | Result returned after one retry |
| 2 | failure | Both calls fail | Clear error; key not shown |
| 3 | normal | Upload sample CSV and run (manual) | Answer visible |
| 3 | edge | Run with no file (manual) | Asks for a file |
| 3 | failure | API error (manual) | Error message, no traceback |
| 4 | normal | Answer "total is 2200.50" for sample CSV, sum computed in code | Passes |
| 4 | edge | Answer contains 0 | Found in source |
| 4 | failure | Answer contains 9999 | Flagged |

## Task 1 (tests/test_deck.py)

| feature | case | check | expected |
|---------|------|-------|----------|
| 5 | normal | Joined rows, total credits | 52,070; 2,739,724.96 (+-0.01) |
| 5 | failure | Event without a team | None |
| 6 | normal | Week of 14 Sept; WF-027 runs | 347k; 672, then 5 |
| 6 | normal | WF-118 after / before model change | 3.0x |
| 7 | manual | 7 slides, nothing cut off, no user IDs | Pass |
