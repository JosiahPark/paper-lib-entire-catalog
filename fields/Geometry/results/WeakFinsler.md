# Weak Finsler

Area `PaperLib.Geometry.WeakFinsler` of DeepMind's PaperLib: 8 modules, 558 public theorems, 80 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 147 | Extended Weak Metrics, Balls, and Geodesics |
| `FunkDistance` | 93 | The Funk Weak Metric, Boundary Exit Points, and Basic Properties |
| `FunkGeodesics` | 33 | Funk Geodesics, Strict Triangle Inequality, and Geodesic Convexity |
| `FunkGeometry` | 36 | Funk Balls, Spheres, Homotheties, and Boundary Reconstruction |
| `MinkowskiFun` | 69 | Minkowski Functionals, Support Hyperplanes, Strict Convexity, and Minkowski Weak Metrics |
| `PathLength` | 56 | Interval Paths, Path Groupoids, and Weak Length Structures |
| `Tautological` | 52 | Tautological Weak Finsler Structure and Coincidence with the Funk Weak Metric |
| `WeakLength` | 72 | Weak Finsler Structures, Lagrangians, and Piecewise-$C^1$ Weak Length |

### Extended Weak Metrics, Balls, and Geodesics

`PaperLib.Geometry.WeakFinsler.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WeakFinsler/Basic.lean) · 147 public theorems · 21 definitions · 1,081 lines

This module develops extended ($\mathbb{R}_{\ge 0}^\infty$-valued) weak metrics (`Metric.IsWeakEMetric`), i.e., oriented extended pseudometrics without symmetry or separation assumptions, together with their symmetry, finiteness, and strong/weak separation properties; bridges to `QuasiUniformity.IsQuasiPseudometric`, `Metric.IsWeakMetric`, `Metric.symmetrizeDist`, and `PseudoEMetricSpace`; forward and backward open balls, closed balls, and spheres in both $\mathbb{R}_{\ge 0}^\infty$-valued and $\mathbb{R}$-valued settings; weak-metric geodesics, geodesic segments, and geodesically convex sets; and concrete positive and negative witnesses including the Lawvere extended metric on $\mathbb{R}$, the discrete $\top$-off-diagonal extended metric on `Bool`, and the zero extended metric on `Bool`.

**Main declarations**

- `Metric.IsWeakEMetric`, `Metric.dualEDist`, `Metric.IsWeakEMetric.dual`, `Metric.IsWeakEMetric.pullback`, `Metric.isWeakEMetric_edist`, `Metric.isWeakEMetric_ofReal_of_isQuasiPseudometric`, `Metric.IsWeakEMetric.toReal_isQuasiPseudometric`: extended weak metrics, duality, pullback along arbitrary maps, `edist` specialization, and bridges between $\mathbb{R}_{\ge 0}^\infty$-valued weak metrics and $\mathbb{R}$-valued quasi-pseudometrics.
- `Metric.IsWeakEMetric.IsSymmetric`, `Metric.IsWeakEMetric.IsFinite`, `Metric.IsWeakEMetric.IsStronglySeparating`, `Metric.IsWeakEMetric.IsWeaklySeparating`, `Metric.isWeakMetric_toReal_of_isStronglySeparating`, `Metric.isWeakMetric_symmetrizeDist_toReal_of_isWeaklySeparating`: symmetry, finiteness, strong and weak point separation, their equivalence under symmetry, and bridges to `Metric.IsWeakMetric`.
- `Metric.forwardOpenEBall`, `Metric.backwardOpenEBall`, `Metric.forwardClosedEBall`, `Metric.backwardClosedEBall`, `Metric.forwardESphere`, `Metric.backwardESphere`, `Metric.backwardOpenBall`, `Metric.forwardSphere`, `Metric.backwardSphere`: forward and backward extended balls and spheres and real-valued backward open balls and spheres complementing `QuasiUniformity.forwardOpenBall` and `QuasiUniformity.forwardClosedBall`.
- `Metric.IsWeakGeodesicOn`, `Metric.IsWeakGeodesicSegment`, `Metric.IsWeakGeodesicallyConvex`, `Metric.isWeakGeodesicOn_ofReal_iff`, `Metric.isWeakGeodesicSegment_ofReal_iff`, `Metric.isWeakGeodesicallyConvex_ofReal_iff`: weak-metric geodesics, oriented geodesic segments, geodesically convex sets, reparametrization and restriction closure, intersection stability, and equivalence with real-valued weak-metric geodesics via `ENNReal.ofReal`.
- `Metric.lawvereEDist`, `Metric.discreteTopBoolEDist`, `Metric.zeroBoolEDist`: Lawvere metric on $\mathbb{R}$ (finite, asymmetric, weakly separating, not strongly separating, with monotone maps as geodesics), discrete $\top$-off-diagonal metric on `Bool` (symmetric, strongly separating, not finite), and zero metric on `Bool` (symmetric, finite, not weakly separating).

**Sources**: [Bao, Chern & Shen 2000](https://doi.org/10.1007/978-1-4612-1268-3), *An Introduction to Riemann-Finsler Geometry*; [Ohta 2021](https://doi.org/10.1007/978-3-030-80650-7), *Comparison Finsler Geometry*; [Wilson 1931](https://doi.org/10.2307/2371174), *On Quasi-Metric Spaces*; [Shen 2001](https://doi.org/10.1142/9789812811622), *Lectures on Finsler Geometry*


### The Funk Weak Metric, Boundary Exit Points, and Basic Properties

`PaperLib.Geometry.WeakFinsler.FunkDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WeakFinsler/FunkDistance.lean) · 93 public theorems · 12 definitions · 1,294 lines

