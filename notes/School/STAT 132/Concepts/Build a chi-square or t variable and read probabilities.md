---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Chi-Square Distribution]]", "[[Joint distribution of the sample mean and sample variance]]", "[[t Distribution]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.D5"]
ontology_id: "STAT132.D5"
kind: "method"
lectures: [8, 9, 10]
cue: "\"Find $c$ such that ... has a $\\chi^2$ / $t$ distribution\", \"$P(\\hat\\sigma^2/\\sigma^2\\le1.5)\\ge0.95$\", \"radius of the circle\"."
operation: "1. Standardize: $\\frac{X_1+X_2}{\\sqrt2}\\sim N(0,1)$, $\\frac{X_1+X_2+X_3}{\\sqrt3}\\sim N(0,1)$. 2. $\\chi^2$: sum of $m$ squared standard normals, so $\\frac13[(X_1+X_2+X_3)^2+(X_4+X_5+X_6)^2]\\sim\\chi^2_2$. 3. $t$: $\\frac{N(0,1)}{\\sqrt{\\chi^2_m/m}}$, so $\\frac{(X_1+X_2)/\\sqrt2}{\\sqrt{(X_3^2+X_4^2+X_5^2)/3}}\\sim t_3$, giving $c=\\sqrt{3/2}$. 4. Sample variance events: multiply through by $n/\\sigma^2$ (or $(n-1)/\\sigma^2$) so $P(\\hat\\sigma^2\\le1.5\\sigma^2)=P(\\chi^2_{n-1}\\le1.5n)$, then scan the table for $n$."
trap: "Known $\\mu$: $\\sum(X_i-\\mu)^2/\\sigma^2\\sim\\chi^2_n$. Estimated by $\\bar X$: $\\chi^2_{n-1}$."
seen_on: "HW3 P1, P2, P5; HW4 P1; Disc 5 P2, P3, P5; Disc 6 P1"
source: "L8, L9, L10"
certified: false
generated_by: "ontology_render.py"
---

# Build a chi-square or t variable and read probabilities

> [!abstract] STAT 132 ontology · `STAT132.D5` · method · L8, L9, L10 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Rescale sums of normals until they match a named distribution, then use the table.
- **Cue:** "Find $c$ such that ... has a $\chi^2$ / $t$ distribution", "$P(\hat\sigma^2/\sigma^2\le1.5)\ge0.95$", "radius of the circle".
- **Operation:** 1. Standardize: $\frac{X_1+X_2}{\sqrt2}\sim N(0,1)$, $\frac{X_1+X_2+X_3}{\sqrt3}\sim N(0,1)$. 2. $\chi^2$: sum of $m$ squared standard normals, so $\frac13[(X_1+X_2+X_3)^2+(X_4+X_5+X_6)^2]\sim\chi^2_2$. 3. $t$: $\frac{N(0,1)}{\sqrt{\chi^2_m/m}}$, so $\frac{(X_1+X_2)/\sqrt2}{\sqrt{(X_3^2+X_4^2+X_5^2)/3}}\sim t_3$, giving $c=\sqrt{3/2}$. 4. [[Variance (Math)|Sample variance]] events: multiply through by $n/\sigma^2$ (or $(n-1)/\sigma^2$) so $P(\hat\sigma^2\le1.5\sigma^2)=P(\chi^2_{n-1}\le1.5n)$, then scan the table for $n$.
- **Trap:** Known $\mu$: $\sum(X_i-\mu)^2/\sigma^2\sim\chi^2_n$. Estimated by $\bar X$: $\chi^2_{n-1}$.
- **Seen on:** HW3 P1, P2, P5; HW4 P1; Disc 5 P2, P3, P5; Disc 6 P1

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]] → [[t Distribution]]

## On the review guide or a past exam

- Midterm 2 / Chi-square: cX is Gamma, using the chi-square table

## Practice (12)

- [[Acid Concentration in Cheese]]: Rescale a [[mean]] squared deviation by $k/\sigma^2$ to use the $\chi^2$ table
- [[Chi-Square Quantile for Sample Variance]]: Scale $\hat\sigma^2$ by $n/\sigma^2$ for a $\chi^2$ quantile
- [[Sample Size for Mean and SD Precision]]: Joint precision factors by independence of $\bar X$ and $S^2$
- HW3 P5: Smallest $n$ with $P(\hat\sigma^2/\sigma^2\le1.5)\ge0.95$
- HW4 P1: $c$ so $\frac{c(X_1-X_2)}{\sqrt{X_3^2+\dots+X_6^2}}$ is $t$, df
- Disc5 P2: Smallest circle holding $(X,Y)$ with [[Probability theory|probability]] 0.99
- Disc5 P3: $c$ so $c[(X_1+X_2+X_3)^2+(X_4+X_5+X_6)^2]$ is $\chi^2$
- Disc5 P5: $n=16$: $P(\frac{\sigma^2}2\le\frac1n\sum(X_i-\mu)^2\le2\sigma^2)$ and with $\bar X$
- Disc6 P1: $c$ so $\frac{c(X_1+X_2)}{\sqrt{X_3^2+X_4^2+X_5^2}}$ is $t$
- L8 Ex2.1: Variance estimation with the $\chi^2$ link
- L8 Ex2.2: A $\chi^2$ probability for a variance estimate
- L10 Ex3.1-3.4: Building and using $t$ variables

## Related notes

[[Sum of Squares of iid Standard Normal Is Chi-Square]], [[Sample Variance Chi-Square Distribution]]

Source: L8, L9, L10. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
