 import pandas as pd

# Load cleaned dataset
df = pd.read_csv("data/processed/metro_cleaned.csv")

# 1. Display all column names
print("\n--- COLUMN NAMES ---")
print(df.columns.tolist())

# 2. Display data types
print("\n--- DATA TYPES ---")
print(df.dtypes)

# 3. Check missing values
print("\n--- MISSING VALUES ---")
print(df.isnull().sum())

# 4. Dataset summary
print("\n--- DATASET INFORMATION ---")
df.info()

# 5. Statistical summary
print("\n--- STATISTICAL SUMMARY ---")
print(df.describe())
