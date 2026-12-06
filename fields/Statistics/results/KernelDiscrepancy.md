# Kernel Discrepancy

Area `PaperLib.Statistics.KernelDiscrepancy` of DeepMind's PaperLib: 9 modules, 132 public theorems, 37 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BridgeChiSquare` | 1 | Infinite-Rank Weighted Chi-Square Limit for the Independence Copula Bridge |
| `BridgeIsometry` | 5 | Wiener Isometry on Product Test Functions for the Independence Copula Bridge |
| `EmpiricalBridge` | 20 | Empirical Copula Bridge Projection and One-Dimensional IBP Identities |
| `GaussianBandwidthLimit` | 3 | Large-Bandwidth Asymptotics of the Gaussian Kernel MMD |
| `GaussianKernel` | 40 | Gaussian Radial Basis Kernel MMD on Euclidean Space |
| `GaussianQuadratic` | 22 | Hilbert-Space Gaussian Quadratic Norms and Infinite-Rank Covariance Criteria |
| `HadamardMmdLimit` | 22 | Multivariate Bernstein Approximation, Gaussian Functionals, and Hadamard MMD Limits |
| `IbpGaussianEmbedding` | 6 | Bounded `L²(ℝ^d)` Nuclear IBP Embedding of Empirical Process Functions |
| `IbpGaussianKernel` | 13 | Multivariate Integration-by-Parts Kernel Representation on the Unit Hypercube |

### Infinite-Rank Weighted Chi-Square Limit for the Independence Copula Bridge

`PaperLib.Statistics.KernelDiscrepancy.BridgeChiSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/BridgeChiSquare.lean) · 1 public theorems · 4 definitions · 623 lines

This module proves the infinite-rank Karhunen--Loève weighted chi-square series representation (`ProbabilityTheory.exists_pos_summable_map_norm_sq_eq_indepBridge`) for the Hilbert-embedded empirical copula bridge under the independence copula `MultivariateCopula.indep d` (`2 ≤ d`).

**Public declarations** (extracted from source; the module docstring lists none)

`exists_pos_summable_map_norm_sq_eq_indepBridge`

**Literature-linked results**

- *theorem, close match* — Infinite-rank weighted chi-square series law ∑_k λ_k Z_k² (λ_k > 0, ∑ λ_k &lt; ∞) for the squared Hilbert norm of the embedded empirical copula bridge under the d-variate independence copula (d ≥ 2). (1 declaration; Gretton, Borgwardt, Rasch et al. 2012; Fermanian, Radulovic & Wegkamp 2004)

**Sources**: [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Fermanian, Radulovic & Wegkamp 2004](https://doi.org/10.3150/bj/1099579158), *Weak convergence of empirical copula processes*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*


### Wiener Isometry on Product Test Functions for the Independence Copula Bridge

`PaperLib.Statistics.KernelDiscrepancy.BridgeIsometry` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/BridgeIsometry.lean) · 5 public theorems · 1 definitions · 917 lines

This module proves the Wiener isometry identity (`ProbabilityTheory.integral_sq_inner_ibpGaussianL2OpCont_indep`) evaluating the squared `L²(P_W)` inner product of the Hilbert-embedded empirical copula bridge under `MultivariateCopula.indep d` (`2 ≤ d`) against antisymmetric product test functions `piProdFun φ`:

1. **Product test functions in `L¹` and `L²`** (`ProbabilityTheory.piProdFun`, `ProbabilityTheory.integrable_piProdFun`, `ProbabilityTheory.memLp_piProdFun`).
2. **Pointwise and marginal-projected IBP evaluation**: expresses `⟪ibpGaussianL2OpCont σ hσ (indepBridgeProjCont d f), toLp (piProdFun φ)⟫_ℝ` in terms of one-dimensional Gaussian convolutions and their derivatives.
3. **Product Wiener isometry**: applies Fubini's theorem and the one-dimensional IBP identity `oneDim_min_ibp_identity` from `EmpiricalBridge` to compute the `P_W`-second moment.

**Public declarations** (extracted from source; the module docstring lists none)

`piProdFun`, `piProdFun_def`, `piProdFun_apply`, `integrable_piProdFun`, `memLp_piProdFun`, `integral_sq_inner_ibpGaussianL2OpCont_indep`

**Literature-linked results**

- *theorem, close match* — Exact Wiener covariance isometry for the L² inner product of the IBP-embedded independence empirical copula bridge against antisymmetric product test functions. (3 declarations; Fermanian, Radulovic & Wegkamp 2004)

**Sources**: [Fermanian, Radulovic & Wegkamp 2004](https://doi.org/10.3150/bj/1099579158), *Weak convergence of empirical copula processes*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*


### Empirical Copula Bridge Projection and One-Dimensional IBP Identities

`PaperLib.Statistics.KernelDiscrepancy.EmpiricalBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/EmpiricalBridge.lean) · 20 public theorems · 5 definitions · 1,114 lines

