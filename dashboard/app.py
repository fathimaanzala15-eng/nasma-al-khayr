import html
import math
import pandas as pd
import plotly.graph_objects as go
import plotly.io as pio
import streamlit as st
from supabase import create_client
from pathlib import Path

# --------------------------------------------------
# NASMA AL-KHAYR | نسمة الخير
# NXTGEN - Environmental Monitoring Platform
# Bilingual prototype dashboard (HTML reference look)
# --------------------------------------------------

st.set_page_config(
    page_title="Nasma Al-Khayr | نسمة الخير",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded",
)
LOGO_PATH = Path(__file__).resolve().parent.parent / "assets" / "NASMA_AL_KHAYR.png"

if LOGO_PATH.exists():
    st.sidebar.image(str(LOGO_PATH), width=150)
# ---------------- SUPABASE CONNECTION ----------------


@st.cache_resource
def get_supabase_client():
    return create_client(
        st.secrets["supabase"]["url"],
        st.secrets["supabase"]["key"],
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


try:
    active_alerts = get_active_alerts()
except Exception as e:
    active_alerts = []
    st.sidebar.warning("Alerts unavailable: " + str(e))
# ---------------- LANGUAGE & SESSION STATE ----------------

if "lang" not in st.session_state:
    st.session_state.lang = "en"

if "active_page" not in st.session_state:
    st.session_state.active_page = "overview"

if "sim_uv" not in st.session_state:
    st.session_state.sim_uv = 12.4

if "sim_ec" not in st.session_state:
    st.session_state.sim_ec = 2.8

if "sim_moist" not in st.session_state:
    st.session_state.sim_moist = 31

if "sim_boat" not in st.session_state:
    st.session_state.sim_boat = False

if "sim_oil" not in st.session_state:
    st.session_state.sim_oil = False

if "sim_valve" not in st.session_state:
    st.session_state.sim_valve = False

if "test_records" not in st.session_state:
    st.session_state.test_records = []

is_arabic = st.session_state.lang == "ar"
direction = "rtl" if is_arabic else "ltr"
text_align = "right" if is_arabic else "left"


def T(en: str, ar: str) -> str:
    return ar if is_arabic else en


def run_scenario(scenario: str):
    if scenario == "oil":
        st.session_state.sim_uv = 34.8
        st.session_state.sim_oil = True
        st.session_state.saved_fluorescence = 87
        st.toast(T(
            "Simulated fluorescence anomaly flagged. Ranger confirmation required.",
            "تم رصد شذوذ محاكى في التألق. يلزم تأكيد المراقب."
        ))
    elif scenario == "salt":
        st.session_state.sim_ec = 5.6
        st.session_state.sim_valve = True
        st.session_state.saved_farm_ec = 5.6
        st.toast(T(
            "Simulated soil salinity above trigger. Valve request previewed.",
            "ملوحة التربة المحاكاة أعلى من العتبة. تمت معاينة طلب الصمام."
        ))
    elif scenario == "boat":
        st.session_state.sim_boat = True
        st.session_state.saved_acoustic = 78
        st.toast(T(
            "Simulated engine-like underwater noise event.",
            "حدث ضجيج محاكى تحت الماء يشبه صوت المحركات."
        ))


def reset_sim():
    st.session_state.sim_uv = 12.4
    st.session_state.sim_ec = 2.8
    st.session_state.sim_moist = 31
    st.session_state.sim_boat = False
    st.session_state.sim_oil = False
    st.session_state.sim_valve = False
    st.session_state.saved_farm_ec = None
    st.session_state.saved_farm_moisture = None
    st.session_state.saved_fluorescence = None
    st.session_state.saved_acoustic = None
    st.toast(T("Simulator readings reset.", "تمت إعادة ضبط قراءات المحاكي."))


def sync_from_farm_sliders():
    st.session_state.sim_ec = float(st.session_state.salt_slider)
    st.session_state.sim_moist = int(st.session_state.moist_slider)
    st.session_state.sim_valve = st.session_state.sim_ec >= 4.0
    st.session_state.saved_farm_ec = st.session_state.sim_ec
    st.session_state.saved_farm_moisture = st.session_state.sim_moist


# ---------------- CONSTANTS & DATA ----------------

AL_MIRFA_LAT = 24.09616
AL_MIRFA_LON = 53.48707

farm_trend_df = pd.DataFrame({
    "Time": ["08:00", "09:00", "10:00", "11:00", "12:00", "13:00"],
    "Fluorescence (a.u.)": [11.8, 12.1, 12.0, 14.5, 13.4, 12.4],
    "Soil EC (dS/m)": [2.4, 2.6, 2.8, 3.1, 3.0, 2.8],
    "Soil Moisture (%)": [34, 33, 32, 30, 31, 31],
})

# ---------------- GLOBAL STYLES (HTML REFERENCE) ----------------

st.markdown(f"""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700&family=Manrope:wght@500;600;700;800&display=swap');

:root {{
    --bg: #f3f0e6;
    --side: #e8eee5;
    --panel: #fffdf7;
    --panel2: #edf5f1;
    --line: #d6e2dc;
    --text: #203b3b;
    --muted: #6f8581;
    --green: #398b70;
    --green2: #28765f;
    --gold: #b58b4b;
    --red: #c85f5f;
    --blue: #78b8d2;
    --shadow: 0 10px 28px rgba(55, 91, 85, 0.09);
}}

html, body, .stApp, [data-testid="stAppViewContainer"] {{
    font-family: "DM Sans", sans-serif !important;
    background:
        radial-gradient(ellipse at 78% -10%, rgba(150, 205, 218, 0.30), transparent 42%),
        linear-gradient(135deg, #f4f1e7 0%, #eef5f2 55%, #e8f2f4 100%) !important;
    color: var(--text) !important;
    direction: {direction};
}}

[data-testid="stMain"], [data-testid="stMainBlockContainer"] {{
    background: transparent !important;
}}

.block-container {{
    max-width: 1420px !important;
    padding-top: 2rem !important;
    padding-bottom: 3rem !important;
}}
header[data-testid="stHeader"] {{
    height: 0 !important;
    min-height: 0 !important;
    background: transparent !important;
    border: none !important;
    box-shadow: none !important;
}}

[data-testid="stDecoration"] {{
    display: none !important;
}}
/* Sidebar matching HTML */
[data-testid="stSidebar"] {{
    background: #e9e4d8 !important;
    border-right: 1px solid var(--line) !important;
    direction: {direction};
}}

[data-testid="stSidebar"] > div:first-child {{
    padding-top: 1.1rem;
}}

.nk-brand {{
    display: flex;
    gap: 12px;
    align-items: center;
    padding: 4px 6px 18px;
    margin-bottom: 14px;
    border-bottom: 1px solid var(--line);
}}

.nk-logo {{
    height: 42px;
    width: 42px;
    border-radius: 14px;
    background: linear-gradient(145deg, #a9d6df, #78ad9a);
    display: grid;
    place-items: center;
    color: #234943;
    font: 700 24px Georgia, serif;
    box-shadow: 0 8px 20px rgba(86, 147, 137, 0.18);
    flex-shrink: 0;
}}

.nk-brand-title {{
    font: 800 13px "Manrope", sans-serif;
    letter-spacing: 0.04em;
    color: #244642;
    line-height: 1.2;
}}

.nk-brand-sub {{
    display: block;
    color: var(--muted);
    font-size: 11px;
    margin-top: 3px;
}}

.nk-side-label {{
    color: #78918a;
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.15em;
    text-transform: uppercase;
    margin: 16px 6px 8px;
    text-align: {text_align};
}}

.nk-status-box {{
    padding: 13px;
    border: 1px solid var(--line);
    border-radius: 13px;
    background: #f7faf5;
    margin-top: 12px;
}}

.nk-status-box small {{
    color: var(--muted);
    font-size: 10px;
    font-weight: 700;
    letter-spacing: 0.06em;
}}

.nk-status-line {{
    display: flex;
    align-items: center;
    gap: 8px;
    margin-top: 8px;
    font-size: 11.5px;
    color: var(--text);
}}

.nk-dot {{
    height: 7px;
    width: 7px;
    border-radius: 50%;
    background: #398b70;
    display: inline-block;
    flex-shrink: 0;
}}

.nk-dot.amber {{
    background: #b58b4b;
}}

.nk-dot.red {{
    background: #c85f5f;
}}

/* Sidebar navigation buttons */
[data-testid="stSidebar"] [data-testid="stButton"] > button,
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"],
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {{
    width: 100% !important;
    justify-content: flex-start !important;
    text-align: {text_align} !important;
    border-radius: 11px !important;
    background: transparent !important;
    border: 1px solid transparent !important;
    color: #58716c !important;
    font-size: 13px !important;
    font-weight: 600 !important;
    padding: 10px 12px !important;
    margin: 2px 0 !important;
    box-shadow: none !important;
    white-space: nowrap !important;
}}

[data-testid="stSidebar"] [data-testid="stButton"] > button:hover,
[data-testid="stSidebar"] [data-testid="stBaseButton-secondary"]:hover,
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"]:hover {{
    background: #dcebe7 !important;
    color: #244b45 !important;
}}

[data-testid="stSidebar"] [data-testid="stButton"] > button[kind="primary"],
[data-testid="stSidebar"] [data-testid="stBaseButton-primary"] {{
    background: linear-gradient(90deg, #d7ebe5, #e5f0ed) !important;
    border: 1px solid #b9d7cd !important;
    color: #24594b !important;
    font-weight: 700 !important;
}}

/* Topbar strip */
.nk-topbar {{
    display: flex;
    align-items: center;
    justify-content: space-between;
    padding: 8px 0 16px;
    margin-bottom: 12px;
    border-bottom: 1px solid rgba(214, 226, 220, 0.85);
    gap: 12px;
    flex-wrap: wrap;
}}

.nk-crumb {{
    font-size: 12px;
    color: var(--muted);
}}

.nk-crumb strong {{
    color: var(--text);
    font-weight: 600;
}}

.nk-pills {{
    display: flex;
    align-items: center;
    gap: 8px;
    flex-wrap: wrap;
}}

.nk-pill {{
    border: 1px solid var(--line);
    background: #fffdf8;
    color: #526c67;
    padding: 6px 11px;
    border-radius: 10px;
    font-size: 11px;
    font-weight: 600;
    display: inline-flex;
    align-items: center;
    gap: 6px;
}}

.nk-pill.primary {{
    background: #dceee8;
    border-color: #b6d8ca;
    color: #285d4e;
}}

/* Hero header */
.nk-hero-eyebrow {{
    font-size: 10px;
    letter-spacing: 0.16em;
    text-transform: uppercase;
    color: var(--green2);
    font-weight: 700;
    margin-bottom: 6px;
    text-align: {text_align};
}}

.nk-hero-title {{
    font-family: "Manrope", sans-serif !important;
    font-size: clamp(26px, 3vw, 36px) !important;
    font-weight: 800 !important;
    letter-spacing: -0.03em !important;
    color: #203b3b !important;
    margin: 0 0 8px 0 !important;
    line-height: 1.15 !important;
    text-align: {text_align};
}}

.nk-hero-title span {{
    color: var(--green);
}}

.nk-hero-sub {{
    color: var(--muted);
    font-size: 13px;
    line-height: 1.65;
    margin: 0;
    max-width: 720px;
    text-align: {text_align};
}}

/* Cards & panels */
[data-testid="stVerticalBlockBorderWrapper"] {{
    background: linear-gradient(145deg, #fffef9, #f8fbf7) !important;
    border: 1px solid var(--line) !important;
    border-radius: 16px !important;
    box-shadow: var(--shadow) !important;
}}

.nk-card-head {{
    display: flex;
    align-items: flex-start;
    justify-content: space-between;
    gap: 10px;
    margin-bottom: 12px;
}}

.nk-card-title {{
    font-family: "Manrope", sans-serif;
    font-size: 14px;
    font-weight: 700;
    color: #203b3b;
    margin: 0;
}}

.nk-card-sub {{
    font-size: 11px;
    color: var(--muted);
    margin-top: 2px;
}}

.nk-tag {{
    display: inline-flex;
    align-items: center;
    gap: 5px;
    padding: 4px 9px;
    border-radius: 8px;
    background: #e3f0e9;
    color: #39745f;
    font-size: 10.5px;
    font-weight: 600;
    white-space: nowrap;
}}

.nk-tag.amber {{
    background: #f4eddd;
    color: #92713b;
}}

.nk-tag.red {{
    background: #f6e5e1;
    color: #b75b55;
}}

/* Gauges */
.nk-gauge-grid {{
    display: grid;
    grid-template-columns: repeat(3, 1fr);
    gap: 10px;
}}

.nk-gauge {{
    background: #f2f7f3;
    border: 1px solid #d9e7e0;
    border-radius: 12px;
    padding: 12px 8px;
    text-align: center;
}}

.nk-ring {{
    width: 82px;
    height: 82px;
    border-radius: 50%;
    margin: 4px auto 9px;
    display: grid;
    place-items: center;
    position: relative;
}}

.nk-ring::before {{
    content: "";
    position: absolute;
    inset: 7px;
    background: #f2f7f3;
    border-radius: 50%;
}}

.nk-ring b {{
    position: relative;
    font-family: "Manrope", sans-serif;
    font-size: 16px;
    font-weight: 800;
    color: #203b3b;
}}

.nk-gauge strong {{
    display: block;
    font-size: 11.5px;
    color: #203b3b;
}}

.nk-gauge small {{
    color: var(--muted);
    font-size: 10px;
}}

/* Alert rows */
.nk-alert-row {{
    display: flex;
    gap: 10px;
    padding: 10px 12px;
    border: 1px solid #dce8e2;
    background: #f7faf6;
    border-radius: 11px;
    margin-bottom: 8px;
    align-items: flex-start;
}}

.nk-alert-row:last-child {{
    margin-bottom: 0;
}}

.nk-alert-sym {{
    height: 26px;
    width: 26px;
    flex-shrink: 0;
    border-radius: 8px;
    display: grid;
    place-items: center;
    background: #f5e5e1;
    color: #bd6258;
    font-weight: 700;
    font-size: 12px;
}}

.nk-alert-sym.green {{
    background: #e1f0e8;
    color: #398b70;
}}

.nk-alert-row strong {{
    display: block;
    font-size: 12px;
    color: #203b3b;
    margin-bottom: 2px;
}}

.nk-alert-row small {{
    display: block;
    font-size: 11px;
    color: var(--muted);
    line-height: 1.45;
}}

.nk-alert-time {{
    margin-left: auto;
    color: #80948d;
    font-size: 10px;
    white-space: nowrap;
}}

/* Module cards */
.nk-mod-card {{
    padding: 16px;
    border: 1px solid var(--line);
    background: #fffdf8;
    border-radius: 14px;
    height: 100%;
}}

.nk-mod-card h4 {{
    font-family: "Manrope", sans-serif;
    font-size: 14px;
    font-weight: 700;
    margin: 10px 0 6px;
    color: #203b3b;
}}

.nk-mod-card p {{
    font-size: 12px;
    color: var(--muted);
    line-height: 1.6;
    margin: 0;
}}

.nk-notice {{
    padding: 12px 14px;
    border-radius: 11px;
    background: #f5efdf;
    border: 1px solid #e5d8b7;
    color: #80683d;
    font-size: 12px;
    line-height: 1.55;
    margin-top: 10px;
}}

.nk-footer {{
    color: #80958d;
    font-size: 10.5px;
    text-align: center;
    letter-spacing: 0.06em;
    margin-top: 28px;
}}

/* Metrics & buttons */
[data-testid="stMetric"] {{
    background: #fffdf8 !important;
    border: 1px solid var(--line) !important;
    border-radius: 14px !important;
    padding: 14px 16px !important;
    box-shadow: 0 5px 18px rgba(55, 91, 85, 0.05) !important;
}}

[data-testid="stMetricLabel"] p {{
    color: var(--muted) !important;
    font-size: 12px !important;
}}

[data-testid="stMetricValue"] {{
    color: #244b48 !important;
    font-family: "Manrope", sans-serif !important;
    font-weight: 800 !important;
}}

[data-testid="stButton"] > button,
[data-testid="stDownloadButton"] > button,
[data-testid="stFormSubmitButton"] > button,
[data-testid="stBaseButton-secondary"],
[data-testid="stBaseButton-primary"] {{
    border-radius: 10px !important;
    font-weight: 650 !important;
    white-space: nowrap !important;
    max-width: 100% !important;
}}

[data-testid="stButton"] > button[kind="primary"],
[data-testid="stFormSubmitButton"] > button[kind="primary"],
[data-testid="stBaseButton-primary"] {{
    background: #4d987f !important;
    border-color: #3e876f !important;
    color: #ffffff !important;
}}

[data-testid="stPlotlyChart"] {{
    background: #fffdf8 !important;
    border: 1px solid var(--line) !important;
    border-radius: 14px !important;
    padding: 6px !important;
}}
</style>
""", unsafe_allow_html=True)

pio.templates["nasma_coastal"] = pio.templates["plotly_white"]
pio.templates["nasma_coastal"].layout.update(
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    font=dict(family="DM Sans, sans-serif", color="#203b3b"),
    colorway=["#398b70", "#78b8d2", "#b58b4b", "#c85f5f"],
    xaxis=dict(gridcolor="#d7e4df", linecolor="#c8d8d0"),
    yaxis=dict(gridcolor="#d7e4df", linecolor="#c8d8d0"),
    margin=dict(l=16, r=16, t=32, b=16),
)

# ---------------- HELPERS ----------------


def gauge_ring_html(pct: float, color_css: str, label_text: str, title: str, sub: str) -> str:
    clamped = max(0, min(100, pct))
    return (
        f'<div class="nk-gauge">'
        f'<div class="nk-ring" style="background: conic-gradient({color_css} {clamped}%, #dce8e2 0);">'
        f'<b>{html.escape(label_text)}</b>'
        f'</div>'
        f'<strong>{html.escape(title)}</strong>'
        f'<small>{html.escape(sub)}</small>'
        f'</div>'
    )


def render_almirfa_map(height: int = 310):
    fig = go.Figure()

    def make_zone(center_lat, center_lon, radius_lat, radius_lon, rotation=0):
        pts = []
        ang = math.radians(rotation)
        for i in range(73):
            t = 2 * math.pi * i / 72
            x = radius_lon * math.cos(t)
            y = radius_lat * math.sin(t)
            lon_off = x * math.cos(ang) - y * math.sin(ang)
            lat_off = x * math.sin(ang) + y * math.cos(ang)
            pts.append((center_lat + lat_off, center_lon + lon_off))
        return pts

    coast = make_zone(24.105, 53.480, 0.006, 0.021, -20)
    fig.add_trace(go.Scattermap(
        lat=[p[0] for p in coast],
        lon=[p[1] for p in coast],
        mode="lines",
        fill="toself",
        fillcolor="rgba(57, 139, 112, 0.22)",
        line=dict(width=1.5, color="#398b70"),
        name=T("CoastGuard | Coastal Zone", "حارس الساحل | المنطقة الساحلية"),
        hoverinfo="skip",
    ))

    farm = make_zone(24.078, 53.515, 0.008, 0.016, 25)
    fig.add_trace(go.Scattermap(
        lat=[p[0] for p in farm],
        lon=[p[1] for p in farm],
        mode="lines",
        fill="toself",
        fillcolor="rgba(181, 139, 75, 0.20)",
        line=dict(width=1.5, color="#b58b4b"),
        name=T("FarmGuard | Agricultural Zone", "حارس المزرعة | المنطقة الزراعية"),
        hoverinfo="skip",
    ))

    fig.add_trace(go.Scattermap(
        lat=[AL_MIRFA_LAT],
        lon=[AL_MIRFA_LON],
        mode="markers+text",
        marker=dict(size=13, color="#28765f"),
        text=[T("Al Mirfa", "المرفأ")],
        textposition="top right",
        textfont=dict(size=12, color="#203b3b"),
        name=T("Al Mirfa Reference", "موقع المرفأ المرجعي"),
    ))

    fig.update_layout(
        template="nasma_coastal",
        map=dict(
            style="carto-positron",
            center=dict(lat=AL_MIRFA_LAT, lon=AL_MIRFA_LON),
            zoom=12,
        ),
        height=height,
        margin=dict(l=0, r=0, t=6, b=6),
        legend=dict(
            orientation="h",
            yanchor="bottom",
            y=0.01,
            xanchor="left",
            x=0.01,
            bgcolor="rgba(255, 253, 247, 0.88)",
            font=dict(size=11, color="#203b3b"),
        ),
    )

    st.plotly_chart(fig, use_container_width=True)
    st.caption(T(
        "Schematic monitoring layout — not a navigational or surveyed map. No sensor deployment is confirmed.",
        "مخطط رصد توضيحي — ليس خريطة ملاحية أو مساحية. لم يتم تأكيد تركيب أي مستشعرات."
    ))


def build_alerts_list():
    items = []

    if st.session_state.sim_oil:
        items.append({
            "sym": "!",
            "green": False,
            "title": T("Fluorescence anomaly flagged", "تم رصد شذوذ في التألق"),
            "msg": T(
                "Sustained anomaly simulation · ranger confirmation required.",
                "محاكاة شذوذ مستمر · يلزم تأكيد المراقب البيئي."
            ),
            "time": T("Now", "الآن"),
        })

    if st.session_state.sim_boat:
        items.append({
            "sym": "⌁",
            "green": True,
            "title": T("Boat-noise event", "حدث ضجيج القوارب"),
            "msg": T(
                "Engine-like acoustic activity · illustrative event.",
                "نشاط صوتي يشبه المحركات · حدث توضيحي."
            ),
            "time": T("Now", "الآن"),
        })

    if st.session_state.sim_ec >= 4.0:
        items.append({
            "sym": "♧",
            "green": True,
            "title": T("Soil salinity above trigger", "ملوحة التربة أعلى من العتبة"),
            "msg": T(
                "Valve request shown with safety conditions required.",
                "تم عرض طلب فتح الصمام مع اشتراط شروط السلامة."
            ),
            "time": T("Now", "الآن"),
        })

    # Include optional slider-based simulation alerts if set separately
    for key, title_en, title_ar, msg_en, msg_ar, cond in [
        (
            "saved_farm_moisture",
            "Simulated soil moisture alert",
            "تنبيه رطوبة التربة المحاكاة",
            "Illustrative moisture boundary crossed. Review irrigation state.",
            "تم تجاوز حد الرطوبة التوضيحي. راجع حالة الري.",
            lambda v: v is not None and (v < 20 or v > 80),
        ),
    ]:
        val = st.session_state.get(key)
        if cond(val):
            items.append({
                "sym": "◌",
                "green": True,
                "title": T(title_en, title_ar),
                "msg": T(msg_en, msg_ar),
                "time": T("Sim", "محاكاة"),
            })

    for a in active_alerts or []:
        items.append({
            "sym": "▲",
            "green": False,
            "title": a.get("title") or T("Active alert", "تنبيه نشط"),
            "msg": a.get("message") or "",
            "time": str(a.get("module") or "DB"),
        })

    return items


# ---------------- SIDEBAR ----------------

nav_items = [
    ("overview", "◫", "Overview", "نظرة عامة"),
    ("farmguard", "♧", "FarmGuard", "حماية المزارع"),
    ("coastguard", "≋", "CoastGuard", "حماية الساحل"),
    ("testing", "⌁", "Testing & Calibration", "الاختبار والمعايرة"),
    ("research", "▤", "About & Research", "حول المشروع والبحث"),
    ("sustainability", "♻", "Sustainability & Cost", "الاستدامة والتكلفة"),
]

with st.sidebar:
    st.markdown(
        """
        <div class="nk-brand">
            <div class="nk-logo">ن</div>
            <div>
                <div class="nk-brand-title">NASMA AL-KHAYR</div>
                <span class="nk-brand-sub">Environmental intelligence</span>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.markdown(
        f'<div class="nk-side-label">{T("WORKSPACE", "مساحة العمل")}</div>',
        unsafe_allow_html=True,
    )

    for key, ico, en_lbl, ar_lbl in nav_items:
        is_current = st.session_state.active_page == key
        label_str = f"{ico}   {T(en_lbl, ar_lbl)}"
        if st.button(
            label_str,
            key=f"nav_{key}",
            use_container_width=True,
            type="primary" if is_current else "secondary",
        ):
            st.session_state.active_page = key
            st.rerun()

    alerts_now = build_alerts_list()
    st.markdown(
        f'<div class="nk-side-label">{T("ACTIVE ALERTS", "التنبيهات النشطة")} ({len(alerts_now)})</div>',
        unsafe_allow_html=True,
    )

    if alerts_now:
        for al in alerts_now[:4]:
            sym_cls = "nk-alert-sym green" if al["green"] else "nk-alert-sym"
            st.markdown(
                f"""
                <div class="nk-alert-row">
                    <div class="{sym_cls}">{html.escape(al["sym"])}</div>
                    <div>
                        <strong>{html.escape(al["title"])}</strong>
                        <small>{html.escape(al["msg"])}</small>
                    </div>
                    <span class="nk-alert-time">{html.escape(al["time"])}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
    else:
        st.caption(T("No active alerts.", "لا توجد تنبيهات نشطة."))

    st.markdown(
        f"""
        <div class="nk-status-box">
            <small>{T("PROTOTYPE ENVIRONMENT", "بيئة النموذج الأولي")}</small>
            <div class="nk-status-line">
                <span class="nk-dot amber"></span>
                <span>{T("Simulator mode · No live hardware", "وضع المحاكاة · لا توجد أجهزة حية")}</span>
            </div>
            <div class="nk-status-line">
                <span class="nk-dot"></span>
                <span>{T("Interface ready", "الواجهة جاهزة")}</span>
            </div>
        </div>
        <div class="nk-side-label">NASMA AL-KHAYR · UAE</div>
        """,
        unsafe_allow_html=True,
    )

active_page = st.session_state.active_page
current_nav_tuple = next(item for item in nav_items if item[0] == active_page)
current_page_label = T(current_nav_tuple[2], current_nav_tuple[3])

# ---------------- TOPBAR ----------------

top_left, top_right = st.columns([0.45, 0.55], vertical_alignment="center")
with top_left:
    st.markdown(
        f"""
        <div class="nk-crumb">
            {T("Workspace", "مساحة العمل")} &nbsp;/&nbsp; <strong>{html.escape(current_page_label)}</strong>
        </div>
        """,
        unsafe_allow_html=True,
    )
with top_right:
    b_col1, b_col2, b_col3 = st.columns([1.15, 1.05, 1.25], vertical_alignment="center")
    with b_col1:
        st.markdown(
            '<div class="nk-pill" style="width:100%;justify-content:center;white-space:nowrap;">◷ GST (+04)</div>',
            unsafe_allow_html=True,
        )
    with b_col2:
        if st.button("العربية / EN", key="toggle_lang_btn", use_container_width=True):
            st.session_state.lang = "ar" if st.session_state.lang == "en" else "en"
            st.rerun()
    with b_col3:
        st.markdown(
            f'<div class="nk-pill primary" style="width:100%;justify-content:center;white-space:nowrap;"><span class="nk-dot"></span>{T("Simulator online", "المحاكي متصل")}</div>',
            unsafe_allow_html=True,
        )

st.divider()

# ==================================================
# 1. OVERVIEW
# ==================================================

if active_page == "overview":
    hero_l, hero_r = st.columns([0.60, 0.40], vertical_alignment="center")
    with hero_l:
        st.markdown(
            f"""
            <div class="nk-hero-eyebrow">{T("TRACK 01 · ENVIRONMENT · AL DHAFRA, UAE", "المسار 01 · البيئة · الظفرة، الإمارات")}</div>
            <h1 class="nk-hero-title">{T("Good morning,", "صباح الخير،")} <span>{T("Guardians.", "حماة البيئة.")}</span></h1>
            <p class="nk-hero-sub">{T(
                "One connected view of the coast and the farms. Monitor unusual fluorescence, boat-noise activity and soil salinity — then respond with context.",
                "رؤية متكاملة للساحل والمزارع. راقب التألق غير المعتاد وضجيج القوارب وملوحة التربة ثم استجب بسياق واضح."
            )}</p>
            """,
            unsafe_allow_html=True,
        )
    with hero_r:
        st.write("")
        r_b1, r_b2 = st.columns(2)
        with r_b1:
            if st.button(T("↺ Reset simulator", "↺ إعادة ضبط"), key="ov_reset", use_container_width=True):
                reset_sim()
                st.rerun()
        with r_b2:
            if st.button(T("＋ Run a scenario", "＋ تشغيل سيناريو"), key="ov_scen", type="primary", use_container_width=True):
                run_scenario("oil")
                st.rerun()

    st.write("")

    # 4 KPI metric cards
    uv = st.session_state.sim_uv
    ec = st.session_state.sim_ec
    moist = st.session_state.sim_moist
    boat = st.session_state.sim_boat
    oil = st.session_state.sim_oil

    m1, m2, m3, m4 = st.columns(4)
    with m1:
        st.metric(
            label=T("Coastal fluorescence", "التألق الساحلي"),
            value=f"{uv:.1f} a.u.",
            delta=T("Anomalous fluorescence", "تألق غير معتاد") if oil else T("Within baseline", "ضمن المستوى الأساسي"),
            delta_color="inverse" if oil else "normal",
        )
    with m2:
        st.metric(
            label=T("Soil salinity (ECe est.)", "ملوحة التربة (تقدير ECe)"),
            value=f"{ec:.1f} dS/m",
            delta=T("Above ~4 dS/m trigger", "أعلى من عتبة ~4 ديسي سيمنز/م") if ec >= 4.0 else T("Below ~4 dS/m trigger", "أقل من عتبة ~4 ديسي سيمنز/م"),
            delta_color="inverse" if ec >= 4.0 else "normal",
        )
    with m3:
        st.metric(
            label=T("Soil moisture", "رطوبة التربة"),
            value=f"{moist} %",
            delta=T("Illustrative reading", "قراءة توضيحية"),
            delta_color="off",
        )
    with m4:
        st.metric(
            label=T("Acoustic activity", "النشاط الصوتي"),
            value=T("Activity", "نشاط مسجل") if boat else T("Quiet", "هادئ"),
            delta=T("Engine-like noise event", "حدث ضجيج يشبه المحركات") if boat else T("No engine-like event", "لا يوجد ضجيج محركات"),
            delta_color="inverse" if boat else "normal",
        )

    st.write("")

    # Map + Gauges row
    left_col, right_col = st.columns([1.25, 0.75])

    with left_col:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div>
                        <div class="nk-card-title">{T("Coastal & farm observation map", "خريطة الرصد الساحلي والزراعي")}</div>
                        <div class="nk-card-sub">{T("Al Mirfa · Marawah · Al Dhafra region · schematic view", "المرفأ · مروح · منطقة الظفرة · عرض تخطيطي")}</div>
                    </div>
                    <span class="nk-tag"><span class="nk-dot"></span>{T("Simulator", "محاكاة")}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            render_almirfa_map(height=285)

    with right_col:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div>
                        <div class="nk-card-title">{T("Live sensor overview", "نظرة عامة على المستشعرات")}</div>
                        <div class="nk-card-sub">{T("Illustrative simulator values", "قيم محاكاة توضيحية")}</div>
                    </div>
                    <span class="nk-tag">{T("3 monitoring streams", "3 مسارات رصد")}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )

            uv_pct = (uv / 40.0) * 100.0
            ec_pct = (ec / 8.0) * 100.0
            moist_pct = (moist / 70.0) * 100.0

            gauges_html = (
                '<div class="nk-gauge-grid">'
                + gauge_ring_html(
                    uv_pct,
                    "#c85f5f" if oil else "#398b70",
                    f"{round(uv_pct)}%",
                    T("Fluorescence", "التألق"),
                    T("UV-on / UV-off", "تشغيل/إيقاف UV"),
                )
                + gauge_ring_html(
                    ec_pct,
                    "#b58b4b" if ec >= 4.0 else "#398b70",
                    f"{round(ec_pct)}%",
                    T("Soil salinity", "ملوحة التربة"),
                    T("ECe estimate", "تقدير ECe"),
                )
                + gauge_ring_html(
                    moist_pct,
                    "#78b8d2",
                    f"{moist}%",
                    T("Moisture", "الرطوبة"),
                    T("Soil probe", "مجس التربة"),
                )
                + "</div>"
            )
            st.markdown(gauges_html, unsafe_allow_html=True)

            st.divider()
            st.markdown(
                f"""
                <div class="nk-card-head" style="margin-bottom:6px;">
                    <div class="nk-card-title">{T("System status", "حالة النظام")}</div>
                    <span class="nk-tag amber">{T("Prototype", "نموذج أولي")}</span>
                </div>
                <div class="nk-status-line"><span class="nk-dot amber"></span><span>{T("Sensor feed: simulated", "تغذية المستشعرات: محاكاة")}</span></div>
                <div class="nk-status-line"><span class="nk-dot"></span><span>{T("Dashboard: operational", "لوحة التحكم: جاهزة")}</span></div>
                <div class="nk-status-line"><span class="nk-dot amber"></span><span>{T("ESP32: not connected", "وحدة ESP32: غير متصلة")}</span></div>
                """,
                unsafe_allow_html=True,
            )

    st.write("")

    # Chart + Alert centre row
    ch_col, al_col = st.columns([1.25, 0.75])

    with ch_col:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div>
                        <div class="nk-card-title">{T("Recent readings", "القراءات الحديثة")}</div>
                        <div class="nk-card-sub">{T("Example trend · not field data", "اتجاه مثالي · ليست بيانات ميدانية")}</div>
                    </div>
                    <span class="nk-tag">{T("Last 6 samples", "آخر 6 عينات")}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            fig_trend = go.Figure()
            fig_trend.add_trace(go.Scatter(
                x=farm_trend_df["Time"],
                y=farm_trend_df["Soil EC (dS/m)"],
                mode="lines+markers",
                name=T("Soil EC (dS/m)", "ملوحة التربة (ديسي سيمنز/م)"),
                line=dict(color="#398b70", width=2.5),
                fill="tozeroy",
                fillcolor="rgba(57, 139, 112, 0.14)",
            ))
            fig_trend.add_trace(go.Scatter(
                x=farm_trend_df["Time"],
                y=farm_trend_df["Fluorescence (a.u.)"],
                mode="lines+markers",
                name=T("Fluorescence (a.u.)", "التألق (وحدة اعتبارية)"),
                line=dict(color="#78b8d2", width=2.2),
            ))
            fig_trend.update_layout(
                template="nasma_coastal",
                height=210,
                legend=dict(orientation="h", y=1.15, x=0),
            )
            st.plotly_chart(fig_trend, use_container_width=True)

    with al_col:
        with st.container(border=True):
            alerts_list = build_alerts_list()
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div>
                        <div class="nk-card-title">{T("Alert centre", "مركز التنبيهات")}</div>
                        <div class="nk-card-sub">{T("Events from the simulator & database", "أحداث من المحاكي وقاعدة البيانات")}</div>
                    </div>
                    <span class="nk-tag">{len(alerts_list)} {T("active", "نشط")}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            if alerts_list:
                rows_html = ""
                for al in alerts_list[:4]:
                    sym_cls = "nk-alert-sym green" if al["green"] else "nk-alert-sym"
                    rows_html += (
                        f'<div class="nk-alert-row">'
                        f'<div class="{sym_cls}">{html.escape(al["sym"])}</div>'
                        f'<div><strong>{html.escape(al["title"])}</strong><small>{html.escape(al["msg"])}</small></div>'
                        f'<span class="nk-alert-time">{html.escape(al["time"])}</span>'
                        f'</div>'
                    )
                st.markdown(rows_html, unsafe_allow_html=True)
            else:
                st.markdown(
                    f"""
                    <div class="nk-alert-row">
                        <div class="nk-alert-sym green">✓</div>
                        <div>
                            <strong>{T("No active alerts", "لا توجد تنبيهات نشطة")}</strong>
                            <small>{T("Monitoring streams are within their illustrative baseline.", "مسارات الرصد ضمن خط الأساس التوضيحي.")}</small>
                        </div>
                        <span class="nk-alert-time">{T("Now", "الآن")}</span>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    st.write("")

    # Interactive field scenarios bar
    with st.container(border=True):
        st.markdown(
            f"""
            <div class="nk-card-head">
                <div>
                    <div class="nk-card-title">{T("Interactive field scenarios", "سيناريوهات ميدانية تفاعلية")}</div>
                    <div class="nk-card-sub">{T("Trigger a simulated event to see how the dashboard responds.", "قم بتشغيل حدث محاكى لمعرفة استجابة لوحة التحكم.")}</div>
                </div>
                <span class="nk-tag amber">{T("Demo mode · simulated data", "وضع العرض · بيانات محاكاة")}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        sc1, sc2, sc3, sc4 = st.columns(4)
        with sc1:
            if st.button(T("◉ Oil anomaly", "◉ شذوذ زيتي"), key="sc_oil", type="primary", use_container_width=True):
                run_scenario("oil")
                st.rerun()
        with sc2:
            if st.button(T("♧ Salt intrusion", "♧ توغل الملوحة"), key="sc_salt", use_container_width=True):
                run_scenario("salt")
                st.rerun()
        with sc3:
            if st.button(T("⌁ Boat-noise event", "⌁ ضجيج القوارب"), key="sc_boat", use_container_width=True):
                run_scenario("boat")
                st.rerun()
        with sc4:
            if st.button(T("↺ Reset all", "↺ إعادة الكل"), key="sc_reset", use_container_width=True):
                reset_sim()
                st.rerun()

# ==================================================
# 2. FARMGUARD
# ==================================================

elif active_page == "farmguard":
    st.markdown(
        f"""
        <div class="nk-hero-eyebrow">{T("LAND · DATE FARM PROTECTION", "اليابسة · حماية مزارع النخيل")}</div>
        <h1 class="nk-hero-title">Farm<span>Guard.</span></h1>
        <p class="nk-hero-sub">{T(
            "Track soil electrical conductivity and moisture. The valve logic is designed to respond only when conditions justify leaching, with safeguards against unnecessary freshwater use.",
            "تتبع التوصيل الكهربائي للتربة ورطوبتها. تم تصميم منطق الصمام للاستجابة فقط عندما تبرر الظروف الغسيل الملحي مع ضوابط لتجنب هدر المياه العذبة."
        )}</p>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

    ec = st.session_state.sim_ec
    moist = st.session_state.sim_moist
    valve = st.session_state.sim_valve or (ec >= 4.0)

    fm1, fm2, fm3 = st.columns(3)
    with fm1:
        st.metric(T("Soil salinity estimate", "تقدير ملوحة التربة"), f"{ec:.1f} dS/m")
    with fm2:
        st.metric(T("Soil moisture", "رطوبة التربة"), f"{moist} %")
    with fm3:
        st.metric(
            T("Flush valve", "صمام الغسيل"),
            T("Open request", "طلب فتح") if valve else T("Closed", "مغلق"),
        )

    st.write("")
    f_left, f_right = st.columns([1.05, 1.05])

    with f_left:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div class="nk-card-title">{T("FarmGuard simulator", "محاكي حماية المزارع")}</div>
                    <span class="nk-tag amber">{T("Not connected to a real valve", "غير متصل بصمام حقيقي")}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            st.slider(
                T("Simulated soil salinity (dS/m)", "ملوحة التربة المحاكاة (ديسي سيمنز/م)"),
                min_value=0.0,
                max_value=8.0,
                step=0.1,
                value=float(ec),
                key="salt_slider",
                on_change=sync_from_farm_sliders,
            )
            st.slider(
                T("Simulated soil moisture (%)", "رطوبة التربة المحاكاة (%)"),
                min_value=0,
                max_value=70,
                step=1,
                value=int(moist),
                key="moist_slider",
                on_change=sync_from_farm_sliders,
            )
            st.write("")
            fb1, fb2 = st.columns(2)
            with fb1:
                if st.button(T("Simulate salt intrusion", "محاكاة توغل الملوحة"), key="fg_salt_btn", type="primary", use_container_width=True):
                    run_scenario("salt")
                    st.rerun()
            with fb2:
                if st.button(T("Reset readings", "إعادة ضبط القراءات"), key="fg_reset_btn", use_container_width=True):
                    reset_sim()
                    st.rerun()

    with f_right:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div class="nk-card-title">{T("Valve decision logic", "منطق قرار الصمام")}</div>
                    <span class="nk-tag">{T("Hysteresis + safeguards", "تخلف زمني + ضوابط أمان")}</span>
                </div>
                <div class="nk-alert-row">
                    <div class="nk-alert-sym green">1</div>
                    <div>
                        <strong>{T("Salinity trigger", "عتبة الملوحة")}</strong>
                        <small>{T("Open request above approximately 4 dS/m ECe trigger.", "طلب فتح عند تجاوز عتبة ~4 ديسي سيمنز/م تقريباً.")}</small>
                    </div>
                </div>
                <div class="nk-alert-row">
                    <div class="nk-alert-sym green">2</div>
                    <div>
                        <strong>{T("Hysteresis gap", "فجوة التخلف الزمني")}</strong>
                        <small>{T("Close only when readings fall sufficiently below the trigger to prevent rapid cycling.", "الإغلاق فقط عند انخفاض القراءات بشكل كافٍ دون العتبة لمنع التبديل المتكرر.")}</small>
                    </div>
                </div>
                <div class="nk-alert-row">
                    <div class="nk-alert-sym">3</div>
                    <div>
                        <strong>{T("Safety conditions", "شروط السلامة")}</strong>
                        <small>{T("Daily maximum valve-open time, soil-moisture condition and manual override are required.", "يلزم تحديد الحد الأقصى اليومي لفتح الصمام وحالة الرطوبة والتجاوز اليدوي.")}</small>
                    </div>
                </div>
                <div class="nk-notice">{T(
                    "Leaching is not automatically water-saving. It should occur only when needed, and may be infeasible if irrigation water is too saline.",
                    "الغسيل الملحي ليس موفراً للمياه تلقائياً؛ يجب تنفيذه عند الحاجة فقط وقد لا يكون مجدياً إذا كانت مياه الري شديدة الملوحة."
                )}</div>
                """,
                unsafe_allow_html=True,
            )

# ==================================================
# 3. COASTGUARD
# ==================================================

elif active_page == "coastguard":
    st.markdown(
        f"""
        <div class="nk-hero-eyebrow">{T("SEA · COASTAL OBSERVATION", "البحر · الرصد الساحلي")}</div>
        <h1 class="nk-hero-title">Coast<span>Guard.</span></h1>
        <p class="nk-hero-sub">{T(
            "Observe unusual fluorescence and engine-like underwater noise near sensitive coastal habitats. Alerts flag anomalies for ranger confirmation.",
            "رصد التألق غير المعتاد والضجيج تحت الماء قرب الموائل الساحلية الحساسة. تبرز التنبيهات الحالات الشاذة لتأكيد المراقب."
        )}</p>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

    c_left, c_right = st.columns([1.2, 0.8])
    with c_left:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div class="nk-card-title">{T("Coastal monitoring area", "منطقة الرصد الساحلي")}</div>
                    <span class="nk-tag">Al Mirfa / Marawah</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            render_almirfa_map(height=340)

    with c_right:
        oil = st.session_state.sim_oil
        boat = st.session_state.sim_boat
        uv = st.session_state.sim_uv

        with st.container(border=True):
            tag_cls = "nk-tag red" if oil else "nk-tag"
            tag_lbl = T("Anomaly flagged", "شذوذ مرصود") if oil else T("Baseline", "خط الأساس")
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div class="nk-card-title">{T("Fluorescence anomaly", "شذوذ التألق")}</div>
                    <span class="{tag_cls}">{html.escape(tag_lbl)}</span>
                </div>
                <div style="font-family:'Manrope',sans-serif;font-size:26px;font-weight:800;margin-bottom:6px;">{uv:.1f} <span style="font-size:12px;color:var(--muted);">a.u.</span></div>
                <p style="font-size:12px;color:var(--muted);line-height:1.6;margin:0;">{T(
                    "Maintain a rolling 6-hour baseline and compare UV-on / UV-off measurements behind an optical filter to reduce sunlight interference.",
                    "الحفاظ على خط أساس متحرك لـ 6 ساعات ومقارنة قراءات UV خلف مرشح بصري لتقليل تداخل ضوء الشمس."
                )}</p>
                """,
                unsafe_allow_html=True,
            )

        st.write("")

        with st.container(border=True):
            b_cls = "nk-tag amber" if boat else "nk-tag"
            b_lbl = T("Activity", "نشاط") if boat else T("Quiet", "هادئ")
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div class="nk-card-title">{T("Underwater acoustic activity", "النشاط الصوتي تحت الماء")}</div>
                    <span class="{b_cls}">{html.escape(b_lbl)}</span>
                </div>
                <div style="font-family:'Manrope',sans-serif;font-size:22px;font-weight:800;margin-bottom:6px;">{T("Engine-like event", "حدث يشبه المحرك") if boat else T("No event", "لا يوجد حدث")}</div>
                <p style="font-size:12px;color:var(--muted);line-height:1.6;margin:0;">{T(
                    "Piezo contact hydrophone + preamp concept targeting engine-like acoustic activity; wildlife classification requires labelled field recordings.",
                    "مفهوم هيدروفون تلامسي بيزو مع مضخم يستهدف الضجيج الشبيه بالمحركات؛ ويتطلب تصنيف الحياة البحرية تسجيلات ميدانية مصنفة."
                )}</p>
                """,
                unsafe_allow_html=True,
            )

# ==================================================
# 4. TESTING & CALIBRATION
# ==================================================

elif active_page == "testing":
    st.markdown(
        f"""
        <div class="nk-hero-eyebrow">{T("VALIDATION · EVIDENCE", "التحقق · الأدلة")}</div>
        <h1 class="nk-hero-title">{T("Testing &", "الاختبار و")} <span>{T("Calibration.", "المعايرة.")}</span></h1>
        <p class="nk-hero-sub">{T(
            "Record bench checks, calibration observations and validation notes during prototyping.",
            "توثيق الفحوصات المخبرية وملاحظات المعايرة والتحقق أثناء تطوير النموذج الأولي."
        )}</p>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

    t_left, t_right = st.columns([1.15, 0.85])
    with t_left:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div class="nk-card-title">{T("Sensor verification checklist", "قائمة التحقق من المستشعرات")}</div>
                    <span class="nk-tag amber">{T("Test plan", "خطة الاختبار")}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            checklist_df = pd.DataFrame({
                T("Component", "المكون"): [
                    T("Fluorescence channel", "قناة التألق"),
                    T("Optical filter", "المرشح البصري"),
                    T("Soil EC probe", "مجس ملوحة التربة"),
                    T("Hydrophone", "الهيدروفون"),
                    T("Piezo cleaner", "منظف البيزو"),
                    T("Solar + battery", "الطاقة الشمسية والبطارية"),
                ],
                T("Check / Calibration", "الفحص / المعايرة"): [
                    T("Reference samples, UV-on/off baseline", "عينات مرجعية وخط أساس UV"),
                    T("Verify optical passband response", "التحقق من استجابة النطاق البصري"),
                    T("Standard solutions + temperature check", "محاليل قياسية + فحص الحرارة"),
                    T("Ambient & engine-like noise samples", "عينات ضجيج محيطة وشبيهة بالمحرك"),
                    T("Biofouling observation window", "فترة مراقبة التراكم الحيوي"),
                    T("Operating state current measurement", "قياس التيار في أوضاع التشغيل"),
                ],
                T("Status", "الحالة"): [T("Planned", "مخطط")] * 6,
            })
            st.dataframe(checklist_df, use_container_width=True, hide_index=True)

    with t_right:
        with st.container(border=True):
            st.markdown(
                f"""
                <div class="nk-card-head">
                    <div class="nk-card-title">{T("Record a new test", "تسجيل اختبار جديد")}</div>
                    <span class="nk-tag">{T("Session log", "سجل الجلسة")}</span>
                </div>
                """,
                unsafe_allow_html=True,
            )
            with st.form("add_test_form", clear_on_submit=True):
                t_date = st.date_input(T("Test date", "تاريخ الاختبار"))
                t_comp = st.selectbox(
                    T("Component", "المكون"),
                    [
                        "Fluorescence sensor",
                        "Soil EC probe",
                        "Hydrophone",
                        "Piezo cleaner",
                        "Solar / battery",
                    ],
                )
                t_loc = st.text_input(T("Location", "الموقع"), placeholder=T("e.g. Lab bench", "مثال: طاولة المختبر"))
                t_res = st.selectbox(
                    T("Result", "النتيجة"),
                    ["Pending", "Passed", "Needs adjustment"],
                )
                t_notes = st.text_area(T("Notes", "ملاحظات"), height=75)
                submitted = st.form_submit_button(T("＋ Save test record", "＋ حفظ سجل الاختبار"), type="primary", use_container_width=True)
                if submitted:
                    st.session_state.test_records.append({
                        "Date": str(t_date),
                        "Component": t_comp,
                        "Location": t_loc or "Not specified",
                        "Result": t_res,
                        "Notes": t_notes or "—",
                    })
                    st.toast(T("Test record added.", "تمت إضافة سجل الاختبار."))

    st.write("")
    with st.container(border=True):
        st.markdown(
            f"""
            <div class="nk-card-head">
                <div class="nk-card-title">{T("Recorded test history", "سجل الاختبارات المسجلة")}</div>
                <span class="nk-tag">{len(st.session_state.test_records)} {T("records", "سجلات")}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        if st.session_state.test_records:
            rec_df = pd.DataFrame(st.session_state.test_records)
            st.dataframe(rec_df, use_container_width=True, hide_index=True)
            st.download_button(
                T("↓ Export CSV", "↓ تصدير CSV"),
                data=rec_df.to_csv(index=False).encode("utf-8"),
                file_name="nasma-test-records.csv",
                mime="text/csv",
            )
        else:
            st.caption(T("No test records added yet.", "لم تتم إضافة سجلات اختبار بعد."))

# ==================================================
# 5. ABOUT & RESEARCH
# ==================================================


elif active_page == "research":
    st.markdown(
        f"""
        <div class="nk-hero-eyebrow">{T("OUR PROJECT", "مشروعنا")}</div>
        <h1 class="nk-hero-title">{T("About", "حول")} <span>Nasma Al-Khayr.</span></h1>
        <p class="nk-hero-sub">{T(
            "An environmental monitoring concept designed around the challenges facing coastal communities and agriculture in Al Dhafra, UAE.",
            "مفهوم للرصد البيئي صُمم لمعالجة التحديات التي تواجه المجتمعات الساحلية والزراعة في منطقة الظفرة، الإمارات العربية المتحدة."
        )}</p>
        """,
        unsafe_allow_html=True,
    )

    st.write("")

    # ABOUT THE PROJECT
    with st.container(border=True):
        st.markdown(f"### {T('The idea behind Nasma Al-Khayr', 'فكرة نسمة الخير')}")
        st.write(T(
            "Nasma Al-Khayr (نسمة الخير) is a student-developed environmental monitoring prototype focused on two connected concerns: soil salinity affecting agricultural land and potential pollution pressures in coastal waters.",
            "نسمة الخير هو نموذج أولي للرصد البيئي طوره الطلاب، ويركز على تحديين مترابطين: ملوحة التربة التي تؤثر على الأراضي الزراعية، ومخاطر التلوث المحتملة في المياه الساحلية."
        ))
        st.write(T(
            "The concept brings together two monitoring modules in one dashboard, helping users explore environmental indicators and understand when further investigation may be needed.",
            "يجمع المفهوم وحدتي رصد في لوحة تحكم واحدة، لمساعدة المستخدمين على استكشاف المؤشرات البيئية وفهم الحالات التي قد تتطلب مزيداً من الفحص."
        ))

    st.write("")

    # PROBLEM CONTEXT
    st.markdown(f"### {T('Why this matters', 'لماذا هذا مهم؟')}")

    p1, p2 = st.columns(2)

    with p1:
        with st.container(border=True):
            st.markdown(f"#### {T('Agricultural pressure', 'التحديات الزراعية')}")
            st.write(T(
                "Soil salinity and limited freshwater availability can make agricultural management more difficult. Date-palm farms need careful monitoring of soil and irrigation conditions.",
                "يمكن أن تجعل ملوحة التربة ومحدودية المياه العذبة إدارة الزراعة أكثر صعوبة. وتحتاج مزارع النخيل إلى متابعة دقيقة لظروف التربة والري."
            ))

    with p2:
        with st.container(border=True):
            st.markdown(f"#### {T('Coastal pressure', 'التحديات الساحلية')}")
            st.write(T(
                "Coastal environments can be exposed to waste and pollution risks. Early indicators may help guide further inspection, although a sensor alert alone cannot confirm an oil spill or identify its source.",
                "قد تتعرض البيئات الساحلية لمخاطر النفايات والتلوث. ويمكن للمؤشرات الأولية أن تساعد في توجيه عمليات الفحص، لكن التنبيه وحده لا يؤكد حدوث تسرب نفطي أو يحدد مصدره."
            ))

    st.write("")

    # TWO PROJECT MODULES
    st.markdown(f"### {T('Our two monitoring modules', 'وحدتا الرصد لدينا')}")

    c1, c2 = st.columns(2)

    with c1:
        st.markdown(
            f"""
            <div class="nk-mod-card">
                <span class="nk-tag">FARMGUARD</span>
                <h4>{T("Supporting date-palm farms", "دعم مزارع النخيل")}</h4>
                <p>{T(
                    "Explores soil electrical conductivity (EC) and moisture indicators to highlight conditions that may require attention.",
                    "يستكشف مؤشرات التوصيل الكهربائي للتربة (EC) والرطوبة لتحديد الظروف التي قد تتطلب الاهتمام."
                )}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with c2:
        st.markdown(
            f"""
            <div class="nk-mod-card">
                <span class="nk-tag">COASTGUARD</span>
                <h4>{T("Monitoring coastal indicators", "رصد المؤشرات الساحلية")}</h4>
                <p>{T(
                    "Explores optical fluorescence anomalies and acoustic activity as proposed indicators for further coastal investigation.",
                    "يستكشف شذوذ التألق البصري والنشاط الصوتي كمؤشرات مقترحة لمزيد من الفحص الساحلي."
                )}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.write("")

    # HOW IT WORKS
    with st.container(border=True):
        st.markdown(f"### {T('How the concept works', 'كيف يعمل المفهوم')}")
        st.write(T(
            "1. Environmental indicators are entered or generated in the prototype simulations.",
            "١. يتم إدخال المؤشرات البيئية أو توليدها في محاكاة النموذج الأولي."
        ))
        st.write(T(
            "2. FarmGuard and CoastGuard display the selected indicators and their corresponding status.",
            "٢. تعرض وحدتا FarmGuard وCoastGuard المؤشرات المحددة وحالتها."
        ))
        st.write(T(
            "3. Potential alerts help users identify scenarios that may need further checking.",
            "٣. تساعد التنبيهات المحتملة المستخدمين على تحديد الحالات التي قد تحتاج إلى فحص إضافي."
        ))
        st.write(T(
            "4. Future field testing and calibrated sensors would be needed before operational deployment.",
            "٤. ستكون هناك حاجة إلى اختبارات ميدانية مستقبلية ومستشعرات معايرة قبل التشغيل الفعلي."
        ))

    st.write("")

    # HONEST PROTOTYPE STATUS
    st.markdown(f"### {T('Prototype status & limitations', 'حالة النموذج الأولي والقيود')}")

    with st.container(border=True):
        st.markdown(f"**{T('Implemented', 'تم تنفيذه')}**")
        st.write(T(
            "Bilingual dashboard, navigation, FarmGuard and CoastGuard simulation interfaces, and prototype alert workflows.",
            "لوحة تحكم ثنائية اللغة، والتنقل بين الصفحات، وواجهات محاكاة FarmGuard وCoastGuard، وآليات التنبيهات الأولية."
        ))

        st.markdown(f"**{T('Simulated', 'محاكاة')}**")
        st.write(T(
            "The displayed soil EC, moisture, optical anomaly and acoustic activity values are simulation inputs or outputs, not verified field measurements.",
            "قيم التوصيل الكهربائي للتربة والرطوبة والشذوذ البصري والنشاط الصوتي المعروضة هي مدخلات أو نتائج محاكاة وليست قياسات ميدانية مؤكدة."
        ))

        st.markdown(f"**{T('Still required', 'ما يزال مطلوباً')}**")
        st.write(T(
            "Sensor integration, calibration, real environmental data collection, false-alert evaluation and field validation.",
            "دمج المستشعرات ومعايرتها وجمع بيانات بيئية حقيقية وتقييم التنبيهات الخاطئة والتحقق الميداني."
        ))

    st.write("")

    # RESEARCH SECTION
    st.markdown(
        f"""
        <div class="nk-hero-eyebrow">{T("RESEARCH FOUNDATION", "الأساس البحثي")}</div>
        <h2>{T("Research & references", "البحث والمراجع")}</h2>
        <p>{T(
            "The project direction is informed by UAE environmental research and existing work on soil salinity and date-palm agriculture.",
            "يستند توجه المشروع إلى الأبحاث البيئية في دولة الإمارات والدراسات المتعلقة بملوحة التربة وزراعة النخيل."
        )}</p>
        """,
        unsafe_allow_html=True,
    )

    with st.container(border=True):
        st.markdown(f"**1. {T('Environment Agency – Abu Dhabi', 'هيئة البيئة – أبوظبي')}**")
        st.write(T(
            "Abu Dhabi State of the Environment Report 2024 – includes regional soil salinity information and identifies Al Dhafra as an area facing significant salinity challenges.",
            "تقرير حالة البيئة في أبوظبي 2024 – يتضمن معلومات عن ملوحة التربة في المناطق المختلفة ويشير إلى التحديات الملحوظة في منطقة الظفرة."
        ))
        st.markdown(
            "[Read the report](https://www.ead.gov.ae/-/media/Project/EAD/EAD/Biodiversity/ADSOE-2024.pdf)"
        )

        st.divider()

        st.markdown(f"**2. {T('Environment Agency – Abu Dhabi', 'هيئة البيئة – أبوظبي')}**")
        st.write(T(
            "Soil Salinity Management Plan – provides agricultural recommendations for areas including Al Marfa and other locations in Al Dhafra.",
            "خطة إدارة ملوحة التربة – تقدم توصيات زراعية لمناطق تشمل المرفأ ومواقع أخرى في الظفرة."
        ))
        st.markdown(
            "[Read the management plan](https://ead.gov.ae/-/media/Project/EAD/EAD/Documents/Resources/Soil-Salinity-Management-Plan.pdf)"
        )

        st.divider()

        st.markdown(f"**3. {T('International Center for Biosaline Agriculture (ICBA)', 'المركز الدولي للزراعة الملحية')}**")
        st.write(T(
            "ICBA's date-palm research – discusses long-term research on saline irrigation water, date-palm growth and soil salinity in the UAE.",
            "أبحاث المركز حول النخيل – تناقش الدراسات طويلة الأمد حول مياه الري المالحة ونمو النخيل وملوحة التربة في الإمارات."
        ))
        st.markdown(
            "[Read the research overview](https://www.biosaline.org/news/2023-03-26-14382)"
        )

    st.caption(T(
        "These references support the problem context. They do not validate the prototype's simulated sensor outputs.",
        "تدعم هذه المراجع سياق المشكلة، لكنها لا تثبت صحة مخرجات المستشعرات المحاكاة في النموذج الأولي."
    ))

# ==================================================
# 6. SUSTAINABILITY & COST
# ==================================================
elif active_page == "sustainability":
    st.markdown(
        f"""
        <div class="nk-hero-eyebrow">{T("RESPONSIBLE DESIGN", "التصميم المسؤول")}</div>
        <h1 class="nk-hero-title">{T("Sustainability", "الاستدامة")} <span>{T("& cost.", "والتكلفة.")}</span></h1>
        <p class="nk-hero-sub">{T(
            "Low-power edge operation, clear separation between prototype bills of materials and full deployment costs, and field validation.",
            "تشغيل منخفض الطاقة مع فصل واضح بين تقديرات مكونات النموذج الأولي وتكاليف النشر الكامل والتحقق الميداني."
        )}</p>
        """,
        unsafe_allow_html=True,
    )
    st.write("")

    s1, s2, s3 = st.columns(3)
    with s1:
        st.metric(T("Prototype component est.", "تقدير مكونات النموذج"), "~$68")
    with s2:
        st.metric(T("Power architecture", "معمارية الطاقة"), T("Solar + 18650", "شمسي + 18650"))
    with s3:
        st.metric(T("Measured autonomy", "الاستقلالية المقاسة"), "TBD")

    st.write("")
    with st.container(border=True):
        st.markdown(
            f"""
            <div class="nk-card-head">
                <div class="nk-card-title">{T("Validation priorities before field pilot", "أولويات التحقق قبل التجربة الميدانية")}</div>
                <span class="nk-tag amber">{T("Planning view", "عرض تخطيطي")}</span>
            </div>
            """,
            unsafe_allow_html=True,
        )
        val_df = pd.DataFrame({
            T("Area", "المجال"): [
                T("Coastal fluorescence", "التألق الساحلي"),
                T("Irrigation leaching", "الغسيل بالري"),
                T("Gulf biofouling & drift", "التراكم الحيوي والانجراف"),
                T("Full deployment cost", "تكلفة النشر الكاملة"),
            ],
            T("Validation target", "هدف التحقق"): [
                T("Bench & field baseline vs false alarms", "خط الأساس المخبري والميداني مقابل الإنذارات الكاذبة"),
                T("Water volume applied vs baseline practice", "حجم المياه المستخدمة مقارنة بالممارسة المعتادة"),
                T("30-day exposure and cleaning interval", "التعرض لمدة 30 يوماً وفترة التنظيف"),
                T("Node, gateway, installation & maintenance", "العقدة والبوابة والتركيب والصيانة"),
            ],
        })
        st.dataframe(val_df, use_container_width=True, hide_index=True)

st.markdown(
    f'<div class="nk-footer">NASMA AL-KHAYR · {T("ENVIRONMENTAL MONITORING PROTOTYPE", "نموذج أولي للرصد البيئي")} · {T("SIMULATED DATA", "بيانات محاكاة")}</div>',
    unsafe_allow_html=True,
)
