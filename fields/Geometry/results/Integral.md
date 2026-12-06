# Integral

Area `PaperLib.Geometry.Integral` of DeepMind's PaperLib: 28 modules, 1,327 public theorems, 187 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BesicovitchProjection` | 42 | Besicovitch's Planar Projection Theorem, Favard Characterization, and the Cantor Carpet |
| `BuffonNeedle` | 32 | Buffon's Needle Kinematic Identity and Disk Conditional Hitting Probabilities |
| `Crofton3D` | 25 | Three-Dimensional Surface Area, Mean Curvature Integral, and Crofton Formulas |
| `Crofton3DPerimeter` | 5 | Three-Dimensional Plane-Slice Perimeter Crofton Formula |
| `DirectionalProjection` | 116 | Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings |
| `DiskEulerBound` | 9 | Kendall's Linear Euler--Poincaré Bound for Hadwiger's Valuation on Disk Unions |
| `FavardLength` | 91 | Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity |
| `FavardThickening` | 49 | Metric Thickenings, Disk-Union Dilation, Vanishing Criteria, and Hausdorff Line Projections |
| `GeodesicXRayTransform/AttenuatedOperator` | 32 | Attenuated Geodesic X-Ray Operators, Smooth Attenuations, and $L^\infty$ Uniqueness |
| `GeodesicXRayTransform/Basic` | 88 | Geodesic Calculus, Strictly Convex Boundary Domains, Foliations, and Simple Domains |
| `GeodesicXRayTransform/EuclideanBall` | 43 | Unit-Thickness Slab Ray Bundle, Santaló Validity, and X-Ray Injectivity on Euclidean Balls |
| `GeodesicXRayTransform/EuclideanDomain` | 37 | Shifted Squared Norms, Convex Foliations, and Simple Domains in Euclidean Space |
| `GeodesicXRayTransform/FourierSlice` | 25 | Parallel Line X-Ray Projection and the Hyperplane Fourier Slice Theorem |
| `GeodesicXRayTransform/GaugeEquivalence` | 47 | Isotropic Attenuation Calculus, Exact-Potential Gauge Equivalence, and Anisotropic Uniqueness |
| `GeodesicXRayTransform/Santalo` | 44 | Geodesic Ray Bundles, Liouville Integrals, and Santaló's Formula |
| `HadwigerEuler` | 135 | Hadwiger Euler Characteristic on the 1D and 2D Convex Rings |
| `HadwigerEuler3D` | 36 | Hadwiger Euler Characteristic on the 3D Convex Ring |
| `HadwigerValuation` | 62 | Crofton Perimeter, Unit-Square Grid Telescoping, and Hadwiger Valuation Witnesses |
| `IntersectingLines3D` | 12 | Three-Dimensional Intersecting-Lines Kinematic Identity |
| `IntervalUnion` | 15 | Symmetric Interval-Union Dilation on the Real Line |
| `KinematicJacobian3D` | 13 | Three-Dimensional Blaschke–Santaló Kinematic Jacobians |
| `KinematicMeasure` | 108 | Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure |
| `KinematicMeasure3D` | 47 | Three-Dimensional Affine Line and Plane Kinematic Measures |
| `MattilaLowerBound` | 47 | Mollified Projection Densities, Truncated Riesz Energy, and Mattila's Favard Lower Bound |
| `MorphometricValuations3D` | 67 | Morphometric Valuations on the 3D Convex Ring |
| `MultiscaleBallTree` | 82 | Multi-Scale Closed-Ball Cantor Trees, Frostman Measures, and Pure $1$-Unrectifiability |
| `PureUnrectifiability` | 13 | One-Dimensional Pure Unrectifiability, Measurable Hulls, and Derivative-Measure Estimates |
| `SectorCollision` | 5 | Empty-Sector Rectifiability and Compact Besicovitch Planar Projection |

### Besicovitch's Planar Projection Theorem, Favard Characterization, and the Cantor Carpet

`PaperLib.Geometry.Integral.BesicovitchProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/BesicovitchProjection.lean) · 42 public theorems · 1 definitions · 693 lines

This module establishes the full **Besicovitch planar projection theorem** for arbitrary (not necessarily Borel measurable) purely $1$-unrectifiable subsets of $\mathbb{C}$ with finite one-dimensional Hausdorff measure, derives the unconditional **Favard-length characterization of pure $1$-unrectifiability** and its Buffon kinematic consequence, deduces vanishing Favard length and level-union decay for annular-separated multi-scale closed-ball trees, and constructs both finite-measure positive-$\mathcal{H}^1$ purely $1$-unrectifiable witnesses and the compact infinite-measure **planar Cantor carpet** $\mathcal{C} \times_{\mathbb{C}} \mathcal{C}$ showing sharpness of the $\mathcal{H}^1(E) < \infty$ hypothesis.

**Main declarations**

- `ae_volume_image_lineProjCoord_eq_zero`, `ae_volume_image_lineProjCoord_eq_zero_real`, `ae_hausdorffMeasure_one_image_lineProj_eq_zero`, `favardLength_eq_zero_of_purelyUnrectifiable`: Besicovitch's planar projection theorem under $\mathcal{H}^1(E) < \infty$.
- `favardLengthENNReal_pos_of_lipschitzWith_inter_pos`, `favardLength_eq_zero_tfae`, `kinematicMeasure_planarLineHitSet_eq_zero_iff_purelyUnrectifiable`: unconditional Favard and kinematic characterizations of pure $1$-unrectifiability.
- `MultiscaleBallTree.favardLength_limitSet_eq_zero`, `MultiscaleBallTree.tendsto_favardLength_levelUnion_zero`: vanishing Favard length and level-union decay for annular-separated multi-scale ball trees in $\mathbb{C}$.
- `MeasureTheory.purelyUnrectifiable_one_reProdIm`, `planarCantorCarpet`, `favardLength_planarCantorCarpet_pos`, `hausdorffMeasure_one_planarCantorCarpet`: null Cartesian products and sharpness of $\mathcal{H}^1(E) < \infty$ via the planar Cantor carpet.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.BesicovitchProjection (Besicovitch's Planar Projection Theorem, Favard Characterization, and the Cantor Carpet). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.BesicovitchProjection (Besicovitch's Planar Projection Theorem, Favard Characterization, and the Cantor Carpet). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.BesicovitchProjection (Besicovitch's Planar Projection Theorem, Favard Characterization, and the Cantor Carpet). (12 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 1985](https://doi.org/10.1017/cbo9780511623738), *The Geometry of Fractal Sets*; [Besicovitch 1938](https://doi.org/10.1007/bf01448943), *On the fundamental geometrical properties of linearly measurable plane sets of points (II)*; [Besicovitch 1939](https://doi.org/10.1007/bf01597361), *On the fundamental geometrical properties of linearly measurable plane sets of points (III)*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*


### Buffon's Needle Kinematic Identity and Disk Conditional Hitting Probabilities

`PaperLib.Geometry.Integral.BuffonNeedle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/BuffonNeedle.lean) · 32 public theorems · 4 definitions · 478 lines

This module bridges the rigid-motion-invariant kinematic measure `OrientedLine.kinematicMeasure` on the planar oriented-line space $\mathcal{L}(\mathbb{R}^2)$ (`OrientedLine (EuclideanSpace ℝ (Fin 2))`) with planar directional projections and Favard length (`favardLengthENNReal`, `favardLength`):

- Planar needle oriented lines `needleOrientedLine` and the oriented-line hitting locus `planarLineHitSet` for subsets $E \subseteq \mathbb{C}$, fundamental-domain membership, orthogonal basepoint and carrier formulas, and nontrivial hitting and non-hitting witnesses on the unit disk.
- Exact pushforward identification of restricted Lebesgue measure $\lambda_1|_{(0, 2\pi]}$ under $\theta \mapsto (\cos\theta, \sin\theta)$ with the unit-circle surface measure `(volume : Measure (EuclideanSpace ℝ (Fin 2))).toSphere`.
- Closedness of `planarLineHitSet K` for compact $K \subseteq \mathbb{C}$, Borel measurability for $\sigma$-compact $E \subseteq \mathbb{C}$, and **Buffon's needle kinematic identity** $\mu_{\mathrm{kin}}(\mathcal{H}(E)) = 2\pi\,\mathrm{Fav}_\infty(E)$ (together with its real-valued counterpart).
- Explicit kinematic measure of closed disks $\overline{B}(c, r)$ and the conditioned probability measure `diskHitCondMeasure` ($r > 0$), proving that a uniform kinematic line meeting $\overline{B}(c, r)$ hits a $\sigma$-compact subset $E \subseteq \overline{B}(c, r)$ with probability $\mathrm{Fav}(E) / (2 r)$ (and $\mathrm{Fav}(E) / 2$ on the closed unit disk).

**Main declarations**

- `needleOrientedLine`, `planarLineHitSet`: planar needle oriented lines and oriented-line hitting loci in `OrientedLine (EuclideanSpace ℝ (Fin 2))`.
- `map_polarUnitVec_restrict_Ioc_eq_toSphere`: angular pushforward formula identifying `(volume.restrict (Set.Ioc 0 (2 * Real.pi))).map` with unit-circle surface measure.
- `needleOrientedLine_mem_kinematicFundDomain`, `orthBase_needleOrientedLine`, `carrier_needleOrientedLine`, `needleOrientedLine_mem_planarLineHitSet_iff`: geometric bridge between `needleOrientedLine` and `orthNeedleLine`.
- `isClosed_planarLineHitSet_of_isCompact`, `measurableSet_planarLineHitSet_of_isSigmaCompact`, `kinematicMeasure_planarLineHitSet`, `kinematicMeasure_real_planarLineHitSet`: incidence measurability and Buffon's needle kinematic identity.
- `kinematicMeasure_planarLineHitSet_closedBall`, `diskHitCondMeasure`, `diskHitCondMeasure_apply`, `isProbabilityMeasure_diskHitCondMeasure`, `diskHitCondMeasure_planarLineHitSet`, `diskHitCondMeasure_real_planarLineHitSet`, `diskHitCondMeasure_unitDisk_planarLineHitSet`, `diskHitCondMeasure_real_unitDisk_planarLineHitSet`: closed-disk kinematic measure and conditional hitting probability formulas.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.BuffonNeedle (Buffon's Needle Kinematic Identity and Disk Conditional Hitting Probabilities). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.BuffonNeedle (Buffon's Needle Kinematic Identity and Disk Conditional Hitting Probabilities). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.BuffonNeedle (Buffon's Needle Kinematic Identity and Disk Conditional Hitting Probabilities). (2 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*; [Nazarov, Peres & Volberg 2010](https://doi.org/10.1090/s1061-0022-2010-01133-6), *The power law for the Buffon needle probability of the four-corner Cantor set*; [Bateman & Volberg 2010](https://doi.org/10.4310/mrl.2010.v17.n5.a12), *An estimate from below for the Buffon needle probability of the four-corner Cantor set*


### Three-Dimensional Surface Area, Mean Curvature Integral, and Crofton Formulas

`PaperLib.Geometry.Integral.Crofton3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/Crofton3D.lean) · 25 public theorems · 2 definitions · 587 lines

Working on three-dimensional convex bodies `K : ConvexBody E3` (`E3 = EuclideanSpace ℝ (Fin 3)`), this module defines three-dimensional surface area `ConvexBody.surfaceArea3D` (`3 * W_1(K)`) and total mean curvature integral `ConvexBody.meanCurvatureIntegral3D` (`3 * W_2(K)`), bridges them to Cauchy projection area, De Giorgi perimeter, and mean radius, and proves the classical three-dimensional line-hitting, chord-length, plane-hitting, and plane-area Crofton formulas.

**Main declarations**

- `ConvexBody.surfaceArea3D`, `ConvexBody.meanCurvatureIntegral3D`: three-dimensional surface area and total mean curvature integral of a convex body in `E3`.
- `ConvexBody.meanCurvatureIntegral3D_eq_four_pi_mul_meanRadius`, `ConvexBody.surfaceArea3D_eq_inv_pi_mul_integral_projArea`, `ConvexBody.surfaceArea3D_eq_perimeter_toReal`: bridges to mean radius, Cauchy directional projection areas, and perimeter.
- `ConvexBody.crofton_line_hit`, `ConvexBody.crofton_line_length`, `ConvexBody.crofton_plane_hit`, `ConvexBody.crofton_plane_area`: three-dimensional Crofton formulas for unoriented lines and planes.
- `ConvexBody.surfaceArea3D_closedBall`, `ConvexBody.meanCurvatureIntegral3D_closedBall`, `ConvexBody.crofton_line_hit_closedBall`, `ConvexBody.crofton_plane_hit_closedBall`: exact evaluations on closed balls.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.Crofton3D (Three-Dimensional Surface Area, Mean Curvature Integral, and Crofton Formulas). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.Crofton3D (Three-Dimensional Surface Area, Mean Curvature Integral, and Crofton Formulas). (10 declarations; Federer 1959; Salvai 2005; Schneider 2014)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Guilfoyle & Klingenberg 2005](https://doi.org/10.1112/s0024610705006605), *An Indefinite Kähler Metric on the Space of Oriented Lines*; [Salvai 2005](https://doi.org/10.1007/s00229-005-0576-z), *On the geometry of the space of oriented lines of Euclidean space*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Three-Dimensional Plane-Slice Perimeter Crofton Formula

`PaperLib.Geometry.Integral.Crofton3DPerimeter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/Crofton3DPerimeter.lean) · 5 public theorems · 0 definitions · 752 lines

