# Generating Function

Area `PaperLib.Probability.GeneratingFunction` of DeepMind's PaperLib: 13 modules, 489 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Complex` | 33 | Complex Probability Generating Functions, Convergence Disks, and Exponential-Tail Bounds |
| `Darroch` | 17 | General Darroch Mode Inequality for Poisson–Binomial Laws |
| `HarperDarroch` | 59 | Harper's Bernoulli Factorization, Poisson–Binomial Laws, and Darroch's Mode Inequality |
| `Khinchin/Defs` | 51 | Khinchin Families of Power Series, Tilted Laws, and the Fulcrum |
| `Khinchin/Gaussian` | 20 | Gaussian Khinchin Families and Maciá's Cumulant-Ratio Criterion |
| `Khinchin/StronglyGaussian` | 23 | Strongly Gaussian Khinchin Families, Hayman's Formula, and Báez–Duarte Substitution |
| `KleeneFixedPoint` | 45 | Kleene Extremal Fixed Points on Coordinatewise Unit Cubes |
| `Laurent/Basic` | 66 | Univariate Laurent and Signed Probability Generating Functions |
| `Laurent/Multivariate` | 33 | Multivariate Laurent Probability Generating Functions |
| `Multivariate` | 55 | Multivariate Probability Generating Functions, Marginals, and Coordinate First Moments |
| `MultivariateConvergence` | 13 | Weak Convergence via Multivariate Probability Generating Functions |
| `NonnegSeries` | 57 | Nonnegative Power Series Closure, Sub-Probability PGFs, and Constant-Limit Laplace Inversion |
| `Subgradient` | 17 | Fréchet Derivatives and Subgradient Inequalities for Multivariate Generating Functions |

### Complex Probability Generating Functions, Convergence Disks, and Exponential-Tail Bounds

`PaperLib.Probability.GeneratingFunction.Complex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Complex.lean) · 33 public theorems · 0 definitions · 791 lines

This module extends `Combinatorics.Analytic.complexPgf` (from `PaperLib.Combinatorics.Analytic.QuasiPower`) and `ProbabilityTheory.HasExpTail` (from `PaperLib.Probability.Moments.ExponentialTail`) across five areas:

1. **Random-variable bridge and unit-disk contraction**: integral representations of `complexPgf (μ.map X) z`, the unit-disk bound `‖complexPgf μ z‖ ≤ 1`, and strict contraction `‖complexPgf μ z‖ < 1` (with contrapositive `‖complexPgf μ z‖ = 1 → 1 ≤ ‖z‖`) whenever `0 < μ.real (Set.Ici 1)`.
2. **Convergence disk, convolution, and independence**: `HasSum` expansion from summability of `μ.real {k} * ‖z‖ ^ k`, multiplicativity under measure convolution `μ ∗ ν`, and multiplicativity along finite sums of mutually independent `ℕ`-valued random variables (`iIndepFun`).
3. **Exponential-tail convergence disks, derivatives at `1`, and Chernoff sum tails**: summability on `[0, Real.exp β⁻¹)`, analyticity of `complexPgf μ` on `Metric.ball 0 (Real.exp β⁻¹)` and at `1`, positivity of the first moment and nonvanishing of `deriv (complexPgf μ) 1` when `0 < μ.real (Set.Ici 1)`, exponential moment integrability, and uniform Chernoff upper-tail decay `2 * Real.exp (-c₆ * (c₄ * n + j))` for independent identically distributed `ℕ`-valued sums.
4. **One-dimensional complex inverse function theorem**: `Complex.exists_localInverse_analyticOnNhd`, deduced from `AnalyticAt.exists_openPartialHomeomorph`.
5. **Non-vacuity and sharpness witnesses**: positive witness on the fair geometric law `geometricMeasure ⟨1 / 2, _⟩` (analytic on `Metric.ball 0 2` with strict contraction at `1 / 2` and nonzero derivative at `1`), and sharpness counterexample on `Measure.dirac 0` showing that `0 < μ.real (Set.Ici 1)` cannot be dropped.

**Main declarations**

- `Combinatorics.Analytic.complexPgf_zero`, `Combinatorics.Analytic.complexPgf_dirac`, `Combinatorics.Analytic.complexPgf_eq_integral`, `Combinatorics.Analytic.complexPgf_map_eq_integral`, `Combinatorics.Analytic.complexPgf_map_eq_integral_of_norm_le_one`, `Combinatorics.Analytic.norm_complexPgf_le_measureReal_univ`, `Combinatorics.Analytic.norm_complexPgf_le_one`, `Combinatorics.Analytic.norm_complexPgf_lt_one_of_norm_lt_one`, `Combinatorics.Analytic.one_le_norm_of_norm_complexPgf_eq_one`.
- `Combinatorics.Analytic.hasSum_complexPgf_of_summable_norm`, `Combinatorics.Analytic.complexPgf_eq_tsum_of_summable_norm`, `Combinatorics.Analytic.summable_norm_pow_of_norm_le_one`, `Combinatorics.Analytic.summable_conv_norm_pow`, `Combinatorics.Analytic.complexPgf_conv`, `Combinatorics.Analytic.complexPgf_conv_of_norm_le_one`, `ProbabilityTheory.iIndepFun.complexPgf_sum`, `ProbabilityTheory.iIndepFun.complexPgf_sum_of_norm_le_one`, `ProbabilityTheory.iIndepFun.complexPgf_sum_const`, `ProbabilityTheory.iIndepFun.complexPgf_sum_const_of_norm_le_one`.
- `ProbabilityTheory.summable_mul_pow_of_hasExpTail`, `Combinatorics.Analytic.summable_norm_pow_of_hasExpTail`, `Combinatorics.Analytic.hasFPowerSeriesOnBall_complexPgf_of_hasExpTail`, `Combinatorics.Analytic.analyticOnNhd_complexPgf_of_hasExpTail`, `Combinatorics.Analytic.analyticAt_complexPgf_one_of_hasExpTail`, `Combinatorics.Analytic.deriv_complexPgf_one_eq_integral`, `Combinatorics.Analytic.integral_natCast_pos`, `Combinatorics.Analytic.deriv_complexPgf_one_ne_zero`, `ProbabilityTheory.integrable_exp_mul_of_hasExpTail`, `ProbabilityTheory.exists_exp_sum_ge_le_of_hasExpTail`.
- `Complex.exists_localInverse_analyticOnNhd`.
- `Combinatorics.Analytic.hasExpTail_geometricMeasure_half`, `Combinatorics.Analytic.geometricMeasure_half_complexPgf_witness`, `Combinatorics.Analytic.dirac_zero_complexPgf_sharpness`.

**Literature-linked results**

- *theorem, close match* — Establishes integral representations, convergence-disk analyticity, convolution multiplicativity, and exponential-tail characterization for complex probability generating functions. (33 declarations; Billingsley 1999; Hayman 1956)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Johnson, Kemp & Kotz 2005](https://doi.org/10.1002/0471715816), *Univariate Discrete Distributions*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*


### General Darroch Mode Inequality for Poisson–Binomial Laws

`PaperLib.Probability.GeneratingFunction.Darroch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Darroch.lean) · 17 public theorems · 2 definitions · 1,163 lines

