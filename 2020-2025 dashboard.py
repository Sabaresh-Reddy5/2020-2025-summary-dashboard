import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go

# ----------------------------------
# PAGE CONFIG
# ----------------------------------
st.set_page_config(
    page_title="Industry Inflation Dashboard",
    page_icon="📈",
    layout="wide"
)

# ----------------------------------
# LOAD DATA
# ----------------------------------
@st.cache_data
def load_data():
    return pd.read_csv(
        r"C:\Users\User\Desktop\Project\industry_dataset_2020_2025_modified.csv"
    )

df = load_data()

# ----------------------------------
# SIDEBAR
# ----------------------------------
st.sidebar.title("Filters")

states = ["All"] + sorted(df["state"].unique().tolist())
years = ["All"] + sorted(df["year"].unique().tolist())

selected_state = st.sidebar.selectbox(
    "State",
    states
)

selected_year = st.sidebar.selectbox(
    "Year",
    years
)

# ----------------------------------
# APPLY FILTERS
# ----------------------------------
filtered = df.copy()

if selected_state != "All":
    filtered = filtered[
        filtered["state"] == selected_state
    ]

if selected_year != "All":
    filtered = filtered[
        filtered["year"] == selected_year
    ]

# ----------------------------------
# TITLE
# ----------------------------------
st.title("📊 Industry Inflation Analysis Dashboard (2020-2025)")
st.markdown("---")

# ----------------------------------
# KPI CARDS
# ----------------------------------
col1,col2,col3,col4 = st.columns(4)

col1.metric(
    "Average Inflation %",
    round(filtered["inflation_rate"].mean(),2)
)

col2.metric(
    "Avg Food Cost",
    round(filtered["food_index"].mean(),2)
)

col3.metric(
    "Avg Fuel Cost",
    round(filtered["fuel_index"].mean(),2)
)

col4.metric(
    "Avg Real Estate",
    round(filtered["real_estate_index"].mean(),2)
)

st.markdown("---")

# ----------------------------------
# YEARLY SUMMARY
# ----------------------------------
summary = (
    filtered.groupby("year")
    .agg({
        "food_index":"mean",
        "medical_index":"mean",
        "fuel_index":"mean",
        "real_estate_index":"mean",
        "gold_24k_price":"mean",
        "silver_hallmark_price":"mean",
        "inflation_rate":"mean"
    })
    .reset_index()
)

# ----------------------------------
# REAL ESTATE
# ----------------------------------
st.subheader("🏠 Real Estate Trend")

fig = px.area(
    summary,
    x="year",
    y="real_estate_index",
    title="Real Estate Growth Over Time",
    markers=True
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Real Estate Value"
)

st.plotly_chart(fig,use_container_width=True)

# ----------------------------------
# MEDICAL
# ----------------------------------
st.subheader("🏥 Medical Industry Trend")

fig = px.line(
    summary,
    x="year",
    y="medical_index",
    markers=True
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Medical Cost Level"
)

st.plotly_chart(fig,use_container_width=True)

# ----------------------------------
# FOOD
# ----------------------------------
st.subheader("🍔 Food Industry Trend")

fig = px.bar(
    summary,
    x="year",
    y="food_index"
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Food Price Level"
)

st.plotly_chart(fig,use_container_width=True)

# ----------------------------------
# FUEL
# ----------------------------------
st.subheader("⛽ Fuel Trend")

fig = px.line(
    summary,
    x="year",
    y="fuel_index",
    markers=True
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Fuel Price Level"
)

st.plotly_chart(fig,use_container_width=True)

# ----------------------------------
# GOLD
# ----------------------------------
st.subheader("🥇 Gold Price Trend")

fig = px.area(
    summary,
    x="year",
    y="gold_24k_price"
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Gold Price (₹)"
)

st.plotly_chart(fig,use_container_width=True)

# ----------------------------------
# SILVER
# ----------------------------------
st.subheader("🥈 Silver Price Trend")

fig = px.line(
    summary,
    x="year",
    y="silver_hallmark_price",
    markers=True
)

fig.update_layout(
    xaxis_title="Year",
    yaxis_title="Silver Price (₹)"
)

st.plotly_chart(fig,use_container_width=True)

# ----------------------------------
# STATE COMPARISON
# ----------------------------------
st.subheader("🏛 State Comparison")

state_summary = (
    filtered.groupby("state")
    .agg({
        "real_estate_index":"mean"
    })
    .reset_index()
)

fig = px.bar(
    state_summary,
    x="state",
    y="real_estate_index",
    color="real_estate_index"
)

fig.update_layout(
    xaxis_title="State",
    yaxis_title="Real Estate Value"
)

st.plotly_chart(fig,use_container_width=True)

# ----------------------------------
# HEATMAP
# ----------------------------------
st.subheader("🔥 Correlation Heatmap")

corr = filtered[
    [
        "food_index",
        "medical_index",
        "fuel_index",
        "real_estate_index",
        "gold_24k_price",
        "silver_hallmark_price",
        "inflation_rate"
    ]
].corr()

heatmap = px.imshow(
    corr,
    text_auto=True,
    aspect="auto"
)

st.plotly_chart(
    heatmap,
    use_container_width=True
)

# ----------------------------------
# SCATTER
# ----------------------------------
st.subheader("📍 Inflation vs GDP")

fig = px.scatter(
    filtered,
    x="gdp_crore",
    y="inflation_rate",
    color="state",
    size="population",
    hover_name="city"
)

fig.update_layout(
    xaxis_title="GDP (Crore)",
    yaxis_title="Inflation Rate (%)"
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ----------------------------------
# RADAR CHART
# ----------------------------------
st.subheader("🎯 Industry Radar Analysis")

latest = (
    filtered
    .groupby("year")
    .mean(numeric_only=True)
    .reset_index()
    .sort_values("year")
    .iloc[-1]
)

categories = [
    "Food",
    "Medical",
    "Fuel",
    "Real Estate",
    "Gold",
    "Silver"
]

values = [
    latest["food_index"],
    latest["medical_index"],
    latest["fuel_index"],
    latest["real_estate_index"],
    latest["gold_24k_price"],
    latest["silver_hallmark_price"]
]

radar = go.Figure()

radar.add_trace(
    go.Scatterpolar(
        r=values,
        theta=categories,
        fill="toself"
    )
)

radar.update_layout(
    polar=dict(radialaxis=dict(visible=True)),
    showlegend=False
)

st.plotly_chart(
    radar,
    use_container_width=True
)

# ----------------------------------
# PIE CHART
# ----------------------------------
st.subheader("📦 Industry Share")

pie_df = pd.DataFrame({
    "Industry":[
        "Food",
        "Medical",
        "Fuel",
        "Real Estate"
    ],
    "Value":[
        filtered["food_index"].mean(),
        filtered["medical_index"].mean(),
        filtered["fuel_index"].mean(),
        filtered["real_estate_index"].mean()
    ]
})

fig = px.pie(
    pie_df,
    names="Industry",
    values="Value",
    hole=0.45
)

st.plotly_chart(
    fig,
    use_container_width=True
)

# ----------------------------------
# DATA TABLE
# ----------------------------------
st.subheader("📋 Filtered Dataset")

st.dataframe(
    filtered,
    use_container_width=True
)


csv = filtered.to_csv(index=False)

st.download_button(
    "⬇ Download Filtered CSV",
    csv,
    "filtered_dataset.csv",
    "text/csv"
)