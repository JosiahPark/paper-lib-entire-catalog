# Spatial Periodogram

Area `PaperLib.Statistics.SpatialPeriodogram` of DeepMind's PaperLib: 10 modules, 390 public theorems, 56 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 75 | Tapered Spatial Periodograms, Irregular Lattice Domains, and Fourier Grid Duality |
| `CircularWhiteness` | 51 | Two-Dimensional Circular Auto-Correlation and Asymptotic Whiteness |
| `EdgeBias` | 46 | Spatial Edge-Effect Dichotomy and Dahlhaus–Künsch Data Tapering |
| `IrregularSampling/Basic` | 30 | Irregularly Spaced Spatial Periodograms: Definitions, Bounds, and Aliasing |
| `Multivariate/Asymptotics` | 14 | Fuentes Mixed-Domain Asymptotics for Multivariate Spatial Periodograms |
| `Multivariate/Basic` | 51 | Multivariate Continuous-Coordinate Spatial Periodograms and Aliasing Limits |
| `PeriodogramVariance` | 22 | Brillinger–Rosenblatt–Guyon Periodogram Asymptotics and Integrated Spectral Consistency |
| `SpectralAverage` | 26 | Spatial Spectral Averages, Multidimensional Fourier-Grid Riemann Sums, and Fourth-Order Cumulants |
| `WhiteNoise` | 28 | Fourth-Moment Spatial White Noise, Cumulant Identities, and Tapered Periodogram Covariance |
| `WhittleLikelihood` | 47 | Spatial Whittle Pseudo-Likelihood and Itakura–Saito Coercivity |

### Tapered Spatial Periodograms, Irregular Lattice Domains, and Fourier Grid Duality

`PaperLib.Statistics.SpatialPeriodogram.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/Basic.lean) · 75 public theorems · 11 definitions · 974 lines

This module develops multiplicatively tapered discrete Fourier transforms, tapered spatial periodograms, and tapered empirical autocovariances over arbitrary finite subsets `D : Finset (d → ℤ)` of the `d`-dimensional integer lattice, together with discrete Fourier-grid orthogonality and Parseval–Plancherel duality:

1. **Spatial lattice domains and taper energy**: rectangular boxes `spatialBox N`, lag difference sets `spatialLagSet D`, and `ℓ²` taper energy `taperEnergy D h`.
2. **Tapered DFT, periodogram, and empirical autocovariance**: `spatialTaperedDFT`, `spatialTaperedPeriodogram`, `spatialTaperedAutocov`, `taperAutocorr`, and `taperSpectralKernel`, with exact rectangular bridges to `mPeriodogram`, `mSampleAutocov`, `mBartlettWeight`, and `mFejerKernel`, plus irregular-domain overlap `#(D ∩ (D + k)) / #D`.
3. **Bochner–Parseval theory**: periodogram–correlogram expansion over `spatialLagSet D`, torus Fourier coefficients, `TauCeti.IsPositiveDefiniteSub`, `‖taperAutocorr D h k‖ ≤ 1`, and unit Haar integral of `taperSpectralKernel`.
4. **Expected tapered periodograms and Fourier grid duality**: second-order expectation and torus spectral convolution formulas, character orthogonality over `∀ i, ZMod (N i)`, discrete Parseval–Plancherel identities, and mean-centering invariance.

**Main declarations**

- `UnitAddTorus.mFourier_neg_apply_neg`, `UnitAddTorus.mFourier_neg_sub`, `UnitAddTorus.mFourier_neg_mul_conj_neg`, `UnitAddTorus.sum_spatialBox`: Fourier-monomial conjugation/subtraction identities and rectangular lattice box reindexing helpers.
- `UnitAddTorus.spatialBox`, `UnitAddTorus.spatialLagSet`, `UnitAddTorus.taperEnergy`, `UnitAddTorus.spatialTaperedDFT`, `UnitAddTorus.spatialTaperedPeriodogram`, `UnitAddTorus.spatialTaperedAutocov`, `UnitAddTorus.taperAutocorr`, `UnitAddTorus.taperSpectralKernel`: spatial spectral estimators and kernels on `UnitAddTorus d`.
- `UnitAddTorus.ofReal_spatialTaperedPeriodogram_eq_sum`, `UnitAddTorus.isPositiveDefiniteSub_spatialTaperedAutocov`, `UnitAddTorus.integral_spatialTaperedDFT_mul_conj_self`, `UnitAddTorus.integral_ofReal_spatialTaperedPeriodogram_eq_conv`, `UnitAddTorus.sum_mFourier_fourierGridFreq_sub`, `UnitAddTorus.sum_spatialTaperedPeriodogram_fourierGridFreq`, `UnitAddTorus.mPeriodogram_sub_const_fourierGridFreq`, `UnitAddTorus.spatialSampleMean`, `UnitAddTorus.lShapeDomain`: Bochner–Parseval, convolution, and Fourier-grid identities.

