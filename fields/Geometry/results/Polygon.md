# Polygon

Area `PaperLib.Geometry.Polygon` of DeepMind's PaperLib: 29 modules, 1,086 public theorems, 161 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlgebraicPolygon` | 4 | Algebraic Polygon Realization for Strictly Admissible Side Lengths |
| `Basic` | 95 | Affine Edge Calculus, Convex Hulls, and Metric Perimeters of Polygons |
| `Chord/Basic` | 19 | Step-Chord Sums and Unit Regular Polygons |
| `Chord/Concave` | 12 | Lükő's Concave Step-Chord Inequality and Equality Characterizations |
| `Chord/Quadratic` | 8 | Trigonometric Kernel, Real DFT, and Lükő's Quadratic Step-Chord Theorem |
| `Convex/Basic` | 31 | Oriented Edge Half-Planes, Positive Convexity, and Simplicity |
| `Convex/FanDissection` | 27 | Fan Dissection, Convex-Hull Volume, and Planar Separation Witnesses |
| `Convex/WeylMinkowski` | 6 | Extreme Vertices and Planar Weyl--Minkowski Half-Plane Duality |
| `EarClipping` | 31 | Ear-Clipping, Internal Diagonals, and Generalized Angle Sums for Simple Polygons |
| `Equidissection` | 37 | Planar Triangle Dissections, Equidissections, and Area-Proportional Refinement |
| `FejesTothMoment` | 2 | Geometric Power-Moment Evaluation and Fejes Tóth's Inequality |
| `InteriorSector` | 50 | Counterclockwise Sector Angles, Positive Orientation, and Local Interior Sectors |
| `Isoperimetric` | 14 | The Strict Polygonal Isoperimetric Inequality |
| `IsoperimetricExt` | 10 | Polygonal BV Perimeter, Strict Planar Isoperimetric Inequality, and Triangle Geometry |
| `LatticeTriangle` | 38 | Lattice Triangles, Interior Pick Formula, and Unimodular Canonical Forms |
| `MidpointInversion` | 64 | Midpoint-Polygon Inversion, Alternating Multi-Area, and Even-Gon Parity Obstructions |
| `Moment` | 21 | Power Moments of Regular Polygons: Analyticity, Monotonicity, and Hessian Convexity |
| `OrientedArea` | 79 | Determinant Oriented Area over Commutative Rings and Jordan Enclosed Area |
| `Pick` | 35 | Pick's Theorem for Strictly Positively Convex Lattice Polygons |
| `Quadrilateral` | 58 | Midpoint Polygons, Varignon--Euler Identities, and Bretschneider--Brahmagupta Formulas |
| `Regular/Basic` | 44 | Regular Planar Polygons: Definitions, Metric Invariants, Area, and Simplicity |
| `Regular/Inradius` | 80 | Inradius-Parameterized Regular Polygons and Miller--Dorff--Hall Derivative Identities |
| `Regular/Isoperimetric` | 21 | Archimedes' Exhaustion Limits and Discrete Polygonal Isoperimetric Inequalities |
| `ReinhardtPerimeter` | 14 | Reinhardt--Datta Perimeter-Diameter Inequality for Convex Polygons |
| `RightAngled` | 82 | Right-Angled Planar Polygonal Domains |
| `SignedArea` | 100 | Bilinear Shoelace Sums and Oriented Planar Area of Polygons |
| `SimplePick` | 21 | Pick's Theorem for General Simple Lattice Polygons |
| `Triangulation` | 25 | Polyhedral Subdivisions, Hyperplane Refinement, and Simple-Polygon Triangulation |
| `VectorReconstruction` | 58 | Planar Vector Reconstruction and Convex Lattice Polygon Rearrangement |

### Algebraic Polygon Realization for Strictly Admissible Side Lengths

`PaperLib.Geometry.Polygon.AlgebraicPolygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/AlgebraicPolygon.lean) · 4 public theorems · 1 definitions · 498 lines

This module defines strict polygon admissibility for finite tuples of positive real side lengths and proves that any strictly polygon-admissible tuple of at least three positive real algebraic numbers is realized as the moduli of nonzero complex algebraic numbers summing to zero with prescribed initial vector, all under standard Lean axioms.

**Main Definitions and Results**

- `Geometry.IsStrictlyPolygonAdmissible`: strict triangle-type inequalities characterizing tuples of positive side lengths that bound a nondegenerate closed polygon.
- `Geometry.isStrictlyPolygonAdmissible_iff`: unfolding characterization of `Geometry.IsStrictlyPolygonAdmissible`.
- `Geometry.exists_algebraic_split`: splits an algebraic complex vector of length `c` into two algebraic complex vectors of prescribed algebraic lengths `a` and `b` satisfying `|a - b| < c < a + b`.
- `Geometry.exists_algebraic_polygon`: realizes any strictly polygon-admissible tuple of at least three positive real algebraic numbers as the moduli of nonzero complex algebraic numbers summing to zero with prescribed first vector.
- `Geometry.isStrictlyPolygonAdmissible_one_cons_of_mem_Ico`: uniform strict polygon admissibility for `(1, r 0, ..., r (⌈lam⌉ - 1))` when `1 < lam` and each `r j ∈ [1, lam)`.

**Sources**: [Basu, Pollack & Roy 2006](https://doi.org/10.1007/3-540-33099-2), *Algorithms in Real Algebraic Geometry*; [Demaine & O'Rourke 2007](https://doi.org/10.1017/cbo9780511735172), *Geometric Folding Algorithms: Linkages, Origami, Polyhedra*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Kapovich & Millson 1995](https://doi.org/10.4310/jdg/1214457034), *On the moduli space of polygons in the Euclidean plane*


### Affine Edge Calculus, Convex Hulls, and Metric Perimeters of Polygons

`PaperLib.Geometry.Polygon.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Basic.lean) · 95 public theorems · 10 definitions · 953 lines

This module develops the foundational vertex-set, vertex-deletion, affine edge-displacement, convex-hull, and metric perimeter theory of `Polygon P n` over arbitrary types, affine torsors, ordered modules, pseudometric spaces, real normed affine torsors, and Euclidean spaces:

- **Extensionality, vertex set, and vertex deletion**: pointwise vertex extensionality (`Polygon.ext`), `Polygon.vertexSet` with `rotate`/`reverse`/`insertVertex`/`map` laws, finiteness, and inclusion in `Polygon.boundary`, plus vertex deletion `Polygon.eraseVertex` via `Fin.succAbove` and its left-inverse law on `Polygon.insertVertex`.
- **Directed edge displacements and closed-loop telescoping**: `Polygon.edgeVec` in an `AddTorsor V P`, the closed-loop identity `∑ i, poly.edgeVec i = 0` (`Polygon.sum_edgeVec`), transformation under `rotate`, `reverse`, and affine maps, and splitting/contraction laws across `insertVertex` and `eraseVertex`.
- **Polygonal convex hulls**: `Polygon.hull R poly = convexHull R poly.vertexSet`, invariance under `rotate`, `reverse`, and affine maps, containment of edges and `Polygon.boundary R` with `convexHull R (poly.boundary R) = poly.hull R`, invariance under hull-point insertion and edge subdivision, compactness and boundedness over `ℝ`, and agreement with `Affine.Simplex.closedInterior` on `Affine.Triangle.toPolygon`.
- **Metric edge lengths, perimeters, chordal/diameter bounds, and equilateral/cospherical predicates**: `Polygon.edgeLength`, `Polygon.perimeter`, `insertVertex` monotonicity and `edgePath` subdivision invariance, the sharp double-chord and boundary-diameter inequalities `2 * dist x y ≤ poly.perimeter` and `2 * Metric.diam (poly.boundary ℝ) ≤ poly.perimeter`, `Polygon.IsEquilateral` and `Polygon.IsCospherical` with `Affine.Triangle` bridges, and planar `4`-gon witnesses in `EuclideanSpace ℝ (Fin 2)` separating equilaterality from cosphericality.

**Main declarations**

- `Polygon.ext`, `Polygon.vertexSet`, `Polygon.eraseVertex`: extensionality, vertex set, and vertex deletion.
- `Polygon.edgeVec`, `Polygon.sum_edgeVec`, `Polygon.edgeVec_eraseVertex_succ_self`: directed edge displacements, closed-loop zero-sum identity, and adjacent-edge contraction under `eraseVertex`.
- `Polygon.hull`, `Polygon.convexHull_boundary_eq_hull`, `Polygon.hull_insertVertex_of_mem`, `Polygon.isCompact_hull`, `Affine.Triangle.toPolygon_hull_eq_closedInterior`: polygonal convex hull, boundary-hull equality, hull-point insertion, compactness, and triangle bridge.
- `Polygon.edgeLength`, `Polygon.perimeter`, `Polygon.perimeter_le_insertVertex`, `Polygon.perimeter_insertVertex_edgePath`: metric edge lengths, perimeter, vertex-insertion monotonicity, and subdivision invariance.
- `Polygon.two_mul_dist_le_perimeter`, `Polygon.two_mul_dist_le_perimeter_of_mem_boundary`, `Polygon.two_mul_diam_boundary_le_perimeter`: sharp chordal and boundary-diameter bounds.
- `Polygon.IsEquilateral`, `Polygon.IsCospherical`, `Polygon.planarRhombus`, `Polygon.planarRectangleOneTwo`: equilateral and cospherical polygon predicates, triangle characterizations, and nontrivial planar separation witnesses.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*


### Step-Chord Sums and Unit Regular Polygons

