# Zeta Moments

Area `PaperLib.NumberTheory.ZetaMoments` of DeepMind's PaperLib: 11 modules, 87 public theorems, 25 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CosineDiagonal` | 27 | Harper Smoothing Weights and Cosine-Exponential Diagonal Bounds |
| `HadamardShift` | 3 | Hadamard Partial Fraction and Smoothed Perron Integration |
| `HarperMoments` | 5 | Multi-Block Harper Truncated-Exponential $L^2$ Moment Bounds |
| `LogZetaUpper` | 3 | Conditional Soundararajan–Harper Log-Zeta Upper Bound |
| `PerronLogShift` | 2 | Shifted Smoothed Perron Explicit Formula for `-ζ'/ζ` |
| `PrimeSquareTail` | 3 | Conditional Prime-Square Tail Truncation on the Critical Line |
| `PrimeTailMarkov` | 18 | Stirling-Markov Tail Bounds for Soundararajan's Prime Dirichlet Polynomials |
| `SmoothedPerron` | 11 | Smoothed Perron Kernel, Left-Plane `ζ'/ζ` Bounds, and Conditional Vertical Estimate |
| `SoundararajanBounds` | 3 | Soundararajan Conditional Dyadic Moment Bounds |
| `SoundararajanMoment` | 9 | Soundararajan Conditional Moment Analytic Infrastructure |
| `SoundararajanTail` | 3 | Soundararajan's Conditional Upper-Tail Measure Bound for `ζ(1/2 + it)` |

### Harper Smoothing Weights and Cosine-Exponential Diagonal Bounds

`PaperLib.NumberTheory.ZetaMoments.CosineDiagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/CosineDiagonal.lean) · 27 public theorems · 4 definitions · 765 lines

Flags: 1 formalization caveat

Mertens prime-block weights and finite combinatorial diagonal bounds for Harper's dyadic interval-splitting zeta-moment estimates:

1. Harper smoothing weights `AnalyticNumberTheory.harperWeight` and explicit Mertens bounds `sum_inv_primes_Ioc_le`, `sum_inv_primes_le`, and `sum_prime_gt_one_div_sq_le`.
2. Cosine prime sums `AnalyticNumberTheory.cosPrimeSum`, single-prime Fourier Taylor coefficients `AnalyticNumberTheory.cosCoeff`, the shifted correlation bound `sum_cosCoeff_mul_cosCoeff_shift_le`, and the coupled `cos(t log p)` + `cos(2 t log p)` diagonal bound `sum_coupledCosCoeff_sq_le`.
3. Concrete non-vacuity witnesses on small parameters.

**Main declarations**

- `AnalyticNumberTheory.harperWeight`, `harperWeight_def`, `harperWeight_nonneg`, `harperWeight_le_one`, `harperWeight_pos`, `sum_inv_primes_Ioc_le`, `sum_inv_primes_le`, `sum_prime_gt_one_div_sq_le`.
- `AnalyticNumberTheory.cosPrimeSum`, `cosPrimeSum_def`, `cosPrimeSum_empty`, `cosPrimeSum_zero_left`, `cosPrimeSum_zero_right`, `continuous_cosPrimeSum`.
- `AnalyticNumberTheory.cosCoeff`, `cosCoeff_def`, `sum_cosCoeff_mul_cosCoeff_shift_le`, `AnalyticNumberTheory.coupledCosCoeff`, `coupledCosCoeff_def`, `sum_coupledCosCoeff_sq_le`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Harper 2020](https://doi.org/10.1017/fmp.2019.7), *Moments of random multiplicative functions, I: Low moments, better than squareroot cancellation, and critical multiplicative chaos*; [Heap, Radziwiłł & Soundararajan 2019](https://doi.org/10.1093/qmathj/haz027), *Sharp upper bounds for fractional moments of the Riemann zeta function*


### Hadamard Partial Fraction and Smoothed Perron Integration

`PaperLib.NumberTheory.ZetaMoments.HadamardShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/HadamardShift.lean) · 3 public theorems · 1 definitions · 1,427 lines

