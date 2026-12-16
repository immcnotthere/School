# AM 147 — Retention flags

## R001 — Matrix multiplication conformability

- Status: needs retention / active recall
- Source: Lecture 1, Exercise 1.1(b), Young & Mohlenkamp, Introduction to Numerical Methods and MATLAB Programming for Engineers.
- Flagged: 2026-12-16
- Rule: For A of size m × n and B of size n × p, AB is defined and has size m × p. The inner dimensions must agree; the outer dimensions determine the product's size.
- Contrast: MATLAB `*` is matrix multiplication; `.*` is element-wise multiplication.
- Recall prompt: When is (m × n)(q × p) defined, and what is its resulting shape?
- Discriminating example: (1 × 4)(1 × 4) is undefined; (1 × 4)(4 × 1) yields a 1 × 1 result.
- Mastery: Pending independent recall; do not mark mastered from recognition alone.
