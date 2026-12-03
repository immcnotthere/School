---
type: lecture
parent: "[[ECON 131]]"
domain: econ
course: "ECON 131"
status: draft
---


## OCS → study units (source-first)

> [!info] Source status
> Original handout: [L07 PDF - Bonds and the term structure.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L07%20PDF%20-%20Bonds%20and%20the%20term%20structure.pdf). Quotations transcribe readable source wording; line wrapping, LaTeX and table formatting are normalized. Original diagrams remain in the PDF. Bold, numbered action units are supplemental study material, not official answers. Previous worked notes and problem-set links are retained below.

### L7.1 — Compound interest

*OCS · p. 1*

> 1. Compound interest rates – used when interest is calculated but not paid.
> 
> $$r=(1+r_1)(1+r_2)\ldots(1+r_n)-1$$

**L7.1.1** **Recognize** reinvestment; each growth factor acts on the accumulated balance.

**L7.1.2** **Calculate** cumulative return: multiply $(1+r_t)$, subtract 1. Equal rates: $(1+r)^n-1$.

**L7.1.3** **Check** two periods at 5% give $1.05^2-1=10.25\%$, not 10%.

### L7.2 — Nominal versus effective interest

*OCS · p. 1*

> 2. Nominal/stated rate versus effective rate
> nominal annual rate and six-month rate
> effective annual rate and six-month rate
> nominal annual rate and effective annual rate $r_{1yr}=(1+\frac{i_{1yr}}n)^n-1$

**L7.2.1** **Identify** stated annual rate $i_{1yr}$ and frequency $n$ periods/year.

**L7.2.2** **Convert** stated to periodic $i_{1yr}/n$; compound to effective annual $(1+i_{1yr}/n)^n-1$.

**L7.2.3** **Invert** effective annual rate to periodic $(1+r_{1yr})^{1/n}-1$; do not simply divide effective annual rate.

### L7.3 — Present and future value

*OCS · p. 1*

> 3. Present value and future value
> With $n$ periods and interest rate $r$ in each period,
> 
> $$FV=PV(1+r)^n,\qquad PV=\frac{FV}{(1+r)^n}$$
> 
> Example: Michael is interested to purchase some asset that will be worth \$120,000 in two years from today. How much money Michael will need to deposit in a savings account that bears 7% interest per year calculated annually to purchase the asset in two years? What if interest is calculated quarterly?

**L7.3.1** **Identify** terminal amount $FV$, period rate $r$, periods $n$; unknown deposit $PV$.

**L7.3.2** **Calculate** annual $120000/1.07^2$; quarterly $120000/(1+.07/4)^8$. **Check** more frequent compounding at identical stated rate reduces required deposit.

### L7.4 — Bond cash flows and discount factors

*OCS · p. 1*

> 4. Bond: a financial asset that promises its owner periodic interest payment, in addition to the face value of the bond.
> 
> - Face value – the nominal value of the bond, or the bond’s principal. This is the amount that the issuer of the bond promises to pay the investor when the bond matures.
> - Coupon – the periodic amount that the owners of the bond receive as interest payment.
> 
> Discount factor: present value of \$1 at time t.

**L7.4.1** **Extract** face value $F$, stated annual coupon rate $k$, payment frequency $m$, maturity, market rate. Coupon $c=Fk/m$, final cash flow $c+F$.

**L7.4.2** **Discount** each cash flow by $DF_t=(1+r_t)^{-t}$ with rates and time measured consistently.

**L7.4.3** **Distinguish** coupon rate (contract), yield (price-implied return), spot rate (date-specific discount rate).

### L7.5 — Bond price

*OCS · p. 1*

