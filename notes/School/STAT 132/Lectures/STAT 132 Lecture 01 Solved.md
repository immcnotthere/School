---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 1 Solved: Probability Review and Introduction to Inference

Every worked example and blank proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. Gamma$(\alpha,\beta)$ is shape-rate: mean $\alpha/\beta$, variance $\alpha/\beta^2$. Lecture 2 Examples 1.1 to 1.3 (population, sample, parameter) are lists of definitions with nothing to solve.


## L1 section 2.3: probability problem, 6 heads in 10 fair tosses · `1.2.a`
- $X\sim\text{Bin}(10,0.5)$
- $P(X=6)=\binom{10}{6}0.5^{10}=\dfrac{210}{1024}=$ **0.2051**

## L1 section 2.3: inference problem, 8 heads in 10 tosses · `4.1.a`, `8.3.a`
- Now $p$ is unknown and the data are fixed. The natural guess is the sample proportion: **$\hat p=8/10=0.8$** (this is the MLE, see [[MLE for Bernoulli Sample]]).
- Is the coin fair? Test $H_0:p=0.5$ vs $H_1:p\ne0.5$. Exact tail: $P(X\ge8\mid0.5)=\dfrac{45+10+1}{1024}=0.0547$, so the two-sided $p=0.109$.
- $0.109>0.05$, so **do not reject $H_0$**: 8 of 10 is not strong evidence the coin is unfair.

## L1 section 7.1: testing a mean, fruit weight · `8.1.a`
- The claim is "equal to 100 g", so it goes in $H_0$ and the test is two-sided.
- **$H_0:\mu=100$ vs $H_1:\mu\ne100$.**
