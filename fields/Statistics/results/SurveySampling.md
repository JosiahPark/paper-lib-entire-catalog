# Survey Sampling

Area `PaperLib.Statistics.SurveySampling` of DeepMind's PaperLib: 8 modules, 345 public theorems, 66 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BlockDesign` | 55 | Block-Design Survey Sampling, Higher-Order Inclusion Probabilities, and Moment Equivalence |
| `CentralLimit` | 38 | Finite-Population Central Limit Theorems via Stein's Exchangeable-Pair Method |
| `DesignCovariance` | 36 | Finite-Population Design Covariance, Variance Estimation, and Hájek Ratio Means |
| `FinitePopulationMoments` | 42 | Finite-Population and Subset Moments for SRSWOR |
| `HorvitzThompson` | 35 | Horvitz–Thompson Finite-Population Estimation and Sub-Gaussian Tails |
| `HorvitzThompsonNeyman/HorvitzThompsonAllocation` | 84 | Horvitz-Thompson, Hájek, Sen-Yates-Grundy, and Stratified Neyman Allocation |
| `MultivariateCLT` | 25 | Multivariate Finite-Population SRSWOR Central Limit Theorems and WLLN |
| `UniformSubsetMoments` | 30 | Moments, Conditional Inclusion, and Quartic Bounds under Uniform Subset Sampling |

### Block-Design Survey Sampling, Higher-Order Inclusion Probabilities, and Moment Equivalence

`PaperLib.Statistics.SurveySampling.BlockDesign` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SurveySampling/BlockDesign.lean) · 55 public theorems · 7 definitions · 1,132 lines

Flags: 1 formalization caveat

Unweighted finite-population sample totals (`ProbabilityTheory.sampleTotal`), empirical subset sample means (`ProbabilityTheory.subsetSampleMean`), higher-order joint and pairwise inclusion probabilities (`ProbabilityTheory.jointInclusionProb`, `ProbabilityTheory.pairInclusionProb`), exact first- and second-moment determination of sample totals and Horvitz–Thompson estimators by first- and second-order inclusion probabilities, higher-order joint inclusion probabilities and exact moments under simple random sampling without replacement (`ProbabilityTheory.uniformSubsetMeasure`), uniform block-design sampling (`ProbabilityTheory.uniformBlockMeasure`) and strength-`t` combinatorial design inclusion equivalence with SRSWOR, and Chen's higher-order inclusion insufficiency conjecture (`ProbabilityTheory.HigherOrderInclusionInsufficiencyAt`, `ProbabilityTheory.HigherOrderInclusionInsufficiencyConjecture`).

**Main declarations**

