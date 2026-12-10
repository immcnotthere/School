---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 2 Solved: Frequentist vs. Bayesian Inference

Every worked example and blank proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. Gamma$(\alpha,\beta)$ is shape-rate: mean $\alpha/\beta$, variance $\alpha/\beta^2$. Lecture 2 Examples 1.1 to 1.3 (population, sample, parameter) are lists of definitions with nothing to solve.


Likelihood: $L(\theta)=\prod_{i=1}^n f(x_i\mid\theta)$, a function of $\theta$ with the data fixed (see [[Likelihood Function]]).

## L2 Ex 2.1: coin flips, 8 heads in 10 · `2.1.a.ii`
- Each flip is Bernoulli($p$): $f(x\mid p)=p^x(1-p)^{1-x}$.
- $L(p)=\prod p^{x_i}(1-p)^{1-x_i}=p^{\sum x_i}(1-p)^{10-\sum x_i}=$ **$p^8(1-p)^2$**, $0\le p\le1$.
- If you model the count $Y\sim\text{Bin}(10,p)$ instead, $L(p)=\binom{10}{8}p^8(1-p)^2=45p^8(1-p)^2$. Same shape, constant does not matter.
- Peak: $\frac{d}{dp}\ln L=\frac8p-\frac2{1-p}=0\Rightarrow p=0.8$, with $L(0.8)=0.00671$ (or $0.302$ with the 45). The curve does not integrate to 1 over $p$.

## L2 Ex 2.2: test scores, N(mu, 10^2), data 45, 55, 50 · `2.1.b.ii`
- $f(x\mid\mu)=\dfrac1{10\sqrt{2\pi}}\exp\!\left(-\dfrac{(x-\mu)^2}{200}\right)$
- $L(\mu)=(2\pi\cdot100)^{-3/2}\exp\!\left(-\dfrac{(45-\mu)^2+(55-\mu)^2+(50-\mu)^2}{200}\right)$
- Simplify with $\bar x=50$: $\sum(x_i-\mu)^2=\sum(x_i-\bar x)^2+3(\bar x-\mu)^2=50+3(\mu-50)^2$.
- **$L(\mu)=(200\pi)^{-3/2}e^{-1/4}\exp\!\left(-\dfrac{3(\mu-50)^2}{200}\right)\propto\exp\!\left(-\dfrac{3(\mu-50)^2}{200}\right)$**, $\mu\in\mathbb R$. A bell in $\mu$ peaked at $\bar x=50$.

## L2 Ex 2.3: fair or two-headed coin, prior · `2.2.c`, `2.2.e`
- Only two values are possible, so $\Theta=\{1/2,\,1\}$ and the prior is a pmf on those two points: $\pi(1/2)=q$, $\pi(1)=1-q$.
- The notes leave $q$ blank. DeGroot (Ex 7.2.1) uses $q=0.8$: **$\pi(1/2)=0.8,\ \pi(1)=0.2$**. With no information, take $q=1/2$ (see [[Prior Not Given (Choose Equal Weights)]]).
- A continuous prior on $[0,1]$ would be wrong: its support must equal $\Theta$.

## L2 Ex 2.4: defective iPhones, no information · `2.2.d`
- $\Theta=[0,1]$, so **$\pi(\theta)=1$ for $0\le\theta\le1$**, i.e. Uniform(0,1) = Beta(1,1).

## L2 Ex 2.5: lamp lifetimes, gamma prior from mean and sd · `2.2.a`
- Gamma($\alpha,\beta$): mean $\alpha/\beta=m$, variance $\alpha/\beta^2=v$, so $\beta=m/v$ and $\alpha=m\beta$ (see [[Prior Parameters from Mean and Variance]]).
- $m=0.0002$, $v=0.0001^2=10^{-8}$
- $\beta=\dfrac{0.0002}{10^{-8}}=20000$, $\alpha=0.0002\times20000=4$
- **$\pi(\theta)=\dfrac{20000^4}{\Gamma(4)}\theta^{3}e^{-20000\theta}=\dfrac{1.6\times10^{17}}{6}\theta^3e^{-20000\theta}\approx2.667\times10^{16}\,\theta^3e^{-20000\theta}$ for $\theta>0$.**
