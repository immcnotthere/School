# AM147 — Atomic knowledge inventory

Created 2026-12-16. Source: tutoring on Exercise 1.1(a–c) and subsequent conceptual discussion. Includes explicitly requested eigen concepts and supporting prerequisites as extensions, not yet taught. All atoms start with status `review` (no mastery inferred). IDs are stable; dependencies are direct conceptual prerequisites rather than an exhaustive formal axiomatization. Each atom has one primary retrieval target. See [retention.md](retention.md) for earlier flags and resume point.

Extended 2026-12-28 with A073–A387.

- **A073–A381, MATLAB and programming.** One atom for each MATLAB syntax form, each command and each programming concept in the study text (Young & Mohlenkamp), read from all of its typewriter-font text in Lectures 1–42 (pp. 2–173) and from its glossary (pp. 174–178), plus six items from `Practice/*.m` that the book lacks (four of them can be checked in Chasnov's *Numerical Methods for Engineers*, the other AM 147 text in the math map's library; its PDF page is given. Chasnov states what `clc` and `close all` do and that a script may hold a function; he only shows `...` in use, and does not say that such a function needs its own `end`. F5 and Ctrl+Enter are in neither book). These tables carry a seventh column, **Source**: the lecture and printed page of first use (printed page = PDF page − 8), `Glossary p.N` for commands the lectures never use, or the practice file. The rules are written for this file, not quoted. In each atom that shows code, at least one example stands on the cited page. Nothing here has been taught or tested, and no rule was run in MATLAB.
- **A382–A387, splits.** Six second facts taken out of A013, A049, A056, A062 and A067, which each held more than one. Those five keep their IDs and their first fact.
- The operators `.*`, `*`, `.'` and `'` and the function `conj` already have atoms (A013, A017, A036, A039, A040, A031) and are not repeated.

## Matrix structure

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status |
|---|---|---|---|---|---|
| A001 | Scalar | A single numerical value. | — | What is a scalar? | review |
| A002 | Row | A horizontal sequence of entries in a matrix. | — | Which direction does a row extend? | review |
| A003 | Column | A vertical sequence of entries in a matrix. | — | Which direction does a column extend? | review |
| A004 | Matrix shape | An m × n matrix has m rows and n columns. | A002 A003 | How many rows and columns does a 2 × 3 matrix have? | review |
| A005 | Row vector shape | A row vector with n entries has shape 1 × n. | A004 | State the shape of [1,2,3]. | review |
| A006 | Column vector shape | A column vector with n entries has shape n × 1. | A004 | State the shape of [1;2;3]. | review |
| A007 | Entry indexing | Aᵢⱼ denotes the entry in row i and column j. | A002 A003 | What entry does A₂₃ denote? | review |
| A008 | Square matrix | A matrix whose row and column counts agree. | A004 | Is a 3 × 2 matrix square? | review |
| A009 | Main diagonal | Entries Aᵢᵢ have equal row and column indices. | A007 | Identify the main diagonal of a 2 × 2 matrix. | review |

## Products and shapes

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status |
|---|---|---|---|---|---|
| A010 | Scalar multiplication | Multiply every entry of an array by the same scalar. | A001 A007 | Compute −2[1,−3]. | review |
| A011 | Hadamard product | Multiply corresponding entries of two equally shaped arrays. | A007 | Compute [2,3] ⊙ [4,5]. | review |
| A012 | Hadamard product shape | The product of equally shaped arrays has that same shape. | A004 A011 | What shape results from a Hadamard product of two 2 × 3 matrices? | review |
| A013 | MATLAB element-wise multiplication | The operator .* performs element-wise multiplication. | A011 | Which MATLAB operator multiplies entries element by element? | review |
| A382 | Implicit expansion | With compatible shapes (in each dimension the two sizes are equal or one of them is 1), an element-wise operator repeats the size-1 array along that dimension before combining. | A013 | What shape is [1;2;3] .* [1 2]? | review |
| A014 | Matrix product conformability | AB is defined when columns of A equal rows of B. | A004 | Is (2 × 3)(2 × 3) defined? | review |
| A015 | Matrix product shape | A conformable (m × n)(n × p) product has shape m × p. | A014 | What shape is (2 × 3)(3 × 4)? | review |
| A016 | Matrix product entry | (AB)ᵢⱼ = Σₖ AᵢₖBₖⱼ. | A007 A014 | How do you calculate entry (2,3) of AB? | review |
| A017 | MATLAB matrix multiplication | The operator * performs matrix multiplication for nonscalar matrices. | A016 | Which MATLAB operator denotes matrix multiplication? | review |
| A018 | Real dot product | For two real vectors of equal length, sum their corresponding products. | A011 | Compute the dot product of [1,2] and [3,4]. | review |
| A019 | Row-column product | A 1 × n row times an n × 1 column produces a 1 × 1 scalar. | A015 A016 | What shape does a row times a compatible column yield? | review |
| A020 | Column-row product | An n × 1 column times a 1 × m row produces an n × m outer product. | A015 A016 | What shape is (3 × 1)(1 × 4)? | review |

## Complex numbers and transformations

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status |
|---|---|---|---|---|---|
| A021 | Imaginary unit | i² = −1. | — | What is i²? | review |
| A022 | Complex number form | z = a + bi with a,b real. | A021 | Write the standard form of a complex number. | review |
| A023 | Real part | Re(a + bi) = a. | A022 | Find Re(−3−7i). | review |
| A024 | Imaginary part | Im(a + bi) = b, not bi. | A022 | Find Im(−3−7i). | review |
| A025 | Complex magnitude | \|a+bi\| = √(a²+b²). | A022 | Find \|3+4i\|. | review |
| A026 | Complex conjugation | The conjugate of a+bi is a−bi. | A022 | Conjugate −3−7i. | review |
| A027 | Real part under conjugation | Complex conjugation preserves the real part. | A023 A026 | Does conjugating −3−7i alter −3? | review |
| A028 | Magnitude under conjugation | \|z̄\| = \|z\|. | A025 A026 | Does conjugation alter complex magnitude? | review |
| A029 | Conjugation geometry | Conjugation reflects a point across the real axis. | A023 A024 A026 | Across which axis does complex conjugation reflect? | review |
| A030 | Conjugation of real numbers | If z is real, z̄ = z. | A026 | What is the conjugate of −5? | review |
| A031 | MATLAB conjugation | conj(A) conjugates each entry without changing the shape. | A026 | Which MATLAB function conjugates without transposing? | review |
| A032 | Negation | −A changes every entry Aᵢⱼ to −Aᵢⱼ without exchanging indices. | A007 A010 | Negate [2,−3]. | review |
| A033 | Transpose entry rule | (Aᵀ)ᵢⱼ = Aⱼᵢ. | A007 | Where does entry A₂₃ move under transpose? | review |
| A034 | Transpose shape | An m × n matrix becomes n × m under transpose. | A004 A033 | What shape is the transpose of a 2 × 3 matrix? | review |
| A035 | Transpose preserves entries | Ordinary transpose moves entries without changing their values or signs. | A033 | Does transposing an entry −5 make it +5? | review |
| A036 | MATLAB ordinary transpose | A.' is the nonconjugating transpose. | A033 | Which MATLAB syntax transposes without conjugating? | review |
| A037 | Conjugate transpose | A* = (Ā)ᵀ, equivalently (A*)ᵢⱼ = overline(Aⱼᵢ). | A026 A033 | Conjugate-transpose [2+3i,4−5i]. | review |
| A038 | Real conjugate transpose | For real A, A* = Aᵀ. | A030 A037 | Why is conjugate transpose identical to transpose on real matrices? | review |
| A039 | MATLAB conjugate transpose | A' takes the conjugate transpose of A. | A037 | What does the apostrophe in MATLAB b' do? | review |
| A040 | Postfix transpose scope | In a*b', the transpose applies to b before the multiplication. | A017 A039 | Which operand is transposed in a*b'? | review |