`PaperLib.Geometry.Polygon.Chord.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Chord/Basic.lean) · 19 public theorems · 4 definitions · 297 lines

Flags: 1 formalization caveat

Step-chord squared sums `Polygon.stepChordSqSum` for `n`-gons in pseudometric spaces, circumradii `Polygon.unitRegularRadius`, and unit-edge regular planar polygons `Polygon.unitRegularOfBasis` and `Polygon.unitRegular` with exact `k`-step chord-length formulas and equilateral regularity characterization.

**Main declarations**

- `Polygon.stepChordSqSum`, `Polygon.stepChordSqSum_def`, `Polygon.stepChordSqSum_zero`, `Polygon.stepChordSqSum_one`, `Polygon.stepChordSqSum_rotate`, `Polygon.stepChordSqSum_reverse`, `Polygon.stepChordSqSum_map_isometry`.
- `Polygon.unitRegularRadius`, `Polygon.unitRegularRadius_pos`, `Polygon.unitRegularRadius_nonneg`, `Polygon.unitRegularOfBasis`, `Polygon.edgeLength_unitRegularOfBasis`, `Polygon.unitRegular`, `Polygon.edgeLength_unitRegular`, `Polygon.isPosRegular_unitRegular`, `Polygon.isRegular_unitRegular`, `Polygon.isStrictlyPosConvex_unitRegular`, `Polygon.dist_unitRegular_step`, `Polygon.stepChordSqSum_unitRegular`, `Polygon.isRegular_and_unitEdges_iff_exists_unitRegular`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Lükő 1966](https://doi.org/10.1007/bf02760067), *On the mean length of the chords of a closed curve*


### Lükő's Concave Step-Chord Inequality and Equality Characterizations

`PaperLib.Geometry.Polygon.Chord.Concave` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Chord/Concave.lean) · 12 public theorems · 3 definitions · 801 lines

Guarded `WithBot ℝ` evaluation `Polygon.evalIoiWithBot` on `(0, ∞)` and Lükő's (1966) concave step-chord inequality `Polygon.stepChordConcaveSumWithBot_le`, together with the sharp equality characterizations for `5 ≤ n`, `2 ≤ k ≤ n / 2` (`Polygon.stepChordConcaveSumWithBot_eq_iff`) and for `n = 4`, `k = 2` under strict concavity (`Polygon.stepChordConcaveSumWithBot_eq_iff_four_two`), together with a regular pentagon example and a non-regular unit rhombus showing sharpness at `n = 4, k = 2`.

**Main declarations**

- `Polygon.evalIoiWithBot`, `Polygon.evalIoiWithBot_def`, `Polygon.evalIoiWithBot_of_pos`, `Polygon.evalIoiWithBot_of_nonpos_of_bddBelow`, `Polygon.evalIoiWithBot_of_nonpos_of_not_bddBelow`.
- `Polygon.stepChordConcaveSumWithBot`, `Polygon.stepChordConcaveSumWithBot_def`, `Polygon.stepChordConcaveSumWithBot_eq_coe_of_pos`.
- `Polygon.stepChordConcaveSumWithBot_le`, `Polygon.stepChordConcaveSum_le_of_concaveOn`, `Polygon.stepChordConcaveSumWithBot_eq_iff`, `Polygon.stepChordConcaveSumWithBot_eq_iff_four_two`.
- `Polygon.stepChordSqSum_unitRegular_five_two`, `Polygon.planarUnitRhombus_eq_stepChordSqSum_four_two_and_not_isRegular`.

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Lükő 1966](https://doi.org/10.1007/bf02760067), *On the mean length of the chords of a closed curve*


### Trigonometric Kernel, Real DFT, and Lükő's Quadratic Step-Chord Theorem

`PaperLib.Geometry.Polygon.Chord.Quadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Chord/Quadratic.lean) · 8 public theorems · 2 definitions · 1,156 lines

Lükő's (1966) trigonometric kernel inequality, real discrete Fourier transform Parseval and difference identities for polygons, the quadratic step-chord inequality `Polygon.stepChordSqSum_le_of_sum_edgeLength_sq` with its exact affine-regular equality characterization `Polygon.stepChordSqSum_eq_iff_exists_affineMap_unitRegular` for `4 ≤ n` and `2 ≤ k ≤ n / 2`, and equilateral affine-regular isometry rigidity for `5 ≤ n`.

**Main declarations**

- `Polygon.sin_mul_sq_le_ratio_mul_sin_sq`, `Polygon.sin_mul_sq_lt_ratio_mul_sin_sq`.
- `Polygon.stepChordSqSum_le_of_sum_edgeLength_sq`, `Polygon.stepChordSqSum_le_of_edgeLength_le_one`, `Polygon.stepChordSqSum_eq_of_affineMap_unitRegular`, `Polygon.stepChordSqSum_eq_iff_exists_affineMap_unitRegular`.
- `Polygon.isometry_of_isEquilateral_map_unitRegular`, `Polygon.isRegular_of_eq_map_unitRegular`.

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Groemer 1996](https://doi.org/10.1017/cbo9780511530005), *Geometric Applications of Fourier Series and Spherical Harmonics*; [Lükő 1966](https://doi.org/10.1007/bf02760067), *On the mean length of the chords of a closed curve*; [Schoenberg 1950](https://doi.org/10.1080/00029890.1950.11999555), *The Finite Fourier Series and Elementary Geometry*


### Oriented Edge Half-Planes, Positive Convexity, and Simplicity

`PaperLib.Geometry.Polygon.Convex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Convex/Basic.lean) · 31 public theorems · 5 definitions · 492 lines

Oriented closed and open left edge half-planes, weak and strict positive convexity, simplicity, Jordan-curve boundaries, and strict signed-area positivity for polygons in oriented Euclidean planes:

- **Oriented edge half-planes and positive convexity**: `Polygon.closedEdgeHalfPlane`, `Polygon.openEdgeHalfPlane`, `Polygon.interior_closedEdgeHalfPlane_eq_openEdgeHalfPlane`, `Polygon.IsWeaklyPosConvex`, and `Polygon.IsStrictlyPosConvex` with cyclic, reversal, and positive-determinant affine transport symmetries, convexity, and closedness/openness.
- **Local turn positivity, simplicity, and signed area positivity**: every strictly positively convex polygon is weakly positively convex, vertex-injective, vertex-nondegenerate, and simple (`Polygon.IsSimple`) with Jordan-curve boundary and `0 < poly.signedArea o`, characterizing `Affine.Triangle.toPolygon`.

**Main declarations**

- `Polygon.closedEdgeHalfPlane`, `Polygon.openEdgeHalfPlane`, `Polygon.convex_closedEdgeHalfPlane`, `Polygon.convex_openEdgeHalfPlane`, `Polygon.isClosed_closedEdgeHalfPlane`, `Polygon.isOpen_openEdgeHalfPlane`, `Polygon.interior_closedEdgeHalfPlane_eq_openEdgeHalfPlane`, `Polygon.IsWeaklyPosConvex`, `Polygon.IsStrictlyPosConvex`, `Polygon.IsStrictlyPosConvex.isStrictlyPosConvex_map_affineMap`, `Polygon.hull_subset_iInter_closedEdgeHalfPlane`.
- `Polygon.IsStrictlyPosConvex.areaForm_edgeVec_pos`, `Polygon.IsStrictlyPosConvex.hasNondegenerateVertices`, `Polygon.IsStrictlyPosConvex.isWeaklyPosConvex`, `Polygon.IsStrictlyPosConvex.injective`, `Polygon.IsStrictlyPosConvex.isSimple`, `Polygon.IsStrictlyPosConvex.isJordanCurve_boundary`, `Polygon.IsStrictlyPosConvex.signedArea_pos`, `Affine.Triangle.toPolygon_isStrictlyPosConvex_iff`.

**Sources**: [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*


### Fan Dissection, Convex-Hull Volume, and Planar Separation Witnesses

`PaperLib.Geometry.Polygon.Convex.FanDissection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Convex/FanDissection.lean) · 27 public theorems · 2 definitions · 570 lines

Fan-triangle dissection, two-dimensional Euclidean Hausdorff and Lebesgue hull volume for strictly positively convex polygons, and concrete planar separation witnesses in `EuclideanSpace ℝ (Fin 2)`:

- **Fan dissection and hull measure**: `IsStrictlyPosConvex.fanTriangle` dissects `poly.hull ℝ` into `n - 2` positively oriented triangles overlapping only in `μHE[2]`-null diagonal lines, yielding `μHE[2].real (poly.hull ℝ) = poly.signedArea o` and `volume.real (poly.hull ℝ) = poly.signedArea stdPlaneOrientation`.
- **Planar witnesses**: strict positive convexity and simplicity of `unitSquarePolygon`, `planarRhombus`, and `planarRectangleOneTwo`; hull volume `1` of the self-crossing `bowtiePolygon`; and the non-convex simple `Polygon.dartPolygon` separating signed area `1` from hull volume `2`.

**Main declarations**

- `Polygon.IsStrictlyPosConvex.areaForm_vsub_zero_pos`, `Polygon.IsStrictlyPosConvex.fanTriangle`, `Polygon.IsStrictlyPosConvex.hull_eq_iUnion_fanTriangle`, `Polygon.IsStrictlyPosConvex.fanTriangle_closedInterior_inter_subset_affineSpan`, `Polygon.IsStrictlyPosConvex.euclideanHausdorffMeasure_inter_fanTriangle`, `Polygon.IsStrictlyPosConvex.euclideanHausdorffMeasure_real_hull_eq_signedArea`, `Polygon.IsStrictlyPosConvex.euclideanHausdorffMeasure_hull_eq_ofReal_signedArea`, `Polygon.IsStrictlyPosConvex.measureReal_hull_eq_signedArea`, `Polygon.IsStrictlyPosConvex.volume_hull_eq_ofReal_signedArea`.
- `Polygon.isStrictlyPosConvex_unitSquarePolygon`, `Polygon.isStrictlyPosConvex_planarRhombus`, `Polygon.isSimple_planarRhombus`, `Polygon.isStrictlyPosConvex_planarRectangleOneTwo`, `Polygon.isSimple_planarRectangleOneTwo`, `Polygon.measureReal_hull_bowtiePolygon`, `Polygon.dartPolygon`, `Polygon.isSimple_dartPolygon`, `Polygon.not_isWeaklyPosConvex_dartPolygon`, `Polygon.not_isStrictlyPosConvex_dartPolygon`, `Polygon.signedArea_dartPolygon`, `Polygon.measureReal_hull_dartPolygon`.

**Sources**: [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*


### Extreme Vertices and Planar Weyl--Minkowski Half-Plane Duality

`PaperLib.Geometry.Polygon.Convex.WeylMinkowski` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Convex/WeylMinkowski.lean) · 6 public theorems · 1 definitions · 466 lines

Extreme-point identification and planar Weyl--Minkowski half-plane duality for strictly positively convex polygons in oriented Euclidean planes:

- **Extreme-point identification**: `(poly.hull ℝ).extremePoints ℝ = poly.vertexSet`.
- **Planar Weyl--Minkowski duality**: the vertex centroid lies in `interior (poly.hull ℝ) = ⋂ i, poly.openEdgeHalfPlane o i`, the polygonal hull satisfies `poly.hull ℝ = ⋂ i, poly.closedEdgeHalfPlane o i`, and `frontier (poly.hull ℝ) = poly.boundary ℝ`.

**Main declarations**

- `Polygon.IsStrictlyPosConvex.extremePoints_hull`.
- `Polygon.IsStrictlyPosConvex.centroid_mem_iInter_openEdgeHalfPlane`, `Polygon.IsStrictlyPosConvex.centroid_mem_interior_hull`, `Polygon.IsStrictlyPosConvex.hull_eq_iInter_closedEdgeHalfPlane`, `Polygon.IsStrictlyPosConvex.interior_hull_eq_iInter_openEdgeHalfPlane`, `Polygon.IsStrictlyPosConvex.frontier_hull_eq_boundary`.

