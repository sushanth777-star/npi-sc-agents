#!/usr/bin/env python3
"""
NPI Lead-Time Predictor CLI

Command-line interface for the lead-time predictor agent.
"""

import argparse
import sys
import os

# Add src to path for imports
sys.path.insert(0, os.path.dirname(__file__))

from sklearn.model_selection import train_test_split
from sklearn.metrics import r2_score, mean_absolute_error

from src.agents.lead_time_predictor import train, predict, _build_features
from src.data.synthetic_bom import generate_bom_data


def print_banner():
    """Print the application banner."""
    print("=" * 50)
    print("         NPI Lead-Time Predictor v1.0")
    print("=" * 50)
    print()


def predict_command(args):
    """Handle the predict subcommand."""
    # Generate training data
    df = generate_bom_data(n_components=500, seed=42)

    # Train the model
    pipeline = train(df)

    # Make prediction
    lead_time = predict(
        pipeline,
        category=args.category,
        supplier_confidence=args.confidence,
        design_maturity=args.maturity,
        annual_volume=args.volume,
        unit_cost_eur=args.cost,
    )

    print(f"Predicted lead time: {lead_time:.1f} weeks")


def demo_command(args):
    """Handle the demo subcommand."""
    # Generate data
    df = generate_bom_data(n_components=500, seed=42)
    print(f"Dataset: {len(df)} components across {df['category'].nunique()} categories\n")

    # Train / test split
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)

    # Train model
    pipeline = train(train_df)

    # Evaluate on held-out test set
    X_test = _build_features(test_df)
    y_test = test_df["historical_lead_time_weeks"]
    y_pred = pipeline.predict(X_test)

    r2 = r2_score(y_test, y_pred)
    mae = mean_absolute_error(y_test, y_pred)

    print("=== Model Accuracy (test set) ===")
    print(f"  R²  : {r2:.3f}")
    print(f"  MAE : {mae:.2f} weeks\n")

    # Sample predictions
    print("=== Sample Predictions ===")
    samples = [
        ("semiconductor", 0.25, 0.3, 500, 850.0, "Long-lead, single-source chip"),
        ("passive", 1.00, 1.0, 50000, 0.05, "Standard resistor, high volume"),
        ("optical", 0.50, 0.6, 200, 320.0, "Custom lens, moderate maturity"),
        ("mechanical", 0.75, 0.9, 1000, 45.0, "Machined bracket, mature design"),
        ("connector", 0.50, 0.5, 2000, 12.0, "Mid-range connector"),
    ]

    print(f"{'Category':<14} {'Conf':>5} {'Maturity':>8} {'Vol':>7} {'Cost (€)':>10}  {'Pred (wk)':>10}  Description")
    print("-" * 85)
    for cat, conf, mat, vol, cost, desc in samples:
        wk = predict(pipeline, cat, conf, mat, vol, cost)
        print(f"{cat:<14} {conf:>5.2f} {mat:>8.2f} {vol:>7} {cost:>10.2f}  {wk:>10.1f}  {desc}")


def main():
    """Main CLI entry point."""
    print_banner()

    parser = argparse.ArgumentParser(
        description="NPI Lead-Time Predictor CLI",
        formatter_class=argparse.RawDescriptionHelpFormatter,
    )

    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Predict subcommand
    predict_parser = subparsers.add_parser("predict", help="Predict lead time for given parameters")
    predict_parser.add_argument(
        "--category",
        required=True,
        choices=["mechanical", "electrical", "optical", "semiconductor", "passive", "connector", "packaging"],
        help="Component category",
    )
    predict_parser.add_argument(
        "--confidence",
        type=float,
        required=True,
        help="Supplier confidence (0-1)",
    )
    predict_parser.add_argument(
        "--maturity",
        type=float,
        required=True,
        help="Design maturity (0-1)",
    )
    predict_parser.add_argument(
        "--volume",
        type=int,
        required=True,
        help="Annual volume",
    )
    predict_parser.add_argument(
        "--cost",
        type=float,
        required=True,
        help="Unit cost in EUR",
    )

    # Demo subcommand
    demo_parser = subparsers.add_parser("demo", help="Run demo with sample data and metrics")

    args = parser.parse_args()

    if args.command == "predict":
        predict_command(args)
    elif args.command == "demo":
        demo_command(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()