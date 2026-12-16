# Chapter 5 — Gaussian Elimination: research notes

**Source:** <https://immersivemath.com/ila/ch05_gausselim/ch05.html>, checked 2026-12-16.
**Status:** I read the whole chapter text. A few equation bodies, such as the circuit system in Ex 5.2 and the system in (5.13)–(5.14), are rendered by scripts and did not come through in the text extraction. Their content can be reconstructed from the surrounding prose, which is how they are described below.

## Section outline

- 5.1 Introduction
- 5.2 Examples
- 5.3 Gaussian Elimination
- 5.4 Special Cases
- 5.5 The Homogeneous Case
- 5.6 Implicit and Explicit form
- 5.7 Theoretical Underpinning
  - 5.7.1 The Gaussian Elimination Rules
  - 5.7.2 The General Case
- 5.8 Linear Dependence and Independence
- 5.9 Spanning
- 5.10 Change of Basis

## Opening motivation

The chapter opens with **3D reconstruction from 671 photographs of Örebro Castle**: a point cloud computed by solving many linear systems (computer vision). Then comes the intersection of two lines in the form ax + by + c = 0. The chapter explains why that form is preferred to y = kx + m (it can represent vertical lines). II 5.4 shows an interactive line intersection.

## Motivating examples (5.2)

- **Ex 5.1 — Video compression.** RGB → YCbCr, as used in H.264: Y = 0.299R + 0.587G + 0.114B, and so on. Decoding (Y, Cb, Cr) = (180, 80, 150) means solving a 3×3 system.
- **Ex 5.2 — Electronic circuit.** Kirchhoff's voltage law gives 5 − I₂(1 kΩ) − I₂(2 kΩ) = 0 and 5 − I₃(4 kΩ) = 0. Kirchhoff's current law gives I₁ = I₂ + I₃.
- **Ex 5.3 — Fitting a circle through 3 points.** The substitution w = r² − u² − v² makes the system linear. The points are (−2,3), (−1,1), (−1,2).
- **Ex 5.4 — A 4000-year-old Babylonian problem**: ⅔x₁ + ½x₂ = 1100, x₁ + x₂ = 1800.

## Key definitions and results

- **Triangular system** and back-substitution (Fig. 5.8): 11z = −33, 2y + 3z = −5, …
- **Thm 5.1 / 5.2 — Gaussian elimination rules.** Swapping two rows, multiplying a row by a constant ≠ 0, and adding a multiple of another row to a row do not change the solution set. Proof (5.7.1): each operation is **invertible**, so the two systems imply each other. The proof uses the notions of implication (⇒) and equivalence (⇔) between systems. It gives a counterexample for multiplying by 0: x + y = 1 versus 0 = 0. It also notes that "multiply row by 5 and row by 2 and subtract" is a composition of legal rules.
- Pivoting by reordering when x₁ is missing from the first row (5.16 → 5.19, solution (4, 5, 6)).
- **Special cases (5.4)**: inconsistent systems (0 = 5) correspond to parallel lines. A row 0 = 0 gives a parameter, and the solution is a line P(t) = S + t**d**. In 3D there are many geometric configurations:
  - three planes through one point;
  - three planes through a common line (a pencil of planes);
  - a double plane;
  - one plane repeated three times.

  No-solution configurations, shown in II 5.12 and II 5.13 (including the example (5.31) with √6):
  - **three planes pairwise intersecting with no common point, even though no two are parallel**;
  - all three parallel;
  - two coincident and one parallel;
  - two parallel and one crossing.
