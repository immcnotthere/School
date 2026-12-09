---
type: concept
parent: "[[AM 20 Ontology]]"
prereqs: ["[[Differential equation; independent vs dependent variable]]", "[[Initial value problem and general solution]]"]
domain: math
course: "AM 20"
status: draft
aliases: ["AM20.B6"]
ontology_id: "AM20.B6"
kind: "method"
lectures: [1, 5]
cue: "A word problem with rates, tanks, temperature, drag."
given: "A tank, a cooling object, a falling body, a population."
find: "The ODE plus its initial condition."
operation: "1. Name the unknown and its units. 2. Mixing: $\\frac{dQ}{dt}=(\\text{conc in})(\\text{rate in})-\\frac{Q}{V}(\\text{rate out})$. 3. Cooling: $\\frac{du}{dt}=-k(u-T)$. 4. Falling: $m\\frac{dv}{dt}=mg-\\gamma v$ (quadratic drag: $-\\gamma v^2$). Circuit: $LQ''+RQ'+\\frac1CQ=E(t)$. Interest with deposits: $A'=rA+d$. Tank whose volume changes: $V(t)=V_0+(\\text{in}-\\text{out})t$. 5. Read off the IC. 6. Then pick a method (B8)."
trap: "Concentration out is $Q/V$, not $Q$. Units on both sides must match."
source: "L1 section 1.2, L5 sections 5.1-5.3"
certified: false
generated_by: "ontology_render.py"
---

# Build an ODE from a description (modeling)

> [!abstract] AM 20 ontology · `AM20.B6` · method · L1, L5 · hub [[AM 20 Ontology]] · certified: no

- **Means:** Translate words into "[[Rate (Physics)|rate of change]] = rate in minus rate out" or a force balance.
- **Cue:** A word problem with rates, tanks, temperature, drag.
- **Given:** A tank, a cooling object, a falling body, a [[population]].
- **Find:** The [[ODE]] plus its initial condition.
- **Operation:** 1. Name the unknown and its units. 2. Mixing: $\frac{dQ}{dt}=(\text{conc in})(\text{rate in})-\frac{Q}{V}(\text{rate out})$. 3. Cooling: $\frac{du}{dt}=-k(u-T)$. 4. Falling: $m\frac{dv}{dt}=mg-\gamma v$ (quadratic drag: $-\gamma v^2$). Circuit: $LQ''+RQ'+\frac1CQ=E(t)$. Interest with deposits: $A'=rA+d$. Tank whose volume changes: $V(t)=V_0+(\text{in}-\text{out})t$. 5. Read off the IC. 6. Then pick a method ([[Choose a first-order method|B8]]).
- **Trap:** Concentration out is $Q/V$, not $Q$. Units on both sides must match.

## Rests on (study order)

[[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]]

## Practice (18)

- L01P4: $m=4$, $\gamma=2$, $g=9.8$: write the ODE for $v$ and find [[terminal velocity]] without solving
- L01P8: $p'=0.3p-60$, $p(0)=100$: solve, [[behavior]], when $p=0$
- L01P10: Dropped from 100 m: distance $x(t)$, time to ground, impact speed
- L01P11: Verify $v=\frac{mg}{\gamma}(1-e^{-\gamma t/m})$ solves $mv'=mg-\gamma v$, $v(0)=0$
- L01P12: Measured $v=30(1-e^{-t/3})$, $m=6$: find $\gamma$ and $g$
- L01P13: Object thrown up at 10 m/s with drag: $v(t)$, top of flight
- L01P14: Attendance model $p'=\frac12p-100$: smallest $p_0$ for growth to 150
- L01P16: Released 300 m up with $v(0)=49$: $v(t)$, landing time
- L02P5: RLC circuit $L=1$, $R=3$, $C=\frac12$, $E=\cos t$: write the ODE and classify
- L03P8: Tank 200 gal, 10 lb salt, inflow 0.5 lb/gal at 4 gal/min
- L04P7: Coffee 180 F in 70 F room, 150 F after 10 min
- L05P4: 500 gal pure water, brine 2 lb/gal at 5 gal/min in and out
- L05P5: Account at 5% with 1200 per year deposits
- L05P6: Drug infused at 100 mg/hr, eliminated at $k=0.2$
- L05P8: Tank 100 gal, 20 lb, in 3 gal/min, out 2 gal/min (volume changes)
- L05P9: Quadratic drag $v'=9.8-0.1v^2$, $v(0)=0$
- HW1 Q2: $p'=rp$, population doubles in 30 days: find $r$
- HW2 Q9: Salt tank, 10 min of brine then 10 min of fresh water: salt at the end

## Related notes

[[Rate Balance (Inflow Minus Outflow)]], [[Terminal Velocity]], [[Torricelli's Law]], [[Logistic-Growth]], [[Escape Velocity]], [[AM 20 Modeling Practice - Build Your Own ODE]]

Source: L1 section 1.2, L5 sections 5.1-5.3. Generated from `AM 20 Ontology.toml`; edit the TOML, not this note.
