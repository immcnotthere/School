---
type: study
parent: "[[STAT 132 Ontology]]"
course: "STAT 132"
status: draft
generated_by: "decompose.py"
---

# STAT 132 solution paths: every problem decomposed, every method counted

**How to read a code.** `8.6.b.i` = family 8 (tests), node 6 (one-sample t), option **b** (lower-tailed), output **i** (decide by critical value). Each node lists its options; a *path* is one full choice. Each problem cites its paths in the order you use them, then its equation chain: **E0** is the method's template and each later **E** is one transformation toward the answer.

Source: `School/STAT 132/Study/STAT 132 Method Tree.txt` (the tree) and `STAT 132 Decompositions *.txt` (one block per problem). Regenerate with `python3 -I System/scripts/decompose.py`.

## The count

| What | Count |
|---|---|
| Method families | 9 |
| Method nodes | 45 |
| Distinct solution paths (all permutations of each node's options) | 167 |
| Paths on tested material (Final guide, Tier A or B) | 67 |
| Problems decomposed | 152 of 152 |
| Paths practised by at least one problem | 128 of 167 |
| Tested paths practised | 42 of 67 |
| Equation steps across all decomposed problems | 461 |
| Mean steps per problem | 3.0 |
| Fewest problems that touch every practised **tested** path | 31 |
| Fewest problems that touch every practised path | 89 |

### Per family

| Family | Nodes | Paths | Practised | Tested paths | Problems |
|---|---|---|---|---|---|
| 1 Probability floor | 3 | 7 | 7 | 0 | 13 |
| 2 Likelihood and prior | 2 | 12 | 10 | 0 | 22 |
| 3 Bayesian estimation | 5 | 24 | 18 | 0 | 27 |
| 4 Maximum likelihood | 5 | 9 | 7 | 0 | 15 |
| 5 Sampling distributions | 8 | 31 | 30 | 0 | 43 |
| 6 Interval estimation | 6 | 15 | 12 | 0 | 16 |
| 7 Estimator quality | 2 | 7 | 7 | 7 | 6 |
| 8 Hypothesis tests | 13 | 58 | 33 | 56 | 33 |
| 9 Bayesian tests | 1 | 4 | 4 | 4 | 4 |

## What you truly need

**The minimum set.** These 31 problems, in prominence order, touch every tested path that any problem practises. Solve these first:

- [ ] #1 Lengths of Fibers One-Sided vs Two-Sided: `8.1.b 8.1.a 8.6.a.i 8.6.c.i`
- [ ] #2 Bernoulli Test Rejection Threshold: `8.1.b 8.2.b 8.2.d 1.2.a`
- [ ] #3 Exam Scores CLT Test: `8.1.a 5.1.d 8.5.c.ii`
- [ ] #4 Disc7 P3: `7.1.d 7.2.c 1.3.a`
- [ ] #5 Z Test for Normal Mean (Known Variance): `8.5.c.i 8.2.c`
- [ ] #7 Egyptian Skulls: `8.1.c 8.1.b`
- [ ] #10 Disc8 P3: `8.5.c.iii 8.2.c`
- [ ] #11 Disc8 P4: `8.5.a.iii 8.2.a 8.2.b 8.2.c`
- [ ] #12 HW5 P1: `8.2.f 8.4.b.iv`
- [ ] #13 HW5 P4: `8.2.e`
- [ ] #14 Disc7 P4: `7.1.b 5.2.ii`
- [ ] #16 Fair Coin Eight Heads Check: `8.3.a 1.2.a`
- [ ] #17 Pesticide Residue Bayes t Test: `9.1.c 8.6.b.ii`
- [ ] #22 HW5 P3: `8.1.b 8.6.b.i`
- [ ] #25 Disc7 P2: `7.1.c 1.3.a`
- [ ] #27 Blood Types Likelihood Ratio Test: `8.12 8.10.a.ii`
- [ ] #28 HW5 P2: `8.4.a.iii 1.2.a`
- [ ] #29 Ball Bearings Normal Fit: `8.10.b.ii`
- [ ] #31 Montana Outlook Poll: `8.10.a.i`
- [ ] #32 Testing a Proportion via Chi-Square: `8.10.c.ii`
- [ ] #33 Comparing Copper Ores Two-Sided t Test: `8.8.c.ii`
- [ ] #34 Disc9 P3: `8.1.b 8.8.b.i`
- [ ] #35 HW5 P5: `8.8.c.i`
- [ ] #36 Rain from Seeded Clouds Two-Sample t Test: `8.8.a.i`
- [ ] #37 Roman Pottery One-Sided t Test: `8.8.b.ii`
- [ ] #39 Electronic Components Bias and MSE Comparison: `7.2.b 7.2.a 7.1.a`
- [ ] #43 Disc8 P5: `8.4.b.ii 5.1.c 5.3.c`
- [ ] #44 Crash Test Dummies Paired t Test: `8.7.a.i`
- [ ] #53 Calorie Counts One-Sided Bayes Test: `9.1.b`
- [ ] #93 Service Times Simple Bayes Test: `9.1.a`
- [ ] #145 Roman Pottery Two-Sided Posterior Interval: `9.1.d`

Adding these brings the total to 89 and touches every practised path:

- [ ] #9 Disc8 P1: `8.2.a 8.2.b 1.2.c`
- [ ] #15 HW3 P3: `5.3.d 1.3.b`
- [ ] #18 HW3 P4: `5.3.e 5.1.d 1.2.b`
- [ ] #38 Disc4 P4: `4.1.a 5.1.c 5.8.a`
- [ ] #40 Disc1 P5: `2.2.f 1.3.b`
- [ ] #41 Disc5 P4: `5.4.b.i 5.3.c`
- [ ] #42 HW3 P1: `5.1.a 5.3.a`
- [ ] #45 L7 Ex1.3: `5.2.i 5.2.ii`
- [ ] #47 MLE of Variance of a Normal Distribution: `5.4.a.i`
- [ ] #49 L7 Ex1.1: `5.1.b 5.1.d`
- [ ] #54 Disc5 P2: `5.3.b`
- [ ] #57 HW4 P4: `6.1.b.iii 5.4.b.i`
- [ ] #58 Quiz2 (Oct 29): `5.6.c`
- [ ] #59 STAT 132 HW1: `2.2.a 2.2.b 2.1.a.ii 2.1.a.i 2.2.e`
- [ ] #61 Acid Concentration in Cheese: `5.4.a.ii`
- [ ] #64 Sample Size for Mean and SD Precision: `5.7.d 5.4.b.ii 5.5.c`
- [ ] #68 L10 Ex3.1-3.4: `5.6.b`
- [ ] #69 Defective Items Posterior: `3.1.a 2.2.d`
- [ ] #71 L9 proofs: `5.5.a 5.5.b 5.5.c`
- [ ] #72 Disc2 P5: `3.2.b.i 3.3.a`
- [ ] #75 Disc1 P2: `2.1.b.ii`
- [ ] #78 Test Scores Likelihood: `2.1.b.i`
- [ ] #79 Automobile Emissions Posterior: `3.2.d.i`
- [ ] #85 Disc2 P2: `3.2.d.iii`
- [ ] #86 Disc2 P4: `3.2.a.iii 3.3.a`
- [ ] #88 Fluorescent Lamp Posterior: `3.1.b 3.2.c.i`
- [ ] #89 HW2 P1: `3.2.b.iii 3.3.a`
- [ ] #90 HW2 P3: `3.2.d.ii`
- [ ] #95 Disc3 P5: `4.1.b 4.4.b`
- [ ] #96 Derivation of the t Distribution PDF: `5.6.d`
- [ ] #100 Disease Test MLE: `4.3`
- [ ] #104 Coin Prior (Fair or Two-Headed): `2.2.c`
- [ ] #113 Disc4 P1: `5.7.c 5.2.iii`
- [ ] #114 Disc3 P3: `4.2.b`
- [ ] #115 Acid Concentration in Cheese Confidence Interval: `6.1.b.i`
- [ ] #116 Disc6 P2: `6.1.a.ii`
- [ ] #118 L11 Ex2.1: `6.1.a.i`
- [ ] #123 Disc6 P1: `5.6.a`
- [ ] #124 HW3 P5: `5.4.b.iii`
- [ ] #127 Bernoulli Bayes Estimate: `3.4.b 3.2.a.i 3.3.a 3.3.b`
- [ ] #128 Improper Prior for Seeded Cloud Rainfall: `6.6.b 3.5.b`
- [ ] #129 Mean Time to Failure Estimate: `3.3.c`
- [ ] #130 Next Lamp Lifetime Prediction: `3.4.a`
- [ ] #132 Disc6 P4: `6.3.a 5.3.c`
- [ ] #133 Electronic Components Upper Confidence Limit: `6.3.b`
- [ ] #135 L11 Ex4.1-4.2: `6.2.i 6.2.ii`
- [ ] #136 Pivotal Quantity for the Exponential MLE: `5.8.b`
- [ ] #138 Disc4 P2: `5.7.b`
- [ ] #139 Disc4 P3: `5.7.a`
- [ ] #141 EM Algorithm for Heights and Weights (Missing Data): `4.5.b`
- [ ] #143 Newton's Method for Gamma Shape MLE: `4.5.a`
- [ ] #144 Acid Concentration in Cheese Posterior: `3.5.a 3.5.c`
- [ ] #146 Defective Items, Two Machines: `1.1.b 1.2.a 1.3.a`
- [ ] #147 Plagiarism Screening Tool: `1.1.a`
- [ ] #148 Disc6 P3: `6.4`
- [ ] #150 L11 section 3: `6.5.a`
- [ ] #151 Uniform Interval Length One Confidence Interval: `6.5.b`
- [ ] #152 Comparing Copper Ores Welch Approximation: `8.9`

**Tested paths no problem practises (25).** Know the template cold; build your own example:

- `8.3.b` p-value: normal tail
- `8.3.c` p-value: bracket from the t or chi-square table
- `8.4.a.i` Simple vs simple tests: minimize a alpha + b beta: reject iff f1/f0 > a/b; normal mean
- `8.4.a.ii` Simple vs simple tests: minimize a alpha + b beta: reject iff f1/f0 > a/b; exponential or Poisson sum (gamma)
- `8.4.a.iv` Simple vs simple tests: minimize a alpha + b beta: reject iff f1/f0 > a/b; uniform or other
- `8.4.b.i` Simple vs simple tests: Neyman-Pearson: most powerful at level alpha0; normal mean
- `8.4.b.iii` Simple vs simple tests: Neyman-Pearson: most powerful at level alpha0; Bernoulli or binomial (discrete)
- `8.5.a.i` z test for a normal mean (sigma known): upper: H1 mu > mu0; decide by critical value
- `8.5.a.ii` z test for a normal mean (sigma known): upper: H1 mu > mu0; p-value
- `8.5.b.i` z test for a normal mean (sigma known): lower: H1 mu < mu0; decide by critical value
- `8.5.b.ii` z test for a normal mean (sigma known): lower: H1 mu < mu0; p-value
- `8.5.b.iii` z test for a normal mean (sigma known): lower: H1 mu < mu0; power or cutoff
- `8.6.a.ii` One-sample t test: upper: H1 mu > mu0; p-value (bracket)
- `8.6.c.ii` One-sample t test: two-sided; p-value (bracket)
- `8.7.a.ii` Paired t test: upper; p-value
- `8.7.b.i` Paired t test: lower; decide
- `8.7.b.ii` Paired t test: lower; p-value
- `8.7.c.i` Paired t test: two-sided; decide
- `8.7.c.ii` Paired t test: two-sided; p-value
- `8.8.a.ii` Two-sample t test, equal variances: upper; p-value
- `8.10.b.i` Chi-square goodness of fit: binned continuous data; decide
- `8.10.c.i` Chi-square goodness of fit: two categories (a proportion test); decide
- `8.11.i` Chi-square test of independence: decide
- `8.11.ii` Chi-square test of independence: p-value
- `8.13` Confidence interval and test duality

**Tested paths by how often they are practised** (most-drilled first):

| Path | Method | Problems |
|---|---|---|
| `8.1.b` | Set up H0 and H1: "at least / at most" claim: one-sided, equality in H0 | 5: #1, #2, #7, #22, #34 |
| `8.2.b` | Power, level and cutoff of a given test: level = sup over H0 | 4: #2, #6, #9, #11 |
| `8.6.c.i` | One-sample t test: two-sided; decide by critical value | 4: #1, #19, #20, #21 |
| `8.1.a` | Set up H0 and H1: "equals" claim: two-sided | 3: #1, #3, #8 |
| `8.2.a` | Power, level and cutoff of a given test: power function of a given rule | 3: #6, #9, #11 |
| `8.2.c` | Power, level and cutoff of a given test: cutoff c for level alpha0 (continuous) | 3: #5, #10, #11 |
| `7.1.a` | Unbiasedness: check or prove E[delta]=theta | 2: #24, #39 |
| `7.1.d` | Unbiasedness: linear combination of unbiased estimators | 2: #4, #26 |
| `8.10.a.ii` | Chi-square goodness of fit: given probabilities; p-value | 2: #27, #30 |
| `8.6.a.i` | One-sample t test: upper: H1 mu > mu0; decide by critical value | 2: #1, #19 |
| `8.6.b.i` | One-sample t test: lower: H1 mu < mu0; decide by critical value | 2: #22, #23 |
| `7.1.b` | Unbiasedness: rescale a biased estimator | 1: #14 |
| `7.1.c` | Unbiasedness: build an unbiased estimator of g(theta) | 1: #25 |
| `7.2.a` | Mean squared error: compute | 1: #39 |
| `7.2.b` | Mean squared error: compare estimators | 1: #39 |
| `7.2.c` | Mean squared error: minimize the variance over a weight (calculus) | 1: #4 |
| `8.1.c` | Set up H0 and H1: pick H0 so the serious error is Type I | 1: #7 |
| `8.10.a.i` | Chi-square goodness of fit: given probabilities; decide | 1: #31 |
| `8.10.b.ii` | Chi-square goodness of fit: binned continuous data; p-value | 1: #29 |
| `8.10.c.ii` | Chi-square goodness of fit: two categories (a proportion test); p-value | 1: #32 |
| `8.2.d` | Power, level and cutoff of a given test: smallest integer cutoff (discrete) | 1: #2 |
| `8.2.e` | Power, level and cutoff of a given test: level by counting outcomes | 1: #13 |
| `8.2.f` | Power, level and cutoff of a given test: construct a test with alpha = 0 | 1: #12 |
| `8.3.a` | p-value: exact tail (binomial) | 1: #16 |
| `8.4.a.iii` | Simple vs simple tests: minimize a alpha + b beta: reject iff f1/f0 > a/b; Bernoulli or binomial (discrete) | 1: #28 |
| `8.4.b.ii` | Simple vs simple tests: Neyman-Pearson: most powerful at level alpha0; exponential or Poisson sum (gamma) | 1: #43 |
| `8.4.b.iv` | Simple vs simple tests: Neyman-Pearson: most powerful at level alpha0; uniform or other | 1: #12 |
| `8.5.a.iii` | z test for a normal mean (sigma known): upper: H1 mu > mu0; power or cutoff | 1: #11 |
| `8.5.c.i` | z test for a normal mean (sigma known): two-sided; decide by critical value | 1: #5 |
| `8.5.c.ii` | z test for a normal mean (sigma known): two-sided; p-value | 1: #3 |
| `8.5.c.iii` | z test for a normal mean (sigma known): two-sided; power or cutoff | 1: #10 |
| `8.6.b.ii` | One-sample t test: lower: H1 mu < mu0; p-value (bracket) | 1: #17 |
| `8.7.a.i` | Paired t test: upper; decide | 1: #44 |
| `8.8.a.i` | Two-sample t test, equal variances: upper; decide | 1: #36 |
| `8.8.b.i` | Two-sample t test, equal variances: lower; decide | 1: #34 |
| `8.8.b.ii` | Two-sample t test, equal variances: lower; p-value | 1: #37 |
| `8.8.c.i` | Two-sample t test, equal variances: two-sided; decide | 1: #35 |
| `8.8.c.ii` | Two-sample t test, equal variances: two-sided; p-value | 1: #33 |
| `9.1.a` | Bayes test with costs: simple vs simple: compare weighted likelihoods | 1: #93 |
| `9.1.b` | Bayes test with costs: one-sided H0 with a named posterior | 1: #53 |
| `9.1.c` | Bayes test with costs: improper prior: same as the t test | 1: #17 |
| `9.1.d` | Bayes test with costs: two-sided closeness |mu1-mu2| <= d | 1: #145 |

## The method tree

### 1 Probability floor

#### 1.1 Bayes rule for events

Terms: [[Bayes' rule for events|P7]]

- **E0** $P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B\mid A)P(A)+P(B\mid A^c)P(A^c)}$ · template
- **E1** $\text{name }A\text{ (cause) and }B\text{ (what was observed)}$ · sort the givens
- **E2** $P(B)=P(B\mid A)P(A)+P(B\mid A^c)P(A^c)$ · total probability
- **E3** $P(A\mid B)=\frac{P(B\mid A)P(A)}{P(B)}$ · divide
- Cue: a base rate plus an imperfect test or machine; "given that it was flagged / defective"
- Trap: the denominator is P(B), not P(B given A)

| Path | Option | Problems |
|---|---|---|
| `1.1.a` | two causes (A vs not A) | 1: #147 |
| `1.1.b` | several causes (a partition, e.g. machines) | 1: #146 |

#### 1.2 Exact probability from a named distribution

Terms: [[The distribution sheet|P4]], [[Random variables, pmf, pdf, cdf|P2]]

- **E0** $P(X\in A)=\sum_{x\in A}f(x)\ \text{or}\ \int_A f(x)\,dx$ · template
- Cue: a fully specified distribution and an event about X (no unknown parameter to estimate)

| Path | Option | Problems |
|---|---|---|
| `1.2.a` | Binomial pmf or tail sum | 5: #2, #16, #28, #48, #146 |
| `1.2.b` | Normal via standardizing and the Phi table | 1: #18 |
| `1.2.c` | other sheet distribution (Poisson, Exponential, Gamma cdf) | 1: #9 |

#### 1.3 Expectation and variance algebra

Terms: [[Expectation and variance rules|P3]]

- **E0** $E[aX+b]=aE[X]+b,\ \operatorname{Var}(aX+b)=a^2\operatorname{Var}X,\ \operatorname{Var}\sum X_i=\sum\operatorname{Var}X_i$ · template (independent)
- Cue: "find the mean / variance of" a combination of random variables

| Path | Option | Problems |
|---|---|---|
| `1.3.a` | linear combination of independent variables | 4: #4, #24, #25, #146 |
| `1.3.b` | a moment by integrating x^k f(x) | 2: #15, #40 |

### 2 Likelihood and prior

#### 2.1 Write the likelihood

Terms: [[Likelihood Function|I3]]

- **E0** $L(\theta)=\prod_{i=1}^n f(x_i\mid\theta)$ · template
- **E1** $f(x_i\mid\theta)\text{ from the distribution sheet}$ · pick the family
- **E2** $\prod\theta^{x_i}=\theta^{\sum x_i},\ \prod e^{-\theta x_i}=e^{-\theta\sum x_i}$ · collect powers into sums
- **E3** $\times\,\mathbf 1\{\theta\ \text{in the allowed range}\}$ · only if the support depends on theta
- Cue: "write the likelihood", data values plus a model with one unknown parameter
- Trap: the likelihood is a function of theta with the data fixed, not a pdf in theta

| Path | Option | Problems |
|---|---|---|
| `2.1.a.i` | discrete family; write L | 4: #59, #74, #77, #102 |
| `2.1.a.ii` | discrete family; also sketch it or locate its peak | 3: #56, #59, #76 |
| `2.1.b.i` | continuous family; write L | 2: #78, #101 |
| `2.1.b.ii` | continuous family; also sketch it or locate its peak | 1: #75 |
| `2.1.c.i` | support depends on theta (indicator); write L | 0 |
| `2.1.c.ii` | support depends on theta (indicator); also sketch it or locate its peak | 0 |

#### 2.2 Build or judge a prior

Terms: [[Prior Distribution|I4]]

- **E0** $\pi(\theta)\ \text{a pdf on the parameter space}\ \Theta$ · template
- Cue: "determine the prior pdf", "is this a reasonable prior", prior given by its mean and variance
- Trap: Beta variance is m(1-m)/(alpha+beta+1), with the +1

| Path | Option | Problems |
|---|---|---|
| `2.2.a` | Gamma from mean m and variance v: beta=m/v, alpha=m beta | 5: #55, #59, #60, #109, #112 |
| `2.2.b` | Beta from mean m and variance v: alpha+beta=m(1-m)/v - 1 | 3: #59, #106, #110 |
| `2.2.c` | discrete prior on the listed values | 2: #104, #108 |
| `2.2.d` | no information: Uniform(0,1)=Beta(1,1) | 2: #69, #105 |
| `2.2.e` | judge a prior: its support must equal Theta | 3: #59, #107, #111 |
| `2.2.f` | prior mean or variance by integration | 1: #40 |

### 3 Bayesian estimation

#### 3.1 Posterior by kernel matching

Terms: [[Posterior distribution and kernel matching|B1]]

- **E0** $\pi(\theta\mid x)\propto f_n(x\mid\theta)\,\pi(\theta)$ · template
- **E1** $f_n(x\mid\theta)\ \text{(node 2.1)}$ · likelihood
- **E2** $f_n(x\mid\theta)\pi(\theta)$ · multiply by the prior
- **E3** $\text{drop every factor without }\theta$ · proportionality
- **E4** $\theta^{a-1}(1-\theta)^{b-1}\to\text{Beta},\ \theta^{a-1}e^{-b\theta}\to\text{Gamma},\ e^{-(\theta-m)^2/2v}\to N$ · match the kernel
- Cue: "find the posterior distribution", a prior and data

| Path | Option | Problems |
|---|---|---|
| `3.1.a` | Beta kernel | 2: #69, #82 |
| `3.1.b` | Gamma kernel | 1: #88 |
| `3.1.c` | Normal kernel | 0 |
| `3.1.d` | discrete prior (normalize by the sum) | 0 |

#### 3.2 Conjugate update

Terms: [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)|B2]]

- **E0** $\text{prior parameters}+\text{data summary}\to\text{posterior parameters}$ · template
- Cue: prior family matches the data family (Beta with 0/1 data, Gamma with counts or waiting times, Normal with normal data and known variance)
- Trap: Exponential data adds n to alpha and the SUM to beta; Poisson does the reverse

| Path | Option | Problems |
|---|---|---|
| `3.2.a.i` | Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); forward: posterior from prior and data | 5: #73, #81, #84, #91, #127 |
| `3.2.a.ii` | Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); backward: recover the prior from the posterior | 0 |
| `3.2.a.iii` | Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); structure: weighted average, limit as n grows, or a bound | 1: #86 |
| `3.2.b.i` | Gamma-Poisson: Gamma(alpha+sum x, beta+n); forward: posterior from prior and data | 4: #72, #87, #92, #131 |
| `3.2.b.ii` | Gamma-Poisson: Gamma(alpha+sum x, beta+n); backward: recover the prior from the posterior | 0 |
| `3.2.b.iii` | Gamma-Poisson: Gamma(alpha+sum x, beta+n); structure: weighted average, limit as n grows, or a bound | 1: #89 |
| `3.2.c.i` | Gamma-Exponential: Gamma(alpha+n, beta+sum x); forward: posterior from prior and data | 4: #52, #55, #60, #88 |
| `3.2.c.ii` | Gamma-Exponential: Gamma(alpha+n, beta+sum x); backward: recover the prior from the posterior | 0 |
| `3.2.c.iii` | Gamma-Exponential: Gamma(alpha+n, beta+sum x); structure: weighted average, limit as n grows, or a bound | 0 |
| `3.2.d.i` | Normal-Normal: mu1=(s2 mu0+n v0 xbar)/(s2+n v0), v1=s2 v0/(s2+n v0); forward: posterior from prior and data | 3: #79, #80, #83 |
| `3.2.d.ii` | Normal-Normal: mu1=(s2 mu0+n v0 xbar)/(s2+n v0), v1=s2 v0/(s2+n v0); backward: recover the prior from the posterior | 1: #90 |
| `3.2.d.iii` | Normal-Normal: mu1=(s2 mu0+n v0 xbar)/(s2+n v0), v1=s2 v0/(s2+n v0); structure: weighted average, limit as n grows, or a bound | 1: #85 |

#### 3.3 Bayes estimator

Terms: [[Loss functions and Bayes estimators|B3]]

- **E0** $\delta^*(x)=\arg\min_a E[L(\theta,a)\mid x]$ · template
- **E1** $\text{posterior (3.1 or 3.2)}$ · first get the posterior
- **E2** $\text{squared error}\Rightarrow E(\theta\mid x);\ \text{absolute error}\Rightarrow\text{median}$ · the loss picks the summary
- Cue: "Bayes estimate / estimator", "squared error loss", "absolute error loss"

| Path | Option | Problems |
|---|---|---|
| `3.3.a` | squared error: posterior mean | 8: #55, #72, #73, #86, #87, #89, #91, #127 |
| `3.3.b` | absolute error: posterior median | 1: #127 |
| `3.3.c` | estimate a function g(theta): E[g(theta) given x] by an integral | 1: #129 |

#### 3.4 Predictive density and improper priors (Tier D)

Terms: [[Improper priors and the posterior predictive|X2]]

- Cue: "predict the next observation", a prior like 1/theta that does not integrate

| Path | Option | Problems |
|---|---|---|
| `3.4.a` | posterior predictive: integral of f(x_new given theta) times the posterior | 1: #130 |
| `3.4.b` | improper prior to posterior | 2: #127, #131 |

#### 3.5 Normal-gamma prior, mean and precision unknown (Tier D)

Terms: [[Normal-gamma prior (mean and precision both unknown)|X1]]

- Cue: a prior on BOTH mu and sigma^2 (hyperparameters mu0, lambda0, alpha0, beta0)

| Path | Option | Problems |
|---|---|---|
| `3.5.a` | posterior hyperparameters | 2: #137, #144 |
| `3.5.b` | marginal t for mu and its interval | 2: #128, #137 |
| `3.5.c` | probability about sigma via 2 beta1 tau ~ chi-square | 1: #144 |

### 4 Maximum likelihood

#### 4.1 Calculus MLE

Terms: [[Maximum likelihood estimator|M1]]

- **E0** $\hat\theta=\arg\max_\theta\ell(\theta),\ \ell=\log L$ · template
- **E1** $L(\theta)\ \text{(node 2.1)}$ · likelihood
- **E2** $\ell(\theta)=\log L$ · logs turn products into sums
- **E3** $\ell^\prime(\theta)=0$ · stationary point
- **E4** $\hat\theta=\dots$ · solve
- **E5** $\ell^{\prime\prime}<0\ \text{and check the boundary of }\Theta$ · confirm a maximum
- Cue: "find the MLE", a smooth pdf whose support does not depend on theta

| Path | Option | Problems |
|---|---|---|
| `4.1.a` | one parameter | 8: #38, #48, #56, #94, #99, #101, #102, #103 |
| `4.1.b` | two parameters (set both partial derivatives to 0) | 2: #95, #98 |

#### 4.2 Support-boundary MLE (no derivative)

Terms: [[MLE edge case, support depends on theta|M2]]

- **E0** $L(\theta)\propto\theta^{-n}\,\mathbf 1\{\theta\ge\max x_i\}\ \text{is monotone, so the MLE is an endpoint}$ · template
- Cue: Uniform, or any pdf whose range involves theta
- Trap: setting the derivative to zero gives nothing here

| Path | Option | Problems |
|---|---|---|
| `4.2.a` | upper bound only: max X | 0 |
| `4.2.b` | both endpoints: (min X, max X) | 1: #114 |

#### 4.3 Finite parameter space

Terms: [[Maximum likelihood estimator|M1]]

- **E0** $\hat\theta=\arg\max_{\theta\in\{\theta_1,\dots\}}L(\theta)$ · compare L at each allowed value
- Cue: Theta is a short list of values

| Path | Option | Problems |
|---|---|---|
| `4.3` | Finite parameter space | 1: #100 |

#### 4.4 Invariance: MLE of g(theta)

Terms: [[Invariance and consistency of the MLE|M3]]

- **E0** $\widehat{g(\theta)}=g(\hat\theta)$ · template
- Cue: "MLE of the median / mean / quantile / 1 over theta"

| Path | Option | Problems |
|---|---|---|
| `4.4.a` | MLE of g(theta): function of one parameter | 0 |
| `4.4.b` | MLE of g(theta): quantile or median of the fitted distribution | 2: #94, #95 |

#### 4.5 Numerical MLE (Tier D)