This module extends `PaperLib.Probability.GeneratingFunction.HarperDarroch` from equal-parameter binomial laws to general heterogeneous Poisson–binomial laws `TauCeti.Probability.poissonBinomialMeasure p` on $\mathbb{N}$, proving complement symmetry, deterministic-trial reductions, Darroch's sharp mode localization bound $|m - \sum_{i \in \iota} p_i| < 1$, exact integer-mean mode uniqueness and existence, and concrete non-binomial separation witnesses.

**Main declarations**

- `ProbabilityTheory.poissonBinomialMeasure_symm_real_singleton`, `ProbabilityTheory.isDiscreteMode_poissonBinomial_symm_iff`: complement symmetry $p \mapsto 1 - p$ for singleton masses and discrete modes of Poisson–binomial laws.
- `ProbabilityTheory.mem_Icc_of_isDiscreteMode_poissonBinomial`, `ProbabilityTheory.poissonBinomialMeasure_equiv_congr`, `ProbabilityTheory.isDiscreteMode_poissonBinomial_equiv_iff`, `ProbabilityTheory.poissonBinomialMeasure_erase_eq_of_eq_zero`, `ProbabilityTheory.poissonBinomialMeasure_erase_eq_of_eq_one`, `ProbabilityTheory.poissonBinomialMeasure_eq_map_add_deterministic`, `ProbabilityTheory.isDiscreteMode_poissonBinomial_sub_deterministic`: mode support bounds and deterministic `0`/`1` trial reductions.
- `ProbabilityTheory.lt_add_one_of_isDiscreteMode_poissonBinomial`, `ProbabilityTheory.sub_one_lt_of_isDiscreteMode_poissonBinomial`, `ProbabilityTheory.abs_sub_mean_lt_one_of_isDiscreteMode_poissonBinomial`, `ProbabilityTheory.eq_of_isDiscreteMode_poissonBinomial_of_sum_eq`, `ProbabilityTheory.isDiscreteMode_poissonBinomial_of_sum_eq`: general Darroch mode inequality $|m - \sum_{i \in \iota} p_i| < 1$ and integer-mean mode characterization.
- `ProbabilityTheory.isDiscreteMode_poissonBinomial_fin2_one_third_two_thirds`, `ProbabilityTheory.not_isDiscreteMode_poissonBinomial_fin2_one_third_two_thirds`, `ProbabilityTheory.poissonBinomialMeasure_fin2_one_third_two_thirds_ne_binomial`: positive, negative, and non-binomial separation witnesses on `Fin 2`.

**Literature-linked results**

- *theorem, exact match* — Proves Darroch's mode-mean inequality |m - mu| &lt; 1 for general heterogeneous Poisson-binomial distributions on N. (17 declarations; Darroch 1964; Hoeffding 1956; Pitman 1997)

**Sources**: [Johnson, Kemp & Kotz 2005](https://doi.org/10.1002/0471715816), *Univariate Discrete Distributions*; [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Darroch 1964](https://doi.org/10.1214/aoms/1177703287), *On the Distribution of the Number of Successes in Independent Trials*; [Hoeffding 1956](https://doi.org/10.1214/aoms/1177728178), *On the Distribution of the Number of Successes in Independent Trials*; [Pitman 1997](https://doi.org/10.1006/jcta.1997.2747), *Probabilistic Bounds on the Coefficients of Polynomials with Only Real Zeros*


### Harper's Bernoulli Factorization, Poisson–Binomial Laws, and Darroch's Mode Inequality

`PaperLib.Probability.GeneratingFunction.HarperDarroch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/HarperDarroch.lean) · 59 public theorems · 8 definitions · 789 lines

This module develops generating-polynomial cumulant functionals, Harper's real-root Bernoulli factorization and its measure-theoretic bridge to Poisson–binomial laws on $\mathbb{N}$, discrete modes of measures on $\mathbb{N}$, binomial generating polynomials, binomial log-concavity, and Darroch's mode localization bound $|m - n p| < 1$.

**Main declarations**

- `ProbabilityTheory.polyMean`, `ProbabilityTheory.polyVariance`: normalized polynomial mean $\mu(P) = P'(1) / P(1)$ and polynomial variance $\sigma^2(P) = P''(1) / P(1) + \mu(P) - \mu(P)^2$ for $P \in \mathbb{R}[X]$, with multiplicative additivity (`ProbabilityTheory.polyMean_mul`, `ProbabilityTheory.polyVariance_mul`) and nonzero scalar invariance (`ProbabilityTheory.polyMean_C_mul`, `ProbabilityTheory.polyVariance_C_mul`).
- `ProbabilityTheory.bernoulliFactor`, `ProbabilityTheory.bernoulliProd`, `ProbabilityTheory.bernoulliParams`, `ProbabilityTheory.harperUnitParams`: Bernoulli linear factors $(1 - p) + p X$, finite Bernoulli product polynomials, root-reciprocal parameter lists $L(P)$, and `[0, 1]`-valued parameter tuples for real-rooted nonnegative polynomials.
- `ProbabilityTheory.pgf_poissonBinomialMeasure_eq_eval_prod`, `ProbabilityTheory.eq_C_eval_one_mul_bernoulliProd`, `ProbabilityTheory.polyMean_eq_sum_bernoulliParams`, `ProbabilityTheory.polyVariance_eq_sum_bernoulliParams`, `ProbabilityTheory.pgf_poissonBinomialMeasure_harperUnitParams`, `ProbabilityTheory.poissonBinomialMeasure_harperUnitParams_real_singleton`: Harper's Bernoulli factorization and exact identification of unit-normalized real-rooted nonnegative polynomials with `TauCeti.Probability.poissonBinomialMeasure`.
- `ProbabilityTheory.IsDiscreteMode`, `ProbabilityTheory.exists_isDiscreteMode`, `ProbabilityTheory.isDiscreteMode_binomial_two_half_one`, `ProbabilityTheory.not_isDiscreteMode_binomial_two_half_zero`: discrete modes of measures on $\mathbb{N}$, general existence for finite measures, and separation witnesses on $\mathrm{Bin}(2, 1/2)$.
- `ProbabilityTheory.binomialGenPoly`, `ProbabilityTheory.coeff_binomialGenPoly`, `ProbabilityTheory.coeff_binomialGenPoly_eq_binomial_real_singleton`, `ProbabilityTheory.eval_binomialGenPoly_eq_pgf_binomial`: binomial generating polynomials $B_{n, p}(X) = ((1 - p) + p X)^n$, factorial moments, and bridges to `ProbabilityTheory.binomial` and `TauCeti.Probability.pgf`.
- `ProbabilityTheory.coeff_binomialGenPoly_succ_mul`, `ProbabilityTheory.binomial_real_singleton_succ_mul`, `ProbabilityTheory.binomial_real_singleton_mul_le_sq`, `ProbabilityTheory.isDiscreteMode_binomial_iff`, `ProbabilityTheory.le_add_of_isDiscreteMode_binomial`, `ProbabilityTheory.sub_le_of_isDiscreteMode_binomial`, `ProbabilityTheory.abs_sub_mean_lt_one_of_isDiscreteMode_binomial`: adjacent-term recurrence, log-concavity of binomial singleton masses, support characterization of binomial modes, and Darroch's mode inequality $|m - n p| < 1$.

**Literature-linked results**

- *theorem, exact match* — Proves Harper's Bernoulli factorization connecting real-rooted generating polynomials to Poisson-binomial measures together with binomial mode bounds. (59 declarations; Harper 1967; Darroch 1964; Pitman 1997; Hoeffding 1956)

**Sources**: [Johnson, Kemp & Kotz 2005](https://doi.org/10.1002/0471715816), *Univariate Discrete Distributions*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Harper 1967](https://doi.org/10.1214/aoms/1177698956), *Stirling Behavior is Asymptotically Normal*; [Darroch 1964](https://doi.org/10.1214/aoms/1177703287), *On the Distribution of the Number of Successes in Independent Trials*; [Pitman 1997](https://doi.org/10.1006/jcta.1997.2747), *Probabilistic Bounds on the Coefficients of Polynomials with Only Real Zeros*; [Hoeffding 1956](https://doi.org/10.1214/aoms/1177728178), *On the Distribution of the Number of Successes in Independent Trials*


### Khinchin Families of Power Series, Tilted Laws, and the Fulcrum

`PaperLib.Probability.GeneratingFunction.Khinchin.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Khinchin/Defs.lean) · 51 public theorems · 10 definitions · 693 lines

