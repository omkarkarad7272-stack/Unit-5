import os, sys, tempfile, unittest

import numpy as np
import pandas as pd

sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", "src"))
import data_cleaning as dc
import numpy_analysis as na
import pandas_analysis as pa
import run_all
from config import CLEAN_CSV, RAW_CSV, SUBJECTS
from generate_dataset import generate


def tiny():
    """Hand-made 4-student dataset with known answers."""
    rows = [("S1", "a b", "CSE", 1, 90, 90, 90, 90, 90, 95.0),
            ("S2", "c d", "CSE", 1, 80, 70, 60, 70, 70, 80.0),
            ("S3", "e f", "IT", 2, 50, 50, 50, 50, 50, 70.0),
            ("S4", "g h", "IT", 2, 30, 40, 20, 30, 30, 60.0)]
    return pd.DataFrame(rows, columns=["student_id", "name", "department", "semester", *SUBJECTS, "attendance"])


class TestCleaning(unittest.TestCase):
    def test_grade_boundaries(self):
        for avg, g in ((100, "A+"), (90, "A+"), (89.99, "A"), (80, "A"), (70, "B"), (60, "C"), (50, "D"), (49.99, "F")):
            self.assertEqual(dc.grade_for(avg), g)
        self.assertTrue(pd.isna(dc.grade_for(np.nan)))

    def test_cleaning_steps(self):
        df = tiny()
        dirty = pd.concat([df, df.iloc[[0]]], ignore_index=True)       # duplicate row
        dirty["attendance"] = dirty["attendance"].astype(object)
        dirty.loc[1, "attendance"] = "80%"                              # percent sign
        dirty.loc[2, "Physics"] = 250                                   # invalid
        dirty.loc[3, "English"] = np.nan                                # missing
        dirty.loc[[0, 4], "department"] = " cse "                  # both copies, so still an exact duplicate
        info = dc.inspect(dirty)
        self.assertEqual((info["duplicate_rows"], info["out_of_range_marks"], info["attendance_with_percent_sign"]), (1, 1, 1))
        clean, log = dc.clean(dirty)
        self.assertEqual(len(clean), 4)
        self.assertEqual(log["duplicates_removed"], 1)
        self.assertEqual(log["invalid_marks_set_to_missing"], 1)
        self.assertEqual(log["missing_marks_filled"], 2)
        self.assertFalse(clean[SUBJECTS].isna().any().any())
        self.assertEqual(clean.loc[0, "department"], "CSE")
        self.assertEqual(clean.loc[0, "name"], "A B")
        self.assertEqual(clean.loc[1, "attendance"], 80.0)

    def test_fill_uses_department_median(self):
        dirty = tiny()
        dirty.loc[2, "Physics"] = 250                    # IT: S3 invalid, S4 = 40
        dirty.loc[0, "English"] = np.nan                 # CSE: S2 = 70
        clean, _ = dc.clean(dirty)
        self.assertEqual(clean.loc[2, "Physics"], 40.0)
        self.assertEqual(clean.loc[0, "English"], 70.0)

    def test_derived_columns(self):
        clean, _ = dc.clean(tiny())
        self.assertEqual(list(clean["average"]), [90.0, 70.0, 50.0, 30.0])
        self.assertEqual(list(clean["total"]), [450.0, 350.0, 250.0, 150.0])
        self.assertEqual(list(clean["grade"].astype(str)), ["A+", "B", "D", "F"])
        self.assertEqual(list(clean["result"]), ["Pass", "Pass", "Pass", "Fail"])
        self.assertEqual(list(clean["needs_support"]), [False, False, True, True])   # S3 attendance 70 < 75; S4 average 30

    def test_pass_requires_every_subject_35(self):
        d = tiny().iloc[[1]].copy()
        d["Programming"] = 30
        clean, _ = dc.clean(d)
        self.assertEqual(clean.loc[0, "result"], "Fail")


