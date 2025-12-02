from traffic_generator import generate_synthetic_ss7_data
from feature_extraction import extract_features
from detectors import detect_statistical_anomalies, detect_ml_anomalies


def main():
    print("\nGenerating synthetic SS7-like traffic...")
    df = generate_synthetic_ss7_data(num_messages=1000, anomaly_ratio=0.05)

    print("Extracting features...")
    df = extract_features(df)

    print("\nRunning statistical anomaly detection...")
    stat_anomalies = detect_statistical_anomalies(df)
    print(f"Statistical anomalies found: {len(stat_anomalies)}")

    print("\nRunning Isolation Forest anomaly detection...")
    ml_anomalies = detect_ml_anomalies(df)
    print(f"ML-based anomalies found: {len(ml_anomalies)}")

    print("\nSample statistical anomalies:")
    if not stat_anomalies.empty:
        print(stat_anomalies[["timestamp", "type", "ATI_count_5"]].head())
    else:
        print("None detected with current threshold.")

    print("\nSample ML-based anomalies:")
    if not ml_anomalies.empty:
        print(ml_anomalies[["timestamp", "type", "inter_arrival"]].head())
    else:
        print("None detected with current model settings.")

    print("\nDone.")


if __name__ == "__main__":
    main()