## Functions, inversion and orthogonality

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status |
|---|---|---|---|---|---|
| A041 | Identity function | id(x) = x. | — | What does the identity function do? | review |
| A042 | Function composition | (f∘g)(x) = f(g(x)). | A041 | Which function acts first in f(g(x))? | review |
| A043 | Inverse function | For bijective f, f⁻¹ undoes f in both composition orders. | A041 A042 | What is f⁻¹(f(x))? | review |
| A044 | Involution | A self-map f with f∘f = id. | A041 A042 | Define involution in symbols. | review |
| A045 | Involution is self-inverse | An involution satisfies f⁻¹ = f. | A043 A044 | How does an involution differ from a general invertible function? | review |
| A046 | Negation involution | −(−x) = x. | A032 A044 | Apply negation twice. | review |
| A047 | Reciprocal involution | 1/(1/x) = x for x ≠ 0. | A044 | Why must zero be excluded from reciprocal involution? | review |
| A048 | Conjugation involution | Conjugating twice restores z. | A026 A044 | Conjugate 2−3i twice. | review |
| A049 | Transpose twice | (Aᵀ)ᵀ = A, including rectangular matrices. | A033 | What happens after two transposes? | review |
| A383 | Transpose as an involution | On a set of matrices that contains the transpose of each of its members, transposition is an involution. | A044 A049 | Which map undoes a transpose? | review |
| A050 | Conjugate transpose twice | (A*)* = A on an adjoint-closed domain. | A037 A044 | What happens after two conjugate transposes? | review |
| A051 | Identity matrix | Iₙ has ones on the main diagonal and zeros elsewhere. | A008 A009 | Write I₂. | review |
| A052 | Multiplicative identity | AI = A and IA = A when identity dimensions match. | A016 A051 | What is AIₙ for an m × n matrix A? | review |
| A053 | Matrix inverse | For invertible square A, AA⁻¹ = A⁻¹A = I. | A008 A052 | Define the inverse of a square matrix. | review |
| A054 | Invertibility | A square matrix is invertible if a two-sided matrix inverse exists. | A053 | What property must a square matrix possess to have an inverse? | review |
| A055 | Transpose versus inverse | For a general square matrix A, Aᵀ need not equal A⁻¹. | A033 A053 | Does AAᵀ necessarily equal I? | review |
| A056 | Orthogonal matrix | A real square Q is orthogonal when QᵀQ = I. | A008 A033 A051 | State the defining equation of a real orthogonal matrix. | review |
| A384 | Orthogonal matrix, either order | For a real square Q, QᵀQ = I holds exactly when QQᵀ = I. | A056 | If QᵀQ = I for a square Q, what is QQᵀ? | review |
| A057 | Orthogonal matrix inverse | For orthogonal Q, Q⁻¹ = Qᵀ. | A053 A056 | What is the inverse of an orthogonal matrix? | review |
| A058 | Vector orthogonality | Two real vectors are orthogonal if their dot product is zero. | A018 | Are [1,1] and [1,−1] orthogonal? | review |
| A059 | Unit vector | A vector with Euclidean norm one. | A018 | Is [1,0] a unit vector? | review |
| A060 | Orthonormality | A set of mutually orthogonal unit vectors. | A058 A059 | What two conditions define orthonormal vectors? | review |
| A061 | Orthogonal matrix columns | The columns of a real orthogonal matrix form an orthonormal basis of its space. | A056 A060 | What does QᵀQ = I tell us about Q's columns? | review |
| A062 | Unitary matrix | A complex square U is unitary when U*U = I. | A037 A051 A056 | What replaces transpose in the complex analogue of orthogonality? | review |
| A385 | Unitary matrix, either order | For a complex square U, U*U = I holds exactly when UU* = I. | A062 | If U*U = I for a square U, what is UU*? | review |
| A063 | Unitary matrix inverse | For unitary U, U⁻¹ = U*. | A053 A062 | What is the inverse of a unitary matrix? | review |

## Eigen concepts — requested extension, not yet taught

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status |
|---|---|---|---|---|---|
| A064 | Eigenvector | A nonzero vector v such that Av = λv for some scalar λ. | A008 A010 A016 | Why must an eigenvector be nonzero? | review |
| A065 | Eigenvalue | The scalar λ in Av = λv for a nonzero v. | A064 | What does λ describe in Av = λv? | review |
| A066 | Eigenpair | A corresponding eigenvalue and nonzero eigenvector (λ,v). | A064 A065 | What two objects constitute an eigenpair? | review |
| A067 | Eigenvector direction | A real eigenvector stays on its line under A. | A064 A065 | Where does Av lie when v is a real eigenvector of A? | review |
| A386 | Negative eigenvalue | A negative eigenvalue reverses the orientation of its eigenvectors. | A067 | If Av = −2v, what happens to the direction and length? | review |
| A387 | Zero eigenvalue | The eigenvalue 0 sends its eigenvectors to the zero vector. | A067 | If λ = 0, what is Av? | review |
| A068 | Eigenvalue equation rearrangement | Av = λv is equivalent to (A−λI)v = 0. | A051 A064 A065 | Rewrite Av = λv as a homogeneous system. | review |
| A069 | Characteristic equation | The eigenvalues of square A are the roots of det(A−λI)=0. | A068 | What equation determines eigenvalues? | review |
| A070 | Eigenspace | For eigenvalue λ, ker(A−λI), including the zero vector. | A068 | Does an eigenspace include zero? | review |
| A071 | Eigenvalue of identity | For Iₙ every nonzero vector is an eigenvector with eigenvalue 1. | A052 A064 | What eigenvalue does Iₙ assign to a nonzero vector? | review |
| A072 | Eigenvalue of orthogonal matrix | Every complex eigenvalue of a real orthogonal matrix has magnitude 1. | A025 A056 A065 | Can an orthogonal matrix have eigenvalue 2? | review |

## MATLAB syntax — typing vectors and matrices

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A073 | Row vector in brackets | `[0 1 2 3]` is a row vector: the entries go inside square brackets with spaces between them. | A005 | Type the row vector 5, 20, 30. | review | L1 p.2 |
| A074 | Comma between entries | Inside brackets a comma separates two entries of the same row, exactly as a space does: `A = [1,3,-2,5;-1,-1,5,4;0,1,-9,0]`. | A073 | What does a comma do inside `[ ]`? | review | L8 p.36 |
| A075 | Semicolon starts a new row | Inside brackets a semicolon ends the current row: `u = [9; 10; 11; 12; 13]` is a column vector. | A073 A006 | Type the column vector 9, 10, 11. | review | L1 p.2 |
| A076 | Matrix typed row by row | A matrix is typed as its rows in order, with a semicolon between rows: `A = [1 3 -2 5; -1 -1 5 4; 0 1 -9 0]`. | A075 A004 | Type the matrix whose rows are 1 2 and 3 4. | review | L8 p.36 |
| A077 | A new line starts a new row | While the bracket is still open, continuing on the next line starts a new row, as a semicolon would. | A076 | Besides `;`, what starts a new row while a matrix is being typed? | review | L23 p.94 |
| A078 | Minus sign inside brackets | In `A = [1 3 -2 5; -1 -1 5 4; 0 1 -9 0]` the `-2` is its own entry, because the minus touches the 2 and has a space before it; `[3 - 2]` is the single number 1. | A073 | How many entries does `[1 -2]` have? | review | L8 p.36 |
| A079 | Decimal without the zero | `.1` is the number 0.1: the zero before the point may be left out. | — | What number is `.25`? | review | L1 p.2 |
| A080 | Power-of-ten notation | `1e-10` is 1 × 10⁻¹⁰: the integer after `e` is the power of ten. | — | Type 2.5 × 10⁻³ using `e`. | review | L11 p.50 |
| A081 | Colon range `a:b` | `a:b` is the row vector a, a+1, a+2, … that stops at b: `2:4` is 2, 3, 4. | A073 | Which numbers are in `2:4`? | review | L1 p.2 |
| A082 | Colon range with a step `a:h:b` | `a:h:b` starts at a and adds h each time without going past b: `-1:.1:1`. | A081 | Type the numbers from 0 to 2 in steps of 0.5. | review | L1 p.2 |
| A083 | Arithmetic comes before the colon | `1:n-1` runs from 1 to n−1, because `+` and `-` are worked out before `:`; the book also writes it `1:(n-1)`. | A081 | Is `1:n-1` the same as `(1:n)-1`? | review | L21 p.84 |
| A084 | Empty array `[]` | `a = []` makes an array with no entries. | A073 | How do you make an array that holds nothing yet? | review | L5 p.20 |
| A085 | Append to a row vector | `a = [a x(i)]` rebuilds `a` as its old entries followed by `x(i)`. | A073 A167 | Add the number `x` to the end of the row vector `a`. | review | L5 p.20 |
| A086 | Add a row underneath | `Y = [Y; y']` rebuilds `Y` with the row `y'` added at the bottom; the new row needs as many columns as `Y`. | A075 A085 | Add the row `r` under the matrix `Y`. | review | L30 p.127 |
| A087 | Join columns end to end | `[0; y; 0]` is the column `y` with a 0 put above it and a 0 below it. | A075 | Put a 5 on top of the column vector `u`. | review | L33 p.136 |
| A088 | Type a row, then transpose it | `[1 2 3 4]'` types a row and turns it into a column in the same statement. | A073 A039 | What shape is `[1 2 3 4]'`? | review | L8 p.36 |

