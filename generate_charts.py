
import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path

Path("charts").mkdir(exist_ok=True)

# Load analysis files
category = pd.read_csv("output/category-performance.csv")
region = pd.read_csv("output/region-performance.csv")
returns = pd.read_csv("output/return-analysis.csv")
ranked = pd.read_csv("output/ranked-recommendations.csv")

plt.rcParams.update({
    "font.size": 11,
    "axes.spines.top": False,
    "axes.spines.right": False
})

# Chart 1: Category profit margin
plt.figure(figsize=(10, 6))

bars = plt.bar(
    category["category"],
    category["margin_pct"],
    color="#2563EB"
)

plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.title("Gross Profit Margin by Category")
plt.xlabel("Category")
plt.ylabel("Profit Margin (%)")
plt.xticks(rotation=15)
plt.margins(y=0.15)
plt.tight_layout()
plt.savefig("charts/category-margin.png", dpi=300)
plt.close()

# Chart 2: Regional profit margin
plt.figure(figsize=(10, 6))

bars = plt.bar(
    region["region"],
    region["margin_pct"],
    color="#0D9488"
)

plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.title("Gross Profit Margin by Region")
plt.xlabel("Region")
plt.ylabel("Profit Margin (%)")
plt.margins(y=0.15)
plt.tight_layout()
plt.savefig("charts/region-margin.png", dpi=300)
plt.close()

# Chart 3: Potential profit recovery
plt.figure(figsize=(10, 6))

bars = plt.bar(
    returns["category"],
    returns["potential_profit"],
    color="#F59E0B"
)

plt.bar_label(bars, fmt="%.0f", padding=3)
plt.title("Potential Profit from Returned Products")
plt.xlabel("Category")
plt.ylabel("Potential Profit")
plt.xticks(rotation=15)
plt.margins(y=0.15)
plt.tight_layout()
plt.savefig("charts/return-recovery.png", dpi=300)
plt.close()

# Chart 4: Ranked recommendation impact
ranked = ranked.sort_values("rank")

plt.figure(figsize=(11, 6))

bars = plt.barh(
    ranked["recommendation"],
    ranked["profit_increase"],
    color=["#16A34A", "#2563EB", "#F59E0B"]
)

plt.bar_label(bars, fmt="%.2f", padding=5)
plt.gca().invert_yaxis()
plt.title("Estimated Additional Profit by Recommendation")
plt.xlabel("Estimated Additional Profit")
plt.margins(x=0.25)
plt.tight_layout()
plt.savefig("charts/recommendation-impact.png", dpi=300)
plt.close()

# Chart 5: Baseline vs estimated margin
labels = ["Baseline"] + ranked["recommendation"].tolist()

values = [
    ranked["baseline_margin_pct"].iloc[0]
] + ranked["estimated_margin_pct"].tolist()

plt.figure(figsize=(12, 6))

bars = plt.bar(
    labels,
    values,
    color=["#64748B", "#16A34A", "#2563EB", "#F59E0B"]
)

plt.bar_label(bars, fmt="%.2f%%", padding=3)
plt.title("Baseline vs Estimated Gross Profit Margin")
plt.ylabel("Gross Profit Margin (%)")
plt.xticks(rotation=15, ha="right")
plt.margins(y=0.15)
plt.tight_layout()
plt.savefig("charts/margin-comparison.png", dpi=300)
plt.close()

# Verify generated charts
print("=" * 55)
print("CHART GENERATION SUMMARY")
print("=" * 55)

for file in sorted(Path("charts").glob("*.png")):
    print(f"Generated: {file.name}")

print("\nChart generation completed successfully!")