- `ProbabilityTheory.sampleTotal`, `ProbabilityTheory.sampleTotal_def`, `ProbabilityTheory.sampleTotal_apply`, `ProbabilityTheory.sampleTotal_zero`, `ProbabilityTheory.sampleTotal_add`, `ProbabilityTheory.sampleTotal_smul`, `ProbabilityTheory.measurable_sampleTotal`, `ProbabilityTheory.measurable_sampleTotal_id`, `ProbabilityTheory.integrable_sampleTotal`.
- `ProbabilityTheory.subsetSampleMean`, `ProbabilityTheory.subsetSampleMean_def`, `ProbabilityTheory.subsetSampleMean_apply`, `ProbabilityTheory.sampleTotal_eq_card_mul_subsetSampleMean`, `ProbabilityTheory.jointInclusionProb`, `ProbabilityTheory.jointInclusionProb_def`, `ProbabilityTheory.jointInclusionProb_nonneg`, `ProbabilityTheory.jointInclusionProb_le_one`, `ProbabilityTheory.jointInclusionProb_empty`, `ProbabilityTheory.jointInclusionProb_singleton`, `ProbabilityTheory.pairInclusionProb`, `ProbabilityTheory.pairInclusionProb_def`, `ProbabilityTheory.pairInclusionProb_comm`, `ProbabilityTheory.pairInclusionProb_self`, `ProbabilityTheory.pairInclusionProb_eq_jointInclusionProb_pair`.
- `ProbabilityTheory.horvitzThompsonEst_eq_sampleTotal`, `ProbabilityTheory.horvitzThompsonEst_eq_inv_mul_sampleTotal`, `ProbabilityTheory.sampleTotal_eq_mul_horvitzThompsonEst`, `ProbabilityTheory.integral_sampleTotal`, `ProbabilityTheory.variance_sampleTotal`, `ProbabilityTheory.variance_horvitzThompsonEst`, `ProbabilityTheory.integral_sampleTotal_eq_of_inclusionProb_eq`, `ProbabilityTheory.variance_sampleTotal_eq_of_pairInclusionProb_eq`, `ProbabilityTheory.integral_horvitzThompsonEst_eq_of_inclusionProb_eq`, `ProbabilityTheory.variance_horvitzThompsonEst_eq_of_pairInclusionProb_eq`.
- `ProbabilityTheory.jointInclusionProb_uniformSubsetMeasure`, `ProbabilityTheory.jointInclusionProb_uniformSubsetMeasure_eq_descFactorial`, `ProbabilityTheory.pairInclusionProb_uniformSubsetMeasure_of_ne`, `ProbabilityTheory.integral_sampleTotal_uniformSubsetMeasure`, `ProbabilityTheory.variance_sampleTotal_uniformSubsetMeasure`, `ProbabilityTheory.variance_subsetSampleMean_uniformSubsetMeasure`.
- `ProbabilityTheory.uniformBlockMeasure`, `ProbabilityTheory.uniformBlockMeasure_def`, `ProbabilityTheory.isProbabilityMeasure_uniformBlockMeasure`, `ProbabilityTheory.integral_uniformBlockMeasure`, `ProbabilityTheory.jointInclusionProb_uniformBlockMeasure_of_isTDesign`, `ProbabilityTheory.jointInclusionProb_uniformBlockMeasure_eq_descFactorial_of_isTDesign`, `ProbabilityTheory.jointInclusionProb_uniformBlockMeasure_eq_uniformSubsetMeasure_of_isTDesign`, `ProbabilityTheory.inclusionProb_uniformBlockMeasure_of_isBIBD`, `ProbabilityTheory.pairInclusionProb_uniformBlockMeasure_of_isBIBD_of_ne`, `ProbabilityTheory.integral_sampleTotal_uniformBlockMeasure_eq_uniformSubsetMeasure`, `ProbabilityTheory.variance_sampleTotal_uniformBlockMeasure_eq_uniformSubsetMeasure`, `ProbabilityTheory.integral_horvitzThompsonEst_uniformBlockMeasure_eq_uniformSubsetMeasure`, `ProbabilityTheory.variance_horvitzThompsonEst_uniformBlockMeasure_eq_uniformSubsetMeasure`.
- `ProbabilityTheory.HigherOrderInclusionInsufficiencyAt`, `ProbabilityTheory.higherOrderInclusionInsufficiencyAt_def`, `ProbabilityTheory.higherOrderInclusionInsufficiencyAt_iff`, `ProbabilityTheory.HigherOrderInclusionInsufficiencyAt.mono`, `ProbabilityTheory.HigherOrderInclusionInsufficiencyConjecture`, `ProbabilityTheory.higherOrderInclusionInsufficiencyConjecture_def`, `ProbabilityTheory.higherOrderInclusionInsufficiencyConjecture_iff`, `ProbabilityTheory.exists_fin4_oneDesign_not_bibd_variance_ne`, `ProbabilityTheory.exists_fin7_fano_bibd_sampling_witness`.

**Literature-linked results**

- *theorem, exact match* — Strength-t block designs match all up-to-t-order inclusion probabilities of SRSWOR, and BIBDs preserve exact first and second moments of sample totals and Horvitz-Thompson estimators (with Fin 4 1-design non-equivalence and Fano-plane BIBD witnesses). (11 declarations; Wynn 1977; Rao & Nigam 1990; Särndal, Swensson & Wretman 1992)
- *theorem, narrower than source* — Equivalence and monotonicity lemmas for the higher-order inclusion insufficiency predicates. (3 declarations; Wynn 1977; Rao & Nigam 1990)

