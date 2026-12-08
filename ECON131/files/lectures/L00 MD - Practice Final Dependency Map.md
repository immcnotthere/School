---
type: index
course: ECON 131
status: draft
tags: [econ131, final-review, dependencies]
source: "[[ECON131 Final - practice exam]]"
date: 2026-12-08
---
# ECON 131 — Practice Final Dependency Map

Companion to [[L00 MD - Problem Set Lecture Map]] and [course prerequisite graph](../../study/validation/dependency-graph.json). This is a pedagogical mapping of the practice final, not a professor-issued blueprint for the actual final. Primary lecture allocations sum to 100; supporting dependencies are not double counted.

## Coverage
| Lecture | Primary points | Role |
|---|---:|---|
| [[L02 MD - Exchange Rates]] | 0 | FX quotes, appreciation and depreciation |
| [[L03 MD - Interest Rate Parity]] | 3 | CIP; forward hedging |
| [[L04 MD - Purchasing Power Parity]] | 3 | Relative PPP |
| [[L07 MD - Bonds and the term structure]] | 0 | Rate matching, PV/FV, cash-flow valuation |
| [[L08 MD - Debt financing]] | 10 | AIC and borrowing |
| [[L09 MD - Debt crises]] | 3 | Default-adjusted consol |
| [[L10 MD - Stock]] | 3 | Stock valuation |
| [[L13 MD - Options]] | 6 | Option contract, payoff and pricing foundations |
| [[L14 MD - Option Pricing]] | 28 | Two-period stock options |
| [[L15 MD - Risk Hedging and Swap]] | 44 | Option hedges and swaps |
| Total | 100 | L13–15 directly cover 78 points |

L1, L5, L11, L12 are not directly assessed by this practice paper. OMIT LECTURE 6. Absence from the practice paper does not prove exclusion from the actual exam.

## Master dependencies
- L2.3 → L2.4 → L2.5 → L3.1 → L3.3 (CIP; also L3.2).
- L2.5 + L4.2 + L4.4 → L4.6 (relative PPP).
- L3.2 → L7.1 → L7.2 → L7.3 → L7.4 → L7.5 → L7.6 → L8.2 (AIC).
- L7.5 + L9.4 → survival-weighted perpetuity.
- L7.3 → L10.2 (stock DCF).
- L13.1 → L13.4 (option value factors).
- L13.1 + L3.2 → L13.5 / L13.6 → L14.1 → L14.2 (two-period option valuation and delta).
- L2.3 + L13.1 → L14.3; L3.6 + L14.3 → L15.1 → L15.3 (importer hedge); L7.3 supports maturity cost comparison.
- L15.4 → L15.5 (interest swap); L15.4 + L8.4 → L15.6; L15.6 + L8.2 → L15.7 (comparative borrowing advantage).

## Assessment-to-node links
| Question | Points | Dependencies / execution |
|---|---:|---|
| I.1 | 3 | L13.1, L14.3 — identify strike rather than premium |
| I.2 | 3 | L13.1 → L13.4 — comparative statics of call value |
| I.3 | 3 | L2.3, L2.5, L3.1, L3.2 → L3.3 — derive implied spot, compare with actual, determine valuation gap |
| I.4 | 3 | L2.5, L4.2, L4.4 → L4.6 — direction and magnitude of relative PPP |
| I.5 | 3 | L7.3 → L10.2 — discount dividend plus resale price |
| I.6 | 3 | L7.5 + L9.4 — expected survival-weighted coupons, infinite geometric series |
| I.7 | 3 | L15.4 → L15.5 — fixed/floating swap |
| I.8 | 3 | L15.4 → L15.6 — access to financing markets via swaps |
| II.1 | 5 | L2.3–4 → L3.6 → L15.1 — payable exposure |
| II.2 | 5 | L13.1 → L14.3 → L15.3 — long call and quoted premium |
| II.3 | 8 | L7.3 + L15.3 — maturity-value premium and maximum purchase cost |
| II.4 | 10 | L3.1 + II.2 + II.3 — equate forward and option costs; check exercise branch |
| III.1 | 12 | L7.2 + L13.5–6 → L14.1–2 — terminal payoffs and backward induction |
| III.2 | 8 | L13.5 → L14.2 — delta conditional on each intermediate stock price |
| III.3 | 8 | L13.5 + III.2 — reverse replication, stock from options and bank deposit |
| IV.1 | 5 | L7.5–6 → L8.2 — annual coupon AIC equation |
| IV.2 | 5 | L7.2 + L8.2 — semiannual coupon AIC equation, consistent rate convention |
| IV.3 | 5 | L8.2 → L15.7 — absolute and comparative borrowing advantage |
| IV.4 | 5 | L15.6 + IV.3 → L15.7 — allocate issuance currencies, then swap if needed |

