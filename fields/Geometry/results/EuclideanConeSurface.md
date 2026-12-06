# Euclidean Cone Surface

Area `PaperLib.Geometry.EuclideanConeSurface` of DeepMind's PaperLib: 26 modules, 621 public theorems, 215 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlexandrovGluing` | 19 | Cut-Locus Trees, Star-Unfolding Invariants, and Polyhedral Realization Invariance |
| `Basic` | 77 | Orientation-Preserving Euclidean Motions and Euclidean Cone Surfaces |
| `ConeSector` | 38 | Euclidean Cone Sectors, Apex Avoidance, and Geodesic Compactness |
| `ConeSectorConvexity` | 8 | Geodesic Convexity Angle Bounds on Euclidean Cone Sectors |
| `ConicalMetric` | 43 | Conformal Conical Metrics, Friedrichs Laplacians, and Green Kernels |
| `ConvexPolyhedral` | 54 | Intrinsic Convex Polyhedral Spheres, Extrinsic Polyhedra, Quasigeodesics, and Metric Doubles |
| `CosphericalSubgonQuasigeodesic` | 5 | Inscribed Regular Sub-Polygon Quasigeodesics on Doubly-Covered Unit-Circle Polygons |
| `DoubleChordQuasigeodesic` | 1 | Double-Chord Simple Closed Quasigeodesics on Planar Convex Polytope Doubles |
| `DoubleSectorChart` | 5 | Local Cone-Sector Charts on Metric Doubles of Planar Convex Bodies |
| `EllipticResidue` | 18 | Complex Torus Uniformization, Principal Divisors, and Doubly-Periodic Residues |
| `EquilateralAtlas` | 10 | Holomorphic Atlas and Riemann Surface Structure on `EquilateralSurface` |
| `EquilateralCell` | 24 | Equilateral Surface Realization and Cellular Topology of Combinatorial Maps |
| `EquilateralCharts` | 64 | Euclidean Regular-Polygon Geometry and Equilateral Edge/Spoke Charts |
| `EquilateralConeChart` | 40 | Holomorphic Vertex-Cone Disk Embeddings for Equilateral Surfaces |
| `EquilateralHolonomy` | 9 | Rotational Holonomy Bounds and 2-Colorability Characterizations for Equilateral Maps |
| `EquilateralMetric` | 29 | Canonical Equilateral Euclidean Cone Metric on a Combinatorial Map |
| `EquilateralOpen` | 7 | Open-Embedding Proofs for Equilateral Surface Coordinate Charts |
| `EquilateralOverlap` | 37 | Euclidean Motion Overlaps and Stratum Exclusions for Equilateral Charts |
| `EquilateralVertexChart` | 24 | Face-Center Disk Embeddings for Equilateral Surfaces |
| `FlatTorus` | 42 | Trivial Rotational Holonomy on Flat Tori and Ribbon-Graph Coverings |
| `HolonomyTheorem` | 12 | Cyclic Holonomy Principal Divisors, Angle Splitting, and the Holonomy Theorem |
| `PlanarDoubleCurvature` | 5 | Metric Geometry, Nonnegative Curvature, and Topology of Planar Convex Body Doubles |
| `PlanarDoubleSphere` | 5 | Convex Polyhedral Sphere Structure on the Metric Double of a Planar Convex Polytope |
| `PlanarPolytopePolygon` | 7 | Planar Convex Polytopes as Strictly Positively Convex Polygons and Local Sector Charts |
| `SlitPinching` | 22 | Slit-Glued Degenerating Conical Surfaces and Pinching Coordinates |
| `SpectralPillars` | 16 | Spectral and Potential-Theoretic Properties of Conical Riemann Surfaces |

### Cut-Locus Trees, Star-Unfolding Invariants, and Polyhedral Realization Invariance

`PaperLib.Geometry.EuclideanConeSurface.AlexandrovGluing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/AlexandrovGluing.lean) · 19 public theorems · 8 definitions · 754 lines

This module provides definitions and unconditional geometric theorems for intrinsic convex polyhedral spheres (`PolyhedralSurface.ConvexPolyhedralSphere`) and their realizations in $\mathbb{R}^3$, including cut-locus tree decompositions, Aronov--O'Rourke star-unfolding invariants, the $n = 3$ Gal'perin base case, concrete tetrahedron moduli witnesses, and realization invariance under standard Lean axioms.

**Main definitions**

- `PolyhedralSurface.CutLocusTreeStructure`: embedded finite geodesic-segment tree decomposition of `Metric.intrinsicCutLocus x`.
- `PolyhedralSurface.IsGenericStarBasepoint`: non-vertex basepoints joined to every vertex by a unique shortest geodesic segment.
- `PolyhedralSurface.StarUnfolding`, `PolyhedralSurface.StarUnfolding.sourceImg`, `PolyhedralSurface.StarUnfolding.vertexImg`, `PolyhedralSurface.StarUnfolding.sites`: Aronov--O'Rourke star-unfolding data and its source and vertex images.
- `PolyhedralSurface.orthogonalCornerTetrahedronBody`, `PolyhedralSurface.orthogonalCornerTetrahedronModuli`: concrete $3$-dimensional tetrahedron witness in `PolyhedronModuliSpace 4`.

**Main results**

- **Unconditional base cases, invariants, and sharpness (under standard Lean axioms)**:
- `PolyhedralSurface.isCongruentSet_convexHull_of_dist_eq`: finite point configurations in $\mathbb{R}^d$ with identical pairwise Euclidean distances span congruent convex hulls.
- `PolyhedralSurface.not_forall_coneAngle_eq_two_pi`: no `ConvexPolyhedralSphere` is flat everywhere ($\theta_p = 2\pi$ for all $p$).
- `PolyhedralSurface.StarUnfolding.injective_sourceImg`, `PolyhedralSurface.StarUnfolding.card_sites`, `PolyhedralSurface.StarUnfolding.image_openEnclosedRegion`, `PolyhedralSurface.StarUnfolding.exists_sourceImg_voronoiCell_and_dist_eq`, and `PolyhedralSurface.StarUnfolding.exists_reflex_vertex_of_five_le`: open-slit surjectivity, source-image cardinality, Voronoi distance attainment, and unavoidable reflex corners ($> \pi$) when `5 ≤ P.vertices.card`.
- `PolyhedralSurface.galperin_closed_geodesic_empty_interior_three`: unconditional $n = 3$ base case of Gal'perin's theorem.
- `PolyhedralSurface.coe_orthogonalCornerTetrahedronBody`, `PolyhedralSurface.mem_orthogonalCornerTetrahedronBody_iff`, `PolyhedralSurface.nonempty_interior_orthogonalCornerTetrahedronBody`, `PolyhedralSurface.isExtrinsicConvexPolyhedron_orthogonalCornerTetrahedronBody`, `PolyhedralSurface.extremePoints_orthogonalCornerTetrahedronBody`, `PolyhedralSurface.coe_orthogonalCornerTetrahedronModuli`, and `PolyhedralSurface.frontierArea_orthogonalCornerTetrahedronBody_pos`: tetrahedron witness with nonempty $3$-dimensional interior and strictly positive finite frontier area.
- `PolyhedralSurface.RealizesPolyhedralSphere.of_isometryEquiv` and `PolyhedralSurface.RealizesPolyhedralSphere.of_affineIsometryEquiv`: intrinsic isometry and extrinsic congruence invariance of realization.

**Literature-linked results**

- *theorem, close match* — Unconditional congruence-hull, discrete curvature non-flatness, and orthogonal-corner tetrahedron extrinsic realization results. (19 declarations; Alexandrov 2005)

**Sources**: [Alexandrov 2005](https://doi.org/10.1007/b137434), *Convex Polyhedra*; [Pogorelov 1973](https://doi.org/10.1090/mmono/035), *Extrinsic Geometry of Convex Surfaces*; [Aronov & O'Rourke 1992](https://doi.org/10.1007/bf02293047), *Nonoverlap of the star unfolding*


### Orientation-Preserving Euclidean Motions and Euclidean Cone Surfaces

`PaperLib.Geometry.EuclideanConeSurface.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/Basic.lean) · 77 public theorems · 19 definitions · 1,263 lines

This module develops orientation-preserving planar Euclidean motions $\mathrm{SE}(2) = \mathbb{C} \rtimes S^1$, cyclic rotation subgroups $C_n \le S^1$, and the foundational theory of Euclidean cone surfaces on Riemann surfaces together with their flat developing maps and rotational holonomy.

**Main declarations**

- `TauCeti.EuclideanMotion2D`, `TauCeti.EuclideanMotion2D.rotPart`, `TauCeti.EuclideanMotion2D.translation`, `TauCeti.EuclideanMotion2D.rotationAbout`, `TauCeti.EuclideanMotion2D.rotationAbout_mul_inv`, `TauCeti.EuclideanMotion2D.rotationAbout_mul_inv_ne_one`, `TauCeti.EuclideanMotion2D.commutator_eq_translation`, `TauCeti.EuclideanMotion2D.rotPart_commutator`, `TauCeti.EuclideanMotion2D.commutator_eq_one_iff_same_fixedPoint`, `TauCeti.EuclideanMotion2D.mem_smulGroupoid_euclideanMotion2D_contMDiff`, `TauCeti.EuclideanMotion2D.mem_smulGroupoid_euclideanMotion2D_analyticAt`
- `TauCeti.cyclicCircleSubgroup`, `TauCeti.mem_cyclicCircleSubgroup_iff`, `TauCeti.cyclicCircleSubgroup_one`, `TauCeti.circleExp_mem_cyclicCircleSubgroup`, `TauCeti.cyclicCircleSubgroup_le_iff`, `TauCeti.cyclicCircleSubgroup_strictMono_of_dvd`, `TauCeti.cyclicCircleSubgroup_lcm_le`
- `TauCeti.pullbackChart`, `TauCeti.EuclideanConeSurface`, `TauCeti.EuclideanConeSurface.curvature`, `TauCeti.EuclideanConeSurface.totalCurvature`, `TauCeti.EuclideanConeSurface.SmoothLocus`, `TauCeti.EuclideanConeSurface.pullbackFlatChart`, `TauCeti.EuclideanConeSurface.hasDerivAt_pullbackFlatChart_ambient`, `TauCeti.EuclideanConeSurface.developingMap`, `TauCeti.EuclideanConeSurface.affineHolonomyHom`, `TauCeti.EuclideanConeSurface.rotHolonomyHom`, `TauCeti.EuclideanConeSurface.rotHolonomyGroup`, `TauCeti.EuclideanConeSurface.rotHolonomyGroup_eq_of_path`, `TauCeti.EuclideanConeSurface.circleExp_curvature_mem_rotHolonomyGroup`, `TauCeti.EuclideanConeSurface.circleExp_neg_curvature_mem_rotHolonomyGroup`
- `TauCeti.emptyConeHomeomorph`, `TauCeti.flatMarkedComplexTorusConeSurface`, `TauCeti.flatMarkedComplexTorusConeSurface_coneSet`, `TauCeti.flatMarkedComplexTorusConeSurface_totalCurvature`, `TauCeti.flatMarkedComplexTorusConeSurface_rotHolonomyGroup`

