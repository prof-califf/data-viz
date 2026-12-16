"""Builds data/cedar-ridge-outfitters.csv for Case Competition 2.

Cedar Ridge Outfitters is fictional. The data is synthetic, built with these patterns:
- 10 stores (urban, suburban, mountain town) in Washington, Oregon, and Idaho; 6 categories; monthly, 2023 to 2025.
- Overall sales grow about 3% a year, with strong seasons (ski in winter, bikes and camping in summer).
- Winter 2024 to 2025 was a low-snow winter: ski and snow sales fell hard at urban and suburban stores,
  much less at mountain-town stores.
- Footwear returns at the Eugene store jump from about 6% to about 19% starting July 2024 (an outlier).
- Bike sales at the Bend store surge about 60% in 2025 (a new trail network opened nearby).
- Everything else is ordinary noise, on purpose. The case is about finding what matters.

    python3 tools/make_cedar_ridge.py
"""
import os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(2027)

STORES = [
    ("Seattle", "WA", "Urban", 1.25), ("Tacoma", "WA", "Suburban", 0.85), ("Bellingham", "WA", "Suburban", 0.75),
    ("Spokane", "WA", "Urban", 0.9), ("Portland", "OR", "Urban", 1.2), ("Eugene", "OR", "Suburban", 0.8),
    ("Bend", "OR", "Mountain town", 0.85), ("Hood River", "OR", "Mountain town", 0.6),
    ("Boise", "ID", "Urban", 0.9), ("Sun Valley", "ID", "Mountain town", 0.65),
]
# monthly base sales ($K) per category for a 1.0 store, and price per unit
CATS = {"Camping": (60, 85), "Climbing": (25, 60), "Ski & Snow": (55, 140), "Apparel": (90, 55),
        "Footwear": (50, 110), "Bikes": (40, 650)}
SEASON = {
    "Camping": [.5, .55, .75, .95, 1.25, 1.55, 1.7, 1.55, 1.1, .75, .6, .9],
    "Climbing": [.8, .8, .9, 1.05, 1.15, 1.2, 1.2, 1.15, 1.05, .95, .85, .9],
    "Ski & Snow": [2.2, 1.9, 1.3, .45, .15, .1, .1, .15, .35, 1.0, 2.0, 2.6],
    "Apparel": [.85, .75, .85, .9, .95, .95, .95, 1.0, 1.0, 1.05, 1.25, 1.6],
    "Footwear": [.8, .8, .95, 1.1, 1.15, 1.1, 1.05, 1.05, 1.0, .95, .95, 1.1],
    "Bikes": [.35, .45, .8, 1.25, 1.6, 1.7, 1.65, 1.45, 1.1, .7, .45, .55],
}
MOUNTAIN_BOOST = {"Ski & Snow": 1.6, "Bikes": 1.3, "Climbing": 1.2}
months = pd.date_range("2023-01-01", "2025-12-01", freq="MS")

rows = []
for store, state, kind, size in STORES:
    for m in months:
        years = (m.year - 2023) + (m.month - 1) / 12
        for cat, (base, price) in CATS.items():
            v = base * size * SEASON[cat][m.month - 1] * (1.03 ** years)
            if kind == "Mountain town":
                v *= MOUNTAIN_BOOST.get(cat, 1.0)
            # low-snow winter: Nov 2024 to Mar 2025
            if cat == "Ski & Snow" and ((m.year == 2024 and m.month >= 11) or (m.year == 2025 and m.month <= 3)):
                v *= 0.9 if kind == "Mountain town" else 0.62
            if cat == "Bikes" and store == "Bend" and m.year == 2025:
                v *= 1.6
            v *= rng.normal(1, 0.07)
            units = max(1, int(round(v * 1000 / price)))
            sales = round(units * price * rng.normal(1, 0.02), 2)
            rr = 0.06 if cat != "Footwear" else 0.065
            if cat == "Apparel":
                rr = 0.08
            if cat == "Footwear" and store == "Eugene" and m >= pd.Timestamp("2024-07-01"):
                rr = 0.19
            returned = int(rng.binomial(units, min(rr * rng.normal(1, 0.12), 0.9)))
            rows.append((m.date().isoformat(), store, state, kind, cat, units, sales, returned))

df = pd.DataFrame(rows, columns=["month", "store", "state", "store_type", "category", "units_sold", "sales",
                                 "units_returned"])
df.to_csv(os.path.join(ROOT, "tools", "answer-keys", "cedar-ridge-outfitters-clean.csv"), index=False)
print(len(df), "rows")
