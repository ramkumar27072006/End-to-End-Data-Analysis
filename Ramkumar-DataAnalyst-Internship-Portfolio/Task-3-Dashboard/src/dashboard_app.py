from __future__ import annotations

from datetime import date
from pathlib import Path

import altair as alt
import pandas as pd
import streamlit as st

from kpis import DEFAULT_CHURN_INACTIVITY_DAYS, compute_kpis, parse_purchase_date
from segmentation import add_customer_segments


PROJECT_ROOT = Path(__file__).resolve().parents[1]
CLEANED_PATH = PROJECT_ROOT / "data" / "cleaned_data.csv"
CLUSTERED_PATH = PROJECT_ROOT / "data" / "clustered_data.csv"


@st.cache_data(show_spinner=False)
def load_data() -> pd.DataFrame:
    path = CLUSTERED_PATH if CLUSTERED_PATH.exists() else CLEANED_PATH
    df = pd.read_csv(path)
    df = parse_purchase_date(df)

    if "Segment" not in df.columns:
        df, _ = add_customer_segments(df, n_clusters=3, random_state=42)

    return df


def to_monthly_revenue(df: pd.DataFrame) -> pd.DataFrame:
    tmp = df.dropna(subset=["Purchase_Date"]).copy()
    tmp["month"] = tmp["Purchase_Date"].dt.to_period("M").astype(str)
    monthly = tmp.groupby("month", as_index=False)["Purchase_Amount"].sum().rename(columns={"Purchase_Amount": "revenue"})
    return monthly.sort_values("month")


def main() -> None:
    st.set_page_config(page_title="Task 3 Dashboard", layout="wide")

    st.title("Task 3 — Deep-Dive Analysis & Interactive Dashboarding")
    st.caption("Interactive KPI dashboard with segmentation deep-dive (KMeans).")

    df = load_data()

    if df.dropna(subset=["Purchase_Date"]).empty:
        st.error("No valid Purchase_Date values found. Cannot render time-based dashboard.")
        return

    df = df.copy()
    df = df.dropna(subset=["Purchase_Date"])  # required for time filtering

    min_dt = df["Purchase_Date"].min().date()
    max_dt = df["Purchase_Date"].max().date()

    st.sidebar.header("Filters")

    date_range = st.sidebar.date_input(
        "Date range",
        value=(min_dt, max_dt),
        min_value=min_dt,
        max_value=max_dt,
    )

    if isinstance(date_range, tuple) and len(date_range) == 2:
        start_date, end_date = date_range
    else:
        start_date, end_date = min_dt, max_dt

    gender_options = sorted([g for g in df["Gender"].dropna().unique().tolist()])
    selected_genders = st.sidebar.multiselect("Gender", options=gender_options, default=gender_options)

    category_options = sorted([c for c in df["Product_Category"].dropna().unique().tolist()])
    selected_categories = st.sidebar.multiselect(
        "Product Category", options=category_options, default=category_options
    )

    # Apply filters
    filtered = df[
        (df["Purchase_Date"].dt.date >= start_date)
        & (df["Purchase_Date"].dt.date <= end_date)
        & (df["Gender"].isin(selected_genders))
        & (df["Product_Category"].isin(selected_categories))
    ].copy()

    if filtered.empty:
        st.warning("No rows match the selected filters.")
        return

    # KPI tiles (as required)
    kpis = compute_kpis(
        filtered,
        churn_inactivity_days=DEFAULT_CHURN_INACTIVITY_DAYS,
        churn_reference_date=pd.Timestamp(date(end_date.year, end_date.month, end_date.day)),
    )

    churn = kpis["churn"]

    c1, c2, c3, c4 = st.columns(4)
    c1.metric("Total Revenue", f"₹{kpis['total_revenue']:,.0f}")
    c2.metric("Total Customers", f"{kpis['total_customers']:,}")
    c3.metric("AOV", f"₹{kpis['aov']:,.0f}")
    c4.metric("Churn Rate", f"{churn.churn_rate_pct:.1f}%")

    st.caption(
        f"Churn definition: customers with no purchases in the last {churn.inactivity_days} days "
        f"(reference date: {churn.reference_date.date()})."
    )

    # Visuals (as required)
    left, right = st.columns([2, 1])

    with left:
        st.subheader("Sales Trend")
        monthly = to_monthly_revenue(filtered)
        chart_trend = (
            alt.Chart(monthly)
            .mark_line(point=True)
            .encode(
                x=alt.X("month:N", title="Month"),
                y=alt.Y("revenue:Q", title="Revenue"),
                tooltip=["month:N", alt.Tooltip("revenue:Q", format=",.2f")],
            )
            .properties(height=300)
        )
        st.altair_chart(chart_trend, use_container_width=True)

        st.subheader("Customer Segmentation")
        seg_df = filtered.dropna(subset=["Age", "Purchase_Amount", "Segment"]).copy()
        chart_seg = (
            alt.Chart(seg_df)
            .mark_circle(size=65, opacity=0.6)
            .encode(
                x=alt.X("Age:Q", title="Age"),
                y=alt.Y("Purchase_Amount:Q", title="Purchase Amount"),
                color=alt.Color("Segment:N", title="Segment"),
                tooltip=["Customer_ID:N", "Age:Q", "Purchase_Amount:Q", "Segment:N"],
            )
            .properties(height=320)
            .interactive()
        )
        st.altair_chart(chart_seg, use_container_width=True)

    with right:
        st.subheader("Revenue by Category")
        by_cat = (
            filtered.groupby("Product_Category", as_index=False)["Purchase_Amount"]
            .sum()
            .rename(columns={"Purchase_Amount": "revenue"})
            .sort_values("revenue", ascending=False)
        )
        chart_cat = (
            alt.Chart(by_cat)
            .mark_bar()
            .encode(
                y=alt.Y("Product_Category:N", sort="-x", title="Category"),
                x=alt.X("revenue:Q", title="Revenue"),
                tooltip=["Product_Category:N", alt.Tooltip("revenue:Q", format=",.2f")],
            )
            .properties(height=650)
        )
        st.altair_chart(chart_cat, use_container_width=True)


if __name__ == "__main__":
    main()
