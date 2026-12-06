# Inverse Problem

Area `PaperLib.NumericalAnalysis.InverseProblem` of DeepMind's PaperLib: 7 modules, 346 public theorems, 55 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Core/TikhonovMorozovLandweber` | 69 | Tikhonov Regularization, Morozov Discrepancy Principle, and Landweber Iteration |
| `LandweberSpectralFilter/SpectralFilterRegularization` | 54 | Spectral-Filter Regularization and Landweber Monotonicity |
| `SpectralFilterRegularization/MorozovDiscrepancyConverse` | 15 | Morozov Discrepancy Principle, Converse-Optimality, Saturation, and Minimax Lower Bounds |
| `SpectralFilterRegularization/SpectralFilterFamilies` | 81 | Spectral Filter Regularization Families, Showalter Flow, and A Priori Hölder Rates |
| `SpectralFilterSourceCond/SpectralFilterQualification` | 79 | Spectral Filter Regularization, Qualification, Saturation, and Bakushinskii's Theorem |
| `StuartBayesGaussNewton/BakushinskiiGaussNewton` | 35 | Bakushinskii's Veto, Iteratively Regularized Gauss–Newton, and Tangential Cone Discrepancy |
| `StuartBayesGaussNewton/StuartBayesPosterior` | 13 | Stuart Bayesian Inverse Well-Posedness and Cameron–Martin MAP Equivalence |

### Tikhonov Regularization, Morozov Discrepancy Principle, and Landweber Iteration

