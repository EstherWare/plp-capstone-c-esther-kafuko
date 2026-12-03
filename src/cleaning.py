"""
Reusable Data Auditing & Cleaning Pipeline for Real World Bank Sub-Saharan Africa
Agricultural & Climate Indicators (1990-2023).
Evaluates all six data quality dimensions and returns (clean_df, cleaning_log).
"""
import numpy as np
import pandas as pd


def audit_wb_data(raw_long_df: pd.DataFrame, countries_df: pd.DataFrame) -> pd.DataFrame:
    """
    Audits raw World Bank long-format indicator extract across all six quality dimensions.
    """
    dup_count = int(raw_long_df.duplicated(subset=["country_code", "year", "indicator_code"]).sum())

    inconsistent_codes = int((raw_long_df["country_code"].str.strip() != raw_long_df["country_code"]).sum())

    missing_vals = int(raw_long_df["value"].isna().sum())

    invalid_years = int(((raw_long_df["year"] < 1990) | (raw_long_df["year"] > 2023)).sum())

    # Check extreme yield spikes (> 15,000 kg/ha) or negative values
    yield_rows = raw_long_df[raw_long_df["indicator_name"] == "cereal_yield_kg_ha"]
    outlier_yields = int(((yield_rows["value"] <= 0) | (yield_rows["value"] > 15000)).sum())

    valid_codes = set(countries_df["country_code"].unique())
    orphan_codes = int((~raw_long_df["country_code"].isin(valid_codes)).sum())

    return pd.DataFrame([
        {
            "Dimension": "1. Uniqueness",
            "Issue": "Duplicate (country_code, year, indicator_code) records",
            "Column": "country_code, year, indicator_code",
            "Rows_Affected": dup_count,
            "Resolution": "Deduplicate on composite key keeping first valid API record"
        },
        {
            "Dimension": "2. Consistency",
            "Issue": "Whitespace or casing variance in ISO-3 country codes",
            "Column": "country_code",
            "Rows_Affected": inconsistent_codes,
            "Resolution": "Normalize country_code via strip().upper()"
        },
        {
            "Dimension": "3. Completeness",
            "Issue": "Unreported country-year World Bank indicator gaps (e.g., periodic precipitation/fertilizer)",
            "Column": "value",
            "Rows_Affected": missing_vals,
            "Resolution": "Pivot to country-year panel; impute gaps via country median & flag via was_imputed"
        },
        {
            "Dimension": "4. Validity",
            "Issue": "Out-of-range years or non-numeric indicator values",
            "Column": "year, value",
            "Rows_Affected": invalid_years,
            "Resolution": "Coerce numeric types, enforce 1990-2023 window, create ISO report_date"
        },
        {
            "Dimension": "5. Accuracy",
            "Issue": "Non-positive or implausible yield entries (<= 0 or > 15,000 kg/ha)",
            "Column": "cereal_yield_kg_ha",
            "Rows_Affected": outlier_yields,
            "Resolution": "Replace implausible values with NaN prior to country median imputation"
        },
        {
            "Dimension": "6. Integrity",
            "Issue": "Unmatched ISO-3 country codes absent from SSA countries table",
            "Column": "country_code",
            "Rows_Affected": orphan_codes,
            "Resolution": "Inner-join against verified 48-country SSA reference dimension"
        },
    ])


def clean_wb_data(raw_long_df: pd.DataFrame, countries_df: pd.DataFrame):
    """
    Cleans raw World Bank indicator data, pivots to country-year grain,
    imputes missing values transparently, and merges country metadata.

    Returns:
        tuple: (clean_df, cleaning_log)
    """
    log = []
    df = raw_long_df.copy()
    initial_rows = len(df)

    # 1. Uniqueness
    df["country_code"] = df["country_code"].astype(str).str.strip().str.upper()
    df = df.drop_duplicates(subset=["country_code", "year", "indicator_code"]).reset_index(drop=True)
    log.append(f"[Uniqueness] Deduplicated raw API extract ({initial_rows:,} -> {len(df):,} rows).")

    # 2. Integrity
    valid_codes = set(countries_df["country_code"].unique())
    df = df[df["country_code"].isin(valid_codes)].reset_index(drop=True)
    log.append(f"[Integrity] Verified all records match {len(valid_codes)} Sub-Saharan African country codes.")

    # 3. Validity & Pivot to Country-Year Grain
    df["value"] = pd.to_numeric(df["value"], errors="coerce")
    panel = df.pivot(
        index=["country_code", "year"],
        columns="indicator_name",
        values="value"
    ).reset_index()
    panel.columns.name = None
    panel["report_date"] = panel["year"].astype(str) + "-12-31"
    log.append(f"[Validity] Pivoted indicators into {len(panel):,} country-year observations with ISO report_date.")

    # 4. Accuracy: Guard against non-positive yields
    bad_yield = (panel["cereal_yield_kg_ha"] <= 0) | (panel["cereal_yield_kg_ha"] > 15000)
    panel.loc[bad_yield, "cereal_yield_kg_ha"] = np.nan
    log.append(f"[Accuracy] Flagged and nullified {int(bad_yield.sum())} implausible cereal yield entries.")

    # 5. Completeness: Track & impute missing indicator values using country median then sub-region median
    ind_cols = ["cereal_yield_kg_ha", "cereal_prod_tonnes", "arable_land_pct", "annual_precip_mm", "fertilizer_kg_ha"]
    panel["was_imputed"] = panel[ind_cols].isna().any(axis=1)
    imputed_rows = int(panel["was_imputed"].sum())

    merged = pd.merge(panel, countries_df, on="country_code", how="inner")
    for col in ind_cols:
        merged[col] = merged[col].fillna(merged.groupby("country_code")[col].transform("median"))
        merged[col] = merged[col].fillna(merged.groupby("sub_region")[col].transform("median"))
        merged[col] = merged[col].fillna(merged[col].median())

    # 6. Derived metrics
    merged["yield_t_ha"] = (merged["cereal_yield_kg_ha"] / 1000.0).round(3)
    merged.insert(0, "record_id", [f"WB{i:04d}" for i in range(1, len(merged) + 1)])
    log.append(f"[Completeness] Imputed gaps across {imputed_rows:,} country-year rows via country/sub-region medians.")

    return merged, log
    
            
         
