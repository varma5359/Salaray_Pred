# Salary Prediction ML

A beginner-friendly regression-based Salary Prediction System built with Python, Pandas, and Scikit-learn.

The application allows an admin to maintain employee salary data, run an automated batch-training pipeline, preserve previous model versions, and predict salary for a new employee.

## Project workflow

1. Admin adds employee records or imports a CSV dataset.
2. New records are added to the existing dataset and exact duplicates are removed.
3. Admin runs the automated pipeline when a batch of new data is ready.
4. The pipeline validates and preprocesses all accumulated records.
5. A Linear Regression model is trained and evaluated.
6. A new timestamped model version is saved. Previous model versions are retained.
7. The latest-model pointer is updated and training metrics are appended to the training history.
8. Predictions use the latest saved model.

## Project structure

```text
Salaray_Pred/
├── data/
│   ├── raw/
│   │   └── salary_data.csv
│   └── processed/
├── models/
├── reports/
├── src/
│   ├── __init__.py
│   ├── data_manager.py
│   ├── preprocessing.py
│   ├── evaluate_model.py
│   ├── train_model.py
│   ├── pipeline.py
│   └── predict.py
├── main.py
├── requirements.txt
├── README.md
└── .gitignore
```

## Dataset columns

| Column | Description |
|---|---|
| `experience` | Years of work experience |
| `education` | Education level |
| `job_role` | Employee job role |
| `salary` | Salary value to predict |

## Setup

Install dependencies:

```bash
pip install -r requirements.txt
```

Start the application:

```bash
python main.py
```

## Using the automated pipeline

- Choose **Add employee record** or **Import employee CSV dataset** to add data.
- Add all records for the current batch.
- Choose **Run automated training pipeline** when the batch is ready.
- The pipeline uses all valid accumulated records and saves a new model version.
- Choose **Predict salary** to predict using the latest model.

Training is batch-triggered, not run after every individual record.

## Model versioning and reports

Each training run creates a timestamped model file in `models/`. Older model files are preserved. The `models/latest_model.txt` file identifies the model used for predictions.

Training metrics are appended to `reports/training_history.csv`. Generated model binaries and report CSV files are excluded from Git and are created locally when the pipeline runs.

## Evaluation metrics

- **R2 Score:** indicates how well the model explains salary variation.
- **MAE:** average absolute prediction error.
- **RMSE:** gives greater weight to larger prediction errors.

## Important note

This is an educational project. The included dataset is a small sample and is not suitable for real-world compensation decisions. Model quality depends on having enough representative, accurate data.
