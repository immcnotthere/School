---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.X2"]
ontology_id: "STAT132.X2"
kind: "concept"
lectures: []
source: "DeGroot 7.3, 8.6, 9.6, homework"
certified: false
generated_by: "ontology_render.py"
---

# Improper priors and the posterior predictive

> [!abstract] STAT 132 ontology · `STAT132.X2` · concept · L · hub [[STAT 132 Ontology]] · certified: no

- **Means:** An [[improper prior]] (Beta(0,0), $\xi(\theta)\propto1/\theta$) does not integrate to 1 but can still give a proper posterior, and often reproduces the frequentist answer (posterior interval [[Equality (math)|equals]] the t CI). Predictive: $f(x_{n+1}\mid x)=\int f(x_{n+1}\mid\theta)\xi(\theta\mid x)d\theta$.

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Frequentist vs Bayesian]] → [[Prior Distribution]] → [[Posterior distribution and kernel matching]] → [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]

## Practice (5)

- [[Bernoulli Bayes Estimate]]: Beta(0,0) prior, 22 of 40: squared-error Bayes estimate
- [[Improper Prior for Seeded Cloud Rainfall]]: Improper prior gives the t interval; $P(\mu>4\mid x)$
- [[Next Lamp Lifetime Prediction]]: Predictive pdf of the sixth lifetime
- [[Pesticide Residue Bayes t Test]]: Improper-prior Bayes test equals the t test
- [[Prussian Army Horsekick Deaths]]: Prior $\theta^{-1}$, 280 counts summing to 196

## Related notes

[[Improper Prior]], [[Improper Priors Yield Confidence Intervals]], [[Improper Prior for a Normal Mean and Precision]], [[Posterior Predictive Distribution]], [[Bayes Tests as t Tests]]

Source: DeGroot 7.3, 8.6, 9.6, homework. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