This module develops the functional analytic ingredients for the independence kernel-discrepancy bridge (completed in `BridgeChiSquare`):

1. **Independence copula bridge projection** (`ProbabilityTheory.cubeCdf_indep_eq`, `ProbabilityTheory.continuous_cubeCdf_indep`, `ProbabilityTheory.indepBridgeProjCont`): computes the hypercube CDF of `(MultivariateCopula.indep d).unitProbMeasure` and defines the bounded linear projection on `C(Cube01 d, ℝ)` subtracting the first-order independence marginal terms.
2. **`L²(P_W)` integrability and centering without Fernique**: proves that `X := (ibpGaussianL2OpCont σ hσ).comp (indepBridgeProjCont d)` satisfies `MemLp X 2 P_W` and `∫ f, X f ∂P_W = 0` via Cauchy--Schwarz in the hypercube variable and Tonelli's theorem.
3. **One-dimensional Gaussian convolution IBP identities** (`ProbabilityTheory.ibpGaussConv`, `ProbabilityTheory.ibpGaussConvDeriv`, `ProbabilityTheory.oneDim_min_ibp_identity`): establishes the one-dimensional Brownian-sheet minimum-kernel integration-by-parts identity used by `BridgeIsometry` and `BridgeChiSquare`.

**Public declarations** (extracted from source; the module docstring lists none)

`cubeCdf_indep_eq`, `continuous_cubeCdf_indep`, `continuous_update_one`, `indepBridgeProjCont`, `indepBridgeProjCont_def`, `indepBridgeProjCont_apply`, `abs_deriv_gaussian_le`, `ibpKernelProd`, `ibpKernelProd_def`, `continuous_ibpKernelProd`, `continuous_slice`, `continuous_eval_comp`, `lintegral_eval_sq_pinnedBridgeLaw_le_one`, `memLp_ibpGaussianL2OpCont_indep_pinnedBridgeLaw`, `integral_ibpGaussianL2OpCont_indep_pinnedBridgeLaw`, `ibpGaussConv`, `ibpGaussConv_def`, `ibpGaussConvDeriv`, `ibpGaussConvDeriv_def`, `continuous_ibpGaussConv`, `continuous_ibpGaussConvDeriv`, `integral_unitInterval_ibpGaussConvDeriv_mul_coe`, `ibpGaussConv_antisymm`, `oneDim_min_ibp_identity`

**Literature-linked results**

- *theorem, close match* — Deheuvels–Fermanian empirical copula bridge projection under the d-dimensional independence copula and one-dimensional Brownian-bridge min(s, t) - s t integration-by-parts identities. (4 declarations; Fermanian, Radulovic & Wegkamp 2004; Nelsen 1999)

