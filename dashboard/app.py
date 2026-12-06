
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
        "Monitoring soil electrical conductivity (EC) "
        "and moisture for agricultural environments."
    )

    st.warning(
        "DEMO MODE: All readings below are simulated. "
        "No live farm sensor is connected."
    )

    # System status
    st.markdown("### Sensor Status")

    status1, status2, status3 = st.columns(3)

    status1.metric("Data Source", "SIMULATED")
    status2.metric("Sensor Connection", "OFFLINE")
    status3.metric("Calibration", "PENDING")

    st.markdown("---")

    # Latest illustrative readings
    latest = farm_data.iloc[-1]

    st.markdown("### Latest Soil Readings")

    col1, col2 = st.columns(2)

    col1.metric(
        "Soil Electrical Conductivity (EC)",
        f"{latest['Soil EC (demo)']:.2f} dS/m"
    )

    col2.metric(
        "Soil Moisture",
        f"{latest['Soil Moisture (%)']:.1f}%"
    )

    st.markdown("---")

    # Historical charts
    st.markdown("### Monitoring Trends")

    chart1, chart2 = st.columns(2)

    with chart1:
        fig_ec = px.line(
            farm_data,
            x="Time",
            y="Soil EC (demo)",
            markers=True,
            title="Soil EC Trend"
        )
        fig_ec.update_layout(height=320)
        st.plotly_chart(fig_ec, use_container_width=True)

    with chart2:
        fig_moisture = px.line(
            farm_data,
            x="Time",
            y="Soil Moisture (%)",
            markers=True,
            title="Soil Moisture Trend"
        )
        fig_moisture.update_layout(height=320)
        st.plotly_chart(fig_moisture, use_container_width=True)

    st.markdown("---")

    # Reading history
    st.markdown("### Reading History")

    st.dataframe(
        farm_data,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    # Testing and calibration tracker
    st.markdown("### Sensor Testing & Calibration")

    testing = pd.DataFrame({
        "Testing Activity": [
            "EC probe verification",
            "EC calibration with reference standards",
            "Soil moisture sensor verification",
            "ESP32 sensor data transmission",
            "Actual readings recorded"
        ],
        "Status": [
            "Pending",
            "Pending",
            "Pending",
            "Pending",
            "Pending"
        ]
    })

    st.dataframe(
        testing,
        use_container_width=True,
        hide_index=True
    )

    st.info(
        "Salinity-risk interpretation and irrigation recommendations "
        "will only be added after appropriate sensor calibration "
        "and validation. Moisture readings alone do not measure salinity."
    )

elif page == "CoastGuard":

    st.subheader("🌊 CoastGuard – Coastal Monitoring")

    st.write(
        "Exploring coastal environmental monitoring "
        "approaches for the Al Mirfa area of Al Dhafra."
    )

    st.warning(
        "PROTOTYPE MODE: No live coastal sensor data is "
        "currently connected. Detection capabilities have "
        "not yet been validated."
    )

    st.markdown("### Monitoring System Status")

    col1, col2, col3 = st.columns(3)

    col1.metric("Data Source", "NO LIVE DATA")
    col2.metric("Fluorescence", "TEST PENDING")
    col3.metric("Acoustic", "TEST PENDING")

    st.markdown("---")

    st.markdown("### 1. Fluorescence Anomaly Monitoring")

    with st.container(border=True):

        st.write(
            "Explores changes in fluorescence signals that "
            "may indicate unusual material in coastal water."
        )

        st.info(
            "Natural organic matter can also fluoresce. "
            "An unusual signal is not proof of an oil spill "
            "and requires further investigation."
        )

        fluorescence_status = pd.DataFrame({
            "Testing Activity": [
                "Establish background fluorescence baseline",
                "Compare UV-on and UV-off observations",
                "Perform controlled reference-sample tests",
                "Check for sustained signal changes",
                "Arrange human verification of anomalies"
            ],
            "Status": [
                "Pending",
                "Pending",
                "Pending",
                "Pending",
                "Pending"
            ]
        })

        st.dataframe(
            fluorescence_status,
            use_container_width=True,
            hide_index=True
        )

    st.markdown("---")

    st.markdown("### 2. Acoustic Activity Monitoring")

    with st.container(border=True):

        st.write(
            "Explores unusual boat-related acoustic activity "
            "using a suitable sound or contact-sensing setup."
        )

        st.info(
            "An unusual acoustic signal does not automatically "
            "identify a boat or marine animal. Classification "
            "requires suitable labelled recordings and testing."
        )

        acoustic_status = pd.DataFrame({
            "Testing Activity": [
                "Verify microphone or contact-sensor setup",
                "Record background environmental sounds",
                "Collect controlled boat-noise examples",
                "Compare recordings and acoustic patterns",
                "Evaluate detection reliability"
            ],
            "Status": [
                "Pending",
                "Pending",
                "Pending",
                "Pending",
                "Pending"
            ]
        })

        st.dataframe(
            acoustic_status,
            use_container_width=True,
            hide_index=True
        )

    st.markdown("---")

    st.markdown("### Coastal Observation Log")

    st.caption(
        "Record actual controlled experiment observations "
        "here after testing. Do not enter simulated values "
        "as real environmental observations."
    )

    observation_columns = [
        "Date and Time",
        "Observation Location",
        "Monitoring Type",
        "Observation",
        "Verification Status"
    ]

    observation_log = pd.DataFrame(
        columns=observation_columns
    )

    st.dataframe(
        observation_log,
        use_container_width=True,
        hide_index=True
    )

    st.markdown("---")

    st.markdown("### Detection and Verification Workflow")

    st.write("1. Collect sensor observations.")
    st.write("2. Compare readings against an established baseline.")
    st.write("3. Flag unusual patterns for further investigation.")
    st.write("4. Arrange human verification.")
    st.write("5. Record confirmed findings and testing evidence.")

    st.warning(
        "CoastGuard is an experimental monitoring concept. "
        "It does not currently provide validated automatic "
        "oil-spill detection, boat classification or dugong detection."
    )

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

