# Case Study B: Hospital Length-of-Stay (LOS) Bottleneck Analysis

## 1. Executive Summary
- **Dataset:** 120 synthetic inpatient encounters (`synthetic_encounters.csv`) across 4 service lines.
- **Key Operational Finding:** Encounters requiring `Rehab Transfer` show higher median stay durations than routine `Home` discharges, highlighting post-acute discharge coordination as a primary operational bottleneck.

## 2. Executed Console Output
```text
=== LENGTH OF STAY BY SERVICE LINE (DAYS) ===
                  encounters  median_los  iqr_los  mean_los
service_line                                               
Cardiology                36         5.0      3.0      5.25
General Medicine          26         5.0      3.0      4.65
General Surgery           33         6.0      2.0      6.73
Orthopedics               25         6.0      1.0      5.56

=== LENGTH OF STAY BY DISCHARGE DISPOSITION ===
                             encounters  median_los  iqr_los
discharge_disposition_group                                 
Home                                 35         5.0      2.0
Home Health Support                  39         5.0      3.0
Rehab Transfer                       46         7.0      2.0
```

## 3. Visual Chart
![LOS Bottleneck Chart](./los_bottleneck_chart.png)

## 4. Governance & Case-Mix Caveats
- Reported using non-parametric **Median** and **Interquartile Range (IQR)** to prevent skew from complex outliers. Never used to rank individual clinicians without formal acuity risk adjustment.