Flags: 1 formalization caveat

This module develops Euclidean rays and boundary exit points (`Convex.euclideanRay`, `Convex.boundaryExitPt`) on open convex domains in real normed and inner product spaces, the Funk weak metric (`Metric.funkDist`, `Metric.funkSubDist`, `Metric.funkEDist`) with its forward and reverse Minkowski functional formulas, Funk balls and spheres, the directed triangle inequality, affine isometric invariance and affine subspace restriction, two-sided Euclidean ball bounds, strong separation and forward/backward topology coincidence on bounded domains, the intersection maximum formula, boundary blow-up and reverse boundedness, global unboundedness on proper domains, and the closed-form formula on the open upper half-plane (`Convex.upperHalfPlane`).

**Main declarations**

- `Convex.euclideanRay`, `Convex.boundaryExitPt`, `Convex.one_lt_radialExtent_sub`, `Convex.radialExtent_sub_lt_top`, `Convex.one_lt_toReal_radialExtent_sub`, `Convex.boundaryExitPt_mem_frontier`, `Convex.euclideanRay_inter_frontier_eq_singleton`, `Convex.norm_sub_boundaryExitPt_left`, `Convex.norm_sub_boundaryExitPt_right`: Euclidean rays, boundary exit points, unique ray-frontier intersection, and exit-point norm identities.
- `Metric.funkDist`, `Metric.funkSubDist`, `Metric.funkEDist`, `Metric.funkDist_nonneg`, `Metric.funkDist_eq_zero_iff`, `Metric.funkDist_pos_iff`, `Metric.funkDist_eq_neg_log_one_sub`, `Metric.funkDist_eq_log_one_add`, `Metric.funkDist_anti`, `Metric.funkDist_triangle`, `Metric.isQuasiPseudometric_funkSubDist`, `Metric.isWeakEMetric_funkEDist`, `Metric.isFinite_funkEDist`: the Funk weak metric $F_\Omega$, forward/reverse Minkowski formulas, inclusion antitonicity, directed triangle inequality, and weak-metric instances.
- `Metric.funkForwardOpenBall`, `Metric.funkBackwardOpenBall`, `Metric.funkForwardClosedBall`, `Metric.funkBackwardClosedBall`, `Metric.funkForwardSphere`, `Metric.funkBackwardSphere`: Funk open/closed balls and spheres in $\Omega$ with subtype-ball image bridges.
- `Metric.funkDist_univ`, `Metric.funkDist_preimage_affineIsometry`, `Metric.funkDist_preimage_affineIsometryEquiv`, `Metric.funkDist_preimage_affineSubspace_affineIsometry`, `Metric.funkDist_preimage_affineSubspace_equiv`: vanishing on `Set.univ`, affine isometric invariance, and affine subspace restriction via `AffineSubspace.subtypeₐᵢ`.
- `Metric.neg_log_one_sub_div_le_funkDist`, `Metric.funkDist_le_neg_log_one_sub_div`, `Metric.log_one_add_div_le_funkDist`, `Metric.funkDist_le_log_one_add_div`, `Metric.funkDist_bounds_of_ball_subset_of_subset_ball`, `Metric.isWeakMetric_funkSubDist`, `Metric.isStronglySeparating_funkEDist`, `Metric.weakMetricTopology_funkSubDist_eq`, `Metric.weakMetricTopology_dualPremetric_funkSubDist_eq`, `Metric.tendsto_funkDist_right_zero_iff`, `Metric.tendsto_funkDist_left_zero_iff`: two-sided ball comparisons, strong separation, and topology/convergence equivalences on bounded domains.
- `Metric.funkDist_inter`, `Metric.tendsto_funkDist_atTop_of_tendsto_frontier`, `Metric.bddAbove_range_funkDist_of_tendsto`, `Metric.funkDist_tendsto_atTop_and_bddAbove_of_tendsto_frontier`, `Metric.not_bddAbove_range_funkDist`, `Convex.upperHalfPlane`, `Metric.funkDist_upperHalfPlane`, `Metric.not_isSymmetric_funkEDist_upperHalfPlane`, `Metric.not_isStronglySeparating_funkEDist_upperHalfPlane`, `Metric.isAsymmetricWeakMetric_funkSubDist_unitDisk`: intersection maximum formula, boundary blow-up and reverse boundedness, unboundedness on proper domains, upper half-plane formula, and concrete witnesses.

