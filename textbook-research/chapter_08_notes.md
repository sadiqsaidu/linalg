# Chapter 8 — Rank: research notes

**Source:** <https://immersivemath.com/ila/ch08_rank/ch08.html>, checked 2026-12-16.
**Status:** I read the whole chapter text. The bodies of a few systems were lost in the text extraction: (8.1) appears truncated and (8.5) is empty. The matrix forms that follow them supply the content.

## Section outline

- 8.1 Linear Subspaces
- 8.2 Null Space and Nullity
- 8.3 Column Space, Row Space, and Rank
- 8.4 Rank and Determinants
- 8.5 Followup on the Introduction Example

## Opening motivation

**Ex 8.1 — Structure from sound.** Eight stationary microphones at unknown positions record a moving sound source. The microphone positions, the source path and the emission times are all recovered (II 8.2). Rank plays a central role.

## Key definitions

- **Thm 8.1 — Subspace test**: W contains **0**, and is closed under addition and under scaling.
  - **Ex 8.2**: {**v** : A**v** = **0**} is a subspace.
  - **Ex 8.3**: {A**u**} is a subspace.
- **Def 8.1 — Null space**: all solutions of A**x** = **0**, a subspace of ℝⁿ.
- **Def 8.2 — Nullity**: its dimension. The text explains why the nullity is *not* simply n − m.
- **Def 8.3 — Null vectors**: a basis **p**₁…**p**_k of the null space.
- **Def 8.4 — Column space**: all linear combinations of the columns, i.e. {A**x**} (A**x** = Σxⱼ**a**_{,j}), a subspace of ℝᵐ.
- **Def 8.5 — Row space**: {**x**ᵀA}, a subspace of ℝⁿ.
- **Def 8.6 — Row rank and column rank**: the maximum number of independent rows or columns.
- **Def 8.7 — Row echelon form**: zero rows at the bottom and a staircase of leading entries. **Pivot elements.** The book does *not* require pivots to be 1.

## Theorems

- **Thm 8.2** — Gaussian elimination does not change the **row space**. The text stresses that the column space *is* changed.
- **Thm 8.3** — The non-zero rows of the echelon form R are a basis of the row space. The pivot columns of R identify which **columns of the original A** form a column-space basis.
- **Thm 8.4** — Row rank = column rank. The proof factors A = CB through a row-space basis and then applies the argument to Aᵀ. Hence rank(A) = rank(Aᵀ).
- **Thm 8.5** — rank = the number of pivots.
- **Thm 8.6** — rank(BC) ≤ min(rank B, rank C).
- **Thm 8.7** — **x**_tot = **x**_p + **x**_h. II 8.3 shows the null-space line translated by the particular solution.
- **Thm 8.8 — Dimension theorem**: rank(A) + nullity(A) = n, the number of columns. Interpretation: rank is the dimensions that "survive", nullity the dimensions that are "collapsed".
- **Thm 8.9** — rank = the largest r with a non-zero r×r minor. Consequence: an invertible n×n matrix has rank n.

## Worked examples

- Ex 8.4 — A 4×5 matrix with nullity 2; null-space basis (−½, −4, 1, 0, 0) and (−5/2, 3, 0, −2, 1).
- Exs 8.5 and 8.7 — Row-space basis and column-space basis (columns 1, 2 and 4 of A); rank 3.
- Ex 8.6 — Columns (1,2,3), (4,1,−3), **a**₃ = 2**a**₁ − 3**a**₂ = (−10, 1, 15). The column space is a plane, so the rank is 2. *(The third column displayed in the source is (15?), which is truncated in the extraction. The relation is stated explicitly.)*
- Ex 8.8 — Checks the dimension theorem (2 + 3 = 5).
- **Ex 8.9 — Projection onto a plane as a matrix** A = I − **nn**ᵀ/(**n**·**n**): rank 2, nullity 1, and the null space is span(**n**). This revisits Ex 3.10.
- Ex 8.10 — A 4×6 matrix with rank 4 and nullity 2; pivot columns 1, 3, 4, 6.
- Ex 8.11 — Rank via minors. det = 0 is **left as an exercise**. D₁₁ through D₁₄ are 0 and D₂₁ = 1, so the rank is 3.
- **Ex 8.12 — Structure from sound (time of arrival).** With d²ᵢⱼ = ‖**r**ᵢ − **s**ⱼ‖², the double-differenced "compaction matrix" factors as B = RᵀS, where Rᵀ has 3 columns, so **rank B ≤ 3**. Factorising B is said to be out of scope (it hints at the SVD).

