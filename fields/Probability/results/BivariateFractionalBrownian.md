# Bivariate Fractional Brownian

Area `PaperLib.Probability.BivariateFractionalBrownian` of DeepMind's PaperLib: 6 modules, 123 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CovarianceStructure` | 44 | Moving-Average Bivariate Fractional Brownian Motion, Fractional Gaussian Noise, and Covariance |
| `FractionalIntegrals` | 10 | Fractional Harmonic and Laplace-Gamma Integrals |
| `MovingAverageKernels` | 33 | Moving-Average Fractional Kernels and L² Theory |
| `MovingAveragePlancherel` | 2 | Plancherel Representation for Moving-Average Fractional Kernels |
| `SpectralDensity` | 29 | Spectral Density and Bochner–Herglotz Theorem for Bivariate Fractional Gaussian Noise |
| `TwoSidedWiener` | 5 | Two-Sided Wiener Integrals on $L^2(\mathbb{R})$ |

### Moving-Average Bivariate Fractional Brownian Motion, Fractional Gaussian Noise, and Covariance

`PaperLib.Probability.BivariateFractionalBrownian.CovarianceStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BivariateFractionalBrownian/CovarianceStructure.lean) · 44 public theorems · 10 definitions · 1,341 lines

Flags: 4 formalization caveats

This module constructs causal and well-balanced moving-average bivariate fractional Brownian motion (fBm) and discrete-time bivariate fractional Gaussian noise (fGn) on the product of two two-sided Wiener probability spaces, evaluates their exact auto- and cross-covariance functions across the entire Hurst square `(H₁, H₂) ∈ (0, 1)²` (including the logarithmic critical line `H₁ + H₂ = 1`), proves joint Gaussianity and marginal weak stationarity of bivariate fGn, and establishes the exact power-law large-lag asymptotics and `O(h^{H₁ + H₂ - 2})` decay of the increment cross-covariances under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.BivariateFbmKind`: causal vs. well-balanced moving-average parameterization.
- `ProbabilityTheory.bivariateFbmRho`, `ProbabilityTheory.bivariateFbmEta`, `ProbabilityTheory.bivariateFbmWeight`: symmetric cross-correlation coefficient, causal asymmetry coefficient, and signed lag weight (including the logarithmic term on `H₁ + H₂ = 1`).
- `ProbabilityTheory.bivariateFbmCov`, `ProbabilityTheory.bivariateFgnCov`: closed-form covariance kernels of bivariate fBm and discrete-time bivariate fGn.
- `ProbabilityTheory.fbmMovingAverageLp`, `ProbabilityTheory.bivariateFbm`, `ProbabilityTheory.bivariateFgn`: `L²(ℝ)` moving-average kernel element and the resulting continuous-time bivariate fBm and discrete-time bivariate fGn processes.
- `ProbabilityTheory.bivariateFbm_integral_eq_zero`, `ProbabilityTheory.bivariateFbm_covariance_fst_fst`, `ProbabilityTheory.bivariateFbm_covariance_snd_snd`, `ProbabilityTheory.bivariateFbm_covariance_fst_snd`, `ProbabilityTheory.bivariateFbm_covariance_snd_fst`: zero mean and exact covariance formulas for moving-average bivariate fBm.
- `ProbabilityTheory.bivariateFgn_isGaussianProcess`, `ProbabilityTheory.bivariateFgn_fst_isWeaklyStationary`, `ProbabilityTheory.bivariateFgn_snd_isWeaklyStationary`, `ProbabilityTheory.bivariateFgn_covariance_fst_fst`, `ProbabilityTheory.bivariateFgn_covariance_snd_snd`, `ProbabilityTheory.bivariateFgn_covariance_fst_snd`, `ProbabilityTheory.bivariateFgn_covariance_snd_fst`: joint Gaussianity, marginal weak stationarity, and exact lag-`t - s` covariance structure of bivariate fGn.
- `ProbabilityTheory.bivariateFgnCov_neg_swap`, `ProbabilityTheory.bivariateFgnAsymptoticConst`, `ProbabilityTheory.tendsto_bivariateFgnCov_asymptotic`, `ProbabilityTheory.isBigO_bivariateFgnCov`: lag-reflection symmetry, asymptotic prefactor, exact power-law limit as `h → ∞`, and `O(h^{H₁ + H₂ - 2})` upper bound.

