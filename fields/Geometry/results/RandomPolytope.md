# Random Polytope

Area `PaperLib.Geometry.RandomPolytope` of DeepMind's PaperLib: 8 modules, 164 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundaryCap` | 15 | Boundary Caps of `C²_+` Convex Bodies, Uniform Taylor Estimates, and Bi-Lipschitz Projections |
| `BoundarySample` | 31 | Uniform Boundary Sampling, Bárány's Polytope Rate, and Segment Exponential Rate |
| `CapCovering` | 6 | Sphere Covering Nets, Local Packing, Boundary-Cap Hausdorff Equivalence, and Empty-Cap Bounds |
| `CapMeasure` | 6 | Tangent Ellipsoids and Asymptotic Measure of `C²_+` Boundary Caps |
| `DumbgenWalther` | 8 | Dümbgen–Walther Exponential Tail Bounds and `L^p`-Moment Convergence |
| `GlasauerSchneider` | 25 | The Glasauer–Schneider Boundary Hausdorff Convergence Theorem |
| `HausdorffAttainment` | 36 | Polytope Hausdorff Attainment, Triangle Altitudes, and Planar Wedge Tangents |
| `SmoothCurvature` | 37 | Smooth Curvature, Walther's Lipschitz Gauss Map, and Deterministic Covering Bounds |

### Boundary Caps of `C²_+` Convex Bodies, Uniform Taylor Estimates, and Bi-Lipschitz Projections

`PaperLib.Geometry.RandomPolytope.BoundaryCap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RandomPolytope/BoundaryCap.lean) · 15 public theorems · 2 definitions · 911 lines

Uniform quantitative geometry, rolling outer ball diameter bounds, second-order support-function Taylor approximations, and bi-Lipschitz tangential projections for boundary caps `boundaryCap K u r = frontier K ∩ {x | K.innerSupportFun u - ⟪x, u⟫ ≤ r}` of `C²_+` convex bodies `K` in finite-dimensional real inner product spaces `E` (`2 ≤ Module.finrank ℝ E`).

**Main declarations**

- **Boundary caps & outer ball bound** (`ConvexBody`): `ConvexBody.boundaryCap`, `ConvexBody.boundaryCap_def`, `ConvexBody.mem_boundaryCap_iff`, `ConvexBody.isClosed_boundaryCap`, `ConvexBody.isCompact_boundaryCap`, `ConvexBody.measurableSet_boundaryCap`, `ConvexBody.boundaryCap_mono`, `ConvexBody.IsC2Plus.exists_tangentialHessian_spectral_bounds`, `ConvexBody.IsC2Plus.exists_subset_closedBall_outer`, `ConvexBody.IsC2Plus.norm_sub_gradient_le_of_mem_boundaryCap`.
- **Uniform Hessian & projection bounds** (`ConvexBody`): `ConvexBody.IsC2Plus.exists_lipschitz_gradient_sphere`, `ConvexBody.IsC2Plus.boundaryCap_tangent_taylor`, `ConvexBody.capProj`, `ConvexBody.capProj_def`, `ConvexBody.lipschitzWith_capProj`, `ConvexBody.IsC2Plus.boundaryCap_biLipschitz_proj`.
- **Non-vacuity witness** (`ConvexBody`): `ConvexBody.boundaryCap_unitBall_two_witness`.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Bárány & Larman 1988](https://doi.org/10.1112/s0025579300015266), *Convex bodies, economic cap coverings, random polytopes*; [Walther 1999](https://doi.org/10.1002/(sici)1099-1476(19990310)22:4<301::aid-mma42>3.0.co;2-m), *On a generalization of Blaschke's Rolling Theorem and the smoothing of surfaces*; [Reitzner 2002](https://doi.org/10.1090/s0002-9947-02-02962-8), *Random points on the boundary of smooth convex bodies*


### Uniform Boundary Sampling, Bárány's Polytope Rate, and Segment Exponential Rate

`PaperLib.Geometry.RandomPolytope.BoundarySample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RandomPolytope/BoundarySample.lean) · 31 public theorems · 4 definitions · 1,089 lines

