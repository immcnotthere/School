---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Matrix exponential]]", "[[Solve an IVP with the Laplace transform]]", "[[2x2 matrices, determinant, inverse, eigenpairs]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.Y9"]
ontology_id: "AM20.Y9"
kind: "method"
lectures: [20]
operation: "1. Transform. 2. $(sI-A)X=x(0)+G$. 3. Invert $sI-A$ (F7). 4. Multiply. 5. Partial fractions per component. 6. Invert. 7. Check $x(0)$."
formula: "$sX-x(0)=AX+G$, so $X(s)=(sI-A)^{-1}[x(0)+G(s)]$."
source: "L20 section 20.4"
certified: false
generated_by: "ontology_render.py"
---

# Non-homogeneous system by Laplace

> [!abstract] AM 20 ontology · `AM20.Y9` · method · L20 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $x'=Ax+g(t)$: transform each component, solve a [[matrix]] equation for $X(s)$, invert.
- **Operation:** 1. Transform. 2. $(sI-A)X=x(0)+G$. 3. Invert $sI-A$ ([[2x2 matrices, determinant, inverse, eigenpairs|F7]]). 4. Multiply. 5. [[Partial fractions]] per component. 6. Invert. 7. Check $x(0)$.
- **Formulas:** $sX-x(0)=AX+G$, so $X(s)=(sI-A)^{-1}[x(0)+G(s)]$.

## Rests on (study order)

[[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Wronskian and fundamental set]] → [[Higher-order equation to a first-order system]] → [[Superposition and Wronskian for systems; elimination]] → [[x'=Ax by eigenvalues, real distinct]] → [[Fundamental matrix]] → [[Matrix exponential]] → [[Integration, substitution and by parts]] → [[Laplace transform, definition and existence]] → [[Linearity of the transform]] → [[Transform of a derivative]] → [[Transforms from the definition]] → [[Table of elementary transforms (L16 item numbers)]] → [[Partial Fractions]] → [[Completing the Square]] → [[Inverse transform]] → [[Solve an IVP with the Laplace transform]]

## Lecture statements

- L20 Def 4 / Thm 2 non-homogeneous system by Laplace

## Practice (2)

- L20P9: $x'=\begin{pmatrix}-2&1\\1&-2\end{pmatrix}x+\begin{pmatrix}1\\0\end{pmatrix}$, $x(0)=0$, by Laplace
- L20P10: $x'=\begin{pmatrix}0&1\\-2&-3\end{pmatrix}x+\begin{pmatrix}0\\e^{-t}\end{pmatrix}$, as a scalar equation

Source: L20 section 20.4. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