**Literature-linked results**

- *theorem, close match* — Inclusion of cone-curvature rotations in the rotational holonomy group and flat torus benchmark computation with empty cone set and trivial holonomy. (5 declarations; Troyanov 1986)

**Sources**: [Troyanov 1986](https://doi.org/10.5169/seals-55079), *Les surfaces euclidiennes à singularités coniques*; [Selig 2005](https://doi.org/10.1007/b138859), *Geometric Fundamentals of Robotics*


### Euclidean Cone Sectors, Apex Avoidance, and Geodesic Compactness

`PaperLib.Geometry.EuclideanConeSurface.ConeSector` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/ConeSector.lean) · 38 public theorems · 7 definitions · 1,441 lines

This module establishes general metric and convex-geometric theorems for two-dimensional Euclidean cones `Metric.MetricCone (AddCircle θ)`, local cone-chart balls, sequential compactness of geodesic segments, cylindrical collar rims, and removable boundary local geodesic arcs:

1. **Geodesically convex subspaces (`Metric.IsGeodesicallyConvex`)**:
- Subtype shortest-path equivalence `isGeodesicSegment_subtype_iff`, preimage convexity equivalence `IsGeodesicallyConvex.isGeodesicallyConvex_preimage_subtype_iff`, and ambient-vs-intrinsic geodesic convex hull identity `IsGeodesicallyConvex.geodesicConvexHull_eq_image_subtype`.
2. **Radial convexity and positive-curvature cone apex avoidance**:
- `Metric.IsGeodesicSegment.rad_le_affine`: along any shortest geodesic segment in `Metric.MetricCone Y`, `(γ t).rad ≤ (1 - t) * x.rad + t * y.rad` for `t ∈ [0, 1]`.
- Geodesic convexity of open and closed apex balls (`Metric.isGeodesicallyConvex_closedBall_vertex`, `Metric.isGeodesicallyConvex_ball_vertex`).
- Positive-curvature apex avoidance (`MetricCone.vertex_notMem_geodesicSegment_Ioo_of_lt_two_pi`, `Metric.not_geodesicSegment_interior_through_coneApex`, `Metric.mem_geodesicExtremePoints_of_coneChart_lt_two_pi`, `Metric.IsGeodesicallyConvex.diff_coneApex_of_lt_two_pi`): when $0 < \theta < 2\pi$, no shortest geodesic segment between distinct points passes through the cone apex at $t \in (0, 1)$.
3. **Flat cone polar isometry, sector embeddings, and small-ball (`r / 3`) convexity transfer**:
- `Metric.metricConeTwoPiIsometryEquivPlane`: global polar isometric equivalence `Metric.MetricCone (AddCircle (2 * Real.pi)) ≃ᵢ EuclideanSpace ℝ (Fin 2)`.
- `Metric.isometry_coneSectorToAddCircle` and `Metric.isometry_coneSectorToPlane`: global isometries of `Metric.MetricCone (Icc a (a + Δ))` into `Metric.MetricCone (AddCircle θ)` and `EuclideanSpace ℝ (Fin 2)` when $0 \le \Delta \le \min(\theta / 2, \pi)$.
- Small-ball (`ρ ≤ r / 3`) shortest-path confinement, geodesic convexity of local cone-chart balls, and Euclidean `Convex ℝ` transfer in flat charts (`θ = 2π`).
4. **Arzelà--Ascoli sequential compactness of geodesic segments, collar rims, and boundary arcs**:
- `Metric.exists_subseq_isGeodesicSegment_of_tendsto` and `Metric.IsWeaklyGeodesicallyConvex.closure` on compact metric spaces.
- Geodesic convexity of cylindrical collar rims `Y × {0} ⊆ WithLp 2 (Y × Ici 0)` and half-spaces `{p : WithLp 2 (Y × ℝ) | p.snd ≤ 0}`.
- Subdivision counterexample (`Metric.exists_subdivision_hull_eq_not_subset`) and removable-arc exclusion (`Metric.disjoint_openArc_geodesicConvexHull_of_sdiff_convex`) for boundary local geodesic arcs.

**Main declarations**

- `Metric.isGeodesicSegment_subtype_iff`, `Metric.IsGeodesicallyConvex.geodesicConvexHull_eq_image_subtype`
- `Metric.IsGeodesicSegment.rad_le_affine`, `Metric.isGeodesicallyConvex_closedBall_vertex`, `Metric.isGeodesicallyConvex_ball_vertex`
- `Metric.MetricCone.vertex_notMem_geodesicSegment_Ioo_of_lt_two_pi`, `Metric.not_geodesicSegment_interior_through_coneApex`, `Metric.mem_geodesicExtremePoints_of_coneChart_lt_two_pi`, `Metric.IsGeodesicallyConvex.diff_coneApex_of_lt_two_pi`
- `Metric.metricConeTwoPiIsometryEquivPlane`, `Metric.isometry_coneSectorToAddCircle`, `Metric.isometry_coneSectorToPlane`, `Metric.isGeodesicallyConvex_closedBall_of_coneChart`, `Metric.convex_preimage_of_flatBallChart`
- `Metric.exists_subseq_isGeodesicSegment_of_tendsto`, `Metric.IsWeaklyGeodesicallyConvex.closure`, `Metric.isGeodesicallyConvex_rim_withLp_ici`, `Metric.isGeodesicallyConvex_nonpos_withLp_real`, `Metric.exists_subdivision_hull_eq_not_subset`, `Metric.disjoint_openArc_geodesicConvexHull_of_sdiff_convex`

**Literature-linked results**

- *theorem, close match* — Radial convexity of cone geodesic segments, geodesic convexity of vertex balls, finite subdivision of local geodesic arcs, and removable boundary arcs. (6 declarations; Burago, Burago & Ivanov 2001)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Aleksandrov & Zalgaller 1967](https://doi.org/10.1090/mmono/015), *Intrinsic Geometry of Surfaces*


### Geodesic Convexity Angle Bounds on Euclidean Cone Sectors

`PaperLib.Geometry.EuclideanConeSurface.ConeSectorConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/ConeSectorConvexity.lean) · 8 public theorems · 0 definitions · 784 lines

This module establishes chord construction, open-sector interior membership, geodesic convexity $\alpha\beta$-angle bounds (closed and interior), and sharpness witnesses on two-dimensional Euclidean cones `Metric.MetricCone (AddCircle θ)` and intrinsic convex polyhedral spheres `PolyhedralSurface.ConvexPolyhedralSphere`, under standard Lean axioms.

**Main declarations**

- `Metric.exists_coneSectorChord_isGeodesicSegment`: planar straight-line geodesic chord across a Euclidean cone sector of opening angle $0 < \Delta < \pi$, staying within radial bound $\max(r_0, r_1)$ and attaining every intermediate angle in $[a, a + \Delta]$.
- `PolyhedralSurface.mem_interior_of_coneSector_mem_Ioo`: open-sector interior membership in a local cone chart around $q$.
- `PolyhedralSurface.coneSector_angle_le_of_isGeodesicallyConvex`: geodesic convexity of a cone sector of angle $\alpha$ forces $\alpha \le \pi$, $\alpha \le \beta$, and $\alpha < \beta$ whenever $\theta < 2\pi$.
- `PolyhedralSurface.coneSector_angle_le_of_isGeodesicallyConvex_interior`: geodesic convexity of the interior of a cone sector forces $\alpha \le \pi$ and $\alpha \le \beta$.
- `PolyhedralSurface.ConvexPolyhedralSphere.HasConeSectorAngles.le_of_isGeodesicallyConvex` and `PolyhedralSurface.ConvexPolyhedralSphere.HasConeSectorAngles.le_of_isGeodesicallyConvex_interior` : specialization to `PolyhedralSurface.ConvexPolyhedralSphere.HasConeSectorAngles`.
- `PolyhedralSurface.isGeodesicallyConvex_coneSector_two_pi_half` and `PolyhedralSurface.not_isGeodesicallyConvex_coneSector_pi_half`: sharpness witnesses showing half-plane convexity at $\theta = 2\pi, \alpha = \pi$ and non-convexity at $\theta = \pi, \alpha = \pi / 2$.

**Literature-linked results**

- *theorem, close match* — Chord construction inside Euclidean cone sectors, upper bounds on interior cone-sector angles of geodesically convex sets on convex polyhedral spheres, and sharpness witnesses. (7 declarations; Aleksandrov & Zalgaller 1967)

**Sources**: [Aleksandrov & Zalgaller 1967](https://doi.org/10.1090/mmono/015), *Intrinsic Geometry of Surfaces*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*


### Conformal Conical Metrics, Friedrichs Laplacians, and Green Kernels

`PaperLib.Geometry.EuclideanConeSurface.ConicalMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/ConicalMetric.lean) · 43 public theorems · 26 definitions · 1,104 lines

This module develops conformal Riemannian metrics with conical singularities on Riemann surfaces, their canonical Borel `L²` spaces and Friedrichs Laplace--Beltrami operators, homothety scaling of area and regularized spectral zeta invariants at `s = 1`, and Green kernels with pointwise Robin mass.

**Main definitions**

- `PaperLib.ConicalSurface.BorelCarrier`, `PaperLib.ConicalSurface.BorelCarrier.equiv`: canonical Borel measurable carrier wrapper and equivalence with `X`.
- `PaperLib.ConicalSurface.l2SmulMeasureIso`: canonical unitary equivalence `Lp ℂ 2 μ ≃ₗᵢ[ℂ] Lp ℂ 2 (ENNReal.ofReal t • μ)` for `0 < t`.
- `PaperLib.ConicalSurface.planarLaplacian`, `PaperLib.ConicalSurface.IsSmoothCompactAwayFromCones`: positive planar Euclidean Laplacian and `C_c^∞(X \ coneSet)` test function predicate.
- `PaperLib.ConicalSurface.ConicalConformalMetric`, `PaperLib.ConicalSurface.ConicalConformalMetric.L2Space`, `PaperLib.ConicalSurface.ConicalConformalMetric.coneOrder`, `PaperLib.ConicalSurface.ConicalConformalMetric.area`, `PaperLib.ConicalSurface.ConicalConformalMetric.integral`, `PaperLib.ConicalSurface.ConicalConformalMetric.IntegrableOnSurface`, `PaperLib.ConicalSurface.ConicalConformalMetric.vertexDist`, `PaperLib.ConicalSurface.ConicalConformalMetric.IsFlatMetric`, `PaperLib.ConicalSurface.ConicalConformalMetric.IsFlatNearCones`, `PaperLib.ConicalSurface.ConicalConformalMetric.IsSmoothConicalMetric`: conformal conical metrics with conical orders, Borel surface integrals, flatness predicates, and smooth conical regularity.
- `PaperLib.ConicalSurface.ConicalConformalMetric.friedrichsLaplacian`, `PaperLib.ConicalSurface.ConicalConformalMetric.spectralZeta`, `PaperLib.ConicalSurface.ConicalConformalMetric.spectralDet`, `PaperLib.ConicalSurface.ConicalConformalMetric.HasRegZetaOne`, `PaperLib.ConicalSurface.ConicalConformalMetric.regZetaOne`, `PaperLib.ConicalSurface.ConicalConformalMetric.tildeRegZetaOne`, `PaperLib.ConicalSurface.ConicalConformalMetric.scale`: Friedrichs Laplace--Beltrami operator, spectral zeta invariants at `s = 1`, and homothety rescaling `t g`.
- `PaperLib.ConicalSurface.IsGreenKernel`, `PaperLib.ConicalSurface.robinMassFrom`, `PaperLib.ConicalSurface.ConicalConformalMetric.greenKernel`, `PaperLib.ConicalSurface.ConicalConformalMetric.robinMass`: Green kernel axioms and canonical pointwise Robin mass.

