# Spatial

Area `PaperLib.Statistics.Spatial` of DeepMind's PaperLib: 4 modules, 188 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `KrigingVariogramBLUP/IntrinsicVariogramKriging` | 76 | Intrinsic Semivariograms, Schoenberg Equivalence, and Simple/Ordinary Kriging BLUP |
| `SpatialPeriodogram/IrregularSampling/MatsudaYajima` | 9 | Matsuda–Yajima Stochastic Sampling Expectation |
| `SpatialPeriodogram/IrregularSampling/UniformBox` | 20 | Uniform Box Sampling, Euclidean Fejér Consistency, and Harmonic Random Fields |
| `VariogramKriging/SchoenbergVariogramKriging` | 83 | Schoenberg's Variogram Characterization and Ordinary/Universal Kriging |

### Intrinsic Semivariograms, Schoenberg Equivalence, and Simple/Ordinary Kriging BLUP

`PaperLib.Statistics.Spatial.KrigingVariogramBLUP.IntrinsicVariogramKriging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Spatial/KrigingVariogramBLUP/IntrinsicVariogramKriging.lean) · 76 public theorems · 15 definitions · 1,353 lines

This module formalizes the foundational theory of intrinsic spatial geostatistics and optimal linear spatial prediction under standard Lean axioms:

1. **Conditionally negative-definite (CND) semivariograms and centered Gram kernels**: For an arbitrary index set `X`, `IsConditionallyNegDefVariogram γ` characterizes symmetric zero-diagonal kernels `γ : X → X → ℝ` satisfying `∑ i, ∑ j, c i * c j * γ (x i) (x j) ≤ 0` whenever `∑ i, c i = 0`. We establish nonnegativity, algebraic closure properties, and the centered Gram kernel `centeredGramKernel γ x₀ x y = (γ x x₀ + γ y x₀ - γ x y) / 2`.
2. **Schoenberg equivalences and finite Euclidean embeddings**: We prove the equivalence between `IsConditionallyNegDefVariogram γ`, positive semidefiniteness of the centered Gram kernel at any (or every) basepoint `x₀ : X`, positive semidefiniteness of the Gaussian-exponential kernels `fun x y ↦ Real.exp (-(t * γ x y))` for all `t > 0` (`schoenberg_cnd_iff_expNegGaussian_pd`), and realizability of every finite sample as squared Euclidean distances in `EuclideanSpace ℝ (Fin n)`.
3. **Simple Kriging BLUP and Schur complement variance**: For a positive-definite covariance matrix `K : Matrix n n ℝ`, we prove exact quadratic completion of the prediction mean squared error, establishing global optimality, strict uniqueness, normal equations, exact interpolation at sampled sites, and Schur-complement nonnegativity for positive-semidefinite bordered covariance matrices (`simpleKriging_uniqueBLUP_schurVariance`).
4. **Ordinary Kriging BLUP under an unknown constant mean**: For `[Nonempty n]` and `K.PosDef`, we solve the bordered Lagrange-multiplier KKT system `K *ᵥ w + λ • 1 = k₀`, `∑ i, w i = 1`, prove exact unbiased MSE decomposition, unique BLUP optimality, exact interpolation, strict quantification of the unknown-mean variance penalty, and equivalence with the intrinsic variogram KKT system (`ordinaryKriging_lagrangeUnbiased_blup`).
5. **Non-vacuity and sharpness witnesses**: We exhibit positive CND variogram witnesses (`(x - y) ^ 2` and `1 - Real.exp (-|x - y|)`), a negative witness (`-(x - y) ^ 2`), and a concrete two-site Kriging system with a strictly positive Lagrange variance penalty.

**Public declarations** (extracted from source; the module docstring lists none)

`IsConditionallyNegDefVariogram`, `isConditionallyNegDefVariogram_def`, `isConditionallyNegDefVariogram_iff`, `IsConditionallyNegDefVariogram.diag`, `IsConditionallyNegDefVariogram.symm`, `IsConditionallyNegDefVariogram.fin_sum_nonpos`, `IsConditionallyNegDefVariogram.sum_nonpos`, `IsConditionallyNegDefVariogram.nonneg`, `IsConditionallyNegDefVariogram.congr`, `IsConditionallyNegDefVariogram.comp`, `isConditionallyNegDefVariogram_comp_equiv_iff`, `IsConditionallyNegDefVariogram.add`, `IsConditionallyNegDefVariogram.smul`, `isConditionallyNegDefVariogram_zero`, `IsConditionallyNegDefVariogram.sum`, `isConditionallyNegDefVariogram_const_sub_of_posSemidef`, `centeredGramKernel`, `centeredGramKernel_def`, `centeredGramKernel_apply`, `centeredGramKernel_symm`, `centeredGramKernel_base_left`, `centeredGramKernel_base_right`, `centeredGramKernel_diag`, `unscaledCenteredGramKernel`, `unscaledCenteredGramKernel_def`, `unscaledCenteredGramKernel_apply`, `unscaledCenteredGramKernel_eq_two_mul`, `isConditionallyNegDefVariogram_iff_posSemidef_centeredGram_at`, `isConditionallyNegDefVariogram_iff_posSemidef_centeredGram`, `isConditionallyNegDefVariogram_iff_posSemidef_unscaledCenteredGram`, `schoenberg_cnd_iff_expNegGaussian_pd`, `schoenberg_cnd_iff_expNegGaussian_pd_nonneg`, `isConditionallyNegDefVariogram_norm_sub_sq`, `IsConditionallyNegDefVariogram.exists_euclidean_sq_dist_eq`, `isConditionallyNegDefVariogram_iff_forall_exists_euclidean_sq_dist_eq`, `borderedCovarianceMatrix`, `borderedCovarianceMatrix_def`, `krigingMSE`, `krigingMSE_def`, `krigingMSE_apply` …

**Literature-linked results**

- *theorem, exact match* — Schoenberg's Gaussian-exponential and Euclidean squared-distance characterizations of CND variograms alongside Simple and Ordinary Kriging BLUP optimality and variogram KKT equivalence. (6 declarations; Schoenberg 1938; Cressie 1993; Stein 1999)

**Sources**: [Cressie 1993](https://doi.org/10.1002/9781119115151), *Statistics for Spatial Data*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


### Matsuda–Yajima Stochastic Sampling Expectation

`PaperLib.Statistics.Spatial.SpatialPeriodogram.IrregularSampling.MatsudaYajima` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Spatial/SpatialPeriodogram/IrregularSampling/MatsudaYajima.lean) · 9 public theorems · 1 definitions · 456 lines

This module develops the stochastic sampling expectation theory of irregular spatial periodograms on `d → ℝ` (`[Fintype d]`):

1. **Spatial characteristic functional**: for a Borel measure `ν` on `d → ℝ`, `PaperLib.ProbabilityTheory.spatialCharFun ν η = ∫ u, exp(-2πi ∑ᵢ uᵢ ηᵢ) ∂ν` is continuous for finite measures, bounded by `1` for probability measures, evaluates to `1` at `0`, and satisfies Hermitian symmetry `spatialCharFun ν (-η) = conj (spatialCharFun ν η)`.
2. **Matsuda–Yajima stochastic sampling expectation**: for a product-measurable stationary random field `Z : (d → ℝ) → Ω_Z → ℂ` with integrable spectral density `f_Z` sampled at `n` i.i.d. locations with Borel probability law `ν`, the expected unit-weight irregular periodogram on `((Fin n → d → ℝ) × Ω_Z)` equals `∫ ξ, f_Z ξ` plus `(n - 1) * ∫ ξ, f_Z ξ * ‖spatialCharFun ν (ω - ξ)‖ ^ 2` (`1 ≤ n`), while the expected off-diagonal estimator removes the shot-noise floor (`2 ≤ n`).

**Main declarations**

- `PaperLib.ProbabilityTheory.spatialCharFun`, `PaperLib.ProbabilityTheory.integrable_irregularSpatialPeriodogram_prod`, `PaperLib.ProbabilityTheory.integral_irregularSpatialPeriodogram_prod`, `PaperLib.ProbabilityTheory.integrable_offDiagIrregularPeriodogram_prod`, `PaperLib.ProbabilityTheory.integral_offDiagIrregularPeriodogram_prod`

**Literature-linked results**

- *theorem, exact match* — Matsuda–Yajima expectation identities for full and off-diagonal de-biased irregular spatial periodograms under independent stochastic sampling locations. (2 declarations; Matsuda & Yajima 2009)

**Sources**: [Cressie 1993](https://doi.org/10.1002/9781119115151), *Statistics for Spatial Data*; [Brillinger 2001](https://doi.org/10.1137/1.9780898719246), *Time Series: Data Analysis and Theory*; [Matsuda & Yajima 2009](https://doi.org/10.1111/j.1467-9868.2008.00685.x), *Fourier Analysis of Irregularly Spaced Data on Rd*


### Uniform Box Sampling, Euclidean Fejér Consistency, and Harmonic Random Fields

`PaperLib.Statistics.Spatial.SpatialPeriodogram.IrregularSampling.UniformBox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Spatial/SpatialPeriodogram/IrregularSampling/UniformBox.lean) · 20 public theorems · 2 definitions · 550 lines

