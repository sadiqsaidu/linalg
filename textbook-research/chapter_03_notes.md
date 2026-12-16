# Chapter 3 — The Dot Product: research notes

**Source:** <https://immersivemath.com/ila/ch03_dotproduct/ch03.html>, checked 2026-12-16.
**Status:** I read the whole chapter text and the captions of all interactive illustrations (IIs 3.1–3.23).

## Section outline

- 3.1 Introduction
- 3.2 Definition and Applications
  - 3.2.1 Unit Vectors and Normalization
  - 3.2.2 Projection
  - 3.2.3 Rules and Properties
- 3.3 Orthonormal Basis
  - 3.3.1 Vector Length in Orthonormal Basis
- 3.4 Inequalities
- 3.5 Some Examples
- 3.6 Lines and Planes
  - 3.6.1 Lines
  - 3.6.2 Planes
- 3.7 Follow up on Ray Tracing

## Opening motivation

**II 3.1** is an interactive **ray tracer** of spheres with lights, a camera and reflection. The text says the dot product is used for ray–sphere intersection, for distances along a ray and for the law of reflection. "The dot product is really about metrics, i.e., how to measure angles and lengths."

## Key definitions

| # | Name | Content |
|---|---|---|
| (notation) | Angle | [**u**, **v**] is the smallest angle between the vectors, in [0, π]. **u** ⊥ **v** is orthogonal; collinear/parallel corresponds to angles 0 and π. |
| Def 3.1 | Dot product | **u**·**v** = ‖**u**‖‖**v**‖cos[**u**, **v**] when both vectors are non-zero, and 0 otherwise. The sign follows the angle: positive ⇔ acute, 0 ⇔ orthogonal, negative ⇔ obtuse (Eq. 3.2). Also called the "scalar product". |
| (3.2.1) | Unit vector and normalisation | **n** = **v**/‖**v**‖. For unit vectors, **u**·**v** = cos[**u**, **v**], which is used for shading. |
| Def 3.2 | Orthogonal projection | proj_**v** **u** = (**u**·**v**/‖**v**‖²) **v**, derived from right-triangle trigonometry. If ‖**v**‖ = 1 it is (**u**·**v**)**v**. |
| Def 3.3 | Orthonormal basis | **e**ᵢ·**e**ⱼ = δᵢⱼ. |
| Def 3.4 | Dot product in an orthonormal basis | Σ uᵢvᵢ. |
| Def 3.5 | Angles in higher dimensions | [**u**, **v**] = arccos(**u**·**v**/(‖**u**‖‖**v**‖)). In ℝⁿ the *angle is defined from* the dot product, not the other way round. |
| Def 3.6 | Parameterised line | P(t) = S + t**d**, with **d** ≠ **0** (explicit form). If ‖**d**‖ = 1 then \|t\| = ‖P(t) − S‖. |
| Def 3.7 | 2D implicit line | **n**·(P − S) = 0. Derived by eliminating t; **n** = (d_y, −d_x); ax + by + c = 0 versus y = kx + m, where vertical lines cannot be written as y = kx + m. In a non-orthonormal basis, **n** ≠ (d_y, −d_x) in general. |
| Def 3.8 | Parameterised plane | S + t₁**d**₁ + t₂**d**₂, with non-parallel directions. |
| Def 3.9 | Implicit plane | **n**·(P − S) = 0. Eliminating t₁ and t₂ is deferred to Ch. 5, and the relation between **n** and **d**₁, **d**₂ to Ch. 4 (cross product). |
| (3.6) | Edge equation / signed distance | e(P) = **n**·(P − S). Its sign gives the half-space; if ‖**n**‖ = 1 it is the signed distance. |

## Theorems

- **Thm 3.1 — Dot product rules**:
  - (i) commutativity
  - (ii) k(**u**·**v**) = (k**u**)·**v**
  - (iii) distributivity, proved geometrically via "the projection of a sum is the sum of the projections" (Fig. 3.5)
  - (iv) **v**·**v** = ‖**v**‖² ≥ 0, with equality only for **0**
- Length in an orthonormal basis: ‖**v**‖ = √(Σvᵢ²) (Eqs. 3.32–3.33), which is a proof of Pythagoras. The 3D version uses two right triangles (II 3.10). ‖k**v**‖ = \|k\|‖**v**‖ (Eq. 3.37).
- **Thm 3.2 — Cauchy–Schwarz** in ℝⁿ. The geometric proof uses \|cos\| ≤ 1. The ℝⁿ proof uses the discriminant of p(z) = Σ(uᵢz + vᵢ)² ≥ 0.
- **Thm 3.3 — Triangle inequality** (stated for ℝ³), proved by squaring. Equality holds iff the vectors are parallel with the same direction.
- Ex 3.2 derives the **law of cosines** from the dot product rules.

