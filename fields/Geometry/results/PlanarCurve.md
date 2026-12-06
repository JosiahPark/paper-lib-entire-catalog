# Planar Curve

Area `PaperLib.Geometry.PlanarCurve` of DeepMind's PaperLib: 11 modules, 503 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArchimedesParabola` | 78 | Planar Parabolae and Archimedes' Quadrature Characterization |
| `ConvexArcInjectivity` | 14 | Convex-Arc Injectivity Under Finite Self-Intersections and `n`-Convex Closure |
| `ConvexCurve` | 15 | Convex Planar Curves, Self-Adjoint Operator Rigidity, and Strict Perimeter Monotonicity |
| `LatticeTiling` | 43 | Planar Lattice Tilings and Sharp Curve-Tile Intersection Bounds |
| `LegendreCircle` | 17 | Characterizations of Legendre Circles, Degenerate Points, and Astroid Parallels |
| `LegendreCurve` | 74 | Legendre Curves in the Unit Tangent Bundle over the Euclidean Plane |
| `LegendreSupport` | 87 | Closed Unit-Normal Legendre Curves, Support Functions, and Fourier Area Identities |
| `NConvexTiling` | 46 | Planar Matrix Curve-Length Bounds and `n`-Convex Curves |
| `RayCrossing` | 21 | Bounding-Box Enclosure, Real Winding Indicators, and Ray-Crossing Parity |
| `RegularLevelSet` | 21 | Regular Level Sets of `C²` Planar Functions |
| `SupportFunction` | 87 | Support-Parametrized `C²` Strictly Convex Planar Curves |

### Planar Parabolae and Archimedes' Quadrature Characterization

`PaperLib.Geometry.PlanarCurve.ArchimedesParabola` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/ArchimedesParabola.lean) · 78 public theorems · 18 definitions · 1,498 lines

Flags: 5 formalization caveats

This module develops the implicit and branch geometry of nondegenerate planar parabolae together with Archimedes' `4/3` parabolic quadrature theorem and its smooth converse due to Bényi, Szeptycki, and Van Vleck, all proved under standard Lean axioms.

**Main declarations**

- `Geometry.PlanarParabola`: implicit planar parabola `(a x + b y)^2 + c x + d y + e = 0` with nondegeneracy `δ := a d - b c ≠ 0`, invariants `delta`, `eval`, `mem`, `vertexCurvatureRadius`, graph branches `verticalGraph`, `branchDisc`, `branchPlus`, `branchMinus`, `vertexX`, and canonical affine normalization `toStandard`.
- `Geometry.chordLine`, `Geometry.chordSegment`, `Geometry.chordTriangleLower`, `Geometry.chordTriangleSet`, `Geometry.chordSegmentArea`, `Geometry.chordTriangleArea`: planar chord-segment and inscribed chord-triangle regions and their `2`-dimensional Lebesgue areas.
- `Geometry.HasArchimedesPropertyOn`, `Geometry.archimedes_quadrature_of_parabola`, `Geometry.eq_parabola_of_hasArchimedesPropertyOn`, `Geometry.archimedes_parabola_iff`, `Geometry.archimedes_parabola_iff_contDiffOn`, `Geometry.archimedes_parabola_neg_iff`: Archimedes' `3/4` quadrature property, its proof for vertical and tilted parabola branches, and the Bényi–Szeptycki–Van Vleck `C^5` characterization (convex and concave), with concrete positive and negative non-vacuity witnesses.

