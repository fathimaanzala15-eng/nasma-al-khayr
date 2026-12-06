
import streamlit as st
import pandas as pd
import plotly.express as px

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
    "testing": T("Al Dhafra & Testing", "الظفرة والاختبارات")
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
        use_container_width=True,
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
    <p>🌱 Environmental Monitoring Platform</p>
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

    c1.metric(T("Project Stage", "مرحلة المشروع"), T("Prototype", "نموذج أولي"))
    c2.metric(T("FarmGuard Interface", "واجهة حارس المزرعة"), T("Ready", "جاهزة"))
    c3.metric(T("CoastGuard Interface", "واجهة حارس الساحل"), T("Ready", "جاهزة"))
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
            st.success(T("Dashboard interface developed", "تم تطوير واجهة لوحة التحكم"))
            st.info(T("Sensor connection and calibration pending", "ربط المستشعرات ومعايرتها قيد الانتظار"))

    with right:
        with st.container(border=True):
            overview_module_card(COAST_ICON, "02", "COASTAL MONITORING", "الرصد الساحلي", "CoastGuard", "حارس الساحل")
            st.write(T(
                "Coastal monitoring research exploring fluorescence anomalies and unusual boat-related acoustic activity.",
                "بحث في الرصد الساحلي لاستكشاف أنماط التألق غير المعتادة والنشاط الصوتي غير المألوف المرتبط بالقوارب."
            ))
            st.success(T("Dashboard interface developed", "تم تطوير واجهة لوحة التحكم"))
            st.info(T("Experimental validation pending", "التحقق التجريبي قيد الانتظار"))

    st.divider()

    st.markdown("### 📍 " + T("Project Focus – Al Mirfa", "موقع المشروع – المرفأ"))

    st.write(T(
        "Al Mirfa is the initial geographic focus of our proposed monitoring work.",
        "تُعد مدينة المرفأ الموقع الجغرافي الأولي لأعمال الرصد المقترحة."
    ))

    map_data = pd.DataFrame({
        "latitude": [AL_MIRFA_LAT],
        "longitude": [AL_MIRFA_LON]
    })

    st.map(
        map_data,
        latitude="latitude",
        longitude="longitude",
        zoom=10,
        height=300
    )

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
            T("ESP32 sensor integration", "ربط مستشعرات ESP32"),
            T("Physical prototype validation", "التحقق من النموذج الأولي المادي"),
            T("External user testing", "اختبار المستخدمين الخارجيين")
        ],
        T("Status", "الحالة"): [
            T("Completed", "مكتمل"),
            T("Completed", "مكتمل"),
            T("Completed", "مكتمل"),
            T("Completed", "مكتمل"),
            T("Pending", "قيد الانتظار"),
            T("Pending", "قيد الانتظار"),
            T("Pending", "قيد الانتظار")
        ]
    })

    st.dataframe(milestones, use_container_width=True, hide_index=True)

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

    latest = farm_data.iloc[-1]

    st.markdown("### " + T("Latest Soil Readings", "أحدث قراءات التربة"))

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

    st.markdown("### " + T("Monitoring Trends", "اتجاهات القياسات"))

    chart_data = farm_data.rename(columns={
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
        st.plotly_chart(fig_ec, use_container_width=True)

    with col2:
        fig_moisture = px.line(
            chart_data,
            x=T("Time", "الوقت"),
            y=T("Soil Moisture", "رطوبة التربة"),
            markers=True,
            title=T("Soil Moisture Trend", "اتجاه رطوبة التربة")
        )
        fig_moisture.update_layout(height=320)
        st.plotly_chart(fig_moisture, use_container_width=True)

    st.markdown("### " + T("Reading History", "سجل القراءات"))

    st.dataframe(chart_data, use_container_width=True, hide_index=True)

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
            T("Pending", "قيد الانتظار"),
            T("Pending", "قيد الانتظار"),
            T("Pending", "قيد الانتظار"),
            T("Pending", "قيد الانتظار"),
            T("Pending", "قيد الانتظار")
        ]
    })

    st.dataframe(testing, use_container_width=True, hide_index=True)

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
            T("Status", "الحالة"): [T("Pending", "قيد الانتظار")] * 5
        })

        st.dataframe(fluorescence, use_container_width=True, hide_index=True)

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
            T("Status", "الحالة"): [T("Pending", "قيد الانتظار")] * 5
        })

        st.dataframe(acoustic, use_container_width=True, hide_index=True)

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

    st.dataframe(observation_log, use_container_width=True, hide_index=True)

    st.warning(T(
        "CoastGuard does not currently provide validated automatic oil-spill detection, boat classification or dugong detection.",
        "لا يوفر حارس الساحل حالياً كشفاً آلياً معتمداً للتسربات النفطية أو تصنيف القوارب أو كشف حيوان الأطوم."
    ))