Flags: 1 formalization caveat

A real formal power series `f = ∑ aₙ Xⁿ` defines a **Khinchin family** on `[0, R)` (`R > 0`) when `f` converges on the open disc of radius `R`, all coefficients `aₙ` are nonnegative with `a₀ > 0`, and at least one positive-index coefficient is strictly positive (`PowerSeries.IsKhinchin`). For each `t ∈ [0, R)`, exponential tilting produces a discrete probability mass function on `ℕ`, `PowerSeries.khinchinPMF f R t n = aₙ tⁿ / f(t)`, together with its pushforward Borel probability measure `PowerSeries.khinchinMeasure f R t` on `ℝ`, its standardized counterpart `PowerSeries.khinchinNormMeasure f R t` (for `t ∈ (0, R)`), and the logarithmic fulcrum `PowerSeries.fulcrum f s = log f(exp s)` on `(-∞, log R)`.

**Main declarations**

- `PowerSeries.IsKhinchin`, `PowerSeries.isKhinchin_def`, `PowerSeries.isKhinchin_iff`: predicate class for Khinchin power series on `[0, R)` and its structural characterizations.
- `PowerSeries.IsKhinchin.evalAt_pos`, `PowerSeries.IsKhinchin.tiltedVar_pos`, `PowerSeries.IsKhinchin.tiltedMean_pos`, `PowerSeries.IsKhinchin.strictMonoOn_tiltedMean`, `PowerSeries.IsKhinchin.onOpenDisc_map_complex`, `PowerSeries.IsKhinchin.continuousOn_evalAt`, `PowerSeries.IsKhinchin.contDiffOn_evalAt`, `PowerSeries.IsKhinchin.continuousOn_tiltedMean`, `PowerSeries.IsKhinchin.continuousOn_tiltedVar`: positivity, strict monotonicity, complex open-disc convergence, continuity, and smoothness of tilted moments.
- `PowerSeries.khinchinPMF`, `PowerSeries.khinchinPMF_zero`, `PowerSeries.khinchinPMF_apply`, `PowerSeries.khinchinMeasure`, `PowerSeries.khinchinProbMeasure`, `PowerSeries.khinchinStd`, `PowerSeries.khinchinNormalize`, `PowerSeries.khinchinNormMeasure`, `PowerSeries.khinchinNormProbMeasure`: Khinchin probability mass functions, measures, and standardized laws.
- `PowerSeries.integral_id_khinchinMeasure`, `PowerSeries.integral_sq_sub_khinchinMeasure`, `PowerSeries.integral_id_khinchinNormMeasure`, `PowerSeries.integral_sq_khinchinNormMeasure`, `PowerSeries.charFun_khinchinNormMeasure`, `PowerSeries.norm_charFun_khinchinNormMeasure`: exact mean, variance, and characteristic-function identities for Khinchin families.
- `PowerSeries.fulcrum`, `PowerSeries.fulcrum_def`, `PowerSeries.contDiffOn_fulcrum`, `PowerSeries.hasDerivAt_fulcrum`, `PowerSeries.deriv_fulcrum_eq_tiltedMean`, `PowerSeries.iteratedDeriv_two_fulcrum_eq_tiltedVar`: logarithmic fulcrum, smoothness, and first and second derivative identifications with tilted mean and variance.
- `PowerSeries.exists_isKhinchin` and `PowerSeries.exists_not_isKhinchin`: non-vacuity and non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes analyticity, strict convexity of the fulcrum, tilted mean and variance derivative identities, and product stability for Khinchin power-series families. (54 declarations; Hayman 1956; Johnson, Kemp & Kotz 2005)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Johnson, Kemp & Kotz 2005](https://doi.org/10.1002/0471715816), *Univariate Discrete Distributions*


### Gaussian Khinchin Families and Maciá's Cumulant-Ratio Criterion

`PaperLib.Probability.GeneratingFunction.Khinchin.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Khinchin/Gaussian.lean) · 20 public theorems · 4 definitions · 879 lines

A Khinchin family associated with a power series `f = ∑ aₙ Xⁿ` on `[0, R)` (`R > 0`) is **Gaussian** (`PowerSeries.IsGaussianKhinchin`) when its standardized laws `f.khinchinNormProbMeasure R t` converge weakly to the standard normal distribution `ProbabilityTheory.gaussianReal 0 1` as `t → R` from below (`𝓝[<] R`).

**Main declarations**

- `PowerSeries.IsGaussianKhinchin`, `PowerSeries.isGaussianKhinchin_def`: predicate for Gaussian Khinchin families and its unfolding equivalence.
- `PowerSeries.isGaussianKhinchin_iff_tendsto_charFun`, `PowerSeries.isGaussianKhinchin_iff_tendsto_charFun_fulcrum`: Lévy continuity characterizations in radial (`𝓝[<] R`) and logarithmic fulcrum (`𝓝[<] Real.log R`) coordinates.
- `PowerSeries.shiftedFulcrum`, `PowerSeries.shiftedFulcrum_def`, `PowerSeries.shiftedFulcrum_zero`, `PowerSeries.contDiffAt_shiftedFulcrum`, `PowerSeries.iteratedDeriv_one_shiftedFulcrum_zero`, `PowerSeries.iteratedDeriv_two_shiftedFulcrum_zero`, `PowerSeries.iteratedDeriv_shiftedFulcrum_zero_of_two_le`: shifted fulcrum cumulant-generating function and exact formulas for all its derivatives at `0`.
- `PowerSeries.mgf_khinchinNormMeasure_exp`, `PowerSeries.zero_mem_interior_integrableExpSet_khinchinNormMeasure`: local exponential integrability and MGF representation `mgf id (f.khinchinNormMeasure R (Real.exp s)) u = Real.exp (f.shiftedFulcrum s u)` on `Metric.ball 0 (f.khinchinStd (Real.exp s) * (Real.log R - s))`.
- `PowerSeries.iteratedDeriv_succ_exp_zero`, `PowerSeries.cumulant_moment_recurrence`, `PowerSeries.integral_pow_gaussianReal_zero_one`, `PowerSeries.tendsto_integral_pow_khinchinNormMeasure_fulcrum`, `PowerSeries.tendsto_integral_pow_khinchinNormMeasure`, `PowerSeries.isGaussianKhinchin_of_tendsto_iteratedDeriv_fulcrum`: log-MGF cumulant recurrence, convergence of all raw moments, and Maciá's cumulant-ratio Gaussianity criterion.
- `PowerSeries.not_isGaussianKhinchin_one_add_X`, `PowerSeries.exists_isKhinchin_not_isGaussianKhinchin`, `PowerSeries.exists_isGaussianKhinchin`: non-tautology and non-vacuity witnesses.

**Literature-linked results**

- *theorem, close match* — Proves characteristic-function characterizations and cumulant-ratio sufficient criteria for asymptotic normality of Khinchin families. (20 declarations; Hayman 1956; Dembo & Zeitouni 1998)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*


### Strongly Gaussian Khinchin Families, Hayman's Formula, and Báez–Duarte Substitution

`PaperLib.Probability.GeneratingFunction.Khinchin.StronglyGaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Khinchin/StronglyGaussian.lean) · 23 public theorems · 2 definitions · 1,099 lines

