# Resampling

Area `PaperLib.Statistics.Resampling` of DeepMind's PaperLib: 22 modules, 777 public theorems, 113 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AsymptoticRankTest` | 27 | Asymptotic Rank Tests, Boundary Nullity, and Gaussian Maximum Atomlessness |
| `Bootstrap` | 48 | Nonparametric Bootstrap Laws, Multinomial Multiplicity Weights, and Conditional Concentration |
| `BootstrapCLT` | 36 | Conditional Bootstrap CLTs, Varying-Center Delta Method, and Bootstrap CI Coverage |
| `BootstrapCLTExt` | 16 | Empirical Moments, Bootstrap Laws of Large Numbers, and Bootstrap Central Limit Theorem |
| `BootstrapPercentile` | 16 | Product Weak Convergence, Moving-Center Delta Method, and Bootstrap Percentile Intervals |
| `ConformalPrediction` | 58 | Full and Inductive (Split) Conformal Prediction |
| `CrossConformal` | 17 | Leave-One-Out Cross-Conformal Prediction and the $1 - 2\alpha$ Theorem |
| `DataThinning/Basic` | 40 | Gaussian Data Thinning, Conditional Disintegration, and Squared-Gaussian Moments |
| `DataThinning/Multifold` | 39 | Multi-Fold Gaussian Data Thinning and Gaussian Data Fission |
| `HaarRandomization` | 29 | Compact-Group Haar Randomization Tests, Exchangeability, and Orbit Independence |
| `Jackknife` | 52 | Quenouille–Tukey Delete-One Jackknife, Bias Reduction, and Efron–Stein Variance Bounds |
| `MovingBlockBootstrap` | 73 | Moving Block Bootstrap Laws, Edge Weights, and Conditional Moments |
| `PermutationLimit/Basic` | 27 | Two-Sample Permutation Statistics, Weight Combinatorics, and Finite-Sample Variance |
| `PermutationLimit/Limit` | 2 | Empirical Permutation CDF Convergence (Lehmann–Romano Thm. 15.2.5) |
| `PermutationLimit/NormalLimit` | 5 | Two-Sample Difference-in-Means CLT and Normal-Location Likelihood Ratios |
| `PermutationTest` | 66 | Group-Invariant Randomization, Permutation $p$-Values, and Sign-Flip Symmetrization |
| `PoissonBootstrap` | 20 | Poisson Bootstrap Multiplicity Weights, Resolvent Moments, and Large-Sample Concentration |
| `ShiftRank` | 37 | Stationary Time-Shift Rank Tests and Super-Uniformity Without Exchangeability |
| `SpatialSubsampling` | 18 | Spatial Block Subsampling, Empirical CDF Uniformity, and Moment Consistency |
| `SplitSample` | 77 | Split-Sample and $K$-Fold Resampling Foundations |
| `Subsampling` | 37 | Without-Replacement Subsampling, Ordered $U$-Statistics, and Bootstrap--Subsampling Coupling |
| `VectorEfronStein` | 37 | Vector Efron–Stein Inequality and Block Resampling |

### Asymptotic Rank Tests, Boundary Nullity, and Gaussian Maximum Atomlessness

`PaperLib.Statistics.Resampling.AsymptoticRankTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/AsymptoticRankTest.lean) · 27 public theorems · 2 definitions · 864 lines

This module establishes finite-sample and asymptotic Type-I error calibration for rank tests comparing a distinguished coordinate $X_0$ against $w - 1$ exchangeable or asymptotically exchangeable reference coordinates $(X_1, \dots, X_{w-1})$ via the upper order-statistic cutoff `ProbabilityTheory.rankTestCutoff`:

1. **Rank-test cutoff index** (`ProbabilityTheory.rankTestCutoff`): maps nominal level $\alpha \in [0, 1)$ and window size $w \ge 1$ to $k_\alpha = \min(\lceil (1 - \alpha) w \rceil - 1, w - 1) = w - 1 - \lfloor \alpha w \rfloor$.
2. **Continuity and rejection-region frontier** (`ProbabilityTheory.continuous_orderStatistic`, `ProbabilityTheory.rankRejectSet`, `ProbabilityTheory.frontier_rankRejectSet_subset`): order statistics are continuous on $\mathrm{Fin}\,w \to \alpha$ in any order topology, the rejection event $\{x : \tau_k(x) < x_0\}$ is open, and its topological frontier is contained in the tie locus $\{x : \exists j \neq 0,\, x_0 = x_j\}$.
3. **Deterministic counting and finite-sample exchangeable bounds**: deterministic upper bounds and injective equalities for $|\{j : \tau_k(x) < x_j\}|$, yielding finite-sample Type-I error control $\le \lfloor \alpha w \rfloor / w \le \alpha$ (and equality a.s. without ties) under coordinatewise permutation invariance and product laws with atomless marginals.
4. **Asymptotic rank-test convergence** (`ProbabilityTheory.tendsto_measureReal_orderStatistic_lt_of_tendstoInDistribution`, `ProbabilityTheory.tendsto_measureReal_rankTestCutoff_lt_eq_of_tendstoInDistribution_pi`): weak convergence $T_n \Rightarrow Z$ transfers rejection probabilities whenever $Z_0$ has no ties against $Z_j$ ($j \neq 0$), giving asymptotic level $\le \lfloor \alpha w \rfloor / w \le \alpha$ under exchangeable limits and exact limit $\lfloor \alpha w \rfloor / w$ under tie-free or i.i.d. atomless limits.
5. **Gaussian maximum atomlessness and concrete example** (`ProbabilityTheory.nullSingletonClass_sup'_abs_multivariateGaussian`, `ProbabilityTheory.rankTest_gaussianReal_fin3_witness`): the $\ell^\infty$ norm $\max_i |Z_i|$ of a centered multivariate Gaussian vector $Z \sim \mathcal{N}(0, S)$ has no atoms whenever $\exists i,\, S_{ii} > 0$, together with a concrete `Fin 3` standard Gaussian example achieving exact rejection probability $1 / 3$ at level $\alpha = 1 / 3$.

**Main declarations**

- `ProbabilityTheory.rankTestCutoff`, `ProbabilityTheory.rankTestCutoff_def`, `ProbabilityTheory.rankTestCutoff_val`, `ProbabilityTheory.rankTestCutoff_val_of_nonneg`, `ProbabilityTheory.rankTestCutoff_val_eq_sub`, `ProbabilityTheory.sub_one_sub_rankTestCutoff_eq_floor`, `ProbabilityTheory.rankTestCutoff_zero`, `ProbabilityTheory.rankTestCutoff_zero_succ`.
- `ProbabilityTheory.continuous_orderStatistic`, `ProbabilityTheory.rankRejectSet`, `ProbabilityTheory.rankRejectSet_def`, `ProbabilityTheory.mem_rankRejectSet_iff`, `ProbabilityTheory.isOpen_rankRejectSet`, `ProbabilityTheory.measurableSet_rankRejectSet`, `ProbabilityTheory.frontier_rankRejectSet_subset`.
- `ProbabilityTheory.card_filter_orderStatistic_lt_le`, `ProbabilityTheory.card_filter_orderStatistic_lt_eq_of_injective`.
- `ProbabilityTheory.measureReal_orderStatistic_lt_le_of_exchangeable`, `ProbabilityTheory.measureReal_orderStatistic_lt_eq_of_exchangeable`, `ProbabilityTheory.measureReal_rankTestCutoff_lt_le_of_exchangeable`, `ProbabilityTheory.measureReal_rankTestCutoff_lt_eq_of_exchangeable`, `ProbabilityTheory.ae_injective_of_pi_nullSingletonClass`.
- `ProbabilityTheory.tendsto_measureReal_orderStatistic_lt_of_tendstoInDistribution`, `ProbabilityTheory.limsup_measureReal_orderStatistic_lt_le_of_tendstoInDistribution`, `ProbabilityTheory.limsup_measureReal_rankTestCutoff_lt_le_of_tendstoInDistribution`, `ProbabilityTheory.tendsto_measureReal_rankTestCutoff_lt_eq_of_tendstoInDistribution`, `ProbabilityTheory.tendsto_measureReal_rankTestCutoff_lt_eq_of_tendstoInDistribution_pi`.
- `ProbabilityTheory.nullSingletonClass_sup'_abs_multivariateGaussian`, `ProbabilityTheory.rankTest_gaussianReal_fin3_witness`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*


### Nonparametric Bootstrap Laws, Multinomial Multiplicity Weights, and Conditional Concentration