**Sources**: [Särndal, Swensson & Wretman 1992](https://doi.org/10.1007/978-1-4612-4378-6), *Model Assisted Survey Sampling*; [Wynn 1977](https://doi.org/10.1214/aos/1176343809), *Convex Sets of Finite Population Plans*; [Rao & Nigam 1990](https://doi.org/10.1093/biomet/77.4.807), *Optimal Controlled Sampling Designs*; [de Launey & Flannery 2011](https://doi.org/10.1090/surv/175), *Algebraic Design Theory*; [Hajek 1960](https://openalex.org/W3216011544), *Limiting Distributions in Simple Random Sampling from a Finite Population*


### Finite-Population Central Limit Theorems via Stein's Exchangeable-Pair Method

`PaperLib.Statistics.SurveySampling.CentralLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SurveySampling/CentralLimit.lean) · 38 public theorems · 9 definitions · 1,469 lines

Quantitative $1$-Wasserstein Berry–Esseen normal approximation bounds and Hájek–Erdős–Rényi–Li–Ding finite-population central limit theorems for simple random sampling without replacement (SRSWOR) under `ProbabilityTheory.uniformSubsetMeasure`, proved via Charles Stein's single-element swap exchangeable pair.

**Main declarations**

- `ProbabilityTheory.integral_sum_uniformSubsetMeasure`, `ProbabilityTheory.variance_sum_uniformSubsetMeasure`, `ProbabilityTheory.inv_card_le_div_variance_sum_uniformSubsetMeasure`: exact SRSWOR sample-sum expectation, finite-population variance, and population-size lower bound.
- `ProbabilityTheory.SRSWORSwap`, `ProbabilityTheory.SRSWORSwap.equivProd`, `ProbabilityTheory.SRSWORSwap.sampleMeasurableSpace`, `ProbabilityTheory.SRSWORSwap.swap`, `ProbabilityTheory.srsworSwapSet`, `ProbabilityTheory.srsworSwapMeasure`, `ProbabilityTheory.isProbabilityMeasure_srsworSwapMeasure`, `ProbabilityTheory.map_sample_srsworSwapMeasure`, `ProbabilityTheory.map_swap_srsworSwapMeasure`, `ProbabilityTheory.srsworFiberAvg`, `ProbabilityTheory.condExp_sampleMeasurableSpace_srsworSwapMeasure`, `ProbabilityTheory.isExchangeablePair_srsworSwapMeasure`, `ProbabilityTheory.isLinearSteinPair_srsworSwapMeasure`: swap coupling space, involution invariance, fiber-average conditional expectation, and $\lambda = N / (n (N - n))$ Stein pair.
- `ProbabilityTheory.srsworQuadVar_eq`, `ProbabilityTheory.one_sub_srsworQuadVar_eq`, `ProbabilityTheory.wassersteinEDist_standardized_sum_uniformSubsetMeasure_le`, `ProbabilityTheory.wassersteinEDist_standardized_sum_uniformSubsetMeasure_le_of_ratio`, `ProbabilityTheory.wassersteinEDist_sum_uniformSubsetMeasure_le`: conditional quadratic-variation identity and $1$-Wasserstein bounds for standardized and unstandardized SRSWOR sums.
- `ProbabilityTheory.isProbabilityMeasure_map_uniformSubsetMeasure`, `ProbabilityTheory.tendsto_probabilityMeasure_of_tendsto_wassersteinEDist_one`, `ProbabilityTheory.tendsto_wassersteinEDist_standardized_sum_uniformSubsetMeasure`, `ProbabilityTheory.tendsto_probabilityMeasure_standardized_sum_uniformSubsetMeasure`, `ProbabilityTheory.tendstoInDistribution_standardized_sum_uniformSubsetMeasure`, `ProbabilityTheory.tendsto_wassersteinEDist_sum_uniformSubsetMeasure_of_variance_tendsto_one`, `ProbabilityTheory.tendsto_probabilityMeasure_sum_uniformSubsetMeasure_of_variance_tendsto_one`, `ProbabilityTheory.tendstoInDistribution_sum_uniformSubsetMeasure_of_variance_tendsto_one`, `ProbabilityTheory.tendsto_probabilityMeasure_sum_uniformSubsetMeasure_of_sum_eq_zero`, `ProbabilityTheory.tendstoInDistribution_sum_uniformSubsetMeasure_of_sum_eq_zero`, `ProbabilityTheory.exists_srswor_clt_witness`: standardized and unstandardized unit-variance SRSWOR CLTs and concrete balanced finite-population witness sequence.

**Literature-linked results**

- *theorem, close match* — Quantitative 1-Wasserstein normal approximation bounds for standardized SRSWOR sample sums via Stein's exchangeable-pair method. (3 declarations; Stein 1986; Chen, Goldstein & Shao 2010; Chatterjee 2006)
- *theorem, exact match* — Finite-population central limit theorem (Erdős-Rényi 1959, Hájek 1960, Li-Ding 2017) for standardized sample sums under SRSWOR. (8 declarations; Hajek 1960; Erdős 1959; Li & Ding 2017; Billingsley 1999)

**Sources**: [Hajek 1960](https://openalex.org/W3216011544), *Limiting Distributions in Simple Random Sampling from a Finite Population*; [Erdős 1959](https://openalex.org/W3192676806), *On the Central Limit Theorem for Samples from a Finite Population*; [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*; [Stein 1972](https://doi.org/10.1525/9780520423671-036), *A Bound for the Error in the Normal Approximation to the Distribution of a Sum of Dependent Random Variables*; [Stein 1986](https://doi.org/10.1214/lnms/1215466568), *Approximate computation of expectations*; [Chen, Goldstein & Shao 2010](https://doi.org/10.1007/978-3-642-15007-4), *Normal Approximation by Stein’s Method*; [Chatterjee 2006](https://doi.org/10.1007/s00440-006-0029-y), *Stein’s method for concentration inequalities*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Finite-Population Design Covariance, Variance Estimation, and Hájek Ratio Means

`PaperLib.Statistics.SurveySampling.DesignCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SurveySampling/DesignCovariance.lean) · 36 public theorems · 5 definitions · 678 lines

Flags: 3 formalization caveats

This module extends `PaperLib.Statistics.SurveySampling.HorvitzThompson` with general finite-population design covariance and variance theory for arbitrary without-replacement sampling designs:

1. **Second-order inclusion probabilities** (`ProbabilityTheory.secondOrderInclusionProb`): pairwise inclusion probabilities $\pi_{ij} = \mu(\{\omega : i \in S(\omega) \wedge j \in S(\omega)\})$ and their basic bounds, symmetry, and diagonal reduction $\pi_{ii} = \pi_i$.
2. **Hájek ratio-normalized mean estimator** (`ProbabilityTheory.hajekMeanEst`): self-normalized weighted sample mean with constant preservation, linearity, and bridge to `ProbabilityTheory.horvitzThompsonEst` when the inverse inclusion weights sum to $|U|$.
3. **Exact finite-population design covariance and variance** (`ProbabilityTheory.covariance_horvitzThompsonEst_eq_sum`, `ProbabilityTheory.variance_horvitzThompsonEst_eq_sum`): closed-form Horvitz--Thompson covariance and variance decompositions in terms of $\pi_{ij} - \pi_i \pi_j$.
4. **Design-unbiased Horvitz--Thompson covariance and variance estimators** (`ProbabilityTheory.horvitzThompsonCovEst`, `ProbabilityTheory.horvitzThompsonVarEst`, `ProbabilityTheory.integral_horvitzThompsonCovEst`, `ProbabilityTheory.integral_horvitzThompsonVarEst`): Särndal--Swensson--Wretman design-unbiased sample estimators whenever $\pi_{ij} > 0$ for all pairs $(i, j)$.
5. **Uniform subset sampling and concrete non-vacuity witness** (`ProbabilityTheory.secondOrderInclusionProb_uniformSubsetMeasure_eq`, `ProbabilityTheory.secondOrderInclusionProb_uniformSubsetMeasure_ne`, `ProbabilityTheory.secondOrderInclusionProb_uniformSubsetMeasure_pos`, `ProbabilityTheory.hajekMeanEst_uniformSubsetMeasure_eq`, `ProbabilityTheory.exists_uniformSubsetMeasure_fin3_cov_witness`): closed-form pairwise inclusion probabilities under `ProbabilityTheory.uniformSubsetMeasure` and a concrete `Fin 3`, $q = 2$ witness verifying strictly positive $\pi_{ij}$, self-weight normalization of `hajekMeanEst`, and unbiased covariance and variance estimation.

**Main declarations**

- `ProbabilityTheory.secondOrderInclusionProb`, `ProbabilityTheory.secondOrderInclusionProb_def`, `ProbabilityTheory.secondOrderInclusionProb_apply`, `ProbabilityTheory.secondOrderInclusionProb_self`, `ProbabilityTheory.secondOrderInclusionProb_symm`, `ProbabilityTheory.secondOrderInclusionProb_nonneg`, `ProbabilityTheory.secondOrderInclusionProb_le_one`, `ProbabilityTheory.secondOrderInclusionProb_le_left`, `ProbabilityTheory.secondOrderInclusionProb_le_right`.
- `ProbabilityTheory.hajekMeanEst`, `ProbabilityTheory.hajekMeanEst_def`, `ProbabilityTheory.hajekMeanEst_apply`, `ProbabilityTheory.hajekMeanEst_const`, `ProbabilityTheory.hajekMeanEst_zero`, `ProbabilityTheory.hajekMeanEst_add`, `ProbabilityTheory.hajekMeanEst_smul`, `ProbabilityTheory.hajekMeanEst_eq_horvitzThompsonEst_div`.
- `ProbabilityTheory.covariance_horvitzThompsonEst_eq_sum`, `ProbabilityTheory.variance_horvitzThompsonEst_eq_sum`.
- `ProbabilityTheory.horvitzThompsonCovEst`, `ProbabilityTheory.horvitzThompsonCovEst_def`, `ProbabilityTheory.horvitzThompsonCovEst_apply`, `ProbabilityTheory.horvitzThompsonCovEst_symm`, `ProbabilityTheory.horvitzThompsonCovEst_zero_left`, `ProbabilityTheory.horvitzThompsonCovEst_zero_right`, `ProbabilityTheory.measurable_horvitzThompsonCovEst`, `ProbabilityTheory.integrable_horvitzThompsonCovEst`, `ProbabilityTheory.horvitzThompsonVarEst`, `ProbabilityTheory.horvitzThompsonVarEst_def`, `ProbabilityTheory.horvitzThompsonVarEst_apply`, `ProbabilityTheory.horvitzThompsonVarEst_zero`, `ProbabilityTheory.measurable_horvitzThompsonVarEst`, `ProbabilityTheory.integrable_horvitzThompsonVarEst`, `ProbabilityTheory.integral_horvitzThompsonCovEst`, `ProbabilityTheory.integral_horvitzThompsonVarEst`.
- `ProbabilityTheory.secondOrderInclusionProb_uniformSubsetMeasure_eq`, `ProbabilityTheory.secondOrderInclusionProb_uniformSubsetMeasure_ne`, `ProbabilityTheory.secondOrderInclusionProb_uniformSubsetMeasure_pos`, `ProbabilityTheory.hajekMeanEst_uniformSubsetMeasure_eq`, `ProbabilityTheory.exists_uniformSubsetMeasure_fin3_cov_witness`.

**Literature-linked results**

- *theorem, exact match* — Exact design covariance/variance expansions and unbiasedness of the Horvitz-Thompson covariance and variance estimators under strictly positive pairwise inclusion probabilities, plus SRSWOR specialization. (8 declarations; Horvitz & Thompson 1952; Särndal, Swensson & Wretman 1992)

