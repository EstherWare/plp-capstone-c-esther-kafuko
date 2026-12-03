# Climate Variability, Rainfall Deficits, and Staple Crop Productivity Across Kenyan Counties (2018–2025)

**Author:** Esther Kafuko · PLP Data Analytics Cohort 7  
**Track:** Track C — Agriculture, Climate & Food Security  
**Live Interactive Dashboard:** [View Kenya County Geo-Dashboard in Looker Studio](https://datastudio.google.com/reporting/ad353a72-2ad4-40ad-933d-d1ee7003511c)

---

## 1. Business Problem & Decision Context
Smallholder staple crop yields (`Maize`, `Beans`, `Sorghum`, `Irish Potatoes`) vary sharply across Kenya's 47 counties and semi-annual planting seasons (`Long Rains` vs. `Short Rains`). Currently, agricultural input subsidies and extension deployments are often distributed uniformly rather than targeted to rainfall-vulnerable zones.

* **Stakeholder:** Director of Agricultural Extension & Food Security, State Department for Crop Development (Nairobi).
* **Decision Informed:** Which priority counties and agro-ecological zones should receive the next cycle's subsidized drought-tolerant seed packs, sorghum substitution bundles, and micro-water-harvesting grants?

---

## 2. Key Analytical Findings
1. **Statistically Significant Regional Yield Gap ($p < 0.0001$):** High-Potential (`Highland` and `Lake Basin`) counties achieve an area-weighted Maize yield above **2.20 t/ha**, more than double the **< 1.15 t/ha** average in Arid and Semi-Arid Lands (ASAL) (confirmed via Welch's $t$-test and Mann-Whitney $U$, $p < 0.0001$).
2. **Critical 300 mm Rainfall Threshold:** Seasonal rainfall correlates strongly with Maize yield ($r > 0.75, p < 0.0001$), with productivity collapsing below **1.10 t/ha** whenever seasonal precipitation drops under **300 mm**.
3. **2019 & 2022 Drought Shocks:** Multi-year SQL window analysis (`LAG()`) demonstrates severe yield contractions in 2019 and 2022 across all five agro-ecological zones, with ASAL yield volatility (`CV > 25%`) nearly twice that of Highland counties.
4. **Long Rains Dominance vs. Sorghum Resilience:** The March–May `Long Rains` generate the clear majority of national staple tonnage, while `Sorghum` exhibits roughly half the drought sensitivity of Maize during drier `Short Rains`.
5. **Eight Tier 1 Priority Counties:** **Mandera, Wajir, Turkana, Garissa, Marsabit, Tana River, Isiolo, and Samburu** record chronic low Maize yields (`< 1.00 t/ha`), sub-300 mm seasonal rainfall, and lower baseline subsidy reach (`~26%`).

---

## 3. Interactive Dashboard Preview
![Kenya County Crop Yield & Climate Vulnerability Dashboard](reports/dashboard.png)

---

## 4. Tools & Technologies Used
* **Python 3:** `pandas`, `numpy`, `scipy` (hypothesis testing & confidence intervals), `matplotlib`, `seaborn`, `openpyxl`
* **Database & Querying:** `SQLite3` (`data/kenya_agri.db`), complex SQL (`JOIN`, `GROUP BY` + `HAVING`, `CTE`, `RANK()`, `LAG()`)
* **BI & Visualisation:** Google Looker Studio (Kenya County Geo-Chart, KPI scorecards, time-series trends, interactive filters)

---

## 5. Repository Structure
```text
plp-capstone-c-esther-kafuko/
├── README.md                          # Project overview, findings, dashboard link & run instructions
├── requirements.txt                   # Python dependencies
├── .gitignore                         # Excludes temporary raw CSVs and local SQLite binary
├── data/
│   ├── README.md                      # Data source, licence, table grain & Kenya DPA 2019 Ethics Statement
│   └── generate_data.py               # Reproducible dataset generator (seed = 2026, 47 counties, 6,006 clean rows)
├── src/
│   └── cleaning.py                    # Reusable 6-dimension audit & cleaning pipeline returning (clean_df, log)
├── notebooks/
│   ├── 01_cleaning.ipynb              # 6-dimension quality audit, cleaning log & SQLite database load
│   ├── 02_eda.ipynb                   # Univariate, bivariate & segmentation EDA with saved figures
│   └── 03_analysis.ipynb              # SQL execution (pd.read_sql), KPI scorecard, t-test & Excel export
├── sql/
│   └── queries.sql                    # 6 commented analytical SQL queries (JOIN, HAVING, CTE, Window Functions)
└── reports/
    ├── executive_summary.md           # 2-page executive report (Big Idea, findings, recommendations, limitations)
    ├── dashboard.png                  # Looker Studio interactive county geo-dashboard screenshot
    ├── slides.pdf                     # 10-slide Demo Day presentation deck
    ├── stakeholder_summary.xlsx       # Filterable Excel summary workbook for Ministry stakeholders
    └── figures/                       # Publication-grade EDA and statistical analysis figures