This module specializes the Matsuda–Yajima stochastic sampling theory on `d → ℝ` (`[Fintype d]`) to centered uniform hyperrectangles and constructs a nontrivial stationary harmonic random field on `Fin 2 → ℝ`, with all results proved under standard Lean axioms:

1. **Increasing-domain uniform box sampling and Euclidean Fejér consistency**: under uniform box sampling `PaperLib.ProbabilityTheory.uniformBoxMeasure L` (`∀ i, 0 < L i`), `(∏ i, L i) * ‖spatialCharFun (uniformBoxMeasure L) η‖ ^ 2 =` `PaperLib.Real.mEuclideanFejerKernel L η`, and for bounded continuous `f_Z` the volume-scaled off-diagonal expectation converges pointwise to `f_Z ω` along `Filter.pi fun _ ↦ Filter.atTop`.
2. **Harmonic random field and non-vacuity realization**: `PaperLib.ProbabilityTheory.harmonicRandomField` equipped with `PaperLib.Real.mEuclideanFejerMeasure (fun _ ↦ 1)` on `Fin 2 → ℝ` satisfies the Matsuda–Yajima measurability, `L²`, covariance, continuity, and boundedness hypotheses and attains limiting off-diagonal spectral density `1` at frequency `0`.

**Main definitions**