**Main results**

- `PaperLib.ConicalSurface.coeFn_l2SmulMeasureIso`, `PaperLib.ConicalSurface.coeFn_l2SmulMeasureIso_symm`: almost-everywhere pointwise action of `l2SmulMeasureIso` and its inverse.
- `PaperLib.ConicalSurface.planarLaplacian_add_const`, `PaperLib.ConicalSurface.planarLaplacian_congr_nhds`, `PaperLib.ConicalSurface.planarLaplacian_const_smul`: constant-shift invariance, locality, and complex linearity of `planarLaplacian`.
- `PaperLib.ConicalSurface.ConicalConformalMetric.sum_coneOrder_flux_eq`, `PaperLib.ConicalSurface.ConicalConformalMetric.areaMeasure_coneSet_eq_zero`, `PaperLib.ConicalSurface.ConicalConformalMetric.isSelfAdjoint_friedrichsLaplacian`, `PaperLib.ConicalSurface.ConicalConformalMetric.nonneg_friedrichsLaplacian`: conical flux identity, zero surface measure of `coneSet`, and self-adjointness and nonnegativity of the Friedrichs Laplacian.
- `PaperLib.ConicalSurface.ConicalConformalMetric.minimalLaplacian_eq_of_data_eq`, `PaperLib.ConicalSurface.ConicalConformalMetric.regZetaOne_eq_of_data_eq`: uniqueness of `minimalLaplacian`, `spectralZeta`, and `regZetaOne` from `(coneSet, chartRho, areaMeasure)`.
- `PaperLib.ConicalSurface.ConicalConformalMetric.area_scale`, `PaperLib.ConicalSurface.ConicalConformalMetric.IsSmoothConicalMetric.scale`, `PaperLib.ConicalSurface.ConicalConformalMetric.friedrichsLaplacian_scale`, `PaperLib.ConicalSurface.ConicalConformalMetric.spectralZeta_scale`, `PaperLib.ConicalSurface.ConicalConformalMetric.HasRegZetaOne.scale`, `PaperLib.ConicalSurface.ConicalConformalMetric.regZetaOne_scale`, `PaperLib.ConicalSurface.ConicalConformalMetric.tildeRegZetaOne_scale`: homothety scaling laws for area, smooth conical regularity, Friedrichs Laplacian, spectral zeta, and regularized zeta invariants.
- `PaperLib.ConicalSurface.IsGreenKernel.continuousOn`, `PaperLib.ConicalSurface.ConicalConformalMetric.isGreenKernel_greenKernel_of_exists`, `PaperLib.ConicalSurface.ConicalConformalMetric.robinMass_eq_robinMassFrom`: off-diagonal continuity away from cones, Green kernel extraction, and Robin mass representation.

**Literature-linked results**

- *theorem, close match* — Off-diagonal Green kernel continuity, Green kernel extraction, Robin mass representation, and regularized zeta uniqueness and scaling. (6 declarations; Fay 1992)

**Sources**: [Fay 1992](https://doi.org/10.1090/memo/0464), *Kernel functions, analytic torsion, and moduli spaces*; [Troyanov 1986](https://doi.org/10.5169/seals-55079), *Les surfaces euclidiennes à singularités coniques*


### Intrinsic Convex Polyhedral Spheres, Extrinsic Polyhedra, Quasigeodesics, and Metric Doubles

`PaperLib.Geometry.EuclideanConeSurface.ConvexPolyhedral` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/ConvexPolyhedral.lean) · 54 public theorems · 25 definitions · 1,480 lines

This module defines canonical intrinsic and extrinsic carriers for three-dimensional convex polyhedra and polyhedral surfaces under standard Lean axioms:

1. **Intrinsic convex polyhedral spheres (`PolyhedralSurface.ConvexPolyhedralSphere`)**:
- Compact geodesic metric spheres (`Metric.IsAlexandrovSpace 0`) modeled locally around every point $p$ on the apex neighborhood of `Metric.MetricCone (AddCircle (coneAngle p))` with $0 < \omega_p \le 2\pi$, finite positive-curvature vertex set `vertices`, and Gauss--Bonnet total defect $\sum_{v \in V} (2\pi - \omega_v) = 4\pi$.
- Defines intrinsic Euclidean Hausdorff surface area `surfaceArea := (μHE[2] Set.univ).toReal` (matching 2D Lebesgue area and 3D boundary Euclidean Hausdorff measure), proves isometry invariance `surfaceArea_eq_of_isometryEquiv`, and proves `3 ≤ P.vertices.card`, existence of a mergeable vertex pair `curvature v₁ + curvature v₂ < 2π` whenever `5 ≤ P.vertices.card`, and equicurvature `∀ v ∈ P.vertices, curvature v = π` when `P.vertices.card = 4` admits no mergeable pair.
2. **Metric doubles of planar convex bodies (`PolyhedralSurface.PlanarBodyDouble`)**:
- Glues two isometric copies of a compact planar convex body $K \subset \mathbb{R}^2$ along `frontier K` via `PaperLib.Metric.MetricGlue`, with isometric sheet embeddings, sheet-swap isometry, and exact doubled Euclidean area `ConvexPolyhedralSphere.surfaceArea_eq_two_mul_volume_of_planarDouble`.
3. **Extrinsic convex polyhedra, homothets, surface-area monotonicity, and moduli**:
- `PolyhedralSurface.IsExtrinsicConvexPolyhedron`, `PolyhedralSurface.PolyhedronModuliSpace n` (inheriting the Pompeiu--Hausdorff metric from `ConvexBody`), congruence `IsCongruentSet`, positive homothets `IsPositiveHomothet`, homothetic containment inside any body with nonempty interior (`exists_isPositiveHomothet_subset`), and surface-area monotonicity (`frontierArea_le_of_subset`).
4. **Geodesic polygons, simple closed quasigeodesics, and flat cylinders**:
- `PolyhedralSurface.coneSector`, `PolyhedralSurface.ConvexPolyhedralSphere.HasConeSectorAngles` (with symmetry and uniqueness of intrinsic sector angles under apex-preserving cone charts), `PolyhedralSurface.GeodesicPolygon`, `PolyhedralSurface.SimpleClosedQuasigeodesic` (coupled to local cone-sector charts and half-surface Gauss--Bonnet, proving partial-curvature decomposition $\omega^+(q) + \omega^-(q) = \omega(q)$, vertex-free angle rigidity $\alpha(q) = \beta(q) = \pi$, flat-corner impossibility `not_of_flat_strict_corner`, and absence of vertex-free closed geodesics on $3$-vertex spheres), and `PolyhedralSurface.FlatCylinder`.

**Main declarations**

- `PolyhedralSurface.ConvexPolyhedralSphere`, `PolyhedralSurface.ConvexPolyhedralSphere.curvature`, `PolyhedralSurface.ConvexPolyhedralSphere.surfaceArea`, `PolyhedralSurface.ConvexPolyhedralSphere.surfaceArea_eq_of_isometryEquiv`, `PolyhedralSurface.ConvexPolyhedralSphere.surfaceArea_eq_two_mul_volume_of_planarDouble`, `PolyhedralSurface.ConvexPolyhedralSphere.isometryEquiv_coneAngle_eq`, `PolyhedralSurface.ConvexPolyhedralSphere.three_le_card_vertices`, `PolyhedralSurface.ConvexPolyhedralSphere.exists_mergeable_pair_of_five_le`, `PolyhedralSurface.ConvexPolyhedralSphere.curvature_eq_pi_of_card_four`
- `PolyhedralSurface.coneSector`, `PolyhedralSurface.ConvexPolyhedralSphere.HasConeSectorAngles`, `PolyhedralSurface.ConvexPolyhedralSphere.HasConeSectorAngles.symm`, `PolyhedralSurface.ConvexPolyhedralSphere.HasConeSectorAngles.unique`
- `PolyhedralSurface.PlanarBodyDouble`, `PolyhedralSurface.PlanarBodyDouble.swapSheets`
- `PolyhedralSurface.IsExtrinsicConvexPolyhedron`, `PolyhedralSurface.PolyhedronModuliSpace`, `PolyhedralSurface.IsCongruentSet`, `PolyhedralSurface.IsPositiveHomothet`, `PolyhedralSurface.exists_isPositiveHomothet_subset`, `PolyhedralSurface.frontierArea_le_of_subset`
- `PolyhedralSurface.GeodesicPolygon`, `PolyhedralSurface.SimpleClosedQuasigeodesic`, `PolyhedralSurface.SimpleClosedQuasigeodesic.not_of_flat_strict_corner`, `PolyhedralSurface.SimpleClosedQuasigeodesic.not_verticesOn_empty_of_card_three`, `PolyhedralSurface.FlatCylinder`, `PolyhedralSurface.RealizesPolyhedralSphere.surfaceArea_eq_frontierArea_of_nonempty_interior`

**Literature-linked results**

- *theorem, close match* — Discrete Gauss-Bonnet total curvature 4 pi on convex polyhedral spheres, smoothness of vertex-avoiding quasigeodesics, and surface-area preservation under extrinsic realization. (6 declarations; Alexandrov 2005)