**Sources**: [Bao, Chern & Shen 2000](https://doi.org/10.1007/978-1-4612-1268-3), *An Introduction to Riemann-Finsler Geometry*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Berwald 1929](https://doi.org/10.1007/bf01187782), *Über dien-dimensionalen Geometrien konstanter Krümmung, in denen die Geraden die kürzesten sind*; [Shen 2001](https://doi.org/10.1142/9789812811622), *Lectures on Finsler Geometry*


### Funk Geodesics, Strict Triangle Inequality, and Geodesic Convexity

`PaperLib.Geometry.WeakFinsler.FunkGeodesics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WeakFinsler/FunkGeodesics.lean) · 33 public theorems · 2 definitions · 1,207 lines

Flags: 1 formalization caveat

This module develops the geodesic and strict-convexity geometry of the Funk weak metric (`Metric.funkDist`, `Metric.funkSubDist`, `Metric.funkEDist`) on open convex domains $\Omega \subseteq E$:

1. **Collinear additivity and affine Funk geodesics**: oriented additivity along affine segments, clamped affine segment parametrizations (`Metric.affineFunkSegment`), and geodesic weak-metric connectedness of $(\Omega, F_\Omega)$.
2. **Boundary-segment non-uniqueness**: piecewise affine concatenations (`Metric.piecewiseAffineFunkSegment`), collinear-like Funk additivity across rays exiting through a common boundary segment, and explicit construction of non-affine weak geodesic segments when $\partial\Omega$ contains a nontrivial line segment.
3. **Strict triangle inequality at exposed boundary points**: strict triangle inequality whenever the ray exit point admits a support hyperplane meeting $\partial\Omega$ uniquely, together with its global specialization to non-collinear triples in bounded strictly convex domains.
4. **Uniqueness of geodesic segments and equivalence of convexities**: monotone affine reparametrization of arbitrary weak geodesic segments on bounded strictly convex domains and equivalence between Euclidean convexity and weak geodesic convexity.

**Main declarations**

- `Metric.funkDist_affine_comb_add`, `Metric.funkDist_add_of_mem_segment`, `Metric.affineFunkSegment`, `Metric.isWeakGeodesicOn_affineFunkSegment`, `Metric.isWeakGeodesicSegment_affineFunkSegment_of_lt`, `Metric.isWeakGeodesicSegment_affineFunkSegment`, `Metric.exists_isWeakGeodesicSegment_funkEDist`: collinear additivity and affine Funk geodesics.
- `Metric.piecewiseAffineFunkSegment`, `Metric.isWeakGeodesicSegment_piecewiseAffineFunkSegment_of_add_eq`, `Metric.funkDist_add_eq_of_ray_inter_frontier_segment`, `Metric.isWeakGeodesicSegment_piecewiseAffineFunkSegment_of_ray_inter_frontier_segment`, `Metric.exists_nonAffine_funkGeodesicSegment_of_segment_subset_frontier`: piecewise affine Funk paths and non-uniqueness of geodesics in the presence of flat boundary segments.
- `Metric.funkDist_lt_add_of_isSupportHyperplaneAt_unique_inter`, `Metric.collinear_triple_iff_exists_segment_subset`, `Metric.funkDist_lt_add_of_not_collinear`, `Metric.funkDist_lt_add_of_not_subset_segment`: strict triangle inequality at exposed boundary points and on bounded strictly convex domains.
- `Metric.exists_monotoneOn_param_of_isWeakGeodesicSegment_funkEDist`, `Metric.image_coe_subset_segment_of_isWeakGeodesicSegment_funkEDist`, `Metric.image_coe_eq_segment_of_isWeakGeodesicSegment_funkEDist`, `Metric.convex_image_val_iff_isWeakGeodesicallyConvex_funkEDist`, `Metric.convex_iff_isWeakGeodesicallyConvex_preimage_funkEDist`: monotone reparametrization uniqueness of Funk geodesic segments and equivalence of affine and geodesic convexities.

**Sources**: [Bao, Chern & Shen 2000](https://doi.org/10.1007/978-1-4612-1268-3), *An Introduction to Riemann-Finsler Geometry*; [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Berwald 1929](https://doi.org/10.1007/bf01187782), *Über dien-dimensionalen Geometrien konstanter Krümmung, in denen die Geraden die kürzesten sind*; [Shen 2001](https://doi.org/10.1142/9789812811622), *Lectures on Finsler Geometry*


### Funk Balls, Spheres, Homotheties, and Boundary Reconstruction

`PaperLib.Geometry.WeakFinsler.FunkGeometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WeakFinsler/FunkGeometry.lean) · 36 public theorems · 1 definitions · 1,031 lines

