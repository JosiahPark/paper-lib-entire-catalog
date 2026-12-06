# Goodness Of Fit

Area `PaperLib.Statistics.GoodnessOfFit` of DeepMind's PaperLib: 22 modules, 651 public theorems, 123 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AndersonDarling` | 14 | Anderson–Darling Goodness-of-Fit Statistic and Karhunen–Loève Convergence |
| `AndersonDarlingCdf` | 2 | Marsaglia–Marsaglia Anderson–Darling CDF Continuity and Equivalence |
| `AndersonDarlingLaplace` | 2 | Marsaglia–Marsaglia Anderson–Darling Laplace Transform |
| `AndersonDarlingSeries` | 24 | Marsaglia–Marsaglia Anderson–Darling Series and Limit Moments |
| `BlockChiSquared` | 20 | Pearson Multinomial Chi-Squared Distribution and Stratified Block Independence |
| `BrierScore` | 75 | Brier Score, Proper Scoring Calibration, Threshold Accuracy, and Paired Order Agreement |
| `ChernoffLehmann` | 2 | Chernoff–Lehmann Counterexample for Ungrouped MLE Pearson Statistics |
| `CompositePearson` | 16 | Composite Pearson Chi-Squared Test and Grouped Cramér Regularity |
| `ContingencyTable` | 62 | $2 \times 2$ Contingency Tables and Tjur's Coefficient of Discrimination |
| `ContinuousCrps` | 33 | Continuous Ranked Probability Score of Real Measures |
| `ContinuousEnergyDistance` | 15 | Measure-Theoretic Energy Distance and Fourier Representation |
| `EnergyScore` | 39 | Multivariate Energy Score and Empirical Energy Distance |
| `KhmaladzeTransform` | 91 | Khmaladze Unitary Transformations and Orthonormal Frame Alignment |
| `McNemar` | 44 | Exact McNemar Paired Binomial Test and Paired Binary Discordant Counts |
| `MultinomialChiSq` | 19 | Multinomial Goodness-of-Fit Statistics, Truncated Chi-Squared Tail Bounds, and Asymptotics |
| `PearsonChiSquared` | 27 | Pearson's Chi-Squared Goodness-of-Fit Statistic and Asymptotic Chi-Squared Theorem |
| `PearsonChiSquared/Basic` | 17 | Pearson Chi-Squared Statistics and Balakrishnan–Wasserman Tail Bounds |
| `PearsonChiSquared/Pitman` | 6 | Pitman Local, Central, and Boundary-Cell Asymptotics for Pearson Chi-Squared Statistics |
| `PearsonChiSquared/Uniform` | 5 | Uniform Multinomial Pearson Chi-Squared Size, Moments, and Power |
| `RankedProbabilityScore` | 43 | Continuous Ranked Probability Score and Empirical Calibration |
| `TumanyanChiSquared` | 10 | Tumanyan's Growing-Cells Chi-Squared Asymptotics |
| `VarianceAccountedFor` | 85 | Variance Accounted For, Weighted Composite VAF Objectives, and Relative Parameter Errors |

### Anderson–Darling Goodness-of-Fit Statistic and Karhunen–Loève Convergence

