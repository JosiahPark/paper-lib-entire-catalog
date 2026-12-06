# Translating Soliton

Area `PaperLib.Geometry.TranslatingSoliton` of DeepMind's PaperLib: 6 modules, 176 public theorems, 33 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 37 | Graphical Translating Solitons, Induced Completeness, and Graphical Mean Curvature Flow |
| `Entropy` | 29 | Hypersurface Gaussian Entropy, Cylindrical Products, Area Growth, and Half-Space Non-Existence |
| `Examples` | 49 | Explicit Slab, Cylindrical, and One-Dimensional Graphical Translating Solitons |
| `ParabolicEstimates` | 26 | Parabolic Estimates and Small-Entropy Blowdown for Graphical Mean Curvature Flow |
| `StructuralPDE` | 13 | Structural Elliptic PDE and Mean-Convexity Dichotomy for Graphical Translating Solitons |
| `VerticalClassification` | 22 | Vertical Graphical Translating Solitons in `ℝ³`: Classification, Convexity, and Obstructions |

### Graphical Translating Solitons, Induced Completeness, and Graphical Mean Curvature Flow

`PaperLib.Geometry.TranslatingSoliton.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TranslatingSoliton/Defs.lean) · 37 public theorems · 10 definitions · 877 lines

Foundational definitions and analytical bridges under standard Lean axioms for graphical translating solitons of mean curvature flow in `ℝ^{n+1}` (`namespace TranslatingSoliton`), extending `PaperLib.Geometry.MeanCurvatureBernstein`:

1. Horizontal/vertical ambient velocity decomposition (`horizontalProj`, `IsNonVerticalDirection`), graphical translating soliton predicates (`IsGraphicalTranslatorOn`, `IsEntireGraphicalTranslator`), equivalence with the divergence-form quasilinear elliptic PDE, strict upward mean-convexity for vertical translators, affine hyperplane characterization, and nonnegative mean curvature of smooth convex entire graphs.
2. Canonical `TauCeti` induced Riemannian metric `graphInducedMetric` on open domains `Ω : Opens (EuclideanSpace ℝ (Fin n))`, intrinsic Riemannian completeness `IsIntrinsicCompleteGraphOn`, extrinsic completeness / properness (`IsComplete` / `IsClosed` / `IsProperMap` of `graphImmersion u`), automatic extrinsic and intrinsic completeness of entire smooth graphs, and restriction of intrinsic completeness to connected components.
3. Graphical mean curvature flow `IsGraphicalMCFOn` and the time-translating height family `translatorMCFFlow` associated to an entire graphical translating soliton.

**Main declarations**

- `TranslatingSoliton.horizontalProj`, `TranslatingSoliton.IsNonVerticalDirection`, `TranslatingSoliton.isNonVerticalDirection_iff_horizontalProj_ne_zero`, `TranslatingSoliton.isNonVerticalDirection_iff_ne_pm_single_last`.
- `TranslatingSoliton.IsGraphicalTranslatorOn`, `TranslatingSoliton.IsEntireGraphicalTranslator`, `TranslatingSoliton.isGraphicalTranslatorOn_iff_divergencePDE`, `TranslatingSoliton.graphMeanCurvature_pos_of_isGraphicalTranslatorOn_vertical`, `TranslatingSoliton.isAffineGraphFun_isEntireGraphicalTranslator_iff`, `TranslatingSoliton.graphMeanCurvature_nonneg_of_convexOn`.
- `TranslatingSoliton.graphInducedMetric`, `TranslatingSoliton.graphRiemannianEMetricSpace`, `TranslatingSoliton.IsIntrinsicCompleteGraphOn`, `TranslatingSoliton.isComplete_image_graphImmersion_iff_isClosed`, `TranslatingSoliton.isProperMap_graphImmersion_iff_isClosed`, `TranslatingSoliton.isClosed_range_graphImmersion`, `TranslatingSoliton.isIntrinsicCompleteGraphOn_of_isClosed_image`, `TranslatingSoliton.isIntrinsicCompleteGraphOn_univ`, `TranslatingSoliton.isIntrinsicCompleteGraphOn_connectedComponentIn`.
- `TranslatingSoliton.IsGraphicalMCFOn`, `TranslatingSoliton.translatorMCFFlow`, `TranslatingSoliton.isGraphicalMCFOn_translatorMCFFlow`, `TranslatingSoliton.range_graphImmersion_translatorMCFFlow`, `TranslatingSoliton.gradient_translatorMCFFlow`, `TranslatingSoliton.graphAreaElement_translatorMCFFlow`, `TranslatingSoliton.graphSecondFFNormSq_translatorMCFFlow`.

**Sources**: [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Altschuler & Wu 1994](https://doi.org/10.1007/bf01234317), *Translating surfaces of the non-parametric mean curvature flow with prescribed contact angle*; [Hoffman, Ilmanen, Martín & White 2019](https://doi.org/10.1007/s00526-019-1560-x), *Graphical translators for mean curvature flow*; [Clutterbuck, Schnürer & Schulze 2007](https://doi.org/10.1007/s00526-006-0033-1), *Stability of translating solutions to mean curvature flow*


### Hypersurface Gaussian Entropy, Cylindrical Products, Area Growth, and Half-Space Non-Existence

`PaperLib.Geometry.TranslatingSoliton.Entropy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TranslatingSoliton/Entropy.lean) · 29 public theorems · 7 definitions · 1,293 lines

