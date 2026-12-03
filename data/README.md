# Dataset Documentation, Grain, and Ethics & Privacy Statement

## 1. Data Source, Licence, and Access Details
* **Data Source:** **World Bank Open Data — World Development Indicators (WDI)** (`https://api.worldbank.org/v2/`), Agriculture, Rural Development & Climate series (`AG.YLD.CREL.KG`, `AG.PRD.CREL.MT`, `AG.LND.ARBL.ZS`, `AG.LND.PRCP.MM`, `AG.CON.FERT.ZS`) across 48 Sub-Saharan African countries (1990–2023).
* **Reproducible Fetch Script:** `data/fetch_data.py` (queries the official World Bank v2 REST API directly and builds the two relational CSV tables).
* **Licence:** Creative Commons Attribution 4.0 International (**CC BY 4.0** — World Bank Open Data Terms of Use).
* **Date Accessed:** December 3, 2026.

## 2. Relational Schema & Table Grain
The dataset consists of two relational tables loaded into SQLite (`data/ssa_agri.db`):

1. **`countries` (Dimension Table — 48 rows)**
   * **Grain:** One row per Sub-Saharan African country (`country_code` ISO-3 PK).
   * **Fields:** `country_code`, `country_name`, `sub_region` (East Africa, West Africa, Southern Africa, Central Africa), `income_group`.
2. **`agri_indicators` (Fact Table — > 6,000 raw indicator-year rows / 1,632 country-year panel rows)**
   * **Grain:** One row per country and year (`1990–2023`), pivoting five official World Bank agricultural and climate indicators into wide analytical columns plus a standardized ISO date (`report_date`).
   * **Fields:** `record_id` (PK), `country_code` (FK), `year`, `report_date`, `cereal_yield_kg_ha`, `cereal_prod_tonnes`, `arable_land_pct`, `annual_precip_mm`, `fertilizer_kg_ha`, `yield_t_ha` (derived).

## 3. Ethics & Privacy Statement (Kenya Data Protection Act, 2019)
* **Personal & Sensitive Data Assessment:** Under the **Kenya Data Protection Act (2019)**, individual smallholder farmer names, national IDs, phone numbers, and farm GPS coordinates constitute Personally Identifiable Information (PII).
* **De-identification & Aggregation Controls:** All World Bank World Development Indicators used in this study are strictly **national-level macro-aggregates** published openly by international statistical agencies.
* **Re-identification Prevention:** Zero individual farm, household, or personal records exist in the raw or processed tables; no published chart, SQL result, Excel workbook, or Looker Studio map can identify any individual.ublishing outputs.
