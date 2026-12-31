"""Builds every chart image in img/ from the course datasets.

Run from the repo root:  python3 tools/make_figures.py
The style follows the book's own advice: gray by default, one accent color
for the point, direct labels instead of legends, no chart junk.
"""
import os
import pandas as pd
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
IMG = os.path.join(ROOT, "img")
EV = pd.read_csv(os.path.join(ROOT, "data", "electric-car-sales.csv"))
AGG = ["World", "Europe", "European Union (27)", "Rest of World"]

ACCENT = "#1f5fa8"
GRAY = "#9aa0a6"
LIGHT = "#d5d8dc"
INK = "#222222"
MUTED = "#666666"

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "axes.spines.top": False,
    "axes.spines.right": False,
    "axes.edgecolor": "#888888",
    "axes.labelcolor": MUTED,
    "xtick.color": MUTED,
    "ytick.color": MUTED,
    "axes.titlelocation": "left",
})


def save(fig, name):
    fig.savefig(os.path.join(IMG, name), dpi=180, bbox_inches="tight", facecolor="white")
    plt.close(fig)


def millions(x, _=None):
    return f"{x/1e6:.0f}M" if x >= 1e6 else f"{x/1e3:.0f}K" if x >= 1e3 else f"{x:.0f}"


# ---------------------------------------------------------------- Chapter 1
def northstar(ax, from_zero=False, title=True):
    labels = ["Loyalty App Stores", "Non-App Stores"]
    vals = [468, 441]
    bars = ax.bar(labels, vals, color=["#1f6fb4", "#b8c4d0"], width=0.55)
    ax.set_ylim(0 if from_zero else 400, 500 if from_zero else 475)
    for b, v in zip(bars, vals):
        ax.text(b.get_x() + b.get_width() / 2, v + (6 if from_zero else 1), f"${v}K",
                ha="center", fontsize=13, fontweight="bold", color=INK)
    ax.set_ylabel("Avg. monthly sales per store ($K)", fontsize=10)
    ax.tick_params(labelsize=11)
    if title:
        ax.set_title("Loyalty App Stores Outperform", fontsize=16, fontweight="bold",
                     color=INK, pad=24)
        ax.text(0, 1.03, "NorthStar Retail  |  Average monthly sales per store, Oct to Dec 2026",
                transform=ax.transAxes, fontsize=9.5, color="#555555")


def ch1_northstar():
    fig, ax = plt.subplots(figsize=(8, 5.5))
    northstar(ax)
    fig.text(0.08, -0.02, "Note: App pilot launched in 12 stores in selected major metro markets. "
             "Non-app group: 86 stores.", fontsize=7.5, color="#888888")
    save(fig, "ch1-northstar-chart.png")


def ch1_explore_explain():
    countries = ["China", "United States", "Germany", "United Kingdom", "France",
                 "Norway", "Japan", "India", "South Korea", "Canada"]
    d = EV[EV.entity.isin(countries)].pivot(index="year", columns="entity", values="ev_sales")

    # Exploratory: every series, default colors, legend, grid. Fine for you, hard for others.
    fig, ax = plt.subplots(figsize=(7, 4.2))
    d.plot(ax=ax, linewidth=1.4)
    ax.grid(True, color="#e5e5e5")
    ax.spines["top"].set_visible(True)
    ax.spines["right"].set_visible(True)
    ax.set_title("ev_sales by entity", fontsize=11, color=INK)
    ax.set_xlabel("year")
    ax.set_ylabel("ev_sales")
    ax.legend(fontsize=7, ncol=2)
    save(fig, "ch1-explore.png")

    # Explanatory: one point, made obvious.
    w = EV[EV.entity == "World"].set_index("year").ev_sales
    c = EV[EV.entity == "China"].set_index("year").ev_sales
    rest = w - c
    fig, ax = plt.subplots(figsize=(7, 4.2))
    ax.plot(rest.index, rest / 1e6, color=GRAY, linewidth=2.2)
    ax.plot(c.index, c / 1e6, color=ACCENT, linewidth=3)
    ax.text(2025.3, c.loc[2025] / 1e6, "China\n13.3M", color=ACCENT, fontsize=10.5,
            fontweight="bold", va="center")
    ax.text(2025.3, rest.loc[2025] / 1e6, "Rest of world\n7.9M", color=MUTED, fontsize=10, va="center")
    ax.set_xlim(2010, 2027.6)
    ax.set_ylim(0, 15)
    ax.set_ylabel("EVs sold per year (millions)", fontsize=9.5)
    ax.set_xticks([2010, 2015, 2020, 2025])
    ax.set_title("China now buys more than 6 in 10 new EVs sold worldwide",
                 fontsize=13, fontweight="bold", color=INK, pad=22)
    ax.text(0, 1.03, "Electric cars sold per year, 2010 to 2025", transform=ax.transAxes,
            fontsize=9.5, color=MUTED)
    save(fig, "ch1-explain.png")


# ---------------------------------------------------------------- Chapter 2
def ch2_gallery():
    y25 = EV[(EV.year == 2025) & (~EV.entity.isin(AGG))]
    w = EV[EV.entity == "World"].set_index("year").ev_sales
    fig, axs = plt.subplots(2, 3, figsize=(12, 7.2))
    fig.subplots_adjust(hspace=0.65, wspace=0.42)

    # 1 compare
    ax = axs[0, 0]
    top = y25.sort_values("ev_sales", ascending=False).head(6).iloc[::-1]
    colors = [ACCENT if n == "China" else GRAY for n in top.entity]
    ax.barh(top.entity, top.ev_sales / 1e6, color=colors)
    ax.set_title("Compare items\nbar chart", fontsize=11, fontweight="bold", color=INK)
    ax.set_xlabel("EVs sold, 2025 (millions)", fontsize=8.5)
    ax.tick_params(labelsize=8.5)

    # 2 change over time
    ax = axs[0, 1]
    ax.plot(w.index, w / 1e6, color=ACCENT, linewidth=2.5)
    ax.set_title("Change over time\nline chart", fontsize=11, fontweight="bold", color=INK)
    ax.set_ylabel("World EVs sold (millions)", fontsize=8.5)
    ax.set_xticks([2010, 2015, 2020, 2025])
    ax.tick_params(labelsize=8.5)

    # 3 part of a whole
    ax = axs[0, 2]
    world = 21.2
    parts = [("China", 13.3), ("Europe", 4.3), ("United States", 1.53)]
    parts.append(("Everywhere else", round(world - sum(p[1] for p in parts), 2)))
    left = 0
    fills = [ACCENT, GRAY, LIGHT, "#eceef0"]
    for i, (name, v) in enumerate(parts):
        ax.barh([0], [v], left=left, color=fills[i], edgecolor="white", height=0.8)
        share = f"{v / world:.0%}"
        if i < 2:
            ax.text(left + v / 2, 0, f"{name}\n{share}", ha="center", va="center", fontsize=8.5,
                    color="white", fontweight="bold")
        else:
            y = -0.75 if i == 2 else -1.25
            ax.plot([left + v / 2] * 2, [-0.42, y + 0.12], color=MUTED, linewidth=0.6)
            ax.text(left + v / 2, y, f"{name} {share}", ha="right" if i == 2 else "right",
                    va="center", fontsize=8, color=INK)
        left += v
    ax.set_ylim(-1.5, 0.8)
    ax.set_yticks([])
    ax.set_xlim(0, world)
    ax.set_xlabel("World EVs sold, 2025 (millions)", fontsize=8.5)
    ax.set_title("Part of a whole\nstacked bar", fontsize=11, fontweight="bold", color=INK)
    ax.tick_params(labelsize=8.5)

    # 4 distribution
    ax = axs[1, 0]
    ax.hist(y25.ev_sales / 1e3, bins=[0, 25, 50, 100, 200, 400, 800, 1600, 14000][:8],
            color=GRAY, edgecolor="white")
    ax.hist(y25.ev_sales / 1e3, bins=range(0, 1001, 50), color=ACCENT, edgecolor="white")
    ax.cla()
    ax.hist((y25.ev_sales / 1e3).clip(upper=1000), bins=range(0, 1051, 50), color=ACCENT,
            edgecolor="white")
    ax.set_title("Distribution\nhistogram", fontsize=11, fontweight="bold", color=INK)
    ax.set_xlabel("EVs sold per country, 2025 (thousands;\nlast bar = 1,000+)", fontsize=8.5)
    ax.set_ylabel("Number of countries", fontsize=8.5)
    ax.tick_params(labelsize=8.5)

    # 5 relationship
    ax = axs[1, 1]
    y20 = EV[(EV.year == 2020) & (~EV.entity.isin(AGG))].set_index("entity").ev_sales
    both = pd.concat([y20, y25.set_index("entity").ev_sales], axis=1, keys=["y20", "y25"]).dropna()
    ax.scatter(both.y20, both.y25, s=18, color=GRAY)
    ax.scatter([both.loc["China", "y20"]], [both.loc["China", "y25"]], s=30, color=ACCENT)
    ax.set_xscale("log")
    ax.set_yscale("log")
    ax.xaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(millions))
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(millions))
    ax.set_xlabel("EVs sold, 2020 (log scale)", fontsize=8.5)
    ax.set_ylabel("EVs sold, 2025 (log scale)", fontsize=8.5)
    ax.set_title("Relationship\nscatterplot", fontsize=11, fontweight="bold", color=INK)
    ax.tick_params(labelsize=8.5)

    # 6 a single number
    ax = axs[1, 2]
    ax.axis("off")
    ax.set_title("One number that matters\nbig number (text)", fontsize=11, fontweight="bold", color=INK)
    ax.text(0.02, 0.55, "21.2M", fontsize=40, fontweight="bold", color=ACCENT, transform=ax.transAxes)
    ax.text(0.02, 0.3, "electric cars sold worldwide\nin 2025, up 21% from 2024", fontsize=10.5,
            color=INK, transform=ax.transAxes, va="top")
    save(fig, "ch2-chart-gallery.png")


