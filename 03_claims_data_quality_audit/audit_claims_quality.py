#!/usr/bin/env python3
"""
Project C: Healthcare Claims Data Quality & Integrity Audit Engine (Synthetic Dataset)
Flags duplicate IDs, missing categories, negative amounts, and date-order violations.
"""
import pandas as pd

df = pd.read_csv("synthetic_claims.csv")
df["service_date_dt"] = pd.to_datetime(df["service_date"])
df["submission_date_dt"] = pd.to_datetime(df["submission_date"])

dup_mask = df.duplicated(subset=["claim_id"], keep=False)
missing_cat_mask = df["service_category"].isna() | (df["service_category"].astype(str).str.strip() == "")
neg_amt_mask = df["billed_amount"] < 0
date_order_mask = df["submission_date_dt"] < df["service_date_dt"]

any_issue = dup_mask | missing_cat_mask | neg_amt_mask | date_order_mask

print("=== CLAIMS DATA QUALITY SCORECARD ===")
print(f"Total Claims Audited : {len(df)}")
print(f"Clean Valid Records  : {(~any_issue).sum()} ({(~any_issue).mean():.1%})")
print(f"Flagged Exceptions   : {any_issue.sum()}")
print(f"  - Duplicate Claim IDs        : {dup_mask.sum()}")
print(f"  - Missing Service Category   : {missing_cat_mask.sum()}")
print(f"  - Negative Billed Amount     : {neg_amt_mask.sum()}")
print(f"  - Submission < Service Date  : {date_order_mask.sum()}")

print("\n=== EXCEPTION RECORDS FOR HUMAN REVIEW ===")
print(df[any_issue][["claim_id", "service_date", "submission_date", "service_category", "billed_amount", "claim_status"]].to_string(index=False))