**Literature-linked results**

- *theorem, close match* — Bochner positive-definiteness of tapered autocovariances, spectral kernel convolution identity for expected tapered periodograms, and discrete Parseval–Plancherel duality. (4 declarations; Dahlhaus & Künsch 1987; Brillinger 2001)

**Sources**: [Guyon 1995](https://openalex.org/W131003407), *Random Fields on a Network: Modeling, Statistics, and Applications*; [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Dahlhaus & Künsch 1987](https://doi.org/10.1093/biomet/74.4.877), *Edge effects and efficient parameter estimation for stationary random fields*


### Two-Dimensional Circular Auto-Correlation and Asymptotic Whiteness

`PaperLib.Statistics.SpatialPeriodogram.CircularWhiteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/CircularWhiteness.lean) · 51 public theorems · 3 definitions · 979 lines

Flags: 1 formalization caveat

Deterministic algebra, exact finite-sample second-moment identities, fourth-moment `O(1/(nr*nc)²)` bounds via greedy 3-coloring, convergence in probability (`TendstoInMeasure`), and almost-sure Borel–Cantelli consistency for 2D circular auto-correlations on periodic grids `Fin nr × Fin nc`.

**Main declarations**

- `sampleCircAutocorr2D`, `normCircAutocorr2D`, `sampleCircAutocorr2D_neg_lag`, `abs_sampleCircAutocorr2D_le`, `normCircAutocorr2D_smul`, `abs_normCircAutocorr2D_le_one`
- `IsWhiteNoiseField2D`, `isWhiteNoiseField2D_of_hasLaw_gaussianReal`, `integral_sampleCircAutocorr2D`, `integral_sq_sub_sampleCircAutocorr2D_zero_le`, `integral_sq_sampleCircAutocorr2D_of_ne_zero`, `integral_sq_sub_sampleCircAutocorr2D_le`, `integral_pow_four_sub_sampleCircAutocorr2D_zero_le`, `integral_pow_four_sampleCircAutocorr2D_of_ne_zero_le`
- `tendstoInMeasure_sampleCircAutocorr2D`, `tendstoInMeasure_normCircAutocorr2D`, `summable_inv_sq_grid_of_injective`, `ae_tendsto_{sample,norm}CircAutocorr2D_of_summable_inv`, `ae_tendsto_{sample,norm}CircAutocorr2D_of_injective`, `*_gaussian*`, and witnesses `unitImpulse2D_normCircAutocorr2D`, `constOne2D_normCircAutocorr2D`, `isWhiteNoiseField2D_pi_gaussianReal`, `not_isWhiteNoiseField2D_const_one`

**Literature-linked results**

- *theorem, close match* — Second- and fourth-moment O((nr*nc)^(-2)) bounds, convergence in probability, and Borel–Cantelli almost-sure asymptotic whiteness of 2D circular autocorrelations. (4 declarations; Brockwell & Davis 1991; Guyon 1982)

**Sources**: [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Cressie 1993](https://doi.org/10.1002/9781119115151), *Statistics for Spatial Data*; [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Guyon 1982](https://doi.org/10.1093/biomet/69.1.95), *Parameter estimation for a stationary process on a d-dimensional lattice*


### Spatial Edge-Effect Dichotomy and Dahlhaus–Künsch Data Tapering

`PaperLib.Statistics.SpatialPeriodogram.EdgeBias` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/EdgeBias.lean) · 46 public theorems · 8 definitions · 966 lines

Flags: 1 formalization caveat

Quantitative finite-sample and asymptotic edge-bias theory of spatial periodograms on `UnitAddTorus.spatialBox N`:

1. **Linear and quadratic remainder bounds for multidimensional Bartlett weights**.
2. **Guyon's spatial edge-bias expansion and root-sample-size (`n^{|d|/2}`) dimensional dichotomy**.
3. **Dahlhaus–Künsch data tapering, symmetric tent taper, and moving-average separation witnesses**.

**Main declarations**

- `UnitAddTorus.one_sub_mBartlettWeight_le_sum`, `UnitAddTorus.mBartlettWeight_sub_one_add_sum_le_sq`
- `UnitAddTorus.spectralDensitySeries`, `UnitAddTorus.anisotropicEdgeBias`, `UnitAddTorus.isotropicEdgeBiasCoeff`, `UnitAddTorus.norm_bartlettSpectralEstimator_sub_anisotropicEdgeBias_le`, `UnitAddTorus.tendstoUniformly_mul_bartlettSpectralEstimator_sub`, `UnitAddTorus.tendstoUniformly_rpow_card_div_two_bartlett_sub_zero`, `UnitAddTorus.tendstoUniformly_rpow_card_div_two_bartlett_sub_card_two`, `UnitAddTorus.tendsto_rpow_card_div_two_norm_bartlett_sub_atTop`
- `UnitAddTorus.one_sub_univariate_taper_autocorr_eq_dirichlet`, `UnitAddTorus.productProfileTaper`, `UnitAddTorus.norm_integral_spatialTaperedPeriodogram_productProfileTaper_sub_le`, `UnitAddTorus.tentTaperProfile`, `UnitAddTorus.sum_coordProfileTaper_tentTaperProfile_sq_ge`, `UnitAddTorus.tendstoUniformly_rpow_card_div_two_tentTaperProfile_bias_zero`, `UnitAddTorus.exists_movingAvg_edgeBias_dichotomy_fin_two`, `UnitAddTorus.exists_movingAvg_edgeBias_dichotomy_fin_three`

**Literature-linked results**

- *theorem, exact match* — Guyon's (1982) root-sample-size spatial edge-bias dichotomy between d = 1, d = 2, and d >= 3, and Dahlhaus–Künsch (1987) O(N^(-2)) bias elimination via data tapering. (5 declarations; Guyon 1982; Dahlhaus & Künsch 1987)

**Sources**: [Guyon 1995](https://openalex.org/W131003407), *Random Fields on a Network: Modeling, Statistics, and Applications*; [Cressie 1993](https://doi.org/10.1002/9781119115151), *Statistics for Spatial Data*; [Guyon 1982](https://doi.org/10.1093/biomet/69.1.95), *Parameter estimation for a stationary process on a d-dimensional lattice*; [Dahlhaus & Künsch 1987](https://doi.org/10.1093/biomet/74.4.877), *Edge effects and efficient parameter estimation for stationary random fields*


### Irregularly Spaced Spatial Periodograms: Definitions, Bounds, and Aliasing

`PaperLib.Statistics.SpatialPeriodogram.IrregularSampling.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/IrregularSampling/Basic.lean) · 30 public theorems · 4 definitions · 494 lines

