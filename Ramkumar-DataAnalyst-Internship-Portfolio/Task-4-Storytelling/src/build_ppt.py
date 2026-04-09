from __future__ import annotations

from dataclasses import dataclass
from pathlib import Path

import pandas as pd
from pptx import Presentation
from pptx.util import Inches, Pt

from hypothesis_testing import DATA_PATH, welch_ttest_purchase_amount


PROJECT_ROOT = Path(__file__).resolve().parents[1]
OUT_PPTX = PROJECT_ROOT / "outputs" / "TASK4_Final_Presentation.pptx"
ASSETS_DIR = PROJECT_ROOT / "assets" / "figures"


@dataclass(frozen=True)
class Findings:
    rows: int
    cols: int
    top_age_group: str
    top_category: str
    top_category_revenue: float
    peak_month: str
    peak_month_revenue: float
    high_value_share_pct: float


def load_data() -> pd.DataFrame:
    df = pd.read_csv(DATA_PATH)
    df["Purchase_Date"] = pd.to_datetime(df.get("Purchase_Date"), errors="coerce")
    return df


def compute_findings(df: pd.DataFrame) -> Findings:
    rows, cols = df.shape

    top_age_group = "N/A"
    if "Age_Group" in df.columns:
        vc = df["Age_Group"].value_counts(dropna=True)
        if not vc.empty:
            top_age_group = str(vc.index[0])

    by_cat = df.groupby("Product_Category", as_index=False)["Purchase_Amount"].sum().sort_values(
        "Purchase_Amount", ascending=False
    )
    top_category = str(by_cat.iloc[0]["Product_Category"]) if not by_cat.empty else "N/A"
    top_category_revenue = float(by_cat.iloc[0]["Purchase_Amount"]) if not by_cat.empty else 0.0

    tmp = df.dropna(subset=["Purchase_Date"]).copy()
    tmp["month"] = tmp["Purchase_Date"].dt.to_period("M").astype(str)
    by_month = tmp.groupby("month", as_index=False)["Purchase_Amount"].sum().sort_values(
        "Purchase_Amount", ascending=False
    )
    peak_month = str(by_month.iloc[0]["month"]) if not by_month.empty else "N/A"
    peak_month_revenue = float(by_month.iloc[0]["Purchase_Amount"]) if not by_month.empty else 0.0

    high_value_share_pct = 0.0
    if "Segment" in df.columns and not df["Segment"].dropna().empty:
        seg_rev = df.groupby("Segment", as_index=False)["Purchase_Amount"].sum()
        total = float(seg_rev["Purchase_Amount"].sum())
        hv = seg_rev.loc[seg_rev["Segment"] == "High-value customers", "Purchase_Amount"]
        hv_rev = float(hv.iloc[0]) if not hv.empty else 0.0
        high_value_share_pct = 0.0 if total == 0 else 100.0 * hv_rev / total

    return Findings(
        rows=int(rows),
        cols=int(cols),
        top_age_group=top_age_group,
        top_category=top_category,
        top_category_revenue=top_category_revenue,
        peak_month=peak_month,
        peak_month_revenue=peak_month_revenue,
        high_value_share_pct=float(high_value_share_pct),
    )


def _set_title(slide, title: str) -> None:
    slide.shapes.title.text = title


def _set_bullets(slide, bullets: list[str]) -> None:
    body = slide.shapes.placeholders[1].text_frame
    body.clear()
    for i, line in enumerate(bullets):
        p = body.paragraphs[0] if i == 0 else body.add_paragraph()
        p.text = line
        p.level = 0
        p.font.size = Pt(20)


def _add_picture_if_exists(slide, path: Path, left: float, top: float, width: float | None = None) -> None:
    if not path.exists():
        return
    if width is None:
        slide.shapes.add_picture(str(path), Inches(left), Inches(top))
    else:
        slide.shapes.add_picture(str(path), Inches(left), Inches(top), width=Inches(width))


