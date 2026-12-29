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
| A397 | Compatible shapes | Two shapes are compatible when in each dimension the two sizes are equal or one of them is 1. | A004 | Are the shapes 3 × 1 and 1 × 4 compatible? | review |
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

## Vibrations

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A562 | Displacement | How far a mass is from its rest position. | — | What does x₁ measure in the spring problem? | review | L15 p.62 |
| A563 | Spring force | A spring pulls back with a force k times its stretch. | A562 | A spring with k = 5 is stretched by 2. How strong is its pull? | review | L15 p.62 |
| A564 | Newton's law of motion | Mass times acceleration equals the total force: ma = F. | — | m = 2 and F = 6. What is a? | review | L15 p.62 |
| A565 | Two dots mean acceleration | ẍ is the second derivative of x with respect to time. | A405 A562 | What does ẍ stand for? | review | L15 p.62 |
| A566 | Vibration as a matrix equation | Equal masses joined by springs obey ẍ = −Ax, with k/m in the entries of A. | A563 A564 A565 A474 | Which equation describes the masses and springs together? | review | L15 p.62 |
| A567 | Solution of ẍ = −Ax | x(t) is a sum of terms c v sin(√λ t + φ), one for each eigenpair (λ, v) of A. | A566 A066 | What does one eigenpair contribute to the motion? | review | L15 p.62 |
| A568 | Frequency from an eigenvalue | For ẍ = −Ax the eigenvalue λ is the square of the (angular) frequency, so the frequency is √λ. | A567 | λ = 9. What is the frequency? | review | L15 p.62 |
| A569 | Vibrational mode | A motion in which all masses swing with one frequency, in the proportions given by one eigenvector. | A567 | What does an eigenvector tell you about a vibration? | review | L15 p.63 |
| A570 | Signs inside a mode | Entries with the same sign move in the same direction; entries with opposite signs move in opposite directions. | A569 | The mode is (1, −1). How do the two masses move? | review | L15 p.63 |
| A571 | Fundamental mode | The mode with the lowest frequency. | A569 A568 | Which mode is the fundamental one? | review | L15 p.63 |
| A572 | The slowest mode is the most dangerous | The mode with the lowest frequency can have the largest displacement. | A571 A562 | Why does an engineer worry about the lowest frequency? | review | L15 p.63 |

## Computing eigenvalues

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A573 | Power method step | Multiply x by A, then divide by the entry of x with the largest absolute value. | A474 A242 | Which two things happen in one step of the power method? | review | L16 p.65 |
| A574 | Dominant eigenvalue | The eigenvalue with the largest absolute value. | A065 A242 | The eigenvalues are 1/3 and −2. Which one is dominant? | review | L16 p.65 |
| A575 | What the power method's divisor becomes | The number you divide by converges to the dominant eigenvalue. | A573 A574 | Where do you read the eigenvalue in the power method? | review | L16 p.65 |
| A576 | What the power method's vector becomes | x converges to an eigenvector of the dominant eigenvalue. | A573 A574 | What does x turn into in the power method? | review | L16 p.65 |
| A577 | Why the power method works | If x = v₁ + v₂, then Aᵏx = λ₁ᵏv₁ + λ₂ᵏv₂, and the part with the larger \|λ\| takes over. | A064 A574 | λ₁ = 1/3 and λ₂ = −2. Which part survives many multiplications? | review | L16 p.65 |
| A578 | When the power method fails | If the dominant eigenvalues are complex, a real starting vector never settles. | A576 A555 | For which matrices can the power method not settle? | review | L16 p.65 |
| A579 | Largest in absolute value, with its sign | `max(x)` is the right divisor only when the largest entry in absolute value is positive; otherwise use `min(x)`. | A573 A268 A270 | x = (−4, 1). By which number does the power method divide? | review | L16 p.65 |
| A580 | AᵀA is symmetric | For any matrix A, the product AᵀA is symmetric. | A560 | How do you make a symmetric matrix out of any A? | review | L16 p.66 |
| A581 | Positive definite matrix | A symmetric A with Av · v > 0 for all v ≠ 0. | A560 A018 | Which test makes a symmetric matrix positive definite? | review | L16 p.66 |
| A582 | Positive definite, seen as an angle | A positive definite A turns no vector by 90° or more. | A581 | Can a positive definite matrix turn a vector around? | review | L16 p.66 |
| A583 | Positive definite means positive eigenvalues | All eigenvalues of a symmetric positive definite matrix are positive. | A581 A561 | What are the signs of the eigenvalues of a positive definite matrix? | review | L16 p.66 |
| A584 | Residual of an eigenpair | r = ‖Av − λv‖. | A552 A478 | How do you measure how good an approximate eigenpair is? | review | L16 p.66 |
| A585 | Eigenvalues of the inverse | If λ is an eigenvalue of an invertible A, then 1/λ is an eigenvalue of A⁻¹. | A065 A053 | A has the eigenvalue 4. Name an eigenvalue of A⁻¹. | review | L16 p.66 |
| A586 | Eigenvectors of the inverse | A and A⁻¹ have the same eigenvectors. | A585 A064 | v is an eigenvector of A. Is it one of A⁻¹? | review | L16 p.66 |
| A587 | Inverse power method | The power method applied to A⁻¹; it finds the eigenvalue of A with the smallest absolute value. | A575 A585 | Which method finds the smallest eigenvalue? | review | L16 p.66 |
| A588 | Inverse power step without an inverse | Solve Axᵢ₊₁ = xᵢ instead of computing A⁻¹xᵢ. | A587 A328 | How do you apply A⁻¹ without computing it? | review | L16 p.66 |
| A589 | QR method finds all eigenvalues | The power methods give one eigenpair; the QR method gives all the eigenvalues. | A575 A587 | You need all the eigenvalues. Which method do you use? | review | L17 p.68 |
| A590 | QR decomposition | Any square A can be written A = QR with Q orthogonal and R upper triangular. | A056 A492 A530 | What kinds of matrices are Q and R? | review | L17 p.68 |
| A591 | QR method step | Write H = QR, then multiply in reverse order: the new H is RQ. | A590 | H = QR. What is the next H? | review | L17 p.68 |
| A592 | Where the eigenvalues appear in the QR method | As the steps go on, the diagonal of H converges to the eigenvalues, when these are real. | A591 A009 | Where do you read the eigenvalues in the QR method? | review | L17 p.68 |
| A593 | Hessenberg form first | The QR method begins by turning A into a matrix H with zeros below the first diagonal under the main one. | A340 | What is done to A before the first QR step? | review | L17 p.68 |
| A594 | Similarity transformation | Replacing A by S⁻¹AS for some invertible S. | A053 | What does a similarity transformation do to A? | review | L17 p.68 |
| A595 | Similar matrices share eigenvalues | S⁻¹AS has the same eigenvalues as A. | A594 A065 | What stays the same under a similarity transformation? | review | L17 p.68 |
| A596 | A QR step keeps the eigenvalues | RQ = QᵀHQ, so the new H is similar to the old one. | A591 A595 A057 | Why do the eigenvalues survive a QR step? | review | L17 p.68 |

## Interpolation and splines

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A597 | Interpolant | A function whose graph passes through every data point: f(xᵢ) = yᵢ for all i. | A402 | What must an interpolant do at each data point? | review | L19 p.76 |
| A598 | Coefficients of a polynomial | A polynomial of degree d has d + 1 coefficients. | — | How many coefficients has a cubic? | review | L19 p.76 |
| A599 | Interpolation is a linear system | The conditions p(xᵢ) = yᵢ are linear equations in the coefficients of p. | A597 A598 A486 | What are the unknowns when you fit a polynomial through points? | review | L19 p.76 |
| A600 | One polynomial through n points | Through n points with different x-values goes exactly one polynomial of degree at most n − 1. | A599 A500 | Five points: which degree gives exactly one polynomial? | review | L19 p.77 |
| A601 | Underdetermined system | A system with fewer equations than unknowns; it usually has infinitely many solutions. | A486 A499 | Three points and a 5th-degree polynomial: how many fits? | review | L19 p.77 |
| A602 | Inconsistent system | A system without a solution, such as one that asks for two different y-values at the same x. | A486 A499 | Can a polynomial pass through (1, 2) and (1, 3)? | review | L19 p.77 |
| A603 | Overdetermined system | A system with more equations than unknowns; it usually has no solution. | A486 A499 | Twenty points and a straight line: how many exact fits do you expect? | review | L19 p.77 |
| A604 | Extrapolation | Using a fitted curve outside the range of the data. | A597 | Data go from t = 0 to 2. What are you doing at t = 4? | review | L19 p.77 |
| A605 | Extrapolation needs knowledge | Beyond the data a curve can be trusted only if you know how the process behaves. | A604 | Why can a perfect fit still predict nonsense? | review | L19 p.77 |
| A606 | High-degree interpolation swings | A polynomial of high degree through many points can swing wildly between them, so polynomial interpolation suits small data sets. | A600 | Why not put a 10th-degree polynomial through 11 points? | review | L19 p.77 |
| A607 | Spline | A curve made of a separate simple function on each interval between data points, joined at the points. | A597 | What is a spline made of? | review | L19 p.78 |
| A608 | Linear spline | The data points joined by straight lines. | A607 | Which spline does `plot` draw? | review | L19 p.78 |
| A609 | Quadratic spline | A quadratic on each interval, with slopes that agree where two pieces meet. | A607 A405 | What do neighbouring pieces of a quadratic spline share? | review | L19 p.78 |
| A610 | Cubic spline | A cubic on each interval; the usual choice of spline. | A607 | Which degree do most splines use? | review | L19 p.78 |
| A611 | Unknowns of a cubic spline | n intervals with 4 coefficients each give 4n unknowns. | A610 A598 | How many coefficients has a cubic spline on 10 intervals? | review | L19 p.78 |
| A612 | A spline passes through the points | Each piece must match the data at both ends of its interval, which gives 2n conditions. | A611 | How many conditions does passing through the data give? | review | L19 p.78 |
| A613 | Smooth joints of a cubic spline | At each inner point the first and the second derivatives of the two pieces are equal, which gives 2(n − 1) conditions. | A611 A405 | Which two derivatives must agree at an inner point? | review | L19 p.78 |
| A614 | Two conditions are missing | 2n + 2(n − 1) = 4n − 2, two fewer than the 4n unknowns, so two more must be chosen. | A612 A613 | Why does a cubic spline need boundary conditions? | review | L19 p.79 |
| A615 | Natural spline | The second derivative is 0 at both ends. | A614 | What does a natural spline set to 0 at its ends? | review | L19 p.79 |
| A616 | Clamped spline | The first derivative is 0 at both ends. | A614 | What does a clamped spline set to 0 at its ends? | review | L19 p.79 |
| A617 | A spline is a bent beam | A cubic spline has the shape of a thin beam held at the data points. | A610 | Which physical object takes the shape of a cubic spline? | review | L19 p.79 |
| A618 | A spline comes from a linear system | All the spline conditions are linear in the coefficients. | A614 A486 | What kind of system gives the coefficients of a spline? | review | L19 p.79 |

## Least squares

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A619 | Noise | Random fluctuations in measured data. | — | What is noise? | review | L20 p.80 |
| A620 | Fit close, not through | For noisy data ask only for yᵢ ≈ f(xᵢ), not equality. | A619 A597 | How does a fit differ from an interpolant? | review | L20 p.80 |
| A621 | Splines do not suit noisy data | A spline passes through every point, so it follows the noise as well. | A620 A607 | Why does a spline through noisy data look ugly? | review | L20 p.80 |
| A622 | Model | The kind of function chosen for the fit, with parameters left open: f(x) = a₂x² + a₁x + a₀. | A620 | What do you choose before you can fit anything? | review | L20 p.80 |
| A623 | Error at a data point | eᵢ = yᵢ − f(xᵢ). | A622 | The data say 5 and the model says 4. What is eᵢ? | review | L20 p.81 |
| A624 | Sum of squared errors | E = e₁² + e₂² + … + eₙ². | A623 | The errors are 1 and −2. What is E? | review | L20 p.81 |
| A625 | Least squares | Choose the parameters that make the sum of squared errors as small as possible. | A624 A622 | What does least squares minimise? | review | L20 p.81 |
| A626 | Equations of least squares | At the minimum, the partial derivative of E with respect to each parameter is 0. | A625 A472 A406 | How many equations do you get for three parameters? | review | L20 p.81 |
| A627 | Linear in the parameters | If f depends linearly on its parameters, the least squares equations are a linear system, also when f is not a straight line. | A626 A486 | Is a₂x² + a₁x + a₀ a linear least squares model? | review | L20 p.81 |
| A628 | Polynomial fit with many points | When there are more points than coefficients, MATLAB's polynomial fit is a least squares fit. | A625 A603 A295 | What does Basic Fitting do with 60 points and a quadratic? | review | L20 p.81 |
| A629 | Straighten the data by a new variable | If y = kx², plot y against z = x²: the points then lie on a straight line. | A622 | The law is y = kx². What do you put on the horizontal axis to see a line? | review | L20 p.82 |
| A630 | Leave out terms you know are absent | Knowledge of the process says which terms belong in the model; the others would only fit noise. | A622 A619 | Drag is kv². Why drop the constant term? | review | L20 p.82 |

## Integration in one variable

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A631 | Definite integral | ∫ₐᵇ f(x) dx is the area between the graph and the x-axis, counted negative below the axis. | — | What is the integral of −1 from 0 to 2? | review | L21 p.84 |
| A632 | Subdivision of an interval | Points a = x₀ < x₁ < … < xₙ = b that cut [a, b] into n subintervals. | A212 | How many points cut an interval into 4 parts? | review | L21 p.84 |
| A633 | Sum of rectangles | ∫ₐᵇ f dx ≈ the sum of f(xᵢ*) Δxᵢ, with xᵢ* somewhere in the i-th subinterval and Δxᵢ its width. | A631 A632 | What are the height and the width of one rectangle? | review | L21 p.84 |
| A634 | Left sum Lₙ | The sum of rectangles whose heights are taken at the left end of each subinterval. | A633 | Which value of f does the first rectangle of Lₙ use? | review | L21 p.84 |
| A635 | Right sum Rₙ | The sum of rectangles whose heights are taken at the right end of each subinterval. | A633 | Which value of f does the last rectangle of Rₙ use? | review | L21 p.84 |
| A636 | Even spacing h | h = (b − a)/n is the width of each of n equal subintervals. | A632 | What is h on [1, 2] with n = 4? | review | L21 p.85 |
| A637 | h comes out of the sum | With even spacing, add the heights first and multiply by h once. | A633 A636 | Write L₄ with a single h. | review | L21 p.85 |
| A638 | Rising function: left low, right high | For an increasing f, Lₙ is too small and Rₙ is too large. | A634 A635 | f is increasing. Which sum is too large? | review | L21 p.85 |
| A639 | Falling function: left high, right low | For a decreasing f, Lₙ is too large and Rₙ is too small. | A634 A635 | f is decreasing. Which sum is too large? | review | L21 p.85 |
| A640 | Trapezoid rule as an average | Tₙ = (Lₙ + Rₙ)/2. | A634 A635 | L = 1.16 and R = 1.27. What is T? | review | L21 p.85 |
| A641 | Trapezoid rule as an area | On each subinterval Tₙ adds the area of a trapezoid: the average of the two end heights times the width. | A640 | The heights are 2 and 4 and the width is 3. What is the area? | review | L21 p.85 |
| A642 | Trapezoid rule, even spacing | Tₙ = (h/2)(f(x₀) + 2f(x₁) + … + 2f(xₙ₋₁) + f(xₙ)). | A641 A636 | Which points get weight 1 in the trapezoid rule? | review | L21 p.86 |
| A643 | Area from the boundary | The area of a region is −∮ y dx taken once around its boundary, counter-clockwise. | A631 | Which integral gives an area from the boundary alone? | review | L21 p.87 |
| A644 | A boundary closes | When a boundary is given by points, the last point is the first one again. | A643 | Which point do you add to close a list of corners? | review | L21 p.87 |
| A645 | Area from boundary points | The trapezoid rule applied to −∮ y dx: A = −Σ (yᵢ₋₁ + yᵢ)/2 · (xᵢ − xᵢ₋₁). | A643 A641 | How do you get the area of a field from its corners? | review | L21 p.87 |
| A646 | Loop or vector operations | A loop is easier to read; a vector operation is shorter and runs faster. | A213 A188 | When is a loop the better choice? | review | L21 p.87 |

