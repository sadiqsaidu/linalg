# Chapter 2 — Vectors: research notes

**Source:** <https://immersivemath.com/ila/ch02_vectors/ch02.html>, checked 2026-12-16.
**Status:** I read the whole chapter text, including the captions of every interactive illustration (IIs 2.1–2.23).

## Section outline

- 2.1 Points and Vectors
- 2.2 Vector Addition
- 2.3 Scalar Vector Multiplication
- 2.4 Properties of Vector Arithmetic
- 2.5 Vector Bases and Coordinates
- 2.6 Vector Spaces with More Than 3 Dimensions
  - 2.6.1 The General Definition
- 2.7 Summary

## Opening motivation

The chapter opens with **II 2.1**, a playable *Breakout* game. The ball's velocity is a vector made of a direction and a speed. Later in the game the speed rises by 50%, which the book uses as its first example of scaling a vector by 1.5.

## Key definitions

| # | Name | Content |
|---|---|---|
| Def 2.1 | Vector | A directed line segment AB→. Two segments that can be moved onto each other (same direction and length) are the same vector. Short form: bold **v**. The book treats directed segments and vectors as the same thing. Terminology: *tail point* and *tip point*. A vector is fully defined by its direction and its length; it has no fixed starting position (II 2.3: two 80 kg people analogy). |
| Def 2.2 | Zero vector | **0** = AA→, with ‖**0**‖ = 0. |
| (unnumbered) | Parallel | Same or opposite direction; written **u** ∥ **v** (Eq. 2.4). **0** is parallel to every vector. |
| (notation) | Length | ‖**v**‖ is a scalar. How to compute it is deferred to Ch. 3. ‖AB→‖ = ‖BA→‖. |
| Def 2.3 | Vector addition | Tip-to-tail construction; the parallelogram view (II 2.5, 2.6 in 3D: **u**, **v** and **u**+**v** are coplanar). |
| Def 2.4 | Scalar vector multiplication | k**v** is parallel to **v**, with length \|k\|‖**v**‖, the same direction if k > 0 and the opposite direction if k < 0; 0**v** = **0**. *Corollary:* **u** = k**v** ⇒ **u** ∥ **v**. |
| Def 2.5 | Column vector notation | Relative to a basis; components v₁, v₂, v₃ or v_x, v_y, v_z; compact form (w₁, w₂, w₃) with commas. |
| Def 2.6 | Transpose of a vector | Column ↔ row, order preserved; (**v**ᵀ)ᵀ = **v**. |
| Def 2.7 | Row vector notation | **v**ᵀ = (v_x v_y), with no commas. |
| Def 2.8 | Standard basis | **e**₁ = (1,0), **e**₂ = (0,1) in 2D; the 3D analogue; in nD, **e**ᵢ has a single 1 in position i. |
| Def 2.9 | Real coordinate space ℝⁿ | n-tuples with componentwise addition and scaling; Theorem 2.1 holds. |
| Def 2.10 | Basis in ℝⁿ | {**e**₁,…,**e**_m} such that every **u** has *unique* coordinates with **u** = Σ uᵢ**e**ᵢ. |
| Ex 2.11 | Canonical basis of ℝⁿ | |
| Def 2.11 | Vector space | A set V and a field F with addition and scaling such that the properties in Theorem 2.1 hold. Fields mentioned: ℝ, ℂ, ℤ₃. |
| Def 2.12 | Basis in a vector space; dimension | m = the number of basis vectors. The book says this is "well-defined", to be shown later. |

## Theorems

- **Thm 2.1 — Properties of vector arithmetic**, items (i)–(x):
  - (i) commutativity
  - (ii) associativity
  - (iii) zero
  - (iv) negative
  - (v) k(l**v**) = (kl)**v**
  - (vi) 1**v** = **v**
  - (vii) 0**v** = **0**
  - (viii) k**0** = **0**
  - (ix) k(**u**+**v**) = k**u** + k**v**
  - (x) (k+l)**v** = k**v** + l**v**

  The proofs are geometric. (i) and (ii) use IIs 2.10–2.11. (ix) uses similar triangles (II 2.12). **The proof of (v) is "left as an exercise for the reader"**, and so, implicitly, is (x).