`PaperLib.NumericalAnalysis.InverseProblem.Core.TikhonovMorozovLandweber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/InverseProblem/Core/TikhonovMorozovLandweber.lean) · 69 public theorems · 9 definitions · 1,477 lines

Flags: 1 formalization caveat

Spectral and variational regularization theory for bounded linear operators `T : H₁ →L[ℝ] H₂` between real Hilbert spaces, proved using standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Tikhonov regularization**: `normalOp`, `tikhonovResolvent`, `tikhonovOp`, `tikhonovSolution`, strict minimization of `tikhonovFunctional`, and noise stability `‖tikhonovOp T α‖ ≤ 1 / (2√α)`.
2. **Hölder rates**: `normalOpPow` and `tikhonov_sourceCondition_holderRate` for `0 < ν ≤ 1`.
3. **Saturation at `ν = 1`**: `tikhonov_saturation_twoThirds`, universal `Ω(α)` exact-data lower bound, and worst-case noisy `Ω(δ^(2/3))` lower bound.
4. **Morozov discrepancy principle**: parameter existence (`exists_morozov_param`), operator interpolation (`0 < ν ≤ 1/2`), parameter lower bound, and `morozovDiscrepancy_optimal_rate`.
5. **Landweber iteration**: spectral filter representation (`landweberIter_eq_cfc`), bias/noise bounds, and `landweber_iteration_sourceCondition_rate` for all `ν > 0` without saturation.
6. **Concrete witnesses**: 2D `EuclideanSpace ℝ (Fin 2)` witnesses with `diag(1, 1/2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`tikhonovFunctional`, `tikhonovFunctional_def`, `tikhonovFunctional_apply`, `tikhonovFunctional_nonneg`, `normalOp`, `normalOp_def`, `normalOp_apply`, `isPositive_normalOp`, `isSelfAdjoint_normalOp`, `nonneg_normalOp`, `opNorm_normalOp`, `spectrum_normalOp_nonneg`, `spectrum_normalOp_le`, `tikhonovResolvent`, `tikhonovResolvent_def`, `isSelfAdjoint_tikhonovResolvent`, `nonneg_tikhonovResolvent`, `tikhonovResolvent_mul_eq_one`, `mul_tikhonovResolvent_eq_one`, `tikhonovResolvent_eq_ringInverse`, `opNorm_tikhonovResolvent_le`, `tikhonovResolvent_sub_tikhonovResolvent`, `tikhonovOp`, `tikhonovOp_def`, `tikhonovOp_apply`, `tikhonovSolution`, `tikhonovSolution_def`, `tikhonovSolution_eq`, `normalOp_add_smul_tikhonovSolution`, `eq_tikhonovSolution_iff_normalEq`, `tikhonovFunctional_eq_add`, `tikhonovFunctional_tikhonovSolution_le`, `tikhonovFunctional_tikhonovSolution_lt`, `isMinOn_tikhonovFunctional`, `eq_tikhonovSolution_of_isMinOn`, `existsUnique_isMinOn_tikhonovFunctional`, `tikhonovOp_comp_self`, `tikhonovSolution_exact_sub`, `tikhonovSolution_sub_eq`, `opNorm_tikhonovOp_le` …

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Groetsch 1984](https://openalex.org/W114314968), *The Theory of Tikhonov Regularization for Fredholm Equations of the First Kind*; [Morozov 1984](https://doi.org/10.1007/978-1-4612-5280-1), *Methods for Solving Incorrectly Posed Problems*; [Landweber 1951](https://doi.org/10.2307/2372313), *An Iteration Formula for Fredholm Integral Equations of the First Kind*


### Spectral-Filter Regularization and Landweber Monotonicity

`PaperLib.NumericalAnalysis.InverseProblem.LandweberSpectralFilter.SpectralFilterRegularization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/InverseProblem/LandweberSpectralFilter/SpectralFilterRegularization.lean) · 54 public theorems · 12 definitions · 1,235 lines

General linear spectral-filter regularization theory (Engl–Hanke–Neubauer) for bounded linear operators `T : H₁ →L[ℝ] H₂` between universe-polymorphic real Hilbert spaces under standard Lean axioms: general filter operators, stability/bias bounds, exact-data / Moore–Penrose convergence, optimal Hölder rates, canonical filters (`tikhonovFilter`, `lavrentievOp`, `landweberFilter`, `tsvdDiagOp`) with saturation vs. infinite qualification, Landweber discrepancy-principle monotonicity and rate (reusing `landweberIter` and `truncatedSvdFilter`), and witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`SpectralRegularizationFilter`, `residual`, `residual_def`, `residual_apply`, `residual_zero`, `abs_residual_le`, `continuousOn_residual`, `HasQualification`, `hasQualification_iff`, `HasQualification.bound`, `HasQualification.mono`, `SpectralRegularizationFilter.filterOp`, `SpectralRegularizationFilter.filterOp_def`, `SpectralRegularizationFilter.filterOp_apply`, `SpectralRegularizationFilter.opNorm_filterOp_le`, `SpectralRegularizationFilter.filterOp_exact_sub`, `SpectralRegularizationFilter.filterOp_sub_eq`, `SpectralRegularizationFilter.norm_filterOp_exact_sub_le`, `SpectralRegularizationFilter.spectralFilter_tendsto_exact`, `SpectralRegularizationFilter.spectralFilter_tendsto_moorePenrose`, `spectralFilter_holderSource_rate_of_bounds`, `spectralFilter_holderSource_optimalRate`, `tikhonovFilter`, `tikhonovFilter_g`, `tikhonovFilter_specBound`, `tikhonovFilter_stabConst`, `tikhonovFilter_biasConst`, `tikhonovFilter_hasQualification_one`, `tikhonovFilter_not_hasQualification_of_gt_one`, `lavrentievOp`, `lavrentievOp_def`, `lavrentievOp_apply`, `mul_lavrentievOp_eq_one`, `opNorm_lavrentievOp_le`, `lavrentievOp_exact_sub`, `lavrentievOp_tendsto_exact`, `lavrentievOp_holderSource_optimalRate`, `landweberFilterFn`, `landweberFilterFn_def`, `landweberFilterFn_apply` …

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Groetsch 1984](https://openalex.org/W114314968), *The Theory of Tikhonov Regularization for Fredholm Equations of the First Kind*; Rudin 1991, *Functional Analysis*; [Landweber 1951](https://doi.org/10.2307/2372313), *An Iteration Formula for Fredholm Integral Equations of the First Kind*


### Morozov Discrepancy Principle, Converse-Optimality, Saturation, and Minimax Lower Bounds

`PaperLib.NumericalAnalysis.InverseProblem.SpectralFilterRegularization.MorozovDiscrepancyConverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/InverseProblem/SpectralFilterRegularization/MorozovDiscrepancyConverse.lean) · 15 public theorems · 0 definitions · 1,397 lines

