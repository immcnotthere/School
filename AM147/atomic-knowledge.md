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
| A382 | Implicit expansion | With compatible shapes, an element-wise operator repeats a size-1 array along its size-1 dimension before combining. | A013 | What shape is [1;2;3] .* [1 2]? | review |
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
| A078 | Minus sign inside brackets | In `A = [1 3 -2 5; -1 -1 5 4; 0 1 -9 0]` the `-2` is its own entry, because the minus touches the 2 and has a space before it. | A073 | How many entries does `[1 -2]` have? | review | L8 p.36 |
| A079 | Decimal without the zero | `.1` is the number 0.1: the zero before the point may be left out. | — | What number is `.25`? | review | L1 p.2 |
| A080 | Power-of-ten notation | `1e-10` is 1 × 10⁻¹⁰: the integer after `e` is the power of ten. | — | Type 2.5 × 10⁻³ using `e`. | review | L11 p.50 |
| A081 | Colon range `a:b` | `a:b` is the row vector a, a+1, a+2, … that stops at b: `2:4` is 2, 3, 4. | A073 | Which numbers are in `2:4`? | review | L1 p.2 |
| A082 | Colon range with a step `a:h:b` | `a:h:b` starts at a and adds h each time without going past b: `-1:.1:1`. | A081 | Type the numbers from 0 to 2 in steps of 0.5. | review | L1 p.2 |
| A083 | Arithmetic comes before the colon | `1:n-1` runs from 1 to n−1, because `+` and `-` are worked out before `:`; the book also writes it `1:(n-1)`. | A081 | Is `1:n-1` the same as `(1:n)-1`? | review | L21 p.84 |
| A084 | Empty array `[]` | `a = []` makes an array with no entries. | A073 | How do you make an array that holds nothing yet? | review | L5 p.20 |
| A085 | Append to a row vector | `a = [a x(i)]` rebuilds `a` as its old entries followed by `x(i)`. | A073 A167 | Add the number `x` to the end of the row vector `a`. | review | L5 p.20 |
| A086 | Add a row underneath | `Y = [Y; y']` rebuilds `Y` with the row `y'` added at the bottom. | A075 A085 | Add the row `r` under the matrix `Y`. | review | L30 p.127 |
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
| A095 | Set a slice to a vector | `u(2:n) = v` copies `v` into entries 2 to n. | A092 A091 | In `u(2:5) = v`, how many entries must `v` have? | review | L34 p.139 |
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
| A163 | Symbolic function `f(x) = ...` | After `syms x`, the statement `f(x) = x^2` defines a symbolic function that can be called as `f(2)`. | A342 A344 | After `syms x` and `f = x^2`, what must you use instead of `f(2)`? | review | L7 p.28 |

## Programming concepts

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A164 | Command window | The window where a command is typed and runs as soon as Enter is pressed. | — | Where do you type a command to run it at once? | review | L1 p.2 |
| A165 | Prompt | The mark `>>` shows where to type and is never typed itself; the book prints it as ≫. | A164 | Do you type the `>>`? | review | L1 p.2 |
| A166 | Variable | A name that holds a value until something else is assigned to it. | A105 | What does `x` hold after `x = 5` and then `x = 7`? | review | L1 p.3 |
| A167 | Updating a variable | `S = S + i` reads the old value of `S`, adds `i`, and stores the sum back in `S`. | A166 A105 | If `S` is 10 and `i` is 4, what is `S` after `S = S + i`? | review | L3 p.11 |
| A168 | The basic object is a matrix | MATLAB's basic objects are matrices, that is arrays of numbers. | A004 | As a matrix, what shape is a row vector with 5 entries? | review | L1 p.2 |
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
| A225 | `ans` | A result that was not assigned to a name is stored in `ans`. | A166 | After `myfunc(3)` with no `=`, where is the result? | review | L2 p.7 |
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
| A238 | `eps` | Machine epsilon: the gap between 1 and the next larger number the machine can store. | A216 | About how big is `eps`? | review | L28 p.110 |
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
| A331 | `norm` of a matrix | `norm(A)` is the norm of the matrix `A`, one number that measures its size. | A330 | What is `norm(eye(100))`? | review | L8 p.39 |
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
| A368 | The function given to `ode45` | The function given to `ode45` takes `(t,y)` in that order and returns the column vector y′. | A367 | In `dy = @(t,y) [y(2); -y(1)]`, why is `t` listed? | review | L29 p.124 |
| A369 | What `ode45` returns | In `[T Y] = ode45(…)`, `T` is the column of times at which the solution was computed. | A367 A098 | How do you get the first component of the solution at all times? | review | L29 p.124 |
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
| A378 | Function inside a script file | A script file may define a function after its own lines. | A177 A148 A155 | In `exercises3.m`, which `end` is still missing? | review | Practice/exercises3.m; Chasnov PDF p.15 |
| A379 | Line continuation `...` | Three dots at the end of a line tell MATLAB that the statement continues on the next line. | — | How do you break one long statement over two lines? | review | Practice/Exercises1.m; Chasnov PDF p.154 |
| A380 | F5 runs the file | In the editor, F5 runs the whole file. | A177 | Which key runs the whole file from the editor? | review | Practice/Exercises2.m |
| A381 | Ctrl+Enter runs a section | In the editor, Ctrl+Enter runs only the current section. | A137 | Which keys run only the current section? | review | Practice/Exercises2.m |

