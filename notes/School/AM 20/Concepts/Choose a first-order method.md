---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Classify, ODE or PDE, order, linear or nonlinear]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.B8"]
ontology_id: "AM20.B8"
kind: "method"
lectures: [5]
cue: "Any first-order equation with no method named."
operation: "1. Can it be written $y'+p(t)y=g(t)$? Then integrating factor (O1). 2. Can $y'=f(t,y)$ factor as $X(t)Y(y)$? Then separable (O3). 3. Written $M\\,dx+N\\,dy=0$ with $M_y=N_x$? Exact (O4). 4. $M_y\\neq N_x$ but $(M_y-N_x)/N$ depends on $x$ only (or $(N_x-M_y)/M$ on $y$ only)? Integrating factor for exactness (O5)."
trap: "A sum like $2y+4-x$ is not a product, so not separable; it is linear."
seen_on: "L5 Example 8 (falling object, population, $y'=2y+4-x$)"
source: "L5 section 5.5"
certified: false
generated_by: "ontology_render.py"
---

# Choose a first-order method

> [!abstract] AM 20 ontology · `AM20.B8` · method · L5 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Router for first-order equations. Several may apply; any that applies works.
- **Cue:** Any first-order equation with no method named.
- **Operation:** 1. Can it be written $y'+p(t)y=g(t)$? Then integrating factor ([[First-order linear, integrating factor|O1]]). 2. Can $y'=f(t,y)$ factor as $X(t)Y(y)$? Then separable ([[Separable equations|O3]]). 3. Written $M\,dx+N\,dy=0$ with $M_y=N_x$? Exact ([[Exact equations|O4]]). 4. $M_y\neq N_x$ but $(M_y-N_x)/N$ depends on $x$ only (or $(N_x-M_y)/M$ on $y$ only)? [[Integrating factor for exactness]] ([[Integrating factor for exactness|O5]]).
- **Trap:** A sum like $2y+4-x$ is not a product, so not separable; it is [[linearity|linear]].
- **Seen on:** L5 Example 8 (falling object, [[population]], $y'=2y+4-x$)

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]]

## Unlocks

[[First-order linear, integrating factor]], [[Separable equations]], [[Exact equations]]

## Practice (1)

- HW2 Q9: Salt tank, 10 min of brine then 10 min of fresh water: salt at the end

## Related notes

[[Recognizing Which Solution Method Applies]]

Source: L5 section 5.5. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
