---
type: lecture
parent: "[[ECON 131]]"
domain: econ
course: "ECON 131"
lecture: 14
lecturer: "Chenyue Hu"
status: draft
mastery: 0
prereqs: ["[[ECON 131 Lecture 13 - Options]]","[[ECON 131 Lecture 7 - Bonds and the term structure]]"]
tags: [econ131, lecture, final-review]
---
# ECON 131 Lecture 14 - Option Pricing

## OCS → study units (source-first)

> [!info] Source status
> Original PDF inspected from upload; repository source transcription: [L14 MD Source - Option Pricing.md](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L14%20MD%20Source%20-%20Option%20Pricing.md). Quotations transcribe readable source wording; line wrapping, LaTeX and table formatting are normalized. Diagrams and screenshots remain in the original PDF. Bold numbered actions are supplemental study material, not official solutions. Previous notes and worked problems are retained below.

### L14.1 — Reminder: two pricing methods

*OCS · p. 1*

> Reminder: Two ways to calculate the value of an option:
> Method 1: Find the combination of stock and loan that replicates an investment in the option
> 
> $$\delta=\frac{spread\ of\ possible\ option\ prices}{spread\ of\ possible\ share\ prices}$$
> 
> Method 2: Calculate the expected future value of the option in the hypothetical risk-neutral world and discount it at the risk-free interest rate
> 
> $$p=\frac{interest\ rate-downside\ change}{upside\ change-downside\ change}$$
> $$value\ of\ optoin=\frac{expected\ value\ of\ option\ (as\ a\ function\ of\ p)}{1+interest\ rate}$$

**L14.1.1** **Recall** L13: $\Delta=(V_u-V_d)/(S_u-S_d)$; match both states, find loan/deposit and price today.

**L14.1.2** **Recall** $p=(r-d)/(u-d)$ with net changes; $V_0=(pV_u+(1-p)V_d)/(1+r)$.

### L14.2 — Two-period options and delta

*OCS · p. 1*

> 1. Two-period options
> 
> Example:
> 
> The stock price of Heavy Metal (HM) changes only once a month: either it goes up by 20% or it falls by 16.7%. Its price now is \$40. The interest rate is 1% per month.
> a) Use two methods to price a one-month call option with an exercise price of \$40.
> b) What is the value of a two-month call option with an exercise price of \$40?
> c) What is the option delta of the two-month call over the first one-month period?

**L14.2.1** **Extract** $S_0=40,U=1.2,D=.833,r=.01,K=40$. Multiply each node by up/down factors.

**L14.2.2** **Apply** terminal $\max(S_T-K,0)$; one-month price by replication and risk-neutral $p=(1.01-.833)/(1.2-.833)$.

**L14.2.3** **Work backward** month 2 → each month-1 node → time 0; at each node take probability-weighted continuation value divided by 1.01.

**L14.2.4** **Compute** initial delta $(V_{u,1}-V_{d,1})/(S_{u,1}-S_{d,1})$ using intermediate option values, not month-2 payoffs. Check two-month price $\approx4.013$, delta $\approx.5725$ with rounded down factor.

### L14.3 — Foreign-currency option definitions

*OCS · p. 1*

> 2. A foreign currency call option gives the buyer of the option the right, but not the obligation, to buy a specific amount of foreign currency with domestic currency at an exchange rate stated in the contract. A foreign currency put option gives the buyer of the option the right, but not the obligation, to sell a specific amount of foreign currency for domestic currency at an exchange rate stated in the contract.

**L14.3.1** **Identify** quantity $N$, strike $K$ domestic/foreign, terminal spot, domestic and foreign rates.

**L14.3.2** **Write** domestic-currency payoff: call $N\max(S_T-K,0)$, put $N\max(K-S_T,0)$. Foreign deposit accrues foreign interest.

### L14.4 — Currency call pricing

*OCS · p. 1*

> Example:
> 
> Suppose we want to price a 1-month European call option, which allows us to purchase 100 pounds at a strike price of \$1.52/£. The current spot exchange rate is \$1.5/£, and assume the spot rate will be either \$1.55/£ or \$1.45/£ one month from now. The USD interest rate is .5% per month and the GBP interest rate is 1% per month. What is the value of the option?

