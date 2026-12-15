import html
import streamlit as st
from datetime import datetime
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path
from supabase import create_client

# --------------------------------------------------
# NASMA AL-KHAYR | نسمة الخير
# NXTGEN - Environmental Monitoring Platform
# Bilingual prototype dashboard
# --------------------------------------------------

st.set_page_config(
    page_title="نسمة الخير | NASMA AL-KHAYR",
    page_icon="🌱",
    layout="wide"
)
# ---------------- SUPABASE CONNECTION ----------------

@st.cache_resource
def get_supabase_client():
    return create_client(
        st.secrets["supabase"]["url"],
        st.secrets["supabase"]["key"]
    )


@st.cache_data(ttl=30)
def get_active_alerts():
    response = (
        get_supabase_client()
        .table("alerts")
        .select("id,module,severity,title,message,status,created_at")
        .eq("status", "active")
        .order("created_at", desc=True)
        .limit(10)
        .execute()
    )
    return response.data


def save_simulation_value(widget_key, saved_key):
    st.session_state[saved_key] = st.session_state[widget_key]


# ---------------- SIMULATION ALERT STATE ----------------
if "simulation_alerts" not in st.session_state:
    st.session_state.simulation_alerts = []

try:
    active_alerts = get_active_alerts()
except Exception as e:
    active_alerts = []
    st.sidebar.warning(f"Alerts unavailable: {e}")

# ---------------- LANGUAGE SELECTOR ----------------

st.sidebar.markdown("### 🌐 Language / اللغة")

language = st.sidebar.radio(
    "Choose language",
    ["English", "العربية"],
    horizontal=True,
    label_visibility="collapsed"
)

is_arabic = language == "العربية"



def T(english, arabic):
    """Return text in the selected language."""
    return arabic if is_arabic else english
def render_almirfa_map(height=420):
    import math

    fig = go.Figure()

    def make_zone(center_lat, center_lon, radius_lat, radius_lon, rotation=0):
        points = []
        angle = math.radians(rotation)

        for i in range(73):
            t = 2 * math.pi * i / 72
            x = radius_lon * math.cos(t)
            y = radius_lat * math.sin(t)
            lon_offset = x * math.cos(angle) - y * math.sin(angle)
            lat_offset = x * math.sin(angle) + y * math.cos(angle)
            points.append((center_lat + lat_offset, center_lon + lon_offset))

        return points

    coast = make_zone(24.105, 53.480, 0.006, 0.021, -20)

    fig.add_trace(go.Scattermap(
        lat=[p[0] for p in coast],
        lon=[p[1] for p in coast],
        mode="lines",
        fill="toself",
        fillcolor="rgba(35, 125, 220, 0.20)",
        line=dict(width=0),
        name=T("CoastGuard | Coastal Monitoring", "CoastGuard"),
        hoverinfo="skip"
    ))

    farm = make_zone(24.078, 53.515, 0.008, 0.016, 25)

    fig.add_trace(go.Scattermap(
        lat=[p[0] for p in farm],
        lon=[p[1] for p in farm],
        mode="lines",
        fill="toself",
        fillcolor="rgba(40, 160, 105, 0.20)",
        line=dict(width=0),
        name=T("FarmGuard | Agricultural Monitoring", "FarmGuard"),
        hoverinfo="skip"
    ))

    fig.add_trace(go.Scattermap(
        lat=[AL_MIRFA_LAT],
        lon=[AL_MIRFA_LON],
        mode="markers+text",
        marker=dict(size=12, color="#E5A93D"),
        text=[T("Al Mirfa", "المرفأ")],
        textposition="top right",
        textfont=dict(size=13, color="#263445"),
        name=T("Al Mirfa Reference", "الموقع المرجعي للمرفأ")
    ))

    fig.update_layout(
        map=dict(
            style="carto-positron",
            center=dict(lat=AL_MIRFA_LAT, lon=AL_MIRFA_LON),
            zoom=12
        ),
        height=height,
        margin=dict(l=0, r=0, t=10, b=10),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=0,
            xanchor="left",
            x=0,
            font=dict(size=11)
        )
    )

    st.plotly_chart(fig, width="stretch")

    st.caption(T(
        "Conceptual monitoring zones only. Shapes and boundaries are illustrative and require local field verification. No sensor deployment is confirmed.",
        "مناطق رصد تصورية فقط. الأشكال والحدود توضيحية وتتطلب التحقق الميداني المحلي. لم يتم تأكيد تركيب أي مستشعرات."
    ))


# ---------------- LIVE ALERTS ----------------

st.sidebar.markdown("""
<style>
@keyframes nasmaGlow {
    0%, 100% {
        box-shadow: 0 0 5px rgba(255, 40, 40, 0.35),
                    0 0 12px rgba(255, 40, 40, 0.2);
    }
    50% {
        box-shadow: 0 0 12px rgba(255, 40, 40, 0.8),
                    0 0 24px rgba(255, 40, 40, 0.4);
    }
}

.nasma-alert {
    background: linear-gradient(135deg, #350909, #651010);
    border: 1px solid #ff3838;
    border-left: 4px solid #ff2525;
    border-radius: 9px;
    padding: 12px;
    margin: 10px 0;
    animation: nasmaGlow 2s ease-in-out infinite;
}

.nasma-alert-heading {
    color: #ff5555;
    font-size: 13px;
    font-weight: 800;
    margin-bottom: 7px;
}

.nasma-alert-title {
    color: #ffffff;
    font-size: 14px;
    font-weight: 700;
    margin-bottom: 5px;
}

.nasma-alert-message {
    color: #ffdede;
    font-size: 12px;
    line-height: 1.5;
}
</style>
""", unsafe_allow_html=True)

st.sidebar.markdown("---")
st.sidebar.subheader(T("Active Alerts", "التنبيهات النشطة"))


# Build conditional alerts from simulation widget values
simulation_alerts = []

farm_ec = st.session_state.get("saved_farm_ec")
farm_moisture = st.session_state.get("saved_farm_moisture")
fluorescence = st.session_state.get("saved_fluorescence")
acoustic = st.session_state.get("saved_acoustic")

if farm_ec is not None:
    if farm_ec >= 8:
        simulation_alerts.append({
            "module": "FarmGuard",
            "severity": "warning",
            "title": T("SIMULATION — High soil EC", "محاكاة — ارتفاع ملوحة التربة"),
            "message": T("Illustrative high EC threshold crossed. Further soil testing is recommended.",
                         "تم تجاوز عتبة التوصيل الكهربائي التوضيحية. يُوصى بفحص التربة.")
        })
    elif farm_ec >= 4:
        simulation_alerts.append({
            "module": "FarmGuard",
            "severity": "warning",
            "title": T("SIMULATION — Elevated soil EC", "محاكاة — ارتفاع التوصيل الكهربائي"),
            "message": T("Illustrative EC threshold crossed. Verify with a calibrated method.",
                         "تم تجاوز عتبة التوصيل الكهربائي التوضيحية. يلزم التحقق بطريقة معايرة.")
        })

if farm_moisture is not None:
    if farm_moisture < 20:
        simulation_alerts.append({
            "module": "FarmGuard",
            "severity": "warning",
            "title": T("SIMULATION — Low soil moisture", "محاكاة — انخفاض رطوبة التربة"),
            "message": T("Low moisture example threshold crossed. Review irrigation conditions.",
                         "تم تجاوز عتبة انخفاض الرطوبة التوضيحية. راجع ظروف الري.")
        })
    elif farm_moisture > 80:
        simulation_alerts.append({
            "module": "FarmGuard",
            "severity": "warning",
            "title": T("SIMULATION — High soil moisture", "محاكاة — ارتفاع رطوبة التربة"),
            "message": T("High moisture example threshold crossed. Review possible over-irrigation.",
                         "تم تجاوز عتبة ارتفاع الرطوبة التوضيحية. راجع احتمال الإفراط في الري.")
        })

if fluorescence is not None and fluorescence >= 60:
    simulation_alerts.append({
        "module": "CoastGuard",
        "severity": "warning",
        "title": T("SIMULATION — Fluorescence review", "محاكاة — مراجعة مؤشر التألق"),
        "message": T("Illustrative score crossed. Human verification is required; this is not a confirmed spill detection.",
                     "تم تجاوز النتيجة التوضيحية. يلزم التحقق البشري؛ وهذا ليس كشفاً مؤكداً عن تسرب.")
    })

if acoustic is not None and acoustic >= 60:
    simulation_alerts.append({
        "module": "CoastGuard",
        "severity": "warning",
        "title": T("SIMULATION — Acoustic review", "محاكاة — مراجعة النشاط الصوتي"),
        "message": T("Illustrative score crossed. Human review is required; this does not identify a boat or animal.",
                     "تم تجاوز النتيجة التوضيحية. يلزم التحقق البشري؛ ولا يحدد ذلك قارباً أو حيواناً.")
    })

all_alerts = (active_alerts or []) + simulation_alerts

if all_alerts:
    for alert in all_alerts:
        if is_arabic:
            module_text = {
                "FarmGuard": "حارس المزرعة",
                "CoastGuard": "حارس الساحل"
            }
            severity_text = {
                "warning": "تحذير",
                "critical": "حرج",
                "info": "معلومات"
            }
            title_text = {
                "TEST ALERT — FarmGuard": "تنبيه تجريبي — حارس المزرعة"
            }
            message_text = {
                "This is a controlled test to verify that Nasma Al-Khayr can display live alerts from Supabase.":
                "هذا اختبار للتحقق من قدرة نظام نسمة الخير على عرض التنبيهات المباشرة من قاعدة بيانات Supabase."
            }

            module = module_text.get(alert.get("module"), alert.get("module", "System"))
            severity = severity_text.get(alert.get("severity", "warning"), "تحذير")
            title = title_text.get(alert.get("title"), alert.get("title", ""))
            message = message_text.get(alert.get("message"), alert.get("message", ""))
        else:
            module = alert.get("module", "System")
            severity = alert.get("severity", "warning").upper()
            title = alert.get("title", "")
            message = alert.get("message", "")

        module = html.escape(str(module))
        severity = html.escape(str(severity))
        title = html.escape(str(title))
        message = html.escape(str(message))

        st.sidebar.markdown(
            f"""
            <div class="nasma-alert">
                <div class="nasma-alert-heading">
                    {module} | {severity}
                </div>
                <div class="nasma-alert-title">{title}</div>
                <div class="nasma-alert-message">{message}</div>
            </div>
            """,
            unsafe_allow_html=True
        )
