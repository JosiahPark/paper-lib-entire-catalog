# Self Normalized

Area `PaperLib.Probability.SelfNormalized` of DeepMind's PaperLib: 15 modules, 284 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoundedLargeDeviation` | 1 | Self-Normalized Moderate Deviations for Bounded-Support Increments (Large Deviations) |
| `BoundedMaximal` | 7 | Bounded-Increment Endpoint Maximal Bound |
| `BoundedSelfNorm` | 4 | Self-Normalized Bounded-Increment Maximal Bound |
| `BoundedSmallDeviation` | 5 | Self-Normalized Moderate Deviations for Bounded-Support Increments (Small Deviations) |
| `BoundedTail` | 11 | Exponentially Tilted Second-Moment Bounds and Bounded-Increment Completion |
| `BoundedTiltMoments` | 7 | Quadratic Exponential Tilt Moment Estimates for Bounded Increments |
| `CoarseMaximal` | 3 | Coarse Self-Normalized Maximal Bound |
| `ConfidenceEllipsoid` | 50 | Self-Normalized Confidence Ellipsoids for Regularized Linear Regression |
| `ConjugateTilt` | 11 | Gaussian Tail Perturbation, Exponential-Tail Comparison, and Sum-of-Squares Tails |
| `EllipticalPotential` | 15 | Elliptical Potential Lemma and Determinant–Trace Bounds |
| `LargeJump` | 3 | Large-Jump Maximal and Zero-Atom Bounds for Self-Normalized Sums |
| `ModerateDeviation` | 3 | Jing–Shao–Wang Self-Normalized Cramér-Type Moderate Deviations for Terminal i.i.d. Sums |
| `PredictableDesign` | 63 | Predictable-Design Self-Normalized Martingale Concentration |
| `RidgeEllipsoid` | 43 | Ridge Regression Design Matrices and Self-Normalized Confidence Ellipsoids |
| `TruncatedScale` | 58 | Truncated Moment Scale, Self-Normalized Partial-Sum Maxima, and Cauchy–Schwarz Deletion |

### Self-Normalized Moderate Deviations for Bounded-Support Increments (Large Deviations)

`PaperLib.Probability.SelfNormalized.BoundedLargeDeviation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/BoundedLargeDeviation.lean) · 1 public theorems · 0 definitions · 1,089 lines

This module proves the large-deviation regime (`6 ≤ x`) of the Jing–Shao–Wang (2003) / Shao–Zhou (2016) bounded-support self-normalized moderate deviation estimate on `(Fin n → ℝ, Measure.pi (fun _ ↦ μ))` via quadratic exponential tilting:

- `ProbabilityTheory.bounded_selfNorm_moderate_deviation_large_x`: for a probability measure `μ` supported on `[-(1 + x)⁻¹, (1 + x)⁻¹]` with nearly normalized moments controlled by `R ≤ exp (-32)`, `|(Measure.pi (fun _ : Fin n ↦ μ)).real {y | x * √(∑ y i ^ 2) ≤ ∑ y i} - gaussianQ x|` is at most `350000 * R * gaussianQ x`.

**Public declarations** (extracted from source; the module docstring lists none)

`bounded_selfNorm_moderate_deviation_large_x`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [Shao & Zhou 2016](https://doi.org/10.3150/15-bej719), *Cramér type moderate deviation theorems for self-normalized processes*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*


### Bounded-Increment Endpoint Maximal Bound

`PaperLib.Probability.SelfNormalized.BoundedMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/BoundedMaximal.lean) · 7 public theorems · 0 definitions · 953 lines

Fixed-threshold maximal probability inequality for i.i.d. bounded real random variables with controlled first three moments (`ProbabilityTheory.bounded_endpoint_max_bound`), proved via the completion inequality (`bounded_completion_bound`) and linear Cramér tilting combined with Berry–Esseen slab bounds.

**Main declarations**

