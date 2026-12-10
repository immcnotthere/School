---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 6 Solved: Maximum Likelihood Properties

Every worked example in this lecture, solved. The tag after each title is its code in the STAT 132 Method Tree. Exact values in brackets are there to check against.


Invariance (see [[Invariance Property of MLEs]]): the MLE of $g(\theta)$ is $g(\hat\theta)$. For exponential($\lambda$) data, $\hat\lambda=1/\bar X$ (same steps as L5 Ex 1.1).

## L6 Ex 1.1: MLE of the mean wait time · `4.4.a`
- Mean $=g(\lambda)=1/\lambda$.
- **Answer.** $\widehat{1/\lambda}=1/\hat\lambda=$ **$\bar X$**.

## L6 Ex 1.2: MLE of the variance of wait times · `4.4.a`
- Variance $=g(\lambda)=1/\lambda^2$.
- **Answer.** $1/\hat\lambda^2=$ **$\bar X^2$**.

## L6 Ex 1.3: MLE of the Uniform(0, theta) median · `4.4.b`
- Median $m$ solves $m/\theta=1/2$, so $m=\theta/2$.
- **Answer.** $\hat m=\hat\theta/2=$ **$\max(X_i)/2$**.

## L6 Ex 1.4: is max(X) unbiased for theta? · `5.2.ii`, `7.1.a`
- CDF of $T=\max X_i$: $P(T\le t)=(t/\theta)^n$, so $f(t)=\dfrac{nt^{n-1}}{\theta^n}$ on $[0,\theta]$.
- $E(T)=\displaystyle\int_0^\theta t\,\frac{nt^{n-1}}{\theta^n}dt=\frac{n}{\theta^n}\cdot\frac{\theta^{n+1}}{n+1}=\frac{n}{n+1}\theta$.
- **Answer.** **Biased**: bias $=\dfrac{n\theta}{n+1}-\theta=-\dfrac{\theta}{n+1}$, which goes to 0 as $n\to\infty$ (consistent, see [[Consistency of the MLE]]). $\frac{n+1}{n}\max X_i$ is unbiased.