Flags: 1 formalization caveat

This module develops the deterministic continuous-frequency spectral theory of spatial observations at arbitrary Euclidean coordinates `loc : ι → d → ℝ` (`[Fintype d]`, `[Fintype ι]`):

1. **Irregularly spaced spatial DFT, periodogram, and off-diagonal de-biased estimator**: for complex weights `w : ι → ℂ` with energy `ProbabilityTheory.irregularWeightEnergy w` and observations `Y : ι → ℂ`, we define `ProbabilityTheory.irregularSpatialDFT`, `ProbabilityTheory.irregularSpatialPeriodogram`, and the shot-noise-corrected off-diagonal pair estimator `ProbabilityTheory.offDiagIrregularPeriodogram` (whose complex off-diagonal sum has zero imaginary part).
2. **Analytic bounds and the integer-lattice aliasing dichotomy**: `irregularSpatialPeriodogram` expands as a normalized Hermitian double sum, satisfies the uniform weight-free Cauchy–Schwarz bound `≤ ∑ j, ‖Y j‖ ^ 2`, and splits at unit weights (`0 < Fintype.card ι`) into diagonal sample energy plus `(card ι - 1)` times `offDiagIrregularPeriodogram`. Integer-lattice coordinates yield `ℤ^d`-periodicity and specialize on `∏ i, {0, …, N i - 1}` to `UnitAddTorus.mPeriodogram`, whereas half-integer two-point locations break `ℤ^d`-periodicity whenever `[Nonempty d]`.

**Main declarations**

