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
    y25 = EV[(EV.year == 2025) & (~EV.entity.isin(AGG))].sort_values("ev_sales")
    mean, med = y25.ev_sales.mean(), y25.ev_sales.median()
    fig, ax = plt.subplots(figsize=(8, 4.4))
    vals = y25.ev_sales.clip(upper=1_000_000) / 1e3
    ax.hist(vals, bins=range(0, 1051, 25), color=LIGHT, edgecolor="white")
    ax.axvline(med / 1e3, color=ACCENT, linewidth=2.5)
    ax.axvline(mean / 1e3, color=INK, linewidth=2, linestyle="--")
    ax.set_ylim(0, 30)
    ax.text(med / 1e3 + 12, 27, f"Median: {med/1e3:.0f}K\nhalf the countries\nsold fewer", color=ACCENT,
            fontsize=10, fontweight="bold", va="top")
    ax.text(mean / 1e3 + 12, 20, f"Mean: {mean/1e3:.0f}K\npulled up by China,\nthe U.S., and Germany",
            color=INK, fontsize=10, va="top")
    ax.set_xlabel("EVs sold per country, 2025 (thousands; last bar = 1,000+)", fontsize=9.5)
    ax.set_ylabel("Number of countries", fontsize=9.5)
    ax.set_title("The typical country sold 43K EVs, not 353K", fontsize=13, fontweight="bold",
                 color=INK, pad=22)
    ax.text(0, 1.03, "EV sales in 2025 across 59 countries", transform=ax.transAxes, fontsize=9.5,
            color=MUTED)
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


if __name__ == "__main__":
    os.makedirs(IMG, exist_ok=True)
    ch1_northstar()
    ch1_explore_explain()
    ch2_gallery()
    ch2_mean_median()
    ch2_trap_fixed()
    ch2_labels()
    print("figures written to", IMG)
