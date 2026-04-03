"""TASK 2 — Static dashboard mockup.

Creates a single image that resembles a simple BI dashboard layout:
- KPI tiles (Total Revenue, Total Customers, AOV, Monthly Growth %)
- Monthly revenue trend
- Revenue by product category
- Customer segmentation by gender

Output: outputs/dashboard_mockup.png

Note: This is a static mockup image intended to be pasted into PowerPoint/Excel/Canva.
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd


PROJECT_ROOT = Path(__file__).resolve().parents[1]


@dataclass(frozen=True)
class Paths:
    data_path: Path = PROJECT_ROOT / "data" / "cleaned_data.csv"
    out_path: Path = PROJECT_ROOT / "outputs" / "dashboard_mockup.png"


def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"], errors="coerce")
    return df


def compute_kpis(df: pd.DataFrame) -> dict[str, float]:
    total_revenue = float(df["Purchase_Amount"].sum())
    total_customers = float(df["Customer_ID"].nunique())
    aov = float(df["Purchase_Amount"].mean())

    monthly = (
        df.dropna(subset=["Purchase_Date"]).assign(month=df["Purchase_Date"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)["Purchase_Amount"]
        .sum()
        .sort_values("month")
    )

    monthly_growth_pct = 0.0
    if len(monthly) >= 2:
        prev = float(monthly.iloc[-2]["Purchase_Amount"])
        curr = float(monthly.iloc[-1]["Purchase_Amount"])
        monthly_growth_pct = 0.0 if prev == 0 else 100.0 * (curr - prev) / prev

    return {
        "Total Revenue": total_revenue,
        "Total Customers": total_customers,
        "Avg Order Value": aov,
        "Monthly Growth %": monthly_growth_pct,
    }


def main() -> int:
    paths = Paths()
    df = load_data(paths.data_path)
    kpis = compute_kpis(df)

    # Precompute visuals
    monthly = (
        df.dropna(subset=["Purchase_Date"]).assign(month=df["Purchase_Date"].dt.to_period("M").astype(str))
        .groupby("month", as_index=False)["Purchase_Amount"]
        .sum()
        .sort_values("month")
    )
    by_category = df.groupby("Product_Category", as_index=False)["Purchase_Amount"].sum().sort_values(
        "Purchase_Amount", ascending=False
    )
    by_gender = df["Gender"].value_counts()

    # Dashboard canvas
    fig = plt.figure(figsize=(14, 8))
    gs = fig.add_gridspec(3, 6, height_ratios=[1.0, 2.2, 2.2], hspace=0.65, wspace=0.6)

    def kpi_tile(ax, title: str, value: str) -> None:
        ax.axis("off")
        ax.text(0.02, 0.85, title, fontsize=11, weight="bold")
        ax.text(0.02, 0.25, value, fontsize=20)
        ax.add_patch(plt.Rectangle((0, 0), 1, 1, fill=False, linewidth=1))

    # KPI tiles (top row)
    kpi_tile(fig.add_subplot(gs[0, 0:2]), "Total Revenue", f"₹{kpis['Total Revenue']:,.0f}")
    kpi_tile(fig.add_subplot(gs[0, 2:4]), "Total Customers", f"{kpis['Total Customers']:,.0f}")
    kpi_tile(fig.add_subplot(gs[0, 4:5]), "AOV", f"₹{kpis['Avg Order Value']:,.0f}")
    kpi_tile(fig.add_subplot(gs[0, 5:6]), "MoM Growth", f"{kpis['Monthly Growth %']:.1f}%")

    # Monthly revenue trend (middle-left)
    ax_trend = fig.add_subplot(gs[1, 0:4])
    ax_trend.plot(monthly["month"], monthly["Purchase_Amount"], marker="o")
    ax_trend.set_title("Sales Trend (Monthly Revenue)")
    ax_trend.set_xlabel("Month")
    ax_trend.set_ylabel("Revenue")
    for label in ax_trend.get_xticklabels():
        label.set_rotation(45)
        label.set_ha("right")

    # Revenue by product (middle-right)
    ax_cat = fig.add_subplot(gs[1, 4:6])
    top_cat = by_category.head(6)
    ax_cat.bar(top_cat["Product_Category"], top_cat["Purchase_Amount"])
    ax_cat.set_title("Revenue by Category (Top 6)")
    ax_cat.set_xlabel("Category")
    ax_cat.set_ylabel("Revenue")
    for label in ax_cat.get_xticklabels():
        label.set_rotation(30)
        label.set_ha("right")

    # Customer segmentation (bottom-left)
    ax_gender = fig.add_subplot(gs[2, 0:3])
    ax_gender.pie(by_gender.values, labels=by_gender.index, autopct="%1.0f%%")
    ax_gender.set_title("Customer Segmentation (Gender)")

    # Correlation heatmap substitute (bottom-right) — simple numeric correlation table
    ax_corr = fig.add_subplot(gs[2, 3:6])
    corr = df.corr(numeric_only=True)
    ax_corr.axis("off")
    ax_corr.set_title("Correlation (Numeric)")
    table = ax_corr.table(
        cellText=[[f"{v:.2f}" for v in row] for row in corr.values],
        rowLabels=list(corr.index),
        colLabels=list(corr.columns),
        cellLoc="center",
        loc="center",
    )
    table.auto_set_font_size(False)
    table.set_fontsize(9)
    table.scale(1, 1.2)

    paths.out_path.parent.mkdir(parents=True, exist_ok=True)
    plt.savefig(paths.out_path, dpi=200, bbox_inches="tight")
    plt.close()

    print("Wrote:", paths.out_path)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