def ch2_mean_median():
    # Superstore isn't stored in this repo (it ships with Tableau). Point SUPERSTORE at the
    # Orders CSV to rebuild this figure; otherwise the existing image is kept.
    path = os.environ.get("SUPERSTORE")
    if not path:
        print("skip ch2-mean-median.png (set SUPERSTORE=path/to/Orders.csv)")
        return
    o = pd.read_csv(path, encoding="utf-8-sig")
    t = o.groupby("Order ID").Sales.sum()
    mean, med = t.mean(), t.median()
    fig, ax = plt.subplots(figsize=(8, 4.4))
    ax.hist(t.clip(upper=2000), bins=range(0, 2051, 50), color=LIGHT, edgecolor="white")
    ax.axvline(med, color=ACCENT, linewidth=2.5)
    ax.axvline(mean, color=INK, linewidth=2, linestyle="--")
    top = ax.get_ylim()[1]
    ax.text(med + 25, top * 0.92, f"Median: \\${med:,.0f}\nhalf were\nsmaller", color=ACCENT,
            fontsize=10, fontweight="bold", va="top", zorder=5,
            bbox=dict(facecolor="white", edgecolor="none", pad=2))
    ax.text(mean + 25, top * 0.62, f"Mean: \\${mean:,.0f}\npulled up by a few\nvery big orders",
            color=INK, fontsize=10, va="top")
    ax.set_xlabel("Dollars per order (last bar = \\$2,000 or more)", fontsize=9.5)
    ax.set_ylabel("Number of orders", fontsize=9.5)
    ax.set_title(f"The typical order is \\${med:,.0f}, not \\${mean:,.0f}", fontsize=13, fontweight="bold",
                 color=INK, pad=22)
    ax.text(0, 1.03, f"Superstore, all {len(t):,} orders, 2023 to 2026", transform=ax.transAxes,
            fontsize=9.5, color=MUTED)
    save(fig, "ch2-mean-median.png")


def ch2_trap_fixed():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.6))
    northstar(axs[0], title=False)
    axs[0].set_title("As sent: axis starts at $400K", fontsize=12, fontweight="bold", color="#b3261e")
    northstar(axs[1], from_zero=True, title=False)
    axs[1].set_title("Fixed: axis starts at $0", fontsize=12, fontweight="bold", color=ACCENT)
    fig.subplots_adjust(wspace=0.35)
    save(fig, "ch2-trap-fixed.png")


def ch2_labels():
    us = EV[EV.entity == "United States"].set_index("year").ev_sales
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2))
    ax = axs[0]
    ax.plot(us.index, us, color=GRAY, linewidth=2)
    ax.set_xticks([2010, 2015, 2020, 2025])
    ax.ticklabel_format(axis="y", style="plain")
    ax.set_title("Before: no title, no labels", fontsize=11, color=MUTED)
    ax = axs[1]
    ax.plot(us.index, us / 1e6, color=ACCENT, linewidth=2.5)
    ax.set_xticks([2010, 2015, 2020, 2025])
    ax.set_ylabel("EVs sold per year (millions)", fontsize=9.5)
    ax.set_xlabel("Year", fontsize=9.5)
    ax.text(2025.2, us.loc[2025] / 1e6, "1.53M", color=ACCENT, fontsize=10, fontweight="bold",
            va="center")
    ax.set_xlim(2010, 2027)
    ax.set_title("After: U.S. electric car sales per year, 2010 to 2025", fontsize=11,
                 fontweight="bold", color=INK)
    fig.subplots_adjust(wspace=0.3)
    save(fig, "ch2-labels.png")


# ---------------------------------------------------------------- Chapter 3
# NorthStar is fictional. These numbers are made up for teaching, and chosen so
# the pilot's lift comes almost entirely from 4 stores with sign-up staff.
NS_STORES = [f"Store {n}" for n in (4, 9, 11, 17, 22, 26, 31, 38, 40, 45, 52, 57)]
NS_LIFT = [4.4, 0.6, 3.8, -0.4, 0.2, 4.1, -0.3, 0.5, 3.7, -0.2, 0.1, -0.5]  # pct pts vs comparison
NS_STAFF = {"Store 4", "Store 11", "Store 26", "Store 40"}
NS_MONTHS = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
NS_PILOT = [4.6, 4.3, 4.9, 4.5, 4.2, 4.8, 4.6, 4.4, 4.7, 5.8, 6.2, 6.3]   # YoY growth, %
NS_COMP = [4.5, 4.4, 4.7, 4.6, 4.3, 4.6, 4.7, 4.5, 4.6, 4.7, 4.8, 4.9]


def tile(ax, big, small, color=INK):
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, facecolor="#f6f7f8",
                               edgecolor="none"))
    ax.text(0.06, 0.58, big, transform=ax.transAxes, fontsize=22, fontweight="bold", color=color,
            va="center")
    ax.text(0.06, 0.22, small, transform=ax.transAxes, fontsize=9, color=MUTED, va="center")