Gaussian `F`-functional and Colding–Minicozzi entropy under standard Lean axioms on arbitrary subsets `Σ ⊆ ℝ^{n+1}` against normalized `n`-dimensional Euclidean Hausdorff measure `μHE[n]` (`namespace TranslatingSoliton`), parabolic rescaling invariance, unit entropy of affine hyperplanes, cylindrical graph product stabilization, extrinsic Euclidean ball area growth, and shrinking-sphere / half-space / bounded-domain non-existence theorems for graphical translating solitons:

1. **Hypersurface Gaussian functional and entropy** (`hypersurfaceGaussianF`, `hypersurfaceEntropy`, `parabolicRescaledTranslatorSlice`): bridge to `MeasureTheory.measureGaussianArea` and `MeasureTheory.measureEntropy`, monotonicity, invariance under ambient translations, linear isometries, positive dilations, and parabolic rescaling of translating families, exact unit entropy `λ(Π) = 1` of affine hyperplanes, the graphical immersion Jacobian `(fderiv ℝ (graphImmersion u) x).normDet = graphAreaElement u x`, and cylindrical graph product invariance `λ(X_{cyl}(ℝⁿ)) = λ(X_{u₀}(ℝᵐ))` (`m ≤ n`).
2. **Extrinsic Euclidean area growth** (`measure_inter_ball_le_hypersurfaceEntropy`, `toReal_measure_inter_ball_le_of_hypersurfaceEntropy_ne_top`): for `R > 0` and finite entropy `λ(Σ) < ∞`, `μHE[n](Σ ∩ B_R(x₀)) ≤ e^{1/4} (4π)^{n/2} Rⁿ λ(Σ)`.
3. **Shrinking-sphere avoidance, Kim–Pyo half-space non-existence, and bounded-domain non-existence** (`not_disjoint_closedBall_and_mem_translate_of_translator_pde`, `not_translator_subset_halfSpace`, `not_isGraphicalTranslatorOn_of_isBounded_of_isNonVerticalDirection`).

**Main declarations**

- `TranslatingSoliton.hypersurfaceGaussianF`, `TranslatingSoliton.hypersurfaceEntropy`, `TranslatingSoliton.parabolicRescaledTranslatorSlice`.
- `TranslatingSoliton.hypersurfaceEntropy_translate`, `TranslatingSoliton.hypersurfaceEntropy_image_linearIsometryEquiv`, `TranslatingSoliton.hypersurfaceEntropy_smul`, `TranslatingSoliton.hypersurfaceEntropy_parabolicRescaledTranslatorSlice`, `TranslatingSoliton.hypersurfaceEntropy_affineHyperplane`, `TranslatingSoliton.hypersurfaceEntropy_range_graphImmersion_of_isAffineGraphFun`, `TranslatingSoliton.normDet_fderiv_graphImmersion`, `TranslatingSoliton.hypersurfaceEntropy_cylindricalGraphLift`, `TranslatingSoliton.hypersurfaceEntropy_cylindricalGraphLift_add`.
- `TranslatingSoliton.measure_inter_ball_le_hypersurfaceEntropy`, `TranslatingSoliton.measure_inter_ball_ne_top_of_hypersurfaceEntropy_ne_top`, `TranslatingSoliton.toReal_measure_inter_ball_le_of_hypersurfaceEntropy_ne_top`.
- `TranslatingSoliton.not_disjoint_closedBall_and_mem_translate_of_translator_pde`, `TranslatingSoliton.not_translator_subset_halfSpace`, `TranslatingSoliton.not_isGraphicalTranslatorOn_of_isBounded_of_isNonVerticalDirection`, `not_isGraphicalTranslatorOn_of_isBounded_of_isNonVerticalDirection_of_isComplete`, `not_isGraphicalTranslatorOn_of_isBounded_of_isNonVerticalDirection_of_isProperMap`.