- `ProbabilityTheory.exp_le_one_add_add_sq_div_two_of_nonpos`
- `ProbabilityTheory.abs_exp_sub_one_le_of_nonpos`
- `ProbabilityTheory.abs_integral_pow_three_le`
- `ProbabilityTheory.exp_neg_sq_div_two_div_le_gaussianQ`
- `ProbabilityTheory.gaussianQ_le_two_mul_exp_div`
- `ProbabilityTheory.gaussianQ_le_ratio_mul_gaussianQ`
- `ProbabilityTheory.bounded_endpoint_max_bound`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*; [de la Peña 1999](https://doi.org/10.1214/aop/1022677271), *A General Class of Exponential Inequalities for Martingales and Ratios*


### Self-Normalized Bounded-Increment Maximal Bound

`PaperLib.Probability.SelfNormalized.BoundedSelfNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/BoundedSelfNorm.lean) · 4 public theorems · 0 definitions · 970 lines

Proves `ProbabilityTheory.bounded_selfNorm_max_bound`, the self-normalized maximal bound for i.i.d. bounded real random variables with controlled first three moments, via quadratic exponential tilting and slicing of the random denominator `selfNormSqSum`.

**Main declarations**

- `ProbabilityTheory.infinitePi_map_fin`
- `ProbabilityTheory.walkPrefixMax_eq_finPartialSumMax`
- `ProbabilityTheory.measurable_finPartialSumMax`
- `ProbabilityTheory.bounded_selfNorm_max_bound`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*; [de la Peña 1999](https://doi.org/10.1214/aop/1022677271), *A General Class of Exponential Inequalities for Martingales and Ratios*


### Self-Normalized Moderate Deviations for Bounded-Support Increments (Small Deviations)

`PaperLib.Probability.SelfNormalized.BoundedSmallDeviation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/BoundedSmallDeviation.lean) · 5 public theorems · 0 definitions · 1,235 lines

This module provides Berry–Esseen utilities on transformed i.i.d. product spaces together with the small-deviation regime (`0 < x ≤ 6`) of the Jing–Shao–Wang bounded-support self-normalized moderate deviation estimate:

1. **Sample-size and $L^2$ sum-of-squares bounds**: `ProbabilityTheory.bounded_sampleSize_cube_bound`, `ProbabilityTheory.bounded_sqSum_L2_le`.
2. **Berry–Esseen utilities on transformed product spaces**: `ProbabilityTheory.pi_map_interval_prob_le`, `ProbabilityTheory.pi_map_cdf_sub_gaussian_le`.
3. **Small-deviation regime (`0 < x ≤ 6`)**: `ProbabilityTheory.bounded_selfNorm_moderate_deviation_small_x`, proved via the AM–GM linearization `T_n = S_n - (x / 2) * (V_n^2 - 1)` and half-sample Berry–Esseen gap control.

**Public declarations** (extracted from source; the module docstring lists none)

`bounded_sampleSize_cube_bound`, `pi_map_interval_prob_le`, `pi_map_cdf_sub_gaussian_le`, `bounded_sqSum_L2_le`, `bounded_selfNorm_moderate_deviation_small_x`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [Shao & Zhou 2016](https://doi.org/10.3150/15-bej719), *Cramér type moderate deviation theorems for self-normalized processes*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*


### Exponentially Tilted Second-Moment Bounds and Bounded-Increment Completion

`PaperLib.Probability.SelfNormalized.BoundedTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/BoundedTail.lean) · 11 public theorems · 0 definitions · 1,285 lines

Reusable concentration, completion, and exponential-tilting infrastructure for independent bounded real random variables:

1. **Exponentially tilted second-moment bounds** for independent centered bounded sums: `ProbabilityTheory.integral_exp_sum_bounded_le`, `ProbabilityTheory.integral_sq_mul_exp_sum_bounded_le`, and `ProbabilityTheory.measureReal_sum_ge_bounded_le_tilted`.
2. **Completion inequality** comparing the maximum of nonempty partial sums with the terminal sum: `ProbabilityTheory.bounded_completion_bound`.
3. **Exponentially tilted product measures and Berry–Esseen interval bounds** supporting Cramér and quadratic tilting in `BoundedMaximal.lean`.

**Main declarations**

- `ProbabilityTheory.integral_exp_sum_bounded_le`
- `ProbabilityTheory.integral_sq_mul_exp_sum_bounded_le`
- `ProbabilityTheory.measureReal_sum_ge_bounded_le_tilted`
- `ProbabilityTheory.bounded_completion_bound`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*; [de la Peña 1999](https://doi.org/10.1214/aop/1022677271), *A General Class of Exponential Inequalities for Martingales and Ratios*


### Quadratic Exponential Tilt Moment Estimates for Bounded Increments

`PaperLib.Probability.SelfNormalized.BoundedTiltMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/BoundedTiltMoments.lean) · 7 public theorems · 0 definitions · 1,163 lines

This module proves elementary Taylor-remainder bounds and moment estimates for the quadratic exponentially tilted measure `ν(du) ∝ exp(x u - (x^2 / 2) u^2) μ(du)` associated with a probability measure `μ` supported on `[-(1 + x)⁻¹, (1 + x)⁻¹]` in the large-deviation regime `6 ≤ x`:

