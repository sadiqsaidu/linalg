# Chapter 10 — Eigenvalues and Eigenvectors: research notes

**Source:** <https://immersivemath.com/ila/ch10_eigen/ch10.html>, checked 2026-12-16.
**Status:** I read the whole chapter text. A few displayed equations are empty in the text extraction:

- the definitions (10.52), (10.75), (10.129) and (10.141);
- the strict-inequality rows of Def 10.7, truncated at the "<" character.

Their content is unambiguous from the surrounding text.

## Section outline

- 10.1 Introduction
- 10.2 Eigenvalues and Eigenvectors
- 10.3 Calculating Eigenvalues and Eigenvectors
- 10.4 Diagonalization
- 10.5 Diagonalization of symmetric matrices
- 10.6 Max Elongation of a Vector During Linear Mapping
- 10.7 Miscellaneous Results on Eigenvalues and Eigenvectors
- 10.8 Eigenvalues and Eigenvectors are Useful
- 10.9 Outlook

## Opening motivation

- **Ex 10.1 — Eigenfaces.** Faces are synthesised as **O** + x₁**E**₁ + x₂**E**₂, where **E**₁ and **E**₂ are the top eigenvectors of the covariance matrix of 23 face images (II 10.1). The chapter mentions compression and recognition.
- **Ex 10.2 — PageRank toy model.** Four pages with link matrix A (column-stochastic) and damping B = 0.15·(1/4)**J** + 0.85A. The stationary vector B**p** = **p** is **p** ≈ (0.43, 0.31, 0.22, 0.04).

## Key definitions

- **Def 10.1** — An eigenvector is a non-zero **v** with A**v** = λ**v**; λ is the eigenvalue. The same definition applies to linear mappings F, so it is independent of coordinates.
  - **II 10.3 — the "Find the eigenvector" game** shows ‖F(**v**)‖/‖**v**‖.
- **Ex 10.4 / II 10.4** — For unit inputs, the tips of the outputs trace an **ellipse**, with maximum and minimum elongation in perpendicular directions.
- **Def 10.2** — The characteristic polynomial p_A(λ) = det(λI − A). *Note the sign convention λI − A.* The text remarks that numerical eigen-solvers in practice do not use polynomial roots; rather, polynomial roots are computed via eigenvalues.
- **Def 10.3 / 10.4** — Diagonalisable map or matrix: A = VDV⁻¹.
- **Def 10.5** — Algebraic multiplicity, eigenspace (= the null space of λI − A), geometric multiplicity.
- **Def 10.6** — Complex eigenvalues and eigenvectors.
- **Def 10.7** — Definiteness: positive, semi- and negative definite, indefinite, defined through **v**ᵀA**v**.
- Trace tr(A), introduced in Thm 10.13.

## Theorems

