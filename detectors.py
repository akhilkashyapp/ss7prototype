import pandas as pd
import numpy as np
from sklearn.ensemble import IsolationForest


def detect_statistical_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    """
    Detect anomalies based on a simple statistical threshold.

    Uses mean + 3 * std on ATI_count_5 to flag spikes.

    Args:
        df: DataFrame with ATI_count_5 column.

    Returns:
        Subset of df where statistical anomaly is flagged.
    """
    mean_val = df["ATI_count_5"].mean()
    std_val = df["ATI_count_5"].std()

    # Handle edge case where std is zero
    threshold = mean_val + 3 * std_val if std_val > 0 else mean_val

    df = df.copy()
    df["stat_flag"] = df["ATI_count_5"] > threshold

    return df[df["stat_flag"]]


def detect_ml_anomalies(df: pd.DataFrame) -> pd.DataFrame:
    """
    Detect anomalies using an Isolation Forest model.

    Features used:
        inter_arrival, ATI_count_5, msg_rate_5

    Args:
        df: DataFrame with feature columns.

    Returns:
        Subset of df where ML-based anomaly is flagged.
    """
    df = df.copy()

    feature_cols = ["inter_arrival", "ATI_count_5", "msg_rate_5"]
    features = df[feature_cols].values

    model = IsolationForest(
        contamination=0.03,
        random_state=42,
        n_estimators=100,
    )

    df["ml_flag"] = model.fit_predict(features)

    return df[df["ml_flag"] == -1]