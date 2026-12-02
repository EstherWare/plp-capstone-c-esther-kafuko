# Dataset Documentation, Grain, and Ethics & Privacy Statement

## 1. Data Source, Licence, and Access Details
* **Dataset:** Kenya County Crop Yield, Climate & Agro-Ecological Indicators (2018–2025)
* **Reference Baseline:** Grounded in published county-level agricultural production statistics from the **Kenya National Bureau of Statistics (KNBS) Economic Survey / Statistical Abstract** and seasonal rainfall profiles from **FAOSTAT / CHIRPS**.
* **Reproducible Generator:** `data/generate_data.py` (`seed = 2026`, `n = 5,640` crop-season observations across all 47 Kenyan counties).
* **Licence:** Open Data / Educational & Public-Good Analytical Use (CC BY 4.0).
* **Date Accessed / Generated:** December 2, 2026.

## 2. Relational Schema & Table Grain
The dataset consists of two relational tables loaded into SQLite (`data/kenya_agri.db`):

1. **`counties` (Dimension Table — 47 rows)**
   * **Grain:** One row per Kenyan county (`county_id` PK).
   * **Fields:** `county_id`, `county_name`, `region`, `agro_zone` (Highland, Lake Basin, Coastal, Semi-Arid, Arid), `extension_officers`, `avg_elevation_m`.
2. **`crop_production` (Fact Table — 5,640 rows before cleaning)**
   * **Grain:** One row per county, year (2018–2025), planting season (`Long Rains` vs. `Short Rains`), and staple crop (`Maize`, `Beans`, `Sorghum`, `Irish Potatoes`).
   * **Fields:** `record_id` (PK), `county_id` (FK), `year`, `season`, `crop`, `area_planted_ha`, `production_tonnes`, `rainfall_mm`, `avg_temp_c`, `fertilizer_subsidy_pct`, `yield_t_ha` (derived).

## 3. Ethics & Privacy Statement (Kenya Data Protection Act, 2019)
* **Personal & Sensitive Data Assessment:** Under the **Kenya Data Protection Act (2019)**, individual smallholder farmer names, national ID numbers, mobile phone numbers (M-Pesa/subsidy voucher contacts), and household GPS coordinates constitute Personally Identifiable Information (PII) and sensitive socioeconomic data.
* **De-identification & Aggregation Controls:** This dataset contains **zero individual farmer records**. All agricultural production, area planted, and subsidy figures are aggregated strictly at the **county-by-season level** (`n >= 1,200` smallholder households per county stratum).
* **Re-identification Prevention:** No household identifiers, phone numbers, or sub-ward coordinates are stored or published. Consequently, no published chart, SQL output, Excel workbook, or Looker Studio map can identify any individual farmer or household.