- `ProbabilityTheory.irregularWeightEnergy`, `ProbabilityTheory.irregularSpatialDFT`, `ProbabilityTheory.irregularSpatialPeriodogram`, `ProbabilityTheory.offDiagIrregularPeriodogram`, `ProbabilityTheory.offDiagIrregularSum_im_eq_zero`, `ProbabilityTheory.offDiagIrregularPeriodogram_eq_re_sum`
- `ProbabilityTheory.ofReal_irregularSpatialPeriodogram_eq_sum`, `ProbabilityTheory.irregularSpatialPeriodogram_le_sum_norm_sq`, `ProbabilityTheory.irregularSpatialPeriodogram_const_one_eq_add_offDiag`
- `ProbabilityTheory.irregularSpatialPeriodogram_add_intCast`, `ProbabilityTheory.irregularSpatialPeriodogram_piFinset_eq_mPeriodogram`, `ProbabilityTheory.exists_irregularSpatialPeriodogram_not_intPeriodic`

**Literature-linked results**

- *theorem, close match* — Diagonal/off-diagonal decomposition of irregular spatial periodograms, restriction to integer-lattice periodograms, and breakdown of integer frequency periodicity under irregular spacing. (3 declarations; Matsuda & Yajima 2009)

**Sources**: [Cressie 1993](https://doi.org/10.1002/9781119115151), *Statistics for Spatial Data*; [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Matsuda & Yajima 2009](https://doi.org/10.1111/j.1467-9868.2008.00685.x), *Fourier Analysis of Irregularly Spaced Data on Rd*


### Fuentes Mixed-Domain Asymptotics for Multivariate Spatial Periodograms

`PaperLib.Statistics.SpatialPeriodogram.Multivariate.Asymptotics` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/Multivariate/Asymptotics.lean) · 14 public theorems · 2 definitions · 1,140 lines

Fourth-moment real and circular-complex Isserlis (Wick) random fields, exact finite-sample expectation and covariance identities for continuous-coordinate multivariate spatial periodograms, Fuentes (2002) mixed infill/increasing-domain asymptotic unbiasedness, variance, and cross-frequency asymptotic uncorrelatedness, and `[Nontrivial]` Gaussian and Rademacher witnesses (including active Gaussian random-field witnesses with continuous power-decay spectral densities).

**Main declarations**

- `ProbabilityTheory.IsRealMultivariateIsserlis`, `ProbabilityTheory.isRealMultivariateIsserlis_iff`, `ProbabilityTheory.IsCircularComplexIsserlis`, `ProbabilityTheory.isCircularComplexIsserlis_iff`
- `ProbabilityTheory.integral_spatialGridDFT_mul_conj_eq_integral`, `ProbabilityTheory.integral_spatialPeriodogramMatrix_eq_integral`
- `ProbabilityTheory.IsCircularComplexIsserlis.integral_centered_spatialPeriodogramMatrix_mul_conj`, `ProbabilityTheory.IsRealMultivariateIsserlis.integral_centered_spatialPeriodogramMatrix_mul_conj`
- `ProbabilityTheory.tendsto_integral_spatialPeriodogramMatrix`, `ProbabilityTheory.IsCircularComplexIsserlis.tendsto_covariance_spatialPeriodogramMatrix`, `ProbabilityTheory.IsCircularComplexIsserlis.tendsto_variance_spatialPeriodogramMatrix`, `ProbabilityTheory.IsRealMultivariateIsserlis.tendsto_covariance_spatialPeriodogramMatrix`, `ProbabilityTheory.IsRealMultivariateIsserlis.tendsto_variance_spatialPeriodogramMatrix`
- `ProbabilityTheory.nontrivial_witnesses_multivariateSpatialPeriodogram`, `ProbabilityTheory.exists_isRealMultivariateIsserlis_gaussian_spectralDensity`, `ProbabilityTheory.exists_isCircularComplexIsserlis_gaussian_spectralDensity`

**Literature-linked results**

- *theorem, close match* — Exact Isserlis periodogram covariance identities and Fuentes mixed infill/increasing-domain asymptotic unbiasedness and covariance limits for multivariate spatial periodograms. (4 declarations; Fuentes 2002; Brillinger 2001)