def ch3_dump():
    import numpy as np
    rng = np.random.default_rng(3)
    fig = plt.figure(figsize=(12, 7))
    fig.suptitle("NorthStar Loyalty App Dashboard", x=0.02, ha="left", fontsize=13, color=INK)
    gs = fig.add_gridspec(3, 4, hspace=0.75, wspace=0.45)
    titles = ["Sales by store", "Sign-ups by week", "Visits by day", "Basket size",
              "App opens", "Sales by category", "Coupons used", "Members by age",
              "Sales by region", "Returns", "Push opens", "Ratings"]
    pal = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f", "#edc948", "#b07aa1", "#ff9da7"]
    for i, t in enumerate(titles):
        ax = fig.add_subplot(gs[i // 4, i % 4])
        kind = i % 4
        if kind == 0:
            ax.bar(range(8), rng.integers(20, 60, 8), color=pal)
        elif kind == 1:
            for k in range(4):
                ax.plot(rng.integers(5, 30, 10).cumsum(), color=pal[k], linewidth=1)
        elif kind == 2:
            ax.pie(rng.integers(5, 20, 7), colors=pal, textprops={"fontsize": 6})
        else:
            ax.barh(range(5), rng.integers(1, 9, 5), color=pal[:5])
        ax.set_title(t, fontsize=8.5, color=MUTED)
        ax.tick_params(labelsize=6)
        ax.grid(True, color="#eeeeee")
    save(fig, "ch3-dump.png")


def ch3_story():
    fig = plt.figure(figsize=(12, 7.6))
    gs = fig.add_gridspec(3, 3, height_ratios=[0.55, 1.6, 0.42], hspace=0.55, wspace=0.32)
    fig.text(0.125, 0.965, "Did the loyalty app grow sales? A little, and only where staff signed people up",
             fontsize=15, fontweight="bold", color=INK)
    fig.text(0.125, 0.935, "NorthStar Retail  |  12 pilot stores vs. 12 similar metro stores without the app, "
             "Oct to Dec 2026 vs. same months 2025  |  Fictional data", fontsize=9, color=MUTED)
    tile(fig.add_subplot(gs[0, 0]), "+6.1%", "Pilot stores, sales vs. last year", ACCENT)
    tile(fig.add_subplot(gs[0, 1]), "+4.8%", "Similar stores without the app")
    tile(fig.add_subplot(gs[0, 2]), "+1.3 pts", "The app's likely effect: the gap")

    ax = fig.add_subplot(gs[1, :2])
    x = range(12)
    ax.plot(x, NS_COMP, color=GRAY, linewidth=2.2)
    ax.plot(x, NS_PILOT, color=ACCENT, linewidth=3)
    ax.axvline(8.5, color="#bbbbbb", linestyle=":", linewidth=1)
    ax.text(8.6, 7.1, "App launches", fontsize=8.5, color=MUTED)
    ax.text(11.2, NS_PILOT[-1], "Pilot", color=ACCENT, fontsize=10, fontweight="bold", va="center")
    ax.text(11.2, NS_COMP[-1] - 0.15, "Similar\nstores", color=MUTED, fontsize=9.5, va="center")
    ax.set_xticks(list(x))
    ax.set_xticklabels(NS_MONTHS, fontsize=8.5)
    ax.set_xlim(-0.3, 12.6)
    ax.set_ylim(0, 7.5)
    ax.set_ylabel("Sales growth vs. same month last year (%)", fontsize=9)
    ax.set_title("The two groups grew alike until the app launched", fontsize=11, color=INK,
                 fontweight="bold")

    ax = fig.add_subplot(gs[1, 2])
    order = sorted(zip(NS_LIFT, NS_STORES))
    vals = [v for v, _ in order]
    names = [n for _, n in order]
    ax.barh(names, vals, color=[ACCENT if n in NS_STAFF else LIGHT for n in names])
    ax.axvline(0, color="#888888", linewidth=0.8)
    ax.tick_params(labelsize=8)
    ax.set_xlabel("Extra growth vs. similar stores (pts)", fontsize=8.5)
    ax.set_title("4 stores did the work", fontsize=11, color=INK, fontweight="bold")
    ax.text(0.98, 0.02, "Blue: stores with\nsign-up staff", transform=ax.transAxes, ha="right",
            fontsize=8, color=ACCENT)

    ax = fig.add_subplot(gs[2, :])
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, facecolor="#eef3fa",
                               edgecolor="none"))
    ax.text(0.015, 0.5, "Recommendation: don't roll out to all 98 stores yet. Next quarter, put sign-up staff in 20\n"
            "randomly chosen stores and compare them to 20 that don't get them.",
            transform=ax.transAxes, fontsize=10.5, color=INK, va="center")
    save(fig, "ch3-story.png")


def ch3_mountain():
    import numpy as np
    fig, ax = plt.subplots(figsize=(10, 4.4))
    x = np.linspace(0, 10, 300)
    y = 0.6 + 2.6 * np.exp(-((x - 6.2) ** 2) / 4.5)
    ax.plot(x, y, color=ACCENT, linewidth=3)
    beats = [(1.0, "Plot", "Sarah wants to know if the\napp should go to every store."),
             (6.2, "Twist", "Similar stores grew almost as fast.\nThe lift came from 4 stores."),
             (9.4, "Ending", "Test sign-up staff in 20\nrandom stores before rollout.")]
    for bx, name, txt in beats:
        by = 0.6 + 2.6 * np.exp(-((bx - 6.2) ** 2) / 4.5)
        ax.plot(bx, by, "o", color=ACCENT, markersize=10)
        ax.text(bx, by + 0.35, name, ha="center", fontsize=12, fontweight="bold", color=INK)
        if name == "Twist":
            ax.text(bx + 0.75, by + 0.15, txt, ha="left", va="center", fontsize=9, color=MUTED)
        else:
            ax.text(bx, by - 0.5, txt, ha="center", va="top", fontsize=9, color=MUTED)
    ax.set_xlim(-0.6, 10.8)
    ax.set_ylim(-0.9, 4.2)
    ax.set_yticks([])
    ax.set_xticks([])
    ax.set_ylabel("Tension", fontsize=10)
    ax.set_xlabel("Time through the story", fontsize=10)
    save(fig, "ch3-story-mountain.png")


def ch3_context():
    fig, axs = plt.subplots(1, 2, figsize=(10, 2.6))
    tile(axs[0], "$468K", "Avg. monthly sales, pilot stores")
    axs[0].set_title("Before: a number with nothing to compare", fontsize=10, color=MUTED, loc="left")
    axs[1].axis("off")
    axs[1].add_patch(plt.Rectangle((0, 0), 1, 1, transform=axs[1].transAxes, facecolor="#f6f7f8",
                                   edgecolor="none"))
    axs[1].text(0.06, 0.62, "$468K", transform=axs[1].transAxes, fontsize=22, fontweight="bold",
                color=INK, va="center")
    axs[1].text(0.45, 0.62, "+6.1% vs. last year", transform=axs[1].transAxes, fontsize=12,
                fontweight="bold", color=ACCENT, va="center")
    axs[1].text(0.06, 0.2, "Avg. monthly sales, pilot stores\nSimilar stores without the app: +4.8%",
                transform=axs[1].transAxes, fontsize=9, color=MUTED, va="center")
    axs[1].set_title("After: compared to last year and to similar stores", fontsize=10, color=INK,
                     loc="left", fontweight="bold")
    fig.subplots_adjust(wspace=0.08)
    save(fig, "ch3-context.png")