else:
    st.sidebar.success(
        T("No active alerts", "لا توجد تنبيهات نشطة")
    )

# ---------------- RTL / LTR DESIGN ----------------

direction = "rtl" if is_arabic else "ltr"
alignment = "right" if is_arabic else "left"

st.markdown(f"""
<style>
    .block-container {{
        padding-top: 2rem;
        max-width: 1300px;
    }}

    .stApp {{
        direction: {direction};
    }}

    section[data-testid="stSidebar"] {{
        direction: {direction};
    }}

    .stMarkdown,
    [data-testid="stCaptionContainer"],
    [data-testid="stMetricLabel"],
    [data-testid="stMetricValue"] {{
        text-align: {alignment};
    }}

    .hero {{
        background: linear-gradient(110deg, #123d35, #22745c);
        padding: 25px;
        border-radius: 15px;
        color: white;
        margin-bottom: 20px;
        direction: {direction};
        text-align: {alignment};
    }}

    .hero h1 {{
        color: white;
    }}

    .hero p {{
        color: white;
    }}
</style>
""", unsafe_allow_html=True)



# PROFESSIONAL MODULE ICONS
st.markdown("""
<style>
.module-heading {
    display: flex;
    align-items: center;
    gap: 15px;
    padding: 10px 0 18px;
    margin-bottom: 20px;
    border-bottom: 1px solid #DFE7E1;
}
.module-heading[dir="rtl"] {
    flex-direction: row-reverse;
    text-align: right;
}
.module-icon {
    width: 48px;
    height: 48px;
    flex-shrink: 0;
    display: flex;
    align-items: center;
    justify-content: center;
    border-radius: 12px;
    background: #E7F0EA;
}
.module-icon svg {
    width: 29px;
    height: 29px;
}
.module-kicker {
    color: #73847B;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 1.5px;
    margin-bottom: 4px;
}
.module-title {
    color: #123D35;
    font-size: 25px;
    font-weight: 750;
    line-height: 1.4;
}
.module-number {
    margin-left: auto;
    color: #B3C4B9;
    font-size: 13px;
    font-weight: 700;
}
.module-heading[dir="rtl"] .module-number {
    margin-left: 0;
    margin-right: auto;
}
</style>
""", unsafe_allow_html=True)


# NASMA HIGH TECH OVERRIDE
st.markdown(r"""
<style>
:root {
    --nk-bg: #081713;
    --nk-panel: #102820;
    --nk-panel2: #142F27;
    --nk-line: #25483D;
    --nk-emerald: #43D6AD;
    --nk-cyan: #45C5D0;
    --nk-gold: #D2AF70;
    --nk-text: #E6F2EB;
    --nk-muted: #91ADA0;
}

/* Main technology workspace */
.stApp,
[data-testid="stAppViewContainer"] {
    background:
        radial-gradient(
            ellipse at 82% 0%,
            rgba(35, 115, 91, 0.20),
            transparent 42%
        ),
        radial-gradient(
            ellipse at 5% 65%,
            rgba(37, 110, 110, 0.10),
            transparent 35%
        ),
        var(--nk-bg) !important;
    color: var(--nk-text) !important;
}

[data-testid="stMain"],
[data-testid="stMainBlockContainer"] {
    background: transparent !important;
}

.block-container {
    max-width: 1460px;
    padding-top: 2.1rem;
    padding-bottom: 3rem;
}

/* Top application chrome */
header[data-testid="stHeader"] {
    background: rgba(8, 23, 19, 0.84) !important;
}

/* Sidebar */
[data-testid="stSidebar"] {
    background: linear-gradient(
        180deg,
        #06130F,
        #0B211A
    ) !important;
    border-right: 1px solid var(--nk-line);
}

[data-testid="stSidebar"] * {
    color: var(--nk-text);
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    border-radius: 10px;
    padding: 8px 11px;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label:hover {
    background: rgba(67, 214, 173, 0.10);
}

/* Typography */
h1, h2, h3, h4 {
    color: #EDF8F2 !important;
    letter-spacing: -0.35px;
}

[data-testid="stMarkdownContainer"] p,
[data-testid="stCaptionContainer"] {
    color: #B5CBBF;
}

/* Brand header */
.brand-header {
    background:
        radial-gradient(
            circle at 85% 20%,
            rgba(67, 214, 173, 0.17),
            transparent 35%
        ),
        linear-gradient(110deg, #0D2921, #123C31, #10483F) !important;
    border: 1px solid #2A5A49 !important;
    border-left: 3px solid var(--nk-emerald);
    border-radius: 17px !important;
    box-shadow:
        0 12px 35px rgba(0, 0, 0, 0.23),
        inset 0 1px 0 rgba(255,255,255,0.04);
    position: relative;
    overflow: hidden;
}

.brand-eyebrow,
.brand-meta span {
    color: var(--nk-gold) !important;
}

.brand-monogram {
    background: linear-gradient(145deg, #E1C88E, #AE9259) !important;
    box-shadow: 0 0 22px rgba(210,175,112,0.14);
}

.brand-name,
.brand-latin,
.brand-arabic,
.brand-meta strong {
    color: #F1F8F4 !important;
}

.brand-subtitle {
    color: #A8C8B9 !important;
}

.brand-meta {
    background: rgba(3, 20, 15, 0.30) !important;
    border-color: #386352 !important;
}

/* Measurement panels */
[data-testid="stMetric"] {
    background: linear-gradient(
        145deg,
        #122D25,
        #0D241D
    ) !important;
    border: 1px solid #294D3F !important;
    border-top: 2px solid #368C70 !important;
    border-left: 1px solid #294D3F !important;
    border-radius: 14px !important;
    padding: 20px !important;
    min-height: 108px;
    box-shadow: 0 7px 24px rgba(0,0,0,0.16);
}

[data-testid="stMetricLabel"] {
    color: #9BB8A9 !important;
    font-size: 0.78rem !important;
    font-weight: 600 !important;
}

[data-testid="stMetricValue"] {
    color: var(--nk-emerald) !important;
    font-weight: 750 !important;
}

[data-testid="stMetricDelta"] {
    color: var(--nk-cyan) !important;
}

/* Module cards */
[data-testid="stVerticalBlockBorderWrapper"] {
    background: rgba(16, 40, 32, 0.92) !important;
    border: 1px solid #294E40 !important;
    border-radius: 15px !important;
    box-shadow: 0 8px 24px rgba(0,0,0,0.14);
}

/* Chart containers */
[data-testid="stPlotlyChart"] {
    background: #0D231D !important;
    border: 1px solid #24473B !important;
    border-radius: 14px !important;
    padding: 9px !important;
}

/* Tables */
[data-testid="stDataFrame"] {
    background: #102820 !important;
    border: 1px solid #294D40 !important;
    border-radius: 12px !important;
    overflow: hidden;
}

/* Notices and interactive elements */
[data-testid="stAlert"] {
    border-radius: 12px;
}

.stButton button,
.stDownloadButton button {
    border-radius: 9px;
    font-weight: 650;
    transition: all 0.2s ease;
}

.stButton button[kind="primary"] {
    background: #177C62;
    border-color: #43D6AD;
    color: white;
}

.stButton button:hover {
    border-color: var(--nk-emerald);
    box-shadow: 0 0 14px rgba(67,214,173,0.13);
}

hr {
    border-color: #25483D !important;
}

[data-testid="stExpander"] {
    background: #102820;
    border-color: #294D40;
    border-radius: 12px;
}

/* Professional section icons */
[data-testid="stMarkdownContainer"] .material-symbols-rounded {
    color: var(--nk-emerald);
    font-size: 36px !important;
}

/* Arabic compatibility */
.brand-header[dir="rtl"] {
    border-left: 1px solid #2A5A49;
    border-right: 3px solid var(--nk-emerald);
}

@media(max-width: 700px) {
    .block-container {
        padding-left: 1rem;
        padding-right: 1rem;
    }
    .brand-header {
        padding: 20px;
    }
    .brand-name {
        font-size: 20px;
    }
}
</style>
""", unsafe_allow_html=True)

# Custom Plotly chart appearance
import plotly.io as pio

pio.templates["nasma_tech"] = pio.templates["plotly_dark"]
pio.templates["nasma_tech"].layout.update(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(
        family="Inter, sans-serif",
        color="#D9EAE1"
    ),
    colorway=[
        "#43D6AD",
        "#45C5D0",
        "#D2AF70",
        "#92BFA6",
        "#7897D5"
    ],
    xaxis=dict(
        gridcolor="#234438",
        zerolinecolor="#234438",
        linecolor="#315C4D"
    ),
    yaxis=dict(
        gridcolor="#234438",
        zerolinecolor="#234438",
        linecolor="#315C4D"
    ),
    margin=dict(l=18, r=18, t=52, b=18)
)
px.defaults.template = "nasma_tech"



# CLICK NAVIGATION STYLE
st.markdown("""
<style>
[data-testid="stSidebar"] .stButton button {
    width: 100%;
    min-height: 46px;
    justify-content: flex-start;
    text-align: left;
    border-radius: 10px;
    background: rgba(255,255,255,0.035);
    border: 1px solid transparent;
    color: #C5D8CE;
    font-size: 14px;
    font-weight: 600;
    padding: 10px 14px;
    margin: 3px 0;
    transition: all 0.2s ease;
}

[data-testid="stSidebar"] .stButton button:hover {
    background: rgba(67,214,173,0.10);
    border-color: rgba(67,214,173,0.35);
    color: #FFFFFF;
    transform: translateX(2px);
}

[data-testid="stSidebar"] .stButton button[kind="primary"],
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {
    background: linear-gradient(
        100deg,
        rgba(67,214,173,0.19),
        rgba(67,214,173,0.07)
    );
    border: 1px solid rgba(67,214,173,0.42);
    color: #E7FFF4;
    box-shadow: inset 3px 0 0 #43D6AD;
    font-weight: 700;
}

[data-testid="stSidebar"] .stButton button:focus {
    outline: 2px solid #43D6AD;
    outline-offset: 2px;
}

/* Arabic navigation alignment */
[data-testid="stSidebar"] .stButton button {
    direction: var(--nk-nav-direction, ltr);
}
</style>
""", unsafe_allow_html=True)


