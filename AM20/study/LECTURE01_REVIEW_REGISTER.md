# Lecture 1 — targeted review register

**Session:** 2026-11-28. **Source:** [Lecture 1 practice problems](../files/lectures/AM20%20Lecture%2001%20-%20practice%20problems.pdf), the L1 supplementary-problem study deck, and the student's session report.

## Current evidence

Student reports that the material worked through so far feels easy and intuitive, except for fully composing the signed force-balance equation in Problem 4. In Problem 6, the student explicitly asked for the name of the zero-slope curve that is not a solution. These are targeted review items, not evidence of general difficulty with L1. Independent performance and delayed retention have not been formally assessed in this exchange. Do not infer completion of Problems 7–16 or assign a mastery percentage.

| Priority | Problem | Atomic skill | Status |
|---|---|---|---|
| 1 | P4 | Translate each physical force into a signed term and compose Newton's second-law ODE from scratch | Review / cold test |
| 2 | P6 | Distinguish a zero-slope isocline (nullcline) from an equilibrium or solution curve | Review / cold recall |
| Low | Other material attempted so far | Student reports intuitive understanding | Self-reported fluency; no new formal mastery score |

## P4 — signed force balance (atomic checkpoint C09)

Choose positive downward. Define v(t) as signed vertical velocity. Gravity is +mg; linear drag is -γv (opposes velocity, including when v is negative). Sum signed forces, rather than subtracting every force indiscriminately.

- Newton's law: m dv/dt = ΣF = mg − γv.
- Divide by m: dv/dt = g − (γ/m)v.
- With m=4 kg, γ=2 kg/s, g=9.8 m/s²: dv/dt = 9.8 − 0.5v.
- Terminal velocity: set dv/dt=0, giving v=mg/γ=19.6 m/s.

Cold drill: a 5 kg object is falling with linear drag coefficient 3 kg/s. Define a sign convention; write each force separately, form ΣF=ma, derive the ODE, and check units. Repeat with positive upward. No template during the attempt.

## P6 — zero-slope isocline versus solution

For y'=t−y, setting the right-hand side equal to zero gives y=t. This is the **zero-slope isocline (nullcline)**, not a solution curve or equilibrium solution. The candidate y(t)=t has derivative 1, while the ODE requires 0 at those points. Actual solution curves have horizontal tangents when they meet the nullcline. A nullcline is a geometric locus of zero prescribed slope, not necessarily an integral curve. For comparison, P5 y'=y−2 has the constant equilibrium y=2.

Cold drill: for y'=2t−y, locate the zero-slope isocline and determine by substitution whether it is a solution. Contrast with y'=2−y. Explain why an instantaneous zero derivative is not sufficient for equilibrium.

## Next session

Begin with the two cold drills above, then continue the supplementary problems from the student's actual stopping point. Record unaided evidence separately from self-reported fluency. Keep the generated Brain/Obsidian snapshots and existing mastery scores unchanged unless a verified attempt warrants an update.

## P7 — arithmetic slip: distributing a negative sign (2026-11-28)

Student independently chose to multiply by 2 to remove the coefficient 0.5 and multiply by dt, but reported obtaining -2 dv = (19.6 + v) dt from dv/dt = 9.8 - 0.5v. Correct equivalent forms: 2 dv = (19.6 - v) dt and -2 dv = (v - 19.6) dt. The error is failing to negate the constant when negating both sides. Method selection is appropriate; the full solution has not yet been independently verified. Arithmetic review only; no mastery score change. Cold drill: from u' = 6 - 0.25u, clear the decimal and rewrite with a positive u coefficient; check by reversing the operation before integrating.

### P7 — root conceptual/procedural blocker: recognizing the purpose of separation (2026-11-28)

Student identified the deeper issue: after reaching -2 dv = (v - 19.6) dt, they did not recognize what made the equation unsuitable for direct integration, so they could not direct their algebra toward a useful form. This is distinct from the earlier sign-distribution slip; it is a method-execution/goal-recognition weakness, not simply arithmetic.