- **Thm 10.1** — Non-zero multiples of eigenvectors are eigenvectors.
- **Thm 10.2** — p_A has degree n, and its roots are the eigenvalues (via Thm 7.10).
- **Ex 10.5** — A = [[5/2, −3/4],[2, 0]] has λ = 1 with eigenvector (1,2) and λ = 3/2 with eigenvector (3,4). II 10.5 notes that the eigenvectors are close in direction.
- **Thm 10.3** — Diagonalisable ⇔ there is a basis of eigenvectors. The columns of V are the eigenvectors and D holds the eigenvalues. The proof goes through AV = VD.
- **Thm 10.4** — n distinct eigenvalues ⇒ diagonalisable. Eigenvectors for distinct eigenvalues are independent (proof by induction: multiply by A and subtract λ_k times the original combination).
- Ex 10.7: 2I is diagonalisable despite a double root.
- **Ex 10.8**: [[1,1],[0,1]] is *not* diagonalisable (Jordan block).
- **Thm 10.5** — Geometric multiplicity ≤ algebraic multiplicity (proof via a basis extension giving a block-triangular form).
- **Thm 10.6** — Diagonalisable ⇔ geometric multiplicity = algebraic multiplicity for every eigenvalue ⇔ the dimensions of the eigenspaces sum to n.
- Remark: random matrices are diagonalisable with probability 1.
- **Thm 10.7** — A symmetric real matrix has real eigenvalues. The proof uses **v̄**ᵀA**v**; the same argument works for Hermitian matrices.
- **Thm 10.8 — Spectral theorem**: A = UDUᵀ with U orthogonal. Proof by induction via Q with **q**₁ an eigenvector; symmetry forces **w** = **0**.
- **Thm 10.9** — Definiteness ⇔ the signs of the eigenvalues.
- **10.6 — Max elongation.** s² = **v**ᵀAᵀA**v**/**v**ᵀ**v**, a Rayleigh quotient of the PSD matrix AᵀA. The maximum and minimum are at the eigenvectors of AᵀA for the largest and smallest eigenvalues. The proof uses partial derivatives and a rank/minor argument (uses Thms 8.8 and 8.9).
  - *Note:* the maximal elongation is √d₁, not d₁; the text says "maximum elongation d₁", which refers to s². This is the singular value, which hints at the SVD.
  - Ex 10.9: A = (1/10)[[8,6],[6,17]] is symmetric; for symmetric A the elongation directions are the eigenvectors of A itself.
  - Change of coordinates **x** = V**x̃** gives **ỹ** = D**x̃** (10.76–10.77).
- **Thm 10.10** — If A**v** = λ**v** and B**v** = μ**v**, then **v** is an eigenvector of cA (eigenvalue cλ), A + dI (λ + d), Aⁿ (λⁿ), A⁻¹ (1/λ) and A + B (λ + μ, for a **shared** eigenvector).
- **Thm 10.11** — p_A = p_{Aᵀ}: same eigenvalues, possibly different eigenvectors.
- **Thm 10.12** — Similar matrices VAV⁻¹ have the same characteristic polynomial.
- **Thm 10.13** — det A = Πλᵢ and tr A = Σλᵢ (compare the coefficients of p_A).

## Applications (10.8)

- **Ex 10.10–10.11** — Aⁿ = VDⁿV⁻¹. [[0.68, −0.24],[−0.24, 0.82]] = U diag(0.5, 1) Uᵀ with U = [[0.8, −0.6],[0.6, 0.8]]. The limit as n → ∞ is [[0.36, −0.48],[−0.48, 0.64]], a projection onto the λ = 1 eigenvector.
- **Ex 10.12 — PageRank by power iteration** **w**_{k+1} = B**w**_k. B has eigenvalues 1, 0.42, −0.42, 0, so the error shrinks about 1000× every 10 iterations.
- **Ex 10.13** — Eigen-analysis of the shadow matrix from Ex 9.7: p(λ) = (λ − 1)²λ. The eigenspace for λ = 1 is the ground plane y = 0; the λ = 0 eigenvector is the sun direction (0.5, 1, 0.25). The eigen-decomposition gives a geometric interpretation (II 10.7).
- **Ex 10.14–10.16 — Waves and vibrations.**
  - One-mass string: x″ = −(4T/ml)x.
  - Three masses: **x**″ = q²·tridiag(1, −2, 1)**x**. Decoupling via the orthogonal eigen-decomposition gives normal modes and eigenfrequencies √(−λᵢ); initial conditions fix amplitudes and phases.
  - Forced vibration (**x**″ = A**x** + **u** cos ωt): **x**₀ = (−ω²I − A)⁻¹**u**₀ gives **resonance** when −ω² is an eigenvalue. Poles and the transfer function are mentioned; examples are the Broughton bridge (1831) and the Tacoma Narrows bridge, the latter noted as possibly flutter rather than resonance.
- **Ex 10.17 — Covariance matrix** C = (1/n)Σ(**x**ᵢ − **m**)(**x**ᵢ − **m**)ᵀ, which is symmetric PSD. Eigenvectors give the principal directions and √λ the standard deviation along each (II 10.10).
- **Ex 10.18 — Eigenfaces**: column stacking (vec), 81×41 images giving N = 3321, mean face, covariance matrix, top two eigenvectors.
- **10.9 Outlook — Ex 10.19** — e^{λx} is an eigenfunction of d/dx.

## Errata and imprecisions noticed in the source

These are for instructor awareness and possible "spot the error" exercises.

- Ex 10.6 refers to "the two roots (2 and 3)"; they should be 1 and 3/2.
- The text after Thm 10.6 swaps the roles of Ex 10.7 and Ex 10.8: the geometric multiplicity of 2I is 2, and of the Jordan block it is 1.
- Ex 10.15 introduces q = 4T/(ml) and then uses q² as the factor. Consistently, q² = 4T/(ml).
- The proof of Thm 10.9 writes A = UᵀDU, whereas Thm 10.8 writes A = UDUᵀ. Both are fine with the corresponding change of coordinates, but the notation is inconsistent.
- In 10.6, "maximum elongation d₁" should be √d₁ for s, or d₁ for s².
- In Ex 10.17, "symmetric (and positive definite)" should be positive *semi*-definite in general.
- Ex 10.12 lists the eigenvalues of the PageRank matrix B as 1, 0.42, −0.42, 0. An exact computation with sympy, in `scripts/verify/verify_ch10.py`, gives the characteristic polynomial $\lambda(\lambda-1)(\lambda+17/40)^2$. The eigenvalue −0.425 is *double* with a one-dimensional eigenspace, so B is not diagonalisable, while ILA's argument assumes diagonalisation. Power iteration still converges; the error then behaves like $k\,0.425^k$, so ILA's "factor 1000 per 10 iterations" remains roughly right. This is used in the extension of CH10-PY02.

## Notation

- λ, μ for eigenvalues.
- p_A(λ) for the characteristic polynomial.
- V, D for the eigen-decomposition; U for orthogonal eigenvector matrices.
- tr for the trace.
- Bars for complex conjugates.

## Prerequisites

- Ch. 7: det, the characteristic polynomial, invertibility.
- Ch. 8: null space, rank, the dimension theorem.
- Ch. 9: linear maps and transformation matrices.
- Ch. 6: change of basis, orthogonal matrices.
- Ch. 5: elimination for the eigenvectors.
- Ch. 3: dot products, orthonormal bases.

## Connections

- Synthesises the whole book: the null space of λI − A (Ch. 8), det (Ch. 7), maps (Ch. 9), orthogonal matrices (Ch. 6) and projection (Ch. 3).
- Looking beyond the book: the SVD (hinted at by max elongation and the factorisation of B in Ch. 8), PCA, linear ODE stability, and Markov chains.

## Proposed exercise topics

1. Computing eigenvalues and eigenvectors of 2×2 and 3×3 matrices (triangular, symmetric, rotation with complex eigenvalues, projection, reflection, shear); geometric prediction of the eigenvectors before computing.
2. Diagonalisation, Aⁿ, the limit of Aⁿ; non-diagonalisable cases and multiplicities.
3. Proofs:
   - the eigenvalues of a triangular matrix are its diagonal entries;
   - A is invertible ⇔ 0 is not an eigenvalue;
   - eigenvectors for distinct eigenvalues are independent (n = 2, 3, guided);
   - eigenvectors of a symmetric matrix for distinct eigenvalues are orthogonal;
   - tr(AB) = tr(BA), and hence the trace is invariant under similarity;
   - the eigenvalues of an orthogonal matrix have \|λ\| = 1;
   - the eigenvalues of a projection are 0 and 1;
   - AᵀA is PSD;
   - Cayley–Hamilton for 2×2 (enrichment).
4. Conceptual: the eigen-game interpretation; a rotation has no real eigenvectors; why the eigenvalues of a shear are 1 but it is not diagonalisable; that A + B generally does *not* have eigenvalues λ + μ unless the eigenvector is shared.
5. Python:
   - 2×2 eigen-solver from the characteristic polynomial (and discriminant) from scratch;
   - power iteration and inverse iteration from scratch;
   - PageRank on a small web graph;
   - normal modes of an n-mass string (with an animation or plot);
   - PCA on 2D synthetic data and on small images;
   - max elongation vs `numpy.linalg.svd`.
6. Applications:
   - vibration modes and resonance (mechanics);
   - stability of discrete linear systems **x**_{k+1} = A**x**_k (control: spectral radius < 1);
   - continuous-time **x**′ = A**x** stability (Re λ < 0; enrichment building on Ex 10.16's poles);
   - Markov chains and PageRank;
   - PCA for sensor data (machine learning);
   - principal stress/inertia axes (symmetric tensor eigen-analysis, mechanics);
   - Fibonacci / linear recurrences via diagonalisation.
7. Integrated challenge: modal analysis of a mass–spring chain (eigen-decomposition, decoupling, resonance curve), or a mini-PageRank + PCA project.