Flags: 1 formalization caveat

A Khinchin power series `f = ∑ aₙ Xⁿ` on `[0, R)` (`R > 0`) is **strongly Gaussian** (`PowerSeries.IsStronglyGaussianKhinchin`) when its tilted variance `f.tiltedVar t` diverges to `+∞` as `t → R⁻` and the characteristic function of its standardized law `f.khinchinNormMeasure R t` converges in `L¹([-π σ_f(t), π σ_f(t)])` to the standard normal characteristic function `θ ↦ exp (-θ² / 2)` as `t → R⁻`.

**Main declarations**

- `PowerSeries.IsStronglyGaussianKhinchin`, `PowerSeries.isStronglyGaussianKhinchin_def`, `PowerSeries.IsStronglyGaussianKhinchin.tiltedVar_tendsto_atTop`, `PowerSeries.IsStronglyGaussianKhinchin.khinchinStd_tendsto_atTop`: definition and basic variance/standard-deviation divergence consequences of strong Gaussianity.
- `PowerSeries.IsStronglyGaussianKhinchin.isGaussianKhinchin`, `PowerSeries.IsStronglyGaussianKhinchin.tiltedMean_tendsto_atTop`: strong Gaussianity implies ordinary Gaussianity and divergence of the tilted mean along `𝓝[<] R`.
- `PowerSeries.existsUnique_tiltedMean_eq`, `PowerSeries.existsUnique_tiltedMean_eq_of_pos`, `PowerSeries.saddlePoint`, `PowerSeries.saddlePoint_mem`, `PowerSeries.saddlePoint_mem_Ioo`, `PowerSeries.tiltedMean_saddlePoint`, `PowerSeries.saddlePoint_eq_of_tiltedMean_eq`, `PowerSeries.saddlePoint_zero`, `PowerSeries.saddlePoint_tendsto`: unique solvability and asymptotics of the saddle-point equation `f.tiltedMean t = y`.
- `PowerSeries.coeff_mul_pow_mul_std_div_evalAt_eq_integral`, `PowerSeries.tendsto_coeff_mul_pow_mul_std_div_evalAt`, `PowerSeries.asymptotic_coeff_of_tendsto`: exact Fourier inversion formula and general saddle-point coefficient asymptotics.
- `PowerSeries.exists_baezDuarte_seq`, `PowerSeries.baezDuarte_asymptotic`, `PowerSeries.baezDuarte_asymptotic_of_std_equiv`, `PowerSeries.hayman_asymptotic`, `PowerSeries.eventually_coeff_pos`: Báez–Duarte mean/variance substitution and Hayman's asymptotic formula.
- `PowerSeries.not_isStronglyGaussianKhinchin_one_add_X`, `PowerSeries.exists_not_isStronglyGaussianKhinchin`: non-tautology witnesses.

**Literature-linked results**

- *theorem, close match* — Proves saddle-point existence and uniqueness, Hayman's asymptotic coefficient formula, and substitution closure for strongly Gaussian Khinchin power series. (23 declarations; Hayman 1956; Athreya & Ney 1972)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*; [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*


### Kleene Extremal Fixed Points on Coordinatewise Unit Cubes

