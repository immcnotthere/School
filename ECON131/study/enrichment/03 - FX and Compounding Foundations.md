---
course: ECON131
status: enriched-draft
date: 2026-12-09
nodes: [L2.1, L2.3, L7.1, L2.4, L7.2]
mastery: unverified
---
# Batch 03 — FX and compounding foundations

Source audit: L02 class-note excerpts and L07 handout transcription on main inspected. Original PDFs not independently inspected. Examples and gates are supplemental unless explicitly identified as source examples. No student performance observed. Assessment links are candidates pending P4.

## L2.1 — FX market structure
Source: [L02, L2.1](../../files/lectures/L02%20MD%20-%20Exchange%20Rates.md#l21--fx-market-structure).
- A01–04: Foreign exchange (FX/FOREX) market exchanges currencies; over-the-counter (OTC) means trading through counterparties/dealer networks rather than a single centralized exchange. Purpose: facilitate payments, hedging, investment and policy. Recognize descriptions of dispersed interbank dealing, continuous global trading, homogeneous currency units and competitive margins.
- A05: No direct graph prerequisites.
- A06–11: Not applicable to this qualitative classification; no required numerical variables, units, equation, derivation or algebraic manipulation. Assumptions (A08): distinguish market organization from regulation; OTC does not imply unregulated, and continuous global trading does not imply every venue is open 24/7.
- A12–13: Identify participant, motive and venue. Source identifies large banks as wholesale dealers, central banks as policy participants, multinational firms as commercial users and hedge funds as speculative investors. Example: a firm buying euros to pay a supplier through a bank is a commercial FX user trading through a dealer; the bank intermediates. Homogeneous units encourage price competition, but service, credit and relationships can differentiate dealers.
- A14 transfer: A monetary authority sells its own currency to influence its value; an investment fund buys foreign currency expecting appreciation. Classify motives. Answer: policy intervention versus investment/speculation.
- A15: Do not equate OTC with illegal/unregulated, or classify every currency buyer as a speculator. Source's turnover magnitude is qualitative here, not a verified current statistic.
- A16: Cold recall: define OTC, contrast centralized exchange, name four participants and their motives; explain why margins may be low.
- Assessment: lecture recognition; no specific homework link verified.

## L2.3 — Exchange rates and direct/indirect quotes
Source: [L02, L2.3](../../files/lectures/L02%20MD%20-%20Exchange%20Rates.md#l23--exchange-rates-and-directindirect-quotes).
- A01–04: Exchange rate is the price of one currency in another. Direct quote is domestic units per foreign unit; indirect is foreign per domestic. Purpose: convert cash amounts without reversing the price. Recognize a currency pair or a payment in a different currency.
- A05–08: Direct prerequisite L2.1. S_A/B has units A/B, Q_A and Q_B are currency amounts. Specify domestic perspective, same quote time, positive rates and ignore bid/ask for reciprocal identities.
- A09–10: Q_A=S_A/B*Q_B; dividing by Q_B defines the quote. Rearranging Q_B=Q_A/S_A/B shows S_B/A=1/S_A/B. Units cancel to target currency.
- A11: Solve S_A/B=Q_A/Q_B for nonzero Q_B; invert only when switching quote orientation.
- A12–13: Source example: UK payer needs EUR1000 at GBP0.9/EUR: multiply to GBP900. Reciprocal is EUR1.111111/GBP; dividing EUR1000 by this gives GBP900. Source's separate EUR2/GBP illustration is not the reciprocal; do not combine inconsistent quotes. Yen/yuan labels also mixed in source; use explicit ISO codes.
- A14 transfer: US resident has USD240 at USD1.20/EUR. Find EUR amount and indirect quote. Answer EUR200; EUR0.833333/USD.
- A15: Do not infer direct/indirect from pair alone without home perspective; do not multiply when input currency is already numerator. Check units and reciprocal product=1.
- A16: Cold recall: write both conversion directions, define direct quote for a UK resident, and invert a fresh quote.
- Assessment candidate: PS1 FX conversions and triangular arbitrage.

## L7.1 — Compound interest
Source: [L07, L7.1, OCS p.1](../../files/lectures/L07%20MD%20-%20Bonds%20and%20the%20term%20structure.md#l71--compound-interest).
- A01–04: Compound interest applies each period's return to accumulated principal and retained interest. Purpose: calculate cumulative return over sequential periods. Recognize reinvested interest or successive rates.
- A05–08: Direct prerequisite L3.2. B_t balance in currency, r_t effective rate for period t (decimal), n number of periods, R cumulative dimensionless return. No intermediate deposits/withdrawals, interest retained, positive gross factors.
- A09–10: B_t=B_(t-1)*(1+r_t). Repeated substitution gives B_n=B_0*product(1+r_t); R=B_n/B_0-1=product(1+r_t)-1. Constant r gives R=(1+r)^n-1.
- A11: Constant equivalent period rate r=(1+R)^(1/n)-1; unknown final rate r_n=(1+R)/product(previous gross factors)-1.
- A12–13: Source study check: two periods at 5%: 100→105→110.25, R=10.25%. Extra .25 is interest on interest. Do not sum rates except as an approximation.
- A14 transfer: 20% gain then 20% loss: 100*1.2*.8=96, R=-4%. To restore 100 from 96 requires 100/96-1=4.1667%.
- A15: Distinguish gross factor from net return; apply each rate once; do not treat nominal annual rates as period rates without conversion.
- A16: Cold recall: derive product from balance recurrence; explain why equal opposite percentage moves do not cancel.
- Assessment candidate: L07 bond exercises and PS3 discounting prerequisites.

## L2.4 — Appreciation, depreciation, devaluation and trade
Source: [L02, L2.4](../../files/lectures/L02%20MD%20-%20Exchange%20Rates.md#l24--appreciation-depreciation-devaluation-and-trade).
- A01–04: Appreciation/depreciation are increases/decreases in relative currency value; revaluation/devaluation are official upward/downward changes in a fixed parity. Purpose: classify exchange movements and trace price effects. Recognize old/new quote and whether market movement or official parity change.
- A05–08: Direct prerequisite L2.3. S_D/F domestic per foreign; P_D domestic export price, P_F foreign import price, both currency per good. Hold producer-currency prices fixed, ignore tariffs, fees and incomplete pass-through. Managed floating intervention need not be an official parity change.
- A09–10: Foreign export price=P_D/S_D/F; domestic import price=P_F*S_D/F, by unit cancellation. Rising S_D/F means foreign currency buys more domestic currency: domestic depreciation (or official devaluation if parity changed). Falling S reverses effects.
- A11: Solve S=P_D/foreign export price or S=domestic import price/P_F for positive prices.
- A12–13: Source shirt example: local price 100, quote rises from 4 to 5 local units/USD; foreign price falls from USD25 to USD20. A USD10 import rises from 40 to 50 local units. Source mixes China and yen; treat local currency generically rather than asserting a historical rate.
- A14 transfer: Domestic/foreign quote falls 2→1.6; export costs 80 domestic, import costs 10 foreign. Answer: domestic appreciates; foreign export price 40→50; domestic import price 20→16. If official fixed parity change, revaluation.
- A15: Quote increase is not necessarily domestic appreciation; identify denominator. Cheaper exports do not guarantee higher export volumes or improved trade balance; elasticities, timing and pass-through matter.
- A16: Cold recall: classify both directions under floating and fixed regimes; derive both trade price equations.
- Assessment candidate: L02 trade examples; formal crosswalk pending.

## L7.2 — Nominal versus effective interest
Source: [L07, L7.2, OCS p.1](../../files/lectures/L07%20MD%20-%20Bonds%20and%20the%20term%20structure.md#l72--nominal-versus-effective-interest).
- A01–04: Nominal/stated annual rate i_1yr is an annualized periodic rate; effective annual rate r_1yr is actual compounded annual growth. Purpose: compare financing returns and match discount periods. Recognize annual stated/effective wording and compounding frequency.
- A05–08: Direct prerequisite L7.1; L3.2 already covers rate matching. n positive integer periods/year, j=i_1yr stated annual decimal, q effective periodic decimal, R=r_1yr effective annual decimal. Equal periodic rates, reinvestment, positive gross factors; nominal here is not nominal versus inflation-adjusted real.
- A09–10: q=j/n by stated-rate convention; applying L7.1 over n periods gives R=(1+j/n)^n-1.
- A11: q=(1+R)^(1/n)-1; j=n*((1+R)^(1/n)-1). Never divide an effective annual rate by n to obtain exact periodic rate.
- A12–13: Supplemental example: stated 12% compounded monthly gives q=.01, R=1.01^12-1=.12682503 (12.6825%); 100 grows to 112.6825. Source retained example: effective annual 1% gives six-month q=sqrt(1.01)-1≈.00498756 (0.498756%); squaring gross factor returns 1.01.
- A14 transfer: Effective annual 21%, semiannual compounding: q=10%, stated annual j=20%. Check 1.10^2=1.21. Compare stated 20% compounded annually: effective 20%.
- A15: Do not use 21%/2 for effective annual input, confuse n periods/year with total periods, or mix percentage points and decimals.
- A16: Cold recall: derive forward and inverse conversions and identify which rate is appropriate for a six-month cash flow.
- Assessment candidate: L07 exercises 1 and 4; PS3 prerequisite; verify formal links in P4.

## Batch checks
Five unique IDs, all next in queue; direct prerequisites match active plan. Numerical examples checked by arithmetic and inverse substitution. L7.1/L7.2 intentionally isolate cumulative return and rate-convention conversion rather than duplicate L3.2 or L7.3. L02 source ambiguities flagged; original PDF comparison and assessment crosswalk remain pending. All recognition, execution, transfer and delayed recall gates are proposed, not passed.
