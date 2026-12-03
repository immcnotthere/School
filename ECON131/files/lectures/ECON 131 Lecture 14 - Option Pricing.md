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

> [!info] Lecture card
> Source: [ECON131 Lecture 14 - Option pricing (transcription).md](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/ECON131%20Lecture%2014%20-%20Option%20pricing%20(transcription).md). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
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