Extends `SpectralFilterFamilies` with posterior parameter choice, converse, saturation, and information-theoretic optimality (Engl–Hanke–Neubauer 1996, Chapters 4–5), proved under standard Lean axioms:

1. **Morozov discrepancy principle**: parameter existence for continuous filters and discrete TSVD, general spectral Hölder interpolation `norm_normalOpPow_le_interpolation_general` (`ν > 0`), and optimal rate `morozovDiscrepancy_spectralFilter_optimalRate` (`ν + 1/2 ≤ G.qual`).
2. **Converse-optimality, saturation, & minimax**: dyadic converse theorem `spectralFilter_converse_sourceCondition`, `m`-iterated Tikhonov saturation, minimax lower bound `minimax_holderSource_lowerBound`, and 2D `diagTwo 1 (1 / 2)` witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_normalOpPow_le_interpolation_general`, `exists_morozov_param_of_continuousFilter`, `morozov_param_lower_bound_spectralFilter`, `morozovDiscrepancy_spectralFilter_optimalRate`, `exists_truncatedSvd_morozov_param`, `truncatedSvd_morozovDiscrepancy_optimalRate`, `truncatedSvdFilter_residual_ge_of_lt`, `showalterFilter_residual_ge_of_le`, `iteratedTikhonovFilter_residual_ge_of_le`, `spectralFilter_converse_sourceCondition`, `iteratedTikhonov_exact_sub_norm_ge`, `eq_zero_of_iteratedTikhonov_exact_sub_littleO`, `mem_ker_of_iteratedTikhonov_starProjection_littleO`, `minimax_holderSource_lowerBound`, `isSingularSystem_diagTwo`

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Morozov 1984](https://doi.org/10.1007/978-1-4612-5280-1), *Methods for Solving Incorrectly Posed Problems*


### Spectral Filter Regularization Families, Showalter Flow, and A Priori Hölder Rates

`PaperLib.NumericalAnalysis.InverseProblem.SpectralFilterRegularization.SpectralFilterFamilies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/InverseProblem/SpectralFilterRegularization/SpectralFilterFamilies.lean) · 81 public theorems · 16 definitions · 1,297 lines

Flags: 1 formalization caveat

Unified qualification-`ν₀` spectral regularization filter families for bounded linear operators `T : H₁ →L[ℝ] H₂` between real Hilbert spaces (Engl–Hanke–Neubauer 1996, Chapter 4), proved under standard Lean axioms:

1. **Qualification-`ν₀` spectral filters**: `SpectralFilterFamily`, universal stability `√λ |g_α(λ)| ≤ √(C_s C_f) / √α`, residual interpolation `λ^ν |1 - λ g_α(λ)| ≤ C_q α^ν`, `spectralFilterRegOp`, `cfc` equivalence, and Lavrentiev/iterated Tikhonov equivalence.
2. **Canonical instantiations**: `truncatedSvdFilterFamily`, `iteratedTikhonovFilterFamily` (order `m ≥ 1`, overcoming `ν₀ = 1` saturation), and `showalterFilterFamily` with gradient-flow ODE `hasDerivAt_showalterFlow`.
3. **A priori Hölder rates**: `spectralFilter_exact_sub_norm_le` and optimal rate `spectralFilter_holderSource_optimalRate` (`O(δ^{2ν/(2ν+1)})` for `0 < ν ≤ G.qual`).

**Public declarations** (extracted from source; the module docstring lists none)

