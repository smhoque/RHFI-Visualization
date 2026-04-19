import streamlit as st
import pandas as pd
from pathlib import Path

# ----------------------------------------------------
# ⚙️ PAGE CONFIG
# ----------------------------------------------------
st.set_page_config(page_title="RHFI Dashboard", layout="wide")


def load_css():
    st.markdown("""
    <style>

    /* ---------------- APP BACKGROUND ---------------- */
    .stApp {
        background: radial-gradient(circle at top, #0b1220 0%, #050814 100%);
        color: #e5e7eb;
    }

    .block-container {
        padding: 2rem 3rem;
    }

    /* ---------------- SIDEBAR ---------------- */
    section[data-testid="stSidebar"] {
        background: rgba(10, 15, 30, 0.6);
        backdrop-filter: blur(20px);
        border-right: 1px solid rgba(255,255,255,0.08);
    }

    section[data-testid="stSidebar"] * {
        color: #e5e7eb !important;
    }

    /* ---------------- TEXT ---------------- */
    h1 {
        font-size: 3rem !important;
        font-weight: 800;
        color: white;
    }

    p {
        color: #94a3b8;
        font-size: 1.05rem;
    }

    /* ---------------- CARD ---------------- */
    .card {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        padding: 18px;
        border-radius: 16px;
    }

    /* ---------------- METRIC ---------------- */
    div[data-testid="metric-container"] {
        background: rgba(255,255,255,0.04);
        border: 1px solid rgba(255,255,255,0.08);
        padding: 15px;
        border-radius: 14px;
    }

    /* ---------------- BUTTON ---------------- */
    .stButton button {
        background: linear-gradient(135deg, #4f46e5, #3b82f6);
        border-radius: 10px;
        color: white;
        border: none;
        padding: 0.5em 1.2em;
        font-weight: 600;
    }

    /* ---------------- IMAGE ---------------- */
    img {
        border-radius: 18px;
        box-shadow: 0 20px 40px rgba(0,0,0,0.4);
    }

    </style>
    """, unsafe_allow_html=True)


load_css()


@st.cache_data
def load_data():
    try:
        df = pd.read_csv("data/final_dataset.csv")
    except FileNotFoundError:
        base = Path(__file__).resolve().parents[1]
        df = pd.read_csv(base / "data" / "final_dataset.csv")

    return df.drop_duplicates().sort_values(["RegionName", "Year"])


df = load_data()


def hero_section():
    st.markdown("""
    <div style="
        background: linear-gradient(135deg, rgba(15,23,42,0.9), rgba(3,7,18,0.95)),
                    url('https://images.unsplash.com/photo-1501183638710-841dd1904471?auto=format&fit=crop&w=1600&q=80');
        background-size: cover;
        background-position: center;
        padding: 4rem;
        border-radius: 22px;
        margin-bottom: 2rem;
    ">
        <h1>🏡 RHFI Intelligence Dashboard</h1>
        <p style="max-width:650px;">
        Regional Housing Financial Index — analyze affordability,
        market pressure, and financial risk across U.S. regions.
        </p>
    </div>
    """, unsafe_allow_html=True)


hero_section()


col1, col2 = st.columns([1.2, 1])

with col1:
    st.markdown("""
    <div class="card">
    
    ### 📊 What this dashboard provides

    - 📈 Price & Rent trends  
    - 🗺️ Regional risk comparison  
    - 📉 Affordability indicators  
    - 🔮 Forecasting insights  

    <br>
    Transform raw housing data into <b>decision-ready insights</b>.
    
    </div>
    """, unsafe_allow_html=True)

    if st.button("🚀 Start Exploring"):
        st.success("Use the sidebar to navigate")

with col2:
    st.image("images/images.jpg", use_container_width=True)


st.markdown("## 📌 Quick Overview")

m1, m2, m3, m4 = st.columns(4)

m1.metric("Regions", df["RegionName"].nunique())
m2.metric("Years", df["Year"].nunique())
m3.metric("Records", len(df))
m4.metric("Indicators", "7 Key Metrics")


st.markdown("---")

c1, c2, c3 = st.columns(3)

c1.markdown("""
<div class="card">
<b>📉 Trend</b><br>
RHFI shows gradual stabilization across most regions.
</div>
""", unsafe_allow_html=True)

c2.markdown("""
<div class="card">
<b>⚡ Shock</b><br>
2020 marks a structural housing disruption.
</div>
""", unsafe_allow_html=True)

c3.markdown("""
<div class="card">
<b>💰 Affordability</b><br>
Price-to-rent ratios show improving balance.
</div>
""", unsafe_allow_html=True)

st.markdown("---")

with st.expander("ℹ️ About the RHFI Dataset"):
    st.markdown("""
    **Data Sources:**
    - Zillow Home Value Index  
    - Zillow Rent Index  
    - U.S. Census Income  
    - Labor Market Data  

    **Derived Metrics:**
    - Price-to-Income  
    - Price Growth  
    - Rent Growth  
    - Inventory Change  

    **Goal:**  
    Measure affordability, risk, and market pressure.
    """)
