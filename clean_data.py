
import pandas as pd
from pathlib import Path

Path("output").mkdir(exist_ok=True)

# Load original dataset
df = pd.read_csv("data/retail-sales-raw.csv")

original_count = len(df)

# Remove duplicate records
duplicate_count = df.duplicated().sum()
df = df.drop_duplicates().copy()

# Convert date and numeric columns
df["date"] = pd.to_datetime(df["date"], errors="coerce")

numeric_columns = [
    "quantity", "unit_price", "unit_cost", "returned"
]

for col in numeric_columns:
    df[col] = pd.to_numeric(df[col], errors="coerce")

# Standardize text columns
for col in ["region", "category"]:
    df[col] = df[col].str.strip().str.title()

# Identify invalid records
invalid = (
    df["date"].isna()
    | df["unit_price"].isna()
    | df["unit_cost"].isna()
    | df["quantity"].isna()
    | (df["quantity"] <= 0)
    | (df["unit_price"] < 0)
    | (df["unit_cost"] < 0)
    | (~df["returned"].isin([0, 1]))
)

# Separate invalid records
quarantined = df[invalid].copy()
df = df[~invalid].copy()

# Calculate financial metrics
df["sales_amount"] = df["quantity"] * df["unit_price"]
df["cost_amount"] = df["quantity"] * df["unit_cost"]

# Exclude returned orders from realized sales and cost
df.loc[df["returned"] == 1, "sales_amount"] = 0
df.loc[df["returned"] == 1, "cost_amount"] = 0

df["profit"] = df["sales_amount"] - df["cost_amount"]

# Extract month
df["month"] = df["date"].dt.strftime("%Y-%m")

# Save output files
df.to_csv("data/retail-sales-clean.csv", index=False)

quarantined.to_csv(
    "output/quarantined-records.csv", index=False
)

# Validate record reconciliation
assert original_count == (
    duplicate_count + len(quarantined) + len(df)
), "Record reconciliation failed!"

# Display summary
print("=" * 50)
print("DATA CLEANING SUMMARY")
print("=" * 50)

print("Original records:", original_count)
print("Duplicates removed:", duplicate_count)
print("Quarantined records:", len(quarantined))
print("Cleaned records:", len(df))
print("Returned records:", df["returned"].sum())
print("Non-returned records:", (df["returned"] == 0).sum())
print("Total sales:", round(df["sales_amount"].sum(), 2))
print("Total cost:", round(df["cost_amount"].sum(), 2))
print("Total profit:", round(df["profit"].sum(), 2))

print("\nRecord reconciliation: PASS")
print("Data cleaning completed successfully!")
