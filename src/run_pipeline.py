from pathlib import Path

from load_data import load_csv
from clean_data import clean_dataframe
from validate_data import generate_quality_report
import logging

logging.basicConfig(
    level=logging.INFO,
    format="%(asctime)s - %(levelname)s - %(message)s"
)

def main() -> None:
    raw_file = "data/raw/food_inspections_raw.csv"
    output_file = "data/processed/cleaned_data.csv"
    report_file = "reports/data_quality_report.txt"

    Path("data/processed").mkdir(parents=True, exist_ok=True)
    Path("reports").mkdir(parents=True, exist_ok=True)

    df = load_csv(raw_file)
    original_rows = len(df)

    cleaned_df = clean_dataframe(df)
    cleaned_rows = len(cleaned_df)

    cleaned_df.to_csv(output_file, index=False)

    report = generate_quality_report(cleaned_df)
    report = (
        f"Rows before cleaning: {original_rows}\n"
        f"Rows after cleaning: {cleaned_rows}\n"
        f"Duplicates removed: {original_rows - cleaned_rows}\n\n"
        + report
    )

    with open(report_file, "w", encoding="utf-8") as file:
        file.write(report)

    logging.info("Pipeline completed successfully.")
    logging.info(f"Cleaned file written to: {output_file}")
    logging.info(f"Quality report written to: {report_file}")


if __name__ == "__main__":
    main()