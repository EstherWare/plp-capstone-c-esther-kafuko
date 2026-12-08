# Executive Summary

## Big Idea

This project analyzes 17,498 **synthetic** healthcare visits to demonstrate a
reproducible workflow for a Hospital Operations Manager. The analysis can
illustrate how to review department workload and billing, but it does not
describe an actual hospital and should not drive operational decisions.

## Key Findings

- The clean SQLite table contains 17,498 patient visit records.
- Dermatology has the most visits (2,583), while counts across all seven
  departments are relatively even (2,457–2,583).
- Total synthetic billing is $2.763 billion and average billing is $157,927.
- Mean length of stay is 180.8 days. This is an unrealistic generator artifact,
  not a representative hospital benchmark.
- A two-sided Welch t-test comparing male and female average bills is not
  statistically significant (p=0.1924, alpha=0.05). This does not prove that
  the group means are equivalent.

## Recommendations

1. Replace the synthetic source with approved, governed hospital data before
   making resource-allocation decisions.
2. Validate billing units and length-of-stay definitions with stakeholders; do
   not operationalize the generated 180.8-day average.
3. If confirmed on real data, monitor monthly department volume, costs, and stay
   lengths to identify changes for further investigation.

## Business Impact and Limitations

The workflow demonstrates how aggregated analysis could support capacity and
cost reviews. No real-world financial or patient-outcome impact can be estimated
from synthetic records. The data do not establish causal relationships or
forecast demand, and all measures require validation before operational use.
