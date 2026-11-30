"""Matplotlib / Seaborn charts. Each function saves a PNG and returns its path."""
import os

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import seaborn as sns

import pandas_analysis as pa
from config import CHART_DIR, GRADE_ORDER, SUBJECTS

sns.set_theme(style="whitegrid", context="notebook")
PALETTE = sns.color_palette("viridis", len(GRADE_ORDER))


def _save(fig, name):
    os.makedirs(CHART_DIR, exist_ok=True)
    path = os.path.join(CHART_DIR, name)
    fig.tight_layout()
    fig.savefig(path, dpi=130)
    plt.close(fig)
    return path


def grade_count_plot(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(6, 4)) if own else (ax.figure, ax)
    sns.countplot(data=df, x="grade", order=GRADE_ORDER, hue="grade", hue_order=GRADE_ORDER,
                  palette=PALETTE, legend=False, dodge=False, ax=ax)
    ax.set(title="Grade Distribution", xlabel="Grade", ylabel="Students")
    for c in ax.containers:
        ax.bar_label(c)
    return _save(fig, "01_grade_distribution_countplot.png") if own else None


def grade_pie(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(5.5, 5)) if own else (ax.figure, ax)
    counts = pa.grade_distribution(df)["students"]
    counts = counts[counts > 0]
    ax.pie(counts, labels=counts.index, autopct=lambda p: f"{p:.0f}%" if p >= 5 else "", startangle=90,
           colors=PALETTE[:len(counts)], wedgeprops={"edgecolor": "white"}, pctdistance=0.75)
    ax.set_title("Grade Share")
    return _save(fig, "02_grade_share_pie.png") if own else None


def subject_bar(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(7, 4)) if own else (ax.figure, ax)
    means = df[SUBJECTS].mean().sort_values()
    sns.barplot(x=means.values, y=means.index, hue=means.index, palette="mako", legend=False, ax=ax)
    ax.axvline(df["average"].mean(), color="crimson", ls="--", label="Overall average")
    ax.set(title="Subject-wise Average Marks", xlabel="Average marks", ylabel="", xlim=(0, 85))
    ax.legend(loc="lower left", fontsize=8)
    for c in ax.containers:
        ax.bar_label(c, fmt="%.1f", padding=2)
    return _save(fig, "03_subject_average_bar.png") if own else None


def semester_line(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(6.5, 4)) if own else (ax.figure, ax)
    t = pa.semester_trend(df)
    ax.plot(t.index, t["average"], marker="o", lw=2, label="Average marks")
    ax.plot(t.index, t["attendance"], marker="s", lw=2, ls="--", label="Attendance %")
    ax.set(title="Semester Trend", xlabel="Semester", ylabel="Value", xticks=list(t.index))
    ax.legend()
    return _save(fig, "04_semester_trend_line.png") if own else None


def average_histogram(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(6.5, 4)) if own else (ax.figure, ax)
    sns.histplot(df["average"], bins=15, kde=True, color="steelblue", ax=ax)
    ax.axvline(df["average"].mean(), color="crimson", ls="--", label=f"Mean {df['average'].mean():.1f}")
    ax.set(title="Distribution of Student Averages", xlabel="Average marks", ylabel="Students")
    ax.legend()
    return _save(fig, "05_average_histogram.png") if own else None


def subject_boxplot(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(8, 4.5)) if own else (ax.figure, ax)
    long = df.melt(value_vars=SUBJECTS, var_name="Subject", value_name="Marks")
    sns.boxplot(data=long, x="Subject", y="Marks", hue="Subject", palette="Set2", legend=False, ax=ax)
    ax.set(title="Marks Spread by Subject")
    ax.tick_params(axis="x", rotation=20)
    return _save(fig, "06_subject_boxplot.png") if own else None


def department_heatmap(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(8, 4.5)) if own else (ax.figure, ax)
    sns.heatmap(pa.department_subject_matrix(df), annot=True, fmt=".1f", cmap="YlGnBu", ax=ax)
    ax.set(title="Average Marks: Department x Subject", ylabel="", xlabel="")
    ax.tick_params(axis="x", rotation=20)
    return _save(fig, "07_department_subject_heatmap.png") if own else None


def attendance_comparison(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(7, 4)) if own else (ax.figure, ax)
    sns.boxplot(data=df, x="department", y="attendance", hue="department", palette="pastel", legend=False, ax=ax)
    ax.axhline(75, color="crimson", ls="--", label="75% requirement")
    ax.set(title="Attendance by Department", xlabel="", ylabel="Attendance %")
    ax.legend()
    return _save(fig, "08_attendance_by_department.png") if own else None


def attendance_vs_marks(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(6.5, 4.5)) if own else (ax.figure, ax)
    sns.regplot(data=df, x="attendance", y="average", scatter_kws={"alpha": .6}, line_kws={"color": "crimson"}, ax=ax)
    r = df["attendance"].corr(df["average"])
    ax.set(title=f"Attendance vs Average Marks (r = {r:.2f})", xlabel="Attendance %", ylabel="Average marks")
    return _save(fig, "09_attendance_vs_marks.png") if own else None


def correlation_heatmap(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(7, 5.5)) if own else (ax.figure, ax)
    sns.heatmap(df[SUBJECTS + ["attendance", "average"]].corr(), annot=True, fmt=".2f", cmap="coolwarm", center=0, ax=ax)
    ax.set_title("Correlation Matrix")
    return _save(fig, "10_correlation_heatmap.png") if own else None


def department_count_plot(df, ax=None):
    own = ax is None
    fig, ax = plt.subplots(figsize=(6, 4)) if own else (ax.figure, ax)
    order = df["department"].value_counts().index
    sns.countplot(data=df, x="department", order=order, hue="department", palette="crest", legend=False, ax=ax)
    ax.set(title="Students per Department", xlabel="", ylabel="Students")
    for c in ax.containers:
        ax.bar_label(c)
    return _save(fig, "11_department_countplot.png") if own else None


def all_charts(df):
    funcs = [grade_count_plot, grade_pie, subject_bar, semester_line, average_histogram, subject_boxplot,
             department_heatmap, attendance_comparison, attendance_vs_marks, correlation_heatmap,
             department_count_plot]
    return [f(df) for f in funcs]