`PaperLib.Statistics.Resampling.Bootstrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/Bootstrap.lean) · 48 public theorems · 5 definitions · 843 lines

This module formalizes Efron's nonparametric bootstrap sample and statistic laws over arbitrary finite resample and population index types, fiberwise resampling multiplicities and empirical bootstrap weights, their exact multinomial law, covariance structure, and inclusion lower bounds under uniform selection, conditional bootstrap moments of sample means and their unconditional $P^{\otimes \kappa}$ expectation, conditional McDiarmid sub-Gaussian concentration, and nontrivial separation witnesses on $\mathrm{Fin}\,2 \to \mathbb{R}$.

**Main declarations**

- `ProbabilityTheory.bootstrapSampleLaw`: nonparametric bootstrap sample law $\widehat{P}_x^{\otimes \iota}$ on $\iota \to \alpha$.
- `ProbabilityTheory.bootstrapLaw`: pushforward law of a statistic $T : (\iota \to \alpha) \to \beta$ under `ProbabilityTheory.bootstrapSampleLaw`.
- `ProbabilityTheory.resampleCount`, `ProbabilityTheory.bootstrapWeight`: resampling multiplicity counts and normalized empirical bootstrap weights of $k : \iota \to \kappa$.
- `ProbabilityTheory.uniformStdSimplex`: uniform probability point on `Convexity.StdSimplex ℝ≥0 κ`.
- `ProbabilityTheory.map_resampleCount_uniformOn`: exact multinomial law of resampling multiplicity counts under uniform index selection.
- `ProbabilityTheory.integral_sampleMean_bootstrapSampleLaw`, `ProbabilityTheory.variance_sampleMean_bootstrapSampleLaw`, `ProbabilityTheory.integral_variance_sampleMean_bootstrapSampleLaw_pi`: conditional bootstrap moments of empirical sample means and their unconditional $P^{\otimes \kappa}$ expectation.
- `ProbabilityTheory.hasSubgaussianMGF_bootstrapSampleLaw_of_bounded_differences`, `ProbabilityTheory.measureReal_bootstrapSampleLaw_sub_integral_ge_le`: conditional McDiarmid sub-Gaussian concentration under `ProbabilityTheory.bootstrapSampleLaw`.

**Sources**: [Efron 1979](https://doi.org/10.1214/aos/1176344552), *Bootstrap Methods: Another Look at the Jackknife*; [Shao & Tu 1995](https://doi.org/10.1007/978-1-4612-0795-5), *The Jackknife and Bootstrap*; [Efron & Tibshirani 1994](https://doi.org/10.1201/9780429246593), *An Introduction to the Bootstrap*


### Conditional Bootstrap CLTs, Varying-Center Delta Method, and Bootstrap CI Coverage

`PaperLib.Statistics.Resampling.BootstrapCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/BootstrapCLT.lean) · 36 public theorems · 0 definitions · 1,480 lines

Asymptotic resampling theory on `ProbabilityTheory.bootstrapSampleLaw`, `IsLindebergArray`, `kolmogorovCdfDist`, and `genInvCdf`: (1) triangular-array and Bickel–Freedman almost-sure, in-probability, and Studentized conditional bootstrap CLTs; (2) varying-center normed-space and scalar $C^1$ stochastic delta method; (3) marginal coverage of pivotal, basic (Hall), and percentile bootstrap confidence intervals; and (4) Rademacher, degenerate, and non-Lindeberg outlier witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`isLindebergArray_bootstrapSampleMean`, `tendsto_probabilityMeasure_bootstrapSampleLaw_sampleMean_of_lindeberg`, `tendstoInDistribution_bootstrapSampleLaw_sampleMean_of_lindeberg`, `tendsto_kolmogorovCdfDist_bootstrapSampleLaw_sampleMean_of_lindeberg`, `empiricalLindeberg_tendsto_zero_of_truncated`, `tendstoInDistribution_bootstrapSampleLaw_sampleMean_of_truncated`, `ae_tendsto_sampleMean_sampleVariance_and_truncated`, `bickelFreedman_ae_tendstoInDistribution_sampleMean`, `bickelFreedman_ae_tendsto_kolmogorovCdfDist_sampleMean`, `bickelFreedman_ae_tendstoInDistribution_std_sampleMean`, `bickelFreedman_ae_tendsto_kolmogorovCdfDist_std_sampleMean`, `bickelFreedman_tendstoInMeasure_kolmogorovCdfDist_sampleMean`, `tendsto_measureReal_norm_smul_sub_fderiv_ge_of_tendsto`, `TendstoInDistribution.smul_sub_of_hasStrictFDerivAt`, `TendstoInDistribution.mul_sub_of_hasStrictDerivAt`, `TendstoInDistribution.mul_sub_of_hasDerivAt_of_continuousAt`, `tendstoInDistribution_mul_sub_gaussianReal_of_hasDerivAt`, `tendsto_kolmogorovCdfDist_mul_sub_gaussianReal_of_hasDerivAt`, `bickelFreedman_ae_tendstoInDistribution_comp_sampleMean`, `bickelFreedman_ae_tendsto_kolmogorovCdfDist_comp_sampleMean`, `bickelFreedman_tendstoInMeasure_kolmogorovCdfDist_comp_sampleMean`, `TendstoInDistribution.tendsto_measureReal_mem_Icc_of_tendsto_prob`, `IsCdf.genInvCdf_comp_mul_sub`, `IsCdf.genInvCdf_one_sub_eq_neg_of_symm`, `cdf_map_comp_mul_sub`, `tendsto_measureReal_mem_Icc_pivotalBootstrapCI`, `tendsto_measureReal_mem_Icc_basicBootstrapCI`, `tendsto_measureReal_mem_Icc_percentileBootstrapCI`, `tendsto_measureReal_mem_Icc_percentileBootstrapCI_of_map`, `tendsto_measureReal_mem_Icc_basicBootstrapCI_of_map`, `tendsto_measureReal_mem_Icc_bootstrap_percentileCI_comp_sampleMean`, `tendsto_measureReal_mem_Icc_bootstrap_basicCI_comp_sampleMean`, `tendsto_measureReal_mem_Icc_bootstrap_percentileCI_sampleMean`, `exists_bickelFreedman_rademacher_witness`, `exists_bootstrap_degenerate_variance_witness`, `exists_deterministic_spike_not_lindeberg_not_gaussian`

**Sources**: [Bickel & Freedman 1981](https://doi.org/10.1214/aos/1176345637), *Some Asymptotic Theory for the Bootstrap*; [Singh 1981](https://doi.org/10.1214/aos/1176345636), *On the Asymptotic Accuracy of Efron's Bootstrap*; [Hall 1992](https://doi.org/10.1007/978-1-4612-4384-7), *The Bootstrap and Edgeworth Expansion*; [Shao & Tu 1995](https://doi.org/10.1007/978-1-4612-0795-5), *The Jackknife and Bootstrap*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Empirical Moments, Bootstrap Laws of Large Numbers, and Bootstrap Central Limit Theorem

`PaperLib.Statistics.Resampling.BootstrapCLTExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/BootstrapCLTExt.lean) · 16 public theorems · 0 definitions · 1,228 lines

This module builds on `TauCeti.finiteMean`, `TauCeti.covMatrix`, `TauCeti.Probability.empiricalMeasureOfFintype`, and `TauCeti.Probability.empiricalFiniteMeasure` to formalize empirical-measure covariance identities, strong laws of large numbers, and Efron's nonparametric bootstrap laws of large numbers and central limit theorems:

1. Coordinate projection of `TauCeti.finiteMean ℝ`, exact formulas and positive semidefiniteness for `TauCeti.covMatrix` on `TauCeti.Probability.empiricalMeasureOfFintype` and `TauCeti.Probability.empiricalFiniteMeasure`, and strong laws of large numbers (almost sure and in measure) for pairwise independent identically distributed observations.
2. Conditional bootstrap weak laws of large numbers for `TauCeti.finiteMean ℝ` and empirical `TauCeti.covMatrix` under `ProbabilityTheory.bootstrapSampleLaw`, together with the Bickel–Freedman–Singh multivariate and univariate bootstrap central limit theorems under finite second moments via countable tail truncations and the triangular-array Lindeberg–Feller theorem.

**Main declarations**

- `ProbabilityTheory.finiteMean_apply`, `ProbabilityTheory.covMatrix_empiricalMeasureOfFintype_apply`, `ProbabilityTheory.covMatrix_empiricalFiniteMeasure_isEmpty`, `ProbabilityTheory.covMatrix_empiricalFiniteMeasure_apply`, `ProbabilityTheory.posSemidef_covMatrix_empiricalMeasureOfFintype`, `ProbabilityTheory.posSemidef_covMatrix_empiricalFiniteMeasure`, `ProbabilityTheory.ae_tendsto_finiteMean`, `ProbabilityTheory.tendstoInMeasure_finiteMean`, `ProbabilityTheory.ae_tendsto_covMatrix_empiricalMeasureOfFintype`, `ProbabilityTheory.tendstoInMeasure_covMatrix_empiricalMeasureOfFintype_apply`: coordinate mean, empirical-measure covariance matrix identities, and strong consistency.
- `ProbabilityTheory.ae_tendsto_bootstrapSampleLaw_finiteMean_sub`, `ProbabilityTheory.ae_tendsto_bootstrapSampleLaw_finiteMean`, `ProbabilityTheory.ae_tendsto_bootstrapSampleLaw_covMatrix`, `ProbabilityTheory.ae_tendsto_bootstrapSampleLaw_covMatrix_sub`: conditional bootstrap weak consistency of resampled means and empirical covariances for almost every sample path.
- `ProbabilityTheory.ae_tendstoInDistribution_bootstrap_finiteMean_multivariateGaussian`, `ProbabilityTheory.ae_tendstoInDistribution_bootstrap_finiteMean_gaussianReal`: Bickel–Freedman–Singh multivariate and scalar bootstrap central limit theorems.

**Sources**: [Bickel & Freedman 1981](https://doi.org/10.1214/aos/1176345637), *Some Asymptotic Theory for the Bootstrap*; [Shao & Tu 1995](https://doi.org/10.1007/978-1-4612-0795-5), *The Jackknife and Bootstrap*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Product Weak Convergence, Moving-Center Delta Method, and Bootstrap Percentile Intervals

`PaperLib.Statistics.Resampling.BootstrapPercentile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/BootstrapPercentile.lean) · 16 public theorems · 0 definitions · 1,296 lines

