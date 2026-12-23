
import pandas as pd

# Load original dataset
df = pd.read_csv("data/retail-sales-raw.csv")

print("DATASET INSPECTION")
print("=" * 50)

print("\nDataset Shape:")
print(df.shape)

print("\nColumn Names:")
print(df.columns.tolist())

print("\nFirst 5 Records:")
print(df.head())

print("\nData Types:")
print(df.dtypes)

print("\nMissing Values:")
print(df.isnull().sum())

print("\nDuplicate Records:")
print(df.duplicated().sum())

print("\nData Dictionary:")
dictionary = pd.read_csv("data/data-dictionary.csv")
print(dictionary.to_string(index=False))

print("\nDataset inspection completed!")
