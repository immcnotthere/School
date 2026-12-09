---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Choose a first-order method]]", "[[Integration, substitution and by parts]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.O1"]
ontology_id: "AM20.O1"
kind: "method"
lectures: [3]
cue: "$y$ and $y'$ appear only to the first power and the $y$ term has a function of $t$ in front: \"$ty'+2y=...$\"."
given: "$y'+p(t)y=g(t)$ (maybe after dividing), possibly an IC."
find: "$y(t)$, and the interval where it is valid."
operation: "1. Canonical form: divide by the coefficient of $y'$; read off $p$, $g$. 2. $\\mu=e^{\\int p\\,dt}$ (no constant needed). 3. $(\\mu y)'=\\mu g$. 4. Integrate: $\\mu y=\\int\\mu g\\,dt+c$. 5. Divide by $\\mu$. 6. IC gives $c$. 7. Interval: largest open interval around $t_0$ where $p$ and $g$ are continuous (O2)."
formula: "$\\mu(t)=\\exp\\left(\\int p(t)\\,dt\\right)$, $\\;y=\\frac{1}{\\mu(t)}\\left[\\int\\mu(t)g(t)\\,dt+c\\right]$."
trap: "Divide by the leading coefficient FIRST ($ty'+2y$ gives $p=2/t$). $e^{2\\ln t}=t^2$, not $2t$."
formula_box: "given"
seen_on: "Exam 1 P2, Practice Exam 1 P2"
source: "L3"
certified: false
generated_by: "ontology_render.py"
---

# First-order linear, integrating factor

> [!abstract] AM 20 ontology · `AM20.O1` · method · L3 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Multiplying by $\mu(t)$ turns the left side into one [[derivative]], $(\mu y)'$.
- **Cue:** $y$ and $y'$ appear only to the first power and the $y$ term has a [[function]] of $t$ in front: "$ty'+2y=...$".
- **Given:** $y'+p(t)y=g(t)$ (maybe after dividing), possibly an IC.
- **Find:** $y(t)$, and the interval where it is valid.
- **Operation:** 1. Canonical form: divide by the coefficient of $y'$; read off $p$, $g$. 2. $\mu=e^{\int p\,dt}$ (no constant needed). 3. $(\mu y)'=\mu g$. 4. Integrate: $\mu y=\int\mu g\,dt+c$. 5. Divide by $\mu$. 6. IC gives $c$. 7. Interval: largest open interval around $t_0$ where $p$ and $g$ are [[Continuity|continuous]] ([[Interval of validity (linear first order)|O2]]).
- **Formulas:** $\mu(t)=\exp\left(\int p(t)\,dt\right)$, $\;y=\frac{1}{\mu(t)}\left[\int\mu(t)g(t)\,dt+c\right]$.
- **Trap:** Divide by the leading coefficient FIRST ($ty'+2y$ gives $p=2/t$). $e^{2\ln t}=t^2$, not $2t$.
- **Seen on:** Exam 1 P2, Practice Exam 1 P2
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]]

## Unlocks

[[Interval of validity (linear first order)]], [[Reduction of order]]

## Lecture statements

- L3 Def 1 canonical first-order linear

## On the review guide or a past exam

- Practice Exam 1 / P2 integrating factor, then the same equation as exact
- Exam 1 / P2 canonical form, integrating factor, interval, limit at 0

## Practice (27)

- L01P7: Solve $v'=9.8-0.5v$, $v(0)=0$, compute $v(4)$
- L01P8: $p'=0.3p-60$, $p(0)=100$: solve, [[behavior]], when $p=0$
- L01P13: Object thrown up at 10 m/s with drag: $v(t)$, top of flight
- L01P14: Attendance model $p'=\frac12p-100$: smallest $p_0$ for growth to 150
- L01P16: Released 300 m up with $v(0)=49$: $v(t)$, landing time
- L03P1: $y'+3y=0$, $y(0)=5$
- L03P2: $y'+2y=6$, $y(0)=1$, behavior as $t\to\infty$
- L03P3: [[General solution]] of $y'-y=e^{2t}$
- L03P4: $y'+\frac2ty=t^2$, $t>0$
- L03P5: $ty'+2y=\sin t$, $t>0$
- L03P6: $y'+(\tan t)y=\sin2t$, $y(0)=1$
- L03P7: $y'-2ty=t$, $y(0)=0$
- L03P8: Tank 200 gal, 10 lb salt, inflow 0.5 lb/gal at 4 gal/min
- L03P9: $y'+\frac12y=3+2\cos2t$, $y(0)=0$
- L03P10: $y'+\frac1{t-2}y=3$, $y(1)=1$: interval without solving, then solve
- L05P4: 500 gal pure water, brine 2 lb/gal at 5 gal/min in and out
- L05P5: Account at 5% with 1200 per year deposits
- L05P6: Drug infused at 100 mg/hr, eliminated at $k=0.2$
- L05P8: Tank 100 gal, 20 lb, in 3 gal/min, out 2 gal/min (volume changes)
- HW1 Q1: $\frac{dp}{dt}=\frac12p-a$, $p(0)=200$, $p(3)=50$: find $a$, then the solution
- HW1 Q3: Falling object $v'=9.8-v/5$, $v(0)=0$: time to 95% of the limiting [[velocity]], distance fallen
- HW2 Q1: $y'-4y=5e^t$, $y(0)=2$: solve, check, $\lim y$
- HW2 Q2: $2y'-y=5\sin2t$, $y(0)=1$: solve, check, $\lim y$
- HW2 Q3: $y'-y=4te^t$, $y(0)=1$: solve, check, $\lim y$
- HW2 Q4: $ty'+(t+1)y=t$, $y(\ln2)=1$: solve, check, $\lim y$
- HW2 Q5: $y'-\frac54y=5t+4e^t$, $y(0)=y_0$: which $y_0$ send $y\to\pm\infty$
- HW2 Q9: Salt tank, 10 min of brine then 10 min of fresh water: salt at the end

## Related notes

[[Integrating-Factor]], [[Canonical Form of a First-Order Linear ODE]], [[Linear ODE]]

Source: L3. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
