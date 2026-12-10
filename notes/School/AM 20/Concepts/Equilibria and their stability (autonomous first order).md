---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Direction field and equilibrium]]", "[[Autonomous vs non-autonomous]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.B10"]
ontology_id: "AM20.B10"
kind: "method"
lectures: [1, 5]
cue: "\"Find every equilibrium ... classify each as stable or unstable\"."
given: "$y'=f(y)$."
find: "Every equilibrium and whether it is stable, unstable or semistable."
operation: "1. Solve $f(y)=0$. 2. Mark them on a line. 3. Test the sign of $f$ in each interval (plug a number in). 4. Arrows toward from both sides: stable; away on both: unstable; mixed: semistable."
trap: "Use the sign of $f(y)$, not of $y$."
source: "L1 P5, P9; L5 P2, P7, P10"
certified: false
generated_by: "ontology_render.py"
---

# Equilibria and their stability (autonomous first order)

> [!abstract] AM 20 ontology · `AM20.B10` · method · L1, L5 · hub [[AM 20 Ontology]] · certified: no

- **Means:** For $y'=f(y)$, equilibria are the zeros of $f$. The sign of $f$ between them says which way solutions move.
- **Cue:** "Find every [[Equilibrium (Math)|equilibrium]] ... classify each as stable or unstable".
- **Given:** $y'=f(y)$.
- **Find:** Every equilibrium and whether it is stable, unstable or semistable.
- **Operation:** 1. Solve $f(y)=0$. 2. Mark them on a line. 3. Test the sign of $f$ in each interval (plug a number in). 4. Arrows toward from both sides: stable; away on both: unstable; mixed: semistable.
- **Trap:** Use the sign of $f(y)$, not of $y$.

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Direction field and equilibrium]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Autonomous vs non-autonomous]]

## Lecture statements

- L5 Def 1-2 autonomous vs non-autonomous

## Practice (6)

- L01P5: $y'=y-2$: slopes at $y=0..4$, equilibrium, toward or away
- L01P9: $y'=y(3-y)$: equilibria, signs, stability
- L05P2: $y'=y^2-4$: equilibria and stability
- L05P7: $y'=y(y-1)(y-3)$: equilibria and stability
- L05P10: Solve $y'=y^2-4$, $y(0)=0$; time to reach $-1.9$
- HW1 Q3: Falling object $v'=9.8-v/5$, $v(0)=0$: time to 95% of the limiting [[velocity]], distance fallen

## Related notes

[[Semistable Equilibrium]], [[Logistic Growth with a Threshold]], [[Critical Threshold Model]], [[Logistic-Growth]]

Source: L1 P5, P9; L5 P2, P7, P10. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