**Sources**: [Fermanian, Radulovic & Wegkamp 2004](https://doi.org/10.3150/bj/1099579158), *Weak convergence of empirical copula processes*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*


### Large-Bandwidth Asymptotics of the Gaussian Kernel MMD

`PaperLib.Statistics.KernelDiscrepancy.GaussianBandwidthLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/GaussianBandwidthLimit.lean) · 3 public theorems · 0 definitions · 818 lines

This module establishes the fourth-order large-bandwidth limit (`σ → ∞`) of the squared Gaussian radial basis kernel maximum mean discrepancy (`ProbabilityTheory.gaussianMmdSq`) on `EuclideanSpace ℝ (Fin d)` for bounded-support probability measures with matching first and second one-dimensional coordinate moments: \[ \lim_{\sigma \to \infty} \sigma^4\, \mathrm{MMD}_{\sqrt{2}\,\sigma}^2(\mu, \nu) = \sum_{1 \le i &lt; j \le d} \bigl(\mathrm{Cov}_{\mu}(X_i, X_j) - \mathrm{Cov}_{\nu}(X_i, X_j)\bigr)^2. \] Crucially, equal one-dimensional first and second moments force all second-order (`σ⁻²`) terms and all diagonal fourth-order (`i = j`, including third and fourth marginal moments) terms in the Taylor expansion of `exp(-‖x - y‖² / (2σ²))` to cancel identically, leaving only the squared off-diagonal covariance differences.

**Main declarations**

- `ProbabilityTheory.tendsto_mul_pow_four_gaussianMmdSq`: fourth-order large-bandwidth limit of `σ ^ 4 * gaussianMmdSq (√2 * σ) μ ν` for bounded-support probability measures with equal one-dimensional first and second coordinate moments.
- `ProbabilityTheory.cov_sub_sq_sum_pos_of_ne`: strict positivity of the limiting off-diagonal covariance discrepancy whenever `μ` and `ν` differ on some coordinate pair `(i, j)` with `i < j`.
- `ProbabilityTheory.exists_prob_tendsto_mul_pow_four_gaussianMmdSq_pos`: non-vacuity witness on `EuclideanSpace ℝ (Fin 2)` exhibiting bounded-support probability measures with equal first and second coordinate moments and strictly positive fourth-order scaling limit `4`.

**Literature-linked results**

- *theorem, close match* — Large-bandwidth σ⁴ scaling asymptotics of squared Gaussian RBF Maximum Mean Discrepancy converging to squared Euclidean/Frobenius mean-and-covariance discrepancy. (3 declarations; Gretton, Borgwardt, Rasch et al. 2012; Sriperumbudur, Gretton, Fukumizu et al. 2010)

**Sources**: [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Sriperumbudur, Gretton, Fukumizu et al. 2010](https://doi.org/10.5555/1756006.1859901), *Hilbert Space Embeddings and Metrics on Probability Measures*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*


### Gaussian Radial Basis Kernel MMD on Euclidean Space

`PaperLib.Statistics.KernelDiscrepancy.GaussianKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/GaussianKernel.lean) · 40 public theorems · 5 definitions · 1,261 lines

This module develops the Gaussian radial basis kernel maximum mean discrepancy (MMD) on `EuclideanSpace ℝ (Fin d)` and establishes its fundamental analytic, Fourier, and copula properties:

1. **Canonical Euclidean bridge and Gaussian kernel MMD** (`ProbabilityTheory.toEuclidean`, `ProbabilityTheory.gaussianMmdSq`, `ProbabilityTheory.gaussianMmd`): continuous linear equivalence `(Fin d → ℝ) ≃L[ℝ] EuclideanSpace ℝ (Fin d)`, lift of `RKHS.gaussianKernel` to `RKHS.OfKernel`, feature-map integrability for finite measures, and the double-integral energy representation.
2. **Convolution and Fourier representations, characteristicness, and stability**: convolution identity, squared mean-function integral, Fourier representation via the Gaussian characteristic function, strict characteristicness on Borel probability measures, continuity under weak convergence, and Lipschitz stability in inverse-squared bandwidth on bounded-support measures.
3. **Exact `[0, 1]` 1D kernel integrals and copula discrepancy**: closed-form normal-CDF evaluation of `[0, 1]` kernel integrals and the discrepancy between the Fréchet upper copula and independence copula.
4. **Non-vacuity and sharpness witnesses**: explicit closed-form MMD for Dirac measures, strict positivity for distinct points at nonzero bandwidth, and collapse of characteristicness at `σ = 0`.

**Main declarations**