## Integration: midpoint, Simpson, error bounds

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A647 | Midpoint of a subinterval | x̄ᵢ = (xᵢ₋₁ + xᵢ)/2. | A632 | What is the midpoint of [1, 1.5]? | review | L22 p.89 |
| A648 | Midpoint rule Mₙ | The sum of rectangles whose heights are taken at the midpoints: Mₙ = Σ f(x̄ᵢ) Δxᵢ. | A633 A647 | Where does the midpoint rule read off each height? | review | L22 p.89 |
| A649 | Concave up | The graph bends upward: f″ > 0. | A405 | Is x² concave up or concave down? | review | L22 p.90 |
| A650 | Concave up: trapezoids too high | Where f is concave up, Tₙ is too large. | A649 A641 | Does the chord of x² lie above or below the graph? | review | L22 p.90 |
| A651 | Concave up: midpoints too low | Where f is concave up, Mₙ is too small. | A649 A648 | f is concave up. Is Mₙ too small or too large? | review | L22 p.90 |
| A652 | Midpoint and trapezoid err in opposite directions | Where f bends one way only, the errors of Mₙ and Tₙ have opposite signs. | A650 A651 | Why does it help to combine Mₙ and Tₙ? | review | L22 p.90 |
| A653 | The midpoint error is half as large | For a quadratic function, the size of the error of Mₙ is exactly half that of Tₙ. | A652 | Tₙ is off by 0.2 on a quadratic. How far off is Mₙ? | review | L22 p.89 |
| A654 | Simpson's rule as an average | S₂ₙ = ⅔ Mₙ + ⅓ Tₙ. | A653 | Which weights do Mₙ and Tₙ get in Simpson's rule? | review | L22 p.90 |
| A655 | Simpson is exact for quadratics | With the weights ⅔ and ⅓ the two errors cancel for every quadratic function. | A654 A653 | How large is Simpson's error on x²? | review | L22 p.90 |
| A656 | Simpson needs an even n | Each trapezoid interval is cut in two at its midpoint, so the number of subintervals is even. | A654 | Can you use Simpson's rule with 7 subintervals? | review | L22 p.90 |
| A657 | Simpson's formula | Sₙ = (h/3)(f(x₀) + 4f(x₁) + 2f(x₂) + 4f(x₃) + … + 4f(xₙ₋₁) + f(xₙ)). | A656 A636 | What are the Simpson weights for n = 4? | review | L22 p.90 |
| A658 | Simpson needs midpoints | Each odd-numbered point must lie exactly halfway between its two neighbours. | A656 | When can you not use Simpson's rule on measured data? | review | L22 p.91 |
| A659 | Error bound | A number that the size of the error can never exceed. | A421 | What does an error bound promise? | review | L22 p.91 |
| A660 | Trapezoid error bound | \|error of Tₙ\| ≤ K₂ (b − a) h²/12, where K₂ is the largest \|f″\| on [a, b]. | A659 A642 | Which derivative controls the trapezoid error? | review | L22 p.91 |
| A661 | Midpoint error bound | \|error of Mₙ\| ≤ K₂ (b − a) h²/24, where K₂ is the largest \|f″\| on [a, b]. | A659 A648 | How does the midpoint bound compare with the trapezoid bound? | review | L22 p.91 |
| A662 | Simpson error bound | \|error of Sₙ\| ≤ K₄ (b − a) h⁴/180, where K₄ is the largest \|f⁗\| on [a, b]. | A659 A657 | Which derivative controls Simpson's error? | review | L22 p.91 |
| A663 | Order notation | An error is O(hᵖ) when, for small h, it is at most a constant times hᵖ. | A659 A636 | The error is O(h³). What happens to it when h is halved? | review | L22 p.91 |
| A664 | Trapezoid and midpoint have order 2 | Their errors are O(h²): halving h divides the error by about 4. | A663 A660 A661 | You double n in the trapezoid rule. What happens to the error? | review | L22 p.91 |
| A665 | Simpson has order 4 | Its error is O(h⁴): halving h divides the error by about 16. | A663 A662 | You double n in Simpson's rule. What happens to the error? | review | L22 p.91 |
| A666 | Adaptive integration | The program checks its own accuracy and makes the grid finer where that is needed. | A365 A659 | What does "adaptive" mean for `integral`? | review | L22 p.91 |

## Functions of several variables

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A667 | Graph of f(x, y) | A surface in space: the height above the point (x, y) is f(x, y). | A471 | What does the graph of f(x, y) look like? | review | L23 p.93 |
| A668 | Level curve | All the points (x, y) where f(x, y) has one fixed value. | A471 | What is the same along a level curve? | review | L23 p.94 |
| A669 | Contour plot | A flat picture of a surface by several of its level curves, like a hiking map. | A668 A667 | What do the lines of a contour plot show? | review | L23 p.94 |
| A670 | How `meshgrid` lays out the plane | In the matrix `X` the x-values grow from left to right. | A300 | Where in the matrix `Y` is the smallest y? | review | L23 p.93 |
| A671 | Two step sizes | h = (b − a)/m in the x-direction and k = (d − c)/n in the y-direction. | A636 | [0, 5] × [0, 2] with m = 10, n = 4: what are h and k? | review | L23 p.94 |
| A672 | Gradient | ∇f is the vector of all partial derivatives of f. | A472 | What is the gradient of x²y? | review | L24 p.96 |
| A673 | Vector field | A function that attaches a vector to each point. | A538 | What does an arrow picture made with `quiver` show? | review | L24 p.96 |
| A674 | The gradient points uphill | ∇f points in the direction in which f grows fastest. | A672 | In which direction does f grow fastest? | review | L24 p.96 |
| A675 | Length of the gradient | ‖∇f‖ is the slope of f in the direction of the gradient. | A674 A478 | What does a long gradient arrow mean? | review | L24 p.96 |
| A676 | Gradient and level curve | ∇f is perpendicular to the level curve through the point. | A672 A668 A058 | At which angle does the gradient cross a level curve? | review | L24 p.96 |
| A677 | The gradient is 0 at a peak or a pit | Where a smooth f has a maximum or minimum inside its region, ∇f = 0. | A672 A406 | Which system do you solve to find a maximum of f(x, y)? | review | L24 p.97 |
| A678 | Gradient ascent step | xₙ₊₁ = xₙ + ε∇f(xₙ): take a small step uphill. | A674 A409 | Write one step of gradient ascent. | review | L24 p.97 |
| A679 | Learning rate | The number ε that multiplies the gradient and so sets the size of the step. | A678 | What is ε called? | review | L24 p.98 |
| A680 | Learning rate too small | The method creeps and needs many steps. | A679 | What do you see when ε is too small? | review | L24 p.98 |
| A681 | Learning rate too large | A step can jump over the peak. | A679 | What do you see when ε is too large? | review | L24 p.98 |
| A682 | Gradient descent | To find a minimum, step against the gradient: xₙ₊₁ = xₙ − ε∇f(xₙ). | A678 | How do you turn gradient ascent into a search for a minimum? | review | L24 p.98 |

## Double integrals

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A683 | Double integral | ∬ f dA over a region is the volume between the surface z = f(x, y) and the region, counted negative below it. | A631 A667 | What does ∬ 1 dA over a region give? | review | L25 p.99 |
| A684 | Iterated integral | Over a rectangle, integrate over one variable first, with the other held fixed, then over the other. | A683 | In ∫₀²∫₁³ x²y dy dx, which variable do you integrate first? | review | L25 p.99 |
| A685 | Subrectangles | Cutting [a, b] into m parts and [c, d] into n parts gives mn subrectangles Rᵢⱼ with areas Aᵢⱼ = Δxᵢ Δyⱼ. | A632 | How many subrectangles do m = 3, n = 4 give? | review | L25 p.99 |
| A686 | Riemann sum in two variables | ∬ f dA ≈ the sum of f(a point in Rᵢⱼ) times Aᵢⱼ. | A633 A685 | What are the two factors in each term? | review | L25 p.99 |
| A687 | The chosen point does not matter in the limit | For continuous f the sums tend to the integral as the subrectangles shrink, whichever points are chosen. | A686 A431 | Why may you pick the lower left corner of each Rᵢⱼ? | review | L25 p.100 |
| A688 | Center point method | Use the value of f at the center of each subrectangle. | A686 A647 | Which one-variable rule does the center point method extend? | review | L25 p.100 |
| A689 | Four corners method | Use the average of f at the four corners of each subrectangle. | A686 | Which value stands for f on Rᵢⱼ in the four corners method? | review | L25 p.100 |
| A690 | How often a grid point counts | In the four corners method a corner of the whole rectangle counts once, a point on an edge twice, an inner point four times. | A689 | Why does an inner grid point have weight 4? | review | L25 p.100 |
| A691 | Four corners is a double trapezoid rule | It equals the trapezoid rule applied in the x-direction and in the y-direction. | A689 A642 | Which one-variable rule gives the four corners method? | review | L25 p.101 |
| A692 | Weights in a matrix | Multiply the matrix of f-values entry by entry with the weight matrix W, add up all entries, and multiply by the common factor. | A690 A013 | How do you program a weighted double sum? | review | L25 p.101 |
| A693 | Double Simpson rule | Simpson's rule in both directions: the weight at a grid point is the product of its two Simpson weights, and the factor is ΔxΔy/9. | A657 A692 | The two Simpson weights at a point are 4 and 2. What is its double Simpson weight? | review | L25 p.101 |
| A694 | Double Simpson needs even m and n | Both numbers of subintervals must be even and the grid evenly spaced. | A693 A656 | Does m = 5, n = 6 work for the double Simpson rule? | review | L25 p.101 |
| A695 | Limits that depend on x | Over a region that is not a rectangle, the inner limits of an iterated integral are functions of the outer variable. | A684 | Which inner limits describe a disk of radius 2? | review | L26 p.103 |
| A696 | Zero outside the region | Make f zero outside the region and integrate over a rectangle that contains it. | A683 A132 | How do you integrate over a triangle with `integral2`? | review | L26 p.103 |
| A697 | Triangulation | A division of a region into triangles. | — | What is a triangulation? | review | L23 p.94 |
| A698 | Triangles and curved edges | A region with straight edges can be cut into triangles exactly; one with curved edges only approximately. | A697 | Can triangles cover a disk exactly? | review | L26 p.104 |
| A699 | Triangles suit scattered data | Values measured at irregular places can be joined into triangles; no rectangular grid is needed. | A697 A402 | Heights were measured wherever there was room. How do you grid them? | review | L23 p.94 |
| A700 | Integral over triangles | I ≈ the sum over all triangles of a value of f in the triangle times the triangle's area. | A697 A686 | What is added up for each triangle? | review | L26 p.104 |
| A701 | Three corners method | Use the average of f at the three corners of each triangle. | A700 | Which value stands for f on a triangle in the three corners method? | review | L26 p.104 |
| A702 | Area of a triangle from its corners | Half the absolute value of the determinant with rows (x₁ x₂ x₃), (y₁ y₂ y₃), (1 1 1). | A329 | Which determinant gives a triangle's area? | review | L26 p.104 |
| A703 | Centroid | The center of a triangle: the average of the three x-values and the average of the three y-values. | — | Where is the centroid of (0,0), (3,0), (0,3)? | review | L26 p.105 |
| A704 | Center point method for triangles | Use the value of f at the centroid of each triangle. | A700 A703 | Where do you evaluate f once per triangle? | review | L26 p.105 |

## Derivatives from data

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A705 | Forward difference | f′(xᵢ) ≈ (yᵢ₊₁ − yᵢ)/(xᵢ₊₁ − xᵢ). | A405 A445 | Which neighbour does the forward difference use? | review | L27 p.106 |
| A706 | Backward difference | f′(xᵢ) ≈ (yᵢ − yᵢ₋₁)/(xᵢ − xᵢ₋₁). | A405 A445 | Which neighbour does the backward difference use? | review | L27 p.106 |
| A707 | Central difference | With even spacing h, f′(xᵢ) ≈ (yᵢ₊₁ − yᵢ₋₁)/(2h), the average of the forward and backward differences. | A705 A706 | Why is the denominator 2h? | review | L27 p.106 |
| A708 | Taylor's theorem with one derivative | f(x + h) = f(x) + h f′(x) + (h²/2) f″(c) for some c between x and x + h. | A411 | What does the last term stand for? | review | L27 p.108 |
| A709 | Error of the forward difference | The error is O(h). | A705 A708 A663 | You halve h in a forward difference. What happens to the error? | review | L27 p.108 |
| A710 | Error of the backward difference | The error is O(h). | A706 A708 A663 | Is the backward difference more accurate than the forward one? | review | L27 p.108 |
| A711 | Error of the central difference | The error is O(h²). | A707 A708 A663 | You halve h in a central difference. What happens to the error? | review | L27 p.108 |
| A712 | Use central differences where you can | A central difference needs a neighbour on both sides; at the first and last point use a forward or backward one. | A711 | What do you use at the last data point? | review | L27 p.108 |
| A713 | Second derivative from data | f″(xᵢ) ≈ (yᵢ₊₁ − 2yᵢ + yᵢ₋₁)/h². | A707 | The values 1, 4, 9 are one apart. What is f″ in the middle? | review | L27 p.108 |
| A714 | Third derivative from data | f‴(xᵢ) ≈ (yᵢ₊₂ − 2yᵢ₊₁ + 2yᵢ₋₁ − yᵢ₋₂)/(2h³). | A713 | Which neighbours does the central formula for f‴ use? | review | L27 p.108 |
| A715 | Fourth derivative from data | f⁗(xᵢ) ≈ (yᵢ₊₂ − 4yᵢ₊₁ + 6yᵢ − 4yᵢ₋₁ + yᵢ₋₂)/h⁴. | A713 | What are the five weights for the fourth derivative? | review | L27 p.108 |
| A716 | Grid value uᵢⱼ | uᵢ,ⱼ = u(xᵢ, yⱼ). | A471 | What does u₂,₄ stand for? | review | L27 p.108 |
| A717 | Layout of (uᵢⱼ) as a matrix | Row i holds the values at xᵢ and column j the values at yⱼ, so x runs downward. | A716 A007 | In which direction does x grow in the matrix (uᵢⱼ)? | review | L27 p.108 |
| A718 | Partial derivative from a grid | uₓ ≈ (uᵢ₊₁,ⱼ − uᵢ₋₁,ⱼ)/(2h), a central difference in i only. | A707 A472 A716 | Which index changes in the formula for u_y? | review | L27 p.108 |
| A719 | Second partial derivative from a grid | uₓₓ ≈ (uᵢ₊₁,ⱼ − 2uᵢ,ⱼ + uᵢ₋₁,ⱼ)/h². | A713 A716 | Which index changes in the formula for uₓₓ? | review | L27 p.108 |
| A720 | Mixed partial derivative from a grid | u_xy ≈ (uᵢ₊₁,ⱼ₊₁ − uᵢ₊₁,ⱼ₋₁ − uᵢ₋₁,ⱼ₊₁ + uᵢ₋₁,ⱼ₋₁)/(4hk). | A718 | Which four neighbours does u_xy use? | review | L27 p.108 |