**Sources**: [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Cressie 1993](https://doi.org/10.1002/9781119115151), *Statistics for Spatial Data*; [Fuentes 2002](https://doi.org/10.1093/biomet/89.1.197), *Spectral methods for nonstationary spatial processes*


### Multivariate Continuous-Coordinate Spatial Periodograms and Aliasing Limits

`PaperLib.Statistics.SpatialPeriodogram.Multivariate.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/Multivariate/Basic.lean) · 51 public theorems · 8 definitions · 1,189 lines

Flags: 2 formalization caveats

Multivariate continuous-coordinate spatial periodograms on rectangular lattices in `EuclideanSpace ℝ (Fin d)`, positive semidefiniteness and squared coherence bounds, kernel-smoothed periodogram matrices, and multidimensional mixed-domain Dirichlet and Fejér aliasing limits.

**Main declarations**

- `ProbabilityTheory.latticeGridPoint`, `ProbabilityTheory.spatialGridDFT`, `ProbabilityTheory.spatialPeriodogramMatrix`, `ProbabilityTheory.posSemidef_spatialPeriodogramMatrix`, `ProbabilityTheory.spatialPeriodogramMatrix_mul_swap`, `ProbabilityTheory.squaredCoherence`, `ProbabilityTheory.squaredCoherence_of_pos`, `ProbabilityTheory.squaredCoherence_nonneg`, `ProbabilityTheory.squaredCoherence_mem_Icc_of_posSemidef`, `ProbabilityTheory.smoothedPeriodogramMatrix`, `ProbabilityTheory.posSemidef_smoothedPeriodogramMatrix`, `ProbabilityTheory.finsetSmoothedPeriodogramMatrix`, `ProbabilityTheory.posSemidef_finsetSmoothedPeriodogramMatrix`
- `ProbabilityTheory.dirichletSum1D`, `ProbabilityTheory.fejerKernel1D`, `ProbabilityTheory.integral_fejerKernel1D_Icc`, `ProbabilityTheory.norm_dirichletSum1D_le_pi_div`, `ProbabilityTheory.fejerKernel1D_le_pi_div`, `ProbabilityTheory.tendsto_integral_prod_fejerKernel1D_mul`, `ProbabilityTheory.tendsto_integral_prod_dirichletSum1D_mul_conj_mul`

**Literature-linked results**

- *theorem, close match* — Positive semidefiniteness of raw and smoothed periodogram matrices, [0, 1] Cauchy–Schwarz bounds and raw-periodogram degeneracy of squared coherency, and multidimensional Fejér approximate-identity convergence. (5 declarations; Brillinger 2001; Fuentes 2002)

**Sources**: [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Fuentes 2002](https://doi.org/10.1093/biomet/89.1.197), *Spectral methods for nonstationary spatial processes*


### Brillinger–Rosenblatt–Guyon Periodogram Asymptotics and Integrated Spectral Consistency

`PaperLib.Statistics.SpatialPeriodogram.PeriodogramVariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/PeriodogramVariance.lean) · 22 public theorems · 6 definitions · 831 lines

This module establishes the asymptotic covariance, pointwise `L²(P)` inconsistency, and integrated `L²(P)` consistency of untapered spatial periodograms for second-order stationary real Isserlis random fields over `[Fintype d]`:

1. **Real spectral density (`realSpectralDensity`)**: real-valued Fourier series `∑' k, γ k * (mFourier (-k) x).re` on `UnitAddTorus d`, its exact agreement with the complex two-sided Fourier series for even absolutely summable `γ`, evenness, and continuity.
2. **Brillinger–Rosenblatt–Guyon asymptotic covariance and pointwise `L²(P)` inconsistency**: `cov[mPeriodogram N (X · ω) x, mPeriodogram N (X · ω) y; P]` converges along `Filter.pi fun _ ↦ atTop` to `((if x = y then 1 else 0) + (if x + y = 0 then 1 else 0)) * f(x)²`, and the pointwise mean-square error `𝔼[(mPeriodogram N (X · ω) x - f(x))²]` converges to `(if 2 x = 0 then 2 else 1) * f(x)² > 0` whenever `f(x) > 0`.
3. **Integrated periodogram `L²(P)` consistency**: for every continuous spectral test function `ψ : C(UnitAddTorus d, ℝ)` on `[Nonempty d]`, both the variance and the mean-square error of `∫ x, mPeriodogram N (X · ω) x * ψ x` around `∫ x, f(x) * ψ(x)` converge to `0`.

**Main declarations**

