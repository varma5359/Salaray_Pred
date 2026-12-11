from datetime import datetime
from pathlib import Path
import pandas as pd

from src.data_manager import load_data
from src.preprocessing import preprocess_data
from src.train_model import train_and_save_model

PROJECT_DIR = Path(__file__).resolve().parents[1]
REPORTS_DIR = PROJECT_DIR / "reports"
HISTORY_PATH = REPORTS_DIR / "training_history.csv"

def run_pipeline():
    print("\nStarting automated salary prediction pipeline...")
    raw_data = load_data()
    print(f"Records loaded: {len(raw_data)}")
    processed_data = preprocess_data(raw_data)
    print(f"Valid records after preprocessing: {len(processed_data)}")

    training_result = train_and_save_model(processed_data)
    metrics = training_result["metrics"]

    REPORTS_DIR.mkdir(parents=True, exist_ok=True)
    history_record = {
        "trained_at": datetime.now().isoformat(timespec="seconds"),
        "records_used": len(processed_data),
        "model_path": training_result["model_path"],
        "r2_score": metrics["r2_score"],
        "mae": metrics["mae"],
        "rmse": metrics["rmse"]
    }
    history_data = pd.DataFrame([history_record])
    if HISTORY_PATH.exists():
        history_data.to_csv(HISTORY_PATH, mode="a", header=False, index=False)
    else:
        history_data.to_csv(HISTORY_PATH, index=False)

    print("\nTraining completed successfully.")
    print(f"Model saved: {training_result['model_path']}")
    print(f"R2 Score: {metrics['r2_score']}")
    print(f"MAE: {metrics['mae']}")
    print(f"RMSE: {metrics['rmse']}")
    print(f"Training history: {HISTORY_PATH}")
    return training_result
