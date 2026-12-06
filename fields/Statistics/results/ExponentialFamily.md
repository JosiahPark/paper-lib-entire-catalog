# Exponential Family

Area `PaperLib.Statistics.ExponentialFamily` of DeepMind's PaperLib: 8 modules, 361 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AlphaMaximization` | 64 | Canonical Exponential Families on Finite-Dimensional Inner Product Spaces |
| `Basic` | 75 | Multivariate Exponential Families and Weighted Maximum Likelihood |
| `BregmanDuality` | 18 | Exponential-Family Bregman Divergence and Kullback–Leibler Duality |
| `ChernoffIndex` | 47 | Chernoff Information Index and Order-Reversal Minimization for 1D Exponential Families |
| `LinearMixture` | 39 | Linear Mixture and Exponential Linear Mixture Families |
| `LogPartitionConvexity` | 31 | Exponential-Family Slice Reductions and Full-Domain Log-Partition Convexity |
| `SingleParameter` | 65 | Single-Parameter Exponential Families and Kullback–Leibler Geometry |
| `Weibull` | 22 | Multivariate Weibull Exponential Family Bridge |

### Canonical Exponential Families on Finite-Dimensional Inner Product Spaces

`PaperLib.Statistics.ExponentialFamily.AlphaMaximization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExponentialFamily/AlphaMaximization.lean) · 64 public theorems · 12 definitions · 1,473 lines

Coordinate-free theory of canonical exponential families on a finite-dimensional real inner product space $E$, bridging to `PaperLib.Statistics.ExponentialFamily.Basic` through the standard orthonormal basis `stdOrthonormalBasis ℝ E`. All theorems are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- Core definitions: `ProbabilityTheory.euclidExpIntegrand`, `ProbabilityTheory.euclidPartitionFn`, `ProbabilityTheory.euclidLogPartition`, `ProbabilityTheory.euclidNatDomain`, `ProbabilityTheory.euclidExpPDF`, `ProbabilityTheory.euclidExpMean`, `ProbabilityTheory.euclidExpCovOp`, `ProbabilityTheory.IsNonDegenerateExpFamily`.
- Analytic properties: `ProbabilityTheory.convex_euclidNatDomain`, `ProbabilityTheory.convex_interior_euclidNatDomain`, `ProbabilityTheory.euclidExpPDF_pos`, `ProbabilityTheory.integrable_euclidExpPDF`, `ProbabilityTheory.integral_euclidExpPDF_eq_one`, `ProbabilityTheory.hasGradientAt_euclidLogPartition`, `ProbabilityTheory.hasFDerivAt_euclidExpMean`, `ProbabilityTheory.continuousOn_euclidExpMean`, `ProbabilityTheory.continuousOn_euclidExpCovOp`, `ProbabilityTheory.strictConvexOn_euclidLogPartition`, `ProbabilityTheory.injOn_euclidExpMean`, `ProbabilityTheory.inner_sub_euclidExpMean_pos`.
- Bregman and log-ratio inequalities: `ProbabilityTheory.euclidExpPDF_log_ratio_ge`, `ProbabilityTheory.euclidExpPDF_log_ratio_gt`, `ProbabilityTheory.euclidExpPDF_log_ratio_eq_iff`, `ProbabilityTheory.euclidExpPDF_kl_ge_inner`.
- Regularized log-ratio maximization: `ProbabilityTheory.euclidRegLogRatioObj`, `ProbabilityTheory.isMaxOn_euclidRegLogRatioObj_iff`, `ProbabilityTheory.exists_isMaxOn_euclidRegLogRatioObj_iff`, `ProbabilityTheory.existsUnique_isMaxOn_euclidRegLogRatioObj`.
- Negative log-ratio gradient and smoothness: `ProbabilityTheory.euclidNegLogRatioObj`, `ProbabilityTheory.hasGradientAt_euclidNegLogRatioObj`, `ProbabilityTheory.norm_sub_euclidExpMean_le`, `ProbabilityTheory.norm_sub_grad_euclidNegLogRatioObj_le`.
- Non-vacuity witness: `ProbabilityTheory.euclidNatDomain_gaussianLoc`, `ProbabilityTheory.euclidExpMean_gaussianLoc`, `ProbabilityTheory.isNonDegenerateExpFamily_gaussianLoc`, `ProbabilityTheory.isMaxOn_euclidRegLogRatioObj_gaussianLoc`.

**Literature-linked results**

- *theorem, exact match* — Convexity of the natural parameter domain, gradient and Frechet-derivative identities for log-partition and mean, strict convexity, injectivity of the mean map, and KL lower bounds. (7 declarations; Brown 1986)

**Sources**: [Brown 1986](https://doi.org/10.1214/lnms/1215466757), *Fundamentals of statistical exponential families with applications in statistical decision theory*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*


### Multivariate Exponential Families and Weighted Maximum Likelihood

`PaperLib.Statistics.ExponentialFamily.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExponentialFamily/Basic.lean) · 75 public theorems · 15 definitions · 1,474 lines

