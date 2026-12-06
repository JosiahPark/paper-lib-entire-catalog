# Conformal

Area `PaperLib.Statistics.Conformal` of DeepMind's PaperLib: 14 modules, 356 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Adaptive` | 58 | Online Adaptive Conformal Inference (ACI and DtACI) |
| `Asymptotic` | 5 | Asymptotic Conformal Coverage and Tie-Sharpness Counterexamples |
| `Basic` | 33 | Conformal Prediction: Plausibility Contours and Finite-Sample Validity |
| `ConditionalExchangeability` | 8 | Conditional Exchangeability and Disjoint Index Splitting |
| `FiniteSample/SplitWeightedMondrian` | 16 | Finite-Sample Split, Full, Weighted, and Mondrian Conformal Prediction |
| `Localized` | 14 | Localized Conformal Prediction: Weighted Plausibility and Gaussian Kernel Weights |
| `PinballLoss` | 13 | Quantile Pinball Loss and Quadratic Excess Lower Bounds |
| `Portmanteau` | 33 | Strict Conformal Plausibility, Product Weak Convergence, and Rank Portmanteau |
| `RiskControl` | 49 | Conformal Risk Control and Split Conformal Prediction |
| `SimultaneousBand` | 19 | Simultaneous Split Conformal Prediction Bands |
| `Split` | 32 | Split Conformal Prediction |
| `SplitConformal` | 8 | Split Conformal Prediction: Marginal and Conditional Coverage |
| `SplitFullJackknifePlus/SplitJackknifeWeighted` | 38 | Jackknife+ and Covariate-Shifted Weighted Conformal Coverage |
| `WeightedPValue` | 30 | Weighted and Clipped Conformal p-Values |

### Online Adaptive Conformal Inference (ACI and DtACI)

`PaperLib.Statistics.Conformal.Adaptive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/Adaptive.lean) · 58 public theorems · 15 definitions · 1,290 lines

Flags: 1 formalization caveat

Distribution-free online conformal calibration on sequential and nonstationary data streams via **Adaptive Conformal Inference (`ACI`)** and **Dynamically-Tuned Adaptive Conformal Inference (`DtACI`)**, built on `PaperLib.Statistics.Conformal.PinballLoss`, `PaperLib.Probability.Martingale.VanRyzin`, and `PaperLib.Probability.Independence.CesaroStrongLaw.Summation`:

1. **Adaptive Conformal Inference (`ACI`)**: miscoverage indicators `ProbabilityTheory.aciErr`, level recursion `ProbabilityTheory.aciLevel`, invariant interval `[-γ, 1 + γ]` (`ProbabilityTheory.aciLevel_mem_Icc`), finite-horizon error bound (`ProbabilityTheory.abs_mean_aciErr_sub_le`), and Cesàro convergence (`ProbabilityTheory.tendsto_mean_aciErr`).
2. **Dynamically-Tuned Adaptive Conformal Inference (`DtACI`)**: effective miscoverage threshold `ProbabilityTheory.dtaciPinnedBeta`, subgradient inequality `ProbabilityTheory.pinballLoss_sub_le_aciErr`, exponential-weights + fixed-share mixing updates (`ProbabilityTheory.dtaciWeight`, `ProbabilityTheory.dtaciProb`), finite-horizon expected coverage bound (`ProbabilityTheory.dtaci_expectedErr_bound`), almost-sure empirical convergence (`ProbabilityTheory.ae_tendsto_mean_dtaciSampleErr`), fixed-share + OGD dynamic regret bounds (`ProbabilityTheory.dtaci_fixedShare_regret_le`, `ProbabilityTheory.aci_ogd_dynamic_regret_le`, `ProbabilityTheory.dtaci_dynamic_regret_le`), fixed-point learning rate existence (`ProbabilityTheory.exists_dtaci_optimal_eta`), and convergence/sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.aciErr`, `ProbabilityTheory.aciStep`, `ProbabilityTheory.aciLevel`, `ProbabilityTheory.aciLevel_mem_Icc`, `ProbabilityTheory.abs_mean_aciErr_sub_le`, `ProbabilityTheory.tendsto_mean_aciErr`.
- `ProbabilityTheory.dtaciPinnedBeta`, `ProbabilityTheory.pinballLoss_sub_le_aciErr`, `ProbabilityTheory.dtaciExpertLevel`, `ProbabilityTheory.dtaciSampleErr`, `ProbabilityTheory.dtaciWeight`, `ProbabilityTheory.dtaciTildeWeight`, `ProbabilityTheory.dtaciProb`, `ProbabilityTheory.dtaciTildeProb`, `ProbabilityTheory.dtaciExpectedErr`, `ProbabilityTheory.dtaciExpectedLoss`, `ProbabilityTheory.dtaciExpectedLossSq`, `ProbabilityTheory.dtaciTildeAlpha`, `ProbabilityTheory.dtaciRemainder`, `ProbabilityTheory.dtaciProb_ge_sigma_div`, `ProbabilityTheory.dtaci_expectedErr_bound`, `ProbabilityTheory.tendsto_mean_dtaciExpectedErr`, `ProbabilityTheory.ae_tendsto_mean_dtaciSampleErr`.
- `ProbabilityTheory.dtaci_fixedShare_regret_le`, `ProbabilityTheory.aci_ogd_dynamic_regret_le`, `ProbabilityTheory.dtaciProb_ge_inv_two_mul`, `ProbabilityTheory.exists_dtaci_optimal_eta`, `ProbabilityTheory.dtaci_dynamic_regret_le`.
- `ProbabilityTheory.exists_aci_convergence_witness`, `ProbabilityTheory.exists_dtaci_witness`, `ProbabilityTheory.exists_unbounded_aci_counterexample`.