# ---------------- PROJECT DATA ----------------

farm_data = pd.DataFrame({
    "Time": ["08:00", "09:00", "10:00", "11:00", "12:00"],
    "Soil EC": [2.4, 2.6, 2.8, 3.1, 3.0],
    "Soil Moisture": [34, 33, 32, 30, 31]
})

AL_MIRFA_LAT = 24.09616
AL_MIRFA_LON = 53.48707



OVERVIEW_ICON = """
<svg viewBox="0 0 48 48" fill="none"
xmlns="http://www.w3.org/2000/svg">
<g stroke="#1C7563" stroke-width="2"
stroke-linecap="round" stroke-linejoin="round">
<rect x="7" y="7" width="15" height="14" rx="2"/>
<rect x="26" y="7" width="15" height="14" rx="2"/>
<rect x="7" y="26" width="15" height="15" rx="2"/>
<path d="M29 37L34 32L37 35L42 28"/>
</g>
</svg>
"""

FARM_ICON = """
<svg viewBox="0 0 48 48" fill="none"
xmlns="http://www.w3.org/2000/svg">
<g stroke="#1C7563" stroke-width="2"
stroke-linecap="round" stroke-linejoin="round">
<path d="M24 40V18"/>
<path d="M24 27C11 27 8 18 10 8C21 8 27 13 24 27Z"/>
<path d="M24 32C24 20 33 13 41 13C42 24 36 32 24 32Z"/>
<path d="M16 22L24 27L33 20"/>
</g>
</svg>
"""

COAST_ICON = """
<svg viewBox="0 0 48 48" fill="none"
xmlns="http://www.w3.org/2000/svg">
<g stroke="#2D8790" stroke-width="2"
stroke-linecap="round">
<path d="M5 15C11 15 11 10 17 10S23 15 29 15S35 10 41 10S45 15 47 15"/>
<path d="M5 24C11 24 11 19 17 19S23 24 29 24S35 19 41 19S45 24 47 24"/>
<path d="M5 33C11 33 11 28 17 28S23 33 29 33S35 28 41 28S45 33 47 33"/>
</g>
</svg>
"""


# PROFESSIONAL ICONS - NATIVE STREAMLIT

def get_module_icon(number):
    icons = {
        "00": "dashboard",
        "01": "agriculture",
        "02": "waves"
    }
    return icons.get(number, "analytics")


def module_heading(number, category_en, category_ar,
                   name_en, name_ar, icon_svg):

    icon_name = get_module_icon(number)

    if is_arabic:
        number_col, text_col, icon_col = st.columns([0.14, 0.70, 0.16])
    else:
        icon_col, text_col, number_col = st.columns([0.16, 0.70, 0.14])

    with icon_col:
        st.markdown(f"## :material/{icon_name}:")

    with text_col:
        st.caption(T(category_en, category_ar))
        st.subheader(T(name_en, name_ar), anchor=False)

    with number_col:
        st.caption(number)

    st.divider()


def overview_module_card(icon_svg, number, category_en,
                         category_ar, name_en, name_ar):

    icon_name = get_module_icon(number)

    if is_arabic:
        number_col, text_col, icon_col = st.columns([0.14, 0.70, 0.16])
    else:
        icon_col, text_col, number_col = st.columns([0.16, 0.70, 0.14])

    with icon_col:
        st.markdown(f"## :material/{icon_name}:")

    with text_col:
        st.caption(T(category_en, category_ar))
        st.markdown(f"**{T(name_en, name_ar)}**")

    with number_col:
        st.caption(number)


# ---------------- NAVIGATION ----------------


pages = {
    "overview": T("Overview", "نظرة عامة"),
    "farmguard": T("FarmGuard", "حارس المزرعة"),
    "coastguard": T("CoastGuard", "حارس الساحل"),
    "testing": T("Testing & Evidence", "الاختبارات والأدلة"),
    "research": T("About & Research", "حول المشروع والبحث"),
    "sustainability": T("Sustainability & Cost", "الاستدامة والتكلفة")
}

if "active_page" not in st.session_state:
    st.session_state.active_page = "overview"

st.sidebar.markdown(
    "### " + T("WORKSPACE", "مساحة العمل")
)

for page_key, page_label in pages.items():

    is_active = st.session_state.active_page == page_key

    if st.sidebar.button(
        page_label,
        key=f"nav_{page_key}",
        width="stretch",
        type="primary" if is_active else "secondary"
    ):
        st.session_state.active_page = page_key
        st.rerun()

page = st.session_state.active_page

st.sidebar.markdown("---")
st.sidebar.caption("NXTGEN | Nasma Al-Khayr")
st.sidebar.caption(
    T("Tatweer Hackathon Edition 2", "تحدي تطوير للابتكار - النسخة الثانية")
)


# ---------------- MAIN HEADER ----------------

st.markdown("""
<div class="hero">
    <h1>نسمة الخير | NASMA AL-KHAYR</h1>
    <p>Environmental Monitoring Platform</p>
</div>
""", unsafe_allow_html=True)

st.caption(
    T(
        "Focused on agricultural and coastal monitoring in Al Dhafra, UAE.",
        "منصة تركز على الرصد الزراعي والساحلي في منطقة الظفرة، الإمارات العربية المتحدة."
    )
)


# ==================================================
# 1. OVERVIEW
# ==================================================

if page == "overview":

    module_heading(
        "00",
        "ENVIRONMENTAL INTELLIGENCE",
        "الرصد البيئي",
        "Overview",
        "نظرة عامة",
        OVERVIEW_ICON
    )

    st.write(T(
        "An integrated environmental monitoring prototype for Al Dhafra Region.",
        "نموذج أولي متكامل للرصد البيئي في منطقة الظفرة."
    ))

    st.warning(T(
        "PROTOTYPE MODE: Live environmental sensor data is not connected yet.",
        "وضع النموذج الأولي: لم يتم ربط مستشعرات البيانات البيئية المباشرة حتى الآن."
    ))

    st.markdown("### " + T("Project Development Status", "حالة تطوير المشروع"))

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(T("Project Stage", "مرحلة المشروع"), T("Software MVP", "نموذج برمجي أولي"))
    c2.metric(T("Interactive Simulations", "المحاكاة التفاعلية"), T("Ready", "جاهزة"))
    c3.metric(T("Conditional Alerts", "التنبيهات المشروطة"), T("Tested", "تم اختبارها"))
    c4.metric(T("Live Sensors", "المستشعرات المباشرة"), T("Offline", "غير متصلة"))

    st.divider()

    st.markdown("### " + T("Our Monitoring Modules", "وحدات الرصد"))

    left, right = st.columns(2)

    with left:
        with st.container(border=True):
            overview_module_card(FARM_ICON, "01", "AGRICULTURAL MONITORING", "الرصد الزراعي", "FarmGuard", "حارس المزرعة")
            st.write(T(
                "Agricultural monitoring using soil electrical conductivity (EC) and moisture measurements.",
                "الرصد الزراعي باستخدام قياسات التوصيل الكهربائي للتربة (EC) ورطوبتها."
            ))
            st.success(T("Interactive simulation and alert logic available", "المحاكاة التفاعلية ومنطق التنبيهات متاحان"))
            st.info(T("Sensor connection and calibration pending", "ربط المستشعرات ومعايرتها قيد الانتظار"))

    with right:
        with st.container(border=True):
            overview_module_card(COAST_ICON, "02", "COASTAL MONITORING", "الرصد الساحلي", "CoastGuard", "حارس الساحل")
            st.write(T(
                "Coastal monitoring research exploring fluorescence anomalies and unusual boat-related acoustic activity.",
                "بحث في الرصد الساحلي لاستكشاف أنماط التألق غير المعتادة والنشاط الصوتي غير المألوف المرتبط بالقوارب."
            ))
            st.success(T("Interactive simulation and alert logic available", "المحاكاة التفاعلية ومنطق التنبيهات متاحان"))
            st.info(T("Experimental validation pending", "التحقق التجريبي قيد الانتظار"))

    st.divider()

    st.markdown("### 📍 " + T("Project Focus – Al Mirfa", "موقع المشروع – المرفأ"))

    st.write(T(
        "Al Mirfa is the initial geographic focus of our proposed monitoring work.",
        "تُعد مدينة المرفأ الموقع الجغرافي الأولي لأعمال الرصد المقترحة."
    ))

    render_almirfa_map(height=380)
    st.caption(T(
        "Reference location only. This pin does not represent an installed sensor.",
        "الموقع مرجعي فقط، ولا تمثل هذه العلامة موقع مستشعر تم تركيبه."
    ))

    st.divider()

    st.markdown("### " + T("Development Milestones", "مراحل تطوير المشروع"))

    milestones = pd.DataFrame({
        T("Milestone", "المرحلة"): [
            T("Initial dashboard interface", "واجهة لوحة التحكم الأولية"),
            T("Al Mirfa reference map", "خريطة المرفأ المرجعية"),
            T("FarmGuard interface", "واجهة حارس المزرعة"),
            T("CoastGuard interface", "واجهة حارس الساحل"),
            T("Interactive simulations and conditional alerts", "المحاكاة التفاعلية والتنبيهات المشروطة"),
            T("ESP32 sensor integration", "ربط مستشعرات ESP32"),
            T("Physical prototype validation", "التحقق من النموذج الأولي المادي"),
            T("External user testing", "اختبار المستخدمين الخارجيين")
        ],
        T("Status", "الحالة"): [
            T("Completed", "مكتمل"),
            T("Completed", "مكتمل"),
            T("Completed", "مكتمل"),
            T("Completed", "مكتمل"),
            T("Completed", "مكتمل"),
            T("Awaiting sensor integration", "بانتظار ربط المستشعرات"),
            T("Field validation planned", "التحقق الميداني مخطط له"),
            T("Completed", "مكتمل")
        ]
    })

    st.dataframe(milestones, width="stretch", hide_index=True)

    st.markdown("### " + T("Project Information", "معلومات المشروع"))
    st.write("**" + T("Team", "الفريق") + ":** NXTGEN")
    st.write("**" + T("Project", "المشروع") + ":** Nasma Al-Khayr (نسمة الخير)")
    st.write("**" + T("Track", "المسار") + ":** " + T("Environment", "البيئة"))

    st.markdown(
        "[ " + T("View our GitHub repository", "عرض مستودع المشروع على GitHub") +
        " ](https://github.com/fathimaanzala15-eng/nasma-al-khayr)"
    )