`PaperLib.Probability.GeneratingFunction.KleeneFixedPoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/KleeneFixedPoint.lean) · 45 public theorems · 2 definitions · 564 lines

Flags: 2 formalization caveats

This module develops the order-topological Kleene fixed-point theory for self-maps of the coordinatewise unit cube $[0, 1]^\iota$ (`Set.Icc (0 : ι → ℝ) 1`) over an arbitrary index type `ι`:

1. The forward and backward Kleene fixed-point candidates `ProbabilityTheory.kleeneMinFixedPt` and `ProbabilityTheory.kleeneMaxFixedPt` for maps `f : (ι → ℝ) → (ι → ℝ)`, defined coordinatewise as the supremum of `n ↦ f^[n] 0 i` and infimum of `n ↦ f^[n] 1 i`, together with evaluation identities at `0`-fixing maps, `1`-fixing maps, `id`, and constant `0`/`1` maps.
2. Coordinatewise boundedness of iterate ranges, unit-cube enclosure of all forward and backward Kleene iterates, and unit-cube membership of `ProbabilityTheory.kleeneMinFixedPt` and `ProbabilityTheory.kleeneMaxFixedPt` whenever `f` maps `[0, 1]^ι` into itself.
3. Monotone and antitone iterate convergence in the product topology on `ι → ℝ`, comparison `kleeneMinFixedPt f ≤ kleeneMaxFixedPt f`, pre-fixed and post-fixed point bounds on `[0, 1]^ι`, sequential fixed-point criteria, continuity-based least and greatest fixed-point characterizations (`IsLeast` and `IsGreatest`), order comparison across maps, and nontrivial strict separation witnesses.

**Main declarations**

- `ProbabilityTheory.kleeneMinFixedPt`: coordinatewise supremum of forward Kleene iterates `f^[n] 0` for `f : (ι → ℝ) → (ι → ℝ)`.
- `ProbabilityTheory.kleeneMaxFixedPt`: coordinatewise infimum of backward Kleene iterates `f^[n] 1` for `f : (ι → ℝ) → (ι → ℝ)`.
- `ProbabilityTheory.tendsto_iterate_zero_kleeneMinFixedPt`, `ProbabilityTheory.tendsto_iterate_one_kleeneMaxFixedPt`: product-topology convergence of `f^[n] 0` to `kleeneMinFixedPt f` and of `f^[n] 1` to `kleeneMaxFixedPt f`.
- `ProbabilityTheory.kleeneMinFixedPt_le_of_map_le`, `ProbabilityTheory.le_kleeneMaxFixedPt_of_le_map`: pre-fixed and post-fixed point bounds on `[0, 1]^ι`.
- `ProbabilityTheory.isLeast_fixedPoints_unitCube_kleeneMinFixedPt`, `ProbabilityTheory.isGreatest_fixedPoints_unitCube_kleeneMaxFixedPt`: least and greatest fixed-point characterizations of `kleeneMinFixedPt f` and `kleeneMaxFixedPt f` on `[0, 1]^ι` under continuity.
- `ProbabilityTheory.kleeneMinFixedPt_mono`, `ProbabilityTheory.kleeneMaxFixedPt_mono`: monotonicity of extremal fixed-point candidates under pointwise dominance on `[0, 1]^ι`.

**Literature-linked results**

- *theorem, close match* — Establishes order-topological Kleene fixed-point theorems, extremal fixed-point characterizations, and monotone parameter comparison on coordinatewise unit cubes. (45 declarations; Tarski 1955; Billingsley 1999)

**Sources**: [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*; [Tarski 1955](https://doi.org/10.2140/pjm.1955.5.285), *A lattice-theoretical fixpoint theorem and its applications*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*


### Univariate Laurent and Signed Probability Generating Functions

`PaperLib.Probability.GeneratingFunction.Laurent.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Laurent/Basic.lean) · 66 public theorems · 3 definitions · 1,007 lines

This module develops univariate real and complex Laurent probability generating functions for integer-valued random variables $X : \Omega \to \mathbb{Z}$, extending `TauCeti.Probability.pgf` from $\mathbb{N}$-valued counts to two-sided integer counts and signed distributions such as `TauCeti.Probability.skellamMeasure`.

**Main declarations**

- `ProbabilityTheory.laurentPGF`, `ProbabilityTheory.laurentPGF_def`, `ProbabilityTheory.laurentPGF_apply`, `ProbabilityTheory.laurentPGF_natCast`, `ProbabilityTheory.laurentPGF_neg`, `ProbabilityTheory.laurentPGF_exp_eq_mgf`: univariate real Laurent PGF $u \mapsto \int_\Omega u^{X(\omega)} \, dP(\omega)$, its bridge to `TauCeti.Probability.pgf` on $\mathbb{N}$-valued variables and to `ProbabilityTheory.mgf` at $u = e^t$, and its basic measure-theoretic API.
- `ProbabilityTheory.hasSum_laurentPGF`, `ProbabilityTheory.laurentPGF_eq_tsum`, `ProbabilityTheory.hasSum_laurentPGF_of_abs_eq_one`, `ProbabilityTheory.laurentPGF_neg_one_eq_tsum`: two-sided Laurent series expansion $\sum_{k \in \mathbb{Z}} P(X = k)\, u^k$ under integrability and automatically on the unit circle $|u| = 1$.
- `ProbabilityTheory.IndepFun.laurentPGF_add`, `ProbabilityTheory.iIndepFun.laurentPGF_sum`, `ProbabilityTheory.iIndepFun.laurentPGF_sum_smul`, `MeasureTheory.Measure.laurentPGF_conv`: multiplicativity over independent sums, integer-weighted linear combinations, and convolutions when $u \ne 0$ and factor integrands are integrable.
- `ProbabilityTheory.hasDerivAt_laurentPGF`, `ProbabilityTheory.analyticAt_laurentPGF`, `ProbabilityTheory.hasDerivAt_laurentPGF_one`, `ProbabilityTheory.deriv_laurentPGF_one`: analyticity and termwise differentiation wrt $u > 0$ via `ProbabilityTheory.analyticAt_mgf` composed with $t = \log u$.
- `ProbabilityTheory.complexLaurentPGF`, `ProbabilityTheory.measure_eq_of_complexLaurentPGF_sphere_eq`, `ProbabilityTheory.identDistrib_of_complexLaurentPGF_sphere_eq`, `ProbabilityTheory.measure_eq_of_laurentPGF_eventuallyEq`, `ProbabilityTheory.identDistrib_of_laurentPGF_eventuallyEq`: Fourier unit-circle uniqueness (without moment assumptions) and positive real uniqueness near $u = 1$ (via `TauCeti.Measure.ext_of_mgf`).
- `ProbabilityTheory.integrable_zpow_skellamMeasure`, `ProbabilityTheory.laurentPGF_skellamMeasure`, `ProbabilityTheory.hasLaw_skellamMeasure_of_laurentPGF_eqOn_Ioo`, `ProbabilityTheory.IndepFun.hasLaw_add_skellamMeasure_of_laurentPGF`, `ProbabilityTheory.skellamMeasure_conv_eq_of_laurentPGF`: exact Laurent PGF formula for `TauCeti.Probability.skellamMeasure` at every $u \ne 0$ and Skellam convolution stability via Laurent PGF uniqueness.
- Positive witnesses (`ProbabilityTheory.laurentPGF_skellamMeasure_two_three_two`, `ProbabilityTheory.laurentPGF_skellamMeasure_two_three_neg_two`) and heavy-tailed negative witness (`ProbabilityTheory.bilateralHeavyTailPMF`, `ProbabilityTheory.not_integrable_zpow_two_bilateralHeavyTailPMF`).