- `PaperLib.ProbabilityTheory.uniformBoxMeasure`: normalized uniform probability measure on the centered hyperrectangle `∏ i, [-L i / 2, L i / 2]` for `∀ i, 0 < L i` (`0` otherwise).
- `PaperLib.ProbabilityTheory.harmonicRandomField`: canonical single-harmonic complex random field `exp(2πi ∑ᵢ uᵢ ξᵢ)` on `(d → ℝ) × (d → ℝ)`.

**Main results**

- `PaperLib.ProbabilityTheory.isProbabilityMeasure_uniformBoxMeasure`, `PaperLib.ProbabilityTheory.isFiniteMeasure_uniformBoxMeasure`, `PaperLib.ProbabilityTheory.not_isProbabilityMeasure_uniformBoxMeasure_zero`: probability-measure criterion, unconditional finiteness, and zero-side degeneracy of `uniformBoxMeasure`.
- `PaperLib.ProbabilityTheory.spatialCharFun_uniformBoxMeasure`, `PaperLib.ProbabilityTheory.prod_mul_norm_spatialCharFun_uniformBoxMeasure_sq`: tensor-product `sinc` characteristic functional and multidimensional Euclidean Fejér kernel identity.
- `PaperLib.ProbabilityTheory.prod_mul_integral_offDiagIrregularPeriodogram_uniformBoxMeasure`, `PaperLib.ProbabilityTheory.tendsto_prod_mul_integral_offDiagIrregularPeriodogram`: exact Euclidean Fejér convolution identity and increasing-domain asymptotic unbiasedness of the off-diagonal irregular spatial periodogram.
- `PaperLib.ProbabilityTheory.norm_harmonicRandomField`, `PaperLib.ProbabilityTheory.harmonicRandomField_mul_conj`, `PaperLib.ProbabilityTheory.exists_nontrivial_matsuda_yajima_field`: unit modulus, covariance product identity, and joint realization on `Fin 2 → ℝ`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; Rudin 1987, *Real and Complex Analysis*