`PaperLib.Statistics.GoodnessOfFit.AndersonDarling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/AndersonDarling.lean) · 14 public theorems · 6 definitions · 1,313 lines

Flags: 1 formalization caveat

This module defines the one-sample Anderson–Darling goodness-of-fit statistics `Statistics.andersonDarlingUniformStat` and `Statistics.andersonDarlingStat`, proves the probability-integral-transform reduction for atomless probability measures, establishes exact finite-sample unbiasedness `E[A_m^2] = 1`, and proves weak convergence in distribution to the Karhunen–Loève series `Statistics.andersonDarlingLimitRV` via the orthonormal weighted shifted Legendre basis `Statistics.andersonDarlingLegendreBasis`, Bessel's inequality, a uniform `L¹` truncation bound, the multivariate CLT, and Lévy's continuity theorem (all under standard Lean axioms `propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`andersonDarlingUniformStat`, `andersonDarlingUniformStat_def`, `andersonDarlingUniformStat_nonneg`, `andersonDarlingStat`, `andersonDarlingStat_def`, `andersonDarlingStat_nonneg`, `andersonDarlingStat_eq_andersonDarlingUniformStat`, `integral_andersonDarlingStat_fin_eq_one`, `integral_andersonDarlingStat_eq_one`, `andersonDarlingLegendreBasis`, `andersonDarlingLegendreBasis_def`, `andersonDarlingLegendreBasis_apply`, `continuous_andersonDarlingLegendreBasis`, `integral_andersonDarlingLegendreBasis_mul`, `setIntegral_Ioo_andersonDarlingLegendreBasis_mul`, `tendstoInDistribution_andersonDarlingUniformStat`, `tendstoInDistribution_andersonDarlingStat`

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Anderson & Darling 1952](https://doi.org/10.1214/aoms/1177729437), *Asymptotic Theory of Certain "Goodness of Fit" Criteria Based on Stochastic Processes*


### Marsaglia–Marsaglia Anderson–Darling CDF Continuity and Equivalence

`PaperLib.Statistics.GoodnessOfFit.AndersonDarlingCdf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/AndersonDarlingCdf.lean) · 2 public theorems · 0 definitions · 993 lines

This module evaluates the Laplace transform of the Karhunen–Loève limit distribution `andersonDarlingLimitMeasure.map andersonDarlingLimitRV` for $s > 1/8$, deduces equality `cdf (andersonDarlingLimitMeasure.map andersonDarlingLimitRV) x = andersonDarlingAsymptoticCdf x` (`Statistics.cdf_andersonDarlingLimitMeasure_eq`) for all $x \in \mathbb{R}$ via Stone–Weierstrass and right-continuity, and establishes continuity of the asymptotic CDF `Statistics.continuous_andersonDarlingAsymptoticCdf` (all under standard Lean axioms `propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`continuous_andersonDarlingAsymptoticCdf`, `cdf_andersonDarlingLimitMeasure_eq`

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Anderson & Darling 1952](https://doi.org/10.1214/aoms/1177729437), *Asymptotic Theory of Certain "Goodness of Fit" Criteria Based on Stochastic Processes*; [Marsaglia & Marsaglia 2004](https://doi.org/10.18637/jss.v009.i02), *Evaluating the Anderson-Darling Distribution*


### Marsaglia–Marsaglia Anderson–Darling Laplace Transform

`PaperLib.Statistics.GoodnessOfFit.AndersonDarlingLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/AndersonDarlingLaplace.lean) · 2 public theorems · 0 definitions · 737 lines

This module proves the Glasser–Schlömilch exponential substitution integral `Statistics.integral_exp_neg_sq_sub_div_sq` and evaluates the Laplace transform `Statistics.integral_adAsymptoticCdf_laplace` of `Statistics.andersonDarlingAsymptoticCdf` for $s > 1/8$ (all under standard Lean axioms `propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`integral_exp_neg_sq_sub_div_sq`, `integral_adAsymptoticCdf_laplace`

**Sources**: Widder 1941, *The Laplace Transform*; [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Anderson & Darling 1952](https://doi.org/10.1214/aoms/1177729437), *Asymptotic Theory of Certain "Goodness of Fit" Criteria Based on Stochastic Processes*; [Marsaglia & Marsaglia 2004](https://doi.org/10.18637/jss.v009.i02), *Evaluating the Anderson-Darling Distribution*


### Marsaglia–Marsaglia Anderson–Darling Series and Limit Moments

`PaperLib.Statistics.GoodnessOfFit.AndersonDarlingSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/AndersonDarlingSeries.lean) · 24 public theorems · 11 definitions · 558 lines

Flags: 1 formalization caveat

This module defines the Marsaglia–Marsaglia Anderson–Darling asymptotic CDF `Statistics.andersonDarlingAsymptoticCdf` and the Karhunen–Loève limit measure/variable (`Statistics.andersonDarlingLimitMeasure`, `Statistics.andersonDarlingLimitRV`), proves uniform bounds and summability of the Marsaglia–Marsaglia series, and establishes exact first and second moments $\mathbb{E}[A_\infty^2] = 1$ and $\mathrm{Var}(A_\infty^2) = \frac{2}{3}(\pi^2 - 9)$ under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Public declarations** (extracted from source; the module docstring lists none)

`andersonDarlingCdfCoeff`, `andersonDarlingCdfCoeff_def`, `andersonDarlingIntegrand`, `andersonDarlingIntegrand_def`, `andersonDarlingScale`, `andersonDarlingScale_def`, `andersonDarlingTerm`, `andersonDarlingTerm_def`, `andersonDarlingAsymptoticCdf`, `andersonDarlingAsymptoticCdf_def`, `andersonDarlingAsymptoticCdf_of_pos`, `andersonDarlingAsymptoticCdf_of_nonpos`, `andersonDarlingPValueComplement`, `andersonDarlingPValueComplement_def`, `andersonDarlingIntegrand_continuous`, `andersonDarlingIntegrand_exp_le`, `integrableOn_andersonDarlingIntegrand`, `gamma_add_half_div_factorial_le`, `abs_andersonDarlingTerm_le`, `summable_andersonDarlingTerm`, `andersonDarlingLimitMeasure`, `andersonDarlingLimitMeasure_def`, `andersonDarlingLimitRV`, `andersonDarlingLimitRV_def`, `adLimit_map_eval`, `adLimitRV_ae_eq_toReal`, `adLimitENN_ae_lt_top`, `aemeasurable_andersonDarlingLimitRV`, `integrable_andersonDarlingLimitRV`, `memLp_andersonDarlingLimitRV_two`, `integral_andersonDarlingLimitRV_eq_one`, `variance_andersonDarlingLimitRV_eq`

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [Marsaglia & Marsaglia 2004](https://doi.org/10.18637/jss.v009.i02), *Evaluating the Anderson-Darling Distribution*; [Anderson & Darling 1952](https://doi.org/10.1214/aoms/1177729437), *Asymptotic Theory of Certain "Goodness of Fit" Criteria Based on Stochastic Processes*


### Pearson Multinomial Chi-Squared Distribution and Stratified Block Independence

`PaperLib.Statistics.GoodnessOfFit.BlockChiSquared` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/BlockChiSquared.lean) · 20 public theorems · 14 definitions · 968 lines

Flags: 1 formalization caveat

Multinomial covariance matrices, Pearson's chi-squared quadratic form, support cardinality, exact $\chi^2_{k - 1}$ distributional law under centered multinomial Gaussian limits, and block-diagonal independence and degrees-of-freedom additivity across independent strata. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Statistics.multinomialCov`: multinomial covariance matrix $\Sigma(p)_{s, t} = \mathbf{1}_{s = t} p_s - p_s p_t$.
- `Statistics.pearsonQuadraticForm`: Pearson chi-squared quadratic form $Q_p(x) = \sum_t x_t^2 / p_t$ on `EuclideanSpace ℝ T`.
- `Statistics.multinomialSupportCard`: strictly positive cell support cardinality $|\{t : p_t > 0\}|$.
- `Statistics.blockMultinomialCov`: block-diagonal multinomial covariance matrix across independent strata `B`.

**Main results**

- `Statistics.isSymm_multinomialCov`, `Statistics.posSemidef_multinomialCov`, `Statistics.one_le_multinomialSupportCard`: symmetry, positive semidefiniteness on the probability simplex, and positive support lower bound $1 \le |\{t : p_t > 0\}|$.
- `Statistics.pearsonQuadraticForm_zero`, `Statistics.pearsonQuadraticForm_nonneg`, `Statistics.continuous_pearsonQuadraticForm`: basic regularity and nonnegativity of $Q_p$.
- `Statistics.isSymm_blockMultinomialCov`, `Statistics.posSemidef_blockMultinomialCov`: symmetry and positive semidefiniteness of the stratified block-diagonal multinomial covariance matrix.
- `Statistics.map_pearsonQuadraticForm_multivariateGaussian`, `Statistics.hasLaw_pearsonQuadraticForm_multivariateGaussian`: Pearson's theorem identifying the law of `pearsonQuadraticForm p (Z ω)` with `chiSquaredMeasure (multinomialSupportCard p - 1)` for `Z ~ multivariateGaussian 0 (multinomialCov p)`.
- `Statistics.iIndepFun_pearsonQuadraticForm_blockDiag`, `Statistics.hasLaw_block_pearsonQuadraticForm_blockDiag`, `Statistics.hasLaw_sum_pearsonQuadraticForm_blockDiag`: mutual independence, marginal chi-squared laws, and summed chi-squared law with $\sum_b |\mathrm{supp}(p_b)| - |B|$ degrees of freedom across stratified blocks.

**Sources**: [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Pearson 1900](https://doi.org/10.1080/14786440009463897), *X. On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling*


### Brier Score, Proper Scoring Calibration, Threshold Accuracy, and Paired Order Agreement

`PaperLib.Statistics.GoodnessOfFit.BrierScore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/BrierScore.lean) · 75 public theorems · 7 definitions · 746 lines

Flags: 4 formalization caveats

Finite-sample Brier score over `s : Finset ι`, strict properness and the Murphy calibration--uncertainty decomposition for expected binary Brier scores, binary threshold classification bridged to `ProbabilityTheory.classificationAccuracy` (including equal-accuracy Brier separation and the $1/4$ error-rate bound), and paired-comparison order agreement with deterministic and stochastic $50\%$ Option-1 baselines.

**Main declarations**

- `Statistics.brierScore`, `Statistics.brierScore_le_one`, `Statistics.brierScore_eq_zero_iff`, `Statistics.brierScore_pos_iff`, `Statistics.brierScore_eq_residualSumSquares_div`: finite-sample Brier score, unit-interval bound, zero/positivity criteria, symmetry, bijection invariance, and bridge to `Statistics.residualSumSquares`.
- `Statistics.expectedBinaryBrier`, `Statistics.expectedBinaryBrier_eq_add_sq`, `Statistics.expectedBinaryBrier_self_le`, `Statistics.expectedBinaryBrier_eq_self_iff`, `Statistics.expectedBinaryBrier_strict_proper`, `Statistics.weightedExpectedBrier`, `Statistics.weightedExpectedBrier_eq_uncertainty_add_calibration`, `Statistics.weightedExpectedBrier_eq_self_iff`, `Statistics.weightedExpectedBrier_strict_proper`, `Statistics.brierScore_eq_weightedExpectedBrier_of_binary`: expected binary quadratic score, Murphy uncertainty--calibration decomposition, strict properness, and binary finite-sample link.
- `Statistics.thresholdPred`, `Statistics.classificationAccuracy_thresholdPred_eq`, `Statistics.classificationAccuracy_thresholdPred_congr`, `Statistics.classificationErrorRate_thresholdPred_half_le_four_mul_brierScore`, `Statistics.one_sub_four_mul_brierScore_le_classificationAccuracy_thresholdPred`: threshold classifier $\mathbf{1}\{p_i \ge \tau\}$, bridge to `ProbabilityTheory.classificationAccuracy` and `ProbabilityTheory.classificationErrorRate`, threshold invariance, and error-rate bound.
- `Statistics.orderAgreement`, `Statistics.orderAgreement_eq_classificationAccuracy`, `Statistics.orderAgreement_eq_one_iff`, `Statistics.orderAgreement_eq_zero_iff_disjoint`, `Statistics.pairedOptionOneRate`, `Statistics.pairedOptionOneRate_eq_average`, `Statistics.pairedOptionOneRate_eq_half_of_orderInvariant`, `Statistics.expectedOptionOneRate`, `Statistics.expectedOptionOneRate_eq_half_of_orderInvariant`, `Statistics.expectedOptionOneRate_eq_half_add_bias`: paired order agreement, bridge to `ProbabilityTheory.classificationAccuracy`, deterministic and stochastic $50\%$ Option-1 baselines, and constant-bias shift identity.
- `Statistics.exists_nontrivial_brierScore_bounds`, `Statistics.exists_nontrivial_expectedBinaryBrier_strict_min`, `Statistics.exists_nontrivial_equal_accuracy_brier_separation`, `Statistics.exists_nontrivial_orderAgreement_zero_and_one`: `[Nontrivial]` witnesses on `Fin 2` and `ℝ`.

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*; [Murphy 1973](https://doi.org/10.1175/1520-0450(1973)012<0595:anvpot>2.0.co;2), *A New Vector Partition of the Probability Score*


### Chernoff–Lehmann Counterexample for Ungrouped MLE Pearson Statistics

`PaperLib.Statistics.GoodnessOfFit.ChernoffLehmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/ChernoffLehmann.lean) · 2 public theorems · 0 definitions · 985 lines

Counterexample of Chernoff and Lehmann (1954) showing that substituting the ungrouped sample-mean MLE $\hat{\mu}_m = \bar{X}_m$ into `Statistics.pearsonChiSquaredStat` for a $3$-cell Gaussian location model yields a weighted $\chi^2$ mixture $Z_1^2 + \lambda_2 Z_2^2$ with $\lambda_2 \in (0, 1)$ rather than `chiSquaredMeasure 1`, together with an active grouped-MLE $\chi^2_1$ witness, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), corresponding:

1. `\label{thm:chernoff_lehmann_counterexample}`: `Statistics.not_tendstoInDistribution_pearsonChiSquaredStat_ungroupedMLE`.
2. `\label{thm:grouped_mle_witness}`: `Statistics.exists_groupedMLE_pearsonChiSquared_witness`.

**Public declarations** (extracted from source; the module docstring lists none)

`not_tendstoInDistribution_pearsonChiSquaredStat_ungroupedMLE`, `exists_groupedMLE_pearsonChiSquared_witness`

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Chernoff & Lehmann 1954](https://doi.org/10.1214/aoms/1177728726), *The Use of Maximum Likelihood Estimates in $\chi^2$ Tests for Goodness of Fit*


### Composite Pearson Chi-Squared Test and Grouped Cramér Regularity

`PaperLib.Statistics.GoodnessOfFit.CompositePearson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/CompositePearson.lean) · 16 public theorems · 4 definitions · 1,310 lines

Flags: 2 formalization caveats

Asymptotic distribution theory of `Statistics.pearsonChiSquaredStat` under composite parametric null hypotheses under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), corresponding:

1. `\label{def:grouped_fisher_info}`: `Statistics.groupedScoreMatrix`, `Statistics.groupedFisherMatrix`, `Statistics.standardizedCellResidual`, `Statistics.groupedScoreMatrix_def`, `Statistics.groupedScoreMatrix_apply`, `Statistics.groupedFisherMatrix_def`, `Statistics.groupedFisherMatrix_apply`, `Statistics.isSymm_groupedFisherMatrix`, `Statistics.posSemidef_groupedFisherMatrix`, `Statistics.standardizedCellResidual_def`, `Statistics.standardizedCellResidual_apply`, `Statistics.norm_sq_standardizedCellResidual`.
2. `\label{lem:orthog_diag_gaussian_norm_sq}`: `Statistics.map_norm_sq_multivariateGaussian_of_orthog_diag`, `Statistics.tendsto_measureReal_plugInResidual_sub_lin`, `Statistics.tendstoInDistribution_pearsonChiSquaredStat_of_plugInResidual`.
3. `\label{thm:fisher_cramer_chi_squared}`: `Statistics.tendstoInDistribution_pearsonChiSquaredStat_groupedMLE`.
4. `\label{thm:grouped_cramer_mle}`: `Statistics.isCramerRegularDensity_groupedMultinomial`, `Statistics.exists_consistent_groupedMLE`, `Statistics.tendstoInDistribution_pearsonChiSquaredStat_groupedScoreRoot`.

**Public declarations** (extracted from source; the module docstring lists none)

`groupedScoreMatrix`, `groupedScoreMatrix_def`, `groupedScoreMatrix_apply`, `groupedFisherMatrix`, `groupedFisherMatrix_def`, `groupedFisherMatrix_apply`, `isSymm_groupedFisherMatrix`, `posSemidef_groupedFisherMatrix`, `standardizedCellResidual`, `standardizedCellResidual_def`, `standardizedCellResidual_apply`, `norm_sq_standardizedCellResidual`, `map_norm_sq_multivariateGaussian_of_orthog_diag`, `tendsto_measureReal_plugInResidual_sub_lin`, `tendstoInDistribution_pearsonChiSquaredStat_of_plugInResidual`, `tendstoInDistribution_pearsonChiSquaredStat_groupedMLE`, `isCramerRegularDensity_groupedMultinomial`, `tendstoInDistribution_pearsonChiSquaredStat_groupedScoreRoot`, `exists_consistent_groupedMLE`

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Chernoff & Lehmann 1954](https://doi.org/10.1214/aoms/1177728726), *The Use of Maximum Likelihood Estimates in $\chi^2$ Tests for Goodness of Fit*


### $2 \times 2$ Contingency Tables and Tjur's Coefficient of Discrimination

`PaperLib.Statistics.GoodnessOfFit.ContingencyTable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/ContingencyTable.lean) · 62 public theorems · 16 definitions · 522 lines

