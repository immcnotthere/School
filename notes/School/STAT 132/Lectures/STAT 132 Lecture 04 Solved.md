---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 4 Solved: Loss Functions and Bayes Estimators

Every worked example and blank proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. Gamma$(\alpha,\beta)$ is shape-rate: mean $\alpha/\beta$, variance $\alpha/\beta^2$. Lecture 2 Examples 1.1 to 1.3 (population, sample, parameter) are lists of definitions with nothing to solve.


Bayes estimator: the $a$ that minimizes posterior expected loss. Squared error gives the posterior mean, absolute error the posterior median (see [[Squared Error Loss]], [[Absolute Error Loss]], [[Bayes Estimator]]).

## L4 Thm 2.1 proof: squared error gives the posterior mean · `3.3.a`
- Write $m=E(\theta\mid x)$. Then $E[(\theta-a)^2\mid x]=E[(\theta-m)^2\mid x]+(m-a)^2$, because the cross term $2(m-a)E[\theta-m\mid x]=0$.
- The first term does not involve $a$, so the loss is smallest at **$a=m=E(\theta\mid x)$.** $\square$

## L4 Thm 2.2 proof sketch: absolute error gives the posterior median · `3.3.b`
- $\dfrac{d}{da}E[|\theta-a|\mid x]=P(\theta<a\mid x)-P(\theta>a\mid x)=2F(a\mid x)-1$.
- This is negative below the median and positive above it, so the minimum is at $F(a\mid x)=1/2$: **the posterior median.** $\square$

## L4 Ex 2.1: Bayes estimator of p, Beta prior, squared error · `3.2.a.i`, `3.3.a`
- Posterior Beta$(\alpha+\sum X_i,\ \beta+n-\sum X_i)$, whose mean is the Bayes estimator:
- **$\delta^*(X)=\dfrac{\alpha+\sum_{i=1}^nX_i}{\alpha+\beta+n}$**

## L4 Ex 2.2: 8 heads in 10, uniform prior · `3.3.a`
- $\alpha=\beta=1$: $\delta^*=\dfrac{1+8}{1+1+10}=\dfrac{9}{12}=$ **0.75** (posterior Beta(9,3), as in L3 Ex 1.2).

## L4 Ex 2.3: calorie differences, squared error · `3.3.a`
- Posterior $N(0.1154,\ 4.615)$ from L3 Ex 1.4. Bayes estimate = posterior mean = **0.1154**

## L4 Ex 2.4: customer arrivals, squared error · `3.3.a`
- Posterior Gamma(6, 3) from L3 Ex 1.3. Bayes estimate = $6/3=$ **2** customers per hour.

## L4 Ex 2.5: calorie differences, absolute error · `3.3.b`
- Posterior $N(0.1154,\ 4.615)$ is symmetric, so median = mean.
- Bayes estimate = posterior median = **0.1154**
