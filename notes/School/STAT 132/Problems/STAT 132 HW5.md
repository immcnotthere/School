---
type: problem
parent: "[[STAT 132]]"
domain: stats
course: "STAT 132"
status: draft
source: "STAT132/files/homework/STAT132 HW 05.pdf"
uses:
  - "[[Hypothesis Testing]]"
  - "[[Type I and Type II Error]]"
  - "[[Likelihood Ratio Test]]"
  - "[[One-Sided t Test]]"
  - "[[Two-Sample t Test]]"
  - "[[Sample Mean and Sample Variance]]"
---
# STAT 132 HW5 — Problem decomposition

[Original homework PDF](../../../../STAT132/files/homework/STAT132%20HW%2005.pdf)

Source: Homework 5, page 1. Problem descriptions below are paraphrases; solutions are independently derived, not an instructor key.

## Recognition map

| Q | Signal | Method | Lecture |
|---|---|---|---|
| 1 | Two fixed parameter values; zero type I error | Compare supports and construct rejection region | L14 |
| 2 | Minimize sum of two error probabilities | Compare binomial PMFs pointwise | L14; L1 §1.5 |
| 3 | At least 20; one sample; variance unspecified | Lower-tail one-sample t test | L15; L10 §2.1 |
| 4 | Given rejection rule; find significance | Probability of rejection under null | Hypothesis testing; L1 §1.1 |
| 5 | Two independent samples; common unknown variance; different means | Two-sided pooled t test | L15 / two-sample t-test material; L10 |

Lecture 14 is titled Simple hypothesis tests; Lecture 15 is titled The t test. The mappings are topical, not verified page references for those two lectures.

## HW5.1 — Uniform support and type I/II error

**Given:** $X\sim U(0,\omega)$, $H_0:\omega=1$, $H_1:\omega=2$, one observation.

**Find:** A decision function with zero type I error and type II error strictly below one.

### HW5.1.1 — Translate the requested properties
- [[Type I and Type II Error]]: $\alpha=P_0(\text{reject }H_0)$; $\beta=P_1(\text{fail to reject }H_0)$.
- Need $\alpha=0$, $\beta<1$.
- A rejection region $R$ must be impossible under $H_0$ but possible under $H_1$.

### HW5.1.2 — Compare supports
- Under $H_0$: $0\le X\le1$.
- Under $H_1$: $0\le X\le2$.
- Choose $R=\{X>1\}$; reject on $R$, otherwise fail to reject.

### HW5.1.3 — Verify both constraints
$$\alpha=P(X>1\mid\omega=1)=0.$$
$$\beta=P(X\le1\mid\omega=2)=\frac12<1.$$
**Answer:** $\delta(X)=\mathbf1\{X>1\}$, with $\alpha=0$ and $\beta=1/2$.

**Dependency:** Uniform CDF $F(x)=x/\omega$ on $[0,\omega]$ (L1); no optimization or differentiation required.

## HW5.2 — Optimal coin test

**Given:** $X$ counts heads in 3 independent flips, $H_0:p=1/2$, $H_1:p=3/4$.

**Find:** A rejection decision for each $x=0,1,2,3$ minimizing $\alpha+\beta$.

### HW5.2.1 — Identify the distribution
$$X\sim\operatorname{Bin}(3,p),\quad f_p(x)=\binom3x p^x(1-p)^{3-x}.$$

### HW5.2.2 — Decompose the objective
$$\alpha+\beta=\sum_{x\in R}f_0(x)+\sum_{x\notin R}f_1(x).$$
For each outcome, rejecting contributes $f_0(x)$, while not rejecting contributes $f_1(x)$; choose whichever contribution is smaller. Thus reject if $f_1(x)>f_0(x)$ (either decision on a tie).

### HW5.2.3 — Evaluate the PMFs
| $x$ | $f_0(x)$ | $f_1(x)$ | Decision |
|---|---:|---:|---|
| 0 | 8/64 | 1/64 | Fail to reject |
| 1 | 24/64 | 9/64 | Fail to reject |
| 2 | 24/64 | 27/64 | Reject |
| 3 | 8/64 | 27/64 | Reject |

### HW5.2.4 — Verify the minimum
$$\alpha=(24+8)/64=1/2,\qquad \beta=(1+9)/64=5/32.$$
$$\alpha+\beta=21/32.$$
**Answer:** reject exactly when $X\ge2$.

**Dependency:** Binomial PMF (L1 §1.5), [[Type I and Type II Error]], [[Likelihood Ratio Test]]. This is equal weighting of the two errors, not a fixed-size Neyman–Pearson problem.

## HW5.3 — Toy Yoda fuel economy

**Given:** $n=9$, claim $\mu\ge20$ mpg, significance $\alpha=.05$; observations 15.6, 18.6, 18.3, 20.1, 21.5, 18.4, 19.1, 20.4, 19.0.

**Find:** Whether the data provide evidence against the claim.

