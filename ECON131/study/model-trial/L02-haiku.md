# ECON 131 Lecture 2: Exchange Rates (study material)

**Sources.** Class notes: `files/lectures/L02 MD - Exchange Rates.md` (units L2.1 to L2.8, L2.10, L2.11; PS1 Q1 and Q2). Slides: `files/lectures/L02 PDF - Exchange Rates.pdf` (2 pages, read with pdftotext). Format reference: `L01 MD - Globalization and Multinationals.md`.
**Skipped.** Unit L2.9 (Kimchi premium, Bitcoin aside), the Bitcoin lecture section, "My argument" and the Bitcoin incentives/demand sections. The class-notes section "My class notes (Tue 2026-09-29)" was not used.
**Labels.** `Source` = quoted text. `Mine:` = my wording, not the source. Source-note quotes keep the class-note typos.
**Schema ids** refer to `study/validation/schema.json`. Only requirement ids used below are listed in the legend.

## Schema legend (ids used here)

| Id | Question (schema text) |
|---|---|
| 1.1 | Has original wording been preserved? |
| 1.2 | Has original mathematical notation been preserved? |
| 1.6 | Is supplementary information distinguishable from source? |
| 1.7 | Are suspected source errors explicitly identified? |
| 2.1 | Has each independent assertion been identified? |
| 2.5 | Has each assumption been isolated? |
| 3.2.1 | Is mathematical type identified? |
| 3.3.4 | Are known and unknown quantities distinguished? |
| 3.3.5 | Are given and derived quantities distinguished? |
| 3.4.1 | Is each operator identified? |
| 4.1.1 | Is what each object represents identified? |
| 4.1.3 | Are units identified where applicable? |
| 4.1.4 | Is real-world referent identified where applicable? |
| 4.2.5 | Are mathematical relationships distinct from causal claims? |
| 4.3.1 | Are modeling assumptions understood? |
| 4.3.3 | Are exact relationships distinguished from approximations? |
| 5.2.1 | Can each term be verbalized? |
| 5.2.4 | Does reverse translation preserve meaning? |
| 6.1.1 | Are prerequisite definitions identified? |
| 7.1.3 | Can similar problem types be distinguished? |
| 7.3.5 | Can inapplicable methods be distinguished? |
| 7.4.2 | Can units be normalized? |
| 8.1.3 | Is arithmetic correct? |
| 8.2.2 | Do units cancel appropriately? |
| 8.3.2 | Is sign contextually meaningful? |
| 8.3.3 | Is magnitude contextually reasonable? |
| 8.4.1 | Can alternative method verify result? |
| 8.4.2 | Can relationship be tested at limits? |
| 9.2 | Does each source quotation immediately precede interpretation? |

## Map (dependency order)

```mermaid
flowchart LR
  L21[L2.1 FX market] --> L22[L2.2 Instruments]
  L23[L2.3 Quotes] --> L24[L2.4 Appreciation]
  L23 --> L27[L2.7 Cross rates]
  L23 --> L210[L2.10 Bid-ask]
  L24 --> L25[L2.5 % change]
  L25 --> L26[L2.6 Shocks]
  L24 --> L26
  L27 --> L28[L2.8 Triangular arb]
  L25 --> L28
  L25 --> L211[L2.11 REER]
  L24 --> L211
  L28 --> PS1Q2[PS1 Q2]
  L24 --> PS1Q1[PS1 Q1]
  L25 --> PS1Q1
```

---

## L2.1 FX market structure

### Source
`L2.1.1` (MD, line 95): "**L2.1.1** **Define** OTC versus centralized exchange: bilateral dealer network versus organized exchange."
Class note (MD, line 55): "Currency exchange is an over-the-counter exchange market"
PDF p. 1, section 1, Features: "over-the-counter market" / "huge trading volume" / "geographical dispersion" / "continuous operation" / "low margins of profit"

### Short code
FX: OTC, dealer-to-dealer, huge, always open, thin margins.

### Expand
- **FX** = foreign exchange = trading one currency for another.
- **OTC** (over the counter) = traders deal directly, bilaterally, with no central exchange building.
- **Centralized exchange** = one authority runs the market (example in notes: NY Stock Exchange).
- **Huge** = trillions of dollars traded (class note).
- **Always open** = continuous operation; you can always trade somewhere in the world.
- **Thin margins** = low profit per trade, because one euro is identical whoever sells it (homogeneous), so no dealer gets a product edge.
- **Mine:** participants (L2.1.2): banks deal (main players, the interbank market); central banks regulate their own currency; multinational firms trade to do cross-border business; investors/hedge funds speculate.

### Cue
If I see "currency market", "dealer", "no exchange building", and I am asked how it is organized, I answer OTC.
Look-alike it is NOT: a stock exchange (centralized). The feature that tells them apart: is there one authority running a central venue? For FX, no.

### Needs
- None. This is the starting unit.

### Dependency flow
```mermaid
flowchart LR
  P0[no prerequisite] --> A[L2.1 FX market structure] --> B[L2.2 instruments: spot is traded here]
```

### Check
> [!question]- Q: Why is the currency market called OTC, and what are its two strongest traits?
> A: No central exchange; banks and traders deal bilaterally. Traits: huge volume and continuous operation (also thin margins). Tests: 2.1, 4.1.4 (who the participants are in the real world).

---

## L2.2 Instruments

### Source
`L2.2.1` (MD, line 131): "**L2.2.1** **Distinguish** spot (exchange near today), forward (binding future exchange), swap (exchange now and reverse later), option (right without obligation)."
PDF p. 1, section 2: "Spot — Two parties have an 'immediate exchange' between two currencies." / "Forward — A buyer and seller agree at an exchange rate for some date in the future." / "Swap — Two parties exchange currencies for a certain length of time and agree to reverse the transaction at a later date." / "Option — The owner has the right but not the obligation to exchange money at a pre-agreed exchange rate on a specified date." / "Note: Forwards, options, and swaps are types of derivative security: an investment whose payoff over time is derived from the performance of underlying assets."
Source defect: MD line 127 reads "exchange money at a pre-agreed whose payoff over time..." (missing words). Use the PDF wording above.

