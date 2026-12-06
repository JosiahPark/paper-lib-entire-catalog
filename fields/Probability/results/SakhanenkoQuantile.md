# Sakhanenko Quantile

Area `PaperLib.Probability.SakhanenkoQuantile` of DeepMind's PaperLib: 11 modules, 188 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CondCenterBounds` | 8 | Scaling Invariance and Center CDF Deviation Bounds for Conditional Kernels |
| `CondDensity` | 50 | Conditional Quantile Couplings and Smooth Conditional Densities |
| `CondDensityApprox` | 1 | Conditional Density Gaussian Sandwich for Smooth Sakhanenko Sums |
| `CondQuantile` | 2 | Conditional Quantile Coupling Deviation Inequality |
| `CondTailBounds` | 6 | Tail Relative Bounds and Quantile Inversion for Conditional Kernels |
| `CoupledSaddlepoint` | 7 | Coupled Saddlepoint Expansions for Independent Sakhanenko Sums |
| `CramerTilt` | 32 | Exponential Tilting, Cumulant Bounds, and Cramér Tail Approximations for Sakhanenko Sums |
| `Defs` | 47 | Sakhanenko Moment and Smoothness Classes and Exponential Tail Lemmas |
| `LocalClt` | 13 | Cramér Local Central Limit Theorem and Chernoff Density Bounds for Smooth Sakhanenko Sums |
| `Quantile` | 15 | Reflection Invariance, Fourier Density, and Sakhanenko 1D Quantile Inequality |
| `SmoothSumDensity` | 7 | Smoothness Closure and Marginal Density Identification for Sakhanenko Sums |

### Scaling Invariance and Center CDF Deviation Bounds for Conditional Kernels

`PaperLib.Probability.SakhanenkoQuantile.CondCenterBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/CondCenterBounds.lean) · 8 public theorems · 0 definitions · 562 lines

This module establishes positive scale invariance of `Measure.charFunDensity`, `ProbabilityTheory.smoothJointDensity`, `ProbabilityTheory.smoothMargDensity`, and `ProbabilityTheory.smoothCondKernel`, together with central-window CDF comparison and quantile-deviation inversion bounds needed for the Sakhanenko conditional quantile inequality.

**Main declarations**

- `ProbabilityTheory.charFunDensity_map_mul`, `ProbabilityTheory.smoothJointDensity_map_mul`, `ProbabilityTheory.smoothMargDensity_map_mul`, `ProbabilityTheory.cdf_smoothCondKernel_map_mul`: scaling invariance of Fourier-inversion conditional densities and CDFs under `x ↦ c * x`.
- `ProbabilityTheory.cdf_gaussianReal_toNNReal_eq`, `ProbabilityTheory.cdf_gaussianReal_sub_ge`: Gaussian CDF tail identity and lower increment bound on `[-3, 3]`.
- `ProbabilityTheory.condCdf_center_error`: global CDF discrepancy bound from a local Gaussian exponential sandwich on `[-c₂ * B * B₀, c₂ * B * B₀]` and outer tail decay.
- `ProbabilityTheory.condDev_center_of_cdf_err`: central-window quantile deviation bound from a CDF approximation bound on `|t - t₀| ≤ 2 * √vs`.

**Sources**: [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Sakhanenko 2006](https://doi.org/10.1007/s11202-006-0119-1), *Estimates in the invariance principle in terms of truncated power moments*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*


### Conditional Quantile Couplings and Smooth Conditional Densities

`PaperLib.Probability.SakhanenkoQuantile.CondDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/CondDensity.lean) · 50 public theorems · 7 definitions · 1,083 lines

Flags: 1 formalization caveat

This module develops two components for dyadic conditional quantile couplings of independent real random variables:

1. **General conditional quantile transformation and linear reconstruction**: for any Markov kernel `κ : Kernel ℝ ℝ` disintegrating `(X₀, T₀)` (in particular `condDistrib T₀ X₀ P'` for arbitrary real distributions, discrete or continuous), `ProbabilityTheory.condQuantileMap` transports an independent centered Gaussian variable `V₀` given `Y₀` to `U₀` so that `(Y₀, U₀)` has the joint law of `(X₀, T₀)`. Combined with Gaussian orthogonality of `N₀ = N₁ + N₂` and `V₀ = α₂ * N₁ - α₁ * N₂` and the linear reconstruction maps `ProbabilityTheory.linearReconstructLeft` and `ProbabilityTheory.linearReconstructRight`, this recovers independent copies `(Y₁, Y₂)` of `(X₁, X₂)` as explicit Borel-measurable functions of `(Y₀, N₁, N₂)`.
2. **Explicit smooth conditional density and Markov kernel**: for finite measures `ν₁, ν₂` with integrable characteristic functions and `0 < α₁ + α₂`, `ProbabilityTheory.smoothJointDensity`, `ProbabilityTheory.smoothMargDensity`, `ProbabilityTheory.smoothCondDensity`, and `ProbabilityTheory.smoothCondKernel` give an everywhere-defined atomless Markov kernel whose 2D composition-product equals the pushforward of `ν₁.prod ν₂` under `(x₁, x₂) ↦ (x₁ + x₂, α₂ * x₁ - α₁ * x₂)` and which agrees almost everywhere with `condDistrib`.

**Main declarations**

- `ProbabilityTheory.condQuantileMap`, `ProbabilityTheory.measurable_condQuantileMap`, `ProbabilityTheory.hasLaw_pair_condQuantileMap`, `ProbabilityTheory.hasLaw_pair_condQuantileMap_condDistrib`: general conditional quantile transformation and joint-law disintegration pushforward.
- `ProbabilityTheory.indepFun_sum_weightedDiff_gaussian`, `ProbabilityTheory.indepFun_cond_aux_of_indepFun`: Gaussian orthogonality and independence of `N₁ + N₂` (paired with independent auxiliary variables `W`) from `α₂ * N₁ - α₁ * N₂`.
- `ProbabilityTheory.linearReconstructLeft`, `ProbabilityTheory.linearReconstructRight`, `ProbabilityTheory.hasLaw_linearReconstruct`, `ProbabilityTheory.condQuantile_linearReconstruct`: linear reconstruction of independent summands from `(Y₀, U₀)`.
- `ProbabilityTheory.smoothJointDensity`, `ProbabilityTheory.smoothMargDensity`, `ProbabilityTheory.smoothCondDensity`, `ProbabilityTheory.smoothCondKernel`: explicit Fourier inversion joint, marginal, and conditional densities and atomless Markov kernel.
- `ProbabilityTheory.map_linear_prod_eq_withDensity_smoothJointDensity`, `ProbabilityTheory.map_add_prod_eq_withDensity_smoothMargDensity`, `ProbabilityTheory.compProd_smoothCondKernel_eq`, `ProbabilityTheory.condDistrib_ae_eq_smoothCondKernel`: 2D Fubini change-of-variables, exact composition-product identity, and almost-everywhere identification with `condDistrib`.

**Sources**: [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Sakhanenko 2006](https://doi.org/10.1007/s11202-006-0119-1), *Estimates in the invariance principle in terms of truncated power moments*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Conditional Density Gaussian Sandwich for Smooth Sakhanenko Sums

`PaperLib.Probability.SakhanenkoQuantile.CondDensityApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/CondDensityApprox.lean) · 1 public theorems · 0 definitions · 692 lines

This module establishes a two-sided pointwise Gaussian sandwich and exponential outer tail decay bounds for `ProbabilityTheory.smoothCondDensity` of two independent smooth Sakhanenko sums `(finsetSumLaw μ₁, finsetSumLaw μ₂)`.

**Main declarations**

- `ProbabilityTheory.sakhanenko_smoothCondDensity_sandwich`: two-sided pointwise Gaussian sandwich on `|t - t₀| ≤ c₂ * B * B₀` (with `16 * CE * c₂ ≤ 1`) and exponential outer tail integral bounds on `Ioi (t₀ + c₂ * B * B₀)` and `Iio (t₀ - c₂ * B * B₀)` for `smoothCondDensity`.

**Sources**: [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Sakhanenko 2006](https://doi.org/10.1007/s11202-006-0119-1), *Estimates in the invariance principle in terms of truncated power moments*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*


### Conditional Quantile Coupling Deviation Inequality

`PaperLib.Probability.SakhanenkoQuantile.CondQuantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/CondQuantile.lean) · 2 public theorems · 0 definitions · 639 lines

This module establishes the Sakhanenko two-sum conditional quantile coupling deviation inequality on the moderate-deviation window for `ProbabilityTheory.smoothCondKernel` and `ProbabilityTheory.condQuantileMap` applied to two independent smooth Sakhanenko sums `(finsetSumLaw μ₁, finsetSumLaw μ₂)`.