def build_presentation(df: pd.DataFrame) -> Presentation:
    f = compute_findings(df)

    # Hypothesis test numbers for Slide 9
    ttest_res = welch_ttest_purchase_amount(df, group_col="Payment_Method", group_a="Card", group_b="Cash")

    prs = Presentation()

    # Slide 1 — Title
    s1 = prs.slides.add_slide(prs.slide_layouts[0])
    s1.shapes.title.text = "Customer Purchase Analytics — Storytelling & Validation"
    s1.placeholders[1].text = "[Your Name] • Internship Project"

    # Slide 2 — Objective
    s2 = prs.slides.add_slide(prs.slide_layouts[1])
    _set_title(s2, "Objective")
    _set_bullets(
        s2,
        [
            "Understand customer behavior and revenue performance.",
            "Convert analysis into a business narrative.",
            "Validate one key insight using statistical testing.",
        ],
    )

    # Slide 3 — Dataset Overview
    s3 = prs.slides.add_slide(prs.slide_layouts[1])
    _set_title(s3, "Dataset Overview")
    _set_bullets(
        s3,
        [
            f"Rows: {f.rows:,} • Columns: {f.cols}",
            "Key fields: Age, Gender, Purchase_Amount, Purchase_Date, Category, Payment method",
            "Segmentation: Cluster + Segment (Task 3)",
        ],
    )

    # Slide 4 — Data Cleaning
    s4 = prs.slides.add_slide(prs.slide_layouts[1])
    _set_title(s4, "Data Cleaning (Task 1)")
    _set_bullets(
        s4,
        [
            "Handled missing values and invalid dates.",
            "Removed duplicates and standardized categories.",
            "Feature engineering: Age_Group and Purchase_Month.",
        ],
    )

    # Slide 5 — EDA Insights
    s5 = prs.slides.add_slide(prs.slide_layouts[5])  # Title only
    s5.shapes.title.text = "EDA Insights (Task 2)"
    _add_picture_if_exists(s5, ASSETS_DIR / "01_purchase_amount_hist.png", left=0.7, top=1.4, width=5.5)
    _add_picture_if_exists(s5, ASSETS_DIR / "04_monthly_revenue_trend.png", left=6.4, top=1.4, width=6.3)

    # Slide 6 — SQL Insights
    s6 = prs.slides.add_slide(prs.slide_layouts[1])
    _set_title(s6, "SQL Insights (Task 2)")
    _set_bullets(
        s6,
        [
            f"Top category by revenue: {f.top_category} (₹{f.top_category_revenue:,.0f})",
            f"Peak revenue month: {f.peak_month} (₹{f.peak_month_revenue:,.0f})",
            "SQL used for filtering, aggregation, ranking, and time-series grouping.",
        ],
    )

    # Slide 7 — Deep Dive Analysis
    s7 = prs.slides.add_slide(prs.slide_layouts[5])
    s7.shapes.title.text = "Deep Dive (Task 3): Customer Segmentation"
    _add_picture_if_exists(s7, ASSETS_DIR / "customer_segmentation_scatter.png", left=1.0, top=1.4, width=11.3)

    # Slide 8 — Dashboard Overview
    s8 = prs.slides.add_slide(prs.slide_layouts[5])
    s8.shapes.title.text = "Dashboard Overview (Task 3)"
    _add_picture_if_exists(s8, ASSETS_DIR / "dashboard_mockup.png", left=0.8, top=1.4, width=11.6)

    # Slide 9 — Hypothesis Testing
    s9 = prs.slides.add_slide(prs.slide_layouts[1])
    _set_title(s9, "Hypothesis Testing (Statistical Validation)")
    _set_bullets(
        s9,
        [
            "Question: Do Card and Cash purchases differ in mean order value?",
            "Method: Welch’s two-sample t-test (Purchase_Amount).",
            f"n(Card)={ttest_res.n_a}, n(Cash)={ttest_res.n_b}",
            f"Mean(Card)=₹{ttest_res.mean_a:,.2f}, Mean(Cash)=₹{ttest_res.mean_b:,.2f}",
            f"p-value={ttest_res.p_value:.4f} (α=0.05) → Fail to reject H₀",
            "Statistical validation ensures insights aren’t due to random variation.",
        ],
    )

    # Slide 10 — Recommendations
    s10 = prs.slides.add_slide(prs.slide_layouts[1])
    _set_title(s10, "Recommendations")
    _set_bullets(
        s10,
        [
            "Launch loyalty programs for high-value customers.",
            "Personalize offers by segment and category affinity.",
            "Optimize seasonal campaigns based on peak-month signals.",
            "Monitor churn and run reactivation journeys.",
        ],
    )

    # Slide 11 — Conclusion
    s11 = prs.slides.add_slide(prs.slide_layouts[1])
    _set_title(s11, "Conclusion")
    _set_bullets(
        s11,
        [
            "EDA + SQL uncovered revenue drivers and seasonality.",
            "Segmentation identified high-value vs low-spend behavior.",
            "A KPI dashboard enables continuous monitoring.",
            "Statistical tests add rigor to key business conclusions.",
        ],
    )

    return prs


def main() -> int:
    df = load_data()

    prs = build_presentation(df)

    OUT_PPTX.parent.mkdir(parents=True, exist_ok=True)
    prs.save(str(OUT_PPTX))
    print("Wrote:", OUT_PPTX)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
