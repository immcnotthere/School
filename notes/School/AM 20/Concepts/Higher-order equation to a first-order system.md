---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Second-order linear, canonical forms, homogeneous]]", "[[2x2 matrices, determinant, inverse, eigenpairs]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.Y1"]
ontology_id: "AM20.Y1"
kind: "method"
lectures: [18]
cue: "\"Write as a system of first-order equations\"."
operation: "1. $x_1=y$, $x_2=y'$, ..., $x_n=y^{(n-1)}$. 2. $x_1'=x_2$, ..., $x_{n-1}'=x_n$. 3. Solve the original for $y^{(n)}$ to get $x_n'$. 4. Matrix form $x'=Ax$ (+ $g$)."
source: "L18 section 18.1"
certified: false
generated_by: "ontology_render.py"
---

# Higher-order equation to a first-order system

> [!abstract] AM 20 ontology · `AM20.Y1` · method · L18 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Any $n$th [[order]] equation is an $n$-dimensional first-order system.
- **Cue:** "Write as a system of first-order equations".
- **Operation:** 1. $x_1=y$, $x_2=y'$, ..., $x_n=y^{(n-1)}$. 2. $x_1'=x_2$, ..., $x_{n-1}'=x_n$. 3. Solve the original for $y^{(n)}$ to get $x_n'$. 4. [[Matrix]] form $x'=Ax$ (+ $g$).

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]]

## Unlocks

[[Superposition and Wronskian for systems; elimination]]

## Practice (4)

- L18P1: $y''+3y'+2y=0$ to a system
- L18P2: $y^{(3)}-2y''+y'-5y=0$ to a system
- L18P9: $u''+5u'+6u=0$ as a system, solve by eigenvalues, compare
- L20P10: $x'=\begin{pmatrix}0&1\\-2&-3\end{pmatrix}x+\begin{pmatrix}0\\e^{-t}\end{pmatrix}$, as a scalar equation

## Related notes

[[System of Differential Equations]], [[Choosing the Unknown Changes the Order]]

Source: L18 section 18.1. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