Direct integration leaves -2v = ∫v(t) dt - 19.6t + C, with the unknown function still inside an integral. The left is integrable with respect to v; the right contains an unknown function of t. Separate to obtain -2/(v - 19.6) dv = dt (v ≠ 19.6); both integrands are now explicitly known functions of their respective integration variables. Check the excluded equilibrium separately.

Recognition heuristic: before integrating, identify the integration variable on each side, ask whether the integrand is explicitly known in that variable, and identify any unknown cross-variable dependence. Use this to choose the next algebraic operation, not merely a memorized separation recipe.

Cold retest: given dy = (y+3) dx, explain why direct integration does not solve the equation, identify the obstruction, and choose the next algebraic step without prompting. Review priority: conceptual/procedural recognition (B06/B07), alongside the distinct arithmetic issue. Student articulated the root cause after explanation; independent transfer remains untested. No mastery score change.

## P9 — conceptual review: meaning of equilibrium stability (2026-11-28)

Student finds the language of stability awkward when applied to mathematical functions and initially wondered whether instability means growth of the derivative. Review stability as a property of an equilibrium relative to nearby trajectories under perturbations of initial conditions, not an intrinsic property of an isolated function or the magnitude of its derivative. Distinguish Lyapunov stability (remaining nearby), asymptotic stability (remaining nearby and converging), and instability (failure of stability). Practice phase-line sign analysis for y'=y(3-y), then transfer to fresh examples including semistability. Morning drill scheduled for November 29, approximately 8 a.m. Pacific. Independent retention not yet tested; no mastery score change.

### P9 — additional notation and recognition drills

- Autonomous ODE: recognize y'=f(y) as a rule with no explicit dependence on t; contrast with y'=f(t,y), e.g. P6. Explain why y(3-y) qualifies even though y itself depends on t.
- Triple-bar notation (≡): in the equilibrium context, y(t) ≡ 0 means y(t)=0 identically for every t in the solution interval, not just at a single time. Contrast y(t₀)=0 with y(t)≡0; verify constant equilibrium candidates by substitution. The symbol can have other meanings in other mathematical contexts.
- Cold drill: identify autonomous versus non-autonomous examples, read the triple-bar notation aloud, and explain its relation to equilibrium and stability. No mastery score change.

### P9 — dependency: state and state-variable recognition (2026-11-29)

Dependency chain: dependent/independent variable → state variable and state → explicit versus implicit time dependence → autonomous ODE → equilibrium → stability.

State: the value(s) of the modeled variables at an instant that, together with the evolution law (and time for a non-autonomous model), suffice to determine future evolution when the IVP has a unique solution. Distinguish the state variable y, the state value y(t₀), independent variable t, derivative y', parameter, and evolution law. In a first-order scalar model, one state variable suffices; in a first-order system the state can be a vector.

Cue → interpretation → consequence: dy/dt identifies the dependent variable and time; inspect the entire right-hand side for explicit t after simplification; if it can be written f(y), the equation is autonomous. y(t) still varies with t. A constant RHS is also autonomous. Do not infer autonomy from recursion or the ability to solve for constants.

Assessment: student correctly selected the autonomous example but gave an incorrect explanation involving constants and recursion, then asked what 'state' means. Drill state recognition before retrying autonomy; no mastery change. Use unfamiliar notation, not just y(t).

Study method: separate declarative knowledge (meaning), procedural knowledge (operation), conditional knowledge (when/why), and symbol sense (recognition of structure and interpretation). Cue recognition should trigger a justified inference, not merely a memorized visual pattern. Reference: Abraham Arcavi, Symbol Sense: Informal Sense-Making in Formal Mathematics (1994), https://weizmann.elsevierpure.com/en/publications/symbol-sense-informal-sense-making-in-formal-mathematics/. This is a supplemental teaching framework, not a claim about the lecture's terminology.

Cold drill: given dP/dt = 0.3P - 60 and P(0)=100, identify state variable, initial state, independent variable, derivative, and governing law before classifying autonomy. Then vary notation and use explicit time dependence. Keep generated notes and graph unchanged; this dependency is recorded in the study register.
