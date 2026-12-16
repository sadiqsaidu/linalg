# Master Curriculum and Exercise Blueprint

This blueprint is the design specification for the workbook. It was written after the research phase (see `textbook-research/`) and before any chapter was drafted. Every exercise in `book/chapters/` has the ID listed here, and every ID has a worked solution in `book/solutions/`. `scripts/check_project.sh` checks this correspondence mechanically.

## 1. Design principles

- **Aligned with the textbook.** Each chapter's exercises use only the definitions, theorems and notation available up to that chapter of *Immersive Linear Algebra* (ILA). Material that goes beyond the book carries the **Enrichment** tag. Exercises that deliberately reach back to earlier chapters carry the **Cumulative** tag.
- **Five capabilities**, each exercised in every chapter:
  - computational fluency (A);
  - conceptual and geometric understanding (B);
  - reasoning and proof (C);
  - computational implementation (D);
  - application (E).
  - The integrated challenge (F) combines them.
- **Difficulty comes from ideas, not arithmetic.** The numbers are chosen so that hand calculations stay clean (integer or simple-fraction answers).
- **Notation follows ILA**:
  - bold **u** for vectors, capital italics A for points, bold capitals for matrices;
  - ‖**v**‖ for length;
  - [**u**,**v**] for the angle;
  - proj_**v** **u**;
  - **a**_{,j} and **a**_{i,}ᵀ for columns and rows;
  - det, adj, rank, nullity;
  - p_A(λ) = det(λI − A).

## 2. Exercise identifiers

`CHnn-TYPEkk`, where TYPE is one of:

| TYPE | Section | Box colour |
|---|---|---|
| `EX` | A. Mathematical Foundations | blue |
| `CON` | B. Conceptual Understanding and Geometric Intuition | teal |
| `PROOF` | C. Mathematical Reasoning and Proofs | purple |
| `PY` | D. Python and Computational Linear Algebra | orange |
| `APP` | E. Engineering and Real-World Applications | green |
| `CHAL` | F. Integrated Challenge | red |

Levels:

- **L1** — Foundational
- **L2** — Intermediate
- **L3** — Advanced

## 3. Coverage and balance summary

| Ch | Topic | EX | CON | PROOF | PY | APP | CHAL | Total | L1/L2/L3 |
|---|---|---|---|---|---|---|---|---|---|
| 1 | Introduction | 5 | 3 | 3 | 3 | 2 | 1 | 17 | 6/9/2 |
| 2 | Vectors | 6 | 4 | 4 | 3 | 3 | 1 | 21 | 7/12/2 |
| 3 | Dot product | 6 | 4 | 4 | 4 | 3 | 1 | 22 | 7/12/3 |
| 4 | Vector product | 6 | 4 | 4 | 3 | 3 | 1 | 21 | 7/12/2 |
| 5 | Gaussian elimination | 6 | 4 | 4 | 4 | 3 | 1 | 22 | 5/14/3 |
| 6 | Matrices | 6 | 4 | 4 | 4 | 3 | 1 | 22 | 6/14/2 |
| 7 | Determinants | 6 | 4 | 4 | 3 | 3 | 1 | 21 | 4/15/2 |
| 8 | Rank | 6 | 4 | 4 | 3 | 3 | 1 | 21 | 4/14/3 |
| 9 | Linear mappings | 6 | 4 | 4 | 3 | 3 | 1 | 21 | 5/13/3 |
| 10 | Eigenvalues | 6 | 4 | 4 | 4 | 3 | 1 | 22 | 4/15/3 |
| | **Total** | **59** | **39** | **39** | **34** | **29** | **10** | **210** | **55/130/25** |

The L1/L2/L3 column records the levels assigned in Section 4. Chapter 1 is deliberately lighter, because the textbook chapter is a short refresher.

Each chapter closes with a **Looking Ahead / Connections** section. Cumulative exercises are spread across Chapters 3–10 (at least one per chapter from Chapter 3 on).

---

