
import pandas as pd
from docx import Document
from docx.shared import Inches, Pt, RGBColor
from docx.enum.text import WD_ALIGN_PARAGRAPH
from pathlib import Path
from datetime import date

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

# Create Word document
doc = Document()

section = doc.sections[0]
section.top_margin = Inches(0.7)
section.bottom_margin = Inches(0.7)
section.left_margin = Inches(0.8)
section.right_margin = Inches(0.8)

style = doc.styles["Normal"]
style.font.name = "Calibri"
style.font.size = Pt(11)

# Document title
title = doc.add_heading("DECISION MEMO", 0)
title.alignment = WD_ALIGN_PARAGRAPH.CENTER

subtitle = doc.add_paragraph(
    "Retail Profitability Improvement | Task 04"
)
subtitle.alignment = WD_ALIGN_PARAGRAPH.CENTER

doc.add_paragraph("Prepared by: Prakashraj R")
doc.add_paragraph("Project: Data Analyst Internship")
doc.add_paragraph(f"Date: {date.today():%d %B %Y}")
doc.add_paragraph("Data source: Synthetic retail sales dataset")

# Section 1
doc.add_heading("1. Decision Requested", level=1)

doc.add_paragraph(
    f"Approve a pilot implementation of "
    f"{top['recommendation'].lower()} targeting "
    f"{top['target']}. This recommendation ranks first "
    f"based on an estimated additional gross profit of "
    f"{top['profit_increase']:,.2f}."
)

# Section 2
doc.add_heading("2. Baseline Business Performance", level=1)

table = doc.add_table(rows=1, cols=2)
table.style = "Light Shading Accent 1"

table.rows[0].cells[0].text = "Metric"
table.rows[0].cells[1].text = "Observed Value"

for metric in [
    "Total Records",
    "Total Revenue",
    "Total Cost",
    "Gross Profit",
    "Gross Profit Margin (%)",
    "Return Rate (%)"
]:
    cells = table.add_row().cells
    cells[0].text = metric

    suffix = "%" if "(%)" in metric else ""
    cells[1].text = f"{metrics[metric]:,.2f}{suffix}"

# Section 3
doc.add_heading("3. Key Findings", level=1)

low_category = category.dropna(
    subset=["margin_pct"]
).sort_values("margin_pct").iloc[0]

low_region = region.dropna(
    subset=["margin_pct"]
).sort_values("margin_pct").iloc[0]

high_return = returns.sort_values(
    "potential_profit", ascending=False
).iloc[0]

doc.add_paragraph(
    f"{low_category['category']} has the lowest category "
    f"gross profit margin of {low_category['margin_pct']:.2f}%.",
    style="List Bullet"
)

doc.add_paragraph(
    f"{low_region['region']} has the lowest regional "
    f"gross profit margin of {low_region['margin_pct']:.2f}%.",
    style="List Bullet"
)

doc.add_paragraph(
    f"{high_return['category']} has the highest potential "
    f"gross profit recovery from returns, valued at "
    f"{high_return['potential_profit']:,.2f}.",
    style="List Bullet"
)

# Section 4
doc.add_heading("4. Ranked Recommendations", level=1)

for _, row in ranked.iterrows():

    doc.add_heading(
        f"Rank {int(row['rank'])}: {row['recommendation']}",
        level=2
    )

    doc.add_paragraph(f"Target: {row['target']}")
    doc.add_paragraph(f"Assumption: {row['assumption']}")
    doc.add_paragraph(f"Priority: {row['priority']}")

    doc.add_paragraph(
        f"Estimated additional profit: "
        f"{row['profit_increase']:,.2f}"
    )

    doc.add_paragraph(
        f"Estimated gross profit margin: "
        f"{row['estimated_margin_pct']:.2f}%"
    )

    doc.add_paragraph(
        f"Margin improvement: "
        f"{row['margin_improvement_pp']:.2f} "
        f"percentage points"
    )

# Section 5
doc.add_heading("5. Estimated Financial Impact", level=1)

doc.add_picture(
    "charts/recommendation-impact.png",
    width=Inches(6.5)
)

doc.add_picture(
    "charts/margin-comparison.png",
    width=Inches(6.5)
)

doc.add_paragraph(
    "Each recommendation is evaluated independently "
    "against the same baseline. Scenario estimates "
    "must not be treated as guaranteed outcomes or "
    "added together without interaction analysis."
)

# Section 6
doc.add_heading("6. Assumptions and Limitations", level=1)

limitations = [
    "The dataset is synthetic and represents a simulated business.",
    "Supplier costs can be reduced by 5% without affecting quality.",
    "A 3% price increase does not reduce sales volume.",
    "20% of targeted returns become successful sales.",
    "Returned orders contribute zero realized revenue and cost.",
    "Implementation and return-handling expenses are excluded.",
    "Ranking is based on estimated additional gross profit.",
    "Currency is expressed in dataset monetary units."
]

for item in limitations:
    doc.add_paragraph(item, style="List Bullet")

# Section 7
doc.add_heading("7. Risks and Mitigation", level=1)

risks = [
    "Supplier cost reduction may affect quality. "
    "Conduct supplier quality checks.",

    "Price increases may reduce demand. "
    "Run a controlled pricing pilot.",

    "Return reduction may require operational changes. "
    "Investigate the root causes of returns.",

    "Actual financial benefits may differ from estimates. "
    "Monitor results against the baseline."
]

for risk in risks:
    doc.add_paragraph(risk, style="List Bullet")

# Section 8
doc.add_heading("8. Validation Results", level=1)

passed = (validation["pass_fail"] == "PASS").sum()
failed = (validation["pass_fail"] == "FAIL").sum()

doc.add_paragraph(f"Total validation cases: {len(validation)}")
doc.add_paragraph(f"Passed: {passed}")
doc.add_paragraph(f"Failed: {failed}")

doc.add_paragraph(
    "Evidence: output/validation-report.csv and "
    "output/validation-evidence.txt"
)

# Section 9
doc.add_heading("9. Next Steps", level=1)

steps = [
    "Review the highest-ranked recommendation.",
    "Confirm operational feasibility and implementation costs.",
    "Conduct a limited pilot before full implementation.",
    "Monitor revenue, gross profit, margin and return rate.",
    "Compare observed results with scenario estimates."
]

for step in steps:
    doc.add_paragraph(step, style="List Number")

# Footer
footer = section.footer.paragraphs[0]
footer.text = "Task 04 | Retail Sales Recommendations | Prakashraj R"
footer.alignment = WD_ALIGN_PARAGRAPH.CENTER

# Save document
output_path = "reports/decision-memo.docx"
doc.save(output_path)

print("=" * 55)
print("DECISION MEMO GENERATED SUCCESSFULLY")
print("=" * 55)

print(f"File: {output_path}")
print(f"Top recommendation: {top['recommendation']}")
print(f"Estimated additional profit: {top['profit_increase']:,.2f}")
print(f"Validation: {passed}/{len(validation)} tests passed")
