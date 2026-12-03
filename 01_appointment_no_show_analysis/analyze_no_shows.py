#!/usr/bin/env python3
"""
Project A: Outpatient Appointment No-Show Operational Analysis (Synthetic Dataset)
Non-clinical operational analytics — zero PHI / patient identifiers.
"""
import pandas as pd

df = pd.read_csv("synthetic_appointments.csv")
df["is_no_show"] = (df["attendance_status"] == "No-Show").astype(int)

print("=== OVERALL APPOINTMENT COHORT SUMMARY ===")
print(f"Total Appointments: {len(df)}")
print(f"Overall No-Show Rate: {df['is_no_show'].mean():.1%} ({df['is_no_show'].sum()} missed)")

print("\n=== NO-SHOW RATE BY REMINDER STATUS ===")
print(df.groupby("reminder_sent")["is_no_show"].agg(total="count", missed="sum", no_show_rate="mean").round(3))

df["lead_time_band"] = pd.cut(
    df["booking_lead_days"],
    bins=[-1, 2, 7, 14, 60],
    labels=["0-2 Days", "3-7 Days", "8-14 Days", "15+ Days"],
)
print("\n=== NO-SHOW RATE BY BOOKING LEAD-TIME BAND ===")
print(df.groupby("lead_time_band", observed=False)["is_no_show"].agg(total="count", missed="sum", no_show_rate="mean").round(3))

print("\n=== NO-SHOW RATE BY APPOINTMENT TYPE ===")
print(df.groupby("appointment_type")["is_no_show"].agg(total="count", missed="sum", no_show_rate="mean").round(3))