This module develops the metric-ball and sphere geometry of the Funk weak metric (`Metric.funkDist`, `Metric.funkSubDist`, `Metric.funkEDist`) on open convex domains $\Omega \subseteq E$:

1. **Affine dilate formulas and convexity of Funk balls**: explicit affine-dilate descriptions and Euclidean convexity of all four Funk ball families (`Metric.funkForwardOpenBall`, `Metric.funkBackwardOpenBall`, `Metric.funkForwardClosedBall`, `Metric.funkBackwardClosedBall`), together with non-convexity benchmarks for unit-disk Funk spheres (`Metric.not_convex_funkForwardSphere_unitDisk`, `Metric.not_convex_funkBackwardSphere_unitDisk`).
2. **Right-sphere homothety, compactness, and boundary reconstruction**: affine dilate and homothety formulas for forward and backward Funk spheres, compactness characterizations, non-compactness of balls on unbounded domains, local boundary and domain reconstruction from any positive-radius forward Funk sphere, and positive affine dilatations (`Metric.funkSphereDilatation`) mapping any right sphere bijectively onto any other.
3. **Geodesic convexity of Funk balls**: weak geodesic convexity of all four Funk ball families on bounded strictly convex domains.

**Main declarations**

- `Metric.funkForwardOpenBall_eq_empty_of_nonpos`, `Metric.funkBackwardOpenBall_eq_empty_of_nonpos`, `Metric.funkForwardClosedBall_zero`, `Metric.funkBackwardClosedBall_zero`, `Metric.funkForwardOpenBall_eq_vadd_smul`, `Metric.funkForwardClosedBall_eq_vadd_smul`, `Metric.funkBackwardOpenBall_eq_inter_vadd_smul`, `Metric.funkBackwardClosedBall_eq_inter_vadd_smul`, `Metric.convex_funkForwardOpenBall`, `Metric.convex_funkForwardClosedBall`, `Metric.convex_funkBackwardOpenBall`, `Metric.convex_funkBackwardClosedBall`, `Metric.not_convex_funkForwardSphere_unitDisk`, `Metric.not_convex_funkBackwardSphere_unitDisk`: ball formulas, ball convexity, and sphere non-convexity witnesses.
- `Metric.funkForwardSphere_eq_vadd_smul_of_pos`, `Metric.funkBackwardSphere_zero`, `Metric.funkBackwardSphere_eq_inter_vadd_smul`, `Metric.isCompact_funkForwardSphere`, `Metric.isCompact_funkForwardClosedBall`, `Metric.isCompact_preimage_val_funkForwardSphere`, `Metric.isCompact_preimage_val_funkForwardClosedBall`, `Metric.not_isCompact_funkForwardOpenBall_of_not_isBounded`, `Metric.not_isCompact_funkForwardClosedBall_of_not_isBounded`, `Metric.not_isCompact_funkBackwardOpenBall_of_not_isBounded`, `Metric.isClosed_funkBackwardSphere_of_subset`, `Metric.isCompact_funkBackwardSphere_of_subset`, `Metric.not_isCompact_funkBackwardSphere_unitDisk`: sphere formulas and compactness results.
- `Metric.frontier_eq_vadd_inv_smul_funkForwardSphere`, `Metric.funkSphereDilatation`, `Metric.bijOn_funkSphereDilatation`, `Metric.funkSphereDilatation_eq_translation`, `Metric.funkSphereDilatation_apply_ne_of_ne`: boundary reconstruction and positive affine dilatations between right Funk spheres.
- `Metric.isWeakGeodesicallyConvex_funkForwardOpenBall`, `Metric.isWeakGeodesicallyConvex_funkBackwardOpenBall`, `Metric.isWeakGeodesicallyConvex_funkForwardClosedBall`, `Metric.isWeakGeodesicallyConvex_funkBackwardClosedBall`: geodesic convexity of Funk balls.