Establishes the real-variable Taylor inequality `exp(-λ) - λ - λ^2 / 2 ≤ 0` for `λ ≥ 0.492`, conditional nonvanishing of `riemannZeta` on `Re s > 1 / 2` under `RiemannHypothesis`, and the combined `[σ₀, 2]` smoothed Perron + `[1 / 2, σ₀]` Hadamard-digamma upper bound for `Real.log ‖riemannZeta (1 / 2 + t * I)‖` in terms of the smoothed von Mangoldt prime-power sum.

**Main declarations**

- `RiemannZeta.exp_neg_sub_sub_half_sq_nonpos`: Taylor comparison `exp(-λ) - λ - λ^2 / 2 ≤ 0` for `492 / 1000 ≤ λ`.
- `RiemannZeta.riemannZeta_ne_zero_of_one_half_lt_re_of_rh`: nonvanishing of `riemannZeta` on `1 / 2 < s.re` (`s ≠ 1`) under `RiemannHypothesis`.
- `RiemannZeta.log_norm_riemannZeta_le_vonMangoldt_sum_of_rh`: conditional upper bound on `Real.log ‖riemannZeta (1 / 2 + t * I)‖` via the smoothed von Mangoldt sum up to `x`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Heap, Radziwiłł & Soundararajan 2019](https://doi.org/10.1093/qmathj/haz027), *Sharp upper bounds for fractional moments of the Riemann zeta function*


### Multi-Block Harper Truncated-Exponential $L^2$ Moment Bounds

`PaperLib.NumberTheory.ZetaMoments.HarperMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/HarperMoments.lean) · 5 public theorems · 12 definitions · 1,286 lines

Develops the multi-block `truncExp` $L^2$ moment inequality on `[T, 2T]` via Montgomery–Vaughan coupling Harper prime blocks `B i`, prime-square factors `P_sq` with frequency `2 * t * log p`, and an unsmoothed prime Dirichlet polynomial `B_next`.

**Main declarations**

- `AnalyticNumberTheory.integral_prod_truncExp_cosPrimeSum_mul_sq_mul_markov_le`, `AnalyticNumberTheory.integral_prod_truncExp_cosPrimeSum_mul_markov_le`, `AnalyticNumberTheory.integral_prod_truncExp_cosPrimeSum_mul_sq_le`, `AnalyticNumberTheory.integral_prod_truncExp_cosPrimeSum_le`: multi-block truncated-exponential $L^2$ moment bounds on `[T, 2T]`.
- `AnalyticNumberTheory.integral_prod_truncExp_cosPrimeSum_witness`: concrete non-vacuity witness on `{2, 3}`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Harper 2020](https://doi.org/10.1017/fmp.2019.7), *Moments of random multiplicative functions, I: Low moments, better than squareroot cancellation, and critical multiplicative chaos*; [Harper, Nikeghbali & Radziwiłł 2015](https://doi.org/10.1007/978-3-319-22240-0_11), *A Note on Helson’s Conjecture on Moments of Random Multiplicative Functions*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*


### Conditional Soundararajan–Harper Log-Zeta Upper Bound

`PaperLib.NumberTheory.ZetaMoments.LogZetaUpper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/LogZetaUpper.lean) · 3 public theorems · 0 definitions · 631 lines

Establishes the conditional (under `RiemannHypothesis`) Soundararajan–Harper upper bound for `Real.log ‖riemannZeta (1 / 2 + t * I)‖` and `‖riemannZeta (1 / 2 + t * I)‖` on `t ∈ [T, 2T]` for `2 ≤ x ≤ T^2` and `λ ∈ [0.492, 2]`, splitting the smoothed von Mangoldt prime-power sum from `PaperLib.NumberTheory.ZetaMoments.HadamardShift` into primes `p ≤ x`, prime squares `p ≤ min(√x, log T)` (with tail `min(√x, log T) < p ≤ √x` controlled via `PaperLib.NumberTheory.ZetaMoments.PrimeSquareTail`), and higher prime powers `p^m` (`m ≥ 3`).

