# Zeta Zero Correlation

Area `PaperLib.NumberTheory.ZetaZeroCorrelation` of DeepMind's PaperLib: 8 modules, 213 public theorems, 42 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Conjectures` | 22 | Pair-Correlation, Simple-Multiplicity, and Essential-Simplicity Conjectures |
| `DirichletMeanSquare` | 8 | Mean Square of Montgomery's Explicit-Formula Main Term |
| `FormFactor` | 14 | Montgomery's Form Factor and Pair Correlation Theorem |
| `HilbertInequality` | 6 | Montgomery–Vaughan Weighted Hilbert Inequality and Conditional Prime-Power Sums |
| `MontgomeryContour` | 26 | Montgomery's Contour Shift, Horizontal-Strip `ζ'/ζ` Bounds, and Vertical-Line Integrals |
| `MontgomeryExplicit` | 11 | Conditional `L^2([0, T])` Comparison for Montgomery's Explicit Formula |
| `RiemannVonMangoldt` | 41 | The Riemann–von Mangoldt Zero-Counting Formula and Argument Function `S(T)` |
| `ZeroCounting` | 85 | Zero-Counting Functions and Multiplicity Symmetries for the Riemann Zeta Function |

### Pair-Correlation, Simple-Multiplicity, and Essential-Simplicity Conjectures

`PaperLib.NumberTheory.ZetaZeroCorrelation.Conjectures` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaZeroCorrelation/Conjectures.lean) · 22 public theorems · 7 definitions · 358 lines

Flags: 1 formalization caveat · states conjecture(s)

This module formalizes the canonical standard Lean axioms `Prop` predicates for Montgomery's pair-correlation conjecture, the Simple Multiplicity Conjecture, and the split and combined forms of the Essential Simplicity Hypothesis for the nontrivial zeros of the Riemann zeta function without assuming the Riemann Hypothesis, following the `RiemannHypothesis` pattern (`PaperLib/CONJECTURES.md`).

**Main declarations**

- `RiemannZeta.PairCorrelation.pairCorrelationKernel`, `RiemannZeta.PairCorrelation.pairCorrelationKernel_neg`, `RiemannZeta.PairCorrelation.pairCorrelationKernel_nonneg`, `RiemannZeta.PairCorrelation.pairCorrelationKernel_le_one`, `RiemannZeta.PairCorrelation.intervalIntegrable_pairCorrelationKernel`: Montgomery's GUE pair-correlation density kernel `1 - (sin(π α) / (π α))^2`, its evenness, `[0, 1]` bounds, and interval integrability.
- `RiemannZeta.PairCorrelation.PairCorrelationConjecture`, `RiemannZeta.PairCorrelation.pairCorrelationConjecture_def`, `RiemannZeta.PairCorrelation.pairCorrelationConjecture_iff_pairCorrelationKernel`: Montgomery's pair-correlation conjecture (`PCC`) and its unfolding characterizations.
- `RiemannZeta.PairCorrelation.SimpleMultiplicityConjecture`, `RiemannZeta.PairCorrelation.simpleMultiplicityConjecture_def`, `RiemannZeta.PairCorrelation.simpleMultiplicityConjecture_iff_isEquivalent`: the Simple Multiplicity Conjecture (`SMC`) `N^*(T) = T L(T) + o(T L(T))` and its asymptotic-equivalence form.
- `RiemannZeta.PairCorrelation.EssentialSimplicityES1`, `RiemannZeta.PairCorrelation.essentialSimplicityES1_def`, `RiemannZeta.PairCorrelation.essentialSimplicityES1_iff_isEquivalent`, `RiemannZeta.PairCorrelation.EssentialSimplicityES2`, `RiemannZeta.PairCorrelation.essentialSimplicityES2_def`, `RiemannZeta.PairCorrelation.EssentialSimplicityHypothesis`, `RiemannZeta.PairCorrelation.essentialSimplicityHypothesis_def`, `RiemannZeta.PairCorrelation.EssentialSimplicityCombined`, `RiemannZeta.PairCorrelation.essentialSimplicityCombined_def`: split (`ES1`, `ES2`, `ESH`) and combined (`ES`) essential-simplicity hypotheses.
- `RiemannZeta.PairCorrelation.essentialSimplicity_iff_combined`: unconditional equivalence between `EssentialSimplicityHypothesis` and `EssentialSimplicityCombined`.
- `RiemannZeta.PairCorrelation.repulsion_of_pairCorrelationConjecture`, `RiemannZeta.PairCorrelation.essentialSimplicityHypothesis_of_pairCorrelation_and_es1`: short-range repulsion (`ES2`) from `PairCorrelationConjecture`, and `EssentialSimplicityHypothesis` from `PairCorrelationConjecture` with `EssentialSimplicityES1`.
- `RiemannZeta.PairCorrelation.simpleMultiplicityConjecture_of_essentialSimplicityES1`, `RiemannZeta.PairCorrelation.tendsto_offLineStar_div_of_essentialSimplicityES1`, `RiemannZeta.PairCorrelation.tendsto_simpleCritical_div_of_essentialSimplicityES1`, `RiemannZeta.PairCorrelation.tendsto_simple_div_of_essentialSimplicityES1`, `RiemannZeta.PairCorrelation.tendsto_critical_div_of_essentialSimplicityES1`: conditional multiplicity and critical-line consequences of `EssentialSimplicityES1`.

**Literature-linked results**

- *conjecture, exact match* — Montgomery's open pair-correlation conjecture asserting GUE sine-kernel asymptotics for normalized vertical spacings between nontrivial zeros of the Riemann zeta function. (1 declaration; Montgomery 1973; Goldston & Montgomery 1987; Gallagher & Mueller 1978)
- *conjecture, exact match* — Open Simple Multiplicity Conjecture asserting that the multiplicity-squared zero count N*(T) is asymptotic to T L(T) as T tends to infinity. (1 declaration; Montgomery 1973; Gallagher & Mueller 1978)
- *conjecture, exact match* — First component (ES1) of the open Essential Simplicity Hypothesis asserting that off-critical-line multiplicity-squared zero counts are o(T L(T)). (1 declaration; Gallagher & Mueller 1978; Montgomery 1973)
- *conjecture, exact match* — Second component (ES2) of the open Essential Simplicity Hypothesis asserting that same-height zero pair counts N^circledast(T) are asymptotic to T L(T). (1 declaration; Gallagher & Mueller 1978; Montgomery 1973)
- *conjecture, exact match* — Open Essential Simplicity Hypothesis combining ES1 and ES2 for the nontrivial zeros of the Riemann zeta function without assuming the Riemann Hypothesis. (1 declaration; Gallagher & Mueller 1978; Montgomery 1973)
- *conjecture, exact match* — Combined asymptotic form of the open Essential Simplicity Hypothesis asserting N^circledast(T) + N*_{beta != 1/2}(T) = (1 + o(1)) T L(T). (1 declaration; Gallagher & Mueller 1978; Montgomery 1973)

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Goldston & Montgomery 1987](https://doi.org/10.1007/978-1-4612-4816-3_10), *Pair Correlation of Zeros and Primes in Short Intervals*; [Gallagher & Mueller 1978](https://doi.org/10.1515/crll.1978.303-304.205), *Primes and zeros in short intervals*


### Mean Square of Montgomery's Explicit-Formula Main Term

`PaperLib.NumberTheory.ZetaZeroCorrelation.DirichletMeanSquare` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaZeroCorrelation/DirichletMeanSquare.lean) · 8 public theorems · 2 definitions · 925 lines

Flags: 1 formalization caveat

Evaluates the `L^2([0, T])` mean square of `montgomeryExplicitMain (T ^ α)` uniformly on `[0, 1 - δ]` under `RiemannHypothesis`, combining oscillatory integration by parts on the cross term, Montgomery–Vaughan's mean-value theorem for Dirichlet series, and Stieltjes integration by parts against `Ψ₂(u) = ∑_{n ≤ u} Λ(n)^2`.

**Main declarations**

- `RiemannZeta.PairCorrelation.montgomeryDirichletCoeff`, `RiemannZeta.PairCorrelation.montgomeryDirichletCoeff_def`, `RiemannZeta.PairCorrelation.montgomeryDirichletCoeff_zero`, `RiemannZeta.PairCorrelation.montgomeryDirichletCoeff_one`, `RiemannZeta.PairCorrelation.montgomeryDirichletCoeff_nonneg`, `RiemannZeta.PairCorrelation.summable_montgomeryDirichletCoeff`, `RiemannZeta.PairCorrelation.montgomeryDirichletSum_eq_tsum_montgomeryDirichletCoeff`
- `RiemannZeta.PairCorrelation.exists_abs_tsum_montgomeryDirichletCoeff_sq_sub_log_le`
- `RiemannZeta.PairCorrelation.exists_integral_norm_montgomeryExplicitMain_sq_sub_le`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Motohashi 1997](https://doi.org/10.1017/cbo9780511983399), *Spectral Theory of the Riemann Zeta-Function*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Goldston & Montgomery 1987](https://doi.org/10.1007/978-1-4612-4816-3_10), *Pair Correlation of Zeros and Primes in Short Intervals*


### Montgomery's Form Factor and Pair Correlation Theorem

`PaperLib.NumberTheory.ZetaZeroCorrelation.FormFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaZeroCorrelation/FormFactor.lean) · 14 public theorems · 1 definitions · 990 lines

