---
title: "Unit step function"
course: AM20
lecture: 17
checkpoint: L17-D03
status: review_required
created: 2026-11-30
---

# Unit step function

## Definition
For c≥0 and t≥0, the lecture defines

$$u_c(t)=\begin{cases}0,&0\le t<c\\1,&t\ge c.\end{cases}$$

t is the independent variable; c is a fixed activation threshold; u_c(t) is the binary multiplier. For c=0 the function is identically 1 on this domain. For c>0 there is one upward jump of size 1. It does not increase repeatedly.

## Purpose
Switch a term on at a specified time. A force of 10 starting at t=3 is F(t)=10u_3(t). This applied example is illustrative.

## Laplace transform
$$\mathcal L\{u_c(t)\}=\int_c^\infty e^{-st}dt=\frac{e^{-cs}}s,\qquad s>0.$$

## Dependencies
[Step function](step-function.md), inequalities, threshold. Equivalent name: [Heaviside function](heaviside-function.md). Downstream: pulse, signed jumps, time translation.

## Cold recall
Write the definition, evaluate u_3(0), u_3(3), u_3(7), and explain the meaning of c.

## Source and evidence
[Lecture 17, current semester](../../files/lectures/AM20%20Lecture%2017%20-%20The%20unit%20step%20function%20and%20translation.pdf); definitions expanded for teaching and cold recall. No independent mastery inferred. See [review register](../LECTURE17_REVIEW_REGISTER.md) for dated evidence.