**Sources**: [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Colding & Minicozzi 2012](https://doi.org/10.4007/annals.2012.175.2.7), *Generic mean curvature flow I; generic singularities*; [Huisken 1990](https://doi.org/10.4310/jdg/1214444099), *Asymptotic behavior for singularities of the mean curvature flow*; [Hoffman, Ilmanen, Martín & White 2019](https://doi.org/10.1007/s00526-019-1560-x), *Graphical translators for mean curvature flow*


### Explicit Slab, Cylindrical, and One-Dimensional Graphical Translating Solitons

`PaperLib.Geometry.TranslatingSoliton.Examples` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TranslatingSoliton/Examples.lean) · 49 public theorems · 8 definitions · 1,215 lines

Flags: 1 formalization caveat

Constructions and extrinsic/intrinsic geometric properties under standard Lean axioms of canonical graphical translating soliton families and one-dimensional horizontal translator rigidity for mean curvature flow in `ℝ^{n+1}` (`namespace TranslatingSoliton`):

1. **Grim reaper curve and grim reaper cylinder** (`grimReaperSlab`, `grimReaperFun`) on `(-π/2, π/2) × ℝⁿ`: upward vertical translating velocity `e_{n+2}`, area element `(cos x₀)⁻¹`, mean curvature `cos x₀ > 0`, extrinsic closedness in `ℝ^{n+2}`, intrinsic Riemannian completeness, and non-affineness.
2. **Tilted and rotated grim reaper families** (`tiltedGrimReaperSlab`, `tiltedGrimReaperFun`, `rotatedGrimReaperVelocity`, `rotatedGrimReaperFun`) for `θ ∈ (-π/2, π/2)` on `ℝ^{n+2}`:
- `tiltedGrimReaperFun θ` translates vertically (`T = e_{n+3}`) over a slab of width `π / cos θ` with `H = cos θ cos(x₀ cos θ) > 0`;
- `rotatedGrimReaperFun θ` translates in the unit direction `T_θ = sin θ e₁ + cos θ e_{n+3}` (non-vertical whenever `θ ≠ 0`) over `(-π/2, π/2) × ℝ^{n+1}` with `H = cos x₀ > 0`, demonstrating sharpness of entireness in two-dimensional mean-convex non-vertical rigidity.
3. **Cylindrical minimal-graph translators, Bombieri–De Giorgi–Giusti horizontal translator, and one-dimensional horizontal translator rigidity**:
- cylindrical extension `(x, x_{k+1}) ↦ u₀(x)` turns every entire smooth minimal graph on `ℝᵏ` into an entire horizontal graphical translator (`T = ± e_{k+1}`, `H ≡ 0`) on `ℝ^{k+1}`; at `k = 8`, the Bombieri–De Giorgi–Giusti non-affine minimal graph yields a smooth non-affine entire horizontal graphical translator on `ℝ⁹` in `ℝ¹⁰`;
- conversely, in dimension `n = 1`, every entire graphical translating soliton on `ℝ¹` in `ℝ²` moving in a unit horizontal direction (`‖T‖ = 1` and `T₁ = 0`) is constant (and hence affine).

**Main declarations**

