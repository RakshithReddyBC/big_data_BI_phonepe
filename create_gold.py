
import pandas as pd
from pathlib import Path

# Load Silver data
state = pd.read_csv("data/silver/phonepe_state_quarterly.csv")
category = pd.read_csv("data/silver/phonepe_category_quarterly.csv")

# Create Gold folder
Path("data/gold").mkdir(parents=True, exist_ok=True)

# -------------------------------
# 1. CLEAN AND PREPARE DATA
# -------------------------------

state["state"] = state["state"].str.title()
category["category"] = category["category"].str.title()

state["transaction_count"] = pd.to_numeric(
    state["transaction_count"], errors="coerce"
)
state["transaction_amount_inr"] = pd.to_numeric(
    state["transaction_amount_inr"], errors="coerce"
)

category["transaction_count"] = pd.to_numeric(
    category["transaction_count"], errors="coerce"
)

# Remove invalid records
state = state.dropna()
category = category.dropna()

# Quarter label
state["period"] = (
    state["year"].astype(str) + "-Q" +
    state["quarter"].astype(str)
)

category["period"] = (
    category["year"].astype(str) + "-Q" +
    category["quarter"].astype(str)
)

# -------------------------------
# 2. INDIA QUARTERLY KPIs
# -------------------------------

quarterly = (
    state.groupby(["year", "quarter"], as_index=False)
    .agg(
        total_transactions=("transaction_count", "sum"),
        total_amount_inr=("transaction_amount_inr", "sum"),
        states_reported=("state", "nunique")
    )
)

quarterly["period"] = (
    quarterly["year"].astype(str) + "-Q" +
    quarterly["quarter"].astype(str)
)

quarterly = quarterly.sort_values(["year", "quarter"])

quarterly["qoq_growth_pct"] = (
    quarterly["total_transactions"].pct_change() * 100
)

# -------------------------------
# 3. STATE PERFORMANCE
# -------------------------------

state_summary = (
    state.groupby("state", as_index=False)
    .agg(
        total_transactions=("transaction_count", "sum"),
        total_amount_inr=("transaction_amount_inr", "sum"),
        average_quarterly_transactions=("transaction_count", "mean")
    )
    .sort_values("total_transactions", ascending=False)
)

# -------------------------------
# 4. CATEGORY PERFORMANCE
# -------------------------------

category_summary = (
    category.groupby("category", as_index=False)
    .agg(
        total_transactions=("transaction_count", "sum")
    )
    .sort_values("total_transactions", ascending=False)
)

category_trend = (
    category.groupby(["year", "quarter", "category"], as_index=False)
    ["transaction_count"].sum()
)

category_trend["period"] = (
    category_trend["year"].astype(str) + "-Q" +
    category_trend["quarter"].astype(str)
)

# -------------------------------
# 5. YEARLY SUMMARY
# -------------------------------

yearly = (
    state.groupby("year", as_index=False)
    .agg(
        total_transactions=("transaction_count", "sum"),
        total_amount_inr=("transaction_amount_inr", "sum"),
        states_reported=("state", "nunique")
    )
)

# -------------------------------
# 6. SAVE GOLD FILES
# -------------------------------

quarterly.to_csv(
    "data/gold/india_quarterly_kpis.csv", index=False
)

state_summary.to_csv(
    "data/gold/state_performance.csv", index=False
)

category_summary.to_csv(
    "data/gold/category_performance.csv", index=False
)

category_trend.to_csv(
    "data/gold/category_quarterly_trend.csv", index=False
)

yearly.to_csv(
    "data/gold/india_yearly_summary.csv", index=False
)

# -------------------------------
# 7. DISPLAY RESULTS
# -------------------------------

print("\n========== GOLD LAYER COMPLETED ==========")

print("\nQUARTERLY KPI DATA:")
print(quarterly.tail())

print("\nTOP 10 STATES:")
print(state_summary.head(10))

print("\nCATEGORY PERFORMANCE:")
print(category_summary)

print("\nYEARLY SUMMARY:")
print(yearly)

print("\nGold files saved successfully.")
