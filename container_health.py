
import pandas as pd
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "container_sensor_data.csv"

def analyze_container_health():

    if not DATA_FILE.exists():
        raise FileNotFoundError("Container sensor data not found.")

    df = pd.read_csv(DATA_FILE)

    # Calculate container health indicators
    df["temperature_alert"] = df["temperature_c"] > 8
    df["humidity_alert"] = (
        (df["humidity_pct"] < 80) |
        (df["humidity_pct"] > 95)
    )
    df["vibration_alert"] = df["vibration_g"] > 0.12

    # Overall risk classification
    df["risk_score"] = (
        df["temperature_alert"].astype(int) * 50 +
        df["humidity_alert"].astype(int) * 30 +
        df["vibration_alert"].astype(int) * 20
    )

    df["risk_level"] = df["risk_score"].apply(
        lambda score:
            "High" if score >= 50
            else "Moderate" if score >= 20
            else "Low"
    )

    output_file = ROOT / "container_health_report.csv"
    df.to_csv(output_file, index=False)

    print("Container Health Analysis Complete")
    print("-" * 40)
    print("Total readings:", len(df))
    print("High-risk readings:", (df["risk_level"] == "High").sum())
    print("Moderate-risk readings:", (df["risk_level"] == "Moderate").sum())
    print("Low-risk readings:", (df["risk_level"] == "Low").sum())
    print("Report saved:", output_file)


if __name__ == "__main__":
    analyze_container_health()
    