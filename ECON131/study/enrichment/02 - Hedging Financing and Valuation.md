---
course: ECON131
status: enriched-draft
date: 2026-12-09
nodes: [L15.3, L8.2, L9.4, L4.6, L10.2]
mastery: unverified
---
# Batch 02 — Hedging, financing and valuation

Source audit: exact OCS lecture-text sections inspected on main; original PDFs not independently inspected. Derivations and drills are supplemental. No observed student performance evaluated in this batch. Assessment links below are candidates pending P4 verification.

## L15.3 — Importer: Orloge
Source: [L15.3, OCS p.1](../../files/lectures/L15%20MD%20-%20Risk%20Hedging%20and%20Swap.md). Source specifies CHF750,000 payable, 90 days, spot .7142, forward .7114 USD/CHF, USD annual rate 3.75%, CHF 5.33%, calls at .70/.72 with premiums .0255/.0155 USD/CHF.
- A01–04: Importer call hedge buys the right to acquire foreign currency at a strike; caps domestic payment while retaining favorable FX movements. Recognize foreign-currency payable and premium paid today.
- A05–08: Direct prerequisite L15.1; rate matching L3.2 supplemental. N foreign units; S_T, K, F, c domestic/foreign; i_d domestic period rate. Assume matching maturity/notional, premium paid upfront, simple ACT/360 as in study unit, no transaction costs.
- A09–10: Unhedged cost N*S_T minus call payoff N*max(S_T-K,0), plus financed premium N*c*(1+i_d), gives C=N*[min(S_T,K)+c*(1+i_d)]. Ceiling N*[K+c*(1+i_d)]. Forward cost N*F.
- A11: On nonexercise branch solve S*=F-c*(1+i_d); valid only if S*<=K. On exercise branch cost constant; compare ceiling directly to forward. If ceiling below forward, option dominates at settlement under assumptions.
- A12–13: i_d=.0375*90/360=.009375. Forward $533,550. Strike .70 ceiling $544,304.30, break-even .68566094; strike .72 ceiling $551,733.98, break-even .69575469. Both break-evens below respective strikes. Below threshold call hedge cheaper than forward; above, forward cheaper. Check at S_T=.80: exercise either call, cost equals ceiling. Spot today is not terminal spot.
- A14 transfer: N=1000, K=.80, c=.02, i_d=.01, F=.81; calculate ceiling, threshold and cost at S_T=.75. Answers $820.20, .7898, $770.20.
- A15: Do not use put for payable; do not add today's premium directly to terminal cost or confuse cents with dollars. CHF rate is not the domestic premium financing rate.
- A16: Cold recall: derive piecewise hedged cost and forward comparison from payoff, then explain strike/premium tradeoff.
- Assessment candidate: PS6 importer hedge; verify exact question in P4.

## L8.2 — All-in-cost (AIC)
Source: [L8.2, OCS p.1](../../files/lectures/L08%20MD%20-%20Debt%20financing.md). Intel five-year bond, price 995.18 per 1000 face, coupon 5.125%, fees .275%.
- A01–04: AIC is issuer's internal rate of return on net proceeds versus promised debt service; compares true financing costs including issue fees. Recognize coupon, issue price, fees and maturity.
- A05–08: Direct prerequisites L7.5, L7.6. Face M, gross price P, net proceeds P_net, coupon C in dollars per bond; n periods, a effective rate per period. Assume annual coupons, fees on face (basis not explicit in quoted question; follows study unit), no other costs.
- A09–10: P_net=P-fee; C=M*coupon rate; P_net=sum(C/(1+a)^t,t=1..n)+M/(1+a)^n. Derive by equating proceeds with PV of outflows.
- A11: Solve a numerically (monotone decreasing PV for positive cash flows and a>-1); for zero coupon a=(M/P_net)^(1/n)-1. Fees lower proceeds and raise AIC.
- A12–13: P_net=995.18-2.75=992.43, C=51.25, n=5. Bisection gives a=.05301307; substitution gives 992.43. Cost 5.3013% annual, not coupon rate; aggregate issuance scale cancels if proportional.
- A14: One-year face 1000, coupon 50, gross proceeds 990, fee 10: a=1050/980-1=7.142857%. Check 1050/1.07142857=980.
- A15: Do not subtract fees from coupon or use gross price in AIC; specify fee basis and coupon frequency before solving.
- A16: Cold recall: construct issuer cash-flow timeline and explain why AIC exceeds gross-proceeds YTM when fees positive.
- Assessment: lecture Intel example verified; homework/final crosswalk pending.

