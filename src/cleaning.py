import pandas as pd


def clean_data(df):

    cleaning_log = []

    duplicates = df.duplicated().sum()

    if duplicates > 0:
        df = df.drop_duplicates()

        cleaning_log.append(
            f"Removed {duplicates} duplicate rows"
        )

    missing_values = df.isnull().sum().sum()

    cleaning_log.append(
        f"Found {missing_values} missing values"
    )

    df.columns = (
        df.columns
        .str.lower()
        .str.strip()
    )

    cleaning_log.append(
        "Standardized column names"
    )

    if "email" in df.columns:
        df = df.drop(columns=["email"])
        cleaning_log.append(
            "Removed email field for privacy"
        )

    if "phone" in df.columns:
        df = df.drop(columns=["phone"])
        cleaning_log.append(
            "Removed phone field for privacy"
        )

    if "first_name" in df.columns:
        df = df.drop(columns=["first_name"])
        cleaning_log.append(
            "Removed first_name field for privacy"
        )

    if "last_name" in df.columns:
        df = df.drop(columns=["last_name"])
        cleaning_log.append(
            "Removed last_name field for privacy"
        )

    return df, cleaning_log
