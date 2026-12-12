
import pandas as pd
import matplotlib.pyplot as plt
import os

# 1. Load cleaned data
df = pd.read_csv(
    "data/processed/gujarat_restaurants_cleaned.csv"
)

os.makedirs("data/processed/analysis", exist_ok=True)
os.makedirs("screenshots", exist_ok=True)

print("Dataset loaded:", df.shape)

# 2. City-wise analysis
city_analysis = df.groupby("city").agg(
    total_restaurants=("id", "count"),
    average_cost=("cost_for_two", "mean"),
    average_rating=("rating", "mean"),
    restaurants_with_cost=("has_cost", "sum"),
    restaurants_with_rating=("has_rating", "sum")
).reset_index()

city_analysis = city_analysis.sort_values(
    "total_restaurants", ascending=False
)

city_analysis.to_csv(
    "data/processed/analysis/city_analysis.csv",
    index=False
)

# 3. Cuisine analysis
cuisine_data = df[["id", "cuisines"]].copy()

cuisine_data["cuisines"] = (
    cuisine_data["cuisines"]
    .replace("Not specified", pd.NA)
)

cuisine_data = cuisine_data.dropna(
    subset=["cuisines"]
)

cuisine_data["cuisines"] = (
    cuisine_data["cuisines"].str.split(",")
)

cuisine_data = cuisine_data.explode("cuisines")

cuisine_data["cuisines"] = (
    cuisine_data["cuisines"].str.strip()
)

cuisine_data = cuisine_data[
    cuisine_data["cuisines"] != ""
]

cuisine_analysis = (
    cuisine_data.groupby("cuisines")
    .size()
    .reset_index(name="restaurant_count")
    .sort_values("restaurant_count", ascending=False)
)

cuisine_analysis.to_csv(
    "data/processed/analysis/cuisine_analysis.csv",
    index=False
)

# 4. Restaurant type analysis
type_analysis = (
    df.groupby("kind_label", dropna=False)
    .size()
    .reset_index(name="restaurant_count")
    .sort_values("restaurant_count", ascending=False)
)

type_analysis.to_csv(
    "data/processed/analysis/restaurant_type_analysis.csv",
    index=False
)

# 5. Price analysis
price_analysis = df.groupby("city").agg(
    average_cost=("cost_for_two", "mean"),
    median_cost=("cost_for_two", "median"),
    minimum_cost=("cost_for_two", "min"),
    maximum_cost=("cost_for_two", "max"),
    available_cost_records=("cost_for_two", "count")
).reset_index()

price_analysis.to_csv(
    "data/processed/analysis/price_analysis.csv",
    index=False
)

# 6. Rating analysis
rating_analysis = df[df["rating"].notna()].groupby("city").agg(
    average_rating=("rating", "mean"),
    rating_records=("rating", "count"),
    average_rating_votes=("rating_count", "mean")
).reset_index()

rating_analysis.to_csv(
    "data/processed/analysis/rating_analysis.csv",
    index=False
)

# 7. Service availability analysis
service_columns = [
    "dine_in",
    "takeaway",
    "delivery",
    "delivery_only",
    "kiosk"
]

service_summary = []

for col in service_columns:
    available = df[col].astype("string").str.lower().isin(
        ["true", "1", "yes"]
    ).sum()

    unavailable = df[col].astype("string").str.lower().isin(
        ["false", "0", "no"]
    ).sum()

    service_summary.append({
        "service": col,
        "available_records": available,
        "unavailable_records": unavailable,
        "unknown_records": len(df) - available - unavailable
    })

service_analysis = pd.DataFrame(service_summary)

service_analysis.to_csv(
    "data/processed/analysis/service_analysis.csv",
    index=False
)

# 8. Chart 1: Restaurants by city
plt.figure(figsize=(12, 6))

plt.bar(
    city_analysis["city"],
    city_analysis["total_restaurants"]
)

plt.title("Restaurant Listings by Gujarat City")
plt.xlabel("City")
plt.ylabel("Number of Listings")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("screenshots/restaurants_by_city.png")
plt.close()

# 9. Chart 2: Top 10 cuisines
top_cuisines = cuisine_analysis.head(10)

plt.figure(figsize=(12, 6))

plt.barh(
    top_cuisines["cuisines"],
    top_cuisines["restaurant_count"]
)

plt.title("Top 10 Popular Cuisines")
plt.xlabel("Number of Listings")
plt.gca().invert_yaxis()
plt.tight_layout()

plt.savefig("screenshots/top_cuisines.png")
plt.close()

# 10. Chart 3: Average cost by city
plt.figure(figsize=(12, 6))

plt.bar(
    price_analysis["city"],
    price_analysis["average_cost"]
)

plt.title("Average Cost for Two by City")
plt.xlabel("City")
plt.ylabel("Average Cost (INR)")
plt.xticks(rotation=45)
plt.tight_layout()

plt.savefig("screenshots/average_cost_by_city.png")
plt.close()

# 11. Chart 4: Restaurant ratings
if not rating_analysis.empty:
    plt.figure(figsize=(12, 6))

    plt.bar(
        rating_analysis["city"],
        rating_analysis["average_rating"]
    )

    plt.title("Average Available Restaurant Ratings by City")
    plt.xlabel("City")
    plt.ylabel("Average Rating")
    plt.xticks(rotation=45)
    plt.tight_layout()

    plt.savefig("screenshots/average_ratings_by_city.png")
    plt.close()

# 12. Final summary
print("\n========== PYTHON EDA SUMMARY ==========")

print("\nCity Analysis:")
print(city_analysis.to_string(index=False))

print("\nTop 10 Cuisines:")
print(cuisine_analysis.head(10).to_string(index=False))

print("\nPrice Analysis:")
print(price_analysis.to_string(index=False))

print("\nRating Analysis:")
print(rating_analysis.to_string(index=False))

print("\nService Analysis:")
print(service_analysis.to_string(index=False))

print("\nEDA completed successfully!")
print("Analysis files saved in data/processed/analysis/")
print("Charts saved in screenshots/")
