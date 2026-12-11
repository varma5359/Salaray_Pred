from datetime import datetime
from pathlib import Path

import joblib
from sklearn.compose import ColumnTransformer
from sklearn.linear_model import LinearRegression
from sklearn.model_selection import train_test_split
from sklearn.pipeline import Pipeline
from sklearn.preprocessing import OneHotEncoder, StandardScaler

from src.evaluate_model import evaluate_model

MODEL_DIR = Path(__file__).resolve().parents[1] / "models"

def create_model():
    numeric_features = ["experience"]
    categorical_features = ["education", "job_role"]

    preprocessor = ColumnTransformer(
        transformers=[
            ("numeric", StandardScaler(), numeric_features),
            ("categorical", OneHotEncoder(handle_unknown="ignore"), categorical_features)
        ]
    )

    model = Pipeline(
        steps=[
            ("preprocessor", preprocessor),
            ("regression", LinearRegression())
        ]
    )

    return model

def train_model(data):
    if len(data) < 5:
        raise ValueError("At least 5 valid records are required to train the model.")

    features = data[["experience", "education", "job_role"]]
    target = data["salary"]

    X_train, X_test, y_train, y_test = train_test_split(
        features, target, test_size=0.2, random_state=42
    )

    model = create_model()
    model.fit(X_train, y_train)

    metrics = evaluate_model(model, X_test, y_test)

    return model, metrics

def save_model(model):
    MODEL_DIR.mkdir(parents=True, exist_ok=True)

    version = datetime.now().strftime("%Y%m%d_%H%M%S_%f")
    model_name = f"salary_model_{version}.joblib"
    model_path = MODEL_DIR / model_name

    joblib.dump(model, model_path)

    latest_file = MODEL_DIR / "latest_model.txt"
    latest_file.write_text(model_name, encoding="utf-8")

    return model_path

def train_and_save_model(data):
    model, metrics = train_model(data)
    model_path = save_model(model)

    return {
        "model_path": str(model_path),
        "metrics": metrics
    }
