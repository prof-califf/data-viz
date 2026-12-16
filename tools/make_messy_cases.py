"""Turns the clean case datasets into the messy files students get, so each case starts with ETL.

Run make_harbor_lane.py and make_cedar_ridge.py first. Clean versions (answer keys) live in
tools/answer-keys/. The messy versions go in data/.

Harbor Lane Coffee (Case 1), two files from two systems:
- harbor-lane-2023-2024.csv: old point-of-sale export, same columns as the clean file.
- harbor-lane-2025.csv: new system, different column names, sales as text with "$" and commas,
  store-name variants, channel "Mobile App" instead of "App", 6 duplicated rows, 2 negative order counts,
  3 blank sales, and 4 rows from a "TRAINING" store.

Cedar Ridge Outfitters (Case 2), two files to join:
- cedar-ridge-sales.csv: month, store, state, store_type, category, units_sold, sales. Includes 12 rows
  from "TEST STORE" and 2 negative units_sold.
- cedar-ridge-returns.csv: month as text like "2024-07", store, category, units_returned. Store names have
  stray spaces and one variant ("SunValley"), and "Ski & Snow" is written "Ski/Snow". 5 duplicated rows.

    python3 tools/make_messy_cases.py
"""
import os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
KEYS = os.path.join(ROOT, "tools", "answer-keys")
DATA = os.path.join(ROOT, "data")
rng = np.random.default_rng(99)

# ---------------- Harbor Lane
h = pd.read_csv(os.path.join(KEYS, "harbor-lane-coffee-clean.csv"))
old = h[h.week_start < "2025-01-01"].copy()
new = h[h.week_start >= "2025-01-01"].copy()
old.to_csv(os.path.join(DATA, "harbor-lane-2023-2024.csv"), index=False)

new["store"] = new["store"].replace({"Pier Street": "Pier St.", "Market Square": "Market Sq"})
mask = rng.random(len(new)) < 0.3
new.loc[mask & (new.store == "Pier St."), "store"] = "PIER STREET"
new["channel"] = new["channel"].replace({"App": "Mobile App"})
new["sales"] = new["sales"].map(lambda v: f"${v:,.2f}")
dups = new.sample(6, random_state=1)
neg = new.sample(2, random_state=2).copy()
neg["orders"] = -neg["orders"]
new = new.drop(neg.index)
blank = new.sample(3, random_state=3).index
new.loc[blank, "sales"] = ""
training = pd.DataFrame({"week_start": ["2025-01-03", "2025-01-10", "2025-01-17", "2025-01-24"],
                         "store": "TRAINING", "store_type": "Downtown", "channel": "In-store",
                         "orders": [12, 8, 15, 9], "sales": ["$88.80", "$59.20", "$111.00", "$66.60"]})
new = pd.concat([new, neg, dups, training]).sample(frac=1, random_state=4)
new = new.rename(columns={"week_start": "Week", "store": "Location", "store_type": "Type",
                          "channel": "Order Channel", "orders": "Orders", "sales": "Revenue"})
new.to_csv(os.path.join(DATA, "harbor-lane-2025.csv"), index=False)

# ---------------- Cedar Ridge
c = pd.read_csv(os.path.join(KEYS, "cedar-ridge-outfitters-clean.csv"))
sales = c.drop(columns=["units_returned"]).copy()
negi = sales.sample(2, random_state=5).index
sales.loc[negi, "units_sold"] = -sales.loc[negi, "units_sold"]
test = sales[(sales.store == "Seattle") & (sales.month < "2023-03-01")].copy()
test["store"] = "TEST STORE"
test["units_sold"] = 1
test["sales"] = 1.0
sales = pd.concat([sales, test])
sales.to_csv(os.path.join(DATA, "cedar-ridge-sales.csv"), index=False)

ret = c[["month", "store", "category", "units_returned"]].copy()
ret["month"] = ret["month"].str[:7]
ret["store"] = ret["store"].replace({"Sun Valley": "SunValley"})
sp = rng.random(len(ret)) < 0.15
ret.loc[sp, "store"] = ret.loc[sp, "store"] + " "
ret["category"] = ret["category"].replace({"Ski & Snow": "Ski/Snow"})
ret = pd.concat([ret, ret.sample(5, random_state=6)]).sample(frac=1, random_state=7)
ret.to_csv(os.path.join(DATA, "cedar-ridge-returns.csv"), index=False)
print("done")
