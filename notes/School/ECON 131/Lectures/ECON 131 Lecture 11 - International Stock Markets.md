---
type: lecture
parent: "[[ECON 131]]"
domain: econ
course: "ECON 131"
lecture: 11
lecturer: "Chenyue Hu"
status: draft
mastery: 0
prereqs: ["[[ECON 131 Lecture 10 - Stock]]","[[ECON 131 Lecture 2 - Exchange Rates]]"]
tags: [econ131, lecture, final-review]
---
# ECON 131 Lecture 11 - International Stock Markets

## OCS → study units (source-first)

> [!info] Source status
> Original handout: [L11 PDF - International Stock Markets.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L11%20PDF%20-%20International%20Stock%20Markets.pdf). Quotations transcribe readable source wording; line wrapping, LaTeX and table formatting are normalized. Diagrams and screenshots remain in the original PDF. Bold numbered actions are supplemental study material, not official solutions. Previous notes and worked problems are retained below.

### L11.1 — Sharpe ratio

*OCS · p. 1*

> 1. Sharpe Ratio: $\frac{r-r_f}{\sigma}$
> 
> Ex: A portfolio consists of two U.S. equities, including 40% of stock A and 60% of stock B. The expected return of stock A is 10% and the expected return of stock B is 15%. The standard deviation of stock A’s return is 0.8 and the standard deviation of stock B’s return is 0.7. The correlation between the returns of asset A and asset B is 0. The risk-free rate is 1%.
> a) What are the Sharpe ratios of stock A and stock B?
> b) What is the Sharpe ratio of the portfolio?

**L11.1.1** **Compute** excess return $E[r]-r_f$; divide by SD, not variance. Match periods.

**L11.1.2** **Apply** individual Sharpe $.09/.8=.1125$, $.14/.7=.20$; portfolio mean $.4(.10)+.6(.15)=.13$; variance $.4^2(.8)^2+.6^2(.7)^2=.2788$; covariance zero.

**L11.1.3** **Compare** portfolio Sharpe $.12/\sqrt{.2788}\approx.2273$ with both individual ratios. **Explain** diversification benefit.

### L11.2 — Cross-listing and depositary receipts

*OCS · p. 1*

> 2. Cross-listing: when a firm lists its equity shares on one or more foreign stock exchange in addition to its domestic exchange.
> 
> Cross-listed stocks can be traded directly on a national stock market, but most often they are traded in the form of a depositary receipt (DR) , which represents a number of original shares held in custody by a financial institution in the country of the exchange. The best-known depositary receipts are American depositary receipts (ADRs) and global depositary receipts (GDRs).

**L11.2.1** **Define** cross-listing, DR, ADR and GDR.

**L11.2.2** **Distinguish** receipt traded on an exchange from underlying shares; domestic trading denomination need not remove economic FX exposure.

### L11.3 — Vehicles for investing in foreign stocks

*OCS · p. 1*

> 3. How to invest in foreign stocks
> – ADR companies
> 
> – closed-end funds/investment trusts: represent a fixed portfolio that may invest in the world markets. The only way to buy into this portfolio is for the investor to buy the fund from another investor selling it.
> 
> – open-end funds , where the portfolio grows with new investments and contracts with redemptions, and the fund is not traded on an exchange.
> 
> – exchange-traded funds (ETFs): investment funds traded on stock exchanges.

**L11.3.1** **Classify** ADR, closed-end fund, open-end fund and ETF by what is bought and how it is traded.

**L11.3.2** **Distinguish** secondary-market trading from fund subscription/redemption.

### L11.4 — Dollar return and variance of foreign equities

*OCS · p. 1*

> 4. Dollar return and variance of investing in foreign equities
> 
> $$r(\$)=r(£)+s(\$/£)$$
> $$\sigma^2(r(\$))=\sigma^2(r(£))+\sigma^2(s(\$/£))+2\rho\sigma[r(£)]\sigma[s(\$/£)]$$

**L11.4.1** **Identify** local equity return $r_a$ and FX return $s$ in USD/foreign currency. Apply course additive convention; exact simple gross return is $(1+r_a)(1+s)$, so product term is omitted in approximation.

**L11.4.2** **Decompose** variance into equity variance + FX variance + twice covariance. Convert covariance using $\rho\sigma_a\sigma_s$; square root at end.

**L11.4.3** **Check** negative correlation may offset risk; FX exposure need not increase total variance.

### L11.5 — Foreign-equity return example

*OCS · p. 2*

> Ex: Let the expected pound return on a U.K. equity be 15%, and let its volatility (measured by standard deviation) be 20%. The volatility of the dollar/pound exchange rate is 10%. The correlation (denoted as $\rho$) between the U.K. equity’s return in pounds and changes in the dollar/pound exchange rate is 0. Assume that the risk-free rate is 0 for a U.S. investor.
> 
> a. Compute the volatility of the dollar return on the U.K. equity.
> 
> b. If the pound is expected to appreciate by 5%, what is the Sharpe ratio of the U.K. equity investment?
> 
> c. What expected exchange rate change would you expect if the U.K. equity investment is to have a Sharpe ratio of 1.00?