Terms: [[Numerical MLE (Newton's method, EM)|X3]]


| Path | Option | Problems |
|---|---|---|
| `4.5.a` | Newton step alpha1 = alpha0 - l'(alpha0)/l''(alpha0) | 1: #143 |
| `4.5.b` | EM: E-step then M-step | 2: #141, #142 |

### 5 Sampling distributions

#### 5.1 Distribution of a mean or a sum

Terms: [[Sampling Distribution|D1]], [[Law of large numbers and central limit theorem|P5]]

- **E0** $\bar X\sim N(\mu,\tfrac{\sigma^2}{n})\ \text{(normal)};\ \sum X_i\sim\text{Bin}(n,p);\ \sum X_i\sim\text{Gamma}(n,\lambda)\ \text{(exponential)}$ · template
- Cue: "sampling distribution of", "distribution of the sample mean / proportion / sum"

| Path | Option | Problems |
|---|---|---|
| `5.1.a` | exact normal | 2: #42, #50 |
| `5.1.b` | binomial count or proportion | 2: #49, #51 |
| `5.1.c` | gamma sum of exponentials | 2: #38, #43 |
| `5.1.d` | CLT approximation | 3: #3, #18, #49 |

#### 5.2 Distribution of the maximum

Terms: [[Sampling Distribution|D1]], [[MLE edge case, support depends on theta|M2]]

- **E0** $P(\max X_i\le t)=F(t)^n=(t/\theta)^n\ \text{for Uniform}(0,\theta)$ · template
- Cue: max of the sample, Uniform(0, theta)

| Path | Option | Problems |
|---|---|---|
| `5.2.i` | CDF and pdf | 1: #45 |
| `5.2.ii` | mean and variance | 3: #14, #45, #46 |
| `5.2.iii` | a probability statement about the max | 2: #6, #113 |

#### 5.3 Build or use a chi-square variable

Terms: [[Chi-Square Distribution|D2]], [[Build a chi-square or t variable and read probabilities|D5]]

- **E0** $\sum_{j=1}^m Z_j^2\sim\chi^2_m\ \text{for independent } Z_j\sim N(0,1)$ · template
- **E1** $Z_j=\frac{\text{sum}}{\sqrt{\text{its variance}}}$ · standardize each piece
- **E2** $\sum Z_j^2$ · square and add
- **E3** $m=\text{number of independent squared standard normals}$ · count df
- Cue: sums of squares of normals, "distance from the origin", "find c so cY is chi-square"

| Path | Option | Problems |
|---|---|---|
| `5.3.a` | find c and df so cY is chi-square | 2: #42, #121 |
| `5.3.b` | probability or quantile from the chi-square table | 2: #54, #66 |
| `5.3.c` | chi-square to Gamma: cX ~ Gamma(m/2, 1/(2c)) | 4: #41, #43, #126, #132 |
| `5.3.d` | moments, mode, or related (mean m, var 2m, chi mean) | 2: #15, #65 |
| `5.3.e` | CLT approximation for large df | 1: #18 |

#### 5.4 Variance estimator to chi-square

Terms: [[Joint distribution of the sample mean and sample variance|D3]], [[Build a chi-square or t variable and read probabilities|D5]]

- **E0** $\frac{\sum(X_i-\mu)^2}{\sigma^2}\sim\chi^2_n;\quad\frac{\sum(X_i-\bar X)^2}{\sigma^2}=\frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$ · template
- **E1** $\text{multiply the event through by } n/\sigma^2\ \text{(or }(n-1)/\sigma^2)$ · make the chi-square appear
- **E2** $\text{read the table}$ · probability, or scan rows for n
- Cue: an event about a variance estimate divided by sigma^2
- Trap: mu known gives n df; estimating mu costs one

| Path | Option | Problems |
|---|---|---|
| `5.4.a.i` | mu known (n df); the distribution | 3: #47, #63, #126 |
| `5.4.a.ii` | mu known (n df); a probability | 4: #61, #67, #70, #122 |
| `5.4.a.iii` | mu known (n df); the smallest n (scan the table) | 0 |
| `5.4.b.i` | mu estimated by Xbar (n-1 df); the distribution | 2: #41, #57 |
| `5.4.b.ii` | mu estimated by Xbar (n-1 df); a probability | 3: #62, #64, #122 |
| `5.4.b.iii` | mu estimated by Xbar (n-1 df); the smallest n (scan the table) | 1: #124 |

#### 5.5 Proofs about Xbar and S^2

Terms: [[Joint distribution of the sample mean and sample variance|D3]]

- Cue: "show that", "prove" with normal samples

| Path | Option | Problems |
|---|---|---|
| `5.5.a` | Xbar is normal | 1: #71 |
| `5.5.b` | sum of squared deviations is chi-square n-1 | 1: #71 |
| `5.5.c` | Xbar and S^2 are independent | 2: #64, #71 |

#### 5.6 Build or use a t variable

Terms: [[t Distribution|D4]], [[Build a chi-square or t variable and read probabilities|D5]]

- **E0** $\frac{Z}{\sqrt{Y/m}}\sim t_m;\quad\frac{\sqrt n(\bar X-\mu)}{S}\sim t_{n-1}$ · template
- **E1** $Z=\frac{\text{normal combination}}{\sqrt{\text{variance}}}$ · numerator
- **E2** $Y=\sum(\text{other }X_j)^2\sim\chi^2_m$ · denominator, independent pieces
- **E3** $\frac{Z}{\sqrt{Y/m}}\ \text{then match constants}$ · solve for c
- Cue: normal over root of sum of squares; Xbar with S in place of sigma

| Path | Option | Problems |
|---|---|---|
| `5.6.a` | find c and df | 2: #123, #125 |
| `5.6.b` | probability, percentile or quantile from the t table | 2: #68, #97 |
| `5.6.c` | t moments (mean 0, variance m/(m-2)) | 1: #58 |
| `5.6.d` | derive the t pdf (Tier D) | 1: #96 |

#### 5.7 Sample size from a sampling distribution

Terms: [[Sample size from a sampling distribution|D6]]

- **E0** $\text{probability or MSE condition in }n\ \Rightarrow\ \text{solve, round UP}$ · template
- Cue: "how large must n be so that P(...) >= 0.95" or "E|Xbar - mu|^2 <= eps"

| Path | Option | Problems |
|---|---|---|
| `5.7.a` | P(|Xbar-mu|<=d) >= gamma, normal | 1: #139 |
| `5.7.b` | E|Xbar-mu|^2 <= eps (Bernoulli: worst case p=1/2) | 2: #138, #140 |
| `5.7.c` | Uniform max: 1-0.9^n | 1: #113 |
| `5.7.d` | mean and sd precision together | 1: #64 |

#### 5.8 Distribution of a transformed estimator or pivot ratio

Terms: [[Sampling Distribution|D1]]

- **E0** $P(g(T)\le t)=P(T\ \text{on the other side of }g^{-1}(t))\ \text{when }g\text{ decreases}$ · template
- Cue: estimator is 1/T, n/T, or a/(b+T) of a gamma T

| Path | Option | Problems |
|---|---|---|
| `5.8.a` | CDF of the transformed estimator via the Gamma cdf | 2: #38, #52 |
| `5.8.b` | probability that thetahat/theta lands in a band (pivot) | 1: #136 |

### 6 Interval estimation

#### 6.1 Confidence interval for a normal mean

Terms: [[Confidence interval for a normal mean|C1]]

- **E0** $\bar x\pm z_{1-\alpha/2}\frac{\sigma}{\sqrt n}\ (\sigma\text{ known});\quad\bar x\pm t_{n-1,1-\alpha/2}\frac{s}{\sqrt n}\ (\sigma\text{ unknown})$ · template
- **E1** $\text{pick }z\text{ or }t\ \text{from whether }\sigma\text{ is given}$ · the fork
- **E2** $\text{quantile from the table at }1-\alpha/2$ · both tails share alpha
- **E3** $\text{half-width}=\text{quantile}\times\text{SE}$ · margin
- Cue: "confidence interval for mu", normal data
- Trap: data given but no sigma means t with n-1 df

| Path | Option | Problems |
|---|---|---|
| `6.1.a.i` | sigma known (z); numeric interval | 1: #118 |
| `6.1.a.ii` | sigma known (z); derive or prove the coverage | 1: #116 |
| `6.1.a.iii` | sigma known (z); length or expected length | 0 |
| `6.1.b.i` | sigma unknown (t); numeric interval | 4: #115, #117, #119, #120 |
| `6.1.b.ii` | sigma unknown (t); derive or prove the coverage | 0 |
| `6.1.b.iii` | sigma unknown (t); length or expected length | 1: #57 |

#### 6.2 Confidence interval for a variance

Terms: [[Pivotal quantity and the CI for a variance|C3]]

- **E0** $\left(\frac{(n-1)s^2}{\chi^2_{n-1,1-\alpha/2}},\ \frac{(n-1)s^2}{\chi^2_{n-1,\alpha/2}}\right)$ · template
- **E1** $\chi^2_{n-1,\alpha/2}\le\frac{(n-1)S^2}{\sigma^2}\le\chi^2_{n-1,1-\alpha/2}$ · pivot sandwich
- **E2** $\text{take reciprocals (inequalities flip), multiply by }(n-1)S^2$ · isolate sigma^2
- Cue: "confidence interval for sigma^2 / the variance"
- Trap: the BIG quantile goes under the LOWER limit

| Path | Option | Problems |
|---|---|---|
| `6.2.i` | general formula | 1: #135 |
| `6.2.ii` | numeric | 2: #134, #135 |

#### 6.3 Interval from another pivot

Terms: [[Pivotal quantity and the CI for a variance|C3]]

- Cue: exponential or gamma data, "use ... as a pivotal quantity"

| Path | Option | Problems |
|---|---|---|
| `6.3.a` | two-sided via 2 sum X / mu ~ chi-square 2n | 1: #132 |
| `6.3.b` | one-sided upper limit from a gamma quantile | 1: #133 |

#### 6.4 Sample size for a confidence interval length

Terms: [[Sample size for a confidence interval|C5]]

- **E0** $2z_{1-\alpha/2}\frac{\sigma}{\sqrt n}\le\ell\Rightarrow n\ge\left(\frac{2z_{1-\alpha/2}\sigma}{\ell}\right)^2$ · round UP
- Cue: "how many ... so the CI has length at most"

| Path | Option | Problems |
|---|---|---|
| `6.4` | Sample size for a confidence interval length | 2: #148, #149 |

#### 6.5 Interpret a confidence interval

Terms: [[Interpreting a confidence interval|C2]]

- Cue: "interpret", "what does 95% mean", repeated intervals

| Path | Option | Problems |
|---|---|---|
| `6.5.a` | long-run coverage of the procedure | 1: #150 |
| `6.5.b` | a coverage paradox example | 1: #151 |

#### 6.6 Bayesian interval

Terms: [[Bayesian credible interval|C4]], [[Normal-gamma prior (mean and precision both unknown)|X1]], [[Improper priors and the posterior predictive|X2]]

- Cue: "credible / posterior interval", "posterior probability that theta is in"

| Path | Option | Problems |
|---|---|---|
| `6.6.a` | from a named posterior | 0 |
| `6.6.b` | improper prior gives the t interval | 1: #128 |

### 7 Estimator quality

#### 7.1 Unbiasedness · **tested**

Terms: [[Unbiased estimator and bias|E1]]

- **E0** $\operatorname{Bias}(\delta)=E[\delta(X)]-\theta$ · template
- **E1** $E[\delta(X)]\ \text{by linearity (1.3) or a known sampling distribution}$ · expectation
- **E2** $E[\delta]-\theta=0\ \text{for every }\theta$ · the test
- Cue: "is ... unbiased", "find c so that c delta is unbiased", "find an unbiased estimator of"

| Path | Option | Problems |
|---|---|---|
| `7.1.a` | check or prove E[delta]=theta | 2: #24, #39 |
| `7.1.b` | rescale a biased estimator | 1: #14 |
| `7.1.c` | build an unbiased estimator of g(theta) | 1: #25 |
| `7.1.d` | linear combination of unbiased estimators | 2: #4, #26 |

#### 7.2 Mean squared error · **tested**

Terms: [[Mean squared error and the bias-variance decomposition|E2]]

- **E0** $\operatorname{MSE}(\delta)=\operatorname{Var}(\delta)+\operatorname{Bias}(\delta)^2$ · template
- Cue: "MSE", "which estimator is better", "minimum variance"

| Path | Option | Problems |
|---|---|---|
| `7.2.a` | compute | 1: #39 |
| `7.2.b` | compare estimators | 1: #39 |
| `7.2.c` | minimize the variance over a weight (calculus) | 1: #4 |

### 8 Hypothesis tests

#### 8.1 Set up H0 and H1 · **tested**

Terms: [[Null and alternative, simple and composite, one and two-sided|T1]]

- **E0** $H_0:\theta\in\Theta_0\ \text{vs}\ H_1:\theta\in\Theta_1,\ \text{equality always in }H_0$ · template
- Cue: "test the claim", "state the hypotheses"

| Path | Option | Problems |
|---|---|---|
| `8.1.a` | "equals" claim: two-sided | 3: #1, #3, #8 |
| `8.1.b` | "at least / at most" claim: one-sided, equality in H0 | 5: #1, #2, #7, #22, #34 |
| `8.1.c` | pick H0 so the serious error is Type I | 1: #7 |

#### 8.2 Power, level and cutoff of a given test · **tested**

Terms: [[Test Statistic and Rejection Region|T2]], [[Type I and II error, power function, level and size|T3]]

- **E0** $\pi(\theta)=P(X\in R\mid\theta);\ \alpha=\sup_{\theta\in\Theta_0}\pi(\theta);\ \beta(\theta_1)=1-\pi(\theta_1)$ · template
- **E1** $R\ \text{in terms of the statistic}$ · the rule
- **E2** $\pi(\theta)\ \text{as a function of }\theta$ · power
- **E3** $\sup\ \text{over }H_0\ \text{(usually at the boundary)}$ · level
- Cue: "power function", "level / size", "type I / II error", "find c for level 0.05"

| Path | Option | Problems |
|---|---|---|
| `8.2.a` | power function of a given rule | 3: #6, #9, #11 |
| `8.2.b` | level = sup over H0 | 4: #2, #6, #9, #11 |
| `8.2.c` | cutoff c for level alpha0 (continuous) | 3: #5, #10, #11 |
| `8.2.d` | smallest integer cutoff (discrete) | 1: #2 |
| `8.2.e` | level by counting outcomes | 1: #13 |
| `8.2.f` | construct a test with alpha = 0 | 1: #12 |

#### 8.3 p-value · **tested**

Terms: [[p-value|T4]], [[Bracket a p-value from the t table|R2]]

- **E0** $p=P(T\ \text{as or more extreme than observed}\mid H_0)$ · template; reject iff p <= alpha0
- Cue: "p-value", "smallest level at which H0 is rejected", "is this surprising"

| Path | Option | Problems |
|---|---|---|
| `8.3.a` | exact tail (binomial) | 1: #16 |
| `8.3.b` | normal tail | 0 |
| `8.3.c` | bracket from the t or chi-square table | 0 |

#### 8.4 Simple vs simple tests · **tested**

Terms: [[Minimize a alpha plus b beta, likelihood ratio test|N1]], [[Most powerful test at level alpha_0 (Neyman-Pearson)|N2]]

- **E0** $\frac{f_1(x)}{f_0(x)}\ \text{compared with a constant}$ · template
- **E1** $f_0=f_n(x\mid\theta_0),\ f_1=f_n(x\mid\theta_1)$ · two likelihoods
- **E2** $\frac{f_1}{f_0}\ \text{as a function of the summary }(\sum x\ \text{or}\ \bar x)$ · simplify
- **E3** $\text{log both sides; flip if dividing by a negative}$ · rewrite as summary vs c
- Cue: two specific parameter values; "minimize alpha + beta" or "most powerful test of level alpha0"

| Path | Option | Problems |
|---|---|---|
| `8.4.a.i` | minimize a alpha + b beta: reject iff f1/f0 > a/b; normal mean | 0 |
| `8.4.a.ii` | minimize a alpha + b beta: reject iff f1/f0 > a/b; exponential or Poisson sum (gamma) | 0 |
| `8.4.a.iii` | minimize a alpha + b beta: reject iff f1/f0 > a/b; Bernoulli or binomial (discrete) | 1: #28 |
| `8.4.a.iv` | minimize a alpha + b beta: reject iff f1/f0 > a/b; uniform or other | 0 |
| `8.4.b.i` | Neyman-Pearson: most powerful at level alpha0; normal mean | 0 |
| `8.4.b.ii` | Neyman-Pearson: most powerful at level alpha0; exponential or Poisson sum (gamma) | 1: #43 |
| `8.4.b.iii` | Neyman-Pearson: most powerful at level alpha0; Bernoulli or binomial (discrete) | 0 |
| `8.4.b.iv` | Neyman-Pearson: most powerful at level alpha0; uniform or other | 1: #12 |

#### 8.5 z test for a normal mean (sigma known) · **tested**

Terms: [[Most powerful test at level alpha_0 (Neyman-Pearson)|N2]], [[Type I and II error, power function, level and size|T3]]

- **E0** $Z=\frac{\sqrt n(\bar X-\mu_0)}{\sigma}\sim N(0,1)\ \text{at }\mu_0$ · template
- Cue: normal data, sigma GIVEN, claim about mu

| Path | Option | Problems |
|---|---|---|
| `8.5.a.i` | upper: H1 mu > mu0; decide by critical value | 0 |
| `8.5.a.ii` | upper: H1 mu > mu0; p-value | 0 |
| `8.5.a.iii` | upper: H1 mu > mu0; power or cutoff | 1: #11 |
| `8.5.b.i` | lower: H1 mu < mu0; decide by critical value | 0 |
| `8.5.b.ii` | lower: H1 mu < mu0; p-value | 0 |
| `8.5.b.iii` | lower: H1 mu < mu0; power or cutoff | 0 |
| `8.5.c.i` | two-sided; decide by critical value | 1: #5 |
| `8.5.c.ii` | two-sided; p-value | 1: #3 |
| `8.5.c.iii` | two-sided; power or cutoff | 1: #10 |

#### 8.6 One-sample t test · **tested**

Terms: [[One-sample t test|R1]]

- **E0** $U=\frac{\sqrt n(\bar X-\mu_0)}{S}\sim t_{n-1}\ \text{at }\mu_0$ · template
- **E1** $\bar x,\ S^2=\frac{\sum(x_i-\bar x)^2}{n-1}$ · summaries
- **E2** $U\ \text{value}$ · plug in
- **E3** $\text{compare with }t_{n-1,1-\alpha_0}\ \text{(or }1-\alpha_0/2)$ · decide
- Cue: one normal sample, sigma NOT given, claim about mu
- Trap: DeGroot writes sigma-hat with n-1 inside; with the MLE sigma-hat use sqrt(n-1) in U

| Path | Option | Problems |
|---|---|---|
| `8.6.a.i` | upper: H1 mu > mu0; decide by critical value | 2: #1, #19 |
| `8.6.a.ii` | upper: H1 mu > mu0; p-value (bracket) | 0 |
| `8.6.b.i` | lower: H1 mu < mu0; decide by critical value | 2: #22, #23 |
| `8.6.b.ii` | lower: H1 mu < mu0; p-value (bracket) | 1: #17 |
| `8.6.c.i` | two-sided; decide by critical value | 4: #1, #19, #20, #21 |
| `8.6.c.ii` | two-sided; p-value (bracket) | 0 |

#### 8.7 Paired t test · **tested**

Terms: [[Paired t Test|R3]]

- **E0** $U=\frac{\sqrt n\,\bar D}{S_D}\sim t_{n-1},\ D_i=X_i-Y_i,\ n=\#\text{pairs}$ · template
- Cue: before/after on the same subjects, matched pairs

| Path | Option | Problems |
|---|---|---|
| `8.7.a.i` | upper; decide | 1: #44 |
| `8.7.a.ii` | upper; p-value | 0 |
| `8.7.b.i` | lower; decide | 0 |
| `8.7.b.ii` | lower; p-value | 0 |
| `8.7.c.i` | two-sided; decide | 0 |
| `8.7.c.ii` | two-sided; p-value | 0 |

#### 8.8 Two-sample t test, equal variances · **tested**

Terms: [[Two-sample t test (equal variances)|R4]]

- **E0** $U=\frac{\sqrt{m+n-2}\,(\bar X-\bar Y)}{\sqrt{\frac1m+\frac1n}\sqrt{SS_X+SS_Y}}\sim t_{m+n-2}$ · template
- **E1** $\bar x,\bar y,\ SS_X=\sum(x_i-\bar x)^2,\ SS_Y$ · summaries
- **E2** $U\ \text{value}$ · plug in
- **E3** $\text{compare with }t_{m+n-2}$ · decide
- Cue: two independent groups, sizes m and n, common unknown variance

| Path | Option | Problems |
|---|---|---|
| `8.8.a.i` | upper; decide | 1: #36 |
| `8.8.a.ii` | upper; p-value | 0 |
| `8.8.b.i` | lower; decide | 1: #34 |
| `8.8.b.ii` | lower; p-value | 1: #37 |
| `8.8.c.i` | two-sided; decide | 1: #35 |
| `8.8.c.ii` | two-sided; p-value | 1: #33 |

#### 8.9 Welch test, unequal variances (Tier D)

Terms: [[Welch approximation (unequal variances)|X4]]

- Cue: two groups, variances NOT assumed equal

| Path | Option | Problems |
|---|---|---|
| `8.9` | Welch test, unequal variances (Tier D) | 1: #152 |

#### 8.10 Chi-square goodness of fit · **tested**

Terms: [[Chi-square goodness-of-fit test|Q1]]

- **E0** $Q=\sum_{i=1}^k\frac{(N_i-E_i)^2}{E_i}\sim\chi^2_{k-1},\ E_i=np_i^{(0)}$ · template
- Cue: counts in k categories against claimed probabilities
- Trap: df is k-1, minus one more per estimated parameter

| Path | Option | Problems |
|---|---|---|
| `8.10.a.i` | given probabilities; decide | 1: #31 |
| `8.10.a.ii` | given probabilities; p-value | 2: #27, #30 |
| `8.10.b.i` | binned continuous data; decide | 0 |
| `8.10.b.ii` | binned continuous data; p-value | 1: #29 |
| `8.10.c.i` | two categories (a proportion test); decide | 0 |
| `8.10.c.ii` | two categories (a proportion test); p-value | 1: #32 |

#### 8.11 Chi-square test of independence · **tested**

Terms: [[Chi-square test of independence (contingency table)|Q2]]

- **E0** $Q=\sum_{i,j}\frac{(N_{ij}-E_{ij})^2}{E_{ij}},\ E_{ij}=\frac{R_iC_j}{n},\ \text{df}=(R-1)(C-1)$ · template
- Cue: a two-way table of counts

| Path | Option | Problems |
|---|---|---|
| `8.11.i` | decide | 0 |
| `8.11.ii` | p-value | 0 |

#### 8.12 Likelihood ratio test for multinomial proportions (Tier D)

Terms: [[Likelihood Ratio Test for Multinomial Proportions|X5]]

- Cue: -2 log Lambda, multinomial counts

| Path | Option | Problems |
|---|---|---|
| `8.12` | Likelihood ratio test for multinomial proportions (Tier D) | 1: #27 |

#### 8.13 Confidence interval and test duality · **tested**

Terms: [[Confidence intervals and tests are the same thing|T5]]

- Cue: "use the interval to decide the test"

| Path | Option | Problems |
|---|---|---|
| `8.13` | Confidence interval and test duality | 0 |

### 9 Bayesian tests

#### 9.1 Bayes test with costs · **tested**

Terms: [[Bayesian test with costs w0 and w1|H1]]

- **E0** $\text{reject }H_0\iff P(H_0\mid x)\le\frac{w_1}{w_0+w_1}$ · template
- **E1** $\text{posterior (3.1 or 3.2)}$ · first
- **E2** $P(H_0\mid x)\ \text{from the posterior}$ · e.g. Phi or Beta/Gamma cdf
- Cue: a prior AND a hypothesis AND costs w0, w1

| Path | Option | Problems |
|---|---|---|
| `9.1.a` | simple vs simple: compare weighted likelihoods | 1: #93 |
| `9.1.b` | one-sided H0 with a named posterior | 1: #53 |
| `9.1.c` | improper prior: same as the t test | 1: #17 |
| `9.1.d` | two-sided closeness |mu1-mu2| <= d | 1: #145 |

## All 152 problems by prominence

Each block: what it asks, what you are given, the cues and what each one signals, the cue system (how the cues combine into a method), the path codes, the equation chain, the answer, and the other routes. `prep::` is yours: 0 can't start, 3 with my sheet, 5 cold.

### #1 Lengths of Fibers One-Sided vs Two-Sided

paths:: 8.1.b, 8.1.a, 8.6.a.i, 8.6.c.i · steps:: 5 · tier:: A · score:: 19.6
- [ ] solved [[Lengths of Fibers One-Sided vs Two-Sided]] [prep:: ]

**Asks.** Fiber lengths, n = 15, observed U = 1.833, alpha0 = 0.05. Is H0: mu <= 5.2 rejected? Is H0: mu = 5.2 rejected?

**Given.**
- n = 15, so 14 df
- observed U = 1.833 (already computed)
- alpha0 = 0.05; two different null hypotheses

**Cues.**
- "mu <= 5.2" → one-sided, upper tail (H1: mu > 5.2)
- "mu = 5.2" → two-sided
- U given, sigma not → t with n-1 = 14 df

**Cue system.** same U, same level, two sidedness choices => two different critical values; the one-sided cutoff is smaller

**Paths.** `8.1.b` Set up H0 and H1: "at least / at most" claim: one-sided, equality in H0; `8.1.a` Set up H0 and H1: "equals" claim: two-sided; `8.6.a.i` One-sample t test: upper: H1 mu > mu0; decide by critical value; `8.6.c.i` One-sample t test: two-sided; decide by critical value

**Equation chain.**
- **E0** $U=\frac{\sqrt n(\bar X-\mu_0)}{S}\sim t_{14}\ \text{at }\mu_0=5.2$ · template 8.6
- **E1** $\text{one-sided: reject iff }U\ge t_{14,0.95}=1.761$ · all of alpha in the upper tail
- **E2** $1.833>1.761\Rightarrow\text{reject }H_0:\mu\le5.2$ · decide
- **E3** $\text{two-sided: reject iff }|U|\ge t_{14,0.975}=2.145$ · alpha split in two tails
- **E4** $1.833<2.145\Rightarrow\text{do not reject }H_0:\mu=5.2$ · decide

**Answer.** One-sided: reject. Two-sided: do not reject. Same data, opposite decisions, because the two-sided test needs a larger |U|.

**Other routes.**
- p-value route: one-sided p is between 0.025 and 0.05; two-sided p doubles it to between 0.05 and 0.10 (`8.3.c`)

### #2 Bernoulli Test Rejection Threshold

paths:: 8.1.b, 8.2.b, 8.2.d, 1.2.a · steps:: 3 · tier:: A · score:: 18.8
- [ ] solved [[Bernoulli Test Rejection Threshold]] [prep:: ]

**Asks.** H0: p <= 0.3 vs H1: p > 0.3 with Y ~ Binomial(10, p), reject when Y >= c. Smallest c giving size <= 0.1, and that size.

**Given.**
- Y ~ Binomial(10, p); rule Y >= c; alpha0 = 0.1

**Cues.**
- "smallest c" with a discrete statistic → scan integer cutoffs, size can not hit 0.1 exactly
- composite H0 p <= 0.3 → size is the sup over H0, at the boundary p = 0.3

**Cue system.** discrete statistic + composite null + target level => evaluate the upper tail at the boundary for c = 4, 5, 6 ... and stop at the first one <= alpha0

**Paths.** `8.1.b` Set up H0 and H1: "at least / at most" claim: one-sided, equality in H0; `8.2.b` Power, level and cutoff of a given test: level = sup over H0; `8.2.d` Power, level and cutoff of a given test: smallest integer cutoff (discrete); `1.2.a` Exact probability from a named distribution: Binomial pmf or tail sum

**Equation chain.**
- **E0** $\alpha(c)=\sup_{p\le0.3}P(Y\ge c\mid p)=P(Y\ge c\mid p=0.3)$ · power rises in p, so the sup is at the boundary
- **E1** $P(Y\ge5\mid0.3)=\sum_{y=5}^{10}\binom{10}{y}0.3^y0.7^{10-y}=0.1503>0.1$ · c = 5 fails
- **E2** $P(Y\ge6\mid0.3)=0.0473\le0.1$ · c = 6 works

**Answer.** c = 6, size 0.0473.

**Other routes.**
- Exact level 0.1 is unreachable without randomizing; that is the discrete-test caveat (`8.4.b.iii`)

### #3 Exam Scores CLT Test

paths:: 8.1.a, 5.1.d, 8.5.c.ii · steps:: 5 · tier:: A · score:: 16.4
- [ ] solved [[Exam Scores CLT Test]] [prep:: ]

**Asks.** 25 exam scores, xbar = 78, s^2 = 25. Test whether the true mean is 80.

**Given.**
- n = 25, xbar = 78, s^2 = 25 (s = 5); mu0 = 80

**Cues.**
- "whether the true mean is 80" → equality claim, two-sided
- exam scores, no normality stated, n = 25 → CLT: Xbar approximately normal
- only s given → use s in place of sigma (large-sample z)

**Cue system.** claim about a mean + approximate normality from the CLT => z statistic with s, two-sided

**Paths.** `8.1.a` Set up H0 and H1: "equals" claim: two-sided; `5.1.d` Distribution of a mean or a sum: CLT approximation; `8.5.c.ii` z test for a normal mean (sigma known): two-sided; p-value

**Equation chain.**
- **E0** $Z=\frac{\bar X-\mu_0}{s/\sqrt n}\approx N(0,1)\ \text{under }H_0$ · template 8.5 with s for sigma
- **E1** $H_0:\mu=80,\ H_1:\mu\ne80$ · equality claim
- **E2** $\bar X\approx N(80,\tfrac{25}{25})=N(80,1)$ · CLT under H0
- **E3** $z=\frac{78-80}{5/5}=-2$ · plug in
- **E4** $p=2(1-\Phi(2))=2(0.0228)=0.0455$ · two-sided p-value

**Answer.** z = -2, p = 0.0455: reject at 0.05, not at 0.01.

**Other routes.**
- With n = 25 and only s, the exact route is the t test: 8.6.c with t_24 (p about 0.057, then do not reject at 0.05) (`8.6.c.ii`)

### #4 Disc7 P3

paths:: 7.1.d, 7.2.c, 1.3.a · steps:: 5 · tier:: A · score:: 15.7
- [ ] solved  [prep:: ]

**Asks.** Xbar_m (type A, variance 4 sigma^2) and Ybar_n (type B, variance sigma^2) share mean theta. thetahat = alpha Xbar_m + (1-alpha) Ybar_n. (a) When unbiased? (b) Which alpha minimizes the variance?

**Given.**
- E X = E Y = theta; Var X = 4 sigma^2, Var Y = sigma^2; independent samples of sizes m, n

**Cues.**
- "for what values ... unbiased" → compute E[thetahat] and set it to theta
- "minimum variance" with a free weight alpha → calculus in alpha

**Cue system.** weighted combination of two unbiased means => always unbiased, then pick alpha by minimizing the variance

**Paths.** `7.1.d` Unbiasedness: linear combination of unbiased estimators; `7.2.c` Mean squared error: minimize the variance over a weight (calculus); `1.3.a` Expectation and variance algebra: linear combination of independent variables

**Equation chain.**
- **E0** $\operatorname{Bias}(\hat\theta)=E[\hat\theta]-\theta$ · template 7.1
- **E1** $E[\hat\theta]=\alpha\theta+(1-\alpha)\theta=\theta$ · linearity, any alpha, m, n
- **E2** $\operatorname{Var}\hat\theta=\alpha^2\frac{4\sigma^2}{m}+(1-\alpha)^2\frac{\sigma^2}{n}$ · independent, constants squared
- **E3** $\frac{d}{d\alpha}:\ \frac{8\alpha\sigma^2}{m}-\frac{2(1-\alpha)\sigma^2}{n}=0$ · minimize
- **E4** $4\alpha n=m(1-\alpha)\Rightarrow\alpha=\frac{m}{m+4n}$ · solve

**Answer.** (a) Unbiased for every alpha, m, n. (b) alpha = m/(m+4n): the noisier sample gets less weight.

**Other routes.**
- General rule: weight each unbiased estimator by the inverse of its variance (`7.2.c`)

### #5 Z Test for Normal Mean (Known Variance)

paths:: 8.5.c.i, 8.2.c · steps:: 3 · tier:: A · score:: 13.7
- [ ] solved [[Z Test for Normal Mean (Known Variance)]] [prep:: ]

**Asks.** For H0: mu = mu0 with known sigma^2, which statistic and rejection rule give an exact level alpha0 test?

**Given.**
- normal data, sigma^2 known, two-sided H1

**Cues.**
- "known sigma^2" → z, not t
- "exact level alpha0" → set P(reject given H0) = alpha0 and solve for the cutoff

**Cue system.** known variance + two-sided => standardize Xbar, split alpha0 into two tails

**Paths.** `8.5.c.i` z test for a normal mean (sigma known): two-sided; decide by critical value; `8.2.c` Power, level and cutoff of a given test: cutoff c for level alpha0 (continuous)

**Equation chain.**
- **E0** $Z=\frac{\sqrt n(\bar X-\mu_0)}{\sigma}\sim N(0,1)\ \text{at }\mu_0$ · template 8.5
- **E1** $P(|Z|\ge c\mid\mu_0)=2(1-\Phi(c))=\alpha_0$ · level condition
- **E2** $c=\Phi^{-1}(1-\alpha_0/2)$ · solve

**Answer.** Reject H0 iff |Z| >= Phi^{-1}(1 - alpha0/2) (1.96 at alpha0 = 0.05).

### #6 Disc8 P2

paths:: 8.2.a, 8.2.b, 5.2.iii · steps:: 4 · tier:: A · score:: 13.2
- [ ] solved  [prep:: ]

**Asks.** Uniform[0, theta], Y = max, H0: theta >= 2 vs H1: theta < 2, reject if Y <= 1.5. (a) Power function. (b) Level.

**Given.**
- X_1..X_n iid Uniform[0, theta]; rejection region Y <= 1.5

**Cues.**
- rule written in terms of the max of uniforms → use the max CDF (t/theta)^n
- "power function" then "level" → pi(theta) for all theta, then sup over H0

**Cue system.** given rule + order statistic => compute P(Y <= 1.5) piecewise in theta, then maximize over theta >= 2

**Paths.** `8.2.a` Power, level and cutoff of a given test: power function of a given rule; `8.2.b` Power, level and cutoff of a given test: level = sup over H0; `5.2.iii` Distribution of the maximum: a probability statement about the max

**Equation chain.**
- **E0** $\pi(\theta)=P(Y\le1.5\mid\theta)$ · template 8.2
- **E1** $P(Y\le t\mid\theta)=(t/\theta)^n\ \text{for }t\le\theta$ · max CDF
- **E2** $\pi(\theta)=1\ (\theta\le1.5);\quad\pi(\theta)=(1.5/\theta)^n\ (\theta>1.5)$ · piecewise
- **E3** $\alpha=\sup_{\theta\ge2}(1.5/\theta)^n=(0.75)^n$ · decreasing in theta, so at theta = 2

**Answer.** pi(theta) = 1 for theta <= 1.5 and (1.5/theta)^n above; level (3/4)^n.

### #7 Egyptian Skulls

paths:: 8.1.c, 8.1.b · steps:: 3 · tier:: A · score:: 12.0
- [ ] solved [[Egyptian Skulls]] [prep:: ]

**Asks.** Testing whether skull breadth decreased over time (mean 140 before). Why take H0: mu >= 140 rather than H0: mu <= 140?

**Given.**
- theory: breadth decreased (mu < 140)

**Cues.**
- "testing whether ... decreased" → the theory you want evidence for goes in H1
- which mistake is worse → make it the Type I error, which alpha controls

**Cue system.** theory to confirm + error seriousness => H1 = theory, H0 = its negation with the equality

**Paths.** `8.1.c` Set up H0 and H1: pick H0 so the serious error is Type I; `8.1.b` Set up H0 and H1: "at least / at most" claim: one-sided, equality in H0

**Equation chain.**
- **E0** $H_0:\mu\ge140\ \text{vs}\ H_1:\mu<140$ · template 8.1
- **E1** $\text{Type I}=\text{reject }H_0\text{ when true}=\text{confirm the theory falsely}$ · the serious error
- **E2** $P(\text{Type I})\le\alpha_0\ \text{is the only error the test controls}$ · why it must be the serious one

**Answer.** H0: mu >= 140, so that falsely confirming the decrease is the Type I error, held to level alpha0.

### #8 Testing a Mean, Fruit Weight

paths:: 8.1.a · steps:: 1 · tier:: A · score:: 12.0
- [ ] solved [[Testing a Mean, Fruit Weight]] [prep:: ]

**Asks.** State H0 and H1 for testing whether a fruit's average weight is 100 g.

**Given.**
- claim: mean weight equals 100 g

**Cues.**
- "equals 100" → equality in H0, two-sided H1

**Cue system.** an equality claim with no direction => two-sided test

**Paths.** `8.1.a` Set up H0 and H1: "equals" claim: two-sided

**Equation chain.**
- **E0** $H_0:\mu=100\ \text{vs}\ H_1:\mu\ne100$ · template 8.1, equality always in H0

**Answer.** H0: mu = 100, H1: mu != 100.

### #9 Disc8 P1

paths:: 8.2.a, 8.2.b, 1.2.c · steps:: 3 · tier:: A · score:: 11.6
- [ ] solved  [prep:: ]

**Asks.** X ~ Exponential(beta), one observation. H0: beta >= 1 vs H1: beta < 1, reject if X >= 1. (a) Power function. (b) Level.

**Given.**
- one observation; rejection region X >= 1

**Cues.**
- "power function" → P(reject) as a function of beta
- composite H0 → level is the sup over beta >= 1

**Cue system.** given rule + exponential tail => pi(beta) = e^{-beta}, decreasing, so the sup over H0 is at beta = 1

**Paths.** `8.2.a` Power, level and cutoff of a given test: power function of a given rule; `8.2.b` Power, level and cutoff of a given test: level = sup over H0; `1.2.c` Exact probability from a named distribution: other sheet distribution (Poisson, Exponential, Gamma cdf)

**Equation chain.**
- **E0** $\pi(\beta)=P(X\ge1\mid\beta)$ · template 8.2
- **E1** $P(X\ge x)=e^{-\beta x}\Rightarrow\pi(\beta)=e^{-\beta}$ · exponential tail
- **E2** $\alpha=\sup_{\beta\ge1}e^{-\beta}=e^{-1}\approx0.368$ · decreasing, so at beta = 1

**Answer.** pi(beta) = e^{-beta}; level e^{-1} = 0.368.

### #10 Disc8 P3

paths:: 8.5.c.iii, 8.2.c · steps:: 3 · tier:: A · score:: 11.6
- [ ] solved  [prep:: ]

**Asks.** Normal, variance 1, n = 25, H0: mu = mu0 vs mu != mu0, reject if |Xbar - mu0| >= c. Find c for level 0.05.

**Given.**
- sigma^2 = 1, n = 25; rule |Xbar - mu0| >= c; alpha = 0.05

**Cues.**
- known variance + two-sided → z cutoff 1.96
- rule on the Xbar scale → convert: c = z times sigma / sqrt n

**Cue system.** level condition under H0 + standardize Xbar => solve for c on the original scale

**Paths.** `8.5.c.iii` z test for a normal mean (sigma known): two-sided; power or cutoff; `8.2.c` Power, level and cutoff of a given test: cutoff c for level alpha0 (continuous)

**Equation chain.**
- **E0** $P(|\bar X-\mu_0|\ge c\mid\mu_0)=0.05$ · level condition
- **E1** $\bar X\sim N(\mu_0,1/25)\Rightarrow P(|Z|\ge5c)=0.05$ · standardize, SE = 1/5
- **E2** $5c=1.96\Rightarrow c=0.392$ · solve

**Answer.** c = 0.392.

### #11 Disc8 P4

paths:: 8.5.a.iii, 8.2.a, 8.2.b, 8.2.c · steps:: 5 · tier:: A · score:: 11.6
- [ ] solved  [prep:: ]

**Asks.** Normal, variance 1, H0: mu <= mu0 vs mu > mu0, reject if sqrt(n)(Xbar - mu0) >= c. (a) Show the power function increases in mu. (b) c for level 0.05.

**Given.**
- sigma = 1; rule sqrt(n)(Xbar - mu0) >= c

**Cues.**
- "show ... increasing function of mu" → write pi(mu) through Phi and read off monotonicity
- composite H0 mu <= mu0 + increasing power → the level is attained at mu0

**Cue system.** standardize under a general mu, then the sup over H0 sits at the boundary

**Paths.** `8.5.a.iii` z test for a normal mean (sigma known): upper: H1 mu > mu0; power or cutoff; `8.2.a` Power, level and cutoff of a given test: power function of a given rule; `8.2.b` Power, level and cutoff of a given test: level = sup over H0; `8.2.c` Power, level and cutoff of a given test: cutoff c for level alpha0 (continuous)

**Equation chain.**
- **E0** $\pi(\mu)=P(\sqrt n(\bar X-\mu_0)\ge c\mid\mu)$ · template 8.2
- **E1** $\sqrt n(\bar X-\mu_0)=Z+\sqrt n(\mu-\mu_0),\ Z\sim N(0,1)$ · shift
- **E2** $\pi(\mu)=1-\Phi(c-\sqrt n(\mu-\mu_0))$ · increasing, since c - sqrt(n)(mu - mu0) falls as mu rises
- **E3** $\alpha=\pi(\mu_0)=1-\Phi(c)=0.05$ · sup over H0 at the boundary
- **E4** $c=1.645$ · solve

**Answer.** (a) pi(mu) = 1 - Phi(c - sqrt(n)(mu - mu0)), increasing in mu. (b) c = 1.645.

### #12 HW5 P1

paths:: 8.2.f, 8.4.b.iv · steps:: 4 · tier:: A · score:: 11.6
- [ ] solved  [prep:: ]

**Asks.** Uniform[0, theta], one observation X. H0: theta = 1 vs H1: theta = 2. Find a test delta with alpha(delta) = 0 and beta(delta) < 1.

**Given.**
- one X; theta is 1 or 2

**Cues.**
- "alpha = 0" → reject only on outcomes impossible under H0
- under H0 X lies in [0, 1] → X > 1 can only happen if theta = 2

**Cue system.** support mismatch between H0 and H1 => reject on the part of the H1 support outside the H0 support

**Paths.** `8.2.f` Power, level and cutoff of a given test: construct a test with alpha = 0; `8.4.b.iv` Simple vs simple tests: Neyman-Pearson: most powerful at level alpha0; uniform or other

**Equation chain.**
- **E0** $\alpha(\delta)=P(\text{reject}\mid\theta=1),\ \beta(\delta)=P(\text{accept}\mid\theta=2)$ · template 8.2
- **E1** $\delta:\ \text{reject }H_0\iff X>1$ · impossible under theta = 1
- **E2** $\alpha=P(X>1\mid\theta=1)=0$ · support [0, 1]
- **E3** $\beta=P(X\le1\mid\theta=2)=\tfrac12<1$ · uniform on [0, 2]

**Answer.** Reject iff X > 1: alpha = 0, beta = 1/2.

### #13 HW5 P4

paths:: 8.2.e · steps:: 3 · tier:: A · score:: 11.6
- [ ] solved  [prep:: ]

**Asks.** Chips of 3 colors; H0: equal numbers of each. Draw 3 with replacement; reject iff at least two match. Find the level.

**Given.**
- 3 draws with replacement; under H0 each color has probability 1/3; reject iff at least two the same color

**Cues.**
- "significance level" → P(reject given H0)
- "at least two the same" → complement is "all three different", easier to count

**Cue system.** discrete outcome space + counting => level = 1 - P(all different)

**Paths.** `8.2.e` Power, level and cutoff of a given test: level by counting outcomes

**Equation chain.**
- **E0** $\alpha=P(\text{reject}\mid H_0)=1-P(\text{all different}\mid H_0)$ · complement
- **E1** $P(\text{all different})=\frac{3\cdot2\cdot1}{3^3}=\frac{6}{27}$ · ordered outcomes
- **E2** $\alpha=1-\frac{6}{27}=\frac{21}{27}=\frac79\approx0.778$ · level

**Answer.** 7/9, about 0.778 (a very poor test).

### #14 Disc7 P4

paths:: 7.1.b, 5.2.ii · steps:: 4 · tier:: A · score:: 9.8
- [ ] solved  [prep:: ]

**Asks.** Uniform[0, theta], Y = max. Show (n+1)Y/n is unbiased for theta.

**Given.**
- X_1..X_n iid Uniform[0, theta]; Y = max X_i

**Cues.**
- "show ... unbiased" → compute E of the estimator
- max of uniforms → pdf of the max, n y^{n-1}/theta^n

**Cue system.** biased MLE (the max) + its known mean => rescale by the reciprocal of the bias factor

**Paths.** `7.1.b` Unbiasedness: rescale a biased estimator; `5.2.ii` Distribution of the maximum: mean and variance

**Equation chain.**
- **E0** $E\left[\tfrac{n+1}{n}Y\right]=\theta\ ?$ · template 7.1
- **E1** $f_Y(y)=\frac{ny^{n-1}}{\theta^n},\ 0\le y\le\theta$ · max pdf
- **E2** $E[Y]=\int_0^\theta y\frac{ny^{n-1}}{\theta^n}dy=\frac{n}{n+1}\theta$ · mean of the max
- **E3** $E\left[\tfrac{n+1}{n}Y\right]=\tfrac{n+1}{n}\cdot\tfrac{n}{n+1}\theta=\theta$ · linearity

**Answer.** Shown: E[(n+1)Y/n] = theta.

### #15 HW3 P3

paths:: 5.3.d, 1.3.b · steps:: 4 · tier:: C · score:: 9.3
- [ ] solved  [prep:: ]

**Asks.** If X ~ chi-square_m, X^{1/2} has the chi distribution. Find its mean.

**Given.**
- X ~ chi-square_m with pdf x^{m/2-1}e^{-x/2}/(2^{m/2}Gamma(m/2))

**Cues.**
- E of a power of a gamma-type variable → gamma integral

**Cue system.** integrand is an unnormalized gamma density => use int x^{a-1}e^{-x/2} dx = Gamma(a) 2^a

**Paths.** `5.3.d` Build or use a chi-square variable: moments, mode, or related (mean m, var 2m, chi mean); `1.3.b` Expectation and variance algebra: a moment by integrating x^k f(x)

**Equation chain.**
- **E0** $E[X^{1/2}]=\int_0^\infty x^{1/2}f(x)\,dx$ · template 1.3.b
- **E1** $=\frac{1}{2^{m/2}\Gamma(m/2)}\int_0^\infty x^{\frac{m+1}{2}-1}e^{-x/2}dx$ · combine powers
- **E2** $\int_0^\infty x^{a-1}e^{-x/2}dx=\Gamma(a)2^a,\ a=\tfrac{m+1}{2}$ · gamma integral
- **E3** $E[X^{1/2}]=\frac{\sqrt2\,\Gamma(\frac{m+1}{2})}{\Gamma(\frac m2)}$ · divide

**Answer.** sqrt(2) Gamma((m+1)/2) / Gamma(m/2). Check m = 1: sqrt(2/pi) = E|Z|.

### #16 Fair Coin Eight Heads Check

paths:: 8.3.a, 1.2.a · steps:: 3 · tier:: A · score:: 9.1
- [ ] solved [[Fair Coin Eight Heads Check]] [prep:: ]

**Asks.** 10 tosses, 8 heads. P(X >= 8) under p = 0.5, and what it says about p = 0.5.

**Given.**
- n = 10, x = 8; null p = 0.5

**Cues.**
- "is this surprising" with a count → exact binomial upper tail = p-value

**Cue system.** discrete count + fully specified null => sum the tail of Binomial(10, 0.5)

**Paths.** `8.3.a` p-value: exact tail (binomial); `1.2.a` Exact probability from a named distribution: Binomial pmf or tail sum

**Equation chain.**
- **E0** $p=P(X\ge8\mid p=0.5)$ · template 8.3
- **E1** $=\frac{\binom{10}{8}+\binom{10}{9}+\binom{10}{10}}{2^{10}}=\frac{45+10+1}{1024}$ · tail sum
- **E2** $=\frac{56}{1024}\approx0.0547$ · value

**Answer.** 0.0547: not below 0.05, so 8 heads is not strong evidence against a fair coin (one-sided).

### #17 Pesticide Residue Bayes t Test

paths:: 9.1.c, 8.6.b.ii · steps:: 4 · tier:: A · score:: 9.1
- [ ] solved [[Pesticide Residue Bayes t Test]] [prep:: ]

**Asks.** Celery data n = 77, xbar = 50.23, s_n^2 = 34106; H0: mu >= 55 vs mu < 55, improper prior. Posterior P(H0).

**Given.**
- n = 77, xbar = 50.23, sum of squares 34106; u = sqrt(77)(55 - 50.23)/sqrt(34106/76) = 1.974

**Cues.**
- "improper prior" + normal mean → the posterior of mu is a shifted, scaled t_{n-1}
- "posterior probability that H0 is true" → Bayes test quantity P(H0 given x)

**Cue system.** improper prior + one-sided H0 => P(H0 given x) equals the one-sided t-test p-value

**Paths.** `9.1.c` Bayes test with costs: improper prior: same as the t test; `8.6.b.ii` One-sample t test: lower: H1 mu < mu0; p-value (bracket)

**Equation chain.**
- **E0** $\text{reject }H_0\iff P(H_0\mid x)\le\frac{w_1}{w_0+w_1}$ · template 9.1
- **E1** $\frac{\sqrt n(\mu-\bar x)}{\sqrt{s_n^2/(n-1)}}\Big|x\sim t_{76}$ · improper-prior posterior
- **E2** $P(\mu\ge55\mid x)=1-T_{76}(1.974)$ · standardize 55
- **E3** $=0.026$ · t table

**Answer.** P(H0 given x) = 0.026: the same number as the frequentist one-sided p-value.

### #18 HW3 P4

paths:: 5.3.e, 5.1.d, 1.2.b · steps:: 4 · tier:: C · score:: 8.8
- [ ] solved  [prep:: ]

**Asks.** X ~ chi-square_200. Why can the CLT approximate P(160 < X < 240)? Find it.

**Given.**
- m = 200

**Cues.**
- chi-square with huge df → a sum of 200 iid chi-square_1 pieces, so the CLT applies
- need mean and SD → m and sqrt(2m)

**Cue system.** large-df chi-square + CLT => normal with mean 200, sd 20, then standardize the endpoints

**Paths.** `5.3.e` Build or use a chi-square variable: CLT approximation for large df; `5.1.d` Distribution of a mean or a sum: CLT approximation; `1.2.b` Exact probability from a named distribution: Normal via standardizing and the Phi table

**Equation chain.**
- **E0** $X\overset d=\sum_{i=1}^{200}Z_i^2\approx N(m,2m)$ · template 5.3.e
- **E1** $E X=200,\ \operatorname{Var}X=400,\ \text{SD}=20$ · moments
- **E2** $\frac{160-200}{20}=-2,\ \frac{240-200}{20}=2$ · standardize
- **E3** $P\approx2\Phi(2)-1=0.954$ · table

**Answer.** About 0.954 (exact 0.955).

### #19 Disc9 P1

paths:: 8.6.a.i, 8.6.c.i · steps:: 5 · tier:: A · score:: 8.6
- [ ] solved  [prep:: ]

**Asks.** n = 9, xbar = 22, sum (x - xbar)^2 = 72. Test (a) H0: mu <= 20 vs mu > 20 and (b) H0: mu = 20 vs mu != 20, at 0.05.

**Given.**
- n = 9, xbar = 22, SS = 72; mu0 = 20; alpha0 = 0.05

**Cues.**
- sigma unknown, raw summaries → one-sample t, 8 df
- (a) one-sided upper, (b) two-sided → two cutoffs

**Cue system.** same U against t_{8,0.95} and t_{8,0.975}

**Paths.** `8.6.a.i` One-sample t test: upper: H1 mu > mu0; decide by critical value; `8.6.c.i` One-sample t test: two-sided; decide by critical value

**Equation chain.**
- **E0** $U=\frac{\sqrt n(\bar X-\mu_0)}{S}\sim t_8$ · template 8.6
- **E1** $S^2=\frac{72}{8}=9,\ S=3$ · divide by n - 1
- **E2** $U=\frac{3(22-20)}{3}=2$ · plug in
- **E3** $\text{(a) }2\ge t_{8,0.95}=1.860\Rightarrow\text{reject}$ · upper tail
- **E4** $\text{(b) }|2|<t_{8,0.975}=2.306\Rightarrow\text{do not reject}$ · two tails

**Answer.** (a) Reject. (b) Do not reject.

### #20 Disc9 P2

paths:: 8.6.c.i · steps:: 5 · tier:: A · score:: 8.6
- [ ] solved  [prep:: ]

**Asks.** n = 8, sum x = 11.2, sum x^2 = 43.7. H0: mu = 0 vs mu != 0 at 0.10.

**Given.**
- n = 8, sum x_i = 11.2, sum x_i^2 = 43.7; alpha0 = 0.10

**Cues.**
- sums instead of xbar and s → shortcut SS = sum x^2 - n xbar^2
- two-sided at 0.10 → t_{7,0.95}

**Cue system.** raw sums => xbar and S, then the two-sided one-sample t

**Paths.** `8.6.c.i` One-sample t test: two-sided; decide by critical value

**Equation chain.**
- **E0** $U=\frac{\sqrt n(\bar X-0)}{S}\sim t_7$ · template 8.6
- **E1** $\bar x=1.4,\ SS=43.7-8(1.4)^2=28.02$ · shortcut formula
- **E2** $S=\sqrt{28.02/7}=2.0007$ · divide by n - 1
- **E3** $U=\frac{\sqrt8(1.4)}{2.0007}=1.979$ · plug in
- **E4** $|1.979|>t_{7,0.95}=1.895\Rightarrow\text{reject}$ · alpha/2 = 0.05 each tail

**Answer.** U = 1.98 > 1.895: reject H0 at 0.10.

### #21 Egyptian Skulls Two-Sided t Test

paths:: 8.6.c.i · steps:: 3 · tier:: A · score:: 8.6
- [ ] solved [[Egyptian Skulls Two-Sided t Test]] [prep:: ]

**Asks.** n = 30, xbar = 131.37, sigma-hat = 5.129 (with n - 1). H0: mu = 140, two-sided, alpha0 = 0.05.

**Given.**
- n = 30, xbar = 131.37, s = 5.129; t_{29, 0.975} = 2.045

**Cues.**
- two-sided "= 140" → |U| against 2.045
- sigma not known → t with 29 df

**Cue system.** one sample + unknown sigma + equality => two-sided t

**Paths.** `8.6.c.i` One-sample t test: two-sided; decide by critical value

**Equation chain.**
- **E0** $U=\frac{\sqrt n(\bar X-\mu_0)}{S}\sim t_{29}$ · template 8.6
- **E1** $U=\frac{\sqrt{30}(131.37-140)}{5.129}=-9.216$ · plug in
- **E2** $|{-9.216}|>2.045\Rightarrow\text{reject}$ · decide

**Answer.** U = -9.22: reject H0 decisively.

### #22 HW5 P3

paths:: 8.1.b, 8.6.b.i · steps:: 5 · tier:: A · score:: 8.6
- [ ] solved  [prep:: ]

**Asks.** Toy Yoda claims at least 20 mpg on average. 9 fill-ups: 15.6, 18.6, 18.3, 20.1, 21.5, 18.4, 19.1, 20.4, 19.0. Test at 0.05; state assumptions.

**Given.**
- n = 9 raw values; claim mu >= 20; alpha0 = 0.05

**Cues.**
- "claims at least 20" → the claim holds the equality: H0: mu >= 20, H1: mu < 20
- raw data, no sigma → t with 8 df, lower tail
- "list any assumptions" → iid normal mileages

**Cue system.** one-sided claim + one normal sample + unknown sigma => lower-tailed one-sample t

**Paths.** `8.1.b` Set up H0 and H1: "at least / at most" claim: one-sided, equality in H0; `8.6.b.i` One-sample t test: lower: H1 mu < mu0; decide by critical value

**Equation chain.**
- **E0** $U=\frac{\sqrt n(\bar X-\mu_0)}{S}\sim t_8\ \text{at }\mu_0=20$ · template 8.6
- **E1** $H_0:\mu\ge20,\ H_1:\mu<20$ · claim with equality to H0
- **E2** $\bar x=19.0,\ SS=22.0,\ S=\sqrt{22/8}=1.658$ · summaries
- **E3** $U=\frac{3(19.0-20)}{1.658}=-1.809$ · plug in
- **E4** $-1.809>t_{8,0.05}=-1.860\Rightarrow\text{do not reject}$ · lower cutoff

**Answer.** U = -1.81, cutoff -1.86: do not reject; not enough evidence against the claim (close call). Assumes iid normal mileages.

**Other routes.**
- p-value bracket: P(t_8 <= -1.809) is between 0.05 and 0.10 (`8.6.b.ii`)

### #23 Nursing Homes t Test

paths:: 8.6.b.i · steps:: 3 · tier:: A · score:: 8.6
- [ ] solved [[Nursing Homes t Test]] [prep:: ]

**Asks.** n = 18, xbar = 182.17, sigma-hat = 72.22 (MLE, divide by n). H0: mu >= 200 vs mu < 200 at 0.1.

**Given.**
- n = 18, xbar = 182.17, sigma-hat = 72.22 (divide by n); t_{17, 0.1} = -1.333

**Cues.**
- MLE sigma-hat (divide by n) → use sqrt(n-1) in U
- "mu >= 200" in H0 → lower-tailed

**Cue system.** one sample + unknown sigma + one-sided => lower-tailed t, DeGroot form

**Paths.** `8.6.b.i` One-sample t test: lower: H1 mu < mu0; decide by critical value

**Equation chain.**
- **E0** $U=\frac{\sqrt{n-1}(\bar X-\mu_0)}{\hat\sigma}\sim t_{n-1}$ · template 8.6, MLE sigma-hat form
- **E1** $U=\frac{\sqrt{17}(182.17-200)}{72.22}=-1.018$ · plug in
- **E2** $-1.018>-1.333\Rightarrow\text{do not reject}$ · decide

**Answer.** U = -1.02: do not reject H0.

### #24 Disc7 P1

paths:: 7.1.a, 1.3.a · steps:: 2 · tier:: A · score:: 8.2
- [ ] solved  [prep:: ]

**Asks.** Show the sample moment (1/n) sum X_i^k is unbiased for E(X^k).

**Given.**
- iid sample, finite moments

**Cues.**
- "show ... unbiased" → expectation by linearity

**Cue system.** average of iid copies => its mean is the common mean

**Paths.** `7.1.a` Unbiasedness: check or prove E[delta]=theta; `1.3.a` Expectation and variance algebra: linear combination of independent variables

**Equation chain.**
- **E0** $E\left[\tfrac1n\sum X_i^k\right]=E[X^k]\ ?$ · template 7.1
- **E1** $=\tfrac1n\sum E[X_i^k]=\tfrac1n\cdot nE[X^k]=E[X^k]$ · linearity, identical distribution

**Answer.** Shown, for every k.

### #25 Disc7 P2

paths:: 7.1.c, 1.3.a · steps:: 4 · tier:: A · score:: 8.2
- [ ] solved  [prep:: ]

**Asks.** Find an unbiased estimator of [E(X)]^2.

**Given.**
- iid sample, finite moments; mu = E X

**Cues.**
- "unbiased estimator for" a function of mu → Xbar^2 is biased, so correct it
- E[Xbar^2] = Var(Xbar) + mu^2 → subtract an unbiased estimate of sigma^2/n

**Cue system.** biased plug-in + known bias => subtract S^2/n

**Paths.** `7.1.c` Unbiasedness: build an unbiased estimator of g(theta); `1.3.a` Expectation and variance algebra: linear combination of independent variables

**Equation chain.**
- **E0** $\operatorname{Bias}=E[\delta]-\mu^2$ · template 7.1
- **E1** $E[\bar X^2]=\operatorname{Var}\bar X+\mu^2=\frac{\sigma^2}{n}+\mu^2$ · biased by sigma^2/n
- **E2** $E[S^2]=\sigma^2\Rightarrow E\left[\bar X^2-\tfrac{S^2}{n}\right]=\mu^2$ · correct the bias
- **E3** $\bar X^2-\frac{S^2}{n}=\frac{(\sum X_i)^2-\sum X_i^2}{n(n-1)}=\frac{1}{n(n-1)}\sum_{i\ne j}X_iX_j$ · same estimator

**Answer.** Xbar^2 - S^2/n, equivalently the average of X_i X_j over pairs i != j (needs n >= 2).

### #26 Poisson Combined Unbiased Estimator

paths:: 7.1.d · steps:: 1 · tier:: A · score:: 8.2
- [ ] solved [[Poisson Combined Unbiased Estimator]] [prep:: ]

**Asks.** For a Poisson sample, Xbar and sigma-hat_1^2 are both unbiased for theta. Build a family of unbiased estimators.

**Given.**
- Poisson: mean = variance = theta; two unbiased estimators

**Cues.**
- "family of unbiased estimators" → convex or linear combination

**Cue system.** two unbiased estimators of the same theta => any alpha T1 + (1 - alpha) T2 is unbiased

**Paths.** `7.1.d` Unbiasedness: linear combination of unbiased estimators

**Equation chain.**
- **E0** $E[\alpha T_1+(1-\alpha)T_2]=\alpha\theta+(1-\alpha)\theta=\theta$ · template 7.1.d

**Answer.** alpha Xbar + (1 - alpha) sigma-hat_1^2 is unbiased for every constant alpha.

**Other routes.**
- Choose alpha by minimum variance next (`7.2.c`)

### #27 Blood Types Likelihood Ratio Test

paths:: 8.12, 8.10.a.ii · steps:: 2 · tier:: A · score:: 7.9
- [ ] solved [[Blood Types Likelihood Ratio Test]] [prep:: ]

**Asks.** Blood-type data: -2 log Lambda = 20.16 on 3 df. Compare with the chi-square test p-value.

**Given.**
- -2 log Lambda = 20.16; df 3; chi-square test p = 1.42e-4

**Cues.**
- "-2 log Lambda" → large-sample LRT, chi-square with df = number of free parameters

**Cue system.** LRT statistic => p = P(chi-square_3 >= 20.16)

**Paths.** `8.12` Likelihood ratio test for multinomial proportions (Tier D); `8.10.a.ii` Chi-square goodness of fit: given probabilities; p-value

**Equation chain.**
- **E0** $-2\log\Lambda\approx\chi^2_{3}\ \text{under }H_0$ · large-sample LRT
- **E1** $p=P(\chi^2_3\ge20.16)=1.57\times10^{-4}$ · table or software

**Answer.** LRT p = 1.57e-4 vs chi-square p = 1.42e-4: nearly identical.

### #28 HW5 P2

paths:: 8.4.a.iii, 1.2.a · steps:: 5 · tier:: A · score:: 7.8
- [ ] solved  [prep:: ]

**Asks.** X = heads in 3 flips. H0: p = 1/2 vs H1: p = 3/4. Find the test minimizing alpha + beta; decide for every X.

**Given.**
- X ~ Binomial(3, p); two simple hypotheses

**Cues.**
- "minimizes the sum of type I and II error" → reject iff f1/f0 > 1 (a = b = 1)
- X takes only 0..3 → compute the ratio at each value

**Cue system.** simple vs simple + equal costs => likelihood ratio against 1, value by value

**Paths.** `8.4.a.iii` Simple vs simple tests: minimize a alpha + b beta: reject iff f1/f0 > a/b; Bernoulli or binomial (discrete); `1.2.a` Exact probability from a named distribution: Binomial pmf or tail sum

**Equation chain.**
- **E0** $\text{reject }H_0\iff\frac{f_1(x)}{f_0(x)}>\frac ab=1$ · template 8.4.a
- **E1** $\frac{f_1(x)}{f_0(x)}=\frac{\binom3x(3/4)^x(1/4)^{3-x}}{\binom3x(1/2)^3}=\frac{3^x}{8}$ · simplify
- **E2** $x=0:\tfrac18,\ x=1:\tfrac38,\ x=2:\tfrac98,\ x=3:\tfrac{27}8$ · evaluate
- **E3** $\text{reject iff }X\in\{2,3\}$ · ratio > 1
- **E4** $\alpha=P(X\ge2\mid\tfrac12)=\tfrac48=0.5,\ \beta=P(X\le1\mid\tfrac34)=\tfrac{10}{64}=0.156$ · errors

**Answer.** Reject for X = 2 or 3, accept for X = 0 or 1; alpha + beta = 0.656.

### #29 Ball Bearings Normal Fit

paths:: 8.10.b.ii · steps:: 4 · tier:: A · score:: 7.8
- [ ] solved [[Ball Bearings Normal Fit]] [prep:: ]

**Asks.** 23 log-lifetimes vs N(3.912, 0.25), 4 equal-probability bins, counts (3, 4, 8, 8). Q and p-value.

**Given.**
- n = 23, k = 4 equal-probability bins, observed 3, 4, 8, 8

**Cues.**
- continuous data + "fit a normal" → bin, then chi-square goodness of fit
- equal-probability bins → every E_i = n/4

**Cue system.** binned continuous data + fully specified null => Q with k - 1 = 3 df

**Paths.** `8.10.b.ii` Chi-square goodness of fit: binned continuous data; p-value

**Equation chain.**
- **E0** $Q=\sum\frac{(N_i-E_i)^2}{E_i}\sim\chi^2_{k-1}$ · template 8.10
- **E1** $E_i=23/4=5.75$ · equal-probability bins
- **E2** $Q=\frac{2.75^2+1.75^2+2.25^2+2.25^2}{5.75}=\frac{20.75}{5.75}=3.609$ · plug in
- **E3** $p=P(\chi^2_3\ge3.609)=0.307$ · table bracket 0.25 to 0.5

**Answer.** Q = 3.61, p = 0.307: no evidence against normality.

### #30 Blood Types Chi-Square Test

paths:: 8.10.a.ii · steps:: 3 · tier:: A · score:: 7.8
- [ ] solved [[Blood Types Chi-Square Test]] [prep:: ]

**Asks.** Counts (2162, 738, 228, 2876) vs expected (2001.3, 750.5, 250.2, 3002.0), n = 6004, k = 4. Q and p.

**Given.**
- observed and expected counts; k = 4

**Cues.**
- counts vs claimed probabilities → goodness of fit, 3 df

**Cue system.** plug in Q, read the chi-square_3 tail

**Paths.** `8.10.a.ii` Chi-square goodness of fit: given probabilities; p-value

**Equation chain.**
- **E0** $Q=\sum\frac{(N_i-E_i)^2}{E_i}\sim\chi^2_3$ · template 8.10
- **E1** $Q=\frac{160.7^2}{2001.3}+\frac{12.5^2}{750.5}+\frac{22.2^2}{250.2}+\frac{126^2}{3002}=20.37$ · plug in
- **E2** $p=1-F_{\chi^2_3}(20.37)=1.42\times10^{-4}$ · tail

**Answer.** Q = 20.37, p = 0.000142: reject.

### #31 Montana Outlook Poll

paths:: 8.10.a.i · steps:: 4 · tier:: A · score:: 7.8
- [ ] solved [[Montana Outlook Poll]] [prep:: ]

**Asks.** 189 people split 58 / 64 / 67 over three answers. Test H0: each probability 1/3 at 0.05.

**Given.**
- n = 189, counts 58, 64, 67; p_i = 1/3

**Cues.**
- three categories vs equal probabilities → goodness of fit, 2 df

**Cue system.** E_i = 63 each, Q against chi-square_{2, 0.95} = 5.991

**Paths.** `8.10.a.i` Chi-square goodness of fit: given probabilities; decide

**Equation chain.**
- **E0** $Q=\sum\frac{(N_i-E_i)^2}{E_i}\sim\chi^2_2$ · template 8.10
- **E1** $E_i=189/3=63$ · expected
- **E2** $Q=\frac{25+1+16}{63}=0.667$ · plug in
- **E3** $0.667<\chi^2_{2,0.95}=5.991\Rightarrow\text{do not reject}$ · decide

**Answer.** Q = 0.667: do not reject (p about 0.72).

### #32 Testing a Proportion via Chi-Square

paths:: 8.10.c.ii · steps:: 4 · tier:: A · score:: 7.8
- [ ] solved [[Testing a Proportion via Chi-Square]] [prep:: ]

**Asks.** H0: p = 0.1, n = 100, 16 defectives. Q and p-value with chi-square_1.

**Given.**
- n = 100, 16 defective, p0 = 0.1

**Cues.**
- one proportion = two categories → chi-square with 1 df (equals z squared)

**Cue system.** two-cell goodness of fit

**Paths.** `8.10.c.ii` Chi-square goodness of fit: two categories (a proportion test); p-value

**Equation chain.**
- **E0** $Q=\sum_{i=1}^2\frac{(N_i-E_i)^2}{E_i}\sim\chi^2_1$ · template 8.10
- **E1** $E=(10,90),\ N=(16,84)$ · expected and observed
- **E2** $Q=\frac{36}{10}+\frac{36}{90}=4$ · plug in
- **E3** $p=P(\chi^2_1\ge4)=P(|Z|\ge2)=0.0455$ · same as the two-sided z test

**Answer.** Q = 4, p = 0.0455.

**Other routes.**
- z = (16 - 10)/sqrt(100(0.1)(0.9)) = 2, two-sided (`8.5.c.ii`)

### #33 Comparing Copper Ores Two-Sided t Test

paths:: 8.8.c.ii · steps:: 3 · tier:: A · score:: 7.6
- [ ] solved [[Comparing Copper Ores Two-Sided t Test]] [prep:: ]

**Asks.** m = 8, n = 10, observed U = 3.442 on 16 df. H0: mu1 = mu2: decision and smallest level that rejects.

**Given.**
- U = 3.442, df 16; t_{16, 0.995} = 2.921

**Cues.**
- two independent groups + equal variances → pooled two-sample t, m + n - 2 df
- "smallest level" → p-value bracket

**Cue system.** two-sided pooled t, compare |U| with the column quantiles

**Paths.** `8.8.c.ii` Two-sample t test, equal variances: two-sided; p-value

**Equation chain.**
- **E0** $U\sim t_{m+n-2}=t_{16}\ \text{under }H_0$ · template 8.8
- **E1** $|3.442|>t_{16,0.995}=2.921$ · 0.5% in each tail
- **E2** $p=2P(t_{16}\ge3.442)<0.01$ · bracket

**Answer.** Reject; rejected at every level alpha0 >= 0.01 (p about 0.003).

### #34 Disc9 P3

paths:: 8.1.b, 8.8.b.i · steps:: 4 · tier:: A · score:: 7.6
- [ ] solved  [prep:: ]

**Asks.** Drug A (8 patients) and drug B (6 patients), common variance. H0: mu_A >= mu_B vs H1: mu_B > mu_A at 0.10.

**Given.**
- A: 1.23, 1.42, 1.41, 1.62, 1.55, 1.51, 1.60, 1.76; B: 1.76, 1.41, 1.87, 1.49, 1.67, 1.81

**Cues.**
- two separate groups + "common unknown variance" → pooled two-sample t, 12 df
- H1: B larger → with U built from A - B, reject for U very negative

**Cue system.** pooled t, lower tail on A - B

**Paths.** `8.1.b` Set up H0 and H1: "at least / at most" claim: one-sided, equality in H0; `8.8.b.i` Two-sample t test, equal variances: lower; decide

**Equation chain.**
- **E0** $U=\frac{\sqrt{m+n-2}(\bar X_A-\bar X_B)}{\sqrt{\frac1m+\frac1n}\sqrt{SS_A+SS_B}}\sim t_{12}$ · template 8.8
- **E1** $\bar x_A=1.5125,\ \bar x_B=1.6683,\ SS_A=0.1808,\ SS_B=0.1677$ · summaries
- **E2** $U=\frac{\sqrt{12}(-0.1558)}{\sqrt{0.2917}\sqrt{0.3484}}=-1.693$ · plug in
- **E3** $-1.693\le-t_{12,0.90}=-1.356\Rightarrow\text{reject}$ · lower tail, 0.10

**Answer.** U = -1.69 < -1.356: reject; B's mean concentration is higher.

### #35 HW5 P5

paths:: 8.8.c.i · steps:: 3 · tier:: A · score:: 7.6
- [ ] solved  [prep:: ]

**Asks.** Same drug A / B data. H0: mu_A = mu_B vs H1: mu_A != mu_B at 0.10.

**Given.**
- same data as Disc9 P3; alpha0 = 0.10, two-sided

**Cues.**
- "different" → two-sided

**Cue system.** same U as Disc9 P3, now against t_{12, 0.95}

**Paths.** `8.8.c.i` Two-sample t test, equal variances: two-sided; decide

**Equation chain.**
- **E0** $U\sim t_{12}\ \text{under }H_0$ · template 8.8
- **E1** $U=-1.693\ \text{(as in Disc9 P3)}$ · same summaries
- **E2** $|{-1.693}|<t_{12,0.95}=1.782\Rightarrow\text{do not reject}$ · 0.05 in each tail

**Answer.** Do not reject at 0.10. Note the one-sided version (Disc9 P3) does reject.

### #36 Rain from Seeded Clouds Two-Sample t Test

paths:: 8.8.a.i · steps:: 3 · tier:: A · score:: 7.6
- [ ] solved [[Rain from Seeded Clouds Two-Sample t Test]] [prep:: ]

**Asks.** Seeded vs unseeded, m = n = 26, xbar = 5.13, ybar = 3.99, S_X^2 = 63.96, S_Y^2 = 67.39 (sums of squares). H0: mu1 <= mu2 at 0.01.

**Given.**
- m = n = 26; sums of squares 63.96 and 67.39; t_{50, 0.99} = 2.403

**Cues.**
- two groups + equal variances → pooled t, 50 df
- H1: seeded higher → upper tail

**Cue system.** pooled t, upper tail

**Paths.** `8.8.a.i` Two-sample t test, equal variances: upper; decide

**Equation chain.**
- **E0** $U=\frac{\sqrt{m+n-2}(\bar X-\bar Y)}{\sqrt{\frac1m+\frac1n}\sqrt{S_X^2+S_Y^2}}\sim t_{50}$ · template 8.8
- **E1** $U=\frac{\sqrt{50}(1.14)}{\sqrt{2/26}\sqrt{131.35}}=2.536$ · plug in with the rounded means (DeGroot gets 2.544 from unrounded data)
- **E2** $2.536>2.403\Rightarrow\text{reject}$ · decide

**Answer.** U = 2.54: reject H0.

### #37 Roman Pottery One-Sided t Test

paths:: 8.8.b.ii · steps:: 2 · tier:: A · score:: 7.6
- [ ] solved [[Roman Pottery One-Sided t Test]] [prep:: ]

**Asks.** Llanederyn (m = 14) vs Ashley Rails (n = 5): U = -6.302, 17 df. H0: mu1 >= mu2. Decision and smallest rejecting level.

**Given.**
- U = -6.302; t_{17, 0.995} = 2.898

**Cues.**
- H0: mu1 >= mu2 → lower tail
- "smallest level" → p-value bracket

**Cue system.** pooled t, lower tail, compare with the most extreme column

**Paths.** `8.8.b.ii` Two-sample t test, equal variances: lower; p-value

**Equation chain.**
- **E0** $U\sim t_{17}\ \text{under }\mu_1=\mu_2$ · template 8.8
- **E1** $-6.302<-2.898=t_{17,0.005}$ · beyond the 0.005 quantile

**Answer.** Reject at every alpha0 >= 0.005 (p far below 0.005).

### #38 Disc4 P4

paths:: 4.1.a, 5.1.c, 5.8.a · steps:: 5 · tier:: C · score:: 7.5
- [ ] solved  [prep:: ]

**Asks.** X_1..X_n iid Exponential(lambda). CDF of the sampling distribution of the MLE of lambda.

**Given.**
- Exponential with rate lambda

**Cues.**
- "sampling distribution of the MLE" → first find the MLE, then its distribution
- sum of exponentials → Gamma(n, lambda)

**Cue system.** MLE = n/T with T gamma + a decreasing transform => flip the inequality

**Paths.** `4.1.a` Calculus MLE: one parameter; `5.1.c` Distribution of a mean or a sum: gamma sum of exponentials; `5.8.a` Distribution of a transformed estimator or pivot ratio: CDF of the transformed estimator via the Gamma cdf

**Equation chain.**
- **E0** $\hat\lambda=\arg\max\ell,\ \ell=n\log\lambda-\lambda\sum x_i$ · template 4.1
- **E1** $\ell^\prime=\frac n\lambda-\sum x_i=0\Rightarrow\hat\lambda=\frac{n}{T},\ T=\sum X_i$ · MLE
- **E2** $T\sim\text{Gamma}(n,\lambda)$ · sum of exponentials
- **E3** $P(\hat\lambda\le t)=P(T\ge n/t)$ · n/T decreases in T
- **E4** $F(t)=\int_{n/t}^\infty\frac{\lambda^n}{\Gamma(n)}y^{n-1}e^{-\lambda y}dy=\sum_{k=0}^{n-1}e^{-n\lambda/t}\frac{(n\lambda/t)^k}{k!}$ · gamma tail = Poisson sum

**Answer.** F(t) = P(Gamma(n, lambda) >= n/t) for t > 0, and 0 for t <= 0.

### #39 Electronic Components Bias and MSE Comparison

paths:: 7.2.b, 7.2.a, 7.1.a · steps:: 4 · tier:: A · score:: 7.5
- [ ] solved [[Electronic Components Bias and MSE Comparison]] [prep:: ]

**Asks.** Failure rate theta: MLE 3/T (mean 3 theta/2, var 9 theta^2/4), unbiased 2/T, and 1/T (var = bias^2 = theta^2/4). Rank by MSE.

**Given.**
- moments of each estimator as above

**Cues.**
- "which estimator is better" → MSE = Var + Bias^2

**Cue system.** three estimators with known moments => compute each MSE and compare

**Paths.** `7.2.b` Mean squared error: compare estimators; `7.2.a` Mean squared error: compute; `7.1.a` Unbiasedness: check or prove E[delta]=theta

**Equation chain.**
- **E0** $\operatorname{MSE}=\operatorname{Var}+\operatorname{Bias}^2$ · template 7.2
- **E1** $\operatorname{MSE}(3/T)=\tfrac94\theta^2+(\tfrac12\theta)^2=\tfrac52\theta^2$ · MLE
- **E2** $\operatorname{MSE}(2/T)=\theta^2+0=\theta^2$ · unbiased
- **E3** $\operatorname{MSE}(1/T)=\tfrac14\theta^2+\tfrac14\theta^2=\tfrac12\theta^2$ · biased

**Answer.** 1/T is best (theta^2/2), then 2/T (theta^2), then the MLE (5 theta^2/2): biased can beat unbiased.

### #40 Disc1 P5

paths:: 2.2.f, 1.3.b · steps:: 4 · tier:: C · score:: 7.4
- [ ] solved  [prep:: ]

**Asks.** Prior pi(p) = 2(1 - p) on [0, 1]. Prior mean and variance.

**Given.**
- pi(p) = 2(1 - p), 0 <= p <= 1

**Cues.**
- prior given as a pdf → moments by integration

**Cue system.** E p and E p^2 by polynomial integrals, then Var = E p^2 - (E p)^2

**Paths.** `2.2.f` Build or judge a prior: prior mean or variance by integration; `1.3.b` Expectation and variance algebra: a moment by integrating x^k f(x)

**Equation chain.**
- **E0** $E[p^k]=\int_0^1p^k\,2(1-p)\,dp$ · template 1.3.b
- **E1** $E[p]=2\left(\tfrac12-\tfrac13\right)=\tfrac13$ · k = 1
- **E2** $E[p^2]=2\left(\tfrac13-\tfrac14\right)=\tfrac16$ · k = 2
- **E3** $\operatorname{Var}=\tfrac16-\tfrac19=\tfrac1{18}$ · subtract

**Answer.** Mean 1/3, variance 1/18 (it is Beta(1, 2)).

### #41 Disc5 P4

paths:: 5.4.b.i, 5.3.c · steps:: 3 · tier:: C · score:: 7.2
- [ ] solved  [prep:: ]

**Asks.** Normal sample. Show sigma-hat^2 (divide by n) is Gamma((n-1)/2, n/(2 sigma^2)).

**Given.**
- X_1..X_n iid N(mu, sigma^2); sigma-hat^2 = (1/n) sum (X_i - Xbar)^2

**Cues.**
- "show ... has the gamma distribution" for a variance estimate → it is a constant times a chi-square

**Cue system.** chi-square fact for the estimator + scaling rule cX ~ Gamma(m/2, 1/(2c))

**Paths.** `5.4.b.i` Variance estimator to chi-square: mu estimated by Xbar (n-1 df); the distribution; `5.3.c` Build or use a chi-square variable: chi-square to Gamma: cX ~ Gamma(m/2, 1/(2c))

**Equation chain.**
- **E0** $W=\frac{n\hat\sigma^2}{\sigma^2}\sim\chi^2_{n-1}$ · template 5.4.b
- **E1** $\hat\sigma^2=cW,\ c=\frac{\sigma^2}{n}$ · rewrite
- **E2** $cW\sim\text{Gamma}\left(\tfrac{n-1}{2},\tfrac1{2c}\right)=\text{Gamma}\left(\tfrac{n-1}{2},\tfrac{n}{2\sigma^2}\right)$ · scaling rule

**Answer.** Shown.

### #42 HW3 P1

paths:: 5.1.a, 5.3.a · steps:: 4 · tier:: C · score:: 7.2
- [ ] solved  [prep:: ]

**Asks.** Normal sample. Find the distribution of n(Xbar - mu)^2 / sigma^2.

**Given.**
- X_i iid N(mu, sigma^2)

**Cues.**
- a squared, standardized Xbar → Z^2 => chi-square_1

**Cue system.** distribution of Xbar, standardize, square

**Paths.** `5.1.a` Distribution of a mean or a sum: exact normal; `5.3.a` Build or use a chi-square variable: find c and df so cY is chi-square

**Equation chain.**
- **E0** $\sum_{j=1}^m Z_j^2\sim\chi^2_m$ · template 5.3
- **E1** $\bar X\sim N(\mu,\sigma^2/n)$ · 5.1.a
- **E2** $Z=\frac{\sqrt n(\bar X-\mu)}{\sigma}\sim N(0,1)$ · standardize
- **E3** $Z^2=\frac{n(\bar X-\mu)^2}{\sigma^2}\sim\chi^2_1$ · one squared standard normal

**Answer.** chi-square with 1 df.

### #43 Disc8 P5

paths:: 8.4.b.ii, 5.1.c, 5.3.c · steps:: 5 · tier:: A · score:: 7.2
- [ ] solved  [prep:: ]

**Asks.** Exponential(theta) sample, 0 < theta0 < theta1. Most powerful level alpha0 test of H0: theta = theta0 vs H1: theta = theta1.

**Given.**
- two simple hypotheses, theta1 > theta0; level alpha0

**Cues.**
- "most powerful test of level alpha0" + two values → Neyman-Pearson likelihood ratio
- exponential sample → the ratio depends on the data only through T = sum X_i, and T is gamma

**Cue system.** LR in T, decreasing because theta1 > theta0 => reject for SMALL T; size from the Gamma / chi-square null distribution

**Paths.** `8.4.b.ii` Simple vs simple tests: Neyman-Pearson: most powerful at level alpha0; exponential or Poisson sum (gamma); `5.1.c` Distribution of a mean or a sum: gamma sum of exponentials; `5.3.c` Build or use a chi-square variable: chi-square to Gamma: cX ~ Gamma(m/2, 1/(2c))

**Equation chain.**
- **E0** $\text{reject}\iff\frac{f_1(x)}{f_0(x)}>k,\ k\text{ chosen so }\alpha=\alpha_0$ · template 8.4.b
- **E1** $\frac{f_1}{f_0}=\left(\frac{\theta_1}{\theta_0}\right)^ne^{-(\theta_1-\theta_0)T},\ T=\sum X_i$ · ratio
- **E2** $\text{decreasing in }T\Rightarrow\text{reject iff }T\le c$ · theta1 - theta0 > 0
- **E3** $T\sim\text{Gamma}(n,\theta_0)\Rightarrow2\theta_0T\sim\chi^2_{2n}\ \text{under }H_0$ · null distribution
- **E4** $P(2\theta_0T\le2\theta_0c)=\alpha_0\Rightarrow c=\frac{\chi^2_{2n,\alpha_0}}{2\theta_0}$ · size

**Answer.** Reject H0 iff sum X_i <= chi-square_{2n, alpha0} / (2 theta0).

### #44 Crash Test Dummies Paired t Test

paths:: 8.7.a.i · steps:: 3 · tier:: A · score:: 7.1
- [ ] solved [[Crash Test Dummies Paired t Test]] [prep:: ]

**Asks.** Paired log differences: n = 164, dbar = 0.2199, s = 0.5342. H0: mu <= 0 vs mu > 0 at 0.01.

**Given.**
- n = 164 pairs; dbar = 0.2199; s_D = 0.5342; t_{163, 0.99} = 2.35

**Cues.**
- the same car measured at two seats → paired, work with differences
- H1: mu > 0 → upper tail

**Cue system.** paired data => one-sample t on D with n - 1 df

**Paths.** `8.7.a.i` Paired t test: upper; decide

**Equation chain.**
- **E0** $U=\frac{\sqrt n\,\bar D}{S_D}\sim t_{n-1}$ · template 8.7
- **E1** $U=\frac{\sqrt{164}(0.2199)}{0.5342}=5.271$ · plug in
- **E2** $5.271>2.35\Rightarrow\text{reject}$ · decide

**Answer.** U = 5.27: reject H0.

### #45 L7 Ex1.3

paths:: 5.2.i, 5.2.ii · steps:: 3 · tier:: C · score:: 7.0
- [ ] solved  [prep:: ]

**Asks.** Uniform[0, theta]: sampling distribution of thetahat = max X_i and its mean.

**Given.**
- X_i iid Uniform[0, theta]

**Cues.**
- "sampling distribution of the max" → P(max <= t) = product of P(X_i <= t)

**Cue system.** CDF by independence, differentiate, integrate for the mean

**Paths.** `5.2.i` Distribution of the maximum: CDF and pdf; `5.2.ii` Distribution of the maximum: mean and variance

**Equation chain.**
- **E0** $P(\hat\theta\le t)=\prod P(X_i\le t)=(t/\theta)^n$ · template 5.2
- **E1** $f(t)=\frac{nt^{n-1}}{\theta^n},\ 0\le t\le\theta$ · differentiate
- **E2** $E\hat\theta=\int_0^\theta t\frac{nt^{n-1}}{\theta^n}dt=\frac{n}{n+1}\theta$ · mean

**Answer.** F(t) = (t/theta)^n, f(t) = n t^{n-1}/theta^n, mean n theta/(n+1) (biased low).

### #46 Sampling Distribution of the Uniform Upper-Bound MLE

paths:: 5.2.ii · steps:: 3 · tier:: C · score:: 7.0
- [ ] solved [[Sampling Distribution of the Uniform Upper-Bound MLE]] [prep:: ]

**Asks.** Mean and variance of thetahat = max X_i from Uniform(0, theta).

**Given.**
- pdf of the max n t^{n-1}/theta^n

**Cues.**
- "mean and variance" of the max → two power integrals

**Cue system.** E[Y] and E[Y^2] from the max pdf, then Var = E Y^2 - (E Y)^2

**Paths.** `5.2.ii` Distribution of the maximum: mean and variance

**Equation chain.**
- **E0** $f(t)=\frac{nt^{n-1}}{\theta^n}$ · template 5.2
- **E1** $E Y=\frac{n}{n+1}\theta,\ E Y^2=\frac{n}{n+2}\theta^2$ · power integrals
- **E2** $\operatorname{Var}Y=\frac{n\theta^2}{n+2}-\frac{n^2\theta^2}{(n+1)^2}=\frac{n\theta^2}{(n+1)^2(n+2)}$ · subtract

**Answer.** E = n theta/(n+1), Var = n theta^2 / ((n+1)^2 (n+2)).

### #47 MLE of Variance of a Normal Distribution

paths:: 5.4.a.i · steps:: 2 · tier:: C · score:: 6.0
- [ ] solved [[MLE of Variance of a Normal Distribution]] [prep:: ]

**Asks.** Normal, mu known, sigma-hat_0^2 = (1/n) sum (X_i - mu)^2. Distribution of n sigma-hat_0^2 / sigma^2.

**Given.**
- mu known

**Cues.**
- deviations from the TRUE mean → n df

**Cue system.** each (X_i - mu)/sigma is standard normal, square and add

**Paths.** `5.4.a.i` Variance estimator to chi-square: mu known (n df); the distribution

**Equation chain.**
- **E0** $\frac{\sum(X_i-\mu)^2}{\sigma^2}\sim\chi^2_n$ · template 5.4.a
- **E1** $\frac{n\hat\sigma_0^2}{\sigma^2}=\sum Z_i^2,\ Z_i=\frac{X_i-\mu}{\sigma}$ · rewrite

**Answer.** chi-square with n df.

### #48 Coin Tossing, Probability vs Inference

paths:: 1.2.a, 4.1.a · steps:: 3 · tier:: C · score:: 5.8
- [ ] solved [[Coin Tossing, Probability vs Inference]] [prep:: ]

**Asks.** Fair coin: P(6 heads in 10)? Unknown coin, 8 heads in 10: what is unknown, and a natural guess for p?

**Given.**
- n = 10; fair coin for the probability part; 8 heads observed for the inference part

**Cues.**
- "fair coin" (p known) → probability; "8 heads observed, p unknown" => inference

**Cue system.** known parameter => compute a probability; unknown parameter + data => estimate it

**Paths.** `1.2.a` Exact probability from a named distribution: Binomial pmf or tail sum; `4.1.a` Calculus MLE: one parameter

**Equation chain.**
- **E0** $P(X=6)=\binom{10}{6}(0.5)^{10}$ · template 1.2.a
- **E1** $=\frac{210}{1024}\approx0.205$ · value
- **E2** $\hat p=\frac{8}{10}=0.8$ · sample proportion (the MLE)

**Answer.** 0.205; p is the unknown; guess p = 0.8.

### #49 L7 Ex1.1

paths:: 5.1.b, 5.1.d · steps:: 3 · tier:: C · score:: 5.4
- [ ] solved  [prep:: ]

**Asks.** Bernoulli relapse indicators, T = sample proportion. Sampling distribution of T.

**Given.**
- X_i iid Bernoulli(p); T = (1/n) sum X_i

**Cues.**
- proportion of successes → n T is binomial

**Cue system.** count is Binomial(n, p), T is that count over n; CLT for large n

**Paths.** `5.1.b` Distribution of a mean or a sum: binomial count or proportion; `5.1.d` Distribution of a mean or a sum: CLT approximation

**Equation chain.**
- **E0** $nT=\sum X_i\sim\text{Bin}(n,p)$ · template 5.1.b
- **E1** $P(T=\tfrac kn)=\binom nk p^k(1-p)^{n-k},\ k=0..n$ · pmf of T
- **E2** $E T=p,\ \operatorname{Var}T=\frac{p(1-p)}{n},\ T\approx N(p,\tfrac{p(1-p)}{n})$ · moments, CLT

**Answer.** nT ~ Binomial(n, p).

### #50 L7 Ex1.2

paths:: 5.1.a · steps:: 2 · tier:: C · score:: 5.4
- [ ] solved  [prep:: ]

**Asks.** Normal, sigma^2 known. Sampling distribution of the MLE muhat.

**Given.**
- X_i iid N(mu, sigma^2), sigma known

**Cues.**
- MLE of a normal mean is Xbar → linear combination of normals

**Cue system.** Xbar is normal with mean mu and variance sigma^2/n

**Paths.** `5.1.a` Distribution of a mean or a sum: exact normal

**Equation chain.**
- **E0** $\hat\mu=\bar X\sim N(\mu,\sigma^2/n)$ · template 5.1.a
- **E1** $E\bar X=\mu,\ \operatorname{Var}\bar X=\frac{n\sigma^2}{n^2}=\frac{\sigma^2}n$ · linearity

**Answer.** N(mu, sigma^2/n), standard error sigma/sqrt(n).

### #51 Sampling Distribution of Relapse Proportion (Clinical Trial)

paths:: 5.1.b · steps:: 2 · tier:: C · score:: 5.4
- [ ] solved [[Sampling Distribution of Relapse Proportion (Clinical Trial)]] [prep:: ]

**Asks.** 40 patients Bernoulli(theta); T = proportion without relapse. pf of T given theta.

**Given.**
- n = 40

**Cues.**
- proportion of Bernoulli outcomes → rescaled binomial

**Cue system.** 40 T ~ Binomial(40, theta)

**Paths.** `5.1.b` Distribution of a mean or a sum: binomial count or proportion

**Equation chain.**
- **E0** $40T\sim\text{Bin}(40,\theta)$ · template 5.1.b
- **E1** $f(t\mid\theta)=\binom{40}{40t}\theta^{40t}(1-\theta)^{40(1-t)},\ t=0,\tfrac1{40},\dots,1$ · change variable

**Answer.** As in E1.

### #52 Sampling Distribution of the Posterior Mean vs the MLE (Electronic Components)

paths:: 5.8.a, 3.2.c.i · steps:: 3 · tier:: C · score:: 5.4
- [ ] solved [[Sampling Distribution of the Posterior Mean vs the MLE (Electronic Components)]] [prep:: ]

**Asks.** n = 3 Exponential(theta) lifetimes, prior Gamma(1, 2), posterior mean thetahat = 4/(2 + T), T ~ Gamma(3, theta). P(thetahat <= t given theta).

**Given.**
- thetahat = 4/(2 + T); T ~ Gamma(3, theta); G = Gamma(3, theta) cdf

**Cues.**
- estimator a decreasing function of a gamma T → flip the inequality

**Cue system.** invert 4/(2+T) <= t to a statement about T

**Paths.** `5.8.a` Distribution of a transformed estimator or pivot ratio: CDF of the transformed estimator via the Gamma cdf; `3.2.c.i` Conjugate update: Gamma-Exponential: Gamma(alpha+n, beta+sum x); forward: posterior from prior and data

**Equation chain.**
- **E0** $P(g(T)\le t)=P(T\ge g^{-1}(t))\ \text{for decreasing }g$ · template 5.8
- **E1** $\frac{4}{2+T}\le t\iff T\ge\frac4t-2$ · invert
- **E2** $F(t\mid\theta)=1-G\left(\tfrac4t-2\mid\theta\right),\ t>0$ · gamma cdf

**Answer.** 1 - G(4/t - 2 given theta).

### #53 Calorie Counts One-Sided Bayes Test

paths:: 9.1.b · steps:: 3 · tier:: B · score:: 5.2
- [ ] solved [[Calorie Counts One-Sided Bayes Test]] [prep:: ]

**Asks.** Posterior theta ~ N(0.923 Xbar_20, 4.62). H0: theta <= 0 vs theta > 0. P(theta <= 0 given x) in terms of Phi.

**Given.**
- posterior mean 0.923 xbar, posterior variance 4.62

**Cues.**
- normal posterior + one-sided H0 → standardize 0 under the posterior

**Cue system.** posterior probability of H0 is a Phi value

**Paths.** `9.1.b` Bayes test with costs: one-sided H0 with a named posterior

**Equation chain.**
- **E0** $P(H_0\mid x)\le\frac{w_1}{w_0+w_1}\Rightarrow\text{reject}$ · template 9.1
- **E1** $P(\theta\le0\mid x)=\Phi\left(\frac{0-0.923\bar x}{\sqrt{4.62}}\right)$ · standardize
- **E2** $=\Phi(-0.429\bar x)$ · 0.923/2.149

**Answer.** Phi(-0.429 xbar).

### #54 Disc5 P2

paths:: 5.3.b · steps:: 3 · tier:: C · score:: 5.1
- [ ] solved  [prep:: ]

**Asks.** (X, Y) iid N(0, 1). Smallest radius r with P(point inside the circle) = 0.99.

**Given.**
- X, Y iid standard normal

**Cues.**
- "inside a circle of radius r" → X^2 + Y^2 <= r^2, a chi-square_2

**Cue system.** chi-square quantile, then square root

**Paths.** `5.3.b` Build or use a chi-square variable: probability or quantile from the chi-square table

**Equation chain.**
- **E0** $X^2+Y^2\sim\chi^2_2$ · template 5.3
- **E1** $P(\chi^2_2\le r^2)=0.99\Rightarrow r^2=\chi^2_{2,0.99}=9.210$ · table (or 2 ln 100)
- **E2** $r=\sqrt{9.210}=3.035$ · root

**Answer.** r = 3.035.

### #55 HW2 P2

paths:: 2.2.a, 3.2.c.i, 3.3.a · steps:: 4 · tier:: C · score:: 5.1
- [ ] solved  [prep:: ]

**Asks.** Homework times Exponential(lambda); Gamma prior with mean 0.2, variance 1; n = 10, xbar = 3. Bayes estimate under squared error.

**Given.**
- prior mean 0.2, prior variance 1; n = 10, xbar = 3 (sum 30)

**Cues.**
- prior given by mean and variance → solve for alpha, beta
- exponential data + Gamma prior → conjugate: add n to alpha, sum to beta
- "squared error loss" → posterior mean

**Cue system.** build prior (2.2.a) -> update (3.2.c) -> posterior mean (3.3.a)

**Paths.** `2.2.a` Build or judge a prior: Gamma from mean m and variance v: beta=m/v, alpha=m beta; `3.2.c.i` Conjugate update: Gamma-Exponential: Gamma(alpha+n, beta+sum x); forward: posterior from prior and data; `3.3.a` Bayes estimator: squared error: posterior mean

**Equation chain.**
- **E0** $\beta=\frac mv,\ \alpha=m\beta$ · template 2.2.a
- **E1** $\beta=\frac{0.2}{1}=0.2,\ \alpha=0.04$ · prior Gamma(0.04, 0.2)
- **E2** $\text{Gamma}(\alpha+n,\ \beta+\sum x)=\text{Gamma}(10.04,\ 30.2)$ · update
- **E3** $\hat\lambda=\frac{10.04}{30.2}=0.3325$ · posterior mean

**Answer.** 0.332 (per hour).

### #56 On-Time Bus Arrivals

paths:: 2.1.a.ii, 4.1.a · steps:: 3 · tier:: C · score:: 4.8
- [ ] solved [[On-Time Bus Arrivals]] [prep:: ]

**Asks.** Bus on time on 12 of 20 mornings. Likelihood for p and the maximizing p.

**Given.**
- 12 successes in 20

**Cues.**
- count of successes → binomial likelihood

**Cue system.** write L(p), maximize

**Paths.** `2.1.a.ii` Write the likelihood: discrete family; also sketch it or locate its peak; `4.1.a` Calculus MLE: one parameter

**Equation chain.**
- **E0** $L(p)=\prod f(x_i\mid p)$ · template 2.1
- **E1** $L(p)\propto p^{12}(1-p)^8,\ 0\le p\le1$ · binomial kernel
- **E2** $\frac{12}{p}-\frac{8}{1-p}=0\Rightarrow\hat p=0.6$ · log-derivative

**Answer.** L(p) proportional to p^12 (1-p)^8, peak at 0.60.

### #57 HW4 P4

paths:: 6.1.b.iii, 5.4.b.i · steps:: 4 · tier:: C · score:: 4.8
- [ ] solved  [prep:: ]

**Asks.** n = 5 normal, mu and sigma^2 unknown. L = length of the 95% t interval. Find E(L^2).

**Given.**
- n = 5; 95% equal-tailed t interval; t_{4, 0.975} = 2.776

**Cues.**
- length of a t interval → 2 t S / sqrt(n), random through S
- E(L^2) → needs only E(S^2) = sigma^2

**Cue system.** write L, square it, take the expectation using the chi-square fact

**Paths.** `6.1.b.iii` Confidence interval for a normal mean: sigma unknown (t); length or expected length; `5.4.b.i` Variance estimator to chi-square: mu estimated by Xbar (n-1 df); the distribution

**Equation chain.**
- **E0** $L=2t_{n-1,0.975}\frac{S}{\sqrt n}$ · template 6.1.b
- **E1** $L^2=\frac{4(2.776)^2}{5}S^2$ · square
- **E2** $E[S^2]=\sigma^2\ \text{since }\frac{4S^2}{\sigma^2}\sim\chi^2_4\ \text{has mean 4}$ · chi-square mean
- **E3** $E[L^2]=\frac{4(7.706)}{5}\sigma^2\approx6.165\sigma^2$ · combine

**Answer.** About 6.165 sigma^2.

### #58 Quiz2 (Oct 29)

paths:: 5.6.c · steps:: 3 · tier:: C · score:: 4.8
- [ ] solved  [prep:: ]

**Asks.** n = 5 normal, U = sqrt(5)(Xbar - mu)/S. Find E(U^2).

**Given.**
- n = 5

**Cues.**
- sqrt(n)(Xbar - mu)/S → t with n - 1 = 4 df
- E(U^2) of a mean-zero variable → its variance m/(m-2)

**Cue system.** identify t_4, then use t moments

**Paths.** `5.6.c` Build or use a t variable: t moments (mean 0, variance m/(m-2))

**Equation chain.**
- **E0** $U\sim t_4$ · template 5.6
- **E1** $E U^2=\operatorname{Var}U+(EU)^2=\frac{m}{m-2}+0$ · moments
- **E2** $=\frac42=2$ · m = 4

**Answer.** 2 (choice B).

### #59 STAT 132 HW1

paths:: 2.2.a, 2.2.b, 2.1.a.ii, 2.1.a.i, 2.2.e · steps:: 1 · tier:: C · score:: 4.7
- [ ] solved [[STAT 132 HW1]] [prep:: ]

**Asks.** Homework 1 overview: two priors from moments, two likelihoods, one prior judgment. Each question has its own block (HW1 P1 to P5).

**Given.**
- see HW1 P1 to HW1 P5

**Cues.**
- "determine the prior pdf" → 2.2.a / 2.2.b; "write the likelihood" => 2.1; "is this prior reasonable" => 2.2.e

**Cue system.** three skills: prior from moments, likelihood, support check

**Paths.** `2.2.a` Build or judge a prior: Gamma from mean m and variance v: beta=m/v, alpha=m beta; `2.2.b` Build or judge a prior: Beta from mean m and variance v: alpha+beta=m(1-m)/v - 1; `2.1.a.ii` Write the likelihood: discrete family; also sketch it or locate its peak; `2.1.a.i` Write the likelihood: discrete family; write L; `2.2.e` Build or judge a prior: judge a prior: its support must equal Theta

**Equation chain.**
- **E0** $\text{see the per-question blocks}$ · overview note

**Answer.** See HW1 P1 to HW1 P5.

### #60 Disc2 P3

paths:: 2.2.a, 3.2.c.i · steps:: 3 · tier:: C · score:: 4.6
- [ ] solved  [prep:: ]

**Asks.** Service times Exponential(theta); Gamma prior with mean 0.2, sd 1; n = 20, xbar = 3.8. Posterior of theta.

**Given.**
- prior mean 0.2, prior sd 1 (variance 1); n = 20, sum = 76

**Cues.**
- prior from mean and sd → solve for alpha, beta
- exponential data + Gamma prior → add n to alpha, sum to beta

**Cue system.** build prior -> conjugate update

**Paths.** `2.2.a` Build or judge a prior: Gamma from mean m and variance v: beta=m/v, alpha=m beta; `3.2.c.i` Conjugate update: Gamma-Exponential: Gamma(alpha+n, beta+sum x); forward: posterior from prior and data

**Equation chain.**
- **E0** $\beta=\frac mv,\ \alpha=m\beta$ · template 2.2.a
- **E1** $\beta=0.2,\ \alpha=0.04$ · prior Gamma(0.04, 0.2)
- **E2** $\text{Gamma}(0.04+20,\ 0.2+76)=\text{Gamma}(20.04,\ 76.2)$ · update

**Answer.** Gamma(20.04, 76.2).

### #61 Acid Concentration in Cheese

paths:: 5.4.a.ii · steps:: 3 · tier:: C · score:: 4.5
- [ ] solved [[Acid Concentration in Cheese]] [prep:: ]

**Asks.** k chunks, Y = (1/k) sum (X_i - mu)^2, W = kY/sigma^2. P(Y <= u^2)? Example k = 10, sigma^2 = 0.09, u = 0.3.

**Given.**
- k = 10, sigma^2 = 0.09, u = 0.3, mu known

**Cues.**
- deviations from the known mean → chi-square with k df

**Cue system.** rescale the event by k/sigma^2, read the table

**Paths.** `5.4.a.ii` Variance estimator to chi-square: mu known (n df); a probability

**Equation chain.**
- **E0** $W=\frac{kY}{\sigma^2}\sim\chi^2_k$ · template 5.4.a
- **E1** $P(Y\le u^2)=P\left(W\le\frac{ku^2}{\sigma^2}\right)=P(W\le10)$ · 10(0.09)/0.09
- **E2** $P(\chi^2_{10}\le10)\approx0.56$ · table

**Answer.** About 0.56.

### #62 Chi-Square Quantile for Sample Variance

paths:: 5.4.b.ii · steps:: 3 · tier:: C · score:: 4.5
- [ ] solved [[Chi-Square Quantile for Sample Variance]] [prep:: ]

**Asks.** n = 26, sigma-hat^2 = SS/26; chi-square_25 0.25 quantile = 19.94. Find P(sigma-hat^2 <= 0.77 sigma^2).

**Given.**
- n = 26; quantile 19.94

**Cues.**
- estimated mean → n - 1 = 25 df

**Cue system.** multiply by n/sigma^2, match the quantile

**Paths.** `5.4.b.ii` Variance estimator to chi-square: mu estimated by Xbar (n-1 df); a probability

**Equation chain.**
- **E0** $U=\frac{n\hat\sigma^2}{\sigma^2}\sim\chi^2_{25}$ · template 5.4.b
- **E1** $\hat\sigma^2\le0.77\sigma^2\iff U\le26(0.77)\approx19.94$ · rescale (0.77 is 19.94/26 = 0.767 rounded)
- **E2** $P=0.25$ · it is the 0.25 quantile

**Answer.** 0.25.

### #63 L8 Ex2.1

paths:: 5.4.a.i · steps:: 2 · tier:: C · score:: 4.5
- [ ] solved  [prep:: ]

**Asks.** Normal, mu known; sigma-hat^2 = (1/n) sum (X_i - mu)^2. Distribution of n sigma-hat^2 / sigma^2.

**Given.**
- mu known

**Cues.**
- true mean subtracted → n df

**Cue system.** sum of n squared standard normals

**Paths.** `5.4.a.i` Variance estimator to chi-square: mu known (n df); the distribution

**Equation chain.**
- **E0** $\frac{n\hat\sigma^2}{\sigma^2}=\sum\left(\frac{X_i-\mu}{\sigma}\right)^2$ · rewrite
- **E1** $\sim\chi^2_n$ · n independent squared standard normals

**Answer.** chi-square_n.

### #64 Sample Size for Mean and SD Precision

paths:: 5.7.d, 5.4.b.ii, 5.5.c · steps:: 4 · tier:: C · score:: 4.5
- [ ] solved [[Sample Size for Mean and SD Precision]] [prep:: ]

**Asks.** Smallest n with P(|muhat - mu| < sigma/5) P(|sigmahat - sigma| < sigma/5) >= 1/2.

**Given.**
- muhat = Xbar, sigmahat^2 = MLE; independence of the two

**Cues.**
- product of two probabilities → independence of Xbar and sigma-hat^2
- each factor → one normal-table and one chi-square-table probability

**Cue system.** factor, convert each factor to a table event, trial values of n

**Paths.** `5.7.d` Sample size from a sampling distribution: mean and sd precision together; `5.4.b.ii` Variance estimator to chi-square: mu estimated by Xbar (n-1 df); a probability; `5.5.c` Proofs about Xbar and S^2: Xbar and S^2 are independent

**Equation chain.**
- **E0** $p_1p_2\ge\tfrac12$ · template 5.7.d
- **E1** $p_1=P\left(|Z|<\tfrac{\sqrt n}{5}\right)$ · standardize Xbar
- **E2** $p_2=P(0.8\sigma<\hat\sigma<1.2\sigma)=P(0.64n<V<1.44n),\ V=\frac{n\hat\sigma^2}{\sigma^2}\sim\chi^2_{n-1}$ · square, rescale
- **E3** $n=20:\ p_1p_2=0.490;\quad n=21:\ p_1=0.64,\ p_2=0.79,\ p_1p_2=0.507$ · trial values

**Answer.** n = 21.

### #65 Disc5 P1

paths:: 5.3.d · steps:: 3 · tier:: C · score:: 3.9
- [ ] solved  [prep:: ]

**Asks.** Mode of chi-square_m.

**Given.**
- pdf proportional to x^{m/2-1} e^{-x/2}

**Cues.**
- "mode" → maximize the pdf (log is easier)

**Cue system.** derivative of log f, then check small m separately

**Paths.** `5.3.d` Build or use a chi-square variable: moments, mode, or related (mean m, var 2m, chi mean)

**Equation chain.**
- **E0** $\frac{d}{dx}\ln f=\frac{m/2-1}{x}-\frac12=0$ · log-derivative
- **E1** $x=m-2\ \text{valid for }m\ge3$ · solve
- **E2** $m=1,2:\ f\ \text{decreasing on }(0,\infty)\Rightarrow\text{mode }0$ · boundary

**Answer.** max(m - 2, 0).

### #66 HW3 P2

paths:: 5.3.b · steps:: 3 · tier:: C · score:: 3.9
- [ ] solved  [prep:: ]

**Asks.** (X, Y, Z) iid N(0, 1). P(distance from the origin < 1).

**Given.**
- three independent standard normals

**Cues.**
- "distance from the origin" → square it: sum of three squared standard normals

**Cue system.** chi-square_3 lower tail at 1

**Paths.** `5.3.b` Build or use a chi-square variable: probability or quantile from the chi-square table

**Equation chain.**
- **E0** $X^2+Y^2+Z^2\sim\chi^2_3$ · template 5.3
- **E1** $\sqrt W<1\iff W<1$ · both sides nonnegative
- **E2** $\chi^2_{3,0.10}=0.584,\ \chi^2_{3,0.25}=1.213\Rightarrow P\approx0.20$ · bracket

**Answer.** About 0.20 (exact 0.199).

### #67 Quiz1 (Oct 22)

paths:: 5.4.a.ii · steps:: 3 · tier:: C · score:: 3.9
- [ ] solved  [prep:: ]

**Asks.** n = 15 normal, mu = 10 known, sigma^2 = 1; sigma-hat^2 = (1/15) sum (X_i - 10)^2. P(0.8 <= sigma-hat^2 <= 1.5).

**Given.**
- n = 15, mu known, sigma^2 = 1

**Cues.**
- known mean → 15 df

**Cue system.** multiply the event by 15, read the chi-square_15 row

**Paths.** `5.4.a.ii` Variance estimator to chi-square: mu known (n df); a probability

**Equation chain.**
- **E0** $W=\frac{15\hat\sigma^2}{\sigma^2}\sim\chi^2_{15}$ · template 5.4.a
- **E1** $0.8\le\hat\sigma^2\le1.5\iff12\le W\le22.5$ · times 15
- **E2** $F(22.5)\approx0.90,\ F(12)\approx0.30$ · table

**Answer.** About 0.6 (choice C).

### #68 L10 Ex3.1-3.4

paths:: 5.6.b · steps:: 5 · tier:: C · score:: 3.5
- [ ] solved  [prep:: ]

**Asks.** Four t-table uses: (3.1) P(-2 <= T <= 2), T ~ t_5; (3.2) distribution of sqrt(10)(Xbar - 50)/S; (3.3) 90th percentile of Xbar, n = 26; (3.4) c with P(Xbar <= mu + cS) = 0.95, n = 20.

**Given.**
- as listed

**Cues.**
- Xbar with S in place of sigma → t_{n-1}
- percentile or c for a probability → invert through a t quantile

**Cue system.** each part converts the event into one about U ~ t_{n-1}, then reads the table

**Paths.** `5.6.b` Build or use a t variable: probability, percentile or quantile from the t table

**Equation chain.**
- **E0** $U=\frac{\sqrt n(\bar X-\mu)}{S}\sim t_{n-1}$ · template 5.6
- **E1** $P(|T_5|\le2)=2P(T_5\le2)-1\approx2(0.95)-1=0.90$ · 3.1
- **E2** $\frac{\sqrt{10}(\bar X-50)}{S}\sim t_9$ · 3.2
- **E3** $x_{0.90}=\mu+\frac{t_{25,0.90}}{\sqrt{26}}S=\mu+0.258S$ · 3.3
- **E4** $c=\frac{t_{19,0.95}}{\sqrt{20}}=\frac{1.729}{4.472}=0.3866$ · 3.4

**Answer.** 0.90; t_9; mu + 0.258 S; c = 0.387.

### #69 Defective Items Posterior

paths:: 3.1.a, 2.2.d · steps:: 3 · tier:: C · score:: 3.4
- [ ] solved [[Defective Items Posterior]] [prep:: ]

**Asks.** Uniform(0, 1) prior on a defect proportion, Bernoulli data. Posterior.

**Given.**
- prior Uniform(0, 1) = Beta(1, 1); x_1..x_n in {0, 1}

**Cues.**
- uniform prior on a proportion → Beta(1, 1)

**Cue system.** kernel matching gives a Beta posterior

**Paths.** `3.1.a` Posterior by kernel matching: Beta kernel; `2.2.d` Build or judge a prior: no information: Uniform(0,1)=Beta(1,1)

**Equation chain.**
- **E0** $\pi(\theta\mid x)\propto f_n(x\mid\theta)\pi(\theta)$ · template 3.1
- **E1** $\propto\theta^{\sum x_i}(1-\theta)^{n-\sum x_i}\cdot1$ · likelihood times prior
- **E2** $\text{Beta}\left(1+\sum x_i,\ 1+n-\sum x_i\right)$ · kernel

**Answer.** Beta(1 + sum x, 1 + n - sum x).

### #70 L8 Ex2.3

paths:: 5.4.a.ii · steps:: 3 · tier:: C · score:: 3.3
- [ ] solved  [prep:: ]

**Asks.** Cereal boxes n = 10, mu = 12 known, sigma^2 = 0.25. P(0.2 <= sigma-hat^2 <= 0.4).

**Given.**
- n = 10, mu known, sigma^2 = 0.25

**Cues.**
- known mean → 10 df

**Cue system.** multiply by n/sigma^2 = 40, read the chi-square_10 row

**Paths.** `5.4.a.ii` Variance estimator to chi-square: mu known (n df); a probability

**Equation chain.**
- **E0** $W=40\hat\sigma^2\sim\chi^2_{10}$ · template 5.4.a
- **E1** $8\le W\le16$ · times 40
- **E2** $F(16)\approx0.90,\ F(8)\approx0.37$ · table, interpolate

**Answer.** About 0.53.

### #71 L9 proofs

paths:: 5.5.a, 5.5.b, 5.5.c · steps:: 5 · tier:: C · score:: 3.3
- [ ] solved  [prep:: ]

**Asks.** Prove: Xbar ~ N(mu, sigma^2/n); n sigma-hat^2/sigma^2 ~ chi-square_{n-1}; Xbar and sigma-hat^2 independent.

**Given.**
- X_i iid N(mu, sigma^2)

**Cues.**
- "show / prove" about Xbar and S^2 → the three facts of L9

**Cue system.** linear combination for Xbar; split sum Z_i^2 for the chi-square; zero covariance plus joint normality for independence

**Paths.** `5.5.a` Proofs about Xbar and S^2: Xbar is normal; `5.5.b` Proofs about Xbar and S^2: sum of squared deviations is chi-square n-1; `5.5.c` Proofs about Xbar and S^2: Xbar and S^2 are independent

**Equation chain.**
- **E0** $\bar X=\tfrac1n\sum X_i\Rightarrow N(\mu,\sigma^2/n)$ · linear combination of normals
- **E1** $\sum Z_i^2=\sum(Z_i-\bar Z)^2+n\bar Z^2$ · split
- **E2** $\chi^2_n=W+\chi^2_1,\ \text{independent}\Rightarrow W\sim\chi^2_{n-1}$ · subtraction fact
- **E3** $\operatorname{Cov}(\bar X,X_i-\bar X)=\tfrac{\sigma^2}n-\tfrac{\sigma^2}n=0$ · covariance
- **E4** $\text{jointly normal + zero covariance}\Rightarrow\text{independent}$ · conclude

**Answer.** All three shown.

### #72 Disc2 P5

paths:: 3.2.b.i, 3.3.a · steps:: 3 · tier:: C · score:: 3.2
- [ ] solved  [prep:: ]

**Asks.** Defects per roll Poisson(theta), prior Gamma(3, 1); counts 2, 2, 6, 0, 3. Bayes estimate under squared error.

**Given.**
- alpha = 3, beta = 1; n = 5; sum = 13

**Cues.**
- Poisson counts + Gamma prior → add the sum to alpha, n to beta
- squared error → posterior mean

**Cue system.** update then mean

**Paths.** `3.2.b.i` Conjugate update: Gamma-Poisson: Gamma(alpha+sum x, beta+n); forward: posterior from prior and data; `3.3.a` Bayes estimator: squared error: posterior mean

**Equation chain.**
- **E0** $\text{Gamma}(\alpha+\sum x,\ \beta+n)$ · template 3.2.b
- **E1** $\text{Gamma}(16,\ 6)$ · 3 + 13, 1 + 5
- **E2** $\hat\theta=\frac{16}{6}=2.667$ · posterior mean

**Answer.** 2.667.

### #73 HW2 P4

paths:: 3.2.a.i, 3.3.a · steps:: 3 · tier:: C · score:: 3.2
- [ ] solved  [prep:: ]

**Asks.** Faulty chargers: Beta(2, 200) prior; 3 faulty of 100. Posterior (and its mean).

**Given.**
- alpha = 2, beta = 200; n = 100, 3 successes

**Cues.**
- proportion + Beta prior → Beta-Bernoulli update

**Cue system.** add successes to alpha, failures to beta

**Paths.** `3.2.a.i` Conjugate update: Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); forward: posterior from prior and data; `3.3.a` Bayes estimator: squared error: posterior mean

**Equation chain.**
- **E0** $\text{Beta}(\alpha+\sum x,\ \beta+n-\sum x)$ · template 3.2.a
- **E1** $\text{Beta}(5,\ 297)$ · 2 + 3, 200 + 97
- **E2** $E(\theta\mid x)=\frac{5}{302}=0.0166$ · posterior mean

**Answer.** Beta(5, 297), mean 0.0166.

### #74 Coin Flips Likelihood

paths:: 2.1.a.i · steps:: 2 · tier:: C · score:: 2.7
- [ ] solved [[Coin Flips Likelihood]] [prep:: ]

**Asks.** 10 flips, 8 heads. L(p).

**Given.**
- n = 10, 8 heads

**Cues.**
- count of heads → binomial

**Cue system.** write the binomial pmf as a function of p

**Paths.** `2.1.a.i` Write the likelihood: discrete family; write L

**Equation chain.**
- **E0** $L(p)=P(X=8\mid p)$ · template 2.1
- **E1** $L(p)=\binom{10}{8}p^8(1-p)^2$ · binomial

**Answer.** C(10, 8) p^8 (1-p)^2.

### #75 Disc1 P2

paths:: 2.1.b.ii · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved  [prep:: ]

**Asks.** Study times Exponential(lambda): 2, 2.5, 3. Likelihood for lambda and a sketch.

**Given.**
- n = 3, sum = 7.5

**Cues.**
- continuous waiting times → exponential product

**Cue system.** write L, then locate the peak for the sketch

**Paths.** `2.1.b.ii` Write the likelihood: continuous family; also sketch it or locate its peak

**Equation chain.**
- **E0** $L(\lambda)=\prod\lambda e^{-\lambda x_i}$ · template 2.1
- **E1** $L(\lambda)=\lambda^3e^{-7.5\lambda}$ · collect
- **E2** $\frac3\lambda-7.5=0\Rightarrow\text{peak at }\lambda=0.4$ · sketch: rises from 0, peaks, decays

**Answer.** lambda^3 e^{-7.5 lambda}, peak at 0.4.

### #76 HW1 P3

paths:: 2.1.a.ii · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved  [prep:: ]

**Asks.** 100 flips, 60 heads. Likelihood for p and sketch on [0, 1].

**Given.**
- n = 100, 60 heads

**Cues.**
- count of heads → binomial

**Cue system.** write L(p), find the peak for the sketch

**Paths.** `2.1.a.ii` Write the likelihood: discrete family; also sketch it or locate its peak

**Equation chain.**
- **E0** $L(p)=P(X=60\mid p)$ · template 2.1
- **E1** $L(p)=\binom{100}{60}p^{60}(1-p)^{40}$ · binomial
- **E2** $\text{peak at }\hat p=0.6;\ \text{narrow hump, near 0 outside about }[0.45,0.75]$ · sketch

**Answer.** C(100, 60) p^60 (1-p)^40, a narrow hump peaking at 0.6.

### #77 HW1 P4

paths:: 2.1.a.i · steps:: 2 · tier:: C · score:: 2.7
- [ ] solved  [prep:: ]

**Asks.** Household sizes Poisson(lambda), 10 households. Likelihood for lambda.

**Given.**
- n = 10; x_1..x_10

**Cues.**
- counts → Poisson

**Cue system.** product of Poisson pmfs, collect powers

**Paths.** `2.1.a.i` Write the likelihood: discrete family; write L

**Equation chain.**
- **E0** $L(\lambda)=\prod_{i=1}^{10}\frac{e^{-\lambda}\lambda^{x_i}}{x_i!}$ · template 2.1
- **E1** $L(\lambda)=\frac{e^{-10\lambda}\lambda^{\sum x_i}}{\prod x_i!}$ · collect

**Answer.** e^{-10 lambda} lambda^{sum x} / prod x_i!.

### #78 Test Scores Likelihood

paths:: 2.1.b.i · steps:: 2 · tier:: C · score:: 2.7
- [ ] solved [[Test Scores Likelihood]] [prep:: ]

**Asks.** Scores 45, 55, 50 iid N(mu, 10^2). L(mu).

**Given.**
- sigma = 10 known

**Cues.**
- normal with known sigma → product of normal densities

**Cue system.** write the product

**Paths.** `2.1.b.i` Write the likelihood: continuous family; write L

**Equation chain.**
- **E0** $L(\mu)=\prod_{i=1}^3\frac1{10\sqrt{2\pi}}\exp\left(-\frac{(x_i-\mu)^2}{200}\right)$ · template 2.1
- **E1** $\propto\exp\left(-\frac{3(\mu-50)^2}{200}\right)$ · collect: peaks at xbar = 50

**Answer.** As in E0; proportional to exp(-3(mu - 50)^2/200).

### #79 Automobile Emissions Posterior

paths:: 3.2.d.i · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved [[Automobile Emissions Posterior]] [prep:: ]

**Asks.** n = 46, sigma^2 = 0.25, prior N(2, 1), xbar = 1.329. Posterior mean.

**Given.**
- n = 46, sigma^2 = 0.25, mu0 = 2, v0^2 = 1, xbar = 1.329

**Cues.**
- normal data, known variance, normal prior → Normal-Normal

**Cue system.** plug into mu1 and v1^2

**Paths.** `3.2.d.i` Conjugate update: Normal-Normal: mu1=(s2 mu0+n v0 xbar)/(s2+n v0), v1=s2 v0/(s2+n v0); forward: posterior from prior and data

**Equation chain.**
- **E0** $\mu_1=\frac{\sigma^2\mu_0+nv_0^2\bar x}{\sigma^2+nv_0^2},\ v_1^2=\frac{\sigma^2v_0^2}{\sigma^2+nv_0^2}$ · template 3.2.d
- **E1** $\mu_1=\frac{0.25(2)+46(1.329)}{46.25}=1.333$ · plug in
- **E2** $v_1^2=\frac{0.25}{46.25}=0.0054$ · variance

**Answer.** Posterior N(1.333, 0.0054).

### #80 Calorie Difference Posterior

paths:: 3.2.d.i · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved [[Calorie Difference Posterior]] [prep:: ]

**Asks.** sigma^2 = 100 known, prior N(0, 60), n = 20, xbar = 0.125. Posterior.

**Given.**
- sigma^2 = 100, mu0 = 0, v0^2 = 60, n = 20, xbar = 0.125

**Cues.**
- Normal-Normal

**Cue system.** plug in

**Paths.** `3.2.d.i` Conjugate update: Normal-Normal: mu1=(s2 mu0+n v0 xbar)/(s2+n v0), v1=s2 v0/(s2+n v0); forward: posterior from prior and data

**Equation chain.**
- **E0** $\mu_1=\frac{\sigma^2\mu_0+nv_0^2\bar x}{\sigma^2+nv_0^2}$ · template 3.2.d
- **E1** $\mu_1=\frac{0+1200(0.125)}{1300}=0.115$ · mean
- **E2** $v_1^2=\frac{100(60)}{1300}=4.615$ · variance

**Answer.** N(0.115, 4.615).

### #81 Coin Flip Posterior

paths:: 3.2.a.i · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved [[Coin Flip Posterior]] [prep:: ]

**Asks.** 10 flips, 8 heads, prior Beta(1, 1). Posterior, its mean and variance.

**Given.**
- alpha = beta = 1; n = 10, 8 successes

**Cues.**
- proportion + Beta prior → Beta-Bernoulli update

**Cue system.** update, then Beta mean a/(a+b) and variance ab/((a+b)^2 (a+b+1))

**Paths.** `3.2.a.i` Conjugate update: Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); forward: posterior from prior and data

**Equation chain.**
- **E0** $\text{Beta}(\alpha+\sum x,\ \beta+n-\sum x)$ · template 3.2.a
- **E1** $\text{Beta}(9,3)$ · 1 + 8, 1 + 2
- **E2** $E=\frac9{12}=0.75,\ \operatorname{Var}=\frac{9\cdot3}{12^2\cdot13}=0.0144$ · Beta moments

**Answer.** Beta(9, 3), mean 0.75, variance 0.0144.

### #82 Defective Items Beta Posterior

paths:: 3.1.a · steps:: 2 · tier:: C · score:: 2.7
- [ ] solved [[Defective Items Beta Posterior]] [prep:: ]

**Asks.** f_n(x given theta) xi(theta) = theta^y (1-theta)^{n-y} on (0, 1). Which named pdf, which parameters?

**Given.**
- uniform prior, y successes in n

**Cues.**
- theta^{a-1}(1-theta)^{b-1} → Beta kernel

**Cue system.** match exponents to a - 1 and b - 1

**Paths.** `3.1.a` Posterior by kernel matching: Beta kernel

**Equation chain.**
- **E0** $\pi(\theta\mid x)\propto f_n(x\mid\theta)\pi(\theta)$ · template 3.1
- **E1** $\theta^y(1-\theta)^{n-y}=\theta^{(y+1)-1}(1-\theta)^{(n-y+1)-1}$ · add 1 to read off parameters

**Answer.** Beta(y + 1, n - y + 1).

### #83 Device Charging Time

paths:: 3.2.d.i · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved [[Device Charging Time]] [prep:: ]

**Asks.** Prior mu ~ N(52, 6^2); data sd 8; 16 devices, mean 48. Posterior mean and sd.

**Given.**
- mu0 = 52, v0^2 = 36; sigma^2 = 64; n = 16; xbar = 48

**Cues.**
- normal data with known sd + normal prior → Normal-Normal (precision form)

**Cue system.** precisions add; posterior mean is the precision-weighted average

**Paths.** `3.2.d.i` Conjugate update: Normal-Normal: mu1=(s2 mu0+n v0 xbar)/(s2+n v0), v1=s2 v0/(s2+n v0); forward: posterior from prior and data

**Equation chain.**
- **E0** $\frac1{v_1^2}=\frac1{v_0^2}+\frac n{\sigma^2},\quad\mu_1=v_1^2\left(\frac{\mu_0}{v_0^2}+\frac{n\bar x}{\sigma^2}\right)$ · template 3.2.d, precision form
- **E1** $\frac1{36}+\frac{16}{64}=0.2778\Rightarrow v_1^2=3.6$ · precisions
- **E2** $\mu_1=3.6\left(\frac{52}{36}+0.25(48)\right)=48.4$ · weighted mean

**Answer.** Posterior N(48.4, 3.6), sd 1.897.

### #84 Disc2 P1

paths:: 3.2.a.i · steps:: 2 · tier:: C · score:: 2.7
- [ ] solved  [prep:: ]

**Asks.** Beta(2, 200) prior on the defect proportion; 3 defective in 100. Posterior.

**Given.**
- alpha = 2, beta = 200; 3 of 100

**Cues.**
- Beta prior + 0/1 data → Beta-Bernoulli

**Cue system.** add successes and failures

**Paths.** `3.2.a.i` Conjugate update: Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); forward: posterior from prior and data