- `TranslatingSoliton.grimReaperSlab`, `TranslatingSoliton.grimReaperSlabOpen`, `TranslatingSoliton.grimReaperFun`, `TranslatingSoliton.contDiffOn_grimReaperFun`, `TranslatingSoliton.graphAreaElement_grimReaperFun`, `TranslatingSoliton.graphMeanCurvature_grimReaperFun`, `TranslatingSoliton.isGraphicalTranslatorOn_grimReaperFun`, `TranslatingSoliton.isClosed_image_grimReaperFun`, `TranslatingSoliton.isIntrinsicCompleteGraphOn_grimReaperFun`, `TranslatingSoliton.not_isAffineGraphFunOn_grimReaperFun`.
- `TranslatingSoliton.tiltedGrimReaperSlab`, `TranslatingSoliton.tiltedGrimReaperSlabOpen`, `TranslatingSoliton.tiltedGrimReaperFun`, `TranslatingSoliton.contDiffOn_tiltedGrimReaperFun`, `TranslatingSoliton.graphAreaElement_tiltedGrimReaperFun`, `TranslatingSoliton.graphMeanCurvature_tiltedGrimReaperFun`, `TranslatingSoliton.isGraphicalTranslatorOn_tiltedGrimReaperFun`, `TranslatingSoliton.isClosed_image_tiltedGrimReaperFun`, `TranslatingSoliton.isIntrinsicCompleteGraphOn_tiltedGrimReaperFun`, `TranslatingSoliton.not_isAffineGraphFunOn_tiltedGrimReaperFun`.
- `TranslatingSoliton.rotatedGrimReaperVelocity`, `TranslatingSoliton.norm_rotatedGrimReaperVelocity`, `TranslatingSoliton.isNonVerticalDirection_rotatedGrimReaperVelocity`, `TranslatingSoliton.rotatedGrimReaperFun`, `TranslatingSoliton.contDiffOn_rotatedGrimReaperFun`, `TranslatingSoliton.graphAreaElement_rotatedGrimReaperFun`, `TranslatingSoliton.graphMeanCurvature_rotatedGrimReaperFun`, `TranslatingSoliton.graphMeanCurvature_rotatedGrimReaperFun_pos`, `TranslatingSoliton.isGraphicalTranslatorOn_rotatedGrimReaperFun`, `TranslatingSoliton.isClosed_image_rotatedGrimReaperFun`, `TranslatingSoliton.isIntrinsicCompleteGraphOn_rotatedGrimReaperFun`, `TranslatingSoliton.not_isAffineGraphFunOn_rotatedGrimReaperFun`.
- `TranslatingSoliton.isEntireGraphicalTranslator_cylindricalGraphLift`, `TranslatingSoliton.isEntireGraphicalTranslator_neg_cylindricalGraphLift`, `TranslatingSoliton.exists_nonAffine_entire_horizontal_translator_fin_nine`, `TranslatingSoliton.isConst_of_isEntireGraphicalTranslator_horizontal_fin_one`, `TranslatingSoliton.isAffineGraphFun_of_isEntireGraphicalTranslator_horizontal_fin_one`.

