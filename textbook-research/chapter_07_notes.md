# Chapter 7 — Determinants: research notes

**Source:** <https://immersivemath.com/ila/ch07_determinants/ch07.html>, checked 2026-12-16.
**Status:** I read the whole chapter text. A few equation bodies, (7.47) and (7.75), are empty in the text extraction, but their content follows from the surrounding text.

## Section outline

- 7.1 Introduction
- 7.2 Definition
- 7.3 Permutations and Determinants
- 7.4 Transposition, Multiplication, and Inverse
- 7.5 Expansion Along a Column
- 7.6 Adjoint Matrix
- 7.7 Cramer's Rule
- 7.8 Determinants, Independence, and Invertibility

## Opening motivation

- **Ex 7.1 — The fundamental matrix** in two-view geometry: **u**₁ᵀF**u**₂ = 0 for corresponding image points written in homogeneous coordinates. The interactive figure shows epipolar lines; a numerical F is given.
- A unique solution of A**x** = **b** exists ⇔ det A ≠ 0.
- The 1×1 case (signed length) and the 1D discussion of ax = b.
- 2×2: a₁₁a₂₂ − a₁₂a₂₁ is the **signed area of the parallelogram spanned by the columns**. The sign follows orientation: green (positive) or red (negative) in II 7.2.
- 3×3: Sarrus' six-term formula is the **signed volume of the parallelepiped** spanned by the columns (II 7.3, which includes an exercise to make the vectors coplanar).

## Key definitions

- **Def 7.1 — Determinant (axiomatic).** The unique function of the columns with:
  - (i) det I = 1;
  - (ii) the value is 0 if two columns are equal;
  - (iii) it is linear in each column (multilinear).
- **Def 7.2–7.7 — Permutations:**
  - a permutation is a bijection of {1, …, n};
  - a transposition swaps two elements;
  - the inverse permutation;
  - inversions (pairs in the wrong order); **Def 7.5** is about the binomial coefficient C(n, 2) as the number of pairs;
  - even and odd permutations;
  - the signature σ(p).
- Permutation matrix E_p, with det E_p = σ(p).
- **Def 7.8 — Minor** D_{ij}.
- **Def 7.9 — "Adjoint" matrix:** adj(A)_{ij} = (−1)^{i+j}D_{ji}. Note the transposed indices. *Modern texts call this the adjugate (classical adjoint); the workbook will mention both names.*

## Theorems

- **Thm 7.1 — Derived properties:**
  - (iv) a zero column gives 0;
  - (v) swapping two columns flips the sign, proved by expanding det(… **a**ᵢ + **a**ⱼ … **a**ᵢ + **a**ⱼ …) = 0;
  - (vi) adding a multiple of one column to another leaves det unchanged; geometrically a **shear preserves area** (II 7.4);
  - (vii) det Aᵀ = det A;
  - (viii) det(AB) = det A det B;
  - (ix) det(A⁻¹) = 1/det A.
- **Ex 7.2** — A column proportional to another column gives det 0.
- **Ex 7.3** — Derivation of the 2×2 formula from the axioms.
- **Thm 7.2 — Signature properties:** σ(p) = σ(p⁻¹), σ(p∘q) = σ(p)σ(q), and σ = −1 for a transposition. *These are stated without proof in the text.*
- **Thm 7.3 — Leibniz formula** det A = Σ_p σ(p) Π a_{p(j),j}. This proves existence and uniqueness. The number of terms is n!: 24 for 4×4 and 120 for 5×5. The Sarrus pattern does **not** generalise beyond 3×3.
- **Thm 7.4** — det Aᵀ = det A, proved via Leibniz and σ(p) = σ(p⁻¹).
- **Thm 7.5** — det(AB) = det A det B, proved by multilinearity in the columns of AB = (A**b**₁ …).
- **Thm 7.6** — det A⁻¹ = 1/det A. II 7.5: a parallelogram that grows gives an inverse parallelogram that shrinks.
- **Thm 7.7 — Cofactor (Laplace) expansion** along any row or column.
- Exs 7.6–7.8:
  - the determinant of [[1,2,3],[4,5,6],[7,8,9]] is 0, computed along row 1 and along column 2;
  - a 5×5 example with many zeros evaluates to 48.