**Sources**: [Gibbs & Candès 2021](https://doi.org/10.48550/arxiv.2106.00170), *Adaptive Conformal Inference Under Distribution Shift*; [Gibbs & Candès 2022](https://doi.org/10.48550/arxiv.2208.08401), *Conformal Inference for Online Prediction with Arbitrary Distribution Shifts*; [Herbster & Warmuth 1998](https://doi.org/10.1023/a:1007424614876), *Tracking the best expert*; [Cesa-Bianchi & Lugosi 2006](https://doi.org/10.1017/cbo9780511546921), *Prediction, Learning, and Games*


### Asymptotic Conformal Coverage and Tie-Sharpness Counterexamples

`PaperLib.Statistics.Conformal.Asymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/Asymptotic.lean) · 5 public theorems · 1 definitions · 848 lines

This module proves the asymptotic conformal coverage theorem under tie-free exchangeable weak limits (`PaperLib.ProbabilityTheory.tendsto_conformalRegion_coverage_of_tendstoInDistribution`), its strict-region and independent-array corollaries, double-asymptotic nominal calibration as `n → ∞`, and a deterministic tied-limit sharpness counterexample on top of `PaperLib.Statistics.Conformal.Portmanteau`.

**Main declarations**

- `PaperLib.ProbabilityTheory.tendsto_conformalRegion_coverage_of_tendstoInDistribution`, `PaperLib.ProbabilityTheory.tendsto_strictConformalRegion_coverage_of_tendstoInDistribution`, `PaperLib.ProbabilityTheory.tendsto_conformalRegion_coverage_of_iIndepFun`, `PaperLib.ProbabilityTheory.tendsto_conformalCalibration_atTop`.
- `PaperLib.ProbabilityTheory.exists_deterministic_tied_limit_conformal_counterexample`.

**Sources**: [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Barber, Candès, Ramdas & Tibshirani 2023](https://doi.org/10.1214/23-aos2276), *Conformal prediction beyond exchangeability*


### Conformal Prediction: Plausibility Contours and Finite-Sample Validity

`PaperLib.Statistics.Conformal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/Basic.lean) · 33 public theorems · 8 definitions · 1,094 lines

This module develops finite-sample distribution-free conformal prediction on top of `Mathlib` and `PaperLib.Probability.Exchangeability.Randomization`. All results are proved under standard Lean axioms:

1. **Leave-One-Out Bags, Nonconformity Scores, Plausibility Contours, and Conformal Regions**: computable `PaperLib.Statistics.Conformal.leaveOneOutBag` with permutation equivariance (`PaperLib.Statistics.Conformal.leaveOneOutBag_comp_perm`), `Multiset.erase` equivalence (`PaperLib.Statistics.Conformal.leaveOneOutBag_eq_erase`), and calibration-bag evaluation at `Fin.last n`; computable `PaperLib.Statistics.Conformal.conformalScore` with permutation equivariance (`PaperLib.Statistics.Conformal.conformalScore_comp_perm`); `PaperLib.Statistics.Conformal.conformalPlausibility` with nonnegativity, unit upper bound, strict positivity, and monotone/strictly-increasing score-transformation properties (`PaperLib.Statistics.Conformal.conformalPlausibility_comp_strictMono`); and `PaperLib.Statistics.Conformal.conformalRegion`.
2. **Combinatorial Tail-Count Bounds and Finite-Sample Conformal Validity**: the deterministic tie-safe rank-counting inequality `PaperLib.Statistics.Conformal.card_filter_count_ge_lt_le`, exact tie-free rank counting `PaperLib.Statistics.Conformal.card_filter_count_ge_lt_eq_of_injective`, measurability and exchangeability preservation of leave-one-out conformal scores (`PaperLib.Statistics.Conformal.aemeasurable_conformalScore` and `PaperLib.ProbabilityTheory.IsExchangeable.conformalScore`), preimage and probability identification between conformal regions and tail counts (`PaperLib.Statistics.Conformal.conformalRegion_preimage_eq` and `PaperLib.Statistics.Conformal.measureReal_conformalRegion_eq_tailCount`), finite-sample coverage lower bounds for `0 ≤ αLevel` (`PaperLib.ProbabilityTheory.IsExchangeable.measureReal_tailCount_ge` and `PaperLib.Statistics.Conformal.conformalRegion_coverage_ge`), exact tie-free coverage identity on `Set.Icc 0 1` (`PaperLib.ProbabilityTheory.IsExchangeable.measureReal_tailCount_eq_of_ae_ne` and `PaperLib.Statistics.Conformal.conformalRegion_coverage_eq_of_ae_pairwise_ne`), tie-free upper coverage bounds for `αLevel ≤ 1 + 1 / (n + 1)` (`PaperLib.ProbabilityTheory.IsExchangeable.measureReal_tailCount_le_of_ae_ne` and `PaperLib.Statistics.Conformal.conformalRegion_coverage_le_of_ae_pairwise_ne`), and strict positivity of excess coverage (`PaperLib.Statistics.Conformal.lt_conformalUpperCoverage`) with asymptotic convergence from above (`PaperLib.Statistics.Conformal.tendsto_conformalUpperCoverage_atTop`).

**Main definitions**

- `PaperLib.Statistics.Conformal.leaveOneOutBag`
- `PaperLib.Statistics.Conformal.conformalScore`
- `PaperLib.Statistics.Conformal.conformalPlausibility`
- `PaperLib.Statistics.Conformal.conformalRegion`
- `PaperLib.Statistics.Conformal.conformalUpperCoverage`

**Main results**

- `PaperLib.Statistics.Conformal.leaveOneOutBag_comp_perm`, `PaperLib.Statistics.Conformal.leaveOneOutBag_snoc_last`, `PaperLib.Statistics.Conformal.conformalScore_comp_perm`.
- `PaperLib.Statistics.Conformal.conformalPlausibility_nonneg`, `PaperLib.Statistics.Conformal.conformalPlausibility_le_one`, `PaperLib.Statistics.Conformal.inv_natCast_succ_le_conformalPlausibility`, `PaperLib.Statistics.Conformal.conformalPlausibility_pos`, `PaperLib.Statistics.Conformal.mem_conformalRegion_iff`, `PaperLib.Statistics.Conformal.conformalPlausibility_comp_strictMono`, `PaperLib.Statistics.Conformal.conformalRegion_comp_strictMono`, `PaperLib.Statistics.Conformal.conformalPlausibility_comp_mono`, `PaperLib.Statistics.Conformal.conformalRegion_comp_mono`.
- `PaperLib.Statistics.Conformal.card_filter_count_ge_lt_le`, `PaperLib.Statistics.Conformal.card_filter_count_ge_lt_eq_of_injective`, `PaperLib.Statistics.Conformal.aemeasurable_conformalScore`, `PaperLib.Statistics.Conformal.conformalRegion_preimage_eq`.
- `PaperLib.ProbabilityTheory.IsExchangeable.measureReal_tailCount_ge`, `PaperLib.ProbabilityTheory.IsExchangeable.conformalScore`, `PaperLib.ProbabilityTheory.IsExchangeable.measureReal_tailCount_eq_of_ae_ne`, `PaperLib.ProbabilityTheory.IsExchangeable.measureReal_tailCount_le_of_ae_ne`.
- `PaperLib.Statistics.Conformal.measureReal_conformalRegion_eq_tailCount`, `PaperLib.Statistics.Conformal.conformalRegion_coverage_ge`, `PaperLib.Statistics.Conformal.conformalRegion_coverage_eq_of_ae_pairwise_ne`, `PaperLib.Statistics.Conformal.conformalRegion_coverage_le_of_ae_pairwise_ne`, `PaperLib.Statistics.Conformal.lt_conformalUpperCoverage`, `PaperLib.Statistics.Conformal.tendsto_conformalUpperCoverage_atTop`, `PaperLib.Statistics.Conformal.tendsto_conformalUpperCoverage_atTop_nhds`.

