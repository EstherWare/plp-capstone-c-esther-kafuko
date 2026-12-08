# Data Documentation

## Source, license, and access

- **Dataset:** [Healthcare Patient Analytics Dataset](https://www.kaggle.com/datasets/abbas829/healthcare-patient-analytics-dataset)
- **Publisher:** Abbas829 on Kaggle
- **License:** CC BY-SA 4.0. Attribute the dataset publisher and share adaptations under the same license.
- **Accessed:** 08 December 2026
- **Local file:** `data/healthcare_data.csv` (17,498 records; approximately 2.6 MB)

The Kaggle page describes the data as simulated/synthetic. The original CSV is
included in this repository; no generator is used. It is small enough to store
directly in GitHub.

## Table grain and fields

One row represents one synthetic patient visit. The supplied CSV contains:

| Field | Description |
|---|---|
| `patient_id` | Synthetic patient identifier |
| `first_name`, `last_name` | Synthetic name fields |
| `age` | Age in years |
| `gender` | Gender category (`Female`, `Male`, or `Other`) |
| `phone`, `email` | Synthetic contact fields |
| `department` | Hospital department |
| `diagnosis` | Diagnosis category |
| `treatment` | Treatment category |
| `admission_date`, `discharge_date` | Visit date fields |
| `status` | Visit status |
| `bill_amount` | Synthetic bill amount; currency/unit is not specified by the source |

## Ethics and privacy

The data are described by the publisher as synthetic, not real patient records.
Nonetheless, the raw file includes direct-identifier-like fields
(`patient_id`, names, phone, and email). Age, gender, diagnosis, treatment,
status, dates, and billing are sensitive when connected to an individual.

`src/cleaning.py` removes the identifier-like fields before analysis. Published
results are aggregate tables and charts; no individual rows or identifiers are
published. The dashboard and reports are for educational analysis only, not
clinical decisions. The data license is not a substitute for privacy review.

## Preparation limitations

The raw data has 17,498 records and no observed missing values, exact duplicate
rows, or duplicate patient IDs. A chronology audit finds 4,382 rows where the
discharge date precedes admission. These rows remain available for analyses
unrelated to length of stay, but their derived `length_of_stay` is set to
missing. Length-of-stay statistics therefore use only the 13,116 chronologically
valid records. This is a material source-data limitation and should be stated
when presenting those results.

The data dictionary and source do not define billing currency, methodology for
generating the observations, or whether the date fields reflect actual
admissions. Do not treat its results as real-world hospital benchmarks.
