---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[One-sample t test]]", "[[Chi-Square Distribution]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.R4"]
ontology_id: "STAT132.R4"
kind: "method"
lectures: [16]
cue: "Two separate groups, two sample sizes $m$, $n$."
given: "$m$, $n$, $\\bar x$, $\\bar y$, and $SS_X$, $SS_Y$ (or the sample variances: $SS_X=(m-1)s_X^2$)."
find: "$U$, decision, p-value."
operation: "1. Hypotheses on $\\mu_1-\\mu_2$. 2. $SS_X=\\sum(X_i-\\bar X)^2$, $SS_Y=\\sum(Y_j-\\bar Y)^2$. 3. $U$ below. 4. Reject: $H_1:\\mu_1>\\mu_2$ if $U\\ge t_{m+n-2,1-\\alpha_0}$; $<$: $U\\le t_{m+n-2,\\alpha_0}$; $\\neq$: $|U|\\ge t_{m+n-2,1-\\alpha_0/2}$."
formula: "$U=\\frac{\\sqrt{m+n-2}\\,(\\bar X-\\bar Y)}{\\sqrt{\\frac1m+\\frac1n}\\sqrt{SS_X+SS_Y}}\\sim t_{m+n-2}$ when $\\mu_1=\\mu_2$."
trap: "Given $s^2$ instead of $SS$: multiply by $m-1$ / $n-1$. df is $m+n-2$."
formula_box: "given"
source: "L16; Final review guide 3.2"
certified: false
generated_by: "ontology_render.py"
---

# Two-sample t test (equal variances)

> [!abstract] STAT 132 ontology · `STAT132.R4` · method · L16 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Compare means of two INDEPENDENT normal samples with a common unknown $\sigma^2$.
- **Cue:** Two separate groups, two sample sizes $m$, $n$.
- **Given:** $m$, $n$, $\bar x$, $\bar y$, and $SS_X$, $SS_Y$ (or the sample variances: $SS_X=(m-1)s_X^2$).
- **Find:** $U$, decision, [[p-value]].
- **Operation:** 1. Hypotheses on $\mu_1-\mu_2$. 2. $SS_X=\sum(X_i-\bar X)^2$, $SS_Y=\sum(Y_j-\bar Y)^2$. 3. $U$ below. 4. Reject: $H_1:\mu_1>\mu_2$ if $U\ge t_{m+n-2,1-\alpha_0}$; $<$: $U\le t_{m+n-2,\alpha_0}$; $\neq$: $|U|\ge t_{m+n-2,1-\alpha_0/2}$.
- **Formulas:** $U=\frac{\sqrt{m+n-2}\,(\bar X-\bar Y)}{\sqrt{\frac1m+\frac1n}\sqrt{SS_X+SS_Y}}\sim t_{m+n-2}$ when $\mu_1=\mu_2$.
- **Trap:** Given $s^2$ instead of $SS$: multiply by $m-1$ / $n-1$. df is $m+n-2$.
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]] → [[Population, sample, parameter, statistic, estimator]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Test Statistic and Rejection Region]] → [[Standard normal table and quantiles]] → [[Type I and II error, power function, level and size]] → [[p-value]] → [[One-sample t test]]

## Unlocks

[[Welch approximation (unequal variances)]]

## Lecture statements

- L16 Thm 2.1 two-sample U

## On the review guide or a past exam

- Final / [[Two-sample t test]], statistic U with m+n-2 df

## Practice (6)

- [[Comparing Copper Ores Two-Sided t Test]]: Two-sided two-sample t, equal variances
- [[Lengths of Fibers One-Sided vs Two-Sided]]: Same $U$, opposite decisions one- vs two-sided
- [[Rain from Seeded Clouds Two-Sample t Test]]: Seeded vs unseeded, one-sided two-sample
- [[Roman Pottery One-Sided t Test]]: Two sites, unequal $m$, $n$, one-sided
- HW5 P5: Drugs A (8) vs B (6), two-sided, level 0.10
- Disc9 P3: Drugs A vs B, one-sided two-sample at 0.10

## Related notes

[[Two-Sample t Test]], [[Two-Sample t Statistic]], [[p-values for Two-Sample t Tests]], [[Power of Two-Sample t Test]], [[Welch's t Approximation]], [[Behrens-Fisher Problem]]

Source: L16; Final review guide 3.2. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