**Equation chain.**
- **E0** $\text{Beta}(\alpha+\sum x,\ \beta+n-\sum x)$ · template 3.2.a
- **E1** $\text{Beta}(5,\ 297)$ · 2 + 3, 200 + 97

**Answer.** Beta(5, 297).

### #85 Disc2 P2

paths:: 3.2.d.iii · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved  [prep:: ]

**Asks.** n = 100 normal, sd 2, normal prior. Show the posterior sd is below 1/5 however large the prior sd.

**Given.**
- sigma = 2, n = 100; prior variance v0^2 arbitrary

**Cues.**
- "no matter how large the prior sd" → a bound on v1^2 uniform in v0^2

**Cue system.** posterior variance formula, then drop a positive term from the denominator

**Paths.** `3.2.d.iii` Conjugate update: Normal-Normal: mu1=(s2 mu0+n v0 xbar)/(s2+n v0), v1=s2 v0/(s2+n v0); structure: weighted average, limit as n grows, or a bound

**Equation chain.**
- **E0** $v_1^2=\frac{\sigma^2v_0^2}{\sigma^2+nv_0^2}$ · template 3.2.d
- **E1** $=\frac{4v_0^2}{4+100v_0^2}<\frac{4v_0^2}{100v_0^2}=\frac1{25}$ · drop the 4
- **E2** $v_1<\frac15$ · root

