---
type: study
parent: "[[AM 20 Ontology]]"
status: draft
exams: ["AM 20 Final 2026-12-09 08:00", "STAT 132 Final 2026-12-09 16:00"]
generated_by: "finals_triage.py"
---

# Finals triage: every homework problem, the skills it needs

Go top to bottom; AM 20 first, since it is the earlier exam. For each problem:
1. **Learn first** lists skills appearing for the first time in this list, prerequisites first. Open each note (cue, given, find, operation, trap) before the problem.
2. **Do** is the skill that solves it. Work the problem from the homework PDF without notes.
3. Fill `prep::` with 0-5 (0 can't start, 3 can do with my note sheet or notes, 5 cold) and tick the box.

Weak spots so far (filled `prep` below 3):

```dataview
TASK FROM "School/STAT 132/Study"
WHERE file.path = this.file.path AND prep AND prep < 3
```

## AM 20 (63 homework problems)

Wed 12-09 08:00-11:00, closed book, cumulative (Exam 3 was the practice final).
Hub: [[AM 20 Ontology]].


### AM 20 HW 1

- [ ] **AM 20 HW1 Q1** · $\frac{dp}{dt}=\frac12p-a$, $p(0)=200$, $p(3)=50$: find $a$, then the solution [prep:: ]
    - Learn first: [[Derivative rules]] → [[Differential equation; independent vs dependent variable]] → [[Classify, ODE or PDE, order, linear or nonlinear]] → [[Choose a first-order method]] → [[Integration, substitution and by parts]] → [[First-order linear, integrating factor]] → [[Solving for the constants (small linear systems)]] → [[Initial value problem and general solution]]
    - Do: [[First-order linear, integrating factor]], [[Initial value problem and general solution]]
    - Cue for First-order linear, integrating factor: $y$ and $y'$ appear only to the first power and the $y$ term has a function of $t$ in front: "$ty'+2y=...$".
    - First-order linear, integrating factor on the exam: formula printed in the box
    - Cue for Initial value problem and general solution: "$y(0)=...$" next to the equation.
- [ ] **AM 20 HW1 Q2** · $p'=rp$, population doubles in 30 days: find $r$ [prep:: ]
    - Learn first: [[Quadratic formula and the discriminant]] → [[Separable equations]] → [[Build an ODE from a description (modeling)]]
    - Do: [[Separable equations]], [[Build an ODE from a description (modeling)]]
    - Cue for Separable equations: Right side factors into $x$ part times $y$ part; "show that the equation is separable".
    - Cue for Build an ODE from a description (modeling): A word problem with rates, tanks, temperature, drag.
- [ ] **AM 20 HW1 Q3** · Falling object $v'=9.8-v/5$, $v(0)=0$: time to 95% of the limiting velocity, distance fallen [prep:: ]
    - Learn first: [[Direction field and equilibrium]] → [[Autonomous vs non-autonomous]] → [[Equilibria and their stability (autonomous first order)]]
    - Do: [[First-order linear, integrating factor]], [[Equilibria and their stability (autonomous first order)]], [[Integration, substitution and by parts]]
    - Cue for Equilibria and their stability (autonomous first order): "Find every equilibrium ... classify each as stable or unstable".
- [ ] **AM 20 HW1 Q4** · $(1+y^2)y''+ty'+y=e^t$: variables, order, linear or not, make it linear [prep:: ]
    - Do: [[Differential equation; independent vs dependent variable]], [[Classify, ODE or PDE, order, linear or nonlinear]]
- [ ] **AM 20 HW1 Q5** · $(y^{(3)})^2+\sin(t+y)=\ln t$: same four parts [prep:: ]
    - Do: [[Differential equation; independent vs dependent variable]], [[Classify, ODE or PDE, order, linear or nonlinear]]
- [ ] **AM 20 HW1 Q6** · Verify $t^{-2}$ and $t^{-2}\ln t$ solve $t^2y''+5ty'+4y=0$ [prep:: ]
    - Learn first: [[Verify a solution]]
    - Do: [[Verify a solution]], [[Derivative rules]]
    - Cue for Verify a solution: "Verify that $y_1=t^2$ solves" (Exam 2 P3a).
- [ ] **AM 20 HW1 Q7** · Values of $r$ for which $y''+y'-6y=0$ has solutions $e^{rt}$ [prep:: ]
    - Learn first: [[Second-order linear, canonical forms, homogeneous]] → [[Characteristic equation, distinct real roots]]
    - Do: [[Characteristic equation, distinct real roots]]
    - Cue for Characteristic equation, distinct real roots: $ay''+by'+cy=0$ with numbers for $a,b,c$ and $b^2-4ac>0$.
    - Characteristic equation, distinct real roots on the exam: formula printed in the box

### AM 20 HW 2

- [ ] **AM 20 HW2 Q1** · $y'-4y=5e^t$, $y(0)=2$: solve, check, $\lim y$ [prep:: ]
    - Do: [[First-order linear, integrating factor]], [[Verify a solution]]
- [ ] **AM 20 HW2 Q2** · $2y'-y=5\sin2t$, $y(0)=1$: solve, check, $\lim y$ [prep:: ]
    - Do: [[First-order linear, integrating factor]], [[Integration, substitution and by parts]], [[Verify a solution]]
- [ ] **AM 20 HW2 Q3** · $y'-y=4te^t$, $y(0)=1$: solve, check, $\lim y$ [prep:: ]
    - Do: [[First-order linear, integrating factor]], [[Verify a solution]]
- [ ] **AM 20 HW2 Q4** · $ty'+(t+1)y=t$, $y(\ln2)=1$: solve, check, $\lim y$ [prep:: ]
    - Do: [[First-order linear, integrating factor]], [[Integration, substitution and by parts]], [[Verify a solution]]
- [ ] **AM 20 HW2 Q5** · $y'-\frac54y=5t+4e^t$, $y(0)=y_0$: which $y_0$ send $y\to\pm\infty$ [prep:: ]
    - Learn first: [[Complex numbers and Euler's formula]] → [[Complex roots]] → [[Long-run behavior and which initial data decay]]
    - Do: [[First-order linear, integrating factor]], [[Long-run behavior and which initial data decay]]
    - Cue for Long-run behavior and which initial data decay: "Determine for which $\alpha$ the solution tends to zero", "describe the behavior as $t\to\infty$".
- [ ] **AM 20 HW2 Q6** · Implicit solution of $y'=\cos^2x\cos^22y$ [prep:: ]
    - Do: [[Separable equations]], [[Integration, substitution and by parts]]
- [ ] **AM 20 HW2 Q7** · $y'=(1-2t)y^2$, $y(0)=-\frac16$: explicit solution, valid interval [prep:: ]
    - Do: [[Separable equations]]
- [ ] **AM 20 HW2 Q8** · $y'=\frac{x(x^2+1)}{4y^3}$, $y(0)=-\frac1{\sqrt2}$: explicit solution, valid interval [prep:: ]
    - Do: [[Separable equations]]
- [ ] **AM 20 HW2 Q9** · Salt tank, 10 min of brine then 10 min of fresh water: salt at the end [prep:: ]
    - Do: [[Build an ODE from a description (modeling)]], [[Choose a first-order method]], [[First-order linear, integrating factor]]

### AM 20 HW 3

- [ ] **AM 20 HW3 Q1** · $(t+2)y'+(\ln t)y=4t$, $y(1)=2$: interval of existence, no solving [prep:: ]
    - Learn first: [[Interval of validity (linear first order)]]
    - Do: [[Interval of validity (linear first order)]]
    - Cue for Interval of validity (linear first order): "Give the interval on which the solution is valid", "$t>0$".
- [ ] **AM 20 HW3 Q2** · $y'+(\tan t)y=\sin t$, $y(\pi)=0$: interval of existence [prep:: ]
    - Do: [[Interval of validity (linear first order)]]
- [ ] **AM 20 HW3 Q3** · $(2x+3)+(2y-2)y'=0$: exact? solve [prep:: ]
    - Learn first: [[Exact equations]]
    - Do: [[Exact equations]]
    - Cue for Exact equations: Written as "$(\dots)dx+(\dots)dy=0$".
    - Exact equations on the exam: formula printed in the box
- [ ] **AM 20 HW3 Q4** · $(2xy^2+2y)+(2x^2y+2x)y'=0$: exact? solve [prep:: ]
    - Do: [[Exact equations]]
- [ ] **AM 20 HW3 Q5** · $(ax+by)\,dx+(bx+ay)\,dy=0$: general solution [prep:: ]
    - Do: [[Exact equations]]
- [ ] **AM 20 HW3 Q6** · $(x+2)\sin y+(x\cos y)y'=0$ becomes exact with $\mu=xe^x$ [prep:: ]
    - Learn first: [[Integrating factor for exactness]]
    - Do: [[Integrating factor for exactness]], [[Exact equations]]
    - Cue for Integrating factor for exactness: "Show that the equation is not exact", then "show it depends on $x$ alone".
    - Integrating factor for exactness on the exam: formula printed in the box
- [ ] **AM 20 HW3 Q7** · $(3x^2y+2xy+y^3)+(x^2+y^2)y'=0$: find $\mu$, solve [prep:: ]
    - Do: [[Integrating factor for exactness]]
- [ ] **AM 20 HW3 Q8** · $y+(2xy-e^{-2y})y'=0$: find $\mu$, solve [prep:: ]
    - Do: [[Integrating factor for exactness]]

### AM 20 HW 4

- [ ] **AM 20 HW4 Q1** · $2y''-3y'+y=0$, $y(0)=2$, $y'(0)=\frac12$: solve, maximum value, zero [prep:: ]
    - Do: [[Characteristic equation, distinct real roots]], [[Solving for the constants (small linear systems)]]
- [ ] **AM 20 HW4 Q2** · $4y''-y=0$, $y(0)=2$, $y'(0)=\beta$: $\beta$ so that $y\to0$ [prep:: ]
    - Do: [[Characteristic equation, distinct real roots]], [[Long-run behavior and which initial data decay]]
- [ ] **AM 20 HW4 Q3** · $y''-(2\alpha-1)y'+\alpha(\alpha-1)y=0$: $\alpha$ for decay, $\alpha$ for all unbounded [prep:: ]
    - Do: [[Characteristic equation, distinct real roots]], [[Long-run behavior and which initial data decay]]
- [ ] **AM 20 HW4 Q4** · $W(e^{-2t},te^{-2t})$ and $W(e^t\sin t,e^t\cos t)$ [prep:: ]
    - Learn first: [[Superposition]] → [[2x2 matrices, determinant, inverse, eigenpairs]] → [[Wronskian and fundamental set]]
    - Do: [[Wronskian and fundamental set]]
    - Cue for Wronskian and fundamental set: "Compute the Wronskian", "confirm they form a fundamental set".
    - Wronskian and fundamental set on the exam: formula printed in the box
- [ ] **AM 20 HW4 Q5** · Longest interval for $ty''+3y=t$ and $t(t-4)y''+3ty'+4y=2$ [prep:: ]
    - Learn first: [[Existence and uniqueness (second order)]]
    - Do: [[Existence and uniqueness (second order)]]
    - Cue for Existence and uniqueness (second order): "Find the longest interval on which the IVP is certain to have a unique solution".
- [ ] **AM 20 HW4 Q6** · Verify $t^2$, $t^{-1}$ solve $t^2y''-2y=0$, then $c_1t^2+c_2t^{-1}$ does too [prep:: ]
    - Do: [[Verify a solution]], [[Superposition]]
- [ ] **AM 20 HW4 Q7** · $W(f,g)=t\cos t-\sin t$; $W(f+3g,f-g)$ [prep:: ]
    - Do: [[Wronskian and fundamental set]]
- [ ] **AM 20 HW4 Q8** · $e^t$, $te^t$ solve $y''-2y'+y=0$: fundamental set? [prep:: ]
    - Learn first: [[Repeated roots]]
    - Do: [[Verify a solution]], [[Wronskian and fundamental set]], [[Repeated roots]]
    - Cue for Repeated roots: $b^2-4ac=0$.
    - Repeated roots on the exam: formula printed in the box

### AM 20 HW 5

- [ ] **AM 20 HW5 Q1** · $y''-10y'-11y=0$, $y(0)=1+\alpha$, $y'(0)=-1$: fundamental set, $\alpha$ for decay [prep:: ]
    - Do: [[Characteristic equation, distinct real roots]], [[Wronskian and fundamental set]], [[Long-run behavior and which initial data decay]]
- [ ] **AM 20 HW5 Q2** · $y''-2y'+5y=0$, conditions at $\pi/2$: solve, behavior [prep:: ]
    - Do: [[Complex roots]], [[Long-run behavior and which initial data decay]]
- [ ] **AM 20 HW5 Q3** · $9y''+6y'+82y=0$, $y(0)=-1$, $y'(0)=2$ [prep:: ]
    - Do: [[Complex roots]], [[Solving for the constants (small linear systems)]]
- [ ] **AM 20 HW5 Q4** · Undetermined coefficients: $y''+y'-6y=12e^{3t}+12e^{-2t}$ [prep:: ]
    - Learn first: [[Structure of a non-homogeneous solution]] → [[Undetermined coefficients]]
    - Do: [[Undetermined coefficients]], [[Structure of a non-homogeneous solution]]
    - Cue for Undetermined coefficients: Constant coefficients and a "nice" right side.
    - Undetermined coefficients on the exam: formula printed in the box
    - Cue for Structure of a non-homogeneous solution: Right side $g(t)\neq0$.
- [ ] **AM 20 HW5 Q5** · Undetermined coefficients: $y''+4y=t^2+3e^t$, $y(0)=0$, $y'(0)=2$ [prep:: ]
    - Do: [[Undetermined coefficients]], [[Structure of a non-homogeneous solution]], [[Solving for the constants (small linear systems)]]
- [ ] **AM 20 HW5 Q6** · Q5 again by variation of parameters; check they agree [prep:: ]
    - Learn first: [[Variation Of Parameters]]
    - Do: [[Variation Of Parameters]]
    - Cue for Variation Of Parameters: $g$ like $\tan t$, $\sec t$, $1/t$, $e^t/t$; or "use variation of parameters".
    - Variation Of Parameters on the exam: formula printed in the box
- [ ] **AM 20 HW5 Q7** · Variation of parameters: $y''+4y'+4y=t^{-2}e^{-2t}$ [prep:: ]
    - Do: [[Variation Of Parameters]], [[Repeated roots]]

### AM 20 HW 6

- [ ] **AM 20 HW6 Q1** · $t(t-1)y^{(4)}+e^ty''+4t^2y=0$: canonical form, interval [prep:: ]
    - Learn first: [[nth order linear theory]]
    - Do: [[nth order linear theory]]
- [ ] **AM 20 HW6 Q2** · Four polynomials: dependent or independent from the definition, give the relation [prep:: ]
    - Learn first: [[Linear dependence of functions]]
    - Do: [[Linear dependence of functions]]
    - Cue for Linear dependence of functions: "Determine whether the functions are linearly independent".
- [ ] **AM 20 HW6 Q3** · $2y^{(3)}-4y''-2y'+4y=0$: general solution [prep:: ]
    - Learn first: [[Roots of a polynomial, rational roots and synthetic division]] → [[nth order constant coefficients, three cases]]
    - Do: [[nth order constant coefficients, three cases]], [[Roots of a polynomial, rational roots and synthetic division]]
    - Cue for nth order constant coefficients, three cases: $y^{(3)}$ or $y^{(4)}$ with constant coefficients.
    - Cue for Roots of a polynomial, rational roots and synthetic division: Cubic or quartic characteristic polynomial; exam hint "$r=1$ is a root".
- [ ] **AM 20 HW6 Q4** · $y^{(6)}-y''=0$: general solution [prep:: ]
    - Do: [[nth order constant coefficients, three cases]]
- [ ] **AM 20 HW6 Q5** · $\mathcal L\{\cos bt\}$ from the definition [prep:: ]
    - Learn first: [[Laplace transform, definition and existence]] → [[Transforms from the definition]]
    - Do: [[Transforms from the definition]], [[Laplace transform, definition and existence]]
    - Cue for Transforms from the definition: "Starting from the definition, show that...".
    - Cue for Laplace transform, definition and existence: "State the definition and the two conditions" (Exam 2 P5a).
    - Laplace transform, definition and existence on the exam: partly printed
- [ ] **AM 20 HW6 Q6** · $\mathcal L\{\frac{e^{ibt}+e^{-ibt}}2\}$ by linearity, then Euler to match Q5 [prep:: ]
    - Learn first: [[Linearity of the transform]]
    - Do: [[Linearity of the transform]], [[Transforms from the definition]], [[Complex numbers and Euler's formula]]
    - Linearity of the transform on the exam: formula printed in the box

### AM 20 HW 7

- [ ] **AM 20 HW7 Q1** · $\mathcal L^{-1}\{\frac2{s^2+3s-4}\}$ [prep:: ]
    - Learn first: [[Table of elementary transforms (L16 item numbers)]] → [[Partial Fractions]] → [[Completing the Square]] → [[Inverse transform]]
    - Do: [[Inverse transform]], [[Partial Fractions]]
    - Cue for Inverse transform: "Find $\mathcal L^{-1}\{\dots\}$".
    - Cue for Partial Fractions: $Y(s)$ is a fraction whose denominator is not a single table entry.
    - Partial Fractions on the exam: memorize it
- [ ] **AM 20 HW7 Q2** · $\mathcal L^{-1}\{\frac{2s+2}{s^2+2s+5}\}$ [prep:: ]
    - Do: [[Inverse transform]], [[Completing the Square]]
- [ ] **AM 20 HW7 Q3** · Laplace: $y''+3y'+2y=0$, $y(0)=1$, $y'(0)=0$ [prep:: ]
    - Learn first: [[Transform of a derivative]] → [[Solve an IVP with the Laplace transform]]
    - Do: [[Solve an IVP with the Laplace transform]]
    - Cue for Solve an IVP with the Laplace transform: "Use the Laplace transform to solve", step-function forcing, ICs at 0.
- [ ] **AM 20 HW7 Q4** · Laplace: $y''-2y'+2y=0$, $y(0)=0$, $y'(0)=1$ [prep:: ]
    - Do: [[Solve an IVP with the Laplace transform]], [[Completing the Square]]
- [ ] **AM 20 HW7 Q5** · Laplace: $y^{(4)}-4y=0$ with four initial values [prep:: ]
    - Do: [[Solve an IVP with the Laplace transform]], [[Transform of a derivative]]
- [ ] **AM 20 HW7 Q6** · $f=(t-2)^2$ for $t\ge2$: step form and transform [prep:: ]
    - Learn first: [[Unit step function and piecewise functions]] → [[Shift in t (step times shifted function)]]
    - Do: [[Unit step function and piecewise functions]], [[Shift in t (step times shifted function)]]
    - Cue for Unit step function and piecewise functions: A function given by cases on $t$.
- [ ] **AM 20 HW7 Q7** · $f=t-\pi$ on $[\pi,2\pi)$, else 0: step form and transform [prep:: ]
    - Do: [[Unit step function and piecewise functions]], [[Shift in t (step times shifted function)]]
- [ ] **AM 20 HW7 Q8** · $\mathcal L\{u_1+2u_3-6u_4\}$ [prep:: ]
    - Do: [[Unit step function and piecewise functions]]
- [ ] **AM 20 HW7 Q9** · $\mathcal L^{-1}\{\frac{3!}{(s-2)^4}\}$ [prep:: ]
    - Learn first: [[Shift in s]]
    - Do: [[Shift in s]], [[Table of elementary transforms (L16 item numbers)]]
- [ ] **AM 20 HW7 Q10** · $\mathcal L^{-1}\{\frac{e^{-s}+e^{-2s}-e^{-3s}-e^{-4s}}s\}$ [prep:: ]
    - Do: [[Shift in t (step times shifted function)]], [[Unit step function and piecewise functions]]

### AM 20 HW 8

- [ ] **AM 20 HW8 Q1** · $x'=\begin{pmatrix}1&-2\\3&-4\end{pmatrix}x$: general solution, classify the origin [prep:: ]
    - Learn first: [[Higher-order equation to a first-order system]] → [[Superposition and Wronskian for systems; elimination]] → [[x'=Ax by eigenvalues, real distinct]] → [[Complex eigenvalues]] → [[Repeated eigenvalue, generalized eigenvector]] → [[Phase plane and classification by trace and determinant]]
    - Do: [[x'=Ax by eigenvalues, real distinct]], [[Phase plane and classification by trace and determinant]]
    - Cue for x'=Ax by eigenvalues, real distinct: $x'=Ax$, eigenvalues real and different. Symmetric $A$: always real eigenvalues, orthogonal eigenvectors.
    - Cue for Phase plane and classification by trace and determinant: "Describe the behavior", "for which $\alpha$...", L19 phase-plane diagnostic.
- [ ] **AM 20 HW8 Q2** · $x'=\begin{pmatrix}1&i\\-i&1\end{pmatrix}x$: general solution [prep:: ]
    - Do: [[x'=Ax by eigenvalues, real distinct]], [[Complex numbers and Euler's formula]]
- [ ] **AM 20 HW8 Q3** · $x'=\begin{pmatrix}5&-1\\3&1\end{pmatrix}x$, $x(0)=(2,-1)$: behavior as $t\to\infty$ [prep:: ]
    - Do: [[x'=Ax by eigenvalues, real distinct]], [[Phase plane and classification by trace and determinant]]
- [ ] **AM 20 HW8 Q4** · $x'=\begin{pmatrix}-1&-4\\1&-1\end{pmatrix}x$: real solution, classify [prep:: ]
    - Do: [[Complex eigenvalues]], [[Phase plane and classification by trace and determinant]]
- [ ] **AM 20 HW8 Q5** · $x'=\begin{pmatrix}-3&2\\-1&-1\end{pmatrix}x$, $x(0)=(1,-2)$: real solution, behavior [prep:: ]
    - Do: [[Complex eigenvalues]], [[Phase plane and classification by trace and determinant]]
- [ ] **AM 20 HW8 Q6** · $A=\begin{pmatrix}2&-1\\3&-2\end{pmatrix}$: fundamental matrix $\Psi$, then $\Phi$ with $\Phi(0)=I$ [prep:: ]
    - Learn first: [[Fundamental matrix]]
    - Do: [[Fundamental matrix]], [[x'=Ax by eigenvalues, real distinct]]
- [ ] **AM 20 HW8 Q7** · $e^{At}$ and $e^A$ for the same $A$ [prep:: ]
    - Learn first: [[Matrix exponential]]
    - Do: [[Matrix exponential]], [[Fundamental matrix]]
- [ ] **AM 20 HW8 Q8** · $x'=\begin{pmatrix}1&-4\\4&-7\end{pmatrix}x$, $x(0)=(3,2)$ [prep:: ]
    - Do: [[Repeated eigenvalue, generalized eigenvector]]

### AM 20: skills the final needs that no homework problem reaches

Do one of the listed problems for each (the term note has them all with their givens).
- [ ] [[Linearization of a nonlinear equation]] · L02P7 [prep:: ]
- [ ] [[Abel's theorem]] · L08P6, L08P7, L08P9 [prep:: ]
- [ ] [[Reduction of order]] · L10P1, L10P2, L10P3 [prep:: ]
- [ ] [[Non-homogeneous system by Laplace]] · L20P9, L20P10 [prep:: ]
- [ ] [[Run it backwards, equation from its solution or roots]] · L07P5, L09P8, L13P9 [prep:: ]
- [ ] [[Vibrations, quasi-period and resonance]] · L09P9, L11P10, L16P10 [prep:: ]

## STAT 132 (26 homework problems)

Wed 12-09 16:00-18:00, one handwritten single-sided page. Guide: L12-L17 (Tier A); L18 lectured (Tier B); L1-L11 are what those rest on (Tier C); Tier D is homework-only DeGroot material.
Hub: [[STAT 132 Ontology]].


### STAT 132 HW 1

- [ ] **STAT 132 HW1 P1** · Tier C · Gamma prior with given mean and variance: the pdf [prep:: ]
    - Learn first: [[Sum, product and sample notation]] → [[Population, sample, parameter, statistic, estimator]] → [[Frequentist vs Bayesian]] → [[Random variables, pmf, pdf, cdf]] → [[Expectation and variance rules]] → [[The distribution sheet]] → [[Prior Distribution]]
    - Do: [[Prior Distribution]]
- [ ] **STAT 132 HW1 P2** · Tier C · Beta prior with given mean and variance: the pdf [prep:: ]
    - Do: [[Prior Distribution]]
- [ ] **STAT 132 HW1 P3** · Tier C · 60 heads in 100: likelihood for $p$, sketch [prep:: ]
    - Learn first: [[Likelihood Function]]
    - Do: [[Likelihood Function]]
    - Cue for Likelihood Function: "Write the likelihood".
- [ ] **STAT 132 HW1 P4** · Tier C · Poisson household sizes, 10 homes: likelihood for $\lambda$ [prep:: ]
    - Do: [[Likelihood Function]]
- [ ] **STAT 132 HW1 P5** · Tier C · Is a Normal(1,10) prior reasonable for a Poisson mean [prep:: ]
    - Do: [[Prior Distribution]]

### STAT 132 HW 2

- [ ] **STAT 132 HW2 P1** · Tier C · Poisson with Gamma prior: posterior mean is $\gamma_n\bar X+(1-\gamma_n)\mu_0$, $\gamma_n\to1$ [prep:: ]
    - Learn first: [[Posterior distribution and kernel matching]] → [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]
    - Do: [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]
    - Cue for Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal): Prior is Beta / Gamma / Normal and the data family matches.
    - Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal) on the exam: memorize it
- [ ] **STAT 132 HW2 P2** · Tier C · Exponential times, Gamma prior from mean 0.2 and variance 1, $n=10$, $\bar x=3$: Bayes estimate [prep:: ]
    - Learn first: [[Loss functions and Bayes estimators]]
    - Do: [[Prior Distribution]], [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]], [[Loss functions and Bayes estimators]]
    - Cue for Loss functions and Bayes estimators: "Bayes estimator under squared error loss".
- [ ] **STAT 132 HW2 P3** · Tier C · Normal, $\sigma^2=1$, $n=22$, $\bar x=32$, posterior $N(30,\frac1{30})$: recover the prior [prep:: ]
    - Do: [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]
- [ ] **STAT 132 HW2 P4** · Tier C · Beta(2,200) prior, 3 of 100 faulty: posterior and its mean [prep:: ]
    - Do: [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]], [[Loss functions and Bayes estimators]]
- [ ] **STAT 132 HW2 P5** · Tier C · $f(x\mid\theta)=\frac1{\theta^2}xe^{-x/\theta}$, data 2, 3, 4: MLE [prep:: ]
    - Learn first: [[Maximum likelihood estimator]]
    - Do: [[Maximum likelihood estimator]]
    - Cue for Maximum likelihood estimator: "Find the MLE".
- [ ] **STAT 132 HW2 P6** · Tier C · Geometric $f(x\mid\theta)=(1-\theta)^x\theta$: MLE [prep:: ]
    - Do: [[Maximum likelihood estimator]]

### STAT 132 HW 3

- [ ] **STAT 132 HW3 P1** · Tier C · Distribution of $n(\bar X-\mu)^2/\sigma^2$ [prep:: ]
    - Learn first: [[Law of large numbers and central limit theorem]] → [[Sampling Distribution]] → [[Chi-Square Distribution]] → [[Joint distribution of the sample mean and sample variance]]
    - Do: [[Joint distribution of the sample mean and sample variance]], [[Chi-Square Distribution]]
    - Joint distribution of the sample mean and sample variance on the exam: memorize it
    - Chi-Square Distribution on the exam: memorize it
- [ ] **STAT 132 HW3 P2** · Tier C · 3 normals: $P$(distance from origin $<1$) [prep:: ]
    - Do: [[Chi-Square Distribution]]
- [ ] **STAT 132 HW3 P3** · Tier C · Mean of the chi distribution $X^{1/2}$ [prep:: ]
    - Do: [[Chi-Square Distribution]], [[The distribution sheet]]
- [ ] **STAT 132 HW3 P4** · Tier C · $\chi^2_{200}$ by the CLT: $P(160<X<240)$ [prep:: ]
    - Do: [[Chi-Square Distribution]], [[Law of large numbers and central limit theorem]]
- [ ] **STAT 132 HW3 P5** · Tier C · Smallest $n$ with $P(\hat\sigma^2/\sigma^2\le1.5)\ge0.95$ [prep:: ]
    - Learn first: [[t Distribution]] → [[Build a chi-square or t variable and read probabilities]]
    - Do: [[Build a chi-square or t variable and read probabilities]]
    - Cue for Build a chi-square or t variable and read probabilities: "Find $c$ such that ... has a $\chi^2$ / $t$ distribution", "$P(\hat\sigma^2/\sigma^2\le1.5)\ge0.95$", "radius of the circle".

### STAT 132 HW 4

- [ ] **STAT 132 HW4 P1** · Tier C · $c$ so $\frac{c(X_1-X_2)}{\sqrt{X_3^2+\dots+X_6^2}}$ is $t$, df [prep:: ]
    - Do: [[Build a chi-square or t variable and read probabilities]]
- [ ] **STAT 132 HW4 P2** · Tier C · $\sigma^2=4$: patients for a 99% CI of length $\le1$ [prep:: ]
    - Learn first: [[Standard normal table and quantiles]] → [[Confidence interval for a normal mean]] → [[Sample size for a confidence interval]]
    - Do: [[Sample size for a confidence interval]]
    - Cue for Sample size for a confidence interval: "How many patients so the 99% CI has length at most 1".
- [ ] **STAT 132 HW4 P3** · Tier C · Eight values: 90, 95, 99% intervals for $\mu$ [prep:: ]
    - Do: [[Confidence interval for a normal mean]]
- [ ] **STAT 132 HW4 P4** · Tier C · $E(L^2)$ for the length of a 95% t interval, $n=5$ [prep:: ]
    - Do: [[Confidence interval for a normal mean]], [[Joint distribution of the sample mean and sample variance]]
- [ ] **STAT 132 HW4 P5** · Tier C · $n=15$, $S^2=0.0225$: 95% CI for $\sigma^2$ [prep:: ]
    - Learn first: [[Pivotal quantity and the CI for a variance]]
    - Do: [[Pivotal quantity and the CI for a variance]]
    - Cue for Pivotal quantity and the CI for a variance: "Confidence interval for $\sigma^2$" (HW4 #5).

### STAT 132 HW 5

- [ ] **STAT 132 HW5 P1** · Tier A · Uniform$[0,\theta]$, one $X$, $H_0:\theta=1$ vs 2: test with $\alpha=0$, $\beta<1$ [prep:: ]
    - Learn first: [[Null and alternative, simple and composite, one and two-sided]] → [[Test Statistic and Rejection Region]] → [[Type I and II error, power function, level and size]]
    - Do: [[Type I and II error, power function, level and size]]
    - Cue for Type I and II error, power function, level and size: "Find the power", "probability of type II error", "find $c$ so the test has level 0.05".
    - Type I and II error, power function, level and size on the exam: formula printed in the box
- [ ] **STAT 132 HW5 P2** · Tier A · 3 coin flips, $p=\frac12$ vs $\frac34$: minimize $\alpha+\beta$ [prep:: ]
    - Learn first: [[Minimize a alpha plus b beta, likelihood ratio test]]
    - Do: [[Minimize a alpha plus b beta, likelihood ratio test]]
    - Cue for Minimize a alpha plus b beta, likelihood ratio test: Two specific values of $\theta$ and costs $a$, $b$ for the two errors.
    - Minimize a alpha plus b beta, likelihood ratio test on the exam: formula printed in the box
- [ ] **STAT 132 HW5 P3** · Tier A · Toy Yoda mpg, 9 fills, claim $\ge20$, level 0.05 [prep:: ]
    - Learn first: [[p-value]] → [[One-sample t test]]
    - Do: [[One-sample t test]]
    - Cue for One-sample t test: One sample, normal, $\sigma$ NOT given (only $s$).
    - One-sample t test on the exam: formula printed in the box
- [ ] **STAT 132 HW5 P4** · Tier A · Three chips, reject if two match: significance level [prep:: ]
    - Do: [[Type I and II error, power function, level and size]]
- [ ] **STAT 132 HW5 P5** · Tier A · Drugs A (8) vs B (6), two-sided, level 0.10 [prep:: ]
    - Learn first: [[Two-sample t test (equal variances)]]
    - Do: [[Two-sample t test (equal variances)]]
    - Cue for Two-sample t test (equal variances): Two separate groups, two sample sizes $m$, $n$.
    - Two-sample t test (equal variances) on the exam: formula printed in the box

### STAT 132: skills the final needs that no homework problem reaches

Do one of the listed problems for each (the term note has them all with their givens).
- [ ] [[Unbiased estimator and bias]] · Tier A · [[Poisson Combined Unbiased Estimator]], Disc7 P1, Disc7 P2 [prep:: ]
- [ ] [[Mean squared error and the bias-variance decomposition]] · Tier A · [[Electronic Components Bias and MSE Comparison]], Disc7 P3 [prep:: ]
- [ ] [[Confidence intervals and tests are the same thing]] · Tier A · [[Z Test for Normal Mean (Known Variance)]] [prep:: ]
- [ ] [[Most powerful test at level alpha_0 (Neyman-Pearson)]] · Tier A · [[Bernoulli Test Rejection Threshold]], Disc8 P5 [prep:: ]
- [ ] [[Bracket a p-value from the t table]] · Tier A · L15 Example 3.3 [prep:: ]
- [ ] [[Paired t Test]] · Tier A · [[Crash Test Dummies Paired t Test]] [prep:: ]
- [ ] [[Chi-square goodness-of-fit test]] · Tier A · [[Ball Bearings Normal Fit]], [[Blood Types Chi-Square Test]], [[Blood Types Likelihood Ratio Test]] [prep:: ]
- [ ] [[Chi-square test of independence (contingency table)]] · Tier A · L17 Example 3.1 (curriculum vs candidate), Example 3.2 (personal finance vs income bracket) [prep:: ]
- [ ] [[Bayesian test with costs w0 and w1]] · Tier B · [[Calorie Counts One-Sided Bayes Test]], [[Service Times Simple Bayes Test]] [prep:: ]
- [ ] [[Proofs given in class]] · Tier A · Professor, Nov 5: proofs from class are fair game [prep:: ]

Generated by `System/scripts/finals_triage.py` from the two course ontologies.
