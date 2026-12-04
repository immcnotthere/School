---
type: lecture
parent: "[[ECON 131]]"
domain: econ
course: "ECON 131"
status: draft
prereqs: ["[[ECON 131 Lecture 7 - Bonds and the term structure]]", "[[ECON 131 Lecture 8 - Debt financing]]"]
---


## OCS → study units (source-first)

> [!info] Source status
> Original handout: [L09 PDF - Debt crises.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L09%20PDF%20-%20Debt%20crises.pdf). Quotations transcribe readable source wording; line wrapping, LaTeX and table formatting are normalized. Original diagrams remain in the PDF. Bold, numbered action units are supplemental study material, not official answers. Previous worked notes and problem-set links are retained below.

### L9.1 — Brady bonds

*OCS · p. 1*

> 1. Brady bonds
> Brady bonds are dollar-denominated bonds, issued mostly by Latin American countries in the late 1980s. The bonds were named after U.S. Treasury Secretary Nicholas Brady, who proposed a novel debt-reduction agreement for developing countries.

**L9.1.1** **Define** denomination, issuer and restructuring purpose. **Distinguish** risky sovereign promise from secured cash flows.

### L9.2 — Country spread without collateral

*OCS · p. 1*

> Consider a Brady bond with an annual coupon of 7% issued by Peru with 10 years remaining until maturity. If the Peruvian government does not default, the investor in this bond receives \$7 (per \$100 par) each year and receives \$107 of interest and principal 10 years from now. The price of the bond is \$92. Dollar spot rates are listed in the table.
> 
> | Year | Dollar Cash Flows | Dollar Spot Rates |
> |---:|---:|---:|
> | 1 | 7 | 3.50 |
> | 2 | 7 | 4.10 |
> | 3 | 7 | 4.65 |
> | 4 | 7 | 5.05 |
> | 5 | 7 | 5.55 |
> | 6 | 7 | 5.85 |
> | 7 | 7 | 6.05 |
> | 8 | 7 | 6.25 |
> | 9 | 7 | 6.35 |
> | 10 | 107 | 6.50 |
> 
> 1). If there is no collateral, what is the country spread of Peru compared to the US?

**L9.2.1** **Construct** $CF_{1:9}=7,CF_{10}=107$; convert spot rates from percentages.

**L9.2.2** **Price** US equivalent $P_{US}=\sum CF_t/(1+s_t)^t$; solve its flat equivalent yield $y_{US}$; solve Peru yield $y_P$ from price 92.

**L9.2.3** **Subtract** $y_P-y_{US}$ in percentage points or basis points. **Check** compare equivalent cash-flow conventions.

### L9.3 — Strip collateral

*OCS · p. 1*

> 2). Assume that the par value of the bond and the following year’s coupon payments are collateralized by U.S. Treasury bonds. What is the country spread?

**L9.3.1** **Separate** safe value $V_c=100/(1.065)^{10}+7/1.035$.

**L9.3.2** **Subtract** $P_s=92-V_c$. Risky remaining cash flows are coupons in years 2–10, not principal.

**L9.3.3** **Solve** $P_s=\sum_{t=2}^{10}7/(1+y_s)^t$; compare $y_s$ with the course benchmark yield. See retained worked notes for benchmark convention.

### L9.4 — Default probability

*OCS · p. 1*

> 3). The spread is relatively high since there is a probability that Peru will default. Based on your answer to previous questions, estimate Peruvian government’s default probability p.

**L9.4.1** **Model** (PS4 official key form) constant conditional default probability, zero recovery, discounting at US spot rates: $31.96=\sum_{t=2}^{10}7(1-p)^t/(1+s_t)^t$, which gives $p\approx6.34\%$.

**L9.4.2** **Distinguish** model-implied probability from observed default frequency. The one-period shortcut $p=1-(1+y_{US})/(1+y_s)$ is only an approximation ($5.9\%$ here).

### L9.5 — Latin American debt crisis