This module builds on the bootstrap central limit theorem to establish:

1. **Product and block-diagonal Gaussian weak convergence**: joint convergence in distribution on `Measure.prod` and `Measure.pi`, and block-diagonal `ProbabilityTheory.multivariateGaussian` limit theorems for independent finite cohorts.
2. **Moving-center stochastic delta method**: normed-space, multivariate Jacobian, and scalar gradient moving-center delta methods for sequences centered at consistent estimates `θHat n → θ₀` with continuous derivative at `θ₀`, together with the conditional bootstrap delta method.
3. **Bootstrap percentile confidence interval consistency and sharpness witnesses**: automatic `AEMeasurable` regularity of bootstrap quantile endpoints, asymmetric and equal-tailed asymptotic coverage consistency (`Shao & Tu Theorem 4.1(iii)`) under positive asymptotic variance, the zero-variance Dirac sharpness counterexample, and a non-degenerate standard-normal witness.

**Main declarations**

- `ProbabilityTheory.tendstoInDistribution_prod`, `ProbabilityTheory.tendstoInDistribution_pi`, `ProbabilityTheory.posSemidef_fromBlocks_zero`, `ProbabilityTheory.tendstoInDistribution_prod_multivariateGaussian`, `ProbabilityTheory.posSemidef_blockDiagonal'`, `ProbabilityTheory.tendstoInDistribution_pi_multivariateGaussian`: joint distributional convergence of independent sequences and block-diagonal Gaussian product limits.
- `ProbabilityTheory.tendstoInDistribution_smul_sub_moving_center`, `ProbabilityTheory.tendstoInDistribution_delta_moving_center`, `ProbabilityTheory.tendstoInDistribution_delta_moving_center_real`, `ProbabilityTheory.ae_tendstoInDistribution_bootstrap_delta_multivariateGaussian`: moving-center Fréchet and Jacobian delta methods and conditional bootstrap delta method.
- `ProbabilityTheory.aemeasurable_genInvCdf_cdf_bootstrapSampleLaw_map`, `ProbabilityTheory.tendsto_coverage_bootstrap_percentile_Icc_asymmetric`, `ProbabilityTheory.tendsto_coverage_bootstrap_percentile_Icc`, `ProbabilityTheory.coverage_bootstrap_percentile_dirac_zero_eq_one`, `ProbabilityTheory.not_tendsto_coverage_bootstrap_percentile_dirac_zero`, `ProbabilityTheory.exists_bootstrap_clt_delta_and_percentile_witness`: bootstrap quantile measurability, percentile confidence interval consistency, zero-variance Dirac counterexample, and non-degenerate joint witness.

