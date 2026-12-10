---
type: concept
parent: "[[STAT 132 Ontology]]"
prereqs: ["[[Test Statistic and Rejection Region]]", "[[Standard normal table and quantiles]]"]
domain: stats
course: "STAT 132"
status: draft
aliases: ["STAT132.T3"]
ontology_id: "STAT132.T3"
kind: "method"
lectures: [13, 14]
cue: "\"Find the power\", \"probability of type II error\", \"find $c$ so the test has level 0.05\"."
given: "A rejection rule, a distribution, a $\\theta$."
find: "$\\phi(T\\mid\\theta)$, $\\alpha$, $\\beta$, or a cutoff that achieves level $\\alpha_0$."
operation: "1. Write $R$ in terms of the statistic. 2. Under $\\theta$, standardize: $P(\\bar X>c\\mid\\mu)=1-\\Phi\\left(\\frac{c-\\mu}{\\sigma/\\sqrt n}\\right)$. 3. $\\alpha=\\phi(T\\mid\\theta_0)$; $\\beta(\\theta_1)=1-\\phi(T\\mid\\theta_1)$. 4. For a cutoff: set $\\phi(T\\mid\\theta_0)=\\alpha_0$ and solve for $c$."
trap: "Power is computed under the ALTERNATIVE value; level under the null. For composite $H_0:\\mu\\le\\mu_0$ the worst case is the boundary $\\mu_0$."
formula_box: "given"
source: "L13 section 4; Final review guide 2"
certified: false
generated_by: "ontology_render.py"
---

# Type I and II error, power function, level and size

> [!abstract] STAT 132 ontology · `STAT132.T3` · method · L13, L14 · hub [[STAT 132 Ontology]] · certified: no

- **Means:** Type I: reject a true $H_0$. Type II: fail to reject a false $H_0$. [[Power function]] $\phi(T\mid\theta)=P(T\in R\mid\theta)$. Level $\alpha_0$: $\phi(T\mid\theta)\le\alpha_0$ [[For all, for every|for all]] $\theta\in\Theta_0$. Size = $\sup_{\theta\in\Theta_0}\phi(T\mid\theta)$.
- **Cue:** "Find the power", "[[Probability theory|probability]] of type II error", "find $c$ so the test has level 0.05".
- **Given:** A rejection rule, a distribution, a $\theta$.
- **Find:** $\phi(T\mid\theta)$, $\alpha$, $\beta$, or a cutoff that achieves level $\alpha_0$.
- **Operation:** 1. Write $R$ in terms of the statistic. 2. Under $\theta$, standardize: $P(\bar X>c\mid\mu)=1-\Phi\left(\frac{c-\mu}{\sigma/\sqrt n}\right)$. 3. $\alpha=\phi(T\mid\theta_0)$; $\beta(\theta_1)=1-\phi(T\mid\theta_1)$. 4. For a cutoff: set $\phi(T\mid\theta_0)=\alpha_0$ and solve for $c$.
- **Trap:** Power is computed under the ALTERNATIVE value; level under the null. For composite $H_0:\mu\le\mu_0$ the worst case is the boundary $\mu_0$.
- **On the exam sheet:** printed in the formula box

## Rests on (study order)

[[Sum, product and sample notation]] → [[Population, sample, parameter, statistic, estimator]] → [[Null and alternative, simple and composite, one and two-sided]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Test Statistic and Rejection Region]] → [[Standard normal table and quantiles]]

## Unlocks

[[p-value]], [[Confidence intervals and tests are the same thing]], [[Minimize a alpha plus b beta, likelihood ratio test]], [[One-sample t test]]

## Lecture statements

- L13 Def 2.1 null and alternative, Theta_0
- L13 Def 2.2 simple vs composite
- L13 Def 4.1 power function phi(Tgiventheta)
- L13 Def 4.2 level alpha

## On the review guide or a past exam

- Final / Type I and II error, power function, level

## Practice (9)

- [[Bernoulli Test Rejection Threshold]]: Smallest integer $c$ for a Binomial test with size $\le\alpha_0$
- [[Exam Scores CLT Test]]: $n=25$, $\bar x=78$, $s^2=25$: hypotheses, statistic, $z=-2$
- [[Z Test for Normal Mean (Known Variance)]]: Exact level $\alpha_0$ two-sided $z$ test
- HW5 P1: Uniform$[0,\theta]$, one $X$, $H_0:\theta=1$ vs 2: test with $\alpha=0$, $\beta<1$
- HW5 P4: Three chips, reject if two match: significance level
- Disc8 P1: Exponential, reject if $X\ge1$: power function, level
- Disc8 P2: Uniform, reject if $\max\le1.5$: power function, level
- Disc8 P3: $n=25$, $\sigma=1$: $c$ for $|\bar X-\mu_0|\ge c$ at level 0.05
- Disc8 P4: Power of $\sqrt n(\bar X-\mu_0)\ge c$ increasing; $c$ for level 0.05

## Related notes

[[Type I and Type II Error]], [[Power Function]], [[Level and Size of a Test]]

Source: L13 section 4; Final review guide 2. Generated from `STAT 132 Ontology.toml`; edit the TOML, not this note.
