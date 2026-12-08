import pandas as pd


def clean_data(df: pd.DataFrame) -> tuple[pd.DataFrame, list[str]]:
    """Return a cleaned copy of the patient data and an auditable cleaning log."""
    clean = df.copy()
    cleaning_log: list[str] = []

    duplicate_count = int(clean.duplicated().sum())
    if duplicate_count:
        clean = clean.drop_duplicates()
        cleaning_log.append(f"Removed {duplicate_count} duplicate rows.")

    for column in ("patient_id", "first_name", "last_name", "phone", "email"):
        if column in clean.columns:
            clean = clean.drop(columns=[column])
            cleaning_log.append(f"Removed {column} to reduce identification risk.")

    for column in ("admission_date", "discharge_date"):
        if column in clean.columns:
            clean[column] = pd.to_datetime(clean[column], errors="coerce")

    if {"admission_date", "discharge_date"}.issubset(clean.columns):
        clean["length_of_stay"] = (
            clean["discharge_date"] - clean["admission_date"]
        ).dt.days
        invalid_stays = int(
            clean["length_of_stay"].isna().sum()
            + clean["length_of_stay"].lt(0).sum()
        )
        clean.loc[clean["length_of_stay"] < 0, "length_of_stay"] = pd.NA
        if invalid_stays:
            cleaning_log.append(
                f"Set length_of_stay to missing for {invalid_stays} rows with "
                "unparseable dates or discharge before admission; retained those "
                "visits for analyses that do not require a valid stay duration."
            )
        cleaning_log.append(
            "Converted admission/discharge dates and calculated stay duration in days."
        )

    if "age" in clean.columns:
        clean["age"] = pd.to_numeric(clean["age"], errors="coerce")
        invalid_ages = int(
            (clean["age"].lt(0) | clean["age"].gt(120) | clean["age"].isna()).sum()
        )
        if invalid_ages:
            clean = clean.loc[clean["age"].between(0, 120)].copy()
            cleaning_log.append(f"Removed {invalid_ages} rows with invalid ages.")

    if "bill_amount" in clean.columns:
        clean["bill_amount"] = pd.to_numeric(clean["bill_amount"], errors="coerce")
        invalid_bills = int(
            (clean["bill_amount"].lt(0) | clean["bill_amount"].isna()).sum()
        )
        if invalid_bills:
            clean = clean.loc[clean["bill_amount"] >= 0].copy()
            cleaning_log.append(f"Removed {invalid_bills} rows with invalid bills.")

    for column in ("gender", "department", "diagnosis", "treatment", "status"):
        if column in clean.columns:
            original = clean[column]
            clean[column] = original.astype("string").str.strip()
            changed = int(original.astype("string").ne(clean[column]).sum())
            if changed:
                cleaning_log.append(
                    f"Trimmed surrounding whitespace in {changed} {column} values."
                )

    return clean.reset_index(drop=True), cleaning_log
