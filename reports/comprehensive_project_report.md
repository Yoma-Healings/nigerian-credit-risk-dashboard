# Nigerian Credit Risk and Loan Portfolio Analysis

## 1. Executive summary

This project analyses 4,368 current-loan records from the Data Science Nigeria Credit Risk Prediction competition dataset. The work combines current-loan performance records, borrower demographics and previous-loan history to assess data quality, describe the loan portfolio and explore patterns associated with the dataset's `good_bad_flag` target.

The observed target distribution is 3,416 GOOD-labelled records (78.21%) and 952 BAD-labelled records (21.79%). These figures describe the dataset's class labels. They should not be described as confirmed repayment, default, delinquency or non-performing-loan rates without an authoritative definition of the target variable.

## 2. Data sources and reconciliation

The project uses three training files:

- **Current performance (`trainperf.csv`)**: 4,368 records, including current-loan attributes and `good_bad_flag`.
- **Demographics (`traindemographics.csv`)**: 4,346 rows before duplicate investigation. Twelve repeated customer IDs were identified in the initial audit; the working report recorded 4,334 rows after duplicate handling.
- **Previous loans (`trainprevloans.csv`)**: 18,183 historical loan records across 4,359 unique customers.

The customer ID is the join key. Previous-loan data is one-to-many, so it must be aggregated to customer level before joining to the current-loan table. A left join from the current performance cohort preserves the 4,368 current-loan records. The initial audit identified 1,099 current-loan customers without a matching demographic record and nine without a matching previous-loan history record. Absence of a matched history record is not proof that a borrower is a first-time customer.

## 3. Portfolio summary

| Measure | Value |
|---|---:|
| Current-loan records | 4,368 |
| Total principal | ₦77,790,000.00 |
| Average principal | ₦17,809.07 |
| Median principal | ₦10,000.00 |
| Minimum principal | ₦10,000.00 |
| Maximum principal | ₦60,000.00 |
| Total expected amount due | ₦92,852,225.70 |
| Average expected amount due | ₦21,257.38 |
| Expected amount due less principal | ₦15,062,225.70 |

The difference between expected amount due and principal is a contractual difference derived from the dataset fields. It is not a measure of realised interest, fees, revenue or profit.

## 4. Exploratory analysis

The notebook contains descriptive analysis of:

- GOOD/BAD class-label distribution;
- loan amount bands and contractual terms;
- current loan cycle and borrowing behaviour;
- historical-loan summaries and repayment-date-derived fields;
- available demographic and bank-account attributes;
- correlations and grouped summaries;
- SQL aggregations and supporting visualisations.

The BAD-label share is a descriptive classification outcome. Any segment-level comparison should include the underlying sample size and missing-data context. Small groups can produce unstable percentages. Associations do not demonstrate that loan amount, borrower tenure, geography or historical behaviour causes a particular class label.

## 5. Feature preparation and modelling readiness

The notebook includes candidate feature preparation, a stratified 80/20 train/test split and a Scikit-learn preprocessing pipeline using median imputation and scaling for numeric variables, plus constant-value imputation and one-hot encoding for categorical variables.

This is preprocessing work, not a completed predictive model. The notebook does not currently document a completed comparison of Logistic Regression and tree-based classifiers, nor validated test-set metrics. The following remain outstanding:

1. Confirm the official target definition and intended prediction point.
2. Ensure every feature would be available at the time the prediction is meant to be made.
3. Recheck historical-loan aggregation dates to prevent post-decision information leakage.
4. Train baseline and candidate classifiers using a reproducible pipeline.
5. Evaluate class-specific precision, recall, F1, confusion matrix, ROC-AUC and PR-AUC.
6. Examine threshold trade-offs, calibration and subgroup performance.
7. Document limitations before considering any operational use.

## 6. Interpretation and limitations

- `good_bad_flag` is retained as the dataset-provided GOOD/BAD label; its operational meaning is not assumed.
- Missing demographic fields and unmatched customer records may affect segment comparisons.
- Missing previous-loan history does not establish that a borrower had no earlier borrowing.
- The dataset is a historical competition dataset and may not represent a current lender's customer population.
- No causal inference, production readiness or validated underwriting policy is claimed.

## 7. Responsible next steps

Use the descriptive findings to formulate questions for further validation rather than immediate credit rules. Any future lending policy or model should be tested on representative, time-separated data, assessed for fairness and stability, reviewed by qualified risk and compliance stakeholders, and monitored after deployment.

## 8. Reproducibility and privacy

The public repository contains documentation, aggregate summaries, chart images and a notebook with outputs cleared. Raw and customer-level data, customer-level databases, credentials and identifying notebook metadata should remain in a private workspace.
