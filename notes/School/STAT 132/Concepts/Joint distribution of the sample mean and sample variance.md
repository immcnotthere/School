---
type: theorem
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Sampling Distribution]]", "[[Chi-Square Distribution]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.D3"]
ontology_id: "STAT132.D3"
kind: "theorem"
lectures: [9]
formula: "$S^2=\\frac1{n-1}\\sum(X_i-\\bar X)^2$. The Midterm 2 guide writes it with $\\hat\\sigma^2=\\frac1n\\sum(X_i-\\bar X)^2$: $\\frac{n\\hat\\sigma^2}{\\sigma^2}\\sim\\chi^2_{n-1}$ (same statement, since $n\\hat\\sigma^2=(n-1)S^2$)."
trap: "$n-1$ degrees of freedom: one is used up by estimating $\\mu$ with $\\bar X$."
formula_box: "memorize"
source: "L9 Theorem 1.1"
certified: false
generated_by: "ontology_render.py"
---

# Joint distribution of the sample mean and sample variance

> [!abstract] STAT 132 ontology · `STAT132.D3` · theorem · L9 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** For $X_1,\dots,X_n$ iid $N(\mu,\sigma^2)$: (1) $\bar X\sim N(\mu,\sigma^2/n)$; (2) $\frac{(n-1)S^2}{\sigma^2}=\frac{\sum(X_i-\bar X)^2}{\sigma^2}\sim\chi^2_{n-1}$; (3) $\bar X$ and $S^2$ are independent.
- **Formulas:** $S^2=\frac1{n-1}\sum(X_i-\bar X)^2$. The Midterm 2 guide writes it with $\hat\sigma^2=\frac1n\sum(X_i-\bar X)^2$: $\frac{n\hat\sigma^2}{\sigma^2}\sim\chi^2_{n-1}$ (same statement, since $n\hat\sigma^2=(n-1)S^2$).
- **Trap:** $n-1$ [[Degree of Freedom|degrees of freedom]]: one is used up by estimating $\mu$ with $\bar X$.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]]

## Unlocks

[[t Distribution]], [[Pivotal quantity and the CI for a variance]], [[Mean squared error and the bias-variance decomposition]], [[Build a chi-square or t variable and read probabilities]], [[Proofs given in class]]

## Lecture statements

- L9 Thm 1.1 Xbar, S^2, independent

## On the review guide or a past exam

- Midterm 2 / Sample [[mean]] normal, [[Variance (Math)|sample variance]] chi-square, independent

## Practice (10)

- [[Acid Concentration in Cheese]]: Rescale a mean squared deviation by $k/\sigma^2$ to use the $\chi^2$ table
- [[Chi-Square Quantile for Sample Variance]]: Scale $\hat\sigma^2$ by $n/\sigma^2$ for a $\chi^2$ quantile
- [[Sample Size for Mean and SD Precision]]: Joint precision factors by independence of $\bar X$ and $S^2$
- HW3 P1: Distribution of $n(\bar X-\mu)^2/\sigma^2$
- HW4 P4: $E(L^2)$ for the length of a 95% t interval, $n=5$
- Disc5 P4: $\hat\sigma^2\sim$ Gamma$(\frac{n-1}2,\frac n{2\sigma^2})$
- L8 Ex2.1: Variance estimation with the $\chi^2$ link
- L8 Ex2.3: [[Sampling distribution]] of the variance
- L9 proofs: Distribution of $\bar X$, of $S^2$, and their independence
- Quiz2 (Oct 29): In-class quiz, expected squared length of a t interval (as HW4 P4)

## Related notes

[[Independence of Sample Mean and Sample Variance]], [[Sample Variance Chi-Square Distribution]], [[Sample Mean and Sample Variance]], [[Orthogonal Transformation of iid Standard Normals]]

Source: L9 Theorem 1.1. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