**Sources**: [Bickel & Freedman 1981](https://doi.org/10.1214/aos/1176345637), *Some Asymptotic Theory for the Bootstrap*; [Hall 1992](https://doi.org/10.1007/978-1-4612-4384-7), *The Bootstrap and Edgeworth Expansion*; [Efron & Tibshirani 1994](https://doi.org/10.1201/9780429246593), *An Introduction to the Bootstrap*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Full and Inductive (Split) Conformal Prediction

`PaperLib.Statistics.Resampling.ConformalPrediction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/ConformalPrediction.lean) · 58 public theorems · 7 definitions · 871 lines

Distribution-free finite-sample coverage theory for full (transductive) and inductive (split) conformal prediction under exchangeability, under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsPermSymmetric`, `ProbabilityTheory.fullConformalScore`, `ProbabilityTheory.fullConformalPValue`, `ProbabilityTheory.fullConformalRegion`, `ProbabilityTheory.splitConformalPValue`, `ProbabilityTheory.splitConformalRegion`.
- `ProbabilityTheory.measureReal_mem_fullConformalRegion_{ge_sub_div_natFloor,ge,eq,le}`, `ProbabilityTheory.measureReal_mem_splitConformalRegion_{ge,le}`, `ProbabilityTheory.measureReal_indepFun_mem_splitConformalRegion_{ge,le}`, `ProbabilityTheory.conformalUniformAbsResidual_exact_coverage`, `ProbabilityTheory.exists_not_isPermSymmetric_fullConformal_coverage_lt`.

**Sources**: [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*; [Lei, G’Sell, Rinaldo et al. 2018](https://doi.org/10.1080/01621459.2017.1307116), *Distribution-Free Predictive Inference for Regression*


### Leave-One-Out Cross-Conformal Prediction and the $1 - 2\alpha$ Theorem

`PaperLib.Statistics.Resampling.CrossConformal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/CrossConformal.lean) · 17 public theorems · 5 definitions · 574 lines

This module develops distribution-free finite-sample coverage theory for leave-one-out cross-conformal prediction (Jackknife+ type $1 - 2\alpha$ coverage) via the pairwise leave-two-out tournament inequality under exchangeability. All definitions and theorems are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ProbabilityTheory.looCrossConformalPValue`: leave-one-out cross-conformal $p$-value comparing the leave-one-out score of a candidate response against leave-one-out training residuals.
- `ProbabilityTheory.looCrossConformalRegion`: leave-one-out cross-conformal prediction region at level $\alpha$.
- `ProbabilityTheory.sampleMeanPredictor`: permutation-symmetric response sample-mean predictor on `Fin k → ℝ × ℝ`.

**Main results**

- `ProbabilityTheory.one_div_le_looCrossConformalPValue`, `ProbabilityTheory.looCrossConformalPValue_pos`, `ProbabilityTheory.looCrossConformalPValue_le_one`: unit-interval and $(m + 2)^{-1}$ bounds for the leave-one-out $p$-value.
- `ProbabilityTheory.looCrossConformalRegion_of_nonpos`, `ProbabilityTheory.looCrossConformalRegion_of_one_le`, `ProbabilityTheory.looCrossConformalRegion_anti`: boundary cases and antitonicity of the leave-one-out prediction region.
- `ProbabilityTheory.measureReal_mem_looCrossConformalRegion_ge_sub_div_natFloor`, `ProbabilityTheory.measureReal_mem_looCrossConformalRegion_ge`: finite-sample $1 - \lfloor 2\alpha(m + 2)\rfloor / (m + 2)$ and $1 - 2\alpha$ marginal coverage bounds under any $\mathfrak{S}_{m+2}$-invariant probability measure.
- `ProbabilityTheory.measureReal_mem_looCrossConformalRegion_ge_of_exchangeableFamily`, `ProbabilityTheory.measureReal_mem_looCrossConformalRegion_ge_of_exchangeable`: exchangeable random family and prefix-law coverage corollaries.
- `ProbabilityTheory.isPermSymmetric_sampleMeanPredictor`, `ProbabilityTheory.conformalUniformSampleMean_coverage`: continuous non-vacuity witness on product uniform data establishing both full conformal $1 - \alpha$ and LOO cross-conformal $1 - 2\alpha$ coverage.

**Sources**: [Barber, Candès, Ramdas & Tibshirani 2021](https://doi.org/10.1214/20-aos1965), *Predictive inference with the jackknife+*; [Vovk 2012](https://arxiv.org/abs/1208.0806), *Cross-conformal predictors*; [Vovk, Gammerman & Shafer 2022](https://doi.org/10.1007/978-3-031-06649-8), *Algorithmic Learning in a Random World*


### Gaussian Data Thinning, Conditional Disintegration, and Squared-Gaussian Moments

`PaperLib.Statistics.Resampling.DataThinning.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/DataThinning/Basic.lean) · 40 public theorems · 8 definitions · 1,107 lines

Reusable finite-sample probability theory for Gaussian data thinning (Neufeld, Dharamshi, Gao, and Witten 2024; Dharamshi et al. 2025), conditional disintegrations of independent-noise mechanisms, conditional variance decompositions for equicorrelated and conditionally independent averages, and squared-Gaussian moments and covariances.

**Main declarations**

- `ProbabilityTheory.DataThinning.condDistrib_comp_of_indepFun`, `ProbabilityTheory.DataThinning.condExp_comp_of_indepFun`, `ProbabilityTheory.DataThinning.condVar_comp_of_indepFun`: regular conditional distributions, conditional expectations, and conditional variances for measurable functions of independent random variables.
- `ProbabilityTheory.DataThinning.integral_sub_sq_eq_mean_sub_sq_add_variance`, `ProbabilityTheory.DataThinning.condVar_inv_card_sum_of_pairwise_cov`: bias--variance MSE identity and conditional variance of equicorrelated / conditionally independent averages.
- `ProbabilityTheory.DataThinning.variance_sq_gaussianReal`, `ProbabilityTheory.DataThinning.integral_const_sub_sq_gaussianReal`, `ProbabilityTheory.DataThinning.variance_const_sub_sq_gaussianReal`, `ProbabilityTheory.DataThinning.covariance_sq_of_hasLaw_multivariateGaussian`: second and fourth moments of univariate and multivariate Gaussians and covariance of squared Gaussian coordinates.
- `ProbabilityTheory.DataThinning.indepFun_coord_of_hasLaw_multivariateGaussian_diagonal`, `ProbabilityTheory.DataThinning.indepFun_subtypes_of_hasLaw_multivariateGaussian_diagonal`: coordinatewise and disjoint-block independence for diagonal multivariate Gaussian laws.
- `ProbabilityTheory.DataThinning.thinningBaseMeasure`, `ProbabilityTheory.DataThinning.thinningFull`, `ProbabilityTheory.DataThinning.thinningTrain`, `ProbabilityTheory.DataThinning.thinningTest`, `ProbabilityTheory.DataThinning.condDistrib_thinningTrain`, `ProbabilityTheory.DataThinning.hasLaw_thinningTrain`, `ProbabilityTheory.DataThinning.hasLaw_thinningTest`, `ProbabilityTheory.DataThinning.covariance_thinningTrain_thinningTest`, `ProbabilityTheory.DataThinning.indepFun_thinningTrain_thinningTest`, `ProbabilityTheory.DataThinning.multiAreaThinningMeasure`, `ProbabilityTheory.DataThinning.indepFun_multiAreaTrain_multiAreaTest`: univariate and product-indexed Gaussian data thinning, conditional generative law, marginal Gaussian laws, misspecified-variance covariance formula, and marginal independence.

**Sources**: [Neufeld, Dharamshi, Gao & Witten 2023](https://arxiv.org/abs/2301.07276), *Data thinning for convolution-closed distributions*; [Dharamshi, Neufeld, Motwani et al. 2025](https://doi.org/10.1080/01621459.2024.2353948), *Generalized Data Thinning Using Sufficient Statistics*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Multi-Fold Gaussian Data Thinning and Gaussian Data Fission

`PaperLib.Statistics.Resampling.DataThinning.Multifold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/DataThinning/Multifold.lean) · 39 public theorems · 10 definitions · 987 lines

Multi-fold Gaussian data thinning into `K` marginally independent folds with degenerate conditional multivariate Gaussian law given the fold sum, leave-one-fold-out training sums, residual linear and squared covariances, and Gaussian data fission with its exact linear equivalence to half-split Gaussian data thinning, proved under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.DataThinning.multifoldThinningMeasure`: joint `K`-fold Gaussian thinning law `N_K((θ/K) 1, (d/K) I_K)`.
- `ProbabilityTheory.DataThinning.multifoldSum`, `ProbabilityTheory.DataThinning.multifoldTrain`: fold total `Y = ∑ k, Y^{(k)}` and leave-one-fold-out training sum `Y^{(-k)} = Y - Y^{(k)}`.
- `ProbabilityTheory.DataThinning.centeringMatrix`, `ProbabilityTheory.DataThinning.multifoldCovMatrix`, `ProbabilityTheory.DataThinning.multifoldResidual`: centering projection `C_K = I_K - K⁻¹ 1 1ᵀ`, conditional covariance matrix `(d / K) C_K`, and residual vector.
- `ProbabilityTheory.DataThinning.dataFissionMeasure`, `ProbabilityTheory.DataThinning.dataFissionTrain`, `ProbabilityTheory.DataThinning.dataFissionTest`, `ProbabilityTheory.DataThinning.fissionToThinning`: Gaussian data fission product measure, training/test splits, and affine equivalence map to half-split (`ε = 1 / 2`) data thinning.

**Main results**

- `ProbabilityTheory.DataThinning.hasLaw_sum_mul_multivariateGaussian`: univariate Gaussian law of any linear functional of a multivariate Gaussian random vector.
- `ProbabilityTheory.DataThinning.hasLaw_multifoldFold`, `ProbabilityTheory.DataThinning.iIndepFun_multifoldFolds`, `ProbabilityTheory.DataThinning.hasLaw_multifoldSum`, `ProbabilityTheory.DataThinning.hasLaw_multifoldTrain`, `ProbabilityTheory.DataThinning.indepFun_multifoldTrain_fold`: marginal Gaussian laws and independence properties of multi-fold splits and leave-one-fold-out training totals.
- `ProbabilityTheory.DataThinning.hasLaw_multifoldResidual`, `ProbabilityTheory.DataThinning.indepFun_multifoldSum_multifoldResidual`, `ProbabilityTheory.DataThinning.condDistrib_multifoldFolds`, `ProbabilityTheory.DataThinning.covariance_multifoldResidual`, `ProbabilityTheory.DataThinning.covariance_sq_multifoldResidual`: independence of centered fold residuals from the total, degenerate conditional Gaussian law of the folds given the sum, and negative linear covariance `-d / K^2` vs. positive squared covariance `2 * d^2 / K^4`.
- `ProbabilityTheory.DataThinning.hasLaw_dataFissionTrain`, `ProbabilityTheory.DataThinning.hasLaw_dataFissionTest`, `ProbabilityTheory.DataThinning.covariance_dataFission`, `ProbabilityTheory.DataThinning.condDistrib_dataFission`, `ProbabilityTheory.DataThinning.map_dataFission_eq_thinning_half`: marginal laws, covariance, conditional distribution, and exact pushforward equivalence with half-split Gaussian data thinning.

**Sources**: [Neufeld, Dharamshi, Gao & Witten 2023](https://arxiv.org/abs/2301.07276), *Data thinning for convolution-closed distributions*; [Dharamshi, Neufeld, Motwani et al. 2025](https://doi.org/10.1080/01621459.2024.2353948), *Generalized Data Thinning Using Sufficient Statistics*; [Leiner, Duan, Wasserman & Ramdas 2025](https://doi.org/10.1080/01621459.2023.2270748), *Data Fission: Splitting a Single Data Point*; [García Rasines & Young 2023](https://doi.org/10.1093/biomet/asac070), *Splitting strategies for post-selection inference*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Compact-Group Haar Randomization Tests, Exchangeability, and Orbit Independence

`PaperLib.Statistics.Resampling.HaarRandomization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/HaarRandomization.lean) · 29 public theorems · 1 definitions · 773 lines

Monte Carlo randomization tests, full permutation exchangeability of orbit samples, Type-I error super-uniformity, and the orbit-independence lemma for general measurable group actions and normalized Haar probability measures on compact topological groups.

**Main declarations**

- `ProbabilityTheory.measurable_monteCarloPValue_uncurry_of_measurableSMul₂`, `ProbabilityTheory.haarOrbitSample`, `ProbabilityTheory.haarOrbitSample_def`, `ProbabilityTheory.haarOrbitSample_zero`, `ProbabilityTheory.haarOrbitSample_succ`, `ProbabilityTheory.measurable_haarOrbitSample`: joint measurability of `monteCarloPValue` and the `(B + 1)`-tuple orbit sample `(x, g₀ • x, ..., g_{B-1} • x)` under `[MeasurableSMul₂ G 𝒳]`.
- `ProbabilityTheory.map_rightMul_inv_pi_eq`, `ProbabilityTheory.map_mcSwap_prod_eq_of_isMulRightInvariant`: right-translation invariance of product laws `Q^{\otimes B}` and measure preservation of the Monte Carlo swap map.
- `ProbabilityTheory.map_haarOrbitSample_eq_map_allSmul`, `ProbabilityTheory.map_perm_haarOrbitSample_eq`, `ProbabilityTheory.map_haarOrbitSample_haarProb_eq_map_allSmul`, `ProbabilityTheory.map_perm_haarOrbitSample_haarProb_eq`: full permutation exchangeability of `(X, G₁ • X, ..., G_B • X)` under right-invariant `Q` and `TauCeti.haarProb G`.
- `ProbabilityTheory.measureReal_prod_monteCarloPValue_le_div_natFloor_of_isMulRightInvariant`, `ProbabilityTheory.measureReal_prod_monteCarloPValue_le_of_isMulRightInvariant`, `ProbabilityTheory.measureReal_prod_monteCarloPValue_haarProb_le_div_natFloor`, `ProbabilityTheory.measureReal_prod_monteCarloPValue_haarProb_le`: finite-sample Type-I error bounds at level `α ≥ 0`.
- `ProbabilityTheory.map_pair_smul_prod_eq_of_isGroupInvariantLaw`, `ProbabilityTheory.map_smul_prod_eq_of_isGroupInvariantLaw`, `ProbabilityTheory.indepFun_fst_smul_of_isGroupInvariantLaw`, `ProbabilityTheory.map_comp_smul_prod_eq_of_isGroupInvariantLaw`, `ProbabilityTheory.map_smul_add_smul_prod_eq_of_isGroupInvariantLaw`: the orbit-independence lemma (`G` independent of `G • X`) for any probability measure `Q` on `G` and `G`-invariant `P`.
- Positive witnesses on `ℝ` (`G = ℤˣ`, `P = TauCeti.Probability.rademacherMeasure`, `Q = uniformOn (Set.univ : Set ℤˣ)`) and on `ℂ` (`G = Circle`, `P = stdGaussian ℂ`, `Q = TauCeti.haarProb Circle`), and sharpness counterexamples (`Measure.dirac (1 : ℝ)` under `ℤˣ`) showing that `IsGroupInvariantLaw` cannot be dropped.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Hemerik & Goeman 2018](https://doi.org/10.1007/s11749-017-0571-1), *Exact testing with random permutations*


### Quenouille–Tukey Delete-One Jackknife, Bias Reduction, and Efron–Stein Variance Bounds

`PaperLib.Statistics.Resampling.Jackknife` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/Jackknife.lean) · 52 public theorems · 10 definitions · 979 lines

Formalizes delete-one jackknife operators, Quenouille bias reduction, Tukey pseudo-values, Bessel variance recovery, real/leave-one-out Efron–Stein bounds, and conservative jackknife bounds.

**Main declarations**

- `ProbabilityTheory.jackknifeReplicate`, `ProbabilityTheory.jackknifeMean`, `ProbabilityTheory.jackknifeBias`, `ProbabilityTheory.jackknifeBiasCorrected`, `ProbabilityTheory.jackknifePseudoValue`, `ProbabilityTheory.jackknifeVariance`, `ProbabilityTheory.plugInVariance`: delete-one jackknife operators and sample variances.
- `ProbabilityTheory.variance_pi_le_sum_integral_variance_update`, `ProbabilityTheory.integral_variance_update_eq_half_integral_sq_sub`, `ProbabilityTheory.variance_pi_le_sum_integral_sq_sub_of_update_eq`: real and leave-one-out Efron–Stein bounds on `Measure.pi μ`.
- `ProbabilityTheory.IsSymmetricStatistic`, `ProbabilityTheory.rademacherPairProd`, `ProbabilityTheory.integral_sum_sq_jackknifeReplicate_sub_eq`, `ProbabilityTheory.variance_le_succ_div_mul_integral_jackknifeVariance`, `ProbabilityTheory.variance_jackknifeMean_le_integral_jackknifeVariance`: symmetric jackknife variance bounds and strict upward-bias witness.

**Sources**: [Quenouille 1956](https://doi.org/10.1093/biomet/43.3-4.353), *Notes on Bias in Estimation*; [Efron 1982](https://doi.org/10.1137/1.9781611970319), *The Jackknife, the Bootstrap and Other Resampling Plans*; [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Steele 1986](https://doi.org/10.1214/aos/1176349952), *An Efron-Stein Inequality for Nonsymmetric Statistics*; [Shao & Tu 1995](https://doi.org/10.1007/978-1-4612-0795-5), *The Jackknife and Bootstrap*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Moving Block Bootstrap Laws, Edge Weights, and Conditional Moments

`PaperLib.Statistics.Resampling.MovingBlockBootstrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/MovingBlockBootstrap.lean) · 73 public theorems · 12 definitions · 887 lines

This module formalizes Künsch's moving block bootstrap (MBB) for time-series data: uniform conditional probability laws on block-starting-index draws and $A$-fold independent replications, pushforward conditional statistic laws, block sums and trapezoidal edge weights with exact double-sum identities, the MBB conditional expectation and empirical cumulative distribution function (with monotonicity, $[0, 1]$-bounds, right-continuity, and $\pm\infty$ limits), coordinate independence of resampled blocks, exact conditional first, second, and fourth moments and fourth cumulant of centered block sums, and nontrivial witnesses.

**Main declarations**

- `ProbabilityTheory.MBBDraw`: type `Fin p → Fin (n - l + 1)` of $p$ block starting indices chosen from the $n - l + 1$ overlapping blocks of length $l$.
- `ProbabilityTheory.mbbBlockUnifProb`, `ProbabilityTheory.mbbUnifProb`, `ProbabilityTheory.mbbIterUnifProb`: uniform conditional probability measures on a single block index, on `ProbabilityTheory.MBBDraw n l p`, and on $A$-fold independent MBB draws.
- `ProbabilityTheory.mbbCondLaw`: conditional bootstrap statistic law obtained as the pushforward of `ProbabilityTheory.mbbUnifProb` along a statistic $T$.
- `ProbabilityTheory.mbbBlockIndex`, `ProbabilityTheory.mbbBlockSum`, `ProbabilityTheory.mbbEdgeWeight`: block-relative observation indices, length-$l$ block sums, and trapezoidal edge weights counting how many blocks contain index $j$.
- `ProbabilityTheory.mbbMean`, `ProbabilityTheory.mbbEmpiricalCDF`: the MBB conditional sample mean and conditional empirical cumulative distribution function.
- `ProbabilityTheory.mbbCenteredBlockSum`, `ProbabilityTheory.mbbCenteredSum`: centered block sums and their $p$-block resampled sum.
- `ProbabilityTheory.iIndepFun_mbbDraw_eval`: mutual independence of coordinate block functionals under `ProbabilityTheory.mbbUnifProb`.
- `ProbabilityTheory.integral_mbbCenteredSum`, `ProbabilityTheory.integral_mbbCenteredSum_sq`, `ProbabilityTheory.variance_mbbCenteredSum`, `ProbabilityTheory.integral_mbbCenteredSum_pow_four`, `ProbabilityTheory.mbbCenteredSum_fourth_cumulant`: exact conditional mean, second moment, variance, fourth moment, and fourth cumulant of centered MBB sums.

**Sources**: [Künsch 1989](https://doi.org/10.1214/aos/1176347265), *The Jackknife and the Bootstrap for General Stationary Observations*; [Liu & Singh 1992](https://openalex.org/W200905981), *Moving blocks jackknife and bootstrap capture weak dependence*; [Lahiri 2003](https://doi.org/10.1007/978-1-4757-3803-2), *Resampling Methods for Dependent Data*


### Two-Sample Permutation Statistics, Weight Combinatorics, and Finite-Sample Variance

`PaperLib.Statistics.Resampling.PermutationLimit.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/PermutationLimit/Basic.lean) · 27 public theorems · 3 definitions · 730 lines

Finite-sample definitions and variance identities for the two-sample difference-in-means permutation statistic on `Fin (m + n)`:

1. **Two-sample difference-in-means and permutation weights**: `ProbabilityTheory.twoSampleDiffWeight`, `ProbabilityTheory.twoSampleDiffInMeans`, and `ProbabilityTheory.twoSamplePermCdf`, plus permutation-group symmetry identities for first moments, second moments, pairwise covariances, and block-overlap variances.
2. **Exact finite-sample permutation variance versus observed sampling variance**: For `1 ≤ m`, `1 ≤ n`, `0 < N`, and independent `L²` observations with common mean and group variances `σ₁²` and `σ₀²`, the permutation variance on `(uniformOn Set.univ).prod P` equals `(N / n) * σ₁² + (N / m) * σ₀²` (`ProbabilityTheory.variance_scaledTwoSampleDiffInMeans_perm`), whereas the observed (`π = 1`) sampling variance equals `(N / m) * σ₁² + (N / n) * σ₀²` (`ProbabilityTheory.variance_scaledTwoSampleDiffInMeans_observed`), separated at `N = 3, m = 1, n = 2, σ₁ = 1, σ₀ = 2` (`9 ≠ 13.5`) by `ProbabilityTheory.exists_observedVariance_ne_permVariance`.

**Main declarations**

- `ProbabilityTheory.twoSampleDiffWeight`, `ProbabilityTheory.twoSampleDiffInMeans`, `ProbabilityTheory.twoSamplePermCdf`.
- `ProbabilityTheory.sum_twoSampleDiffWeight`, `ProbabilityTheory.sum_twoSampleDiffWeight_sq`, `ProbabilityTheory.twoSampleDiffWeight_sq_eq`, `ProbabilityTheory.sum_perm_twoSampleDiffWeight`, `ProbabilityTheory.sum_perm_twoSampleDiffWeight_sq`, `ProbabilityTheory.sum_perm_twoSampleDiffWeight_mul`, `ProbabilityTheory.sum_perm_blockOverlap_sq_le`.
- `ProbabilityTheory.variance_scaledTwoSampleDiffInMeans_observed`, `ProbabilityTheory.variance_scaledTwoSampleDiffInMeans_perm`, `ProbabilityTheory.exists_observedVariance_ne_permVariance`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Chung & Romano 2013](https://doi.org/10.1214/13-aos1090), *Exact and asymptotically robust permutation tests*


### Empirical Permutation CDF Convergence (Lehmann–Romano Thm. 15.2.5)

`PaperLib.Statistics.Resampling.PermutationLimit.Limit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/PermutationLimit/Limit.lean) · 2 public theorems · 2 definitions · 1,260 lines

This module proves the asymptotic Gaussian convergence in probability of the two-sample difference-in-means empirical permutation cumulative distribution function under equal group means `μ₁ = μ₀` and nondegenerate variance `0 < σ₁² + σ₀²`:

1. **Pointwise convergence in probability (`ProbabilityTheory.tendstoInMeasure_permCdf_twoSampleDiffInMeans`)**: Using a paired-permutation bivariate characteristic-function argument on `EuclideanSpace ℝ (Fin 2)` together with conditional variance/covariance `L²` concentration, Lévy's continuity theorem, Portmanteau at the continuity rectangle `(-∞, b]²`, and Chebyshev's inequality, `(uniformOn Set.univ).real {π | √(N k) * twoSampleDiffInMeans (m k) (n k) π (fun i ↦ Y k i ω)` `≤ b}` converges in `P k`-probability to `cdf (gaussianReal 0 (Real.toNNReal (σ₁² / p₀ + σ₀² / p₁))) b`.
2. **Uniform Kolmogorov convergence in probability (`ProbabilityTheory.tendsto_measureReal_kolmogorovCdfDist_twoSamplePermCdf`)**: Upgrades pointwise convergence in probability to uniform convergence in Kolmogorov supremum distance via Pólya's finite-grid bound (`ProbabilityTheory.exists_kolmogorovCdfDist_grid_bound`).

**Main declarations**

- `ProbabilityTheory.tendstoInMeasure_permCdf_twoSampleDiffInMeans`.
- `ProbabilityTheory.tendsto_measureReal_kolmogorovCdfDist_twoSamplePermCdf`.

**Sources**: [Hoeffding 1951](https://doi.org/10.1214/aoms/1177729545), *A Combinatorial Central Limit Theorem*; [Hoeffding 1952](https://doi.org/10.1214/aoms/1177729436), *The Large-Sample Power of Tests Based on Permutations of Observations*; [Chung & Romano 2013](https://doi.org/10.1214/13-aos1090), *Exact and asymptotically robust permutation tests*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*


### Two-Sample Difference-in-Means CLT and Normal-Location Likelihood Ratios

`PaperLib.Statistics.Resampling.PermutationLimit.NormalLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/PermutationLimit/NormalLimit.lean) · 5 public theorems · 1 definitions · 426 lines