## Errata and imprecisions noticed in the source

These are useful for a "find the error" exercise, used carefully and without mocking the source.

- Ex 8.8 writes "m = 5 is the number of columns"; it should be n = 5.
- Ex 8.10 says "the solution will lie in the row space of A". Strictly, only the minimum-norm solution lies in the row space; the general solution is particular + null space.
- The text below Thm 8.7 says "**x**_p lies in the column space". In fact **y** lies in the column space, and **x**_p lives in ℝⁿ.
- The proof of Thm 8.3(ii) says "leading 1" even though the book does not normalise pivots.

## Notation

- rank(A), nullity(A), rowrank, colrank.
- **x**_h and **x**_p.
- The augmented matrix (A \| **0**).
- R for the echelon form.

## Prerequisites

- Ch. 5: elimination, homogeneous systems, independence and span.
- Ch. 6: matrices, column view, transpose.
- Ch. 7: minors, determinants.
- Ch. 3: projection.

## Connections

- The null space is the kernel of a linear map and the column space is its image (Ch. 9).
- Eigenspaces are the null spaces of A − λI (Ch. 10).
- Low-rank structure → SVD (enrichment).
- Invertibility ⇔ full rank ⇔ det ≠ 0 (Ch. 7).

## Proposed exercise topics

1. Subspace tests: lines and planes through the origin vs not; the solution set of an inhomogeneous system is not a subspace; the union of two subspaces is not a subspace but the intersection is.
2. Computing null-space, column-space and row-space bases and the rank; checking the dimension theorem.
3. Conceptual:
   - why elimination preserves the row space but not the column space (with a counterexample);
   - rank as the "surviving dimensions";
   - predicting the rank of special matrices: the outer product **uv**ᵀ has rank 1, the projection matrix has rank 2, [[1,2,3],[4,5,6],[7,8,9]] has rank 2.
4. Proofs:
   - rank(A) = rank(Aᵀ);
   - rank(AB) ≤ min;
   - the general solution = particular + homogeneous (both directions);
   - Ax = b is solvable ⇔ **b** ∈ col(A) ⇔ rank(A) = rank([A \| **b**]) (Rouché–Capelli; enrichment, but derivable);
   - rank 1 ⇔ A = **uv**ᵀ;
   - rank(A + B) ≤ rank A + rank B.
5. A parameter-dependent rank: for which k does the rank drop?
6. Python:
   - row echelon form / RREF from scratch with a tolerance;
   - rank, null-space and column-space bases from it;
   - comparison with `numpy.linalg.matrix_rank`;
   - an experiment on numerical rank with noise (singular values, enrichment);
   - a structure-from-sound simulation: generating microphones and sources, building B, and checking rank ≤ 3.
7. Applications:
   - sensor-network localisation (structure from sound / motion);
   - circuit and network topology (the rank of the incidence matrix gives the number of independent loops);
   - robot kinematic redundancy (the null space of a Jacobian gives self-motion);
   - controllability rank test (enrichment, building on rank);
   - data matrices / low-rank image approximation (enrichment).
8. Integrated challenge: the structure-from-sound rank experiment, or a full "four fundamental subspaces" analysis of a Jacobian of a 3-link planar arm.
