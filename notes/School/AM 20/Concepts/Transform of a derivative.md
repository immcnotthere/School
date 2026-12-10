---
type: theorem
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Laplace transform, definition and existence]]", "[[Linearity of the transform]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.L5"]
ontology_id: "AM20.L5"
kind: "theorem"
lectures: [16]
formula: "$\\mathcal L\\{y'\\}=sY-y(0)$, $\\;\\mathcal L\\{y''\\}=s^2Y-sy(0)-y'(0)$, $\\;\\mathcal L\\{y^{(n)}\\}=s^nY-s^{n-1}y(0)-\\dots-y^{(n-1)}(0)$."
formula_box: "memorize"
source: "L16 Theorem 1"
certified: false
generated_by: "ontology_render.py"
---

# Transform of a derivative

> [!abstract] AM 20 ontology · `AM20.L5` · theorem · L16 · hub [[AM 20 Ontology]] · certified: no

- **Means:** [[Derivatives]] become multiplication by $s$ minus initial values; this is what turns an [[ODE]] into [[algebra]]. L16 Thm 1: if $f$ is [[Continuity|continuous]], $f'$ piecewise continuous, and $|f|\le Ke^{at}$, then $\mathcal L\{f'\}=s\mathcal L\{f\}-f(0)$ for $s>a$.
- **Formulas:** $\mathcal L\{y'\}=sY-y(0)$, $\;\mathcal L\{y''\}=s^2Y-sy(0)-y'(0)$, $\;\mathcal L\{y^{(n)}\}=s^nY-s^{n-1}y(0)-\dots-y^{(n-1)}(0)$.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Integration, substitution and by parts]] → [[Laplace transform, definition and existence]] → [[Linearity of the transform]]

## Unlocks

[[Solve an IVP with the Laplace transform]]

## Lecture statements

- L16 Thm 1 L{f'} = sF - f(0)
- L16 Cor 1-2 L{f''}, L{f^(n)}

## Practice (1)

- HW7 Q5: Laplace: $y^{(4)}-4y=0$ with four initial values

Source: L16 Theorem 1. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
