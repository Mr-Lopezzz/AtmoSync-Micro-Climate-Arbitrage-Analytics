
import streamlit as st
import pandas as pd
from pathlib import Path


# ==========================================
# ATMOSYNC SUPPLY CHAIN INTELLIGENCE
# ==========================================

ROOT = Path(__file__).resolve().parent

SENSOR_FILE = ROOT / "container_sensor_data.csv"
HEALTH_FILE = ROOT / "container_health_report.csv"
SUMMARY_FILE = ROOT / "container_summary.csv"
ARBITRAGE_FILE = ROOT / "spoilage_arbitrage_report.csv"


# ==========================================
# PAGE CONFIGURATION
# ==========================================

st.set_page_config(
    page_title="AtmoSync Supply Chain Intelligence",
    page_icon="🌍",
    layout="wide"
)


# ==========================================
# CUSTOM STYLING
# ==========================================

st.markdown("""
<style>

.main {
    background-color: #0e1117;
}

[data-testid="stMetric"] {
    background-color: #1c2533;
    padding: 18px;
    border-radius: 12px;
    border: 1px solid #29384a;
}

h1, h2, h3 {
    color: #58a6ff;
}

</style>
""", unsafe_allow_html=True)


# ==========================================
# HEADER
# ==========================================

st.title("🌍 AtmoSync Supply Chain Intelligence")

st.markdown(
    "### IoT Container Monitoring | Spoilage Analytics | Market Arbitrage"
)

st.caption(
    "Learning and demonstration dashboard using simulated sensor "
    "data and illustrative market assumptions."
)

st.divider()


# ==========================================
# DATA LOADING
# ==========================================

@st.cache_data
def load_csv(file_path):

    if file_path.exists():
        return pd.read_csv(file_path)

    return pd.DataFrame()


sensor_df = load_csv(SENSOR_FILE)
health_df = load_csv(HEALTH_FILE)
summary_df = load_csv(SUMMARY_FILE)
arbitrage_df = load_csv(ARBITRAGE_FILE)


# ==========================================
# DATA AVAILABILITY CHECK
# ==========================================

if sensor_df.empty:
    st.error(
        "Sensor data not found. Run iot_simulator.py first."
    )
    st.stop()

if summary_df.empty:
    st.error(
        "Container summary not found. Run container_health.py first."
    )
    st.stop()

if arbitrage_df.empty:
    st.error(
        "Arbitrage report not found. Run spoilage_arbitrage.py first."
    )
    st.stop()


# ==========================================
# SIDEBAR
# ==========================================

st.sidebar.title("Dashboard Controls")

containers = sorted(
    sensor_df["container_id"].dropna().unique()
)

selected_container = st.sidebar.selectbox(
    "Select Container",
    containers
)

container_sensor = sensor_df[
    sensor_df["container_id"] == selected_container
].copy()

if not health_df.empty and "container_id" in health_df.columns:
    container_health = health_df[
        health_df["container_id"] == selected_container
    ].copy()
else:
    container_health = pd.DataFrame()

container_summary = summary_df[
    summary_df["container_id"] == selected_container
]

st.sidebar.divider()

st.sidebar.caption(
    "Data source: Local CSV simulation files"
)


# ==========================================
# CONTAINER HEALTH KPIs
# ==========================================

st.header("📦 Container Health Monitoring")

latest = container_sensor.iloc[-1]

temperature = float(latest["temperature_c"])
humidity = float(latest["humidity_pct"])
vibration = float(latest["vibration_g"])

if not container_health.empty:

    latest_health = container_health.iloc[-1]

    risk_level = str(
        latest_health.get("risk_level", "Unknown")
    )

    risk_score = float(
        latest_health.get("risk_score", 0)
    )

    quality_score = float(
        latest_health.get("estimated_quality_score", 0)
    )

else:

    risk_level = "Unavailable"
    risk_score = 0
    quality_score = 0


col1, col2, col3, col4 = st.columns(4)

col1.metric(
    "Temperature",
    f"{temperature:.2f} °C"
)

col2.metric(
    "Humidity",
    f"{humidity:.2f}%"
)

col3.metric(
    "Vibration",
    f"{vibration:.3f} g"
)

col4.metric(
    "Risk Level",
    risk_level
)


# ==========================================
# CONTAINER QUALITY
# ==========================================

st.subheader("Container Quality Intelligence")