**Sources**: [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Ear-Clipping, Internal Diagonals, and Generalized Angle Sums for Simple Polygons

`PaperLib.Geometry.Polygon.EarClipping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/EarClipping.lean) · 31 public theorems · 8 definitions · 983 lines

Meisters' internal-diagonal existence theorem, polygon splitting along an internal diagonal into two strictly smaller positively oriented simple polygons, the generalized additive sector-measure angle-sum theorem `∑ i, Φ (poly.outVec i) (poly.inVec i) = (n - 2) * π`, the classical Euclidean interior-angle sum theorem, and concrete convex, non-convex reflex, and clockwise witnesses.

**Main declarations**

- `Polygon.IsInternalDiagonal`, `Polygon.IsPositivelyOriented.exists_internalDiagonal`.
- `Polygon.splitLeft`, `Polygon.splitRight`, `Polygon.IsPositivelyOriented.split_isPositivelyOriented`, `Polygon.IsPositivelyOriented.sum_sectorMeasure_split`.
- `Polygon.IsPositivelyOriented.sum_sectorMeasure_eq`, `Polygon.IsPositivelyOriented.sum_interiorAngle_eq`.
- `Polygon.unitSquareComplex`, `Polygon.dartComplex`, `Polygon.isPositivelyOriented_unitSquareComplex`, `Polygon.not_isPositivelyOriented_reverse_unitSquareComplex`, `Polygon.isPositivelyOriented_dartComplex`, `Polygon.pi_lt_interiorAngle_dartComplex_two`.

**Sources**: [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*; [Meisters 1975](https://doi.org/10.1080/00029890.1975.11993898), *Polygons Have Ears*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*


### Planar Triangle Dissections, Equidissections, and Area-Proportional Refinement

`PaperLib.Geometry.Polygon.Equidissection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Equidissection.lean) · 37 public theorems · 11 definitions · 1,352 lines

Reusable mathematical infrastructure for finite triangle dissections and equidissections of planar sets and simple polygons in `EuclideanSpace ℝ (Fin 2)`:

- **Convex & triangle separation and triangle equidissection**: strict affine-functional interior bounds (`Convex.lt_of_mem_interior_of_affineMap_le`), hyperplane separation of triangle interiors (`Affine.Triangle.disjoint_interior_of_affineMap_le_of_le`), and $k$-piece equidissection of any nondegenerate planar triangle (`Affine.Triangle.exists_equidissection_of_pos`).
- **Triangle dissections, equidissections, and refinement**: finite triangle dissections (`EuclideanGeometry.IsTriangleDissection`) and equidissections (`EuclideanGeometry.IsTriangleEquidissection`), cell injectivity, Lebesgue area additivity, subdivision refinement (`IsTriangleDissection.refine`), area-proportional refinement (`exists_equidissection_of_volume_prop`, `exists_equidissection_of_fin_prop`, `exists_equidissection_of_fin_ratio`), and gluing over region partitions (`exists_equidissection_of_region_partition`).
- **Simple-polygon measure coverage, affine invariance, and equidissection spectrum**: measure-deficit completeness (`Polygon.IsSimple.isTriangleDissection_of_sum_volume_eq`), affine transport of `Polygon.enclosedRegion` and dissections/equidissections, `Polygon.equidissectionSpectrum` with positivity, dihedral/affine invariance, multiplicative/even closure, non-convexity obstruction at $m = 1$, and unit-square and reflex-dart witnesses.

**Main declarations**

- `Convex.lt_of_mem_interior_of_affineMap_le`, `Affine.Triangle.disjoint_interior_of_affineMap_le_of_le`, `Affine.Triangle.exists_equidissection_of_pos`.
- `EuclideanGeometry.IsTriangleDissection`, `EuclideanGeometry.isTriangleDissection_def`, `EuclideanGeometry.isTriangleDissection_iff`, `EuclideanGeometry.IsTriangleDissection.injOn_closedInterior`, `EuclideanGeometry.IsTriangleDissection.subset_of_mem`, `EuclideanGeometry.IsTriangleDissection.sum_volume_eq_measureReal`, `EuclideanGeometry.IsTriangleEquidissection`, `EuclideanGeometry.isTriangleEquidissection_def`, `EuclideanGeometry.isTriangleEquidissection_iff`, `EuclideanGeometry.IsTriangleEquidissection.isTriangleDissection`, `EuclideanGeometry.isTriangleEquidissection_iff_forall_eq`, `EuclideanGeometry.IsTriangleEquidissection.volume_eq_div_card`.
- `EuclideanGeometry.IsTriangleDissection.refine`, `EuclideanGeometry.IsTriangleDissection.exists_equidissection_of_volume_prop`, `EuclideanGeometry.IsTriangleDissection.exists_equidissection_of_fin_prop`, `EuclideanGeometry.IsTriangleDissection.exists_equidissection_of_fin_ratio`, `EuclideanGeometry.IsTriangleDissection.exists_equidissection_of_region_partition`, `EuclideanGeometry.IsTriangleDissection.image_affineEquiv`, `EuclideanGeometry.IsTriangleEquidissection.image_affineEquiv`.
- `Polygon.IsSimple.isTriangleDissection_of_sum_volume_eq`, `Polygon.enclosedRegion_map_affineEquiv`, `Polygon.equidissectionSpectrum`, `Polygon.equidissectionSpectrum_def`, `Polygon.mem_equidissectionSpectrum_iff`, `Polygon.IsSimple.pos_of_mem_equidissectionSpectrum`, `Polygon.equidissectionSpectrum_rotate`, `Polygon.equidissectionSpectrum_reverse`, `Polygon.equidissectionSpectrum_map_affineEquiv`, `Affine.Triangle.pos_mem_equidissectionSpectrum_toPolygon`, `Polygon.mul_mem_equidissectionSpectrum`, `Polygon.even_mem_equidissectionSpectrum_of_two_mem`, `Polygon.IsSimple.one_notMem_equidissectionSpectrum_of_not_convex`, `Polygon.one_notMem_equidissectionSpectrum_of_not_convex_enclosedRegion`.
- `Polygon.two_mem_equidissectionSpectrum_unitSquarePolygon`, `Polygon.even_mem_equidissectionSpectrum_unitSquarePolygon`, `Polygon.two_mem_equidissectionSpectrum_dartPolygon`, `Polygon.one_notMem_equidissectionSpectrum_dartPolygon`.

**Sources**: [Stein & Szabó 1994](https://doi.org/10.5948/upo9781614440246), *Algebra and Tiling*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Monsky 1970](https://doi.org/10.1080/00029890.1970.11992441), *On Dividing a Square Into Triangles*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*


### Geometric Power-Moment Evaluation and Fejes Tóth's Inequality

`PaperLib.Geometry.Polygon.FejesTothMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/FejesTothMoment.lean) · 2 public theorems · 7 definitions · 876 lines

Exact geometric evaluation of the central `r`-th power moment of an inradius-parameterized regular planar `n`-gon (`Polygon.setIntegral_norm_rpow_hull_regularOfInradius`) and Fejes Tóth's moment inequality for strictly positively convex planar `n`-gons (`Polygon.regularMoment_le_setIntegral_norm_sub_rpow`), proved under standard Lean axioms.

**Main declarations**

- `Polygon.setIntegral_norm_rpow_hull_regularOfInradius`
- `Polygon.regularMoment_le_setIntegral_norm_sub_rpow`

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Counterclockwise Sector Angles, Positive Orientation, and Local Interior Sectors

`PaperLib.Geometry.Polygon.InteriorSector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/InteriorSector.lean) · 50 public theorems · 7 definitions · 879 lines

Flags: 1 formalization caveat

Counterclockwise sector geometry, additive sector measures on triangles, positive orientation of simple planar polygons in `ℂ`, the local interior-sector characterization at every vertex, and the lexicographically leftmost extreme-vertex orientation criterion.

**Main declarations**

- `Polygon.ccwAngle`, `Polygon.InOpenCCWSector`, `Polygon.ccwAngle_add_ccwAngle`, `Polygon.ccwAngle_add_symm`, `Polygon.triangle_sectorMeasure_sum`.
- `Polygon.outVec`, `Polygon.inVec`, `Polygon.interiorAngle`, `Polygon.interiorRegion`, `Polygon.IsPositivelyOriented`, `Polygon.IsSimple.isPositivelyOriented_iff_jordanSign_eq_one`, `Polygon.IsSimple.isPositivelyOriented_or_reverse`, `Polygon.IsPositivelyOriented.not_reverse`, `Polygon.isPositivelyOriented_rotate_iff`, `Polygon.IsPositivelyOriented.inOpenCCWSector_of_openSegment_subset`, `Polygon.IsPositivelyOriented.eventually_add_smul_mem_interiorRegion`, `Polygon.IsSimple.isPositivelyOriented_iff_im_div_pos_at_lexMin`.

**Sources**: [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*


### The Strict Polygonal Isoperimetric Inequality

`PaperLib.Geometry.Polygon.Isoperimetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Isoperimetric.lean) · 14 public theorems · 0 definitions · 375 lines

Total variation of polygonal boundary parametrizations and the general and strict polygonal isoperimetric inequalities in the Euclidean plane under standard Lean axioms:

- **Arclength variation of polygonal boundary parametrizations**: for any nonempty polygon `poly : Polygon P n` (`[NeZero n]`) in a real normed affine torsor `P`, the total variation `eVariationOn poly.boundaryParam (Set.Icc 0 n)` equals `ENNReal.ofReal poly.perimeter`, so `poly.boundaryParam` has bounded variation on `[0, n]` with real arclength `(eVariationOn poly.boundaryParam (Set.Icc 0 n)).toReal = poly.perimeter`.
- **Non-circularity of polygonal boundaries and general polygonal isoperimetric inequality**: no planar polygon in `EuclideanSpace ℝ (Fin 2)` has boundary equal to a circle of positive radius (`Polygon.boundary_ne_sphere`), because every point of a Euclidean circle of positive radius is an extreme point of the closed disk whereas the convex hull of a polygon is generated by its finite vertex set. Combining the Fourier-analytic rectifiable isoperimetric inequality and its circular equality characterization with polygonal arclength and contour signed area yields `4 * π * |poly.signedArea stdPlaneOrientation| ≤ poly.perimeter ^ 2` for every planar polygon, strict inequality whenever `0 < poly.perimeter`, and equality if and only if `poly.perimeter = 0`.
- **Strict polygonal isoperimetric inequality for simple polygons and witnesses**: every nonempty simple polygon (`poly.IsSimple ℝ`) has strictly positive perimeter and therefore satisfies both `4 * π * |poly.signedArea stdPlaneOrientation| < poly.perimeter ^ 2` and `4 * π * volume.real poly.enclosedRegion < poly.perimeter ^ 2`, witnessed on the unit square `Polygon.unitSquarePolygon` alongside degenerate equality on constant polygons.

**Main declarations**

- `Polygon.eVariationOn_boundaryParam_Icc_natCast_succ`, `Polygon.eVariationOn_boundaryParam_Icc_zero_natCast`, `Polygon.boundedVariationOn_boundaryParam_Icc_zero_natCast`, `Polygon.toReal_eVariationOn_boundaryParam_Icc_zero_natCast`.
- `Polygon.boundary_ne_sphere`, `Polygon.four_mul_pi_mul_abs_signedArea_le_perimeter_sq`, `Polygon.four_mul_pi_mul_abs_signedArea_lt_perimeter_sq_of_perimeter_pos`, `Polygon.four_mul_pi_mul_abs_signedArea_eq_perimeter_sq_iff`.
- `Polygon.IsSimple.perimeter_pos`, `Polygon.IsSimple.four_mul_pi_mul_abs_signedArea_lt_perimeter_sq`, `Polygon.IsSimple.four_mul_pi_mul_measureReal_enclosedRegion_lt_perimeter_sq`.
- `Polygon.perimeter_unitSquarePolygon`, `Polygon.four_mul_pi_mul_measureReal_enclosedRegion_lt_perimeter_sq_unitSquarePolygon`, `Polygon.four_mul_pi_mul_abs_signedArea_eq_perimeter_sq_const`.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Groemer 1996](https://doi.org/10.1017/cbo9780511530005), *Geometric Applications of Fourier Series and Spherical Harmonics*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Osserman 1978](https://doi.org/10.1090/s0002-9904-1978-14553-4), *The isoperimetric inequality*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*


### Polygonal BV Perimeter, Strict Planar Isoperimetric Inequality, and Triangle Geometry

`PaperLib.Geometry.Polygon.IsoperimetricExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/IsoperimetricExt.lean) · 10 public theorems · 0 definitions · 598 lines

