
import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt
from pptx.dml.color import RGBColor
from pptx.enum.text import PP_ALIGN
from pathlib import Path

Path("reports").mkdir(exist_ok=True)

# Load analysis results
kpis = pd.read_csv("output/baseline-kpis.csv")
ranked = pd.read_csv("output/ranked-recommendations.csv")
category = pd.read_csv("output/category-performance.csv")
region = pd.read_csv("output/region-performance.csv")
returns = pd.read_csv("output/return-analysis.csv")
validation = pd.read_csv("output/validation-report.csv")

metrics = dict(zip(kpis["metric"], kpis["value"]))
ranked = ranked.sort_values("rank")

top = ranked.iloc[0]

passed = (validation["pass_fail"] == "PASS").sum()
failed = (validation["pass_fail"] == "FAIL").sum()

# Create presentation
prs = Presentation()
prs.slide_width = Inches(13.333)
prs.slide_height = Inches(7.5)

NAVY = RGBColor(15, 23, 42)
BLUE = RGBColor(37, 99, 235)
GREEN = RGBColor(22, 163, 74)
WHITE = RGBColor(255, 255, 255)
GRAY = RGBColor(71, 85, 105)

# Text box helper
def add_text(slide, text, x, y, w, h,
             size=22, bold=False, color=NAVY):

    box = slide.shapes.add_textbox(
        Inches(x), Inches(y),
        Inches(w), Inches(h)
    )

    tf = box.text_frame
    tf.word_wrap = True

    p = tf.paragraphs[0]
    p.text = str(text)
    p.font.name = "Calibri"
    p.font.size = Pt(size)
    p.font.bold = bold
    p.font.color.rgb = color

    return box


# Slide helper
def create_slide(title):

    slide = prs.slides.add_slide(prs.slide_layouts[6])

    background = slide.background.fill
    background.solid()
    background.fore_color.rgb = WHITE

    add_text(
        slide, title,
        0.5, 0.3, 12.3, 0.7,
        30, True, NAVY
    )

    add_text(
        slide,
        "DATA ANALYST INTERNSHIP | TASK 04 | SYNTHETIC DATA",
        0.5, 7.05, 11, 0.3,
        10, False, GRAY
    )

    add_text(
        slide, str(len(prs.slides)),
        12.2, 7.05, 0.6, 0.3,
        10, False, GRAY
    )

    return slide


def add_bullets(slide, items, x=0.7, y=1.4,
                w=11.8, h=5.2, size=23):

    box = slide.shapes.add_textbox(
        Inches(x), Inches(y),
        Inches(w), Inches(h)
    )

    tf = box.text_frame
    tf.word_wrap = True

    for i, item in enumerate(items):

        p = tf.paragraphs[0] if i == 0 else tf.add_paragraph()

        p.text = "• " + str(item)
        p.font.name = "Calibri"
        p.font.size = Pt(size)
        p.font.color.rgb = NAVY
        p.space_after = Pt(16)


# SLIDE 1: Title
slide = prs.slides.add_slide(prs.slide_layouts[6])

fill = slide.background.fill
fill.solid()
fill.fore_color.rgb = NAVY

add_text(
    slide,
    "RETAIL PROFITABILITY\nIMPROVEMENT",
    0.8, 1.5, 11.8, 2,
    44, True, WHITE
)

add_text(
    slide,
    "Task 04 — Present Quantified Recommendations",
    0.8, 3.8, 11.8, 0.7,
    25, False, WHITE
)

add_text(
    slide,
    "Prepared by: Prakashraj R\nData Analyst Internship",
    0.8, 5.2, 11.8, 1,
    20, False, WHITE
)

add_text(
    slide,
    "Simulated retail business | Synthetic dataset",
    0.8, 6.7, 11.8, 0.4,
    14, False, WHITE
)


# SLIDE 2: Business question
slide = create_slide("Business Question and Scope")

add_bullets(slide, [
    "How can the retail business improve gross profit margin?",
    "Identify three opportunities using validated sales data.",
    "Estimate the financial impact of each proposed action.",
    "Rank recommendations by estimated additional gross profit.",
    "Support business decisions using measurable evidence."
])