**Literature-linked results**

- *theorem, close match* — Establishes annulus convergence, uniqueness, negation reflection, independent-sum multiplicativity, and moment-derivative formulas for univariate Laurent PGFs. (66 declarations; Billingsley 1999; Hayman 1956)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Johnson, Kemp & Kotz 2005](https://doi.org/10.1002/0471715816), *Univariate Discrete Distributions*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Hayman 1956](https://doi.org/10.1515/crll.1956.196.67), *A Generalisation of Stirling's Formula*


### Multivariate Laurent Probability Generating Functions

`PaperLib.Probability.GeneratingFunction.Laurent.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Laurent/Multivariate.lean) · 33 public theorems · 2 definitions · 660 lines

This module develops multivariate real and complex Laurent probability generating functions for integer random vectors $X : \Omega \to \mathbb{Z}^\iota$ on finite index types $\iota$, building on `PaperLib.Probability.GeneratingFunction.Laurent.Basic`.

**Main declarations**

- `ProbabilityTheory.mvLaurentPGF`, `ProbabilityTheory.mvLaurentPGF_def`, `ProbabilityTheory.mvLaurentPGF_apply`, `ProbabilityTheory.mvLaurentPGF_congr`, `ProbabilityTheory.mvLaurentPGF_map`, `ProbabilityTheory.HasLaw.mvLaurentPGF_eq`: multivariate real Laurent PGF $u \mapsto \int_\Omega \prod_{i \in \iota} u_i^{X_i(\omega)} \, dP(\omega)$ and its pushforward/evaluation API.
- `ProbabilityTheory.mvLaurentPGF_piecewise_one`, `ProbabilityTheory.mvLaurentPGF_singleton_piecewise`: subset marginalization and single-coordinate specialization recovering univariate `laurentPGF`.
- `ProbabilityTheory.iIndepFun.mvLaurentPGF_eq_prod_laurentPGF`: factorization under mutual coordinate independence and integrable factor powers.
- `ProbabilityTheory.mvLaurentPGF_pow_eq_laurentPGF_sum`, `ProbabilityTheory.mvLaurentPGF_exp_eq_mgf`: reduction along power curves $i \mapsto w^{c_i}$ ($w \ne 0$) and exponential rays $i \mapsto \exp(s t_i)$ to univariate Laurent PGFs and MGFs.
- `ProbabilityTheory.hasDerivAt_update_mvLaurentPGF`, `ProbabilityTheory.hasDerivAt_update_mvLaurentPGF_one`: dominated-convergence coordinate-slice differentiation at $u_j > 0$ under local integrability.
- `ProbabilityTheory.mvComplexLaurentPGF`, `ProbabilityTheory.mvComplexLaurentPGF_exp_mul_I_eq_charFun`, `ProbabilityTheory.measure_eq_of_mvComplexLaurentPGF_sphere_eq`, `ProbabilityTheory.identDistrib_of_mvComplexLaurentPGF_sphere_eq`: multivariate complex Laurent PGF, identification with the characteristic function on `EuclideanSpace ℝ ι` over the unit torus, and moment-free unit-torus uniqueness.
- `ProbabilityTheory.measure_eq_of_mvLaurentPGF_eventuallyEq`, `ProbabilityTheory.measure_eq_of_mvLaurentPGF_eqOn_box`, `ProbabilityTheory.identDistrib_of_mvLaurentPGF_eventuallyEq`, `ProbabilityTheory.identDistrib_of_mvLaurentPGF_eqOn_box`: real-neighborhood and open-box uniqueness near $1$ via 1D ray reduction to `TauCeti.charFun_eq_of_mgf_eq` and `MeasureTheory.Measure.ext_of_charFun`.
- `ProbabilityTheory.mvLaurentPGF_pi_skellamMeasure`: positive multivariate product-Skellam witness.

**Literature-linked results**

- *theorem, close match* — Proves polyannulus convergence, marginal projections, coordinate reflection, and independent-vector multiplicativity for multivariate Laurent PGFs. (33 declarations; Billingsley 1999; Darroch & Ratcliff 1972)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Johnson, Kemp & Kotz 2005](https://doi.org/10.1002/0471715816), *Univariate Discrete Distributions*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Darroch & Ratcliff 1972](https://doi.org/10.1214/aoms/1177692379), *Generalized Iterative Scaling for Log-Linear Models*


### Multivariate Probability Generating Functions, Marginals, and Coordinate First Moments

`PaperLib.Probability.GeneratingFunction.Multivariate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Multivariate.lean) · 55 public theorems · 3 definitions · 871 lines

This module defines multivariate probability generating functions `ProbabilityTheory.multivariatePGF` on finite coordinate types, their formal coordinate partial derivative series `ProbabilityTheory.multivariatePGFPartialDeriv`, and the finite coordinate first-moment predicate `ProbabilityTheory.HasFiniteCoordFirstMoment`. It proves absolute summability on $[-1, 1]^\iota$, integral and subset-marginal identities, bridges to `TauCeti.Probability.pgf`, continuity, comparable-segment convexity in $[0, 1]^\iota$, monomial subgradient and product-complement bounds, and guarded convergence and monotonicity of formal partial derivative series.

**Main declarations**

- `ProbabilityTheory.hasSum_pmf_toReal`, `ProbabilityTheory.summable_pmf_toReal`, `ProbabilityTheory.tsum_pmf_toReal`: real summation of point masses of any `PMF α` to $1$.
- `ProbabilityTheory.multivariatePGF`: multivariate probability generating function $G_p(x) = \sum_{k \in \mathbb{N}^\iota} p(k) \prod_{i \in \iota} x_i^{k_i}$ of `p : PMF (ι → ℕ)`.
- `ProbabilityTheory.multivariatePGF_piecewise_one`, `ProbabilityTheory.multivariatePGF_singleton_piecewise_eq_pgf`, `ProbabilityTheory.iIndepFun.multivariatePGF_eq_prod_pgf`: subset marginals and bridges to `TauCeti.Probability.pgf`.
- `ProbabilityTheory.sum_partial_mul_sub_le_prod_pow_sub_prod_pow`, `ProbabilityTheory.prod_pow_sub_prod_pow_le_sum_partial_mul_sub`, `ProbabilityTheory.min_add_sum_partial_le_one_sub_prod_one_sub_pow`: monomial subgradient and product-complement inequalities.
- `ProbabilityTheory.HasFiniteCoordFirstMoment`: summability predicate for $\sum_k p(k) k_j$.
- `ProbabilityTheory.multivariatePGFPartialDeriv`: formal $j$-th partial derivative series of $G_p$.

