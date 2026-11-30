<div align="center">

# VITALIS
### Healthcare Intelligence & Analytics

![Python](https://img.shields.io/badge/Python-102b3c?logo=python)
![SQL](https://img.shields.io/badge/SQL-167d83)
![Streamlit](https://img.shields.io/badge/Streamlit-102b3c?logo=streamlit)
![Data](https://img.shields.io/badge/Data-Synthetic-167d83)

**Turning hospital operations data into actionable business intelligence.**

</div>

## Executive overview
Vitalis models 10,000 fictional hospital encounters across five departments to demonstrate healthcare operations, revenue cycle analytics and data quality management.

| Domain | KPI |
|---|---|
| Operations | Encounter volume, average length of stay |
| Financial | Average treatment cost, modeled margin |
| Quality | Simulated 30-day readmission flag rate |
| Revenue cycle | Claims denial flag rate |

## Architecture
```mermaid
flowchart LR
 A[Synthetic data] --> B[Python validation]
 B --> C[SQLite]
 C --> D[SQL KPI analysis]
 B --> E[Streamlit dashboard]
 D --> F[Executive report]
```

## Business questions
- Which departments have the highest average costs?
- Where are simulated denial and readmission rates concentrated?
- How do monthly trends vary by department?
- Where should leadership investigate financial and operational risks?

## Run locally
```bash
pip install -r requirements.txt
python src/analyze.py
streamlit run dashboard/app.py
```
The analysis generates the CSV dataset, SQLite database and department KPI report. The dashboard supports department filters and CSV export.

## Governance and limitations
Unique encounter IDs, completeness, positive costs and stays, and binary flags are validated. All records are synthetic; no protected health information is used. Readmission flags are simulated rather than linked to patient histories. Modeled margin assumes full payment of non-denied bills; it is not actual profit. Bed utilization requires staffed-bed capacity and is not estimated. Findings are educational, not clinical recommendations.

## Repository guide
- [Data generator](src/generate.py)
- [Validation and analysis](src/analyze.py)
- [SQL queries](sql/kpis.sql)
- [Interactive dashboard](dashboard/app.py)
- [Executive interpretation](reports/README.md)
