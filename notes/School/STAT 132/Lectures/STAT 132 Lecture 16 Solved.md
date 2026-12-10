---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 16 Solved: Two-Sample t Tests

Every worked example in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. The p-value brackets use only table values, so you can reproduce them on the exam. The exact value in brackets is there to check against.


$U=\dfrac{\sqrt{m+n-2}\,(\bar X-\bar Y)}{\sqrt{\frac1m+\frac1n}\sqrt{SS_X+SS_Y}}\sim t_{m+n-2}$ when $\mu_1=\mu_2$ (see [[Two-sample t test (equal variances)]]).

## L16 Thm 2.1 proof sketch · `5.6` style
1. $\bar X-\bar Y\sim N\!\left(0,\sigma^2(\frac1m+\frac1n)\right)$, so $Z=\dfrac{\bar X-\bar Y}{\sigma\sqrt{1/m+1/n}}\sim N(0,1)$.
2. $\dfrac{SS_X}{\sigma^2}\sim\chi^2_{m-1}$ and $\dfrac{SS_Y}{\sigma^2}\sim\chi^2_{n-1}$ are independent, so $W=\dfrac{SS_X+SS_Y}{\sigma^2}\sim\chi^2_{m+n-2}$.
3. $W$ is independent of $Z$, because each sample mean is independent of its own sample variance.
4. $\dfrac{Z}{\sqrt{W/(m+n-2)}}=U$, and $\sigma$ cancels. So $U\sim t_{m+n-2}$.

## L16 Ex 4.1: seeded clouds, alpha0 = 0.01 · `8.8.a.i`
- $U=\dfrac{\sqrt{50}(5.13-3.99)}{\sqrt{2/26}\sqrt{131.35}}=2.536$
- $t_{50,0.99}=2.403$. Since $2.536>2.403$, **reject $H_0$**: seeding increases log-rainfall.
- p-value: $2.403<2.536<2.678$ gives $0.005<p<0.01$ (exact 0.0072).

## L16 Ex 4.2: cholesterol drugs A vs B, alpha0 = 0.05 · `8.8.a.i`
- $m=12$, $n=15$, df 25
- $U=\dfrac{\sqrt{25}(35.2-30.4)}{\sqrt{\frac1{12}+\frac1{15}}\sqrt{108.6+94.2}}=\dfrac{5(4.8)}{(0.3873)(14.241)}=4.351$
- $t_{25,0.95}=1.708$. Since $4.351>1.708$, **reject $H_0$**: drug A reduces cholesterol more.
- p-value: $4.351>3.725=t_{25,0.9995}$ gives $p<0.0005$ (exact 0.0001).

## L16 Ex 4.3: meal plans A vs B, two-sided, alpha0 = 0.05 · `8.8.c.i`
- $m=20$, $n=22$, df 40
- $U=\dfrac{\sqrt{40}(12.5-14.6)}{\sqrt{\frac1{20}+\frac1{22}}\sqrt{105.0+120.8}}=\dfrac{6.325(-2.1)}{(0.3090)(15.027)}=-2.861$
- $t_{40,0.975}=2.021$. Since $|{-2.861}|>2.021$, **reject $H_0$**: the mean weight loss differs (Plan B is higher).
- p-value: $2.704<2.861<3.307$ gives $0.002<p<0.01$ (exact 0.0067).