**Literature-linked results**

- *theorem, close match* — Establishes absolute convergence on the closed unit cube, marginal specializations, product factorization under independence, and radial left-derivative mean identities. (55 declarations; Flajolet & Sedgewick 2009; Harris 1963)

**Sources**: [Johnson, Kemp & Kotz 2005](https://doi.org/10.1002/0471715816), *Univariate Discrete Distributions*; [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*


### Weak Convergence via Multivariate Probability Generating Functions

`PaperLib.Probability.GeneratingFunction.MultivariateConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/MultivariateConvergence.lean) · 13 public theorems · 1 definitions · 784 lines

This module establishes multivariate probability generating function (PGF) weak convergence criteria on finite-dimensional count lattices `ι → ℕ`, general countable discrete topological spaces, bounded-below integer lattices `ι → ℤ`, and mixed product spaces `(ι₁ → ℕ) × (ι₂ → ℕ)` and `(ι₁ → ℕ) × (ι₂ → ℤ)`, along **arbitrary** filters `l : Filter κ` (with no `IsCountablyGenerated` assumption):

1. **Singleton mass convergence from multivariate PGF convergence**: `ProbabilityTheory.tendsto_real_singleton_of_tendsto_multivariate_pgf_Ioo` proves by induction on `n` (for `Fin n → ℕ`, pushing forward a tilted measure along the first coordinate and applying `ProbabilityTheory.tendsto_real_singleton_of_tendsto_pgf_Ioo`, then applying the induction hypothesis to the restricted tail slice) and equivalence transfer via `Fintype.equivFin` that convergence of multivariate PGFs on `(0, δ)^ι` (`δ > 0`) with eventually bounded total masses implies pointwise convergence of all singleton masses `(μ c).real {k} → ν.real {k}`.
2. **Countable discrete weak convergence & `ProbabilityMeasure` / `TendstoInDistribution` on `ι → ℕ`**: `ProbabilityTheory.tendsto_probabilityMeasure_iff_forall_tendsto_singleton_of_discrete` and `ProbabilityTheory.tendstoInDistribution_iff_forall_tendsto_probReal_singleton_of_discrete` lift `ProbabilityTheory.tendsto_iff_forall_tendsto_singleton_anyFilter` via a countable injection into `ℕ`, yielding `ProbabilityTheory.tendsto_probabilityMeasure_pi_nat_of_tendsto_multivariate_pgf_Ioo`, `ProbabilityTheory.tendsto_toProbabilityMeasure_of_tendsto_multivariatePGF_Ioo`, and `ProbabilityTheory.tendstoInDistribution_pi_nat_of_tendsto_multivariate_pgf_Ioo`.
3. **Bounded-below integer tuples and mixed products**: `ProbabilityTheory.tendsto_probabilityMeasure_pi_int_of_boundedBelow_tendsto_zpow_Ioo`, `ProbabilityTheory.tendstoInDistribution_pi_int_of_boundedBelow_tendsto_zpow_Ioo`, `ProbabilityTheory.tendstoInDistribution_prod_pi_nat_of_tendsto_pgf_Ioo`, and `ProbabilityTheory.tendstoInDistribution_prod_pi_nat_int_of_boundedBelow_tendsto_pgf_Ioo` extend the criterion by shifting `k ↦ k - b` and merging coordinates via `ι₁ ⊕ ι₂`.
4. **Non-vacuity and sharpness witnesses**: concrete non-Dirac convergence on `Fin 2 → ℕ`, a slice-`1` PGF agreement counterexample on `Fin 2 → ℕ`, and an unbounded-below escape witness on `Fin 1 → ℤ`.

**Main declarations**

- `ProbabilityTheory.tendsto_real_singleton_of_tendsto_multivariate_pgf_Ioo`
- `ProbabilityTheory.tendsto_probabilityMeasure_iff_forall_tendsto_singleton_of_discrete`
- `ProbabilityTheory.tendstoInDistribution_iff_forall_tendsto_probReal_singleton_of_discrete`
- `ProbabilityTheory.tendsto_probabilityMeasure_pi_nat_of_tendsto_multivariate_pgf_Ioo`
- `ProbabilityTheory.tendsto_toProbabilityMeasure_of_tendsto_multivariatePGF_Ioo`
- `ProbabilityTheory.tendstoInDistribution_pi_nat_of_tendsto_multivariate_pgf_Ioo`
- `ProbabilityTheory.tendsto_probabilityMeasure_pi_int_of_boundedBelow_tendsto_zpow_Ioo`
- `ProbabilityTheory.tendstoInDistribution_pi_int_of_boundedBelow_tendsto_zpow_Ioo`
- `ProbabilityTheory.tendstoInDistribution_prod_pi_nat_of_tendsto_pgf_Ioo`
- `ProbabilityTheory.tendstoInDistribution_prod_pi_nat_int_of_boundedBelow_tendsto_pgf_Ioo`
- `ProbabilityTheory.exists_nonconstant_tendsto_toProbabilityMeasure_fin_two`
- `ProbabilityTheory.not_tendsto_probabilityMeasure_of_tendsto_multivariatePGF_slice_one`
- `ProbabilityTheory.not_tendsto_probabilityMeasure_dirac_neg_int`

**Literature-linked results**

- *theorem, close match* — Proves weak convergence criteria on count lattices N^iota, bounded-below integer lattices Z^iota, and discrete product spaces from interior convergence of multivariate PGFs. (13 declarations; Billingsley 1999; van der Vaart & Wellner 1996)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*


### Nonnegative Power Series Closure, Sub-Probability PGFs, and Constant-Limit Laplace Inversion

`PaperLib.Probability.GeneratingFunction.NonnegSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/NonnegSeries.lean) · 57 public theorems · 7 definitions · 975 lines

This module develops nonnegative real power series closure operations, constructs sub-probability and probability measures on `ℕ` from nonnegative power series with sub-unit radial limits, establishes Laplace-to-CDF convergence at a constant limit, and provides positive and sharpness witnesses including the Sibuya(`1/2`) law.

**Main declarations**

