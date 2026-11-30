"""
Create a reproducible SYNTHETIC student dataset (no real people) with deliberate data-quality
problems, so that the cleaning step has real work to do.

In the course project this file stands in for the CSV exported by the Student Record
Management System of Units 1-4 (see unit 4: data/marks_export.csv).
"""
import numpy as np
import pandas as pd

from config import RAW_CSV, SUBJECTS

FIRST = ["Aarav", "Diya", "Sneha", "Rohan", "Meera", "Kabir", "Ananya", "Vihaan", "Ishita", "Arjun",
         "Riya", "Aditya", "Pooja", "Siddharth", "Neha", "Yash", "Kavya", "Omkar", "Tanvi", "Harsh",
         "Priya", "Nikhil", "Shruti", "Rahul", "Sakshi", "Varun", "Aditi", "Pranav", "Mansi", "Tejas"]
LAST = ["Patil", "Joshi", "Kulkarni", "Deshmukh", "Naik", "Pawar", "Jadhav", "More", "Shinde", "Gaikwad",
        "Kale", "Chavan", "Bhosale", "Wagh", "Salunke", "Thorat", "Mane", "Sawant", "Dixit", "Kamble"]
DEPARTMENTS = ["CSE", "IT", "MECH", "ECE", "CIVIL"]
SUBJECT_OFFSET = {"Mathematics": -4, "Physics": -2, "Programming": 3, "English": 4, "Data Structures": -1}
DEPT_OFFSET = {"CSE": 3, "IT": 2, "ECE": 0, "MECH": -2, "CIVIL": -1}


def generate(n=150, seed=48):
    rng = np.random.default_rng(seed)
    pairs = [(f, l) for f in FIRST for l in LAST]
    chosen = rng.choice(len(pairs), size=n, replace=False)
    names = [f"{pairs[i][0]} {pairs[i][1]}" for i in chosen]
    ability = rng.normal(0, 1, n)
    dept = rng.choice(DEPARTMENTS, n, p=[0.28, 0.22, 0.18, 0.18, 0.14])
    semester = rng.integers(1, 7, n)

    df = pd.DataFrame({"student_id": [f"S{i:03d}" for i in range(1, n + 1)], "name": names,
                       "department": dept, "semester": semester})
    for s in SUBJECTS:
        raw = (62 + 12 * ability + SUBJECT_OFFSET[s] + np.array([DEPT_OFFSET[d] for d in dept])
               + 1.2 * semester + rng.normal(0, 7, n))
        df[s] = np.clip(raw, 0, 100).round(1)
    df["attendance"] = np.clip(78 + 6 * ability + rng.normal(0, 8, n), 40, 100).round(1)

    # ---- deliberate data-quality problems -------------------------------------------------
    messy = df.copy()
    messy["attendance"] = messy["attendance"].astype(object)
    idx = rng.permutation(n)
    for i in idx[:8]:                                   # missing marks
        messy.loc[i, rng.choice(SUBJECTS)] = np.nan
    for i in idx[8:11]:                                 # out-of-range marks
        messy.loc[i, rng.choice(SUBJECTS)] = float(rng.choice([-5, 105, 250]))
    for i in idx[11:15]:                                # missing attendance
        messy.loc[i, "attendance"] = np.nan
    for i in idx[15:25]:                                # attendance written like "85%"
        messy.loc[i, "attendance"] = f"{messy.loc[i, 'attendance']}%"
    for i in idx[25:40]:                                # inconsistent text formatting
        messy.loc[i, "department"] = rng.choice([f" {messy.loc[i, 'department'].lower()}",
                                                 f"{messy.loc[i, 'department']} "])
        messy.loc[i, "name"] = messy.loc[i, "name"].upper()
    messy = pd.concat([messy, messy.iloc[idx[40:44]]], ignore_index=True)   # 4 duplicate rows
    return messy.sample(frac=1, random_state=seed).reset_index(drop=True)


if __name__ == "__main__":
    data = generate()
    data.to_csv(RAW_CSV, index=False)
    print(f"Wrote {len(data)} rows to {RAW_CSV}")
