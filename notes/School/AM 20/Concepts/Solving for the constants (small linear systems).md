---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: []
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.F8"]
ontology_id: "AM20.F8"
kind: "skill"
lectures: [7, 14]
cue: "\"Use the initial conditions to determine $c_1, c_2$\"."
formula: "Two unknowns: elimination or Cramer. Three or four: add or subtract equations to kill terms (L14 Step 6)."
trap: "Differentiate the general solution BEFORE plugging in $t=0$ for $y'(0)$."
formula_box: "memorize"
source: "Review 04"
certified: false
generated_by: "ontology_render.py"
---

# Solving for the constants (small linear systems)

> [!abstract] AM 20 ontology · `AM20.F8` · skill · L7, L14 · hub [[AM 20 Ontology]] · certified: no

- **Means:** [[Initial Value Problem|Initial conditions]] give one equation per constant; solve the system.
- **Cue:** "Use the initial conditions to determine $c_1, c_2$".
- **Formulas:** Two unknowns: elimination or Cramer. Three or four: add or subtract equations to kill terms (L14 Step 6).
- **Trap:** Differentiate the [[general solution]] BEFORE plugging in $t=0$ for $y'(0)$.
- **On the exam sheet:** memorize, not printed

## Unlocks

[[Initial value problem and general solution]], [[Characteristic equation, distinct real roots]], [[Linear dependence of functions]], [[Long-run behavior and which initial data decay]]

## Practice (4)

- L14P7: $y^{(3)}-y''-y'+y=0$, three ICs
- HW4 Q1: $2y''-3y'+y=0$, $y(0)=2$, $y'(0)=\frac12$: solve, maximum value, zero
- HW5 Q3: $9y''+6y'+82y=0$, $y(0)=-1$, $y'(0)=2$
- HW5 Q5: [[Undetermined coefficients]]: $y''+4y=t^2+3e^t$, $y(0)=0$, $y'(0)=2$

## Related notes

[[Elimination Method for Linear Systems]], [[Solving a Linear System via Matrix Inverse]]

Source: Review 04. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
