# Circle Packing

Area `PaperLib.Geometry.CirclePacking` of DeepMind's PaperLib: 5 modules, 464 public theorems, 74 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 91 | Circle Packings in the Unit Disk, Triangulation Interstices, and Planar Map Orientation |
| `GeneralizedDisc` | 165 | Generalized Discs and Möbius Actions on the Riemann Sphere |
| `KoebeAndreevThurston` | 20 | The Koebe--Andreev--Thurston Circle Packing Theorem and Canonical Rooted Packings |
| `Mobius` | 81 | Rotations and Disk Möbius Transformations of Circle Packings |
| `TangentTriple` | 107 | Tangent Pairs, Tangent Triples, and the Descartes Circle Theorem |

### Circle Packings in the Unit Disk, Triangulation Interstices, and Planar Map Orientation

`PaperLib.Geometry.CirclePacking.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CirclePacking/Basic.lean) · 91 public theorems · 23 definitions · 1,369 lines

This module provides the canonical Layer 3 foundations for circle packings of finite simple graphs in the complex plane $\mathbb{C}$ and the open unit disk $\mathbb{D}$, together with their combinatorial triangulation-with-boundary structures and orientation-matching conditions:

1. **Planar disks, circles, annuli, and directions**: `unitDisk`, `closedUnitDisk`, `unitCircle`, `annulus`, `closedAnnulus`, `unitDir`, and exact distance characterizations of disjoint open disks (`disjoint_ball_iff`) and intersecting closed disks (`inter_closedBall_nonempty_iff`).
2. **Circle packings in $\mathbb{C}$ and $\mathbb{D}$**: `CirclePacking`, `DiskCirclePacking`, and `RootedDiskCirclePacking` with full simp/intro/projection APIs, center injectivity, and tangency characterizations.
3. **Interstice complements and geometric triangulation packings**: `packingIntersticeComplement`, `IsTriangulationDiskPacking`, and `IsRootedTriangulationPacking`.
4. **Combinatorial triangulations with boundary and counterclockwise orientation**: `IsTriangulationWithBoundary`, `IsRootedTriangulationWithBoundary`, `ccwAngle` in $[0, 2\pi)$, `RespectsPlanarMapOrientation`, `IsOrientedTriangulationDiskPacking`, and `IsOrientedRootedTriangulationPacking`.
5. **Concrete standard Lean axioms positive and negative witnesses**: the 2-vertex packing on `Fin 2` (`twoVertex_rootedDiskCirclePacking`, `not_isTriangulationDiskPacking_twoVertex`, `not_isRootedTriangulationPacking_twoVertex`), overlapping-disk non-packing (`not_circlePacking_constant_center`), and the 4-vertex tetrahedral packing of $K_4$ on `Fin 4` (`tetra_rootedDiskCirclePacking`, `tetra_isRootedTriangulationPacking`).

**Main declarations**

- `PlanarPacking.unitDisk`, `PlanarPacking.closedUnitDisk`, `PlanarPacking.unitCircle`, `PlanarPacking.annulus`, `PlanarPacking.closedAnnulus`, `PlanarPacking.unitDir`, `PlanarPacking.disjoint_ball_iff`, `PlanarPacking.inter_closedBall_nonempty_iff`.
- `PlanarPacking.CirclePacking`, `PlanarPacking.DiskCirclePacking`, `PlanarPacking.RootedDiskCirclePacking`.
- `PlanarPacking.packingIntersticeComplement`, `PlanarPacking.IsTriangulationDiskPacking`, `PlanarPacking.IsRootedTriangulationPacking`.
- `PlanarPacking.IsTriangulationWithBoundary`, `PlanarPacking.IsRootedTriangulationWithBoundary`, `PlanarPacking.ccwAngle`, `PlanarPacking.RespectsPlanarMapOrientation`, `PlanarPacking.IsOrientedTriangulationDiskPacking`, `PlanarPacking.IsOrientedRootedTriangulationPacking`.
- `PlanarPacking.twoVertex_rootedDiskCirclePacking`, `PlanarPacking.not_circlePacking_constant_center`, `PlanarPacking.not_isTriangulationDiskPacking_twoVertex`, `PlanarPacking.not_isRootedTriangulationPacking_twoVertex`, `PlanarPacking.tetra_rootedDiskCirclePacking`, `PlanarPacking.tetra_isRootedTriangulationPacking`.

**Literature-linked results**

- *theorem, exact match* — Unit-disk circle packings, rooted packings, triangular interstice complements, and triangulation disk packing predicates. (7 declarations; Stephenson 2005; Rodin & Sullivan 1987; Collins & Stephenson 2003)
- *theorem, exact match* — Explicit rooted triangulation disk packing realization for the tetrahedral graph K_4. (4 declarations; Stephenson 2005)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Rodin & Sullivan 1987](https://doi.org/10.4310/jdg/1214441375), *The convergence of circle packings to the Riemann mapping*; [Collins & Stephenson 2003](https://doi.org/10.1016/s0925-7721(02)00099-8), *A circle packing algorithm*


### Generalized Discs and Möbius Actions on the Riemann Sphere

`PaperLib.Geometry.CirclePacking.GeneralizedDisc` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CirclePacking/GeneralizedDisc.lean) · 165 public theorems · 22 definitions · 1,102 lines

On the Riemann sphere `OnePoint ℂ`, conformal Möbius transformations mix bounded Euclidean discs, Euclidean half-planes, and exteriors of closed Euclidean discs. Every oriented generalized disc is parameterized by a normalized `2 × 2` Hermitian matrix of determinant `-1`, encoded by a triple `(alpha, beta, gamma) : ℝ × ℂ × ℝ` satisfying `alpha * gamma - Complex.normSq beta = -1`.

**Main declarations**

- `SphericalPacking.GeneralizedDisc`, `hermMatrix`, `quadForm`, `affineForm`, `openDisc`, `closedDisc`, `boundaryCircle`, `SphericalPacking.projPoint`.
- `SphericalPacking.GeneralizedDisc.compl`, `conjReflect`, `negConjReflect`, `SphericalPacking.sphereConjMap`, `SphericalPacking.negConjMap`.
- `SphericalPacking.GeneralizedDisc.instMulActionGL`, `instMulActionPGL`, `instMulActionPSL`, `instMulActionSL`, `SphericalPacking.conjGL`, `openDisc_smul`, `closedDisc_smul`, `boundaryCircle_smul`.
- `SphericalPacking.GeneralizedDisc.ofBall`, `upperHalfPlaneAt`, `upperHalfPlane`, `lowerHalfPlaneAt`, `lowerHalfPlane`, `exists_sl_smul_eq_upperHalfPlane`, `instIsPretransitivePSL`, `openDisc_injective`, `closedDisc_injective`, `boundaryCircle_eq_iff`.

**Literature-linked results**

- *theorem, exact match* — Hermitian-matrix parameterization of open/closed generalized discs, boundary circles, complements, and circle inversions on the Riemann sphere. (7 declarations; Beardon 1983; Schwerdtfeger 1962; Lagarias, Mallows & Wilks 2002)
- *theorem, exact match* — Faithfulness of the Hermitian-matrix encoding of open and closed generalized discs on the Riemann sphere. (4 declarations; Beardon 1983; Schwerdtfeger 1962)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Schwerdtfeger 1962](https://doi.org/10.3138/9781487583279), *Geometry of Complex Numbers*; [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Lagarias, Mallows & Wilks 2002](https://doi.org/10.1080/00029890.2002.11920896), *Beyond the Descartes Circle Theorem*


### The Koebe--Andreev--Thurston Circle Packing Theorem and Canonical Rooted Packings

`PaperLib.Geometry.CirclePacking.KoebeAndreevThurston` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CirclePacking/KoebeAndreevThurston.lean) · 20 public theorems · 9 definitions · 1,032 lines

Formalizes the Koebe--Andreev--Thurston circle packing theorem for finite planar triangulations with boundary in the open unit disk $\mathbb{D}$, its canonical rooted-packing interface, and explicit base-case and hypothesis-sharpness witnesses:

1. **Base case (`tetraPlanarMap`)**: constructs the explicit counterclockwise combinatorial planar map on $K_4 = \top : \mathrm{SimpleGraph}\,(\mathrm{Fin}\,4)$ with outer dart `(1, 2)`, proving `tetra_isTriangulationWithBoundary`, `tetra_isRootedTriangulationWithBoundary`, `tetra_respectsPlanarMapOrientation`, and `tetra_isOrientedRootedTriangulationPacking`.
2. **Hypothesis-sharpness counterexamples**:
- Dropping `2`-vertex-connectivity: `not_isVertexConnected_two_completeGraph_fin2` paired with `not_isTriangulationDiskPacking_twoVertex` shows $K_2$ fails both $2$-connectivity and triangulation disk packing.
- Dropping counterclockwise orientation (`RespectsPlanarMapOrientation`): the complex-conjugate reflection `tetraConjCenter` of `tetraCenter` still satisfies `IsRootedTriangulationPacking` on $K_4$ (`tetraConj_isRootedTriangulationPacking`), yet is not related to `tetraCenter` by any rotation (`not_exists_rotate_tetraConj`) and fails `RespectsPlanarMapOrientation` (`not_respectsPlanarMapOrientation_tetraConj`), showing orientation is essential for Möbius/rotation uniqueness.
3. **Canonical Koebe--Andreev--Thurston theorem (`koebe_andreev_thurston_disk_packing`)**: for every finite combinatorial triangulation with boundary `(M, d_out)` (`IsTriangulationWithBoundary M d_out`), proves:
- existence of an oriented triangulation disk packing `(c, r)` in $\mathbb{D}$;
- uniqueness up to a disk Möbius automorphism `diskMobius θ w` ($\|w\| < 1$); and
- for every interior root $\rho$ (`¬ SimpleGraph.onOuter M d_out ρ`), existence of an oriented rooted triangulation packing with $c(\rho) = 0$ and the half-plane interstice property for every oriented triangulation disk packing centered at $\rho$.
4. **Canonical rooted-packing interface**: proves rotation uniqueness for rooted packings (`eq_rotate_of_isOrientedRootedTriangulationPacking`), defines canonical centers `canonicalRootedPackingCenter` and radii `canonicalRootedPackingRadius` for any `IsRootedTriangulationWithBoundary M d_out ρ`, and establishes that every oriented rooted triangulation packing shares the exact same radii (`canonicalRootedPackingRadius_eq_of_packing`) and rotated centers (`canonicalRootedPackingCenter_eq_rotate_of_packing`).

**Main definitions**

- `PlanarPacking.tetraRotFun`, `PlanarPacking.tetraRotInvFun`, `PlanarPacking.tetraRotPerm`, `PlanarPacking.tetraPlanarMap`, `PlanarPacking.tetraOuterDart`: explicit counterclockwise combinatorial planar map on $K_4$ with outer dart `(1, 2)`.
- `PlanarPacking.tetraConjCenter`: complex-conjugate reflection of the tetrahedral packing centers.
- `PlanarPacking.canonicalRootedPackingCenter`, `PlanarPacking.canonicalRootedPackingRadius`: canonical centers (unique up to rotation) and canonical Euclidean radii of the rooted unit-disk circle packing of a finite rooted triangulation with boundary.

**Main results**

- `PlanarPacking.tetra_onOuter_iff`, `PlanarPacking.tetra_outerSet_eq`, `PlanarPacking.isVertexConnected_two_completeGraph_fin4`, `PlanarPacking.tetra_isTriangulationWithBoundary`, `PlanarPacking.tetra_isRootedTriangulationWithBoundary`, `PlanarPacking.tetra_respectsPlanarMapOrientation`, `PlanarPacking.tetra_isOrientedRootedTriangulationPacking`: base-case tetrahedral realization.
- `PlanarPacking.not_isVertexConnected_two_completeGraph_fin2`, `PlanarPacking.tetraConjCenter_zero`, `PlanarPacking.tetraConj_isRootedTriangulationPacking`, `PlanarPacking.not_exists_rotate_tetraConj`, `PlanarPacking.not_respectsPlanarMapOrientation_tetraConj`: hypothesis-sharpness counterexamples.
- `PlanarPacking.koebe_andreev_thurston_disk_packing`: the Koebe--Andreev--Thurston circle packing theorem for finite triangulations with boundary in $\mathbb{D}$.
- `PlanarPacking.eq_rotate_of_isOrientedRootedTriangulationPacking`, `PlanarPacking.exists_orientedRootedTriangulationPacking`, `PlanarPacking.canonicalRootedPacking_isOrientedRootedTriangulationPacking`, `PlanarPacking.canonicalRootedPacking_isRootedTriangulationPacking`, `PlanarPacking.canonicalRootedPackingRadius_eq_of_packing`, `PlanarPacking.canonicalRootedPackingCenter_eq_rotate_of_packing`, `PlanarPacking.canonicalRootedPackingRadius_tetra`: rotation uniqueness and canonical rooted packing invariants.

**Literature-linked results**

- *theorem, exact match* — Unconditional proof under standard Lean axioms of the Koebe-Andreev-Thurston existence, Möbius uniqueness, and rooted normalization theorem for disk circle packings of finite planar triangulations with boundary (Koebe 1936; Andreev 1970; Thurston 1978-1980, Ch. 13, Thm. 13.6.2; Rodin-Sullivan 1987; Stephenson 2005, Ch. 6, Thm. 6.3 and Cor. 6.4). (1 declaration; Stephenson 2005; Andreev 1970; Rodin & Sullivan 1987)
- *theorem, close match* — Unconditional proofs under standard Lean axioms for the tetrahedral K_4 realization and sharpness witnesses, together with rotation uniqueness, well-definedness of canonical rooted packing invariants, and exact tetrahedral radii. (19 declarations; Stephenson 2005; Collins & Stephenson 2003)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Andreev 1970](https://doi.org/10.1070/sm1970v010n03abeh001677), *On convex polyhedra in Lobačevskiĭ spaces*; [Rodin & Sullivan 1987](https://doi.org/10.4310/jdg/1214441375), *The convergence of circle packings to the Riemann mapping*; [Collins & Stephenson 2003](https://doi.org/10.1016/s0925-7721(02)00099-8), *A circle packing algorithm*


### Rotations and Disk Möbius Transformations of Circle Packings

`PaperLib.Geometry.CirclePacking.Mobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CirclePacking/Mobius.lean) · 81 public theorems · 9 definitions · 1,361 lines

