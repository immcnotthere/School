---
type: theorem
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Characteristic equation, distinct real roots]]", "[[Superposition]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.N1"]
ontology_id: "AM20.N1"
kind: "theorem"
lectures: [11]
cue: "Right side $g(t)\\neq0$."
operation: "Solve the homogeneous equation first, then find any one $Y$, then apply ICs to the SUM."
trap: "Apply the ICs only after adding $Y$."
source: "L11 Theorem 1"
certified: false
generated_by: "ontology_render.py"
---

# Structure of a non-homogeneous solution

> [!abstract] AM 20 ontology · `AM20.N1` · theorem · L11 · hub [[AM 20 Ontology]] · certified: no

- **Means:** [[General solution]] = [[homogeneous]] part + one [[particular solution]]: $y=c_1y_1+c_2y_2+Y(t)$, which the lecture writes $y=y_h+y_p$ (L11 Thm 1).
- **Cue:** Right side $g(t)\neq0$.
- **Operation:** Solve the homogeneous equation first, then find any one $Y$, then apply ICs to the SUM.
- **Trap:** Apply the ICs only after adding $Y$.

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]] → [[Characteristic equation, distinct real roots]] → [[Superposition]]

## Unlocks

[[Undetermined coefficients]], [[Variation Of Parameters]]

## Lecture statements

- L11 Thm 1 y = y_h + y_p

## Practice (3)

- L11P7: $y''+y'-2y=2t$, $y(0)=0$, $y'(0)=1$
- HW5 Q4: [[Undetermined coefficients]]: $y''+y'-6y=12e^{3t}+12e^{-2t}$
- HW5 Q5: Undetermined coefficients: $y''+4y=t^2+3e^t$, $y(0)=0$, $y'(0)=2$

## Related notes

[[Forcing Function]], [[General Solution]]

Source: L11 Theorem 1. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
