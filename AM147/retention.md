# AM 147 — Retention flags

## R001 — Matrix multiplication conformability

- Status: needs retention / active recall
- Source: Lecture 1, Exercise 1.1(b), Young & Mohlenkamp, Introduction to Numerical Methods and MATLAB Programming for Engineers.
- Flagged: 2026-12-16
- Rule: For A of size m × n and B of size n × p, AB is defined and has size m × p. The inner dimensions must agree; the outer dimensions determine the product's size.
- Contrast: MATLAB `*` is matrix multiplication; `.*` is element-wise multiplication.
- Recall prompt: When is (m × n)(q × p) defined, and what is its resulting shape?
- Discriminating example: (1 × 4)(1 × 4) is undefined; (1 × 4)(4 × 1) yields a 1 × 1 result.
- Mastery: Pending independent recall; do not mark mastered from recognition alone.

## Related concept inventory — Exercise 1.1(a–c)

Flagged 2026-12-16. All entries pending independent recall (not yet mastered). R001 remains open. The following prompts are original practice, not quotations from the book.

| ID | Concept | Definition or rule | Depends on | Recall prompt |
|---|---|---|---|---|
| R002 | Row and column vectors | Row: 1 × n; column: n × 1. | — | What are the dimensions of [1,2,3] and its transpose? |
| R003 | Matrix dimensions | Number of rows × number of columns. | R002 | Describe the dimensions of a matrix containing three rows of two entries. |
| R004 | Element-wise multiplication (Hadamard product) | Multiply corresponding entries; same-sized arrays retain their shape. MATLAB: .* (also supports compatible implicit expansion). | R003 | Compute [2,3].*[4,5]. |
| R005 | Matrix multiplication | Each entry is the sum of products of corresponding entries in a row of A and a column of B; inner dimensions must agree. MATLAB: *. | R001, R003 | Why is (1 × 4)(1 × 4) undefined? |
| R006 | Transposition | Exchange row and column indices: (Aᵀ)ᵢⱼ = Aⱼᵢ. MATLAB: A.' | R003 | Transpose a 2 × 3 matrix and state its dimensions. |
| R007 | Complex number | z = a + bi, where a and b are real and i² = −1. Real part a, imaginary part b. | — | Identify the real and imaginary parts of −3−7i. |
| R008 | Complex conjugation | a + bi ↦ a − bi; preserves real part and magnitude, reverses imaginary part; reflects across the real axis. MATLAB: conj(z). | R007 | Conjugate −3−7i; explain what is preserved. |
| R009 | Conjugate transpose (Hermitian adjoint) | A* = (overline A)ᵀ; conjugate every entry and transpose. MATLAB: A'. Equal to ordinary transpose for real matrices. | R006, R008 | Compute the conjugate transpose of the row [1+2i, 3−i]. |
| R010 | Dot product | Real vectors: sum of corresponding products; a row times a compatible column yields a scalar. Complex inner products use conjugation (convention determines which argument). | R004, R005, R009 | Compute [1,2,3]*[4;5;6]. |
| R011 | Scalar | A single number, represented in MATLAB as a 1 × 1 array. | R003 | What shape results from a row times a compatible column? |
| R012 | Identity function | id(x) = x; leaves every element unchanged. | — | What does an identity function do to an arbitrary input? |
| R013 | Inverse function | Reverses a bijective function: f⁻¹(f(x)) = x. | R012 | Distinguish an inverse function from a reciprocal. |
| R014 | Involution | A self-inverse function f: X → X satisfying f(f(x)) = x for every x in X. Examples: negation, reciprocal on nonzero numbers, complex conjugation, transpose and conjugate transpose on suitable matrix sets. | R006, R008, R009, R012, R013 | Define involution, give two examples, and explain why each qualifies. |

### Vocabulary and etymology

- Conjugation: Latin conjugare, to join or yoke together. Mathematical meaning is context-specific; complex conjugation is one specific operation.
- Involution: Latin involutio, a rolling up, from involvere (in-, inward + volvere, to roll or turn). Modern mathematical meaning: self-inverse function. Source: https://www.etymonline.com/word/involution
- Transposition: moving across / changing position; in matrices, exchanging row and column indices.

### Upcoming exercise concepts (not yet assessed)

Scalar multiplication, vector addition, element-wise division, division by zero (MATLAB Inf/NaN behavior), element-wise exponentiation.

### Resume point

Exercise 1.1(c): a = [0,1,2,3], b = [-1,0,1,2]; compute a*b' after prerequisite recall. Numerical answer not yet supplied by learner.
