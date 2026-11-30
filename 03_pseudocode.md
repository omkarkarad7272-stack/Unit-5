# 3. Pseudocode

```
PROCEDURE read_csv_file(path)
    df <- READ CSV path
    RETURN df

FUNCTION clean(df)
    TRIM and standardise name, department, student_id
    REMOVE rows whose student_id was already seen
    attendance <- NUMBER(REMOVE "%" FROM attendance)
    FOR EACH subject
        marks <- NUMBER(marks)
        SET marks TO missing WHERE marks < 0 OR marks > 100
        FILL missing WITH MEDIAN of that subject in the same department
    FILL missing attendance WITH median attendance
    total <- SUM(subjects); average <- total / 5
    grade <- grade_for(average)
    result <- "Pass" IF MIN(subjects) >= 35 AND average >= 50 ELSE "Fail"
    needs_support <- average < 50 OR attendance < 75
    RETURN df

PROCEDURE class_statistics(matrix)               // rows = students, columns = subjects
    mean, median, max, min <- along each column
    std <- sample standard deviation along each column
    student_average <- mean along each row
    class_average <- MEAN(student_average)

FUNCTION top_students(matrix, k)
    order <- ARGSORT(row means) descending
    RETURN first k of order

PROCEDURE create_visualisations(df)
    grade bar/count plot, grade pie, subject bar, semester line,
    average histogram, subject box plot, department x subject heatmap,
    attendance box plot, attendance-vs-marks scatter, correlation heatmap
    SAVE each chart as PNG

PROCEDURE build_dashboard(df)
    kpis <- total students, average marks, highest scorer, average attendance, pass rate, support count
    DRAW kpi cards
    DRAW six charts in a 2 x 3 grid
    WRITE insights text
    SAVE image

PROCEDURE export_reports(df)
    WRITE top_10_students.csv, students_needing_support.csv, subject_performance.csv,
          department_summary.csv, semester_trend.csv
    WRITE summary_report.md and data_cleaning_report.md
```