Building on `PaperLib.Geometry.Integral.Crofton3D` and the spherical pair Jacobian in `PaperLib.Geometry.Sphere.PairJacobian`, this module proves the equatorial double-integral reduction `IntegralGeometry.integral_toSphere_integral_orth_toSphere` on `S²` and establishes the three-dimensional plane-slice perimeter Crofton formula `ConvexBody.crofton_plane_perimeter`:

**Main declarations**

- `IntegralGeometry.integral_orth_toSphere_eq_integral_equator`: identifies great-circle spherical integration on `S((ℝ v)ᗮ)` with angular integration along `Geometry.Sphere.equatorVec v`.
- `IntegralGeometry.integral_toSphere_integral_orth_toSphere`: averages great-circle integrals over poles `v ∈ S²`, producing `2 * π` times the `S²` surface integral.
- `ConvexBody.crofton_plane_perimeter`: three-dimensional plane-slice perimeter Crofton formula equating `planeIntegral3D (fun E ↦ croftonPerimeter2D E (K ∩ E))` to `(π ^ 2 / 2) * S(K)`.
- `ConvexBody.crofton_plane_perimeter_closedBall`, `ConvexBody.crofton_plane_perimeter_singleton`: exact closed-ball (`2 * π ^ 3 * r ^ 2`) and singleton (`0`) evaluations.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.Crofton3DPerimeter (Three-Dimensional Plane-Slice Perimeter Crofton Formula). (5 declarations; Federer 1959; Salvai 2005; Schneider 2014)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Salvai 2005](https://doi.org/10.1007/s00229-005-0576-z), *On the geometry of the space of oriented lines of Euclidean space*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings

`PaperLib.Geometry.Integral.DirectionalProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/DirectionalProjection.lean) · 116 public theorems · 14 definitions · 911 lines

Planar bridge between $\mathbb{C}$ and `EuclideanSpace ℝ (Fin 2)` (`complexEuclideanEquiv`), polar frames (`polarUnitVec`, `polarOrthVec`), directional projections (`lineProjCoord`, `lineProjCoordCLM`, `lineProj`), orthogonal needle lines (`orthNeedleLine`), open planar cones and sectors (`planarDoubleCone`, `planarTruncatedCone`, `planarUpperSector`) with the $\pi s$ angular measure bound (`volume_setOf_mem_planarDoubleCone_Icc_le`), disk projections, compact intersections, joint $(\theta, t)$-incidence measurability, and metric thickening commutation.

**Main declarations**

- `complexEuclideanEquiv`, `polarUnitVec`, `polarOrthVec`, `polarCoordProjUnit`, `polarCoordProjOrth`: $\mathbb{C} \simeq_{\mathrm{li}} \mathbb{R}^2$ bridge and polar frame.
- `unitDir`, `unitDirLinearIsometryEquiv`, `lineProjCoord`, `lineProjCoordCLM`, `lineProj`, `orthNeedleLine`: directional projections, Parseval identity, and orthogonal needle slices.
- `planarDoubleCone`, `planarTruncatedCone`, `planarUpperSector`, `volume_setOf_mem_planarDoubleCone_Icc_le`: open planar cones/sectors and angular measure bound.
- `image_lineProjCoord_iInter_of_antitone_isCompact`, `isSigmaCompact_cthickening`, `isSigmaCompact_thickening`, `image_lineProjCoord_thickening`, `image_lineProjCoord_cthickening_of_isBounded`, `cthickening_iUnion_closedBall`: compact intersections, joint incidence measurability, and metric thickenings.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DirectionalProjection (Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DirectionalProjection (Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DirectionalProjection (Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DirectionalProjection (Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DirectionalProjection (Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DirectionalProjection (Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DirectionalProjection (Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings). (15 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DirectionalProjection (Planar Directional Projections, Needle Lines, Cones, and Metric Thickenings). (11 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 1985](https://doi.org/10.1017/cbo9780511623738), *The Geometry of Fractal Sets*; [Besicovitch 1938](https://doi.org/10.1007/bf01448943), *On the fundamental geometrical properties of linearly measurable plane sets of points (II)*; [Besicovitch 1939](https://doi.org/10.1007/bf01597361), *On the fundamental geometrical properties of linearly measurable plane sets of points (III)*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*


### Kendall's Linear Euler--Poincaré Bound for Hadwiger's Valuation on Disk Unions

`PaperLib.Geometry.Integral.DiskEulerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/DiskEulerBound.lean) · 9 public theorems · 2 definitions · 1,056 lines

Unconditional (under standard Lean axioms) bridge between `PaperLib.Geometry.Euclidean.DiskUnionEuler`, `PaperLib.Geometry.Euclidean.DelaunayEdges`, and `PaperLib.Geometry.Integral.HadwigerEuler`, proving Kendall's linear Euler--Poincaré bound for Hadwiger's additive valuation `hadwigerEuler` on planar closed-disk unions $L_r(\omega) = \bigcup_{x \in \omega} \overline{B}(x, r) \subset \mathbb{R}^2$:

1. **Left-merge pinch geometry** (`IsLeftMergePinch`): for `r > 0`, any downward jump of `t ↦ sliceEuler (diskUnion r ω) t` generates at least `-leftJump (sliceEuler (diskUnion r ω)) t` distinct collapsing-gap pinch points `(t, y₀)`. Each pinch yields a strict empty-circle Delaunay edge `s(u, v) ∈ delaunayEdges ω`, and convexity of `closedBall u r ∩ closedBall v r` forces injectivity into `delaunayEdges ω`.
2. **Delaunay lower bound** (`neg_card_delaunayEdges_le_hadwigerEuler_diskUnion`): `-((delaunayEdges ω).card : ℤ) ≤ hadwigerEuler (diskUnion r ω)` for all `r : ℝ` and finite `ω ⊂ ℝ²`.
3. **Kendall's linear Euler--Poincaré bound**: unconditionally for every `r : ℝ` and every finite `ω : Finset (EuclideanSpace ℝ (Fin 2))`,
- `hadwigerEuler_diskUnion_le`: `hadwigerEuler (diskUnion r ω) ≤ (ω.card : ℤ)`
- `neg_three_mul_le_hadwigerEuler_diskUnion`: `-(3 * (ω.card : ℤ)) ≤ hadwigerEuler (diskUnion r ω)`
- `abs_hadwigerEuler_diskUnion_le_three_mul`: `|hadwigerEuler (diskUnion r ω)| ≤ 3 * (ω.card : ℤ)`

**Main declarations**

- `hadwigerEuler_diskUnion_empty`, `hadwigerEuler_diskUnion_of_neg`, `hadwigerEuler_diskUnion_zero`, `hadwigerEuler_diskUnion_singleton`
- `neg_card_delaunayEdges_le_hadwigerEuler_diskUnion`, `hadwigerEuler_diskUnion_le`, `neg_three_mul_le_hadwigerEuler_diskUnion`, `abs_hadwigerEuler_diskUnion_le_three_mul`
- `hadwigerEuler_diskUnion_fourDiskRing`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.DiskEulerBound (Kendall's Linear Euler--Poincaré Bound for Hadwiger's Valuation on Disk Unions). (9 declarations; Edelsbrunner 1995; Groemer 1978; Schneider 2014)

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Edelsbrunner 1995](https://doi.org/10.1007/bf02574053), *The union of balls and its dual shape*; [Groemer 1978](https://doi.org/10.2140/pjm.1978.75.397), *On the extension of additive functionals on classes of convex sets*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity

`PaperLib.Geometry.Integral.FavardLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/FavardLength.lean) · 91 public theorems · 3 definitions · 805 lines

Flags: 1 formalization caveat

Extended-real Favard length `favardLengthENNReal` and real-valued Favard length `favardLength` of subsets $E \subseteq \mathbb{C}$, defined by averaging $\theta \mapsto \lambda_1(\pi_\theta(E))$ over $\theta \in [0, \pi]$, together with closed horizontal segments `horizSegment`, angular periodicity, compact upper semicontinuity, $\sigma$-compact measurability, Bochner integral representations, $\mu_H^1$ bounds, subadditivity, rigid-motion invariance, scaling, disk and segment evaluations, and continuity along decreasing compact intersections.

**Main declarations**

- `favardLengthENNReal`, `favardLength`, `horizSegment`: extended-real and real Favard lengths and closed horizontal segments in $\mathbb{C}$.
- `periodic_volume_image_lineProjCoord`, `favardLengthENNReal_eq_lintegral_Ioc`, `favardLengthENNReal_eq_lintegral_Ioo`, `favardLengthENNReal_eq_lintegral_Ioc_add_pi`, `favardLengthENNReal_eq_lintegral_Icc_add_pi`, `favardLengthENNReal_eq_lintegral_Ioc_two_pi`, `favardLengthENNReal_eq_lintegral_Icc_two_pi`: $\pi$-periodicity and interval representations.
- `upperSemicontinuous_volume_image_lineProjCoord_of_isCompact`, `measurable_volume_image_lineProjCoord_of_isCompact`, `measurable_volume_image_lineProjCoord_of_isSigmaCompact`, `favardLengthENNReal_lt_top_of_isBounded`, `integrableOn_volume_real_image_lineProjCoord`, `favardLength_eq_integral_of_isBounded`: regularity, finiteness, and Bochner integral formulas.
- `favardLengthENNReal_le_hausdorffMeasure_one`, `favardLengthENNReal_union_le`, `favardLengthENNReal_biUnion_finset_le`, `favardLengthENNReal_iUnion_le`, `favardLengthENNReal_image_isometryEquiv`, `favardLengthENNReal_image_smul`, `favardLengthENNReal_image_mul_left`: $\mu_H^1$ bound, subadditivity, invariance, and scaling.
- `favardLengthENNReal_closedBall`, `favardLength_closedBall`, `favardLengthENNReal_ball`, `favardLength_ball`, `favardLengthENNReal_horizSegment`, `favardLength_horizSegment`, `favardLengthENNReal_horizSegment_lt_hausdorffMeasure_one`, `tendsto_favardLengthENNReal_iInter_of_antitone_isCompact`, `tendsto_favardLength_iInter_of_antitone_isCompact`: evaluations and compact intersection limits.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardLength (Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardLength (Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardLength (Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardLength (Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardLength (Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardLength (Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardLength (Planar Favard Length: Regularity, Invariance, Evaluations, and Compact Continuity). (1 declaration; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*; [Nazarov, Peres & Volberg 2010](https://doi.org/10.1090/s1061-0022-2010-01133-6), *The power law for the Buffon needle probability of the four-corner Cantor set*; [Bateman & Volberg 2010](https://doi.org/10.4310/mrl.2010.v17.n5.a12), *An estimate from below for the Buffon needle probability of the four-corner Cantor set*


### Metric Thickenings, Disk-Union Dilation, Vanishing Criteria, and Hausdorff Line Projections

`PaperLib.Geometry.Integral.FavardThickening` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/FavardThickening.lean) · 49 public theorems · 0 definitions · 517 lines

Metric-neighborhood, kinematic-conditioning, vanishing, and geometric Hausdorff-projection theory for planar Favard length (`favardLengthENNReal`, `favardLength`): finite closed-disk union $R / r$ dilation and $1 + \varepsilon / r$ thickening bounds, Bochner integral formulas for thickenings, unconditional Crofton identities and closed-disk Buffon bounds, monotone radial continuity as $\varepsilon \to 0^+$, null-projection and neighborhood-decay characterizations of vanishing Favard length, and $1$-dimensional Hausdorff measure formulas along `lineProj`.

**Main declarations**

- `volume_image_lineProjCoord_iUnion_closedBall_le_mul`, `favardLengthENNReal_iUnion_closedBall_le_mul`, `favardLength_iUnion_closedBall_le_mul`, `favardLengthENNReal_cthickening_iUnion_closedBall_le`, `favardLength_cthickening_iUnion_closedBall_le`: finite closed-disk union dilation bounds.
- `favardLength_cthickening_eq_integral_of_isBounded`, `favardLength_thickening_eq_integral_of_isBounded`, `favardLength_cthickening_eq_integral_of_isCompact`, `favardLength_thickening_eq_integral_of_isCompact`: Bochner integral formulas for thickenings.
- `kinematicMeasure_planarLineHitSet_cthickening`, `kinematicMeasure_planarLineHitSet_thickening`, `diskHitCondMeasure_planarLineHitSet_le`, `diskHitCondMeasure_real_planarLineHitSet_le`, `diskHitCondMeasure_real_unitDisk_planarLineHitSet_cthickening_le`, `diskHitCondMeasure_real_unitDisk_planarLineHitSet_thickening_le`: unconditional Crofton identities and closed-disk conditional hitting bounds.
- `tendsto_favardLengthENNReal_cthickening_of_isCompact`, `tendsto_favardLength_cthickening_of_isCompact`, `tendsto_favardLengthENNReal_thickening_of_isCompact`, `tendsto_favardLength_thickening_of_isCompact`, `favardLengthENNReal_eq_zero_iff`, `favardLength_eq_zero_iff`, `tendsto_favardLength_cthickening_zero_iff`, `tendsto_favardLength_thickening_zero_iff`: radial limits and vanishing characterizations.
- `favardLengthENNReal_eq_lintegral_hausdorffMeasure_lineProj`, `favardLengthENNReal_eq_lintegral_hausdorffMeasure_lineProj_two_pi`, `integrableOn_hausdorffMeasure_real_image_lineProj_of_isCompact`, `favardLength_eq_integral_hausdorffMeasure_lineProj_of_isCompact`, `favardLengthENNReal_eq_zero_iff_ae_hausdorffMeasure_lineProj_eq_zero`, `favardLength_eq_zero_iff_ae_hausdorffMeasure_lineProj_eq_zero`: Hausdorff line projections.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardThickening (Metric Thickenings, Disk-Union Dilation, Vanishing Criteria, and Hausdorff Line Projections). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardThickening (Metric Thickenings, Disk-Union Dilation, Vanishing Criteria, and Hausdorff Line Projections). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardThickening (Metric Thickenings, Disk-Union Dilation, Vanishing Criteria, and Hausdorff Line Projections). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.FavardThickening (Metric Thickenings, Disk-Union Dilation, Vanishing Criteria, and Hausdorff Line Projections). (4 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*; [Nazarov, Peres & Volberg 2010](https://doi.org/10.1090/s1061-0022-2010-01133-6), *The power law for the Buffon needle probability of the four-corner Cantor set*; [Bateman & Volberg 2010](https://doi.org/10.4310/mrl.2010.v17.n5.a12), *An estimate from below for the Buffon needle probability of the four-corner Cantor set*


### Attenuated Geodesic X-Ray Operators, Smooth Attenuations, and $L^\infty$ Uniqueness

`PaperLib.Geometry.Integral.GeodesicXRayTransform.AttenuatedOperator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/GeodesicXRayTransform/AttenuatedOperator.lean) · 32 public theorems · 6 definitions · 656 lines

