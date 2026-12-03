# Healthcare Operations Data & AI Portfolio

**Author:** Donga Jenish Narendrakumar  
**Credentials:** Diploma in Animal Husbandry (Noble University) | Certificate in AI & Primary Treatment (CHRETD) | AI in Healthcare Specialization (Stanford Online / Coursera)

> **Privacy & Governance Notice:** All datasets in this repository are **100% synthetically generated** for operational analytics demonstration. Zero real patient records, clinical diagnoses, or Protected Health Information (PHI) are stored or processed here.

## Included Operational Analytics Projects

1. **[01_appointment_no_show_analysis](./01_appointment_no_show_analysis/)** — Evaluates outpatient no-show associations across booking lead-time bands, reminder delivery, and consultation types (`synthetic_appointments.csv` + `analyze_no_shows.py`).
2. **[02_hospital_los_dashboard](./02_hospital_los_dashboard/)** — Measures inpatient length-of-stay distributions using Median & IQR across clinical service lines and discharge dispositions to identify operational bottlenecks (`synthetic_encounters.csv` + `analyze_los.py`).
3. **[03_claims_data_quality_audit](./03_claims_data_quality_audit/)** — Automated pre-reporting data quality audit flagging duplicate IDs, missing categories, negative amounts, and date-sequence anomalies (`synthetic_claims.csv` + `audit_claims_quality.py`).

## Governance & Documentation
- **[DATA_DICTIONARY.md](./DATA_DICTIONARY.md)** — Complete schema definitions, allowed values, units, and quality rules for all three datasets.
- **[RISK_REGISTER.md](./RISK_REGISTER.md)** — Privacy, confounding bias, and human-in-the-loop operational risk controls.