## Sources of error

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A721 | Truncation error | The error of the method itself, present even if all calculations were exact. | A421 | Which error does the trapezoid rule make with perfect arithmetic? | review | L28 p.110 |
| A722 | Higher order cuts truncation error | A method of higher order has a smaller truncation error for small h. | A721 A663 | Name a way to cut truncation error without more points. | review | L28 p.110 |
| A723 | A finer grid cuts truncation error | Moving the points closer together makes the truncation error smaller. | A721 A636 | What does a smaller h do to truncation error? | review | L28 p.110 |
| A724 | Truncation usually outweighs roundoff | Unless the grid is very fine, truncation error is much larger than roundoff error. | A721 A218 | Which error dominates on a coarse grid? | review | L28 p.110 |
| A725 | The price of a fine grid | More points mean more calculations, so more roundoff and more running time. | A723 A218 | Why not take h as small as possible? | review | L28 p.110 |
| A726 | Digits of double precision | Double precision keeps about 15 to 16 significant decimal digits. | A217 A513 | How many digits can you trust at most? | review | L28 p.110 |
| A727 | Roundoff grows with the number | A number of size 10ᵖ carries a roundoff error of size about 10ᵖ⁻¹⁶. | A218 A726 | How large is the roundoff in a number near 10⁹? | review | L28 p.110 |
| A728 | Loss of precision | Subtracting two nearly equal numbers cancels their leading digits, so few correct digits are left. | A727 | What is dangerous about 1.0000001 − 1.0000000? | review | L28 p.111 |
| A729 | Displayed digits may be wrong | After a loss of precision MATLAB still shows 16 digits, but only the first few are correct. | A728 A219 | A result shows 16 digits. Are they all right? | review | L28 p.111 |
| A730 | Too small an h | In (f(x + h) − f(x))/h a very small h causes loss of precision. | A705 A728 | Why does a tiny h ruin a difference quotient? | review | L28 p.111 |
| A731 | Best h lies in between | As h shrinks, the error first falls with the truncation error and then rises with the loss of precision. | A723 A730 | What does the error of a difference quotient do as h goes to 0? | review | L28 p.111 |
| A732 | Condition number of any problem | The largest possible ratio of the relative error of the output to the relative error of the input. | A519 A517 | What does a condition number compare? | review | L28 p.111 |
| A733 | Flat crossing, unreliable root | If f′(x*) is near 0, a tiny change in f moves the root a lot: the condition number is about 1/\|f′(x*)\|. | A732 A404 A405 | For which roots does a small error in f matter most? | review | L28 p.112 |

## Differential equations with initial conditions

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A734 | Differential equation | An equation for an unknown function that contains its derivatives. | A405 | What is unknown in a differential equation? | review | L29 p.122 |
| A735 | Pendulum equation | θ̈ = −(g/ℓ) sin θ, without friction or forcing. | A565 A564 | Which function of the angle drives a pendulum? | review | L29 p.122 |
| A736 | Friction and forcing terms | Friction adds a term with the velocity θ̇ to the equation. | A735 | Which term in θ̈ + cθ̇ + ω sin θ = a sin Ωt is the friction? | review | L29 p.122 |
| A737 | Order of a differential equation | The highest derivative that appears in it. | A734 | What is the order of ẍ + x = 0? | review | L29 p.122 |
| A738 | Nonlinear differential equation | The unknown function or a derivative of it appears inside a nonlinear expression, such as sin θ. | A734 | What makes the pendulum equation nonlinear? | review | L29 p.122 |
| A739 | Solution of a differential equation | A function that satisfies the equation at every time. | A734 | Is the solution of ẍ + x = 0 a number or a function? | review | L29 p.122 |
| A740 | Initial conditions | The values of the unknown function and its lower derivatives at the starting time. | A739 | Which two starting values does a pendulum need? | review | L29 p.122 |
| A741 | As many conditions as the order | An equation of order n needs n conditions to fix one solution. | A740 A737 | How many conditions does a third-order equation need? | review | L29 p.122 |
| A742 | Initial value problem | A differential equation together with its initial conditions. | A740 | What does IVP stand for? | review | L30 p.126 |
| A743 | New names for the derivatives | To reduce an equation of order n, set y₁ = x, y₂ = ẋ, …, yₙ = the (n−1)-th derivative of x. | A737 | What is y₂ for a pendulum? | review | L29 p.123 |
| A744 | First-order system | With those names, ẏ₁ = y₂, ẏ₂ = y₃, …, and ẏₙ is given by the original equation. | A743 A538 | Turn ẍ = −x into two first-order equations. | review | L29 p.123 |
| A745 | Solvers want first-order systems | `ode45` and most other solvers take only the form ẏ = f(t, y). | A744 A367 | Why rewrite a second-order equation before using `ode45`? | review | L29 p.123 |
| A746 | Initial vector | The initial conditions become one vector: y(0) = (θ₀, v₀). | A744 A740 | What stands in the second place of y(0)? | review | L29 p.123 |
| A747 | State of a system | The vector y: everything you must know now to know what happens next. | A744 | Why is the angle alone not the state of a pendulum? | review | L29 p.124 |
| A748 | Numerical solution of an IVP | A list of approximate values (t₀, y₀), (t₁, y₁), …, (tₙ, yₙ). | A742 A403 | What does a computer return as "the solution"? | review | L30 p.126 |
| A749 | Time steps | h = (b − a)/n and tᵢ = a + ih. | A748 A636 | [0, 20] in 5 steps: what are h and t₃? | review | L30 p.126 |
| A750 | Replace the derivative by a difference | Numerical methods for differential equations put a difference quotient in place of the derivative. | A734 A705 | What turns a differential equation into something a computer can step through? | review | L30 p.126 |
| A751 | Euler's method | yᵢ₊₁ = yᵢ + h f(tᵢ, yᵢ). | A749 A750 | Write one Euler step. | review | L30 p.126 |
| A752 | An Euler step is a tangent step | Over each step Euler's method moves in a straight line with the slope found at the start of the step. | A751 A411 | Which information about the step does Euler's method ignore? | review | L30 p.128 |
| A753 | More steps, better curve | As n grows and h shrinks, the numerical solution comes closer to the true one. | A751 A723 | How do you improve an Euler solution? | review | L30 p.127 |
| A754 | Euler drifts off a circle | For ẍ + x = 0 the true path (x, ẋ) is a circle, but Euler's path spirals outward. | A752 A747 | What does Euler's method do to a pure oscillation? | review | L30 p.128 |
| A755 | Modified Euler method | yᵢ₊₁ = yᵢ + ½(k₁ + k₂): the average of the change predicted at the start and at the end of the step. | A751 | Which two changes does modified Euler average? | review | L30 p.128 |
| A756 | The two changes k₁ and k₂ | k₁ = h f(tᵢ, yᵢ) and k₂ = h f(tᵢ + h, yᵢ + k₁). | A755 | Where is f evaluated for k₂? | review | L30 p.128 |
| A757 | Modified Euler is more accurate | With the same number of steps it follows the solution far better than Euler's method. | A755 A753 | Which of the two Euler methods needs fewer steps? | review | L30 p.129 |

## Differential equations: accuracy and step size

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A758 | Local truncation error | The error a method makes in one step (LTE). | A721 A749 | Which error belongs to a single step? | review | L31 p.130 |
| A759 | Global truncation error | The total error at the end of the whole interval (GTE). | A758 | Which error matters for the final answer? | review | L31 p.130 |
| A760 | Global is one power lower | There are (b − a)/h steps, so the global error has one power of h less than the local error. | A758 A759 A749 | The local error is O(h⁵). What is the global error? | review | L31 p.130 |
| A761 | Errors of Euler's method | Local error O(h²), global error O(h). | A760 A751 A708 | You halve h in Euler's method. What happens to the total error? | review | L31 p.130 |
| A762 | Errors of modified Euler | Local error O(h³), global error O(h²). | A760 A755 | You halve h in modified Euler. What happens to the total error? | review | L31 p.130 |
| A763 | Order of an IVP method | The power of h in its global error. | A759 A663 | The global error is O(h²). What is the order? | review | L31 p.130 |
| A764 | Runge-Kutta of order 4 | yᵢ₊₁ = yᵢ + (k₁ + 2k₂ + 2k₃ + k₄)/6. | A751 A763 | Which weights do the four changes get in RK4? | review | L31 p.130 |
| A765 | The four changes in RK4 | k₁ = h f at the start; k₂ and k₃ = h f at the middle, reached with k₁/2 and k₂/2; k₄ = h f at the end, reached with k₃. | A764 A756 | Where in the step are k₂ and k₃ computed? | review | L31 p.130 |
| A766 | You cannot know h beforehand | The error is about C hⁿ, but C depends on the equation and is unknown, so the right h cannot be read off in advance. | A763 | Why can a program not compute the right h at the start? | review | L31 p.131 |
| A767 | Fast changes need small steps | A solution that oscillates rapidly needs a smaller h than one that is nearly constant. | A766 | Which needs smaller steps: sin(t) or sin(5t)? | review | L31 p.131 |
| A768 | Variable step size | The program tests each step: if the error is too large it repeats with a smaller h, if it is very small it tries a larger h next. | A766 A200 | What does a program do after a step that was more accurate than needed? | review | L31 p.131 |
| A769 | Embedded method | Two estimates of different order are computed from the same values of f; if they agree closely, the step is accepted. | A768 A763 | How can a program judge a step without the true solution? | review | L31 p.131 |
| A770 | Method inside `ode45` | An embedded Runge-Kutta pair of orders 4 and 5. | A769 A764 A367 | What do the 4 and the 5 in `ode45` mean? | review | L31 p.131 |
| A771 | Step size for a wanted accuracy | A method of order p needs h of about (error)^(1/p). | A763 | Error 10⁻⁴ with order 2: about which h? | review | L31 p.131 |
| A772 | What a higher order buys | For the same accuracy a method of higher order needs far fewer steps, so it runs faster. | A771 | What is the real advantage of RK4 over Euler? | review | L31 p.132 |
| A773 | Midpoint method (RK2) | yᵢ₊₁ = yᵢ + k₂ with k₁ = h f(tᵢ, yᵢ) and k₂ = h f(tᵢ + h/2, yᵢ + k₁/2). | A751 A756 | At which time does RK2 take its slope? | review | L31 p.132 |

## Boundary value problems and finite differences

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A774 | Partial differential equation | A differential equation for a function of several variables, with partial derivatives in it. | A734 A472 | How does a PDE differ from an ODE? | review | L33 p.134 |
| A775 | Heat equation for a bar | u_t = c uₓₓ + g(x, t), where u is the temperature and g the heat source. | A774 A649 | What does uₓₓ do to the temperature at a point? | review | L33 p.134 |
| A776 | Steady state | The state that no longer changes with time: u_t = 0. | A775 | Which term of the heat equation drops out in the steady state? | review | L33 p.134 |
| A777 | Steady heat in a bar | uₓₓ = −g(x), when c = 1. | A776 | Which ordinary differential equation gives the final temperature? | review | L33 p.134 |
| A778 | Boundary conditions | Conditions on the solution at the ends of the region, such as u(0) = 0 and u(L) = 0. | A739 | How do boundary conditions differ from initial conditions? | review | L33 p.134 |
| A779 | Boundary value problem | A differential equation together with boundary conditions. | A778 | What does BVP stand for? | review | L33 p.134 |
| A780 | Deflection of a beam | With small bending, y″ − αy = βx(L − x), where y(x) is how far the beam sags at x. | A779 | What does y(x) stand for in the beam equation? | review | L33 p.134 |
| A781 | Drop a negligible term | If (y′)² is tiny compared with 1, leave it out; the equation becomes linear. | A738 | Why may (y′)² be dropped for a stiff beam? | review | L33 p.134 |
| A782 | Finite difference equation | What a differential equation becomes when each derivative is replaced by a difference formula. | A750 A713 | Turn y″ = 1 into a finite difference equation. | review | L33 p.135 |
| A783 | Nodes | The grid points at which the solution is computed. | A632 | How many nodes do 4 subintervals have? | review | L33 p.135 |
| A784 | Only inner nodes are unknown | With fixed boundary conditions the values at the end nodes are given, so only the inner values are unknown. | A782 A783 A778 | Four subintervals, both ends fixed: how many unknowns? | review | L33 p.135 |
| A785 | A linear BVP gives a linear system | The equations at the inner nodes are linear, and each contains only a node and its two neighbours. | A784 A486 | Where are the nonzero entries in such a matrix? | review | L33 p.136 |
| A786 | Put the ends back | After solving, add the known end values to the solution vector before plotting: `y = [0; y; 0]`. | A784 A087 | Why is `y` two entries too short after `A\b`? | review | L33 p.136 |
| A787 | A numerical method can outlive a formula | A formula can break down (0/0) or lose precision at special values where the finite difference method still works. | A782 A728 | The exact formula divides by T². What happens at T = 0? | review | L33 p.136 |
| A788 | Radiation term | Heat lost by radiation is proportional to u⁴ − u_b⁴, with u_b the temperature of the surroundings. | A775 | Which power of the temperature does radiation use? | review | L34 p.138 |
| A789 | A nonlinear BVP gives a nonlinear system | If the differential equation is nonlinear in u, so are its finite difference equations. | A785 A738 A539 | Can you use `A\b` for an equation with u⁴? | review | L34 p.138 |
| A790 | Relaxation method | Solve each equation for its own uᵢ, then compute new values from the old ones again and again. | A784 A191 | Where do the numbers on the right side come from in each round? | review | L34 p.138 |
| A791 | Relaxation is slow | The number of rounds needed grows like n². | A790 | You double the number of nodes. About how many times more rounds? | review | L34 p.139 |