Attenuated geodesic X-ray transforms and $L^\infty$ uniqueness on Santaló geodesic ray bundles:

1. Isotropic scalar lifts `PaperLib.Geometry.Integral.GeodesicXRayTransform.isotropicAttenuation`, optical depth `PaperLib.Geometry.Integral.GeodesicXRayTransform.geodesicOpticalDepth`, and the attenuated geodesic X-ray transform `PaperLib.Geometry.Integral.GeodesicXRayTransform.attenuatedXRayTransform`.
2. Smooth unit-sphere attenuations `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsSmoothSphereAttenuation` and their algebraic closure under constants, addition, negation, real and power-law `(m - 1)` scalar multiples, and isotropic lifts, together with restriction congruence on `unitSphereSet` and raywise / `inwardMeasure`-almost-everywhere linearity.
3. Microlocal kernel smoothness `PaperLib.Geometry.Integral.GeodesicXRayTransform.HasSmoothAttenuatedXRayKernel`, $L^\infty$ injectivity `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsAttenuatedXRayInjective`, difference uniqueness, pointwise vanishing of continuous sources on `closureSet`, and planar positive/negative smoothness witnesses.

**Main declarations**

- All declarations below live in `namespace PaperLib.Geometry.Integral.GeodesicXRayTransform`:
- `isotropicAttenuation`, `geodesicOpticalDepth`, `attenuatedXRayTransform`, `IsSmoothSphereAttenuation`, `integrableOn_chord_of_continuousOn_unitSphere`, `continuousOn_geodesicOpticalDepth_of_active`, `attenuatedXRayTransform_linear_of_active`, `IsSantaloRayBundle.exists_bounded_measurable_ae_eq_of_memLp_top`, `IsSantaloRayBundle.attenuatedXRayTransform_linear_ae`
- `HasSmoothAttenuatedXRayKernel`, `IsAttenuatedXRayInjective`, `IsAttenuatedXRayInjective.hasSmoothAttenuatedXRayKernel`, `IsAttenuatedXRayInjective.ae_eq_of_sub_eq_zero`, `IsAttenuatedXRayInjective.ae_eq_of_ae_eq`, `eqOn_interiorSet_of_ae_eq_zero`, `IsAttenuatedXRayInjective.eqOn_closureSet_of_continuousOn`
- `exists_isSmoothSphereAttenuation_and_not_euclidean2`

**Literature-linked results**

- *theorem, close match* — Algebraic closure of smooth sphere attenuations, measurable optical-depth bounds, and L-infinity uniqueness reductions for attenuated geodesic X-ray operators. (32 declarations; Salo & Uhlmann 2011; Paternain, Salo & Uhlmann 2012; Pestov & Uhlmann 2005)

**Sources**: [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Salo & Uhlmann 2011](https://doi.org/10.4310/jdg/1317758872), *The Attenuated Ray Transform on Simple Surfaces*; [Paternain, Salo & Uhlmann 2012](https://doi.org/10.1007/s00222-012-0432-1), *Tensor tomography on surfaces*; [Pestov & Uhlmann 2005](https://doi.org/10.4007/annals.2005.161.1093), *Two dimensional compact simple Riemannian manifolds are boundary distance rigid*


### Geodesic Calculus, Strictly Convex Boundary Domains, Foliations, and Simple Domains

`PaperLib.Geometry.Integral.GeodesicXRayTransform.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/GeodesicXRayTransform/Basic.lean) · 88 public theorems · 17 definitions · 948 lines

Intrinsic geometric foundations of the geodesic X-ray transform on smooth finite-dimensional Riemannian manifolds:

1. Unit-speed geodesics `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsUnitSpeedGeodesicOn`, first and second derivatives of $C^2$ scalar functions along geodesics via the Riemannian gradient and covariant Hessian, conjugate-free subsets `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsConjugateFreeOn`, and the Cartan–Hadamard nonpositive-sectional-curvature criterion.
2. Phase-space unit-sphere bundle subsets `PaperLib.Geometry.Integral.GeodesicXRayTransform.unitSphereBundleSet`, compactness over compact base sets, set-level non-trapping `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsNonTrappingSet`, and uniform exit-time bounds from $C^2$ functions with strictly positive definite Hessian.
3. Smooth Riemannian boundary domains `PaperLib.Geometry.Integral.GeodesicXRayTransform.RiemannianBoundaryDomain`, incoming, outgoing, and glancing boundary sphere sets, strict boundary convexity `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsStrictConvexBoundaryDomain`, global strictly convex foliations `PaperLib.Geometry.Integral.GeodesicXRayTransform.AdmitsStrictConvexFoliation`, and simple Riemannian domains `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsSimpleRiemannianDomain`.
4. Non-vacuity and non-tautology witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- All declarations below live in `namespace PaperLib.Geometry.Integral.GeodesicXRayTransform`:
- `IsUnitSpeedGeodesicOn`, `derivWithin_comp_geodesic`, `hasDerivWithinAt_derivWithin_comp_geodesic`, `derivWithin_derivWithin_comp_geodesic`, `deriv_deriv_comp_geodesic`, `derivWithin_derivWithin_pos_of_hessian_pos`
- `IsConjugateFreeOn`, `isConjugateFreeOn_of_sectionalCurvature_nonpos`
- `unitSphereBundleSet`, `IsNonTrappingSet`, `isCompact_unitSphereBundleSet`, `isCompact_unitSphereSet`, `isNonTrappingSet_of_hessian_pos`
- `RiemannianBoundaryDomain`, `IsStrictConvexBoundaryDomain`, `IsNonTrappingDomain`, `IsStrictConvexFoliationOn`, `AdmitsStrictConvexFoliation`, `AdmitsStrictConvexFoliation.isNonTrappingDomain`, `IsSimpleRiemannianDomain`
- `exists_unitSpeedGeodesic_and_not_unitSpeedGeodesic_euclidean2`, `exists_isNonTrappingSet_and_not_isNonTrappingSet_euclidean2`

**Literature-linked results**

- *theorem, exact match* — Second-derivative Hessian formula along geodesics, Cartan-Hadamard conjugate-freeness, compactness of unit-sphere bundles, and strict convexity -> non-trapping theorems. (88 declarations; Pestov & Uhlmann 2005; Uhlmann & Vasy 2015; Paternain, Salo & Uhlmann 2012)

**Sources**: [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Lee 2018](https://doi.org/10.1007/978-3-319-91755-9), *Introduction to Riemannian Manifolds*; [Chavel 2006](https://doi.org/10.1017/cbo9780511616822), *Riemannian Geometry*; [Pestov & Uhlmann 2005](https://doi.org/10.4007/annals.2005.161.1093), *Two dimensional compact simple Riemannian manifolds are boundary distance rigid*; [Uhlmann & Vasy 2015](https://doi.org/10.1007/s00222-015-0631-7), *The inverse problem for the local geodesic ray transform*; [Paternain, Salo & Uhlmann 2012](https://doi.org/10.1007/s00222-012-0432-1), *Tensor tomography on surfaces*


### Unit-Thickness Slab Ray Bundle, Santaló Validity, and X-Ray Injectivity on Euclidean Balls

`PaperLib.Geometry.Integral.GeodesicXRayTransform.EuclideanBall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/GeodesicXRayTransform/EuclideanBall.lean) · 43 public theorems · 6 definitions · 933 lines

Canonical transverse slab parametrization, phase-space Santaló validity, and unconditional $L^\infty$ unattenuated X-ray injectivity on open Euclidean balls `Metric.ball (0 : E) r` in finite-dimensional real inner product spaces `E` of dimension `2 ≤ Module.finrank ℝ E`:

1. Half-chord length `PaperLib.Geometry.Integral.GeodesicXRayTransform.euclideanBallHalfChord`, incoming boundary entry point `PaperLib.Geometry.Integral.GeodesicXRayTransform.euclideanBallEntryPoint`, straight-line chord geodesic `PaperLib.Geometry.Integral.GeodesicXRayTransform.euclideanBallChordGeodesic`, exit time `PaperLib.Geometry.Integral.GeodesicXRayTransform.euclideanBallExitTime`, open transverse slab `PaperLib.Geometry.Integral.GeodesicXRayTransform.euclideanBallSlabSet`, and canonical ball ray bundle `PaperLib.Geometry.Integral.GeodesicXRayTransform.euclideanBallRayBundle`.
2. Endpoint and interior chord geometry on `Metric.sphere 0 r` and `Metric.ball 0 r`, boundary-to-boundary validity, and Liouville–Santaló validity `PaperLib.Geometry.Integral.GeodesicXRayTransform.isSantaloRayBundle_euclideanBallRayBundle`.
3. Identification between `PaperLib.Geometry.Integral.GeodesicXRayTransform.parallelXRayProj` of zero-extended ball sources and `PaperLib.Geometry.Integral.GeodesicXRayTransform.attenuatedXRayTransform` at zero attenuation, unconditional $L^\infty$ injectivity (`isAttenuatedXRayInjective_zero_euclideanBallRayBundle`), $L^\infty$ difference uniqueness, continuous-source vanishing on `Metric.closedBall 0 r`, and planar separating witnesses (`exists_euclideanBall_separating_witnesses_euclidean2`) in `namespace PaperLib.Geometry.Integral.GeodesicXRayTransform`.

**Main declarations**

- All declarations below live in `namespace PaperLib.Geometry.Integral.GeodesicXRayTransform`:
- `euclideanBallHalfChord`, `euclideanBallEntryPoint`, `euclideanBallChordGeodesic`, `euclideanBallExitTime`, `euclideanBallSlabSet`, `euclideanBallRayBundle`
- `isBoundaryGeodesicRayBundle_euclideanBallRayBundle`, `isSantaloRayBundle_euclideanBallRayBundle`
- `parallelXRayProj_indicator_ball_of_le`, `parallelXRayProj_indicator_ball_eq_attenuatedXRayTransform`, `isAttenuatedXRayInjective_zero_euclideanBallRayBundle`, `ae_eq_of_unattenuated_euclideanBallRayBundle_ae_eq`, `eqOn_closedBall_of_unattenuated_euclideanBallRayBundle_ae_eq_zero`, `exists_euclideanBall_separating_witnesses_euclidean2`

**Literature-linked results**