Flags: 7 formalization caveats

This file defines $2 \times 2$ contingency tables with real-valued cell counts, marginal and cell frequencies, epidemiological risk measures (risk in the exposed and unexposed groups, risk difference, relative risk, and odds ratio), and Cornfield's identity relating relative risk and odds ratio. It also defines Tjur's coefficient of discrimination (Tjur 2009) for binary outcome probabilities over finite populations, together with the total-variance decomposition into within-unit and between-unit variance and its $[0, 1]$ range bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`ContingencyTable`, `totalCount`, `totalCount_def`, `totalCount_apply`, `freq01`, `freq01_def`, `freq01_apply`, `freq11`, `freq11_def`, `freq11_apply`, `freq00`, `freq00_def`, `freq00_apply`, `freq10`, `freq10_def`, `freq10_apply`, `probExposure`, `probExposure_def`, `probExposure_apply`, `probOutcome`, `probOutcome_def`, `probOutcome_apply`, `riskExposed`, `riskExposed_def`, `riskExposed_apply`, `riskUnexposed`, `riskUnexposed_def`, `riskUnexposed_apply`, `riskDifference`, `riskDifference_def`, `riskDifference_apply`, `relativeRisk`, `relativeRisk_def`, `relativeRisk_apply`, `oddsRatio`, `oddsRatio_def`, `oddsRatio_apply`, `sum_freqs_eq_one`, `probExposure_eq_freq10_add_freq11`, `probOutcome_eq_freq01_add_freq11` …

**Sources**: [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Cornfield 1951](https://doi.org/10.1093/jnci/11.6.1269), *A Method of Estimating Comparative Rates from Clinical Data. Applications to Cancer of the Lung, Breast, and Cervix*; [Tjur 2009](https://doi.org/10.1198/tast.2009.08210), *Coefficients of Determination in Logistic Regression Models—A New Proposal: The Coefficient of Discrimination*


### Continuous Ranked Probability Score of Real Measures

`PaperLib.Statistics.GoodnessOfFit.ContinuousCrps` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/ContinuousCrps.lean) · 33 public theorems · 3 definitions · 1,043 lines

Flags: 1 formalization caveat

Measure-theoretic Continuous Ranked Probability Score ($\mathrm{CRPS}$) for Borel measures on $\mathbb{R}$, bridging finite-sample `Statistics.ensembleCrps` via the empirical probability measure, establishing CDF tail-integral layer-cake identities, the Cram\'er--Gneiting--Raftery energy representation, the general midpoint-CDF expectation identity (and its atomless specialization), nonnegative-support formulas, affine equivariance, strict properness on integrable real probability laws, closed-form evaluation for the exponential law, and an atomless sharpness counterexample at `Measure.dirac 1`.

**Main declarations**

