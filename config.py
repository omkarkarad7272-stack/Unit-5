"""Shared paths and constants."""
import os

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
RAW_CSV = os.path.join(ROOT, "data", "raw", "students_raw.csv")
CLEAN_CSV = os.path.join(ROOT, "data", "processed", "students_cleaned.csv")
CHART_DIR = os.path.join(ROOT, "outputs", "charts")
REPORT_DIR = os.path.join(ROOT, "outputs", "reports")
DASHBOARD_PNG = os.path.join(ROOT, "outputs", "academic_dashboard.png")

SUBJECTS = ["Mathematics", "Physics", "Programming", "English", "Data Structures"]
PASS_MARK = 35           # minimum per subject
PASS_AVERAGE = 50        # minimum overall average
ATTENDANCE_MIN = 75      # minimum attendance %
GRADE_ORDER = ["A+", "A", "B", "C", "D", "F"]
