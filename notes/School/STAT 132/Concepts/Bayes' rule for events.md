---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Random variables, pmf, pdf, cdf]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.P7"]
ontology_id: "STAT132.P7"
kind: "method"
lectures: [1]
cue: "A test or machine with a known error rate and a base rate; \"given that it was flagged\"."
operation: "1. Name the events. 2. Prior $P(A)$, likelihoods $P(B\\mid A)$, $P(B\\mid A^c)$. 3. Total probability for $P(B)$. 4. Divide."
trap: "A rare $A$ keeps $P(A\\mid B)$ small even with an accurate test."
source: "L1 section 1.1"
certified: false
generated_by: "ontology_render.py"
---

# Bayes' rule for events

> [!abstract] STAT 132 ontology · `STAT132.P7` · method · L1 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Turn $P(B\mid A)$ into $P(A\mid B)$ with the base rate: $P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B\mid A)P(A)+P(B\mid A^c)P(A^c)}$. The denominator is the law of total [[Probability theory|probability]].
- **Cue:** A test or machine with a known error rate and a base rate; "given that it was flagged".
- **Operation:** 1. Name the events. 2. Prior $P(A)$, likelihoods $P(B\mid A)$, $P(B\mid A^c)$. 3. Total probability for $P(B)$. 4. Divide.
- **Trap:** A rare $A$ keeps $P(A\mid B)$ small even with an accurate test.

## Rests on (study order)

[[Sum, product and sample notation]] → [[Random variables, pmf, pdf, cdf]]

## Practice (2)

- [[Defective Items, Two Machines]]: Two machines: total probability, [[Bayes' rule]], Binomial
- [[Plagiarism Screening Tool]]: $P(\text{copied}\mid\text{flagged})\approx0.269$

## Related notes

[[Bayes' Rule]], [[Evidence (Bayes' Rule)]]

Source: L1 section 1.1. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
