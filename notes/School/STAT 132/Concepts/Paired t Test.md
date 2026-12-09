---
type: concept
parent: "[[Statistical Inference]]"
domain: stats
course: "STAT 132"
status: draft
source: "DeGroot 9.5 The t Test p.596"
prereqs: ["[[One-Sided t Test]]", "[[One-sample t test]]"]
mastery: 0
retention_band: cold
contrasts_with: ["[[Two-sample t test (equal variances)]]"]
ontology_id: "STAT132.R3"
kind: "method"
lectures: [15]
cue: "\"Before and after\", \"same volunteers\", \"measured under both conditions\"."
operation: "1. $D_i$, $\\bar d$, $s_D$. 2. $T=\\frac{\\bar D-0}{S_D/\\sqrt n}$, $n-1$ df ($n$ = number of PAIRS). 3. Decide as in R1."
trap: "Not a two-sample test: the samples are not independent."
formula_box: "given"
seen_on: "L15 sleep medication example"
certified: false
---
# Paired t Test

Differences between paired measurements on the same unit are treated as a normal random sample and tested with a one-sample t test.

Cards: [[STAT 132 Cards - DeGroot 9.5 The t Test#Paired t Test]]
