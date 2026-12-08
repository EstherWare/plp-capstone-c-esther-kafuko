# Healthcare Patient Analytics Capstone Project

## Business Problem

Healthcare facilities generate large volumes of patient data every day. Without proper analysis, it becomes difficult to identify patterns in patient demographics, departmental workload, treatment utilization, billing trends, and hospital operations. Hospital management requires data-driven insights to support resource allocation, improve operational efficiency, and enhance healthcare service delivery.

## Stakeholder

Hospital Operations Manager

## Business Decision

Determine which departments, diagnoses, and patient groups require the greatest healthcare resources and identify opportunities to improve hospital operations and resource allocation.

## Analytical Questions

1. What are the demographic characteristics of patients in the dataset?
2. Which hospital departments handle the highest patient volumes?
3. How do billing amounts vary across departments and diagnoses?
4. Which diagnoses occur most frequently among patients?
5. Are there significant differences in billing amounts between patient groups?

## Success Criteria

The project will be considered successful if it:

- Reports issue counts for all six quality dimensions, with every cleaning
  exclusion or retained-invalid-field decision explained.
- Removes all direct identifiers from the analysis table and persists all
  retained source visits with a cleaning log in SQLite.
- Provides at least five runnable SQL queries, including JOIN, HAVING, and a
  window function.
- Defines the numerator/denominator and units for every KPI and reports a
  two-sided statistical test at alpha = 0.05 with a correct interpretation.
- Publishes the chart/report, two-page executive summary, filterable Excel
  table, and a presentation of no more than ten slides.

## Dataset

The project uses the Kaggle [Healthcare Patient Analytics Dataset](https://www.kaggle.com/datasets/abbas829/healthcare-patient-analytics-dataset) by Abbas829, described by its publisher as simulated/synthetic. The original 17,498-row CSV is included at `data/healthcare_data.csv`. **License:** CC BY-SA 4.0. **Accessed:** 08 December 2026. Field definitions and privacy notes are documented in `data/README.md`.

## Tools Used

- Python
- Pandas
- NumPy
- SQLite
- Matplotlib
- Seaborn
- SciPy
- Looker Studio
- OpenPyXL
- GitHub

## Repository Structure

```text
data/               Dataset and documentation
src/                Reusable cleaning functions
notebooks/          Analysis notebooks
sql/                SQL queries
reports/            Reports and presentation files
database/           SQLite database
```

## Project Workflow

### Phase 1: Ask

Defined the healthcare business problem, stakeholder requirements, analytical questions, and success criteria.

### Phase 2: Prepare

Documented the dataset source, structure, field definitions, and ethics/privacy considerations.

### Phase 3: Process

Performed data cleaning, data quality assessment, privacy protection, and feature engineering.

### Phase 4: Analyze

Conducted exploratory data analysis, SQL analysis, KPI reporting, and statistical testing.

### Phase 5: Share

Developed a Looker Studio dashboard, stakeholder summary report, executive summary, and presentation slides.

## Key Findings

- The raw file contains 17,498 simulated visits with no missing values, exact
  duplicate rows, or duplicate patient IDs.
- 4,382 records have a discharge date before admission. They are retained for
  other analyses, but excluded from length-of-stay calculations; the 13,116
  valid records average 282.8 days.
- Orthopedics has the most visits (2,581 of 17,498); department counts range
  from 2,453 to 2,581.
- Total billing is 1,762,344,327.14 source units and mean billing is
  100,716.90 units. The dataset does not specify currency.
- Cancer records have the highest mean bill amount (103,293.18 source units)
  among diagnosis groups; this is descriptive and not evidence of treatment
  cost differences in real healthcare.
- A two-sided Welch t-test found no statistically significant difference in
  mean billing for male vs female records (p=0.6142, alpha=0.05). The `Other`
  category is not part of this two-group test.

## Recommendations

1. Treat the results as an analysis of simulated data, not evidence for actual
   staffing or clinical decisions.
2. Resolve or investigate the 4,382 reversed date pairs before using length of
   stay; report the valid denominator alongside any stay statistic.
3. Confirm billing currency and definitions with the source before interpreting
   cost measures.
4. Validate these patterns against approved real-world data before proposing
   operational changes.

## Dashboard

Looker Studio Dashboard (the repository also includes a static preview in
`reports/dashboard.png`). Before submitting, confirm the live link is publicly
accessible and that its displayed metrics match the corrected analysis; the
static preview is current but its filter labels are not interactive:

https://datastudio.google.com/reporting/5757a553-25f0-4266-9a9b-fcaa1f0a6b1a

## How to Run

### 1. Clone the Repository

```bash
git clone https://github.com/EstherWare/plp-capstone-c-esther-kafuko.git
```

### 2. Navigate to the Project Folder

```bash
cd plp-capstone-c-esther-kafuko
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Run Notebooks in Order

1. notebooks/01_cleaning.ipynb
2. notebooks/02_eda.ipynb
3. notebooks/03_analysis.ipynb

After running the notebooks, rebuild the dashboard preview, executive-summary
PDF, presentation PDF, and Excel workbook from the SQLite output:

```bash
python reports/build_reports.py
```

## Deliverables

The project includes:

- Data Quality Audit
- Reusable Cleaning Pipeline
- Exploratory Data Analysis
- SQL Analysis
- KPI Scorecard
- Statistical Testing
- Looker Studio Dashboard
- Executive Summary
- Stakeholder Excel Report
- Presentation Slides

## Author

**Esther Kafuko**

PLP Data Analytics Capstone Project (Track C)

December 2026
