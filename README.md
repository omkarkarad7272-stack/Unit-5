# Student Record and Academic Management System — Unit 5

**Academic Performance Analytics Dashboard**

Extends the Student Record and Academic Management System into an analytics application: it **imports, cleans, analyses and visualises** academic records with NumPy, Pandas, Matplotlib and Seaborn and produces a one-page **Academic Performance Dashboard**.

- **Author:** Omkar Maruti Karad (Roll No.15)
- **Python:** 3.9+ · **Libraries:** numpy, pandas, matplotlib, seaborn, tabulate

> **About the data:** `data/raw/students_raw.csv` is a **synthetic**, reproducible dataset (150 students, 5 subjects, seed 48) with deliberately planted problems — missing values, duplicates, out-of-range marks, inconsistent text. It stands in for the CSV exported by the Unit 4 system (`marks_export.csv`). No real student data is used.

## Quick start
```bash
pip install -r requirements.txt
python src/generate_dataset.py     # (optional) regenerate the raw dataset
python src/run_all.py              # clean -> analyse -> charts -> dashboard -> reports
python -m unittest discover -s tests -v
```
Open `outputs/academic_dashboard.png` or `outputs/dashboard.html`. Notebooks: `notebooks/01_numpy_analysis.ipynb`, `02_pandas_analysis.ipynb`.

## What it does
| Stage | Module | Output |
|-------|--------|--------|
| Inspect and clean | `data_cleaning.py` | `data/processed/students_cleaned.csv`, cleaning report |
| NumPy statistics | `numpy_analysis.py` | mean, median, max, min, std, percentiles, z-scores, correlation |
| Pandas EDA | `pandas_analysis.py` | grade distribution, department / semester / subject summaries, toppers, students needing support |
| Visualisation | `visualizations.py` | 11 charts: bar, pie, line, histogram, box, heatmaps, count plots |
| Dashboard | `dashboard.py` | KPI cards + 6 charts + insights (PNG and HTML) |
| Reports | `run_all.py` | `outputs/reports/*.md` and `*.csv` |

## Headline results (from the sample dataset)
150 students · class average **64.84** · pass rate **85.33 %** · average attendance **77.18 %** · highest scorer Sakshi More (95.84) · strongest subject English, weakest Mathematics · **65** students need support.

![Dashboard](screenshots/02_dashboard.png)

## Repository structure
```
.
├── README.md  requirements.txt
├── data/raw/students_raw.csv            data/processed/students_cleaned.csv
├── src/                                 # pipeline code
├── notebooks/                           # NumPy and Pandas notebooks (with outputs)
├── outputs/{charts,reports}, academic_dashboard.png, dashboard.html
├── tests/test_analytics.py              # 16 tests
├── docs/                                # methodology, reports, manuals, enhancement plan
└── screenshots/
```
