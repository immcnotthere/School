---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]", "[[Interpreting a confidence interval]]"]
contrasts_with: ["[[Confidence interval for a normal mean]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.C4"]
ontology_id: "STAT132.C4"
kind: "method"
lectures: [11]
source: "L11 section 5"
certified: false
generated_by: "ontology_render.py"
---

# Bayesian credible interval

> [!abstract] STAT 132 ontology · `STAT132.C4` · method · L11 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** An interval with [[posterior probability]] $1-\alpha$: $P(L<\theta<U\mid x)=1-\alpha$. Equal-tail: $L$, $U$ = the $\alpha/2$ and $1-\alpha/2$ posterior quantiles.

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Frequentist vs Bayesian]] → [[Prior Distribution]] → [[Posterior distribution and kernel matching]] → [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]] → [[Standard normal table and quantiles]] → [[Confidence interval for a normal mean]] → [[Interpreting a confidence interval]]

## Do not confuse with

[[Confidence interval for a normal mean]]

## Lecture statements

- L11 Def 1.1 confidence interval
- L11 Def 5.1 Bayesian credible interval

## Practice (2)

- [[Improper Prior for Seeded Cloud Rainfall]]: [[Improper prior]] gives the t interval; $P(\mu>4\mid x)$
- [[Nursing Homes in New Mexico Posterior Interval]]: Elicit normal-gamma prior, 95% posterior interval

## Related notes

[[Posterior Interval for the Mean (Normal-Gamma)]]

Source: L11 section 5. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
