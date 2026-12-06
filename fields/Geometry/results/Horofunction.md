# Horofunction

Area `PaperLib.Geometry.Horofunction` of DeepMind's PaperLib: 8 modules, 357 public theorems, 76 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AllVisual` | 28 | Regularity Along Geodesics and the Visual Compactification from Every Point |
| `Compactification` | 85 | Horofunction Compactification, Horoboundary, and Rieffel Almost-Geodesics |
| `Normed` | 25 | Pointwise Metric Compactification, Normed Busemann Rays, and Walsh's Extreme-Point Theorem |
| `Pointwise` | 55 | Pointwise Metric Functionals, Subinvariance, and Busemann Rays |
| `PointwiseMetricFunctional` | 37 | Pointwise Metric Functionals, Hemi-Metric Horofunctions, Smooth Norms, and Thompson Boundaries |
| `Projection` | 49 | Busemann Map, Optimal Geodesics, Visual Projection, and Horoboundary Connectedness |
| `ThompsonDistortion` | 5 | One-Dimensional $C^2$ Thompson Distortion Horofunctions |
| `Visual` | 73 | Straight Metric Spaces, Geodesic Rays, and Visual Compactification |

### Regularity Along Geodesics and the Visual Compactification from Every Point

`PaperLib.Geometry.Horofunction.AllVisual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Horofunction/AllVisual.lean) · 28 public theorems · 8 definitions · 974 lines

This module develops first-order distance regularity along geodesics and the diagonal visual compactification from every basepoint on proper, uniquely geodesic, straight metric spaces $(X, d)$: the $C^1$-along-geodesics and constant distance variation properties, the directional first variation of distance, the all-point visual compactification `Metric.allVisualCompactification X` built via `TopologicalSpace.HausdorffCompactification.piSup`, the continuous comparison morphism from the horofunction compactification, the directional differentiability of horofunctions along geodesics, the canonical isomorphism between the horofunction compactification and the visual compactification from every point, the resulting characterization of filter convergence, and concrete `[Nontrivial]` witnesses on real inner product spaces (including `EuclideanSpace ℝ (Fin 2)`) and `WithLp ⊤ (ℝ × ℝ)`.

**Main declarations**

- `Metric.HasC1DistAlongGeodesics`, `Metric.HasC1DistAlongGeodesics.hasDerivAt_dist_of_ne`, `Metric.HasC1DistAlongGeodesics.continuousAt_deriv_dist_of_ne`, `Metric.HasConstantDistVariation`, `Metric.HasConstantDistVariation.deriv_dist_apply_ray`, `Metric.HasConstantDistVariation.deriv_dist_eq_ofPoint_one`, `Metric.dirDistVariation`, `Metric.hasDerivAt_dist_of_dirDistVariation`, `Metric.dirDistVariation_eq_of_ofPoint_eq`.
- `Metric.allVisualCompactification`, `Metric.allVisualProjHom`, `Metric.visualCompactification_le_allVisualCompactification`, `Metric.horofunctionToAllVisualHom`, `Metric.allVisualCompactification_le_horofunctionCompactification`, `Metric.tendsto_allVisualEmb_iff_forall`, `Metric.exists_tendsto_allVisualEmb_iff`.
- `Metric.hasDerivAt_horofunction_comp_isIsometricLine`, `Metric.hasDerivAt_horofunction_comp_line`, `Metric.hasDerivAt_horofunction_comp_isIsometricLine_at`, `Metric.deriv_horofunction_comp_eq_of_mem_horoFiber`.
- `Metric.injective_horofunctionToAllVisualHom`, `Metric.horofunctionEquivAllVisual`, `Metric.exists_tendsto_horofunctionEmb_iff_forall_exists_tendsto_visualEmb`, `Metric.exists_tendsto_horoboundary_iff_forall_exists_tendsto_visualBoundary`.
- `Metric.instHasC1DistAlongGeodesicsInnerProduct`, `Metric.instHasConstantDistVariationInnerProduct`, `Metric.dirDistVariation_innerProduct`, `Metric.horofunctionEquivAllVisualEuclideanTwo`, `Metric.not_hasC1DistAlongGeodesics_linftyProd`, `Metric.not_hasConstantDistVariation_linftyProd`.

**Literature-linked results**

- *theorem, close match* — Proves that under C¹ distance variation along geodesics the horofunction compactification is canonically isomorphic to the all-basepoint visual compactification, with positive witness on R² and counterexample on ℓ∞. (28 declarations; Walsh 2008)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ballmann, Gromov & Schroeder 1985](https://doi.org/10.1007/978-1-4684-9159-3), *Manifolds of Nonpositive Curvature*; [Walsh 2008](https://doi.org/10.1515/advgeom.2008.032), *The horofunction boundary of the Hilbert geometry*


### Horofunction Compactification, Horoboundary, and Rieffel Almost-Geodesics

`PaperLib.Geometry.Horofunction.Compactification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Horofunction/Compactification.lean) · 85 public theorems · 17 definitions · 977 lines

