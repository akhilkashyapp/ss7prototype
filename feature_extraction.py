import pandas as pd


def extract_features(df: pd.DataFrame) -> pd.DataFrame:
    """
    Features:
        inter_arrival: time difference between messages
        ATI_count_5: rolling count of ATI_REQUEST messages over last 5 messages
        msg_rate_5: rolling count of all messages over last 5 messages
    Returns:
        DataFrame with additional feature columns.
    """
    df = df.sort_values("timestamp").reset_index(drop=True)

    df["inter_arrival"] = df["timestamp"].diff().fillna(0)

    df["ATI_count_5"] = (
        df["type"].eq("ATI_REQUEST").rolling(window=5, min_periods=1).sum().fillna(0)
    )

    df["msg_rate_5"] = df["timestamp"].rolling(window=5, min_periods=1).count()

    return df