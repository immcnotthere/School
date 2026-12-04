---
type: problem
parent: "[[ECON 131]]"
course: "ECON 131"
domain: econ
problem_set: 6
question: 3
date: 2026-12-03
status: untested
mastery: 0
lecture_match: verified
lectures: ["[[ECON 131 Lecture 15 - Risk Hedging and Swap]]"]
prereqs: ["[[ECON 131 Lecture 3 - Interest Rate Parity]]","[[ECON 131 Lecture 13 - Options]]","[[ECON 131 Lecture 14 - Option Pricing]]","[[ECON 131 Lecture 7 - Bonds and the term structure]]","[[Transaction Exchange Risk]]","[[Spot vs Forward Contract]]","[[Present Value and Future Value]]"]
tags: [econ131, homework, practice]
---
# ECON 131 PS6 Q3 - Currency option hedge versus forward hedge

[[ECON 131 - Problem Set Lecture Map|All problem sets]] · [Source in School repository](https://github.com/immcnotthere/School/blob/main/ECON131/files/homework/ECON131%20Problem%20Set%2006%20-%20Options%20and%20currency%20hedging%20(transcription).md)

> [!info] Lecture alignment
> Primary: [[ECON 131 Lecture 15 - Risk Hedging and Swap]]
> Supporting: [[ECON 131 Lecture 3 - Interest Rate Parity]], [[ECON 131 Lecture 13 - Options]], [[ECON 131 Lecture 14 - Option Pricing]], [[ECON 131 Lecture 7 - Bonds and the term structure]]
> Evidence: Lecture 15 §1 Orloge importer example; L3 §6 forward hedge. PS6 p. 1.

## Question (source-based restatement)
British client owes €1.6m in 91 days; GBP rate 4.5% p.a.; strike £0.68/€; call premium £1.65 per €100, put £2.40 per €100; forward £0.66/€. (a) Risk? (b) Premium cost? (c) Max pound cost at day 91? (d) Indifference spot rate?

## Skills and prerequisites
Payable exposure, call premium, maximum cost, ex-post indifference.
[[Transaction Exchange Risk]] · [[Spot vs Forward Contract]] · [[Present Value and Future Value]]

## Closed-book attempt
- [ ] Identify the target and givens without notes.
- [ ] Select the method and justify each step.
- [ ] Complete the algebra or explanation; check units/signs.
- [ ] Compare against the key only after attempting.

> [!tip]- Method / formula (study aid)
> $$P_0=1{,}600{,}000(1.65/100)=26400$$
> $$P_T=P_0(1+.045(91/360))$$
> $$C_{\rm option}(S_T)=1{,}600{,}000\min(S_T,.68)+P_T$$
> $$C_{\rm forward}=1{,}600{,}000(.66)$$
> For indifference set costs equal on the nonexercise branch; check resulting spot is below strike.

> [!check]- Answer / source distinction
> Added solution (not official): euro appreciation raises GBP cost; buy euro calls; premium £26,400 today. Using simple ACT/360 per earlier course convention, premium at maturity £26,700.30, max cost £1,114,700.30; break-even £0.643312/€. Day-count assumption: PS6 does not specify; ACT/365 gives slightly different results.

> [!question]- Transfer drill (new, not official)
> If strike is £0.64 and forward £0.66, decide whether indifference exists after the premium.

## Recall log
| Date/time | Attempt | Result | Confusion / next review |
|---|---|---|---|

No mastery or recall recorded until actual work is demonstrated.
