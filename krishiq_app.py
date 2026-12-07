import streamlit as st

st.set_page_config(
    page_title="KRISHIQ | Agricultural Intelligence",
    page_icon="🌱",
    layout="wide",
    initial_sidebar_state="expanded"
)

# ---------- DESIGN ----------
st.markdown("""
<style>
@import url('https://fonts.googleapis.com/css2?family=DM+Sans:wght@400;500;600;700;800&display=swap');

html, body, [class*="css"] {
    font-family: 'DM Sans', sans-serif;
}

.stApp {
    background: #F4F8F3;
}

.block-container {
    padding-top: 1.5rem;
    padding-bottom: 3rem;
    max-width: 1450px;
}

[data-testid="stSidebar"] {
    background: #102F24;
}

[data-testid="stSidebar"] * {
    color: #F2F8F2 !important;
}

[data-testid="stSidebar"] [data-testid="stRadio"] label {
    padding: 8px 4px;
}

.hero {
    background: linear-gradient(115deg, #123F2D, #28744B);
    border-radius: 24px;
    padding: 42px;
    color: white;
    margin-bottom: 28px;
}

.hero h1 {
    color: white;
    font-size: 48px;
    font-weight: 800;
    margin-bottom: 8px;
}

.hero p {
    color: #DCEFE1;
    font-size: 17px;
}

.hero-tag {
    display: inline-block;
    padding: 7px 13px;
    background: #ffffff20;
    border: 1px solid #ffffff50;
    border-radius: 30px;
    font-size: 12px;
    letter-spacing: 1px;
    margin-bottom: 16px;
}

.section-title {
    color: #173D2B;
    font-size: 23px;
    font-weight: 800;
    margin: 20px 0 12px 0;
}

.sensor-card {
    background: white;
    border: 1px solid #E1EAE0;
    border-radius: 17px;
    padding: 20px;
    min-height: 130px;
    box-shadow: 0 4px 15px #173d2b0a;
}

.sensor-label {
    color: #718477;
    font-size: 13px;
    font-weight: 600;
}

.sensor-value {
    color: #173D2B;
    font-size: 29px;
    font-weight: 800;
    margin-top: 12px;
}

.module-card {
    background: white;
    border: 1px solid #E1EAE0;
    border-radius: 18px;
    padding: 23px;
    min-height: 175px;
    box-shadow: 0 4px 15px #173d2b0a;
}

.module-icon {
    font-size: 27px;
}

.module-card h3 {
    color: #173D2B;
    font-size: 18px;
    margin: 12px 0 6px 0;
}

.module-card p {
    color: #718477;
    font-size: 13px;
}

.footer {
    color: #819184;
    text-align: center;
    font-size: 12px;
    padding-top: 35px;
}
</style>
""", unsafe_allow_html=True)

# ---------- SIDEBAR ----------
st.sidebar.markdown("""
<div style="padding:16px 5px 25px 5px;">
    <div style="font-size:32px;">🌱</div>
    <div style="font-size:25px;font-weight:800;letter-spacing:1px;">
        KRISHIQ
    </div>
    <div style="font-size:11px;color:#B8D5C1;">
        AGRICULTURAL INTELLIGENCE
    </div>
</div>
""", unsafe_allow_html=True)

page = st.sidebar.radio(
    "NAVIGATION",
    [
        "Dashboard",
        "Plant Monitoring",
        "AI Disease Detection",
        "Quantum Lab",
        "Crop Yield Prediction",
        "About KRISHIQ"
    ]
)

st.sidebar.markdown("---")
st.sidebar.caption("AI  •  IoT  •  QUANTUM")

