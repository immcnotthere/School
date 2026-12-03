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

> [!info] Lecture card
> Source: [ECON131 Lecture 11 - International stock markets.pdf](https://github.com/immcnotthere/School/blob/main/ECON131/files/lectures/ECON131%20Lecture%2011%20-%20International%20stock%20markets.pdf). Course: [[ECON 131]]. Problem index: [[ECON 131 - Problem Set Lecture Map]].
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
