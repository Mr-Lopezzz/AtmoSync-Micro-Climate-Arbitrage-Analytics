
import csv
from pathlib import Path
from math import radians, sin, cos, sqrt, atan2

ROOT = Path(__file__).resolve().parent

SENSOR_FILE = ROOT / "container_sensor_data.csv"
SUMMARY_FILE = ROOT / "container_summary.csv"
MARKET_FILE = ROOT / "commodity_market_prices.csv"

def calculate_distance(lat1, lon1, lat2, lon2):

    earth_radius_km = 6371

    lat1 = radians(float(lat1))
    lon1 = radians(float(lon1))
    lat2 = radians(float(lat2))
    lon2 = radians(float(lon2))

    dlat = lat2 - lat1
    dlon = lon2 - lon1

    a = (
        sin(dlat / 2) ** 2
        + cos(lat1) * cos(lat2) * sin(dlon / 2) ** 2
    )

    c = 2 * atan2(sqrt(a), sqrt(1 - a))

    return round(earth_radius_km * c, 2)

def load_project_data():

    required_files = [
        SENSOR_FILE,
        SUMMARY_FILE,
        MARKET_FILE
    ]

    for file_path in required_files:
        if not file_path.exists():
            raise FileNotFoundError(
                f"Required file not found: {file_path.name}"
            )

    with open(SENSOR_FILE, "r", newline="") as file:
        sensor_data = list(csv.DictReader(file))

    with open(SUMMARY_FILE, "r", newline="") as file:
        summary_data = list(csv.DictReader(file))

    with open(MARKET_FILE, "r", newline="") as file:
        market_data = list(csv.DictReader(file))

    if not sensor_data:
        raise ValueError("No container sensor readings found.")

    if not summary_data:
        raise ValueError("Container summary is empty.")

    if not market_data:
        raise ValueError("Market pricing data is empty.")

    print("AtmoSync Arbitrage Data Loaded")
    print("-" * 40)
    print("Sensor readings:", len(sensor_data))
    print("Container summaries:", len(summary_data))
    print("Available markets:", len(market_data))

    return sensor_data, summary_data, market_data

def analyze_market_distances(sensor_data, market_data):

    latest_reading = sensor_data[-1]

    container_lat = latest_reading["latitude"]
    container_lon = latest_reading["longitude"]

    market_distances = []

    for market in market_data:

        distance = calculate_distance(
            container_lat,
            container_lon,
            market["latitude"],
            market["longitude"]
        )

        market_distances.append({
            "market_name": market["market_name"],
            "distance_km": distance
        })

    market_distances.sort(
        key=lambda x: x["distance_km"]
    )

    print("\nContainer-to-Market Distance Analysis")
    print("-" * 45)

    for market in market_distances:
        print(
            market["market_name"],
            "-",
            market["distance_km"],
            "km"
        )

    return market_distances

def analyze_market_returns(summary_data, market_data):

    estimated_quality = float(
        summary_data[0]["average_estimated_quality"]
    )

    market_returns = []

    for market in market_data:

        market_price = float(market["price_per_kg"])
        transport_cost = float(
            market["transport_cost_per_kg"]
        )

        adjusted_price = (
            market_price * estimated_quality / 100
        )

        net_return = adjusted_price - transport_cost

        market_returns.append({
            "market_name": market["market_name"],
            "market_price": market_price,
            "adjusted_price": round(adjusted_price, 2),
            "transport_cost": transport_cost,
            "net_return_per_kg": round(net_return, 2)
        })

    market_returns.sort(
        key=lambda x: x["net_return_per_kg"],
        reverse=True
    )

    print("\nMarket Return Analysis")
    print("-" * 45)

    for market in market_returns:
        print(
            market["market_name"],
            "- Net return: INR",
            market["net_return_per_kg"],
            "/kg"
        )

    return market_returns
def export_arbitrage_report(
    market_distances,
    market_returns,
    summary_data
):

    distance_lookup = {
        item["market_name"]: item["distance_km"]
        for item in market_distances
    }

    estimated_quality = float(
        summary_data[0]["average_estimated_quality"]
    )

    report = []

    for market in market_returns:

        report.append({
            "market_name": market["market_name"],
            "distance_km": distance_lookup[
                market["market_name"]
            ],
            "market_price_per_kg": market["market_price"],
            "estimated_quality_pct": round(
                estimated_quality, 2
            ),
            "quality_adjusted_price": market["adjusted_price"],
            "transport_cost_per_kg": market["transport_cost"],
            "net_return_per_kg": market["net_return_per_kg"]
        })

    with open(
        ROOT / "spoilage_arbitrage_report.csv",
        "w",
        newline="",
        encoding="utf-8"
    ) as file:

        fieldnames = report[0].keys()

        writer = csv.DictWriter(
            file,
            fieldnames=fieldnames
        )

        writer.writeheader()
        writer.writerows(report)

    print("\nArbitrage Report Exported")
    print("File: spoilage_arbitrage_report.csv")
    print("Markets exported:", len(report))

if __name__ == "__main__":

    sensor_data, summary_data, market_data = load_project_data()

    market_distances = analyze_market_distances(
        sensor_data,
        market_data
    )

    market_returns = analyze_market_returns(
        summary_data,
        market_data
    )
    export_arbitrage_report(
        market_distances,
        market_returns,
        summary_data
    )