**Sources**: [Horvitz & Thompson 1952](https://doi.org/10.1080/01621459.1952.10483446), *A Generalization of Sampling Without Replacement From a Finite Universe*; [Särndal, Swensson & Wretman 1992](https://doi.org/10.1007/978-1-4612-4378-6), *Model Assisted Survey Sampling*; [Fuller 2009](https://doi.org/10.1002/9780470523551), *Sampling Statistics*; [Cochran 1963](https://openalex.org/W3199359596), *Sampling Techniques, 2nd Edition*


### Finite-Population and Subset Moments for SRSWOR

`PaperLib.Statistics.SurveySampling.FinitePopulationMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SurveySampling/FinitePopulationMoments.lean) · 42 public theorems · 11 definitions · 464 lines

Flags: 5 formalization caveats

Finite-population and subset sample means, variances, covariances, and cross-covariance matrices, the convergence-in-probability predicate (`ProbabilityTheory.tendstoInProb`), algebraic centering and positive-semidefiniteness identities, and exact simple random sampling without replacement (SRSWOR) complement symmetry, expectation, variance, and covariance theorems under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`finPopMean`, `finPopMean_def`, `finPopMean_apply`, `finPopVecMean`, `finPopVecMean_def`, `finPopVecMean_apply`, `finPopCov`, `finPopCov_def`, `finPopCov_apply`, `finPopVar`, `finPopVar_def`, `finPopVar_apply`, `finPopVecCov`, `finPopVecCov_def`, `finPopVecCov_apply`, `finPopVecVar`, `finPopVecVar_def`, `finPopVecVar_apply`, `subMean`, `subMean_def`, `subMean_apply`, `subVecMean`, `subVecMean_def`, `subVecMean_apply`, `subCov`, `subCov_def`, `subCov_apply`, `subVecCov`, `subVecCov_def`, `subVecCov_apply`, `tendstoInProb`, `tendstoInProb_def`, `tendstoInProb_iff`, `finPopMean_const`, `finPopMean_add`, `finPopMean_sub`, `finPopMean_smul`, `finPopCov_symm`, `finPopCov_self`, `finPopVar_nonneg` …

**Literature-linked results**

- *theorem, exact match* — Unbiasedness and finite-population-corrected variance and covariance of subset sample means under SRSWOR. (6 declarations; Cochran 1963; Särndal, Swensson & Wretman 1992; Li & Ding 2017)

**Sources**: [Cochran 1963](https://openalex.org/W3199359596), *Sampling Techniques, 2nd Edition*; [Särndal, Swensson & Wretman 1992](https://doi.org/10.1007/978-1-4612-4378-6), *Model Assisted Survey Sampling*; [Fuller 2009](https://doi.org/10.1002/9780470523551), *Sampling Statistics*; [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*


### Horvitz–Thompson Finite-Population Estimation and Sub-Gaussian Tails

`PaperLib.Statistics.SurveySampling.HorvitzThompson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SurveySampling/HorvitzThompson.lean) · 35 public theorems · 7 definitions · 966 lines

Flags: 2 formalization caveats

Scale-parameterized sub-Gaussian concentration, Horvitz–Thompson inverse-probability-weighted finite-population estimation, exact without-replacement variance and unbiased sample-variance estimation under uniform subset sampling, and root-scale Jensen and delta-method identities.

**Main declarations**

- `ProbabilityTheory.IsSubgaussian`, `ProbabilityTheory.isSubgaussian_def`, `ProbabilityTheory.isSubgaussian_iff`, `ProbabilityTheory.IsSubgaussian.nonneg`, `ProbabilityTheory.IsSubgaussian.hasSubgaussianMGF_of_integral_eq_zero`, `ProbabilityTheory.IsSubgaussian.measureReal_ge_le`, `ProbabilityTheory.IsSubgaussian.measureReal_le_le`, `ProbabilityTheory.IsSubgaussian.measureReal_abs_ge_le`, `ProbabilityTheory.isSubgaussian_of_mem_Icc`.
- `ProbabilityTheory.inclusionProb`, `ProbabilityTheory.inclusionProb_def`, `ProbabilityTheory.inclusionProb_nonneg`, `ProbabilityTheory.inclusionProb_le_one`, `ProbabilityTheory.horvitzThompsonEst`, `ProbabilityTheory.horvitzThompsonEst_def`, `ProbabilityTheory.horvitzThompsonEst_zero`, `ProbabilityTheory.horvitzThompsonEst_add`, `ProbabilityTheory.horvitzThompsonEst_smul`, `ProbabilityTheory.measurable_horvitzThompsonEst`, `ProbabilityTheory.integrable_horvitzThompsonEst`, `ProbabilityTheory.integral_horvitzThompsonEst`, `ProbabilityTheory.filter_pos_nonempty_of_sum_pos`, `ProbabilityTheory.isSubgaussian_horvitzThompsonEst_rel`, `ProbabilityTheory.measureReal_sqrt_abs_sub_div_ge_le`, `ProbabilityTheory.measureReal_sqrt_sub_div_ge_le`.
- `ProbabilityTheory.uniformSubsetMeasure`, `ProbabilityTheory.uniformSubsetMeasure_def`, `ProbabilityTheory.isProbabilityMeasure_uniformSubsetMeasure`, `ProbabilityTheory.inclusionProb_uniformSubsetMeasure`, `ProbabilityTheory.variance_horvitzThompsonEst_uniformSubsetMeasure`, `ProbabilityTheory.uniformSampleVarHT`, `ProbabilityTheory.uniformSampleVarHT_def`, `ProbabilityTheory.uniformSampleVarHT_zero`, `ProbabilityTheory.uniformSampleVarHT_empty`, `ProbabilityTheory.integral_uniformSampleVarHT_uniformSubsetMeasure`.
- `ProbabilityTheory.integral_sqrt_le_sqrt_integral`, `ProbabilityTheory.taylorMeanApprox_sqrt`, `ProbabilityTheory.deriv_sqrt_sq_mul`.
- `ProbabilityTheory.exists_uniformSubsetMeasure_fin3_witness`, `ProbabilityTheory.exists_nonuniform_horvitzThompson_witness`.