General metric geometry of the horofunction compactification and Rieffel's almost-geodesic theory: injective compactification morphisms, the horofunction map and Arzelà–Ascoli compactness, topological embedding on proper length spaces (in particular proper geodesic spaces), basepoint independence, Rieffel's convergence theorem and Busemann points, `[Nontrivial]` witnesses on $\mathbb{R}$ and `EuclideanSpace ℝ (Fin 2)`, and the proper discrete star metric witnessing sharpness of `[TauCeti.IsLengthSpace]` for the embedding theorem.

**Main declarations**

- `IsHausdorffCompactification.injective_iff_injective_remainderRestrict`, `IsHausdorffCompactification.isHomeomorph_iff_injective_of_continuous_comp_eq`, `IsHausdorffCompactification.isHomeomorph_iff_injective_remainderRestrict`, `HausdorffCompactification.Hom.toEquivOfInjective`, `HausdorffCompactification.Hom.toEquivOfInjectiveRemainder`, `HausdorffCompactification.Hom.nonempty_equiv_iff_injective`, `HausdorffCompactification.Hom.nonempty_equiv_iff_injective_remainderMap` (in `TopologicalSpace`).
- `Metric.horofunctionMap`, `Metric.lipschitzWith_one_horofunctionMap`, `Metric.uniformContinuous_horofunctionMap`, `Metric.continuous_horofunctionMap`, `Metric.injective_horofunctionMap`, `Metric.isEmbedding_horofunctionMap`, `Metric.isCompact_closure_range_horofunctionMap`, `Metric.HorofunctionCompactification`, `Metric.horofunctionEmb`, `Metric.isHausdorffCompactification_horofunctionEmb`, `Metric.horofunctionCompactification`, `Metric.Horoboundary`, `Metric.isClosed_horoboundary`, `Metric.tendsto_dist_atTop_of_tendsto_horoboundary`, `Metric.horofunctionChangeBase`, `Metric.horofunctionCompactificationEquiv`.
- `Metric.IsAlmostGeodesic`, `Metric.IsIsometricRay.isAlmostGeodesic`, `Metric.IsAlmostGeodesic.exists_tendsto_horofunctionEmb`, `Metric.busemannPoint`, `Metric.busemannRayPoint`, `Metric.IsBusemannPoint`, `Metric.instNontrivialHoroboundaryReal`, `Metric.busemannRayPoint_smul_apply`, `Metric.instNontrivialHoroboundaryEuclideanTwo`, `Metric.not_isEmbedding_horofunctionMap_starMetric`.

**Literature-linked results**

