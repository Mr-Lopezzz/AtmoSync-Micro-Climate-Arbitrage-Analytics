# 🌍 AtmoSync — Micro-Climate & Supply Chain Intelligence

### Environmental Analytics | IoT Monitoring | Spoilage Risk | Market Arbitrage

**A Python-based analytics portfolio project combining environmental intelligence, simulated IoT monitoring, container risk analysis and spoilage-aware market profitability modelling.**

---

## 1. Project Overview

AtmoSync is an independent data analytics and supply-chain intelligence project that combines micro-climate monitoring, simulated IoT sensor data, container health analysis and spoilage-aware market profitability modelling.

The project demonstrates how environmental telemetry and analytical models can support the monitoring of perishable commodities and the comparison of potential destination markets.

It brings together two analytical workflows:

- **Micro-Climate Analytics:** Environmental data cleaning, climate trends, location-level KPIs and experimental weather risk analysis.
- **Supply Chain Intelligence:** Simulated container monitoring, risk classification, estimated quality scoring and market profitability comparison.

The objective is to demonstrate how Python, data analytics and interactive dashboards can support data-driven business decisions.

## 2. Key Features

### A. Micro-Climate Analytics

- Interactive climate monitoring dashboard.
- Temperature and humidity analysis.
- Daily climate trend monitoring.
- Location-level performance comparison.
- Comfort index calculations.
- Experimental weather risk scoring.
- Statistical anomaly detection.
- Data quality reporting and missing-value analysis.

### B. IoT Container Monitoring

- Simulated IoT container sensor readings.
- Temperature, humidity and vibration monitoring.
- Simulated GPS coordinates.
- Container health and risk classification.
- Temperature exposure tracking.
- Experimental estimated quality scoring.
- Container-level analytical reports.

### C. Spoilage Arbitrage Intelligence

- Geographical distance calculations using the Haversine formula.
- Approximate road distance estimation.
- Estimated transit duration.
- Projected quality after transit.
- Quality-adjusted market pricing.
- Transport-adjusted net return calculations.
- Destination market ranking.
- Automated CSV report generation.

### D. Interactive Dashboards

- Streamlit micro-climate dashboard.
- Streamlit supply-chain intelligence dashboard.
- Sensor trend visualizations.
- Container risk distribution.
- Market profitability comparison.
- Transit and estimated quality comparison.
- Downloadable analytical reports.

## 3. Technology Stack

| Technology | Application |
|---|---|
| Python | Core programming and analytics |
| Pandas | Data cleaning and processing |
| NumPy | Numerical operations |
| Matplotlib | Data visualization |
| Streamlit | Interactive dashboards |
| Plotly | Interactive visualization support |
| CSV | Data storage and exchange |
| Power BI | Business intelligence reporting |
| GitHub | Source code hosting and version control |

## 4. Project Architecture

### Micro-Climate Analytics

```text
Climate Dataset
      |
      v
Data Cleaning and Processing
      |
      v
Exploratory Data Analysis
      |
      v
Climate Trends and Risk Analytics
      |
      v
Location Performance Analysis
      |
      v
Streamlit Climate Dashboard
```

### Supply Chain Intelligence

```text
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
      +------ Market Pricing Data
      |
      +------ GPS Distance Analysis
      |
      +------ Transit Estimation
      |
      +------ Projected Quality
      |
      v
Market Profitability Ranking
      |
      v
Supply Chain Streamlit Dashboard
```

## 5. Project Structure

```text
AtmoSync/
│
├── analysis.py
├── dashboard.py
│
├── iot_simulator.py
├── container_health.py
├── spoilage_arbitrage.py
├── supply_chain_dashboard.py
│
├── atmosync_raw.csv
├── atmosync_clean.csv
│
├── container_sensor_data.csv
├── container_health_report.csv
├── container_summary.csv
├── commodity_market_prices.csv
├── spoilage_arbitrage_report.csv
│
├── requirements.txt
├── README.md
├── data_dictionary.md
├── project_summary.md
│
├── outputs/
│   ├── comfort_by_hour.png
│   ├── correlation_heatmap.png
│   ├── daily_trend.png
│   ├── location_comparison.png
│   ├── hourly_profile.csv
│   ├── location_kpis.csv
│   ├── data_quality_report.csv
│   └── missing_values_report.csv
│
└── screenshots/
```

## 6. Main Project Files

| File | Purpose |
|---|---|
| `analysis.py` | Micro-climate data cleaning and analysis |
| `dashboard.py` | Original climate analytics dashboard |
| `iot_simulator.py` | Simulates container sensor readings |
| `container_health.py` | Container health and risk analysis |
| `spoilage_arbitrage.py` | Transit and market profitability modelling |
| `supply_chain_dashboard.py` | Supply-chain intelligence dashboard |
| `container_sensor_data.csv` | Simulated container sensor readings |
| `container_health_report.csv` | Container health analysis results |
| `container_summary.csv` | Container-level summary |
| `commodity_market_prices.csv` | Demonstration market prices and transport costs |
| `spoilage_arbitrage_report.csv` | Market profitability comparison |

## 7. Analytical Methodology

### Climate Data Analysis

Climate observations are processed to examine temperature, humidity, environmental trends and location-level variations.

### Data Quality and Anomaly Detection

The climate analysis workflow includes data cleaning, duplicate handling, missing-value treatment and statistical anomaly detection.

### Container Risk Analysis

Container readings are evaluated using experimental alert thresholds:

| Parameter | Demonstration threshold |
|---|---|
| Temperature | Above 8°C |
| Humidity | Below 80% or above 95% |
| Vibration | Above 0.12g |