**L11.5.1** **Extract** $\mu_a=.15,\sigma_a=.20,\sigma_s=.10,\rho=0,r_f=0$.

**L11.5.2** **Compute** $\sigma_\$=\sqrt{.04+.01}=.223607$; mean $.15+.05=.20$ under course convention; Sharpe $.20/.223607=.8944$.

**L11.5.3** **Invert** target Sharpe 1: required USD mean .223607; implied FX appreciation $.223607-.15=.073607$.

### L11.6 — Hurdle rate

*OCS · p. 2*

> 5. Hurdle rate: the lowest possible expected foreign return that must be earned for investors with purely domestic assets to improve their Sharpe ratio when they invest in that foreign market.
> 
> $$\rho\frac{E(r)-r_f}{\sigma(r)}\sigma(r^*)+r_f$$
> 
> Ex: Suppose the expected return for the United States is 10% and the std dev is .156,the correlation between the US and Japan’s stock markets is 0.37, risk-free rate in the US is 5%, std dev of Japan’s stock return is 0.225. What is the hurdle rate?

**L11.6.1** **Build** domestic Sharpe $(.10-.05)/.156$; multiply correlation .37 and foreign SD .225; add .05. Hurdle $\approx7.67\%$.

**L11.6.2** **Compare** foreign expected return to marginal diversification threshold. Lower correlation can lower hurdle; not a standalone CAPM return.

### L11.7 — Home bias

*OCS · p. 2*

> 6. Home bias: the tendency for investors to invest in a large amount of domestic equities, despite the purported benefits of diversifying into foreign equities.

**L11.7.1** **Define** home bias. **Explain** foregone diversification; possible information, familiarity and transaction-cost explanations are supplemental, not listed in handout.

## Extended notes and worked problems (retained)

> [!info] Lecture card
> Source: [L11 PDF - International Stock Markets.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/L11%20PDF%20-%20International%20Stock%20Markets.pdf). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
> This is a source-aligned study guide, not verbatim student notes. Worked derivations, explanatory commentary and transfer drills are added; official key status is explicitly labeled. Recall boxes are not evidence of prior mastery.


> [!abstract] The organizing idea
> An investor who buys foreign assets acquires two exposures: the underlying asset and the foreign currency. Their returns interact. Correlation, not just individual volatility, determines how much risk survives in the domestic investor's portfolio.

## 1. Sharpe ratio

The handout defines reward per unit of total volatility:
$$SR=\frac{E[r]-r_f}{\sigma_r}.$$
Expected return alone is not a risk-adjusted ranking. Subtract risk-free return first; divide by standard deviation, not variance. Use matching time units.

For a two-asset portfolio, write $r_p=wr_A+(1-w)r_B$. Expectation is linear. Variance is not:
$$\operatorname{Var}(aX+bY)=a^2\operatorname{Var}(X)+b^2\operatorname{Var}(Y)+2ab\operatorname{Cov}(X,Y).$$
Substitute weights and $\operatorname{Cov}(X,Y)=\rho\sigma_X\sigma_Y$. This identity is the common mechanism for both this lecture's weighted portfolio problem and its currency-return problem.

**Handout example.** Weights .4/.6, returns .10/.15, SD .8/.7, correlation zero, risk-free .01.

> [!example]- Work
> Individual Sharpe: A = .09/.8 = .1125; B = .14/.7 = .20.
> Portfolio mean .4(.10)+.6(.15)=.13. Variance = .4²(.8²)+.6²(.7²)=.2788. SD=.5280. Sharpe=.12/.5280≈.2273. It exceeds either individual ratio in this example.

### PS4 Q3 — Portfolio Sharpe ratio

30% stock A, 70% stock B. Expected returns 10% and 20%; SDs 0.6 and 0.4; correlation 0.1; risk-free rate 1%. Find portfolio Sharpe.

| Quantity | A | B |
|---|---:|---:|
| Weight | .3 | .7 |
| Expected return | .10 | .20 |
| SD | .6 | .4 |
| Variance | .36 | .16 |

> [!example]- Worked solution
> First, expected return:
> $$E[r_p]=.3(.10)+.7(.20)=.17.$$
> Second, covariance:
> $$\operatorname{Cov}(A,B)=.1(.6)(.4)=.024.$$
> Third, variance of weighted sum:
> $$\sigma_p^2=.3^2(.6^2)+.7^2(.4^2)+2(.3)(.7)(.024)$$
> $$=.0324+.0784+.01008=.12088.$$
> Fourth, SD and Sharpe:
> $$\sigma_p=\sqrt{.12088}=.34768,\qquad SR=\frac{.17-.01}{.34768}\approx.4602.$$
> Official PS4 key: 17%, .12088, .348, .46.
>
> **Check:** correlation is weakly positive, so covariance contributes positive variance. Weighting reduces the risk below either individual SD in this case.

