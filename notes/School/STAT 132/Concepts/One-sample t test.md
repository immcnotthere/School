---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[t Distribution]]", "[[Type I and II error, power function, level and size]]", "[[p-value]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.R1"]
ontology_id: "STAT132.R1"
kind: "method"
lectures: [15]
cue: "One sample, normal, $\\sigma$ NOT given (only $s$)."
given: "$n$, $\\bar x$, $s$ (with $n-1$), $\\mu_0$, $\\alpha_0$, the direction."
find: "$T$, the decision, the p-value."
operation: "1. Hypotheses (T1). 2. $T=\\frac{\\bar X-\\mu_0}{S/\\sqrt n}$. 3. Reject: $H_1:\\mu>\\mu_0$ if $T\\ge t_{n-1,1-\\alpha_0}$; $H_1:\\mu<\\mu_0$ if $T\\le t_{n-1,\\alpha_0}$; $H_1:\\mu\\neq\\mu_0$ if $|T|\\ge t_{n-1,1-\\alpha_0/2}$. 4. Conclude in words."
formula: "$T=\\frac{\\bar X-\\mu_0}{S/\\sqrt n}\\sim t_{n-1}$ at $\\mu=\\mu_0$."
trap: "If $\\sigma$ IS given, it is a $z$ test (N2 / T3), not $t$."
formula_box: "given"
seen_on: "L15 Example 3.2 (soda machine)"
source: "L15 sections 2-4; Final review guide 3.1"
certified: false
generated_by: "ontology_render.py"
---

# One-sample t test

> [!abstract] STAT 132 ontology · `STAT132.R1` · method · L15 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Test a normal [[mean]] when $\sigma$ is unknown.
- **Cue:** One sample, normal, $\sigma$ NOT given (only $s$).
- **Given:** $n$, $\bar x$, $s$ (with $n-1$), $\mu_0$, $\alpha_0$, the direction.
- **Find:** $T$, the decision, the [[p-value]].
- **Operation:** 1. Hypotheses ([[Null and alternative, simple and composite, one and two-sided|T1]]). 2. $T=\frac{\bar X-\mu_0}{S/\sqrt n}$. 3. Reject: $H_1:\mu>\mu_0$ if $T\ge t_{n-1,1-\alpha_0}$; $H_1:\mu<\mu_0$ if $T\le t_{n-1,\alpha_0}$; $H_1:\mu\neq\mu_0$ if $|T|\ge t_{n-1,1-\alpha_0/2}$. 4. Conclude in words.
- **Formulas:** $T=\frac{\bar X-\mu_0}{S/\sqrt n}\sim t_{n-1}$ at $\mu=\mu_0$.
- **Trap:** If $\sigma$ IS given, it is a $z$ test (N2 / T3), not $t$.
- **Seen on:** L15 Example 3.2 (soda machine)
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]] → [[Population, sample, parameter, statistic, estimator]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Test Statistic and Rejection Region]] → [[Standard normal table and quantiles]] → [[Type I and II error, power function, level and size]] → [[p-value]]

## Unlocks

[[Bracket a p-value from the t table]], [[Paired t Test]], [[Two-sample t test (equal variances)]]

## On the review guide or a past exam

- Final / One-sample t test, one and two-sided rejection regions

## Practice (6)

- [[Egyptian Skulls Two-Sided t Test]]: $H_0:\mu=140$ two-sided
- [[Nursing Homes t Test]]: One-sided t for in-patient days
- [[Pesticide Residue Bayes t Test]]: Improper-prior Bayes test [[Equality (math)|equals]] the t test
- HW5 P3: Toy Yoda mpg, 9 fills, claim $\ge20$, level 0.05
- Disc9 P1: $n=9$, $\bar X=22$, $\sum(X_i-\bar X)^2=72$: one- and two-sided t
- Disc9 P2: $n=8$, $\sum X_i=11.2$, $\sum X_i^2=43.7$: two-sided t at 0.10

## Related notes

[[One-Sided t Test]], [[Two-Sided t Test]], [[t Test as a Likelihood Ratio Test]], [[Power of the t Test]]

Source: L15 sections 2-4; Final review guide 3.1. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
