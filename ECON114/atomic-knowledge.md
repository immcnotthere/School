# ECON 114 atomic knowledge

One idea in each row. A row whose source says "assumed there" is groundwork that the text uses without explaining it.
All rows start as `review`: nobody has checked yet that you hold them. `sentences/` ties each sentence of the sources
to these rows; run `python3 sentences/check.py` after a change.

- Read in full: *Introduction to Econometrics with R* (Hanck, Arnold, Gerber, Schmelzer; CC BY-NC-SA 4.0), sections 5.4, 8,
  9, 11, 12 and 15.4, text only; MIT 14.32 (spring 2007), five recitation sheets and problem sets 0 to 6.
- Not read: Wooldridge, *Introductory Econometrics*. The MIT sheets set problems from it, and there is no copy here.
  The MIT course page here has no lecture notes, only recitations, problem sets, a syllabus and a reading list.
- The book's definitions often follow Stock and Watson, so its chapter numbers match theirs.

## Groundwork: chance, averages and samples

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E001 | Joint distribution | The chance (or share) of each pair of values of two variables, taken together. | — | What does one cell of a race-by-sex table of shares tell you? | review | MIT 14.32 problem set 0 (assumed there) |
| E002 | Marginal distribution | The distribution of one variable alone: add the joint distribution over all values of the other. | E001 | You have the race-by-sex table. How do you get the distribution of sex? | review | MIT 14.32 problem set 0 (assumed there) |
| E003 | Conditional distribution | P(Y = y \| X = x) = P(X = x and Y = y) / P(X = x): the distribution of Y among the cases with X = x. | E001, E002 | What do you divide by to go from a joint share to a share within one group? | review | MIT 14.32 problem set 0 (assumed there) |
| E004 | Conditional expectation function | E[Y \| X = x], the average of Y among the cases with X = x, seen as a function of x. | E003, E009 | What is plotted when you graph average earnings by age group? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E005 | Bayes' rule | P(A \| B) = P(B \| A) P(A) / P(B). It turns the chance of a sign given a cause into the chance of the cause given the sign. | E003 | You know how often users test positive. What else do you need for the chance that a positive person uses? | review | MIT 14.32 problem set 0 (assumed there) |
| E006 | Total probability | P(B) = P(B \| A) P(A) + P(B \| not A) P(not A). | E003 | 90% of users and 10% of non-users test positive, and 20% use. What share tests positive? | review | MIT 14.32 problem set 0 (assumed there) |
| E007 | Waiting for the first success | With the same chance p on each independent try, P(first success on try t) = (1 − p)^(t−1) p (the geometric distribution). | — | What is the chance that the first success comes on try 3? | review | MIT 14.32 problem set 0 (assumed there) |
| E008 | Average wait | With chance p per try, the first success takes 1/p tries on average. | E007, E009 | Chance 0.20 a month: how many months on average? | review | MIT 14.32 problem set 0 (assumed there) |
| E009 | Expectation | E[Y], the average of Y with each value weighted by its chance. | — | How do you average values that are not equally likely? | review | MIT 14.32 problem set 0 (assumed there) |
| E010 | Variance | Var(Y) = E[(Y − E[Y])²], the average squared distance from the mean. | E009 | What is squared, and what is averaged? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E011 | Covariance | Cov(X, Y) = E[(X − E[X])(Y − E[Y])]. Positive when X and Y tend to be above their means together. | E009 | What sign does it have if high X goes with low Y? | review | MIT 14.32 recitation 5/4 (assumed there) |
| E012 | Correlation | Cov(X, Y) divided by the two standard deviations. | E010, E011 | What does dividing remove? | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E288 | Correlation lies between −1 and 1 | It reaches −1 or 1 only when all points lie on one line. | E012 | What does a correlation of 0.61 tell you that a covariance of 0.61 does not? | review | Introduction to Econometrics with R, Ch.12 (assumed there) |
| E013 | Variance of a scaled variable | Var(aY) = a² Var(Y). | E010 | You divide a variable by c. What happens to its variance? | review | MIT 14.32 recitation 5/4 (assumed there) |
| E014 | Variance of a sample mean | With n independent draws of variance σ², the mean of the sample has variance σ²/n. | E010, E013 | The sample is four times as big. What happens to the variance of its mean? | review | MIT 14.32 problem set 1 (assumed there) |
| E015 | Sampling distribution | The distribution of a statistic over all the samples you could have drawn. | — | You draw 500 samples and take 500 means. What does their histogram show? | review | MIT 14.32 problem set 1 (assumed there) |
| E016 | Central limit theorem | For large samples, the sample mean is roughly normally distributed, whatever the shape of the data (if its variance is finite). | E014, E015 | Which distribution gets close to normal: the data, or the mean of the sample? | review | MIT 14.32 problem set 1 (assumed there) |
| E017 | Law of large numbers | As the sample grows, a sample average settles on the population average. | E009 | What justifies putting sample covariances in place of population ones? | review | Introduction to Econometrics with R, Ch.12 (assumed there) |
| E018 | Unbiased | An estimator is unbiased if its average over all samples is the true value. | E009, E015 | Does unbiased mean that your one estimate is right? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) (assumed there) |
| E019 | Consistent | An estimator is consistent if it settles on the true value as the sample grows. | E015, E017 | Which failure does more data not cure? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) (assumed there) |
| E020 | Standard error | The estimated standard deviation of an estimator's sampling distribution. | E010, E015 | What spread does it describe: of the data or of the estimate? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E021 | Null and alternative | The null is the claim about a coefficient that you test; the alternative is what holds if the null is false. | — | Write the null for "X has no effect". | review | MIT 14.32 problem set 1 (assumed there) |
| E022 | t statistic | (estimate − value under the null) / standard error. | E020, E021 | An estimate is −0.0423 with standard error 0.0048. What is t for a null of zero? | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E023 | Significance level | The chance of rejecting a true null that you accept in advance, often 5%. It is the size a test is meant to have. | E021 | A 5% test rejects a true null how often? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E024 | p-value | The chance, if the null is true, of a result at least as far from it as yours. | E021 | The chance of what, given what? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E289 | Rejecting by p-value | Reject the null when the p-value is below the significance level. | E023, E024 | p = 0.03. At 5%? At 1%? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E025 | 95% confidence interval | In large samples: estimate ± 1.96 standard errors. | E016, E020 | Estimate 2, standard error 0.5. Which interval? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) (assumed there) |
| E290 | What the 95% means | Of all intervals made this way, 95% hold the true value. | E025 | Is it the interval or the true value that changes from sample to sample? | review | MIT 14.32 problem set 0 (assumed there) |
| E026 | One-tailed test | A test whose alternative points one way, so only results on that side count against the null. | E021, E024 | When does theory give you a reason to look on one side only? | review | MIT 14.32 problem set 1 (assumed there) |
| E027 | Variance of a difference in means | For two independent groups: σ₁²/n₁ + σ₂²/n₂. | E014 | Why do you add the two variances when you subtract the means? | review | MIT 14.32 problem set 0 (assumed there) |
| E028 | Equal-variance t test | Compares two means and assumes that both groups have the same variance, so the data are pooled for one estimate of it. | E022, E027 | What is pooled? | review | MIT 14.32 problem set 1 (assumed there) |
| E286 | A regression on a dummy is the equal-variance t test | Plain OLS output uses one error variance, so its t statistic for a dummy equals the pooled t test. | E028, E046, E070 | Which t test does robust regression output come close to? | review | MIT 14.32 problem set 2 (assumed there) |
| E029 | Unequal-variance t test | Compares two means with a separate variance for each group. | E022, E027 | Which t test do you want if one group is far more spread out? | review | MIT 14.32 problem set 1 (assumed there) |
| E030 | Expected count under independence | (row total × column total) / n: the count a cell would have if the two variables had nothing to do with each other. | E002 | Row total 40, column total 30, n = 100. What count do you expect? | review | MIT 14.32 problem set 0 (assumed there) |
| E031 | Chi-square test of independence | Adds (count − expected count)² / expected count over all cells. A large sum speaks against independence. | E021, E030 | What would the sum be if all counts matched? | review | MIT 14.32 problem set 0 (assumed there) |
| E032 | Variance of a share | A sample share of size n has variance p(1 − p)/n. | E014 | At which p is a share hardest to measure? | review | MIT 14.32 problem set 0 (assumed there) |
| E033 | Best split of an experiment | If both groups cost the same and have the same variance, equal groups make the difference in means most precise. | E027 | Why not put 90% in the treatment group? | review | MIT 14.32 problem set 1 (assumed there) |
| E034 | Best split when the groups cost different amounts | The most precise split for a fixed budget has n₁/n₂ = √(cost of one in group 2 / cost of one in group 1). | E033 | Treated people cost four times as much. How many controls per treated person? | review | MIT 14.32 problem set 1 (assumed there) |
| E035 | Present value | An amount received J years from now is worth amount/(1 + r)^J today. | — | What is 121 in two years worth today at 10%? | review | MIT 14.32 problem set 2 (assumed there) |
| E036 | Equal present values over time | If holding longer must not pay more, prices obey f(J) = f(0)(1 + r)^J. | E035 | Why would nobody sell now if waiting paid more? | review | MIT 14.32 problem set 2 |
| E037 | Growth as a straight line in logs | ln f(J) = ln f(0) + ln(1 + r) · J, so a regression of log price on age has slope ln(1 + r). | E036 | What do the intercept and the slope stand for? | review | MIT 14.32 problem set 2 (assumed there) |
| E038 | Rate from a log slope | If the slope is b, then r = e^b − 1, close to b when b is small. | E037 | The slope is 0.03. What is r? | review | MIT 14.32 problem set 2 (assumed there) |
| E039 | Cobb-Douglas form | A product of powers such as A·W^β·H^γ. Its log is linear: ln A + β ln W + γ ln H. | — | How do you make a product of powers ready for OLS? | review | MIT 14.32 problem set 3 (assumed there) |

