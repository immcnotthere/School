---
type: problem
parent: "[[ECON 131]]"
course: "ECON 131"
domain: econ
problem_set: 6
question: 2
date: 2026-12-03
status: untested
mastery: 0
lecture_match: verified
lectures: ["[[ECON 131 Lecture 14 - Option Pricing]]","[[ECON 131 Lecture 13 - Options]]"]
prereqs: ["[[ECON 131 Lecture 7 - Bonds and the term structure]]","[[ECON 131 Lecture 2 - Exchange Rates]]","[[Present Value and Future Value]]"]
tags: [econ131, homework, practice]
---
# ECON 131 PS6 Q2 - Currency call replicating portfolio

[[ECON 131 - Problem Set Lecture Map|All problem sets]] · [Source in School repository](https://github.com/immcnotthere/School/blob/main/ECON131/files/homework/ECON131%20Problem%20Set%2006%20-%20Options%20and%20currency%20hedging%20(transcription).md)

> [!info] Lecture alignment
> Primary: [[ECON 131 Lecture 14 - Option Pricing]], [[ECON 131 Lecture 13 - Options]]
> Supporting: [[ECON 131 Lecture 7 - Bonds and the term structure]], [[ECON 131 Lecture 2 - Exchange Rates]]
> Evidence: Lecture 14 §2 one-month £100 currency call example; Lecture 13 §5 replication. PS6 p. 1.

## Question (source-based restatement)
Spot $1.25/€; one-month outcomes $1.20/€ and $1.30/€; USD rate 0.4% monthly and EUR 0.3%; strike $1.25/€. Develop replicating portfolio.

## Skills and prerequisites
Two-state payoff, delta, foreign deposit, domestic borrowing.
[[Present Value and Future Value]]

## Closed-book attempt
- [ ] Identify the target and givens without notes.
- [ ] Select the method and justify each step.
- [ ] Complete the algebra or explanation; check units/signs.
- [ ] Compare against the key only after attempting.

> [!tip]- Method / formula (study aid)
> $$C_u=.05,\ C_d=0,\quad \Delta_T=\frac{.05-0}{1.30-1.20}=.5$$
> $$x_0=\frac{\Delta_T}{1+r_f}=\frac{.5}{1.003},\quad L_0=\frac{.5(1.20)}{1.004}$$
> Buy and deposit x_0 euros today; borrow L_0 dollars. Future euro balance .5, future USD debt .60. Check both states.

> [!check]- Answer / source distinction
> Added solution per €1 notional (not official): deposit €0.498504, borrow $0.597610. Expiry payoffs 0 and .05 USD. Initial net cost ≈ $0.02552. Foreign currency earns interest; do not deposit full €0.50 today.

> [!question]- Transfer drill (new, not official)
> Change strike to $1.27/€, solve delta and loan.

> [!tip]- Plain-words walkthrough
> 1. **Call payoff:** at \$1.30 you buy at 1.25, so it pays \$0.05. At \$1.20 you don't exercise: \$0.
> 2. **Euros needed at month end:** $\Delta=(0.05-0)/(1.30-1.20)=0.5$.
> 3. **Deposit today:** it earns 0.3%, so $0.5/1.003=€0.498504$.
> 4. **Borrow today:** at \$1.20 your €0.5 is worth \$0.60 but the call pays 0, so you must owe \$0.60: $0.60/1.004=\$0.597610$.
> 5. **Check:** $0.65-0.60=0.05$ and $0.60-0.60=0$.
> 6. **Value (not asked):** $0.498504\times1.25-0.597610=\$0.025521$ per euro.
>
> **Mistakes:** depositing €0.5 today; swapping the two rates; borrowing \$0.60 today (that is what you repay).

## Recall log
| Date/time | Attempt | Result | Confusion / next review |
|---|---|---|---|

No mastery or recall recorded until actual work is demonstrated.