**Main declarations**

- `RiemannZeta.exists_log_norm_riemannZeta_half_add_le_of_rh`: conditional Soundararajan–Harper upper bound on `Real.log ‖riemannZeta (1 / 2 + t * I)‖` away from zeros.
- `RiemannZeta.exists_norm_riemannZeta_half_add_le_of_rh`: conditional Soundararajan–Harper exponential upper bound on `‖riemannZeta (1 / 2 + t * I)‖`.
- `RiemannZeta.exists_norm_riemannZeta_half_add_le_of_rh_nonvacuous`: intended-domain non-vacuity witness on `(λ = 1, T, x = T, t = T)`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Heap, Radziwiłł & Soundararajan 2019](https://doi.org/10.1093/qmathj/haz027), *Sharp upper bounds for fractional moments of the Riemann zeta function*; [Harper 2020](https://doi.org/10.1017/fmp.2019.7), *Moments of random multiplicative functions, I: Low moments, better than squareroot cancellation, and critical multiplicative chaos*


### Shifted Smoothed Perron Explicit Formula for `-ζ'/ζ`

`PaperLib.NumberTheory.ZetaMoments.PerronLogShift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/PerronLogShift.lean) · 2 public theorems · 1 definitions · 1,227 lines

Proves the shifted smoothed Perron explicit formula for `(-logDeriv riemannZeta s) * Real.log x + deriv (-logDeriv riemannZeta) s` on `1 / 2 < s.re ≤ 2`, `T / 2 ≤ s.im ≤ 3 * T` via rectangular contour shifting from `Re z = 3` to `Re z = -(2M + 1)`.

**Main declarations**

- `RiemannZeta.exists_smoothed_perron_logDeriv_formula`: shifted smoothed Perron explicit formula for `(-logDeriv riemannZeta s) * log x + deriv (-logDeriv riemannZeta) s`.
- `RiemannZeta.exists_smoothed_perron_logDeriv_formula_nonvacuous`: intended-domain non-vacuity check at `(T = 10, x = 4, s = 3 / 2 + 10 * I)`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*


### Conditional Prime-Square Tail Truncation on the Critical Line

`PaperLib.NumberTheory.ZetaMoments.PrimeSquareTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/PrimeSquareTail.lean) · 3 public theorems · 1 definitions · 1,122 lines

Establishes the uniform conditional bound (under `RiemannHypothesis`) on the prime-square tail `∑_{min(√x, log T) < p ≤ √x} p^{-(1 + 2it)}` for `T ≥ T₀`, `2 ≤ x ≤ T^2`, and `t ∈ [T, 2T]`. The upper regime `(log T)^10 < u ≤ T` is handled by shifting a difference of truncated Perron integrals for `-logDeriv riemannZeta` from `Re w = 1 / log T` to `Re w = -1 / 4` using the conditional vertical bound from `PaperLib.NumberTheory.ZetaMoments.SmoothedPerron`, subtracting higher prime powers via `Chebyshev.psi_sub_theta_le_mul_sqrt`, and transferring via discrete summation by parts.

**Main declarations**

