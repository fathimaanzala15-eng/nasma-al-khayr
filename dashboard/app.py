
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


# ---------------- PROJECT DATA ----------------

farm_data = pd.DataFrame({
    "Time": ["08:00", "09:00", "10:00", "11:00", "12:00"],
    "Soil EC": [2.4, 2.6, 2.8, 3.1, 3.0],
    "Soil Moisture": [34, 33, 32, 30, 31]
})

AL_MIRFA_LAT = 24.09616
AL_MIRFA_LON = 53.48707


# ---------------- NAVIGATION ----------------

pages = {
    "overview": T("Overview", "نظرة عامة"),
    "farmguard": T("FarmGuard", "حارس المزرعة"),
    "coastguard": T("CoastGuard", "حارس الساحل"),
    "testing": T("Al Dhafra & Testing", "الظفرة والاختبارات")
}

selected_page = st.sidebar.radio(
    T("NAVIGATION", "القائمة الرئيسية"),
    list(pages.values())
)

page = next(
    key for key, value in pages.items()
    if value == selected_page
)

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

    st.subheader(T("Environmental Monitoring Overview", "نظرة عامة على الرصد البيئي"))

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
            st.markdown("### 🌴 FarmGuard | حارس المزرعة")
            st.write(T(
                "Agricultural monitoring using soil electrical conductivity (EC) and moisture measurements.",
                "الرصد الزراعي باستخدام قياسات التوصيل الكهربائي للتربة (EC) ورطوبتها."
            ))
            st.success(T("Dashboard interface developed", "تم تطوير واجهة لوحة التحكم"))
            st.info(T("Sensor connection and calibration pending", "ربط المستشعرات ومعايرتها قيد الانتظار"))

    with right:
        with st.container(border=True):
            st.markdown("### 🌊 CoastGuard | حارس الساحل")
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

    st.subheader(T("🌴 FarmGuard – Agricultural Monitoring", "🌴 حارس المزرعة – الرصد الزراعي"))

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

    st.subheader(T("🌊 CoastGuard – Coastal Monitoring", "🌊 حارس الساحل – الرصد الساحلي"))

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