## Second facts taken out of older rows

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A388 | Minus with a space on both sides | Inside brackets, a minus with a space on both sides subtracts: `[3 - 2]` is the single number 1. | A078 | How many entries does `[3 - 2]` have? | review | L8 p.29 |
| A389 | An added row must fit | A row added under `Y` needs as many columns as `Y` has. | A086 A004 | What must match before `Y = [Y; r]` works? | review | L30 p.111 |
| A390 | A filled slice must fit | In `u(2:n) = v`, `v` must have exactly as many entries as the slice picks, here n−1. | A095 A092 | How many entries must `v` have in `u(2:n) = v`? | review | L36 p.133 |
| A391 | `ans` is overwritten | The next result without a name replaces what was in `ans`. | A225 | After two unnamed results in a row, which one is in `ans`? | review | L2 p.8 |
| A392 | The matrix norm is not the root of the squares | For a matrix, `norm(A)` is not the square root of the sum of its squared entries. | A331 | Why can you not get `norm(A)` by squaring and adding the entries? | review | L8 p.31 |
| A393 | Layout of `Y` from `ode45` | `Y` has one row for each time in `T` and one column for each component of y. | A369 | In `[T Y] = ode45(…)`, what does column 2 of `Y` hold? | review | L30 p.111 |
| A394 | `t` is listed even when unused | The function given to `ode45` must list `t` as an input, also when its formula does not contain t. | A368 | Why does `dy = @(t,y) …` list `t` when the formula has no t? | review | L30 p.111 |
| A395 | A function in a script needs its own `end` | A function defined inside a script file must be closed with its own `end`. | A378 A155 | What closes a function that is written inside a script file? | review | Practice/exercises3.m; Chasnov PDF p.15 |
| A396 | `%%` begins a section | A line that starts with `%%` begins a new section of the file. | A137 | How do you mark the start of a section in a file? | review | Practice/Exercises2.m |
| A397 | Compatible shapes | Two shapes are compatible when in each dimension the two sizes are equal or one of them is 1. | A004 | Are the shapes 3 × 1 and 1 × 4 compatible? | review | ? |
| A398 | A vector is a thin matrix | A vector is a matrix with only one row or only one column. | A168 A002 A003 | In what sense is a vector a matrix? | review | L1 p.2 |
| A399 | A stored expression cannot be called | After `f = x^2` with `x` symbolic, `f(2)` does not give the value; use `subs(f,2)`. | A344 A345 A163 | `f = x^2` is symbolic. How do you get its value at 2? | review | L7 p.27 |
| A400 | Value of `eps` | `eps` is 2⁻⁵², about 2.2 × 10⁻¹⁶. | A238 A080 | About how large is `eps`? | review | L29 p.106 |

