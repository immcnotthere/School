---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Chi-Square Distribution]]", "[[p-value]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.Q1"]
ontology_id: "STAT132.Q1"
kind: "method"
lectures: [17]
cue: "Counts in categories, \"fair die\", \"does the data fit\"."
given: "Observed counts $N_1,\\dots,N_k$ (total $n$), null probabilities, $\\alpha_0$."
find: "$Q$, decision, p-value."
operation: "1. $E_i=np_i^{(0)}$. 2. $Q=\\sum_{i=1}^k\\frac{(N_i-E_i)^2}{E_i}$. 3. Reject if $Q\\ge\\chi^2_{k-1,1-\\alpha_0}$; p-value $=1-F_{\\chi^2_{k-1}}(Q)$. 4. Check each $E_i\\ge5$. Continuous data: bin into $k$ intervals first."
formula: "$Q=\\sum\\frac{(N_i-E_i)^2}{E_i}$, df $k-1$."
trap: "df is categories minus 1, not $n-1$. Always an upper-tail test."
formula_box: "given"
source: "L17 section 2; Final review guide 4"
certified: false
generated_by: "ontology_render.py"
---

# Chi-square goodness-of-fit test

> [!abstract] STAT 132 ontology · `STAT132.Q1` · method · L17 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Checks whether category counts could plausibly come from hypothesized probabilities $p_1^{(0)},\dots,p_k^{(0)}$.
- **Cue:** Counts in categories, "fair die", "does the data fit".
- **Given:** Observed counts $N_1,\dots,N_k$ (total $n$), null probabilities, $\alpha_0$.
- **Find:** $Q$, decision, [[p-value]].
- **Operation:** 1. $E_i=np_i^{(0)}$. 2. $Q=\sum_{i=1}^k\frac{(N_i-E_i)^2}{E_i}$. 3. Reject if $Q\ge\chi^2_{k-1,1-\alpha_0}$; p-value $=1-F_{\chi^2_{k-1}}(Q)$. 4. Check each $E_i\ge5$. [[Continuity|Continuous]] data: bin into $k$ intervals first.
- **Formulas:** $Q=\sum\frac{(N_i-E_i)^2}{E_i}$, df $k-1$.
- **Trap:** df is categories minus 1, not $n-1$. Always an upper-tail test.
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Population, sample, parameter, statistic, estimator]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Test Statistic and Rejection Region]] → [[Standard normal table and quantiles]] → [[Type I and II error, power function, level and size]] → [[p-value]]

## Unlocks

[[Chi-square test of independence (contingency table)]], [[Likelihood Ratio Test for Multinomial Proportions]]

## Lecture statements

- L17 Thm 2.1 chi-square goodness of fit

## On the review guide or a past exam

- Final / Chi-square goodness of fit, expected counts, k-1 df

## Practice (5)

- [[Ball Bearings Normal Fit]]: Bin log-lifetimes into 4 equal-probability intervals, test normality
- [[Blood Types Chi-Square Test]]: Observed blood-type counts vs hypothesized probabilities
- [[Blood Types Likelihood Ratio Test]]: LRT statistic vs $Q$ on the same data
- [[Montana Outlook Poll]]: Responses uniform across three categories?
- [[Testing a Proportion via Chi-Square]]: Two-category $\chi^2$ instead of a $z$ test

## Related notes

[[Chi-Square Test of Goodness-of-Fit]], [[Chi-Square Goodness-of-Fit Statistic]], [[Continuous Distribution Goodness-of-Fit]]

Source: L17 section 2; Final review guide 4. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