**Answer.** v1^2 < sigma^2/n = 1/25, so v1 < 1/5.

### #86 Disc2 P4

paths:: 3.2.a.iii, 3.3.a · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved  [prep:: ]

**Asks.** Bernoulli data, Beta prior with mean mu0. Show the posterior mean is gamma_n Xbar + (1 - gamma_n) mu0, and gamma_n -> 1.

**Given.**
- prior Beta(alpha, beta), mu0 = alpha/(alpha + beta)

**Cues.**
- "weighted average" form → split the posterior mean into data part and prior part

**Cue system.** posterior mean, then rewrite with xbar and mu0

**Paths.** `3.2.a.iii` Conjugate update: Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); structure: weighted average, limit as n grows, or a bound; `3.3.a` Bayes estimator: squared error: posterior mean

**Equation chain.**
- **E0** $E(\theta\mid x)=\frac{\alpha+\sum x_i}{\alpha+\beta+n}$ · template 3.2.a
- **E1** $=\frac{n}{\alpha+\beta+n}\bar x+\frac{\alpha+\beta}{\alpha+\beta+n}\cdot\frac{\alpha}{\alpha+\beta}$ · split
- **E2** $\gamma_n=\frac{n}{\alpha+\beta+n}\to1$ · as n grows

**Answer.** gamma_n = n/(alpha + beta + n), which tends to 1.