## Numerical methods: solving f(x) = 0

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A401 | Numerical methods | Doing mathematics by computer, with numbers in place of formulas. | — | What are numerical methods? | review | L1 p.4 |
| A402 | A function known only by its data | Often all that is known about y = f(x) is a finite set of measured points (xᵢ, yᵢ). | A007 | What do you know about f if you only have a table of measurements? | review | L1 p.4 |
| A403 | A computer holds finitely many values | A computer stores a finite amount of information, so a function is handled as a finite list of its values. | A402 | Why does a computer work with a list of values instead of the whole function? | review | L1 p.4 |
| A404 | Root of a function | A root of f is a number x* for which f(x*) = 0. | — | What does it mean that x* is a root of f? | review | L3 p.10 |
| A405 | Derivative | f′(x) is the slope of the graph of f at x. | — | What does f′(2) tell you about the graph of f? | review | L3 p.10 |
| A406 | A best value is a root problem | Where a smooth F is largest or smallest inside an interval, F′(x) = 0, so finding it means finding a root of F′. | A404 A405 | Which equation do you solve to maximise F? | review | L3 p.10 |
| A407 | Where f can come from | The f in f(x) = 0 may be a formula, the solution of a differential equation, an experiment or a simulation. | A404 | Name a source of f that gives no formula. | review | L3 p.10 |
| A408 | Starting guess | x₀, the first approximation of the root, chosen by you. | A404 | What is x₀? | review | L3 p.10 |
| A409 | Approximation after n steps | xₙ is the approximation of x* after n steps of a method. | A408 A191 | What does x₃ stand for? | review | L3 p.10 |
| A410 | Convergence of approximations | The approximations xₙ converge to x* when they come as close to x* as you like and stay that close. | A409 | What does "xₙ converges to x*" mean? | review | L3 p.10 |
| A411 | Linear approximation | Near x₀, f(x) ≈ f(x₀) + f′(x₀)(x − x₀): the graph is replaced by its tangent line at x₀. | A405 | Write the tangent-line approximation of f near x₀. | review | L3 p.10 |
| A412 | Newton's formula | xᵢ₊₁ = xᵢ − f(xᵢ)/f′(xᵢ). | A409 A405 | Write one step of Newton's method. | review | L3 p.10 |
| A413 | Where Newton's formula comes from | Set the linear approximation of f at xᵢ equal to 0 and solve for x; that x is xᵢ₊₁. | A412 A411 | Which line's zero does a Newton step compute? | review | L3 p.10 |
| A414 | Newton needs a close start | Newton's method converges to x* when f is well behaved near x* and x₀ is close enough to x*. | A412 A410 A408 | What must be true of x₀ for Newton's method to converge? | review | L3 p.10 |
| A415 | When Newton is fast | Newton's method converges rapidly when f′(x*) is neither 0 nor infinite and x₀ is close enough. | A414 | Which condition on f′(x*) makes Newton's method fast? | review | L3 p.12 |
| A416 | Newton with an infinite slope at the root | If f′(x*) is infinite, the steps can run away: for f(x) = x^(1/3) each step gives −2x. | A412 A404 | What does Newton's method do on x^(1/3)? | review | L3 p.12 |
| A417 | Newton with slope 0 at the root | If f′(x*) = 0, Newton's method still can converge, but slowly: for f(x) = x² each step only halves x. | A412 A404 | What does one Newton step do to x for f(x) = x²? | review | L3 p.12 |
| A418 | Newton from a poor start | If x₀ is too far for the linear approximation to be valid, the steps may come close later or may never approach x*. | A414 A411 | What can happen when x₀ is far from x*? | review | L3 p.12 |
| A419 | Run until the value stops changing | A simple way to stop: repeat until xₙ no longer changes. | A409 A205 | How can a program stop without knowing the root? | review | L4 p.14 |
| A420 | No change is no proof | That xₙ has stopped changing does not show that it is close to x*. | A419 | Does a value that stopped changing have to be the root? | review | L4 p.14 |
| A421 | Error at step n | eₙ = xₙ − x*. | A409 A404 | Write the error of xₙ. | review | L4 p.14 |
| A422 | The error is usually unknown | eₙ contains x*, which is the number being looked for, so it usually cannot be computed. | A421 | Why can a program not simply print the error? | review | L4 p.14 |
| A423 | Percentage error | The size of the error divided by the size of the true value, times 100. | A421 A242 | The true value is 4 and the approximation 5. What is the percentage error? | review | L5 p.21 |
| A424 | Newton doubles the digits | Near the root, each Newton step roughly doubles the number of correct significant digits. | A415 | After a step with 4 correct digits, about how many follow? | review | L4 p.14 |
| A425 | Residual | rₙ = f(xₙ), what is left when the approximation is put into the equation f(x) = 0. | A409 A404 | How do you compute the residual of xₙ? | review | L4 p.14 |
| A426 | What the residual measures | The residual tells how nearly the equation is satisfied; the error tells how far xₙ is from x*. | A425 A421 | Which can you compute without knowing x*: error or residual? | review | L4 p.14 |
| A427 | Size of the residual | \|rₙ\| = \|f(xₙ)\|, the residual without its sign. | A425 A242 | Why does a program test `abs(f(x))` and not `f(x)`? | review | L4 p.14 |
| A428 | A fixed number of steps is a guess | With n steps set in advance, too few miss the tolerance and too many do needless work. | A195 A200 | What goes wrong when you must choose n in advance? | review | L4 p.15 |
| A429 | Tolerance set too small | If the tolerance is smaller than the residual can ever get, a `while` loop that waits for it never ends. | A201 A202 A427 | Why does `tol = 10^(-100)` hang the program? | review | L4 p.15 |
| A430 | Sum of a geometric series | 1 + r + r² + … = 1/(1 − r) when \|r\| < 1. | A242 | What is 1 + ½ + ¼ + …? | review | L4 p.17 |
| A431 | Continuous function | A function whose graph has no jumps. | — | What does a continuous graph never do? | review | L5 p.18 |
| A432 | A sign change means a root | If f is continuous and f(a), f(b) have opposite signs, f has a root between a and b. | A431 A404 | f(1) = −4 and f(3) = 4, f continuous. What do you know? | review | L5 p.18 |
| A433 | Bisection: look at the middle | A bisection step evaluates f at the midpoint x = (a + b)/2. | A432 | Which point does bisection test next? | review | L5 p.18 |
| A434 | Bisection: which half to keep | Keep the half whose two ends have opposite signs: if f(a) and f(x) have the same sign, x becomes the new a; otherwise x becomes the new b. | A433 | f(a) < 0 and f(x) < 0. Which end moves to x? | review | L5 p.18 |
| A435 | Bisection always holds the root | After each bisection step the root is still inside the current interval [a, b]. | A434 A432 | Where is the root after ten bisection steps? | review | L5 p.18 |
| A436 | Largest possible bisection error | The midpoint x of [a, b] is less than (b − a)/2 away from the root. | A435 A421 | The current interval is [1, 1.5]. How wrong can the midpoint be? | review | L5 p.18 |
| A437 | Bisection halves the interval | Each bisection step divides the length of the interval by 2. | A434 | How long is [0, 1] after three bisection steps? | review | L5 p.19 |
| A438 | Bisection always works | Started on a sign change of a continuous f, bisection always closes in on a root. | A435 A437 | Can bisection fail once it has a sign change? | review | L5 p.19 |
| A439 | Starting points needed | Bisection starts from two points with a root between them; Newton's method starts from one point near the root. | A432 A408 | How many starting points does each method need? | review | L5 p.19 |
| A440 | Flow control | Letting a program do different things in different situations. | A198 | What is flow control? | review | L5 p.18 |
| A441 | Graph first | For an equation solved once, draw the graph and read off roughly where it crosses zero. | A404 A274 | How do you find a starting guess for a single equation? | review | L5 p.20 |
| A442 | Natural domain of a problem | The interval in which a solution makes physical sense. | — | What is the natural domain for the length of a beam? | review | L5 p.20 |
| A443 | Scan for sign changes | Check the sign of f at a fixed number of points in the interval; each change of sign between neighbours marks a root. | A432 A442 | How can a program find brackets without a graph? | review | L5 p.20 |
| A444 | Newton start from a bracket | When a root is known to lie in [a, b], take x₀ between a and b, for example the midpoint. | A408 A432 | You know the root is in [1, 2]. What can x₀ be? | review | L5 p.20 |
| A445 | Secant line | The straight line through two points of a graph. | — | How does a secant line differ from a tangent line? | review | L6 p.22 |
| A446 | Secant step | xᵢ₊₁ = xᵢ − yᵢ(xᵢ − xᵢ₋₁)/(yᵢ − yᵢ₋₁), with yᵢ = f(xᵢ). | A409 A445 | Write one step of the secant method. | review | L6 p.22 |
| A447 | Where the secant step comes from | Draw the line through the last two points of the graph, set y = 0 and solve for x. | A446 A445 | Which line's zero does a secant step compute? | review | L6 p.22 |
| A448 | Secant needs no derivative | The secant method uses only values of f, never f′. | A446 A405 | What does the secant method not ask you for? | review | L6 p.23 |
| A449 | Secant needs two starts | The secant method begins with two approximations x₀ and x₁, preferably both near the root. | A446 A408 | How many starting values does the secant method need? | review | L6 p.22 |
| A450 | Regula Falsi point | x = b − f(b)(b − a)/(f(b) − f(a)): where the line between the two ends of the bracket crosses zero. | A445 A432 | Which point does Regula Falsi test next? | review | L6 p.23 |
| A451 | Regula Falsi keeps the bracket | If f(x) has the sign of f(a), x becomes the new a; otherwise x becomes the new b. | A450 A434 | Which rule does Regula Falsi share with bisection? | review | L6 p.23 |
| A452 | A Regula Falsi bracket need not shrink to 0 | Usually only one end moves to the root, so b − a does not go to 0. | A451 | Why is b − a a bad stopping test for Regula Falsi? | review | L6 p.23 |
| A453 | Order of speed | From fastest to slowest: Newton, secant, Regula Falsi, bisection. | A415 A446 A450 A437 | Put the four methods in order of speed. | review | L6 p.24 |
| A454 | Secant can fail | From a poor starting pair the secant method, like Newton's, can fail to converge. | A449 A410 | What do Newton and secant have in common that bisection does not? | review | L6 p.24 |
| A455 | Regula Falsi always works | Because the root stays inside its interval, Regula Falsi always converges. | A451 A438 | Why can Regula Falsi not lose the root? | review | L6 p.24 |
| A456 | When f′ is out of reach | If f′ has no convenient formula, for example when f is defined only implicitly, Newton's method is inconvenient or impossible. | A412 A405 | When can you not use Newton's method? | review | L6 p.24 |
| A457 | f from experiment: use secant | When values of f come from an experiment or simulation, the secant method is usually the best choice. | A448 A407 A453 | Your f is a simulation. Which root finder do you pick? | review | L6 p.24 |