**Literature-linked results**

- *theorem, exact match* — Unbiasedness of the Horvitz-Thompson estimator under strictly positive inclusion probabilities, SRSWOR variance identity, and unbiasedness of the SRSWOR sample variance estimator. (7 declarations; Horvitz & Thompson 1952; Särndal, Swensson & Wretman 1992; Cochran 1963)
- *theorem, close match* — Sub-Gaussian Chernoff tail bounds, Hoeffding's lemma for bounded variables, and relative sub-Gaussian concentration for Horvitz-Thompson estimates. (5 declarations; Boucheron, Lugosi & Massart 2013)

**Sources**: [Horvitz & Thompson 1952](https://doi.org/10.1080/01621459.1952.10483446), *A Generalization of Sampling Without Replacement From a Finite Universe*; [Särndal, Swensson & Wretman 1992](https://doi.org/10.1007/978-1-4612-4378-6), *Model Assisted Survey Sampling*; [Cochran 1963](https://openalex.org/W3199359596), *Sampling Techniques, 2nd Edition*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities*


### Horvitz-Thompson, Hájek, Sen-Yates-Grundy, and Stratified Neyman Allocation

`PaperLib.Statistics.SurveySampling.HorvitzThompsonNeyman.HorvitzThompsonAllocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SurveySampling/HorvitzThompsonNeyman/HorvitzThompsonAllocation.lean) · 84 public theorems · 26 definitions · 1,379 lines

Flags: 8 formalization caveats

Finite-population probability sampling theory over arbitrary finite populations `U` and stratum index types `H`, proved under standard Lean axioms.

**Main Definitions**

- `Statistics.KrigingHorvitzResolution.SamplingDesign`: probability sampling designs on `2^U`, with `designExpectation`, `designVariance`, `firstOrderIncl`, `secondOrderIncl`, and `IsFixedSizeDesign`.
- `Statistics.KrigingHorvitzResolution.horvitzThompsonEstimator`, `Statistics.KrigingHorvitzResolution.hajekMeanEstimator`, and `Statistics.KrigingHorvitzResolution.sygVarianceEstimator`: Horvitz-Thompson, Hájek, and Sen-Yates-Grundy estimators.
- `Statistics.KrigingHorvitzResolution.srsworDesign`: simple random sampling without replacement.
- `Statistics.KrigingHorvitzResolution.stratifiedMeanVariance`, `Statistics.KrigingHorvitzResolution.neymanAllocation`, and `Statistics.KrigingHorvitzResolution.proportionalAllocation`: stratified variance and allocation.

**Main Results**

- `Statistics.KrigingHorvitzResolution.horvitzThompson_unbiased`, `Statistics.KrigingHorvitzResolution.horvitzThompson_variance`, `Statistics.KrigingHorvitzResolution.senYatesGrundy_variance`, and `Statistics.KrigingHorvitzResolution.sygVarianceEstimator_unbiased`: exact Horvitz-Thompson unbiasedness, HT and Sen-Yates-Grundy variance formulas, and SYG variance estimator unbiasedness (also bundled in `horvitzThompson_unbiased_senYatesGrundyVar`).
- `Statistics.KrigingHorvitzResolution.srsworDesign_htMean_variance`: exact finite-population correction variance `(1 - n / N) * S² / n` under SRSWOR.
- `Statistics.KrigingHorvitzResolution.stratifiedMeanVariance_neyman_le`, `Statistics.KrigingHorvitzResolution.stratifiedMeanVariance_prop_sub_neyman`, and `Statistics.KrigingHorvitzResolution.stratifiedMeanVariance_neyman_lt_prop`: Cauchy-Schwarz optimality of Neyman allocation and exact proportional-vs-Neyman variance gap (along with ANOVA / with-replacement ordering and Cochran's finite-population identity).

**Literature-linked results**

- *theorem, exact match* — Horvitz-Thompson unbiasedness and variance, plus the Sen-Yates-Grundy (1953) fixed-size design variance formula and unbiasedness of the Sen-Yates-Grundy variance estimator. (7 declarations; Horvitz & Thompson 1952; Yates & Grundy 1953; Särndal, Swensson & Wretman 1992)
- *theorem, exact match* — Neyman's (1934) optimal stratified allocation theorem via Cauchy-Schwarz, stratified ANOVA variance decomposition, and Cochran's variance ordering Var(Neyman) ≤ Var(Prop) ≤ Var(SRS). (11 declarations; Neyman 1934; Cochran 1963; Särndal, Swensson & Wretman 1992)

**Sources**: [Horvitz & Thompson 1952](https://doi.org/10.1080/01621459.1952.10483446), *A Generalization of Sampling Without Replacement From a Finite Universe*; [Yates & Grundy 1953](https://doi.org/10.1111/j.2517-6161.1953.tb00140.x), *Selection without Replacement from within Strata with Probability Proportional to Size*; [Neyman 1934](https://doi.org/10.2307/2342192), *On the Two Different Aspects of the Representative Method: The Method of Stratified Sampling and the Method of Purposive Selection*; [Cochran 1963](https://openalex.org/W3199359596), *Sampling Techniques, 2nd Edition*; [Särndal, Swensson & Wretman 1992](https://doi.org/10.1007/978-1-4612-4378-6), *Model Assisted Survey Sampling*


### Multivariate Finite-Population SRSWOR Central Limit Theorems and WLLN

`PaperLib.Statistics.SurveySampling.MultivariateCLT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SurveySampling/MultivariateCLT.lean) · 25 public theorems · 0 definitions · 1,068 lines