**Sources**: [Berger 1987](https://doi.org/10.1007/978-3-540-93815-6), *Geometry I*; [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Swain & Dence 1998](https://doi.org/10.1080/0025570x.1998.11996612), *Archimedes' Quadrature of the Parabola Revisited*


### Convex-Arc Injectivity Under Finite Self-Intersections and `n`-Convex Closure

`PaperLib.Geometry.PlanarCurve.ConvexArcInjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/ConvexArcInjectivity.lean) · 14 public theorems · 1 definitions · 668 lines

Topological and geometric properties of `n`-convex planar curves in `EuclideanSpace ℝ (Fin 2)` extending `PaperLib.Geometry.PlanarCurve.NConvexTiling`:

1. **Closure properties of `IsNConvexCurve`**: restriction to closed subintervals (`Geometry.IsNConvexCurve.mono_Icc`), parameter reversal `t ↦ a + b - t` (`Geometry.IsNConvexCurve.reverse`), and postcomposition with invertible affine equivalences (`Geometry.IsNConvexCurve.comp_affineEquiv`).
2. **Injectivity from finite self-intersections**: `Geometry.HasFiniteSelfIntersections`, affine-line containment for empty-interior planar convex sets (`Geometry.frontier_subset_span_of_interior_empty`), and open-interval injectivity of any continuous convex curve arc having only finitely many interior self-intersection pairs (`Geometry.injOn_Ioo_of_isConvexCurveArc_of_hasFiniteSelfIntersections`).
3. **Partition additivity and `n`-convex rectifiability**: subdivision additivity of `curveLength` along strictly increasing partitions (`Geometry.curveLength_domRestrict_partition`) and rectifiability of any `n`-convex planar curve with finitely many self-intersections (`Geometry.isRectifiableCurve_domRestrict_of_isNConvexCurve_of_hasFiniteSelfIntersections`).

**Main declarations**

- `Geometry.IsNConvexCurve.mono_Icc`, `Geometry.IsNConvexCurve.reverse`, `Geometry.IsNConvexCurve.comp_affineEquiv`
- `Geometry.HasFiniteSelfIntersections`, `Geometry.HasFiniteSelfIntersections.mono_Ioo`, `Geometry.HasFiniteSelfIntersections.comp_injective`, `Geometry.hasFiniteSelfIntersections_of_injOn`
- `Geometry.frontier_subset_span_of_interior_empty`, `Geometry.injOn_Ioo_of_isConvexCurveArc_of_hasFiniteSelfIntersections`
- `Geometry.Icc_eq_iUnion_partition`, `Geometry.curveLength_domRestrict_partition`, `Geometry.curveLength_domRestrict_affine_segment`, `Geometry.isRectifiableCurve_domRestrict_of_isNConvexCurve_of_hasFiniteSelfIntersections`

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*


### Convex Planar Curves, Self-Adjoint Operator Rigidity, and Strict Perimeter Monotonicity

`PaperLib.Geometry.PlanarCurve.ConvexCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/ConvexCurve.lean) · 15 public theorems · 2 definitions · 953 lines

This module establishes three foundational results in planar differential and convex geometry:

1. **Self-adjoint operator-norm eigenvector rigidity**: in any real inner product space, a unit vector attaining the operator norm of a bounded operator is an eigenvector, and in dimension `2` its orthogonal complement is an eigenspace of any symmetric operator with smaller-or-equal eigenvalue.
2. **2D Fenchel–Borsuk / turning-curvature convexity theorem**: any `T`-periodic `C²` regular simple closed planar curve `γ : ℝ → ℂ` satisfies `∫₀ᵀ |κ_s| ≥ 2π`, with equality forcing nonnegative signed turning curvature (relative to `TauCeti.Contour.jordanSign`) and convexity of both the open interior `filledHull C \ C` and the closed region `filledHull C`. We also define `Geometry.IsConvexSimpleClosedCurve` with its equivalence API and nontrivial positive and negative witnesses.
3. **Strict perimeter monotonicity for nested convex bodies**: if compact convex sets `K₁, K₂` in a finite-dimensional real inner product space satisfy `(interior K₁).Nonempty`, `K₁ ⊆ interior K₂`, and `0 < μH[1] (frontier K₂) < ∞`, then `μH[1] (frontier K₁) < μH[1] (frontier K₂)`.

**Main declarations**

- `Geometry.isSelfAdjoint_apply_eq_inner_smul_of_norm_eq_abs_inner`
- `Geometry.isSelfAdjoint_apply_orth_eq_inner_smul_of_finrank_two`
- `Geometry.totalAbsCurvature_ge_two_pi`
- `Geometry.sign_mul_angleDeriv_nonneg_of_totalAbsCurvature_eq_two_pi`
- `Geometry.convex_filledHull_sdiff_of_totalAbsCurvature_eq_two_pi`
- `Geometry.convex_filledHull_of_totalAbsCurvature_eq_two_pi`
- `Geometry.IsConvexSimpleClosedCurve`, `Geometry.isConvexSimpleClosedCurve_iff`, `Geometry.isConvexSimpleClosedCurve_sphere`, `Geometry.exists_isConvexSimpleClosedCurve`, `Geometry.exists_isJordanCurve_not_isConvexSimpleClosedCurve`
- `Geometry.hausdorffMeasure_frontier_lt_of_subset_interior`