Uniform Hausdorff probability measures on convex boundaries, random boundary polytopes `K_n(ω) = convexHull ℝ (range ω)`, Bárány's `n ^ (-1 / (d - 1))` expected Hausdorff approximation rate on full-dimensional convex polytopes (`d ≥ 2`), and the exact exponential rate `(b - a) * 2 ^ (1 - n)` on `[a, b] ⊆ ℝ`.

**Main declarations**

- **Boundary sampling** (`Convex`): `Convex.randomBoundaryHull`, `Convex.randomBoundaryHull_def`, `Convex.convex_randomBoundaryHull`, `Convex.nonempty_randomBoundaryHull`, `Convex.isCompact_randomBoundaryHull`, `Convex.randomBoundaryHull_subset_of_range_subset`, `Convex.boundaryUniformMeasure`, `Convex.boundaryUniformMeasure_def`, `Convex.boundaryUniformMeasure_apply`, `Convex.isProbabilityMeasure_boundaryUniformMeasure`, `Convex.ae_mem_frontier_boundaryUniformMeasure`, `Convex.boundarySampleMeasure`, `Convex.boundarySampleMeasure_def`, `Convex.isProbabilityMeasure_boundarySampleMeasure`, `Convex.ae_range_subset_frontier_boundarySampleMeasure`, `Convex.ae_randomBoundaryHull_subset`, `Convex.lipschitzWith_hausdorffDist_randomBoundaryHull`, `Convex.continuous_hausdorffDist_randomBoundaryHull`, `Convex.measurable_hausdorffDist_randomBoundaryHull`, `Convex.ae_hausdorffDist_randomBoundaryHull_le_diam`, `Convex.integrable_rpow_hausdorffDist_randomBoundaryHull`, `Convex.integrable_hausdorffDist_randomBoundaryHull`.
- **Bárány's polytope rate** (`Convex`): `Convex.euclideanHausdorffMeasure_frontier_pos_and_lt_top`, `Convex.IsPolytope.exists_exposed_vertex_cone_bound`, `Convex.IsPolytope.exists_vertex_frontier_lower_ahlfors`, `Convex.IsPolytope.exists_barany_hausdorffDist_lower_tail`, `Convex.IsPolytope.exists_barany_hausdorffDist_bounds`.
- **Segment rate & witnesses** (`Convex`): `Convex.euclideanHausdorffMeasure_frontier_Icc`, `Convex.boundaryUniformMeasure_Icc`, `Convex.integral_hausdorffDist_randomBoundaryHull_Icc`, `Convex.tendsto_rpow_mul_integral_hausdorffDist_Icc`, `Convex.exists_polytope_barany_rate_fin_two`, `Convex.exists_not_isProbabilityMeasure_boundaryUniformMeasure_fin_two`, `Convex.segment_zero_one_rate_and_no_polynomial_lower_bound`.

