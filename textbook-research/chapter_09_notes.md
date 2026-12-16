# Chapter 9 — Linear Mappings: research notes

**Source:** <https://immersivemath.com/ila/ch09_linear_mappings/ch09.html>, checked 2026-12-16.
**Status:** I read the whole chapter text. It is the shortest of the core chapters.

## Section outline

- 9.1 Introduction
- 9.2 Transformation Matrices
- 9.3 Composite Linear Mappings
- 9.4 Inverse Mapping

## Opening motivation

**Ex 9.1 — Block transform image compression.** A 4×4 block is stacked into **x** ∈ ℝ¹⁶ and transformed as **y** = A**x**. Most coefficients are near zero, so they compress well; decoding uses A⁻¹ŷ. II 9.2 drags a 4×4 window over an image to show the reduced variability. The text notes that real codecs use a fast but equivalent algorithm. (This alludes to the DCT and Hadamard-type transforms without naming them.)

## Key definitions

- **Def 9.1 — Mapping** F: N → M, with notation y = F(x). A rule that gives **exactly one** output per input; the circle x² + y² = 1 is a non-example.
- **Def 9.2 — Domain, codomain, range/image** V_F = {F(x) \| x ∈ N}. Example: y = x² has range ℝ≥0.
- Examples of vector maps:
  - (9.5) projection onto the **e**₁-axis (II 9.5), whose image is the x-axis;
  - (9.6) rotation by π/3 (II 9.6).
- **Transformation matrix**: when **y** = A**x** with *constant* A.
  - Non-example (9.10): y₁ = x₁x₂ + x₂, y₂ = x₁ + e^{x₂}. The "fake" matrix depending on **x** is not allowed.
- **Def 9.3 — Linear mapping**: additivity F(**x**′ + **x**″) = F(**x**′) + F(**x**″) and homogeneity F(λ**x**) = λF(**x**).
- **Ex 9.2 — Shopping cart → cost**: the price is a 1×3 matrix. The chapter discusses the limits of linear models ("buy 3 for the price of 2", buying vs selling prices, non-integer carts) and urges critical thinking about models.
- **Def 9.4 — Injective. Def 9.5 — Surjective** (range = codomain). **Def 9.6 — Bijective.**

## Theorems

- **Thm 9.1** — A mapping is of matrix form ⇔ it is linear (proved in 2D; "a similar proof works" in general).
- **Thm 9.2** — The columns of A are the images of the basis vectors.
  - Ex 9.3: a 90° rotation gives [[0,−1],[1,0]] (II 9.7).
- **Thm 9.3** — A composition of linear maps is linear, with matrix BA. Note the **order**.
  - Ex 9.4: rotate by 30°, then double x, gives C = BA = [[√3, −1],[½, √3/2]].
- Exs 9.5–9.6:
  - (e^{x₁}, e^{x₂}) is injective but not surjective (a non-linear example);
  - (2x₁, 3x₂) is bijective.
- **Thm 9.4** — For linear F: ℝⁿ → ℝⁿ, bijective ⇔ A invertible ⇔ the images of the basis vectors form a basis.
- **Thm 9.5** — The inverse of a bijective linear map is linear, with matrix A⁻¹.
- **Ex 9.7 — Shadow projection** onto the plane y = 0 along the sun direction **r** = (0.5, 1.0, 0.25). Building A from the images of the basis vectors gives A = [[1,−0.5,0],[0,0,0],[0,−0.25,1]]. II 9.8 casts a cube's shadow.
- **Ex 9.8** — The shadow map is not bijective (det = 0). Intuition: depth information is lost.
- **Ex 9.9** — The compression transform must be bijective, otherwise information is lost irrecoverably.

## Scope

The chapter does **not** explicitly treat:

- the kernel as such; the null space is in Ch. 8, and the projection example shows a collapse;
- the matrix of a linear map in a different basis (similarity A′ = T⁻¹AT); Ch. 10 uses it in diagonalisation;
- linear maps between abstract spaces, e.g. differentiation on polynomials.

Exercises on these topics must be **labelled as enrichment or connections** (the kernel connects to Ch. 8).

## Notation

- F, G, H for maps.
- V_F for the range.
- F⁻¹ and A⁻¹.
- "Transformation matrix".

## Prerequisites

- Ch. 6: matrices, products, inverse, rotation/scaling/shear matrices.
- Ch. 7: det and invertibility.
- Ch. 8: rank and null space (implicitly).
- Ch. 3: projection.
- Ch. 2: bases.

## Connections

- Rank = dim(range), nullity = dim(kernel) (Ch. 8).
- det = volume scaling of the map (Ch. 7).
- Eigenvectors are the directions the map only scales (Ch. 10).
- Projection and reflection matrices from Ch. 3 formulas.
- Shadows → graphics projection matrices.

## Proposed exercise topics

1. Linearity tests: translation is not linear (F(**0**) ≠ **0**); |x|, x², xy and the "fake matrix" trap; projection, reflection and the cross product **a** × **x** are linear; the dot product with a fixed vector is linear.
2. Finding matrices from geometric descriptions via the images of the basis vectors:
   - reflection in a line at angle θ;
   - projection onto a line or plane (connects to Ex 8.9);
   - rotation about the z-axis;
   - shear;
   - [**a**]_× for the cross product.
3. Composition order: "rotate then scale" vs "scale then rotate"; proving that the composite of reflections in two lines is a rotation by twice the angle between them.
4. Injective, surjective and bijective: classifying maps; for linear maps, injective ⇔ kernel = {**0**}; for square matrices, injective ⇔ surjective (via rank–nullity).
5. Inverse maps: finding the inverse of a composite (reverse order); a reflection is its own inverse; projection is idempotent and not invertible.
6. Proof exercises:
   - a linear map sends **0** to **0** and lines to lines or points;
   - the image of a subspace is a subspace;
   - Thm 9.1 in general dimension n → m;
   - a linear map is determined by its values on a basis.
7. Python:
   - visualising 2D linear maps on a grid and the unit circle (the image is an ellipse; enrichment link to Ch. 10);
   - a 4×4 block transform with an orthogonal Hadamard/DCT matrix, coefficient truncation, PSNR (enrichment);
   - a shadow-projection renderer of a cube;
   - a linearity tester (numerical, with random vectors).
8. Applications:
   - graphics shadow matrices;
   - block-transform image compression;
   - linear sensor calibration (accelerometer misalignment as a linear map);
   - a robotics frame map (rotation + translation is not linear → homogeneous coordinates; enrichment);
   - a linear model of a cost or production process with a critique of linearity.
9. Integrated challenge: an image-compression mini-codec with an orthogonal 4×4 / 8×8 transform; or a 3D graphics pipeline (model rotation → shadow projection → screen) checking composition and invertibility at each stage.