**Literature-linked results**

- *theorem, exact match* — Joint Gaussianity, closed-form cross-covariance of moving-average bivariate fBm and fGn (including the H1 + H2 = 1 logarithmic regime), weak stationarity, and h^(H1+H2-2) decay. (44 declarations; Lavancier, Philippe & Surgailis 2009; Amblard & Coeurjolly 2011; Didier & Pipiras 2011)

**Sources**: [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Embrechts & Maejima 2009](https://doi.org/10.2307/j.ctt7t1hk), *Selfsimilar Processes*; [Lavancier, Philippe & Surgailis 2009](https://doi.org/10.1016/j.spl.2009.08.015), *Covariance function of vector self-similar processes*; [Amblard & Coeurjolly 2011](https://doi.org/10.1109/tsp.2011.2162835), *Identification of the Multivariate Fractional Brownian Motion*; [Didier & Pipiras 2011](https://doi.org/10.3150/10-bej259), *Integral representations and properties of operator fractional Brownian motions*


### Fractional Harmonic and Laplace-Gamma Integrals

`PaperLib.Probability.BivariateFractionalBrownian.FractionalIntegrals` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BivariateFractionalBrownian/FractionalIntegrals.lean) · 10 public theorems · 0 definitions · 647 lines

Improper half-line Laplace–Gamma, fractional trigonometric, Frullani, and triple-difference sine integrals needed for harmonizable and moving-average covariance representations of fractional and bivariate fractional Brownian motions.

**Main declarations**

- `ProbabilityTheory.integral_rpow_mul_cexp_neg_Ioi`: complex Laplace transform of `u ^ β` on `(0, ∞)` for `β > -1` and `Re z > 0`.
- `ProbabilityTheory.integral_one_sub_cos_mul_rpow_Ioi`: power-weighted cosine difference integral `∫ y in Ioi 0, (1 - cos y) * y ^ (-(p + 1))` for `0 < p < 2`.
- `ProbabilityTheory.integral_sin_mul_rpow_Ioi`: power-weighted sine integral `∫ y in Ioi 0, sin y * y ^ (-(p + 1))` for `0 < p < 1`.
- `ProbabilityTheory.integral_sin_sub_mul_rpow_Ioi`: compensated power-weighted sine integral `∫ y in Ioi 0, (sin y - y) * y ^ (-(p + 1))` for `1 < p < 2`.
- `ProbabilityTheory.integral_sin_sub_frullani_Ioi`: Frullani sine integral `∫ y in Ioi 0, (sin (a * y) - a * sin y) / y ^ 2 = -a * log a` for `a > 0`.
- `ProbabilityTheory.integrableOn_one_sub_cos_mul_rpow_Ioi` and `ProbabilityTheory.integral_one_sub_cos_mul_rpow_scaling`: integrability and positive-frequency scaling of the power-weighted cosine difference kernel for `0 < p < 2`.
- `ProbabilityTheory.integrableOn_sin_triple_mul_rpow_Ioi`, `ProbabilityTheory.integral_sin_triple_mul_rpow_Ioi`, and `ProbabilityTheory.integral_sin_triple_div_sq_Ioi`: integrability and closed-form evaluation of the triple-difference sine integral across `0 < p < 2`, including the logarithmic case `p = 1`.

**Literature-linked results**

- *theorem, close match* — Exact Gamma-trigonometric and Frullani evaluations of improper cosine and sine power integrals on (0, inf) across regular and critical Hurst exponents. (10 declarations; Mandelbrot & Van Ness 1968; Lavancier, Philippe & Surgailis 2009)

