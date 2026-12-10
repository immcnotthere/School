---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Choose a first-order method]]", "[[Integration, substitution and by parts]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.O4"]
ontology_id: "AM20.O4"
kind: "method"
lectures: [6]
cue: "Written as \"$(\\dots)dx+(\\dots)dy=0$\"."
given: "$M(x,y)\\,dx+N(x,y)\\,dy=0$."
find: "$\\psi(x,y)=c$, maybe $c$ from an IC, maybe $dy/dx$ at a point."
operation: "1. Read off $M$, $N$. 2. Check $M_y=N_x$. 3. $\\psi=\\int M\\,dx+h(y)$. 4. $\\psi_y=N$ gives $h'(y)$; integrate. 5. Answer $\\psi(x,y)=c$. 6. IC gives $c$. 7. $dy/dx=-M/N$ at a point."
formula: "Exact when $M_y=N_x$. $\\;\\psi_x=M,\\ \\psi_y=N$."
trap: "$h'(y)$ must depend on $y$ only; if an $x$ survives, there is an algebra slip or it is not exact."
formula_box: "given"
seen_on: "Exam 1 P3, Practice Exam 1 P2(d,e)"
source: "L6"
certified: false
generated_by: "ontology_render.py"
---

# Exact equations

> [!abstract] AM 20 ontology · `AM20.O4` · method · L6 · hub [[AM 20 Ontology]] · certified: no

- **Means:** $M\,dx+N\,dy=0$ is the differential of a potential $\psi(x,y)$; solutions are level curves $\psi=c$.
- **Cue:** Written as "$(\dots)dx+(\dots)dy=0$".
- **Given:** $M(x,y)\,dx+N(x,y)\,dy=0$.
- **Find:** $\psi(x,y)=c$, maybe $c$ from an IC, maybe $dy/dx$ at a point.
- **Operation:** 1. Read off $M$, $N$. 2. Check $M_y=N_x$. 3. $\psi=\int M\,dx+h(y)$. 4. $\psi_y=N$ gives $h'(y)$; integrate. 5. Answer $\psi(x,y)=c$. 6. IC gives $c$. 7. $dy/dx=-M/N$ at a point.
- **Formulas:** Exact when $M_y=N_x$. $\;\psi_x=M,\ \psi_y=N$.
- **Trap:** $h'(y)$ must depend on $y$ only; if an $x$ survives, there is an [[algebra]] slip or it is not exact.
- **Seen on:** Exam 1 P3, Practice Exam 1 P2(d,e)
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]]

## Unlocks

[[Integrating factor for exactness]]

## Lecture statements

- L6 Def 1 exact
- L6 Thm 1 exact iff M_y = N_x

## On the review guide or a past exam

- Practice Exam 1 / P2 integrating factor, then the same equation as exact
- Exam 1 / P3 [[exact equation]], psi, slope at a point

## Practice (11)

- L06P1: Test three equations for exactness
- L06P2: $(2x+3y)dx+(3x-4y)dy=0$
- L06P3: $2xy\,dx+(x^2+3y^2)dy=0$
- L06P4: Show $x^2y^3+x^4y=c$ is an implicit solution
- L06P5: $(\cos y+y\cos x)dx+(\sin x-x\sin y)dy=0$
- L06P6: $(3x^2+4xy)dx+(2x^2+2y)dy=0$, $y(0)=3$
- L06P7: Find $b$ making the equation exact, then solve
- HW3 Q3: $(2x+3)+(2y-2)y'=0$: exact? solve
- HW3 Q4: $(2xy^2+2y)+(2x^2y+2x)y'=0$: exact? solve
- HW3 Q5: $(ax+by)\,dx+(bx+ay)\,dy=0$: [[general solution]]
- HW3 Q6: $(x+2)\sin y+(x\cos y)y'=0$ becomes exact with $\mu=xe^x$

## Related notes

[[Exact Equation]], [[Partial Derivatives]]

Source: L6. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
