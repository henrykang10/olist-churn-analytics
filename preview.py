"""Build the public dashboard from the first notebook's local exports."""
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

ROOT = Path(__file__).resolve().parent
DATA = ROOT / "output"
INK, TEAL, GOLD = "#132f45", "#087f79", "#efad44"


def build():
    customers = pd.read_csv(DATA / "customers_churn.csv", usecols=["recency_days"])
    monthly = pd.read_csv(DATA / "monthly_trends.csv")
    periods = monthly.query("order_yearmonth >= '2017-01'").reset_index(drop=True)
    days = customers.recency_days
    if days.isna().any() or days.min() < 0:
        raise ValueError("Invalid purchase recency")
    bands = pd.cut(days, [-1, 30, 90, 180, 365, float("inf")])
    shares = bands.value_counts(sort=False) / len(days)
    fig = plt.figure(figsize=(13, 7), facecolor="white")
    fig.add_artist(plt.Rectangle((0, .81), 1, .19, color=INK, transform=fig.transFigure))
    fig.text(.046, .93, "OLIST    /    BRAZIL", color=GOLD, weight="bold", size=12)
    fig.text(.045, .85, "Customer activity", color="white", weight="bold", size=26)
    fig.text(.95, .86, "Snapshot   •   29 August 2018", color="white", ha="right", size=13)
    metrics = [
        ("Customers", f"{len(days):,}"),
        ("Delivered orders", f"{monthly.order_count.sum():,}"),
        ("Payments", f"R$ {monthly.total_revenue.sum()/1e6:.2f}M"),
        ("Inactive over 180 days", f"{(days > 180).mean():.1%}"),
    ]
    for i, (label, value) in enumerate(metrics):
        x = .045 + .239 * i
        fig.text(x, .735, label, color=INK, size=13)
        fig.text(x, .661, value, weight="bold", size=23, color=TEAL)
    left = fig.add_axes([.08, .19, .42, .32])
    right = fig.add_axes([.655, .19, .29, .32])
    for ax in [left, right]:
        ax.spines[:].set_visible(False)
        ax.tick_params(length=0, pad=9, colors=INK, labelsize=11)
    left.set_title("Monthly delivered orders", loc="left", pad=20, color=INK, weight="bold", size=15)
    y = periods.order_count
    left.plot(y, color=TEAL, lw=3, marker="o", ms=5)
    left.fill_between(periods.index, y, color=TEAL, alpha=.09)
    ticks = [0, 5, 10, 15, 19]
    left.set_xticks(ticks, pd.to_datetime(periods.order_yearmonth.iloc[ticks]).dt.strftime("%b %y"))
    left.set_yticks(range(0, 8001, 2000), ["0", "2k", "4k", "6k", "8k"])
    left.grid(axis="y", alpha=.25)
    right.set_title("Days since last order", loc="left", pad=20, color=INK, weight="bold", size=15)
    bars = right.barh(range(5), shares, color=[TEAL]*3 + [GOLD]*2, height=.57)
    right.set_yticks(range(5), ["0–30", "31–90", "91–180", "181–365", "366+"])
    right.invert_yaxis()
    right.set_xlim(0, shares.max()*1.25)
    right.set_xticks([])
    right.bar_label(bars, labels=[f"{v:.1%}" for v in shares], padding=7, color=INK, size=12)
    fig.text(.045, .073, "Gold bars show inactivity at the snapshot. Customers could still return after the observation period.", color=INK, size=12)
    fig.text(.045, .028, "Olist public dataset   /   Totals start in September 2016. Monthly detail starts in January 2017. August 2018 is partial.", color="#516878", size=10)
    (ROOT / "docs").mkdir(exist_ok=True)
    fig.savefig(ROOT / "docs/activity.png", dpi=130)
    plt.close(fig)


if __name__ == "__main__":
    build()
