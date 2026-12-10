---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[2x2 matrices, determinant, inverse, eigenpairs]]", "[[Superposition and Wronskian for systems; elimination]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.Y3"]
ontology_id: "AM20.Y3"
kind: "method"
lectures: [18, 19]
cue: "$x'=Ax$, eigenvalues real and different. Symmetric $A$: always real eigenvalues, orthogonal eigenvectors."
given: "Constant matrix $A$, maybe $x(0)$."
find: "General solution, constants, phase-plane type."
operation: "1. $\\det(A-rI)=0$. 2. For each $r$, solve $(A-rI)\\xi=0$. 3. $x=c_1\\xi^{(1)}e^{r_1t}+c_2\\xi^{(2)}e^{r_2t}$. 4. $x(0)=c_1\\xi^{(1)}+c_2\\xi^{(2)}$, solve. 5. Check $W\\neq0$."
trap: "Opposite signs: saddle. Same sign: node (both negative stable)."
source: "L18 section 18.3, L19 section 19.1"
certified: false
generated_by: "ontology_render.py"
---

# x'=Ax by eigenvalues, real distinct

> [!abstract] AM 20 ontology · `AM20.Y3` · method · L18, L19 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $x=\xi e^{rt}$ solves $x'=Ax$ when $A\xi=r\xi$. If $A$ is real and symmetric, every eigenvalue is real and there is a full set of $n$ independent eigenvectors, even with repeats (L19 Thm 1).
- **Cue:** $x'=Ax$, eigenvalues real and different. Symmetric $A$: always real eigenvalues, orthogonal eigenvectors.
- **Given:** Constant [[matrix]] $A$, maybe $x(0)$.
- **Find:** [[General solution]], constants, phase-plane type.
- **Operation:** 1. $\det(A-rI)=0$. 2. For each $r$, solve $(A-rI)\xi=0$. 3. $x=c_1\xi^{(1)}e^{r_1t}+c_2\xi^{(2)}e^{r_2t}$. 4. $x(0)=c_1\xi^{(1)}+c_2\xi^{(2)}$, solve. 5. Check $W\neq0$.
- **Trap:** Opposite signs: saddle. Same sign: node (both negative stable).

## Rests on (study order)

[[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Wronskian and fundamental set]] → [[Higher-order equation to a first-order system]] → [[Superposition and Wronskian for systems; elimination]]

## Unlocks

[[Complex eigenvalues]], [[Repeated eigenvalue, generalized eigenvector]], [[Phase plane and classification by trace and determinant]], [[Fundamental matrix]]

## Lecture statements

- L18 Thm 2 x = xi e^{rt}, eigenvector
- L19 Thm 1 symmetric matrices

## Practice (13)

- L18P4: $A=\begin{pmatrix}3&-2\\2&-2\end{pmatrix}$: solution, classify
- L18P5: $A=\begin{pmatrix}1&1\\4&-2\end{pmatrix}$: solution, classify
- L18P8: $A=\begin{pmatrix}1&1\\4&1\end{pmatrix}$, $x(0)=(2,3)$
- L18P9: $u''+5u'+6u=0$ as a system, solve by eigenvalues, compare
- L18P10: A 3x3 system
- L19P1: $A=\begin{pmatrix}5&-1\\3&1\end{pmatrix}$
- L19P2: $A=\begin{pmatrix}3&1\\1&3\end{pmatrix}$, eigenvectors orthogonal
- L19P3: $A=2I$
- L19P7: 3x3 matrix of all ones
- HW8 Q1: $x'=\begin{pmatrix}1&-2\\3&-4\end{pmatrix}x$: general solution, classify the origin
- HW8 Q2: $x'=\begin{pmatrix}1&i\\-i&1\end{pmatrix}x$: general solution
- HW8 Q3: $x'=\begin{pmatrix}5&-1\\3&1\end{pmatrix}x$, $x(0)=(2,-1)$: [[behavior]] as $t\to\infty$
- HW8 Q6: $A=\begin{pmatrix}2&-1\\3&-2\end{pmatrix}$: [[fundamental matrix]] $\Psi$, then $\Phi$ with $\Phi(0)=I$

## Related notes

[[Three Cases for Eigenvalues and Eigenvectors]], [[Symmetric Matrix Eigenvalues]], [[Symmetric Matrix]], [[Orthogonality (Vectors)]], [[Triangular Matrix Eigenvalues]]

Source: L18 section 18.3, L19 section 19.1. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