## 4. Chapter blueprints

For each chapter: learning objectives (LO), then the exercise plan (ID · level · title · purpose).

### Chapter 1 — Introduction (notation and trigonometry refresher)

**LO.** Read and write ILA notation (ℝ, ∈, intervals, Σ, |·|). Use right-triangle trigonometry and the laws of sines and cosines fluently. Understand why inverse trigonometric functions need restricted ranges. Implement robust triangle and angle computations.

| ID | L | Title |
|---|---|---|
| CH01-EX01 | 1 | Reading the notation |
| CH01-EX02 | 1 | Absolute value as distance |
| CH01-EX03 | 1 | Right triangles and exact values |
| CH01-EX04 | 2 | All solutions of a trigonometric equation |
| CH01-EX05 | 2 | Solving triangles (including the ambiguous SSA case) |
| CH01-CON01 | 1 | Why must arcsin have a restricted range? |
| CH01-CON02 | 2 | The law of cosines as "corrected Pythagoras" |
| CH01-CON03 | 2 | Radians, degrees and a calculator bug |
| CH01-PROOF01 | 1 | The trigonometric unity |
| CH01-PROOF02 | 2 | The law of cosines from coordinates |
| CH01-PROOF03 | 2 | Triangle inequalities for real numbers |
| CH01-PY01 | 1 | A robust SSS triangle solver |
| CH01-PY02 | 2 | Building `atan2` from `atan` (Enrichment) |
| CH01-PY03 | 3 | Catastrophic cancellation in small angles (Enrichment) |
| CH01-APP01 | 2 | Inverse kinematics of a two-link planar arm |
| CH01-APP02 | 2 | Triangulating a landmark |
| CH01-CHAL01 | 3 | The workspace of a two-link arm |

**Programming objectives.** Clipping inside `acos`, quadrant logic, floating-point awareness.
**Applications.** Robotics inverse kinematics, surveying.
**Challenge.** Derive, compute and plot the annular workspace and both IK branches.

### Chapter 2 — Vectors

**LO.** Manipulate vectors geometrically and in coordinates. Prove arithmetic rules from geometry and from the axioms. Compute coordinates in arbitrary bases and understand their uniqueness. Recognise vector spaces beyond ℝⁿ.

| ID | L | Title |
|---|---|---|
| CH02-EX01 | 1 | Tip-to-tail on a grid |
| CH02-EX02 | 1 | Componentwise arithmetic and vector equations |
| CH02-EX03 | 1 | Midpoints, centroids and the missing parallelogram vertex |
| CH02-EX04 | 2 | Coordinates in a non-standard basis |
| CH02-EX05 | 2 | The section formula |
| CH02-EX06 | 2 | Is it a vector space? |
| CH02-CON01 | 1 | A vector has no address |
| CH02-CON02 | 2 | When do lengths add? |
| CH02-CON03 | 2 | Why nearly parallel bases are dangerous |
| CH02-CON04 | 2 | Points versus vectors: which expressions make sense? |
| CH02-PROOF01 | 1 | The rule k(l**v**) = (kl)**v** (left to the reader in ILA) |
| CH02-PROOF02 | 2 | Consequences of the axioms |
| CH02-PROOF03 | 2 | Parallelogram diagonals and Varignon's theorem |
| CH02-PROOF04 | 3 | The centroid of a tetrahedron |
| CH02-PY01 | 1 | A vector class from scratch |
| CH02-PY02 | 2 | Sierpinski triangles two ways |
| CH02-PY03 | 2 | Coordinates in a 2D basis and their blow-up |
| CH02-APP01 | 1 | Flying in a crosswind |
| CH02-APP02 | 2 | Equilibrium of a cable ring |
| CH02-APP03 | 2 | Cross-fading images as vector arithmetic |
| CH02-CHAL01 | 3 | A Breakout-style particle simulator |