- `ProbabilityTheory.abs_exp_sub_one_le_two_mul`, `ProbabilityTheory.exp_le_one_add_add_sq_of_abs_le_one`, `ProbabilityTheory.sq_mul_exp_abs_div_eight_le`
- `ProbabilityTheory.large_x_tilt_partition_bounds`
- `ProbabilityTheory.large_x_tilt_phi_moment_bounds`
- `ProbabilityTheory.large_x_tilt_coord_moment_bounds`
- `ProbabilityTheory.large_x_tilted_sqSum_mgf_le`

**Public declarations** (extracted from source; the module docstring lists none)

`exp_le_one_add_add_sq_of_abs_le_one`, `abs_exp_sub_one_le_two_mul`, `sq_mul_exp_abs_div_eight_le`, `large_x_tilt_partition_bounds`, `large_x_tilt_phi_moment_bounds`, `large_x_tilt_coord_moment_bounds`, `large_x_tilted_sqSum_mgf_le`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*


### Coarse Self-Normalized Maximal Bound

`PaperLib.Probability.SelfNormalized.CoarseMaximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/CoarseMaximal.lean) · 3 public theorems · 0 definitions · 1,216 lines

Coarse Gaussian tail upper bound for self-normalized partial-sum maxima of i.i.d. centered real random variables on the moderate-deviation regime (`ProbabilityTheory.exists_coarse_selfNorm_walkPrefixMax_le`): proved by deleting increments with `|ξ_i| > t⁻¹`, applying `finPartialSumMax_delete_le`, factoring the retained conditional law, and invoking `bounded_selfNorm_max_bound`.

**Main declarations**

- `ProbabilityTheory.rpow_integral_sq_le_integral_abs_rpow`
- `ProbabilityTheory.comparison_implies_truncKernel_and_sampleSize`
- `ProbabilityTheory.exists_coarse_selfNorm_walkPrefixMax_le`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [de la Peña 1999](https://doi.org/10.1214/aop/1022677271), *A General Class of Exponential Inequalities for Martingales and Ratios*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*


### Self-Normalized Confidence Ellipsoids for Regularized Linear Regression

`PaperLib.Probability.SelfNormalized.ConfidenceEllipsoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/ConfidenceEllipsoid.lean) · 50 public theorems · 5 definitions · 881 lines

Extends `PaperLib.Probability.SelfNormalized.PredictableDesign` and `PaperLib.Probability.SelfNormalized.EllipticalPotential` to formalize the anytime-valid and finite-horizon ridge-regression confidence ellipsoid theorem of Abbasi-Yadkori–Pál–Szepesvári (2011, Theorem 2) in `EuclideanSpace ℝ ι`:

1. **Primal matrix-induced quadratic form & Loewner duality**: `ProbabilityTheory.selfNormPrimalNormSq`, weighted & dual Cauchy–Schwarz inequalities, triangle inequalities, and Loewner order reversal `ProbabilityTheory.selfNormDesignNormSq_le_of_sub_posSemidef`.
2. **Regularized ridge estimator & exact error decomposition**: `ProbabilityTheory.selfNormRidgeTarget`, `ProbabilityTheory.selfNormRidgeEstimate`, `ProbabilityTheory.selfNormDesignMatrix_toEuclideanLin_ridgeEstimate_sub`, and deterministic ellipsoid and prediction bounds.
3. **Confidence radius & Theorem 2 (confidence ellipsoids)**: `ProbabilityTheory.selfNormConfidenceRadius`, universal `1 - δ` good-event bound `ProbabilityTheory.one_sub_le_measureReal_forall_selfNormRidge_le`, anytime-valid and finite-horizon tail bounds (`ProbabilityTheory.measureReal_exists_selfNormRidge_gt_le`, `ge_le`), and scalar-regularized `λ I` specializations.
4. **Non-vacuity & sharpness witnesses**: a nontrivial `Fin 2` witness on `Bool` with strictly positive prediction error inside the confidence ellipsoid, and a counterexample showing failure when conditional sub-Gaussianity fails.

**Public declarations** (extracted from source; the module docstring lists none)