*OCS · p. 1*

> 2. the Latin American debt crisis in the 1980s

**L9.5.1** **Explain** from extended class notes: external debt, higher service burdens, FX exposure, loss of refinancing and restructuring. Handout gives only a topic heading.

### L9.6 — European debt crisis

*OCS · p. 1*

> 3. the European debt crisis in the 2010s

**L9.6.1** **Compare** spreads, sovereign refinancing and institutional constraints with Latin American crisis. Detailed historical account in retained notes is supplemental, not OCS.

## Extended notes and worked problems (retained)

Source: `~/Documents/ECON131/Lectures/L09 PDF - Debt crises.pdf` (Chenyue Hu, "Debt Crises"), 1 page. Written live on 2026-11-03: topic 1 is the full handout example, worked out. Topics 2 and 3 are only headings on the handout, so they hold a short background sketch and a slot for what she says in class. Builds on [[ECON 131 Lecture 7 - Bonds and the term structure]] (spot rates, ytm) and [[ECON 131 Lecture 8 - Debt financing]] (foreign-currency debt).

## Map

Lecture 8 was a firm borrowing. Lecture 9 is a **country** borrowing in dollars, and what happens when it cannot pay.
1. **Brady bonds:** how to price the chance that a government defaults (country spread, then default probability).
2. **Latin American debt crisis, 1980s:** the episode that created the Brady bonds.
3. **European debt crisis, 2010s:** the same problem inside a currency union.

The calculation in topic 1 is the whole technical content of the page. It is the L7 idea again (spot rates, ytm) with one new move: strip out the part of the bond that is safe, and attribute the rest of the discount to default.

## 1. Brady bonds

> Brady bonds are dollar-denominated bonds, issued mostly by Latin American countries in the late 1980s. The bonds were named after U.S. Treasury Secretary Nicholas Brady, who proposed a novel debt-reduction agreement for developing countries.
>
> Consider a Brady bond with an annual coupon of 7% issued by Peru with 10 years remaining until maturity. If the Peruvian government does not default, the investor in this bond receives $7 (per $100 par) each year and receives $107 of interest and principal 10 years from now. The price of the bond is $92. Dollar spot rates are listed in the table.

| Year | Dollar cash flows | Dollar spot rates (%) |
|---|---|---|
| 1 | 7 | 3.50 |
| 2 | 7 | 4.10 |
| 3 | 7 | 4.65 |
| 4 | 7 | 5.05 |
| 5 | 7 | 5.55 |
| 6 | 7 | 5.85 |
| 7 | 7 | 6.05 |
| 8 | 7 | 6.25 |
| 9 | 7 | 6.35 |
| 10 | 107 | 6.50 |

> 1). If there is no collateral, what is the country spread of Peru compared to the US?
> 2). Assume that the par value of the bond and the following year's coupon payments are collateralized by U.S. Treasury bonds. What is the country spread?
> 3). The spread is relatively high since there is a probability that Peru will default. Based on your answer to previous questions, estimate Peruvian government's default probability $p$.

**Definitions**
- **Brady bond:** a dollar bond a developing country issued in a debt restructuring, usually with part of it backed by U.S. Treasuries (collateral). Dollar-denominated, so Peru bears no currency risk on the bond, only default risk.
- **Country spread:** the extra yield an investor demands from a country's bond over a default-free U.S. bond with the **same cash flows**. It is the price of default risk.
- **Collateralized part:** cash flows backed by U.S. Treasuries, so they are as safe as a Treasury even if Peru defaults.
- **Stripped bond / stripped yield:** the bond with the collateralized flows removed, leaving only the cash flows that depend on Peru paying. Its yield is the **stripped yield**.

**Classification: the three values of a Brady bond (class)**

The one market price splits into a safe piece and a risky piece. Only the risky piece tells you about Peru.

