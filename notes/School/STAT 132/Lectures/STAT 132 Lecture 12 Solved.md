---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 12 Solved: Unbiased Estimators

Every worked example and in-class proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]].


Rules from [[Unbiased Estimator]] and [[MSE Bias-Variance Decomposition]]:
- $\delta$ is unbiased iff $E[\delta(X)]=\theta$ for every $\theta$. $\operatorname{Bias}(\delta)=E[\delta(X)]-\theta$.
- $\operatorname{MSE}(\delta)=E[(\delta-\theta)^2]=\operatorname{Var}(\delta)+\operatorname{Bias}(\delta)^2$.

## L12 Ex 1.1: sample mean is unbiased for mu · `7.1.a`
- By linearity, $E[\bar X]=\dfrac1n\sum_{i=1}^nE[X_i]=\dfrac1n\cdot n\mu=\mu$.
- This holds for every $\mu$, so **$\bar X$ is unbiased for $\mu$.** No normality needed, only a finite mean. See [[Unbiased Estimation of the Mean]].

## L12 Ex 1.2: S^2 is unbiased for sigma^2 · `7.1.a`
- **Algebra.** $\sum(X_i-\bar X)^2=\sum X_i^2-n\bar X^2$.
- **Moments.** $E[X_i^2]=\sigma^2+\mu^2$ and $E[\bar X^2]=\operatorname{Var}(\bar X)+\mu^2=\dfrac{\sigma^2}n+\mu^2$.
- $E\!\left[\sum(X_i-\bar X)^2\right]=n(\sigma^2+\mu^2)-n\!\left(\dfrac{\sigma^2}n+\mu^2\right)=(n-1)\sigma^2$
- So $E[S^2]=\dfrac{(n-1)\sigma^2}{n-1}=\sigma^2$: **$S^2$ is unbiased for $\sigma^2$.** See [[Unbiased Estimator of the Variance]].

## L12 Ex 1.3: Uniform(0, theta), unbiased estimator · `7.1.b`
- **Rescale the max.** $Y=\max X_i$ has cdf $(y/\theta)^n$, pdf $\dfrac{ny^{n-1}}{\theta^n}$ on $[0,\theta]$.
- $E[Y]=\displaystyle\int_0^\theta y\,\frac{ny^{n-1}}{\theta^n}\,dy=\frac{n}{n+1}\theta$, so the MLE $Y$ is biased low.
- **Answer.** $\delta(X)=\dfrac{n+1}{n}\max X_i$ is unbiased for $\theta$.
- A second answer: $E[X_i]=\theta/2$, so $2\bar X$ is also unbiased. It has larger variance ($\theta^2/(3n)$ vs $\theta^2/(n(n+2))$), so the rescaled max is better. See [[MLE for Uniform Distribution]].

## L12 Thm 2.1: proof that MSE = Var + Bias^2 · `7.2`
- Add and subtract $E[\delta]$: $\delta-\theta=(\delta-E[\delta])+(E[\delta]-\theta)$.
- Square and take expectations: $E[(\delta-\theta)^2]=E[(\delta-E\delta)^2]+2(E\delta-\theta)\,E[\delta-E\delta]+(E\delta-\theta)^2$.
- The middle term is 0 because $E[\delta-E\delta]=0$ and $E\delta-\theta$ is a constant.
- **So $\operatorname{MSE}(\delta)=\operatorname{Var}(\delta)+\operatorname{Bias}(\delta)^2$.**

## L12 Ex 2.1: MSE of the 1/n and 1/(n-1) variance estimators · `7.2.b`
- **Distribution.** $\dfrac{\sum(X_i-\bar X)^2}{\sigma^2}\sim\chi^2_{n-1}$, so with $W=\sum(X_i-\bar X)^2$: $E[W]=(n-1)\sigma^2$ and $\operatorname{Var}(W)=2(n-1)\sigma^4$.
- **$\hat\sigma_2^2=W/(n-1)$.** Unbiased, so $\operatorname{MSE}=\operatorname{Var}=\dfrac{2(n-1)\sigma^4}{(n-1)^2}=\dfrac{2\sigma^4}{n-1}$.
- **$\hat\sigma_1^2=W/n$.** Bias $=\dfrac{(n-1)\sigma^2}n-\sigma^2=-\dfrac{\sigma^2}n$, variance $=\dfrac{2(n-1)\sigma^4}{n^2}$.
  $\operatorname{MSE}=\dfrac{2(n-1)\sigma^4}{n^2}+\dfrac{\sigma^4}{n^2}=\dfrac{(2n-1)\sigma^4}{n^2}$.
- **Compare.** $\dfrac{2n-1}{n^2}<\dfrac2{n-1}\iff(2n-1)(n-1)<2n^2\iff2n^2-3n+1<2n^2\iff1<3n$, true for every $n\ge2$ (the $1/(n-1)$ estimator needs $n\ge2$).
- **Answer. $\hat\sigma_1^2$ (divide by $n$, the MLE) has lower MSE for every $n$ and every $\sigma^2$**, even though it is biased. The bias it adds is outweighed by the variance it saves. (Dividing by $n+1$ is lower still; see [[Minimum MSE Estimator of the Normal Variance]].)
