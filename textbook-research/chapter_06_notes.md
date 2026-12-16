# Chapter 6 — The Matrix: research notes

**Source:** <https://immersivemath.com/ila/ch06_matrices/ch06.html>, checked 2026-12-16.
**Status:** I read the whole chapter text and all of its illustration captions. A few matrix bodies did not come through in the text extraction: the lower rows of R_x, R_y and R_z in (6.44) and the 2×2 adjugate in (6.61). Those formulas are standard, and the surrounding prose confirms them.

## Section outline

- 6.1 Introduction
- 6.2 Definition
- 6.3 Matrix Operations
  - 6.3.1 Matrix multiplication by a scalar
  - 6.3.2 Matrix addition
  - 6.3.3 Matrix–matrix multiplication
- 6.4 Some Useful Two- and Three-Dimensional Matrices
  - 6.4.1 Two dimensions
  - 6.4.2 Three dimensions
- 6.5 Properties of Matrix Arithmetic
- 6.6 Matrix Inverse
- 6.7 Inverses, Independence, and Span
- 6.8 Change of Base
- 6.9 Orthogonal Matrices
- 6.10 Followup on the Introduction Example

## Opening motivation

**II 6.1** applies a 3×3 matrix M to the RGB vector of every pixel. The suggested matrices are:

- all ones in the first row (the image becomes red: r′ = r + g + b);
- identical rows (0.3, 0.6, 0.1) (a grey image);
- the identity.

## Key definitions

| # | Content |
|---|---|
| Def 6.1 | Matrix, r×c, entries a_{ij}, shorthand [a_{ij}]; square if r = c. Bold upper case. |
| Def 6.2 | Row vectors **a**_{i,}ᵀ and column vectors **a**_{,j} (distinctive comma notation). |
| Def 6.3–6.4 | Identity **I** and zero matrix **O**. |
| Def 6.5 | Transpose, Aᵀ = [a_{ji}]. |
| Def 6.6 | Symmetric matrix, A = Aᵀ. |
| Def 6.7–6.8 | Scalar multiplication and addition; subtraction. |
| Def 6.9 | Matrix product, p_{ij} = Σ_k a_{ik}b_{kj} = **a**_{i,}·**b**_{,j}. Size rule (r×s)(s×t) → r×t. Column view AB = (A**b**_{,1} … A**b**_{,t}). **Motivated by composing two linear substitutions z = Ay, y = Bx ⇒ z = ABx (6.27–6.29).** |
| Ex 6.6 | **u**·**v** = **u**ᵀ**v**. |
| (6.26) | Linear system as A**x** = **b**; **augmented matrix** (A \| **b**) introduced in Ex 6.7. |
| Def 6.10 | 2D rotation R(φ), derived from the angle-sum formulas. |
| Def 6.11 | Scaling S(f_x, f_y). |
| Def 6.12 | Shears H_{xy}(s) and H_{yx}(s). The first subscript is the coordinate that changes. |
| Def 6.13 | 3D rotations R_x, R_y, R_z. R_y has flipped sin signs so that every rotation is positive about its own axis. |
| Def 6.14 | 3D scaling. |
| Def 6.15–6.16 | 3D shears with one or two parameters. |
| Def 6.17 | Inverse: AA⁻¹ = A⁻¹A = I; left and right inverses. Only square matrices have inverses here; the pseudo-inverse is mentioned. |
| Def 6.18 | Orthogonal matrix: the columns form an orthonormal basis. The text notes that "orthonormal" would be the better name. |

## Theorems

- **Thm 6.1 — Arithmetic properties**, items (i)–(xiv). These include distributivity, associativity (AB)C = A(BC), IA = AI = A, the transpose rules and (AB)ᵀ = BᵀAᵀ. Most proofs are **"left as exercises to the reader"**: (i)–(viii), (x)–(xiii), and the details of (ix).
- **Ex 6.8** — AB = O with A, B ≠ O, so AB = AC does not imply B = C.
- **Ex 6.9** — AB ≠ BA; the two products even have different sizes (4×4 and 2×2).
  - *Erratum observed:* the B used in the computation differs from the B displayed (6.51).
