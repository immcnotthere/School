---
type: theorem
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Existence and uniqueness (second order)]]", "[[Wronskian and fundamental set]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.H1"]
ontology_id: "AM20.H1"
kind: "theorem"
lectures: [13]
source: "L13 sections 13.1-13.2"
certified: false
generated_by: "ontology_render.py"
---

# nth order linear theory

> [!abstract] AM 20 ontology · `AM20.H1` · theorem · L13 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $y^{(n)}+p_1y^{(n-1)}+\dots+p_ny=g$. [[Existence and uniqueness]] with $n$ [[Initial Value Problem|initial conditions]]; $n$ solutions with $W\neq0$ form a [[Fundamental Set of Solutions|fundamental set]]; [[general solution]] has $n$ constants. Operator form $L[y]=y^{(n)}+p_1(t)y^{(n-1)}+\dots+p_n(t)y$; the $n\times n$ [[Wronskian]] $W(y_1,\dots,y_n)$ has rows $y,y',\dots,y^{(n-1)}$. Fundamental set iff [[Linear Independence|linearly independent]] (L13 Thm 3).

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[First-order linear, integrating factor]] → [[Interval of validity (linear first order)]] → [[Existence and uniqueness (second order)]] → [[Superposition]] → [[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Wronskian and fundamental set]]

## Unlocks

[[Linear dependence of functions]], [[nth order constant coefficients, three cases]]

## Lecture statements

- L13 Def 1 nth order linear L[y]
- L13 Thm 1 nth order existence
- L13 Def 2 nth Wronskian
- L13 Def 3-4 linear (in)dependence

## Practice (5)

- L13P1: Fifth [[order]]: how many ICs, general solution
- L13P4: $W(e^t,e^{2t},e^{3t})$
- L13P5: Third-order IVP at $t=2$ with $\ln|t|$: largest interval
- L13P8: $e^t,e^{-t},\cosh t$ for $y^{(3)}-y'=0$: fundamental set?
- HW6 Q1: $t(t-1)y^{(4)}+e^ty''+4t^2y=0$: canonical form, interval

## Related notes

[[Fundamental Set of Solutions]], [[Wronskian]]

Source: L13 sections 13.1-13.2. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