**Sources**: [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Hopf 2001](https://doi.org/10.1007/978-3-642-40036-0_27), *Über die Drehung der Tangenten und Sehnen ebener Kurven*; [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*


### Planar Lattice Tilings and Sharp Curve-Tile Intersection Bounds

`PaperLib.Geometry.PlanarCurve.LatticeTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/LatticeTiling.lean) · 43 public theorems · 6 definitions · 1,010 lines

Affine planar lattice tilings and sharp curve-tile intersection bounds for `n`-convex curves in `EuclideanSpace ℝ (Fin 2)` on top of `PaperLib.Geometry.PlanarCurve.ConvexArcInjectivity`:

1. **Half-open unit square and affine lattice tiles**: `Geometry.unitHalfOpenSquare`, `Geometry.latticeTile`, `Geometry.latticeTileSet`, and `Geometry.latticeTileIntersectionCount`, with floor-coordinate characterization, disjoint partition of `ℝ²`, Borel measurability, connectedness, exact Lebesgue volume `|det Q| / K^2`, affine pullback reduction to the standard unit grid, finiteness on bounded sets, monotonicity, and finite-union subadditivity.
2. **Coordinate-monotone, convex-arc, and `n`-convex intersection bounds**: the integer-score `+ 3` bound on coordinate-monotone segments (`Geometry.latticeTileIntersectionCount_unit_le_of_coord_monotone`), the `+ 15` bound on continuous injective convex curve arcs (`Geometry.latticeTileIntersectionCount_unit_le_of_isConvexCurveArc`), and the affine `n`-convex bound `√2 * K * L + 15 * n` (`Geometry.latticeTileIntersectionCount_le_of_isNConvexCurve`, with weakened `+ 19 * n + 1` corollary).
3. **Unit-square boundary and concrete witnesses**: the counterclockwise parametrization `Geometry.unitSquareLoop` of `∂([0, 1]²)` and exact linear-image length `2 * (‖A e₀‖ + ‖A e₁‖)` (`Geometry.curveLength_comp_matrix_unitSquareLoop`), `1`-convexity of unit-circle arcs (`Geometry.isNConvexCurve_unitCircleArc`), non-convex-arc witness for the full sine period (`Geometry.not_isConvexCurveArc_sinWave`), and exact `2K + 1` tile count on the translated diagonal (`Geometry.latticeTileIntersectionCount_translatedDiagonal`) witnessing sharpness of the leading factor `√2`.

**Main declarations**

- `Geometry.unitHalfOpenSquare`, `Geometry.latticeTile`, `Geometry.latticeTileSet`, `Geometry.latticeTileIntersectionCount`, `Geometry.mem_latticeTile_iff`, `Geometry.pairwise_disjoint_latticeTile`, `Geometry.iUnion_latticeTile_eq_univ`, `Geometry.existsUnique_mem_latticeTile`, `Geometry.measurableSet_latticeTile`, `Geometry.isConnected_latticeTile`, `Geometry.latticeTile_nonempty`, `Geometry.convex_latticeTile`, `Geometry.volume_latticeTile`, `Geometry.latticeTileSet_eq_unit_zero`, `Geometry.finite_latticeTileSet_of_isBounded`
- `Geometry.latticeTileIntersectionCount_unit_le_of_coord_monotone`, `Geometry.latticeTileIntersectionCount_unit_le_of_isConvexCurveArc`, `Geometry.latticeTileIntersectionCount_le_of_isNConvexCurve`, `Geometry.latticeTileIntersectionCount_le_of_isNConvexCurve_add_nineteen`
- `Geometry.unitSquareLoop`, `Geometry.image_unitSquareLoop_Icc_zero_four`, `Geometry.isNConvexCurve_unitSquareLoop`, `Geometry.curveLength_comp_matrix_unitSquareLoop`, `Geometry.isNConvexCurve_unitCircleArc`, `Geometry.not_isConvexCurveArc_sinWave`, `Geometry.latticeTileIntersectionCount_translatedDiagonal`

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Beck & Robins 2015](https://doi.org/10.1007/978-1-4939-2969-6), *Computing the Continuous Discretely*


### Characterizations of Legendre Circles, Degenerate Points, and Astroid Parallels

`PaperLib.Geometry.PlanarCurve.LegendreCircle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/LegendreCircle.lean) · 17 public theorems · 3 definitions · 544 lines

Rigid geometric and harmonic characterizations of Euclidean circles, degenerate points, and parallel curves of four-cusped astroids among closed unit-normal planar Legendre curves in `EuclideanSpace ℝ (Fin 2)` (following Fukunaga–Takahashi and Li–Wang), built on `PaperLib.Geometry.PlanarCurve.LegendreSupport`: Euclidean circles and constant points (`Geometry.IsLegendreCircle`, `Geometry.IsLegendrePoint`), the harmonic kernel of `g ↦ g + g''`, the four-way `List.TFAE` circle characterization (`Geometry.tfae_isLegendreCircle`) identifying center and signed radius with `Geometry.steinerPoint` and `L / (2π)`, the zero-length point criterion, support functions of trigonometric degree at most two (`Geometry.IsDegreeAtMostTwoSupportFun`, parallel curves of astroids), and explicit regular and cuspidal curve witnesses (`Geometry.unitCircle_witness`, `Geometry.singularAstroid_witness`, `Geometry.non_legendre_and_degree_three_witnesses`).

**Main declarations**

