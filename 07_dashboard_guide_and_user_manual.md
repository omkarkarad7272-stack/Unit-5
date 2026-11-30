# 7. Dashboard Guide and User Manual

## Installing
1. Install Python 3.9 or newer.
2. In the project folder: `pip install -r requirements.txt`.

## Running
| Goal | Command |
|------|---------|
| Everything (clean, analyse, charts, dashboard, reports) | `python src/run_all.py` |
| Re-create the raw dataset | `python src/generate_dataset.py` |
| Run tests | `python -m unittest discover -s tests -v` |

## Using your own data
Replace `data/raw/students_raw.csv` with a CSV that has the columns `student_id, name, department, semester, Mathematics, Physics, Programming, English, Data Structures, attendance` (or edit `SUBJECTS` in `src/config.py`), then run `python src/run_all.py`.

## Reading the dashboard (`outputs/academic_dashboard.png`, `outputs/dashboard.html`)
| Area | Meaning |
|------|---------|
| KPI cards (top) | Total students · average marks · highest scorer · average attendance · pass rate · students needing support |
| Subject-wise average marks | Bars per subject; dashed line = overall average |
| Grade distribution / share | Number and percentage per grade |
| Semester trend | Average marks (solid) and attendance (dashed) by semester |
| Attendance by department | Box plots against the 75 % requirement |
| Distribution of averages | Histogram of student averages with the mean |
| Academic insights | Automatically generated sentences |

## Definitions
- **Average** = mean of the five subject marks. **Pass** = every subject ≥ 35 **and** average ≥ 50.
- **Needs support** = average < 50 **or** attendance < 75 %.
- **Grades:** A+ ≥ 90, A ≥ 80, B ≥ 70, C ≥ 60, D ≥ 50, F < 50.

## Troubleshooting
| Problem | Fix |
|---------|-----|
| `ModuleNotFoundError` | `pip install -r requirements.txt` |
| `FileNotFoundError` for the raw CSV | Run `python src/generate_dataset.py` |
| Notebook cannot import modules | Open it from the `notebooks/` folder (it adds `../src` to the path) |
