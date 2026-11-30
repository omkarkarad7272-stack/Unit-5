"""Exploratory data analysis with Pandas."""
import pandas as pd

from config import ATTENDANCE_MIN, GRADE_ORDER, SUBJECTS


def summary(df):
    top = df.loc[df["average"].idxmax()]
    return {"total_students": len(df), "average_marks": round(df["average"].mean(), 2),
            "median_marks": round(df["average"].median(), 2),
            "highest_scorer": top["name"], "highest_average": float(top["average"]),
            "average_attendance": round(df["attendance"].mean(), 2),
            "pass_percentage": round((df["result"] == "Pass").mean() * 100, 2),
            "needs_support": int(df["needs_support"].sum()),
            "best_subject": df[SUBJECTS].mean().idxmax(), "weakest_subject": df[SUBJECTS].mean().idxmin()}


def subject_performance(df):
    t = df[SUBJECTS].agg(["mean", "median", "std", "min", "max"]).T.round(2)
    t["pass_rate_%"] = ((df[SUBJECTS] >= 35).mean() * 100).round(1)
    return t.sort_values("mean", ascending=False)


def grade_distribution(df):
    counts = df["grade"].value_counts().reindex(GRADE_ORDER, fill_value=0)
    return pd.DataFrame({"students": counts, "percent": (counts / len(df) * 100).round(1)})


def attendance_bands(df):
    bands = pd.cut(df["attendance"], [0, 65, ATTENDANCE_MIN, 90, 100], labels=["<65", "65-75", "75-90", "90-100"],
                   include_lowest=True)
    return bands.value_counts().sort_index()


def department_summary(df):
    return (df.groupby("department")
              .agg(students=("student_id", "count"), average=("average", "mean"),
                   attendance=("attendance", "mean"), pass_rate=("result", lambda r: (r == "Pass").mean() * 100))
              .round(2).sort_values("average", ascending=False))


def semester_trend(df):
    return df.groupby("semester").agg(students=("student_id", "count"), average=("average", "mean"),
                                      attendance=("attendance", "mean")).round(2)


def department_subject_matrix(df):
    return df.pivot_table(index="department", values=SUBJECTS, aggfunc="mean").round(1)[SUBJECTS]


def toppers(df, n=10):
    return df.sort_values(["average", "student_id"], ascending=[False, True]).head(n)[
        ["student_id", "name", "department", "semester", "average", "grade", "attendance"]]


def students_needing_support(df):
    cols = ["student_id", "name", "department", "semester", "average", "attendance", "grade"]
    return df[df["needs_support"]].sort_values("average")[cols]


def insights(df):
    s = summary(df)
    dept = department_summary(df)
    sem = semester_trend(df)
    corr = df["attendance"].corr(df["average"])
    items = [
        f"{s['pass_percentage']}% of {s['total_students']} students pass; class average is {s['average_marks']}.",
        f"{s['best_subject']} is the strongest subject and {s['weakest_subject']} the weakest.",
        f"{dept.index[0]} has the highest department average ({dept['average'].iloc[0]}); "
        f"{dept.index[-1]} the lowest ({dept['average'].iloc[-1]}).",
        f"Best semester average: semester {sem['average'].idxmax()} ({sem['average'].max()}); "
        f"lowest: semester {sem['average'].idxmin()} ({sem['average'].min()}).",
        f"Attendance and average marks are {'strongly' if abs(corr) > .7 else 'moderately' if abs(corr) > .4 else 'weakly'} "
        f"correlated (r = {corr:.2f}).",
        f"{s['needs_support']} students need academic support (average < 50 or attendance < {ATTENDANCE_MIN}%).",
    ]
    return items