- `Geometry.IsLegendreCircle`, `Geometry.IsLegendrePoint`, `Geometry.eq_mul_cos_add_mul_sin_of_add_deriv_deriv_eq_zero`, `Geometry.eq_steinerPoint_and_radius_of_eq_add_smul_unitOuterNormal`
- `Geometry.tfae_isLegendreCircle`, `Geometry.isLegendreCircle_iff_eq_steinerPoint_add_smul`, `Geometry.isLegendreCircle_iff_exists_first_harmonic_supportFun`, `Geometry.isLegendreCircle_iff_legendreCurvatureBeta_eq_const`, `Geometry.isLegendreCircle_and_algebraicLength_eq_zero_iff_isLegendrePoint`
- `Geometry.IsDegreeAtMostTwoSupportFun`, `Geometry.isDegreeAtMostTwoSupportFun_iff_add_deriv_deriv`
- `Geometry.unitCircle_witness`, `Geometry.singularAstroid_witness`, `Geometry.non_legendre_and_degree_three_witnesses`

**Sources**: [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Groemer 1996](https://doi.org/10.1017/cbo9780511530005), *Geometric Applications of Fourier Series and Spherical Harmonics*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Fukunaga & Takahashi 2013](https://doi.org/10.1007/s00022-013-0162-6), *Existence and uniqueness for Legendre curves*; [Fukunaga & Takahashi 2014](https://doi.org/10.5427/jsing.2014.10f), *Evolutes of fronts in the Euclidean plane*


### Legendre Curves in the Unit Tangent Bundle over the Euclidean Plane

`PaperLib.Geometry.PlanarCurve.LegendreCurve` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/LegendreCurve.lean) · 74 public theorems · 13 definitions · 1,423 lines

Differential geometry of smooth Legendre curves `(γ, ν) : I → ℝ² × S¹` in the unit tangent bundle `STℝ²` over the oriented Euclidean plane `EuclideanSpace ℝ (Fin 2)` (Fukunaga and Takahashi, *J. Geom.* 104 (2013), 297–307; Nakatsuyama and Takahashi, *Bull. Braz. Math. Soc. (N.S.)* 55 (2024), Paper No. 35):

1. **Planar quarter-turn and rotation isometries**: counterclockwise `π / 2` rotation `Geometry.rot90` and angle-`θ` proper rotation `Geometry.rotAngle θ` on `EuclideanSpace ℝ (Fin 2)`, orthonormal frame decomposition `w = ⟪w, u⟫ u + ⟪w, rot90 u⟫ rot90 u`, and differentiation rules.
2. **Legendre curves, moving normal, and Legendre curvatures**: `Geometry.IsLegendreCurveOn`, moving normal `Geometry.legendreMovingNormal ν t = rot90 (ν t)`, and the pair of Legendre curvatures `(ℓ, β)` (`Geometry.legendreCurvatureLOn`, `Geometry.legendreCurvatureBetaOn`, and open-domain versions `Geometry.legendreCurvatureL`, `Geometry.legendreCurvatureBeta`).
3. **Frenet-type equations and smoothness**: on any nontrivial convex interval `I ⊆ ℝ`, `ν' = ℓ • μ`, `μ' = -ℓ • ν`, and `γ' = β • μ`, with `ℓ, β ∈ C^∞(I)`.
4. **Legendre immersions, frontals, and wave fronts**: `Geometry.IsLegendreImmersionOn`, `Geometry.IsFrontalOn`, and `Geometry.IsFrontOn`, characterizing Legendre immersions by `(ℓ(t), β(t)) ≠ (0, 0)` and singular points of `γ` by `β(t) = 0`.
5. **Fundamental Existence and Uniqueness Theorems**: explicit integral realization of any smooth pair `(ℓ, β)` on a nontrivial convex interval (`Geometry.exists_isLegendreCurveOn_of_contDiffOn`) and classification up to constant proper Euclidean rigid motions (`Geometry.IsLegendreCongruentOn`, `Geometry.isLegendreCongruentOn_iff_curvature_eq`).
6. **Transformation laws**: parameter changes (`IsLegendreCurveOn.comp`), normal reversal and curve negation (`IsLegendreCurveOn.neg_normal`, `IsLegendreCurveOn.neg_curve`), target local diffeomorphisms (`IsLegendreCurveOn.comp_target_diffeomorph`), invertible linear maps (`IsLegendreCurveOn.comp_linear`), and coordinate reflection (`IsLegendreCurveOn.swap_coords`).
7. **Closed Legendre curves and examples**: `Geometry.IsClosedLegendreCurve`, unit circle examples with outward and inward normals, an involute wave front with a cusp singularity, and a non-orthogonal non-example.

**Main declarations**