- `ProbabilityTheory.toEuclidean`, `ProbabilityTheory.toEuclidean_def`, `ProbabilityTheory.toEuclidean_apply`, `ProbabilityTheory.toEuclidean_symm_apply`, `ProbabilityTheory.continuous_toEuclidean`, `ProbabilityTheory.measurable_toEuclidean`, `ProbabilityTheory.measurable_toEuclidean_symm`, `ProbabilityTheory.volume_preserving_toEuclidean`, `ProbabilityTheory.volume_preserving_toEuclidean_symm`
- `ProbabilityTheory.gaussianMmdSq`, `ProbabilityTheory.gaussianMmd`, `ProbabilityTheory.gaussianMmdSq_def`, `ProbabilityTheory.gaussianMmd_def`, `ProbabilityTheory.gaussianMmdSq_eq_rkhs_mmd_sq`, `ProbabilityTheory.gaussianMmdSq_nonneg`, `ProbabilityTheory.gaussianMmdSq_self`, `ProbabilityTheory.gaussianMmdSq_comm`, `ProbabilityTheory.gaussianMmd_nonneg`, `ProbabilityTheory.gaussianMmd_self`, `ProbabilityTheory.gaussianMmd_comm`, `ProbabilityTheory.gaussianMmd_eq_rkhs_mmd`, `ProbabilityTheory.gaussianMmd_triangle`, `ProbabilityTheory.integrable_featureMap_gaussianKernel`, `ProbabilityTheory.gaussianMmdSq_eq_double_integral`
- `ProbabilityTheory.gaussianKernel_double_conv`, `ProbabilityTheory.gaussianMmdSq_eq_integral_sq_mean`
- `ProbabilityTheory.gaussianKernel_eq_fourier`, `ProbabilityTheory.gaussianKernel_eq_fourier_real`, `ProbabilityTheory.gaussianMmdSq_eq_fourier`, `ProbabilityTheory.gaussianMmdSq_eq_zero_iff`
- `ProbabilityTheory.tendsto_gaussianMmdSq_of_tendsto`, `ProbabilityTheory.abs_gaussianMmdSq_sub_le_of_closedBall`, `ProbabilityTheory.tendsto_gaussianMmdSq_bandwidth`
- `ProbabilityTheory.gaussianKappa`, `ProbabilityTheory.gaussianKappa_def`, `ProbabilityTheory.gaussianLambda`, `ProbabilityTheory.gaussianLambda_def`, `ProbabilityTheory.intervalIntegral_gaussianKernel_unitInterval`, `ProbabilityTheory.intervalIntegral_intervalIntegral_gaussianKernel_unitInterval`, `ProbabilityTheory.gaussianMmdSq_frechetUpper_indep`, `ProbabilityTheory.gaussianMmdSq_frechetUpper_indep_pos`
- `ProbabilityTheory.gaussianMmdSq_dirac_dirac`, `ProbabilityTheory.gaussianMmdSq_dirac_ne_pos`, `ProbabilityTheory.gaussianMmdSq_zero`, `ProbabilityTheory.exists_prob_ne_gaussianMmdSq_zero`

**Literature-linked results**

- *theorem, exact match* — Gaussian RBF Maximum Mean Discrepancy on ℝ^d, Bochner Fourier integral representation, characteristic metric property, and closed-form normal-CDF discrepancy between the Fréchet upper and independence copulas. (7 declarations; Gretton, Borgwardt, Rasch et al. 2012; Sriperumbudur, Gretton, Fukumizu et al. 2010)

