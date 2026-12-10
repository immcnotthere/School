---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 17 Solved: Chi-Square Tests

Every worked example in this lecture, solved. The tag after each title is its code in [[STAT 132 Solution Paths]]. The p-value brackets use only table values, so you can reproduce them on the exam. The exact value in brackets is there to check against.


- Goodness of fit ([[Chi-square goodness-of-fit test]]): $Q=\sum\dfrac{(N_i-E_i)^2}{E_i}$ with $E_i=np_i^{(0)}$, df $k-1$.
- Independence ([[Chi-square test of independence (contingency table)]]): $E_{ij}=\dfrac{(\text{row}_i)(\text{col}_j)}{n}$, df $(R-1)(C-1)$.
- In both, reject when $Q\ge\chi^2_{\text{df},1-\alpha}$, and the p-value is the upper tail.

## L17 Ex 2.1: 10% defective claim · `8.10.c.i`, `8.10.c.ii`
- $H_0:p=0.10$ vs $H_1:p\ne0.10$. Expected counts are 10 and 90.
- $Q=\dfrac{(16-10)^2}{10}+\dfrac{(84-90)^2}{90}=3.6+0.4=4.0$, df 1
- $\chi^2_{1,0.95}=3.841$. Since $4.0>3.841$, **reject $H_0$.**
- p-value: $3.841<4.0<5.024$ gives **$0.025<p<0.05$** (exact 0.0455).

## L17 Ex 2.2: blood types, alpha0 = 0.01 · `8.10.a.i`
- $H_0:(p_A,p_B,p_{AB},p_O)=(\frac13,\frac18,\frac1{24},\frac12)$ vs $H_1$: at least one differs.
- $E=6004p$: 2001.33, 750.5, 250.17, 3002.0

  | | A | B | AB | O |
  |---|---|---|---|---|
  | $(N-E)^2/E$ | 12.90 | 0.21 | 1.96 | 5.29 |

- $Q=20.36$, df 3
- $\chi^2_{3,0.99}=11.34$. Since $20.36>11.34$, **reject $H_0$**: the student's ratios are wrong.
- p-value: $p<0.001$, since $\chi^2_{3,0.999}=16.27$ (exact 0.00014).

## L17 Ex 3.1: field of study vs candidate, alpha0 = 0.05 · `8.11.i`
- $H_0$: field and preference are independent.
- Expected counts ($E_{ij}=$ row total × column total / 200):

  | | D | R | U |
  |---|---|---|---|
  | Science | 27.14 | 18.88 | 12.98 |
  | Humanities | 22.08 | 15.36 | 10.56 |
  | Fine Arts | 17.48 | 12.16 | 8.36 |
  | Medical | 25.30 | 17.60 | 12.10 |

- $Q=6.68$, df $(4-1)(3-1)=6$
- $\chi^2_{6,0.95}=12.59$. Since $6.68<12.59$, **do not reject**: there is no evidence of dependence.
- p-value: $5.348<6.68<7.841$ gives $0.25<p<0.5$ (exact 0.35).

## L17 Ex 3.2: Montana finances vs income, alpha0 = 0.1 · `8.11.i`, `8.11.ii`
- Expected counts:

  | | Worse | Same | Better |
  |---|---|---|---|
  | Under 20k | 12.68 | 16.66 | 17.66 |
  | 20k-35k | 22.40 | 29.42 | 31.18 |
  | Over 35k | 15.92 | 20.92 | 22.16 |

- $Q=9.63$, df $(3-1)(3-1)=4$
- $\chi^2_{4,0.90}=7.779$. Since $9.63>7.779$, **reject $H_0$**: financial status depends on income.
- p-value: $9.488<9.63<11.14$ gives **$0.025<p<0.05$** (exact 0.047).