Convergence-in-probability continuous-mapping algebra, weak laws of large numbers (WLLN) for simple random sampling without replacement (SRSWOR) subset means and empirical covariances, general-variance univariate and multivariate SRSWOR central limit theorems (including degenerate limits), and two-arm completely randomized experiment (CRE) multivariate central limit theorems under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`tendstoInProb_const`, `tendstoInProb_of_tendsto`, `tendstoInProb.congr_ae`, `tendstoInProb.continuous_comp`, `tendstoInProb.prodMk`, `tendstoInProb.add`, `tendstoInProb.sub`, `tendstoInProb.mul`, `tendstoInProb.div`, `tendstoInProb_pi_iff`, `tendstoInProb_matrix_iff`, `tendstoInProb_inv_of_posDef`, `tendstoInProb_of_variance_tendsto_zero`, `tendstoInProb_subMean_uniformSubsetMeasure`, `tendstoInProb_subMean_compl_uniformSubsetMeasure`, `tendstoInProb_subCov_uniformSubsetMeasure`, `tendstoInProb_subCov_compl_uniformSubsetMeasure`, `tendstoInProb_subVecCov_uniformSubsetMeasure`, `tendstoInProb_subVecCov_compl_uniformSubsetMeasure`, `tendsto_max_centered_sq_div_card_of_fourth_moment_bdd`, `tendstoInDistribution_sqrt_card_subMean_uniformSubsetMeasure`, `tendstoInDistribution_srswor_multivariateGaussian`, `twoArm_cre_cov_eq`, `tendstoInDistribution_twoArm_cre_multivariateGaussian`, `exists_srswor_multivariate_clt_witness`

**Literature-linked results**

- *theorem, exact match* — Weak consistency of SRSWOR sample means and scalar/matrix sample covariances for both sampled subsets and their complements. (5 declarations; Li & Ding 2017; van der Vaart 1998)
- *theorem, exact match* — Multivariate finite-population central limit theorem under SRSWOR and asymptotic multivariate normality of the difference-in-means estimator in two-arm completely randomized experiments (Li & Ding 2017). (5 declarations; Li & Ding 2017; Hajek 1960; Billingsley 1999)

