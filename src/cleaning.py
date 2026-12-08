import pandas as pd


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Return a cleaned copy of the patient data and an auditable cleaning log."""
    clean = df.copy()
    cleaning_log: list[str] = []

    duplicate_count = int(clean.duplicated().sum())
    if duplicate_count:
        clean = clean.drop_duplicates()
        cleaning_log.append(
            f"Removed {duplicate_count} duplicate rows."
        )

    for column in ("patient_id", "first_name", "last_name", "phone", "email"):
        if column in clean.columns:
            clean = clean.drop(columns=[column])
            cleaning_log.append(
                f"Removed {column} to reduce direct or indirect identification risk."
            )

    for column in ("admission_date", "discharge_date"):
        if column in clean.columns:
            clean[column] = pd.to_datetime(clean[column], errors="coerce")

    invalid_dates = int(
        clean[["admission_date", "discharge_date"]].isna().any(axis=1).sum()
    ) if {"admission_date", "discharge_date"}.issubset(clean.columns) else 0
    if invalid_dates:
        clean = clean.dropna(subset=["admission_date", "discharge_date"])
        cleaning_log.append(
            f"Removed {invalid_dates} rows with invalid admission or discharge dates."
        )

    if {"admission_date", "discharge_date"}.issubset(clean.columns):
        clean["length_of_stay"] = (
            clean["discharge_date"] - clean["admission_date"]
        ).dt.days
        negative_stays = int((clean["length_of_stay"] < 0).sum())
        if negative_stays:
            clean = clean.loc[clean["length_of_stay"] >= 0].copy()
            cleaning_log.append(
                f"Removed {negative_stays} rows with discharge before admission."
            )
        cleaning_log.append(
            "Converted dates to datetime values and created length_of_stay in days."
        )

    if "age" in clean.columns:
        clean["age"] = pd.to_numeric(clean["age"], errors="coerce")
        invalid_ages = int(((clean["age"] < 0) | (clean["age"] > 120) | clean["age"].isna()).sum())
        if invalid_ages:
            clean = clean.loc[
                clean["age"].between(0, 120, inclusive="both")
            ].copy()
            cleaning_log.append(
                f"Removed {invalid_ages} rows with invalid ages outside 0-120."
            )

    if "bill_amount" in clean.columns:
        clean["bill_amount"] = pd.to_numeric(clean["bill_amount"], errors="coerce")
        invalid_bills = int((clean["bill_amount"] < 0).sum())
        if invalid_bills:
            clean = clean.loc[clean["bill_amount"] >= 0].copy()
            cleaning_log.append(
                f"Removed {invalid_bills} rows with negative bill amounts."
            )

    for column in ("gender", "department", "diagnosis", "treatment", "status"):
        if column in clean.columns:
            clean[column] = clean[column].astype("string").str.strip()

    missing_critical = (
        clean.isna().sum().loc[
            clean.isna().sum().gt(0)
        ].to_dict()
        if len(clean)
        else {}
    )
    if missing_critical:
        cleaning_log.append(
            "Documented remaining missing values in audited columns: "
            + ", ".join(
                f"{column}={count}" for column, count in missing_critical.items()
            )
            + "."
        )

    return clean.reset_index(drop=True), cleaning_log
