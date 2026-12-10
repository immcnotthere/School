---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Characteristic equation, distinct real roots]]", "[[Complex roots]]", "[[Solving for the constants (small linear systems)]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S11"]
ontology_id: "AM20.S11"
kind: "method"
lectures: [7, 9, 14]
cue: "\"Determine for which $\\alpha$ the solution tends to zero\", \"describe the behavior as $t\\to\\infty$\"."
operation: "1. General solution. 2. Constants in terms of the ICs ($\\alpha$, $\\beta$). 3. Set the coefficients of the growing terms to 0 and solve for the IC. 4. For a parameter $a$: decay for all solutions exactly when every root has negative real part."
source: "L7 P6, P8, P10; L9 P10; L14 P10"
certified: false
generated_by: "ontology_render.py"
---

# Long-run behavior and which initial data decay

> [!abstract] AM 20 ontology · `AM20.S11` · method · L7, L9, L14 · hub [[AM 20 Ontology]] · certified: no

- **Means:** As $t\to\infty$ the term with the largest real part of its root dominates. A solution decays only if every term with a root of nonnegative real part has coefficient 0.
- **Cue:** "Determine for which $\alpha$ the solution tends to zero", "describe the [[behavior]] as $t\to\infty$".
- **Operation:** 1. [[General solution]]. 2. Constants in terms of the ICs ($\alpha$, $\beta$). 3. Set the [[coefficients]] of the growing terms to 0 and solve for the IC. 4. For a [[Parameters|parameter]] $a$: decay [[For all, for every|for all]] solutions exactly when every root has negative real part.

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]] → [[Characteristic equation, distinct real roots]] → [[Complex numbers and Euler's formula]] → [[Complex roots]]

## Lecture statements

- L9 Thm 1 real and imaginary parts

## On the review guide or a past exam

- Practice Exam 1 / P3 distinct real roots, limit, where y' = 0
- Exam 1 / P5 distinct real roots, where y' = 0, minimum, limit

## Practice (11)

- L07P6: $y''-3y'+2y=0$, $y(0)=\alpha$, $y'(0)=\beta$: when does $y\to0$
- L07P8: $y''-y'-2y=0$, $y(0)=\alpha$, $y'(0)=2$: $\alpha$ for decay
- L07P9: Distinct-real-roots [[Initial Value Problem|IVP]] with a reading of the solution
- L07P10: $y''-2ay'+(a^2-1)y=0$: for which $a$ do all solutions decay
- L09P10: $y''+2ay'+(a^2+b^2)y=0$: solve, first zero
- L14P10: $y^{(4)}-y^{(3)}+y''+9y'-10y=0$, behavior
- HW2 Q5: $y'-\frac54y=5t+4e^t$, $y(0)=y_0$: which $y_0$ send $y\to\pm\infty$
- HW4 Q2: $4y''-y=0$, $y(0)=2$, $y'(0)=\beta$: $\beta$ so that $y\to0$
- HW4 Q3: $y''-(2\alpha-1)y'+\alpha(\alpha-1)y=0$: $\alpha$ for decay, $\alpha$ for all unbounded
- HW5 Q1: $y''-10y'-11y=0$, $y(0)=1+\alpha$, $y'(0)=-1$: [[Fundamental Set of Solutions|fundamental set]], $\alpha$ for decay
- HW5 Q2: $y''-2y'+5y=0$, conditions at $\pi/2$: solve, behavior

Source: L7 P6, P8, P10; L9 P10; L14 P10. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