## Functions, programs and symbols

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A458 | Names inside a function are its own | The names used inside a function file need not match the names used where it is called. | A148 A182 | Must the caller's variable also be named `x`? | review | L2 p.6 |
| A459 | The file name is what is called | The command window finds a function by its file's name, whatever the names inside are. | A149 | Which name do you type to run a function file? | review | L2 p.6 |
| A460 | Printing is not returning | A value printed inside a function cannot be used afterwards unless it is an output. | A153 A185 A170 | `y` was printed inside the function. Why does `y^2` fail afterwards? | review | L2 p.8 |
| A461 | Store what a function returns | Give the result a name with `=` (`z = myfunc(2)`), then use or print that name. | A170 A105 | What is the best way to use a function's result? | review | L2 p.7 |
| A462 | Why programs carry comments | Comments tell other people, and you later, what the program does. | A137 | Who are comments for? | review | L2 p.8 |
| A463 | Fix it in the file | Correcting a mistake is easier in a saved program than in the command window. | A175 A164 | Why put a few routine commands into a script? | review | L2 p.8 |
| A464 | Symbolic Toolbox | Symbolic computation in MATLAB works only if the Symbolic Toolbox is installed. | A220 | Which add-on does `syms` need? | review | L7 p.25 |
| A465 | A product needs its `*` | MATLAB does not read `3x` as 3 times x; write `3*x`. | A109 | How do you type 3x²? | review | L7 p.25 |
| A466 | Antiderivative | F is an antiderivative of f when F′ = f. | A405 | What does it mean that F is an antiderivative of f? | review | L7 p.25 |
| A467 | Not every antiderivative has a formula | Some functions, such as e^(−y²), have no antiderivative made of elementary functions. | A466 | Name a function without an elementary antiderivative. | review | L7 p.26 |
| A468 | `int` that cannot be done | If MATLAB cannot evaluate a definite integral exactly, it hands the integral back unevaluated. | A352 A467 | What does `int` give when no exact value can be found? | review | L7 p.26 |
| A469 | Numbers without an antiderivative | A definite integral can be computed numerically even when no antiderivative can be written down. | A467 A220 | Can you integrate e^(−x²) from 0 to 1 without an antiderivative? | review | L7 p.26 |
| A470 | Too few plot points draw a false picture | A plot uses finitely many points, so a function that wiggles quickly can be drawn wrong. | A174 A297 | Why does the plot of cos(x⁵) show mistakes? | review | L7 p.26 |
| A471 | Function of two variables | k(x, y) gives one number for each pair (x, y). | — | What do you have to supply to evaluate k? | review | L7 p.27 |
| A472 | Partial derivative | The derivative with respect to one variable while the other variables are treated as constants. | A405 A471 | How do you differentiate xy² with respect to x? | review | L7 p.27 |
| A473 | Symbol for a partial derivative | ∂k/∂x is the partial derivative of k with respect to x. | A472 | Read ∂k/∂y aloud. | review | L7 p.27 |

