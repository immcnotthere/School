---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[One-sample t test]]", "[[p-value]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.R2"]
ontology_id: "STAT132.R2"
kind: "method"
lectures: [15]
cue: "\"Find a lower and upper bound for the p-value\"."
operation: "1. Row $n-1$. 2. Find the two table values $t_{n-1,p_1}<t<t_{n-1,p_2}$. 3. One-sided: $1-p_2<\\text{p-value}<1-p_1$. 4. Two-sided: double both bounds."
trap: "Two-sided doubles. A negative $t$ in a lower-tailed test: use symmetry."
seen_on: "L15 Example 3.3"
source: "L15 section 4.2"
certified: false
generated_by: "ontology_render.py"
---

# Bracket a p-value from the t table

> [!abstract] STAT 132 ontology · `STAT132.R2` · method · L15 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** The table only lists some quantiles, so give the [[p-value]] as an interval.
- **Cue:** "Find a lower and upper bound for the p-value".
- **Operation:** 1. Row $n-1$. 2. Find the two table values $t_{n-1,p_1}<t<t_{n-1,p_2}$. 3. One-sided: $1-p_2<\text{p-value}<1-p_1$. 4. Two-sided: double both bounds.
- **Trap:** Two-sided doubles. A negative $t$ in a lower-tailed test: use symmetry.
- **Seen on:** L15 Example 3.3

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]] → [[Population, sample, parameter, statistic, estimator]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Test Statistic and Rejection Region]] → [[Standard normal table and quantiles]] → [[Type I and II error, power function, level and size]] → [[p-value]] → [[One-sample t test]]

## On the review guide or a past exam

- Final / [[One-sample t test]], one and two-sided rejection regions

## Related notes

[[p-values for t Tests]]

Source: L15 section 4.2. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
