---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Second-order linear, canonical forms, homogeneous]]", "[[Quadratic formula and the discriminant]]", "[[Solving for the constants (small linear systems)]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.S2"]
ontology_id: "AM20.S2"
kind: "method"
lectures: [7]
cue: "$ay''+by'+cy=0$ with numbers for $a,b,c$ and $b^2-4ac>0$."
given: "Constant coefficients, homogeneous, two ICs."
find: "$y(t)$; often also where $y'=0$, the min/max value, the limit as $t\\to\\infty$."
operation: "1. Write $ar^2+br+c=0$. 2. Roots (F1). 3. Real distinct: $y=c_1e^{r_1t}+c_2e^{r_2t}$. 4. $y'=c_1r_1e^{r_1t}+c_2r_2e^{r_2t}$. 5. ICs give $c_1,c_2$ (F8). 6. Readings: $y'=0$ solve for $t$ with logs; long-run limit is set by the largest root with nonzero coefficient."
formula: "$y=c_1e^{r_1t}+c_2e^{r_2t}$"
trap: "If the positive-root coefficient is 0, the limit is 0, not infinity."
formula_box: "given"
seen_on: "Exam 1 P5, Practice Exam 1 P3"
source: "L7 section 7.4"
certified: false
generated_by: "ontology_render.py"
---

# Characteristic equation, distinct real roots

> [!abstract] AM 20 ontology · `AM20.S2` · method · L7 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Guess $y=e^{rt}$ in $ay''+by'+cy=0$; $e^{rt}$ divides out leaving $ar^2+br+c=0$.
- **Cue:** $ay''+by'+cy=0$ with numbers for $a,b,c$ and $b^2-4ac>0$.
- **Given:** Constant [[coefficients]], [[homogeneous]], two ICs.
- **Find:** $y(t)$; often also where $y'=0$, the min/max value, the limit as $t\to\infty$.
- **Operation:** 1. Write $ar^2+br+c=0$. 2. Roots ([[Quadratic formula and the discriminant|F1]]). 3. Real distinct: $y=c_1e^{r_1t}+c_2e^{r_2t}$. 4. $y'=c_1r_1e^{r_1t}+c_2r_2e^{r_2t}$. 5. ICs give $c_1,c_2$ ([[Solving for the constants (small linear systems)|F8]]). 6. Readings: $y'=0$ solve for $t$ with logs; long-run limit is set by the largest root with nonzero coefficient.
- **Formulas:** $y=c_1e^{r_1t}+c_2e^{r_2t}$
- **Trap:** If the positive-root coefficient is 0, the limit is 0, not infinity.
- **Seen on:** Exam 1 P5, Practice Exam 1 P3
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]] → [[Second-order linear, canonical forms, homogeneous]] → [[Quadratic formula and the discriminant]]

## Unlocks

[[Complex roots]], [[Repeated roots]], [[Structure of a non-homogeneous solution]], [[Run it backwards, equation from its solution or roots]], [[Long-run behavior and which initial data decay]]

## Lecture statements

- L7 Def 3 homogeneous
- L7 Def 4 characteristic equation

## On the review guide or a past exam

- Practice Exam 1 / P3 distinct real roots, limit, where y' = 0
- Exam 1 / P5 distinct real roots, where y' = 0, minimum, limit

## Practice (14)

- L07P1: $y''-5y'+6y=0$
- L07P2: $y''-4y=0$, $y(0)=3$, $y'(0)=2$
- L07P3: $2y''+5y'-3y=0$
- L07P4: $y''+y'-6y=0$, $y(0)=1$, $y'(0)=-8$
- L07P6: $y''-3y'+2y=0$, $y(0)=\alpha$, $y'(0)=\beta$: when does $y\to0$
- L07P7: $4y''-4y'-3y=0$, $y(0)=1$, $y'(0)=2$
- L07P8: $y''-y'-2y=0$, $y(0)=\alpha$, $y'(0)=2$: $\alpha$ for decay
- L07P9: Distinct-real-roots [[Initial Value Problem|IVP]] with a reading of the solution
- L07P10: $y''-2ay'+(a^2-1)y=0$: for which $a$ do all solutions decay
- HW1 Q7: Values of $r$ for which $y''+y'-6y=0$ has solutions $e^{rt}$
- HW4 Q1: $2y''-3y'+y=0$, $y(0)=2$, $y'(0)=\frac12$: solve, maximum value, zero
- HW4 Q2: $4y''-y=0$, $y(0)=2$, $y'(0)=\beta$: $\beta$ so that $y\to0$
- HW4 Q3: $y''-(2\alpha-1)y'+\alpha(\alpha-1)y=0$: $\alpha$ for decay, $\alpha$ [[For all, for every|for all]] unbounded
- HW5 Q1: $y''-10y'-11y=0$, $y(0)=1+\alpha$, $y'(0)=-1$: [[Fundamental Set of Solutions|fundamental set]], $\alpha$ for decay

## Related notes

[[Characteristic Equation]], [[Constant-Coefficient Linear ODE General Solution]]

Source: L7 section 7.4. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
