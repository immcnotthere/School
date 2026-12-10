---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Solving for the constants (small linear systems)]]", "[[nth order linear theory]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.H2"]
ontology_id: "AM20.H2"
kind: "method"
lectures: [13]
cue: "\"Determine whether the functions are linearly independent\"."
operation: "1. Set the combination to zero. 2. Group by powers of $t$. 3. Each coefficient $=0$. 4. Only $k=0$: independent; a nonzero solution: dependent (give the $k$s). Or: $W\\neq0$ somewhere means independent."
source: "L13 section 13.3-13.4"
certified: false
generated_by: "ontology_render.py"
---

# Linear dependence of functions

> [!abstract] AM 20 ontology · `AM20.H2` · method · L13 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $f_1,\dots,f_n$ are dependent if $k_1f_1+\dots+k_nf_n=0$ [[For all, for every|for all]] $t$ with not all $k_i=0$.
- **Cue:** "Determine whether the [[functions]] are [[Linear Independence|linearly independent]]".
- **Operation:** 1. Set the combination to zero. 2. [[Group]] by powers of $t$. 3. Each coefficient $=0$. 4. Only $k=0$: independent; a nonzero solution: dependent (give the $k$s). Or: $W\neq0$ somewhere means independent.

## Rests on (study order)

[[Solving for the constants (small linear systems)]] → [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[First-order linear, integrating factor]] → [[Interval of validity (linear first order)]] → [[Existence and uniqueness (second order)]] → [[Superposition]] → [[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Wronskian and fundamental set]] → [[nth order linear theory]]

## Lecture statements

- L13 Def 3-4 linear (in)dependence

## Practice (6)

- L08P8: $t^2$ and $t|t|$: $W\equiv0$ yet independent
- L13P2: $1,t,t^2,t^3$ independent two ways
- L13P3: $2$, $3t$, $5t-6$: dependent? relation
- L13P6: $t$, $t^2$, $4t-3t^2$: dependent? relation
- L13P7: $\sin t$, $\cos t$, $\sin(t+\pi/4)$
- HW6 Q2: Four polynomials: dependent or independent from the definition, give the relation

## Related notes

[[Linear Independence]], [[Vector Space]]

Source: L13 section 13.3-13.4. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
