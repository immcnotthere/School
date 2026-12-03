---
type: lecture
parent: "[[ECON 131]]"
domain: econ
course: "ECON 131"
lecture: 13
lecturer: "Chenyue Hu"
status: draft
mastery: 0
prereqs: ["[[ECON 131 Lecture 7 - Bonds and the term structure]]"]
tags: [econ131, lecture, final-review]
---
# ECON 131 Lecture 13 - Options

> [!info] Lecture card
> Source: [ECON131 Lecture 13 - Options.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/ECON131%20Lecture%2013%20-%20Options.pdf). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
> This is a source-aligned study guide, not verbatim student notes. Worked derivations, explanatory commentary and transfer drills are added; official key status is explicitly labeled. Recall boxes are not evidence of prior mastery.


> [!abstract] The organizing idea
> An option replaces an obligation with a choice. Its terminal payoff depends on the future price. A position diagram describes the payoff; a pricing model determines what that payoff is worth today. These are distinct problems.

## 1. Contract vocabulary and terminal payoff

| Object | Meaning |
|---|---|
| Underlying | Asset whose price determines the option payoff |
| Strike K | Contractual purchase/sale price |
| Premium | Price paid today for the option; not strike |
| Maturity T | Time contract expires |
| Long | Buyer of option; owns exercise right |
| Short | Seller/writer; bears corresponding obligation |
| European | Exercisable only at maturity |
| American | Exercisable on or before maturity |

$$C_T=\max(S_T-K,0),\qquad P_T=\max(K-S_T,0).$$
Short option payoff is negative of the corresponding long payoff. The holder never exercises at an unfavorable price. Payoff excludes the premium; net profit includes premium and, if relevant, financing. A strike does not represent money paid today.

## 2. Put-call parity

For European call and put with same strike/maturity and non-dividend-paying stock:
$$C_0+\frac{K}{1+r}=P_0+S_0.$$
Here r covers the maturity period. At expiration both sides produce $\max(S_T,K)$: call plus cash K gives max(S,K), and stock plus put gives max(S,K). Equal future payoffs imply equal present prices under no-arbitrage.

> [!question]- What if one side is more expensive?
> Under ideal assumptions, buy cheap replicating side and sell expensive side. The cash flows offset at maturity.

## 3. Combining options — signed piecewise functions

Handout example: sell six-month call at strike 200 and buy six-month put at strike 50. Total options-only payoff:
$$Y=-\max(S_T-200,0)+\max(50-S_T,0)$$
$$Y=\begin{cases}50-S_T&S_T<50\\0&50\le S_T\le200\\200-S_T&S_T>200.\end{cases}$$
The class discussion of a collar can include stock; then add $S_T$ to Y and obtain 50, $S_T$, 200 across the three regions. Do not silently add the stock when the question specifies only options.

### PS6 Q1 — Long high-strike put, short low-strike put

Buy six-month put on stock Y, strike $150; sell six-month put on Y, strike $50. Draw position diagram of payoffs at expiration.

**Method:** write each signed payoff separately, identify every kink (strike), and evaluate the three price intervals.

> [!example]- Worked solution
> $$Y_1=\max(150-S_T,0),\qquad Y_2=-\max(50-S_T,0).$$
> | Region | Long put 150 | Short put 50 | Combined |
> |---|---|---|---|
> | $0\le S_T<50$ | $150-S_T$ | $S_T-50$ | 100 |
> | $50\le S_T<150$ | $150-S_T$ | 0 | $150-S_T$ |
> | $S_T\ge150$ | 0 | 0 | 0 |
> $$Y=Y_1+Y_2=\begin{cases}100&0\le S_T\le50\\150-S_T&50<S_T<150\\0&S_T\ge150.\end{cases}$$
> | Terminal stock | 0 | 25 | 50 | 100 | 150 | 200 |
> |---|---:|---:|---:|---:|---:|---:|
> | Long put | 150 | 125 | 100 | 50 | 0 | 0 |
> | Short put | −50 | −25 | 0 | 0 | 0 | 0 |
> | Combined | 100 | 100 | 100 | 50 | 0 | 0 |
>
> Plot terminal stock price horizontally and combined payoff vertically. Connect (0,100)→(50,100)→(150,0)→(200,0) and extend horizontally right. This is a bear put spread. No premiums supplied; graph is payoff, not profit.