**Main declarations**

- `ProbabilityTheory.sakhanenko_condQuantile_cdf_eq_dev_le`: general-scale conditional CDF-inversion deviation bound whenever `cdf (smoothCondKernel ν₁ ν₂ α₁ α₂ s) t = cdf (gaussianReal 0 B₀sq) v₀` on `|s|, |t| ≤ c₂ * lam * Bsq` and `c₃ ≤ lam * B`.
- `ProbabilityTheory.sakhanenko_condQuantile_dev_le`: Sakhanenko conditional quantile inequality for both `condQuantileMap (smoothCondKernel ν₁ ν₂ α₁ α₂) B₀sq.toNNReal s v₀` and the corresponding upper quantile `(smoothCondKernel ν₁ ν₂ α₁ α₂ s).upperQuantile (cdf (gaussianReal 0 B₀sq) v₀)`.

**Sources**: [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Sakhanenko 2006](https://doi.org/10.1007/s11202-006-0119-1), *Estimates in the invariance principle in terms of truncated power moments*


### Tail Relative Bounds and Quantile Inversion for Conditional Kernels

`PaperLib.Probability.SakhanenkoQuantile.CondTailBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/CondTailBounds.lean) · 6 public theorems · 0 definitions · 756 lines

This module proves two-sided relative Gaussian tail bounds and moderate-deviation quantile inversion bounds on `2 * √vs < d` for nonnegative probability densities satisfying a local Gaussian exponential sandwich and exponential outer-tail decay.

**Main declarations**

- `ProbabilityTheory.gaussianQ_ge_two_thirds_vs_div_d_mul_phi`: Mills' ratio lower bound for scaled Gaussian tails `gaussianQ (d / √vs)` on `2 * √vs < d`.
- `ProbabilityTheory.exp_neg_gamma_Bsq_le_mul_gaussianQ`: absorbs exponential outer-tail terms `exp (-γ * Bsq)` into `(24 * √(γ / 2) / γ / √Bsq) * gaussianQ (d / √vs)`.
- `ProbabilityTheory.integral_pow3_exp_neg_Ioi_le`, `ProbabilityTheory.condTail_rem_int_le`: gamma/cubic remainder integral bounds for tail exponential linearization.
- `ProbabilityTheory.condTail_rel_bounds`: two-sided relative tail comparison `exp (-CT * (...)) * gaussianQ (d / √vs) ≤ ∫_{Ioi d} g ≤ exp (CT * (...)) * gaussianQ (d / √vs)`.
- `ProbabilityTheory.condDev_tail_of_rel_bounds`: moderate-deviation quantile-coupling inequality from two-sided relative Gaussian tail bounds.

**Sources**: [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Sakhanenko 2006](https://doi.org/10.1007/s11202-006-0119-1), *Estimates in the invariance principle in terms of truncated power moments*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*


### Coupled Saddlepoint Expansions for Independent Sakhanenko Sums

`PaperLib.Probability.SakhanenkoQuantile.CoupledSaddlepoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/CoupledSaddlepoint.lean) · 7 public theorems · 0 definitions · 668 lines

This module establishes the coupled parameter identities, cumulant-generating-function MVT and cubic Taylor bounds, saddlepoint shift bounds, harmonic conditional variance bounds, and coupled saddlepoint rate-function expansion for two independent Sakhanenko sums.

**Main declarations**

- `ProbabilityTheory.coupled_param_identities`: coupled variance and weight identities.
- `ProbabilityTheory.coupled_reconstruct_args`: linear reconstruction argument decomposition.
- `ProbabilityTheory.deriv_cgf_finsetSumLaw_mvt_bounds`: mean-value bounds for `cgf` derivatives.
- `ProbabilityTheory.cgf_finsetSumLaw_taylor_cube`: cubic Taylor bounds for `cgf` on `[-1/50, 1/50]`.
- `ProbabilityTheory.coupled_saddlepoint_shift_le`: shift bound on `t₀`.
- `ProbabilityTheory.coupled_saddlepoint_var_bounds`: harmonic conditional variance bounds.
- `ProbabilityTheory.coupled_saddlepoint_rate_and_var_approx`: coupled cubic rate expansion and variance-ratio perturbation bounds.

