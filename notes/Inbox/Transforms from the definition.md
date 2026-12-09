---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Laplace transform, definition and existence]]", "[[Integration, substitution and by parts]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.L2"]
ontology_id: "AM20.L2"
kind: "method"
lectures: [15]
cue: "\"Starting from the definition, show that...\"."
operation: "$e^{at}$: combine to $e^{(a-s)t}$, integrate, limit is 0 when $s>a$, giving $\\frac1{s-a}$. $\\;t$: by parts $u=t$, $dv=e^{-st}dt$, using $te^{-st}\\to0$, giving $\\frac1{s^2}$, $s>0$. $\\;t^n$: recursion $\\mathcal L\\{t^n\\}=\\frac ns\\mathcal L\\{t^{n-1}\\}$. $\\;\\sin at$: by parts twice and solve for the integral. $\\;\\cosh at=\\frac{e^{at}+e^{-at}}2$."
formula: "$\\mathcal L\\{t\\,f(t)\\}=-F'(s)$ (L15 P10). Piecewise $f$: split $\\int_0^\\infty$ at each jump. Exponential order: exhibit $K,a$ with $|f|\\le Ke^{at}$ ($t^2\\le 2e^{t}$ works); $e^{t^2}$ has no such bound."
trap: "Always state the range ($s>a$, $s>0$, $s>|a|$ for cosh/sinh)."
seen_on: "Exam 2 P5(b,c,e)"
source: "L15 examples"
certified: false
generated_by: "ontology_render.py"
---

# Transforms from the definition

> [!abstract] AM 20 ontology · `AM20.L2` · method · L15 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Compute $\int_0^A e^{-st}f\,dt$, then let $A\to\infty$; state the $s$-range where the limit [[exists]].
- **Cue:** "Starting from the definition, show that...".
- **Operation:** $e^{at}$: combine to $e^{(a-s)t}$, integrate, limit is 0 when $s>a$, giving $\frac1{s-a}$. $\;t$: by parts $u=t$, $dv=e^{-st}dt$, using $te^{-st}\to0$, giving $\frac1{s^2}$, $s>0$. $\;t^n$: recursion $\mathcal L\{t^n\}=\frac ns\mathcal L\{t^{n-1}\}$. $\;\sin at$: by parts twice and solve for the integral. $\;\cosh at=\frac{e^{at}+e^{-at}}2$.
- **Formulas:** $\mathcal L\{t\,f(t)\}=-F'(s)$ (L15 P10). Piecewise $f$: split $\int_0^\infty$ at each jump. Exponential [[order]]: exhibit $K,a$ with $|f|\le Ke^{at}$ ($t^2\le 2e^{t}$ works); $e^{t^2}$ has no such bound.
- **Trap:** Always state the [[Image (linear algebra)|range]] ($s>a$, $s>0$, $s>|a|$ for cosh/sinh).
- **Seen on:** Exam 2 P5(b,c,e)

## Rests on (study order)

[[Integration, substitution and by parts]] → [[Laplace transform, definition and existence]]

## Unlocks

[[Table of elementary transforms (L16 item numbers)]]

## Lecture statements

- L15 Def 2 Laplace transform
- L15 Thm 1 existence: piecewise continuous, exponential order

## On the review guide or a past exam

- Exam 2 / P5 Laplace from the definition, conditions, [[linearity]], cosh

## Practice (10)

- L15P1: $\mathcal L\{5\}$ from the definition
- L15P2: $\mathcal L\{e^{-3t}\}$ from the definition, range
- L15P4: $\mathcal L\{t^3\}$ by the recursion
- L15P6: $\mathcal L\{te^{3t}\}$ from the definition
- L15P8: $f=t$ on $[0,1)$, 0 after
- L15P9: $f=t$ on $[0,2)$, 2 after
- L15P10: Show $\mathcal L\{tf\}=-F'(s)$; use it for $t\sin at$
- L17P3: $\mathcal L\{u_4\}$ from the definition
- HW6 Q5: $\mathcal L\{\cos bt\}$ from the definition
- HW6 Q6: $\mathcal L\{\frac{e^{ibt}+e^{-ibt}}2\}$ by linearity, then Euler to match Q5

## Related notes

[[Improper Integrals]]

Source: L15 examples. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