This module develops planar rotations `rotateComplex` and disk automorphisms `diskMobius` ($z \mapsto e^{i\theta} (z + w) / (1 + \bar{w} z)$ with $\|w\| < 1$), proving:

1. Exact image formulas for open balls, closed balls, and spheres inside $\overline{\mathbb{D}}$ (`diskMobiusCenter`, `diskMobiusRadius`, `image_diskMobius_ball`, `image_diskMobius_closedBall`, `image_diskMobius_sphere`).
2. Origin-centered circle radius contraction (`mobiusCircleCenter`, `mobiusCircleRadius`, `mobiusCircleRadius_le_self`, `mobiusCircleRadius_lt_self`, `one_add_half_log_inv_lt_of_mobius`) and the pure-rotation rigidity lemma: any `diskMobius θ w` mapping a disk centered at `0` (with `0 < r < 1`) to a disk centered at `0` must have `w = 0`, hence acts as `rotateComplex θ` on centers and preserves all radii (`eq_zero_of_diskMobiusCenter_zero_eq_zero`, `diskMobiusCenter_zero_param`, `diskMobiusRadius_zero_param`).
3. Full invariance of `CirclePacking`, `DiskCirclePacking`, `RootedDiskCirclePacking`, `IsTriangulationDiskPacking`, `IsRootedTriangulationPacking`, and `RespectsPlanarMapOrientation` under rotations, and invariance of `DiskCirclePacking` and `IsTriangulationDiskPacking` under arbitrary `diskMobius θ w`.
4. Explicit Möbius re-centering `recenterParam`, `DiskCirclePacking.recenterAt`, `IsTriangulationDiskPacking.recenterAt`, `DiskCirclePacking.r_le_recenterAt_r`, and `DiskCirclePacking.r_lt_recenterAt_r_of_ne_zero`.

