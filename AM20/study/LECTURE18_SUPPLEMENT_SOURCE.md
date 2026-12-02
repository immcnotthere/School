---
title: "AM20 Lecture 18 — Practice problems"
course: AM20
lecture: 18
kind: source-transcription
source: "../files/lectures/AM20 Lecture 18 - practice problems.pdf"
source_blob: 7b5878da36d17d14d6248a18d19fafd4da38dbf3
source_pages: 8
transcription_method: embedded PDF text and Unicode character maps; LaTeX reconstructed
visual_verification: false
---

# Lecture 18 Problems

Source transcription of all ten problems and their worked solutions. Page ranges and equation numbers refer to the supplementary PDF, not the main lecture. Mathematical layout and some connective prose are normalized for Markdown; this is not an exact facsimile. The original PDF controls if there is a discrepancy. No new exercises or student mastery claims are included.

[Original PDF](../files/lectures/AM20%20Lecture%2018%20-%20practice%20problems.pdf) · [Main lecture transcription](LECTURE18_SOURCE.md)

## Preliminary reference — page 1

An $n$th order equation becomes a system by setting $x_1=y$ and letting each new variable be the derivative of the previous one. A constant-coefficient system $\mathbf{x}'=A\mathbf{x}$ has solutions

$$
\mathbf{x}=\boldsymbol{\xi}e^{rt},\tag{1}
$$

where $r$ solves $\det(A-rI)=0$ and $\boldsymbol{\xi}$ satisfies $(A-rI)\boldsymbol{\xi}=0$.

## Problem 1 — page 1

Convert $y''+3y'+2y=0$ into a system of first-order equations and write it in matrix form.

**Solution.**

1. Name the unknowns: $x_1=y,\ x_2=y'$.
2. The definition gives $x_1'=y'=x_2$.
3. Solve the original equation for $y''$: $y''=-3y'-2y$. Since $x_2'=y''$, obtain $x_2'=-2x_1-3x_2$.
4. Assemble:

$$
\begin{bmatrix}x_1'\\x_2'\end{bmatrix}
=\begin{bmatrix}0&1\\-2&-3\end{bmatrix}
\begin{bmatrix}x_1\\x_2\end{bmatrix}.
$$

The first row records the definition of $x_2$, and the second row records the differential equation.

## Problem 2 — page 1

Convert $y'''-2y''+y'-5y=0$ into a system and write it in matrix form.

**Solution.**

1. Name the unknowns: $x_1=y,\ x_2=y',\ x_3=y''$.
2. From the definitions, $x_1'=x_2,\ x_2'=x_3$.
3. Solve for the highest derivative: $y'''=2y''-y'+5y$, so $x_3'=5x_1-x_2+2x_3$.
4. Assemble:

$$
\begin{bmatrix}x_1'\\x_2'\\x_3'\end{bmatrix}
=\begin{bmatrix}0&1&0\\0&0&1\\5&-1&2\end{bmatrix}
\begin{bmatrix}x_1\\x_2\\x_3\end{bmatrix}.
$$

The last row holds the original coefficients with signs reversed, in order from $y$ to $y''$.

## Problem 3 — page 2

Convert

$$
\begin{cases}
x_1'=2x_1+x_2,\\
x_2'=3x_1+4x_2
\end{cases}
$$

into a single second-order equation for $x_1$.

**Solution.**

1. Solve the first equation for $x_2$:

$$x_2=x_1'-2x_1.\tag{2}$$

2. Differentiate Eq. (2): $x_2'=x_1''-2x_1'$.
3. Substitute both into the second equation:

$$
x_1''-2x_1'=3x_1+4(x_1'-2x_1)
=3x_1+4x_1'-8x_1=4x_1'-5x_1.
$$

4. Collect: $x_1''-6x_1'+5x_1=0$.
5. Check against the coefficient matrix:

$$
A=\begin{bmatrix}2&1\\3&4\end{bmatrix},\qquad
\det(A-rI)=(2-r)(4-r)-3=r^2-6r+5=0.
$$

This matches the scalar characteristic equation. Its roots are $1$ and $5$.

## Problem 4 — pages 2–3

Find the general solution of

$$
\mathbf{x}'=\begin{bmatrix}3&-2\\2&-2\end{bmatrix}\mathbf{x},
$$

and classify the origin.

**Solution. Step 1. Find the eigenvalues.**

$$
\begin{aligned}
\det(A-rI)&=\det\begin{bmatrix}3-r&-2\\2&-2-r\end{bmatrix}\\
&=(3-r)(-2-r)-(-2)(2).
\end{aligned}
$$

Expanding the product gives $-6-3r+2r+r^2=r^2-r-6$. Thus