**Sources**: [Gretton, Borgwardt, Rasch et al. 2012](https://doi.org/10.5555/2188385.2188410), *A kernel two-sample test*; [Sriperumbudur, Gretton, Fukumizu et al. 2010](https://doi.org/10.5555/1756006.1859901), *Hilbert Space Embeddings and Metrics on Probability Measures*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*


### Hilbert-Space Gaussian Quadratic Norms and Infinite-Rank Covariance Criteria

`PaperLib.Statistics.KernelDiscrepancy.GaussianQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/GaussianQuadratic.lean) · 22 public theorems · 1 definitions · 814 lines

This module develops the distribution theory of squared norms of centered Gaussian random elements in separable real Hilbert spaces and provides analytical criteria for verifying Gaussianity and infinite covariance rank in empirical-process and kernel-discrepancy asymptotics:

1. **Standard Gaussian sequence measure and weighted chi-square series** (`ProbabilityTheory.stdNormalSeqMeasure`): the countable product measure `Measure.infinitePi (fun _ : ℕ ↦ gaussianReal 0 1)` on `ℕ → ℝ`, whose coordinate projections are mutually independent standard normal variables. For any summable nonnegative weight sequence `lam : ℕ → ℝ`, the series `∑' i : ℕ, lam i * (z i) ^ 2` is Borel measurable, converges almost surely under `stdNormalSeqMeasure`, is Bochner integrable, and has expectation `∑' i : ℕ, lam i`.
2. **Karhunen–Loève chi-square series for infinite-rank centered Hilbert Gaussians** (`ProbabilityTheory.IsGaussian.exists_pos_summable_map_norm_sq_eq`): for any centered Gaussian Borel probability measure `μ` on a second-countable complete real Hilbert space `H` whose centered covariance operator `centeredCovarianceOperator μ` does not have finite-dimensional range, there exists a sequence `lam : ℕ → ℝ` of **strictly positive** summable eigenvalues summing to `(centeredCovarianceOperator μ).operatorTrace` such that the law of `‖x‖ ^ 2` (and of `c * ‖x‖ ^ 2` for every `c > 0`) under `μ` equals the law of `∑' i, lam i * (z i) ^ 2` (and `∑' i, (c * lam i) * (z i) ^ 2`) under `stdNormalSeqMeasure`. We complement this with a negative sharpness witness on `Measure.dirac 0` and a nontrivial infinite-dimensional witness on `ℓ^2(ℕ, ℝ)`.
3. **Gaussian pushforward and Gram-matrix infinite-rank criteria** (`ProbabilityTheory.isGaussian_map_of_forall_inner_tendsto_l2`, `ProbabilityTheory.not_finiteDimensional_range_centeredCovarianceOperator`, `ProbabilityTheory.not_finiteDimensional_range_of_integral_gram_isUnit_det`): (a) if a centered square-integrable Hilbert-space random element `X` has all inner products `ω ↦ ⟪X ω, h⟫_ℝ` equal to `L^2(P)`-limits of centered Gaussian real random variables, then `P.map X` is a centered Gaussian Borel measure on `H`; (b) if for every `N : ℕ` there exist `N` test vectors whose covariance Gram matrix is invertible (in particular, strictly diagonally dominant via `ProbabilityTheory.isUnit_det_of_strictDiagDom`), then `centeredCovarianceOperator μ` has infinite-dimensional range.

**Main declarations**

- `ProbabilityTheory.stdNormalSeqMeasure`, `ProbabilityTheory.stdNormalSeqMeasure_def`, `ProbabilityTheory.instIsProbabilityMeasureStdNormalSeqMeasure`, `ProbabilityTheory.iIndepFun_eval_stdNormalSeqMeasure`, `ProbabilityTheory.map_eval_stdNormalSeqMeasure`, `ProbabilityTheory.hasLaw_eval_stdNormalSeqMeasure`, `ProbabilityTheory.integral_eval_stdNormalSeqMeasure`, `ProbabilityTheory.integral_sq_eval_stdNormalSeqMeasure`.
- `ProbabilityTheory.measurable_tsum_mul_sq`, `ProbabilityTheory.ae_summable_mul_sq_stdNormalSeqMeasure`, `ProbabilityTheory.integrable_tsum_mul_sq_stdNormalSeqMeasure`, `ProbabilityTheory.integral_tsum_mul_sq_stdNormalSeqMeasure`.
- `ProbabilityTheory.IsGaussian.exists_pos_summable_map_norm_sq_eq`, `ProbabilityTheory.IsGaussian.exists_pos_summable_map_const_mul_norm_sq_eq`, `ProbabilityTheory.not_exists_pos_summable_dirac_zero_map_norm_sq_eq`, `ProbabilityTheory.exists_hilbertGaussian_l2Nat_norm_sq_series`.
- `ProbabilityTheory.isGaussian_map_of_forall_inner_tendsto_l2`, `ProbabilityTheory.isUnit_det_of_strictDiagDom`, `ProbabilityTheory.inner_centeredCovarianceOperator_of_integral_eq_zero`, `ProbabilityTheory.not_finiteDimensional_range_of_gram_isUnit_det`, `ProbabilityTheory.not_finiteDimensional_range_centeredCovarianceOperator`, `ProbabilityTheory.not_finiteDimensional_range_of_integral_gram_isUnit_det`, `ProbabilityTheory.not_finiteDimensional_range_of_gram_strictDiagDom`, `ProbabilityTheory.exists_pos_summable_map_norm_sq_eq_of_tendsto_l2_of_gram`.

**Literature-linked results**

- *theorem, close match* — Karhunen–Loève weighted chi-square series expansion ∑_k λ_k Z_k² for squared norms of centered Hilbert-space Gaussian elements and Gram-determinant criteria for infinite-rank covariance operators. (4 declarations; van der Vaart & Wellner 1996)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Multivariate Bernstein Approximation, Gaussian Functionals, and Hadamard MMD Limits

`PaperLib.Statistics.KernelDiscrepancy.HadamardMmdLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/HadamardMmdLimit.lean) · 22 public theorems · 4 definitions · 1,150 lines