**Sources**: [Alexandrov 2005](https://doi.org/10.1007/b137434), *Convex Polyhedra*; [Pogorelov 1973](https://doi.org/10.1090/mmono/035), *Extrinsic Geometry of Convex Surfaces*


### Inscribed Regular Sub-Polygon Quasigeodesics on Doubly-Covered Unit-Circle Polygons

`PaperLib.Geometry.EuclideanConeSurface.CosphericalSubgonQuasigeodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/CosphericalSubgonQuasigeodesic.lean) · 5 public theorems · 4 definitions · 1,496 lines

This module proves that on the metric double `PolyhedralSurface.PlanarBodyDouble K₂` of any strictly positively convex unit-circle $n$-gon whose first $k \ge 3$ vertices form the inscribed regular $k$-gon at angles $2\pi j / k$ ($0 \le j < k$), the lifted front-sheet boundary of the inscribed regular $k$-gon transports across any global isometry `f : PlanarBodyDouble K₂ ≃ᵢ P` to a `PolyhedralSurface.SimpleClosedQuasigeodesic P` passing through precisely $k$ vertices with both left and right sector angles strictly less than $\pi$ at every vertex, under standard Lean axioms:

1. **Exact inscribed-angle formula for unit-circle polygons**:
- Using the complex chord identity $e^{i\beta} - e^{i\alpha} = 2\sin\bigl(\frac{\beta - \alpha}{2}\bigr) e^{i(\frac{\alpha+\beta}{2} + \frac{\pi}{2})}$, we compute the exact outgoing chord direction and interior angle $\pi - \frac{\Delta_{\mathrm{prev}} + \Delta_{\mathrm{next}}}{2}$ at every vertex of `PaperLib.Polygon.ofUnitCircleAngles φ`.
2. **Local cone-sector charts along the inscribed regular $k$-gon**:
- At each of the $k$ shared vertices, the inscribed regular $k$-gon cuts out a front-sheet sub-sector of opening $\alpha_k = \pi - \frac{2\pi}{k} < \pi$ inside the boundary wedge of the ambient $n$-gon, yielding complementary sector angle $\beta_j = 2\theta_j - \alpha_k < \pi$ via `hasConeSectorAngles_frontSubsector_at_boundary`.
- Along shared boundary open edges, both polygons share the same local half-disk ($\alpha = \beta = \pi$); along the closing interior diagonal when $k < n$, the edge lies in `interior K₂` and pulls back via `exists_interior_coneChart_left` to complementary half-disks ($\alpha = \beta = \pi$).
3. **Simple closed quasigeodesic construction (`exists_regularSubgon_quasigeodesic`)**:
- Combines `PaperLib.Metric.MetricGlue.isJordanCurve_and_halfPartition_inscribedPolygon`, lifted geodesic chord segments `PaperLib.Metric.MetricGlue.bodyChordArcLeft`, vertex separation along the closing edge of the regular $k$-gon, and the half-surface Gauss--Bonnet sum $\sum_{j=0}^{k-1} \frac{2\pi}{k} = 2\pi$.

**Main declarations**

- `PolyhedralSurface.PlanarBodyDouble.exists_regularSubgon_quasigeodesic`
- `PolyhedralSurface.PlanarBodyDouble.exists_cosphericalSubgon_quasigeodesic`

**Literature-linked results**

- *theorem, close match* — Existence of simple closed quasigeodesics formed by inscribed regular and cospherical sub-polygons on metric doubles of unit-circle convex polygons. (2 declarations; Pogorelov 1973)

**Sources**: [Pogorelov 1973](https://doi.org/10.1090/mmono/035), *Extrinsic Geometry of Convex Surfaces*; [Alexandrov 2005](https://doi.org/10.1007/b137434), *Convex Polyhedra*


### Double-Chord Simple Closed Quasigeodesics on Planar Convex Polytope Doubles

`PaperLib.Geometry.EuclideanConeSurface.DoubleChordQuasigeodesic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/DoubleChordQuasigeodesic.lean) · 1 public theorems · 3 definitions · 1,455 lines

This module constructs an explicit $2$-sided simple closed quasigeodesic (`PolyhedralSurface.SimpleClosedQuasigeodesic`) on any intrinsic convex polyhedral sphere `P` isometric to the metric double `PolyhedralSurface.PlanarBodyDouble K₂` of a full-dimensional planar convex polytope `K₂ : ConvexBody (EuclideanSpace ℝ (Fin 2))`, generated by any interior chord `segment ℝ p.1 q.1` meeting `frontier K₂` orthogonally in the supporting-line sense, under standard Lean axioms:

1. **Double-chord geometry and geodesic 2-gon**:
- Lifts `segment ℝ p.1 q.1` on the front sheet and `segment ℝ q.1 p.1` on the back sheet to a $2$-sided geodesic-segment polygon of perimeter `2 * dist p.1 q.1` tracing out a `TauCeti.IsJordanCurve` partitioning `P` into the two closed half-surfaces cut out by the line through `p.1` and `q.1`.
2. **Local cone-sector angles and orthogonal support bounds**:
- Combines `exists_interior_coneChart_left`/`right` along `openSegment ℝ p.1 q.1` with `hasConeSectorAngles_doubleChord_at_boundary` at `p` and `q` to verify `P.HasConeSectorAngles` everywhere along the double chord, with sector angles in `(0, π]` (strictly `< π` under strict supporting-line hypotheses).
3. **Half-polytope Gauss--Bonnet**:
- Proves that the positive half-body `K₂ ∩ {x | 0 ≤ ⟪x - p.1, EuclideanGeometry.rot90 (q.1 - p.1)⟫}` is a full-dimensional planar polytope whose extreme points are `{p.1, q.1}` together with the strictly positive vertices of `K₂`, and compares local circular wedges to derive `posHalf_gauss_bonnet`.

**Main declarations**

- `PolyhedralSurface.PlanarBodyDouble.exists_doubleChord_quasigeodesic`

**Literature-linked results**

- *theorem, close match* — Construction of an explicit two-sided simple closed quasigeodesic on the metric double of any full-dimensional planar convex polytope. (1 declaration; Pogorelov 1973)

**Sources**: [Pogorelov 1973](https://doi.org/10.1090/mmono/035), *Extrinsic Geometry of Convex Surfaces*; [Alexandrov 2005](https://doi.org/10.1007/b137434), *Convex Polyhedra*


### Local Cone-Sector Charts on Metric Doubles of Planar Convex Bodies

`PaperLib.Geometry.EuclideanConeSurface.DoubleSectorChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/DoubleSectorChart.lean) · 5 public theorems · 3 definitions · 1,468 lines

This module constructs explicit apex-fixing isometric cone charts (`Metric.MetricCone`) and computes exact half-plane and sub-sector pullbacks on the metric double `PolyhedralSurface.PlanarBodyDouble K₂` of a compact planar convex body `K₂ : ConvexBody (EuclideanSpace ℝ (Fin 2))` under standard Lean axioms:

1. **Interior flat cone charts (`exists_interior_coneChart_left`, `exists_interior_coneChart_right`)**: around any interior point `p ∈ interior K₂`, both sheets `inl p` and `inr p` admit flat closed-ball charts modeled on `Metric.MetricCone (AddCircle (2 * Real.pi))` pulling every half-plane pair through `p` back to complementary closed sectors of angle $\pi$.
2. **Boundary wedge exact cone chart (`exists_boundary_wedge_coneChart`)**: around any boundary point `p ∈ frontier K₂` where `K₂ ∩ closedBall p R` is a circular sector of opening angle $\theta \in (0, \pi]$, the metric double admits an exact isometric cone chart of radius $r \le R / 3$ modeled on `Metric.MetricCone (AddCircle (2 * θ))` mapping `[0, θ]` to the left sheet and `(θ, 2θ)` (reflected) to the right sheet.
3. **Boundary sector pullbacks (`hasConeSectorAngles_doubleChord_at_boundary`, `hasConeSectorAngles_frontSubsector_at_boundary`)**: exact cone-sector preimages at a boundary wedge for a double chord through `p` and for a front-sheet sub-sector `[a, b] ⊆ [0, θ]`.

**Main declarations**

- `PolyhedralSurface.PlanarBodyDouble.exists_interior_coneChart_left`
- `PolyhedralSurface.PlanarBodyDouble.exists_interior_coneChart_right`
- `PolyhedralSurface.PlanarBodyDouble.exists_boundary_wedge_coneChart`
- `PolyhedralSurface.PlanarBodyDouble.hasConeSectorAngles_doubleChord_at_boundary`
- `PolyhedralSurface.PlanarBodyDouble.hasConeSectorAngles_frontSubsector_at_boundary`

**Literature-linked results**

- *theorem, close match* — Explicit isometric Euclidean cone charts at interior and boundary wedge points of planar body doubles and bilateral sector-angle evaluations for double-chord and front-subsector arcs. (5 declarations; Alexandrov 2005)

**Sources**: [Alexandrov 2005](https://doi.org/10.1007/b137434), *Convex Polyhedra*; [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*


### Complex Torus Uniformization, Principal Divisors, and Doubly-Periodic Residues

`PaperLib.Geometry.EuclideanConeSurface.EllipticResidue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EllipticResidue.lean) · 18 public theorems · 4 definitions · 974 lines

This module establishes three reusable complex-analytic and Riemann-surface pillars used in the conformal geometry of tori and Euclidean cone surfaces:

1. **Uniformization of compact Riemann surfaces with abelian fundamental group** (`Complex.exists_biholomorph_markedComplexTorus_of_comm_fundamentalGroup`, `Complex.exists_biholomorph_markedComplexTorus_of_homeomorph_torus`): every non-simply-connected compact connected Hausdorff second-countable Riemann surface with commutative fundamental group — in particular every Riemann surface homeomorphic to `Circle × Circle` — is biholomorphic to a marked complex torus `Complex.MarkedComplexTorus τ` for some `τ : ℍ`.
2. **Non-principality of `[p₁] - [p₂]` on non-spherical compact Riemann surfaces** (`TauCeti.RiemannSurface.nonempty_homeomorph_sphere_of_degree_one`, `TauCeti.RiemannSurface.not_exists_meromorphicOn_single_zero_pole`, `TauCeti.RiemannSurface.not_exists_meromorphic_principalDivisor_ofPoint_sub_ofPoint`, `Complex.not_isPrincipal_ofPoint_sub_ofPoint_markedComplexTorus`): a degree-one finite holomorphic map to `OnePoint ℂ` yields a homeomorphism, so on any compact connected Hausdorff Riemann surface not homeomorphic to `OnePoint ℂ` (in particular any `Complex.MarkedComplexTorus`), no divisor `[p₁] - [p₂]` with `p₁ ≠ p₂` is principal.
3. **Doubly-periodic Cauchy residue theorem on a fundamental parallelogram** (`Complex.periodParallelogram`, `Complex.openPeriodParallelogram`, `Complex.sum_residue_eq_zero_of_periodic_periodLattice`, `Complex.not_exists_periodic_single_simple_pole`): for any meromorphic function `f : ℂ → ℂ` doubly periodic with respect to `Complex.periodLattice τ`, the sum of its residues over all poles in any shifted fundamental parallelogram whose boundary avoids the poles is zero; in particular, no doubly-periodic meromorphic function has a unique simple pole modulo `Complex.periodLattice τ`.

**Main declarations**

- `Complex.exists_biholomorph_markedComplexTorus_of_comm_fundamentalGroup`, `Complex.exists_biholomorph_markedComplexTorus_of_homeomorph_torus`
- `TauCeti.RiemannSurface.nonempty_homeomorph_sphere_of_degree_one`, `TauCeti.RiemannSurface.not_exists_meromorphicOn_single_zero_pole`, `TauCeti.RiemannSurface.not_exists_units_principalDivisor_ofPoint_sub_ofPoint`, `TauCeti.RiemannSurface.not_exists_meromorphic_principalDivisor_ofPoint_sub_ofPoint`, `Complex.not_isPrincipal_ofPoint_sub_ofPoint_markedComplexTorus`
- `Complex.periodParallelogram`, `Complex.openPeriodParallelogram`, `Complex.center_mem_openPeriodParallelogram`, `Complex.self_notMem_openPeriodParallelogram`, `Complex.sum_residue_eq_zero_of_periodic_periodLattice`, `Complex.not_exists_periodic_single_simple_pole`

