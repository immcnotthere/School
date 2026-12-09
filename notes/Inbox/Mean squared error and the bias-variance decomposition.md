---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Unbiased estimator and bias]]", "[[Joint distribution of the sample mean and sample variance]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.E2"]
ontology_id: "STAT132.E2"
kind: "method"
lectures: [12]
cue: "\"Compute the MSE\", \"which estimator is better\"."
operation: "1. $\\operatorname{Var}(\\delta)$ (P3; for $S^2$ use $\\operatorname{Var}\\chi^2_{n-1}=2(n-1)$). 2. $\\operatorname{Bias}$ (E1). 3. Add $\\operatorname{Var}+\\operatorname{Bias}^2$. 4. Compare estimators: smaller MSE is better, even if biased."
formula: "$E[(\\delta-\\theta)^2]=\\operatorname{Var}(\\delta)+\\operatorname{Bias}^2(\\delta)$."
trap: "Unbiased does not mean smallest MSE ($\\hat\\sigma^2$ beats $S^2$ in MSE for normal data)."
formula_box: "given"
source: "L12 section 2; Final review guide 1"
certified: false
generated_by: "ontology_render.py"
---

# Mean squared error and the bias-variance decomposition

> [!abstract] STAT 132 ontology · `STAT132.E2` · method · L12 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** $\operatorname{MSE}(\delta)=E[(\delta(X)-\theta)^2]$ scores an estimator by both its center and its [[Variability|spread]].
- **Cue:** "Compute the MSE", "which estimator is better".
- **Operation:** 1. $\operatorname{Var}(\delta)$ (P3; for $S^2$ use $\operatorname{Var}\chi^2_{n-1}=2(n-1)$). 2. $\operatorname{Bias}$ ([[Unbiased estimator and bias|E1]]). 3. Add $\operatorname{Var}+\operatorname{Bias}^2$. 4. Compare estimators: smaller MSE is better, even if biased.
- **Formulas:** $E[(\delta-\theta)^2]=\operatorname{Var}(\delta)+\operatorname{Bias}^2(\delta)$.
- **Trap:** Unbiased does not [[mean]] smallest MSE ($\hat\sigma^2$ beats $S^2$ in MSE for normal data).
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[Population, sample, parameter, statistic, estimator]] → [[The distribution sheet]] → [[Likelihood Function]] → [[Maximum likelihood estimator]] → [[MLE edge case, support depends on theta]] → [[Unbiased estimator and bias]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]]

## Unlocks

[[Proofs given in class]]

## Lecture statements

- L12 Def 1.1-1.2 unbiased, bias
- L12 Def 2.1 / Thm 2.1 MSE decomposition

## On the review guide or a past exam

- Final / MSE and its decomposition

## Practice (2)

- [[Electronic Components Bias and MSE Comparison]]: $3/T$, $2/T$, $1/T$ for a failure rate, compare MSE
- Disc7 P3: $\alpha\bar X_m+(1-\alpha)\bar Y_n$: unbiased when, minimum-variance $\alpha$

## Related notes

[[Mean Squared Error (MSE)]], [[MSE Bias-Variance Decomposition]], [[Minimum MSE Estimator of the Normal Variance]]

Source: L12 section 2; Final review guide 1. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