> $$PV=\frac{coupon}{(1+r)}+\frac{coupon}{(1+r)^2}+\frac{coupon}{(1+r)^3}+\ldots+\frac{coupon}{(1+r)^n}+\frac{Face\ Value}{(1+r)^n}=coupon\times\frac{(1+r)^n-1}{r\times(1+r)^n}+\frac{Face\ Value}{(1+r)^n}$$
> 
> Example: A governmental bond is issued with a face value of \$1,000. The bond will mature in 10 years and they pay 7% interest per year. What is the value of the bond if the discount rate is 5%?

**L7.5.1** **Decompose** price into coupon annuity plus discounted principal: $P=\sum CF_tDF_t$.

**L7.5.2** **Substitute** $c=70,F=1000,r=.05,n=10$; $P=70[1-1.05^{-10}]/.05+1000/1.05^{10}\approx1154.43$.

**L7.5.3** **Check** coupon rate greater than discount rate gives price above par under flat rates.

### L7.6 — Yield to maturity

*OCS · p. 1*

> Yield to maturity (ytm): rate of return earned by an investor who buys the bond today, assuming the bond will be held until maturity.
> 
> $$PV=\frac{coupon}{(1+ytm)}+\frac{coupon}{(1+ytm)^2}+\frac{coupon}{(1+ytm)^3}+\ldots+\frac{coupon+Face\ Value}{(1+ytm)^n}$$

**L7.6.1** **Recognize** unknown is the yield, not price. Use observed price and promised cash flows; solve nonlinear equation for discount rate.

**L7.6.2** **Check** repricing at solved yield returns observed price. Realized return requires payment and reinvestment assumptions.

### L7.7 — Term structure and bootstrapping

*OCS · p. 2*

> 5. Term structure: the relationship between short- and long-term spot interest rates.
> 
> Spot interest rate $r_t$: discount rate for the cash flows that take place at time t.
> 
> Example: Suppose the face value is 100. Calculate 1-,2-,3- year spot rates
> 
> Data on bonds with different time to maturity
> 
> | Maturity | Coupon | Price |
> |---|---:|---:|
> | 1 | 0 | 95.22 |
> | 2 | 4.5 | 99.40 |
> | 3 | 5 | 99.16 |
> | 4 | 6 | 99.91 |
> | 5 | 5.5 | 98.38 |

**L7.7.1** **Bootstrap** $DF_1=95.22/100$; $DF_2=(99.40-4.5DF_1)/104.5$; $DF_3=(99.16-5DF_1-5DF_2)/105$.

**L7.7.2** **Convert** each discount factor to spot rate $r_t=DF_t^{-1/t}-1$.

**L7.7.3** **Verify** reprice each original bond using its dated cash flows and solved discount factors.

### L7.8 — Why the term structure generally increases

*OCS · p. 2*

> Generally the term structure increases in t. There are three reasons.
> 
> 1) Belief that short term interest rate will be higher in the future.
> 
> Suppose there are two investment options. You can do a long-run investment at two-year annual rate of $r_2$, or you can do a short-term investment with current one-year rate of $r_1$. Which investment you choose will depend on your forecast of future one-year rate $r_{fut}$.
> 
> The expectations hypothesis: long-term interest rates are a weighted average of the current short-term rate and expected future short-term rates.
> 
> 2) Risk of higher future inflation.
> 
> Fisher Equation: $1+r_{nominal}=(1+r_{real})\times(1+\pi)$
> 
> 3) Greater exposure of long-term bonds to changes in interest rates.

**L7.8.1** **Equate** two-year gross returns: $(1+r_2)^2=(1+r_1)(1+r_{fut})$ in the simplified expectations model; solve $r_{fut}=(1+r_2)^2/(1+r_1)-1$.

**L7.8.2** **Decompose** nominal return into purchasing-power growth and inflation: $r_{real}=(1+r_{nominal})/(1+\pi)-1$; small-rate approximation $r_{nominal}\approx r_{real}+\pi$.

**L7.8.3** **Explain** long bonds' greater rate sensitivity; inflation and term premia can raise longer yields. The curve need not always slope upward.

### L7.9 — Bond-pricing exercises

*OCS · p. 2*