### #87 Evening Bicycle Repairs

paths:: 3.2.b.i, 3.3.a · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved [[Evening Bicycle Repairs]] [prep:: ]

**Asks.** Prior Gamma(8, 2); five evenings 3, 6, 4, 7, 5 (sum 25). Posterior and its mean.

**Given.**
- alpha = 8, beta = 2; n = 5; sum = 25

**Cues.**
- counts + Gamma prior → Gamma-Poisson

**Cue system.** add the sum to alpha, n to beta

**Paths.** `3.2.b.i` Conjugate update: Gamma-Poisson: Gamma(alpha+sum x, beta+n); forward: posterior from prior and data; `3.3.a` Bayes estimator: squared error: posterior mean

**Equation chain.**
- **E0** $\text{Gamma}(\alpha+\sum x,\ \beta+n)$ · template 3.2.b
- **E1** $\text{Gamma}(33,7)$ · 8 + 25, 2 + 5
- **E2** $E=\frac{33}{7}=4.71$ · mean

**Answer.** Gamma(33, 7), mean 4.71.

### #88 Fluorescent Lamp Posterior

paths:: 3.1.b, 3.2.c.i · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved [[Fluorescent Lamp Posterior]] [prep:: ]

**Asks.** 5 lamp lifetimes, sum 16178, Exponential(theta), prior Gamma(4, 20000). Posterior without integrating.

