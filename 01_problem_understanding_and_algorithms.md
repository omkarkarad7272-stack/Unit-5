# 1. Problem Understanding and Algorithm Design

## Revisiting the existing system
Units 1–4 produce, for each student: details (ID, name, department, semester), subject marks, attendance, grades. Exported as CSV, these records can answer institutional questions.

## Analytical questions
| Question | Method |
|----------|--------|
| Which students scored the highest marks? | Pandas `sort_values` / NumPy `argsort` |
| What is the class average? | `mean` of student averages |
| Which subject has the highest average? | column means |
| Which students require academic support? | average < 50 **or** attendance < 75 % |
| Grade distribution? | `value_counts` on the grade column |
| Attendance distribution? | histogram, bands, department box plot |
| Which semester performed best? | `groupby("semester")` |

## Algorithms
**Reading records** — read CSV into a DataFrame; inspect shape, types, missing values, duplicates, out-of-range marks.
**Data cleaning** — trim/standardise text → drop duplicate student IDs → strip `%` from attendance → convert to numbers → mark values outside 0–100 as missing → fill missing marks with the department median of the same subject (overall median fallback) → fill missing attendance with the median.
**Averages** — total = sum of 5 subjects; average = total / 5.
**Identifying toppers** — sort by average descending, take first *n*.
**Grade distribution** — map each average to a grade (A+ ≥ 90 … F < 50); count per grade.
**Attendance analysis** — mean, bands (<65, 65–75, 75–90, 90–100), compare against the 75 % requirement.
**Subject-wise performance** — mean, median, std, min, max and pass rate (≥ 35) per subject.
**Summary reports** — collect KPIs and tables, write Markdown and CSV.