This module establishes the unconditional two-sample difference-in-means central limit theorem via the Lindeberg–Feller central limit theorem, together with the normal-location quantile calibration and exact log-likelihood ratio identities. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- `PaperLib.ProbabilityTheory.tendstoInDistribution_twoSampleDiffInMeans`: for row-wise independent observations with `IdentDistrib` to `Y₁₀` (mean `μ₁`, variance `σ₁²`) on `i < m k` and to `Y₀₀` (mean `μ₀`, variance `σ₀²`) on `m k ≤ i`, under `N k → ∞`, `m k / N k → p₁ > 0`, and `n k / N k → p₀ > 0`, `√(N k) * (twoSampleDiffInMeans (m k) (n k) 1 (fun i ↦ Y k i ω) - (μ₁ - μ₀))` converges in distribution to `gaussianReal 0 (Real.toNNReal (σ₁² / p₁ + σ₀² / p₀))`.
- `PaperLib.ProbabilityTheory.cdf_gaussianReal_zero_sqrt_mul_stdNormalQuantile`: evaluates `cdf (gaussianReal 0 (Real.toNNReal V)) (√V * stdNormalQuantile p) = p` for `V > 0` and `p ∈ (0, 1)`.
- `PaperLib.ProbabilityTheory.log_gaussianPDFReal_div_gaussianPDFReal`, `PaperLib.ProbabilityTheory.log_gaussianPDFReal_div_gaussianPDFReal_stdNormalQuantile`: exact log-likelihood ratio between `gaussianReal h (Real.toNNReal V)` and `gaussianReal 0 (Real.toNNReal V)` at any real `x` and at `√V * stdNormalQuantile p`.
- `PaperLib.ProbabilityTheory.normalLocation_cdf_and_log_lr_stdNormalQuantile`: combined normal-location quantile calibration and log-likelihood ratio identity.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Chung & Romano 2013](https://doi.org/10.1214/13-aos1090), *Exact and asymptotically robust permutation tests*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Group-Invariant Randomization, Permutation $p$-Values, and Sign-Flip Symmetrization

`PaperLib.Statistics.Resampling.PermutationTest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/PermutationTest.lean) · 66 public theorems · 9 definitions · 1,037 lines

Exact and Monte Carlo group-invariant randomization tests, exchangeable permutation $p$-values, and coordinatewise sign-flip symmetrization:

- `IsGroupInvariantLaw` ($P \circ (g \cdot \cdot)^{-1} = P$), orbit counts `orbitGeCount`, `orbitGtCount`, `orbitEqCount`, discrete `randomizationPValue`, and tie-broken `randomizedPValue`.
- Finite-sample super-uniformity (`measureReal_randomizationPValue_le`) and exact randomized uniformity (`measureReal_prod_randomizedPValue_le`).
- Exchangeable `DomMulAct (Equiv.Perm (Fin n))` permutation tests, `Fin n → ℤˣ` sign-flip tests, and $+1$ Monte Carlo validity (`monteCarloPValue`) versus level-$0$ failure of the unadjusted ratio (`measureReal_prod_unadjusted_monteCarlo_pos_iff`).

**Main declarations**

- `ProbabilityTheory.IsGroupInvariantLaw`, `ProbabilityTheory.orbitGeCount`, `ProbabilityTheory.orbitGtCount`, `ProbabilityTheory.orbitEqCount`, `ProbabilityTheory.randomizationPValue`, `ProbabilityTheory.randomizedPValue`, `ProbabilityTheory.monteCarloPValue`.
- `ProbabilityTheory.measureReal_randomizationPValue_le`, `ProbabilityTheory.measureReal_prod_randomizedPValue_le`, `ProbabilityTheory.measureReal_prod_monteCarloPValue_le`, `ProbabilityTheory.measureReal_prod_unadjusted_monteCarlo_pos_iff`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Hemerik & Goeman 2018](https://doi.org/10.1007/s11749-017-0571-1), *Exact testing with random permutations*


### Poisson Bootstrap Multiplicity Weights, Resolvent Moments, and Large-Sample Concentration

`PaperLib.Statistics.Resampling.PoissonBootstrap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/PoissonBootstrap.lean) · 20 public theorems · 3 definitions · 532 lines

