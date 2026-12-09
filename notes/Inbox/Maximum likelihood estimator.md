---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Likelihood Function]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.M1"]
ontology_id: "STAT132.M1"
kind: "method"
lectures: [5]
cue: "\"Find the MLE\"."
given: "iid sample from a named family."
find: "$\\hat\\theta$ as a formula in the data."
operation: "1. $L(\\theta)$ (I3). 2. $\\ell=\\log L$. 3. $\\ell'(\\theta)=0$, solve. 4. Check it is a max ($\\ell''<0$). 5. Edge cases: does the maximum sit on the boundary of the parameter space $\\Theta$? (L5: $\\hat\\theta(X)=\\arg\\max_\\theta L(\\theta\\mid X)$.) Results: Bernoulli and Poisson $\\hat\\theta=\\bar x$; Exponential $\\hat\\beta=1/\\bar x$; Normal $\\hat\\mu=\\bar x$, $\\hat\\sigma^2=\\frac1n\\sum(x_i-\\bar x)^2$."
trap: "$\\hat\\sigma^2$ divides by $n$, not $n-1$."
source: "L5 sections 1.1-1.3"
certified: false
generated_by: "ontology_render.py"
---

# Maximum likelihood estimator

> [!abstract] STAT 132 ontology · `STAT132.M1` · method · L5 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** $\hat\theta$ = the $\theta$ that maximizes $L(\theta)$ (the [[Parameters|parameter]] value under which the observed data is most probable).
- **Cue:** "Find the [[Maximum Likelihood Estimation (MLE)|MLE]]".
- **Given:** iid sample from a named family.
- **Find:** $\hat\theta$ as a [[formula]] in the data.
- **Operation:** 1. $L(\theta)$ ([[Likelihood Function|I3]]). 2. $\ell=\log L$. 3. $\ell'(\theta)=0$, solve. 4. Check it is a max ($\ell''<0$). 5. Edge cases: does the maximum sit on the boundary of the [[parameter space]] $\Theta$? (L5: $\hat\theta(X)=\arg\max_\theta L(\theta\mid X)$.) Results: Bernoulli and Poisson $\hat\theta=\bar x$; Exponential $\hat\beta=1/\bar x$; Normal $\hat\mu=\bar x$, $\hat\sigma^2=\frac1n\sum(x_i-\bar x)^2$.
- **Trap:** $\hat\sigma^2$ divides by $n$, not $n-1$.

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]]

## Unlocks

[[MLE edge case, support depends on theta]], [[Invariance and consistency of the MLE]], [[Numerical MLE (Newton's method, EM)]]

## Lecture statements

- L5 Def 1.1 MLE argmax

## On the review guide or a past exam

- Midterm 1 / MLE: definition and the five-step procedure with edge cases

## Practice (11)

- [[Disease Test MLE]]: $\Omega=\{0.1,0.9\}$: MLE by comparing two likelihoods
- [[MLE for Exponential Lifetimes]]: Three lifetimes summing to 6.6: $\hat\theta=3/6.6$
- [[MLE of Variance of a Normal Distribution]]: Known [[mean]]: $n\hat\sigma_0^2/\sigma^2\sim\chi^2_n$
- [[On-Time Bus Arrivals]]: Binomial likelihood and its maximizer
- HW2 P5: $f(x\mid\theta)=\frac1{\theta^2}xe^{-x/\theta}$, data 2, 3, 4: MLE
- HW2 P6: Geometric $f(x\mid\theta)=(1-\theta)^x\theta$: MLE
- Disc3 P1: Normal, both unknown: MLEs of $\mu$ and $\sigma^2$
- Disc3 P2: $f(x\mid\theta)=\theta/x^{\theta+1}$, $x>1$: MLE
- Disc3 P4: Exponential: MLE of the median $\ln2/\beta$
- Disc3 P5: Normal: MLE of the 0.95 quantile $\mu+1.645\sigma$
- Disc4 P4: Exponential: cdf of the MLE $1/\bar X$

## Related notes

[[MLE for Bernoulli Sample]], [[MLE for Normal Distribution]], [[Log-Likelihood]], [[MLE vs Most Likely Parameter Value]], [[MLE Independence from Sampling Plan]], [[Existence and Uniqueness of the MLE]]

Source: L5 sections 1.1-1.3. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