- *theorem, exact match* — Proves 1-Lipschitz Ascoli-Arzelà compactness of the horofunction closure, basepoint-change homeomorphism, convergence of every Rieffel almost-geodesic to a Busemann horoboundary point, and failure of topological embedding on non-proper star metrics. (85 declarations; Rieffel 2002)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ballmann, Gromov & Schroeder 1985](https://doi.org/10.1007/978-1-4684-9159-3), *Manifolds of Nonpositive Curvature*; [Rieffel 2002](https://doi.org/10.4171/dm/133), *Group C*-algebras as compact quantum metric spaces*


### Pointwise Metric Compactification, Normed Busemann Rays, and Walsh's Extreme-Point Theorem

`PaperLib.Geometry.Horofunction.Normed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Horofunction/Normed.lean) · 25 public theorems · 3 definitions · 550 lines

This module builds the bridge between the compact-open horofunction compactification in $C(X, \mathbb{R})$ (`Metric.HorofunctionCompactification`) and the pointwise metric compactification in $\mathbb{R}^X$ (`Metric.MetricCompactification`), computes Busemann functions along linear rays in real seminormed spaces via directional norm tangents and the Ascoli--Mazur support-functional representation, and proves Walsh's theorem embedding all real extreme points of the dual closed unit ball into the metric compactification.

**Main declarations**

- **Pointwise metric compactification bridge (`Metric`)**: `Metric.metricInternalMap`, `Metric.metricInternalMap_def`, `Metric.metricInternalMap_apply`, `Metric.metricInternalMap_apply_base`, `Metric.MetricCompactification`, `Metric.instCompactSpaceMetricCompactification`, `Metric.horofunctionCompactificationEquivMetricCompactification`, `Metric.horofunctionCompactificationEquivMetricCompactification_apply`, `Metric.horofunctionCompactificationEquivMetricCompactification_symm_apply`, `Metric.mem_closure_range_metricInternalMap_iff`, `Metric.lipschitzWith_one_of_mem_closure_range_metricInternalMap`, `Metric.abs_le_of_mem_closure_range_metricInternalMap`, `Metric.apply_base_of_mem_closure_range_metricInternalMap`, `Metric.continuous_metricInternalMap`, `Metric.injective_metricInternalMap`, `Metric.isCompact_closure_range_metricInternalMap`, `Metric.closure_range_metricInternalMap_eq_range_of_isCompact`, `Metric.metrizableSpace_metricCompactification`, `Metric.isSeqCompact_closure_range_metricInternalMap`, `Metric.exists_subseq_tendsto_metricInternalMap`.
- **Busemann rays & Ascoli--Mazur formula (`NormedSpace`)**: `NormedSpace.isIsometricLine_smul_of_norm_eq_one`, `NormedSpace.busemannRay_smul_mem_closure_range_metricInternalMap`, `NormedSpace.busemannRay_smul_eq_normTangentPos`, `NormedSpace.isGreatest_busemannRay_smul`.
- **Walsh's theorem & `C(K, ℝ)` evaluation functionals (`NormedSpace`, `ContinuousMap`)**: `NormedSpace.extremePoints_dual_closedBall_subset_metricCompactification`, `ContinuousMap.eval_mem_closure_range_metricInternalMap`, `ContinuousMap.neg_eval_mem_closure_range_metricInternalMap`, `ContinuousMap.eval_zero_mem_closure_range_metricInternalMap_Icc`, `NormedSpace.zero_mem_closedBall_and_notMem_closure_range_metricInternalMap_real`.

**Literature-linked results**

- *theorem, exact match* — Proves metrizability and sequential compactness on separable spaces, identifies linear Busemann rays in normed spaces with tangent-norm functionals, and shows extreme dual unit-ball functionals lie in the horoboundary. (25 declarations; Walsh 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Walsh 2007](https://doi.org/10.1017/s0305004107000096), *The horofunction boundary of finite-dimensional normed spaces*


### Pointwise Metric Functionals, Subinvariance, and Busemann Rays

`PaperLib.Geometry.Horofunction.Pointwise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Horofunction/Pointwise.lean) · 55 public theorems · 9 definitions · 768 lines

