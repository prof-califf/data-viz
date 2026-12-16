"""Builds data/fernway-running.csv for the Chapter 1 mini-case (Monday Jan 11).

Fernway Running Co. is a fictional running shoe brand. The data is synthetic, built with these patterns:
- Three shoe lines, two models each, sold in six U.S. regions through three channels, monthly in 2026.
- Road shoes sell the most, and stay flat all year.
- Trail shoes grow fast through the year, most of all in the Northwest and Southwest.
- Racing shoes sell well, but online returns run about 22% (sizing), vs. about 7% in stores.

    python3 tools/make_fernway.py
"""
import os
import numpy as np
import pandas as pd

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
rng = np.random.default_rng(111)

MODELS = [("Road", "Cruise", 140, 1400), ("Road", "Tempo", 160, 1100),
          ("Trail", "Switchback", 150, 520), ("Trail", "Ridgeback", 165, 380),
          ("Racing", "Velo", 220, 520), ("Racing", "Velo Pro", 260, 330)]
REGIONS = {"Northwest": 0.9, "California": 1.3, "Southwest": 0.8, "Midwest": 1.0, "Northeast": 1.2, "Southeast": 1.0}
TRAIL_BOOST = {"Northwest": 1.8, "Southwest": 1.6}
CHANNELS = {"Running stores": 0.45, "Online": 0.35, "Fernway stores": 0.20}
SEASON = [.8, .85, 1.0, 1.1, 1.15, 1.05, 1.0, 1.0, 1.05, 1.0, 1.0, 1.15]

rows = []
for mi, m in enumerate(pd.date_range("2026-01-01", "2026-12-01", freq="MS")):
    for region, rsize in REGIONS.items():
        for channel, cshare in CHANNELS.items():
            for line, model, price, base in MODELS:
                u = base / 6 * rsize * cshare * SEASON[mi]
                if line == "Trail":
                    u *= (1.045 ** mi) * TRAIL_BOOST.get(region, 1.0)
                u = max(1, int(round(u * rng.normal(1, 0.06))))
                rr = 0.07
                if line == "Racing" and channel == "Online":
                    rr = 0.22
                ret = int(rng.binomial(u, rr))
                rows.append((m.date().isoformat(), region, channel, line, model, u, ret, price, u * price))
df = pd.DataFrame(rows, columns=["month", "region", "channel", "shoe_line", "model", "pairs_sold",
                                 "pairs_returned", "price", "sales"])
df.to_csv(os.path.join(ROOT, "data", "fernway-running.csv"), index=False)
print(len(df), "rows")
