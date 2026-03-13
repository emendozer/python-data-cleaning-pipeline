import pandas as pd


def clean_dataframe(df: pd.DataFrame) -> pd.DataFrame:
    cleaned = df.copy()

    # Standardize column names
    cleaned.columns = (
        cleaned.columns.str.strip()
        .str.lower()
        .str.replace(" ", "_", regex=False)
    )

    # Strip whitespace from text columns
    for col in cleaned.select_dtypes(include="object").columns:
        cleaned[col] = cleaned[col].astype(str).str.strip()

    # Replace empty-like strings with missing values
    cleaned = cleaned.replace({
        "": pd.NA,
        "nan": pd.NA,
        "None": pd.NA
    })

    # Normalize email if present
    if "email" in cleaned.columns:
        cleaned["email"] = cleaned["email"].str.lower()

    # Normalize state if present
    if "state" in cleaned.columns:
        cleaned["state"] = cleaned["state"].str.upper()

    # Convert purchase amount if present
    if "purchase_amount" in cleaned.columns:
        cleaned["purchase_amount"] = pd.to_numeric(
            cleaned["purchase_amount"],
            errors="coerce"
        )

    # Convert signup date if present
    if "signup_date" in cleaned.columns:
        cleaned["signup_date"] = pd.to_datetime(
            cleaned["signup_date"],
            errors="coerce"
        )

    # Drop duplicate rows
    cleaned = cleaned.drop_duplicates()

    # Fill missing state values if column exists
    if "state" in cleaned.columns:
        cleaned["state"] = cleaned["state"].fillna("UNKNOWN")

    return cleaned