class TestNumpy(unittest.TestCase):
    def setUp(self):
        self.m = na.marks_matrix(tiny())

    def test_subject_statistics_manual(self):
        st = na.subject_statistics(self.m)
        self.assertAlmostEqual(st["mean"][0], (90 + 80 + 50 + 30) / 4)
        self.assertEqual(st["median"][0], 65.0)
        self.assertEqual((st["max"][0], st["min"][0]), (90, 30))
        self.assertAlmostEqual(st["std"][0], np.std([90, 80, 50, 30], ddof=1))
        self.assertAlmostEqual(st["std"][0], 27.5379, places=3)      # by hand: sqrt(2275 / 3)

    def test_overall_and_top(self):
        ov = na.overall_statistics(self.m)
        self.assertEqual((ov["mean"], ov["max"], ov["min"]), (60.0, 90.0, 30.0))
        idx, avgs = na.top_students(self.m, 2)
        self.assertEqual(list(idx), [0, 1])
        self.assertEqual(list(avgs), [90.0, 70.0])

    def test_attendance_vectorised(self):
        self.assertEqual(list(na.attendance_percentage([9, 5, 0], [10, 10, 0])), [90.0, 50.0, 0.0])

    def test_zscore_and_corr(self):
        z = na.z_scores([1, 2, 3])
        self.assertAlmostEqual(float(z.mean()), 0.0)
        self.assertEqual(list(na.z_scores([5, 5, 5])), [0.0, 0.0, 0.0])
        self.assertAlmostEqual(na.correlation([1, 2, 3], [2, 4, 6]), 1.0)
        self.assertAlmostEqual(na.correlation([1, 2, 3], [6, 4, 2]), -1.0)


class TestPandas(unittest.TestCase):
    def setUp(self):
        self.df, _ = dc.clean(tiny())

    def test_summary(self):
        s = pa.summary(self.df)
        self.assertEqual((s["total_students"], s["average_marks"], s["highest_scorer"]), (4, 60.0, "A B"))
        self.assertEqual(s["pass_percentage"], 75.0)
        self.assertEqual(s["needs_support"], 2)

    def test_distributions(self):
        gd = pa.grade_distribution(self.df)
        self.assertEqual(gd["students"].sum(), 4)
        self.assertEqual(gd.loc["A+", "students"], 1)
        self.assertEqual(gd.loc["C", "students"], 0)
        self.assertEqual(pa.attendance_bands(self.df).sum(), 4)

    def test_grouping(self):
        dep = pa.department_summary(self.df)
        self.assertEqual(dep.loc["CSE", "average"], 80.0)
        self.assertEqual(dep.loc["IT", "average"], 40.0)
        self.assertEqual(pa.semester_trend(self.df).loc[2, "students"], 2)
        self.assertEqual(pa.department_subject_matrix(self.df).shape, (2, 5))

    def test_lists(self):
        self.assertEqual(list(pa.toppers(self.df, 2)["student_id"]), ["S1", "S2"])
        self.assertEqual(list(pa.students_needing_support(self.df)["student_id"]), ["S4", "S3"])
        self.assertEqual(len(pa.insights(self.df)), 6)


class TestPipelineOnGeneratedData(unittest.TestCase):
    def test_generated_data_is_reproducible_and_messy(self):
        a, b = generate(), generate()
        pd.testing.assert_frame_equal(a, b)
        info = dc.inspect(a)
        self.assertEqual(info["duplicate_rows"], 4)
        self.assertEqual(info["out_of_range_marks"], 3)

    def test_committed_files_match_pipeline(self):
        raw = pd.read_csv(RAW_CSV)
        clean, log = dc.clean(raw)
        self.assertEqual(log["final_rows"], 150)
        self.assertFalse(clean[SUBJECTS + ["attendance"]].isna().any().any())
        self.assertTrue(clean[SUBJECTS].stack().between(0, 100).all())
        self.assertEqual(clean["student_id"].is_unique, True)
        saved = pd.read_csv(CLEAN_CSV)
        self.assertEqual(len(saved), len(clean))
        # numpy and pandas must agree
        m = na.marks_matrix(clean)
        np.testing.assert_allclose(na.subject_statistics(m)["mean"], clean[SUBJECTS].mean().to_numpy())
        self.assertAlmostEqual(na.overall_statistics(m)["mean"], clean["average"].mean(), places=1)

    def test_reports_written(self):
        raw = pd.read_csv(RAW_CSV)
        clean, log = dc.clean(raw)
        with tempfile.TemporaryDirectory() as d:
            run_all.write_reports(clean, dc.inspect(raw), log, d)
            self.assertEqual(sorted(os.listdir(d)),
                             ["data_cleaning_report.md", "department_summary.csv", "semester_trend.csv",
                              "students_needing_support.csv", "subject_performance.csv", "summary_report.md",
                              "top_10_students.csv"])


if __name__ == "__main__":
    unittest.main()