This module establishes the relationship between the Euclidean metric perimeter of a simple planar polygon in `EuclideanSpace ℝ (Fin 2)` and the bounded-variation perimeter of its Jordan enclosed region, deduces the strict polygonal isoperimetric inequality via quantitative isoperimetric stability, and proves elementary area and interior-distance bounds for Euclidean triangles:

- **Polygonal BV perimeter bound**: for any nonempty simple polygon `poly` in `EuclideanSpace ℝ (Fin 2)`, Green's flux--divergence theorem along the complexified polygonal boundary yields `TauCeti.perimeter volume ⊤ poly.enclosedRegion ≤ ENNReal.ofReal poly.perimeter`, whence finiteness and the real bound `(TauCeti.perimeter volume ⊤ poly.enclosedRegion).toReal ≤ poly.perimeter`.
- **Strict polygonal isoperimetric inequality**: no simple polygon encloses a Euclidean disk, so `0 < PaperLib.Geometry.MeasureTheory.fraenkelAsymmetry volume poly.enclosedRegion`. Combining this with the $2$-dimensional Figalli--Maggi--Pratelli quantitative isoperimetric inequality yields the strict inequality `4 * Real.pi * volume.real poly.enclosedRegion < poly.perimeter ^ 2`.
- **Euclidean triangle area and interior-diameter bounds**: exact area `Real.sqrt 3 / 4 * s ^ 2` for equilateral triangles of side length `s ≥ 0`, specialization `Real.sqrt 3 / 4` at `s = 1`, and tight diameter and interior-distance bounds (`dist x y ≤ s` on the convex hull and `dist x y < s` when `x` lies in the interior) for triangles of side lengths at most `s`.

**Main declarations**

- `Polygon.perimeter_volume_enclosedRegion_le`, `Polygon.perimeter_volume_enclosedRegion_ne_top`, `Polygon.toReal_perimeter_volume_enclosedRegion_le`.
- `Polygon.IsSimple.fraenkelAsymmetry_enclosedRegion_pos`, `Polygon.IsSimple.four_mul_pi_mul_volume_real_enclosedRegion_lt_perimeter_sq`.
- `EuclideanGeometry.area_equilateral_triangle`, `EuclideanGeometry.area_unit_equilateral_triangle`, `EuclideanGeometry.dist_le_of_mem_convexHull_triangle`, `EuclideanGeometry.mem_interior_triangle_dist_lt`, `EuclideanGeometry.dist_lt_of_mem_interior_convexHull_triangle`.

**Sources**: [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Fusco, Maggi & Pratelli 2008](https://doi.org/10.4007/annals.2008.168.941), *The sharp quantitative isoperimetric inequality*; [Osserman 1978](https://doi.org/10.1090/s0002-9904-1978-14553-4), *The isoperimetric inequality*


### Lattice Triangles, Interior Pick Formula, and Unimodular Canonical Forms

`PaperLib.Geometry.Polygon.LatticeTriangle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/LatticeTriangle.lean) · 38 public theorems · 3 definitions · 859 lines

Structural, interior-count, unimodular-transport, and canonical-form theory for planar lattice triangles in `EuclideanSpace ℝ (Fin 2)` built on `PaperLib.Geometry.Polygon.Pick` and `PaperLib.NumberTheory.GeometryOfNumbers.LatticeTrigonometry`:

1. **Affine triangle bridges, interior barycentric form, and open-segment counts**: `Polygon.affineIndependent_intToEuclidean_iff`, `Polygon.mkLatticeTriangle`, `Polygon.exists_vertices_of_isLatticePolygon`, `Polygon.mem_latticeTriangle_iff_barycentric`, `Polygon.mem_interior_latticeTriangle_iff`, `Polygon.frontier_latticeTriangle_eq_segments`, `Polygon.ncard_latticePoints_openSegment`, `Polygon.ncard_latticePoints_frontier_latticeTriangle_eq_gcd`, and interior Pick forms `Polygon.pick_latticeTriangle_interior` / `Polygon.pick_latticeTriangle_interior_nat`.
2. **Unimodular integer affine equivalence transport**: `Polygon.intAffineEquivToEuclidean` extends `f : (Fin 2 → ℤ) ≃ᵃ[ℤ] (Fin 2 → ℤ)` to a homeomorphic real affine automorphism preserving `|intDet2|`, `latticeTriangle`, its interior/frontier, `B`, `I`, and interior collinearity.
3. **Primitive-edge criterion and canonical lattice triangle theorem**: `Polygon.exists_primitive_edge_of_frontier_ncard_le_five` and `Polygon.exists_canonical_latticeTriangle_of_isPrimitiveVec` reduce triangles with `B ≤ 5` (or a primitive edge) to `latticeTriangle ![0, 0] ![1, 0] ![u, v]` (`0 < v`), preserving `B`, `I`, and interior collinearity (`Polygon.exists_canonical_latticeTriangle_of_frontier_ncard_le_five`).
4. **Positive and sharpness witnesses**: `(0, 0), (1, 0), (2, 12)` (`B = 4`, `I = 5`, collinear interior lattice points) and `(0, 0), (2, 0), (0, 2)` (`B = 6`, zero primitive edges).

**Main declarations**

- `Polygon.affineIndependent_intToEuclidean_iff`, `Polygon.mkLatticeTriangle`, `Polygon.mkLatticeTriangle_isLatticePolygon`, `Polygon.mkLatticeTriangle_closedInterior`, `Polygon.exists_vertices_of_isLatticePolygon`, `Polygon.mem_latticeTriangle_iff_barycentric`, `Polygon.mem_interior_latticeTriangle_iff`, `Polygon.frontier_latticeTriangle_eq_segments`, `Polygon.ncard_latticePoints_openSegment`, `Polygon.ncard_latticePoints_frontier_latticeTriangle_eq_gcd`, `Polygon.three_le_ncard_latticePoints_frontier_latticeTriangle`, `Polygon.pick_latticeTriangle_interior`, `Polygon.pick_latticeTriangle_interior_nat`.
- `Polygon.intAffineEquivToEuclidean`, `Polygon.intAffineEquivToEuclidean_intToEuclidean`, `Polygon.intAffineEquivToEuclidean_isHomeomorph`, `Polygon.natAbs_intDet2_affineEquiv`, `Polygon.image_latticeTriangle_intAffineEquivToEuclidean`, `Polygon.image_interior_latticeTriangle_intAffineEquivToEuclidean`, `Polygon.image_frontier_latticeTriangle_intAffineEquivToEuclidean`, `Polygon.ncard_latticePoints_frontier_affineEquiv`, `Polygon.ncard_latticePoints_interior_affineEquiv`, `Polygon.collinear_interior_latticePoints_affineEquiv`.
- `Polygon.exists_primitive_edge_of_frontier_ncard_le_five`, `Polygon.exists_canonical_latticeTriangle_of_isPrimitiveVec`, `Polygon.exists_canonical_latticeTriangle_of_frontier_ncard_le_five`.
- `Polygon.intDet2_witness_thinTriangle`, `Polygon.ncard_latticePoints_frontier_witness_thinTriangle`, `Polygon.ncard_latticePoints_interior_witness_thinTriangle`, `Polygon.collinear_interior_latticePoints_witness_thinTriangle`, `Polygon.intDet2_witness_doubleTriangle`, `Polygon.ncard_latticePoints_frontier_witness_doubleTriangle`, `Polygon.not_isPrimitiveVec_edges_witness_doubleTriangle`.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Grünbaum & Shephard 1993](https://doi.org/10.1080/00029890.1993.11990380), *Pick's Theorem*


### Midpoint-Polygon Inversion, Alternating Multi-Area, and Even-Gon Parity Obstructions

`PaperLib.Geometry.Polygon.MidpointInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/MidpointInversion.lean) · 64 public theorems · 12 definitions · 935 lines

Inversion of `Polygon.midpointPolygon` in affine torsors, the alternating multi-area invariant and companion $2$-form identity for odd-sided polygons, and even-sided parity obstructions and fiber signed-area invariance.

**Main declarations**

- **Odd-$n$ inversion**: `Polygon.outscribedPolygon`, `Polygon.outscribedPolygon_apply_vsub`, `Polygon.outscribedPolygon_apply_vec`, `Polygon.outscribedPolygon_rotate`, `Polygon.outscribedPolygon_map`, `Polygon.outscribedPolygon_finRotate_two_vsub`, `Polygon.midpointPolygon_outscribedPolygon`, `Polygon.outscribedPolygon_midpointPolygon`, `Polygon.existsUnique_midpointPolygon_eq`, `Polygon.midpointPolygonEquiv`, `Polygon.sum_dist_outscribedPolygon_finRotate_two`.
- **Alternating multi-area**: `Polygon.alternatingShoelaceAt`, `Polygon.alternatingShoelaceAt_eq_alternatingShoelaceAt`, `Polygon.alternatingShoelace`, `Polygon.alternatingShoelace_eq_sum_chords`, `Polygon.alternatingShoelace_rotate`, `Polygon.alternatingShoelace_reverse`, `Polygon.shoelace_outscribedPolygon`, `Polygon.sum_bilinear_outscribed_sub_swap`, `Polygon.alternatingArea`, `Polygon.alternatingArea_three`, `Polygon.signedArea_outscribedPolygon`.
- **Even-$n$ obstruction & fibers**: `Polygon.alternatingVertexSum`, `Polygon.alternatingVertexSum_eq_sum_vsub`, `Polygon.alternatingVertexSum_eq_sum`, `Polygon.alternatingVertexSum_map_vadd`, `Polygon.alternatingVertexSum_rotate`, `Polygon.outscribedPolygonFrom`, `Polygon.exists_midpointPolygon_eq_iff`, `Polygon.midpointPolygon_eq_iff_vsub_eq`, `Polygon.existsUnique_midpointPolygon_eq_and_apply_zero`, `Polygon.outscribedFiberEquiv`, `Polygon.shoelace_eq_of_midpointPolygon_eq`, `Polygon.signedArea_eq_of_midpointPolygon_eq`.
- **Witnesses**: `Polygon.rightTrianglePolygon`, `Polygon.unitSquareOutscribed₁`, `Polygon.unitSquareOutscribed₂`, `Polygon.unitTrapezoidPolygon`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [Berlekamp, Gilbert & Sinden 1965](https://doi.org/10.1080/00029890.1965.11970512), *A Polygon Problem*; [Schoenberg 1950](https://doi.org/10.1080/00029890.1950.11999555), *The Finite Fourier Series and Elementary Geometry*


### Power Moments of Regular Polygons: Analyticity, Monotonicity, and Hessian Convexity

`PaperLib.Geometry.Polygon.Moment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Moment.lean) · 21 public theorems · 9 definitions · 841 lines

Flags: 1 formalization caveat

Analytic continuation `Polygon.regularMoment r a k` of the central `r`-th power moment of a regular planar `k`-gon of area `a`, its polar-angle integral representation, smoothness, monotonicity, strict Hessian positivity, joint and perspective convexity, uniform minimum-eigenvalue scaling, and second-order Taylor lower bounds for finite sums under standard Lean axioms.

**Main declarations**

- `Polygon.regularMoment`, `Polygon.regularMoment_def`, `Polygon.regularMoment_of_pos`, `Polygon.regularMoment_pos`, `Polygon.regularMoment_mul_area`, `Polygon.regularMoment_eq_polarIntegral`.
- `Polygon.contDiffOn_regularMoment_one`, `Polygon.strictMonoOn_regularMoment_area`, `Polygon.strictAntiOn_regularMoment_Ioi`, `Polygon.strictAntiOn_regularMoment`, `Polygon.convexOn_regularMoment_Ioi`, `Polygon.convexOn_regularMoment`, `Polygon.convexOn_perspective_regularMoment`.
- `Polygon.hessianMinEig`, `Polygon.hessianMinEig_def`, `Polygon.hessianMinEig_pos`, `Polygon.exists_hessianMinEig_bounds`, `Polygon.sum_regularMoment_ge_add_quad`.

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Determinant Oriented Area over Commutative Rings and Jordan Enclosed Area

`PaperLib.Geometry.Polygon.OrientedArea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/OrientedArea.lean) · 79 public theorems · 8 definitions · 913 lines

