"""Data inspection and cleaning for the student dataset (Pandas)."""
import numpy as np
import pandas as pd

from config import ATTENDANCE_MIN, GRADE_ORDER, PASS_AVERAGE, PASS_MARK, SUBJECTS


def grade_for(avg):
    """Letter grade for an average in 0-100 (same scale as Units 1-4)."""
    if pd.isna(avg):
        return np.nan
    for limit, grade in ((90, "A+"), (80, "A"), (70, "B"), (60, "C"), (50, "D")):
        if avg >= limit:
            return grade
    return "F"


def inspect(df):
    """Return a dict describing the raw data quality."""
    marks = df[SUBJECTS].apply(pd.to_numeric, errors="coerce")
    return {"rows": len(df), "columns": list(df.columns),
            "missing_values": df.isna().sum()[lambda s: s > 0].to_dict(),
            "duplicate_rows": int(df.duplicated().sum()),
            "out_of_range_marks": int(((marks < 0) | (marks > 100)).sum().sum()),
            "attendance_with_percent_sign": int(df["attendance"].astype(str).str.contains("%").sum())}


def clean(df):
    """Return (clean_dataframe, log). Every step is recorded in `log`."""
    log = {}
    out = df.copy()

    # 1. Text standardisation
    out["name"] = out["name"].str.strip().str.title()
    out["department"] = out["department"].str.strip().str.upper()
    out["student_id"] = out["student_id"].str.strip().str.upper()

    # 2. Duplicates (same student appears twice)
    before = len(out)
    out = out.drop_duplicates(subset="student_id", keep="first")
    log["duplicates_removed"] = before - len(out)

    # 3. Attendance: "85.5%" -> 85.5
    out["attendance"] = pd.to_numeric(out["attendance"].astype(str).str.replace("%", "", regex=False).str.strip(),
                                      errors="coerce")

    # 4. Marks: non-numeric -> NaN, out-of-range -> NaN
    for s in SUBJECTS:
        out[s] = pd.to_numeric(out[s], errors="coerce")
    invalid = (out[SUBJECTS] < 0) | (out[SUBJECTS] > 100)
    log["invalid_marks_set_to_missing"] = int(invalid.sum().sum())
    out[SUBJECTS] = out[SUBJECTS].mask(invalid)
    out["attendance"] = out["attendance"].mask((out["attendance"] < 0) | (out["attendance"] > 100))

    # 5. Missing values: subject median of the same department (fallback: overall median)
    log["missing_marks_filled"] = int(out[SUBJECTS].isna().sum().sum())
    for s in SUBJECTS:
        dept_median = out.groupby("department")[s].transform("median")
        out[s] = out[s].fillna(dept_median).fillna(out[s].median())
    log["missing_attendance_filled"] = int(out["attendance"].isna().sum())
    out["attendance"] = out["attendance"].fillna(out["attendance"].median())

    # 6. Derived columns
    out["total"] = out[SUBJECTS].sum(axis=1).round(1)
    out["average"] = out[SUBJECTS].mean(axis=1).round(2)
    out["grade"] = out["average"].map(grade_for)
    out["grade"] = pd.Categorical(out["grade"], categories=GRADE_ORDER, ordered=True)
    out["result"] = np.where((out[SUBJECTS].min(axis=1) >= PASS_MARK) & (out["average"] >= PASS_AVERAGE), "Pass", "Fail")
    out["needs_support"] = (out["average"] < PASS_AVERAGE) | (out["attendance"] < ATTENDANCE_MIN)

    out = out.sort_values("student_id").reset_index(drop=True)
    log["final_rows"] = len(out)
    return out, log
