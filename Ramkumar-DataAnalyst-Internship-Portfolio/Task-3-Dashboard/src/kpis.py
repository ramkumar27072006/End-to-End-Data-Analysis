from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from typing import Any

import pandas as pd

DEFAULT_CHURN_INACTIVITY_DAYS = 60


@dataclass(frozen=True)
class ChurnResult:
    inactivity_days: int
    reference_date: pd.Timestamp
    cutoff_date: pd.Timestamp
    customers_lost: int
    total_customers: int

    @property
    def churn_rate_pct(self) -> float:
        if self.total_customers == 0:
            return 0.0
        return 100.0 * self.customers_lost / self.total_customers


def parse_purchase_date(df: pd.DataFrame, col: str = "Purchase_Date") -> pd.DataFrame:
    out = df.copy()
    out[col] = pd.to_datetime(out[col], errors="coerce")
    return out


def compute_monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    if df.empty:
        return pd.DataFrame({"month": [], "revenue": []})

    tmp = df.dropna(subset=["Purchase_Date"]).copy()
    tmp["month"] = tmp["Purchase_Date"].dt.to_period("M").astype(str)
    monthly = (
        tmp.groupby("month", as_index=False)["Purchase_Amount"]
        .sum()
        .rename(columns={"Purchase_Amount": "revenue"})
        .sort_values("month")
    )
    return monthly


def compute_monthly_growth_pct(monthly: pd.DataFrame) -> float:
    if monthly is None or monthly.empty or len(monthly) < 2:
        return 0.0

    prev = float(monthly.iloc[-2]["revenue"])
    curr = float(monthly.iloc[-1]["revenue"])
    if prev == 0:
        return 0.0
    return 100.0 * (curr - prev) / prev


def compute_churn(
    df: pd.DataFrame,
    inactivity_days: int = DEFAULT_CHURN_INACTIVITY_DAYS,
    reference_date: pd.Timestamp | date | None = None,
) -> ChurnResult:
    if df.empty:
        ref = pd.Timestamp.today().normalize()
        cutoff = ref - pd.Timedelta(days=inactivity_days)
        return ChurnResult(
            inactivity_days=inactivity_days,
            reference_date=ref,
            cutoff_date=cutoff,
            customers_lost=0,
            total_customers=0,
        )

    tmp = df.dropna(subset=["Customer_ID", "Purchase_Date"]).copy()

    if reference_date is None:
        ref_ts = pd.Timestamp(tmp["Purchase_Date"].max()).normalize()
    else:
        ref_ts = pd.Timestamp(reference_date).normalize()

    cutoff = ref_ts - pd.Timedelta(days=inactivity_days)
    last_purchase = tmp.groupby("Customer_ID")["Purchase_Date"].max()
    customers_lost = int((last_purchase < cutoff).sum())
    total_customers = int(last_purchase.size)

    return ChurnResult(
        inactivity_days=inactivity_days,
        reference_date=ref_ts,
        cutoff_date=cutoff,
        customers_lost=customers_lost,
        total_customers=total_customers,
    )


def compute_clv_proxy(df: pd.DataFrame) -> float:
    """Historical CLV proxy.

    With only transaction history available (no future retention model), the most defensible
    baseline CLV is the realized value per customer over the observed window.

    Returns the average revenue per customer.
    """

    if df.empty:
        return 0.0

    per_customer = df.groupby("Customer_ID", as_index=False)["Purchase_Amount"].sum()
    return float(per_customer["Purchase_Amount"].mean())


def compute_kpis(
    df: pd.DataFrame,
    churn_inactivity_days: int = DEFAULT_CHURN_INACTIVITY_DAYS,
    churn_reference_date: pd.Timestamp | date | None = None,
) -> dict[str, Any]:
    if df.empty:
        churn = compute_churn(df, inactivity_days=churn_inactivity_days, reference_date=churn_reference_date)
        return {
            "total_revenue": 0.0,
            "total_customers": 0,
            "total_orders": 0,
            "aov": 0.0,
            "churn": churn,
            "monthly_growth_pct": 0.0,
            "clv_proxy": 0.0,
        }

    total_revenue = float(df["Purchase_Amount"].sum())
    total_customers = int(df["Customer_ID"].nunique())
    total_orders = int(len(df))
    aov = 0.0 if total_orders == 0 else total_revenue / total_orders

    churn = compute_churn(df, inactivity_days=churn_inactivity_days, reference_date=churn_reference_date)

    monthly = compute_monthly_revenue(df)
    monthly_growth_pct = compute_monthly_growth_pct(monthly)

    clv_proxy = compute_clv_proxy(df)

    return {
        "total_revenue": total_revenue,
        "total_customers": total_customers,
        "total_orders": total_orders,
        "aov": float(aov),
        "churn": churn,
        "monthly_growth_pct": float(monthly_growth_pct),
        "clv_proxy": float(clv_proxy),
    }


def format_kpis_markdown(kpis: dict[str, Any]) -> str:
    churn: ChurnResult = kpis["churn"]

    lines: list[str] = []
    lines.append("# Task 3 — KPI Summary")
    lines.append("")
    lines.append("## Core KPIs")
    lines.append("")
    lines.append(f"- **Total Revenue:** ₹{kpis['total_revenue']:,.2f}")
    lines.append(f"- **Total Customers:** {kpis['total_customers']:,}")
    lines.append(f"- **Total Orders:** {kpis['total_orders']:,}")
    lines.append(f"- **Average Order Value (AOV):** ₹{kpis['aov']:,.2f}")
    lines.append(
        f"- **Churn Rate (inactivity {churn.inactivity_days} days):** {churn.churn_rate_pct:.2f}% "
        f"({churn.customers_lost:,} lost / {churn.total_customers:,} total)"
    )
    lines.append("")
    lines.append("## Supporting KPIs")
    lines.append("")
    lines.append(f"- **Monthly Revenue Growth (last vs previous month):** {kpis['monthly_growth_pct']:.2f}%")
    lines.append(f"- **CLV (historical proxy, avg revenue per customer):** ₹{kpis['clv_proxy']:,.2f}")
    lines.append("")
    lines.append("## Notes")
    lines.append("")
    lines.append(
        "- Churn is computed as an inactivity-based proxy because the dataset does not contain an explicit churn label."
    )
    lines.append(
        "- Conversion Rate is defined in the report but requires a separate visitors/traffic table to compute."  # noqa: E501
    )

    return "\n".join(lines) + "\n"
