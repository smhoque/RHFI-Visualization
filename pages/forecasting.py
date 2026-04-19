import streamlit as st
import pandas as pd
import plotly.express as px

st.set_page_config(page_title="US Housing Dashboard", layout="wide")

st.markdown("""
<style>

/* App background */
.stApp {
    background: radial-gradient(circle at top, #0b1220 0%, #050814 100%);
    color: #e5e7eb;
}

/* Sidebar */
section[data-testid="stSidebar"] {
    background: #0b1020;
    border-right: 1px solid rgba(255,255,255,0.08);
}

/* Sidebar items */
div[role="radiogroup"] > label {
    padding: 12px 14px;
    border-radius: 10px;
    margin: 6px 0;
    font-size: 16px;
    color: #cbd5e1;
    transition: 0.2s;
}

/* Hover */
div[role="radiogroup"] > label:hover {
    background: rgba(255,255,255,0.06);
    cursor: pointer;
}

/* Title inside sidebar */
.sidebar-title {
    font-size: 20px;
    font-weight: 700;
    margin-bottom: 10px;
    color: #e5e7eb;
}

/* Glass effect */
.glass {
    background: rgba(255,255,255,0.05);
    border: 1px solid rgba(255,255,255,0.08);
    padding: 20px;
    border-radius: 16px;
    backdrop-filter: blur(12px);
}

</style>
""", unsafe_allow_html=True)


@st.cache_data
def load_data():
    return pd.read_csv("data/map_dataset.csv")


df = load_data()

with st.sidebar:
    st.markdown("## 🧭 Navigation")

    page = st.radio(
        "",
        ["Home", "Comparison", "Forecasting", "Heatmap", "Indicators", "TimeSeries"],
        label_visibility="collapsed"
    )

if page == "Home":

    st.title("🇺🇸 US Housing Dashboard")
    st.caption("Interactive housing analytics across US states")

    metric = st.selectbox("Select Metric", ["Home_price", "Rent", "Income"])
    year = st.slider("Year", int(df.Year.min()), int(df.Year.max()), int(df.Year.max()))

    df_year = df[df["Year"] == year]

    st.subheader(f"{metric} Across US States - {year}")

    fig = px.choropleth(
        df_year,
        locations="State",
        locationmode="USA-states",
        color=metric,
        scope="usa",
        hover_name="State",
        color_continuous_scale="Viridis"
    )
    fig.update_layout(height=600)
    st.plotly_chart(fig, use_container_width=True)

    # Stats
    st.markdown("### Quick Stats")

    c1, c2, c3 = st.columns(3)
    c1.metric("Avg", round(df_year[metric].mean(), 2))
    c2.metric("Max", round(df_year[metric].max(), 2))
    c3.metric("Min", round(df_year[metric].min(), 2))


elif page == "Comparison":

    st.title("⚖️ Region Comparison")

    st.write(df.head())


elif page == "Forecasting":

    st.title("📈 Forecasting")

    st.line_chart(df.groupby("Year")["Home_price"].mean())


elif page == "Heatmap":

    st.title("🌎 Heatmap View")

    metric = st.selectbox("Metric", ["Home_price", "Rent", "Income"])

    latest = df[df["Year"] == df["Year"].max()]

    fig = px.choropleth(
        latest,
        locations="State",
        locationmode="USA-states",
        color=metric,
        scope="usa",
        color_continuous_scale="Viridis"
    )

    st.plotly_chart(fig, use_container_width=True)


elif page == "Indicators":

    st.title("📊 Indicators")

    st.metric("Avg Home Price", round(df["Home_price"].mean(), 2))


elif page == "TimeSeries":

    st.title("📉 Time Series Analysis")

    state = st.selectbox("Select State", df["State"].unique())

    state_df = df[df["State"] == state]

    st.line_chart(state_df.set_index("Year")["Home_price"])