**Sources**: [Bao, Chern & Shen 2000](https://doi.org/10.1007/978-1-4612-1268-3), *An Introduction to Riemann-Finsler Geometry*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Berwald 1929](https://doi.org/10.1007/bf01187782), *Über dien-dimensionalen Geometrien konstanter Krümmung, in denen die Geraden die kürzesten sind*; [Shen 2001](https://doi.org/10.1142/9789812811622), *Lectures on Finsler Geometry*


### Minkowski Functionals, Support Hyperplanes, Strict Convexity, and Minkowski Weak Metrics

`PaperLib.Geometry.WeakFinsler.MinkowskiFun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WeakFinsler/MinkowskiFun.lean) · 69 public theorems · 6 definitions · 1,385 lines

Flags: 1 formalization caveat

This module develops the radial extent and basepoint-dependent extended Minkowski functional (`Convex.radialExtent`, `Convex.minkowskiFun`) of subsets $\Omega \subseteq E$ of a real vector space, support hyperplanes and strict convexity of open convex domains in real inner product spaces (`Convex.IsSupportHyperplane`, `Convex.IsSupportHyperplaneAt`, `Convex.IsStrictlyConvexDomain`), and the translation-invariant extended weak metric (`Metric.minkowskiWeakMetric`) induced by a convex set containing the origin.

**Main declarations**

- `Convex.radialExtent`, `Convex.minkowskiFun`: radial extent $r_\Omega(x, \xi) = \sup\{t \ge 0 \mid x + t\xi \in \Omega\}$ in $\mathbb{R}_{\ge 0}^\infty$ and extended Minkowski functional $\mu_{\Omega, x}(\xi) = r_\Omega(x, \xi)^{-1}$, together with infimum and `gauge` representations, ray characterization of vanishing, positive homogeneity, subadditivity, convexity, finiteness/continuity/Lipschitz regularity at interior basepoints, closed and intrinsic-interior sublevel characterizations, invariance under passing to `intrinsicInterior` / `interior` / `closure`, and explicit closed-form formulas on Euclidean balls and half-spaces.
- `Convex.IsSupportHyperplane`, `Convex.IsSupportHyperplaneAt`, `Convex.exists_isSupportHyperplaneAt_of_mem_frontier`: affine support hyperplanes of subsets of real inner product spaces and Hahn–Banach existence at every frontier point of a convex set in finite dimensions.
- `Convex.IsStrictlyConvexDomain`, `Convex.isStrictlyConvexDomain_iff_unique_frontier_inter`, `Convex.isStrictlyConvexDomain_iff_disjoint_supportHyperplaneAt`, `Convex.isStrictlyConvexDomain_iff_unique_max_on_frontier`, `Convex.isStrictlyConvexDomain_ball`, `Convex.not_isStrictlyConvexDomain_unitSquare`: strict convexity of open convex domains, its support-hyperplane and linear-functional characterizations, and positive/negative witnesses (Euclidean balls vs. the open unit square in $\mathbb{R}^2$).
- `Metric.minkowskiWeakMetric`, `Metric.isWeakEMetric_minkowskiWeakMetric`, `Metric.isFinite_minkowskiWeakMetric_iff`, `Metric.isSymmetric_minkowskiWeakMetric_iff_of_isClosed`, `Metric.isSymmetric_minkowskiWeakMetric_iff_of_isOpen`, `Metric.isStronglySeparating_minkowskiWeakMetric_iff_of_isClosed`, `Metric.isStronglySeparating_minkowskiWeakMetric_iff_of_isOpen`, `Metric.isWeaklySeparating_minkowskiWeakMetric_iff_of_isClosed`, `Metric.isWeaklySeparating_minkowskiWeakMetric_iff_of_isOpen`, `Metric.forwardESphere_minkowskiWeakMetric_eq`, `Metric.forwardESphere_minkowskiWeakMetric_one_eq_frontier_of_isOpen`, `Metric.forwardESphere_minkowskiWeakMetric_one_eq_frontier_of_isClosed`, `Metric.isWeakGeodesicOn_line_minkowskiWeakMetric`: the Minkowski extended weak metric $\delta_\Omega(x, y) = \mu_{\Omega, 0}(y - x)$, exact geometric characterizations of finiteness, symmetry, strong separation, and weak separation, forward sphere homothety and unit-sphere boundary identification, and straight-ray weak geodesics.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Schneider 2014](https://doi.org/10.1017/cbo9781139003858), *Convex Bodies: The Brunn–Minkowski Theory*; [Bao, Chern & Shen 2000](https://doi.org/10.1007/978-1-4612-1268-3), *An Introduction to Riemann-Finsler Geometry*; [Shen 2001](https://doi.org/10.1142/9789812811622), *Lectures on Finsler Geometry*


### Interval Paths, Path Groupoids, and Weak Length Structures

`PaperLib.Geometry.WeakFinsler.PathLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WeakFinsler/PathLength.lean) · 56 public theorems · 16 definitions · 538 lines