`SpectralFilterFamily`, `residual`, `residual_def`, `residual_apply`, `sqrt_mul_abs_filter_le`, `rpow_mul_abs_residual_le_of_le`, `tendsto_residual_zero`, `hasSum_inner_orthonormal`, `tsum_sq_eq_norm_sq_of_hasSum_orthonormal`, `summable_sq_inner`, `norm_le_mul_of_hasSum_orthonormal`, `tsum_norm_sq_inner_right_le`, `cfc_apply_of_eigenvector`, `spectralFilter_singular_bound`, `spectralFilterRegOp`, `spectralFilterRegOp_def`, `spectralFilterRegOp_apply`, `spectralFilterSolution`, `spectralFilterSolution_def`, `spectralFilterSolution_apply`, `spectralFilter_opNorm_le`, `hasSum_spectralFilter_coord`, `normalOpPow_right`, `hasSum_spectralFilterSolution_exact`, `spectralFilterOp_eq_cfc_comp_adjoint`, `spectralFilterSolution_eq_cfc`, `lavrentievRegOp`, `lavrentievRegOp_def`, `lavrentievSolution`, `lavrentievSolution_def`, `lavrentievSolution_apply`, `lavrentiev_opNorm_le`, `lavrentiev_exact_sub_norm_le`, `iteratedLavrentiev`, `iteratedLavrentiev_zero`, `iteratedLavrentiev_succ`, `iteratedTikhonov`, `iteratedTikhonov_zero`, `iteratedTikhonov_succ`, `iteratedTikhonov_eq_iteratedLavrentiev` …

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Groetsch 1984](https://openalex.org/W114314968), *The Theory of Tikhonov Regularization for Fredholm Equations of the First Kind*


### Spectral Filter Regularization, Qualification, Saturation, and Bakushinskii's Theorem

`PaperLib.NumericalAnalysis.InverseProblem.SpectralFilterSourceCond.SpectralFilterQualification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/InverseProblem/SpectralFilterSourceCond/SpectralFilterQualification.lean) · 79 public theorems · 13 definitions · 1,355 lines

General spectral regularization theory for bounded linear operators `T : H₁ →L[ℝ] H₂` between real Hilbert spaces (Engl–Hanke–Neubauer, Chapters 3–4), proved using standard Lean axioms: spectral filters (`spectralFilterOp`, `spectralResidual`), qualification (`HasQualificationWith`), optimal Hölder rates (`spectralFilter_qualificationNu_holderSourceOpt`), canonical methods (Tikhonov `ν₀ = 1`, `m`-iterated Tikhonov `ν₀ = m`, Showalter/Landweber/TSVD `ν₀ = ⊤`), Neubauer saturation (`showalterIteratedTikhonov_saturatesAt_qMul2`, `tikhonov_saturatesAt_one`), Bakushinskii's theorem (`bakushinskiiImpossibility_noNoiseFreeRate`), and non-vacuity witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`spectralFilterOp`, `spectralFilterOp_def`, `spectralFilterOp_apply`, `spectralResidual`, `spectralResidual_def`, `spectralResidual_apply`, `HasQualificationWith`, `hasQualificationWith_iff`, `HasQualification`, `hasQualification_iff`, `HasQualificationWith.mono`, `HasQualificationWith.mono_domain`, `HasQualification.mono`, `HasQualification.mono_domain`, `spectralFilterOp_comp_self`, `spectralFilterOp_exact_sub`, `spectralFilterOp_sub_eq`, `opNorm_spectralFilterOp_le`, `norm_spectralFilterOp_exact_sub_le`, `spectralFilter_qualificationNu_holderSourceOpt_of_bounds`, `spectralFilter_qualificationNu_holderSourceOpt`, `spectralFilter_hasQualification_holderSourceOpt`, `tikhonovFilter`, `tikhonovFilter_def`, `tikhonovFilter_apply`, `tikhonovFilter_residual`, `spectralFilterOp_tikhonovFilter`, `tikhonovFilter_hasQualificationWith`, `tikhonovFilter_hasQualification`, `not_hasQualification_zeroFilter`, `iteratedTikhonovFilter`, `iteratedTikhonovFilter_def`, `iteratedTikhonovFilter_apply`, `iteratedTikhonovFilter_zero`, `iteratedTikhonovFilter_one`, `iteratedTikhonovFilter_residual`, `continuousOn_iteratedTikhonovFilter`, `iteratedTikhonovFilter_hasQualificationWith`, `iteratedTikhonovFilter_hasQualification`, `not_hasQualification_iteratedTikhonovFilter_of_gt` …

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; Rudin 1991, *Functional Analysis*; [Bakushinskii 1984](https://doi.org/10.1016/0041-5553(84)90253-2), *Remarks on choosing a regularization parameter using the quasi-optimality and ratio criterion*


### Bakushinskii's Veto, Iteratively Regularized Gauss–Newton, and Tangential Cone Discrepancy

`PaperLib.NumericalAnalysis.InverseProblem.StuartBayesGaussNewton.BakushinskiiGaussNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/InverseProblem/StuartBayesGaussNewton/BakushinskiiGaussNewton.lean) · 35 public theorems · 5 definitions · 896 lines

