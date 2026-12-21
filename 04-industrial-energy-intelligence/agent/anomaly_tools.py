
import json

import numpy as np
import pandas as pd

from sklearn.ensemble import IsolationForest
from sqlalchemy import text
from langchain_core.tools import tool

from db_connection import engine


def load_energy_data():
    """Retrieve historical industrial energy data."""

    query = """
        SELECT
            timestamp,
            hour,
            week_status,
            load_type,
            energy_kwh,
            average_demand_kw,
            co2_tonnes
        FROM public.manufacturing_energy
        ORDER BY timestamp;
    """

    with engine.connect() as connection:
        df = pd.read_sql(text(query), connection)

    df["timestamp"] = pd.to_datetime(df["timestamp"])

    return df


def build_anomaly_model(df):
    """Train an unsupervised anomaly detection model."""

    df = df.copy()

    # Establish typical consumption for comparable periods.
    groups = df.groupby(["hour", "week_status"])

    df["expected_energy_kwh"] = groups[
        "energy_kwh"
    ].transform("median")

    # Calculate deviation from typical consumption.
    df["energy_deviation_kwh"] = (
        df["energy_kwh"] - df["expected_energy_kwh"]
    )

    df["absolute_deviation_kwh"] = (
        df["energy_deviation_kwh"].abs()
    )

    # Normalize deviations using historical variability.
    df["typical_deviation_kwh"] = df.groupby(
        ["hour", "week_status"]
    )["absolute_deviation_kwh"].transform("median")

    df["normalized_deviation"] = (
        df["energy_deviation_kwh"] /
        df["typical_deviation_kwh"].clip(lower=1.0)
    )

    features = df[
        [
            "energy_deviation_kwh",
            "normalized_deviation"
        ]
    ]

    model = IsolationForest(
        n_estimators=200,
        contamination=0.01,
        random_state=42,
        n_jobs=-1
    )

    model.fit(features)

    df["prediction"] = model.predict(features)

    df["anomaly_score"] = (
        -model.decision_function(features)
    )

    df["is_anomaly"] = df["prediction"] == -1

    df["anomaly_type"] = np.where(
        df["energy_deviation_kwh"] > 0,
        "Unusually high consumption",
        "Unusually low consumption"
    )

    return df


@tool
def detect_anomalies(limit: int = 10) -> str:
    """Detect unusual industrial energy consumption using
    Isolation Forest machine learning.

    Compares consumption against typical usage for the
    same hour and weekday/weekend category.

    Args:
        limit: Number of highest-scoring anomalies to
            return, between 1 and 50.
    """

    limit = max(1, min(limit, 50))

    df = load_energy_data()

    results = build_anomaly_model(df)

    anomalies = results[
        results["is_anomaly"]
    ].copy()

    anomalies = anomalies.sort_values(
        "anomaly_score",
        ascending=False
    )

    columns = [
        "timestamp",
        "hour",
        "week_status",
        "load_type",
        "energy_kwh",
        "expected_energy_kwh",
        "energy_deviation_kwh",
        "average_demand_kw",
        "anomaly_score",
        "anomaly_type"
    ]

    top_anomalies = anomalies.head(limit)[columns].copy()

    top_anomalies["timestamp"] = (
        top_anomalies["timestamp"].astype(str)
    )

    top_anomalies = top_anomalies.round(4)

    report = {
        "algorithm": "Isolation Forest",
        "analysis_type": "Historical anomaly detection",
        "total_records": len(results),
        "total_anomalies": len(anomalies),
        "anomaly_percentage": round(
            len(anomalies) / len(results) * 100, 2
        ),
        "high_consumption_anomalies": int(
            (anomalies["energy_deviation_kwh"] > 0).sum()
        ),
        "low_consumption_anomalies": int(
            (anomalies["energy_deviation_kwh"] < 0).sum()
        ),
        "top_anomalies": top_anomalies.to_dict(
            orient="records"
        ),
        "limitations": (
            "Anomalies indicate unusual historical patterns, "
            "not confirmed equipment faults or energy waste. "
            "The model uses a configured contamination rate "
            "of 1 percent."
        )
    }

    return json.dumps(report, indent=4, default=str)


if __name__ == "__main__":

    print("===== ML ANOMALY DETECTION =====")

    print("\nLoading manufacturing data...")
    print("Training Isolation Forest model...\n")

    result = detect_anomalies.invoke({"limit": 10})

    print(result)

    print("\n===== ANOMALY DETECTION COMPLETE =====")