- **Thm 5.3** — Every linear system has no solution, exactly one, or infinitely many. The general elimination proof introduces free variables and notes that the "dimension of the solution set" is captured by rank (Ch. 8).
- **Ex 5.5 — Vanishing coefficients**: skipping a column; two free variables.
- **5.5 — The homogeneous case.** The trivial solution always exists. The example (5.34) has the solution line (1/16, −5/8, 1)t.
- **5.6 — Implicit ↔ explicit.** Converting the parametric plane S = (0,0,1), **d**₁ = (3/2, 1, −1), **d**₂ = (0,1,2) to 2x − 2y + z − 1 = 0 by eliminating t₁ and t₂, and back again. **Parameterisations are not unique.**
- **Def 5.1 — Linear combination.**
- **Def 5.2 — Linear independence:** Σkᵢ**v**ᵢ = **0** only for k = 0.
- **Thm 5.4** — Dependent ⇔ one vector is a combination of the others.
- Exs 5.6–5.10:
  - the standard basis is independent;
  - (1,2,3) and (2,4,6) are dependent;
  - adding a vector to a dependent set keeps it dependent;
  - {**0**} is dependent and a single non-zero vector is independent;
  - (1,2,3), (2,3,4), (−1,0,1) are dependent (**w** = 3**u** − 2**v**), but they become independent when **w** is replaced by (−1,0,2).
- **Thm 5.5 — Basis theorem.** In the plane, two vectors form a basis ⇔ they are independent; the same holds for three vectors in 3D. Three or more vectors in the plane, and four or more in 3D, are always dependent.
- **Def 5.3 — Span** (of ℝⁿ): Σkᵢ**v**ᵢ = **u** is solvable for every **u**.
  - Ex 5.11: the same vectors span only the plane u₁ − 2u₂ + u₃ = 0.
  - With **w**′ they span ℝ³, with explicit coefficients k₁ = −6u₁ + 8u₂ − 3u₃, and so on.
- **Thm 5.6** — Basis ⇔ independent and spanning.
- **5.10 — Change of basis.** ê_j = Σᵢ xᵢⱼ**e**ᵢ implies u = X û. "Hats on the other side; rows become columns." This is continued in Ch. 6.

## Notation

- Systems are written in brace form.
- Matrix notation is not yet used: no augmented matrices (Ch. 6 introduces matrices).
- a_{kl}, b_k, N equations, M unknowns.

## Prerequisites

Ch. 2 (bases, coordinates, uniqueness theorems 2.4 and 2.5). Ch. 3 (lines and planes, implicit and explicit forms).

## Connections

- Implicit and explicit forms tie back to Ch. 3.
- Matrix form A**x** = **b** and the inverse via elimination (Ch. 6).
- Determinant ≠ 0 ⇔ unique solution (Ch. 7).
- The number of free variables gives nullity and rank (Ch. 8).
- The kernel of a linear map (Ch. 9).
- The eigenvector computation solves a homogeneous system (Ch. 10).

## Proposed exercise topics

1. Solving systems by hand; interpreting each step with the three rules; classifying solution sets.
2. Geometric classification of 3-plane configurations from the elimination result. Constructing systems with prescribed behaviour (for example, no two planes parallel but no solution).
3. A parameter-dependent system: for which k is there a unique solution, none, or infinitely many?
4. Proofs: equivalence of systems under the row operations; why multiplying by 0 is not allowed; the homogeneous solution set is closed under addition and scaling; the general solution = particular + homogeneous; the three-outcome theorem (if two solutions exist, then infinitely many: **x**₁ + t(**x**₂ − **x**₁)).
5. Linear (in)dependence and span; the basis theorem; why n + 1 vectors in ℝⁿ are dependent.
6. Change of basis in 2D: deriving the coordinate relation and computing it.
7. Python: Gaussian elimination with back-substitution from scratch, with partial pivoting; detection of inconsistent and underdetermined systems; parametric output; comparison with `numpy.linalg.solve`; a growth-factor / pivoting experiment (enrichment); circle fit; RGB↔YCbCr round trip.
8. Applications:
   - circuit analysis (Kirchhoff);
   - chemical-equation balancing (homogeneous system);
   - static truss forces;
   - traffic and network flow (free variables);
   - polynomial interpolation / trajectory planning for a robot joint (cubic through boundary conditions);
   - 3D reconstruction as triangulation of two rays (least squares is enrichment).
9. Integrated challenge: a robust solver library that reports the solution type and parametrisation; or a cubic-spline robot trajectory.
