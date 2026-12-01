---
schema_version: 1
kind: concept
title: Heaviside coefficient
course: AM20
lecture: 17
checkpoint: L17-R04
definition_id: L17-D05
status: review_required
prerequisite_ids: [L17-D03, L17-D04, L17-R02]
learning_events:
  - event_id: AM20-L17-20261130-004
    event_type: definition_request
    logged_at: "2026-12-01T02:04:14.526Z"
    occurred_at: null
    timestamp_basis: logging_time
    duration_seconds: null
    topic: heaviside_coefficient
    checkpoint_ids: [L17-D05, L17-R04]
    prerequisite_ids: [L17-D03, L17-D04, L17-R02]
    downstream_ids: [L17-R05]
    prompt: null
    response: "define the heaviside coefficent"
    assistance: definition_provided
    outcome: not_assessed
    evidence_scope: definition_request
    cognitive_nodes: []
    diagnosis_status: unassessed
    observed_errors: []
    failure_mechanism: null
    observed_strengths: []
    insight: "Learner requested explicit definition before proceeding to general step construction."
    remediation: "Retrieve definition and construct a piecewise constant function using signed jumps."
    retest_due: "2026-12-01"
    retest_result: null
    mastery_change: null
---

# Heaviside coefficient

## Definition
A scalar multiplier of a Heaviside function that, in a finite sum representing a piecewise constant function with distinct switch times, specifies the signed jump at its activation threshold.

$$A=\text{new value}-\text{previous value}.$$

For a baseline B and a single jump, $f(t)=B+A u_c(t)$. Here c is the activation threshold, A is the signed jump, and B is the initial level before c (for c>0).

## Example
A function changing from 2 to 5 at c is $2+3u_c(t)$. A change from 5 to 2 is $5-3u_c(t)$.

## Terminology
"Heaviside coefficient" is descriptive teaching shorthand, not a distinct standard mathematical object. If multiple terms share the same threshold, their coefficients sum to the net jump.

## Recall
A function changes from 7 to 12 at t=3. Identify the coefficient, threshold, baseline and full expression.

## Dependencies and source
[Unit step](unit-step-function.md), [Heaviside](heaviside-function.md), [pulse](pulse-function.md), [Lecture 17 register](../LECTURE17_REVIEW_REGISTER.md). Definition is an authored teaching abstraction from the signed-jump method; not a claim of verbatim lecture terminology.