Flags: 1 formalization caveat

This module formalizes interval paths (`Metric.IntervalPath`) with concatenation, reversal, restriction, and reparametrization; path groupoids (`Metric.IsPathGroupoid`); weak length structures (`Metric.IsWeakLengthStructure`) with reversibility and separation properties; and the induced extended weak metric (`Metric.weakLengthDist`), together with concrete discrete and linear witnesses.

**Main declarations**

- `Metric.IntervalPath`: interval paths $\gamma : [a, b] \to X$ with `startPt`, `endPt`, `const`, `IsConstant`, `concat`, `reverse`, `restrict`, and `reparam`.
- `Metric.IsPathGroupoid`, `Metric.isPathGroupoid_univ`: path groupoids closed under constants, concatenation, subinterval restriction, and agreement on $[a, b]$.
- `Metric.IsWeakLengthStructure`, `Metric.IsWeakLengthStructure.IsReversible`, `Metric.IsWeakLengthStructure.IsSeparating`, `Metric.IsWeakLengthStructure.restrict_add`: weak length structures on $(X, \Gamma)$ and subinterval additivity.
- `Metric.weakLengthDist`, `Metric.weakLengthDist_le_of_mem`, `Metric.isWeakEMetric_weakLengthDist`, `Metric.isSymmetric_weakLengthDist_of_isReversible`, `Metric.isWeakGeodesicSegment_of_eq_weakLengthDist`: the associated extended weak metric $\delta_\ell(x, y) = \inf \{\ell(\gamma) : \gamma \in \Gamma_{x, y}\}$ and geodesic minimality.
- `Metric.monotonePaths`, `Metric.monotoneForwardLength`, `Metric.isPathGroupoid_monotonePaths`, `Metric.isWeakLengthStructure_monotoneForwardLength`: concrete asymmetric path groupoid and weak length structure witness on $\mathbb{R}$.

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ohta 2021](https://doi.org/10.1007/978-3-030-80650-7), *Comparison Finsler Geometry*; [Wilson 1931](https://doi.org/10.2307/2371174), *On Quasi-Metric Spaces*; [Shen 2001](https://doi.org/10.1142/9789812811622), *Lectures on Finsler Geometry*; [Bao, Chern & Shen 2000](https://doi.org/10.1007/978-1-4612-1268-3), *An Introduction to Riemann-Finsler Geometry*


### Tautological Weak Finsler Structure and Coincidence with the Funk Weak Metric

`PaperLib.Geometry.WeakFinsler.Tautological` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WeakFinsler/Tautological.lean) · 52 public theorems · 7 definitions · 986 lines