quality_col1, quality_col2, quality_col3 = st.columns(3)

quality_col1.metric(
    "Risk Score",
    f"{risk_score:.0f}/100"
)

quality_col2.metric(
    "Estimated Quality",
    f"{quality_score:.2f}%"
)

quality_col3.metric(
    "Total Sensor Readings",
    len(container_sensor)
)


# ==========================================
# SENSOR TREND ANALYSIS
# ==========================================

st.divider()

st.header("📈 Sensor Trend Analysis")

trend_df = container_sensor.copy()

trend_df["timestamp"] = pd.to_datetime(
    trend_df["timestamp"],
    errors="coerce",
    utc=True
)

trend_df = trend_df.dropna(
    subset=["timestamp"]
).sort_values("timestamp")

if not trend_df.empty:

    trend_df = trend_df.set_index("timestamp")

    selected_metric = st.selectbox(
        "Select Sensor Metric",
        [
            "temperature_c",
            "humidity_pct",
            "vibration_g"
        ]
    )

    st.line_chart(
        trend_df[selected_metric],
        height=300
    )

else:

    st.warning("No valid sensor timestamps available.")


# ==========================================
# RISK ANALYSIS
# ==========================================

st.divider()

st.header("🚨 Container Risk Analysis")

if not container_health.empty:

    risk_counts = (
        container_health["risk_level"]
        .value_counts()
        .rename_axis("Risk Level")
        .reset_index(name="Readings")
    )

    risk_col1, risk_col2 = st.columns(2)

    with risk_col1:

        st.subheader("Risk Distribution")

        st.bar_chart(
            risk_counts.set_index("Risk Level")
        )

    with risk_col2:

        st.subheader("Recent Health Records")

        display_columns = [
            col for col in [
                "timestamp",
                "temperature_c",
                "humidity_pct",
                "risk_score",
                "risk_level"
            ]
            if col in container_health.columns
        ]

        st.dataframe(
            container_health[display_columns].tail(10),
            use_container_width=True
        )

else:

    st.info(
        "Run container_health.py to generate risk analysis."
    )


# ==========================================
# MARKET PROFITABILITY
# ==========================================

st.divider()

st.header("💰 Spoilage-Aware Market Intelligence")

market_df = arbitrage_df.copy()

market_df = market_df.sort_values(
    "net_return_per_kg",
    ascending=False
)

best_market = market_df.iloc[0]

market_col1, market_col2, market_col3 = st.columns(3)

market_col1.metric(
    "Recommended Market",
    best_market["market_name"]
)

market_col2.metric(
    "Projected Net Return",
    f"INR {best_market['net_return_per_kg']:.2f}/kg"
)

market_col3.metric(
    "Projected Quality",
    f"{best_market['projected_quality_pct']:.2f}%"
)


# ==========================================
# MARKET COMPARISON
# ==========================================

st.subheader("Market Net Return Comparison")

market_chart = market_df.set_index(
    "market_name"
)["net_return_per_kg"]

st.bar_chart(
    market_chart,
    height=350
)


# ==========================================
# MARKET TRANSIT ANALYSIS
# ==========================================

st.subheader("Transit Time and Quality Comparison")

transit_columns = [
    "market_name",
    "estimated_road_distance_km",
    "estimated_transit_hours",
    "projected_quality_pct",
    "net_return_per_kg"
]

transit_columns = [
    col for col in transit_columns
    if col in market_df.columns
]

st.dataframe(
    market_df[transit_columns],
    use_container_width=True,
    hide_index=True
)


# ==========================================
# COMPLETE ARBITRAGE REPORT
# ==========================================

st.divider()

st.header("📊 Complete Arbitrage Report")

st.dataframe(
    market_df,
    use_container_width=True,
    hide_index=True
)


# ==========================================
# DOWNLOAD REPORT
# ==========================================

st.subheader("Download Analysis")

csv_data = market_df.to_csv(
    index=False
).encode("utf-8")

st.download_button(
    label="Download Arbitrage Report",
    data=csv_data,
    file_name="atmosync_arbitrage_report.csv",
    mime="text/csv"
)


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "AtmoSync | Micro-Climate and Supply Chain Analytics"
)

st.caption(
    "Demonstration model: simulated IoT readings, "
    "illustrative quality decay and mock market pricing. "
    "Not validated for real-world shipment decisions."
)
