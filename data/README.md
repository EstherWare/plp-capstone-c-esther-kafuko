# Data Documentation

## Dataset Source

This project uses a deterministic synthetic healthcare dataset generated from
`data/generate_dataset.py`. The generator creates 17,498 synthetic patient
visit records; no real patient records are included.

## License

CC0 1.0 Universal, for the generated dataset.

## Date Accessed

08 December 2026

## Dataset Description

This dataset contains synthetic healthcare patient analytics data designed for healthcare analytics, visualization, and operational analysis.

## Table Grain

One row represents a single patient healthcare visit.

## Key Fields

- `patient_id`
- `first_name`
- `last_name`
- `phone`
- `email`
- `age`
- `gender`
- `admission_date`
- `discharge_date`
- `department`
- `diagnosis`
- `treatment`
- `status`
- `bill_amount`

## Intended Use

The dataset will be used to:

- Analyze patient demographics
- Evaluate healthcare utilization patterns
- Compare departmental performance
- Assess treatment costs
- Investigate readmission risk factors
- Support operational decision-making

---

# Ethics and Privacy Statement

## Personal or Sensitive Fields

The raw synthetic file contains synthetic names, phone numbers, email addresses,
and patient identifiers. Because it is synthetic, these values do not refer to
real people, but they are treated as privacy-sensitive fields.

## Data Protection Measures

To protect privacy:

- - Patient identifiers, names, phone numbers, and emails are removed by the
  reusable cleaning pipeline.
- The cleaning pipeline uses only aggregate-level operational fields for analysis.
- Analysis will focus on aggregated trends and summaries.
- Individual patient records will not be displayed in reports or dashboards.

## Pseudonymization and Removal

The raw synthetic identifiers are pseudonymous labels. The cleaning pipeline
removes direct identifiers and never uses them in published aggregates.

## Responsible Reporting

Published charts, dashboards, and reports will present aggregated statistics only. Results are reported at departmental, regional, age-group, or population level to prevent identification of individuals.

## Ethical Considerations

The analysis is intended solely for educational and analytical purposes. Findings should not be used for clinical decision-making or treatment recommendations.
