"""Generate a realistic raw dataset with intentional data-quality issues.

This file supports TASK 1 (Data Immersion & Wrangling). It creates a
customer purchase dataset containing common problems seen in real data:
- Missing values
- Duplicates
- Inconsistent categorical formats
- Inconsistent date formats + invalid dates
- Outliers + invalid numeric values

Output: data/raw/customer_purchases_raw.csv
"""

from __future__ import annotations

import argparse
from dataclasses import dataclass
from pathlib import Path

import numpy as np
import pandas as pd


@dataclass(frozen=True)
class Config:
    rows: int = 1000
    seed: int = 42
    out_path: Path = Path("data/raw/customer_purchases_raw.csv")


FIRST_NAMES = [
    "Aarav",
    "Aditi",
    "Aisha",
    "Akash",
    "Ananya",
    "Arjun",
    "Diya",
    "Ishaan",
    "Kabir",
    "Kavya",
    "Meera",
    "Neha",
    "Priya",
    "Rahul",
    "Riya",
    "Rohan",
    "Saanvi",
    "Sahil",
    "Sneha",
    "Varun",
]

LAST_NAMES = [
    "Sharma",
    "Iyer",
    "Patel",
    "Gupta",
    "Khan",
    "Singh",
    "Reddy",
    "Nair",
    "Banerjee",
    "Chatterjee",
    "Mehta",
    "Kapoor",
    "Joshi",
    "Malhotra",
    "Desai",
]

CITIES = [
    "Bengaluru",
    "Chennai",
    "Delhi",
    "Hyderabad",
    "Kolkata",
    "Mumbai",
    "Pune",
    "Jaipur",
    "Ahmedabad",
]

PRODUCT_CATEGORIES = ["Electronics", "Grocery", "Fashion", "Home", "Beauty", "Books"]
PAYMENT_METHODS = ["Card", "UPI", "Cash", "Wallet", "NetBanking"]


