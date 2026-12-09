---
type: concept
parent: "[[Common Distributions]]"
domain: stats
course: "STAT 132"
status: draft
source: "DeGroot 8.4 t Distributions p.482"
prereqs: ["[[Standard Normal Distribution]]", "[[Random variable]]", "[[Joint distribution of the sample mean and sample variance]]"]
mastery: 0
retention_band: cold
ontology_id: "STAT132.D4"
kind: "formula"
lectures: [10]
formula: "Key use: $\\frac{\\bar X-\\mu}{S/\\sqrt n}\\sim t_{n-1}$ (replace unknown $\\sigma$ by $S$). Mean 0 for $m>1$ (does not exist for $m=1$); variance $\\frac m{m-2}$ for $m>2$. The table's $\\infty$ row is the standard normal."
formula_box: "given"
certified: false
---
# t Distribution

X has the t distribution with m degrees of freedom if $X = Z/(Y/m)^{1/2}$ where Z is standard normal and Y is chi-square with m df, independent of Z.

Cards: [[STAT 132 Cards - DeGroot 8.4 t Distributions#t Distribution]]