- **Ex 7.9** — A triangular matrix has det = the product of its diagonal entries.
- **Ex 7.10** — Column operations reduce [[1,1,1],[1,2,2],[1,3,9]] to triangular form, giving det 6.
- **Thm 7.8** — A adj(A) = adj(A) A = det(A) I, so A⁻¹ = adj(A)/det A. The off-diagonal entries are zero because they are "the determinant with a repeated column" (the alien-cofactor argument).
- Ex 7.11–7.12 — 2×2 adjugate and inverse.
- **Thm 7.9 — Cramer's rule.** Proof via multilinearity: **y** = Σxⱼ**a**ⱼ. "It almost seems too easy." II 7.6 shows it geometrically.
- **Thm 7.10 — Invertible matrix theorem** with det: column basis ⇔ row basis ⇔ A**x** = **0** has only the trivial solution ⇔ A**x** = **y** is always solvable ⇔ invertible ⇔ det ≠ 0.
- **Ex 7.14** — Three points are collinear ⇔ det[[x₁,y₁,1],[x₂,y₂,1],[x₃,y₃,1]] = 0.
- **Ex 7.15** — The fundamental matrix, derived from the camera matrix λ**v** = P**u** (homogeneous coordinates, a 3×4 camera matrix). The 6×6 block system has a non-trivial null vector, so its det = 0, which gives **v**_Lᵀ F **v**_R = 0. Block matrices are introduced here.

## Notation

- det(A) and \|A\| (vertical bars).
- adj(A).
- D_{ij} for minors.
- σ(p) for the signature.
- p∘q for composition.
- **i**ⱼ for the canonical basis in one proof.

## Prerequisites

- Ch. 4: scalar triple product = volume; 2D orientation test.
- Ch. 6: matrices, inverse, the 2×2 inverse formula, Thm 6.9.
- Ch. 5: elimination.

## Connections

- det = scalar triple product (Ch. 4).
- Row reduction computes det as the product of the pivots times ±1.
- Rank and determinant: the largest non-zero minor (Ch. 8.4).
- det of a linear map = the volume-scaling factor (Ch. 9).
- Characteristic polynomial det(A − λI) (Ch. 10).

## Proposed exercise topics

1. 2×2/3×3 computations, signed area and volume, orientation sign; the area of a triangle with vertices via a 3×3 det with ones.
2. Using the axioms to derive (iv)–(vi); proving that a scalar multiple scales det by kⁿ; det(−A) = (−1)ⁿ det A; det of an orthogonal matrix = ±1; det of a nilpotent matrix = 0; det(A) = 0 if the rows are dependent.
3. Permutations: counting inversions; signatures; inverse permutations; verifying σ(p∘q) = σ(p)σ(q) on examples; why σ(transposition) = −1.
4. Strategy choice: cofactor expansion vs elimination; the operation count n! vs n³ (computational experiment).
5. Adjugate and Cramer's rule: by hand for 2×2/3×3; the geometric interpretation of Cramer in 2D as a ratio of areas.
6. Proofs: det of a block-triangular matrix (enrichment); det(AB) = det(BA) even though AB ≠ BA; det(A) ≠ 0 ⇔ invertible.
7. Python:
   - Leibniz det from scratch via itertools permutations and inversion counting;
   - cofactor recursion;
   - det via LU / elimination with a pivot sign count;
   - timing comparison (n! vs n³);
   - area-scaling visualisation of a 2×2 matrix acting on the unit square and a grid;
   - Cramer's rule vs elimination.
8. Applications:
   - collinearity and coplanarity tests (vision, CAD);
   - the circle through three points via a determinant;
   - the Jacobian determinant as local area scaling (robotics singularities of a 2R arm: det J = l₁l₂ sin θ₂);
   - the epipolar constraint check;
   - mesh volume via a sum of signed tetrahedra.
9. Integrated challenge: robot-arm singularity analysis (det J = 0 configurations, manipulability), or a computational investigation of determinant algorithms and numerical cancellation.
