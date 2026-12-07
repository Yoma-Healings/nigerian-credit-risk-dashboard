# Nigerian Credit Risk & Loan Portfolio Dashboard

An interactive Streamlit portfolio dashboard presenting aggregate findings from the Data Science Nigeria Credit Risk Prediction dataset.

**Live dashboard:** Deployment pending.

## Dashboard
- Portfolio overview and GOOD/BAD dataset-label distribution
- Financial snapshot of recorded principal and expected contractual amounts
- Exploratory charts for class labels, loan amount tiers and historical repayment-delay tiers
- Methodology, project status, data limitations and privacy notes

## Selected figures
| Metric | Value |
|---|---:|
| Current-loan records | 4,368 |
| GOOD-labelled records | 3,416 (78.21%) |
| BAD-labelled records | 952 (21.79%) |
| Total principal recorded | ₦77,790,000.00 |
| Total expected amount due | ₦92,852,225.70 |
| Expected amount due less principal | ₦15,062,225.70 |

GOOD/BAD are the dataset's supplied labels, not verified repayment, default, delinquency or NPL outcomes. The amount due less principal is a contractual difference, not realised income or profit.

## Run locally
Use Python 3.10+ in a supported 64-bit environment:
```bash
pip install -r requirements.txt
streamlit run app.py
```

## Repository contents
- `app.py` — Streamlit dashboard
- `reports/` — aggregate KPI tables and portfolio-safe reports
- `visuals/` — aggregate charts only
- `requirements.txt` — Python dependencies

This repository excludes raw CSVs, row-level customer data, the original notebook and database files.

## Project status and limitations
The project includes data quality review, exploratory analysis, aggregate reporting and candidate feature preprocessing work. Predictive classifier training and validated model evaluation remain pending. This is a descriptive portfolio dashboard, not a live underwriting or credit-scoring system. See `reports/project_audit_report.md`.

## Data source
[Data Science Nigeria Credit Risk Prediction — Kaggle](https://www.kaggle.com/competitions/data-science-nigeria-credit-risk-prediction/data)

## Privacy
The source repository remains private because its earlier Git history contained customer-level material. This is a fresh public repository containing only selected aggregate outputs and dashboard files. Do not add raw data, customer-level extracts, credentials or unreviewed notebook outputs.
