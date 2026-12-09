
import csv
from datetime import datetime
from pathlib import Path

ROOT = Path(__file__).resolve().parent
DATA_FILE = ROOT / "container_sensor_data.csv"
OUTPUT_FILE = ROOT / "container_health_report.csv"


def analyze_container_health():

    if not DATA_FILE.exists():
        raise FileNotFoundError("Container sensor data not found.")

    analyzed_records = []
    cumulative_exposure_minutes = 0
    previous_timestamp = None
    previous_temperature = None

    with open(DATA_FILE, "r", newline="") as file:
        reader = csv.DictReader(file)

        for row in reader:
            temperature = float(row["temperature_c"])
            humidity = float(row["humidity_pct"])
            vibration = float(row["vibration_g"])
            timestamp = datetime.fromisoformat(row["timestamp"])

            

            if previous_timestamp is not None and previous_temperature is not None:
                interval_minutes = (
                    timestamp - previous_timestamp
                ).total_seconds() / 60

                # Count exposure only when the previous reading was above 8°C.
                # Ignore gaps longer than 5 minutes.
                if 0 < interval_minutes <= 5 and previous_temperature > 8:
                    cumulative_exposure_minutes += interval_minutes

            previous_timestamp = timestamp
            previous_temperature = temperature

            row["cumulative_temperature_exposure_minutes"] = round(
                cumulative_exposure_minutes, 2
            )

            row["estimated_quality_score"] = round(
                max(0, 100 - cumulative_exposure_minutes * 2), 2
            )
            temperature_alert = temperature > 8
            humidity_alert = humidity < 80 or humidity > 95
            vibration_alert = vibration > 0.12

            risk_score = (
                int(temperature_alert) * 50
                + int(humidity_alert) * 30
                + int(vibration_alert) * 20
            )

            if risk_score >= 50:
                risk_level = "High"
            elif risk_score >= 20:
                risk_level = "Moderate"
            else:
                risk_level = "Low"

            row["temperature_alert"] = temperature_alert
            row["humidity_alert"] = humidity_alert
            row["vibration_alert"] = vibration_alert
            row["risk_score"] = risk_score
            row["risk_level"] = risk_level

            analyzed_records.append(row)

    if not analyzed_records:
        print("No sensor readings found.")
        return

    fieldnames = list(analyzed_records[0].keys())

    with open(OUTPUT_FILE, "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=fieldnames)
        writer.writeheader()
        writer.writerows(analyzed_records)

    print("Container Health Analysis Complete")
    print("-" * 40)
    print("Total readings:", len(analyzed_records))
    print("High-risk readings:",
          sum(r["risk_level"] == "High" for r in analyzed_records))
    print("Moderate-risk readings:",
          sum(r["risk_level"] == "Moderate" for r in analyzed_records))
    print("Low-risk readings:",
          sum(r["risk_level"] == "Low" for r in analyzed_records))
    print("Report saved:", OUTPUT_FILE)
    
    # Container-level summary
    average_quality = sum(
        float(r["estimated_quality_score"])
        for r in analyzed_records
    ) / len(analyzed_records)

    maximum_exposure = max(
        float(r["cumulative_temperature_exposure_minutes"])
        for r in analyzed_records
    )

    latest_risk = analyzed_records[-1]["risk_level"]

    summary = {
        "container_id": analyzed_records[-1]["container_id"],
        "commodity": analyzed_records[-1]["commodity"],
        "total_readings": len(analyzed_records),
        "average_estimated_quality": round(average_quality, 2),
        "maximum_temperature_exposure_minutes": round(maximum_exposure, 2),
        "latest_risk_level": latest_risk
    }

    with open(ROOT / "container_summary.csv", "w", newline="") as file:
        writer = csv.DictWriter(file, fieldnames=summary.keys())
        writer.writeheader()
        writer.writerow(summary)

    print("Container summary saved.")


if __name__ == "__main__":
    analyze_container_health()