Flags: 2 formalization caveats

Algebraic determinant-based oriented area of planar polygons over arbitrary commutative rings and fields of characteristic not two, together with the Euclidean--complex isometric bridge, Lebesgue area of Euclidean triangles, and the Jordan enclosed region and Lebesgue area of arbitrary (not necessarily convex) simple planar polygons:

- **Coordinate alternating form, $3 \times 3$ homogeneous determinant, and collinearity**: the standard planar alternating bilinear form `Polygon.coordAreaForm` over any commutative ring, the homogeneous $3 \times 3$ column determinant `Polygon.homogTriangleDet` with its explicit polynomial expansion, trilinear scaling, cyclic symmetry, ring-homomorphism functoriality, and affine $z = 1$ specialization, the field-valued oriented triangle and polygon areas `Polygon.orientedTriangleArea` and `Polygon.orientedArea` with arbitrary-basepoint fan decomposition, and planar collinearity `Polygon.IsPlanarCollinear` with its vanishing-determinant characterization and vanishing oriented-area corollary.
- **Euclidean--complex isometric bridge and triangle Lebesgue area**: the canonical measure-preserving linear isometry equivalence `EuclideanGeometry.planeToComplexL2` between `EuclideanSpace ℝ (Fin 2)` and `ℂ`, compatibility between `Polygon.orientedArea`, `Polygon.signedArea stdPlaneOrientation`, and complex shoelace / contour signed area, and Lebesgue area and frontier-nullity identities for `Affine.Triangle ℝ (EuclideanSpace ℝ (Fin 2))`.
- **Jordan enclosed region and Lebesgue area of simple planar polygons**: the open and closed Jordan enclosed regions `Polygon.openEnclosedRegion` and `Polygon.enclosedRegion` of a planar polygon in `EuclideanSpace ℝ (Fin 2)`, topological closure/interior/frontier relations (and equality with `Polygon.hull ℝ` for strictly positively convex polygons), boundary Lebesgue nullity, equality `volume.real poly.enclosedRegion = |poly.signedArea stdPlaneOrientation| > 0` for arbitrary simple polygons via Green's theorem and the Jordan index theorem, and concrete convex and non-convex reflex witnesses.

**Main declarations**

- `Polygon.coordAreaForm`, `Polygon.shoelace_coordAreaForm_eq_sum`, `Polygon.shoelace_coordAreaForm_map_ringHom`, `Polygon.homogTriangleDet`, `Polygon.homogTriangleDet_eq_poly`, `Polygon.homogTriangleDet_smul`, `Polygon.homogTriangleDet_cycle`, `Polygon.homogTriangleDet_eq_zero_of_linear_relation`, `Polygon.homogTriangleDet_affine_eq_shoelace`.
- `Polygon.orientedTriangleArea`, `Polygon.orientedArea`, `Polygon.shoelace_coordAreaForm_eq_sum_fan`, `Polygon.orientedArea_eq_sum_fan`, `Polygon.IsPlanarCollinear`, `Polygon.isPlanarCollinear_iff_homogTriangleDet_eq_zero`, `Polygon.shoelace_coordAreaForm_eq_zero_of_isPlanarCollinear`, `Polygon.orientedArea_eq_zero_of_isPlanarCollinear`.
- `EuclideanGeometry.planeToComplexL2`, `EuclideanGeometry.measurePreserving_planeToComplexL2`, `Polygon.orientedArea_map_ofLp_eq_signedArea`, `Affine.Triangle.volume_frontier_convexHull_eq_zero`, `Affine.Triangle.measureReal_convexHull_eq_abs_signedArea`, `Affine.Triangle.measureReal_interior_convexHull_eq_abs_signedArea`, `Affine.Triangle.nonempty_interior_convexHull`.
- `Polygon.openEnclosedRegion`, `Polygon.enclosedRegion`, `Polygon.IsSimple.closure_openEnclosedRegion`, `Polygon.IsSimple.interior_enclosedRegion`, `Polygon.IsStrictlyPosConvex.enclosedRegion_eq_hull`, `Polygon.volume_boundary_eq_zero`, `Polygon.measureReal_enclosedRegion_eq_open`, `Polygon.IsSimple.measureReal_enclosedRegion_eq_abs_signedArea`, `Polygon.IsSimple.measureReal_enclosedRegion_pos`, `Polygon.IsSimple.measureReal_enclosedRegion_eq_signedArea_of_isPositivelyOriented`.
- `Polygon.measureReal_enclosedRegion_unitSquarePolygon`, `Polygon.isPositivelyOriented_map_planeToComplexL2_dartPolygon`, `Polygon.measureReal_enclosedRegion_dartPolygon`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*


### Pick's Theorem for Strictly Positively Convex Lattice Polygons

`PaperLib.Geometry.Polygon.Pick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Pick.lean) · 35 public theorems · 6 definitions · 1,481 lines

This module establishes Pick's area formula for strictly positively convex lattice polygons in `EuclideanSpace ℝ (Fin 2)` on top of `PaperLib.Geometry.Polygon.Convex` and the integral lattice embedding `AlgebraicGeometry.intToEuclidean`:

1. **Planar lattice-point counting and integer determinants**: `Polygon.latticePoints`, `Polygon.IsLatticePolygon`, and `Polygon.intDet2`, with finiteness on bounded subsets and compatibility with `EuclideanGeometry.stdPlaneOrientation.areaForm`.
2. **Lattice points on a closed lattice segment**: `Polygon.ncard_latticePoints_segment` proves that the segment joining `intToEuclidean 2 a` to `intToEuclidean 2 b` contains exactly `Int.gcd (b 0 - a 0) (b 1 - a 1) + 1` lattice points.
3. **Elementary lattice triangles and Pick's theorem for triangles**: `Polygon.natAbs_intDet2_eq_one_of_latticePoints_latticeTriangle` shows that a nondegenerate lattice triangle containing no lattice points other than its vertices is unimodular (`(intDet2 (b - a) (c - a)).natAbs = 1`), and `Polygon.pick_latticeTriangle` proves Pick's integer identity for every nondegenerate lattice triangle by strong induction via boundary and interior barycentric subdivision.
4. **Pick's theorem for strictly positively convex lattice polygons**: ear-peeling induction on `m` (`n = m + 3`) using `Polygon.IsStrictlyPosConvex.fanTriangle`, `Polygon.IsStrictlyPosConvex.measureReal_hull_eq_signedArea`, and `Polygon.IsStrictlyPosConvex.frontier_hull_eq_boundary` proves `Polygon.IsStrictlyPosConvex.pick_theorem_int`, `Polygon.IsStrictlyPosConvex.pick_theorem`, and the interior-plus-boundary form `Polygon.IsStrictlyPosConvex.pick_theorem_interior`.
5. **Positive and sharpness witnesses**: `Polygon.unitSquarePolygon` satisfies Pick's theorem with area `1` and `4` boundary lattice points, whereas `Polygon.halfUnitSquarePolygon` is strictly positively convex, non-lattice, and violates Pick's formula (`4⁻¹ ≠ 1 - 1 / 2 - 1`).

**Main declarations**

- `Polygon.latticePoints`, `Polygon.finite_latticePoints_of_isBounded`, `Polygon.latticePoints_subset_latticePoints`, `Polygon.IsLatticePolygon`, `Polygon.intDet2`, `Polygon.intDet2_cast_eq_stdPlaneOrientation_areaForm`.
- `Polygon.ncard_latticePoints_segment`.
- `Polygon.latticeTriangle`, `Polygon.natAbs_intDet2_eq_one_of_latticePoints_latticeTriangle`, `Polygon.pick_latticeTriangle`.
- `Polygon.IsStrictlyPosConvex.pick_theorem_int`, `Polygon.IsStrictlyPosConvex.pick_theorem`, `Polygon.IsStrictlyPosConvex.pick_theorem_interior`.
- `Polygon.isLatticePolygon_unitSquarePolygon`, `Polygon.measureReal_hull_unitSquarePolygon`, `Polygon.ncard_latticePoints_hull_unitSquarePolygon`, `Polygon.ncard_latticePoints_frontier_unitSquarePolygon`, `Polygon.halfUnitSquarePolygon`, `Polygon.isStrictlyPosConvex_halfUnitSquarePolygon`, `Polygon.not_isLatticePolygon_halfUnitSquarePolygon`, `Polygon.measureReal_hull_halfUnitSquarePolygon`, `Polygon.ncard_latticePoints_hull_halfUnitSquarePolygon`, `Polygon.ncard_latticePoints_frontier_halfUnitSquarePolygon`, `Polygon.halfUnitSquarePolygon_fails_pick`.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Grünbaum & Shephard 1993](https://doi.org/10.1080/00029890.1993.11990380), *Pick's Theorem*


### Midpoint Polygons, Varignon--Euler Identities, and Bretschneider--Brahmagupta Formulas

`PaperLib.Geometry.Polygon.Quadrilateral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Quadrilateral.lean) · 58 public theorems · 2 definitions · 839 lines

Midpoint polygons in affine torsors where `2` is invertible, metric perimeter contraction, Varignon's parallelogram theorem, Euler's quadrilateral law, and the planar Bretschneider, Brahmagupta, and Heron area formulas:

- **Midpoint polygons and perimeter contraction**: `Polygon.midpointPolygon` over `[Ring R] [Invertible (2 : R)]`, edge-displacement averaging `Polygon.edgeVec_midpointPolygon_eq_add`, hull inclusion `Polygon.hull_midpointPolygon_subset_hull`, and seminormed contraction `Polygon.perimeter_midpointPolygon_le` (plus iterated contraction).
- **Varignon's parallelogram theorem and Euler's quadrilateral law**: opposite-edge equality, bimedian concurrency, diagonal-sum perimeter (`IsEquilateral` iff equidiagonal), shoelace/area halving, and `∑ i, ℓ_i ^ 2 = d₀₂ ^ 2 + d₁₃ ^ 2 + 4 * dist (mid p₀ p₂) (mid p₁ p₃) ^ 2`.
- **Bretschneider, Brahmagupta, and Heron formulas**: `Polygon.semiperimeter`, unconditional vector and oriented-angle Bretschneider identities, Brahmagupta--Fibonacci defect identity and universal upper bound `A ^ 2 ≤ ∏ i, (s - ℓ_i)`, Brahmagupta's cyclic case (with planar witnesses `planarRectangleOneTwo` vs `planarRhombus`), and Heron's `3`-gon formula.

**Main declarations**

- `Polygon.midpointPolygon`, `Polygon.edgeVec_midpointPolygon`, `Polygon.edgeVec_midpointPolygon_eq_add`, `Polygon.hull_midpointPolygon_subset_hull`, `Polygon.edgeLength_midpointPolygon`, `Polygon.perimeter_midpointPolygon_le`, `Polygon.perimeter_iterate_midpointPolygon_le`.
- `Polygon.midpointPolygon_four_opposite_edges_eq`, `Polygon.midpoint_midpointPolygon_four_eq`, `Polygon.perimeter_midpointPolygon_four`, `Polygon.isEquilateral_midpointPolygon_four_iff`, `Polygon.two_smul_shoelace_midpointPolygon_four`, `Polygon.shoelace_midpointPolygon_four`, `Polygon.two_mul_signedArea_midpointPolygon_four`, `Polygon.signedArea_midpointPolygon_four`.
- `Polygon.sum_edgeLength_sq_four_eq_diag_sq_add_four_mul_dist_midpoint_sq`, `Polygon.diag_sq_le_sum_edgeLength_sq_four`, `Polygon.sum_edgeLength_sq_four_eq_diag_sq_iff`.
- `Polygon.semiperimeter`, `Polygon.edgeLength_le_semiperimeter`, `Orientation.areaForm_eq_norm_mul_norm_mul_sin_oangle`, `Polygon.sixteen_mul_signedArea_four_sq`, `Polygon.signedArea_four_sq_le_prod_semiperimeter_sub`, `Polygon.signedArea_four_sq_eq_prod_semiperimeter_sub_iff`, `Polygon.signedArea_four_sq_eq_bretschneider_oangle`, `Polygon.signedArea_four_sq_eq_bretschneider`, `Polygon.signedArea_four_sq_eq_brahmagupta`, `Polygon.signedArea_three_sq_eq_heron`, `Affine.Triangle.volume_sq_eq_heron`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [Schoenberg 1950](https://doi.org/10.1080/00029890.1950.11999555), *The Finite Fourier Series and Elementary Geometry*; [Berlekamp, Gilbert & Sinden 1965](https://doi.org/10.1080/00029890.1965.11970512), *A Polygon Problem*


### Regular Planar Polygons: Definitions, Metric Invariants, Area, and Simplicity

`PaperLib.Geometry.Polygon.Regular.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Regular/Basic.lean) · 44 public theorems · 5 definitions · 633 lines

Regular planar polygons (`Polygon.regularOfBasis`, `Polygon.regular`), intrinsic rotation predicates (`Polygon.IsPosRegular`, `Polygon.IsRegular`), exact edge-length, perimeter, signed-area, and isoperimetric-equality identities, strict positive convexity, simplicity, and convex-hull Hausdorff and Lebesgue area for nondegenerate regular `n`-gons.

**Main declarations**

- `Polygon.regularOfBasis`, `Polygon.regular`, `Polygon.IsPosRegular`, `Polygon.IsRegular`, `Polygon.isPosRegular_iff_exists_regularOfBasis`, `Polygon.isRegular_iff_exists_regularOfBasis`, `Polygon.isPosRegular_iff_exists_regular`, `Polygon.isRegular_iff_exists_regular`.
- `Polygon.dist_regularOfBasis_center`, `Polygon.isCospherical_regularOfBasis`, `Polygon.edgeLength_regularOfBasis`, `Polygon.isEquilateral_regularOfBasis`, `Polygon.perimeter_regularOfBasis`, `Polygon.signedArea_regularOfBasis`, `Polygon.signedArea_regularOfBasis_eq_sin_mul_cos`, `Polygon.signedArea_regularOfBasis_pos`, `Polygon.perimeter_regularOfBasis_sq`, `Polygon.areaForm_edgeVec_regularOfBasis_pos`, `Polygon.isStrictlyPosConvex_regularOfBasis`, `Polygon.isSimple_regularOfBasis`, `Polygon.euclideanHausdorffMeasure_real_hull_regularOfBasis`.
- `Polygon.dist_regular_center`, `Polygon.isCospherical_regular`, `Polygon.edgeLength_regular`, `Polygon.isEquilateral_regular`, `Polygon.perimeter_regular`, `Polygon.signedArea_regular`, `Polygon.perimeter_regular_sq`, `Polygon.isStrictlyPosConvex_regular`, `Polygon.isSimple_regular`, `Polygon.measureReal_hull_regular`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Osserman 1978](https://doi.org/10.1090/s0002-9904-1978-14553-4), *The isoperimetric inequality*


### Inradius-Parameterized Regular Polygons and Miller--Dorff--Hall Derivative Identities

`PaperLib.Geometry.Polygon.Regular.Inradius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Regular/Inradius.lean) · 80 public theorems · 3 definitions · 873 lines

Flags: 3 formalization caveats

Regular planar `n`-gons parameterized by inradius (apothem) `r`, shape constant `Polygon.regularShapeConst n = n * tan (π / n)`, apothem distance and tangent edge-support bounds, metric/perimeter/signed-area/hull-volume formulas, Miller's (1978) derivative theorem (`dA/dr = P`) and difference-quotient limits, Dorff--Hall's (2003) homogeneous scaling ratio and planar disk derivative, Archimedes' circumscribed exhaustion limits, and concrete `n = 3, 4, 6` evaluations including the axis-aligned square `[-r, r]²`.

**Main declarations**

- `Polygon.regularShapeConst`, `Polygon.regularShapeConst_three`, `Polygon.regularShapeConst_four`, `Polygon.regularShapeConst_six`, `Polygon.pi_lt_regularShapeConst`, `Polygon.regularShapeConst_pos`, `Polygon.strictAntiOn_regularShapeConst`, `Polygon.tendsto_regularShapeConst`.
- `Polygon.regularOfInradiusBasis`, `Polygon.regularOfInradius`, `Polygon.dist_center_midpoint_regularOfInradiusBasis`, `Polygon.le_dist_center_of_mem_affineSegment_regularOfInradiusBasis`, `Polygon.le_dist_center_of_mem_segment_regularOfInradiusBasis`, `Polygon.edgeLength_regularOfInradiusBasis`, `Polygon.perimeter_regularOfInradiusBasis`, `Polygon.signedArea_regularOfInradiusBasis`, `Polygon.measureReal_hull_regularOfInradius`, `Polygon.euclideanHausdorffMeasure_real_hull_regularOfInradiusBasis`, `Polygon.signedArea_regularOfInradius_eq_half_mul_inradius_mul_perimeter`, `Polygon.signedArea_div_perimeter_regularOfInradius` (plus `Basis` and `regularOfInradius` forms).
- `Polygon.hasDerivAt_signedArea_regularOfInradiusBasis`, `Polygon.hasDerivAt_signedArea_regularOfInradius`, `Polygon.hasDerivAt_measureReal_hull_regularOfInradius`, `Polygon.tendsto_signedArea_sub_div_regularOfInradius`, `Polygon.tendsto_measureReal_hull_sub_div_regularOfInradius`.
- `Polygon.hasDerivAt_mul_pow`, `Polygon.deriv_mul_pow`, `Polygon.mul_pow_div_deriv_mul_pow`, `Polygon.mul_pow_div_deriv`, `Polygon.measureReal_closedBall_fin_two`, `Polygon.hasDerivAt_measureReal_closedBall_fin_two`, `Polygon.deriv_measureReal_closedBall_fin_two`, `Polygon.tendsto_measureReal_closedBall_sub_div_fin_two`.
- `Polygon.tendsto_perimeter_regularOfInradiusBasis`, `Polygon.tendsto_signedArea_regularOfInradiusBasis`, `Polygon.tendsto_perimeter_regularOfInradius`, `Polygon.tendsto_signedArea_regularOfInradius`, `Polygon.tendsto_measureReal_hull_regularOfInradius`, `Polygon.strictAntiOn_perimeter_regularOfInradius`, `Polygon.strictAntiOn_signedArea_regularOfInradius`.
- `Polygon.regularOfInradius_three_witness`, `Polygon.regularOfInradius_four_axisAligned`, `Polygon.hull_regularOfInradius_four_axisAligned`, `Polygon.regularOfInradius_six_witness`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Archimedes' Exhaustion Limits and Discrete Polygonal Isoperimetric Inequalities