The weighted risk score uses the following structure:

- Temperature alert: 50 points.
- Humidity alert: 30 points.
- Vibration alert: 20 points.

Risk classification:

- High: 50 points or above.
- Moderate: 20–49 points.
- Low: Below 20 points.

### Spoilage-Aware Market Analysis

The arbitrage engine estimates:

1. Straight-line geographical distance.
2. Approximate road distance.
3. Estimated transit duration.
4. Projected commodity quality.
5. Quality-adjusted selling price.
6. Net return after supplied transport costs.

The results are ranked to identify the highest-return destination under the model assumptions.

## 8. Demonstration Results

The current container simulation includes:

| Metric | Demonstration result |
|---|---:|
| Sensor readings | 167 |
| Container summaries | 1 |
| Destination markets | 5 |
| High-risk readings | 21 |
| Moderate-risk readings | 19 |
| Low-risk readings | 127 |

### Market Profitability Comparison

| Rank | Destination | Estimated transit | Projected quality | Net return/kg |
|---:|---|---:|---:|---:|
| 1 | Mumbai | 26.42 hours | 92.60% | ₹204.25 |
| 2 | Pune | 22.98 hours | 93.46% | ₹199.97 |
| 3 | Hyderabad | 15.62 hours | 95.30% | ₹199.67 |
| 4 | Chennai | 9.07 hours | 96.94% | ₹191.58 |
| 5 | Bengaluru | 0 hours | 99.21% | ₹173.58 |

**Simulation outcome:** Mumbai ranked first, with an estimated net return of ₹204.25 per kg.

This ranking reflects the illustrative market prices, transport costs and quality-decay assumptions used in the demonstration. It is not a confirmed commercial recommendation.

## 9. Installation and Execution

### Step 1: Clone the repository

```bash
git clone https://github.com/Mr-Lopezzz/AtmoSync-Micro-Climate-Arbitrage-Analytics.git
cd AtmoSync-Micro-Climate-Arbitrage-Analytics
```

### Step 2: Create a virtual environment

Windows PowerShell:

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
```

### Step 3: Install dependencies

```bash
python -m pip install -r requirements.txt
```

### Step 4: Run micro-climate analysis

```bash
python analysis.py
```

### Step 5: Launch the climate dashboard

```bash
python -m streamlit run dashboard.py
```

### Step 6: Run the IoT simulator

```bash
python iot_simulator.py
```

The simulator continuously generates sensor readings and appends them to `container_sensor_data.csv`.

Press `Ctrl+C` in the terminal to stop the simulator.

### Step 7: Generate container health reports

```bash
python container_health.py
```

This generates the container health report and container summary.

### Step 8: Run the spoilage arbitrage engine

```bash
python spoilage_arbitrage.py
```

This generates the market profitability report.

### Step 9: Launch the supply-chain dashboard

```bash
python -m streamlit run supply_chain_dashboard.py
```

## 10. Modelling Assumptions and Limitations

AtmoSync is an educational portfolio demonstration, not a production logistics platform.

The supply-chain model uses the following assumptions:

| Parameter | Assumption |
|---|---:|
| Average road speed | 40 km/h |
| Road distance multiplier | 1.25 |
| Quality decay | 0.25 quality points per transit hour |
| Commodity | Avocados |
| Market prices | Illustrative INR/kg values |

Important limitations:

- IoT sensor readings are simulated, not collected from physical devices.
- GPS coordinates are demonstration coordinates, not continuous live tracking.
- Market prices and transport costs are illustrative, not live market quotations.
- Road distance is estimated using a multiplier on straight-line distance; actual road routes are not calculated.
- Transit time is estimated using an assumed average speed.
- Quality deterioration is based on an experimental model, not scientifically validated commodity-specific shelf-life data.
- Estimated quality scores are analytical indicators, not laboratory measurements or actual assessments of avocado quality.
- Risk thresholds are demonstration parameters, not certified food-safety standards.

Consequently, market rankings and estimated returns should not be used as operational shipment or commercial investment decisions.

## 11. Future Enhancements

Potential future development areas include:

- Apache Kafka for streaming data pipelines.
- Snowflake data warehouse integration.
- dbt transformation workflows.
- Apache Superset dashboards.
- Slack and email notifications.
- Live commodity pricing integration.
- Actual road-distance and route estimation.
- Physical IoT sensor integration.
- Improved commodity-specific shelf-life modelling.

These are proposed enhancements and are not currently represented as completed project features.

## 12. Skills Demonstrated

- Python programming.
- Data cleaning and transformation.
- Exploratory data analysis.
- Statistical analysis.
- Data quality assessment.
- IoT data simulation.
- Risk analytics.
- Geospatial calculations.
- Supply-chain analytics.
- Business profitability modelling.
- Interactive dashboard development.
- Data-driven decision support.
- Analytical reporting and visualization.

## 13. Project Purpose

AtmoSync is an independent learning and portfolio project demonstrating how data analytics, environmental monitoring and supply-chain intelligence can be combined to explore practical business scenarios.

It reflects hands-on development across data processing, analytical modelling, simulation, reporting and dashboard creation.

---

**Project:** AtmoSync — Micro-Climate & Supply Chain Intelligence  
**Author:** Nithish Lopes  
**Project Type:** Data Analytics | Supply Chain Analytics | Learning Portfolio

**Disclaimer:** This project is intended for educational and demonstration purposes. Its simulated data, experimental risk calculations and estimated quality models are not validated for operational decisions.
