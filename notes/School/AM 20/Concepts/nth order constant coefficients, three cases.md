---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[nth order linear theory]]", "[[Roots of a polynomial, rational roots and synthetic division]]", "[[Complex roots]]", "[[Repeated roots]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.H4"]
ontology_id: "AM20.H4"
kind: "method"
lectures: [14]
cue: "$y^{(3)}$ or $y^{(4)}$ with constant coefficients."
operation: "1. Characteristic polynomial. 2. Factor completely (H3). 3. Write one solution per root count. 4. Differentiate up to order $n-1$. 5. ICs at $t=0$ give an $n\\times n$ system. 6. Optional: Wronskian at 0 nonzero confirms a fundamental set."
trap: "$r^4+1=0$ has four complex roots $\\frac{\\pm1\\pm i}{\\sqrt2}$. $r^2+1$ factor gives $\\cos t$, $\\sin t$ ($\\lambda=0$)."
seen_on: "Exam 2 P1"
source: "L14"
certified: false
generated_by: "ontology_render.py"
---

# nth order constant coefficients, three cases

> [!abstract] AM 20 ontology · `AM20.H4` · method · L14 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Each root contributes solutions: real $r$ gives $e^{rt}$; complex pair $\lambda\pm i\mu$ gives $e^{\lambda t}\cos\mu t$, $e^{\lambda t}\sin\mu t$; a root of multiplicity $s$ gives those times $1,t,\dots,t^{s-1}$.
- **Cue:** $y^{(3)}$ or $y^{(4)}$ with constant [[coefficients]].
- **Operation:** 1. [[Characteristic Equation|Characteristic polynomial]]. 2. Factor completely ([[Roots of a polynomial, rational roots and synthetic division|H3]]). 3. Write one solution per root count. 4. Differentiate up to [[order]] $n-1$. 5. ICs at $t=0$ give an $n\times n$ system. 6. Optional: [[Wronskian]] at 0 nonzero confirms a [[Fundamental Set of Solutions|fundamental set]].
- **Trap:** $r^4+1=0$ has four [[complex roots]] $\frac{\pm1\pm i}{\sqrt2}$. $r^2+1$ factor gives $\cos t$, $\sin t$ ($\lambda=0$).
- **Seen on:** Exam 2 P1

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[First-order linear, integrating factor]] → [[Interval of validity (linear first order)]] → [[Existence and uniqueness (second order)]] → [[Superposition]] → [[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Wronskian and fundamental set]] → [[nth order linear theory]] → [[Roots of a polynomial, rational roots and synthetic division]] → [[Characteristic equation, distinct real roots]] → [[Complex numbers and Euler's formula]] → [[Complex roots]] → [[Repeated roots]]

## Lecture statements

- L14 Def 1-2 characteristic polynomial Z(r)

## On the review guide or a past exam

- Exam 2 / P1 third order, factor with r = 1, Wronskian at 0, constants

## Practice (11)

- L14P1: $y^{(3)}-6y''+11y'-6y=0$
- L14P2: $y^{(3)}-y=0$ (cube roots of 1)
- L14P3: $y^{(4)}-16y=0$
- L14P4: $y^{(3)}+3y''+3y'+y=0$ (triple root)
- L14P5: $y^{(4)}-2y^{(3)}-13y''+14y'+24y=0$
- L14P6: $y^{(4)}-8y''+16y=0$
- L14P7: $y^{(3)}-y''-y'+y=0$, three ICs
- L14P9: $y^{(6)}+12y^{(4)}+48y''+64y=0$
- L14P10: $y^{(4)}-y^{(3)}+y''+9y'-10y=0$, [[behavior]]
- HW6 Q3: $2y^{(3)}-4y''-2y'+4y=0$: [[general solution]]
- HW6 Q4: $y^{(6)}-y''=0$: general solution

## Related notes

[[Characteristic Equation]], [[Constant-Coefficient Linear ODE General Solution]]

Source: L14. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