This module formalizes the normalized Poisson bootstrap multiplicity weights $W = N / \mu$ for $N \sim \mathrm{Poisson}(\mu)$, their first two moments and active-sample coverage probability, and the first- and second-order resolvent functionals $$ F_1(\chi, \mu) = \mathbb{E}\!\left[\frac{W}{1 + W \chi}\right], \qquad F_2(\chi, \mu) = \mathbb{E}\!\left[\left(\frac{W}{1 + W \chi}\right)^2\right], $$ together with their integrability, positivity, upper bounds, strict finite-sample Jensen gap $F_1(\chi, \mu)^2 < F_2(\chi, \mu)$ for $\mu > 0$, non-asymptotic concentration rate $|F_1(\chi, \mu) - (1 + \chi)^{-1}| \le \mu^{-1/2}$, and large-sample convergence as $\mu \to \infty$. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `ProbabilityTheory.poissonNormalizedWeight`, `ProbabilityTheory.poissonNormalizedWeight_def`, `ProbabilityTheory.poissonNormalizedWeight_apply`: normalized Poisson bootstrap weight $W(n) = n / \mu$.
- `ProbabilityTheory.poissonResolventF1`, `ProbabilityTheory.poissonResolventF1_def`, `ProbabilityTheory.poissonResolventF2`, `ProbabilityTheory.poissonResolventF2_def`: first- and second-order resolvent expectations $F_1(\chi, \mu)$ and $F_2(\chi, \mu)$ under $\mathrm{Poisson}(\mu)$.

**Main results**

- `ProbabilityTheory.integral_poissonNormalizedWeight`, `ProbabilityTheory.variance_poissonNormalizedWeight`, `ProbabilityTheory.integral_sq_sub_one_poissonNormalizedWeight`: mean $1$ and variance $\mu^{-1}$ of the normalized Poisson bootstrap weight for $\mu > 0$.
- `ProbabilityTheory.poissonMeasure_real_pos_set`, `ProbabilityTheory.expected_unique_poisson_samples`: active-sample probability $\mathbb{P}(N > 0) = 1 - e^{-\mu}$ and expected unique sample fraction $\alpha(1 - e^{-\mu})$.
- `ProbabilityTheory.integrable_poissonResolventF1_integrand`, `ProbabilityTheory.integrable_poissonResolventF2_integrand`, `ProbabilityTheory.poissonResolventF1_pos`, `ProbabilityTheory.poissonResolventF2_pos`, `ProbabilityTheory.poissonResolventF1_le_one`, `ProbabilityTheory.sq_poissonResolventF1_le_poissonResolventF2`, `ProbabilityTheory.sq_poissonResolventF1_lt_poissonResolventF2`: integrability, positivity, unit upper bound, and non-strict/strict Jensen inequalities for $F_1$ and $F_2$.
- `ProbabilityTheory.abs_poissonResolventF1_sub_inv_le`, `ProbabilityTheory.tendsto_poissonResolventF1_atTop`, `ProbabilityTheory.tendsto_poissonResolventF2_atTop`, `ProbabilityTheory.tendsto_poissonResolvent_var_atTop`: quantitative concentration bound and large-sample limits $F_1(\chi, \mu) \to (1 + \chi)^{-1}$, $F_2(\chi, \mu) \to (1 + \chi)^{-2}$, and $F_2(\chi, \mu) - F_1(\chi, \mu)^2 \to 0$ as $\mu \to \infty$.

