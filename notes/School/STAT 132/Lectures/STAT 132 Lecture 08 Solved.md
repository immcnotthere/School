---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
---
# STAT 132 Lecture 8 Solved: The Chi-Square Distribution

Every worked example in this lecture, solved. The tag after each title is its code in the STAT 132 Method Tree. Exact values in brackets are there to check against.


$\chi^2_m$ has pdf $\dfrac{1}{2^{m/2}\Gamma(m/2)}x^{m/2-1}e^{-x/2}$, mean $m$, variance $2m$ (see [[Chi-Square Distribution]]).

## L8 Thm 1.1 proof: cX is Gamma(m/2, 1/(2c)) · `5.3.c`
- $\chi^2_m$ is $\text{Gamma}(\frac m2,\frac12)$: match the pdf to $\frac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}$.
- $Y=cX$ has $f_Y(y)=\frac1cf_X(y/c)=\dfrac{1}{c\,2^{m/2}\Gamma(m/2)}\left(\frac yc\right)^{m/2-1}e^{-y/(2c)}=\dfrac{(1/(2c))^{m/2}}{\Gamma(m/2)}y^{m/2-1}e^{-y/(2c)}$.
- **Answer.** That is the $\text{Gamma}\!\left(\frac m2,\frac1{2c}\right)$ pdf.

## L8 Thm 1.2 proof: Z^2 is chi-square 1 · `5.3`
- For $y>0$: $F_Y(y)=P(-\sqrt y\le Z\le\sqrt y)=2\Phi(\sqrt y)-1$.
- $f_Y(y)=2\phi(\sqrt y)\cdot\dfrac1{2\sqrt y}=\dfrac{1}{\sqrt{2\pi}}y^{-1/2}e^{-y/2}$.
- Since $\Gamma(\frac12)=\sqrt\pi$, this is $\dfrac{1}{2^{1/2}\Gamma(1/2)}y^{1/2-1}e^{-y/2}$, **the $\chi^2_1$ pdf**. With additivity, $\sum_{i=1}^m Z_i^2\sim\chi^2_m$. See [[Square of a Standard Normal Is Chi-Square]].

## L8 Ex 1.1: simulated sum of 3 squared normals (R demo)
Not a problem. The histogram of $X_1^2+X_2^2+X_3^2$ matches the $\chi^2_3$ density, checking Thm 1.2 plus additivity.

## L8 Ex 2.1: n sigma-hat^2 / sigma^2, mu known · `5.4.a.i`
- $\dfrac{n\hat\sigma^2}{\sigma^2}=\sum_{i=1}^n\left(\dfrac{X_i-\mu}{\sigma}\right)^2$
- Each $\frac{X_i-\mu}\sigma\sim N(0,1)$, independent, so the sum of squares is chi-square.
- **Answer.** $\dfrac{n\hat\sigma^2}{\sigma^2}\sim\chi^2_n$. It is $n$ df, not $n-1$, because $\mu$ is known.

## L8 Ex 2.2: sampling distribution of sigma-hat^2 · `5.4.a.i`, `5.3.c`
- $\hat\sigma^2=\dfrac{\sigma^2}nW$ with $W\sim\chi^2_n$.
- Thm 1.1 with $c=\sigma^2/n$.
- **Answer.** $\hat\sigma^2\sim\text{Gamma}\!\left(\frac n2,\frac n{2\sigma^2}\right)$. Check: mean $=\frac{n/2}{n/(2\sigma^2)}=\sigma^2$.

## L8 Ex 2.3: cereal boxes, P(0.2 <= MLE <= 0.4) · `5.4.a.ii`
- $W=\dfrac{10\hat\sigma^2}{0.25}=40\hat\sigma^2\sim\chi^2_{10}$.
- $0.2\le\hat\sigma^2\le0.4\iff8\le W\le16$.
- Table: $\chi^2_{10,0.90}=15.99$, so $F(16)\approx0.90$. $8$ is between $\chi^2_{10,0.25}=6.737$ and $\chi^2_{10,0.50}=9.342$; interpolating, $F(8)\approx0.37$.
- **Answer.** $P\approx0.90-0.37=$ **0.53** (exact 0.529).