**Literature-linked results**

- *theorem, close match* — Biholomorphic uniformization of genus-one Riemann surfaces by marked complex tori, non-principality of single-zero single-pole divisors, and vanishing sum of doubly periodic residues. (6 declarations; Fay 1973)

**Sources**: [Fay 1973](https://doi.org/10.1007/bfb0060090), *Theta Functions on Riemann Surfaces*


### Holomorphic Atlas and Riemann Surface Structure on `EquilateralSurface`

`PaperLib.Geometry.EuclideanConeSurface.EquilateralAtlas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralAtlas.lean) · 10 public theorems · 5 definitions · 418 lines

Given a finite connected ribbon graph `M : PaperLib.RibbonGraph.{0}` with all face degrees at least `3`, this module glues the four open coordinate embeddings (`face`, `edge`, `spoke`, `vert`) into the canonical complex $1$-manifold (Riemann surface) structure (`equilateralChartedSpace`, `equilateralIsManifold`) on `TauCeti.EquilateralSurface M hconn`, and exposes each glued chart as an explicit `OpenPartialHomeomorph` belonging to the maximal $C^1$-holomorphic atlas.

**Main declarations**

- `TauCeti.EquilateralChartIdx`, `TauCeti.equilateralChartOpens`, `TauCeti.equilateralChartEmbed`, `TauCeti.nonempty_equilateralChartOpens`, `TauCeti.isOpenEmbedding_equilateralChartEmbed`, `TauCeti.equilateralChart_cover`, `TauCeti.equilateralChart_deck`.
- `TauCeti.equilateralChartedSpace`, `TauCeti.equilateralIsManifold`: canonical Riemann surface structure on `EquilateralSurface M hconn`.
- `TauCeti.equilateralChart`, `TauCeti.equilateralChart_source`, `TauCeti.equilateralChart_target`, `TauCeti.equilateralChart_apply`, `TauCeti.equilateralChart_symm_apply`, `TauCeti.equilateralChart_mem_maximalAtlas`: explicit `OpenPartialHomeomorph` charts in the maximal holomorphic atlas.

**Literature-linked results**

- *theorem, close match* — Open-embedding, covering, and holomorphic atlas compatibility proofs establishing the complex 1-manifold structure on equilateral surfaces. (4 declarations; Lando & Zvonkin 2004)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Equilateral Surface Realization and Cellular Topology of Combinatorial Maps

`PaperLib.Geometry.EuclideanConeSurface.EquilateralCell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralCell.lean) · 24 public theorems · 24 definitions · 1,482 lines

Given a finite connected ribbon graph `M : PaperLib.RibbonGraph.{0}`, this module constructs the closed orientable topological surface `TauCeti.EquilateralSurface M hconn` as the barycentric triangulation quotient of `M`, proves its exact 5-stratum quotient characterization and finite CW-complex structure, computes its Euler characteristic `TauCeti.eulerChar (EquilateralSurface M hconn) = M.eulerChar`, and establishes the topological classification (`S²`, `Circle × Circle`, or `HyperbolicSurface g hg`) together with the torus and sphere theorems (`M.IsToroidal → Nonempty (EquilateralSurface M hconn ≃ₜ Circle × Circle)` and `M.IsPlanar → Nonempty (EquilateralSurface M hconn ≃ₜ S²)`).

**Main declarations**

- `TauCeti.barycentricOrientedTriangulation`: the barycentric oriented triangulation on `M.D` associated to a connected ribbon graph `M`.
- `TauCeti.EquilateralSurface`: the topological surface quotient of `M`, equipped with `TopologicalSpace`, `CompactSpace`, `T2Space`, `ConnectedSpace`, `PathConnectedSpace`, `SecondCountableTopology`, and `FiniteCWType`.
- `TauCeti.equilateralQuotMk`, `TauCeti.equilateralQuotMk_eq_iff`, `TauCeti.vertexPoint`, `TauCeti.faceCenter`, `TauCeti.dartCenter`, `TauCeti.centerHeight`: canonical quotient projection, exact 5-stratum fiber characterization, injective cell-center embeddings, and barycentric face-height invariant.
- `TauCeti.eulerChar_equilateralSurface`, `TauCeti.equilateralSurface_classification`, `TauCeti.nonempty_homeomorph_torus_of_isToroidal`, `TauCeti.nonempty_homeomorph_sphere_of_isPlanar`: Euler characteristic and topological surface classification for combinatorial maps.

**Literature-linked results**

- *theorem, close match* — Quotient topology, finite CW structure, Euler characteristic formula, and sphere/torus homeomorphisms for planar and toroidal combinatorial maps. (5 declarations; Lando & Zvonkin 2004)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Euclidean Regular-Polygon Geometry and Equilateral Edge/Spoke Charts

`PaperLib.Geometry.EuclideanConeSurface.EquilateralCharts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralCharts.lean) · 64 public theorems · 15 definitions · 1,255 lines

Given a connected finite ribbon graph `M : PaperLib.RibbonGraph.{0}` without `1`- or `2`-sided faces (`∀ f : M.Face, 3 ≤ M.faceDegree f`), this module develops regular-polygon angle and metric identities, vertex cone angles, the discrete Gauss--Bonnet sum, affine wedge coordinates on `stdTriangle`, and the continuous injective edge-diamond and spoke-diamond embeddings into `TauCeti.EquilateralSurface M hconn`.

**Main declarations**

- `TauCeti.regularPolygonInteriorAngle`, `TauCeti.equilateralBaseAngle`, `TauCeti.equilateralCircumradius`, `TauCeti.equilateralApothem`, `TauCeti.equilateralVertexAngle`, `TauCeti.equilateralVertexAngle_pos`, `TauCeti.equilateralVertexAngle_of_isRegularFaceMap`, `TauCeti.sum_equilateralCurvature_eq_two_pi_mul_eulerChar`.
- `TauCeti.stdToWedge`, `TauCeti.wedgeToStd`, `TauCeti.stdToWedgeHomeo`, `TauCeti.wedgeApex`.
- `TauCeti.edgeDiamond`, `TauCeti.equilateralEdgeEmbed`, `TauCeti.continuous_equilateralEdgeEmbed`, `TauCeti.equilateralEdgeEmbed_injective`.
- `TauCeti.spokeRotToNext`, `TauCeti.spokeRotFromNext`, `TauCeti.spokeDiamond`, `TauCeti.equilateralSpokeEmbed`, `TauCeti.continuous_equilateralSpokeEmbed`, `TauCeti.equilateralSpokeEmbed_injective`.

**Literature-linked results**

- *theorem, close match* — Regular-polygon apothem Pythagorean identity and continuity and injectivity of the glued spoke coordinate chart embedding. (4 declarations; Lando & Zvonkin 2004)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Holomorphic Vertex-Cone Disk Embeddings for Equilateral Surfaces

`PaperLib.Geometry.EuclideanConeSurface.EquilateralConeChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralConeChart.lean) · 40 public theorems · 10 definitions · 1,480 lines

Given a connected finite ribbon graph `M : PaperLib.RibbonGraph.{0}` without `1`- or `2`-sided faces (`∀ f : M.Face, 3 ≤ M.faceDegree f`), this module constructs around every map vertex `v : M.Vertex` an open complex disk `TauCeti.vertConeBall M v = Metric.ball (0 : ℂ) (vertConeRad M v)` and a continuous injective conical-power embedding `TauCeti.equilateralVertEmbed` into `TauCeti.EquilateralSurface M hconn` sending `0` to `vertexPoint v`.

**Main declarations**

- `TauCeti.vertBaseDart`, `TauCeti.vertCycleDart`, `TauCeti.vertAngularOffset`, `TauCeti.vertConeRad`, `TauCeti.vertConeBall`.
- `TauCeti.equilateralVertEmbed`, `TauCeti.equilateralVertEmbed_zero`, `TauCeti.continuous_equilateralVertEmbed`, `TauCeti.equilateralVertEmbed_injective`.
- `TauCeti.spokeRotFromNext_mem_spokeDiamond_of_polar`, `TauCeti.equilateralVertEmbed_eventuallyEq_spoke`, `TauCeti.equilateralVertEmbed_eventuallyEq_edge`: local holomorphic branch factorizations of `equilateralVertEmbed` on open sectors and open rays around `0`.

**Literature-linked results**

- *theorem, close match* — Analyticity of vertex branch-power transitions, local compatibility with spoke and edge charts, and continuity and injectivity of vertex disk embeddings. (5 declarations; Lando & Zvonkin 2004)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Troyanov 1986](https://doi.org/10.5169/seals-55079), *Les surfaces euclidiennes à singularités coniques*


### Rotational Holonomy Bounds and 2-Colorability Characterizations for Equilateral Maps

`PaperLib.Geometry.EuclideanConeSurface.EquilateralHolonomy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralHolonomy.lean) · 9 public theorems · 6 definitions · 1,454 lines

For a finite connected ribbon graph `M : PaperLib.RibbonGraph.{0}` with all face degrees at least `3`, this module computes the rotational holonomy group of the canonical equilateral Euclidean cone surface `TauCeti.equilateralConeSurface hconn hface` on `TauCeti.EquilateralSurface M hconn`:

1. **General cyclic holonomy bounds**:
- For any triangulation (`M.IsTriangulation`), `rotHolonomyGroup ≤ cyclicCircleSubgroup 6`.
- For any quadrangulation (`M.IsQuadrangulation`), `rotHolonomyGroup ≤ cyclicCircleSubgroup 4`.
- For any hexangulation (`M.IsHexangulation`), `rotHolonomyGroup ≤ cyclicCircleSubgroup 6`.
2. **Small-holonomy 2-colorability characterizations**:
- For a hexangulation, `rotHolonomyGroup ≤ cyclicCircleSubgroup 3 ↔ M.IsVertexBipartite`.
- For a triangulation, `rotHolonomyGroup ≤ cyclicCircleSubgroup 3 ↔ M.IsFaceBipartite`.
- For a quadrangulation, `rotHolonomyGroup ≤ cyclicCircleSubgroup 2 ↔ M.IsAlternatingEdgeBicolorable`.

**Main declarations**

- `TauCeti.equilateralConeSurface_rotHolonomyGroup_le_of_gauge`, `TauCeti.equilateralConeSurface_rotHolonomyGroup_le_of_edge_gauge`: general gauge-reduction criteria bounding the rotational holonomy group from a flat-chart rotation gauge.
- `TauCeti.equilateralConeSurface_rotHolonomyGroup_le_six_of_isTriangulation`, `TauCeti.equilateralConeSurface_rotHolonomyGroup_le_four_of_isQuadrangulation`, `TauCeti.equilateralConeSurface_rotHolonomyGroup_le_six_of_isHexangulation`: cyclic holonomy bounds for triangulations, quadrangulations, and hexangulations.
- `TauCeti.equilateralConeSurface_rotHolonomyGroup_le_three_iff_isVertexBipartite`, `TauCeti.equilateralConeSurface_rotHolonomyGroup_le_three_iff_isFaceBipartite`, `TauCeti.equilateralConeSurface_rotHolonomyGroup_le_two_iff_isAlternatingEdgeBicolorable`: small-holonomy `2`-colorability characterizations.

**Literature-linked results**

- *theorem, close match* — Cyclic rotational holonomy bounds for equilateral surfaces of regular-face maps (triangulations, quadrangulations, hexangulations) and exact equivalences with vertex, face, and alternating edge 2-colorability. (8 declarations; Troyanov 1986)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Troyanov 1986](https://doi.org/10.5169/seals-55079), *Les surfaces euclidiennes à singularités coniques*


### Canonical Equilateral Euclidean Cone Metric on a Combinatorial Map

`PaperLib.Geometry.EuclideanConeSurface.EquilateralMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralMetric.lean) · 29 public theorems · 13 definitions · 1,134 lines