`PaperLib.Geometry.Polygon.Regular.Isoperimetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Regular/Isoperimetric.lean) · 21 public theorems · 3 definitions · 736 lines

Archimedes' perimeter and area exhaustion limits with strict monotonicity in the number of sides, finite Fourier analysis and the discrete Wirtinger quadratic inequality, and sharp polygonal isoperimetric inequalities with regularity equality characterizations for equilateral `n`-gons, triangles, and quadrilaterals, plus concrete non-vacuity and separation witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Polygon.tendsto_perimeter_regularOfBasis`, `Polygon.tendsto_signedArea_regularOfBasis`, `Polygon.strictMonoOn_perimeter_regularOfBasis`, `Polygon.strictMonoOn_signedArea_regularOfBasis`, `Polygon.tendsto_perimeter_regular`, `Polygon.tendsto_signedArea_regular`, `Polygon.strictMonoOn_perimeter_regular`, `Polygon.strictMonoOn_signedArea_regular`.
- `Polygon.four_mul_tan_mul_signedArea_le_sum_edgeLength_sq`, `Polygon.four_mul_tan_mul_abs_signedArea_le_sum_edgeLength_sq`, `Polygon.four_mul_tan_mul_signedArea_eq_sum_edgeLength_sq_iff`, `Polygon.four_mul_tan_mul_abs_signedArea_eq_sum_edgeLength_sq_iff`, `Polygon.four_mul_natCast_mul_tan_mul_abs_signedArea_le_perimeter_sq_of_isEquilateral`, `Polygon.four_mul_natCast_mul_tan_mul_abs_signedArea_eq_perimeter_sq_iff_of_isEquilateral`, `Polygon.twelve_mul_sqrt_three_mul_abs_signedArea_three_le_perimeter_sq`, `Polygon.twelve_mul_sqrt_three_mul_abs_signedArea_three_eq_perimeter_sq_iff`, `Polygon.sixteen_mul_abs_signedArea_four_le_perimeter_sq`, `Polygon.sixteen_mul_abs_signedArea_four_eq_perimeter_sq_iff`.
- `Polygon.isSimple_and_isPosRegular_regular_four_unit`, `Polygon.isRegular_and_not_isPosRegular_reverse_regular_four_unit`, `Polygon.not_isRegular_planarRhombus`.

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Groemer 1996](https://doi.org/10.1017/cbo9780511530005), *Geometric Applications of Fourier Series and Spherical Harmonics*; [Schoenberg 1950](https://doi.org/10.1080/00029890.1950.11999555), *The Finite Fourier Series and Elementary Geometry*; [Osserman 1978](https://doi.org/10.1090/s0002-9904-1978-14553-4), *The isoperimetric inequality*


### Reinhardt--Datta Perimeter-Diameter Inequality for Convex Polygons

`PaperLib.Geometry.Polygon.ReinhardtPerimeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/ReinhardtPerimeter.lean) · 14 public theorems · 1 definitions · 1,340 lines

Cauchy's width-projection integral formula for polygonal perimeters, global extremality of local linear extrema on positively convex polygons, the sharp Reinhardt (1922) / Datta (1997) perimeter-diameter bound `poly.perimeter ≤ 2 * n * D * sin (π / (2 * n))` (for both weakly and strictly positively convex `n`-gons in any two-dimensional Euclidean affine space and on `ℂ`), and exact sharpness on regular odd `n`-gons alongside strict inequality on regular even `n`-gons.

**Main declarations**

- `OrthonormalBasis.integral_abs_inner_circle`, `Polygon.four_mul_perimeter_eq_integral_abs_inner`: Cauchy single-vector and polygonal perimeter integral formulas over the unit circle in an orthonormal basis.
- `Polygon.IsWeaklyPosConvex.le_of_localMin_at`: local minima of real linear functionals at strictly left-turning vertices of weakly positively convex polygons are global minima.
- `Polygon.IsWeaklyPosConvex.perimeter_le_two_mul_natCast_mul_diam_mul_sin`, `Polygon.IsStrictlyPosConvex.perimeter_le_two_mul_natCast_mul_diam_mul_sin`, `Polygon.IsStrictlyPosConvex.perimeter_le_two_mul_natCast_mul_diam_vertexSet_mul_sin`, `Polygon.IsStrictlyPosConvex.perimeter_le_two_mul_natCast_mul_diam_mul_sin_complex`: Reinhardt--Datta sharp perimeter-diameter inequalities.
- `Polygon.diam_regularOfBasis_of_odd`, `Polygon.perimeter_regularOfBasis_eq_of_odd`, `Polygon.diam_regular_of_odd`, `Polygon.perimeter_regular_eq_of_odd`, `Polygon.reinhardt_sharpness_regular_three`, `Polygon.reinhardt_sharpness_regular_five`, `Polygon.reinhardt_strict_lt_regular_four`: exact sharpness for odd regular `n`-gons (`n = 3`, `n = 5`, and general odd `n ≥ 3`) and strict suboptimality for the unit square (`n = 4`).

**Sources**: [Fejes Tóth 1972](https://doi.org/10.1007/978-3-642-65234-9), *Lagerungen in der Ebene, auf der Kugel und im Raum*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Reinhardt 1922](https://openalex.org/W2773251010), *Extremale Polygone gegebenen Durchmessers*; [Datta 1997](https://doi.org/10.1023/a:1004997002327), *A Discrete Isoperimetric Problem*; [Mossinghoff 2006](https://doi.org/10.1007/s00454-006-1238-y), *Isodiametric Problems for Polygons*


### Right-Angled Planar Polygonal Domains

`PaperLib.Geometry.Polygon.RightAngled` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/RightAngled.lean) · 82 public theorems · 21 definitions · 1,202 lines

Intrinsic geometry of planar right-angled polygonal domains `D : Set (EuclideanSpace ℝ (Fin 2))` via pure-predicate (`Prop`) local Euclidean isometric boundary charts (zero surrogate chart structures): standard model sectors and truncated corner rays, local flat and convex/reflex right-angled corner charts with local closure/exterior/regular-open/frontier/nullity and mutual exclusion theorems, the choice-free unbounded exterior component, global regular-openness, frontier nullity, and outer convex corner existence for bounded right-angled polygonal domains, exterior connectedness of pairs of compact convex obstacles, Krein--Milman corner separation for distinct convex right-angled polygons, and concrete positive and negative planar witnesses.

**Main declarations**

- **Standard Model Sectors and Corner Rays**:
- `Polygon.firstQuadrant`, `Polygon.upperHalfPlane`, `Polygon.reflexQuadrant`, `Polygon.cornerRayPlus`, `Polygon.cornerRayMinus`
- `Polygon.closure_upperHalfPlane`, `Polygon.closure_firstQuadrant`, `Polygon.closure_reflexQuadrant`, `Polygon.interior_closure_upperHalfPlane`, `Polygon.interior_closure_firstQuadrant`, `Polygon.interior_closure_reflexQuadrant`, `Polygon.frontier_upperHalfPlane`, `Polygon.frontier_firstQuadrant`, `Polygon.frontier_reflexQuadrant`, `Polygon.frontier_firstQuadrant_inter_ball`
- **Local Euclidean Isometric Boundary Charts**:
- `Polygon.IsFlatBoundaryAt`, `Polygon.IsConvexRightCornerAt`, `Polygon.IsReflexRightCornerAt`, `Polygon.IsRightAngledCornerAt`, `Polygon.HasFlatBoundaryAt`, `Polygon.HasRightAngledCornerAt`
- `Polygon.IsFlatBoundaryAt.mem_closure_iff`, `Polygon.IsFlatBoundaryAt.mem_compl_closure_iff`, `Polygon.IsFlatBoundaryAt.mem_interior_closure_iff`, `Polygon.IsFlatBoundaryAt.mem_frontier_iff`, `Polygon.IsFlatBoundaryAt.frontier_inter_ball`, `Polygon.IsFlatBoundaryAt.volume_frontier_inter_ball` (and the corresponding `IsConvexRightCornerAt.*` and `IsReflexRightCornerAt.*` APIs)
- `Polygon.not_isReflexRightCornerAt_of_convex`, `Polygon.isConvexRightCornerAt_of_convex`, `Polygon.not_isFlatBoundaryAt_and_isConvexRightCornerAt`, `Polygon.not_isFlatBoundaryAt_and_isReflexRightCornerAt`, `Polygon.not_isConvexRightCornerAt_and_isReflexRightCornerAt`, `Polygon.not_hasFlatBoundaryAt_and_hasRightAngledCornerAt`
- **Unbounded Exterior and Bounded Right-Angled Polygonal Domains**:
- `Polygon.unboundedExterior`, `Polygon.unboundedExterior_subset_compl_closure`, `Polygon.isOpen_unboundedExterior`, `Polygon.exists_ball_compl_subset_unboundedExterior`, `Polygon.isConnected_unboundedExterior`, `Polygon.unboundedExterior_eq_compl_closure_of_isConnected`
- `Polygon.IsBoundedRightAngledPolygon`, `Polygon.IsBoundedRightAngledPolygon.isCompact_closure`, `Polygon.IsBoundedRightAngledPolygon.interior_closure_eq`, `Polygon.IsBoundedRightAngledPolygon.measure_frontier_eq_zero`, `Polygon.IsBoundedRightAngledPolygon.exists_corner_mem_frontier_unboundedExterior`, `Polygon.IsBoundedRightAngledPolygon.exists_corner`
- **Convex Exterior Connectedness and Corner Separation**:
- `Polygon.isConnected_compl_union_of_isCompact_convex`, `Polygon.isConnected_compl_closure_of_isBounded_convex`, `Polygon.unboundedExterior_eq_compl_closure_of_isBounded_convex`, `Polygon.isConnected_compl_closure_union_of_isBounded_convex`, `Polygon.exists_corner_not_mem_closure_of_ne`
- **Concrete Positive and Negative Planar Witnesses**:
- `Polygon.unitOpenSquare`, `Polygon.convex_unitOpenSquare`, `Polygon.isBoundedRightAngledPolygon_unitOpenSquare`
- `Polygon.lShapedOpenPolygon`, `Polygon.isReflexRightCornerAt_lShapedOpenPolygon`, `Polygon.not_convex_lShapedOpenPolygon`, `Polygon.isBoundedRightAngledPolygon_lShapedOpenPolygon`
- `Polygon.not_isBoundedRightAngledPolygon_unitBall`

**Sources**: [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Bilinear Shoelace Sums and Oriented Planar Area of Polygons

`PaperLib.Geometry.Polygon.SignedArea` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/SignedArea.lean) · 100 public theorems · 6 definitions · 901 lines

Characteristic-free alternating bilinear shoelace sums for polygons in affine torsors over commutative rings, together with oriented planar signed area in two-dimensional real inner product spaces and `EuclideanSpace ℝ (Fin 2)`:

- **Alternating bilinear shoelace sums** (`Polygon.shoelaceAt`, `Polygon.shoelace`): for a commutative ring $R$, $R$-modules $V, M$, a $V$-torsor $P$, and $\omega : V \to_R V \to_R M$, `poly.shoelaceAt ω p₀` is independent of $p_0$ whenever $\forall v,\, \omega(v, v) = 0$ without assuming $2$ is invertible in $R$ (`Polygon.shoelaceAt_eq_shoelaceAt`), yielding `poly.shoelace ω` with its cyclic/reversal symmetries, vertex-insertion and edge-subdivision laws, closed forms for $n \le 4$, fan triangulation sums, and affine intertwining transport.
- **Oriented planar signed area** (`Polygon.signedArea`, `Orientation.areaForm_comp_linearMap`): pulling back `o.areaForm` along $L : E \to_{\mathbb{R}} E$ scales by $\det L$, so mapping a polygon by $f : P \to^{\mathrm{a}}_{\mathbb{R}} P$ scales signed area by $\det f_{\mathrm{lin}}$, translations preserve signed area, homotheties scale by $r^2$, and affine isometries preserve `|poly.signedArea o|`.
- **Coordinate Gauss--Green formulas, triangle volume, and witnesses** (`EuclideanGeometry.stdPlaneOrientation`, `Affine.Triangle.abs_signedArea_toPolygon_eq_volume`, `Polygon.unitSquarePolygon`, `Polygon.bowtiePolygon`): determinant and trapezoid shoelace sums on `EuclideanSpace ℝ (Fin 2)`, compatibility `|t.toPolygon.signedArea o| = t.volume`, and unit-square ($\pm 1$) and figure-eight ($0$) witnesses.

**Main declarations**

- `Polygon.shoelaceAt`, `Polygon.shoelace`, `Polygon.shoelaceAt_eq_shoelaceAt`, `Polygon.shoelace_eq_shoelaceAt`, `Polygon.shoelace_eq_sum_vertex`, `Polygon.shoelace_eq_sum_vertex_filter`, `Polygon.shoelace_eq_sum_vsub_edge`, `Polygon.shoelaceAt_of_le_two`, `Polygon.shoelace_of_le_two`, `Polygon.shoelace_rotate`, `Polygon.shoelace_reverse`, `Polygon.shoelace_insertVertex`, `Polygon.shoelace_insertVertex_edgePath`, `Polygon.shoelace_three`, `Polygon.shoelace_four_eq_diag`, `Polygon.shoelace_four_eq_adj`, `Polygon.shoelace_eq_sum_fan_three`, `Polygon.shoelace_map_affineMap`, `Polygon.shoelace_map_vadd`, `Polygon.shoelace_map_homothety`.
- `Orientation.areaForm_comp_linearMap`, `Orientation.abs_areaForm_comp_linearIsometry`, `Orientation.abs_areaForm_comp_linearIsometryEquiv`, `Orientation.abs_areaForm_eq_norm_mul_norm_mul_sin_angle`, `Orientation.areaForm_ne_zero_iff_linearIndependent`, `Orientation.areaForm_ne_zero_iff_affineIndependent`.
- `Polygon.signedArea`, `Polygon.signedArea_rotate`, `Polygon.signedArea_reverse`, `Polygon.signedArea_neg_orientation`, `Polygon.signedArea_insertVertex`, `Polygon.signedArea_insertVertex_edgePath`, `Polygon.signedArea_map_affineMap`, `Polygon.signedArea_map_vadd`, `Polygon.signedArea_map_homothety`, `Polygon.abs_signedArea_map_affineIsometry`, `Polygon.abs_signedArea_map_affineIsometryEquiv`.
- `EuclideanGeometry.stdPlaneOrientation`, `EuclideanGeometry.stdPlaneOrientation_areaForm_apply`, `Polygon.signedArea_stdPlaneOrientation_eq_sum_det`, `Polygon.signedArea_stdPlaneOrientation_eq_trapezoid`, `Polygon.signedArea_stdPlaneOrientation_eq_sum_neg_y_dx`, `Affine.Triangle.abs_signedArea_toPolygon_eq_volume`, `Affine.Triangle.signedArea_toPolygon_ne_zero`, `Polygon.volume_toTriangle_eq_abs_signedArea`, `Polygon.signedArea_three_ne_zero_iff_hasNondegenerateVertices`, `Polygon.unitSquarePolygon`, `Polygon.signedArea_unitSquarePolygon`, `Polygon.signedArea_reverse_unitSquarePolygon`, `Polygon.bowtiePolygon`, `Polygon.hasNondegenerateVertices_bowtiePolygon`, `Polygon.hasNondegenerateEdges_bowtiePolygon`, `Polygon.signedArea_bowtiePolygon`.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*


### Pick's Theorem for General Simple Lattice Polygons

`PaperLib.Geometry.Polygon.SimplePick` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/SimplePick.lean) · 21 public theorems · 7 definitions · 875 lines

This module proves Pick's area theorem for arbitrary (not necessarily convex) simple lattice polygons in `EuclideanSpace ℝ (Fin 2)` (and `ℂ`) under standard Lean axioms, bridging `PaperLib.Geometry.Polygon.Pick`, `PaperLib.Geometry.Polygon.LatticeTriangle`, `PaperLib.Geometry.Polygon.OrientedArea`, and `PaperLib.Geometry.Polygon.Triangulation`:

1. **Boundedness and lattice-point decomposition**: `Polygon.isBounded_enclosedRegion` and `Polygon.ncard_latticePoints_enclosedRegion` decompose the total lattice-point count in `poly.enclosedRegion` into interior (`poly.openEnclosedRegion`) plus boundary (`poly.boundary ℝ`) lattice points.
2. **Pick's theorem for general simple lattice polygons**: strong induction on `n ≥ 3` along internal diagonals (`Polygon.IsPositivelyOriented.exists_internalDiagonal`) from the triangle base case `Polygon.pick_latticeTriangle_interior`, combined with orientation reversal via `Polygon.IsSimple.isPositivelyOriented_or_reverse`, yields `Polygon.pick_theorem_enclosedRegion_int_of_isPositivelyOriented`, `Polygon.IsSimple.pick_theorem_enclosedRegion_int`, `Polygon.IsSimple.pick_theorem_enclosedRegion`, `Polygon.IsSimple.pick_theorem_enclosedRegion_total`, and `Polygon.IsSimple.pick_theorem_closedRegion`.
3. **Non-convex positive and non-lattice sharpness witnesses**: `Polygon.latticeDartPolygon` (`(0, 0), (4, 0), (1, 1), (0, 4)`) is simple, lattice, and non-convex with area `4`, `I = 0`, `B = 10`; `Polygon.dartPolygon_fails_pick` shows the non-lattice simple dart fails Pick's formula (`1 ≠ 0 + 5 / 2 - 1`).

**Main declarations**

- `Polygon.isBounded_enclosedRegion`, `Polygon.ncard_latticePoints_enclosedRegion`.
- `Polygon.pick_theorem_enclosedRegion_int_of_isPositivelyOriented`, `Polygon.IsSimple.pick_theorem_enclosedRegion_int`, `Polygon.IsSimple.pick_theorem_enclosedRegion`, `Polygon.IsSimple.pick_theorem_enclosedRegion_total`, `Polygon.IsSimple.pick_theorem_closedRegion`.
- `Polygon.latticeDartPolygon`, `Polygon.latticeDartPolygon_def`, `Polygon.latticeDartPolygon_zero`, `Polygon.latticeDartPolygon_one`, `Polygon.latticeDartPolygon_two`, `Polygon.latticeDartPolygon_three`, `Polygon.isSimple_latticeDartPolygon`, `Polygon.isLatticePolygon_latticeDartPolygon`, `Polygon.not_isWeaklyPosConvex_latticeDartPolygon`, `Polygon.measureReal_enclosedRegion_latticeDartPolygon`, `Polygon.ncard_latticePoints_openEnclosedRegion_latticeDartPolygon`, `Polygon.ncard_latticePoints_boundary_latticeDartPolygon`.
- `Polygon.ncard_latticePoints_openEnclosedRegion_dartPolygon`, `Polygon.ncard_latticePoints_boundary_dartPolygon`, `Polygon.dartPolygon_fails_pick`.

**Sources**: [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*; [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [Grünbaum & Shephard 1993](https://doi.org/10.1080/00029890.1993.11990380), *Pick's Theorem*


### Polyhedral Subdivisions, Hyperplane Refinement, and Simple-Polygon Triangulation

`PaperLib.Geometry.Polygon.Triangulation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/Triangulation.lean) · 25 public theorems · 9 definitions · 1,227 lines