Flags: 1 formalization caveat

This module develops the pointwise topology on metric functionals of a pseudometric space $(X, d)$ based at $o \in X$:

1. **Pointwise metric functionals and compactification**: the internal metric functional `Metric.metricFunctional o w x = dist x w - dist o w` in `X → ℝ`, the full metric functional space `Metric.MetricFunctionalSpace o` and subset closure `Metric.subsetMetricFunctionalSpace o S`, $1$-Lipschitz and pointwise bounds, Tychonoff compactness, closure invariance, restriction to subspaces containing the basepoint (`Metric.restrict_subsetMetricFunctionalSpace_mem`), and the canonical homeomorphism `Metric.horofunctionCompactificationHomeomorph` between `Metric.HorofunctionCompactification o` and `Metric.MetricFunctionalSpace o`.
2. **Subinvariance**: `Metric.IsSubinvariant T f` ($f(T(x)) \le f(x)$ for all $x$), its fixed-point characterization on internal metric functionals of nonexpansive maps (`Metric.isSubinvariant_metricFunctional_iff_isFixedPt`), and closedness under pointwise limits.
3. **Zero-free and unique-minimizer properties**: `Metric.HasZeroFreeProperty` and `Metric.HasUniqueMinimizerProperty`, their basepoint independence via additive basepoint shifts, the implication `HasUniqueMinimizerProperty → HasZeroFreeProperty` on nontrivial spaces, and `Metric.hasUniqueMinimizerProperty_of_compactSpace` on compact metric spaces.
4. **Busemann ray theorem in real normed spaces**: the norm subdifferential `Metric.subdiffNorm u` at $u \ne 0$, the directional Busemann functional `Metric.normedBusemannRay u x`, attainment of the supremum via weak-$*$ compactness, convergence $\lim_{t \to \infty} (\|x - t u\| - t) = b_u(x)$ for $\|u\| = 1$, membership in `Metric.subsetMetricFunctionalSpace 0 X` for rays contained in $X$, and calibration $b_u(s u) = -s$ for $s \ge 0$.

**Main declarations**

- `Metric.metricFunctional`, `Metric.metricFunctional_def`, `Metric.metricFunctional_apply`, `Metric.metricFunctional_apply_base`, `Metric.lipschitzWith_one_metricFunctional`, `Metric.abs_metricFunctional_le`, `Metric.injective_metricFunctional`, `Metric.continuous_metricFunctional`.
- `Metric.MetricFunctionalSpace`, `Metric.metricFunctionalSpace_def`, `Metric.mem_metricFunctionalSpace_iff`, `Metric.subsetMetricFunctionalSpace`, `Metric.subsetMetricFunctionalSpace_def`, `Metric.mem_subsetMetricFunctionalSpace_iff`, `Metric.metricFunctional_mem_metricFunctionalSpace`, `Metric.metricFunctional_mem_subsetMetricFunctionalSpace`, `Metric.subsetMetricFunctionalSpace_subset`, `Metric.lipschitzWith_one_of_mem_metricFunctionalSpace`, `Metric.apply_base_of_mem_metricFunctionalSpace`, `Metric.abs_apply_le_of_mem_metricFunctionalSpace`, `Metric.isClosed_metricFunctionalSpace`, `Metric.isCompact_metricFunctionalSpace`, `Metric.isClosed_subsetMetricFunctionalSpace`, `Metric.isCompact_subsetMetricFunctionalSpace`, `Metric.subsetMetricFunctionalSpace_mono`, `Metric.subsetMetricFunctionalSpace_closure`, `Metric.restrict_subsetMetricFunctionalSpace_mem`, `Metric.exists_mem_subsetMetricFunctionalSpace_restrict_eq`, `Metric.horofunctionCompactificationHomeomorph`.
- `Metric.IsSubinvariant`, `Metric.isSubinvariant_def`, `Metric.isSubinvariant_iff`, `Metric.isFixedPt_of_isSubinvariant_metricFunctional`, `Metric.isSubinvariant_metricFunctional_of_isFixedPt`, `Metric.isSubinvariant_metricFunctional_iff_isFixedPt`, `Metric.isClosed_setOf_isSubinvariant`, `Metric.isSubinvariant_of_tendsto`.
- `Metric.HasZeroFreeProperty`, `Metric.hasZeroFreeProperty_def`, `Metric.hasZeroFreeProperty_iff`, `Metric.HasUniqueMinimizerProperty`, `Metric.hasUniqueMinimizerProperty_def`, `Metric.hasUniqueMinimizerProperty_iff`, `Metric.hasZeroFreeProperty_iff_exists_basepoint`, `Metric.hasUniqueMinimizerProperty_iff_exists_basepoint`, `Metric.HasUniqueMinimizerProperty.hasZeroFreeProperty`, `Metric.hasUniqueMinimizerProperty_of_compactSpace`.
- `Metric.subdiffNorm`, `Metric.subdiffNorm_def`, `Metric.mem_subdiffNorm_iff`, `Metric.nonempty_subdiffNorm`, `Metric.normedBusemannRay`, `Metric.normedBusemannRay_def`, `Metric.exists_mem_subdiffNorm_eq_normedBusemannRay`, `Metric.tendsto_norm_sub_smul_sub_normedBusemannRay`, `Metric.normedBusemannRay_eq_busemannRay`, `Metric.normedBusemannRay_mem_subsetMetricFunctionalSpace`, `Metric.normedBusemannRay_smul_self`.

