
import streamlit as st
import pandas as pd
import plotly.express as px

# -------------------------------------------------
# NASMA AL-KHAYR - ENVIRONMENTAL MONITORING
# Version 0.1 - Prototype dashboard
# -------------------------------------------------

st.set_page_config(
    page_title="Nasma Al-Khayr | Environmental Monitor",
    page_icon="🌱",
    layout="wide"
)

# Dashboard styling
st.markdown("""
<style>
    .block-container {
        padding-top: 2rem;
        max-width: 1250px;
    }
    .hero {
        padding: 25px;
        border-radius: 15px;
        background: linear-gradient(110deg, #123d35, #22745c);
        color: white;
        margin-bottom: 20px;
    }
    .hero h1 {
        color: white;
        margin-bottom: 5px;
    }
</style>
""", unsafe_allow_html=True)

# -------------------------------------------------
# DEMONSTRATION DATA
# These are NOT real sensor measurements.
# Replace after physical sensor testing.
# -------------------------------------------------

farm_data = pd.DataFrame({
    "Time": ["08:00", "09:00", "10:00", "11:00", "12:00"],
    "Soil EC (demo)": [2.4, 2.6, 2.8, 3.1, 3.0],
    "Soil Moisture (%)": [34, 33, 32, 30, 31]
})

# -------------------------------------------------
# HEADER
# -------------------------------------------------

st.markdown("""
<div class="hero">
    <h1>🌱 NASMA AL-KHAYR</h1>
    <p>Environmental Monitoring Platform | Al Dhafra, UAE</p>
    <p>Integrated Agricultural & Coastal Monitoring Prototype</p>
</div>
""", unsafe_allow_html=True)

st.warning(
    "DEMO MODE: All displayed readings are simulated examples. "
    "No live sensor data is currently connected."
)

# -------------------------------------------------
# NAVIGATION
# -------------------------------------------------

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Overview",
        "FarmGuard",
        "CoastGuard",
        "Al Dhafra & Testing"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("NXTGEN | Tatweer Hackathon Edition 2")
st.sidebar.caption("Prototype Version 0.1")

# -------------------------------------------------
# OVERVIEW
# -------------------------------------------------

if page == "Overview":

    st.subheader("Environmental Monitoring Overview")

    col1, col2, col3, col4 = st.columns(4)

    col1.metric("System Mode", "DEMO")
    col2.metric("FarmGuard", "SIMULATED")
    col3.metric("CoastGuard", "BUILDING")
    col4.metric("Target Region", "AL DHAFRA")

    st.markdown("---")

    st.subheader("Project Modules")

    left, right = st.columns(2)

    with left:
        with st.container(border=True):
            st.markdown("### 🌴 FarmGuard")
            st.write(
                "Agricultural monitoring module exploring "
                "soil electrical conductivity and moisture "
                "in date-palm farming environments."
            )
            st.info("Sensor connection and calibration pending.")

    with right:
        with st.container(border=True):
            st.markdown("### 🌊 CoastGuard")
            st.write(
                "Coastal monitoring module exploring "
                "potential fluorescence anomalies and "
                "unusual boat-related acoustic activity."
            )
            st.info("Proof-of-concept testing pending.")

    st.markdown("---")

    st.subheader("Project Focus")

    st.write(
        "Nasma Al-Khayr focuses on proposed environmental "
        "monitoring applications in Al Dhafra Region, "
        "particularly the Al Mirfa area."
    )

    st.caption(
        "The project is currently a developing prototype. "
        "No field-validated environmental findings are claimed."
    )

# -------------------------------------------------
# FARMGUARD
# -------------------------------------------------