# ==================================================
# 2. FARMGUARD
# ==================================================

elif page == "farmguard":

    module_heading("01", "AGRICULTURAL MONITORING", "الرصد الزراعي", "FarmGuard", "حارس المزرعة", FARM_ICON)

    st.write(T(
        "Monitoring soil electrical conductivity (EC) and moisture.",
        "رصد التوصيل الكهربائي للتربة (EC) ومستوى رطوبتها."
    ))

    st.warning(T(
        "DEMO MODE: All displayed readings are simulated examples, not actual farm measurements.",
        "وضع العرض التجريبي: جميع القراءات المعروضة أمثلة محاكاة وليست قياسات فعلية من مزرعة."
    ))

    st.markdown("### " + T("Sensor Status", "حالة المستشعرات"))

    a, b, c = st.columns(3)

    a.metric(T("Data Source", "مصدر البيانات"), T("Simulated", "محاكاة"))
    b.metric(T("Sensor Connection", "اتصال المستشعر"), T("Offline", "غير متصل"))
    c.metric(T("Calibration", "المعايرة"), T("Pending", "قيد الانتظار"))

    st.divider()

    st.markdown("### " + T("Interactive FarmGuard Simulation", "محاكاة حارس المزرعة التفاعلية"))
    st.caption(T("Adjust simulated inputs. These are not actual field measurements.", "عدّل المدخلات التجريبية. هذه ليست قياسات ميدانية فعلية."))

    f1, f2 = st.columns(2)
    with f1:
        farm_ec_demo = st.number_input(
            T("Demo soil EC (dS/m)", "التوصيل الكهربائي التجريبي للتربة (dS/m)"), 0.0, 20.0,
            float(st.session_state.get("saved_farm_ec", farm_data.iloc[-1]["Soil EC"])), 0.1,
            key="farm_ec_demo",
            on_change=save_simulation_value,
            args=("farm_ec_demo", "saved_farm_ec")
        )
    with f2:
        farm_moisture_demo = st.number_input(
            T("Demo soil moisture (%)", "رطوبة التربة التجريبية (%)"), 0, 100,
            int(st.session_state.get("saved_farm_moisture", farm_data.iloc[-1]["Soil Moisture"])), 1,
            key="farm_moisture_demo",
            on_change=save_simulation_value,
            args=("farm_moisture_demo", "saved_farm_moisture")
        )

    farm_risk = (
        "High" if farm_ec_demo >= 8 else
        "Elevated" if farm_ec_demo >= 4 else "Lower"
    )

    farm_data_demo = farm_data.copy()
    farm_data_demo.loc[farm_data_demo.index[-1], "Soil EC"] = farm_ec_demo
    farm_data_demo.loc[farm_data_demo.index[-1], "Soil Moisture"] = farm_moisture_demo

    r1, r2 = st.columns(2)
    r1.metric(T("Illustrative EC risk", "مستوى مخاطر التوصيل الكهربائي التوضيحي"), farm_risk)
    r2.metric(T("Demo soil moisture", "رطوبة التربة التجريبية"), str(farm_moisture_demo) + "%")

    if farm_risk == "High":
        st.error(T("High illustrative EC alert. Further soil testing is recommended.", "تنبيه: ارتفاع توضيحي في التوصيل الكهربائي. يُوصى بإجراء المزيد من فحوصات التربة."))
    elif farm_risk == "Elevated":
        st.warning(T("Elevated illustrative EC. Verify with a calibrated method.", "ارتفاع توضيحي في التوصيل الكهربائي. يُرجى التحقق باستخدام طريقة معايرة."))
    else:
        st.success(T("No elevated EC alert under the illustrative demo rules.", "لا يوجد تنبيه بارتفاع التوصيل الكهربائي وفقاً لقواعد المحاكاة التوضيحية."))

    if farm_moisture_demo < 20:
        st.warning(T("Low moisture example. Review irrigation conditions.", "مثال على انخفاض الرطوبة. يُرجى مراجعة ظروف الري."))
    elif farm_moisture_demo > 80:
        st.warning(T("High moisture example. Review possible over-irrigation.", "مثال على ارتفاع الرطوبة. يُرجى مراجعة احتمال الإفراط في الري."))

    latest = farm_data_demo.iloc[-1]

    st.markdown("### " + T("Illustrative Sample Readings", "قراءات توضيحية تجريبية"))
    st.caption(T(
        "These example values are for interface demonstration only. They are not measured field data and do not represent actual Al Mirfa soil conditions.",
        "هذه القيم التوضيحية مخصصة لعرض واجهة النظام فقط. وهي ليست بيانات ميدانية مقاسة ولا تمثل ظروف التربة الفعلية في المرفأ."
    ))

    x, y = st.columns(2)

    x.metric(
        T("Soil Electrical Conductivity (EC)", "التوصيل الكهربائي للتربة (EC)"),
        f"{latest['Soil EC']:.2f} dS/m"
    )

    y.metric(
        T("Soil Moisture", "رطوبة التربة"),
        f"{latest['Soil Moisture']}%"
    )

    st.divider()

    st.markdown("### " + T("Example Data Visualisation", "تصور توضيحي للبيانات"))

    chart_data = farm_data_demo.rename(columns={
        "Time": T("Time", "الوقت"),
        "Soil EC": T("Soil EC", "التوصيل الكهربائي للتربة"),
        "Soil Moisture": T("Soil Moisture", "رطوبة التربة")
    })

    col1, col2 = st.columns(2)

    with col1:
        fig_ec = px.line(
            chart_data,
            x=T("Time", "الوقت"),
            y=T("Soil EC", "التوصيل الكهربائي للتربة"),
            markers=True,
            title=T("Soil EC Trend", "اتجاه التوصيل الكهربائي للتربة")
        )
        fig_ec.update_layout(height=320)
        st.plotly_chart(fig_ec, width="stretch")

    with col2:
        fig_moisture = px.line(
            chart_data,
            x=T("Time", "الوقت"),
            y=T("Soil Moisture", "رطوبة التربة"),
            markers=True,
            title=T("Soil Moisture Trend", "اتجاه رطوبة التربة")
        )
        fig_moisture.update_layout(height=320)
        st.plotly_chart(fig_moisture, width="stretch")

    st.markdown("### " + T("Sample Dataset", "مجموعة بيانات تجريبية"))

    st.dataframe(chart_data, width="stretch", hide_index=True)

    st.divider()

    st.markdown("### " + T("Sensor Testing & Calibration", "اختبار المستشعرات ومعايرتها"))

    testing = pd.DataFrame({
        T("Testing Activity", "نشاط الاختبار"): [
            T("EC probe verification", "التحقق من مسبار EC"),
            T("EC calibration with reference standards", "معايرة EC باستخدام محاليل مرجعية"),
            T("Soil moisture sensor verification", "التحقق من مستشعر رطوبة التربة"),
            T("ESP32 data transmission", "نقل البيانات عبر ESP32"),
            T("Actual readings recorded", "تسجيل قراءات فعلية")
        ],
        T("Status", "الحالة"): [
            T("Awaiting hardware", "بانتظار الأجهزة"),
            T("Calibration required", "المعايرة مطلوبة"),
            T("Awaiting hardware", "بانتظار الأجهزة"),
            T("Integration planned", "الربط مخطط له"),
            T("Field readings not yet collected", "لم تُجمع قراءات ميدانية بعد")
        ]
    })

    st.dataframe(testing, width="stretch", hide_index=True)

    st.info(T(
        "Soil moisture alone does not measure salinity. Salinity-risk interpretation requires suitable EC calibration and validation.",
        "رطوبة التربة وحدها لا تقيس الملوحة. يتطلب تفسير مخاطر الملوحة معايرة مناسبة لمستشعر EC والتحقق من النتائج."
    ))


# ==================================================
# 3. COASTGUARD
# ==================================================

