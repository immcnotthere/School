---
schema_version: 1
document_id: AM20-L17-register
course: AM20
lecture: 17
kind: review_register
timezone: America/Los_Angeles
learning_events:
  - event_id: AM20-L17-20261130-001
    event_type: definition_recall
    logged_at: "2026-12-01T01:06:41.880Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: unit_step_definition_and_discrimination
    checkpoint_ids: [L17-R01, L17-D01, L17-D02, L17-D03, L17-D04]
    prerequisite_ids: [L17-D01, L17-D02]
    downstream_ids: [L17-R02, L17-R03, L17-R04, L17-R05, L17-R06, L17-R07, L17-R08, L17-R09, L17-R10, L17-R11]
    prompt: "State the unit step definition in words and mathematics and interpret c."
    response: "So a unit step function is a function that goes up by constant increments? first. Second. Heaviside is one such that you essentially turn the domain into a binary switch with 0<t<c is 0 and c<_t is 1 so basically everything after a certain point is regarded as 1 and c becomes the object of interest as it defines the thereshold of two different behaviors"
    assistance: prior_instruction
    outcome: partially_correct
    evidence_scope: same_session_recall
    cognitive_nodes: [T3, I1, P3]
    diagnosis_status: tentative
    observed_errors: [category_conflation, omitted_domain_boundary]
    failure_mechanism: null
    observed_strengths: [binary_behavior, threshold_interpretation]
    insight: "Threshold and binary behavior recalled; staircase behavior and terminology conflated."
    remediation: "Retrieve four definitions separately, classify examples, and establish unit step–Heaviside equivalence."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-002
    event_type: conceptual_insight
    logged_at: "2026-11-30T17:13:20.170-08:00"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: heaviside_algebraic_gating
    checkpoint_ids: [L17-D03, L17-D04]
    prerequisite_ids: [L17-D01, L17-D02]
    downstream_ids: [L17-R02, L17-R03, L17-R04, L17-R07, L17-R08, L17-R09, L17-R10, L17-R11]
    prompt: null
    response: "Ah so it's just a way of producing a linear short hand for binary switches and the effect is just a piecewise flip on or off and we can now cite it?"
    assistance: prior_explanation
    outcome: conceptual_progress
    evidence_scope: self_explanation
    cognitive_nodes: [T3, I1, I3]
    diagnosis_status: tentative
    observed_errors: [linear_vs_algebraic_terminology]
    failure_mechanism: null
    observed_strengths: [conditional_abstraction, reusable_mathematical_object]
    insight: "Recognizes conditional behavior as an algebraic object; when versus what."
    remediation: "Construct a pulse independently, then distinguish gating from delay and retest definitions."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-003
    event_type: application_attempt
    logged_at: "2026-11-30T17:56:49.384-08:00"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: scaled_rectangular_pulse
    checkpoint_ids: [L17-R02, L17-R03]
    prerequisite_ids: [L17-D03, L17-D04]
    downstream_ids: [L17-R04, L17-R05]
    prompt: "Construct a pulse that activates at t=4, deactivates at t=9, and has height 6."
    response: "uh idk how to manage the height \nBut h(t)=6(u_4-u_9)?"
    assistance: prior_instruction
    outcome: correct
    evidence_scope: same_session_application
    cognitive_nodes: [I1, I3, E1]
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: [switch_cancellation, scalar_amplitude_scaling, correct_composition]
    insight: "Despite expressed uncertainty about height, learner correctly applied scalar multiplication to a pulse without a procedural hint specific to amplitude. Prior pulse construction was explained. Confidence and accuracy diverged; no demonstrated scaling error."
    remediation: "Cold retest pulse with different start, stop, and amplitude; then construct general step functions using signed changes."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-005
    event_type: evaluation_attempt
    logged_at: "2026-12-01T02:08:15.505Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: cumulative_activation
    checkpoint_ids: [L17-R04, L17-R04a]
    prerequisite_ids: [L17-D03, L17-D04, L17-D05]
    downstream_ids: [L17-R04b]
    prompt: "Evaluate f(t)=4u_3(t)+5u_6(t) at t=1,4,8 and explain why."
    response: "I get the concept, it's 0,4,9 make sure that concept is marked individual in the work flow"
    assistance: prior_instruction
    outcome: correct_values
    evidence_scope: same_session_application
    cognitive_nodes: [I1, E1, E2]
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: [cumulative_activation, correct_interval_evaluation]
    insight: "All three outputs correct without a procedural hint on the specific exercise. Explicit reasoning was requested but not supplied; signed-jump construction and delayed retention remain separately unassessed."
    remediation: "Retest cumulative evaluation with a negative coefficient; then reverse the operation to construct signed jumps from target levels."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-006
    event_type: construction_attempt
    logged_at: "2026-12-01T02:10:28.793Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: signed_jump_construction
    checkpoint_ids: ["L17-R04b"]
    prerequisite_ids: ["L17-R04a","L17-D05"]
    downstream_ids: ["L17-R04c","L17-R05"]
    prompt: "Construct a step function with levels 2,8,5 and thresholds 0,3,6."
    response: "ah 2u_0,6u_3,-3u_6"
    assistance: prior_instruction
    outcome: correct
    evidence_scope: same_session_application
    cognitive_nodes: [I1, E1, E2]
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: ["baseline_representation","positive_jump","negative_jump"]
    insight: "Correct coefficients and thresholds; summation implicit in listed terms."
    remediation: "Retest construction on new levels."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-007
    event_type: self_report
    logged_at: "2026-12-01T02:10:28.793Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: zero_threshold_simplification
    checkpoint_ids: ["L17-R04c"]
    prerequisite_ids: ["L17-D03","L17-R04b"]
    downstream_ids: ["L17-R05"]
    prompt: null
    response: "include the simplification as a step I missed log"
    assistance: explanation_after_attempt
    outcome: simplification_not_independently_identified
    evidence_scope: self_report
    cognitive_nodes: []
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: []
    insight: "Learner reports missing simplification u_0(t)=1 on t>=0. Original construction is mathematically correct; this is an omitted simplification, not an incorrect answer."
    remediation: "Simplify expressions containing u_0 independently; distinguish u_0 from u_c for c>0."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-008
    event_type: definition_recall
    logged_at: "2026-12-01T02:10:28.793Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: laplace_integral_definition
    checkpoint_ids: ["L17-R05"]
    prerequisite_ids: []
    downstream_ids: ["L17-R06","L17-R07"]
    prompt: "Recall the general definition of the Laplace transform expressed as an integral."
    response: "The general def of the laplace transform I don't know at all"
    assistance: prior_instruction
    outcome: not_recalled
    evidence_scope: same_session_recall
    cognitive_nodes: []
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: []
    insight: "Learner explicitly reports inability to recall definition; no evidence distinguishing absent knowledge from retrieval failure."
    remediation: "Teach integral definition, symbols, bounds and kernel; then retrieve without notes."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-009
    event_type: definition_component_recall
    logged_at: "2026-12-01T02:28:57.233Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: laplace_definition_components
    checkpoint_ids: [L17-R05]
    prerequisite_ids: []
    downstream_ids: [L17-R06, L17-R07]
    prompt: "Recall kernel, bounds, and integration variable."
    response: "we multiply f(t) by the weighting kernel of e^-st which is remarkably like stats132/the gen sol of dif equations int bounds are 0 to inf. we integrate w/ respect to the original iv t"
    assistance: prior_instruction
    outcome: correct_components
    evidence_scope: same_session_cued_recall
    cognitive_nodes: [T2, T3, I1]
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: [kernel_recall, bounds_recall, integration_variable_recall, cross_course_association]
    insight: "All three components recalled after instruction; complete unprompted formula and delayed retention not tested."
    remediation: "Apply definition to unit step, then retrieve entire formula independently."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-010
    event_type: conceptual_question
    logged_at: "2026-12-01T02:28:57.233Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: transform_information_and_domain
    checkpoint_ids: [L17-R05]
    prerequisite_ids: []
    downstream_ids: []
    prompt: null
    response: "I wanna ask how we're allowed to move from one position of value changing and we're just allowed to introduce a new value that the function varies on, which feels like information loss. Also what about the behavior of the function for -inf? like idk. I think if you answer we'll be here for an hour on talking about ntohing and we should prioritze just getting past but wanna say that I'm curious about that. Also log my progress"
    assistance: none
    outcome: not_assessed
    evidence_scope: learner_question
    cognitive_nodes: [I2, M3]
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: [information_preservation_question, domain_awareness, study_priority_regulation]
    insight: "Learner asks about injectivity/inversion, introduction of transform parameter, and exclusion of negative time; elects to defer deeper investigation to prioritize exam."
    remediation: "Post-exam investigate uniqueness up to almost-everywhere equality under appropriate hypotheses, parameterized integrals, and unilateral versus bilateral transforms."
    retest_due: null
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-011
    event_type: application_attempt
    logged_at: "2026-12-01T02:52:56.379Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: heaviside_integral_support
    checkpoint_ids: ["L17-R05","L17-R06a"]
    prerequisite_ids: ["L17-D03","L17-R05"]
    downstream_ids: ["L17-R06b"]
    prompt: "Simplify the Laplace integral of u_c by reconsidering bounds and integrand."
    response: "we end up int only u for the values it's real, but uh what is the heuristic for using the L?"
    assistance: prior_instruction
    outcome: partial_conceptual_answer
    evidence_scope: same_session_application
    cognitive_nodes: [T3, I1]
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: ["support_restriction_intuition"]
    insight: "Recognized restriction to active support in broad terms; did not explicitly state integral from c to infinity or remove u_c before explanation. Real-valuedness is not the criterion; nonzero support is."
    remediation: "Independently write the restricted integral."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-012
    event_type: application_attempt
    logged_at: "2026-12-01T02:52:56.379Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: exponential_antiderivative
    checkpoint_ids: ["L17-R06b"]
    prerequisite_ids: ["L17-R05"]
    downstream_ids: ["L17-R06c"]
    prompt: "Integrate exp(-st) with respect to t treating s as constant."
    response: "Initial: 1/st?; after general rule hint: e^-st/-s"
    assistance: procedural_hint
    outcome: correct_after_hint
    evidence_scope: same_session_application
    cognitive_nodes: [E1, E2]
    diagnosis_status: tentative
    observed_errors: ["initial_antiderivative_error"]
    failure_mechanism: null
    observed_strengths: ["correct_rule_instantiation_after_hint"]
    insight: "Initial incorrect antiderivative; recovered after exponential integration rule and substitution were provided. Constant of integration omitted in shorthand, not consequential to definite integral."
    remediation: "Cold integrate exponential with a symbolic constant; distinguish integration variable from parameter."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-013
    event_type: application_attempt
    logged_at: "2026-12-01T02:52:56.379Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: improper_integral_evaluation
    checkpoint_ids: ["L17-R06c"]
    prerequisite_ids: ["L17-R06b"]
    downstream_ids: ["L17-R06d","L17-R07"]
    prompt: "Given evaluated-bound expression and s>0, simplify the unit step transform."
    response: "e^-sc/s?"
    assistance: procedural_scaffold
    outcome: correct_final_expression
    evidence_scope: same_session_application
    cognitive_nodes: [E1, E2]
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: ["correct_final_expression"]
    insight: "Correct final transform; upper-limit behavior was not independently verbalized and s>0 was supplied."
    remediation: "Evaluate from antiderivative without scaffold and justify convergence."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-014
    event_type: application_attempt
    logged_at: "2026-12-01T02:52:56.379Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: direct_step_transform_and_scalar_linearity
    checkpoint_ids: ["L17-R06d","L17-R06e"]
    prerequisite_ids: ["L17-R06c","L17-D05"]
    downstream_ids: ["L17-R07"]
    prompt: "Find transforms of u_4(t) and 6u_4(t) using derived formula."
    response: "log\nSo it's \ne^-4s/s & 6(e^-4s)/s"
    assistance: prior_instruction
    outcome: correct
    evidence_scope: same_session_application
    cognitive_nodes: [E1, E2]
    diagnosis_status: tentative
    observed_errors: []
    failure_mechanism: null
    observed_strengths: ["threshold_substitution","scalar_linearity"]
    insight: "Both direct substitution and scalar multiplication correct without further hint. Same-session application, not delayed mastery. Convergence condition not independently stated."
    remediation: "Retest both with new thresholds and signed scalars, then transform a pulse by linearity."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
  - event_id: AM20-L17-20261130-015
    event_type: application_attempt
    logged_at: "2026-12-01T02:59:59.733Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: laplace_additive_linearity
    checkpoint_ids: [L17-R06f]
    prerequisite_ids: [L17-R02, L17-R06d, L17-R06e]
    downstream_ids: [L17-R07]
    prompt: "Transform 5[u_3(t)-u_7(t)]."
    response: "Initial: 5(e^-s4)/s?; after linearity scaffold: log\nso isn't it 5e^-3s/s -5e^-7s/s?"
    assistance: procedural_scaffold
    outcome: correct_after_hint
    evidence_scope: same_session_application
    cognitive_nodes: [P3, E1, E2]
    diagnosis_status: tentative
    observed_errors: [combined_thresholds_into_single_exponent]
    failure_mechanism: null
    observed_strengths: [scalar_retention, correct_termwise_transform_after_scaffold]
    insight: "Initial expression collapsed two switches into one exponent with value 4. Duration substitution is a plausible interpretation, not confirmed by learner. Corrected both terms after additive linearity was explicitly demonstrated."
    remediation: "Cold transform a new pulse or multilevel step function; preserve each threshold and signed coefficient separately."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