## L9.4 — Default probability
Source: [L9.4 and L9.2–3, OCS p.1](../../files/lectures/L09%20MD%20-%20Debt%20crises.md). Handout asks Peru default probability after stripping collateral; retained study unit attributes survival model to PS4 key, not independently verified here.
- A01–04: Model-implied annual conditional default probability p is probability of default in a year given survival to its start; infer from risky cash-flow price after removing safe collateral. Recognize sovereign spread, collateral and spot curve.
- A05–08: Direct prerequisite L9.3. P_s risky price, CF_t risky promised coupon dollars, s_t annual spot rate, t years, p dimensionless. Assume constant conditional p, zero recovery on risky flows, risk-free discounting of survival-weighted payments, collateral remains safe. Pricing-implied p need not equal physical frequency.
- A09–10: Survival to t=(1-p)^t by multiplying conditional survival. P_s=sum(CF_t*(1-p)^t/(1+s_t)^t). Strip safe flows first; use actual time t even when first risky coupon is year 2.
- A11: Solve p in [0,1] numerically; PV decreases with p. For one risky payment p=1-(P_s*(1+s_t)^t/CF_t)^(1/t). If price outside feasible range, assumptions/data fail.
- A12–13: P_s=92-100/1.065^10-7/1.035=31.964111. CF_t=7 for t=2..10; spot rates .041,.0465,.0505,.0555,.0585,.0605,.0625,.0635,.065. Bisection yields p=.06344353, substitution returns 31.964111. Rounded 6.34% agrees with retained notes. One-period yield shortcut is not exact for this curve.
- A14: One-year risky payment 110, spot .10, price 90: p=1-90*1.10/110=.10. Two-year survival at same conditional p=.81; cumulative default=.19.
- A15: Do not discount collateral by survival, treat spread as p, or equate annual conditional p with cumulative default. Recovery/risk premia can change inference.
- A16: Cold recall: write stripped-price equation, explain exponent and identify assumptions.
- Assessment candidate: PS4 default probability; verify official key and question numbering in P4.

## L4.6 — Relative purchasing power parity (PPP)
Source: [L4.6](../../files/lectures/L04%20MD%20-%20Purchasing%20Power%20Parity.md). OCS explicitly gives exact and approximate exchange-rate change.
- A01–04: Relative PPP predicts nominal exchange-rate change offsetting inflation differential; purpose compare purchasing power across dates. Recognize two inflation rates and initial currency quote.
- A05–08: Direct prerequisites L4.2, L4.4, L2.5. S domestic/foreign, pi_d and pi_f inflation in numerator and denominator currencies, s=S_1/S_0-1. Same horizon; positive price levels; constant real exchange rate, not necessarily absolute PPP at level.
- A09–10: Holding S*P_f/P_d constant gives S_1/S_0=(1+pi_d)/(1+pi_f); subtract 1 to get s=(pi_d-pi_f)/(1+pi_f), approximately pi_d-pi_f for small inflation.
- A11: S_1=S_0*(1+pi_d)/(1+pi_f); pi_d=(1+s)*(1+pi_f)-1. Invert quote by reciprocal, not simply negating exact percent change.
- A12–13: S_0=1.20 USD/EUR, pi_US=.06, pi_EU=.02; s=.04/1.02=.03921569, S_1=1.24705882. USD weakens. Check S_1*1.02/1.06=1.20. Approximation 4% differs from exact 3.9216%.
- A14: L4.8 handout weights imply US inflation .6*.10+.4*(-.20)=-.02; Japan .4*.10+.6*(-.20)=-.08. At 100 JPY/USD, predicted 100*.92/.98=93.87755 JPY/USD.
- A15: Numerator inflation belongs to numerator currency, not necessarily user's home country. PPP is a model, not guaranteed short-run FX forecast.
- A16: Cold recall: derive exact relative PPP from constant real exchange rate; explain when approximation is acceptable.
- Assessment: L4.8 Q2 verified in same lecture; other links pending.

## L10.2 — Discounted cash flows (DCF)
Source: [L10.2, OCS p.1](../../files/lectures/L10%20MD%20-%20Stock.md). Handout gives finite dividend/resale formula and constant-growth formula, Pharmecology example.
- A01–04: DCF values equity as PV of expected future cash flows; Gordon model is perpetual constant dividend growth special case. Recognize dividends, resale price, required return, growth.
- A05–08: Direct prerequisite L7.3. P_0,P_n,D_t dollars/share; r,g effective rates per period; n periods. Assume consistent nominal or real units, constant r, and for Gordon positive dividends, perpetual growth with r>g and 1+g>0.
- A09–10: P_0=sum(D_t/(1+r)^t)+P_n/(1+r)^n. For perpetual dividends D_t=D_1*(1+g)^(t-1), geometric ratio (1+g)/(1+r); summing gives D_1/(r-g). Resale price represents later cash flows, not an extra payment in perpetual model.
- A11: r=g+D_1/P_0; g=r-D_1/P_0; if given D_0, D_1=D_0*(1+g).
- A12–13: Pharmecology D_1=1.35, r=.095, g=.0275: P_0=1.35/.0675=$20. Check 20*.0675=1.35. Higher r lowers price holding D_1,g fixed.
- A14: D_0=2, g=.04, r=.12 gives D_1=2.08 and P_0=$26. Finite one-year dividend 3 and resale 107 at 10% gives $100.
- A15: Do not grow D_1 twice, use r<=g in Gordon, mix real and nominal rates, or add resale price to infinite dividends.
- A16: Cold recall: derive Gordon from geometric series and state convergence condition; distinguish D_0 from D_1.
- Assessment: lecture Pharmecology example verified; remaining crosswalk pending.

## Open audit items
Independent PDF transcription checks, PS4 key attribution, fee basis confirmation and assessment crosswalk remain pending. Graph and original sources unchanged. All five records are authored drafts, not mastery events.