**Sources**: [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*; [Hajek 1960](https://openalex.org/W3216011544), *Limiting Distributions in Simple Random Sampling from a Finite Population*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart 1998](https://doi.org/10.1017/cbo9780511802256), *Asymptotic Statistics*


### Moments, Conditional Inclusion, and Quartic Bounds under Uniform Subset Sampling

`PaperLib.Statistics.SurveySampling.UniformSubsetMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SurveySampling/UniformSubsetMoments.lean) · 30 public theorems · 1 definitions · 1,048 lines

Exact subset-inclusion probabilities, higher-order indicator moments, covariances, conditional expectations given sampled units, and linear-form moment bounds for simple random sampling without replacement (SRSWOR) under `ProbabilityTheory.uniformSubsetMeasure`:

1. **SRSWOR indicator and general subset inclusion** (`ProbabilityTheory.uniformSubsetIndicator`, `ProbabilityTheory.measureReal_subset_uniformSubsetMeasure`, `ProbabilityTheory.integral_prod_uniformSubsetIndicator`, `ProbabilityTheory.integral_prod_uniformSubsetIndicator_eq_descFactorial`): canonical real-valued membership indicators $Z_i(S) = \mathbf{1}_{i \in S}$, exact finite-subset inclusion probabilities $\binom{N - |T|}{m - |T|} / \binom{N}{m}$, and falling-factorial product expectations $\mathbb{E}[\prod_{i \in T} Z_i] = m^{(|T|)} / N^{(|T|)}$.
2. **Exact moments, covariances, and conditional expectations**: first- through fourth-order indicator expectations for distinct units, negative off-diagonal covariance $-(m / N)(1 - m / N) / (N - 1)$, diagonal variance $(m / N)(1 - m / N)$, and exact conditional expectations given one or two sampled elements.
3. **Linear forms and zero-sum fourth-moment bound**: identities $\sum_i v_i Z_i(S) = \sum_{i \in S} v_i$, expectation and variance of SRSWOR linear forms, exact zero-sum quartic moment expansion, and the universal fourth-moment bound $\mathbb{E}[(\sum_k v_k Z_k)^4] \le 14 (\sum_k v_k^2)^2$ whenever $\sum_k v_k = 0$.
4. **Non-vacuity witness** (`ProbabilityTheory.exists_uniformSubsetMeasure_fin4_moment_witness`): concrete `Fin 4`, $m = 2$ verification of pair inclusion $1 / 6$, covariance $-1 / 12$, conditional expectation $1 / 3$, exact fourth moment $16 / 3$, and the quartic bound on $v = (1, -1, 1, -1)$.

**Main declarations**

- `ProbabilityTheory.uniformSubsetIndicator`, `ProbabilityTheory.uniformSubsetIndicator_def`, `ProbabilityTheory.uniformSubsetIndicator_apply`, `ProbabilityTheory.uniformSubsetIndicator_of_mem`, `ProbabilityTheory.uniformSubsetIndicator_of_notMem`, `ProbabilityTheory.uniformSubsetIndicator_zero_or_one`, `ProbabilityTheory.uniformSubsetIndicator_nonneg`, `ProbabilityTheory.uniformSubsetIndicator_le_one`, `ProbabilityTheory.uniformSubsetIndicator_sq`, `ProbabilityTheory.sum_uniformSubsetIndicator_eq_card`, `ProbabilityTheory.prod_uniformSubsetIndicator`.
- `ProbabilityTheory.measureReal_subset_uniformSubsetMeasure`, `ProbabilityTheory.integral_prod_uniformSubsetIndicator`, `ProbabilityTheory.integral_prod_uniformSubsetIndicator_eq_descFactorial`.
- `ProbabilityTheory.integral_uniformSubsetIndicator`, `ProbabilityTheory.integral_uniformSubsetIndicator_mul_ne`, `ProbabilityTheory.covariance_uniformSubsetIndicator_ne`, `ProbabilityTheory.covariance_uniformSubsetIndicator_self`, `ProbabilityTheory.integral_uniformSubsetIndicator_mul_three`, `ProbabilityTheory.integral_uniformSubsetIndicator_mul_four`.
- `ProbabilityTheory.condIntegral_prod_uniformSubsetIndicator`, `ProbabilityTheory.condIntegral_uniformSubsetIndicator_mem`, `ProbabilityTheory.condIntegral_uniformSubsetIndicator_mul_mem`, `ProbabilityTheory.condIntegral_uniformSubsetIndicator_mem_pair`, `ProbabilityTheory.condIntegral_uniformSubsetIndicator_mul_mem_pair`.
- `ProbabilityTheory.sum_mul_uniformSubsetIndicator_eq`, `ProbabilityTheory.integral_sum_mul_uniformSubsetIndicator`, `ProbabilityTheory.variance_sum_mul_uniformSubsetIndicator`, `ProbabilityTheory.integral_pow_four_sum_mul_uniformSubsetIndicator_eq`, `ProbabilityTheory.integral_pow_four_sum_mul_uniformSubsetIndicator_le_of_sum_eq_zero`, `ProbabilityTheory.exists_uniformSubsetMeasure_fin4_moment_witness`.

**Literature-linked results**

- *theorem, exact match* — Third- and fourth-order SRSWOR inclusion moments, conditional expectations, and exact fourth-moment expansion and bound for centered linear statistics. (8 declarations; Cochran 1963; Särndal, Swensson & Wretman 1992; Li & Ding 2017)

**Sources**: [Cochran 1963](https://openalex.org/W3199359596), *Sampling Techniques, 2nd Edition*; [Särndal, Swensson & Wretman 1992](https://doi.org/10.1007/978-1-4612-4378-6), *Model Assisted Survey Sampling*; [Fuller 2009](https://doi.org/10.1002/9780470523551), *Sampling Statistics*; [Li & Ding 2017](https://doi.org/10.1080/01621459.2017.1295865), *General Forms of Finite Population Central Limit Theorems with Applications to Causal Inference*


