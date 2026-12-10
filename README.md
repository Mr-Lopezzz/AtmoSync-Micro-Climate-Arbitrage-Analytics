# 🌍 AtmoSync — Micro-Climate & Supply Chain Intelligence

### Environmental Analytics | IoT Monitoring | Spoilage Risk | Market Arbitrage

## 1. Project Overview

AtmoSync is a Python-based analytics and supply-chain intelligence project that combines micro-climate monitoring, simulated IoT sensor data, container health analysis, and spoilage-aware market profitability modelling.

The project demonstrates how environmental telemetry and data analytics can support monitoring of perishable commodities and comparison of potential destination markets.

It integrates interactive dashboards, climate trend analysis, environmental risk scoring, container monitoring, and market intelligence into one learning-oriented portfolio project.

## 2. Key Features

### Micro-Climate Analytics
- Interactive climate dashboard.
- Temperature and humidity analysis.
- Daily climate trend monitoring.
- Location-level performance comparison.
- Experimental weather risk scoring.
- Statistical anomaly detection.

### IoT Container Monitoring
- Simulated container sensor readings.
- Temperature, humidity and vibration monitoring.
- GPS location tracking.
- Container health and risk classification.
- Estimated quality scoring.

### Spoilage Arbitrage Intelligence
- Geographical distance calculation.
- Estimated road distance and transit time.
- Projected quality after transit.
- Quality-adjusted market pricing.
- Transport-adjusted net returns.
- Destination market ranking.
- CSV report generation.

### Interactive Dashboards
- Streamlit micro-climate dashboard.
- Streamlit supply-chain intelligence dashboard.
- Sensor trend visualizations.
- Container risk distribution.
- Market profitability comparison.
- Downloadable analytical reports.

## 3. Technology Stack

| Technology | Purpose |
|---|---|
| Python | Core programming and analytics |
| Pandas | Data cleaning and processing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboards |
| CSV | Data storage and exchange |
| Power BI | Business intelligence reporting |
| GitHub | Project version control |

## 4. Project Architecture

```text
MICRO-CLIMATE ANALYTICS
        |
        v
Climate Dataset
        |
        v
Data Cleaning and Analysis
        |
        v
Climate Risk Analytics
        |
        v
Original Streamlit Dashboard


SUPPLY CHAIN INTELLIGENCE
        |
        v
IoT Sensor Simulator
        |
        v
Container Sensor Data
        |
        v
Container Health Analysis
        |
        v
Container Health Reports
        |
        v
Spoilage Arbitrage Engine
        |
        +---- Market Pricing Data
        |
        +---- GPS Distance Analysis
        |
        +---- Transit Estimation
        |
        +---- Projected Quality
        |
        v
Market Profitability Ranking
        |
        v
Supply Chain Streamlit Dashboard
```

## 5. Main Project Files

| File | Purpose |
|---|---|
| `analysis.py` | Micro-climate data analysis |
| `dashboard.py` | Original climate dashboard |
| `iot_simulator.py` | Simulated container sensor data |
| `container_health.py` | Container health and risk analysis |
| `spoilage_arbitrage.py` | Transit and market profitability analysis |
| `supply_chain_dashboard.py` | Supply-chain intelligence dashboard |
| `container_sensor_data.csv` | Simulated sensor readings |
| `container_health_report.csv` | Container health analysis |
| `container_summary.csv` | Container-level summary |
| `commodity_market_prices.csv` | Demonstration market prices |
| `spoilage_arbitrage_report.csv` | Combined market analysis report |

## 6. Analytical Methodology

### Climate Analysis
Climate observations are processed to examine temperature, humidity, environmental trends and location-level variations.

### Anomaly Detection
Statistical thresholds are used to identify unusual environmental observations.

### Container Risk Analysis
Temperature, humidity and vibration conditions are evaluated using experimental alert thresholds and weighted risk scores.

### Spoilage-Aware Market Analysis
The arbitrage engine estimates:
- Straight-line geographical distance.
- Approximate road distance.
- Estimated transit duration.
- Projected commodity quality.
- Quality-adjusted selling price.
- Net return after supplied transport costs.

## 7. Demonstration Results

The current container demonstration includes:
- 167 simulated sensor readings.
- 1 container summary.
- 5 destination markets.
- Container health and risk reports.
- Spoilage-aware market profitability comparison.

The latest demonstration ranked Mumbai as the highest-return destination, with an estimated net return of INR 204.25 per kg.

This result is based on illustrative prices, costs and simulation assumptions.

## 8. Installation and Execution

### Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Run the micro-climate analysis

```bash
python analysis.py
```

### Launch the original climate dashboard

```bash
python -m streamlit run dashboard.py
```

### Run the container simulator

```bash
python iot_simulator.py
```

### Generate container health reports

```bash
python container_health.py
```

### Run the spoilage arbitrage engine

```bash
python spoilage_arbitrage.py
```

### Launch the supply-chain dashboard

```bash
python -m streamlit run supply_chain_dashboard.py
```

## 9. Modelling Assumptions and Limitations

This is an educational portfolio demonstration.

- IoT readings are simulated.
- Commodity market prices and transport costs are illustrative.
- Average road speed is assumed to be 40 km/h.
- Estimated road distance uses a 1.25 multiplier on straight-line distance.
- Quality deterioration uses an assumed 0.25 quality points per transit hour.

These assumptions are not scientifically validated spoilage rates, actual logistics quotations or operational shipment recommendations.

## 10. Future Enhancements

- Apache Kafka streaming demonstration.
- Snowflake data warehouse integration.
- dbt data transformation workflows.
- Apache Superset dashboards.
- Slack and email notifications.
- Live commodity pricing integration.
- Improved commodity-specific shelf-life modelling.

## 11. Skills Demonstrated

- Python programming.
- Data cleaning and transformation.
- Exploratory data analysis.
- Statistical analysis.
- IoT data simulation.
- Risk analytics.
- Geospatial calculations.
- Business profitability analysis.
- Dashboard development.
- Data-driven decision support.

## 12. Project Purpose

AtmoSync is an independent learning and portfolio project demonstrating the application of Python analytics, environmental monitoring and supply-chain intelligence to practical business scenarios.

---

**Project:** AtmoSync — Micro-Climate & Supply Chain Intelligence  
**Author:** Nithish Lopes  
**Project Type:** Data Analytics / Supply Chain Analytics / Learning Portfolio

**Disclaimer:** This project is intended for educational and demonstration purposes. Its simulated data and experimental risk and quality models are not validated for operational decisions.