| Piece | What it is | Risk | Handout example |
|---|---|---|---|
| **Blended price** | The bond's market price, safe and risky parts mixed together | mixed | $\$92$ |
| **Value of collateral** | PV of the flows backed by U.S. Treasuries (here the $\$100$ par and next year's $\$7$ coupon), at US spot rates | riskless | $\$60.04$ |
| **Stripped price** | Blended price minus collateral: what the market pays for the expected cash flows that depend on Peru paying (the uncollateralized coupons, and the face value when it is not collateralized) | risky | $92-60.04=\$31.96$ |

$$\underbrace{P_{\text{blended}}}_{\text{market price}}=\underbrace{PV(\text{collateral})}_{\text{riskless}}+\underbrace{P_{\text{stripped}}}_{\text{risky}}$$

**Why it matters for risk evaluation.** The yield on the blended price (8.20%) mixes Treasury-safe money with Peru money, so it understates Peru's risk. The yield on the stripped price (the stripped yield, 12.88%) is the yield on the Peru money alone. That is the number to compare with the US yield to get the country spread (6.62%) and the default probability.

```mermaid
flowchart TD
  B["Blended price 92<br/>(market price)"] --> C["Value of collateral 60.04<br/>riskless: par 100 + year-1 coupon 7"]
  B --> S["Stripped price 31.96<br/>risky: coupons yrs 2 to 10"]
  S --> Y["Stripped yield 12.88%<br/>use this for risk"]
```

**Formulas**

Price a default-free dollar bond with the same flows by discounting each flow at its own spot rate (L7):

$$P_{US}=\sum_{t=1}^{n}\frac{CF_t}{(1+s_t)^t}$$

The yield $y$ on any bond solves price $=\sum \frac{CF_t}{(1+y)^t}$. Then

$$\text{country spread}=y_{\text{Peru}}-y_{US},\qquad y_{US}\text{ solved from }P_{US}\text{ with the same flows.}$$

With collateral, use the **stripped yield** $y_s$ (the yield on the risky flows only) and compare it to the same US benchmark $y_{US}$:

$$\text{stripped country spread}=y_s-y_{US}$$

Default probability per year, assuming Peru pays nothing on default and investors are risk neutral. A dollar lent to Peru for one year must earn the same expected return as a dollar lent to the U.S.:

$$(1-p)(1+y_s)=1+y_{US}\quad\Longrightarrow\quad p=1-\frac{1+y_{US}}{1+y_s}$$

**Fill-out of the handout example.**

*Question 1: no collateral.*
- Value the same flows as if default-free, at the spot rates: $P_{US}=\$105.37$.
- Yield of that default-free bond (same 7, 7, ..., 107): $y_{US}\approx 6.26\%$.
- Yield of the Peruvian bond at its market price of $92$: $y_{\text{Peru}}\approx 8.20\%$.
- **Country spread $\approx 8.20-6.26=1.94\%$** (about 194 basis points).

*Question 2: par value and next year's coupon collateralized.*
- Collateral is the $\$100$ par paid in year 10 and the $\$7$ coupon paid in year 1. Both are risk free, so value them at US spot rates:

$$\frac{100}{1.065^{10}}+\frac{7}{1.035}=53.27+6.76=\$60.04$$

- The market price of the Peruvian bond is $92$. So the market is paying only $92-60.04=\mathbf{\$31.96}$ for the **risky** flows: $\$7$ in each of years 2 through 10.
- Yield on those risky flows at $\$31.96$: **stripped yield $\approx 12.88\%$**.
- Compare to the same US benchmark as question 1, $y_{US}\approx 6.26\%$.
- **Country spread $\approx 12.88-6.26=6.62\%$** (the class answer).

> [!warning] Correction (2026-12-03 review): different cash flows
> $6.26\%$ is the US yield of the full bond, but $12.88\%$ is the yield of the year 2-10 coupons only. On those same flows the US yield is $5.82\%$, so the spread by the definition above is $12.88-5.82=7.06\%$. $6.62\%$ is kept as the recorded class answer.

The spread jumps from 1.94% to 6.62% because the collateral hides the risk. Most of the bond's value is safe, so the headline yield averages a very safe part with a very risky part. Removing the safe part shows what the market really charges for lending to Peru.

*Question 3: implied default probability.*

> [!warning] Correction (2026-12-03 review): use the PS4 key method
> $$31.96=\sum_{t=2}^{10}\frac{7(1-p)^t}{(1+s_t)^t}\quad\Rightarrow\quad p\approx\mathbf{6.34\%}$$
> This is the form in the official PS4 key. The $5.9\%$ below is a one-period shortcut; use it only if Hu showed it in class.

$$(1-p)(1.1288)=1.0626\quad\Rightarrow\quad p=1-\frac{1.0626}{1.1288}\approx\mathbf{5.9\%}\text{ per year}$$

Quick check: $p\approx\frac{\text{spread}}{1+y_s}=\frac{0.0662}{1.1288}\approx 5.9\%$, so the default probability is roughly the spread.

(Class answer for Q3 not confirmed yet. If she gets a different number, write it under My correction.)

**Use case.** Read a distressed country's bond price as a probability. A stripped spread of 6.62% says the market expects about a 6% chance per year that Peru stops paying.

**Assumptions to state if asked:** zero recovery on default (Peru pays nothing on the risky flows), the same $p$ every year, risk-neutral investors, and the US yield is the default-free benchmark. A real market would add a risk premium and some recovery, so the true $p$ differs.

**Depiction**

```mermaid
flowchart TD
  B["Brady bond: price 92"] --> C["Collateral: 100 in yr 10 plus 7 in yr 1<br/>worth 60.04 (risk free)"]
  B --> R["Risky: 7 in yrs 2 to 10<br/>market pays 31.96"]
  R --> Y["Stripped yield 12.88%"]
  Y --> S["Spread vs US 6.26%: 6.62%"]
  S --> P["p = 1 - 1.0626 / 1.1288 = 5.9% per year"]
```

**Generalizes to.** Credit spreads in general. A corporate or sovereign yield above the Treasury yield is compensation for default. With a recovery rate $R$ (cents per dollar repaid after default), the same logic becomes $(1-p)(1+y_s)+pR(1+y_s)=1+y_{US}$.

My correction:

## 2. The Latin American debt crisis in the 1980s

> 2. the Latin American debt crisis in the 1980s

The handout gives only the heading. **Background sketch, not from the handout, check against what she says:**
- In the 1970s, Latin American governments borrowed heavily from international banks, in **dollars**, at floating interest rates.
- In the early 1980s U.S. interest rates rose sharply and the dollar strengthened, so debt service on dollar loans got more expensive in local-currency terms while commodity export income fell. This is the currency mismatch from [[ECON 131 Lecture 8 - Debt financing]] (dollar debt, local income) at the scale of a country.
- Mexico announced in 1982 that it could not service its debt, and others followed. A long period of renegotiation followed.
- The **Brady plan** (1989) swapped the defaulted bank loans for tradable dollar bonds, the Brady bonds of topic 1, with a reduction in face value or interest and U.S. Treasury collateral behind part of the payments.

Class notes:

My correction:

## 3. The European debt crisis in the 2010s

> 3. the European debt crisis in the 2010s

The handout gives only the heading. **Background sketch, not from the handout, check against what she says:**
- After the 2008 financial crisis, doubts about government finances in Greece, Ireland, Portugal, Spain and Italy pushed their bond yields far above Germany's, the same **country spread** as topic 1.
- The difference from Latin America is the currency. These governments borrowed in **euros**, a currency they do not control, so they could not inflate or devalue their way out (compare the exchange-rate lessons of [[ECON 131 Lecture 2 - Exchange Rates]]).
- Responses were bailouts with conditions (austerity) from the EU and IMF and, in Greece, a restructuring of private debt.

Class notes:

My correction:

## Cheat table

| Topic | One line | Key formula |
|---|---|---|
| Brady bond | Dollar bond from a debt restructuring, part backed by U.S. Treasuries | none |
| Country spread | Yield on the country bond minus yield on a default-free bond with the same flows | $y_{\text{Peru}}-y_{US}$ |
| Stripped yield | Remove collateralized flows, find the yield on what is left, compare to the US yield | price $-$ PV(collateral) $=\sum\frac{CF_t}{(1+y_s)^t}$, spread $=y_s-y_{US}$ |
| Default probability | PV of survival-weighted risky flows equals stripped price (PS4 key) | $P_s=\sum\frac{CF_t(1-p)^t}{(1+s_t)^t}$ |

## Answers at a glance

- Q1 no collateral: spread about **1.94%** ($8.20\%$ vs $6.26\%$).
- Q2 collateralized: stripped yield **12.88%**, country spread **6.62%** ($12.88\%$ vs $6.26\%$).
- Q3: $p\approx$ **6.34% per year** by the PS4 key method (shortcut $1-1.0626/1.1288$ gives 5.9%), not yet confirmed in class.

## Connections

- [[ECON 131 Lecture 7 - Bonds and the term structure]]: spot rates and ytm drive every number in topic 1.
- [[ECON 131 Lecture 8 - Debt financing]]: foreign-currency debt and the currency mismatch behind the 1980s crisis.
- [[ECON 131 Lecture 2 - Exchange Rates]]: why a euro borrower differs from a dollar borrower with its own currency.

---

## Problem Set 4 — Lecture problems

### PS4 Q1 — Brady bonds

Mexico issues a Brady bond with seven years remaining, coupon 11%, face $100, market price $95. Only face value is collateralized by US Treasury bonds. US spot rates are 4% at all maturities.
(a) Present value of collateral.
(b) Equation determining stripped YTM.
(c) Equation estimating constant conditional default probability p.

**Underlying decomposition.** The $95 is the price of safe principal plus risky coupons. If Mexico defaults, the US Treasury collateral still backs principal; do not include that principal in the risky bond. A future coupon is received only if the issuer survives through that coupon date, in the simple no-recovery model.

> [!example]- Part (a): price the safe cash flow
> $$V_c=\frac{100}{1.04^7}=75.99178.$$
> $$V_s=95-V_c=19.00822.$$
> Official key rounds these to $75.99 and $19.01.

> [!example]- Part (b): stripped YTM
> Each of the seven remaining coupons is $11; no principal in the stripped instrument.
> $$19.01=\frac{11}{1+y}+\frac{11}{(1+y)^2}+\cdots+\frac{11}{(1+y)^7}.$$
> y is the rate that prices these promised risky coupons. No numerical root is requested.

> [!example]- Part (c): default probability
> Probability of surviving t periods is $(1-p)^t$ if conditional default probability p is constant. Expected coupon at t is $11(1-p)^t$. Discount expected cash flow at the risk-free US spot rate as in the course model:
> $$19.01=\sum_{t=1}^7\frac{11(1-p)^t}{1.04^t}.$$
> This is the official key's equation; it assumes zero recovery of uncollateralized coupons and a risk-neutral/model-implied default probability, rather than an observed historical frequency.
>
> **Check:** when p=0, the coupon PV exceeds the stripped price; increasing p decreases the right-hand side. If the model admitted a positive recovery payment, its expected PV would need to be included.

> [!question]- Transfer: first coupon also collateralized
> Add $11/1.04$ to safe collateral value and subtract from market price; risky equations now sum from t=2 through 7, with survival probabilities $(1-p)^t$ for those coupons.

### Recall gate
- [ ] Draw safe and risky cash flows separately.
- [ ] Remove collateral using Treasury rates before pricing risky claims.
- [ ] Distinguish YTM (discount promised flows) from p (discount survival-weighted flows).
> [!note] My notes
> 

Source: PS4 p. 1 answer figure, L9 §1. [[ECON 131 - Problem Set Lecture Map]]
