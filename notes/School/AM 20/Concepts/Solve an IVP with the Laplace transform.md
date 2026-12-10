---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Transform of a derivative]]", "[[Inverse transform]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.L7"]
ontology_id: "AM20.L7"
kind: "method"
lectures: [16, 17]
cue: "\"Use the Laplace transform to solve\", step-function forcing, ICs at 0."
given: "Linear constant-coefficient IVP with ICs at $t=0$, possibly discontinuous forcing."
find: "$y(t)$."
operation: "1. Transform each term (L5, table). 2. Insert ICs. 3. Collect $Y(s)$: $Y=\\frac{\\text{IC terms}+G(s)}{as^2+bs+c}$. 4. Partial fractions. 5. Invert term by term."
trap: "The denominator is the characteristic polynomial; its roots must match what S2/S7 would give."
source: "L16 Steps 1-6"
certified: false
generated_by: "ontology_render.py"
---

# Solve an IVP with the Laplace transform

> [!abstract] AM 20 ontology · `AM20.L7` · method · L16, L17 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Transform, solve for $Y(s)$ algebraically, invert. ICs enter at the start, so no constants to fit at the end.
- **Cue:** "Use the [[Laplace transform]] to solve", step-function forcing, ICs at 0.
- **Given:** [[linearity|Linear]] constant-coefficient [[Initial Value Problem|IVP]] with ICs at $t=0$, possibly discontinuous forcing.
- **Find:** $y(t)$.
- **Operation:** 1. Transform each term ([[Transform of a derivative|L5]], table). 2. Insert ICs. 3. Collect $Y(s)$: $Y=\frac{\text{IC terms}+G(s)}{as^2+bs+c}$. 4. [[Partial fractions]]. 5. Invert term by term.
- **Trap:** The denominator is the [[Characteristic Equation|characteristic polynomial]]; its roots must match what S2/S7 would give.

## Rests on (study order)

[[Integration, substitution and by parts]] → [[Laplace transform, definition and existence]] → [[Linearity of the transform]] → [[Transform of a derivative]] → [[Transforms from the definition]] → [[Table of elementary transforms (L16 item numbers)]] → [[Quadratic formula and the discriminant]] → [[Partial Fractions]] → [[Completing the Square]] → [[Inverse transform]]

## Unlocks

[[Non-homogeneous system by Laplace]]

## Practice (13)

- L16P1: $y'+3y=0$, $y(0)=2$ by Laplace
- L16P2: $y''-y=0$, $y(0)=1$, $y'(0)=0$
- L16P3: $y''+4y=0$, $y(0)=2$, $y'(0)=0$
- L16P4: $y''-3y'+2y=0$, $y(0)=1$, $y'(0)=0$
- L16P6: $y''+y=2$, zero ICs
- L16P7: $y''+2y'+5y=0$, $y(0)=2$, $y'(0)=-1$
- L16P8: $y^{(3)}-y''+y'-y=0$, three ICs, by Laplace
- L16P9: $y''+4y'+4y=t^2e^{-2t}$, zero ICs
- L16P10: $y''+y=\cos t$, zero ICs: $Y(s)$, invert, [[behavior]]
- L17P10: $y''+4y=u_\pi(t)$, zero ICs
- HW7 Q3: Laplace: $y''+3y'+2y=0$, $y(0)=1$, $y'(0)=0$
- HW7 Q4: Laplace: $y''-2y'+2y=0$, $y(0)=0$, $y'(0)=1$
- HW7 Q5: Laplace: $y^{(4)}-4y=0$ with four initial values

Source: L16 Steps 1-6. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
