---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Characteristic equation, distinct real roots]]", "[[Complex numbers and Euler's formula]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S7"]
ontology_id: "AM20.S7"
kind: "method"
lectures: [9]
cue: "$b^2-4ac<0$."
operation: "1. Roots by F1, negative discriminant. 2. $y=e^{\\lambda t}(c_1\\cos\\mu t+c_2\\sin\\mu t)$. 3. $y(0)=c_1$. 4. $y'(0)=\\lambda c_1+\\mu c_2$."
formula: "$y=e^{\\lambda t}(c_1\\cos\\mu t+c_2\\sin\\mu t)$"
trap: "$\\mu$ is the coefficient of $i$, positive; do not put $i$ in the final answer."
formula_box: "given"
seen_on: "Exam 2 P2"
source: "L9 section 9.1"
certified: false
generated_by: "ontology_render.py"
---

# Complex roots

> [!abstract] AM 20 ontology · `AM20.S7` · method · L9 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Roots $\lambda\pm i\mu$ give real solutions $e^{\lambda t}\cos\mu t$, $e^{\lambda t}\sin\mu t$ (real and imaginary parts of $e^{(\lambda+i\mu)t}$).
- **Cue:** $b^2-4ac<0$.
- **Operation:** 1. Roots by F1, negative [[discriminant]]. 2. $y=e^{\lambda t}(c_1\cos\mu t+c_2\sin\mu t)$. 3. $y(0)=c_1$. 4. $y'(0)=\lambda c_1+\mu c_2$.
- **Formulas:** $y=e^{\lambda t}(c_1\cos\mu t+c_2\sin\mu t)$
- **Trap:** $\mu$ is the coefficient of $i$, positive; do not put $i$ in the final answer.
- **Seen on:** Exam 2 P2
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]] → [[Characteristic equation, distinct real roots]] → [[Complex numbers and Euler's formula]]

## Unlocks

[[nth order constant coefficients, three cases]], [[Run it backwards, equation from its solution or roots]], [[Long-run behavior and which initial data decay]], [[Vibrations, quasi-period and resonance]]

## Lecture statements

- L9 Thm 1 real and imaginary parts

## On the review guide or a past exam

- Exam 2 / P2 complex roots, [[Wronskian]], Abel's form

## Practice (8)

- L09P1: $y''+4y=0$
- L09P2: $y''+2y'+5y=0$
- L09P4: $y''-4y'+13y=0$, $y(0)=1$, $y'(0)=0$
- L09P7: $W(e^{\alpha t}\cos\beta t,\ e^{\alpha t}\sin\beta t)$
- L09P9: Spring $u''+\frac14u'+2u=0$, $u(0)=2$: $u(t)$, quasi-period
- L09P10: $y''+2ay'+(a^2+b^2)y=0$: solve, first zero
- HW5 Q2: $y''-2y'+5y=0$, conditions at $\pi/2$: solve, [[behavior]]
- HW5 Q3: $9y''+6y'+82y=0$, $y(0)=-1$, $y'(0)=2$

## Related notes

[[Euler's Formula]], [[Real and Imaginary Parts of a Complex Exponential]], [[Amplitude-Phase Form of a Sinusoid]], [[Spring Mass Dashpot]]

Source: L9 section 9.1. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
