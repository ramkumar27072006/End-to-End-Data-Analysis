# ✅ TASK 3 — COMPLETE SOLUTION (Premium Submission)

## Title
**Deep-Dive Analysis & Interactive Dashboarding**

## Objective (per `60-days.pdf`, page 7)
Solve a complex business problem by performing a deep-dive analysis and delivering a **functional, interactive dashboard** that surfaces core KPIs and enables exploration.

---

## STEP 1 — Core KPIs (3–5) with Formulas + Business Rationale

### KPI 1 — Conversion Rate (Defined)
**Formula**

`Conversion Rate = (Number of Purchases / Total Visitors) × 100`

**Rationale**
Measures funnel efficiency. A low conversion rate suggests friction in discovery, pricing, checkout, or trust.

**Data note**
The provided dataset is purchase-level and does not include “Visitors”. The KPI is defined (per task requirement) but not computed from this dataset without an additional web/app traffic table.

---

### KPI 2 — Customer Churn Rate (Computed via inactivity proxy)
**Formula**

`Churn Rate = (Customers Lost / Total Customers) × 100`

**Operational definition (assumption, transparent)**
Because there is no explicit churn label, churn is estimated as **inactivity-based churn**:
- A customer is considered “lost” if their **last purchase date** is older than **60 days** from a reference date.

This assumption is appropriate for purchase-history datasets when explicit churn events are not recorded.

---

### KPI 3 — Average Order Value (AOV)
**Formula**

`AOV = Total Revenue / Number of Orders`

**Rationale**
Captures average basket size. AOV supports pricing, bundling, cross-sell, and promo strategy.

---

### KPI 4 — Customer Lifetime Value (CLV) (Proxy)
**Formula**

`CLV = Avg Order Value × Purchase Frequency × Customer Lifespan`

**Proxy approach**
- Customer lifespan is approximated from observed first-to-last purchase window.
- Frequency is computed from observed purchase counts per customer.

This is not a substitute for a fully modeled CLV, but it is suitable as a principled baseline when only transaction history is available.

---

### KPI 5 — Monthly Revenue Growth
**Formula**

`Growth % = ((Current Month Revenue − Previous Month Revenue) / Previous Month Revenue) × 100`

**Rationale**
Tracks direction and velocity of performance, highlighting seasonality and demand shifts.

---

## STEP 2 — Deep-Dive Analysis (Chosen Area: Customer Segmentation)

### Why Segmentation?
Segmentation transforms “one-size-fits-all” marketing into targeted action:
- High-value customers → retention and loyalty
- Low spenders → upsell/cross-sell and onboarding

### Method
**KMeans clustering** on two intuitive, business-facing features:
- `Age`
- `Purchase_Amount`

To avoid scale dominance, features are standardized before clustering.

### Output
The pipeline produces:
- `data/clustered_data.csv` with:
  - `Cluster` (numeric)
  - `Segment` (business label: Low / Medium / High-value)
- A scatter plot: `outputs/figures/customer_segmentation_scatter.png`
- A segment summary: `outputs/segment_summary.md`

### Cluster Interpretation Template
| Segment | Business meaning |
|---|---|
| Low spenders | Price-sensitive / early-stage / low engagement |
| Medium spenders | Core mass-market customers |
| High-value customers | Premium, high ROI for retention |

### Actionable Insight Examples
- High-value segment → loyalty programs, early access, personalized recommendations
- Low spenders → bundles, onboarding nudges, threshold-based offers

---

## STEP 3 — Interactive Dashboard (Functional Build)

### Tooling
This submission includes an interactive dashboard implemented in **Streamlit** (BI-style interactivity with slicers/filters), aligned to the PDF requirement for an interactive KPI dashboard.

Run:
- `streamlit run src/dashboard_app.py`

### Dashboard Design (as required)
**Top KPIs**
- Total Revenue
- Total Customers
- AOV
- Churn Rate

**Visuals**
- Sales Trend (Month vs Revenue)
- Revenue by Category
- Customer Segmentation (cluster visualization)

**Filters**
- Date
- Gender
- Category

### Notes on Churn
Churn is displayed using the inactivity-based definition (60-day window). The goal is decision support and monitoring in the absence of explicit churn labels.

---

## STEP 4 — GitHub Deliverables

Included in this folder:
- Deep-dive report: `TASK3_COMPLETE_SOLUTION.md`
- Reproducible scripts: `src/`
- Clustered dataset: `data/clustered_data.csv`
- Dashboard app: `src/dashboard_app.py`
- Dashboard screenshot (submission-friendly): `outputs/dashboard_mockup.png`

---

## STEP 5 — LinkedIn Video (5–7 min) Script Outline

1. KPI definitions: what they measure and why they matter
2. Deep-dive: why segmentation, feature choice, and KMeans approach
3. Results: segment sizes and spending behavior
4. Dashboard walkthrough: filters → KPI shifts → business conclusions
5. Recommendations: retention plan for high-value customers and upsell strategy for low spenders

---

## Final Submission Line (use this verbatim)
> The dashboard enables real-time monitoring of KPIs and supports strategic decision-making.