**Sources**: [Mason & Newton 1992](https://doi.org/10.1214/aos/1176348787), *A Rank Statistics Approach to the Consistency of a General Bootstrap*; [Praestgaard & Wellner 1993](https://doi.org/10.1214/aop/1176989011), *Exchangeably Weighted Bootstraps of the General Empirical Process*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Shao & Tu 1995](https://doi.org/10.1007/978-1-4612-0795-5), *The Jackknife and Bootstrap*


### Stationary Time-Shift Rank Tests and Super-Uniformity Without Exchangeability

`PaperLib.Statistics.Resampling.ShiftRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/ShiftRank.lean) · 37 public theorems · 6 definitions · 527 lines

Finite-sample calibration of symmetric time-shift rank tests on stationary $\mathbb{Z}$-sequences:

- Window-$[-N, N]$ rank counts `shiftRankGeCount` and $p$-values `shiftRankPValueAt`, `shiftRankPValue`, with range bounds, `intCoordShift` equivariance, and measurability.
- Deterministic block-packing bounds `card_filter_shiftRankGeCount_le` and `card_filter_shiftRankPValueAt_le` on `Finset.range (N + 1)`.
- Factor-of-$2$ super-uniformity (`measureReal_shiftRankPValue_le_div`, `measureReal_shiftRankPValue_le_mul`, `measureReal_shiftRankPValue_le_two_mul`), specialized to `MeasurePreserving` maps (pointwise and a.e.) and `IsStationaryIntLaw`.
- $2$-periodic stationary law `intAlternatingLaw` on $\mathbb{Z} \to \mathrm{Bool}$ refuting $\mu(p_N \le u) \le u$ while attaining equality in $\lfloor (2N + 1) u \rfloor / (N + 1)$.

**Main declarations**

- `ProbabilityTheory.shiftRankGeCount`, `ProbabilityTheory.shiftRankPValueAt`, `ProbabilityTheory.shiftRankPValue`.
- `ProbabilityTheory.card_filter_shiftRankGeCount_le`, `ProbabilityTheory.card_filter_shiftRankPValueAt_le`.
- `ProbabilityTheory.measureReal_shiftRankPValue_le_div`, `ProbabilityTheory.measureReal_shiftRankPValue_le_mul`, `ProbabilityTheory.measureReal_shiftRankPValue_le_two_mul`, `ProbabilityTheory.measureReal_shiftRankPValue_le_of_measurePreserving`, `ProbabilityTheory.measureReal_shiftRankPValue_le_of_measurePreserving_ae`, `ProbabilityTheory.measureReal_shiftRankPValue_le_of_isStationaryIntLaw`.
- `ProbabilityTheory.intAlternatingSeq`, `ProbabilityTheory.intOddAlternatingSeq`, `ProbabilityTheory.intAlternatingLaw`, `ProbabilityTheory.isStationaryIntLaw_intAlternatingLaw`, `ProbabilityTheory.measureReal_shiftRankPValue_intAlternatingLaw`, `ProbabilityTheory.exists_nontrivial_isStationaryIntLaw_shiftRankPValue_gt`.

**Sources**: [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Hemerik & Goeman 2018](https://doi.org/10.1007/s11749-017-0571-1), *Exact testing with random permutations*; [Hájek, Šidák & Sen 1999](https://doi.org/10.1016/b978-0-12-642350-1.x5017-6), *Theory of Rank Tests*


### Spatial Block Subsampling, Empirical CDF Uniformity, and Moment Consistency

`PaperLib.Statistics.Resampling.SpatialSubsampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/SpatialSubsampling.lean) · 18 public theorems · 2 definitions · 1,160 lines

This module develops general theory on `[Fintype d]` for overlapping rectangular spatial block subsampling on the integer lattice `d → ℤ`:

1. **Spatial subsampling block offsets and averages**: `spatialSubsamplingOffsets N B` enumerating all integer translates `j` with `0 ≤ j i ≤ N i - B i` so that `j + spatialBox B ⊆ spatialBox N`, exact cardinality `∏ i, (N i - B i + 1)`, asymptotic block-count ratio `(#(spatialSubsamplingOffsets N B) / ∏ i, N i) → 1` under `B i / N i → 0`, and `spatialBlockAverage N B g`.
2. **Block-separation MSE convergence**: general quantitative proximity/separation decomposition bounding `𝔼[(spatialBlockAverage N B g - μ)²]` when blocks with `∀ i, λ N i ≤ |j i - k i|` become asymptotically uncorrelated (`tendsto_integral_spatialBlockAverage_sub_sq`).
3. **Pólya uniform CDF convergence in probability**: `tendsto_prob_sSup_abs_sub_zero_of_monotone` upgrading pointwise convergence in probability of random monotone functions `F_n(ω, ·) : ℝ → [a, b]` toward a continuous monotone limit `Φ` with finite limits at `±∞` directly to uniform supremum convergence in probability via `ProbabilityTheory.exists_monotone_uniform_grid`.
4. **Scheffé truncation-to-moment subsampling consistency**: for any `r : ℕ`, upgrading uniform empirical CDF convergence in probability + uniform `Lʳ` tail tightness of block statistics to convergence in probability of empirical `r`-th moments (`tendsto_prob_spatialBlockAverage_pow_of_uniform_cdf`).

**Main declarations**

- `UnitAddTorus.spatialSubsamplingOffsets`, `UnitAddTorus.mem_spatialSubsamplingOffsets`, `UnitAddTorus.card_spatialSubsamplingOffsets`, `UnitAddTorus.add_mem_spatialBox_of_mem_spatialSubsamplingOffsets`, `UnitAddTorus.tendsto_card_spatialSubsamplingOffsets_div`, `UnitAddTorus.spatialBlockAverage`, `UnitAddTorus.spatialBlockAverage_const`.
- `ProbabilityTheory.card_close_spatialSubsamplingOffsets_le`, `ProbabilityTheory.tendsto_integral_spatialBlockAverage_sub_sq`.
- `ProbabilityTheory.tendsto_prob_sSup_abs_sub_zero_of_monotone`, `ProbabilityTheory.tendsto_prob_sSup_abs_sub_shift_zero_of_uniformContinuous`.
- `ProbabilityTheory.exists_delta_abs_spatialBlockAverage_trunc_pow_sub_le`, `ProbabilityTheory.tendsto_prob_spatialBlockAverage_pow_of_uniform_cdf`.

**Sources**: [Sherman 1996](https://doi.org/10.1111/j.2517-6161.1996.tb02097.x), *Variance Estimation for Statistics Computed from Spatial Lattice Data*; [Politis & Sherman 2001](https://doi.org/10.1111/1467-9868.00284), *Moment Estimation for Statistics from Marked Point Processes*; [Politis, Romano & Wolf 1999](https://doi.org/10.1007/978-1-4612-1554-7), *Subsampling*; [Lahiri 2003](https://doi.org/10.1007/978-1-4757-3803-2), *Resampling Methods for Dependent Data*


### Split-Sample and $K$-Fold Resampling Foundations

`PaperLib.Statistics.Resampling.SplitSample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/SplitSample.lean) · 77 public theorems · 16 definitions · 1,402 lines

Finite-sample resampling schemes based on repeated sample splits and balanced $K$-fold partitions: combinatorial partition predicates, observation inclusion counts and split-sample weights, the asymptotic variance-inflation factor $V_{\bar{M}, K}(\pi)$ with its exact binomial second-moment representation, subsample empirical averages and processes with reindexing identities, and exact one- and two-point inclusion probabilities under uniform without-replacement subsampling.

**Main declarations**

- `ProbabilityTheory.IsBalancedKFoldPartition`, `ProbabilityTheory.IsSingleSampleSplit`, `ProbabilityTheory.IsSplitCollection`: finite balanced $K$-fold partition, single sample split, and unified $(M, K, b)$ split-collection predicates, together with exact fold sizes, uniqueness of fold membership, and total cardinality identities.
- `ProbabilityTheory.splitInclusionCount`, `ProbabilityTheory.splitSampleWeight`, `ProbabilityTheory.splitSampleExactWeight`: observation inclusion counts, nominal and exact split-sample weights, unit-weight reduction for balanced divisible $K$-fold partitions, upper bounds under pairwise-disjoint folds, and sum-of-weights identities.
- `ProbabilityTheory.splitVarianceInflation`, `ProbabilityTheory.splitVarianceInflationNat`, `ProbabilityTheory.binomial_second_moment_eq_splitVarianceInflation`: the variance-inflation factor $V_{\bar{M}, K}(\pi)$, monotonicity in $M$ and $\pi$, finite-sample limit theorem, and exact binomial second-moment identity.
- `ProbabilityTheory.subsampleEmpiricalExpectation`, `ProbabilityTheory.subsampleEmpiricalMean`, `ProbabilityTheory.splitSampleAverage`, `ProbabilityTheory.splitSampleTarget`, `ProbabilityTheory.splitSampleEmpiricalProcess`: subsample empirical averages (bridged to `ProbabilityTheory.empiricalExpectation`), normalized split-sample empirical processes, and weighted-sum reindexing identities.
- `ProbabilityTheory.uniformSubsampleMeasure`, `ProbabilityTheory.isProbabilityMeasure_uniformSubsampleMeasure`, `ProbabilityTheory.uniformSubsampleMeasure_real_mem`, `ProbabilityTheory.uniformSubsampleMeasure_real_mem_inter`: uniform probability measure on size-$b$ subsets and exact one- and two-point inclusion probabilities.
- `ProbabilityTheory.exists_repeatedCrossFitting_splitCollection_witness`, `ProbabilityTheory.exists_repeatedSingleSplit_splitCollection_witness`: non-degenerate balanced $3$-fold and repeated single-split existence witnesses.

**Sources**: [Stone 1974](https://doi.org/10.1111/j.2517-6161.1974.tb00994.x), *Cross-Validatory Choice and Assessment of Statistical Predictions*; [Chernozhukov, Chetverikov, Demirer et al. 2017](https://doi.org/10.1111/ectj.12097), *Double/debiased machine learning for treatment and structural parameters*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Davison & Hinkley 1997](https://doi.org/10.1017/cbo9780511802843), *Bootstrap Methods and their Application*


### Without-Replacement Subsampling, Ordered $U$-Statistics, and Bootstrap--Subsampling Coupling

`PaperLib.Statistics.Resampling.Subsampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/Subsampling.lean) · 37 public theorems · 5 definitions · 916 lines