Given a finite connected ribbon graph `M : PaperLib.RibbonGraph.{0}` with all face degrees at least `3` (`∀ f : M.Face, 3 ≤ M.faceDegree f`), this module constructs the canonical `TauCeti.EuclideanConeSurface` structure `TauCeti.equilateralConeSurface` on `TauCeti.EquilateralSurface M hconn` (equipped with `equilateralChartedSpace` and `equilateralIsManifold`), together with its cone-set characterization, curvature and Gauss--Bonnet total-curvature formulas, smooth-locus membership lemmas, and explicit flat-atlas coordinate charts with their `EuclideanMotion2D` transitions.

**Main declarations**

- `TauCeti.EquilateralFlatChartIdx`, `TauCeti.equilateralFlatChartOpens`, `TauCeti.equilateralFlatChartEmbed`, `TauCeti.equilateralFlatChartedSpace`, `TauCeti.equilateralHasGroupoidFlat`, `TauCeti.equilateralFlatChart_overlap_smul`.
- `TauCeti.equilateralConeSurface`: canonical `EuclideanConeSurface` structure on `EquilateralSurface M hconn`.
- `TauCeti.equilateralConeSurface_coneSet_mem_iff`, `TauCeti.equilateralConeSurface_coneAngle_vertexPoint`, `TauCeti.equilateralConeSurface_curvature_vertexPoint`, `TauCeti.equilateralConeSurface_curvature_regularFaceMap`, `TauCeti.equilateralConeSurface_curvature_triangulation`, `TauCeti.equilateralConeSurface_curvature_quadrangulation`, `TauCeti.equilateralConeSurface_curvature_hexangulation`, `TauCeti.equilateralConeSurface_totalCurvature`, `TauCeti.dartCenter_mem_smoothLocus`, `TauCeti.faceCenter_mem_smoothLocus`, `TauCeti.vertexPoint_mem_smoothLocus_iff`.
- `TauCeti.equilateralFlatChart`, `TauCeti.equilateralFlatEdgeChart`, `TauCeti.equilateralFlatFaceChart`, `TauCeti.equilateralFlatSpokeChart`, `TauCeti.equilateralFlatVertChart`, `TauCeti.equilateralFlatCharts_cover`, `TauCeti.equilateralFlatChart_mem_maximalAtlas`, `TauCeti.equilateralFlatChart_transition_exists`.

**Literature-linked results**

- *theorem, close match* — Verification that flat equilateral charts cover the complement of singular vertices, belong to the holomorphic maximal atlas, and overlap by orientation-preserving Euclidean motions. (5 declarations; Troyanov 1986)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*; [Troyanov 1986](https://doi.org/10.5169/seals-55079), *Les surfaces euclidiennes à singularités coniques*


### Open-Embedding Proofs for Equilateral Surface Coordinate Charts

`PaperLib.Geometry.EuclideanConeSurface.EquilateralOpen` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralOpen.lean) · 7 public theorems · 0 definitions · 1,203 lines

Given a finite connected ribbon graph `M : PaperLib.RibbonGraph.{0}` with all face degrees at least `3` (`∀ f : M.Face, 3 ≤ M.faceDegree f`), this module establishes the quotient openness criterion on `TauCeti.EquilateralSurface M hconn` and proves that all four local chart maps (`equilateralEdgeEmbed`, `equilateralSpokeEmbed`, `equilateralFaceEmbed`, `equilateralVertEmbed`) are topological open embeddings, together with complex derivative formulas for `vertBranchPower`.

**Main declarations**

- `TauCeti.isOpen_equilateralSurface_iff`: openness criterion via dart triangle preimages.
- `TauCeti.isOpenEmbedding_equilateralEdgeEmbed`, `TauCeti.isOpenEmbedding_equilateralSpokeEmbed`, `TauCeti.isOpenEmbedding_equilateralFaceEmbed`, `TauCeti.isOpenEmbedding_equilateralVertEmbed`.
- `TauCeti.hasDerivAt_vertBranchPower`, `TauCeti.deriv_vertBranchPower_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Quotient openness criterion on EquilateralSurface and open-embedding proofs for edge, spoke, face, and vertex coordinate charts. (6 declarations; Lando & Zvonkin 2004)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Euclidean Motion Overlaps and Stratum Exclusions for Equilateral Charts

`PaperLib.Geometry.EuclideanConeSurface.EquilateralOverlap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralOverlap.lean) · 37 public theorems · 5 definitions · 1,276 lines

This module develops the orientation-preserving planar Euclidean motions (`EuclideanMotion2D`) governing overlaps among the equilateral coordinate charts (`face`, `edge`, `spoke`, and regular `vert`), establishes the non-vertex chart cover and stratum-height exclusions separating vertices and face centers from regular charts, and proves exact local Euclidean-motion overlap transitions between edge, spoke, face, and regular-vertex charts.

**Main declarations**

- `TauCeti.edgeRevMotion`, `TauCeti.spokeToNextMotion`, `TauCeti.spokeFromNextMotion`, `TauCeti.wedgeToFaceMotion`, `TauCeti.faceToWedgeMotion`: explicit `EuclideanMotion2D` realizations of the equilateral chart gluing maps.
- `TauCeti.vertBranchPower_of_angle_eq_two_pi`, `TauCeti.regularVert_eventually_edge`, `TauCeti.regularVert_eventually_spoke`: flat `EuclideanMotion2D` factorizations of a regular vertex chart (cone angle `2π`) into edge and spoke charts.
- `TauCeti.equilateralNonVert_cover`: joint cover of `EquilateralSurface M hconn` away from vertices by face, edge, and spoke charts.
- `TauCeti.centerHeight_vertexPoint`, `TauCeti.centerHeight_faceCenter`, `TauCeti.equilateralFaceEmbed_ne_vertexPoint`, `TauCeti.equilateralSpokeEmbed_ne_vertexPoint`, `TauCeti.equilateralEdgeEmbed_ne_vertexPoint`, `TauCeti.equilateralVertEmbed_eq_vertexPoint_iff`, `TauCeti.equilateralEdgeEmbed_ne_faceCenter`, `TauCeti.equilateralSpokeEmbed_ne_faceCenter`, `TauCeti.equilateralVertEmbed_ne_faceCenter`, `TauCeti.equilateralFaceEmbed_eq_faceCenter_iff`.
- `TauCeti.equilateralFaceEmbed_eventually_edge_or_spoke`, `TauCeti.equilateralEdgeEmbed_eq_edgeRev_eventually`, `TauCeti.spoke_eventually_edge_left`, `TauCeti.spoke_eventually_edge_right`, `TauCeti.edge_edge_overlap_case`, `TauCeti.edge_or_spoke_overlap_smul`, `TauCeti.edge_spoke_overlap_smul`.

**Literature-linked results**

- *theorem, close match* — Local transition formulas expressing overlaps among face, edge, and spoke coordinate charts via planar Euclidean motions. (5 declarations; Lando & Zvonkin 2004)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Face-Center Disk Embeddings for Equilateral Surfaces

`PaperLib.Geometry.EuclideanConeSurface.EquilateralVertexChart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/EquilateralVertexChart.lean) · 24 public theorems · 8 definitions · 1,032 lines

Constructs the open Euclidean disk embeddings `TauCeti.equilateralFaceEmbed` around the centers of faces of `TauCeti.EquilateralSurface M hconn`, gluing the `k = M.faceDegree f` isosceles wedges around `faceCenter f` via Euclidean rotations of angle `2π / k` and proving continuity and injectivity.

**Main declarations**

- `TauCeti.faceCycleDart`, `TauCeti.faceSectorToWedge`, `TauCeti.wedgeToFaceSector`, `TauCeti.faceCenterBall`, `TauCeti.equilateralFaceEmbed`, `TauCeti.equilateralFaceEmbed_zero`, `TauCeti.continuous_equilateralFaceEmbed`, `TauCeti.equilateralFaceEmbed_injective`.

**Literature-linked results**

- *theorem, close match* — Sector transition consistency, injectivity, and continuity of face-center Euclidean disk embeddings on equilateral surfaces. (4 declarations; Lando & Zvonkin 2004)

**Sources**: [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Trivial Rotational Holonomy on Flat Tori and Ribbon-Graph Coverings

`PaperLib.Geometry.EuclideanConeSurface.FlatTorus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/FlatTorus.lean) · 42 public theorems · 9 definitions · 1,127 lines

This module establishes two general geometric and combinatorial building blocks for flat tori and combinatorial maps:

1. **Vanishing rotational holonomy on cone-free tori** (`TauCeti.EuclideanConeSurface.rotHolonomyGroup_eq_bot_of_coneSet_empty`): on any compact connected Hausdorff second-countable Riemann surface `M` homeomorphic to `Circle × Circle`, a cone-free Euclidean cone surface `S : TauCeti.EuclideanConeSurface M` (`S.coneSet = ∅`) whose rotational holonomy group is contained in `TauCeti.cyclicCircleSubgroup n` for some `0 < n` has trivial rotational holonomy (`S.rotHolonomyGroup x₀ = ⊥`).
2. **Combinatorial homomorphisms and coverings of finite ribbon graphs** (`PaperLib.RibbonGraph.Hom`, `PaperLib.RibbonGraph.Hom.IsCovering`): dart maps intertwining vertex rotation `rot` and edge reversal `edgeRev`, induced cell maps (`mapVertex`, `mapEdge`, `mapFace`), automatic surjectivity onto connected targets (`Hom.surjective_of_isConnected`), and constant dart-fiber cardinality for combinatorial coverings onto connected ribbon graphs (`Hom.IsCovering.card_fiber_mul_card_D`).

**Main declarations**

