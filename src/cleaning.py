"""
Reusable Data Auditing & Cleaning Pipeline for Kenya Agricultural Dataset.
Evaluates all six data quality dimensions and returns (clean_df, cleaning_log).
"""
import numpy as np
import pandas as pd


def audit_crop_data(prod_df: pd.DataFrame, counties_df: pd.DataFrame) -> pd.DataFrame:
    """
    Audits raw crop_production against the six data quality dimensions.
    Returns a structured audit summary DataFrame.
    """
    dup_count = int(prod_df.duplicated(subset=["record_id"]).sum())

    standard_crops = {"Maize", "Beans", "Sorghum", "Irish Potatoes"}
    standard_seasons = {"Long Rains", "Short Rains"}
    inconsistent_text = int(
        (~prod_df["crop"].isin(standard_crops)).sum()
        + (~prod_df["season"].isin(standard_seasons)).sum()
    )

    missing_rain = int(prod_df["rainfall_mm"].isna().sum())
    missing_sub = int(prod_df["fertilizer_subsidy_pct"].isna().sum())

    slash_dates = int(prod_df["report_date"].astype(str).str.contains("/").sum())
    invalid_area = int((pd.to_numeric(prod_df["area_planted_ha"], errors="coerce") <= 0).sum())

    # Unit-error outliers: yield > 40 t/ha (physically impossible for Kenyan smallholder staples)
    temp_area = pd.to_numeric(prod_df["area_planted_ha"], errors="coerce")
    temp_prod = pd.to_numeric(prod_df["production_tonnes"], errors="coerce")
    implied_yield = np.where(temp_area > 0, temp_prod / temp_area, np.nan)
    outlier_count = int((implied_yield > 40.0).sum())

    valid_county_ids = set(counties_df["county_id"].unique())
    orphan_count = int((~prod_df["county_id"].isin(valid_county_ids)).sum())

    audit_rows = [
        {
            "Dimension": "1. Uniqueness",
            "Issue": "Exact duplicate record_id entries",
            "Column": "record_id",
            "Rows_Affected": dup_count,
            "Resolution": "Drop duplicate record_id rows keeping first occurrence"
        },
        {
            "Dimension": "2. Consistency",
            "Issue": "Leading/trailing spaces and inconsistent casing",
            "Column": "crop, season",
            "Rows_Affected": inconsistent_text,
            "Resolution": "Strip whitespace and apply Title Case standardization"
        },
        {
            "Dimension": "3. Completeness",
            "Issue": "Missing seasonal rainfall and subsidy coverage values",
            "Column": "rainfall_mm, fertilizer_subsidy_pct",
            "Rows_Affected": missing_rain + missing_sub,
            "Resolution": "Impute rainfall by county-season median; subsidy by crop median + add flag"
        },
        {
            "Dimension": "4. Validity",
            "Issue": "Slash-formatted dates (YYYY/MM/DD) and non-positive area (<= 0 ha)",
            "Column": "report_date, area_planted_ha",
            "Rows_Affected": slash_dates + invalid_area,
            "Resolution": "Normalize dates to ISO YYYY-MM-DD; replace area <= 0 with county-crop median"
        },
        {
            "Dimension": "5. Accuracy",
            "Issue": "Unit-entry spikes (kg entered as tonnes, yield > 40 t/ha)",
            "Column": "production_tonnes",
            "Rows_Affected": outlier_count,
            "Resolution": "Rescale 100x unit-entry spikes (/ 100) and flag via is_rescaled_outlier"
        },
        {
            "Dimension": "6. Integrity",
            "Issue": "Orphan foreign keys referencing unknown county_id ('KE99')",
            "Column": "county_id",
            "Rows_Affected": orphan_count,
            "Resolution": "Exclude orphan county records with no valid county metadata"
        },
    ]
    return pd.DataFrame(audit_rows)


