---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Type I and II error, power function, level and size]]", "[[Likelihood Function]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.N1"]
ontology_id: "STAT132.N1"
kind: "method"
lectures: [14]
cue: "Two specific values of $\\theta$ and costs $a$, $b$ for the two errors."
operation: "1. $f_0(x)=f_n(x\\mid\\theta_0)$, $f_1(x)=f_n(x\\mid\\theta_1)$. 2. Ratio $\\frac{f_1(x)}{f_0(x)}$, simplify to a function of the sufficient summary ($\\bar x$ or $\\sum x_i$). 3. Reject when $\\frac{f_1}{f_0}>\\frac ab$ (either choice at equality). 4. Rewrite as \"$\\bar x>c$\" by taking logs."
formula: "Reject $H_0$ if $\\frac{f_1(x)}{f_0(x)}>\\frac ab$."
trap: "When you divide by a negative number in the log step, the inequality flips (happens when $\\theta_1<\\theta_0$)."
formula_box: "given"
source: "L14 section 3.1; Final review guide 2"
certified: false
generated_by: "ontology_render.py"
---

# Minimize a alpha plus b beta, likelihood ratio test

> [!abstract] STAT 132 ontology · `STAT132.N1` · method · L14 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** For simple $H_0:\theta=\theta_0$ vs $H_1:\theta=\theta_1$, the test minimizing $a\alpha+b\beta$ rejects when the likelihood ratio favors $H_1$ enough.
- **Cue:** Two specific values of $\theta$ and costs $a$, $b$ for the two errors.
- **Operation:** 1. $f_0(x)=f_n(x\mid\theta_0)$, $f_1(x)=f_n(x\mid\theta_1)$. 2. Ratio $\frac{f_1(x)}{f_0(x)}$, simplify to a [[function]] of the sufficient summary ($\bar x$ or $\sum x_i$). 3. Reject when $\frac{f_1}{f_0}>\frac ab$ (either choice at [[Equality (math)|equality]]). 4. Rewrite as "$\bar x>c$" by taking logs.
- **Formulas:** Reject $H_0$ if $\frac{f_1(x)}{f_0(x)}>\frac ab$.
- **Trap:** When you divide by a negative number in the log step, the inequality flips (happens when $\theta_1<\theta_0$).
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Population, sample, parameter, statistic, estimator]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Test Statistic and Rejection Region]] → [[Standard normal table and quantiles]] → [[Type I and II error, power function, level and size]] → [[Likelihood Function]]

## Unlocks

[[Most powerful test at level alpha_0 (Neyman-Pearson)]], [[Likelihood Ratio Test for Multinomial Proportions]], [[Proofs given in class]]

## On the review guide or a past exam

- Final / Minimize a alpha + b beta: likelihood ratio above a over b

## Practice (1)

- HW5 P2: 3 coin flips, $p=\frac12$ vs $\frac34$: minimize $\alpha+\beta$

## Related notes

[[Likelihood Ratio Test]]

Source: L14 section 3.1; Final review guide 2. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