- *theorem, close match* — Fubini-Santaló phase-space integration identity on open Euclidean balls and unconditional L-infinity injectivity of the unattenuated Euclidean ball X-ray transform. (43 declarations; Smith, Solmon & Wagner 1977; Krishnan 2009; Uhlmann & Vasy 2015)

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Smith, Solmon & Wagner 1977](https://doi.org/10.1090/s0002-9904-1977-14406-6), *Practical and mathematical aspects of the problem of reconstructing objects from radiographs*; [Krishnan 2009](https://doi.org/10.1007/s00041-009-9061-5), *A Support Theorem for the Geodesic Ray Transform on Functions*; [Uhlmann & Vasy 2015](https://doi.org/10.1007/s00222-015-0631-7), *The inverse problem for the local geodesic ray transform*


### Shifted Squared Norms, Convex Foliations, and Simple Domains in Euclidean Space

`PaperLib.Geometry.Integral.GeodesicXRayTransform.EuclideanDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/GeodesicXRayTransform/EuclideanDomain.lean) · 37 public theorems · 2 definitions · 512 lines

Flat-space geometric calculus for the geodesic X-ray transform on finite-dimensional real inner product spaces `E`:

1. Shifted squared-norm functions `PaperLib.Geometry.Integral.GeodesicXRayTransform.shiftedNormSq x₀ c x = ‖x - x₀‖ ^ 2 - c`, their `C^∞` smoothness, Fréchet derivative, manifold differential `mvfderiv`, Riemannian gradient `mgradient`, constant covariant Hessian `2 * ⟪v, w⟫_ℝ`, strict Hessian positivity on nonzero tangent vectors, and global `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsStrictConvexFoliationOn` properties for `shiftedNormSq x₀ c` and `fun x ↦ ‖x‖ ^ 2`.
2. Affine straight-line velocity formulas, unit-speed geodesics `PaperLib.Geometry.Integral.GeodesicXRayTransform.isUnitSpeedGeodesicOn_add_smul_univ` and `PaperLib.Geometry.Integral.GeodesicXRayTransform.isUnitSpeedGeodesicOn_add_smul_Icc`, and global absence of conjugate points `PaperLib.Geometry.Integral.GeodesicXRayTransform.isConjugateFreeOn_euclidean` for arbitrary subsets `K : Set E`.
3. Global quadratic strictly convex foliations, non-trapping, and simplicity (`IsStrictConvexBoundaryDomain.isSimpleRiemannianDomain_of_convex`) for smooth strictly convex bounded domains in `E`, specialized to Euclidean balls `PaperLib.Geometry.Integral.GeodesicXRayTransform.euclideanBallDomain x₀ R` in dimension `2 ≤ Module.finrank ℝ E`.
4. Positive and negative `IsStrictConvexFoliationOn`, `IsStrictConvexBoundaryDomain`, and `IsSimpleRiemannianDomain` witnesses on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)`.

**Main declarations**

- All declarations below live in `namespace PaperLib.Geometry.Integral.GeodesicXRayTransform`:
- `shiftedNormSq`, `contDiff_shiftedNormSq`, `contMDiff_shiftedNormSq`, `hasFDerivAt_shiftedNormSq`, `fderiv_shiftedNormSq`, `mvfderiv_shiftedNormSq_apply`, `fromTangentSpace_mgradient_shiftedNormSq`, `hessian_shiftedNormSq`, `hessian_shiftedNormSq_self_pos`, `hessian_norm_sq_model_space`, `isStrictConvexFoliationOn_shiftedNormSq`, `isStrictConvexFoliationOn_norm_sq`
- `fromTangentSpace_curveVelocity_add_smul`, `isUnitSpeedGeodesicOn_add_smul_univ`, `isUnitSpeedGeodesicOn_add_smul_Icc`, `isConjugateFreeOn_euclidean`
- `IsStrictConvexBoundaryDomain.admitsStrictConvexFoliation_euclidean`, `IsStrictConvexBoundaryDomain.isNonTrappingDomain_euclidean`, `IsStrictConvexBoundaryDomain.isSimpleRiemannianDomain_of_convex`
- `euclideanBallDomain`, `euclideanBallDomain_closureSet`, `euclideanBallDomain_boundarySet`, `isStrictConvexBoundaryDomain_euclideanBallDomain`, `admitsStrictConvexFoliation_euclideanBallDomain`, `isSimpleRiemannianDomain_euclideanBallDomain`
- `exists_isStrictConvexFoliationOn_and_not_euclidean2`, `exists_isStrictConvexFoliationOn_and_not_euclidean3`, `not_isStrictConvexBoundaryDomain_empty_euclidean2`

**Literature-linked results**

- *theorem, close match* — Constant covariant Hessian 2&lt;v,w> of shifted squared norms, global strict convex foliation property on inner product spaces, and simplicity of strictly convex bounded Euclidean domains. (37 declarations; Uhlmann & Vasy 2015; Pestov & Uhlmann 2005; Smith, Solmon & Wagner 1977)

**Sources**: [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Uhlmann & Vasy 2015](https://doi.org/10.1007/s00222-015-0631-7), *The inverse problem for the local geodesic ray transform*; [Pestov & Uhlmann 2005](https://doi.org/10.4007/annals.2005.161.1093), *Two dimensional compact simple Riemannian manifolds are boundary distance rigid*; [Smith, Solmon & Wagner 1977](https://doi.org/10.1090/s0002-9904-1977-14406-6), *Practical and mathematical aspects of the problem of reconstructing objects from radiographs*


### Parallel Line X-Ray Projection and the Hyperplane Fourier Slice Theorem

`PaperLib.Geometry.Integral.GeodesicXRayTransform.FourierSlice` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/GeodesicXRayTransform/FourierSlice.lean) · 25 public theorems · 2 definitions · 475 lines

On a real inner product space `E`, subtracting the component along a vector `v` defines the orthogonal hyperplane projection `PaperLib.Geometry.Integral.GeodesicXRayTransform.orthogonalHyperplaneProj v z = z - ⟪z, v⟫_ℝ • v`. Integrating a Banach-space-valued function `f : E → F` along lines `(y : E) + t • v` parameterized by transverse basepoints `y : (ℝ ∙ v)ᗮ` defines the parallel line X-ray projection `PaperLib.Geometry.Integral.GeodesicXRayTransform.parallelXRayProj v f`.

**Main declarations**

- All declarations below live in `namespace PaperLib.Geometry.Integral.GeodesicXRayTransform`:
- `orthogonalHyperplaneProj`: projection `z ↦ z - ⟪z, v⟫_ℝ • v`, with `orthogonalHyperplaneProj_def`, `orthogonalHyperplaneProj_apply`, `orthogonalHyperplaneProj_mem_orthogonal`, `orthogonalHyperplaneProj_self`, `orthogonalHyperplaneProj_eq_self_of_mem_orthogonal`, `orthogonalHyperplaneProj_add_smul`, `norm_sq_orthogonalHyperplaneProj_add_sq_inner`, and `continuous_orthogonalHyperplaneProj`.
- `exists_unit_orthogonal_of_two_le_finrank`: existence of a unit vector orthogonal to any given vector when `2 ≤ Module.finrank ℝ E`.
- `parallelXRayProj`: parallel line X-ray projection `y ↦ ∫ t : ℝ, f ((y : E) + t • v)` on `(ℝ ∙ v)ᗮ`, with `parallelXRayProj_def`, `parallelXRayProj_apply`, `parallelXRayProj_zero`, `parallelXRayProj_neg`, `parallelXRayProj_smul`, `parallelXRayProj_eq_zero_of_antisymm`, `integrable_parallelXRayProj`, and `integral_parallelXRayProj`.
- `fourier_parallelXRayProj_eq`, `fourier_parallelXRayProj_apply`: the hyperplane Fourier slice theorem identifying the `(ℝ ∙ v)ᗮ`-Fourier integral of `parallelXRayProj v f` with `𝓕 f` restricted to `(ℝ ∙ v)ᗮ`.
- `ae_eq_zero_of_integrable_of_fourier_eq_zero`, `ae_eq_zero_of_integrable_of_fourier_eq_zero'`: `L¹` Fourier uniqueness on a finite-dimensional real inner product space.
- `ae_eq_zero_of_parallelXRayProj_ae_eq_zero`, `ae_eq_zero_of_parallelXRayProj_ae_eq_zero_real`: uniqueness of an integrable function from its parallel X-ray projections in `Measure.toSphere volume`-almost every unit direction when `2 ≤ Module.finrank ℝ E`.
- `parallelXRayProj_indicator_unitDisk_zero`, `exists_integrable_parallelXRayProj_eq_zero_and_not_ae_eq_zero`: positive and negative witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Measure preservation of orthogonal line coordinates, L1 integrability of parallel X-ray projections, and the hyperplane Fourier slice theorem. (25 declarations; Smith, Solmon & Wagner 1977; Krishnan 2009)

**Sources**: [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Helgason 2010](https://doi.org/10.1007/978-1-4419-6055-9), *Integral Geometry and Radon Transforms*; [Smith, Solmon & Wagner 1977](https://doi.org/10.1090/s0002-9904-1977-14406-6), *Practical and mathematical aspects of the problem of reconstructing objects from radiographs*; [Krishnan 2009](https://doi.org/10.1007/s00041-009-9061-5), *A Support Theorem for the Geodesic Ray Transform on Functions*


### Isotropic Attenuation Calculus, Exact-Potential Gauge Equivalence, and Anisotropic Uniqueness

`PaperLib.Geometry.Integral.GeodesicXRayTransform.GaugeEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/GeodesicXRayTransform/GaugeEquivalence.lean) · 47 public theorems · 2 definitions · 755 lines

Exact calculus of isotropic scalar lifts and directional-derivative coboundary attenuations for the attenuated geodesic X-ray transform on smooth finite-dimensional Riemannian manifolds:

1. Algebraic linearity, footpoint optical-depth reduction, and linear / `(m - 1)`-power-law scaling for isotropic attenuations `PaperLib.Geometry.Integral.GeodesicXRayTransform.isotropicAttenuation`.
2. Exact-differential (potential) attenuations `PaperLib.Geometry.Integral.GeodesicXRayTransform.potentialAttenuation I ψ z =` `mvfderiv I ψ z.proj z.2`, their Riemannian gradient inner-product representation `⟪mgradient I ψ z.proj, z.2⟫_ℝ`, model-space evaluation, algebraic linearity on differentiable potentials, `C^1` continuity, and `C^∞` smoothness.
3. The fundamental theorem of calculus along active geodesic chords `PaperLib.Geometry.Integral.GeodesicXRayTransform.geodesicOpticalDepth_potentialAttenuation`, full-chord vanishing for boundary-zero potentials, coboundary optical-depth shift `PaperLib.Geometry.Integral.GeodesicXRayTransform.geodesicOpticalDepth_add_potentialAttenuation`, and the operator intertwining identity `attenuatedXRayTransform_add_potentialAttenuation`.
4. Explicit `L^∞` exponential gauge equivalence `PaperLib.Geometry.Integral.GeodesicXRayTransform.expGaugeEquiv` on Santaló geodesic ray bundles, proving gauge invariance of both `L^∞` injectivity `isAttenuatedXRayInjective_add_potentialAttenuation_iff` and microlocal kernel smoothness `hasSmoothAttenuatedXRayKernel_add_potentialAttenuation_iff`, together with planar anisotropic potential-attenuation witnesses.

**Main declarations**

- All declarations below live in `namespace PaperLib.Geometry.Integral.GeodesicXRayTransform`:
- `isotropicAttenuation_zero`, `isotropicAttenuation_add`, `isotropicAttenuation_neg`, `isotropicAttenuation_const_mul`, `isotropicAttenuation_smul`, `isotropicAttenuation_sub_one_mul`, `geodesicOpticalDepth_isotropicAttenuation`, `attenuatedXRayTransform_isotropicAttenuation`, `geodesicOpticalDepth_const_mul`, `attenuatedXRayTransform_isotropicAttenuation_const_mul`, `attenuatedXRayTransform_isotropicAttenuation_sub_one_mul`
- `potentialAttenuation`, `potentialAttenuation_eq_inner_mgradient`, `potentialAttenuation_model_space`, `potentialAttenuation_shiftedNormSq`, `contMDiff_potentialAttenuation`, `IsSmoothSphereAttenuation.potentialAttenuation`, `continuous_potentialAttenuation_of_contMDiff_one`
- `geodesicOpticalDepth_potentialAttenuation`, `geodesicOpticalDepth_potentialAttenuation_exitTime_eq_zero`, `geodesicOpticalDepth_add_potentialAttenuation`, `attenuatedXRayTransform_add_potentialAttenuation`, `attenuatedXRayTransform_potentialAttenuation`
- `memLp_top_exp_neg_mul`, `memLp_top_exp_neg_mul_iff`, `expGaugeEquiv`, `isAttenuatedXRayInjective_add_potentialAttenuation_iff`, `isAttenuatedXRayInjective_potentialAttenuation_iff`, `hasSmoothAttenuatedXRayKernel_add_potentialAttenuation_iff`, `hasSmoothAttenuatedXRayKernel_potentialAttenuation_iff`
- `exists_potentialAttenuation_nonzero_and_zero_euclidean2`

**Literature-linked results**

- *theorem, exact match* — Fundamental theorem of calculus along geodesics for potential attenuations, boundary-vanishing gauge equivalence of attenuated X-ray transforms, and anisotropic uniqueness transfer. (47 declarations; Salo & Uhlmann 2011; Paternain, Salo & Uhlmann 2012; Uhlmann & Vasy 2015)

**Sources**: [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Natterer 2001](https://doi.org/10.1137/1.9780898719284), *The Mathematics of Computerized Tomography*; [Salo & Uhlmann 2011](https://doi.org/10.4310/jdg/1317758872), *The Attenuated Ray Transform on Simple Surfaces*; [Paternain, Salo & Uhlmann 2012](https://doi.org/10.1007/s00222-012-0432-1), *Tensor tomography on surfaces*; [Uhlmann & Vasy 2015](https://doi.org/10.1007/s00222-015-0631-7), *The inverse problem for the local geodesic ray transform*


### Geodesic Ray Bundles, Liouville Integrals, and Santaló's Formula

`PaperLib.Geometry.Integral.GeodesicXRayTransform.Santalo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/GeodesicXRayTransform/Santalo.lean) · 44 public theorems · 7 definitions · 636 lines

Phase-space Liouville–Santaló integration on smooth finite-dimensional Riemannian manifolds:

1. Parameterized geodesic ray bundles `PaperLib.Geometry.Integral.GeodesicXRayTransform.GeodesicRayBundle`, Euclidean unit-sphere surface area `PaperLib.Geometry.Integral.GeodesicXRayTransform.unitSphereSurfaceMeasure`, and Riemannian unit-sphere fiber and Liouville integrals (`PaperLib.Geometry.Integral.GeodesicXRayTransform.riemannianSphereFiberLIntegral`, `PaperLib.Geometry.Integral.GeodesicXRayTransform.liouvilleLIntegral`).
2. Identification `PaperLib.Geometry.Integral.GeodesicXRayTransform.riemannianVolume_vectorSpace_eq_volume` of `TauCeti.riemannianVolume` with Haar–Lebesgue `volume` on finite-dimensional real inner product spaces.
3. Boundary-to-boundary ray bundles `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsBoundaryGeodesicRayBundle`, Santaló geodesic ray bundles `PaperLib.Geometry.Integral.GeodesicXRayTransform.IsSantaloRayBundle`, finiteness and open-set positivity of `R.baseMeasure`, and footpoint-scalar Santaló formulas in both `ℝ≥0∞` and real Bochner forms.

**Main declarations**

- All declarations below live in `namespace PaperLib.Geometry.Integral.GeodesicXRayTransform`:
- `GeodesicRayBundle`, `unitSphereSurfaceMeasure`, `riemannianSphereFiberLIntegral`, `liouvilleLIntegral`, `riemannianVolume_vectorSpace_eq_volume`
- `IsBoundaryGeodesicRayBundle`, `IsSantaloRayBundle`, `IsSantaloRayBundle.santalo_scalar`, `IsSantaloRayBundle.santalo_scalar_integral`, `IsSantaloRayBundle.isFiniteMeasure_baseMeasure`, `IsSantaloRayBundle.baseMeasure_pos_of_isOpen`

**Literature-linked results**

- *theorem, exact match* — Agreement of Riemannian and Haar-Lebesgue volume on inner product spaces, Fubini-Tonelli reductions, and Santaló phase-space integral identities for L1 and L-infinity integrands. (44 declarations; Pestov & Uhlmann 2005; Paternain, Salo & Uhlmann 2012; Salo & Uhlmann 2011)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Sharafutdinov 1994](https://doi.org/10.1515/9783110900095), *Integral Geometry of Tensor Fields*; [Chavel 2006](https://doi.org/10.1017/cbo9780511616822), *Riemannian Geometry*; [Pestov & Uhlmann 2005](https://doi.org/10.4007/annals.2005.161.1093), *Two dimensional compact simple Riemannian manifolds are boundary distance rigid*; [Paternain, Salo & Uhlmann 2012](https://doi.org/10.1007/s00222-012-0432-1), *Tensor tomography on surfaces*; [Salo & Uhlmann 2011](https://doi.org/10.4310/jdg/1317758872), *The Attenuated Ray Transform on Simple Surfaces*


### Hadwiger Euler Characteristic on the 1D and 2D Convex Rings

`PaperLib.Geometry.Integral.HadwigerEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/HadwigerEuler.lean) · 135 public theorems · 20 definitions · 1,261 lines

Flags: 4 formalization caveats

Construction (under standard Lean axioms) of Hadwiger's Euler characteristic on $\mathcal{R}(\mathbb{R})$ and $\mathcal{R}(\mathbb{R}^2)$ (`EuclideanSpace ℝ (Fin 2)`) via Groemer--Hadwiger vertical-sweep inclusion--exclusion: left-jump step functional (`leftJumpSum`), inclusion--exclusion on indicator functions (`indicator_biUnion_eq_sum_powerset`), polymorphic convex ring (`IsConvexRing`, `IsConvexRing1D`, `IsConvexRing2D`), 1D Euler characteristic (`eulerChar1D`) with connected component count (`eulerChar1D_eq_ncard_connectedComponents`), canonical planar rectangle/grid helpers (`planarPt`, `closedRect`, `unitSquare`, `bottomEdge`, `leftEdge`, `lBoundary`, `gridCorner`), and 2D Hadwiger Euler characteristic (`hadwigerEuler`) with nerve identity, valuation additivity, rigid-motion invariance, L-boundary evaluation, and sweep-jump upper bounds.

**Main declarations**

- `HasLeftLim`, `leftJump`, `HasFiniteLeftJumps`, `leftJumpSum`, `nonemptyIndicator`
- `indicator_biUnion_eq_sum_powerset`, `IsConvexRing`, `IsConvexRing1D`, `IsConvexRing2D`
- `eulerChar1D`, `eulerChar1D_union_add_inter`, `eulerChar1D_biUnion_eq_nerve`, `eulerChar1D_nonneg_of_isClosed`, `eulerChar1D_eq_ncard_connectedComponents`
- `planarPt`, `closedRect`, `unitSquare`, `bottomEdge`, `leftEdge`, `lBoundary`, `gridCorner`
- `slice2D`, `sliceEuler`, `hadwigerEuler`, `hadwigerEuler_union_add_inter`, `hadwigerEuler_biUnion_eq_nerve`, `hadwigerEuler_vadd`, `hadwigerEuler_image_linearIsometryEquiv`, `hadwigerEuler_image_affineIsometryEquiv`, `hadwigerEuler_inter_lBoundary`, `leftJump_sliceEuler_le_card_new`, `hadwigerEuler_biUnion_le_card`, `hadwigerEuler_biUnion_closedBall_le_card`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler (Hadwiger Euler Characteristic on the 1D and 2D Convex Rings). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler (Hadwiger Euler Characteristic on the 1D and 2D Convex Rings). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler (Hadwiger Euler Characteristic on the 1D and 2D Convex Rings). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler (Hadwiger Euler Characteristic on the 1D and 2D Convex Rings). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler (Hadwiger Euler Characteristic on the 1D and 2D Convex Rings). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler (Hadwiger Euler Characteristic on the 1D and 2D Convex Rings). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler (Hadwiger Euler Characteristic on the 1D and 2D Convex Rings). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler (Hadwiger Euler Characteristic on the 1D and 2D Convex Rings). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- … 1 more in `data/results.jsonl.gz`

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Groemer 1978](https://doi.org/10.2140/pjm.1978.75.397), *On the extension of additive functionals on classes of convex sets*; [Klain 1995](https://doi.org/10.1112/s0025579300014625), *A short proof of Hadwiger's characterization theorem*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*


### Hadwiger Euler Characteristic on the 3D Convex Ring

`PaperLib.Geometry.Integral.HadwigerEuler3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/HadwigerEuler3D.lean) · 36 public theorems · 4 definitions · 434 lines

