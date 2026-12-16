"""Builds data/harbor-lane-coffee.csv for Case Competition 1.

Harbor Lane Coffee is fictional. The data is synthetic, built with these patterns:
- Six stores: two downtown, two campus, two suburban.
- The mobile app launches the week of March 1, 2024, and its share of orders ramps up.
- Downtown and suburban app orders mostly replace in-store orders (little new business).
- Campus app orders add real new business, about 12% more orders once the app matures.
- Campus stores drop hard over summer, winter break, and spring break.
- Everyone gets a holiday bump in late November and December.

    python3 tools/make_harbor_lane.py
"""
import os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(435)

STORES = [
    ("Pier Street", "Downtown", 2300), ("Market Square", "Downtown", 2050),
    ("College Way", "Campus", 1850), ("Garden Street", "Campus", 1600),
    ("Barkley", "Suburban", 1450), ("Fairhaven Hills", "Suburban", 1300),
]
# (max app share, extra orders the app brings once mature)
APP = {"Downtown": (0.36, 0.01), "Campus": (0.46, 0.12), "Suburban": (0.27, 0.0)}
LAUNCH = pd.Timestamp("2024-03-01")
weeks = pd.date_range("2023-01-06", "2025-12-26", freq="W-FRI")  # 52 weeks a year


def season(d, kind):
    m, day = d.month, d.day
    f = 1.0
    if (m == 11 and day >= 20) or m == 12:
        f *= 1.08
    if kind == "Campus":
        if (m == 6 and day >= 15) or m in (7, 8) or (m == 9 and day < 20):
            f *= 0.58
        if (m == 12 and day >= 14) or (m == 1 and day < 6):
            f *= 0.68
        if m == 3 and 20 <= day <= 31:
            f *= 0.75
    elif kind == "Downtown":
        if m in (7, 8):
            f *= 0.95
    else:
        if m in (6, 7, 8):
            f *= 1.04
    return f


rows = []
for name, kind, base in STORES:
    share_max, lift_max = APP[kind]
    for d in weeks:
        years = (d - weeks[0]).days / 365.25
        orders = base * (1.02 ** years) * season(d, kind) * rng.normal(1, 0.035)
        if d >= LAUNCH:
            ramp = min(1.0, ((d - LAUNCH).days / 7) / 52)
            ramp = 1 - (1 - ramp) ** 2
            share = share_max * ramp
            orders *= 1 + lift_max * ramp
        else:
            share = 0.0
        app = orders * share * rng.normal(1, 0.03) if share else 0.0
        inst = orders - app
        for channel, n, ticket in (("In-store", inst, 7.40), ("App", app, 7.70)):
            if d < LAUNCH and channel == "App":
                continue
            n = int(round(n))
            sales = round(n * ticket * rng.normal(1, 0.01), 2)
            rows.append((d.date().isoformat(), name, kind, channel, n, sales))

df = pd.DataFrame(rows, columns=["week_start", "store", "store_type", "channel", "orders", "sales"])
os.makedirs(os.path.join(ROOT, "data"), exist_ok=True)
df.to_csv(os.path.join(ROOT, "tools", "answer-keys", "harbor-lane-coffee-clean.csv"), index=False)
print(len(df), "rows")