**Sources**: [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Altschuler & Wu 1994](https://doi.org/10.1007/bf01234317), *Translating surfaces of the non-parametric mean curvature flow with prescribed contact angle*; [Hoffman, Ilmanen, Martín & White 2019](https://doi.org/10.1007/s00526-019-1560-x), *Graphical translators for mean curvature flow*; [Shahriyari 2014](https://doi.org/10.1007/s10711-014-0028-6), *Translating graphs by mean curvature flow*


### Parabolic Estimates and Small-Entropy Blowdown for Graphical Mean Curvature Flow

`PaperLib.Geometry.TranslatingSoliton.ParabolicEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TranslatingSoliton/ParabolicEstimates.lean) · 26 public theorems · 4 definitions · 945 lines

Flags: **1 megatheorem** (stated, not proved)

Foundational shrinker-cylinder geometry, pure-standard-axioms base-case and sharpness theorems for graphical mean curvature flow, pure-standard-axioms Evans–Spruck gradient and Ecker–Huisken curvature estimates, the published small-entropy blowdown `megatheorem`, and pure-standard-axioms bounded-gradient Bernstein rigidity for entire graphical translating solitons (`namespace TranslatingSoliton`):

1. **Shrinker cylinder normal-graph geometry (standard Lean axioms)**: the round shrinking cylinder `shrinkerCylinder2D v = {p ∈ ℝ³ | ‖p - ⟪p, v⟫_ℝ • v‖² = 2}` along a unit axis `v`, its outward unit normal `shrinkerCylinder2DNormal v p`, coincidence along `e₃` with `MeasureTheory.standardShrinkerCylinder 2 1`, normal-graph convergence `IsNormalGraphConvergingToCylinder2D`, and global affine rigidity `isAffineGraphFun_of_graphSecondFFNormSq_eq_zero` from vanishing second fundamental form.
2. **Base-case and sharpness theorems for graphical MCF (standard Lean axioms)**: stationary affine solutions (`stationaryAffineFlow_isGraphicalMCFOn`, `evans_spruck_gradient_bound_stationaryAffine`, `ecker_huisken_curvature_bound_stationaryAffine`), the exact shrinking-sphere upper hemisphere solution `shrinkingSphereCap n r₀` proving that the area-element factor `V⁴` in the Ecker–Huisken curvature estimate cannot be replaced by `‖∇ w‖⁴` (`exists_shrinkingSphereCap_isGraphicalMCFOn_violating_grad4_bound`), and an oscillatory counterexample showing the graphical MCF PDE hypothesis is essential in the Evans–Spruck gradient estimate (`not_evans_spruck_without_mcf_pde`).
3. **Published blowdown `megatheorem` and proved parabolic estimates**:
- `ilmanen_white_brendle_small_entropy_blowdown_2d` (published `megatheorem`: Huisken 1990; Ilmanen 1994; White 2003, 2005; Colding–Minicozzi 2012; Brendle 2016, Thm. 1.1).
- `evans_spruck_graphical_mcf_gradient_estimate` (Evans–Spruck 1992, Cor. 5.3; proved under standard Lean axioms in `PaperLib.Geometry.GeometricFlow.GraphicalMCFGradient`).
- `ecker_huisken_graphical_mcf_curvature_estimate` (Ecker–Huisken 1991, Cor. 3.2(ii); proved under standard Lean axioms in `PaperLib.Geometry.GeometricFlow.GraphicalMCFCurvature`).
4. **Bounded-gradient entire translator rigidity (standard Lean axioms)**: every entire graphical translating soliton with globally bounded gradient is an affine hyperplane (`isAffineGraphFun_of_entire_bounded_gradient_translator`).

**Megatheorems (literature results taken as axioms)**

- `ilmanen_white_brendle_small_entropy_blowdown_2d` — Small-Entropy Blowdown Dichotomy for Complete 2D Graphical Translators [Huisken 1990; Ilmanen 1994; White 2002; White 2005]

**Main declarations**

- `TranslatingSoliton.shrinkerCylinder2D`, `TranslatingSoliton.shrinkerCylinder2DNormal`, `TranslatingSoliton.norm_shrinkerCylinder2DNormal`, `TranslatingSoliton.inner_shrinkerCylinder2DNormal_axis`, `TranslatingSoliton.shrinkerCylinder2D_e3_eq`, `TranslatingSoliton.IsNormalGraphConvergingToCylinder2D`, `TranslatingSoliton.isNormalGraphConvergingToCylinder2D_const`.
- `TranslatingSoliton.isAffineGraphFun_of_graphSecondFFNormSq_eq_zero`, `TranslatingSoliton.stationaryAffineFlow_isGraphicalMCFOn`, `TranslatingSoliton.evans_spruck_gradient_bound_stationaryAffine`, `TranslatingSoliton.ecker_huisken_curvature_bound_stationaryAffine`.
- `TranslatingSoliton.shrinkingSphereCap`, `TranslatingSoliton.contDiffOn_shrinkingSphereCap`, `TranslatingSoliton.gradient_shrinkingSphereCap`, `TranslatingSoliton.graphAreaElement_shrinkingSphereCap`, `TranslatingSoliton.graphMeanCurvature_shrinkingSphereCap`, `TranslatingSoliton.isGraphicalMCFOn_shrinkingSphereCap`, `TranslatingSoliton.graphSecondFFNormSq_shrinkingSphereCap_zero`, `TranslatingSoliton.exists_shrinkingSphereCap_isGraphicalMCFOn_violating_grad4_bound`, `TranslatingSoliton.not_evans_spruck_without_mcf_pde`.
- `TranslatingSoliton.ilmanen_white_brendle_small_entropy_blowdown_2d`, `TranslatingSoliton.evans_spruck_graphical_mcf_gradient_estimate`, `TranslatingSoliton.ecker_huisken_graphical_mcf_curvature_estimate`.
- `TranslatingSoliton.isAffineGraphFun_of_entire_bounded_gradient_translator`.

**Sources**: [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Huisken 1990](https://doi.org/10.4310/jdg/1214444099), *Asymptotic behavior for singularities of the mean curvature flow*; [Ilmanen 1994](https://doi.org/10.1090/memo/0520), *Elliptic regularization and partial regularity for motion by mean curvature*; [White 2002](https://doi.org/10.1090/s0894-0347-02-00406-x), *The nature of singularities in mean curvature flow of mean-convex sets*; [White 2005](https://doi.org/10.4007/annals.2005.161.1487), *A local regularity theorem for mean curvature flow*; [Colding & Minicozzi 2012](https://doi.org/10.4007/annals.2012.175.2.7), *Generic mean curvature flow I; generic singularities*; [Brendle 2016](https://doi.org/10.4007/annals.2016.183.2.6), *Embedded self-similar shrinkers of genus 0*; [Evans & Spruck 1992](https://doi.org/10.1007/bf02921385), *Motion of level sets by mean curvature III*; [Ecker & Huisken 1991](https://doi.org/10.1007/bf01232278), *Interior estimates for hypersurfaces moving by mean curvature*


### Structural Elliptic PDE and Mean-Convexity Dichotomy for Graphical Translating Solitons

`PaperLib.Geometry.TranslatingSoliton.StructuralPDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TranslatingSoliton/StructuralPDE.lean) · 13 public theorems · 1 definitions · 1,214 lines

