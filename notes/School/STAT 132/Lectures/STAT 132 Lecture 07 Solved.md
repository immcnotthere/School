---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 7 Solved: Sampling Distributions

Every worked example in this lecture, solved. The tag after each title is its code in the STAT 132 Method Tree. Exact values in brackets are there to check against.


## L7 Ex 1.1: sample proportion, no relapse · `5.1.b`
- $nT=\sum X_i\sim\text{Bin}(n,p)$, a sum of $n$ independent Bernoulli($p$).
- $P\!\left(T=\frac kn\right)=\binom nk p^k(1-p)^{n-k}$, $k=0,\dots,n$.
- $E(T)=p$, $\text{Var}(T)=\dfrac{p(1-p)}n$; by the CLT $T\approx N\!\left(p,\frac{p(1-p)}n\right)$ for large $n$.
- **Answer.** $nT\sim\text{Bin}(n,p)$, the pmf above.

## L7 Ex 1.2: normal data, MLE of mu · `5.1.a`
- $\hat\mu=\bar X$, a linear combination of independent normals, so normal.
- $E(\bar X)=\mu$, $\text{Var}(\bar X)=\frac1{n^2}\cdot n\sigma^2=\frac{\sigma^2}n$.
- **Answer.** $\hat\mu\sim N\!\left(\mu,\frac{\sigma^2}n\right)$. Standard error $\sigma/\sqrt n$, shrinking as $n$ grows.

## L7 Ex 1.3: uniform data, MLE max · `5.2.i`, `5.2.ii`
- $F(t)=P(\max\le t)=\prod P(X_i\le t)=(t/\theta)^n$, $0\le t\le\theta$.
- $f(t)=\dfrac{nt^{n-1}}{\theta^n}$, $0\le t\le\theta$.
- $E(\hat\theta)=\dfrac{n}{n+1}\theta$ (integral in L6 Ex 1.4).
- **Answer.** $F(t)=(t/\theta)^n$, $f(t)=nt^{n-1}/\theta^n$, **mean $\frac{n\theta}{n+1}$**, a bit below $\theta$ and approaching it as $n$ grows. See [[Distribution of the Sample Maximum]].

## L7 section 1.4: visualizing a sampling distribution (R demo)
Not a problem. The pmf of $T$ is lumpy and skewed for small $n$ or $p$ near 0, matches the normal curve $N\!\left(p,\frac{p(1-p)}n\right)$ as $n$ grows, and its spread shrinks with $n$.
