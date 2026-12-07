# Exploratory Findings and Business Considerations

## 1. Portfolio snapshot

The current-loan performance table contains 4,368 records:

- 3,416 records are labelled GOOD (78.21%).
- 952 records are labelled BAD (21.79%).
- Total principal recorded is ₦77,790,000.00.
- Median principal is ₦10,000.00.
- Total expected amount due is ₦92,852,225.70.

**Important:** GOOD and BAD are the labels supplied in `good_bad_flag`. The project does not treat the BAD label as confirmed default, delinquency or NPL without a verified target definition.

## 2. What the analysis can support

The available descriptive analysis can help a lender or analyst ask further questions about:

1. How the GOOD/BAD label distribution varies across loan amount bands and loan cycles.
2. Whether historical-loan summaries are associated with the current class label.
3. How missing demographic information affects the coverage and reliability of demographic comparisons.
4. Whether the composition of the portfolio differs across contractual terms or other recorded attributes.

These are exploratory associations. They do not establish causation, a borrower's future repayment behaviour or the effectiveness of a proposed credit policy.

## 3. Business considerations for further validation

- **Data completeness:** Improve the capture and quality review of borrower attributes where legally and operationally appropriate. Do not infer missing values or assume that an absent referral means no referral.
- **Historical information:** Confirm that historical-loan features are calculated only from information available before the current loan decision.
- **Loan segmentation:** Review subgroup counts alongside percentages. Avoid decisions based on very small groups.
- **Credit policy:** Do not impose loan caps, pricing changes, collateral rules or automatic declines from these descriptive results alone.
- **Model development:** Complete and independently validate predictive modelling before presenting any score as a measure of credit risk.

## 4. Limitations

The target definition requires confirmation. Some current-loan customers do not have matching demographic or previous-loan records in the supplied files. The dataset is a historical competition sample and may not generalise to a live financial institution. No causal analysis or production model is claimed.
