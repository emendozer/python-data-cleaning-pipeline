

# Python Data Cleaning Pipeline

## Overview

This project demonstrates a simple Python data pipeline that downloads, cleans, validates, and exports messy datasets.

The pipeline fetches raw data from a public dataset, processes it using **pandas**, and generates a cleaned dataset along with a **data quality report**.

This project demonstrates common data engineering tasks such as:

- Data ingestion from external sources
- Data cleaning and normalization
- Data validation and reporting
- Pipeline-style project structure

The pipeline follows a simplified **ETL workflow**:

```
Extract → Transform → Load
```

Where:

- **Extract** – download raw data  
- **Transform** – clean and standardize the dataset  
- **Load** – export the cleaned dataset and validation report

---

# Pipeline Workflow

```
Public Dataset / API
        ↓
fetch_data.py
(download raw dataset)
        ↓
load_data.py
(load dataset into pandas DataFrame)
        ↓
clean_data.py
(clean and normalize data)
        ↓
validate_data.py
(generate data quality report)
        ↓
run_pipeline.py
(export cleaned dataset)
        ↓
cleaned_data.csv + quality_report.txt
```

---

## Pipeline Workflow

```
Public Dataset / API
        ↓
fetch_data.py
(download raw data)
        ↓
load_data.py
(load into pandas DataFrame)
        ↓
clean_data.py
(remove duplicates, normalize values)
        ↓
validate_data.py
(generate data quality report)
        ↓
run_pipeline.py
(export cleaned dataset)
        ↓
data/processed/cleaned_data.csv
reports/data_quality_report.txt
```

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

### Folder Descriptions

| Folder | Purpose |
|------|------|
| `data/raw` | stores downloaded raw datasets |
| `data/processed` | stores cleaned datasets |
| `reports` | stores generated data quality reports |
| `src` | contains all pipeline scripts |

---

# Setup

## 1 Clone the Repository

```
git clone https://github.com/YOURUSERNAME/python-data-cleaning-pipeline.git
cd python-data-cleaning-pipeline
```

---

## 2 Create a Virtual Environment

### Mac / Linux

```
python3 -m venv .venv
source .venv/bin/activate
```

### Windows

```
python -m venv .venv
.venv\Scripts\activate
```

---

## 3 Install Dependencies

```
pip install -r requirements.txt
```

Main libraries used:

- pandas
- requests

---

# How to Run

## Step 1 — Download the Raw Dataset

```
python src/fetch_data.py
```

This script downloads a public dataset and saves it to:

```
data/raw/
```

Example output:

```
data/raw/food_inspections_raw.csv
```

---

## Step 2 — Run the Data Cleaning Pipeline

```
python src/run_pipeline.py
```

This pipeline will:

1. Load the raw dataset  
2. Clean and normalize the data  
3. Remove duplicate rows  
4. Convert column data types  
5. Generate a data quality report  
6. Export the cleaned dataset  

---

# Output

After running the pipeline, the following files will be generated:

```
data/processed/cleaned_data.csv
reports/data_quality_report.txt
```

### Cleaned Dataset

The cleaned dataset contains:

- standardized column names
- normalized text values
- removed duplicate records
- corrected data types

### Data Quality Report

The report includes:

- row counts
- missing values by column
- column data types
- basic validation checks

---

# Technologies Used

- Python
- pandas
- requests
- Git
- GitHub
- VS Code

---

# Example Use Cases

This type of pipeline can be used for:

- preparing messy CSV datasets
- cleaning scraped data
- preprocessing data for analysis
- building automated data ingestion workflows