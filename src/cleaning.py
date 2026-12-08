import pandas as pd

def clean_data(df):
    """
    Cleans healthcare patient dataset
    Returns:
        clean dataframe
        cleaning log
    """

    cleaning_log = []

    duplicates = df.duplicated().sum()

    if duplicates > 0:
        df = df.drop_duplicates()

        cleaning_log.append(
            f"Removed {duplicates} duplicate rows"
        )

    columns_to_remove = [
        "first_name",
        "last_name",
        "phone",
        "email"
    ]

    for col in columns_to_remove:
        if col in df.columns:
            df = df.drop(columns=[col])

            cleaning_log.append(
                f"Removed {col} for privacy"
            )

    if (
        "admission_date" in df.columns
        and "discharge_date" in df.columns
    ):

        df["admission_date"] = pd.to_datetime(
            df["admission_date"]
        )

        df["discharge_date"] = pd.to_datetime(
            df["discharge_date"]
        )

        df["length_of_stay"] = (
            df["discharge_date"]
            - df["admission_date"]
        ).dt.days

        cleaning_log.append(
            "Created length_of_stay field"
        )

    return df, cleaning_log