Foundational theorems for iterative nonlinear regularization using standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- **Bakushinskii's veto**: `bakushinskii_veto`, `bakushinskii_veto_tendsto`, `bakushinskii_veto_paramChoice`, `unbounded_inv_of_isCompactOperator`, and `bakushinskii_veto_of_isCompactOperator`.
- **Iteratively regularized Gauss–Newton (IRGN)**: `irgnStep`, `irgnIter`, variational excess and uniqueness, `irgnStep_norm_error_le`, `irgnIter_norm_le_of_alpha_ge`, `irgnIter_exact_converges`, and `bakushinskii_regularizedNewton_sourceRate` (`O(δ^(1/2))`).
- **Tangential cone condition and discrepancy principle**: `nonlinLandweberStep`, `nonlinLandweberIter` monotonicity and finite Morozov termination, IRGN discrepancy estimates, and `englscherzer_tangentialCone_discrepancy`.
- **Scalar quadratic model**: `quadScalarMap` (`x ↦ x + c * x ^ 2`), its Fréchet derivative, and tangential cone verification.

**Sources**: [Kaltenbacher, Neubauer & Scherzer 2008](https://doi.org/10.1515/9783110208276), *Iterative Regularization Methods for Nonlinear Ill-Posed Problems*; [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Blaschke, Neubauer & Scherzer 1997](https://doi.org/10.1093/imanum/17.3.421), *On convergence rates for the iteratively regularized Gauss-Newton method*; [Hanke, Neubauer & Scherzer 1995](https://doi.org/10.1007/s002110050158), *A convergence analysis of the Landweber iteration for nonlinear ill-posed problems*; [Bakushinskii 1984](https://doi.org/10.1016/0041-5553(84)90253-2), *Remarks on choosing a regularization parameter using the quasi-optimality and ratio criterion*


### Stuart Bayesian Inverse Well-Posedness and Cameron–Martin MAP Equivalence

`PaperLib.NumericalAnalysis.InverseProblem.StuartBayesGaussNewton.StuartBayesPosterior` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/InverseProblem/StuartBayesGaussNewton/StuartBayesPosterior.lean) · 13 public theorems · 0 definitions · 516 lines

Foundational theorems for Bayesian inverse problems built directly on the canonical carriers `ProbabilityTheory.gibbsPartition`, `ProbabilityTheory.gibbsPosterior`, `ProbabilityTheory.gaussianMisfitPotential`, `ContinuousLinearMap.tikhonovBilin`, and `PaperLib.NumericalAnalysis.InverseRegularization.tikhonovSolution`, using standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- **Gibbs/Bayesian expectation & Stuart well-posedness**: `integral_gibbsPosterior_eq`, `abs_gibbsPartition_sub_le_of_bddBelow`, `hellingerSq_gibbsPosterior_le`, `stuartBayesianPosterior_hellingerLipschitz`, `stuartBayesianPosterior_hellingerLipschitz_of_bddAbove_set`, `tvDist_le_two_mul_sqrt_hellingerSq`, and `tvDist_gibbsPosterior_le`.
- **Gaussian misfit & Cameron–Martin MAP equivalence**: `gaussianMisfitPotential_localLip_normed`, `gaussianMisfitPotential_add_eq_tikhonovFunctional`, `isMinOn_gaussianMap_tikhonovSolution`, `existsUnique_isMinOn_gaussianMap`, `existsUnique_tikhonovBilin_eq_inner`, and `eq_tikhonovSolution_iff_forall_tikhonovBilin`.
- **Concrete non-degenerate witnesses**: `witness_stuartBayes_bool` via `bernoulliMeasure` and `witness_gaussianMap_2d` on `EuclideanSpace ℝ (Fin 2)`.

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Vogel 2002](https://doi.org/10.1137/1.9780898717570), *Computational Methods for Inverse Problems*; [Stuart 2010](https://doi.org/10.1017/s0962492910000061), *Inverse problems: A Bayesian perspective*