def ch3_layout():
    fig, ax = plt.subplots(figsize=(9, 5.4))
    ax.set_xlim(0, 100)
    ax.set_ylim(0, 60)
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 100, 60, facecolor="white", edgecolor="#888888"))
    boxes = [((3, 52), 94, 6, "1  Title: your point, in a sentence", ACCENT),
             ((3, 41), 29, 9, "2  Key number", INK), ((35.5, 41), 29, 9, "Key number", INK),
             ((68, 41), 29, 9, "Key number", INK),
             ((3, 11), 60, 28, "3  Main chart: the evidence", INK),
             ((66, 11), 31, 28, "4  Supporting chart:\nthe why", INK),
             ((3, 2), 94, 7, "5  So what: recommendation or next step", ACCENT)]
    for (x, y), w, h, label, col in boxes:
        ax.add_patch(plt.Rectangle((x, y), w, h, facecolor="#f3f5f7", edgecolor="#c9ced3"))
        ax.text(x + 1.5, y + h / 2, label, fontsize=10.5, color=col, va="center",
                fontweight="bold" if col == ACCENT else "normal")
    save(fig, "ch3-layout.png")


# ---------------------------------------------------------------- Chapter 4
NS_REGIONS = {
    "Northwest": [14, 15, 17, 19, 22, 26], "Southeast": [22, 20, 18, 15, 13, 11],
    "Midwest": [18, 18, 19, 18, 18, 19], "Northeast": [18, 19, 18, 18, 19, 18],
}
NS_MON6 = ["Month 1", "2", "3", "4", "5", "6"]


def ch4_segments():
    import numpy as np
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2), sharey=True)
    avg = np.mean(list(NS_REGIONS.values()), axis=0)
    ax = axs[0]
    ax.plot(range(6), avg, color=INK, linewidth=3)
    ax.text(5.15, avg[-1], f"All stores\n{avg[-1]:.0f}%", fontsize=10, va="center", color=INK)
    ax.set_title("Chain average: nothing to see here", fontsize=12, fontweight="bold", color=INK)
    ax = axs[1]
    for r, v in NS_REGIONS.items():
        col = ACCENT if r == "Northwest" else ("#c0392b" if r == "Southeast" else LIGHT)
        ax.plot(range(6), v, color=col, linewidth=3 if col != LIGHT else 2)
        if col != LIGHT:
            ax.text(5.15, v[-1], f"{r}\n{v[-1]}%", fontsize=10, va="center", color=col,
                    fontweight="bold")
    ax.text(5.15, 18.5, "Midwest,\nNortheast", fontsize=9, va="center", color=GRAY)
    ax.set_title("By region: two big moves that cancel out", fontsize=12, fontweight="bold", color=INK)
    for ax in axs:
        ax.set_xticks(range(6))
        ax.set_xticklabels(NS_MON6)
        ax.set_xlim(-0.2, 6.3)
        ax.set_ylim(0, 30)
    axs[0].set_ylabel("Shoppers who signed up for the app (%)", fontsize=9.5)
    fig.text(0.125, -0.04, "NorthStar Retail, first six months after the chain-wide app launch. Fictional data.", fontsize=8.5,
             color=MUTED)
    fig.subplots_adjust(wspace=0.35)
    save(fig, "ch4-segments.png")


def ch4_interactive():
    fig = plt.figure(figsize=(11, 6.4))
    fig.text(0.06, 0.95, "Northwest: app sign-ups nearly doubled in six months", fontsize=15,
             fontweight="bold", color=INK)
    fig.text(0.06, 0.915, "Share of shoppers who signed up, by store, in the sixth month after launch  |  Fictional data",
             fontsize=9, color=MUTED)
    # the dropdown
    ax = fig.add_axes([0.06, 0.80, 0.25, 0.07])
    ax.axis("off")
    ax.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax.transAxes, facecolor="white",
                               edgecolor="#888888"))
    ax.text(0.05, 0.5, "Pick your region:  Northwest", transform=ax.transAxes, va="center", fontsize=10.5)
    ax.text(0.93, 0.5, "\u25be", transform=ax.transAxes, va="center", fontsize=12)
    # bar chart
    ax = fig.add_axes([0.2, 0.08, 0.5, 0.66])
    stores = ["Portland Pearl", "Seattle Ballard", "Tacoma Mall", "Spokane North", "Bellevue",
              "Eugene", "Boise", "Salem"][::-1]
    vals = [31, 29, 27, 26, 25, 24, 22, 21][::-1]
    cols = [ACCENT if s == "Portland Pearl" else LIGHT for s in stores]
    ax.barh(stores, vals, color=cols)
    for i, v in enumerate(vals):
        ax.text(v + 0.4, i, f"{v}%", va="center", fontsize=9, color=MUTED)
    ax.set_xlim(0, 36)
    ax.set_xlabel("Shoppers who signed up (%)", fontsize=9)
    ax.tick_params(labelsize=9.5)
    # tooltip
    ax2 = fig.add_axes([0.58, 0.62, 0.36, 0.2])
    ax2.axis("off")
    ax2.add_patch(plt.Rectangle((0, 0), 1, 1, transform=ax2.transAxes, facecolor="white",
                                edgecolor="#555555", linewidth=1))
    ax2.text(0.05, 0.75, "Portland Pearl", transform=ax2.transAxes, fontsize=11, fontweight="bold")
    ax2.text(0.05, 0.38, "31% of shoppers signed up in month 6,\nup from 15% in month 1. 1st of 8 in Northwest.",
             transform=ax2.transAxes, fontsize=9.5, color=INK, va="center")
    # callouts
    for x, y, t in [(0.33, 0.835, "1  Filter: everyone starts\n   with their own region"),
                    (0.73, 0.55, "2  Tooltip: details only for\n   the people who ask")]:
        fig.text(x, y, t, fontsize=9.5, color="#d35400", va="center", fontweight="bold")
    save(fig, "ch4-interactive.png")


# ---------------------------------------------------------------- Chapter 5
NS_SALES_Y1 = [402, 410, 431, 438, 445, 452, 449, 455, 447, 470, 492, 541]  # $K per store, fictional
NS_SALES_Y2 = [431, 437, 457, 466, 470, 481, 478, 484, 476, 498, 521, 572]


def ch5_january():
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2))
    m = ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"]
    ax = axs[0]
    x = list(range(13))
    seq = NS_SALES_Y1[-1:] + NS_SALES_Y2[:12]
    ax.plot(range(2), seq[:2], color="#c0392b", linewidth=3)
    ax.plot(range(1, 13), seq[1:], color=GRAY, linewidth=2)
    ax.set_xticks(range(13))
    ax.set_xticklabels(["Dec"] + m, fontsize=8)
    ax.set_ylim(0, 620)
    ax.text(0.3, 590, "Jan vs. Dec: -20%", color="#c0392b", fontsize=10, fontweight="bold")
    ax.set_title("Compared to last month: panic", fontsize=12, fontweight="bold", color=INK, loc="left")
    ax.set_ylabel("Avg. monthly sales per store ($K)", fontsize=9)
    ax = axs[1]
    ax.plot(range(12), NS_SALES_Y1, color=LIGHT, linewidth=2.5)
    ax.plot(range(12), NS_SALES_Y2, color=ACCENT, linewidth=3)
    ax.text(11.2, NS_SALES_Y2[-1], "This year", color=ACCENT, fontsize=10, fontweight="bold", va="center")
    ax.text(11.2, NS_SALES_Y1[-1] - 25, "Last year", color=GRAY, fontsize=10, va="center")
    ax.set_xticks(range(12))
    ax.set_xticklabels(m, fontsize=8)
    ax.set_xlim(-0.3, 13.2)
    ax.set_ylim(0, 620)
    ax.text(0, 575, "Jan vs. last Jan: +7%", color=ACCENT, fontsize=10, fontweight="bold")
    ax.set_title("Compared to the same month last year: fine", fontsize=12, fontweight="bold", color=INK, loc="left")
    fig.text(0.125, -0.03, "NorthStar Retail, two years of monthly sales. Fictional data.", fontsize=8.5, color=MUTED)
    fig.subplots_adjust(wspace=0.25)
    save(fig, "ch5-january.png")