**Main declarations**

- `PlanarPacking.rotateComplex`, `PlanarPacking.rotateComplexHomeomorph`, `PlanarPacking.rotateComplex_neg_arg`, `PlanarPacking.real_axis_intersections_sub`, `PlanarPacking.RespectsPlanarMapOrientation.rotate`.
- `PlanarPacking.diskMobius`, `PlanarPacking.diskMobiusDenom`, `PlanarPacking.diskMobiusCenter`, `PlanarPacking.diskMobiusRadius`, `PlanarPacking.image_diskMobius_ball`, `PlanarPacking.image_diskMobius_closedBall`, `PlanarPacking.image_diskMobius_sphere`, `PlanarPacking.eq_zero_of_diskMobiusCenter_zero_eq_zero`, `PlanarPacking.diskMobiusCenter_zero_param`, `PlanarPacking.diskMobiusRadius_zero_param`.
- `PlanarPacking.mobiusCircleCenter`, `PlanarPacking.mobiusCircleRadius`, `PlanarPacking.mobiusCircleRadius_lt_self`, `PlanarPacking.one_add_half_log_inv_lt_of_mobius`.
- `PlanarPacking.DiskCirclePacking.diskMobius`, `PlanarPacking.IsTriangulationDiskPacking.diskMobius`, `PlanarPacking.recenterParam`, `PlanarPacking.DiskCirclePacking.recenterAt`, `PlanarPacking.IsTriangulationDiskPacking.recenterAt`, `PlanarPacking.DiskCirclePacking.r_le_recenterAt_r`, `PlanarPacking.DiskCirclePacking.r_lt_recenterAt_r_of_ne_zero`.