def _random_names(rng: np.random.Generator, n: int) -> list[str]:
    first = rng.choice(FIRST_NAMES, size=n, replace=True)
    last = rng.choice(LAST_NAMES, size=n, replace=True)
    names = [f"{f} {l}" for f, l in zip(first, last)]

    # Introduce whitespace issues in ~2% of names
    idx = rng.choice(np.arange(n), size=max(1, n // 50), replace=False)
    for i in idx:
        names[i] = f"  {names[i]}  "

    return names


def _messy_gender(rng: np.random.Generator, clean_gender: np.ndarray) -> np.ndarray:
    messy = clean_gender.astype(object).copy()

    male_variants = ["Male", "male", "M", " m ", "MALE"]
    female_variants = ["Female", "female", "F", " f ", "FEMALE"]

    for i, g in enumerate(messy):
        if g == "Male":
            messy[i] = rng.choice(male_variants)
        else:
            messy[i] = rng.choice(female_variants)

    # Missing gender in ~3%
    miss_idx = rng.choice(np.arange(len(messy)), size=max(1, len(messy) // 33), replace=False)
    messy[miss_idx] = None

    return messy


def _messy_dates(rng: np.random.Generator, n: int) -> np.ndarray:
    start = pd.Timestamp("2024-01-01")
    end = pd.Timestamp("2025-12-31")
    days = (end - start).days

    offsets = rng.integers(0, days + 1, size=n)
    dates = (start + pd.to_timedelta(offsets, unit="D")).to_pydatetime()

    formats = [
        "%Y-%m-%d",  # 2025-03-14
        "%m/%d/%Y",  # 03/14/2025
        "%d-%b-%Y",  # 14-Mar-2025
        "%Y/%m/%d",  # 2025/03/14
    ]

    out = np.empty(n, dtype=object)
    for i, d in enumerate(dates):
        out[i] = d.strftime(rng.choice(formats))

    # Invalid + missing dates
    invalid_idx = rng.choice(np.arange(n), size=max(1, n // 100), replace=False)
    for i in invalid_idx:
        out[i] = "2025-13-40"  # invalid

    missing_idx = rng.choice(np.arange(n), size=max(1, n // 80), replace=False)
    out[missing_idx] = None

    return out


def build_raw_dataset(cfg: Config) -> pd.DataFrame:
    rng = np.random.default_rng(cfg.seed)

    customer_ids = rng.integers(100000, 200000, size=cfg.rows)
    names = _random_names(rng, cfg.rows)

    age = rng.normal(loc=35, scale=12, size=cfg.rows)
    age = np.round(age).astype(float)

    # Introduce invalid ages + missing values
    invalid_age_idx = rng.choice(np.arange(cfg.rows), size=max(1, cfg.rows // 120), replace=False)
    age[invalid_age_idx[: len(invalid_age_idx) // 2]] = -5
    age[invalid_age_idx[len(invalid_age_idx) // 2 :]] = 150

    missing_age_idx = rng.choice(np.arange(cfg.rows), size=max(1, cfg.rows // 40), replace=False)
    age[missing_age_idx] = np.nan

    gender_clean = rng.choice(["Male", "Female"], size=cfg.rows, p=[0.52, 0.48])
    gender = _messy_gender(rng, gender_clean)

    purchase_amount = rng.lognormal(mean=4.3, sigma=0.55, size=cfg.rows)  # mostly 30..300-ish
    purchase_amount = np.round(purchase_amount, 2)

    # Negative/zero amounts + missing values
    neg_idx = rng.choice(np.arange(cfg.rows), size=max(1, cfg.rows // 200), replace=False)
    purchase_amount[neg_idx] = -np.abs(purchase_amount[neg_idx])

    zero_idx = rng.choice(np.arange(cfg.rows), size=max(1, cfg.rows // 250), replace=False)
    purchase_amount[zero_idx] = 0

    missing_amt_idx = rng.choice(np.arange(cfg.rows), size=max(1, cfg.rows // 70), replace=False)
    purchase_amount[missing_amt_idx] = np.nan

    # Extreme outliers
    outlier_idx = rng.choice(np.arange(cfg.rows), size=max(1, cfg.rows // 120), replace=False)
    purchase_amount[outlier_idx] = purchase_amount[outlier_idx] * rng.integers(30, 80, size=len(outlier_idx))

    purchase_date = _messy_dates(rng, cfg.rows)

    city = rng.choice(CITIES, size=cfg.rows, replace=True).astype(object)
    # Inconsistent case/whitespace in ~5%
    city_idx = rng.choice(np.arange(cfg.rows), size=max(1, cfg.rows // 20), replace=False)
    for i in city_idx:
        city[i] = rng.choice([str(city[i]).lower(), f" {city[i]} ", str(city[i]).upper()])

    product_category = rng.choice(PRODUCT_CATEGORIES, size=cfg.rows, replace=True)
    payment_method = rng.choice(PAYMENT_METHODS, size=cfg.rows, replace=True)

    df = pd.DataFrame(
        {
            "Customer_ID": customer_ids,
            "Name": names,
            "Age": age,
            "Gender": gender,
            "Purchase_Amount": purchase_amount,
            "Purchase_Date": purchase_date,
            "City": city,
            "Product_Category": product_category,
            "Payment_Method": payment_method,
        }
    )

    # Add duplicates: duplicate ~2% of rows
    dup_count = max(1, cfg.rows // 50)
    dup_rows = df.sample(n=dup_count, random_state=cfg.seed)
    df = pd.concat([df, dup_rows], ignore_index=True)

    # Shuffle for realism
    df = df.sample(frac=1.0, random_state=cfg.seed).reset_index(drop=True)
    return df


def main() -> int:
    parser = argparse.ArgumentParser(description="Generate raw customer purchase dataset (with issues).")
    parser.add_argument("--rows", type=int, default=Config.rows)
    parser.add_argument("--seed", type=int, default=Config.seed)
    parser.add_argument("--out", type=str, default=str(Config.out_path))
    args = parser.parse_args()

    cfg = Config(rows=args.rows, seed=args.seed, out_path=Path(args.out))
    df = build_raw_dataset(cfg)

    cfg.out_path.parent.mkdir(parents=True, exist_ok=True)
    df.to_csv(cfg.out_path, index=False)

    print(f"Wrote raw dataset: {cfg.out_path} ({len(df):,} rows, {df.shape[1]} columns)")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
