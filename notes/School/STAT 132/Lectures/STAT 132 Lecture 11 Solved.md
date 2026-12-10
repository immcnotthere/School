---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 11 Solved: Interval Estimation

Every worked example and proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. Table values are the ones you can look up on the exam. The exact value in brackets is there to check against.


| $\sigma$ | Pivot | $1-\alpha$ CI for $\mu$ |
|---|---|---|
| known | $\frac{\sqrt n(\bar X-\mu)}\sigma\sim N(0,1)$ | $\bar X\pm z_{1-\alpha/2}\frac\sigma{\sqrt n}$ |
| unknown | $\frac{\sqrt n(\bar X-\mu)}S\sim t_{n-1}$ | $\bar X\pm t_{n-1,1-\alpha/2}\frac S{\sqrt n}$ |

See [[Confidence interval for a normal mean]].

## L11 Thm 2.1 proof: z interval, σ known · `6.1.a.ii`
- Pivot $Z=\dfrac{\sqrt n(\bar X-\mu)}\sigma\sim N(0,1)$, whose distribution does not involve $\mu$.
- $P(-z_{1-\alpha/2}\le Z\le z_{1-\alpha/2})=(1-\frac\alpha2)-\frac\alpha2=1-\alpha$.
- Multiply by $\sigma/\sqrt n$, subtract $\bar X$, multiply by $-1$ (flips the inequalities): $\bar X-z_{1-\alpha/2}\frac\sigma{\sqrt n}\le\mu\le\bar X+z_{1-\alpha/2}\frac\sigma{\sqrt n}$.
- **Answer.** $\bar X\pm z_{1-\alpha/2}\,\sigma/\sqrt n$ has coverage $1-\alpha$.

## L11 Ex 2.1: rainfall, σ² = 1/4 known, 95% · `6.1.a.i`
- $n=26$, $\bar x=1.3$, $\sigma=0.5$, $z_{0.975}=1.96$
- Half-width: $1.96\cdot\dfrac{0.5}{\sqrt{26}}=0.192$
- **Answer.** $1.3\pm0.192=$ **(1.108, 1.492)** inches.

## L11 Thm 2.2 proof: t interval, σ unknown · `6.1.b.ii`
- Pivot $U=\dfrac{\sqrt n(\bar X-\mu)}S\sim t_{n-1}$ (L10 Thm 2.1), free of $\mu$ and $\sigma$.
- The $t$ is symmetric, so $P(-t_{n-1,1-\alpha/2}\le U\le t_{n-1,1-\alpha/2})=1-\alpha$.
- Rearrange exactly as in Thm 2.1 with $S$ for $\sigma$.
- **Answer.** $\bar X\pm t_{n-1,1-\alpha/2}\,S/\sqrt n$. It is wider than the $z$ interval because $t$ quantiles are larger, the price of estimating $\sigma$.

## L11 Ex 2.2: rainfall, σ unknown, S² = 0.45, 95% · `6.1.b.i`
- $S=\sqrt{0.45}=0.6708$, $S/\sqrt{26}=0.1316$, $t_{25,0.975}=2.060$
- Half-width: $2.060(0.1316)=0.271$
- **Answer.** $1.3\pm0.271=$ **(1.029, 1.571)** inches.

## L11 section 3: interpretation, 100 simulated 95% intervals · `6.5.a`
- Before sampling, $(L,U)$ is random and covers $\mu$ with probability 0.95. After computing, say, (1.029, 1.571), nothing is random: it contains $\mu$ or it does not.
- **What to see.** About 95 of the 100 intervals cross the dashed line at $\mu=5.1$. The count is $\text{Bin}(100,0.95)$, so 95 give or take about 2.
- **Avoid saying** "there is a 95% probability that $\mu$ is in (1.029, 1.571)." See [[Interpreting a confidence interval]].

## L11 Ex 4.1: 1 - α CI for σ² · `6.2.i`
- Pivot $Q=\dfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$, free of $\mu$ and $\sigma^2$.
- Equal tails: $P\!\left(\chi^2_{n-1,\alpha/2}\le\dfrac{(n-1)S^2}{\sigma^2}\le\chi^2_{n-1,1-\alpha/2}\right)=1-\alpha$.
- Take reciprocals (this flips the inequalities), then multiply by $(n-1)S^2$.
- **Answer.** $\left(\dfrac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}},\ \dfrac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}}\right)$. The big quantile goes in the lower limit. The interval is not symmetric about $S^2$ because the $\chi^2$ is skewed. See [[Pivotal quantity and the CI for a variance]].

## L11 Ex 4.2: rainfall variance, 95% · `6.2.ii`
- $(n-1)S^2=25(0.45)=11.25$
- $\chi^2_{25,0.025}=13.12$, $\chi^2_{25,0.975}=40.65$
- **Answer.** $\left(\dfrac{11.25}{40.65},\ \dfrac{11.25}{13.12}\right)=$ **(0.277, 0.857)** square inches. For $\sigma$, take square roots: (0.526, 0.926) inches.

## L11 section 5: Bayesian credible interval
The notes give only the definition, no example: $(L,U)$ with $\int_L^U\pi(\theta\mid x)\,d\theta=1-\alpha$, usually equal tails (the $\alpha/2$ and $1-\alpha/2$ posterior quantiles). Unlike a CI, this is a probability statement about $\theta$ given the data. See [[Bayesian credible interval]].
