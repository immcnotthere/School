---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 14 Solved: Simple Hypothesis Tests

Every worked example in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. The p-value brackets use only table values, so you can reproduce them on the exam. The exact value in brackets is there to check against.


Rules from [[Minimize a alpha plus b beta, likelihood ratio test]] and [[Most powerful test at level alpha_0 (Neyman-Pearson)]]:
- To minimize $a\alpha+b\beta$, reject iff $\dfrac{f_1(x)}{f_0(x)}\ge\dfrac ab$.
- For the most powerful test at level $\alpha_0$, reject iff $\dfrac{f_1}{f_0}>k$, with $k$ set so that $\alpha=\alpha_0$.

## L14 Ex 4.1: most powerful test, N(0,1) vs N(1,1) · `8.4.b.i`
- **E0.** $\dfrac{f_1(x)}{f_0(x)}=\dfrac{\exp(-\frac12\sum(x_i-1)^2)}{\exp(-\frac12\sum x_i^2)}=\exp\!\left(\sum x_i-\tfrac n2\right)$
- **E1.** This is increasing in $\sum x_i$, so $\dfrac{f_1}{f_0}>k\iff\bar x>c$.
- **E2.** Under $H_0$, $\bar X\sim N(0,1/n)$, so $P(\bar X>c\mid\theta=0)=\alpha_0\Rightarrow c=\dfrac{z_{1-\alpha_0}}{\sqrt n}$.
- **Answer.** Reject $H_0$ iff $\bar X>z_{1-\alpha_0}/\sqrt n$.

## L14 Ex 4.2: Type II error with n = 9 (take alpha0 = 0.05) · `8.4.b.i`, `8.2.a`
- $c=1.645/3=0.548$
- $\beta=P(\bar X\le0.548\mid\theta=1)=\Phi\!\left(\dfrac{0.548-1}{1/3}\right)=\Phi(-1.355)=$ **0.088**. Power is 0.912.

## L14 Ex 4.3: Bernoulli 0.2 vs 0.4, alpha0 <= 0.05 · `8.4.b.iii`, `8.2.d`
- **E0.** $\dfrac{f_1}{f_0}=\dfrac{0.4^y0.6^{n-y}}{0.2^y0.8^{n-y}}=\left(\tfrac83\right)^y\left(\tfrac34\right)^n$, which is increasing in $y$, so the test rejects for $Y\ge c$.
- **E1.** Under $H_0$, $Y\sim\text{Bin}(n,0.2)$. Take the smallest $c$ with $P(Y\ge c\mid0.2)\le0.05$.
- The notes leave $n$ blank. With DeGroot's $n=20$:

  | $c$ | $\alpha=P(Y\ge c\mid0.2)$ | power $P(Y\ge c\mid0.4)$ |
  |---|---|---|
  | 7 | 0.0867 (too big) | 0.750 |
  | **8** | **0.0321** | **0.584** |
  | 9 | 0.0100 | 0.404 |

- **Answer.** Reject iff $Y\ge8$. The size is 0.032, not exactly 0.05, because $Y$ is discrete.