## Heat in time: explicit method

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A792 | Laplacian | Δu = uₓₓ + u_yy + u_zz. | A472 | What is Δu in two dimensions? | review | L35 p.141 |
| A793 | Heat/diffusion equation | u_t = cΔu, plus a source term g if there is one. | A792 A775 | What does c measure? | review | L35 p.141 |
| A794 | Why heat and chemicals share an equation | Both spread by the nearly random motion of many molecules. | A793 | What do heat conduction and diffusion have in common? | review | L35 p.141 |
| A795 | Parabolic equation | A PDE with one time derivative and second derivatives in space, like the heat equation. | A793 | Which derivatives does a parabolic equation have? | review | L35 p.142 |
| A796 | Grid in space and time | uᵢⱼ approximates u(xᵢ, tⱼ), with xᵢ = ih and h = L/m. | A716 A783 A671 | Which index of uᵢⱼ counts time? | review | L35 p.142 |
| A797 | Explicit method: which differences | A forward difference for u_t and a central difference for uₓₓ, both taken at time tⱼ. | A796 A705 A719 | At which time is uₓₓ taken in the explicit method? | review | L35 p.142 |
| A798 | The number r | r = ck/h². | A796 | You halve h and keep k. What happens to r? | review | L35 p.142 |
| A799 | Explicit step | uᵢ,ⱼ₊₁ = r uᵢ₋₁,ⱼ + (1 − 2r) uᵢ,ⱼ + r uᵢ₊₁,ⱼ. | A797 A798 | Which three old values give one new value? | review | L35 p.142 |
| A800 | Starting profile | u(x, 0) = f(x) gives the values at time 0. | A740 A796 | What must you know at t = 0 to start? | review | L35 p.143 |
| A801 | Variable boundary conditions | The end values are given functions of time: u(0, t) = g₁(t), u(L, t) = g₂(t). | A778 | How do you describe an end that is heated and cooled in turn? | review | L35 p.143 |
| A802 | A constant that keeps the shape | `@(t) 0*t` gives a zero for each entry of `t`; `@(t) 0` gives a single 0. | A145 A172 | Why write `0*t` for the zero function? | review | L35 p.143 |
| A803 | Explicit step as a matrix | With both ends at 0, uⱼ₊₁ = A uⱼ, where A has 1 − 2r on the diagonal and r beside it. | A799 A474 | What stands on the diagonal of A? | review | L36 p.146 |
| A804 | How errors travel | An error E in one step becomes AᵏE after k more steps. | A803 | What happens to an error at each explicit step? | review | L36 p.146 |
| A805 | Unstable method | A method whose errors grow exponentially from step to step. | A804 A577 A574 | The largest \|λ\| is 1.2. What happens to errors? | review | L36 p.146 |
| A806 | Stability of the explicit method | r < 1/2 is safe. | A805 A798 | r = 0.6. Would you trust the explicit method? | review | L36 p.146 |
| A807 | Largest safe time step | k < h²/(2c). | A806 | h = 0.1 and c = 0.5. How large may k be? | review | L36 p.147 |
| A808 | Fine grids are expensive | Halving h forces the explicit method to take time steps four times smaller. | A807 | Why does a finer space grid slow the explicit method so much? | review | L36 p.147 |
| A809 | Errors fade when the method is stable | If all eigenvalues of A have absolute value below 1, AᵏE shrinks to 0. | A804 A806 | What happens to old errors in a stable method? | review | L36 p.147 |
| A810 | Boundary values enter as a vector | With ends that are not 0, uⱼ₊₁ = A uⱼ + r bⱼ, where bⱼ holds the end values in its first and last entries. | A803 A778 | Which entries of bⱼ are not 0? | review | L36 p.147 |

## Heat in time: implicit methods

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A811 | Implicit method: which differences | A backward difference for u_t and a central difference for uₓₓ, both taken at the new time tⱼ₊₁. | A797 A706 | At which time is uₓₓ taken in the implicit method? | review | L37 p.149 |
| A812 | Implicit equation | uᵢ,ⱼ = −r uᵢ₋₁,ⱼ₊₁ + (1 + 2r) uᵢ,ⱼ₊₁ − r uᵢ₊₁,ⱼ₊₁. | A811 A798 | How many unknown new values stand in one equation? | review | L37 p.149 |
| A813 | Implicit step | Solve the linear system B uⱼ₊₁ = uⱼ + r bⱼ₊₁, where B has 1 + 2r on the diagonal and −r beside it. | A812 A810 | What do you do at each implicit time step? | review | L37 p.152 |
| A814 | An implicit step costs more | A linear system has to be solved at each step. | A813 | What is the price of the implicit method? | review | L37 p.152 |
| A815 | The implicit method is always stable | The eigenvalues of B⁻¹ have absolute value below 1 for all r. | A813 A805 A585 | Which limit does stability put on k in the implicit method? | review | L37 p.152 |
| A816 | Error of explicit and implicit methods | Both have total error O(h² + k). | A797 A811 A709 A713 | Which part of the error comes from the time step? | review | L37 p.152 |
| A817 | Stable does not mean accurate | The implicit method allows a large k, but for accuracy k should still be about h². | A815 A816 | Why not take one giant implicit step? | review | L37 p.152 |
| A818 | Crank-Nicolson method | Use a weighted average of uₓₓ at the old and at the new time, with weight λ on the new one. | A797 A811 | Which two methods does Crank-Nicolson blend? | review | L37 p.152 |
| A819 | Crank-Nicolson with λ = ½ | The time difference becomes a central one, so the error is O(h² + k²). | A818 A711 | What does λ = ½ improve? | review | L37 p.152 |
| A820 | Crank-Nicolson allows k about as large as h | With λ = ½ it is always stable, so accuracy alone sets the time step. | A819 A815 | h = 0.01. Which k suits Crank-Nicolson? | review | L37 p.152 |
| A821 | Best λ for a given r | λ = (r − 1/6)/(2r) makes the error O(h⁴ + k²). | A818 | What does the special choice of λ improve? | review | L37 p.152 |
| A822 | Best r as well | With r = √5/10 and that λ the error is O(h⁶). | A821 | Which order does the best choice of r and λ reach? | review | L37 p.152 |
| A823 | Fewer grid points | A method of higher order reaches the same accuracy with far fewer grid points. | A822 A772 | Why bother with the complicated weights? | review | L37 p.152 |

## Insulated ends

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A824 | Insulated boundary | u′(L) = 0 at the insulated end. | A778 | Which condition describes an insulated end? | review | L38 p.153 |
| A825 | What insulation means | No heat flows across the end, so the temperature does not slope there. | A824 | Why is the slope 0 at an insulated end? | review | L38 p.153 |
| A826 | Simple version of insulation | uₙ = uₙ₋₁, from the backward difference. | A824 A710 | Why is uₙ = uₙ₋₁ a poor way to insulate? | review | L38 p.153 |
| A827 | Fictional point | Add a node xₙ₊₁ outside the bar and set uₙ₊₁ = uₙ₋₁; then the central difference at xₙ is 0. | A824 A711 | Which value do you copy to the fictional point? | review | L38 p.153 |
| A828 | Mirror image | An insulated end acts like a joint with a second bar that is the mirror image of the first. | A827 | Why does the point outside get the value of the point inside? | review | L38 p.154 |
| A829 | Grid that straddles the end | Put the first two nodes at −h/2 and h/2 and set u₀ = u₁. | A824 A707 | Where is the insulated end between x₀ and x₁? | review | L38 p.154 |
| A830 | Eliminate the fictional value | Put uₙ₊₁ = uₙ₋₁ into the last equation; the last row then holds 2 and −2. | A827 A785 | What becomes of u₃ − 2u₄ + u₅ when u₅ = u₃? | review | L38 p.155 |
| A831 | Copy after updating | In a time loop, first update the real nodes, then copy the inner value to the fictional point. | A827 A799 | When in the loop do you set the fictional value? | review | L38 p.155 |

## Steady states in two dimensions

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A832 | Elliptic equation | A PDE with second derivatives in space and no time derivative. | A774 | Which derivative is missing in an elliptic equation? | review | L39 p.158 |
| A833 | Laplace's equation | Δu = 0. | A832 A792 | Which equation has no source at all? | review | L39 p.158 |
| A834 | Poisson's equation | Δu = f. | A832 A792 | How does Poisson's equation differ from Laplace's? | review | L39 p.158 |
| A835 | Elliptic equations describe steady states | Steady heat, electric potential, a stretched membrane and steady flow lead to them. | A832 A776 | Name a problem that leads to Laplace's equation. | review | L39 p.158 |
| A836 | Boundary values on a rectangle | For a membrane or a plate, u is given on all four edges. | A778 A685 | What does ∂R mean? | review | L39 p.158 |
| A837 | Five-point equation | (uᵢ₊₁,ⱼ − 2uᵢⱼ + uᵢ₋₁,ⱼ)/h² + (uᵢ,ⱼ₊₁ − 2uᵢⱼ + uᵢ,ⱼ₋₁)/k² = fᵢⱼ. | A834 A719 A671 | Which five nodes meet in one equation? | review | L39 p.158 |
| A838 | Number of unknowns on a rectangle | With given edges there are (m − 1)(n − 1) unknown values and as many equations. | A837 A836 | m = n = 10: how many unknowns? | review | L39 p.159 |
| A839 | Direct method | Stack the columns of (uᵢⱼ) into one long vector u and solve Au = b. | A838 A487 | How does a matrix of unknowns become a vector? | review | L39 p.159 |
| A840 | Drawback of the direct method | A is awkward to set up and very large, though most of its entries are 0. | A839 A490 | How many rows has A for m = n = 101? | review | L39 p.159 |
| A841 | Relaxation on a rectangle | Solve the five-point equation for uᵢⱼ and update each inner value from its four neighbours until nothing changes. | A837 A790 | From which nodes is a new uᵢⱼ computed? | review | L39 p.160 |

## Finite elements

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A842 | Finite differences need a regular grid | They fit rectangles and parts of rectangles. | A782 A837 | Which regions suit finite differences? | review | L41 p.162 |
| A843 | Finite elements fit any shape | The method is built on a triangulation instead of a grid. | A697 A842 | Which method would you choose for a washer? | review | L41 p.162 |
| A844 | Finite element Φⱼ | A function with the value 1 at node j and 0 at all other nodes. | A783 A843 | What is Φ₃ at node 5? | review | L41 p.163 |
| A845 | Shape of a linear element | Φⱼ is linear on each triangle, so its graph is a pyramid with its peak over node j. | A844 | What does the graph of Φⱼ look like? | review | L41 p.163 |
| A846 | Finite element solution | U = C₁Φ₁ + C₂Φ₂ + … + CₙΦₙ. | A844 | What has to be found to know U? | review | L41 p.163 |
| A847 | Cⱼ is the value at node j | U(vⱼ) = Cⱼ. | A846 | Why is U(vⱼ) equal to Cⱼ? | review | L41 p.163 |
| A848 | U is piecewise linear | On each triangle U is linear, so its values at the nodes determine it completely. | A846 A845 | How do you get U between the nodes? | review | L41 p.164 |
| A849 | Boundary nodes are given | With fixed boundary values, Cⱼ = g(vⱼ) at each boundary node. | A847 A778 | Which of the Cⱼ are known from the start? | review | L41 p.164 |
| A850 | Variational principle | The true state of the system is the one with the least internal energy. | — | What does nature minimise in these problems? | review | L42 p.166 |
| A851 | Energy of steady heat | For uₓₓ + u_yy = g: I[u] = ∬ (uₓ² + u_y² + 2gu) dA. | A850 A683 A834 | Which integral does the solution of uₓₓ + u_yy = g minimise? | review | L42 p.166 |
| A852 | Solution means minimiser | u solves the equation exactly when it makes I[u] smallest among functions with the same boundary values. | A851 | How can you find a solution without the differential equation? | review | L42 p.166 |
| A853 | Internal node equations | ∂I[U]/∂Cⱼ = 0 for each inner node j. | A852 A846 A677 | How many equations are there for m inner nodes? | review | L42 p.166 |
| A854 | The node equations are linear | For most applications they form a linear system in the Cⱼ. | A853 A486 | With which tool do you solve the node equations? | review | L42 p.167 |
| A855 | The node equations give a minimum | For most applications their solution is a minimiser and not a maximiser. | A853 | A derivative of 0 could also mean a maximum. Does it here? | review | L42 p.167 |
| A856 | Derivative of U by one coefficient | ∂U/∂Cⱼ = Φⱼ. | A846 A472 | What is left of ΣCⱼΦⱼ after differentiating by C₂? | review | L42 p.167 |
| A857 | The integral splits over the triangles | ∬ over R is the sum of the integrals over the triangles. | A683 A697 | Why can each triangle be treated on its own? | review | L42 p.167 |
| A858 | Slopes are constant on a triangle | On one triangle Φⱼ = a + bx + cy, so its partial derivatives are the numbers b and c. | A845 A472 | What is ∂Φⱼ/∂x on one triangle? | review | L42 p.168 |
| A859 | Integral of a constant | Over a triangle it is the constant times the triangle's area. | A683 | What is ∬ 5 dA over a triangle of area 2? | review | L42 p.168 |
| A860 | Source term by three corners | The integral of gΦⱼ over a triangle with a corner at node j is about g(vⱼ) times a third of the area. | A701 A844 | Why does only one corner count in ∬ gΦⱼ dA? | review | L42 p.168 |