## Linear systems

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A474 | Matrix times vector | Entry i of Av is the dot product of row i of A with v. | A016 A018 | How do you get the second entry of Av? | review | L8 p.36 |
| A475 | A vector means a column | Unless the text says otherwise, a vector v is a column vector. | A006 | When you read Av, what shape does v have? | review | L8 p.36 |
| A476 | Powers of a matrix need a square matrix | A·A and A³ exist only when A is square. | A113 A014 A008 | Why is `B^2` an error for a 3 × 4 matrix? | review | L8 p.37 |
| A477 | Solution by the inverse | If A is invertible, Ax = b has the solution x = A⁻¹b. | A053 A474 | Solve Ax = b on paper with A⁻¹. | review | L8 p.38 |
| A478 | Norm of a vector | ‖v‖ is the length of v: the square root of the sum of its squared entries. | A018 | What is the norm of (3, 4)? | review | L8 p.38 |
| A479 | Norm as a distance | ‖v‖ is how far v is from the zero vector. | A478 | What does ‖v‖ measure from? | review | L8 p.38 |
| A480 | Norm of a matrix | ‖A‖ is the largest value of ‖Av‖ over all unit vectors v. | A478 A059 A474 | Define ‖A‖. | review | L8 p.38 |
| A481 | A matrix norm is a stretch | ‖A‖ is the largest factor by which A stretches a unit vector. | A480 | ‖A‖ = 5. What can A do to a vector of length 1? | review | L8 p.38 |
| A482 | Norm inequality | ‖Av‖ ≤ ‖A‖ ‖v‖ for any vector v. | A480 | ‖A‖ = 5 and ‖v‖ = 2. How long can Av be? | review | L8 p.38 |
| A483 | Norm of the identity | ‖I‖ = 1. | A480 A051 | Why is the norm of I equal to 1? | review | L8 p.39 |
| A484 | Norm of the zero matrix | The zero matrix has norm 0. | A480 | Which matrix has norm 0? | review | L8 p.39 |
| A485 | Frobenius norm | The square root of the sum of the squares of all entries of a matrix. | A007 | Which norm do you get by squaring and adding all entries? | review | L8 p.39 |
| A486 | System of linear equations | Several equations in which each unknown appears only multiplied by a number, all to hold at once. | — | Is xy = 3 a linear equation? | review | L9 p.41 |
| A487 | A system as Ax = b | The coefficients form A, the unknowns x and the right-hand sides b. | A486 A474 | What goes into A, x and b? | review | L9 p.42 |
| A488 | Augmented matrix | The matrix A with b written as one more column on its right. | A487 | What does the last column of an augmented matrix hold? | review | L9 p.42 |
| A489 | Rows are equations, columns are unknowns | In an augmented matrix each row stands for one equation and each column left of the bar for one unknown. | A488 | Read the row (0 0 2 \| 4) as an equation. | review | L9 p.43 |
| A490 | Sparse matrix | A matrix in which most entries are 0. | — | What is a sparse matrix? | review | L9 p.42 |
| A491 | What works for 3 × 3 may fail for 2000 × 2000 | Methods are chosen for how they behave on large matrices. | A004 | Why is a good hand method not always a good computer method? | review | L9 p.42 |
| A492 | Upper triangular matrix | All entries below the main diagonal are 0. | A009 | Where are the zeros of an upper triangular matrix? | review | L9 p.43 |
| A493 | Back substitution | Solve the last equation first, put its value into the one above, and go on upward. | A492 A489 | Which equation do you solve first in an upper triangular system? | review | L9 p.43 |
| A494 | Row operation | Subtract a multiple of one row from another row. | A489 | What does "new 2nd = old 2nd − 2 · 1st" do? | review | L9 p.43 |
| A495 | Row operations keep the solution | Subtracting a multiple of one equation from another leaves the solutions of the system unchanged. | A494 | Why are you allowed to subtract rows? | review | L9 p.43 |
| A496 | Gaussian elimination | Use row operations to make the entries below the diagonal 0, column by column, until the matrix is upper triangular. | A494 A492 | What shape is Gaussian elimination working toward? | review | L9 p.42 |
| A497 | Elimination multiplier | To clear an entry, subtract (that entry ÷ the diagonal entry above it in its column) times the row of that diagonal entry. | A496 | The diagonal entry is 1 and the entry below is 2. Which multiple do you subtract? | review | L9 p.43 |
| A498 | What backslash does | `A\b` carries out Gaussian elimination and then back substitution. | A119 A496 A493 | Which two steps hide behind `A\b`? | review | L9 p.44 |