- `Statistics.crps`, `Statistics.crps_nonneg`, `Statistics.crps_dirac`, `Statistics.crps_eq_zero_iff`: measure-theoretic Continuous Ranked Probability Score $\int_{\mathbb{R}} (F_\mu(x) - \mathbf{1}_{[y, \infty)}(x))^2 \,\mathrm{d}x$, nonnegativity, exact Dirac evaluation $|x - y|$, and zero characterization for integrable probability laws.
- `Statistics.empiricalMeasure`, `Statistics.isProbabilityMeasure_empiricalMeasure`, `Statistics.cdf_empiricalMeasure`, `Statistics.crps_empiricalMeasure_eq_ensembleCrps`: finite-sample empirical probability measure and exact bridge identifying `Statistics.crps` on `Statistics.empiricalMeasure` with `Statistics.ensembleCrps`.
- `Statistics.integrableOn_cdf_Iic`, `Statistics.integral_cdf_Iic`, `Statistics.integrableOn_one_sub_cdf_Ioi`, `Statistics.integral_one_sub_cdf_Ioi`, `Statistics.integrable_sq_cdf_sub_indicator`: tail integrability and layer-cake expectation identities on $(-\infty, y]$ and $(y, \infty)$, together with global $L^2(\mathbb{R})$ integrability of the CDF discrepancy.
- `Statistics.midCdf`, `Statistics.midCdf_eq_cdf_of_nullSingletonClass`, `Statistics.crps_eq_integral_abs_sub_half_integral_prod`, `Statistics.crps_eq_expectation_sub_midCdf`, `Statistics.crps_eq_expectation_sub`, `Statistics.crps_eq_expectation_add_sub`: Cram\'er--Gneiting--Raftery energy identity for all integrable probability laws, midpoint-CDF expectation formula without atomlessness, and standard atomless expectation identities under `[NullSingletonClass μ]`.
- `Statistics.integral_crps_sub_self_eq_integral_sq_cdf_sub`, `Statistics.integral_crps_self_le`, `Statistics.integral_crps_strict_proper`: expected excess CRPS equals the integrated squared CDF distance $\int_{\mathbb{R}} (F_\mu(x) - F_\nu(x))^2 \,\mathrm{d}x$, establishing strict properness of $\mathrm{CRPS}$.
- `Statistics.integral_abs_sub_eq_of_measure_Iio_eq_zero`, `Statistics.crps_of_measure_Iio_eq_zero_of_nonpos`, `Statistics.crps_add_const`, `Statistics.crps_neg`, `Statistics.crps_mul_const`: nonnegative-support identities and translation, reflection, and scale equivariance.
- `Statistics.crps_expMeasure`, `Statistics.crps_expMeasure_one_zero`, `Statistics.exists_crps_ne_expectation_sub_dirac`: closed-form exponential CRPS and sharpness witness showing `[NullSingletonClass μ]` cannot be dropped from `Statistics.crps_eq_expectation_sub`.

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Matheson & Winkler 1976](https://doi.org/10.1287/mnsc.22.10.1087), *Scoring Rules for Continuous Probability Distributions*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*


### Measure-Theoretic Energy Distance and Fourier Representation

`PaperLib.Statistics.GoodnessOfFit.ContinuousEnergyDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/ContinuousEnergyDistance.lean) · 15 public theorems · 1 definitions · 892 lines

Measure-theoretic squared Energy Distance on seminormed spaces, exact bridge to empirical ensembles via `TauCeti.Probability.empiricalMeasureOfFintype`, Székely--Rizzo's Proposition 1 Fourier representation on `EuclideanSpace ℝ (Fin d)` proved via Gamma--Gaussian--Tonelli reductions without polar coordinates, unconditional nonnegativity, exact equality characterization $\mathcal{E}^2(\mu, \nu) = 0 \iff \mu = \nu$, and concrete non-degenerate witnesses.

**Main declarations and source correspondence (`ContinuousEnergyDistance.tex`)**

- `\label{def:st-gof-continuous-energy-distance-measure}`: `Statistics.measureEnergyDistanceSq`, `Statistics.measureEnergyDistanceSq_def`.
- `\label{prop:st-gof-continuous-energy-distance-basic}`: `Statistics.measureEnergyDistanceSq_self`, `Statistics.measureEnergyDistanceSq_symm`, `Statistics.integrable_norm_sub_prod`, `Statistics.measureEnergyDistanceSq_eq_integral_integral`, `Statistics.measureEnergyDistanceSq_dirac_dirac`, `Statistics.measureEnergyDistanceSq_empiricalMeasureOfFintype`.
- `\label{lem:st-gof-continuous-energy-distance-kernel}`: `Statistics.integrable_one_sub_cos_inner_div_norm_pow`, `Statistics.integral_one_sub_cos_inner_div_norm_pow`.
- `\label{thm:st-gof-continuous-energy-distance-fourier}`: `Statistics.integrable_norm_sub_charFun_div_norm_pow`, `Statistics.measureEnergyDistanceSq_eq_fourier`.
- `\label{thm:st-gof-continuous-energy-distance-metric}`: `Statistics.measureEnergyDistanceSq_nonneg`, `Statistics.measureEnergyDistanceSq_eq_zero_iff`.
- `\label{rem:st-gof-continuous-energy-distance-witnesses}`: `Statistics.exists_nontrivial_measureEnergyDistanceSq_dirac`, `Statistics.exists_nontrivial_measureEnergyDistanceSq_empirical`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Székely & Rizzo 2013](https://doi.org/10.1016/j.jspi.2013.03.018), *Energy statistics: A class of statistics based on distances*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*


### Multivariate Energy Score and Empirical Energy Distance

`PaperLib.Statistics.GoodnessOfFit.EnergyScore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/EnergyScore.lean) · 39 public theorems · 3 definitions · 966 lines

Flags: 3 formalization caveats

Finite-ensemble Energy Score on seminormed spaces, its exact 1D reduction to `Statistics.ensembleCrps`, its sharp norm-error lower bound and zero characterization on any normed space, and empirical squared Energy Distance with conditional negative definiteness of the Euclidean norm and strict properness on `EuclideanSpace ℝ (Fin d)` (Gneiting--Raftery, Székely--Rizzo).

**Main declarations**