## Atomic recall gates by lecture
### L2 — Exchange Rates
- [ ] L2.3: Interpret a quoted exchange rate's numerator and denominator.
- [ ] L2.4: Identify which currency appreciates and who benefits or loses.
- [ ] L2.5: Calculate a percentage FX change and distinguish inverse quotes.
### L3 — Interest Rate Parity
- [ ] L3.1: Define spot versus forward.
- [ ] L3.2: Match rate and horizon.
- [ ] L3.3: Derive CIP from equal covered returns; isolate the implied spot and determine undervaluation/overvaluation.
- [ ] L3.6: Identify payable versus receivable and compute forward-hedged domestic cash flow.
### L4 — Purchasing Power Parity
- [ ] L4.2–4: Relate price levels, inflation and purchasing power.
- [ ] L4.6: Derive relative PPP, with quotation orientation explicit.
### L7 — Bonds and the Term Structure
- [ ] L7.1: Compound interest.
- [ ] L7.2: Convert effective annual rate to the rate per period; distinguish nominal and effective rates.
- [ ] L7.3: Translate PV and FV to the comparison date.
- [ ] L7.4: Construct dated coupon and principal cash flows.
- [ ] L7.5: Value bonds and perpetuities.
- [ ] L7.6: Write a yield equation.
### L8 — Debt Financing
- [ ] L8.2: Compute net proceeds after fees.
- [ ] L8.2: Write annual and semiannual coupon AIC equations.
- [ ] L8.4: Interpret denomination and currency mismatch.
### L9 — Debt Crises
- [ ] L9.4: Distinguish conditional default probability d from survival through t, (1-d)^t.
- [ ] L9.4 + L7.5: Derive P = C(1-d)/(r+d), assuming constant default probability, no recovery and coupons paid conditional on survival.
### L10 — Stock
- [ ] L10.2: Identify dividend and resale cash flows and discount both.
### L13 — Options
- [ ] L13.1: Define strike, premium, long/short, call/put and maturity.
- [ ] L13.1: Construct terminal payoff functions; distinguish payoff from current option price.
- [ ] L13.4: Explain directional price and strike effects.
- [ ] L13.5: Construct state-matching linear equations and solve delta and risk-free balance.
- [ ] L13.6: Derive risk-neutral probability and price by discounting expected payoff.
- [ ] L13.7: Price a one-period option.
### L14 — Option Pricing
- [ ] L14.1: Recall both equivalent one-period pricing methods.
- [ ] L14.2: Construct a two-period recombining stock tree.
- [ ] L14.2: Find terminal payoffs.
- [ ] L14.2: Price each intermediate node, then the root.
- [ ] L14.2: Find conditional delta at each intermediate node.
- [ ] L14.2: Invert a replicating portfolio to express one share as options and risk-free lending.
- [ ] L14.3: Identify the underlying currency in an FX option.
### L15 — Risk Hedging and Swap
- [ ] L15.1: Identify currency exposure and choose the hedge direction.
- [ ] L15.3: Convert quoted premium units to total premium.
- [ ] L15.3: Carry premium forward to maturity.
- [ ] L15.3: Construct maximum cost and full piecewise hedged cost.
- [ ] L15.3: Equate forward and option costs and verify branch feasibility.
- [ ] L15.4–6: Distinguish interest-rate and currency swaps.
- [ ] L15.7: Compare absolute borrowing costs.
- [ ] L15.7: Compare relative cost disadvantages/advantages across currencies.
- [ ] L15.7: Allocate issuance according to comparative advantage.

## Equation anchors
- CIP for domestic currency per foreign unit: 1+i_d = (F/S)(1+i_f).
- Relative PPP for domestic per foreign: proportional change in S ≈ domestic inflation minus foreign inflation.
- Stock PV: (D_1+P_1)/(1+r).
- Consol with default: C(1-d)/(r+d).
- Importer option hedge: M_0=(Q/100)c for premium quoted per 100 foreign units; M_T=M_0(1+rT/365) under simple interest; H_option=Q min(S_T,K)+M_T; H_forward=QF. If F−M_T/Q < K and in the feasible spot domain, intersection S*=F−M_T/Q.
- Effective semiannual rate: R=(1+r_annual)^(1/2), where R is gross growth factor.
- Terminal call payoff: max(S_T−K,0).
- At a binomial node: delta=(V_u−V_d)/(S_u−S_d), B=(V_d−delta S_d)/R, V=delta S+B.
- Risk-neutral: p=(R−d)/(u−d), V=(pV_u+(1−p)V_d)/R (u,d gross multipliers).
- Reverse replication if delta ≠ 0: S=(V−B)/delta, i.e. 1/delta calls and −B/delta risk-free balance.
- AIC: net proceeds = sum of coupons discounted at periodic AIC plus discounted principal; specify annualization convention.

## Current study triage (2026-12-08)
- Part I: 21/24 with scaffolding; CIP remedial answered correctly. Independent recall still needs checking.
- Part II: core conceptual mechanisms demonstrated; maximum cost initially omitted QK; arithmetic intentionally deferred.
- Part III: current focus. Rate conversion → stock tree → terminal payoffs → intermediate values → root → conditional delta → reverse replication.
- Part IV: next focus. Annual/semiannual AIC and comparative borrowing advantage.
- Cold recall after the above: L3, L4, L7, L9, L10.

Source: practice final and key in ../exams; lecture IDs and headings from current lecture notes. Edges and point attribution are proposed instructional mapping, not official assessment metadata.