**Programming objectives.** Operator overloading; recursion vs iteration; solving 2×2 systems by hand-derived formulas.
**Applications.** Navigation, statics, image processing.
**Challenge.** Simulate motion with velocity vectors, reflect off walls, and compute centroids of point-mass systems.

### Chapter 3 — The Dot Product

**LO.** Compute and interpret dot products, lengths, angles and projections. Prove the main identities and inequalities. Represent lines and planes explicitly and implicitly and use signed distance. Build ray-tracing and rasterisation primitives.

| ID | L | Title |
|---|---|---|
| CH03-EX01 | 1 | Lengths, dot products and angles |
| CH03-EX02 | 1 | Working from lengths and an angle |
| CH03-EX03 | 1 | Normalisation and projection |
| CH03-EX04 | 2 | Finding orthogonal vectors |
| CH03-EX05 | 2 | Lines, planes and distances |
| CH03-EX06 | 2 | Dot products in a non-orthonormal basis |
| CH03-CON01 | 1 | Reading signs |
| CH03-CON02 | 2 | Projection is not symmetric |
| CH03-CON03 | 2 | You cannot cancel a dot product |
| CH03-CON04 | 2 | Why angles in ℝⁿ are well defined |
| CH03-PROOF01 | 1 | Pythagoras ⇔ orthogonality |
| CH03-PROOF02 | 2 | The law of reflection for arbitrary lengths (left to the reader in ILA) |
| CH03-PROOF03 | 2 | Equality cases and the reverse triangle inequality |
| CH03-PROOF04 | 3 | Orthogonal decomposition and best approximation |
| CH03-PY01 | 1 | Dot-product toolkit from scratch |
| CH03-PY02 | 2 | A triangle rasteriser with edge functions |
| CH03-PY03 | 3 | A minimal ray tracer |
| CH03-PY04 | 2 | Cosine similarity of documents |
| CH03-APP01 | 1 | Work on an inclined ramp |
| CH03-APP02 | 2 | Lambertian shading of a facet |
| CH03-APP03 | 2 | A robot approaching a wall (Cumulative: Ch. 2) |
| CH03-CHAL01 | 3 | Shadows and mirrors with dot products |

### Chapter 4 — The Vector Product

**LO.** Compute and interpret cross products, orientation, areas and volumes. Use the scalar and vector triple products. Prove the key identities. Apply the cross product to normals, torque and rigid-body motion.

| ID | L | Title |
|---|---|---|
| CH04-EX01 | 1 | Computing cross products |
| CH04-EX02 | 1 | Areas from coordinates |
| CH04-EX03 | 1 | Orientation tests |
| CH04-EX04 | 2 | Planes through three points and intersection lines |
| CH04-EX05 | 2 | Volumes and coplanarity |
| CH04-EX06 | 2 | Distances in 3D (Cumulative: Ch. 3) |
| CH04-CON01 | 1 | Why not in 2D? |
| CH04-CON02 | 2 | Handedness in a mirror |
| CH04-CON03 | 2 | The failed cancellation law |
| CH04-CON04 | 2 | Predict before you compute |
| CH04-PROOF01 | 1 | Lagrange's identity |
| CH04-PROOF02 | 2 | One sixth of a parallelepiped (left to the reader in ILA) |
| CH04-PROOF03 | 2 | Intersection lines and non-associativity (left to the reader in ILA) |
| CH04-PROOF04 | 3 | The Binet–Cauchy identity |
| CH04-PY01 | 1 | Cross product and its matrix (Enrichment: [**u**]_×) |
| CH04-PY02 | 2 | Normals, areas and the volume of a mesh |
| CH04-PY03 | 2 | Orientation predicate and a convex hull |
| CH04-APP01 | 1 | Torque on a wrench |
| CH04-APP02 | 2 | Force on a current-carrying wire |
| CH04-APP03 | 2 | Rigid-body velocity and a camera frame |
| CH04-CHAL01 | 3 | Mass properties and shading of a triangle mesh |

### Chapter 5 — Gaussian Elimination

