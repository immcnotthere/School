---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Random variables, pmf, pdf, cdf]]", "[[Expectation and variance rules]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.P4"]
ontology_id: "STAT132.P4"
kind: "formula"
lectures: [1, 3, 8]
formula: "Bernoulli$(\\theta)$: $\\theta^x(1-\\theta)^{1-x}$, mean $\\theta$, var $\\theta(1-\\theta)$. Binomial$(n,\\theta)$: mean $n\\theta$. Poisson$(\\theta)$: $e^{-\\theta}\\theta^x/x!$, mean = var = $\\theta$. Exponential$(\\beta)$: $\\beta e^{-\\beta x}$, mean $1/\\beta$. Gamma$(\\alpha,\\beta)$: $\\frac{\\beta^\\alpha}{\\Gamma(\\alpha)}x^{\\alpha-1}e^{-\\beta x}$, mean $\\alpha/\\beta$, var $\\alpha/\\beta^2$. Beta$(\\alpha,\\beta)$: $\\propto x^{\\alpha-1}(1-x)^{\\beta-1}$ on $[0,1]$, mean $\\frac{\\alpha}{\\alpha+\\beta}$. Normal$(\\mu,\\sigma^2)$. Uniform$(0,\\theta)$: $1/\\theta$ on $[0,\\theta]$."
trap: "Gamma here uses a RATE $\\beta$ (mean $\\alpha/\\beta$). Uniform support depends on $\\theta$."
formula_box: "memorize"
source: "L1 section 1.5"
certified: false
generated_by: "ontology_render.py"
---

# The distribution sheet

> [!abstract] STAT 132 ontology · `STAT132.P4` · formula · L1, L3, L8 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** The named families. Know pmf/pdf, support, [[mean]], [[Variance (Math)|variance]], and which [[conjugate prior]] goes with each.
- **Formulas:** Bernoulli$(\theta)$: $\theta^x(1-\theta)^{1-x}$, mean $\theta$, var $\theta(1-\theta)$. Binomial$(n,\theta)$: mean $n\theta$. Poisson$(\theta)$: $e^{-\theta}\theta^x/x!$, mean = var = $\theta$. Exponential$(\beta)$: $\beta e^{-\beta x}$, mean $1/\beta$. Gamma$(\alpha,\beta)$: $\frac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}$, mean $\alpha/\beta$, var $\alpha/\beta^2$. Beta$(\alpha,\beta)$: $\propto x^{\alpha-1}(1-x)^{\beta-1}$ on $[0,1]$, mean $\frac{\alpha}{\alpha+\beta}$. Normal$(\mu,\sigma^2)$. Uniform$(0,\theta)$: $1/\theta$ on $[0,\theta]$.
- **Trap:** Gamma here uses a RATE $\beta$ (mean $\alpha/\beta$). Uniform support depends on $\theta$.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]]

## Unlocks

[[Likelihood Function]], [[Prior Distribution]], [[Sampling Distribution]], [[Chi-Square Distribution]]

## Lecture statements

- L3 Def 1.2 conjugate prior
- L3 Thm 1.2 Beta-Bernoulli
- L3 Thm 1.3 Gamma-Poisson

## Practice (1)

- HW3 P3: Mean of the chi distribution $X^{1/2}$

## Related notes

[[Common Distributions]], [[STAT 132 Distribution Sheets]], [[Gamma Distribution]], [[Beta Distribution]], [[Gamma and Beta Functions]], [[Choosing a Distribution]]

Source: L1 section 1.5. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