This module establishes the second-order elliptic partial differential equations satisfied by ambient normal projections, the mean curvature `H_u`, the reciprocal area element `v_u⁻¹`, and the weighted mean curvature `v_u · H_u` of a graphical translating soliton of mean curvature flow in `ℝ^{n+1}`, together with the Hopf strong maximum principle for nonnegative supersolutions, the resulting mean-convexity dichotomy, and global mean-convexity from nonnegativity outside a compact set under standard Lean axioms (`namespace TranslatingSoliton`).

**Main declarations**

- `TranslatingSoliton.hopf_strong_maximum_principle_nonneg`: if `f ∈ C²(Ω)` is nonnegative on an open connected domain `Ω ⊆ ℝⁿ` and satisfies `PDE.nonDivergenceOp a b 0 f ≤ 0` for a continuous positive-definite matrix field `a` and continuous drift `b`, then either `f ≡ 0` on `Ω` or `0 < f` everywhere on `Ω`.
- `TranslatingSoliton.nonDivergenceOp_inner_graphUpwardNormal_of_translator`: unified Jacobi PDE `∑_{i,j} g^{ij}(∇u) ∂ᵢ∂ⱼ ⟪ν_u, V⟫ + ⟪T', ∇⟪ν_u, V⟫⟫ + |A_u|² ⟪ν_u, V⟫ = 0` for any constant vector `V ∈ ℝ^{n+1}` on a `C³` graphical translating soliton.
- `TranslatingSoliton.nonDivergenceOp_inv_graphAreaElement_of_translator`: specialization of the Jacobi PDE to `v_u⁻¹ = ⟪ν_u, e_{n+1}⟫`.
- `TranslatingSoliton.nonDivergenceOp_graphMeanCurvature_of_translator`: structural elliptic PDE `∑_{i,j} g^{ij}(∇u) ∂ᵢ∂ⱼ H_u + ⟪T', ∇H_u⟫ + |A_u|² H_u = 0` for the mean curvature `H_u`.
- `TranslatingSoliton.graphMeanCurvature_eq_zero_or_pos_of_nonneg`, `TranslatingSoliton.graphMeanCurvature_eq_zero_or_pos_of_entire_nonneg`: mean-convexity dichotomy (`H_u ≡ 0` or `H_u > 0` everywhere) on open connected domains and on all of `ℝⁿ`.
- `TranslatingSoliton.weightedMeanCurvatureDrift`, `TranslatingSoliton.nonDivergenceOp_areaElement_mul_meanCurvature_of_translator`: homogeneous zero-zeroth-order elliptic PDE satisfied by the weighted mean curvature `v_u · H_u`.
- `TranslatingSoliton.graphMeanCurvature_nonneg_of_nonneg_outside_compact`: an entire graphical translating soliton on `ℝⁿ` with `H_u ≥ 0` outside a compact set satisfies `H_u ≥ 0` everywhere.
- `TranslatingSoliton.nonDivergenceOp_graphMeanCurvature_zero`, `TranslatingSoliton.nonDivergenceOp_graphMeanCurvature_grimReaperFun`, `TranslatingSoliton.nonDivergenceOp_graphMeanCurvature_rotatedGrimReaperFun`: concrete witnesses on the flat hyperplane, the vertical grim reaper cylinder, and the non-vertical rotated grim reaper.