Flags: 1 formalization caveat

Construction (under standard Lean axioms) of Hadwiger's Euler characteristic on the three-dimensional convex ring $\mathcal{R}(\mathbb{R}^3)$ (`EuclideanSpace ℝ (Fin 3)`) via Groemer--Hadwiger hyperplane-sweep inclusion--exclusion over the two-dimensional Euler characteristic `hadwigerEuler`: spatial point coordinates (`spatialPt`), vertical two-dimensional cross-sections (`slice3D`), slice Euler function (`sliceEuler3D`), and 3D Hadwiger Euler characteristic (`hadwigerEuler3D`) with nerve identity, valuation additivity, rigid-motion invariance, closed-ball evaluation, and concrete non-vacuity and negative witnesses.

**Main declarations**

- `IntegralGeometry.spatialPt`, `IntegralGeometry.spatialPt_def`, `IntegralGeometry.spatialPt_apply_zero`, `IntegralGeometry.spatialPt_apply_one`, `IntegralGeometry.spatialPt_apply_two`, `IntegralGeometry.spatialPt_eta`, `IntegralGeometry.continuous_spatialPt`
- `IntegralGeometry.slice3D`, `IntegralGeometry.slice3D_def`, `IntegralGeometry.mem_slice3D`, `IntegralGeometry.slice3D_empty`, `IntegralGeometry.slice3D_biUnion`, `IntegralGeometry.slice3D_biInter`, `IntegralGeometry.isCompact_slice3D`, `IntegralGeometry.convex_slice3D`, `IntegralGeometry.isConvexRing2D_slice3D`, `IntegralGeometry.slice3D_vadd`
- `IntegralGeometry.sliceEuler3D`, `IntegralGeometry.sliceEuler3D_def`, `IntegralGeometry.sliceEuler3D_of_isCompact_convex`, `IntegralGeometry.hasFiniteLeftJumps_sliceEuler3D_of_isCompact_convex`, `IntegralGeometry.sliceEuler3D_biUnion_eq_sum`, `IntegralGeometry.hasFiniteLeftJumps_sliceEuler3D`
- `IntegralGeometry.hadwigerEuler3D`, `IntegralGeometry.hadwigerEuler3D_def`, `IntegralGeometry.hadwigerEuler3D_empty`, `IntegralGeometry.hadwigerEuler3D_of_isCompact_convex`, `IntegralGeometry.hadwigerEuler3D_of_isCompact_convex_nonempty`, `IntegralGeometry.hadwigerEuler3D_singleton`, `IntegralGeometry.hadwigerEuler3D_closedBall`, `IntegralGeometry.hadwigerEuler3D_biUnion_eq_nerve`, `IntegralGeometry.hadwigerEuler3D_sUnion_eq_nerve`, `IntegralGeometry.hadwigerEuler3D_union_add_inter`, `IntegralGeometry.hadwigerEuler3D_union_of_disjoint`, `IntegralGeometry.hadwigerEuler3D_vadd`, `IntegralGeometry.hadwigerEuler3D_image_affineIsometryEquiv`, `IntegralGeometry.hadwigerEuler3D_image_linearIsometryEquiv`
- `IntegralGeometry.hadwigerEuler3D_unitBall`, `IntegralGeometry.hadwigerEuler3D_two_disjoint_balls`, `IntegralGeometry.not_isConvexRing_ball_fin_three`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler3D (Hadwiger Euler Characteristic on the 3D Convex Ring). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler3D (Hadwiger Euler Characteristic on the 3D Convex Ring). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerEuler3D (Hadwiger Euler Characteristic on the 3D Convex Ring). (6 declarations; Groemer 1978; Klain 1995; Federer 1959)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Groemer 1978](https://doi.org/10.2140/pjm.1978.75.397), *On the extension of additive functionals on classes of convex sets*; [Klain 1995](https://doi.org/10.1112/s0025579300014625), *A short proof of Hadwiger's characterization theorem*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*


### Crofton Perimeter, Unit-Square Grid Telescoping, and Hadwiger Valuation Witnesses

`PaperLib.Geometry.Integral.HadwigerValuation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/HadwigerValuation.lean) · 62 public theorems · 10 definitions · 1,099 lines

Under standard Lean axioms, continuation of `PaperLib.Geometry.Integral.HadwigerEuler` (re-exported publicly) completing Hadwiger's additive valuations on the 2D convex ring $\mathcal{R}(\mathbb{R}^2)$ (`EuclideanSpace ℝ (Fin 2)`):

- **Crofton / Hadwiger perimeter** `croftonPerimeter` ($= 2 V_1(K)$), defined as the angular integral over $\theta \in (0, \pi)$ of $\int_{\mathbb{R}} \chi_1(K \cap \ell_{\theta, s})\,ds$: Cauchy--Favard bridge `croftonPerimeter_of_isCompact_convex`, inclusion--exclusion nerve formula, nonnegativity, valuation additivity, unconditional translation invariance, full rigid-motion invariance under affine and linear isometries, exact evaluations on closed disks (`2 * π * r`), closed axis-aligned rectangles (`2 * (b - a) + 2 * (d - c)`), unit squares (`4`), horizontal and vertical line segments (`2 * length`), subadditivity, and the linear disk-union bound `croftonPerimeter_biUnion_closedBall_le`.
- **Exact unit-square grid telescoping** (`valuation_bottomEdge_box_eq`, `valuation_leftEdge_box_eq`, `valuation_gridBox_eq`, `valuation_squareGrid_eq`) for arbitrary `AddCommGroup`-valued additive valuations on `IsConvexRing2D`, specialized to `hadwigerEuler`, `croftonPerimeter`, and `MeasureTheory.volume.real` (including the simplified area sum `volume_real_squareGrid_eq_sum`).
- **Concrete non-vacuity witnesses**: two disjoint closed unit disks (`hadwigerEuler = 2`), the square annulus `squareAnnulus` $= [0, 3]^2 \setminus (1, 2)^2$ (`hadwigerEuler = 0`, `croftonPerimeter = 16`), the closed unit disk (`hadwigerEuler = 1`, `croftonPerimeter = 2 * π`), and the unit square (`croftonPerimeter = 4`).

**Main declarations**

- `planarRot`, `lineSlice`, `lineSliceEuler`, `croftonPerimeter`, `croftonPerimeter_of_isCompact_convex`, `croftonPerimeter_biUnion_eq_nerve`, `croftonPerimeter_nonneg_of_isClosed`, `croftonPerimeter_union_add_inter`, `croftonPerimeter_vadd`, `croftonPerimeter_image_affineIsometryEquiv`, `croftonPerimeter_image_linearIsometryEquiv`, `croftonPerimeter_image_planarRot`, `croftonPerimeter_closedBall`, `croftonPerimeter_closedRect`, `croftonPerimeter_unitSquare`, `croftonPerimeter_horizSegment`, `croftonPerimeter_vertSegment`, `croftonPerimeter_biUnion_closedBall_le`
- `gridBox`, `squareGrid`, `squareBox`, `squareBottomEdge`, `squareLeftEdge`, `valuation_bottomEdge_box_eq`, `valuation_leftEdge_box_eq`, `valuation_gridBox_eq`, `valuation_squareGrid_eq`, `hadwigerEuler_squareGrid_eq`, `croftonPerimeter_squareGrid_eq`, `volume_real_union_add_inter`, `volume_real_squareGrid_eq`, `volume_real_squareGrid_eq_sum`
- `hadwigerEuler_two_disjoint_balls`, `squareAnnulus`, `squareAnnulus_eq_diff`, `isConvexRing2D_squareAnnulus`, `hadwigerEuler_squareAnnulus`, `croftonPerimeter_squareAnnulus`, `hadwigerEuler_unitBall`, `croftonPerimeter_unitBall`, `croftonPerimeter_unitSquare_zero`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerValuation (Crofton Perimeter, Unit-Square Grid Telescoping, and Hadwiger Valuation Witnesses). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerValuation (Crofton Perimeter, Unit-Square Grid Telescoping, and Hadwiger Valuation Witnesses). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerValuation (Crofton Perimeter, Unit-Square Grid Telescoping, and Hadwiger Valuation Witnesses). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerValuation (Crofton Perimeter, Unit-Square Grid Telescoping, and Hadwiger Valuation Witnesses). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.HadwigerValuation (Crofton Perimeter, Unit-Square Grid Telescoping, and Hadwiger Valuation Witnesses). (2 declarations; Groemer 1978; Klain 1995; Federer 1959)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Groemer 1978](https://doi.org/10.2140/pjm.1978.75.397), *On the extension of additive functionals on classes of convex sets*; [Klain 1995](https://doi.org/10.1112/s0025579300014625), *A short proof of Hadwiger's characterization theorem*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*


### Three-Dimensional Intersecting-Lines Kinematic Identity

`PaperLib.Geometry.Integral.IntersectingLines3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/IntersectingLines3D.lean) · 12 public theorems · 20 definitions · 805 lines