- `Geometry.rot90`, `Geometry.rot90_def`, `Geometry.rot90_apply_zero`, `Geometry.rot90_apply_one`, `Geometry.rot90_rot90`, `Geometry.inner_rot90_self`, `Geometry.inner_self_rot90`, `Geometry.inner_rot90_rot90`, `Geometry.rot90_orthonormal_frame`, `Geometry.eq_inner_smul_add_rot90`, `Geometry.hasDerivAt_rot90`, `Geometry.hasDerivWithinAt_rot90`, `Geometry.deriv_rot90`, `Geometry.derivWithin_rot90`, `Geometry.contDiffOn_rot90`.
- `Geometry.rotAngle`, `Geometry.rotAngle_def`, `Geometry.rotAngle_apply_zero`, `Geometry.rotAngle_apply_one`, `Geometry.rotAngle_zero`, `Geometry.rotAngle_add`, `Geometry.rotAngle_symm`, `Geometry.rotAngle_comm_rot90`.
- `Geometry.IsLegendreCurveOn`, `Geometry.isLegendreCurveOn_def`, `Geometry.IsLegendreCurveOn.mono`, `Geometry.IsLegendreCurveOn.deriv_inner_normal_eq_zero`.
- `Geometry.legendreMovingNormal`, `Geometry.legendreCurvatureLOn`, `Geometry.legendreCurvatureBetaOn`, `Geometry.legendreCurvatureL`, `Geometry.legendreCurvatureBeta`.
- `Geometry.IsLegendreCurveOn.derivWithin_normal_eq`, `Geometry.IsLegendreCurveOn.derivWithin_movingNormal_eq`, `Geometry.IsLegendreCurveOn.derivWithin_curve_eq`, `Geometry.IsLegendreCurveOn.contDiffOn_legendreCurvatureLOn`, `Geometry.IsLegendreCurveOn.contDiffOn_legendreCurvatureBetaOn`.
- `Geometry.IsLegendreImmersionOn`, `Geometry.IsFrontalOn`, `Geometry.IsFrontOn`, `Geometry.IsLegendreCurveOn.isLegendreImmersionOn_iff`, `Geometry.IsLegendreCurveOn.derivWithin_curve_eq_zero_iff`.
- `Geometry.exists_isLegendreCurveOn_of_contDiffOn`, `Geometry.IsLegendreCongruentOn`, `Geometry.isLegendreCongruentOn_iff_curvature_eq`.
- `Geometry.IsLegendreCurveOn.comp`, `Geometry.IsLegendreCurveOn.neg_normal`, `Geometry.IsLegendreCurveOn.neg_curve`, `Geometry.IsLegendreCurveOn.comp_target_diffeomorph`, `Geometry.IsLegendreCurveOn.comp_linear`, `Geometry.IsLegendreCurveOn.swap_coords`.
- `Geometry.IsClosedLegendreCurve`.

**Sources**: [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Fukunaga & Takahashi 2013](https://doi.org/10.1007/s00022-013-0162-6), *Existence and uniqueness for Legendre curves*; [Fukunaga & Takahashi 2014](https://doi.org/10.5427/jsing.2014.10f), *Evolutes of fronts in the Euclidean plane*; [Honda & Takahashi 2016](https://doi.org/10.1515/advgeom-2015-0035), *Framed curves in the Euclidean space*


### Closed Unit-Normal Legendre Curves, Support Functions, and Fourier Area Identities

`PaperLib.Geometry.PlanarCurve.LegendreSupport` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/LegendreSupport.lean) · 87 public theorems · 11 definitions · 1,090 lines

Support-function and Fourier-analytic geometry for closed planar Legendre curves in unit-speed normal gauge (`ν = Geometry.unitOuterNormal`, `ℓ ≡ 1`) in `EuclideanSpace ℝ (Fin 2)` (following Fukunaga–Takahashi and Li–Wang), built directly on the canonical planar curve carriers `Geometry.rot90`, `Geometry.unitOuterNormal`, `Geometry.unitTangent`, `Geometry.legendreMovingNormal`, `Geometry.legendreCurvatureL`, `Geometry.legendreCurvatureBeta`, and `Geometry.IsLegendreCurveOn`:

1. Whole-line bridge lemmas connecting the canonical unit circle frame `(unitOuterNormal, unitTangent)` with `rot90` and `IsLegendreCurveOn · · Set.univ`, together with chain-rule transformation laws for `legendreCurvatureL` and `legendreCurvatureBeta`.
2. `ℓ`-convex Legendre curves (`Geometry.IsEllConvexLegendreCurve`) and unit-`ℓ` gauge normalization under orientation-preserving reparametrization.
3. Closed unit-normal Legendre curves (`Geometry.IsClosedUnitLegendreCurve`), the bijection with smooth `2π`-periodic support functions (`Geometry.legendreSupportFun`, `Geometry.curveOfSupportFun`), and the variation-of-parameters periodic closure criterion for `β = p + p''`.
4. Algebraic length and algebraic area (`Geometry.algebraicLength`, `Geometry.algebraicArea`), Steiner point centering (`Geometry.steinerPoint`, `Geometry.centeredSupportFun`), and the Fourier–Parseval series representation of algebraic area (`Geometry.hasSum_algebraicArea`).