**L14.4.1** **Extract** $N=100,K=1.52,S_0=1.50,S_u=1.55,S_d=1.45,r_d=.005,r_f=.01$; payoffs $V_u=3,V_d=0$ USD.

**L14.4.2** **Construct** $x(1+r_f)S_u-L(1+r_d)=V_u$, $x(1+r_f)S_d-L(1+r_d)=V_d$, with foreign deposit $x$ today and USD loan $L$ today.

**L14.4.3** **Subtract** to solve maturity foreign holding $\Delta_T=(3-0)/(.10)=30$ GBP; $x=30/1.01$, $L=30(1.45)/1.005$. Price $xS_0-L\approx1.27087$ USD.

**L14.4.4** **Cross-check** $p=[S_0(1+r_d)/(1+r_f)-S_d]/(S_u-S_d)$; discount weighted payoff at domestic rate. Verify both state cash flows and quantity.

## Extended notes and worked problems (retained)

> [!info] Lecture card
> Source: [L14 MD Source - Option Pricing.md](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L14%20MD%20Source%20-%20Option%20Pricing.md). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
> This is a source-aligned study guide, not verbatim student notes. Worked derivations, explanatory commentary and transfer drills are added; official key status is explicitly labeled. Recall boxes are not evidence of prior mastery.


> [!abstract] The organizing idea
> The one-step pricing problem has two states and two instruments. A two-step tree solves that same problem backward at each node. Currency-option replication changes the underlying holding: foreign money can earn interest before being converted.

## Reminder — two methods

From [[ECON 131 Lecture 13 - Options]]: choose stock units and a loan/deposit to reproduce each future payoff, or compute a hypothetical risk-neutral expected payoff and discount. A two-period model uses backward induction, rather than a single average of all terminal payoffs without regard to intermediate states.

## 1. Two-period options

Handout: Heavy Metal stock $40; each month up 20% or down 16.7%; interest 1% per month. (a) Price one-month call K=$40 by both methods. (b) Price two-month call with same K. (c) Find first-period delta for two-month call.

Use gross U=1.2, D=.833 (the quoted rounded downside); exact inverse 1/1.2 gives very slightly different results. Assume European exercise and no dividends.

~~~mermaid
flowchart LR
 A["40"] --> B["48"]
 A --> C["33.32"]
 B --> D["57.60"]
 B --> E["39.984"]
 C --> E
 C --> F["27.75556"]
~~~

> [!example]- Part (a): one month
> Up payoff 8; down payoff 0.
> $$\Delta=\frac{8}{48-33.32}=.544959,\qquad B=\frac{-.544959(33.32)}{1.01}\approx-17.9783.$$
> Buy Δ shares and borrow the amount −B. Initial cost $40\Delta+B\approx3.8201$.
> Risk-neutral p=$(1.01-.833)/(1.2-.833)=.482289$. Price $p(8)/1.01=3.8201$.

> [!example]- Part (b): two months
> Terminal payoffs: 17.60 at UU; 0 at UD/DU; 0 at DD.
> At up node (month one): $C_u=(p(17.6)+(1-p)0)/1.01≈8.40424$.
> At down node: $C_d=0$.
> At time zero: $C_0=(p(8.40424)+(1-p)0)/1.01≈4.01314$.
> Replication can also be solved at every node with the same two-equation method.

> [!example]- Part (c): first-period delta
> $$\Delta_0=\frac{C_u-C_d}{S_u-S_d}=\frac{8.40424}{48-33.32}=.57250.$$
> The numerator is the option value after one month, not the terminal payoff after two months. The hedge ratio changes at subsequent nodes.

## 2. Foreign-currency options

A call on EUR gives the right to buy euros using domestic currency at the contractual quote. Underlying units must be specified; absent a notional, price per one foreign-currency unit.