**Sources**: [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Bárány 2008](https://doi.org/10.1090/s0273-0979-08-01210-x), *Random points and lattice points in convex bodies*; [Reitzner 2002](https://doi.org/10.1090/s0002-9947-02-02962-8), *Random points on the boundary of smooth convex bodies*; [Bárány 1989](https://doi.org/10.1007/bf01452053), *Intrinsic volumes and f-vectors of random polytopes*; [Schütt & Werner 2003](https://doi.org/10.1007/978-3-540-36428-3_19), *Polytopes with Vertices Chosen Randomly from the Boundary of a Convex Body*


### Sphere Covering Nets, Local Packing, Boundary-Cap Hausdorff Equivalence, and Empty-Cap Bounds

`PaperLib.Geometry.RandomPolytope.CapCovering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RandomPolytope/CapCovering.lean) · 6 public theorems · 0 definitions · 593 lines

Reusable geometric covering and probabilistic avoidance lemmas for boundary caps of `C²_+` convex bodies:

- Uniform Euclidean Hausdorff covering nets (`Metric.exists_sphere_covering_net`) and local separated packings (`Metric.exists_sphere_local_packing`) on `Metric.sphere (0 : E) 1` in dimension `d ≥ 2`.
- Boundary-cap hitting criteria controlling `Metric.hausdorffDist (K : Set E) (Convex.randomBoundaryHull n ω)` (`ConvexBody.hausdorffDist_le_of_forall_boundaryCap_nonempty` and `ConvexBody.le_hausdorffDist_of_boundaryCap_empty`).
- A second-moment / Chebyshev upper bound on the probability that none of a finite family of pairwise disjoint measurable sets is avoided by all `n` independent samples (`MeasureTheory.second_moment_disjoint_avoidance_le`).

**Main declarations**

- **Sphere nets & packing** (`Metric`): `Metric.exists_sphere_covering_net`, `Metric.exists_sphere_local_packing`.
- **Boundary-cap Hausdorff bounds** (`ConvexBody`): `ConvexBody.hausdorffDist_le_of_forall_boundaryCap_nonempty`, `ConvexBody.le_hausdorffDist_of_boundaryCap_empty`.
- **Product-measure second-moment avoidance** (`MeasureTheory`): `MeasureTheory.second_moment_disjoint_avoidance_le`.
- **Non-vacuity witness** (`ConvexBody`): `ConvexBody.boundaryCap_hausdorffDist_unitBall_two_witness`.

**Sources**: [Bárány & Larman 1988](https://doi.org/10.1112/s0025579300015266), *Convex bodies, economic cap coverings, random polytopes*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Dümbgen & Walther 1996](https://doi.org/10.1017/s0001867800048539), *Rates of convergence for random approximations of convex sets*; [Reitzner 2002](https://doi.org/10.1090/s0002-9947-02-02962-8), *Random points on the boundary of smooth convex bodies*


### Tangent Ellipsoids and Asymptotic Measure of `C²_+` Boundary Caps

`PaperLib.Geometry.RandomPolytope.CapMeasure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RandomPolytope/CapMeasure.lean) · 6 public theorems · 1 definitions · 769 lines

Exact volume of tangent Hessian ellipsoids `ConvexBody.tangentEllipsoid`, uniform two-sided tangent-ellipsoid sandwich for projected boundary caps, and uniform `(dim E - 1)`-dimensional Euclidean Hausdorff and weighted-density measure asymptotics for small boundary caps of `C²_+` convex bodies.

**Main declarations**

- **Tangent ellipsoids & exact volume** (`ConvexBody`): `ConvexBody.tangentEllipsoid`, `ConvexBody.tangentEllipsoid_def`, `ConvexBody.volume_tangentEllipsoid`.
- **Ellipsoid sandwich & cap measure asymptotics** (`ConvexBody`): `ConvexBody.IsC2Plus.exists_boundaryCap_proj_sandwich`, `ConvexBody.IsC2Plus.exists_boundaryCap_hausdorffMeasure_bounds`, `ConvexBody.IsC2Plus.exists_boundaryCap_withDensity_bounds`.
- **Non-vacuity witness** (`ConvexBody`): `ConvexBody.tangentEllipsoid_unitBall_two_witness`.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Reitzner 2002](https://doi.org/10.1090/s0002-9947-02-02962-8), *Random points on the boundary of smooth convex bodies*; [Schütt & Werner 2003](https://doi.org/10.1007/978-3-540-36428-3_19), *Polytopes with Vertices Chosen Randomly from the Boundary of a Convex Body*; [Bárány 1989](https://doi.org/10.1007/bf01452053), *Intrinsic volumes and f-vectors of random polytopes*


### Dümbgen–Walther Exponential Tail Bounds and `L^p`-Moment Convergence

`PaperLib.Geometry.RandomPolytope.DumbgenWalther` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RandomPolytope/DumbgenWalther.lean) · 8 public theorems · 0 definitions · 767 lines