Flags: 1 formalization caveat

Defines Montgomery's form factor `montgomeryFormFactor` (`F(α, T)`), proves its cosine formula, symmetries, and global `L^2(ℝ)` Lorentzian convolution identity with `montgomeryZeroSum`, establishes Montgomery's conditional uniform asymptotic on `[0, 1 - δ]` under `RiemannHypothesis`, and deduces the band-limited inverse-Fourier pair-correlation formula on `[-1 + δ, 1 - δ]`.

**Main declarations**

- `RiemannZeta.PairCorrelation.montgomeryFormFactor`, `RiemannZeta.PairCorrelation.montgomeryFormFactor_def`, `RiemannZeta.PairCorrelation.ofReal_montgomeryFormFactor`, `RiemannZeta.PairCorrelation.montgomeryFormFactor_eq_sum_cos`, `RiemannZeta.PairCorrelation.montgomeryFormFactor_neg`, `RiemannZeta.PairCorrelation.montgomeryFormFactor_of_nonpos`, `RiemannZeta.PairCorrelation.montgomeryFormFactor_one`, `RiemannZeta.PairCorrelation.continuous_montgomeryFormFactor_left`
- `RiemannZeta.PairCorrelation.integral_lorentzian_mul`, `RiemannZeta.PairCorrelation.integral_norm_montgomeryZeroSum_sq_eq`, `RiemannZeta.PairCorrelation.montgomeryFormFactor_nonneg`
- `RiemannZeta.PairCorrelation.exists_montgomery_form_factor_asymptotic`, `RiemannZeta.PairCorrelation.tendsto_montgomeryFormFactor_of_mem_Ioo`
- `RiemannZeta.PairCorrelation.tendsto_montgomery_fourier_pair_sum_real`, `RiemannZeta.PairCorrelation.tendsto_montgomery_fourier_pair_sum`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Goldston & Montgomery 1987](https://doi.org/10.1007/978-1-4612-4816-3_10), *Pair Correlation of Zeros and Primes in Short Intervals*


### Montgomery–Vaughan Weighted Hilbert Inequality and Conditional Prime-Power Sums

`PaperLib.NumberTheory.ZetaZeroCorrelation.HilbertInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaZeroCorrelation/HilbertInequality.lean) · 6 public theorems · 5 definitions · 1,440 lines

This module establishes Montgomery and Vaughan's weighted Hilbert inequality for logarithmic frequencies `λ_m = log m` with spacing weights `n ‖u_n‖^2`, deduces the uniform mean-value theorem for convergent Dirichlet series `∑' n, a_n n^{-i t}` over `[0, T]`, and proves under the Riemann Hypothesis (`RiemannHypothesis`) the quantitative error bounds for Chebyshev's prime-power counting functions `ψ(u)`, `θ(u)`, and the second-power von Mangoldt sum `∑_{1 ≤ n ≤ ⌊u⌋₊} Λ(n)^2`.

**Main declarations**

- `RiemannZeta.PairCorrelation.exists_hilbert_log_inequality`: weighted Hilbert inequality `‖∑_{m ≠ n} u_m conj(u_n) / log(m / n)‖ ≤ C₀ ∑_{n=1}^N n ‖u_n‖^2`.
- `RiemannZeta.PairCorrelation.exists_dirichlet_series_mean_value_sub_le`: mean-value bound `|(∫_{0}^{T} ‖∑' n, a_n n^{-i t}‖^2 dt) - T ∑' n, ‖a_n‖^2| ≤ 2 C₀ ∑' n, n ‖a_n‖^2`.
- `RiemannZeta.PairCorrelation.chebyshev_psi_eq_sum_Icc`: `ψ(u) = ∑ n ∈ Icc 1 ⌊u⌋₊, Λ n`.
- `RiemannZeta.PairCorrelation.exists_chebyshev_psi_sub_le_of_riemannHypothesis`: conditional `|ψ(u) - u| ≤ C u^{1/2} (log (2 u))^2` (`u ≥ 1`) under `RiemannHypothesis`.
- `RiemannZeta.PairCorrelation.exists_chebyshev_theta_sub_le_of_riemannHypothesis`: conditional `|θ(u) - u| ≤ C u^{1/2} (log (2 u))^2` (`u ≥ 1`) under `RiemannHypothesis`.
- `RiemannZeta.PairCorrelation.exists_sum_vonMangoldt_sq_sub_le_of_riemannHypothesis`: conditional `|(∑_{1 ≤ n ≤ ⌊u⌋₊} Λ(n)^2) - (u log u - u)| ≤ C u^{1/2} (log (2 u))^3` (`u ≥ 1`) under RH.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 1974](https://doi.org/10.1112/jlms/s2-8.1.73), *Hilbert's Inequality*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*


### Montgomery's Contour Shift, Horizontal-Strip `ζ'/ζ` Bounds, and Vertical-Line Integrals

`PaperLib.NumberTheory.ZetaZeroCorrelation.MontgomeryContour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaZeroCorrelation/MontgomeryContour.lean) · 26 public theorems · 3 definitions · 1,479 lines

Flags: 2 formalization caveats

This module defines Montgomery's zero sum, prime-power Dirichlet series, and rational kernel, proves horizontal-strip partial-fraction, zero-avoidance, and digamma estimates for `ζ'/ζ`, establishes the rectangular residue identity across `[-3/4, 5/4] × [-Y, Y]` under `RiemannHypothesis`, and evaluates or bounds the improper vertical-line integrals on `Re s = 5/4` and `Re s = -3/4`.

**Main declarations**

- `RiemannZeta.PairCorrelation.montgomeryZeroSum`, `RiemannZeta.PairCorrelation.montgomeryDirichletSum`, `RiemannZeta.PairCorrelation.montgomeryDirichletSum_eq_sum_add_tsum`.
- `RiemannZeta.PairCorrelation.exists_norm_logDeriv_riemannZeta_sub_sum_zetaZerosIoc_sdiff_le`, `RiemannZeta.PairCorrelation.exists_good_height_and_logDeriv_strip_bound`, `RiemannZeta.PairCorrelation.exists_norm_logDeriv_riemannZeta_add_log_div_two_pi_le`, `RiemannZeta.PairCorrelation.exists_norm_neg_logDeriv_riemannZeta_neg_half_sub_two_pi_logScale_le`
- `RiemannZeta.PairCorrelation.montgomeryKernel`, `RiemannZeta.PairCorrelation.montgomery_contour_identity`
- `RiemannZeta.PairCorrelation.integral_right_line_montgomeryIntegrand`, `RiemannZeta.PairCorrelation.integral_right_line_montgomeryIntegrand_eq_sum_add_tsum`, `RiemannZeta.PairCorrelation.integral_montgomeryKernel_neg_three_fourths`, `RiemannZeta.PairCorrelation.exists_norm_integral_left_line_montgomeryIntegrand_le`

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Goldston & Montgomery 1987](https://doi.org/10.1007/978-1-4612-4816-3_10), *Pair Correlation of Zeros and Primes in Short Intervals*


### Conditional `L^2([0, T])` Comparison for Montgomery's Explicit Formula

`PaperLib.NumberTheory.ZetaZeroCorrelation.MontgomeryExplicit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaZeroCorrelation/MontgomeryExplicit.lean) · 11 public theorems · 8 definitions · 1,463 lines

Flags: 1 formalization caveat

This module defines the arithmetic main term `montgomeryExplicitMain` (`M_x(t)`) in Montgomery's explicit formula, establishes exact primitives and interval integrability for `(Real.log t) ^ 2` and the squared explicit-formula error on `[0, T]`, bounds the exterior `L^2` tail of `montgomeryZeroSum` on `ℝ \ (0, T]` unconditionally via unit-shell zero-count estimates, and proves Montgomery's conditional `L^2([0, T])` explicit-formula comparison under `RiemannHypothesis`.

**Main declarations**

- `RiemannZeta.PairCorrelation.montgomeryExplicitMain`, `RiemannZeta.PairCorrelation.montgomeryExplicitMain_def`, `RiemannZeta.PairCorrelation.montgomeryExplicitMain_zero_left`
- `RiemannZeta.PairCorrelation.intervalIntegrable_log_sq_zero`, `RiemannZeta.PairCorrelation.integral_log_sq_zero`, `RiemannZeta.PairCorrelation.intervalIntegrable_norm_montgomeryExplicitMain_sq`, `RiemannZeta.PairCorrelation.intervalIntegrable_montgomeryExplicitError_sq`
- `RiemannZeta.PairCorrelation.integrable_norm_montgomeryZeroSum_sq`, `RiemannZeta.PairCorrelation.exists_abs_integral_norm_montgomeryZeroSum_sq_sub_intervalIntegral_le`
- `RiemannZeta.PairCorrelation.exists_montgomery_explicit_l2_bound`, `RiemannZeta.PairCorrelation.exists_montgomery_explicit_l2_div_bound`, `RiemannZeta.PairCorrelation.tendsto_sup_montgomery_explicit_l2_div`

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Goldston & Montgomery 1987](https://doi.org/10.1007/978-1-4612-4816-3_10), *Pair Correlation of Zeros and Primes in Short Intervals*


### The Riemann–von Mangoldt Zero-Counting Formula and Argument Function `S(T)`

`PaperLib.NumberTheory.ZetaZeroCorrelation.RiemannVonMangoldt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaZeroCorrelation/RiemannVonMangoldt.lean) · 41 public theorems · 4 definitions · 980 lines