- `RiemannZeta.exists_norm_sum_vonMangoldt_inv_shift_le_of_rh`: uniform conditional bound on `∑ n ∈ Finset.Ioc ⌊(Real.log T) ^ 10⌋₊ ⌊u⌋₊, (Λ n : ℂ) / (n : ℂ) ^ (1 + 2 * t * I)` for `(Real.log T) ^ 10 ≤ u ≤ T` and `t ∈ [T, 2 * T]`.
- `RiemannZeta.exists_norm_sum_prime_inv_sq_tail_le_of_rh`: uniform conditional bound on `∑_{min(√x, log T) < p ≤ √x} p^{-(1 + 2it)}` for `2 ≤ x ≤ T^2` and `t ∈ [T, 2 * T]`.
- `RiemannZeta.exists_norm_sum_prime_inv_sq_tail_le_of_rh_nonvacuous`: intended-domain non-vacuity check exhibiting both nonempty and empty filter instances.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Heap, Radziwiłł & Soundararajan 2019](https://doi.org/10.1093/qmathj/haz027), *Sharp upper bounds for fractional moments of the Riemann zeta function*; [Harper 2020](https://doi.org/10.1017/fmp.2019.7), *Moments of random multiplicative functions, I: Low moments, better than squareroot cancellation, and critical multiplicative chaos*


### Stirling-Markov Tail Bounds for Soundararajan's Prime Dirichlet Polynomials

`PaperLib.NumberTheory.ZetaMoments.PrimeTailMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/PrimeTailMarkov.lean) · 18 public theorems · 3 definitions · 1,252 lines

Flags: 2 formalization caveats

Self-contained measure and combinatorial infrastructure for Soundararajan's conditional upper-tail bounds on `zetaLargeValueSet T V = {t ∈ [T, 2T] : ‖riemannZeta (1 / 2 + t * I)‖ ≥ exp V}`:

1. `RiemannZeta.zetaLargeValueSet` and its `@[simp]`, measurability, and monotonicity API.
2. Stirling's `√n` upper bound `factorial_le_exp_mul_sqrt_mul_div_exp_pow` (`n! ≤ e √n (n/e)^n`) and the telescoping bound `sum_Icc_one_div_sqrt_le` (`∑_{1 ≤ n ≤ N} 1 / √n ≤ 2 √N`).
3. Mertens prime-square sum bound `norm_sum_primeSq_le`, `RiemannZeta.soundPrimeCoeff`, `RiemannZeta.soundPrimeSum`, and Stirling-Markov tail estimates across Regimes 1 and 2 (`volume_soundPrimeSum_regime1_le` and `volume_soundPrimeSum_regime2_le`).

**Main declarations**

- `RiemannZeta.zetaLargeValueSet`, `RiemannZeta.zetaLargeValueSet_def`, `RiemannZeta.mem_zetaLargeValueSet_iff`, `RiemannZeta.zetaLargeValueSet_subset_Icc`, `RiemannZeta.measurableSet_zetaLargeValueSet`, `RiemannZeta.zetaLargeValueSet_anti_right`.
- `RiemannZeta.factorial_le_exp_mul_sqrt_mul_div_exp_pow`, `RiemannZeta.sum_Icc_one_div_sqrt_le`, `RiemannZeta.norm_sum_primeSq_le`.
- `RiemannZeta.soundPrimeCoeff`, `RiemannZeta.soundPrimeCoeff_def`, `RiemannZeta.soundPrimeCoeff_nonneg_and_le_one`, `RiemannZeta.soundPrimeSum`, `RiemannZeta.soundPrimeSum_def`, `RiemannZeta.soundPrimeSum_split`, `RiemannZeta.volume_norm_sum_prime_le_stirling`, `RiemannZeta.volume_zetaLargeValueSet_le_add_of_split`.
- `RiemannZeta.volume_soundPrimeSum_regime1_le`, `RiemannZeta.volume_soundPrimeSum_regime2_le`.

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Heap, Radziwiłł & Soundararajan 2019](https://doi.org/10.1093/qmathj/haz027), *Sharp upper bounds for fractional moments of the Riemann zeta function*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*


### Smoothed Perron Kernel, Left-Plane `ζ'/ζ` Bounds, and Conditional Vertical Estimate

`PaperLib.NumberTheory.ZetaMoments.SmoothedPerron` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/SmoothedPerron.lean) · 11 public theorems · 2 definitions · 812 lines

