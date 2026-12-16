"""Builds data/practice-messy-coffee.csv for the Chapter 2 cleaning tutorial.

A tiny, deliberately messy file. Problems planted (for the instructor):
- "Pier Street" also spelled "Pier St." (4 rows)
- sales stored as text with "$" and commas
- wait_minutes of 999 (2 rows; a placeholder for "unknown")
- 2 exact duplicate rows
- 2 rows from a "TEST" store
- 2 blank sales values

    python3 tools/make_practice_messy.py
"""
import os
import random

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
random.seed(5)
stores = ["Pier Street", "Market Square", "College Way"]
rows = []
for m in range(1, 9):
    month = f"2025-{m:02d}"
    for st in stores:
        sales = round(random.uniform(3800, 6200), 0)
        wait = random.randint(8, 16)
        name = st
        if st == "Pier Street" and m in (2, 4, 6, 8):
            name = "Pier St."
        rows.append([name, month, f"${sales:,.0f}", str(wait)])
rows[4][3] = "999"
rows[17][3] = "999"
rows[10][2] = ""
rows[20][2] = ""
rows.insert(8, list(rows[7]))
rows.insert(15, list(rows[14]))
rows.insert(3, ["TEST", "2025-01", "$1", "0"])
rows.insert(12, ["TEST", "2025-04", "$1", "0"])
with open(os.path.join(ROOT, "data", "practice-messy-coffee.csv"), "w") as f:
    f.write("store,month,sales,wait_minutes\n")
    for r in rows:
        s = r[2]
        s = f'"{s}"' if "," in s else s
        f.write(f"{r[0]},{r[1]},{s},{r[3]}\n")
print(len(rows), "rows")
