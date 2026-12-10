---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Sampling Distribution]]", "[[Standard normal table and quantiles]]", "[[MLE edge case, support depends on theta]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.D6"]
ontology_id: "STAT132.D6"
kind: "method"
lectures: [7]
cue: "\"How large must the sample size be to ensure that $P(\\dots)\\ge0.95$\" or \"$E|\\bar X-\\mu|^2\\le$\"."
operation: "Normal mean, $\\sigma$ known: $P(|\\bar X-\\mu|\\le d)=2\\Phi(d\\sqrt n/\\sigma)-1\\ge0.95$ gives $d\\sqrt n/\\sigma\\ge1.96$. Mean squared error: $E|\\bar X-\\mu|^2=\\sigma^2/n\\le\\epsilon$ gives $n\\ge\\sigma^2/\\epsilon$; Bernoulli uses the worst case $p(1-p)\\le\\frac14$. Uniform max: $P(\\max X_i\\ge0.9\\theta)=1-0.9^n\\ge0.95$. Round $n$ UP."
trap: "For Bernoulli with $p$ unknown, bound $p(1-p)$ by $\\frac14$."
seen_on: "Disc 4 P1, P2, P3, P5"
source: "L7"
certified: false
generated_by: "ontology_render.py"
---

# Sample size from a sampling distribution

> [!abstract] STAT 132 ontology · `STAT132.D6` · method · L7 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Pick $n$ so an estimator is close enough to the truth: use the estimator's exact [[sampling distribution]] and solve the inequality for $n$.
- **Cue:** "How large must the sample size be to ensure that $P(\dots)\ge0.95$" or "$E|\bar X-\mu|^2\le$".
- **Operation:** Normal [[mean]], $\sigma$ known: $P(|\bar X-\mu|\le d)=2\Phi(d\sqrt n/\sigma)-1\ge0.95$ gives $d\sqrt n/\sigma\ge1.96$. Mean squared error: $E|\bar X-\mu|^2=\sigma^2/n\le\epsilon$ gives $n\ge\sigma^2/\epsilon$; Bernoulli uses the worst case $p(1-p)\le\frac14$. Uniform max: $P(\max X_i\ge0.9\theta)=1-0.9^n\ge0.95$. Round $n$ UP.
- **Trap:** For Bernoulli with $p$ unknown, bound $p(1-p)$ by $\frac14$.
- **Seen on:** Disc 4 P1, P2, P3, P5

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Standard normal table and quantiles]] → [[Population, sample, parameter, statistic, estimator]] → [[Likelihood Function]] → [[Maximum likelihood estimator]] → [[MLE edge case, support depends on theta]]

## Lecture statements

- L7 Def 1.1 sampling distribution

## On the review guide or a past exam

- Midterm 2 / Sampling distributions, including those of MLEs

## Practice (4)

- Disc4 P1: Uniform max: $n$ with $P(|\max X_i-\theta|\le0.1\theta)\ge0.95$
- Disc4 P2: $\sigma^2=4$: $n$ with $E|\bar X-\mu|^2\le0.1$
- Disc4 P3: $\sigma^2=4$: $n$ with $P(|\bar X-\mu|\le0.1)\ge0.95$
- Disc4 P5: Bernoulli: $n$ with $E|\bar X-p|^2\le0.01$

## Related notes

[[Sampling Distribution]], [[Distribution of the Sample Maximum]]

Source: L7. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
