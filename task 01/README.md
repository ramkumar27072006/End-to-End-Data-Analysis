# TASK 1 — Data Immersion & Wrangling (Ready-to-Submit)

## Objective
Acquire, clean, and prepare raw data for analysis by identifying and fixing data quality issues (missing values, duplicates, inconsistent formats, and outliers). The final output is an analysis-ready dataset with a clear data dictionary and a reproducible cleaning pipeline.

## Dataset Overview
This submission uses a realistic **customer purchase transactions** dataset.

- **Raw dataset:** `data/raw/customer_purchases_raw.csv` (intentionally contains quality issues to demonstrate wrangling)
- **Clean dataset:** `data/processed/customer_purchases_clean.csv` (quality-improved, analysis-ready)
- **Convenience copies (exam-friendly naming):** `data.csv`, `cleaned_data.csv`

## Data Dictionary
| Column Name | Data Type | Description | Business Relevance |
|---|---:|---|---|
| Customer_ID | Integer | Unique customer identifier | Customer tracking & de-duplication |
| Name | String | Customer full name | Identification (non-analytic) |
| Age | Integer | Customer age | Segmentation & targeting |
| Gender | Category | Customer gender | Demographic reporting |
| City | Category | Customer city | Geographic performance |
| Product_Category | Category | Purchased product category | Category-level analytics |
| Payment_Method | Category | Payment method used | Payment preference analysis |
| Purchase_Amount | Float | Amount spent per transaction | Revenue, AOV, and customer value |
| Purchase_Date | Date | Transaction date | Time-series and seasonality |
| Age_Group | Category | Binned age segment (Teen/Young/Adult/Senior) | Cohort analysis |
| Purchase_Month | Integer | Month extracted from purchase date | Trend & monthly reporting |

## What Was Assessed (Data Quality Checks)
The raw dataset was profiled using:
- Schema inspection (`info()`), descriptive statistics (`describe()`)
- Missing value counts per column
- Duplicate row detection
- Categorical inconsistency checks (e.g., multiple variants for gender)
- Mixed-format date parsing success rate
- Outlier signals using distribution percentiles (including 99th percentile)

## Cleaning & Transformation (What Changed and Why)
The cleaning pipeline is implemented in `src/clean_data.py` and follows standard industry practice.

1. **Missing values**
   - `Age`: invalid/missing values are imputed using the **mean** of valid ages (aligned with the sample spec).
   - `Gender`: missing values are set to **Unknown**.

2. **Duplicates**
   - Exact duplicate rows are removed to avoid double-counting transactions.

3. **Inconsistent formats**
   - `Gender` is standardized to: **Male / Female / Unknown**.
   - `City` is normalized via trimming + title-casing.

4. **Dates**
   - `Purchase_Date` is parsed from mixed formats using robust parsing.
   - Rows with invalid dates are removed because they cannot support time-based analysis.

5. **Outliers & invalid numeric values**
   - Invalid purchase amounts (missing, zero, negative) are removed.
   - Extreme outliers are handled by trimming the **top 1%** (`< 99th percentile`) to stabilize downstream statistics.

6. **Feature engineering**
   - `Age_Group` created using bins: `[0, 18, 35, 60, 100]` with labels `Teen, Young, Adult, Senior`.
   - `Purchase_Month` extracted from `Purchase_Date`.

## How to Run (Reproducible)
From the project root:

```powershell
# One-command pipeline (recommended)
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\run_task1.py

# Or run steps separately
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\generate_raw_data.py
& "C:/Users/R RAMKUMAR/AppData/Local/Programs/Python/Python312/python.exe" src\clean_data.py
```

## Notebook (Exam / Portfolio)
The full, step-by-step workflow is documented in:
- `notebooks/TASK1_Data_Immersion_and_Wrangling.ipynb`

## Final Deliverables
- Data dictionary (this README)
- Cleaning scripts (`src/clean_data.py`, `src/generate_raw_data.py`, `src/run_task1.py`)
- Raw dataset (`data/raw/customer_purchases_raw.csv`)
- Clean dataset (`data/processed/customer_purchases_clean.csv`)

> Data preprocessing improved dataset quality, ensuring accurate and reliable analysis in subsequent stages.
