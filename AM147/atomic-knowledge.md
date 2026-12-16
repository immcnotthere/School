# AM147 — Atomic knowledge inventory

Created 2026-12-16. Source: tutoring on Exercise 1.1(a–c) and subsequent conceptual discussion. Includes explicitly requested eigen concepts and supporting prerequisites as extensions, not yet taught. All atoms start with status `review` (no mastery inferred). IDs are stable; dependencies are direct conceptual prerequisites rather than an exhaustive formal axiomatization. Each atom has one primary retrieval target. See [retention.md](retention.md) for earlier flags and resume point.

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
| A013 | MATLAB element-wise multiplication | The operator .* performs element-wise multiplication (including compatible implicit expansion). | A011 | Which MATLAB operator multiplies entries element by element? | review |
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
| A049 | Transpose twice | (Aᵀ)ᵀ = A, including rectangular matrices; it is an involution on a transpose-closed domain. | A033 A044 | What happens after two transposes? | review |
| A050 | Conjugate transpose twice | (A*)* = A on an adjoint-closed domain. | A037 A044 | What happens after two conjugate transposes? | review |
| A051 | Identity matrix | Iₙ has ones on the main diagonal and zeros elsewhere. | A008 A009 | Write I₂. | review |
| A052 | Multiplicative identity | AI = A and IA = A when identity dimensions match. | A016 A051 | What is AIₙ for an m × n matrix A? | review |
| A053 | Matrix inverse | For invertible square A, AA⁻¹ = A⁻¹A = I. | A008 A052 | Define the inverse of a square matrix. | review |
| A054 | Invertibility | A square matrix is invertible if a two-sided matrix inverse exists. | A053 | What property must a square matrix possess to have an inverse? | review |
| A055 | Transpose versus inverse | For a general square matrix A, Aᵀ need not equal A⁻¹. | A033 A053 | Does AAᵀ necessarily equal I? | review |
| A056 | Orthogonal matrix | A real square Q is orthogonal when QᵀQ = I (equivalently QQᵀ = I). | A008 A033 A051 | State the defining equation of a real orthogonal matrix. | review |
| A057 | Orthogonal matrix inverse | For orthogonal Q, Q⁻¹ = Qᵀ. | A053 A056 | What is the inverse of an orthogonal matrix? | review |
| A058 | Vector orthogonality | Two real vectors are orthogonal if their dot product is zero. | A018 | Are [1,1] and [1,−1] orthogonal? | review |
| A059 | Unit vector | A vector with Euclidean norm one. | A018 | Is [1,0] a unit vector? | review |
| A060 | Orthonormality | A set of mutually orthogonal unit vectors. | A058 A059 | What two conditions define orthonormal vectors? | review |
| A061 | Orthogonal matrix columns | The columns of a real orthogonal matrix form an orthonormal basis of its space. | A056 A060 | What does QᵀQ = I tell us about Q's columns? | review |
| A062 | Unitary matrix | A complex square U is unitary when U*U = I, equivalently UU* = I. | A037 A051 A056 | What replaces transpose in the complex analogue of orthogonality? | review |
| A063 | Unitary matrix inverse | For unitary U, U⁻¹ = U*. | A053 A062 | What is the inverse of a unitary matrix? | review |

## Eigen concepts — requested extension, not yet taught

| ID | Atom | Definition / rule | Prerequisites | Active recall | Status |
|---|---|---|---|---|---|
| A064 | Eigenvector | A nonzero vector v such that Av = λv for some scalar λ. | A008 A010 A016 | Why must an eigenvector be nonzero? | review |
| A065 | Eigenvalue | The scalar λ in Av = λv for a nonzero v. | A064 | What does λ describe in Av = λv? | review |
| A066 | Eigenpair | A corresponding eigenvalue and nonzero eigenvector (λ,v). | A064 A065 | What two objects constitute an eigenpair? | review |
| A067 | Eigenvector direction | A real eigenvector stays on its line under A; a negative eigenvalue reverses orientation, zero sends it to zero. | A064 A065 | If Av = −2v, what happens to the direction and length? | review |
| A068 | Eigenvalue equation rearrangement | Av = λv is equivalent to (A−λI)v = 0. | A051 A064 A065 | Rewrite Av = λv as a homogeneous system. | review |
| A069 | Characteristic equation | The eigenvalues of square A are the roots of det(A−λI)=0. | A068 | What equation determines eigenvalues? | review |
| A070 | Eigenspace | For eigenvalue λ, ker(A−λI), including the zero vector. | A068 | Does an eigenspace include zero? | review |
| A071 | Eigenvalue of identity | For Iₙ every nonzero vector is an eigenvector with eigenvalue 1. | A052 A064 | What eigenvalue does Iₙ assign to a nonzero vector? | review |
| A072 | Eigenvalue of orthogonal matrix | Every complex eigenvalue of a real orthogonal matrix has magnitude 1. | A025 A056 A065 | Can an orthogonal matrix have eigenvalue 2? | review |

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