### Short code
Spot: now. Forward: fixed rate, later. Swap: exchange, then reverse. Option: right, no duty.

### Expand
- **Spot**: exchange at roughly today's rate, settle immediately.
- **Forward**: agree the rate today, exchange on a future date. Both sides are obliged.
- **Swap**: two exchanges in opposite directions, one now and one later, at agreed terms.
- **Option**: the owner may exchange at a pre-agreed rate on a set date, but is not forced to.
- **Mine:** forwards, options and swaps are derivatives (value comes from an underlying asset).

### Cue
If I see "fixed rate for a future date" and am asked which instrument, I answer forward. Obligation is the key.
Look-alike it is NOT: an option. Both fix a future rate. The feature that tells them apart: an option holder may walk away; a forward has no way out.
Look-alike it is NOT: a swap. It also involves a later date, but has two exchanges in opposite directions, not one.

### Needs
- [L2.1 FX market structure](#l21-fx-market-structure): trading is OTC and continuous, so spot is an immediate deal between two parties.

### Dependency flow
```mermaid
flowchart LR
  A[L2.1 OTC market] --> B[L2.2 instruments] --> C[later: forward and option pricing]
```

### Check
> [!question]- Q: A firm signs a contract to sell euros in 10 days at 1 euro = 1 dollar. Which instrument, and is it obliged?
> A: Forward. Yes, it is obliged: the buyer and seller are bound to exchange at the agreed rate on the date. Schema: 2.1 (identify each assertion), 4.1.1 (what the object represents).

---

## L2.3 Exchange rates and direct/indirect quotes

### Source
`L2.3.1` (MD, line 178): "**L2.3.1** **Read** $S_{A/B}$ as A currency units per one B. The denominator is the priced currency; domestic/foreign defines a direct quote."
`L2.3.2` (MD, line 180): "**L2.3.2** **Convert** B to A by multiplying by $S_{A/B}$; convert A to B by dividing. **Invert** by taking the reciprocal $S_{B/A}=1/S_{A/B}$."
PDF p. 1, section 3: "Direct — quoting with domestic currency first, i.e., numerator of fraction $.01/ ¥" / "Indirect — quoting foreign currency first ¥100/$" / "Q1: If the pound price of Euro is £0.9/ e, what is the answer to the question?" / "Q2: If the exchange rate is instead e2/ £, what is the answer to the question?"
Class note (MD, line 157): "Some textbooks put numbers in front of the symbol but our convention for this course is the symbol first"
Source defect (see Source errors): the yen/yuan mix-up in MD lines 152-159.

### Short code
S(A/B) = A per one B. Denominator is priced. Multiply B→A, divide A→B.

### Expand
- **S(A/B)** = how many units of A buy one unit of B. The symbol is written first (course convention), e.g. ¥100/$ means 100 yen per dollar.
- **Priced currency** = the denominator (B). Its price is what moves.
- **Direct quote** = domestic currency in the numerator. **Indirect** = foreign currency in the numerator.
- **Multiply** to go from B to A: amount_in_B × S(A/B).
- **Divide** to go from A to B: amount_in_A ÷ S(A/B).
- **Invert** = reciprocal: S(B/A) = 1 ÷ S(A/B).
- **Mine, worked example (from PDF Q1 and Q2):** a UK buyer needs €1,000. If £0.9/€ (pounds per euro): 1000 × 0.9 = £900. If €2/£ (euros per pound): 1000 ÷ 2 = £500. Same question, two quote conventions, different units. Units decide which operation to use.

### Cue
If I see a rate written as X/Y and am asked to convert, I first ask: what is the unit of the answer? Then I multiply or divide so the unit I want is left.
Look-alike it is NOT: the inverse. Inverting does not change the market, it only changes the denominator. The feature that tells them apart: check whether the unit you want is in the numerator or the denominator.

### Needs
- Only fractions. Mine (algebra): a rate is a fraction, so units are written top and bottom. A unit that appears on both sides cancels, e.g. (¥/$) × ($) = ¥.

### Dependency flow
```mermaid
flowchart LR
  A[fraction units] --> B[L2.3 quotes: multiply or divide] --> C[L2.4 quote direction] --> D[L2.7 cross rates]
  B --> E[L2.10 bid and ask]
```

### Check
> [!question]- Q: The rate is ¥100/$. How many dollars is ¥500? What is ¥/$ inverted, and what does it mean?
> A: ¥500 ÷ 100 ¥/$ = $5. Inverse: $/¥ = 1/100 = 0.01 $ per ¥. Mine: the inverse gives dollars per yen (cost of one yen). Tests: 4.1.3 (units), 8.2.2 (units cancel).

---

## L2.4 Appreciation, depreciation, devaluation and trade

### Source
`L2.4.1` (MD, line 227): "**L2.4.1** **Classify** market-driven value increases/decreases as appreciation/depreciation; official changes in a peg as revaluation/devaluation."
`L2.4.2` (MD, line 229): "**L2.4.2** **Explain** a weaker currency generally makes exports cheaper to foreigners and imports dearer domestically, holding local prices fixed."
Class note (MD, lines 203-207): "Important claim" / "With devlauations, exports cheaper and imports become more expensive" / "With revaluations, exports costlier and imports cheaper"
PDF p. 2, section 4: "Appreciate/depreciate — the value of a currency increases/decreases in terms of another" / "Devalue/Revalue — the value of a currency is changed by the domestic government"
`L2.4.3` (MD, line 231): "**L2.4.3** **Calculate** foreign-currency export price: domestic good price divided by domestic currency per foreign unit. Check with 100/4=25 and 100/5=20."

### Short code
Market: appreciate/depreciate. Peg: revalue/devalue. Weaker money: exports cheaper, imports dearer.

### Expand
- **Appreciation** = a currency's value rises in the market relative to another. **Depreciation** = falls.
- **Revaluation / devaluation** = the domestic government or central bank changes a fixed or pegged rate on purpose.
- **Weak currency effect:** a foreign buyer pays fewer of their own units for the same domestic good, so exports look cheaper. Imports from abroad cost more in domestic money.
- **Export price in foreign currency** = domestic price ÷ (domestic units per foreign unit). Mine: this is the L2.3 divide rule.
- **Mine, worked:** a 100 unit domestic shirt. At 4 domestic per dollar: 100 ÷ 4 = $25. At 5 domestic per dollar: 100 ÷ 5 = $20. The rate moved from 4 to 5, meaning the domestic currency got weaker, and the dollar price fell.
- **Note:** the class note used "yen" in the shirt example; the currency is the Chinese yuan (see Source errors).

### Cue
If I see "pegged" or "central bank changed the rate" and am asked the word for the change, I answer devaluation (or revaluation).
If I see "floating" or "market moved" I answer appreciation or depreciation.
Look-alike it is NOT: devaluation. Both lower the currency value. The feature that tells them apart: was it a market move or an official decision on a peg?

### Needs
- [L2.3 Exchange rates and direct/indirect quotes](#l23-exchange-rates-and-directindirect-quotes): the rate is "domestic units per foreign unit" and you divide to get the foreign price.

### Dependency flow
```mermaid
flowchart LR
  A[L2.3 quote direction and divide rule] --> B[L2.4 appreciation vs devaluation] --> C[L2.5 % change of the rate]
  B --> D[L2.6 shocks and policy]
  B --> E[L2.11 REER]
```

### Check
> [!question]- Q: A central bank lowers its peg from 4 to 5 domestic units per dollar. Name the event, and say what happens to exports.
> A: Devaluation (official change to a peg). Exports become cheaper for foreigners: a 100-unit good goes from $25 to $20. Tests: 2.1 (each assertion), 4.2.5 (the effect on exports is a mechanism, not a sure cause: holding local prices fixed).

---

## L2.5 Percentage change and inverse quotes

### Source
`L2.5.1` (MD, line 257): "**L2.5.1** **Compute** $g=(S_1-S_0)/S_0$; inputs old and new exchange rates in identical units; output dimensionless percentage change in denominator currency."
`L2.5.2` (MD, line 259): "**L2.5.2** **Reverse** the currency of interest by inverting both rates first: $g_{inverse}=1/(1+g)-1=-g/(1+g)$."
`L2.5.3` (MD, line 261): "**L2.5.3** **Check** 2 → 2.5 USD/GBP: GBP +25%; USD −20%. Opposite signs, not equal magnitudes."
Class note (MD, line 235): "Quanitifying rate of change  (new-old/old)"
PDF p. 2, section 4: "Rate: (new - old)/old — referring to the currency in the denominator of the exchange rate (for $/£- we're talking about £)"

### Short code
Change = (new−old)/old, same units. Inverse: −g/(1+g), not −g.

### Expand
- **S0** = old rate. **S1** = new rate. Both in the same units, e.g. $/£.
- **g** = (S1 − S0)/S0. Result is a fraction; × 100 for %. It describes the denominator currency (£ in $/£).
- **Inverse change:** rates flip, so the currency of interest is now the other one. Mine: g_inv = 1/(1+g) − 1 = −g/(1+g).
- **Why not −g?** The base changes. The percentage is measured against a different starting value.
- **Mine, worked (class example):** 2 → 2.5 $/£. g = (2.5 − 2)/2 = +25%: £ rises 25% in $ terms. Inverse rates: 0.5 → 0.4 £/$. g_inv = (0.4 − 0.5)/0.5 = −20%. Check: g_inv = −g/(1+g) = −0.25/1.25 = −0.20.

### Cue
If I see a rate change and am asked the % for the denominator currency, I use g directly. If asked for the other currency, I invert both rates first, then apply g.
Look-alike it is NOT: the simple negative of g. The feature that tells them apart: a question about the other currency always needs inversion.

### Needs
- [L2.3 quotes](#l23-exchange-rates-and-directindirect-quotes): inversion (S(B/A) = 1/S(A/B)).
- [L2.4 appreciation](#l24-appreciation-depreciation-devaluation-and-trade): direction words (up or down) and the denominator currency.
- Mine (algebra): (1 + g) × S0 = S1. Dividing both sides by S0 gives S1/S0 = 1 + g.

### Dependency flow
```mermaid
flowchart LR
  A[L2.3 inversion] --> C[L2.5 % change and inverse]
  B[L2.4 direction] --> C
  C --> D[L2.6 shock sizes] --> E[PS1 Q1]
  C --> F[L2.11 weighted % changes]
```

### Check
> [!question]- Q: Rate moves from 1.25 $/£ to 1.50 $/£. Give the % change for £, then for $.
> A: £: g = (1.50 − 1.25)/1.25 = +20%. $: g_inv = −g/(1+g) = −0.20/1.20 = −16.67%. Second route: invert both rates, 1/1.25 = 0.8 £/$ and 1/1.50 = 0.6667 £/$; (0.6667 − 0.8)/0.8 = −16.67%. Tests: 8.4.1 (alternative method), 8.3.2 (sign: $ falls when £ rises).

---

## L2.6 Market shocks and policy actions

### Source
`L2.6.1` (MD, line 337): "**L2.6.1** **Trace** cause → demand or supply change → exchange-rate movement → trade or asset-price effect."
`L2.6.2` (MD, line 339): "**L2.6.2** **Distinguish** a market depreciation from an official devaluation. **Explain** why tariff and currency effects can offset one another without assuming full pass-through."
`L2.6.3` (MD, line 341): "**L2.6.3** Historical figures/dates in these class notes are not independently verified; use the lecture for exam framing and verify event claims before citing them. Correction (2026-12-03 review, general knowledge): the second trade war began in 2025, not April 2024."
Class note (MD, line 288): "The Chinese exchange rate devalued due to the Chinese Central Bank deciding to sell its currency in FEX market. It was an intentional supply shock."
Class note (MD, line 292): "The Dollar's plunge, -10.8% sufferest its worst first-half-year performance in over five decades"

### Short code
Shock → demand/supply → rate moves → trade effect. Tariffs and FX can offset.

### Expand
- **Trace the chain:** a cause shifts demand or supply for a currency; the exchange rate moves; the move changes trade or asset prices.
- **Market depreciation** = the rate falls because demand falls (or supply rises). **Official devaluation** = a government or central bank sets a lower peg on purpose.
- **Mine, example from the class note:** foreign investors stop wanting US assets (demand for $ falls) → $ depreciates in the market.
- **Mine, Yuan example:** the Chinese central bank sells yuan (supply rises) → official devaluation → Chinese goods cheaper in the US. The source says this offsets a tariff: the tariff raises the price, the devaluation lowers it, so the net effect can be smaller.
- **Without full pass-through:** a tariff does not always raise the US price by the full tariff, and a currency move does not always reach the price fully. So the two can offset only partly. Mine: the offset depends on how much of each change passes through.

### Cue
If I see a shock and am asked for the effect on the rate, I trace: who wants more or less of the currency? Then the rate moves opposite to the change in demand.
Look-alike it is NOT: an official devaluation. The market moves the rate; the government sets it. The feature that tells them apart: a central bank action (sell reserves, change a peg) vs. investor behaviour.

### Needs
- [L2.4 appreciation/devaluation](#l24-appreciation-depreciation-devaluation-and-trade): the words for the change.
- [L2.5 percentage change](#l25-percentage-change-and-inverse-quotes): sizes of the moves.

### Dependency flow
```mermaid
flowchart LR
  A[L2.4 words] --> C[L2.6 cause chain]
  B[L2.5 sizes] --> C
  C --> D[trade and asset effects] --> E[policy analysis and exam essay]
```

### Check
> [!question]- Q: Investors pull money out of US assets. Trace the effect on the dollar, and say whether it is a market move or a devaluation.
> A: Demand for $ falls → $ depreciates in the market (a market depreciation, not a devaluation, because no official peg changed). Tests: 4.2.5 (mechanism vs causal claim), 1.7 (the class dates and figures are flagged in L2.6.3, so do not cite them unverified).

---

## L2.7 Vehicle currency and cross rates

### Source
Class note (MD, lines 345-351): "VEHICLE CURRENCY: A currency that is used in many FEX transactions, USD is 90% of all transactions." / "CROSS RATE: Trading currency in NY market where both currencies ar enot expressed in USD e.g. GBP/EUR"
PDF p. 2, section 5: "Vehicle currency: a currency that is actively used in many international financial transactions around the world. e.g. U.S. Dollar (89% of all transactions)" / "Cross-rates: trading currency in the New York market where both currencies are not expressed in U.S. dollars. e.g. £/e"
`L2.7.1` (MD, line 355): "**L2.7.1** **Define** vehicle currency as an intermediary currency used in transactions; a cross rate is an exchange rate between two currencies, often derived using a common vehicle currency."
`L2.7.2` (MD, line 357): "**L2.7.2** **Construct** $S_{A/C}=S_{A/B}S_{B/C}$; orient the pair so B cancels. Compare implied and quoted cross rates."
Source defect: USD share is 90% in MD and 89% in the PDF (see Source errors).

### Short code
Cross: S(A/C) = S(A/B) × S(B/C). Cancel B. USD is the usual middle.

### Expand
- **Vehicle currency** = the middle currency most deals pass through (USD).
- **Cross rate** = a rate between two non-USD currencies, derived through a vehicle.
- **Mine, the rule:** write the two given rates so B is on the bottom of one and the top of the other. Multiply. B cancels, leaving A/C.
- **Mine, worked:** S(£/€)? Use £/$ and $/€: S(£/€) = S(£/$) × S($/€). Units: £/$ × $/€ = £/€ (the $ cancels).
- **Compare:** implied cross (from the route) vs. quoted cross (from the market). If they differ, that is an arbitrage opportunity (L2.8).

### Cue
If I see two rates sharing a common currency and am asked for a third pair, I multiply so the common currency cancels.
Look-alike it is NOT: a plain multiplication of two rates with no shared unit. The feature that tells them apart: the shared unit must sit on the top of one and the bottom of the other.

### Needs
- [L2.3 quotes](#l23-exchange-rates-and-directindirect-quotes): reading S(A/B) and multiplying/dividing units.
- Mine (algebra): a/b × b/c = a/c.

### Dependency flow
```mermaid
flowchart LR
  A[L2.3 unit rules] --> C[L2.7 cross rate: multiply, cancel middle]
  C --> D[L2.8 compare implied vs quoted]
  C --> E[L2.10 spreads on cross quotes]
```

### Check
> [!question]- Q: Given S(£/$) = 0.5 £ per $ and S($/€) = 1.25 $ per €. What is S(£/€)?
> A: S(£/€) = S(£/$) × S($/€) = 0.5 × 1.25 = 0.625 £ per €. The $ cancels. Tests: 8.2.2 (units cancel), 3.3.4 (known vs unknown: the cross is the unknown).

---

## L2.8 Triangular arbitrage

### Source
Class note (MD, lines 365-373): "E.g. 1.2EUR/GBP, GBP.8/\$, \$2/EUR" / "Can we make a profit w/ 10 EUR" / "That RoR is (13.34 -10)/10 = 33.4%"
PDF p. 2, section 6: "Triangular arbitrage: an arbitrage process involving three currencies — Keeps cross-rates in line with exchange rates quoted relative to the U.S. dollar — Occurs when one can trade three currencies and make a profit" / "Example. €1.2/£, €0.8/$, $2/£ / How to make a profit with €10? / Step1: sell euros, buy pounds / Step2: sell pounds, buy dollars / Step3: sell dollars, buy euros / Q1. Calculate the amount of currency you can get after each step. / Q2. What will be the rate of return after these steps?"
`L2.8.1` (MD, line 409): "**L2.8.1** **Detect** inconsistent direct and indirect prices in the same units. Buy the currency via the cheaper route and sell via the dearer route."
`L2.8.3` (MD, line 413): "**L2.8.3** **Calculate** profit $V_T-V_0$ and return $V_T/V_0-1$. **Check** the reverse loop and account for bid/ask and fees. The class-note example has inconsistent quote labels (handout: €1.2/£, €0.8/\$, \$2/£; return 33.3%, not 33.4%), so use the checked PS1 solution below."
`L2.8.4` (MD, line 415): "**L2.8.4** **Explain** arbitrage trades increase demand for cheaper routes and supply on expensive routes until the gap is removed under frictionless assumptions."
Class note (MD, line 403): "**star** STAR I could not explain this, I do not have this in the mouth."

### Short code
Cross ≠ quoted: buy via cheap route, sell via dear. Profit = V_T − V_0. Gap closes.

### Expand
- **Triangular arbitrage** = a loop through three currencies that returns to the start with more money.
- **Test:** compute the implied cross from the two legs (L2.7), compare with the quoted cross. If they differ, a loop exists.
- **Mine, the handout example in one line each (using the PDF labels):** start 10 € → divide by 1.2 €/£ = £8.333. Multiply by $2/£ = $16.667. Multiply by 0.8 €/$ = €13.333.
- **Profit:** V_T − V_0 = 13.333 − 10 = €3.333. **Return:** V_T/V_0 − 1 = 0.3333 = 33.3%. The class note's 33.4% is a rounding error (see Source errors).
- **Mine, implied vs quoted:** implied S(€/£) = 0.8 × 2 = 1.6 €/£. Quoted 1.2 €/£. The gap 1.6/1.2 = 1.333 is the same 33.3%.
- **Mechanism (L2.8.4), mine:** buying in the cheap route raises its price; selling in the dear route lowers its price. The loop shrinks until the implied cross equals the quoted cross. Frictionless means no fees or bid-ask gap in this model.

### Cue
If I see three rates and a question about profit from converting one currency around a loop, I first compute the implied cross, compare, and only then run the loop in the cheap-then-dear order.
Look-alike it is NOT: the loop that loses money. The feature that tells them apart: the reverse loop gives a loss, so check both directions and take the profitable one.

### Needs
- [L2.3 quotes](#l23-exchange-rates-and-directindirect-quotes): multiply and divide by units.
- [L2.7 cross rates](#l27-vehicle-currency-and-cross-rates): implied cross = product of two rates.
- [L2.5 % change](#l25-percentage-change-and-inverse-quotes): return = V_T/V_0 − 1 is the same form as g.

### Dependency flow
```mermaid
flowchart LR
  A[L2.3 divide and multiply] --> C[L2.8 triangular arbitrage]
  B[L2.7 implied cross] --> C
  D[L2.5 return form] --> C
  C --> E[L2.8.4 prices move until gap closes] --> F[PS1 Q2]
```

### Check
> [!question]- Q: Quotes: 1.2 €/£, 0.8 €/$, $2/£. With €10, what is the return after one full loop?
> A: £ = 10 ÷ 1.2 = 8.333. $ = 8.333 × 2 = 16.667. € = 16.667 × 0.8 = 13.333. Return = 13.333/10 − 1 = 33.3%. Tests: 8.1.3 (arithmetic), 8.4.1 (the reverse loop should show a loss: check it).

---

## L2.10 Bid-ask spreads

### Source
Class note (MD, line 433): "Bid — rate at which banks will buy the base currency. Ask — rate at which banks will sell the base currency. Bid-ask spread — 100 * (ask-bid)/midpoint."
PDF p. 2, section 7: "Bid — rate at which banks will buy the base currency / Ask — rate at which banks will sell the base currency / Bid-ask spread — 100 * (ask-bid)/midpoint: Within 5 pips (fourth decimal point in a currency quote); 0.05% - 0.07% for major currencies; Lower for extremely liquid currencies like U.S. dollar (i.e., 0.03% for $/€ exchange rate quote)"
Class note (MD, line 434): "Q: Mississippi Mud Pies, Inc. needs to buy 150 Swiss francs (CHF) to pay its Swiss chocolate supplier. Its banker quotes bid–ask rates of CHF 1.2–1.5/USD (with dollars being the base currency). What will be the dollar cost of the CHF150?"
`L2.10.1` (MD, line 436): "**L2.10.1** **Choose** the rate: the firm sells USD for CHF, so the bank buys the base currency at the bid, 1.2 CHF/USD."
`L2.10.2` (MD, line 438): "**L2.10.2** **Compute** $150/1.2=\$125$. **Spread** $100(1.5-1.2)/1.35\approx22.2\%$."

### Short code
Firm sells base: use bid. Spread = 100(ask−bid)/midpoint %.

### Expand
- **Base currency** = the currency being priced (here USD, in CHF/USD).
- **Bid** = price the bank pays to buy the base. **Ask** = price the bank charges to sell the base. Ask is the higher number on a CHF/USD quote in the usual reading, so bid 1.2 < ask 1.5 here.
- **Which price:** the firm sells USD to the bank, so the bank buys USD: use the bid, 1.2 CHF/USD.
- **Cost in USD:** CHF 150 ÷ 1.2 CHF/USD = $125.
- **Spread:** midpoint = (1.2 + 1.5)/2 = 1.35. Spread = 100 × (1.5 − 1.2)/1.35 = 22.2%.
- **Mine, the PDF typical spreads:** majors about 0.05–0.07% (5 pips is the fourth decimal). This is PDF-only; not in the MD unit text.

### Cue
If I see "bid" and "ask" with a firm buying or selling, I ask: which side does the bank take? Firm sells base → bank buys base → bid.
Look-alike it is NOT: the ask. Using it gives 150/1.5 = $100, which is wrong for this trade. The feature that tells them apart: the direction of the firm's trade.

### Needs
- [L2.3 quotes](#l23-exchange-rates-and-directindirect-quotes): dividing CHF by a CHF/USD rate gives USD.
- [L2.5 % change](#l25-percentage-change-and-inverse-quotes): spread is a percentage of a midpoint.

### Dependency flow
```mermaid
flowchart LR
  A[L2.3 divide rule] --> C[L2.10 choose bid or ask]
  B[L2.5 percent of base] --> D[L2.10 spread %]
  C --> D
  D --> E[cost of trading vs mid rate]
```

### Check
> [!question]- Q: A firm must sell USD to get CHF 150. Quote is CHF 1.2–1.5/USD. Cost in USD, and spread?
> A: Use bid 1.2: $125. Spread: 100 × 0.3 / 1.35 = 22.2%. Tests: 3.3.5 (given vs derived), 8.3.3 (magnitude: 22% is large for a major currency, which the PDF says is about 0.05%: so this quote is an illustrative wide spread).

---

## L2.11 Real effective exchange rate (REER)

### Source
Class note (MD, lines 444-445): "Real effective exchange rate (REER): the weighted average of a country's currency in relation to an index or basket of other major currencies." / "Example: Suppose the US accounts for 60% of the UK's total manufacturing trade, and Japan accounts for 40%. If the pound appreciates by 20% relative to the dollar and depreciates by 30% relative to the yen, by how much has the REER of the pound changed?"
PDF p. 2, section 8: "Real effective exchange rate (REER): the weighted average of a country's currency in relation to an index or basket of other major currencies." / Same example.
`L2.11.1` (MD, line 447): "**L2.11.1** **Weight** each bilateral change by trade share and add: $0.6(+20\%)+0.4(-30\%)=0\%$."

### Short code
REER: trade-weighted sum of % changes. 0.6(+20)+0.4(−30)=0.

### Expand
- **REER** = a single index for a currency against a basket, weighted by trade share.
- **Bilateral change** = one % change against one partner currency (from L2.5).
- **Weights** must add to 1 (60% + 40% = 100%).
- **Mine, worked:** 0.6 × (+20%) = +12%. 0.4 × (−30%) = −12%. Sum = 0%. The pound's effective value is unchanged.
- **Mine, limitation:** this adds nominal % changes. A true REER also adjusts for price levels (real). The source text says "real" but the example does not show a price adjustment. Flag this (see Source errors).

### Cue
If I see "weighted average" of several currencies and a trade share, I multiply each % change by its weight and add.
Look-alike it is NOT: a simple average. A simple average gives (20 − 30)/2 = −5%, which is wrong here. The feature that tells them apart: the question gives trade shares.

### Needs
- [L2.5 % change](#l25-percentage-change-and-inverse-quotes): each bilateral term is a % change.
- [L2.4 appreciation](#l24-appreciation-depreciation-devaluation-and-trade): the signs (+ for appreciate, − for depreciate against each partner).
- Mine (algebra): REER change = Σ w_i × g_i, with Σ w_i = 1.

### Dependency flow
```mermaid
flowchart LR
  A[L2.4 signs] --> C[L2.11 weighted sum]
  B[L2.5 % changes] --> C
  C --> D[REER: effective value of a currency]
```

### Check
> [!question]- Q: Shares 0.5 US and 0.5 Japan. Pound +20% vs $, −30% vs yen. REER change?
> A: 0.5(+20) + 0.5(−30) = 10 − 15 = −5%. Tests: 8.4.1 (alternative method: the simple average gives −5% too, here), 4.3.3 (this is a nominal approximation, not an exact REER).

---

## PS1 Q1: Currency appreciation and exports

### Problem text (verbatim, MD lines 1050-1054)
> A US manufacturer exports machinery priced at $150,000. January 1: $1.50/£. June 1: $1.20/£.
> 1. Calculate percentage change for the denominator currency.
> 2. Did GBP appreciate or depreciate? What happened to USD?
> 3. Calculate the machine's cost in GBP on each date.
> 4. Explain effects on US export competitiveness.

### Same problem in math notation
Let $P = \$150{,}000$, $S_0 = 1.50\ \$/\text{£}$ (January), $S_1 = 1.20\ \$/\text{£}$ (June).
$$g = \frac{S_1 - S_0}{S_0}, \qquad \text{cost}_t = \frac{P}{S_t}\ \text{(in £)}.$$

### Symbols and terms (in words)
- **$P$** = the fixed dollar price of the machine: $150,000. It does not change; the exporter does not change it.
- **$S_0$** = the January quote: dollars needed to buy one pound, 1.50.
- **$S_1$** = the June quote: dollars needed to buy one pound, 1.20.
- **$g$** = percentage change of the rate, measured in the denominator currency (£).
- **Denominator** = the currency after the slash (£ in $/£).
- **Appreciate / depreciate** = the market value of £ rises / falls against $.
- **Competitiveness** = how cheap an export looks to foreign buyers.

### Given / Unknown
- **Given:** $S_0 = 1.50$, $S_1 = 1.20$ (both $/£), $P = 150{,}000$ $.
- **Unknown:** $g$ (for £); the direction for £ and $; the £ cost on each date; the effect on competitiveness.
- **Given vs derived:** given = the three numbers. Derived = $g$, $g_{inverse}$, and £ costs.

### Cue
If I see "percentage change" and a rate in the denominator currency, use the L2.5 formula directly.
If I am asked about the other currency, invert first.
Look-alike it is NOT: a direct price change, which the exporter does not face. The feature that tells them apart: the dollar price $P$ is fixed.

### Method options
1. **Direct formula on $S$:** g = (S1 − S0)/S0 gives the £ change. Chosen for Q1.1 (the question says "denominator currency").
2. **Invert then apply formula:** for the USD change (Q2). Chosen for the USD part.
3. **Ask the price in £ each date:** $P/S_t$. Chosen for Q3.
Why: the question states which currency to measure, so no inversion is needed for step 1.

### Prerequisite math (written out)
- Percentage change: g = (S1 − S0)/S0.
- Inverse: S_inv = 1/S. Then g_inv = (1/S1 − 1/S0)/(1/S0) = S0/S1 − 1.
- Cost in £: £ = $ ÷ ($ per £). Division, as in L2.3.

### Steps (given → what changes → what the next step receives)
1. **Q1, £ change.** Given $S_0 = 1.50$, $S_1 = 1.20$. Change: subtract, divide by $S_0$. Result: $g = (1.20 − 1.50)/1.50 = −0.20 = −20\%$. Next step receives: g = −20%.
2. **Q2, £ and $ direction.** Given g = −20%. The sign is negative, so £ depreciates; the $ appreciates. For the $ size: invert both rates to get £ per $: 1/1.50 = 0.6667 £/$ (January) and 1/1.20 = 0.8333 £/$ (June). Change: (0.8333 − 0.6667)/0.6667 = +25%. Next step receives: $ +25%, £ −20%.
3. **Q3, £ cost.** Given $P = 150{,}000$. January: $150{,}000 ÷ 1.50 = £100{,}000$. June: $150{,}000 ÷ 1.20 = £125{,}000$. Next step receives: £ cost rose from 100,000 to 125,000 (+25%).
4. **Q4, competitiveness.** UK buyers pay 25% more pounds for the same machine, so the US export looks more expensive in £. Holding other things equal, competitiveness falls.

### Verification
- **Units:** $S$ is $/£; $P/S$ gives $ ÷ ($/£) = £. Correct.
- **Sign:** £ fell, so g < 0 (−20%). £ costs rose, consistent with £ falling in value. Correct.
- **Size:** the £ fell 20%, but the $ rose 25%. Different bases: 20% ≠ 25%. Expected (Failure mode below).
- **Second route:** £ cost via the inverted rate: $150{,}000 × (1/1.20) = £125{,}000. Matches Step 3. Also 125{,}000/100{,}000 − 1 = +25% matches the $ inverse change.
- **Failure mode (source):** 20% depreciation is not the inverse currency's 20% appreciation; their bases differ.

### Variants the exam could ask
- **June rate 1.80 $/£ instead.** g = (1.80 − 1.50)/1.50 = +20%: £ appreciates. $: (1/1.80 − 1/1.50)/(1/1.50) = (0.5556 − 0.6667)/0.6667 = −16.67%: $ depreciates. £ cost = 150,000/1.80 = £83,333.33. Exports cheaper in £. (Matches the source transfer drill.)
- **Solve for the June rate** given a cost of £110,000: S1 = 150,000/110,000 = 1.3636 $/£. Same division as Step 3, rearranged.
- **Flip the quote** to £/$ (0.6667 £/$ then 0.8333 £/$): the sign of the £-denominator change flips because the base changed. Use the inverse formula, not −g.

---

## PS1 Q2: Triangular arbitrage (CAD, MXN, USD)

### Problem text (verbatim, MD line 1081)
> Quotes: USD 0.804/CAD; MXN 7.432/CAD; MXN 8.415/USD. Is there an arbitrage opportunity? If so, how would you exploit it?

### Same problem in math notation
Let
$$S_{\$/C} = 0.804\ \tfrac{\$}{C\$}, \qquad S_{\text{MXN}/C} = 7.432\ \tfrac{\text{MXN}}{C\$}, \qquad S_{\text{MXN}/\$} = 8.415\ \tfrac{\text{MXN}}{\$}.$$

### Symbols and terms (in words)
- **C$ (CAD)** = Canadian dollar. **$ (USD)** = US dollar. **MXN** = Mexican peso.
- **$S_{\$/C}$** = US dollars per one Canadian dollar (0.804).
- **$S_{\text{MXN}/C}$** = pesos per one Canadian dollar, direct (7.432).
- **$S_{\text{MXN}/\$}$** = pesos per one US dollar (8.415).
- **Direct price** = MXN per CAD as quoted. **Indirect price** = the same pair built through USD.
- **Arbitrage** = a loop that ends with more money than it started with, with no risk.

### Given / Unknown
- **Given:** the three quotes above.
- **Unknown:** whether a loop exists; which loop; its profit and return.
- **Given vs derived:** given = three rates. Derived = indirect cross, both loop balances, profit, return.

### Cue
If I see three currencies and quotes that form a triangle, and am asked for profit, I first compare a direct price with an indirect price built from the other two.
Look-alike it is NOT: a plain currency conversion. The feature that tells them apart: the two prices of the same pair disagree.

### Method options
1. **Compare direct vs indirect price** of CAD in MXN. Chosen: it tests existence in one step.
2. **Run both loops** and compare balances. Chosen as the check.
3. **Memorize the loop order.** Rejected: the source's failure mode. Units decide the loop.

### Prerequisite math (written out)
- Indirect cross: S(MXN/C) = S(MXN/$) × S($/C), using the L2.7 rule. Units: MXN/$ × $/C$ = MXN/C$; $ cancels.
- Return: V_T/V_0 − 1.
- Converting: amount × rate (multiply) or amount ÷ rate (divide), per L2.3.

### Steps
1. **Compare two prices of CAD in MXN.** Indirect: $8.415 × 0.804 = 6.76566$ MXN per CAD. Direct: 7.432 MXN per CAD. Indirect is lower, so CAD is cheap via USD and dear directly. Next step receives: buy CAD via USD, sell CAD directly for MXN.
2. **Loop balance, start 6.76566 MXN.** Buy USD: 6.76566 ÷ 8.415 = 0.804 USD. Buy CAD: 0.804 USD ÷ 0.804 = 1 CAD. Sell CAD: 1 × 7.432 = 7.432 MXN. Next step receives: 7.432 MXN.
3. **Profit.** $\Pi = 7.432 − 6.76566 = 0.66634$ MXN.
4. **Return.** $r = 7.432/6.76566 − 1 = 9.849\%$. Source key says "approximately 9.8%" (see Source errors: 9.85% exact to two decimals).

### Verification
- **Units:** MXN → (÷ MXN/$) → $ → (÷ $/C$) → C$ → (× MXN/C$) → MXN. Each step cancels the previous unit. Correct.
- **Sign:** profit is positive, so the loop is profitable. Correct direction (see Step 1).
- **Size:** about 10% in a single loop is large for real markets; treat as an exam number, and note that fees and bid-ask would shrink it (L2.8.3).
- **Second route (reverse loop from CAD):** start 1 C$ → × 7.432 = 7.432 MXN → ÷ 8.415 = 0.88318 USD → ÷ 0.804 = 1.09849 C$. Return = 9.849%. Same loop, different start: matches.
- **Test on the reverse loop of the opposite direction** (buy CAD directly with MXN, sell via USD): the balance falls below 1 when the direct price is dear. This is the "reverse triangle loses money" in the source key.

### Variants the exam could ask
- **Direct price becomes 6.50 MXN/CAD.** Indirect (6.76566) is now dearer than direct (6.50). Direction reverses: buy CAD directly with MXN at 6.50, sell CAD for USD at 0.804, buy MXN with USD at 8.415. Return = 6.76566/6.50 − 1 = 4.087%. (Matches the source transfer drill.) Why: the cheap route is now the direct price, so the loop starts with MXN and runs the other way.
- **Where arbitrage disappears:** the loop has zero profit when the direct price equals the indirect price, 6.76566 MXN per CAD (L2.8.4: the gap closes).

---

## Source errors and suspect items (schema 1.7)

Flagged, not silently fixed. Each item names the source, what it says, and what I believe is correct.

1. **L2.8 class note, labels and return.** MD line 365: "E.g. 1.2EUR/GBP, GBP.8/\$, \$2/EUR"; MD line 373: "(13.34 -10)/10 = 33.4%". The PDF (p. 2, section 6) gives €1.2/£, €0.8/$, $2/£. Correct: the handout labels are right. The return is 33.33%: 13.333/10 − 1. The class-note 33.4% is a rounding error. (L2.8.3 already says use the handout values.)
2. **L2.8 class note, triangle formulas.** MD lines 379 and 385: "EUR/\$ < EUR/\$ * \$/GBP" and "EUR/USD > EUR/USD > USD / GBP". Both are garbled: the intended identity is S(€/£) = S(€/$) × S($/£). The PDF line "e/£̸= e/$ * $/£" has a stray combining slash; read it as €/£ = €/$ × $/£.
3. **L2.2 Option definition.** MD line 127: "exchange money at a pre-agreed whose payoff over time..." is missing words. The PDF gives "exchange money at a pre-agreed exchange rate on a specified date" and separately defines derivatives. Use the PDF wording.
4. **L2.3 yen/yuan mix-up.** MD line 152: "If it takes 100 yuan to purchase 1 dollar"; line 153: "\# 100 / \$" with "Here the Hash is the placeholder for the Yuen symbol"; line 159: "Read as 100 Yen a dollar". The currency is inconsistent (yuan vs yen). The PDF uses ¥100/$. Read it as yuan or yen consistently; the number 100 per dollar is the only fact.
5. **L2.4 shirt example.** MD lines 209-213 use "100 yen" for a Chinese shirt; the currency is the yuan. The MD line 197 "So the Yen is revalued" in a Chinese context is also a yen/yuan slip. The arithmetic (100/4 = 25, 100/5 = 20) is correct.
6. **L2.3 euro quotes.** MD lines 172-174 match PDF Q1 and Q2 (£0.9/€ and €2/£). Not an error; listed so it is not confused with item 4.
7. **L2.6 unverified claims (class notes, MD lines 265-300).** Brexit "lost 16% of its value" (MD line 269); "The Dollar's plunge, -10.8%" (line 292); "estimated cost of tariffs... 1.1k to 1.8k annually per household" (line 309); "25% tarrifs" on steel and aluminum (line 307); "Dollar and Yuan lost around 10%" (line 279). I have not verified these figures. The MD's own L2.6.3 says they are not independently verified. Check before citing.
8. **L2.6 trade war date.** MD line 276: "In April 2024, the trade war 2 started in Trump's presidency." The MD correction (L2.6.3) says it began in 2025. I agree with the correction from general knowledge; I have not re-checked a primary source.
9. **L2.6 garbled currency value.** MD line 325: "If look forward 1 dollar is about 6.8-6.7 to USD." Probably "to yuan" (CNY per USD). Also a time-dependent figure; do not use without a dated source.
10. **L2.7 USD share.** MD line 347: "USD is 90% of all transactions." PDF p. 2: "U.S. Dollar (89% of all transactions)." The two sources disagree by one point. The share is a survey figure that depends on how it is counted; verify the survey before citing either number.
11. **L2.11 REER definition vs example.** The definition says "real", but the example (MD line 445; PDF p. 2) uses nominal % changes with trade weights and no price-level adjustment. The example is a nominal effective-rate approximation. Flagged in L2.11 (mine).
12. **PS1 Q2 rounding.** MD line 1097 (key): "approximately 9.8%". Exact value is 9.849%, which is 9.85% to two decimals. Use 9.85% in exam answers.
13. **L2.10 pips.** PDF p. 2: "Within 5 pips (fourth decimal point in a currency quote)". This is PDF-only (not in the MD unit text). Not an error; flagged because the MD does not contain it.

## Source-check table (what I verified by hand)

| Item | Source value | My check | Result |
|---|---|---|---|
| L2.5 example (2 → 2.5 $/£) | +25%; inverse −20% | (2.5−2)/2 = 0.25; (0.4−0.5)/0.5 = −0.20 | Holds |
| L2.10 bid-ask | $125; 22.2% | 150/1.2 = 125; 100(0.3)/1.35 = 22.2 | Holds |
| L2.11 REER | 0% | 0.6×20 + 0.4×(−30) = 0 | Holds |
| L2.8 return | 33.3% (handout) / 33.4% (class) | 13.333/10 − 1 = 33.33% | Handout holds; class is rounding |
| PS1 Q1 £ cost | £100,000 → £125,000 | 150,000/1.5; 150,000/1.2 | Holds |
| PS1 Q1 $ change | +25% | (1/1.2 − 1/1.5)/(1/1.5) | Holds |
| PS1 Q2 indirect | 6.76566 | 8.415 × 0.804 | Holds |
| PS1 Q2 return | 9.8% key | 7.432/6.76566 − 1 = 9.849% | Holds, round to 9.85 |
| PS1 Q2 transfer | 4.087% | 6.76566/6.50 − 1 = 4.087% | Holds |
| PS1 Q1 transfer | £83,333.33; −16.67% | 150,000/1.8; (0.5556−0.6667)/0.6667 | Holds |
| L2.7 cross example (S(£/€)) | from 0.5 and 1.25 | 0.5 × 1.25 = 0.625 | Mine, arithmetic only |
