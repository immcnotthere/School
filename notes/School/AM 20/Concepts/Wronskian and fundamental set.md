---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Superposition]]", "[[2x2 matrices, determinant, inverse, eigenpairs]]", "[[Derivative rules]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S5"]
ontology_id: "AM20.S5"
kind: "method"
lectures: [8]
cue: "\"Compute the Wronskian\", \"confirm they form a fundamental set\"."
given: "Two (or three) solutions."
find: "$W$, and whether they form a fundamental set."
operation: "1. Write the matrix of functions over their derivatives. 2. Determinant. 3. Nonzero means fundamental set / linearly independent."
formula: "$W=y_1y_2'-y_1'y_2$; for three, the 3x3 determinant of rows $y$, $y'$, $y''$."
trap: "For $e^{\\lambda t}\\cos\\mu t$ and $e^{\\lambda t}\\sin\\mu t$: $W=\\mu e^{2\\lambda t}$. For $e^{r_1t},e^{r_2t},e^{r_3t}$: $W=e^{(r_1+r_2+r_3)t}(r_2-r_1)(r_3-r_1)(r_3-r_2)$. Caveat (L8 P8): $W\\equiv0$ proves dependence only for SOLUTIONS of one equation; $t^2$ and $t|t|$ have $W=0$ yet are independent."
formula_box: "given"
seen_on: "Exam 2 P1(d), P2(d), P3(e), P4(d)"
source: "L8 section 8.3"
certified: false
generated_by: "ontology_render.py"
---

# Wronskian and fundamental set

> [!abstract] AM 20 ontology · `AM20.S5` · method · L8 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $W(y_1,y_2)=y_1y_2'-y_1'y_2$. Two solutions form a [[Fundamental Set of Solutions|fundamental set]] (every solution is $c_1y_1+c_2y_2$) exactly when $W\neq0$ at some point of the interval.
- **Cue:** "Compute the [[Wronskian]]", "confirm they form a fundamental set".
- **Given:** Two (or three) solutions.
- **Find:** $W$, and whether they form a fundamental set.
- **Operation:** 1. Write the [[matrix]] of [[functions]] over their [[derivatives]]. 2. [[Determinant]]. 3. Nonzero means fundamental set / [[Linear Independence|linearly independent]].
- **Formulas:** $W=y_1y_2'-y_1'y_2$; for three, the 3x3 determinant of rows $y$, $y'$, $y''$.
- **Trap:** For $e^{\lambda t}\cos\mu t$ and $e^{\lambda t}\sin\mu t$: $W=\mu e^{2\lambda t}$. For $e^{r_1t},e^{r_2t},e^{r_3t}$: $W=e^{(r_1+r_2+r_3)t}(r_2-r_1)(r_3-r_1)(r_3-r_2)$. Caveat (L8 P8): $W\equiv0$ proves dependence only for SOLUTIONS of one equation; $t^2$ and $t|t|$ have $W=0$ yet are independent.
- **Seen on:** Exam 2 P1(d), P2(d), P3(e), P4(d)
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]]

## Unlocks

[[Abel's theorem]], [[Reduction of order]], [[Variation Of Parameters]], [[nth order linear theory]], [[Superposition and Wronskian for systems; elimination]]

## Lecture statements

- L8 Def 1 Wronskian
- L8 Thm 3 / Def 2 fundamental set

## On the review guide or a past exam

- Exam 2 / P1 third [[order]], factor with r = 1, Wronskian at 0, constants
- Exam 2 / P2 [[complex roots]], Wronskian, Abel's form
- Exam 2 / P3 [[reduction of order]] from y1 = t^2
- Exam 2 / P4 [[undetermined coefficients]], then [[variation of parameters]] reproduces it

## Practice (16)

- L08P1: $W(e^{2t},e^{5t})$, fundamental set?
- L08P2: $W(t,t^2)$ and $W(\cos t,\sin t)$, where nonzero
- L08P5: Verify $e^t$, $te^t$ solve $y''-2y'+y=0$, fundamental set, [[Initial Value Problem|IVP]]
- L08P7: $t$, $t\ln t$ solve $t^2y''-ty'+y=0$: $W$, check by Abel
- L08P8: $t^2$ and $t|t|$: $W\equiv0$ yet independent
- L08P10: $t$, $t^2$ solve $y''+py'+qy=0$: find $p,q$, intervals
- L09P7: $W(e^{\alpha t}\cos\beta t,\ e^{\alpha t}\sin\beta t)$
- L13P2: $1,t,t^2,t^3$ independent two ways
- L13P4: $W(e^t,e^{2t},e^{3t})$
- L13P8: $e^t,e^{-t},\cosh t$ for $y^{(3)}-y'=0$: fundamental set?
- L13P9: $W(1,\cos t,\sin t)$, a third-order equation they solve
- L13P10: $W(e^{r_1t},e^{r_2t},e^{r_3t})$ [[formula]]
- HW4 Q4: $W(e^{-2t},te^{-2t})$ and $W(e^t\sin t,e^t\cos t)$
- HW4 Q7: $W(f,g)=t\cos t-\sin t$; $W(f+3g,f-g)$
- HW4 Q8: $e^t$, $te^t$ solve $y''-2y'+y=0$: fundamental set?
- HW5 Q1: $y''-10y'-11y=0$, $y(0)=1+\alpha$, $y'(0)=-1$: fundamental set, $\alpha$ for decay

## Related notes

[[Wronskian]], [[Fundamental Set of Solutions]], [[Fundamental Solutions]], [[Linear Independence]]

Source: L8 section 8.3. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