**Sources**: [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [Shafer & Vovk 2007](https://doi.org/10.48550/arxiv.0706.3188), *A tutorial on conformal prediction*; [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*


### Conditional Exchangeability and Disjoint Index Splitting

`PaperLib.Statistics.Conformal.ConditionalExchangeability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/ConditionalExchangeability.lean) · 8 public theorems · 2 definitions · 321 lines

Foundations for conditional exchangeability of random families indexed by arbitrary or finite index sets:

1. **Finite-tuple equivalence (`PaperLib.ProbabilityTheory.exchangeableFamily_fin_iff_perm`, `PaperLib.ProbabilityTheory.ExchangeableAt.exchangeableFamily_fin`)**: equates `TauCeti.Probability.ExchangeableFamily` on `Fin m` with permutation invariance of the joint law under `Equiv.Perm (Fin m)`, and lifts `TauCeti.Probability.ExchangeableAt μ X m` to `ExchangeableFamily` on `Fin m`.
2. **Conditional exchangeability (`PaperLib.ProbabilityTheory.ConditionallyExchangeableFamily`)**: joint permutation invariance `(fun ω i ↦ X (σ i) ω, Θ ω) =ᵈ (fun ω i ↦ X i ω, Θ ω)` on arbitrary index types, avoiding standard Borel or regular conditional probability assumptions.
3. **Closure properties**: unconditional exchangeability (`exchangeableFamily`), reindexing along injective embeddings (`comp_embed`), coordinatewise jointly measurable transformations (`comp_measurable`), independence from the conditioning variable (`of_indepFun`), and disjoint subset conditioning of finite exchangeable families (`split_disjoint`).

**Main declarations**

- `PaperLib.ProbabilityTheory.exchangeableFamily_fin_iff_perm`
- `PaperLib.ProbabilityTheory.ExchangeableAt.exchangeableFamily_fin`
- `PaperLib.ProbabilityTheory.ConditionallyExchangeableFamily`
- `PaperLib.ProbabilityTheory.conditionallyExchangeableFamily_iff`
- `PaperLib.ProbabilityTheory.ConditionallyExchangeableFamily.exchangeableFamily`
- `PaperLib.ProbabilityTheory.ConditionallyExchangeableFamily.comp_embed`
- `PaperLib.ProbabilityTheory.ConditionallyExchangeableFamily.comp_measurable`
- `PaperLib.ProbabilityTheory.ConditionallyExchangeableFamily.of_indepFun`
- `PaperLib.ProbabilityTheory.ConditionallyExchangeableFamily.split_disjoint`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*; [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [Angelopoulos & Bates 2023](https://doi.org/10.1561/2200000101), *Conformal Prediction: A Gentle Introduction*


### Finite-Sample Split, Full, Weighted, and Mondrian Conformal Prediction

`PaperLib.Statistics.Conformal.FiniteSample.SplitWeightedMondrian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/FiniteSample/SplitWeightedMondrian.lean) · 16 public theorems · 3 definitions · 1,189 lines

Unified finite-sample distribution-free predictive inference under standard Lean axioms, extending `PaperLib.Statistics.Conformal.Basic`, `PaperLib.Statistics.Conformal.Split`, `PaperLib.Statistics.Nonparametric.ConformalPrediction`, and `PaperLib.Statistics.Nonparametric.MondrianConformal`:

1. **Exact Inflated-Quantile Rank Lemma and Quantile Bridge**: deterministic lower and tie-free rank-count bounds for `⌈(1 - α)(n + 1)⌉` leave-one-out comparisons and exact identification between uniform weighted conformal quantiles and order-statistic `conformalQuantile`.
2. **Tie-Free Sandwiches, Randomized Tie-Breaking, and Full Conformal**: two-sided finite-sample coverage sandwiches in `[1 - α, 1 - α + 1 / (n + 1)]` for both split and full conformal prediction, plus lexicographic tie-breaking prediction sets `lexTieBreakSplitConformalSet` attaining the `[1 - α, 1 - α + 1 / (n + 1)]` sandwich under arbitrary score ties (including product-space uniform `[0, 1]` tie-breakers).
3. **Non-Exchangeable Weighted Conformal Gaps**: specialization of the Barber--Candès--Ramdas--Tibshirani total-variation gap to unnormalized calibration weights in `[0, 1]` for both score thresholds and feature-label prediction sets.
4. **Mondrian Group-Conditional Aggregation and Upper Bounds**: finite-group marginal aggregation via the law of total probability and tie-free group-conditional coverage upper bounds at both fixed group sizes and integrated over random group counts.

**Main definitions**

- `PaperLib.Statistics.Conformal.FiniteSample.lexTieBreakSplitConformalSet`

**Main results**

- All results below lie in `namespace PaperLib.Statistics.Conformal.FiniteSample`:
- `inflatedQuantileRank_lower`, `inflatedQuantileRank_tieFree_eq`, `weightedConformalQuantile_uniform_eq_conformalQuantile`
- `lexTieBreakSplitConformalSet_def`, `mem_lexTieBreakSplitConformalSet_iff`, `lexTieBreakSplitConformalSet_subset_splitConformalSet`
- `splitConformal_tieFree_coverage_sandwich`, `randomizedTieBreak_conformal_coverage_lower`, `randomizedTieBreak_conformal_coverage_sandwich`, `randomizedTieBreak_prod_unitCube_coverage_sandwich`, `fullConformal_tieFree_coverage_sandwich`
- `weightedConformal_nonexchangeable_gap_of_weights`, `weightedConformal_predictionSet_nonexchangeable_gap`
- `mondrianConformal_marginal_coverage_of_fintype`, `mondrianConformal_groupConditional_card_tieFree_upper`, `mondrianConformal_groupConditional_tieFree_upper`

**Sources**: [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*; [Tibshirani, Barber, Candès & Ramdas 2019](https://doi.org/10.48550/arxiv.1904.06019), *Conformal Prediction Under Covariate Shift*; [Barber, Candès, Ramdas & Tibshirani 2023](https://doi.org/10.1214/23-aos2276), *Conformal prediction beyond exchangeability*; [Vovk 2013](https://doi.org/10.1007/s10994-013-5355-6), *Conditional validity of inductive conformal predictors*; [Angelopoulos & Bates 2023](https://doi.org/10.1561/2200000101), *Conformal Prediction: A Gentle Introduction*


### Localized Conformal Prediction: Weighted Plausibility and Gaussian Kernel Weights

`PaperLib.Statistics.Conformal.Localized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/Localized.lean) · 14 public theorems · 2 definitions · 382 lines

Flags: 2 formalization caveats

This module develops weighted leave-one-out conformal plausibility contours and normalized Gaussian-kernel localization weights on top of `PaperLib.Statistics.Conformal.Basic`. All results are proved unconditionally under standard Lean axioms:

1. **Weighted conformal plausibility contours (`weightedConformalPlausibility`)**: normalized weighted upper-tail rank plausibility with totalized inversion (`0⁻¹ = 0`) when the weight sum vanishes, together with nonnegativity, unit upper bound, strict positivity under positive test weight, specialization to unweighted `conformalPlausibility` under unit weights, and invariance under strictly increasing score transformations.
2. **Normalized Gaussian-kernel localization weights (`gaussianKernelWeight`)**: exponentially decaying distance weights on `Fin (n + 1)` (totalized to uniform weights `((n + 1 : ℕ) : ℝ)⁻¹` at bandwidth `η = 0`), with strict positivity, unit upper bound, simplex normalization (`sum_gaussianKernelWeight_eq_one`), pairwise and single-coordinate distance antitonicity, and large-bandwidth convergence (`η → atTop`) to uniform weights and unweighted conformal plausibility.

**Main definitions**

- `PaperLib.Statistics.Conformal.weightedConformalPlausibility`: weighted leave-one-out conformal plausibility contour.
- `PaperLib.Statistics.Conformal.gaussianKernelWeight`: normalized Gaussian-kernel localization weight vector on `Fin (n + 1)`.

**Main results**

- `PaperLib.Statistics.Conformal.weightedConformalPlausibility_def`, `PaperLib.Statistics.Conformal.weightedConformalPlausibility_nonneg`, `PaperLib.Statistics.Conformal.weightedConformalPlausibility_le_one`, `PaperLib.Statistics.Conformal.weightedConformalPlausibility_pos`, `PaperLib.Statistics.Conformal.weightedConformalPlausibility_one`, `PaperLib.Statistics.Conformal.weightedConformalPlausibility_comp_strictMono`.
- `PaperLib.Statistics.Conformal.gaussianKernelWeight_def`, `PaperLib.Statistics.Conformal.gaussianKernelWeight_pos`, `PaperLib.Statistics.Conformal.gaussianKernelWeight_le_one`, `PaperLib.Statistics.Conformal.sum_gaussianKernelWeight_eq_one`, `PaperLib.Statistics.Conformal.gaussianKernelWeight_antitone_dist`, `PaperLib.Statistics.Conformal.gaussianKernelWeight_antitone_update`.
- `PaperLib.Statistics.Conformal.tendsto_gaussianKernelWeight_atTop`, `PaperLib.Statistics.Conformal.tendsto_weightedConformalPlausibility_gaussianKernelWeight_atTop`.

**Sources**: [Barber, Candès, Ramdas & Tibshirani 2023](https://doi.org/10.1214/23-aos2276), *Conformal prediction beyond exchangeability*; [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*


### Quantile Pinball Loss and Quadratic Excess Lower Bounds

`PaperLib.Statistics.Conformal.PinballLoss` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/PinballLoss.lean) · 13 public theorems · 1 definitions · 421 lines

This module develops the real-valued quantile **pinball loss** `ProbabilityTheory.pinballLoss` and its regularity, subgradient, and expectation-excess lower bounds on probability spaces:

1. **Pointwise algebra, convexity, Lipschitz regularity, and subgradients**: `ProbabilityTheory.pinballLoss`, `ProbabilityTheory.pinballLoss_eq_ite`, `ProbabilityTheory.pinballLoss_nonneg`, `ProbabilityTheory.pinballLoss_convexOn`, `ProbabilityTheory.abs_pinballLoss_sub_le`, and `ProbabilityTheory.pinballLoss_sub_le_subgrad`.
2. **Expectation excess identity and density lower bounds**: `ProbabilityTheory.integral_pinballLoss_sub_eq` expresses the expected pinball excess relative to an `α`-quantile `αStar` as an integral over `Set.Ico αStar τ` or `Set.Ico τ αStar`; `ProbabilityTheory.integral_pinballLoss_sub_ge_of_density` (and `_Iic`, `_withDensity`) derives the sharp quadratic lower bound `(p_min / 2) * (τ - αStar)^2` for `τ ∈ [0, 1]`; and `ProbabilityTheory.integral_pinballLoss_sub_ge_of_density_Icc` (and `_withDensity_Icc`) extends the quadratic lower bound to `τ ∈ [-g, 1 + g]` with an explicit positive constant.

**Main declarations**

- `ProbabilityTheory.pinballLoss`, `ProbabilityTheory.pinballLoss_def`, `ProbabilityTheory.pinballLoss_apply`, `ProbabilityTheory.pinballLoss_eq_ite`, `ProbabilityTheory.pinballLoss_self`, `ProbabilityTheory.pinballLoss_nonneg`, `ProbabilityTheory.pinballLoss_convexOn`, `ProbabilityTheory.abs_pinballLoss_sub_le`, `ProbabilityTheory.pinballLoss_sub_le_subgrad`.
- `ProbabilityTheory.integral_pinballLoss_sub_eq`, `ProbabilityTheory.integral_pinballLoss_sub_ge_of_density`, `ProbabilityTheory.integral_pinballLoss_sub_ge_of_density_Iic`, `ProbabilityTheory.integral_pinballLoss_sub_ge_of_density_Icc`, `ProbabilityTheory.integral_pinballLoss_sub_ge_of_withDensity`, `ProbabilityTheory.integral_pinballLoss_sub_ge_of_withDensity_Icc`.

**Sources**: [Koenker & Bassett 1978](https://doi.org/10.2307/1913643), *Regression Quantiles*; [Koenker 2005](https://doi.org/10.1017/cbo9780511754098), *Quantile Regression*; [Steinwart & Christmann 2011](https://doi.org/10.3150/10-bej267), *Estimating conditional quantiles with the help of the pinball loss*


### Strict Conformal Plausibility, Product Weak Convergence, and Rank Portmanteau

`PaperLib.Statistics.Conformal.Portmanteau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/Portmanteau.lean) · 33 public theorems · 4 definitions · 821 lines

This module develops strict conformal plausibility contours, independent product weak convergence along filters, and the exact topological frontier and Portmanteau convergence of rank tail-count acceptance sets on `Fin m → ℝ`:

1. **Strict conformal plausibility contours (`PaperLib.ProbabilityTheory.strictConformalPlausibility`, `PaperLib.ProbabilityTheory.strictConformalRegion`)**: strict upper tail-count p-values, unit upper bounds, domination by tie-inclusive `conformalPlausibility`, strictly increasing score invariance, and membership equivalence with `rankTailGtSet`.
2. **Product weak convergence for independent random vectors**: binary and finite-product weak convergence (`PaperLib.MeasureTheory.TendstoInDistribution.prodMk_of_indepFun`, `PaperLib.MeasureTheory.TendstoInDistribution.pi_of_iIndepFun`) via `ProbabilityMeasure.continuous_prod` and `ProbabilityMeasure.continuous_pi`.
3. **Topological frontier of rank tail-count sets and Portmanteau convergence**: openness of `PaperLib.ProbabilityTheory.rankTailGtSet`, closedness of `PaperLib.ProbabilityTheory.rankTailGeSet`, exact interior (`PaperLib.ProbabilityTheory.interior_rankTailGeSet_eq`), exact closure (`PaperLib.ProbabilityTheory.closure_rankTailGtSet_eq`), tie-hyperplane inclusion of frontiers (`PaperLib.ProbabilityTheory.frontier_rankTailGeSet_subset`, `PaperLib.ProbabilityTheory.frontier_rankTailGtSet_subset`), and Portmanteau convergence under tie-free weak limits (`PaperLib.ProbabilityTheory.tendsto_measureReal_rankTailGeSet`, `PaperLib.ProbabilityTheory.tendsto_measureReal_rankTailGtSet`).

**Main declarations**

- `PaperLib.ProbabilityTheory.strictConformalPlausibility`, `PaperLib.ProbabilityTheory.strictConformalRegion`, `PaperLib.ProbabilityTheory.mem_strictConformalRegion_iff`, `PaperLib.ProbabilityTheory.strictConformalRegion_subset_conformalRegion`.
- `PaperLib.MeasureTheory.TendstoInDistribution.prodMk_of_indepFun`, `PaperLib.MeasureTheory.TendstoInDistribution.prodMk_of_indepFun_prod`, `PaperLib.MeasureTheory.TendstoInDistribution.pi_of_iIndepFun`, `PaperLib.MeasureTheory.TendstoInDistribution.pi_of_iIndepFun_pi`.
- `PaperLib.ProbabilityTheory.rankTailGeSet`, `PaperLib.ProbabilityTheory.rankTailGtSet`, `PaperLib.ProbabilityTheory.isOpen_rankTailGtSet`, `PaperLib.ProbabilityTheory.isClosed_rankTailGeSet`, `PaperLib.ProbabilityTheory.interior_rankTailGeSet_eq`, `PaperLib.ProbabilityTheory.closure_rankTailGtSet_eq`, `PaperLib.ProbabilityTheory.frontier_rankTailGeSet_subset`, `PaperLib.ProbabilityTheory.frontier_rankTailGtSet_subset`, `PaperLib.ProbabilityTheory.tendsto_measureReal_rankTailGeSet`, `PaperLib.ProbabilityTheory.tendsto_measureReal_rankTailGtSet`, `PaperLib.ProbabilityTheory.measureReal_rankTailGeSet_eq_rankTailGtSet`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*


### Conformal Risk Control and Split Conformal Prediction

`PaperLib.Statistics.Conformal.RiskControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/RiskControl.lean) · 49 public theorems · 10 definitions · 1,043 lines

Flags: 3 formalization caveats

Finite-sample risk control guarantees for monotone non-increasing bounded losses under exchangeability (Angelopoulos--Bates--Fisch--Lei--Schuster, 2024, Theorem 1) together with the split conformal prediction specialization for miscoverage losses and its exact order-statistic quantile characterization via `TauCeti.orderStatistic`.

**Main declarations**

- **Empirical risk and CRC threshold**:
- `PaperLib.Statistics.ConformalRiskControl.empiricalRisk`: empirical calibration risk `\hat{R}_n(\rho) = (1 / n) ∑_{i : Fin n} L i \rho`.
- `PaperLib.Statistics.ConformalRiskControl.crcRiskUpper`: finite-sample CRC upper bound `((n : ℝ) / (n + 1)) * empiricalRisk L ρ + β / (n + 1)`.
- `PaperLib.Statistics.ConformalRiskControl.crcThreshold`: calibrated threshold `\hat{\rho} = \inf \{ \rho \in I \mid (n/(n+1)) \hat{R}_n(\rho) + \beta/(n+1) \le \alpha \}` over a threshold domain `I ⊆ ℝ`.
- `PaperLib.Statistics.ConformalRiskControl.crcRiskUpper_crcThreshold_le`: right-continuity attainment of the CRC criterion at `\hat{\rho}`.
- **Finite-sample Conformal Risk Control**:
- `PaperLib.Statistics.ConformalRiskControl.augmentedEmpiricalRisk`, `PaperLib.Statistics.ConformalRiskControl.crcOracleThreshold`: permutation-invariant `(n + 1)`-sample empirical risk and oracle threshold `\tilde{\rho}`.
- `PaperLib.Statistics.ConformalRiskControl.crc_deterministic_bound`: core deterministic leave-one-out comparison lemma showing `L (Fin.last n) \hat{\rho} ≤ L (Fin.last n) \tilde{\rho}` and `augmentedEmpiricalRisk L \tilde{\rho} ≤ α`.
- `PaperLib.Statistics.ConformalRiskControl.integral_crc_le`: **Conformal Risk Control Theorem** (Angelopoulos et al. 2024, Theorem 1): for an exchangeable family of random observations `(Z_1, ..., Z_{n+1})` and antitone, right-continuous losses bounded above by `\beta` on `I`, `∫ ω, loss (Z ω (Fin.last n)) (\hat{\rho}(ω)) ∂μ ≤ \alpha`.
- **Split Conformal Prediction and Empirical Quantile Characterization**:
- `PaperLib.Statistics.ConformalRiskControl.miscoverageLoss`: binary miscoverage indicator `1_{s > \rho}` for a real nonconformity score `s`.
- `PaperLib.Statistics.ConformalRiskControl.splitConformalRank`, `PaperLib.Statistics.ConformalRiskControl.empiricalQuantileThreshold`: order-statistic empirical quantile threshold `TauCeti.orderStatistic ⟨⌈(n + 1)(1 - α)⌉₊ - 1, _⟩ s`.
- `PaperLib.Statistics.ConformalRiskControl.crcRiskUpper_miscoverageLoss_le_iff`, `PaperLib.Statistics.ConformalRiskControl.crcThreshold_miscoverageLoss_eq_empiricalQuantile`, `PaperLib.Statistics.ConformalRiskControl.augmentedEmpiricalRisk_miscoverageLoss_le_iff`: exact equivalence between the CRC feasibility criterion and the empirical quantile threshold.
- `PaperLib.Statistics.ConformalRiskControl.splitConformal_coverage_ge`, `PaperLib.Statistics.ConformalRiskControl.splitConformal_coverage_ge_nonneg`, `PaperLib.Statistics.ConformalRiskControl.splitConformal_coverage_ge_of_measurable`: finite-sample split conformal coverage guarantees `1 - α ≤ μ.real {ω | S ω (Fin.last n) ≤ \hat{\rho}(ω)}`.

**Sources**: [Angelopoulos, Bates, Fisch et al. 2022](https://doi.org/10.48550/arxiv.2208.02814), *Conformal Risk Control*; [Bates, Angelopoulos, Lei et al. 2021](https://doi.org/10.1145/3478535), *Distribution-free, Risk-controlling Prediction Sets*; [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*


### Simultaneous Split Conformal Prediction Bands

`PaperLib.Statistics.Conformal.SimultaneousBand` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/SimultaneousBand.lean) · 19 public theorems · 3 definitions · 371 lines

Flags: 1 formalization caveat

Coordinatewise conformal prediction bands, normalized supremum nonconformity scores, and finite-sample simultaneous coverage guarantees in `EReal`:

1. **Conformal prediction bands (`PaperLib.ProbabilityTheory.conformalBand`)**: symmetric closed intervals `[center - r * scale, center + r * scale]` when the conformal quantile is finite `(r : ℝ)` in `EReal`, returning `∅` at `⊥` and `Set.univ` at `⊤`, with monotonicity and interval equivalence for `0 < scale`.
2. **Normalized max-type nonconformity scores (`PaperLib.ProbabilityTheory.normalizedMaxScore`)**: `sup_{k ∈ κ} |u k - uHat k| / σ k` over a nonempty finite index type `κ`, with Borel measurability and the band-containment equivalence `(∀ k, u k ∈ conformalBand (uHat k) (σ k) q) ↔ ((normalizedMaxScore u uHat σ : ℝ) : EReal) ≤ q` whenever `∀ k, 0 < σ k`.
3. **Simultaneous band coverage (`split_conformal_simultaneous_band_coverage_measure`, `split_conformal_simultaneous_band_coverage_ae`, `split_conformal_simultaneous_band_coverage` in `PaperLib.ProbabilityTheory`)**: for a nonempty finite coordinate index type `κ`, jointly measurable point predictor `fHat : T → X → κ → ℝ`, and strictly positive local scale `σ : T → X → κ → ℝ`, calibrating the normalized supremum score yields coordinatewise bands covering all coordinates `k ∈ κ` simultaneously with probability at least `1 - α` both conditionally given `σ(Θ)` and unconditionally.
4. **Sharpness counterexample (`PaperLib.ProbabilityTheory.conformalBand_nonpos_scale_counterexample`)**: demonstrates failure of the band-containment equivalence when `σ k ≤ 0`.

**Main declarations**

- `PaperLib.ProbabilityTheory.conformalBand`, `PaperLib.ProbabilityTheory.conformalBand_def`, `PaperLib.ProbabilityTheory.conformalBand_bot`, `PaperLib.ProbabilityTheory.conformalBand_top`, `PaperLib.ProbabilityTheory.conformalBand_coe`, `PaperLib.ProbabilityTheory.mem_conformalBand_iff`, `PaperLib.ProbabilityTheory.abs_sub_div_le_iff_mem_conformalBand`, `PaperLib.ProbabilityTheory.conformalBand_mono`.
- `PaperLib.ProbabilityTheory.normalizedMaxScore`, `PaperLib.ProbabilityTheory.normalizedMaxScore_def`, `PaperLib.ProbabilityTheory.normalizedMaxScore_nonneg`, `PaperLib.ProbabilityTheory.le_normalizedMaxScore`, `PaperLib.ProbabilityTheory.normalizedMaxScore_le_iff`, `PaperLib.ProbabilityTheory.le_normalizedMaxScore_iff`, `PaperLib.ProbabilityTheory.Measurable.normalizedMaxScore`, `PaperLib.ProbabilityTheory.measurable_normalizedMaxScore`, `PaperLib.ProbabilityTheory.forall_mem_conformalBand_iff_normalizedMaxScore_le`.
- `PaperLib.ProbabilityTheory.split_conformal_simultaneous_band_coverage_measure`, `PaperLib.ProbabilityTheory.split_conformal_simultaneous_band_coverage_ae`, `PaperLib.ProbabilityTheory.split_conformal_simultaneous_band_coverage`.
- `PaperLib.ProbabilityTheory.conformalBand_nonpos_scale_counterexample`.

**Sources**: [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*; [Angelopoulos & Bates 2023](https://doi.org/10.1561/2200000101), *Conformal Prediction: A Gentle Introduction*; [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*


### Split Conformal Prediction

`PaperLib.Statistics.Conformal.Split` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/Split.lean) · 32 public theorems · 3 definitions · 963 lines

Flags: 1 formalization caveat

Finite-sample distribution-free predictive inference via split conformal prediction. Given calibration scores `s : Fin n → ℝ` and a miscoverage level `α : ℝ`, the **conformal quantile** `ProbabilityTheory.conformalQuantile α s` selects the `⌈(1 - α)(n + 1)⌉`-th smallest calibration score in `EReal` (returning `⊥` when `1 ≤ α` and `⊤` when `α < 1 / (n + 1)`). When `1 / (n + 1) < α < 1` and `n ≠ 0`, this matches the empirical quantile of `TauCeti.Probability.empiricalMeasureOfFintype s` at level `(1 - α)(1 + 1 / n)`.

**Main declarations**

- `ProbabilityTheory.conformalQuantile`, `ProbabilityTheory.conformalQuantile_def`
- `ProbabilityTheory.conformalQuantile_of_one_le`, `ProbabilityTheory.conformalQuantile_of_lt_inv_succ`, `ProbabilityTheory.conformalQuantile_zero`, `ProbabilityTheory.conformalQuantile_eq_coe_of_mem_Ico`, `ProbabilityTheory.conformalQuantile_antitone_left`, `ProbabilityTheory.conformalQuantile_comp_perm`, `ProbabilityTheory.conformalQuantile_nonneg_of_forall_nonneg`, `ProbabilityTheory.conformalQuantile_max_zero_eq_max_zero`, `ProbabilityTheory.measurable_conformalQuantile`, `ProbabilityTheory.conformalQuantile_eq_quantile_empiricalMeasureOfFintype`
- `ProbabilityTheory.conformalQuantileFun`, `ProbabilityTheory.conformalQuantileFun_def`, `ProbabilityTheory.conformalQuantileFun_apply`, `ProbabilityTheory.monotone_conformalQuantileFun`, `ProbabilityTheory.conformalQuantileFun_of_nonpos`, `ProbabilityTheory.conformalQuantileFun_of_one_lt`
- `ProbabilityTheory.splitConformalSet`, `ProbabilityTheory.splitConformalSet_def`, `ProbabilityTheory.mem_splitConformalSet_iff`, `ProbabilityTheory.splitConformalSet_antitone`, `ProbabilityTheory.splitConformalSet_of_lt_inv_succ`, `ProbabilityTheory.convex_splitConformalSet_of_quasiconvexOn`, `ProbabilityTheory.ordConnected_splitConformalSet_of_quasiconvexOn`
- `ProbabilityTheory.IsExchangeable.comp_post`, `ProbabilityTheory.measureReal_le_conformalQuantile_of_isExchangeable`, `ProbabilityTheory.measureReal_le_conformalQuantile_le_of_ae_injective`, `ProbabilityTheory.measureReal_mem_splitConformalSet_ge`, `ProbabilityTheory.measureReal_mem_splitConformalSet_le_of_ae_injective`, `ProbabilityTheory.measureReal_prod_mem_splitConformalSet_ge`, `ProbabilityTheory.measureReal_prod_mem_splitConformalSet_le_of_ae_injective`
- `ProbabilityTheory.exists_splitConformalSet_unitCube_witness`, `ProbabilityTheory.exists_splitConformalSet_ties_overcoverage_witness`

**Sources**: [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*; [Papadopoulos, Proedrou, Vovk & Gammerman 2002](https://doi.org/10.1007/3-540-36755-1_29), *Inductive confidence machines for regression*; [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [Angelopoulos & Bates 2023](https://doi.org/10.1561/2200000101), *Conformal Prediction: A Gentle Introduction*


### Split Conformal Prediction: Marginal and Conditional Coverage

`PaperLib.Statistics.Conformal.SplitConformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/SplitConformal.lean) · 8 public theorems · 0 definitions · 493 lines

Finite-sample distribution-free coverage theorems for split conformal prediction under `TauCeti.Probability.ExchangeableFamily` and `PaperLib.ProbabilityTheory.ConditionallyExchangeableFamily`, built on `ProbabilityTheory.conformalQuantile` and `ProbabilityTheory.splitConformalSet` from `PaperLib.Statistics.Conformal.Split`:

1. **Marginal split conformal coverage (`PaperLib.ProbabilityTheory.split_conformal_marginal_coverage`)**: under exchangeability of `((X_i, Y_i))_{i=0}^n` and joint measurability of the nonconformity score `S : X → Y → ℝ`, `splitConformalSet S (fun i ↦ Z i.castSucc) X_n α` covers `Y_n` with probability at least `1 - α` for every `α ≥ 0`.
2. **Conditional and integrated split conformal coverage (`PaperLib.ProbabilityTheory.split_conformal_conditional_coverage_measure`, `PaperLib.ProbabilityTheory.split_conformal_conditional_coverage_ae`, `PaperLib.ProbabilityTheory.split_conformal_integrated_coverage`)**: conditional on an arbitrary random element `Θ` under `ConditionallyExchangeableFamily μ Z Θ` (in particular, conditional on a proper training fold disjoint from the calibration fold even when samples are merely exchangeable rather than independent), both the `σ(Θ)`-conditional coverage and the marginalized coverage exceed `1 - α`.
3. **Sharpness counterexample (`PaperLib.ProbabilityTheory.splitConformal_unexchangeable_counterexample`)**: failure of marginal coverage when exchangeability fails.

**Main declarations**

- `PaperLib.ProbabilityTheory.measurableSet_mem_splitConformalSet`
- `PaperLib.ProbabilityTheory.split_conformal_marginal_coverage`
- `PaperLib.ProbabilityTheory.split_conformal_marginal_coverage_real`
- `PaperLib.ProbabilityTheory.split_conformal_marginal_coverage_of_exchangeableAt`
- `PaperLib.ProbabilityTheory.split_conformal_conditional_coverage_measure`
- `PaperLib.ProbabilityTheory.split_conformal_conditional_coverage_ae`
- `PaperLib.ProbabilityTheory.split_conformal_integrated_coverage`
- `PaperLib.ProbabilityTheory.splitConformal_unexchangeable_counterexample`

**Sources**: [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*; [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [Angelopoulos & Bates 2023](https://doi.org/10.1561/2200000101), *Conformal Prediction: A Gentle Introduction*; [Vovk 2013](https://doi.org/10.1007/s10994-013-5355-6), *Conditional validity of inductive conformal predictors*


### Jackknife+ and Covariate-Shifted Weighted Conformal Coverage

`PaperLib.Statistics.Conformal.SplitFullJackknifePlus.SplitJackknifeWeighted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/SplitFullJackknifePlus/SplitJackknifeWeighted.lean) · 38 public theorems · 11 definitions · 1,065 lines

Flags: 1 formalization caveat

Finite-sample distribution-free predictive inference built on `Mathlib` and `TauCeti.Probability.ExchangeableFamily` under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.leaveOneOutPredictor`, `PaperLib.ProbabilityTheory.leaveOneOutResidual`, `PaperLib.ProbabilityTheory.jackknifePlusSet`: leave-one-out predictors, residuals, and Jackknife+ prediction sets.
- `PaperLib.ProbabilityTheory.leaveTwoOutPredictor`, `PaperLib.ProbabilityTheory.leaveTwoOutResidual`, `PaperLib.ProbabilityTheory.jackknifePlusComparison`, `PaperLib.ProbabilityTheory.jackknifePlusStrangePoints`: leave-two-out tournament graph and strange-point set.
- `PaperLib.ProbabilityTheory.weightedConformalUpperPValue`, `PaperLib.ProbabilityTheory.weightedConformalPredictionSet`: upper-tail weighted conformal p-value (with `0`-denominator `= 1` guard) and covariate-shifted prediction set.

**Main results**

- `PaperLib.ProbabilityTheory.card_jackknifePlusStrangePoints_le_two_mul_sub_one`, `PaperLib.ProbabilityTheory.card_jackknifePlusStrangePoints_le`, `PaperLib.ProbabilityTheory.barberCandes_jackknifePlus_oneSubTwoAlpha`, `PaperLib.ProbabilityTheory.barberCandes_jackknifePlus_oneSubTwoAlpha_of_measurable_train`: Barber--Candès--Ramdas--Tibshirani (2021) leave-two-out tournament bound and finite-sample `1 - 2α` coverage theorem under `TauCeti.Probability.ExchangeableFamily`.
- `PaperLib.ProbabilityTheory.weighted_upperRank_superUniform_sum_le`, `PaperLib.ProbabilityTheory.isProbabilityMeasure_covariateShift`, `PaperLib.ProbabilityTheory.mem_weightedConformalPredictionSet_one_iff`, `PaperLib.ProbabilityTheory.tibshirani_weightedConformal_covariateShift`, `PaperLib.ProbabilityTheory.tibshirani_weightedConformal_productCovariateShift`: Tibshirani--Foygel Barber--Candès--Ramdas (2019) finite-sample coverage under likelihood-ratio covariate shift and unweighted split-conformal rank equivalence when `w ≡ 1`.

**Sources**: [Barber, Candès, Ramdas & Tibshirani 2021](https://doi.org/10.1214/20-aos1965), *Predictive inference with the jackknife+*; [Tibshirani, Barber, Candès & Ramdas 2019](https://doi.org/10.48550/arxiv.1904.06019), *Conformal Prediction Under Covariate Shift*; [Angelopoulos & Bates 2023](https://doi.org/10.1561/2200000101), *Conformal Prediction: A Gentle Introduction*


### Weighted and Clipped Conformal p-Values

`PaperLib.Statistics.Conformal.WeightedPValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Conformal/WeightedPValue.lean) · 30 public theorems · 3 definitions · 624 lines

Flags: 2 formalization caveats

This module develops weighted, unweighted, and null-clipped finite-sample conformal p-values on arbitrary preordered and linearly ordered score spaces, proves the deterministic weighted rank super-uniformity inequality underlying weighted conformal inference, and derives finite-sample distributional super-uniformity of unweighted conformal p-values under coordinate exchangeability.

**Main definitions**

- `ProbabilityTheory.weightedConformalPValue`: weighted conformal p-value comparing a test score against weighted calibration scores.
- `ProbabilityTheory.unweightedConformalPValue`: equal-weight specialization of `ProbabilityTheory.weightedConformalPValue`.
- `ProbabilityTheory.weightedClippedPValue`: null-clipped weighted conformal p-value restricting numerator counting to designated null calibration units.

**Main results**

- `ProbabilityTheory.weightedConformalPValue_nonneg`, `ProbabilityTheory.weightedConformalPValue_pos`, `ProbabilityTheory.weightedConformalPValue_le_one`, `ProbabilityTheory.weightedConformalPValue_antitone_sCal`, `ProbabilityTheory.weightedConformalPValue_mono_sTest`, `ProbabilityTheory.weightedConformalPValue_comp_perm`, `ProbabilityTheory.weightedConformalPValue_smul`: bounds, monotonicity, permutation invariance, and positive scale invariance of weighted conformal p-values (with parallel properties for unweighted and null-clipped p-values).
- `ProbabilityTheory.weightedConformalPValue_clipped_eq_weightedClippedPValue`: exact reduction of weighted conformal p-values with sufficiently shifted non-null scores to null-clipped p-values.
- `ProbabilityTheory.weighted_rank_superUniform_sum_le`, `ProbabilityTheory.unweighted_rank_superUniform_card_le`, `ProbabilityTheory.weightedConformalPValue_eq_full_rank`: deterministic finite-sample weighted and unweighted rank super-uniformity.
- `ProbabilityTheory.measurable_weightedConformalPValue`, `ProbabilityTheory.measurable_unweightedConformalPValue`, `ProbabilityTheory.measurable_weightedClippedPValue`, `ProbabilityTheory.measureReal_unweightedConformalPValue_le_mul_of_isExchangeable`, `ProbabilityTheory.measureReal_unweightedConformalPValue_le_of_isExchangeable`, `ProbabilityTheory.measureReal_inter_unweightedConformalPValue_le_of_isExchangeable_restrict`: measurability and finite-sample exchangeable super-uniformity (including restricted measures).
- `ProbabilityTheory.exists_unweightedConformalPValue_tight_witness`: non-degenerate tightness witness attaining exact equality at level `1 / 2`.

**Sources**: [Bates, Candès, Lei et al. 2023](https://doi.org/10.1214/22-aos2244), *Testing for outliers with conformal p-values*; [Jin & Candès 2022](https://doi.org/10.48550/arxiv.2210.01408), *Selection by Prediction with Conformal p-values*; [Tibshirani, Barber, Candès & Ramdas 2019](https://doi.org/10.48550/arxiv.1904.06019), *Conformal Prediction Under Covariate Shift*; [Shafer & Vovk 2007](https://doi.org/10.48550/arxiv.0706.3188), *A tutorial on conformal prediction*


