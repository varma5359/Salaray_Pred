import pandas as pd
from pathlib import Path

DATA_PATH = Path(__file__).resolve().parents[1] / "data" / "raw" / "salary_data.csv"
COLUMNS = ["experience", "education", "job_role", "salary"]

def load_data():
    if not DATA_PATH.exists():
        raise FileNotFoundError("Salary dataset not found.")
    return pd.read_csv(DATA_PATH)

def save_data(data):
    DATA_PATH.parent.mkdir(parents=True, exist_ok=True)
    data.to_csv(DATA_PATH, index=False)

def add_record(record):
    new_data = pd.DataFrame([record])
    if list(new_data.columns) != COLUMNS:
        raise ValueError("Invalid record columns.")
    data = load_data()
    updated_data = pd.concat([data, new_data], ignore_index=True)
    updated_data = updated_data.drop_duplicates()
    save_data(updated_data)
    return len(updated_data)

def add_dataset(file_path):
    new_data = pd.read_csv(file_path)
    if list(new_data.columns) != COLUMNS:
        raise ValueError("Invalid CSV columns.")
    data = load_data()
    updated_data = pd.concat([data, new_data], ignore_index=True)
    updated_data = updated_data.drop_duplicates()
    save_data(updated_data)
    return len(updated_data)
