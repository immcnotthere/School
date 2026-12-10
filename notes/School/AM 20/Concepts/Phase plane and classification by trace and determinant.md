---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[x'=Ax by eigenvalues, real distinct]]", "[[Complex eigenvalues]]", "[[Repeated eigenvalue, generalized eigenvector]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.Y6"]
ontology_id: "AM20.Y6"
kind: "method"
lectures: [18, 19]
cue: "\"Describe the behavior\", \"for which $\\alpha$...\", L19 phase-plane diagnostic."
operation: "$\\det A<0$: saddle. $\\det A>0$ and $(\\operatorname{tr})^2>4\\det$: node, stable if $\\operatorname{tr}<0$. $(\\operatorname{tr})^2<4\\det$: spiral (center if $\\operatorname{tr}=0$). Parameter problems: split by the sign of the discriminant."
source: "L18 section 18.4, L19 examples"
certified: false
generated_by: "ontology_render.py"
---

# Phase plane and classification by trace and determinant

> [!abstract] AM 20 ontology · `AM20.Y6` · method · L18, L19 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Long-run picture of $x'=Ax$ from the eigenvalues. Product of eigenvalues $=\det A$, sum $=\operatorname{tr}A$.
- **Cue:** "Describe the [[behavior]]", "for which $\alpha$...", L19 phase-plane diagnostic.
- **Operation:** $\det A<0$: saddle. $\det A>0$ and $(\operatorname{tr})^2>4\det$: node, stable if $\operatorname{tr}<0$. $(\operatorname{tr})^2<4\det$: spiral (center if $\operatorname{tr}=0$). [[Parameters|Parameter]] problems: split by the sign of the [[discriminant]].

## Rests on (study order)

[[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Wronskian and fundamental set]] → [[Higher-order equation to a first-order system]] → [[Superposition and Wronskian for systems; elimination]] → [[x'=Ax by eigenvalues, real distinct]] → [[Complex numbers and Euler's formula]] → [[Complex eigenvalues]] → [[Characteristic equation, distinct real roots]] → [[Repeated roots]] → [[Repeated eigenvalue, generalized eigenvector]]

## Practice (11)

- L18P4: $A=\begin{pmatrix}3&-2\\2&-2\end{pmatrix}$: solution, classify
- L18P5: $A=\begin{pmatrix}1&1\\4&-2\end{pmatrix}$: solution, classify
- L18P7: Classify the origin for four matrices without solving
- L19P1: $A=\begin{pmatrix}5&-1\\3&1\end{pmatrix}$
- L19P4: $A=\begin{pmatrix}2&-5\\1&-2\end{pmatrix}$: center
- L19P5: $A=\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}$: spiral
- L19P8: $\begin{pmatrix}-1&\alpha\\-1&-1\end{pmatrix}$ as $\alpha$ varies
- HW8 Q1: $x'=\begin{pmatrix}1&-2\\3&-4\end{pmatrix}x$: [[general solution]], classify the origin
- HW8 Q3: $x'=\begin{pmatrix}5&-1\\3&1\end{pmatrix}x$, $x(0)=(2,-1)$: behavior as $t\to\infty$
- HW8 Q4: $x'=\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}x$: real solution, classify
- HW8 Q5: $x'=\begin{pmatrix}-3&2\\-1&-1\end{pmatrix}x$, $x(0)=(1,-2)$: real solution, behavior

## Related notes

[[Trace and Determinant Shortcut for Two by Two Matrices]], [[Bifurcation]]

Source: L18 section 18.4, L19 examples. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
