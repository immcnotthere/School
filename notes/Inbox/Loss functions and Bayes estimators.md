---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]", "[[Expectation and variance rules]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.B3"]
ontology_id: "STAT132.B3"
kind: "method"
lectures: [4]
cue: "\"Bayes estimator under squared error loss\"."
given: "A posterior and a loss."
find: "$\\delta^*(x)$."
operation: "Squared error $(\\theta-a)^2$: the posterior mean $E(\\theta\\mid X)$ (L4 Thm 2.1). Absolute error $|\\theta-a|$: the posterior median (L4 Thm 2.2). Then plug in the posterior parameters (Beta mean $\\frac{\\alpha+\\sum x}{\\alpha+\\beta+n}$, Gamma mean $\\frac{\\alpha'}{\\beta'}$)."
source: "L4"
certified: false
generated_by: "ontology_render.py"
---

# Loss functions and Bayes estimators

> [!abstract] STAT 132 ontology · `STAT132.B3` · method · L4 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Loss $L(\theta,a)$ = cost of guessing $a$ when the truth is $\theta$. The [[Bayes estimator]] minimizes posterior expected loss $E[L(\theta,a)\mid x]$.
- **Cue:** "Bayes estimator under [[squared error loss]]".
- **Given:** A posterior and a loss.
- **Find:** $\delta^*(x)$.
- **Operation:** Squared error $(\theta-a)^2$: the posterior [[mean]] $E(\theta\mid X)$ (L4 Thm 2.1). Absolute error $|\theta-a|$: the posterior median (L4 Thm 2.2). Then plug in the posterior [[parameters]] (Beta mean $\frac{\alpha+\sum x}{\alpha+\beta+n}$, Gamma mean $\frac{\alpha'}{\beta'}$).

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Frequentist vs Bayesian]] → [[Prior Distribution]] → [[Posterior distribution and kernel matching]] → [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]

## Lecture statements

- L4 Def 1.1 point estimator
- L4 Def 1.2 loss function
- L4 Def 1.3 Bayes estimator
- L4 Def 1.4-1.5 squared and absolute error loss
- L4 Thm 2.1-2.2 posterior mean, posterior median

## On the review guide or a past exam

- Midterm 1 / Bayes: loss, posterior expected loss, Bayes estimator
- Midterm 1 / Bayes: squared error gives the mean, absolute error the median

## Practice (5)

- [[Bernoulli Bayes Estimate]]: Beta(0,0) prior, 22 of 40: squared-error Bayes estimate
- [[Mean Time to Failure Estimate]]: Gamma(4,8.6) posterior: Bayes estimate of $1/\theta$
- HW2 P2: Exponential times, Gamma prior from mean 10.2 and [[Variance (Math)|variance]] 1, $n=10$, $\bar x=3$: Bayes estimate
- HW2 P4: Beta(2,200) prior, 3 of 100 faulty: posterior and its mean
- Disc2 P5: Poisson defects 2, 2, 6, 0, 3 with Gamma(3,1): Bayes estimate

## Related notes

[[Loss Function]], [[Squared Error Loss]], [[Absolute Error Loss]], [[Bayes Estimator]], [[Decision Theory]]

Source: L4. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
