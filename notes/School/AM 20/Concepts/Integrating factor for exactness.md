---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Exact equations]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.O5"]
ontology_id: "AM20.O5"
kind: "method"
lectures: [6]
cue: "\"Show that the equation is not exact\", then \"show it depends on $x$ alone\"."
operation: "1. Show $M_y\\neq N_x$. 2. Compute $(M_y-N_x)/N$; if it depends on $x$ only, $\\mu(x)=e^{\\int (M_y-N_x)/N\\,dx}$. Else try $(N_x-M_y)/M$ in $y$ only. 3. Multiply, re-check exactness. 4. Run O4."
formula: "$\\mu(x)=\\exp\\int\\frac{M_y-N_x}{N}dx$, $\\;\\mu(y)=\\exp\\int\\frac{N_x-M_y}{M}dy$."
trap: "Order of subtraction differs between the $x$ and $y$ versions."
formula_box: "given"
seen_on: "Exam 1 P4"
source: "L6"
certified: false
generated_by: "ontology_render.py"
---

# Integrating factor for exactness

> [!abstract] AM 20 ontology · `AM20.O5` · method · L6 · hub [[AM 20 Ontology]] · certified: no

- **Means:** A factor $\mu(x)$ or $\mu(y)$ that makes a non-exact equation exact.
- **Cue:** "Show that the equation is not exact", then "show it depends on $x$ alone".
- **Operation:** 1. Show $M_y\neq N_x$. 2. Compute $(M_y-N_x)/N$; if it depends on $x$ only, $\mu(x)=e^{\int (M_y-N_x)/N\,dx}$. Else try $(N_x-M_y)/M$ in $y$ only. 3. Multiply, re-check exactness. 4. Run O4.
- **Formulas:** $\mu(x)=\exp\int\frac{M_y-N_x}{N}dx$, $\;\mu(y)=\exp\int\frac{N_x-M_y}{M}dy$.
- **Trap:** [[Order]] of subtraction differs between the $x$ and $y$ versions.
- **Seen on:** Exam 1 P4
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[Exact equations]]

## Lecture statements

- L6 Def 1 exact

## On the review guide or a past exam

- Exam 1 / P4 not exact, mu(x), solve

## Practice (6)

- L06P8: $y\,dx+2x\,dy=0$, $x>0$ (not exact)
- L06P9: $y\,dx+(2x-ye^y)dy=0$
- L06P10: $(y^2+2xy)dx-x^2dy=0$, $y(1)=1$, interval
- HW3 Q6: $(x+2)\sin y+(x\cos y)y'=0$ becomes exact with $\mu=xe^x$
- HW3 Q7: $(3x^2y+2xy+y^3)+(x^2+y^2)y'=0$: find $\mu$, solve
- HW3 Q8: $y+(2xy-e^{-2y})y'=0$: find $\mu$, solve

## Related notes

[[Exact Equation]], [[Integrating-Factor]]

Source: L6. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
