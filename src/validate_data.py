import pandas as pd


def generate_quality_report(df: pd.DataFrame) -> str:
    lines = []
    lines.append("DATA QUALITY REPORT")
    lines.append("=" * 40)
    lines.append(f"Row count: {len(df)}")
    lines.append(f"Column count: {len(df.columns)}")
    lines.append("")

    lines.append("Missing values by column:")
    missing = df.isna().sum()
    for col, count in missing.items():
        lines.append(f"  - {col}: {count}")

    lines.append("")
    lines.append("Column types:")
    for col, dtype in df.dtypes.items():
        lines.append(f"  - {col}: {dtype}")

    if "email" in df.columns:
        invalid_email_count = df["email"].dropna().apply(
            lambda x: "@" not in str(x) or "." not in str(x)
        ).sum()
        lines.append("")
        lines.append(f"Invalid email count: {invalid_email_count}")

    return "\n".join(lines)