- `TauCeti.EuclideanConeSurface.rotHolonomyGroup_eq_bot_of_coneSet_empty`, `TauCeti.EuclideanConeSurface.rotHolonomyGroup_eq_bot_of_coneSet_empty_le_cyclic`: cone-free finite-cyclic rotational holonomy on a topological torus is trivial.
- `PaperLib.RibbonGraph.Hom`, `PaperLib.RibbonGraph.Hom.id`, `PaperLib.RibbonGraph.Hom.comp`, `PaperLib.RibbonGraph.Hom.ofIso`, `PaperLib.RibbonGraph.Hom.map_facePerm`, `PaperLib.RibbonGraph.Hom.mapVertex`, `PaperLib.RibbonGraph.Hom.mapEdge`, `PaperLib.RibbonGraph.Hom.mapFace`: homomorphisms of finite ribbon graphs and induced cell maps.
- `PaperLib.RibbonGraph.Hom.surjective_of_isConnected`, `PaperLib.RibbonGraph.Hom.mapVertex_surjective_of_isConnected`, `PaperLib.RibbonGraph.Hom.mapEdge_surjective_of_isConnected`, `PaperLib.RibbonGraph.Hom.mapFace_surjective_of_isConnected`: surjectivity onto connected ribbon graphs.
- `PaperLib.RibbonGraph.Hom.IsCovering`, `PaperLib.RibbonGraph.Hom.card_fiber_eq_of_isConnected`, `PaperLib.RibbonGraph.Hom.IsCovering.card_fiber_eq`, `PaperLib.RibbonGraph.Hom.IsCovering.card_fiber_pos`, `PaperLib.RibbonGraph.Hom.IsCovering.card_fiber_mul_card_D`: combinatorial coverings of ribbon graphs and constant fiber cardinality over connected targets.

**Literature-linked results**

- *theorem, close match* — Trivial rotational holonomy of cone-free Euclidean surfaces and uniform fiber cardinality formulas for connected ribbon-graph coverings. (5 declarations; Troyanov 1986)

**Sources**: [Troyanov 1986](https://doi.org/10.5169/seals-55079), *Les surfaces euclidiennes à singularités coniques*; [Lando & Zvonkin 2004](https://doi.org/10.1007/978-3-540-38361-1), *Graphs on Surfaces and Their Applications*


### Cyclic Holonomy Principal Divisors, Angle Splitting, and the Holonomy Theorem

`PaperLib.Geometry.EuclideanConeSurface.HolonomyTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/HolonomyTheorem.lean) · 12 public theorems · 5 definitions · 977 lines

This module establishes the cyclic circle subgroup rigidity lattice, the principal divisor theorem for Euclidean cone metrics with cyclic rotational holonomy on a torus, and the two-cone-point Holonomy Theorem together with its doubly-periodic residue and metric angle-splitting forms.

**Main declarations**

- `TauCeti.cyclicCircleSubgroup_le_iff_circleExp_mem`, `TauCeti.eq_cyclicCircleSubgroup_of_le`, `TauCeti.eq_cyclicCircleSubgroup_six_of_lt_three`, `TauCeti.eq_cyclicCircleSubgroup_six_of_lt_two`, `TauCeti.eq_cyclicCircleSubgroup_four_of_lt_two`, `TauCeti.strictSupergroup_cyclic_of_open_angle_mem`, `TauCeti.strictSupergroup_cyclic_of_angle_split`
- `TauCeti.EuclideanConeSurface.instPathConnectedSpaceSmoothLocus`, `TauCeti.EuclideanConeSurface.exists_int_curvature_eq_of_rotHolonomyGroup_le_cyclic`, `TauCeti.EuclideanConeSurface.exists_meromorphic_divisor_of_rotHolonomyGroup_le_cyclic`, `TauCeti.EuclideanConeSurface.principalDivisor_of_rotHolonomyGroup_le_cyclic`
- `TauCeti.EuclideanConeSurface.holonomy_theorem_torus_two_cone_points`, `TauCeti.EuclideanConeSurface.holonomy_theorem_markedComplexTorus_two_cone_points_residue`

**Literature-linked results**

- *theorem, close match* — Cyclic circle subgroup rigidity, integrality of scaled cone curvatures, principal divisor theorem for cyclic holonomy, and the two-cone-point torus Holonomy Theorem. (8 declarations; Troyanov 1986)

**Sources**: [Troyanov 1986](https://doi.org/10.5169/seals-55079), *Les surfaces euclidiennes à singularités coniques*; [Fay 1973](https://doi.org/10.1007/bfb0060090), *Theta Functions on Riemann Surfaces*


### Metric Geometry, Nonnegative Curvature, and Topology of Planar Convex Body Doubles

`PaperLib.Geometry.EuclideanConeSurface.PlanarDoubleCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/PlanarDoubleCurvature.lean) · 5 public theorems · 3 definitions · 1,430 lines

This module establishes the global metric, curvature, and topological properties of the metric double `PolyhedralSurface.PlanarBodyDouble K₂` obtained by gluing two isometric copies of a compact planar convex body $K_2 \subset \mathbb{R}^2$ along its boundary $\partial K_2$, under standard Lean axioms:

1. **Compactness (`PolyhedralSurface.PlanarBodyDouble.compactSpace`)**:
- `PlanarBodyDouble K₂` is covered by the isometric images of two compact sheets and is therefore compact.
2. **Geodesic structure (`PolyhedralSurface.PlanarBodyDouble.isGeodesicSpace`)**:
- Convexity makes $K_2$ a geodesic space and compactness of $\partial K_2$ gives properness of the seam, so `PaperLib.Metric.MetricGlue.isGeodesicSpace_of_properSpace` yields a geodesic metric.
3. **Nonnegative Alexandrov curvature (`PolyhedralSurface.PlanarBodyDouble.isCBBZeroSpace`, `PolyhedralSurface.PlanarBodyDouble.isAlexandrovZero`)**:
- Using supporting-line reflections across seam-minimizing boundary points, we verify the reverse CN midpoint inequality globally on `PlanarBodyDouble K₂` and deduce `Metric.IsAlexandrovSpace 0 (PlanarBodyDouble K₂)`.
4. **Spherical topology (`PolyhedralSurface.PlanarBodyDouble.homeomorphSphere`)**:
- Radial gauge rescaling identifies $K_2$ with the closed unit disk $\overline{B}(0, 1) \subset \mathbb{R}^2$ preserving $\partial K_2$, and hemisphere lifting produces a homeomorphism `PlanarBodyDouble K₂ ≃ₜ Metric.sphere (0 : EuclideanSpace ℝ (Fin 3)) 1`.

**Main declarations**

- `PolyhedralSurface.PlanarBodyDouble.instMetricSpace`
- `PolyhedralSurface.PlanarBodyDouble.compactSpace`
- `PolyhedralSurface.PlanarBodyDouble.isGeodesicSpace`
- `PolyhedralSurface.PlanarBodyDouble.isCBBZeroSpace`
- `PolyhedralSurface.PlanarBodyDouble.isAlexandrovZero`
- `PolyhedralSurface.PlanarBodyDouble.homeomorphSphere`

**Literature-linked results**

- *theorem, close match* — Intrinsic metric space structure, compactness, geodesic completeness, CBB(0) Alexandrov nonnegative curvature, and topological sphere homeomorphism for metric doubles of planar convex bodies. (6 declarations; Burago, Burago & Ivanov 2001)

**Sources**: [Burago, Burago & Ivanov 2001](https://doi.org/10.1090/gsm/033), *A Course in Metric Geometry*; [Alexandrov 2005](https://doi.org/10.1007/b137434), *Convex Polyhedra*


### Convex Polyhedral Sphere Structure on the Metric Double of a Planar Convex Polytope

`PaperLib.Geometry.EuclideanConeSurface.PlanarDoubleSphere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/PlanarDoubleSphere.lean) · 5 public theorems · 4 definitions · 511 lines

This module packages the metric double `PolyhedralSurface.PlanarBodyDouble K₂` of a full-dimensional planar convex polytope `K₂ : ConvexBody (EuclideanSpace ℝ (Fin 2))` as an intrinsic convex polyhedral sphere (`PolyhedralSurface.ConvexPolyhedralSphere`), under standard Lean axioms:

1. **Intrinsic convex polyhedral sphere (`toConvexPolyhedralSphere`)**:
- Given a strictly positively convex polygon `poly` with `poly.hull ℝ = K₂`, equips `PlanarBodyDouble K₂` with `ConvexPolyhedralSphere.{0}` using the metric, compactness, geodesic, `CBB(0)`, and spherical-topology theorems from `PlanarDoubleCurvature`, local interior/boundary cone charts from `DoubleSectorChart` and `PlanarPolytopePolygon`, and the double-angle Gauss--Bonnet identity `∑ i, (2π - 2θᵢ) = 4π`.
2. **Cone-angle transport (`toConvexPolyhedralSphere_carrier`, `coneAngle_of_isometryEquiv_vertex`, `coneAngle_of_isometryEquiv_nonvertex`)**:
- Evaluates the intrinsic cone angle at vertices (`2θᵢ`) and non-vertices (`2π`) across any global isometry `f : PlanarBodyDouble K₂ ≃ᵢ P`.
3. **Existence for planar convex polytopes (`exists_convexPolyhedralSphere`)**:
- Every planar convex polytope with nonempty interior admits an intrinsic convex polyhedral sphere isometric to `PlanarBodyDouble K₂` whose vertices correspond bijectively to the extreme points of `K₂`.

**Main declarations**

- `PolyhedralSurface.PlanarBodyDouble.toConvexPolyhedralSphere`
- `PolyhedralSurface.PlanarBodyDouble.toConvexPolyhedralSphere_carrier`
- `PolyhedralSurface.PlanarBodyDouble.coneAngle_of_isometryEquiv_vertex`
- `PolyhedralSurface.PlanarBodyDouble.coneAngle_of_isometryEquiv_nonvertex`
- `PolyhedralSurface.PlanarBodyDouble.hasConeSectorAngles_map_isometryEquiv`
- `PolyhedralSurface.PlanarBodyDouble.exists_convexPolyhedralSphere`

**Literature-linked results**

- *theorem, close match* — Vertex and non-vertex cone angle formulas (twice the interior polygon angle at vertices, 2 pi elsewhere) and existence of the intrinsic convex polyhedral sphere structure on planar polytope doubles. (5 declarations; Alexandrov 2005)

**Sources**: [Alexandrov 2005](https://doi.org/10.1007/b137434), *Convex Polyhedra*


### Planar Convex Polytopes as Strictly Positively Convex Polygons and Local Sector Charts

`PaperLib.Geometry.EuclideanConeSurface.PlanarPolytopePolygon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/PlanarPolytopePolygon.lean) · 7 public theorems · 1 definitions · 1,072 lines

This module connects full-dimensional planar convex polytopes (`ConvexBody (EuclideanSpace ℝ (Fin 2))` with `Convex.IsPolytope` and nonempty interior) to strictly positively convex planar polygons (`Polygon.IsStrictlyPosConvex EuclideanGeometry.stdPlaneOrientation`), and establishes their positive orientation, interior-angle bounds, double-curvature Gauss–Bonnet identity, frontier decomposition, and local circular-sector characterizations at vertices and open edges.

**Main declarations**

