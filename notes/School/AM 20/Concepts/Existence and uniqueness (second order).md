---
type: theorem
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Second-order linear, canonical forms, homogeneous]]", "[[Interval of validity (linear first order)]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S3"]
ontology_id: "AM20.S3"
kind: "theorem"
lectures: [8]
cue: "\"Find the longest interval on which the IVP is certain to have a unique solution\"."
operation: "Divide by the leading coefficient, list discontinuities of $p,q,g$, take the piece containing $t_0$."
source: "L8 Theorem 1"
certified: false
generated_by: "ontology_render.py"
---

# Existence and uniqueness (second order)

> [!abstract] AM 20 ontology · `AM20.S3` · theorem · L8 · hub [[AM 20 Ontology]] · certified: no

- **Means:** If $p,q,g$ are [[Continuity|continuous]] on an open interval $I$ containing $t_0$, then $y''+py'+qy=g$ with $y(t_0)=y_0$, $y'(t_0)=y_0'$ has exactly one solution on all of $I$.
- **Cue:** "Find the longest interval on which the [[Initial Value Problem|IVP]] is certain to have a unique solution".
- **Operation:** Divide by the leading coefficient, list [[discontinuities]] of $p,q,g$, take the piece containing $t_0$.

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[First-order linear, integrating factor]] → [[Interval of validity (linear first order)]]

## Unlocks

[[nth order linear theory]]

## Lecture statements

- L8 Thm 1 existence and uniqueness

## Practice (4)

- L08P3: $(t-1)y''+3ty'+4y=\sin t$, $y(-2)=2$: largest interval
- L08P4: $(t^2-4)y''+ty'+(\ln t)y=0$, ICs at 1: largest interval
- L08P10: $t$, $t^2$ solve $y''+py'+qy=0$: find $p,q$, intervals
- HW4 Q5: Longest interval for $ty''+3y=t$ and $t(t-4)y''+3ty'+4y=2$

## Related notes

[[Existence and Uniqueness]]

Source: L8 Theorem 1. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
