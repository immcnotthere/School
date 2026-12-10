---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 3 Solved: The Posterior Distribution

Every worked example and blank proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. Gamma$(\alpha,\beta)$ is shape-rate: mean $\alpha/\beta$, variance $\alpha/\beta^2$. Lecture 2 Examples 1.1 to 1.3 (population, sample, parameter) are lists of definitions with nothing to solve.


$\pi(\theta\mid x)\propto f(x\mid\theta)\,\pi(\theta)$: likelihood times prior, then name the kernel (see [[Naming the Curve Normalizes (Kernel Matching)]] and [[Conjugate Prior]]).

## L3 Ex 1.1: defective proportion, uniform prior · `3.1.a`
- Let $y=\sum x_i$. Likelihood $\theta^{y}(1-\theta)^{n-y}$, prior $\pi(\theta)=1$ on $[0,1]$.
- $\pi(\theta\mid x)\propto\theta^{y}(1-\theta)^{n-y}=\theta^{(y+1)-1}(1-\theta)^{(n-y+1)-1}$, a Beta kernel.
- **$\theta\mid x\sim\text{Beta}\!\left(\sum x_i+1,\ n-\sum x_i+1\right)$.**

## L3 Thm 1.2 proof: Beta-Bernoulli updating · `3.2.a.iii`
1. Likelihood: $f(x\mid p)=p^{y}(1-p)^{n-y}$ with $y=\sum x_i$.
2. Prior: $\pi(p)\propto p^{\alpha-1}(1-p)^{\beta-1}$ on $(0,1)$.
3. $\pi(p\mid x)\propto p^{\alpha+y-1}(1-p)^{\beta+n-y-1}$, the Beta($\alpha+y,\ \beta+n-y$) kernel. A kernel fixes its density, so **$p\mid x\sim\text{Beta}(\alpha+\sum x_i,\ \beta+n-\sum x_i)$.** $\square$ See [[Beta-Bernoulli Update]].

## L3 Ex 1.2: 8 heads in 10, Beta(1,1) prior · `3.2.a.i`
- Posterior Beta$(1+8,\ 1+2)=$ **Beta(9, 3)**
- Mean $\dfrac{9}{12}=$ **0.75**
- Variance $\dfrac{\alpha\beta}{(\alpha+\beta)^2(\alpha+\beta+1)}=\dfrac{27}{144\cdot13}=$ **0.01442**

## L3 Thm 1.3 proof: Gamma-Poisson updating · `3.2.b.iii`
1. Likelihood: $\prod\dfrac{e^{-\lambda}\lambda^{x_i}}{x_i!}\propto e^{-n\lambda}\lambda^{\sum x_i}$.
2. Prior: $\pi(\lambda)\propto\lambda^{\alpha-1}e^{-\beta\lambda}$ on $\lambda>0$.
3. $\pi(\lambda\mid x)\propto\lambda^{\alpha+\sum x_i-1}e^{-(\beta+n)\lambda}$, the Gamma kernel, so **$\lambda\mid x\sim\text{Gamma}(\alpha+\sum x_i,\ \beta+n)$.** $\square$ See [[Gamma-Poisson Update]].

## L3 Ex 1.3: customer arrivals, Gamma(3,2) prior, X = 3 · `3.2.b.i`
- $n=1$, $\sum x=3$: posterior Gamma$(3+3,\ 2+1)=$ **Gamma(6, 3)**
- Prior variance $\alpha/\beta^2=3/4=$ **0.75**
- Posterior variance $6/3^2=$ **0.667**. The data shrank the uncertainty.

## L3 Thm 1.4 derivation: Normal-Normal updating · `3.2.d.iii`
1. Likelihood: $\exp\!\left(-\frac{1}{2\sigma^2}\sum(x_i-\mu)^2\right)\propto\exp\!\left(-\frac{n}{2\sigma^2}(\mu-\bar x)^2\right)$.
2. Prior: $\exp\!\left(-\frac{1}{2\sigma_0^2}(\mu-\mu_0)^2\right)$.
3. Add the exponents and complete the square in $\mu$: the $\mu^2$ coefficient is $\frac12\left(\frac{n}{\sigma^2}+\frac1{\sigma_0^2}\right)=\frac1{2\sigma_1^2}$, which gives $\sigma_1^2=\dfrac{\sigma^2\sigma_0^2}{\sigma^2+n\sigma_0^2}$, and the center is $\mu_1=\sigma_1^2\left(\frac{n\bar x}{\sigma^2}+\frac{\mu_0}{\sigma_0^2}\right)=\dfrac{\sigma^2\mu_0+n\sigma_0^2\bar x}{\sigma^2+n\sigma_0^2}$.
4. A Normal kernel, so **$\mu\mid x\sim N(\mu_1,\sigma_1^2)$.** $\square$ See [[Normal-Normal Update]].

## L3 Ex 1.4: calorie differences · `3.2.d.i`
- $\sigma^2=100$, $\mu_0=0$, $\sigma_0^2=60$, $n=20$, $\bar x=0.125$
- $\mu_1=\dfrac{100(0)+20(60)(0.125)}{100+20(60)}=\dfrac{150}{1300}=0.1154$
- $\sigma_1^2=\dfrac{100(60)}{1300}=4.615$
- **$\mu\mid x\sim N(0.1154,\ 4.615)$**

## L3 section 1.8: effect of the prior, n = 10, sigma^2 = 1, xbar = 3 · `3.2.d.iii`
- $\mu_0=0$, so $\mu_1=\dfrac{10\sigma_0^2}{1+10\sigma_0^2}\cdot3$ (weight on $\bar x$ times $\bar x$) and $\sigma_1^2=\dfrac{\sigma_0^2}{1+10\sigma_0^2}$.

  | prior variance $\sigma_0^2$ | weight on $\bar x$ | $\mu_1$ | $\sigma_1^2$ |
  |---|---|---|---|
  | 1/2 | 0.833 | 2.500 | 0.0833 |
  | 1 | 0.909 | 2.727 | 0.0909 |
  | 5 | 0.980 | 2.941 | 0.0980 |

- **Smaller prior variance pulls $\mu_1$ toward the prior mean 0.** As $n$ grows the weight on $\bar x$ goes to 1 and $\sigma_1^2\to0$. See [[Posterior Mean as a Weighted Average]] and [[Prior Influence and Sample Size]].
