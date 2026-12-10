---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 9 Solved: The Joint Distribution of the Sample Mean and Variance

Every worked example and proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. Table values are the ones you can look up on the exam. The exact value in brackets is there to check against.


For $X_i\overset{iid}{\sim}N(\mu,\sigma^2)$, with $\hat\sigma^2=\frac1n\sum(X_i-\bar X)^2$ (see [[Joint distribution of the sample mean and sample variance]]):
1. $\bar X\sim N(\mu,\sigma^2/n)$
2. $\dfrac{n\hat\sigma^2}{\sigma^2}=\dfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$
3. $\bar X$ and $\hat\sigma^2$ are independent.

## L9 Thm 1.2 proof: sum of squared deviations of Z is chi-square n-1 · `5.5.b`
Fact used: if $X\sim\chi^2_n$, $X=Y+W$, $Y\sim\chi^2_1$ and $Y$ is independent of $W$, then $W\sim\chi^2_{n-1}$ (MGFs: $M_W=M_X/M_Y=(1-2t)^{-(n-1)/2}$).
- **Split.** $\sum Z_i^2=\sum(Z_i-\bar Z)^2+n\bar Z^2$, since $\sum(Z_i-\bar Z)^2=\sum Z_i^2-2\bar Z\cdot n\bar Z+n\bar Z^2$.
- **Left side.** $X=\sum Z_i^2\sim\chi^2_n$.
- **Piece removed.** $\sqrt n\,\bar Z\sim N(0,1)$, so $Y=n\bar Z^2\sim\chi^2_1$.
- **Independence.** $\text{Cov}(\bar Z,Z_i-\bar Z)=\frac1n-\frac1n=0$, and all are jointly normal, so $\bar Z$ is independent of every deviation. Hence $Y$ is independent of $W=\sum(Z_i-\bar Z)^2$.
- **Answer.** By the fact, $\sum(Z_i-\bar Z)^2\sim\chi^2_{n-1}$. See [[Sum of Squares of iid Standard Normal Is Chi-Square]].

## L9 section 1.2 proof: X̄ is normal · `5.5.a`
- $\bar X=\sum\frac1nX_i$ is a linear combination of independent normals, so it is normal. MGF check: $M_{\bar X}(s)=\left(e^{\mu s/n+\sigma^2s^2/(2n^2)}\right)^n=e^{\mu s+\frac{\sigma^2}{n}\frac{s^2}2}$.
- $E(\bar X)=\frac1n(n\mu)=\mu$ and $\text{Var}(\bar X)=\frac1{n^2}(n\sigma^2)=\frac{\sigma^2}n$.
- **Answer.** $\bar X\sim N(\mu,\sigma^2/n)$.

## L9 Ex 1.1: simulated sample means, n = 10 from N(50, 4) · `5.1.a`
- $\bar X\sim N(50,4/10)=N(50,0.4)$, so the sd of $\bar X$ is $\sqrt{0.4}=0.632$.
- **What to see.** The histogram of 10,000 sample means sits on the $N(50,0.4)$ curve, centered at 50 and much narrower than the population (sd 2).

## L9 section 1.3 proof: n σ̂²/σ² is chi-square n-1 · `5.5.b`
- Standardize: $Z_i=\frac{X_i-\mu}\sigma\overset{iid}{\sim}N(0,1)$, so $\bar X=\mu+\sigma\bar Z$ and $X_i-\bar X=\sigma(Z_i-\bar Z)$.
- $\dfrac{n\hat\sigma^2}{\sigma^2}=\dfrac{\sum(X_i-\bar X)^2}{\sigma^2}=\sum(Z_i-\bar Z)^2$
- **Answer.** By Thm 1.2 this is $\chi^2_{n-1}$. See [[Sample Variance Chi-Square Distribution]].

## L9 Ex 1.2: simulated scaled variance, n = 15 from N(20, 9) · `5.4.b.i`
- $T=\dfrac{15\hat\sigma^2}{9}=\dfrac{n\hat\sigma^2}{\sigma^2}\sim\chi^2_{14}$. The R code uses `14*var/9`, which is the same thing, since `var` is $S^2$ and $14S^2=15\hat\sigma^2$.
- $E(T)=14$, $\text{Var}(T)=28$.
- **What to see.** The histogram matches $\chi^2_{14}$, not $\chi^2_{15}$: one df is lost to estimating $\mu$ by $\bar X$.

## L9 section 1.4 proof: X̄ and σ̂² are independent · `5.5.c`
- $\text{Cov}(\bar X,X_i-\bar X)=\text{Cov}(\bar X,X_i)-\text{Var}(\bar X)=\frac{\sigma^2}n-\frac{\sigma^2}n=0$. Only the $i$th term of $\bar X$ correlates with $X_i$, giving $\frac1n\sigma^2$.
- $\bar X$ and all $X_i-\bar X$ are linear combinations of the same independent normals, so they are jointly normal. Zero covariance then means independence.
- $\hat\sigma^2=\frac1n\sum(X_i-\bar X)^2$ is a function of the deviations only.
- **Answer.** $\bar X$ and $\hat\sigma^2$ (and $S^2$) are independent. This holds only for normal samples. See [[Independence of Sample Mean and Sample Variance]].

## L9 Ex 1.3: scatterplot of (X̄, S²), n = 10 from N(10, 4) · `5.5.c`
- **What to see.** The 1000 points form a shapeless cloud with no trend, which is what independence looks like. Centers: $E(\bar X)=10$, $E(S^2)=4$.
