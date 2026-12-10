---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 10 Solved: The t Distribution

Every worked example and proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. Table values are the ones you can look up on the exam. The exact value in brackets is there to check against.


$T=\dfrac{Z}{\sqrt{Y/m}}\sim t_m$ for independent $Z\sim N(0,1)$, $Y\sim\chi^2_m$. Mean 0 for $m>1$, variance $\frac m{m-2}$ for $m>2$ (see [[t Distribution]]).

## L10 Thm 2.1 proof: U = √n(X̄ - μ)/S is t with n-1 df · `5.6.a`
1. $Z=\dfrac{\sqrt n(\bar X-\mu)}\sigma\sim N(0,1)$ (L9 §1.2).
2. $Y=\dfrac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$ (L9 §1.3).
3. $Z$ depends only on $\bar X$ and $Y$ only on $S^2$, which are independent (L9 §1.4).
4. $\dfrac{Z}{\sqrt{Y/(n-1)}}=\dfrac{\sqrt n(\bar X-\mu)/\sigma}{\sqrt{S^2/\sigma^2}}=\dfrac{\sqrt n(\bar X-\mu)}{S}=U$, and $\sigma$ cancels. So **$U\sim t_{n-1}$.** See [[t Distribution of the Sample Mean]].

## L10 Ex 3.1: P(-2 ≤ T ≤ 2) for t5 · `5.6.b`
- By symmetry, $P(-2\le T\le2)=2P(T\le2)-1$.
- $t_5$ row: $t_{5,0.95}=2.015\approx2$, so $P(T\le2)\approx0.95$.
- **Answer.** $\approx2(0.95)-1=$ **0.90** (exact 0.898).

## L10 Ex 3.2: distribution of √10(X̄ - 50)/S · `5.6.a`
- Thm 2.1 with $n=10$, $\mu=50$.
- **Answer.** $t_9$. The known $\sigma^2=4$ is not used, because $S$ replaces $\sigma$.

## L10 Ex 3.3: 90th percentile of X̄, n = 26 · `5.6.b`
- $P(\bar X\le x)=0.90\iff P\!\left(U\le\dfrac{\sqrt{26}(x-\mu)}{S}\right)=0.90$ with $U\sim t_{25}$.
- So $\dfrac{\sqrt{26}(x-\mu)}{S}=t_{25,0.90}=1.316$.
- **Answer.** $x=\mu+\dfrac{1.316}{\sqrt{26}}S=$ **$\mu+0.258\sqrt{S^2}$**.

## L10 Ex 3.4: cheese, find c, n = 20 · `5.6.a`
- The notes leave the probability blank. The professor said in class to use 0.95.
- $\bar X\le\mu+cS\iff U=\dfrac{\sqrt{20}(\bar X-\mu)}S\le c\sqrt{20}$, with $U\sim t_{19}$.
- $c\sqrt{20}=t_{19,0.95}=1.729$
- **Answer.** $c=1.729/\sqrt{20}=$ **0.387**.