elif page == "coastguard":

    module_heading("02", "COASTAL MONITORING", "الرصد الساحلي", "CoastGuard", "حارس الساحل", COAST_ICON)

    st.write(T(
        "Exploring coastal monitoring approaches for the Al Mirfa area.",
        "استكشاف أساليب الرصد الساحلي في منطقة المرفأ."
    ))

    st.warning(T(
        "PROTOTYPE MODE: No live coastal sensor data is connected. Detection capabilities are not yet validated.",
        "وضع النموذج الأولي: لا توجد بيانات مباشرة من مستشعرات ساحلية. لم يتم التحقق من قدرات الكشف بعد."
    ))

    st.markdown("### " + T("Interactive CoastGuard Simulation", "محاكاة حارس الساحل التفاعلية"))
    st.caption(T(
        "Adjust simulated indicators. These are not actual coastal measurements.",
        "عدّل المؤشرات الافتراضية. هذه ليست قياسات ساحلية فعلية."
    ))

    ca, cb = st.columns(2)

    with ca:
        fluorescence_demo = st.slider(
            T("Fluorescence anomaly score", "مؤشر شذوذ التألق"),
            0, 100, 20,
            key="fluorescence_demo",
            on_change=save_simulation_value,
            args=("fluorescence_demo", "saved_fluorescence")
        )

    with cb:
        acoustic_demo = st.slider(
            T("Acoustic activity score", "مؤشر النشاط الصوتي"),
            0, 100, 20,
            key="acoustic_demo",
            on_change=save_simulation_value,
            args=("acoustic_demo", "saved_acoustic")
        )

    REVIEW_THRESHOLD = 60

    c1, c2 = st.columns(2)

    fluorescence_status = (
        T("Review required", "يتطلب المراجعة")
        if fluorescence_demo >= REVIEW_THRESHOLD
        else T("Baseline", "ضمن خط الأساس")
    )

    acoustic_status = (
        T("Review required", "يتطلب المراجعة")
        if acoustic_demo >= REVIEW_THRESHOLD
        else T("Baseline", "ضمن خط الأساس")
    )

    c1.metric(T("Fluorescence indicator", "مؤشر التألق"), fluorescence_status,
              f"{fluorescence_demo}/100")
    c2.metric(T("Acoustic indicator", "مؤشر النشاط الصوتي"), acoustic_status,
              f"{acoustic_demo}/100")

    if fluorescence_demo >= REVIEW_THRESHOLD:
        st.warning(T(
            "Fluorescence review alert: illustrative threshold crossed. Human verification is required.",
            "تنبيه مراجعة التألق: تم تجاوز العتبة التوضيحية. يلزم التحقق البشري."
        ))

    if acoustic_demo >= REVIEW_THRESHOLD:
        st.warning(T(
            "Acoustic review alert: illustrative threshold crossed. Human verification is required.",
            "تنبيه مراجعة النشاط الصوتي: تم تجاوز العتبة التوضيحية. يلزم التحقق البشري."
        ))

    if (fluorescence_demo < REVIEW_THRESHOLD and
            acoustic_demo < REVIEW_THRESHOLD):
        st.success(T(
            "No demo indicator crossed the illustrative review threshold.",
            "لم يتجاوز أي مؤشر تجريبي عتبة المراجعة التوضيحية."
        ))

    st.caption(T(
        "The 60/100 threshold is an illustrative software rule, not a scientifically validated detection threshold.",
        "عتبة 60/100 قاعدة برمجية توضيحية وليست عتبة كشف مثبتة علمياً."
    ))

    coast_chart = pd.DataFrame({
        T("Indicator", "المؤشر"): [
            T("Fluorescence", "التألق"),
            T("Acoustic activity", "النشاط الصوتي")
        ],
        T("Demo score", "النتيجة التجريبية"): [
            fluorescence_demo, acoustic_demo
        ]
    })

    st.bar_chart(coast_chart.set_index(T("Indicator", "المؤشر")))

    st.markdown("### " + T("Monitoring System Status", "حالة نظام الرصد"))

    a, b, c = st.columns(3)

    a.metric(T("Data Source", "مصدر البيانات"), T("No live data", "لا توجد بيانات مباشرة"))
    b.metric(T("Fluorescence", "التألق"), T("Testing pending", "الاختبار قيد الانتظار"))
    c.metric(T("Acoustic", "الصوتيات"), T("Testing pending", "الاختبار قيد الانتظار"))

    st.divider()

    st.markdown("### " + T("1. Fluorescence Anomaly Monitoring", "1. رصد أنماط التألق غير المعتادة"))

    with st.container(border=True):

        st.write(T(
            "Explores changes in fluorescence signals that may indicate unusual material in coastal water.",
            "استكشاف التغيرات في إشارات التألق التي قد تشير إلى وجود مواد غير معتادة في المياه الساحلية."
        ))

        st.info(T(
            "Natural organic matter can also fluoresce. An unusual signal is not proof of an oil spill and requires investigation.",
            "يمكن للمواد العضوية الطبيعية أن تُصدر إشارات تألق أيضاً. ولا تُعد الإشارة غير المعتادة دليلاً قاطعاً على وجود تسرب نفطي، بل تتطلب التحقق."
        ))

        fluorescence = pd.DataFrame({
            T("Testing Activity", "نشاط الاختبار"): [
                T("Establish background baseline", "تحديد خط الأساس الطبيعي"),
                T("Compare UV-on and UV-off observations", "مقارنة الملاحظات عند تشغيل الأشعة فوق البنفسجية وإيقافها"),
                T("Conduct controlled sample tests", "إجراء اختبارات على عينات مضبوطة"),
                T("Check sustained signal changes", "فحص التغيرات المستمرة في الإشارة"),
                T("Arrange human verification", "ترتيب التحقق البشري")
            ],
            T("Status", "الحالة"): [
                T("Baseline study planned", "دراسة خط الأساس مخطط لها"),
                T("Comparison planned", "المقارنة مخطط لها"),
                T("Controlled testing planned", "الاختبار المضبوط مخطط له"),
                T("Monitoring planned", "الرصد مخطط له"),
                T("Human verification required", "التحقق البشري مطلوب")
            ]
        })

        st.dataframe(fluorescence, width="stretch", hide_index=True)

    st.divider()

    st.markdown("### " + T("2. Acoustic Activity Monitoring", "2. رصد النشاط الصوتي"))

    with st.container(border=True):

        st.write(T(
            "Explores unusual boat-related acoustic activity using a suitable sensing setup.",
            "استكشاف النشاط الصوتي غير المعتاد المرتبط بالقوارب باستخدام نظام استشعار مناسب."
        ))

        st.info(T(
            "An unusual acoustic signal does not automatically identify a boat or marine animal. Classification requires suitable recordings and testing.",
            "لا تعني الإشارة الصوتية غير المعتادة تلقائياً تحديد قارب أو حيوان بحري. ويتطلب التصنيف تسجيلات واختبارات مناسبة."
        ))

        acoustic = pd.DataFrame({
            T("Testing Activity", "نشاط الاختبار"): [
                T("Verify sensor setup", "التحقق من إعداد المستشعر"),
                T("Record background environmental sounds", "تسجيل الأصوات البيئية الخلفية"),
                T("Collect controlled boat-noise examples", "جمع عينات مضبوطة من أصوات القوارب"),
                T("Compare acoustic patterns", "مقارنة الأنماط الصوتية"),
                T("Evaluate detection reliability", "تقييم موثوقية الكشف")
            ],
            T("Status", "الحالة"): [
                T("Sensor setup required", "إعداد المستشعر مطلوب"),
                T("Baseline recording planned", "تسجيل خط الأساس مخطط له"),
                T("Sample collection planned", "جمع العينات مخطط له"),
                T("Pattern comparison planned", "مقارنة الأنماط مخطط لها"),
                T("Reliability evaluation required", "تقييم الموثوقية مطلوب")
            ]
        })

        st.dataframe(acoustic, width="stretch", hide_index=True)

    st.divider()

    st.markdown("### " + T("Coastal Observation Log", "سجل الملاحظات الساحلية"))

    st.caption(T(
        "Record actual controlled experiment observations here after testing.",
        "سجّل هنا ملاحظات التجارب الفعلية بعد إجراء الاختبارات."
    ))

    observation_log = pd.DataFrame(columns=[
        T("Date and Time", "التاريخ والوقت"),
        T("Observation Location", "موقع الملاحظة"),
        T("Monitoring Type", "نوع الرصد"),
        T("Observation", "الملاحظة"),
        T("Verification Status", "حالة التحقق")
    ])

    st.dataframe(observation_log, width="stretch", hide_index=True)

    st.warning(T(
        "CoastGuard does not currently provide validated automatic oil-spill detection, boat classification or dugong detection.",
        "لا يوفر حارس الساحل حالياً كشفاً آلياً معتمداً للتسربات النفطية أو تصنيف القوارب أو كشف حيوان الأطوم."
    ))


# ==================================================
# 4. AL DHAFRA & TESTING
# ==================================================