**Literature-linked results**

- *theorem, close match* — Proves Tychonoff compactness of metric functional spaces, homeomorphism with the horofunction compactification on proper spaces, fixed-point / subinvariance equivalences, and compact-space unique-minimizer theorems. (55 declarations; Karlsson & Ledrappier 2006)
- *theorem, close match* — Identifies directional Busemann rays in real normed spaces with support functionals of the norm subdifferential. (9 declarations; Walsh 2007)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Heinonen 2001](https://doi.org/10.1007/978-1-4613-0131-8), *Lectures on Analysis on Metric Spaces*; [Karlsson & Ledrappier 2006](https://doi.org/10.1214/009117906000000296), *On laws of large numbers for random walks*; [Walsh 2007](https://doi.org/10.1017/s0305004107000096), *The horofunction boundary of finite-dimensional normed spaces*


### Pointwise Metric Functionals, Hemi-Metric Horofunctions, Smooth Norms, and Thompson Boundaries

`PaperLib.Geometry.Horofunction.PointwiseMetricFunctional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Horofunction/PointwiseMetricFunctional.lean) · 37 public theorems · 7 definitions · 962 lines

Flags: 2 formalization caveats

This module extends horofunction compactifications beyond proper metric spaces and symmetric distances to:

1. **General asymmetric hemi-metrics** (`Metric.IsHemiMetric`): real-valued functions $d : X \to X \to \mathbb{R}$ satisfying $d(x, x) = 0$ and $d(x, z) \le d(x, y) + d(y, z)$ without symmetry or nonnegativity, together with their horofunction map `Metric.hemiHorofunction`, Tychonoff compact closure `Metric.HemiHorofunctionClosure`, and $1$-Lipschitz-type bounds.
2. **Pointwise horofunctions on arbitrary pseudometric spaces** (`Metric.pointwiseHorofunctionMap`): relative compactness in `PointwiseContinuousMap X ℝ` without properness assumptions.
3. **Normed-space metric functionals**: convexity, strict-convexity directional alignment (`Metric.eq_smul_of_mem_hemiHorofunctionClosure_norm_of_strictConvexSpace`), and the $C^1$/$C^2$ smooth-norm gradient limit formula (`Metric.tendsto_norm_sub_norm_of_contDiffAt`).
4. **Finite-dimensional Thompson cone horofunctions**: representation of finite-dimensional Thompson metric functionals and boundary horofunctions via `MeasureTheory.erealLog` (`Metric.exists_thompsonHorofunction_rep`, `Metric.exists_thompsonBoundaryHorofunction_rep`).

**Main declarations**

- `Metric.IsHemiMetric`, `Metric.hemiHorofunction`, `Metric.HemiHorofunctionClosure`, `Metric.isCompact_hemiHorofunctionClosure`: hemi-metric horofunctions and Tychonoff compactness.
- `Metric.pointwiseHorofunctionMap`, `Metric.continuous_pointwiseHorofunctionMap`, `Metric.isCompact_closure_range_pointwiseHorofunctionMap`: pointwise horofunction compactness.
- `Metric.eq_smul_of_mem_hemiHorofunctionClosure_norm_of_strictConvexSpace`, `Metric.tendsto_norm_sub_norm_of_contDiffAt`, `Metric.exists_subseq_tendsto_norm_sub_norm_of_contDiffOn`: normed-space horofunction limits.
- `Metric.thompsonUpperDist`, `Metric.thompsonLowerDist`, `Metric.exists_thompsonHorofunction_rep`, `Metric.exists_thompsonBoundaryHorofunction_rep`: finite-dimensional Thompson metric functionals.

**Literature-linked results**

- *theorem, exact match* — Proves compactness of hemi-horofunction closures, convexity and norm characterizations of normed hemi-horofunctions, and explicit horofunction representations for Thompson cone metrics. (37 declarations; Gaubert & Vigeral 2011)
- *theorem, close match* — Characterizes horofunctions of finite-dimensional cone/projective geometries in terms of extremal coordinate ratios. (7 declarations; Walsh 2008)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Gaubert & Vigeral 2011](https://doi.org/10.1017/s0305004111000673), *A maximin characterisation of the escape rate of non-expansive mappings in metrically convex spaces*; [Walsh 2008](https://doi.org/10.1515/advgeom.2008.032), *The horofunction boundary of the Hilbert geometry*


### Busemann Map, Optimal Geodesics, Visual Projection, and Horoboundary Connectedness

`PaperLib.Geometry.Horofunction.Projection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Horofunction/Projection.lean) · 49 public theorems · 6 definitions · 1,302 lines