## Groundwork: regression

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E040 | Regression model | Y = β₀ + β₁X + u: a line for the average of Y, plus an error. | E004 | What does β₁ say about a one-unit change in X? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E041 | Error term | u, everything that moves Y other than the regressors. | E040 | Name something in u when wages are regressed on schooling. | review | MIT 14.32 recitation 5/4 (assumed there) |
| E042 | OLS | Ordinary least squares picks the coefficients that make the sum of squared residuals as small as possible. | E040, E043 | What exactly is made small? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) (assumed there) |
| E043 | Residual | û = Y − Ŷ, the data less the fitted value. It stands in for the error, which you never see. | E041 | Which can you compute: u or û? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E044 | Slope as covariance over variance | With one regressor, β̂₁ = sample Cov(X, Y) / sample Var(X). | E011, E042 | What happens to the slope if X and Y do not move together? | review | MIT 14.32 recitation 5/4 (assumed there) |
| E045 | Dummy variable | A variable that is 1 if something holds and 0 if not. | — | Code "has a college degree" as a number. | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E046 | Regression on one dummy | The intercept is the mean of the 0 group and the slope is the difference between the two group means. | E004, E044, E045 | Why does this regression hit both group means exactly? | review | MIT 14.32 problem set 2 (assumed there) |
| E047 | Coefficient in a multiple regression | βⱼ is the change in average Y for one more unit of Xⱼ with the other regressors held fixed. | E040 | Which words must you add that a simple regression does not need? | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E048 | Partialling out | Regress X₁ on the other regressors, keep the residuals, and regress Y on them: the slope is the multiple regression coefficient of X₁. | E043, E047 | Which part of X₁ does its coefficient use? | review | MIT 14.32 recitation 5/11 (assumed there) |
| E049 | Exogeneity | E(u \| X) = 0: the regressors carry no information about the error. This is the first least squares assumption. | E004, E041 | Schooling goes with ability, and ability is in u. Does it hold? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) (assumed there) |
| E050 | Independent draws | The observations are drawn independently from the same population (i.i.d.). | E001 | Why do yearly data on one country usually break this? | review | MIT 14.32 problem set 5 (assumed there) |
| E051 | Outliers are unlikely | The variables have finite fourth moments, so wild values are too rare to steer the estimate. | E010 | Which estimate can one wild value ruin? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) (assumed there) |
| E052 | When OLS is unbiased and consistent | OLS is both if the regressors are exogenous, the draws are independent and large outliers are unlikely. Equal error variances are not needed. | E018, E019, E042, E049, E050, E051 | Which assumption about variances is missing from this list? | review | Introduction to Econometrics with R, Ch.9 |
| E053 | Gauss-Markov theorem | If the errors are exogenous, have equal variances and are uncorrelated with each other, OLS has the smallest variance of all linear unbiased estimators (BLUE). | E052, E067 | Which two failures cost OLS the word "best"? | review | MIT 14.32 recitation 4/27 (assumed there) |
| E054 | F test | Tests several restrictions on the coefficients at once. | E021 | Why not run two separate t tests for β₂ = 0 and β₃ = 0? | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E055 | Restrictions as a matrix | Several linear restrictions are written Rβ = s, one row of R for each. | E054 | Which row says β₂ = 0 among β₀ … β₃? | review | Introduction to Econometrics with R, Ch.8 |
| E056 | R² | The share of the variation in Y that the regression accounts for. | E042 | A first stage has R² = 0.47. Say it in words. | review | Introduction to Econometrics with R, Ch.12 (assumed there) |
| E057 | Adjusted R² | R² with a penalty for each added regressor, so it can fall when a useless one is added. | E056 | Why compare models of different size with this one? | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E058 | Omitted variable bias | It arises when a left-out variable moves Y and is also correlated with a regressor that is in the model. | E041, E049 | Which two conditions must both hold? | review | Introduction to Econometrics with R, Ch.9 |
| E059 | Size of omitted variable bias | The short regression gives β + γδ in large samples: γ is the effect of the left-out variable, δ the slope from regressing it on X. | E044, E058 | Ability raises wages and goes with schooling. Which way is the schooling coefficient off? | review | MIT 14.32 recitation 5/4 |
| E060 | Full set of dummies | For g groups use g − 1 dummies; the group left out is the one the others are compared with. | E045, E062 | Five race groups: how many dummies, and what does each measure? | review | Introduction to Econometrics with R, Ch.11 (assumed there) |
| E061 | Prediction from a regression | Put chosen values of the regressors into the fitted equation. | E042 | How do you forecast the price of a 1984 wine? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) (assumed there) |
| E062 | Perfect multicollinearity | One regressor is an exact linear combination of the others (the constant included), so their coefficients cannot be told apart. | E047 | Why can dummies for all groups not stand beside a constant? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) (assumed there) |
| E063 | Standard error of the regression | SER = √(Σû²/(n − 2)) with one regressor: the typical size of a residual. | E043 | Why is a root needed? | review | Introduction to Econometrics with R, Ch.5 |
| E064 | Panel data | The same units (states, people) observed in several periods. | — | What makes 48 states in 1985 and 1995 a panel? | review | Introduction to Econometrics with R, Ch.9 (assumed there) |
| E065 | Potential experience | Age − years of schooling − 6: the years a person could have worked since school. | — | Why "potential" and not "actual"? | review | MIT 14.32 problem set 4 (assumed there) |
| E066 | Ability bias | In a regression of wages on schooling, unmeasured ability sits in the error and goes with schooling, so the slope is not the effect of schooling. | E058 | Why do test scores as a control not fully settle it? | review | MIT 14.32 recitation 5/4 |

