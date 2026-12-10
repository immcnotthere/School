---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]", "[[Null and alternative, simple and composite, one and two-sided]]"]
contrasts_with: ["[[p-value]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.H1"]
ontology_id: "STAT132.H1"
kind: "method"
lectures: [18]
cue: "A prior AND a hypothesis AND costs."
given: "Prior, data, $H_0$, the two costs."
find: "$P(H_0\\mid x)$ and the decision."
operation: "1. Posterior (B2). 2. $P_0=P(H_0\\mid x)$, e.g. $P(\\theta\\le\\theta_0\\mid x)$ from the Beta / Gamma / Normal posterior. 3. Reject $H_0$ if $P_0\\le\\frac{w_1}{w_0+w_1}$."
formula: "Reject $H_0$ if $P(H_0\\mid x)\\le\\frac{w_1}{w_0+w_1}$."
trap: "$w_1$ goes on top. Equal costs: reject when $P_0\\le\\frac12$."
formula_box: "memorize"
source: "L18 Theorem 2.1, examples 3.1-3.3"
certified: false
generated_by: "ontology_render.py"
---

# Bayesian test with costs w0 and w1

> [!abstract] STAT 132 ontology · `STAT132.H1` · method · L18 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Choose the decision that minimizes posterior expected loss. $w_0$ = cost of rejecting a true $H_0$ (type I); $w_1$ = cost of accepting a false $H_0$ (type II).
- **Cue:** A prior AND a hypothesis AND costs.
- **Given:** Prior, data, $H_0$, the two costs.
- **Find:** $P(H_0\mid x)$ and the decision.
- **Operation:** 1. Posterior ([[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)|B2]]). 2. $P_0=P(H_0\mid x)$, e.g. $P(\theta\le\theta_0\mid x)$ from the Beta / Gamma / Normal posterior. 3. Reject $H_0$ if $P_0\le\frac{w_1}{w_0+w_1}$.
- **Formulas:** Reject $H_0$ if $P(H_0\mid x)\le\frac{w_1}{w_0+w_1}$.
- **Trap:** $w_1$ goes on top. Equal costs: reject when $P_0\le\frac12$.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Frequentist vs Bayesian]] → [[Prior Distribution]] → [[Posterior distribution and kernel matching]] → [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] → [[Null and alternative, simple and composite, one and two-sided]]

## Unlocks

[[Proofs given in class]]

## Do not confuse with

[[p-value]]

## Lecture statements

- L18 Thm 2.1 Bayesian 2x2 cost rule

## Practice (2)

- [[Calorie Counts One-Sided Bayes Test]]: [[Posterior probability]] of a one-sided null, normal prior
- [[Service Times Simple Bayes Test]]: Two models, weighted likelihoods

## Related notes

[[Bayes Test Procedure]], [[Bayes Test via Posterior Probability]], [[Bayes One-Sided Test]], [[Posterior Odds Equal Prior Odds Times Likelihood Ratio]], [[Posterior Probability]]

Source: L18 Theorem 2.1, examples 3.1-3.3. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
