---
course: ECON131
status: enriched-draft
date: 2026-12-09
nodes: [L2.5, L1.2.1, L7.4, L13.1, L7.5]
mastery: unverified
---
# Batch 04 — FX returns, MNCs, bonds and options

Source audit: exact sections of L01, L02, L07 and L13 Markdown lecture transcriptions inspected on main. Original PDFs/slides not independently inspected. Graph prerequisites are proposed, not instructor-certified. Supplemental examples and gates are not observed student performance.

## L2.5 — Percentage change and inverse quotes
Source: [L02, L2.5](../../files/lectures/L02%20MD%20-%20Exchange%20Rates.md#l25--percentage-change-and-inverse-quotes).
- A01–04: FX percentage change measures proportional movement in the price of the denominator currency; inverse quote measures the other currency's movement. Purpose: quantify appreciation/depreciation without confusing reciprocal returns. Recognize old/new rates or a request to reverse currency perspective.
- A05–08: Direct prerequisites L2.3, L2.4. S0, S1 in identical units A/B; g and h dimensionless decimal returns on B and A respectively. Positive rates, same dates, no bid/ask spread.
- A09–10: g=(S1-S0)/S0=S1/S0-1. Inverting both rates gives h=(1/S1)/(1/S0)-1=S0/S1-1=1/(1+g)-1=-g/(1+g).
- A11: S1=S0(1+g); S0=S1/(1+g); g=-h/(1+h). Gross factors multiply to one.
- A12–13: Source example USD/GBP 2→2.5: GBP gains 25%; inverse GBP/USD .5→.4: USD loses 20%. Check 1.25*.8=1. Opposite signs, unequal magnitudes except zero.
- A14 transfer: USD loses 20% against EUR; EUR gains 25% against USD. If initial USD/EUR=1.2, final=1.5. Check 1/1.5 divided by 1/1.2=.8.
- A15: Do not negate the percentage to reverse the quote; divide by old rather than new rate; distinguish decimal and percent.
- A16: Cold recall: derive inverse return and recover the original quote from a new quote and return.
- Assessment: L02 worked example verified; formal homework/final crosswalk pending.

## L1.2.1 — Multinational corporations
Source: [L01, L1.2.1](../../files/lectures/L01%20MD%20-%20Globalization%20and%20Multinationals.md#l121--multinational-corporations).
- A01–04: Multinational corporation (MNC): firm with a home-country parent and operating subsidiaries, branches or affiliates abroad. Purpose: identify firms whose operations span national jurisdictions, motivating international financing and risk management. Recognize a parent plus foreign operating presence, not merely foreign customers.
- A05: No direct graph prerequisites.
- A06–11: No numerical variables, units, equation, derivation or algebraic manipulation required for this classification. A08: use lecture's organizational definition; do not infer ownership thresholds or legal control rules absent from source.
- A12–13: Identify parent location, then foreign operating entities. Supplemental example: US parent operating a German subsidiary qualifies; a US seller shipping to Germany without foreign operations does not qualify on that fact alone. Foreign operations can generate currency exposures, but exposure depends on actual cash flows.
- A14 transfer: A Canadian parent operates a branch in Japan and sells only to Japanese customers there. Is it an MNC? Yes, foreign operating branch suffices under lecture definition. A domestic firm buying imported inputs alone is not established as an MNC.
- A15: Do not equate importing/exporting with foreign operating presence; do not require subsidiaries in multiple foreign countries.
- A16: Cold recall: define MNC, distinguish parent from branch, give one positive and one insufficient example.
- Assessment: lecture recognition only; formal assessment mapping pending.

## L7.4 — Bond cash flows and discount factors
Source: [L07, L7.4, OCS p.1](../../files/lectures/L07%20MD%20-%20Bonds%20and%20the%20term%20structure.md#l74--bond-cash-flows-and-discount-factors).
- A01–04: Bond promises principal and possibly periodic coupons; face value F is principal due at maturity; discount factor DF is present value per unit of future cash. Purpose: construct dated cash flows before pricing. Recognize face value, coupon rate, frequency, maturity and discount rate.
- A05–08: Direct prerequisite L7.3. F and coupon c in currency; k stated annual coupon decimal; m payments/year; n number of payments; t period index; r_t effective per-period spot rate for maturity t; DF_t dimensionless. Regular coupon dates, valuation at coupon date, no default in promised-flow calculation, consistent rate/time units.
- A09–10: c=Fk/m by annual coupon convention; CF_t=c for t<n and CF_n=c+F. DF_t=(1+r_t)^(-t) follows from compounding one present unit to maturity and solving for the amount yielding one future unit. PV_t=CF_t*DF_t.
- A11: k=mc/F; r_t=DF_t^(-1/t)-1 for t>0; n=m*years for regular periods. If using annual effective spot rates, exponent is years instead.
- A12–13: Supplemental F=1000, k=.06, m=2, maturity 1 year: c=30, flows 30 and 1030. With flat effective half-year rate .02, DF1=1/1.02=.980392, DF2=1/1.02^2=.961169. Discount factors reflect market rates, not coupon rates.
- A14 transfer: F=500, zero coupon, 2 years, annual effective spot .05: flows 0,500; DF2=1/1.05^2=.907029; PV of final flow=453.51.
- A15: Do not omit principal, add it at every date, divide effective annual rates by frequency, or use coupon rate as discount rate automatically.
- A16: Cold recall: construct a semiannual timeline and derive DF from FV; distinguish coupon rate, spot rate and yield.
- Assessment: L07 pricing example is a verified downstream application; formal PS crosswalk pending.

## L13.1 — Option contract and exercise style
Source: [L13, L13.1, OCS p.1](../../files/lectures/L13%20MD%20-%20Options.md#l131--option-contract-and-exercise-style).
- A01–04: Call gives holder right to buy; put gives right to sell at strike K. European exercise only at expiry; American exercise up to and including expiry. Long owns right, short owes performance if exercised. Purpose: identify contract and write signed terminal payoff. Recognize strike, maturity, buy/sell right and position side.
- A05–08: No direct graph prerequisites. S_T and K currency per underlying unit; T time; Q units covered; premium p0 currency/unit; r effective rate to expiry. Vanilla contracts, terminal exercise decision, no transaction costs. American terminal payoff conditional on position still outstanding; early exercise cash flows require separate treatment.
- A09–10: Long call C_T=max(S_T-K,0), long put P_T=max(K-S_T,0): exercise only if intrinsic gain positive, otherwise lapse. Short payoff is negative of corresponding long payoff; multiply by Q for total. Terminal profit for long = Q*(payoff-p0*(1+r)) if premium financed to T; short is opposite under same rate.
- A11: Call exercise when S_T>K; put when S_T<K; both zero at equality. Break-even long call K+p0*(1+r), long put K-p0*(1+r) if feasible. These are profit, not exercise thresholds.
- A12–13: Supplemental K=100, S_T=120, Q=2: long call 40, short call -40, both puts zero. At S_T=80 long put 40, short put -40, both calls zero. If call premium 3/unit and r=.05, long call terminal profit at 120 is 33.70. European/American distinction concerns timing, not geography.
- A14 transfer: Short put K=50, Q=10, S_T=42, premium 2/unit, ignore financing: payoff -80, profit -60. Holder exercises; writer must buy if physically settled.
- A15: Do not confuse buying a put with selling a call, strike with premium, payoff with profit, or exercise with break-even.
- A16: Cold recall: write four signed payoffs and classify exercise style; explain why a profitable exercise can still yield a net loss.
- Assessment: L13.3 source exercise verified as downstream application; PS6 position diagram candidate pending formal crosswalk.

## L7.5 — Bond price
Source: [L07, L7.5, OCS p.1](../../files/lectures/L07%20MD%20-%20Bonds%20and%20the%20term%20structure.md#l75--bond-price).
- A01–04: Bond price P is present value of promised dated cash flows discounted at appropriate market rates. Purpose: value known cash flows rather than solve yield. Recognize known coupon, face, maturity and discount rate with unknown price.
- A05–08: Direct prerequisite L7.4. P,F,c currency; n payment periods; r effective rate per period; DF_t dimensionless. Flat rate for annuity shortcut, regular end-period payments, valuation on coupon date, no default adjustment unless embodied in appropriate discounting.
- A09–10: P=sum(CF_t*DF_t). Flat r gives P=c*sum((1+r)^(-t),t=1..n)+F*(1+r)^(-n). Multiplying geometric sum by 1+r and subtracting yields annuity factor A=(1-(1+r)^(-n))/r. Thus P=c*A+F*(1+r)^(-n). At r=0 use limit P=nc+F.
- A11: c=(P-F*(1+r)^(-n))/A; P-F=(c-rF)*A. With positive gross factor A>0, coupon above market periodic rate implies premium; equal implies par. Unknown yield is L7.6, not a direct algebraic inversion in general.
- A12–13: Source example F=1000, c=70, n=10, r=.05: A=7.7217349, principal PV=613.9133, P=1154.4347. Premium reflects coupon exceeding market rate. Check direct sum agrees.
- A14 transfer: F=1000, annual coupon 4%, semiannual payments, 1 year, stated annual market rate 6% compounded semiannually: c=20, r=.03, n=2; P=20/1.03+1020/1.03^2=980.8653, below par. At r=0 price=1040.
- A15: Do not discount principal twice, use annual rate with semiannual periods, or apply flat-rate shortcut to a nonflat spot curve. Coupon rate is not yield.
- A16: Cold recall: derive annuity factor, price a two-period bond, and predict premium/discount before arithmetic.
- Assessment: L07 source example verified; formal homework/final links pending.

## Batch checks
Five unique next-queue IDs, direct prerequisites match plan. Source examples distinguished from supplemental examples; numerical checks use reciprocal gross factors, dated discounting and direct cash-flow sums. L7.4 isolates cash-flow construction; L7.5 isolates valuation. L13.1 isolates contract and payoff, leaving combinations and pricing to later nodes. Original PDF comparison, formal assessment crosswalk, concept reconciliation and final graph/formula audit pending. No student mastery evidence.
