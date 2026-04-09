"""Clean + transform the raw customer purchase dataset for TASK 1.

Input : data/raw/customer_purchases_raw.csv
Output: data/processed/customer_purchases_clean.csv

Core operations (aligned with Task 1 rubric):
- Profile basic schema + summary stats
- Missing value handling
- Duplicate removal
- Standardize date + categorical formats
- Outlier handling (top 1% trimming)
- Feature engineering (Age_Group, Purchase_Month)
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class Paths:
    raw_path: Path = Path("data/raw/customer_purchases_raw.csv")
    clean_path: Path = Path("data/processed/customer_purchases_clean.csv")


AGE_BINS = [0, 18, 35, 60, 100]
AGE_LABELS = ["Teen", "Young", "Adult", "Senior"]


def _standardize_gender(series: pd.Series) -> pd.Series:
    s = series.astype("string").str.strip().str.lower()
    mapped = s.map(
        {
            "m": "Male",
            "male": "Male",
            "f": "Female",
            "female": "Female",
        }
    )
    return mapped.fillna("Unknown")


def _clean_city(series: pd.Series) -> pd.Series:
    s = series.astype("string").str.strip()
    # Title-case common city naming; keep missing as <NA>
    return s.str.title()


def load_raw(path: Path) -> pd.DataFrame:
    return pd.read_csv(path)


def clean(df: pd.DataFrame) -> tuple[pd.DataFrame, dict[str, int]]:
    df = df.copy()
    stats: dict[str, int] = {}

    start_rows = len(df)

    # Trim whitespace in object columns
    for col in ["Name", "City", "Product_Category", "Payment_Method", "Gender"]:
        if col in df.columns:
            df[col] = df[col].astype("string").str.strip()

    # Types + coercions
    df["Age"] = pd.to_numeric(df.get("Age"), errors="coerce")
    df["Purchase_Amount"] = pd.to_numeric(df.get("Purchase_Amount"), errors="coerce")

    # Standardize Gender + City
    df["Gender"] = _standardize_gender(df.get("Gender"))
    df["City"] = _clean_city(df.get("City"))

    # Parse dates (mixed formats; invalid -> NaT)
    df["Purchase_Date"] = pd.to_datetime(df.get("Purchase_Date"), errors="coerce", format="mixed")

    # Drop exact duplicates
    before = len(df)
    df = df.drop_duplicates()
    stats["duplicates_removed"] = before - len(df)

    # Age: set invalid ranges to missing, then impute with mean (per sample spec)
    df.loc[(df["Age"] < 0) | (df["Age"] > 100), "Age"] = np.nan
    missing_age_before = int(df["Age"].isna().sum())
    age_mean = df["Age"].mean(skipna=True)
    df["Age"] = df["Age"].fillna(age_mean).round(0).astype("Int64")
    stats["age_imputed"] = missing_age_before

    # Gender: ensure no missing after standardization
    df["Gender"] = df["Gender"].fillna("Unknown")

    # Purchase amount: remove missing/invalid and trim top 1% outliers
    before = len(df)
    valid_amt_mask = df["Purchase_Amount"].notna() & (df["Purchase_Amount"] > 0)
    df = df.loc[valid_amt_mask].copy()
    stats["invalid_purchase_amount_removed"] = before - len(df)

    cap = df["Purchase_Amount"].quantile(0.99)
    before = len(df)
    df = df.loc[df["Purchase_Amount"] < cap].copy()
    stats["outliers_removed"] = before - len(df)

    # Dates: drop rows with invalid/missing Purchase_Date (needed for time features)
    before = len(df)
    df = df.dropna(subset=["Purchase_Date"]).copy()
    stats["invalid_purchase_date_removed"] = before - len(df)

    # Feature engineering
    df["Age_Group"] = pd.cut(df["Age"].astype(float), bins=AGE_BINS, labels=AGE_LABELS, include_lowest=True)
    df["Purchase_Month"] = df["Purchase_Date"].dt.month.astype("Int64")

    # Final ordering (keeps original columns first + engineered features)
    ordered_cols = [
        "Customer_ID",
        "Name",
        "Age",
        "Age_Group",
        "Gender",
        "City",
        "Product_Category",
        "Payment_Method",
        "Purchase_Amount",
        "Purchase_Date",
        "Purchase_Month",
    ]
    df = df[[c for c in ordered_cols if c in df.columns]]

    df = df.reset_index(drop=True)
    stats["rows_start"] = start_rows
    stats["rows_final"] = len(df)
    return df, stats


def main() -> int:
    parser = argparse.ArgumentParser(description="Clean the raw dataset and export a ready-to-analyze CSV.")
    parser.add_argument("--raw", type=str, default=str(Paths.raw_path))
    parser.add_argument("--out", type=str, default=str(Paths.clean_path))
    args = parser.parse_args()

    raw_path = Path(args.raw)
    out_path = Path(args.out)

    df_raw = load_raw(raw_path)
    df_clean, stats = clean(df_raw)

    out_path.parent.mkdir(parents=True, exist_ok=True)
    df_clean.to_csv(out_path, index=False)

    print(f"Input : {raw_path} ({len(df_raw):,} rows)")
    print(f"Output: {out_path} ({len(df_clean):,} rows)")
    print("\nQuality actions:")
    for k in [
        "duplicates_removed",
        "invalid_purchase_amount_removed",
        "outliers_removed",
        "invalid_purchase_date_removed",
        "rows_start",
        "rows_final",
    ]:
        if k in stats:
            print(f"- {k}: {stats[k]:,}")

    return 0


if __name__ == "__main__":
    raise SystemExit(main())
