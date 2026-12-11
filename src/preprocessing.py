import pandas as pd

REQUIRED_COLUMNS = ["experience", "education", "job_role", "salary"]

def preprocess_data(data):
    if not isinstance(data, pd.DataFrame):
        raise TypeError("Input data must be a pandas DataFrame.")

    missing_columns = [column for column in REQUIRED_COLUMNS if column not in data.columns]
    extra_columns = [column for column in data.columns if column not in REQUIRED_COLUMNS]

    if missing_columns or extra_columns:
        raise ValueError(
            f"Invalid dataset columns. Missing: {missing_columns}; Extra: {extra_columns}"
        )

    cleaned_data = data[REQUIRED_COLUMNS].copy()

    cleaned_data["experience"] = pd.to_numeric(
        cleaned_data["experience"], errors="coerce"
    )
    cleaned_data["salary"] = pd.to_numeric(
        cleaned_data["salary"], errors="coerce"
    )

    cleaned_data["education"] = cleaned_data["education"].astype("string").str.strip()
    cleaned_data["job_role"] = cleaned_data["job_role"].astype("string").str.strip()

    cleaned_data = cleaned_data.dropna(subset=REQUIRED_COLUMNS)
    cleaned_data = cleaned_data[
        (cleaned_data["experience"] >= 0) &
        (cleaned_data["salary"] > 0) &
        (cleaned_data["education"] != "") &
        (cleaned_data["job_role"] != "")
    ]

    cleaned_data = cleaned_data.drop_duplicates().reset_index(drop=True)

    if cleaned_data.empty:
        raise ValueError("No valid employee records are available after preprocessing.")

    return cleaned_data
