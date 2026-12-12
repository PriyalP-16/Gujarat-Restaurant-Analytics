import requests
import pandas as pd
import time
import os

BASE_URL = "https://indiarestros.com/api/v1/restaurants"
cities = [
    "rajkot",
    "jamnagar",
    "bhavnagar",
    "anand",
    "junagadh",
    "gandhidham",
    "navsari"
]

os.makedirs("data/raw", exist_ok=True)

all_data = []

for city in cities:
    print(f"\nDownloading {city}...")

    rows = []
    offset = 0

    while True:
        params = {
            "city": city,
            "limit": 50,
            "offset": offset
        }

        headers = {
            "User-Agent": "GujaratRestaurantAnalytics/1.0"
        }

        response = requests.get(
            BASE_URL,
            params=params,
            headers=headers,
            timeout=30
        )

        response.raise_for_status()
        result = response.json()

        if result.get("warning"):
            print("Warning:", result["warning"])

        batch = result.get("results", [])

        if not batch:
            break

        rows.extend(batch)

        offset = result.get("next_offset")

        if offset is None:
            break

        time.sleep(1)

    if rows:
        df = pd.json_normalize(rows)
        df["city"] = city.title()
        df.to_csv(
            f"data/raw/{city}.csv",
            index=False,
            encoding="utf-8-sig"
        )

        all_data.append(df)
        print(f"{city}: {len(df)} records downloaded")

    else:
        print(f"No records found for {city}")

if all_data:
    combined = pd.concat(all_data, ignore_index=True)

    combined.to_csv(
        "data/raw/other_gujarat_cities.csv",
        index=False,
        encoding="utf-8-sig"
    )

    print("\nAll additional cities downloaded!")
    print("Total additional records:", len(combined))
else:
    print("No additional records downloaded.")
