# 10. Future Enhancement Plan

1. **Direct integration:** read the Unit 4 JSON/CSV export automatically (pivot long → wide).
2. **Real longitudinal data:** track the same student across semesters to measure progress rather than comparing groups.
3. **Predictive analysis:** simple regression/classification to flag students at risk before exams.
4. **Interactive dashboard:** Streamlit or Plotly Dash with filters for department and semester.
5. **Statistical tests:** t-test / ANOVA to check whether department differences are significant.
6. **Automated reports:** per-student PDF progress reports and e-mail alerts for low attendance.
7. **Data validation layer:** schema checks (e.g. `pandera`) and logging of rejected rows.
8. **Deployment:** package as a CLI and publish via GitHub Actions to run tests on every push.