- `ConvexBody.exists_strictlyPosConvex_polygon_of_isPolytope`: every planar convex polytope with nonempty interior is the convex hull of a strictly positively convex polygon whose vertices enumerate its extreme points in counterclockwise cyclic order.
- `Polygon.IsStrictlyPosConvex.isPositivelyOriented_map_planeToComplexL2`: the complex image of a strictly positively convex planar polygon is positively oriented (`Polygon.IsPositivelyOriented`).
- `Polygon.IsStrictlyPosConvex.interiorAngle_mem_Ioo_pi`: every interior angle of a strictly positively convex planar polygon lies strictly in `(0, π)`.
- `Polygon.IsStrictlyPosConvex.sum_double_curvature_eq_four_pi`: the sum of double-cone vertex curvatures `∑ i, (2π - 2θᵢ)` equals `4π`.
- `Polygon.IsStrictlyPosConvex.exists_vertex_local_wedge`: near each vertex `poly i`, `poly.hull ℝ` coincides with a closed circular sector of opening `θᵢ` anchored at the outgoing edge direction.
- `Polygon.IsStrictlyPosConvex.exists_openEdge_local_halfDisk`: near each open-edge point, `poly.hull ℝ` coincides with a closed half-disk anchored at the edge direction.
- `Polygon.IsStrictlyPosConvex.mem_frontier_hull_iff_vertex_or_openEdge`: a point lies on the frontier of `poly.hull ℝ` iff it is a vertex or lies on an open edge.
- All results are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Cyclic strictly positively convex polygon realization of planar convex polytopes, total doubled curvature 4 pi, local vertex-wedge and edge-half-disk charts, and boundary partition. (6 declarations; Schneider 1993)

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Alexandrov 2005](https://doi.org/10.1007/b137434), *Convex Polyhedra*


### Slit-Glued Degenerating Conical Surfaces and Pinching Coordinates

`PaperLib.Geometry.EuclideanConeSurface.SlitPinching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/SlitPinching.lean) · 22 public theorems · 7 definitions · 809 lines

This module develops the complex pinching coordinates `(ξ, ζ)` and Joukowsky coordinate `q` for cross-glued slit degenerations of conical Riemann surfaces, proves the exact genus-`0` prime-form coordinate convergence identities and the Yamada canonical bimeromorphic remainder identity with quantitative `O(‖ε‖² / d⁴)` estimate, defines the geometric `SlitPinchedFamily` carrier with uniform flat slit charts, global annular collar charts, holomorphic isometric sheet embeddings, and explicit `pinchZOfXi`/`pinchZOfZeta` gluing, derives collar flatness from the collar conformal factor and local flatness near the slit basepoints, and proves marking invariance of off-pinch same-sheet Verlinde potential limits given a limiting marking.

**Main definitions**

- `PaperLib.ConicalSurface.pinchZOfXi`, `PaperLib.ConicalSurface.pinchZetaOfXi`, `PaperLib.ConicalSurface.pinchZOfZeta`, `PaperLib.ConicalSurface.joukowskyQ`, `PaperLib.ConicalSurface.slitSegment`, `PaperLib.ConicalSurface.genusZeroPinchBidiff`: complex pinching coordinates, Euclidean slit segment, and pulled-back genus-`0` squared prime-form bidifferential coefficient.
- `PaperLib.ConicalSurface.SlitPinchedFamily`: cross-glued slit degenerating geometric family of conical Riemann surfaces equipped with uniform flat slit-gluing charts, global annular collar charts, holomorphic isometric sheet embeddings, and canonical `pinchZetaChart` gluing.

**Main results**

- `PaperLib.ConicalSurface.pinchZOfXi_apply`, `PaperLib.ConicalSurface.deriv_pinchZOfXi`, `PaperLib.ConicalSurface.pinchZetaOfXi_apply`, `PaperLib.ConicalSurface.joukowskyQ_apply`, `PaperLib.ConicalSurface.pinchZOfZeta_one`, `PaperLib.ConicalSurface.pinchZOfZeta_neg_one`, `PaperLib.ConicalSurface.pinchZOfZeta_pinchZetaOfXi`, `PaperLib.ConicalSurface.deriv_pinchZOfZeta`, `PaperLib.ConicalSurface.joukowskyQ_pinchZOfZeta`: coordinate evaluation, gluing, and complex derivative identities.
- `PaperLib.ConicalSurface.tendsto_genusZeroPinchBidiff_same_sheet`, `PaperLib.ConicalSurface.tendsto_genusZeroPinchBidiff_cross_sheet`, `PaperLib.ConicalSurface.yamada_slit_bimeromorphic_remainder_bound`: genus-`0` prime-form limits and Yamada canonical bimeromorphic remainder identity and bound.
- `PaperLib.ConicalSurface.SlitPinchedFamily.pinchZetaOfXi_mem_target`, `PaperLib.ConicalSurface.SlitPinchedFamily.pinchZetaOfXi_mem_target_of_norm_lt_half`, `PaperLib.ConicalSurface.SlitPinchedFamily.chartRho_pinchZetaChart_eq_inv_norm_deriv`, `PaperLib.ConicalSurface.SlitPinchedFamily.gaussianCurvature_eq_zero_of_mem_pinchZetaChart`, `PaperLib.ConicalSurface.SlitPinchedFamily.flat_near_P₁`, `PaperLib.ConicalSurface.SlitPinchedFamily.flat_near_P₂`, `PaperLib.ConicalSurface.SlitPinchedFamily.isEmpty_of_gaussianCurvature_ne_zero_left`, `PaperLib.ConicalSurface.SlitPinchedFamily.isEmpty_of_gaussianCurvature_ne_zero_right`, `PaperLib.ConicalSurface.SlitPinchedFamily.tendsto_verlindePhi_embedPlus_of_marking`, `PaperLib.ConicalSurface.SlitPinchedFamily.tendsto_verlindePhi_embedMinus_of_marking`: collar coverage, derivative-norm conformal factor identity, derived collar flatness, local-flatness rigidity near slit basepoints, and marking invariance of off-pinch same-sheet Verlinde potential limits.

**Literature-linked results**

- *theorem, close match* — Exact derivatives and gluing identities of the pinching maps, same-sheet and cross-sheet convergence of the genus-zero canonical bidifferential, Yamada remainder identity and bound, derived collar flatness, and local flatness rigidity. (15 declarations; Fay 1973)
- *theorem, close match* — Marking invariance of off-pinch same-sheet Verlinde potential limits along cross-glued slit-pinched degenerating families. (2 declarations; Fay 1992)

**Sources**: [Fay 1973](https://doi.org/10.1007/bfb0060090), *Theta Functions on Riemann Surfaces*; [Fay 1992](https://doi.org/10.1090/memo/0464), *Kernel functions, analytic torsion, and moduli spaces*


### Spectral and Potential-Theoretic Properties of Conical Riemann Surfaces

`PaperLib.Geometry.EuclideanConeSurface.SpectralPillars` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/EuclideanConeSurface/SpectralPillars.lean) · 16 public theorems · 1 definitions · 1,150 lines

This module proves foundational geometric, potential-theoretic, and spectral properties of conformal conical metrics and marked Riemann surfaces entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`): Troyanov's uniqueness theorem for flat smooth-conical conformal metrics (together with uniqueness of their Friedrichs spectral zeta function and regularized value at `s = 1`), Gauss--Bonnet obstructions and curvature sharpness counterexamples, harmonic-kernel lower bounds for the Friedrichs Laplacian on smooth compact surfaces (including disconnectedness sharpness), cotangent boundary-parameter asymptotics, and genus-`0` `MarkedRiemannSurface` realizations, homothety scaling laws, and positive-genus holomorphic `1`-form nonvanishing.

**Main definitions**

- `PaperLib.ConicalSurface.IsEquiangularPiTetrahedronMetric`: predicate characterizing a flat smooth-conical metric on `OnePoint ℂ` having `4` conical singularities of angle `π`.

**Main results**

- `PaperLib.ConicalSurface.gaussBonnet_flat_genus_one_empty_cones`, `PaperLib.ConicalSurface.not_exists_conicalMetric_of_coneOrder_le_neg_one`, `PaperLib.ConicalSurface.not_exists_genus_zero_two_cone_points_flat_divisor`, `PaperLib.ConicalSurface.isFlatNearCones_of_coneSet_empty`, `PaperLib.ConicalSurface.nonflat_conical_factor_smooth_and_pos_curvature`: flat divisor obstructions and smoothness/flatness sharpness counterexamples.
- `PaperLib.ConicalSurface.troyanov_metric_unique`, `PaperLib.ConicalSurface.troyanov_regZetaOne_unique`: Troyanov uniqueness of smooth-conical flat conformal metrics of prescribed divisor and area, and consequent uniqueness of `spectralZeta` and `regZetaOne`.
- `PaperLib.ConicalSurface.isEquiangularPiTetrahedronMetric_iff`: unfolding characterization of equiangular-`π` tetrahedron metrics on `OnePoint ℂ`.
- `PaperLib.ConicalSurface.one_le_friedrichsLaplacian_eigenMultiplicity_zero_of_coneSet_empty`, `PaperLib.ConicalSurface.two_le_friedrichsLaplacian_eigenMultiplicity_zero_of_isClopen`: harmonic-kernel lower bounds for the Friedrichs Laplacian on compact smooth conformal surfaces and connectedness sharpness via clopen decompositions.
- `PaperLib.ConicalSurface.tendsto_abs_cot_nhdsNE_zero`, `PaperLib.ConicalSurface.exists_sin_ne_zero_cot_eq`: divergence of `|cot α|` as `α → 0` and surjectivity of `cot` on `{α | sin α ≠ 0}`.
- `PaperLib.ConicalSurface.fay_markedRiemannSurface_exists_genus_zero`, `PaperLib.ConicalSurface.markedRiemannSurface_genus_zero_bergman_and_quad_zero`, `PaperLib.ConicalSurface.markedRiemannSurface_verlindePhi_scale`, `PaperLib.ConicalSurface.not_exists_markedRiemannSurface_zero_abelForm`: genus-`0` marked Riemann surface realization, Bergman/Abel vanishing, Verlinde potential homothety scaling, and positive-genus normalized `1`-form nonvanishing.

**Literature-linked results**

- *theorem, exact match* — Unconditional proofs under standard Lean axioms of Troyanov's uniqueness theorem for flat smooth-conical metrics of fixed divisor and area, consequent uniqueness of regularized spectral zeta invariants, and flat Gauss-Bonnet obstructions. (4 declarations; Troyanov 1986)
- *theorem, close match* — Unconditional genus-zero marked Riemann surface realization, vanishing of genus-zero Bergman density and Abel quadratic form, homothety scaling of the Verlinde potential, and positive-genus nonvanishing of normalized holomorphic 1-forms. (4 declarations; Fay 1992)

**Sources**: [Troyanov 1986](https://doi.org/10.5169/seals-55079), *Les surfaces euclidiennes à singularités coniques*; [Fay 1973](https://doi.org/10.1007/bfb0060090), *Theta Functions on Riemann Surfaces*; [Fay 1992](https://doi.org/10.1090/memo/0464), *Kernel functions, analytic torsion, and moduli spaces*


