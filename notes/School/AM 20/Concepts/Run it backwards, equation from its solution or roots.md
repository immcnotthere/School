---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Characteristic equation, distinct real roots]]", "[[Complex roots]]", "[[Repeated roots]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S10"]
ontology_id: "AM20.S10"
kind: "method"
lectures: [7, 9, 13, 14]
cue: "\"Find an equation whose general solution is ...\"."
operation: "1. Read the roots: $e^{3t}\\to3$; $e^{-2t}\\cos3t\\to-2\\pm3i$; $t e^{rt}\\to r$ twice; $1,t\\to0$ twice. 2. Multiply factors: $(r-3)(r+1)$; complex pair gives $(r+2)^2+9$. 3. Expand and replace $r^k$ by $y^{(k)}$."
source: "L7 P5, L9 P8, L13 P9, L14 P8"
certified: false
generated_by: "ontology_render.py"
---

# Run it backwards, equation from its solution or roots

> [!abstract] AM 20 ontology · `AM20.S10` · method · L7, L9, L13, L14 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Each solution $e^{rt}$ means $r$ is a root; build the [[Characteristic Equation|characteristic polynomial]] from the roots and read off the equation.
- **Cue:** "Find an equation whose [[general solution]] is ...".
- **Operation:** 1. Read the roots: $e^{3t}\to3$; $e^{-2t}\cos3t\to-2\pm3i$; $t e^{rt}\to r$ twice; $1,t\to0$ twice. 2. Multiply factors: $(r-3)(r+1)$; complex pair gives $(r+2)^2+9$. 3. Expand and replace $r^k$ by $y^{(k)}$.

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]] → [[Characteristic equation, distinct real roots]] → [[Complex numbers and Euler's formula]] → [[Complex roots]] → [[Repeated roots]]

## Lecture statements

- L14 Def 1-2 characteristic polynomial Z(r)

## Practice (4)

- L07P5: Equation whose general solution is $c_1e^{3t}+c_2e^{-t}$
- L09P8: Equation whose solution is $e^{-2t}(c_1\cos3t+c_2\sin3t)$
- L13P9: $W(1,\cos t,\sin t)$, a third-order equation they solve
- L14P8: Equation with roots $0,0,2\pm i$

## Related notes

[[Characteristic Equation]]

Source: L7 P5, L9 P8, L13 P9, L14 P8. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