**Given.**
- n = 5, sum = 16178; alpha = 4, beta = 20000

**Cues.**
- exponential data + Gamma prior → Gamma kernel; add n to alpha, sum to beta

**Cue system.** multiply, drop constants, read the kernel

**Paths.** `3.1.b` Posterior by kernel matching: Gamma kernel; `3.2.c.i` Conjugate update: Gamma-Exponential: Gamma(alpha+n, beta+sum x); forward: posterior from prior and data

**Equation chain.**
- **E0** $\pi(\theta\mid x)\propto\theta^ne^{-\theta\sum x}\cdot\theta^{3}e^{-20000\theta}$ · template 3.1
- **E1** $=\theta^{8}e^{-36178\theta}$ · collect
- **E2** $\text{Gamma}(9,\ 36178)$ · kernel

**Answer.** Gamma(9, 36178).

### #89 HW2 P1

paths:: 3.2.b.iii, 3.3.a · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved  [prep:: ]

**Asks.** Poisson data, Gamma prior with mean mu0. Show the posterior mean is gamma_n Xbar + (1 - gamma_n) mu0 with gamma_n -> 1.

**Given.**
- prior Gamma(alpha, beta), mu0 = alpha/beta

**Cues.**
- "weighted average" → split the posterior mean

**Cue system.** Gamma-Poisson posterior mean, rewrite

**Paths.** `3.2.b.iii` Conjugate update: Gamma-Poisson: Gamma(alpha+sum x, beta+n); structure: weighted average, limit as n grows, or a bound; `3.3.a` Bayes estimator: squared error: posterior mean

**Equation chain.**
- **E0** $E(\theta\mid x)=\frac{\alpha+\sum x_i}{\beta+n}$ · template 3.2.b
- **E1** $=\frac{n}{\beta+n}\bar x+\frac{\beta}{\beta+n}\cdot\frac{\alpha}{\beta}$ · split
- **E2** $\gamma_n=\frac n{\beta+n}\to1$ · as n grows

**Answer.** gamma_n = n/(beta + n).

### #90 HW2 P3

paths:: 3.2.d.ii · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved  [prep:: ]

**Asks.** Normal, variance 1, n = 22, xbar = 32; posterior N(30, 1/30). What was the prior?

**Given.**
- sigma^2 = 1, n = 22, xbar = 32; mu1 = 30, v1^2 = 1/30

**Cues.**
- posterior known, prior unknown → run the Normal-Normal formulas backwards

**Cue system.** precisions add => prior precision; weighted mean => prior mean

**Paths.** `3.2.d.ii` Conjugate update: Normal-Normal: mu1=(s2 mu0+n v0 xbar)/(s2+n v0), v1=s2 v0/(s2+n v0); backward: recover the prior from the posterior

**Equation chain.**
- **E0** $\frac1{v_1^2}=\frac1{v_0^2}+\frac n{\sigma^2},\ \frac{\mu_1}{v_1^2}=\frac{\mu_0}{v_0^2}+\frac{n\bar x}{\sigma^2}$ · template 3.2.d, precision form
- **E1** $30=\frac1{v_0^2}+22\Rightarrow v_0^2=\frac18$ · prior precision 8
- **E2** $30(30)=8\mu_0+22(32)\Rightarrow\mu_0=\frac{900-704}{8}=24.5$ · prior mean

**Answer.** Prior N(24.5, 1/8).

### #91 Reusable Container Participation

paths:: 3.2.a.i, 3.3.a · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved [[Reusable Container Participation]] [prep:: ]

**Asks.** Prior Beta(5, 5); 21 of 30 would participate. Posterior and mean.

**Given.**
- alpha = beta = 5; 21 of 30

**Cues.**
- proportion + Beta prior

**Cue system.** Beta-Bernoulli update

**Paths.** `3.2.a.i` Conjugate update: Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); forward: posterior from prior and data; `3.3.a` Bayes estimator: squared error: posterior mean

**Equation chain.**
- **E0** $\text{Beta}(\alpha+\sum x,\ \beta+n-\sum x)$ · template 3.2.a
- **E1** $\text{Beta}(26,14)$ · 5 + 21, 5 + 9
- **E2** $E=\frac{26}{40}=0.65$ · mean

**Answer.** Beta(26, 14), mean 0.65.

### #92 Store Arrivals Posterior

paths:: 3.2.b.i · steps:: 3 · tier:: C · score:: 2.7
- [ ] solved [[Store Arrivals Posterior]] [prep:: ]

**Asks.** Poisson arrivals, prior Gamma(3, 2); X = 3 in one hour. Posterior, prior variance, posterior variance.

**Given.**
- alpha = 3, beta = 2; n = 1; x = 3

**Cues.**
- Gamma-Poisson

**Cue system.** update; Gamma variance alpha/beta^2

**Paths.** `3.2.b.i` Conjugate update: Gamma-Poisson: Gamma(alpha+sum x, beta+n); forward: posterior from prior and data

**Equation chain.**
- **E0** $\text{Gamma}(\alpha+\sum x,\ \beta+n)$ · template 3.2.b
- **E1** $\text{Gamma}(6,3)$ · 3 + 3, 2 + 1
- **E2** $\operatorname{Var}_{prior}=\frac3{4}=0.75,\ \operatorname{Var}_{post}=\frac69=0.667$ · alpha/beta^2

**Answer.** Gamma(6, 3); variance 0.75 to 0.667.

### #93 Service Times Simple Bayes Test

paths:: 9.1.a · steps:: 2 · tier:: B · score:: 2.5
- [ ] solved [[Service Times Simple Bayes Test]] [prep:: ]

**Asks.** Two service-time models, prior probabilities 1/2 each, cost ratio w1/w0 = 1. Bayes decision rule.

**Given.**
- xi0 = xi1 = 1/2; w0 = w1

**Cues.**
- two models with prior weights and costs → simple-vs-simple Bayes test

**Cue system.** reject H0 iff w0 xi0 f0(x) < w1 xi1 f1(x)

**Paths.** `9.1.a` Bayes test with costs: simple vs simple: compare weighted likelihoods

**Equation chain.**
- **E0** $\text{reject }H_0\iff P(H_0\mid x)\le\frac{w_1}{w_0+w_1}\iff w_0\xi_0f_0(x)<w_1\xi_1f_1(x)$ · template 9.1
- **E1** $\xi_0=\xi_1,\ w_0=w_1\Rightarrow\text{reject iff }\frac{f_1(x)}{f_0(x)}>1$ · cancel

**Answer.** Choose f1 (reject H0) iff f1(x)/f0(x) > 1.

### #94 Disc3 P4

paths:: 4.1.a, 4.4.b · steps:: 4 · tier:: C · score:: 2.3
- [ ] solved  [prep:: ]

**Asks.** Exponential(lambda) sample. MLE of the median.

**Given.**
- X_i iid Exponential(lambda)

**Cues.**
- "MLE of the median" → MLE of lambda, then invariance

**Cue system.** solve F(m) = 1/2 for the median, plug in lambda-hat

**Paths.** `4.1.a` Calculus MLE: one parameter; `4.4.b` Invariance: MLE of g(theta): quantile or median of the fitted distribution

**Equation chain.**
- **E0** $\widehat{g(\lambda)}=g(\hat\lambda)$ · template 4.4
- **E1** $\hat\lambda=\frac1{\bar X}$ · 4.1.a
- **E2** $1-e^{-\lambda m}=\tfrac12\Rightarrow m=\frac{\ln2}{\lambda}$ · median
- **E3** $\hat m=\bar X\ln2$ · invariance

**Answer.** Xbar ln 2.

### #95 Disc3 P5

paths:: 4.1.b, 4.4.b · steps:: 3 · tier:: C · score:: 2.3
- [ ] solved  [prep:: ]

**Asks.** Normal, mu and sigma^2 unknown. MLE of the 0.95 quantile.

**Given.**
- X_i iid N(mu, sigma^2)

**Cues.**
- "MLE of the quantile" → quantile formula + invariance

**Cue system.** a = mu + z_{0.95} sigma, plug in the two MLEs

**Paths.** `4.1.b` Calculus MLE: two parameters (set both partial derivatives to 0); `4.4.b` Invariance: MLE of g(theta): quantile or median of the fitted distribution

**Equation chain.**
- **E0** $\widehat{g(\mu,\sigma)}=g(\hat\mu,\hat\sigma)$ · template 4.4
- **E1** $P(X<a)=0.95\Rightarrow a=\mu+1.645\sigma$ · standardize
- **E2** $\hat a=\bar X+1.645\sqrt{\tfrac1n\sum(X_i-\bar X)^2}$ · MLEs (Disc3 P1)

**Answer.** Xbar + 1.645 sigma-hat, with sigma-hat dividing by n.

### #96 Derivation of the t Distribution PDF

paths:: 5.6.d · steps:: 3 · tier:: C · score:: 2.3
- [ ] solved [[Derivation of the t Distribution PDF]] [prep:: ]

**Asks.** To derive the t pdf, transform (Y, Z) to (X, W) with Z = X (W/m)^{1/2}, Y = W. Jacobian?

**Given.**
- Z ~ N(0, 1), Y ~ chi-square_m independent

**Cues.**
- change of variables for a joint density → Jacobian determinant

**Cue system.** partial derivatives of (Z, Y) in (X, W)

**Paths.** `5.6.d` Build or use a t variable: derive the t pdf (Tier D)

**Equation chain.**
- **E0** $J=\left|\frac{\partial(z,y)}{\partial(x,w)}\right|$ · change of variables
- **E1** $\frac{\partial z}{\partial x}=(w/m)^{1/2},\ \frac{\partial y}{\partial x}=0,\ \frac{\partial y}{\partial w}=1$ · entries
- **E2** $J=(w/m)^{1/2}$ · triangular determinant

**Answer.** (w/m)^{1/2}; then integrate w out to get the t pdf.

### #97 Rain from Seeded Clouds, t Quantile

paths:: 5.6.b · steps:: 3 · tier:: C · score:: 2.3
- [ ] solved [[Rain from Seeded Clouds, t Quantile]] [prep:: ]

**Asks.** n = 26, U = sqrt(n)(Xbar - mu)/sigma-check ~ t_25, 0.9 quantile 1.316. Find c with P(Xbar <= mu + c sigma-check) = 0.9.

**Given.**
- n = 26; t_{25, 0.9} = 1.316

**Cues.**
- probability about Xbar with an estimated sigma → convert to U ~ t_25

**Cue system.** rewrite the event as U <= c sqrt(n)

**Paths.** `5.6.b` Build or use a t variable: probability, percentile or quantile from the t table

**Equation chain.**
- **E0** $U=\frac{\sqrt n(\bar X-\mu)}{\check\sigma}\sim t_{25}$ · template 5.6
- **E1** $\bar X\le\mu+c\check\sigma\iff U\le c\sqrt{26}$ · rewrite
- **E2** $c\sqrt{26}=1.316\Rightarrow c=0.2581$ · solve

**Answer.** c = 0.258.

### #98 Disc3 P1

paths:: 4.1.b · steps:: 3 · tier:: C · score:: 2.1
- [ ] solved  [prep:: ]

**Asks.** Normal sample, mu and sigma^2 unknown. MLEs.

**Given.**
- X_i iid N(mu, sigma^2)

**Cues.**
- two unknown parameters → two partial derivatives

**Cue system.** log-likelihood, d/dmu = 0, then d/dsigma^2 = 0

**Paths.** `4.1.b` Calculus MLE: two parameters (set both partial derivatives to 0)

**Equation chain.**
- **E0** $\ell(\mu,\sigma^2)=-\tfrac n2\log(2\pi\sigma^2)-\frac{\sum(x_i-\mu)^2}{2\sigma^2}$ · template 4.1
- **E1** $\partial_\mu\ell=\frac{\sum(x_i-\mu)}{\sigma^2}=0\Rightarrow\hat\mu=\bar x$ · mean
- **E2** $\partial_{\sigma^2}\ell=-\frac n{2\sigma^2}+\frac{\sum(x_i-\mu)^2}{2\sigma^4}=0\Rightarrow\hat\sigma^2=\tfrac1n\sum(x_i-\bar x)^2$ · variance

