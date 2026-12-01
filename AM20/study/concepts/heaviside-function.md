---
title: "Heaviside function"
course: AM20
lecture: 17
checkpoint: L17-D04
status: review_required
created: 2026-11-30
---

# Heaviside function

## Definition and terminology
Heaviside function is another name for the unit step function. In common notation H(t-c)=u_c(t). This is not a distinct mathematical object in the current lecture. Conventions for H(0) vary elsewhere; use 1 in this course.

## Why use it?
It encodes an on/off event inside an algebraic expression. For instance, a delayed input g(t)u_c(t) equals zero before c and g(t) thereafter. If the entire waveform is delayed, use f(t-c)u_c(t), rather than f(t)u_c(t).

## Time translation
$$\mathcal L\{f(t-c)u_c(t)\}=e^{-cs}F(s),\quad F(s)=\mathcal L\{f(t)\}.$$

This makes delayed forcing in differential equations manageable in the Laplace domain.

## Dependencies
[Unit step function](unit-step-function.md), Laplace transform, function translation. Downstream: delayed inverse transforms and discontinuous forcing IVPs.

## Cold recall
Explain whether Heaviside and unit step are different objects; distinguish gating f(t) from delaying f(t-c).

## Source and evidence
[Lecture 17, current semester](../../files/lectures/AM20%20Lecture%2017%20-%20The%20unit%20step%20function%20and%20translation.pdf); definitions expanded for teaching and cold recall. No independent mastery inferred. See [review register](../LECTURE17_REVIEW_REGISTER.md) for dated evidence.
