---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Likelihood Function]]", "[[Prior Distribution]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.B1"]
ontology_id: "STAT132.B1"
kind: "method"
lectures: [3]
cue: "\"Find the posterior distribution of $\\theta$\"."
given: "A likelihood and a prior."
find: "The posterior distribution of $\\theta$."
operation: "1. Likelihood (I3). 2. Times prior. 3. Drop every factor without $\\theta$. 4. Recognize the kernel ($\\theta^{a-1}(1-\\theta)^{b-1}$ is Beta, $\\theta^{a-1}e^{-b\\theta}$ is Gamma, $e^{-(\\theta-m)^2/(2v)}$ is Normal). 5. Name it with its parameters."
trap: "Only drop constants in $\\theta$, never in the data step where you need the marginal $m_n(x)$ explicitly."
source: "L3 sections 1.1-1.3"
certified: false
generated_by: "ontology_render.py"
---

# Posterior distribution and kernel matching

> [!abstract] STAT 132 ontology · `STAT132.B1` · method · L3 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Bayes theorem (L3 Thm 1.1): $\pi(\theta\mid x_1,\dots,x_n)=\frac{f(x_1\mid\theta)\cdots f(x_n\mid\theta)\,\pi(\theta)}{m_n(x_1,\dots,x_n)}\propto L(\theta)\,\pi(\theta)$, with $m_n$ the joint marginal of the data (the textbook writes $\xi(\theta\mid x)$ and $g_n(x)$): posterior is proportional to likelihood times prior.
- **Cue:** "Find the [[posterior distribution]] of $\theta$".
- **Given:** A likelihood and a prior.
- **Find:** The posterior distribution of $\theta$.
- **Operation:** 1. Likelihood ([[Likelihood Function|I3]]). 2. Times prior. 3. Drop every factor without $\theta$. 4. Recognize the [[kernel]] ($\theta^{a-1}(1-\theta)^{b-1}$ is Beta, $\theta^{a-1}e^{-b\theta}$ is Gamma, $e^{-(\theta-m)^2/(2v)}$ is Normal). 5. Name it with its [[parameters]].
- **Trap:** Only drop constants in $\theta$, never in the data step where you need the marginal $m_n(x)$ explicitly.

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Frequentist vs Bayesian]] → [[Prior Distribution]]

## Unlocks

[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]

## Lecture statements

- L3 Def 1.1 / Thm 1.1 posterior, Bayes theorem, marginal

## On the review guide or a past exam

- Midterm 1 / Bayes: posterior and Bayes theorem with the marginal

## Practice (1)

- [[Defective Items Posterior]]: Uniform prior times Bernoulli likelihood, kernel to Beta

## Related notes

[[Posterior Distribution]], [[Bayes' Theorem for Distributions]], [[Posterior Proportionality]], [[Kernel of a Distribution]], [[Naming the Curve Normalizes (Kernel Matching)]], [[STAT 132 Kernels]], [[Bayes Update Algorithm]], [[Bayes' Rule]]

Source: L3 sections 1.1-1.3. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
