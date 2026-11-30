# 5. Analysis Methodology, NumPy and Pandas Implementation

**Workflow:** inspect → clean → NumPy statistics → Pandas exploration → visualise → dashboard → report. Every step is a function in `src/` and is covered by tests.

## Data cleaning report (summary — full text in `outputs/reports/data_cleaning_report.md`)
Duplicates removed 4 · invalid marks set to missing 3 · missing marks filled 11 (8 missing + 3 invalid) · missing attendance filled 4 · final rows 150.
*Why the median?* Marks are not perfectly symmetric and the median is not distorted by outliers; filling per department keeps department differences intact.

## NumPy implementation (`numpy_analysis.py`, notebook 01)
| Computation | Code idea |
|-------------|-----------|
| Marks matrix | `df[SUBJECTS].to_numpy()` → 150 × 5 array |
| Mean / median / max / min per subject | `mean(axis=0)`, `np.median`, `max`, `min` |
| Standard deviation | `std(axis=0, ddof=1)` (sample) |
| Student averages | `mean(axis=1)` |
| Percentiles | `np.percentile(avg, [25, 75])` |
| Attendance percentage | `attended * 100 / held` vectorised, `np.where` guards zero |
| Top students | `np.argsort(avg)[::-1][:k]` |
| z-scores, correlation | `(x − mean) / std`, `np.corrcoef` |

Results: class mean 64.84, median 65.35, std 13.15; subject means Mathematics 60.61, Physics 63.12, Data Structures 63.26, Programming 68.43, English 68.78.

## Pandas implementation (`pandas_analysis.py`, notebook 02)
Inspection (`info`, `describe`, `isna`, `duplicated`) · cleaning · filtering (boolean masks) · sorting · `groupby` + `agg` · `pivot_table` · `pd.cut` for attendance bands · `value_counts` for grades · `melt` for box plots.

## Exploratory findings
- Pass rate 85.33 %; grades: A+ 6, A 17, B 28, C 48, D 29, F 22.
- English and Programming are the strongest subjects; Mathematics the weakest (pass rate 95.3 %).
- Department averages: IT 68.46 › ECE 66.41 › CSE 66.15 › CIVIL 64.55 › MECH 59.20 (MECH also has the lowest pass rate, 70.97 %).
- Semester averages range from 60.29 (semester 2) to 72.15 (semester 6). *Note: each student appears in one semester only (cross-section), so this compares groups, not individual progress.*
- Attendance and average marks correlate at r = 0.51 (moderate). Correlation does not prove attendance causes higher marks.
- 65 of 150 students (43 %) are flagged for support — most because of attendance below 75 %, since the mean attendance is only 77 %.
- The synthetic data has an intentionally strong link between subjects (r ≈ 0.75–0.80), so subject marks move together.
