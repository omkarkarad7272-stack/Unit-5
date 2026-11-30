# 6. Data Visualization Report

All charts are in `outputs/charts/` (created by `src/visualizations.py`).

| # | Chart | Type | Question answered |
|---|-------|------|-------------------|
| 01 | Grade distribution | Count plot | How many students per grade? (C is most common: 48) |
| 02 | Grade share | Pie | What share of the class gets each grade? |
| 03 | Subject averages | Bar | Which subject is strongest/weakest? Line marks overall average |
| 04 | Semester trend | Line | How do average marks and attendance differ by semester? |
| 05 | Average-marks histogram | Histogram + KDE | Is the distribution symmetric? (roughly bell-shaped, mean 64.8) |
| 06 | Marks by subject | Box plot | Spread and outliers per subject |
| 07 | Department × subject | Heatmap | Where are the strongest/weakest combinations? |
| 08 | Attendance by department | Box plot | Which departments are near the 75 % line? |
| 09 | Attendance vs marks | Scatter + regression | Are attendance and marks related? (r = 0.51) |
| 10 | Correlation matrix | Heatmap | How do subjects relate to each other and to attendance? |
| 11 | Students per department | Count plot | Class composition (CSE largest: 44) |

**Design choices:** one message per chart, titles that state the topic, a reference line where a benchmark exists (class average, 75 % attendance), colour-blind-friendly palettes (viridis, mako), value labels on bars, and ordered categories (grades A+ → F).

![Heatmap](../screenshots/03_heatmap.png)