> More exercise questions on bond pricing: Calculate the price of bonds in the following cases when the effective annual discount rate is 1%. Assume the face value is \$100.
> 1) A 6-month Treasury with no coupon.
> 2) A 2-year U.S. corporate bond that pays 5% in the first year and 2% in the second year.
> 3) A Consol that pays 2% per year indefinitely.
> 4) A 1-year Treasury with an annual coupon of 1.5% paid semi-annually.

**L7.9.1** **Construct** cash flows: (1) $100/1.01^{.5}$; (2) $5/1.01+102/1.01^2$; (3) $2/.01$ (perpetuity); (4) $.75/1.01^{.5}+100.75/1.01$.

**L7.9.2** **Check** effective annual rate must be exponentiated for fractional years; include principal only at maturity.

## Extended notes and worked problems (retained)

Source: `L07 PDF - Bonds and the term structure.pdf` (Chenyue Hu), 2 pages. Your live class notes are in [[Econ 131 Lecture 7]] (currency crises, three pillars). This note is the handout.

## The map

Money today and money later are different goods. Everything here is one move: **discount each future cash flow back to today, then add**. A bond is a stack of future cash flows, so its price is that sum. The rate that makes the sum equal the market price is the yield. The rates for each maturity, read off bonds of different lengths, are the term structure.

## 1. Compound interest

> Compound interest rates – used when interest is calculated but not paid.

$$1 + r = (1+r_1)(1+r_2)\cdots(1+r_n)$$

(The handout prints this as $r=(1+r_1)\cdots(1+r_n)-1$.) Growth factors multiply. Rates do not add.

## 2. Nominal versus effective rate

> Nominal/stated rate versus effective rate. Nominal annual rate and six-month rate; effective annual rate and six-month rate.

$$r_{1yr} = \left(1+\frac{i_{1yr}}{n}\right)^{n}-1$$

- $i_{1yr}$ is the stated annual rate, $n$ is compounding periods per year.
- Going the other way, the per-period rate that compounds to an effective annual rate $r$ is $(1+r)^{1/n}-1$. Example: $r=1\%$ gives a six-month rate of $1.01^{1/2}-1\approx 0.4988\%$, not $0.5\%$.

My correction:

## 3. Present value and future value

> With $n$ periods and interest rate $r$ in each period,

$$FV = PV(1+r)^n, \qquad PV = \frac{FV}{(1+r)^n}$$

**Handout example.** Michael wants an asset worth \$120,000 in two years. How much to deposit at 7% per year compounded annually? What if compounded quarterly?

- Annually: $PV = \dfrac{120{,}000}{1.07^2} = \$104{,}812.65$
- Quarterly: 8 periods at $0.07/4 = 1.75\%$, so $PV = \dfrac{120{,}000}{1.0175^{8}} = \$104{,}449.39$
- Quarterly compounding earns more per year, so you need to deposit less.

My correction:

## 4. Bond

> Bond: a financial asset that promises its owner periodic interest payment, in addition to the face value of the bond.
> - Face value: the nominal value of the bond, or the bond's principal. This is the amount that the issuer of the bond promises to pay the investor when the bond matures.
> - Coupon: the periodic amount that the owners of the bond receive as interest payment.

> Discount factor: present value of \$1 at time $t$.

$$PV = \frac{c}{1+r}+\frac{c}{(1+r)^2}+\cdots+\frac{c}{(1+r)^n}+\frac{F}{(1+r)^n} = c\times\frac{(1+r)^n-1}{r(1+r)^n}+\frac{F}{(1+r)^n}$$

Here $c$ is the coupon and $F$ is the face value. The fraction multiplying $c$ is the closed form for the sum of $n$ discount factors (an annuity).

**Handout example.** Face \$1,000, matures in 10 years, pays 7% per year, discount rate 5%. Coupon $c = 70$.