# ==================================================
# 4. AL DHAFRA & TESTING
# ==================================================

elif page == "testing":

    st.subheader(T("Al Dhafra Region & Testing", "منطقة الظفرة والاختبارات"))

    st.write(T(
        "Project geographic focus: Al Dhafra Region, particularly Al Mirfa.",
        "النطاق الجغرافي للمشروع: منطقة الظفرة، وخاصة مدينة المرفأ."
    ))

    st.markdown("### 📍 " + T("Al Mirfa Reference Map", "الخريطة المرجعية للمرفأ"))

    map_data = pd.DataFrame({
        "latitude": [AL_MIRFA_LAT],
        "longitude": [AL_MIRFA_LON]
    })

    st.map(
        map_data,
        latitude="latitude",
        longitude="longitude",
        zoom=11,
        height=400
    )

    st.caption(T(
        "Reference location for Al Mirfa town, not an actual sensor deployment site.",
        "موقع مرجعي لمدينة المرفأ، وليس موقعاً فعلياً لتركيب المستشعرات."
    ))

    st.divider()

    st.markdown("### " + T("Prototype Testing Tracker", "متابعة اختبارات النموذج الأولي"))

    test_data = pd.DataFrame({
        T("Module", "الوحدة"): [
            "Hardware",
            "FarmGuard",
            "CoastGuard",
            "Dashboard",
            "External Testing"
        ],
        T("Testing Activity", "نشاط الاختبار"): [
            T("ESP32 and sensor connections", "توصيلات ESP32 والمستشعرات"),
            T("EC and moisture calibration", "معايرة EC والرطوبة"),
            T("Controlled coastal experiments", "تجارب ساحلية مضبوطة"),
            T("Data display and integration", "عرض البيانات والتكامل"),
            T("Feedback from two external testers", "ملاحظات شخصين للاختبار الخارجي")
        ],
        T("Status", "الحالة"): [
            T("Pending", "قيد الانتظار"),
            T("Pending", "قيد الانتظار"),
            T("Pending", "قيد الانتظار"),
            T("Interface developed", "تم تطوير الواجهة"),
            T("Pending", "قيد الانتظار")
        ]
    })

    st.dataframe(test_data, use_container_width=True, hide_index=True)

    st.divider()

    st.markdown("### " + T("Evidence Collection", "جمع الأدلة"))

    st.write(T(
        "Testing videos, permitted photographs, sensor results and stakeholder feedback will be documented as the project develops.",
        "سيتم توثيق مقاطع الاختبار والصور المصرح بها ونتائج المستشعرات وملاحظات الجهات المعنية مع تقدم المشروع."
    ))

    st.caption("NXTGEN | Nasma Al-Khayr | نسمة الخير")


# ---------------- FOOTER ----------------

st.divider()

st.caption(
    T(
        "NXTGEN | Nasma Al-Khayr | Tatweer Hackathon Edition 2",
        "NXTGEN | نسمة الخير | تحدي تطوير للابتكار - النسخة الثانية"
    )
)

