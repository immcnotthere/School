---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Wronskian and fundamental set]]", "[[Verify a solution]]", "[[First-order linear, integrating factor]]", "[[Separable equations]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S9"]
ontology_id: "AM20.S9"
kind: "method"
lectures: [10]
cue: "\"$y_1(t)=\\dots$ is one solution\", coefficients like $t^2y''-3ty'+4y$."
given: "An equation with $t$-dependent coefficients and one solution $y_1$."
find: "$y_2$, the general solution, $W$."
operation: "1. Verify $y_1$ (B3). 2. $y=vy_1$, $y'=v'y_1+vy_1'$, $y''=v''y_1+2v'y_1'+vy_1''$. 3. Substitute; the $v$ terms cancel because $y_1$ solves it. 4. Set $w=v'$: first-order (separable or linear) in $w$. 5. Solve for $w$, integrate for $v$ (drop constants). 6. $y_2=vy_1$. 7. Check $W\\neq0$."
formula: "Shortcut (L10 Eq. 3): $y_2=y_1\\int\\frac{e^{-\\int p\\,dt}}{y_1^2}\\,dt$, with $p$ from the form $y''+py'+qy=0$."
trap: "If the $v$ term does not cancel, there is a derivative slip."
formula_box: "given"
seen_on: "Exam 2 P3"
source: "L10"
certified: false
generated_by: "ontology_render.py"
---

# Reduction of order

> [!abstract] AM 20 ontology · `AM20.S9` · method · L10 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Given one solution $y_1$ of $y''+p(t)y'+q(t)y=0$ (non-constant [[coefficients]], no [[characteristic equation]]), find a second $y_2=v(t)y_1$.
- **Cue:** "$y_1(t)=\dots$ is one solution", coefficients like $t^2y''-3ty'+4y$.
- **Given:** An equation with $t$-dependent coefficients and one solution $y_1$.
- **Find:** $y_2$, the [[general solution]], $W$.
- **Operation:** 1. Verify $y_1$ ([[Verify a solution|B3]]). 2. $y=vy_1$, $y'=v'y_1+vy_1'$, $y''=v''y_1+2v'y_1'+vy_1''$. 3. Substitute; the $v$ terms cancel because $y_1$ solves it. 4. Set $w=v'$: first-order (separable or [[linearity|linear]]) in $w$. 5. Solve for $w$, integrate for $v$ (drop constants). 6. $y_2=vy_1$. 7. Check $W\neq0$.
- **Formulas:** Shortcut (L10 Eq. 3): $y_2=y_1\int\frac{e^{-\int p\,dt}}{y_1^2}\,dt$, with $p$ from the form $y''+py'+qy=0$.
- **Trap:** If the $v$ term does not cancel, there is a [[derivative]] slip.
- **Seen on:** Exam 2 P3
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Wronskian and fundamental set]] → [[Verify a solution]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[First-order linear, integrating factor]] → [[Separable equations]]

## On the review guide or a past exam

- Exam 2 / P3 reduction of order from y1 = t^2

## Practice (10)

- L10P1: $y_1=e^{2t}$ solves $y''-4y'+4y=0$: second solution
- L10P2: $y_1=t$ solves $t^2y''+2ty'-2y=0$
- L10P3: $y_1=t^2$ solves $t^2y''-3ty'+4y=0$
- L10P4: $y_1=t^{-1}$ solves $t^2y''+3ty'+y=0$
- L10P5: $y_1=e^t$ solves $ty''-(1+t)y'+y=0$
- L10P6: $y_1=e^t$ solves $(t+1)y''-(t+2)y'+y=0$
- L10P7: Derive $y_2=y_1\int e^{-\int p}/y_1^2\,dt$
- L10P8: Use the [[formula]]: $y_1=\cos2t$ for $y''+4y=0$
- L10P9: Use the formula: $y_1=t$ for $y''-\frac2ty'+\frac2{t^2}y=0$
- L10P10: $y_1=t$ solves $(1-t^2)y''-2ty'+2y=0$

Source: L10. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
