---
type: theorem
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Unit step function and piecewise functions]]", "[[Table of elementary transforms (L16 item numbers)]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.L9"]
ontology_id: "AM20.L9"
kind: "theorem"
lectures: [17]
operation: "Forward: write the term as $g(t)u_c$, rewrite $g(t)=f(t-c)$ (substitute $t=\\tau+c$), transform $f$, multiply by $e^{-cs}$. Inverse: strip $e^{-cs}$, invert the rest to $f(t)$, answer $u_c(t)f(t-c)$, then write piecewise."
trap: "You must shift the argument: $u_\\pi(t)\\sin t=-u_\\pi(t)\\sin(t-\\pi)$."
source: "L17 Theorem 1"
certified: false
generated_by: "ontology_render.py"
---

# Shift in t (step times shifted function)

> [!abstract] AM 20 ontology · `AM20.L9` · theorem · L17 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $\mathcal L\{u_c(t)f(t-c)\}=e^{-cs}F(s)$, item 13.
- **Operation:** Forward: write the term as $g(t)u_c$, rewrite $g(t)=f(t-c)$ (substitute $t=\tau+c$), transform $f$, multiply by $e^{-cs}$. Inverse: strip $e^{-cs}$, invert the rest to $f(t)$, answer $u_c(t)f(t-c)$, then write piecewise.
- **Trap:** You must shift the argument: $u_\pi(t)\sin t=-u_\pi(t)\sin(t-\pi)$.

## Rests on (study order)

[[Integration, substitution and by parts]] → [[Laplace transform, definition and existence]] → [[Unit step function and piecewise functions]] → [[Transforms from the definition]] → [[Table of elementary transforms (L16 item numbers)]]

## Lecture statements

- L17 Def 1 unit step
- L17 Thm 1 time shift e^{-cs}F(s)

## Practice (9)

- L17P2: Pulse 4 on $[3,6)$ with steps, then transform
- L17P4: $\mathcal L\{(t-3)^2u_3(t)\}$
- L17P5: $f=0$ before $\pi$, $\sin t$ after
- L17P6: An inverse with $e^{-cs}$ over $s-3$
- L17P9: $\mathcal L^{-1}$ of $e^{-cs}/s^2$ as a piecewise [[function]]
- L17P10: $y''+4y=u_\pi(t)$, zero ICs
- HW7 Q6: $f=(t-2)^2$ for $t\ge2$: step form and transform
- HW7 Q7: $f=t-\pi$ on $[\pi,2\pi)$, else 0: step form and transform
- HW7 Q10: $\mathcal L^{-1}\{\frac{e^{-s}+e^{-2s}-e^{-3s}-e^{-4s}}s\}$

Source: L17 Theorem 1. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