**Sources**: [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Sakhanenko 2006](https://doi.org/10.1007/s11202-006-0119-1), *Estimates in the invariance principle in terms of truncated power moments*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*


### Exponential Tilting, Cumulant Bounds, and Cramér Tail Approximations for Sakhanenko Sums

`PaperLib.Probability.SakhanenkoQuantile.CramerTilt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/CramerTilt.lean) · 32 public theorems · 1 definitions · 1,485 lines

This module develops exponential tilting, cumulant Taylor bounds, a tilted Berry–Esseen estimate, and Cramér moderate-deviation relative tail approximations for independent non-i.i.d. sums in the Sakhanenko moment class `ProbabilityTheory.IsSakhanenkoSum μ 1` (and single-variable summands satisfying `ProbabilityTheory.HasSakhanenkoCond ν 1`).

**Main declarations**

- `ProbabilityTheory.HasSakhanenkoCond.Ioo_subset_interior_integrableExpSet`, `ProbabilityTheory.HasSakhanenkoCond.mgf_le_two_of_abs_le_half`: analytic domain of the MGF and uniform `[1, 2]` MGF bounds on `|h| ≤ 1 / 2` when `lam = 1`.
- `ProbabilityTheory.HasSakhanenkoCond.abs_deriv_cgf_le`, `ProbabilityTheory.HasSakhanenkoCond.abs_iteratedDeriv_three_cgf_le`, `ProbabilityTheory.HasSakhanenkoCond.abs_iteratedDeriv_four_cgf_le`, `ProbabilityTheory.HasSakhanenkoCond.integral_abs_sub_deriv_cgf_cube_tilted_le`, `ProbabilityTheory.HasSakhanenkoCond.abs_iteratedDeriv_two_cgf_sub_le`, `ProbabilityTheory.HasSakhanenkoCond.iteratedDeriv_two_cgf_bounds`: single-variable cumulant bounds proportional to `∫ x, x ^ 2 ∂ν`.
- `ProbabilityTheory.cgf_finsetSumLaw`, `ProbabilityTheory.tilted_finsetSumLaw`, `ProbabilityTheory.iteratedDeriv_cgf_finsetSumLaw`: additivity of the CGF and its derivatives and factorization of the tilted law for `finsetSumLaw μ`.
- `ProbabilityTheory.cramer_invert_mean_finsetSumLaw`: solves `deriv (cgf id (finsetSumLaw μ)) h = u` for `|u| ≤ (1 / 100) * Bsq`.
- `ProbabilityTheory.tilted_finsetSumLaw_berry_esseen_le`, `ProbabilityTheory.finsetSumLaw_berry_esseen_le`: non-i.i.d. tilted and untilted Berry–Esseen bounds for `finsetSumLaw μ`.
- `ProbabilityTheory.sakhanenko_cramer_tail_approx_le`, `ProbabilityTheory.sakhanenko_cramer_rel_tail_bounds`: Laplace-tilted tail approximation and two-sided relative Cramér moderate-deviation bounds for `finsetSumLaw μ` with universal constants.

**Sources**: [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*


### Sakhanenko Moment and Smoothness Classes and Exponential Tail Lemmas

`PaperLib.Probability.SakhanenkoQuantile.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/Defs.lean) · 47 public theorems · 4 definitions · 1,336 lines

This module defines the non-i.i.d. Sakhanenko moment class `ProbabilityTheory.HasSakhanenkoCond`, finite independent sum laws `ProbabilityTheory.finsetSumLaw`, the Sakhanenko sum class `ProbabilityTheory.IsSakhanenkoSum` ($\mathfrak{D}(\lambda)$), and the smooth Sakhanenko sum class `ProbabilityTheory.IsSmoothSakhanenkoSum` ($\mathfrak{D}_0(\lambda, \mu)$), together with rescaling properties, Gaussian membership, and the three auxiliary exponential moment inequalities used in functional Komlós–Major–Tusnády strong approximations.

**Main declarations**