This module establishes the stochastic half of the Dümbgen–Walther boundary approximation lemma for smooth convex bodies with Lipschitz Gauss map and lower Ahlfors regular boundary, specializes the resulting stretched-exponential tail bounds to `C²_+` convex bodies, and proves the uniform integrability bridge upgrading rescaled Hausdorff convergence in probability to `L^p`-moment convergence (`1 ≤ p`).

**Main declarations**

- **Dümbgen–Walther stochastic tail bounds** (`ConvexBody`): `ConvexBody.exists_dumbgen_walther_tail_bound`, `ConvexBody.exists_dumbgen_walther_uniform_exp_tail`.
- **`C²_+` specializations** (`ConvexBody`): `ConvexBody.IsC2Plus.exists_dumbgen_walther_tail_bound`, `ConvexBody.IsC2Plus.exists_dumbgen_walther_uniform_exp_tail`.
- **Uniform moments and convergence-in-probability to `L^p`-moment bridge** (`ConvexBody`): `ConvexBody.IsC2Plus.exists_uniform_rpow_moment_bound`, `ConvexBody.IsC2Plus.tendsto_integral_rpow_of_tendsto_in_prob`, `ConvexBody.IsC2Plus.tendsto_integral_of_tendsto_in_prob`.
- **Non-vacuity witness** (`ConvexBody`): `ConvexBody.exists_dumbgen_walther_tail_bound_unitBall_two`.

**Sources**: [Dümbgen & Walther 1996](https://doi.org/10.1017/s0001867800048539), *Rates of convergence for random approximations of convex sets*; [Walther 1999](https://doi.org/10.1002/(sici)1099-1476(19990310)22:4<301::aid-mma42>3.0.co;2-m), *On a generalization of Blaschke's Rolling Theorem and the smoothing of surfaces*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*


### The Glasauer–Schneider Boundary Hausdorff Convergence Theorem

`PaperLib.Geometry.RandomPolytope.GlasauerSchneider` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RandomPolytope/GlasauerSchneider.lean) · 25 public theorems · 4 definitions · 1,468 lines

Weighted boundary Hausdorff sampling measures `ConvexBody.boundaryDensityMeasure` and `ConvexBody.boundaryDensitySampleMeasure`, the Glasauer–Schneider asymptotic constants `ConvexBody.glasauerSchneiderConst` ($c(K, h)$) and `ConvexBody.glasauerSchneiderUniformConst` ($c_K$), closed-form evaluations on Euclidean balls and the planar unit disk, the proof under standard Lean axioms of the Glasauer–Schneider convergence-in-probability theorem (`ConvexBody.tendsto_in_prob_glasauer_schneider`), its uniform boundary sampling, `L^p`-moment, and expectation corollaries (`ConvexBody.tendsto_in_prob_glasauer_schneider_uniform`, `ConvexBody.tendsto_integral_rpow_glasauer_schneider_uniform`, `ConvexBody.tendsto_integral_glasauer_schneider_uniform`), and $C^3_+$-sharpness witnesses.

**Main declarations**