Flags: 1 formalization caveat

Develops the truncated smoothed Perron kernel `u ↦ (2π)⁻¹ ∫_{-H}^H u^{c + iy} / (c + iy)^2 dy`, simple trivial zeros at negative even integers, uniform `O(log (|Im z| + 2M + 4))` left-plane bounds for `logDeriv riemannZeta`, and the conditional `RiemannHypothesis` vertical bound on `Re z ≥ 3 / 4`.

**Main declarations**

- `RiemannZeta.smoothedPerronKernel`, `RiemannZeta.smoothedPerronKernel_def`, `RiemannZeta.norm_smoothedPerronKernel_sub_max_log_le`: truncated smoothed Perron kernel and its `u^c / H` approximation to `max 0 (Real.log u)`.
- `RiemannZeta.meromorphicOrderAt_riemannZeta_neg_two_mul`: simple trivial zeros at `-(2 * n)`.
- `RiemannZeta.norm_logDeriv_riemannZeta_neg_odd_le`, `RiemannZeta.norm_logDeriv_riemannZeta_horizontal_left_le`: uniform `O(log (|Im z| + 2M + 4))` bounds on `Re z = -(2M + 1)` and on left horizontal segments `Re z ∈ [-(2M + 1), -1/2]`.
- `RiemannZeta.exists_norm_logDeriv_riemannZeta_le_of_re_ge_three_fourths_of_rh`: conditional vertical bound `‖logDeriv riemannZeta z‖ ≤ C log (|Im z| + 2)` for `Re z ≥ 3 / 4` under `RiemannHypothesis`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*


### Soundararajan Conditional Dyadic Moment Bounds

`PaperLib.NumberTheory.ZetaMoments.SoundararajanBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/SoundararajanBounds.lean) · 3 public theorems · 0 definitions · 527 lines

Assembles Soundararajan's upper-tail measure estimates from `PaperLib.NumberTheory.ZetaMoments.SoundararajanTail` with the layer-cake identity and regime-by-regime Gaussian–`erf` bounds of `PaperLib.NumberTheory.ZetaMoments.SoundararajanMoment` to establish the regime-splitting upper bound and Soundararajan's `(log T)^{k^2 + s}` dyadic moment bound under `RiemannHypothesis`.

**Main declarations**

- `RiemannZeta.integral_zeta_rpow_split_le`: four-regime layer-cake split upper bound isolating the Regime 2 interval integral.
- `RiemannZeta.exists_zetaDyadicMoment_le_of_rh_of_pos`: Soundararajan's conditional moment bound `∫ t in T..(2 * T), ‖riemannZeta (1 / 2 + t * I)‖ ^ (2 * k) ≤ D₃ * T * (Real.log T) ^ (k ^ 2 + s)` for all `k ≥ 1` and `s > 0`.
- `RiemannZeta.soundararajan_bounds_nonvacuous`: intended-domain non-vacuity check at `(k = 1, s = 1)`.

**Sources**: [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Laurinčikas 1996](https://doi.org/10.1007/978-94-017-2091-5), *Limit Theorems for the Riemann Zeta-Function*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Heap, Radziwiłł & Soundararajan 2019](https://doi.org/10.1093/qmathj/haz027), *Sharp upper bounds for fractional moments of the Riemann zeta function*


### Soundararajan Conditional Moment Analytic Infrastructure

`PaperLib.NumberTheory.ZetaMoments.SoundararajanMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/SoundararajanMoment.lean) · 9 public theorems · 0 definitions · 628 lines

Provides the self-contained analytic components for upper-tail moment bounds on `∫ t in T..(2 * T), ‖riemannZeta (1 / 2 + t * I)‖ ^ (2 * k)` under standard Lean axioms:

