
import json
import pandas as pd
from pathlib import Path

BASE = Path("data/bronze/pulse/pulse-main/data")

# --------------------------------
# 1. STATE-LEVEL TRANSACTION DATA
# --------------------------------

state_path = BASE / "map/transaction/hover/country/india"

state_rows = []

for file in state_path.glob("*/*.json"):
    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    year = int(file.parent.name)
    quarter = int(file.stem)

    records = data.get("data", {}).get("hoverDataList", [])

    for record in records:
        metrics = record.get("metric", [])

        total = next(
            (m for m in metrics if m.get("type") == "TOTAL"),
            None
        )

        if total:
            state_rows.append({
                "year": year,
                "quarter": quarter,
                "state": record.get("name"),
                "transaction_count": total.get("count", 0),
                "transaction_amount_inr": total.get("amount", 0)
            })

state_df = pd.DataFrame(state_rows)

# --------------------------------
# 2. TRANSACTION CATEGORY DATA
# --------------------------------

category_path = BASE / "aggregated/transaction/country/india"

category_rows = []

for file in category_path.glob("*/*.json"):
    with open(file, encoding="utf-8") as f:
        data = json.load(f)

    year = int(file.parent.name)
    quarter = int(file.stem)

    records = data.get("data", {}).get("transactionData", [])

    for record in records:
        instruments = record.get("paymentInstruments", [])

        total = next(
            (m for m in instruments if m.get("type") == "TOTAL"),
            None
        )

        if total:
            category_rows.append({
                "year": year,
                "quarter": quarter,
                "category": record.get("name"),
                "transaction_count": total.get("count", 0)
            })

category_df = pd.DataFrame(category_rows)

# --------------------------------
# 3. SAVE CSV FILES
# --------------------------------

Path("data/silver").mkdir(parents=True, exist_ok=True)

state_df.to_csv(
    "data/silver/phonepe_state_quarterly.csv",
    index=False
)

category_df.to_csv(
    "data/silver/phonepe_category_quarterly.csv",
    index=False
)

# --------------------------------
# 4. DISPLAY RESULTS
# --------------------------------

print("\n========== PHONEPE CONVERSION COMPLETED ==========")

print("\nSTATE DATA:")
print("Rows:", len(state_df))
print(state_df.head())

print("\nCATEGORY DATA:")
print("Rows:", len(category_df))
print(category_df.head())

print("\nYears covered:")
if not state_df.empty:
    print(state_df["year"].min(), "-", state_df["year"].max())

print("\nFiles saved successfully.")
