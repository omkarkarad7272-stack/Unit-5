# Data Cleaning Report

## Raw data inspection
- **rows**: 154
- **columns**: ['student_id', 'name', 'department', 'semester', 'Mathematics', 'Physics', 'Programming', 'English', 'Data Structures', 'attendance']
- **missing_values**: {'Mathematics': 2, 'Physics': 3, 'Programming': 1, 'English': 1, 'Data Structures': 1, 'attendance': 4}
- **duplicate_rows**: 4
- **out_of_range_marks**: 3
- **attendance_with_percent_sign**: 10

## Actions taken
- **duplicates removed**: 4
- **invalid marks set to missing**: 3
- **missing marks filled**: 11
- **missing attendance filled**: 4
- **final rows**: 150