`selfNormPrimalNormSq`, `selfNormPrimalNormSq_def`, `selfNormPrimalNormSq_apply`, `selfNormPrimalNormSq_eq_dotProduct`, `selfNormPrimalNormSq_zero`, `selfNormPrimalNormSq_neg`, `selfNormPrimalNormSq_smul`, `selfNormPrimalNormSq_nonneg`, `selfNormPrimalNormSq_inv_eq_selfNormDesignNormSq`, `selfNormPrimalNormSq_smul_one`, `selfNormPrimalNormSq_inv_toEuclideanLin`, `selfNormDesignNormSq_toEuclideanLin`, `abs_inner_toEuclideanLin_le`, `abs_inner_le_sqrt_selfNormDesignNormSq_mul_sqrt_selfNormPrimalNormSq`, `sqrt_selfNormPrimalNormSq_add_le`, `sqrt_selfNormPrimalNormSq_sub_le`, `sqrt_selfNormDesignNormSq_add_le`, `sqrt_selfNormDesignNormSq_sub_le`, `selfNormDesignNormSq_le_of_sub_posSemidef`, `selfNormDesignNormSq_le_of_le`, `selfNormDesignNormSq_designMatrix_anti`, `selfNormRidgeTarget`, `selfNormRidgeTarget_def`, `selfNormRidgeTarget_zero`, `selfNormRidgeTarget_succ`, `selfNormRidgeEstimate`, `selfNormRidgeEstimate_def`, `selfNormRidgeEstimate_zero`, `selfNormDesignMatrix_toEuclideanLin_ridgeEstimate_sub`, `selfNormPrimalNormSq_ridgeEstimate_sub_eq`, `sqrt_selfNormPrimalNormSq_ridgeEstimate_sub_le`, `sqrt_selfNormPrimalNormSq_ridgeEstimate_smul_one_sub_le`, `abs_inner_ridgeEstimate_sub_le`, `selfNormConfidenceRadius`, `selfNormConfidenceRadius_def`, `selfNormConfidenceRadius_apply`, `selfNormConfidenceRadius_eq_sqrt_add`, `selfNormConfidenceRadius_nonneg`, `selfNormConfidenceRadius_mono_B`, `selfNormConfidenceRadius_mono_det` …

**Sources**: [Abbasi-Yadkori, Pál & Szepesvári 2011](https://doi.org/10.48550/arxiv.1102.2670), *Online Least Squares Estimation with Self-Normalized Processes: An Application to Bandit Problems*; [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit algorithms*; [de la Peña 1999](https://doi.org/10.1214/aop/1022677271), *A General Class of Exponential Inequalities for Martingales and Ratios*


### Gaussian Tail Perturbation, Exponential-Tail Comparison, and Sum-of-Squares Tails

`PaperLib.Probability.SelfNormalized.ConjugateTilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/ConjugateTilt.lean) · 11 public theorems · 0 definitions · 976 lines

Analytical, Berry–Esseen, and Bennett-type sum-of-squares tail infrastructure supporting the Jing–Shao–Wang self-normalized Cramér-type moderate deviation theorem for terminal i.i.d. sums:

1. **Gaussian tail perturbation and Mills-ratio comparisons**: `ProbabilityTheory.abs_gaussianQ_sub_le`, `ProbabilityTheory.abs_gaussianQ_sub_le_mul_gaussianQ`, `ProbabilityTheory.exp_neg_sq_div_two_le_mul_gaussianQ`, `ProbabilityTheory.gaussianQ_sqrt_sq_sub_one_le`.
2. **Berry–Esseen exponential-tail integration-by-parts bound and product splitting**: `ProbabilityTheory.abs_integral_exp_neg_mul_Ici_sub_gaussian_le`, `ProbabilityTheory.measurePreserving_finSplit`, `ProbabilityTheory.measurePreserving_piMap`.
3. **Product exponential MGF and Bennett sum-of-squares tail bounds**: `ProbabilityTheory.pi_integral_exp_sum_le`, `ProbabilityTheory.pi_prob_sum_ge_of_mgf`, `ProbabilityTheory.bounded_selfNorm_sqSum_lower_tail_le`, `ProbabilityTheory.bounded_selfNorm_sqSum_upper_tail_le`.

**Main declarations**

- `ProbabilityTheory.abs_gaussianQ_sub_le`
- `ProbabilityTheory.abs_gaussianQ_sub_le_mul_gaussianQ`
- `ProbabilityTheory.exp_neg_sq_div_two_le_mul_gaussianQ`
- `ProbabilityTheory.gaussianQ_sqrt_sq_sub_one_le`
- `ProbabilityTheory.abs_integral_exp_neg_mul_Ici_sub_gaussian_le`
- `ProbabilityTheory.measurePreserving_finSplit`
- `ProbabilityTheory.measurePreserving_piMap`
- `ProbabilityTheory.pi_integral_exp_sum_le`
- `ProbabilityTheory.pi_prob_sum_ge_of_mgf`
- `ProbabilityTheory.bounded_selfNorm_sqSum_lower_tail_le`
- `ProbabilityTheory.bounded_selfNorm_sqSum_upper_tail_le`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [Shao & Zhou 2016](https://doi.org/10.3150/15-bej719), *Cramér type moderate deviation theorems for self-normalized processes*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*


### Elliptical Potential Lemma and Determinant–Trace Bounds

`PaperLib.Probability.SelfNormalized.EllipticalPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/EllipticalPotential.lean) · 15 public theorems · 1 definitions · 455 lines