def ch5_index():
    fig, axs = plt.subplots(1, 2, figsize=(11.5, 4.2))
    yrs = list(range(2020, 2027))
    big = [5200, 5350, 5500, 5650, 5800, 5950, 6100]   # members, fictional
    small = [400, 480, 590, 720, 880, 1060, 1290]
    ax = axs[0]
    ax.plot(yrs, big, color=GRAY, linewidth=2.5)
    ax.plot(yrs, small, color=ACCENT, linewidth=3)
    ax.text(2026.15, big[-1], "Portland", color=GRAY, fontsize=10, va="center")
    ax.text(2026.15, small[-1], "Boise", color=ACCENT, fontsize=10, va="center", fontweight="bold")
    ax.set_xlim(2019.7, 2027.3)
    ax.set_ylim(0, 7000)
    ax.set_ylabel("App members", fontsize=9)
    ax.set_title("Raw numbers: Portland looks like the story", fontsize=12, fontweight="bold", color=INK, loc="left")
    ax = axs[1]
    ib = [v / big[0] * 100 for v in big]
    isml = [v / small[0] * 100 for v in small]
    ax.plot(yrs, ib, color=GRAY, linewidth=2.5)
    ax.plot(yrs, isml, color=ACCENT, linewidth=3)
    ax.axhline(100, color="#bbbbbb", linewidth=0.8, linestyle=":")
    ax.text(2026.15, ib[-1], f"Portland\n{ib[-1]:.0f}", color=GRAY, fontsize=10, va="center")
    ax.text(2026.15, isml[-1], f"Boise\n{isml[-1]:.0f}", color=ACCENT, fontsize=10, va="center", fontweight="bold")
    ax.set_xlim(2019.7, 2027.3)
    ax.set_ylabel("Index (2020 = 100)", fontsize=9)
    ax.set_title("Indexed to 2020: Boise is the story", fontsize=12, fontweight="bold", color=INK, loc="left")
    fig.text(0.125, -0.03, "NorthStar Retail app members in two stores. Fictional data.", fontsize=8.5, color=MUTED)
    fig.subplots_adjust(wspace=0.3)
    save(fig, "ch5-index.png")


def ch5_ci():
    fig, ax = plt.subplots(figsize=(9, 3.4))
    rows = [("Sales growth: staff stores\nvs. comparison stores", 1.8, 0.4, 3.2, ACCENT),
            ("Basket size growth: staff stores\nvs. comparison stores", 0.7, -1.0, 2.4, GRAY)]
    for i, (lab, est, lo, hi, col) in enumerate(rows):
        y = 1 - i
        ax.plot([lo, hi], [y, y], color=col, linewidth=3, solid_capstyle="round")
        ax.plot(est, y, "o", color=col, markersize=11)
        ax.text(hi + 0.15, y, f"{est:+.1f} pts  (range {lo:+.1f} to {hi:+.1f})", va="center", fontsize=10, color=col)
    ax.axvline(0, color="#888888", linewidth=1, linestyle="--")
    ax.text(0.05, 1.45, "No difference", fontsize=9, color=MUTED)
    ax.set_yticks([1, 0])
    ax.set_yticklabels([r[0] for r in rows], fontsize=10)
    ax.set_ylim(-0.6, 1.7)
    ax.set_xlim(-2, 6.5)
    ax.set_xlabel("Difference, in percentage points (dot = best estimate, line = 95% confidence interval)", fontsize=9)
    save(fig, "ch5-ci.png")


# ---------------------------------------------------------------- Chapter 6
NS_CATS = [("Grocery", 31), ("Home", 19), ("Apparel", 15), ("Electronics", 12), ("Beauty", 9),
           ("Toys", 8), ("Garden", 6)]


def ch6_pie_bar():
    fig, axs = plt.subplots(1, 2, figsize=(11, 4.2), gridspec_kw={"width_ratios": [1, 1.2]})
    pal = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f", "#edc948", "#b07aa1"]
    axs[0].pie([v for _, v in NS_CATS], labels=[n for n, _ in NS_CATS], colors=pal, startangle=90,
               counterclock=False, textprops={"fontsize": 9})
    axs[0].set_title("Which is bigger: Apparel or Electronics?", fontsize=11.5, color=INK, fontweight="bold")
    ax = axs[1]
    names = [n for n, _ in NS_CATS][::-1]
    vals = [v for _, v in NS_CATS][::-1]
    ax.barh(names, vals, color=[ACCENT if n == "Grocery" else LIGHT for n in names])
    for i, v in enumerate(vals):
        ax.text(v + 0.5, i, f"{v}%", va="center", fontsize=9.5, color=MUTED)
    ax.set_xlim(0, 36)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_title("Same data, sorted bars: easy", fontsize=11.5, color=INK, fontweight="bold", loc="left")
    fig.text(0.125, -0.02, "NorthStar Retail, share of sales by category. Fictional data.", fontsize=8.5, color=MUTED)
    save(fig, "ch6-pie-bar.png")


def ch6_mix():
    import numpy as np
    fig, ax = plt.subplots(figsize=(10, 3.8))
    yrs = ["2023", "2024", "2025", "2026"]
    instore = [88, 85, 82, 79]
    pickup = [7, 8, 8, 8]
    online = [5, 7, 10, 13]
    left = np.zeros(4)
    for vals, lab, col in [(instore, "In-store", LIGHT), (pickup, "Curbside pickup", "#9fb8d6"),
                           (online, "Delivery", ACCENT)]:
        ax.barh(yrs, vals, left=left, color=col, edgecolor="white")
        for i, v in enumerate(vals):
            ax.text(left[i] + v / 2, i, f"{v}%", ha="center", va="center", fontsize=9,
                    color="white" if col == ACCENT else INK)
        left += vals
    ax.set_xlim(0, 100)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.invert_yaxis()
    ax.set_ylim(3.5, -0.9)
    ax.set_title("Total sales grew 3% a year. Delivery's share nearly tripled.", fontsize=12,
                 fontweight="bold", color=INK, loc="left", pad=26)
    for x, t, c in [(0.0, "In-store", MUTED), (0.12, "Curbside pickup", "#6f8fb8"), (0.32, "Delivery", ACCENT)]:
        ax.text(x, 1.02, t, transform=ax.transAxes, fontsize=10, color=c, fontweight="bold")
    fig.text(0.125, -0.02, "NorthStar Retail, share of sales by channel. Fictional data.", fontsize=8.5, color=MUTED)
    save(fig, "ch6-mix.png")