def clean_crop_data(prod_df: pd.DataFrame, counties_df: pd.DataFrame):
    """
    Cleans raw crop_production data and merges county metadata.

    Parameters:
        prod_df (pd.DataFrame): Raw crop production records.
        counties_df (pd.DataFrame): Reference table of 47 Kenyan counties.

    Returns:
        tuple: (clean_df, cleaning_log)
    """
    log = []
    df = prod_df.copy()
    initial_rows = len(df)

    # 1. Uniqueness: Deduplicate by record_id
    df = df.drop_duplicates(subset=["record_id"]).reset_index(drop=True)
    log.append(f"[Uniqueness] Removed {initial_rows - len(df)} duplicate rows based on record_id.")

    # 2. Consistency: Normalize text columns
    df["crop"] = df["crop"].astype(str).str.strip().str.title()
    df["season"] = df["season"].astype(str).str.strip().str.title()
    log.append("[Consistency] Standardized 'crop' and 'season' strings using strip().title().")

    # 3. Integrity: Remove orphan foreign keys not in counties_df
    valid_ids = set(counties_df["county_id"].unique())
    orphan_mask = ~df["county_id"].isin(valid_ids)
    orphan_n = int(orphan_mask.sum())
    df = df[~orphan_mask].reset_index(drop=True)
    log.append(f"[Integrity] Removed {orphan_n} orphan rows with invalid county_id (e.g., 'KE99').")

    # 4. Validity: Normalize report_date to ISO YYYY-MM-DD and fix non-positive area_planted_ha
    df["report_date"] = pd.to_datetime(
        df["report_date"].astype(str).str.replace("/", "-", regex=False)
    ).dt.strftime("%Y-%m-%d")

    df["area_planted_ha"] = pd.to_numeric(df["area_planted_ha"], errors="coerce")
    invalid_area_mask = df["area_planted_ha"].isna() | (df["area_planted_ha"] <= 0)
    invalid_area_n = int(invalid_area_mask.sum())
    df.loc[invalid_area_mask, "area_planted_ha"] = np.nan
    df["area_planted_ha"] = df["area_planted_ha"].fillna(
        df.groupby(["county_id", "crop"])["area_planted_ha"].transform("median")
    )
    log.append(f"[Validity] Standardized dates to ISO format and imputed {invalid_area_n} non-positive area values.")

    # 5. Completeness: Impute missing rainfall_mm and fertilizer_subsidy_pct with flags
    df["rainfall_mm"] = pd.to_numeric(df["rainfall_mm"], errors="coerce")
    df["fertilizer_subsidy_pct"] = pd.to_numeric(df["fertilizer_subsidy_pct"], errors="coerce")

    df["was_imputed"] = df["rainfall_mm"].isna() | df["fertilizer_subsidy_pct"].isna()
    imputed_n = int(df["was_imputed"].sum())

    df["rainfall_mm"] = df["rainfall_mm"].fillna(
        df.groupby(["county_id", "season"])["rainfall_mm"].transform("median")
    )
    df["fertilizer_subsidy_pct"] = df["fertilizer_subsidy_pct"].fillna(
        df.groupby("crop")["fertilizer_subsidy_pct"].transform("median")
    )
    log.append(f"[Completeness] Imputed {imputed_n} rows with missing rainfall or subsidy values using group medians.")

    # 6. Accuracy: Correct 100x unit-entry errors (yield > 40 t/ha) and compute yield_t_ha
    df["production_tonnes"] = pd.to_numeric(df["production_tonnes"], errors="coerce")
    raw_yield = df["production_tonnes"] / df["area_planted_ha"]
    df["is_rescaled_outlier"] = raw_yield > 40.0
    rescaled_n = int(df["is_rescaled_outlier"].sum())
    df.loc[df["is_rescaled_outlier"], "production_tonnes"] = (
        df.loc[df["is_rescaled_outlier"], "production_tonnes"] / 100.0
    )

    df["yield_t_ha"] = (df["production_tonnes"] / df["area_planted_ha"]).round(3)
    log.append(f"[Accuracy] Rescaled {rescaled_n} 100x unit-entry production outliers and computed yield_t_ha.")

    # 7. Enrich with county attributes for downstream analysis
    clean_df = pd.merge(df, counties_df, on="county_id", how="inner")
    log.append(f"[Complete] Final clean dataset contains {len(clean_df):,} validated records across {clean_df['county_id'].nunique()} counties.")

    return clean_df, log
