# 8. Testing Report

`python -m unittest discover -s tests -v` → **16 tests, all passing.**

| Area | What is verified | Result |
|------|------------------|--------|
| Imported datasets | Raw file has 154 rows, 4 duplicates, 3 out-of-range marks; generator is reproducible | Pass |
| Cleaning | Duplicates removed, `%` stripped, invalid → missing → filled, text standardised; no missing values or out-of-range marks remain; IDs unique | Pass |
| Fill logic | Missing value replaced by the department median (hand-made 4-student set) | Pass |
| Grades | Boundaries 90 / 89.99 / 80 / 70 / 60 / 50 / 49.99, NaN handling | Pass |
| Statistical calculations | NumPy mean, median, max, min, std on a hand-made matrix equal manual results (e.g. std of 90, 80, 50, 30 = √(2275/3) = 27.54) | Pass |
| NumPy ↔ Pandas | Subject means and overall mean agree on the full dataset | Pass |
| Pandas analysis | Summary, grade distribution, department/semester grouping, toppers, support list | Pass |
| Reports | All 7 report files are written | Pass |
| Dashboard / charts | Generated on every `run_all.py` run and inspected visually (see `screenshots/`) | Pass (manual) |

## Manual verification
Student S001: marks 41.8, 46.4, 61.2, 46.5, 43.3 → sum 239.2 → average 47.84 → grade F. The Pandas output, the NumPy output (notebook 01, last cell) and the hand calculation agree.

## Issues found while testing
- A test expectation of mine (standard deviation) was miscalculated by hand; the code was correct and the test was fixed after recomputing √(2275/3).
- A first version of the grade count plot drew very thin bars (an effect of `hue`); fixed with `dodge=False`.
- The insight sentence called r = 0.51 “strong”; thresholds were changed (> 0.7 strong, > 0.4 moderate).
