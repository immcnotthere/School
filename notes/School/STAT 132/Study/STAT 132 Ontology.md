---
type: topic
parent: "[[STAT 132]]"
course: "STAT 132"
status: draft
domain: stats
terms: 50
generated_by: "ontology_render.py"
routes:
  - {"cue": "\"Is $\\delta$ unbiased\", \"bias\", \"find $c$ so that ... is unbiased\"", "go": ["[[Unbiased estimator and bias]]"]}
  - {"cue": "\"MSE\", \"which estimator is better\"", "go": ["[[Mean squared error and the bias-variance decomposition]]"]}
  - {"cue": "\"State $H_0$ and $H_1$\"", "go": ["[[Null and alternative, simple and composite, one and two-sided]]"]}
  - {"cue": "\"Power\", \"type I / type II error probability\", \"find $c$ for level $\\alpha_0$\"", "go": ["[[Type I and II error, power function, level and size]]"]}
  - {"cue": "\"p-value\"", "go": ["[[p-value]]", "[[Bracket a p-value from the t table]]"]}
  - {"cue": "Two specific values $\\theta_0$, $\\theta_1$ and costs $a$, $b$", "go": ["[[Minimize a alpha plus b beta, likelihood ratio test]]"]}
  - {"cue": "\"Most powerful test\", two simple hypotheses, fixed $\\alpha_0$", "go": ["[[Most powerful test at level alpha_0 (Neyman-Pearson)]]"]}
  - {"cue": "One normal sample, $\\sigma$ known, test or interval", "go": ["[[Most powerful test at level alpha_0 (Neyman-Pearson)]]", "[[Confidence interval for a normal mean]]"]}
  - {"cue": "One normal sample, only $s$ given", "go": ["[[One-sample t test]]", "[[Bracket a p-value from the t table]]"]}
  - {"cue": "Before/after on the same subjects", "go": ["[[Paired t Test]]"]}
  - {"cue": "Two independent groups, sizes $m$ and $n$", "go": ["[[Two-sample t test (equal variances)]]"]}
  - {"cue": "Counts in $k$ categories vs claimed probabilities", "go": ["[[Chi-square goodness-of-fit test]]"]}
  - {"cue": "Two-way table of counts", "go": ["[[Chi-square test of independence (contingency table)]]"]}
  - {"cue": "Prior + hypothesis + costs $w_0$, $w_1$", "go": ["[[Bayesian test with costs w0 and w1]]"]}
  - {"cue": "\"Confidence interval for $\\mu$\"", "go": ["[[Confidence interval for a normal mean]]", "[[Interpreting a confidence interval]]"]}
  - {"cue": "\"Confidence interval for $\\sigma^2$\"", "go": ["[[Pivotal quantity and the CI for a variance]]"]}
  - {"cue": "\"Credible interval\", \"posterior probability that $\\theta$ is in\"", "go": ["[[Bayesian credible interval]]"]}
  - {"cue": "\"Posterior distribution of $\\theta$\"", "go": ["[[Posterior distribution and kernel matching]]", "[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]]"]}
  - {"cue": "\"Bayes estimator\", \"squared / absolute error loss\"", "go": ["[[Loss functions and Bayes estimators]]"]}
  - {"cue": "\"Find the MLE\"", "go": ["[[Maximum likelihood estimator]]", "[[MLE edge case, support depends on theta]]", "[[Invariance and consistency of the MLE]]"]}
  - {"cue": "\"Distribution of $\\bar X$ / $S^2$ / $\\frac{\\bar X-\\mu}{S/\\sqrt n}$\"", "go": ["[[Joint distribution of the sample mean and sample variance]]", "[[t Distribution]]"]}
  - {"cue": "Sum of squared standard normals", "go": ["[[Chi-Square Distribution]]"]}
  - {"cue": "\"Write the likelihood\"", "go": ["[[Likelihood Function]]"]}
  - {"cue": "\"Find $c$ so ... has a $\\chi^2$ / $t$ distribution\", \"smallest $n$ with $P(\\hat\\sigma^2/\\sigma^2\\le\\dots)$\"", "go": ["[[Build a chi-square or t variable and read probabilities]]"]}
  - {"cue": "\"How large a sample so the CI has length at most ...\"", "go": ["[[Sample size for a confidence interval]]"]}
  - {"cue": "\"How large must $n$ be so that $P(|\\bar X-\\mu|\\le d)\\ge0.95$\"", "go": ["[[Sample size from a sampling distribution]]"]}
  - {"cue": "Base rate plus an imperfect test or machine, \"given it was flagged\"", "go": ["[[Bayes' rule for events]]"]}
  - {"cue": "Prior on both $\\mu$ and $\\sigma^2$ (Tier D)", "go": ["[[Normal-gamma prior (mean and precision both unknown)]]"]}
  - {"cue": "Two samples, variances NOT assumed equal (Tier D)", "go": ["[[Welch approximation (unequal variances)]]"]}
---

# STAT 132 Ontology

Generated from `STAT 132 Ontology.toml` by `System/scripts/ontology_render.py` (edit the TOML). Each of the 50 terms is its own note (children below), with its cue, given, find and operation in YAML and its prerequisites as `prereqs`, so the dependency graph (`vault-db needs`, Breadcrumbs) runs on it. Machine version: `STAT 132 Ontology.json`, queried with `python3 System/scripts/ontology_query.py`.

## Exam shape

