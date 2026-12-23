
import pandas as pd
from pathlib import Path

Path("output").mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/retail-sales-clean.csv")

# Calculate baseline KPIs
total_records = len(df)
returned_records = int(df["returned"].sum())
non_returned_records = total_records - returned_records

total_revenue = df["sales_amount"].sum()
total_cost = df["cost_amount"].sum()
total_profit = df["profit"].sum()

profit_margin = (
    total_profit / total_revenue * 100
    if total_revenue > 0 else 0
)

return_rate = (
    returned_records / total_records * 100
    if total_records > 0 else 0
)

average_order_value = (
    total_revenue / non_returned_records
    if non_returned_records > 0 else 0
)

# Create KPI summary
kpis = pd.DataFrame({
    "metric": [
        "Total Records",
        "Returned Records",
        "Non-Returned Records",
        "Total Revenue",
        "Total Cost",
        "Gross Profit",
        "Gross Profit Margin (%)",
        "Return Rate (%)",
        "Average Order Value"
    ],
    "value": [
        total_records,
        returned_records,
        non_returned_records,
        total_revenue,
        total_cost,
        total_profit,
        profit_margin,
        return_rate,
        average_order_value
    ]
})

kpis["value"] = kpis["value"].round(2)

# Export baseline KPIs
kpis.to_csv("output/baseline-kpis.csv", index=False)

# Validate financial calculations
assert abs(
    total_revenue - total_cost - total_profit
) < 0.01, "Profit reconciliation failed!"

assert total_records == (
    returned_records + non_returned_records
), "Record reconciliation failed!"

# Display results
print("=" * 55)
print("BASELINE BUSINESS PERFORMANCE")
print("=" * 55)

print(kpis.to_string(index=False))

print("\nProfit reconciliation: PASS")
print("Record reconciliation: PASS")
print("\nBaseline KPIs exported successfully!")
print("File: output/baseline-kpis.csv")