**LO.** Solve linear systems systematically and justify each step. Classify solution sets algebraically and geometrically. Convert between implicit and explicit forms. Decide linear independence and span. Implement a robust elimination solver.

| ID | L | Title |
|---|---|---|
| CH05-EX01 | 1 | Elimination with named rules |
| CH05-EX02 | 1 | Classifying three systems |
| CH05-EX03 | 2 | A system with a parameter |
| CH05-EX04 | 2 | A homogeneous system with two free variables |
| CH05-EX05 | 2 | From parametric to implicit and back (Cumulative: Ch. 3) |
| CH05-EX06 | 2 | Independence, span and change of basis |
| CH05-CON01 | 1 | The fine print of the elimination rules |
| CH05-CON02 | 2 | Matching systems to plane pictures |
| CH05-CON03 | 2 | Why never exactly two solutions? |
| CH05-CON04 | 2 | Free variables as degrees of freedom |
| CH05-PROOF01 | 1 | Row operations are reversible |
| CH05-PROOF02 | 2 | The three-outcome theorem |
| CH05-PROOF03 | 2 | Particular plus homogeneous |
| CH05-PROOF04 | 3 | n + 1 vectors in ℝⁿ are dependent |
| CH05-PY01 | 2 | Gaussian elimination with partial pivoting |
| CH05-PY02 | 2 | A solver that reports the whole solution set |
| CH05-PY03 | 3 | Why pivoting matters (Enrichment) |
| CH05-PY04 | 2 | Circles and colours |
| CH05-APP01 | 1 | Kirchhoff's laws |
| CH05-APP02 | 2 | Balancing a chemical reaction |
| CH05-APP03 | 2 | A cubic joint trajectory |
| CH05-CHAL01 | 3 | Forces in a planar truss |

### Chapter 6 — The Matrix

**LO.** Compute with matrices and explain the three views of a product. Build and interpret geometric matrices. Compute and reason about inverses. Change basis. Characterise orthogonal matrices.

| ID | L | Title |
|---|---|---|
| CH06-EX01 | 1 | Sizes and products |
| CH06-EX02 | 1 | Three views of a product |
| CH06-EX03 | 1 | Transposes and symmetry |
| CH06-EX04 | 2 | Computing inverses |
| CH06-EX05 | 2 | What does this matrix do? |
| CH06-EX06 | 2 | Change of basis with matrices |
| CH06-CON01 | 1 | Columns tell the story |
| CH06-CON02 | 2 | Order matters |
| CH06-CON03 | 2 | Zero divisors and cancellation |
| CH06-CON04 | 2 | Socks and shoes |
| CH06-PROOF01 | 1 | The transpose of a product |
| CH06-PROOF02 | 2 | Associativity (left to the reader in ILA) |
| CH06-PROOF03 | 2 | Orthogonal matrices: rows and lengths |
| CH06-PROOF04 | 3 | Inverses of square and nilpotent matrices |
| CH06-PY01 | 1 | Three matrix products from scratch |
| CH06-PY02 | 2 | Gauss–Jordan inversion (Cumulative: Ch. 5) |
| CH06-PY03 | 2 | Seeing 2D transformations |
| CH06-PY04 | 2 | Colour matrices |
| CH06-APP01 | 2 | Forward kinematics with rotation matrices (Cumulative: Ch. 1) |
| CH06-APP02 | 2 | A weather Markov chain |
| CH06-APP03 | 2 | Leontief input–output economics |
| CH06-CHAL01 | 3 | 3D orientation and numerical drift |

### Chapter 7 — Determinants

**LO.** Compute determinants by the most suitable method. Interpret them as signed area and volume. Use the axioms, permutations, cofactor expansion, the adjugate and Cramer's rule. Connect det ≠ 0 to invertibility.

