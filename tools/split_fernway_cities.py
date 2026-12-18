"""Adds state and city to data/fernway-running.csv (run after make_fernway.py).

Each region row is split across that region's cities. Pairs sold and returned are
split with whole numbers that add back to the original, so every region, line,
channel, and month total stays exactly the same. Bellingham, WA is built to be
the top city for Trail shoes.

    python3 tools/split_fernway_cities.py
"""
import csv, os
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
P = os.path.join(ROOT, "data", "fernway-running.csv")

# (city, state, weight for Road and Racing, weight for Trail)
CITIES = {
 "Northwest": [("Seattle","WA",40,22),("Bellingham","WA",8,36),("Portland","OR",30,22),("Boise","ID",12,10),("Bozeman","MT",10,10)],
 "West": [("Los Angeles","CA",36,26),("San Francisco","CA",26,22),("San Diego","CA",18,16),("Salt Lake City","UT",12,24),("Las Vegas","NV",8,12)],
 "Southwest": [("Denver","CO",30,36),("Phoenix","AZ",28,22),("Austin","TX",26,24),("Albuquerque","NM",16,18)],
 "Midwest": [("Chicago","IL",38,30),("Minneapolis","MN",26,28),("Columbus","OH",20,20),("Madison","WI",16,22)],
 "Northeast": [("New York","NY",40,26),("Boston","MA",30,28),("Philadelphia","PA",20,18),("Burlington","VT",10,28)],
 "Southeast": [("Atlanta","GA",34,26),("Charlotte","NC",24,26),("Nashville","TN",22,30),("Miami","FL",20,18)],
}

def split(total, weights):
    s = sum(weights)
    raw = [total * w / s for w in weights]
    out = [int(x) for x in raw]
    rest = total - sum(out)
    for i in sorted(range(len(raw)), key=lambda i: -(raw[i] - out[i]))[:rest]:
        out[i] += 1
    return out

rows = list(csv.DictReader(open(P)))
if "city" in rows[0]:
    raise SystemExit("Already split.")
new = []
for r in rows:
    cities = CITIES[r["region"]]
    w = [c[3] if r["shoe_line"] == "Trail" else c[2] for c in cities]
    sold = split(int(r["pairs_sold"]), w)
    ret = split(int(r["pairs_returned"]), w)
    for (city, st, _, _), s, rt in zip(cities, sold, ret):
        if s == 0:
            continue
        rt = min(rt, s)
        new.append({"month": r["month"], "region": r["region"], "state": st, "city": city,
                    "channel": r["channel"], "shoe_line": r["shoe_line"], "model": r["model"],
                    "pairs_sold": s, "pairs_returned": rt, "price": r["price"], "sales": s * int(float(r["price"]))})
with open(P, "w", newline="") as f:
    wtr = csv.DictWriter(f, fieldnames=list(new[0].keys()))
    wtr.writeheader(); wtr.writerows(new)
print(len(new), "rows")