## Linear systems: solutions, accuracy, LU

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A499 | How many solutions a linear system has | Ax = b has no solution, exactly one, or infinitely many. | A487 | Can a linear system have exactly two solutions? | review | L10 p.45 |
| A500 | Non-singular matrix | A square A for which Ax = b has exactly one solution, whatever b is. | A499 A008 | What does a non-singular A promise about Ax = b? | review | L10 p.46 |
| A501 | Determinant test | A square A is non-singular exactly when det(A) ≠ 0. | A500 A329 | det(A) = 3. Is A singular? | review | L10 p.46 |
| A502 | Non-singular means invertible | A square A is non-singular exactly when A⁻¹ exists. | A500 A054 | A has no inverse. What is A called? | review | L10 p.46 |
| A503 | Zero-vector test | A square A is non-singular exactly when Ax = 0 has only the solution x = 0. | A500 | You find x ≠ 0 with Ax = 0. What do you know about A? | review | L10 p.46 |
| A504 | Linear independence | Vectors are linearly independent when none of them is a combination of the others. | A010 | Are (1, 2) and (2, 4) linearly independent? | review | L10 p.46 |
| A505 | Column test | A square A is non-singular exactly when its columns are linearly independent. | A500 A504 | Two columns of A are equal. Is A singular? | review | L10 p.46 |
| A506 | Row test | A square A is non-singular exactly when its rows are linearly independent. | A500 A504 | Row 2 of A is twice row 1. Is A singular? | review | L10 p.46 |
| A507 | Singular matrix | A square matrix that is not non-singular; it has no inverse. | A502 | What is a singular matrix? | review | L10 p.46 |
| A508 | Singular: none or infinitely many | If A is singular, Ax = b has no solution or infinitely many, depending on b. | A507 A499 | A is singular. Can Ax = b have exactly one solution? | review | L10 p.46 |
| A509 | Singular: Ax = 0 has more solutions | If A is singular, some x ≠ 0 solves Ax = 0. | A507 A503 | What does Ax = 0 look like for a singular A? | review | L10 p.46 |
| A510 | Linear dependence | Vectors are linearly dependent when at least one of them is a combination of the others. | A504 | Show that (1, 2) and (2, 4) are dependent. | review | L10 p.46 |
| A511 | Residual vector | For an approximate solution x of Ax = b: r = Ax − b. | A425 A487 | What is r when x is exactly right? | review | L10 p.47 |
| A512 | Scalar residual | ‖Ax − b‖, the length of the residual vector. | A511 A478 | Which single number says how nearly Ax = b holds? | review | L10 p.47 |
| A513 | Significant digits | The digits of a number counted from its first nonzero digit. | — | How many significant digits has 0.0032? | review | L11 p.48 |
| A514 | A tiny diagonal entry spoils elimination | Dividing by a tiny diagonal entry gives a huge multiplier, and rounding then wipes out the digits of the other numbers. | A497 A218 A513 | Why is eliminating with .001 on the diagonal dangerous? | review | L11 p.48 |
| A515 | Pivoting | Before clearing a column, switch rows so that the entry of largest absolute value, on or below the diagonal, sits on the diagonal. | A514 A496 | The column on and below the diagonal reads 1, −2. Which row goes on top? | review | L11 p.48 |
| A516 | Switching rows does no harm | Switching two rows of an augmented matrix only changes the order of the equations. | A489 | Why does a row switch not change the solution? | review | L11 p.48 |
| A517 | Relative error | The size of the error divided by the size of the quantity itself. | A421 A478 | An error of 2 in a value of 50: what is the relative error? | review | L11 p.50 |
| A518 | Sensitive system | For some matrices a small change in b changes the solution of Ax = b a lot, even with exact arithmetic. | A487 | Can a solution be unreliable without any rounding? | review | L11 p.49 |
| A519 | Condition number | cond(A) is the largest possible ratio of the relative error of the solution to the relative error of the inputs A and b. | A517 A518 | Which ratio does cond(A) bound? | review | L11 p.49 |
| A520 | Condition number as a magnifier | Relative errors in the inputs can come out up to cond(A) times larger in the solution. | A519 | cond(A) = 1000 and b is known to 0.1 %. How wrong can x be? | review | L11 p.50 |
| A521 | Smallest condition number | cond(A) is at least 1. | A519 | Can a condition number be 0.5? | review | L11 p.50 |
| A522 | Cure for a bad condition number | A bad condition number comes from the problem, so the cure is to redesign the problem, not the arithmetic. | A520 | Why does more careful arithmetic not cure bad conditioning? | review | L11 p.50 |
| A523 | Determinant near 0 | det(A) ≈ 0 usually warns that A is almost singular. | A501 A507 | What does a very small determinant suggest? | review | L11 p.50 |
| A524 | Determinant and condition number are independent | The matrix with 10⁻¹⁰ twice on the diagonal has a tiny determinant and condition number 1. | A523 A519 | Give a matrix with a tiny determinant and a perfect condition number. | review | L11 p.50 |
| A525 | The work is in A | Most of the work of Gaussian elimination is spent on A, not on b. | A496 | Ten right-hand sides, one A: which work would you rather not repeat? | review | L12 p.52 |
| A526 | Lower triangular matrix | All entries above the main diagonal are 0. | A009 | Where are the zeros of a lower triangular matrix? | review | L12 p.52 |
| A527 | LU decomposition | A = LU with L lower triangular and U upper triangular. | A526 A492 A016 | What shapes do L and U have? | review | L12 p.52 |
| A528 | What U is | U is the upper triangular matrix that Gaussian elimination ends with. | A527 A496 | Where do you read U off? | review | L12 p.52 |
| A529 | What L is | L has 1s on the diagonal and, below it, each elimination multiplier in the place where it made a zero. | A527 A497 | You subtracted 2 times row 1 from row 2. Which entry of L is 2? | review | L12 p.52 |
| A530 | Matrix decomposition | Writing a matrix as a product of matrices with simpler properties. | A016 | What is a decomposition of A? | review | L12 p.53 |
| A531 | LU with pivoting | PA = LU, where P records the row switches. | A527 A515 | What changes in A = LU when rows were switched? | review | L12 p.53 |
| A532 | Pivot matrix | P is the identity matrix with its rows switched the same way as the rows of A. | A051 A515 | Rows 2 and 3 were switched. Write P for a 3 × 3 matrix. | review | L12 p.53 |
| A533 | LU solve, step 1 | Multiply both sides by P: with d = Pb the system becomes LUx = d. | A531 | What do you do to b first? | review | L12 p.53 |
| A534 | Forward substitution | Solve a lower triangular system from the first equation downward. | A526 A493 | Which equation do you solve first in a lower triangular system? | review | L12 p.53 |
| A535 | LU solve, step 2 | Solve Ly = d for y by forward substitution, where y stands for Ux. | A533 A534 | What does y stand for in the LU method? | review | L12 p.53 |
| A536 | LU solve, step 3 | Solve Ux = y for x by back substitution. | A535 A493 | Which system gives x in the end? | review | L12 p.53 |
| A537 | One LU, many right-hand sides | For a new b only the substitution steps are repeated; P, L and U stay the same. | A525 A536 | What do you save when only b changes? | review | L12 p.54 |

