---
course: AM20
lecture: 17
title: Heaviside Functions and Laplace Transforms
created: 2026-12-01
problem_count: 10
status: unattempted
---

# AM20 — L17 Practice Problems

**Topics:** Heaviside step functions, piecewise functions, discontinuous forcing, and Laplace transforms.

These are supplemental practice problems, not transcriptions of the lecture worksheet. Use $u_c(t)=u(t-c)$ to denote the unit step at $t=c$.

## I. Heaviside functions

### 1. Single step

Express the following using a unit step function:

$$
f(t)=\begin{cases}
0 & t<3\\
5 & t\geq3
\end{cases}
$$

### 2. Rectangular pulse

Express the following using Heaviside functions:

$$
f(t)=\begin{cases}
0 & t<2\\
7 & 2\leq t<6\\
0 & t\geq6
\end{cases}
$$

### 3. Heaviside to piecewise

Convert into piecewise notation:

$$f(t)=3+4u_2(t)-6u_5(t)$$

### 4. Multiple discontinuities

Convert into Heaviside notation:

$$
f(t)=\begin{cases}
2 & 0\leq t<3\\
8 & 3\leq t<5\\
-2 & 5\leq t<9\\
0 & t\geq9
\end{cases}
$$

## II. Laplace transforms

For problems 5–8, find $F(s)=\mathcal{L}\{f(t)\}$.

### 5. Single shifted step

$$f(t)=8u_4(t)$$

### 6. Shifted pulse

$$f(t)=5[u_3(t)-u_7(t)]$$

### 7. Multiple steps

$$f(t)=2+6u_3(t)-3u_6(t)$$

### 8. Piecewise function

$$
f(t)=\begin{cases}
4 & 0\leq t<2\\
-3 & 2\leq t<6\\
5 & t\geq6
\end{cases}
$$

## III. Inverse Laplace transforms

### 9. Recover a piecewise function

Recover $f(t)$ in both Heaviside and piecewise notation.

$$F(s)=\frac{3}{s}-\frac{5e^{-2s}}{s}+\frac{7e^{-6s}}{s}$$

## IV. Comprehensive application

### 10. Initial value problem with discontinuous forcing

Consider the initial value problem:

$$y'+2y=f(t),\qquad y(0)=1$$

where

$$
f(t)=\begin{cases}
0 & 0\leq t<3\\
6 & 3\leq t<7\\
0 & t\geq7
\end{cases}
$$

- [ ] **a.** Express $f(t)$ using Heaviside functions.
- [ ] **b.** Find $F(s)$.
- [ ] **c.** Apply the Laplace transform to the differential equation.
- [ ] **d.** Isolate $Y(s)$.
- [ ] **e.** Perform partial fraction decomposition.
- [ ] **f.** Recover $y(t)$ using inverse Laplace transforms.

## Mastery objective

Independently complete the following dependency chain:

1. Piecewise function
2. Heaviside representation
3. Laplace transform
4. Algebraic equation
5. Partial fractions
6. Inverse Laplace transform
7. Solution to the ODE

## Progress tracker

| Problem | Skill | Completed | Independent? | Notes |
|---|---|---|---|---|
| 1 | Single step | | | |
| 2 | Rectangular pulse | | | |
| 3 | Heaviside to piecewise | | | |
| 4 | Multiple discontinuities | | | |
| 5 | Single shifted step transform | | | |
| 6 | Pulse transform | | | |
| 7 | Multiple-step transform | | | |
| 8 | Piecewise transform | | | |
| 9 | Inverse transform | | | |
| 10 | Discontinuous-forcing IVP | | | |

## Study log

Record each attempt with its date, elapsed time, first point of confusion, assistance needed, and next review date.

