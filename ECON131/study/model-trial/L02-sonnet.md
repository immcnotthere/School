# ECON 131 Lecture 2: Exchange Rates (study rewrite, Sonnet)

> [!info] Labels
> **Source** = verbatim quotation. "Handout §n" = the L02 PDF, section n. "Notes L2.x" = the class-notes unit in the L02 MD (typos kept). Everything outside a quotation is mine. **FLAG** = suspected source error. The euro sign, shown as "e" by text extraction, was checked against the page images. Nothing here records mastery.

Order: [[#C1 FX market]] · [[#C2 Instruments]] · [[#C3 Exchange rate and quotes]] · [[#C4 Appreciation vs devaluation]] · [[#C5 Percent change and inversion]] · [[#C6 Shocks and policy]] · [[#C7 Vehicle currency and cross rate]] · [[#C8 Triangular arbitrage]] · [[#C9 Capital controls and kimchi premium]] · [[#C10 Bid-ask spread]] · [[#C11 Effective exchange rate]] · [[#PS1 Q1]] · [[#PS1 Q2]]

---

## C1 FX market
Unit L2.1

**Source** (Handout §1):
> A global decentralized market for the trading of currencies. This includes all aspects of buying, selling and exchanging currencies at current or determined prices.
> Features: over-the-counter market; huge trading volume; geographical dispersion; continuous operation; low margins of profit
> Participants — Main participants: large international banks. Other participants: central banks, multinational companies, smaller institutional investors

**Source** (Notes L2.1):
> Homogeneous is a euro by whomever trades it. There's hardly no ability to find competitive advantage as there are homogenous goods.

> Business realationsships make the reality of the interbank advantage and not a uniquness in goods

**Short code:** "FX: OTC, huge, everywhere, nonstop, thin mrgn. Bnks main."

**Expand**
- FX: a decentralized market where currencies are traded.
- OTC (over the counter): two parties trade directly; no central exchange authority, unlike the New York Stock Exchange.
- huge: volume is measured in trillions of dollars.
- everywhere: dealers are geographically spread out.
- nonstop: some market is always open (my reading of "continuous operation").
- thin mrgn: a euro is identical from any seller, so dealers cannot charge much extra; they compete on relationships.
- Bnks main: large international banks are the main players. Others: central banks (manage own currency), multinationals (do cross-border business), smaller institutions such as hedge funds (speculate for profit).

**Cue:** If I see "features" or "participants" of FX, I list the five features, then banks plus three others. NOT a centralized exchange (stock exchange): the telling feature is a central venue and authority.

**Needs:** none.

```mermaid
graph LR
  C1[C1 FX market] --> C2[C2 instruments]
  C1 --> C3[C3 quotes]
  C1 --> C10[C10 bid-ask]
```

**Check:** Name the five features and say why margins are low.
> [!question]- Answer
> OTC, huge volume, geographically dispersed, continuous, low margins. Margins are low because the product (one unit of a currency) is identical across sellers.
> Schema: 2.1, 2.2, 4.1.4, 10.1.2

---

## C2 Instruments
Unit L2.2

**Source** (Handout §2):
> Spot: Two parties have an “immediate exchange” between two currencies.
> Forward: A buyer and seller agree at an exchange rate for some date in the future.
> Swap: Two parties exchange currencies for a certain length of time and agree to reverse the transaction at a later date.
> Option: The owner has the right but not the obligation to exchange money at a pre-agreed exchange rate on a specified date.
> Note: Forwards, options, and swaps are types of derivative security: an investment whose payoff over time is derived from the performance of underlying assets.

**FLAG:** Notes L2.2 fuse two sentences: "pre-agreed whose payoff over time is derived from..." Use the handout. The notes also file Forward under "Spot Trading"; a forward is not a spot trade.

**Short code:** "Spot now. Fwd ltr, must. Swap: trade, undo. Optn: may. Last 3 = derivs."

**Expand**
- Spot now: currencies are exchanged immediately (in market practice usually within two business days; general knowledge).
- Fwd ltr, must: rate fixed today, exchange on a future date, both sides bound. It locks in the rate.
- Swap: exchange now, reverse the exchange later.
- Optn may: the owner can choose whether to exchange at the agreed rate.
- Derivs: forward, swap and option derive their payoff from underlying assets. Spot does not.

**Cue:** If I see a contract described and am asked to name it, I check timing, then obligation. Forward vs option: forward = must, option = owner may. Forward vs swap: forward has one exchange, swap has an exchange and a reversal.

**Needs**
- [[#C1 FX market]]: currencies trade directly between parties, over the counter.

```mermaid
graph LR
  C1[C1 FX market] --> C2[C2 instruments] --> L3[later: forwards in interest parity]
```

**Check:** A firm pays today for the right, not the duty, to buy euros in June at a set rate. Which instrument? Is it a derivative?
> [!question]- Answer
> An option; yes, a derivative.
> Schema: 3.5.4, 7.1.1, 7.1.3, 10.1.1

---

## C3 Exchange rate and quotes
Unit L2.3

**Source** (Handout §3):
> Exchange rate: price of one currency in terms of another
> Direct — quoting with domestic currency first, i.e., numerator of fraction $.01/¥
> Indirect — quoting foreign currency first ¥100/$

**FLAG:** Notes L2.3 write "If it takes 100 yuan to purchase 1 dollar" and "Read as 100 Yen a dollar". Yen (JPY) and yuan (CNY) are different currencies that share the ¥ symbol.

**Short code:** "Rate = price of bttm in top. Drct: home on top."

**Expand**
- $S_{A/B}$ (my notation): number of units of currency A paid for **one** unit of currency B. Bottom = the thing being bought or priced. Top = the money used to say the price.
- Direct: home currency on top. For a US resident, \$0.01/¥.
- Indirect: foreign currency on top. For a US resident, ¥100/\$.
- Direct or indirect depends on who is "home".
- B to A: multiply by $S_{A/B}$. A to B: divide by $S_{A/B}$.
- Flip the quote: $S_{B/A}=1/S_{A/B}$.

**Cue:** If I see a quote and a home country and am asked "direct or indirect", I look at the numerator. NOT decided by which number is bigger or by which currency is the dollar.

**Needs**
- [[#C1 FX market]]: a market where currencies are traded.

```mermaid
graph LR
  C1[C1 FX market] --> C3[C3 quotes] --> C4[C4 appreciation]
  C3 --> C5[C5 percent change]
  C3 --> C7[C7 cross rate]
  C3 --> C10[C10 bid-ask]
```

**Check:** For a UK resident, is £0.9/€ direct? What is it in €/£?
> [!question]- Answer
> Direct (pounds on top). $1/0.9=1.111$, so €1.111/£.
> Schema: 3.1.1, 3.1.2, 8.2.1, 10.3.2

### P1 Pounds needed for 1,000 euros

**1. Problem** (Handout §3, verbatim)
> Suppose you were in the United Kingdom, and you wanted to travel to Germany. If you thought you might need 1,000 euros on your trip, you would inquire: “How many pounds does it take to purchase 1,000 euros?”
> Q1: If the pound price of Euro is £0.9/€, what is the answer to the question?
> Q2: If the exchange rate is instead €2/£, what is the answer to the question?

**2. Math:** Q1: $X=1000\,€\times S_{£/€}$, $S_{£/€}=0.9$. Q2: $X=1000\,€\div S_{€/£}$, $S_{€/£}=2$.

**3. Terms:** $X$ = pounds needed. $S_{£/€}$ = pounds per one euro. $S_{€/£}$ = euros per one pound. Exchange rate = price of one currency in another.

**4. Given:** 1,000 euros; one rate per question. **Unknown:** $X$ in pounds.

**5. Cue:** a fixed amount of one currency, asked in another. Could be confused: multiply vs divide (units decide). Not a percent change.

**6. Method:** unit cancellation. Alternative: invert the Q2 rate first and multiply. Unit cancellation chosen because it shows which operation is right.

**7. Prerequisite math:** a fraction on top and bottom cancels: $€\times\frac{£}{€}=£$. Dividing by a fraction = multiplying by it flipped: $€\div\frac{€}{£}=€\times\frac{£}{€}=£$.

**8. Steps**

| | Given | What changes | Passed on |
|---|---|---|---|
| Q1 | €1000, £0.9/€ | multiply, € cancels | £900 |
| Q2 | €1000, €2/£ | divide, € cancels | £500 |

**9. Verification:** units are pounds; positive. Q2 second route: £1 buys €2, so £500 buys €1000. Q1 and Q2 are two alternative rates ("instead"), so they need not agree.

**10. Variants:** given £900, find euros: divide by £0.9/€. Quote flipped: invert it, then the operation switches between multiply and divide.

---

## C4 Appreciation vs devaluation
Unit L2.4

**Source** (Handout §4):
> Appreciate/depreciate — the value of a currency increases/decreases in terms of another
> Devalue/Revalue — the value of a currency is changed by the domestic government

**Source** (Notes L2.4):
> With devlauations, exports cheaper and imports become more expensive
> With revaluations, exports costlier and imports cheaper

**FLAG:** Notes say free-float currencies "devalues and revalues"; by the handout, market moves are depreciation/appreciation. "If China is lowering the supply so the Yen is revalued" and "100 yen in China" should say yuan.

**Short code:** "Mkt: apprec/deprec. Govt: reval/deval. Weak money = cheap exports, dear imports."

**Expand**
- Apprec/deprec: a currency is worth more/less in terms of another.
- Mkt vs govt: use "devalue/revalue" when the government changes a fixed or pegged value. The "market" side is the contrast the notes and L2.4.1 draw.
- Weak money, cheap exports: foreigners need less of their money to pay the same home-currency price.
- Dear imports: home buyers need more home money for the same foreign price.
- Assumption: sellers keep their local-currency prices unchanged.
- Notes: China tied its currency policy to export-led growth; it is now "managed floating", not completely fixed.

**Cue:** If I see a government changing a peg, I say devalue/revalue. If supply and demand move the rate, I say depreciate/appreciate. Tell-apart: **who** moved it, not the direction.

**Needs**
- [[#C3 Exchange rate and quotes]]: $S_{A/B}$ = units of A per one B; a rise means B is worth more.

```mermaid
graph LR
  C3[C3 quotes] --> C4[C4 apprec vs deval] --> C6[C6 shocks]
  C4 --> Q1[PS1 Q1]
```

**Check:** A central bank lowers its peg. Name it, and say what happens to export and import prices.
> [!question]- Answer
> Devaluation. Exports cheaper to foreigners, imports dearer at home (local prices held fixed).
> Schema: 3.5.4, 4.2.5, 4.3.1

### P2 Price of the exported shirt

**1. Problem** (Notes L2.4, verbatim)
> - Suppose China exports a shirt to the US, the original price is 100 yen in China
> - IF the exchange rate is 4 yen per dollar then the price of the shirt will be 100 yen  divided by 4 yen per dollar = 25 dollars
> - Under 5 yen/dollar 100 // 5 yen/dollar = \$20

**FLAG:** "yen" should be yuan. The rates 4 and 5 are illustrative.

**2. Math:** $P_{\$}=P_{CNY}/S_{CNY/\$}$ for $S=4$ and $S=5$.

**3. Terms:** $P_{CNY}$ = shirt price in yuan; $P_\$$ = price in dollars; $S_{CNY/\$}$ = yuan per one dollar; export = good sold abroad.

**4. Given:** $P_{CNY}=100$; $S=4$, then 5. **Unknown:** $P_\$$ each time.

**5. Cue:** fixed home price, foreign price asked. Not the same as percent change of the currency.

**6. Method:** divide by the yuan-per-dollar rate. Alternative: invert to \$/CNY (0.25, 0.20) and multiply.

**7. Prerequisite math:** $CNY\div\frac{CNY}{\$}=\$$.

**8. Steps:** 100 and 4 give \$25. Rate changes to 5 (each dollar buys more yuan: yuan weaker). 100/5 gives \$20.

**9. Verification:** $25\times4=100$, $20\times5=100$. Price falls 20%, matching the yuan's fall in dollar value from 0.25 to 0.20 (-20%).

**10. Variants:** US good priced in dollars, Chinese buyer: multiply by CNY/\$ (a weaker yuan makes it dearer). Rate falls to 3: shirt costs \$33.33.

---

## C5 Percent change and inversion
Unit L2.5

**Source** (Handout §4):
> Rate: (new - old)/old — referring to the currency in the denominator of the exchange rate (for $/£ we’re talking about £)

**Short code:** "(new−old)/old = bttm crncy. Othr one: flip FIRST."

**Expand**
- $g=(S_1-S_0)/S_0$, where $S_0$ = old rate, $S_1$ = new rate, same units. $g$ is a pure percent.
- $g>0$: bottom currency appreciated. $g<0$: it depreciated.
- Other currency: replace both rates by $1/S$, then apply the same formula.
- Shortcut (L2.5.2, not handout): $g_{inv}=\dfrac{1}{1+g}-1=\dfrac{-g}{1+g}$.
- The two percentages have opposite signs and different sizes.

**Cue:** If I see two rates and "percent change of X", I put X on the bottom, then apply the formula. NOT "same number, flipped sign".

**Needs**
- [[#C3 Exchange rate and quotes]]: $S_{A/B}$ = A per one B; inverse is $1/S_{A/B}$.
- [[#C4 Appreciation vs devaluation]]: appreciate = worth more of the other currency.

```mermaid
graph LR
  C3[C3 quotes] --> C5[C5 percent change]
  C4[C4 apprec] --> C5
  C5 --> C11[C11 effective rate]
  C5 --> Q1[PS1 Q1]
```

**Check:** The bottom currency rises 50%. How much does the top currency change against it?
> [!question]- Answer
> $-0.5/1.5=-33.3\%$.
> Schema: 3.4.2, 7.3.1, 10.3.1

### P3 Pound and dollar, 2 to 2.5

**1. Problem** (Notes L2.5, verbatim)
> Quanitifying rate of change  (new-old/old)
> 2\$/GBP -> \$2.5/GBP
> ( (2.5/GBP - \$2/GBP)/ \$2/GBP ) - 25%
> So \$2/GBP = GBP .5/\$
> \$2.5/GBP = GBP .4 / \$
> .4GBP/\$ - .5GBP/\$) / .5GBP/\$ = -20%

**FLAG:** "(new-old/old)" needs brackets: (new − old)/old. The "- 25%" means "= +25%". A \$ and an opening bracket are missing.

**2. Math:** $g_£=\frac{S_1-S_0}{S_0}$ with $S$ in \$/£; $g_\$=\frac{1/S_1-1/S_0}{1/S_0}$.

**3. Terms:** $S_0$ = old dollars per pound; $S_1$ = new; $g_£$ = percent change in the pound's dollar value; $g_\$$ = percent change in the dollar's pound value.

**4. Given:** $S_0=2$, $S_1=2.5$. **Unknown:** $g_£$, $g_\$$.

**5. Cue:** two rates, percent asked. Confusable: dividing by new instead of old; reusing 25% for the dollar.

**6. Method:** direct formula for the bottom currency; invert for the other. The shortcut formula is the check.

**7. Prerequisite math:** $1/2=0.5$, $1/2.5=0.4$. Percent = fraction × 100.

**8. Steps**

| Given | What changes | Passed on |
|---|---|---|
| 2, 2.5 | $(2.5-2)/2$ | pound +25% |
| 2, 2.5 | take reciprocals | £0.5/\$, £0.4/\$ |
| 0.5, 0.4 | $(0.4-0.5)/0.5$ | dollar −20% |

**9. Verification:** $-0.25/1.25=-0.20$. Also $1.25\times0.80=1$. Units cancel.

**10. Variants:** given old rate and $g$, new rate $S_1=S_0(1+g)$. Given new rate and $g$, old $S_0=S_1/(1+g)$. Given only $g_\$$, pound change $g_£=-g_\$/(1+g_\$)$.

---

## C6 Shocks and policy
Unit L2.6. Source is the class notes only; the handout has no section for it.

**Source** (Notes L2.6):
> started to sell the GBP and their assets, so the price plummeted. It lost 16% of its value.

> US depreciated as a result of lack of demand for \$ized assets

> The Chinese exchange rate devalued due to the Chinese Central Bank deciding to sell its currency in FEX market. It was an intentional supply shock.

> US consumers faced a signiicant finaicial burden with the estiamted cost of tariffs on imported goods ranging from 1.1k to 1.8k annually per household.

**FLAGS** (from general knowledge; verify before citing)
- Notes: "In April 2024, the trade war 2". It began in 2025.
- "16%" on Brexit day looks too large for one day; the one-day fall was roughly 8 to 10%.
- "Theresa May ... stay ... in the UK single market": her government's stated policy was to leave the single market while seeking a deal.
- "Dollar and Yuan lost around 10%": I doubt the yuan figure for 2025. The −10.8% appears to be a dollar index figure.
- "1 dollar is about 6.8-6.7 to USD" is garbled; presumably yuan per dollar.
- Tariff cost per household and "worst first half in five decades": unverified.

**Short code:** "Cause → dmnd/supply → rate → effcts. USD: dmnd fell. CNY: PBoC sold."

**Expand**
- Chain: name the event, then the shift in demand or supply, then the rate move, then who gains or loses.
- Brexit (June 23, 2016): investors sold pounds and UK assets; pound fell.
- US dollar: less demand for dollar assets, a **market depreciation**. Notes list: recession risk and expected rate cuts, deficits, weaker institutional credibility, pressure on Federal Reserve independence.
- Yuan: central bank sold yuan, a **deliberate** supply increase, to offset tariffs and protect exporters and jobs.
- Effects: protected US steel and aluminum producers gain from 25% tariffs; households pay more; retailers with higher costs may exit. China pushed upgrading to high-margin sectors; labor-intensive exporters were squeezed.
- Mine: a weaker yuan can offset part of a tariff. A full offset needs prices to pass through completely, which is not guaranteed.

**Cue:** If I see a currency fall and am asked why, I ask who acted: investors (demand, depreciation) or central bank (supply, deliberate, "devaluation"). The outcome can match while the cause differs.

**Needs**
- [[#C4 Appreciation vs devaluation]]: market moves = (de)appreciation; government changes = de/revaluation.
- [[#C3 Exchange rate and quotes]]: the rate is the price of one currency in another.

```mermaid
graph LR
  C3[C3 quotes] --> C6[C6 shocks]
  C4[C4 apprec vs deval] --> C6 --> L4[later: currency systems and crises]
```

**Check:** Two currencies fall by similar amounts, one from capital flight and one from central bank sales. Classify each and name the curve that shifts.
> [!question]- Answer
> Capital flight: market depreciation, demand shifts left. Central bank sales: deliberate weakening (devaluation in the notes' usage), supply shifts right.
> Schema: 4.2.5, 7.1.2, 10.5.1

---

## C7 Vehicle currency and cross rate
Unit L2.7

**Source** (Handout §5):
> Vehicle currency: a currency that is actively used in many international financial transactions around the world. e.g. U.S. Dollar (89% of all transactions)
> Cross-rates: trading currency in the New York market where both currencies are not expressed in U.S. dollars. e.g. £/€

**FLAG:** Notes say 90%; handout says 89%. Quote the handout.

**Short code:** "Vhcl = go-btwn $. Cross = no-$ pair. A/C = A/B × B/C."

**Expand**
- Vhcl: a widely used currency, mainly the US dollar.
- Cross: a rate between two non-dollar currencies, in the handout's New York setting.
- Implied cross rate (mine, from L2.7.2): $S_{A/C}=S_{A/B}\times S_{B/C}$; B cancels.

**Cue:** If I see two rates sharing a currency and am asked for the third, I orient them so the shared one cancels, then multiply. NOT a bid-ask midpoint or an average.

**Needs**
- [[#C3 Exchange rate and quotes]]: $S_{A/B}$ = A per one B; $S_{B/A}=1/S_{A/B}$.

```mermaid
graph LR
  C3[C3 quotes] --> C7[C7 cross rate] --> C8[C8 triangular arbitrage]
```

**Check:** €0.8/\$ and \$2/£. Implied €/£?
> [!question]- Answer
> $0.8\times2=$ €1.6/£.
> Schema: 3.4.2, 8.2.2, 10.2.2

### P4 Implied cross rate

**1. Problem** (mine, built from the Handout §6 quotes "€0.8/$, $2/£"): find the implied €/£.

**2. Math:** $S_{€/£}=S_{€/\$}\times S_{\$/£}$.

**3. Terms:** $S_{€/\$}$ = euros per dollar; $S_{\$/£}$ = dollars per pound; implied = computed through the dollar, not quoted directly.

**4. Given:** 0.8, 2. **Unknown:** $S_{€/£}$.

**5. Cue:** shared currency (\$). Confusable: dividing the two.

**6. Method:** chain multiplication; check units.

**7. Prerequisite math:** $\frac{€}{\$}\times\frac{\$}{£}=\frac{€}{£}$.

**8. Steps:** two quotes in, \$ cancels, 1.6 €/£ out.

**9. Verification:** £1 gives \$2; \$2 gives €1.6.

**10. Variants:** given €/£ and \$/£, find €/\$: $S_{€/\$}=S_{€/£}/S_{\$/£}$. A quote given upside down: take $1/S$ first.

---

## C8 Triangular arbitrage
Unit L2.8

**Source** (Handout §6):
> Triangular arbitrage: an arbitrage process involving three currencies
> — Keeps cross-rates in line with exchange rates quoted relative to the U.S. dollar
> — Occurs when one can trade three currencies and make a profit: e.g. €/£ ≠ €/$ * $/£

**Source** (Notes L2.8):
> Is triangular arbitratage sustainable?
> The answer is: no.

**Short code:** "Quoted ≠ implied → buy cheap path, sell dear, loop home. Trades kill gap."

**Expand**
- Arbitrage: profit from price differences by buying cheap and selling dear (riskless if simultaneous and free).
- Quoted vs implied: compare the direct rate with the product of the other two.
- Cheap path: buy the currency where it costs less, sell where it fetches more.
- Loop home: end in the starting currency; return $=V_T/V_0-1$ ($V_0$ start amount, $V_T$ end amount).
- Trades kill gap: the buying and selling move rates until quoted = implied.
- Assumptions: simultaneous trades, no bid-ask spread or fees.

**Cue:** If I see three currencies and three rates, I compute implied vs quoted. NOT covered interest arbitrage (Lecture 3), which also involves interest rates and time.

**Needs**
- [[#C3 Exchange rate and quotes]]: B to A multiply by $S_{A/B}$; A to B divide.
- [[#C7 Vehicle currency and cross rate]]: $S_{A/C}=S_{A/B}S_{B/C}$.

```mermaid
graph LR
  C3[C3 quotes] --> C8[C8 triangular arbitrage]
  C7[C7 cross rate] --> C8
  C8 --> Q2[PS1 Q2]
  C8 --> C9[C9 capital controls]
  C8 --> L3[Lecture 3 parity]
```

**Check:** For quoted €1.2/£, €0.8/\$, \$2/£, explain which way each rate moves as people trade the profitable loop.
> [!question]- Answer
> Loop: € to £ to \$ to €. Buying £ with € raises €/£ (1.2 up). Selling £ for \$ lowers \$/£. Selling \$ for € lowers €/\$. Quoted side rises, implied product falls, until equal.
> Schema: 4.2.5, 4.3.1, 7.1.3, 10.2.3

**FLAG:** Notes L2.8 say "if EUR to USD the USD will appreciate". In the third step dollars are **sold** for euros, so the dollar depreciates against the euro. The notes' "EUR/\$ < EUR/\$ * \$/GBP" should have EUR/GBP on the left; "EUR/USD > EUR/USD > USD / GBP" is garbled.

### P5 The €10 loop

**1. Problem** (Handout §6, verbatim)
> Example. €1.2/£, €0.8/$, $2/£
> How to make a profit with €10?
> Step1: sell euros, buy pounds
> Step2: sell pounds, buy dollars
> Step3: sell dollars, buy euros
> Q1. Calculate the amount of currency you can get after each step.
> Q2. What will be the rate of return after these steps?

**FLAG:** Notes write "GBP.8/\$, \$2/EUR" (wrong labels), "13.34" and "33.4%". Correct: €13.33, 33.3%.

**2. Math:** $V_£=10/S_{€/£}$, $V_\$=V_£S_{\$/£}$, $V_T=V_\$S_{€/\$}$, $r=V_T/10-1$.

**3. Terms:** $S_{€/£}=1.2$ euros per pound; $S_{€/\$}=0.8$ euros per dollar; $S_{\$/£}=2$ dollars per pound; $V$ = amount held; $r$ = rate of return, gain divided by start.

**4. Given:** three rates, €10, the order. **Unknown:** amount after each step, $r$.

**5. Cue:** three currencies, three rates. Confusable: cross-rate only (no trading); multiplying where you should divide.

**6. Method:** convert step by step, because Q1 asks for each amount. Alternative: the ratio $S_{€/\$}S_{\$/£}/S_{€/£}-1$, used as check.

**7. Prerequisite math:** paying in the top currency, divide; paying in the bottom currency, multiply. $10/1.2=25/3$.

**8. Steps**

| Given | What changes | Passed on |
|---|---|---|
| €10 | ÷1.2 €/£ | £8.333 |
| £8.333 | ×2 \$/£ | \$16.667 |
| \$16.667 | ×0.8 €/\$ | €13.333 |
| €13.333 vs €10 | $13.333/10-1$ | 33.33% |

**9. Verification:** implied $0.8\times2=1.6$ €/£ vs quoted 1.2; $1.6/1.2-1=1/3$. The pound is bought cheap (€1.2) and sold dear (€1.6). Reverse loop returns $1.2/1.6-1=-25\%$.

**10. Variants:** start with €1,000: end €1,333.33, same return. Start with \$10: \$ to € (8), € to £ (6.667), £ to \$ (13.333), same loop. If quoted €/£ were above 1.6, reverse the loop. If it equals 1.6, no profit.

---

## C9 Capital controls and kimchi premium
Unit L2.9. Class aside, not in the handout.

**Source** (Notes L2.9):
> Bitcoin aside:
> USD -> BTC -> KRW ->
> In FX world it's well known that there's the kimchi

**FLAG:** the notes stop mid-sentence. The explanation below follows study prompt L2.9.2 and the note's later summary; it is not a quotation.

**Short code:** "Price gap stays if cash can't get home. Korea cap ctrls."

**Expand**
- Kimchi premium: bitcoin has often cost more in South Korea (in won, KRW) than abroad.
- Loop: US dollars buy bitcoin abroad, bitcoin sells in Korea for won, won must go back to dollars and leave Korea.
- Blocked leg: capital controls (government limits on moving money across borders) restrict sending the proceeds out.
- Result: arbitrage cannot run at scale, so the gap can persist. The premium varies and is not permanent.

**Cue:** If I see an apparent arbitrage that persists, I look for a trade that cannot be executed (controls, access, delay, fees). NOT a free-market triangle, where trading closes the gap.

**Needs**
- [[#C8 Triangular arbitrage]]: if quoted ≠ implied, looping three trades earns profit and closes the gap.

```mermaid
graph LR
  C8[C8 triangular arbitrage] --> C9[C9 capital controls] --> L3[Lecture 3: when parity can fail]
```

**Check:** Why can the premium survive although it looks profitable?
> [!question]- Answer
> The last leg (won to dollars, sent abroad) is restricted by capital controls.
> Schema: 4.3.4, 4.2.5, 10.5.1

### P6 Illustrative premium

**1. Problem** (the L02 MD's illustration, verbatim)
> Illustrative numbers: BTC is \$60,000 abroad, the won is ₩1,350/\$, and BTC trades at a 10% premium in Korea.

Task (mine): find the gross dollar profit if all legs could be done.

**2. Math:** $K=1.10\times60000\times1350$, $\Pi=K/1350-60000$.

**3. Terms:** BTC = bitcoin; $K$ = won received; $\Pi$ = dollar profit before fees; premium = percent by which the Korean price exceeds the converted foreign price.

**4. Given:** \$60,000, ₩1,350/\$, 10%. **Unknown:** $K$, $\Pi$.

**5. Cue:** same asset, two prices. Confusable: forgetting to convert to one currency before comparing.

**6. Method:** walk the loop.

**7. Prerequisite math:** "10% more" means ×1.10.

**8. Steps:** \$60,000 buys 1 BTC; sell for ₩89,100,000; ÷1350 = \$66,000; minus cost = \$6,000.

**9. Verification:** implied won price $60000\times1350=81{,}000{,}000$; $89.1/81-1=10\%$.

**10. Variants:** negative premium reverses the direction. A cap on remittance limits how much of $\Pi$ can be brought home.

---

## C10 Bid-ask spread
Unit L2.10

**Source** (Handout §7):
> Bid — rate at which banks will buy the base currency
> Ask — rate at which banks will sell the base currency
> Bid-ask spread — 100 * (ask-bid)/midpoint:
> Within 5 pips (fourth decimal point in a currency quote); 0.05% - 0.07% for major currencies; Lower for extremely liquid currencies like U.S. dollar (i.e., 0.03% for $/€ exchange rate quote)

**Short code:** "Bnk buys base @ bid, sells @ ask. Sprd % = gap/mid."

**Expand**
- Base currency: the one being bought or sold, one unit of it priced (here, the bottom of the quote).
- Bid: the bank's buying price (lower). Ask: the bank's selling price (higher).
- You always get the worse side: you sell base at bid, buy base at ask.
- Spread % $=100\times(ask-bid)/mid$, with $mid=(ask+bid)/2$.
- Pip: fourth decimal place. Liquid currencies have small spreads.

**Cue:** If I see two rates "a–b" for one pair, I first ask what the **bank** does with the base currency. NOT two arbitrage quotes; the gap is the dealer's margin.

**Needs**
- [[#C3 Exchange rate and quotes]]: A per B; to get B from A divide, to get A from B multiply.
- [[#C1 FX market]]: dealers work on low margins.

```mermaid
graph LR
  C1[C1 FX market] --> C10[C10 bid-ask]
  C3[C3 quotes] --> C10 --> AR[arbitrage with transaction costs]
```

**Check:** Which rate applies if you sell the base currency to a bank?
> [!question]- Answer
> The bid.
> Schema: 3.5.4, 7.1.3, 10.1.2

### P7 Mississippi Mud Pies

**1. Problem** (Handout §7, verbatim)
> Q: Mississippi Mud Pies, Inc. needs to buy 150 Swiss francs (CHF) to pay its Swiss chocolate supplier. Its banker quotes bid–ask rates of CHF 1.2–1.5/USD (with dollars being the base currency). What will be the dollar cost of the CHF150?

**2. Math:** $C=150/S^{bid}_{CHF/USD}$, $S^{bid}=1.2$, $S^{ask}=1.5$.

**3. Terms:** $C$ = dollar cost; CHF = Swiss franc; USD = US dollar = base; bid = bank buys USD at this many CHF each; ask = bank sells USD at this many CHF each.

**4. Given:** CHF 150, bid 1.2, ask 1.5. **Unknown:** $C$.

**5. Cue:** "buy CHF" with USD as base means the firm **sells** USD, so the bank **buys** base. Trap: "firm is buying, so use ask".

**6. Method:** choose bid, then divide. Ask rejected: it applies when the firm buys dollars.

**7. Prerequisite math:** $CHF\div\frac{CHF}{USD}=USD$.

**8. Steps:** firm sells USD, so rate = 1.2; $150/1.2=\$125$.

**9. Verification:** $125\times1.2=150$. Using 1.5 would give \$100, cheaper for the firm and so not the side a bank offers.

**10. Variants**
- Firm holds CHF 150 and wants dollars: bank sells USD at ask, $150/1.5=\$100$.
- Spread: $mid=1.35$; $100\times0.3/1.35=22.22\%$ (computation from L2.10.2). This is far wider than the handout's typical 0.05 to 0.07%, so treat the numbers as exaggerated teaching values.
- Flipped to USD/CHF: bid $=1/1.5=0.6667$, ask $=1/1.2=0.8333$ (they swap; base is now CHF).

---

## C11 Effective exchange rate
Unit L2.11

**Source** (Handout §8):
> Real effective exchange rate (REER): the weighted average of a country’s currency in relation to an index or basket of other major currencies.

**FLAG:** this definition and the example have no price-level (inflation) adjustment. By standard usage that is the **nominal** effective rate; "real" also adjusts for relative prices. Give the handout's wording on the exam unless told otherwise.

**Short code:** "REER = trade-wtd avg of bilat chngs."

**Expand**
- Bilateral change: percent change of the home currency against one partner currency.
- Weight: that partner's share of trade; shares add to 1.
- Change in effective rate $\approx\sum_i w_i g_i$ ($w_i$ = share, $g_i$ = home currency's change against partner $i$; positive = home appreciation). This linear sum is an approximation.

**Cue:** If I see trade shares plus several percent changes, I take the weighted sum. NOT a cross rate (multiplies rates) and NOT a simple average.

**Needs**
- [[#C5 Percent change and inversion]]: change = (new − old)/old for the bottom currency; invert rates for the other.

```mermaid
graph LR
  C5[C5 percent change] --> C11[C11 effective rate] --> IDX[trade-weighted indexes]
```

**Check:** Can the effective rate be unchanged while every bilateral rate moves?
> [!question]- Answer
> Yes, when the weighted changes cancel.
> Schema: 4.3.3, 8.4.2, 10.3.4

### P8 Pound basket

**1. Problem** (Handout §8, verbatim)
> Example: Suppose the US accounts for 60% of the UK’s total manufacturing trade, and Japan accounts for 40%. If the pound appreciates by 20% relative to the dollar and depreciates by 30% relative to the yen, by how much has the REER of the pound changed?

**2. Math:** $\Delta E=w_{US}g_{\$}+w_{JP}g_{¥}$.

**3. Terms:** $\Delta E$ = percent change in the pound's effective rate; $w_{US}$, $w_{JP}$ = trade shares; $g_\$$, $g_¥$ = pound's percent change against dollar and yen.

**4. Given:** 0.6, 0.4, +20%, −30%. **Unknown:** $\Delta E$.

**5. Cue:** shares and changes. Confusable: simple average, which gives −5%.

**6. Method:** weighted sum, the course method (L2.11.1).

**7. Prerequisite math:** $0.6\times20=12$; $0.4\times(-30)=-12$. Depreciation carries a minus sign.

**8. Steps:** attach signs, multiply by shares (+12, −12), add: **0%**.

**9. Verification:** shares sum to 1; answer lies between −30% and +20%.

**10. Variants:** shares 50/50: −5%. Find the US share giving +5%: $20w-30(1-w)=5\Rightarrow50w=35\Rightarrow w=0.7$. If told "the dollar appreciated x% against the pound", convert first: pound change $=-x/(1+x)$.

---

## PS1 Q1
Currency appreciation and exports

**1. Problem** (the L02 MD says wording is "preserved in substance", so this may not be the Canvas wording)
> A US manufacturer exports machinery priced at \$150,000. January 1: \$1.50/£. June 1: \$1.20/£.
> 1. Calculate percentage change for the denominator currency.
> 2. Did GBP appreciate or depreciate? What happened to USD?
> 3. Calculate the machine's cost in GBP on each date.
> 4. Explain effects on US export competitiveness.

**2. Math:** $g_£=\frac{S_1-S_0}{S_0}$; $g_\$=\frac{1/S_1-1/S_0}{1/S_0}$; $P_{£,t}=P_\$/S_t$.

**3. Terms:** $S_t$ = dollars per one pound at date $t$ ($S_0$ January, $S_1$ June); $P_\$$ = fixed dollar price; $P_{£,t}$ = price in pounds; GBP = British pound; USD = US dollar; denominator currency = the bottom one (£); appreciate = become worth more of the other currency; depreciate = less; export competitiveness = how attractive the good's price is to foreign buyers.

**4. Given:** $P_\$=150000$, $S_0=1.50$, $S_1=1.20$. **Unknown:** $g_£$, $g_\$$, $P_{£,0}$, $P_{£,1}$, effect.

**5. Cue:** two dates, one quote, a fixed price. Confusable: reporting +20% for the dollar; multiplying price by the rate.

**6. Method:** percent-change formula, invert for the dollar, divide for prices. The shortcut $-g/(1+g)$ is the check.

**7. Prerequisite math:** (new − old)/old; reciprocal $1/x$; $\$\div\frac{\$}{£}=£$.

**8. Steps**

| Given | What changes | Passed on |
|---|---|---|
| 1.50, 1.20 | $(1.20-1.50)/1.50$ | £ −20% (depreciated) |
| same | reciprocals 0.6667, 0.8333, then percent change | \$ +25% (appreciated) |
| \$150,000, 1.50 | divide | January £100,000 |
| \$150,000, 1.20 | divide | June £125,000 |
| £100,000 to £125,000 | compare | UK buyers pay 25% more, so US exports less competitive, other things equal |

**9. Verification:** $-(-0.2)/0.8=0.25$. $100000\times1.5=125000\times1.2=150000$. The pound price rose by the same 25% as the dollar. The L02 MD says the official key agrees (I did not see the key).

**10. Variants**
- June rate \$1.80/£: £ +20%, \$ −16.67%, price £83,333.33, exports more competitive.
- Quote given in £/\$: 0.6667 to 0.8333 is directly the dollar's +25%; multiply to get pound prices.
- US imports a £-priced good: dollar price = £ price × \$/£, so it gets 20% cheaper.

**Needs**
- [[#C3 Exchange rate and quotes]]: A per B; divide to go A to B.
- [[#C4 Appreciation vs devaluation]]: weaker home money makes exports cheaper; stronger makes them dearer.
- [[#C5 Percent change and inversion]]: (new − old)/old; flip first for the other currency.

```mermaid
graph LR
  C3[C3 quotes] --> Q1[PS1 Q1]
  C4[C4 apprec] --> Q1
  C5[C5 percent change] --> Q1 --> TX[Transaction exchange risk]
```

**Check:** Without looking: which currency strengthened, by how much, and what happens to US exports?
> [!question]- Answer
> Dollar, +25%; exports less competitive.
> Schema: 5.2.3, 7.4.6, 8.1.1, 10.2.3

---

## PS1 Q2
Triangular arbitrage

**1. Problem** (wording "preserved in substance" in the L02 MD)
> Quotes: USD 0.804/CAD; MXN 7.432/CAD; MXN 8.415/USD. Is there an arbitrage opportunity? If so, how would you exploit it?

**2. Math:** compare $S_{MXN/CAD}=7.432$ with $\tilde S_{MXN/CAD}=S_{MXN/USD}\times S_{USD/CAD}$.

**3. Terms:** USD = US dollar; CAD = Canadian dollar; MXN = Mexican peso; $S_{USD/CAD}=0.804$ US dollars per CAD; $S_{MXN/USD}=8.415$ pesos per US dollar; $S_{MXN/CAD}$ = direct quoted pesos per CAD; $\tilde S$ = implied rate through USD; arbitrage = profit from price differences by buying cheap and selling dear; $\Pi$ = profit; $r$ = profit divided by starting amount.

**4. Given:** the three rates; no spreads or fees (assumed). **Unknown:** whether $\tilde S\neq S$, the trade order, $r$.

**5. Cue:** three currencies, three quotes. Confusable: covered interest arbitrage (needs interest rates); bid-ask (two quotes for one pair).

**6. Method:** compare implied with direct, then trace the loop by units. Alternative: try both loops and keep the one with $r>0$; slower, used as check.

**7. Prerequisite math:** $\frac{MXN}{USD}\times\frac{USD}{CAD}=\frac{MXN}{CAD}$. Pay the top currency: divide. Pay the bottom currency: multiply.

**8. Steps**

| Given | What changes | Passed on |
|---|---|---|
| 8.415, 0.804 | multiply | implied 6.76566 MXN/CAD, below 7.432: CAD is cheap via USD |
| start 6.76566 MXN | ÷8.415 (buy USD) | 0.804 USD |
| 0.804 USD | ÷0.804 (buy CAD) | 1 CAD |
| 1 CAD | ×7.432 (sell for MXN) | 7.432 MXN |
| 7.432 vs 6.76566 | subtract, divide by start | $\Pi=0.66634$ MXN, $r=9.849\%$ |

Answer: yes. **MXN → USD → CAD → MXN**, about 9.8%.

**9. Verification:** $7.432/6.76566-1=9.849\%$. Units end in MXN. Reverse loop: $6.76566/7.432-1=-8.97\%$, a loss.

**10. Variants**
- Start with 1,000,000 MXN: profit about 98,488 MXN.
- Start in USD: USD → CAD → MXN → USD. Start in CAD: CAD → MXN → USD → CAD. Same loop, same return.
- Direct quote 6.50 MXN/CAD: direct is now cheap; MXN → CAD → USD → MXN, $r=6.76566/6.50-1=4.087\%$.
- No-arbitrage direct rate: 6.76566.
- A quote given as CAD/USD: invert before multiplying.

**Needs**
- [[#C3 Exchange rate and quotes]]: A per B; inverse $1/S$.
- [[#C7 Vehicle currency and cross rate]]: implied A/C = A/B × B/C.
- [[#C8 Triangular arbitrage]]: buy by the cheap path, sell by the dear one, return to start.

```mermaid
graph LR
  C3[C3 quotes] --> C7[C7 cross rate] --> C8[C8 triangular] --> Q2[PS1 Q2] --> L3[Lecture 3 arbitrage]
```

**Check:** Without looking: what do you compare first, and how do you pick the direction?
> [!question]- Answer
> Direct MXN/CAD against MXN/USD × USD/CAD. Buy CAD on the cheaper route, sell it on the dearer one.
> Schema: 7.1.3, 8.4.1, 10.4.2, 10.5.3
