
import json
import random
import time
from datetime import datetime, timezone

CONTAINER_ID = "Container_A"
COMMODITY = "Avocados"

# Simulated container location
LATITUDE = 12.9716
LONGITUDE = 77.5946

def generate_sensor_reading():
    """Generate one simulated IoT sensor event."""

    reading = {
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "container_id": CONTAINER_ID,
        "commodity": COMMODITY,
        "temperature_c": round(random.uniform(3, 8), 2),
        "humidity_pct": round(random.uniform(80, 95), 2),
        "vibration_g": round(random.uniform(0.01, 0.15), 3),
        "latitude": LATITUDE,
        "longitude": LONGITUDE
    }

    # Occasionally simulate abnormal container conditions
    if random.random() < 0.15:
        reading["temperature_c"] = round(
            random.uniform(9, 15), 2
        )
        reading["humidity_pct"] = round(
            random.uniform(60, 75), 2
        )

    return reading



def main():
    print("AtmoSync IoT Simulator Started")
    print("Monitoring:", CONTAINER_ID)
    print("Commodity:", COMMODITY)
    print("-" * 50)

    try:
        while True:
            sensor_data = generate_sensor_reading()

            print(json.dumps(sensor_data), flush=True)

            with open("container_sensor_data.csv", "a", newline="") as file:
                import csv

                writer = csv.DictWriter(
                    file,
                    fieldnames=sensor_data.keys()
                )

                if file.tell() == 0:
                    writer.writeheader()

                writer.writerow(sensor_data)

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nIoT Simulator Stopped.")


def main():
    print("AtmoSync IoT Simulator Started")
    print("Monitoring:", CONTAINER_ID)
    print("Commodity:", COMMODITY)
    print("-" * 50)

    try:
        while True:
            sensor_data = generate_sensor_reading()

            print(json.dumps(sensor_data), flush=True)

            with open("container_sensor_data.csv", "a", newline="") as file:
                import csv

                writer = csv.DictWriter(
                    file,
                    fieldnames=sensor_data.keys()
                )

                if file.tell() == 0:
                    writer.writeheader()

                writer.writerow(sensor_data)

            time.sleep(2)

    except KeyboardInterrupt:
        print("\nIoT Simulator Stopped.")

if __name__ == "__main__":
    main()
