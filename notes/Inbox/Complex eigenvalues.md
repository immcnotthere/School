---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[x'=Ax by eigenvalues, real distinct]]", "[[Complex numbers and Euler's formula]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.Y4"]
ontology_id: "AM20.Y4"
kind: "method"
lectures: [19]
cue: "Discriminant of $r^2-(\\operatorname{tr}A)r+\\det A$ is negative. Your Todoist cue: real $A$, complex conjugate eigenvalues."
operation: "1. Eigenvalues. 2. Eigenvector for $\\lambda+i\\mu$: $\\xi=a+ib$. 3. Expand $(a+ib)e^{\\lambda t}(\\cos\\mu t+i\\sin\\mu t)$. 4. $u=e^{\\lambda t}(a\\cos\\mu t-b\\sin\\mu t)$, $v=e^{\\lambda t}(a\\sin\\mu t+b\\cos\\mu t)$. 5. $x=c_1u+c_2v$."
trap: "$\\lambda<0$ spiral in (stable), $\\lambda>0$ spiral out, $\\lambda=0$ center."
source: "L19 section 19.2"
certified: false
generated_by: "ontology_render.py"
---

# Complex eigenvalues

> [!abstract] AM 20 ontology · `AM20.Y4` · method · L19 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $r=\lambda\pm i\mu$. One complex solution $\xi e^{rt}$; its real and imaginary parts are two real solutions.
- **Cue:** [[Discriminant]] of $r^2-(\operatorname{tr}A)r+\det A$ is negative. Your Todoist cue: real $A$, complex [[conjugate]] eigenvalues.
- **Operation:** 1. Eigenvalues. 2. Eigenvector for $\lambda+i\mu$: $\xi=a+ib$. 3. Expand $(a+ib)e^{\lambda t}(\cos\mu t+i\sin\mu t)$. 4. $u=e^{\lambda t}(a\cos\mu t-b\sin\mu t)$, $v=e^{\lambda t}(a\sin\mu t+b\cos\mu t)$. 5. $x=c_1u+c_2v$.
- **Trap:** $\lambda<0$ spiral in (stable), $\lambda>0$ spiral out, $\lambda=0$ center.

## Rests on (study order)

[[Quadratic formula and the discriminant]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Superposition]] → [[Wronskian and fundamental set]] → [[Higher-order equation to a first-order system]] → [[Superposition and Wronskian for systems; elimination]] → [[x'=Ax by eigenvalues, real distinct]] → [[Complex numbers and Euler's formula]]

## Unlocks

[[Phase plane and classification by trace and determinant]]

## Practice (5)

- L19P4: $A=\begin{pmatrix}2&-5\\1&-2\end{pmatrix}$: center
- L19P5: $A=\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}$: spiral
- L19P10: 3x3 with a complex pair
- HW8 Q4: $x'=\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}x$: real solution, classify
- HW8 Q5: $x'=\begin{pmatrix}-3&2\\-1&-1\end{pmatrix}x$, $x(0)=(1,-2)$: real solution, [[behavior]]

## Related notes

[[Three Cases for Eigenvalues and Eigenvectors]], [[Euler's Formula]]

Source: L19 section 19.2. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
