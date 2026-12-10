---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[t Distribution]]", "[[Standard normal table and quantiles]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.C1"]
ontology_id: "STAT132.C1"
kind: "method"
lectures: [11]
cue: "\"Construct a 95% confidence interval for $\\mu$\"."
given: "Normal sample, $\\bar x$, $n$, and $\\sigma$ (known) or $s$ (unknown), confidence $1-\\alpha$."
find: "The interval."
operation: "Known $\\sigma$: $\\bar x\\pm z_{1-\\alpha/2}\\frac{\\sigma}{\\sqrt n}$. Unknown $\\sigma$: $\\bar x\\pm t_{n-1,1-\\alpha/2}\\frac{s}{\\sqrt n}$."
trap: "$\\sigma$ known means $z$; estimated by $s$ means $t$ with $n-1$ df. Use $1-\\alpha/2$, not $1-\\alpha$."
formula_box: "memorize"
source: "L11 Theorems 2.1, 2.2"
certified: false
generated_by: "ontology_render.py"
---

# Confidence interval for a normal mean

> [!abstract] STAT 132 ontology · `STAT132.C1` · method · L11 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** A random interval $(L,U)$ with $P(L<\theta<U)=1-\alpha$ before the data are seen.
- **Cue:** "Construct a 95% [[confidence interval]] for $\mu$".
- **Given:** Normal sample, $\bar x$, $n$, and $\sigma$ (known) or $s$ (unknown), confidence $1-\alpha$.
- **Find:** The interval.
- **Operation:** Known $\sigma$: $\bar x\pm z_{1-\alpha/2}\frac{\sigma}{\sqrt n}$. Unknown $\sigma$: $\bar x\pm t_{n-1,1-\alpha/2}\frac{s}{\sqrt n}$.
- **Trap:** $\sigma$ known means $z$; estimated by $s$ means $t$ with $n-1$ df. Use $1-\alpha/2$, not $1-\alpha$.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]] → [[Standard normal table and quantiles]]

## Unlocks

[[Interpreting a confidence interval]], [[Pivotal quantity and the CI for a variance]], [[Confidence intervals and tests are the same thing]], [[Sample size for a confidence interval]], [[Proofs given in class]]

## Lecture statements

- L11 Def 1.1 confidence interval
- L11 Thm 2.1 known sigma z interval
- L11 Thm 2.2 unknown sigma t interval

## On the review guide or a past exam

- Midterm 2 / CI: definition; normal [[mean]] with known and unknown sigma

## Practice (8)

- [[Acid Concentration in Cheese Confidence Interval]]: 90% t interval for mean lactic acid, $n=10$
- [[Rain from Seeded Clouds Confidence Interval]]: 95% t interval, $n=26$
- HW4 P3: Eight values: 90, 95, 99% intervals for $\mu$
- HW4 P4: $E(L^2)$ for the length of a 95% t interval, $n=5$
- Disc6 P2: Show $\bar X\pm\Phi^{-1}(\frac{1+\gamma}2)\frac\sigma{\sqrt n}$ is a $\gamma$ CI
- L11 Ex2.1: Rainfall, known [[Variance (Math)|variance]]: 95% CI
- L11 Ex2.2: Rainfall, unknown variance: 95% t interval
- Quiz2 (Oct 29): In-class quiz, expected squared length of a t interval (as HW4 P4)

## Related notes

[[Confidence Interval for the Mean of a Normal Distribution]], [[Confidence Interval]], [[Confidence Intervals]], [[One-Sided Confidence Intervals]], [[Point Estimate vs Interval Estimate]]

Source: L11 [[Theorems]] 2.1, 2.2. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