- `ProbabilityTheory.realSpectralDensity`, `ProbabilityTheory.ofReal_realSpectralDensity`, `ProbabilityTheory.continuous_realSpectralDensity`
- `ProbabilityTheory.IsIsserlisField.tendsto_covariance_mPeriodogram`, `ProbabilityTheory.IsIsserlisField.tendsto_integral_mPeriodogram_sub_sq`, `ProbabilityTheory.IsIsserlisField.pos_lim_integral_mPeriodogram_sub_sq`
- `ProbabilityTheory.IsIsserlisField.tendsto_variance_integral_mPeriodogram_mul`, `ProbabilityTheory.IsIsserlisField.tendsto_integral_integral_mPeriodogram_mul_sub_sq`
- `ProbabilityTheory.spatialFairCoinMeasure`, `ProbabilityTheory.rademacherSpatialField`, `ProbabilityTheory.isSpatialWhiteNoiseL4_rademacherSpatialField`, `ProbabilityTheory.not_isIsserlisField_rademacherSpatialField`, `ProbabilityTheory.stdGaussianSpatialMeasure`, `ProbabilityTheory.gaussianSpatialField`, `ProbabilityTheory.isSpatialWhiteNoiseL4_gaussianSpatialField`, `ProbabilityTheory.isIsserlisField_gaussianSpatialField`, `ProbabilityTheory.constGaussianSpatialField`, `ProbabilityTheory.isIsserlisField_constGaussianSpatialField`, `ProbabilityTheory.not_isSpatialWhiteNoiseL4_constGaussianSpatialField`, `ProbabilityTheory.nontrivial_witnesses_spatialPeriodogramVariance`

**Literature-linked results**

- *theorem, close match* — Asymptotic covariance and pointwise L^2 inconsistency of untapered spatial periodograms contrasted with L^2 consistency of integrated spectral averages. (4 declarations; Brillinger 2001; Guyon 1995)

**Sources**: [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Guyon 1995](https://openalex.org/W131003407), *Random Fields on a Network: Modeling, Statistics, and Applications*


### Spatial Spectral Averages, Multidimensional Fourier-Grid Riemann Sums, and Fourth-Order Cumulants

`PaperLib.Statistics.SpatialPeriodogram.SpectralAverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/SpectralAverage.lean) · 26 public theorems · 7 definitions · 842 lines

This module develops domain-agnostic reusable infrastructure on `[Fintype d]` for discrete spatial spectral averages and fourth-order stationary spatial random fields:

1. **Standard centered Fourier grid and multidimensional Riemann sums** (`UnitAddTorus`): the centered integer DFT grid `stdFourierGrid N`, its nonzero puncture `stdFourierGridNonzero N`, the canonical torus-to-cube chart `torusToPiCube` onto `(-π, π]^d ⊆ [-π, π]^d`, exact bijection with `∀ i, ZMod (N i)`, and dominated-convergence Riemann sum limits `tendsto_stdFourierGrid_riemannSum`, `tendsto_stdFourierGridNonzero_riemannSum`, and `tendsto_piFreq_nonzero_riemannSum` for all bounded, almost-everywhere continuous integrands.

**Main declarations**

- `UnitAddTorus.stdFourierGrid`, `UnitAddTorus.stdFourierGridNonzero`, `UnitAddTorus.stdFourierFreq`, `UnitAddTorus.piFreq`, `UnitAddTorus.piCube`, `UnitAddTorus.torusToPiCube`, `UnitAddTorus.card_stdFourierGrid`, `UnitAddTorus.card_stdFourierGridNonzero`, `UnitAddTorus.sum_stdFourierGrid_eq_sum_zmod`, `UnitAddTorus.sum_stdFourierGridNonzero_eq_sum_zmod_erase`, `UnitAddTorus.tendsto_stdFourierGrid_riemannSum`, `UnitAddTorus.tendsto_stdFourierGridNonzero_riemannSum`, `UnitAddTorus.setIntegral_piCube_eq_torus`, `UnitAddTorus.tendsto_piFreq_nonzero_riemannSum`.

**Literature-linked results**

- *theorem, close match* — Convergence of full and zero-punctured multidimensional Fourier-grid Riemann sums to Haar/Lebesgue integrals on the torus and [-π, π)^d. (4 declarations; Brillinger 2001; Guyon 1995)

**Sources**: [Guyon 1995](https://openalex.org/W131003407), *Random Fields on a Network: Modeling, Statistics, and Applications*; [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*


### Fourth-Moment Spatial White Noise, Cumulant Identities, and Tapered Periodogram Covariance

`PaperLib.Statistics.SpatialPeriodogram.WhiteNoise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/WhiteNoise.lean) · 28 public theorems · 2 definitions · 841 lines

