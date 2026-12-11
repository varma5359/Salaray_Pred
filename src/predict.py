from pathlib import Path
import joblib
import pandas as pd

MODEL_DIR = Path(__file__).resolve().parents[1] / "models"

def load_latest_model():
    latest_file = MODEL_DIR / "latest_model.txt"
    if not latest_file.exists():
        raise FileNotFoundError(
            "No trained model found. Run the automated training pipeline first."
        )

    model_name = latest_file.read_text(encoding="utf-8").strip()
    model_path = MODEL_DIR / model_name
    if not model_path.exists():
        raise FileNotFoundError("The latest model file is missing.")

    return joblib.load(model_path)

def predict_salary(record):
    required_fields = ["experience", "education", "job_role"]
    missing_fields = [field for field in required_fields if field not in record]
    if missing_fields:
        raise ValueError(f"Missing prediction fields: {missing_fields}")

    experience = float(record["experience"])
    education = str(record["education"]).strip()
    job_role = str(record["job_role"]).strip()

    if experience < 0:
        raise ValueError("Experience cannot be negative.")
    if not education or not job_role:
        raise ValueError("Education and job role cannot be empty.")

    input_data = pd.DataFrame([{
        "experience": experience,
        "education": education,
        "job_role": job_role
    }])

    model = load_latest_model()
    prediction = model.predict(input_data)[0]
    return round(float(prediction), 2)
