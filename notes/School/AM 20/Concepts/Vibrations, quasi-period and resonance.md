---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Complex roots]]", "[[Undetermined coefficients]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S12"]
ontology_id: "AM20.S12"
kind: "method"
lectures: [9, 11, 16]
cue: "Spring, damping, \"quasi-period\", forcing frequency equal to the natural one."
operation: "Quasi-period: roots (F1), $T_d=2\\pi/\\mu$. Resonance: guess $t(A\\cos\\omega t+B\\sin\\omega t)$ (N2 with $k=1$), or Laplace (L7). Answer for $y''+9y=12\\cos3t$, zero ICs: $y=2t\\sin3t$."
source: "L9 P9, L11 P10, L16 P10"
certified: false
generated_by: "ontology_render.py"
---

# Vibrations, quasi-period and resonance

> [!abstract] AM 20 ontology · `AM20.S12` · method · L9, L11, L16 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Spring $mu''+\gamma u'+ku=F(t)$. Light [[damping]]: [[complex roots]] $\lambda\pm i\mu$, quasi-period $T_d=2\pi/\mu$. Undamped forcing at the natural [[frequency]], $y''+\omega^2y=\cos\omega t$: resonance, the [[particular solution]] carries a factor $t$ and grows without bound.
- **Cue:** Spring, damping, "quasi-period", forcing frequency equal to the natural one.
- **Operation:** Quasi-period: roots ([[Quadratic formula and the discriminant|F1]]), $T_d=2\pi/\mu$. Resonance: guess $t(A\cos\omega t+B\sin\omega t)$ (N2 with $k=1$), or Laplace ([[Solve an IVP with the Laplace transform|L7]]). Answer for $y''+9y=12\cos3t$, zero ICs: $y=2t\sin3t$.

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]] → [[Characteristic equation, distinct real roots]] → [[Complex numbers and Euler's formula]] → [[Complex roots]] → [[Superposition]] → [[Structure of a non-homogeneous solution]] → [[Undetermined coefficients]]

## Practice (3)

- L09P9: Spring $u''+\frac14u'+2u=0$, $u(0)=2$: $u(t)$, quasi-period
- L11P10: $y''+9y=12\cos3t$, zero ICs: resonance
- L16P10: $y''+y=\cos t$, zero ICs: $Y(s)$, invert, [[behavior]]

## Related notes

[[Spring Mass Dashpot]], [[Amplitude-Phase Form of a Sinusoid]]

Source: L9 P9, L11 P10, L16 P10. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
