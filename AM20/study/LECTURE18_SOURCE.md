---
title: "AM20 Lecture 18 — Systems of first-order equations"
course: AM20
lecture: 18
kind: source-transcription
source: "../files/lectures/AM20 Lecture 18 - Systems of first-order equations.pdf"
source_blob: 7be21e34f4b5d23c48920200f48bcb2dfe3d30f1
source_pages: 8
transcription_method: embedded PDF text and Unicode character maps; LaTeX reconstructed
visual_verification: false
---

# Lecture 18 — Systems of first-order equations

Source transcription of the eight-page lecture, including sections 18.1–18.5, all seven examples, and equation numbers (1)–(18). Mathematical layout and some connective prose are normalized for Markdown. The original PDF controls if there is a discrepancy. The phase-plane figure is described from the recovered captions and surrounding text, not reproduced visually.

[Original PDF](../files/lectures/AM20%20Lecture%2018%20-%20Systems%20of%20first-order%20equations.pdf) · [Supplementary problems transcription](LECTURE18_SUPPLEMENT_SOURCE.md)

Every $n$th order linear equation can be rewritten as a system of $n$ first-order linear equations. The system takes the compact form $\mathbf{x}'=P(t)\mathbf{x}$, where $P(t)$ is an $n\times n$ matrix and $\mathbf{x}$ is an $n\times1$ column vector. That form allows the tools of linear algebra to be applied to differential equations.

## 18.1 From a higher-order equation to a system — pages 1–2

### Example 1 — page 1

The motion of a spring and mass is described by

$$u''+0.125u'+u=0,\tag{1}$$

where $u$ is a position. Rewrite Eq. (1) as a system of first-order equations.

**Solution.**

**Step 1. Name the unknowns.** Introduce $x_1=u,\ x_2=x_1'=u'$. The second variable is the velocity. Differentiating the second definition gives $x_2'=u''$.

**Step 2. Rewrite the equation.** Substitution gives $x_2'+0.125x_2+x_1=0$, and the definition supplies $x_1'=x_2$.

**Step 3. Collect derivatives on the left.**

$$
\begin{cases}
x_1'=x_2,\\
x_2'=-x_1-0.125x_2.
\end{cases}
$$

**Step 4. Write in matrix form.** The system is $\mathbf{x}'=A\mathbf{x}$ with

$$
\mathbf{x}'=\begin{bmatrix}x_1'(t)\\x_2'(t)\end{bmatrix},\qquad
A=\begin{bmatrix}0&1\\-1&-0.125\end{bmatrix},\qquad
\mathbf{x}=\begin{bmatrix}x_1(t)\\x_2(t)\end{bmatrix}.
$$

The same construction works for any order. Set $x_1=y$ and let each new variable be the derivative of the previous one:

$$
\begin{cases}
x_1'=x_2,\\
x_2'=x_3,\\
\vdots\\
x_{n-1}'=x_n,\\
x_n'=F(t;x_1,x_2,\ldots,x_n),
\end{cases}\tag{2}
$$

where the last line is the original equation solved for $y^{(n)}$. More generally a system takes the form

$$
\begin{cases}
x_1'=F_1(t;x_1,\ldots,x_n),\\
\vdots\\
x_n'=F_n(t;x_1,\ldots,x_n),
\end{cases}\tag{3}
$$

with initial conditions $x_1(t_0)=x_1^0,\ x_2(t_0)=x_2^0,\ldots,x_n(t_0)=x_n^0$.

When each $F_i$ in Eq. (3) is linear in the unknowns,

$$
F_i(t;x_1,\ldots,x_n)=p_{i1}(t)x_1+p_{i2}(t)x_2+\cdots+p_{in}(t)x_n+g_i(t),
$$

the system becomes

$$\mathbf{x}'=P(t)\mathbf{x}+\mathbf{g}(t),\tag{4}$$

where