Finite polyhedral subdivisions in real normed spaces, transport along continuous linear equivalences, single-hyperplane and finite hyperplane-arrangement refinement, the closed Jordan region of a planar polygon, splitting decomposition along an internal diagonal, triangulation of every simple planar polygon, and concrete positive and negative witnesses.

**Main declarations**

- `Convex.IsPolyhedralSubdivision`, `isPolyhedralSubdivision_{def,iff}`, `IsPolyhedralSubdivision.{isFace_inter,filter_nonempty,image_continuousLinearEquiv}`, `IsPolyhedralSubdivision.{refineByHyperplane,refineByHyperplanes}`.
- `Polygon.closedRegion`, `closedRegion_{def,rotate,reverse}`, `mem_closedRegion_iff`, `{boundary,interiorRegion}_subset_closedRegion`, `closedRegion_eq_boundary_union_interiorRegion`, `{isClosed,isCompact}_closedRegion`.
- `Polygon.IsPositivelyOriented.{closedRegion_eq_convexHull_three,closedRegion_split}`, `Polygon.IsPositivelyOriented.closedRegion_split_inter`, `Polygon.IsSimple.exists_polyhedralSubdivision_closedRegion`, `Polygon.IsSimple.exists_biUnion_isPolytope_closedRegion`.
- `Polygon.exists_polyhedralSubdivision_{unitSquareComplex,dartComplex}`, `Convex.exists_refineByHyperplane_unitSquare`, `Convex.not_isPolyhedralSubdivision_overlapping_rectangles`.

**Sources**: [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*; [Ziegler 1995](https://doi.org/10.1007/978-1-4613-8431-1), *Lectures on Polytopes*; [Meisters 1975](https://doi.org/10.1080/00029890.1975.11993898), *Polygons Have Ears*


### Planar Vector Reconstruction and Convex Lattice Polygon Rearrangement

`PaperLib.Geometry.Polygon.VectorReconstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Polygon/VectorReconstruction.lean) · 58 public theorems · 5 definitions · 1,356 lines

Flags: 1 formalization caveat

Reconstruction of planar polygons from edge vectors sorted by polar angle in `EuclideanSpace ℝ (Fin 2)`, together with Maehara-type rearrangement and two-edge extension theorems for equilateral simple and convex polygons with vertices in an additive subgroup `L : AddSubgroup (EuclideanSpace ℝ (Fin 2))`.

**Main declarations**

- `Polygon.polarAngle`, `Polygon.polarAngle_eq_polarAngle_iff`, `Polygon.eq_norm_smul_cos_sin_polarAngle`, `Polygon.polarAngle_unique`, `Polygon.stdPlaneOrientation_areaForm_{pos,nonneg,neg,eq_zero}_iff_ccwAngle`, `Polygon.stdPlaneOrientation_areaForm_{pos,nonneg,neg,eq_zero}_iff_polarAngle`.
- `Polygon.ofEdgeVectors`, `Polygon.ofEdgeVectors_edgeVec`, `Polygon.ofEdgeVectors_mem_addSubgroup`, `Polygon.ofEdgeVectors_mem_submodule`, `Polygon.ofEdgeVectors_isEquilateral`, `Polygon.ofEdgeVectors_hasNondegenerateEdges`, `Polygon.sum_Iio_edgeVec`.
- `Polygon.ofEdgeVectors_isWeaklyPosConvex`, `Polygon.ofEdgeVectors_isSimple`, `Polygon.ofEdgeVectors_isStrictlyPosConvex`, `Polygon.exists_polygon_of_edgeVectors`, `Polygon.exists_polygon_of_edgeVectors_equilateral`, `Polygon.exists_polygon_of_edgeVectors_injective_polarAngle`, `Polygon.exists_polygon_of_edgeVectors_strictlyPosConvex`.
- `Polygon.not_isPlanarCollinear_iff_exists_areaForm_ne_zero_of_sum_eq_zero`, `Polygon.IsWeaklyPosConvex.isPositivelyOriented_and_signedArea_eq`, `Polygon.IsSimple.exists_ne_zero_areaForm`, `Polygon.IsStrictlyPosConvex.edgeVec_injective`, `Polygon.exists_equilateral_add_two_of_mem_addSubgroup`, `Polygon.exists_equilateral_add_two_mul_of_mem_addSubgroup`, `Polygon.maehara_convex_equilateral_iff_exists_vectors`, `Polygon.maehara_weaklyPosConvex_equilateral_iff_exists_vectors`.
- `Polygon.latticeTwoByOneVecs`, `Polygon.latticeTwoByOneVecs_witness`, `Polygon.collinearFourVecs`, `Polygon.collinearFourVecs_not_isSimple`.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*