elif page == "FarmGuard":

    st.subheader("🌴 FarmGuard – Agricultural Monitoring")

    st.write(
        "Explore soil electrical conductivity (EC) "
        "and soil moisture indicators."
    )

    latest = farm_data.iloc[-1]

    col1, col2 = st.columns(2)

    col1.metric(
        "Soil EC (demo)",
        f"{latest['Soil EC (demo)']} dS/m"
    )

    col2.metric(
        "Soil Moisture (demo)",
        f"{latest['Soil Moisture (%)']}%"
    )

    st.markdown("---")

    st.subheader("Soil EC Trend")

    fig_ec = px.line(
        farm_data,
        x="Time",
        y="Soil EC (demo)",
        markers=True,
        title="Illustrative EC Readings"
    )

    fig_ec.update_layout(height=350)

    st.plotly_chart(fig_ec, use_container_width=True)

    st.subheader("Soil Moisture Trend")

    fig_moisture = px.line(
        farm_data,
        x="Time",
        y="Soil Moisture (%)",
        markers=True,
        title="Illustrative Soil Moisture Readings"
    )

    fig_moisture.update_layout(height=350)

    st.plotly_chart(fig_moisture, use_container_width=True)

    st.warning(
        "These are simulated readings, not actual measurements. "
        "Salinity-risk thresholds and irrigation recommendations "
        "must wait for appropriate sensor calibration and validation."
    )

# -------------------------------------------------
# COASTGUARD
# -------------------------------------------------

elif page == "CoastGuard":

    st.subheader("🌊 CoastGuard – Coastal Monitoring")

    st.write(
        "Exploring possible low-cost approaches to coastal "
        "environmental monitoring."
    )

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("### Fluorescence Monitoring")
            st.metric("Monitoring Status", "Testing pending")
            st.write(
                "Exploration of unusual fluorescence patterns "
                "that could require further investigation."
            )

    with col2:
        with st.container(border=True):
            st.markdown("### Acoustic Monitoring")
            st.metric("Monitoring Status", "Testing pending")
            st.write(
                "Exploration of unusual boat-related acoustic "
                "activity using a suitable sensor."
            )

    st.info(
        "No live pollution detection, boat classification or "
        "marine animal detection is currently validated."
    )

    st.subheader("Coastal Monitoring Workflow")

    st.write("1. Collect controlled experimental observations.")
    st.write("2. Compare observations against a baseline.")
    st.write("3. Identify potential anomalies for review.")
    st.write("4. Record results and validation evidence.")

# -------------------------------------------------
# LOCATION AND TESTING
# -------------------------------------------------

elif page == "Al Dhafra & Testing":

    st.subheader("📍 Al Dhafra Region")

    st.write("Project focus: Al Dhafra Region, particularly Al Mirfa.")

    location_data = pd.DataFrame({
        "latitude": [24.09616],
        "longitude": [53.48707]
    })

    st.map(
        location_data,
        latitude="latitude",
        longitude="longitude",
        zoom=11,
        height=400,
        color="#1B7F5A",
        alt="Reference location of Al Mirfa town in Al Dhafra"
    )

    st.caption(
        "Map pin represents the general Al Mirfa town location. "
        "No physical monitoring device or sensor deployment is claimed."
    )

    st.markdown("---")

    st.subheader("Prototype Testing Tracker")

    test_data = pd.DataFrame({
        "Module": [
            "Hardware",
            "FarmGuard",
            "CoastGuard",
            "Dashboard",
            "External Testing"
        ],
        "Testing Activity": [
            "ESP32 and sensor connection",
            "EC and moisture calibration",
            "Controlled coastal experiments",
            "Data display and integration",
            "Feedback from two external testers"
        ],
        "Status": [
            "Pending",
            "Pending",
            "Pending",
            "In development",
            "Pending"
        ]
    })

    st.dataframe(
        test_data,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.subheader("Evidence Collection")

    st.write(
        "Testing videos, photographs (with permission), "
        "sensor results and stakeholder feedback will be "
        "recorded as the prototype develops."
    )

    st.caption(
        "NXTGEN | Nasma Al-Khayr | Tatweer Hackathon Edition 2"
    )

