---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Derivative rules]]", "[[Differential equation; independent vs dependent variable]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.B3"]
ontology_id: "AM20.B3"
kind: "method"
lectures: [1, 8, 10]
cue: "\"Verify that $y_1=t^2$ solves\" (Exam 2 P3a)."
given: "A candidate $y(t)$ and an equation."
find: "Yes or no."
operation: "1. Compute $y'$, $y''$. 2. Substitute. 3. Simplify to $0=0$ (or both sides equal)."
seen_on: "Exam 2 P3(a)"
source: "L1, L10"
certified: false
generated_by: "ontology_render.py"
---

# Verify a solution

> [!abstract] AM 20 ontology · `AM20.B3` · method · L1, L8, L10 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Substitute the candidate and its [[derivatives]]; the equation must reduce to an [[identity (mathematics)|identity]].
- **Cue:** "Verify that $y_1=t^2$ solves" (Exam 2 P3a).
- **Given:** A candidate $y(t)$ and an equation.
- **Find:** Yes or no.
- **Operation:** 1. Compute $y'$, $y''$. 2. Substitute. 3. Simplify to $0=0$ (or both sides equal).
- **Seen on:** Exam 2 P3(a)

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]]

## Unlocks

[[Reduction of order]]

## Lecture statements

- L1 Def 1 differential equation

## On the review guide or a past exam

- Exam 2 / P3 [[reduction of order]] from y1 = t^2

## Practice (13)

- L01P1: Show $y=4e^{5t}$ satisfies $y'=5y$
- L01P2: Show $y=3e^{-2t}+1$ solves $y'=-2y+2$, $y(0)=4$
- L01P11: Verify $v=\frac{mg}{\gamma}(1-e^{-\gamma t/m})$ solves $mv'=mg-\gamma v$, $v(0)=0$
- L02P8: Show $u=\sin(x-2t)$ solves $u_t+2u_x=0$
- L08P5: Verify $e^t$, $te^t$ solve $y''-2y'+y=0$, [[Fundamental Set of Solutions|fundamental set]], [[Initial Value Problem|IVP]]
- L08P7: $t$, $t\ln t$ solve $t^2y''-ty'+y=0$: $W$, check by Abel
- HW1 Q6: Verify $t^{-2}$ and $t^{-2}\ln t$ solve $t^2y''+5ty'+4y=0$
- HW2 Q1: $y'-4y=5e^t$, $y(0)=2$: solve, check, $\lim y$
- HW2 Q2: $2y'-y=5\sin2t$, $y(0)=1$: solve, check, $\lim y$
- HW2 Q3: $y'-y=4te^t$, $y(0)=1$: solve, check, $\lim y$
- HW2 Q4: $ty'+(t+1)y=t$, $y(\ln2)=1$: solve, check, $\lim y$
- HW4 Q6: Verify $t^2$, $t^{-1}$ solve $t^2y''-2y=0$, then $c_1t^2+c_2t^{-1}$ does too
- HW4 Q8: $e^t$, $te^t$ solve $y''-2y'+y=0$: fundamental set?

## Related notes

[[Verifying a Solution to an ODE]]

Source: L1, L10. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
