---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Characteristic equation, distinct real roots]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S8"]
ontology_id: "AM20.S8"
kind: "method"
lectures: [9]
cue: "$b^2-4ac=0$."
operation: "$y=(c_1+c_2t)e^{rt}$; $y(0)=c_1$, $y'(0)=rc_1+c_2$."
formula: "$e^{rt},\\ te^{rt}$"
formula_box: "given"
source: "L9 section 9.2-9.3"
certified: false
generated_by: "ontology_render.py"
---

# Repeated roots

> [!abstract] AM 20 ontology · `AM20.S8` · method · L9 · hub [[AM 20 Ontology]] · certified: no

- **Means:** One root $r$ twice: solutions $e^{rt}$ and $te^{rt}$ (second one by [[reduction of order]]).
- **Cue:** $b^2-4ac=0$.
- **Operation:** $y=(c_1+c_2t)e^{rt}$; $y(0)=c_1$, $y'(0)=rc_1+c_2$.
- **Formulas:** $e^{rt},\ te^{rt}$
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]] → [[Characteristic equation, distinct real roots]]

## Unlocks

[[nth order constant coefficients, three cases]], [[Repeated eigenvalue, generalized eigenvector]], [[Run it backwards, equation from its solution or roots]]

## Practice (5)

- L09P3: $y''+6y'+9y=0$
- L09P5: $y''-6y'+9y=0$, $y(0)=2$, $y'(0)=5$
- L09P6: $9y''+6y'+y=0$
- HW4 Q8: $e^t$, $te^t$ solve $y''-2y'+y=0$: [[Fundamental Set of Solutions|fundamental set]]?
- HW5 Q7: [[Variation of parameters]]: $y''+4y'+4y=t^{-2}e^{-2t}$

Source: L9 section 9.2-9.3. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