### Schoenberg's Variogram Characterization and Ordinary/Universal Kriging

`PaperLib.Statistics.Spatial.VariogramKriging.SchoenbergVariogramKriging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Statistics/Spatial/VariogramKriging/SchoenbergVariogramKriging.lean) · 83 public theorems · 28 definitions · 1,251 lines

This module develops conditionally negative definite (CND) kernels, bundled semivariograms, intrinsic second-order spatial random fields, Hilbert-space isometric embeddings via Schoenberg's theorem, canonical spatial variogram families (Gaussian, exponential, power, Matérn, and nugget), and Best Linear Unbiased Prediction (BLUP/BLUE) for Simple, Ordinary, and Universal Kriging.

**Public declarations** (extracted from source; the module docstring lists none)

`IsConditionallyNegDef`, `isConditionallyNegDef_def`, `isConditionallyNegDef_iff`, `IsConditionallyNegDef.symm`, `IsConditionallyNegDef.sum_nonpos`, `isConditionallyNegDef_zero`, `isConditionallyNegDef_const`, `IsConditionallyNegDef.add`, `IsConditionallyNegDef.smul`, `IsConditionallyNegDef.comp`, `isConditionallyNegDef_neg_of_posSemidef`, `isConditionallyNegDef_of_posSemidef_cov`, `Semivariogram`, `apply_self`, `symm`, `nonneg'`, `zero`, `zero_apply`, `add`, `add_apply`, `smul`, `smul_apply`, `comp`, `comp_apply`, `nugget`, `nugget_apply`, `ofPosSemidefCov`, `ofPosSemidefCov_apply`, `IsSecondOrderField`, `isSecondOrderField_def`, `isSecondOrderField_iff`, `fieldSemivariogram`, `fieldSemivariogram_def`, `fieldSemivariogram_apply`, `fieldSemivariogram_self`, `fieldSemivariogram_nonneg`, `fieldSemivariogram_eq_covariance`, `fieldSemivariogram_symm`, `variance_sum_eq_neg_quadForm_semivariogram`, `fieldSemivariogram_isConditionallyNegDef` …

**Literature-linked results**

- *theorem, exact match* — Schoenberg Hilbert-space isometric embedding of √γ, positive semidefiniteness of the Matérn kernel, and BLP/BLUE optimality of Simple, Ordinary, and Universal Kriging. (6 declarations; Schoenberg 1938; Cressie 1993; Stein 1999)

**Sources**: [Cressie 1993](https://doi.org/10.1002/9781119115151), *Statistics for Spatial Data*; [Stein 1999](https://doi.org/10.1007/978-1-4612-1494-6), *Interpolation of Spatial Data: Some Theory for Kriging*; [Schoenberg 1938](https://doi.org/10.1090/s0002-9947-1938-1501980-0), *Metric spaces and positive definite functions*


