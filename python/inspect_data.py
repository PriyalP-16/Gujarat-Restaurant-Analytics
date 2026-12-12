
import pandas as pd
import glob
import os

files = glob.glob("data/raw/*.csv")

dataframes = []

for file in files:
    if os.path.basename(file) == "other_gujarat_cities.csv":
        continue

    df = pd.read_csv(file)
    df["source_file"] = os.path.basename(file)
    dataframes.append(df)

data = pd.concat(dataframes, ignore_index=True)

print("\n========== DATASET OVERVIEW ==========")

print("Total Rows:", data.shape[0])
print("Total Columns:", data.shape[1])

print("\n========== COLUMN NAMES ==========")
print(data.columns.tolist())

print("\n========== DATA TYPES ==========")
print(data.dtypes)

print("\n========== MISSING VALUES ==========")
print(data.isnull().sum())

print("\n========== DUPLICATES ==========")
print("Duplicate rows:", data.duplicated().sum())

print("\n========== CITY DISTRIBUTION ==========")
print(data.groupby("city").size().sort_values(ascending=False))

print("\n========== SAMPLE DATA ==========")
print(data.head())

print("\n========== COST ANALYSIS ==========")
if "cost_for_two" in data.columns:
    print(data["cost_for_two"].describe())

os.makedirs("data/processed", exist_ok=True)

data.to_csv(
    "data/processed/gujarat_restaurants_raw_combined.csv",
    index=False,
    encoding="utf-8-sig"
)

print("\nCombined inspection dataset saved!")