$$
\mathbf{x}(t)=\begin{bmatrix}x_1(t)\\x_2(t)\\\vdots\\x_n(t)\end{bmatrix},\quad
P(t)=\begin{bmatrix}
p_{11}(t)&p_{12}(t)&\cdots&p_{1n}(t)\\
p_{21}(t)&p_{22}(t)&\cdots&p_{2n}(t)\\
\vdots&\vdots&\ddots&\vdots\\
p_{n1}(t)&p_{n2}(t)&\cdots&p_{nn}(t)
\end{bmatrix},\quad
\mathbf{g}(t)=\begin{bmatrix}g_1(t)\\g_2(t)\\\vdots\\g_n(t)\end{bmatrix}.
$$

**Definition 1.** The system Eq. (4) is homogeneous if $\mathbf{g}(t)=\mathbf{0}$, meaning $g_i(t)=0$ for $1\le i\le n$, and nonhomogeneous otherwise.

If

$$p_{ij}(t),g_i(t)\in C(I),\qquad1\le i,j\le n,\tag{5}$$

then the solution of Eq. (4) with prescribed initial conditions exists and is unique on $I$. Condition (5) is assumed from here on.

### Example 2 — page 2

Convert $u^{(4)}-u=0$ into a system of first-order equations.

**Solution.**

**Step 1. Name the unknowns.** Following Eq. (2),

$$x_1=u,\quad x_2=u',\quad x_3=u'',\quad x_4=u''',$$

so that $x_4'=u^{(4)}$.

**Step 2. Use the equation for the last line.** Since $u^{(4)}=u$, $x_4'=x_1$. The definitions supply $x_1'=x_2,\ x_2'=x_3,\ x_3'=x_4$.

**Step 3. Write in matrix form.**

$$
\begin{bmatrix}x_1'\\x_2'\\x_3'\\x_4'\end{bmatrix}
=\begin{bmatrix}0&1&0&0\\0&0&1&0\\0&0&0&1\\1&0&0&0\end{bmatrix}
\begin{bmatrix}x_1\\x_2\\x_3\\x_4\end{bmatrix}.
$$

## 18.2 Superposition for systems — pages 2–3

**Theorem 1 (Principle of superposition).** Consider the homogeneous system

$$\mathbf{x}'=P(t)\mathbf{x}.\tag{6}$$

If $\mathbf{x}^{(1)}(t)$ and $\mathbf{x}^{(2)}(t)$ solve Eq. (6), then $c_1\mathbf{x}^{(1)}(t)+c_2\mathbf{x}^{(2)}(t)$ solves Eq. (6) for any constants $c_1,c_2$.

The superscripts in parentheses label the solutions and are not derivatives.

**Corollary 1.** If $\mathbf{x}^{(1)}(t),\ldots,\mathbf{x}^{(k)}(t)$ solve Eq. (6), then

$$c_1\mathbf{x}^{(1)}(t)+\cdots+c_k\mathbf{x}^{(k)}(t)\tag{7}$$

solves Eq. (6) for any constants $c_1,\ldots,c_k$.

Equation (7) is the general solution and the vectors form a fundamental set when the corresponding complete set of solutions is linearly independent, equivalently when its Wronskian is nonzero throughout $I$. The Wronskian is the determinant of the matrix whose columns are the solution vectors.

> Transcription clarification: the source uses $k$ for the number of solutions in this paragraph; for an $n$-dimensional system, a fundamental set and its square Wronskian require $k=n$. This clarification is editorial.

### Example 3 — page 3

Convert

$$
\begin{bmatrix}x_1'(t)\\x_2'(t)\end{bmatrix}
=\begin{bmatrix}1&1\\4&1\end{bmatrix}
\begin{bmatrix}x_1(t)\\x_2(t)\end{bmatrix}\tag{8}
$$

into a single second-order equation.

**Solution.**

**Step 1. Write out the system.**

$$x_1'=x_1+x_2,\qquad x_2'=4x_1+x_2.$$

**Step 2. Solve the first equation for $x_2$.**

$$x_2=x_1'-x_1.\tag{9}$$

**Step 3. Differentiate Eq. (9).** $x_2'=x_1''-x_1'$.

**Step 4. Substitute into the second equation.**