# SLIDE 3: Data preparation
slide = create_slide("Data Preparation and Workflow")

raw = pd.read_csv("data/retail-sales-raw.csv")
clean = pd.read_csv("data/retail-sales-clean.csv")
quarantine = pd.read_csv("output/quarantined-records.csv")

add_bullets(slide, [
    f"Original dataset: {len(raw)} records.",
    f"Exact duplicates removed: {raw.duplicated().sum()}.",
    f"Invalid records quarantined: {len(quarantine)}.",
    f"Cleaned dataset: {len(clean)} records.",
    "Calculated revenue, cost, gross profit and return metrics.",
    "Evaluated category, regional and return performance."
])


# SLIDE 4: Baseline KPIs
slide = create_slide("Baseline Business Performance")

cards = [
    ("Total Revenue", metrics["Total Revenue"], ""),
    ("Total Cost", metrics["Total Cost"], ""),
    ("Gross Profit", metrics["Gross Profit"], ""),
    ("Gross Profit Margin", metrics["Gross Profit Margin (%)"], "%"),
    ("Return Rate", metrics["Return Rate (%)"], "%"),
    ("Cleaned Records", metrics["Total Records"], "")
]

for i, (label, value, suffix) in enumerate(cards):

    x = 0.6 + (i % 3) * 4.2
    y = 1.5 + (i // 3) * 2.5

    add_text(
        slide, label,
        x, y, 4, 0.6,
        20, False, GRAY
    )

    formatted = (
        f"{value:,.0f}"
        if label == "Cleaned Records"
        else f"{value:,.2f}{suffix}"
    )

    add_text(
        slide, formatted,
        x, y + 0.7, 4, 0.9,
        32, True, BLUE
    )


# SLIDE 5: Category findings
slide = create_slide("Category Profitability Findings")

slide.shapes.add_picture(
    "charts/category-margin.png",
    Inches(0.5), Inches(1.3),
    width=Inches(7.8)
)

low_category = category.dropna(
    subset=["margin_pct"]
).sort_values("margin_pct").iloc[0]

add_bullets(slide, [
    f"Lowest-margin category: {low_category['category']}.",
    f"Gross margin: {low_category['margin_pct']:.2f}%.",
    "Opportunity: negotiate supplier costs."
], x=8.5, y=1.6, w=4.3, h=4.8, size=20)


# SLIDE 6: Regional findings
slide = create_slide("Regional Profitability Findings")

slide.shapes.add_picture(
    "charts/region-margin.png",
    Inches(0.5), Inches(1.3),
    width=Inches(7.8)
)

low_region = region.dropna(
    subset=["margin_pct"]
).sort_values("margin_pct").iloc[0]

add_bullets(slide, [
    f"Lowest-margin region: {low_region['region']}.",
    f"Gross margin: {low_region['margin_pct']:.2f}%.",
    "Opportunity: evaluate regional pricing."
], x=8.5, y=1.6, w=4.3, h=4.8, size=20)


# SLIDE 7: Return findings
slide = create_slide("Product Return Analysis")

slide.shapes.add_picture(
    "charts/return-recovery.png",
    Inches(0.5), Inches(1.3),
    width=Inches(7.8)
)

high_return = returns.sort_values(
    "potential_profit", ascending=False
).iloc[0]

add_bullets(slide, [
    f"Target category: {high_return['category']}.",
    f"Potential profit: {high_return['potential_profit']:,.2f}.",
    "Opportunity: prevent avoidable product returns."
], x=8.5, y=1.6, w=4.3, h=4.8, size=20)


# SLIDE 8: Ranked recommendations
slide = create_slide("Ranked Business Recommendations")

for i, (_, row) in enumerate(ranked.iterrows()):

    y = 1.3 + i * 1.75

    add_text(
        slide,
        f"Rank {int(row['rank'])}: {row['recommendation']}",
        0.7, y, 11.8, 0.5,
        25, True, BLUE
    )

    add_text(
        slide,
        f"Target: {row['target']} | {row['assumption']}",
        0.7, y + 0.5, 11.8, 0.4,
        18, False, GRAY
    )

    add_text(
        slide,
        f"Estimated additional profit: "
        f"{row['profit_increase']:,.2f} | "
        f"Margin improvement: "
        f"{row['margin_improvement_pp']:.2f} pp",
        0.7, y + 0.95, 11.8, 0.5,
        20, True, GREEN
    )


# SLIDE 9: Financial impact
slide = create_slide("Estimated Financial Impact")

slide.shapes.add_picture(
    "charts/recommendation-impact.png",
    Inches(0.7), Inches(1.2),
    width=Inches(9.4)
)

add_text(
    slide,
    "Highest-ranked action",
    10.2, 1.8, 2.8, 0.7,
    20, True, NAVY
)

add_text(
    slide,
    top["recommendation"],
    10.2, 2.6, 2.8, 1.3,
    21, True, BLUE
)

add_text(
    slide,
    f"+{top['profit_increase']:,.2f}",
    10.2, 4.1, 2.8, 0.8,
    26, True, GREEN
)

add_text(
    slide,
    "Independent scenario estimates",
    0.7, 6.5, 11.8, 0.4,
    15, False, GRAY
)


# SLIDE 10: Margin comparison
slide = create_slide("Baseline vs Estimated Profit Margin")

slide.shapes.add_picture(
    "charts/margin-comparison.png",
    Inches(1.5), Inches(1.2),
    width=Inches(10.3)
)

add_text(
    slide,
    "Scenario estimates are illustrative, not guaranteed outcomes.",
    0.7, 6.5, 12, 0.4,
    16, False, GRAY
)


# SLIDE 11: Validation results
slide = create_slide("Validation and Evidence")

add_text(
    slide, f"{passed}/{len(validation)}",
    0.8, 1.3, 5, 1.1,
    48, True, GREEN if failed == 0 else NAVY
)

add_text(
    slide, "Validation tests passed",
    0.8, 2.5, 6, 0.6,
    24, False, GRAY
)

add_bullets(slide, [
    f"{row['test_case']}: {row['pass_fail']}"
    for _, row in validation.iterrows()
], x=0.8, y=3.3, w=11.5, h=2.5, size=22)

add_text(
    slide,
    "Evidence: validation-report.csv and validation-evidence.txt",
    0.8, 6.2, 12, 0.5,
    17, False, GRAY
)


# SLIDE 12: Limitations
slide = create_slide("Assumptions and Limitations")

add_bullets(slide, [
    "Synthetic dataset; not a real client engagement.",
    "Supplier cost reduction assumes unchanged product quality.",
    "Pricing improvement assumes unchanged sales volume.",
    "Recovered returns become successful sales.",
    "Implementation and return-handling expenses are excluded.",
    "Scenarios are independent and should not be added together.",
    "Ranking considers estimated gross profit impact only."
], size=21)


# SLIDE 13: Decision and next steps
slide = create_slide("Decision Requested and Next Steps")

add_text(
    slide,
    f"Recommended pilot: {top['recommendation']}",
    0.7, 1.3, 12, 0.8,
    27, True, BLUE
)

add_bullets(slide, [
    f"Target: {top['target']}.",
    f"Estimated additional profit: {top['profit_increase']:,.2f}.",
    "Confirm feasibility and implementation expenses.",
    "Conduct a controlled pilot.",
    "Monitor actual profit, margin and return rate.",
    "Compare observed results with scenario estimates."
], y=2.3, size=22)


# SLIDE 14: Thank you
slide = prs.slides.add_slide(prs.slide_layouts[6])

fill = slide.background.fill
fill.solid()
fill.fore_color.rgb = NAVY

add_text(
    slide, "THANK YOU",
    1, 2.2, 11, 1.2,
    54, True, WHITE
)

add_text(
    slide,
    "Prakashraj R\nData Analyst Internship | Task 04",
    1, 4, 11, 1.5,
    25, False, WHITE
)


# Save presentation
output_path = "reports/retail-recommendations.pptx"
prs.save(output_path)

print("=" * 60)
print("PRESENTATION GENERATED SUCCESSFULLY")
print("=" * 60)

print(f"Total slides: {len(prs.slides)}")
print(f"File: {output_path}")
print(f"Top recommendation: {top['recommendation']}")
print(f"Validation: {passed}/{len(validation)} tests passed")