- **Weighted boundary sampling** (`ConvexBody`): `ConvexBody.boundaryDensityMeasure`, `ConvexBody.boundaryDensityMeasure_def`, `ConvexBody.boundaryDensityMeasure_apply`, `ConvexBody.boundaryDensitySampleMeasure`, `ConvexBody.boundaryDensitySampleMeasure_def`, `ConvexBody.isProbabilityMeasure_boundaryDensityMeasure`, `ConvexBody.isProbabilityMeasure_boundaryDensitySampleMeasure`, `ConvexBody.uniformDensity_frontier_props`, `ConvexBody.boundaryDensityMeasure_const_eq_boundaryUniformMeasure`, `ConvexBody.boundaryDensitySampleMeasure_const_eq_boundarySampleMeasure`.
- **Glasauer–Schneider constants** (`ConvexBody`): `ConvexBody.glasauerSchneiderConst`, `ConvexBody.glasauerSchneiderConst_def`, `ConvexBody.glasauerSchneiderUniformConst`, `ConvexBody.glasauerSchneiderUniformConst_def`, `ConvexBody.IsSmooth.glasauerSchneiderConst_const_eq_uniform`, `ConvexBody.IsC2Plus.glasauerSchneiderConst_const_eq_uniform`, `ConvexBody.IsC2Plus.glasauerSchneiderConst_pos`, `ConvexBody.IsC2Plus.glasauerSchneiderUniformConst_pos`, `ConvexBody.sSup_sqrt_gaussKroneckerCurvature_closedBall`, `ConvexBody.glasauerSchneiderUniformConst_closedBall`, `ConvexBody.glasauerSchneiderUniformConst_unitBall_two`.
- **Glasauer–Schneider theorem & uniform corollaries** (`ConvexBody`): `ConvexBody.tendsto_in_prob_glasauer_schneider`, `ConvexBody.tendsto_in_prob_glasauer_schneider_uniform`, `ConvexBody.tendsto_integral_rpow_glasauer_schneider_uniform`, `ConvexBody.tendsto_integral_glasauer_schneider_uniform`.
- **witnesses under standard Lean axioms** (`ConvexBody`): `ConvexBody.glasauerSchneiderConst_unitBall_two_uniform`, `ConvexBody.tendsto_integral_polytope_smooth_scale_atTop`, `ConvexBody.not_tendsto_in_prob_polytope_smooth_scale`, `ConvexBody.exists_polytope_not_tendsto_in_prob_glasauer_schneider_fin_two`.

