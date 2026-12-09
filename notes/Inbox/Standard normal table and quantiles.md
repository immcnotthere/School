---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Random variables, pmf, pdf, cdf]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.P6"]
ontology_id: "STAT132.P6"
kind: "skill"
lectures: [11, 13, 14]
formula: "$z_{0.95}=1.645$, $z_{0.975}=1.96$, $z_{0.995}=2.576$. Symmetry: $z_{\\alpha}=-z_{1-\\alpha}$, $t_{m,\\alpha}=-t_{m,1-\\alpha}$. The $\\chi^2$ is not symmetric: look both tails up."
trap: "Check whether a table gives lower or upper tail before reading it. The professor gives NO separate normal table: read normal probabilities off the $t$ table's $\\infty$ row (Oct 29, Nov 5)."
formula_box: "memorize"
source: "handout normal table, L11"
certified: false
generated_by: "ontology_render.py"
---

# Standard normal table and quantiles

> [!abstract] STAT 132 ontology · `STAT132.P6` · skill · L11, L13, L14 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** $\Phi(z)=P(Z\le z)$. The $p$ quantile $z_p$ solves $\Phi(z_p)=p$. Same idea for $t_{m,p}$ and $\chi^2_{m,p}$ (lower-tail [[Probability theory|probability]] $p$).
- **Formulas:** $z_{0.95}=1.645$, $z_{0.975}=1.96$, $z_{0.995}=2.576$. Symmetry: $z_{\alpha}=-z_{1-\alpha}$, $t_{m,\alpha}=-t_{m,1-\alpha}$. The $\chi^2$ is not symmetric: look both tails up.
- **Trap:** Check whether a table gives lower or upper tail before reading it. The professor gives NO separate normal table: read normal probabilities off the $t$ table's $\infty$ row (Oct 29, Nov 5).
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]]

## Unlocks

[[Confidence interval for a normal mean]], [[Type I and II error, power function, level and size]], [[Most powerful test at level alpha_0 (Neyman-Pearson)]], [[Sample size from a sampling distribution]]

## Lecture statements

- L11 Def 1.1 confidence interval

Source: handout normal table, L11. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