This module formalizes the tautological weak Finsler structure on an open subset $\Omega$ of a real normed space $E$ viewed as an open $C^1$ submanifold (`TopologicalSpace.Opens E`), identifies its fiberwise Lagrangian with the basepoint Minkowski functional `Convex.minkowskiFun`, establishes domain-inclusion monotonicity of the induced piecewise-$C^1$ weak length metric, and proves that on every open convex domain $\Omega \subseteq E$, affine segments minimize tautological weak Finsler length and the tautological weak Finsler distance coincides with the Funk weak metric (`Metric.funkEDist` / `Metric.funkDist`).

**Main declarations**

- `Convex.radialExtent_eq_add_radialExtent_add_smul`, `Convex.minkowskiFun_lt_clm`: ray-parameter shift identity for `Convex.radialExtent` and closed-form Minkowski functional of an open half-space $\{z \in E \mid f(z) < s\}$ defined by a continuous linear functional $f$.
- `Manifold.opensTangentVec`, `Manifold.opensTangentEquiv`, `Manifold.tautologicalWeakFinsler`, `Manifold.weakFinslerFiber_tautologicalWeakFinsler`, `Manifold.isOpen_tautologicalWeakFinsler`, `Manifold.isWeakFinslerStructure_tautologicalWeakFinsler`: canonical ambient tangent-vector identification $T\Omega \to E$, fiberwise continuous linear isomorphism $T_x\Omega \simeq_L E$, the tautological weak Finsler structure $\widetilde{\Omega} = \{(x, \xi) \in T\Omega \mid x + \xi \in \Omega\}$, its translated fiber $\Omega_x = -x + \Omega$, openness in $T\Omega$, and verification of `Manifold.IsWeakFinslerStructure` for convex $\Omega$.
- `Manifold.weakFinslerLagrangian_tautologicalWeakFinsler`, `Manifold.weakFinslerLagrangian_tautologicalWeakFinsler_lt_top`, `Manifold.upperSemicontinuous_weakFinslerLagrangian_tautological`, `Manifold.continuous_fiber_weakFinslerLagrangian_tautological`, `Manifold.tautologicalLength`, `Manifold.tautologicalDist`, `Manifold.isWeakLengthStructure_tautologicalLength`, `Manifold.isWeakEMetric_tautologicalDist`, `Manifold.tautologicalLength_eq_lintegral_Ioo`, `Manifold.tautologicalDist_eq_sInf_lintegral`: exact identification of the tautological Lagrangian with `Convex.minkowskiFun`, finiteness, upper semicontinuity, fiberwise continuity, the induced tautological length and distance, and ambient-derivative integral formulas.
- `Manifold.inclusion_comp_mem_piecewiseC1Paths`, `Manifold.tautologicalLength_inclusion_le`, `Manifold.tautologicalDist_anti`: pushforward of piecewise-$C^1$ paths along open inclusions $\Omega \subseteq \Omega'$ and domain-inclusion antitonicity $d_{\Omega'} \le d_\Omega$.
- `Manifold.tautologicalSegmentPath`, `Manifold.tautologicalLength_segment_eq_funkEDist`, `Manifold.funkEDist_le_tautologicalDist`, `Manifold.tautologicalDist_eq_funkEDist`, `Manifold.toReal_tautologicalDist_eq_funkDist`, `Manifold.tautologicalLength_segment_eq_tautologicalDist`, `Manifold.tautologicalLength_segment_le_of_mem_piecewiseC1Paths`, `Manifold.isWeakGeodesicSegment_tautologicalSegmentPath`: canonical affine segment path $[0, 1] \to \Omega$, exact equality $d_\Omega = F_\Omega$, length minimality of affine segments among all piecewise-$C^1$ paths, weak geodesic segment property, and a concrete 2D unit-disk asymmetry benchmark (`Manifold.unitDiskOpens`).

