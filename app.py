from pathlib import Path

import joblib
import pandas as pd
from flask import Flask, jsonify, request

app = Flask(__name__)
folder = Path(__file__).parent / "models"
regression = joblib.load(folder / "best_regression_model.pkl")
classifiers = {
    name: joblib.load(folder / f"best_classification_{name}.pkl")
    for name in ["Gear_Type", "Options"]
}


def predict(model, features):
    columns = model.feature_names_in_
    if not isinstance(features, dict) or not set(columns).issubset(features):
        raise ValueError("Missing car features")
    row = pd.DataFrame([features], columns=columns)
    if row.isna().any().any():
        raise ValueError("Missing values")
    return model.predict(row)[0]


@app.errorhandler(ValueError)
@app.errorhandler(TypeError)
def invalid_input(error):
    return jsonify(error="Check the required car features and types"), 400


@app.post("/predict_price")
def predict_price():
    price = predict(regression, request.get_json())
    return jsonify(price_sar=float(price))


@app.post("/predict_class")
def predict_class():
    data = request.get_json()
    target = data.get("target") if isinstance(data, dict) else None
    if target not in ("Gear_Type", "Options"):
        return jsonify(error="Choose Gear_Type or Options"), 400
    label = predict(classifiers[target], data.get("features"))
    return jsonify(target=target, prediction=str(label))


if __name__ == "__main__":
    app.run(host="0.0.0.0", port=5000)