- `ProbabilityTheory.HasSakhanenkoCond`: single-variable Sakhanenko exponential cubic-moment condition (`λ * ∫ |x| ^ 3 * exp (λ * |x|) ∂ν ≤ ∫ x ^ 2 ∂ν`), zero mean, positive variance.
- `ProbabilityTheory.finsetSumLaw`: law of `∑ i : Fin n, X_i` for independent laws `μ`.
- `ProbabilityTheory.IsSakhanenkoSum`, `ProbabilityTheory.IsSmoothSakhanenkoSum`: the Sakhanenko sum class $\mathfrak{D}(\lambda)$ and smooth subclass $\mathfrak{D}_0(\lambda, \mu)$ controlled by the tilted $L^1$ characteristic-function tail bound.
- `ProbabilityTheory.HasSakhanenkoCond.mgf_le_exp`: quadratic MGF bound `∫ exp (t * x) ∂ν ≤ exp (t ^ 2 * ∫ x ^ 2 ∂ν)` for `|t| ≤ λ` (in particular `|t| ≤ λ / 3`).
- `ProbabilityTheory.mgf_le_exp_of_integrable_exp_abs`: quadratic MGF bound from a symmetric exponential moment `∫ exp (λ * |x|) ∂ν ≤ c₁`.
- `ProbabilityTheory.truncSq_exp_moment_le`: uniform exponential moment bound on the truncated quadratic statistic `(S_n^* / B_n)^2` for independent Sakhanenko summands.

**Sources**: [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Cramér Local Central Limit Theorem and Chernoff Density Bounds for Smooth Sakhanenko Sums

`PaperLib.Probability.SakhanenkoQuantile.LocalClt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/LocalClt.lean) · 13 public theorems · 0 definitions · 864 lines

This module establishes the exact pointwise exponential-tilting identity for the Fourier-inversion density `Measure.charFunDensity` of a smooth Sakhanenko sum `ProbabilityTheory.finsetSumLaw μ`, characteristic-function Taylor and Feller modulus bounds for centered tilted Sakhanenko summands on `|h| ≤ 1 / 120` and `|t| ≤ 1 / 120`, a global Chernoff upper bound on `(finsetSumLaw μ).charFunDensity x`, and a uniform Cramér local central limit theorem at the tilted mean `μh = deriv (cgf id (finsetSumLaw μ)) h`.

**Main declarations**

- `ProbabilityTheory.IsSmoothSakhanenkoSum.integrable_charFunDensity_tilted`, `ProbabilityTheory.IsSmoothSakhanenkoSum.integrable_charFunDensity_finsetSumLaw`: Lebesgue integrability of the Fourier-inversion densities of `finsetSumLaw μ` and its exponential tilts.
- `ProbabilityTheory.IsSmoothSakhanenkoSum.tilted_charFunDensity_eq_of_abs_lt`, `ProbabilityTheory.tilted_charFunDensity_eq`, `ProbabilityTheory.charFunDensity_eq_exp_neg_mul_tilted`: exact pointwise identity `((finsetSumLaw μ).tilted (h * ·)).charFunDensity x = exp (h * x - cgf id (finsetSumLaw μ) h) * (finsetSumLaw μ).charFunDensity x` for every `x : ℝ`.
- `ProbabilityTheory.cexp_mul_charFun_tilted_finsetSumLaw_eq_prod`, `ProbabilityTheory.norm_charFun_tilted_finsetSumLaw_le_exp`, `ProbabilityTheory.norm_cexp_mul_charFun_tilted_finsetSumLaw_sub_exp_le`: factorization and quantitative Gaussian characteristic-function bounds for centered tilted Sakhanenko summands on `|h| ≤ 1 / 120` and `|t| ≤ 1 / 120`.
- `ProbabilityTheory.sakhanenko_charFunDensity_chernoff_le_explicit`, `ProbabilityTheory.sakhanenko_charFunDensity_chernoff_le`: global Chernoff upper bound on `(finsetSumLaw μ).charFunDensity x`.
- `ProbabilityTheory.sakhanenko_charFunDensity_local_clt_explicit`, `ProbabilityTheory.sakhanenko_charFunDensity_local_clt`, `ProbabilityTheory.sakhanenko_charFunDensity_pos_of_local_clt`: uniform Cramér local central limit theorem at `deriv (cgf id (finsetSumLaw μ)) h` and strict positivity / saddlepoint lower bound for `(finsetSumLaw μ).charFunDensity`.

**Sources**: [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*; [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Sakhanenko 2006](https://doi.org/10.1007/s11202-006-0119-1), *Estimates in the invariance principle in terms of truncated power moments*


### Reflection Invariance, Fourier Density, and Sakhanenko 1D Quantile Inequality

`PaperLib.Probability.SakhanenkoQuantile.Quantile` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/Quantile.lean) · 15 public theorems · 0 definitions · 752 lines

This module establishes reflection invariance (`x ↦ -x`), Fourier-inversion densities and atomlessness for smooth Sakhanenko sums, and Sakhanenko's one-dimensional quantile-coupling deviation inequality on the moderate-deviation window.

**Main declarations**

- `ProbabilityTheory.HasSakhanenkoCond.neg`, `ProbabilityTheory.IsSakhanenkoSum.neg`, `ProbabilityTheory.finsetSumLaw_map_neg`, `ProbabilityTheory.IsSmoothSakhanenkoSum.neg`: reflection invariance under `x ↦ -x` for Sakhanenko summands, sum laws, and smooth Sakhanenko sums.
- `ProbabilityTheory.IsSmoothSakhanenkoSum.eq_withDensity_charFunDensity_finsetSumLaw`, `ProbabilityTheory.IsSmoothSakhanenkoSum.nullSingletonClass_finsetSumLaw`: $L^1$ Fourier inversion density and atomlessness of `finsetSumLaw μ` for smooth Sakhanenko sums.
- `ProbabilityTheory.IsSmoothSakhanenkoSum.cdf_quantile_finsetSumLaw`, `ProbabilityTheory.IsSmoothSakhanenkoSum.cdf_upperQuantile_finsetSumLaw`, `ProbabilityTheory.IsSmoothSakhanenkoSum.map_quantile_cdf_gaussianReal_finsetSumLaw`, `ProbabilityTheory.IsSmoothSakhanenkoSum.map_upperQuantile_cdf_gaussianReal_finsetSumLaw`: exact CDF inversion on `(0, 1)` and inverse-transform coupling from `gaussianReal 0 Bsq` to `finsetSumLaw μ` for both the lower and upper quantile functions.
- `ProbabilityTheory.sakhanenko_cdf_eq_dev_of_abs_le_two_mul`, `ProbabilityTheory.sakhanenko_median_dev_le`: constant-free Berry–Esseen CDF comparison on `|x| ≤ 2 * B` and explicit median deviation bound.
- `ProbabilityTheory.sakhanenko_cdf_eq_dev_le_one`, `ProbabilityTheory.sakhanenko_cdf_eq_dev_le`, `ProbabilityTheory.sakhanenko_quantile_dev_le`: Sakhanenko's 1D moderate-deviation quantile coupling inequality with universal absolute constants independent of `n`, `μ`, `lam`, and `mu`.

**Sources**: [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Sakhanenko 2006](https://doi.org/10.1007/s11202-006-0119-1), *Estimates in the invariance principle in terms of truncated power moments*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*


### Smoothness Closure and Marginal Density Identification for Sakhanenko Sums

`PaperLib.Probability.SakhanenkoQuantile.SmoothSumDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SakhanenkoQuantile/SmoothSumDensity.lean) · 7 public theorems · 0 definitions · 275 lines