## Heteroskedasticity

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E067 | Homoskedastic errors | Var(u \| X = x) is the same number σ² for all x. | E010, E041 | What would a plot of residuals against X look like? | review | Introduction to Econometrics with R, Ch.5 (Key Concepts) |
| E068 | Heteroskedastic errors | Var(u \| X = x) changes with x. | E067 | Why might wages spread out more at high schooling? | review | Introduction to Econometrics with R, Ch.5 (Key Concepts) |
| E069 | Seeing heteroskedasticity | In a plot, the points spread out from the regression line by different amounts at different values of X. | E043, E068 | What does a fan shape tell you? | review | Introduction to Econometrics with R, Ch.5 (assumed there) |
| E070 | Homoskedasticity-only standard error | With one regressor: √(SER² / Σ(Xᵢ − X̄)²). It is right only if the errors are homoskedastic. | E020, E063, E067 | Which single number for spread does it use for all observations? | review | Introduction to Econometrics with R, Ch.5 |
| E071 | Heteroskedasticity leaves the coefficients alone | OLS stays unbiased and consistent, because exogeneity does not mention the variance. | E052, E068 | Which part of the output can you still trust? | review | MIT 14.32 recitation 4/20 (assumed there) |
| E072 | Heteroskedasticity breaks the usual standard errors | The homoskedasticity-only formula no longer settles on the true spread of β̂, however large the sample. | E019, E068, E070 | Does a bigger sample repair it? | review | Introduction to Econometrics with R, Ch.5 |
| E073 | Wrong standard errors spoil tests and intervals | The t statistic is no longer standard normal, so a 5% test rejects a true null more or less often than 5% and a 95% interval does not cover 95%. | E022, E023, E025 | What goes wrong with a test if the standard error is too small? | review | Introduction to Econometrics with R, Ch.5 |
| E074 | Robust standard error | Lets each observation bring its own û²: √( (1/n) · mean of (Xᵢ − X̄)²ûᵢ² / [mean of (Xᵢ − X̄)²]² ). Valid with or without heteroskedasticity (Eicker-Huber-White). | E043, E068, E070 | Where does each observation's own spread enter? | review | Introduction to Econometrics with R, Ch.5 |
| E075 | Small-sample correction HC1 | Divides by n − 2 in place of n in the numerator of the robust formula. Stata uses it by default. | E074 | Why do Stata and a hand calculation differ a little? | review | Introduction to Econometrics with R, Ch.5 |
| E076 | Robust in a multiple regression | Use the same formula with X₁ replaced by what is left of it after partialling out the other regressors. | E048, E074 | What stands in for X₁ − X̄? | review | MIT 14.32 recitation 4/20 |
| E077 | Robust as the default habit | Theory rarely says how the variance changes, so many economists keep OLS and report robust standard errors. | E074 | What do you give up compared with a correct variance model? | review | MIT 14.32 recitation 4/20 |
| E078 | Variance model | Var(u \| X) = σ² g(X), with a formula for g that you choose and must believe. | E068 | What does g say, and what does σ² say? | review | MIT 14.32 recitation 4/20 |
| E079 | Keeping a modelled variance positive | Write the variance as an exponential, since e to any power is above zero. | E078 | Why is a plain linear variance model risky? | review | MIT 14.32 recitation 4/20 |
| E080 | GLS weighting | Divide each variable, the constant included, by √g(X) and run OLS on the result. | E042, E078 | Which observations get less weight? | review | MIT 14.32 recitation 4/20 |
| E081 | Why the weighting works | Var(u/√g) = σ²g/g = σ²: the new error is homoskedastic. | E013, E080 | Which rule about variances gives the g in the denominator? | review | MIT 14.32 recitation 4/20 |
| E082 | GLS needs a known g | The parameters in g are almost never known, so GLS as it stands cannot be run. | E080 | What does "feasible" repair? | review | MIT 14.32 recitation 4/20 |
| E083 | Residuals stand in for errors | OLS stays consistent, so its residuals can be used to learn about the variance or the correlation of the errors. | E043, E071 | Why may a method start from an OLS that is not efficient? | review | MIT 14.32 recitation 4/20 |
| E084 | Estimating the variance model | Regress the squared OLS residuals on the terms in g. The fitted values estimate g, up to a constant that does not matter. | E078, E083 | Why are the residuals squared first? | review | MIT 14.32 recitation 4/20 |
| E085 | Feasible GLS | GLS with the estimated g in place of the true one. | E080, E082, E084 | List the three regressions in order. | review | MIT 14.32 recitation 4/20 |
| E086 | Feasible GLS in large samples | It has the same distribution as GLS with the true g, if the variance model is right. | E019, E085 | What does the "if" protect? | review | MIT 14.32 recitation 4/20 |
| E087 | Idea behind tests for heteroskedasticity | Check whether the squared residuals are related to the regressors. | E068, E083 | What is the null in terms of the squared residuals? | review | MIT 14.32 recitation 4/20 |
| E088 | Breusch-Pagan test | Regress û² on the regressors and F-test that all their slopes are zero. | E054, E087 | A small p-value says what about the errors? | review | MIT 14.32 recitation 4/20 |
| E089 | White test | Breusch-Pagan with squares and products of the regressors added, so it catches more patterns but uses more terms. | E088 | Which pattern could Breusch-Pagan miss? | review | MIT 14.32 recitation 4/20 |
| E090 | LM form of the test | Uses n·R² of the squared-residual regression, compared with a chi-square, in place of the F statistic. | E056, E088 | Which two numbers do you multiply? | review | MIT 14.32 recitation 4/20 |
| E091 | Checking a test by simulation | Make many samples where the null is true and count how often the test rejects. The share should be the significance level. | E023 | A 5% test rejects 8% of such samples. What is wrong? | review | Introduction to Econometrics with R, Ch.5 |

