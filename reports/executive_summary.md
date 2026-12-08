# Executive Summary

## Big Idea

The Hospital Operations Manager should direct capacity planning toward the
consistently high-volume departments while monitoring billing and length-of-stay
patterns. The analysis uses a deterministic synthetic dataset of 17,498 visits,
so findings demonstrate the workflow and should be validated with real
institutional data before operational use.

## Key Findings

- The clean SQLite table contains 17,498 patient visit records.
- The total synthetic billing amount is $2.763 billion, with an average bill of
  approximately $157,927.
- Average length of stay is approximately 181 days, but this definition and the
  synthetic date range should be checked against operational policy.
- Orthopedics and Dermatology are among the leading departments by visit volume
  and require further capacity review.
- Billing and length-of-stay variation indicate that department-level and
  patient-segment monitoring is more actionable than organization-wide averages.

## Recommendations

1. Review staffing, bed capacity, and scheduling in the leading departments.
2. Investigate billing outliers and cases with unusually long stays by
   department and diagnosis.
3. Establish monthly KPI reviews for admissions, average bill, and length of
   stay.
4. Replace the synthetic source with approved institutional data and repeat the
   analysis before making operational changes.

## Business Impact and Limitations

Expected benefits include better capacity planning and faster identification of
cost or patient-flow exceptions. The data are synthetic, not a clinical source,
and the independent-samples t-test cannot establish causation. Data-quality,
coverage, and policy definitions must be validated before implementation.