**Sources**: [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Mandelbrot & Van Ness 1968](https://doi.org/10.1137/1010093), *Fractional Brownian Motions, Fractional Noises and Applications*; [Lavancier, Philippe & Surgailis 2009](https://doi.org/10.1016/j.spl.2009.08.015), *Covariance function of vector self-similar processes*


### Moving-Average Fractional Kernels and L² Theory

`PaperLib.Probability.BivariateFractionalBrownian.MovingAverageKernels` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BivariateFractionalBrownian/MovingAverageKernels.lean) · 33 public theorems · 10 definitions · 770 lines

Flags: 4 formalization caveats

This module defines the causal and well-balanced moving-average fractional Brownian motion (fBm) kernels, their normalization constants, and their exponentially damped regularizations, proves positivity and Euler Gamma-reflection identities for the normalization constants, and establishes square-integrability (`L²(ℝ)`) and `L²`-convergence of the damped approximation for all Hurst parameters `H ∈ (0, 1)`.

**Main declarations**

- `ProbabilityTheory.fbmPlusKernel`, `ProbabilityTheory.fbmMinusKernel`: the forward and backward fractional difference kernels `(t - x)_+^β - (-x)_+^β` and `(x - t)_+^β - x_+^β` with `u_+^0 := 1_{u > 0}`.
- `ProbabilityTheory.causalFbmConst`, `ProbabilityTheory.wellBalancedFbmConst`: the canonical normalization constants for causal and well-balanced moving-average fBm.
- `ProbabilityTheory.causalFbmKernel`, `ProbabilityTheory.wellBalancedFbmKernel`: the scaled moving-average kernels.
- `ProbabilityTheory.causalFbmConst_pos`, `ProbabilityTheory.wellBalancedFbmConst_pos`, `ProbabilityTheory.causalFbmConst_mul_gamma`, `ProbabilityTheory.two_mul_wellBalancedFbmConst_mul_gamma_cos`: positivity and Gamma-reflection identities for the normalization constants.
- `ProbabilityTheory.dampedPosRpow`, `ProbabilityTheory.dampedFbmPlus`: exponentially damped positive-part power and forward fractional difference kernels.
- `ProbabilityTheory.memLp_fbmPlusKernel`, `ProbabilityTheory.memLp_fbmMinusKernel`, `ProbabilityTheory.memLp_causalFbmKernel`, `ProbabilityTheory.memLp_wellBalancedFbmKernel`: `L²(ℝ)` membership for `0 < H < 1`.
- `ProbabilityTheory.integrable_dampedPosRpow`, `ProbabilityTheory.integrable_dampedFbmPlus`, `ProbabilityTheory.memLp_dampedFbmPlus`, `ProbabilityTheory.tendsto_sq_dampedFbmPlus`: `L¹(ℝ)` integrability and `L²(ℝ)` convergence as the damping parameter vanishes.

**Literature-linked results**

- *theorem, close match* — Positivity of causal and well-balanced normalization constants, L^2(R) square-integrability for 0 &lt; H &lt; 1, and L^1/L^2 properties of exponentially damped kernels. (33 declarations; Mandelbrot & Van Ness 1968; Lavancier, Philippe & Surgailis 2009; Coeurjolly, Amblard & Achard 2012)

