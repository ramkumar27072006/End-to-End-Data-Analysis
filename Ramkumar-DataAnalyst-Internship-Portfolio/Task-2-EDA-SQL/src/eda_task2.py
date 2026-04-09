"""TASK 2 — Exploratory Data Analysis (EDA) & Business Intelligence.

This script:
- Loads the cleaned dataset
- Produces descriptive statistics
- Saves required univariate + multivariate visualizations to outputs/figures

Input : data/cleaned_data.csv
Output: outputs/figures/*.png
"""

from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import matplotlib.pyplot as plt
import pandas as pd
import seaborn as sns


@dataclass(frozen=True)
class Paths:
    data_path: Path = Path("data/cleaned_data.csv")
    figures_dir: Path = Path("outputs/figures")


def load_data(path: Path) -> pd.DataFrame:
    df = pd.read_csv(path)
    # Ensure date type for time analysis
    if "Purchase_Date" in df.columns:
        df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"], errors="coerce")
    return df


def save_fig(path: Path) -> None:
    path.parent.mkdir(parents=True, exist_ok=True)
    plt.tight_layout()
    plt.savefig(path, dpi=200, bbox_inches="tight")
    plt.close()


def run(df: pd.DataFrame, figures_dir: Path) -> dict[str, object]:
    figures_dir.mkdir(parents=True, exist_ok=True)

    # --- Univariate ---
    plt.figure(figsize=(7, 4))
    plt.hist(df["Purchase_Amount"], bins=20)
    plt.title("Purchase Amount Distribution")
    plt.xlabel("Amount")
    plt.ylabel("Frequency")
    save_fig(figures_dir / "01_purchase_amount_hist.png")

    plt.figure(figsize=(6, 4))
    df["Gender"].value_counts().plot(kind="bar")
    plt.title("Gender Distribution")
    plt.xlabel("Gender")
    plt.ylabel("Count")
    save_fig(figures_dir / "02_gender_bar.png")

    plt.figure(figsize=(6, 4))
    df["Product_Category"].value_counts().plot(kind="bar")
    plt.title("Product Category Distribution")
    plt.xlabel("Category")
    plt.ylabel("Count")
    save_fig(figures_dir / "03_category_bar.png")

    # --- Business intelligence (trend) ---
    if "Purchase_Date" in df.columns and df["Purchase_Date"].notna().any():
        trend = (
            df.dropna(subset=["Purchase_Date"])
            .assign(Month=df["Purchase_Date"].dt.to_period("M").astype(str))
            .groupby("Month", as_index=False)["Purchase_Amount"]
            .sum()
            .sort_values("Month")
        )

        plt.figure(figsize=(8, 4))
        plt.plot(trend["Month"], trend["Purchase_Amount"], marker="o")
        plt.title("Monthly Revenue Trend")
        plt.xlabel("Month")
        plt.ylabel("Revenue")
        plt.xticks(rotation=45, ha="right")
        save_fig(figures_dir / "04_monthly_revenue_trend.png")

    # --- Multivariate ---
    plt.figure(figsize=(6, 4))
    plt.scatter(df["Age"], df["Purchase_Amount"], alpha=0.4)
    plt.xlabel("Age")
    plt.ylabel("Purchase Amount")
    plt.title("Age vs Purchase Amount")
    save_fig(figures_dir / "05_age_vs_purchase_scatter.png")

    # Correlation heatmap
    corr = df.corr(numeric_only=True)
    plt.figure(figsize=(6, 4))
    sns.heatmap(corr, annot=True, fmt=".2f", cmap="Blues")
    plt.title("Correlation Matrix")
    save_fig(figures_dir / "06_correlation_heatmap.png")

    # Helpful summary for reports
    insights = {
        "rows": len(df),
        "columns": list(df.columns),
        "purchase_amount_p50": float(df["Purchase_Amount"].median()),
        "purchase_amount_p90": float(df["Purchase_Amount"].quantile(0.90)),
        "gender_distribution": df["Gender"].value_counts().to_dict(),
        "top_categories": df["Product_Category"].value_counts().head(5).to_dict(),
    }
    return insights


def main() -> int:
    paths = Paths()
    df = load_data(paths.data_path)
    insights = run(df, paths.figures_dir)

    print("EDA complete. Saved figures to:", paths.figures_dir)
    print("\nQuick facts:")
    print("- Rows:", insights["rows"])
    print("- Purchase_Amount median:", round(insights["purchase_amount_p50"], 2))
    print("- Purchase_Amount p90:", round(insights["purchase_amount_p90"], 2))
    print("- Gender distribution:", insights["gender_distribution"])
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
