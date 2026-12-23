
import pandas as pd

# Load impact analysis
df = pd.read_csv("output/impact-analysis.csv")

# Rank recommendations by estimated profit impact
df = df.sort_values(
    by=["profit_increase", "margin_improvement_pp"],
    ascending=[False, False]
).reset_index(drop=True)

# Assign rank
df.insert(0, "rank", range(1, len(df) + 1))

# Assign priority
priority = {
    1: "High",
    2: "Medium",
    3: "Low"
}

df["priority"] = df["rank"].map(priority)

# Select important columns
ranked = df[[
    "rank",
    "recommendation",
    "target",
    "assumption",
    "profit_increase",
    "profit_improvement_pct",
    "baseline_margin_pct",
    "estimated_margin_pct",
    "margin_improvement_pp",
    "priority"
]]

# Validate ranking
assert len(ranked) == 3, "Expected three recommendations!"

assert ranked["profit_increase"].is_monotonic_decreasing, (
    "Ranking validation failed!"
)

# Export ranked recommendations
ranked.to_csv(
    "output/ranked-recommendations.csv",
    index=False
)

# Display results
print("=" * 65)
print("RANKED BUSINESS RECOMMENDATIONS")
print("=" * 65)

for _, row in ranked.iterrows():

    print(f"\nRank: {row['rank']}")
    print(f"Recommendation: {row['recommendation']}")
    print(f"Target: {row['target']}")
    print(f"Assumption: {row['assumption']}")
    print(f"Priority: {row['priority']}")
    print(f"Additional Profit: {row['profit_increase']:,.2f}")
    print(f"Profit Improvement: {row['profit_improvement_pct']:.2f}%")
    print(f"Current Margin: {row['baseline_margin_pct']:.2f}%")
    print(f"Estimated Margin: {row['estimated_margin_pct']:.2f}%")
    print(f"Margin Improvement: {row['margin_improvement_pp']:.2f} pp")

print("\nRanking validation: PASS")

print("\nTOP RECOMMENDATION")
print("=" * 65)
print(ranked.iloc[0]["recommendation"])

print("\nRecommendations ranked successfully!")
print("File: output/ranked-recommendations.csv")
