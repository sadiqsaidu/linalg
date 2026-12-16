# Chapter 1 — Introduction: research notes

**Source:** <https://immersivemath.com/ila/ch01_introduction/ch01.html>, checked 2026-12-16.
**Status:** I read the whole chapter. Its text is short, and its three figures are static right-triangle and general-triangle diagrams.

## Chapter title and purpose

"Chapter 1: Introduction". The authors keep this chapter "as short as possible" so that the reader can get to the real content in Chapter 2 quickly. The chapter says explicitly that it is a refresher and not teaching material: "there will be no explanations of the formulae in this chapter". It also covers how to navigate the book (menu, links, numbering of equations such as "Equation 3.12").

## Section outline

| Section | Title | Content |
|---|---|---|
| 1.1 | Brief Note on Notation | Real numbers ℝ, scalars written as lower-case letters (j, s, t, a, m), subscripts k₁, k₂, k₃, summation Σ, the membership symbol k ∈ ℝ, absolute value \|k\| (Eq. 1.1, piecewise definition), sets {1,2,4}, i ∈ {1,2,4}, closed and half-open intervals [0,1], [-1,2) (Eq. 1.2). |
| 1.2 | Some Trigonometry | cos, sin, tan in a right triangle (Eq. 1.3, Fig. 1.1); the Pythagorean theorem c² = a² + b²; the trigonometric unity cos²θ + sin²θ = 1 (Eq. 1.4); the law of cosines c² = a² + b² − 2ab cos γ (Eq. 1.5, Fig. 1.2); the law of sines sin α/a = sin β/b = sin γ/c (Eq. 1.6, Fig. 1.3); the inverse functions arcsin (range [−π/2, π/2]) and arccos (range [0, π]); a warning that sin θ = a does **not** imply θ = arcsin a; the general solution is θ = arcsin(a) ± 2kπ. |

## Key definitions

- Scalar: a real number, written in lower case.
- Absolute value: \|k\| = k if k ≥ 0, and −k otherwise.
- Interval notation: a square bracket means the endpoint is included and a soft (round) parenthesis means it is excluded.
- Popup glossary entries attached to the chapter page:
  - A *linear* system of equations contains only constant terms and first-order terms.
  - The *range/image* of a mapping F is V_F = {F(x) \| x ∈ N}.

## Important results

These are stated without proof. The chapter says that "some of these formulas will be proved in later chapters", and the law of cosines is in fact proved with the dot product in Chapter 3.

## Examples and applications

There are no worked examples. The material is pure review.

## Notation that recurs in later chapters

- Equations are numbered by chapter, e.g. Eq. 3.12.
- Scalars are lower case and points are capital italics (the latter is introduced in Ch. 2).

## Prerequisites

High-school algebra and trigonometry.

## Connections

- The law of cosines → the dot-product angle formula (Ch. 3, used in the proof of the dot-product formula in an orthonormal basis).
- Right-triangle trigonometry → rotation matrices (Ch. 6, 9).
- arccos → angles between vectors (Ch. 3).
- \|k\| → length scaling \|k\|‖v‖ (Ch. 2).
- The general solution of sin θ = a reappears with the argument of the rotation angle and with complex eigenvalues (Ch. 10).
- The "range/image" glossary entry → Ch. 9.

## Proposed exercise topics

1. Reading set notation, intervals and summation; rewriting statements in notation and back again.
2. Absolute value as distance; proving \|ab\| = \|a\|\|b\| and the triangle inequality for reals (a precursor of Ch. 3).
3. Solving sin θ = a and cos θ = a completely, with the arcsin/arccos range pitfall.
4. Deriving the trigonometric unity from Pythagoras; deriving tan identities.
5. The law of cosines: computations, the degenerate cases γ = 90° and γ = 0°/180°, and a proof via coordinates.
6. The law of sines: triangle solving and the ambiguous SSA case.
7. Python: numerical inverse-trig pitfalls (`atan2` vs `atan`), a law-of-cosines triangle solver, and floating-point issues with arccos near ±1.
8. Applications: two-link robot-arm reach (the law of cosines is the inverse kinematics of a planar 2R arm) and GPS-like triangulation with the law of sines.

## Enrichment

Exercises on atan2, radians vs degrees and floating-point clipping go beyond this chapter. They are labelled as enrichment.

## Observed imprecision in the source

ILA §1.2 lists "all the solutions to $\sin\theta = a$ as $\theta = \arcsin(a) \pm 2k\pi$". This misses the second family $\theta = \pi - \arcsin(a) + 2k\pi$. For example, $\theta = 5\pi/6$ solves $\sin\theta = 1/2$ but is not $\pi/6 + 2k\pi$. The workbook turns this into CH01-EX04(e), phrased neutrally ("a classmate writes …").