### HW5.3.1 — Translate language into hypotheses
$$H_0:\mu\ge20,\qquad H_1:\mu<20.$$
"At least" belongs to the null; the alternative points left.

### HW5.3.2 — Select the statistic
Unknown population variance + one sample + normal model assumed $\Rightarrow$ [[One-Sided t Test]].
$$T=\frac{\bar X-20}{S/\sqrt n},\qquad S^2=\frac{\sum_i(X_i-\bar X)^2}{n-1}.$$
At the boundary $\mu=20$, $T\sim t_8$. For larger null means, lower-tail rejection is less probable.

### HW5.3.3 — Compute the inputs
$$\bar x=171/9=19,\quad \sum_i(x_i-19)^2=22,$$
$$s^2=22/8=2.75,\quad s=1.6583,\quad SE=1.6583/3=0.5528.$$
$$t_{\rm obs}=(19-20)/0.5528=-1.8091.$$

### HW5.3.4 — Compare to the rejection boundary
Lower tail, $\alpha=.05$, df $=8$: reject when $T<-1.860$ (L10 p.6 t table).
$$-1.8091>-1.860,\quad p\approx.0540>.05.$$
**Answer:** fail to reject $H_0$; insufficient evidence that mean mileage is below 20 mpg.

### HW5.3.5 — State assumptions
Independent, identically distributed mileage observations, approximately normal population (particularly important at $n=9$), unknown finite positive variance, and driving conditions representative of the claim. Repeated measurements on a single vehicle may be dependent and cannot automatically represent all cars.

## HW5.4 — Three colored chips

**Given:** three draws with replacement; under $H_0$, red, green, blue each have probability $1/3$. Reject if at least two drawn chips share a color.

**Find:** significance level, not a new rejection rule.

### HW5.4.1 — Identify the required probability
$$\alpha=P_{H_0}(\text{at least two same color}).$$

### HW5.4.2 — Find the simpler complementary event
The complement is that all three colors are different.
- First draw: any color, probability $1$.
- Second draw: differs from first, probability $2/3$.
- Third draw: differs from both previous colors, probability $1/3$.

### HW5.4.3 — Apply multiplication and complement
$$P_0(\text{all different})=1\cdot\frac23\cdot\frac13=\frac29.$$
$$\alpha=1-\frac29=\frac79.$$
**Answer:** significance level $7/9\approx0.7778$. No chi-square table needed.

**Dependency:** independent draws with replacement, conditional multiplication and complement (L1 §1.1); [[Type I and Type II Error]].

## HW5.5 — Drug A versus Drug B

**Given:** independent normal samples with common unknown variance; $n_A=8$, $n_B=6$, $\alpha=.10$.

- A: 1.23, 1.42, 1.41, 1.62, 1.55, 1.51, 1.60, 1.76.
- B: 1.76, 1.41, 1.87, 1.49, 1.67, 1.81.

### HW5.5.1 — Identify hypotheses and tail
$$H_0:\mu_A=\mu_B,\qquad H_1:\mu_A\ne\mu_B.$$
"Different" means two-sided (unlike Discussion 9 Q3, which uses these same data with a directional alternative).

### HW5.5.2 — Select the method
Two independent samples + normal + equal unknown variance $\Rightarrow$ pooled [[Two-Sample t Test]].
$$S_p^2=\frac{(n_A-1)S_A^2+(n_B-1)S_B^2}{n_A+n_B-2}.$$
$$T=\frac{\bar X_A-\bar X_B}{S_p\sqrt{1/n_A+1/n_B}}\sim t_{n_A+n_B-2}\quad(H_0).$$

### HW5.5.3 — Compute sample summaries
| Quantity | A | B |
|---|---:|---:|
| Sample size | 8 | 6 |
| Sample mean | 1.5125 | 1.668333 |
| Sample variance | 0.02582143 | 0.03353667 |

$$s_p^2=\frac{7(0.02582143)+5(0.03353667)}{12}=0.02903611.$$
$$SE=\sqrt{0.02903611(1/8+1/6)}\approx0.09203.$$
$$t_{\rm obs}=\frac{1.5125-1.668333}{0.09203}\approx-1.6934.$$

### HW5.5.4 — Choose the critical value
$$df=8+6-2=12,\quad \alpha/2=.05,\quad t_{12,.95}=1.782.$$
Reject if $|T|>1.782$ (L10 p.6 t table).
$$1.6934<1.782,\qquad p\approx.1162>.10.$$

**Answer:** fail to reject $H_0$; insufficient evidence of a difference in mean drug concentrations.

## Final recall checklist
- [ ] Translate the requested error rate into a probability under the correct hypothesis.
- [ ] Build a rejection region by comparing supports or pointwise PMFs.
- [ ] Choose a one-sided versus two-sided alternative from the wording.
- [ ] Calculate sample variance with denominator $n-1$.
- [ ] Distinguish one-sample $df=n-1$ from pooled $df=n_A+n_B-2$.
- [ ] Report fail to reject, not proof that the null is true.
