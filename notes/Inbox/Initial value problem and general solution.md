---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Differential equation; independent vs dependent variable]]", "[[Solving for the constants (small linear systems)]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.B5"]
ontology_id: "AM20.B5"
kind: "concept"
lectures: [1, 3, 7]
cue: "\"$y(0)=...$\" next to the equation."
trap: "The IC point is not always $0$ (Practice P1 uses $y(2)=0$, Exam 2 P2 uses $y(1)$)."
source: "L1, L3, L7"
certified: false
generated_by: "ontology_render.py"
---

# Initial value problem and general solution

> [!abstract] AM 20 ontology · `AM20.B5` · concept · L1, L3, L7 · hub [[AM 20 Ontology]] · certified: no

- **Means:** The [[general solution]] carries arbitrary constants (one per [[order]]). An [[Initial Value Problem|IVP]] adds conditions at one point ($y(t_0)$, $y'(t_0)$...) that fix them.
- **Cue:** "$y(0)=...$" next to the equation.
- **Trap:** The IC point is not always $0$ (Practice P1 uses $y(2)=0$, Exam 2 P2 uses $y(1)$).

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Solving for the constants (small linear systems)]]

## Unlocks

[[Build an ODE from a description (modeling)]], [[Second-order linear, canonical forms, homogeneous]]

## Practice (2)

- L01P2: Show $y=3e^{-2t}+1$ solves $y'=-2y+2$, $y(0)=4$
- HW1 Q1: $\frac{dp}{dt}=\frac12p-a$, $p(0)=200$, $p(3)=50$: find $a$, then the solution

## Related notes

[[Initial Value Problem]], [[General Solution]]

Source: L1, L3, L7. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
