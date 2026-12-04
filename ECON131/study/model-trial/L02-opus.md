---
type: lecture-study
course: "ECON 131"
lecture: 2
title: "Exchange Rates"
sources:
  - "files/lectures/L02 MD - Exchange Rates.md (units L2.1-L2.11, PS1 Q1-Q2; class notes = 'MD')"
  - "files/lectures/L02 PDF - Exchange Rates.pdf (2-page handout; 'PDF p.1', 'PDF p.2'; read with pdftotext, the euro sign extracts as 'e' and is restored here as €)"
schema: "study/validation/schema.json"
model: opus
status: draft
---
# ECON 131 Lecture 2: Exchange Rates (study rewrite)

How to read this file:
- `> quote` blocks are the source, verbatim, with locator. "PDF p.N §k" = handout page N, section k. "MD L2.x" = the class-note block under that unit.
- **Mine:** marks anything that is not in the source (short codes, expansions, cues, worked steps, checks).
- **Source flag:** marks a suspected source error. It is never silently fixed.
- Checks: the answer is in a collapsed callout. The ids listed are the schema requirements the check is meant to give evidence for. Nothing here is marked learned; only your unaided answers count.
- Notation used everywhere (**Mine**, repeated inside every item): $S_{A/B}$ = an exchange rate = how many units of currency A one unit of currency B costs. B (bottom) is the currency being priced; A (top) is the currency you pay with.