**Main declarations**

- `Geometry.contDiff_unitOuterNormal`, `Geometry.contDiff_unitTangent`, `Geometry.periodic_unitOuterNormal`, `Geometry.periodic_unitTangent`, `Geometry.range_unitOuterNormal`, `Geometry.range_add_smul_unitOuterNormal`, `Geometry.rot90_unitOuterNormal`, `Geometry.legendreMovingNormal_unitOuterNormal`, `Geometry.legendreCurvatureL_unitOuterNormal`
- `Geometry.isLegendreCurveOn_univ_iff`, `Geometry.IsLegendreCurveOn.deriv_normal_univ`, `Geometry.IsLegendreCurveOn.deriv_movingNormal_univ`, `Geometry.IsLegendreCurveOn.deriv_curve_univ`, `Geometry.legendreCurvatureL_comp`, `Geometry.legendreCurvatureBeta_comp`
- `Geometry.IsEllConvexLegendreCurve`, `Geometry.IsEllConvexLegendreCurve.comp_of_deriv_pos`, `Geometry.IsEllConvexLegendreCurve.legendreCurvatureL_comp_eq_one_of_deriv_eq_inv`
- `Geometry.IsClosedUnitLegendreCurve`, `Geometry.legendreSupportFun`, `Geometry.curveOfSupportFun`, `Geometry.curveOfSupportFun_legendreSupportFun`, `Geometry.legendreCurvatureBeta_eq_supportFun_add_deriv_deriv`, `Geometry.isClosedUnitLegendreCurve_curveOfSupportFun`
- `Geometry.exists_periodic_supportFun_iff_integral_cos_sin_eq_zero`, `Geometry.exists_isClosedUnitLegendreCurve_with_legendreCurvatureBeta_iff`
- `Geometry.algebraicLength`, `Geometry.algebraicArea`, `Geometry.steinerPoint`, `Geometry.centeredSupportFun`, `Geometry.supportMean`, `Geometry.supportCosCoeff`, `Geometry.supportSinCoeff`, `Geometry.hasSum_algebraicArea_curveOfSupportFun`, `Geometry.hasSum_algebraicArea`

**Sources**: [Groemer 1996](https://doi.org/10.1017/cbo9780511530005), *Geometric Applications of Fourier Series and Spherical Harmonics*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Fukunaga & Takahashi 2013](https://doi.org/10.1007/s00022-013-0162-6), *Existence and uniqueness for Legendre curves*; [Fukunaga & Takahashi 2014](https://doi.org/10.5427/jsing.2014.10f), *Evolutes of fronts in the Euclidean plane*


### Planar Matrix Curve-Length Bounds and `n`-Convex Curves

`PaperLib.Geometry.PlanarCurve.NConvexTiling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/NConvexTiling.lean) · 46 public theorems · 3 definitions · 1,467 lines

Quantitative planar rectifiability and convexity infrastructure in `EuclideanSpace ℝ (Fin 2)` on top of `PaperLib.Topology.EMetricSpace.RectifiableCurve`:

1. **Planar matrix curve-length bounds**: Frobenius determinant and operator-norm bounds, curve-length and `1`-Hausdorff measure bounds for linear and orthogonal-column maps, and exact rank-1 Hausdorff trace and parametric length relations.
2. **`n`-convex planar curves**: `Geometry.IsConvexCurveArc` and `Geometry.IsNConvexCurve` with affine/linear invariance, concatenation, and epigraph/hypograph `1`-convexity.
3. **Coordinate monotonicity on convex arcs**: subdivision of a continuous injective convex arc into at most `5` subintervals on which both Cartesian coordinates are monotone, giving rectifiability.

**Main declarations**

- `Geometry.sqrt_two_mul_abs_det_le_frobeniusNorm`, `Geometry.norm_toEuclideanLin_apply_le_frobeniusNorm`, `Geometry.curveLength_comp_matrix_le_frobeniusNorm`, `Geometry.curveLength_comp_matrix_orthogonal`, `Geometry.hausdorffMeasure_image_matrix_orthogonal`, `Geometry.toReal_hausdorffMeasure_image_matrix_rankOne`, `Geometry.projLength_le_curveLength_comp_matrix_rankOne`, `Geometry.curveLength_comp_matrix_rankOne_eq_of_monotoneOn`, `Geometry.curveLength_comp_matrix_rankOne_eq_of_antitoneOn`
- `Geometry.IsConvexCurveArc`, `Geometry.IsNConvexCurve`, `Geometry.isNConvexCurve_one_of_convexOn`, `Geometry.isNConvexCurve_one_of_concaveOn`, `Geometry.isNConvexCurve_one_swap_of_convexOn`, `Geometry.isNConvexCurve_one_swap_of_concaveOn`
- `Geometry.exists_subdivision_coord_monotone_of_isConvexCurveArc`, `Geometry.isRectifiableCurve_domRestrict_of_isConvexCurveArc`

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Simon 2011](https://doi.org/10.1017/cbo9780511910135), *Convexity: An Analytic Viewpoint*


### Bounding-Box Enclosure, Real Winding Indicators, and Ray-Crossing Parity

`PaperLib.Geometry.PlanarCurve.RayCrossing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/RayCrossing.lean) · 21 public theorems · 2 definitions · 802 lines