**Answer.** mu-hat = Xbar, sigma-hat^2 = (1/n) sum (X_i - Xbar)^2.

### #99 Disc3 P2

paths:: 4.1.a · steps:: 3 · tier:: C · score:: 2.1
- [ ] solved  [prep:: ]

**Asks.** f(x given theta) = theta / x^{theta+1}, x > 1. MLE of theta.

**Given.**
- theta > 0, support x > 1 (does not depend on theta)

**Cues.**
- smooth pdf, fixed support → calculus MLE

**Cue system.** log-likelihood, derivative, solve

**Paths.** `4.1.a` Calculus MLE: one parameter

**Equation chain.**
- **E0** $\ell(\theta)=n\log\theta-(\theta+1)\sum\log x_i$ · template 4.1
- **E1** $\ell^\prime=\frac n\theta-\sum\log x_i=0$ · derivative
- **E2** $\hat\theta=\frac{n}{\sum\log x_i}$ · solve; second derivative -n/theta^2 < 0

**Answer.** n / sum log x_i.

### #100 Disease Test MLE

paths:: 4.3 · steps:: 3 · tier:: C · score:: 2.1
- [ ] solved [[Disease Test MLE]] [prep:: ]

**Asks.** Theta = {0.1, 0.9}, f(x given theta) = theta^x (1 - theta)^{1 - x}. MLE as a function of X.

**Given.**
- two allowed values; one Bernoulli observation

**Cues.**
- parameter space is a list → compare L at each value

**Cue system.** evaluate L at 0.1 and 0.9 for X = 0 and X = 1

**Paths.** `4.3` Finite parameter space

**Equation chain.**
- **E0** $\hat\theta=\arg\max_{\theta\in\{0.1,0.9\}}L(\theta)$ · template 4.3
- **E1** $X=0:\ L(0.1)=0.9>L(0.9)=0.1\Rightarrow\hat\theta=0.1$ · compare
- **E2** $X=1:\ L(0.9)=0.9>L(0.1)=0.1\Rightarrow\hat\theta=0.9$ · compare

**Answer.** 0.1 if X = 0, 0.9 if X = 1.

### #101 HW2 P5

paths:: 4.1.a, 2.1.b.i · steps:: 3 · tier:: C · score:: 2.1
- [ ] solved  [prep:: ]

**Asks.** f(x given theta) = (1/theta^2) x e^{-x/theta}, x > 0; data 2, 3, 4. MLE.

**Given.**
- n = 3, sum = 9

**Cues.**
- smooth pdf, fixed support → calculus MLE

**Cue system.** log-likelihood, derivative, solve

**Paths.** `4.1.a` Calculus MLE: one parameter; `2.1.b.i` Write the likelihood: continuous family; write L

**Equation chain.**
- **E0** $\ell(\theta)=-2n\log\theta+\sum\log x_i-\frac{\sum x_i}{\theta}$ · template 4.1
- **E1** $\ell^\prime=-\frac{2n}\theta+\frac{\sum x_i}{\theta^2}=0$ · derivative
- **E2** $\hat\theta=\frac{\sum x_i}{2n}=\frac96=1.5$ · solve

**Answer.** 1.5.

### #102 HW2 P6

paths:: 4.1.a, 2.1.a.i · steps:: 3 · tier:: C · score:: 2.1
- [ ] solved  [prep:: ]

**Asks.** f(x given theta) = (1 - theta)^x theta. MLE of theta from n observations.

**Given.**
- 0 < theta < 1

**Cues.**
- geometric-type pmf → calculus MLE

**Cue system.** log-likelihood, derivative, solve

**Paths.** `4.1.a` Calculus MLE: one parameter; `2.1.a.i` Write the likelihood: discrete family; write L

**Equation chain.**
- **E0** $\ell(\theta)=n\log\theta+\sum x_i\log(1-\theta)$ · template 4.1
- **E1** $\ell^\prime=\frac n\theta-\frac{\sum x_i}{1-\theta}=0$ · derivative
- **E2** $\hat\theta=\frac{n}{n+\sum x_i}=\frac1{1+\bar x}$ · solve

**Answer.** 1/(1 + Xbar).

### #103 MLE for Exponential Lifetimes

paths:: 4.1.a · steps:: 2 · tier:: C · score:: 2.1
- [ ] solved [[MLE for Exponential Lifetimes]] [prep:: ]

**Asks.** Lifetimes 3, 1.5, 2.1, Exponential(theta). MLE.

**Given.**
- n = 3, sum = 6.6

**Cues.**
- exponential → thetahat = n / sum

**Cue system.** log-likelihood, derivative

**Paths.** `4.1.a` Calculus MLE: one parameter

**Equation chain.**
- **E0** $\ell(\theta)=3\log\theta-6.6\theta$ · template 4.1
- **E1** $\frac3\theta-6.6=0\Rightarrow\hat\theta=\frac3{6.6}=0.455$ · solve; second derivative negative

**Answer.** 0.455.

### #104 Coin Prior (Fair or Two-Headed)

paths:: 2.2.c · steps:: 1 · tier:: C · score:: 2.0
- [ ] solved [[Coin Prior (Fair or Two-Headed)]] [prep:: ]

**Asks.** Coin is fair or two-headed. Prior for theta = P(heads).

**Given.**
- theta is 0.5 or 1

**Cues.**
- only two possible values → discrete prior

**Cue system.** put mass on the two points

**Paths.** `2.2.c` Build or judge a prior: discrete prior on the listed values

**Equation chain.**
- **E0** $\pi(0.5)=\pi(1)=\tfrac12$ · two-point prior (equal plausibility)

**Answer.** Two-point prior, e.g. 1/2 each.

### #105 Defective iPhones Uniform Prior

paths:: 2.2.d · steps:: 1 · tier:: C · score:: 2.0
- [ ] solved [[Defective iPhones Uniform Prior]] [prep:: ]

**Asks.** No prior information about a defect proportion. Prior?

**Given.**
- theta in [0, 1]

**Cues.**
- "no prior information" on a proportion → flat

**Cue system.** Uniform(0, 1) = Beta(1, 1)

**Paths.** `2.2.d` Build or judge a prior: no information: Uniform(0,1)=Beta(1,1)

**Equation chain.**
- **E0** $\pi(\theta)=1,\ 0\le\theta\le1$ · Uniform(0, 1)

**Answer.** Uniform(0, 1).

### #106 Disc1 P1

paths:: 2.2.b · steps:: 4 · tier:: C · score:: 2.0
- [ ] solved  [prep:: ]

**Asks.** Beta prior with mean 1/3 and variance 1/45. Prior pdf.

**Given.**
- m = 1/3, v = 1/45

**Cues.**
- Beta from mean and variance → s = alpha + beta from the variance

**Cue system.** s + 1 = m(1 - m)/v, then alpha = m s

**Paths.** `2.2.b` Build or judge a prior: Beta from mean m and variance v: alpha+beta=m(1-m)/v - 1

**Equation chain.**
- **E0** $\frac{\alpha}{\alpha+\beta}=m,\ \frac{m(1-m)}{\alpha+\beta+1}=v$ · template 2.2.b
- **E1** $\alpha+\beta+1=\frac{2/9}{1/45}=10\Rightarrow\alpha+\beta=9$ · solve
- **E2** $\alpha=3,\ \beta=6$ · alpha = m s
- **E3** $\pi(\theta)=\frac{\Gamma(9)}{\Gamma(3)\Gamma(6)}\theta^2(1-\theta)^5=168\,\theta^2(1-\theta)^5$ · pdf

**Answer.** 168 theta^2 (1 - theta)^5 on [0, 1].

### #107 Disc1 P3

paths:: 2.2.e · steps:: 2 · tier:: C · score:: 2.0
- [ ] solved  [prep:: ]

**Asks.** Rate lambda of study times; a friend suggests Uniform[0, 10] for lambda. Reasonable?

**Given.**
- lambda in (0, infinity)

**Cues.**
- "is this reasonable" → compare the prior support with the parameter space

**Cue system.** Uniform[0, 10] excludes lambda > 10 and gives density at 0

**Paths.** `2.2.e` Build or judge a prior: judge a prior: its support must equal Theta

**Equation chain.**
- **E0** $\text{supp}(\pi)\overset?=\Theta=(0,\infty)$ · template 2.2.e
- **E1** $\text{supp}=[0,10]\ne(0,\infty)$ · rules out lambda > 10 forever

**Answer.** Only if you are sure lambda <= 10 (mean time >= 0.1 h); otherwise no, since no data can move the posterior above 10. A Gamma prior is the natural choice.

### #108 Disc1 P4

paths:: 2.2.c · steps:: 1 · tier:: C · score:: 2.0
- [ ] solved  [prep:: ]

**Asks.** Defect proportion is 0.1 or 0.2. A reasonable prior.

**Given.**
- p in {0.1, 0.2}

**Cues.**
- two possible values → discrete prior

**Cue system.** point masses

**Paths.** `2.2.c` Build or judge a prior: discrete prior on the listed values

**Equation chain.**
- **E0** $\pi(0.1)=\pi(0.2)=\tfrac12$ · two-point prior

**Answer.** pi(0.1) = pi(0.2) = 1/2 (or any weights summing to 1).

### #109 HW1 P1

paths:: 2.2.a · steps:: 3 · tier:: C · score:: 2.0
- [ ] solved  [prep:: ]

**Asks.** Gamma prior with mean 5 and variance 2. Prior pdf.

**Given.**
- m = 5, v = 2

**Cues.**
- Gamma from mean and variance

**Cue system.** beta = m/v, alpha = m beta

**Paths.** `2.2.a` Build or judge a prior: Gamma from mean m and variance v: beta=m/v, alpha=m beta

**Equation chain.**
- **E0** $\frac\alpha\beta=m,\ \frac\alpha{\beta^2}=v$ · template 2.2.a
- **E1** $\beta=\frac52=2.5,\ \alpha=5(2.5)=12.5$ · solve
- **E2** $\pi(\theta)=\frac{2.5^{12.5}}{\Gamma(12.5)}\theta^{11.5}e^{-2.5\theta},\ \theta>0$ · pdf

**Answer.** Gamma(12.5, 2.5).

### #110 HW1 P2

paths:: 2.2.b · steps:: 4 · tier:: C · score:: 2.0
- [ ] solved  [prep:: ]

**Asks.** Beta prior with mean 2/3 and variance 1/48. Prior pdf.

**Given.**
- m = 2/3, v = 1/48

**Cues.**
- Beta from mean and variance

**Cue system.** alpha + beta + 1 = m(1 - m)/v

**Paths.** `2.2.b` Build or judge a prior: Beta from mean m and variance v: alpha+beta=m(1-m)/v - 1

**Equation chain.**
- **E0** $\frac{\alpha}{\alpha+\beta}=m,\ \frac{m(1-m)}{\alpha+\beta+1}=v$ · template 2.2.b
- **E1** $\alpha+\beta+1=\frac{2/9}{1/48}=\frac{32}{3}\Rightarrow\alpha+\beta=\frac{29}3$ · solve
- **E2** $\alpha=\frac23\cdot\frac{29}3=\frac{58}9,\ \beta=\frac{29}9$ · split
- **E3** $\pi(\theta)=\frac{\Gamma(29/3)}{\Gamma(58/9)\Gamma(29/9)}\theta^{49/9}(1-\theta)^{20/9}$ · pdf

**Answer.** Beta(58/9, 29/9), about Beta(6.44, 3.22).

### #111 HW1 P5

paths:: 2.2.e · steps:: 2 · tier:: C · score:: 2.0
- [ ] solved  [prep:: ]

**Asks.** Poisson household size mean lambda; friend suggests Normal(1, 10) prior. Reasonable?

**Given.**
- lambda > 0

**Cues.**
- "is this reasonable" → support check

**Cue system.** a normal prior puts mass on negative lambda

**Paths.** `2.2.e` Build or judge a prior: judge a prior: its support must equal Theta

**Equation chain.**
- **E0** $\text{supp}(\pi)\overset?=(0,\infty)$ · template 2.2.e
- **E1** $P(\lambda<0)=\Phi\left(\frac{0-1}{\sqrt{10}}\right)=\Phi(-0.32)\approx0.38$ · mass on impossible values

**Answer.** No: 38% of the prior mass is on negative lambda (and mean 1 person is low). Use a Gamma prior.

### #112 Lamp Lifetime Gamma Prior

paths:: 2.2.a · steps:: 2 · tier:: C · score:: 2.0
- [ ] solved [[Lamp Lifetime Gamma Prior]] [prep:: ]

**Asks.** Gamma prior with mean 0.0002 and sd 0.0001. alpha, beta.

**Given.**
- m = 0.0002, v = 1e-8

**Cues.**
- Gamma from mean and sd

**Cue system.** beta = m/v, alpha = m beta

**Paths.** `2.2.a` Build or judge a prior: Gamma from mean m and variance v: beta=m/v, alpha=m beta

**Equation chain.**
- **E0** $\beta=\frac mv,\ \alpha=m\beta$ · template 2.2.a
- **E1** $\beta=\frac{0.0002}{10^{-8}}=20000,\ \alpha=4$ · solve

**Answer.** Gamma(4, 20000).

### #113 Disc4 P1

paths:: 5.7.c, 5.2.iii · steps:: 3 · tier:: C · score:: 2.0
- [ ] solved  [prep:: ]

**Asks.** Uniform[0, theta]. Smallest n with P(|max X_i - theta| <= 0.1 theta) >= 0.95.

**Given.**
- X_i iid Uniform[0, theta]

**Cues.**
- max is always <= theta → one-sided event Y >= 0.9 theta

**Cue system.** max CDF, then solve 0.9^n <= 0.05 by logs

**Paths.** `5.7.c` Sample size from a sampling distribution: Uniform max: 1-0.9^n; `5.2.iii` Distribution of the maximum: a probability statement about the max

**Equation chain.**
- **E0** $P(Y\ge0.9\theta)=1-0.9^n$ · template 5.7.c
- **E1** $1-0.9^n\ge0.95\iff0.9^n\le0.05$ · rearrange
- **E2** $n\ge\frac{\ln0.05}{\ln0.9}=28.43$ · logs flip (ln 0.9 < 0)

**Answer.** n = 29.

### #114 Disc3 P3

paths:: 4.2.b · steps:: 2 · tier:: C · score:: 1.6
- [ ] solved  [prep:: ]

**Asks.** Uniform[theta1, theta2], both unknown. MLEs.

**Given.**
- X_i iid Uniform[theta1, theta2]

**Cues.**
- support depends on both parameters → boundary MLE

**Cue system.** L = (theta2 - theta1)^{-n} on theta1 <= min, theta2 >= max; shrink the interval

**Paths.** `4.2.b` Support-boundary MLE (no derivative): both endpoints: (min X, max X)

**Equation chain.**
- **E0** $L=(\theta_2-\theta_1)^{-n}\mathbf 1\{\theta_1\le\min x_i,\ \theta_2\ge\max x_i\}$ · template 4.2
- **E1** $\text{maximize }L\iff\text{minimize }\theta_2-\theta_1\ \text{inside the constraints}$ · monotone

**Answer.** theta1-hat = min X_i, theta2-hat = max X_i.

### #115 Acid Concentration in Cheese Confidence Interval

paths:: 6.1.b.i · steps:: 3 · tier:: C · score:: 1.5
- [ ] solved [[Acid Concentration in Cheese Confidence Interval]] [prep:: ]

**Asks.** n = 10, xbar = 1.379, s = 0.3277. 90% CI for mu.

**Given.**
- n = 10, xbar = 1.379, s = 0.3277; t_{9, 0.95} = 1.833

**Cues.**
- sigma unknown → t, 9 df

**Cue system.** xbar plus or minus t times s/sqrt(n)

**Paths.** `6.1.b.i` Confidence interval for a normal mean: sigma unknown (t); numeric interval

**Equation chain.**
- **E0** $\bar x\pm t_{n-1,1-\alpha/2}\frac{s}{\sqrt n}$ · template 6.1.b
- **E1** $1.833\cdot\frac{0.3277}{\sqrt{10}}=0.190$ · margin
- **E2** $(1.189,\ 1.569)$ · interval

**Answer.** (1.189, 1.569).

### #116 Disc6 P2

paths:: 6.1.a.ii · steps:: 4 · tier:: C · score:: 1.5
- [ ] solved  [prep:: ]

**Asks.** Normal, known sigma. Show (Xbar -/+ Phi^{-1}((1+gamma)/2) sigma/sqrt(n)) is a gamma confidence interval.

**Given.**
- sigma known; gamma = 1 - alpha

**Cues.**
- "show ... is a confidence interval" → coverage probability via the pivot

**Cue system.** pivot Z, two-sided probability, rearrange around mu

**Paths.** `6.1.a.ii` Confidence interval for a normal mean: sigma known (z); derive or prove the coverage

**Equation chain.**
- **E0** $Z=\frac{\sqrt n(\bar X-\mu)}{\sigma}\sim N(0,1)$ · pivot
- **E1** $P(-a\le Z\le a)=2\Phi(a)-1,\ a=\Phi^{-1}\left(\tfrac{1+\gamma}2\right)$ · symmetry
- **E2** $2\Phi(a)-1=\gamma$ · definition of a
- **E3** $-a\le Z\le a\iff\bar X-a\tfrac{\sigma}{\sqrt n}\le\mu\le\bar X+a\tfrac{\sigma}{\sqrt n}$ · rearrange

**Answer.** Coverage is exactly gamma.

### #117 HW4 P3

paths:: 6.1.b.i · steps:: 4 · tier:: C · score:: 1.5
- [ ] solved  [prep:: ]

**Asks.** n = 8 normal: 3.1, 3.5, 2.6, 3.4, 3.8, 3.0, 2.9, 2.2. 90%, 95%, 99% CIs for mu.

**Given.**
- raw data; sigma unknown

**Cues.**
- sigma unknown → t with 7 df; three levels => three quantiles

**Cue system.** xbar, s, SE once; then t_{7, 0.95}, t_{7, 0.975}, t_{7, 0.995}

**Paths.** `6.1.b.i` Confidence interval for a normal mean: sigma unknown (t); numeric interval

**Equation chain.**
- **E0** $\bar x\pm t_{7,1-\alpha/2}\frac{s}{\sqrt8}$ · template 6.1.b
- **E1** $\bar x=3.0625,\ s^2=\frac{76.87-8(3.0625)^2}{7}=0.2627,\ s=0.5125$ · summaries
- **E2** $SE=0.1812;\ t=1.895,\ 2.365,\ 3.499$ · quantiles
- **E3** $(2.719,3.406),\ (2.634,3.491),\ (2.428,3.697)$ · intervals

**Answer.** 90% (2.719, 3.406); 95% (2.634, 3.491); 99% (2.428, 3.697).

### #118 L11 Ex2.1

paths:: 6.1.a.i · steps:: 2 · tier:: C · score:: 1.5
- [ ] solved  [prep:: ]

**Asks.** n = 26 February rainfalls, xbar = 1.3, known variance 1/4. 95% CI.

**Given.**
- n = 26, xbar = 1.3, sigma = 0.5

**Cues.**
- "variance of 1/4" known → z interval

**Cue system.** xbar plus or minus 1.96 sigma/sqrt(n)

**Paths.** `6.1.a.i` Confidence interval for a normal mean: sigma known (z); numeric interval

**Equation chain.**
- **E0** $\bar x\pm z_{0.975}\frac\sigma{\sqrt n}$ · template 6.1.a
- **E1** $1.96\cdot\frac{0.5}{\sqrt{26}}=0.192$ · margin

**Answer.** (1.108, 1.492).

### #119 L11 Ex2.2

paths:: 6.1.b.i · steps:: 2 · tier:: C · score:: 1.5
- [ ] solved  [prep:: ]

**Asks.** n = 26, xbar = 1.3, S^2 = 0.45, variance unknown. 95% CI.

**Given.**
- n = 26, xbar = 1.3, s = 0.6708; t_{25, 0.975} = 2.060

**Cues.**
- variance unknown → t, 25 df

**Cue system.** xbar plus or minus t s/sqrt(n)

**Paths.** `6.1.b.i` Confidence interval for a normal mean: sigma unknown (t); numeric interval

**Equation chain.**
- **E0** $\bar x\pm t_{25,0.975}\frac s{\sqrt n}$ · template 6.1.b
- **E1** $2.060\cdot\frac{0.6708}{\sqrt{26}}=0.271$ · margin

**Answer.** (1.029, 1.571). Wider than Ex2.1 because t > z and s > sigma.

### #120 Rain from Seeded Clouds Confidence Interval

paths:: 6.1.b.i · steps:: 2 · tier:: C · score:: 1.5
- [ ] solved [[Rain from Seeded Clouds Confidence Interval]] [prep:: ]

**Asks.** n = 26, xbar = 5.134, s = 1.600. 95% CI for mu.

**Given.**
- t_{25, 0.975} = 2.060

**Cues.**
- sigma unknown → t

**Cue system.** t interval

**Paths.** `6.1.b.i` Confidence interval for a normal mean: sigma unknown (t); numeric interval

**Equation chain.**
- **E0** $\bar x\pm t_{25,0.975}\frac s{\sqrt n}$ · template 6.1.b
- **E1** $2.060\cdot\frac{1.600}{\sqrt{26}}=0.646$ · margin

**Answer.** (4.488, 5.780).

### #121 Disc5 P3

paths:: 5.3.a · steps:: 3 · tier:: C · score:: 1.2
- [ ] solved  [prep:: ]

**Asks.** X_1..X_6 iid N(0, 1), Y = (X1 + X2 + X3)^2 + (X4 + X5 + X6)^2. Find c so cY is chi-square.

**Given.**
- six independent standard normals

**Cues.**
- squares of SUMS of normals → standardize each sum first

**Cue system.** each sum is N(0, 3); divide by 3 to get two squared standard normals

**Paths.** `5.3.a` Build or use a chi-square variable: find c and df so cY is chi-square

**Equation chain.**
- **E0** $\sum_{j=1}^m Z_j^2\sim\chi^2_m$ · template 5.3
- **E1** $X_1+X_2+X_3\sim N(0,3)\Rightarrow Z_1=\frac{X_1+X_2+X_3}{\sqrt3}$ · standardize
- **E2** $\frac Y3=Z_1^2+Z_2^2\sim\chi^2_2$ · independent: no shared X

**Answer.** c = 1/3, chi-square with 2 df.

### #122 Disc5 P5

paths:: 5.4.a.ii, 5.4.b.ii · steps:: 4 · tier:: C · score:: 1.2
- [ ] solved  [prep:: ]

**Asks.** n = 16 normal. (a) P(sigma^2/2 <= (1/n) sum (X_i - mu)^2 <= 2 sigma^2). (b) Same with Xbar in place of mu.

**Given.**
- n = 16

**Cues.**
- (a) true mean → 16 df; (b) Xbar => 15 df

**Cue system.** multiply through by n/sigma^2 = 16/sigma^2, read two chi-square rows

**Paths.** `5.4.a.ii` Variance estimator to chi-square: mu known (n df); a probability; `5.4.b.ii` Variance estimator to chi-square: mu estimated by Xbar (n-1 df); a probability

**Equation chain.**
- **E0** $\frac{\sum(X_i-\mu)^2}{\sigma^2}\sim\chi^2_{16},\ \frac{\sum(X_i-\bar X)^2}{\sigma^2}\sim\chi^2_{15}$ · template 5.4
- **E1** $\tfrac{\sigma^2}2\le\tfrac1{16}\sum\dots\le2\sigma^2\iff8\le W\le32$ · times 16/sigma^2
- **E2** $\text{(a) }F_{16}(32)-F_{16}(8)\approx0.99-0.05=0.94$ · chi-square_16 row
- **E3** $\text{(b) }F_{15}(32)-F_{15}(8)\approx0.994-0.076=0.92$ · chi-square_15 row

**Answer.** (a) about 0.94; (b) about 0.92.

### #123 Disc6 P1

paths:: 5.6.a · steps:: 3 · tier:: C · score:: 1.2
- [ ] solved  [prep:: ]

**Asks.** X_1..X_5 iid N(0, 1). c so that c(X1 + X2)/sqrt(X3^2 + X4^2 + X5^2) is t.

**Given.**
- five independent standard normals

**Cues.**
- normal over root of a sum of squares → t recipe

**Cue system.** numerator to N(0, 1), denominator chi-square_3 over 3, match constants

**Paths.** `5.6.a` Build or use a t variable: find c and df

**Equation chain.**
- **E0** $\frac Z{\sqrt{Y/m}}\sim t_m$ · template 5.6
- **E1** $Z=\frac{X_1+X_2}{\sqrt2},\ Y=X_3^2+X_4^2+X_5^2\sim\chi^2_3$ · pieces
- **E2** $\frac{Z}{\sqrt{Y/3}}=\sqrt{\tfrac32}\,\frac{X_1+X_2}{\sqrt Y}$ · match

**Answer.** c = sqrt(3/2) = 1.225, t with 3 df.

### #124 HW3 P5

paths:: 5.4.b.iii · steps:: 3 · tier:: C · score:: 1.2
- [ ] solved  [prep:: ]

**Asks.** Normal sample, sigma-hat^2 the (divide by n) sample variance. Smallest n with P(sigma-hat^2/sigma^2 <= 1.5) >= 0.95.

**Given.**
- sigma-hat^2 divides by n

**Cues.**
- ratio sigma-hat^2/sigma^2 → multiply by n: chi-square_{n-1}
- "smallest n" → scan the 0.95 column

**Cue system.** condition 1.5n >= chi-square_{n-1, 0.95}, check rows

**Paths.** `5.4.b.iii` Variance estimator to chi-square: mu estimated by Xbar (n-1 df); the smallest n (scan the table)

**Equation chain.**
- **E0** $\frac{n\hat\sigma^2}{\sigma^2}\sim\chi^2_{n-1}$ · template 5.4.b
- **E1** $P(\chi^2_{n-1}\le1.5n)\ge0.95\iff1.5n\ge\chi^2_{n-1,0.95}$ · rescale
- **E2** $n=20:\ 30<30.14;\quad n=21:\ 31.5\ge31.41$ · scan

**Answer.** n = 21.

### #125 HW4 P1

paths:: 5.6.a · steps:: 3 · tier:: C · score:: 1.2
- [ ] solved  [prep:: ]

**Asks.** X_1..X_6 iid N(0, 1). c so U = c(X1 - X2)/sqrt(X3^2 + ... + X6^2) is t; df?

**Given.**
- six independent standard normals

**Cues.**
- normal over root of sum of squares → t recipe

**Cue system.** X1 - X2 ~ N(0, 2); denominator chi-square_4

**Paths.** `5.6.a` Build or use a t variable: find c and df

**Equation chain.**
- **E0** $\frac Z{\sqrt{Y/m}}\sim t_m$ · template 5.6
- **E1** $Z=\frac{X_1-X_2}{\sqrt2},\ Y=\sum_{j=3}^6X_j^2\sim\chi^2_4$ · pieces (variances add for a difference)
- **E2** $\frac Z{\sqrt{Y/4}}=\frac{2}{\sqrt2}\frac{X_1-X_2}{\sqrt Y}=\sqrt2\frac{X_1-X_2}{\sqrt Y}$ · match

**Answer.** c = sqrt 2, 4 df.

### #126 L8 Ex2.2

paths:: 5.4.a.i, 5.3.c · steps:: 2 · tier:: C · score:: 1.2
- [ ] solved  [prep:: ]

**Asks.** Normal, mu known. Sampling distribution of sigma-hat^2 = (1/n) sum (X_i - mu)^2.

**Given.**
- mu known

**Cues.**
- constant times a chi-square → Gamma

**Cue system.** chi-square_n then the scaling rule

**Paths.** `5.4.a.i` Variance estimator to chi-square: mu known (n df); the distribution; `5.3.c` Build or use a chi-square variable: chi-square to Gamma: cX ~ Gamma(m/2, 1/(2c))

**Equation chain.**
- **E0** $\hat\sigma^2=\frac{\sigma^2}{n}W,\ W\sim\chi^2_n$ · template 5.4.a
- **E1** $cW\sim\text{Gamma}\left(\tfrac n2,\tfrac1{2c}\right)=\text{Gamma}\left(\tfrac n2,\tfrac{n}{2\sigma^2}\right)$ · scaling rule

**Answer.** Gamma(n/2, n/(2 sigma^2)), mean sigma^2.

### #127 Bernoulli Bayes Estimate

paths:: 3.4.b, 3.2.a.i, 3.3.a, 3.3.b · steps:: 3 · tier:: C · score:: 1.0
- [ ] solved [[Bernoulli Bayes Estimate]] [prep:: ]

**Asks.** Improper Beta(0, 0) prior; 22 successes in 40. Squared-error Bayes estimate.

**Given.**
- alpha = beta = 0; n = 40, 22 successes

**Cues.**
- Beta(0, 0) is improper, but the update rule still works
- squared error → posterior mean

**Cue system.** update, then mean (median for absolute error)