elif page == "testing":

    st.subheader(
        T("Testing & Evidence Centre", "مركز الاختبارات والأدلة")
    )

    st.caption(T(
        "Document prototype testing, measured results and validation evidence.",
        "توثيق اختبارات النموذج الأولي والنتائج المقاسة وأدلة التحقق."
    ))

    # Project reference location
    st.markdown("### " + T(
        "Project Reference Location",
        "الموقع المرجعي للمشروع"
    ))

    render_almirfa_map(height=380)
    st.divider()

    # Local evidence storage
    project_root = Path(__file__).resolve().parent.parent
    testing_dir = project_root / "testing"
    evidence_dir = testing_dir / "evidence"
    log_path = testing_dir / "test_log.csv"

    testing_dir.mkdir(parents=True, exist_ok=True)

    columns = [
        "Test ID",
        "Date",
        "Module",
        "Activity",
        "Location",
        "Conditions / Inputs",
        "Expected Behaviour",
        "Observed Result",
        "Outcome",
        "Tester Role",
        "Tester Feedback",
        "Evidence File",
        "Evidence Consent Confirmed",
        "Recorded At"
    ]

    module_names = {
        "Hardware": "الأجهزة",
        "FarmGuard": "حارس المزرعة",
        "CoastGuard": "حارس الساحل",
        "Dashboard": "لوحة التحكم",
        "External testing": "اختبار خارجي"
    }

    location_names = {
        "University laboratory": "مختبر الجامعة",
        "Prepared soil sample": "عينة تربة مجهزة",
        "Controlled water experiment": "تجربة مياه مضبوطة",
        "Remote online review": "مراجعة عبر الإنترنت",
        "Other": "أخرى"
    }

    role_names = {
        "Team member": "عضو الفريق",
        "External tester": "مختبر خارجي",
        "Academic reviewer": "مراجع أكاديمي",
        "Local stakeholder": "جهة محلية",
        "Other": "أخرى"
    }

    outcome_names = {
        "Not assessed": "لم يتم التقييم",
        "Pass": "ناجح",
        "Partial": "نجاح جزئي",
        "Fail": "غير ناجح"
    }

    # Test entry form
    st.markdown("### " + T(
        "Record a New Test",
        "تسجيل اختبار جديد"
    ))

    st.write(T(
        "Enter the actual conditions and results of a completed experiment.",
        "أدخل الظروف والنتائج الفعلية لتجربة تم تنفيذها."
    ))

    with st.form("evidence_entry_form", clear_on_submit=True):

        col1, col2 = st.columns(2)

        with col1:
            test_date = st.date_input(
                T("Test date", "تاريخ الاختبار"),
                value=datetime.now().date()
            )

            module = st.selectbox(
                T("Module tested", "الوحدة التي تم اختبارها"),
                list(module_names.keys()),
                format_func=lambda x: T(x, module_names[x])
            )

            activity = st.text_input(
                T("Test activity / title", "عنوان الاختبار أو النشاط"),
                placeholder=T(
                    "Example: EC sensor calibration",
                    "مثال: معايرة مستشعر EC"
                )
            )

            location = st.selectbox(
                T("Testing environment", "بيئة الاختبار"),
                list(location_names.keys()),
                format_func=lambda x: T(x, location_names[x])
            )

        with col2:
            tester_role = st.selectbox(
                T("Tester role (no personal names)", "صفة المختبِر (دون أسماء شخصية)"),
                list(role_names.keys()),
                format_func=lambda x: T(x, role_names[x])
            )

            outcome = st.selectbox(
                T("Test outcome", "نتيجة الاختبار"),
                list(outcome_names.keys()),
                format_func=lambda x: T(x, outcome_names[x])
            )

        conditions = st.text_area(
            T("Conditions and inputs", "ظروف الاختبار والمدخلات"),
            placeholder=T(
                "Describe the actual test conditions and input values.",
                "صف ظروف الاختبار الفعلية وقيم المدخلات."
            )
        )

        expected = st.text_area(
            T("Expected behaviour", "السلوك المتوقع"),
            placeholder=T(
                "What did you expect the prototype to do?",
                "ما النتيجة التي توقعت ظهورها من النموذج الأولي؟"
            )
        )

        observed = st.text_area(
            T("Observed result", "النتيجة الفعلية"),
            placeholder=T(
                "Record what actually happened, including errors.",
                "سجّل ما حدث فعلياً، بما في ذلك الأخطاء."
            )
        )
        tester_feedback = st.text_area(
            T("Tester feedback", "ملاحظات المختبِر"),
            placeholder=T(
                "What did the tester find useful, confusing, inaccurate, or in need of improvement?",
                "ما الذي وجده المختبِر مفيداً أو غير واضح أو غير دقيق أو يحتاج إلى تحسين؟"
            )
        )

        evidence = st.file_uploader(
            T("Attach evidence (optional)", "إرفاق دليل (اختياري)"),
            type=["png", "jpg", "jpeg", "pdf", "mp4"],
            help=T(
                "Accepted: images, PDF reports and MP4 videos.",
                "الملفات المقبولة: الصور وتقارير PDF ومقاطع MP4."
            )
        )

        consent = st.checkbox(
            T(
                "I have permission to store and share this evidence. Any identifiable people have consented.",
                "لدي إذن بحفظ هذه الأدلة ومشاركتها، وقد وافق الأشخاص الذين يمكن التعرف عليهم على ذلك."
            )
        )

        submitted = st.form_submit_button(
            T("Save Test Record", "حفظ سجل الاختبار"),
            width="stretch"
        )

    if submitted:

        if not activity.strip():
            st.error(T(
                "Please enter a test title.",
                "يرجى إدخال عنوان الاختبار."
            ))

        elif not observed.strip():
            st.error(T(
                "Please record the observed result.",
                "يرجى تسجيل النتيجة الفعلية."
            ))

        elif evidence is not None and not consent:
            st.error(T(
                "Please confirm permission before storing uploaded evidence.",
                "يرجى تأكيد الإذن قبل حفظ الأدلة المرفقة."
            ))

        else:

            timestamp = datetime.now()

            test_id = (
                "NK-"
                + test_date.strftime("%Y%m%d")
                + "-"
                + timestamp.strftime("%H%M%S")
            )

            evidence_filename = ""

            if evidence is not None:

                evidence_dir.mkdir(parents=True, exist_ok=True)

                original = Path(evidence.name)
                safe_stem = "".join(
                    c for c in original.stem
                    if c.isalnum() or c in ("-", "_")
                )[:55] or "evidence"

                evidence_filename = (
                    test_id + "_" + safe_stem + original.suffix.lower()
                )

                evidence_path = evidence_dir / evidence_filename
                evidence_path.write_bytes(evidence.getvalue())

            row = {
                "Test ID": test_id,
                "Date": test_date.isoformat(),
                "Module": module,
                "Activity": activity.strip(),
                "Location": location,
                "Conditions / Inputs": conditions.strip(),
                "Expected Behaviour": expected.strip(),
                "Observed Result": observed.strip(),
                "Outcome": outcome,
                "Tester Role": tester_role,
                "Tester Feedback": tester_feedback.strip(),
                "Evidence File": evidence_filename,
                "Evidence Consent Confirmed": (
                    "Yes" if evidence is not None and consent else "Not applicable"
                ),
                "Recorded At": timestamp.isoformat(timespec="seconds")
            }

            if log_path.exists():
                existing = pd.read_csv(log_path)
            else:
                existing = pd.DataFrame(columns=columns)

            updated = pd.concat(
                [existing, pd.DataFrame([row])],
                ignore_index=True
            )

            updated.to_csv(
                log_path,
                index=False,
                encoding="utf-8-sig"
            )

            st.success(
                T(
                    f"Test record {test_id} saved successfully.",
                    f"تم حفظ سجل الاختبار {test_id} بنجاح."
                )
            )

            st.rerun()

    st.divider()

    # Display saved records
    st.markdown("### " + T(
        "Testing Performance",
        "ملخص الاختبارات"
    ))

    if log_path.exists():
        records = pd.read_csv(log_path)
        for column in columns:
            if column not in records.columns:
                records[column] = ""
    else:
        records = pd.DataFrame(columns=columns)

    total = len(records)

    if total:
        passed = int((records["Outcome"] == "Pass").sum())
        partial = int((records["Outcome"] == "Partial").sum())
        failed = int((records["Outcome"] == "Fail").sum())
        pending = int((records["Outcome"] == "Not assessed").sum())
    else:
        passed = partial = failed = pending = 0

    c1, c2, c3, c4 = st.columns(4)

    c1.metric(T("Total tests", "إجمالي الاختبارات"), total)
    c2.metric(T("Passed", "ناجح"), passed)
    c3.metric(T("Partial", "نجاح جزئي"), partial)
    c4.metric(T("Failed", "غير ناجح"), failed)

    st.caption(T(
        f"Not assessed yet: {pending}",
        f"لم يتم تقييمها بعد: {pending}"
    ))

    st.markdown("### " + T(
        "Recorded Test History",
        "سجل الاختبارات المسجلة"
    ))

    if records.empty:

        st.info(T(
            "No test records have been saved yet. Add your first record after conducting an actual test.",
            "لم يتم حفظ أي سجلات اختبارات بعد. أضف أول سجل بعد إجراء اختبار فعلي."
        ))

    else:

        display_columns = [
            "Test ID", "Date", "Module",
            "Activity", "Outcome", "Tester Role"
        ]

        display_records = records[display_columns].copy()

        if is_arabic:
            display_records = display_records.rename(columns={
                "Test ID": "رقم الاختبار",
                "Date": "التاريخ",
                "Module": "الوحدة",
                "Activity": "النشاط",
                "Outcome": "النتيجة",
                "Tester Role": "صفة المختبِر"
            })

            display_records["النتيجة"] = display_records[
                "النتيجة"
            ].map(outcome_names)

            display_records["الوحدة"] = display_records[
                "الوحدة"
            ].map(module_names)

            display_records["صفة المختبِر"] = display_records[
                "صفة المختبِر"
            ].map(role_names)

        st.dataframe(
            display_records,
            width="stretch",
            hide_index=True
        )

        csv_data = records.to_csv(
            index=False
        ).encode("utf-8-sig")

        st.download_button(
            T("Download testing log (CSV)", "تنزيل سجل الاختبارات (CSV)"),
            data=csv_data,
            file_name="nasma_test_log.csv",
            mime="text/csv",
            width="stretch"
        )

        attached = records[
            records["Evidence File"].fillna("").astype(str).str.len() > 0
        ]

        st.caption(T(
            f"Evidence files attached: {len(attached)}",
            f"ملفات الأدلة المرفقة: {len(attached)}"
        ))

    st.divider()

    st.info(T(
        "Evidence is stored in the project's testing/evidence folder. "
        "Do not upload personal data without consent. Keep all measurements "
        "and outcomes faithful to the actual experiments.",
        "يتم حفظ الأدلة في مجلد testing/evidence داخل المشروع. "
        "لا ترفع بيانات شخصية دون موافقة. يجب أن تعكس جميع القياسات "
        "والنتائج التجارب الفعلية."
    ))