Contents: [[#L2.1 FX market structure]] · [[#L2.2 Instruments]] · [[#L2.3 Exchange rates and direct-indirect quotes]] · [[#L2.3-P Travel problem]] · [[#L2.4 Appreciation depreciation devaluation and trade]] · [[#L2.4-P Shirt price problem]] · [[#L2.5 Percentage change and inverse quotes]] · [[#L2.5-P Dollar-pound percentage change]] · [[#L2.6 Market shocks and policy actions]] · [[#L2.7 Vehicle currency and cross rates]] · [[#L2.8 Triangular arbitrage]] · [[#L2.8-P Euro-pound-dollar triangle]] · [[#L2.9 Kimchi premium and capital controls]] · [[#L2.10 Bid-ask spreads]] · [[#L2.10-P Mississippi Mud Pies]] · [[#L2.11 Real effective exchange rate (REER)]] · [[#L2.11-P Pound REER]] · [[#PS1 Q1 Currency appreciation and exports]] · [[#PS1 Q2 Triangular arbitrage]] · [[#Source errors found]]

Skipped on purpose: the Bitcoin aside, crypto-vs-FX comparison, Bitcoin incentives/supply, and "My argument" sections of the MD (MD lines 778-1034).

---

## L2.1 FX market structure

**Source**

> 1. Foreign exchange market (also called Forex, FX, or currency market)
> A global decentralized market for the trading of currencies. This includes all aspects of buying, selling and exchanging currencies at current or determined prices.
> Features
> over-the-counter market
> huge trading volume
> geographical dispersion
> continuous operation
> low margins of profit
>
> Participants
> Main participants: large international banks
> Other participants: central banks, multinational companies, smaller institutional investors

(PDF p.1 §1)

> FOREX market done w/o any authorities involved btw two parties as opposed to on a centralized exchange = 'over the counter'
> Centralized Exchange - Do need a centralized authority to allow for the exchange of assets
> [...]
> Homogeneous is a euro by whomever trades it. There's hardly no ability to find competitive advantage as there are homogenous goods. There is no advantage in a euro from one compared to another.
> [...]
> Business realationsships make the reality of the interbank advantage and not a uniquness in goods

(MD L2.1, excerpt)

**Short code (Mine):** FX = OTC, no center. Big vol, spread out, 24h, thin margins. Banks lead.

**Expand (Mine)**
- *OTC, no center:* trades happen directly between two parties (dealer network), not on one exchange like the NYSE.
- *Big vol:* turnover is measured in trillions of dollars.
- *Spread out, 24h:* dealers sit in many cities and time zones, so somewhere is always open.
- *Thin margins:* a euro is a euro from any bank (homogeneous good), so banks compete on price and relationships; profit per trade is small.
- *Banks lead:* large international banks are the main (wholesale, "interbank") participants. Others: central banks (policy), multinational companies (business across borders), smaller institutional investors such as hedge funds (speculation).

**Cue (Mine):** If I see "who trades FX and where" and am asked to describe the market, I list the 5 features and 4 participant types. **Not** a centralized exchange (NYSE): the tell is whether there is one central venue/authority matching trades.

**Needs:** none inside this lecture. (Mine: "currency" = a country's money; "exchange" = swapping one for another.)

**Dependency flow**
```mermaid
graph LR
  A["currency = a country's money"] --> B["L2.1 FX market: OTC, 5 features, participants"]
  B --> C["L2.2 instruments traded in it"]
  B --> D["L2.3 the price: exchange rate"]
```

> [!question]- Check: name the five features of the FX market and the main participant.
> > [!success]- Answer
> > OTC; huge volume; geographically dispersed; continuous operation; low profit margins. Main: large international banks (others: central banks, MNCs, smaller institutional investors).
>
> Tests: 10.1.1, 10.1.2, 10.1.3

---

## L2.2 Instruments

**Source**

> 2. Financial instruments:
> Spot
> Two parties have an "immediate exchange" between two currencies.
> Forward
> A buyer and seller agree at an exchange rate for some date in the future.
> Swap
> Two parties exchange currencies for a certain length of time and agree to reverse the transaction at a later date.
> Option
> The owner has the right but not the obligation to exchange money at a pre-agreed exchange rate on a specified date.
> Note: Forwards, options, and swaps are types of derivative security: an investment whose payoff over time is derived from the performance of underlying assets.

(PDF p.1 §2)

> We sign a contract to sell in 10 days at 1to1 euro to dollar regardless of the future exchange rate.

(MD L2.2, forward example)

**Source flag:** MD nests "Forward" under "Spot Trading" and merges the option definition with the derivative definition ("...pre-agreed whose payoff over time is derived..."). The PDF keeps them separate: four instruments, and a separate note that three of them are derivatives. Follow the PDF.

**Short code (Mine):** Spot now. Fwd: lock rate, deliver later. Swap: trade now, undo later. Option: right, no must.

**Expand (Mine)**
- *Spot now:* currencies change hands immediately at today's rate.
- *Fwd lock, later:* rate agreed today, exchange happens on a future date; both sides are bound.
- *Swap:* exchange now, reverse the exchange at a set later date.
- *Option right, no must:* holder may exchange at a pre-agreed rate on a set date, but does not have to.
- *Derivative:* forward, swap, option. Their payoff comes from an underlying asset (here the exchange rate). Spot is not a derivative.

**Cue (Mine):** If I see a contract description and am asked which instrument, I check (1) when the exchange happens, (2) is it binding, (3) is it reversed later. **Forward vs option:** both fix a future rate; forward = obligation, option = right only. **Forward vs swap:** a swap has two exchanges (now and reverse later); a forward has one (later).

**Needs:** [[#L2.1 FX market structure]]: FX is an OTC market where currencies trade between banks, firms, central banks and investors.

**Dependency flow**
```mermaid
graph LR
  A["L2.1 FX market"] --> B["L2.2 spot, forward, swap, option"]
  B --> C["later lectures: forward rates, CIP, option pricing"]
```

> [!question]- Check: a firm agrees today to buy €1m in 90 days at $1.10/€ and must go through with it. Which instrument? What changes if it may walk away?
> > [!success]- Answer
> > Forward (binding, single future exchange). If it may walk away: option (right, not obligation). Both are derivatives.
>
> Tests: 10.1.1, 10.1.2, 10.5.1

---

## L2.3 Exchange rates and direct-indirect quotes

**Source**

> 3. Exchange rate: price of one currency in terms of another
> Direct — quoting with domestic currency first, i.e., numerator of fraction $.01/ ¥
> Indirect — quoting foreign currency first ¥100/$

(PDF p.1 §3)

> If it takes 100 yuan to purchase 1 dollar
> \# 100 / \$
> Here the Hash is the placeholder for the Yuen symbol
> Some textbooks put numbers in front of the symbol but our convention for this course is the symbol first
> Read as 100 Yen a dollar

(MD L2.3)

**Source flag:** MD switches between yuan and yen for the same quote ("100 yuan ... Read as 100 Yen a dollar"). They are different currencies (CNY, JPY) that share the ¥ sign. The PDF example uses ¥ only.

**Short code (Mine):** Rate = price of bottom cur in top cur. Direct: home on top.

**Expand (Mine)**
- *Price of bottom in top:* $S_{A/B}$ = units of A per 1 B. "¥100/$" = one dollar costs 100 yen.
- *Symbol first:* course convention writes "¥100/$", not "100¥/$".
- *Direct:* home (domestic) currency in the numerator; it is the home-currency price of one foreign unit. For a US resident: $0.01/¥.
- *Indirect:* foreign currency in the numerator. For a US resident: ¥100/$.
- *Flip:* the two are reciprocals. $S_{B/A} = 1/S_{A/B}$: $1/100 = 0.01$.
- *Convert:* have B, want A: multiply by $S_{A/B}$. Have A, want B: divide by $S_{A/B}$. Units must cancel.

**Cue (Mine):** If I see a quote and am asked "direct or indirect", I first ask "whose home?", then check whether home currency is on top. **Not** "bigger number = direct": the size tells nothing; the position of the home currency does.

**Needs:** [[#L2.1 FX market structure]]: FX is where currencies are traded; the exchange rate is the price there.

**Dependency flow**
```mermaid
graph LR
  A["L2.1 FX market"] --> B["L2.3 rate = price; direct vs indirect; invert"]
  B --> C["L2.3-P travel problem"]
  B --> D["L2.4 appreciation / devaluation"]
  B --> E["L2.5 percentage change"]
  B --> F["L2.7 cross rates"]
```

> [!question]- Check: you live in Japan. Is $0.01/¥ direct or indirect? Write its reciprocal.
> > [!success]- Answer
> > Home = yen; yen is in the denominator, so it is indirect for you. Reciprocal: ¥100/$ (direct for you).
>
> Tests: 10.1.2, 10.3.2, 10.3.3

---

## L2.3-P Travel problem

**1. Problem text (verbatim, PDF p.1 §3)**

> Suppose you were in the United Kingdom, and you wanted to travel to Germany. If you thought you might need 1,000 euros on your trip, you would inquire: "How many pounds does it take to purchase 1,000 euros?"
> Q1: If the pound price of Euro is £0.9/€, what is the answer to the question?
> Q2: If the exchange rate is instead €2/£, what is the answer to the question?

**2. Math notation (Mine)**
$$\text{Q1: } P_{\pounds} = 1000\,\text{€}\times S_{\pounds/\text{€}},\quad S_{\pounds/\text{€}}=0.9 \qquad \text{Q2: } P_{\pounds} = \frac{1000\,\text{€}}{S_{\text{€}/\pounds}},\quad S_{\text{€}/\pounds}=2$$

**3. Symbols and terms (Mine)**
- £ = British pound (GBP), the home currency here. € = euro (EUR), the foreign currency.
- $S_{\pounds/\text{€}}$ = pounds per one euro (price of one euro in pounds). For a UK resident this is a **direct** quote (home currency on top).
- $S_{\text{€}/\pounds}$ = euros per one pound. For a UK resident this is an **indirect** quote.
- $P_{\pounds}$ = the number of pounds needed (the unknown).

**4. Given / Unknown:** Given: need €1,000; Q1 rate £0.9/€; Q2 rate €2/£. Unknown: pounds needed, $P_{\pounds}$.

**5. Cue:** "how many X to buy N of Y" with a rate = a currency conversion. Could be confused with a percentage-change problem (that has two rates, old and new; here each question has one rate).

**6. Methods:** (a) unit cancellation: multiply or divide so the unwanted unit cancels; (b) invert the quote first so it is in £/€, then always multiply. Chosen: (a), because it works for any quote direction and checks itself.

**7. Prerequisite math**
- A rate is a fraction with units: $0.9\,\frac{\pounds}{\text{€}}$.
- Multiplying €·(£/€): € cancels, leaving £.
- Dividing € by (€/£): $\text{€}\div\frac{\text{€}}{\pounds}=\text{€}\times\frac{\pounds}{\text{€}}=\pounds$.
- Reciprocal: $\frac{1}{2}=0.5$, so €2/£ = £0.5/€.

**8. Steps**
- Q1. Given 1000 € and 0.9 £/€. Change: multiply, € cancels. $1000\times0.9=900$. Result: **£900**.
- Q2. Given 1000 € and 2 €/£. Change: divide, € cancels. $1000/2=500$. Result: **£500**.

**9. Verification**
- Units: both answers come out in £. ✓
- Second route Q2: invert to £0.5/€, then $1000\times0.5=500$. ✓
- Size: Q1 a euro costs less than a pound (0.9), so fewer pounds than euros (900 < 1000). Q2 a euro costs half a pound, so 500. ✓

**10. Variants (Mine)**
- Ask for euros from £900 at £0.9/€: divide, $900/0.9=1000$ €.
- Ask "is the quote direct?": Q1 direct for a UK resident, Q2 indirect; for a German resident it flips.
- Ask for the rate: $S=P_{\pounds}/1000$.

> [!question]- Check: at €1.25/£, how many pounds buy €1,000?
> > [!success]- Answer
> > Divide: 1000/1.25 = £800. Units: € ÷ (€/£) = £.
>
> Tests: 10.2.2, 10.2.3, 10.3.2

---

## L2.4 Appreciation depreciation devaluation and trade

**Source**

> 4. Describing changes in exchange rates:
> Appreciate/depreciate — the value of a currency increases/decreases in terms of another
> Devalue/Revalue — the value of a currency is changed by the domestic government

(PDF p.2 §4)

> With devlauations, exports cheaper and imports become more expensive
>
> With revaluations, exports costlier and imports cheaper
> [...]
> This strategy is closely linked to its exports oriented industrial strategy
> [...]
> Now the exchange rate is under 'managed floating'
> It is no-longer compleletly fixed

(MD L2.4)

**Source flag:** MD says "TRANSITIVE OBVIOUSLY - Relative to #" (likely meant "relative"); "If China is lowering the supply so the Yen is revalued" (China's currency is the yuan/renminbi, not the yen); "In this context devalue would be a better value" is garbled. Use the PDF definitions.

**Short code (Mine):** Mkt moves: apprec/deprec. Govt moves: reval/deval. Weak cur: exports cheap, imports dear.

**Expand (Mine)**
- *Market:* in a floating currency, supply and demand move the value: appreciate (up) / depreciate (down).
- *Government:* in a fixed or pegged currency, the government (central bank) changes the value: revalue (up) / devalue (down).
- *Weak currency (depreciation or devaluation):* foreigners need less of their money to buy your goods, so your exports are cheaper abroad; your imports cost more of your money.
- *Strong currency (appreciation or revaluation):* the reverse.
- *Held fixed:* the goods' home-currency prices are assumed unchanged.
- *China:* used a weak currency to support an export-led strategy; now "managed floating" (market-driven within official limits).

**Cue (Mine):** If I see a currency's value change and am asked to name it, I ask "who moved it?" Market = (ap/de)preciation; government in a peg = (re/de)valuation. Look-alike: both "devaluation" and "depreciation" mean weaker; the tell is the actor.

**Needs**
- [[#L2.3 Exchange rates and direct-indirect quotes]]: $S_{A/B}$ = price of one B in A; invert with $1/S$; multiply/divide so units cancel.

**Dependency flow**
```mermaid
graph LR
  A["L2.3 rate as a price"] --> B["L2.4 apprec/deprec vs reval/deval; trade effect"]
  B --> C["L2.4-P shirt price"]
  B --> D["L2.5 size of the change"]
  B --> E["L2.6 shocks vs policy"]
  B --> F["PS1 Q1 exports"]
```

> [!question]- Check: a central bank in a peg lowers its currency's official value. Name it and give the two trade effects.
> > [!success]- Answer
> > Devaluation. Exports cheaper to foreigners; imports more expensive at home (home-currency goods prices held fixed).
>
> Tests: 10.1.2, 10.5.1, 10.4.1

---

## L2.4-P Shirt price problem

**1. Problem text (verbatim, MD L2.4)**

> Suppose China exports a shirt to the US, the original price is 100 yen in China
> IF the exchange rate is 4 yen per dollar then the price of the shirt will be 100 yen divided by 4 yen per dollar = 25 dollars
> Under 5 yen/dollar 100 // 5 yen/dollar = \$20

**Source flag:** "yen" should be yuan (CNY), China's currency. The arithmetic is unaffected. (Mine: these rates are illustrative, not real CNY rates.)

**2. Math notation (Mine)**
$$P_{\$}=\frac{P_{\text{CNY}}}{S_{\text{CNY}/\$}},\qquad P_{\text{CNY}}=100,\ S_0=4,\ S_1=5$$

**3. Symbols and terms (Mine)**
- CNY = Chinese yuan; $ = US dollar.
- $P_{\text{CNY}}$ = shirt's price in China in yuan, held fixed at 100.
- $S_{\text{CNY}/\$}$ = yuan per one dollar (the price of a dollar in yuan). $S_0$ = before, $S_1$ = after.
- $P_{\$}$ = the shirt's price to a US buyer in dollars.
- Devaluation = government lowers its currency's value; depreciation = market does.

**4. Given / Unknown:** Given $P_{\text{CNY}}=100$, $S_0=4$, $S_1=5$. Unknown $P_{\$}$ at each rate.

**5. Cue:** "home price fixed, rate changes, price abroad?" = convert with the rate. Confusable with percentage change of the rate (L2.5), which asks about the rate, not the goods price.

**6. Methods:** (a) divide by CNY/$; (b) invert to $/CNY (0.25, 0.20) and multiply. Chosen (a): matches the source.

**7. Prerequisite math:** $\text{CNY}\div\frac{\text{CNY}}{\$}=\text{CNY}\times\frac{\$}{\text{CNY}}=\$$. A bigger divisor gives a smaller result.

**8. Steps**
- Given 100 CNY, 4 CNY/$. Divide: $100/4=25$. Result $25.
- Given 100 CNY, 5 CNY/$. Divide: $100/5=20$. Result $20.
- Next step receives: the dollar price fell from $25 to $20, i.e. $(20-25)/25=-20\%$.
- Interpretation: 4 → 5 CNY/$ means a dollar costs more yuan, so the yuan is weaker; if the government did it, it is a devaluation. The export is cheaper in the US.

**9. Verification**
- Units: CNY ÷ (CNY/$) = $. ✓
- Second route: $0.20\,\$/\text{CNY}\times100=20$. ✓
- Sign: weaker yuan → cheaper export. Matches the L2.4 claim. ✓

**10. Variants (Mine)**
- Rate goes 5 → 4 (revaluation): $20 → $25, export dearer.
- Solve for the rate that makes the shirt $10: $S=100/10=10$ CNY/$.
- Quote given as $/CNY: multiply instead of divide.

> [!question]- Check: the shirt costs 120 CNY; the rate moves from 6 to 8 CNY/$. Dollar prices before and after, and the name of the move if the government did it?
> > [!success]- Answer
> > $20 → $15. Yuan weaker: devaluation. Export cheaper in the US.
>
> Tests: 10.2.3, 10.3.1, 10.4.1

---

## L2.5 Percentage change and inverse quotes

**Source**

> Rate: (new - old)/old — referring to the currency in the denominator of the exchange rate (for $/£- we're talking about £)

(PDF p.2 §4)

> Quanitifying rate of change  (new-old/old)
> e.g.
> 2\$/GBP -> \$2.5/GBP
> ( (2.5/GBP - \$2/GBP)/ \$2/GBP ) - 25%
> GBP appreciates to \$ by 25%
> So \$2/GBP = GBP .5/\$
> \$2.5/GBP = GBP .4 / \$
> .4GBP/\$ - .5GBP/\$) / .5GBP/\$ = -20%
> Interpret this as the dollar depreciates to GBP by 20%

(MD L2.5)

**Short code (Mine):** %Δ = (new−old)/old, for the bottom cur. Other cur: flip first.

**Expand (Mine)**
- *(new−old)/old:* subtract old rate from new rate, divide by old rate. Both rates in the same units.
- *Bottom currency:* the answer describes the currency in the denominator. For $/£ the result is about the pound.
- *Positive / negative:* + = that currency appreciated; − = depreciated.
- *Flip first:* to talk about the top currency, invert both rates ($1/S$) and redo the formula. Shortcut: $g_{\text{other}}=\frac{1}{1+g}-1=\frac{-g}{1+g}$.
- *Not mirror images:* +25% for one is −20% for the other, because the bases (the "old") differ.

**Cue (Mine):** If I see two rates (old, new) and am asked "by what % did currency X change", I check X is in the denominator; if not, invert both. Look-alike: assuming the other currency changed by −25%. The tell: the % is always relative to its own old value.

**Needs**
- [[#L2.3 Exchange rates and direct-indirect quotes]]: $S_{A/B}$ = units of A per one B; reciprocal $S_{B/A}=1/S_{A/B}$.
- [[#L2.4 Appreciation depreciation devaluation and trade]]: appreciate = value up, depreciate = value down (market).

**Dependency flow**
```mermaid
graph LR
  A["L2.3 rate, invert"] --> C["L2.5 % change of bottom currency; flip for top"]
  B["L2.4 appreciate/depreciate"] --> C
  C --> D["L2.5-P $/£ example"]
  C --> E["L2.11 REER weights % changes"]
  C --> F["PS1 Q1"]
```

> [!question]- Check: write the formula for the % change of the top currency using only $g$ (the bottom currency's change). Evaluate for $g=+25\%$.
> > [!success]- Answer
> > $-g/(1+g)$. For 0.25: $-0.25/1.25=-0.20$, i.e. −20%.
>
> Tests: 10.2.1, 10.3.1, 10.3.3

---

## L2.5-P Dollar-pound percentage change

**1. Problem text (verbatim, MD L2.5):** "2\$/GBP -> \$2.5/GBP" ... "GBP appreciates to \$ by 25%" ... "the dollar depreciates to GBP by 20%".

**2. Math notation (Mine)**
$$g_{\pounds}=\frac{S_1-S_0}{S_0},\quad S_{\$/\pounds}:\ S_0=2,\ S_1=2.5;\qquad g_{\$}=\frac{\tfrac{1}{S_1}-\tfrac{1}{S_0}}{\tfrac{1}{S_0}}$$

**3. Symbols and terms (Mine)**
- $ = US dollar (USD), £ = British pound (GBP).
- $S_{\$/\pounds}$ = dollars per one pound (price of a pound in dollars). $S_0$ old, $S_1$ new.
- $1/S$ = pounds per one dollar (the inverse quote).
- $g_{\pounds}$ = % change in the pound's value; $g_{\$}$ = % change in the dollar's value.

**4. Given / Unknown:** Given $S_0=2$, $S_1=2.5$ ($/£). Unknown $g_{\pounds}$, $g_{\$}$.

**5. Cue:** two rates, "by what %" = percentage change. Confusable with conversion (one rate, an amount of money).

**6. Methods:** for $g_{\$}$: (a) invert both rates and apply the formula; (b) $-g/(1+g)$. Chosen (a), (b) as check.

**7. Prerequisite math:** $1/2=0.5$; $1/2.5=0.4$; $(a-b)/b$ is a pure number, ×100 for percent.

**8. Steps**
- Pound: $(2.5-2)/2=0.5/2=0.25$ → **£ +25%** (appreciated vs $).
- Invert: £0.5/$ old, £0.4/$ new. These now price the dollar.
- Dollar: $(0.4-0.5)/0.5=-0.1/0.5=-0.20$ → **$ −20%** (depreciated vs £).

**9. Verification**
- Second route: $-0.25/1.25=-0.20$. ✓
- Sign: a pound costs more dollars → pound up, dollar down. Opposite signs. ✓
- Units: $/£ ÷ $/£ cancels → pure number. ✓

**10. Variants (Mine):** rate falls 2.5 → 2: £ −20%, $ +25%. Solve for the new rate given +10% for £: $S_1=S_0(1+g)=2.2$. Quote given as £/$: the result is about the dollar first.

> [!question]- Check: $/€ goes 1.00 → 1.25. Change for € and for $?
> > [!success]- Answer
> > € +25%; $: 1/1.25=0.8, (0.8−1)/1 = −20%.
>
> Tests: 10.2.3, 10.3.1, 10.5.4

---

## L2.6 Market shocks and policy actions

**Source**

> Since the UK is so heavily reliant on its exports, if that recession happened of course is going to plummet, on that single day started to sell the GBP and their assets, so the price plummeted. It lost 16% of its value.
> [...]
> - Dollar and Yuan lost around 10% of their values and the direction and magnitude were fundmeentally different dispite similarity in outcome.
>     - US depreciated as a result of lack of demand for \$ized assets
> [...]
>     - So put techinically **market dynamics** led the US dollar to drop
> - Yuan case:
>     - The Chinese exchange rate devalued due to the Chinese Central Bank deciding to sell its currency in FEX market. It was an intentional supply shock. This was done deliberely to absorb the economic blow and protect its core industries

(MD L2.6, excerpt; not in the PDF)

**Source flag:** MD: "In April 2024, the trade war 2 started" — the MD's own 2026-12-03 review corrects this to 2025. Brexit "16%" and "Dollar's plunge, -10.8% ... worst first-half-year performance in over five decades" are unverified class-note figures; check before citing. "Dollar and Yuan ... direction ... fundamentally different" is muddled: the lecturer's point is that the *causes* differed (market vs policy).

**Short code (Mine):** Cause → D or S of cur → rate. $: mkt (low D). ¥: policy (CB sells).

**Expand (Mine)**
- *Chain:* event → change in demand (D) for or supply (S) of a currency → exchange rate moves → trade and asset prices react.
- *Brexit 2016:* fear of losing EU market access → people sold GBP and UK assets → pound depreciated (market).
- *Dollar, trade war 2:* investors wanted fewer dollar assets (recession risk, deficits, Fed-independence worries) → lower demand → market depreciation.
- *Yuan:* central bank sold yuan (more supply) on purpose → policy devaluation, to offset tariffs for exporters.
- *Tariff offset:* a weaker yuan cuts the dollar price of Chinese goods, partly cancelling a US tariff.

**Cue (Mine):** If I see a currency fall and am asked why, I ask: did buyers leave (market demand) or did the authority sell (policy supply)? Look-alike: market depreciation vs official devaluation; the tell is who acted.

**Needs**
- [[#L2.4 Appreciation depreciation devaluation and trade]]: market moves = ap/depreciation; government moves = re/devaluation; weaker currency → cheaper exports.
- [[#L2.1 FX market structure]]: central banks are FX participants that trade to steer their own currency.

**Dependency flow**
```mermaid
graph LR
  A["L2.1 participants incl. central banks"] --> C["L2.6 shock or policy → D/S → rate"]
  B["L2.4 deprec vs deval; trade effect"] --> C
  C --> D["later: exchange-rate regimes, currency crises"]
```

> [!question]- Check: give the causal chain for the yuan's fall in the lecture and name the move.
> > [!success]- Answer
> > Central bank sells yuan → supply of yuan up → yuan falls → Chinese exports cheaper in $, offsetting tariffs. Policy move: devaluation (not market depreciation).
>
> Tests: 10.1.2, 10.4.1, 10.5.1

---

## L2.7 Vehicle currency and cross rates

**Source**

> 5. Vehicle currency: a currency that is actively used in many international financial transactions around the world. e.g. U.S. Dollar (89% of all transactions)
> Cross-rates: trading currency in the New York market where both currencies are not expressed in U.S. dollars. e.g. £/€

(PDF p.2 §5)

> A currency that is used in many FEX transactions, USD is 90% of all transactions.

(MD L2.7)

**Source flag:** MD says 90%, PDF says 89%. Use the PDF. The PDF's "in the New York market" is narrower than the general meaning (Mine: a cross rate is any rate between two non-dollar currencies, wherever quoted).

**Short code (Mine):** Vehicle = go-between cur ($, 89%). Cross = 2 non-$ curs; chain thru $.

**Expand (Mine)**
- *Vehicle:* a currency used as the middle step in many trades; the dollar is on one side of 89% of transactions.
- *Cross rate:* rate between two currencies neither of which is the dollar, e.g. £/€.
- *Chain:* $S_{A/C}=S_{A/B}\times S_{B/C}$; B cancels (B is often $).
- *Orient:* if a quote has B on the wrong side, invert it first.

**Cue (Mine):** If I see two dollar quotes and am asked for a non-dollar rate, I chain them so $ cancels. Look-alike: dividing when you should multiply. Tell: write units and see if the middle currency cancels.

**Needs**
- [[#L2.3 Exchange rates and direct-indirect quotes]]: $S_{A/B}$ = units of A per one B; invert with $1/S$; units cancel like fractions.

**Dependency flow**
```mermaid
graph LR
  A["L2.3 rate units, invert"] --> B["L2.7 vehicle currency; cross rate = chain"]
  B --> C["L2.8 triangular arbitrage"]
```

> [!question]- Check: €0.8/$ and $2/£. Implied €/£?
> > [!success]- Answer
> > $0.8\times2=1.6$ €/£ ($ cancels).
>
> Tests: 10.2.1, 10.2.2, 10.3.3

---

## L2.8 Triangular arbitrage

**Source**

> 6. Triangular arbitrage: an arbitrage process involving three currencies
> — Keeps cross-rates in line with exchange rates quoted relative to the U.S. dollar
> — Occurs when one can trade three currencies and make a profit: e.g. €/£ ≠ €/$ * $/£

(PDF p.2 §6)

> Is triangular arbitratage sustainable?
> The answer is: no.
> That arbitrage opp. the supply and demand conditions will be updated as the trade is made.

(MD L2.8)

**Source flag:** MD writes the test as "EUR/\$ < EUR/\$ * \$/GBP" and later "EUR/USD > EUR/USD > USD / GBP"; the units do not match (left side should be €/£). The PDF form €/£ ≠ €/$ × $/£ is correct.

**Short code (Mine):** Direct ≠ chained → buy cheap route, sell dear route, loop back. Trades close gap.

**Expand (Mine)**
- *Compare:* the direct cross rate (e.g. €/£ quoted) vs the implied one (€/$ × $/£).
- *Equal:* no profit.
- *Not equal:* the same currency has two prices. Buy it where it is cheap, sell where it is dear.
- *Loop:* start and end in the same currency; profit = end − start; return = end/start − 1.
- *Close:* buying raises the cheap price, selling lowers the dear one, until they are equal (no fees, simultaneous trades assumed).
- *Size-free:* the return is a ratio, so it is the same for any starting amount (ignoring fees and slippage).

**Cue (Mine):** If I see three rates among three currencies and am asked "is there arbitrage", I compute the implied cross rate and compare. Look-alike: L2.9 kimchi premium (a gap that cannot close because one leg is blocked); and L2.10 bid-ask (two prices for the same pair at the same bank, not an arbitrage).

**Needs**
- [[#L2.7 Vehicle currency and cross rates]]: implied cross rate $S_{A/C}=S_{A/B}S_{B/C}$.
- [[#L2.3 Exchange rates and direct-indirect quotes]]: convert by multiplying or dividing so units cancel.
- [[#L2.5 Percentage change and inverse quotes]]: a % return is (new − old)/old.

**Dependency flow**
```mermaid
graph LR
  A["L2.3 convert, invert"] --> D["L2.8 triangular arbitrage"]
  B["L2.7 cross rate chain"] --> D
  C["L2.5 return formula"] --> D
  D --> E["L2.8-P €/£/$ triangle"]
  D --> F["PS1 Q2"]
  D --> G["L2.9 kimchi: blocked leg"]
  D --> H["L3 covered interest arbitrage"]
```

> [!question]- Check: why can't triangular arbitrage last, in one sentence?
> > [!success]- Answer
> > Arbitrageurs buy the currency on the cheap route and sell on the dear route, so its cheap price rises and dear price falls until direct = implied.
>
> Tests: 10.1.2, 10.4.1, 10.5.1

---

## L2.8-P Euro-pound-dollar triangle

**1. Problem text (verbatim, PDF p.2 §6)**

> Example. €1.2 /£, €0.8/$, $2/£
> How to make a profit with €10?
> Step1: sell euros, buy pounds
> Step2: sell pounds, buy dollars
> Step3: sell dollars, buy euros
> Q1. Calculate the amount of currency you can get after each step.
> Q2. What will be the rate of return after these steps?

**Source flag:** MD version lists "GBP.8/\$" instead of €0.8/$, and gives 13.34 € / 33.4%. Correct: 13.33 €, 33.3% (rounding).

**2. Math notation (Mine)**
$$V_1=\frac{V_0}{S_{\text{€}/\pounds}},\quad V_2=V_1\,S_{\$/\pounds},\quad V_3=V_2\,S_{\text{€}/\$},\quad r=\frac{V_3-V_0}{V_0}$$
with $V_0=10$, $S_{\text{€}/\pounds}=1.2$, $S_{\text{€}/\$}=0.8$, $S_{\$/\pounds}=2$.

**3. Symbols and terms (Mine)**
- € euro, £ pound, $ dollar.
- $S_{\text{€}/\pounds}$ = euros per one pound (1.2); $S_{\text{€}/\$}$ = euros per one dollar (0.8); $S_{\$/\pounds}$ = dollars per one pound (2).
- $V_0$ = starting euros; $V_1$ pounds after step 1; $V_2$ dollars after step 2; $V_3$ euros after step 3.
- $r$ = rate of return: gain as a share of the start.
- Arbitrage = riskless profit from two prices for the same thing.

**4. Given / Unknown:** Given three rates and €10. Unknown $V_1,V_2,V_3,r$.

**5. Cue:** three currencies, three rates, "profit", "rate of return" = triangular arbitrage. Not percentage change of a rate (no old/new).

**6. Methods:** (a) follow the given steps with unit cancellation; (b) compare implied vs direct first, then compute $r$ = dear/cheap − 1. Chosen (a) because the question asks for each step; (b) as check.

**7. Prerequisite math**
- € ÷ (€/£) = £. £ × ($/£) = $. $ × (€/$) = €.
- $10/1.2=8.3\overline{3}$; $8.3\overline{3}\times2=16.6\overline{6}$; $16.6\overline{6}\times0.8=13.3\overline{3}$.
- $r=V_3/V_0-1$.

**8. Steps**
- Step 1: given €10, rate €1.2/£. Divide (€ cancels): $V_1=10/1.2=8.333$ **£**. Next step receives £8.333.
- Step 2: given £8.333, rate $2/£. Multiply (£ cancels): $V_2=16.667$ **$**. Next step receives $16.667.
- Step 3: given $16.667, rate €0.8/$. Multiply ($ cancels): $V_3=13.333$ **€**.
- Return: $(13.333-10)/10=0.3333$ → **33.3%**.

**9. Verification**
- Second route: implied €/£ $=0.8\times2=1.6$; direct 1.2. Pound is cheap directly (1.2 €), dear indirectly (1.6 €). $r=1.6/1.2-1=0.333$. ✓
- Units end in € (same as start). ✓
- Reverse loop (€ → $ → £ → €): $10/0.8=12.5$ $; $12.5/2=6.25$ £; $6.25\times1.2=7.5$ € → −25%. Reverse loses, as expected. ✓
- Size: 33% is far above real markets (Mine: classroom numbers; real gaps are tiny and close in seconds).

**10. Variants (Mine)**
- Start with €1,000: same 33.3%, profit €333.33.
- Direct rate changes to €1.6/£: no arbitrage ($r=0$).
- Direct rate €2/£ (above implied 1.6): reverse direction profits: $2/1.6-1=25\%$.
- Solve for the no-arbitrage $/£: $S_{\$/\pounds}=1.2/0.8=1.5$.

> [!question]- Check: €1.5/£, €0.75/$, $2/£. Arbitrage? Which way, and return?
> > [!success]- Answer
> > Implied €/£ = 0.75×2 = 1.5 = direct. No arbitrage, return 0.
>
> Tests: 10.2.3, 10.3.4, 10.5.3

---

## L2.9 Kimchi premium and capital controls

**Source**

> Bitcoin aside:
>
> USD -> BTC -> KRW ->
>
> In FX world it's well known that there's the kimchi

(MD L2.9; not in the PDF. The rest of the aside is skipped per instructions.)

**Source flag:** the source text breaks off; the MD's own study prompt (L2.9.2) says "This is a class aside, not a verified handout item." Low exam priority.

**Short code (Mine):** Kimchi gap: $→BTC→₩→$ loop, one leg blocked (cap ctrls), gap stays.

**Expand (Mine)**
- *Loop:* buy bitcoin with dollars, sell it in Korea for won (KRW) at a higher price, convert won back to dollars.
- *Blocked leg:* Korea's capital controls limit moving won out / converting back, so the last leg cannot be done freely.
- *Gap stays:* with one leg blocked, arbitrageurs cannot trade the price gap away.

**Cue (Mine):** If I see a persistent price gap across countries and am asked why arbitrage does not close it, I look for a leg that cannot be executed (controls, fees, delays). Look-alike: L2.8 triangular arbitrage, where every leg is free and the gap closes.

**Needs**
- [[#L2.8 Triangular arbitrage]]: a closed three-step loop profits when direct ≠ implied price; trading closes the gap if every leg is free.

**Dependency flow**
```mermaid
graph LR
  A["L2.8 triangular arbitrage"] --> B["L2.9 kimchi: blocked leg, gap persists"]
  B --> C["L3+: capital controls, parity conditions"]
```

> [!question]- Check: what single condition does the kimchi premium break that triangular arbitrage needs?
> > [!success]- Answer
> > Every leg must be executable freely; capital controls block the repatriation (won → dollars) leg.
>
> Tests: 10.1.2, 10.3.4

---

## L2.10 Bid-ask spreads

**Source**

> 7. Bid-ask spreads
> Bid — rate at which banks will buy the base currency
> Ask — rate at which banks will sell the base currency
> Bid-ask spread — 100 * (ask-bid)/midpoint:
> Within 5 pips (fourth decimal point in a currency quote); 0.05% - 0.07% for major currencies; Lower for extremely liquid currencies like U.S. dollar (i.e., 0.03% for $/€exchange rate quote)

(PDF p.2 §7)

**Short code (Mine):** Bank buys base @ bid (low), sells @ ask (high). You get worse side.

**Expand (Mine)**
- *Base currency:* the currency being priced, the one in the denominator (e.g. USD in CHF/USD).
- *Bid:* bank buys base at this rate (lower number).
- *Ask:* bank sells base at this rate (higher number).
- *You get the worse side:* you sell base to the bank at bid; you buy base from the bank at ask.
- *Spread %:* $100\times(\text{ask}-\text{bid})/\text{midpoint}$, midpoint = (bid+ask)/2.
- *Size:* majors 0.05–0.07%; very liquid ($/€) about 0.03%. A pip = 4th decimal.

**Cue (Mine):** If I see two numbers like "1.2–1.5" and am asked a cost, I find the base currency, decide whether I sell or buy it, and pick bid or ask. Look-alike: an arbitrage between two rates. Tell: bid/ask are the same bank's buy and sell prices for one pair; the gap is the bank's margin, not a profit for you.

**Needs**
- [[#L2.3 Exchange rates and direct-indirect quotes]]: $S_{A/B}$ = units of A per one B; B (denominator) is the currency being priced; convert by multiply/divide so units cancel.
- [[#L2.1 FX market structure]]: banks are the dealers; low margins.

**Dependency flow**
```mermaid
graph LR
  A["L2.3 rate units"] --> C["L2.10 bid, ask, spread"]
  B["L2.1 banks as dealers"] --> C
  C --> D["L2.10-P Mississippi Mud Pies"]
  C --> E["arbitrage with costs"]
```

> [!question]- Check: quote 1.1000–1.1004 $/€. Which rate when you sell euros? Spread in %?
> > [!success]- Answer
> > Base = €. You sell € = bank buys € = bid, 1.1000. Spread = 100×0.0004/1.1002 ≈ 0.036%.
>
> Tests: 10.1.2, 10.2.2, 10.5.1

---

## L2.10-P Mississippi Mud Pies

**1. Problem text (verbatim, PDF p.2 §7)**

> Q: Mississippi Mud Pies, Inc. needs to buy 150 Swiss francs (CHF) to pay its Swiss chocolate supplier. Its banker quotes bid–ask rates of CHF 1.2–1.5/USD (with dollars being the base currency). What will be the dollar cost of the CHF150?

**Source flag:** a 1.2–1.5 quote is a 22% spread, far outside the 0.05–0.07% the same page gives for major currencies. Illustrative numbers.

**2. Math notation (Mine)**
$$C_{\$}=\frac{150\ \text{CHF}}{S^{\text{bid}}_{\text{CHF}/\$}},\quad S^{\text{bid}}=1.2,\ S^{\text{ask}}=1.5;\qquad \text{spread}=100\cdot\frac{S^{\text{ask}}-S^{\text{bid}}}{(S^{\text{ask}}+S^{\text{bid}})/2}$$

**3. Symbols and terms (Mine)**
- CHF = Swiss franc; USD/$ = US dollar.
- $S_{\text{CHF}/\$}$ = francs per one dollar. Base currency = USD (denominator).
- Bid (1.2) = rate at which the bank buys dollars (gives 1.2 CHF per $). Ask (1.5) = rate at which the bank sells dollars (takes 1.5 CHF per $).
- $C_{\$}$ = dollar cost to the firm (unknown).
- Midpoint = average of bid and ask.

**4. Given / Unknown:** Given need 150 CHF; bid 1.2, ask 1.5 CHF/$; USD is base. Unknown $C_{\$}$ (and, Mine, the spread).

**5. Cue:** "bid–ask", "base currency", "cost of" = pick the side. Confusable with plain conversion using one rate, or with using the midpoint.

**6. Methods:** (a) role logic: the firm pays dollars, so it sells USD; the bank buys USD at the bid. (b) "worse-rate" logic: compute both and take the one bad for the customer. Chosen (a); (b) as check.

**7. Prerequisite math:** CHF ÷ (CHF/$) = $. $150/1.2=125$; $150/1.5=100$. Midpoint $(1.2+1.5)/2=1.35$.

**8. Steps**
- Given: firm has $, wants CHF. It hands USD to the bank: the bank **buys** the base (USD) → bid, 1.2 CHF/$.
- Divide: $150/1.2=125$ → **$125**.
- Spread (Mine): $100\times0.3/1.35=22.2\%$.

**9. Verification**
- Units: CHF ÷ CHF/$ = $. ✓
- Second route: at ask the cost would be $100, cheaper for the firm; banks never give the customer the better side, so $125 is right. ✓
- Back-check: $125 × 1.2 = 150 CHF. ✓

**10. Variants (Mine)**
- Firm *receives* 150 CHF and sells it for $: it buys USD from the bank → ask 1.5 → $150/1.5=\$100$.
- Quote in $/CHF instead (CHF as base): base flips, so roles flip; redo with units.
- Ask for francs from $200: $200 × 1.2 = 240 CHF.

> [!question]- Check: same quote. The firm must pay CHF 300. Dollar cost?
> > [!success]- Answer
> > Bank buys USD at bid 1.2: 300/1.2 = $250.
>
> Tests: 10.2.3, 10.3.4, 10.5.4

---

## L2.11 Real effective exchange rate (REER)

**Source**

> 8. Real effective exchange rate (REER): the weighted average of a country's currency in relation to an index or basket of other major currencies.

(PDF p.2 §8)

**Source flag:** "real" normally means adjusted for price levels (inflation); the definition and the example below contain no prices, so what they compute is a nominal effective change. And the weighted *sum of percentage changes* is an approximation (Mine: indexes usually weight geometrically). Use the lecture's method on the exam.

**Short code (Mine):** REER %Δ ≈ Σ trade share × bilateral %Δ.

**Expand (Mine)**
- *Effective:* against a basket of partners, not one.
- *Weights:* each partner's share of trade (shares add to 1).
- *Bilateral %Δ:* the home currency's % change against that partner (+ = appreciated).
- *Sum:* multiply each %Δ by its weight, add.
- *Real (proper meaning, Mine):* also adjusts for relative price levels; not used in this lecture's example.

**Cue (Mine):** If I see trade shares and several bilateral % changes and am asked one overall change, I take the weighted sum. Look-alike: the plain average (ignores weights) and L1's trade-weighted dollar index (same idea, for the dollar).

**Needs**
- [[#L2.5 Percentage change and inverse quotes]]: %Δ = (new − old)/old, about the denominator currency; + appreciate, − depreciate.
- [[#L2.4 Appreciation depreciation devaluation and trade]]: appreciate = value up vs another currency.

**Dependency flow**
```mermaid
graph LR
  A["L2.5 % change"] --> C["L2.11 REER = weighted % changes"]
  B["L2.4 appreciate/depreciate"] --> C
  C --> D["L2.11-P pound REER"]
  C --> E["competitiveness, later lectures"]
```

> [!question]- Check: write the lecture's REER-change formula in words.
> > [!success]- Answer
> > Multiply each bilateral % change of the currency by that partner's trade share, then add.
>
> Tests: 10.1.2, 10.2.1

---

## L2.11-P Pound REER

**1. Problem text (verbatim, PDF p.2 §8)**

> Example: Suppose the US accounts for 60% of the UK's total manufacturing trade, and Japan accounts for 40%. If the pound appreciates by 20% relative to the dollar and depreciates by 30% relative to the yen, by how much has the REER of the pound changed?

**2. Math notation (Mine)**
$$\Delta\text{REER}_{\pounds}\approx\sum_i w_i\,g_i=w_{US}\,g_{\pounds/\$}+w_{JP}\,g_{\pounds/¥}$$
$w_{US}=0.6$, $w_{JP}=0.4$, $g_{\pounds/\$}=+0.20$, $g_{\pounds/¥}=-0.30$.

**3. Symbols and terms (Mine)**
- £ pound (home), $ US dollar, ¥ Japanese yen.
- $w_i$ = trade weight: partner $i$'s share of UK manufacturing trade; $\sum w_i=1$.
- $g_i$ = % change in the pound's value against partner $i$'s currency (+ appreciation, − depreciation).
- REER = real effective exchange rate: the pound's value against the basket.

**4. Given / Unknown:** Given $w$ = 0.6, 0.4; $g$ = +20%, −30%. Unknown ΔREER.

**5. Cue:** trade shares + several % changes + "overall" = weighted average. Confusable with simple average ((20−30)/2 = −5%), which ignores weights.

**6. Methods:** (a) weighted sum (lecture); (b) geometric index $\prod(1+g_i)^{w_i}-1$ (Mine, not in lecture). Chosen (a): the lecture's method.

**7. Prerequisite math:** $0.6\times0.20=0.12$; $0.4\times(-0.30)=-0.12$; weights sum to 1 so the result is an average.

**8. Steps**
- US term: $0.6\times20\%=+12\%$.
- Japan term: $0.4\times(-30\%)=-12\%$.
- Sum: $12\%-12\%=$ **0%**. The pound's effective value is unchanged.

**9. Verification**
- Weights $0.6+0.4=1$. ✓
- Size: result lies between −30% and +20%. ✓
- Second route (Mine): geometric $1.2^{0.6}\times0.7^{0.4}-1\approx-3.3\%$. The methods differ because a linear sum of % changes is a first-order approximation; with large moves (20%, 30%) the gap is visible. On the exam, use the lecture's weighted sum.

**10. Variants (Mine)**
- Weights 50/50: $10\%-15\%=-5\%$.
- Solve for the yen move that gives REER +4%: $0.12+0.4g=0.04\Rightarrow g=-20\%$.
- Changes given as the *other* currency's (e.g. dollar −16.7% vs £): flip first with $-g/(1+g)$.

> [!question]- Check: 70% eurozone, 30% US; pound +10% vs €, −10% vs $. REER change?
> > [!success]- Answer
> > 0.7(10) + 0.3(−10) = 7 − 3 = +4%.
>
> Tests: 10.2.3, 10.3.1, 10.3.4

---

## PS1 Q1 Currency appreciation and exports

**1. Problem text (MD "Problem Set 1", which says wording is "preserved in substance"; the original PS1 PDF was not among the sources, so this is not verified verbatim)**

> A US manufacturer exports machinery priced at $150,000. January 1: $1.50/£. June 1: $1.20/£.
> 1. Calculate percentage change for the denominator currency.
> 2. Did GBP appreciate or depreciate? What happened to USD?
> 3. Calculate the machine's cost in GBP on each date.
> 4. Explain effects on US export competitiveness.

**2. Math notation (Mine)**
$$g_{\pounds}=\frac{S_1-S_0}{S_0},\quad g_{\$}=\frac{1/S_1-1/S_0}{1/S_0},\quad P_{\pounds,t}=\frac{P_{\$}}{S_t}$$
$P_{\$}=150{,}000$, $S_0=1.50$, $S_1=1.20$ (units $/£).

**3. Symbols and terms (Mine)**
- $ = US dollar (home currency of the exporter); £ = British pound (buyer's currency).
- $S_t$ = dollars per one pound on date $t$ (price of a pound in dollars). $S_0$ Jan 1, $S_1$ Jun 1. Denominator currency = £.
- $g_{\pounds}$, $g_{\$}$ = % change in the pound's and dollar's value.
- $P_{\$}$ = machine's price in dollars, fixed. $P_{\pounds,t}$ = its price to a UK buyer in pounds.
- Appreciate/depreciate = market-driven rise/fall in value. Export competitiveness = how cheap the good is to foreign buyers.

**4. Given / Unknown:** Given $P_{\$}$, $S_0$, $S_1$. Unknown $g_{\pounds}$, $g_{\$}$, $P_{\pounds,0}$, $P_{\pounds,1}$, the competitiveness effect.

**5. Cue:** two dated rates + "percentage change" + a fixed home price = L2.5 % change plus L2.4 price conversion. Confusable: treating $g_{\$}$ as $+20\%$ (mirror image).

**6. Methods:** for $g_{\$}$: invert both, or $-g/(1+g)$. For prices: divide $ by $/£. Chosen: formula then shortcut as check.

**7. Prerequisite math**
- $(1.20-1.50)/1.50=-0.30/1.50=-0.20$.
- $1/1.50=0.6667$, $1/1.20=0.8333$.
- $\$\div(\$/\pounds)=\pounds$.

**8. Steps**
1. $g_{\pounds}=-20\%$. Next step receives: pound down 20%.
2. GBP **depreciated** 20%. Dollar: $(0.8333-0.6667)/0.6667=+25\%$ → USD **appreciated** 25%.
3. Jan: $150{,}000/1.50=$ **£100,000**. Jun: $150{,}000/1.20=$ **£125,000**.
4. A UK buyer pays 25% more pounds for the same machine → US exports **less competitive** (other things equal).

**9. Verification**
- Shortcut: $-(-0.2)/(1-0.2)=0.25$. ✓
- Price change matches dollar change: $125{,}000/100{,}000-1=25\%$. ✓
- Units: $ ÷ $/£ = £. ✓
- Sign: a pound buys fewer dollars → the pound is weaker → UK buyers pay more. ✓
- The MD says the official key agrees.

**10. Variants (Mine)**
- June rate $1.80/£: £ +20%, $ −16.67%, UK price £83,333.33, US exports more competitive.
- Solve for the rate that makes the UK price £120,000: $S=150{,}000/120{,}000=1.25$.
- Quote given as £/$ (0.6667 → 0.8333): the formula now gives the dollar's change (+25%) directly; multiply $ by £/$ for the price.

> [!question]- Check: $/£ goes 1.25 → 1.00; machine $100,000. £ change, $ change, UK prices?
> > [!success]- Answer
> > £ −20%; $ +25%; £80,000 → £100,000. Exports less competitive.
>
> Tests: 10.2.3, 10.4.1, 10.4.3

---

## PS1 Q2 Triangular arbitrage

**1. Problem text (MD "Problem Set 1"; same caveat: not verified verbatim against the PS1 PDF)**

> Quotes: USD 0.804/CAD; MXN 7.432/CAD; MXN 8.415/USD. Is there an arbitrage opportunity? If so, how would you exploit it?

**2. Math notation (Mine)**
$$S^{\text{implied}}_{\text{MXN/CAD}}=S_{\text{MXN/USD}}\cdot S_{\text{USD/CAD}}\ \overset{?}{=}\ S^{\text{direct}}_{\text{MXN/CAD}},\qquad r=\frac{S^{\text{dear}}}{S^{\text{cheap}}}-1$$

**3. Symbols and terms (Mine)**
- USD US dollar, CAD Canadian dollar, MXN Mexican peso.
- $S_{\text{USD/CAD}}=0.804$: dollars per one Canadian dollar. $S_{\text{MXN/CAD}}=7.432$: pesos per one CAD (direct cross). $S_{\text{MXN/USD}}=8.415$: pesos per one USD.
- Implied rate = the cross rate you get by going through USD.
- Arbitrage = riskless profit from the same currency having two prices. $r$ = return on the loop.

**4. Given / Unknown:** Given the three quotes. Unknown: is direct ≠ implied; the profitable loop; its return.

**5. Cue:** three currencies, three quotes, "arbitrage" = triangular arbitrage (L2.8). Not bid-ask (no buy/sell pair) and not % change (no old/new).

**6. Methods:** (a) compare implied vs direct, then loop; (b) try both loops from 1,000 MXN and keep the profitable one. Chosen (a); (b) as check.

**7. Prerequisite math:** $\frac{\text{MXN}}{\text{USD}}\times\frac{\text{USD}}{\text{CAD}}=\frac{\text{MXN}}{\text{CAD}}$. $8.415\times0.804=6.76566$. Divide to buy the denominator currency's partner: MXN ÷ (MXN/USD) = USD.

**8. Steps**
- Implied: $8.415\times0.804=6.76566$ MXN/CAD. Direct: 7.432. Not equal → **arbitrage exists**.
- CAD is cheap via USD (6.766 MXN) and dear directly (7.432 MXN). Buy CAD via USD, sell CAD directly.
- Start 1,000 MXN → buy USD: $1000/8.415=118.835$ USD.
- Buy CAD: $118.835/0.804=147.805$ CAD.
- Sell CAD for MXN: $147.805\times7.432=1098.49$ MXN.
- Return: $7.432/6.76566-1\approx$ **9.85%** (MD: official key ≈ 9.8%).

**9. Verification**
- Loop result $1098.49/1000-1=9.85\%$ = ratio method. ✓
- Reverse loop: $1000/7.432=134.553$ CAD → ×0.804 = 108.181 USD → ×8.415 = 910.35 MXN: −8.97%, loses. ✓
- Units end in MXN, the starting currency. ✓
- Size: about 10% is classroom-sized; real gaps are tiny (Mine).

**10. Variants (Mine)**
- Direct MXN/CAD = 6.50: CAD cheap directly → MXN → CAD → USD → MXN; $6.76566/6.50-1\approx4.09\%$.
- No-arbitrage USD/CAD: $7.432/8.415=0.8832$.
- Start with USD or CAD instead: same % return if you run the same loop direction.
- Add bid-ask: each leg uses the worse side; profit shrinks or vanishes.

> [!question]- Check: same quotes but MXN 9.244/USD. Arbitrage?
> > [!success]- Answer
> > Implied 9.244×0.804 = 7.432 = direct. No arbitrage.
>
> Tests: 10.2.3, 10.3.4, 10.5.3, 10.4.3

---

## Source errors found

| Where | Source says | Issue | Use |
|---|---|---|---|
| MD L2.3 | "100 yuan ... Read as 100 Yen a dollar" | yuan/yen mixed | currencies differ; PDF uses ¥ for yen |
| MD L2.4 | shirt "100 yen in China"; "the Yen is revalued" | China's currency is the yuan | yuan |
| MD L2.4 | "TRANSITIVE OBVIOUSLY" | likely "relative" | PDF definition |
| MD L2.2 | forward nested under spot; option merged with derivative definition | PDF lists 4 separate instruments | PDF |
| MD L2.6 | trade war 2 "April 2024" | MD's own review: 2025 | 2025 |
| MD L2.6 | Brexit −16%; dollar −10.8% "worst ... five decades" | unverified class figures | check before citing |
| MD L2.7 vs PDF | 90% vs 89% | mismatch | PDF 89% |
| PDF §5 | cross rate "in the New York market" | narrower than the usual meaning | know both |
| MD L2.8 | "GBP.8/\$", 13.34 €, 33.4% | label and rounding | €0.8/$, 13.33 €, 33.3% |
| MD L2.8 | "EUR/\$ < EUR/\$ * \$/GBP" | units do not match | €/£ vs €/$ × $/£ |
| PDF §7 example | spread 22% | contradicts the page's 0.05–0.07% | illustrative only |
| PDF §8 | "real" REER, no price levels; linear weighting | nominal and approximate | lecture's weighted sum on exam |
| MD PS1 | wording "preserved in substance" | not verbatim | verify against PS1 PDF |
