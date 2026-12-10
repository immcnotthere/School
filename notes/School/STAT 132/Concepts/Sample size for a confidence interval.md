---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Confidence interval for a normal mean]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.C5"]
ontology_id: "STAT132.C5"
kind: "method"
lectures: [11]
cue: "\"How many patients so the 99% CI has length at most 1\"."
operation: "Set $2z_{1-\\alpha/2}\\frac{\\sigma}{\\sqrt n}\\le\\ell$ and solve: $n\\ge\\left(\\frac{2z_{1-\\alpha/2}\\sigma}{\\ell}\\right)^2$, round UP."
trap: "Length is the whole width (both sides), not the half-width."
seen_on: "HW4 P2, Disc 6 P3"
source: "L11 section 2.1"
certified: false
generated_by: "ontology_render.py"
---

# Sample size for a confidence interval

> [!abstract] STAT 132 ontology · `STAT132.C5` · method · L11 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** With $\sigma$ known the CI length is $2z_{1-\alpha/2}\sigma/\sqrt n$, which does not depend on the data, so you can pick $n$ in advance.
- **Cue:** "How many patients so the 99% CI has length at most 1".
- **Operation:** Set $2z_{1-\alpha/2}\frac{\sigma}{\sqrt n}\le\ell$ and solve: $n\ge\left(\frac{2z_{1-\alpha/2}\sigma}{\ell}\right)^2$, round UP.
- **Trap:** Length is the whole width (both sides), not the half-width.
- **Seen on:** HW4 P2, Disc 6 P3

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]] → [[Standard normal table and quantiles]] → [[Confidence interval for a normal mean]]

## Lecture statements

- L11 Def 1.1 confidence interval
- L11 Thm 2.1 known sigma z interval

## Practice (2)

- HW4 P2: $\sigma^2=4$: patients for a 99% CI of length $\le1$
- Disc6 P3: $n$ so a 95% CI has length $<0.01\sigma$

Source: L11 section 2.1. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