Flags: 2 formalization caveats

On `IntegralGeometry.E3` (`EuclideanSpace ℝ (Fin 3)`) and `IntegralGeometry.S2` (`Metric.sphere (0 : E3) 1`), this module defines the rigid-motion-invariant planar unoriented line kinematic integral `planeLineLIntegral2D` / `planeLineIntegral2D` on 2D affine planes `E ⊂ E3`, proves consistency with `croftonPerimeter2D`, and establishes the Blaschke–Santaló intersecting-lines kinematic identity, the squared slice-perimeter identity for convex bodies, and the closed unit-ball evaluation equating both sides to `(32 / 3) * π ^ 3`.

**Main declarations**

- `IntegralGeometry.planeLineLIntegral2D`, `IntegralGeometry.planeLineIntegral2D`, `IntegralGeometry.planeLineLIntegral2D_zero`, `IntegralGeometry.planeLineIntegral2D_zero`, `IntegralGeometry.planeLineLIntegral2D_eq_of_chart`, `IntegralGeometry.planeLineLIntegral2D_planeSubspace3D`
- `IntegralGeometry.planeLineIntegral2D_hit_eq_croftonPerimeter2D`, `IntegralGeometry.planeLineLIntegral2D_hit_eq_ofReal_croftonPerimeter2D`
- `IntegralGeometry.lintegral_intersecting_lines_eq_plane_lines`, `IntegralGeometry.integral_intersecting_lines_sq_eq_plane_lines`
- `IntegralGeometry.integral_sq_line_hit_eq_planeIntegral3D_sq_croftonPerimeter2D`, `IntegralGeometry.planeIntegral3D_sq_croftonPerimeter2D_unitBall`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.IntersectingLines3D (Three-Dimensional Intersecting-Lines Kinematic Identity). (12 declarations; Federer 1959; Salvai 2005; Schneider 2014)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Guilfoyle & Klingenberg 2005](https://doi.org/10.1112/s0024610705006605), *An Indefinite Kähler Metric on the Space of Oriented Lines*; [Salvai 2005](https://doi.org/10.1007/s00229-005-0576-z), *On the geometry of the space of oriented lines of Euclidean space*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Symmetric Interval-Union Dilation on the Real Line

`PaperLib.Geometry.Integral.IntervalUnion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/IntervalUnion.lean) · 15 public theorems · 1 definitions · 227 lines

Given a finite family of symmetric closed intervals $[a_i - r, a_i + r] \subseteq \mathbb{R}$ centered at $a_i \in \mathbb{R}$ and expanded around their own centers to $[a_i - R, a_i + R]$ with $0 < r \le R$, the one-dimensional Lebesgue measure increases by at most the sharp radial factor $R / r$. Sorting the finite set of centers reduces the union to a recursive list union `listIntervalUnion`, where overlapping adjacent intervals split disjointly into a half-open prefix $[x - h, y - h)$ of $h$-independent length $y - x$ and the tail union.

**Main declarations**

- `listIntervalUnion`: union $\bigcup_{x \in l} [x - h, x + h] \subseteq \mathbb{R}$ of symmetric closed intervals of half-width $h \in \mathbb{R}$ over a list of centers $l$, with `listIntervalUnion_def`, `listIntervalUnion_nil`, `listIntervalUnion_cons`, and `mem_listIntervalUnion`.
- `measurableSet_listIntervalUnion`, `isCompact_listIntervalUnion`, `listIntervalUnion_cons_cons_eq_Ico_union`, `disjoint_Ico_listIntervalUnion_cons`: Borel measurability, compactness, and sorted adjacent-overlap decomposition into $[x - h, y - h)$ and the tail union.
- `volume_listIntervalUnion_le_mul`, `iUnion_Icc_eq_listIntervalUnion_sort`, `volume_iUnion_Icc_le_mul_of_le`, `volume_real_iUnion_Icc_le_mul_of_le`: one-dimensional Lebesgue $R / r$ dilation bounds for sorted lists and arbitrary finite indexed families in extended-real and real-measure forms, together with nontrivial membership and non-membership witnesses `zero_mem_listIntervalUnion_singleton`, `two_notMem_listIntervalUnion_singleton`, and `exists_mem_and_notMem_listIntervalUnion`.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.IntervalUnion (Symmetric Interval-Union Dilation on the Real Line). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*; [Nazarov, Peres & Volberg 2010](https://doi.org/10.1090/s1061-0022-2010-01133-6), *The power law for the Buffon needle probability of the four-corner Cantor set*; [Bateman & Volberg 2010](https://doi.org/10.4310/mrl.2010.v17.n5.a12), *An estimate from below for the Buffon needle probability of the four-corner Cantor set*


### Three-Dimensional Blaschke–Santaló Kinematic Jacobians

`PaperLib.Geometry.Integral.KinematicJacobian3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/KinematicJacobian3D.lean) · 13 public theorems · 1 definitions · 768 lines

Working on `IntegralGeometry.E3` (`EuclideanSpace ℝ (Fin 3)`) and `IntegralGeometry.S2` (`Metric.sphere (0 : E3) 1`), this module establishes the classical Blaschke–Santaló kinematic change-of-variables formulas for line–plane pairs and plane triples intersecting at `P ∈ E3`, together with the associated spherical determinant evaluation.

**Main declarations**

- `IntegralGeometry.planeThroughPt3D`, `planeThroughPt3D_def`, `mem_planeThroughPt3D_iff`, `self_mem_planeThroughPt3D`, `planeThroughPt3D_neg`
- `IntegralGeometry.integral_sphere_abs_inner_fin3`, `integral_sphere_prod_norm_cross3_fin3`, `integral_sphere_triple_abs_det_fin3`
- `IntegralGeometry.lintegral_line_plane_kinematic`, `integral_line_plane_kinematic`, `lintegral_plane_triple_kinematic`, `integral_plane_triple_kinematic`
- `IntegralGeometry.kinematic_line_plane_unitBall_witness`, `IntegralGeometry.kinematic_plane_triple_unitBall_witness`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicJacobian3D (Three-Dimensional Blaschke–Santaló Kinematic Jacobians). (13 declarations; Federer 1959; Salvai 2005; Schneider 2014)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Guilfoyle & Klingenberg 2005](https://doi.org/10.1112/s0024610705006605), *An Indefinite Kähler Metric on the Space of Oriented Lines*; [Salvai 2005](https://doi.org/10.1007/s00229-005-0576-z), *On the geometry of the space of oriented lines of Euclidean space*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure

`PaperLib.Geometry.Integral.KinematicMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/KinematicMeasure.lean) · 108 public theorems · 18 definitions · 948 lines

This module develops the space of oriented line representatives `OrientedLine E` in a real normed or inner product space `E` together with the rigid-motion-invariant kinematic measure `OrientedLine.kinematicMeasure` of integral geometry:

- Measurable-equivalence and spherical surface-measure invariance bridges `LinearIsometryEquiv.sphereMeasurableEquiv` and `LinearIsometryEquiv.measurePreserving_sphereMeasurableEquiv` for linear isometric equivalences on unit spheres.
- Canonical orthogonal basepoints `OrientedLine.orthBase` in `(ℝ ∙ u)ᗮ`, orientation reversal `OrientedLine.reverse`, translations `OrientedLine.translate`, arc-length parameterizations `OrientedLine.param`, geometric carriers `OrientedLine.carrier`, and equivariance under orthogonal transformations `OrientedLine.mapLinearIsometryEquiv`.
- The unit-strip fundamental domain `OrientedLine.kinematicFundDomain`, the σ-finite Borel kinematic measure `OrientedLine.kinematicMeasure`, its invariance under orthogonal transformations and orthogonal-basepoint translations (`OrientedLine.measurePreserving_equivLinearIsometryEquiv`, `OrientedLine.measurePreserving_translateOrthEquiv`), and change-of-variables formulas for lower Lebesgue and Bochner integrals of line-invariant functionals.
- Non-degeneracy witnesses (`OrientedLine.nontrivial`, `OrientedLine.kinematicMeasure_ne_zero`, `OrientedLine.instNeZeroKinematicMeasure`) over nontrivial spaces and explicit fundamental-domain membership and non-membership witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- `LinearIsometryEquiv.sphereMeasurableEquiv`, `LinearIsometryEquiv.measurePreserving_sphereMeasurableEquiv`: Borel measurable equivalence of unit spheres induced by a linear isometric equivalence and preservation of `MeasureTheory.Measure.toSphere`.
- `OrientedLine`, `OrientedLine.dir`, `OrientedLine.base`, `OrientedLine.reverse`, `OrientedLine.translate`, `OrientedLine.orthBase`, `OrientedLine.orthBaseSubmodule`, `OrientedLine.param`, `OrientedLine.carrier`, `OrientedLine.mapLinearIsometryEquiv`: geometry and Euclidean-group actions on oriented line representatives.
- `OrientedLine.kinematicFundDomain`, `OrientedLine.kinematicMeasure`, `OrientedLine.instSigmaFiniteKinematicMeasure`: unit-strip fundamental domain and σ-finite Borel kinematic measure.
- `OrientedLine.homeomorphLinearIsometryEquiv`, `OrientedLine.equivLinearIsometryEquiv`, `OrientedLine.translateOrthHomeomorph`, `OrientedLine.translateOrthEquiv`, `OrientedLine.measurePreserving_equivLinearIsometryEquiv`, `OrientedLine.lintegral_kinematicMeasure_mapLinearIsometryEquiv`, `OrientedLine.integrable_kinematicMeasure_mapLinearIsometryEquiv_iff`, `OrientedLine.integral_kinematicMeasure_mapLinearIsometryEquiv`, `OrientedLine.measurePreserving_translateOrthEquiv`, `OrientedLine.lintegral_kinematicMeasure_translate`, `OrientedLine.integrable_kinematicMeasure_translate_iff`, `OrientedLine.integral_kinematicMeasure_translate`: rigid-motion invariance of the kinematic measure and associated integral identities.
- `OrientedLine.nontrivial`, `OrientedLine.kinematicMeasure_ne_zero`, `OrientedLine.instNeZeroKinematicMeasure`, `OrientedLine.stdUnitDir2`, `OrientedLine.nontrivial_euclideanSpace_fin_two`, `OrientedLine.half_smul_mem_kinematicFundDomain_euclideanSpace`, `OrientedLine.self_notMem_kinematicFundDomain_euclideanSpace`, `OrientedLine.kinematicMeasure_euclideanSpace_fin_two_ne_zero`: general and planar non-degeneracy and fundamental-domain witnesses.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure (Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure (Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure (Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure (Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure (Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure (Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure (Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure (Oriented Lines and the Rigid-Motion-Invariant Kinematic Measure). (3 declarations; Federer 1959; Salvai 2005; Schneider 2014)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Guilfoyle & Klingenberg 2005](https://doi.org/10.1112/s0024610705006605), *An Indefinite Kähler Metric on the Space of Oriented Lines*; [Salvai 2005](https://doi.org/10.1007/s00229-005-0576-z), *On the geometry of the space of oriented lines of Euclidean space*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Three-Dimensional Affine Line and Plane Kinematic Measures

`PaperLib.Geometry.Integral.KinematicMeasure3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/KinematicMeasure3D.lean) · 47 public theorems · 10 definitions · 642 lines

