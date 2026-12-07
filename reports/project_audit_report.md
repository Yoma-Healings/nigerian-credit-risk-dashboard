# Project Quality and Readiness Audit

## 1. Repository review

The repository is being organised to contain:
- a sanitised analysis notebook;
- aggregate KPI summaries;
- descriptive charts;
- project methodology, findings and limitations;
- source-data download instructions;
- SQL and dependency guidance.

Raw competition files, row-level processed datasets and customer-level database files are excluded from the public project deliverables.

## 2. Phase status

| Phase | Status | Evidence and remaining work |
|---|---|---|
| Phase 1 – Data understanding and quality | Completed in working notebook | Schema review, missing-value assessment, duplicate investigation, customer matching and master-table preparation are documented. Re-run to reproduce results. |
| Phase 2 – Exploratory and SQL analysis | Analysis artifacts available | Portfolio summaries, GOOD/BAD label analysis, grouped analysis, charts and SQL investigations are present. Validate subgroup counts and definitions before relying on each segment result. |
| Phase 3 – Feature preparation and preprocessing | Partially implemented | Candidate features, stratified split and preprocessing code are present. Re-run and verify the pipeline; confirm application-time availability and leakage controls. |
| Phase 3 – Model training and evaluation | Pending | No completed classifier comparison or validated evaluation metrics are claimed. |
| Phase 4 – Portfolio documentation | Updated | README, report, business considerations, aggregate summaries and publishing copy are included. |

## 3. Verified portfolio figures in the supplied summary

- Current-loan records: 4,368.
- GOOD-labelled records: 3,416 (78.21%).
- BAD-labelled records: 952 (21.79%).
- Total principal: ₦77,790,000.00.
- Total expected amount due: ₦92,852,225.70.
- Expected amount due less principal: ₦15,062,225.70.

These are dataset and summary-table figures. The class proportions are not described as default or NPL rates. The contractual amount difference is not described as realised income or profit.

## 4. Privacy and release checklist

- [x] Repository visibility changed to private during remediation.
- [x] Notebook copied to `notebooks/` with cell outputs cleared.
- [x] Colab execution metadata and notebook author/user identifiers removed from the sanitised copy.
- [x] Unverified dashboard and public-tunnel launch cells removed from the shared notebook.
- [x] Raw/customer-level datasets and customer-level database files are not part of the intended public deliverables.
- [ ] Review the full Git history before making the repository public. A deletion or replacement commit does not erase sensitive content from earlier commits.
- [ ] Re-run the notebook privately and inspect all newly generated outputs before any public release.
- [ ] Complete model training, evaluation and leakage review before describing the project as a predictive credit-risk model.

## 5. Release decision

The repository can be used as a private working portfolio project in its current documentation state. It should **not** be made public until the prior Git history has been checked and, if necessary, cleaned, and the notebook and all files have been reviewed for sensitive information. Predictive modelling remains incomplete.
