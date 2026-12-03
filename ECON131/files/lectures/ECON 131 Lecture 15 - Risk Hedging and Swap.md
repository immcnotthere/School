---
type: lecture
parent: "[[ECON 131]]"
domain: econ
course: "ECON 131"
lecture: 15
lecturer: "Chenyue Hu"
status: draft
mastery: 0
prereqs: ["[[ECON 131 Lecture 3 - Interest Rate Parity]]","[[ECON 131 Lecture 14 - Option Pricing]]"]
tags: [econ131, lecture, final-review]
---
# ECON 131 Lecture 15 - Risk Hedging and Swap

> [!info] Lecture card
> Source: [ECON131 Lecture 15 - Risk hedging and swap (transcription).md](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/ECON131%20Lecture%2015%20-%20Risk%20hedging%20and%20swap%20(transcription).md). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
> This is a source-aligned study guide, not verbatim student notes. Worked derivations, explanatory commentary and transfer drills are added; official key status is explicitly labeled. Recall boxes are not evidence of prior mastery.


> [!abstract] The organizing idea
> A forward fixes an exchange price and removes favorable as well as unfavorable movements. An option fixes a worst-case transaction price while preserving favorable movements, in exchange for a premium. Swaps exchange sequences of future payments to reshape exposures.

## 1. Hedging transaction exchange risks with options

First classify the underlying exposure (see [[ECON 131 Lecture 3 - Interest Rate Parity]]):

| Business exposure | Adverse movement in home/foreign quote | Offset |
|---|---|---|
| Foreign payable | Foreign currency appreciation | Buy foreign call |
| Foreign receivable | Foreign currency depreciation | Buy foreign put |

A payable's total maturity cost is the amount bought times the lesser of spot or strike, plus financed premium. A receivable's total maturity proceeds are the amount sold times the greater of spot or strike, less maturity-valued premium.

$$C_T^{payable}=N\min(S_T,K)+P_0(1+i_d),$$
$$R_T^{receivable}=N\max(S_T,K)-P_0(1+i_d).$$
Premium P0 is a cash payment today; i_d is the domestic financing/opportunity rate over the period. Compare both alternatives at the same date.

### Handout example A — Pfimerc exporter

US pharmaceutical exporter receives £500,000 in 170 days. Spot 158.34 cents/£; forward 158.05 cents/£; USD rate .20% p.a.; GBP .40% p.a.; option strike 158 cents/£, call 5.00 cents/£, put 4.81 cents/£.

> [!example]- Work (ACT/360 simple-interest convention used for illustration)
> Receive GBP later → exposed to GBP depreciation → buy put. P0=$500000(.0481)=24050$; maturity premium=$24050(1+.002(170/360))=24072.71$.
> Minimum receipt = $500000(1.58)-24072.71=\$765927.29$.
> Forward receipt = $500000(1.5805)=\$790250$.
> To match forward with option, favorable GBP price must exceed strike:
> $$S^*=(790250+24072.71)/500000=1.6286454\ \$/£.$$
> Above this spot, option produces larger net receipt; below it, forward produces larger receipt.

### Handout example B — Orloge importer

US watch importer owes CHF750,000 in 90 days. Spot 71.42 cents/CHF, forward 71.14 cents/CHF, USD rate 3.75% p.a., CHF rate 5.33% p.a. Quotes in US cents/CHF:

| Strike | Call premium | Put premium |
|---:|---:|---:|
| 70 | 2.55 | 1.42 |
| 72 | 1.55 | 2.40 |

> [!example]- Work (ACT/360)
> Importer buys CHF calls. The 70-cent strike is a tighter ceiling but costs more premium.
> | Strategy | Premium today | Maximum USD maturity cost |
> |---|---:|---:|
> | Forward at .7114 | 0 | $533,550 |
> | Call at .70 | $19,125 | $544,304.30 |
> | Call at .72 | $11,625 | $551,733.98 |
> Call costs use premium times 1+.0375(90/360).
> Break-even spot versus forward: .7114−.0255(1.009375)=.68566094 for 70 strike; .7114−.0155(1.009375)=.69575469 for 72 strike. Both are below respective strikes. Options beat forward ex post only at sufficiently favorable spots.

### PS6 Q3 — Option hedge versus forward hedge

British client scheduled to pay €1,600,000 in 91 days; can borrow/lend pounds 4.5% p.a. Strike £0.68/€; options per €100 cost £1.65 calls, £2.40 puts; forward £0.66/€.
(a) Nature of transaction risk? (b) Option cost? (c) Maximum pound cost at maturity? (d) Ex-post spot making client indifferent between option and forward?

| Symbol | Meaning | Value |
|---|---|---:|
| N | euro liability | €1,600,000 |
| K | ceiling on exercise exchange rate | £.68/€ |
| F | fixed forward exchange rate | £.66/€ |
| c | call premium per euro | £.0165/€ |
| i_d | 91-day pound interest | .045(91/360) |

> [!example]- Part (a): classify exposure
> Client owes euros and will pay in pounds to obtain them. Euro appreciation (GBP/EUR quote rising) increases pound cost; pound depreciation is the corresponding adverse movement. Buy a euro call to cap the purchase rate.