elif page == "research":

    st.subheader(
        T("About Nasma Al-Khayr", "حول نسمة الخير")
    )

    st.caption(T(
        "Research background, existing approaches and proposed differentiation.",
        "الخلفية البحثية والأساليب الحالية وأوجه التميز المقترحة."
    ))

    st.markdown("### " + T(
        "Project Overview",
        "نبذة عن المشروع"
    ))

    st.write(T(
        "Nasma Al-Khayr is a developing environmental monitoring prototype "
        "focused on agricultural and coastal monitoring in Al Dhafra Region, "
        "particularly the Al Mirfa area.",
        "نسمة الخير هو نموذج أولي قيد التطوير للرصد البيئي، يركز على "
        "الرصد الزراعي والساحلي في منطقة الظفرة، وخاصة منطقة المرفأ."
    ))

    st.write(T(
        "The platform brings two proposed monitoring modules together "
        "under one bilingual interface.",
        "تجمع المنصة وحدتي رصد مقترحتين ضمن واجهة واحدة ثنائية اللغة."
    ))

    col1, col2 = st.columns(2)

    with col1:
        with st.container(border=True):
            st.markdown("#### " + T(
                "FarmGuard",
                "حارس المزرعة"
            ))
            st.write(T(
                "Explores soil electrical conductivity (EC) and moisture "
                "monitoring to identify potential salinity-related risks.",
                "يستكشف رصد التوصيل الكهربائي للتربة (EC) ورطوبتها "
                "للتعرف على المخاطر المحتملة المرتبطة بالملوحة."
            ))

    with col2:
        with st.container(border=True):
            st.markdown("#### " + T(
                "CoastGuard",
                "حارس الساحل"
            ))
            st.write(T(
                "Explores fluorescence anomalies and unusual boat-related "
                "acoustic activity as potential coastal monitoring indicators.",
                "يستكشف أنماط التألق غير المعتادة والنشاط الصوتي غير "
                "المألوف المرتبط بالقوارب كمؤشرات محتملة للرصد الساحلي."
            ))

    st.divider()

    st.markdown("### " + T(
        "Existing Solutions & Research",
        "الحلول الحالية والأبحاث"
    ))

    st.write(T(
        "Existing research and environmental programmes already demonstrate "
        "that soil and marine monitoring technologies are in use. "
        "Nasma Al-Khayr builds its proposal with these approaches in mind.",
        "تُظهر الأبحاث والبرامج البيئية القائمة استخدام تقنيات رصد "
        "التربة والبيئة البحرية بالفعل. ويطوّر مشروع نسمة الخير "
        "مقترحه مع مراعاة هذه الأساليب."
    ))

    # Existing agricultural approaches
    with st.container(border=True):

        st.markdown("#### " + T(
            "01 / Agricultural soil sensing",
            "01 / استشعار التربة الزراعية"
        ))

        st.write(T(
            "Research by McCann, Fraj and Dakheel evaluated Decagon 5TE "
            "sensors at the International Centre for Biosaline Agriculture "
            "in Dubai. The sensors measured soil water content, bulk "
            "electrical conductivity and temperature under different "
            "soil moisture and salinity conditions.",
            "قيّم بحث ماكان وفراج ودخيل مستشعرات Decagon 5TE في "
            "المركز الدولي للزراعة الملحية في دبي. وقاست المستشعرات "
            "محتوى الماء في التربة والتوصيل الكهربائي الكلي ودرجة "
            "الحرارة في ظروف مختلفة من الرطوبة والملوحة."
        ))

        st.info(T(
            "Relevance: Soil EC and moisture sensing are established "
            "approaches. Appropriate calibration is essential.",
            "الأهمية: يُعد رصد EC ورطوبة التربة من الأساليب المعروفة، "
            "وتُعد المعايرة المناسبة أمراً أساسياً."
        ))

        st.markdown(
            "[Read the agricultural sensor research](https://ishs.org/ishs-article/1054_17/)"
        )

    with st.container(border=True):

        st.markdown("#### " + T(
            "02 / Abu Dhabi marine monitoring",
            "02 / الرصد البحري في أبوظبي"
        ))

        st.write(T(
            "The Environment Agency – Abu Dhabi operates marine water "
            "quality monitoring programmes. Its 2025 Annual Report "
            "describes 11 marine water-quality buoys monitoring 15 "
            "water-quality parameters, alongside wave-monitoring "
            "infrastructure and data systems.",
            "تدير هيئة البيئة – أبوظبي برامج لرصد جودة المياه البحرية. "
            "ويذكر تقريرها السنوي لعام 2025 وجود 11 عوامة لرصد جودة "
            "المياه البحرية تقيس 15 مؤشراً لجودة المياه، إلى جانب "
            "بنية تحتية لرصد الأمواج وأنظمة للبيانات."
        ))

        st.info(T(
            "Relevance: Marine monitoring infrastructure already exists "
            "in Abu Dhabi. Nasma Al-Khayr is not proposed as a replacement "
            "for EAD's established programme.",
            "الأهمية: توجد بالفعل بنية تحتية للرصد البحري في أبوظبي. "
            "ولا يُطرح مشروع نسمة الخير بديلاً عن برنامج هيئة البيئة القائم."
        ))

        st.markdown(
            "[Read EAD Annual Report 2025](https://www.ead.gov.ae/-/media/Project/EAD/EAD/English-EAD-Annual-Report-2025.pdf)"
        )

    with st.container(border=True):

        st.markdown("#### " + T(
            "03 / Public marine environmental data",
            "03 / بيانات البيئة البحرية العامة"
        ))

        st.write(T(
            "EAD's Environmental Data Platform publishes marine water "
            "quality information, sampling-site records and environmental "
            "monitoring datasets for Abu Dhabi's coastal zone.",
            "تنشر منصة البيانات البيئية التابعة لهيئة البيئة معلومات "
            "عن جودة المياه البحرية وسجلات مواقع أخذ العينات وبيانات "
            "الرصد البيئي للمناطق الساحلية في أبوظبي."
        ))

        st.markdown(
            "[Explore EAD Marine Water Quality Data](https://edp.ead.ae/map/Catalogue/MWQ)"
        )

    st.divider()

    st.markdown("### " + T(
        "Proposed Differentiation",
        "أوجه التميز المقترحة"
    ))

    st.write(T(
        "Our proposed contribution is the combination and local "
        "application of these monitoring workflows, rather than "
        "claiming that the underlying sensing technologies are new.",
        "تتمثل المساهمة المقترحة في الجمع بين مسارات الرصد هذه "
        "وتطبيقها محلياً، وليس الادعاء بأن تقنيات الاستشعار "
        "الأساسية جديدة."
    ))

    differentiation = pd.DataFrame({
        T("Dimension", "الجانب"): [
            T("Monitoring scope", "نطاق الرصد"),
            T("Geographic focus", "النطاق الجغرافي"),
            T("User interface", "واجهة المستخدم"),
            T("Validation workflow", "مسار التحقق"),
            T("Development approach", "منهج التطوير")
        ],
        T("Nasma Al-Khayr proposal", "مقترح نسمة الخير"): [
            T("Agricultural and coastal modules in one platform",
              "وحدتان زراعية وساحلية ضمن منصة واحدة"),
            T("Al Dhafra, initially focused on Al Mirfa",
              "منطقة الظفرة، مع التركيز الأولي على المرفأ"),
            T("English and Arabic interface",
              "واجهة باللغتين العربية والإنجليزية"),
            T("Experimental observations and human verification",
              "ملاحظات تجريبية وتحقق بشري"),
            T("Modular student-built prototype",
              "نموذج أولي طلابي قابل للتطوير بشكل وحدات")
        ]
    })

    st.dataframe(
        differentiation,
        width="stretch",
        hide_index=True
    )

    st.divider()

    st.markdown("### " + T(
        "Current Development Status",
        "حالة التطوير الحالية"
    ))

    st.warning(T(
        "The current application demonstrates developed software "
        "interfaces. Live sensor integration, field validation and "
        "confirmed environmental detection performance remain pending.",
        "يعرض التطبيق حالياً واجهات برمجية تم تطويرها. ولا يزال "
        "ربط المستشعرات المباشر والتحقق الميداني وتأكيد أداء الكشف "
        "البيئي قيد التنفيذ."
    ))

    st.markdown("### " + T(
        "Research Sources",
        "المصادر البحثية"
    ))

    st.markdown("""
    1. [McCann, Fraj & Dakheel – Evaluation of the Decagon 5TE Sensor](https://ishs.org/ishs-article/1054_17/)

    2. [Environment Agency – Abu Dhabi Annual Report 2025](https://www.ead.gov.ae/-/media/Project/EAD/EAD/English-EAD-Annual-Report-2025.pdf)

    3. [EAD Environmental Data Platform – Marine Water Quality](https://edp.ead.ae/map/Catalogue/MWQ)
    """)

    st.caption(T(
        "Sources describe existing approaches. They do not establish "
        "that Nasma Al-Khayr has been field-tested or proven superior.",
        "توضح المصادر الأساليب القائمة، ولا تثبت أن نسمة الخير "
        "خضع لاختبارات ميدانية أو أنه يتفوق على الأنظمة الحالية."
    ))



