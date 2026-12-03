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

## OCS → study units (source-first)

> [!info] Source status
> Original handout: [L10 PDF - Stock.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L10%20PDF%20-%20Stock.pdf). Quotations transcribe readable source wording; line wrapping, LaTeX and table formatting are normalized. Original diagrams remain in the PDF. Bold, numbered action units are supplemental study material, not official answers. Previous worked notes and problem-set links are retained below.

### L10.1 — Valuation by comparables

*OCS · p. 1*

> 1. Valuation by comparables
> — Market-to-book (MtB)
> — Price-to-earnings (P/E) ratio

**L10.1.1** **Calculate** $BVPS=book\ equity/N$, $EPS=earnings/N$, $MtB=P/BVPS$, $P/E=P/EPS$.

**L10.1.2** **Compare** ratios to appropriate peers; high multiples can reflect growth/risk, not necessarily overpricing.

### L10.2 — Discounted cash flows

*OCS · p. 1*

> 2. Discounted cash flows (DCF): The value of a stock should equal the PV of its future cash flows, including dividends and capital gains.
> 
> $$P_0=\sum_{t=1}^{n}\frac{D_t}{(1+r)^t}+\frac{P_n}{(1+r)^n}$$
> 
> With constant dividend growth rate g and discount rate r,
> 
> $$P_0=\frac{D_1}{r-g}$$
> 
> Ex1: Pharmecology pays a dividend of \$1.35 per share next year. Its future EPS and dividends are expected to grow with inflation, which is forecasted at 2.75% per year. The nominal cost of capital is 9.5%. What should be Pharmecology’s current stock price?

**L10.2.1** **Decompose** price into dividends plus resale price, each discounted. Constant perpetual growth reduces geometric series to Gordon model, valid for $r>g$.

**L10.2.2** **Extract** $D_1=1.35,r=.095,g=.0275$; $P_0=1.35/(.095-.0275)=20$.

**L10.2.3** **Check** D1 already next year's dividend; do not grow it again.

### L10.3 — Growth from retention

*OCS · p. 1*

> Payout ratio: the ratio of dividends to earnings per share
> 
> Return on equity (ROE): the ratio of earnings to book value
> 
> $$g=(1-payout\ ratio)*ROE$$
> 
> Ex2: Pfizer, Inc, 2011
> — the book value in the company’s balance sheet (\$82,621M).
> — the earnings in the company’s income statement (\$10,009M).
> — the number of shares (7,538,520,276).
> — the company pays dividends \$0.20 every quarter.
> — the total number of dividends paid (\$6.2B).
> — investing money elsewhere yields 10% annual rate of return.
> — share price as of December 31, 2011 from Yahoo finance (\$21.21).
> 
> Question: Is Pfizer’s stock overpriced?

**L10.3.1** **Calculate** $ROE=earnings/book\ equity$; payout=dividends/earnings, retention $b=1-payout$, $g=bROE$.

**L10.3.2** **Annualize** quarterly dividend; compute $D_1=D_0(1+g)$, $P_0=D_1/(r-g)$; compare model price with market price.

**L10.3.3** **Check** aggregate dividend and quarterly per-share inputs are not perfectly consistent; state your convention (retained worked example explains).

### L10.4 — CAPM

*OCS · p. 1*

> 3. CAPM (capital asset pricing model): the expected risk premium on each investment is proportional to its beta
> 
> $$r=\beta(r_m-r_f)+r_f$$
> 
> Risk premium: the return in excess of the risk-free rate of return that an investment is expected to yield.

**L10.4.1** **Identify** $r_f,r_m,\beta$; subtract market risk premium, multiply by beta, add risk-free rate.

**L10.4.2** **Distinguish** required return from offered expected return; CAPM compensates systematic, not all standalone risk.

### L10.5 — Beta and security classification

*OCS · p. 2*

> $\beta$, market risk of a stock, captures the way a stock reacts to market movements. For a given stock $\beta$, if the market index changes by 1%, the stock price will change by $\beta\%$
> 
> $$\beta_i=\frac{\sigma_{im}}{\sigma_m^2}=\frac{covariance\ between\ stock\ and\ market}{variance\ of\ market}$$
> 
> Ex3: Security C has an expected rate of return of 0.106. It has a beta of 1.1. The risk-free rate is 0.04 and the market expected rate of return is 0.10. Is the security overpriced according to CAPM?

**L10.5.1** **Calculate** required $.04+1.1(.10-.04)=.106$; offered equals required → fairly priced in model.

**L10.5.2** **Classify** offered above required → underpriced; below → overpriced, holding expected future cash flows fixed.

**L10.5.3** **Interpret** beta as estimated sensitivity, not guaranteed point-for-point movement.

### L10.6 — Portfolio mean and variance

*OCS · p. 2*

> 4. Portfolio risk and return
> 
> Measuring risks: variance and standard deviation of asset returns
> 
> $$VAR(r)=E(r_t-\bar r)^2,\qquad SD(r)=\sqrt{VAR(r)}$$
> 
> Suppose a portfolio consists of q stock A and (1-q) stock B (q is the weight of A in the portfolio 0 < q < 1)
> 
> $$E(p)=qE(A)+(1-q)E(B)$$
> $$VAR(p)=q^2VAR(A)+(1-q)^2VAR(B)+2q(1-q)COV(A,B)$$
> where $COV(A,B)=\rho_{A,B}\times SD(A)\times SD(B)$

**L10.6.1** **Calculate** mean as weighted average. Convert SD to variance by squaring; convert correlation to covariance $\rho\sigma_A\sigma_B$.

**L10.6.2** **Assemble** weighted variance terms plus cross term; take square root after summing to get SD.

**L10.6.3** **Check** weights sum to one, correlation within [−1,1], variance nonnegative.

### L10.7 — N-asset portfolio

*OCS · p. 2*

> In the case of N assets,
> 
> $$E(p)=\sum_{i=1}^N q_i E(i)$$
> $$VAR(p)=\sum_{i=1}^N q_i^2VAR(i)+2\sum_{i\ne j}q_iq_jCOV(i,j)$$

**L10.7.1** **Correct application (supplemental):** If summing all ordered pairs $i\ne j$, omit factor 2; if summing unique pairs $i<j$, retain 2. Printed expression otherwise double-counts.

**L10.7.2** **Calculate** $w^\top\Sigma w$ or own variance terms plus unique covariance pairs; check it reduces to two-asset equation.

## Extended notes and worked problems (retained)

> [!info] Lecture card
> Source: [L10 PDF - Stock.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L10%20PDF%20-%20Stock.pdf). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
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
