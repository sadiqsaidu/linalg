# Chapter 4 — The Vector Product: research notes

**Source:** <https://immersivemath.com/ila/ch04_vectorproduct/ch04.html>, checked 2026-12-16.
**Status:** I read the whole chapter text and its figure captions.

## Section outline

- 4.1 Introduction
- 4.2 Orientation
- 4.3 Definition of Vector Product
- 4.4 Rules and Properties
- 4.5 Scalar Triple Product
- 4.6 Vector Triple Product
- 4.7 Examples
- 4.8 Followup on the Introduction Example

## Opening motivation

**Lambert's law** says that diffuse brightness ∝ cos θ = **n**·**l** for unit vectors. Shading a tessellated torus (II 4.2) needs triangle normals, and the vector (cross) product gives them.

## Key definitions and concepts

### Orientation (4.2)

- **2D:** anticlockwise is positive. **u**, **v** are positively oriented if rotating **u** anticlockwise reaches the direction of **v** through the smallest angle. Parallel vectors have no orientation.
- **3D:** **u**, **v**, **w** are positively oriented if, viewed from the tip of **w**, the pair **u**, **v** is positively oriented. Positively oriented means **right-handed** (thumb, index finger, middle finger).
- The standard basis **e**_x, **e**_y, **e**_z is right-handed, and so are its cyclic shifts. The other three permutations are left-handed.

### Def 4.1 — Vector product

**u** × **v** is the vector with these three properties:

1. It is orthogonal to both **u** and **v**.
2. ‖**u** × **v**‖ = ‖**u**‖‖**v**‖ sin[**u**, **v**].
3. **u**, **v**, **u** × **v** are positively oriented.

Consequences: **u** × **u** = **0**, and the product is **0** for parallel or zero vectors. ‖**u** × **v**‖ is the area of the parallelogram (Eq. 4.6), and the triangle area is half of that, which links back to Ex 3.7.

### Three geometric pictures

- The parallelogram area (II 4.8).
- **Project v onto the plane ⊥ u, then rotate it by 90° and scale it by ‖u‖** (II 4.9).
- The intersection direction of two planes with normals **u** and **v**. The text says: "left for the reader to draw on paper".

### Def 4.2 — Scalar triple product

The scalar triple product is (**u** × **v**)·**w**. The text notes that this is the 3×3 determinant (Ch. 7).

## Theorems

- **Thm 4.1** — Rules for the vector product:
  - (1) anticommutativity
  - (2) and (3) distributivity; (2) is argued *intuitively* via the projection picture, "there are more formal proofs"
  - (4) k(**u** × **v**) = (k**u**) × **v** = **u** × (k**v**)
- Eq. 4.11–4.12: **e**₁ × **e**₂ = **e**₃ (cyclic) for any right-handed orthonormal basis.
- **Thm 4.2** — The component formula (u_y v_z − u_z v_y, u_z v_x − u_x v_z, u_x v_y − u_y v_x), proved by expanding with the rules. Two memory aids: **Sarrus' rule**, and 2×2 "determinants" with a minus sign on the middle component (Eq. 4.20).
- **Thm 4.3** — The signed volume of a parallelepiped is (**u** × **v**)·**w**, with sign + for a positively oriented triple and − for a negatively oriented one. Proof: base area × signed height. Cyclic invariance (Eq. 4.25) and the sign rules (Eq. 4.26) follow. For a right-handed orthonormal basis, (**e**₁ × **e**₂)·**e**₃ = 1.
- **Thm 4.4** — **u** × (**u** × **v**) = (**u**·**v**)**u** − (**u**·**u**)**v**. The proof compares the squared lengths and directions of **v** − proj_**u** **v** and the triple product.
- **Thm 4.5** — **Lagrange's formula ("BAC−CAB")**: **u** × (**v** × **w**) = (**u**·**w**)**v** − (**u**·**v**)**w**. The proof decomposes **u** = a**v** + b**w** + c(**v** × **w**). The chapter then uses it to show that the **cross product is not associative** (Eqs. 4.38–4.42).
- **Thm 4.6** — The **Jacobi identity**.

## Examples

- Ex 4.1 — (**u** + **v**) × (**u** − **v**) = −2 **u** × **v**, with a geometric area interpretation (II 4.10).
- Ex 4.2 — **2D orientation test** s = u_x v_y − u_y v_x, obtained by embedding the vectors with z = 0.
- Ex 4.3 — Normal and plane equation of a triangle: (**u** × **v**)·(P − A) = 0, i.e. a scalar triple product.
- Ex 4.4 — **Volume of a tetrahedron** = ⅙\|(**u** × **v**)·**w**\|. "The reader is encouraged to try to show this with pen and paper."
- Ex 4.5 — **An orthonormal basis from two vectors**: **e**₁ = **u**/‖**u**‖, **e**₂ = normalised **u** × **v**, **e**₃ = **e**₁ × **e**₂.
- 4.8 — Triangle normal **n** = (P₁ − P₃) × (P₂ − P₃), normalised. The vertex order determines the direction of the normal (the winding order).

## Notation

× for the vector product. "Vector product" and "cross product" are used interchangeably. \|·\| with vertical bars is introduced for 2×2 determinants.

## Prerequisites

Ch. 3: dot product, projection, orthonormal basis, planes. Ch. 2: bases.

## Connections

- The scalar triple product is the 3×3 determinant (Ch. 7); its orientation sign is the sign of the determinant.
- **u** × **v** is linear in **v**, so it is a matrix [**u**]_× (Chs. 6 and 9; enrichment).
- The 2D orientation test is the 2×2 determinant.
- The construction of an orthonormal basis → orthogonal matrices (Ch. 6.9).
- Coplanarity ⇔ volume 0 ⇔ linear dependence (Chs. 5.8 and 7.8).

## Proposed exercise topics

1. Computing cross products; checking orthogonality; parallelogram and triangle areas; deciding orientation (by hand and with the 2D test).
2. Identities: (**u** + **v**) × (**u** − **v**); ‖**u** × **v**‖² + (**u**·**v**)² = ‖**u**‖²‖**v**‖² (Lagrange's identity); the BAC−CAB applications; the Jacobi identity; a counterexample to associativity with basis vectors.
3. Proofs:
   - tetrahedron volume = 1/6 (left to the reader);
   - the cross product is parallel to the intersection line of two planes (left to the reader);
   - the cyclic property; (**u** × **v**)·**u** = 0;
   - **u** × **v** = **0** ⇔ parallel;
   - the cancellation law fails: **a** × **b** = **a** × **c** does not imply **b** = **c**, but it does imply that **b** − **c** ∥ **a**.
4. Distance from a point to a 3D line, ‖(P − S) × **d**‖/‖**d**‖, and the distance between skew lines via the triple product.
5. Python: cross product from scratch with a test against `numpy.cross`; triangle normals of a mesh with consistent winding; signed volume of a closed mesh (divergence-theorem sum of tetrahedra); the orientation predicate and a convex-hull or point-in-polygon test.
6. Applications:
   - torque **τ** = **r** × **F** and angular momentum (mechanics, robotics);
   - Lorentz force **F** = q**v** × **B** (mechatronics: motors);
   - rigid-body velocity **v** = **ω** × **r**;
   - back-face culling via the normal and view direction (graphics);
   - a camera look-at frame via cross products (graphics and vision).
7. Integrated challenge: build a camera frame and flat-shade a tessellated object with Lambert's law, or compute the mass properties (volume, centroid) of a closed triangle mesh.
