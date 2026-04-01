# ✅ TASK 1 — COMPLETE SOLUTION (Data Immersion & Wrangling)

## 📌 Title
**Data Immersion & Wrangling**

## 🎯 Objective
Acquire, clean, and prepare raw data for analysis by identifying and fixing data quality issues (missing values, duplicates, inconsistent formats, and outliers).

---

## 🔹 STEP 1: Data Access & Familiarization

### ✔ What was done
- Loaded a raw CSV dataset containing customer purchase transactions.
- Reviewed schema, data types, and column meaning.
- Built a business-facing data dictionary to document field semantics and relevance.

### 📁 Dataset used in this submission
- Raw dataset: `data/raw/customer_purchases_raw.csv`
- Cleaned dataset: `data/processed/customer_purchases_clean.csv`
- Convenience copies: `data.csv`, `cleaned_data.csv`

### 📄 Data Dictionary (sample)
| Column Name | Data Type | Description | Business Relevance |
|---|---:|---|---|
| Customer_ID | Integer | Unique ID of customer | Customer tracking |
| Name | String | Customer name | Identification |
| Age | Integer | Customer age | Segmentation |
| Gender | Category | Male/Female/Unknown | Demographics |
| Purchase_Amount | Float | Amount spent | Revenue |
| Purchase_Date | Date | Transaction date | Time analysis |
| City | Category | Customer city | Geo analysis |
| Product_Category | Category | Category purchased | Category KPIs |
| Payment_Method | Category | Payment instrument | Payment mix |

---

## 🔹 STEP 2: Data Quality Assessment

### ✔ Issues assessed
- Missing values (nulls)
- Duplicate rows
- Inconsistent categorical formats (e.g., gender variants)
- Mixed/invalid date formats
- Outliers and invalid numeric values in `Purchase_Amount`

### 📊 Python (profiling example)
```python
import pandas as pd

df = pd.read_csv("data/raw/customer_purchases_raw.csv")

# Basic info
print(df.info())
print(df.describe(include='all'))

# Missing values
print(df.isnull().sum())

# Duplicates
print(df.duplicated().sum())
```

---

## 🔹 STEP 3: Data Cleaning & Transformation

The end-to-end cleaning pipeline is implemented in `src/clean_data.py`.

### ✅ 1) Handling Missing Values
- `Age`: imputed using the **mean** of valid ages (aligned with sample spec).
- `Gender`: missing → `Unknown`.

```python
# Age imputation (mean)
df["Age"] = pd.to_numeric(df["Age"], errors="coerce")
df.loc[(df["Age"] < 0) | (df["Age"] > 100), "Age"] = None

df["Age"] = df["Age"].fillna(df["Age"].mean()).round(0)

# Gender missing handling
df["Gender"] = df["Gender"].fillna("Unknown")
```

### ✅ 2) Removing Duplicates
```python
df = df.drop_duplicates()
```

### ✅ 3) Fixing Date Format (Mixed Formats)
This dataset intentionally contains multiple date formats, so parsing is done using mixed-format parsing.

```python
df["Purchase_Date"] = pd.to_datetime(df["Purchase_Date"], errors="coerce", format="mixed")
```

### ✅ 4) Handling Outliers
Trim top 1% of extreme values (99th percentile), as per the typical “high-confidence” approach for revenue distributions.

```python
cap = df["Purchase_Amount"].quantile(0.99)
df = df[df["Purchase_Amount"] < cap]
```

### ✅ 5) Feature Engineering
```python
import pandas as pd

# Age groups
df["Age_Group"] = pd.cut(
    df["Age"],
    bins=[0, 18, 35, 60, 100],
    labels=["Teen", "Young", "Adult", "Senior"],
    include_lowest=True,
)

# Purchase month
df["Purchase_Month"] = df["Purchase_Date"].dt.month
```

### ✅ 6) Final Clean Dataset Export
```python
df.to_csv("data/processed/customer_purchases_clean.csv", index=False)
```

---

## 📦 FINAL DELIVERABLES (GitHub + Exam)

### ✅ GitHub submission content
- Documentation + data dictionary: `README.md`
- Cleaning pipeline scripts: `src/clean_data.py`, `src/generate_raw_data.py`, `src/run_task1.py`
- Raw dataset: `data/raw/customer_purchases_raw.csv`
- Clean dataset: `data/processed/customer_purchases_clean.csv`
- Notebook walkthrough: `notebooks/TASK1_Data_Immersion_and_Wrangling.ipynb`

### ✅ One-command run (recommended)
```powershell
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\run_task1.py
```

---

## 🎥 LinkedIn Video (3–5 min) — Talking Points
1. Dataset overview (size, columns, business context)
2. Issues found: missing values, duplicates, inconsistent formats, outliers
3. Cleaning steps (what + why)
4. Feature engineering (`Age_Group`, `Purchase_Month`)
5. Final outputs (clean CSV + scripts + notebook)

---

## 🎯 Final Output Summary
- Raw dataset → cleaned dataset
- Data quality issues identified and fixed
- New features created to support analysis
- Output is ready for downstream analytics

---

## 🧠 Premium submission line
> Data preprocessing improved dataset quality, ensuring accurate and reliable analysis in subsequent stages.