| ID | L | Title |
|---|---|---|
| CH07-EX01 | 1 | Signed areas and volumes |
| CH07-EX02 | 1 | Determinants by row and column operations |
| CH07-EX03 | 2 | Permutations and the Leibniz formula |
| CH07-EX04 | 2 | Cofactors and the adjugate |
| CH07-EX05 | 2 | Cramer's rule |
| CH07-EX06 | 2 | When is it singular? (Cumulative: Ch. 5) |
| CH07-CON01 | 1 | Shears preserve area |
| CH07-CON02 | 2 | What determinants do not do |
| CH07-CON03 | 2 | The cost of a determinant |
| CH07-CON04 | 2 | Orientation and reflection |
| CH07-PROOF01 | 1 | Triangular matrices |
| CH07-PROOF02 | 2 | Determinants of special matrices |
| CH07-PROOF03 | 2 | Skew-symmetric and Vandermonde |
| CH07-PROOF04 | 3 | Why the adjugate works |
| CH07-PY01 | 2 | Leibniz and Laplace from scratch |
| CH07-PY02 | 2 | Determinants by elimination, and timing |
| CH07-PY03 | 2 | Area scaling, empirically |
| CH07-APP01 | 2 | Collinear points and circles |
| CH07-APP02 | 2 | Singularities of a two-link arm |
| CH07-APP03 | 2 | The volume of a mesh revisited (Cumulative: Ch. 4) |
| CH07-CHAL01 | 3 | Manipulability maps |

### Chapter 8 — Rank

**LO.** Test subspaces. Compute rank, null space, column space and row space. Apply the dimension theorem. Characterise solvability and the general solution. Understand rank in measurement and robotics problems.

| ID | L | Title |
|---|---|---|
| CH08-EX01 | 1 | Subspace or not? |
| CH08-EX02 | 1 | Echelon form and rank |
| CH08-EX03 | 2 | Four bases |
| CH08-EX04 | 2 | Rank via minors |
| CH08-EX05 | 2 | Solvability and general solutions |
| CH08-EX06 | 2 | Rank of structured matrices (Cumulative: Ch. 3) |
| CH08-CON01 | 1 | What survives and what collapses |
| CH08-CON02 | 2 | Row operations and the column space |
| CH08-CON03 | 2 | Spot the error |
| CH08-CON04 | 2 | Tall, wide and square |
| CH08-PROOF01 | 1 | Intersections and unions of subspaces |
| CH08-PROOF02 | 2 | Rank inequalities |
| CH08-PROOF03 | 2 | Rank one means outer product |
| CH08-PROOF04 | 3 | Solvability and the augmented matrix |
| CH08-PY01 | 2 | Reduced row echelon form from scratch |
| CH08-PY02 | 2 | Bases of the fundamental subspaces |
| CH08-PY03 | 3 | Numerical rank (Enrichment) |
| CH08-APP01 | 2 | Loops in an electrical network |
| CH08-APP02 | 2 | Self-motion of a redundant arm |
| CH08-APP03 | 2 | Why structure from sound has rank three |
| CH08-CHAL01 | 3 | Simulating structure from sound |

### Chapter 9 — Linear Mappings

**LO.** Decide linearity. Find transformation matrices from the images of basis vectors. Compose and invert maps. Classify maps as injective, surjective or bijective. Use linear maps in graphics, compression and calibration.

| ID | L | Title |
|---|---|---|
| CH09-EX01 | 1 | Linear or not? |
| CH09-EX02 | 1 | Matrices from pictures |
| CH09-EX03 | 2 | Reflections and projections onto a line |
| CH09-EX04 | 2 | Composition and inversion |
| CH09-EX05 | 2 | Injective, surjective, bijective |
| CH09-EX06 | 2 | Shadows under a different sun (Cumulative: Ch. 7) |
| CH09-CON01 | 1 | Translations are not linear |
| CH09-CON02 | 2 | The fake-matrix trap |
| CH09-CON03 | 2 | Square linear maps are special |
| CH09-CON04 | 2 | Is the model linear? |
| CH09-PROOF01 | 1 | Determined by a basis |
| CH09-PROOF02 | 2 | Kernel and image (Cumulative: Ch. 8) |
| CH09-PROOF03 | 2 | Two reflections make a rotation |
| CH09-PROOF04 | 3 | Linearity in general dimensions |
| CH09-PY01 | 1 | Watching a map act |
| CH09-PY02 | 2 | Probing a black box |
| CH09-PY03 | 3 | A block-transform codec (Enrichment) |
| CH09-APP01 | 2 | Calibrating an accelerometer |
| CH09-APP02 | 2 | Rendering shadows |
| CH09-APP03 | 2 | Homogeneous coordinates for robot frames (Enrichment) |
| CH09-CHAL01 | 3 | A small graphics pipeline |

