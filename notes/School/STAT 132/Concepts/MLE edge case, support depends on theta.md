---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Maximum likelihood estimator]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.M2"]
ontology_id: "STAT132.M2"
kind: "method"
lectures: [5, 6]
cue: "Uniform, or any pdf whose range contains $\\theta$."
operation: "Uniform$(0,\\theta)$: $L=\\theta^{-n}$ for $\\theta\\ge\\max x_i$, decreasing, so $\\hat\\theta=\\max X_i$. $E[\\max X_i]=\\frac{n}{n+1}\\theta$, so it is biased."
source: "L5 section 1.4, L6 section 1.3"
certified: false
generated_by: "ontology_render.py"
---

# MLE edge case, support depends on theta

> [!abstract] STAT 132 ontology · `STAT132.M2` · method · L5, L6 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** When the support depends on $\theta$ the [[derivative]] test fails; look at the shape of $L$ directly.
- **Cue:** Uniform, or any pdf whose [[Image (linear algebra)|range]] contains $\theta$.
- **Operation:** Uniform$(0,\theta)$: $L=\theta^{-n}$ for $\theta\ge\max x_i$, decreasing, so $\hat\theta=\max X_i$. $E[\max X_i]=\frac{n}{n+1}\theta$, so it is biased.

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Maximum likelihood estimator]]

## Unlocks

[[Unbiased estimator and bias]], [[Sample size from a sampling distribution]]

## On the review guide or a past exam

- Midterm 1 / [[Maximum Likelihood Estimation (MLE)|MLE]]: definition and the five-step procedure with edge cases
- Midterm 2 / Sampling distributions, including those of MLEs

## Practice (6)

- [[Sampling Distribution of the Uniform Upper-Bound MLE]]: [[Mean]] and [[Variance (Math)|variance]] of $\max X_i$
- Disc7 P4: Show $\frac{n+1}nY$ is unbiased for $\theta$
- Disc8 P2: Uniform, reject if $\max\le1.5$: [[power function]], level
- Disc3 P3: Uniform$[\theta_1,\theta_2]$: MLEs are $\min$ and $\max$
- Disc4 P1: Uniform max: $n$ with $P(|\max X_i-\theta|\le0.1\theta)\ge0.95$
- L7 Ex1.3: Uniform data: distribution of the max

## Related notes

[[MLE for Uniform Distribution]], [[Distribution of the Sample Maximum]]

Source: L5 section 1.4, L6 section 1.3. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
