---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: []
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.F5"]
ontology_id: "AM20.F5"
kind: "skill"
lectures: [3, 4, 12, 15]
cue: "Any integral; by parts when a polynomial multiplies $e^{-st}$, $\\sin$, or $\\cos$."
formula: "$\\int u\\,dv=uv-\\int v\\,du$. $\\;\\int e^{at}dt=\\tfrac1a e^{at}$. $\\;\\int\\tfrac1t dt=\\ln|t|$. $\\;e^{\\ln t}=t$ for $t>0$."
trap: "Exam 2 printed only the by-parts formula. Do not drop the $+c$ in first-order problems: it is the constant the IC fixes."
formula_box: "mixed"
source: "Review 07"
certified: false
generated_by: "ontology_render.py"
---

# Integration, substitution and by parts

> [!abstract] AM 20 ontology · `AM20.F5` · skill · L3, L4, L12, L15 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Antiderivatives needed for $\int\mu g$, separable sides, [[variation of parameters]], and Laplace from the definition.
- **Cue:** Any integral; by parts when a [[polynomial]] multiplies $e^{-st}$, $\sin$, or $\cos$.
- **Formulas:** $\int u\,dv=uv-\int v\,du$. $\;\int e^{at}dt=\tfrac1a e^{at}$. $\;\int\tfrac1t dt=\ln|t|$. $\;e^{\ln t}=t$ for $t>0$.
- **Trap:** Exam 2 printed only the by-parts [[formula]]. Do not drop the $+c$ in first-order problems: it is the constant the IC fixes.
- **On the exam sheet:** partly printed

## Unlocks

[[First-order linear, integrating factor]], [[Separable equations]], [[Exact equations]], [[Variation Of Parameters]], [[Laplace transform, definition and existence]], [[Transforms from the definition]]

## Lecture statements

- L4 Def 1 separable M(x)dx+N(y)dy=0
- L15 Def 2 Laplace transform

## Practice (7)

- L03P5: $ty'+2y=\sin t$, $t>0$
- L03P6: $y'+(\tan t)y=\sin2t$, $y(0)=1$
- L03P9: $y'+\frac12y=3+2\cos2t$, $y(0)=0$
- HW1 Q3: Falling object $v'=9.8-v/5$, $v(0)=0$: time to 95% of the limiting [[velocity]], distance fallen
- HW2 Q2: $2y'-y=5\sin2t$, $y(0)=1$: solve, check, $\lim y$
- HW2 Q4: $ty'+(t+1)y=t$, $y(\ln2)=1$: solve, check, $\lim y$
- HW2 Q6: Implicit solution of $y'=\cos^2x\cos^22y$

## Related notes

[[Basic Antiderivatives]], [[Exponential Times Trigonometric Integrals]], [[Improper Integrals]]

Source: Review 07. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