**Sources**: [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Colding & Minicozzi 2011](https://doi.org/10.1090/gsm/121), *A Course in Minimal Surfaces*; [Spruck & Xiao 2020](https://doi.org/10.1353/ajm.2020.0023), *Complete translating solitons to the mean curvature flow in ℝ3 with nonnegative mean curvature*; [Hoffman, Ilmanen, Martín & White 2019](https://doi.org/10.1007/s00526-019-1560-x), *Graphical translators for mean curvature flow*; [Shahriyari 2014](https://doi.org/10.1007/s10711-014-0028-6), *Translating graphs by mean curvature flow*


### Vertical Graphical Translating Solitons in `ℝ³`: Classification, Convexity, and Obstructions

`PaperLib.Geometry.TranslatingSoliton.VerticalClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Geometry/TranslatingSoliton/VerticalClassification.lean) · 22 public theorems · 3 definitions · 1,344 lines

Flags: 3 results depend on megatheorems

Canonical definitions, standard-axiom geometric/ODE/entropy theorems, and corollaries derived from the Hoffman–Ilmanen–Martín–White (2019) complete classification of vertical graphical translating solitons in `ℝ³` (`PaperLib.Geometry.GeometricFlow.HIMWClassification`, `namespace TranslatingSoliton`):

1. **Canonical definitions (standard Lean axioms)**:
- `IsStandardBowlSoliton2D`: entire smooth upward-translating (`T = e₃`), radially symmetric, strictly convex height function `b : ℝ² → ℝ` normalized by `b(0) = 0` with quadratic lower growth `b(x) ≥ c ‖x‖² - C` (`c > 0`).
- `IsBowlSoliton2DAlong`: rigid Euclidean motion `p ↦ O p + p₀` of the standard 2D bowl soliton translating along a unit direction `T = O e₃`.
- `IsOpenSlab2D`: open slab `{x ∈ ℝ² | a < ⟪x, e⟫ < b}` (`‖e‖ = 1`, `a < b`), together with openness, convexity, non-entireness, explicit grim reaper slab witnesses, and non-slabness of open Euclidean balls.
2. **Pure geometric, ODE, and entropy theorems (standard Lean axioms)**:
- `convexOn_of_posSemidef_graphHessianMatrix`: `C²` functions with positive semidefinite `graphHessianMatrix` on an open convex domain are convex, witnessed on `grimReaperFun`.
- `not_entire_graph_of_convex_slab_over_transversal` and `not_entire_graph_of_bowl_soliton_over_transversal`: no rotated entire graph in `ℝ³` equals the graph of a `C¹` convex function over an open slab, and no entire graph over `ℝ²` equals a bowl soliton translating along a non-vertical unit direction.
- `exists_linearIsometryEquiv_map_eq_single_last` and `exists_vertical_translator_of_pos_meanCurvature`: rotating a strictly mean-convex entire graphical translator so that its velocity aligns with `e_{n+1}` produces a smooth closed (hence intrinsically complete) connected vertical graphical translator over an open domain.
- `existsUnique_isStandardBowlSoliton2D` (Altschuler–Wu 1994; Clutterbuck–Schnürer–Schulze 2007), proved unconditionally via `PaperLib.Analysis.ODE.RadialBowlProfile` and `PaperLib.Geometry.GeometricFlow.BowlSolitonExistence`.
- `hypersurfaceEntropy_isStandardBowlSoliton2D` and `hypersurfaceEntropy_isStandardBowlSoliton2D_lt_two` (Hershkovits 2020), proved unconditionally via Huisken monotonicity and cylindrical asymptotics (`PaperLib.Geometry.GeometricFlow.BowlSolitonEntropy`).
3. **Convexity and classification corollaries (`@[megatheorem_corollary]`)**:
- `spruck_xiao_convexity_vertical_translator_2d` (Spruck–Xiao 2020), deduced from `PaperLib.TranslatingSoliton.hoffman_ilmanen_martin_white_complete_vertical_translator_2d` via convexity of all three HIMW families and positive semidefiniteness of `C²` convex Hessians.
- `shahriyari_wang_himw_vertical_translator_2d` (Shahriyari 2015; Wang 2011; Hoffman–Ilmanen–Martín–White 2019), deduced from `PaperLib.TranslatingSoliton.hoffman_ilmanen_martin_white_complete_vertical_translator_2d`.
4. **Corollaries and sharpness counterexample**:
- `isBowlSoliton2DAlong_of_entire_vertical_translator_2d` (`@[megatheorem_corollary]`).
- `exists_incomplete_vertical_translator_on_ball_not_univ_not_slab` (standard Lean axioms): restricting the grim reaper cylinder to an open ball of radius `1/2` shows that completeness is essential in the vertical classification theorem.

**Main declarations**

- `TranslatingSoliton.IsStandardBowlSoliton2D`, `TranslatingSoliton.IsBowlSoliton2DAlong`, `TranslatingSoliton.IsOpenSlab2D`, `TranslatingSoliton.isOpenSlab2D_grimReaperSlab_one`, `TranslatingSoliton.isOpenSlab2D_tiltedGrimReaperSlab_zero`, `TranslatingSoliton.not_isOpenSlab2D_ball`.
- `TranslatingSoliton.convexOn_of_posSemidef_graphHessianMatrix`, `TranslatingSoliton.posSemidef_graphHessianMatrix_grimReaperFun`.
- `TranslatingSoliton.not_entire_graph_of_convex_slab_over_transversal`, `TranslatingSoliton.not_entire_graph_of_bowl_soliton_over_transversal`, `TranslatingSoliton.exists_linearIsometryEquiv_map_eq_single_last`, `TranslatingSoliton.exists_vertical_translator_of_pos_meanCurvature`.
- `TranslatingSoliton.existsUnique_isStandardBowlSoliton2D`, `TranslatingSoliton.hypersurfaceEntropy_isStandardBowlSoliton2D`, `TranslatingSoliton.spruck_xiao_convexity_vertical_translator_2d`, `TranslatingSoliton.shahriyari_wang_himw_vertical_translator_2d`.
- `TranslatingSoliton.isBowlSoliton2DAlong_of_entire_vertical_translator_2d`, `TranslatingSoliton.hypersurfaceEntropy_isStandardBowlSoliton2D_lt_two`, `TranslatingSoliton.exists_incomplete_vertical_translator_on_ball_not_univ_not_slab`.

**Literature-linked results**

- *theorem, close match* — Derived as a `@[megatheorem_corollary]` theorem (`TranslatingSoliton.isBowlSoliton2DAlong_of_entire_vertical_translator_2d`). (1 declaration; Spruck & Xiao 2020; Shahriyari 2014; Hoffman, Ilmanen, Martín & White 2019)

**Sources**: [Ecker 2004](https://doi.org/10.1007/978-0-8176-8210-1), *Regularity Theory for Mean Curvature Flow*; [Mantegazza 2011](https://doi.org/10.1007/978-3-0348-0145-4), *Lecture Notes on Mean Curvature Flow*; [Altschuler & Wu 1994](https://doi.org/10.1007/bf01234317), *Translating surfaces of the non-parametric mean curvature flow with prescribed contact angle*; [Clutterbuck, Schnürer & Schulze 2007](https://doi.org/10.1007/s00526-006-0033-1), *Stability of translating solutions to mean curvature flow*; [Hershkovits 2019](https://doi.org/10.1515/crelle-2019-0023), *Translators asymptotic to cylinders*; [Colding & Minicozzi 2012](https://doi.org/10.4007/annals.2012.175.2.7), *Generic mean curvature flow I; generic singularities*; [Spruck & Xiao 2020](https://doi.org/10.1353/ajm.2020.0023), *Complete translating solitons to the mean curvature flow in ℝ3 with nonnegative mean curvature*; [Shahriyari 2014](https://doi.org/10.1007/s10711-014-0028-6), *Translating graphs by mean curvature flow*; [Wang 2011](https://doi.org/10.4007/annals.2011.173.3.1), *Convex solutions to the mean curvature flow*; [Hoffman, Ilmanen, Martín & White 2019](https://doi.org/10.1007/s00526-019-1560-x), *Graphical translators for mean curvature flow*


