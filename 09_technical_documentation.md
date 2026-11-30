# 9. Technical Documentation

| Module | Key functions |
|--------|---------------|
| `config.py` | Paths, `SUBJECTS`, pass marks, grade order |
| `generate_dataset.py` | `generate(n, seed)` — creates messy synthetic data |
| `data_cleaning.py` | `inspect(df)`, `clean(df)` → `(df, log)`, `grade_for(avg)` |
| `numpy_analysis.py` | `marks_matrix`, `subject_statistics`, `overall_statistics`, `attendance_percentage`, `top_students`, `z_scores`, `correlation` |
| `pandas_analysis.py` | `summary`, `subject_performance`, `grade_distribution`, `attendance_bands`, `department_summary`, `semester_trend`, `department_subject_matrix`, `toppers`, `students_needing_support`, `insights` |
| `visualizations.py` | 11 chart functions (accept an optional Matplotlib `ax` so the dashboard can reuse them), `all_charts(df)` |
| `dashboard.py` | `build_dashboard(df)`, `build_html(df)` |
| `run_all.py` | `write_reports(...)`, `main()` |

**Design notes:** analysis functions take and return plain DataFrames/arrays (easy to test); chart functions use the non-interactive `Agg` backend so the pipeline runs without a display; the cleaned dataset is saved so notebooks start from the same data.

**Connection to Units 1–4:** the Unit 4 system exports `marks_export.csv` (one row per student-subject). Pivoting it with `df.pivot_table(index=[...], columns="subject", values="marks")` yields the wide format used here.
