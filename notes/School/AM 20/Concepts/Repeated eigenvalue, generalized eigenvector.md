---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[x'=Ax by eigenvalues, real distinct]]", "[[Repeated roots]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.Y5"]
ontology_id: "AM20.Y5"
kind: "method"
lectures: [19]
cue: "$(\\operatorname{tr}A)^2=4\\det A$."
operation: "1. $r$ double. 2. $\\xi$ from $(A-rI)\\xi=0$. 3. Solve $(A-rI)\\eta=\\xi$ (one free entry, set it to 0). 4. $x=c_1\\xi e^{rt}+c_2(\\xi te^{rt}+\\eta e^{rt})$."
trap: "Not $\\xi te^{rt}$ alone (the scalar analogy fails without $\\eta$)."
source: "L19 section 19.3"
certified: false
generated_by: "ontology_render.py"
---

# Repeated eigenvalue, generalized eigenvector

> [!abstract] AM 20 ontology · `AM20.Y5` · method · L19 · hub [[AM 20 Ontology]] · certified: no

- **Means:** One eigenvalue $r$ with only one eigenvector $\xi$: second solution $x^{(2)}=\xi te^{rt}+\eta e^{rt}$ where $(A-rI)\eta=\xi$.
- **Cue:** $(\operatorname{tr}A)^2=4\det A$.
- **Operation:** 1. $r$ double. 2. $\xi$ from $(A-rI)\xi=0$. 3. Solve $(A-rI)\eta=\xi$ (one free entry, set it to 0). 4. $x=c_1\xi e^{rt}+c_2(\xi te^{rt}+\eta e^{rt})$.
- **Trap:** Not $\xi te^{rt}$ alone (the scalar analogy fails without $\eta$).

## Rests on (study order)

[[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Wronskian and fundamental set]] → [[Higher-order equation to a first-order system]] → [[Superposition and Wronskian for systems; elimination]] → [[x'=Ax by eigenvalues, real distinct]] → [[Characteristic equation, distinct real roots]] → [[Repeated roots]]

## Unlocks

[[Phase plane and classification by trace and determinant]]

## Practice (3)

- L19P6: $A=\begin{pmatrix}3&-4\\1&-1\end{pmatrix}$: repeated eigenvalue
- L19P9: $A=\begin{pmatrix}1&-4\\4&-7\end{pmatrix}$, $x(0)=(3,2)$
- HW8 Q8: $x'=\begin{pmatrix}1&-4\\4&-7\end{pmatrix}x$, $x(0)=(3,2)$

## Related notes

[[Three Cases for Eigenvalues and Eigenvectors]]

Source: L19 section 19.3. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
