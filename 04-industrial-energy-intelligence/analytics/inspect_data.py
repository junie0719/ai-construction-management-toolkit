
from pathlib import Path
import pandas as pd

# Locate the dataset
ROOT_DIR = Path(__file__).resolve().parents[1]
DATA_PATH = ROOT_DIR / "data" / "raw" / "Steel_industry_data.csv"

# Load the dataset
df = pd.read_csv(DATA_PATH)

print("\n===== MANUFACTURING DATA INSPECTION =====")

print("\n--- Dataset Size ---")
print(f"Rows: {df.shape[0]:,}")
print(f"Columns: {df.shape[1]}")

print("\n--- Column Names ---")
for column in df.columns:
    print(column)

print("\n--- First 5 Records ---")
print(df.head().to_string())

print("\n--- Data Types ---")
print(df.dtypes)

print("\n--- Missing Values ---")
print(df.isnull().sum())

print("\n--- Duplicate Records ---")
print(df.duplicated().sum())

print("\n--- Statistical Summary ---")
print(df.describe().to_string())

print("\n===== INSPECTION COMPLETE =====")