**Literature-linked results**

- *theorem, exact match* — Unit-disk rotations, Möbius automorphisms, transformed Euclidean circle centers and radii, and hyperbolic recentering parameter. (5 declarations; Beardon 1983; Stephenson 2005)
- *theorem, exact match* — Preservation of triangulation disk packings under recentering and strict increase of Euclidean radius when moving a circle to the origin. (4 declarations; Beardon 1983; Stephenson 2005)

**Sources**: [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Schwerdtfeger 1962](https://doi.org/10.3138/9781487583279), *Geometry of Complex Numbers*


### Tangent Pairs, Tangent Triples, and the Descartes Circle Theorem

`PaperLib.Geometry.CirclePacking.TangentTriple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/CirclePacking/TangentTriple.lean) · 107 public theorems · 11 definitions · 904 lines

Lorentzian inversive inner product and external tangency on `GeneralizedDisc`, unique tangency points and Euclidean criteria, simple transitivity of `PSL(2, ℂ)` on `TangentTriple` with its cocycle `faceMap`, and the Descartes circle theorem.

**Main declarations**

- `SphericalPacking.GeneralizedDisc.inversiveProd`, `inversiveProd_smul`: Möbius-invariant inversive inner product.
- `SphericalPacking.GeneralizedDisc.AreTangent`, `areTangent_iff_disjoint_and_inversiveProd`, `tangencyPoint`: external tangency, unique tangency point, and Euclidean criteria.
- `SphericalPacking.TangentTriple`, `canonicalTriple`, `existsUnique_psl_smul_tangentTriple`, `faceMap`: tangent triples and `PSL(2, ℂ)` simple transitivity.
- `SphericalPacking.descartes_circle_eq`, `descartes_ofBall_eq`, `descartes_upperHalfPlane_ofBall_eq`: Descartes circle theorem.

**Literature-linked results**

- *theorem, exact match* — Minkowski/inversive product of generalized discs, external tangency, unique tangency point, and canonical Möbius normalization of tangent triples. (6 declarations; Coxeter 1968; Lagarias, Mallows & Wilks 2002; Graham, Lagarias, Mallows et al. 2003; Beardon 1983)
- *theorem, exact match* — Descartes circle curvature quadratic identity (k_1 + k_2 + k_3 + k_4)^2 = 2(k_1^2 + k_2^2 + k_3^2 + k_4^2) for mutually tangent discs and half-planes. (5 declarations; Coxeter 1968; Lagarias, Mallows & Wilks 2002; Graham, Lagarias, Mallows et al. 2003)

**Sources**: [Stephenson 2005](https://openalex.org/W195777219), *Introduction to Circle Packing: The Theory of Discrete Analytic Functions*; [Beardon 1983](https://doi.org/10.1007/978-1-4612-1146-4), *The Geometry of Discrete Groups*; [Schwerdtfeger 1962](https://doi.org/10.3138/9781487583279), *Geometry of Complex Numbers*; [Coxeter 1968](https://doi.org/10.1007/bf01817563), *Loxodromic sequences of tangent spheres*; [Lagarias, Mallows & Wilks 2002](https://doi.org/10.1080/00029890.2002.11920896), *Beyond the Descartes Circle Theorem*; [Graham, Lagarias, Mallows et al. 2003](https://doi.org/10.1016/s0022-314x(03)00015-5), *Apollonian circle packings: number theory*