1. A general exponential layer-cake identity (via `MeasureTheory.lintegral_lintegral_swap`) in both `ENNReal` and Bochner integral forms, together with its specialization to `‖riemannZeta (1 / 2 + t * I)‖ ^ (2 * k)`.
2. A Gaussian interval integral bound for `∫ V in c..d, V * Real.exp (2 * k * V - a * V ^ 2)` proved via completing the square and `integral_gaussian`.
3. Parameterized regime-by-regime integral bounds across Regime 0 (`V ≤ V₀`), Regime 1 (`∫ V in c..d` with exponential decay parameter `α > 0`), Regime 2 (split at `W` on `c..d`), and Regime 3 (`Set.Ioi c` with super-exponential decay `exp (-κ * V * log V)`).

**Main results**

- `PaperLib.NumberTheory.ZetaMoments.lintegral_rpow_eq_exp_layercake`, `PaperLib.NumberTheory.ZetaMoments.integral_rpow_eq_exp_layercake`: general exponential layer-cake identities in `ENNReal` and Bochner integral form.
- `PaperLib.NumberTheory.ZetaMoments.lintegral_norm_riemannZeta_rpow_eq_layercake`, `PaperLib.NumberTheory.ZetaMoments.integral_norm_riemannZeta_rpow_eq_layercake`: specializations to `‖riemannZeta (1 / 2 + t * I)‖ ^ (2 * k)` on `[T, 2 * T]`.
- `PaperLib.NumberTheory.ZetaMoments.integral_mul_exp_sub_mul_sq_le`: weighted Gaussian interval integral bound via completing the square and `integral_gaussian`.
- `PaperLib.NumberTheory.ZetaMoments.lintegral_regime0_le`, `PaperLib.NumberTheory.ZetaMoments.integral_regime1_bound_le`, `PaperLib.NumberTheory.ZetaMoments.integral_regime2_split_bound_le`, `PaperLib.NumberTheory.ZetaMoments.lintegral_regime3_bound_le`: parameterized four-regime upper-tail integral bounds.

**Sources**: [Laurinčikas 1996](https://doi.org/10.1007/978-94-017-2091-5), *Limit Theorems for the Riemann Zeta-Function*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Heap, Radziwiłł & Soundararajan 2019](https://doi.org/10.1093/qmathj/haz027), *Sharp upper bounds for fractional moments of the Riemann zeta function*


### Soundararajan's Conditional Upper-Tail Measure Bound for `ζ(1/2 + it)`

`PaperLib.NumberTheory.ZetaMoments.SoundararajanTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaMoments/SoundararajanTail.lean) · 3 public theorems · 1 definitions · 1,042 lines

Combines the Stirling-Markov bounds of `PaperLib.NumberTheory.ZetaMoments.PrimeTailMarkov` with Regime 3 (`(1 / 2) * L₂ * L₃ < V`) and the conditional log-zeta upper bound from `PaperLib.NumberTheory.ZetaMoments.LogZetaUpper` to establish the conditional Soundararajan upper-tail measure bounds on `RiemannZeta.zetaLargeValueSet T V`.

**Main declarations**

- `RiemannZeta.volume_soundPrimeSum_regime3_le`: unconditional Regime 3 Markov bound for `RiemannZeta.soundPrimeSum`.
- `RiemannZeta.exists_soundararajan_tail_measure_bound_of_rh`: Soundararajan's conditional upper-tail measure theorem across all three regimes assuming `RiemannHypothesis`.
- `RiemannZeta.exists_soundararajan_tail_measure_bound_of_rh_nonvacuous`: intended-domain non-vacuity witness on `zetaLargeValueSet`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Laurinčikas 1996](https://doi.org/10.1007/978-94-017-2091-5), *Limit Theorems for the Riemann Zeta-Function*; [Soundararajan 2009](https://doi.org/10.4007/annals.2009.170.981), *Moments of the Riemann zeta function*; [Heap, Radziwiłł & Soundararajan 2019](https://doi.org/10.1093/qmathj/haz027), *Sharp upper bounds for fractional moments of the Riemann zeta function*


