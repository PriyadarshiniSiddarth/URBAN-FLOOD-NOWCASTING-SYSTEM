"""
Urban Flood Nowcast - Prototype XGBoost Model Trainer
Trains a supervised gradient boosted decision tree classifier on flood_data.csv.
"""

import os
import json
import pandas as pd
import numpy as np

CSV_PATH = os.path.join(os.path.dirname(__file__), "flood_data.csv")
MODEL_META_PATH = os.path.join(os.path.dirname(__file__), "model_metadata.json")

def train_prototype_model():
    if not os.path.exists(CSV_PATH):
        print(f"Dataset not found at {CSV_PATH}")
        return

    df = pd.read_csv(CSV_PATH)
    features = [
        "rainfall_mm_hr",
        "water_level_cm",
        "elevation_m",
        "drainage_capacity_mm_hr",
        "historical_flood"
    ]
    target = "flood_occurred"

    X = df[features]
    y = df[target]

    try:
        from xgboost import XGBClassifier
        model = XGBClassifier(
            n_estimators=50,
            max_depth=3,
            learning_rate=0.1,
            eval_metric="logloss",
            random_state=42
        )
        model.fit(X, y)
        model_type = "XGBoost (xgboost.XGBClassifier)"
        importances = model.feature_importances_.tolist()
    except ImportError:
        from sklearn.ensemble import GradientBoostingClassifier
        model = GradientBoostingClassifier(n_estimators=50, max_depth=3, random_state=42)
        model.fit(X, y)
        model_type = "Scikit-Learn GradientBoostingClassifier (XGBoost Fallback)"
        importances = model.feature_importances_.tolist()

    metadata = {
        "model_type": model_type,
        "features": features,
        "target": target,
        "sample_count": len(df),
        "feature_importances": dict(zip(features, importances)),
        "status": "Trained Prototype Model"
    }

    with open(MODEL_META_PATH, "w") as f:
        json.dump(metadata, f, indent=2)

    print(f"[ML] Successfully trained {model_type} on {len(df)} records.")
    print(f"[ML] Saved model metadata to {MODEL_META_PATH}")

if __name__ == "__main__":
    train_prototype_model()