This module establishes the Gaussian linear-functional convergence theorem on `C(Cube01 d, ℝ)` and the Hadamard functional delta-method limit theory for Hilbert-embedded empirical discrepancy statistics:

1. **Multivariate Bernstein polynomial approximation on `Cube01 d`** (`ProbabilityTheory.cubeBernsteinGrid`, `ProbabilityTheory.cubeBernsteinBasis`, `ProbabilityTheory.cubeBernsteinApprox`, `ProbabilityTheory.tendsto_cubeBernsteinApprox`): constructs tensor-product Bernstein operators on `C(Cube01 d, ℝ)` and proves uniform convergence `cubeBernsteinApprox d n f → f` as `n → ∞`.
2. **Continuous linear functionals of centered Gaussian processes** (`ProbabilityTheory.hasGaussianLaw_continuousLinear_of_isGaussianProcess`, `ProbabilityTheory.tendsto_l2_cubeBernsteinApprox_of_isGaussianProcess`, `ProbabilityTheory.hasGaussianLaw_continuousLinear_pinnedBridgeLaw`, `ProbabilityTheory.hasGaussianLaw_continuousLinear_map_pinnedBridgeLaw`): proves that any continuous linear functional `ℓ : C(Cube01 d, ℝ) →L[ℝ] ℝ` evaluated on a centered continuous Gaussian process is centered Gaussian and approximated in `L²` by `ℓ ∘ cubeBernsteinApprox d n`.
3. **Hadamard functional delta-method normal limits** (`ProbabilityTheory.hadamard_inner_tendstoInDistribution`, `ProbabilityTheory.hadamard_norm_sq_tendstoInDistribution`, `ProbabilityTheory.hadamard_norm_tendstoInDistribution`, and their `ibpGaussianL2Op` specializations): establishes normal convergence of `√(k n) * (‖Φ (F n ω - J₁)‖^2 - ‖u₀‖^2)` and its square-root version whenever `u₀ = Φ (J₀ - J₁) ≠ 0`.
4. **Slutsky ratio perturbations and fixed-alternative divergence** (`ProbabilityTheory.tendsto_measureReal_abs_mul_ge_of_tendstoInDistribution`, `ProbabilityTheory.tendstoInDistribution_const_mul_add_of_tendsto_zero`, `ProbabilityTheory.tendstoInDistribution_scaled_mmd_ratio`, `ProbabilityTheory.tendsto_measureReal_norm_sq_ge_of_pos`).

**Public declarations** (extracted from source; the module docstring lists none)

