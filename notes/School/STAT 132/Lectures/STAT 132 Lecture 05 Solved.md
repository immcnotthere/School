---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 5 Solved: Maximum Likelihood Estimation

Every worked example in this lecture, solved. The tag after each title is its code in the STAT 132 Method Tree. Exact values in brackets are there to check against.


Procedure (see [[Maximum likelihood estimator]]): write $\ell(\theta)=\log L(\theta\mid x)$, solve $\ell'(\theta)=0$, check $\ell''(\hat\theta)<0$. If $\theta$ sets the support, skip the derivative and look at the edge (see [[MLE edge case, support depends on theta]]).

## L5 Ex 1.1: exponential, x = 3, 1.5, 2.1 · `4.1.a`
- $L(\theta)=\prod\theta e^{-\theta x_i}=\theta^3e^{-\theta\sum x_i}$, with $\sum x_i=6.6$.
- $\ell(\theta)=3\log\theta-6.6\theta$, so $\ell'(\theta)=\dfrac3\theta-6.6=0\Rightarrow\hat\theta=\dfrac{3}{6.6}$.
- $\ell''(\theta)=-3/\theta^2<0$, so it is a maximum.
- **Answer.** $\hat\theta=1/\bar x=$ **0.4545**.

## L5 Ex 1.2: Bernoulli p · `4.1.a`
- $L(p)=p^{y}(1-p)^{n-y}$ with $y=\sum x_i$.
- $\ell(p)=y\log p+(n-y)\log(1-p)$, so $\ell'(p)=\dfrac yp-\dfrac{n-y}{1-p}=0\Rightarrow y(1-p)=(n-y)p\Rightarrow p=\dfrac yn$.
- $\ell''(p)=-\dfrac y{p^2}-\dfrac{n-y}{(1-p)^2}<0$.
- **Answer.** $\hat p=\bar X$. Edge cases: if $y=0$ or $y=n$, $L$ is monotone and the max is still at $\bar x$ (0 or 1). See [[MLE for Bernoulli Sample]].

## L5 Ex 1.3: normal mean, sigma known · `4.1.a`
- $\ell(\mu)=-\dfrac n2\log(2\pi\sigma^2)-\dfrac1{2\sigma^2}\sum(x_i-\mu)^2$
- $\ell'(\mu)=\dfrac1{\sigma^2}\sum(x_i-\mu)=0\Rightarrow\mu=\bar x$.
- $\ell''(\mu)=-n/\sigma^2<0$.
- **Answer.** $\hat\mu=\bar X$. See [[MLE for Normal Distribution]].

## L5 Ex 1.4: Poisson failures 3,2,4,3,5,2,3 · `4.1.a`
- $L(\lambda)=\prod\dfrac{e^{-\lambda}\lambda^{x_i}}{x_i!}\propto e^{-7\lambda}\lambda^{22}$, with $\sum x_i=22$.
- $\ell'(\lambda)=-7+\dfrac{22}\lambda=0\Rightarrow\hat\lambda=\dfrac{22}7$; $\ell''=-22/\lambda^2<0$.
- **Answer.** $\hat\lambda=\bar x=$ **3.143**.

## L5 Ex 1.5: Uniform(0, theta) · `4.2.a`
- $L(\theta)=\dfrac1{\theta^n}$ if every $x_i\le\theta$, i.e. $\theta\ge\max x_i$; otherwise $L=0$.
- $\ell'(\theta)=-n/\theta$ is never 0, so calculus fails. $1/\theta^n$ is decreasing, so take the smallest allowed $\theta$.
- **Answer.** $\hat\theta=\max(X_1,\dots,X_n)$. See [[MLE for Uniform Distribution]].

## L5 Ex 1.6: f(x) = 2x/theta^2 on [0, theta] · `4.2.a`
- $L(\theta)=\dfrac{2^n\prod x_i}{\theta^{2n}}$ for $\theta\ge\max x_i$, and 0 otherwise.
- $\theta^{-2n}$ is decreasing in $\theta$, so again take the smallest allowed value.
- **Answer.** $\hat\theta=\max(X_1,\dots,X_n)$.
