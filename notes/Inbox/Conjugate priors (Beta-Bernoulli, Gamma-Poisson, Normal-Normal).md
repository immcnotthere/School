---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Posterior distribution and kernel matching]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.B2"]
ontology_id: "STAT132.B2"
kind: "formula"
lectures: [3]
cue: "Prior is Beta / Gamma / Normal and the data family matches."
formula: "Bernoulli$(\\theta)$ data, Beta$(\\alpha,\\beta)$ prior: posterior Beta$(\\alpha+\\sum x_i,\\ \\beta+n-\\sum x_i)$. Poisson$(\\theta)$ data, Gamma$(\\alpha,\\beta)$ prior: Gamma$(\\alpha+\\sum x_i,\\ \\beta+n)$. Exponential$(\\theta)$ data, Gamma$(\\alpha,\\beta)$ prior: Gamma$(\\alpha+n,\\ \\beta+\\sum x_i)$. Normal$(\\theta,\\sigma^2)$ data ($\\sigma^2$ known), $N(\\mu_0,v_0^2)$ prior: $N(\\mu_1,v_1^2)$ with $\\mu_1=\\frac{\\sigma^2\\mu_0+nv_0^2\\bar x_n}{\\sigma^2+nv_0^2}$, $v_1^2=\\frac{\\sigma^2v_0^2}{\\sigma^2+nv_0^2}$."
trap: "Beta: failures are $n-\\sum x_i$. Posterior mean is a weighted average of prior mean and $\\bar x$."
formula_box: "memorize"
source: "L3 Theorems 1.2-1.4 (Bernoulli, Poisson, Normal); the Exponential-Gamma row is from homework (Fluorescent Lamp), not L3"
certified: false
generated_by: "ontology_render.py"
---

# Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)

> [!abstract] STAT 132 ontology · `STAT132.B2` · formula · L3 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Prior and posterior in the same family: just update the [[parameters]].
- **Cue:** Prior is Beta / Gamma / Normal and the data family matches.
- **Formulas:** Bernoulli$(\theta)$ data, Beta$(\alpha,\beta)$ prior: posterior Beta$(\alpha+\sum x_i,\ \beta+n-\sum x_i)$. Poisson$(\theta)$ data, Gamma$(\alpha,\beta)$ prior: Gamma$(\alpha+\sum x_i,\ \beta+n)$. Exponential$(\theta)$ data, Gamma$(\alpha,\beta)$ prior: Gamma$(\alpha+n,\ \beta+\sum x_i)$. Normal$(\theta,\sigma^2)$ data ($\sigma^2$ known), $N(\mu_0,v_0^2)$ prior: $N(\mu_1,v_1^2)$ with $\mu_1=\frac{\sigma^2\mu_0+nv_0^2\bar x_n}{\sigma^2+nv_0^2}$, $v_1^2=\frac{\sigma^2v_0^2}{\sigma^2+nv_0^2}$.
- **Trap:** Beta: failures are $n-\sum x_i$. Posterior [[mean]] is a weighted average of prior mean and $\bar x$.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Frequentist vs Bayesian]] → [[Prior Distribution]] → [[Posterior distribution and kernel matching]]

## Unlocks

[[Loss functions and Bayes estimators]], [[Bayesian credible interval]], [[Bayesian test with costs w0 and w1]], [[Normal-gamma prior (mean and precision both unknown)]], [[Improper priors and the posterior predictive]]

## Lecture statements

- L3 Def 1.2 conjugate prior
- L3 Thm 1.2 Beta-Bernoulli
- L3 Thm 1.3 Gamma-Poisson
- L3 Thm 1.4 Normal-Normal

## On the review guide or a past exam

- Midterm 1 / Bayes: conjugacy, Beta-Bernoulli, Gamma-Poisson, Normal-Normal

## Practice (20)

- [[Automobile Emissions Posterior]]: $n=46$, $\sigma^2=0.25$, $N(2,1)$ prior: posterior mean
- [[Calorie Counts One-Sided Bayes Test]]: [[Posterior probability]] of a one-sided null, normal prior
- [[Calorie Difference Posterior]]: $\sigma^2=100$, $N(0,60)$ prior, $n=20$, $\bar x=0.125$
- [[Coin Flip Posterior]]: 8 heads in 10, Beta(1,1) prior
- [[Defective Items Beta Posterior]]: Uniform prior, $y$ of $n$: Beta$(y+1,n-y+1)$
- [[Defective Items Posterior]]: Uniform prior times Bernoulli likelihood, [[kernel]] to Beta
- [[Device Charging Time]]: [[Normal-normal update]] by precision weighting
- [[Evening Bicycle Repairs]]: Gamma(8,2) prior to Gamma(33,7)
- [[Fluorescent Lamp Posterior]]: 5 exponential lifetimes, Gamma(4,20000) prior
- [[Reusable Container Participation]]: Beta(5,5) to Beta(26,14)
- [[Store Arrivals Posterior]]: Gamma(3,2) prior, $X=3$: Gamma(6,3)
- HW2 P1: Poisson with Gamma prior: posterior mean is $\gamma_n\bar X+(1-\gamma_n)\mu_0$, $\gamma_n\to1$
- HW2 P2: Exponential times, Gamma prior from mean 10.2 and [[Variance (Math)|variance]] 1, $n=10$, $\bar x=3$: Bayes estimate
- HW2 P3: Normal, $\sigma^2=1$, $n=22$, $\bar x=32$, posterior $N(30,\frac1{30})$: recover the prior
- HW2 P4: Beta(2,200) prior, 3 of 100 faulty: posterior and its mean
- Disc2 P1: Beta(2,200), 3 of 100 defective: posterior
- Disc2 P2: $n=100$, $\sigma=2$, normal prior: posterior sd $<1/5$ whatever the prior sd
- Disc2 P3: Exponential service times, Gamma prior mean 0.2 sd 1, $n=20$, $\bar x=3.8$
- Disc2 P4: Bernoulli, Beta prior with mean $\mu_0$: [[posterior mean as a weighted average]]
- Disc2 P5: Poisson defects 2, 2, 6, 0, 3 with Gamma(3,1): Bayes estimate

## Related notes

[[Conjugate Prior]], [[Beta-Bernoulli Update]], [[Gamma-Poisson Update]], [[Gamma-Exponential Update]], [[Normal-Normal Update]], [[Posterior Mean as a Weighted Average]], [[Sequential Bayesian Updating]], [[Prior Influence and Sample Size]]

Source: L3 [[Theorems]] 1.2-1.4 (Bernoulli, Poisson, Normal); the Exponential-Gamma row is from homework (Fluorescent Lamp), not L3. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