This module establishes the exact fourth-moment and finite-sample covariance theory for spatial periodograms of independent spatial white noise and real Isserlis (fourth-moment Wick) random fields over `[Fintype d]`:

1. **Fourth-moment spatial white noise (`IsSpatialWhiteNoiseL4`)**: exact four-site moment identity with excess fourth cumulant `μ₄ - 3 σ⁴`, finite-sample covariance of `spatialTaperedPeriodogram`, Fourier-grid covariance `(μ₄ - 3 σ⁴) / ∏ i, N i`, and asymptotic variance dichotomy (`2 σ⁴` at self-conjugate frequencies `2 x = 0` vs. `σ⁴` when `2 x ≠ 0`).
2. **Real Isserlis random fields (`IsIsserlisField`)**: exact finite-sample tapered covariance and variance identities in terms of `spatialTaperedDFT`, universal finite-sample variance lower bound `(𝔼[I_{D, h}(X; x)])² ≤ Var[I_{D, h}(X; x); P]`, and bridge from vanishing-cumulant white noise.

**Main declarations**

- `UnitAddTorus.tendsto_inv_prod_sum_mFourier_spatialBox`
- `ProbabilityTheory.IsSpatialWhiteNoiseL4`, `ProbabilityTheory.IsSpatialWhiteNoiseL4.integral_mul_four`, `ProbabilityTheory.IsSpatialWhiteNoiseL4.memLp_spatialTaperedPeriodogram`, `ProbabilityTheory.IsSpatialWhiteNoiseL4.integral_spatialTaperedPeriodogram`, `ProbabilityTheory.IsSpatialWhiteNoiseL4.covariance_spatialTaperedPeriodogram`, `ProbabilityTheory.IsSpatialWhiteNoiseL4.covariance_mPeriodogram_fourierGridFreq`, `ProbabilityTheory.IsSpatialWhiteNoiseL4.tendsto_variance_mPeriodogram`
- `ProbabilityTheory.IsIsserlisField`, `ProbabilityTheory.IsSpatialWhiteNoiseL4.isIsserlisField_of_eq`, `ProbabilityTheory.IsIsserlisField.memLp_spatialTaperedPeriodogram`, `ProbabilityTheory.IsIsserlisField.integral_spatialTaperedDFT_mul_conj`, `ProbabilityTheory.IsIsserlisField.covariance_spatialTaperedPeriodogram`, `ProbabilityTheory.IsIsserlisField.variance_spatialTaperedPeriodogram`, `ProbabilityTheory.IsIsserlisField.sq_integral_le_variance_spatialTaperedPeriodogram`

**Literature-linked results**

- *theorem, close match* — Exact finite-sample covariance of tapered spatial periodograms with fourth-cumulant correction and variance lower bound Var(I_h(ω)) >= (E[I_h(ω)])^2 for Isserlis fields. (4 declarations; Brillinger 2001; Dahlhaus & Künsch 1987)