## Worked examples

- Ex 3.1 — Lengths 4 and 3 with angle π/4 give 6√2.
- Ex 3.3 — (1,2)·(3,1.5) = 6.
- Ex 3.4 — The angle between (1,2) and (3,1) is π/4.
- Ex 3.5 — **Parallelogram law** ‖**u**+**v**‖² + ‖**u**−**v**‖² = 2‖**u**‖² + 2‖**v**‖², with every rule annotated.
- Ex 3.6 — **Polarisation identity** **u**·**v** = ¼(‖**u**+**v**‖² − ‖**u**−**v**‖²).
- Ex 3.7 — **Triangle area via dot products**: a = ½√((**u**·**u**)(**v**·**v**) − (**u**·**v**)²).
- Ex 3.8 — Distance from (x, y) to the line through (2,1) with normal (3,4) is \|3x/5 + 4y/5 − 2\|.
- Ex 3.9 — **GPU rasterisation**: a pixel is inside a triangle iff all three edge equations are ≥ 0.
- Ex 3.10 — Orthogonal projection of a point onto a plane, Q = P − proj_**n**(P − S), with a proof that Q lies in the plane.
- Ex 3.11 — **Shadow projection** onto a plane: tᵢ = **n**·(S − L)/(**n**·**d**ᵢ). Discusses the division by zero when the ray is parallel to the plane, and the "anti-shadow" when the light is below the triangle.
- Ex 3.12 — **Ray–sphere intersection**: at² + 2bt + c = 0 with a = **d**·**d**, b = **d**·(S − C), c = ‖S − C‖² − r², giving t = (−b ± √(b² − ac))/a.
- Ex 3.13 — **Law of reflection** **r** = **i** − 2(**i**·**n**/‖**n**‖²)**n**; the proof that the angle of incidence equals the angle of reflection is done for unit vectors. **"Arbitrary lengths … left as an exercise."**

## Interactive figures

- II 3.8 — Sign of the dot product as the angle crosses π/2.
- II 3.15 — Lines in 1D, 2D and 3D; the speed of P(t) depends on ‖**d**‖.
- II 3.16 — Half-spaces of the edge function.
- II 3.19 — Point-to-plane projection.
- II 3.20 — Shadow.
- II 3.22 — Ray–circle intersection.
- II 3.23 — Reflection.

## Notation

- [**u**, **v**] for the angle (distinctive to this book).
- proj_**v** **u** for the projection.
- **u** ⊥ **v** for orthogonal.
- Points and vectors are mixed: P − S is a vector and S + t**d** is a point.

## Prerequisites

Ch. 1 (law of cosines, arccos). Ch. 2 (vectors, bases, scaling, length ‖k**v**‖ = \|k\|‖**v**‖).

## Connections

- The normal of a plane from two directions → the cross product (Ch. 4).
- Eliminating parameters → Gaussian elimination (Ch. 5).
- Orthonormal basis → orthogonal matrices (Ch. 6.9).
- Projection → a linear mapping (Ch. 9).
- Symmetric matrices / max elongation (Ch. 10) use dot products.
- Triangle area → determinant / cross product (Chs. 4, 7).

## Proposed exercise topics

1. Computing dot products and angles; sign reasoning; dot products from given lengths and angles; a non-orthonormal basis where Σuᵢvᵢ fails (needs the Gram matrix).
2. Projection: computing proj and the perpendicular component; proving the decomposition is orthogonal; idempotence of projection; projection onto a unit vector.
3. Proofs: the reflection law for arbitrary lengths (left as an exercise in the text); ‖**r**‖ = ‖**i**‖; Cauchy–Schwarz equality case; reverse triangle inequality; the parallelogram law characterising the norm; the polarisation identity; Pythagoras ⇔ orthogonality.
4. Lines and planes: explicit ↔ implicit conversion; point-to-line and point-to-plane distances; edge functions and point-in-triangle; vertical lines.
5. Python: dot, norm, angle, projection from scratch; clipping in arccos; a point-in-triangle rasteriser; a mini ray–sphere tracer producing an image with Lambertian shading (**n**·**l**); a Cauchy–Schwarz random test.
6. Applications: work W = **F**·**d** (mechanics); a Lambertian shading calculation; a robot's distance-to-wall sensor (signed distance to a plane); cosine similarity of documents/feature vectors (ML); correlation as a cosine of centred signals (signal processing).
7. Integrated challenge: build a small ray tracer (spheres, plane, shadow, reflection) using only dot products.