- **Thm 2.2 — Middle point formula**: OM→ = ½(OA→ + OB→), with the shorthand M = ½(A + B). Proof: go via A and via B, then add.
- **Thm 2.3 — Coordinate in one dimension**: for **e** ≠ **0**, every **v** on the line has a unique x with **v** = x**e**.
- **Thm 2.4 — Coordinates in two dimensions**: for non-parallel **e**₁ and **e**₂, unique (x, y). Existence comes from a parallel-line construction; uniqueness is proved by contradiction (otherwise **e**₁ = k**e**₂).
- **Thm 2.5 — Coordinates in three dimensions**: for three vectors with no plane parallel to all of them, unique (x, y, z). The proof projects onto the plane π₁₂ along **e**₃.
- **Thm 2.6** — Each m-dimensional vector space over ℝ is "the same thing" as ℝᵐ (identification by coordinates).

## Worked examples and illustrations

- **Ex 2.1** — Vector subtraction **u** − **v** = **u** + (−1)**v**. It equals the vector from the tip of **v** to the tip of **u** (II 2.8).
- **Ex 2.2** — A box built from three mutually perpendicular vectors; many paths lead to the same corner (II 2.9).
- **Ex 2.3** — Adding three vectors; the closed triangle when the sum is **0** (II 2.13).
- **Ex 2.4** — The Sierpinski triangle via repeated midpoints (II 2.15).
- **Ex 2.5** — The centre of mass (centroid) formula OM→ = ⅓(OA→ + OB→ + OC→), proved by vector algebra. The median is divided 2:1. Physical interpretation: balancing point and equal point masses.
- **Ex 2.6** — Componentwise computation: **u** + **v** − 2**w** = **0** for **u** = (3,−4,7), **v** = (1,2,5), **w** = (2,−1,6).
- **Ex 2.7** — Addition in the standard basis (II 2.21).
- **Ex 2.8** — The same point in different bases has coordinates (2,1), (1,1), (3,1). **Nearly parallel basis vectors make the coordinates blow up** (II 2.22), an early hint of ill-conditioning.
- **Ex 2.9** — Intuition for uniqueness (II 2.23).
- **Ex 2.10** — Arithmetic in ℝ⁵.
- **Ex 2.12** — Polynomials of degree ≤ 2 form a vector space.
- **Ex 2.13** — Grey-scale images form a vector space.
- **Ex 2.14** — ℤ₃ⁿ (arithmetic mod 3).
- II 2.17 — Map coordinate systems: upside-down, unequal axis lengths, rotated, arbitrary non-parallel axes.

## Notation

- Points: capital italics A, B, Q.
- Vectors: bold lower case, or AB→.
- Length: ‖**v**‖.
- Scalars: lower case.
- Parallel: ∥.
- Transpose: ᵀ.

## Prerequisites

Chapter 1 (notation, absolute value). The ideas of similar triangles and parallel lines.

## Connections

- Length ‖**v**‖ is computed in Ch. 3 (dot product).
- Ch. 3 shows that the standard basis is orthonormal.
- Uniqueness of coordinates → linear independence (Ch. 5.8) and basis/span (Ch. 5.9).
- Change of basis (Ch. 5.10, 6.8).
- Nearly parallel basis → determinant near zero (Ch. 7) and numerical conditioning.
- Abstract vector spaces (polynomials, images) reappear in linear mappings (Ch. 9).
- Midpoint and centroid → affine combinations in graphics.

## Proposed exercise topics

1. Geometric constructions: tip-to-tail sums, differences, scaling; reading **u** − **v** as the vector between tips.
2. Proving rule (v) and rule (x) of Thm 2.1 (explicitly left to the reader), plus deriving derived rules from the axioms (uniqueness of **0**, (−1)**v** = −**v**, k**v** = **0** ⇒ k = 0 or **v** = **0**).
3. Midpoint, centroid, section formula for ratio m:n; parallelogram diagonals bisect each other; the midpoint quadrilateral (Varignon) is a parallelogram.
4. Coordinates in non-standard bases: computing them by solving 2×2 systems by hand; the near-parallel blow-up.
5. Proving uniqueness of coordinates; counterexamples when the basis vectors are parallel.
6. Abstract vector spaces: polynomials, images, ℤ₃ⁿ; checking the axioms; non-examples (the positive quadrant, vectors with x + y = 1).
7. Python: a vector class from scratch (add, scale, sub, equality with tolerance); Sierpinski via midpoints and the chaos game; coordinate computation in a 2D basis.
8. Applications: relative velocity (aircraft with wind, a boat crossing a river), resultant force on a node (statics), centroid of a robot's support polygon, image blending as a vector operation (computer vision), and a velocity update in a simple game loop.
9. Integrated challenge: the Breakout-style reflection-free particle simulation and the centroid/median theorem in a tetrahedron (the 3:1 ratio).
