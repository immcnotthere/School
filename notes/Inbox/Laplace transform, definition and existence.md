---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Integration, substitution and by parts]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.L1"]
ontology_id: "AM20.L1"
kind: "concept"
lectures: [15]
cue: "\"State the definition and the two conditions\" (Exam 2 P5a)."
trap: "Definition was given in the box; the two conditions were not."
formula_box: "mixed"
seen_on: "Exam 2 P5(a)"
source: "L15 sections 15.1-15.2"
certified: false
generated_by: "ontology_render.py"
---

# Laplace transform, definition and existence

> [!abstract] AM 20 ontology · `AM20.L1` · concept · L15 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $F(s)=\mathcal L\{f\}=\int_0^\infty e^{-st}f(t)\,dt$, an improper integral (a limit as $A\to\infty$). [[Exists]] for $s>a$ when (a) $f$ is piecewise [[Continuity|continuous]] on every $[0,A]$ and (b) $|f(t)|\le Ke^{at}$ for $t\ge M$ (exponential [[order]]). It is the integral transform $F(s)=\int_\alpha^\beta K(s,t)f(t)\,dt$ with [[kernel]] $K(s,t)=e^{-st}$, $\alpha=0$, $\beta=\infty$ (L15 Def 1-2).
- **Cue:** "State the definition and the two conditions" (Exam 2 P5a).
- **Trap:** Definition was given in the box; the two conditions were not.
- **Seen on:** Exam 2 P5(a)
- **On the exam sheet:** partly printed

## Rests on (study order)

[[Integration, substitution and by parts]]

## Unlocks

[[Transforms from the definition]], [[Linearity of the transform]], [[Transform of a derivative]], [[Unit step function and piecewise functions]]

## Lecture statements

- L15 Def 1 integral transform, kernel
- L15 Def 2 Laplace transform
- L15 Thm 1 existence: piecewise continuous, exponential order

## On the review guide or a past exam

- Exam 2 / P5 Laplace from the definition, conditions, [[linearity]], cosh

## Practice (2)

- L15P7: $t^2$ is of exponential order, $e^{t^2}$ is not
- HW6 Q5: $\mathcal L\{\cos bt\}$ from the definition

## Related notes

[[Improper Integrals]]

Source: L15 sections 15.1-15.2. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
