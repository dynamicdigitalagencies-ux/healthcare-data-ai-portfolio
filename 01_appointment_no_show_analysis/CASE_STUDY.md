# Case Study A: Outpatient Appointment No-Show Operational Analysis

## 1. Executive Summary
- **Dataset:** 120 synthetic outpatient encounters (`synthetic_appointments.csv`), zero PHI/patient identifiers.
- **Overall No-Show Rate:** `25.8%` (31 missed appointments out of 120).
- **Key Operational Finding:** Appointments without automated reminders (`No`) experienced a **`42.4%`** no-show rate compared to **`19.5%`** when a reminder was delivered.

## 2. Executed Console Output
```text
=== OVERALL APPOINTMENT COHORT SUMMARY ===
Total Appointments: 120
Overall No-Show Rate: 25.8% (31 missed)

=== NO-SHOW RATE BY REMINDER STATUS ===
               total  missed  no_show_rate
reminder_sent                             
No                33      14         0.424
Yes               87      17         0.195

=== NO-SHOW RATE BY BOOKING LEAD-TIME BAND ===
                total  missed  no_show_rate
lead_time_band                             
0-2 Days           40       6         0.150
3-7 Days           38      11         0.289
8-14 Days          10       1         0.100
15+ Days           32      13         0.406

=== NO-SHOW RATE BY APPOINTMENT TYPE ===
                      total  missed  no_show_rate
appointment_type                                 
Diagnostic Lab           28       7         0.250
Follow-Up                32       8         0.250
General Consultation     28       6         0.214
Specialty Clinic         32      10         0.312
```

## 3. Visual Chart
![No-Show Analysis](./no_show_analysis_chart.png)

## 4. Limitations & Ethical Guardrails
- Observational associations in synthetic data do not establish individual patient causality.
- Recommended pilot: Add an automated T-48h + T-24h SMS/WhatsApp reminder for bookings with `booking_lead_days >= 8` without penalizing or deprioritizing patients.
