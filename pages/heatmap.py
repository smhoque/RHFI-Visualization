import streamlit as st
import pandas as pd
import numpy as np
import plotly.express as px
import plotly.graph_objects as go
from pathlib import Path

st.set_page_config(page_title="Zillow Pro Dashboard", layout="wide")

st.markdown("""
<style>

/* MAIN BACKGROUND */
.stApp {
    background: radial-gradient(circle at top, #0b1220 0%, #050814 100%);
    color: #e5e7eb;
}

/* TITLE STYLE */
h1, h2, h3 {
    color: #f8fafc;
    font-weight: 600;
}

/* MAIN CONTAINER */
.block-container {
    padding: 2rem 2.5rem;
}

/* ---------------- SIDEBAR ---------------- */
section[data-testid="stSidebar"] {
    background: rgba(255,255,255,0.04);
    backdrop-filter: blur(12px);
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Sidebar title spacing */
section[data-testid="stSidebar"] h1,
section[data-testid="stSidebar"] h2,
section[data-testid="stSidebar"] h3 {
    color: #f8fafc;
}

/* Sidebar widgets spacing */
section[data-testid="stSidebar"] .stSlider,
section[data-testid="stSidebar"] .stSelectbox {
    background: rgba(255,255,255,0.03);
    padding: 12px;
    border-radius: 12px;
    border: 1px solid rgba(255,255,255,0.08);
    margin-bottom: 15px;
}

/* Divider look */
.sidebar-divider {
    height: 1px;
    background: rgba(255,255,255,0.08);
    margin: 15px 0;
}

/* Metric cards */
div[data-testid="stMetric"] {
    background: rgba(255,255,255,0.05);
    border-radius: 14px;
    padding: 12px;
    border: 1px solid rgba(255,255,255,0.08);
}

</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    try:
        df = pd.read_csv("data/map_dataset.csv")
    except FileNotFoundError:
        base = Path(__file__).resolve().parents[1]
        df = pd.read_csv(base / "data" / "map_dataset.csv")

    df.columns = df.columns.str.strip()
    return df


df = load_data()

df["State"] = df["State"].astype(str)
df = df[df["State"].str.len() == 2]

years = sorted(df["Year"].unique())

st.title("🏡 Analytics Dashboard")
st.caption("Affordability • Prices • Rent • Income • Heatmap Insights")

with st.sidebar:
    st.markdown("## 🏠 Zillow Controls")

    st.markdown("### 📅 Time Selection")
    year = st.slider("Select Year", min(years), max(years), max(years))

    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)

    st.markdown("### 📊 Base Metrics")
    metric = st.selectbox(
        "Base Metric",
        ["Home_price", "Rent", "Income"]
    )

    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)

    st.markdown("### 🌎 Heatmap Settings")
    color_metric = st.selectbox(
        "Heatmap Metric",
        ["Home_price", "Rent", "Income", "Affordability_Index", "Rent_Burden"]
    )

    st.markdown('<div class="sidebar-divider"></div>', unsafe_allow_html=True)

    st.markdown("### 🧭 Insights Panel")
    st.caption("Use filters above to explore housing patterns across US states.")

df_year = df[df["Year"] == year].copy()

if df_year.empty:
    st.stop()

df_year["Affordability_Index"] = (df_year["Income"] / (df_year["Home_price"] + 1e-9)) * 1000
df_year["Rent_Burden"] = (df_year["Rent"] / (df_year["Income"] + 1e-9)) * 100

st.subheader("🇺🇸 US Housing Heatmap")

if color_metric in ["Affordability_Index", "Income"]:
    colorscale = "Greens"
elif color_metric in ["Rent_Burden", "Home_price", "Rent"]:
    colorscale = "Reds"
else:
    colorscale = "Viridis"

fig = px.choropleth(
    df_year,
    locations="State",
    locationmode="USA-states",
    color=color_metric,
    scope="usa",
    color_continuous_scale=colorscale,
    hover_name="State",
    hover_data={
        "Home_price": ":,.0f",
        "Rent": ":,.0f",
        "Income": ":,.0f",
        "Affordability_Index": ":.2f",
        "Rent_Burden": ":.2f"
    }
)

fig.update_traces(marker_line_color="white", marker_line_width=0.7)

fig.update_layout(
    template="plotly_dark",
    height=650,
    paper_bgcolor="rgba(0,0,0,0)",
    plot_bgcolor="rgba(0,0,0,0)",
    margin=dict(l=0, r=0, t=40, b=0)
)

fig.update_geos(bgcolor="rgba(0,0,0,0)")

st.plotly_chart(fig, use_container_width=True)

st.subheader("📊 Market Overview")

col1, col2, col3, col4 = st.columns(4)

col1.metric("Avg Home Price", f"{df_year['Home_price'].mean():,.0f}")
col2.metric("Avg Rent", f"{df_year['Rent'].mean():,.0f}")
col3.metric("Avg Income", f"{df_year['Income'].mean():,.0f}")
col4.metric("Avg Affordability", f"{df_year['Affordability_Index'].mean():.2f}")


st.subheader("🔥 Market Leaders")

colA, colB = st.columns(2)

with colA:
    st.markdown("### 🔴 Most Expensive States")
    st.dataframe(df_year.nlargest(10, "Home_price")[["State", "Home_price"]],
                 use_container_width=True)

with colB:
    st.markdown("### 🟢 Most Affordable States")
    st.dataframe(df_year.nsmallest(10, "Home_price")[["State", "Home_price"]],
                 use_container_width=True)

st.subheader("📈 State Deep Dive")

state = st.selectbox("Select State", sorted(df["State"].unique()))
state_df = df[df["State"] == state].sort_values("Year")

fig2 = go.Figure()

fig2.add_trace(go.Scatter(x=state_df["Year"], y=state_df["Home_price"], name="Home Price", mode="lines+markers"))
fig2.add_trace(go.Scatter(x=state_df["Year"], y=state_df["Rent"], name="Rent", mode="lines+markers"))
fig2.add_trace(go.Scatter(x=state_df["Year"], y=state_df["Income"], name="Income", mode="lines+markers"))

fig2.update_layout(
    template="plotly_dark",
    height=450,
    title=f"{state} Housing Trends"
)

st.plotly_chart(fig2, use_container_width=True)

st.download_button(
    "⬇️ Download Zillow Dataset (Year View)",
    df_year.to_csv(index=False),
    file_name=f"zillow_snapshot_{year}.csv",
    mime="text/csv"
)