Flags: 1 formalization caveat

Working on three-dimensional Euclidean space `IntegralGeometry.E3` (`EuclideanSpace ℝ (Fin 3)`) and its unit two-sphere `IntegralGeometry.S2` (`Metric.sphere (0 : E3) 1`), this module defines unoriented affine line and plane carriers, their rigid-motion-invariant kinematic integrals, and chart-independent planar Crofton perimeter on two-dimensional affine slices.

**Main declarations**

- `IntegralGeometry.E3`, `IntegralGeometry.S2`: three-dimensional Euclidean space and unit two-sphere.
- `IntegralGeometry.lineSubspace3D`, `IntegralGeometry.planeSubspace3D`: affine line and plane carriers in `E3`, with antipodal, translation, and orthogonal equivariance API.
- `IntegralGeometry.lineLIntegral3D`, `IntegralGeometry.lineIntegral3D`, `IntegralGeometry.planeLIntegral3D`, `IntegralGeometry.planeIntegral3D`: rigid-motion-invariant unoriented kinematic integrals over affine lines and affine planes in `E3`.
- `IntegralGeometry.croftonPerimeter2D`: chart-independent two-dimensional Crofton perimeter on planar affine subspaces of `E3`, evaluated on equatorial slices of closed balls.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure3D (Three-Dimensional Affine Line and Plane Kinematic Measures). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure3D (Three-Dimensional Affine Line and Plane Kinematic Measures). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure3D (Three-Dimensional Affine Line and Plane Kinematic Measures). (15 declarations; Federer 1959; Salvai 2005; Schneider 2014)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.KinematicMeasure3D (Three-Dimensional Affine Line and Plane Kinematic Measures). (2 declarations; Federer 1959; Salvai 2005; Schneider 2014)

**Sources**: [Santaló 2004](https://doi.org/10.1017/cbo9780511617331), *Integral Geometry and Geometric Probability*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*; [Guilfoyle & Klingenberg 2005](https://doi.org/10.1112/s0024610705006605), *An Indefinite Kähler Metric on the Space of Oriented Lines*; [Salvai 2005](https://doi.org/10.1007/s00229-005-0576-z), *On the geometry of the space of oriented lines of Euclidean space*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*


### Mollified Projection Densities, Truncated Riesz Energy, and Mattila's Favard Lower Bound

`PaperLib.Geometry.Integral.MattilaLowerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/MattilaLowerBound.lean) · 47 public theorems · 4 definitions · 880 lines

Flags: 4 formalization caveats

Mattila's $1$-Frostman energy method for planar directional projections and universal logarithmic and $c / n$ Favard-length lower bounds on $\delta$-neighborhoods in $\mathbb{C}$.

**Main declarations**

- `mollifiedProjDensityENNReal`, `mollifiedProjDensity`: extended-real and real $\delta$-mollified directional projection densities on $\mathbb{C}$.
- `mem_image_lineProjCoord_thickening_of_mollifiedProjDensityENNReal_ne_zero`, `measurable_mollifiedProjDensityENNReal_uncurry`, `measurable_mollifiedProjDensityENNReal`, `measurable_mollifiedProjDensityENNReal_left`, `lintegral_mollifiedProjDensityENNReal`, `setLIntegral_Icc_lintegral_mollifiedProjDensityENNReal`: support containment, measurability, and Tonelli $L^1$ mass identities.
- `pi_mul_sq_le_favardLengthENNReal_thickening_mul_energy`, `lintegral_mollifiedProjDensityENNReal_sq_le`, `setLIntegral_Icc_indicator_strip_le`, `pi_inv_mul_setLIntegral_mollifiedProjDensityENNReal_sq_le`: Cauchy--Schwarz Favard lower bound and strip-incidence / truncated Riesz $1$-energy bounds.
- `mattilaFrostmanBound`, `mattilaFrostmanLogConst`, `setLIntegral_min_inv_norm_le_dyadic`, `setLIntegral_min_inv_norm_le_mattilaFrostmanBound`, `div_mattilaFrostmanBound_le_favardLengthENNReal_thickening`, `favardLengthENNReal_thickening_and_cthickening_ge`, `div_mattilaFrostmanBound_le_favardLength_thickening`, `favardLength_thickening_and_cthickening_ge`, `div_log_inv_le_favardLength_thickening`, `exists_pos_div_log_inv_le_favardLength_thickening`: dyadic-shell potential bounds and Mattila's $1$-Frostman Favard lower bounds.
- `MultiscaleBallTree.inv_mattilaFrostmanBound_le_favardLength_thickening`, `MultiscaleBallTree.favardLength_thickening_and_cthickening_ge`, `MultiscaleBallTree.favardLength_thickening_scaleRadius_ge`, `MultiscaleBallTree.favardLength_thickening_inv_pow_ge`, `MultiscaleBallTree.favardLength_thickening_zpow_neg_ge`, `MultiscaleBallTree.exists_pos_div_le_favardLength_thickening_four_pow`: Mattila Favard lower bounds on annular-separated multi-scale closed-ball Cantor trees.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MattilaLowerBound (Mollified Projection Densities, Truncated Riesz Energy, and Mattila's Favard Lower Bound). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MattilaLowerBound (Mollified Projection Densities, Truncated Riesz Energy, and Mattila's Favard Lower Bound). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MattilaLowerBound (Mollified Projection Densities, Truncated Riesz Energy, and Mattila's Favard Lower Bound). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MattilaLowerBound (Mollified Projection Densities, Truncated Riesz Energy, and Mattila's Favard Lower Bound). (2 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*; [Nazarov, Peres & Volberg 2010](https://doi.org/10.1090/s1061-0022-2010-01133-6), *The power law for the Buffon needle probability of the four-corner Cantor set*; [Bateman & Volberg 2010](https://doi.org/10.4310/mrl.2010.v17.n5.a12), *An estimate from below for the Buffon needle probability of the four-corner Cantor set*


### Morphometric Valuations on the 3D Convex Ring

`PaperLib.Geometry.Integral.MorphometricValuations3D` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/MorphometricValuations3D.lean) · 67 public theorems · 9 definitions · 1,413 lines

Construction and valuation theory (under standard Lean axioms) of the classical Minkowski and Hadwiger morphometric valuations on the three-dimensional convex ring $\mathcal{R}(\mathbb{R}^3)$ (`EuclideanSpace ℝ (Fin 3)`):

1. Crofton surface area `croftonSurfaceArea3D`, defined by averaging the 1D Euler characteristic of line slices over the unit sphere $S^2$ and agreeing with $3 W_1(K)$ on convex bodies.
2. Crofton mean curvature integral `croftonMeanCurvature3D`, defined by averaging the 2D Hadwiger Euler characteristic of planar slices over $S^2$ and agreeing with $4\pi \bar{r}(K)$ on convex bodies.
3. Three-dimensional Lebesgue volume `volume.real` as a rigid-motion-invariant valuation on $\mathcal{R}(\mathbb{R}^3)$.
4. Abstract chain telescoping for additive valuations under the simple-tube intersection condition, specialized to volume, Crofton surface area, Crofton mean curvature integral, and the 3D Hadwiger Euler characteristic, together with positive witnesses on unit balls and touching unit balls and a counterexample showing sharpness of the simple-tube condition.

**Main declarations**

- `IntegralGeometry.lineSlice3D`, `IntegralGeometry.lineSlice3D_def`, `IntegralGeometry.mem_lineSlice3D`, `IntegralGeometry.lineSlice3D_empty`, `IntegralGeometry.lineSlice3D_biUnion`, `IntegralGeometry.lineSlice3D_biInter`, `IntegralGeometry.isCompact_lineSlice3D`, `IntegralGeometry.convex_lineSlice3D`, `IntegralGeometry.isConvexRing1D_lineSlice3D`
- `IntegralGeometry.lineSliceEuler3D`, `IntegralGeometry.lineSliceEuler3D_def`, `IntegralGeometry.lineSliceEuler3D_biUnion_eq_sum`, `IntegralGeometry.integrable_lineSliceEuler3D_of_isCompact_convex`, `IntegralGeometry.integrable_lineSliceEuler3D`, `IntegralGeometry.integral_lineSliceEuler3D_of_convexBody`, `IntegralGeometry.integrable_integral_lineSliceEuler3D`
- `IntegralGeometry.croftonSurfaceArea3D`, `IntegralGeometry.croftonSurfaceArea3D_def`, `IntegralGeometry.croftonSurfaceArea3D_empty`, `IntegralGeometry.croftonSurfaceArea3D_singleton`, `IntegralGeometry.croftonSurfaceArea3D_eq_three_mul_quermassintegralMixed`, `IntegralGeometry.croftonSurfaceArea3D_biUnion_eq_nerve`, `IntegralGeometry.croftonSurfaceArea3D_nonneg_of_isClosed`, `IntegralGeometry.croftonSurfaceArea3D_nonneg`, `IntegralGeometry.croftonSurfaceArea3D_union_add_inter`, `IntegralGeometry.croftonSurfaceArea3D_union_of_disjoint`, `IntegralGeometry.croftonSurfaceArea3D_vadd`, `IntegralGeometry.croftonSurfaceArea3D_image_affineIsometryEquiv`, `IntegralGeometry.croftonSurfaceArea3D_image_linearIsometryEquiv`, `IntegralGeometry.croftonSurfaceArea3D_closedBall`
- `IntegralGeometry.planeSlice3D`, `IntegralGeometry.planeSlice3D_def`, `IntegralGeometry.mem_planeSlice3D`, `IntegralGeometry.planeSlice3D_empty`, `IntegralGeometry.planeSlice3D_biUnion`, `IntegralGeometry.planeSlice3D_biInter`, `IntegralGeometry.isCompact_planeSlice3D`, `IntegralGeometry.convex_planeSlice3D`, `IntegralGeometry.isConvexRing2D_planeSlice3D`
- `IntegralGeometry.planeSliceEuler3D`, `IntegralGeometry.planeSliceEuler3D_def`, `IntegralGeometry.planeSliceEuler3D_biUnion_eq_sum`, `IntegralGeometry.integrable_planeSliceEuler3D_of_isCompact_convex`, `IntegralGeometry.integrable_planeSliceEuler3D`, `IntegralGeometry.integral_planeSliceEuler3D_of_convexBody`, `IntegralGeometry.integrable_integral_planeSliceEuler3D`
- `IntegralGeometry.croftonMeanCurvature3D`, `IntegralGeometry.croftonMeanCurvature3D_def`, `IntegralGeometry.croftonMeanCurvature3D_empty`, `IntegralGeometry.croftonMeanCurvature3D_singleton`, `IntegralGeometry.croftonMeanCurvature3D_eq_four_mul_pi_mul_meanRadius`, `IntegralGeometry.croftonMeanCurvature3D_biUnion_eq_nerve`, `IntegralGeometry.croftonMeanCurvature3D_nonneg_of_convexBody`, `IntegralGeometry.croftonMeanCurvature3D_union_add_inter`, `IntegralGeometry.croftonMeanCurvature3D_union_of_disjoint`, `IntegralGeometry.croftonMeanCurvature3D_vadd`, `IntegralGeometry.croftonMeanCurvature3D_image_affineIsometryEquiv`, `IntegralGeometry.croftonMeanCurvature3D_image_linearIsometryEquiv`, `IntegralGeometry.croftonMeanCurvature3D_closedBall`
- `IntegralGeometry.volume_real_union_add_inter`, `IntegralGeometry.volume_real_image_affineIsometryEquiv`, `IntegralGeometry.valuation_chain_telescoping`, `IntegralGeometry.volume_real_chain_telescoping`, `IntegralGeometry.croftonSurfaceArea3D_chain_telescoping`, `IntegralGeometry.croftonMeanCurvature3D_chain_telescoping`, `IntegralGeometry.hadwigerEuler3D_chain_telescoping`
- `IntegralGeometry.croftonSurfaceArea3D_unitBall`, `IntegralGeometry.croftonMeanCurvature3D_unitBall`, `IntegralGeometry.croftonSurfaceArea3D_two_touching_unitBalls`, `IntegralGeometry.croftonMeanCurvature3D_two_touching_unitBalls`, `IntegralGeometry.volume_real_two_touching_unitBalls`, `IntegralGeometry.hadwigerEuler3D_two_touching_unitBalls`, `IntegralGeometry.two_intersecting_vs_three_chain_counterexample`

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MorphometricValuations3D (Morphometric Valuations on the 3D Convex Ring). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MorphometricValuations3D (Morphometric Valuations on the 3D Convex Ring). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MorphometricValuations3D (Morphometric Valuations on the 3D Convex Ring). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MorphometricValuations3D (Morphometric Valuations on the 3D Convex Ring). (15 declarations; Groemer 1978; Klain 1995; Federer 1959)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MorphometricValuations3D (Morphometric Valuations on the 3D Convex Ring). (7 declarations; Groemer 1978; Klain 1995; Federer 1959)

**Sources**: [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Groemer 1978](https://doi.org/10.2140/pjm.1978.75.397), *On the extension of additive functionals on classes of convex sets*; [Klain 1995](https://doi.org/10.1112/s0025579300014625), *A short proof of Hadwiger's characterization theorem*; [Federer 1959](https://doi.org/10.1090/s0002-9947-1959-0110078-1), *Curvature Measures*


### Multi-Scale Closed-Ball Cantor Trees, Frostman Measures, and Pure $1$-Unrectifiability

`PaperLib.Geometry.Integral.MultiscaleBallTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/MultiscaleBallTree.lean) · 82 public theorems · 15 definitions · 963 lines