---

# AM 20 — Lecture 17: The unit step function and translation

> **START HERE for Lecture 17 review.** Current semester sources: [lecture notes](../files/lectures/AM20%20Lecture%2017%20-%20The%20unit%20step%20function%20and%20translation.pdf) and [supplementary problems](../files/lectures/AM20%20Lecture%2017%20-%20practice%20problems.pdf). Both PDFs were retrieved from School and their six pages of text streams inspected on November 30, 2026. Mathematical layout was reconstructed from text streams; no visual rendering was available. Do not use the older S26 Lecture 17 spring-mass notes as the source for this lecture.
>
> **Exam relevance:** prerequisite/insurance review only; student reports Midterm 3 consists of three problems from L18–19. Proposed initial time budget: 30–45 minutes, expandable if cold performance warrants it.
>
> **Baseline evidence:** no lecture-specific cold attempt or verified mastery was located in the inspected L17 records. All checkpoints below are unassessed; the listed pitfalls are anticipated diagnostic targets, not attributed student mistakes. No changes to generated scores.

## 1. Central objective

Represent functions that change at a specified time, transform them into the Laplace domain, and recover delayed or piecewise functions by inverse Laplace transforms. The key decision is distinguishing translation in t from translation in s.

### Definition: unit step (Heaviside) function

