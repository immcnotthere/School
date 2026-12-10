---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]", "[[t Distribution]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.X1"]
ontology_id: "STAT132.X1"
kind: "method"
lectures: []
cue: "Prior on BOTH the mean and the variance of normal data."
formula: "$\\mu_1=\\frac{\\lambda_0\\mu_0+n\\bar x}{\\lambda_0+n}$, $\\lambda_1=\\lambda_0+n$, $\\alpha_1=\\alpha_0+\\frac n2$, $\\beta_1=\\beta_0+\\frac12\\sum(x_i-\\bar x)^2+\\frac{n\\lambda_0(\\bar x-\\mu_0)^2}{2(\\lambda_0+n)}$. Marginal: $\\left(\\frac{\\lambda_1\\alpha_1}{\\beta_1}\\right)^{1/2}(\\mu-\\mu_1)\\sim t_{2\\alpha_1}$."
source: "DeGroot 8.6, homework"
certified: false
generated_by: "ontology_render.py"
---

# Normal-gamma prior (mean and precision both unknown)

> [!abstract] STAT 132 ontology · `STAT132.X1` · method · L · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Joint [[conjugate prior]] for $(\mu,\tau)$ with $\tau=1/\sigma^2$: $\tau\sim$ Gamma$(\alpha_0,\beta_0)$, $\mu\mid\tau\sim N(\mu_0,1/(\lambda_0\tau))$.
- **Cue:** Prior on BOTH the [[mean]] and the [[Variance (Math)|variance]] of normal data.
- **Formulas:** $\mu_1=\frac{\lambda_0\mu_0+n\bar x}{\lambda_0+n}$, $\lambda_1=\lambda_0+n$, $\alpha_1=\alpha_0+\frac n2$, $\beta_1=\beta_0+\frac12\sum(x_i-\bar x)^2+\frac{n\lambda_0(\bar x-\mu_0)^2}{2(\lambda_0+n)}$. Marginal: $\left(\frac{\lambda_1\alpha_1}{\beta_1}\right)^{1/2}(\mu-\mu_1)\sim t_{2\alpha_1}$.

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Frequentist vs Bayesian]] → [[Prior Distribution]] → [[Posterior distribution and kernel matching]] → [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]]

## Practice (3)

- [[Acid Concentration in Cheese Posterior]]: Normal-gamma update, $P(\sigma>0.3\mid x)$
- [[Nursing Homes in New Mexico Posterior Interval]]: Elicit normal-gamma prior, 95% posterior interval
- [[Roman Pottery Two-Sided Posterior Interval]]: [[Posterior probability]] two means are within $d$

## Related notes

[[Normal-Gamma Family of Distributions]], [[Normal-Gamma Posterior Update]], [[Marginal Distribution of the Mean (Normal-Gamma)]], [[Mean and Variance of the Normal-Gamma Marginal Mean]], [[Precision of a Normal Distribution]]

Source: DeGroot 8.6, homework. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