$$r^2-r-2=(r-2)(r+1)=0,\qquad r_1=2,\quad r_2=-1.$$

**Step 2. Eigenvector for $r_1=2$.**

$$A-2I=\begin{bmatrix}1&-2\\2&-4\end{bmatrix}.$$

The second row is twice the first; both give $\xi_1=2\xi_2$. Set $\xi_2=1$:

$$\boldsymbol{\xi}^{(1)}=\begin{bmatrix}2\\1\end{bmatrix}.$$

**Step 3. Eigenvector for $r_2=-1$.**

$$A+I=\begin{bmatrix}4&-2\\2&-1\end{bmatrix}.$$

Both rows give $\xi_2=2\xi_1$. Set $\xi_1=1$:

$$\boldsymbol{\xi}^{(2)}=\begin{bmatrix}1\\2\end{bmatrix}.$$

**Step 4. General solution.**

$$
\mathbf{x}=c_1\begin{bmatrix}2\\1\end{bmatrix}e^{2t}
+c_2\begin{bmatrix}1\\2\end{bmatrix}e^{-t}.
$$

**Step 5. Classify the origin.** The eigenvalues are real, distinct and of opposite signs, with $r_1r_2=-2<0$. The origin is a saddle point. Trajectories approach along the direction of $\boldsymbol{\xi}^{(2)}$ and depart along $\boldsymbol{\xi}^{(1)}$.

## Problem 5 — pages 3–4

Find the general solution of

$$
\mathbf{x}'=\begin{bmatrix}1&1\\4&-2\end{bmatrix}\mathbf{x},\tag{3}
$$

and classify the origin.

**Solution. Step 1. Find the eigenvalues.**

$$
\det(A-rI)=(1-r)(-2-r)-(1)(4).
$$

The product expands to $-2-r+2r+r^2=r^2+r-2$. Thus

$$r^2+r-6=(r+3)(r-2)=0,\qquad r_1=2,\quad r_2=-3.$$

**Step 2. Eigenvector for $r_1=2$.**

$$A-2I=\begin{bmatrix}-1&1\\4&-4\end{bmatrix}.$$

Both rows give $\xi_2=\xi_1$, so $\boldsymbol{\xi}^{(1)}=[1,1]^T$.

**Step 3. Eigenvector for $r_2=-3$.**

$$A+3I=\begin{bmatrix}4&1\\4&1\end{bmatrix}.$$

Both rows give $4\xi_1+\xi_2=0$, so $\xi_2=-4\xi_1$. Setting $\xi_1=1$ gives $\boldsymbol{\xi}^{(2)}=[1,-4]^T$.

**Step 4. General solution.**

$$
\mathbf{x}=c_1\begin{bmatrix}1\\1\end{bmatrix}e^{2t}
+c_2\begin{bmatrix}1\\-4\end{bmatrix}e^{-3t}.\tag{4}
$$

**Step 5. Classify the origin.** The eigenvalues $2$ and $-3$ are real, distinct and of opposite signs, so the origin is a saddle point.

## Problem 6 — page 4

Verify that the two vector functions in Eq. (4) solve Eq. (3), and compute their Wronskian.

**Solution. Step 1. Test the first solution.**

With $\mathbf{x}^{(1)}=[e^{2t},e^{2t}]^T$, differentiating each component gives

$$
(\mathbf{x}^{(1)})'=\begin{bmatrix}2e^{2t}\\2e^{2t}\end{bmatrix}.
$$

Multiplying by the matrix,

$$
A\mathbf{x}^{(1)}
=\begin{bmatrix}1&1\\4&-2\end{bmatrix}
\begin{bmatrix}e^{2t}\\e^{2t}\end{bmatrix}
=\begin{bmatrix}e^{2t}+e^{2t}\\4e^{2t}-2e^{2t}\end{bmatrix}
=\begin{bmatrix}2e^{2t}\\2e^{2t}\end{bmatrix},
$$

which agrees.

**Step 2. Test the second solution.**

With $\mathbf{x}^{(2)}=[e^{-3t},-4e^{-3t}]^T$,

$$
(\mathbf{x}^{(2)})'=\begin{bmatrix}-3e^{-3t}\\12e^{-3t}\end{bmatrix},
$$

and

$$
A\mathbf{x}^{(2)}
=\begin{bmatrix}e^{-3t}-4e^{-3t}\\4e^{-3t}+8e^{-3t}\end{bmatrix}
=\begin{bmatrix}-3e^{-3t}\\12e^{-3t}\end{bmatrix},
$$

which agrees.

**Step 3. Compute the Wronskian.** For a system the Wronskian is the determinant of the matrix whose columns are the solution vectors:

$$
W=\det\begin{bmatrix}e^{2t}&e^{-3t}\\e^{2t}&-4e^{-3t}\end{bmatrix}
=-4e^{2t}e^{-3t}-e^{2t}e^{-3t}=-5e^{-t}.
$$

**Step 4. Conclude.** The exponential is never zero, so $W\ne0$ for every $t$ and the two solutions form a fundamental set. Equation (4) is therefore the general solution.

## Problem 7 — page 5

Classify the origin for each system without computing the general solution.

$$
\begin{aligned}
\text{(a)}\quad A&=\begin{bmatrix}-2&0\\0&-5\end{bmatrix},&
\text{(b)}\quad A&=\begin{bmatrix}0&1\\-1&0\end{bmatrix},\\
\text{(c)}\quad A&=\begin{bmatrix}1&2\\2&1\end{bmatrix},&
\text{(d)}\quad A&=\begin{bmatrix}-1&2\\-2&-1\end{bmatrix}.
\end{aligned}
$$

**Solution.** Only the eigenvalues are needed.

- (a) The diagonal entries are $r_1=-2,\ r_2=-5$. Real, distinct, both negative: asymptotically stable node.
- (b) $\det\begin{bmatrix}-r&1\\-1&-r\end{bmatrix}=r^2+1=0\Rightarrow r=\pm i$. Purely imaginary: center, stable but not asymptotically stable; trajectories circle the origin without approaching it.
- (c) $(1-r)^2-4=0\Rightarrow1-r=\pm2$, so $r_1=-1,\ r_2=3$. Real, distinct, opposite signs: saddle.
- (d) $(-1-r)^2+4=0\Rightarrow(r+1)^2=-4$, so $r=-1\pm2i$. Negative real part: asymptotically stable spiral.

## Problem 8 — pages 5–6

Solve

$$
\mathbf{x}'=\begin{bmatrix}1&1\\4&1\end{bmatrix}\mathbf{x},
\qquad \mathbf{x}(0)=\begin{bmatrix}2\\3\end{bmatrix}.
$$

**Solution. Step 1. Eigenvalues.**

$$\det(A-rI)=(1-r)^2-4=0\Rightarrow1-r=\pm2,$$

so $r_1=3,\ r_2=-1$.

**Step 2. Eigenvectors.**

$$
A-3I=\begin{bmatrix}-2&1\\4&-2\end{bmatrix}
\Rightarrow \xi_2=2\xi_1
\Rightarrow\boldsymbol{\xi}^{(1)}=\begin{bmatrix}1\\2\end{bmatrix}.
$$

$$
A+I=\begin{bmatrix}2&1\\4&2\end{bmatrix}
\Rightarrow \xi_2=-2\xi_1
\Rightarrow\boldsymbol{\xi}^{(2)}=\begin{bmatrix}1\\-2\end{bmatrix}.
$$

**Step 3. General solution.**

$$
\mathbf{x}=c_1\begin{bmatrix}1\\2\end{bmatrix}e^{3t}
+c_2\begin{bmatrix}1\\-2\end{bmatrix}e^{-t}.\tag{5}
$$

**Step 4. Impose the initial condition.** At $t=0$ both exponentials equal 1:

$$
\begin{bmatrix}2\\3\end{bmatrix}
=c_1\begin{bmatrix}1\\2\end{bmatrix}
+c_2\begin{bmatrix}1\\-2\end{bmatrix}
\Rightarrow
\begin{cases}c_1+c_2=2,\\2c_1-2c_2=3.\end{cases}
$$

**Step 5. Solve.** Dividing the second equation by 2 gives $c_1-c_2=3/2$. Adding to the first gives $2c_1=7/2$, hence $c_1=7/4$ and $c_2=1/4$.

**Step 6. Write the solution.**

$$
\mathbf{x}(t)=\frac74\begin{bmatrix}1\\2\end{bmatrix}e^{3t}
+\frac14\begin{bmatrix}1\\-2\end{bmatrix}e^{-t}.
$$

The origin is a saddle, and this trajectory leaves along $\boldsymbol{\xi}^{(1)}$.

## Problem 9 — pages 6–7

Convert $u''+5u'+6u=0$ into a system, solve the system by eigenvalues, and confirm that the first component matches the solution of the scalar equation.

**Solution. Step 1. Convert.** Set $x_1=u,\ x_2=u'$. Then $x_1'=x_2,\ x_2'=-6x_1-5x_2$:

$$
\mathbf{x}'=A\mathbf{x},\qquad A=\begin{bmatrix}0&1\\-6&-5\end{bmatrix}.
$$

**Step 2. Eigenvalues.**

$$
\det(A-rI)=\det\begin{bmatrix}-r&1\\-6&-5-r\end{bmatrix}
=(-r)(-5-r)-(1)(-6)=r^2+5r+6.
$$