**Sources**: [Bao, Chern & Shen 2000](https://doi.org/10.1007/978-1-4612-1268-3), *An Introduction to Riemann-Finsler Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Berwald 1929](https://doi.org/10.1007/bf01187782), *Über dien-dimensionalen Geometrien konstanter Krümmung, in denen die Geraden die kürzesten sind*; [Shen 2001](https://doi.org/10.1142/9789812811622), *Lectures on Finsler Geometry*


### Weak Finsler Structures, Lagrangians, and Piecewise-$C^1$ Weak Length

`PaperLib.Geometry.WeakFinsler.WeakLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/WeakFinsler/WeakLength.lean) · 72 public theorems · 15 definitions · 1,477 lines

Flags: 2 formalization caveats

This module formalizes weak Finsler structures on $C^1$ manifolds, their fiberwise Minkowski Lagrangians (`Manifold.weakFinslerLagrangian`), regularity and order-reversal properties, standard constructions (minimal and maximal structures, intersections, fiberwise Minkowski sums, $1$-form structures, pullbacks, and Randers structures), and the piecewise-$C^1$ weak length structure (`Manifold.weakFinslerLength`) and induced weak Finsler distance (`Manifold.weakFinslerDist`).

**Main declarations**

- `Manifold.weakFinslerFiber`, `Manifold.IsWeakFinslerStructure`, `Manifold.zeroSectionSet`, `Manifold.fiberMinkowskiSum`, `Manifold.oneFormWeakFinsler`, `Manifold.absOneFormWeakFinsler`, `Manifold.pullbackWeakFinsler`, `Manifold.dualRiemannianNorm`, `Manifold.randersWeakFinsler`: weak Finsler structures on $TM$ and standard constructions and examples, including Randers structures on continuous Riemannian metrics.
- `Manifold.IsExtendedWeakNorm`, `Manifold.weakFinslerLagrangian`, `Manifold.weakFinslerLagrangian_eq_minkowskiFun`, `Manifold.weakFinslerLagrangian_mk_eq_minkowskiFun`, `Manifold.isExtendedWeakNorm_weakFinslerLagrangian`, `Manifold.weakFinslerLagrangian_anti`, `Manifold.subset_of_weakFinslerLagrangian_le_of_isClosed`, `Manifold.subset_of_weakFinslerLagrangian_le_of_isOpen`, `Manifold.upperSemicontinuous_weakFinslerLagrangian_of_isOpen`, `Manifold.measurable_weakFinslerLagrangian_of_measurableSet`: the fiberwise Minkowski Lagrangian $p_{\widetilde{\Omega}} : TM \to \mathbb{R}_{\ge 0}^\infty$, its identification with `Convex.minkowskiFun`, and its extended weak norm, order reversal, upper semicontinuity, and Borel measurability properties.
- `Manifold.piecewiseC1Paths`, `Manifold.isPathGroupoid_piecewiseC1Paths`, `Manifold.weakFinslerLength`, `Manifold.weakFinslerDist`, `Manifold.weakFinslerLength_congr_Ioo`, `Manifold.weakFinslerLength_concat`, `Manifold.weakFinslerLength_reparam_of_monotoneOn`, `Manifold.isWeakLengthStructure_weakFinslerLength`, `Manifold.isWeakEMetric_weakFinslerDist`, `Manifold.isWeakEMetric_weakFinslerDist_of_measurableSet`, `Manifold.isWeakEMetric_weakFinslerDist_of_isOpen`: the piecewise-$C^1$ path groupoid, monotone reparametrization invariance and concatenation additivity of weak Finsler length, verification of the weak length structure axioms, and the induced extended weak metric on $M$.

**Sources**: [Bao, Chern & Shen 2000](https://doi.org/10.1007/978-1-4612-1268-3), *An Introduction to Riemann-Finsler Geometry*; [Ohta 2021](https://doi.org/10.1007/978-3-030-80650-7), *Comparison Finsler Geometry*; [Shen 2001](https://doi.org/10.1142/9789812811622), *Lectures on Finsler Geometry*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Wilson 1931](https://doi.org/10.2307/2371174), *On Quasi-Metric Spaces*