## MIT 18.330: series and big-O

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A861 | Sequence | An infinite list of numbers in a fixed order: a₁, a₂, a₃, … | — | What is a sequence? | review | MIT 18.330 Ch.1 p.1 |
| A862 | Series | An infinite sum: a₁ + a₂ + a₃ + …. | A861 | How does a series differ from a sequence? | review | MIT 18.330 Ch.1 p.1 |
| A863 | Within ε from some point on | A sequence stays ε-close to b if there is an N such that \|aₙ − b\| ≤ ε for all n ≥ N. | A861 | What does N mark in this definition? | review | MIT 18.330 Ch.1 p.2 |
| A864 | Limit of a sequence | aₙ → b means: for each ε > 0, however small, the sequence stays ε-close to b from some point on. | A863 | Which part of the definition says "as close as you like"? | review | MIT 18.330 Ch.1 p.2 |
| A865 | Diverge | A sequence or series diverges when it has no limit. | A864 | Does (−1)ⁿ converge or diverge? | review | MIT 18.330 Ch.1 p.2 |
| A866 | Unbounded sequences diverge | A sequence with arbitrarily large terms has no limit. | A865 | Why does log(n) diverge? | review | MIT 18.330 Ch.1 p.2 |
| A867 | Bounded is not enough | (−1)ⁿ stays between −1 and 1 and still does not converge. | A865 | Name a bounded sequence without a limit. | review | MIT 18.330 Ch.1 p.2 |
| A868 | Partial sum | S_N = a₀ + a₁ + … + a_N, the sum of the terms up to a_N. | A862 | What is S₂ for 1 + 1/2 + 1/4 + …? | review | MIT 18.330 Ch.1 p.2 |
| A869 | Sum of a series | A series converges to b when its partial sums converge to b. | A868 A864 | What has to converge for a series to have a sum? | review | MIT 18.330 Ch.1 p.2 |
| A870 | Proof by induction | Show a claim for the first case, then show that each case implies the next. | — | Which two steps does an induction proof have? | review | MIT 18.330 Ch.1 p.3 |
| A871 | Sum of the infinite geometric series | 1 + x + x² + … = 1/(1 − x) when \|x\| < 1. | A869 A430 | What is 1 + 1/2 + 1/4 + …? | review | MIT 18.330 Ch.1 p.3 |
| A872 | Radius of convergence | The largest R such that the Taylor series around a converges for all x with \|x − a\| < R. | A869 | What is the radius of convergence of 1 + x + x² + …? | review | MIT 18.330 Ch.1 p.3 |
| A873 | Harmonic series | 1 + 1/2 + 1/3 + 1/4 + … diverges, although its terms go to 0. | A869 A865 | Do terms that go to 0 guarantee a finite sum? | review | MIT 18.330 Ch.1 p.3 |
| A874 | Integral test | For a positive falling f, the series Σf(n) converges exactly when the integral of f up to infinity is finite. | A869 A631 A639 | With which integral do you compare 1 + 1/2 + 1/3 + …? | review | MIT 18.330 Ch.1 p.3 |
| A875 | Series of powers 1/n^q | It converges for q > 1 and diverges for q ≤ 1. | A874 | Does Σ1/n² converge? | review | MIT 18.330 Ch.1 p.4 |
| A876 | Absolute convergence | A series converges absolutely when the sum of the absolute values of its terms converges. | A869 | What do you do to each term before testing absolute convergence? | review | MIT 18.330 Ch.1 p.4 |
| A877 | Conditional convergence | The series converges, but not absolutely; plus and minus signs cancel. | A876 | Which kind of convergence has 1 − 1/2 + 1/3 − …? | review | MIT 18.330 Ch.1 p.4 |
| A878 | Alternating series test | If the signs alternate and the sizes of the terms fall steadily to 0, the series converges. | A869 | Which two things must the sizes of the terms do? | review | MIT 18.330 Ch.1 p.5 |
| A879 | Rearranging can change the sum | Putting the terms of a conditionally convergent series in another order may give another sum. | A877 | Why may you not reorder 1 − 1/2 + 1/3 − … freely? | review | MIT 18.330 Ch.1 p.5 |
| A880 | Absolute convergence is the safe zone | An absolutely convergent series may be rearranged like a finite sum. | A876 A879 | When may you rearrange an infinite sum? | review | MIT 18.330 Ch.1 p.5 |
| A881 | Absolute value of a sum | \|Σaₙ\| ≤ Σ\|aₙ\| for an absolutely convergent series. | A876 | Which is larger: \|3 − 5\| or \|3\| + \|−5\|? | review | MIT 18.330 Ch.1 p.6 |
| A882 | Swapping two sums | ΣΣ may be summed in either order when it converges absolutely. | A880 | When may you swap two infinite sums? | review | MIT 18.330 Ch.1 p.6 |
| A883 | Fubini's theorem | Two integrals may be swapped when the integral of the absolute value is finite. | A882 A684 | What must be finite before you swap two integrals? | review | MIT 18.330 Ch.1 p.6 |
| A884 | Big O | fₙ = O(gₙ): there is a constant C with \|fₙ\| ≤ C\|gₙ\|. | A861 | Is n² = O(n³)? | review | MIT 18.330 Ch.1 p.7 |
| A885 | Little o | fₙ = o(gₙ): the quotient fₙ/gₙ goes to 0. | A884 A864 | Is n² = o(n²)? | review | MIT 18.330 Ch.1 p.7 |
| A886 | Big Theta | fₙ = Θ(gₙ): each is O of the other, so they grow equally fast. | A884 | Is n/(n + 2) = Θ((n + 1)/n)? | review | MIT 18.330 Ch.1 p.7 |
| A887 | Exponentials beat powers | nᵃ = o(e^(bn)) for all a > 0 and b > 0. | A885 | Which grows faster: n¹⁰⁰ or e^(0.01n)? | review | MIT 18.330 Ch.1 p.7 |
| A888 | As h → 0 the order turns around | For small h the higher power is the smaller one: h³ = o(h²). | A885 A663 | Which is smaller for tiny h: h² or h³? | review | MIT 18.330 Ch.1 p.7 |
| A889 | A big O has a limit in mind | O and o only mean something together with a limit such as n → ∞ or h → 0. | A884 A888 | Is h² = O(h³)? What must you ask first? | review | MIT 18.330 Ch.1 p.7 |
| A890 | Where big O is used | For errors that shrink with h and for running times that grow with n. | A884 | Name two things described by big O. | review | MIT 18.330 Ch.1 p.7 |

## MIT 18.330: integrals and derivatives from samples

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A891 | Quadrature | An approximation of an integral by a weighted sum of values of f on a grid. | A633 | What is another word for a numerical integration rule? | review | MIT 18.330 Ch.2 p.1 |
| A892 | Taylor series | f(x) = Σ f⁽ⁿ⁾(a)(x − a)ⁿ/n!, for a function with infinitely many derivatives whose series converges to it. | A862 A405 | What is the coefficient of (x − a)² in a Taylor series? | review | MIT 18.330 Ch.2 p.2 |
| A893 | Factorial | n! = n · (n − 1) · … · 2 · 1. | — | What is 4!? | review | MIT 18.330 Ch.2 p.2 |
| A894 | Taylor polynomial with remainder | Stop after the power N − 1; the rest is exactly f⁽ᴺ⁾(y)(x − a)ᴺ/N! for some y between a and x. | A892 A708 | What does the unknown y do in the remainder? | review | MIT 18.330 Ch.2 p.2 |
| A895 | Size of the remainder | The remainder is O(\|x − a\|ᴺ) as x → a. | A894 A884 | You stop a Taylor expansion after the x² term. How large is the rest? | review | MIT 18.330 Ch.2 p.3 |
| A896 | The finite formula needs only N derivatives | Taylor's formula with remainder holds even when the infinite series diverges. | A894 A865 | Which is safer to use in a proof: the series or the finite formula? | review | MIT 18.330 Ch.2 p.3 |
| A897 | Rectangle error in one subinterval | Over one subinterval of length h the left rectangle is off by O(h²). | A634 A895 | What does one rectangle get wrong? | review | MIT 18.330 Ch.2 p.3 |
| A898 | Local errors add up | About 1/h subintervals each contribute O(hᵖ⁺¹), so the total error is O(hᵖ). | A897 A760 | The error per piece is O(h³). What is the error of the whole integral? | review | MIT 18.330 Ch.2 p.4 |
| A899 | Rectangle rule has order 1 | The left or right sum has total error O(h). | A898 A663 | You halve h in the left sum. What happens to the error? | review | MIT 18.330 Ch.2 p.4 |
| A900 | Method of order p | A method whose error is O(hᵖ). | A663 | The error is O(h). Which order is that? | review | MIT 18.330 Ch.2 p.4 |
| A901 | Differences are exact for low powers | The central difference and the second difference make no error on parabolas. | A711 A713 | What is the central difference of x² at x = 3 with h = 1? | review | MIT 18.330 Ch.2 p.7 |
| A902 | Second difference as a difference of differences | The forward difference of the backward difference gives (uⱼ₊₁ − 2uⱼ + uⱼ₋₁)/h². | A705 A706 A713 | How do you get the second difference from two first differences? | review | MIT 18.330 Ch.2 p.7 |
| A903 | Error of the second difference | O(h²) when u has four derivatives. | A713 A894 | How many derivatives does the O(h²) for u″ need? | review | MIT 18.330 Ch.2 p.7 |
| A904 | Order promised, order seen | If u has too few derivatives, a method reaches a lower order than advertised. | A900 | Why may a second-order method behave like a first-order one? | review | MIT 18.330 Ch.2 p.7 |
| A905 | One-sided formulas at the edge | At the edge of a grid, use a formula with neighbours on one side only. | A712 | Why can you not center a difference at the last point? | review | MIT 18.330 Ch.2 p.8 |

## MIT 18.330: polynomial interpolation

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A906 | Interpolation problem | Given N + 1 points, find a polynomial of degree at most N whose graph passes through all of them. | A597 A600 | Which degree do you need for 4 points? | review | MIT 18.330 Ch.3 p.1 |
| A907 | Too low a degree | A polynomial of degree below N cannot in general pass through N + 1 points. | A906 A603 | Can a line pass through any 3 points? | review | MIT 18.330 Ch.3 p.1 |
| A908 | Vandermonde matrix | The matrix with entries xⱼⁿ; solving Va = y gives the coefficients of the interpolating polynomial. | A599 A598 | What stands in the row of V that belongs to xⱼ = 2? | review | MIT 18.330 Ch.3 p.2 |
| A909 | Interpolation error | The difference f(x) − p(x) between the function and its interpolant. | A597 A421 | What is the interpolation error at a grid point? | review | MIT 18.330 Ch.3 p.2 |
| A910 | Maximum norm of a function | ‖f‖∞ is the largest \|f(x)\| on the interval. | A478 | What is ‖sin‖∞? | review | MIT 18.330 Ch.3 p.2 |
| A911 | Lagrange polynomial Lₖ | The polynomial of degree N that is 1 at xₖ and 0 at all other grid points. | A906 | What is L₂(x₃)? | review | MIT 18.330 Ch.3 p.3 |
| A912 | Formula for Lₖ | Lₖ(x) is the product of (x − xⱼ)/(xₖ − xⱼ) over all j ≠ k. | A911 | Write L₀ for the points 0 and 1. | review | MIT 18.330 Ch.3 p.3 |
| A913 | A root gives a factor | If a polynomial is 0 at x = r, it can be divided by (x − r). | A404 | p(3) = 0. Which factor does p have? | review | MIT 18.330 Ch.3 p.3 |
| A914 | Lagrange interpolation formula | p(x) = y₀L₀(x) + y₁L₁(x) + … + y_N L_N(x). | A911 | Which numbers multiply the Lagrange polynomials? | review | MIT 18.330 Ch.3 p.4 |
| A915 | Interpolating polynomial is unique | Two polynomials of degree N through the same N + 1 points differ by one with N + 1 roots, so they are equal. | A914 A916 | Can two parabolas share three points? | review | MIT 18.330 Ch.3 p.4 |
| A916 | Number of roots of a polynomial | A polynomial of degree N that is not zero everywhere has at most N roots. | A404 | How many roots can a cubic have? | review | MIT 18.330 Ch.3 p.4 |
| A917 | Node polynomial π | π(x) = (x − x₀)(x − x₁)…(x − x_N), which is 0 at each grid point. | A913 | Where is π(x) equal to 0? | review | MIT 18.330 Ch.3 p.5 |
| A918 | Error formula of interpolation | f(x) − p(x) = f⁽ᴺ⁺¹⁾(ξ) π(x)/(N + 1)! for some ξ in the interval. | A909 A917 A893 | Which three factors make up the interpolation error? | review | MIT 18.330 Ch.3 p.5 |
| A919 | What makes interpolation good | A smooth f, many points close together, and an x where π(x) is small. | A918 | Where between the points is the interpolant best? | review | MIT 18.330 Ch.3 p.6 |
| A920 | Runge phenomenon | With evenly spaced points, polynomials of rising degree can swing ever more wildly near the ends of the interval. | A606 A917 | Where does a high-degree interpolant go wrong first? | review | MIT 18.330 Ch.3 p.6 |
| A921 | The interval matters | The same function may be interpolated well on a short interval and badly on a long one. | A920 | Name a cure for the Runge phenomenon that changes the interval. | review | MIT 18.330 Ch.3 p.6 |
| A922 | Quadrature rules from interpolants | Integrate the interpolating polynomial instead of the function. | A891 A914 | How do you invent an integration rule? | review | MIT 18.330 Ch.3 p.7 |
| A923 | Trapezoid rule from a line | Integrating the line through (0, u(0)) and (h, u(h)) gives h(u(0) + u(h))/2, with error O(h³). | A922 A641 | Which interpolant gives the trapezoid rule? | review | MIT 18.330 Ch.3 p.7 |
| A924 | Simpson's rule from a parabola | Integrating the parabola through −h, 0, h gives (h/3)(u(−h) + 4u(0) + u(h)). | A922 A657 | Which interpolant gives the weights 1, 4, 1? | review | MIT 18.330 Ch.3 p.8 |
| A925 | Simpson's error in one piece | O(h⁵) over one pair of subintervals, so O(h⁴) in total. | A924 A898 A665 | Why is Simpson one order better than its parabola suggests? | review | MIT 18.330 Ch.3 p.8 |
| A926 | Newton-Cotes rules | Integration rules from polynomials of higher degree on evenly spaced points. | A922 | To which family do the trapezoid rule and Simpson's rule belong? | review | MIT 18.330 Ch.3 p.9 |
| A927 | High Newton-Cotes rules are bad | The Runge phenomenon returns, and negative weights magnify errors in the data. | A926 A920 | Why does nobody use a 12-point Newton-Cotes rule? | review | MIT 18.330 Ch.3 p.9 |
| A928 | Difference formulas from interpolants | Differentiate the interpolating polynomial instead of the function. | A914 A705 | How do you invent a formula for f′? | review | MIT 18.330 Ch.2 p.8 |
| A929 | Forward difference from a line | The slope of the line through (0, u(0)) and (h, u(h)) is the forward difference. | A928 | Which interpolant gives the forward difference? | review | MIT 18.330 Ch.3 p.9 |
| A930 | Central difference from a parabola | The slope at 0 of the parabola through −h, 0, h is the central difference. | A928 A707 | What happens to u(0) in that slope? | review | MIT 18.330 Ch.3 p.9 |
| A931 | One-sided difference of order 2 | u′(0) ≈ (−3u(0) + 4u(h) − u(2h))/(2h). | A928 A905 | Which weights give a second-order derivative at the left end? | review | MIT 18.330 Ch.3 p.10 |
| A932 | Order from the degree | Differentiating a polynomial interpolant of degree N gives an error O(hᴺ). | A928 A918 | Which order does a parabola give for u′? | review | MIT 18.330 Ch.3 p.10 |