### Chapter 10 — Eigenvalues and Eigenvectors

**LO.** Compute eigenvalues, eigenvectors and multiplicities. Diagonalise matrices, including orthogonal diagonalisation of symmetric matrices. Use eigen-decomposition for powers, stability, vibrations, PageRank and PCA. Prove the core structural theorems.

| ID | L | Title |
|---|---|---|
| CH10-EX01 | 1 | First eigenvalue computations |
| CH10-EX02 | 1 | Checking eigenvectors |
| CH10-EX03 | 2 | Repeated eigenvalues and multiplicities |
| CH10-EX04 | 2 | Diagonalise and take powers |
| CH10-EX05 | 2 | A symmetric matrix and its definiteness |
| CH10-EX06 | 2 | Complex eigenvalues of a rotation |
| CH10-CON01 | 1 | The eigenvector game, played in your head (Cumulative: Ch. 9) |
| CH10-CON02 | 2 | Sufficient but not necessary |
| CH10-CON03 | 2 | Eigenvalues do not add |
| CH10-CON04 | 2 | Why AᵀA? |
| CH10-PROOF01 | 1 | Triangular matrices and invertibility |
| CH10-PROOF02 | 2 | Symmetric matrices |
| CH10-PROOF03 | 2 | Trace, orthogonal matrices and projections |
| CH10-PROOF04 | 3 | Cayley–Hamilton in two dimensions (Enrichment) |
| CH10-PY01 | 2 | A 2×2 eigen-solver from scratch |
| CH10-PY02 | 2 | Power iteration and PageRank |
| CH10-PY03 | 3 | Normal modes of a beaded string |
| CH10-PY04 | 2 | Principal component analysis in 2D |
| CH10-APP01 | 2 | Stability of a discrete-time system |
| CH10-APP02 | 2 | Fibonacci by diagonalisation |
| CH10-APP03 | 2 | Principal axes of inertia |
| CH10-CHAL01 | 3 | Modal analysis and resonance |

## 5. Cross-chapter progression checks

- Projection appears as a formula (Ch. 3), as a matrix (Ch. 8: CH08-EX06), as a linear map (Ch. 9), and through its eigenvalues (Ch. 10: CON01, PROOF03).
- The two-link arm runs through the book:
  - Ch. 1 (law of cosines IK);
  - Ch. 6 (rotation-matrix FK);
  - Ch. 7 (Jacobian determinant, singularities);
  - Ch. 8 (redundant arm null space).
- The triangle mesh appears as normals (Ch. 4), as signed volume (Ch. 4, Ch. 7), and in the shadow pipeline (Ch. 9).
- Elimination (Ch. 5) is reused for inverses (Ch. 6), determinants (Ch. 7), rank (Ch. 8) and eigenvectors (Ch. 10).
- Structure from sound: the motivation in Ch. 8, the exercise CH08-APP03 and the challenge CH08-CHAL01.

## 6. Python deliverables per chapter

`python/chapter_nn/` contains:

- `chNN_exercises.py`: function signatures, docstrings and `TODO` markers; every function raises `NotImplementedError`;
- `test_chNN.py`: pytest tests that can target the student file or the reference file;
- `chNN_explore.ipynb`: a short notebook that imports the student functions and plots.

Reference implementations live in `solutions/python/chapter_nn/chNN_solutions.py`.