def ch6_waterfall():
    fig, ax = plt.subplots(figsize=(10, 4.4))
    steps = [("Profit\n2025", 52.0, "total"), ("More\ndelivery\norders", 6.5, "up"),
             ("Higher\nwages", -4.0, "down"), ("Delivery\nfees", -3.5, "down"),
             ("Fewer\nmarkdowns", 2.0, "up"), ("Profit\n2026", 53.0, "total")]
    run = 0
    for i, (lab, v, kind) in enumerate(steps):
        if kind == "total":
            ax.bar(i, v, color=GRAY, width=0.6)
            ax.text(i, v + 0.8, f"${v:.0f}M", ha="center", fontsize=10, color=INK, fontweight="bold")
            run = v
        else:
            bottom = run if v > 0 else run + v
            ax.bar(i, abs(v), bottom=bottom, color=ACCENT if v > 0 else "#c0392b", width=0.6)
            ax.text(i, run + max(v, 0) + 0.8, f"{v:+.1f}", ha="center", fontsize=10,
                    color=ACCENT if v > 0 else "#c0392b")
            run += v
    ax.set_xticks(range(len(steps)))
    ax.set_xticklabels([s[0] for s in steps], fontsize=9)
    ax.set_ylim(0, 64)
    ax.set_ylabel("Profit ($M)", fontsize=9)
    ax.set_title("Profit barely moved, but a lot happened underneath", fontsize=12, fontweight="bold",
                 color=INK, loc="left")
    fig.text(0.125, -0.08, "NorthStar Retail. Fictional data.", fontsize=8.5, color=MUTED)
    save(fig, "ch6-waterfall.png")


def ch6_percapita():
    fig, axs = plt.subplots(1, 2, figsize=(11, 3.8), sharey=True)
    st = ["Washington", "Oregon", "Idaho", "Montana"]
    members = [41000, 22000, 9500, 6800]          # fictional
    pop = [7.9, 4.3, 2.0, 1.1]                   # millions, rounded
    per = [m / p / 1000 for m, p in zip(members, pop)]
    axs[0].barh(st[::-1], members[::-1], color=LIGHT)
    for i, v in enumerate(members[::-1]):
        axs[0].text(v + 600, i, f"{v:,}", va="center", fontsize=9, color=MUTED)
    axs[0].set_title("Total app members", fontsize=11.5, color=INK, fontweight="bold", loc="left")
    axs[0].set_xlim(0, 50000)
    axs[0].set_xticks([])
    order = per[::-1]
    axs[1].barh(st[::-1], order, color=[ACCENT if v == max(per) else LIGHT for v in order])
    for i, v in enumerate(order):
        axs[1].text(v + 0.1, i, f"{v:.1f}", va="center", fontsize=9, color=MUTED)
    axs[1].set_title("Members per 1,000 residents", fontsize=11.5, color=INK, fontweight="bold", loc="left")
    axs[1].set_xlim(0, 8)
    axs[1].set_xticks([])
    for ax in axs:
        ax.spines["bottom"].set_visible(False)
    fig.text(0.125, -0.03, "NorthStar Retail app members by state (fictional). Populations rounded.", fontsize=8.5, color=MUTED)
    save(fig, "ch6-percapita.png")


# ---------------------------------------------------------------- Chapter 7
NS_REG_RET = [("Northwest", 5.8), ("Mountain", 6.1), ("Midwest", 6.0), ("Northeast", 5.7),
              ("Southeast", 9.4), ("Southwest", 6.3), ("Texas", 5.9), ("California", 6.2)]


def ch7_before_after():
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.6))
    pal = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f", "#edc948", "#b07aa1", "#ff9da7"]
    names = [n for n, _ in NS_REG_RET]
    vals = [v for _, v in NS_REG_RET]
    ax = axs[0]
    ax.bar(names, vals, color=pal, edgecolor="black", linewidth=0.8)
    ax.grid(True, axis="both", color="#999999", linewidth=0.8)
    ax.set_axisbelow(True)
    for sp in ax.spines.values():
        sp.set_visible(True)
        sp.set_color("black")
    ax.set_xticks(range(len(names)))
    ax.set_xticklabels(names, rotation=45, ha="right", fontsize=8.5)
    for i, v in enumerate(vals):
        ax.text(i, v + 0.15, f"{v:.2f}%", ha="center", fontsize=7.5)
    ax.set_ylim(0, 11)
    ax.set_title("Return Rate by Region (FY2026)", fontsize=12, color=INK)
    ax.set_ylabel("RETURN_RATE_PCT", fontsize=8.5)
    ax.legend(handles=[plt.Rectangle((0, 0), 1, 1, color=c) for c in pal], labels=names, fontsize=7,
              loc="upper left", ncol=2, frameon=True)
    ax = axs[1]
    order = sorted(NS_REG_RET, key=lambda t: -t[1])
    n2 = [n for n, _ in order][::-1]
    v2 = [v for _, v in order][::-1]
    ax.barh(n2, v2, color=["#c0392b" if n == "Southeast" else LIGHT for n in n2])
    for i, v in enumerate(v2):
        ax.text(v + 0.12, i, f"{v:.1f}%", va="center", fontsize=9.5,
                color="#c0392b" if n2[i] == "Southeast" else MUTED,
                fontweight="bold" if n2[i] == "Southeast" else "normal")
    ax.set_xlim(0, 11)
    ax.set_xticks([])
    ax.spines["bottom"].set_visible(False)
    ax.set_title("Southeast returns are 50% above every other region", fontsize=12, color=INK,
                 fontweight="bold", loc="left")
    fig.text(0.53, -0.03, "NorthStar Retail, share of items returned, 2026. Fictional data.", fontsize=8.5, color=MUTED)
    fig.subplots_adjust(wspace=0.35)
    save(fig, "ch7-before-after.png")


def ch7_preattentive():
    import numpy as np
    rng = np.random.default_rng(7)
    digits = rng.integers(1, 10, size=(6, 14))
    digits[digits == 7] = 5
    spots = [(0, 3), (1, 10), (2, 6), (3, 1), (4, 12), (5, 8)]
    for r, c in spots:
        digits[r, c] = 7
    fig, axs = plt.subplots(1, 2, figsize=(12, 2.8))
    for k, ax in enumerate(axs):
        ax.axis("off")
        ax.set_xlim(-0.5, 13.5)
        ax.set_ylim(5.8, -0.8)
        for r in range(6):
            for c in range(14):
                d = digits[r, c]
                hot = k == 1 and d == 7
                ax.text(c, r, str(d), ha="center", va="center", fontsize=13,
                        color="#c0392b" if hot else INK, fontweight="bold" if hot else "normal")
    axs[0].set_title("How many 7s?", fontsize=12, color=INK, fontweight="bold", loc="left")
    axs[1].set_title("Now how many?", fontsize=12, color=INK, fontweight="bold", loc="left")
    save(fig, "ch7-preattentive.png")


def ch7_outliers():
    import numpy as np
    rng = np.random.default_rng(11)
    waits = list(np.clip(rng.normal(31, 4, 23), 20, 42).round(1)) + [52.0]
    names = [f"Store {i}" for i in range(1, 25)]
    mean = float(np.mean(waits))
    sd = float(np.std(waits, ddof=1))
    fig, ax = plt.subplots(figsize=(11, 3.0))
    ax.axvspan(mean - sd, mean + sd, color="#eef3fa")
    ax.axvline(mean, color=GRAY, linewidth=1)
    ys = rng.uniform(-0.25, 0.25, len(waits))
    for w, y, n in zip(waits, ys, names):
        out = w > mean + 2 * sd
        ax.plot(w, y, "o", color="#c0392b" if out else GRAY, markersize=10 if out else 7, alpha=1 if out else 0.8)
        if out:
            ax.text(w, y + 0.12, f"Store 24: {w:.0f} min,\nover 3 SDs above average", ha="center", va="bottom",
                    fontsize=9.5, color="#c0392b", fontweight="bold")
    ax.text(mean, -0.55, f"Average {mean:.0f} min", ha="center", fontsize=9, color=MUTED)
    ax.text(mean + sd, 0.48, "+1 SD", ha="center", fontsize=8.5, color=ACCENT)
    ax.text(mean - sd, 0.48, "-1 SD", ha="center", fontsize=8.5, color=ACCENT)
    ax.set_ylim(-0.7, 0.85)
    ax.set_yticks([])
    ax.spines["left"].set_visible(False)
    ax.set_xlabel("Average checkout wait at peak hours (minutes)", fontsize=9)
    fig.text(0.125, -0.14, "NorthStar Retail, 24 stores. Shaded band: within one standard deviation of the average. Fictional data.",
             fontsize=8.5, color=MUTED)
    save(fig, "ch7-outliers.png")
    return mean, sd, waits[-1]