- `Statistics.ensembleEnergyScore`, `Statistics.meanEnsembleEnergyScore`: finite-ensemble Energy Score $|s|^{-1} \sum_{i \in s} \|x - u_i\| - (2|s|^2)^{-1} \sum_{i \in s} \sum_{j \in s} \|u_i - u_j\|$ and grid-averaged ensemble Energy Score on any seminormed additive commutative group.
- `Statistics.ensembleEnergyScore_singleton`, `Statistics.ensembleEnergyScore_const`, `Statistics.ensembleEnergyScore_add_const`, `Statistics.ensembleEnergyScore_neg`, `Statistics.ensembleEnergyScore_smul`, `Statistics.ensembleEnergyScore_isometry`, `Statistics.ensembleEnergyScore_map_equiv`, `Statistics.ensembleEnergyScore_comp_equiv`, `Statistics.ensembleEnergyScore_le_meanNormError`, `Statistics.ensembleEnergyScore_eq_meanNormError_iff`: algebraic reductions, translation, reflection, scaling, isometry, and bijection equivariance, and spread comparison against the mean member norm error.
- `Statistics.ensembleEnergyScore_real_eq_ensembleCrps`, `Statistics.meanEnsembleEnergyScore_real_eq_meanEnsembleCrps`: exact 1D bridge identifying the real Energy Score with `Statistics.ensembleCrps` and `Statistics.meanEnsembleCrps`.
- `Statistics.div_sq_sum_norm_le_ensembleEnergyScore`, `Statistics.ensembleEnergyScore_nonneg`, `Statistics.ensembleEnergyScore_eq_zero_iff`, `Statistics.meanEnsembleEnergyScore_nonneg`, `Statistics.meanEnsembleEnergyScore_eq_zero_iff`: sharp triangle-inequality lower bound $|s|^{-2} \sum_{i \in s} \|x - u_i\| \le \mathrm{ES}_s(u, x)$, unconditional nonnegativity, and exact zero characterizations on any normed space.
- `Statistics.energyDistanceSq`, `Statistics.energyDistanceSq_symm`, `Statistics.energyDistanceSq_self`, `Statistics.energyDistanceSq_singleton_right`, `Statistics.mean_ensembleEnergyScore_sub_self_eq_half_energyDistanceSq`: empirical squared Energy Distance between two finite ensembles and the exact excess Energy Score identity.
- `Statistics.sum_mul_norm_sub_nonpos`, `Statistics.sum_mul_norm_sub_eq_zero_iff`: conditional negative definiteness of the Euclidean norm on `EuclideanSpace ℝ (Fin d)` and its exact equality characterization via aggregated point weights.
- `Statistics.energyDistanceSq_nonneg`, `Statistics.energyDistanceSq_eq_zero_iff`, `Statistics.mean_ensembleEnergyScore_self_le`, `Statistics.mean_ensembleEnergyScore_eq_self_iff`, `Statistics.mean_ensembleEnergyScore_strict_proper`: nonnegativity and zero-mass characterization of empirical Energy Distance, together with properness and strict properness of the Energy Score on `EuclideanSpace ℝ (Fin d)`.
- `Statistics.exists_nontrivial_ensembleEnergyScore_diversity_improvement`, `Statistics.exists_nontrivial_energyDistanceSq_pos`: nontrivial witnesses on `EuclideanSpace ℝ (Fin 2)` demonstrating diversity improvement over a collapsed mean forecast and strict properness separation between distinct empirical ensembles.

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*; [Székely & Rizzo 2013](https://doi.org/10.1016/j.jspi.2013.03.018), *Energy statistics: A class of statistics based on distances*


### Khmaladze Unitary Transformations and Orthonormal Frame Alignment

`PaperLib.Statistics.GoodnessOfFit.KhmaladzeTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/KhmaladzeTransform.lean) · 91 public theorems · 15 definitions · 955 lines

Hilbert-space geometry of Householder vector swaps, iterated orthonormal frame alignment, orthogonal residual intertwining, and the Khmaladze-2 unitary transformation between $L^2$ spaces of mutually absolutely continuous probability laws, following E. Khmaladze (2016), *Unitary transformations, empirical processes and distribution free testing*, Bernoulli 22(1), 563–588.

**Main declarations**

- `Statistics.unitarySwap`, `Statistics.unitarySwap_apply_left`, `Statistics.unitarySwap_apply_eq_sub_of_norm_one`: self-adjoint involutive reflection across $(\mathbb{R}(u - v))^\perp$ swapping equal-norm vectors with explicit Householder formula.
- `Statistics.frameAlign`, `Statistics.alignedSourceVec`, `Statistics.frameAlign_apply_source`, `Statistics.frameAlign_apply_of_orthogonal`: iterated Householder orthonormal frame alignment.
- `Statistics.orthResidual`, `Statistics.frameAlign_orthResidual`, `Statistics.exists_orthonormal_naive_swap_failure`: orthogonal residual operator, unitary intertwining, and $\mathbb{R}^2$ naive-composition counterexample.
- `MeasureTheory.constOneL2`, `MeasureTheory.rnSqrtIso`, `MeasureTheory.coeFn_rnSqrtIso_withDensity_ofReal`: constant-one $L^2$ element and Radon–Nikodym square-root isometry $L^2(F) \simeq_{\ell_i} L^2(G)$.
- `MeasureTheory.likelihoodRootLp`, `MeasureTheory.khmaladzeCenterOp`, `MeasureTheory.khmaladzeMeanZeroIso`: root-likelihood element and mean-centering Khmaladze reflection transporting $L^2_0(F)$ onto $L^2_0(G)$.
- `MeasureTheory.khmaladze2Iso`, `MeasureTheory.khmaladze2ZeroMeanIso`, `MeasureTheory.khmaladze2BasisLp`, `MeasureTheory.khmaladze2BasisZeroMean`, `MeasureTheory.zeroMeanBasisAugmentConstOne`, `MeasureTheory.khmaladze2AugmentedBasis`: score-aligning Khmaladze-2 unitary equivalence and Hilbert basis transport.

**Sources**: [Shorack & Wellner 2009](https://doi.org/10.1137/1.9780898719017), *Empirical Processes with Applications to Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Khmaladze 2015](https://doi.org/10.3150/14-bej668), *Unitary transformations, empirical processes and distribution free testing*; [Khmaladze 1982](https://doi.org/10.1137/1126027), *Martingale Approach in the Theory of Goodness-of-Fit Tests*


### Exact McNemar Paired Binomial Test and Paired Binary Discordant Counts

`PaperLib.Statistics.GoodnessOfFit.McNemar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/McNemar.lean) · 44 public theorems · 5 definitions · 627 lines

This module develops paired binary discordant counts over an arbitrary finite sample index set `ι` and bridges their signed difference to `ProbabilityTheory.classificationAccuracy`, together with the exact two-sided McNemar paired binomial test on discordant cell counts `(b, c)`.

**Main definitions**

- `Statistics.discordantLeftCount`, `Statistics.discordantRightCount`, `Statistics.discordantTotalCount`: left-, right-, and total discordant counts for paired binary predictors `pred₁ pred₂ : ι → Bool`.
- `Statistics.exactMcNemarOneSidedProb`: exact one-sided symmetric binomial lower-tail probability $\mathbb{P}(X \le \min(b, c))$ for $X \sim \mathrm{Bin}(b + c, 1 / 2)$.
- `Statistics.exactMcNemarPValue`: exact two-sided McNemar $p$-value $\min(1, 2\,\mathbb{P}(X \le \min(b, c)))$.

**Main results**

- `Statistics.discordantRightCount_eq_discordantLeftCount_swap`, `Statistics.discordantTotalCount_comm`, `Statistics.discordantTotalCount_eq_card_ne`, `Statistics.discordantTotalCount_le_card`, `Statistics.discordantTotalCount_eq_zero_iff`, `Statistics.discordantTotalCount_comp_equiv`: swap symmetry, disagreement cardinality, sample size bound, vanishing criterion, and bijection invariance for paired discordant counts.
- `Statistics.card_filter_true_sub_eq_discordant_sub`, `Statistics.classificationAccuracy_sub_mul_card_eq_discordant_sub`, `Statistics.classificationAccuracy_sub_eq_discordant_sub_div`: net positive count difference and empirical `ProbabilityTheory.classificationAccuracy` difference bridge.
- `Statistics.exactMcNemarOneSidedProb_eq_sum`, `Statistics.exactMcNemarPValue_eq_min_sum`, `Statistics.exactMcNemarOneSidedProb_eq_regularizedIncompleteBeta`, `Statistics.exactMcNemarPValue_eq_min_regularizedIncompleteBeta`, `Statistics.exactMcNemarPValue_eq_two_mul_of_ne`, `Statistics.exactMcNemarPValue_eq_binomial_union`: finite binomial sum, regularized incomplete-beta representation via `TauCeti.regularizedIncompleteBeta`, and two-sided symmetric binomial tail union for `b ≠ c`.
- `Statistics.exactMcNemarOneSidedProb_pos`, `Statistics.exactMcNemarPValue_pos`, `Statistics.exactMcNemarOneSidedProb_self`, `Statistics.exactMcNemarPValue_self`, `Statistics.exactMcNemarPValue_eq_one_iff`, `Statistics.exactMcNemarPValue_lt_one_iff`, `Statistics.exactMcNemarPValue_zero_right`, `Statistics.exactMcNemarPValue_zero_left`, `Statistics.exactMcNemarPValue_mono_of_add_eq`: strict positivity, diagonal closed forms, exact unit-$p$-value characterization, zero-other-discordant closed forms, and monotonicity at fixed total discordance.