**Paths.** `3.4.b` Predictive density and improper priors (Tier D): improper prior to posterior; `3.2.a.i` Conjugate update: Beta-Bernoulli: Beta(alpha+sum x, beta+n-sum x); forward: posterior from prior and data; `3.3.a` Bayes estimator: squared error: posterior mean; `3.3.b` Bayes estimator: absolute error: posterior median

**Equation chain.**
- **E0** $\text{Beta}(\alpha+\sum x,\ \beta+n-\sum x)$ · template 3.2.a
- **E1** $\text{Beta}(22,18)$ · update
- **E2** $E=\frac{22}{40}=0.55$ · mean

**Answer.** 0.55 (posterior median 0.5508 for absolute error).

### #128 Improper Prior for Seeded Cloud Rainfall

paths:: 6.6.b, 3.5.b · steps:: 4 · tier:: C · score:: 0.7
- [ ] solved [[Improper Prior for Seeded Cloud Rainfall]] [prep:: ]

**Asks.** Usual improper prior; n = 26, xbar = 5.134, s_n^2 = 63.96. 95% posterior interval for mu and P(mu > 4 given x).

**Given.**
- n = 26, xbar = 5.134, sum of squares 63.96

**Cues.**
- improper prior on mu and sigma → posterior of mu is a t_{n-1} centred at xbar

**Cue system.** same pivot as the frequentist t interval

**Paths.** `6.6.b` Bayesian interval: improper prior gives the t interval; `3.5.b` Normal-gamma prior, mean and precision unknown (Tier D): marginal t for mu and its interval

**Equation chain.**
- **E0** $U=\left(\frac{\lambda_1\alpha_1}{\beta_1}\right)^{1/2}(\mu-\mu_1)\sim t_{2\alpha_1}$ · template 3.5.b
- **E1** $\mu_1=5.134,\ \lambda_1=26,\ \alpha_1=12.5,\ \beta_1=31.98\Rightarrow U=3.188(\mu-5.134)\sim t_{25}$ · improper-prior posterior
- **E2** $\mu\in5.134\pm\frac{2.060}{3.188}=(4.488,5.780)$ · 95% interval
- **E3** $P(\mu>4\mid x)=1-T_{25}(-3.615)=0.9993$ · tail

**Answer.** (4.488, 5.780), identical to the t interval; P(mu > 4) = 0.9993.

### #129 Mean Time to Failure Estimate

paths:: 3.3.c · steps:: 2 · tier:: C · score:: 0.5
- [ ] solved [[Mean Time to Failure Estimate]] [prep:: ]

**Asks.** Posterior of the failure rate theta is Gamma(4, 8.6). Squared-error Bayes estimate of psi = 1/theta.

**Given.**
- posterior Gamma(4, 8.6)

**Cues.**
- estimate a function of theta under squared error → E[g(theta) given x]

**Cue system.** gamma integral for E[1/theta]

**Paths.** `3.3.c` Bayes estimator: estimate a function g(theta): E[g(theta) given x] by an integral

**Equation chain.**
- **E0** $\hat\psi=E\left[\tfrac1\theta\mid x\right]=\int_0^\infty\theta^{-1}\pi(\theta\mid x)d\theta$ · template 3.3.c
- **E1** $=\frac{\beta}{\alpha-1}=\frac{8.6}{3}$ · gamma integral

**Answer.** 2.867 (not 1 over the posterior mean of theta).

### #130 Next Lamp Lifetime Prediction

paths:: 3.4.a · steps:: 2 · tier:: D · score:: 0.5
- [ ] solved [[Next Lamp Lifetime Prediction]] [prep:: ]

**Asks.** Posterior Gamma(9, 36178). Predictive pdf of the sixth lifetime.

**Given.**
- posterior Gamma(9, 36178); X_6 given theta ~ Exponential(theta)

**Cues.**
- "predict the next observation" → integrate the likelihood against the posterior

**Cue system.** posterior predictive by the gamma integral

**Paths.** `3.4.a` Predictive density and improper priors (Tier D): posterior predictive: integral of f(x_new given theta) times the posterior

**Equation chain.**
- **E0** $f(x_6\mid x)=\int_0^\infty\theta e^{-\theta x_6}\pi(\theta\mid x)d\theta$ · template 3.4.a
- **E1** $=\frac{36178^9}{\Gamma(9)}\int\theta^{9}e^{-\theta(x_6+36178)}d\theta=\frac{9\cdot36178^9}{(x_6+36178)^{10}}$ · gamma integral

**Answer.** 9 (36178^9) / (x_6 + 36178)^10, about 9.555e41/(x_6 + 36178)^10.

### #131 Prussian Army Horsekick Deaths

paths:: 3.4.b, 3.2.b.i · steps:: 2 · tier:: D · score:: 0.5
- [ ] solved [[Prussian Army Horsekick Deaths]] [prep:: ]

**Asks.** 280 Poisson counts summing to 196, improper prior 1/theta. Posterior.

**Given.**
- n = 280, sum = 196; prior proportional to theta^{-1}

**Cues.**
- improper prior theta^{-1} = "Gamma(0, 0)"

**Cue system.** Gamma-Poisson update with alpha = beta = 0

**Paths.** `3.4.b` Predictive density and improper priors (Tier D): improper prior to posterior; `3.2.b.i` Conjugate update: Gamma-Poisson: Gamma(alpha+sum x, beta+n); forward: posterior from prior and data

**Equation chain.**
- **E0** $\pi(\theta\mid x)\propto\theta^{\sum x}e^{-n\theta}\cdot\theta^{-1}$ · template 3.1
- **E1** $=\theta^{196-1}e^{-280\theta}\Rightarrow\text{Gamma}(196,280)$ · kernel

**Answer.** Gamma(196, 280), mean 0.7.

### #132 Disc6 P4

paths:: 6.3.a, 5.3.c · steps:: 4 · tier:: C · score:: 0.5
- [ ] solved  [prep:: ]

**Asks.** Exponential with unknown mean mu. Build a 1 - alpha CI using (1/mu) sum X_i as a pivot.

**Given.**
- X_i iid exponential, mean mu

**Cues.**
- "use ... as a pivotal quantity" → its distribution is free of mu

**Cue system.** pivot ~ Gamma(n, 1); 2 times it is chi-square_{2n}; sandwich and invert

**Paths.** `6.3.a` Interval from another pivot: two-sided via 2 sum X / mu ~ chi-square 2n; `5.3.c` Build or use a chi-square variable: chi-square to Gamma: cX ~ Gamma(m/2, 1/(2c))

**Equation chain.**
- **E0** $Q=\frac1\mu\sum X_i\sim\text{Gamma}(n,1)$ · pivot
- **E1** $2Q\sim\text{Gamma}(n,\tfrac12)=\chi^2_{2n}$ · table-friendly
- **E2** $P\left(\chi^2_{2n,\alpha/2}\le\frac{2\sum X_i}{\mu}\le\chi^2_{2n,1-\alpha/2}\right)=1-\alpha$ · sandwich
- **E3** $\left(\frac{2\sum X_i}{\chi^2_{2n,1-\alpha/2}},\ \frac{2\sum X_i}{\chi^2_{2n,\alpha/2}}\right)$ · invert (flip)

**Answer.** As in E3.

### #133 Electronic Components Upper Confidence Limit

paths:: 6.3.b · steps:: 2 · tier:: C · score:: 0.5
- [ ] solved [[Electronic Components Upper Confidence Limit]] [prep:: ]

**Asks.** theta T ~ Gamma(3, 1) is pivotal for the failure rate. 98% upper confidence limit B.

**Given.**
- pivot theta T ~ Gamma(3, 1); G^{-1}(0.98) = 7.516

**Cues.**
- "upper confidence limit" → one-sided: put all of alpha in one tail

**Cue system.** P(theta T <= g_{0.98}) = 0.98, invert

**Paths.** `6.3.b` Interval from another pivot: one-sided upper limit from a gamma quantile

**Equation chain.**
- **E0** $P(\theta T\le G^{-1}(0.98))=0.98$ · pivot
- **E1** $\theta\le\frac{7.516}{T}$ · divide by T > 0

**Answer.** B = 7.516/T.

### #134 HW4 P5

paths:: 6.2.ii · steps:: 3 · tier:: C · score:: 0.5
- [ ] solved  [prep:: ]

**Asks.** n = 15 bottles, S^2 = 0.0225. 95% CI for sigma^2.

**Given.**
- n = 15, S^2 = 0.0225; chi-square_{14}: 5.629 and 26.12

**Cues.**
- "confidence interval for the variance" → chi-square pivot, 14 df

**Cue system.** sandwich the pivot, invert (flip)

**Paths.** `6.2.ii` Confidence interval for a variance: numeric

**Equation chain.**
- **E0** $\left(\frac{(n-1)s^2}{\chi^2_{n-1,0.975}},\ \frac{(n-1)s^2}{\chi^2_{n-1,0.025}}\right)$ · template 6.2
- **E1** $(n-1)s^2=14(0.0225)=0.315$ · numerator
- **E2** $\left(\frac{0.315}{26.12},\ \frac{0.315}{5.629}\right)=(0.01206,\ 0.05596)$ · divide

**Answer.** (0.0121, 0.0560) cm^4.

### #135 L11 Ex4.1-4.2

paths:: 6.2.i, 6.2.ii · steps:: 3 · tier:: C · score:: 0.5
- [ ] solved  [prep:: ]

**Asks.** (4.1) general 1 - alpha CI for sigma^2; (4.2) n = 26, S^2 = 0.45, 95%.

**Given.**
- n = 26, S^2 = 0.45; chi-square_{25}: 13.12 and 40.65

**Cues.**
- "CI for the variance" → chi-square pivot

**Cue system.** formula, then numbers

**Paths.** `6.2.i` Confidence interval for a variance: general formula; `6.2.ii` Confidence interval for a variance: numeric

**Equation chain.**
- **E0** $\chi^2_{n-1,\alpha/2}\le\frac{(n-1)S^2}{\sigma^2}\le\chi^2_{n-1,1-\alpha/2}$ · pivot sandwich
- **E1** $\left(\frac{(n-1)S^2}{\chi^2_{n-1,1-\alpha/2}},\ \frac{(n-1)S^2}{\chi^2_{n-1,\alpha/2}}\right)$ · 4.1
- **E2** $\left(\frac{11.25}{40.65},\ \frac{11.25}{13.12}\right)=(0.277,0.857)$ · 4.2

**Answer.** (0.277, 0.857).

### #136 Pivotal Quantity for the Exponential MLE

paths:: 5.8.b · steps:: 3 · tier:: C · score:: 0.5
- [ ] solved [[Pivotal Quantity for the Exponential MLE]] [prep:: ]

**Asks.** thetahat = 3/T, theta T ~ Gamma(3, 1). P(|thetahat/theta - 1| < 0.1).

**Given.**
- n = 3; G = Gamma(3, 1) cdf

**Cues.**
- ratio thetahat/theta → 3/(theta T), a function of the pivot

**Cue system.** rewrite the band as a band for theta T

**Paths.** `5.8.b` Distribution of a transformed estimator or pivot ratio: probability that thetahat/theta lands in a band (pivot)

**Equation chain.**
- **E0** $\frac{\hat\theta}{\theta}=\frac{3}{\theta T}$ · pivot form
- **E1** $0.9<\frac3{\theta T}<1.1\iff2.73<\theta T<3.33$ · invert
- **E2** $G(3.33)-G(2.73)=0.134$ · gamma cdf

**Answer.** 0.134.

### #137 Nursing Homes in New Mexico Posterior Interval

paths:: 3.5.a, 3.5.b · steps:: 4 · tier:: C · score:: 0.5
- [ ] solved [[Nursing Homes in New Mexico Posterior Interval]] [prep:: ]

**Asks.** Normal-gamma prior mu0 = 200, lambda0 = 2, alpha0 = 2, beta0 = 6300; n = 18, xbar = 182.17, s_n^2 = 88678.5. 95% posterior interval for mu.

**Given.**
- hyperparameters and data as stated; t_{22, 0.975} = 2.074

**Cues.**
- prior on both mu and sigma → normal-gamma update, marginal t

**Cue system.** update the four hyperparameters, then the t interval for mu

**Paths.** `3.5.a` Normal-gamma prior, mean and precision unknown (Tier D): posterior hyperparameters; `3.5.b` Normal-gamma prior, mean and precision unknown (Tier D): marginal t for mu and its interval

**Equation chain.**
- **E0** $\mu_1=\frac{\lambda_0\mu_0+n\bar x}{\lambda_0+n},\ \lambda_1=\lambda_0+n,\ \alpha_1=\alpha_0+\tfrac n2,\ \beta_1=\beta_0+\tfrac12s_n^2+\frac{n\lambda_0(\bar x-\mu_0)^2}{2(\lambda_0+n)}$ · template 3.5.a
- **E1** $\mu_1=183.95,\ \lambda_1=20,\ \alpha_1=11,\ \beta_1=50925.37$ · update
- **E2** $U=\left(\frac{20\cdot11}{50925.37}\right)^{1/2}(\mu-183.95)=0.0657(\mu-183.95)\sim t_{22}$ · marginal
- **E3** $183.95\pm\frac{2.074}{0.0657}=(152.38,\ 215.52)$ · interval

**Answer.** (152.38, 215.52).

### #138 Disc4 P2

paths:: 5.7.b · steps:: 2 · tier:: C · score:: 0.4
- [ ] solved  [prep:: ]

**Asks.** Normal, variance 4. Smallest n with E|Xbar - mu|^2 <= 0.1.

**Given.**
- sigma^2 = 4

**Cues.**
- E|Xbar - mu|^2 is Var(Xbar)

**Cue system.** sigma^2/n <= 0.1

**Paths.** `5.7.b` Sample size from a sampling distribution: E|Xbar-mu|^2 <= eps (Bernoulli: worst case p=1/2)

**Equation chain.**
- **E0** $E|\bar X-\mu|^2=\operatorname{Var}\bar X=\frac{\sigma^2}n$ · template 5.7.b
- **E1** $\frac4n\le0.1\Rightarrow n\ge40$ · solve

**Answer.** n = 40.

### #139 Disc4 P3

paths:: 5.7.a · steps:: 3 · tier:: C · score:: 0.4
- [ ] solved  [prep:: ]

**Asks.** Normal, variance 4. Smallest n with P(|Xbar - mu| <= 0.1) >= 0.95.

**Given.**
- sigma = 2

**Cues.**
- probability about |Xbar - mu| → standardize, z_{0.975}

**Cue system.** 0.1 sqrt(n)/2 >= 1.96

**Paths.** `5.7.a` Sample size from a sampling distribution: P(|Xbar-mu|<=d) >= gamma, normal

**Equation chain.**
- **E0** $P(|\bar X-\mu|\le d)=2\Phi\left(\frac{d\sqrt n}\sigma\right)-1$ · template 5.7.a
- **E1** $\frac{0.1\sqrt n}{2}\ge1.96\Rightarrow\sqrt n\ge39.2$ · solve
- **E2** $n\ge1536.6\Rightarrow n=1537$ · round up

**Answer.** n = 1537.

### #140 Disc4 P5

paths:: 5.7.b · steps:: 3 · tier:: C · score:: 0.4
- [ ] solved  [prep:: ]

**Asks.** Bernoulli(p). Smallest n with E|Xbar - p|^2 <= 0.01 for every p.

**Given.**
- p unknown

**Cues.**
- variance depends on the unknown p → plan for the worst case p = 1/2

**Cue system.** p(1-p)/n <= 0.01 with p(1-p) <= 1/4

**Paths.** `5.7.b` Sample size from a sampling distribution: E|Xbar-mu|^2 <= eps (Bernoulli: worst case p=1/2)

**Equation chain.**
- **E0** $E|\bar X-p|^2=\frac{p(1-p)}n$ · template 5.7.b
- **E1** $\max_p p(1-p)=\tfrac14\Rightarrow\frac1{4n}\le0.01$ · worst case
- **E2** $n\ge25$ · solve

**Answer.** n = 25.

### #141 EM Algorithm for Heights and Weights (Missing Data)

paths:: 4.5.b · steps:: 3 · tier:: D · score:: 0.3
- [ ] solved [[EM Algorithm for Heights and Weights (Missing Data)]] [prep:: ]

**Asks.** Bivariate normal heights and weights, theta^(0) = (69.60, 194.75, 2.87, 14.82, 0.1764). Row 4: height 68, weight missing. E-step mean and variance.

**Given.**
- current parameter estimates; observed height 68

**Cues.**
- missing coordinate of a bivariate normal → conditional normal mean and variance (E-step)

**Cue system.** plug into the conditional-normal formulas

**Paths.** `4.5.b` Numerical MLE (Tier D): EM: E-step then M-step

**Equation chain.**
- **E0** $E[X_2\mid X_1=x]=\mu_2+\rho\sigma_2\frac{x-\mu_1}{\sigma_1},\ \operatorname{Var}=(1-\rho^2)\sigma_2^2$ · conditional normal
- **E1** $194.75+0.1764(14.82)\frac{68-69.60}{2.87}=193.3$ · mean; 2.87 and 14.82 act as SDs here
- **E2** $(1-0.1764^2)(14.82)^2=212.8$ · variance, as printed

**Answer.** Mean 193.3, variance 212.8 (Tier D).

### #142 EM Algorithm for a Mixture of Two Normals

paths:: 4.5.b · steps:: 2 · tier:: D · score:: 0.3
- [ ] solved [[EM Algorithm for a Mixture of Two Normals]] [prep:: ]

**Asks.** Two-component normal mixture by EM. M-step updates for p, mu1, mu2 given q_i^(j).

**Given.**
- q_i = conditional probability X_i came from component 1

**Cues.**
- mixture + responsibilities → weighted averages

**Cue system.** M-step maximizes the expected complete-data log-likelihood

**Paths.** `4.5.b` Numerical MLE (Tier D): EM: E-step then M-step

**Equation chain.**
- **E0** $p^{(j+1)}=\tfrac1n\sum q_i^{(j)}$ · average responsibility
- **E1** $\mu_1^{(j+1)}=\frac{\sum q_iX_i}{\sum q_i},\ \mu_2^{(j+1)}=\frac{\sum(1-q_i)X_i}{\sum(1-q_i)}$ · weighted means

**Answer.** As in E0 and E1 (Tier D).

### #143 Newton's Method for Gamma Shape MLE

paths:: 4.5.a · steps:: 2 · tier:: D · score:: 0.3
- [ ] solved [[Newton's Method for Gamma Shape MLE]] [prep:: ]

**Asks.** Gamma(alpha, 1), n = 20, mean of logs 1.220, xbar = 3.679. One Newton step from alpha0 = 3.679, psi = 1.1607, psi' = 0.3120.

**Given.**
- values as stated

**Cues.**
- likelihood equation psi(alpha) = mean of logs has no closed form → Newton

**Cue system.** alpha1 = alpha0 - (psi(alpha0) - mean log)/psi'(alpha0)

**Paths.** `4.5.a` Numerical MLE (Tier D): Newton step alpha1 = alpha0 - l'(alpha0)/l''(alpha0)

**Equation chain.**
- **E0** $\alpha_1=\alpha_0-\frac{g(\alpha_0)}{g^\prime(\alpha_0)},\ g(\alpha)=\psi(\alpha)-\overline{\log x}$ · Newton
- **E1** $\alpha_1=3.679-\frac{1.1607-1.220}{0.3120}=3.869$ · plug in (DeGroot prints 3.871 from unrounded psi)

**Answer.** 3.871 (Tier D).

### #144 Acid Concentration in Cheese Posterior

paths:: 3.5.a, 3.5.c · steps:: 4 · tier:: D · score:: 0.3
- [ ] solved [[Acid Concentration in Cheese Posterior]] [prep:: ]

**Asks.** Normal-gamma prior (1, 1, 0.5, 0.5); n = 10, xbar = 1.379, s_n^2 = 0.9663. Posterior, then P(sigma > 0.3 given x).

**Given.**
- mu0 = 1, lambda0 = 1, alpha0 = 0.5, beta0 = 0.5; data as stated

**Cues.**
- prior on mu and sigma → normal-gamma update
- probability about sigma → precision tau = 1/sigma^2, and 2 beta1 tau ~ chi-square_{2 alpha1}

**Cue system.** update, convert sigma > 0.3 to tau < 11.11, chi-square table

**Paths.** `3.5.a` Normal-gamma prior, mean and precision unknown (Tier D): posterior hyperparameters; `3.5.c` Normal-gamma prior, mean and precision unknown (Tier D): probability about sigma via 2 beta1 tau ~ chi-square

**Equation chain.**
- **E0** $\mu_1=\frac{\lambda_0\mu_0+n\bar x}{\lambda_0+n},\ \lambda_1=\lambda_0+n,\ \alpha_1=\alpha_0+\tfrac n2,\ \beta_1=\beta_0+\tfrac12s_n^2+\frac{n\lambda_0(\bar x-\mu_0)^2}{2(\lambda_0+n)}$ · template 3.5.a
- **E1** $\mu_1=1.345,\ \lambda_1=11,\ \alpha_1=5.5,\ \beta_1=1.0484$ · update
- **E2** $\sigma>0.3\iff\tau<11.11$ · tau = 1/sigma^2
- **E3** $P(2\beta_1\tau<23.30)=P(\chi^2_{11}\le23.30)\approx0.984$ · chi-square link

**Answer.** About 0.984.

### #145 Roman Pottery Two-Sided Posterior Interval

paths:: 9.1.d · steps:: 2 · tier:: D · score:: 0.3
- [ ] solved [[Roman Pottery Two-Sided Posterior Interval]] [prep:: ]

**Asks.** Posterior of mu1 - mu2 satisfies 1.33(mu1 - mu2 + 4.76) ~ t_17. P(|mu1 - mu2| <= d given x) in terms of T_17.

**Given.**
- posterior pivot as stated

**Cues.**
- "within d of each other" → two-sided closeness, a difference of t cdfs

**Cue system.** standardize both endpoints

**Paths.** `9.1.d` Bayes test with costs: two-sided closeness |mu1-mu2| <= d

**Equation chain.**
- **E0** $P(-d\le\mu_1-\mu_2\le d\mid x)$ · event
- **E1** $=T_{17}(1.33(d+4.76))-T_{17}(1.33(-d+4.76))$ · standardize both ends

**Answer.** As in E1.

### #146 Defective Items, Two Machines

paths:: 1.1.b, 1.2.a, 1.3.a · steps:: 4 · tier:: C · score:: 0.2
- [ ] solved [[Defective Items, Two Machines]] [prep:: ]

**Asks.** Machine A makes 60% (5% defective), B 40% (2% defective). P(defective); P(A given defective); X = defectives in 10: distribution, mean, variance.

**Given.**
- P(A) = 0.6, P(D given A) = 0.05; P(B) = 0.4, P(D given B) = 0.02

**Cues.**
- "given defective" with machine shares → Bayes rule over a partition
- count in 10 independent items → Binomial

**Cue system.** total probability, Bayes rule, then a binomial with the total rate

**Paths.** `1.1.b` Bayes rule for events: several causes (a partition, e.g. machines); `1.2.a` Exact probability from a named distribution: Binomial pmf or tail sum; `1.3.a` Expectation and variance algebra: linear combination of independent variables

**Equation chain.**
- **E0** $P(A\mid D)=\frac{P(D\mid A)P(A)}{P(D)}$ · template 1.1
- **E1** $P(D)=0.05(0.6)+0.02(0.4)=0.038$ · total probability
- **E2** $P(A\mid D)=\frac{0.03}{0.038}=0.789$ · Bayes
- **E3** $X\sim\text{Bin}(10,0.038):\ EX=0.38,\ \operatorname{Var}X=0.366$ · binomial

**Answer.** 0.038; 0.789; Binomial(10, 0.038), mean 0.38, variance 0.366.

### #147 Plagiarism Screening Tool

paths:: 1.1.a · steps:: 2 · tier:: C · score:: 0.2
- [ ] solved [[Plagiarism Screening Tool]] [prep:: ]

**Asks.** Tool flags 90% of copied papers and 5% of clean ones; 2% are copied. P(copied given flagged).

**Given.**
- P(F given C) = 0.90, P(F given not C) = 0.05, P(C) = 0.02

**Cues.**
- base rate + imperfect test + "given flagged" → Bayes rule

**Cue system.** total probability in the denominator

**Paths.** `1.1.a` Bayes rule for events: two causes (A vs not A)

**Equation chain.**
- **E0** $P(C\mid F)=\frac{P(F\mid C)P(C)}{P(F\mid C)P(C)+P(F\mid C^c)P(C^c)}$ · template 1.1
- **E1** $=\frac{0.9(0.02)}{0.9(0.02)+0.05(0.98)}=\frac{0.018}{0.067}$ · plug in

**Answer.** 0.269.

### #148 Disc6 P3

paths:: 6.4 · steps:: 2 · tier:: C · score:: 0.2
- [ ] solved  [prep:: ]

**Asks.** Normal, known sigma. n so a 95% CI for mu has length less than 0.01 sigma.

**Given.**
- 95%; target length 0.01 sigma

**Cues.**
- CI length with known sigma → 2 z sigma/sqrt(n), no data needed

**Cue system.** solve for n, sigma cancels

**Paths.** `6.4` Sample size for a confidence interval length

**Equation chain.**
- **E0** $2z_{0.975}\frac{\sigma}{\sqrt n}<0.01\sigma$ · template 6.4
- **E1** $\sqrt n>392\Rightarrow n>153664$ · solve

**Answer.** n = 153,665.

### #149 HW4 P2

paths:: 6.4 · steps:: 2 · tier:: C · score:: 0.2
- [ ] solved  [prep:: ]

**Asks.** Blood pressure reduction normal, sigma^2 = 4. n so the 99% CI has length at most 1.

**Given.**
- sigma = 2; 99%; z_{0.995} = 2.576

**Cues.**
- CI length with known sigma → solve for n, round up

**Cue system.** 2 z sigma/sqrt(n) <= 1

**Paths.** `6.4` Sample size for a confidence interval length

**Equation chain.**
- **E0** $2z_{0.995}\frac{\sigma}{\sqrt n}\le1$ · template 6.4
- **E1** $\frac{10.304}{\sqrt n}\le1\Rightarrow n\ge106.17$ · solve

**Answer.** n = 107.

### #150 L11 section 3

paths:: 6.5.a · steps:: 2 · tier:: C · score:: 0.2
- [ ] solved  [prep:: ]

**Asks.** 100 simulated 95% intervals: how many contain mu, and what does "95% confidence" mean?

**Given.**
- R demo, n = 26, mu = 5.1, sigma = 1.6

**Cues.**
- "interpretation" → long-run coverage of the procedure

**Cue system.** the probability belongs to the random interval before sampling, not to a computed one

**Paths.** `6.5.a` Interpret a confidence interval: long-run coverage of the procedure

**Equation chain.**
- **E0** $P(L<\theta<U)=1-\alpha\ \text{before sampling}$ · definition
- **E1** $\text{after: }(l,u)\ \text{either contains }\theta\text{ or not}$ · nothing random

**Answer.** About 95 of 100 contain mu. Never say "95% probability mu is in (l, u)".

### #151 Uniform Interval Length One Confidence Interval

paths:: 6.5.b · steps:: 3 · tier:: C · score:: 0.2
- [ ] solved [[Uniform Interval Length One Confidence Interval]] [prep:: ]

**Asks.** Two uniforms on (theta - 1/2, theta + 1/2), Y1 = min, Y2 = max. Confidence coefficient of (Y1, Y2), and when is containment certain?

**Given.**
- X_1, X_2 iid Uniform(theta - 1/2, theta + 1/2)

**Cues.**
- coverage of a random interval → P(Y1 < theta < Y2)

**Cue system.** theta is inside iff the two points fall on opposite sides of theta

**Paths.** `6.5.b` Interpret a confidence interval: a coverage paradox example

**Equation chain.**
- **E0** $P(Y_1<\theta<Y_2)=P(X_1<\theta<X_2)+P(X_2<\theta<X_1)$ · split
- **E1** $=\tfrac14+\tfrac14=\tfrac12$ · each side has probability 1/2
- **E2** $y_2-y_1>\tfrac12\Rightarrow\theta\in(y_1,y_2)\ \text{surely}$ · both within 1/2 of theta

**Answer.** Confidence coefficient 1/2, yet a wide observed interval contains theta for certain.

### #152 Comparing Copper Ores Welch Approximation

paths:: 8.9 · steps:: 2 · tier:: D · score:: 0.1
- [ ] solved [[Comparing Copper Ores Welch Approximation]] [prep:: ]

**Asks.** Copper data without equal variances: Welch V = 3.321, nu = 12.49. Two-sided p-value.

**Given.**
- V = 3.321, nu = 12.49

**Cues.**
- variances NOT assumed equal → Welch

**Cue system.** t with estimated df, two-sided

**Paths.** `8.9` Welch test, unequal variances (Tier D)

**Equation chain.**
- **E0** $V\approx t_\nu\ \text{under }H_0$ · Welch
- **E1** $p=2[1-T_{12.49}(3.321)]=0.0058$ · two-sided

**Answer.** p = 0.0058 (Tier D).