Canonical multivariate exponential families on $(\mathcal{X}, \mathcal{F})$ with base measure $\mu$, nonnegative measurable carrier density $a : \mathcal{X} \to \mathbb{R}$, and measurable sufficient statistic $T : \mathcal{X} \to (\mathrm{Fin}\,q \to \mathbb{R})$, covering probability normalization, convexity of the natural parameter domain, moment integrability, differentiation under the integral sign, positive definiteness of the covariance matrix and strict convexity under minimality, weighted maximum likelihood optimality, and a 1D Gaussian location witness.

**Main declarations**

- Core definitions and normalization: `ProbabilityTheory.expFamilyIntegrand`, `ProbabilityTheory.partitionFn`, `ProbabilityTheory.logPartition`, `ProbabilityTheory.naturalParamDomain`, `ProbabilityTheory.convex_naturalParamDomain`, `ProbabilityTheory.expFamilyPDFReal`, `ProbabilityTheory.integral_expFamilyPDFReal_eq_one`, `ProbabilityTheory.expFamilyMeasure`, `ProbabilityTheory.isProbabilityMeasure_expFamilyMeasure`.
- Mean parameter, covariance, and minimality: `ProbabilityTheory.expFamilyMeanParam`, `ProbabilityTheory.expFamilyCovMatrix`, `ProbabilityTheory.IsMinimalExpFamily`, `ProbabilityTheory.integrable_abs_coord_mul_expFamilyIntegrand`, `ProbabilityTheory.integrable_coord_expFamilyMeasure`, `ProbabilityTheory.integrable_coord_mul_coord_expFamilyMeasure`, `ProbabilityTheory.dotProduct_mulVec_expFamilyCovMatrix`, `ProbabilityTheory.posDef_expFamilyCovMatrix_of_minimal`.
- Differentiation and convexity: `ProbabilityTheory.hasFDerivAt_partitionFn`, `ProbabilityTheory.hasDerivAt_partitionFn_update`, `ProbabilityTheory.hasFDerivAt_logPartition`, `ProbabilityTheory.partialDeriv_logPartition_eq_meanParam`, `ProbabilityTheory.hasFDerivAt_expFamilyMeanParam`, `ProbabilityTheory.partialDeriv_expFamilyMeanParam_eq_cov`, `ProbabilityTheory.injOn_expFamilyMeanParam`, `ProbabilityTheory.convexOn_logPartition`, `ProbabilityTheory.strictConvexOn_logPartition`.
- Weighted maximum likelihood: `ProbabilityTheory.expFamilyLogLik`, `ProbabilityTheory.weightedExpFamilyLogLik`, `ProbabilityTheory.weightedExpFamilyLogLik_eq`, `ProbabilityTheory.hasFDerivAt_expFamilyLogLik`, `ProbabilityTheory.isMaxOn_weightedExpFamilyLogLik_iff_meanParam_eq`, `ProbabilityTheory.unique_isMaxOn_weightedExpFamilyLogLik_of_minimal`.
- One-dimensional Gaussian location witness: `ProbabilityTheory.gaussianLocCarrier`, `ProbabilityTheory.gaussianLocStat`, `ProbabilityTheory.naturalParamDomain_gaussianLoc`, `ProbabilityTheory.logPartition_gaussianLoc`, `ProbabilityTheory.expFamilyMeasure_gaussianLoc`, `ProbabilityTheory.expFamilyMeanParam_gaussianLoc`, `ProbabilityTheory.expFamilyCovMatrix_gaussianLoc`, `ProbabilityTheory.isMinimalExpFamily_gaussianLoc`.

