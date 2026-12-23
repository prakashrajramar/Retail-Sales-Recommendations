
import pandas as pd
from pathlib import Path

Path("output").mkdir(exist_ok=True)

# Load cleaned dataset
df = pd.read_csv("data/retail-sales-clean.csv")

# Function to calculate performance
def analyse_performance(column):

    summary = df.groupby(column).agg(
        total_records=("returned", "count"),
        returned_records=("returned", "sum"),
        revenue=("sales_amount", "sum"),
        cost=("cost_amount", "sum"),
        profit=("profit", "sum")
    ).reset_index()

    summary["margin_pct"] = (
        summary["profit"]
        / summary["revenue"].replace(0, float("nan"))
        * 100
    )

    summary["return_rate_pct"] = (
        summary["returned_records"]
        / summary["total_records"]
        * 100
    )

    return summary.round(2)


# 1. Category performance
category = analyse_performance("category")
category = category.sort_values("margin_pct")

print("\nCATEGORY PERFORMANCE")
print("=" * 70)
print(category.to_string(index=False))

category.to_csv(
    "output/category-performance.csv", index=False
)

# 2. Regional performance
region = analyse_performance("region")
region = region.sort_values("margin_pct")

print("\nREGIONAL PERFORMANCE")
print("=" * 70)
print(region.to_string(index=False))

region.to_csv(
    "output/region-performance.csv", index=False
)

# 3. Return analysis
returns = df[df["returned"] == 1].copy()

returns["potential_revenue"] = (
    returns["quantity"] * returns["unit_price"]
)

returns["potential_cost"] = (
    returns["quantity"] * returns["unit_cost"]
)

returns["potential_profit"] = (
    returns["potential_revenue"]
    - returns["potential_cost"]
)

return_summary = returns.groupby("category").agg(
    returned_records=("returned", "count"),
    potential_revenue=("potential_revenue", "sum"),
    potential_profit=("potential_profit", "sum")
).reset_index()

return_summary = return_summary.sort_values(
    "potential_profit", ascending=False
)

print("\nRETURN ANALYSIS")
print("=" * 70)
print(return_summary.to_string(index=False))

return_summary.to_csv(
    "output/return-analysis.csv", index=False
)

# Identify opportunities
print("\nIDENTIFIED OPPORTUNITIES")
print("=" * 70)

valid_category = category.dropna(subset=["margin_pct"])
valid_region = region.dropna(subset=["margin_pct"])

if not valid_category.empty:
    print(
        "Lowest margin category:",
        valid_category.iloc[0]["category"]
    )

if not valid_region.empty:
    print(
        "Lowest margin region:",
        valid_region.iloc[0]["region"]
    )

if not return_summary.empty:
    print(
        "Highest potential profit recovery category:",
        return_summary.iloc[0]["category"]
    )

print("\nOpportunity analysis completed successfully!")
