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

## OCS → study units (source-first)

> [!info] Source status
> Original handout: [L13 PDF - Options.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L13%20PDF%20-%20Options.pdf). Quotations transcribe readable source wording; line wrapping, LaTeX and table formatting are normalized. Diagrams and screenshots remain in the original PDF. Bold numbered actions are supplemental study material, not official solutions. Previous notes and worked problems are retained below.

### L13.1 — Option contract and exercise style

*OCS · p. 1*

> 1. Option: a contract that gives its owner the right to buy or sell assets at a specified exercise (or strike) price on or before a specified maturity date. A call option gives its owner the option to buy an asset and a put option gives its owner the option to sell an asset.
> 
> European option: exercised only at maturity. American option: exercised prior to or at maturity.

**L13.1.1** **Identify** underlying, strike $K$, expiry $T$, call/put, long/short, quantity.

**L13.1.2** **Write** long terminal payoff $C_T=\max(S_T-K,0)$, $P_T=\max(K-S_T,0)$; short position negates payoff.

**L13.1.3** **Distinguish** payoff from profit (premium and financing), European from American exercise timing.

### L13.2 — Put-call parity

*OCS · p. 1*

> 2. Put-call parity: value of call + present value of exercise price = value of put + share price

**L13.2.1** **Memorize** $C_0+PV(K)=P_0+S_0$ for matched European options and non-dividend-paying stock under frictionless assumptions.

**L13.2.2** **Derive** both portfolios yield $\max(S_T,K)$ at maturity; rearrange to solve unknown; verify equality.

**L13.2.3** **Arbitrage** if violated under assumptions: buy cheaper replicating side, sell dearer.

### L13.3 — Combining options

*OCS · p. 1*

> 3. Combining options
> 
> Suppose that you sell a six-month call option on stock Y with an exercise price of \$200 and buy a six-month put option on Y with an exercise price of \$50. Draw a position diagram showing the payoffs when the options expire.

**L13.3.1** **Extract** short call $K_c=200$, long put $K_p=50$, expiry six months, unknown payoff as function of terminal $S_T$.

**L13.3.2** **Write** signed components $-\max(S_T-200,0)+\max(50-S_T,0)$. Split at strikes $S_T<50$, $50\le S_T\le200$, $S_T>200$.

**L13.3.3** **Evaluate** segments $50-S_T$, 0, $200-S_T$ respectively. Plot terminal price on x and combined payoff on y; check continuity at strikes. No premium → payoff, not profit.

### L13.4 — Factors affecting option values

*OCS · p. 1*

> 4. Factors that affect option values:
> Share price
> Exercise price
> Time to expiration
> Price volatility
> Risk-free rate

**L13.4.1** **Identify** five inputs. Higher underlying price favors calls, higher strike favors puts; higher volatility generally increases vanilla option value, all else equal.

**L13.4.2** **Qualify** time/rate effects by assumptions, exercise style and dividends.

### L13.5 — Binomial method 1: replication

*OCS · p. 1*

> 5. Two ways to calculate the value of an option in a binomial model:
> Method 1: Find the combination of stock and loan that replicates an investment in the option
> 
> $$\delta=\frac{spread\ of\ possible\ option\ prices}{spread\ of\ possible\ share\ prices}$$

**L13.5.1** **Construct** two equations with unknown stock holding $\Delta$ and current bank deposit $B$: $\Delta S_u+B(1+r)=V_u$, $\Delta S_d+B(1+r)=V_d$.

**L13.5.2** **Subtract** to obtain $\Delta=(V_u-V_d)/(S_u-S_d)$; substitute to obtain $B=(V_d-\Delta S_d)/(1+r)$.

**L13.5.3** **Price** $V_0=\Delta S_0+B$. B<0 borrow, B>0 deposit; verify both maturity cash flows.

### L13.6 — Binomial method 2: risk-neutral valuation

*OCS · p. 1*

> Method 2: Calculate the expected future value of the option in the hypothetical risk-neutral world and discount it at the risk-free interest rate
> 
> $$p=\frac{interest\ rate-downside\ change}{upside\ change-downside\ change}$$
> $$value\ of\ optoin=\frac{expected\ value\ of\ option\ (as\ a\ function\ of\ p)}{1+interest\ rate}$$

**L13.6.1** **Compute** net changes $u=S_u/S_0-1,d=S_d/S_0-1$; $p=(r-d)/(u-d)$. With gross factors use $(1+r-D)/(U-D)$.

**L13.6.2** **Weight** state payoffs: $pV_u+(1-p)V_d$; discount by $1+r$. Check $0\le p\le1$.

**L13.6.3** **Distinguish** pricing probability from actual probability; cross-check replication.

### L13.7 — One-period call and put example

*OCS · p. 1*

> Example:
> 
> Assume there is a stock whose current price is \$50. The stock price one year from now can be either \$40 or \$60. The annual risk-free rate is 5.25%. We are interested to price a call/put option which expires in a year with a strike price of \$50.

**L13.7.1** **Extract** $S_0=50,S_u=60,S_d=40,K=50,r=.0525$; call payoffs $(10,0)$; put $(0,10)$.

**L13.7.2** **Apply** $p=(.0525+.2)/.4=.63125$; $C_0=10p/1.0525\approx5.99762$, $P_0=10(1-p)/1.0525\approx3.50356$.

**L13.7.3** **Verify** $C_0+50/1.0525=P_0+50$; solve both by replication too.

## Extended notes and worked problems (retained)

> [!info] Lecture card
> Source: [L13 PDF - Options.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L13%20PDF%20-%20Options.pdf). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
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