$$x_1''-x_1'=4x_1+x_2=4x_1+(x_1'-x_1).$$

**Step 5. Collect.**

$$0=x_1''-x_1'-4x_1-x_1'+x_1=x_1''-2x_1'-3x_1.$$

Writing $y=x_1$,

$$y''-2y'-3y=0.\tag{10}$$

The conversion runs in both directions: the system and the higher-order equation are two descriptions of the same problem.

## 18.3 Homogeneous systems with constant coefficients — pages 3–5

When every entry of $P(t)$ is constant, Eq. (6) reduces to

$$\mathbf{x}'=A\mathbf{x},\tag{11}$$

with $A$ a constant matrix.

**Theorem 2.** Equation (11) has solutions of the form

$$\mathbf{x}=\boldsymbol{\xi}e^{rt},\tag{12}$$

where $r$ is an eigenvalue of $A$ and $\boldsymbol{\xi}$ is a corresponding eigenvector, so $A\boldsymbol{\xi}=r\boldsymbol{\xi}$.

**Proof.** Substituting Eq. (12) into Eq. (11) and using $\frac{d}{dt}(\boldsymbol{\xi}e^{rt})=r\boldsymbol{\xi}e^{rt}$ because $\boldsymbol{\xi}$ is constant gives

$$r\boldsymbol{\xi}e^{rt}=A\boldsymbol{\xi}e^{rt}.$$

The scalar $e^{rt}$ is never zero, so it divides out, leaving

$$(A-rI)\boldsymbol{\xi}=\mathbf{0},\tag{13}$$

where $I$ is the identity matrix. Equation (13) has a nonzero solution $\boldsymbol{\xi}$ exactly when $r$ is an eigenvalue of $A$. The scalar characteristic equation becomes $\det(A-rI)=0$, and each root carries a direction $\boldsymbol{\xi}$.

### Example 4 — pages 4–5

Find the general solution of

$$\mathbf{x}'=\begin{bmatrix}1&1\\4&1\end{bmatrix}\mathbf{x}.\tag{14}$$

**Solution. Step 1. Write the eigenvalue problem.**

$$
\begin{bmatrix}1-r&1\\4&1-r\end{bmatrix}
\begin{bmatrix}\xi_1\\\xi_2\end{bmatrix}
=\begin{bmatrix}0\\0\end{bmatrix}.\tag{15}
$$

**Step 2. Find the eigenvalues.**

$$\det(A-rI)=(1-r)^2-4=0
\Rightarrow(1-r)^2=4\Rightarrow1-r=\pm2,$$

so $r_1=3,\ r_2=-1$.

**Step 3. Find the eigenvector for $r_1=3$.**

$$
\begin{bmatrix}-2&1\\4&-2\end{bmatrix}
\begin{bmatrix}\xi_1\\\xi_2\end{bmatrix}
=\begin{bmatrix}0\\0\end{bmatrix}.
$$

Both rows give $\xi_2=2\xi_1$. Setting $\xi_1=1$ gives $\boldsymbol{\xi}^{(1)}=[1,2]^T$. Only the direction matters, since any nonzero multiple is an eigenvector.

**Step 4. Find the eigenvector for $r_2=-1$.**

$$
\begin{bmatrix}2&1\\4&2\end{bmatrix}
\begin{bmatrix}\xi_1\\\xi_2\end{bmatrix}
=\begin{bmatrix}0\\0\end{bmatrix}
\Rightarrow \xi_2=-2\xi_1,
$$

so $\boldsymbol{\xi}^{(2)}=[1,-2]^T$.

**Step 5. Write the two solutions.**

$$
\mathbf{x}^{(1)}=\begin{bmatrix}1\\2\end{bmatrix}e^{3t},
\qquad \mathbf{x}^{(2)}=\begin{bmatrix}1\\-2\end{bmatrix}e^{-t}.
$$

**Step 6. Check the Wronskian.**

$$
W(\mathbf{x}^{(1)},\mathbf{x}^{(2)})(t)
=\det\begin{bmatrix}e^{3t}&e^{-t}\\2e^{3t}&-2e^{-t}\end{bmatrix}
=-2e^{2t}-2e^{2t}=-4e^{2t}\ne0.
$$