**Sources**: [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Guyon 1995](https://openalex.org/W131003407), *Random Fields on a Network: Modeling, Statistics, and Applications*; [Dahlhaus & Künsch 1987](https://doi.org/10.1093/biomet/74.4.877), *Edge effects and efficient parameter estimation for stationary random fields*


### Spatial Whittle Pseudo-Likelihood and Itakura–Saito Coercivity

`PaperLib.Statistics.SpatialPeriodogram.WhittleLikelihood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/SpatialPeriodogram/WhittleLikelihood.lean) · 47 public theorems · 5 definitions · 825 lines

Flags: 4 formalization caveats

This module formalizes Whittle's (1954) continuous and discrete Fourier-grid spatial spectral pseudo-likelihood functionals on the `d`-dimensional additive torus `UnitAddTorus d = (ℝ / ℤ)^d`, establishes global quadratic Itakura–Saito coercivity and unique population/Fourier-grid spectral identification, and proves the expected Whittle risk Fubini identity, finite-sample bias transfer, deterministic oracle inequality, and `L²(UnitAddTorus d)` consistency of approximate Whittle spectral estimators:

1. **Itakura–Saito divergence and continuous and discrete spatial Whittle functionals**: guarded scalar Itakura–Saito divergence `UnitAddTorus.itakuraSaitoDiv`, guarded pointwise Whittle integrand `UnitAddTorus.whittleIntegrand`, continuous torus Whittle functional `UnitAddTorus.whittleLoss`, and discrete Fourier-grid Whittle functional `UnitAddTorus.discreteWhittleLoss` over `∀ i, ZMod (N i)`.
2. **Quadratic Itakura–Saito coercivity and unique Whittle identification**: pointwise quadratic lower bound `(a - b) ^ 2 / (2 * max a b ^ 2) ≤ itakuraSaitoDiv a b`, strict positivity off the diagonal, continuous excess-risk representation `whittleLoss f g - whittleLoss f f = ∫ x, itakuraSaitoDiv (f x) (g x)`, unique population identification `whittleLoss f g = whittleLoss f f ↔ g = f` on `C(UnitAddTorus d, ℝ)`, global `L²(UnitAddTorus d)` coercivity `∫ x, (f x - g x) ^ 2 ≤ 2 * M ^ 2 * (whittleLoss f g - whittleLoss f f)`, and discrete Fourier-grid identification over `fourierGridFreq N`.
3. **Expected Whittle risk Fubini identity, bias transfer, oracle inequality, and consistency**: product-measure integrability and Fubini expectation exchange for `whittleLoss` applied to `spatialTaperedPeriodogram D h`, uniform bias transfer `≤ B / c_min`, exact deterministic Whittle excess-risk decomposition and `L²(UnitAddTorus d)` oracle inequality, and mean-square `L²(UnitAddTorus d)` consistency of approximate Whittle estimators over finite candidate families.

**Main declarations**

- `UnitAddTorus.itakuraSaitoDiv`, `UnitAddTorus.whittleIntegrand`, `UnitAddTorus.whittleLoss`, `UnitAddTorus.discreteWhittleLoss`: guarded Itakura–Saito divergence and continuous/discrete spatial Whittle pseudo-likelihood functionals.
- `UnitAddTorus.sq_sub_div_two_mul_max_sq_le_itakuraSaitoDiv`, `UnitAddTorus.itakuraSaitoDiv_eq_zero_iff`, `UnitAddTorus.whittleLoss_sub_self_eq_integral_itakuraSaitoDiv`, `UnitAddTorus.whittleLoss_eq_self_iff`, `UnitAddTorus.integral_sq_sub_le_two_mul_sq_mul_whittleLoss_sub`, `UnitAddTorus.discreteWhittleLoss_sub_self_eq_sum_itakuraSaitoDiv`, `UnitAddTorus.discreteWhittleLoss_eq_self_iff`: pointwise and functional quadratic coercivity and population/grid spectral identification.
- `UnitAddTorus.integrable_whittleLoss_spatialTaperedPeriodogram`, `UnitAddTorus.integral_whittleLoss_spatialTaperedPeriodogram`, `UnitAddTorus.abs_integral_whittleLoss_sub_le`, `UnitAddTorus.whittle_excess_risk_decomposition`, `UnitAddTorus.integral_sq_sub_le_of_whittleLoss_sub_le`, `UnitAddTorus.tendsto_integral_sq_sub_of_approx_whittle`: Fubini identity, finite-sample bias transfer, deterministic Whittle oracle inequality, and `L²(UnitAddTorus d)` estimator consistency.
- `UnitAddTorus.planarCosineSpectralDensity`, `UnitAddTorus.whittleLoss_planarCosineSpectralDensity_lt_const_two`, `UnitAddTorus.exists_nontrivial_planar_whittle_identification`: domain-authentic `[Nontrivial]` positive and negative witnesses on `UnitAddTorus (Fin 2)`.

**Literature-linked results**

- *theorem, close match* — Itakura–Saito excess-risk identity, unique spectral identification, quadratic L^2 coercivity, and L^2 consistency of approximate Whittle spectral minimizers. (6 declarations; Whittle 1954; Guyon 1982; Dahlhaus & Künsch 1987)

**Sources**: [Guyon 1995](https://openalex.org/W131003407), *Random Fields on a Network: Modeling, Statistics, and Applications*; [Brockwell & Davis 1991](https://doi.org/10.1007/978-1-4419-0320-4), *Time Series: Theory and Methods*; [Whittle 1954](https://doi.org/10.1093/biomet/41.3-4.434), *On Stationary Processes in the Plane*; [Guyon 1982](https://doi.org/10.1093/biomet/69.1.95), *Parameter estimation for a stationary process on a d-dimensional lattice*; [Dahlhaus & Künsch 1987](https://doi.org/10.1093/biomet/74.4.877), *Edge effects and efficient parameter estimation for stationary random fields*