**Literature-linked results**

- *theorem, exact match* — Convexity of natural parameter domain, positive definiteness of covariance under minimality, partial-derivative cumulant identities, strict convexity of log-partition, and characterization/uniqueness of weighted MLE. (10 declarations; Brown 1986)

**Sources**: [Brown 1986](https://doi.org/10.1214/lnms/1215466757), *Fundamentals of statistical exponential families with applications in statistical decision theory*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*


### Exponential-Family Bregman Divergence and Kullback–Leibler Duality

`PaperLib.Statistics.ExponentialFamily.BregmanDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExponentialFamily/BregmanDuality.lean) · 18 public theorems · 2 definitions · 441 lines

Flags: 2 formalization caveats

This module defines canonical Euclidean exponential-family probability measures `euclidExpMeasure` and the log-partition Bregman divergence `euclidLogPartitionBregman`, establishing nonnegativity, definiteness for non-degenerate families, identification with single-parameter KL divergences, and exact equality with Mathlib's `InformationTheory.klDiv`:

1. **Exponential-family probability measures**: `euclidExpMeasure`, `isProbabilityMeasure_euclidExpMeasure`, and `euclidExpMeasure_oneDim_eq_spefMeasure`.
2. **Log-partition Bregman divergence**: `euclidLogPartitionBregman`, `euclidLogPartitionBregman_self`, 1D comparisons with `spefKLParam` and `spefKL`, `euclidLogPartitionBregman_nonneg`, `euclidLogPartitionBregman_pos_iff`, and `euclidLogPartitionBregman_eq_zero_iff`.
3. **Bregman–KL duality**: `integral_euclidExpPDF_log_ratio_eq_neg_bregman`, `logPartition_bregman_eq_klDivergence`, `klDiv_euclidExpMeasure_eq_zero_iff`, and the 1D Gaussian location examples (`euclidLogPartitionBregman_gaussianLoc`, `klDiv_gaussianReal_one_eq_bregman`, `gaussianLoc_bregman_eq_klDivergence`).

**Main definitions**

- `PaperLib.Statistics.ExponentialFamily.euclidExpMeasure`: canonical Euclidean exponential-family probability measure `ν.withDensity (fun y ↦ ENNReal.ofReal (euclidExpPDF ν h S ζ y))`.
- `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman`: Bregman divergence `A(ζ₁) - A(ζ₂) - ⟪μ(ζ₂), ζ₁ - ζ₂⟫` of the Euclidean log-partition function.

**Main results**

- `PaperLib.Statistics.ExponentialFamily.euclidExpMeasure_def`, `PaperLib.Statistics.ExponentialFamily.isProbabilityMeasure_euclidExpMeasure`, `PaperLib.Statistics.ExponentialFamily.euclidExpMeasure_oneDim_eq_spefMeasure`.
- `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_def`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_apply`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_self`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_oneDim_eq_spefKLParam`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_oneDim_eq_spefKL`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_oneDim_spefMean_eq_spefKL`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_nonneg`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_pos_iff`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_eq_zero_iff`.
- `PaperLib.Statistics.ExponentialFamily.integral_euclidExpPDF_log_ratio_eq_neg_bregman`, `PaperLib.Statistics.ExponentialFamily.logPartition_bregman_eq_klDivergence`, `PaperLib.Statistics.ExponentialFamily.klDiv_euclidExpMeasure_eq_zero_iff`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartitionBregman_gaussianLoc`, `PaperLib.Statistics.ExponentialFamily.klDiv_gaussianReal_one_eq_bregman`, `PaperLib.Statistics.ExponentialFamily.gaussianLoc_bregman_eq_klDivergence`.

**Literature-linked results**

- *theorem, exact match* — Probability normalization, 1D KL parameter/mean identifications, nonnegativity and definiteness on int(Ω), integrated log-ratio identity, exact Bregman-KL duality KL(P_{ζ₁} || P_{ζ₂}) = D_A(ζ₂ || ζ₁), and Gaussian witness. (16 declarations; Amari 2009; Wainwright & Jordan 2008)

**Sources**: [Amari 2009](https://doi.org/10.1109/tit.2009.2030485), *$\alpha$-Divergence Is Unique, Belonging to Both $f$-Divergence and Bregman Divergence Classes*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Brown 1986](https://doi.org/10.1214/lnms/1215466757), *Fundamentals of statistical exponential families with applications in statistical decision theory*


### Chernoff Information Index and Order-Reversal Minimization for 1D Exponential Families

`PaperLib.Statistics.ExponentialFamily.ChernoffIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExponentialFamily/ChernoffIndex.lean) · 47 public theorems · 3 definitions · 996 lines

Weighted midpoint, weighted Chernoff information index, and Kullback–Leibler ratio for canonical single-parameter exponential families (SPEFs) on $\mathbb{R}$, building on `PaperLib.Statistics.ExponentialFamily.SingleParameter`.

**Main declarations**

- Weighted midpoint: `ProbabilityTheory.spefWeightedMidpoint`, `ProbabilityTheory.spefWeightedMidpoint_comm`, `ProbabilityTheory.spefWeightedMidpoint_self`, `ProbabilityTheory.spefWeightedMidpoint_zero_left`, `ProbabilityTheory.spefWeightedMidpoint_zero_right`, `ProbabilityTheory.spefWeightedMidpoint_smul`, `ProbabilityTheory.spefWeightedMidpoint_mem_Ioo`, `ProbabilityTheory.spefWeightedMidpoint_mem_Icc`, `ProbabilityTheory.spefWeightedMidpoint_mem_spefMeanDomain`, `ProbabilityTheory.hasDerivAt_spefWeightedMidpoint_left`, `ProbabilityTheory.hasDerivAt_spefWeightedMidpoint_right`, `ProbabilityTheory.strictMonoOn_spefWeightedMidpoint_left`, `ProbabilityTheory.strictAntiOn_spefWeightedMidpoint_left`, `ProbabilityTheory.strictAntiOn_spefWeightedMidpoint_right`, `ProbabilityTheory.strictMonoOn_spefWeightedMidpoint_right`.
- Weighted Chernoff index and KL ratio: `ProbabilityTheory.spefChernoffIndex`, `ProbabilityTheory.spefChernoffIndex_comm`, `ProbabilityTheory.spefChernoffIndex_self`, `ProbabilityTheory.spefChernoffIndex_zero_left`, `ProbabilityTheory.spefChernoffIndex_zero_right`, `ProbabilityTheory.spefChernoffIndex_smul`, `ProbabilityTheory.spefChernoffIndex_nonneg`, `ProbabilityTheory.spefChernoffIndex_pos_iff`, `ProbabilityTheory.spefKLRatio`, `ProbabilityTheory.spefKLRatio_smul`, `ProbabilityTheory.spefKLRatio_pos`.
- Variational minimization and order-reversal infima: `ProbabilityTheory.weighted_spefKL_gt_spefChernoffIndex`, `ProbabilityTheory.weighted_spefKL_ge_spefChernoffIndex`, `ProbabilityTheory.isMinOn_weighted_spefKL_weightedMidpoint`, `ProbabilityTheory.eq_spefWeightedMidpoint_of_isMinOn_weighted_spefKL`, `ProbabilityTheory.spefChernoffIndex_le_weighted_spefKL_of_le`, `ProbabilityTheory.sInf_weighted_spefKL_of_lt_eq_spefChernoffIndex`, `ProbabilityTheory.sInf_weighted_spefKL_of_le_eq_spefChernoffIndex`.
- Envelope derivatives, monotonicity, and concavity: `ProbabilityTheory.hasDerivAt_spefChernoffIndex_left`, `ProbabilityTheory.hasDerivAt_spefChernoffIndex_right`, `ProbabilityTheory.strictMonoOn_spefChernoffIndex_left`, `ProbabilityTheory.strictMonoOn_spefChernoffIndex_right`, `ProbabilityTheory.strictAntiOn_spefKLRatio_left`, `ProbabilityTheory.strictMonoOn_spefKLRatio_right`, `ProbabilityTheory.tendsto_spefKLRatio_left_zero_atTop`, `ProbabilityTheory.concaveOn_spefChernoffIndex`, `ProbabilityTheory.concaveOn_spefChernoffIndex_pos`.
- Unit-variance Gaussian location witness: `ProbabilityTheory.spefChernoffIndex_gaussianLoc`, `ProbabilityTheory.spefKLRatio_gaussianLoc`.

**Literature-linked results**

- *theorem, exact match* — Variational characterization of the Chernoff information index as the unique minimum of weighted KL divergence attained at the weighted midpoint. (5 declarations; Nielsen 2013)

**Sources**: [Chernoff 1952](https://doi.org/10.1214/aoms/1177729330), *A Measure of Asymptotic Efficiency for Tests of a Hypothesis Based on the sum of Observations*; [Nielsen 2013](https://doi.org/10.1109/lsp.2013.2243726), *An Information-Geometric Characterization of Chernoff Information*; [Cover & Thomas 2006](https://doi.org/10.1002/047174882x), *Elements of Information Theory*


### Linear Mixture and Exponential Linear Mixture Families

`PaperLib.Statistics.ExponentialFamily.LinearMixture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExponentialFamily/LinearMixture.lean) · 39 public theorems · 7 definitions · 1,480 lines

Coordinate-free theory of linear mixture (LM) families and exponential linear mixture (ELM) families on finite-dimensional real inner product spaces. Given a canonical kernel density `k₀ : E → Y → ℝ` and a mixing probability measure `τ` on continuous linear operators `F →L[ℝ] E`, a linear mixture density is `y ↦ ∫ ℓ, k₀ (ℓ ξ) y ∂τ`. All theorems are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- Core definitions: `ProbabilityTheory.linearMixtureDensity`, `ProbabilityTheory.lmCondWeight`, `ProbabilityTheory.lmMarginalWeight`, `ProbabilityTheory.lmAdjointGradA`, `ProbabilityTheory.lmWeightedGradA`, `ProbabilityTheory.lmRegLogRatioObj`, `ProbabilityTheory.IsDirectionallyContinuousOn`, `ProbabilityTheory.ContinuousOn.isDirectionallyContinuousOn`, `ProbabilityTheory.exists_isDirectionallyContinuousOn_witness`.
- Basic LM properties: `ProbabilityTheory.image_subset_interior_euclidNatDomain_of_surjective`, `ProbabilityTheory.linearMixtureDensity_pos`, `ProbabilityTheory.lmCondWeight_nonneg`, `ProbabilityTheory.lmMarginalWeight_nonneg`, `ProbabilityTheory.lmCondWeight_integral_eq`, `ProbabilityTheory.integrable_lmCondWeight_prod`, `ProbabilityTheory.integrable_lmMarginalWeight`, `ProbabilityTheory.integral_lmMarginalWeight_eq_one`, `ProbabilityTheory.lmMarginalWeight_pos`.
- Monotonic decrease conditions: `ProbabilityTheory.lm_pointwise_logRatio_ge`, `ProbabilityTheory.lm_logRatio_ge_sum`, `ProbabilityTheory.lm_monotonic_decrease_of_tau_and_xi`, `ProbabilityTheory.lmRegLogRatioObj_self`, `ProbabilityTheory.lm_xi_cond_of_isMaxOn_regLogRatioObj`.
- Core ELM argmax equivalence: `ProbabilityTheory.lmRegLogRatioObj_sub_ge_inner`, `ProbabilityTheory.isMaxOn_lmRegLogRatioObj_of_eq`, `ProbabilityTheory.eq_of_isMaxOn_lmRegLogRatioObj`, `ProbabilityTheory.isMaxOn_lmRegLogRatioObj_iff`, `ProbabilityTheory.inner_sub_lmWeightedGradA_pos`, `ProbabilityTheory.injOn_lmWeightedGradA`.

**Literature-linked results**

- *theorem, close match* — Variational log-ratio lower bounds, monotone descent, first-order optimality, uniqueness, and strict monotonicity / injectivity of the weighted gradient map. (6 declarations; Wainwright & Jordan 2008)

**Sources**: [Brown 1986](https://doi.org/10.1214/lnms/1215466757), *Fundamentals of statistical exponential families with applications in statistical decision theory*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Exponential-Family Slice Reductions and Full-Domain Log-Partition Convexity

`PaperLib.Statistics.ExponentialFamily.LogPartitionConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExponentialFamily/LogPartitionConvexity.lean) · 31 public theorems · 2 definitions · 842 lines

Flags: 1 formalization caveat

This module develops one-dimensional identifications, directional slice reductions on arbitrary real inner product spaces, and full-domain convexity via Hölder's inequality for canonical exponential families (`PaperLib.Statistics.ExponentialFamily.AlphaMaximization` and `PaperLib.Statistics.ExponentialFamily.SingleParameter`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **One-dimensional equivalence**: identifying `euclidExpIntegrand`, `euclidPartitionFn`, `euclidLogPartition`, `euclidNatDomain`, `euclidExpPDF`, `euclidExpMean`, `euclidExpCovOp`, and `IsNonDegenerateExpFamily` at `E = ℝ`, `S = id` with their single-parameter (`Fin 1`) counterparts.
2. **Directional-slice reductions**: defining `sliceStat` and `sliceBaseMeasure` on arbitrary real inner product spaces `E`, reducing partition functions, log-partition functions, natural parameter domains, directional means (without finite-dimensionality), and directional variances along rays `θ • u` to single-parameter exponential families.
3. **Full-domain convexity via Hölder's inequality**: proving `euclidPartitionFn_rpow_le`, `convex_euclidNatDomain_of_holder`, `euclidLogPartition_convexOn_domain` (without `[FiniteDimensional ℝ E]`), `spefPartitionFn_rpow_le`, and `spefLogPartition_convex_domain` on the full natural parameter domain (including boundary points), witnessed by `invSq_spefNaturalDomain_not_isOpen_and_convex`.

**Main definitions**

- `PaperLib.Statistics.ExponentialFamily.sliceStat`: directional scalar sufficient statistic `y ↦ ⟪u, S y⟫`.
- `PaperLib.Statistics.ExponentialFamily.sliceBaseMeasure`: pushforward slice base measure `(ν.withDensity (fun y ↦ ENNReal.ofReal (h y))).map (sliceStat S u)` on `ℝ`.

**Main results**

- `PaperLib.Statistics.ExponentialFamily.euclidExpIntegrand_oneDim_eq`, `PaperLib.Statistics.ExponentialFamily.euclidPartitionFn_oneDim_eq_spefPartitionFn`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartition_oneDim_eq_spefLogPartition`, `PaperLib.Statistics.ExponentialFamily.mem_euclidNatDomain_oneDim_iff`, `PaperLib.Statistics.ExponentialFamily.euclidNatDomain_oneDim_eq_spefNaturalDomain`, `PaperLib.Statistics.ExponentialFamily.euclidExpPDF_oneDim_eq`, `PaperLib.Statistics.ExponentialFamily.euclidExpMean_oneDim_eq_spefMean`, `PaperLib.Statistics.ExponentialFamily.euclidExpCovOp_oneDim_apply`, `PaperLib.Statistics.ExponentialFamily.euclidExpCovOp_oneDim_eq_spefVar`, `PaperLib.Statistics.ExponentialFamily.isNonDegenerateExpFamily_oneDim_implies_isMinimalSPEF`.
- `PaperLib.Statistics.ExponentialFamily.sliceStat_def`, `PaperLib.Statistics.ExponentialFamily.sliceStat_apply`, `PaperLib.Statistics.ExponentialFamily.measurable_sliceStat`, `PaperLib.Statistics.ExponentialFamily.sliceBaseMeasure_def`, `PaperLib.Statistics.ExponentialFamily.euclidPartitionFn_smul_eq_spefPartitionFn`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartition_smul_eq_spefLogPartition`, `PaperLib.Statistics.ExponentialFamily.mem_euclidNatDomain_smul_iff_mem_spefNaturalDomain`, `PaperLib.Statistics.ExponentialFamily.euclidPartitionFn_sliceCarrier_smul_eq_spefPartitionFn`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartition_sliceCarrier_smul_eq_spefLogPartition`, `PaperLib.Statistics.ExponentialFamily.mem_euclidNatDomain_sliceCarrier_smul_iff`, `PaperLib.Statistics.ExponentialFamily.inner_euclidExpMean_smul_eq_spefMean`, `PaperLib.Statistics.ExponentialFamily.inner_euclidExpMean_smul_eq_spefMean_of_mem_interior`, `PaperLib.Statistics.ExponentialFamily.inner_euclidExpCovOp_smul_eq_spefVar`.
- `PaperLib.Statistics.ExponentialFamily.euclidPartitionFn_rpow_le`, `PaperLib.Statistics.ExponentialFamily.convex_euclidNatDomain_of_holder`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartition_convexOn_domain`, `PaperLib.Statistics.ExponentialFamily.convex_euclidNatDomain_of_measurable`, `PaperLib.Statistics.ExponentialFamily.euclidLogPartition_convexOn_domain_of_measurable`, `PaperLib.Statistics.ExponentialFamily.spefPartitionFn_rpow_le`, `PaperLib.Statistics.ExponentialFamily.spefLogPartition_convex_domain`, `PaperLib.Statistics.ExponentialFamily.invSq_spefNaturalDomain_not_isOpen_and_convex`.

**Literature-linked results**

- *theorem, exact match* — One-dimensional identification, directional-slice reductions for partition/log-partition/moments, Hölder log-convexity on full natural domains including boundary points, and non-open domain witness. (31 declarations; Brown 1986; Wainwright & Jordan 2008)

**Sources**: [Brown 1986](https://doi.org/10.1214/lnms/1215466757), *Fundamentals of statistical exponential families with applications in statistical decision theory*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*


### Single-Parameter Exponential Families and Kullback–Leibler Geometry

`PaperLib.Statistics.ExponentialFamily.SingleParameter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExponentialFamily/SingleParameter.lean) · 65 public theorems · 13 definitions · 828 lines

Canonical single-parameter exponential families (SPEFs) on $\mathbb{R}$ with base measure $\nu$, nonnegative measurable carrier density $a : \mathbb{R} \to \mathbb{R}$, and identity sufficient statistic $T(x) = x$, built as the $q = 1$ specialization of `PaperLib.Statistics.ExponentialFamily.Basic`.

**Main declarations**

- Core 1D SPEF definitions and normalization: `ProbabilityTheory.spefStat`, `ProbabilityTheory.spefPartitionFn`, `ProbabilityTheory.spefLogPartition`, `ProbabilityTheory.spefNaturalDomain`, `ProbabilityTheory.convex_spefNaturalDomain`, `ProbabilityTheory.spefMeasure`, `ProbabilityTheory.spefMean`, `ProbabilityTheory.spefVar`, `ProbabilityTheory.IsMinimalSPEF`, `ProbabilityTheory.isProbabilityMeasure_spefMeasure`.
- Derivatives, convexity, strict monotonicity, and inverse mean map: `ProbabilityTheory.hasDerivAt_spefLogPartition`, `ProbabilityTheory.hasDerivAt_spefMean`, `ProbabilityTheory.continuousOn_spefMean`, `ProbabilityTheory.spefVar_nonneg`, `ProbabilityTheory.spefVar_pos`, `ProbabilityTheory.strictMonoOn_spefMean`, `ProbabilityTheory.convexOn_spefLogPartition`, `ProbabilityTheory.strictConvexOn_spefLogPartition`, `ProbabilityTheory.spefMeanDomain`, `ProbabilityTheory.convex_spefMeanDomain`, `ProbabilityTheory.isOpen_spefMeanDomain`, `ProbabilityTheory.spefThetaOfMean`, `ProbabilityTheory.spefThetaOfMean_mem`, `ProbabilityTheory.spefMean_spefThetaOfMean`, `ProbabilityTheory.spefThetaOfMean_spefMean`, `ProbabilityTheory.strictMonoOn_spefThetaOfMean`, `ProbabilityTheory.continuousAt_spefThetaOfMean`, `ProbabilityTheory.continuousOn_spefThetaOfMean`, `ProbabilityTheory.hasDerivAt_spefThetaOfMean`.
- Kullback–Leibler divergence in natural and mean parameterizations: `ProbabilityTheory.spefKLParam`, `ProbabilityTheory.spefKL`, `ProbabilityTheory.klDiv_spefMeasure_eq`, `ProbabilityTheory.spefKLParam_self`, `ProbabilityTheory.spefKL_self`, `ProbabilityTheory.spefKLParam_nonneg`, `ProbabilityTheory.spefKL_nonneg`, `ProbabilityTheory.spefKLParam_eq_zero_iff`, `ProbabilityTheory.spefKL_eq_zero_iff`, `ProbabilityTheory.spefKL_pos_iff`, `ProbabilityTheory.hasDerivAt_spefKL_left`, `ProbabilityTheory.hasDerivAt_spefKL_right`, `ProbabilityTheory.strictAntiOn_spefKL_right`, `ProbabilityTheory.strictMonoOn_spefKL_right`.
- Unit-variance Gaussian location witness: `ProbabilityTheory.spefNaturalDomain_gaussianLoc`, `ProbabilityTheory.spefLogPartition_gaussianLoc`, `ProbabilityTheory.spefMeasure_gaussianLoc`, `ProbabilityTheory.spefMean_gaussianLoc`, `ProbabilityTheory.spefVar_gaussianLoc`, `ProbabilityTheory.isMinimalSPEF_gaussianLoc`, `ProbabilityTheory.spefMeanDomain_gaussianLoc`, `ProbabilityTheory.spefThetaOfMean_gaussianLoc`, `ProbabilityTheory.spefKL_gaussianLoc`.

**Literature-linked results**

- *theorem, exact match* — Cumulant derivative identities, strict convexity of log-partition, diffeomorphic bijection between natural and mean parameter domains, and nonnegativity/definiteness of KL divergence. (9 declarations; Brown 1986)

**Sources**: [Brown 1986](https://doi.org/10.1214/lnms/1215466757), *Fundamentals of statistical exponential families with applications in statistical decision theory*; [Lehmann & Casella 1998](https://doi.org/10.1007/b98854), *Theory of Point Estimation*


### Multivariate Weibull Exponential Family Bridge

`PaperLib.Statistics.ExponentialFamily.Weibull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/ExponentialFamily/Weibull.lean) · 22 public theorems · 2 definitions · 506 lines

Connects the multivariate independent Weibull distribution `ProbabilityTheory.multivariateWeibullMeasure` to the general canonical exponential family infrastructure (`ProbabilityTheory.expFamilyMeasure`, `ProbabilityTheory.IsMinimalExpFamily`, and `ProbabilityTheory.weightedExpFamilyLogLik`) on the open negative orthant `(-∞, 0)^d`.

**Main declarations**

- Negative orthant domain: `ProbabilityTheory.weibullNegOrthant`, `ProbabilityTheory.weibullNegOrthant_def`, `ProbabilityTheory.mem_weibullNegOrthant_iff`, `ProbabilityTheory.isOpen_weibullNegOrthant`, `ProbabilityTheory.convex_weibullNegOrthant`, `ProbabilityTheory.weibullNaturalParam_mem_weibullNegOrthant`, `ProbabilityTheory.injOn_weibullNaturalParam`, `ProbabilityTheory.weibullNegOrthant_subset_naturalParamDomain`.
- Partition function, density, and measure bridge: `ProbabilityTheory.partitionFn_weibull_eq`, `ProbabilityTheory.logPartition_weibull_eq`, `ProbabilityTheory.expFamilyPDFReal_weibull_eq`, `ProbabilityTheory.expFamilyMeasure_weibull_eq`.
- Mean parameter, diagonal covariance, and minimality: `ProbabilityTheory.expFamilyMeanParam_weibull_eq`, `ProbabilityTheory.expFamilyMeanParam_weibull_naturalParam`, `ProbabilityTheory.expFamilyCovMatrix_weibull_eq`, `ProbabilityTheory.isMinimalExpFamily_weibull`.
- Reparameterized weighted maximum likelihood in scale parameters: `ProbabilityTheory.weibullWeightedLogLik`, `ProbabilityTheory.weibullWeightedLogLik_def`, `ProbabilityTheory.weibullWeightedLogLik_apply`, `ProbabilityTheory.isMaxOn_weibullWeightedLogLik_iff`, `ProbabilityTheory.unique_isMaxOn_weibullWeightedLogLik`, `ProbabilityTheory.existsUnique_isMaxOn_weibullWeightedLogLik`.
- Concrete three-dimensional witness: `ProbabilityTheory.witness_fin_three_weibullBridge`, `ProbabilityTheory.witness_fin_three_weibullWeightedMLE`.

**Literature-linked results**

- *theorem, exact match* — Minimal canonical exponential-family identification of the fixed-shape multivariate Weibull model and existence/uniqueness of weighted MLE. (5 declarations; Brown 1986)

**Sources**: Johnson, Kotz & Balakrishnan 1994, *Continuous Univariate Distributions, Vol. 1*; [Brown 1986](https://doi.org/10.1214/lnms/1215466757), *Fundamentals of statistical exponential families with applications in statistical decision theory*


