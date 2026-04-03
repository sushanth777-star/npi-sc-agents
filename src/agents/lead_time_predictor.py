"""
Lead Time Predictor Agent

Trains a regression model to predict component lead times from BOM attributes.
Uses synthetic BOM data from src/data/synthetic_bom.py.
"""

import sys
import os
sys.path.insert(0, os.path.join(os.path.dirname(__file__), "..", ".."))

import numpy as np
import pandas as pd
from sklearn.ensemble import RandomForestRegressor
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import OneHotEncoder
from sklearn.pipeline import Pipeline
from sklearn.compose import ColumnTransformer
from sklearn.metrics import r2_score, mean_absolute_error

from src.data.synthetic_bom import generate_bom_data


CATEGORIES = ["mechanical", "electrical", "optical", "semiconductor", "passive", "connector", "packaging"]

# Numeric features used for training (after supplier_confidence derivation)
NUMERIC_FEATURES = ["supplier_confidence", "design_maturity", "annual_volume", "unit_cost_eur"]
CATEGORICAL_FEATURES = ["category"]

_model: Pipeline | None = None


def _build_features(df: pd.DataFrame) -> pd.DataFrame:
    """Derive supplier_confidence from supplier_count and select model features."""
    features = df.copy()
    # Normalize supplier_count (1–4) → supplier_confidence (0.25–1.0)
    features["supplier_confidence"] = features["supplier_count"] / 4.0
    return features[CATEGORICAL_FEATURES + NUMERIC_FEATURES]


def train(df: pd.DataFrame) -> Pipeline:
    """
    Train a RandomForest regression model on BOM data.

    Parameters
    ----------
    df : pd.DataFrame
        BOM data from generate_bom_data()

    Returns
    -------
    Pipeline
        Fitted sklearn pipeline (preprocessor + model)
    """
    X = _build_features(df)
    y = df["historical_lead_time_weeks"]

    preprocessor = ColumnTransformer([
        ("cat", OneHotEncoder(categories=[CATEGORIES], handle_unknown="ignore", sparse_output=False), CATEGORICAL_FEATURES),
        ("num", "passthrough", NUMERIC_FEATURES),
    ])

    pipeline = Pipeline([
        ("preprocessor", preprocessor),
        ("model", RandomForestRegressor(n_estimators=100, random_state=42)),
    ])

    pipeline.fit(X, y)
    return pipeline


def predict(
    pipeline: Pipeline,
    category: str,
    supplier_confidence: float,
    design_maturity: float,
    annual_volume: int,
    unit_cost_eur: float,
) -> float:
    """
    Predict lead time for a component.

    Parameters
    ----------
    pipeline : Pipeline
        Fitted model pipeline from train()
    category : str
        Component category (mechanical/electrical/optical/semiconductor/passive/connector/packaging)
    supplier_confidence : float
        Supplier reliability score 0–1 (1 = fully qualified multi-source)
    design_maturity : float
        Design maturity score 0–1 (1 = fully frozen design)
    annual_volume : int
        Expected annual demand units
    unit_cost_eur : float
        Unit cost in EUR

    Returns
    -------
    float
        Predicted lead time in weeks
    """
    row = pd.DataFrame([{
        "category": category,
        "supplier_confidence": supplier_confidence,
        "design_maturity": design_maturity,
        "annual_volume": annual_volume,
        "unit_cost_eur": unit_cost_eur,
    }])
    return float(pipeline.predict(row)[0])


if __name__ == "__main__":
    # Generate data
    df = generate_bom_data(n_components=500, seed=42)
    print(f"Dataset: {len(df)} components across {df['category'].nunique()} categories\n")

    # Train / test split
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)

    # Train model
    pipeline = train(train_df)
    _model = pipeline

    # Evaluate on held-out test set
    X_test = _build_features(test_df)
    y_test = test_df["historical_lead_time_weeks"]
    y_pred = pipeline.predict(X_test)

    r2  = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)

    print("=== Model Accuracy (test set) ===")
    print(f"  R²  : {r2:.3f}")
    print(f"  MAE : {mae:.2f} weeks\n")

    # Sample predictions
    print("=== Sample Predictions ===")
    samples = [
        ("semiconductor", 0.25, 0.3, 500,   850.0,  "Long-lead, single-source chip"),
        ("passive",       1.00, 1.0, 50000, 0.05,   "Standard resistor, high volume"),
        ("optical",       0.50, 0.6, 200,   320.0,  "Custom lens, moderate maturity"),
        ("mechanical",    0.75, 0.9, 1000,  45.0,   "Machined bracket, mature design"),
        ("connector",     0.50, 0.5, 2000,  12.0,   "Mid-range connector"),
    ]

    print(f"{'Category':<14} {'Conf':>5} {'Maturity':>8} {'Vol':>7} {'Cost (€)':>10}  {'Pred (wk)':>10}  Description")
    print("-" * 85)
    for cat, conf, mat, vol, cost, desc in samples:
        wk = predict(pipeline, cat, conf, mat, vol, cost)
        print(f"{cat:<14} {conf:>5.2f} {mat:>8.2f} {vol:>7} {cost:>10.2f}  {wk:>10.1f}  {desc}")
