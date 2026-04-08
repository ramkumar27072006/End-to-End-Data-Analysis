# Task 4 — Hypothesis Testing Report

## Test 1 — Welch’s Two-Sample t-test

**Business question:** Do two groups differ in average purchase amount?

**H₀ (Null):** μ₁ = μ₂
**H₁ (Alternative):** μ₁ ≠ μ₂

- Group A: Payment_Method=Card (n = 187)
- Group B: Payment_Method=Cash (n = 196)

### Results

- Mean(A): ₹84.44
- Mean(B): ₹82.01
- Mean difference (A − B): ₹2.43
- t-statistic: 0.5063
- df (Welch): 380.92
- p-value: 0.612942
- 95% CI for (A − B): [₹-7.02, ₹11.88]

### Decision

At α = 0.05: **Fail to reject H₀**

## Test 2 (Optional) — Chi-square Test

Chi-square test of independence (Gender × Product_Category)

- χ²: 10.3719
- dof: 10
- p-value: 0.408495

At α = 0.05: **Fail to reject H₀**

## Interpretation

If the test is statistically significant, it suggests the observed difference is unlikely due to random variation alone. Business decisions should still consider effect size, feasibility, and operational constraints.
