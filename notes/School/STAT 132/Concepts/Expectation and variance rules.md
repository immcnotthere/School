---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Random variables, pmf, pdf, cdf]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.P3"]
ontology_id: "STAT132.P3"
kind: "skill"
lectures: [1, 12]
formula: "$E[aX+b]=aE[X]+b$. $\\;\\operatorname{Var}(aX+b)=a^2\\operatorname{Var}X$. $\\;\\operatorname{Var}X=E[X^2]-(E X)^2$. Independent: $\\operatorname{Var}(\\sum X_i)=\\sum\\operatorname{Var}X_i$. So $E\\bar X=\\mu$, $\\operatorname{Var}\\bar X=\\sigma^2/n$."
trap: "$\\operatorname{Var}(-X)=\\operatorname{Var}X$. Constants come out squared."
formula_box: "memorize"
source: "L1 section 1.4"
certified: false
generated_by: "ontology_render.py"
---

# Expectation and variance rules

> [!abstract] STAT 132 ontology · `STAT132.P3` · skill · L1, L12 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** [[linearity|Linear]] rules used in every bias and [[Variance (Math)|variance]] calculation.
- **Formulas:** $E[aX+b]=aE[X]+b$. $\;\operatorname{Var}(aX+b)=a^2\operatorname{Var}X$. $\;\operatorname{Var}X=E[X^2]-(E X)^2$. Independent: $\operatorname{Var}(\sum X_i)=\sum\operatorname{Var}X_i$. So $E\bar X=\mu$, $\operatorname{Var}\bar X=\sigma^2/n$.
- **Trap:** $\operatorname{Var}(-X)=\operatorname{Var}X$. Constants come out squared.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]]

## Unlocks

[[The distribution sheet]], [[Law of large numbers and central limit theorem]], [[Loss functions and Bayes estimators]], [[Sampling Distribution]], [[Unbiased estimator and bias]]

## Lecture statements

- L12 Def 1.1-1.2 unbiased, bias

## Practice (1)

- Disc1 P5: Prior $2(1-p)$: prior [[mean]] and variance

## Related notes

[[Expectation and Variance]]

Source: L1 section 1.4. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
