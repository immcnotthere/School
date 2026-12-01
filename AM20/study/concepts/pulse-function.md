---
title: "Pulse function"
course: AM20
lecture: 17
checkpoint: L17-R02
status: review_required
created: 2026-11-30
---

# Pulse function

## Definition
A finite-duration rectangular pulse of unit height can be constructed from two unit steps, with start a and end b, 0≤a<b:

$$p(t)=u_a(t)-u_b(t).$$

$$p(t)=\begin{cases}0,&0\le t<a\\1,&a\le t<b\\0,&t\ge b.\end{cases}$$

The first step activates the pulse; the second cancels it. Height K gives Kp(t).

## Purpose
Model a temporary input or force. Its Laplace transform is (e^(-as)-e^(-bs))/s for s>0.

## Dependencies
[Unit step function](unit-step-function.md), subtraction, piecewise evaluation. Downstream: signed jumps and piecewise forcing.

## Cold recall
Construct a unit pulse on a new interval and explain why it returns to zero. The pending P1/R02 learner attempt is not graded by this article.

## Source and evidence
[Lecture 17, current semester](../../files/lectures/AM20%20Lecture%2017%20-%20The%20unit%20step%20function%20and%20translation.pdf); definitions expanded for teaching and cold recall. No independent mastery inferred. See [review register](../LECTURE17_REVIEW_REGISTER.md) for dated evidence.