**Sources**: [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Mishura 2008](https://doi.org/10.1007/978-3-540-75873-0), *Stochastic Calculus for Fractional Brownian Motion and Related Processes*; [Mandelbrot & Van Ness 1968](https://doi.org/10.1137/1010093), *Fractional Brownian Motions, Fractional Noises and Applications*; [Lavancier, Philippe & Surgailis 2009](https://doi.org/10.1016/j.spl.2009.08.015), *Covariance function of vector self-similar processes*; [Coeurjolly, Amblard & Achard 2012](https://doi.org/10.1051/ps/2012011), *Wavelet analysis of the multivariate fractional Brownian motion*


### Plancherel Representation for Moving-Average Fractional Kernels

`PaperLib.Probability.BivariateFractionalBrownian.MovingAveragePlancherel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BivariateFractionalBrownian/MovingAveragePlancherel.lean) · 2 public theorems · 3 definitions · 830 lines

This module computes the `L²(ℝ)` Fourier transforms of the causal and well-balanced moving-average fractional Brownian motion (fBm) kernels via exponentially damped `L¹ ∩ L²` approximations and derives the Plancherel equivalence between their time-domain `L²(ℝ)` inner products and the harmonizable spectral integrals on `(0, ∞)` for all Hurst parameters `H₁, H₂ ∈ (0, 1)`.

**Main declarations**

- `ProbabilityTheory.integral_causalFbmKernel_mul_eq_harmonic`: Plancherel equivalence between the causal moving-average kernel inner product and the harmonizable cross-spectral integral.
- `ProbabilityTheory.integral_wellBalancedFbmKernel_mul_eq_harmonic`: Plancherel equivalence between the well-balanced moving-average kernel inner product and the harmonizable cross-spectral integral.

**Literature-linked results**

- *theorem, exact match* — Plancherel inner-product identities equating time-domain causal and well-balanced moving-average kernel cross-integrals with frequency-domain harmonizable integrals. (2 declarations; Mandelbrot & Van Ness 1968; Lavancier, Philippe & Surgailis 2009; Didier & Pipiras 2011)

**Sources**: [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Mandelbrot & Van Ness 1968](https://doi.org/10.1137/1010093), *Fractional Brownian Motions, Fractional Noises and Applications*; [Lavancier, Philippe & Surgailis 2009](https://doi.org/10.1016/j.spl.2009.08.015), *Covariance function of vector self-similar processes*; [Didier & Pipiras 2011](https://doi.org/10.3150/10-bej259), *Integral representations and properties of operator fractional Brownian motions*


### Spectral Density and Bochner–Herglotz Theorem for Bivariate Fractional Gaussian Noise

`PaperLib.Probability.BivariateFractionalBrownian.SpectralDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BivariateFractionalBrownian/SpectralDensity.lean) · 29 public theorems · 6 definitions · 1,378 lines

Flags: 1 formalization caveat