$$
u_c(t)=\begin{cases}0,&0\le t<c,\\1,&t\ge c.\end{cases}
$$

The subscript c is the activation time; u_c(t) is the multiplier. At t=c it equals 1 under the lecture's convention. On t≥0, u_0(t)=1 and 1-u_0(t)=0.

### Two translations (lecture §§17.4–17.5)

If F(s)=L{f(t)}, then

$$
\mathcal L\{f(t-c)u_c(t)\}=e^{-cs}F(s),\qquad
\mathcal L^{-1}\{e^{-cs}F(s)\}=f(t-c)u_c(t).
$$

For c>0, this delays activation by c and shifts the entire original function right, with zero before the delay. If F(s) exists for s>a, the delayed transform exists for s>a.

$$
\mathcal L\{e^{ct}f(t)\}=F(s-c),\qquad
\mathcal L^{-1}\{F(s-c)\}=e^{ct}f(t).
$$

This shifts the Laplace-domain argument, not the activation time. The convergence region shifts to s>a+c under the stated hypotheses.

| Cue | Operation | Result |
|---|---|---|
| u_c(t) | Transform the step | e^(-cs)/s |
| f(t-c)u_c(t) | Translation in time | e^(-cs)F(s) |
| e^(-cs)F(s) | Invert then delay | f(t-c)u_c(t) |
| e^(ct)f(t) | Translation in s | F(s-c) |
| F(s-c) | Invert s-shift | e^(ct)f(t) |
| g(t)u_c(t), unshifted argument | Rewrite g(t) as h(t-c), h(v)=g(v+c) | e^(-cs)H(s) |

