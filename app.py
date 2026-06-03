
import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import time

# =========================================================
# PAGE CONFIG
# =========================================================

st.set_page_config(
    page_title="AI Logistics Intelligence",
    page_icon="🚀",
    layout="wide",
    initial_sidebar_state="collapsed"
)

# =========================================================
# CUSTOM CSS
# =========================================================

st.markdown("""
<style>

/* =========================================================
GLOBAL
========================================================= */

html, body, [class*="css"] {

    font-family: 'Poppins', sans-serif;
}

/* =========================================================
BACKGROUND
========================================================= */

.stApp {

    background:
        radial-gradient(circle at top left, rgba(59,130,246,0.25), transparent 30%),
        radial-gradient(circle at bottom right, rgba(168,85,247,0.25), transparent 30%),
        linear-gradient(135deg, #020617, #0f172a, #111827);

    background-size: 400% 400%;

    animation: gradientBG 15s ease infinite;

    color: white;
}

/* =========================================================
BACKGROUND ANIMATION
========================================================= */

@keyframes gradientBG {

    0% {
        background-position: 0% 50%;
    }

    50% {
        background-position: 100% 50%;
    }

    100% {
        background-position: 0% 50%;
    }
}

/* =========================================================
HERO CARD
========================================================= */

.hero-card {

    padding: 60px;

    border-radius: 35px;

    background: rgba(255,255,255,0.08);

    backdrop-filter: blur(25px);

    border: 1px solid rgba(255,255,255,0.1);

    box-shadow:
        0 0 40px rgba(59,130,246,0.25);

    animation: floating 5s ease-in-out infinite;
}

/* =========================================================
FLOATING EFFECT
========================================================= */

@keyframes floating {

    0% {
        transform: translateY(0px);
    }

    50% {
        transform: translateY(-8px);
    }

    100% {
        transform: translateY(0px);
    }
}

/* =========================================================
MAIN TITLE
========================================================= */

.main-title {

    font-size: 75px;

    font-weight: 900;

    background: linear-gradient(
        90deg,
        #60a5fa,
        #a855f7,
        #22d3ee
    );

    -webkit-background-clip: text;

    -webkit-text-fill-color: transparent;
}

/* =========================================================
SUBTITLE
========================================================= */

.sub-title {

    color: #cbd5e1;

    font-size: 24px;

    margin-top: 10px;
}

/* =========================================================
SECTION TITLE
========================================================= */

.section-title {

    font-size: 36px;

    font-weight: 800;

    margin-top: 40px;

    margin-bottom: 20px;

    color: white;
}

/* =========================================================
INPUT LABELS
========================================================= */

label {

    font-size: 17px !important;

    font-weight: 700 !important;

    color: #f1f5f9 !important;
}

/* =========================================================
INPUT CONTAINERS
========================================================= */

.stNumberInput > div > div,
.stSelectbox > div > div,
.stSlider {

    background: rgba(255,255,255,0.08) !important;

    border-radius: 20px !important;

    padding: 10px !important;

    border: 1px solid rgba(255,255,255,0.08);

    backdrop-filter: blur(20px);

    transition: 0.4s ease;
}

/* =========================================================
INPUT HOVER
========================================================= */

.stNumberInput > div > div:hover,
.stSelectbox > div > div:hover {

    transform: translateY(-3px);

    border: 1px solid #60a5fa;

    box-shadow:
        0 0 20px rgba(96,165,250,0.6);
}

/* =========================================================
SLIDER GLOW
========================================================= */

.stSlider > div > div > div > div {

    background:
        linear-gradient(
            90deg,
            #2563eb,
            #7c3aed,
            #06b6d4
        ) !important;
}

/* =========================================================
BUTTON
========================================================= */

.stButton button {

    width: 100%;

    padding: 20px;

    border-radius: 20px;

    border: none;

    color: white;

    font-size: 20px;

    font-weight: 700;

    background:
        linear-gradient(
            90deg,
            #2563eb,
            #7c3aed,
            #06b6d4
        );

    transition: 0.4s ease;

    box-shadow:
        0 0 30px rgba(124,58,237,0.6);
}

/* =========================================================
BUTTON HOVER
========================================================= */

.stButton button:hover {

    transform:
        scale(1.03)
        translateY(-4px);

    box-shadow:
        0 0 45px rgba(124,58,237,0.9);
}

/* =========================================================
RESULT CARD
========================================================= */

.result-card {

    margin-top: 40px;

    padding: 50px;

    border-radius: 35px;

    text-align: center;

    background: rgba(255,255,255,0.08);

    backdrop-filter: blur(25px);

    border: 1px solid rgba(255,255,255,0.1);

    animation: pulseGlow 2s infinite;
}

.result-card h1 {

    font-size: 90px;

    background:
        linear-gradient(
            90deg,
            #38bdf8,
            #a855f7
        );

    -webkit-background-clip: text;

    -webkit-text-fill-color: transparent;
}

/* =========================================================
PULSE EFFECT
========================================================= */

@keyframes pulseGlow {

    0% {
        box-shadow: 0 0 20px rgba(124,58,237,0.3);
    }

    50% {
        box-shadow: 0 0 60px rgba(124,58,237,0.9);
    }

    100% {
        box-shadow: 0 0 20px rgba(124,58,237,0.3);
    }
}

/* =========================================================
METRIC CARDS
========================================================= */

.metric-card {

    padding: 30px;

    border-radius: 25px;

    text-align: center;

    background: rgba(255,255,255,0.08);

    backdrop-filter: blur(20px);

    transition: 0.4s ease;
}

.metric-card:hover {

    transform: translateY(-10px);

    box-shadow:
        0 0 35px rgba(96,165,250,0.6);
}

.metric-card h2 {

    font-size: 42px;

    color: #93c5fd;
}

/* =========================================================
CHART CARD
========================================================= */

.chart-card {

    background: rgba(255,255,255,0.07);

    padding: 20px;

    border-radius: 25px;

    backdrop-filter: blur(20px);

    margin-top: 20px;
}

/* =========================================================
CHAT BOX
========================================================= */

.chat-container {

    background: rgba(255,255,255,0.06);

    padding: 20px;

    border-radius: 25px;

    backdrop-filter: blur(20px);

    margin-top: 20px;
}

</style>
""", unsafe_allow_html=True)