$$PV = 70\times\frac{1.05^{10}-1}{0.05\times 1.05^{10}}+\frac{1000}{1.05^{10}} = 540.52+613.91 = \$1{,}154.43$$

It sells above face because the coupon (7%) beats the discount rate (5%).

My correction:

### Yield to maturity

> Yield to maturity (ytm): rate of return earned by an investor who buys the bond today, assuming the bond will be held until maturity.

$$PV = \frac{c}{1+ytm}+\frac{c}{(1+ytm)^2}+\cdots+\frac{c+F}{(1+ytm)^n}$$

Same equation, but now the price is known and you solve for the rate. Price and ytm move in opposite directions.

My correction:

## 5. Term structure

> Term structure: the relationship between short- and long-term spot interest rates.
> Spot interest rate $r_t$: discount rate for the cash flows that take place at time $t$.

**Handout example.** Face value 100. Find the 1-, 2-, 3-year spot rates from this table (an image on page 2):

| Maturity | Coupon | Price |
|---|---|---|
| 1 | 0 | 95.22 |
| 2 | 4.5 | 99.40 |
| 3 | 5 | 99.16 |
| 4 | 6 | 99.91 |
| 5 | 5.5 | 98.38 |

Peel off one maturity at a time. Each new bond's earlier cash flows are priced with the spot rates you already have, and its last cash flow gives the next spot rate.

1. 1-year, no coupon: $95.22 = \dfrac{100}{1+r_1} \Rightarrow r_1 = 5.02\%$
2. 2-year: $99.40 = \dfrac{4.5}{1+r_1}+\dfrac{104.5}{(1+r_2)^2}$. The first term is $4.29$, so $\dfrac{104.5}{(1+r_2)^2}=95.11 \Rightarrow r_2 = 4.82\%$
3. 3-year: $99.16 = \dfrac{5}{1+r_1}+\dfrac{5}{(1+r_2)^2}+\dfrac{105}{(1+r_3)^3}$. The first two terms are $4.76+4.55$, so $\dfrac{105}{(1+r_3)^3}=89.85 \Rightarrow r_3 = 5.33\%$

The curve is 5.02, 4.82, 5.33. It dips at year 2, then rises at year 3. The handout says the term structure "generally" rises, and this data only mostly does.

My correction:

### Why the term structure usually rises (three reasons)

> 1) Belief that short term interest rate will be higher in the future.

> Suppose there are two investment options. You can do a long-run investment at two-year annual rate of $r_2$, or you can do a short-term investment with current one-year rate of $r_1$. Which investment you choose will depend on your forecast of future one-year rate $r_{fut}$.

> The expectations hypothesis: long-term interest rates are a weighted average of the current short-term rate and expected future short-term rates.

For two years, the two routes should end up equal:

$$(1+r_2)^2 = (1+r_1)(1+r_{fut}), \qquad 1+r_2=\sqrt{(1+r_1)(1+r_{fut})}$$

If you expect $r_{fut}>r_1$, then $r_2>r_1$.

> 2) Risk of higher future inflation.

> Fisher Equation: $1 + r_{nominal} = (1+r_{real})\times(1+\pi)$

Lenders on long bonds want compensation for expected inflation, which raises the nominal rate on longer maturities.

> 3) Greater exposure of long-term bonds to changes in interest rates.

A long bond's price moves more when rates change, so holders demand extra yield for that risk.

My correction:

## Exercises

> Calculate the price of bonds in the following cases when the effective annual discount rate is 1%. Assume the face value is \$100.

1. **A 6-month Treasury with no coupon.** One cash flow of 100 at half a year. $PV = \dfrac{100}{1.01^{0.5}} = \$99.50$
2. **A 2-year U.S. corporate bond that pays 5% in the first year and 2% in the second year.** Cash flows 5 and $2+100$. $PV=\dfrac{5}{1.01}+\dfrac{102}{1.01^2}=4.95+99.99=\$104.94$
3. **A Consol that pays 2% per year indefinitely.** No face value is repaid, so it is a perpetuity. $PV=\dfrac{c}{r}=\dfrac{2}{0.01}=\$200$
4. **A 1-year Treasury with an annual coupon of 1.5% paid semi-annually.** Coupon is $0.75$ at 6 months and $0.75+100$ at 12 months. The six-month rate is $1.01^{0.5}-1$, so $PV=\dfrac{0.75}{1.01^{0.5}}+\dfrac{100.75}{1.01}=0.75+99.75=\$100.50$

