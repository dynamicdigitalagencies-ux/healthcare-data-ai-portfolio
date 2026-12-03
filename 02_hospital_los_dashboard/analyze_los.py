#!/usr/bin/env python3
"""
Project B: Hospital Length-of-Stay (LOS) Bottleneck Analysis (Synthetic Dataset)
Reports sample size, median, and interquartile range (IQR) across service lines & discharge groups.
"""
import pandas as pd

df = pd.read_csv("synthetic_encounters.csv")
assert (df["length_of_stay_days"] > 0).all(), "Invalid non-positive LOS detected"

def iqr(series):
    return series.quantile(0.75) - series.quantile(0.25)

print("=== LENGTH OF STAY BY SERVICE LINE (DAYS) ===")
summary = df.groupby("service_line")["length_of_stay_days"].agg(
    encounters="count",
    median_los="median",
    iqr_los=iqr,
    mean_los="mean",
).round(2)
print(summary)

print("\n=== LENGTH OF STAY BY DISCHARGE DISPOSITION ===")
disp_summary = df.groupby("discharge_disposition_group")["length_of_stay_days"].agg(
    encounters="count",
    median_los="median",
    iqr_los=iqr,
).round(2)
print(disp_summary)
