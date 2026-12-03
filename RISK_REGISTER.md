# Operational & Responsible AI Risk Register

| Risk ID | Scenario | Likelihood | Impact | Mitigation & Human-in-the-Loop Control |
| :--- | :--- | :--- | :--- | :--- |
| **RSK-01** | Accidental inclusion of real patient PHI/MRN records | Low | High | Strict synthetic-only data generation; automated schema check excluding name, phone, address, and MRN columns. |
| **RSK-02** | Misinterpreting observational no-show correlation as individual patient behavior | Medium | Medium | Explicit documentation that associations are non-causal; outputs inform clinic reminder timing, never patient penalization. |
| **RSK-03** | Unadjusted Length-of-Stay (LOS) comparisons across departments | Medium | Medium | Report Median & IQR rather than raw means; include case-mix and discharge-transfer caveats. |
| **RSK-04** | Treating flagged claims quality exceptions as proof of fraud | Medium | High | Label all flagged rows as `Exception for Human Billing Review` rather than automated rejection or fraud accusation. |
