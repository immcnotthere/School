---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Joint distribution of the sample mean and sample variance]]", "[[t Distribution]]", "[[Confidence interval for a normal mean]]", "[[Mean squared error and the bias-variance decomposition]]", "[[Minimize a alpha plus b beta, likelihood ratio test]]", "[[Bayesian test with costs w0 and w1]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.K1"]
ontology_id: "STAT132.K1"
kind: "method"
lectures: [9, 10, 11, 12, 14, 18]
cue: "\"Show that\", \"prove\", \"derive\"."
operation: "L9: $\\bar X\\sim N(\\mu,\\sigma^2/n)$ by MGFs; $(n-1)S^2/\\sigma^2\\sim\\chi^2_{n-1}$ and independence by an orthogonal transformation of the standardized sample. L10: $\\frac{\\bar X-\\mu}{S/\\sqrt n}=\\frac{Z}{\\sqrt{Y/(n-1)}}$ with $Z$, $Y$ from L9, so it is $t_{n-1}$. L11: the CI theorems by solving $P(-c<\\text{pivot}<c)=1-\\alpha$ for $\\mu$. L12: MSE $=\\operatorname{Var}+\\operatorname{Bias}^2$ by adding and subtracting $E[\\delta]$ inside the square. L14: $a\\alpha+b\\beta=b+\\int_R(af_0-bf_1)\\,dx$, which is smallest when $R$ holds exactly the $x$ with $af_0<bf_1$. L18: posterior expected loss of rejecting is $w_0P_0$, of accepting $w_1(1-P_0)$; reject when $w_0P_0\\le w_1(1-P_0)$, i.e. $P_0\\le\\frac{w_1}{w_0+w_1}$."
seen_on: "Professor, Nov 5: proofs from class are fair game"
source: "L9 to L12, L14, L18; professor's Midterm 2 remarks (Nov 5)"
certified: false
generated_by: "ontology_render.py"
---

# Proofs given in class

> [!abstract] STAT 132 ontology · `STAT132.K1` · method · L9, L10, L11, L12, L14, L18 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** "Any proofs that I've given you in class you should be familiar with" (Nov 5). The proofs the lectures contain, each in one line.
- **Cue:** "Show that", "prove", "derive".
- **Operation:** L9: $\bar X\sim N(\mu,\sigma^2/n)$ by MGFs; $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$ and independence by an orthogonal transformation of the standardized sample. L10: $\frac{\bar X-\mu}{S/\sqrt n}=\frac{Z}{\sqrt{Y/(n-1)}}$ with $Z$, $Y$ from L9, so it is $t_{n-1}$. L11: the CI [[theorems]] by solving $P(-c<\text{pivot}<c)=1-\alpha$ for $\mu$. L12: MSE $=\operatorname{Var}+\operatorname{Bias}^2$ by adding and subtracting $E[\delta]$ inside the square. L14: $a\alpha+b\beta=b+\int_R(af_0-bf_1)\,dx$, which is smallest when $R$ holds exactly the $x$ with $af_0<bf_1$. L18: posterior expected loss of rejecting is $w_0P_0$, of accepting $w_1(1-P_0)$; reject when $w_0P_0\le w_1(1-P_0)$, i.e. $P_0\le\frac{w_1}{w_0+w_1}$.
- **Seen on:** Professor, Nov 5: proofs from class are fair game

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]] → [[Standard normal table and quantiles]] → [[Confidence interval for a normal mean]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Maximum likelihood estimator]] → [[MLE edge case, support depends on theta]] → [[Unbiased estimator and bias]] → [[Mean squared error and the bias-variance decomposition]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Test Statistic and Rejection Region]] → [[Type I and II error, power function, level and size]] → [[Minimize a alpha plus b beta, likelihood ratio test]] → [[Frequentist vs Bayesian]] → [[Prior Distribution]] → [[Posterior distribution and kernel matching]] → [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] → [[Bayesian test with costs w0 and w1]]

## Lecture statements

- L9 Thm 1.1 Xbar, S^2, independent
- L9 Thm 1.2 sum (Z_i - Zbar)^2 is chi-square n-1
- L10 Def 1.1 t = Z / sqrt(Y/m)
- L10 Thm 2.1 root n (Xbar-mu)/S is t
- L11 Def 1.1 confidence interval
- L11 Def 4.1 pivotal quantity
- L12 Def 1.1-1.2 unbiased, bias
- L12 Def 2.1 / Thm 2.1 MSE decomposition
- L14 Thm 3.1 minimize a alpha + b beta
- L18 Thm 2.1 Bayesian 2x2 cost rule

## On the review guide or a past exam

- Midterm 2 / Sample [[mean]] normal, [[Variance (Math)|sample variance]] chi-square, independent
- Midterm 2 / t: root n (Xbar minus mu) over S is t with n-1 df

## Related notes

[[Orthogonal Transformation of iid Standard Normals]], [[Orthogonal Transformation Preserves Squared Length]], [[Derivation of the t Distribution PDF]]

Source: L9 to L12, L14, L18; professor's Midterm 2 remarks (Nov 5). Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
