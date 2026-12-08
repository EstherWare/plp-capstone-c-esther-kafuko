# Executive Summary

## Big Idea

Demonstrate a reproducible analytics workflow for a Hospital Operations Manager
to examine visit volume and bill patterns. The Kaggle publisher describes this
dataset as simulated; these results do not describe an actual hospital. Source:
[Healthcare Patient Analytics Dataset](https://www.kaggle.com/datasets/abbas829/healthcare-patient-analytics-dataset),
licensed CC BY-SA 4.0.

## Key Findings

- The raw and cleaned tables each contain 17,498 visit records.
- Orthopedics has the highest volume (2,581 visits); department counts range
  from 2,453 to 2,581.
- Total billing is 1,762,344,327.14 source units and mean billing is 100,716.90
  source units. Currency is not specified by the source.
- Mean stay is 282.8 days over 13,116 chronologically valid date pairs. There
  are 4,382 rows where discharge precedes admission.
- Cancer records have the highest mean bill amount (103,293.18 source units)
  among diagnosis categories.
- A two-sided Welch test comparing male and female bills is not statistically
  significant at alpha=0.05 (p=0.6142). Failing to reject the null does not
  prove equal means; `Other` records are not included in this two-group test.

## Recommendations

1. Keep conclusions limited to simulated records; do not make real staffing or
   clinical decisions from them.
2. Investigate the 4,382 reversed admission/discharge pairs before interpreting
   length of stay, and report the valid denominator.
3. Confirm billing units and definitions with the source before describing costs.
4. Validate any candidate patterns using approved real data before proposing
   operational changes.

## Business Impact and Limitations

The deliverable demonstrates a reproducible audit, cleaning, SQL, and reporting
workflow. No real-world financial or patient outcome impact can be inferred
from simulated data. The source does not specify a billing currency or a
detailed generation method. The chronology issue affects 4,382 records; the
length-of-stay average uses only 13,116 valid date pairs. Statistical findings
are descriptive and do not establish causation.