- II 6.6 — Shear·rotation vs rotation·shear.
- **Thm 6.2** — Left inverse = right inverse, and the inverse is unique.
- **Ex 6.10** — R(φ)⁻¹ = R(−φ). **H_{xy}(s)⁻¹ = H_{xy}(−s) and S⁻¹ = S(1/f_x, 1/f_y) are "left as exercises".**
- **Thm 6.3** — 2×2 inverse formula with denominator a₁₁a₂₂ − a₁₂a₂₁ (later identified as the determinant).
- **Ex 6.11** — The inverse by Gauss–Jordan on (A \| I). For A = [[5,3,1],[1,0,−2],[1,2,5]], A⁻¹ = [[4,−13,−6],[−7,24,11],[2,−7,−3]].
- **Thm 6.4** — (A⁻¹)⁻¹ = A, (AB)⁻¹ = B⁻¹A⁻¹, (A⁻¹)ᵀ = (Aᵀ)⁻¹.
- **Ex 6.12 — "Matrix product inverse au faux"**: R H R⁻¹ H⁻¹ ≠ I (a commutator, II 6.8). It becomes I when φ = 0 or s = 0.
- **Thms 6.5–6.9** — Columns independent ⇔ A**x** = **0** has only the trivial solution. A left inverse ⇒ independent columns. Columns span ⇔ A**x** = **y** is always solvable ⇒ a right inverse exists. For square A: span ⇔ independence ⇔ invertible, for columns and rows alike. (The statement list in Thm 6.9 appears truncated in the source text.)
- **Thm 6.10 — Change of base**: **v** = B**v̂**, where B has the new basis vectors as columns, and **v̂** = B⁻¹**v**.
- **Thm 6.11** — Orthogonal ⇔ orthonormal columns ⇔ orthonormal rows ⇔ B⁻¹ = Bᵀ. **"(iv)→(ii) … left to the reader."**
- Ex 6.13 — R_z is orthogonal.
- **Thm 6.12** — Orthogonal ⇔ length-preserving. The proof is given in one direction only; the converse is claimed ("and vice versa").
- **Thm 6.13** — Orthogonal matrices preserve dot products (proof via the polarisation identity).
- **Thm 6.14** — The product of orthogonal matrices is orthogonal.
- Ex 6.7 — **The Chinese "Nine Chapters" problem** (sheep, dogs, hens, rabbits) solved by elimination on an augmented matrix: (177, 121, 23, 29).
- Ex 6.15 — Change of basis between orthonormal bases rotated by 30°. **v**′ = BᵀA**v** for chained changes.

## Notation

- Matrices are bold upper case.
- [a_{ij}] for entries.
- **a**_{i,}ᵀ for rows and **a**_{,j} for columns.
- **O** is the zero matrix.
- (A \| **b**) is the augmented matrix.
- H for shear, S for scaling, R for rotation.

## Prerequisites

- Ch. 3: dot product and orthonormal bases.
- Ch. 5: Gaussian elimination, independence, span, change of basis.
- Ch. 1: trigonometry (angle-sum formulas).

## Connections

- The determinant as the denominator of the 2×2 inverse (Ch. 7).
- Rank via column independence (Ch. 8).
- Matrices as linear maps; composition = product (Ch. 9).
- Symmetric matrices and diagonalisation (Ch. 10).
- Rotations are orthogonal, with eigenvalues on the unit circle (Ch. 10).

## Proposed exercise topics

1. Matrix arithmetic, sizes, the row/column/dot-product views, and the column-combination view A**x** = Σxⱼ**a**_{,j}.
2. Proving the left-for-exercise properties: (AB)C = A(BC) componentwise, (AB)ᵀ = BᵀAᵀ, H(s)⁻¹ = H(−s), S⁻¹.
3. Non-commutativity: rotation·shear vs shear·rotation; finding all matrices commuting with a given matrix; zero divisors; nilpotent matrices.
4. Geometric meaning of 2D matrices: the images of the unit square, and identifying a transformation from its columns.
5. Inverse via Gauss–Jordan; the 2×2 formula; the inverse of a product; the "au faux" commutator.
6. Orthogonal matrices: proving the rows are orthonormal too; length/dot-product preservation; products; determining whether a given matrix is orthogonal; reflections vs rotations.
7. Change of basis with matrices; composing changes of basis.
8. Python: matmul from scratch (triple loop, then row·column and column-combination views), timing; Gauss–Jordan inverse from scratch; colour-matrix image filters on a synthetic image; visualising 2D transforms on a shape; an orthogonality checker.
9. Applications:
   - colour transforms (greyscale, sepia, YCbCr round trip);
   - robot forward kinematics with rotation matrices (a planar 2-link arm, 3D R_z R_y);
   - homogeneous-coordinate 2D transforms (enrichment);
   - Markov transition matrices;
   - the Leontief input–output model;
   - camera rotation (vision).
10. Integrated challenge: a 2D/3D transform pipeline for a robot arm, or a photo-filter toolkit with matrix composition and inversion.
