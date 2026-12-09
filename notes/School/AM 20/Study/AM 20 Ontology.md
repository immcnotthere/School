---
type: topic
parent: "[[AM20]]"
course: "AM 20"
status: draft
domain: math
terms: 61
generated_by: "ontology_render.py"
routes:
  - {"cue": "$y'=f(x)/g(y)$ or $y'$ = ($x$ part)($y$ part)", "go": ["[[Separable equations]]"]}
  - {"cue": "$y'+p(t)y=g(t)$, or $ty'+2y=\\dots$ (first power of $y$, function of $t$ in front)", "go": ["[[First-order linear, integrating factor]]", "[[Interval of validity (linear first order)]]"]}
  - {"cue": "$M\\,dx+N\\,dy=0$", "go": ["[[Exact equations]]", "[[Integrating factor for exactness]]"]}
  - {"cue": "first-order equation, no method named", "go": ["[[Choose a first-order method]]"]}
  - {"cue": "word problem: tank, concentration, cooling, drag, population", "go": ["[[Build an ODE from a description (modeling)]]", "[[Choose a first-order method]]"]}
  - {"cue": "\"classify\", \"order\", \"linear?\"", "go": ["[[Classify, ODE or PDE, order, linear or nonlinear]]", "[[Autonomous vs non-autonomous]]"]}
  - {"cue": "$ay''+by'+cy=0$, numbers for $a,b,c$", "go": ["[[Characteristic equation, distinct real roots]]", "[[Complex roots]]", "[[Repeated roots]]"]}
  - {"cue": "\"$y_1=\\dots$ is a solution\", coefficients depend on $t$", "go": ["[[Reduction of order]]"]}
  - {"cue": "\"Wronskian\", \"fundamental set\", \"linearly independent\"", "go": ["[[Wronskian and fundamental set]]", "[[Abel's theorem]]", "[[Linear dependence of functions]]"]}
  - {"cue": "\"interval where a unique solution is certain\"", "go": ["[[Interval of validity (linear first order)]]", "[[Existence and uniqueness (second order)]]", "[[nth order linear theory]]"]}
  - {"cue": "$ay''+by'+cy=g(t)$, $g$ polynomial / exponential / sine / cosine", "go": ["[[Structure of a non-homogeneous solution]]", "[[Undetermined coefficients]]"]}
  - {"cue": "right side like $\\sec t$, $\\tan t$, $1/t$; or \"variation of parameters\"", "go": ["[[Structure of a non-homogeneous solution]]", "[[Variation Of Parameters]]"]}
  - {"cue": "$y^{(3)}$ or higher, constant coefficients", "go": ["[[Roots of a polynomial, rational roots and synthetic division]]", "[[nth order constant coefficients, three cases]]"]}
  - {"cue": "\"from the definition\", \"$\\mathcal L\\{\\cdot\\}$\"", "go": ["[[Laplace transform, definition and existence]]", "[[Transforms from the definition]]", "[[Linearity of the transform]]"]}
  - {"cue": "\"use the Laplace transform to solve\", ICs at 0", "go": ["[[Solve an IVP with the Laplace transform]]"]}
  - {"cue": "\"$\\mathcal L^{-1}$\", a fraction in $s$", "go": ["[[Inverse transform]]", "[[Partial Fractions]]", "[[Completing the Square]]"]}
  - {"cue": "piecewise forcing, $u_c(t)$, $e^{-cs}$", "go": ["[[Unit step function and piecewise functions]]", "[[Shift in t (step times shifted function)]]"]}
  - {"cue": "$(s-a)^2+b^2$ in a denominator", "go": ["[[Shift in s]]", "[[Completing the Square]]"]}
  - {"cue": "\"write as a first-order system\"", "go": ["[[Higher-order equation to a first-order system]]"]}
  - {"cue": "$x'=Ax$", "go": ["[[x'=Ax by eigenvalues, real distinct]]", "[[Complex eigenvalues]]", "[[Repeated eigenvalue, generalized eigenvector]]", "[[Phase plane and classification by trace and determinant]]"]}
  - {"cue": "\"fundamental matrix\", $\\Phi$, $e^{At}$", "go": ["[[Fundamental matrix]]", "[[Matrix exponential]]"]}
  - {"cue": "$x'=Ax+g(t)$", "go": ["[[Non-homogeneous system by Laplace]]"]}
  - {"cue": "$y'=f(y)$, \"equilibrium\", \"stable\"", "go": ["[[Equilibria and their stability (autonomous first order)]]"]}
  - {"cue": "\"find an equation whose general solution is\"", "go": ["[[Run it backwards, equation from its solution or roots]]"]}
  - {"cue": "\"for which $\\alpha$ does the solution tend to 0\", \"behavior as $t\\to\\infty$\"", "go": ["[[Long-run behavior and which initial data decay]]"]}
  - {"cue": "spring, damping, quasi-period, resonance", "go": ["[[Vibrations, quasi-period and resonance]]"]}
---

# AM 20 Ontology

Generated from `AM 20 Ontology.toml` by `System/scripts/ontology_render.py` (edit the TOML). Each of the 61 terms is its own note (children below), with its cue, given, find and operation in YAML and its prerequisites as `prereqs`, so the dependency graph (`vault-db needs`, Breadcrumbs) runs on it. Machine version: `AM 20 Ontology.json`, queried with `python3 System/scripts/ontology_query.py`.

## Exam shape

Every exam so far: 5 problems x 10 points, each problem = one method run end to end in 5 parts (2 points each).
Typical part [[order]]: (a) classify / put in canonical form, (b) the method's key object (mu, characteristic roots, psi, Y form, transform),
(c) [[general solution]], (d) constants from the [[Initial Value Problem|initial conditions]], (e) a check or reading (interval, limit, [[Wronskian]], min value).
A [[formula]] box is printed at the top. Final: Wed 12-09 08:00-11:00, closed book, cumulative. Exam 3 (practice final, 12-03) is not on disk.

## Unit map

```mermaid
flowchart TD
  U0["Floor (algebra, calculus, complex numbers, 2x2 matrices)"]
  U1["What an ODE is, classify, verify, model (L1, L2, L5)"]
  U0 --> U1
  U2["First-order methods, linear, separable, exact (L3, L4, L6)"]
  U1 --> U2
  U3["Second-order homogeneous, roots and the Wronskian (L7, L8, L9, L10)"]
  U2 --> U3
  U4["Second-order non-homogeneous (L11, L12)"]
  U3 --> U4
  U5["nth order linear (L13, L14)"]
  U3 --> U5
  U6["Laplace transform (L15, L16, L17)"]
  U0 --> U6
  U4 --> U6
  U7["Systems x'=Ax (L18, L19, L20)"]
  U5 --> U7
  U6 --> U7
```