## MATLAB syntax — indexing

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A089 | Entry of a vector `u(k)` | `u(2)` is the 2nd entry of `u`: the position goes in parentheses after the name. | A073 | Read the 3rd entry of `v`. | review | L1 p.2 |
| A090 | Positions start at 1 | The first entry is `x(1)`; MATLAB has no position 0. | A089 | What is the position number of a vector's first entry? | review | L21 p.86 |
| A091 | Change one entry | `u(2) = 47` replaces the 2nd entry of `u` and leaves the others alone. | A089 A105 | Set the 4th entry of `u` to 0. | review | L1 p.2 |
| A092 | Slice `u(a:b)` | `u(2:4)` is the vector made of entries 2, 3 and 4 of `u`. | A089 A081 | Take entries 3 through 6 of `x`. | review | L1 p.2 |
| A093 | Slice with a step | `w(2:2:n)` picks entries 2, 4, 6, … up to n. | A092 A082 | Which entries does `w(1:3:10)` pick? | review | L22 p.90 |
| A094 | Set a slice to one number | `w(2:2:n) = 4` puts 4 into every entry the slice picks. | A093 A091 | Set entries 1 to 5 of `z` to 0 in one statement. | review | L22 p.90 |
| A095 | Set a slice to a vector | `u(2:n) = v` copies `v` into entries 2 to n; `v` must have exactly that many entries. | A092 A091 | In `u(2:5) = v`, how many entries must `v` have? | review | L34 p.139 |
| A096 | `end` inside an index | Inside the parentheses of an index, `end` means the last position: `x(2:end)` is everything except the first entry. | A092 | What does `x(1:end-1)` leave out? | review | L27 p.106 |
| A097 | Entry of a matrix `A(i,j)` | `A(i,j)` is the entry in row i and column j, row first: `e(1,1)` is the top-left entry of `e`. | A089 A007 | Read the entry in row 2, column 3 of `A`. | review | L14 p.59 |
| A098 | A bare colon means all | In an index, `:` alone stands for every row or every column: `v(:,1)` is the whole first column. | A097 | Take the whole 2nd column of `A`. | review | L14 p.59 |
| A099 | Whole row `T(i,:)` | `T(i,:)` is row i of `T` with all its columns. | A098 | Take the 3rd row of `T`. | review | L23 p.95 |
| A100 | Several rows, all columns | `Y(1:10,:)` is the first ten rows of `Y`. | A092 A098 | Take rows 2 to 4 of `Y`, all columns. | review | L29 p.124 |
| A101 | Block `X(a:b,c:d)` | Two ranges pick a block: `X(1:6,1:6)` is the top-left 6 × 6 corner of `X`. | A092 A097 | Take the top-left 2 × 2 corner of `X`. | review | L23 p.93 |
| A102 | Fill a whole column | `u(:,1) = f(x)` replaces the first column of `u` with the values `f(x)`. | A098 A095 | Replace column 1 of `u` with the vector `v`. | review | L35 p.144 |
| A103 | Fill a whole row | `u(1,:) = g1(t)` replaces the first row of `u` with the values `g1(t)`. | A099 A095 | Replace row 1 of `u` with the vector `r`. | review | L35 p.144 |
| A104 | A position looked up in another array | An index may itself be an array entry: `y(T(5,2))` is the entry of `y` at the position stored in `T(5,2)`. | A097 | If `T(5,2)` is 7, which entry of `y` is `y(T(5,2))`? | review | L23 p.95 |