Flags: 2 formalization caveats

This module formalizes $b$-ary multi-scale closed-ball Cantor trees (`MultiscaleBallTree b E`), proving symbolic coding surjectivity and homeomorphism from $\{0, \dots, b - 1\}^{\mathbb{N}}$, the upper bound $\mathcal{H}^1(K_T) \le 2 r_0$, the pushed-forward Cantor uniform $1$-Frostman probability measure $\mu_T$ and positivity $\mathcal{H}^1(K_T) > 0$ under annular separation, pure $1$-unrectifiability of annular-separated limit sets in finite-dimensional real normed Borel spaces, and explicit positive and negative planar $3$-disk witnesses in $\mathbb{C}$.

**Main declarations**

- `MultiscaleBallTree`, `MultiscaleBallTree.scaleRadius`, `MultiscaleBallTree.piece`, `MultiscaleBallTree.levelUnion`, `MultiscaleBallTree.limitSet`: $b$-ary closed-ball tree data, scale radius $r_0 / b^k$, pieces, level unions, and Cantor intersection $K_T$.
- `MultiscaleBallTree.IsNested`, `MultiscaleBallTree.IsAnnularSeparated`: nested piece inclusion and sibling center separation $(2 r_0 + \gamma) / b^{k+1}$.
- `MultiscaleBallTree.codingMap`, `MultiscaleBallTree.codingHomeomorph`: symbolic coding map from `ℕ → Fin b` onto `T.limitSet`, promoted to a homeomorphism under annular separation.
- `MultiscaleBallTree.cantorUniformMeasure`, `MultiscaleBallTree.frostmanMeasure`, `MultiscaleBallTree.frostmanConstant`: infinite product uniform measure on `ℕ → Fin b`, its pushforward probability measure on $K_T$, and $\mu_T(B(z, \rho)) \le \max(2 b / \gamma, 1)\,\rho$.
- `MultiscaleBallTree.purelyUnrectifiable_one_limitSet`: pure $1$-unrectifiability of $K_T$.
- `MultiscaleBallTree.planarThreeDiskTree`, `MultiscaleBallTree.planarNegGapTree`: planar $3$-disk similarity Cantor tree and negative witness in $\mathbb{C}$.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MultiscaleBallTree (Multi-Scale Closed-Ball Cantor Trees, Frostman Measures, and Pure -Unrectifiability). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MultiscaleBallTree (Multi-Scale Closed-Ball Cantor Trees, Frostman Measures, and Pure -Unrectifiability). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MultiscaleBallTree (Multi-Scale Closed-Ball Cantor Trees, Frostman Measures, and Pure -Unrectifiability). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MultiscaleBallTree (Multi-Scale Closed-Ball Cantor Trees, Frostman Measures, and Pure -Unrectifiability). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MultiscaleBallTree (Multi-Scale Closed-Ball Cantor Trees, Frostman Measures, and Pure -Unrectifiability). (15 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)
- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.MultiscaleBallTree (Multi-Scale Closed-Ball Cantor Trees, Frostman Measures, and Pure -Unrectifiability). (7 declarations; Mattila 1990; Nazarov, Peres & Volberg 2010; Bateman & Volberg 2010)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Mattila 2015](https://doi.org/10.1017/cbo9781316227619), *Fourier Analysis and Hausdorff Dimension*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*; [Nazarov, Peres & Volberg 2010](https://doi.org/10.1090/s1061-0022-2010-01133-6), *The power law for the Buffon needle probability of the four-corner Cantor set*; [Bateman & Volberg 2010](https://doi.org/10.4310/mrl.2010.v17.n5.a12), *An estimate from below for the Buffon needle probability of the four-corner Cantor set*


### One-Dimensional Pure Unrectifiability, Measurable Hulls, and Derivative-Measure Estimates

`PaperLib.Geometry.Integral.PureUnrectifiability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/PureUnrectifiability.lean) · 13 public theorems · 0 definitions · 365 lines

This module builds on the canonical pure $k$-unrectifiability predicate `MeasureTheory.PurelyUnrectifiable` (`PaperLib.MeasureTheory.Geometric.PurelyUnrectifiable`), establishing the one-dimensional Lipschitz-curve characterization on finite-dimensional real normed Borel spaces, measurable-hull preservation in complete extended metric Borel spaces (together with one-dimensional `μH[1]` specializations), reusable one-dimensional derivative-measure and anti-Lipschitz volume estimates, and concrete nontrivial witnesses on $\mathbb{R}$ and $\mathbb{C}$.

**Main declarations**

- `MeasureTheory.purelyUnrectifiable_one_iff`: curve characterization of pure $1$-unrectifiability on finite-dimensional real normed Borel spaces via global Lipschitz maps $g : \mathbb{R} \to V$.
- `MeasureTheory.purelyUnrectifiable_of_subset_measurableSet_measure_eq`, `MeasureTheory.purelyUnrectifiable_toMeasurable`, `MeasureTheory.purelyUnrectifiable_one_of_subset_measurableSet_measure_eq`, `MeasureTheory.purelyUnrectifiable_one_toMeasurable`: measurable-hull preservation of pure $k$-unrectifiability in complete extended metric Borel spaces under finite Hausdorff measure.
- `MeasureTheory.hausdorffMeasure_one_image_eq_zero_of_hasDerivAt_zero`: if $g : \mathbb{R} \to F$ has derivative $0$ at every point of $S \subseteq \mathbb{R}$, then $\mathcal{H}^1(g(S)) = 0$.
- `MeasureTheory.volume_le_of_mul_dist_le`: one-dimensional anti-Lipschitz volume comparison $\lambda_1(T) \le c^{-1}\,\lambda_1(h(T))$ from $c \cdot d(x, y) \le d(h(x), h(y))$ on $T$.
- `MeasureTheory.volume_image_pos_of_forall_hasDerivAt_ne_zero`: if $S \subseteq \mathbb{R}$ has positive Lebesgue measure and $h : \mathbb{R} \to \mathbb{R}$ has nonzero derivative everywhere on $S$, then $h(S)$ has positive Lebesgue measure.
- `MeasureTheory.volume_preimage_differentiableAt_deriv_ne_zero_pos`: Rademacher and critical-set nullity lower bound showing that if $\mathcal{H}^1(A \cap \mathrm{range}\,g) > 0$ for a Lipschitz curve $g : \mathbb{R} \to E$ in a finite-dimensional real normed Borel space, then the regular preimage $\{t \in \mathbb{R} \mid g(t) \in A,\; g \text{ diff. at } t,\; g'(t) \neq 0\}$ has positive Lebesgue measure.
- `MeasureTheory.purelyUnrectifiable_one_singleton_real`, `MeasureTheory.not_purelyUnrectifiable_one_Icc_real`, `MeasureTheory.purelyUnrectifiable_one_singleton_complex`, `MeasureTheory.not_purelyUnrectifiable_one_image_ofReal_Icc_complex`: concrete positive and negative witnesses for pure $1$-unrectifiability on $\mathbb{R}$ and $\mathbb{C}$.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.PureUnrectifiability (One-Dimensional Pure Unrectifiability, Measurable Hulls, and Derivative-Measure Estimates). (13 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 1985](https://doi.org/10.1017/cbo9780511623738), *The Geometry of Fractal Sets*; [Besicovitch 1938](https://doi.org/10.1007/bf01448943), *On the fundamental geometrical properties of linearly measurable plane sets of points (II)*; [Besicovitch 1939](https://doi.org/10.1007/bf01597361), *On the fundamental geometrical properties of linearly measurable plane sets of points (III)*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*


### Empty-Sector Rectifiability and Compact Besicovitch Planar Projection

`PaperLib.Geometry.Integral.SectorCollision` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Integral/SectorCollision.lean) · 5 public theorems · 7 definitions · 1,086 lines

Geometric sector-collision engine for Besicovitch's planar projection theorem on purely $1$-unrectifiable subsets of $\mathbb{C}$:

- **Empty-sector rectifiability** (`ae_hausdorffMeasure_one_inter_planarUpperSector_pos`, `ae_restrict_hausdorffMeasure_one_inter_planarUpperSector_pos`): for purely $1$-unrectifiable $F \subseteq \mathbb{C}$, $\theta \in \mathbb{R}$, and $0 < s \le 1$, at $\mathcal{H}^1$-almost every $z \in F$ every open upper sector `planarUpperSector θ s R z` ($R > 0$) meets $F$ in positive $\mathcal{H}^1$ measure.
- **Compact Besicovitch planar projection** (`ae_volume_image_lineProjCoord_eq_zero_of_isCompact`): for compact purely $1$-unrectifiable $K \subseteq \mathbb{C}$ with $\mathcal{H}^1(K) < \infty$, `volume (lineProjCoord θ '' K) = 0` for Lebesgue-almost every $\theta \in [0, \pi]$.
- **Sharpness witnesses** on $\mathrm{ofReal}([0, 1]) \subseteq \mathbb{C}$ (`not_ae_restrict_hausdorffMeasure_one_inter_planarUpperSector_pos_ofReal_Icc`, `not_ae_volume_image_lineProjCoord_eq_zero_ofReal_Icc`).

**Main declarations**

- `ae_hausdorffMeasure_one_inter_planarUpperSector_pos`, `ae_restrict_hausdorffMeasure_one_inter_planarUpperSector_pos`: empty-sector rectifiability.
- `ae_volume_image_lineProjCoord_eq_zero_of_isCompact`: compact Besicovitch planar projection.
- `not_ae_restrict_hausdorffMeasure_one_inter_planarUpperSector_pos_ofReal_Icc`, `not_ae_volume_image_lineProjCoord_eq_zero_ofReal_Icc`: unit-segment sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Proved geometric theorems, analytic estimates, and identities in Integral.SectorCollision (Empty-Sector Rectifiability and Compact Besicovitch Planar Projection). (5 declarations; Besicovitch 1938; Besicovitch 1939; Mattila 1990)

**Sources**: [Mattila 1995](https://doi.org/10.1017/cbo9780511623813), *Geometry of Sets and Measures in Euclidean Spaces*; [Falconer 1985](https://doi.org/10.1017/cbo9780511623738), *The Geometry of Fractal Sets*; [Besicovitch 1938](https://doi.org/10.1007/bf01448943), *On the fundamental geometrical properties of linearly measurable plane sets of points (II)*; [Besicovitch 1939](https://doi.org/10.1007/bf01597361), *On the fundamental geometrical properties of linearly measurable plane sets of points (III)*; [Mattila 1990](https://openalex.org/W2973442693), *Orthogonal projections, Riesz capacities, and Minkowski content*