**Step 7. Write the general solution.**

$$
\mathbf{x}=\begin{bmatrix}x_1(t)\\x_2(t)\end{bmatrix}
=c_1\begin{bmatrix}1\\2\end{bmatrix}e^{3t}
+c_2\begin{bmatrix}1\\-2\end{bmatrix}e^{-t}.\tag{16}
$$

**Remark 1.** Example 3 showed that Eq. (8) is equivalent to Eq. (10), whose characteristic equation $r^2-2r-3=0$ has roots $3$ and $-1$, giving $y=d_1e^{3t}+d_2e^{-t}$. These are the same exponents as in Eq. (16). Its first component matches $y$ because the conversion set $x_1=y$. The second follows from Eq. (9):

$$
\begin{aligned}
x_2&=y'-y\\
&=(3d_1e^{3t}-d_2e^{-t})-(d_1e^{3t}+d_2e^{-t})\\
&=2d_1e^{3t}-2d_2e^{-t},
\end{aligned}
$$

which matches the second component of Eq. (16).

## 18.4 Reading the solution in the phase plane — pages 5–6

### Example 5 — pages 5–6

The system

$$
\mathbf{x}'=\begin{bmatrix}-3&\sqrt2\\\sqrt2&-2\end{bmatrix}\mathbf{x}\tag{17}
$$

has general solution

$$
\mathbf{x}=c_1\begin{bmatrix}1\\\sqrt2\end{bmatrix}e^{-t}
+c_2\begin{bmatrix}-\sqrt2\\1\end{bmatrix}e^{-4t}.\tag{18}
$$

Describe the behavior of the solutions in the $x_1x_2$ plane.

**Solution.**

**(a) The first solution alone.** Taking $c_2=0$ in Eq. (18) gives coordinates

$$(x_1,x_2)=(c_1e^{-t},\sqrt2c_1e^{-t}).$$

Dividing the second by the first eliminates $t$:

$$x_2=\sqrt2x_1.$$

This is a line through the origin in the direction $\boldsymbol{\xi}^{(1)}=[1,\sqrt2]^T$. For $c_1>0$ the point stays in the first quadrant; for $c_1<0$ it stays in the third.

**(b) The second solution alone.** Taking $c_1=0$ gives

$$(x_1,x_2)=(-\sqrt2c_2e^{-4t},c_2e^{-4t}),$$

so $x_1=-\sqrt2x_2$, a line in the direction $\boldsymbol{\xi}^{(2)}=[-\sqrt2,1]^T$. For $c_2>0$ the point stays in the second quadrant; for $c_2<0$ it stays in the fourth.

**(c) Both tend to the origin.** Both exponents are negative, so

$$
\lim_{t\to\infty}\mathbf{x}^{(1)}(t)=\mathbf{0},
\qquad
\lim_{t\to\infty}\mathbf{x}^{(2)}(t)=\mathbf{0}.
$$

**(d) One decays faster.** The exponent $-4t$ decays faster than $-t$, so for large $t$ the second term of Eq. (18) is negligible next to the first. A general trajectory therefore approaches the origin along the direction of $\boldsymbol{\xi}^{(1)}$ (unless its coefficient is zero).

**(e) Classification.** With both eigenvalues real, distinct, and of the same sign, the origin is called a node. Both are negative here, so the node is asymptotically stable.

### Classification of the origin — page 6

Let $A\in\mathbb{R}^{2\times2}$ have eigenvalues $r_1,r_2$.

**Real eigenvalues.**

**(A) Saddle point.** $r_1,r_2\in\mathbb{R}$, $r_1\ne r_2$, and $r_1r_2<0$. Eigenvalues have opposite signs. Trajectories approach along one eigendirection and depart along the other.

**(B) Node.** $r_1,r_2\in\mathbb{R}$, $r_1\ne r_2$, and $r_1r_2>0$. Eigenvalues have the same sign. The node is asymptotically stable when both are negative and unstable when both are positive (the lecture calls the latter asymptotically unstable).