**Sources**: [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [McNemar 1947](https://doi.org/10.1007/bf02295996), *Note on the Sampling Error of the Difference Between Correlated Proportions or Percentages*


### Multinomial Goodness-of-Fit Statistics, Truncated Chi-Squared Tail Bounds, and Asymptotics

`PaperLib.Statistics.GoodnessOfFit.MultinomialChiSq` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/MultinomialChiSq.lean) · 19 public theorems · 7 definitions · 1,288 lines

Flags: 2 formalization caveats

Finite-sample moment identities, Chebyshev tail bounds for the truncated chi-squared statistic under multinomial sampling, asymptotic chi-squared weak convergence of Pearson's chi-squared statistic, and sub-gamma tail and quantile upper bounds for the chi-squared distribution.

**Main declarations**

- `Statistics.truncatedChiSq`, `Statistics.truncatedChiSq_def`, `Statistics.measurable_truncatedChiSq`: truncated multinomial chi-squared statistic $\sum_i ((k_i - n q_i)^2 - k_i) / c_i$.
- `Statistics.pearsonChiSq`, `Statistics.pearsonChiSq_def`, `Statistics.pearsonChiSq_nonneg`, `Statistics.measurable_pearsonChiSq`: Pearson's chi-squared goodness-of-fit statistic $\sum_i (k_i - n q_i)^2 / (n q_i)$.
- `Statistics.integral_truncatedChiSq_multinomialMeasure`, `Statistics.integral_truncatedChiSq_multinomialMeasure_nonpos`, `Statistics.variance_truncatedChiSq_multinomialMeasure`, `Statistics.variance_truncatedChiSq_multinomialMeasure_le`, `Statistics.measureReal_truncatedChiSq_ge_le`, `Statistics.measureReal_truncatedChiSq_max_ge_le`: exact multinomial mean and variance via the Hoeffding U-statistic decomposition, variance bound $2 n^2 \sum_i (q_i / c_i)^2$, and finite-sample tail bound (including the $c_i = \max(q_i, 1 / |\iota|)$ specialization).
- `Statistics.tendstoInDistribution_pearsonChiSq_chiSquared`, `Statistics.limsup_measureReal_pearsonChiSq_ge_le`, `Statistics.tendsto_measureReal_pearsonChiSq_ge`, `Statistics.limsup_measureReal_pearsonChiSq_ge_quantile_le`: asymptotic $\chi^2_{L-1}$ weak convergence of Pearson's statistic and Portmanteau tail/quantile calibration bounds.
- `Statistics.measureReal_chiSquaredMeasure_ge_le_exp`, `Statistics.quantile_chiSquaredMeasure_le`, `Statistics.quantile_chiSquaredMeasure_nat_le`: Laurent--Massart / Birge upper tail and quantile bounds for `TauCeti.Probability.chiSquaredMeasure`.
- `Statistics.exists_nontrivial_multinomialChiSq_witness`: non-degenerate `Fin 2` witness verifying joint satisfiability of the hypotheses and strict variance positivity.

**Sources**: [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Balakrishnan & Wasserman 2019](https://doi.org/10.1214/18-aos1729), *Hypothesis testing for densities and high-dimensional multinomials: Sharp local minimax rates*; [Pearson 1900](https://doi.org/10.1080/14786440009463897), *X. On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling*; [Laurent & Massart 2000](https://doi.org/10.1214/aos/1015957395), *Adaptive estimation of a quadratic functional by model selection*


### Pearson's Chi-Squared Goodness-of-Fit Statistic and Asymptotic Chi-Squared Theorem

`PaperLib.Statistics.GoodnessOfFit.PearsonChiSquared` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/PearsonChiSquared.lean) · 27 public theorems · 4 definitions · 863 lines

Flags: 3 formalization caveats

This module defines Pearson's chi-squared goodness-of-fit statistic `Statistics.pearsonChiSquaredStat` on an arbitrary finite category type `ι`, establishes its basic finite-sample algebraic properties and exact bridge to `InformationTheory.chiSqDiv` via the empirical categorical measure, develops the reduced multinomial covariance matrix and its Sherman–Morrison precision inverse (identifying Pearson's statistic with the reduced Mahalanobis quadratic form), and proves Pearson's classical chi-squared limit theorem under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Goodness-of-fit statistic and `χ²`-divergence bridge**: `Statistics.pearsonChiSquaredStat`, nonnegativity, zero and strict positivity criteria, bijection invariance, the expanded ratio-sum minus sample-size identity, multiplicative scaling, degenerate one-category vanishing, and the exact identity `n * (chiSqDiv μ_hat (categoricalMeasure p)).toReal = pearsonChiSquaredStat n N p`.
2. **Reduced multinomial covariance and precision matrices**: For a strictly positive probability vector `p : Convexity.StdSimplex ℝ≥0 ι` and a dropped reference category `i₀ : ι`, the reduced covariance `Statistics.reducedMultinomialCov p i₀` on `{i : ι // i ≠ i₀}` and explicit Sherman–Morrison precision matrix `Statistics.reducedMultinomialPrecision p i₀` satisfy `Σ_κ * B_κ = 1`, `B_κ * Σ_κ = 1`, `B_κ.PosDef`, `Σ_κ⁻¹ = B_κ`, `Σ_κ.PosDef`, and exact equivalence between `ProbabilityTheory.mahalanobisForm (reducedMultinomialCov p i₀)` on centered normalized cell counts and `Statistics.pearsonChiSquaredStat`.
3. **Pearson's chi-squared asymptotic theorems**: `Statistics.tendstoInDistribution_pearsonChiSquaredStat_multinomialMeasure` (canonical multinomial convergence to `TauCeti.Probability.chiSquaredMeasure (|ι| - 1)`), `Statistics.tendstoInDistribution_pearsonChiSquaredStat` (general varying-space `HasLaw` form), and `Statistics.tendstoInDistribution_pearsonChiSquaredStat_iid` (i.i.d. categorical sequence form), covering both `|ι| = 1` (point mass at `0`) and `|ι| > 1` via the multivariate central limit theorem and continuous mapping of the reduced Mahalanobis form.
4. **Non-vacuity witness**: `Statistics.exists_pearsonChiSquaredStat_witness` instantiates the statistic, `χ²`-divergence bridge, reduced Mahalanobis representation, and asymptotic `χ²_2` convergence on `Fin 3`.

**Public declarations** (extracted from source; the module docstring lists none)

`pearsonChiSquaredStat`, `pearsonChiSquaredStat_def`, `pearsonChiSquaredStat_zero_trials`, `pearsonChiSquaredStat_nonneg`, `pearsonChiSquaredStat_eq_zero_iff`, `pearsonChiSquaredStat_pos_iff`, `pearsonChiSquaredStat_comp_equiv`, `pearsonChiSquaredStat_eq_sum_div_sub`, `pearsonChiSquaredStat_mul`, `pearsonChiSquaredStat_eq_zero_of_subsingleton`, `empiricalCategoricalMeasure`, `empiricalCategoricalMeasure_def`, `empiricalCategoricalMeasure_singleton`, `isProbabilityMeasure_empiricalCategoricalMeasure`, `mul_toReal_chiSqDiv_empiricalCategoricalMeasure`, `reducedMultinomialCov`, `reducedMultinomialCov_def`, `reducedMultinomialPrecision`, `reducedMultinomialPrecision_def`, `isSymm_reducedMultinomialCov`, `isSymm_reducedMultinomialPrecision`, `posDef_reducedMultinomialPrecision`, `reducedMultinomialCov_mul_precision`, `reducedMultinomialPrecision_mul_cov`, `inv_reducedMultinomialCov`, `posDef_reducedMultinomialCov`, `mahalanobisForm_reducedMultinomialCov_eq_pearsonChiSquaredStat`, `tendstoInDistribution_pearsonChiSquaredStat_multinomialMeasure`, `tendstoInDistribution_pearsonChiSquaredStat`, `tendstoInDistribution_pearsonChiSquaredStat_iid`, `exists_pearsonChiSquaredStat_witness`

