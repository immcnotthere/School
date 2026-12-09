---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Structure of a non-homogeneous solution]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.N2"]
ontology_id: "AM20.N2"
kind: "method"
lectures: [11]
cue: "Constant coefficients and a \"nice\" right side."
given: "$ay''+by'+cy=g(t)$, $g$ polynomial / $e^{\\alpha t}$ / $\\cos\\beta t$, $\\sin\\beta t$ or products."
find: "$Y$, then the full solution."
operation: "1. Homogeneous roots. 2. Shape: polynomial deg $n$ gives $A_nt^n+\\dots+A_0$; $e^{\\alpha t}$ gives $Ae^{\\alpha t}$; $\\cos\\beta t$ or $\\sin\\beta t$ gives $A\\cos\\beta t+B\\sin\\beta t$. 3. If any term of the guess solves the homogeneous equation, multiply by $t^k$ (smallest $k$ that fixes it). 4. Substitute, match coefficients. 5. Add to homogeneous, ICs."
formula: "$Y=t^k e^{\\alpha t}P(t)$ or $t^k e^{\\alpha t}(a\\cos\\beta t+b\\sin\\beta t)$, $k$ smallest so no term solves the homogeneous equation."
trap: "Forgetting the $t^k$ when $\\alpha$ is a characteristic root. Guess both $\\cos$ and $\\sin$ even if $g$ has only one."
formula_box: "given"
seen_on: "Exam 2 P4(b)"
source: "L11 section 11.2"
certified: false
generated_by: "ontology_render.py"
---

# Undetermined coefficients

> [!abstract] AM 20 ontology · `AM20.N2` · method · L11 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Guess $Y$ of the same shape as $g$, with unknown [[coefficients]]; works for constant coefficients and $g$ built from polynomials, exponentials, sines, cosines.
- **Cue:** Constant coefficients and a "nice" right side.
- **Given:** $ay''+by'+cy=g(t)$, $g$ [[polynomial]] / $e^{\alpha t}$ / $\cos\beta t$, $\sin\beta t$ or products.
- **Find:** $Y$, then the full solution.
- **Operation:** 1. [[Homogeneous]] roots. 2. Shape: polynomial deg $n$ gives $A_nt^n+\dots+A_0$; $e^{\alpha t}$ gives $Ae^{\alpha t}$; $\cos\beta t$ or $\sin\beta t$ gives $A\cos\beta t+B\sin\beta t$. 3. If any term of the guess solves the homogeneous equation, multiply by $t^k$ (smallest $k$ that fixes it). 4. Substitute, match coefficients. 5. Add to homogeneous, ICs.
- **Formulas:** $Y=t^k e^{\alpha t}P(t)$ or $t^k e^{\alpha t}(a\cos\beta t+b\sin\beta t)$, $k$ smallest so no term solves the homogeneous equation.
- **Trap:** Forgetting the $t^k$ when $\alpha$ is a characteristic root. Guess both $\cos$ and $\sin$ even if $g$ has only one.
- **Seen on:** Exam 2 P4(b)
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]] → [[Characteristic equation, distinct real roots]] → [[Superposition]] → [[Structure of a non-homogeneous solution]]

## Unlocks

[[Vibrations, quasi-period and resonance]]

## On the review guide or a past exam

- Exam 2 / P4 undetermined coefficients, then [[variation of parameters]] reproduces it

## Practice (13)

- L11P1: $y''-y'-2y=4t$
- L11P2: $y''+4y=3e^{2t}$
- L11P3: $y''-3y'+2y=2\sin t$
- L11P4: $y''-2y'+y=e^t$ (double root, so $t^2$)
- L11P5: $y''+y=4te^t$
- L11P6: $y''-4y'+4y=e^{2t}+t$ (split the forcing)
- L11P7: $y''+y'-2y=2t$, $y(0)=0$, $y'(0)=1$
- L11P8: $y''+2y'+5y=e^{-t}\cos2t$ ($k=1$)
- L11P9: Forms of $Y$ only for $y''-4y=g$, five forcings
- L11P10: $y''+9y=12\cos3t$, zero ICs: resonance
- L12P1: $y''-5y'+6y=2e^t$ by VoP, check by UC
- HW5 Q4: Undetermined coefficients: $y''+y'-6y=12e^{3t}+12e^{-2t}$
- HW5 Q5: Undetermined coefficients: $y''+4y=t^2+3e^t$, $y(0)=0$, $y'(0)=2$

Source: L11 section 11.2. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
