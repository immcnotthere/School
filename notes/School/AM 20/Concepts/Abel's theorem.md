---
type: theorem
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Wronskian and fundamental set]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S6"]
ontology_id: "AM20.S6"
kind: "theorem"
lectures: [8]
cue: "\"Show that the Wronskian has the form Abel's theorem predicts\"."
operation: "1. Divide to get $p$. 2. $W=ce^{-\\int p}$. 3. Match against a computed $W$ to find $c$."
formula: "$W=c\\,e^{-\\int p(t)\\,dt}$"
trap: "Minus sign in the exponent. For $y''+2y'+5y=0$, $p=2$ so $W=ce^{-2t}$."
formula_box: "given"
seen_on: "Exam 2 P2(e)"
source: "L8 section 8.4"
certified: false
generated_by: "ontology_render.py"
---

# Abel's theorem

> [!abstract] AM 20 ontology · `AM20.S6` · theorem · L8 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Without solving, $W(y_1,y_2)(t)=c\,e^{-\int p(t)dt}$ for $y''+p(t)y'+q(t)y=0$.
- **Cue:** "Show that the [[Wronskian]] has the form Abel's theorem predicts".
- **Operation:** 1. Divide to get $p$. 2. $W=ce^{-\int p}$. 3. Match against a computed $W$ to find $c$.
- **Formulas:** $W=c\,e^{-\int p(t)\,dt}$
- **Trap:** Minus sign in the exponent. For $y''+2y'+5y=0$, $p=2$ so $W=ce^{-2t}$.
- **Seen on:** Exam 2 P2(e)
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Wronskian and fundamental set]]

## Lecture statements

- L8 Def 1 Wronskian
- L8 Thm 4 Abel

## On the review guide or a past exam

- Exam 2 / P2 [[complex roots]], Wronskian, Abel's form

## Practice (4)

- L08P6: Abel for $y''+\frac1ty'+y=0$
- L08P7: $t$, $t\ln t$ solve $t^2y''-ty'+y=0$: $W$, check by Abel
- L08P9: $t^2y''+ty'+(t^2-1)y=0$, $W(1)=2$: find $W(4)$
- L10P7: Derive $y_2=y_1\int e^{-\int p}/y_1^2\,dt$

## Related notes

[[Abels Formula]]

Source: L8 section 8.4. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
