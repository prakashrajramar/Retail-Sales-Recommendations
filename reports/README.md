
 Retail Sales Recommendations

 Data Analyst Internship – Task 04

 Present Quantified Recommendations

Author: Prakashraj R

Project Overview

This project focuses on improving retail profitability
through data-driven business recommendations.

Using a synthetic retail sales dataset, the project
identifies three margin improvement opportunities,
estimates their financial impact, and ranks them
based on estimated additional gross profit.

 Project Objectives

- Clean and validate retail sales data.
- Calculate baseline business KPIs.
- Analyze category and regional profitability.
- Identify product return improvement opportunities.
- Calculate estimated financial impact.
- Rank three business recommendations.
- Prepare a decision memo and presentation.
- Validate calculations and document evidence.

 Tools and Technologies

- Python
- Pandas
- NumPy
- Matplotlib
- Python-docx
- Python-pptx
- Visual Studio Code
- Git and GitHub

 Dataset

The supplied dataset represents a fictional retail
business and contains 525 original records and 8 fields.

The original dataset is preserved separately from
the cleaned dataset.

 Project Workflow

1. Dataset inspection
2. Data cleaning
3. Baseline KPI calculation
4. Opportunity identification
5. Financial impact analysis
6. Recommendation ranking
7. Chart generation
8. Validation testing
9. Decision memo generation
10. PowerPoint presentation generation

 Key Performance Indicators

- Total Revenue
- Total Cost
- Gross Profit
- Gross Profit Margin
- Return Rate
- Average Order Value

 KPI Formulas

- Revenue = Quantity × Unit Price
- Cost = Quantity × Unit Cost
- Gross Profit = Revenue - Cost
- Gross Profit Margin = (Gross Profit / Revenue) × 100
- Return Rate = (Returned Records / Total Records) × 100

Returned records contribute zero realized revenue
and cost under the documented accounting assumption.

 Business Recommendations

 1. Supplier Cost Reduction

Target the lowest-margin product category.

Assumption: Reduce supplier costs by 5%.

Estimated additional profit:
Target Category Cost × 5%

 2. Regional Pricing Improvement

Target the lowest-margin region.

Assumption: Increase selling prices by 3%
without reducing sales volume.

Estimated additional profit:
Target Region Revenue × 3%

 3. Product Return Reduction

Target the category with the highest potential
gross profit recovery from returned products.

Assumption: Recover 20% of potential returned sales.

Estimated additional profit:
Potential Returned Profit × 20%

 Recommendation Ranking

Recommendations are ranked by estimated additional
gross profit in descending order.

The final rankings and financial impact estimates
are available in:

output/ranked-recommendations.csv

Each scenario is evaluated independently against
the same baseline.

 Data Visualizations

 Category Profit Margin

![Category Margin](charts/category-margin.png)

 Regional Profit Margin

![Regional Margin](charts/region-margin.png)

 Product Return Recovery

![Return Recovery](charts/return-recovery.png)

 Estimated Recommendation Impact

![Recommendation Impact](charts/recommendation-impact.png)

 Baseline vs Estimated Margin

![Margin Comparison](charts/margin-comparison.png)

 Validation Testing

Three validation cases are implemented:

| Test Case | Description |
|---|---|
| Normal Input | Verify financial calculations and ranking |
| Empty Input | Verify scenario calculation handles empty input |
| Constraint Violation | Reject invalid cost reduction percentages |

Actual test results and supporting evidence are
available in:

- output/validation-report.csv
- output/validation-evidence.txt

 Project Structure

```text
Retail-Sales-Recommendations/
├── data/
│   ├── retail-sales-raw.csv
│   ├── retail-sales-clean.csv
│   ├── data-dictionary.csv
│   └── validation-template.csv
├── output/
│   ├── quarantined-records.csv
│   ├── baseline-kpis.csv
│   ├── category-performance.csv
│   ├── region-performance.csv
│   ├── return-analysis.csv
│   ├── impact-analysis.csv
│   ├── ranked-recommendations.csv
│   ├── validation-report.csv
│   └── validation-evidence.txt
├── charts/
│   ├── category-margin.png
│   ├── region-margin.png
│   ├── return-recovery.png
│   ├── recommendation-impact.png
│   └── margin-comparison.png
├── reports/
│   ├── decision-memo.docx
│   └── retail-recommendations.pptx
├── inspect_data.py
├── clean_data.py
├── baseline_kpis.py
├── identify_opportunities.py
├── impact_analysis.py
├── rank_recommendations.py
├── generate_charts.py
├── validate_recommendations.py
├── generate_decision_memo.py
├── generate_presentation.py
├── requirements.txt
├── .gitignore
└── README.md
```

 Installation and Setup

Create a virtual environment:

```powershell
python -m venv .venv
```

Activate the environment:

```powershell
.\.venv\Scripts\Activate.ps1
```

Install dependencies:

```powershell
pip install -r requirements.txt
```

 How to Run

Execute the scripts in the following order:

```powershell
python inspect_data.py
python clean_data.py
python baseline_kpis.py
python identify_opportunities.py
python impact_analysis.py
python rank_recommendations.py
python generate_charts.py
python validate_recommendations.py
python generate_decision_memo.py
python generate_presentation.py
```

 Final Deliverables

- [Decision Memo](reports/decision-memo.docx)
- [PowerPoint Presentation](reports/retail-recommendations.pptx)
- [Baseline KPIs](output/baseline-kpis.csv)
- [Ranked Recommendations](output/ranked-recommendations.csv)
- [Financial Impact Analysis](output/impact-analysis.csv)
- [Validation Report](output/validation-report.csv)
- [Validation Evidence](output/validation-evidence.txt)

 Assumptions and Limitations

- The dataset is synthetic.
- Supplier cost reductions assume unchanged quality.
- Price increases assume unchanged sales volume.
- Recovered returns become successful sales.
- Implementation expenses are excluded.
- Return-handling expenses are excluded.
- Financial projections are illustrative estimates.
- Independent scenario impacts should not be added
  without interaction analysis.
- Empty-input and constraint tests cover the
  scenario calculation function, not the full pipeline.

 Conclusion

This project demonstrates how retail sales data
can be transformed into actionable business
recommendations through data analysis, financial
modeling, visualization and validation.

The highest-ranked recommendation provides a
starting point for a controlled business pilot.

 Author

Prakashraj R

B.Tech Artificial Intelligence and Data Science

Data Analyst Internship – Task 04

GitHub: https://github.com/prakashrajramar
