---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Differential equation; independent vs dependent variable]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.B2"]
ontology_id: "AM20.B2"
kind: "method"
lectures: [2]
cue: "\"Classify\", \"state the order\", \"is it linear\"."
given: "An equation."
find: "ODE or PDE, its order, linear or nonlinear."
operation: "1. Count independent variables. 2. Find the highest derivative. 3. Check each term for $y^2$, $yy'$, $\\sin y$, $e^y$: any of these means nonlinear."
trap: "$t^2y''$ is still linear (coefficient depends on $t$ only). $yy'$ is not."
source: "L2"
certified: false
generated_by: "ontology_render.py"
---

# Classify, ODE or PDE, order, linear or nonlinear

> [!abstract] AM 20 ontology · `AM20.B2` · method · L2 · hub [[AM 20 Ontology]] · certified: no

- **Means:** [[ODE]]: one independent variable. PDE: [[partial derivatives]] in two or more. [[Order]]: highest [[derivative]] present. [[linearity|Linear]]: $y$ and its [[derivatives]] appear to the first power, not multiplied together, not inside [[functions]]; [[coefficients]] depend only on $t$.
- **Cue:** "Classify", "state the order", "is it linear".
- **Given:** An equation.
- **Find:** ODE or PDE, its order, linear or nonlinear.
- **Operation:** 1. Count independent variables. 2. Find the highest derivative. 3. Check each term for $y^2$, $yy'$, $\sin y$, $e^y$: any of these means nonlinear.
- **Trap:** $t^2y''$ is still linear (coefficient depends on $t$ only). $yy'$ is not.

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]]

## Unlocks

[[Autonomous vs non-autonomous]], [[Choose a first-order method]], [[Linearization of a nonlinear equation]], [[Second-order linear, canonical forms, homogeneous]]

## Lecture statements

- L2 Def 1-2 ODE vs PDE
- L2 Def 3 order
- L2 Def 4-5 linear vs nonlinear

## Practice (13)

- L01P3: Name independent and dependent variable and order of three equations
- L02P1: Classify $y''+3y'+2y=e^t$ four ways, time-varying?
- L02P2: Classify the heat equation $T_t=\kappa T_{xx}$
- L02P3: State the order of four equations (powers vs derivatives)
- L02P4: Linear or nonlinear, name the offending term ($\sin y$, $y^2$, $yy''$)
- L02P5: RLC circuit $L=1$, $R=3$, $C=\frac12$, $E=\cos t$: write the ODE and classify
- L02P6: Classify the Lotka-Volterra system
- L02P7: Pendulum $\theta''+\frac gL\sin\theta=0$: why nonlinear, linearize
- L02P8: Show $u=\sin(x-2t)$ solves $u_t+2u_x=0$
- L02P9: Sums of solutions: linear $y''-y=0$ vs a nonlinear equation
- L02P10: For which $n$ is $y''+t^ny=0$ / $y''+y^n=0$ linear
- HW1 Q4: $(1+y^2)y''+ty'+y=e^t$: variables, order, linear or not, make it linear
- HW1 Q5: $(y^{(3)})^2+\sin(t+y)=\ln t$: same four parts

## Related notes

[[Order of a Differential Equation]], [[Linear ODE]], [[ODE]], [[Partial Differential Equation (PDE)]], [[Order and Variables of an ODE]], [[Scalar vs System of Differential Equations]]

Source: L2. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
