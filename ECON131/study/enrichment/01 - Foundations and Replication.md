---
course: ECON131
status: enriched-draft
date: 2026-12-08
nodes: [L3.2, L3.3, L7.3, L13.5, L14.2]
mastery: unverified
---
# Batch 01 — Foundations and replication

Source sections checked against current repository lecture text. Derivations, examples and drills below are instructional additions, not verbatim professor material. All rates must match cash-flow dates. All recall results remain untested until Jacob answers independently.

## L3.2 — Time value and rate matching
Source: [L03, section L3.2](../../files/lectures/L03%20MD%20-%20Interest%20Rate%20Parity.md). Graph prerequisites: none. Supports CIP, PV/FV, AIC and option valuation.
- A01–04: Time value of money means money now can earn a return; rate matching means aligning a rate's period and convention with the cash-flow horizon. Recognize annual rates paired with days, months or subannual steps.
- A05–08: Let annual stated simple rate i_a and period rate i be dimensionless decimals; N is days, Y is the stated day-count basis (360 or 365); m is periods/year; r_a is effective annual rate. Do not assume a simple prorated rate is an effective compound rate. Source uses ACT/360 in its example, not a universal convention.
- A09–10: Simple period i=i_a N/Y. For nominal annual rate j convertible m times, i=j/m. For annual effective r_a, (1+i)^m=1+r_a, hence i=(1+r_a)^(1/m)-1.
- A11: Isolate r_a=(1+i)^m-1. Isolate N=Yi/i_a for nonzero i_a.
- A12–13: 21% annual effective, two half-year periods: sqrt(1.21)-1=10% each. Compounding 1.10 twice gives 1.21, not 1.105 twice. At 5% simple annual and ACT/365, 91 days: i=.05*91/365≈.01246575.
- A14 cold transfer: Convert 44% annual effective into a half-year rate; convert 6% simple annual into a 90-day rate on ACT/360. Answer: 20%; 1.5%.
- A15 error diagnosis: Why is 21%/2 wrong for an effective rate? It ignores compounding. Why is .05*91/365 not a gross factor? Add 1 before multiplying principal.
- A16 delayed recall: Write the simple, nominal and effective formulas and classify a fresh stated rate without notes.

## L3.3 — Covered interest parity (CIP)
Source: [L03, section L3.3](../../files/lectures/L03%20MD%20-%20Interest%20Rate%20Parity.md). Direct prerequisites: L3.1, L3.2; quote orientation from L2.3.
- A01–04: Covered interest parity equates domestic and FX-hedged foreign returns under no arbitrage. Recognize spot, forward and interest rates for two currencies over the same horizon.
- A05–08: S and F are domestic currency per unit foreign; i_d and i_f are period rates. One domestic unit buys 1/S foreign units; the forward fixes terminal conversion. Assume frictionless borrowing/lending, comparable risk and matching dates.
- A09–10: Domestic payoff 1+i_d; foreign covered payoff (1/S)(1+i_f)F. Equality yields 1+i_d=(F/S)(1+i_f). The fundamental equation is equality of covered returns, not a memorized ratio.
- A11: Solve forward F*=S(1+i_d)/(1+i_f); solve spot S*=F(1+i_f)/(1+i_d). Do not compare a theoretical forward to actual spot to classify spot misvaluation. Hold F and rates fixed for the spot comparison.
- A12–13: S=F=$1.30/£, i_d=.01, i_f=.02 gives S*=1.312871. Actual S is below equilibrium: pound undervalued. (S-S*)/S*≈-0.98039%. Equilibrium forward given actual spot instead is 1.287255; that is a different target.
- A14 cold transfer: S=F=$1.50/£, i_d=.04, i_f=.06. Write both returns, solve S*, classify pound and compute percent misvaluation. Answer: S*=1.528846; undervalued 1.88679% relative to implied spot.
- A15 error diagnosis: Observed student error: domestic/foreign factor used to calculate spot instead of foreign/domestic. Diagnose which target (F or S) was isolated; also state currency units.
- A16 delayed recall: Derive CIP from one domestic unit; solve separately for F and S without a formula sheet.

## L7.3 — Present and future value
Source: [L07, section L7.3](../../files/lectures/L07%20MD%20-%20Bonds%20and%20the%20term%20structure.md), OCS p.1. Direct prerequisites: L7.1, L7.2.
- A01–04: Present value is the amount today economically equivalent to a dated future cash flow at a specified discount rate; future value compounds today's balance forward. Recognize dated payments, a required return or a borrowing/lending rate.
- A05–08: PV and FV in same currency, r is effective rate per period, n is number of periods; assume constant r for these equations; match time and rate basis. For varying discount rates use period-specific factors.
- A09–10: FV=PV(1+r)^n follows repeated multiplication; divide by the same factor to obtain PV=FV/(1+r)^n. By additivity, P=sum_t CF_t/(1+r)^t.
- A11: Isolate r=(FV/PV)^(1/n)-1 when PV,FV>0, n>0; isolate n=ln(FV/PV)/ln(1+r) if r≠0.
- A12–13: Stock dividend $5 and resale $115 at year 1, required return 20%: PV=5/1.2+115/1.2=$100. A future resale price is not a bond face value.
- A14 cold transfer: Asset costs $200 at year 2, annual effective rate 10%; compute required deposit now. Answer $165.29. Two cash flows of $10 at year 1 and $110 at year 2 are worth $100 at 10%.
- A15 error diagnosis: Discounting does not mean multiplying by (1-r); compound by (1+r), discount by division. The 1-d factor in default-risk questions represents survival probability, not the discount rate.
- A16 delayed recall: Write FV, PV and multiple dated cash-flow equations; explain why coupon and principal may have different exponents.