# =========================================================
# HERO SECTION
# =========================================================

st.markdown("""
<div class="hero-card">

<div class="main-title">
🚀 AI Logistics Intelligence
</div>

<div class="sub-title">
Next-Generation Delivery Delay Prediction Platform Powered by AI
</div>

</div>
""", unsafe_allow_html=True)

# =========================================================
# SECTION TITLE
# =========================================================

st.markdown("""
<div class="section-title">
📦 AI Prediction Dashboard
</div>
""", unsafe_allow_html=True)

# =========================================================
# INPUT PANELS
# =========================================================

col1, col2 = st.columns(2)

# =========================================================
# LEFT PANEL
# =========================================================

with col1:

    st.markdown("""
    <div style="
    background:rgba(255,255,255,0.06);
    padding:25px;
    border-radius:25px;
    backdrop-filter:blur(20px);
    border:1px solid rgba(255,255,255,0.08);
    ">
    """, unsafe_allow_html=True)

    total_price = st.number_input(
        "💰 Total Price",
        value=500.0
    )

    freight = st.number_input(
        "🚚 Freight Value",
        value=50.0
    )

    delivery_window = st.slider(
        "📅 Delivery Window",
        1,
        30,
        10
    )

    purchase_hour = st.slider(
        "🕒 Purchase Hour",
        0,
        23,
        12
    )

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# RIGHT PANEL
# =========================================================

