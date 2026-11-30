# 2. Flowcharts

## Importing datasets and cleaning
```mermaid
flowchart TD
    A([Start]) --> B[/Read students_raw.csv/]
    B --> C[Inspect: shape, missing, duplicates, range]
    C --> D[Standardise text]
    D --> E[Drop duplicate student IDs]
    E --> F[Attendance: remove %, convert to number]
    F --> G{Mark outside 0-100?}
    G -- Yes --> H[Set to missing]
    G -- No --> I
    H --> I{Missing value?}
    I -- Yes --> J[Fill with department median]
    I -- No --> K
    J --> K[Add total, average, grade, result, needs_support]
    K --> L[/Save students_cleaned.csv/] --> Z([End])
```

## Marks calculation and grade assignment
```mermaid
flowchart TD
    A([Start]) --> B[total = sum of 5 subjects]
    B --> C[average = total / 5]
    C --> D{average >= 90?}
    D -- Yes --> G1[A+]
    D -- No --> E{>= 80?}
    E -- Yes --> G2[A]
    E -- No --> F{>= 70?}
    F -- Yes --> G3[B]
    F -- No --> H{>= 60?}
    H -- Yes --> G4[C]
    H -- No --> I{>= 50?}
    I -- Yes --> G5[D]
    I -- No --> G6[F]
```

## Performance analysis and dashboard generation
```mermaid
flowchart TD
    A([Cleaned data]) --> B[NumPy: statistics, z-scores, correlation]
    A --> C[Pandas: groupby department, semester, subject]
    C --> D[Grade distribution, attendance bands]
    C --> E[Toppers and students needing support]
    B --> F[Insights]
    D --> F
    E --> F
    F --> G[Create 11 charts]
    G --> H[Compose KPI cards + charts + insights]
    H --> I[/Save dashboard PNG and HTML/]
    F --> J[/Write Markdown and CSV reports/]
```
