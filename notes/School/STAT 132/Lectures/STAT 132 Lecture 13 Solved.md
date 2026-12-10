---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 13 Solved: Hypothesis Testing

Every worked example in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. The p-value brackets use only table values, so you can reproduce them on the exam. The exact value in brackets is there to check against.


## L13 Ex 4.1: level alpha z test, two-sided · `8.5.c.i`
- **Setup.** $X_i\sim N(\mu,\sigma^2)$ with $\sigma$ known. $H_0:\mu=\mu_0$ vs $H_1:\mu\ne\mu_0$. $T=\dfrac{\bar X-\mu_0}{\sigma/\sqrt n}\sim N(0,1)$ under $H_0$.
- **Level.** $P(|T|\ge c\mid\mu_0)=\alpha\Rightarrow c=z_{1-\alpha/2}$.
- **Rejection region.** $|T|\ge z_{1-\alpha/2}$, i.e. $\bar X\le\mu_0-z_{1-\alpha/2}\frac{\sigma}{\sqrt n}$ or $\bar X\ge\mu_0+z_{1-\alpha/2}\frac{\sigma}{\sqrt n}$.

## L13 Ex 5.1: two-sided p-value, T = -2.58 · `8.5.c.ii`
- $p=2[1-\Phi(|t|)]=2[1-\Phi(2.58)]=2(0.0049)=0.0099$
- $0.0099\le0.05$, so **reject $H_0$.** Equivalently, $|{-2.58}|>1.96$.

## L13 section 6: CI and test duality · `8.13`
The 95% CI is the set of $\mu_0$ values that a two-sided level 0.05 test does not reject. So $\mu_0$ is outside the CI exactly when the test rejects. See [[Confidence intervals and tests are the same thing]].