## Serial correlation

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E092 | Serial correlation | The errors of different periods are correlated: Cov(u_t, u_s) ≠ 0 for some t ≠ s. Also called autocorrelation. | E011, E041, E050 | Which assumption about the draws fails? | review | Introduction to Econometrics with R, Ch.9 |
| E093 | Where serial correlation comes from | Left-out causes of Y that last from one period to the next. | E041, E092 | A strike lasts three quarters and is not in the model. What do the errors look like? | review | Introduction to Econometrics with R, Ch.15 |
| E094 | Serial correlation leaves the coefficients alone | OLS stays unbiased and consistent as long as the regressors are exogenous. | E049, E052, E092 | Which kind of regressor can break this? (Think of last period's Y.) | review | Introduction to Econometrics with R, Ch.15 |
| E095 | Serial correlation breaks the standard errors | Both the usual and the heteroskedasticity-robust standard errors are wrong, often too small. | E074, E092 | Why does "robust" not save you here? | review | Introduction to Econometrics with R, Ch.15 (Key Concepts) |
| E096 | OLS is no longer best | With serial correlation or heteroskedasticity a weighted or differenced estimator can have a smaller variance. | E053, E068, E092 | Which theorem stops applying? | review | MIT 14.32 recitation 4/27 |
| E097 | AR(1) errors | u_t = ρu_{t−1} + e_t: this period's error is a share ρ of the last one plus a new shock e_t that is uncorrelated over time. | E092 | What is carried over, and what is new? | review | MIT 14.32 recitation 4/27 |
| E098 | \|ρ\| < 1: shocks fade | The effect of a shock shrinks by the factor ρ each period. | E097 | With ρ = 0.5, how much of a shock is left after three periods? | review | MIT 14.32 recitation 4/27 (assumed there) |
| E099 | ρ = 1: shocks stay | Each shock is kept in full forever (a random walk). | E097 | What does u_t equal if you add up the past? | review | MIT 14.32 recitation 4/27 (assumed there) |
| E100 | ρ > 1: shocks grow | The effect of a shock gets larger each period, so the series explodes. | E097 | Why is this case rare in economic data? | review | MIT 14.32 recitation 4/27 (assumed there) |
| E101 | Quasi-differencing | Subtract ρ times last period's equation: y_t − ρy_{t−1} = α(1 − ρ) + β(x_t − ρx_{t−1}) + e_t. | E097 | What happens to the intercept? | review | MIT 14.32 recitation 4/27 |
| E102 | Why quasi-differencing works | u_t − ρu_{t−1} = e_t, an error with no serial correlation, so OLS on the new variables is best again. | E053, E101 | Which piece of the error disappears? | review | MIT 14.32 recitation 4/27 |
| E103 | Saving the first observation | Quasi-differencing loses period 1. Prais-Winsten keeps it by multiplying it by √(1 − ρ²). | E101 | Why can period 1 not be differenced? | review | MIT 14.32 recitation 4/27 |
| E104 | Estimating ρ | Regress the OLS residual û_t on û_{t−1}; the slope is ρ̂. | E083, E097 | Why is ρ̂ usable although OLS is not best here? | review | MIT 14.32 recitation 4/27 |
| E105 | Feasible GLS for AR(1) | OLS, then ρ̂ from its residuals, then quasi-difference with ρ̂, then OLS again. | E101, E104 | What does each step hand to the next? | review | MIT 14.32 recitation 4/27 |
| E106 | What feasible GLS for AR(1) buys | In large samples it is efficient and its standard errors are valid, if the errors really are AR(1). | E105 | What if the errors follow another pattern? | review | MIT 14.32 recitation 4/27 |
| E107 | Iterating | Take new residuals with the new coefficients, estimate ρ again and repeat until the numbers stop changing. | E105 | When do you stop? | review | MIT 14.32 recitation 4/27 |
| E291 | When iterating helps | In small samples, where one round can give an inefficient estimate; in large samples one round is enough. | E107 | What does a second round buy with 10,000 periods? | review | MIT 14.32 recitation 4/27 |
| E108 | Which residuals to use when iterating | Those of the original equation, û_t = y_t − α̂ − β̂x_t. The residuals of the differenced equation estimate e_t. | E043, E107 | You use the wrong ones. Which quantity would you be regressing on its own past? | review | MIT 14.32 recitation 4/27 |
| E109 | Testing for AR(1) by regression | t-test the slope of û_t on û_{t−1} against zero. | E022, E104 | What is the null in words? | review | MIT 14.32 recitation 4/27 |
| E110 | Durbin-Watson statistic | DW = Σ(û_t − û_{t−1})² / Σû_t², a check for first-order serial correlation. | E043, E092 | What makes the top small? | review | MIT 14.32 recitation 4/27 |
| E111 | Durbin-Watson and ρ̂ | DW ≈ 2(1 − ρ̂). | E104, E110 | ρ̂ = 0.4. What is DW? | review | MIT 14.32 recitation 4/27 |
| E112 | Reading Durbin-Watson | Near 2: no sign of serial correlation. Near 0: positive. Near 4: negative. | E111 | DW = 0.6. What do you conclude? | review | MIT 14.32 recitation 4/27 |
| E113 | Durbin-Watson's grey zone | Its critical values depend on the regressors, so there is a range where the test gives no answer. | E110 | Which two bounds do the tables give? | review | MIT 14.32 recitation 4/27 |
| E114 | HAC standard errors | Standard errors that stay valid under both heteroskedasticity and autocorrelation. The coefficients are still OLS. | E074, E095 | What does each letter in HAC stand for? | review | Introduction to Econometrics with R, Ch.15 (Key Concepts) |
| E115 | Newey-West variance | The heteroskedasticity-robust variance times a correction factor f̂ for serial correlation. | E114 | What is f̂ if there is no serial correlation? | review | Introduction to Econometrics with R, Ch.15 |
| E116 | Newey-West correction factor | f̂ = 1 + 2 Σ_{j=1}^{m−1} ((m − j)/m) ρ̃_j, with ρ̃_j the correlation of v̂_t = (X_t − X̄)û_t with its value j periods back. | E012, E115 | Which lags count most? | review | Introduction to Econometrics with R, Ch.15 |
| E117 | Truncation parameter m | Says how many lags of the autocorrelation the Newey-West formula uses. | E116 | What does a larger m count that a smaller one leaves out? | review | Introduction to Econometrics with R, Ch.15 |
| E292 | Rule of thumb for m | m = 0.75·T^(1/3), rounded up. | E117 | T = 100. Which m? | review | Introduction to Econometrics with R, Ch.15 |
| E118 | Distributed lag model | Y_t depends on X_t and on past values of X. | E040 | Write the model with two lags. | review | Introduction to Econometrics with R, Ch.15 |

## Regression functions that bend

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E119 | What a straight line assumes | The effect of one more unit of X on Y is the same at all levels of X. | E040 | Is the tenth year of school worth as much as the sixteenth? | review | Introduction to Econometrics with R, Ch.8 |
| E120 | Nonlinear regression function | Y = f(X₁, …, X_k) + u where the effect of X on Y depends on the level of X or of another regressor. | E119 | Name an effect that shrinks as X grows. | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E121 | Effect of a change in a nonlinear model | ΔY = f(X₁ + ΔX₁, X₂, …) − f(X₁, X₂, …): two values of the function, then subtract. | E120 | Why do you have to say where you start? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E122 | Estimated effect of a change | The same difference with the fitted function: ΔŶ = f̂(X₁ + ΔX₁, …) − f̂(X₁, …). | E061, E121 | Income goes from 10 to 11. Which two predictions do you subtract? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E123 | Quadratic model | Y = β₀ + β₁X + β₂X² + u. | E120 | What does the sign of β₂ say about the curve? | review | Introduction to Econometrics with R, Ch.8 |
| E124 | Bent in X, still OLS | X² or ln X is one more column of data. OLS works because the model is linear in the coefficients. | E042, E120 | Is Y = β₀ + β₁X² linear in the sense that OLS needs? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E125 | Testing a line against a quadratic | t-test β₂ = 0. | E022, E123 | The t statistic is −8.81. What do you conclude? | review | Introduction to Econometrics with R, Ch.8 |
| E126 | Polynomial model | Y = β₀ + β₁X + β₂X² + … + β_rX^r + u, of degree r. | E123 | How many slopes does a cubic have? | review | Introduction to Econometrics with R, Ch.8 |
| E127 | Testing a line against a polynomial | F-test that all coefficients on X², …, X^r are zero, which is r − 1 restrictions. | E054, E126 | How many restrictions for a cubic? | review | Introduction to Econometrics with R, Ch.8 |
| E128 | Choosing the degree | Start with the largest r you would use and drop the top power while its t test does not reject. | E022, E126 | The cubic term has t = 1.45. What next? | review | Introduction to Econometrics with R, Ch.8 |
| E129 | Small degrees usually do | Economic relations tend to be smooth, so 2, 3 or 4 is a sensible largest degree. | E128 | What does a high degree risk? | review | Introduction to Econometrics with R, Ch.8 |
| E130 | No single slope in a polynomial | X² moves whenever X does, so β₁ alone is not the effect of X. Report ΔŶ at chosen values. | E047, E122, E123 | What is impossible about "X up by one, X² held fixed"? | review | Introduction to Econometrics with R, Ch.8 |
| E131 | Peak of a quadratic | The curve turns at X = −β₁/(2β₂). | E123 | Wages rise with 0.04 exp − 0.0008 exp². When do they peak? | review | MIT 14.32 problem set 4 (assumed there) |
| E132 | Polynomials run off at the ends | A cubic can swing hard where X is extreme and data are few, so do not trust its shape there. | E126 | Why does f(x) = x³ warn you? | review | Introduction to Econometrics with R, Ch.8 |
| E133 | Which range to believe | A fitted curve is precise where most of the data lie and vague in the tails. | E020, E061 | 90% of the districts lie between 17 and 23. Where do you compare two curves? | review | Introduction to Econometrics with R, Ch.8 |

## Logs

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E134 | Log changes are percentage changes | For a small change, Δ ln X ≈ ΔX/X. | — | ln X rises by 0.01. By what percentage does X rise? | review | Introduction to Econometrics with R, Ch.8 |
| E135 | Logs need positive numbers | Only a variable that is above zero can be put in logs. | — | Why not take the log of hours worked for people without a job? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E136 | Linear-log model | Y = β₀ + β₁ ln X + u: a 1% rise in X goes with 0.01·β₁ units of Y. | E134 | β̂₁ = 36.42. What does 1% more income do to the score? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E137 | Log-linear model | ln Y = β₀ + β₁X + u: one more unit of X goes with about 100·β₁ percent of Y. | E134 | β̂₁ = 0.0028. What does one more unit of X do? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E138 | Elasticity | The percentage change in Y for a 1% change in X. | E134 | Demand falls 0.94% when the price rises 1%. What is the elasticity? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E139 | Log-log model | ln Y = β₀ + β₁ ln X + u: β₁ is the elasticity. | E138 | Why can you read an elasticity straight off this output? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E140 | Going back from logs | e to the predicted ln Y is not the prediction of Y, because the average of e^u is not 1. | E061, E137 | Which part of the model spoils the simple step back? | review | Introduction to Econometrics with R, Ch.8 |
| E141 | Powers of a log | ln X, (ln X)², … can be used as regressors like powers of X. | E126, E136 | Is such a model still fit by OLS? | review | Introduction to Econometrics with R, Ch.8 |
| E142 | Comparing fits needs the same Y | R² and adjusted R² can be compared only between models with the same dependent variable, so not between Y and ln Y. | E057 | Why can a linear-log and a log-linear model not be ranked this way? | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E143 | Prefer the simpler of two equal fits | If two models fit about equally well, take the one with fewer terms. | E057 | Cubic and linear-log look alike. Which do you keep? | review | Introduction to Econometrics with R, Ch.8 |

## Interactions

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E144 | Interaction term | The product of two regressors, added as a regressor of its own. It lets the effect of one depend on the other. | E047 | What does the model without it force on you? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E145 | Two dummies and their product | In β₁D₁ + β₂D₂ + β₃D₁D₂, the effect of D₁ is β₁ + β₃D₂. | E045, E144 | What is the effect of D₁ in the group with D₂ = 1? | review | Introduction to Econometrics with R, Ch.8 |
| E146 | Difference between two effects | With two dummies, β₃ is how much the effect of D₁ differs between the two groups of D₂. | E145 | D₁ is a degree, D₂ is being a woman. What is β₃ in words? | review | Introduction to Econometrics with R, Ch.8 |
| E147 | Reading dummies by group means | Write the expected Y for each combination of the dummies and compare them. | E004, E045 | How many means are there with two dummies? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E148 | Two lines, same slope | β₀ + β₁X + β₂D: the dummy moves the line up or down. | E045, E047 | Which number is the gap between the lines? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E149 | Two lines, different slopes | β₀ + β₁X + β₂D + β₃XD: the group with D = 1 has intercept β₀ + β₂ and slope β₁ + β₃. | E144, E148 | Slopes −0.97 and −2.25: what is β₃? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E150 | Same start, different slopes | β₀ + β₁X + β₂XD: the lines meet at X = 0. It claims that D has no effect of its own there. | E149 | When is that claim sensible? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E151 | Two continuous regressors and their product | In β₁X₁ + β₂X₂ + β₃X₁X₂, one more unit of X₁ changes Y by β₁ + β₃X₂. | E144 | At X₂ = 8.78, β₁ = −1.12, β₃ = 0.0012: what is the slope? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E152 | What β₃ adds | Raise X₁ and X₂ by one each: Y changes by the two separate effects plus β₃. | E151 | Which part would you miss by adding the separate effects? | review | Introduction to Econometrics with R, Ch.8 (Key Concepts) |
| E153 | Do two groups share one relation? | Interact the group dummy with all the terms and F-test that all the interaction coefficients are zero. | E054, E149 | Why test them together? | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E154 | Significant and important are two questions | A difference can be clear statistically and still too small to matter. | E022 | Two curves differ with p < 0.05 and lie on top of each other. What do you report? | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E155 | Leave out what X works through | A variable through which X acts should not be held fixed: smaller classes cost more per pupil. | E047 | Why is spending per pupil left out when class size is the question? | review | Introduction to Econometrics with R, Ch.8 |

## Can the study be believed?

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E156 | Internal validity | The conclusions about cause are right for the population that was studied. | E049 | Which population does the word "internal" point to? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E157 | First condition for internal validity | The estimator of the causal effect is unbiased and consistent. | E018, E019, E156 | Which assumption about u does it rest on? | review | Introduction to Econometrics with R, Ch.9 |
| E158 | Second condition for internal validity | Tests have the size they claim and intervals the coverage they claim, so the standard errors must be right. | E073, E156 | Which two failures attack this condition only? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E159 | External validity | The conclusions carry over to other populations and settings. | E156 | A study of fourth graders in California: what would test it? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E160 | Differences between populations | External validity fails if the people studied differ from the people you care about in ways that change the effect. | E159 | Name such a difference for two states. | review | Introduction to Econometrics with R, Ch.9 |
| E161 | Differences between settings | External validity fails if laws, institutions or the time are different in ways that change the effect. | E159 | Name such a difference between two decades. | review | Introduction to Econometrics with R, Ch.9 |
| E162 | Adding a control: gain and cost | It lowers the risk of omitted variable bias but can raise the variance of the coefficient you want. | E020, E058 | When is the cost not worth it? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E163 | Choosing controls | Name the coefficient of interest, list the likely sources of bias before looking, start from a base model, then test the doubtful extras. | E022, E162 | Why decide before you look at the results? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E164 | Show all the models you tried | Put the different specifications in one table, so the reader sees what the extras change. | E163 | What would hiding them suggest? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E165 | When no control is available | Panel data, an instrument, or a randomized experiment can deal with a cause you cannot measure. | E058, E064, E220, E264 | Which of the three compares a unit with itself? | review | Introduction to Econometrics with R, Ch.9 |
| E166 | Wrong functional form | The fitted function has another shape than the true one, such as a line for Y = X². | E120 | What slope does a line find for Y = X² when X is spread evenly around zero? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E167 | Wrong form gives bias | The coefficients are biased and inconsistent. More data do not help. | E018, E019, E166 | What is it about "more data" that cannot fix a shape? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E168 | Plot the fit to see the form | Draw the data and the fitted function together. Residuals that are on one side over a range show a wrong shape. | E043, E166 | What pattern do the residuals make when a line is fitted to a curve? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E169 | Errors in variables | A regressor is recorded with error: you see X̃ in place of X. | E040 | Name a survey answer that people get wrong. | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E170 | Why a mismeasured regressor biases | The new error is u + β₁(X − X̃), which contains X̃, so regressor and error are correlated. | E049, E169 | Where does the mistake in X end up? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E171 | Classical measurement error | X̃ = X + w, where w has mean zero and is uncorrelated with X and with u. | E012, E169 | Give a case where people with high X report too low. | review | Introduction to Econometrics with R, Ch.9 |
| E172 | Attenuation | Under classical measurement error β̂₁ settles on β₁ · σ²_X/(σ²_X + σ²_w), which is closer to zero than β₁. | E170, E171 | Half of the variance of X̃ is noise. What share of β₁ is left? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E173 | Two extremes of measurement error | No noise: β̂₁ settles on β₁. Noise far larger than X: it settles on 0. | E172 | What does a very noisy X tell you about Y? | review | Introduction to Econometrics with R, Ch.9 |
| E174 | Undoing attenuation | If the variances are known, multiply β̂₁ by (σ²_X + σ²_w)/σ²_X. | E172 | 0.255 with both variances 10: what is the corrected slope? | review | Introduction to Econometrics with R, Ch.9 |
| E175 | Remedies for errors in variables | Measure X better, use an instrument, or correct with a model of the error. | E174, E220 | Which one needs no outside variable? | review | Introduction to Econometrics with R, Ch.9 |
| E176 | Data missing at random | Costs only sample size: the estimate is less precise and not biased. | E018, E020 | You lose a random half of the sample. What changes? | review | Introduction to Econometrics with R, Ch.9 |
| E177 | Data missing by the value of X | Also costs only sample size, since the line is the same for the X values that are left. | E049 | You keep only X < 45. Is the slope biased? | review | Introduction to Econometrics with R, Ch.9 |
| E178 | Sample selection | Whether a case is seen depends on Y, beyond the regressors. | E040 | Why does choosing cases by X alone not count? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E293 | Sample selection biases OLS | It makes the regressors correlated with the error, so OLS is biased and inconsistent. | E049, E178 | Do more cases, picked the same way, help? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E179 | Simultaneous causality | X affects Y and Y also affects X. | E040 | Do police reduce crime, or does crime bring police? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E180 | Why simultaneous causality biases | A shock u that moves Y also moves X, so X and u are correlated. | E049, E179 | Follow a demand shock from quantity to price. | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E181 | Market data are crossing points | Each observed price and quantity is where supply meets demand. A line through them is neither curve. | E179 | Both curves move from year to year. What do the points trace? | review | Introduction to Econometrics with R, Ch.9 |
| E182 | Five threats, one failure | Omitted variables, wrong form, errors in variables, sample selection and simultaneous causality all break E(u \| X) = 0. | E058, E166, E169, E178, E179, E049 | Which sixth and seventh threats leave this alone and hit the standard errors? | review | Introduction to Econometrics with R, Ch.9 (Key Concepts) |
| E183 | Predicting needs less than explaining | A regression can predict well although its coefficient is not causal. | E049, E061 | A parent uses class size to guess test scores. Does bias in the slope matter? | review | Introduction to Econometrics with R, Ch.9 |
| E184 | Standardizing a score | (score − mean) / standard deviation, so results are in standard deviations. | E010 | Why is this needed to compare two different tests? | review | Introduction to Econometrics with R, Ch.9 |
| E185 | Slope for a standardized Y | It is the original slope divided by the standard deviation of Y. | E184 | A 1.28-point gain with standard deviation 15.1: how many standard deviations? | review | Introduction to Econometrics with R, Ch.9 |

## Yes-or-no outcomes

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E186 | Binary dependent variable | Y is 1 or 0, such as a loan denied or not. | E045 | What is the average of such a Y? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E187 | Average of a yes-or-no variable | E(Y \| X) = P(Y = 1 \| X), so the regression function is a probability. | E004, E186 | What does a fitted value of 0.3 mean? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E188 | Linear probability model | The ordinary linear regression with a 0/1 dependent variable: P(Y = 1 \| X) = β₀ + β₁X₁ + … + β_kX_k. | E047, E187 | Which method fits it? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E189 | Reading a linear probability coefficient | βⱼ is the change in the probability that Y = 1 for one more unit of Xⱼ, the others fixed. 0.177 means 17.7 percentage points. | E188 | Percent or percentage points? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E190 | Its errors are always heteroskedastic | Var(Y \| X) = p(1 − p), and p moves with X. | E032, E068, E188 | For which p is the variance largest? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E294 | Linear probability model: robust errors always | Its errors cannot be homoskedastic, so use robust standard errors every time. | E074, E190 | Why need you not test for heteroskedasticity first? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E191 | Its R² says little | All data points sit at 0 or 1, so a line can never pass through them all. | E056, E188 | Why is a low R² no bad sign here? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E192 | Its flaw | A line leaves the range from 0 to 1: it can predict a probability below 0 or above 1. | E188 | −0.080 + 0.604·X: for which X is the answer negative? | review | Introduction to Econometrics with R, Ch.11 |
| E193 | Standard normal CDF Φ | Φ(z) = P(Z ≤ z) for a standard normal Z. It rises from 0 to 1 in an S shape. | — | What is Φ(0)? | review | Introduction to Econometrics with R, Ch.11 |
| E194 | Probit model | P(Y = 1 \| X) = Φ(β₀ + β₁X₁ + … + β_kX_k). | E187, E193 | Which part keeps the answer between 0 and 1? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E195 | Probit in two steps | Compute z = β₀ + β₁X₁ + …, then look up Φ(z). | E194 | z = −1.30. What do you look up? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E196 | Reading a probit coefficient | βⱼ is the change in z, not in the probability. | E195 | Why does the same β move the probability by different amounts? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E295 | Sign of a probit or logit coefficient | A positive β raises the probability, a negative one lowers it. | E193, E196 | Why can Φ not turn the direction round? | review | Introduction to Econometrics with R, Ch.11 (assumed there) |
| E197 | Effect on a probability | Compute the probability at the old X and at the new X and subtract. | E121, E194 | X goes from 0.3 to 0.4 in Φ(−2.19 + 2.97X). Set up the subtraction. | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E198 | Logistic CDF | F(x) = 1/(1 + e^(−x)), another S-shaped curve from 0 to 1. | — | What is F(0)? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E199 | Logit model | P(Y = 1 \| X) = F(β₀ + β₁X₁ + … + β_kX_k) with the logistic F. | E187, E198 | What is the only difference from probit? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E200 | Which of the three to use | Probit and logit bend and stay between 0 and 1; the linear model is easier to read. Their predictions are usually close. | E188, E194, E199 | Where on the X axis do they differ most? | review | Introduction to Econometrics with R, Ch.11 |
| E201 | Comparing two people | To state an effect in a probit or logit, predict for two people who differ in one trait only, with the other traits at typical values. | E197 | Why must you choose the other traits? | review | Introduction to Econometrics with R, Ch.11 |
| E202 | Not linear in the coefficients | In probit and logit the coefficients sit inside Φ or F, so OLS cannot estimate them. | E124, E194, E199 | How is this different from having X² in a model? | review | Introduction to Econometrics with R, Ch.11 |
| E203 | Nonlinear least squares | Choose the coefficients that minimise Σ[Y − Φ(b₀ + b₁X₁ + …)]². | E042, E202 | Which part of ordinary least squares stays the same? | review | Introduction to Econometrics with R, Ch.11 |
| E296 | Nonlinear least squares is not efficient | It is consistent, but other methods have a smaller variance. | E019, E203 | Which method is used in its place? | review | Introduction to Econometrics with R, Ch.11 |
| E204 | Likelihood function | The probability of the data you have, seen as a function of the unknown parameters. | E001 | What varies, and what stays fixed? | review | Introduction to Econometrics with R, Ch.11 |
| E205 | Maximum likelihood | Choose the parameter values that make the observed data most likely. | E204 | You see 7 heads in 10 tosses. Which p does it choose? | review | Introduction to Econometrics with R, Ch.11 |
| E206 | Why maximum likelihood is used | It has a smaller variance than nonlinear least squares in large samples. | E205, E296 | What does "more efficient" mean? | review | Introduction to Econometrics with R, Ch.11 |
| E207 | Inference after maximum likelihood | The estimates are roughly normal in large samples, so t statistics and confidence intervals work as usual. | E022, E025, E205 | What stays the same when you move from OLS to probit? | review | Introduction to Econometrics with R, Ch.11 |
| E208 | R² does not fit nonlinear models | R² and adjusted R² rest on a linear relation, so for probit and logit they have no clear meaning. | E057, E202 | What do you report in their place? | review | Introduction to Econometrics with R, Ch.11 |
| E209 | Share predicted correctly | Count a case as right if Y = 1 and the predicted probability is above 0.5, or Y = 0 and it is below. Report the share. | E187 | 12% are denied and you predict "never". What share is right? | review | Introduction to Econometrics with R, Ch.11 |
| E210 | What that share hides | A prediction of 0.51 counts the same as one of 0.99. | E209 | Which of two models with equal shares would you trust more? | review | Introduction to Econometrics with R, Ch.11 |
| E211 | Log-likelihood | The log of the likelihood. | E204 | Why is a sum easier to work with than a product? | review | Introduction to Econometrics with R, Ch.11 (assumed there) |
| E297 | The log-likelihood of yes-or-no data is never positive | A probability is at most 1, so its log is at most 0. | E211 | Which log-likelihood would a perfect model have? | review | Introduction to Econometrics with R, Ch.11 (assumed there) |
| E212 | Null model | The model with a constant only. | E040 | What does it predict for all cases? | review | Introduction to Econometrics with R, Ch.11 |
| E213 | Pseudo-R² | 1 − ln(likelihood of the full model) / ln(likelihood of the null model). | E211, E212 | The two are −800 and −1000. What is it? | review | Introduction to Econometrics with R, Ch.11 |
| E214 | Reading pseudo-R² | Near 0: the regressors add nothing. Near 1: the model gives the data a likelihood close to 1. | E213, E297 | What makes the fraction close to 1? | review | Introduction to Econometrics with R, Ch.11 |
| E215 | Saturated model | One parameter for each observation, so it fits perfectly. | E212 | Why is it a yardstick and not a useful model? | review | Introduction to Econometrics with R, Ch.11 |
| E216 | Deviance | −2 × (log-likelihood of your model − log-likelihood of the saturated model): how far the model is from a perfect fit. | E211, E215 | What is the deviance of a perfect fit? | review | Introduction to Econometrics with R, Ch.11 |
| E217 | Pseudo-R² from deviances | For a 0/1 outcome: 1 − deviance / null deviance, because the saturated log-likelihood is 0. | E213, E216 | Which two numbers in the R output do you need? | review | Introduction to Econometrics with R, Ch.11 |

## Instrumental variables

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E218 | Endogenous regressor | A regressor that is correlated with the error. | E012, E041 | Name three ways this comes about. | review | Introduction to Econometrics with R, Ch.12 |
| E219 | Exogenous regressor | A regressor that is not correlated with the error. | E049 | Why does random assignment make one? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) (assumed there) |
| E220 | Instrument | A variable Z that moves X and is not correlated with the error. It lets you use the clean part of the movement in X. | E218 | In which equation does Z not appear? | review | Introduction to Econometrics with R, Ch.12 |
| E221 | Relevance | Cov(Z, X) ≠ 0: the instrument is related to the endogenous regressor. | E011, E220 | Can you check this with data? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E222 | Exogeneity of the instrument | Cov(Z, u) = 0: the instrument is not related to the other causes of Y. | E011, E220 | With one instrument, can you check this with data? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E223 | Exclusion restriction | Z affects Y only through X. | E222 | People who live near a college earn more for other reasons. What fails? | review | MIT 14.32 recitation 5/4 |
| E224 | IV formula | Cov(Z, Y) = β Cov(Z, X) when Cov(Z, u) = 0, so β = Cov(Z, Y)/Cov(Z, X). | E221, E222 | Where is relevance needed? | review | MIT 14.32 recitation 5/4 |
| E225 | IV estimator | The sample covariance of Z and Y over the sample covariance of Z and X. | E011, E224 | Which ratio of population numbers does it copy? | review | Introduction to Econometrics with R, Ch.12 |
| E298 | The IV estimator is consistent | If the instrument is valid, it settles on β₁ as the sample grows. | E017, E019, E225 | Is it unbiased in a small sample? | review | Introduction to Econometrics with R, Ch.12 |
| E226 | First stage | Regress the endogenous X on the instrument and keep the fitted values X̂. | E042, E220 | What does its R² tell you? | review | Introduction to Econometrics with R, Ch.12 |
| E227 | Two parts of X | X = X̂ + v̂: the part that Z explains is clean, the rest carries the correlation with u. | E226 | Which part does 2SLS throw away? | review | Introduction to Econometrics with R, Ch.12 |
| E228 | Second stage | Regress Y on X̂ by OLS. The slope is the 2SLS estimate. | E226 | Why may OLS be used here and not on X itself? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E229 | 2SLS equals IV with one instrument | X̂ is a multiple of Z plus a constant, so Cov(X̂, Y)/Var(X̂) comes down to Cov(Z, Y)/Cov(Z, X). | E044, E225, E228 | What cancels? | review | Introduction to Econometrics with R, Ch.12 |
| E230 | Second-stage standard errors are wrong | A plain OLS on X̂ does not know that X̂ was estimated and measures the residuals from X̂. | E020, E228 | Which numbers from the two-step method can you report? | review | Introduction to Econometrics with R, Ch.12 |
| E231 | The right 2SLS residual | Y − β̂₀ − β̂₁X, with the real X and not X̂. IV software does this. | E043, E230 | Why is X̂ used for the slope and X for the residual? | review | Introduction to Econometrics with R, Ch.12 |
| E232 | 2SLS in large samples | The estimate is roughly normal, so t statistics and intervals work, with robust standard errors as before. | E016, E025, E074, E228 | What must hold about the instruments for this? | review | Introduction to Econometrics with R, Ch.12 |
| E233 | The general IV model | Y on k endogenous regressors X and r exogenous regressors W, with m instruments Z from outside the equation. | E047, E218, E219, E220 | Which letter is allowed to be correlated with u? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E234 | First stage with several variables | Regress each endogenous X on all the instruments and all the W, with a constant. | E226, E233 | Two endogenous regressors: how many first stages? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E235 | Why W belongs in the first stage | IV partials W out of all variables. 2SLS gives the same number only if W is in both stages; leave it out and the estimate is wrong. | E048, E229, E234 | Which variables stay in the second stage unchanged? | review | Introduction to Econometrics with R, Ch.12 |
| E236 | Underidentified | Fewer instruments than endogenous regressors (m < k): the coefficients cannot be found. | E233 | Two endogenous regressors, one instrument. What do you do? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E237 | Exactly identified | As many instruments as endogenous regressors (m = k). | E233 | Can you test exogeneity here? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E238 | Overidentified | More instruments than endogenous regressors (m > k). | E233 | What extra check does it allow? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E239 | Relevance with several regressors | The fitted X̂s, the W and the constant must not be perfectly multicollinear. With one X: at least one Z has a nonzero coefficient in the first stage. | E062, E221, E234 | Only the W matter in the first stage. Why does that fail? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E240 | IV assumptions | E(u \| W) = 0, independent draws, outliers unlikely, and valid instruments. | E050, E051, E221, E222, E233 | Which one replaces E(u \| X) = 0? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E241 | More valid instruments, more precision | They explain more of X, so the standard error falls. | E020, E227, E238 | The standard error goes from 0.37 to 0.25. What must you check before you cheer? | review | Introduction to Econometrics with R, Ch.12 |
| E242 | Weak instrument | One that explains little of the movement in X. | E221, E226 | What does the ratio Cov(Z, Y)/Cov(Z, X) do when the bottom is near zero? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E243 | What weak instruments do | The estimate is imprecise and biased, and not normal even in large samples, so tests and intervals mislead. | E232, E242 | Does a large sample save you? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E244 | The rule of 10 | With one endogenous regressor: F-test the instruments in the first stage. Below 10, treat them as weak. | E054, E242 | Which coefficients does this F test? (Not those of W.) | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E245 | Dealing with weak instruments | Drop the weak ones if enough are left, find stronger ones, or use a method that copes better, such as limited information maximum likelihood. | E236, E242 | When is dropping not allowed? | review | Introduction to Econometrics with R, Ch.12 |
| E246 | An invalid instrument | If Z is correlated with u, IV is inconsistent, just as OLS was. | E019, E222 | Can IV be worse than OLS? | review | Introduction to Econometrics with R, Ch.12 |
| E247 | Test of the extra instruments | Regress the 2SLS residuals on all Z and W. If the instruments are exogenous, the Z should explain nothing. | E054, E231, E238 | What would a relation between Z and the residual mean? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E248 | J statistic | J = m·F, where F tests the m instruments' coefficients in that regression. | E247 | m = 2 and F = 2.5. What is J? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E299 | Distribution of J | Under the null and with homoskedastic errors J is chi-square with m − k degrees of freedom. | E247, E248 | Two instruments, one endogenous regressor. How many degrees of freedom? | review | Introduction to Econometrics with R, Ch.12 (Key Concepts) |
| E249 | What a J rejection says | At least one instrument is not exogenous. It does not say which one. | E299 | What do you use to decide which to drop? | review | Introduction to Econometrics with R, Ch.12 |
| E250 | Differences remove what stays fixed | Take the change between two periods for each unit: causes that differ between units and do not change over time drop out. | E064, E058 | Tobacco farming in a state hardly changes in ten years. What happens to it? | review | Introduction to Econometrics with R, Ch.12 |
| E251 | Long-run elasticity | The elasticity from changes over many years, when people had time to adjust. | E138, E250 | Would you expect it to be larger than the one after a month? | review | Introduction to Econometrics with R, Ch.12 (assumed there) |
| E252 | Sales tax as an instrument | The general sales tax moves the price of cigarettes. It should not move demand in another way. | E223, E224 | Why is a tax on cigarettes alone more doubtful? | review | Introduction to Econometrics with R, Ch.12 (assumed there) |
| E253 | College nearby as an instrument | Growing up near a four-year college makes college cheaper, so it raises schooling (Card). | E223, E066 | Give one reason to doubt the exclusion restriction. | review | MIT 14.32 recitation 5/4 |
| E254 | Quarter of birth as an instrument | School-leaving laws go by age, so people born at different times of the year can leave with different schooling (Angrist and Krueger). | E223, E066 | What must quarter of birth not affect? | review | MIT 14.32 problem set 6 (assumed there) |

