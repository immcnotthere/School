# Econ 131 — Lecture 15: Risk hedging and swap
Chenyue Hu. Transcription of uploaded two-page handout, including data from figures; original PDF not included in this commit.

## 1. Hedging transaction exchange risks with options
Page 1 exporter example: Pfimerc, US pharmaceutical exporter, on Oct 1, 2010 has £500,000 receivable due March 19, 2011. Spot 158.34 US cents/£; 170-day forward 158.05 cents/£; USD rate 0.20% p.a.; GBP rate 0.40% p.a.; March options (cents/£): strike 158, call 5.00, put 4.81.

Importer example: Orloge, US Swiss watch importer, owes CHF750,000 on December 15, following Thursday September 16. Spot 71.42 cents/CHF, 90-day forward 71.14 cents/CHF; USD rate 3.75% p.a., CHF rate 5.33% p.a. Importer uses calls on exporter currency.
| Strike (cents/CHF) | Call | Put |
|---|---:|---:|
| 70 | 2.55 | 1.42 |
| 72 | 1.55 | 2.40 |

## 2–4. Swaps
A swap is an agreement between counterparties to exchange a sequence of cash flows. Interest-rate swaps transform fixed-rate debt into floating-rate debt or vice versa. Currency swaps change debt denomination.

Comparative borrowing advantages in matched currency swaps: Goodweek wants approximately $200m and Bridgerock €100m; current exchange rate $2/€. Both seek five-year fixed-rate debt with annual interest.
| Firm | USD interest | EUR interest |
|---|---:|---:|
| Goodweek | 8.5% | 13.5% |
| Bridgerock | 9.5% | 13.75% |

USD issuance fee 1.875%; EUR fee 2.25%. Goodweek has positive euro cash flows, Bridgerock positive dollar cash flows. Bank Carribus intermediates.

Page 2 Exhibit 21.8, intermediated currency swap (diagram summarized):
- A: Goodweek issues $200m bonds at 8.5% coupon; after fees AIC 8.98%.
- B: Goodweek gives net $196.25m to Bank Carribus in exchange for €99.83m (PV at 13.80% of euro cash flows in C); receives dollar principal and interest needed for its bond.
- C: Goodweek makes euro interest and principal payments to bank at AIC 13.80%.
- D: Bridgerock issues €100m bonds with 13.75% coupons; after fees AIC 14.41%.
- E: Bridgerock gives net €97.75m to bank for $191.57m (PV at 9.60% of dollar cash flows in F); receives euro principal and interest for its bond.
- F: Bridgerock pays dollar principal and interest to bank at AIC 9.60%.

## 5. Credit default swap
A CDS is a bilateral insurance contract between protection buyer and seller protecting against default on a specific corporate or sovereign bond or loan.