`cubeBernsteinGrid`, `cubeBernsteinGrid_def`, `cubeBernsteinGrid_apply`, `cubeBernsteinBasis`, `cubeBernsteinBasis_apply`, `cubeBernsteinBasis_nonneg`, `sum_cubeBernsteinBasis`, `cubeBernsteinApprox`, `cubeBernsteinApprox_def`, `cubeBernsteinApprox_apply`, `norm_cubeBernsteinApprox_le`, `tendsto_cubeBernsteinApprox`, `hasGaussianLaw_continuousLinear_of_isGaussianProcess`, `tendsto_l2_cubeBernsteinApprox_of_isGaussianProcess`, `hasGaussianLaw_continuousLinear_pinnedBridgeLaw`, `hasGaussianLaw_continuousLinear_map_pinnedBridgeLaw`, `tendsto_measureReal_abs_mul_ge_of_tendstoInDistribution`, `tendstoInDistribution_const_mul_add_of_tendsto_zero`, `tendstoInDistribution_scaled_mmd_ratio`, `hadamard_inner_tendstoInDistribution`, `hadamard_norm_sq_tendstoInDistribution`, `hadamard_norm_sq_tendstoInDistribution_gaussianReal`, `hadamard_norm_tendstoInDistribution`, `tendsto_measureReal_norm_sq_ge_of_pos`, `hadamard_ibpGaussianL2Op_cubeCdf_tendstoInDistribution`

**Literature-linked results**

- *theorem, close match* — Multivariate Bernstein polynomial approximation of Gaussian bridge laws and functional Hadamard delta-method weak limits for scaled squared-norm MMD statistics of empirical copulas. (4 declarations; van der Vaart & Wellner 1996; Fermanian, Radulovic & Wegkamp 2004)

**Sources**: [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Fermanian, Radulovic & Wegkamp 2004](https://doi.org/10.3150/bj/1099579158), *Weak convergence of empirical copula processes*


### Bounded `L²(ℝ^d)` Nuclear IBP Embedding of Empirical Process Functions

`PaperLib.Statistics.KernelDiscrepancy.IbpGaussianEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/IbpGaussianEmbedding.lean) · 6 public theorems · 15 definitions · 1,421 lines

This module lifts the pointwise multivariate integration-by-parts (IBP) kernel embedding `ProbabilityTheory.ibpGaussianEval` to a bounded linear operator `ProbabilityTheory.ibpGaussianL2Op` from `lp (fun _ : Cube01 d ↦ ℝ) ⊤` into `Lp ℝ 2 (volume : Measure (EuclideanSpace ℝ (Fin d)))`:

1. **Nuclear Taylor-series decomposition and Hahn--Banach extension**: decomposes the derivative kernel factor on `[0, 1]^d × ℝ^d` into an absolutely summable rank-one product series, extends each slice functional from the measurable subspace to all of `ℓ^∞(Cube01 d)` via Hahn--Banach, and sums the operator series in `ℓ^∞(Cube01 d) →L[ℝ] L²(ℝ^d)`.
2. **Almost-everywhere pointwise identification** (`ProbabilityTheory.ibpGaussianL2Op_ae_eq`, `ProbabilityTheory.ibpGaussianL2Op_ae_eq_of_measurable`, `ProbabilityTheory.ibpGaussianL2OpCont`, `ProbabilityTheory.ibpGaussianL2OpCont_ae_eq`): shows that on functions with measurable coordinate slices, `ibpGaussianL2Op σ hσ D` agrees `volume`-a.e. with `(σ * √(π / 2))⁻¹ ^ (d / 2) * ibpGaussianEval d σ w D`.
3. **MMD Hilbert-norm identity** (`ProbabilityTheory.norm_sq_ibpGaussianL2Op_cubeCdf_sub`, `ProbabilityTheory.ibpGaussianL2Op_cubeCdf_sub_ne_zero`): identifies `‖ibpGaussianL2Op σ hσ (cubeCdf ν₁ - cubeCdf ν₂)‖^2` with `gaussianMmdSq (√2 * σ) (ν₁.map (toEuclideanCube d)) (ν₂.map (toEuclideanCube d))`.

**Main declarations**

- `ProbabilityTheory.ibpGaussianL2Op`, `ProbabilityTheory.ibpGaussianL2Op_ae_eq`, `ProbabilityTheory.ibpGaussianL2Op_ae_eq_of_measurable`
- `ProbabilityTheory.ibpGaussianL2OpCont`, `ProbabilityTheory.ibpGaussianL2OpCont_def`, `ProbabilityTheory.ibpGaussianL2OpCont_ae_eq`
- `ProbabilityTheory.norm_sq_ibpGaussianL2Op_cubeCdf_sub`, `ProbabilityTheory.ibpGaussianL2Op_cubeCdf_sub_ne_zero`

**Literature-linked results**

- *theorem, close match* — Bounded continuous linear operator embedding hypercube CDF differences into L²(ℝ^d) whose squared Hilbert norm equals the Gaussian RBF MMD². (3 declarations; Sriperumbudur, Gretton, Fukumizu et al. 2010; Berlinet & Thomas-Agnan 2004)

**Sources**: [Sriperumbudur, Gretton, Fukumizu et al. 2010](https://doi.org/10.5555/1756006.1859901), *Hilbert Space Embeddings and Metrics on Probability Measures*; [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*


### Multivariate Integration-by-Parts Kernel Representation on the Unit Hypercube

`PaperLib.Statistics.KernelDiscrepancy.IbpGaussianKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/KernelDiscrepancy/IbpGaussianKernel.lean) · 13 public theorems · 2 definitions · 446 lines

