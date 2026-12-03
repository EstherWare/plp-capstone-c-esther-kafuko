# Data documentation and ethics

## Source, licence, and dates

- **Source:** The deterministic synthetic data generator in `data/generate_data.py` (seed `2026`). The generated records are not official KNBS, FAOSTAT, or CHIRPS data, and the script does not download or use those datasets.
- **Generated:** December 2, 2026.
- **Date accessed:** Not applicable; no external data source was accessed.
- **Licence:** No separate licence is assigned to the generated data in this repository. There is no repository licence file. The previous statement that this data was CC BY 4.0 was unsupported and should not be relied on.
- **Reproduction:** From the repository root, install `requirements.txt` and run `notebooks/01_cleaning.ipynb`. It calls `generate_kenya_agri_data(seed=2026)`.

The county attributes and yield/rainfall relationships are illustrative assumptions encoded in the generator. They are not measurements or verified estimates for Kenyan counties. Do not use the generated values for agricultural planning, policy, or budget allocation.

## Table grain and fields

The generator defines 47 counties in `counties` (one row per county). It creates 3,008 base combinations in `crop_production` (47 counties × 8 years × 2 seasons × 4 crops), then adds a second synthetic reporting record for each combination. The generated table therefore has two records per county/year/season/crop combination, but no reporting-block identifier to distinguish them. It then injects data-quality issues, including 24 duplicate `record_id` rows, and 10 records with an invalid county ID. The raw table has 6,040 rows; after duplicate and orphan removal, the cleaned table has 6,006 rows. Missing values and invalid areas are imputed, and 14 generated production outliers are rescaled.

### `counties` (dimension table)

- **Grain:** One row per generated county (47 rows).
- **Fields:** `county_id` (key), `county_name`, `region`, `agro_zone`, `avg_elevation_m`, `extension_officers`.

### `crop_production` (fact table)

- **Generated grain:** Two synthetic records per county/year/season/crop combination; the records have unique `record_id` values but no block identifier.
- **Fields:** `record_id`, `county_id`, `year`, `season`, `crop`, `area_planted_ha`, `production_tonnes`, `rainfall_mm`, `avg_temp_c`, `fertilizer_subsidy_pct`, `report_date`, and derived `yield_t_ha`.
- **Cleaning fields:** `was_imputed` and `is_rescaled_outlier` flag processed rows.

## Ethics and Privacy (Section 3.23)

| Review item | Fields and handling |
|---|---|
| Personal or directly identifying fields | None. The schema contains no names, national IDs, phone numbers, household coordinates, or person-level identifiers. |
| Sensitive personal fields | None. No records about real farmers or households are used. |
| Removed or pseudonymised fields | None were collected, so none were removed or pseudonymised. County names are generated geographic labels, not identifiers attached to people. |
| Published-output protections | Values are generated at county/crop/season level and do not represent individual records. No household counts or farmer sample sizes are modelled; claims about household coverage would be unsupported. |

This generator creates synthetic county-level rows, not observations about real people. Published values therefore cannot identify individuals because there are no underlying individual records. This does not constitute a privacy review of any future real dataset: if real records are substituted, document the actual personal/sensitive fields, lawful handling, minimisation or pseudonymisation, aggregation thresholds, and disclosure risks before publishing outputs.
