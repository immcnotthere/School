---
type: lecture
parent: "[[ECON 131]]"
domain: econ
course: "ECON 131"
lecture: 10
lecturer: "Chenyue Hu"
status: draft
mastery: 0
prereqs: ["[[ECON 131 Lecture 7 - Bonds and the term structure]]"]
tags: [econ131, lecture, final-review]
---
# ECON 131 Lecture 10 - Stock

> [!info] Lecture card
> Source: [ECON131 Lecture 10 - Stock.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/ECON131%20Lecture%2010%20-%20Stock.pdf). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
> This is a source-aligned study guide, not verbatim student notes. Worked derivations, explanatory commentary and transfer drills are added; official key status is explicitly labeled. Recall boxes are not evidence of prior mastery.


> [!abstract] The organizing idea
> A bond prices promised cash flows; stock prices uncertain dividends and resale value. You need both an expected cash-flow stream and an appropriate discount rate. CAPM gives a benchmark required return; portfolio theory explains how diversification changes risk.

## 1. Valuation by comparables

Handout §1: market-to-book (MtB), price-to-earnings (P/E).

| Object | Definition | Interpretation |
|---|---|---|
| Book value per share | Accounting equity / shares outstanding | Accounting measure of assets less liabilities allocated per share |
| EPS | Net earnings / shares outstanding | Earnings attributed to each share |
| MtB | Market price / book value per share | Dollars paid in market per dollar of accounting equity |
| P/E | Market price / EPS | Dollars paid per dollar of earnings |

A multiple does not tell you unconditionally whether stock is expensive. Compare similar firms with similar expected growth, profitability, accounting practices and risk. Negative EPS makes standard P/E hard to interpret.

> [!question]- Recall: a firm has EPS $3 and trades at $45. What is P/E?
> 15. A high multiple can reflect high expected growth, not just overvaluation.

## 2. Discounted cash flows and dividends

Handout §2: price equals PV of future dividends and terminal resale proceeds.
$$P_0=\sum_{t=1}^n\frac{D_t}{(1+r)^t}+\frac{P_n}{(1+r)^n}.$$

This is the same temporal valuation as [[ECON 131 Lecture 7 - Bonds and the term structure]]; dividends and resale value replace coupon and principal. For perpetual constant growth, $D_t=D_1(1+g)^{t-1}$:
$$P_0=\frac{D_1}{r-g},\quad r>g.$$

**Derivation:** write $D_1/(1+r)$ times the geometric series with ratio $(1+g)/(1+r)$. The ratio must be below 1 for convergence.

**Handout Ex1 — Pharmecology.** Dividend next year $1.35, forecast growth 2.75%, nominal cost of capital 9.5%.

> [!example]- Work
> $$P_0=\frac{1.35}{.095-.0275}=\$20.$$
> D1 is already next year's dividend; do not grow it again.

### Where growth comes from

$$\text{Payout ratio}=\frac{DPS}{EPS},\quad ROE=\frac{\text{earnings}}{\text{book equity}},\quad g=(1-\text{payout})ROE.$$
Retained profits grow the firm's equity base. The sustainable-growth relation assumes stable ROE and retention; retained earnings need not translate into equal growth outside the model.

**Handout Ex2 — Pfizer, 2011.** Book equity $82,621m; earnings $10,009m; shares 7,538,520,276; dividends $0.20 quarterly; aggregate dividends $6.2bn; alternative investment return 10%; market price $21.21. Is it overpriced?

> [!example]- Worked analysis
> BVPS ≈ $10.96, EPS ≈ $1.33, ROE=10009/82621≈12.11%. MtB ≈ 1.94, P/E ≈ 15.97.
> Using reported aggregate payout, $6200/10009≈61.94\%$; retention ≈38.06%; $g=(10009-6200)/82621≈4.61\%$.
> Annual dividend from quarterly figure $D_0=.80$; assume it grows once before the next year's dividend. Then $D_1≈.8369$ and $P_0≈.8369/(.10-.0461)=\$15.53$.
> Compared with $21.21 the stock looks overpriced under these model assumptions. The provided total dividend and quarterly per-share dividend are not exactly consistent; using one consistent annual dividend convention gives a slightly different estimate, not a different conclusion. The handout gives inputs, not a worked key.

## 3. CAPM — required return versus expected return

Handout §3: expected risk premium is proportional to market beta.
$$\beta_i=\frac{\operatorname{Cov}(r_i,r_m)}{\operatorname{Var}(r_m)},\qquad E[r_i]_{\rm required}=r_f+\beta_i(E[r_m]-r_f).$$

Risk-free rate compensates for waiting; market risk premium compensates for systematic risk. Beta measures exposure to market movements (regression slope), not an asset's total volatility or a deterministic percentage change every day.

| Beta | Interpretation |
|---:|---|
| 0 | No linear market exposure; model required return = risk-free rate |
| 1 | Market exposure equal to market portfolio |
| 2 | Twice market exposure, not necessarily twice the total return |
| Negative | Moves oppositely on average; can have diversification value |

**Handout Ex3:** expected return .106, beta 1.1, risk-free .04, market .10. Required return = .04+1.1(.10−.04)=.106. Fairly priced relative to CAPM.

### PS4 Q2 — CAPM and price classification

T-bill rate 2%, expected market return 8%.
(a) Market risk premium? (b) Required return for beta 2? (c) Investment beta .6 offers expected return 7%; overpriced or underpriced?

> [!example]- Worked solution
> (a) Market premium $=.08-.02=.06=6\%$.
> (b) Required $=.02+2(.06)=.14=14\%$.
> (c) Required $=.02+.6(.06)=.056=5.6\%$; actual offered expected return 7% exceeds benchmark by 1.4 percentage points.
> In CAPM, holding future expected cash flows fixed, price must rise to lower expected return toward required return. Hence underpriced. Official PS4 key agrees.
>
> **Why the direction matters:** price is today's denominator of the expected-return calculation. Higher price → lower expected return for the same cash flows. Never infer overpriced merely from a high return.

> [!question]- Transfer: beta 1.5 and expected return 9%, same market and risk-free rate
> Required = 2%+1.5(6%)=11%; offered return below required, so overpriced under CAPM.

## 4. Portfolio risk and return

Handout §4 introduces variance, SD, covariance and portfolio weights:
$$E[r_p]=wE[r_A]+(1-w)E[r_B],$$
$$\operatorname{Var}(r_p)=w^2\sigma_A^2+(1-w)^2\sigma_B^2+2w(1-w)\rho_{AB}\sigma_A\sigma_B.$$
For N assets:
$$\operatorname{Var}(r_p)=\sum_iw_i^2\sigma_i^2+2\sum_{i<j}w_iw_j\operatorname{Cov}(r_i,r_j).$$
The factor 2 is used when counting each unordered pair once; do not use it again if summing all ordered pairs. This corrects a potentially ambiguous index in the handout.

The full portfolio computation and risk-adjusted return appear in [[ECON 131 Lecture 11 - International Stock Markets#PS4 Q3 — Portfolio Sharpe ratio]] and [[ECON 131 Lecture 12 - Portfolio Analysis]].

### Recall gate
- [ ] Differentiate comparables from fundamental valuation.
- [ ] Derive the constant-growth DCF and explain its convergence condition.
- [ ] Compute payout, retention and sustainable growth.
- [ ] Calculate CAPM required return and defend price classification.
- [ ] Distinguish beta, variance, SD and covariance.

> [!note] My notes
> 
