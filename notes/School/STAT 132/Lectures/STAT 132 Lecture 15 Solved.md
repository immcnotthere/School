---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 15 Solved: The t Test

Every worked example in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. The p-value brackets use only table values, so you can reproduce them on the exam. The exact value in brackets is there to check against.


$T=\dfrac{\bar X-\mu_0}{S/\sqrt n}\sim t_{n-1}$ (see [[One-sample t test]]).

| $H_1$ | Reject if | p-value |
|---|---|---|
| $\mu>\mu_0$ | $T\ge t_{n-1,1-\alpha}$ | $1-T_{n-1}(t)$ |
| $\mu<\mu_0$ | $T\le -t_{n-1,1-\alpha}$ | $T_{n-1}(t)$ |
| $\mu\ne\mu_0$ | $\lvert T\rvert\ge t_{n-1,1-\alpha/2}$ | $2[1-T_{n-1}(\lvert t\rvert)]$ |

## L15 Ex 3.1: one-sided regions in terms of X̄ · `8.6.a.i`, `8.6.b.i`
- Upper ($H_1:\mu>\mu_0$): reject iff $\bar X\ge\mu_0+t_{n-1,1-\alpha_0}\,S/\sqrt n$.
- Lower ($H_1:\mu<\mu_0$): reject iff $\bar X\le\mu_0-t_{n-1,1-\alpha_0}\,S/\sqrt n$.

## L15 Ex 3.2: soda machine · `8.1.b`, `8.6.b.i`
- "Claims it does not underfill" puts the equality in $H_0$: $H_0:\mu\ge500$ vs $H_1:\mu<500$.
- $S=\sqrt{5.76}=2.4$
- $T=\dfrac{498.5-500}{2.4/\sqrt{10}}=-1.976$
- Cutoff: $-t_{9,0.95}=-1.833$. Since $-1.976<-1.833$, **reject $H_0$**: the machine underfills on average.

## L15 Ex 3.3: bracket that p-value · `8.6.b.ii`
- $p=T_9(-1.976)=1-T_9(1.976)$
- $t_{9,0.95}=1.833<1.976<2.262=t_{9,0.975}$, so **$0.025<p<0.05$** (exact 0.040).

## L15 Ex 4.1: two-sided region in terms of X̄ · `8.6.c.i`
Reject iff $|\bar X-\mu_0|\ge t_{n-1,1-\alpha_0/2}\,S/\sqrt n$, i.e. $\bar X$ lies outside $\mu_0\pm t\,S/\sqrt n$.

## L15 Ex 4.2: Egyptian skulls · `8.6.c.i`
- $H_0:\mu=140$ vs $H_1:\mu\ne140$
- $T=\dfrac{131.37-140}{5.129/\sqrt{30}}=-9.216$
- $t_{29,0.975}=2.045$. Since $9.216>2.045$, **reject $H_0$.**

## L15 Ex 4.3: bracket that p-value · `8.6.c.ii`
- $p=2[1-T_{29}(9.216)]$
- $9.216$ is beyond the last table column ($t_{29,0.9995}=3.659$), so **$p<0.001$** (exact $4\times10^{-10}$).

## L15 Ex 5.1: energy drink pulse, paired · `8.7.a.i`
- The data are already differences $D_i$ (after minus before). "Mean increase" gives $H_0:\mu_D\le0$ vs $H_1:\mu_D>0$.
- $\bar d=23/10=2.3$, $\sum(d_i-\bar d)^2=44.1$, $S_D=\sqrt{44.1/9}=2.214$
- $T=\dfrac{2.3}{2.214/\sqrt{10}}=3.286$
- $t_{9,0.95}=1.833$. Since $3.286>1.833$, **reject $H_0$**: the mean pulse rises.
- p-value: $3.250<3.286<4.297$ gives $0.001<p<0.005$ (exact 0.0047).

## L15 Ex 5.2: sleep medication, paired · `8.1.a`, `8.7.c.i`
- "Changes" means two-sided: $H_0:\mu_D=0$ vs $H_1:\mu_D\ne0$, where $D$ = medication minus baseline.
- $T=\dfrac{0.46}{0.55/\sqrt{15}}=3.239$
- $t_{14,0.975}=2.145$. Since $3.239>2.145$, **reject $H_0$**: the medication changes mean sleep (it increases it).
- p-value: $2.977<3.239<3.787$ gives a one-tail area between 0.001 and 0.005, so $0.002<p<0.01$ (exact 0.0059).
