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

- Identifies meaningful healthcare utilization patterns.
- Provides actionable recommendations supported by data.
- Produces a reproducible analytical workflow.
- Delivers a stakeholder-friendly dashboard.
- Supports informed decision-making through clear visualizations and analysis.

## Dataset

**Synthetic Healthcare Patient Analytics Dataset**

The dataset is generated deterministically by `data/generate_dataset.py`. It
contains 17,498 synthetic patient visits with age, gender, admission and
discharge dates, department, diagnosis, treatment, status, and billing fields.
The source, license, privacy statement, table grain, and field documentation are
in `data/README.md`.

**Source:** in-repository synthetic data generator, `data/generate_dataset.py`
**License:** CC0 1.0 Universal (generated dataset)
**Generated:** 08 December 2026; no external dataset was accessed.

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

- Analyzed 17,498 synthetic patient visit records.
- Dermatology had the highest visit count (2,583); department volumes were
  otherwise relatively evenly distributed.
- Total synthetic billing was $2.763 billion and average billing was $157,927.
- Mean length of stay was 180.8 days; this long average is a property of the
  synthetic generator and should not be treated as a real-world benchmark.
- A two-sided Welch t-test found no statistically significant difference in
  average billing between male and female records (p=0.1924, alpha=0.05).
- The synthetic data has no demonstrated seasonal admission pattern; trends
  should not be interpreted as real demand forecasts.

## Recommendations

1. Validate department workload patterns with approved hospital data before
   adjusting staffing or operational resources.
2. Monitor diagnoses associated with higher billing amounts to support cost management initiatives.
3. Investigate drivers of extended patient stays and improve discharge planning processes.
4. Use admission trends to improve workforce scheduling and capacity planning.
5. Continue using healthcare analytics to support evidence-based decision-making.

## Dashboard

Looker Studio Dashboard (the repository also includes a static preview in
`reports/dashboard.png`; open this link while signed out to verify reviewer access):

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
