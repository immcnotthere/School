---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Quadratic formula and the discriminant]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.F7"]
ontology_id: "AM20.F7"
kind: "skill"
lectures: [18, 19, 20]
cue: "$x'=Ax$, fundamental matrices, $(sI-A)^{-1}$."
formula: "$\\det\\begin{pmatrix}a&b\\\\c&d\\end{pmatrix}=ad-bc$. $\\;A^{-1}=\\tfrac{1}{ad-bc}\\begin{pmatrix}d&-b\\\\-c&a\\end{pmatrix}$. Eigenvalues: $\\det(A-rI)=r^2-(\\operatorname{tr}A)r+\\det A=0$. Eigenvector: a nonzero solution of $(A-rI)\\xi=0$."
trap: "In the inverse swap the diagonal, negate the off-diagonal. The two rows of $A-rI$ are multiples of each other; if not, the eigenvalue is wrong."
formula_box: "memorize"
source: "Review 03, 04, 05"
certified: false
generated_by: "ontology_render.py"
---

# 2x2 matrices, determinant, inverse, eigenpairs

> [!abstract] AM 20 ontology · `AM20.F7` · skill · L18, L19, L20 · hub [[AM 20 Ontology]] · certified: no

- **Means:** The [[linear algebra]] the systems unit runs on.
- **Cue:** $x'=Ax$, fundamental matrices, $(sI-A)^{-1}$.
- **Formulas:** $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$. $\;A^{-1}=\tfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$. Eigenvalues: $\det(A-rI)=r^2-(\operatorname{tr}A)r+\det A=0$. Eigenvector: a nonzero solution of $(A-rI)\xi=0$.
- **Trap:** In the inverse swap the diagonal, negate the off-diagonal. The two rows of $A-rI$ are multiples of each other; if not, the eigenvalue is wrong.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Quadratic formula and the discriminant]]

## Unlocks

[[Wronskian and fundamental set]], [[Higher-order equation to a first-order system]], [[x'=Ax by eigenvalues, real distinct]], [[Fundamental matrix]], [[Non-homogeneous system by Laplace]]

## Lecture statements

- L18 Thm 2 x = xi e^{rt}, eigenvector

## Related notes

[[Inverse of a 2x2 Matrix]], [[Eigenvalue and Eigenvector Definition]], [[Finding Eigenvectors Procedure]], [[Trace and Determinant Shortcut for Two by Two Matrices]], [[Singular Matrix Equivalences]], [[Cofactor Expansion of a Determinant]]

Source: Review 03, 04, 05. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
