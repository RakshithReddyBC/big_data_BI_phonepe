
import streamlit as st
import pandas as pd
import plotly.express as px
from pathlib import Path

st.set_page_config(
    page_title="PhonePe India Analytics",
    page_icon="📊",
    layout="wide"
)

st.title("India Digital Payments Analytics")
st.caption("PhonePe Pulse | Quarterly payment trends | 2018–2026")

# Load Gold datasets
DATA = Path("data/gold")

quarterly = pd.read_csv(DATA / "india_quarterly_kpis.csv")
states = pd.read_csv(DATA / "state_performance.csv")
categories = pd.read_csv(DATA / "category_performance.csv")
category_trend = pd.read_csv(DATA / "category_quarterly_trend.csv")
yearly = pd.read_csv(DATA / "india_yearly_summary.csv")

# Filters
st.sidebar.header("Filters")

years = sorted(quarterly["year"].unique())

selected_years = st.sidebar.multiselect(
    "Select years",
    years,
    default=years
)

if not selected_years:
    st.warning("Please select at least one year.")
    st.stop()

filtered = quarterly[
    quarterly["year"].isin(selected_years)
]

filtered_category = category_trend[
    category_trend["year"].isin(selected_years)
]

# Latest available quarter
latest = filtered.iloc[-1]
st.subheader("Key Performance Indicators")

c1, c2, c3, c4 = st.columns(4)

c1.metric(
    "Latest Transaction Count",
    f"{latest['total_transactions']:,.0f}"
)

c2.metric(
    "Latest Transaction Value",
    f"₹{latest['total_amount_inr']/1e12:.2f}T"
)

c3.metric(
    "Latest QoQ Growth",
    f"{latest['qoq_growth_pct']:.2f}%"
)

c4.metric(
    "Geographical Entities",
    f"{latest['states_reported']}"
)

st.caption(f"Latest available reporting period: {latest['period']}")

# Quarterly trend
st.subheader("Quarterly Transaction Volume")

fig = px.line(
    filtered,
    x="period",
    y="total_transactions",
    markers=True,
    title="Total Digital Transactions by Quarter",
    labels={
        "period": "Quarter",
        "total_transactions": "Transaction Count"
    }
)
st.plotly_chart(fig, use_container_width=True)

# Transaction amount
st.subheader("Quarterly Transaction Value")

fig = px.bar(
    filtered,
    x="period",
    y="total_amount_inr",
    title="Total Transaction Value",
    labels={
        "period": "Quarter",
        "total_amount_inr": "Transaction Value (INR)"
    }
)
st.plotly_chart(fig, use_container_width=True)

# State performance
st.subheader("Top 10 States by Transaction Count")

top_states = states.nlargest(10, "total_transactions")

fig = px.bar(
    top_states.sort_values("total_transactions"),
    x="total_transactions",
    y="state",
    orientation="h",
    title="Top 10 States",
    labels={
        "total_transactions": "Transaction Count",
        "state": "State"
    }
)
st.plotly_chart(fig, use_container_width=True)

# Category performance
st.subheader("Transaction Category Distribution")

fig = px.pie(
    categories,
    names="category",
    values="total_transactions",
    hole=0.4,
    title="Transactions by Category"
)
st.plotly_chart(fig, use_container_width=True)

# Category trend
st.subheader("Category Trends Over Time")

fig = px.line(
    filtered_category,
    x="period",
    y="transaction_count",
    color="category",
    markers=True,
    title="Quarterly Transaction Count by Category"
)
st.plotly_chart(fig, use_container_width=True)

# Yearly summary
st.subheader("Yearly Performance")

fig = px.bar(
    yearly[yearly["year"].isin(selected_years)],
    x="year",
    y="total_transactions",
    title="Annual Transaction Count",
    labels={
        "year": "Year",
        "total_transactions": "Transaction Count"
    }
)
st.plotly_chart(fig, use_container_width=True)

# Data table
st.subheader("Quarterly Data")

st.dataframe(
    filtered,
    use_container_width=True,
    hide_index=True
)

# Data notes
st.divider()
st.subheader("Data Sources and Notes")

st.markdown("""
- **Source:** PhonePe Pulse public GitHub repository.
- **Geography:** India, state and union territory level.
- **Frequency:** Quarterly.
- **Transaction count:** Aggregated number of transactions.
- **Transaction value:** Aggregated monetary value in INR.
- **Data limitation:** These are aggregated statistics, not individual transaction records.
- **Coverage:** 2018 onwards; latest available quarter depends on the downloaded source.
""")
