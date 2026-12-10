---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Table of elementary transforms (L16 item numbers)]]", "[[Partial Fractions]]", "[[Completing the Square]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.L6"]
ontology_id: "AM20.L6"
kind: "method"
lectures: [16, 17]
cue: "\"Find $\\mathcal L^{-1}\\{\\dots\\}$\"."
operation: "1. Partial fractions (F6). 2. Irreducible quadratic: complete the square (F2), split numerator into $(s-a)$ part and constant part. 3. Match items 2, 3, 5, 6, 9-11. 4. Factor $e^{-cs}$ means step shift (L9)."
trap: "Fix constants: $\\frac{1}{s^2+4}=\\frac12\\cdot\\frac2{s^2+4}\\to\\frac12\\sin2t$."
source: "L16 section 16.3"
certified: false
generated_by: "ontology_render.py"
---

# Inverse transform

> [!abstract] AM 20 ontology · `AM20.L6` · method · L16, L17 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Find $f$ with $\mathcal L\{f\}=F$: break $F$ into table shapes and read backwards.
- **Cue:** "Find $\mathcal L^{-1}\{\dots\}$".
- **Operation:** 1. [[Partial fractions]] ([[Partial Fractions|F6]]). 2. Irreducible quadratic: complete the square ([[Completing the Square|F2]]), split numerator into $(s-a)$ part and constant part. 3. Match items 2, 3, 5, 6, 9-11. 4. Factor $e^{-cs}$ means step shift ([[Shift in t (step times shifted function)|L9]]).
- **Trap:** Fix constants: $\frac{1}{s^2+4}=\frac12\cdot\frac2{s^2+4}\to\frac12\sin2t$.

## Rests on (study order)

[[Integration, substitution and by parts]] → [[Laplace transform, definition and existence]] → [[Transforms from the definition]] → [[Table of elementary transforms (L16 item numbers)]] → [[Quadratic formula and the discriminant]] → [[Partial Fractions]] → [[Completing the Square]]

## Unlocks

[[Solve an IVP with the Laplace transform]]

## Lecture statements

- L17 Thm 1 time shift e^{-cs}F(s)

## Practice (5)

- L16P5: $\mathcal L^{-1}\{\frac{2s-3}{s^2-4}\}$ two ways
- L17P6: An inverse with $e^{-cs}$ over $s-3$
- L17P9: $\mathcal L^{-1}$ of $e^{-cs}/s^2$ as a piecewise [[function]]
- HW7 Q1: $\mathcal L^{-1}\{\frac2{s^2+3s-4}\}$
- HW7 Q2: $\mathcal L^{-1}\{\frac{2s+2}{s^2+2s+5}\}$

## Related notes

[[Partial Fractions]]

Source: L16 section 16.3. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