Setting this to zero gives $(r+2)(r+3)=0$, so $r_1=-2,\ r_2=-3$. This is the characteristic equation of the scalar problem.

**Step 3. Eigenvectors.**

$$
A+2I=\begin{bmatrix}2&1\\-6&-3\end{bmatrix}
\Rightarrow2\xi_1+\xi_2=0
\Rightarrow\boldsymbol{\xi}^{(1)}=\begin{bmatrix}1\\-2\end{bmatrix}.
$$

$$
A+3I=\begin{bmatrix}3&1\\-6&-2\end{bmatrix}
\Rightarrow3\xi_1+\xi_2=0
\Rightarrow\boldsymbol{\xi}^{(2)}=\begin{bmatrix}1\\-3\end{bmatrix}.
$$

**Step 4. General solution.**

$$
\mathbf{x}=c_1\begin{bmatrix}1\\-2\end{bmatrix}e^{-2t}
+c_2\begin{bmatrix}1\\-3\end{bmatrix}e^{-3t}.
$$

**Step 5. Compare with the scalar solution.**

$$x_1(t)=c_1e^{-2t}+c_2e^{-3t},$$

which is the general solution of the scalar equation. The second component

$$x_2(t)=-2c_1e^{-2t}-3c_2e^{-3t}=x_1'(t).$$

The eigenvector entries record the ratio $u'/u$ along each pure solution, namely $-2$ and $-3$.

**Step 6. Classify the origin.** Real, distinct, negative eigenvalues: asymptotically stable node, matching the decay of every scalar solution.

## Problem 10 — pages 7–8

Find the general solution of

$$
\mathbf{x}'=\begin{bmatrix}1&2&0\\0&3&0\\2&-4&2\end{bmatrix}\mathbf{x}.
$$

**Solution. Step 1. Eigenvalues.**

$$
A-rI=\begin{bmatrix}1-r&2&0\\0&3-r&0\\2&-4&2-r\end{bmatrix}.
$$

Expand along the third column:

$$
\det(A-rI)=(2-r)\det\begin{bmatrix}1-r&2\\0&3-r\end{bmatrix}
=(2-r)(1-r)(3-r).
$$

The roots are $r_1=1,\ r_2=2,\ r_3=3$.

**Step 2. Eigenvector for $r_1=1$.**

$$A-I=\begin{bmatrix}0&2&0\\0&2&0\\2&-4&1\end{bmatrix}.$$

The first row gives $\xi_2=0$. The third gives $2\xi_1+\xi_3=0$. Set $\xi_1=1$ to obtain $\boldsymbol{\xi}^{(1)}=[1,0,-2]^T$.

**Step 3. Eigenvector for $r_2=2$.**

$$A-2I=\begin{bmatrix}-1&2&0\\0&1&0\\2&-4&0\end{bmatrix}.$$

The second row gives $\xi_2=0$, the first gives $\xi_1=0$, and the third is satisfied. Set $\xi_3=1$ to obtain $\boldsymbol{\xi}^{(2)}=[0,0,1]^T$.

**Step 4. Eigenvector for $r_3=3$.**

$$A-3I=\begin{bmatrix}-2&2&0\\0&0&0\\2&-4&-1\end{bmatrix}.$$

The first row gives $\xi_2=\xi_1$. The third gives $\xi_3=2\xi_1-4\xi_2=-2\xi_1$. Set $\xi_1=1$ to obtain $\boldsymbol{\xi}^{(3)}=[1,1,-2]^T$.

**Step 5. General solution.**

$$
\mathbf{x}=c_1\begin{bmatrix}1\\0\\-2\end{bmatrix}e^t
+c_2\begin{bmatrix}0\\0\\1\end{bmatrix}e^{2t}
+c_3\begin{bmatrix}1\\1\\-2\end{bmatrix}e^{3t}.
$$

**Step 6. Confirm independence.** Distinct eigenvalues imply independent eigenvectors. Directly,

$$\det\begin{bmatrix}1&0&1\\0&0&1\\-2&1&-2\end{bmatrix}=-1\ne0.$$

Thus the three solutions form a fundamental set. All eigenvalues are positive, so every nonzero solution grows without bound.

---

## Source disambiguation (editorial; not an extra problem)

P4 uses $e^{2t}$ and $e^{-t}$, with eigenvectors $[2,1]^T$ and $[1,2]^T$. P5 uses $e^{2t}$ and $e^{-3t}$, with eigenvectors $[1,1]^T$ and $[1,-4]^T$. P6 explicitly verifies P5's Eq. (4) against Eq. (3); its Wronskian is $-5e^{-t}$. Do not substitute P4's vectors into P6. These statements refer to the source blob identified in the frontmatter.