> [!question]- Transfer: correlation −.5
> Variance .0604, SD .24576, Sharpe .6510. Expected portfolio return remains .17. Explain why correlation changes risk without changing expected return.

## 2–3. International access to equities

| Instrument | Mechanism |
|---|---|
| Cross-listing | Firm lists shares on a foreign exchange in addition to domestic exchange |
| ADR/GDR | Depositary receipts represent underlying shares held in custody |
| Closed-end fund | Fixed portfolio; investors trade existing fund shares |
| Open-end fund | Issues/redeems units as investors invest/withdraw |
| ETF | Fund shares trade on an exchange; creation/redemption mechanism may help align price with underlying NAV |

Classification does not by itself determine currency risk. A US-listed foreign equity fund may still carry foreign FX exposure; listing and denomination are different from underlying exposure.

## 4. Dollar return and variance of foreign equities

Let $r_f^{asset}$ be local-currency asset return and s percentage appreciation of foreign currency in USD/foreign units.
$$1+r_\$=(1+r_f^{asset})(1+s).$$
The handout uses the additive approximation $r_\$\approx r_f^{asset}+s$. Under that model:
$$E[r_\$]\approx E[r_f^{asset}]+E[s],$$
$$\sigma_\$^2\approx\sigma_{asset}^2+\sigma_s^2+2\rho\sigma_{asset}\sigma_s.$$

**Why coefficient 1 instead of portfolio weights?** A dollar invested abroad is exposed to the full asset return AND the full currency conversion. These are two return components, not two separately funded assets.

**Handout example:** UK equity local mean 15%, SD20%; FX SD10%; correlation 0; US risk-free 0.
> [!example]- Work
> USD SD=$\sqrt{.2^2+.1^2}=22.3607\%$.
> With GBP expected appreciation 5%, USD mean≈20%, Sharpe=.20/.223607=.8944.
> To reach Sharpe 1, USD mean must be .223607. Currency expected appreciation must be .223607−.15=7.3607%.

### PS5 Q2 — Japanese equity fund

US investor: expected annual yen return 10%, SD16%; yen expected appreciation 3%, FX SD12%; correlation −.5; US risk-free rate 2%.
(a) USD expected annual return and volatility. (b) US investor's Sharpe.

> [!example]- Worked solution using lecture convention
> $$E[r_\$]\approx.10+.03=.13.$$
> $$\operatorname{Cov}(r_\yen,s)=-.5(.16)(.12)=-.0096.$$
> $$\sigma_\$^2=.16^2+.12^2+2(-.0096)=.0256+.0144-.0192=.0208.$$
> $$\sigma_\$=\sqrt{.0208}=.144222=14.4222\%.$$
> $$SR=\frac{.13-.02}{.144222}=.7627.$$
> A negative correlation partially offsets the two exposures. FX risk need not increase total risk. No official PS5 key supplied.

> [!warning] Model boundary
> The exact simple-return identity includes the product $r_f^{asset}s$. Exact expected USD return from these moments is .10+.03+.10(.03)−.0096=.1234; exact variance requires additional joint moments. Use the additive lecture convention for the requested classroom solution, and state it rather than treating the approximation as an identity.

> [!question]- Transfer: correlation +.5
> Variance=.0592, SD≈24.3311%, Sharpe≈.4521 under the same additive model. Mean stays 13%. Explain the change.

## 5. Hurdle rate for diversification

Handout §5: lowest expected foreign return needed to improve the domestic portfolio's Sharpe when adding a small foreign allocation:
$$E[r_F]_{\rm hurdle}=r_f+\rho_{DF}\sigma_F\frac{E[r_D]-r_f}{\sigma_D}.$$
This is the foreign asset's required contribution relative to its covariance with domestic wealth; it need not individually beat the domestic asset's Sharpe.

Example: US return 10%, SD .156, US/Japan correlation .37, US risk-free 5%, Japan SD .225.
> [!example]- Work
> $.05+.37(.225)(.10-.05)/.156=.0766827\approx7.67\%$. Compare the expected Japan return to this threshold.

## 6. Home bias

Investors often hold disproportionately domestic equities despite potential international diversification benefits. Possible mechanisms: familiarity, information costs, regulation, transaction costs and domestic liabilities. The handout names the tendency; mechanisms are explanatory additions.

### Recall gate
- [ ] Compute portfolio expected return, variance, SD, and Sharpe in order.
- [ ] Explain why negative covariance can reduce risk.
- [ ] Distinguish weighted asset portfolios from additive currency exposure.
- [ ] Calculate a foreign asset hurdle rate and interpret it.
> [!note] My notes
> 
