import requests
import pandas as pd
from pathlib import Path


def fetch_food_inspection_data():

    url = "https://data.cityofnewyork.us/resource/43nn-pn8j.csv" #put any csv here => if not url load as a file in path

    print("Downloading dataset...")

    response = requests.get(url)

    if response.status_code != 200:
        raise Exception("Failed to download dataset")

    raw_folder = Path("data/raw")
    raw_folder.mkdir(parents=True, exist_ok=True)

    file_path = raw_folder / "food_inspections_raw.csv"

    with open(file_path, "wb") as f:
        f.write(response.content)

    print(f"Data saved to {file_path}")


if __name__ == "__main__":
    fetch_food_inspection_data()
