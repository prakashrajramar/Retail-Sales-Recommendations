
import pandas as pd
from pathlib import Path
from datetime import datetime
import math

Path("output").mkdir(exist_ok=True)

results = []

# Reusable scenario calculation
def calculate_scenario(revenue, cost, reduction):

    if not 0 <= reduction <= 1:
        raise ValueError("Reduction must be between 0 and 1")

    if revenue < 0 or cost < 0:
        raise ValueError("Negative financial values are invalid")

    profit = revenue - cost
    savings = cost * reduction
    estimated_profit = profit + savings

    margin = (
        estimated_profit / revenue * 100
        if revenue > 0 else 0
    )

    return savings, estimated_profit, margin


# Record test results
def record_test(test_id, test_case, expected, observed, passed):

    status = "PASS" if passed else "FAIL"

    results.append({
        "test_id": test_id,
        "test_case": test_case,
        "expected": expected,
        "observed": observed,
        "pass_fail": status,
        "evidence": "output/validation-evidence.txt"
    })

    print(f"\n{test_id}: {test_case}")
    print("Expected:", expected)
    print("Observed:", observed)
    print("Status:", status)


# TEST CASE 01: Normal input
try:

    df = pd.read_csv("data/retail-sales-clean.csv")

    impact = pd.read_csv("output/impact-analysis.csv")

    ranked = pd.read_csv(
        "output/ranked-recommendations.csv"
    )

    revenue = df["sales_amount"].sum()
    cost = df["cost_amount"].sum()
    profit = df["profit"].sum()

    profit_check = math.isclose(
        revenue - cost, profit, abs_tol=0.01
    )

    ranking_check = (
        len(ranked) == 3
        and ranked["rank"].tolist() == [1, 2, 3]
        and ranked["profit_increase"].is_monotonic_decreasing
    )

    margin_check = all(
        abs(
            row["estimated_profit"]
            / row["estimated_revenue"] * 100
            - row["estimated_margin_pct"]
        ) <= 0.01
        for _, row in impact.iterrows()
    )

    savings, new_profit, margin = calculate_scenario(
        100000, 80000, 0.05
    )

    scenario_check = (
        math.isclose(savings, 4000)
        and math.isclose(new_profit, 24000)
        and math.isclose(margin, 24)
    )

    passed = all([
        profit_check,
        ranking_check,
        margin_check,
        scenario_check
    ])

    record_test(
        "T01",
        "Normal input",
        "Correct profit, margin, scenario and ranking",
        f"Profit={profit_check}, "
        f"Ranking={ranking_check}, "
        f"Margin={margin_check}, "
        f"Scenario={scenario_check}",
        passed
    )

except Exception as e:

    record_test(
        "T01",
        "Normal input",
        "Correct financial calculations and ranking",
        str(e),
        False
    )


# TEST CASE 02: Empty input
try:

    empty_df = pd.DataFrame(
        columns=["sales_amount", "cost_amount"]
    )

    revenue = empty_df["sales_amount"].sum()
    cost = empty_df["cost_amount"].sum()

    savings, profit, margin = calculate_scenario(
        revenue, cost, 0.05
    )

    passed = (
        savings == 0
        and profit == 0
        and margin == 0
    )

    record_test(
        "T02",
        "Missing or empty input",
        "Zero savings, profit and margin without error",
        f"Savings={savings}, Profit={profit}, Margin={margin}",
        passed
    )

except Exception as e:

    record_test(
        "T02",
        "Missing or empty input",
        "Empty input handled safely",
        str(e),
        False
    )


# TEST CASE 03: Constraint violation
try:

    calculate_scenario(100000, 80000, 1.50)

    record_test(
        "T03",
        "Constraint violation",
        "Reject cost reduction above 100%",
        "Invalid reduction accepted",
        False
    )

except ValueError as e:

    record_test(
        "T03",
        "Constraint violation",
        "Reject cost reduction above 100%",
        str(e),
        True
    )


# Export validation report using template columns
template = pd.read_csv("data/validation-template.csv")

report = pd.DataFrame(results)
report = report.reindex(columns=template.columns)

report.to_csv(
    "output/validation-report.csv",
    index=False
)

# Calculate test summary
passed_count = (report["pass_fail"] == "PASS").sum()
failed_count = (report["pass_fail"] == "FAIL").sum()

# Generate validation evidence
with open(
    "output/validation-evidence.txt",
    "w",
    encoding="utf-8"
) as file:

    file.write("TASK 04 - VALIDATION EVIDENCE\n")
    file.write("=" * 60 + "\n")
    file.write(f"Executed: {datetime.now()}\n\n")

    for result in results:

        for key, value in result.items():
            file.write(f"{key}: {value}\n")

        file.write("\n" + "-" * 60 + "\n")

    file.write(f"\nTotal tests: {len(report)}\n")
    file.write(f"Passed: {passed_count}\n")
    file.write(f"Failed: {failed_count}\n")


print("\n" + "=" * 60)
print("VALIDATION SUMMARY")
print("=" * 60)

print("Total tests:", len(report))
print("Passed:", passed_count)
print("Failed:", failed_count)

if failed_count == 0:
    print("\nALL THREE VALIDATION TEST CASES PASSED!")
else:
    print("\nVALIDATION FAILED. REVIEW THE REPORT.")

print("\nGenerated files:")
print("output/validation-report.csv")
print("output/validation-evidence.txt")