Let $S$ be USD per foreign currency, $r_d$ domestic rate, $r_f$ foreign rate, x foreign units deposited now and L domestic loan now.
$$x(1+r_f)S_u-L(1+r_d)=C_u,$$
$$x(1+r_f)S_d-L(1+r_d)=C_d.$$
Subtract to find the terminal foreign balance:
$$\Delta_T=\frac{C_u-C_d}{S_u-S_d},\quad x=\frac{\Delta_T}{1+r_f},\quad L=\frac{\Delta_T S_d-C_d}{1+r_d}.$$
Initial cost $V_0=xS_0-L$. The distinction between Δ_T (future foreign balance) and x (initial foreign deposit) is essential.

**Handout example:** one-month European call on £100, K=$1.52/£, spot $1.50/£, future $1.55 or $1.45, USD rate .5%, GBP rate 1%.

> [!example]- Worked solution
> Up payoff £100×($1.55−$1.52)/£=$3; down payoff 0.
> Δ_T=3/.10=£30. Deposit £30/1.01=£29.70297 today. Borrow $30(1.45)/1.005=$43.28358.
> Up: £30×$1.55/£−$43.50=$3. Down: £30×$1.45/£−$43.50=0.
> $$V_0=29.70297(1.50)-43.28358=\$1.27087.$$

### Risk-neutral currency probability

Because foreign units earn interest, the risk-neutral expected future spot equals the parity forward, not $S_0(1+r_d)$:
$$p=\frac{S_0(1+r_d)/(1+r_f)-S_d}{S_u-S_d},\qquad V_0=\frac{pC_u+(1-p)C_d}{1+r_d}.$$
This is the no-arbitrage foreign-currency version of the stock model.

### PS6 Q2 — Replicate a euro call

Spot $1.25/€, future $1.20 or $1.30/€, USD .4% and EUR .3% monthly, strike $1.25/€. Develop portfolio replicating one-month call.

**Identify what we need to reproduce.** The option only pays when euros become more expensive than the strike. For one euro notional the up payoff is $.05; down payoff zero.

> [!tip]- Plain-words walkthrough
> 1. **Call payoff:** at \$1.30 you buy at 1.25, so it pays \$0.05. At \$1.20 you don't exercise: \$0.
> 2. **Euros needed at month end:** $\Delta=(0.05-0)/(1.30-1.20)=0.5$.
> 3. **Deposit today:** it earns 0.3%, so $0.5/1.003=€0.498504$.
> 4. **Borrow today:** at \$1.20 your €0.5 is worth \$0.60 but the call pays 0, so you must owe \$0.60: $0.60/1.004=\$0.597610$.
> 5. **Check:** $0.65-0.60=0.05$ and $0.60-0.60=0$.
> 6. **Value (not asked):** $0.498504\times1.25-0.597610=\$0.025521$ per euro.
>
> **Mistakes:** depositing €0.5 today; swapping the two rates; borrowing \$0.60 today (that is what you repay).

> [!example]- Worked solution, per €1 notional
> $$1.30(1.003)x-1.004L=.05,\qquad1.20(1.003)x-1.004L=0.$$
> Subtract:
> $$.10(1.003)x=.05\Rightarrow x=.5/1.003=.4985044865\text{ EUR}.$$
> Substitute into down equation:
> $$L=\frac{.5(1.20)}{1.004}=.5976095618\text{ USD}.$$
> Borrow $0.597610; buy and deposit €0.498504. Cost of foreign deposit now is $0.623131. Net cost today $.025521.
>
> | Maturity state | Euro balance converted | USD debt | Net | Call payoff |
> |---|---:|---:|---:|---:|
> | Low: $1.20/€ | .5×1.20=.60 | −.60 | 0 | 0 |
> | High: $1.30/€ | .5×1.30=.65 | −.60 | .05 | .05 |
>
> Both possible cash flows exactly match. No official PS6 key supplied. Scaling to N euros means multiplying every quantity by N.

> [!question]- Transfer: strike $1.27/€
> Up payoff .03, down 0; terminal euro balance .3; deposit .3/1.003≈.299103 EUR; borrow .36/1.004≈.358566 USD. Check both states before calculating initial price.

### Recall gate
- [ ] Draw recombining binomial tree and solve backward.
- [ ] Use intermediate option values for intermediate hedge ratios.
- [ ] Adjust foreign holding for foreign interest, loan for domestic interest.
- [ ] Verify both terminal states and explain why the same payoff has same price.

> [!note] My notes
> 
