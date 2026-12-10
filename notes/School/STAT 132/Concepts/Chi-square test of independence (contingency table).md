---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Chi-square goodness-of-fit test]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.Q2"]
ontology_id: "STAT132.Q2"
kind: "method"
lectures: [17]
cue: "A two-way table, \"is X related to Y\"."
operation: "1. Row totals $N_{i\\cdot}$, column totals $N_{\\cdot j}$, grand total $n$. 2. $E_{ij}=\\frac{N_{i\\cdot}N_{\\cdot j}}{n}$. 3. $Q=\\sum_i\\sum_j\\frac{(N_{ij}-E_{ij})^2}{E_{ij}}$. 4. Reject if $Q\\ge\\chi^2_{(R-1)(C-1),1-\\alpha_0}$."
formula: "$E_{ij}=\\frac{N_{i\\cdot}N_{\\cdot j}}{n}$, df $(R-1)(C-1)$."
trap: "A 2x3 table has df $1\\cdot2=2$."
formula_box: "given"
seen_on: "L17 Example 3.1 (curriculum vs candidate), Example 3.2 (personal finance vs income bracket)"
source: "L17 section 3; Final review guide 4"
certified: false
generated_by: "ontology_render.py"
---

# Chi-square test of independence (contingency table)

> [!abstract] STAT 132 ontology · `STAT132.Q2` · method · L17 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Tests whether two categorical variables are independent from an $R\times C$ table of counts $N_{ij}$.
- **Cue:** A two-way table, "is X related to Y".
- **Operation:** 1. Row totals $N_{i\cdot}$, column totals $N_{\cdot j}$, grand total $n$. 2. $E_{ij}=\frac{N_{i\cdot}N_{\cdot j}}{n}$. 3. $Q=\sum_i\sum_j\frac{(N_{ij}-E_{ij})^2}{E_{ij}}$. 4. Reject if $Q\ge\chi^2_{(R-1)(C-1),1-\alpha_0}$.
- **Formulas:** $E_{ij}=\frac{N_{i\cdot}N_{\cdot j}}{n}$, df $(R-1)(C-1)$.
- **Trap:** A 2x3 table has df $1\cdot2=2$.
- **Seen on:** L17 Example 3.1 (curriculum vs candidate), Example 3.2 (personal finance vs income bracket)
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Population, sample, parameter, statistic, estimator]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Test Statistic and Rejection Region]] → [[Standard normal table and quantiles]] → [[Type I and II error, power function, level and size]] → [[p-value]] → [[Chi-square goodness-of-fit test]]

## Lecture statements

- L17 Thm 3.1 independence, (R-1)(C-1)

## On the review guide or a past exam

- Final / Contingency table independence, (R-1)(C-1) df

## Related notes

[[Chi-Square Test of Goodness-of-Fit]]

Source: L17 section 3; Final review guide 4. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