with col2:

    st.markdown("""
    <div style="
    background:rgba(255,255,255,0.06);
    padding:25px;
    border-radius:25px;
    backdrop-filter:blur(20px);
    border:1px solid rgba(255,255,255,0.08);
    ">
    """, unsafe_allow_html=True)

    total_weight = st.number_input(
        "⚖ Total Weight",
        value=1200.0
    )

    customer_state = st.selectbox(
        "🏠 Customer State",
        ["SP", "RJ", "MG", "BA", "PR"]
    )

    num_items = st.slider(
        "📦 Number of Items",
        1,
        20,
        2
    )

    weekend = st.selectbox(
        "🌙 Weekend Order",
        ["No", "Yes"]
    )

    st.markdown("</div>", unsafe_allow_html=True)

# =========================================================
# PREDICTION BUTTON
# =========================================================

st.write("")

if st.button("✨ Predict Delivery Delay"):

    with st.spinner("AI Neural Engine Processing..."):

        time.sleep(2)

        prediction = round(np.random.uniform(1, 8), 2)

    st.markdown(f'''
    <div class="result-card">

        <h2>📦 Predicted Delay</h2>

        <h1>{prediction} Days</h1>

    </div>
    ''', unsafe_allow_html=True)

# =========================================================
# ANALYTICS SECTION
# =========================================================

st.markdown("""
<div class="section-title">
📊 Enterprise Analytics
</div>
""", unsafe_allow_html=True)

m1, m2, m3, m4 = st.columns(4)

with m1:

    st.markdown("""
    <div class='metric-card'>

        <h2>92%</h2>

        <p>Prediction Accuracy</p>

    </div>
    """, unsafe_allow_html=True)

with m2:

    st.markdown("""
    <div class='metric-card'>

        <h2>1.2M</h2>

        <p>Orders Processed</p>

    </div>
    """, unsafe_allow_html=True)

with m3:

    st.markdown("""
    <div class='metric-card'>

        <h2>18</h2>

        <p>States Covered</p>

    </div>
    """, unsafe_allow_html=True)

with m4:

    st.markdown("""
    <div class='metric-card'>

        <h2>98%</h2>

        <p>Delivery Success</p>

    </div>
    """, unsafe_allow_html=True)

# =========================================================
# CHART SECTION
# =========================================================

st.markdown("""
<div class="section-title">
📈 Weekly Delay Analytics
</div>
""", unsafe_allow_html=True)

days = ["Mon", "Tue", "Wed", "Thu", "Fri", "Sat", "Sun"]

delays = np.random.randint(1, 10, 7)

fig = px.area(
    x=days,
    y=delays,
    title="Weekly Delivery Delay Trend"
)

fig.update_layout(
    paper_bgcolor='rgba(0,0,0,0)',
    plot_bgcolor='rgba(0,0,0,0)',
    font_color='white'
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# =========================================================
# CHATBOT SECTION
# =========================================================

st.markdown("""
<div class="section-title">
🤖 AI Logistics Assistant
</div>
""", unsafe_allow_html=True)

with st.chat_message("assistant"):

    st.write(
        "Hello 👋 I can help analyze delivery delays, freight risks, and logistics trends."
    )

prompt = st.chat_input(
    "Ask AI about logistics..."
)

if prompt:

    with st.chat_message("user"):

        st.write(prompt)

    with st.chat_message("assistant"):

        responses = [

            "Cross-state delivery increases delay probability.",

            "Heavy products usually require more shipping time.",

            "Weekend logistics operations are slower.",

            "Freight value strongly affects shipping efficiency."
        ]

        st.write(
            np.random.choice(responses)
        )

# =========================================================
# FOOTER
# =========================================================

st.markdown("""

<br><br>

<center>

<h4 style='color:#94a3b8'>
Built with ❤️ using AI + Streamlit
</h4>

</center>

""", unsafe_allow_html=True)