This module provides reusable planar-curve topology and contour infrastructure for indicator functions of Jordan domains `Ω = filledHull C \ C` in `ℂ`:

1. **Bounding-box enclosure**: if a nonempty set `C ⊆ ℂ` is contained in an axis-aligned rectangle `Icc x₀ x₁ ×ℂ Icc y₀ y₁`, then `filledHull C ⊆ Icc x₀ x₁ ×ℂ Icc y₀ y₁`, and any closed piecewise-`C¹` curve in `Icc x₀ x₁ ×ℂ Icc y₀ y₁` has winding number `0` outside the box.
2. **Real winding indicator**: `Geometry.realWindingNumber` packages the real integral `(1 / (2 * π)) * ∫ t in a..b, realWindingIntegrand (γ t - z) (deriv γ t)`, which agrees with `TauCeti.Contour.windingNumber γ a b z` on closed piecewise-`C¹` curves avoiding `z`; `Geometry.signedWindingIndicator` multiplies by `TauCeti.Contour.jordanSign γ a b`, giving the orientation-independent indicator `1` on `filledHull C \ C` and `0` outside `filledHull C`.
3. **Ray-crossing parity**: `Geometry.mem_filledHull_sdiff_xor_odd_of_segment` proves by induction on a finite set of transverse crossing parameters `S` that a straight segment entering from outside `filledHull C` and ending off `C` lands in the interior `filledHull C \ C` if and only if `Odd S.card`. Specializations to downward vertical and leftward horizontal rays, together with a one-sided derivative transversality bridge and circle witnesses, are included.

**Main declarations**

- `Geometry.filledHull_subset_reProdIm`
- `Geometry.notMem_filledHull_of_notMem_reProdIm`
- `Geometry.windingNumber_eq_zero_of_notMem_reProdIm`
- `Geometry.realWindingNumber`, `Geometry.signedWindingIndicator`
- `Geometry.realWindingNumber_eq_windingNumber_re`
- `Geometry.realWindingNumber_eq_jordanSign_of_mem_filledHull_sdiff`
- `Geometry.realWindingNumber_eq_zero_of_notMem_filledHull`
- `Geometry.signedWindingIndicator_eq_one_iff_mem_filledHull_sdiff`
- `Geometry.mem_filledHull_sdiff_xor_odd_of_segment`
- `Geometry.mem_filledHull_sdiff_iff_odd_of_downwardSegment`
- `Geometry.mem_filledHull_sdiff_iff_odd_of_leftwardSegment`
- `Geometry.mem_closure_inter_lt_and_gt_of_hasDerivWithinAt`
- `Geometry.signedWindingIndicator_circleMap_center`
- `Geometry.exists_odd_nonTransverse_segment_notMem_filledHull`