## MIT 18.330: splines in depth

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A933 | Why use pieces | Low-degree polynomials on many short subintervals avoid the Runge phenomenon. | A607 A920 | What do you gain by using many short pieces? | review | MIT 18.330 Ch.3 p.10 |
| A934 | The price of pieces | At the joints the interpolant loses some derivatives. | A933 | What is lost where two pieces meet? | review | MIT 18.330 Ch.3 p.10 |
| A935 | Smoothness Cᵏ | A function is Cᵏ when its first k derivatives exist and are continuous. | A405 A431 | Is \|x\| a C¹ function? | review | MIT 18.330 Ch.3 p.11 |
| A936 | Smoothness of a spline | Pieces of degree n can join with at most n − 1 continuous derivatives. | A935 A934 | Up to which derivative can cubic pieces join smoothly? | review | MIT 18.330 Ch.3 p.11 |
| A937 | Error of a linear spline | At most h²/8 times the largest \|f″\|. | A608 A918 | You halve h in a linear spline. What happens to the error? | review | MIT 18.330 Ch.3 p.11 |
| A938 | Tent function | The piecewise linear function that is 1 at one node and 0 at all others. | A608 | What does the graph of a tent function look like? | review | MIT 18.330 Ch.3 p.12 |
| A939 | Linear spline as a sum of tents | s(x) = Σ f(xₖ)φₖ(x), where φₖ is the tent at xₖ. | A938 | Which number multiplies the tent at xₖ? | review | MIT 18.330 Ch.3 p.12 |
| A940 | Counting a cubic spline | N pieces have 4N unknowns; passing through the points and joining smoothly gives 4N − 2 equations. | A611 A612 A613 | How many conditions are missing for a cubic spline? | review | MIT 18.330 Ch.3 p.13 |
| A941 | Periodic spline | Slope and second derivative at the right end equal those at the left end. | A614 | Which end conditions suit a closed curve? | review | MIT 18.330 Ch.3 p.13 |
| A942 | Spline unknowns σⱼ | Take the second derivatives σⱼ = s″(xⱼ) at the nodes as the unknowns. | A618 A610 | Why is s″ a straight line on each piece? | review | MIT 18.330 Ch.3 p.13 |
| A943 | The spline system is tridiagonal | Each equation contains only σⱼ₋₁, σⱼ and σⱼ₊₁, so elimination is fast. | A942 A490 | How many unknowns stand in one spline equation? | review | MIT 18.330 Ch.3 p.14 |
| A944 | Diagonally dominant matrix | In each row the diagonal entry is larger in size than the sum of the sizes of the others. | A009 | Is [3 1; 1 2] diagonally dominant? | review | MIT 18.330 Ch.3 p.14 |
| A945 | Diagonal dominance means invertible | A diagonally dominant matrix always has an inverse. | A944 A054 | Why does the spline system always have one solution? | review | MIT 18.330 Ch.3 p.14 |
| A946 | Error of a cubic spline | O(h⁴), away from the ends. | A610 A900 | Which order does a cubic spline reach? | review | MIT 18.330 Ch.3 p.14 |
| A947 | Cubic B-spline | A bell-shaped C² cubic spline that is 0 outside four neighbouring subintervals. | A610 A935 | Over how many subintervals does a cubic B-spline stretch? | review | MIT 18.330 Ch.3 p.15 |
| A948 | Cubic splines need a system | The value of a B-spline is not 0 at neighbouring nodes, so the coefficients come from a linear system. | A947 A618 | Why is cₖ not simply f(xₖ) for B-splines? | review | MIT 18.330 Ch.3 p.15 |
| A949 | One change moves the whole spline | Changing one data point changes a cubic spline everywhere. | A948 | You correct one data point. What must be recomputed? | review | MIT 18.330 Ch.3 p.15 |
| A950 | Convolution | (f ∗ g)(x) = ∫ f(y) g(x − y) dy. | A631 | Which function is reversed and shifted in a convolution? | review | MIT 18.330 Ch.3 p.15 |

## MIT 18.330: solving equations and minimising

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A951 | An equation as a root problem | g(x) = h(x) is the same as f(x) = 0 with f = g − h. | A404 | Turn cos x = x into a root problem. | review | MIT 18.330 Ch.4 p.1 |
| A952 | Bisection gives one binary digit per step | Each halving fixes one more digit of the root in base 2. | A437 | How many steps give about 3 decimal digits? | review | MIT 18.330 Ch.4 p.2 |
| A953 | Newton as a tangent | xₙ₊₁ is the place where the tangent at xₙ crosses the x-axis. | A412 A411 | What does one Newton step look like in a picture? | review | MIT 18.330 Ch.4 p.2 |
| A954 | Quadratic convergence | \|Eₙ₊₁\| ≤ C\|Eₙ\|²: the new error is about the square of the old one. | A421 | The error is 10⁻³. About what is it one Newton step later? | review | MIT 18.330 Ch.4 p.3 |
| A955 | Why Newton converges quadratically | Subtracting the Newton equation from the Taylor formula leaves Eₙ₊₁ = ½(f″(ξ)/f′(xₙ))Eₙ². | A954 A894 A412 | Which derivative ratio controls Newton's speed? | review | MIT 18.330 Ch.4 p.3 |
| A956 | Linear convergence | \|Eₙ₊₁\| ≤ c\|Eₙ\| with c < 1: the error shrinks by a fixed factor. | A421 | By which factor does bisection shrink the error? | review | MIT 18.330 Ch.4 p.3 |
| A957 | Close enough for Newton | Newton converges when \|C E₀\| < 1. | A955 A414 | What must the first error satisfy? | review | MIT 18.330 Ch.4 p.3 |
| A958 | Newton can fly away | Where f′ is near 0 the tangent is almost flat, and the next guess lands far off. | A953 A418 | Why does Newton on atan(x) fail from a far start? | review | MIT 18.330 Ch.4 p.3 |
| A959 | Divided difference | f[a, b] = (f(b) − f(a))/(b − a), the slope of the secant line. | A445 | What replaces f′ in the secant method? | review | MIT 18.330 Ch.4 p.4 |
| A960 | Secant costs one new value per step | f(xₙ₋₁) is already known, so only f(xₙ) has to be computed. | A446 | How many new values of f does a secant step need? | review | MIT 18.330 Ch.4 p.4 |
| A961 | Error of a secant step | \|Eₙ₊₁\| ≤ C\|Eₙ\|\|Eₙ₋₁\|. | A446 A918 | Which two old errors decide the new one? | review | MIT 18.330 Ch.4 p.5 |
| A962 | Speed of the secant method | Its order is (1 + √5)/2 ≈ 1.618, between linear and quadratic. | A961 A954 A956 | From which equation does 1.618 come? | review | MIT 18.330 Ch.4 p.5 |
| A963 | Local minimum | F(x*) ≤ F(y) for all y near x*. | A677 | Can a function have several local minima? | review | MIT 18.330 Ch.4 p.7 |
| A964 | Global minimum | F(x*) ≤ F(y) for all y. | A963 | Is each local minimum a global one? | review | MIT 18.330 Ch.4 p.7 |
| A965 | Argument of the minimum | The place x* where the smallest value is reached, not the value itself. | A963 | F(x) = (x − 2)² + 5: minimum value and argument? | review | MIT 18.330 Ch.4 p.7 |
| A966 | Maximise by minimising | The maximum of F is at the minimum of −F. | A963 | How do you use a minimiser to find a maximum? | review | MIT 18.330 Ch.4 p.7 |
| A967 | Second derivative test | F′(x) = 0 and F″(x) > 0 guarantee a local minimum. | A963 A405 | F′ = 0 and F″ < 0: what is it? | review | MIT 18.330 Ch.4 p.7 |
| A968 | Newton for a minimum | xₙ₊₁ = xₙ − F′(xₙ)/F″(xₙ), which is Newton's method on F′. | A412 A406 | To which function do you apply Newton to minimise F? | review | MIT 18.330 Ch.4 p.7 |
| A969 | Hessian matrix | The matrix of all second partial derivatives of F. | A472 A542 | Which entry stands in row 1, column 2 of the Hessian? | review | MIT 18.330 Ch.4 p.8 |
| A970 | Newton descent in several variables | xₙ₊₁ = xₙ − (Hessian)⁻¹∇F(xₙ). | A968 A969 A544 | What takes the place of 1/F″? | review | MIT 18.330 Ch.4 p.8 |
| A971 | Newton or gradient descent | Gradient descent is slower but works from more starting points. | A970 A682 | Which method would you start with, far from the minimum? | review | MIT 18.330 Ch.4 p.8 |
| A972 | Newton solves a quadratic in one step | If F is quadratic, one Newton step lands on the minimum. | A968 | How many Newton steps does (x − 3)² need? | review | MIT 18.330 Ch.4 p.8 |
| A973 | Inverse of a 2 × 2 matrix | [a b; c d]⁻¹ = [d −b; −c a]/(ad − bc). | A053 A547 | Which entries swap places? | review | MIT 18.330 Ch.4 p.7 |
| A974 | Fixed-point iteration | To solve x = φ(x), compute xₖ₊₁ = φ(xₖ) again and again. | A410 | Write Newton's method as a fixed-point iteration. | review | MIT 18.330 problem set 4 |

## MIT 18.330: initial value problems

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A975 | A solution need not be unique | y′ = √y with y(0) = 0 has infinitely many solutions. | A742 | Name two solutions of y′ = √y, y(0) = 0. | review | MIT 18.330 Ch.5 p.2 |
| A976 | Blow-up | A solution can run off to infinity at a finite time, as 1/(1 − t) does at t = 1. | A739 | When does the solution of y′ = y², y(0) = 1 blow up? | review | MIT 18.330 Ch.5 p.2 |
| A977 | Separation of variables | For y′ = g(t)h(y): bring all y to one side and all t to the other, then integrate both sides. | A734 A466 | Separate y′ = y² . | review | MIT 18.330 Ch.5 p.1 |
| A978 | Lipschitz condition | \|f(t, u) − f(t, v)\| ≤ L\|u − v\| for one fixed L. | A421 | Why is √y not Lipschitz near y = 0? | review | MIT 18.330 Ch.5 p.2 |
| A979 | Picard's theorem | If f is continuous, bounded and Lipschitz in y, then y′ = f(t, y), y(0) = y₀ has exactly one solution, at least for a short time. | A978 A742 A431 | Which condition rules out two solutions? | review | MIT 18.330 Ch.5 p.2 |
| A980 | Backward Euler | yₙ₊₁ = yₙ + h f(tₙ₊₁, yₙ₊₁). | A751 A706 | Where does backward Euler evaluate the slope? | review | MIT 18.330 Ch.5 p.3 |
| A981 | Implicit method for an IVP | The unknown yₙ₊₁ stands on both sides, so an equation has to be solved at each step. | A980 A404 | What extra work does an implicit step need? | review | MIT 18.330 Ch.5 p.3 |
| A982 | Trapezoidal method for an IVP | yₙ₊₁ = yₙ + (h/2)(f(tₙ, yₙ) + f(tₙ₊₁, yₙ₊₁)). | A980 A640 | Which two slopes does the trapezoidal method average? | review | MIT 18.330 Ch.5 p.4 |
| A983 | Predictor-corrector | First guess yₙ₊₁ with Euler, then use the guess to compute a better value. | A755 A982 | Which method plays the predictor in improved Euler? | review | MIT 18.330 Ch.5 p.4 |
| A984 | Multistep method | Uses several older values yₙ, yₙ₋₁, … and needs a constant h. | A751 | What does a two-step method have to remember? | review | MIT 18.330 Ch.5 p.4 |
| A985 | Convergent method | The computed solution tends to the true one as h → 0. | A759 A864 | What does convergence say about small h? | review | MIT 18.330 Ch.5 p.5 |
| A986 | Stable for changed starting values | A small change of y₀ changes the computed values by at most a fixed multiple of it, whatever h is. | A742 | What may a stable method not do with a small starting error? | review | MIT 18.330 Ch.5 p.5 |
| A987 | Local error by trying the true solution | Put the true solution into one step of the method and see how far off the result is. | A758 | What do you put into the formula to find the local error? | review | MIT 18.330 Ch.5 p.5 |
| A988 | Consistent method | The local error shrinks faster than h. | A987 A885 | What is the least you ask of a local error? | review | MIT 18.330 Ch.5 p.5 |
| A989 | Order from the local error | Local error O(hᵖ⁺¹) means order p. | A760 A763 A987 | The local error is O(h³). Which order has the method? | review | MIT 18.330 Ch.5 p.5 |
| A990 | Multistep methods need stability too | For one-step methods consistency gives convergence; multistep methods must also be stable. | A984 A986 A988 | For which methods is a small local error not enough? | review | MIT 18.330 Ch.5 p.6 |
| A991 | Test equation | y′ = λy, with solution y₀e^(λt); it shows how a method treats growth and decay. | A739 | What is the solution of y′ = −3y, y(0) = 2? | review | MIT 18.330 Ch.5 p.6 |
| A992 | λ stands for ∂f/∂y | Near a point, y′ = f(t, y) behaves like the test equation with λ = ∂f/∂y. | A991 A411 | What is λ for y′ = −y² at y = 100? | review | MIT 18.330 Ch.5 p.6 |
| A993 | Linearly stable method | Its values for y′ = λy tend to 0. | A991 | What should a method do when λ = −5? | review | MIT 18.330 Ch.5 p.7 |
| A994 | The test equation decays for Re λ < 0 | e^(λt) → 0 exactly when the real part of λ is negative. | A991 A023 | Does y′ = (−1 + 10i)y decay? | review | MIT 18.330 Ch.5 p.7 |
| A995 | Euler on the test equation | yₙ₊₁ = (1 + hλ)yₙ, stable when \|1 + hλ\| < 1. | A751 A993 | λ = −10: for which h is Euler stable? | review | MIT 18.330 Ch.5 p.7 |
| A996 | Stability region of Euler | The disk of radius 1 around −1 in the plane of hλ. | A995 A025 | Is hλ = −2.5 inside Euler's disk? | review | MIT 18.330 Ch.5 p.7 |
| A997 | Backward Euler on the test equation | yₙ₊₁ = yₙ/(1 − hλ), stable when \|1 − hλ\| > 1. | A980 A993 | λ = −10 and h = 1: what is the factor per step? | review | MIT 18.330 Ch.5 p.7 |
| A998 | Conditionally stable | Stable only when h is small enough. | A995 | Which kind of stability has Euler's method? | review | MIT 18.330 Ch.5 p.7 |
| A999 | Unconditionally stable | Stable for each h whenever the true solution decays. | A997 A994 | Which Euler method lets you take large steps? | review | MIT 18.330 Ch.5 p.7 |
| A1000 | Trapezoidal method is unconditionally stable | Its factor (1 + hλ/2)/(1 − hλ/2) is below 1 in size exactly when Re λ < 0. | A982 A999 | For which λ is the trapezoidal method stable? | review | MIT 18.330 Ch.5 p.8 |
| A1001 | Explicit methods have a step limit | Explicit one-step methods are stable at best for small h; well-chosen implicit ones have no limit. | A998 A999 | Which family can never be unconditionally stable? | review | MIT 18.330 Ch.5 p.8 |
| A1002 | Stability of a system | Check hλ for each eigenvalue λ of the matrix of partial derivatives of f. | A992 A542 A065 | How many values of λ must you check for a 3 × 3 system? | review | MIT 18.330 Ch.5 p.8 |
| A1003 | Matrix exponential | The system ẏ = Ay has the solution e^(tA) y(0). | A991 A474 | What takes the place of e^(λt) for a system? | review | MIT 18.330 Ch.5 p.8 |
| A1004 | A system decays when all Re λ < 0 | All solutions of ẏ = Ay go to 0 exactly when each eigenvalue has a negative real part. | A1003 A994 | Eigenvalues −1 and 2: does each solution decay? | review | MIT 18.330 Ch.5 p.8 |
| A1005 | Stiff problem | Some λ has a very large negative real part, so an explicit method needs tiny steps although that part dies out at once. | A996 A998 | Why is y′ = −1000y hard for Euler's method? | review | MIT 18.330 Ch.5 p.9 |
| A1006 | Implicit methods for stiff problems | Their stability does not limit h, so h can be chosen for accuracy alone. | A1005 A999 | Which kind of method do you choose for a stiff problem? | review | MIT 18.330 Ch.5 p.9 |
| A1007 | Deferred correction | Solve, interpolate, solve an equation for the remaining error, add it, and repeat. | A748 A914 | What is computed in the second round? | review | MIT 18.330 Ch.5 p.9 |

