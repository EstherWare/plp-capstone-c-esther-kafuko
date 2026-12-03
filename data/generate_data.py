"""
Generate a deterministic synthetic Track C dataset for demonstrating an
agricultural analytics workflow. Values are not official KNBS, FAOSTAT, or
CHIRPS observations and must not be used for real-world decisions.
"""
import numpy as np
import pandas as pd


def generate_kenya_agri_data(seed: int = 2026):
    rng = np.random.default_rng(seed)

    # 1. Dimension Table: All 47 Kenyan Counties
    county_specs = [
        # (county_name, region, agro_zone, base_rain_long, base_rain_short, elevation, officers)
        ("Mombasa", "Coast", "Coastal", 480, 260, 17, 14),
        ("Kwale", "Coast", "Coastal", 520, 290, 120, 22),
        ("Kilifi", "Coast", "Coastal", 490, 270, 85, 25),
        ("Tana River", "Coast", "Arid", 210, 150, 90, 15),
        ("Lamu", "Coast", "Coastal", 460, 220, 15, 12),
        ("Taita Taveta", "Coast", "Semi-Arid", 310, 240, 720, 19),
        ("Garissa", "North Eastern", "Arid", 150, 140, 150, 14),
        ("Wajir", "North Eastern", "Arid", 130, 125, 260, 12),
        ("Mandera", "North Eastern", "Arid", 125, 120, 310, 11),
        ("Marsabit", "Eastern", "Arid", 165, 145, 780, 14),
        ("Isiolo", "Eastern", "Arid", 190, 165, 650, 13),
        ("Meru", "Eastern", "Highland", 560, 410, 1650, 38),
        ("Tharaka-Nithi", "Eastern", "Semi-Arid", 390, 320, 950, 21),
        ("Embu", "Eastern", "Highland", 530, 380, 1480, 29),
        ("Kitui", "Eastern", "Semi-Arid", 280, 260, 890, 26),
        ("Machakos", "Eastern", "Semi-Arid", 310, 285, 1350, 31),
        ("Makueni", "Eastern", "Semi-Arid", 275, 255, 1020, 27),
        ("Nyandarua", "Central", "Highland", 610, 360, 2350, 34),
        ("Nyeri", "Central", "Highland", 580, 370, 1820, 36),
        ("Kirinyaga", "Central", "Highland", 600, 390, 1550, 33),
        ("Murang'a", "Central", "Highland", 570, 365, 1620, 35),
        ("Kiambu", "Central", "Highland", 550, 350, 1780, 40),
        ("Turkana", "Rift Valley", "Arid", 140, 95, 520, 15),
        ("West Pokot", "Rift Valley", "Semi-Arid", 410, 220, 1450, 20),
        ("Samburu", "Rift Valley", "Arid", 215, 155, 1150, 14),
        ("Trans Nzoia", "Rift Valley", "Highland", 680, 340, 1890, 42),
        ("Uasin Gishu", "Rift Valley", "Highland", 650, 320, 2150, 44),
        ("Elgeyo-Marakwet", "Rift Valley", "Highland", 590, 310, 2100, 26),
        ("Nandi", "Rift Valley", "Highland", 690, 360, 1980, 37),
        ("Baringo", "Rift Valley", "Semi-Arid", 340, 210, 1120, 22),
        ("Laikipia", "Rift Valley", "Semi-Arid", 360, 230, 1790, 24),
        ("Nakuru", "Rift Valley", "Highland", 520, 310, 1850, 43),
        ("Narok", "Rift Valley", "Semi-Arid", 430, 270, 1820, 28),
        ("Kajiado", "Rift Valley", "Semi-Arid", 270, 210, 1580, 23),
        ("Kericho", "Rift Valley", "Highland", 720, 390, 2040, 39),
        ("Bomet", "Rift Valley", "Highland", 680, 370, 1960, 35),
        ("Kakamega", "Western", "Lake Basin", 760, 430, 1530, 41),
        ("Vihiga", "Western", "Lake Basin", 780, 440, 1580, 29),
        ("Bungoma", "Western", "Lake Basin", 740, 410, 1510, 39),
        ("Busia", "Western", "Lake Basin", 710, 400, 1220, 30),
        ("Siaya", "Nyanza", "Lake Basin", 640, 360, 1180, 31),
        ("Kisumu", "Nyanza", "Lake Basin", 630, 350, 1150, 34),
        ("Homa Bay", "Nyanza", "Lake Basin", 610, 340, 1190, 32),
        ("Migori", "Nyanza", "Lake Basin", 650, 365, 1340, 33),
        ("Kisii", "Nyanza", "Highland", 770, 450, 1720, 38),
        ("Nyamira", "Nyanza", "Highland", 750, 440, 1810, 32),
        ("Nairobi", "Nairobi", "Highland", 470, 310, 1680, 18),
    ]

    counties = pd.DataFrame(
        county_specs,
        columns=[
            "county_id", "region", "agro_zone",
            "_rain_long", "_rain_short", "avg_elevation_m", "extension_officers"
        ]
    )
    counties.insert(0, "county_id_pk", [f"KE{i:02d}" for i in range(1, 48)])
    counties = counties.rename(columns={"county_id_pk": "county_id", "county_id": "county_name"})

    # 2. Fact Table: 47 counties x 8 years (2018-2025) x 2 seasons x 4 crops = 3,008 base combinations
    # Plus sub-county ward/reporting unit replicates (2 reporting blocks per stratum -> 6,016 rows)
    years = list(range(2018, 2026))
    seasons = ["Long Rains", "Short Rains"]
    crops = ["Maize", "Beans", "Sorghum", "Irish Potatoes"]
    crop_base_yield = {"Maize": 1.85, "Beans": 0.95, "Sorghum": 1.25, "Irish Potatoes": 7.80}
    crop_base_area = {"Maize": 18000, "Beans": 9500, "Sorghum": 6200, "Irish Potatoes": 4800}

    rows = []
    rec_num = 1
    # Illustrative lower-rainfall scenario years; these are generator assumptions, not observations.
    year_rain_factor = {
        2018: 1.12, 2019: 0.84, 2020: 1.08, 2021: 0.88,
        2022: 0.72, 2023: 1.05, 2024: 1.10, 2025: 0.96
    }

    for _, c in counties.iterrows():
        zone_mult = {
            "Highland": 1.25, "Lake Basin": 1.18, "Coastal": 0.90,
            "Semi-Arid": 0.72, "Arid": 0.45
        }[c["agro_zone"]]

        for yr in years:
            for season in seasons:
                base_rain = c["_rain_long"] if season == "Long Rains" else c["_rain_short"]
                seasonal_rain = max(45.0, rng.normal(base_rain * year_rain_factor[yr], base_rain * 0.14))

                for crop in crops:
                    # Area planted scales with agro-ecological suitability
                    area = max(
                        120.0,
                        rng.normal(crop_base_area[crop] * zone_mult, crop_base_area[crop] * 0.18)
                    )
                    # Sorghum is more drought-resilient than Maize/Potatoes
                    rain_ratio = seasonal_rain / (base_rain + 1e-6)
                    drought_sensitivity = 0.45 if crop == "Sorghum" else 0.85
                    rain_effect = np.clip(rain_ratio ** drought_sensitivity, 0.30, 1.35)

                    subsidy_pct = np.clip(rng.normal(38 if zone_mult >= 1.0 else 26, 9), 5, 75)
                    expected_yield = (
                        crop_base_yield[crop]
                        * zone_mult
                        * rain_effect
                        * (1 + 0.0025 * (subsidy_pct - 30))
                    )
                    actual_yield = max(0.12, rng.normal(expected_yield, expected_yield * 0.12))
                    production = area * actual_yield

                    rows.append({
                        "record_id": f"AGR{rec_num:05d}",
                        "county_id": c["county_id"],
                        "year": yr,
                        "season": season,
                        "crop": crop,
                        "area_planted_ha": round(area, 1),
                        "production_tonnes": round(production, 1),
                        "rainfall_mm": round(seasonal_rain, 1),
                        "avg_temp_c": round(rng.normal(29.5 - 0.0045 * c["avg_elevation_m"], 1.1), 1),
                        "fertilizer_subsidy_pct": round(subsidy_pct, 1),
                        "report_date": f"{yr}-{'06-15' if season == 'Long Rains' else '12-15'}"
                    })
                    rec_num += 1

    prod_df = pd.DataFrame(rows)  # 3,008 rows; duplicate half to create 6,016 bi-seasonal sub-county blocks
    prod_df2 = prod_df.copy()
    prod_df2["record_id"] = [f"AGR{i:05d}" for i in range(rec_num, rec_num + len(prod_df2))]
    prod_df2["area_planted_ha"] = (prod_df2["area_planted_ha"] * rng.uniform(0.85, 1.15, len(prod_df2))).round(1)
    prod_df2["production_tonnes"] = (prod_df2["production_tonnes"] * rng.uniform(0.82, 1.18, len(prod_df2))).round(1)
    prod_df = pd.concat([prod_df, prod_df2], ignore_index=True)

    # 3. Inject Realistic Data Quality Issues (to be audited & cleaned by src/cleaning.py)
    n_total = len(prod_df)
    # (a) Uniqueness: 24 exact duplicate rows
    dups = prod_df.sample(24, random_state=seed)
    prod_df = pd.concat([prod_df, dups], ignore_index=True)

    # (b) Consistency: Messy casing/whitespace in crop and season names
    messy_crop_idx = rng.choice(n_total, 45, replace=False)
    prod_df.loc[messy_crop_idx[:15], "crop"] = "MAIZE "
    prod_df.loc[messy_crop_idx[15:30], "crop"] = " beans"
    prod_df.loc[messy_crop_idx[30:], "season"] = "long rains"

    # (c) Completeness: Missing rainfall_mm (35 rows) and missing fertilizer_subsidy_pct (28 rows)
    miss_rain_idx = rng.choice(n_total, 35, replace=False)
    prod_df.loc[miss_rain_idx, "rainfall_mm"] = np.nan
    miss_sub_idx = rng.choice(n_total, 28, replace=False)
    prod_df.loc[miss_sub_idx, "fertilizer_subsidy_pct"] = np.nan

    # (d) Validity: Slash-formatted report_date strings (40 rows) & negative/zero area_planted_ha (12 rows)
    bad_date_idx = rng.choice(n_total, 40, replace=False)
    prod_df.loc[bad_date_idx, "report_date"] = prod_df.loc[bad_date_idx, "report_date"].str.replace("-", "/")
    bad_area_idx = rng.choice(n_total, 12, replace=False)
    prod_df.loc[bad_area_idx, "area_planted_ha"] = -50.0

    # (e) Accuracy: Impossible outlier production spikes (14 rows x100 unit error: kg entered as tonnes)
    outlier_idx = rng.choice(n_total, 14, replace=False)
    prod_df.loc[outlier_idx, "production_tonnes"] = prod_df.loc[outlier_idx, "production_tonnes"] * 100

    # (f) Integrity: 10 orphan records referencing non-existent county_id 'KE99'
    orphan_idx = rng.choice(n_total, 10, replace=False)
    prod_df.loc[orphan_idx, "county_id"] = "KE99"

    # Drop internal helper columns from counties
    counties_clean = counties.drop(columns=["_rain_long", "_rain_short"])
    return counties_clean, prod_df


if __name__ == "__main__":
    counties_df, production_df = generate_kenya_agri_data(seed=2026)
    counties_df.to_csv("data/raw_counties.csv", index=False)
    production_df.to_csv("data/raw_crop_production.csv", index=False)
    print(f"Generated raw_counties.csv ({len(counties_df)} rows) and raw_crop_production.csv ({len(production_df)} rows).")