## Several equations at once

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E255 | Simultaneous equations | Two or more equations that settle their variables together, such as demand and supply for price and quantity. | E179 | Which two variables does a market settle at once? | review | MIT 14.32 recitation 5/11 |
| E256 | A shifter traces the other curve | A variable that moves supply and not demand identifies the demand curve, and the other way round. | E181, E223, E255 | Bad weather at sea moves supply. Which curve do the points then follow? | review | MIT 14.32 recitation 5/11 (assumed there) |
| E257 | Reduced form | An equation for one jointly settled variable with only exogenous variables on the right. | E219, E255 | What does the first stage have in common with it? | review | MIT 14.32 recitation 5/11 |
| E258 | Indirect least squares | Estimate the reduced forms and divide the two coefficients of the outside variable. | E224, E257 | Which two coefficients? | review | MIT 14.32 recitation 5/11 |
| E300 | Indirect least squares needs exact identification | With more instruments than needed, the ratios give several different answers. | E237, E258 | Which method combines them into one? | review | MIT 14.32 recitation 5/11 |
| E259 | Three-stage least squares | Estimates all equations together: 2SLS plus GLS on the correlation between the errors of the equations. | E080, E228, E255 | What does it use that 2SLS equation by equation ignores? | review | MIT 14.32 problem set 6 (assumed there) |
| E260 | Testing across equations | When two equations are estimated together, you can test that a coefficient is the same in both. | E054, E259 | What is the null for the two groups of fish buyers? | review | MIT 14.32 problem set 6 (assumed there) |

