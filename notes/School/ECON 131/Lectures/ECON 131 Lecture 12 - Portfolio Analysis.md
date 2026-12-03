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

## OCS → study units (source-first)

> [!info] Source status
> Original handout: [L12 PDF - Portfolio Analysis.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L12%20PDF%20-%20Portfolio%20Analysis.pdf). Quotations transcribe readable source wording; line wrapping, LaTeX and table formatting are normalized. Diagrams and screenshots remain in the original PDF. Bold numbered actions are supplemental study material, not official solutions. Previous notes and worked problems are retained below.

> [!note] Visual slides
> Slide 1 title: Portfolio Analysis. Slides 4–14 contain charts/images; use original page references. Slide 2 assignment text is transcribed from its image; figures are not reconstructed.

### L12.1 — Portfolio assignment

*OCS · slide 2*

> Exchange-traded funds (ETFs) are investment funds traded on stock exchanges. They have become popular vehicles for buying and selling all sectors of stocks, bonds, and commodities. ETFs combine the convenience of trading individual stocks with the diversification offered by index funds or professionally managed, high-priced mutual funds¹. As an asset strategist working for a large financial institution, you are asked to construct a portfolio consisting of two ETFs. They cover assets of different types (stocks, bonds or commodities), countries or regions, and possibly sectors. Write a report of around 500 words in order to explain to your clients why you choose the two ETFs and how you construct the portfolio. In your report, be sure to include:
> - Financial analysis of the two ETFs (returns, risks, betas, etc. in the past few years).
> - Economic analysis of the country/region, industry, and type of assets the ETFs cover.
> - Evaluation of the portfolio including its composition, expected return, standard deviation, and Sharpe ratio.
> 
> You can use websites like Yahoo Finance to look up the profile, performance, news, and historical data of ETFs.
> 
> In the Appendix of the report, please include:
> 1) A summary table of key statistics of the ETFs and portfolio, including expected returns, variances, covariances, weights, Sharpe ratio, etc.
> 2) A graph of portfolio frontier of your portfolio in which you label the optimal allocation.

**L12.1.1** **Recognize** deliverables: economic rationale, financial analysis, portfolio evaluation, summary table and labeled frontier. **Document** assumptions and sample period.

### L12.2 — Economic analysis

*OCS · slide 3*

> Economic Analysis
> • For a country: overall economic performance, macroeconomic policies, political and economic events, exchange rates….
> • For an industry: technological innovation, corporate tax changes, political and economic events…
> • For commodities: supply and demand shocks…
> • For gov bonds: overall economic performance, macroeconomic policies, default probabilities…

**L12.2.1** **Identify** exposure type and relevant drivers. **Trace** event → expectations of cash flows/discount rates → asset price and risk. Distinguish economic rationale from measured return.

### L12.3 — Event studies

*OCS · slide 4*

> The centrist candidate Emmanuel Macron won the first round of France’s presidential elections, erasing fears of a populist rise.

**L12.3.1** **Interpret** changes in expectations and risk premia; inspect slides 4–9 for examples. Slide 5: 2016 US presidential election; slides 6–7: US presidential election; slide 8: Oil supply and demand shocks; slide 9: Trade War and the Stock Market Crash.

### L12.4 — Trade-war hedge

*OCS · slide 10*

> Question:
> 
> What assets could you have bought to hedge the risk during the trade war?

**L12.4.1** **Identify** risk exposure; hypothesize assets with offsetting exposures, compare actual co-movement. Gold and VIX charts on slides 11–12 are illustrations, not guarantees.

**L12.4.2** **Read** slide 13 domestic refuge versus slide 14 import intensity; distinguish a sector's exposure from its label.

### L12.5 — Narrow search

*OCS · slide 15*

> How to narrow down search?
> 
> US News ETFs Rankings: http://money.usnews.com/funds/etfs
> 
> Example --- http://money.usnews.com/funds/etfs/rankings/europe-stock

**L12.5.1** **Select** ETFs by exposure and data availability; document rationale.

### L12.6 — Get data

*OCS · slide 16*

> How to Get Data for Portfolio Analysis?
> 
> Step 1: search ETFs’ name in Yahoo Finance
> 
> Step 2: Choose this tab and download monthly price data of two ETFs in the past three years

**L12.6.1** **Download** matching monthly dates, align series, sort chronologically, use consistent adjusted-price or total-return convention. Record source and currency.

### L12.7 — Calculate returns and estimates

*OCS · slide 17*

> How to do Excel Analysis ?
> 
> Step 1: Use past price data to calculate monthly returns: r(t) = [p(t) – p(t-1)]/p(t-1)
> 
> Step 2: Calculate mean, variance, and covariance of returns

**L12.7.1** **Calculate** each return from adjacent prices. **Estimate** mean $\mu$, variance $\sigma^2$, and paired covariance $Cov(A,B)$ from aligned returns.

**L12.7.2** **Check** N prices produce N−1 returns; same frequency/sample convention. Excel AVERAGE, VAR.S, COVARIANCE.S for sample estimates.

### L12.8 — Vary weights and plot frontier

*OCS · slide 18*

> Step 3: Vary weights of the two ETFs. Calculate portfolio return and variance with the formula
> 
> Step 4: Plot portfolio frontier with the last two columns

**L12.8.1** **Vary** $w_A$ from 0 to 1; $w_B=1-w_A$. **Calculate** $\mu_p=w_A\mu_A+w_B\mu_B$ and $\sigma_p^2=w_A^2\sigma_A^2+w_B^2\sigma_B^2+2w_Aw_BCov(A,B)$.

**L12.8.2** **Plot** risk horizontally (label variance or SD explicitly) and expected return vertically; mark allocations and efficient branch.

### L12.9 — Optimize Sharpe

*OCS · slide 19*

> Step 5 : Use ‘Solver’ add-in to calculate optimal weights to maximize portfolio Sharpe ratio

**L12.9.1** **Set objective** maximize $(\mu_p-r_f)/\sigma_p$ by changing weights.

**L12.9.2** **Constrain** weights sum to one, long-only if assumed. Match risk-free rate frequency; check grid, endpoints and feasibility.

### L12.10 — Present summary

*OCS · slide 20*

> Step 6: Present the summary of the portfolio

**L12.10.1** **Report** allocation, expected return, SD, variance, covariance and Sharpe; label optimum on frontier. **Audit** dates, units and formulas; historical estimates are not guarantees.

## Extended notes and worked problems (retained)

> [!info] Lecture card
> Source: [L12 PDF - Portfolio Analysis.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L12%20PDF%20-%20Portfolio%20Analysis.pdf). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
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
