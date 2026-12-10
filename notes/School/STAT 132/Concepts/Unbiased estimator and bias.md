---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Expectation and variance rules]]", "[[Population, sample, parameter, statistic, estimator]]", "[[MLE edge case, support depends on theta]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.E1"]
ontology_id: "STAT132.E1"
kind: "method"
lectures: [12]
cue: "\"Is $\\delta$ unbiased\", \"find the bias\", \"find $c$ so $c\\,\\delta$ is unbiased\"."
given: "An estimator formula."
find: "Its expectation, bias, and whether it is unbiased."
operation: "1. $E[\\delta(X)]$ by linearity (P3). 2. Subtract $\\theta$. 3. Zero for every $\\theta$ means unbiased. To fix a biased one, rescale: $\\frac{n+1}{n}\\max X_i$ is unbiased for Uniform$(0,\\theta)$. Sample moments $\\frac1n\\sum X_i^k$ are unbiased for $E(X^k)$. Combining two unbiased estimators: $\\alpha T_1+(1-\\alpha)T_2$ is unbiased for every $\\alpha$; the variance is smallest at $\\alpha=\\frac{\\operatorname{Var}T_2}{\\operatorname{Var}T_1+\\operatorname{Var}T_2}$ (independent)."
formula: "$E[\\delta(X)]=\\theta\\ \\forall\\theta$; $\\operatorname{Bias}=E[\\delta(X)]-\\theta$. $\\bar X$ unbiased for $\\mu$; $S^2$ unbiased for $\\sigma^2$; $\\hat\\sigma^2=\\frac{n-1}nS^2$ has bias $-\\sigma^2/n$."
formula_box: "given"
source: "L12 section 1; Final review guide 1"
certified: false
generated_by: "ontology_render.py"
---

# Unbiased estimator and bias

> [!abstract] STAT 132 ontology · `STAT132.E1` · method · L12 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** $\delta(X)$ is unbiased for $\theta$ if $E_\theta[\delta(X)]=\theta$ [[For all, for every|for ALL]] $\theta$. $\operatorname{Bias}(\delta)=E[\delta(X)]-\theta$.
- **Cue:** "Is $\delta$ unbiased", "find the bias", "find $c$ so $c\,\delta$ is unbiased".
- **Given:** An estimator [[formula]].
- **Find:** Its [[expectation]], bias, and whether it is unbiased.
- **Operation:** 1. $E[\delta(X)]$ by [[linearity]] ([[Expectation and variance rules|P3]]). 2. Subtract $\theta$. 3. Zero for every $\theta$ means unbiased. To fix a biased one, rescale: $\frac{n+1}{n}\max X_i$ is unbiased for Uniform$(0,\theta)$. Sample moments $\frac1n\sum X_i^k$ are unbiased for $E(X^k)$. Combining two unbiased estimators: $\alpha T_1+(1-\alpha)T_2$ is unbiased for every $\alpha$; the [[Variance (Math)|variance]] is smallest at $\alpha=\frac{\operatorname{Var}T_2}{\operatorname{Var}T_1+\operatorname{Var}T_2}$ (independent).
- **Formulas:** $E[\delta(X)]=\theta\ \forall\theta$; $\operatorname{Bias}=E[\delta(X)]-\theta$. $\bar X$ unbiased for $\mu$; $S^2$ unbiased for $\sigma^2$; $\hat\sigma^2=\frac{n-1}nS^2$ has bias $-\sigma^2/n$.
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[Population, sample, parameter, statistic, estimator]] → [[The distribution sheet]] → [[Likelihood Function]] → [[Maximum likelihood estimator]] → [[MLE edge case, support depends on theta]]

## Unlocks

[[Mean squared error and the bias-variance decomposition]]

## Lecture statements

- L12 Def 1.1-1.2 unbiased, bias

## On the review guide or a past exam

- Final / [[Unbiased estimator]], bias

## Practice (5)

- [[Poisson Combined Unbiased Estimator]]: [[Linear combination]] of two unbiased estimators
- Disc7 P1: Sample moment unbiased for $E(X^k)$
- Disc7 P2: Unbiased estimator of $[E(X)]^2$
- Disc7 P3: $\alpha\bar X_m+(1-\alpha)\bar Y_n$: unbiased when, minimum-variance $\alpha$
- Disc7 P4: Show $\frac{n+1}nY$ is unbiased for $\theta$

## Related notes

[[Unbiased Estimator]], [[Unbiased Estimation of the Mean]], [[Unbiased Estimator of the Variance]], [[Limitations of Unbiased Estimation]]

Source: L12 section 1; Final review guide 1. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