This module develops the deterministic elliptical potential lemma (Abbasi-Yadkori–Pál–Szepesvári, 2011, Lemma 11) and AM–GM determinant–trace bounds for sequential ridge design matrices `ProbabilityTheory.selfNormDesignMatrix`:

1. **Rank-one matrix determinant updates**: `Matrix.PosDef.det_add_vecMulVec_self`.
2. **Cumulative leverage energy and telescoping determinant identities**: `ProbabilityTheory.selfNormStepEnergy`, `selfNormDesignMatrix_det_eq_mul_prod`, and `log_selfNormDesignMatrix_det_div_eq_sum`.
3. **Elliptical potential inequalities**: concave log-ratio cap `ProbabilityTheory.sum_min_selfNormDesignNormSq_le_div_log`, unit cap `ProbabilityTheory.sum_min_selfNormDesignNormSq_one_le`, and ridge-regularized bound `ProbabilityTheory.selfNormStepEnergy_le_of_smul_one_le_of_norm_le`.
4. **AM–GM determinant–trace bounds**: `ProbabilityTheory.selfNormDesignMatrix_det_le_trace_pow` and `ProbabilityTheory.log_selfNormDesignMatrix_det_div_smul_one_le`.
5. **Non-vacuity and sharpness witnesses** on a nontrivial probability space over `Bool`.

**Main declarations**

- `Matrix.PosDef.det_add_vecMulVec_self`.
- `ProbabilityTheory.selfNormStepEnergy`, `ProbabilityTheory.selfNormStepEnergy_def`, `ProbabilityTheory.selfNormStepEnergy_zero`, `ProbabilityTheory.selfNormStepEnergy_succ`, `ProbabilityTheory.selfNormDesignMatrix_det_eq_mul_prod`, `ProbabilityTheory.log_selfNormDesignMatrix_det_div_eq_sum`.
- `ProbabilityTheory.sum_min_selfNormDesignNormSq_le_div_log`, `ProbabilityTheory.sum_min_selfNormDesignNormSq_one_le`, `ProbabilityTheory.selfNormStepEnergy_le_of_le`, `ProbabilityTheory.selfNormStepEnergy_le_of_smul_one_le_of_norm_le`, `ProbabilityTheory.selfNormDesignMatrix_det_le_trace_pow`, `ProbabilityTheory.log_selfNormDesignMatrix_det_div_smul_one_le`.
- `ProbabilityTheory.exists_nontrivial_selfNorm_concentration_and_potential_witness`, `ProbabilityTheory.exists_biased_noise_violating_selfNorm_concentration`.

**Sources**: [Abbasi-Yadkori, Pál & Szepesvári 2011](https://doi.org/10.48550/arxiv.1102.2670), *Online Least Squares Estimation with Self-Normalized Processes: An Application to Bandit Problems*; [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit algorithms*


### Large-Jump Maximal and Zero-Atom Bounds for Self-Normalized Sums

`PaperLib.Probability.SelfNormalized.LargeJump` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/LargeJump.lean) · 3 public theorems · 0 definitions · 950 lines

Gaussian tail upper bounds for large-jump self-normalized prefix maxima and the zero atom of the self-normalizing scale:

1. **Large-jump self-normalized maximal bound** (`ProbabilityTheory.exists_largeJump_selfNorm_walkPrefixMax_le`): for every `H : ℝ`, `P.real {ω | t * selfNormScale X n ω ≤ walkPrefixMax X n ω ∧ ∃ j ∈ Finset.range n, H < |X j ω|}` is at most `C * n * P.real {ω | H < |X 0 ω|} * gaussianQ t`.
2. **Zero-atom bound** (`ProbabilityTheory.exists_zeroAtom_selfNormScale_le`): whenever `0 ≤ t` and `selfNormTruncScale P (X 0) n t ≤ 1 / 16`, `P.real {ω | selfNormScale X n ω = 0} ≤ C * selfNormTruncScale P (X 0) n t * gaussianQ t`.
3. **Nontrivial Rademacher witness** (`ProbabilityTheory.coarse_selfNorm_rademacher_witness`).