Discrete-time cross-spectral density theory for causal and well-balanced moving-average bivariate fractional Gaussian noise (`ProbabilityTheory.bivariateFgnCov`) across `(H₁, H₂) ∈ (0, 1)²` under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.posRpow`: one-sided positive-part power `u ↦ if 0 < u then u ^ β else 0`.
- `ProbabilityTheory.bivariateFgnSpectralCoeff`: complex spectral amplitude prefactor `c̃₁₂`, Gamma-reflection identities, diagonal positivity, and conjugate-transpose symmetry.
- `ProbabilityTheory.bivariateFgnSpectralTerm`, `ProbabilityTheory.summable_bivariateFgnSpectralTerm`: folded `2πℤ`-periodization summand and summability for `H₁, H₂ > 0`.
- `ProbabilityTheory.bivariateFgnSpectralDensity`: cross-spectral density `f₁₂(μ)` with `2π`-periodicity, conjugate-transpose symmetry, reflection symmetry, and diagonal reality.
- `ProbabilityTheory.integrableOn_bivariateFgnSpectralDensity_Ioc`, `ProbabilityTheory.integral_exp_mul_bivariateFgnSpectralDensity`: `L¹((-π, π])` integrability and Bochner–Herglotz spectral representation across `(0, 1)²`.
- `ProbabilityTheory.summable_bivariateFgnCov_of_add_lt_one`, `ProbabilityTheory.bivariateFgnSpectralDensity_eq_tsum_of_summable`: `ℓ¹(ℤ)` summability for `H₁ + H₂ < 1` and pointwise Fourier-series inversion away from `2πℤ`.
- `ProbabilityTheory.tendsto_bivariateFgnSpectralDensity_nhdsGT_zero`, `ProbabilityTheory.tendsto_bivariateFgnSpectralDensity_nhdsLT_zero`, `ProbabilityTheory.tendsto_re_bivariateFgnSpectralDensity_nhdsNE_zero`, `ProbabilityTheory.tendsto_bivariateFgnSpectralDensity_self_nhdsNE_zero`: small-frequency power-law asymptotics as `μ → 0⁺`, `μ → 0⁻`, and `μ → 0`.

**Literature-linked results**

- *theorem, exact match* — Hermitian symmetry, Fourier-series inversion recovering lag-h bivariate fGn cross-covariances, l^1 summability for H1 + H2 &lt; 1, and directional |lam|^(1-H1-H2) zero-frequency asymptotics. (29 declarations; Lavancier, Philippe & Surgailis 2009; Amblard & Coeurjolly 2011; Coeurjolly, Amblard & Achard 2012)

**Sources**: [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Samorodnitsky & Taqqu 2017](https://doi.org/10.1201/9780203738818), *Stable Non-Gaussian Random Processes*; [Nourdin 2012](https://doi.org/10.1007/978-88-470-2823-4), *Selected Aspects of Fractional Brownian Motion*; [Lavancier, Philippe & Surgailis 2009](https://doi.org/10.1016/j.spl.2009.08.015), *Covariance function of vector self-similar processes*; [Amblard & Coeurjolly 2011](https://doi.org/10.1109/tsp.2011.2162835), *Identification of the Multivariate Fractional Brownian Motion*; [Coeurjolly, Amblard & Achard 2012](https://doi.org/10.1051/ps/2012011), *Wavelet analysis of the multivariate fractional Brownian motion*


### Two-Sided Wiener Integrals on $L^2(\mathbb{R})$

`PaperLib.Probability.BivariateFractionalBrownian.TwoSidedWiener` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/BivariateFractionalBrownian/TwoSidedWiener.lean) · 5 public theorems · 7 definitions · 1,098 lines

Given two independent standard pre-Brownian motions `Bpos Bneg : ℝ≥0 → Ω → ℝ` on a probability space `(Ω, P)`, we construct the two-sided Wiener stochastic integral as a real linear isometry `twoSidedWienerIntegral : Lp ℝ 2 (volume : Measure ℝ) →ₗᵢ[ℝ] Lp ℝ 2 P` by splitting each `φ : Lp ℝ 2 (volume : Measure ℝ)` into its positive-half restriction `u ↦ φ u` and reflected negative-half restriction `u ↦ φ (-u)` on finite horizons `[0, n]`, integrating against `Bpos` and `Bneg` via `IsPreBrownianReal.wienerIntegralL2`, and taking the `L²(P)` limit as `n → ∞`.

**Main declarations**

- `ProbabilityTheory.twoSidedWienerIntegral`: real linear isometry from `Lp ℝ 2 (volume : Measure ℝ)` into `Lp ℝ 2 P` driven by two independent pre-Brownian motions.
- `ProbabilityTheory.twoSidedWienerIntegral_integral_eq_zero`: vanishing expectation of every two-sided Wiener integral.
- `ProbabilityTheory.twoSidedWienerIntegral_covariance_eq`: covariance isometry `cov[I φ, I ψ; P] = ∫ x : ℝ, φ x * ψ x`.
- `ProbabilityTheory.twoSidedWienerIntegral_isGaussianProcess`: Gaussianity of the process `φ ↦ twoSidedWienerIntegral hpos hneg hind φ` on `Lp ℝ 2 (volume : Measure ℝ)`.
- `ProbabilityTheory.twoSidedWienerIntegral_covariance_indep_eq_zero`: orthogonality of two-sided Wiener integrals driven by independent pairs of pre-Brownian motions.
- `ProbabilityTheory.exists_two_indep_twoSidedWienerIntegrals`: unconditional existence of two independent pairs of independent pre-Brownian motions on the 4-fold canonical Wiener space.

**Literature-linked results**

- *theorem, close match* — Zero mean, L^2 inner-product covariance isometry, centered Gaussian-process law, and product-space existence of independent two-sided Wiener integrals. (5 declarations; Mandelbrot & Van Ness 1968; Didier & Pipiras 2011)

**Sources**: [Pipiras & Taqqu 2017](https://doi.org/10.1017/cbo9781139600347), *Long-Range Dependence and Self-Similarity*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Mandelbrot & Van Ness 1968](https://doi.org/10.1137/1010093), *Fractional Brownian Motions, Fractional Noises and Applications*; [Didier & Pipiras 2011](https://doi.org/10.3150/10-bej259), *Integral representations and properties of operator fractional Brownian motions*


