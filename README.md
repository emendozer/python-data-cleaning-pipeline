

# Python Data Cleaning Pipeline

A small Python project that downloads raw public data, cleans it, validates it, and exports a cleaned dataset plus a quality report.

## Features

- Downloads real CSV data from a public source
- Loads raw data with pandas
- Standardizes column names
- Trims whitespace
- Removes duplicate rows
- Normalizes text values
- Generates a data quality report
- Exports cleaned data

## Project Structure


```
python-data-cleaning-pipeline/
├── data/
│   ├── raw/
│   └── processed/
├── reports/
├── src/
│   ├── fetch_data.py
│   ├── load_data.py
│   ├── clean_data.py
│   ├── validate_data.py
│   └── run_pipeline.py
├── README.md
├── requirements.txt
└── .gitignore
```