**Main declarations**

- `ProbabilityTheory.exists_largeJump_selfNorm_walkPrefixMax_le`
- `ProbabilityTheory.exists_zeroAtom_selfNormScale_le`
- `ProbabilityTheory.coarse_selfNorm_rademacher_witness`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*; [de la Peña 1999](https://doi.org/10.1214/aop/1022677271), *A General Class of Exponential Inequalities for Martingales and Ratios*


### Jing–Shao–Wang Self-Normalized Cramér-Type Moderate Deviations for Terminal i.i.d. Sums

`PaperLib.Probability.SelfNormalized.ModerateDeviation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/ModerateDeviation.lean) · 3 public theorems · 0 definitions · 837 lines

This module establishes the classical Jing–Shao–Wang (2003) / Shao–Zhou (2016) self-normalized Cramér-type moderate deviation theorem for terminal sums `S_n = ∑_{j < n} X_j` normalized by `V_n = (∑_{j < n} X_j^2)^{1/2}` of centered i.i.d. real random variables, requiring only a finite second moment (`0 < ∫ X_0^2 < ∞`) and controlled by the truncated-moment error scale `selfNormTruncScale P (X 0) n x`:

- `ProbabilityTheory.exists_selfNorm_sum_moderate_deviation`: there exist universal constants `ρ₀ > 0` (`ρ₀ ≤ 1 / 16`) and `C > 0` such that whenever `1 ≤ n`, `0 < x`, and `selfNormTruncScale P (X 0) n x ≤ ρ₀`, `|P.real {ω | x * selfNormScale X n ω ≤ walkSum X n ω} - gaussianQ x| ≤ C * R_n(x) * gaussianQ x`.
- `ProbabilityTheory.exists_selfNorm_sum_moderate_deviation_strict`: the corresponding strict-tail bound for `{ω | x * selfNormScale X n ω < walkSum X n ω}`.
- `ProbabilityTheory.selfNorm_sum_moderate_deviation_rademacher_witness`: an active `[Nontrivial]` i.i.d. Rademacher witness confirming joint satisfiability of all hypotheses.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_selfNorm_sum_moderate_deviation`, `exists_selfNorm_sum_moderate_deviation_strict`, `selfNorm_sum_moderate_deviation_rademacher_witness`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [Shao & Zhou 2016](https://doi.org/10.3150/15-bej719), *Cramér type moderate deviation theorems for self-normalized processes*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*


### Predictable-Design Self-Normalized Martingale Concentration

`PaperLib.Probability.SelfNormalized.PredictableDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/PredictableDesign.lean) · 63 public theorems · 6 definitions · 1,141 lines

This module develops the Abbasi-Yadkori–Pál–Szepesvári (2011) self-normalized martingale concentration inequality for predictable covariates in `EuclideanSpace ℝ ι`:

1. **Design matrix and weighted sum**: `ProbabilityTheory.selfNormDesignMatrix`, `ProbabilityTheory.selfNormWeightedSum`, and `ProbabilityTheory.selfNormDesignNormSq`.
2. **Conditional sub-Gaussian noise**: `ProbabilityTheory.IsCondSubgaussian`, `of_condExp_eq_zero_of_abs_le`, and `ae_eq_zero_of_sigma_eq_zero`.
3. **Exponential supermartingale, Gaussian mixture, and concentration**: `ProbabilityTheory.selfNormExpWeight`, `ProbabilityTheory.selfNormExpMixture`, `ProbabilityTheory.supermartingale_selfNormExpWeight`, `ProbabilityTheory.supermartingale_selfNormExpMixture`, and anytime-valid, finite-horizon, random-time, and fixed-time self-normalized tail bounds.

**Main declarations**

- `ProbabilityTheory.selfNormDesignMatrix`, `ProbabilityTheory.selfNormWeightedSum`, `ProbabilityTheory.selfNormDesignNormSq`, `ProbabilityTheory.IsCondSubgaussian`, `ProbabilityTheory.IsCondSubgaussian.of_condExp_eq_zero_of_abs_le`, `ProbabilityTheory.IsCondSubgaussian.ae_eq_zero_of_sigma_eq_zero`.
- `ProbabilityTheory.selfNormExpWeight`, `ProbabilityTheory.selfNormExpMixture`, `ProbabilityTheory.supermartingale_selfNormExpWeight`, `ProbabilityTheory.supermartingale_selfNormExpMixture`, `ProbabilityTheory.measureReal_exists_selfNormDesignNormSq_gt_le`, `ProbabilityTheory.measureReal_exists_selfNormDesignNormSq_ge_le`.

**Sources**: [Abbasi-Yadkori, Pál & Szepesvári 2011](https://doi.org/10.48550/arxiv.1102.2670), *Online Least Squares Estimation with Self-Normalized Processes: An Application to Bandit Problems*; [de la Peña 1999](https://doi.org/10.1214/aop/1022677271), *A General Class of Exponential Inequalities for Martingales and Ratios*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*


### Ridge Regression Design Matrices and Self-Normalized Confidence Ellipsoids

`PaperLib.Probability.SelfNormalized.RidgeEllipsoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/RidgeEllipsoid.lean) · 43 public theorems · 4 definitions · 671 lines

This module develops matrix-induced quadratic norms, regularized ridge regression design matrices, the ridge least-squares estimator, and the time-uniform ridge confidence ellipsoid inequality on `EuclideanSpace ℝ ι` under standard Lean axioms:

1. **Matrix quadratic forms and induced norms**: `Matrix.quadNormSq` and `Matrix.quadNorm`, connection to `ProbabilityTheory.selfNormDesignNormSq`, triangle inequalities, Cauchy–Schwarz `Matrix.inner_le_quadNorm_mul_quadNorm_inv`, and Loewner order bounds.
2. **Regularized ridge design matrices and ridge estimator**: `Matrix.ridgeDesign`, bridge to `ProbabilityTheory.selfNormDesignMatrix`, bounded-covariate log-determinant bound `Matrix.log_det_ridgeDesign_div_pow_le_of_norm_le`, unsquared elliptical potential bound `Matrix.sum_min_one_quadNorm_inv_le`, `Matrix.ridgeEstimator`, and the deterministic ridge estimation error decomposition `Matrix.quadNorm_sub_ridgeEstimator_le`.
3. **Time-uniform ridge confidence ellipsoid**: `ProbabilityTheory.measureReal_exists_quadNorm_sub_ridgeEstimator_gt_le` (Abbasi-Yadkori–Pál– Szepesvári, 2011, Theorem 2; Lattimore–Szepesvári, Theorem 20.5) and a concrete non-vacuity witness `ProbabilityTheory.exists_nontrivial_ridgeEllipsoid_witness`.

**Main declarations**

- `Matrix.quadNormSq`, `Matrix.quadNormSq_def`, `Matrix.quadNormSq_inv_eq_selfNormDesignNormSq`, `Matrix.quadNormSq_nonneg_of_posSemidef`, `Matrix.quadNormSq_pos_of_posDef`.
- `Matrix.quadNorm`, `Matrix.quadNorm_def`, `Matrix.quadNorm_nonneg`, `Matrix.sq_quadNorm_of_posSemidef`, `Matrix.quadNorm_one`, `Matrix.quadNorm_smul_right`, `Matrix.inner_le_quadNorm_mul_quadNorm_inv`, `Matrix.quadNorm_add_le_of_posDef`, `Matrix.quadNorm_sub_le_of_posDef`, `Matrix.quadNorm_inv_le_of_posDef_le`, `Matrix.sqrt_lam_mul_norm_le_quadNorm_of_smul_one_le`.
- `Matrix.ridgeDesign`, `Matrix.ridgeDesign_def`, `Matrix.ridgeDesign_zero`, `Matrix.ridgeDesign_succ`, `Matrix.ridgeDesign_eq_selfNormDesignMatrix`, `Matrix.posDef_ridgeDesign`, `Matrix.sqrt_lam_mul_norm_le_quadNorm_ridgeDesign`, `Matrix.log_det_ridgeDesign_div_pow_le_of_norm_le`, `Matrix.sum_min_one_quadNorm_inv_le`.
- `Matrix.ridgeEstimator`, `Matrix.ridgeEstimator_def`, `Matrix.ridgeEstimator_zero`, `Matrix.quadNorm_sub_ridgeEstimator_le`.
- `ProbabilityTheory.measureReal_exists_quadNorm_sub_ridgeEstimator_gt_le`, `ProbabilityTheory.measureReal_exists_le_quadNorm_sub_ridgeEstimator_gt_le`, `ProbabilityTheory.exists_nontrivial_ridgeEllipsoid_witness`.

**Sources**: [Lattimore & Szepesvári 2020](https://doi.org/10.1017/9781108571401), *Bandit algorithms*; [Abbasi-Yadkori, Pál & Szepesvári 2011](https://doi.org/10.48550/arxiv.1102.2670), *Online Least Squares Estimation with Self-Normalized Processes: An Application to Bandit Problems*


### Truncated Moment Scale, Self-Normalized Partial-Sum Maxima, and Cauchy–Schwarz Deletion

`PaperLib.Probability.SelfNormalized.TruncatedScale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SelfNormalized/TruncatedScale.lean) · 58 public theorems · 8 definitions · 1,162 lines

Self-contained analytical and combinatorial infrastructure for self-normalized sums and maxima of partial sums:

1. **Truncated third-moment kernel** `ProbabilityTheory.selfNormTruncKernel` ($F(z) = z^2 \min(|z|, 1)$), its monotonicity, $L^p$ domination ($F(z) \le |z|^p$ for $2 \le p \le 3$), and two-sided positive scaling inequalities.
2. **Self-normalized partial-sum statistics** `ProbabilityTheory.selfNormSqSum` ($V_n^2$), `ProbabilityTheory.selfNormScale` ($V_n$), `ProbabilityTheory.walkPrefixMax` ($M_n = \max_{1 \le k \le n} S_k^X$), and the Lyapunov ratio `ProbabilityTheory.lyapunovRatio` ($\beta_{n,p}$).
3. **Truncated-moment error scale** `ProbabilityTheory.selfNormTruncScale` ($R_n(x)$): exact truncated second- and third-moment decomposition, continuity, strict monotonicity on $[0, \infty)$, Lyapunov upper bound, quadratic asymptotics $R_n(x) / (1 + x)^2 \to 1$, local comparison across $|t - x| \le (1 + x)^{-1}$, sample-size lower bound under small error budget, and $\sqrt{n} R_n(0)$ convergence under finite third moment.
4. **Deterministic Cauchy–Schwarz deletion lemma** for finite-horizon self-normalized partial-sum maxima (`ProbabilityTheory.finPartialSumMax`, `ProbabilityTheory.finSelfNormScale`, `ProbabilityTheory.exists_retained_partialSum_ge_of_delete`, and order-preserving reindexing corollary `ProbabilityTheory.finPartialSumMax_delete_le`).
5. **Nontrivial Rademacher witness** verifying all moment and positivity hypotheses on `TauCeti.Probability.rademacherMeasure`.

**Main declarations**

- `ProbabilityTheory.selfNormTruncKernel`, `ProbabilityTheory.selfNormTruncKernel_le_abs_rpow`, `ProbabilityTheory.selfNormTruncKernel_mul_bounds`
- `ProbabilityTheory.selfNormSqSum`, `ProbabilityTheory.selfNormScale`, `ProbabilityTheory.walkPrefixMax`, `ProbabilityTheory.lyapunovRatio`, `ProbabilityTheory.selfNormTruncScale`
- `ProbabilityTheory.selfNormTruncScale_eq_truncated_moments`, `ProbabilityTheory.continuousOn_selfNormTruncScale`, `ProbabilityTheory.strictMonoOn_selfNormTruncScale`, `ProbabilityTheory.selfNormTruncScale_le_lyapunovRatio_mul`, `ProbabilityTheory.tendsto_selfNormTruncScale_div_sq`, `ProbabilityTheory.selfNormTruncScale_local_equiv`, `ProbabilityTheory.selfNormTruncScale_sampleSize_lower`, `ProbabilityTheory.tendsto_sqrt_mul_selfNormTruncScale_zero`
- `ProbabilityTheory.finPartialSumMax`, `ProbabilityTheory.finSelfNormScale`, `ProbabilityTheory.exists_retained_partialSum_ge_of_delete`, `ProbabilityTheory.finPartialSumMax_delete_le`
- `ProbabilityTheory.selfNormTruncScale_rademacher_witness`

**Sources**: [Jing, Shao & Wang 2003](https://doi.org/10.1214/aop/1068646382), *Self-normalized Cramér-type large deviations for independent random variables*; [de la Peña, Lai & Shao 2009](https://doi.org/10.1007/978-3-540-85636-8), *Self-Normalized Processes*; [Shao & Zhou 2016](https://doi.org/10.3150/15-bej719), *Cramér type moderate deviation theorems for self-normalized processes*