My correction:

## Connections

- Discounting across time is the same comparison as [[ECON 131 Lecture 3 - Interest Rate Parity (fill-in)]].
- The Fisher equation ties to inflation differences in [[ECON 131 Lecture 4 - Purchasing Power Parity]].

---

## Problem Set 3 — Lecture problems

### PS3 Q1 — Discount factors and DCF bond prices

Given spot rates 3.5%, 4.2%, 5%, 6.5%, 7.2% for years 1 through 5. (1) Find discount factors for each date. (2) Price three $1,000 par bonds, annual compounding: 3% coupon with two-year maturity, 6% coupon with five-year maturity, and 11% coupon with five-year maturity.

**Primitive distinction:** coupon is a promised cash amount; a spot rate is the market return used to discount a particular maturity. Neither can substitute for the other. Each dated coupon and principal payment must be priced separately.

> [!example]- Worked solution part 1
> $$DF_t=\frac{1}{(1+r_t)^t}.$$
> | Year | Spot rate | Discount factor |
> |---|---:|---:|
> | 1 | 3.5% | 0.966183575 |
> | 2 | 4.2% | 0.921010459 |
> | 3 | 5% | 0.863837599 |
> | 4 | 6.5% | 0.777323091 |
> | 5 | 7.2% | 0.706359960 |
> A discount factor measures the price today of one dollar delivered at date t.

> [!example]- Worked solution part 2
> $$P=\sum_{t=1}^n cDF_t+FDF_n,\qquad c=F\times\text{coupon rate}.$$
> | Bond | Cash flow 1 | 2 | 3 | 4 | 5 |
> |---|---:|---:|---:|---:|---:|
> | 3%, 2y | 30 | 1030 | — | — | — |
> | 6%, 5y | 60 | 60 | 60 | 60 | 1060 |
> | 11%, 5y | 110 | 110 | 110 | 110 | 1110 |
> $$P_{3\%}=30DF_1+1030DF_2=977.63.$$
> $$P_{6\%}=60(DF_1+DF_2+DF_3+DF_4+DF_5)+1000DF_5=960.44.$$
> $$P_{11\%}=110(DF_1+DF_2+DF_3+DF_4+DF_5)+1000DF_5=1172.18.$$
> First two trade below par; third above par. Compare price to face value rather than assuming coupon rate equals spot rate.

> [!warning] Official key versus corrected arithmetic
> PS3 p. 1 prints 0.63442 for year 3 but $1/(1.05)^3=0.8638376$. Page 2 gives 977.63 and 960.443 (correct); the third formula uses $111 rather than $110 coupons and prints 1176.413. Correct value is $1,172.18. The original source is retained separately.

> [!question]- Transfer: 8% four-year bond using same curve
> $80(DF_1+DF_2+DF_3+DF_4)+1000DF_4=\$1059.59$. Why is there no fifth-year cash flow?

### Recall gate
- [ ] Calculate discount factors for unequal spot rates.
- [ ] Build cash-flow timeline before inserting numbers.
- [ ] Recognize a coupon as a dollar payment and discount factor as dimensionless.
> [!note] My notes
> 

PS3 Q2: [[ECON 131 Lecture 5 - Balance of Payments#PS3 Q2 — Monetary policy transmission (supporting review only)]]. Next: [[ECON 131 Lecture 9 - Debt crises#PS4 Q1 — Brady bonds]].
[[ECON 131 - Problem Set Lecture Map]]
