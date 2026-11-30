"""Numerical computations with NumPy on the cleaned marks matrix."""
import numpy as np

from config import SUBJECTS


def marks_matrix(df):
    """2-D array: rows = students, columns = SUBJECTS."""
    return df[SUBJECTS].to_numpy(dtype=float)


def subject_statistics(matrix):
    """Mean, median, max, min, standard deviation per subject (axis 0)."""
    return {"mean": matrix.mean(axis=0), "median": np.median(matrix, axis=0),
            "max": matrix.max(axis=0), "min": matrix.min(axis=0),
            "std": matrix.std(axis=0, ddof=1)}


def overall_statistics(matrix):
    avg = matrix.mean(axis=1)                       # one average per student
    return {"mean": avg.mean(), "median": np.median(avg), "max": avg.max(), "min": avg.min(),
            "std": avg.std(ddof=1), "p25": np.percentile(avg, 25), "p75": np.percentile(avg, 75)}


def attendance_percentage(attended, held):
    """Vectorised attendance percentage."""
    attended, held = np.asarray(attended, float), np.asarray(held, float)
    return np.where(held > 0, attended * 100 / np.where(held == 0, 1, held), 0.0)


def top_students(matrix, k=5):
    """Indices of the k students with the highest average (descending)."""
    avg = matrix.mean(axis=1)
    return np.argsort(avg)[::-1][:k], np.sort(avg)[::-1][:k]


def z_scores(values):
    values = np.asarray(values, float)
    sd = values.std(ddof=1)
    return (values - values.mean()) / sd if sd else np.zeros_like(values)


def correlation(x, y):
    return float(np.corrcoef(x, y)[0, 1])
