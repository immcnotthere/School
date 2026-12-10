---
type: theorem
parent: "[[AM 20 Ontology]]"
prereqs: ["[[First-order linear, integrating factor]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.O2"]
ontology_id: "AM20.O2"
kind: "theorem"
lectures: [3, 8]
cue: "\"Give the interval on which the solution is valid\", \"$t>0$\"."
operation: "Find where $p$ or $g$ blows up (zeros of denominators, logs of non-positives). Take the piece containing $t_0$."
trap: "Use $p$ and $g$ AFTER dividing into canonical form."
seen_on: "Exam 1 P2(e)"
source: "L3, L8 Theorem 1"
certified: false
generated_by: "ontology_render.py"
---

# Interval of validity (linear first order)

> [!abstract] AM 20 ontology · `AM20.O2` · theorem · L3, L8 · hub [[AM 20 Ontology]] · certified: no

- **Means:** If $p$ and $g$ are [[Continuity|continuous]] on an open interval $I$ containing $t_0$, the [[Initial Value Problem|IVP]] has exactly one solution on all of $I$.
- **Cue:** "Give the interval on which the solution is valid", "$t>0$".
- **Operation:** Find where $p$ or $g$ blows up (zeros of denominators, logs of non-positives). Take the piece containing $t_0$.
- **Trap:** Use $p$ and $g$ AFTER dividing into canonical form.
- **Seen on:** Exam 1 P2(e)

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[First-order linear, integrating factor]]

## Unlocks

[[Existence and uniqueness (second order)]]

## On the review guide or a past exam

- Exam 1 / P2 canonical form, integrating factor, interval, limit at 0

## Practice (4)

- L03P10: $y'+\frac1{t-2}y=3$, $y(1)=1$: interval without solving, then solve
- L05P8: Tank 100 gal, 20 lb, in 3 gal/min, out 2 gal/min (volume changes)
- HW3 Q1: $(t+2)y'+(\ln t)y=4t$, $y(1)=2$: interval of existence, no solving
- HW3 Q2: $y'+(\tan t)y=\sin t$, $y(\pi)=0$: interval of existence

## Related notes

[[Interval of Validity (First-Order Linear ODE)]], [[Existence and Uniqueness]], [[Discontinuous Coefficients]]

Source: L3, L8 Theorem 1. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
