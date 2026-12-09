---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Joint distribution of the sample mean and sample variance]]", "[[Confidence interval for a normal mean]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.C3"]
ontology_id: "STAT132.C3"
kind: "method"
lectures: [11]
cue: "\"Confidence interval for $\\sigma^2$\" (HW4 #5)."
operation: "1. Find a pivot, e.g. $\\frac{(n-1)S^2}{\\sigma^2}\\sim\\chi^2_{n-1}$. 2. $P(\\chi^2_{n-1,\\alpha/2}<\\text{pivot}<\\chi^2_{n-1,1-\\alpha/2})=1-\\alpha$. 3. Isolate $\\sigma^2$: $\\left(\\frac{(n-1)s^2}{\\chi^2_{n-1,1-\\alpha/2}},\\ \\frac{(n-1)s^2}{\\chi^2_{n-1,\\alpha/2}}\\right)$."
trap: "Dividing by the bigger quantile gives the LOWER endpoint."
source: "L11 section 4"
certified: false
generated_by: "ontology_render.py"
---

# Pivotal quantity and the CI for a variance

> [!abstract] STAT 132 ontology · `STAT132.C3` · method · L11 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** A pivot is a [[function]] of data and $\theta$ whose distribution does not depend on $\theta$. Trap it between quantiles and solve for $\theta$.
- **Cue:** "[[Confidence interval]] for $\sigma^2$" (HW4 #5).
- **Operation:** 1. Find a pivot, e.g. $\frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$. 2. $P(\chi^2_{n-1,\alpha/2}<\text{pivot}<\chi^2_{n-1,1-\alpha/2})=1-\alpha$. 3. Isolate $\sigma^2$: $\left(\frac{(n-1)s^2}{\chi^2_{n-1,1-\alpha/2}},\ \frac{(n-1)s^2}{\chi^2_{n-1,\alpha/2}}\right)$.
- **Trap:** Dividing by the bigger quantile gives the LOWER endpoint.

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]] → [[Standard normal table and quantiles]] → [[Confidence interval for a normal mean]]

## Lecture statements

- L11 Def 1.1 confidence interval
- L11 Def 4.1 pivotal quantity

## On the review guide or a past exam

- Midterm 2 / CI: other [[parameters]] ([[Variance (Math)|variance]]), pivotal quantities

## Practice (5)

- [[Electronic Components Upper Confidence Limit]]: Pivot $\theta T\sim$ Gamma(3,1), 98% upper limit
- [[Pivotal Quantity for the Exponential MLE]]: $\hat\theta/\theta$ is pivotal; [[Probability theory|probability]] within 10%
- HW4 P5: $n=15$, $S^2=0.0225$: 95% CI for $\sigma^2$
- Disc6 P4: Exponential [[mean]]: CI from the pivot $\frac1\mu\sum X_i$
- L11 Ex4.1-4.2: CI for a variance

## Related notes

[[Pivotal Quantity]], [[Confidence Interval from a Pivotal]], [[Pivotal Quantity (Preview)]]

Source: L11 section 4. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
