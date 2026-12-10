---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: []
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.P1"]
ontology_id: "STAT132.P1"
kind: "skill"
lectures: [1, 2]
cue: "Every likelihood and every test statistic."
formula: "$\\prod_{i=1}^n \\theta^{x_i}=\\theta^{\\sum x_i}$. $\\;\\prod e^{-\\theta x_i}=e^{-\\theta\\sum x_i}$. $\\;\\log\\prod=\\sum\\log$."
trap: "$\\prod_{i=1}^n c=c^n$, not $nc$."
formula_box: "memorize"
source: "STAT 131 notes, L1"
certified: false
generated_by: "ontology_render.py"
---

# Sum, product and sample notation

> [!abstract] STAT 132 ontology · `STAT132.P1` · skill · L1, L2 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** $\sum_{i=1}^n x_i$ adds, $\prod_{i=1}^n f(x_i)$ multiplies. $X_1,\dots,X_n$ (capital) are random; $x_1,\dots,x_n$ (lower case) are the observed numbers. $\bar X=\frac1n\sum X_i$.
- **Cue:** Every likelihood and every test statistic.
- **Formulas:** $\prod_{i=1}^n \theta^{x_i}=\theta^{\sum x_i}$. $\;\prod e^{-\theta x_i}=e^{-\theta\sum x_i}$. $\;\log\prod=\sum\log$.
- **Trap:** $\prod_{i=1}^n c=c^n$, not $nc$.
- **On the exam sheet:** memorize, not printed

## Unlocks

[[Random variables, pmf, pdf, cdf]], [[Population, sample, parameter, statistic, estimator]], [[Likelihood Function]]

## Lecture statements

- L1 Def 5.1 statistic
- L2 Def 2.1 likelihood

## Related notes

[[Sum and Product Notation]], [[Sample Notation]], [[Probability Notation]]

Source: STAT 131 notes, L1. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
