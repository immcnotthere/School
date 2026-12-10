---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Quadratic formula and the discriminant]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.F3"]
ontology_id: "AM20.F3"
kind: "skill"
lectures: [9, 19]
cue: "Complex roots (L9, L14) or complex eigenvalues (L19)."
formula: "$e^{i\\theta}=\\cos\\theta+i\\sin\\theta$. $\\;e^{(\\lambda+i\\mu)t}=e^{\\lambda t}(\\cos\\mu t+i\\sin\\mu t)$. Unit circle: $\\cos0=1,\\ \\sin0=0,\\ \\cos\\tfrac\\pi2=0,\\ \\sin\\tfrac\\pi2=1,\\ \\cos\\pi=-1$. Division: multiply top and bottom by the conjugate."
trap: "At $t=0$ every $\\cos$ is 1 and every $\\sin$ is 0. That is what makes initial conditions easy; lost points on unit-circle values before."
formula_box: "memorize"
source: "Review 01"
certified: false
generated_by: "ontology_render.py"
---

# Complex numbers and Euler's formula

> [!abstract] AM 20 ontology · `AM20.F3` · skill · L9, L19 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $i^2=-1$. A complex exponential splits into a real oscillation times a growth factor.
- **Cue:** [[Complex roots]] ([[Shift in t (step times shifted function)|L9]], L14) or [[complex eigenvalues]] (L19).
- **Formulas:** $e^{i\theta}=\cos\theta+i\sin\theta$. $\;e^{(\lambda+i\mu)t}=e^{\lambda t}(\cos\mu t+i\sin\mu t)$. [[Unit circle]]: $\cos0=1,\ \sin0=0,\ \cos\tfrac\pi2=0,\ \sin\tfrac\pi2=1,\ \cos\pi=-1$. Division: multiply top and bottom by the [[conjugate]].
- **Trap:** At $t=0$ every $\cos$ is 1 and every $\sin$ is 0. That is what makes [[Initial Value Problem|initial conditions]] easy; lost points on unit-circle values before.
- **On the exam sheet:** memorize, not printed

## Rests on (study order)

[[Quadratic formula and the discriminant]]

## Unlocks

[[Complex roots]], [[Complex eigenvalues]]

## Practice (4)

- L13P7: $\sin t$, $\cos t$, $\sin(t+\pi/4)$
- L14P2: $y^{(3)}-y=0$ (cube roots of 1)
- HW6 Q6: $\mathcal L\{\frac{e^{ibt}+e^{-ibt}}2\}$ by [[linearity]], then Euler to match Q5
- HW8 Q2: $x'=\begin{pmatrix}1&i\\-i&1\end{pmatrix}x$: [[general solution]]

## Related notes

[[Euler's Formula]], [[Complex Number Arithmetic]], [[Division of Complex Numbers]], [[Real and Imaginary Parts of a Complex Exponential]], [[Conjugate Root Pairs Theorem]]

Source: Review 01. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
