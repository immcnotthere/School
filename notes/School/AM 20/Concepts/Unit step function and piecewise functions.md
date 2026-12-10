---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Laplace transform, definition and existence]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.L8"]
ontology_id: "AM20.L8"
kind: "method"
lectures: [17]
cue: "A function given by cases on $t$."
operation: "1. List switch points and values. 2. $f=f_0+(f_1-f_0)u_{c_1}+(f_2-f_1)u_{c_2}+\\dots$. 3. $u_0=1$."
source: "L17 sections 17.1-17.2"
certified: false
generated_by: "ontology_render.py"
---

# Unit step function and piecewise functions

> [!abstract] AM 20 ontology · `AM20.L8` · method · L17 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $u_c(t)=0$ for $t<c$, $1$ for $t\ge c$. A piecewise [[function]] = first value + (jump at each switch point) times $u_c$.
- **Cue:** A function given by cases on $t$.
- **Operation:** 1. List switch points and values. 2. $f=f_0+(f_1-f_0)u_{c_1}+(f_2-f_1)u_{c_2}+\dots$. 3. $u_0=1$.

## Rests on (study order)

[[Integration, substitution and by parts]] → [[Laplace transform, definition and existence]]

## Unlocks

[[Shift in t (step times shifted function)]]

## Lecture statements

- L17 Def 1 unit step

## Practice (7)

- L17P1: $u_2(t)-u_5(t)$ as a piecewise function
- L17P2: Pulse 4 on $[3,6)$ with steps, then transform
- L17P3: $\mathcal L\{u_4\}$ from the definition
- HW7 Q6: $f=(t-2)^2$ for $t\ge2$: step form and transform
- HW7 Q7: $f=t-\pi$ on $[\pi,2\pi)$, else 0: step form and transform
- HW7 Q8: $\mathcal L\{u_1+2u_3-6u_4\}$
- HW7 Q10: $\mathcal L^{-1}\{\frac{e^{-s}+e^{-2s}-e^{-3s}-e^{-4s}}s\}$

Source: L17 sections 17.1-17.2. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