**Sources**: [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Pearson 1900](https://doi.org/10.1080/14786440009463897), *X. On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling*


### Pearson Chi-Squared Statistics and Balakrishnan–Wasserman Tail Bounds

`PaperLib.Statistics.GoodnessOfFit.PearsonChiSquared.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/PearsonChiSquared/Basic.lean) · 17 public theorems · 6 definitions · 789 lines

Flags: 2 formalization caveats

General and uniform Pearson chi-squared goodness-of-fit statistics on a finite category space `ι`, algebraic and measurability properties, exact second-moment U-statistic decomposition for centered weighted multinomial deviations, and the Balakrishnan–Wasserman finite-sample tail bound:

1. `ProbabilityTheory.pearsonChiSquaredStat` and `ProbabilityTheory.pearsonUniformStat`, together with definitional unfolding, `@[simp, grind =]` pointwise evaluation, nonnegativity, zero-trial vanishing, uniform simplex coincidence, `matrixQuadForm` bridge, and measurability.
2. Exact U-statistic second-moment identity and upper bound on `multinomialMeasure n p`: `ProbabilityTheory.integral_weightedChiSquaredContrast_sq_eq` and `ProbabilityTheory.integral_weightedChiSquaredContrast_sq_le`.
3. `ProbabilityTheory.balakrishnanWasserman_weighted_chiSquared_le`: finite-sample Chebyshev tail bound for weighted centered multinomial sums under arbitrary cell weights `a : ι → ℝ≥0`.
4. `ProbabilityTheory.exists_nontrivial_balakrishnanWasserman_witness`: non-vacuity witness on `Fin 2`.

**Main declarations**

- `ProbabilityTheory.pearsonChiSquaredStat`, `ProbabilityTheory.pearsonUniformStat`, `ProbabilityTheory.pearsonChiSquaredStat_uniformStdSimplex`, `ProbabilityTheory.pearsonChiSquaredStat_eq_matrixQuadForm`
- `ProbabilityTheory.integral_weightedChiSquaredContrast_sq_eq`, `ProbabilityTheory.integral_weightedChiSquaredContrast_sq_le`
- `ProbabilityTheory.balakrishnanWasserman_weighted_chiSquared_le`
- `ProbabilityTheory.exists_nontrivial_balakrishnanWasserman_witness`

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*; [Pearson 1900](https://doi.org/10.1080/14786440009463897), *X. On the criterion that a given system of deviations from the probable in the case of a correlated system of variables is such that it can be reasonably supposed to have arisen from random sampling*; [Balakrishnan & Wasserman 2019](https://doi.org/10.1214/18-aos1729), *Hypothesis testing for densities and high-dimensional multinomials: Sharp local minimax rates*


### Pitman Local, Central, and Boundary-Cell Asymptotics for Pearson Chi-Squared Statistics

`PaperLib.Statistics.GoodnessOfFit.PearsonChiSquared.Pitman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/PearsonChiSquared/Pitman.lean) · 6 public theorems · 4 definitions · 996 lines

Weak convergence and boundary-cell level calibration of `ProbabilityTheory.pearsonChiSquaredStat` under multinomial sequences `W n ~ multinomialMeasure n (p n)` satisfying local Pitman drift `√n ((p n).weights i - q.weights i) → c i`, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Pitman local limit** (`ProbabilityTheory.tendstoInDistribution_pearsonChiSquaredStat_noncentralChiSquared`): convergence to `noncentralChiSquaredMeasure (L - 1) (∑ c_i^2 / q_i)` via the Lindeberg–Feller multivariate central limit theorem and orthogonal projection onto `(ℝ ∙ √q)ᗮ`.
2. **Central null limit** (`ProbabilityTheory.tendstoInDistribution_pearsonChiSquaredStat_chiSquared`): specialization to `chiSquaredMeasure (L - 1)` under `p n = q`.
3. **Boundary-cell support reduction** (`ProbabilityTheory.tendstoInDistribution_pearsonChiSquaredStat_noncentralChiSquared_support`): extension permitting zero-probability cells `q.weights i = 0` when `q_i = 0 → (p n)_i = 0`.
4. **Asymptotic level-`α` calibration**: exact rejection probability limit `ProbabilityTheory.tendsto_measureReal_pearsonChiSquaredStat_ge_chiSquaredQuantile_of_support` and asymptotic level-`α` size bound `ProbabilityTheory.limsup_measureReal_pearsonChiSquaredStat_ge_chiSquaredQuantile_le_of_support` under boundary cells.
5. **Non-vacuity witnesses** (`ProbabilityTheory.exists_nontrivial_pearsonPitman_witness`): concrete `Fin 2` central and `Fin 3` boundary-cell instantiations.

**Main results**

- `ProbabilityTheory.tendstoInDistribution_pearsonChiSquaredStat_noncentralChiSquared`
- `ProbabilityTheory.tendstoInDistribution_pearsonChiSquaredStat_chiSquared`
- `ProbabilityTheory.tendstoInDistribution_pearsonChiSquaredStat_noncentralChiSquared_support`
- `ProbabilityTheory.tendsto_measureReal_pearsonChiSquaredStat_ge_chiSquaredQuantile_of_support`
- `ProbabilityTheory.limsup_measureReal_pearsonChiSquaredStat_ge_chiSquaredQuantile_le_of_support`
- `ProbabilityTheory.exists_nontrivial_pearsonPitman_witness`