## MATLAB syntax — operators

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A105 | Assignment `=` | `x = expression` works out the right side first, then stores the result under the name on the left. | — | In `z = 3 + 4`, what ends up stored in `z`? | review | L1 p.2 |
| A106 | Parentheses group | Parentheses decide what is worked out first: `(a + b)/2` adds before dividing. | — | What does `a + b/2` compute instead of the midpoint? | review | L5 p.19 |
| A107 | Add or subtract arrays | `A + B` and `A - B` combine two arrays of the same shape entry by entry: `A + A` doubles every entry. | A004 | How does `A + A` combine the entries? | review | L8 p.37 |
| A108 | Add a number to an array | `A + 3` adds 3 to every entry of `A`. | A107 | What does `A + 3` do to a matrix `A`? | review | L8 p.37 |
| A109 | Multiply an array by a number | `2*A` multiplies every entry of `A` by 2; no dot is needed. | A010 | Does `2*A` need a dot? | review | L8 p.37 |
| A110 | Divide an array by a number | `x/el` divides every entry of `x` by the number `el`; no dot is needed. | A010 | What does `x/2` do to a vector `x`? | review | L16 p.64 |
| A111 | Power of a number `^` | `x^3` is x × x × x for a number `x`. | — | Type x cubed. | review | L3 p.12 |
| A112 | Power comes before division | `^` is done before `/`: `x^1/3` means (x¹)/3, so the cube root must be written `x^(1/3)`. | A111 A106 | What does `8^1/3` give? | review | L3 p.12 |
| A113 | Matrix power | For a square matrix, `B^3` means `B*B*B`. | A017 A008 | What does `B^2` mean for a square matrix `B`? | review | L8 p.37 |
| A114 | `^` on a vector is an error | `[-2 -1.8 -1.6]^2` asks for the matrix product of the vector with itself and gives an error. | A113 A014 | Why does `x^2` fail when `x` is a row vector? | review | L1 p.5 |
| A115 | Entry-by-entry power `.^` | `x.^2` squares every entry of `x` separately. | A011 | Square every entry of the vector `x`. | review | L1 p.5 |
| A116 | Entry-by-entry division `./` | `a./b` divides each entry of `a` by the entry of `b` in the same position. | A011 | Divide each entry of `a` by the matching entry of `b`. | review | L1 p.5 |
| A117 | Where the dot is needed | The dot is needed in `.^`, `.*` and `./`, when two arrays are to be combined entry by entry. | A115 A116 A013 | Which three operators have a dot form? | review | L1 p.5 |
| A118 | No dot for `+` | `+` is always entry by entry, so it has no dot form. | A107 | Is there a dot form of `+`? | review | L1 p.5 |
| A119 | Backslash solves a linear system | `x = A\b` solves A x = b for `x`. | A076 A016 | Which operator solves A x = b? | review | L9 p.43 |
| A120 | Backslash with more equations than unknowns | When a system has more equations than unknowns and no exact solution, `\` returns the least-squares solution, as in `k = z'\dn'`. | A119 | What kind of solution does `\` give for an inconsistent overdetermined system? | review | L20 p.82 |
| A121 | Right matrix division `/` | For matrices, `A/B` is equivalent to `A*inv(B)`. | A326 A017 | Which matrix product is `A/B` equivalent to? | review | Glossary p.174 |
| A122 | Greater than `>` | `a > b` is true when a is larger than b. | — | Write the test “r is larger than tol”. | review | L4 p.15 |
| A123 | Less than `<` | `a < b` is true when a is smaller than b. | — | Write the test “i is below 1000”. | review | L4 p.16 |
| A124 | Less than or equal `<=` | `a <= b` is true when a is smaller than or equal to b; the `=` is typed second. | A123 | Type the test “i is at most 20”. | review | L5 p.20 |
| A125 | Greater than or equal `>=` | `a >= b` is true when a is larger than or equal to b. | A122 | Type the test “M is at least m”. | review | L16 p.67 |
| A126 | Equality test `==` | `a == b` asks whether a and b are equal; a single `=` would assign instead of ask. | A105 | What is the difference between `y = 0` and `y == 0`? | review | L5 p.19 |
| A127 | Not equal `~=` | `a ~= b` is true when a and b differ. | A126 | Type the test “m is not equal to n”. | review | L17 p.69 |
| A128 | And `&` | `c1 & c2` is true only when both conditions are true. | A122 | When is `abs(y) > tol & i < 1000` true? | review | L4 p.16 |
| A129 | Or `\|\|` | `c1 \|\| c2` is true when at least one of the two conditions is true. | A122 | When is `rem(m,2) ~= 0 \|\| rem(n,2) ~= 0` false? | review | L25 p.102 |
| A130 | A comparison is worth 1 or 0 | A true comparison has the value 1 and a false one the value 0. | A124 | What number is `(3 <= 2)`? | review | L26 p.103 |
| A131 | Comparing arrays | On arrays a comparison is made entry by entry and gives an array of 1s and 0s. | A130 | What is `[1 5 3] <= 3`? | review | L26 p.103 |
| A132 | A comparison used as a mask | Multiplying by a comparison keeps the values where it is true and turns the rest into 0: `sin(x.*y).^3.*(2*x + y <= 2)`. | A131 A013 | What happens to the entries of `g` where x is negative in `g.*(x >= 0)`? | review | L26 p.103 |

## MATLAB syntax — statements, functions and blocks

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A133 | Semicolon hides the result | A statement that ends with `;` runs without printing what it computed. | A105 | How do you stop a line from printing its result? | review | L2 p.7 |
| A134 | No semicolon prints | A statement without `;` prints its result, also when it sits inside a program. | A133 | Why does the book's `mynewton` print x on every step? | review | L3 p.11 |
| A135 | A name alone shows its value | Entering a variable's name by itself prints its current value. | A166 | How do you look at what `x` holds? | review | L1 p.3 |
| A136 | Two statements on one line | A `;` between statements lets several share one line: `c = f(a); d = f(b);`. | A133 | Write `a = 1` and `b = 2` on one line without printing. | review | L5 p.19 |
| A137 | Comment `%` | MATLAB ignores everything from `%` to the end of the line; it is a note for the reader. | — | What does MATLAB do with the text after `%`? | review | L2 p.6 |
| A138 | Text in single quotes | Text is written between single quotes: `'red'`. | — | How is the word red handed to `plot`? | review | L2 p.7 |
| A139 | Calling a function | A function is used by writing its name and then its inputs in parentheses, separated by commas: `linspace(0,2*pi,41)`. | — | Where do a function's inputs go? | review | L1 p.4 |
| A140 | Command followed by a word | Some commands take a plain word after a space instead of parentheses: `format long`, `hold on`, `help plot`. | — | Type the command that switches to long format. | review | L1 p.3 |
| A141 | Anonymous function `@(x)` | `f = @(x) 2*x.^2 - 3*x + 1` defines f in one line: `@`, the input name in parentheses, then the formula. | A139 A105 | Define g(x) = x³ − 5 as an anonymous function. | review | L1 p.4 |
| A142 | Using an anonymous function | Once defined, `f(2.23572)` evaluates it like any other function. | A141 | After `f = @(x) x^2`, what is `f(3)`? | review | L1 p.4 |
| A143 | Anonymous function of two inputs | `@(x,y) x.*sin(x.*y)` takes two inputs, listed with a comma. | A141 | Define h(x,y) = x + 2y as an anonymous function. | review | L23 p.93 |
| A144 | Anonymous function that returns a vector | The formula may be a bracketed column: `@(x) [x(1)^3 + x(2) - 1; x(2)^3 - x(1) + 1]`. | A141 A075 A089 | In that function, what does `x(2)` refer to? | review | L13 p.58 |
| A145 | Dots inside a function meant for vectors | A function that will be given a vector must be written with `.*`, `./` and `.^`. | A141 A117 | Why is `f = @(x) x^2` wrong for `f([1 2 3])`? | review | L1 p.5 |
| A146 | Passing a named function `@name` | `@mypendulum` hands the function saved in `mypendulum.m` to another command, as in `ode45(@mypendulum,[0 20],[1;-1.5])`. | A141 A148 | How do you pass the function file `myf.m` to `ode45`? | review | L29 p.124 |
| A147 | M-file | A program is saved in a file whose name ends in `.m`. | — | What suffix does a MATLAB program file have? | review | L2 p.6 |
| A148 | First line of a function | A function file begins `function y = myfunc(x)`: the word `function`, the output name, `=`, the function's name, then the input in parentheses. | A139 A147 | Write the first line of a function `sq` with input `x` and output `y`. | review | L2 p.6 |
| A149 | File named after the function | The function `myfunc` is saved as `myfunc.m`. | A148 | What file name does the function `mysum` need? | review | L2 p.6 |
| A150 | Several inputs | Several inputs are separated by commas in the first line: `function y = myfunc2d(x,p)`. | A148 | Write the first line of a function `f` with inputs `a` and `b` and output `c`. | review | L2 p.7 |
| A151 | Several outputs | Several outputs go in square brackets in the first line: `function [x2 x3 x4] = mypowers(x)`. | A148 | How does the first line show that a function has two outputs? | review | L2 p.7 |
| A152 | Catching several outputs | `[x2 x3 x4] = mypowers(x)` stores the three outputs in three variables, in the order the function lists them. | A151 A139 | How do you receive both outputs of `mybisect`, whose first line is `function [x e] = mybisect(f,a,b,n)`? | review | L2 p.7 |
| A153 | Function with no output | A first line without the `y =` part, `function myfuncnoreturn(x)`, makes a function that returns nothing. | A148 | What is missing from the first line of a function that returns nothing? | review | L2 p.7 |
| A154 | `end` at the bottom of a function | The book's function files close with a final `end` line, as `myfunc.m` does. | A148 | What is the last line of `myfunc.m`? | review | L2 p.6 |
| A155 | `end` closes a block | Every `for`, `while` and `if` is closed by its own `end`. | — | Which word closes a `for` loop? | review | L3 p.11 |
| A156 | Blocks inside blocks | A block inside another needs its own `end` before the outer one's: an `if` inside a `for` gives two `end` lines. | A155 | A `for` contains an `if`. How many `end` lines are needed? | review | L4 p.15 |
| A157 | `for` loop | `for i = 1:n` … `end` runs the lines in between once for each value in `1:n`, with `i` set to that value. | A081 A155 | Write the opening line of a loop that runs 20 times. | review | L3 p.11 |
| A158 | `while` loop | `while condition` … `end` repeats the lines in between for as long as the condition is true. | A122 A155 | Write the opening line of a loop that runs while `abs(y)` exceeds `tol`. | review | L4 p.15 |
| A159 | `if` statement | `if condition` … `end` runs the lines in between only when the condition is true. | A122 A155 | Write the opening line that tests whether `r` exceeds `tol`. | review | L4 p.14 |
| A160 | `else` branch | In `if` … `else` … `end`, the lines after `else` run when the condition is false. | A159 | Which lines run when the `if` condition is false? | review | L5 p.18 |
| A161 | `break` | `break` leaves the enclosing `for` or `while` loop at once; the program goes on after that loop's `end`. | A157 | Which statement jumps out of a loop? | review | L5 p.19 |
| A162 | `return` | `return` ends the function at that line and goes back to whatever called it. | A148 | Which statement ends a function before its last line? | review | L17 p.69 |
| A163 | Symbolic function `f(x) = ...` | After `syms x`, the statement `f(x) = x^2` defines a symbolic function that can be called as `f(2)`; written `f = x^2` it cannot be called that way. | A342 A344 | After `syms x` and `f = x^2`, what must you use instead of `f(2)`? | review | L7 p.28 |

## Programming concepts

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A164 | Command window | The window where a command is typed and runs as soon as Enter is pressed. | — | Where do you type a command to run it at once? | review | L1 p.2 |
| A165 | Prompt | The mark `>>` shows where to type and is never typed itself; the book prints it as ≫. | A164 | Do you type the `>>`? | review | L1 p.2 |
| A166 | Variable | A name that holds a value until something else is assigned to it. | A105 | What does `x` hold after `x = 5` and then `x = 7`? | review | L1 p.3 |
| A167 | Updating a variable | `S = S + i` reads the old value of `S`, adds `i`, and stores the sum back in `S`. | A166 A105 | If `S` is 10 and `i` is 4, what is `S` after `S = S + i`? | review | L3 p.11 |
| A168 | The basic object is a matrix | MATLAB's basic objects are matrices, that is arrays of numbers; a vector is a matrix with one row or one column. | A004 | As a matrix, what shape is a row vector with 5 entries? | review | L1 p.2 |
| A169 | Input | A value handed to a function inside its parentheses. | A139 | In `sin(pi)`, what is the input? | review | L1 p.4 |
| A170 | Output | The value a function hands back, which `=` can store under a name. | A139 A105 | In `y = sin(x)`, where does the output go? | review | L2 p.6 |
| A171 | Built-in function | A function that comes with MATLAB, such as `sin` or `exp`. | A139 | Name two built-in functions. | review | L1 p.4 |
| A172 | Built-in functions accept vectors | Given a vector, `sin(x)` returns the vector of the sines of its entries. | A171 | How many entries has `sin(x)` when `x` has 41? | review | L1 p.4 |
| A173 | Vectorization | Putting several numbers into one vector and treating the whole vector at once. | A172 A117 | How do you evaluate f at 21 points without a loop? | review | L1 p.5 |
| A174 | A formula is plotted as data | Before a function can be plotted it is turned into data: a vector of x values and the vector of y values computed from it. | A173 A274 | Which two vectors must exist before `plot` can draw f? | review | L1 p.5 |
| A175 | Program | A list of commands saved in an M-file so that it can be run again. | A147 | What is gained by saving commands in a file? | review | L2 p.6 |
| A176 | Function program | A program with inputs and outputs, used the same way as a built-in function. | A175 A148 | Name the two kinds of M-file program. | review | L2 p.6 |
| A177 | Script program | A program with no inputs and no outputs. | A175 | How does a script differ from a function in inputs and outputs? | review | L2 p.8 |
| A178 | Running a script | A script saved as `mygraphs.m` is run by entering its name, `mygraphs`. | A177 | How do you run the script `mysum.m`? | review | L2 p.8 |
| A179 | Working directory | The folder MATLAB is working in; the book has you save each program there. | A147 | Where does the book tell you to save `myfunc.m`? | review | L2 p.6 |
| A180 | Workspace | The variables that currently exist for the command window. | A166 | What is the workspace? | review | L2 p.6 |
| A181 | A function cannot see the workspace | A function cannot use the workspace's variables unless they are handed to it as inputs. | A176 A180 | A function uses `c`, which exists in the workspace but is not an input. Can it read `c`? | review | L2 p.6 |
| A182 | A function's inner variables stay inside | Variables created inside a function do not appear in the workspace afterwards; only the outputs come back. | A181 | After `z = myfunc(2)`, is the function's inner `y` in the workspace? | review | L2 p.7 |
| A183 | A script shares the workspace | A script may use, create and change the workspace's variables. | A177 A180 | A script sets `x = 3`. What is `x` in the command window afterwards? | review | L2 p.8 |
| A184 | The body must set the output | Somewhere in the function body the output variable has to be given a value. | A148 | In `function y = f(x)`, which variable must the body assign? | review | L2 p.6 |
| A185 | Printing | Showing a value in the command window. | A164 | What does “the program prints x” mean? | review | L2 p.7 |
| A186 | Header comments of a function | The comments at the top of a function should give at least its purpose, its inputs and its outputs. | A137 A176 | What three things do a function's top comments state? | review | L2 p.9 |
| A187 | Header comment of a script | A script should begin with a comment stating its purpose. | A137 A177 | What does the first comment of a script state? | review | L2 p.9 |
| A188 | Loop | A set of commands that is carried out repeatedly. | — | What is a loop? | review | L3 p.10 |
| A189 | Loop index | The variable named after `for`; on each pass it holds the next value of the range. | A157 A166 | In `for i = 1:n`, what is `i` on the third pass? | review | L3 p.11 |
| A190 | Loop body | The lines between the `for` or `while` line and its `end`: these are what is repeated. | A188 A155 | Which lines of a loop are repeated? | review | L3 p.11 |
| A191 | Iteration | One pass through the body of a loop; the book also calls it a step. | A190 | How many iterations does `for i = 1:10` make? | review | L3 p.11 |
| A192 | Accumulator | A variable that gathers a running total inside a loop, as `S` does in `S = S + i`. | A167 A190 | `S` starts at 0 and the loop adds `i` for i = 1, 2, 3. What is `S` at the end? | review | L3 p.11 |
| A193 | Start value before the loop | The accumulator gets its starting value (`S = 0`) before the loop begins. | A192 | Why is `S = 0` placed above the `for` line and not inside the loop? | review | L3 p.11 |
| A194 | Counter | A variable raised by 1 on every pass (`i = i + 1`), so the program knows how many passes it has made. | A167 | Write the line that raises the counter `i` by one. | review | L4 p.16 |
| A195 | `for` runs a set number of times | The number of passes of a `for` loop is fixed by its range before it starts. | A157 | How many times does `for i = 1:n` run its body? | review | L3 p.11 |
| A196 | `while` runs until its condition fails | A `while` loop makes as many passes as it takes for its condition to become false. | A158 | When do you choose `while` over `for`? | review | L4 p.15 |
| A197 | Condition | An expression that is either true or false, such as `r > tol`. | A122 | What two values can a condition have? | review | L4 p.15 |
| A198 | Conditional statement | A part of a program that runs only when a condition holds. | A197 A159 | What decides whether the lines inside an `if` run? | review | L4 p.14 |
| A199 | Two-way choice | `if` … `else` … `end` runs exactly one of its two blocks. | A160 | Can both blocks of an `if` … `else` run in the same pass? | review | L5 p.18 |
| A200 | Tolerance | A small number chosen in advance; the result is accepted once the error measure is below it. | — | What is `tol` for in `mynewtontol`? | review | L4 p.14 |
| A201 | Stopping condition | The test that ends a `while` loop: `while abs(y) > tol` stops when `abs(y)` is no longer above `tol`. | A196 A200 | In `while abs(y) > tol`, when does the loop stop? | review | L4 p.15 |
| A202 | Infinite loop | A `while` loop whose condition never becomes false runs forever. | A196 | What happens if `tol` is smaller than the program can ever reach? | review | L4 p.16 |
| A203 | Safety stop | Adding a counter and a limit to the condition (`& i < 1000`) guarantees that the loop ends. | A194 A128 A202 | How does the book protect a `while` loop from running forever? | review | L4 p.16 |
| A204 | Leaving a loop early | A program uses `break` when the goal is reached before the planned passes are used up, as when bisection lands exactly on the root. | A161 | Why does `mybisect` contain a `break`? | review | L5 p.19 |
| A205 | Keep the previous value | To compare a new value with the one before, copy it first (`Sold = Snew`) and only then change it. | A167 | Why is `Sold = Snew` placed before `Snew = Snew + r^i`? | review | L4 p.17 |
| A206 | Move values along for the next pass | At the end of a pass the newer values are copied into the older names: `x0 = x1;` and only then `x1 = x;`. | A167 A136 | What is lost if `x1 = x` is done before `x0 = x1`? | review | L6 p.23 |
| A207 | Check the inputs first | A program can test its inputs at the start and stop with a message when they cannot work. | A159 A236 | What does `mybisect` check before it starts bisecting? | review | L5 p.19 |
| A208 | A function as an input | A function can be handed to a program like any other input: `mynewton(f,f1,x0,n)` receives `f` and `f1`. | A141 A169 | How does `mynewton` get the function it is solving? | review | L3 p.11 |
| A209 | Growing an array | Starting from `[]` and appending inside a loop collects results whose number is not known in advance. | A084 A085 A190 | How does `myrootfind` build its list of left edges? | review | L5 p.20 |
| A210 | Make the array first, then fill it | `u = zeros(1,n+1)` creates the array at full size, and the program then sets its entries. | A321 A091 | What does `u = zeros(1,n+1)` prepare? | review | L34 p.139 |
| A211 | Math index 0 is MATLAB position 1 | The points x₀ … xₙ are stored as `x(1)` … `x(n+1)`. | A090 | In which position is xₙ stored? | review | L21 p.86 |
| A212 | n intervals need n+1 points | `linspace(a,b,n+1)` gives the n+1 points that cut [a,b] into n intervals. | A260 | How many points divide [a,b] into 10 intervals? | review | L21 p.88 |
| A213 | A loop rewritten as one vector expression | A sum built in a loop can be written with slices and `sum`: `.5*sum((y(1:n-1)+y(2:n)).*(x(2:n)-x(1:n-1)))`. | A173 A092 A266 A192 | Which command takes the accumulator's place when a loop is vectorized? | review | L21 p.87 |
| A214 | A program can call another program | `mydblsimpweights` calls `mysimpweights` twice instead of repeating its lines. | A176 | How does `mydblsimpweights` get its one-dimensional weights? | review | L25 p.102 |
| A215 | Check an answer by putting it back | After solving A x = b for `x1`, compute `A*x1 - b`; it should be close to zero. | A119 | How do you check a solution `x` of A x = b? | review | L9 p.44 |
| A216 | Floating-point number | The computer stores a number as a finite string of binary digits, so only a fixed number of significant digits is kept. | — | Why can the computer not store most numbers exactly? | review | L11 p.48 |
| A217 | Double precision | The standard floating-point format, which MATLAB calculates in. | A216 | What is MATLAB's ordinary number format called? | review | L28 p.110 |
| A218 | Roundoff error | Because only a finite number of digits is kept after each operation, results are slightly off: after `mythree = (sqrt(3))^2`, `mythree - 3` gives `-4.4409e-16`, not 0. | A216 | Why is `(sqrt(3))^2 - 3` not exactly 0? | review | L28 p.113 |
| A219 | Digits shown are not digits stored | `format long` changes how many digits are displayed, not how many MATLAB calculates with. | A224 A216 | Does `format long` make a calculation more accurate? | review | L1 p.3 |
| A220 | Numerical versus symbolic | Numerical computation works with floating-point approximations; symbolic computation works with exact formulas. | A216 | Which kind of computation keeps `pi` exact? | review | L7 p.25 |

## MATLAB commands — session, files and messages

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A221 | `help` | `help plot` prints MATLAB's description of the command `plot`. | A140 | How do you find out what `loglog` does? | review | L1 p.4 |
| A222 | `help` on your own program | `help mygraphs` prints the first block of comments in `mygraphs.m`. | A221 A187 | What does `help` print for a program you wrote? | review | L2 p.9 |
| A223 | `format compact` | Makes MATLAB put fewer blank lines in its output. | A140 | Which command removes the extra blank lines from the output? | review | L1 p.3 |
| A224 | `format long` | Makes MATLAB display more digits of each number. | A140 | Which command shows more digits? | review | L1 p.3 |
| A225 | `ans` | A result that was not assigned to a name is stored in `ans`, and the next unassigned result overwrites it. | A166 | After `myfunc(3)` with no `=`, where is the result? | review | L2 p.7 |
| A226 | Ctrl-c | Pressing Ctrl-c stops a program that is stuck. | A202 | How do you stop a program that will not finish? | review | L4 p.16 |
| A227 | `clear` | Removes all variables from the workspace. | A180 A140 | Which command empties the workspace? | review | L28 p.113 |
| A228 | `clear` with names | `clear` followed by variable names removes only those variables. | A227 | How do you remove only the variable `x`? | review | Glossary p.177 |
| A229 | `save` | `save A_equil_truss A` writes the variable `A` to a file named `A_equil_truss`. | A140 A166 | Which command stores a variable in a file? | review | L9 p.44 |
| A230 | `load` | Loads variables from a file back into the workspace. | A229 | Which command brings saved variables back? | review | Glossary p.177 |
| A231 | `cd` | Changes the working directory. | A179 | Which command changes the folder MATLAB works in? | review | Glossary p.177 |
| A232 | `dir` | Lists the contents of the working directory; `ls` does the same. | A179 | Which command lists the files in the working directory? | review | Glossary p.177 |
| A233 | `diary` | Writes a transcript of the MATLAB session to a file. | A164 | Which command records a session in a file? | review | Glossary p.177 |
| A234 | `disp` | `disp('text')` prints the text in the command window. | A138 A185 | Print the words “done” from a program. | review | L7 p.32 |
| A235 | `warning` | `warning('text')` prints a warning message, and the program keeps running. | A138 | Does `warning` stop the program? | review | L4 p.15 |
| A236 | `error` | `error('text')` prints the message and ends the program. | A138 | Which command stops a program with a message? | review | L5 p.19 |

## MATLAB commands — constants and elementary functions

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A237 | `pi` | The built-in constant π = 3.14159…. | — | Type 2π. | review | L1 p.3 |
| A238 | `eps` | Machine epsilon, 2⁻⁵² or about 2.2 × 10⁻¹⁶: the gap between 1 and the next larger number the machine can store. | A216 | About how big is `eps`? | review | L28 p.110 |
| A239 | `i` | The built-in constant √−1. | A021 | Which built-in name stands for √−1? | review | Glossary p.174 |
| A240 | `Inf` | Stands for ∞. | — | What does `Inf` stand for? | review | Glossary p.174 |
| A241 | `NaN` | “Not a number”: it marks an invalid operation such as 0/0. | — | What does MATLAB give for 0/0? | review | Glossary p.174 |
| A242 | `abs` | `abs(x)` is the absolute value of x. | A139 | Type \|f(x)\|. | review | L4 p.15 |
| A243 | `sqrt` | `sqrt(x)` is the square root of x. | A139 | Type √3. | review | L7 p.32 |
| A244 | `exp` | `exp(x)` is eˣ. | A139 | Type e⁰. | review | L1 p.4 |
| A245 | `log` | `log(x)` is the natural logarithm ln x. | A139 | Which logarithm is `log`? | review | L1 p.4 |
| A246 | `log10` | `log10(x)` is the logarithm with base 10. | A245 | Type the base-10 logarithm of x. | review | L1 p.4 |
| A247 | `sin` | `sin(x)` is the sine of x. | A139 | Type sin π. | review | L1 p.4 |
| A248 | `cos` | `cos(x)` is the cosine of x. | A139 | Type the cosine of t. | review | L1 p.4 |
| A249 | `tan` | `tan(x)` is the tangent of x. | A139 | Type the tangent of x. | review | L1 p.4 |
| A250 | Angles are in radians | The trigonometric functions read their input in radians: `sin(pi)` is the sine of π radians. | A247 A237 | Which angle unit does `sin` expect? | review | L1 p.4 |
| A251 | `asin` | `asin(x)` is the inverse sine, arcsin x. | A247 | Type arcsin x. | review | L1 p.4 |
| A252 | `acos` | `acos(x)` is the inverse cosine, arccos x. | A248 | Type arccos x. | review | L1 p.4 |
| A253 | `atan` | `atan(x)` is the inverse tangent, arctan x. | A249 | Type arctan x. | review | L1 p.4 |
| A254 | `sinh` | `sinh(x)` is the hyperbolic sine. | A139 | Type the hyperbolic sine of x. | review | L1 p.4 |
| A255 | `cosh` | `cosh(x)` is the hyperbolic cosine. | A139 | Type the hyperbolic cosine of x. | review | L1 p.4 |
| A256 | `tanh` | `tanh(x)` is the hyperbolic tangent. | A139 | Type the hyperbolic tangent of x. | review | Glossary p.175 |
| A257 | `sec` | `sec(x)` is the secant of x. | A139 | Type the secant of x. | review | Glossary p.175 |
| A258 | `cot` | `cot(x)` is the cotangent of x. | A139 | Type the cotangent of x. | review | Glossary p.175 |
| A259 | `rem` | `rem(n,2)` is the remainder when n is divided by 2, which is 0 exactly when n is even. | A139 | How does the book test whether `n` is even? | review | L22 p.90 |

## MATLAB commands — vectors and their sizes

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A260 | `linspace` | `linspace(a,b,n)` is the row vector of n equally spaced numbers from a to b, both ends included. | A139 A073 | Type 11 equally spaced points from 0 to 1. | review | L1 p.2 |
| A261 | `length` | `length(x)` is the number of entries of the vector `x`. | A139 A073 | How do you get the number of entries of `x`? | review | L21 p.84 |
| A262 | `size` | `size(C)` gives the number of rows and the number of columns of `C`, in that order. | A139 A004 | What does `size` return for a 3 × 5 matrix? | review | L8 p.39 |
| A263 | `size` with a second input | `size(A,1)` is the number of rows of `A`. | A262 | What is `size(A,1)` for a 3 × 5 matrix? | review | L5 p.20 |
| A264 | `size` with two outputs | `[m n] = size(A)` stores the row count in `m` and the column count in `n`. | A262 A152 | Store the row and column counts of `A` in `m` and `n`. | review | L17 p.69 |
| A265 | Same shape as another array | `randn(size(x))` makes a random array with the same shape as `x`. | A262 A323 | Make a random array shaped like `v`. | review | L20 p.80 |
| A266 | `sum` of a vector | `sum(v)` adds up the entries of the vector `v`. | A139 | Add up the entries of `v`. | review | L21 p.87 |
| A267 | `sum` of a matrix | `sum(C)` gives a row vector holding the sum of each column of `C`. | A266 | What shape is `sum(C)` for a 5 × 5 matrix? | review | L8 p.39 |
| A268 | `max` of a vector | `max(x)` is the largest entry of the vector `x`. | A139 | Get the largest entry of `x`. | review | L16 p.64 |
| A269 | `max` of a matrix | `max(C)` gives a row vector holding the largest entry of each column of `C`. | A268 | Of what does `max(C)` take the largest: each row or each column? | review | L8 p.39 |
| A270 | `min` of a vector | `min(x)` is the smallest entry of the vector `x`. | A139 | Get the smallest entry of `x`. | review | L16 p.67 |
| A271 | `min` of a matrix | `min(C)` gives a row vector holding the smallest entry of each column of `C`. | A270 | What shape is `min(C)` for a 5 × 5 matrix? | review | L8 p.39 |
| A272 | `mean` | `mean(C)` gives a row vector holding the average of each column of `C`. | A267 | Of what does `mean(C)` take the average: each row or each column? | review | L8 p.39 |
| A273 | `flipud` | `flipud(Eqr)` reverses the order of the rows, so the column vector `Eqr` is turned upside down. | A139 | Which command reverses a column vector? | review | L17 p.69 |

## MATLAB commands — plotting

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A274 | `plot` | `plot(x,y)` draws the points (x(k), y(k)) and joins them with straight lines. | A139 A073 | Plot the data vectors `t` and `v`. | review | L1 p.3 |
| A275 | Style string in `plot` | A third input in quotes sets how the data is drawn: `plot(x,y,'*')`. | A274 A138 | Where does the style go in a `plot` call? | review | L1 p.3 |
| A276 | A marker alone draws no lines | When the style string holds only a marker, the points are drawn as symbols and are not joined. | A275 | What does `plot(x,y,'o')` leave out compared with `plot(x,y)`? | review | L1 p.3 |
| A277 | Marker `*` | `'*'` marks each data point with an asterisk. | A275 | Plot `x`, `y` as asterisks. | review | L1 p.3 |
| A278 | Marker `o` | `'o'` marks each data point with a small circle. | A275 | Plot `x`, `y` as circles. | review | L1 p.3 |
| A279 | Marker `.` | `'.'` marks each data point with a dot. | A275 | Plot `x`, `y` as dots. | review | L1 p.3 |
| A280 | Marker `+` | `'+'` marks each data point with a plus sign. | A275 | Which character gives plus-sign markers? | review | L2 p.9 |
| A281 | Marker `x` | `'x'` marks each data point with a cross. | A275 | Which character gives cross markers? | review | L2 p.9 |
| A282 | Marker `d` | `'d'` marks each data point with a diamond. | A275 | Which character gives diamond markers? | review | L33 p.136 |
| A283 | Line style `-` | `'-'` joins the points with a solid line. | A275 | Which character asks for a solid line? | review | L2 p.9 |
| A284 | Line style `--` | `'--'` joins the points with a dashed line. | A283 | Which characters ask for a dashed line? | review | L2 p.9 |
| A285 | Marker and line together | `'o-'` draws both the circles and a solid line through them. | A278 A283 | What does the style `'+-'` draw? | review | L2 p.9 |
| A286 | Colour by name | A colour word in quotes sets the colour: `'black'`, `'blue'`, `'green'`, `'red'`. | A275 | Plot `x`, `y` in red. | review | L2 p.7 |
| A287 | Colour by letter | One letter also names a colour: `'r'` red, `'b'` blue, `'k'` black. | A286 | Which letter means black? | review | L27 p.106 |
| A288 | Colour with marker or line | The colour letter goes in the same string as the marker and the line: `'b*'` is blue asterisks. | A287 A285 | What does the style `'ro-'` draw? | review | L27 p.106 |
| A289 | Several curves in one `plot` | Further x, y, style triples add curves to the same picture: `plot(x,x,'black',x,x2,'blue',x,x3,'green',x,x4,'red')` draws four. | A275 | Draw `y1` and `y2` against `x` with one `plot` call. | review | L2 p.7 |
| A290 | `hold on` | Keeps the current picture, so the next plotting command draws on top of it. | A274 A140 | How do you add arrows to a contour plot that is already drawn? | review | L24 p.96 |
| A291 | `hold off` | Ends `hold on`: the next plotting command replaces the picture again. | A290 | Which command undoes `hold on`? | review | L24 p.96 |
| A292 | `figure` | `figure()` opens a new figure window for the next plot. | A274 | How do you keep the old picture and draw the next one in a new window? | review | L24 p.96 |
| A293 | `axis` | Sets the limits of the plot's axes. The book's Exercise 23.2 asks you to zoom out with it and does not show the call; the usual form is `axis([xmin xmax ymin ymax])`. | A274 A073 | Which command changes the range a plot shows? | review | L23 p.95 |
| A294 | `loglog` | `loglog(x,y)` plots like `plot`, with logarithmic scales on both axes. | A274 A246 | Which command makes a log-log plot? | review | L8 p.40 |
| A295 | Basic Fitting tool | In a figure window, Tools then Basic Fitting draws fits, such as a spline or a polynomial of a chosen degree, through the plotted data. | A274 | Where in the figure window are the fitting options? | review | L19 p.76 |
| A296 | Axes Properties | In a figure window, Edit then Axes Properties changes the range shown on each axis. | A274 | Which menu changes the upper limit of the x-axis? | review | L19 p.77 |
| A297 | `fplot` | `fplot(f)` plots the symbolic expression `f`. | A344 | Plot the symbolic expression `f`. | review | L7 p.26 |
| A298 | `fplot` with a range | `fplot(g,[-10,10])` plots `g` for x from −10 to 10. | A297 A073 | Plot `g` for x between −2 and 2. | review | L7 p.26 |
| A299 | `ezsurf` | `ezsurf(k)` draws the surface of a symbolic expression in two variables. | A344 | Which command draws a symbolic k(x,y) as a surface? | review | L7 p.27 |
| A300 | `meshgrid` | `[X Y] = meshgrid(a:h:b,c:k:d)` makes two matrices that hold the x value and the y value of every point of the grid. | A082 A152 | What do the matrices `X` and `Y` from `meshgrid` hold? | review | L23 p.93 |
| A301 | `meshgrid` with one input | `[x1,x2] = meshgrid(-2:0.2:2)` uses the same values in both directions. | A300 | What grid does `meshgrid(0:1)` cover? | review | L24 p.96 |
| A302 | Function values on a grid | `Z = f(X,Y)` evaluates `f` at every grid point and gives a matrix the same shape as `X`. | A300 A143 A145 | What shape is `Z = f(X,Y)`? | review | L23 p.93 |
| A303 | `mesh` | `mesh(X,Y,Z)` draws the surface as a wire mesh. | A302 | Draw `Z` over the grid `X`, `Y` as a mesh. | review | L23 p.93 |
| A304 | `surf` | `surf(X,Y,Z)` draws the surface with its patches filled in. | A302 | Which command draws a solid surface instead of a mesh? | review | L23 p.93 |
| A305 | `contour` | `contour(X,Y,Z,10)` draws 10 level curves of the surface. | A302 | Draw 11 level curves of `Z`. | review | L23 p.94 |
| A306 | `quiver` | `quiver(x1,x2,dz_dx1,dz_dx2)` draws at each point (x1,x2) an arrow whose two components are the last two inputs: a vector field. | A300 | Which command plots a vector field? | review | L24 p.96 |
| A307 | `delaunay` | `T = delaunay(x,y)` joins the points (x,y) into triangles. | A139 | Which command makes a triangulation from points? | review | L23 p.94 |
| A308 | Triangle list | Each row of `T` holds three position numbers: the three points that are the corners of one triangle. | A307 A099 | What do the three numbers in row i of `T` stand for? | review | L23 p.95 |
| A309 | `trimesh` in the plane | `trimesh(T,x,y)` draws the triangles of the triangulation. | A308 | Draw the triangulation `T` of the points `x`, `y`. | review | L23 p.94 |
| A310 | `trimesh` with heights | `trimesh(T,x,y,z1)` draws the triangles as a mesh surface with height `z1` at each point. | A309 | What does the fourth input of `trimesh` add? | review | L23 p.95 |
| A311 | `trisurf` | `trisurf(T,x,y,z)` draws that surface with the triangles filled in. | A310 | Which command draws a solid surface over a triangulation? | review | L23 p.95 |
| A312 | `contourf` | Filled contour plot. | A305 | Which command fills the regions between level curves? | review | Glossary p.176 |
| A313 | `ezcontour` | Easy contour plot. | A305 | Which glossary command is the “easy” contour plot? | review | Glossary p.176 |
| A314 | `ezmesh` | Easy mesh surface plot. | A303 | Which glossary command is the “easy” mesh plot? | review | Glossary p.176 |
| A315 | `ezplot` | Easy plot for symbolic functions. | A344 | Which glossary command is the “easy” plot for symbolic functions? | review | Glossary p.176 |
| A316 | `plot3` | Plots curves in 3-D. | A274 | Which command plots a curve in three dimensions? | review | Glossary p.176 |
| A317 | `polar` | Plots in polar coordinates. | A274 | Which command plots in polar coordinates? | review | Glossary p.176 |
| A318 | `semilogy` | Semilog plot: the vertical axis has a logarithmic scale. | A294 | Which axis is logarithmic in `semilogy`? | review | Glossary p.176 |

## MATLAB commands — matrices and linear algebra

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A319 | `eye` | `eye(n)` is the n × n identity matrix. | A051 A139 | Type the 3 × 3 identity matrix. | review | L8 p.38 |
| A320 | `ones` | `ones(m,n)` is the m × n matrix whose entries are all 1. | A139 A004 | Make a column of four 1s. | review | L8 p.38 |
| A321 | `zeros` | `zeros(m,n)` is the m × n matrix whose entries are all 0. | A139 A004 | Make a 10 × 10 matrix of zeros. | review | L8 p.39 |
| A322 | `rand` | `rand(m,n)` is an m × n matrix of random numbers spread uniformly between 0 and 1. | A139 A004 | Between which two numbers do the entries of `rand` lie? | review | L8 p.39 |
| A323 | `randn` | `randn(m,n)` is an m × n matrix of random numbers drawn from the normal distribution. | A322 | How do the entries of `randn` differ from those of `rand`? | review | L8 p.38 |
| A324 | `hilb` | `hilb(n)` is the n × n Hilbert matrix, whose entry in row i, column j is 1/(i+j−1). | A139 | What is the entry in row 2, column 2 of `hilb(2)`? | review | L8 p.39 |
| A325 | `pascal` | `pascal(n)` is the n × n Pascal matrix, built from Pascal's triangle. | A139 | Which command makes a matrix from Pascal's triangle? | review | L8 p.39 |
| A326 | `inv` | `inv(C)` is the inverse of the square matrix `C`. | A053 A139 | Type the inverse of `C`. | review | L8 p.38 |
| A327 | `inv` when there is no inverse | Not every square matrix has an inverse: after `D = ones(5,5)`, `inv(D)` cannot give one. | A326 A054 | Why can `inv(D)` not work for `D = ones(5,5)`? | review | L8 p.38 |
| A328 | Solve with `\`, not with `inv` | `inv(A)*b` came out less accurate than `A\b`; the book keeps the inverse for theory and computes with `\`. | A326 A119 A215 | Which is the better way to solve A x = b: `inv(A)*b` or `A\b`? | review | L9 p.44 |
| A329 | `det` | `det(C)` is the determinant of the square matrix `C`. | A008 A139 | Type the determinant of `C`. | review | L8 p.39 |
| A330 | `norm` of a vector | `norm(x)` is the geometric length of the vector `x`, not its number of entries. | A139 | What is `norm([3 4])`? | review | L16 p.64 |
| A331 | `norm` of a matrix | `norm(A)` measures the size of the matrix `A`; it is not the square root of the sum of its squared entries. | A330 | What is `norm(eye(100))`? | review | L8 p.39 |
| A332 | `diag` of a matrix | `diag(C)` is the column vector of the entries on the main diagonal of `C`. | A009 A139 | Get the diagonal entries of `C`. | review | L8 p.39 |
| A333 | `diag` of a vector | `diag(u)` is the square matrix with the vector `u` on its main diagonal and 0 everywhere else. | A332 | What does `diag([1 2 3])` produce? | review | L36 p.148 |
| A334 | `diag` with an offset | `diag(v,1)` puts `v` on the diagonal just above the main one, and `diag(v,-1)` on the one just below. | A333 | On which diagonal does `diag(v,-1)` put `v`? | review | L36 p.148 |
| A335 | `cond` | `cond(A)` is the condition number of `A`: how much a small error in the input can be magnified in the output. | A139 | Which command gives the condition number of `H`? | review | L11 p.50 |
| A336 | `lu` | `[L U P] = lu(A)` factors `A` into a lower-triangular `L`, an upper-triangular `U` and a permutation matrix `P` with P A = L U. | A152 A017 | Which three matrices does `lu` return? | review | L12 p.53 |
| A337 | `qr` | `[Q R] = qr(A)` factors `A` into an orthogonal `Q` and an upper-triangular `R` with A = Q R. | A152 A056 | Which two matrices does `qr` return? | review | L17 p.68 |
| A338 | `eig` with one output | `e = eig(A)` is the column vector of the eigenvalues of `A`. | A065 A139 | Get the eigenvalues of `A` as a vector. | review | L16 p.65 |
| A339 | `eig` with two outputs | `[v e] = eig(A)` gives a matrix `v` whose columns are eigenvectors and a diagonal matrix `e` with the eigenvalues on its diagonal. | A338 A152 A064 | Where are the eigenvalues in the second output of `eig`? | review | L14 p.59 |
| A340 | `hess` | `hess(A)` is the Hessenberg form of `A`, a matrix with the same eigenvalues as `A`. | A139 A065 | Which command does `myqrmethod` apply to `A` before it starts its loop? | review | L17 p.69 |
| A341 | `svd` | `[U S V] = svd(C)` computes the singular value decomposition of `C`. | A152 | Which command computes the singular value decomposition? | review | Glossary p.178 |

## MATLAB commands — symbolic computation

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A342 | `syms` | `syms x y` declares `x` and `y` to be symbolic variables. | A140 A220 | Declare `t` as a symbolic variable. | review | L7 p.25 |
| A343 | `sym` of a number | `sym(1)` turns the number 1 into an exact symbolic value. | A342 | How do you make the number 2 symbolic? | review | L11 p.51 |
| A344 | Symbolic expression | With `x` symbolic, `f = cos(x) + 3*x^2` stores the formula itself, not a number. | A342 A105 | After `syms x`, what does `f = x^2` store? | review | L7 p.25 |
| A345 | `subs` | `subs(f,pi)` replaces the variable in `f` by π. | A344 | Evaluate the symbolic `f` at 2. | review | L7 p.25 |
| A346 | `subs` for chosen variables | `subs(k,[x,y],[0,1])` puts 0 for `x` and 1 for `y`. | A345 A073 | Put 2 for `x` and 3 for `y` in `k`. | review | L7 p.27 |
| A347 | `subs` with a vector of values | `subs(polyex,X)` evaluates the expression at every entry of the numeric vector `X`. | A345 | How do you get values of a symbolic expression to plot? | review | L7 p.27 |
| A348 | `compose` | `compose(g,f)` is the composition g(f(x)). | A344 A042 | In `compose(g,f)`, which function is applied first? | review | L7 p.25 |
| A349 | `diff` | `diff(f)` is the derivative of the symbolic expression `f`. | A344 | Differentiate the symbolic `f`. | review | L7 p.25 |
| A350 | `diff` with a variable | `diff(k,x)` differentiates with respect to `x`, treating the other variables as constants. | A349 | Take the partial derivative of `k` with respect to `y`. | review | L7 p.27 |
| A351 | `int` | `int(f)` is an antiderivative of the symbolic expression `f`. | A344 | Find an antiderivative of the symbolic `f`. | review | L7 p.25 |
| A352 | `int` with limits | `int(f,0,2*pi)` is the definite integral of `f` from 0 to 2π. | A351 | Integrate the symbolic `h` from 0 to 1. | review | L7 p.26 |
| A353 | `double` | `double(ans)` changes a symbolic answer into a numerical one. | A344 A217 A225 | Which command turns a symbolic answer into a decimal number? | review | L7 p.26 |
| A354 | `expand` | `expand(poly)` multiplies out the expression. | A344 | Multiply out (x − 3)⁵ symbolically. | review | L7 p.27 |
| A355 | `simplify` | `simplify(polyex)` rewrites the expression in a simpler form; the book's review and glossary print the older name `simple`. | A344 | Which command simplifies a symbolic expression? | review | L7 p.27 |
| A356 | `solve` | `solve(f)` finds the values of the variable for which the expression `f` equals 0. | A344 | Find the roots of the symbolic `f`. | review | L7 p.27 |
| A357 | `pretty` | `pretty(x)` displays a symbolic expression laid out more like written mathematics. | A344 | Which command displays a symbolic expression in a nicer layout? | review | L11 p.51 |
| A358 | `collect` | Collects the powers of a chosen variable in a symbolic expression. | A344 | Which command gathers the powers of x? | review | Glossary p.175 |
| A359 | `dsolve` | Symbolic solver for ordinary differential equations. | A344 | Which command solves an ODE symbolically? | review | Glossary p.175 |
| A360 | `factor` | Factors a polynomial. | A354 | Which command undoes `expand` on a polynomial? | review | Glossary p.175 |
| A361 | `limit` | Finds the two-sided limit, if it exists. | A344 | Which command finds a limit symbolically? | review | Glossary p.176 |
| A362 | `symsum` | Performs a symbolic summation, possibly with infinitely many terms. | A344 | Which command sums a series symbolically? | review | Glossary p.176 |
| A363 | `taylor` | Gives the Taylor polynomial of a given order at a given point. | A344 | Which command gives a Taylor polynomial? | review | Glossary p.176 |

## MATLAB commands — numerical solvers

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A364 | `fsolve` | `x = fsolve(f,x)` looks for a solution of f(x) = 0 for the vector function `f`, starting from the guess already stored in `x` (the book first sets `x = [.5;.5]`). | A144 | Which built-in command solves a system of nonlinear equations? | review | L13 p.58 |
| A365 | `integral` | `integral(f,a,b)` computes the definite integral of the function `f` from a to b numerically. | A141 A145 | Integrate `f` from 0 to 1 numerically. | review | L22 p.91 |
| A366 | `integral2` | `integral2(f,a,b,c,d)` computes the double integral of f(x,y) over a ≤ x ≤ b and c ≤ y ≤ d. | A365 A143 | In `integral2(f,0,1,0,2)`, which numbers are the limits for y? | review | L25 p.101 |
| A367 | `ode45` | `[T Y] = ode45(dy,[0 20],[1;-1.5])` solves y′ = dy(t,y) for t from 0 to 20, starting from the given initial vector. | A143 A144 A152 | What are the three inputs of `ode45`? | review | L29 p.124 |
| A368 | The function given to `ode45` | It takes `(t,y)` in that order and returns the column vector y′; `t` is listed even when the formula does not use it. | A367 | In `dy = @(t,y) [y(2); -y(1)]`, why is `t` listed? | review | L29 p.124 |
| A369 | What `ode45` returns | `T` is the column of times and `Y` has one row for each of those times and one column for each component of y. | A367 A098 | How do you get the first component of the solution at all times? | review | L29 p.124 |
| A370 | `fzero` | Tries to find a zero of a function near a starting point or on a given interval. | A141 | Which glossary command finds a zero of one function? | review | Glossary p.175 |
| A371 | `inline` | Defines a function in the command window; the lectures use `@` for this. | A141 | Which glossary command is the other way to define a function in the command window? | review | Glossary p.175 |
| A372 | `ode113` | Numerical multiple-step ODE solver. | A367 | Which glossary command is a multiple-step ODE solver? | review | Glossary p.175 |
| A373 | `quad` | Numerical integration by an adaptive Simpson's rule; the lectures use `integral`. | A365 | Which glossary command integrates by adaptive Simpson's rule? | review | Glossary p.175 |
| A374 | `dblquad` | Double integration; the lectures use `integral2`. | A366 | Which glossary command does double integration? | review | Glossary p.175 |
| A375 | `triplequad` | Triple integration. | A374 | Which glossary command does triple integration? | review | Glossary p.175 |

## From your practice files — not in the book

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A376 | `clc` | Clears the text in the command window; the variables stay. | A164 | Which command wipes the command window without touching the variables? | review | Practice/Exercises2.m; Chasnov PDF p.15 |
| A377 | `close all` | Closes every open figure window. | A292 A140 | Which command closes all figure windows? | review | Practice/Exercises2.m; Chasnov PDF p.15 |
| A378 | Function inside a script file | A script file may define a function after its own lines; such a function must be closed with its own `end`. | A177 A148 A155 | In `exercises3.m`, which `end` is still missing? | review | Practice/exercises3.m; Chasnov PDF p.15 |
| A379 | Line continuation `...` | Three dots at the end of a line tell MATLAB that the statement continues on the next line. | — | How do you break one long statement over two lines? | review | Practice/Exercises1.m; Chasnov PDF p.154 |
| A380 | F5 runs the file | In the editor, F5 runs the whole file. | A177 | Which key runs the whole file from the editor? | review | Practice/Exercises2.m |
| A381 | Ctrl+Enter runs a section | In the editor, Ctrl+Enter runs only the current section; a line that starts with `%%` begins a new section. | A137 | Which keys run only the current section? | review | Practice/Exercises2.m |

## Vocabulary provenance

- Conjugation: Latin conjugare, to join or yoke together; etymology does not define the modern mathematical operation.
- Transposition: exchange of positions; in a matrix, exchange row and column indices.
- Involution: Latin involutio, a rolling up or enfolding; mathematically a self-inverse map.
- Orthogonal: Greek orthos (straight/right) + gonia (angle); orthogonal vectors have zero inner product.
- Eigen: German eigen, own or characteristic; in linear algebra a direction preserved up to scalar multiplication.

## Observed confusions to retest

- A014 and A015: inner versus outer dimensions.
- A026, A032, A033, A035, A037: conjugation versus negation versus transposition.
- A053, A055, A056, A057: inverse versus transpose; AAᵀ = I is not universal.
- A039, A040: apostrophe and operation scope in a*b'.
- A044 and A045: self-inverse versus merely invertible.

Resume: Exercise 1.1(c) after independent transpose check. Upcoming parts d–h not yet assessed.