Flags: 1 formalization caveat

This module develops the relation between `HorofunctionCompactification b` and `VisualCompactification b` on a proper, uniquely geodesic, straight metric space $(X, d)$ based at $b \in X$: the injective Busemann map, unique optimal bi-infinite geodesics, the continuous visual projection $\Pi_b : \overline{X}_b^h \to \overline{X}_b^v$ with dominance `visualCompactification b ≤ horofunctionCompactification b`, monotonicity on $[0, \infty)$ with the $\mathbb{R}^2$ sharpness counterexample on $(-\infty, 0]$, upper/lower fiber bounds and the local continuity criterion for `busemannMap b`, path-connectedness of fibers `horoFiber b γ`, and the connectedness equivalences for `Horoboundary b`.

**Main declarations**

- `Metric.busemannMap`, `Metric.busemannMap_visualEmb`, `Metric.busemannMap_visualBoundaryEmb`, `Metric.busemannMap_comp_visualEmb`, `Metric.injective_busemannMap`, `Metric.nonempty_visual_hom_horofunction_iff_continuous_busemannMap`.
- `Metric.IsOptimalGeodesic`, `Metric.isOptimalGeodesic_def`, `Metric.isOptimalGeodesic_iff`, `Metric.eq_neg_on_Icc_of_apply_eq_neg`, `Metric.isOptimalGeodesic_of_tendsto_visualEmb`, `Metric.existsUnique_isOptimalGeodesic`, `Metric.existsUnique_isOptimalGeodesic_through`, `Metric.optimalRay`, `Metric.isOptimalGeodesic_optimalRay`, `Metric.optimalRay_unique`, `Metric.tendsto_visualEmb_optimalRay_of_tendsto_horofunctionEmb`.
- `Metric.horoVisualProj`, `Metric.horoVisualProj_horofunctionEmb`, `Metric.horoVisualProj_of_mem_horoboundary`, `Metric.horoVisualProj_busemannMap`, `Metric.continuous_horoVisualProj`, `Metric.horofunctionToVisualHom`, `Metric.tendsto_visualEmb_of_isIsometricRay`, `Metric.visualCompactification_le_horofunctionCompactification`, `Metric.nonempty_horofunction_equiv_visual_iff_continuous_busemannMap`, `Metric.nonempty_horofunction_equiv_visual_iff_forall_horoFiber_eq_singleton`.
- `Metric.antitoneOn_horofunctionEmb_line`, `Metric.horofunctionEmb_line_lt_of_notMem_backwardRay`, `Metric.strictAntiOn_horofunctionEmb_line`, `Metric.not_strictAnti_horofunctionEmb_line_euclideanTwo`, `Metric.horoFiber`, `Metric.isClosed_horoFiber`, `Metric.isCompact_horoFiber`, `Metric.busemannMap_mem_horoFiber`, `Metric.horoFiber_subset_horoboundary`, `Metric.exists_seq_ray_tendsto_of_mem_horoFiber`, `Metric.le_busemannRayPoint_of_mem_horoFiber`, `Metric.liminf_busemannMap_le_of_tendsto`, `Metric.continuousAt_busemannMap_tfae`.
- `Metric.exists_path_horoFiber_of_tendsto_ray`, `Metric.joinedIn_horoFiber_busemannMap`, `Metric.isPathConnected_horoFiber`, `Metric.isConnected_horoFiber`, `Metric.isConnected_horoboundary_iff_isConnected_geodesicRay`, `Metric.isConnected_horoboundary_iff_isConnected_sphere`.