This module proves monotonicity in the smoothness parameter `mu` and `Fin.append` closure for `ProbabilityTheory.IsSakhanenkoSum` and `ProbabilityTheory.IsSmoothSakhanenkoSum`, together with the convolution formula, continuity, and Fourier-inversion identification of `ProbabilityTheory.smoothMargDensity` for two independent smooth Sakhanenko sums.

**Main declarations**

- `ProbabilityTheory.IsSmoothSakhanenkoSum.mono_mu`: monotonicity of `IsSmoothSakhanenkoSum` in `mu`.
- `ProbabilityTheory.IsSakhanenkoSum.append`: closure of `IsSakhanenkoSum` under `Fin.append`.
- `ProbabilityTheory.finsetSumLaw_append`: convolution law of `finsetSumLaw (Fin.append μ₁ μ₂)`.
- `ProbabilityTheory.IsSmoothSakhanenkoSum.append`: closure of `IsSmoothSakhanenkoSum` under `Fin.append` with smoothness constant `2 * (mu₁ + mu₂)`.
- `ProbabilityTheory.smoothMargDensity_eq_integral_conv`: convolution integral representation of `smoothMargDensity`.
- `ProbabilityTheory.continuous_smoothMargDensity`: continuity of `smoothMargDensity`.
- `ProbabilityTheory.smoothMargDensity_eq_charFunDensity`: equality of `smoothMargDensity` with `(finsetSumLaw (Fin.append μ₁ μ₂)).charFunDensity`.

**Sources**: [Sakhanenko 1985](https://zbmath.org/0585.60044), *Estimates in the invariance principle*; [Petrov 1975](https://doi.org/10.1007/978-3-642-65809-9), *Sums of Independent Random Variables*