elif page == "sustainability":

    st.subheader(
        T("Sustainability & Cost", "الاستدامة والتكلفة")
    )

    st.caption(T(
        "Prototype budget, resource planning, maintenance and future deployment.",
        "ميزانية النموذج الأولي وتخطيط الموارد والصيانة والنشر المستقبلي."
    ))

    st.info(T(
        "This page records actual project costs and current plans. "
        "Unverified savings, operating life and deployment performance are not claimed.",
        "تسجل هذه الصفحة التكاليف الفعلية وخطط المشروع الحالية. "
        "ولا يتم الادعاء بتحقيق وفورات أو عمر تشغيلي أو أداء نشر غير مثبت."
    ))

    # Local cost register
    project_root = Path(__file__).resolve().parent.parent
    documentation_dir = project_root / "documentation"
    cost_path = documentation_dir / "component_costs.csv"

    documentation_dir.mkdir(parents=True, exist_ok=True)

    cost_columns = [
        "Date",
        "Component",
        "Module",
        "Quantity",
        "Unit Cost (AED)",
        "Line Total (AED)",
        "Acquisition Status",
        "Supplier / Source",
        "Notes"
    ]

    if cost_path.exists():
        costs = pd.read_csv(cost_path)
    else:
        costs = pd.DataFrame(columns=cost_columns)

    if not costs.empty:
        costs["Line Total (AED)"] = pd.to_numeric(
            costs["Line Total (AED)"], errors="coerce"
        ).fillna(0)
        costs["Unit Cost (AED)"] = pd.to_numeric(
            costs["Unit Cost (AED)"], errors="coerce"
        ).fillna(0)
        costs["Quantity"] = pd.to_numeric(
            costs["Quantity"], errors="coerce"
        ).fillna(0)

    st.markdown("### " + T(
        "Project Budget",
        "ميزانية المشروع"
    ))

    budget = st.number_input(
        T("Set the total team budget (AED)", "حدد ميزانية الفريق (درهم)"),
        min_value=100.0,
        max_value=200.0,
        value=200.0,
        step=10.0
    )

    purchased_total = 0.0
    planned_total = 0.0

    if not costs.empty:
        purchased_total = float(
            costs.loc[
                costs["Acquisition Status"] == "Purchased",
                "Line Total (AED)"
            ].sum()
        )

        planned_total = float(
            costs.loc[
                costs["Acquisition Status"] == "Planned purchase",
                "Line Total (AED)"
            ].sum()
        )

    committed_total = purchased_total + planned_total
    remaining = budget - committed_total

    c1, c2, c3 = st.columns(3)

    c1.metric(
        T("Purchased", "تم شراؤه"),
        f"AED {purchased_total:.2f}"
    )

    c2.metric(
        T("Planned purchases", "مشتريات مخطط لها"),
        f"AED {planned_total:.2f}"
    )

    c3.metric(
        T("Budget remaining", "الميزانية المتبقية"),
        f"AED {remaining:.2f}"
    )

    if remaining < 0:
        st.error(T(
            "The planned and purchased costs exceed the selected budget.",
            "تتجاوز التكاليف المخطط لها والمشتراة الميزانية المحددة."
        ))

    st.divider()

    # Add actual cost entries
    st.markdown("### " + T(
        "Component & Expense Register",
        "سجل المكونات والمصروفات"
    ))

    st.write(T(
        "Record each component using its actual purchase price or a clearly identified quotation.",
        "سجّل كل مكون باستخدام سعر الشراء الفعلي أو عرض سعر محدد بوضوح."
    ))

    module_options = {
        "Shared hardware": "الأجهزة المشتركة",
        "FarmGuard": "حارس المزرعة",
        "CoastGuard": "حارس الساحل",
        "Dashboard": "لوحة التحكم",
        "Other": "أخرى"
    }

    status_options = {
        "Purchased": "تم شراؤه",
        "Planned purchase": "مخطط للشراء",
        "Borrowed / university": "مستعار / من الجامعة",
        "Already owned": "متوفر لدينا"
    }

    with st.form("component_cost_form", clear_on_submit=True):

        component = st.text_input(
            T("Component name", "اسم المكون"),
            placeholder=T("Example: ESP32 board", "مثال: لوحة ESP32")
        )

        col1, col2 = st.columns(2)

        with col1:
            module_name = st.selectbox(
                T("Project module", "وحدة المشروع"),
                list(module_options.keys()),
                format_func=lambda x: T(x, module_options[x])
            )

            quantity = st.number_input(
                T("Quantity", "الكمية"),
                min_value=1,
                max_value=100,
                value=1,
                step=1
            )

            unit_cost = st.number_input(
                T("Unit cost (AED)", "تكلفة الوحدة (درهم)"),
                min_value=0.0,
                value=0.0,
                step=1.0
            )

        with col2:
            acquisition_status = st.selectbox(
                T("Acquisition status", "حالة التوفير"),
                list(status_options.keys()),
                format_func=lambda x: T(x, status_options[x])
            )

            supplier = st.text_input(
                T("Supplier / source", "المورد / المصدر"),
                placeholder=T(
                    "Shop, university or quotation source",
                    "المتجر أو الجامعة أو مصدر عرض السعر"
                )
            )

            notes = st.text_input(
                T("Notes", "ملاحظات")
            )

        save_cost = st.form_submit_button(
            T("Save cost entry", "حفظ التكلفة"),
            width="stretch"
        )

    if save_cost:

        if not component.strip():
            st.error(T(
                "Enter a component name.",
                "أدخل اسم المكون."
            ))

        else:
            from datetime import datetime

            line_total = float(quantity) * float(unit_cost)

            new_cost = {
                "Date": datetime.now().date().isoformat(),
                "Component": component.strip(),
                "Module": module_name,
                "Quantity": int(quantity),
                "Unit Cost (AED)": float(unit_cost),
                "Line Total (AED)": line_total,
                "Acquisition Status": acquisition_status,
                "Supplier / Source": supplier.strip(),
                "Notes": notes.strip()
            }

            updated_costs = pd.concat(
                [costs, pd.DataFrame([new_cost])],
                ignore_index=True
            )

            updated_costs.to_csv(
                cost_path,
                index=False,
                encoding="utf-8-sig"
            )

            st.success(T(
                "Cost entry saved successfully.",
                "تم حفظ سجل التكلفة بنجاح."
            ))

            st.rerun()

    st.markdown("### " + T(
        "Recorded Components",
        "المكونات المسجلة"
    ))

    if costs.empty:
        st.info(T(
            "No component costs recorded yet. Add entries after checking actual prices and laboratory availability.",
            "لم يتم تسجيل تكاليف المكونات بعد. أضف السجلات بعد التحقق من الأسعار الفعلية والمكونات المتاحة في المختبر."
        ))
    else:
        st.dataframe(
            costs,
            width="stretch",
            hide_index=True
        )

        st.download_button(
            T("Download cost register (CSV)", "تنزيل سجل التكاليف (CSV)"),
            data=costs.to_csv(index=False).encode("utf-8-sig"),
            file_name="nasma_component_costs.csv",
            mime="text/csv",
            width="stretch"
        )

    st.divider()

    # Maintenance plan
    st.markdown("### " + T(
        "Maintenance & Resource Management",
        "الصيانة وإدارة الموارد"
    ))

    maintenance = pd.DataFrame({
        T("Area", "المجال"): [
            T("Soil sensor", "مستشعر التربة"),
            T("Optical sensor", "المستشعر الضوئي"),
            T("Electrical connections", "التوصيلات الكهربائية"),
            T("Battery and power", "البطارية والطاقة"),
            T("Data quality", "جودة البيانات")
        ],
        T("Planned maintenance", "الصيانة المخططة"): [
            T("Inspect and recalibrate as required", "الفحص وإعادة المعايرة عند الحاجة"),
            T("Clean optical window and check filter", "تنظيف النافذة الضوئية وفحص المرشح"),
            T("Inspect wiring and corrosion", "فحص الأسلاك والتآكل"),
            T("Measure power consumption before deployment", "قياس استهلاك الطاقة قبل النشر"),
            T("Check missing or invalid readings", "فحص القراءات المفقودة أو غير الصالحة")
        ],
        T("Current status", "الحالة الحالية"): [
            T("Planned", "مخطط"),
            T("Planned", "مخطط"),
            T("Planned", "مخطط"),
            T("Not measured", "لم يتم القياس"),
            T("In development", "قيد التطوير")
        ]
    })

    st.dataframe(
        maintenance,
        width="stretch",
        hide_index=True
    )

    st.divider()

    # Sustainability and deployment
    st.markdown("### " + T(
        "Future Deployment Considerations",
        "اعتبارات النشر المستقبلي"
    ))

    deployment = [
        (
            "Modular construction",
            "تصميم قابل للتقسيم",
            "Use replaceable sensing modules so individual parts can be serviced.",
            "استخدام وحدات استشعار قابلة للاستبدال لتسهيل صيانة الأجزاء."
        ),
        (
            "Power planning",
            "تخطيط الطاقة",
            "Measure real power consumption before selecting a battery or solar system.",
            "قياس استهلاك الطاقة الفعلي قبل اختيار البطارية أو النظام الشمسي."
        ),
        (
            "Environmental protection",
            "الحماية البيئية",
            "Assess enclosure sealing, corrosion and marine biofouling before coastal deployment.",
            "تقييم إحكام الغلاف والتآكل والتراكم الحيوي قبل النشر الساحلي."
        ),
        (
            "Permissions",
            "التصاريح",
            "Obtain relevant permissions and radio approvals before any field deployment.",
            "الحصول على التصاريح والموافقات اللازمة قبل أي نشر ميداني."
        ),
        (
            "Local validation",
            "التحقق المحلي",
            "Seek feedback from relevant Al Dhafra stakeholders before planning a pilot.",
            "طلب ملاحظات الجهات المعنية في الظفرة قبل التخطيط لتجربة ميدانية."
        )
    ]

    for en_title, ar_title, en_body, ar_body in deployment:
        with st.expander(T(en_title, ar_title)):
            st.write(T(en_body, ar_body))

    st.divider()

    st.markdown("### " + T(
        "Impact Measurements to Collect",
        "مؤشرات الأثر المطلوب قياسها"
    ))

    impact = pd.DataFrame({
        T("Indicator", "المؤشر"): [
            T("Prototype unit cost", "تكلفة الوحدة الأولية"),
            T("Power consumption (mA)", "استهلاك الطاقة (mA)"),
            T("Operating duration", "مدة التشغيل"),
            T("Sensor calibration error", "خطأ معايرة المستشعر"),
            T("Data availability", "توفر البيانات"),
            T("Water use in a future farm pilot", "استهلاك المياه في تجربة زراعية مستقبلية")
        ],
        T("Measurement status", "حالة القياس"): [
            T("To be recorded", "بانتظار التسجيل"),
            T("Not measured", "لم يتم القياس"),
            T("Not measured", "لم يتم القياس"),
            T("Not measured", "لم يتم القياس"),
            T("Not measured", "لم يتم القياس"),
            T("Future field evaluation", "تقييم ميداني مستقبلي")
        ]
    })

    st.dataframe(
        impact,
        width="stretch",
        hide_index=True
    )

    st.info(T(
        "The current project is a prototype. Long-term autonomy, water savings, deployment cost and environmental impact must be measured before making performance claims.",
        "المشروع حالياً نموذج أولي. يجب قياس الاستقلالية التشغيلية طويلة الأمد وتوفير المياه وتكلفة النشر والأثر البيئي قبل تقديم أي ادعاءات عن الأداء."
    ))

# ---------------- FOOTER ----------------

st.divider()

st.caption(
    T(
        "NXTGEN | Nasma Al-Khayr | Tatweer Hackathon Edition 2",
        "NXTGEN | نسمة الخير | تحدي تطوير للابتكار - النسخة الثانية"
    )
)

