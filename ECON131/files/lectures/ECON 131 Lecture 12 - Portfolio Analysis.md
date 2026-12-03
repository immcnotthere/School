---
type: lecture
parent: "[[ECON 131]]"
domain: econ
course: "ECON 131"
lecture: 12
lecturer: "Chenyue Hu"
status: draft
mastery: 0
prereqs: ["[[ECON 131 Lecture 10 - Stock]]","[[ECON 131 Lecture 11 - International Stock Markets]]"]
tags: [econ131, lecture, final-review]
---
# ECON 131 Lecture 12 - Portfolio Analysis

> [!info] Lecture card
> Source: [ECON131 Lecture 12 - Portfolio analysis.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/ECON131%20Lecture%2012%20-%20Portfolio%20analysis.pdf). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
> This is a source-aligned study guide, not verbatim student notes. Worked derivations, explanatory commentary and transfer drills are added; official key status is explicitly labeled. Recall boxes are not evidence of prior mastery.


> [!abstract] The organizing idea
> Lecture 10 gives portfolio mathematics, Lecture 11 gives Sharpe and currency exposure, and Lecture 12 turns these into an empirical workflow. The desired output is a feasible set of allocations and its risk-return frontier, not a single impressive historical return.

## Step 1 — Get price data and calculate returns

Handout slides use two ETFs, aligned monthly observations over three years. Use adjusted closing prices if measuring historical total returns including distributions and split adjustments. Sort chronologically and calculate:
$$r_t=\frac{P_t-P_{t-1}}{P_{t-1}}.$$
The first price has no return without the prior price. Align both assets to the same months; do not pair different dates.

| Object | Unit |
|---|---|
| Price | currency per share |
| Return | dimensionless percentage per period |
| Expected return estimate | average monthly return |
| Volatility estimate | SD of monthly returns |
| Covariance estimate | paired monthly return variation |

## Step 2 — Estimate inputs

In a spreadsheet (assuming two aligned return columns A2:A37 and B2:B37):
- Mean: AVERAGE(A2:A37)
- Sample variance: VAR.S(A2:A37)
- Sample covariance: COVARIANCE.S(A2:A37,B2:B37)
- Correlation: CORREL(A2:A37,B2:B37)

Use consistent sample/population conventions. Historical means and covariances are estimates, not known future parameters. Do not mix monthly risk-free rates and annual returns.

## Step 3 — Vary weights

$$E[r_p]=w\mu_A+(1-w)\mu_B,$$
$$\sigma_p=\sqrt{w^2\sigma_A^2+(1-w)^2\sigma_B^2+2w(1-w)c_{AB}}.$$
For each candidate w from zero to one, calculate expected return and SD. The first row with w=0 reproduces asset B; the last w=1 reproduces A. These endpoints are good error checks.

### PS4 Q3 — Apply the portfolio formulas

The exact question and full worked derivation are in [[ECON 131 Lecture 11 - International Stock Markets#PS4 Q3 — Portfolio Sharpe ratio]]. Here it becomes a one-row spreadsheet check:
| wA | wB | Mean | Covariance | Variance | SD | Sharpe |
|---:|---:|---:|---:|---:|---:|---:|
| .3 | .7 | .17 | .024 | .12088 | .34768 | .4602 |

The official answer is approximately .46. Change only correlation to see the frontier move while the weighted expected return at each given allocation remains unchanged.

## Step 4 — Plot the portfolio frontier

Plot SD on x-axis and expected return on y-axis, one point per weight. Efficient allocations are not dominated by another feasible allocation with both higher return and lower risk. The minimum-variance point may be different from maximum-Sharpe allocation.

A useful added derivation for two assets (not a printed slide formula):
$$w_{\min var}=\frac{\sigma_B^2-c_{AB}}{\sigma_A^2+\sigma_B^2-2c_{AB}}.$$
Obtain it by differentiating variance with respect to w, setting derivative zero. Under no-short constraints, clamp to [0,1] if unconstrained solution is outside. If denominator is zero, there is no unique interior optimum.

## Step 5 — Optimize Sharpe

$$\max_{0\le w\le1}\frac{w\mu_A+(1-w)\mu_B-r_f}{\sigma_p(w)}.$$
In Excel Solver: objective = Sharpe cell, maximize; changing cell = weight A; weight B = 1−A; constraints 0≤w≤1 (long-only); use GRG Nonlinear. Compare to a grid of candidate weights and the two endpoints rather than trusting Solver blindly.

> [!question]- What is the geometric meaning?
> Sharpe is slope from the risk-free intercept $(0,r_f)$ to a feasible portfolio point. Maximizing it searches for the steepest feasible slope. Under standard conditions this is the tangency portfolio, which need not be the highest-return or lowest-risk portfolio.

## Step 6 — Present and audit

Report the observation window, assets, return units, weights, mean, variance/SD, covariance, correlation, risk-free rate and Sharpe. Distinguish in-sample optimal weights from out-of-sample validation. Never claim an estimated frontier guarantees future performance.

### Recall gate
- [ ] Obtain aligned return series from prices.
- [ ] Compute consistent mean, SD and covariance.
- [ ] Reproduce single-asset endpoints and PS4 Q3.
- [ ] Explain frontier axes, dominance and maximum Sharpe.
- [ ] Diagnose invalid inputs or Solver weights outside constraints.

Related currency-risk application: [[ECON 131 Lecture 11 - International Stock Markets#PS5 Q2 — Japanese equity fund]].

> [!note] My notes
> 
