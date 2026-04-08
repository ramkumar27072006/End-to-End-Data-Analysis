from __future__ import annotations

from dataclasses import dataclass
from datetime import date
from pathlib import Path

import numpy as np
import pandas as pd
from scipy import stats


PROJECT_ROOT = Path(__file__).resolve().parents[1]
DATA_PATH = PROJECT_ROOT / "data" / "clustered_data.csv"
OUT_PATH = PROJECT_ROOT / "outputs" / "hypothesis_test_report.md"


@dataclass(frozen=True)
class WelchTTestResult:
    group_a_label: str
    group_b_label: str
    n_a: int
    n_b: int
    mean_a: float
    mean_b: float
    diff_mean_a_minus_b: float
    t_stat: float
    p_value: float
    df: float
    ci_95_low: float
    ci_95_high: float


def _welch_df(var_a: float, var_b: float, n_a: int, n_b: int) -> float:
    # Welch–Satterthwaite degrees of freedom
    num = (var_a / n_a + var_b / n_b) ** 2
    den = (var_a**2) / (n_a**2 * (n_a - 1)) + (var_b**2) / (n_b**2 * (n_b - 1))
    return float(num / den) if den != 0 else float(n_a + n_b - 2)


def welch_ttest_purchase_amount(
    df: pd.DataFrame,
    group_col: str,
    group_a: str,
    group_b: str,
    alpha: float = 0.05,
) -> WelchTTestResult:
    tmp = df.dropna(subset=[group_col, "Purchase_Amount"]).copy()

    a = tmp.loc[tmp[group_col] == group_a, "Purchase_Amount"].astype(float)
    b = tmp.loc[tmp[group_col] == group_b, "Purchase_Amount"].astype(float)

    if len(a) < 10 or len(b) < 10:
        raise ValueError(
            f"Not enough samples for a stable t-test: {group_a} n={len(a)}, {group_b} n={len(b)}"
        )

    test = stats.ttest_ind(a, b, equal_var=False, nan_policy="omit")

    mean_a = float(a.mean())
    mean_b = float(b.mean())
    diff = mean_a - mean_b

    var_a = float(a.var(ddof=1))
    var_b = float(b.var(ddof=1))

    se = float(np.sqrt(var_a / len(a) + var_b / len(b)))
    df_welch = _welch_df(var_a, var_b, len(a), len(b))
    t_crit = float(stats.t.ppf(1 - alpha / 2, df=df_welch))

    ci_low = diff - t_crit * se
    ci_high = diff + t_crit * se

    return WelchTTestResult(
        group_a_label=f"{group_col}={group_a}",
        group_b_label=f"{group_col}={group_b}",
        n_a=int(len(a)),
        n_b=int(len(b)),
        mean_a=mean_a,
        mean_b=mean_b,
        diff_mean_a_minus_b=diff,
        t_stat=float(test.statistic),
        p_value=float(test.pvalue),
        df=df_welch,
        ci_95_low=float(ci_low),
        ci_95_high=float(ci_high),
    )


@dataclass(frozen=True)
class ChiSquareResult:
    test_name: str
    dof: int
    chi2: float
    p_value: float


def chi_square_gender_vs_category(df: pd.DataFrame) -> ChiSquareResult:
    tmp = df.dropna(subset=["Gender", "Product_Category"]).copy()
    table = pd.crosstab(tmp["Gender"], tmp["Product_Category"])

    chi2, p, dof, _ = stats.chi2_contingency(table)

    return ChiSquareResult(
        test_name="Chi-square test of independence (Gender × Product_Category)",
        dof=int(dof),
        chi2=float(chi2),
        p_value=float(p),
    )


def _decision(p_value: float, alpha: float = 0.05) -> str:
    return "Reject H₀" if p_value < alpha else "Fail to reject H₀"


def format_report_md(
    ttest_res: WelchTTestResult,
    chi2_res: ChiSquareResult | None = None,
    alpha: float = 0.05,
) -> str:
    lines: list[str] = []

    lines.append("# Task 4 — Hypothesis Testing Report")
    lines.append("")
    lines.append("## Test 1 — Welch’s Two-Sample t-test")
    lines.append("")
    lines.append("**Business question:** Do two groups differ in average purchase amount?")
    lines.append("")
    lines.append("**H₀ (Null):** μ₁ = μ₂")
    lines.append("**H₁ (Alternative):** μ₁ ≠ μ₂")
    lines.append("")
    lines.append(f"- Group A: {ttest_res.group_a_label} (n = {ttest_res.n_a})")
    lines.append(f"- Group B: {ttest_res.group_b_label} (n = {ttest_res.n_b})")
    lines.append("")
    lines.append("### Results")
    lines.append("")
    lines.append(f"- Mean(A): ₹{ttest_res.mean_a:,.2f}")
    lines.append(f"- Mean(B): ₹{ttest_res.mean_b:,.2f}")
    lines.append(f"- Mean difference (A − B): ₹{ttest_res.diff_mean_a_minus_b:,.2f}")
    lines.append(f"- t-statistic: {ttest_res.t_stat:,.4f}")
    lines.append(f"- df (Welch): {ttest_res.df:,.2f}")
    lines.append(f"- p-value: {ttest_res.p_value:,.6f}")
    lines.append(
        f"- 95% CI for (A − B): [₹{ttest_res.ci_95_low:,.2f}, ₹{ttest_res.ci_95_high:,.2f}]"
    )
    lines.append("")
    lines.append("### Decision")
    lines.append("")
    lines.append(f"At α = {alpha:.2f}: **{_decision(ttest_res.p_value, alpha)}**")
    lines.append("")

    if chi2_res is not None:
        lines.append("## Test 2 (Optional) — Chi-square Test")
        lines.append("")
        lines.append(chi2_res.test_name)
        lines.append("")
        lines.append(f"- χ²: {chi2_res.chi2:,.4f}")
        lines.append(f"- dof: {chi2_res.dof}")
        lines.append(f"- p-value: {chi2_res.p_value:,.6f}")
        lines.append("")
        lines.append(f"At α = {alpha:.2f}: **{_decision(chi2_res.p_value, alpha)}**")
        lines.append("")

    lines.append("## Interpretation")
    lines.append("")
    lines.append(
        "If the test is statistically significant, it suggests the observed difference is unlikely due to random variation alone. "
        "Business decisions should still consider effect size, feasibility, and operational constraints."
    )

    return "\n".join(lines) + "\n"


def load_data(path: Path = DATA_PATH) -> pd.DataFrame:
    df = pd.read_csv(path)
    df["Purchase_Date"] = pd.to_datetime(df.get("Purchase_Date"), errors="coerce")
    return df


def main() -> int:
    if not DATA_PATH.exists():
        raise FileNotFoundError(f"Missing dataset: {DATA_PATH}")

    df = load_data(DATA_PATH)

    # Primary hypothesis test (t-test): Card vs Cash
    ttest_res = welch_ttest_purchase_amount(df, group_col="Payment_Method", group_a="Card", group_b="Cash")

    # Optional: independence between Gender and Product_Category
    chi2_res = chi_square_gender_vs_category(df)

    OUT_PATH.parent.mkdir(parents=True, exist_ok=True)
    OUT_PATH.write_text(format_report_md(ttest_res, chi2_res=chi2_res), encoding="utf-8")

    print("Wrote:", OUT_PATH)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