## Comparing before and after

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E261 | Difference-in-differences | (change in the treated group) − (change in the control group). | — | What does subtracting the second change remove? | review | MIT 14.32 recitation 4/13 |
| E262 | The two-by-two table | Group by period, one mean in each cell. The difference of the differences is the effect. | E004, E261 | Does it matter whether you take differences down or across first? | review | MIT 14.32 recitation 4/13 |
| E263 | Difference-in-differences as a regression | Y = α + β·treat + γ·post + δ·(treat × post) + u: δ is the difference-in-differences. | E145, E146, E261 | Which cell mean is α + β + γ + δ? | review | MIT 14.32 recitation 4/13 |
| E264 | Randomized experiment | Chance decides who is treated, so treatment has nothing to do with the other causes of Y. | E049 | Which assumption does the coin make true? | review | MIT 14.32 recitation 4/13 |
| E265 | Same trend without the treatment | The assumption behind difference-in-differences: both groups would have changed by the same amount. | E261 | Do the groups need the same level? | review | MIT 14.32 recitation 4/13 |
| E266 | Checking earlier trends | Compare the groups' changes in the periods before the treatment. It supports the assumption without proving it. | E265 | Why not a proof? | review | MIT 14.32 recitation 4/13 |
| E267 | Why test before as well as after | It takes out differences between the groups that were there already and makes the estimate more precise. | E261, E264 | Is a pretest needed for an unbiased result if treatment is random? | review | MIT 14.32 recitation 4/13 (assumed there) |