## MIT 18.330: boundary value problems and matrix facts

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A1008 | Dirichlet condition | The value of u is given at the end. | A778 | Is u(0) = 3 Dirichlet or Neumann? | review | MIT 18.330 Ch.5 p.10 |
| A1009 | Neumann condition | The derivative of u is given at the end. | A778 | Is an insulated end Dirichlet or Neumann? | review | MIT 18.330 Ch.5 p.10 |
| A1010 | Periodic condition | The two ends are treated as the same point, so u(0) = u(1). | A778 | Which condition fits a closed ring? | review | MIT 18.330 Ch.5 p.10 |
| A1011 | −u″ = f as a hanging bar | u is the displacement of an elastic bar and f the force on it. | A779 | What does u′ measure in the bar? | review | MIT 18.330 Ch.5 p.10 |
| A1012 | Shooting method | Guess the starting slope s, solve the initial value problem, and adjust s until the far end is right. | A779 A742 | What do you guess in the shooting method? | review | MIT 18.330 Ch.5 p.10 |
| A1013 | Shooting is root finding | The right s solves u(1; s) − b = 0, for example by the secant method. | A1012 A446 | Which method adjusts s without a derivative? | review | MIT 18.330 Ch.5 p.11 |
| A1014 | Shooting works only for ODEs | Partial differential equations need another method, such as finite differences. | A1012 A774 | Why is shooting no use for the heat equation? | review | MIT 18.330 Ch.5 p.11 |
| A1015 | Matrix K of the second difference | (1/h²) times the matrix with 2 on the diagonal and −1 beside it. | A785 A713 | What stands beside the diagonal of K? | review | MIT 18.330 Ch.5 p.11 |
| A1016 | Given end values move to the right | With u(0) = a, the value a/h² is added to the first entry of F, and K stays the same. | A1015 A1008 | Where does a boundary value a go in KU = F? | review | MIT 18.330 Ch.5 p.12 |
| A1017 | Local truncation error of KU = F | τ in Ku = F + τ, where u holds the true values. | A1015 A987 | How large is τ for the second difference? | review | MIT 18.330 Ch.5 p.12 |
| A1018 | Error equation | Ke = τ, with e = u − U, so e = K⁻¹τ. | A1017 A477 | Which matrix turns τ into the error? | review | MIT 18.330 Ch.5 p.12 |
| A1019 | Matrix 2-norm | ‖A‖₂ is the largest value of ‖Ax‖/‖x‖, the greatest stretch. | A481 A480 | A doubles one direction and halves another. What is ‖A‖₂? | review | MIT 18.330 Ch.5 p.13 |
| A1020 | Symmetric matrix splits as VΛVᵀ | The columns of V are orthonormal eigenvectors and Λ holds the eigenvalues on its diagonal. | A560 A561 A060 | What stands on the diagonal of Λ? | review | MIT 18.330 Ch.5 p.13 |
| A1021 | Rotations keep length | ‖Vx‖ = ‖x‖ when VᵀV = I. | A056 A478 | What does an orthogonal matrix do to the length of a vector? | review | MIT 18.330 Ch.5 p.14 |
| A1022 | 2-norm of a symmetric matrix | The largest absolute value of an eigenvalue. | A1019 A1020 A1021 | Eigenvalues 3 and −5: what is ‖A‖₂? | review | MIT 18.330 Ch.5 p.13 |
| A1023 | 2-norm of any matrix | Its largest singular value. | A1019 A341 | Which numbers replace eigenvalues when A is not symmetric? | review | MIT 18.330 Ch.5 p.14 |
| A1024 | Function of a symmetric matrix | f(A) = V f(Λ) Vᵀ: the eigenvectors stay and f is applied to each eigenvalue. | A1020 | A has eigenvalue 3. Which eigenvalue has A²? | review | MIT 18.330 Ch.5 p.14 |
| A1025 | Nullspace | All vectors v with Av = 0. | A503 | Which vector is in each nullspace? | review | MIT 18.330 Ch.5 p.15 |
| A1026 | Nullspace and eigenvalue 0 | The nullspace is the eigenspace of the eigenvalue 0. | A1025 A387 A070 | A is singular. Which number is an eigenvalue? | review | MIT 18.330 Ch.5 p.15 |
| A1027 | When a singular symmetric system has a solution | Ax = b can be solved only if b is perpendicular to the nullspace of A. | A1025 A508 A058 | The nullspace is spanned by (1, 1). Can b = (1, 0) be reached? | review | MIT 18.330 Ch.5 p.15 |
| A1028 | Add anything from the nullspace | If x solves Ax = b, so does x + v for each v in the nullspace. | A1025 | Why does a solvable singular system have infinitely many solutions? | review | MIT 18.330 Ch.5 p.15 |
| A1029 | Solve with eigenvectors | For symmetric invertible A: x = Σ (vⱼᵀb/λⱼ) vⱼ. | A1020 | What goes wrong in this formula when some λⱼ = 0? | review | MIT 18.330 Ch.5 p.16 |
| A1030 | Stability of KU = F | ‖K⁻¹‖ = 1/(smallest eigenvalue), and it stays below a fixed bound as h → 0. | A1022 A585 A1018 | Why does a tiny eigenvalue of K make the error large? | review | MIT 18.330 Ch.5 p.16 |
| A1031 | Norm with h in it | ‖τ‖ = √(h Σ τᵢ²), so that more grid points do not make the norm grow by themselves. | A478 A633 | Why is h put under the root? | review | MIT 18.330 Ch.5 p.17 |
| A1032 | Eigenvectors of K are sines | The n-th eigenvector has the entries sin(nπjh). | A1015 A569 | Which curve do you see when you plot an eigenvector of K? | review | MIT 18.330 Ch.5 p.17 |
| A1033 | Eigenvalues of K | λₙ = (4/h²) sin²(nπh/2). | A1032 | Towards which number does the smallest eigenvalue go as h → 0? | review | MIT 18.330 Ch.5 p.17 |
| A1034 | Consistency and stability give convergence | A small local error together with a bounded K⁻¹ gives a small actual error. | A1030 A1017 | Which two facts prove that a finite difference method works? | review | MIT 18.330 Ch.5 p.18 |
| A1035 | A poor boundary formula spoils the rest | A first-order formula at one end makes the whole solution first-order. | A1009 A826 | The inside is O(h²), one end O(h). What is the total? | review | MIT 18.330 Ch.5 p.18 |
| A1036 | Ghost node | For u′(0) = a: add a point x₋₁, write (U₁ − U₋₁)/(2h) = a, and use the difference equation at x₀ too. | A827 A1009 | Which two extra equations come with a ghost node? | review | MIT 18.330 Ch.5 p.18 |
| A1037 | Neumann problem: solutions differ by a constant | If both ends have a given slope, u + c solves the problem whenever u does. | A1009 A1028 | Why can u not be unique when only slopes are given? | review | MIT 18.330 Ch.5 p.19 |
| A1038 | Neumann problem: balance condition | −u″ = f with slope 0 at both ends has a solution only if ∫ f dx = 0. | A1037 A1027 | A bar insulated at both ends is heated steadily. Can it reach a steady state? | review | MIT 18.330 Ch.5 p.19 |
| A1039 | Circulant matrix | Each row is the row above shifted by one place; it appears with periodic conditions. | A1010 A1015 | What stands in the corners of the periodic matrix? | review | MIT 18.330 Ch.5 p.19 |
| A1040 | Eigenvectors of a circulant matrix | The Fourier vectors with entries e^(2πijn/N). | A1039 A558 | Which waves are eigenvectors of each circulant matrix? | review | MIT 18.330 Ch.5 p.19 |
| A1041 | Dot product of complex vectors | x*y = Σ x̄ⱼ yⱼ: the first vector is conjugated. | A018 A026 | What is the dot product of (i) with itself? | review | MIT 18.330 Ch.5 p.19 |

## MIT 18.330: Fourier transforms

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A1042 | Integrable function | ∫ \|f(x)\| dx over the whole line is finite; one writes f ∈ L¹. | A631 | Is the constant function 1 integrable over ℝ? | review | MIT 18.330 Ch.6 p.1 |
| A1043 | Wavenumber k | How fast the wave e^(ikx) oscillates: its period is 2π/k. | A558 | What is the period of e^(4ix)? | review | MIT 18.330 Ch.6 p.1 |
| A1044 | Fourier transform | f̂(k) = ∫ e^(−ikx) f(x) dx over the whole line. | A1042 A1043 | What does f̂(k) measure? | review | MIT 18.330 Ch.6 p.2 |
| A1045 | Inverse Fourier transform | f(x) = (1/2π) ∫ e^(ikx) f̂(k) dk. | A1044 | How do you put a function together again from its waves? | review | MIT 18.330 Ch.6 p.2 |
| A1046 | Derivative becomes multiplication | The transform of f′ is ik f̂(k). | A1044 A405 | What is the transform of f″? | review | MIT 18.330 Ch.6 p.2 |
| A1047 | Shift becomes a factor | The transform of f(x + a) is e^(ika) f̂(k). | A1044 | Does a shift change \|f̂(k)\|? | review | MIT 18.330 Ch.6 p.2 |
| A1048 | Transform of a box is a sinc | A box on [−a, a] with height 1/(2a) has the transform sin(ka)/(ka). | A1044 | Which transform has a box? | review | MIT 18.330 Ch.6 p.3 |
| A1049 | Transform of a Gaussian is a Gaussian | e^(−x²/2) has the transform √(2π) e^(−k²/2). | A1044 | Which function keeps its shape under the Fourier transform? | review | MIT 18.330 Ch.6 p.3 |
| A1050 | Dirac delta | An idealised unit spike at 0: its integral is 1 although it is 0 everywhere else. | A1044 | Which waves does a spike contain? | review | MIT 18.330 Ch.6 p.3 |
| A1051 | Convolution theorem | The transform of f ∗ g is f̂(k) ĝ(k). | A950 A1044 | What does convolution become after a Fourier transform? | review | MIT 18.330 Ch.6 p.3 |
| A1052 | Solving a linear equation by Fourier | P(d/dx)u = f becomes P(ik) û = f̂, so û = f̂/P(ik). | A1046 | What do you divide by to solve u″ − u = f? | review | MIT 18.330 Ch.6 p.4 |
| A1053 | Zeros of P(ik) | Where P(ik) = 0 the division fails; such k are the resonances of the system. | A1052 | What does a zero of P(ik) mean for a machine? | review | MIT 18.330 Ch.6 p.4 |
| A1054 | Green's function | K with K̂(k) = 1/P(ik); then u = K ∗ f. | A1052 A1051 | How do you get u from K and f? | review | MIT 18.330 Ch.6 p.4 |

## MIT 18.330: sampling and the FFT

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A1055 | Sampling | Keeping only the values f(xⱼ) at grid points xⱼ = jh. | A402 | What is lost when you sample a function? | review | MIT 18.330 Ch.6 p.5 |
| A1056 | Aliases | Two waves whose wavenumbers differ by a multiple of 2π/h agree at all grid points. | A1055 A1043 | h = 1: name an alias of k = 0. | review | MIT 18.330 Ch.6 p.5 |
| A1057 | Fundamental cell | On a grid with spacing h it is enough to use wavenumbers k from −π/h to π/h. | A1056 | Which wavenumbers can a grid with h = 0.1 tell apart? | review | MIT 18.330 Ch.6 p.5 |
| A1058 | Semidiscrete Fourier transform | f̂(k) = h Σ e^(−ikxⱼ) fⱼ: space is sampled and k stays continuous in the fundamental cell. | A1044 A1057 | What replaces the integral when space is sampled? | review | MIT 18.330 Ch.6 p.6 |
| A1059 | Fourier series | For a function on [−π, π]: f(x) = (1/2π) Σ f̂ₖ e^(ikx), with k running over the whole numbers. | A1045 A862 | Which wavenumbers appear in a Fourier series? | review | MIT 18.330 Ch.6 p.6 |
| A1060 | Fourier coefficient | f̂ₖ = ∫ e^(−ikx) f(x) dx from −π to π. | A1059 | What is f̂₀ of the constant 1? | review | MIT 18.330 Ch.6 p.6 |
| A1061 | Outside the interval the series repeats | A Fourier series gives a function of period 2π. | A1059 | What does the series give at x + 2π? | review | MIT 18.330 Ch.6 p.6 |
| A1062 | Inner product of functions | ⟨f, g⟩ = ∫ f(x) ḡ(x) dx. | A1041 A631 | When are two functions orthogonal? | review | MIT 18.330 Ch.6 p.6 |
| A1063 | Waves are an orthogonal basis | The waves e^(ikx) with different whole k are orthogonal on [−π, π], so each coefficient is one inner product. | A1062 A1060 | Why can each Fourier coefficient be computed on its own? | review | MIT 18.330 Ch.6 p.6 |
| A1064 | Sampling and periodising are partners | Sampling in x makes the transform periodic in k. | A1057 A1059 | Space is cut to an interval. What happens to k? | review | MIT 18.330 Ch.6 p.6 |
| A1065 | Discrete Fourier transform (DFT) | f̂ₖ = h Σ e^(−ikjh) fⱼ for j = 1, …, N, with N wavenumbers k: both sides are finite lists. | A1058 A1064 | How many numbers go in and how many come out? | review | MIT 18.330 Ch.6 p.7 |
| A1066 | Inverse DFT | fⱼ = (1/2π) Σ e^(ikjh) f̂ₖ, over the N wavenumbers. | A1065 | What brings the samples back? | review | MIT 18.330 Ch.6 p.8 |
| A1067 | Grid of the DFT | h = 2π/N, and k runs over the whole numbers from −N/2 + 1 to N/2. | A1065 | N = 8: which wavenumbers are used? | review | MIT 18.330 Ch.6 p.8 |
| A1068 | Direct DFT costs about N² operations | Each of N outputs is a sum over N inputs. | A1065 A884 | You double N. What happens to the cost of the direct DFT? | review | MIT 18.330 Ch.6 p.8 |
| A1069 | Fast Fourier transform (FFT) | An algorithm that computes the DFT in O(N log N) operations. | A1068 | Is the FFT a different transform or a faster way to the same one? | review | MIT 18.330 Ch.6 p.8 |
| A1070 | Trick of the FFT | Split the samples into even and odd ones; each half is a DFT of length N/2. | A1069 | Into which two groups does the FFT split the samples? | review | MIT 18.330 Ch.6 p.8 |
| A1071 | Repeat the split | After log₂N rounds the pieces have length 1, and each round costs O(N). | A1070 | How many rounds does N = 1024 need? | review | MIT 18.330 Ch.6 p.9 |

