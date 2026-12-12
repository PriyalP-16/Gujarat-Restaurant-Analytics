
import pandas as pd
import numpy as np
import os

# 1. Load combined dataset
df = pd.read_csv(
    "data/processed/gujarat_restaurants_raw_combined.csv",low_memory=False
)

print("Original shape:", df.shape)

# 2. Select useful columns
columns = [
    "id",
    "name",
    "kind",
    "kind_label",
    "cuisines",
    "diet",
    "locality",
    "city",
    "state",
    "price_band",
    "cost_for_two",
    "lat",
    "lon",
    "address",
    "open_now",
    "hours",
    "rating_external.value",
    "rating_external.count",
    "ratings_external",
    "service.dine_in",
    "service.takeaway",
    "service.delivery",
    "service.delivery_only",
    "service.kiosk",
    "pincode",
    "url",
    "source_file"
]

clean = df[columns].copy()

# 3. Rename columns
clean.rename(columns={
    "rating_external.value": "rating",
    "rating_external.count": "rating_count",
    "ratings_external": "external_rating_text",
    "service.dine_in": "dine_in",
    "service.takeaway": "takeaway",
    "service.delivery": "delivery",
    "service.delivery_only": "delivery_only",
    "service.kiosk": "kiosk"
}, inplace=True)

# 4. Clean text columns
text_columns = [
    "id", "name", "kind", "kind_label",
    "cuisines", "diet", "locality",
    "city", "state", "address", "hours",
    "external_rating_text", "source_file"
]

for col in text_columns:
    clean[col] = clean[col].astype("string").str.strip()
    clean[col] = clean[col].replace("", pd.NA)

# 5. Standardize city names
clean["city"] = clean["city"].str.title()

# 6. Convert numeric columns
numeric_columns = [
    "price_band",
    "cost_for_two",
    "lat",
    "lon",
    "rating",
    "rating_count",
    "pincode"
]

for col in numeric_columns:
    clean[col] = pd.to_numeric(
        clean[col], errors="coerce"
    )

# 7. Check invalid numeric values
clean.loc[clean["cost_for_two"] < 0, "cost_for_two"] = np.nan

clean.loc[clean["price_band"] < 0, "price_band"] = np.nan

clean.loc[
    ~clean["rating"].between(0, 5),
    "rating"
] = np.nan

clean.loc[
    ~clean["rating_count"].ge(0),
    "rating_count"
] = np.nan

# 8. Validate geographical coordinates
clean.loc[
    ~clean["lat"].between(-90, 90),
    "lat"
] = np.nan

clean.loc[
    ~clean["lon"].between(-180, 180),
    "lon"
] = np.nan

# 9. Remove records without essential identifiers
clean.dropna(subset=["id", "name"], inplace=True)

# 10. Remove duplicate restaurant IDs
before = len(clean)

clean.drop_duplicates(
    subset=["id"],
    keep="first",
    inplace=True
)

duplicates_removed = before - len(clean)

# 11. Standardize missing categorical values
clean["cuisines"] = clean["cuisines"].fillna("Not specified")
clean["locality"] = clean["locality"].fillna("Unknown")
clean["kind"] = clean["kind"].fillna("Not specified")

# 12. Add availability indicators
clean["has_cost"] = clean["cost_for_two"].notna()
clean["has_rating"] = clean["rating"].notna()
clean["has_cuisine"] = clean["cuisines"] != "Not specified"
clean["has_locality"] = clean["locality"] != "Unknown"

# 13. Save cleaned dataset
os.makedirs("data/processed", exist_ok=True)

clean.to_csv(
    "data/processed/gujarat_restaurants_cleaned.csv",
    index=False,
    encoding="utf-8-sig"
)

# 14. Generate data quality report
missing_report = pd.DataFrame({
    "Column": clean.columns,
    "Missing_Count": clean.isnull().sum().values,
    "Missing_Percentage": (
        clean.isnull().mean().values * 100
    ).round(2)
})

missing_report.to_csv(
    "data/processed/missing_values_report.csv",
    index=False
)

# 15. City summary
city_summary = clean.groupby("city").agg(
    total_listings=("id", "count"),
    average_cost=("cost_for_two", "mean"),
    average_rating=("rating", "mean")
).reset_index()

city_summary.to_csv(
    "data/processed/city_summary.csv",
    index=False
)

# 16. Final verification
print("\n========== CLEANING REPORT ==========")
print("Original records:", len(df))
print("Final records:", len(clean))
print("Duplicate IDs removed:", duplicates_removed)
print("Final columns:", len(clean.columns))

print("\nMissing values:")
print(clean.isnull().sum())

print("\nCity distribution:")
print(clean["city"].value_counts())

print("\nFinal dataset shape:", clean.shape)

print("\nAll cleaning files saved successfully!")