> [!example]- Part (b): premium today
> Contract premium quote is per 100 euros, not per euro:
> $$P_0=\frac{1600000}{100}(1.65)=£26400.$$
> The put would hedge a receivable, not this payable.

> [!example]- Part (c): maximum pound cost after 91 days
> With ACT/360 simple annualization, $i_d=.045(91/360)=.011375$.
> $$P_T=26400(1.011375)=£26700.30.$$
> If euro becomes dearer than £.68, exercise call: pay £1,088,000 for euros.
> $$C_{\max}=1600000(.68)+26700.30=£1114700.30.$$
> If euro is cheaper than strike, buy at spot; hence this is indeed the ceiling. If course uses ACT/365, use that day count consistently instead; PS6 does not specify it.

> [!example]- Part (d): indifference at maturity
> Forward cost = $1600000(.66)=£1056000$.
> Option cost = $1600000\min(S_T,.68)+26700.30$.
> Since max option cost exceeds forward, equality must occur in the nonexercise branch:
> $$1600000S_T+26700.30=1056000,$$
> $$S^*=.66-\frac{26700.30}{1600000}=.6433123125\ £/€.$$
> Check .643312<.68, so the assumed branch is valid. If spot falls below break-even, option is cheaper ex post; if above, forward is cheaper.
>
> | Future spot | Option decision | Option total | Forward total |
> |---:|---|---:|---:|
> | .60 | Buy market | £986,700.30 | £1,056,000 |
> | .6433123 | Buy market | ≈£1,056,000 | £1,056,000 |
> | .66 | Buy market | £1,082,700.30 | £1,056,000 |
> | .68 | Indifferent exercise/spot | £1,114,700.30 | £1,056,000 |
> | .75 | Exercise | £1,114,700.30 | £1,056,000 |
> No official answer key supplied. These are independently calculated using the day-count convention from PS2.

> [!question]- Transfer: how do you know whether a break-even exists at all?
> For a payable, if forward cost exceeds maximum option cost, the option is cheaper at every spot; if equal, all exercise-region spots are indifference points. If forward cost lies below financed premium, no nonnegative spot solves equality. Otherwise solve on nonexercise branch and check domain. Do not assume every strike and premium generate a unique break-even.

## 2–4. Swaps

A swap is an agreement between counterparties to exchange a sequence of cash flows.

| Type | What is exchanged | Economic function |
|---|---|---|
| Interest-rate swap | Fixed-rate versus floating-rate interest streams, usually on notional | Change interest-rate exposure without refinancing underlying debt |
| Currency swap | Payment streams in different currencies, often principal exchanges too | Change effective denomination and match debt service to revenue |
| Credit default swap (next section) | Premium stream versus contingent protection | Transfer specified credit exposure |

### Comparative borrowing advantage — Goodweek and Bridgerock

Handout example: both need equivalent five-year fixed-rate debt, $200m or €100m, spot $2/€. Goodweek has euro cash flows; Bridgerock dollar cash flows. Both issue in a relatively advantageous market and swap into the currency they actually want to service.

| Firm | USD coupon | EUR coupon |
|---|---:|---:|
| Goodweek | 8.5% | 13.5% |
| Bridgerock | 9.5% | 13.75% |
| Difference | 1.00 pp | .25 pp |

USD issue fee 1.875%, EUR issue fee 2.25%. Goodweek has stronger relative advantage in USD; Bridgerock has relative advantage in EUR, even though Goodweek can borrow more cheaply in both.

~~~mermaid
flowchart LR
 D["USD investors"] -->|"USD proceeds"| G["Goodweek"]
 G -->|"USD bond payments"| D
 E["EUR investors"] -->|"EUR proceeds"| B["Bridgerock"]
 B -->|"EUR bond payments"| E
 G <-->|"USD for EUR streams"| K["Bank Carribus"]
 K <-->|"EUR for USD streams"| B
~~~

Source exhibit 21.8: Goodweek net proceeds $196.25m, original USD AIC 8.98%; exchange for €99.83m and service euros at AIC 13.80%. Bridgerock net €97.75m, original EUR AIC 14.41%; exchange for $191.57m and service dollars at AIC 9.60%. Bank intermediates; the loans to outside investors still exist. Compare effective all-in-cost (including fees), not coupon alone (see [[ECON 131 Lecture 8 - Debt financing]]).

## 5. Credit default swap

Handout definition: bilateral insurance contract between protection buyer and protection seller against default on a specified corporate or sovereign bond/loan. Buyer pays premium; seller owes contractual contingent settlement if covered credit event occurs. The swap itself introduces counterparty risk.

### Recall gate
- [ ] Recognize payable versus receivable and choose correct option.
- [ ] Convert premium units, carry forward premium to maturity, compare same-date costs.
- [ ] Derive max cost/min proceeds and ex-post indifference; verify branch.
- [ ] Differentiate interest-rate, currency and credit default swaps.
- [ ] Explain comparative borrowing advantage and AIC rather than coupon.

> [!note] My notes
> 