## Nonlinear systems

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A538 | Vector-valued function | f takes a vector x and gives back a vector (f₁(x), …, fₙ(x)). | A471 | What comes out of a vector-valued function? | review | L13 p.55 |
| A539 | A system as f(x) = 0 | Move all terms of each equation to one side; those expressions are the components of f. | A538 A404 | Write x³ + y = 1 as a component of f. | review | L13 p.55 |
| A540 | As many equations as unknowns | A system can usually be solved when it has as many equations as unknowns. | A539 | Three unknowns: how many equations do you want? | review | L13 p.55 |
| A541 | Guess from knowledge of the problem | With many variables a good starting vector comes from what is physically reasonable. | A408 A442 | Where does a starting vector for 20 unknowns come from? | review | L13 p.56 |
| A542 | Matrix of partial derivatives | Df(x) has ∂fᵢ/∂xⱼ in row i and column j. | A472 A538 A007 | Which derivative stands in row 1, column 2 of Df? | review | L13 p.56 |
| A543 | Linear approximation of a vector function | f(x) ≈ f(x₀) + Df(x₀)(x − x₀) near x₀. | A411 A542 | What takes the place of f′ for a vector function? | review | L13 p.56 |
| A544 | Newton step for a system | Solve the linear system Df(xᵢ) Δx = −f(xᵢ) for Δx. | A543 A413 A119 | Which linear system does one Newton step solve? | review | L13 p.56 |
| A545 | Newton update for a system | xᵢ₊₁ = xᵢ + Δx. | A544 | You have Δx. What is the next approximation? | review | L13 p.56 |
| A546 | A nonlinear system can have several solutions | Which one Newton's method finds depends on the starting vector. | A544 A408 | How do you look for a second solution of a nonlinear system? | review | L13 p.58 |