## Router: what the problem shows you, where to go

| You see | Go to |
|---|---|
| $y'=f(x)/g(y)$ or $y'$ = ($x$ part)($y$ part) | [[Separable equations]] |
| $y'+p(t)y=g(t)$, or $ty'+2y=\dots$ (first power of $y$, [[function]] of $t$ in front) | [[First-order linear, integrating factor]]<br>[[Interval of validity (linear first order)]] |
| $M\,dx+N\,dy=0$ | [[Exact equations]]<br>[[Integrating factor for exactness]] |
| first-order equation, no method named | [[Choose a first-order method]] |
| word problem: tank, concentration, cooling, drag, [[population]] | [[Build an ODE from a description (modeling)]]<br>[[Choose a first-order method]] |
| "classify", "order", "linear?" | [[Classify, ODE or PDE, order, linear or nonlinear]]<br>[[Autonomous vs non-autonomous]] |
| $ay''+by'+cy=0$, numbers for $a,b,c$ | [[Characteristic equation, distinct real roots]]<br>[[Complex roots]]<br>[[Repeated roots]] |
| "$y_1=\dots$ is a solution", [[coefficients]] depend on $t$ | [[Reduction of order]] |
| "Wronskian", "fundamental set", "linearly independent" | [[Wronskian and fundamental set]]<br>[[Abel's theorem]]<br>[[Linear dependence of functions]] |
| "interval where a unique solution is certain" | [[Interval of validity (linear first order)]]<br>[[Existence and uniqueness (second order)]]<br>[[nth order linear theory]] |
| $ay''+by'+cy=g(t)$, $g$ [[polynomial]] / exponential / sine / cosine | [[Structure of a non-homogeneous solution]]<br>[[Undetermined coefficients]] |
| right side like $\sec t$, $\tan t$, $1/t$; or "[[variation of parameters]]" | [[Structure of a non-homogeneous solution]]<br>[[Variation Of Parameters]] |
| $y^{(3)}$ or higher, constant coefficients | [[Roots of a polynomial, rational roots and synthetic division]]<br>[[nth order constant coefficients, three cases]] |
| "from the definition", "$\mathcal L\{\cdot\}$" | [[Laplace transform, definition and existence]]<br>[[Transforms from the definition]]<br>[[Linearity of the transform]] |
| "use the [[Laplace transform]] to solve", ICs at 0 | [[Solve an IVP with the Laplace transform]] |
| "$\mathcal L^{-1}$", a fraction in $s$ | [[Inverse transform]]<br>[[Partial Fractions]]<br>[[Completing the Square]] |
| piecewise forcing, $u_c(t)$, $e^{-cs}$ | [[Unit step function and piecewise functions]]<br>[[Shift in t (step times shifted function)]] |
| $(s-a)^2+b^2$ in a denominator | [[Shift in s]]<br>[[Completing the Square]] |
| "write as a first-order system" | [[Higher-order equation to a first-order system]] |
| $x'=Ax$ | [[x'=Ax by eigenvalues, real distinct]]<br>[[Complex eigenvalues]]<br>[[Repeated eigenvalue, generalized eigenvector]]<br>[[Phase plane and classification by trace and determinant]] |
| "[[fundamental matrix]]", $\Phi$, $e^{At}$ | [[Fundamental matrix]]<br>[[Matrix exponential]] |
| $x'=Ax+g(t)$ | [[Non-homogeneous system by Laplace]] |
| $y'=f(y)$, "equilibrium", "stable" | [[Equilibria and their stability (autonomous first order)]] |
| "find an equation whose general solution is" | [[Run it backwards, equation from its solution or roots]] |
| "for which $\alpha$ does the solution tend to 0", "[[behavior]] as $t\to\infty$" | [[Long-run behavior and which initial data decay]] |
| spring, [[damping]], quasi-period, resonance | [[Vibrations, quasi-period and resonance]] |