**Sources**: [O'Rourke 1998](https://doi.org/10.1017/cbo9780511804120), *Computational Geometry in C*; [de Berg, Cheong, van Kreveld & Overmars 2008](https://doi.org/10.1007/978-3-540-77974-2), *Computational Geometry: Algorithms and Applications*; [Hatcher 2001](https://openalex.org/W3040586665), *Algebraic Topology*; [Hormann & Agathos 2001](https://doi.org/10.1016/s0925-7721(01)00012-8), *The point in polygon problem for arbitrary polygons*


### Regular Level Sets of `C²` Planar Functions

`PaperLib.Geometry.PlanarCurve.RegularLevelSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/RegularLevelSet.lean) · 21 public theorems · 2 definitions · 1,151 lines

Flags: 1 formalization caveat

For a `C²` function `f : ℂ → ℝ` on a bounded open set `M ⊆ ℂ` extending continuously to `closure M` and vanishing on `frontier M`, every nonzero regular value `c` has compact level set `M ∩ f ⁻¹' {c}` decomposing into finitely many pairwise disjoint `C²` periodic simple closed integral curves of the Hamiltonian tangent field `z ↦ I * gradient f z`.

**Main declarations**

- `Geometry.hamField`: the Hamiltonian tangent field `I * gradient f z` on `ℂ`.
- `Geometry.unitTan`: the unit tangent field `(‖gradient f z‖⁻¹ : ℝ) • hamField f z`.
- `Geometry.contDiffOn_hamField`: `hamField f` is `C¹` on an open set where `f` is `C²`.
- `Geometry.abs_angleDeriv_deriv_eq_hessian`: curvature–Hessian identity for any `C²` regular curve locally contained in a level set of `f`.
- `Geometry.angleDeriv_deriv_eq_hessian_of_hamField` and `Geometry.abs_angleDeriv_deriv_eq_hessian_of_hamField`: signed and unsigned curvature–Hessian identities along an integral curve of `hamField f`.
- `Geometry.abs_angleDeriv_deriv_le_hessian_norm`: operator-norm curvature bound.
- `Geometry.isCompact_inter_preimage_singleton`: compactness of `M ∩ f ⁻¹' {c}` for `c ≠ 0`.
- `Geometry.exists_regularLevelSet_decomp`: decomposition of a compact regular level set into finitely many pairwise disjoint `C²` periodic simple closed Hamiltonian orbits.
- `Geometry.numCurves_eq_natCard_connectedComponents`: the curve count equals the number of connected components of `M ∩ f ⁻¹' {c}`.
- `Geometry.sum_lintegral_abs_angleDeriv_eq_lintegral_levelSet`: area-formula equality between the total absolute turning integral along the orbits and the `1`-dimensional Hausdorff integral of `|⟪Hess f (unitTan f), unitTan f⟫| / ‖∇ f‖`.
- `Geometry.two_pi_mul_card_le_lintegral_levelSet`: `2π` times the component count is bounded by the curvature Hausdorff integral over `M ∩ f ⁻¹' {c}`.
- `Geometry.two_pi_mul_card_le_lintegral_hessian_norm`: operator-norm form of the component bound.
- `Geometry.eventually_two_le_connectedComponents_of_not_isPreconnected`: local persistence of having at least two connected components near a regular value.

**Sources**: [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Hirsch 1976](https://doi.org/10.1007/978-1-4684-9449-5), *Differential Topology*; [Evans & Gariepy 2025](https://doi.org/10.1201/9781003583004), *Measure Theory and Fine Properties of Functions*; [Hopf 2001](https://doi.org/10.1007/978-3-642-40036-0_27), *Über die Drehung der Tangenten und Sehnen ebener Kurven*; [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*


### Support-Parametrized `C²` Strictly Convex Planar Curves

`PaperLib.Geometry.PlanarCurve.SupportFunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/PlanarCurve/SupportFunction.lean) · 87 public theorems · 15 definitions · 1,466 lines

This module develops the support-function differential geometry of `C²` strictly convex closed planar curves in `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `Geometry.unitOuterNormal`, `Geometry.unitTangent`: planar unit outer normal and tangent frame.
- `Geometry.SupportConvexCurve`: `C²` strictly convex closed planar curve parametrized by its support function `h`.
- `Geometry.SupportConvexCurve.hasDerivAt_point`, `Geometry.SupportConvexCurve.inner_point_unitOuterNormal_le`, `Geometry.SupportConvexCurve.point_injOn`, `Geometry.SupportConvexCurve.sSup_inner_body_eq_h`: support-curve differential calculus.
- `Geometry.SupportConvexCurve.isCentrallySymmetric_iff_point_add_pi_eq_neg`, `Geometry.SupportConvexCurve.isCentrallySymmetric_iff_neg_mem_body`, `Geometry.SupportConvexCurve.isCircle_iff_exists_affine_trig`: symmetry and circle criteria.
- `Geometry.SupportConvexCurve.perimeter_eq_integral_norm_deriv`, `Geometry.SupportConvexCurve.area_eq_half_integral_cross`, `Geometry.SupportConvexCurve.perimeter_pos`, `Geometry.SupportConvexCurve.area_pos`: perimeter and area identities.
- `Geometry.SupportConvexCurve.body_subset_rollingDisk`, `Geometry.SupportConvexCurve.diameter_le_two_div_minCurvature`: Blaschke's rolling disk theorem and diameter bound.
- `Geometry.SupportConvexCurve.isoperimetric_defect_nonneg`, `Geometry.SupportConvexCurve.isoperimetric_defect_eq_zero_iff_isCircle`, `Geometry.SupportConvexCurve.isoperimetric_defect_le_two_pi_mul_integral_deriv_sq`: planar isoperimetric inequality and equality characterization via Wirtinger's inequality.
- `Geometry.SupportConvexCurve.circle`, `Geometry.SupportConvexCurve.ellipse`: concrete circle and ellipse witnesses.

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Groemer 1996](https://doi.org/10.1017/cbo9780511530005), *Geometric Applications of Fourier Series and Spherical Harmonics*; [Banchoff & Lovett 2016](https://doi.org/10.1201/b18913), *Differential Geometry of Curves and Surfaces*; [Osserman 1978](https://doi.org/10.1090/s0002-9904-1978-14553-4), *The isoperimetric inequality*