Flags: 2 formalization caveats

This module defines the horizontal logarithmic-derivative integral `riemannZetaHorizontalArg`, its right-continuous limit `riemannZetaArg` (`S(T) = (1 / π) arg ζ(1 / 2 + i T)`), the smooth Stirling main term `riemannVonMangoldtMain`, and the remainder `riemannVonMangoldtError`. Without assuming the Riemann Hypothesis, it establishes the exact identity `N(T) = θ(T) / π + 1 + S(T)` for all `T ≥ 0`, the real-analytic `O(1 / T)` Stirling expansion `N(T) = (T / (2π)) log (T / (2πe)) + 7 / 8 + S(T) + R(T)` on `(0, ∞)` with explicit bound `|R(T)| ≤ (3 + 2π) / (16π T) < 5 / (π T)` for all `T > 0`, the explicit Backlund bound `|S(T)| ≤ 4 log T + 20` (`T ≥ 10`), and local boundedness, Borel measurability, and interval integrability of `S(T)` and its short-interval increments `(S(t + h) - S(t))^2`.

**Main declarations**

- `RiemannZeta.PairCorrelation.riemannZetaHorizontalArg`: horizontal logarithmic-derivative argument `-(1 / π) ∫_{1/2}^∞ Im(ζ'/ζ(σ + i t)) dσ`.
- `RiemannZeta.PairCorrelation.riemannZetaArg`: right-continuous argument function `S(T) = lim_{t → T⁺} riemannZetaHorizontalArg t`.
- `RiemannZeta.PairCorrelation.riemannVonMangoldtMain`, `RiemannZeta.PairCorrelation.riemannVonMangoldtMain_eq_sub`, `RiemannZeta.PairCorrelation.hasDerivAt_riemannVonMangoldtMain`, `RiemannZeta.PairCorrelation.analyticOnNhd_riemannVonMangoldtMain`, `RiemannZeta.PairCorrelation.continuousOn_riemannVonMangoldtMain`: smooth main term `(T / (2π)) log (T / (2πe)) + 7 / 8` and its derivative, real-analyticity, and continuity on `(0, ∞)`.
- `RiemannZeta.PairCorrelation.integral_Ioi_two_im_logDeriv_riemannZeta`, `RiemannZeta.PairCorrelation.integrableOn_Ioi_im_logDeriv_riemannZeta`, `RiemannZeta.PairCorrelation.riemannZetaHorizontalArg_eq_of_no_zeros`, `RiemannZeta.PairCorrelation.continuousAt_riemannZetaHorizontalArg`, `RiemannZeta.PairCorrelation.tendsto_riemannZetaHorizontalArg_nhdsWithin_gt`, `RiemannZeta.PairCorrelation.riemannZetaArg_eq_sub_theta`, `RiemannZeta.PairCorrelation.zeroCount_eq_theta_add_riemannZetaArg`, `RiemannZeta.PairCorrelation.riemannZetaArg_eq_horizontalArg_of_no_zeros`, `RiemannZeta.PairCorrelation.riemannZetaArg_zero`: absolute convergence, continuity away from zeros, exact evaluation of the horizontal integral, and right-continuous identity `N(T) = θ(T) / π + 1 + S(T)` for all `T ≥ 0`.
- `RiemannZeta.PairCorrelation.riemannVonMangoldtError`, `RiemannZeta.PairCorrelation.zeroCount_eq_main_add_arg_add_error`, `RiemannZeta.PairCorrelation.riemannVonMangoldtError_eq_sub`, `RiemannZeta.PairCorrelation.analyticOnNhd_riemannVonMangoldtError`, `RiemannZeta.PairCorrelation.analyticOnNhd_zeroCount_sub_main_sub_arg`, `RiemannZeta.PairCorrelation.continuousOn_riemannVonMangoldtError`, `RiemannZeta.PairCorrelation.continuousOn_zeroCount_sub_main_sub_arg`, `RiemannZeta.PairCorrelation.abs_riemannVonMangoldtError_le_sharp`, `RiemannZeta.PairCorrelation.riemannVonMangoldtError_sharp_lt_five_div`, `RiemannZeta.PairCorrelation.abs_riemannVonMangoldtError_lt`, `RiemannZeta.PairCorrelation.abs_riemannVonMangoldtError_le`, `RiemannZeta.PairCorrelation.riemannVonMangoldtError_isBigO_inv`, `RiemannZeta.PairCorrelation.zeroCount_sub_main_sub_arg_isBigO_inv`: real-analytic `O(1 / T)` Stirling remainder `R(T) = θ(T) / π + 1 - riemannVonMangoldtMain T` with `|R(T)| ≤ (3 + 2π) / (16π T) < 5 / (π T)` for all `T > 0`.
- `RiemannZeta.PairCorrelation.abs_riemannZetaArg_le`, `RiemannZeta.PairCorrelation.riemannZetaArg_isBigO_log`, `RiemannZeta.PairCorrelation.riemannZetaArg_isBigO_logScale`, `RiemannZeta.PairCorrelation.exists_abs_riemannZetaArg_le_on_Icc`, `RiemannZeta.PairCorrelation.measurable_zeroCount`, `RiemannZeta.PairCorrelation.measurable_restrict_Ici_riemannZetaArg`, `RiemannZeta.PairCorrelation.aestronglyMeasurable_riemannZetaArg_Ici`, `RiemannZeta.PairCorrelation.aestronglyMeasurable_riemannZetaArg_Icc`, `RiemannZeta.PairCorrelation.measurableOn_riemannZetaArg_Ici`, `RiemannZeta.PairCorrelation.intervalIntegrable_riemannZetaArg`, `RiemannZeta.PairCorrelation.intervalIntegrable_riemannZetaArg_shift`, `RiemannZeta.PairCorrelation.intervalIntegrable_riemannZetaArg_sub_sq`: Backlund bound `S(T) = O(log T)` and local boundedness, Borel measurability, and interval integrability of `S`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Backlund 1916](https://doi.org/10.1007/bf02422950), *Über die Nullstellen der Riemannschen Zetafunktion*; [Trudgian 2013](https://doi.org/10.1016/j.jnt.2013.07.017), *An improved upper bound for the argument of the Riemann zeta-function on the critical line II*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*


### Zero-Counting Functions and Multiplicity Symmetries for the Riemann Zeta Function

`PaperLib.NumberTheory.ZetaZeroCorrelation.ZeroCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ZetaZeroCorrelation/ZeroCounting.lean) · 85 public theorems · 12 definitions · 1,227 lines

Flags: 3 formalization caveats

This module defines the finite sets of critical-strip zeros of `riemannZeta` up to height `T`, their analytic multiplicities, the logarithmic density scale `L(T) = log T / (2 * π)`, and the unconditional zero-counting and pair-correlation counting functions used in the Gallagher–Mueller method without assuming the Riemann Hypothesis. It bridges `zeroCount` unconditionally to the completed-zeta zero count `ExplicitPrimeAbundancy.zetaZeroCount` and establishes the standard Lean axioms Riemann–von Mangoldt asymptotic `N(T) ~ T L(T)`, the uniform unit-interval bound `N(T + 1) - N(T) = O(L(T))`, and asymptotic 100% simplicity and critical-line concentration from essential simplicity.

**Main declarations**

- `RiemannZeta.PairCorrelation.zetaZerosIoc`: the finite set of zeros `ρ` of `riemannZeta` with `0 < ρ.im ≤ T`.
- `RiemannZeta.PairCorrelation.zeroMultiplicity`: analytic vanishing order of `riemannZeta` at `ρ`.
- `RiemannZeta.PairCorrelation.analyticOrderAt_riemannZeta_ne_top`: `riemannZeta` has finite vanishing order at every `s ≠ 1`.
- `RiemannZeta.PairCorrelation.zeroMultiplicity_conj`, `RiemannZeta.PairCorrelation.one_sub_conj_re_mem_Ioo`, `RiemannZeta.PairCorrelation.one_sub_conj_eq_self_iff`, `RiemannZeta.PairCorrelation.riemannZeta_one_sub_conj_eq_zero_iff`, `RiemannZeta.PairCorrelation.zeroMultiplicity_one_sub_conj_of_re_mem_Ioo`, `RiemannZeta.PairCorrelation.one_sub_conj_mem_zetaZerosIoc`, `RiemannZeta.PairCorrelation.zeroMultiplicity_one_sub_conj`, `RiemannZeta.PairCorrelation.filter_one_sub_conj_eq_self_zetaZerosIoc`: conjugation and critical-line reflection symmetries of zeros, multiplicities, and fixed-point loci.
- `RiemannZeta.PairCorrelation.zetaEntireCompletion_eq_zero_iff`, `RiemannZeta.PairCorrelation.analyticOrderNatAt_zetaEntireCompletion_eq_zeroMultiplicity`: characterization of zeros of `zetaEntireCompletion` and agreement of vanishing multiplicities on the open critical strip `0 < Re s < 1`.
- `RiemannZeta.PairCorrelation.logScale`: the logarithmic density scale `L(T) = log T / (2 * π)`.
- `RiemannZeta.PairCorrelation.zeroCount`, `RiemannZeta.PairCorrelation.zeroCountStar`, `RiemannZeta.PairCorrelation.zeroCountOffLineStar`, `RiemannZeta.PairCorrelation.zeroCountCritical`, `RiemannZeta.PairCorrelation.zeroCountSimple`, `RiemannZeta.PairCorrelation.zeroCountSimpleCritical`, `RiemannZeta.PairCorrelation.zeroCountSameHeight`, `RiemannZeta.PairCorrelation.pairCount`, `RiemannZeta.PairCorrelation.secondMomentSum`: zero-counting, pair-counting, and short-interval second-moment sums counted with multiplicity.
- `RiemannZeta.PairCorrelation.zeroCount_eq_explicitPrimeAbundancy`, `RiemannZeta.PairCorrelation.finite_support_zetaEntireCompletion_abs_im_le`, `RiemannZeta.PairCorrelation.zeroCount_eq_half_finsum_zetaEntireCompletion`: exact completed-zeta and symmetric strip representations of `zeroCount T`.
- `RiemannZeta.PairCorrelation.abs_zeroCount_sub_main_le`, `RiemannZeta.PairCorrelation.zeroCount_sub_main_isBigO_log`, `RiemannZeta.PairCorrelation.zeroCount_isEquivalent_mul_logScale`, `RiemannZeta.PairCorrelation.exists_zeroCount_unit_diff_le_logScale`, `RiemannZeta.PairCorrelation.exists_zeroCount_unit_diff_le_log`, `RiemannZeta.PairCorrelation.zeroCount_unit_diff_isBigO_logScale`, `RiemannZeta.PairCorrelation.zeroCount_unit_diff_isBigO_log`, `RiemannZeta.PairCorrelation.eventually_zeroCount_pos`: unconditional Riemann–von Mangoldt asymptotics, uniform `T ≥ 2` unit-interval bounds, and eventual strict positivity `0 < N(T)`.
- `RiemannZeta.PairCorrelation.zeroCountStar_add_offLineStar_le_sameHeight`, `RiemannZeta.PairCorrelation.two_mul_zeroCount_sub_sameHeight_le_simpleCritical`, `RiemannZeta.PairCorrelation.sameHeight_add_two_mul_pairCount_eq`, `RiemannZeta.PairCorrelation.tendsto_simpleCritical_div_of_sameHeight_equiv`, `RiemannZeta.PairCorrelation.tendsto_simple_div_of_sameHeight_equiv`, `RiemannZeta.PairCorrelation.tendsto_critical_div_of_sameHeight_equiv`: unconditional algebraic and symmetry inequalities and asymptotic 100% density of simple critical-line zeros under essential simplicity `N^⊛(T) ~ T L(T)`.

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Gallagher & Mueller 1978](https://doi.org/10.1515/crll.1978.303-304.205), *Primes and zeros in short intervals*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Backlund 1916](https://doi.org/10.1007/bf02422950), *Über die Nullstellen der Riemannschen Zetafunktion*