**Literature-linked results**

- *theorem, close match* — Proves existence and uniqueness of optimal geodesic rays in straight spaces, continuity of the visual projection horofunction → visual compactification, path-connectedness of horofibers, and criteria for homeomorphism with the visual boundary. (49 declarations; Walsh 2008)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ballmann 1995](https://doi.org/10.1007/978-3-0348-9240-7), *Lectures on Spaces of Nonpositive Curvature*; [Walsh 2008](https://doi.org/10.1515/advgeom.2008.032), *The horofunction boundary of the Hilbert geometry*


### One-Dimensional $C^2$ Thompson Distortion Horofunctions

`PaperLib.Geometry.Horofunction.ThompsonDistortion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Horofunction/ThompsonDistortion.lean) · 5 public theorems · 2 definitions · 893 lines

Flags: 2 formalization caveats

This module develops the one-dimensional Thompson-type derivative distortion metrics `Metric.upperThompsonDistortion` and `Metric.thompsonDistortion` on closed intervals $[a, b]$ via `derivWithin`, together with Arzelà–Ascoli sequential horofunction extraction for $C^2$ maps (`Metric.exists_subseq_tendsto_upperThompsonDistortion_horofunction` and `Metric.exists_subseq_tendsto_thompsonDistortion_horofunction`).

**Main declarations**

- `Metric.upperThompsonDistortion`: one-sided Thompson derivative distortion $\log \sup_{x \in [a, b]} |g'(x) / f'(x)|$ via `derivWithin`.
- `Metric.thompsonDistortion`, `Metric.thompsonDistortion_eq_max`: full Thompson derivative distortion $\max\bigl(\log \sup_{x \in [a, b]} |g'(x) / f'(x)|,\; \log \sup_{x \in [a, b]} |f'(x) / g'(x)|\bigr)$.
- `Metric.exists_subseq_tendsto_upperThompsonDistortion_horofunction`: one-sided Arzelà–Ascoli horofunction limit under $\sup_I |g_n''| \le C_0 \sup_I |g_n'|$.
- `Metric.exists_subseq_tendsto_thompsonDistortion_horofunction`: two-sided Arzelà–Ascoli horofunction limit under the symmetric bounds $\sup_I |g_n''| \le C_0 \sup_I |g_n'|$ and $\sup_I |g_n'' / (g_n')^2| \le C_0 \sup_I |1 / g_n'|$.

**Literature-linked results**

- *theorem, close match* — Proves subsequential pointwise horofunction convergence for one-sided and full Thompson distortion metrics on C¹ diffeomorphisms. (5 declarations; Gaubert & Vigeral 2011)

**Sources**: [Deimling 1985](https://doi.org/10.1007/978-3-662-00547-7), *Nonlinear Functional Analysis*; [Gaubert & Vigeral 2011](https://doi.org/10.1017/s0305004111000673), *A maximin characterisation of the escape rate of non-expansive mappings in metrically convex spaces*


### Straight Metric Spaces, Geodesic Rays, and Visual Compactification

`PaperLib.Geometry.Horofunction.Visual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/Horofunction/Visual.lean) · 73 public theorems · 24 definitions · 1,008 lines