## L13.5 — Binomial replication
Source: [L13, section L13.5](../../files/lectures/L13%20MD%20-%20Options.md), OCS p.1. Direct prerequisites: L13.1, L3.2; PV/FV supports discounting.
- A01–04: Replication constructs stock and risk-free balance with identical future payoff to an option in both states. No-arbitrage implies equal prices now. Recognize two possible stock prices and two corresponding option values.
- A05–08: S,S_u,S_d are price per share; V_u,V_d are option values per contract on one share; Delta is shares per option; B is current currency balance; r is rate per step. Assume S_u≠S_d, frictionless trade, same lending/borrowing rate, no intermediate dividends; no-arbitrage requires d<1+r<u for positive stock price.
- A09–10: State equations Delta*S_u+B(1+r)=V_u and Delta*S_d+B(1+r)=V_d. Subtract to eliminate bank balance, Delta=(V_u-V_d)/(S_u-S_d). Substitute to get B_T=V_d-Delta*S_d, B=B_T/(1+r). Initial V=Delta*S+B.
- A11: For Delta≠0, S=V/Delta-B/Delta. Negative B means borrow, positive B means lend. Reverse replication changes the sign of B when moved to the other side and scales by 1/Delta.
- A12–13: S=110, S_u=220, S_d=55, V_u=55, V_d=0, r=.10. Delta=1/3, B_T=-55/3=-18.3333, B=-50/3=-16.6667, V=20. Check up: 220/3-55/3=55; down: 55/3-55/3=0. Stock can be replicated by 3 calls and $50 deposit.
- A14 cold transfer: S=100, S_u=120, S_d=80, V_u=20, V_d=0, r=.05. Find Delta,B_T,B,V. Answer .5,-40,-38.09524,11.90476. Verify both future states.
- A15 error diagnosis: Do not use maturity bank balance as present balance; do not discount the existing stock price again. Option value is not always current intrinsic value. Prior student errors: confusion over bank borrowing and equation sequence.
- A16 delayed recall: Derive from the two state equations and repeat with a put (negative Delta possible).

## L14.2 — Two-period options and delta
Source: [L14, section L14.2](../../files/lectures/L14%20MD%20-%20Option%20Pricing.md), OCS p.1. Direct prerequisite L14.1; L13.5–6 supply both pricing methods; L7.2 supports rate conversion.
- A01–04: Backward induction prices a multi-period option by replacing each branch's terminal payoff with its value at the preceding node. Recognize a stock tree with more than one price move before expiration.
- A05–08: S_0 initial share price, u,d gross move multipliers, K strike, r effective rate per step. For European calls, exercise only at maturity. Assume recombining tree, no dividends and frictionless no-arbitrage pricing. Distinguish continuation values at intermediate nodes from terminal intrinsic values.
- A09–10: S_uu=S_0 u², S_ud=S_0 ud, S_dd=S_0 d²; V_T=max(S_T-K,0). Apply L13.5 state equations independently at each intermediate node, then use those option values at root. Equivalent risk-neutral p=((1+r)-d)/(u-d); V=(pV_u+(1-p)V_d)/(1+r).
- A11: Delta at each node uses its immediate child option and stock values. Invert the local replication equation to express stock in options and bank balances; do not reuse root Delta at a later node.
- A12–13: Practice final: S_0=220,u=2,d=.5,K=165, annual effective .21 so r=.10. Tree 220→440/110→880/220/55; terminal calls 715/55/0. Upper node Delta=1,B_T=-165,B=-150,V=290. Lower node Delta=1/3,B_T=-55/3,B=-50/3,V=20. Root Delta=(290-20)/(440-110)=9/11,B_T=-70,B=-700/11,V=1280/11≈116.36. Lower node reverse replication S=3V+50. Cross-check with p=.4: upper (.4*715+.6*55)/1.1=290; lower (.4*55)/1.1=20; root (.4*290+.6*20)/1.1=116.36.
- A14 cold transfer: S_0=100,u=1.2,d=.8,K=100,r=.05 per step. Construct two-step tree and terminal calls, then price by replication at each node. Answer: tree 100→120/80→144/96/64; calls 44/0/0; upper V=26.190476, lower V=0, root V≈15.589569; root Delta≈.654762. Upper Delta=11/12; lower Delta=0.
- A15 error diagnosis: Do not subtract K at intermediate nodes to value the European call. Root Delta uses V_u and V_d at step one, not final payoffs. Effective annual 21% is 10% per half-year, not 10.5%.
- A16 delayed recall: From a blank page construct the tree, terminal payoffs, three replication tables and reverse replication at one valid node.

## Batch checks
- Source sections read and formulas checked; practice examples cross-checked algebraically.
- Homework references: PS1 Q3 (CIP); PS3 Q1 (PV); PS6 Q2 (replication); practice final I.3, I.5, III.1–3, and PV support for II.3 and IV.1–2.
- No mastery claimed. Remaining immediate-priority nodes: L15.3, L8.2, L9.4, L4.6, L10.2.