# ---------- DASHBOARD ----------
if page == "Dashboard":

    st.markdown("""
    <div class="hero">
        <div class="hero-tag">NEXT GENERATION AGRICULTURE</div>
        <h1>KRISHIQ</h1>
        <p>
        Quantum Enhanced Artificial Intelligence<br>
        for Plant Disease and Crop Yield Prediction
        </p>
        <div style="margin-top:25px;font-size:14px;color:#E4F2E6;">
            INTELLIGENT AGRICULTURE. SMARTER DECISIONS.
        </div>
    </div>
    """, unsafe_allow_html=True)

    st.markdown(
        '<div class="section-title">Agricultural Overview</div>',
        unsafe_allow_html=True
    )

    a, b, c, d = st.columns(4)

    cards = [
        ("🌡️", "TEMPERATURE", "-- °C"),
        ("💧", "AIR HUMIDITY", "-- %"),
        ("🌱", "SOIL MOISTURE", "-- %"),
        ("☀️", "LIGHT INTENSITY", "--")
    ]

    for col, item in zip([a, b, c, d], cards):
        with col:
            st.markdown(f"""
            <div class="sensor-card">
                <div style="font-size:23px;">{item[0]}</div>
                <div class="sensor-label">{item[1]}</div>
                <div class="sensor-value">{item[2]}</div>
            </div>
            """, unsafe_allow_html=True)

    st.caption("Sensor readings will appear here after live Arduino integration.")

    st.markdown(
        '<div class="section-title">KRISHIQ Intelligence Modules</div>',
        unsafe_allow_html=True
    )

    left, right = st.columns(2)

    with left:
        st.markdown("""
        <div class="module-card">
            <div class="module-icon">🌿</div>
            <h3>Plant Monitoring</h3>
            <p>Monitor environmental conditions through IoT sensors.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        <div class="module-card">
            <div class="module-icon">⚛️</div>
            <h3>Quantum Computing Lab</h3>
            <p>Explore quantum circuits and simulations using Qiskit.</p>
        </div>
        """, unsafe_allow_html=True)

    with right:
        st.markdown("""
        <div class="module-card">
            <div class="module-icon">🧠</div>
            <h3>AI Disease Detection</h3>
            <p>Analyse tomato leaf images using artificial intelligence.</p>
        </div>
        """, unsafe_allow_html=True)

        st.write("")

        st.markdown("""
        <div class="module-card">
            <div class="module-icon">🌾</div>
            <h3>Crop Yield Prediction</h3>
            <p>Explore data-driven agricultural yield estimation.</p>
        </div>
        """, unsafe_allow_html=True)

# ---------- OTHER PAGES ----------
elif page == "Plant Monitoring":
    st.title("🌿 Plant Monitoring")
    st.write("IoT-powered environmental monitoring.")
    st.info("Arduino sensor integration will be connected here.")

elif page == "AI Disease Detection":
    st.title("🧠 AI Plant Doctor")
    st.write("Upload a tomato leaf image for AI analysis.")

    uploaded = st.file_uploader(
        "Upload a tomato leaf image",
        type=["jpg", "jpeg", "png"]
    )

    if uploaded:
        st.image(uploaded, caption="Uploaded leaf", width=350)
        st.info("Next, we will connect your trained or selected AI model.")

elif page == "Quantum Lab":
    st.title("⚛️ Quantum Computing Laboratory")
    st.write("Explore quantum computing with Qiskit.")
    st.info("Next, we will build and visualise your first quantum circuit.")

elif page == "Crop Yield Prediction":
    st.title("🌾 Crop Yield Intelligence")
    st.write("Agricultural data analysis and crop yield estimation.")
    st.info("The prediction module will be developed in a later stage.")

elif page == "About KRISHIQ":
    st.title("About KRISHIQ")

    st.markdown("""
    **KRISHIQ** is an agricultural intelligence project
    combining three technology areas:

    - Artificial Intelligence
    - Internet of Things
    - Quantum Computing

    **Our objectives**

    1. Monitor plant-growing conditions.
    2. Explore AI-based plant disease detection.
    3. Experiment with quantum computing through Qiskit.
    4. Develop crop yield prediction capabilities.
    """)

st.markdown("""
<div class="footer">
    KRISHIQ | AGRICULTURAL INTELLIGENCE PLATFORM
</div>
""", unsafe_allow_html=True)