This module develops the continuous embedding `ProbabilityTheory.toEuclideanCube` of `Cube01 d` into `EuclideanSpace ℝ (Fin d)` and the pointwise multivariate integration-by-parts (IBP) kernel representation `ProbabilityTheory.ibpGaussianEval`:

1. **Hypercube Euclidean embedding** (`ProbabilityTheory.toEuclideanCube`, `ProbabilityTheory.gaussianKernel_toEuclideanCube`): closed measurable embedding matching the separable Gaussian product kernel on `Cube01 d`.
2. **Pointwise multivariate IBP operator** (`ProbabilityTheory.ibpGaussianEval`, `ProbabilityTheory.ibpGaussianEval_cubeCdf_eq`): shows that for any finite Borel measure `ν` on `Cube01 d` and any `w : EuclideanSpace ℝ (Fin d)`, `ibpGaussianEval d σ w (cubeCdf ν)` equals the Gaussian kernel mean `∫ a, RKHS.gaussianKernel σ (toEuclideanCube d a) w ∂ν`.

**Main declarations**

- `ProbabilityTheory.toEuclideanCube`, `ProbabilityTheory.toEuclideanCube_def`, `ProbabilityTheory.toEuclideanCube_apply`, `ProbabilityTheory.toEuclideanCube_injective`, `ProbabilityTheory.continuous_toEuclideanCube`, `ProbabilityTheory.measurable_toEuclideanCube`, `ProbabilityTheory.measurableEmbedding_toEuclideanCube`, `ProbabilityTheory.gaussianKernel_toEuclideanCube`
- `ProbabilityTheory.ibpGaussianEval`, `ProbabilityTheory.ibpGaussianEval_def`, `ProbabilityTheory.ibpGaussianEval_congr`, `ProbabilityTheory.measurable_cubeCdf`, `ProbabilityTheory.ibpGaussianEval_cubeCdf_eq`, `ProbabilityTheory.ibpGaussianEval_sub`, `ProbabilityTheory.abs_cubeCdf_sub_le_one`

**Literature-linked results**

- *theorem, close match* — Multivariate integration-by-parts identity expressing Gaussian kernel feature expectations on [0, 1]^d directly in terms of cumulative distribution functions. (2 declarations; Berlinet & Thomas-Agnan 2004)

**Sources**: [Berlinet & Thomas-Agnan 2004](https://doi.org/10.1007/978-1-4419-9096-9), *Reproducing Kernel Hilbert Spaces in Probability and Statistics*; [Nelsen 1999](https://doi.org/10.1007/978-1-4757-3076-0), *An Introduction to Copulas*


