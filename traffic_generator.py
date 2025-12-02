import random
import time
import pandas as pd


def generate_synthetic_ss7_data(num_messages=1000, anomaly_ratio=0.05):
    """
    Generate synthetic SS7-like signaling traffic.

    Args:
        num_messages: Base number of messages.
        anomaly_ratio: Probability of injecting a spike of ATI_REQUEST messages.

    """
    message_types = ["UPDATE_LOCATION", "ROUTING_INFO", "ATI_REQUEST", "AUTH_REQUEST"]

    timestamps = []
    types = []

    for i in range(num_messages):
        base_ts = time.time() + i * 0.01

        timestamps.append(base_ts)
        msg_type = random.choice(message_types)
        types.append(msg_type)

        # Inject anomalies as bursts of ATI_REQUEST
        if random.random() < anomaly_ratio:
            burst_size = random.randint(3, 8)
            for _ in range(burst_size):
                timestamps.append(base_ts)
                types.append("ATI_REQUEST")

    df = pd.DataFrame({"timestamp": timestamps, "type": types})
    df["timestamp"] = df["timestamp"].astype(float)

    return df