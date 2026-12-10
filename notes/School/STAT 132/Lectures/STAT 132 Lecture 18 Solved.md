---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 18 Solved: Bayesian Hypothesis Testing

Every worked example and in-class proof in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]].


Rule from [[Bayesian test with costs w0 and w1]] and [[Bayes Test via Posterior Probability]]. $w_0$ is the cost of rejecting a true $H_0$, $w_1$ the cost of accepting a false $H_0$, and $P_0=P(H_0\mid x)$:
- **Reject $H_0$ iff $P_0\le\dfrac{w_1}{w_0+w_1}$.**

## L18 Thm 2.1: proof of the Bayes decision rule · `9.1`
- Posterior expected loss of $d_1$ (reject): $w_0P_0+0\cdot(1-P_0)=w_0P_0$.
- Posterior expected loss of $d_0$ (accept): $0\cdot P_0+w_1(1-P_0)=w_1(1-P_0)$.
- Pick the smaller. Reject iff $w_0P_0\le w_1(1-P_0)\iff(w_0+w_1)P_0\le w_1\iff P_0\le\dfrac{w_1}{w_0+w_1}$.
- (At equality both losses tie; the lecture breaks the tie toward rejecting.)

## L18 Ex 3.1: Bernoulli, Beta(2, 2) prior, H0: theta <= 0.5 · `9.1.b`
- **Threshold.** $\dfrac{w_1}{w_0+w_1}=\dfrac5{100}=0.05$.
- **Posterior** ([[Beta-Bernoulli Update]]): $\text{Beta}(2+8,\ 2+4)=\text{Beta}(10,6)$, mean $10/16=0.625$.
- **$P_0$.** For integer parameters, $P(\text{Beta}(a,b)\le x)=P(\text{Bin}(a+b-1,x)\ge a)$, so
  $P_0=P(\text{Bin}(15,0.5)\ge10)=\dfrac{\sum_{k=10}^{15}\binom{15}k}{2^{15}}=\dfrac{4944}{32768}=0.1509$.
- $0.1509>0.05$, so **do not reject $H_0$.** The data lean toward $\theta>0.5$, but a 95-to-5 cost ratio needs $P_0\le0.05$.

## L18 Ex 3.2: Poisson, Gamma(2, 1) prior, H0: theta <= 5 · `9.1.b`
- **Threshold.** $\dfrac{w_1}{w_0+w_1}=\dfrac1{100}=0.01$.
- **Posterior** ([[Gamma-Poisson Update]], shape-rate): $\text{Gamma}(2+64,\ 1+10)=\text{Gamma}(66,11)$, mean $66/11=6$.
- **$P_0$.** For integer shape, $P(\text{Gamma}(a,b)\le t)=P(\text{Pois}(bt)\ge a)$, so
  $P_0=P(\text{Pois}(55)\ge66)=0.0814$.
- Pencil check: the posterior sd is $\sqrt{66}/11=0.739$, so $z=(5-6)/0.739=-1.35$ and $\Phi(-1.35)=0.088$, the same decision.
- $0.0814>0.01$, so **do not reject $H_0$.**

## L18 Ex 3.3: Normal, known variance, N(10, 4) prior, H0: theta <= 11 · `9.1.b`
- **Threshold.** Equal costs give $\dfrac{w_1}{w_0+w_1}=0.5$. So reject iff $P(\theta\le11\mid x)\le0.5$ iff the posterior mean $\mu_1\ge11$ (the normal posterior is symmetric).
- **Posterior** ([[Normal-Normal Update]]): $\mu_1=\dfrac{\sigma^2\mu_0+n\tau_0^2\bar x}{\sigma^2+n\tau_0^2}=\dfrac{10\sigma^2+448}{\sigma^2+40}$, $\ \tau_1^2=\dfrac{4\sigma^2}{\sigma^2+40}$.
- The notes give no $\sigma^2$, and I know no DeGroot value for it, so solve in general:
  $\mu_1\ge11\iff10\sigma^2+448\ge11\sigma^2+440\iff\sigma^2\le8$.
- **Answer. Reject $H_0$ iff $\sigma^2\le8$.** Worked values:

  | $\sigma^2$ | $\mu_1$ | $\tau_1$ | $P_0=\Phi\!\left(\frac{11-\mu_1}{\tau_1}\right)$ | decision |
  |---|---|---|---|---|
  | 1 | 11.171 | 0.312 | $\Phi(-0.55)=0.292$ | reject |
  | 4 | 11.091 | 0.603 | $\Phi(-0.15)=0.440$ | reject |
  | 8 | 11.000 | 0.816 | $0.500$ | reject (tie) |
  | 16 | 10.857 | 1.069 | $\Phi(0.13)=0.553$ | do not reject |

- If your class used $\sigma^2=4$ (i.e. $\sigma=2$): $P_0=0.440\le0.5$, **reject $H_0$.**