**Sources**: [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Agresti 2002](https://doi.org/10.1002/0471249688), *Categorical Data Analysis*


### Uniform Multinomial Pearson Chi-Squared Size, Moments, and Power

`PaperLib.Statistics.GoodnessOfFit.PearsonChiSquared.Uniform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/PearsonChiSquared/Uniform.lean) · 5 public theorems · 0 definitions · 659 lines

Exact expectation, null second-moment bounds, finite-sample size control, and minimax $\ell_1$ separation type-II error bound for the uniform Pearson goodness-of-fit statistic `ProbabilityTheory.pearsonUniformStat` under `multinomialMeasure n p`:

1. `ProbabilityTheory.integral_pearsonUniformStat_eq`: exact mean formula `E[U_{n, L}(W)] = L - 1 + (n - 1) L ∑ i, (p_i - 1 / L)^2`.
2. `ProbabilityTheory.integral_pearsonUniformStat_sub_sq_le`: null second-moment bounds `E[(U_{n, L}(W) - (L - 1))^2] ≤ 2 (L - 1)` and `E[(U_{n, L}(W) - L)^2] ≤ 2 L`.
3. `ProbabilityTheory.pearsonChiSquared_uniform_size_le`: finite-sample size bound at level `α` with threshold `L + √(2 L / α)`.
4. `ProbabilityTheory.pearsonChiSquared_uniform_typeII_le`: finite-sample type-II error bound `≤ β` under the $\ell_1$ separation condition `32 L^{1/4} / √n * max(1/√α, 1/β)^{1/2} ≤ ∑ |p_i - 1/L|`.
5. `ProbabilityTheory.exists_nontrivial_pearsonUniform_witness`: concrete `Fin 2` witnesses.

**Main declarations**

- `ProbabilityTheory.integral_pearsonUniformStat_eq`
- `ProbabilityTheory.integral_pearsonUniformStat_sub_sq_le`
- `ProbabilityTheory.pearsonChiSquared_uniform_size_le`
- `ProbabilityTheory.pearsonChiSquared_uniform_typeII_le`
- `ProbabilityTheory.exists_nontrivial_pearsonUniform_witness`

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Lehmann & Romano 2005](https://doi.org/10.1007/0-387-27605-x), *Testing Statistical Hypotheses*; [Balakrishnan & Wasserman 2019](https://doi.org/10.1214/18-aos1729), *Hypothesis testing for densities and high-dimensional multinomials: Sharp local minimax rates*


### Continuous Ranked Probability Score and Empirical Calibration

`PaperLib.Statistics.GoodnessOfFit.RankedProbabilityScore` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/RankedProbabilityScore.lean) · 43 public theorems · 5 definitions · 648 lines

Flags: 5 formalization caveats

Domain-agnostic finite-ensemble Continuous Ranked Probability Score ($\mathrm{CRPS}$), its Cramér--Gneiting--Raftery $L^2(\mathbb{R})$ integral representation and zero characterization, and empirical interval coverage calibration bridged to `Statistics.brierScore`.

**Main declarations**

- `Statistics.empiricalCdf`, `Statistics.ensembleCrps`, `Statistics.meanEnsembleCrps`: finite-sample empirical cumulative distribution function, finite-ensemble Continuous Ranked Probability Score, and grid-averaged ensemble $\mathrm{CRPS}$.
- `Statistics.ensembleCrps_singleton`, `Statistics.ensembleCrps_const`, `Statistics.ensembleCrps_add_const`, `Statistics.ensembleCrps_neg`, `Statistics.ensembleCrps_mul_const`, `Statistics.ensembleCrps_map_equiv`, `Statistics.ensembleCrps_comp_equiv`, `Statistics.ensembleCrps_le_meanAbsError`, `Statistics.ensembleCrps_eq_meanAbsError_iff`: singleton and collapsed-ensemble reductions, translation/reflection/scale/bijection equivariance, and spread comparison against the mean absolute member error.
- `Statistics.integrable_sq_empiricalCdf_sub_indicator`, `Statistics.integral_sq_empiricalCdf_sub_indicator`, `Statistics.ensembleCrps_nonneg`, `Statistics.ensembleCrps_eq_zero_iff`, `Statistics.meanEnsembleCrps_nonneg`, `Statistics.meanEnsembleCrps_eq_zero_iff`: Cramér--Gneiting--Raftery integral identity $\int_{\mathbb{R}} (\hat{F}_{s, u}(t) - \mathbf{1}_{[y, \infty)}(t))^2 \,\mathrm{d}t = \mathrm{CRPS}_s(u, y)$, unconditional nonnegativity, and exact zero characterizations.
- `Statistics.intervalCoverage`, `Statistics.intervalCoverage_mono`, `Statistics.intervalCoverage_eq_one_iff`, `Statistics.intervalCoverage_eq_zero_iff`, `Statistics.coverageCalibrationMse`, `Statistics.coverageCalibrationMse_eq_brierScore`, `Statistics.coverageCalibrationMse_nonneg`, `Statistics.coverageCalibrationMse_eq_zero_iff`: empirical interval coverage, nesting monotonicity, extreme characterizations, and coverage calibration MSE bridged to `Statistics.brierScore`.
- `Statistics.exists_nontrivial_ensembleCrps_spread_improvement`, `Statistics.exists_nontrivial_coverageCalibrationMse_bounds`: `[Nontrivial]` witnesses on `Fin 2` demonstrating calibrated spread improvement over collapsed ensembles and overconfident versus conservative calibration errors.

**Sources**: [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*; [Gneiting & Raftery 2007](https://doi.org/10.1198/016214506000001437), *Strictly Proper Scoring Rules, Prediction, and Estimation*; [Matheson & Winkler 1976](https://doi.org/10.1287/mnsc.22.10.1087), *Scoring Rules for Continuous Probability Distributions*


### Tumanyan's Growing-Cells Chi-Squared Asymptotics

`PaperLib.Statistics.GoodnessOfFit.TumanyanChiSquared` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/TumanyanChiSquared.lean) · 10 public theorems · 1 definitions · 1,467 lines

Flags: 1 formalization caveat

For multinomial count vectors `N r ~ multinomialMeasure (n r) (p r)` over finite cell types `ι r` whose cardinalities `k r = Fintype.card (ι r)` diverge along a countably generated filter `l`, Tumanyan's theorem (1956) establishes asymptotic standard normality of the normalized Pearson chi-squared statistic `(∑ i, (N_i - n p_i)^2 / (n p_i) - (k - 1)) / √(2 (k - 1))` under the sharp uniform expected-count condition `min_i n p_i → ∞`.

**Main declarations**

- `Statistics.tumanyanNormalizedChiSq`, `Statistics.tumanyanNormalizedChiSq_def`, `Statistics.tumanyanNormalizedChiSq_comp_equiv`: normalized growing-cells chi-squared statistic and reindexing invariance.
- `Statistics.integral_sub_pow_four_poissonMeasure`, `Statistics.integral_exp_mul_sub_div_sqrt_poissonMeasure_le`, `Statistics.integral_abs_sub_div_sqrt_pow_poissonMeasure_le`: exact fourth central moment and uniform standardized exponential and power-moment bounds for Poisson distributions.
- `Statistics.tendstoInDistribution_poissonized_chiSq`: Poissonized growing-cells Lyapunov CLT.
- `Statistics.integral_abs_chiSqSum_add_sub_multinomialMeasure_le`: `L¹` perturbation bound for sums of independent multinomial count vectors.
- `Statistics.tendstoInDistribution_tumanyanNormalizedChiSq_multinomialMeasure`, `Statistics.tendstoInDistribution_tumanyanNormalizedChiSq`: Tumanyan's theorem for canonical multinomial laws and arbitrary `HasLaw` multinomial random vectors along countably generated filters.
- `Statistics.exists_tumanyanNormalizedChiSq_witness`: active non-vacuity witness on uniform growing finite types `Fin (r + 2)` with `n r = (r + 2) ^ 2`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*; [Tumanyan 1956](https://zbmath.org/0073.13803), *Asymptotic distribution of the $\chi^2$ criterion when the number of observations and the number of groups increase simultaneously*; [Morris 1975](https://doi.org/10.1214/aos/1176343006), *Central Limit Theorems for Multinomial Sums*


### Variance Accounted For, Weighted Composite VAF Objectives, and Relative Parameter Errors

`PaperLib.Statistics.GoodnessOfFit.VarianceAccountedFor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/GoodnessOfFit/VarianceAccountedFor.lean) · 85 public theorems · 11 definitions · 790 lines

Flags: 5 formalization caveats

Finite-sample goodness-of-fit metrics for scalar, vector-valued, and matrix-valued trajectories over arbitrary finite index types `[Fintype ι]`, together with $\ell_1$-normalized weighted composite objectives and direct versus scale-normalized relative parameter errors in `Statistics`.

**Main declarations**

- `Statistics.sampleMean`, `Statistics.residualSumSquares`, `Statistics.totalSumSquares`, `Statistics.varianceAccountedFor`: finite-sample mean, residual sum of squares (RSS), total sum of squares (TSS), and Variance Accounted For ($\mathrm{VAF}$ / $R^2$), with nonnegativity, zero/positivity characterizations, constant-predictor Steiner decomposition, upper bound $\le 1$, exact equality-at-$1$ characterization on nonconstant references, and affine invariance.
- `Statistics.vecVAF`, `Statistics.matVAF`: componentwise vector and matrix VAF trajectories, reusing `Matrix.vec` (`Mathlib.LinearAlgebra.Matrix.Vec`) for matrix vectorization.
- `Statistics.l1Norm`, `Statistics.weightedVAFObjective`, `Statistics.matrixWeightedVAFObjective`: finite $\ell_1$ norm, $\ell_1$-normalized weighted composite VAF objective, positive-scale invariance, sharp upper bound $\le 1$ under nonnegative weights, exact attainment-at-$1$ characterization, and the `[Nontrivial]` negative-weight counterexample `Statistics.exists_weightedVAFObjective_gt_one_of_neg_weight`.
- `Statistics.directRelError`, `Statistics.scaleNormRelError`: direct and scale-normalized relative parameter errors, exact bridge `Statistics.scaleNormRelError_eq_directRelError`, independent scaling invariances, vanishing characterizations, and `[Nontrivial]` witnesses on $\mathrm{Fin}\,2 \to \mathbb{R}$.

**Sources**: [Seber & Lee 2003](https://doi.org/10.1002/9780471722199), *Linear Regression Analysis*; [Hastie, Tibshirani & Friedman 2009](https://doi.org/10.1007/978-0-387-84858-7), *The Elements of Statistical Learning*; [Wasserman 2004](https://doi.org/10.1007/978-0-387-21736-9), *All of Statistics: A Concise Course in Statistical Inference*