Final: Wed 12-09 16:00-18:00, in person, closed book, ONE single-sided page of handwritten notes allowed.
The Final review guide lists 4 headings: Unbiased estimators (L12), [[Hypothesis testing]] fundamentals (L13, L14), t tests (L15, L16), chi-square tests (L17).
L18 (Bayesian testing) was lectured but is not on the guide. L1 to L11 are what the tested topics rest on (sampling distributions, chi-square, t, intervals) and nothing says the final is non-cumulative.
Tier A = on the guide (put on your page). Tier B = lectured, not on the guide. Tier C = foundation. Tier D = came up only in DeGroot homework, never lectured (lowest priority).
Practice: every problem note in School/[[STAT 132]]/Problems, HW 1-5, Discussions 1-9, and the lecture examples and quizzes listed in the Midterm 2 review problems are mapped to the term that solves them.
The Discussion "notes" PDFs are the TA's handwritten work on those same worksheets, so they are covered through the worksheet rows. The Midterm 2 solutions file solves the same HW 3-4 and Discussion 4-6 problems.
Your page: the router table below plus the formulas of Tier A terms.
What the professor said before Midterm 2 (Nov 5), the only exam remarks on record: four questions with subparts; you get the distribution table plus the chi-square and t tables, no new pdfs; no normal table (use the t table's infinity row); any proof given in class is fair game ([[Proofs given in class|K1]]); study lecture examples first, then discussion problems, then homework.

## Unit map

```mermaid
flowchart TD
  U0["Tier C. Floor, probability and notation (L1, STAT 131 notes)"]
  U1["Tier C. Inference framing and likelihood (L1, L2)"]
  U0 --> U1
  U2["Tier C. Bayesian estimation (L3, L4)"]
  U1 --> U2
  U3["Tier C. Maximum likelihood (L5, L6)"]
  U1 --> U3
  U4["Tier C. Sampling distributions, chi-square, t (L7 to L10)"]
  U0 --> U4
  U3 --> U4
  U5["Tier C. Interval estimation (L11)"]
  U4 --> U5
  U2 --> U5
  U6["Tier A. Unbiased estimators and MSE (L12)"]
  U3 --> U6
  U4 --> U6
  U7["Tier A. Hypothesis testing fundamentals (L13)"]
  U4 --> U7
  U5 --> U7
  U8["Tier A. Simple vs simple tests, likelihood ratio (L14)"]
  U7 --> U8
  U9["Tier A. t tests (L15, L16)"]
  U7 --> U9
  U4 --> U9
  U10["Tier A. Chi-square tests (L17)"]
  U7 --> U10
  U4 --> U10
  U11["Tier B. Bayesian hypothesis testing (L18)"]
  U2 --> U11
  U7 --> U11
  U12["Tier D. Homework only (DeGroot), not in any lecture"]
  U2 --> U12
  U3 --> U12
  U9 --> U12
  U10 --> U12
```

## Router: what the problem shows you, where to go

| You see | Go to |
|---|---|
| "Is $\delta$ unbiased", "bias", "find $c$ so that ... is unbiased" | [[Unbiased estimator and bias]] |
| "MSE", "which estimator is better" | [[Mean squared error and the bias-variance decomposition]] |
| "State $H_0$ and $H_1$" | [[Null and alternative, simple and composite, one and two-sided]] |
| "Power", "type I / type II error probability", "find $c$ for level $\alpha_0$" | [[Type I and II error, power function, level and size]] |
| "[[p-value]]" | [[p-value]]<br>[[Bracket a p-value from the t table]] |
| Two specific values $\theta_0$, $\theta_1$ and costs $a$, $b$ | [[Minimize a alpha plus b beta, likelihood ratio test]] |
| "Most powerful test", two simple hypotheses, fixed $\alpha_0$ | [[Most powerful test at level alpha_0 (Neyman-Pearson)]] |
| One normal sample, $\sigma$ known, test or interval | [[Most powerful test at level alpha_0 (Neyman-Pearson)]]<br>[[Confidence interval for a normal mean]] |
| One normal sample, only $s$ given | [[One-sample t test]]<br>[[Bracket a p-value from the t table]] |
| Before/after on the same subjects | [[Paired t Test]] |
| Two independent groups, sizes $m$ and $n$ | [[Two-sample t test (equal variances)]] |
| Counts in $k$ categories vs claimed probabilities | [[Chi-square goodness-of-fit test]] |
| Two-way table of counts | [[Chi-square test of independence (contingency table)]] |
| Prior + hypothesis + costs $w_0$, $w_1$ | [[Bayesian test with costs w0 and w1]] |
| "[[Confidence interval]] for $\mu$" | [[Confidence interval for a normal mean]]<br>[[Interpreting a confidence interval]] |
| "Confidence interval for $\sigma^2$" | [[Pivotal quantity and the CI for a variance]] |
| "Credible interval", "[[posterior probability]] that $\theta$ is in" | [[Bayesian credible interval]] |
| "[[Posterior distribution]] of $\theta$" | [[Posterior distribution and kernel matching]]<br>[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] |
| "[[Bayes estimator]]", "squared / [[absolute error loss]]" | [[Loss functions and Bayes estimators]] |
| "Find the MLE" | [[Maximum likelihood estimator]]<br>[[MLE edge case, support depends on theta]]<br>[[Invariance and consistency of the MLE]] |
| "Distribution of $\bar X$ / $S^2$ / $\frac{\bar X-\mu}{S/\sqrt n}$" | [[Joint distribution of the sample mean and sample variance]]<br>[[t Distribution]] |
| Sum of squared standard normals | [[Chi-Square Distribution]] |
| "Write the likelihood" | [[Likelihood Function]] |
| "Find $c$ so ... has a $\chi^2$ / $t$ distribution", "smallest $n$ with $P(\hat\sigma^2/\sigma^2\le\dots)$" | [[Build a chi-square or t variable and read probabilities]] |
| "How large a sample so the CI has length at most ..." | [[Sample size for a confidence interval]] |
| "How large must $n$ be so that $P(\|\bar X-\mu\|\le d)\ge0.95$" | [[Sample size from a sampling distribution]] |
| Base rate plus an imperfect test or machine, "given it was flagged" | [[Bayes' rule for events]] |
| Prior on both $\mu$ and $\sigma^2$ (Tier D) | [[Normal-gamma prior (mean and precision both unknown)]] |
| Two samples, variances NOT assumed equal (Tier D) | [[Welch approximation (unequal variances)]] |

## U0 Tier C. Floor, probability and notation (L1, STAT 131 notes)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Sum, product and sample notation]] `P1` | Every likelihood and every test statistic. | $\prod_{i=1}^n \theta^{x_i}=\theta^{\sum x_i}$. $\;\prod e^{-\theta x_i}=e^{-\theta\sum x_i}$. $\;\log\prod=\sum\log$. |  |
| [[Random variables, pmf, pdf, cdf]] `P2` |  | A [[random variable]] maps outcomes to numbers. Discrete: pmf $f(x)=P(X=x)$. Continuous: pdf $f$ with $P(a<X\le b)=\int_a^b f$. cdf $F(x)=P(X\le x)$. Support = the set of $x$ where $f(x)>0$. | [[Sum, product and sample notation]] |
| [[Expectation and variance rules]] `P3` |  | $E[aX+b]=aE[X]+b$. $\;\operatorname{Var}(aX+b)=a^2\operatorname{Var}X$. $\;\operatorname{Var}X=E[X^2]-(E X)^2$. Independent: $\operatorname{Var}(\sum X_i)=\sum\operatorname{Var}X_i$. So $E\bar X=\mu$, $\operatorname{Var}\bar X=\sigma^2/n$. | [[Random variables, pmf, pdf, cdf]] |
| [[The distribution sheet]] `P4` |  | Bernoulli$(\theta)$: $\theta^x(1-\theta)^{1-x}$, [[mean]] $\theta$, var $\theta(1-\theta)$. Binomial$(n,\theta)$: mean $n\theta$. Poisson$(\theta)$: $e^{-\theta}\theta^x/x!$, mean = var = $\theta$. Exponential$(\beta)$: $\beta e^{-\beta x}$, mean $1/\beta$. Gamma$(\alpha,\beta)$: $\frac{\beta^\alpha}{\Gamma(\alpha)}x^{\alpha-1}e^{-\beta x}$, mean $\alpha/\beta$, var $\alpha/\beta^2$. Beta$(\alpha,\beta)$: $\propto x^{\alpha-1}(1-x)^{\beta-1}$ on $[0,1]$, mean $\frac{\alpha}{\alpha+\beta}$. Normal$(\mu,\sigma^2)$. Uniform$(0,\theta)$: $1/\theta$ on $[0,\theta]$. | [[Random variables, pmf, pdf, cdf]], [[Expectation and variance rules]] |
| [[Law of large numbers and central limit theorem]] `P5` | "Approximately", "large $n$", non-normal data with a question about $\bar X$. | LLN: $\bar X_n\to\mu$. CLT: $\frac{\bar X_n-\mu}{\sigma/\sqrt n}$ is approximately $N(0,1)$ for large $n$, whatever the [[population]]. | [[Expectation and variance rules]] |
| [[Standard normal table and quantiles]] `P6` |  | $z_{0.95}=1.645$, $z_{0.975}=1.96$, $z_{0.995}=2.576$. Symmetry: $z_{\alpha}=-z_{1-\alpha}$, $t_{m,\alpha}=-t_{m,1-\alpha}$. The $\chi^2$ is not symmetric: look both tails up. | [[Random variables, pmf, pdf, cdf]] |
| [[Bayes' rule for events]] `P7` | A test or machine with a known error rate and a base rate; "given that it was flagged". | 1. Name the events. 2. Prior $P(A)$, likelihoods $P(B\mid A)$, $P(B\mid A^c)$. 3. Total probability for $P(B)$. 4. Divide. | [[Random variables, pmf, pdf, cdf]] |

## U1 Tier C. Inference framing and likelihood (L1, L2)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Population, sample, parameter, statistic, estimator]] `I1` |  | Population = all units; sample = the ones observed. Parameter $\theta$ = fixed unknown number describing the population; [[parameter space]] $\Omega$ = its possible values. Statistic = any [[function]] of the data. Estimator $\delta(X)$ = a statistic used to guess $\theta$ (random); estimate $\delta(x)$ = its value on your data (a number). | [[Sum, product and sample notation]] |
| [[Frequentist vs Bayesian]] `I2` | "Prior" in the problem means Bayesian; no prior means frequentist. | Frequentist: $\theta$ is fixed; probability describes data over repeated samples (MLE, [[confidence intervals]], p-values). Bayesian: $\theta$ gets a [[prior distribution]], updated by the data into a posterior (Bayes estimators, credible intervals, posterior tests). | [[Population, sample, parameter, statistic, estimator]] |
| [[Likelihood Function]] `I3` | "Write the likelihood". | 1. Write $f(x_i\mid\theta)$ from the sheet. 2. Multiply over $i$. 3. Collect powers: $\theta^{\sum x_i}$, $e^{-\theta\sum x_i}$. 4. Include the support (indicator) when it depends on $\theta$. | [[Sum, product and sample notation]], [[The distribution sheet]], [[Population, sample, parameter, statistic, estimator]] |
| [[Prior Distribution]] `I4` |  | Prior given by mean and variance: solve for the family's [[parameters]] (Gamma: $\alpha/\beta=m$, $\alpha/\beta^2=v$, so $\beta=m/v$, $\alpha=m\beta$; Beta: $\frac{\alpha}{\alpha+\beta}=m$ and $\frac{m(1-m)}{\alpha+\beta+1}=v$). Two possible values: a two-point prior. Prior given as a pdf: its mean and variance by [[integration]]. | [[Frequentist vs Bayesian]], [[The distribution sheet]] |

## U2 Tier C. Bayesian estimation (L3, L4)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Posterior distribution and kernel matching]] `B1` | "Find the posterior distribution of $\theta$". | 1. Likelihood (I3). 2. Times prior. 3. Drop every factor without $\theta$. 4. Recognize the [[kernel]] ($\theta^{a-1}(1-\theta)^{b-1}$ is Beta, $\theta^{a-1}e^{-b\theta}$ is Gamma, $e^{-(\theta-m)^2/(2v)}$ is Normal). 5. Name it with its parameters. | [[Likelihood Function]], [[Prior Distribution]] |
| [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] `B2` | Prior is Beta / Gamma / Normal and the data family matches. | Bernoulli$(\theta)$ data, Beta$(\alpha,\beta)$ prior: posterior Beta$(\alpha+\sum x_i,\ \beta+n-\sum x_i)$. Poisson$(\theta)$ data, Gamma$(\alpha,\beta)$ prior: Gamma$(\alpha+\sum x_i,\ \beta+n)$. Exponential$(\theta)$ data, Gamma$(\alpha,\beta)$ prior: Gamma$(\alpha+n,\ \beta+\sum x_i)$. Normal$(\theta,\sigma^2)$ data ($\sigma^2$ known), $N(\mu_0,v_0^2)$ prior: $N(\mu_1,v_1^2)$ with $\mu_1=\frac{\sigma^2\mu_0+nv_0^2\bar x_n}{\sigma^2+nv_0^2}$, $v_1^2=\frac{\sigma^2v_0^2}{\sigma^2+nv_0^2}$. | [[Posterior distribution and kernel matching]] |
| [[Loss functions and Bayes estimators]] `B3` | "Bayes estimator under [[squared error loss]]". | Squared error $(\theta-a)^2$: the posterior mean $E(\theta\mid X)$ (L4 Thm 2.1). Absolute error $\|\theta-a\|$: the posterior median (L4 Thm 2.2). Then plug in the posterior parameters (Beta mean $\frac{\alpha+\sum x}{\alpha+\beta+n}$, Gamma mean $\frac{\alpha'}{\beta'}$). | [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]], [[Expectation and variance rules]] |

## U3 Tier C. Maximum likelihood (L5, L6)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Maximum likelihood estimator]] `M1` | "Find the MLE". | 1. $L(\theta)$ (I3). 2. $\ell=\log L$. 3. $\ell'(\theta)=0$, solve. 4. Check it is a max ($\ell''<0$). 5. Edge cases: does the maximum sit on the boundary of the parameter space $\Theta$? (L5: $\hat\theta(X)=\arg\max_\theta L(\theta\mid X)$.) Results: Bernoulli and Poisson $\hat\theta=\bar x$; Exponential $\hat\beta=1/\bar x$; Normal $\hat\mu=\bar x$, $\hat\sigma^2=\frac1n\sum(x_i-\bar x)^2$. | [[Likelihood Function]] |
| [[MLE edge case, support depends on theta]] `M2` | Uniform, or any pdf whose range contains $\theta$. | Uniform$(0,\theta)$: $L=\theta^{-n}$ for $\theta\ge\max x_i$, decreasing, so $\hat\theta=\max X_i$. $E[\max X_i]=\frac{n}{n+1}\theta$, so it is biased. | [[Maximum likelihood estimator]] |
| [[Invariance and consistency of the MLE]] `M3` | "MLE of the mean wait time $1/\beta$", "MLE of $\theta^2$". | Invariance: the MLE of $g(\theta)$ is $g(\hat\theta)$. Consistency: $\hat\theta_n\to\theta$ in probability as $n\to\infty$. The MLE need not be unbiased. | [[Maximum likelihood estimator]] |

## U4 Tier C. Sampling distributions, chi-square, t (L7 to L10)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Sampling Distribution]] `D1` |  | Normal data: $\bar X\sim N(\mu,\sigma^2/n)$. Bernoulli: $\sum X_i\sim$ Binomial$(n,\theta)$. | [[Expectation and variance rules]], [[The distribution sheet]], [[Law of large numbers and central limit theorem]] |
| [[Chi-Square Distribution]] `D2` |  | Mean $m$, variance $2m$. $Z^2\sim\chi^2_1$. Independent $\chi^2_{m_1}+\chi^2_{m_2}\sim\chi^2_{m_1+m_2}$. Scaling: $X\sim\chi^2_m$ gives $cX\sim$ Gamma$(\frac m2,\frac1{2c})$. Use the $\chi^2$ table for probabilities and quantiles. | [[The distribution sheet]], [[Sampling Distribution]] |
| [[Joint distribution of the sample mean and sample variance]] `D3` |  | $S^2=\frac1{n-1}\sum(X_i-\bar X)^2$. The Midterm 2 guide writes it with $\hat\sigma^2=\frac1n\sum(X_i-\bar X)^2$: $\frac{n\hat\sigma^2}{\sigma^2}\sim\chi^2_{n-1}$ (same statement, since $n\hat\sigma^2=(n-1)S^2$). | [[Sampling Distribution]], [[Chi-Square Distribution]] |
| [[t Distribution]] `D4` |  | Key use: $\frac{\bar X-\mu}{S/\sqrt n}\sim t_{n-1}$ (replace unknown $\sigma$ by $S$). Mean 0 for $m>1$ (does not exist for $m=1$); variance $\frac m{m-2}$ for $m>2$. The table's $\infty$ row is the standard normal. | [[Joint distribution of the sample mean and sample variance]] |
| [[Build a chi-square or t variable and read probabilities]] `D5` | "Find $c$ such that ... has a $\chi^2$ / $t$ distribution", "$P(\hat\sigma^2/\sigma^2\le1.5)\ge0.95$", "radius of the circle". | 1. Standardize: $\frac{X_1+X_2}{\sqrt2}\sim N(0,1)$, $\frac{X_1+X_2+X_3}{\sqrt3}\sim N(0,1)$. 2. $\chi^2$: sum of $m$ squared standard normals, so $\frac13[(X_1+X_2+X_3)^2+(X_4+X_5+X_6)^2]\sim\chi^2_2$. 3. $t$: $\frac{N(0,1)}{\sqrt{\chi^2_m/m}}$, so $\frac{(X_1+X_2)/\sqrt2}{\sqrt{(X_3^2+X_4^2+X_5^2)/3}}\sim t_3$, giving $c=\sqrt{3/2}$. 4. Sample variance events: multiply through by $n/\sigma^2$ (or $(n-1)/\sigma^2$) so $P(\hat\sigma^2\le1.5\sigma^2)=P(\chi^2_{n-1}\le1.5n)$, then scan the table for $n$. | [[Chi-Square Distribution]], [[Joint distribution of the sample mean and sample variance]], [[t Distribution]] |
| [[Sample size from a sampling distribution]] `D6` | "How large must the sample size be to ensure that $P(\dots)\ge0.95$" or "$E\|\bar X-\mu\|^2\le$". | Normal mean, $\sigma$ known: $P(\|\bar X-\mu\|\le d)=2\Phi(d\sqrt n/\sigma)-1\ge0.95$ gives $d\sqrt n/\sigma\ge1.96$. Mean squared error: $E\|\bar X-\mu\|^2=\sigma^2/n\le\epsilon$ gives $n\ge\sigma^2/\epsilon$; Bernoulli uses the worst case $p(1-p)\le\frac14$. Uniform max: $P(\max X_i\ge0.9\theta)=1-0.9^n\ge0.95$. Round $n$ UP. | [[Sampling Distribution]], [[Standard normal table and quantiles]], [[MLE edge case, support depends on theta]] |

## U5 Tier C. Interval estimation (L11)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Confidence interval for a normal mean]] `C1` | "Construct a 95% confidence interval for $\mu$". | Known $\sigma$: $\bar x\pm z_{1-\alpha/2}\frac{\sigma}{\sqrt n}$. Unknown $\sigma$: $\bar x\pm t_{n-1,1-\alpha/2}\frac{s}{\sqrt n}$. | [[t Distribution]], [[Standard normal table and quantiles]] |
| [[Interpreting a confidence interval]] `C2` |  | In repeated sampling, $100(1-\alpha)\%$ of the intervals built this way contain $\theta$. A computed interval either contains $\theta$ or not; "95% probability that $\mu$ is in (3.1, 4.2)" is the Bayesian (credible) reading, not the frequentist one. | [[Confidence interval for a normal mean]], [[Frequentist vs Bayesian]] |
| [[Pivotal quantity and the CI for a variance]] `C3` | "Confidence interval for $\sigma^2$" (HW4 #5). | 1. Find a pivot, e.g. $\frac{(n-1)S^2}{\sigma^2}\sim\chi^2_{n-1}$. 2. $P(\chi^2_{n-1,\alpha/2}<\text{pivot}<\chi^2_{n-1,1-\alpha/2})=1-\alpha$. 3. Isolate $\sigma^2$: $\left(\frac{(n-1)s^2}{\chi^2_{n-1,1-\alpha/2}},\ \frac{(n-1)s^2}{\chi^2_{n-1,\alpha/2}}\right)$. | [[Joint distribution of the sample mean and sample variance]], [[Confidence interval for a normal mean]] |
| [[Bayesian credible interval]] `C4` |  | An interval with posterior probability $1-\alpha$: $P(L<\theta<U\mid x)=1-\alpha$. Equal-tail: $L$, $U$ = the $\alpha/2$ and $1-\alpha/2$ posterior quantiles. | [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]], [[Interpreting a confidence interval]] |
| [[Sample size for a confidence interval]] `C5` | "How many patients so the 99% CI has length at most 1". | Set $2z_{1-\alpha/2}\frac{\sigma}{\sqrt n}\le\ell$ and solve: $n\ge\left(\frac{2z_{1-\alpha/2}\sigma}{\ell}\right)^2$, round UP. | [[Confidence interval for a normal mean]] |

## U6 Tier A. Unbiased estimators and MSE (L12)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Unbiased estimator and bias]] `E1` | "Is $\delta$ unbiased", "find the bias", "find $c$ so $c\,\delta$ is unbiased". | 1. $E[\delta(X)]$ by [[linearity]] (P3). 2. Subtract $\theta$. 3. Zero for every $\theta$ means unbiased. To fix a biased one, rescale: $\frac{n+1}{n}\max X_i$ is unbiased for Uniform$(0,\theta)$. Sample moments $\frac1n\sum X_i^k$ are unbiased for $E(X^k)$. Combining two unbiased estimators: $\alpha T_1+(1-\alpha)T_2$ is unbiased for every $\alpha$; the variance is smallest at $\alpha=\frac{\operatorname{Var}T_2}{\operatorname{Var}T_1+\operatorname{Var}T_2}$ (independent). | [[Expectation and variance rules]], [[Population, sample, parameter, statistic, estimator]], [[MLE edge case, support depends on theta]] |
| [[Mean squared error and the bias-variance decomposition]] `E2` | "Compute the MSE", "which estimator is better". | 1. $\operatorname{Var}(\delta)$ (P3; for $S^2$ use $\operatorname{Var}\chi^2_{n-1}=2(n-1)$). 2. $\operatorname{Bias}$ (E1). 3. Add $\operatorname{Var}+\operatorname{Bias}^2$. 4. Compare estimators: smaller MSE is better, even if biased. | [[Unbiased estimator and bias]], [[Joint distribution of the sample mean and sample variance]] |
| [[Proofs given in class]] `K1` | "Show that", "prove", "derive". | L9: $\bar X\sim N(\mu,\sigma^2/n)$ by MGFs; $(n-1)S^2/\sigma^2\sim\chi^2_{n-1}$ and independence by an orthogonal transformation of the standardized sample. L10: $\frac{\bar X-\mu}{S/\sqrt n}=\frac{Z}{\sqrt{Y/(n-1)}}$ with $Z$, $Y$ from L9, so it is $t_{n-1}$. L11: the CI [[theorems]] by solving $P(-c<\text{pivot}<c)=1-\alpha$ for $\mu$. L12: MSE $=\operatorname{Var}+\operatorname{Bias}^2$ by adding and subtracting $E[\delta]$ inside the square. L14: $a\alpha+b\beta=b+\int_R(af_0-bf_1)\,dx$, which is smallest when $R$ holds exactly the $x$ with $af_0<bf_1$. L18: posterior expected loss of rejecting is $w_0P_0$, of accepting $w_1(1-P_0)$; reject when $w_0P_0\le w_1(1-P_0)$, i.e. $P_0\le\frac{w_1}{w_0+w_1}$. | [[Joint distribution of the sample mean and sample variance]], [[t Distribution]], [[Confidence interval for a normal mean]], [[Mean squared error and the bias-variance decomposition]], [[Minimize a alpha plus b beta, likelihood ratio test]], [[Bayesian test with costs w0 and w1]] |

## U7 Tier A. Hypothesis testing fundamentals (L13)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Null and alternative, simple and composite, one and two-sided]] `T1` | "Set up the hypotheses". | Read the claim being tested from the wording: what you want evidence FOR goes in $H_1$. Equality always sits in $H_0$. | [[Population, sample, parameter, statistic, estimator]] |
| [[Test Statistic and Rejection Region]] `T2` |  | A test is "reject $H_0$ if $T\in R$": $T=T(X)$ is the test statistic, $R$ the rejection (critical) region. | [[Null and alternative, simple and composite, one and two-sided]], [[Sampling Distribution]] |
| [[Type I and II error, power function, level and size]] `T3` | "Find the power", "probability of type II error", "find $c$ so the test has level 0.05". | 1. Write $R$ in terms of the statistic. 2. Under $\theta$, standardize: $P(\bar X>c\mid\mu)=1-\Phi\left(\frac{c-\mu}{\sigma/\sqrt n}\right)$. 3. $\alpha=\phi(T\mid\theta_0)$; $\beta(\theta_1)=1-\phi(T\mid\theta_1)$. 4. For a cutoff: set $\phi(T\mid\theta_0)=\alpha_0$ and solve for $c$. | [[Test Statistic and Rejection Region]], [[Standard normal table and quantiles]] |
| [[p-value]] `T4` |  | Upper one-sided: $P(T\ge t\mid H_0)$. Lower: $P(T\le t)$. Two-sided: $2P(T\ge\|t\|)$. Reject when p-value $\le\alpha_0$. | [[Type I and II error, power function, level and size]] |
| [[Confidence intervals and tests are the same thing]] `T5` | "Use the interval to decide the test". | A level $\alpha_0$ two-sided test of $H_0:\theta=\theta_0$ rejects exactly when $\theta_0$ is outside the $1-\alpha_0$ confidence interval. | [[Type I and II error, power function, level and size]], [[Confidence interval for a normal mean]] |

## U8 Tier A. Simple vs simple tests, likelihood ratio (L14)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Minimize a alpha plus b beta, likelihood ratio test]] `N1` | Two specific values of $\theta$ and costs $a$, $b$ for the two errors. | 1. $f_0(x)=f_n(x\mid\theta_0)$, $f_1(x)=f_n(x\mid\theta_1)$. 2. Ratio $\frac{f_1(x)}{f_0(x)}$, simplify to a function of the sufficient summary ($\bar x$ or $\sum x_i$). 3. Reject when $\frac{f_1}{f_0}>\frac ab$ (either choice at equality). 4. Rewrite as "$\bar x>c$" by taking logs. | [[Type I and II error, power function, level and size]], [[Likelihood Function]] |
| [[Most powerful test at level alpha_0 (Neyman-Pearson)]] `N2` | "Most powerful test of level 0.05". | 1. Ratio reduces to "reject if $\bar x>c$" (when $\theta_1>\theta_0$). 2. Choose $c$ from the null distribution: normal mean, $c=\mu_0+z_{1-\alpha_0}\frac{\sigma}{\sqrt n}$. 3. Power $=P(\bar X>c\mid\mu_1)$. Bernoulli: reject if $\sum x_i$ large, using the Binomial null; exact $\alpha_0$ may be unreachable (discrete). | [[Minimize a alpha plus b beta, likelihood ratio test]], [[Standard normal table and quantiles]] |

## U9 Tier A. t tests (L15, L16)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[One-sample t test]] `R1` | One sample, normal, $\sigma$ NOT given (only $s$). | 1. Hypotheses (T1). 2. $T=\frac{\bar X-\mu_0}{S/\sqrt n}$. 3. Reject: $H_1:\mu>\mu_0$ if $T\ge t_{n-1,1-\alpha_0}$; $H_1:\mu<\mu_0$ if $T\le t_{n-1,\alpha_0}$; $H_1:\mu\neq\mu_0$ if $\|T\|\ge t_{n-1,1-\alpha_0/2}$. 4. Conclude in words. | [[t Distribution]], [[Type I and II error, power function, level and size]], [[p-value]] |
| [[Bracket a p-value from the t table]] `R2` | "Find a lower and upper bound for the p-value". | 1. Row $n-1$. 2. Find the two table values $t_{n-1,p_1}<t<t_{n-1,p_2}$. 3. One-sided: $1-p_2<\text{p-value}<1-p_1$. 4. Two-sided: double both bounds. | [[One-sample t test]], [[p-value]] |
| [[Paired t Test]] `R3` | "Before and after", "same volunteers", "measured under both conditions". | 1. $D_i$, $\bar d$, $s_D$. 2. $T=\frac{\bar D-0}{S_D/\sqrt n}$, $n-1$ df ($n$ = number of PAIRS). 3. Decide as in R1. | [[One-sample t test]] |
| [[Two-sample t test (equal variances)]] `R4` | Two separate groups, two sample sizes $m$, $n$. | 1. Hypotheses on $\mu_1-\mu_2$. 2. $SS_X=\sum(X_i-\bar X)^2$, $SS_Y=\sum(Y_j-\bar Y)^2$. 3. $U$ below. 4. Reject: $H_1:\mu_1>\mu_2$ if $U\ge t_{m+n-2,1-\alpha_0}$; $<$: $U\le t_{m+n-2,\alpha_0}$; $\neq$: $\|U\|\ge t_{m+n-2,1-\alpha_0/2}$. | [[One-sample t test]], [[Chi-Square Distribution]] |

## U10 Tier A. Chi-square tests (L17)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Chi-square goodness-of-fit test]] `Q1` | Counts in categories, "fair die", "does the data fit". | 1. $E_i=np_i^{(0)}$. 2. $Q=\sum_{i=1}^k\frac{(N_i-E_i)^2}{E_i}$. 3. Reject if $Q\ge\chi^2_{k-1,1-\alpha_0}$; p-value $=1-F_{\chi^2_{k-1}}(Q)$. 4. Check each $E_i\ge5$. Continuous data: bin into $k$ intervals first. | [[Chi-Square Distribution]], [[p-value]] |
| [[Chi-square test of independence (contingency table)]] `Q2` | A two-way table, "is X related to Y". | 1. Row totals $N_{i\cdot}$, column totals $N_{\cdot j}$, grand total $n$. 2. $E_{ij}=\frac{N_{i\cdot}N_{\cdot j}}{n}$. 3. $Q=\sum_i\sum_j\frac{(N_{ij}-E_{ij})^2}{E_{ij}}$. 4. Reject if $Q\ge\chi^2_{(R-1)(C-1),1-\alpha_0}$. | [[Chi-square goodness-of-fit test]] |

## U11 Tier B. Bayesian hypothesis testing (L18)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Bayesian test with costs w0 and w1]] `H1` | A prior AND a hypothesis AND costs. | 1. Posterior (B2). 2. $P_0=P(H_0\mid x)$, e.g. $P(\theta\le\theta_0\mid x)$ from the Beta / Gamma / Normal posterior. 3. Reject $H_0$ if $P_0\le\frac{w_1}{w_0+w_1}$. | [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]], [[Null and alternative, simple and composite, one and two-sided]] |

## U12 Tier D. Homework only (DeGroot), not in any lecture

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Normal-gamma prior (mean and precision both unknown)]] `X1` | Prior on BOTH the mean and the variance of normal data. | $\mu_1=\frac{\lambda_0\mu_0+n\bar x}{\lambda_0+n}$, $\lambda_1=\lambda_0+n$, $\alpha_1=\alpha_0+\frac n2$, $\beta_1=\beta_0+\frac12\sum(x_i-\bar x)^2+\frac{n\lambda_0(\bar x-\mu_0)^2}{2(\lambda_0+n)}$. Marginal: $\left(\frac{\lambda_1\alpha_1}{\beta_1}\right)^{1/2}(\mu-\mu_1)\sim t_{2\alpha_1}$. | [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]], [[t Distribution]] |
| [[Improper priors and the posterior predictive]] `X2` |  | An [[improper prior]] (Beta(0,0), $\xi(\theta)\propto1/\theta$) does not integrate to 1 but can still give a proper posterior, and often reproduces the frequentist answer (posterior interval equals the t CI). Predictive: $f(x_{n+1}\mid x)=\int f(x_{n+1}\mid\theta)\xi(\theta\mid x)d\theta$. | [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] |
| [[Numerical MLE (Newton's method, EM)]] `X3` |  | When $\ell'(\theta)=0$ has no [[closed form]]. Newton: $\theta_{k+1}=\theta_k-\ell'(\theta_k)/\ell''(\theta_k)$. EM: alternate expected complete-data [[log-likelihood]] (E) and its maximizer (M). | [[Maximum likelihood estimator]] |
| [[Welch approximation (unequal variances)]] `X4` |  | Two-sample test without assuming equal variances: $V=\frac{\bar X-\bar Y}{\sqrt{S_X^2/m+S_Y^2/n}}$, approximately $t$ with estimated df. | [[Two-sample t test (equal variances)]] |
| [[Likelihood Ratio Test for Multinomial Proportions]] `X5` |  | $\Lambda=\frac{\sup_{\Omega_0}L}{\sup_\Omega L}$; $-2\ln\Lambda\approx\chi^2$ with the same df as the goodness-of-fit $Q$, and usually gives a similar number. | [[Chi-square goodness-of-fit test]], [[Minimize a alpha plus b beta, likelihood ratio test]] |

## Lecture map

| Lecture | Terms |
|---|---|
| L1 | [[Sum, product and sample notation]], [[Random variables, pmf, pdf, cdf]], [[Expectation and variance rules]], [[The distribution sheet]], [[Law of large numbers and central limit theorem]], [[Population, sample, parameter, statistic, estimator]], [[Bayes' rule for events]] |
| L2 | [[Sum, product and sample notation]], [[Population, sample, parameter, statistic, estimator]], [[Frequentist vs Bayesian]], [[Likelihood Function]], [[Prior Distribution]] |
| L3 | [[The distribution sheet]], [[Prior Distribution]], [[Posterior distribution and kernel matching]], [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] |
| L4 | [[Population, sample, parameter, statistic, estimator]], [[Loss functions and Bayes estimators]] |
| L5 | [[Maximum likelihood estimator]], [[MLE edge case, support depends on theta]] |
| L6 | [[MLE edge case, support depends on theta]], [[Invariance and consistency of the MLE]] |
| L7 | [[Law of large numbers and central limit theorem]], [[Sampling Distribution]], [[Sample size from a sampling distribution]] |
| L8 | [[The distribution sheet]], [[Chi-Square Distribution]], [[Build a chi-square or t variable and read probabilities]] |
| L9 | [[Joint distribution of the sample mean and sample variance]], [[Build a chi-square or t variable and read probabilities]], [[Proofs given in class]] |
| L10 | [[t Distribution]], [[Build a chi-square or t variable and read probabilities]], [[Proofs given in class]] |
| L11 | [[Standard normal table and quantiles]], [[Confidence interval for a normal mean]], [[Interpreting a confidence interval]], [[Pivotal quantity and the CI for a variance]], [[Bayesian credible interval]], [[Sample size for a confidence interval]], [[Proofs given in class]] |
| L12 | [[Expectation and variance rules]], [[Unbiased estimator and bias]], [[Mean squared error and the bias-variance decomposition]], [[Proofs given in class]] |
| L13 | [[Standard normal table and quantiles]], [[Null and alternative, simple and composite, one and two-sided]], [[Test Statistic and Rejection Region]], [[Type I and II error, power function, level and size]], [[p-value]], [[Confidence intervals and tests are the same thing]] |
| L14 | [[Standard normal table and quantiles]], [[Type I and II error, power function, level and size]], [[Minimize a alpha plus b beta, likelihood ratio test]], [[Most powerful test at level alpha_0 (Neyman-Pearson)]], [[Proofs given in class]] |
| L15 | [[p-value]], [[One-sample t test]], [[Bracket a p-value from the t table]], [[Paired t Test]] |
| L16 | [[Two-sample t test (equal variances)]] |
| L17 | [[Chi-square goodness-of-fit test]], [[Chi-square test of independence (contingency table)]] |
| L18 | [[Bayesian test with costs w0 and w1]], [[Proofs given in class]] |

## Lecture statements

Every definition and theorem in the lectures and the term note that states it.

| Statement | Term |
|---|---|
| L1 Def 5.1 statistic | [[Sum, product and sample notation]]<br>[[Population, sample, parameter, statistic, estimator]] |
| L2 Def 1.1-1.3 population, sample, parameter | [[Population, sample, parameter, statistic, estimator]] |
| L2 Def 1.4-1.5 frequentist vs Bayesian | [[Frequentist vs Bayesian]] |
| L2 Def 2.1 likelihood | [[Sum, product and sample notation]]<br>[[Likelihood Function]] |
| L2 Def 2.2 prior | [[Frequentist vs Bayesian]]<br>[[Prior Distribution]] |
| L3 Def 1.1 / Thm 1.1 posterior, Bayes theorem, marginal | [[Posterior distribution and kernel matching]] |
| L3 Def 1.2 conjugate prior | [[The distribution sheet]]<br>[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] |
| L3 Thm 1.2 Beta-Bernoulli | [[The distribution sheet]]<br>[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] |
| L3 Thm 1.3 Gamma-Poisson | [[The distribution sheet]]<br>[[Prior Distribution]]<br>[[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] |
| L3 Thm 1.4 Normal-Normal | [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] |
| L4 Def 1.1 point estimator | [[Population, sample, parameter, statistic, estimator]]<br>[[Loss functions and Bayes estimators]] |
| L4 Def 1.2 loss function | [[Loss functions and Bayes estimators]] |
| L4 Def 1.3 Bayes estimator | [[Loss functions and Bayes estimators]] |
| L4 Def 1.4-1.5 squared and absolute error loss | [[Loss functions and Bayes estimators]] |
| L4 Thm 2.1-2.2 posterior mean, posterior median | [[Loss functions and Bayes estimators]] |
| L5 Def 1.1 MLE argmax | [[Maximum likelihood estimator]] |
| L6 Thm 1.1 invariance | [[Invariance and consistency of the MLE]] |
| L6 Thm 1.2 consistency | [[Invariance and consistency of the MLE]] |
| L7 Def 1.1 sampling distribution | [[Sampling Distribution]]<br>[[Sample size from a sampling distribution]] |
| L8 Def 1.1 chi-square pdf | [[Chi-Square Distribution]] |
| L8 Thm 1.1 cX is Gamma | [[Chi-Square Distribution]] |
| L8 Thm 1.2 Z^2 is chi-square 1 | [[Chi-Square Distribution]] |
| L9 Thm 1.1 Xbar, S^2, independent | [[Joint distribution of the sample mean and sample variance]]<br>[[Proofs given in class]] |
| L9 Thm 1.2 sum (Z_i - Zbar)^2 is chi-square n-1 | [[Proofs given in class]] |
| L10 Def 1.1 t = Z / sqrt(Y/m) | [[t Distribution]]<br>[[Proofs given in class]] |
| L10 Thm 1.1 t pdf | [[t Distribution]] |
| L10 Thm 2.1 root n (Xbar-mu)/S is t | [[t Distribution]]<br>[[Proofs given in class]] |
| L11 Def 1.1 confidence interval | [[Standard normal table and quantiles]]<br>[[Confidence interval for a normal mean]]<br>[[Interpreting a confidence interval]]<br>[[Pivotal quantity and the CI for a variance]]<br>[[Bayesian credible interval]]<br>[[Sample size for a confidence interval]]<br>[[Proofs given in class]] |
| L11 Thm 2.1 known sigma z interval | [[Confidence interval for a normal mean]]<br>[[Sample size for a confidence interval]] |
| L11 Thm 2.2 unknown sigma t interval | [[Confidence interval for a normal mean]] |
| L11 Def 4.1 pivotal quantity | [[Pivotal quantity and the CI for a variance]]<br>[[Proofs given in class]] |
| L11 Def 5.1 Bayesian credible interval | [[Interpreting a confidence interval]]<br>[[Bayesian credible interval]] |
| L12 Def 1.1-1.2 unbiased, bias | [[Expectation and variance rules]]<br>[[Unbiased estimator and bias]]<br>[[Mean squared error and the bias-variance decomposition]]<br>[[Proofs given in class]] |
| L12 Def 2.1 / Thm 2.1 MSE decomposition | [[Mean squared error and the bias-variance decomposition]]<br>[[Proofs given in class]] |
| L13 Def 2.1 null and alternative, Theta_0 | [[Null and alternative, simple and composite, one and two-sided]]<br>[[Type I and II error, power function, level and size]]<br>[[Confidence intervals and tests are the same thing]] |
| L13 Def 2.2 simple vs composite | [[Null and alternative, simple and composite, one and two-sided]]<br>[[Type I and II error, power function, level and size]] |
| L13 Def 2.3 one-sided vs two-sided | [[Null and alternative, simple and composite, one and two-sided]]<br>[[p-value]]<br>[[Confidence intervals and tests are the same thing]] |
| L13 Def 3.1 test statistic, rejection region | [[Test Statistic and Rejection Region]] |
| L13 Def 4.1 power function phi(Tgiventheta) | [[Type I and II error, power function, level and size]] |
| L13 Def 4.2 level alpha | [[Type I and II error, power function, level and size]]<br>[[p-value]]<br>[[Confidence intervals and tests are the same thing]] |
| L13 Def 5.1 p-value | [[p-value]] |
| L14 Thm 3.1 minimize a alpha + b beta | [[Proofs given in class]] |
| L14 Thm 3.2 Neyman-Pearson | [[Most powerful test at level alpha_0 (Neyman-Pearson)]] |
| L16 Thm 2.1 two-sample U | [[Two-sample t test (equal variances)]] |
| L17 Thm 2.1 chi-square goodness of fit | [[Chi-square goodness-of-fit test]] |
| L17 Thm 3.1 independence, (R-1)(C-1) | [[Chi-square test of independence (contingency table)]] |
| L18 Thm 2.1 Bayesian 2x2 cost rule | [[Bayesian test with costs w0 and w1]]<br>[[Proofs given in class]] |

## Review guide and exam coverage

| Guide item | Terms |
|---|---|
| Midterm 1 / Basics: population, sample, parameter | [[Population, sample, parameter, statistic, estimator]] |
| Midterm 1 / Basics: [[frequentist vs Bayesian]] inference | [[Frequentist vs Bayesian]] |
| Midterm 1 / Basics: [[likelihood function]] | [[Likelihood Function]] |
| Midterm 1 / Bayes: prior | [[Prior Distribution]] |
| Midterm 1 / Bayes: posterior and Bayes theorem with the marginal | [[Posterior distribution and kernel matching]] |
| Midterm 1 / Bayes: conjugacy, Beta-Bernoulli, Gamma-Poisson, Normal-Normal | [[Conjugate priors (Beta-Bernoulli, Gamma-Poisson, Normal-Normal)]] |
| Midterm 1 / Bayes: loss, posterior expected loss, Bayes estimator | [[Loss functions and Bayes estimators]] |
| Midterm 1 / Bayes: squared error gives the mean, absolute error the median | [[Loss functions and Bayes estimators]] |
| Midterm 1 / MLE: definition and the five-step procedure with edge cases | [[Maximum likelihood estimator]]<br>[[MLE edge case, support depends on theta]] |
| Midterm 1 / MLE: invariance, consistency | [[Invariance and consistency of the MLE]] |
| Midterm 2 / Sampling distributions, including those of MLEs | [[Sampling Distribution]]<br>[[Sample size from a sampling distribution]]<br>[[MLE edge case, support depends on theta]] |
| Midterm 2 / Chi-square: pdf, mean, variance, additivity, Z squared, sum of squares | [[Chi-Square Distribution]] |
| Midterm 2 / Chi-square: cX is Gamma, using the chi-square table | [[Chi-Square Distribution]]<br>[[Build a chi-square or t variable and read probabilities]] |
| Midterm 2 / Sample mean normal, sample variance chi-square, independent | [[Joint distribution of the sample mean and sample variance]]<br>[[Proofs given in class]] |
| Midterm 2 / t: definition, symmetry, mean, variance, limit, pdf, table | [[t Distribution]] |
| Midterm 2 / t: root n (Xbar minus mu) over S is t with n-1 df | [[t Distribution]]<br>[[Proofs given in class]] |
| Midterm 2 / CI: definition; normal mean with known and unknown sigma | [[Confidence interval for a normal mean]] |
| Midterm 2 / CI: other parameters (variance), pivotal quantities | [[Pivotal quantity and the CI for a variance]] |
| Midterm 2 / CI: long-run [[frequency]] interpretation | [[Interpreting a confidence interval]] |
| Final / [[Unbiased estimator]], bias | [[Unbiased estimator and bias]] |
| Final / MSE and its decomposition | [[Mean squared error and the bias-variance decomposition]] |
| Final / [[Null and alternative, simple and composite, one and two-sided]] | [[Null and alternative, simple and composite, one and two-sided]] |
| Final / Test statistic, rejection region | [[Test Statistic and Rejection Region]] |
| Final / Type I and II error, [[power function]], level | [[Type I and II error, power function, level and size]] |
| Final / p-value | [[p-value]] |
| Final / Minimize a alpha + b beta: likelihood ratio above a over b | [[Minimize a alpha plus b beta, likelihood ratio test]] |
| Final / Most powerful level alpha_0 test | [[Most powerful test at level alpha_0 (Neyman-Pearson)]] |
| Final / [[One-sample t test]], one and two-sided rejection regions | [[One-sample t test]]<br>[[Bracket a p-value from the t table]] |
| Final / [[Paired t test]] on differences | [[Paired t Test]] |
| Final / [[Two-sample t test]], statistic U with m+n-2 df | [[Two-sample t test (equal variances)]] |
| Final / Chi-square goodness of fit, expected counts, k-1 df | [[Chi-square goodness-of-fit test]] |
| Final / Contingency table independence, (R-1)(C-1) df | [[Chi-square test of independence (contingency table)]] |

Practice: 152 course problems mapped (listed in each term note). Every method has at least one problem or exam part behind it.
Certified: 0 of 50 (set `certified = true` in the TOML once you have checked a term).

## All term notes (live, from their YAML)

```dataview
TABLE WITHOUT ID file.link AS "Term", cue AS "Cue", operation AS "Operation", prereqs AS "Rests on"
FROM ""
WHERE parent = this.file.link
SORT ontology_id ASC
```