## Eigenvalues by hand and by iteration

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A547 | Determinant of a 2 × 2 matrix | The determinant of the matrix with rows (a b) and (c d) is ad − bc. | A008 | What is the determinant of the matrix with rows (1 4) and (3 5)? | review | L14 p.60 |
| A548 | An eigenvalue makes A − λI singular | (A − λI)v = 0 has a solution v ≠ 0 only if A − λI is singular. | A068 A509 | Why must det(A − λI) be 0? | review | L14 p.59 |
| A549 | Characteristic equation of a 2 × 2 matrix | For a 2 × 2 matrix, det(A − λI) = 0 is a quadratic equation in λ. | A069 A547 | How many eigenvalues can a 2 × 2 matrix have at most? | review | L14 p.60 |
| A550 | Eigenvector for a known eigenvalue | Put λ into (A − λI)v = 0 and solve for v by elimination. | A068 A496 | λ = 7 is known. Which system gives v? | review | L14 p.60 |
| A551 | Multiples of an eigenvector | Any nonzero multiple of an eigenvector is an eigenvector with the same eigenvalue. | A064 A010 | (2, 3) is an eigenvector. Name another for the same λ. | review | L14 p.60 |
| A552 | Check an eigenpair | Multiply Av and see whether it equals λv. | A066 A474 | How do you check that (2, 3) goes with λ = 7? | review | L14 p.60 |
| A553 | Degree of the characteristic polynomial | For an n × n matrix det(A − λI) is a polynomial of degree n in λ. | A069 | Which degree has the characteristic polynomial of a 5 × 5 matrix? | review | L14 p.60 |
| A554 | The hand method stops at 3 × 3 | Determinants and polynomials of degree 4 or more are too much work by hand and suit a computer badly too. | A553 | Why do computers not find eigenvalues from the characteristic equation? | review | L14 p.61 |
| A555 | Real matrix, complex eigenvalues | A matrix of real numbers can have complex eigenvalues. | A065 A022 | Must a real matrix have real eigenvalues? | review | L14 p.61 |
| A556 | Eigenvalues in conjugate pairs | If α + iβ is an eigenvalue of a real matrix, so is α − iβ. | A555 A026 | 2 + 3i is an eigenvalue of a real matrix. Name another. | review | L14 p.61 |
| A557 | Eigenvectors in conjugate pairs | For a real matrix, the eigenvectors of α ± iβ are u ± iv. | A556 | The eigenvector for 2 + 3i is u + iv. What goes with 2 − 3i? | review | L14 p.61 |
| A558 | Euler's formula | e^(α+iβ) = e^α (cos β + i sin β). | A021 | Write e^(iβ) with cos and sin. | review | L14 p.61 |
| A559 | Imaginary part and oscillation | The imaginary part of an eigenvalue is often tied to the frequency of an oscillation. | A555 A558 | Which part of a complex eigenvalue tells about oscillation? | review | L14 p.61 |
| A560 | Symmetric matrix | A is symmetric when Aᵀ = A. | A033 | Is the matrix with rows (1 3) and (3 −5) symmetric? | review | L14 p.61 |
| A561 | Symmetric means real eigenvalues | A real symmetric matrix has only real eigenvalues. | A560 A555 | What do you know about the eigenvalues of a real symmetric matrix before computing them? | review | L14 p.61 |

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