def ch4_before_after():
    import numpy as np
    from matplotlib.patches import Rectangle, FancyBboxPatch
    rng = np.random.default_rng(4)
    fig, axs = plt.subplots(1, 2, figsize=(12, 5.2))
    for ax in axs:
        ax.set_xlim(0, 10); ax.set_ylim(0, 10); ax.axis("off")
        ax.add_patch(Rectangle((0, 0), 10, 10, fill=False, edgecolor="#bbbbbb", lw=1.2))
    # before
    ax = axs[0]
    ax.text(0.3, 9.4, "Sales Dashboard", fontsize=11, color=INK)
    for i, lab in enumerate(["Region", "State", "City", "Segment", "Category", "Sub-Cat.", "Ship Mode", "Year"]):
        x = 0.3 + (i % 4) * 2.4; y = 8.35 - (i // 4) * 0.75
        ax.add_patch(Rectangle((x, y), 2.2, 0.55, facecolor="#f2f2f2", edgecolor="#999999", lw=0.8))
        ax.text(x + 0.1, y + 0.17, lab + " (All) \u25be", fontsize=7, color=MUTED)
    pal = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f", "#edc948", "#b07aa1"]
    for k in range(6):
        x0 = 0.3 + (k % 3) * 3.2; y0 = 3.9 - (k // 3) * 3.6
        ax.add_patch(Rectangle((x0, y0), 3.0, 3.2, fill=False, edgecolor="#cccccc", lw=0.8))
        vals = rng.uniform(0.4, 2.4, 6)
        for j, v in enumerate(vals):
            ax.add_patch(Rectangle((x0 + 0.25 + j * 0.45, y0 + 0.3), 0.35, v, color=pal[(j + k) % 7]))
    ax.set_title("Before: everything, for everyone", fontsize=12, color=INK, fontweight="bold")
    # after
    ax = axs[1]
    ax.text(0.3, 9.25, "Which region needs attention this quarter?", fontsize=11.5, color=INK, fontweight="bold")
    ax.add_patch(Rectangle((7.4, 8.2), 2.3, 0.6, facecolor="#f2f2f2", edgecolor="#999999", lw=0.8))
    ax.text(7.5, 8.38, "Region (All) \u25be", fontsize=8, color=MUTED)
    for i, lab in enumerate(["Sales", "Profit", "Return rate"]):
        x = 0.3 + i * 2.4
        ax.add_patch(Rectangle((x, 7.0), 2.2, 1.2, facecolor="white", edgecolor="#cccccc", lw=0.8))
        ax.text(x + 0.15, 7.75, lab, fontsize=8, color=MUTED)
        ax.add_patch(Rectangle((x + 0.15, 7.25), 1.2, 0.3, color=LIGHT))
    names = ["West", "East", "Central", "South"]
    lens = [6.8, 5.9, 4.6, 2.4]
    for i, (n, L) in enumerate(zip(names, lens)):
        y = 5.6 - i * 1.3
        ax.text(0.3, y + 0.25, n, fontsize=9, color=INK if n == "South" else MUTED,
                fontweight="bold" if n == "South" else "normal")
        ax.add_patch(Rectangle((1.6, y), L, 0.7, color=ACCENT if n == "South" else LIGHT))
    ax.text(1.6 + 2.4 + 0.2, 1.7 + 0.22, "\u2190 the one to look at", fontsize=9, color=ACCENT)
    ax.set_title("After: one question, one place to look", fontsize=12, color=INK, fontweight="bold")
    fig.text(0.13, 0.01, "Sketches of a dashboard, not real data.", fontsize=8.5, color=MUTED)
    fig.subplots_adjust(wspace=0.12)
    save(fig, "ch4-before-after.png")


def ch8_before_after():
    import csv
    rows = [r for r in csv.DictReader(open(os.path.join(ROOT, "data", "electric-car-sales.csv"))) if r["year"] == "2025"]
    allrows = sorted(rows, key=lambda r: -float(r["ev_sales"]))[:10]
    fig, axs = plt.subplots(1, 2, figsize=(12, 4.8))
    ax = axs[0]
    pal = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f", "#edc948", "#b07aa1", "#ff9da7", "#9c755f", "#bab0ac"]
    names = [r["entity"] for r in allrows]
    vals = [float(r["ev_sales"]) for r in allrows]
    ax.bar(range(len(names)), vals, color=pal)
    ax.set_xticks(range(len(names)))
    ax.set_xticklabels(names, rotation=45, ha="right", fontsize=8)
    ax.set_title("EV Sales by Entity (2025)", fontsize=12, color=INK)
    ax.set_ylabel("ev_sales", fontsize=9)
    ax.text(0.98, 0.97, "AI's first draft", transform=ax.transAxes, ha="right", va="top", fontsize=10,
            color="#c0392b", fontweight="bold")
    ax = axs[1]
    countries = sorted([r for r in rows if r["code"] and not r["code"].startswith("OWID")],
                       key=lambda r: -float(r["ev_sales"]))[:8][::-1]
    n2 = [r["entity"] for r in countries]
    v2 = [float(r["ev_sales"]) for r in countries]
    ax.barh(n2, v2, color=[ACCENT if n == "China" else LIGHT for n in n2])
    for i, v in enumerate(v2):
        ax.text(v + 1.5e5, i, f"{v/1e6:.1f}M" if v >= 1e6 else f"{v/1e3:.0f}K", va="center", fontsize=9.5,
                color=ACCENT if n2[i] == "China" else MUTED, fontweight="bold" if n2[i] == "China" else "normal")
    ax.set_xticks([]); ax.spines["bottom"].set_visible(False)
    ax.set_xlim(0, 15.5e6)
    ax.set_title("China bought more than 8 times as many EVs\nas the U.S. in 2025", fontsize=12, color=INK,
                 fontweight="bold", loc="left")
    ax.text(0.98, 0.02, "After you fix it", transform=ax.transAxes, ha="right", fontsize=10, color=ACCENT,
            fontweight="bold")
    fig.text(0.13, -0.16, "New electric cars sold in 2025, top countries. Data: IEA Global EV Outlook 2026, via Our World in Data.",
             fontsize=8.5, color=MUTED)
    fig.subplots_adjust(wspace=0.3)
    save(fig, "ch8-before-after.png")

def ch2_three_ways():
    # Same twelve numbers, three designs. Idea: Brent Dykes. Needs SUPERSTORE, like ch2_mean_median.
    path = os.environ.get("SUPERSTORE")
    if not path:
        print("skip ch2-three-ways.png (set SUPERSTORE=path/to/Orders.csv)")
        return
    d = pd.read_csv(path)
    if not pd.api.types.is_numeric_dtype(d["Sales"]):
        d["Sales"] = d["Sales"].str.replace(r"[$,]", "", regex=True).astype(float)
    regs = ["West", "East", "Central", "South"]
    cats = ["Furniture", "Office Supplies", "Technology"]
    t = d.pivot_table(index="Region", columns="Category", values="Sales", aggfunc="sum").loc[regs, cats] / 1e3
    assert [t.loc[r].idxmax() for r in regs] == ["Furniture"] + ["Technology"] * 3
    assert [t[c].idxmax() for c in cats] == ["West", "West", "East"]
    ccol = dict(zip(cats, ["#8a9097", "#cfd3d7", ACCENT]))
    rcol = dict(zip(regs, [ACCENT, "#7fa8d1", "#a9aeb4", "#d5d8dc"]))
    fig, axs = plt.subplots(3, 1, figsize=(9, 13))
    fig.subplots_adjust(hspace=0.55)

    def grouped(ax, outer, inner, val, col, title, sub):
        w = 0.8 / len(inner)
        for j, n in enumerate(inner):
            xs = [i - 0.4 + w * (j + 0.5) for i in range(len(outer))]
            vs = [val(o, n) for o in outer]
            ax.bar(xs, vs, width=w * 0.94, color=col[n], label=n)
            for x, v in zip(xs, vs):
                ax.text(x, v + 5, f"${v:.0f}K", ha="center", fontsize=9, color=MUTED)
        ax.set_xticks(range(len(outer)))
        ax.set_xticklabels(outer, fontsize=11.5)
        ax.set_ylim(0, 300)
        ax.legend(frameon=False, ncol=len(inner), fontsize=10, loc="upper left", bbox_to_anchor=(-0.01, 1.1))
        finish(ax, title, sub)

    def finish(ax, title, sub):
        ax.set_yticks([])
        ax.spines["left"].set_visible(False)
        ax.tick_params(length=0)
        ax.set_title(title, fontsize=13.5, fontweight="bold", color=INK, pad=48)
        ax.text(0, 1.115, sub, transform=ax.transAxes, fontsize=10.5, color=MUTED)

    grouped(axs[0], regs, cats, lambda o, n: t.loc[o, n], ccol,
            "1. Technology is the top seller everywhere but the West", "Total sales, grouped by region")
    grouped(axs[1], cats, regs, lambda o, n: t.loc[n, o], rcol,
            "2. The West leads two categories, and the East leads technology", "Total sales, grouped by category")
    ax = axs[2]
    base = [0] * 4
    for c in cats:
        vs = t[c].tolist()
        ax.bar(regs, vs, bottom=base, color=ccol[c], width=0.6, label=c)
        base = [b + v for b, v in zip(base, vs)]
    for i, b in enumerate(base):
        ax.text(i, b + 10, f"${b:.0f}K", ha="center", fontsize=11, fontweight="bold", color=INK)
    ax.set_ylim(0, 880)
    ax.tick_params(axis="x", labelsize=11.5)
    ax.legend(frameon=False, ncol=3, fontsize=10, loc="upper left", bbox_to_anchor=(-0.01, 1.1))
    finish(ax, "3. The West sells the most overall", "Total sales, stacked by category")
    save(fig, "ch2-three-ways.png")


def ch5_spaghetti():
    # Two ways to untangle. Options: Brent Dykes (and Knaflic's spaghetti case study).
    names = ["United Kingdom", "Netherlands", "Spain", "Germany", "France", "Italy", "Belgium", "Sweden", "Norway"]
    d = EV[EV.entity.isin(names) & (EV.year >= 2018)].pivot(index="year", columns="entity", values="ev_sales")[names] / 1e3
    grew = [n for n in names if (d[n].diff().dropna() > 0).all()]
    assert grew == ["United Kingdom", "Netherlands", "Spain"], grew
    pal = ["#4e79a7", "#f28e2b", "#e15759", "#76b7b2", "#59a14f", "#edc948", "#b07aa1", "#ff9da7", "#9c755f"]
    fig = plt.figure(figsize=(12, 13))
    gs = fig.add_gridspec(5, 6, height_ratios=[1.5, 0.12, 0.62, 0.62, 0.62], hspace=0.55, wspace=0.55)
    a = fig.add_subplot(gs[0, :3])
    for n, c in zip(names, pal):
        a.plot(d.index, d[n], color=c, linewidth=1.8, marker="o", markersize=3.5, label=n)
    a.grid(True, color="#dddddd")
    a.legend(fontsize=8, loc="upper left")
    a.set_title("Before: nine lines, no point", fontsize=13, color=INK, pad=26)
    a.set_ylabel("EVs sold (thousands)", fontsize=9.5)
    b = fig.add_subplot(gs[0, 3:])
    for n in names:
        if n != "Germany":
            b.plot(d.index, d[n], color=LIGHT, linewidth=1.6)
    g = d["Germany"]
    b.plot(g.index, g, color=ACCENT, linewidth=3)
    for y, dy in ((2022, 28), (2024, -62), (2025, 28)):
        b.plot(y, g[y], "o", color=ACCENT)
        b.text(y, g[y] + dy, f"{g[y]:.0f}K", ha="center", color=ACCENT, fontweight="bold", fontsize=11)
    b.text(2020.15, 560, "Germany", color=ACCENT, fontweight="bold", fontsize=11.5, ha="right")
    b.text(2025, 20, "Eight other countries", color=MUTED, fontsize=9.5, ha="right")
    b.set_ylim(0, 960)
    a.set_ylim(0, 960)
    b.set_title("Option 1: Germany fell two years in a row,\nthen hit a new high", fontsize=13, fontweight="bold", color=INK, pad=12)
    for i, n in enumerate(names):
        ax = fig.add_subplot(gs[2 + i // 3, 2 * (i % 3):2 * (i % 3) + 2])
        on = n in grew
        ax.plot(d.index, d[n], color=ACCENT if on else GRAY, linewidth=2.6)
        ax.text(2025.25, d[n][2025], f"{d[n][2025]:.0f}K", va="center", fontsize=10, color=ACCENT if on else MUTED)
        ax.set_ylim(0, 960)
        ax.set_xlim(2018, 2026.6)
        ax.set_xticks([2018, 2025])
        ax.set_yticks([0, 500])
        ax.set_title(n, fontsize=11, color=ACCENT if on else MUTED, fontweight="bold" if on else "normal", pad=4)
        if i == 0:
            ax.text(0, 1.42, "Option 2: Only three of the nine grew every year", transform=ax.transAxes,
                    fontsize=13, fontweight="bold", color=INK)
    fig.text(0.125, 0.075, "Electric cars sold per year, 2018 to 2025, in thousands. Data: IEA Global EV Outlook 2026, via Our World in Data.",
             fontsize=9, color=MUTED)
    save(fig, "ch5-spaghetti.png")

if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    ch1_northstar()
    ch1_explore_explain()
    ch2_gallery()
    ch2_mean_median()
    ch2_three_ways()
    ch2_trap_fixed()
    ch2_labels()
    ch3_dump()
    ch3_story()
    ch3_mountain()
    ch3_context()
    ch3_layout()
    ch4_segments()
    ch4_interactive()
    ch5_january()
    ch5_index()
    ch5_ci()
    ch5_spaghetti()
    ch6_pie_bar()
    ch6_mix()
    ch6_waterfall()
    ch6_percapita()
    ch7_before_after()
    ch4_before_after()
    ch8_before_after()
    ch7_preattentive()
    ch7_outliers()
    print("figures written to", IMG)