**Sources**: [Glasauer & Schneider 1996](https://doi.org/10.1515/form.1996.8.363), *Asymptotic approximation of smooth convex bodies by polytopes*; [Schneider & Weil 2008](https://doi.org/10.1007/978-3-540-78859-1), *Stochastic and Integral Geometry*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Schütt & Werner 2003](https://doi.org/10.1007/978-3-540-36428-3_19), *Polytopes with Vertices Chosen Randomly from the Boundary of a Convex Body*; [Dümbgen & Walther 1996](https://doi.org/10.1017/s0001867800048539), *Rates of convergence for random approximations of convex sets*


### Polytope Hausdorff Attainment, Triangle Altitudes, and Planar Wedge Tangents

`PaperLib.Geometry.RandomPolytope.HausdorffAttainment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RandomPolytope/HausdorffAttainment.lean) · 36 public theorems · 2 definitions · 1,393 lines

Deterministic Hausdorff vertex attainment, triangle altitude calculus, and planar wedge ball-tangent intercepts for random polytope approximation.

**Main declarations**

- **Vertex attainment of Hausdorff distance** (`Metric`): `Metric.convexOn_infDist`, `Metric.hausdorffDist_convexHull_eq_sup'`, `Metric.hausdorffDist_convexHull_eq_sSup`, `Metric.hausdorffDist_convexHull_le_iff`, `Metric.hausdorffDist_convexHull_lt_iff_ball`, `Metric.hausdorffDist_convexHull_le_iff_closedBall`, `Metric.hausdorffDist_polytope_eq_sSup`.
- **Triangle altitude formula** (`Metric`): `Metric.norm_sub_pos_of_inner_eq_cos`, `Metric.infDist_affineSpan_pair_eq`, `Metric.exists_orthProj_mem_segment_of_le_mul_cos`, `Metric.infDist_segment_eq_of_le_mul_cos`, `Metric.infDist_segment_eq_of_pi_div_two_le`.
- **Planar wedge threshold and ball-tangent intercept** (`Metric`): `Metric.wedgeThreshold`, `Metric.wedgeIntercept`, `Metric.wedgeDenom_pos`, `Metric.div_wedgeDenom_eq_rationalized`, `Metric.continuousOn_wedgeIntercept`, `Metric.antitoneOn_wedgeIntercept`, `Metric.disjoint_segment_closedBall_iff_wedge`, `Metric.r_lt_infDist_segment_iff_wedge`, `Metric.wedge_supportingLine_intercept_iff`, `Metric.existsUnique_wedge_supportingLine_intercept`.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Gruber 2007](https://doi.org/10.1007/978-3-540-71133-9), *Convex and Discrete Geometry*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Smooth Curvature, Walther's Lipschitz Gauss Map, and Deterministic Covering Bounds

`PaperLib.Geometry.RandomPolytope.SmoothCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/RandomPolytope/SmoothCurvature.lean) · 37 public theorems · 3 definitions · 948 lines

This module develops `C³_+` convex bodies, Gauss–Kronecker curvature on smooth convex boundaries, Walther's global Lipschitz outer unit normal bound, the uniform interior rolling-ball condition, lower Ahlfors regularity of `C²_+` boundaries, continuity and strict positivity of Gauss–Kronecker curvature, and the Dümbgen–Walther deterministic `δ`-net quadratic Hausdorff approximation bound.

**Main declarations**

- **Class `C³_+` and curvature**: `ConvexBody.IsC3Plus`, `ConvexBody.isC3Plus_def`, `ConvexBody.isC3Plus_iff`, `ConvexBody.IsC3Plus.contDiffOn`, `ConvexBody.IsC3Plus.isC2Plus`, `ConvexBody.IsC3Plus.closedBall`, `ConvexBody.IsC3Plus.add`, `ConvexBody.IsC3Plus.smul`, `ConvexBody.IsC3Plus.vadd`, `ConvexBody.gaussKroneckerCurvature`, `ConvexBody.gaussKroneckerCurvature_def`.
- **Regularity, Gauss map, rolling ball, and lower Ahlfors regularity**: `ConvexBody.IsC2Plus.exists_add_closedBall_eq`, `ConvexBody.IsC2Plus.width_pos`, `ConvexBody.IsC2Plus.nonempty_interior`, `ConvexBody.IsC2Plus.euclideanHausdorffMeasure_frontier_pos_and_lt_top`, `ConvexBody.IsC2Plus.isOuterNormal_gradient`, `ConvexBody.IsC2Plus.mem_frontier_gradient`, `ConvexBody.IsC2Plus.eq_gradient_of_isOuterNormal`, `ConvexBody.IsC2Plus.isOuterNormal_iff_eq_gradient`, `ConvexBody.IsC2Plus.isSmooth`, `ConvexBody.IsC2Plus.gradient_outerNormal`, `ConvexBody.IsC2Plus.outerNormal_gradient`, `ConvexBody.IsC2Plus.strictConvex`, `ConvexBody.IsC2Plus.homeomorphSphereFrontier`, `ConvexBody.IsC2Plus.exists_lipschitz_outerNormal`, `ConvexBody.IsC2Plus.exists_rolling_closedBall`, `ConvexBody.IsC2Plus.exists_frontier_lower_ahlfors`.
- **Curvature continuity, positivity, extrema, spheres, covering, and witnesses**: `ConvexBody.IsC2Plus.continuousOn_gaussKroneckerCurvature`, `ConvexBody.IsC2Plus.gaussKroneckerCurvature_pos`, `ConvexBody.IsC2Plus.exists_isMinOn_isMaxOn_gaussKroneckerCurvature`, `ConvexBody.IsSmooth.vadd`, `ConvexBody.isSmooth_closedBall`, `ConvexBody.gaussKroneckerCurvature_closedBall`, `ConvexBody.hausdorffDist_convexHull_le_of_lipschitz_outerNormal`, `ConvexBody.isC3Plus_closedBall_zero_one_fin_two`, `ConvexBody.gaussKroneckerCurvature_closedBall_zero_one_fin_two`, `ConvexBody.not_isC3Plus_unitSquareEuclideanFinTwo`.

**Sources**: [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Walther 1999](https://doi.org/10.1002/(sici)1099-1476(19990310)22:4<301::aid-mma42>3.0.co;2-m), *On a generalization of Blaschke's Rolling Theorem and the smoothing of surfaces*; [Dümbgen & Walther 1996](https://doi.org/10.1017/s0001867800048539), *Rates of convergence for random approximations of convex sets*