**Complex eigenvalues.**

**(C) Spiral point.** $r_1,r_2\in\mathbb{C}$ with $\operatorname{Re}(r_1)\ne0$ (nonreal conjugate roots). It is asymptotically stable when the real part is negative and unstable when it is positive (called asymptotically unstable in the lecture).

**(D) Center.** $r_1,r_2\in\mathbb{C}$ with $\operatorname{Re}(r_1)=\operatorname{Re}(r_2)=0$ (purely imaginary conjugate roots). A center is stable but not asymptotically stable since trajectories neither approach the origin nor leave its neighborhood.

**Figure captions recovered from page 6:** (A) saddle; (B) stable node; (C) stable spiral; (D) center.

Page 7 explains that in panels (A) and (B) the straight red lines are the eigendirections, and the arrows show the direction of increasing $t$. The actual plots are available in the original PDF; the graphical marks were not recovered by text extraction.

## 18.5 Worked problems — pages 7–8

### Example 6 — page 7

Write

$$t^2u''+tu'+(t^2-0.25)u=0$$

as a system of first-order equations.

**Solution.**

**Step 1. Solve for the highest derivative.** Dividing by $t^2$ requires $t\ne0$:

$$
u''=-\frac1t u'-\left(1-\frac{0.25}{t^2}\right)u
=\left(\frac{1}{4t^2}-1\right)u-\frac1t u'.
$$

**Step 2. Name the unknowns.** Set $x_1=u,\ x_2=u'$, so $x_1'=x_2$ and $x_2'=u''$.

**Step 3. Write in matrix form.**

$$
\begin{bmatrix}x_1'(t)\\x_2'(t)\end{bmatrix}
=\begin{bmatrix}
0&1\\
\frac{1}{4t^2}-1&-\frac1t
\end{bmatrix}
\begin{bmatrix}x_1(t)\\x_2(t)\end{bmatrix}.
$$

The entries of the matrix are not constant, so this is a system of the form Eq. (6) rather than Eq. (11), and the constant-coefficient eigenvalue method does not apply to it.

### Example 7 — pages 7–8

Find the general solution of Eq. (17) and classify the origin.

**Solution. Step 1. Find the eigenvalues.**

$$
\begin{aligned}
\det(A-rI)&=\det\begin{bmatrix}-3-r&\sqrt2\\\sqrt2&-2-r\end{bmatrix}\\
&=(-3-r)(-2-r)-2\\
&=r^2+5r+4=(r+1)(r+4).
\end{aligned}
$$

Thus $r_1=-1,\ r_2=-4$.

**Step 2. Find the eigenvector for $r_1=-1$.**

$$
\begin{bmatrix}-2&\sqrt2\\\sqrt2&-1\end{bmatrix}
\begin{bmatrix}\xi_1\\\xi_2\end{bmatrix}=\begin{bmatrix}0\\0\end{bmatrix}.
$$

The first row gives $-2\xi_1+\sqrt2\xi_2=0$, so $\xi_2=\sqrt2\xi_1$. Setting $\xi_1=1$ gives $\boldsymbol{\xi}^{(1)}=[1,\sqrt2]^T$.

**Step 3. Find the eigenvector for $r_2=-4$.**

$$
\begin{bmatrix}1&\sqrt2\\\sqrt2&2\end{bmatrix}
\begin{bmatrix}\xi_1\\\xi_2\end{bmatrix}=\begin{bmatrix}0\\0\end{bmatrix}.
$$

The first row gives $\xi_1=-\sqrt2\xi_2$. Setting $\xi_2=1$ gives $\boldsymbol{\xi}^{(2)}=[-\sqrt2,1]^T$.

**Step 4. Write the general solution.** This is Eq. (18).

**Step 5. Classify the origin.** Both eigenvalues are real, distinct and negative, so the origin is an asymptotically stable node, as panel (B) of the figure shows.

---

End of Lecture 18. Page and equation references in this document refer exclusively to the main lecture PDF. Supplementary equation numbering is separate.
