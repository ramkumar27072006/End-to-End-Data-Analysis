from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd

from kpis import DEFAULT_CHURN_INACTIVITY_DAYS, compute_kpis, parse_purchase_date


PROJECT_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Paths:
    cleaned_path: Path = PROJECT_ROOT / "data" / "cleaned_data.csv"
    clustered_path: Path = PROJECT_ROOT / "data" / "clustered_data.csv"
    out_path: Path = PROJECT_ROOT / "outputs" / "dashboard_mockup.png"


def load_data(paths: Paths) -> pd.DataFrame:
    path = paths.clustered_path if paths.clustered_path.exists() else paths.cleaned_path
    df = pd.read_csv(path)
    df = parse_purchase_date(df)
    return df


def main() -> int:
    paths = Paths()
    df = load_data(paths)

    if df.dropna(subset=["Purchase_Date"]).empty:
        raise ValueError("Purchase_Date is missing/invalid; cannot build dashboard mockup.")

    kpis = compute_kpis(df, churn_inactivity_days=DEFAULT_CHURN_INACTIVITY_DAYS)

    # Monthly revenue
    tmp = df.dropna(subset=["Purchase_Date"]).copy()
    tmp["month"] = tmp["Purchase_Date"].dt.to_period("M").astype(str)
    monthly = tmp.groupby("month", as_index=False)["Purchase_Amount"].sum().sort_values("month")

    # Revenue by category
    by_category = (
        df.groupby("Product_Category", as_index=False)["Purchase_Amount"].sum().sort_values("Purchase_Amount", ascending=False)
    )

    # Segment share
    segment_counts = None
    if "Segment" in df.columns:
        segment_counts = df["Segment"].value_counts(dropna=True)

    fig = plt.figure(figsize=(14, 8))
    gs = fig.add_gridspec(3, 6, height_ratios=[1.0, 2.2, 2.2], hspace=0.75, wspace=0.6)

    def kpi_tile(ax, title: str, value: str) -> None:
        ax.axis("off")
        ax.text(0.02, 0.82, title, fontsize=11, weight="bold")
        ax.text(0.02, 0.25, value, fontsize=19)
        ax.add_patch(plt.Rectangle((0, 0), 1, 1, fill=False, linewidth=1))

    churn = kpis["churn"]

    kpi_tile(fig.add_subplot(gs[0, 0:2]), "Total Revenue", f"₹{kpis['total_revenue']:,.0f}")
    kpi_tile(fig.add_subplot(gs[0, 2:4]), "Total Customers", f"{kpis['total_customers']:,.0f}")
    kpi_tile(fig.add_subplot(gs[0, 4:5]), "AOV", f"₹{kpis['aov']:,.0f}")
    kpi_tile(fig.add_subplot(gs[0, 5:6]), "Churn Rate", f"{churn.churn_rate_pct:.1f}%")

    ax_trend = fig.add_subplot(gs[1, 0:4])
    ax_trend.plot(monthly["month"], monthly["Purchase_Amount"], marker="o")
    ax_trend.set_title("Sales Trend (Monthly Revenue)")
    ax_trend.set_xlabel("Month")
    ax_trend.set_ylabel("Revenue")
    for label in ax_trend.get_xticklabels():
        label.set_rotation(45)
        label.set_ha("right")

    ax_cat = fig.add_subplot(gs[1, 4:6])
    top_cat = by_category.head(6)
    ax_cat.bar(top_cat["Product_Category"], top_cat["Purchase_Amount"])
    ax_cat.set_title("Revenue by Category (Top 6)")
    ax_cat.set_xlabel("Category")
    ax_cat.set_ylabel("Revenue")
    for label in ax_cat.get_xticklabels():
        label.set_rotation(30)
        label.set_ha("right")

    ax_seg = fig.add_subplot(gs[2, 0:3])
    if segment_counts is not None and not segment_counts.empty:
        ax_seg.pie(segment_counts.values, labels=segment_counts.index, autopct="%1.0f%%")
        ax_seg.set_title("Customer Segmentation (Share)")
    else:
        ax_seg.axis("off")
        ax_seg.text(0.02, 0.5, "Segmentation not available", fontsize=12)

    ax_note = fig.add_subplot(gs[2, 3:6])
    ax_note.axis("off")
    ax_note.set_title("Churn Definition")
    ax_note.text(
        0.02,
        0.75,
        f"Inactivity-based churn ({churn.inactivity_days} days)\n"
        f"Reference date: {churn.reference_date.date()}\n"
        f"Cutoff date: {churn.cutoff_date.date()}\n"
        f"Lost customers: {churn.customers_lost:,} / {churn.total_customers:,}",
        fontsize=11,
    )

    paths.out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(paths.out_path, dpi=200, bbox_inches="tight")
    plt.close()

    print("Wrote:", paths.out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
