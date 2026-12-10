---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Choose a first-order method]]", "[[Integration, substitution and by parts]]", "[[Quadratic formula and the discriminant]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.O3"]
ontology_id: "AM20.O3"
kind: "method"
lectures: [4]
cue: "Right side factors into $x$ part times $y$ part; \"show that the equation is separable\"."
given: "$y'=$ (function of $x$) times (function of $y$), possibly an IC."
find: "Implicit solution, then explicit $y$, the right branch, and the interval."
operation: "1. Separate: $g(y)\\,dy=f(x)\\,dx$. 2. Integrate both sides; one $+c$. 3. IC gives $c$ (implicit solution). 4. Solve for $y$ (often a quadratic in $y$: complete the square or use F1). 5. Pick the $\\pm$ branch that matches $y(x_0)$. 6. Interval: where the expression under the root is $>0$ (and $g(y)\\neq0$), containing $x_0$."
trap: "Branch: plug $x_0$ in and check the sign. Interval needs strictly positive under the root (derivative must exist)."
seen_on: "Exam 1 P1, Practice Exam 1 P1"
source: "L4"
certified: false
generated_by: "ontology_render.py"
---

# Separable equations

> [!abstract] AM 20 ontology · `AM20.O3` · method · L4 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $\frac{dy}{dx}=\frac{f(x)}{g(y)}$: every $y$ can go to one side, every $x$ to the other.
- **Cue:** Right side factors into $x$ part times $y$ part; "show that the equation is separable".
- **Given:** $y'=$ ([[function]] of $x$) times (function of $y$), possibly an IC.
- **Find:** Implicit solution, then explicit $y$, the right branch, and the interval.
- **Operation:** 1. Separate: $g(y)\,dy=f(x)\,dx$. 2. Integrate both sides; one $+c$. 3. IC gives $c$ (implicit solution). 4. Solve for $y$ (often a quadratic in $y$: complete the square or use F1). 5. Pick the $\pm$ branch that matches $y(x_0)$. 6. Interval: where the expression under the root is $>0$ (and $g(y)\neq0$), containing $x_0$.
- **Trap:** Branch: plug $x_0$ in and check the sign. Interval needs strictly positive under the root ([[derivative]] must exist).
- **Seen on:** Exam 1 P1, Practice Exam 1 P1

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[Quadratic formula and the discriminant]]

## Unlocks

[[Reduction of order]]

## Lecture statements

- L4 Def 1 separable M(x)dx+N(y)dy=0
- L4 Def 2 implicit vs explicit, integral curve

## On the review guide or a past exam

- Practice Exam 1 / P1 separable [[Initial Value Problem|IVP]], branch, interval
- Exam 1 / P1 separable IVP, branch, interval

## Practice (18)

- L01P7: Solve $v'=9.8-0.5v$, $v(0)=0$, compute $v(4)$
- L01P10: Dropped from 100 m: distance $x(t)$, time to ground, impact speed
- L04P1: Separable IVP with $y(0)=2$, interval of validity
- L04P2: $y'=3x^2y$, $y(0)=5$
- L04P3: Separable with $\frac1{1+x^2}$, $y(0)=1$, interval
- L04P4: $y'=e^{x-y}$, $y(0)=\ln2$
- L04P5: Separable with $3y^2$ in the denominator, $y(1)=2$
- L04P6: $y'=\frac{3x^2+6x+1}{2(y-1)}$, $y(-1)=-1$: implicit, explicit, interval
- L04P7: Coffee 180 F in 70 F room, 150 F after 10 min
- L04P8: Logistic $P'=0.1P(1-P/1000)$, $P(0)=100$
- L04P9: $y'=y^2\cos x$, $y(0)=1$, interval
- L04P10: $y'=\frac{x-e^{-x}}{y+e^y}$: implicit only, slope at a point
- L05P9: Quadratic drag $v'=9.8-0.1v^2$, $v(0)=0$
- L05P10: Solve $y'=y^2-4$, $y(0)=0$; time to reach $-1.9$
- HW1 Q2: $p'=rp$, [[population]] doubles in 30 days: find $r$
- HW2 Q6: Implicit solution of $y'=\cos^2x\cos^22y$
- HW2 Q7: $y'=(1-2t)y^2$, $y(0)=-\frac16$: [[explicit solution]], valid interval
- HW2 Q8: $y'=\frac{x(x^2+1)}{4y^3}$, $y(0)=-\frac1{\sqrt2}$: explicit solution, valid interval

## Related notes

[[Separable Equation]], [[Separation of Variables]], [[Interval of Validity (Separable Equation)]], [[Interval of Existence (Nonlinear ODE)]]

Source: L4. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
