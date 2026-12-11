from sklearn.metrics import mean_absolute_error, mean_squared_error, r2_score

def evaluate_model(model, features, target):
    predictions = model.predict(features)

    metrics = {
        "r2_score": round(float(r2_score(target, predictions)), 4),
        "mae": round(float(mean_absolute_error(target, predictions)), 2),
        "rmse": round(float(mean_squared_error(target, predictions) ** 0.5), 2)
    }

    return metrics