## MIT 18.330: smoothness and decay

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A1072 | Lᵖ norm of a function | ‖f‖ₚ = (∫ \|f\|ᵖ dx)^(1/p). | A1042 A478 | Which p gives the root of the integral of the square? | review | MIT 18.330 Ch.6 p.9 |
| A1073 | L∞ norm ignores single points | The largest value of \|f\|, not counting isolated exceptional points. | A910 | Does changing f at one point change ‖f‖∞? | review | MIT 18.330 Ch.6 p.10 |
| A1074 | Parseval's identity | ∫ f ḡ dx = (1/2π) ∫ f̂ times the conjugate of ĝ dk. | A1062 A1044 | Which operation gives the same result in x and in k, up to 2π? | review | MIT 18.330 Ch.6 p.10 |
| A1075 | Plancherel's identity | ∫ \|f\|² dx = (1/2π) ∫ \|f̂\|² dk: the energy is the same on both sides. | A1074 A1072 | What does "conservation of energy" mean for a Fourier transform? | review | MIT 18.330 Ch.6 p.10 |
| A1076 | Total variation | ∫ \|f′(x)\| dx, the total amount of going up and down. | A405 A631 | What is the total variation of sin x over one period? | review | MIT 18.330 Ch.6 p.11 |
| A1077 | Total variation of a step function | The sum of the sizes of its jumps. | A1076 | A function jumps up by 2 and down by 3. What is its total variation? | review | MIT 18.330 Ch.6 p.11 |
| A1078 | Smooth in x, small for large k | The smoother f is, the faster f̂(k) falls as \|k\| grows, and the other way round. | A1044 A935 | Which function has the faster falling transform: a box or a Gaussian? | review | MIT 18.330 Ch.6 p.11 |
| A1079 | p derivatives give decay \|k\|⁻ᵖ | If f has p integrable derivatives, then \|f̂(k)\| ≤ C\|k\|⁻ᵖ. | A1078 A1046 | f has 3 integrable derivatives. How fast does f̂ fall? | review | MIT 18.330 Ch.6 p.13 |
| A1080 | A jump gives decay 1/\|k\| | A function of bounded variation with a jump has a transform that falls only like 1/\|k\|. | A1076 A1078 | How fast does the transform of a box fall? | review | MIT 18.330 Ch.6 p.12 |
| A1081 | Decay gives continuity | If f̂ is integrable, f is bounded and continuous. | A1045 A1042 A431 | f̂ is integrable. Can f have a jump? | review | MIT 18.330 Ch.6 p.12 |
| A1082 | Superalgebraic decay | The transform of a function with infinitely many derivatives falls faster than any power of 1/\|k\|. | A1079 | Which functions have a transform that beats each power? | review | MIT 18.330 Ch.6 p.14 |
| A1083 | Analytic functions decay exponentially | If f extends to a strip in the complex plane, f̂(k) falls like e^(−c\|k\|). | A1082 | How fast does the transform of 1/(1 + x²) fall? | review | MIT 18.330 Ch.6 p.14 |
| A1084 | Bandlimited function | Its Fourier transform is 0 outside some interval of k. | A1044 | What is special about the transform of sin(x)/x? | review | MIT 18.330 Ch.6 p.14 |
| A1085 | Truncating the transform | Dropping all \|k\| > N leaves an error O(N^(−p+1/2)) when \|f̂\| ≤ C\|k\|⁻ᵖ. | A1079 A1075 | Why do smooth functions need few wavenumbers? | review | MIT 18.330 Ch.6 p.14 |
| A1086 | Gibbs effect | Near a jump, a truncated Fourier sum overshoots by about 9% of the jump, however many terms are used. | A1080 A1085 | Do more terms remove the ripples next to a jump? | review | MIT 18.330 Ch.6 p.15 |
| A1087 | Spectral accuracy | The error falls faster than any power of h or 1/N. | A1082 A900 | Which functions give spectral accuracy? | review | MIT 18.330 Ch.6 p.16 |
| A1088 | Smooth also means smooth across the ends | For a Fourier series, the ends of the interval count as one point: f(−π) must join f(π) smoothly. | A1061 A1078 | Is f(x) = x on [−π, π] smooth for a Fourier series? | review | MIT 18.330 Ch.6 p.17 |

## MIT 18.330: Chebyshev polynomials

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A1089 | The change x = cos θ | It turns f on [−1, 1] into the periodic function g(θ) = f(cos θ), as smooth as f. | A1088 | Which trick makes a function on [−1, 1] periodic? | review | MIT 18.330 Ch.6 p.17 |
| A1090 | Chebyshev polynomial Tₙ | Tₙ(x) = cos(n arccos x), a polynomial of degree n. | A1089 | What is T₁(x)? | review | MIT 18.330 Ch.6 p.18 |
| A1091 | First Chebyshev polynomials | T₀ = 1, T₁ = x, T₂ = 2x² − 1. | A1090 | What is T₂(0)? | review | MIT 18.330 Ch.6 p.18 |
| A1092 | Recurrence of Tₙ | Tₙ₊₁(x) = 2x Tₙ(x) − Tₙ₋₁(x). | A1091 | Compute T₃. | review | MIT 18.330 Ch.6 p.18 |
| A1093 | Orthogonality of Tₙ | ∫ TₘTₙ/√(1 − x²) dx = 0 from −1 to 1 when m ≠ n. | A1090 A1062 | Which weight stands in the integral? | review | MIT 18.330 Ch.6 p.18 |
| A1094 | Chebyshev expansion | f = Σ cₙTₙ is the Fourier series of f(cos θ), so its terms fall fast for smooth f. | A1089 A1093 A1059 | Why does a Chebyshev expansion not need a periodic f? | review | MIT 18.330 Ch.6 p.18 |
| A1095 | Chebyshev points | xⱼ = cos(jπ/N) for j = 0, …, N. | A1089 | What are the Chebyshev points for N = 2? | review | MIT 18.330 Ch.7 p.8 |
| A1096 | Chebyshev points crowd at the ends | They are the shadows on the x-axis of evenly spaced points on a circle. | A1095 | Where are the Chebyshev points closest together? | review | MIT 18.330 Ch.7 p.8 |
| A1097 | Chebyshev points tame Runge | The polynomial through the values at Chebyshev points converges for smooth f. | A1096 A920 | Which grid makes high-degree interpolation safe? | review | MIT 18.330 Ch.7 p.9 |
| A1098 | Why Chebyshev points work | At Chebyshev points \|π(x)\| has about the same size all over [−1, 1]. | A1097 A917 | What does π(x) look like for evenly spaced points? | review | MIT 18.330 Ch.7 p.9 |
| A1099 | log\|π\| as a potential | log\|π(z)\| is the sum of log\|z − xⱼ\|, like the potential of charges at the grid points. | A917 A245 | What plays the role of the charges? | review | MIT 18.330 Ch.7 p.10 |
| A1100 | Density of the Chebyshev points | 1/(π√(1 − x²)): lowest in the middle, very high near ±1. | A1096 | Is the density of Chebyshev points higher at 0 or at 0.9? | review | MIT 18.330 Ch.7 p.10 |
| A1101 | Chebyshev roots | The zeros of T_N also cluster like 1/(π√(1 − x²)) and work as well as the Chebyshev points. | A1100 A1090 | Name the second good family of points. | review | MIT 18.330 Ch.7 p.11 |

## MIT 18.330: spectral methods

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A1102 | Bandlimited interpolation | Evaluate the inverse transform of the samples, over the fundamental cell only, at any x. | A1058 A597 | What do you do to the inverse formula to get values between the grid points? | review | MIT 18.330 Ch.7 p.1 |
| A1103 | Sinc interpolation | p(x) = Σ fⱼ sinc(π(x − xⱼ)/h), where sinc(t) = sin(t)/t. | A1102 A1048 | Which function plays the part of Lₖ here? | review | MIT 18.330 Ch.7 p.2 |
| A1104 | Sinc is 1 at its own node | sinc(πx/h) is 1 at x = 0 and 0 at all other grid points. | A1103 A911 | What is sinc(πx/h) at x = 3h? | review | MIT 18.330 Ch.7 p.2 |
| A1105 | Poisson summation formula | The transform of the samples is the sum of all copies of û shifted by multiples of 2π/h. | A1064 A1058 | What does sampling do to the transform of u? | review | MIT 18.330 Ch.7 p.3 |
| A1106 | Aliasing | If û reaches beyond π/h, the shifted copies overlap and information is lost. | A1105 A1056 | When do shifted copies of û overlap? | review | MIT 18.330 Ch.7 p.4 |
| A1107 | Shannon's sampling theorem | If û is 0 outside [−π/h, π/h], the samples at spacing h or less determine u exactly. | A1105 A1084 | A signal has no wavenumber above 10. Which h is enough? | review | MIT 18.330 Ch.7 p.4 |
| A1108 | Nyquist limit | The largest spacing h without aliasing. | A1107 | What happens beyond the Nyquist limit? | review | MIT 18.330 Ch.7 p.5 |
| A1109 | Error of bandlimited interpolation | O(h^(p−1/2)) in the L² norm when u has p integrable derivatives. | A1106 A1079 A1075 | What makes bandlimited interpolation more accurate, apart from a small h? | review | MIT 18.330 Ch.7 p.2 |
| A1110 | Halve the end terms | In the DFT interpolant the terms k = ±N/2 each count one half, so that both signs are treated alike. | A1066 A1102 | Why is k = N/2 split into two halves? | review | MIT 18.330 Ch.7 p.6 |
| A1111 | Trigonometric polynomial | A finite sum of waves e^(ikx) with whole numbers k. | A1059 | Is 3 + 2cos(5x) a trigonometric polynomial? | review | MIT 18.330 Ch.7 p.7 |
| A1112 | Spectral differentiation | Transform the samples, multiply each coefficient by ik, transform back. | A1046 A1102 | Name the three steps. | review | MIT 18.330 Ch.7 p.12 |
| A1113 | Cost of spectral differentiation | O(N log N) with the FFT. | A1112 A1069 | Which two transforms make up most of the cost? | review | MIT 18.330 Ch.7 p.13 |
| A1114 | Accuracy of spectral differentiation | The error is limited only by the smoothness of u; for smooth periodic u it is spectrally accurate. | A1112 A1087 | What limits the order of spectral differentiation? | review | MIT 18.330 Ch.7 p.12 |
| A1115 | Higher derivatives by Fourier | For the m-th derivative multiply by (ik)ᵐ. | A1112 | Which factor gives u″? | review | MIT 18.330 Ch.7 p.13 |
| A1116 | Chebyshev differentiation | Differentiate f(cos θ) spectrally, then multiply by −1/√(1 − x²), the chain rule for θ = arccos x. | A1089 A1112 | Where does the factor −1/√(1 − x²) come from? | review | MIT 18.330 Ch.7 p.14 |
| A1117 | Ends in Chebyshev differentiation | At x = ±1 the factor is infinite, so a limit gives the value there. | A1116 | Why are the end points treated apart? | review | MIT 18.330 Ch.7 p.14 |
| A1118 | Trapezoid rule on a full period | For a smooth periodic function it is spectrally accurate. | A642 A1087 A1105 | When is the trapezoid rule astonishingly good? | review | MIT 18.330 Ch.7 p.15 |
| A1119 | The ends cause the h² error | The usual O(h²) of the trapezoid rule comes only from the mismatch at the two ends. | A1118 A664 | Why is the trapezoid rule only second-order on most intervals? | review | MIT 18.330 Ch.7 p.16 |
| A1120 | Clenshaw-Curtis quadrature | Integrate the Chebyshev interpolant: Σ 2aₙ/(1 − n²) over the even n. | A1097 A922 | Which coefficients aₙ do not matter for the integral? | review | MIT 18.330 Ch.7 p.16 |
| A1121 | Gaussian quadrature | Uses the zeros of Legendre polynomials as points; also spectrally accurate. | A891 A1087 | Which points does Gaussian quadrature use? | review | MIT 18.330 Ch.7 p.17 |

## Second halves of atoms that held two facts

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status | Source |
|---|---|---|---|---|---|---|
| A1122 | In `Y` the y-values grow downward | In the matrix `Y` from `meshgrid` the smallest y is in the top row, upside down compared with the usual picture. | A670 | Where in `Y` is the largest y? | review | L23 p.93 |
| A1123 | Symmetric matrix: H is tridiagonal | For a symmetric A the matrix H has nonzero entries only on the main diagonal and its two neighbours. | A593 A560 | What does `hess` give for a symmetric matrix? | review | L17 p.68 |
| A1124 | Forcing term | A push from outside adds a term that depends on t, such as a sin Ωt. | A735 | Which term in θ̈ + cθ̇ + ω sin θ = a sin Ωt is the forcing? | review | L29 p.122 |
| A1125 | One equation per inner node | The difference equation is written once at each inner node, which gives as many equations as unknowns. | A784 A782 | Three inner nodes: how many equations? | review | L33 p.135 |
| A1126 | Time grid | tⱼ = jk with step k = T/n. | A796 A749 | T = 20 and n = 100: what is k? | review | L35 p.142 |
| A1127 | An eigenvalue above 1 means unstable | If A has an eigenvalue with absolute value above 1, the errors AᵏE grow. | A805 A804 A577 | The largest \|λ\| of A is 1.2. Is the method stable? | review | L36 p.146 |
| A1128 | The simple insulation is inaccurate | uₙ = uₙ₋₁ is only first-order accurate, so it is usually avoided. | A826 A710 | Which order has uₙ = uₙ₋₁? | review | L38 p.153 |
| A1129 | Symbol ∂R | The boundary, or edge, of the region R. | — | What is ∂R when R is a disk? | review | L39 p.158 |
| A1130 | Partial derivative in y from a grid | u_y ≈ (uᵢ,ⱼ₊₁ − uᵢ,ⱼ₋₁)/(2k). | A718 | Which index changes in the formula for u_y? | review | L27 p.108 |
| A1131 | Second partial derivative in y from a grid | u_yy ≈ (uᵢ,ⱼ₊₁ − 2uᵢ,ⱼ + uᵢ,ⱼ₋₁)/k². | A719 | What is divided by in the formula for u_yy? | review | L27 p.108 |
| A1132 | s″ is piecewise linear | On each piece a cubic spline has a straight line as its second derivative. | A942 A610 | Differentiate a cubic twice. What is left? | review | MIT 18.330 Ch.3 p.13 |
| A1133 | Smallest eigenvalue of K | It lies a little below π² and tends to π² as h → 0. | A1033 | Towards which number does λ₁ go? | review | MIT 18.330 Ch.5 p.17 |
| A1134 | Transform of a spike | The Fourier transform of the Dirac delta is 1 for all k. | A1050 A1044 | Which waves does a spike contain? | review | MIT 18.330 Ch.6 p.3 |
| A1135 | Restricting x makes k discrete | On an interval only whole-number wavenumbers are needed. | A1064 A1059 | Space is cut to [−π, π]. What happens to k? | review | MIT 18.330 Ch.6 p.6 |
| A1136 | Size of Tₙ in the weighted integral | ∫ Tₙ²/√(1 − x²) dx is π for n = 0 and π/2 for n > 0. | A1093 | Which Tₙ is the exception? | review | MIT 18.330 Ch.6 p.18 |
| A1137 | KU = F | The linear system that replaces −u″ = f, with Fⱼ = f(xⱼ). | A1015 A785 | What stands in the vector F? | review | MIT 18.330 Ch.5 p.11 |
| A1138 | Even spacing makes π large at the ends | For evenly spaced points \|π(x)\| is far larger near the ends than in the middle. | A917 A920 | Where does an evenly spaced grid fail first? | review | MIT 18.330 Ch.7 p.11 |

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
