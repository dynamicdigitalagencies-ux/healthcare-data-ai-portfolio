# Master Data Dictionary (Synthetic Operational Datasets)

## 1. `synthetic_appointments.csv` (Project A)
| Field Name | Type | Allowed Values / Format | Sensitive? | Quality Rule |
| :--- | :--- | :--- | :--- | :--- |
| `appointment_id` | String | `APT-XXXX` | No | Primary key; unique, non-null |
| `appointment_date` | Date | `YYYY-MM-DD` | No | Valid calendar date |
| `weekday` | String | `Monday`–`Sunday` | No | Derived from `appointment_date` |
| `booking_lead_days` | Integer | `0` to `60` | No | Non-negative integer |
| `appointment_type` | String | `General Consultation`, `Follow-Up`, `Diagnostic Lab`, `Specialty Clinic` | No | Controlled vocabulary |
| `reminder_sent` | String | `Yes` / `No` | No | Non-null boolean flag |
| `prior_no_show_count` | Integer | `>= 0` | No | Synthetic historical count |
| `attendance_status` | String | `Attended` / `No-Show` | No | Target operational outcome |

## 2. `synthetic_encounters.csv` (Project B)
| Field Name | Type | Allowed Values / Format | Sensitive? | Quality Rule |
| :--- | :--- | :--- | :--- | :--- |
| `encounter_id` | String | `ENC-XXXX` | No | Primary key; unique |
| `admission_month` | String | `YYYY-MM` | No | Aggregated month (no exact DOB/admission timestamp) |
| `service_line` | String | `General Medicine`, `Orthopedics`, `Cardiology`, `General Surgery` | No | Controlled clinical department list |
| `admission_type` | String | `Emergency`, `Elective`, `Urgent` | No | Controlled vocabulary |
| `discharge_disposition_group` | String | `Home`, `Home Health Support`, `Rehab Transfer` | No | Grouped discharge destination |
| `length_of_stay_days` | Integer | `>= 1` | No | Strictly positive integer |

## 3. `synthetic_claims.csv` (Project C)
| Field Name | Type | Allowed Values / Format | Sensitive? | Quality Rule |
| :--- | :--- | :--- | :--- | :--- |
| `claim_id` | String | `CLM-XXXX` | No | Must be unique (duplicates flagged by audit) |
| `service_date` | Date | `YYYY-MM-DD` | No | Must be `<= submission_date` |
| `submission_date` | Date | `YYYY-MM-DD` | No | Must be `>= service_date` |
| `service_category` | String | Non-empty category | No | Required field |
| `billed_amount` | Float | `> 0.00` (INR) | No | Negative values flagged for review |
| `claim_status` | String | `Submitted`, `Approved`, `Pending Review`, `Denied` | No | Controlled status enum |
| `payer_group` | String | `Corporate TPA`, `Government Scheme`, `Self-Pay`, `Private Insurer` | No | Controlled payer bucket |