This module formalizes Politis and Romano's without-replacement subsampling sample and statistic laws over arbitrary finite resample and population index types, Hoeffding's complete ordered $U$-statistics valued in real vector and Banach spaces, sample and kernel permutation invariance, exact finite-sample unbiasedness under product probability laws and $n$-exchangeable sequences, Hoeffding's disjoint-block variance bound, the uniform eventwise collision coupling between without-replacement subsampling and Efron's bootstrap, Politis--Romano subsampling cumulative distribution estimation, and nontrivial separation and variance witnesses on $\mathrm{Fin}\,2 \to \mathbb{R}$.

**Main declarations**

- `ProbabilityTheory.subsampleSampleLaw`: without-replacement subsampling sample law $Q_{\iota, x}^*$ pushing the uniform law on injective selections $k : \iota \to \kappa$ forward along $k \mapsto x \circ k$.
- `ProbabilityTheory.subsampleLaw`: pushforward law $Q_{\iota, T, x}^*$ of a statistic $T : (\iota \to \alpha) \to \beta$ under `ProbabilityTheory.subsampleSampleLaw`.
- `ProbabilityTheory.orderedUStatistic`: complete ordered $U$-statistic $U_\iota(h; x) = |\iota \hookrightarrow \kappa|^{-1} \sum_{e : \iota \hookrightarrow \kappa} h(x \circ e)$ with value $0$ when $\iota \hookrightarrow \kappa$ is empty.
- `ProbabilityTheory.integral_subsampleSampleLaw`, `ProbabilityTheory.integral_subsampleLaw`: conditional subsampling expectation of a strongly measurable functional equals `ProbabilityTheory.orderedUStatistic`.
- `ProbabilityTheory.integral_orderedUStatistic_pi`, `ProbabilityTheory.integral_orderedUStatistic_of_exchangeableAt`: exact finite-sample unbiasedness under product laws $\mu^{\otimes \kappa}$ and $n$-exchangeable processes.
- `ProbabilityTheory.variance_orderedUStatistic_pi_le`: Hoeffding's disjoint-block variance bound $\mathrm{Var}_{\mu^{\otimes n}}(U_{\mathrm{Fin}\,m}(h; \cdot)) \le \mathrm{Var}_{\mu^{\otimes m}}(h) / \lfloor n / m \rfloor$.
- `ProbabilityTheory.abs_measureReal_subsampleLaw_sub_bootstrapLaw_le`: uniform collision coupling $|Q_{\iota, T, x}^*(B) - P_{\iota, T, x}^*(B)| \le \binom{|\iota|}{2} / |\kappa|$.
- `ProbabilityTheory.subsamplingCdf`, `ProbabilityTheory.integral_subsamplingCdf_sub_sq_le`, `ProbabilityTheory.integral_subsamplingCdf_sub_sq_le_one_div_four_mul`: Politis--Romano subsampling empirical distribution estimator and its distribution-free mean-square error bounds.

**Sources**: [Politis & Romano 1994](https://doi.org/10.1214/aos/1176325770), *Large Sample Confidence Regions Based on Subsamples under Minimal Assumptions*; [Hoeffding 1948](https://doi.org/10.1214/aoms/1177730196), *A Class of Statistics with Asymptotically Normal Distribution*; [Politis, Romano & Wolf 1999](https://doi.org/10.1007/978-1-4612-1554-7), *Subsampling*; [Serfling 1980](https://doi.org/10.1002/9780470316481), *Approximation Theorems of Mathematical Statistics*


### Vector Efron–Stein Inequality and Block Resampling

`PaperLib.Statistics.Resampling.VectorEfronStein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Resampling/VectorEfronStein.lean) · 37 public theorems · 6 definitions · 815 lines

Formalizes the vector-valued Efron–Stein inequality in finite-dimensional real inner-product spaces (single-coordinate replacement, symmetric independent-copy, and Euclidean-space forms), disjoint block-partition product measure isomorphisms, the block-resampling vector Efron–Stein inequality, contiguous uniform coordinate blocks, and equality vs. strict-inequality sharpness witnesses under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.blockUpdate`: block coordinate replacement `x[B ↦ y]` on `Fin n → β`.
- `PaperLib.ProbabilityTheory.blockPartitionMeasurableEquiv`: measurable product isomorphism `(Fin n → β) ≃ᵐ ∀ m : Fin M, (B m → β)` induced by a disjoint partition covering `Fin n`.
- `PaperLib.ProbabilityTheory.uniformBlocks`: contiguous uniform block partition of `Fin n` into `⌈(n : ℝ) / k⌉₊` blocks of cardinality at most `k`.
- `PaperLib.ProbabilityTheory.boolLinearVecStat`, `PaperLib.ProbabilityTheory.boolInteractionVecStat`: additive and bilinear vector statistics on `Fin 2 → Bool` into `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- `PaperLib.ProbabilityTheory.integrable_norm_sub_update_sq_prod`, `PaperLib.ProbabilityTheory.integral_norm_sub_integral_sq_pi_le`, `PaperLib.ProbabilityTheory.vector_efronStein_pi`: vector Efron–Stein inequality in a finite-dimensional real inner-product space over `Measure.pi μ`.
- `PaperLib.ProbabilityTheory.integrable_norm_sub_update_copy_sq_prod`, `PaperLib.ProbabilityTheory.integral_norm_sub_update_copy_sq_eq`, `PaperLib.ProbabilityTheory.integral_norm_sub_integral_sq_pi_le_copy`, `PaperLib.ProbabilityTheory.vector_efronStein_pi_copy`: symmetric independent-copy replacement identities and vector Efron–Stein inequality on `(Measure.pi μ).prod (Measure.pi μ)`.
- `PaperLib.ProbabilityTheory.integral_norm_sub_integral_sq_pi_le_euclideanSpace`, `PaperLib.ProbabilityTheory.vector_efronStein_pi_euclideanSpace`, `PaperLib.ProbabilityTheory.integral_norm_sub_integral_sq_pi_le_copy_euclideanSpace`: specializations to `EuclideanSpace ℝ (Fin d)`.
- `PaperLib.ProbabilityTheory.hammingDist_blockUpdate_le_card`, `PaperLib.ProbabilityTheory.measurable_blockUpdate`, `PaperLib.ProbabilityTheory.measurePreserving_blockPartitionMeasurableEquiv`, `PaperLib.ProbabilityTheory.integrable_norm_sub_blockUpdate_sq_prod`, `PaperLib.ProbabilityTheory.integral_norm_sub_integral_sq_le_blockUpdate`: Hamming bound, measurability, measure-preserving block product isomorphism, and block-resampling vector Efron–Stein inequality.
- `PaperLib.ProbabilityTheory.nat_add_sub_one_div_eq_ceil_div`, `PaperLib.ProbabilityTheory.pairwise_disjoint_uniformBlocks`, `PaperLib.ProbabilityTheory.biUnion_uniformBlocks`, `PaperLib.ProbabilityTheory.card_uniformBlocks_le`, `PaperLib.ProbabilityTheory.nonempty_uniformBlocks`: partition and cardinality properties of `uniformBlocks`.
- `PaperLib.ProbabilityTheory.integral_norm_sub_integral_sq_boolLinearVecStat_eq`, `PaperLib.ProbabilityTheory.integral_norm_sub_integral_sq_boolInteractionVecStat_lt`: non-vacuous equality and strict-inequality sharpness witnesses on `Fin 2 → Bool`.

**Sources**: [Efron & Stein 1981](https://doi.org/10.1214/aos/1176345462), *The Jackknife Estimate of Variance*; [Steele 1986](https://doi.org/10.1214/aos/1176349952), *An Efron-Stein Inequality for Nonsymmetric Statistics*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


