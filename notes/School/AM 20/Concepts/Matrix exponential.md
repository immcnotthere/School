---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Fundamental matrix]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.Y8"]
ontology_id: "AM20.Y8"
kind: "concept"
lectures: [20]
operation: "Usually $\\Psi(t)\\Psi(0)^{-1}$ (Y7). Diagonal $A$: exponentiate the diagonal. $A=\\lambda I+N$ with $N^2=0$: $e^{At}=e^{\\lambda t}(I+Nt)$ ($\\lambda I$ and $N$ commute). Diagonalizable $A=PDP^{-1}$: $e^{At}=Pe^{Dt}P^{-1}$. Series when $A^k$ has a pattern."
source: "L20 section 20.3"
certified: false
generated_by: "ontology_render.py"
---

# Matrix exponential

> [!abstract] AM 20 ontology · `AM20.Y8` · concept · L20 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $e^{At}=\sum_{k\ge0}\frac{A^kt^k}{k!}$. For $x'=Ax$, $e^{At}=\Phi(t)$ with $\Phi(0)=I$, so $x=e^{At}x(0)$.
- **Operation:** Usually $\Psi(t)\Psi(0)^{-1}$ ([[Fundamental matrix|Y7]]). Diagonal $A$: exponentiate the diagonal. $A=\lambda I+N$ with $N^2=0$: $e^{At}=e^{\lambda t}(I+Nt)$ ($\lambda I$ and $N$ commute). Diagonalizable $A=PDP^{-1}$: $e^{At}=Pe^{Dt}P^{-1}$. Series when $A^k$ has a pattern.

## Rests on (study order)

[[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Wronskian and fundamental set]] → [[Higher-order equation to a first-order system]] → [[Superposition and Wronskian for systems; elimination]] → [[x'=Ax by eigenvalues, real distinct]] → [[Fundamental matrix]]

## Unlocks

[[Non-homogeneous system by Laplace]]

## Lecture statements

- L20 Def 2 Phi(t0) = I
- L20 Def 3 / Thm 1 matrix exponential

## Practice (7)

- L20P2: $\Phi(t)$ with $\Phi(0)=I$
- L20P4: $e^{At}$ from the series, diagonal $A$
- L20P5: $e^{At}$ from the series, nilpotent $A$
- L20P6: $A=2I+N$: $e^{At}$, then solve
- L20P7: $e^{At}$ for another 2x2
- L20P8: $e^{At}$ by diagonalization
- HW8 Q7: $e^{At}$ and $e^A$ for the same $A$

Source: L20 section 20.3. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