## Reading the software

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| E268 | R: lm() | Fits a regression by OLS from a formula such as y ~ x1 + x2. | E042 | What stands to the left of ~? | review | Introduction to Econometrics with R, Ch.8 |
| E269 | R: I() in a formula | Tells R to do arithmetic: y ~ x + I(x^2). Without it, ^ has another meaning in a formula. | E123, E268 | Why does y ~ x + x^2 not give a quadratic? | review | Introduction to Econometrics with R, Ch.8 |
| E270 | R: poly() | poly(x, 3, raw = TRUE) adds x, x² and x³. Without raw = TRUE it uses rescaled powers. | E126, E268 | What changes in the output if you forget raw = TRUE? | review | Introduction to Econometrics with R, Ch.8 |
| E271 | R: x*z | In a formula it adds x, z and their product. | E144, E268 | Which three regressors does y ~ a*b have? | review | Introduction to Econometrics with R, Ch.8 |
| E301 | R: x:z | In a formula it adds only the product. | E271 | When would you write y ~ a + a:b? | review | Introduction to Econometrics with R, Ch.8 |
| E272 | R: vcovHC() | vcovHC(model, type = "HC1") gives the matrix of robust variances of the coefficients. | E075, E268 | What do you take the root of to get a standard error? | review | Introduction to Econometrics with R, Ch.5 |
| E283 | R: coeftest() | coeftest(model, vcov. = V) prints coefficients, standard errors, t and p with the variance matrix V you pass. | E022, E272 | Why not just use summary()? | review | Introduction to Econometrics with R, Ch.5 |
| E273 | R: linearHypothesis() | Tests linear restrictions on the coefficients of a fitted model. | E054, E055, E268 | How do you write that two coefficients are both 0? | review | Introduction to Econometrics with R, Ch.5 |
| E302 | R: robust errors in linearHypothesis() | Hand it a robust variance matrix, as in vcov. = vcovHC, and the test is robust. | E074, E272, E273 | What does it assume if you leave this out? | review | Introduction to Econometrics with R, Ch.5 |
| E274 | R: predict() | Gives fitted values for new data from a fitted model. | E061, E268 | Which argument makes glm return probabilities? (type = "response") | review | Introduction to Econometrics with R, Ch.8 (assumed there) |
| E275 | R: glm() | Fits probit and logit by maximum likelihood: glm(y ~ x, family = binomial(link = "probit")). | E205, E268 | What do you change for logit? | review | Introduction to Econometrics with R, Ch.11 (Key Concepts) |
| E276 | R: ivreg() | Two-stage least squares with the right standard errors, from the package AER. | E231, E268 | Which mistake of the two-step method does it avoid? | review | Introduction to Econometrics with R, Ch.12 |
| E285 | R: the bar in ivreg() | After the bar list all exogenous variables, also those in the equation: y ~ x + w \| w + z. | E235, E276 | Why does w stand on both sides of the bar? | review | Introduction to Econometrics with R, Ch.12 |
| E277 | R: NeweyWest() | Gives the Newey-West variance matrix, to pass to coeftest(). | E115, E272 | Which argument is m − 1? | review | Introduction to Econometrics with R, Ch.15 (Key Concepts) |
| E278 | R: stargazer() | Puts several fitted models side by side in one table. | E164 | What do you pass to it to show robust standard errors? | review | Introduction to Econometrics with R, Ch.8 |
| E279 | SAS: PROC REG | Runs OLS in SAS: model y = x1 x2; | E042 | What stands to the left of the equals sign? | review | MIT 14.32 recitation 5/4 (assumed there) |
| E282 | SAS: the option SPEC | Adds a version of the White test to PROC REG. | E089, E090, E279 | What is the null of the test it prints? | review | MIT 14.32 recitation 4/20 |
| E287 | SAS: the option ACOV | Adds White's variance matrix of the coefficients to PROC REG. | E074, E279 | Where on the matrix are the variances? | review | MIT 14.32 recitation 4/20 |
| E280 | SAS: PROC AUTOREG | Fits a regression with autoregressive errors. | E105 | Which PROC would you use without serial correlation? | review | MIT 14.32 recitation 4/27 |
| E303 | SAS: the option nlag | nlag = 1 sets the order of the autoregressive errors. | E097, E280 | What does nlag = 2 allow? | review | MIT 14.32 recitation 4/27 |
| E304 | SAS: the option iter | Makes PROC AUTOREG repeat its steps until the numbers settle. | E107, E280 | Which steps are repeated? | review | MIT 14.32 recitation 4/27 |
| E281 | SAS: PROC SYSLIN | Runs 2SLS and 3SLS in SAS. | E231, E259 | Which residuals does it use for the standard errors? | review | MIT 14.32 recitation 5/4 |
| E284 | SAS: the instruments list of PROC SYSLIN | List all exogenous variables, also those that stand in the equation. | E235, E281 | What happens if you list only z? | review | MIT 14.32 recitation 5/11 |
