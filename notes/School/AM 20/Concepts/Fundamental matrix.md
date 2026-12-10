---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[x'=Ax by eigenvalues, real distinct]]", "[[2x2 matrices, determinant, inverse, eigenpairs]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.Y7"]
ontology_id: "AM20.Y7"
kind: "method"
lectures: [20]
operation: "1. Solutions as columns of $\\Psi$. 2. $\\Psi(0)$. 3. Invert (F7). 4. $\\Phi=\\Psi\\Psi(0)^{-1}$. 5. Check $\\Phi(0)=I$."
source: "L20 sections 20.1-20.2"
certified: false
generated_by: "ontology_render.py"
---

# Fundamental matrix

> [!abstract] AM 20 ontology · `AM20.Y7` · method · L20 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $\Psi(t)$ has a [[fundamental set of solutions]] as columns. The special one $\Phi(t)=\Psi(t)\Psi(t_0)^{-1}$ has $\Phi(t_0)=I$, and $x=\Phi(t)x^0$ solves the [[Initial Value Problem|IVP]].
- **Operation:** 1. Solutions as columns of $\Psi$. 2. $\Psi(0)$. 3. Invert ([[2x2 matrices, determinant, inverse, eigenpairs|F7]]). 4. $\Phi=\Psi\Psi(0)^{-1}$. 5. Check $\Phi(0)=I$.

## Rests on (study order)

[[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Wronskian and fundamental set]] → [[Higher-order equation to a first-order system]] → [[Superposition and Wronskian for systems; elimination]] → [[x'=Ax by eigenvalues, real distinct]]

## Unlocks

[[Matrix exponential]]

## Lecture statements

- L20 Def 1 fundamental matrix Psi
- L20 Def 2 Phi(t0) = I

## Practice (5)

- L20P1: Fundamental matrix $\Psi$ for $\begin{pmatrix}5&-1\\3&1\end{pmatrix}$
- L20P2: $\Phi(t)$ with $\Phi(0)=I$
- L20P3: Solve with $x(0)=(1,2)$ via $\Phi$
- HW8 Q6: $A=\begin{pmatrix}2&-1\\3&-2\end{pmatrix}$: fundamental matrix $\Psi$, then $\Phi$ with $\Phi(0)=I$
- HW8 Q7: $e^{At}$ and $e^A$ for the same $A$

Source: L20 sections 20.1-20.2. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
