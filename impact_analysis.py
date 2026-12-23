
import pandas as pd

# Load datasets
df = pd.read_csv("data/retail-sales-clean.csv")
category = pd.read_csv("output/category-performance.csv")
region = pd.read_csv("output/region-performance.csv")
returns = pd.read_csv("output/return-analysis.csv")

# Baseline financial performance
baseline_revenue = df["sales_amount"].sum()
baseline_cost = df["cost_amount"].sum()
baseline_profit = df["profit"].sum()

baseline_margin = baseline_profit / baseline_revenue * 100

# Scenario assumptions
cost_reduction = 0.05
price_increase = 0.03
return_reduction = 0.20

# Recommendation 1: Reduce supplier costs
target_category = category.dropna(
    subset=["margin_pct"]
).sort_values("margin_pct").iloc[0]

cost_savings = target_category["cost"] * cost_reduction

# Recommendation 2: Improve regional pricing
target_region = region.dropna(
    subset=["margin_pct"]
).sort_values("margin_pct").iloc[0]

additional_revenue = (
    target_region["revenue"] * price_increase
)

# Recommendation 3: Reduce product returns
target_return = returns.sort_values(
    "potential_profit", ascending=False
).iloc[0]

recovered_revenue = (
    target_return["potential_revenue"] * return_reduction
)

recovered_profit = (
    target_return["potential_profit"] * return_reduction
)

# Store recommendations
recommendations = [
    {
        "recommendation": "Supplier cost reduction",
        "target": target_category["category"],
        "assumption": "5% cost reduction",
        "revenue_increase": 0,
        "profit_increase": cost_savings
    },
    {
        "recommendation": "Regional pricing improvement",
        "target": target_region["region"],
        "assumption": "3% price increase",
        "revenue_increase": additional_revenue,
        "profit_increase": additional_revenue
    },
    {
        "recommendation": "Product return reduction",
        "target": target_return["category"],
        "assumption": "20% return reduction",
        "revenue_increase": recovered_revenue,
        "profit_increase": recovered_profit
    }
]

impact = pd.DataFrame(recommendations)

# Calculate revised financial performance
impact["baseline_revenue"] = baseline_revenue
impact["baseline_profit"] = baseline_profit
impact["baseline_margin_pct"] = baseline_margin

impact["estimated_revenue"] = (
    baseline_revenue + impact["revenue_increase"]
)

impact["estimated_profit"] = (
    baseline_profit + impact["profit_increase"]
)

impact["estimated_margin_pct"] = (
    impact["estimated_profit"]
    / impact["estimated_revenue"] * 100
)

impact["margin_improvement_pp"] = (
    impact["estimated_margin_pct"] - baseline_margin
)

impact["profit_improvement_pct"] = (
    impact["profit_increase"] / baseline_profit * 100
    if baseline_profit > 0 else float("nan")
)

# Export scenario results
impact = impact.round(2)

impact.to_csv(
    "output/impact-analysis.csv", index=False
)

# Display baseline performance
print("=" * 60)
print("BASELINE FINANCIAL PERFORMANCE")
print("=" * 60)

print(f"Revenue: {baseline_revenue:,.2f}")
print(f"Cost: {baseline_cost:,.2f}")
print(f"Profit: {baseline_profit:,.2f}")
print(f"Profit Margin: {baseline_margin:.2f}%")

# Display estimated scenario results
print("\nESTIMATED FINANCIAL IMPACT")
print("=" * 60)

for _, row in impact.iterrows():

    print(f"\nRecommendation: {row['recommendation']}")
    print(f"Target: {row['target']}")
    print(f"Assumption: {row['assumption']}")
    print(f"Additional Revenue: {row['revenue_increase']:,.2f}")
    print(f"Additional Profit: {row['profit_increase']:,.2f}")
    print(f"Estimated Profit: {row['estimated_profit']:,.2f}")
    print(f"Estimated Margin: {row['estimated_margin_pct']:.2f}%")
    print(f"Margin Improvement: {row['margin_improvement_pp']:.2f} pp")

print("\nImpact analysis completed successfully!")
print("File: output/impact-analysis.csv")