- `ProbabilityTheory.nonnegMulCoeff`, `ProbabilityTheory.nonnegMulCoeff_nonneg`, `ProbabilityTheory.hasSum_nonnegMul`, `ProbabilityTheory.hasSum_nonnegMul_of_nonneg`: Cauchy product coefficients and power-series multiplication.
- `ProbabilityTheory.nonnegPowCoeff`, `ProbabilityTheory.nonnegPowCoeff_nonneg`, `ProbabilityTheory.nonnegPowCoeff_eq_zero_of_lt`, `ProbabilityTheory.hasSum_nonnegPow`: iterated Cauchy powers, sub-diagonal vanishing when `a 0 = 0`, and evaluation.
- `ProbabilityTheory.nonnegSubstCoeff`, `ProbabilityTheory.nonnegSubstCoeff_nonneg`, `ProbabilityTheory.hasSum_nonnegSubst`: formal substitution via Fubini exchange.
- `ProbabilityTheory.nonnegExpCoeff`, `ProbabilityTheory.nonnegExpCoeff_nonneg`, `ProbabilityTheory.hasSum_nonnegExp`: formal exponential of a nonnegative power series.
- `ProbabilityTheory.nonnegIntegralCoeff`, `ProbabilityTheory.nonnegIntegralCoeff_nonneg`, `ProbabilityTheory.hasSum_nonnegIntegral_of_hasDerivAt`: termwise integration on `[0, R)`.
- `ProbabilityTheory.nonnegBinomialComplCoeff`, `ProbabilityTheory.nonnegBinomialComplCoeff_nonneg`, `ProbabilityTheory.hasSum_nonnegBinomialCompl`, `ProbabilityTheory.tsum_nonnegBinomialCompl_abs_lt_one`: coefficients and series for `1 - (1 - x) ^ γ`.
- `ProbabilityTheory.subProbMeasureOfWeights`, `ProbabilityTheory.hasSum_of_hasSum_Ico_one`, `ProbabilityTheory.subProbMeasureOfWeights_univ_eq_ofReal`, `ProbabilityTheory.subProbMeasureOfWeights_univ_le_one`, `ProbabilityTheory.isFiniteMeasure_subProbMeasureOfWeights`, `ProbabilityTheory.isProbabilityMeasure_subProbMeasureOfWeights`, `ProbabilityTheory.pgf_subProbMeasureOfWeights`, `ProbabilityTheory.deriv_pgf_subProbMeasureOfWeights_zero`: discrete measures on `ℕ` from nonnegative power series and `TauCeti.Probability.pgf` identification.
- `ProbabilityTheory.tendsto_measureReal_le_of_tendsto_laplace_const`: Laplace-to-CDF convergence at a constant limit `c ∈ [0, 1]`.
- Witnesses: `ProbabilityTheory.isProbabilityMeasure_sibuyaHalf`, `ProbabilityTheory.pgf_sibuyaHalf`, `ProbabilityTheory.isFiniteMeasure_subProbGeomThird`, `ProbabilityTheory.not_exists_nonneg_hasSum_one_sub`, `ProbabilityTheory.exists_nonconst_laplace_not_tendsto_measureReal`, `ProbabilityTheory.exists_laplace_const_one_not_tendsto_measureReal_zero`.

**Literature-linked results**

- *theorem, close match* — Proves radius-of-convergence preservation under nonnegative series operations, sub-probability PGF identities, and constant-limit Laplace-to-CDF convergence. (57 declarations; Billingsley 1999; Harris 1963)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Johnson, Kemp & Kotz 2005](https://doi.org/10.1002/0471715816), *Univariate Discrete Distributions*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*


### Fréchet Derivatives and Subgradient Inequalities for Multivariate Generating Functions

`PaperLib.Probability.GeneratingFunction.Subgradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GeneratingFunction/Subgradient.lean) · 17 public theorems · 2 definitions · 667 lines

This module establishes genuine interior and boundary coordinate-slice and Fréchet derivatives, partial-derivative continuity, and two-sided monotone, product-complement, and convex subgradient inequalities for `ProbabilityTheory.multivariatePGF`.

**Main declarations**

- `ProbabilityTheory.nat_mul_pow_sub_one_le_sq_inv`: uniform geometric power bound $n r^{n - 1} \le (1 - r)^{-2}$ for $0 \le r < 1$ and $n \in \mathbb{N}$.
- `ProbabilityTheory.multivariatePGFFDeriv`: continuous linear functional $v \mapsto \sum_{j \in \iota} (\partial_j G_p)(x)\, v_j$ representing the Fréchet derivative of `ProbabilityTheory.multivariatePGF` on a finite index type `ι`.
- `ProbabilityTheory.hasFDerivAt_multivariatePGF_of_abs_lt_one`, `ProbabilityTheory.differentiableOn_multivariatePGF_openCube`, `ProbabilityTheory.hasDerivAt_update_multivariatePGF_of_abs_lt_one`, `ProbabilityTheory.continuousOn_multivariatePGFPartialDeriv_openCube`: interior Fréchet and single-coordinate slice differentiability and partial-derivative continuity on $(-1, 1)^\iota$.
- `ProbabilityTheory.HasFiniteCoordFirstMoment.continuousOn_multivariatePGFPartialDeriv`, `ProbabilityTheory.HasFiniteCoordFirstMoment.hasFDerivWithinAt_multivariatePGF_unitCube`, `ProbabilityTheory.HasFiniteCoordFirstMoment.hasDerivWithinAt_update_multivariatePGF_Icc`: boundary continuity and differentiability within $[0, 1]^\iota$ under finite coordinate first moments.
- `ProbabilityTheory.sum_multivariatePGFPartialDeriv_mul_sub_le_of_le`, `ProbabilityTheory.sub_le_sum_multivariatePGFPartialDeriv_mul_sub_of_le`, `ProbabilityTheory.min_add_sum_multivariatePGFPartialDeriv_le_one_sub_multivariatePGF`, `ConvexOn.sum_multivariatePGFPartialDeriv_mul_sub_le`: two-sided monotone subgradient bounds, product-complement lower bound, and convex first-order subgradient inequality on $[0, 1]^\iota$.

**Literature-linked results**

- *theorem, close match* — Establishes interior and boundary Fréchet differentiability on the unit cube together with convex subgradient and product-complement inequalities for multivariate PGFs. (17 declarations; Harris 1963; Darroch & Ratcliff 1972)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Athreya & Ney 1972](https://doi.org/10.1007/978-3-642-65371-1), *Branching Processes*; [Harris 1963](https://doi.org/10.1007/978-3-642-51866-9), *The Theory of Branching Processes*; [Darroch & Ratcliff 1972](https://doi.org/10.1214/aoms/1177692379), *Generalized Iterative Scaling for Log-Linear Models*


