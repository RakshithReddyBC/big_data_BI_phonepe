
import pandas as pd

state = pd.read_csv("data/silver/phonepe_state_quarterly.csv")
category = pd.read_csv("data/silver/phonepe_category_quarterly.csv")
gold = pd.read_csv("data/gold/india_quarterly_kpis.csv")

print("========== FINAL DATA VALIDATION ==========")

print("State records:", len(state))
print("Category records:", len(category))
print("Quarterly records:", len(gold))

print("\nMissing values:")
print(state.isnull().sum())

print("\nDuplicate state-quarter records:",
      state.duplicated(["year", "quarter", "state"]).sum())

print("\nDuplicate category-quarter records:",
      category.duplicated(["year", "quarter", "category"]).sum())

print("\nState entities per quarter:")
print(state.groupby(["year", "quarter"])["state"].nunique().describe())

print("\nLatest quarter:")
print(gold.tail(1).to_string(index=False))

print("\n========== VALIDATION COMPLETED ==========")