~~~text
Payoff ($)
 100 |────────●
     |         ╲
  50 |          ╲
     |           ╲
   0 +------------●───────────────> S_T
     0       50   150
~~~

> [!question]- Transfer: reverse both positions
> Negate every payoff: −100 below 50, $S_T-150$ between 50 and 150, zero above 150. Draw the graph independently.

## 4. Factors affecting option value

Under standard European no-dividend model, other factors fixed:
| Input increases | Call | Put | Mechanism |
|---|---|---|---|
| Underlying price | Up | Down | Changes attractiveness of exercise |
| Strike | Down | Up | More costly call purchase / better put sale |
| Volatility | Up | Up | Convex payoff; downside limited for holder |
| Risk-free rate | Up | Down | Present value of strike declines |
| Time to expiration | Often up | Often up, not unconditional | More time for favorable moves; discounting/dividends can complicate European cases |

For American options, a longer exercise window cannot reduce value if the original exercise opportunity is preserved. Volatility is not direction: dispersion increases convex option payoff opportunity.

## 5. One-step binomial valuation

Handout and spoken example: stock today $50, in one year either $40 or $60, K=$50, risk-free 5.25% (transcript has inconsistent 5.2%/5.25%, use 5.25% for the matching numerical example).
Call payoff: up 10, down 0; put payoff: up 0, down 10.

### Method 1 — Replication

Let Δ shares and B dollars deposited today (negative B means loan). State-by-state:
$$\Delta S_u+B(1+r)=C_u,\qquad \Delta S_d+B(1+r)=C_d.$$
Subtract to eliminate B:
$$\Delta=\frac{C_u-C_d}{S_u-S_d},\qquad B=\frac{C_d-\Delta S_d}{1+r}.$$
Then $C_0=\Delta S_0+B$. This is a two-equation linear system, not a forecast.

> [!example]- Call
> Δ=10/20=.5; B=(0−.5(40))/1.0525=−19.00238. Buy half share, borrow $19.00238 today.
> Maturity debt = $20. Up: .5(60)−20=10; down: .5(40)−20=0.
> Cost today =25−19.00238=$5.99762.

> [!example]- Put
> Δ=(0−10)/20=−.5. B=(10−(−.5)(40))/1.0525=28.50356. Short half share, deposit $28.50356; maturity deposit $30. Up: −30+30=0; down: −20+30=10. Price today=−25+28.50356=$3.50356.

### Method 2 — Risk-neutral valuation

Hypothetical pricing probability p makes expected stock growth equal to risk-free rate, not the investor's real-world forecast. With simple percentage changes u and d:
$$r=pu+(1-p)d,\quad p=\frac{r-d}{u-d}.$$
With gross factors U,D, use $p=(1+r-D)/(U-D)$.
$$V_0=\frac{pV_u+(1-p)V_d}{1+r}.$$

> [!example]- Same call and put
> u=.20, d=−.20, p=(.0525+.20)/.40=.63125.
> $$C_0=\frac{.63125(10)}{1.0525}=5.99762,\qquad P_0=\frac{.36875(10)}{1.0525}=3.50356.$$
> Check parity: $C_0+50/1.0525=P_0+50$. Both methods agree because they price the same state-dependent cash flows. The spoken transcript's inconsistent probability digits are corrected here.

### Recall gate
- [ ] Define option, strike, premium, maturity, long/short.
- [ ] Draw each signed payoff and combine by region.
- [ ] Derive replication equations from matching cash flows.
- [ ] Distinguish risk-neutral p from real-world frequency.
- [ ] Check using both methods and parity.

Next: [[ECON 131 Lecture 14 - Option Pricing]] extends the tree through multiple periods and replaces stock with an interest-bearing foreign currency. More detailed legacy guide: [Lecture 13 study module](https://github.com/immcnotthere/School/blob/main/ECON131/study/lecture-13-options.md).
> [!note] My notes
> 