Uniquely geodesic spaces, Busemann straight spaces, the compact-open space of geodesic rays from a basepoint, and the visual compactification of proper straight metric spaces.

**Main declarations**

- `Metric.IsUniquelyGeodesicSpace`, `Metric.IsStraightSpace`, `Metric.IsStraightSpace.existsUnique_isIsometricLine`, `Metric.IsStraightSpace.geodesicLine`, `Metric.IsStraightSpace.isIsometricLine_unique_of_eq_of_eq`, `Metric.instIsStraightSpaceOfStrictConvex`, `Metric.not_isUniquelyGeodesicSpace_l1Prod`, `Metric.isUniquelyGeodesicSpace_Icc_zero_one`, `Metric.not_isStraightSpace_Icc_zero_one`.
- `Metric.GeodesicRay`, `Metric.GeodesicRay.line`, `Metric.GeodesicRay.isIsometricRay_line`, `Metric.GeodesicRay.ext_line`, `Metric.GeodesicRay.ext_one`, `Metric.GeodesicRay.ofPoint`, `Metric.GeodesicRay.ofSphere`, `Metric.GeodesicRay.evalOneHomeomorph`, `Metric.continuous_line_eval`.
- `Metric.VisualCompactification`, `Metric.visualEmb`, `Metric.visualBoundaryEmb`, `Metric.isHausdorffCompactification_visualEmb`, `Metric.visualCompactification`, `Metric.isClosedEmbedding_visualBoundaryEmb`, `Metric.range_visualBoundaryEmb`, `Metric.visualBoundaryHomeomorph`, `Metric.tendsto_visualEmb_boundary_iff`, `Metric.tendsto_visualEmb_line`, `Metric.openConeSetoid`, `Metric.closedConeSetoid`, `Metric.visualOpenConeHomeomorph`, `Metric.visualClosedConeHomeomorph`.

**Literature-linked results**

- *theorem, close match* — Proves homeomorphism of the space of geodesic rays with the unit sphere in proper straight spaces, open/closed cone quotient homeomorphisms, dense interior embedding, and Hausdorff compactification properties of the visual compactification. (73 declarations; Eberlein & O'Neill 1973)

**Sources**: [Bridson & Haefliger 1999](https://doi.org/10.1007/978-3-662-12494-9), *Metric Spaces of Non-Positive Curvature*; [Ballmann 1995](https://doi.org/10.1007/978-3-0348-9240-7), *Lectures on Spaces of Nonpositive Curvature*; [Eberlein & O'Neill 1973](https://doi.org/10.2140/pjm.1973.46.45), *Visibility manifolds*