## U0 Floor (algebra, calculus, complex numbers, 2x2 matrices)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Quadratic formula and the discriminant]] `F1` | Any [[characteristic equation]] of [[degree]] 2, any 2x2 eigenvalue polynomial. | $r=\dfrac{-b\pm\sqrt{b^2-4ac}}{2a}$. $\;b^2-4ac>0$: two real roots. $=0$: one repeated root $r=-b/(2a)$. $<0$: complex pair $\lambda\pm i\mu$ with $\lambda=-b/(2a)$, $\mu=\sqrt{4ac-b^2}/(2a)$. |  |
| [[Completing the Square]] `F2` | Inverse Laplace with an irreducible quadratic in the denominator. | $s^2+2s+5=(s+1)^2+4$, so $a=-1$, $b=2$ in table items 9 and 10. |  |
| [[Complex numbers and Euler's formula]] `F3` | [[Complex roots]] (L9, L14) or [[complex eigenvalues]] (L19). | $e^{i\theta}=\cos\theta+i\sin\theta$. $\;e^{(\lambda+i\mu)t}=e^{\lambda t}(\cos\mu t+i\sin\mu t)$. [[Unit circle]]: $\cos0=1,\ \sin0=0,\ \cos\tfrac\pi2=0,\ \sin\tfrac\pi2=1,\ \cos\pi=-1$. Division: multiply top and bottom by the [[conjugate]]. | [[Quadratic formula and the discriminant]] |
| [[Derivative rules]] `F4` | "Verify that ... solves", "compute $y'$ and $y''$". | $(uv)'=u'v+uv'$. $\;(f(g(t)))'=f'(g)g'$. $\;(e^{rt})'=re^{rt}$. $\;(te^{rt})'=e^{rt}+rte^{rt}$. |  |
| [[Integration, substitution and by parts]] `F5` | Any integral; by parts when a polynomial multiplies $e^{-st}$, $\sin$, or $\cos$. | $\int u\,dv=uv-\int v\,du$. $\;\int e^{at}dt=\tfrac1a e^{at}$. $\;\int\tfrac1t dt=\ln\|t\|$. $\;e^{\ln t}=t$ for $t>0$. |  |
| [[Partial Fractions]] `F6` | $Y(s)$ is a fraction whose denominator is not a single table entry. | Distinct linear: $\tfrac{A}{s-a}+\tfrac{B}{s-b}$. Repeated $(s-a)^3$: $\tfrac{A}{s-a}+\tfrac{B}{(s-a)^2}+\tfrac{C}{(s-a)^3}$. Irreducible quadratic: $\tfrac{As+B}{s^2+bs+c}$. Cover-up: $A=$ (rest of fraction) evaluated at $s=a$. | [[Quadratic formula and the discriminant]] |
| [[2x2 matrices, determinant, inverse, eigenpairs]] `F7` | $x'=Ax$, fundamental matrices, $(sI-A)^{-1}$. | $\det\begin{pmatrix}a&b\\c&d\end{pmatrix}=ad-bc$. $\;A^{-1}=\tfrac{1}{ad-bc}\begin{pmatrix}d&-b\\-c&a\end{pmatrix}$. Eigenvalues: $\det(A-rI)=r^2-(\operatorname{tr}A)r+\det A=0$. Eigenvector: a nonzero solution of $(A-rI)\xi=0$. | [[Quadratic formula and the discriminant]] |
| [[Solving for the constants (small linear systems)]] `F8` | "Use the initial conditions to determine $c_1, c_2$". | Two unknowns: elimination or Cramer. Three or four: add or subtract equations to kill terms (L14 Step 6). |  |

## U1 What an ODE is, classify, verify, model (L1, L2, L5)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Differential equation; independent vs dependent variable]] `B1` | Every problem; first thing to read off. | An equation containing [[derivatives]] of an unknown function. The independent variable ($t$ or $x$) is what you differentiate with respect to; the dependent variable ($y$) is the unknown function. | [[Derivative rules]] |
| [[Classify, ODE or PDE, order, linear or nonlinear]] `B2` | "Classify", "state the order", "is it linear". | 1. Count independent variables. 2. Find the highest [[derivative]]. 3. Check each term for $y^2$, $yy'$, $\sin y$, $e^y$: any of these means nonlinear. | [[Differential equation; independent vs dependent variable]] |
| [[Verify a solution]] `B3` | "Verify that $y_1=t^2$ solves" (Exam 2 P3a). | 1. Compute $y'$, $y''$. 2. Substitute. 3. Simplify to $0=0$ (or both sides equal). | [[Derivative rules]], [[Differential equation; independent vs dependent variable]] |
| [[Direction field and equilibrium]] `B4` | "Sketch the [[direction field]]", "find the equilibrium", "[[terminal velocity]]". | Set the right side to zero for equilibria; the sign of $y'$ above and below tells whether solutions move toward or away. | [[Differential equation; independent vs dependent variable]] |
| [[Initial value problem and general solution]] `B5` | "$y(0)=...$" next to the equation. | The general solution carries arbitrary constants (one per order). An IVP adds conditions at one point ($y(t_0)$, $y'(t_0)$...) that fix them. | [[Differential equation; independent vs dependent variable]], [[Solving for the constants (small linear systems)]] |
| [[Build an ODE from a description (modeling)]] `B6` | A word problem with rates, tanks, temperature, drag. | 1. Name the unknown and its units. 2. Mixing: $\frac{dQ}{dt}=(\text{conc in})(\text{rate in})-\frac{Q}{V}(\text{rate out})$. 3. Cooling: $\frac{du}{dt}=-k(u-T)$. 4. Falling: $m\frac{dv}{dt}=mg-\gamma v$ (quadratic drag: $-\gamma v^2$). Circuit: $LQ''+RQ'+\frac1CQ=E(t)$. Interest with deposits: $A'=rA+d$. Tank whose volume changes: $V(t)=V_0+(\text{in}-\text{out})t$. 5. Read off the IC. 6. Then pick a method (B8). | [[Differential equation; independent vs dependent variable]], [[Initial value problem and general solution]] |
| [[Autonomous vs non-autonomous]] `B7` | "Is the equation autonomous?" | Autonomous: $t$ does not appear explicitly, $y'=f(y)$. Autonomous first-order equations are always separable. A non-autonomous equation becomes an autonomous system by promoting $t$ to an unknown: $y_1=y$, $y_2=t$, $y_2'=1$ (L5 P3). | [[Classify, ODE or PDE, order, linear or nonlinear]] |
| [[Choose a first-order method]] `B8` | Any first-order equation with no method named. | 1. Can it be written $y'+p(t)y=g(t)$? Then integrating factor (O1). 2. Can $y'=f(t,y)$ factor as $X(t)Y(y)$? Then separable (O3). 3. Written $M\,dx+N\,dy=0$ with $M_y=N_x$? Exact (O4). 4. $M_y\neq N_x$ but $(M_y-N_x)/N$ depends on $x$ only (or $(N_x-M_y)/M$ on $y$ only)? [[Integrating factor for exactness]] (O5). | [[Classify, ODE or PDE, order, linear or nonlinear]] |
| [[Linearization of a nonlinear equation]] `B9` | "Linearize", pendulum, small angle. | Replace a nonlinear term by its tangent line near a point, e.g. $\sin\theta\approx\theta$ near $0$. | [[Classify, ODE or PDE, order, linear or nonlinear]], [[Derivative rules]] |
| [[Equilibria and their stability (autonomous first order)]] `B10` | "Find every equilibrium ... classify each as stable or unstable". | 1. Solve $f(y)=0$. 2. Mark them on a line. 3. Test the sign of $f$ in each interval (plug a number in). 4. Arrows toward from both sides: stable; away on both: unstable; mixed: semistable. | [[Direction field and equilibrium]], [[Autonomous vs non-autonomous]] |

## U2 First-order methods, linear, separable, exact (L3, L4, L6)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[First-order linear, integrating factor]] `O1` | $y$ and $y'$ appear only to the first power and the $y$ term has a function of $t$ in front: "$ty'+2y=...$". | 1. Canonical form: divide by the coefficient of $y'$; read off $p$, $g$. 2. $\mu=e^{\int p\,dt}$ (no constant needed). 3. $(\mu y)'=\mu g$. 4. Integrate: $\mu y=\int\mu g\,dt+c$. 5. Divide by $\mu$. 6. IC gives $c$. 7. Interval: largest open interval around $t_0$ where $p$ and $g$ are continuous (O2). | [[Choose a first-order method]], [[Integration, substitution and by parts]] |
| [[Interval of validity (linear first order)]] `O2` | "Give the interval on which the solution is valid", "$t>0$". | Find where $p$ or $g$ blows up (zeros of denominators, logs of non-positives). Take the piece containing $t_0$. | [[First-order linear, integrating factor]] |
| [[Separable equations]] `O3` | Right side factors into $x$ part times $y$ part; "show that the equation is separable". | 1. Separate: $g(y)\,dy=f(x)\,dx$. 2. Integrate both sides; one $+c$. 3. IC gives $c$ (implicit solution). 4. Solve for $y$ (often a quadratic in $y$: complete the square or use F1). 5. Pick the $\pm$ branch that matches $y(x_0)$. 6. Interval: where the expression under the root is $>0$ (and $g(y)\neq0$), containing $x_0$. | [[Choose a first-order method]], [[Integration, substitution and by parts]], [[Quadratic formula and the discriminant]] |
| [[Exact equations]] `O4` | Written as "$(\dots)dx+(\dots)dy=0$". | 1. Read off $M$, $N$. 2. Check $M_y=N_x$. 3. $\psi=\int M\,dx+h(y)$. 4. $\psi_y=N$ gives $h'(y)$; integrate. 5. Answer $\psi(x,y)=c$. 6. IC gives $c$. 7. $dy/dx=-M/N$ at a point. | [[Choose a first-order method]], [[Integration, substitution and by parts]] |
| [[Integrating factor for exactness]] `O5` | "Show that the equation is not exact", then "show it depends on $x$ alone". | 1. Show $M_y\neq N_x$. 2. Compute $(M_y-N_x)/N$; if it depends on $x$ only, $\mu(x)=e^{\int (M_y-N_x)/N\,dx}$. Else try $(N_x-M_y)/M$ in $y$ only. 3. Multiply, re-check exactness. 4. Run O4. | [[Exact equations]] |

## U3 Second-order homogeneous, roots and the Wronskian (L7, L8, L9, L10)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Second-order linear, canonical forms, homogeneous]] `S1` |  | $P(t)y''+Q(t)y'+R(t)y=G(t)$; second canonical form $y''+p(t)y'+q(t)y=g(t)$. [[Homogeneous]] when the right side is 0. Two initial conditions $y(t_0)$, $y'(t_0)$. | [[Classify, ODE or PDE, order, linear or nonlinear]], [[Initial value problem and general solution]] |
| [[Characteristic equation, distinct real roots]] `S2` | $ay''+by'+cy=0$ with numbers for $a,b,c$ and $b^2-4ac>0$. | 1. Write $ar^2+br+c=0$. 2. Roots (F1). 3. Real distinct: $y=c_1e^{r_1t}+c_2e^{r_2t}$. 4. $y'=c_1r_1e^{r_1t}+c_2r_2e^{r_2t}$. 5. ICs give $c_1,c_2$ (F8). 6. Readings: $y'=0$ solve for $t$ with logs; long-run limit is set by the largest root with nonzero coefficient. | [[Second-order linear, canonical forms, homogeneous]], [[Quadratic formula and the discriminant]], [[Solving for the constants (small linear systems)]] |
| [[Existence and uniqueness (second order)]] `S3` | "Find the longest interval on which the IVP is certain to have a unique solution". | Divide by the leading coefficient, list [[discontinuities]] of $p,q,g$, take the piece containing $t_0$. | [[Second-order linear, canonical forms, homogeneous]], [[Interval of validity (linear first order)]] |
| [[Superposition]] `S4` |  | If $y_1,y_2$ solve a linear homogeneous equation, so does $c_1y_1+c_2y_2$. | [[Second-order linear, canonical forms, homogeneous]] |
| [[Wronskian and fundamental set]] `S5` | "Compute the Wronskian", "confirm they form a fundamental set". | 1. Write the [[matrix]] of [[functions]] over their derivatives. 2. [[Determinant]]. 3. Nonzero means fundamental set / linearly independent. | [[Superposition]], [[2x2 matrices, determinant, inverse, eigenpairs]], [[Derivative rules]] |
| [[Abel's theorem]] `S6` | "Show that the Wronskian has the form [[Abel's theorem]] predicts". | 1. Divide to get $p$. 2. $W=ce^{-\int p}$. 3. Match against a computed $W$ to find $c$. | [[Wronskian and fundamental set]] |
| [[Complex roots]] `S7` | $b^2-4ac<0$. | 1. Roots by F1, negative [[discriminant]]. 2. $y=e^{\lambda t}(c_1\cos\mu t+c_2\sin\mu t)$. 3. $y(0)=c_1$. 4. $y'(0)=\lambda c_1+\mu c_2$. | [[Characteristic equation, distinct real roots]], [[Complex numbers and Euler's formula]] |
| [[Repeated roots]] `S8` | $b^2-4ac=0$. | $y=(c_1+c_2t)e^{rt}$; $y(0)=c_1$, $y'(0)=rc_1+c_2$. | [[Characteristic equation, distinct real roots]] |
| [[Reduction of order]] `S9` | "$y_1(t)=\dots$ is one solution", coefficients like $t^2y''-3ty'+4y$. | 1. Verify $y_1$ (B3). 2. $y=vy_1$, $y'=v'y_1+vy_1'$, $y''=v''y_1+2v'y_1'+vy_1''$. 3. Substitute; the $v$ terms cancel because $y_1$ solves it. 4. Set $w=v'$: first-order (separable or linear) in $w$. 5. Solve for $w$, integrate for $v$ (drop constants). 6. $y_2=vy_1$. 7. Check $W\neq0$. | [[Wronskian and fundamental set]], [[Verify a solution]], [[First-order linear, integrating factor]], [[Separable equations]] |
| [[Run it backwards, equation from its solution or roots]] `S10` | "Find an equation whose general solution is ...". | 1. Read the roots: $e^{3t}\to3$; $e^{-2t}\cos3t\to-2\pm3i$; $t e^{rt}\to r$ twice; $1,t\to0$ twice. 2. Multiply factors: $(r-3)(r+1)$; complex pair gives $(r+2)^2+9$. 3. Expand and replace $r^k$ by $y^{(k)}$. | [[Characteristic equation, distinct real roots]], [[Complex roots]], [[Repeated roots]] |
| [[Long-run behavior and which initial data decay]] `S11` | "Determine for which $\alpha$ the solution tends to zero", "describe the behavior as $t\to\infty$". | 1. General solution. 2. Constants in terms of the ICs ($\alpha$, $\beta$). 3. Set the coefficients of the growing terms to 0 and solve for the IC. 4. For a parameter $a$: decay for all solutions exactly when every root has negative real part. | [[Characteristic equation, distinct real roots]], [[Complex roots]], [[Solving for the constants (small linear systems)]] |

## U4 Second-order non-homogeneous (L11, L12)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Structure of a non-homogeneous solution]] `N1` | Right side $g(t)\neq0$. | Solve the homogeneous equation first, then find any one $Y$, then apply ICs to the SUM. | [[Characteristic equation, distinct real roots]], [[Superposition]] |
| [[Undetermined coefficients]] `N2` | Constant coefficients and a "nice" right side. | 1. Homogeneous roots. 2. Shape: polynomial deg $n$ gives $A_nt^n+\dots+A_0$; $e^{\alpha t}$ gives $Ae^{\alpha t}$; $\cos\beta t$ or $\sin\beta t$ gives $A\cos\beta t+B\sin\beta t$. 3. If any term of the guess solves the homogeneous equation, multiply by $t^k$ (smallest $k$ that fixes it). 4. Substitute, match coefficients. 5. Add to homogeneous, ICs. | [[Structure of a non-homogeneous solution]] |
| [[Variation Of Parameters]] `N3` | $g$ like $\tan t$, $\sec t$, $1/t$, $e^t/t$; or "use variation of parameters". | 1. Leading coefficient must be 1 (divide; $g$ changes). 2. $W=y_1y_2'-y_1'y_2$. 3. $u_1'=-y_2g/W$, $u_2'=y_1g/W$. 4. Integrate (constants not needed). 5. $Y=u_1y_1+u_2y_2$. | [[Structure of a non-homogeneous solution]], [[Wronskian and fundamental set]], [[Integration, substitution and by parts]] |
| [[Vibrations, quasi-period and resonance]] `S12` | Spring, damping, "quasi-period", forcing [[frequency]] equal to the natural one. | Quasi-period: roots (F1), $T_d=2\pi/\mu$. Resonance: guess $t(A\cos\omega t+B\sin\omega t)$ (N2 with $k=1$), or Laplace (L7). Answer for $y''+9y=12\cos3t$, zero ICs: $y=2t\sin3t$. | [[Complex roots]], [[Undetermined coefficients]] |

## U5 nth order linear (L13, L14)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[nth order linear theory]] `H1` |  | $y^{(n)}+p_1y^{(n-1)}+\dots+p_ny=g$. [[Existence and uniqueness]] with $n$ initial conditions; $n$ solutions with $W\neq0$ form a fundamental set; general solution has $n$ constants. Operator form $L[y]=y^{(n)}+p_1(t)y^{(n-1)}+\dots+p_n(t)y$; the $n\times n$ Wronskian $W(y_1,\dots,y_n)$ has rows $y,y',\dots,y^{(n-1)}$. Fundamental set iff linearly independent (L13 Thm 3). | [[Existence and uniqueness (second order)]], [[Wronskian and fundamental set]] |
| [[Linear dependence of functions]] `H2` | "Determine whether the functions are linearly independent". | 1. Set the combination to zero. 2. [[Group]] by powers of $t$. 3. Each coefficient $=0$. 4. Only $k=0$: independent; a nonzero solution: dependent (give the $k$s). Or: $W\neq0$ somewhere means independent. | [[Solving for the constants (small linear systems)]], [[nth order linear theory]] |
| [[Roots of a polynomial, rational roots and synthetic division]] `H3` | Cubic or quartic characteristic polynomial; exam hint "$r=1$ is a root". | 1. List candidates. 2. Plug in until one gives 0. 3. Synthetic division. 4. Repeat or factor the quadratic. Grouping also works: $r^3-r^2+r-1=r^2(r-1)+(r-1)=(r-1)(r^2+1)$. | [[Quadratic formula and the discriminant]] |
| [[nth order constant coefficients, three cases]] `H4` | $y^{(3)}$ or $y^{(4)}$ with constant coefficients. | 1. Characteristic polynomial. 2. Factor completely (H3). 3. Write one solution per root count. 4. Differentiate up to order $n-1$. 5. ICs at $t=0$ give an $n\times n$ system. 6. Optional: Wronskian at 0 nonzero confirms a fundamental set. | [[nth order linear theory]], [[Roots of a polynomial, rational roots and synthetic division]], [[Complex roots]], [[Repeated roots]] |

## U6 Laplace transform (L15, L16, L17)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Laplace transform, definition and existence]] `L1` | "State the definition and the two conditions" (Exam 2 P5a). | $F(s)=\mathcal L\{f\}=\int_0^\infty e^{-st}f(t)\,dt$, an improper integral (a limit as $A\to\infty$). [[Exists]] for $s>a$ when (a) $f$ is piecewise continuous on every $[0,A]$ and (b) $\|f(t)\|\le Ke^{at}$ for $t\ge M$ (exponential order). It is the integral transform $F(s)=\int_\alpha^\beta K(s,t)f(t)\,dt$ with [[kernel]] $K(s,t)=e^{-st}$, $\alpha=0$, $\beta=\infty$ (L15 Def 1-2). | [[Integration, substitution and by parts]] |
| [[Transforms from the definition]] `L2` | "Starting from the definition, show that...". | $e^{at}$: combine to $e^{(a-s)t}$, integrate, limit is 0 when $s>a$, giving $\frac1{s-a}$. $\;t$: by parts $u=t$, $dv=e^{-st}dt$, using $te^{-st}\to0$, giving $\frac1{s^2}$, $s>0$. $\;t^n$: recursion $\mathcal L\{t^n\}=\frac ns\mathcal L\{t^{n-1}\}$. $\;\sin at$: by parts twice and solve for the integral. $\;\cosh at=\frac{e^{at}+e^{-at}}2$. | [[Laplace transform, definition and existence]], [[Integration, substitution and by parts]] |
| [[Linearity of the transform]] `L3` |  | $\mathcal L\{c_1f_1+c_2f_2\}=c_1F_1+c_2F_2$; the range is the intersection of the ranges. | [[Laplace transform, definition and existence]] |
| [[Table of elementary transforms (L16 item numbers)]] `L4` |  | 1: $1\to\frac1s$ ($s>0$). 2: $e^{at}\to\frac1{s-a}$ ($s>a$). 3: $t^n\to\frac{n!}{s^{n+1}}$. 5: $\sin at\to\frac a{s^2+a^2}$. 6: $\cos at\to\frac s{s^2+a^2}$. 7: $\sinh at\to\frac a{s^2-a^2}$ ($s>\|a\|$). 8: $\cosh at\to\frac s{s^2-a^2}$. 9: $e^{at}\sin bt\to\frac b{(s-a)^2+b^2}$. 10: $e^{at}\cos bt\to\frac{s-a}{(s-a)^2+b^2}$. 11: $t^ne^{at}\to\frac{n!}{(s-a)^{n+1}}$. 12: $u_c(t)\to\frac{e^{-cs}}s$. 13: $u_c(t)f(t-c)\to e^{-cs}F(s)$. 14: $e^{ct}f(t)\to F(s-c)$. | [[Transforms from the definition]] |
| [[Transform of a derivative]] `L5` |  | $\mathcal L\{y'\}=sY-y(0)$, $\;\mathcal L\{y''\}=s^2Y-sy(0)-y'(0)$, $\;\mathcal L\{y^{(n)}\}=s^nY-s^{n-1}y(0)-\dots-y^{(n-1)}(0)$. | [[Laplace transform, definition and existence]], [[Linearity of the transform]] |
| [[Inverse transform]] `L6` | "Find $\mathcal L^{-1}\{\dots\}$". | 1. [[Partial fractions]] (F6). 2. Irreducible quadratic: complete the square (F2), split numerator into $(s-a)$ part and constant part. 3. Match items 2, 3, 5, 6, 9-11. 4. Factor $e^{-cs}$ means step shift (L9). | [[Table of elementary transforms (L16 item numbers)]], [[Partial Fractions]], [[Completing the Square]] |
| [[Solve an IVP with the Laplace transform]] `L7` | "Use the Laplace transform to solve", step-function forcing, ICs at 0. | 1. Transform each term (L5, table). 2. Insert ICs. 3. Collect $Y(s)$: $Y=\frac{\text{IC terms}+G(s)}{as^2+bs+c}$. 4. Partial fractions. 5. Invert term by term. | [[Transform of a derivative]], [[Inverse transform]] |
| [[Unit step function and piecewise functions]] `L8` | A function given by cases on $t$. | 1. List switch points and values. 2. $f=f_0+(f_1-f_0)u_{c_1}+(f_2-f_1)u_{c_2}+\dots$. 3. $u_0=1$. | [[Laplace transform, definition and existence]] |
| [[Shift in t (step times shifted function)]] `L9` |  | Forward: write the term as $g(t)u_c$, rewrite $g(t)=f(t-c)$ (substitute $t=\tau+c$), transform $f$, multiply by $e^{-cs}$. Inverse: strip $e^{-cs}$, invert the rest to $f(t)$, answer $u_c(t)f(t-c)$, then write piecewise. | [[Unit step function and piecewise functions]], [[Table of elementary transforms (L16 item numbers)]] |
| [[Shift in s]] `L10` |  | $\mathcal L\{e^{ct}f(t)\}=F(s-c)$, item 14. A denominator $(s-a)^2+b^2$ means $e^{at}$ times sine or cosine. | [[Table of elementary transforms (L16 item numbers)]], [[Completing the Square]] |

## U7 Systems x'=Ax (L18, L19, L20)

| Term | Cue | Operation | Rests on |
|---|---|---|---|
| [[Higher-order equation to a first-order system]] `Y1` | "Write as a system of first-order equations". | 1. $x_1=y$, $x_2=y'$, ..., $x_n=y^{(n-1)}$. 2. $x_1'=x_2$, ..., $x_{n-1}'=x_n$. 3. Solve the original for $y^{(n)}$ to get $x_n'$. 4. Matrix form $x'=Ax$ (+ $g$). | [[Second-order linear, canonical forms, homogeneous]], [[2x2 matrices, determinant, inverse, eigenpairs]] |
| [[Superposition and Wronskian for systems; elimination]] `Y2` |  | Solutions of $x'=P(t)x$ combine linearly; $n$ solutions are a fundamental set iff $W=\det[x^{(1)}\cdots x^{(n)}]\neq0$. A 2x2 system can also be solved by eliminating one unknown to get a second-order equation. | [[Superposition]], [[Wronskian and fundamental set]], [[Higher-order equation to a first-order system]] |
| [[x'=Ax by eigenvalues, real distinct]] `Y3` | $x'=Ax$, eigenvalues real and different. Symmetric $A$: always real eigenvalues, orthogonal eigenvectors. | 1. $\det(A-rI)=0$. 2. For each $r$, solve $(A-rI)\xi=0$. 3. $x=c_1\xi^{(1)}e^{r_1t}+c_2\xi^{(2)}e^{r_2t}$. 4. $x(0)=c_1\xi^{(1)}+c_2\xi^{(2)}$, solve. 5. Check $W\neq0$. | [[2x2 matrices, determinant, inverse, eigenpairs]], [[Superposition and Wronskian for systems; elimination]] |
| [[Complex eigenvalues]] `Y4` | Discriminant of $r^2-(\operatorname{tr}A)r+\det A$ is negative. Your Todoist cue: real $A$, complex conjugate eigenvalues. | 1. Eigenvalues. 2. Eigenvector for $\lambda+i\mu$: $\xi=a+ib$. 3. Expand $(a+ib)e^{\lambda t}(\cos\mu t+i\sin\mu t)$. 4. $u=e^{\lambda t}(a\cos\mu t-b\sin\mu t)$, $v=e^{\lambda t}(a\sin\mu t+b\cos\mu t)$. 5. $x=c_1u+c_2v$. | [[x'=Ax by eigenvalues, real distinct]], [[Complex numbers and Euler's formula]] |
| [[Repeated eigenvalue, generalized eigenvector]] `Y5` | $(\operatorname{tr}A)^2=4\det A$. | 1. $r$ double. 2. $\xi$ from $(A-rI)\xi=0$. 3. Solve $(A-rI)\eta=\xi$ (one free entry, set it to 0). 4. $x=c_1\xi e^{rt}+c_2(\xi te^{rt}+\eta e^{rt})$. | [[x'=Ax by eigenvalues, real distinct]], [[Repeated roots]] |
| [[Phase plane and classification by trace and determinant]] `Y6` | "Describe the behavior", "for which $\alpha$...", L19 phase-plane diagnostic. | $\det A<0$: saddle. $\det A>0$ and $(\operatorname{tr})^2>4\det$: node, stable if $\operatorname{tr}<0$. $(\operatorname{tr})^2<4\det$: spiral (center if $\operatorname{tr}=0$). Parameter problems: split by the sign of the discriminant. | [[x'=Ax by eigenvalues, real distinct]], [[Complex eigenvalues]], [[Repeated eigenvalue, generalized eigenvector]] |
| [[Fundamental matrix]] `Y7` |  | 1. Solutions as columns of $\Psi$. 2. $\Psi(0)$. 3. Invert (F7). 4. $\Phi=\Psi\Psi(0)^{-1}$. 5. Check $\Phi(0)=I$. | [[x'=Ax by eigenvalues, real distinct]], [[2x2 matrices, determinant, inverse, eigenpairs]] |
| [[Matrix exponential]] `Y8` |  | Usually $\Psi(t)\Psi(0)^{-1}$ (Y7). Diagonal $A$: exponentiate the diagonal. $A=\lambda I+N$ with $N^2=0$: $e^{At}=e^{\lambda t}(I+Nt)$ ($\lambda I$ and $N$ commute). Diagonalizable $A=PDP^{-1}$: $e^{At}=Pe^{Dt}P^{-1}$. Series when $A^k$ has a pattern. | [[Fundamental matrix]] |
| [[Non-homogeneous system by Laplace]] `Y9` |  | 1. Transform. 2. $(sI-A)X=x(0)+G$. 3. Invert $sI-A$ (F7). 4. Multiply. 5. Partial fractions per component. 6. Invert. 7. Check $x(0)$. | [[Matrix exponential]], [[Solve an IVP with the Laplace transform]], [[2x2 matrices, determinant, inverse, eigenpairs]] |

## Lecture map

| Lecture | Terms |
|---|---|
| L1 | [[Derivative rules]], [[Differential equation; independent vs dependent variable]], [[Verify a solution]], [[Direction field and equilibrium]], [[Initial value problem and general solution]], [[Build an ODE from a description (modeling)]], [[Equilibria and their stability (autonomous first order)]] |
| L2 | [[Classify, ODE or PDE, order, linear or nonlinear]], [[Linearization of a nonlinear equation]] |
| L3 | [[Integration, substitution and by parts]], [[Initial value problem and general solution]], [[First-order linear, integrating factor]], [[Interval of validity (linear first order)]] |
| L4 | [[Integration, substitution and by parts]], [[Separable equations]] |
| L5 | [[Build an ODE from a description (modeling)]], [[Autonomous vs non-autonomous]], [[Choose a first-order method]], [[Equilibria and their stability (autonomous first order)]] |
| L6 | [[Exact equations]], [[Integrating factor for exactness]] |
| L7 | [[Quadratic formula and the discriminant]], [[Solving for the constants (small linear systems)]], [[Initial value problem and general solution]], [[Second-order linear, canonical forms, homogeneous]], [[Characteristic equation, distinct real roots]], [[Superposition]], [[Run it backwards, equation from its solution or roots]], [[Long-run behavior and which initial data decay]] |
| L8 | [[Verify a solution]], [[Interval of validity (linear first order)]], [[Existence and uniqueness (second order)]], [[Superposition]], [[Wronskian and fundamental set]], [[Abel's theorem]] |
| L9 | [[Quadratic formula and the discriminant]], [[Complex numbers and Euler's formula]], [[Complex roots]], [[Repeated roots]], [[Run it backwards, equation from its solution or roots]], [[Long-run behavior and which initial data decay]], [[Vibrations, quasi-period and resonance]] |
| L10 | [[Derivative rules]], [[Verify a solution]], [[Reduction of order]] |
| L11 | [[Structure of a non-homogeneous solution]], [[Undetermined coefficients]], [[Vibrations, quasi-period and resonance]] |
| L12 | [[Integration, substitution and by parts]], [[Variation Of Parameters]] |
| L13 | [[nth order linear theory]], [[Linear dependence of functions]], [[Run it backwards, equation from its solution or roots]] |
| L14 | [[Solving for the constants (small linear systems)]], [[Roots of a polynomial, rational roots and synthetic division]], [[nth order constant coefficients, three cases]], [[Run it backwards, equation from its solution or roots]], [[Long-run behavior and which initial data decay]] |
| L15 | [[Integration, substitution and by parts]], [[Laplace transform, definition and existence]], [[Transforms from the definition]], [[Linearity of the transform]] |
| L16 | [[Partial Fractions]], [[Table of elementary transforms (L16 item numbers)]], [[Transform of a derivative]], [[Inverse transform]], [[Solve an IVP with the Laplace transform]], [[Vibrations, quasi-period and resonance]] |
| L17 | [[Completing the Square]], [[Partial Fractions]], [[Table of elementary transforms (L16 item numbers)]], [[Inverse transform]], [[Solve an IVP with the Laplace transform]], [[Unit step function and piecewise functions]], [[Shift in t (step times shifted function)]], [[Shift in s]] |
| L18 | [[2x2 matrices, determinant, inverse, eigenpairs]], [[Superposition]], [[Higher-order equation to a first-order system]], [[Superposition and Wronskian for systems; elimination]], [[x'=Ax by eigenvalues, real distinct]], [[Phase plane and classification by trace and determinant]] |
| L19 | [[Complex numbers and Euler's formula]], [[2x2 matrices, determinant, inverse, eigenpairs]], [[x'=Ax by eigenvalues, real distinct]], [[Complex eigenvalues]], [[Repeated eigenvalue, generalized eigenvector]], [[Phase plane and classification by trace and determinant]] |
| L20 | [[Partial Fractions]], [[2x2 matrices, determinant, inverse, eigenpairs]], [[Fundamental matrix]], [[Matrix exponential]], [[Non-homogeneous system by Laplace]] |

## Lecture statements

Every definition and theorem in the lectures and the term note that states it.

| Statement | Term |
|---|---|
| L1 Def 1 differential equation | [[Derivative rules]]<br>[[Differential equation; independent vs dependent variable]]<br>[[Verify a solution]] |
| L1 Def 2 direction field | [[Direction field and equilibrium]] |
| L2 Def 1-2 ODE vs PDE | [[Classify, ODE or PDE, order, linear or nonlinear]] |
| L2 Def 3 order | [[Classify, ODE or PDE, order, linear or nonlinear]] |
| L2 Def 4-5 linear vs nonlinear | [[Classify, ODE or PDE, order, linear or nonlinear]]<br>[[Linearization of a nonlinear equation]] |
| L3 Def 1 canonical first-order linear | [[First-order linear, integrating factor]] |
| L4 Def 1 separable M(x)dx+N(y)dy=0 | [[Integration, substitution and by parts]]<br>[[Separable equations]] |
| L4 Def 2 implicit vs explicit, integral curve | [[Separable equations]] |
| L5 Def 1-2 autonomous vs non-autonomous | [[Autonomous vs non-autonomous]]<br>[[Equilibria and their stability (autonomous first order)]] |
| L6 Def 1 exact | [[Exact equations]]<br>[[Integrating factor for exactness]] |
| L6 Thm 1 exact iff M_y = N_x | [[Exact equations]] |
| L7 Def 1-2 canonical forms of 2nd order | [[Second-order linear, canonical forms, homogeneous]] |
| L7 Def 3 homogeneous | [[Second-order linear, canonical forms, homogeneous]]<br>[[Characteristic equation, distinct real roots]]<br>[[Superposition]] |
| L7 Def 4 characteristic equation | [[Quadratic formula and the discriminant]]<br>[[Characteristic equation, distinct real roots]] |
| L7 Thm 1 / L8 Thm 2 superposition | [[Superposition]] |
| L8 Thm 1 existence and uniqueness | [[Existence and uniqueness (second order)]] |
| L8 Def 1 Wronskian | [[Wronskian and fundamental set]]<br>[[Abel's theorem]] |
| L8 Thm 3 / Def 2 fundamental set | [[Wronskian and fundamental set]] |
| L8 Thm 4 Abel | [[Abel's theorem]] |
| L9 Thm 1 real and imaginary parts | [[Complex roots]]<br>[[Long-run behavior and which initial data decay]] |
| L11 Thm 1 y = y_h + y_p | [[Structure of a non-homogeneous solution]] |
| L13 Def 1 nth order linear L[y] | [[nth order linear theory]] |
| L13 Thm 1 nth order existence | [[nth order linear theory]] |
| L13 Def 2 nth Wronskian | [[nth order linear theory]] |
| L13 Def 3-4 linear (in)dependence | [[nth order linear theory]]<br>[[Linear dependence of functions]] |
| L14 Def 1-2 characteristic polynomial Z(r) | [[Roots of a polynomial, rational roots and synthetic division]]<br>[[nth order constant coefficients, three cases]]<br>[[Run it backwards, equation from its solution or roots]] |
| L15 Def 1 integral transform, kernel | [[Laplace transform, definition and existence]] |
| L15 Def 2 Laplace transform | [[Integration, substitution and by parts]]<br>[[Laplace transform, definition and existence]]<br>[[Transforms from the definition]] |
| L15 Thm 1 existence: piecewise continuous, exponential order | [[Laplace transform, definition and existence]]<br>[[Transforms from the definition]] |
| L15 Thm 2 linearity | [[Linearity of the transform]] |
| L16 Thm 1 L{f'} = sF - f(0) | [[Transform of a derivative]] |
| L16 Cor 1-2 L{f''}, L{f^(n)} | [[Transform of a derivative]] |
| L17 Def 1 unit step | [[Table of elementary transforms (L16 item numbers)]]<br>[[Unit step function and piecewise functions]]<br>[[Shift in t (step times shifted function)]] |
| L17 Thm 1 time shift e^{-cs}F(s) | [[Table of elementary transforms (L16 item numbers)]]<br>[[Inverse transform]]<br>[[Shift in t (step times shifted function)]] |
| L17 Thm 2 frequency shift F(s-c) | [[Table of elementary transforms (L16 item numbers)]]<br>[[Shift in s]] |
| L18 Def 1 homogeneous system, existence | [[Superposition and Wronskian for systems; elimination]] |
| L18 Thm 1 / Cor 1 system superposition | [[Superposition]]<br>[[Superposition and Wronskian for systems; elimination]] |
| L18 Thm 2 x = xi e^{rt}, eigenvector | [[2x2 matrices, determinant, inverse, eigenpairs]]<br>[[x'=Ax by eigenvalues, real distinct]] |
| L19 Thm 1 symmetric matrices | [[x'=Ax by eigenvalues, real distinct]] |
| L20 Def 1 fundamental matrix Psi | [[Fundamental matrix]] |
| L20 Def 2 Phi(t0) = I | [[Fundamental matrix]]<br>[[Matrix exponential]] |
| L20 Def 3 / Thm 1 matrix exponential | [[Matrix exponential]] |
| L20 Def 4 / Thm 2 non-homogeneous system by Laplace | [[Non-homogeneous system by Laplace]] |

## Review guide and exam coverage

| Guide item | Terms |
|---|---|
| Practice Exam 1 / P1 separable IVP, branch, interval | [[Separable equations]]<br>[[Quadratic formula and the discriminant]] |
| Practice Exam 1 / P2 integrating factor, then the same equation as exact | [[First-order linear, integrating factor]]<br>[[Exact equations]] |
| Practice Exam 1 / P3 distinct real roots, limit, where y' = 0 | [[Characteristic equation, distinct real roots]]<br>[[Long-run behavior and which initial data decay]] |
| Exam 1 / P1 separable IVP, branch, interval | [[Separable equations]]<br>[[Quadratic formula and the discriminant]] |
| Exam 1 / P2 canonical form, integrating factor, interval, limit at 0 | [[First-order linear, integrating factor]]<br>[[Interval of validity (linear first order)]] |
| Exam 1 / P3 [[exact equation]], psi, slope at a point | [[Exact equations]] |
| Exam 1 / P4 not exact, mu(x), solve | [[Integrating factor for exactness]] |
| Exam 1 / P5 distinct real roots, where y' = 0, minimum, limit | [[Characteristic equation, distinct real roots]]<br>[[Long-run behavior and which initial data decay]] |
| Exam 2 / P1 third order, factor with r = 1, Wronskian at 0, constants | [[Roots of a polynomial, rational roots and synthetic division]]<br>[[nth order constant coefficients, three cases]]<br>[[Wronskian and fundamental set]] |
| Exam 2 / P2 complex roots, Wronskian, Abel's form | [[Complex roots]]<br>[[Wronskian and fundamental set]]<br>[[Abel's theorem]] |
| Exam 2 / P3 [[reduction of order]] from y1 = t^2 | [[Reduction of order]]<br>[[Verify a solution]]<br>[[Wronskian and fundamental set]] |
| Exam 2 / P4 [[undetermined coefficients]], then variation of parameters reproduces it | [[Undetermined coefficients]]<br>[[Variation Of Parameters]]<br>[[Wronskian and fundamental set]] |
| Exam 2 / P5 Laplace from the definition, conditions, [[linearity]], cosh | [[Laplace transform, definition and existence]]<br>[[Transforms from the definition]]<br>[[Linearity of the transform]] |

Practice: 269 course problems mapped (listed in each term note). Every method has at least one problem or exam part behind it.
Certified: 0 of 61 (set `certified = true` in the TOML once you have checked a term).

## All term notes (live, from their YAML)

```dataview
TABLE WITHOUT ID file.link AS "Term", cue AS "Cue", operation AS "Operation", prereqs AS "Rests on"
FROM ""
WHERE parent = this.file.link
SORT ontology_id ASC
```