**Key distinction:** u_c(t)g(t) is generally not the same as u_c(t)g(t-c).

## 2. Dependency and retrieval map

- Function evaluation, piecewise functions, inequalities, graph endpoints
  - unit step definition → pulses → signed jumps → piecewise/step conversion
- Laplace definition, improper integral, linearity and basic transform pairs
  - step transform → translation in t → inverse time shift
- Algebra, completing the square, trigonometric identities
  - translation in s → shifted sine/cosine inverses → combined shifts
- Laplace derivative formulas and initial conditions
  - transformed IVP → partial fractions → inverse transform → delayed response and verification

Supporting transform pairs (retrieval targets, not evidence of mastery):

$$
1\leftrightarrow\frac1s,\quad
t^n\leftrightarrow\frac{n!}{s^{n+1}},\quad
e^{at}\leftrightarrow\frac1{s-a},\quad
\sin(bt)\leftrightarrow\frac b{s^2+b^2},\quad
\cos(bt)\leftrightarrow\frac s{s^2+b^2}.
$$

For an IVP, L{y'}=sY-y(0) and L{y''}=s²Y-sy(0)-y'(0).

## 3. Source-aligned lecture inventory

| Source location | Actual lecture task / topic |
|---|---|
| p.1 | Exponential-order condition; definition of unit step; sketch u_c and 1-u_c |
| p.2 | Example pulse u_π-u_(2π); piecewise constant functions represented by successive jumps |
| p.3 | Example levels 2,5,-1,1 changing at 0,4,7,9; signed jumps; direct derivation of L{u_c}; transform of the piecewise constant example |
| p.4 | Translation in t, theorem and substitution proof; sin(t) with added delayed cosine at π/4 |
| p.5 | Invert (1-e^(-2s))/s²; translation in s and proof |
| p.6 | Invert 1/(s²-4s+5); compare the two shifts; work examples c=0, L{t²e^(3t)}, inverse e^(-3s)/(s²+4) |

## 4. Supplementary problem inventory (all ten)

Use these exact prompt objectives before consulting answer checks. Some prompts are paraphrased to compensate for PDF text extraction; page numbers are PDF pages, not a substitute for the original.

| Problem | Source pp. | Prompt / objective | Knowledge checkpoint IDs |
|---|---|---|---|
| 1 | 1 | Write u_2(t)-u_5(t) piecewise and sketch | R01–R03 |
| 2 | 1–2 | Convert levels 0,4,0 with switches at 3,6 into steps and transform | R03–R06 |
| 3 | 2 | Compute L{u_4(t)} directly and relate to theorem | R05–R07 |
| 4 | 2 | Transform (t-3)²u_3(t) | R07–R08 |
| 5 | 2–3 | Transform sin(t)u_π(t) | R09–R10 |
| 6 | 3 | Invert e^(-2s)/(s-3), write piecewise | R11 |
| 7a–b | 3–4 | Invert (s-1)/(s²-2s+5) and 1/(s²+4s+8) | R12–R14 |
| 8 | 4 | Invert e^(-3s)(s+1)/((s+1)²+9), write piecewise | R14–R15 |
| 9 | 5 | Invert (3-e^(-4s))/s², write piecewise and check | R11,R16 |
| 10 | 5–6 | Solve y''+4y=u_π(t), y(0)=y'(0)=0; verify | R17–R20 |

## 5. Ranked atomic review queue

All statuses are **UNASSESSED** as of 2026-11-30. Rank indicates pedagogical dependency/complexity, not measured difficulty. Priority applies to the L17 review; L17 itself is not confirmed exam content.

| ID | Problems | Cold task | Stage / subnode | Knowledge type |
|---|---|---|---|---|
| L17-R01 | 1 | Define u_c(t); evaluate before, at, after c | T3 semantic grounding | Concept |
| L17-R02 | 1 | Determine activation/off intervals of u_a-u_b for a<b | I1 relational integration | Principle |
| L17-R03 | 1–2 | Construct a graph/piecewise representation from step expressions | E1/E3 instantiation, expression | Procedure |
| L17-R04 | 2 | Convert piecewise constants into signed jump coefficients | I2/P3 elaboration, selection | Rule |
| L17-R05 | 2–3 | Retrieve definition of Laplace and explain step's lower integration bound | T4/I2 interpretation, elaboration | Concept/principle |
| L17-R06 | 2–3 | Compute improper integral from c to infinity for s>0 | E2 transformation | Procedure |
| L17-R07 | 3–4 | State and justify the time translation theorem with substitution T=t-c | I2/P2 elaboration, generation | Principle |
| L17-R08 | 4 | Match (t-c)^n u_c to f(t-c), retrieve factorial transform | E1 instantiation | Procedure |
| L17-R09 | 5 | Distinguish sin(t)u_π from sin(t-π)u_π | T2/T4 parsing, interpretation | Concept |
| L17-R10 | 5 | Rewrite sin(t) as -sin(t-π) and transform | P3/E2 selection, transformation | Rule/procedure |
| L17-R11 | 6,9 | Invert delayed transform: remove delay factor, invert F, replace every t by t-c, multiply by step | P4/E1/E2 decomposition, instantiation, transformation | Procedure |
| L17-R12 | 7 | Distinguish exp(ct) time multiplier from time delay | I3/P3 abstraction, selection | Principle |
| L17-R13 | 7 | Complete square and identify a and b in (s-a)²+b² | E2/E1 transformation, instantiation | Procedure |
| L17-R14 | 7–8 | Normalize numerator to sine/cosine transform and infer exponential sign | E1/E2 instantiation, transformation | Procedure |
| L17-R15 | 8 | Apply both shifts in correct order; shift exponent AND trig argument | P4/E2 decomposition, transformation | Rule/plan |
| L17-R16 | 9 | Split delayed/non-delayed terms; evaluate resulting pieces and boundary | P4/E3/M2 decomposition, expression, evaluation | Procedure |
| L17-R17 | 10 | Transform y''+4y with initial conditions and solve for Y | E1/E2 instantiation, transformation | Procedure |
| L17-R18 | 10 | Separate e^(-πs), decompose remaining rational transform | P4/E2 decomposition, transformation | Procedure |
| L17-R19 | 10 | Invert rational part, delay response, express as piecewise solution | E2/E3 transformation, expression | Procedure |
| L17-R20 | 10 | Verify ODE away from switch, initial conditions, continuity of y and y' at switch | M2 evaluation | Principle/procedure |

Cognitive labels refer to the provisional Translation–Integration–Planning–Execution taxonomy; several operations can participate in one checkpoint. Diagnose a specific failed operation before assigning a failure mechanism. This mapping is a teaching hypothesis, not a validated taxonomy or a performance score.

## 6. High-value counterexamples and anticipated failure cues

| Mistake to test | Distinguishing question | Remediation |
|---|---|---|
| Treat u_c as continuously growing | What are u_3(2), u_3(3), u_3(5)? | Piecewise definition and boundary |
| Use absolute levels rather than jumps | Levels 2,5,-1: which coefficients produce 5 and -1? | New minus old, cumulative check |
| Confuse t with s translation | Compare e^(-3s)F(s) to F(s-3) | Identify factor vs argument |
| Apply time shift without rewriting g(t) | Does sin(t)u_π equal sin(t-π)u_π? | Substitute T=t-c and simplify |
| Forget delayed argument or activation | Evaluate inverse before c, at c, after c | Delay both argument and support |
| Wrong exponential sign | For (s+2)²+4, what is a? | Match s-a, not visual sign |
| Miss sine numerator scaling | What is L{sin 2t}? | Normalize numerator |
| Shift only one part of product | Replace t throughout e^(-t)cos(3t) | Parenthesize and substitute globally |
| Confuse response amplitude with forcing | What does the forcing equal after its switch? | Verify transformed IVP directly |
| Treat y'' as necessarily defined at a forcing jump | What continuity does this piecewise IVP require? | Check y,y' continuity and ODE on open intervals |

## 7. Worked heuristics (use only after a cold attempt)

### Piecewise constants: use changes, not levels

For the lecture's example with values 2,5,-1,1 and switch times 0,4,7,9,

$$h(t)=2+3u_4(t)-6u_7(t)+2u_9(t).$$

Each coefficient is the new value minus the old value; earlier jumps remain active. Therefore

$$H(s)=\frac{2+3e^{-4s}-6e^{-7s}+2e^{-9s}}{s}.$$

### Derivation of time translation

Because u_c is zero before c, use substitution T=t-c:

$$
\int_c^\infty e^{-st}f(t-c)\,dt
=e^{-sc}\int_0^\infty e^{-sT}f(T)\,dT=e^{-sc}F(s).
$$

This explains both the exponential factor and the shift of the integration domain.

### Inverse Laplace decision tree

1. Is there an exponential factor e^(-cs)? Isolate it and retain c; do not confuse with a rational denominator shift.
2. Simplify the remaining rational function, split by linearity and partial fractions if appropriate.
3. Complete the square for irreducible quadratics; match the base sine/cosine numerator and s-shift.
4. Invert the non-delay factor.
5. If delayed, replace every t by t-c and multiply by u_c.
6. Check zero before activation, value after activation, and transform or ODE as appropriate.

## 8. Supplemental answer checks (closed until attempted)

| Problem | Check |
|---|---|
| 1 | 0 for 0≤t<2; 1 for 2≤t<5; 0 for t≥5 |
| 2 | 4u_3-4u_6; 4(e^(-3s)-e^(-6s))/s |
| 3 | e^(-4s)/s, s>0 |
| 4 | 2e^(-3s)/s³, s>0 |
| 5 | -e^(-πs)/(s²+1), s>0 |
| 6 | e^(3(t-2))u_2(t); zero before 2 |
| 7a | e^t cos(2t) |
| 7b | (1/2)e^(-2t)sin(2t) |
| 8 | e^(-(t-3))cos(3(t-3))u_3(t) |
| 9 | 3t-(t-4)u_4; 3t before 4, 2t+4 after |
| 10 | (1/4)(1-cos(2(t-π)))u_π(t) = (1/4)(1-cos(2t))u_π(t) |

For P10 the transformed solution is Y=e^(-πs)/(s(s²+4)). The decomposition of the rational part is (1/4)/s-(1/4)s/(s²+4). The response is zero before π; after π, y''+4y=1. Both y and y' agree continuously at π. The classical second derivative need not exist at the jump itself.

## 9. Today's teaching / assessment protocol

- Begin with P1 cold, then P2; move quickly if definition and jump construction are independently demonstrated.
- Prioritize P5 (rewrite before translating), P7 (s-translation), P8 (combined translation), P10 (full IVP). Use P3, P4, P6 and P9 to isolate failures or confirm independent fluency.
- One prompt at a time. Do not reveal answer checks before an attempt.
- Upon failure, test the preceding knowledge component separately; give the smallest useful hint and return to a fresh equivalent problem.
- Allocate 30–45 minutes initially. If incomplete, note remaining checkpoints and return to confirmed L18–19 material rather than exhausting the study budget on insurance.
- Keep source exercise IDs separate from generated transfer drills. Never mark solved after reading or following a worked answer.
- Retest independent recall after a delay; same-session passes are not retained mastery.

## 10. Attempt metadata (append real attempts only)

| Field | Required recording |
|---|---|
| Date/time | Actual local timestamp (Pacific); distinguish response time, estimated time, and Git commit time |
| Problem | Source problem number and substep or generated drill ID |
| Checkpoint | One or more L17-R IDs |
| Response | Verbatim or faithfully transcribed learner response |
| Assistance | None / cue / procedural hint / explained only |
| Outcome | Independent correct / partially correct / incorrect / not attempted |
| Cognitive diagnosis | Stage and subnode, if localized by evidence |
| Knowledge component | Fact, concept, principle, procedure, strategy or other explicit target |
| Mechanism | Unknown until tested; distinguish retrieval, absent knowledge, misconception, discrimination, application and fluency |
| Remediation | Specific next exercise or prerequisite |
| Retest | Proposed date and later cold result |
| Duration | Actual elapsed time only if recorded; otherwise unknown |

### Attempt log

Attempt records are stored in the YAML frontmatter (learning_events). See [logging schema](LEARNING_EVENT_SCHEMA.md).

## Immediate next question

**Supplement Problem 1:** Without notes, write $h(t)=u_2(t)-u_5(t)$ as a piecewise function and sketch it. Start by identifying its change points; explain which step is active in each interval.

Then advance to L18's [resume guide](LECTURE18_RESUME.md), followed by L19's [ranked review register](LECTURE19_REVIEW_REGISTER.md).

**Sources:** current semester L17 lecture and practice PDFs linked above. Their topics, formulas and all ten supplemental prompts were checked against extracted PDF text; page layout and graphs were not visually verified. Cognitive taxonomy, prioritization, dependency map and anticipated pitfalls are newly authored teaching aids.

#### Definitions requiring separate retrieval

| ID | Object | Definition | Dependency |
|---|---|---|---|
| L17-D01 | Piecewise-defined function | A function defined by rules on subsets partitioning its domain; rules need not be constant. | Function, domain, partition |
| L17-D02 | Step function | A piecewise constant function on intervals (in the usual elementary sense); jumps need not be equal or positive. | D01, constant function |
| L17-D03 | Unit step function | A step function equal to 0 for 0≤t<c and 1 for t≥c, c≥0 in the lecture convention. | D02, inequalities, threshold |
| L17-D04 | Heaviside function | Another name for the unit step function; the shifted form H(t-c) is u_c(t). Not a distinct mathematical class in this lecture. | D03, notation equivalence |

Dependency: D01 → D02 → D03 ≡ D04 → R02 (pulse) → R03/R04 (piecewise and signed jumps) → R05–R11 (step transforms and delay). Review each definition separately, then classify a nonconstant piecewise function, a multilevel staircase, a unit step, and a pulse. Retrieve without notes later today and on Dec 1; dates are proposed, not completed attempts. Do not mark D03/D04 as distinct mathematical objects merely because both labels need retrieval. No generated mastery score changes.

## Learning evidence

Fourteen historical events are preserved in the frontmatter; neither establishes delayed mastery. Same-day retests were also proposed in the original entries. See the version history for original prose records.


## L17-R04 — atomic workflow refinement

| ID | Skill | Dependency | Evidence |
|---|---|---|---|
| L17-R04a | Cumulative activation: evaluate the sum of all active weighted steps at a specified input | L17-D03/D04/D05 | Correct values in same-session event AM20-L17-20261130-005; explanation and delayed retention untested |
| L17-R04b | Signed-jump construction: recover coefficients from successive target levels | L17-R04a, L17-D05 | Correct same-session construction; event AM20-L17-20261130-006 |

Keep these distinct: evaluation maps coefficients to levels; construction maps levels to coefficients. Do not infer mastery of one from the other.


### L17-R04c — Zero-threshold simplification

Simplify u_0(t)=1 for t>=0 under the lecture convention; hence B u_0(t)=B. Distinct from constructing valid step expressions. Evidence: event AM20-L17-20261130-007, missed simplification self-report. Next L17-R05: Laplace integral definition not recalled (event 008).


## L17-R06 — atomic workflow refinement

| ID | Skill | Current evidence |
|---|---|---|
| L17-R06a | Restrict integral to active support and simplify integrand | Partial conceptual answer; explicit expression taught |
| L17-R06b | Integrate exponential kernel with s held constant | Correct after rule hint |
| L17-R06c | Evaluate improper integral and justify convergence | Correct final expression with bounds and s>0 supplied; independent convergence reasoning pending |
| L17-R06d | Apply unit step transform by threshold substitution | Correct same-session application |
| L17-R06e | Apply scalar linearity to step transform | Correct same-session application |

These are distinct from the time-translation theorem L17-R07. Events 011–014 preserve the evidence and assistance levels.


### L17-R06f — Additive linearity

Transform each weighted step separately and sum with original signs. Distinct from scalar linearity R06e. Event 015: correct after scaffold; cold application pending.
