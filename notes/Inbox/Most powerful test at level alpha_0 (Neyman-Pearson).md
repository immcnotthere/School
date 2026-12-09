---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Minimize a alpha plus b beta, likelihood ratio test]]", "[[Standard normal table and quantiles]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.N2"]
ontology_id: "STAT132.N2"
kind: "method"
lectures: [14]
cue: "\"Most powerful test of level 0.05\"."
operation: "1. Ratio reduces to \"reject if $\\bar x>c$\" (when $\\theta_1>\\theta_0$). 2. Choose $c$ from the null distribution: normal mean, $c=\\mu_0+z_{1-\\alpha_0}\\frac{\\sigma}{\\sqrt n}$. 3. Power $=P(\\bar X>c\\mid\\mu_1)$. Bernoulli: reject if $\\sum x_i$ large, using the Binomial null; exact $\\alpha_0$ may be unreachable (discrete)."
formula: "Reject if $\\frac{f_1(x)}{f_0(x)}>k$, $k$ such that $\\alpha=\\alpha_0$."
formula_box: "given"
source: "L14 sections 3.2, 4; Final review guide 2"
certified: false
generated_by: "ontology_render.py"
---

# Most powerful test at level alpha_0 (Neyman-Pearson)

> [!abstract] STAT 132 ontology · `STAT132.N2` · method · L14 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Fix $\alpha=\alpha_0$; the test that minimizes $\beta$ rejects when $\frac{f_1(x)}{f_0(x)}>k$, with $k$ chosen so the type I error is exactly $\alpha_0$.
- **Cue:** "Most powerful test of level 0.05".
- **Operation:** 1. Ratio reduces to "reject if $\bar x>c$" (when $\theta_1>\theta_0$). 2. Choose $c$ from the null distribution: normal [[mean]], $c=\mu_0+z_{1-\alpha_0}\frac{\sigma}{\sqrt n}$. 3. Power $=P(\bar X>c\mid\mu_1)$. Bernoulli: reject if $\sum x_i$ large, using the Binomial null; exact $\alpha_0$ may be unreachable (discrete).
- **Formulas:** Reject if $\frac{f_1(x)}{f_0(x)}>k$, $k$ such that $\alpha=\alpha_0$.
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Population, sample, parameter, statistic, estimator]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Test Statistic and Rejection Region]] → [[Standard normal table and quantiles]] → [[Type I and II error, power function, level and size]] → [[Likelihood Function]] → [[Minimize a alpha plus b beta, likelihood ratio test]]

## Lecture statements

- L14 Thm 3.2 Neyman-Pearson

## On the review guide or a past exam

- Final / Most powerful level alpha_0 test

## Practice (2)

- [[Bernoulli Test Rejection Threshold]]: Smallest integer $c$ for a Binomial test with size $\le\alpha_0$
- Disc8 P5: Exponential, $\theta_0<\theta_1$: most powerful level $\alpha_0$ test

## Related notes

[[Likelihood Ratio Test]]

Source: L14 sections 3.2, 4; Final review guide 2. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
