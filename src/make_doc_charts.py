"""Draw the charts used in the project documents (Case-Study.md).

Run from the project folder:  python -m src.make_doc_charts

Reads the saved forecasts in data/processed/ (written by notebook 04) and
writes PNG charts to docs/images/. Numbers come only from those files:
  - forecast_error_test.png: test-window WAPE of the two simple rules and the model
    (results_b.csv, results_c.csv; same figures as decision log entry 10).
  - stocking_tradeoff.png: waste against stockout days as the assumed cost of a stockout
    rises (validation ratios applied to the test forecasts, as in notebook 06).
"""
from pathlib import Path

import matplotlib
import numpy as np
import pandas as pd

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402

ROOT = Path(__file__).resolve().parents[1]
PROC = ROOT / "data" / "processed"
OUT = ROOT / "docs" / "images"
GREEN, GREY = "#2E6A4C", "#9aa39e"


def wape(d: pd.DataFrame) -> float:
    return 100 * (d["actual"] - d["forecast"]).abs().sum() / d["actual"].sum()


def main() -> None:
    OUT.mkdir(parents=True, exist_ok=True)
    b = pd.read_csv(PROC / "results_b.csv")
    c = pd.read_csv(PROC / "results_c.csv")
    c = c[c["model"] == "c_hgb_ratio"]
    test_b = b[b["split"] == "test"]

    # 1. forecast error on the 56 test days
    vals = [wape(test_b[test_b["model"] == "seasonal_naive"]),
            wape(test_b[test_b["model"] == "median8"]),
            wape(c[c["split"] == "test"])]
    names = ["Repeat the same\nweekday last week", "Median of the last\n8 same weekdays", "Gradient boosting\nmodel"]
    fig, ax = plt.subplots(figsize=(8, 3.8), dpi=150)
    bars = ax.bar(names, vals, color=[GREY, GREY, GREEN], width=.55)
    for bar, v in zip(bars, vals):
        ax.text(bar.get_x() + bar.get_width() / 2, v + .12, f"{v:.2f}%", ha="center", fontweight="bold")
    ax.set_ylabel("Average miss (WAPE, %)")
    ax.set_ylim(0, max(vals) * 1.2)
    ax.set_title("Bread and bakery forecast error, 56 test days (2017-06-21 to 2017-08-15)", fontsize=10)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "forecast_error_test.png")
    plt.close(fig)

    # 2. stocking trade-off as the cost of a stockout rises
    val = c[c["split"] == "validation"]
    test = c[c["split"] == "test"]
    ratio = val["actual"] / val["forecast"]
    rows = []
    for cost in [0.5, 1, 2, 4, 8]:
        stock = test["forecast"] * ratio.quantile(cost / (cost + 1))
        waste = 100 * np.maximum(stock - test["actual"], 0).sum() / stock.sum()
        days_out = 100 * (test["actual"] > stock).mean()
        rows.append((cost, waste, days_out))
    fig, ax = plt.subplots(figsize=(8, 3.8), dpi=150)
    ax.plot([r[1] for r in rows], [r[2] for r in rows], marker="o", color=GREEN)
    for cost, w, s in rows:
        ax.annotate(f"{cost:g}x", (w, s), textcoords="offset points", xytext=(6, 6), fontsize=9)
    ax.set_xlabel("Waste, % of units stocked")
    ax.set_ylabel("Days with a stockout, %")
    ax.set_title("Stocking rule on the test days: each point is one assumed cost of a stockout", fontsize=10)
    for side in ("top", "right"):
        ax.spines[side].set_visible(False)
    fig.tight_layout()
    fig.savefig(OUT / "stocking_tradeoff.png")
    plt.close(fig)
    for cost, w, s in rows:
        print(f"{cost:g}x: waste {w:.2f}%, stockout days {s:.1f}%")
    print("WAPE:", [round(v, 2) for v in vals])
    print(f"Charts written to {OUT}")


if __name__ == "__main__":
    main()
