# TASK 3 — Deep-Dive Analysis & Interactive Dashboarding (Complete Solution)

This folder contains a **ready-to-submit** implementation of Task 3 from `60-days.pdf` (page 7):
- Define **3–5 core KPIs** (with formulas + rationale)
- Perform one **deep-dive analysis** (Segmentation via clustering)
- Build a **functional, interactive dashboard** that surfaces KPIs and enables exploration

## What’s Included

- **Dataset (input):** `data/cleaned_data.csv` (from Task 1/2 cleaned output)
- **Dataset (output):** `data/clustered_data.csv` (includes segmentation columns)
- **Deep-dive segmentation outputs:** `outputs/segment_summary.md`, `outputs/figures/customer_segmentation_scatter.png`
- **KPI summary:** `outputs/kpi_summary.md`
- **Static dashboard screenshot (for submissions):** `outputs/dashboard_mockup.png`
- **Interactive dashboard (Streamlit):** `src/dashboard_app.py`
- **Premium report:** `TASK3_COMPLETE_SOLUTION.md`

## KPI Definitions (3–5) — Formulas

The project defines KPIs consistent with the PDF examples:

1) **Conversion Rate**

`Conversion Rate = (Number of Purchases / Total Visitors) × 100`

> Note: “Total Visitors” is not present in the provided purchase dataset. The KPI is defined for completeness, and the dashboard focuses on computable KPIs.

2) **Customer Churn Rate (Inactivity-Based Proxy)**

`Churn Rate = (Customers Lost / Total Customers) × 100`

Implementation assumption (explicitly stated in report):
- A customer is treated as “lost” if they have **no purchase in the last 60 days** relative to the chosen reference date.

3) **Average Order Value (AOV)**

`AOV = Total Revenue / Number of Orders`

4) **Customer Lifetime Value (CLV) — Proxy**

`CLV = Avg Order Value × Purchase Frequency × Customer Lifespan`

> A proxy CLV is computed from observed purchase history (details in the report).

5) **Monthly Revenue Growth**

`Growth % = ((Current Month Revenue − Previous Month Revenue) / Previous Month Revenue) × 100`

## Quickstart

### 1) Install dependencies

From this folder:

- `python -m pip install -r requirements.txt`

### 2) Generate all artifacts (KPIs + segmentation + static screenshot)

- `python src/run_task3.py`

### 3) Run the interactive dashboard

- `streamlit run src/dashboard_app.py`

## Dashboard Scope (Matches Task Spec)

**Top KPIs (dashboard):**
- Total Revenue
- Total Customers
- AOV
- Churn Rate

**Visuals (dashboard):**
- Sales trend (Month vs Revenue)
- Revenue by category
- Customer segmentation (cluster visualization)

**Filters (dashboard):**
- Date
- Gender
- Category

## LinkedIn Video (5–7 min) Outline

A clean walkthrough sequence:
1. KPI definitions and why they matter
2. Segmentation deep-dive (KMeans) and cluster interpretation
3. Dashboard walkthrough (filters + KPIs + visuals)
4. Final recommendations (targeting + retention)

---

If you want, I can also generate a Power BI build checklist (measures + visuals) aligned to this same dataset.
