---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Quadratic formula and the discriminant]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.H3"]
ontology_id: "AM20.H3"
kind: "skill"
lectures: [14]
cue: "Cubic or quartic characteristic polynomial; exam hint \"$r=1$ is a root\"."
operation: "1. List candidates. 2. Plug in until one gives 0. 3. Synthetic division. 4. Repeat or factor the quadratic. Grouping also works: $r^3-r^2+r-1=r^2(r-1)+(r-1)=(r-1)(r^2+1)$."
seen_on: "Exam 2 P1(b)"
source: "L14 section 14.2"
certified: false
generated_by: "ontology_render.py"
---

# Roots of a polynomial, rational roots and synthetic division

> [!abstract] AM 20 ontology · `AM20.H3` · skill · L14 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Candidates for rational roots of $a_nr^n+\dots+a_0$ are $\pm$(divisors of $a_0$)/(divisors of $a_n$). Test, divide out, repeat down to a quadratic.
- **Cue:** Cubic or quartic [[Characteristic Equation|characteristic polynomial]]; exam hint "$r=1$ is a root".
- **Operation:** 1. List candidates. 2. Plug in until one gives 0. 3. Synthetic division. 4. Repeat or factor the quadratic. Grouping also works: $r^3-r^2+r-1=r^2(r-1)+(r-1)=(r-1)(r^2+1)$.
- **Seen on:** Exam 2 P1(b)

## Rests on (study order)

[[Quadratic formula and the discriminant]]

## Unlocks

[[nth order constant coefficients, three cases]]

## Lecture statements

- L14 Def 1-2 characteristic polynomial Z(r)

## On the review guide or a past exam

- Exam 2 / P1 third [[order]], factor with r = 1, [[Wronskian]] at 0, constants

## Practice (5)

- L14P1: $y^{(3)}-6y''+11y'-6y=0$
- L14P5: $y^{(4)}-2y^{(3)}-13y''+14y'+24y=0$
- L14P10: $y^{(4)}-y^{(3)}+y''+9y'-10y=0$, [[behavior]]
- L16P8: $y^{(3)}-y''+y'-y=0$, three ICs, by Laplace
- HW6 Q3: $2y^{(3)}-4y''-2y'+4y=0$: [[general solution]]

Source: L14 section 14.2. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
