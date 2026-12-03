# Case Study C: Healthcare Claims Data Quality & Integrity Audit

## 1. Executive Summary
- **Dataset:** 100 synthetic billing claims (`synthetic_claims.csv`).
- **Audit Result:** **`95%` clean pass rate** (`95/100` valid records) and **`5` flagged exception records** isolated prior to downstream financial reporting.

## 2. Executed Console Output
```text
=== CLAIMS DATA QUALITY SCORECARD ===
Total Claims Audited : 100
Clean Valid Records  : 95 (95.0%)
Flagged Exceptions   : 5
  - Duplicate Claim IDs        : 2
  - Missing Service Category   : 1
  - Negative Billed Amount     : 1
  - Submission < Service Date  : 1

=== EXCEPTION RECORDS FOR HUMAN REVIEW ===
claim_id service_date submission_date        service_category  billed_amount   claim_status
CLM-3014   2026-09-23      2026-09-26      Diagnostic Imaging       11548.58 Pending Review
CLM-3014   2026-09-12      2026-09-22 Outpatient Consultation        7895.70       Approved
CLM-3032   2026-10-10      2026-10-13      Diagnostic Imaging       -2500.00       Approved
CLM-3054   2026-10-11      2026-10-08 Outpatient Consultation       36743.60         Denied
CLM-3078   2026-09-09      2026-09-16                     NaN       23225.43      Submitted
```

## 3. Visual Chart
![Claims Quality Scorecard](./claims_quality_scorecard_chart.png)

## 4. Human-in-the-Loop Policy
- Flagged records are routed to an **Exception Queue for Human Billing Review**—never automatically denied or treated as proof of fraud.
