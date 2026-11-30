"""Run the complete pipeline: load -> clean -> analyse -> visualise -> dashboard -> reports."""
import os

import numpy as np
import pandas as pd

import dashboard
import data_cleaning as dc
import numpy_analysis as na
import pandas_analysis as pa
import visualizations as viz
from config import CLEAN_CSV, RAW_CSV, REPORT_DIR, SUBJECTS


def write_reports(df, raw_info, log, report_dir=REPORT_DIR):
    os.makedirs(report_dir, exist_ok=True)
    pa.toppers(df).to_csv(os.path.join(report_dir, "top_10_students.csv"), index=False)
    pa.students_needing_support(df).to_csv(os.path.join(report_dir, "students_needing_support.csv"), index=False)
    pa.subject_performance(df).to_csv(os.path.join(report_dir, "subject_performance.csv"))
    pa.department_summary(df).to_csv(os.path.join(report_dir, "department_summary.csv"))
    pa.semester_trend(df).to_csv(os.path.join(report_dir, "semester_trend.csv"))
    s = pa.summary(df)
    lines = ["# Academic Summary Report", "", "## Key figures"] + [f"- **{k.replace('_', ' ').title()}**: {v}" for k, v in s.items()]
    lines += ["", "## Grade distribution", pa.grade_distribution(df).to_markdown(),
              "", "## Subject performance", pa.subject_performance(df).to_markdown(),
              "", "## Department summary", pa.department_summary(df).to_markdown(),
              "", "## Semester trend", pa.semester_trend(df).to_markdown(),
              "", "## Insights"] + [f"- {i}" for i in pa.insights(df)]
    with open(os.path.join(report_dir, "summary_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n")
    cl = ["# Data Cleaning Report", "", "## Raw data inspection"] + [f"- **{k}**: {v}" for k, v in raw_info.items()]
    cl += ["", "## Actions taken"] + [f"- **{k.replace('_', ' ')}**: {v}" for k, v in log.items()]
    with open(os.path.join(report_dir, "data_cleaning_report.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(cl) + "\n")


def main():
    raw = pd.read_csv(RAW_CSV)
    raw_info = dc.inspect(raw)
    print("RAW DATA INSPECTION"); [print(f"  {k}: {v}") for k, v in raw_info.items()]
    df, log = dc.clean(raw)
    os.makedirs(os.path.dirname(CLEAN_CSV), exist_ok=True)
    df.to_csv(CLEAN_CSV, index=False)
    print("\nCLEANING LOG"); [print(f"  {k}: {v}") for k, v in log.items()]

    m = na.marks_matrix(df)
    st = na.subject_statistics(m)
    print("\nNUMPY SUBJECT STATISTICS")
    for i, s in enumerate(SUBJECTS):
        print(f"  {s:<16} mean {st['mean'][i]:6.2f}  median {st['median'][i]:6.2f}  "
              f"max {st['max'][i]:6.1f}  min {st['min'][i]:6.1f}  std {st['std'][i]:5.2f}")
    ov = na.overall_statistics(m)
    print("  overall average:", {k: round(float(v), 2) for k, v in ov.items()})

    print("\nPANDAS SUMMARY")
    for k, v in pa.summary(df).items():
        print(f"  {k}: {v}")
    print("\nINSIGHTS"); [print("  -", i) for i in pa.insights(df)]

    charts = viz.all_charts(df)
    dash = dashboard.build_dashboard(df)
    html = dashboard.build_html(df)
    write_reports(df, raw_info, log)
    print(f"\nSaved {len(charts)} charts, dashboard ({os.path.basename(dash)}), {os.path.basename(html)} and reports.")


if __name__ == "__main__":
    main()
