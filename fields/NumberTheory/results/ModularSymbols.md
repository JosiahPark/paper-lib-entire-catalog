# Modular Symbols

Area `PaperLib.NumberTheory.ModularSymbols` of DeepMind's PaperLib: 15 modules, 1,041 public theorems, 97 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `LandauPositiveDirichlet/AbscissaAlgebra` | 95 | Abscissa Algebra for Nonnegative Dirichlet Series |
| `LandauPositiveDirichlet/DirichletExponential` | 94 | The Formal and Analytic Dirichlet Exponential |
| `LandauPositiveDirichlet/PoleCancellation` | 72 | Landau Pole-Zero Cancellation Contradictions and Edge Nonvanishing Engines |
| `LandauPositiveDirichlet/PowerSeriesRadius` | 45 | Nonnegative Power Series, Pringsheim's Theorem, and Dirichlet-Taylor Radius |
| `LandauPositiveDirichlet/PrimePowerDivergence` | 110 | Universal Newton Power-Sum Coercivity and Prime-Power Dirichlet Divergence |
| `LandauPositiveDirichlet/Summary` | 46 | Landau's Real-Singularity Theorem, Exponential Positive Dirichlet Series, and Pole Cancellation |
| `RankinEdgeNonvanishing/CuspAbscissaBridge` | 96 | Cauchy–Schwarz Abscissa Bridge, Cuspidal Analytic Continuation, and Conjugation Reflection |
| `RankinEdgeNonvanishing/EisensteinEdgeWitness` | 84 | Isobaric `GL(2)` Rankin–Selberg Convolutions and Eisenstein Edge Non-Vanishing |
| `RankinEdgeNonvanishing/LandauPoleSynthesis` | 45 | Rankin--Landau Dirichlet Convolutions, Theta Transforms, and Zero-Deligne Abscissa Pullback |
| `RankinEdgeNonvanishing/RankinConvolution` | 95 | Local Rankin–Selberg Factors, Ramanujan's Cauchy Identity, and Self-Convolution Positivity |
| `RankinEdgeNonvanishing/RankinSelbergUnfolding` | 8 | Level-One Rankin--Selberg Unfolding, Entire Continuation, and Petersson Residue |
| `RankinEdgeNonvanishing/RealEdgeAsymptotic` | 17 | Shifted `Sym¹` Continuation, `2-4-1-2` Bounds, and Level-One Theta `WeakFEPair` |
| `RankinEdgeNonvanishing/SatakePositivity` | 88 | Algebraic and Trigonometric Positivity of `GL(2)` Satake Power Sums |
| `RankinEdgeNonvanishing/Summary` | 71 | Rankin's Method and Non-Vanishing on the Edge of Convergence |
| `RankinEdgeNonvanishing/TwistedRankinLog` | 75 | Twisted Newform Nebentypus Relations and Auxiliary Rankin Log-L Nonnegativity |

### Abscissa Algebra for Nonnegative Dirichlet Series

`PaperLib.NumberTheory.ModularSymbols.LandauPositiveDirichlet.AbscissaAlgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/LandauPositiveDirichlet/AbscissaAlgebra.lean) · 95 public theorems · 2 definitions · 1,150 lines

For a general complex Dirichlet series $L(a, s) = \sum_{n \ge 1} a(n) n^{-s}$, cancellation among phases can separate the abscissa of ordinary convergence $\sigma_c(a)$ (`TauCeti.LSeries.abscissaOfConv`) from the abscissa of absolute convergence $\sigma_a(a)$ (`LSeries.abscissaOfAbsConv`), and reduces the abscissae of sums $a + b$ and Dirichlet convolutions $a \⍟ b$ strictly below $\max(\sigma_a(a), \sigma_a(b))$.

**Main declarations**

- `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_le_of_norm_le_re` and `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_mono`: monotonicity of the abscissa of absolute convergence under modulus-by-real-part majorization and under the real-axis order on nonnegative sequences.
- `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_real_smul` and `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_congr_atTop`: invariance under positive real scalar multiplication and eventual equality.
- `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfConv_eq_abscissaOfAbsConv` and `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfConv_neg_one_pow`: coincidence $\sigma_c(a) = \sigma_a(a)$ for nonnegative sequences, contrasted with the exact gap $\sigma_c((-1)^n) = 0 < 1 = \sigma_a((-1)^n)$.
- `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_add_of_nonneg` and `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_sum_of_nonneg`: exact maximum law for binary and nonempty finite sums of nonnegative Dirichlet series.
- `ModularSymbols.LandauDirichlet.Abscissa.realTwist` and `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_realTwist`: real horizontal shift $a(n) n^{-\delta}$ translating $L(a, s)$ to $L(a, s + \delta)$ with exact `EReal` shift law $\sigma_a(\tau_\delta(a)) = \sigma_a(a) - \delta$ across $\bot$, $\mathbb{R}$, and $\top$.
- `ModularSymbols.LandauDirichlet.Abscissa.powerStretch`, `ModularSymbols.LandauDirichlet.Abscissa.LSeries_powerStretch`, and `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_powerStretch_one`: power-index dilation supported on $m$-th powers realizing $L(a, m s)$ and rational abscissae $1 / m$ and $2 / 3$ (for $\zeta(3 s - 1)$).
- `ModularSymbols.LandauDirichlet.Abscissa.LSeriesSummable_convolution_iff_of_nonneg` and `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_convolution_of_nonneg`: exact maximum law $\sigma_a(a \⍟ b) = \max(\sigma_a(a), \sigma_a(b))$ for non-trivial nonnegative Dirichlet convolutions.
- `ModularSymbols.LandauDirichlet.Abscissa.one_convolution_moebius` and `ModularSymbols.LandauDirichlet.Abscissa.abscissaOfAbsConv_one_convolution_moebius_lt_max`: sharpness of nonnegativity via $1 \⍟ \mu = \delta$ ($\sigma_a = \bot < 1 = \max(1, 1)$).

**Literature-linked results**

- *theorem, exact match* — Proves coincidence σ_c(a) = σ_a(a) for nonnegative Dirichlet series, shift/stretch abscissa scaling laws, sub-max convolution bounds, and Möbius cancellation sharpness. (95 declarations; Landau 1906; Hecke 1937)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Landau 1906](https://doi.org/10.1007/bf01449495), *Über einen Satz von Tschebyschef*; [Hecke 1937](https://doi.org/10.1007/bf01594160), *Über Modulfunktionen und die Dirichletschen Reihen mit Eulerscher Produktentwicklung. I*


### The Formal and Analytic Dirichlet Exponential

`PaperLib.NumberTheory.ModularSymbols.LandauPositiveDirichlet.DirichletExponential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/LandauPositiveDirichlet/DirichletExponential.lean) · 94 public theorems · 6 definitions · 1,332 lines

Flags: 1 formalization caveat

Given an arithmetic sequence `b : ℕ → ℂ` vanishing at `0` and `1`, its iterated Dirichlet convolutions `convPow b k = b^{⍟ k}` vanish at every index `n < 2 ^ k`. Consequently, at each fixed integer `n ≥ 1`, the formal power series of the exponential in the Dirichlet convolution algebra truncates to the finite polynomial sum

**Main declarations**

- `ModularSymbols.LandauDirichlet.DirichletExp.convPow`: `k`-fold Dirichlet convolution power of `b : ℕ → ℂ`, initialized at `LSeries.delta`.
- `ModularSymbols.LandauDirichlet.DirichletExp.two_pow_le_of_convPow_ne_zero`: dyadic support bound `2 ^ k ≤ n` whenever `b 1 = 0` and `convPow b k n ≠ 0`.
- `ModularSymbols.LandauDirichlet.DirichletExp.LSeries_convPow` and `tsum_norm_term_convPow_le`: multiplicativity `L (convPow b k) s = (L b s) ^ k` and norm-series majorant `(∑' n, ‖LSeries.term b s n‖) ^ k`.
- `ModularSymbols.LandauDirichlet.DirichletExp.dirichletExp`: the formal Dirichlet exponential of `b : ℕ → ℂ`.
- `ModularSymbols.LandauDirichlet.DirichletExp.dirichletExp_add` and `convPow_dirichletExp`: formal convolution multiplicativity and convolution-power scaling law.
- `ModularSymbols.LandauDirichlet.DirichletExp.LSeries_dirichletExp`: analytic exponential identity `LSeries (dirichletExp b) s = Complex.exp (LSeries b s)` in the domain of absolute convergence of `b`.
- `ModularSymbols.LandauDirichlet.DirichletExp.abscissaOfAbsConv_dirichletExp_eq`: exact equality of abscissae of absolute convergence for nonnegative `b` with `b 0 = 0` and `b 1 = 0`.
- `ModularSymbols.LandauDirichlet.DirichletExp.logZetaCoeff` and `logDirichletCoeff`: prime-power logarithmic witnesses recovering `ArithmeticFunction.zeta` and Dirichlet characters.
- `ModularSymbols.LandauDirichlet.DirichletExp.singleTwoCoeff` and `unit_vanishing_sharp_at_delta`: dyadic-atom witness and sharpness of the hypothesis `b 1 = 0`.

**Literature-linked results**

- *theorem, close match* — Provesexp_⋆(a + b) = exp_⋆(a) ⋆ exp_⋆(b) when a(1) = b(1) = 0, nonnegativity preservation, and analytic agreement L(exp_⋆(b), s) = exp(L(b, s)) above the abscissa of absolute convergence. (94 declarations; Landau 1906; Shahidi 1981; Rankin 1939)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1976](https://doi.org/10.1007/978-3-662-28579-4), *Introduction to Analytic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Landau 1906](https://doi.org/10.1007/bf01449495), *Über einen Satz von Tschebyschef*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*


### Landau Pole-Zero Cancellation Contradictions and Edge Nonvanishing Engines

`PaperLib.NumberTheory.ModularSymbols.LandauPositiveDirichlet.PoleCancellation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/LandauPositiveDirichlet/PoleCancellation.lean) · 72 public theorems · 8 definitions · 1,440 lines

This module develops two classical mechanisms converting positivity of Dirichlet series into boundary nonvanishing theorems for $L$-functions along a vertical line $\mathrm{Re}(s) = \sigma_0$:

1. **Removable singularity cancellation on open right half-planes**:
- Residue regularization `residueExtension` clearing simple poles of known residue on open sets and half-planes, instantiated on $\zeta(s)$ and principal $L$-functions $L(s, \chi_0)$.
- Single-pole removable-singularity cancellation `clearedSimplePole` and `differentiableOn_update_mul_div_sub_halfPlane` clearing $(s - \sigma_0)^{-1}$ against a zero $H(\sigma_0) = 0$ on $\{s \in \mathbb{C} : \sigma_1 < \mathrm{Re}(s)\}$.
- Double-pole Rankin--Landau cancellation `clearedDoublePole` and `exists_differentiableOn_doublePole_cancel` clearing two simple poles simultaneously against a pair of zeros $H_1(\sigma_0) = H_2(\sigma_0) = 0$.
- Conjugate-pair vanishing `eq_zero_of_eq_conj_of_eq_zero` and holomorphic shifted Schwarz reflection `shiftedConj`, identifying $s \mapsto \overline{L(\bar{s} + it)}$ with $L(s - it, \bar{f})$.
2. **Landau pole-zero contradiction theorems**:
- Single-pole and master double-pole half-plane nonvanishing engines `ne_zero_of_singlePole_cancel` and `ne_zero_of_doublePole_cancel` (plus conjugate and shifted Schwarz specializations), combining half-plane identity-theorem continuation with `TauCeti.LSeries.abscissaOfAbsConv_le_of_differentiableOn`.
- Global entire-extension trivial-zero nonvanishing theorems `ne_zero_of_imp_entire_real_zero`, `ne_zero_of_entire_singlePole_trivial_zero`, and `ne_zero_of_entire_doublePole_trivial_zero` via `LSeries.positive_of_differentiable_of_eqOn`.
3. **Generalized asymptotic edge blowup nonvanishing criteria**:
- General weighted pole-zero dominance `ne_zero_of_pole_zero_dominance` ($p_1 + p_2 < q$) on arbitrary vertical lines $\mathrm{Re}(s) = \sigma_0$ and ordinates $t \in \mathbb{R}$, yielding `ne_zero_of_shifted_threeFourOne`, Rankin's $2$-$4$-$1$-$2$ criterion `ne_zero_of_twoFourOneTwo`, and the Rankin--Iwaniec $1$-$2$-$4$-$1$ and $1$-$2$-$4$-$2$ criteria `ne_zero_of_oneTwoFourOne` and `ne_zero_of_oneTwoFourTwo`.
4. **Unconditional classical witnesses and sharpness counterexamples**:
- The $3$-$4$-$2$ trigonometric square $(2\cos\theta + 1)^2$, the unconditional $2$-$4$-$1$-$2$ Euler-product inequality, direct proofs of $\zeta(1 + it) \ne 0$ ($t \ne 0$) and quadratic $L(1, \chi) \ne 0$ (both via Landau's 1905 half-plane double-pole contradiction at $s = 1/2$ and via the global trivial zero $\zeta(-2) = 0$), and odd-prime Legendre witnesses.
- Sharpness counterexamples proving necessity of strict exponent dominance $q > p_1 + p_2$ ($4 > 3$) and necessity of coefficient nonnegativity $0 \le a$ (via the alternating Dirichlet eta series $\eta(s) = (1 - 2^{1 - s})\zeta(s)$).

**Main declarations**

- Pole-clearing operators and Schwarz reflection (`namespace ModularSymbols.LandauDirichlet.PoleCancel`): `residueExtension`, `clearedSimplePole`, `clearedDoublePole`, `shiftedConj`, `differentiableOn_update_mul_div_sub_halfPlane`, `exists_differentiableOn_doublePole_cancel`, `differentiableOn_shiftedConj_halfPlane`, `shiftedConj_LSeries_eq`.
- Landau pole-zero contradiction engines: `ne_zero_of_singlePole_cancel`, `ne_zero_of_doublePole_cancel`, `ne_zero_of_doublePole_cancel_conj`, `ne_zero_of_doublePole_cancel_shiftedConj`, `ne_zero_of_imp_entire_real_zero`, `ne_zero_of_entire_singlePole_trivial_zero`, `ne_zero_of_entire_doublePole_trivial_zero`.
- Asymptotic edge blowup criteria: `ne_zero_of_pole_zero_dominance`, `ne_zero_of_shifted_threeFourOne`, `ne_zero_of_twoFourOneTwo`, `ne_zero_of_oneTwoFourOne`, `ne_zero_of_oneTwoFourTwo`.
- Concrete witnesses and sharpness counterexamples: `norm_LFunction_twoFourOneTwo_ge_one`, `riemannZeta_one_add_I_mul_ne_zero_via_twoFourOneTwo`, `quadratic_LFunction_one_ne_zero_via_doublePole`, `quadratic_LFunction_one_ne_zero_via_trivialZero`, `exists_nontrivial_quadratic_char_odd_prime`, `exists_nontrivial_quadratic_char_mod_three`, `sharpness_equal_pole_zero_twoFourOneTwo`, `sharpness_sign_changing_pole_cancel`.

**Literature-linked results**

- *theorem, exact match* — Proves pole-zero order dominance engines (both 3-4-1 and 2-4-1-2 variants), classical nonvanishing ζ(1 + it) ≠ 0, and sharpness counterexamples for equal pole/zero orders and signed coefficients. (72 declarations; Landau 1906; Rankin 1939; Rankin 1939; Shahidi 1981)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Landau 1906](https://doi.org/10.1007/bf01449495), *Über einen Satz von Tschebyschef*; [Rankin 1939](https://doi.org/10.1017/s0305004100021095), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. I. The zeros of the function sum tau(n)/n s on the line Re s = 13/2*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*


### Nonnegative Power Series, Pringsheim's Theorem, and Dirichlet-Taylor Radius

`PaperLib.NumberTheory.ModularSymbols.LandauPositiveDirichlet.PowerSeriesRadius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/LandauPositiveDirichlet/PowerSeriesRadius.lean) · 45 public theorems · 2 definitions · 1,245 lines

This module develops the classical analytic machinery connecting Taylor series with nonnegative coefficients, real-boundary singularities, and the abscissa of convergence of positive Dirichlet series along the real axis:

1. **Majorization and real-ray monotonicity**: for nonnegative coefficients `c : ℕ → ℝ` (`0 ≤ c n`), complex partial sums and convergent infinite power series around `x₀` are majorized in norm by their real-ray values `∑ c n ‖z - x₀‖ ^ n`, attaining their closed-disk maximum at `x₀ + r`. Disk-holomorphic functions with nonnegative iterated derivatives grow monotonically along `[x₀, x₀ + r)`, while functions with Dirichlet-type alternating derivatives `0 ≤ (-1) ^ n * iteratedDeriv n F x₀` grow monotonically leftward along `(x₀ - r, x₀]`.
2. **Pringsheim's real-singularity theorem**: we define local analytic continuation across a disk boundary point (`HasAnalyticContinuationAcross`), construct unconditional analytic continuations for entire functions and for the geometric series across non-one boundary points such as `i`, and prove that a nonnegative power series of exact finite convergence radius `r > 0` admits no analytic continuation across its positive real boundary point `x₀ + r`. The proof patches a putative continuation onto a concentric sub-disk centered at `x₀ + r / 2` of radius `r / 2 + δ'` and applies Tonelli's theorem in `ℝ≥0∞` to rearrange the binomial re-expansion.
3. **Dirichlet-Taylor Tonelli rearrangement**: for `a : ℕ → ℂ` with `0 ≤ a` (in `ComplexOrder`), real center `c > abscissaOfAbsConv a`, and real `x ≤ c`, we prove the exact `ℝ≥0∞` Tonelli identity equating the Taylor series of `LSeries a` in powers of `c - x` with the Dirichlet series at `x`, deduce the iff characterization of summability and equality of sums, and prove that when `abscissaOfAbsConv a = σ`, the Taylor series at `c` has exact real convergence barrier at `x = σ` (radius `c - σ`).
4. **Concrete witnesses and sharpness**: we instantiate the theory on the geometric series `(1 - z)⁻¹` at `z = 1`, on `LSeries 1` (`riemannZeta`) at `c = 2` with pole barrier `σ = 1`, and on the alternating geometric series `∑ (-z) ^ n = (1 + z)⁻¹`, which has radius `1` yet continues analytically across `z = 1`, demonstrating that `0 ≤ c n` is indispensable.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_sum_range_le_of_nonneg`, `norm_sum_range_real_center_le`, `summable_radial_of_summable_radius`, `summable_powerSeries_of_summable_radius`, `norm_tsum_le_tsum_norm_of_nonneg`, `norm_tsum_le_real_boundary_of_nonneg`, `apply_le_of_iteratedDeriv_nonneg_on_ball`, `monotoneOn_Ico_of_iteratedDeriv_nonneg`, `apply_le_of_iteratedDeriv_alternating_on_ball`, `antitoneOn_Ioc_of_iteratedDeriv_alternating`, `differentiableOn_powerSeries_ball`, `hasSum_choose_taylorCoeff_on_real_ray`, `iteratedDeriv_powerSeries_nonneg_on_real_ray`, `HasAnalyticContinuationAcross`, `hasAnalyticContinuationAcross_def`, `HasAnalyticContinuationAcross.congr_on_ball`, `HasAnalyticContinuationAcross.of_differentiable`, `hasAnalyticContinuationAcross_const`, `hasAnalyticContinuationAcross_exp`, `hasAnalyticContinuationAcross_polynomial`, `hasAnalyticContinuationAcross_geom_of_ne_one`, `hasAnalyticContinuationAcross_geom_I`, `exists_concentric_subdisk_patch`, `pringsheim_real_singularity`, `pringsheim_real_singularity_zero`, `hasSum_taylor_dirichlet_term`, `hasSum_taylor_dirichlet_Icc`, `ennreal_tsum_taylor_dirichlet_eq`, `summable_taylor_dirichlet_iff_lSeriesSummable`, `tsum_taylor_dirichlet_re`, `hasSum_taylor_dirichlet_re`, `hasSum_taylor_dirichlet_complex`, `tsum_taylor_dirichlet_complex`, `hasSum_taylorSeries_lSeries_on_ball`, `summable_norm_taylorSeries_lSeries_on_ball`, `not_summable_taylor_dirichlet_of_lt_abscissa`, `not_summable_taylorSeries_lSeries_of_lt_abscissa`, `not_hasAnalyticContinuationAcross_reflected_lSeries`, `lSeries_antitone_on_real_ray`, `not_hasAnalyticContinuationAcross_geom_one` …

**Literature-linked results**

- *theorem, exact match* — Proves Pringsheim's theorem locating a singularity at the positive real radius of convergence for nonnegative Taylor series and establishes Taylor rearrangement bridges for positive Dirichlet series. (45 declarations; Landau 1906)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Apostol 1990](https://doi.org/10.1007/978-1-4612-0999-7), *Modular Functions and Dirichlet Series in Number Theory*; [Landau 1906](https://doi.org/10.1007/bf01449495), *Über einen Satz von Tschebyschef*


### Universal Newton Power-Sum Coercivity and Prime-Power Dirichlet Divergence

`PaperLib.NumberTheory.ModularSymbols.LandauPositiveDirichlet.PrimePowerDivergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/LandauPositiveDirichlet/PrimePowerDivergence.lean) · 110 public theorems · 7 definitions · 1,352 lines

Establishes the universal quantitative lower bound for shifted cubic Newton power sums on `ℂ × ℂ`, proves sharpness of degree three via primitive cube roots of unity on the unit determinant-one Satake torus, and combines Euler prime-reciprocal divergence off arbitrary finite sets with unique prime-power factorization to derive prime-first-power and prime-cube divergence criteria and abscissa-of-convergence lower bounds for nonnegative Dirichlet series.

**Main declarations**

- Shifted power sums & Newton energies: `ModularSymbols.LandauDirichlet.PrimeDivergence.shiftedPowerSum`, `ModularSymbols.LandauDirichlet.PrimeDivergence.quadraticNewtonEnergy`, `ModularSymbols.LandauDirichlet.PrimeDivergence.cubicNewtonEnergy`.
- Cubic Newton identity & universal coercivity: `ModularSymbols.LandauDirichlet.PrimeDivergence.shiftedPowerSum_cubic_identity`, `ModularSymbols.LandauDirichlet.PrimeDivergence.not_shiftedPowerSum_simultaneous_zero`, `ModularSymbols.LandauDirichlet.PrimeDivergence.six_le_norm_shiftedPowerSum_cubic`, `ModularSymbols.LandauDirichlet.PrimeDivergence.three_halves_lt_norm_shiftedPowerSum_three`, `ModularSymbols.LandauDirichlet.PrimeDivergence.one_div_thirty_two_le_cubicNewtonEnergy`, `ModularSymbols.LandauDirichlet.PrimeDivergence.one_div_sixteen_le_sum_norm_shiftedPowerSum_sq`.
- Primitive cube roots & minimal degree sharpness: `ModularSymbols.LandauDirichlet.PrimeDivergence.primitiveCubeRoot`, `ModularSymbols.LandauDirichlet.PrimeDivergence.conjPrimitiveCubeRoot`, `ModularSymbols.LandauDirichlet.PrimeDivergence.mul_eq_one_and_shiftedPowerSum_one_eq_zero_iff`, `ModularSymbols.LandauDirichlet.PrimeDivergence.not_exists_pos_lower_bound_quadraticNewtonEnergy`, `ModularSymbols.LandauDirichlet.PrimeDivergence.not_exists_pos_lower_bound_unit_quadratic`.
- Cofinite prime-reciprocal divergence & disjoint prime-power fibres: `ModularSymbols.LandauDirichlet.PrimeDivergence.not_summable_prime_inv_off_finset`, `ModularSymbols.LandauDirichlet.PrimeDivergence.not_summable_prime_const_mul_inv_off_finset`, `ModularSymbols.LandauDirichlet.PrimeDivergence.summable_prime_rpow_off_finset_iff`, `ModularSymbols.LandauDirichlet.PrimeDivergence.not_summable_prime_inv_not_dvd`, `ModularSymbols.LandauDirichlet.PrimeDivergence.prime_pow_eq_prime_pow_iff`, `ModularSymbols.LandauDirichlet.PrimeDivergence.primePowerFibreMap`, `ModularSymbols.LandauDirichlet.PrimeDivergence.injective_primePowerFibreMap`, `ModularSymbols.LandauDirichlet.PrimeDivergence.tsum_prime_cubic_fibre_le`.
- Dirichlet divergence criteria & abscissa lower bounds: `ModularSymbols.LandauDirichlet.PrimeDivergence.le_abscissaOfAbsConv_of_not_LSeriesSummable`, `ModularSymbols.LandauDirichlet.PrimeDivergence.not_LSeriesSummable_one_of_prime_re_le`, `ModularSymbols.LandauDirichlet.PrimeDivergence.one_le_abscissaOfAbsConv_of_prime_re_le`, `ModularSymbols.LandauDirichlet.PrimeDivergence.not_LSeriesSummable_one_third_of_prime_cube`, `ModularSymbols.LandauDirichlet.PrimeDivergence.one_third_le_abscissaOfAbsConv_of_prime_cube`, `ModularSymbols.LandauDirichlet.PrimeDivergence.one_third_le_abscissaOfAbsConv_of_newton_energy`, `ModularSymbols.LandauDirichlet.PrimeDivergence.primeCubeIndicator`, `ModularSymbols.LandauDirichlet.PrimeDivergence.abscissaOfAbsConv_primeCubeIndicator`.

**Literature-linked results**

- *theorem, close match* — Proves universal nonnegativity and quantitative coercivity of cubic Satake Newton energies, degree-3 cube-root sharpness, and prime-reciprocal divergence away from finite bad sets. (110 declarations; Rankin 1939; Shahidi 1981; Landau 1906)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*; [Landau 1906](https://doi.org/10.1007/bf01449495), *Über einen Satz von Tschebyschef*


### Landau's Real-Singularity Theorem, Exponential Positive Dirichlet Series, and Pole Cancellation

`PaperLib.NumberTheory.ModularSymbols.LandauPositiveDirichlet.Summary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/LandauPositiveDirichlet/Summary.lean) · 46 public theorems · 3 definitions · 1,482 lines

This headline module unifies the five pillars of Landau's real-axis singularity theory and Rankin--Landau boundary non-vanishing for positive and exponential Dirichlet series:

1. **Master Landau Real-Singularity & Taylor-Radius Synthesis** (`PowerSeriesRadius` + `AbscissaAlgebra` + `TauCeti.NumberTheory.LSeries.Landau`).
2. **Exponential Log-Dirichlet Landau Singularity & Cubic-Newton Abscissa Bounds** (`DirichletExponential` + `AbscissaAlgebra` + `PrimePowerDivergence`).
3. **Master Exponential Newton--Landau Double-Pole & `2-4-1-2` / `1-2-4-1` Edge Engines** (`DirichletExponential` + `PrimePowerDivergence` + `PoleCancellation`).
4. **Concrete Classical Instantiations (`L(1 + it, χ) ≠ 0`, `ζ(1 + it) ≠ 0`, `s = 1 / m`, `s = 1 / 3`) & Sharpness Contrasts (`dirichletExp logZetaCoeff` vs `altZetaCoeffs`)**.

**Main declarations**

- `ModularSymbols.LandauDirichlet.dirichletTaylorCoeff` and `ModularSymbols.LandauDirichlet.reflectedDirichletTaylor`: real Dirichlet--Taylor coefficients and reflected power series around real centers.
- `ModularSymbols.LandauDirichlet.master_landau_of_abscissaOfConv`, `ModularSymbols.LandauDirichlet.abscissaOfConv_dirichletExp_eq`, `ModularSymbols.LandauDirichlet.exp_newton_energy_abscissa`, and `ModularSymbols.LandauDirichlet.dirichlet_LFunction_one_add_I_mul_ne_zero`: master Landau singularity, exponential abscissa preservation, Newton coercivity, and classical edge witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Landau's real-singularity theorem for nonnegative Dirichlet series, exponential abscissa pullback, and unconditional nonvanishing L(1 + it, χ) ≠ 0 and L(1, χ_quad) ≠ 0. (46 declarations; Landau 1906; Rankin 1939; Rankin 1939)

**Sources**: [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Landau 1906](https://doi.org/10.1007/bf01449495), *Über einen Satz von Tschebyschef*; [Rankin 1939](https://doi.org/10.1017/s0305004100021095), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. I. The zeros of the function sum tau(n)/n s on the line Re s = 13/2*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*


### Cauchy–Schwarz Abscissa Bridge, Cuspidal Analytic Continuation, and Conjugation Reflection

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.CuspAbscissaBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/CuspAbscissaBridge.lean) · 96 public theorems · 5 definitions · 1,311 lines

Flags: 1 formalization caveat

This module develops the analytic bridge connecting the second-moment Dirichlet series of unitarily normalized newform coefficients $\lambda_f(n) = a_n(f) n^{-(k-1)/2}$ to the first-moment Dirichlet series $\sum_{n \ge 1} \lambda_f(n) n^{-s}$, the arithmetic $q$-expansion $L$-series $\sum_{n \ge 1} a_n(f) n^{-s}$, and the entire completed-quotient $L$-function `ModularForm.L` down to the edge $\mathrm{Re}(s) > (k + 1) / 2$, together with the unconditional global Schwarz reflection law $L(\overline{s}, \overline{f}) = \overline{L(s, f)}$ across all of $\mathbb{C}$:

1. **Cauchy–Schwarz / AM–GM Second-Moment Abscissa Reduction**: for any arithmetic sequence `a : ℕ → ℂ`, elementary quadratic comparison against the Riemann zeta series proves the general abscissa interpolation $\sigma_a(a) \le (\sigma_0 + 1) / 2$ whenever $\sigma_a(\lVert a\rVert^2) \le \sigma_0$. At the Rankin–Selberg fixed point $\sigma_0 = 1$, convergence of $\sum_{n \ge 1} \lVert a(n)\rVert^2 n^{-(1 + 2\varepsilon)}$ for all $\varepsilon > 0$ forces absolute convergence of $\sum_{n \ge 1} a(n) n^{-s}$ on all of $\mathrm{Re}(s) > 1$. The inverse square-root witness $a(n) = n^{-1/2}$ ($n \ge 1$) shows that the interpolated bound $(\sigma_0 + 1) / 2$ is sharp and $\sigma_a(a) \le \sigma_0$ fails for $\sigma_0 < 1$.
2. **Unitary Shift Dictionary and Hecke's Initial Abscissa Bound**: scaling by the cuspidal weight shift $(k - 1) / 2$ identifies `LSeriesSummable` and `LSeries` of `f.symmPowerCoeff 1` at `s` with those of `(qExpansion 1 f.toCuspForm).coeff` at `s + (k - 1) / 2`. Combining this dictionary with Hecke's cusp-decay estimate `CuspFormClass.qExpansion_isBigO` ($a_n(f) = O(n^{k/2})$) yields $\lambda_f(n) = O(n^{1/2})$, $\lVert\lambda_f(n)\rVert^2 = O(n)$, and unconditional absolute convergence of $\sum_{n \ge 1} \lVert\lambda_f(n)\rVert^2 n^{-s}$ on $\mathrm{Re}(s) > 2$.
3. **Analytic Continuation of `ModularForm.L` Agreement Down to $\mathrm{Re}(s) > (k + 1) / 2$**: by identity of analytic functions on the convex half-plane $\{s \in \mathbb{C} \mid \sigma_0 < \mathrm{Re}(s)\}$, any upper bound $\sigma_a(a_f) \le \sigma_0$ extends the Dirichlet-series identity `ModularForm.L hk f.toCuspForm s = LSeries a_f s` and Euler-product nonvanishing from Hecke's half-plane $\mathrm{Re}(s) > k / 2 + 1$ down to $\mathrm{Re}(s) > \sigma_0$, and in particular to $\mathrm{Re}(s) > (k + 1) / 2$.
4. **Global Schwarz-Reflection Conjugation Law and Concrete Ramanujan $\Delta$ Instantiation**: for every newform $f$ of weight $k > 0$ and every $s \in \mathbb{C}$, `ModularForm.L hk f.conj.toCuspForm (starRingEnd ℂ s) = starRingEnd ℂ (ModularForm.L hk f.toCuspForm s)`, yielding vertical-line conjugate-zero symmetry and real-axis reality when `f.χ = 1`, alongside the trivial zero witness at $s = 0$ and concrete instantiations on Ramanujan's weight-$12$ level-$1$ discriminant newform $\Delta$.

**Main declarations**

- `ModularSymbols.RankinEdge.CuspBridge.normSqSeq`, `ModularSymbols.RankinEdge.CuspBridge.two_mul_norm_term_le_norm_term_normSqSeq_add_one`, `ModularSymbols.RankinEdge.CuspBridge.LSeriesSummable_of_normSqSeq`, `ModularSymbols.RankinEdge.CuspBridge.LSeriesSummable_of_forall_pos_norm_sq`, `ModularSymbols.RankinEdge.CuspBridge.abscissaOfAbsConv_le_one_of_forall_pos_norm_sq`, `ModularSymbols.RankinEdge.CuspBridge.abscissaOfAbsConv_le_add_one_div_two_of_norm_sq`, `ModularSymbols.RankinEdge.CuspBridge.abscissaOfAbsConv_le_one_of_norm_sq_le_one`, `ModularSymbols.RankinEdge.CuspBridge.invSqrtSeq`, `ModularSymbols.RankinEdge.CuspBridge.abscissaOfAbsConv_normSqSeq_invSqrtSeq_le_zero`, `ModularSymbols.RankinEdge.CuspBridge.not_LSeriesSummable_invSqrtSeq_half`.
- `ModularSymbols.RankinEdge.CuspBridge.cuspShift`, `ModularSymbols.RankinEdge.CuspBridge.LSeriesSummable_symmPowerCoeff_one_iff_qExpansion`, `ModularSymbols.RankinEdge.CuspBridge.LSeries_symmPowerCoeff_one_eq_qExpansion`, `ModularSymbols.RankinEdge.CuspBridge.abscissaOfAbsConv_qExpansion_le_iff`, `ModularSymbols.RankinEdge.CuspBridge.symmPowerCoeff_one_isBigO_rpow_half`, `ModularSymbols.RankinEdge.CuspBridge.norm_sq_symmPowerCoeff_one_isBigO_rpow_one`, `ModularSymbols.RankinEdge.CuspBridge.abscissaOfAbsConv_norm_sq_symmPowerCoeff_one_le_two`, `ModularSymbols.RankinEdge.CuspBridge.LSeriesSummable_norm_sq_symmPowerCoeff_one_of_two_lt_re`.
- `ModularSymbols.RankinEdge.CuspBridge.L_eq_LSeries_qExpansion_of_abscissaOfAbsConv_le`, `ModularSymbols.RankinEdge.CuspBridge.L_ne_zero_of_abscissaOfAbsConv_le`, `ModularSymbols.RankinEdge.CuspBridge.L_eq_LSeries_qExpansion_of_symmPowerCoeff_one_le_one`, `ModularSymbols.RankinEdge.CuspBridge.L_ne_zero_of_symmPowerCoeff_one_le_one`, `ModularSymbols.RankinEdge.CuspBridge.LSeries_symmPowerCoeff_one_eq_L_shift_of_le_one`, `ModularSymbols.RankinEdge.CuspBridge.L_ne_zero_of_norm_sq_abscissa_le_one`, `ModularSymbols.RankinEdge.CuspBridge.L_ne_zero_of_deligne`, `ModularSymbols.RankinEdge.CuspBridge.L_eq_LSeries_qExpansion_of_half_add_lt_re`, `ModularSymbols.RankinEdge.CuspBridge.L_ne_zero_of_half_add_lt_re`.
- `ModularSymbols.RankinEdge.CuspBridge.schwarzReflect`, `ModularSymbols.RankinEdge.CuspBridge.differentiable_schwarzReflect`, `ModularSymbols.RankinEdge.CuspBridge.L_conj_starRingEnd`, `ModularSymbols.RankinEdge.CuspBridge.L_add_I_mul_eq_zero_iff_conj`, `ModularSymbols.RankinEdge.CuspBridge.im_L_ofReal_eq_zero_of_χ_eq_one`, `ModularSymbols.RankinEdge.CuspBridge.analyticRank_conj`, `ModularSymbols.RankinEdge.CuspBridge.L_zero_eq_zero`, `ModularSymbols.RankinEdge.CuspBridge.not_forall_L_ne_zero`, `ModularSymbols.RankinEdge.CuspBridge.discriminantNewform`.

**Literature-linked results**

- *theorem, exact match* — Proves the Cauchy-Schwarz abscissa bridge reducing absolute convergence of L(s, f) on Re(s) > 1 to L(s, f × f̄) without Deligne's bound, together with entire continuation and Δ witnesses. (96 declarations; Rankin 1939; Rankin 1939; Hecke 1937)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Rankin 1939](https://doi.org/10.1017/s0305004100021095), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. I. The zeros of the function sum tau(n)/n s on the line Re s = 13/2*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Hecke 1937](https://doi.org/10.1007/bf01594160), *Über Modulfunktionen und die Dirichletschen Reihen mit Eulerscher Produktentwicklung. I*


### Isobaric `GL(2)` Rankin–Selberg Convolutions and Eisenstein Edge Non-Vanishing

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.EisensteinEdgeWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/EisensteinEdgeWitness.lean) · 84 public theorems · 14 definitions · 1,387 lines

This module develops unconditional modular-form and isobaric `GL(2)` realizations of the Rankin–Selberg convolution, pole continuation across `s = 1`, Landau pole cancellation, and vertical-edge non-vanishing, following Hecke (1937), Rankin (1939), Iwaniec (1997, Chapters 5 and 13), and Diamond–Shurman (2005, Chapters 4–5):

1. **Isobaric `GL(2)` (`χ₁ ⊞ χ₂`) Rankin–Selberg convolution and positivity**: For `χ₁, χ₂ : DirichletCharacter ℂ M`, we define `isobaricSatakeSum`, `isobaricDirichletCoeff`, `isobaricRankinCoeff`, `isobaricRankinLogEuler`, and `isobaricRankinLogCoeff`, proving exact `LSeries` factorization on `1 < s.re`, the Satake norm-square formula, the Newton–Girard prime-power recurrence, nonnegativity in `ComplexOrder`, and the Euler-logarithm identity.
2. **Meromorphic continuation, exact pole order at `s = 1`, and Rankin–Landau non-vanishing**: We define `isobaricRankinLFunction`, `completedPoleTwoRankin`, and `completedPoleFourRankin`, proving entire continuation and nonzero leading Laurent coefficient of `(s - 1) ^ 2 * R(s)` for `χ₁ ≠ χ₂` and of `(s - 1) ^ 4 * R(s)` for `χ₁ = χ₂`, and recovering `L(χ, 1 + I * t) ≠ 0`.
3. **Unconditional edge non-vanishing and boundary sharpness for character Eisenstein series**: For weight `k ≥ 3` and nontrivial characters `ψ` mod `u` and primitive `φ` mod `v` of matching parity, `ModularForm.L` of `normalizedCharEisensteinSeriesMF` is entire on `ℂ`, non-vanishing on `k ≤ s.re` (including `s.re = k`), and vanishes at a concrete integer in `s.re ≤ k - 1`.
4. **Concrete mod-`4` and mod-`5` witnesses**: We construct `chiModFour`, `chiModFiveQuad`, and `chiModFiveQuartic`, inhabiting every theorem.

**Public declarations** (extracted from source; the module docstring lists none)

`isobaricSatakeSum`, `isobaricSatakeSum_zero`, `isobaricSatakeSum_one`, `isobaricSatakeSum_comm`, `isobaricDirichletCoeff`, `isobaricDirichletCoeff_zero`, `isobaricDirichletCoeff_one`, `isobaricDirichletCoeff_prime`, `LSeriesSummable_isobaricDirichletCoeff`, `LSeries_isobaricDirichletCoeff`, `isobaricRankinCoeff`, `isobaricRankinCoeff_zero`, `isobaricRankinCoeff_one`, `isobaricRankinCoeff_one_pos`, `LSeriesSummable_isobaricRankinCoeff`, `abscissaOfAbsConv_isobaricRankinCoeff_le`, `LSeries_isobaricRankinCoeff`, `four_factor_satake_power_sum_eq_norm_sq`, `isobaricRankinLogEuler`, `isobaricRankinLogEuler_zero`, `isobaricRankinLogEuler_eq_norm_sq_div`, `isobaricRankinLogEuler_nonneg`, `isobaricRankinLogCoeff`, `isobaricRankinLogCoeff_zero`, `isobaricRankinLogCoeff_one`, `isobaricRankinLogCoeff_prime_pow`, `isobaricRankinLogCoeff_nonneg`, `LSeriesSummable_isobaricRankinLogCoeff`, `exp_LSeries_isobaricRankinLogCoeff`, `mul_isobaricRankinCoeff_prime_pow_succ`, `isobaricRankinCoeff_nonneg`, `isobaricRankinLFunction`, `isobaricRankinLFunction_eq_LSeries`, `differentiableAt_isobaricRankinLFunction_of_ne_one`, `completedPoleTwoRankin`, `completedPoleTwoRankin_eq_of_ne_one`, `completedPoleTwoRankin_apply_one`, `differentiable_completedPoleTwoRankin`, `tendsto_sub_one_sq_mul_isobaricRankinLFunction`, `completedPoleFourRankin` …

**Literature-linked results**

- *theorem, exact match* — Proves explicit four-factor Dirichlet L-product decomposition of isobaric Rankin-Selberg convolutions, simple/double pole structure at s = 1, and edge nonvanishing witnesses modulo 4 and 5. (84 declarations; Hecke 1937; Rankin 1939; Jacquet, Piatetski-Shapiro & Shalika 1981; Shahidi 1981)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Hecke 1937](https://doi.org/10.1007/bf01594160), *Über Modulfunktionen und die Dirichletschen Reihen mit Eulerscher Produktentwicklung. I*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Jacquet, Piatetski-Shapiro & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*


### Rankin--Landau Dirichlet Convolutions, Theta Transforms, and Zero-Deligne Abscissa Pullback

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.LandauPoleSynthesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/LandauPoleSynthesis.lean) · 45 public theorems · 5 definitions · 1,425 lines

Flags: 1 formalization caveat

This synthesis leaf establishes four foundational algebraic, geometric, and Pringsheim--Landau bridges for holomorphic modular newforms (Hecke 1937, Rankin 1939, Selberg 1940, and Iwaniec 1997, Ch. 5 & 13):

1. **Formal Prime-Power Log-to-Euler Identity (`dirichletExp_eq_of_primePow_recurrence`)**: Any normalized coprime-multiplicative sequence `c : ℕ → ℂ` satisfying the prime-power Newton--Girard recurrence driven by a prime-power-supported sequence `b` equals `DirichletExp.dirichletExp b` identically across all of `ℕ`.
2. **Global Cauchy--Ramanujan Convolution & Zero-Deligne Abscissa Pullback**: Factoring `Convolution.rankinSelfCoeff f` as the Dirichlet convolution of `rankinCharSqStretch f` and `normSqSeq (f.symmPowerCoeff 1)` proves Hecke's unconditional bound `σ_a(R_f) ≤ 2` and Ramanujan's global identity `L(R_f, s) = L(2s, χ₀) * L(normSqSeq, s)`. When `(w - 1) * L(R_f, w)` extends holomorphically past `w = 1`, Landau's theorem unconditionally pulls back `σ_a(R_f) ≤ 1`, `σ_a(‖λ_f‖^2) ≤ 1`, and `σ_a(λ_f) ≤ 1`.
3. **Local Cauchy Newton--Girard Algebra & Exact Dirichlet Exponentials**: Unconditional identities `dirichletExp (rankinSelfLogCoeff f) = rankinSelfCoeff f` and `dirichletExp (symmOneLogCoeff f) = f.symmPowerCoeff 1`.
4. **Level-One Petersson Definiteness & 2D Lattice-Theta Inversion**: Integrating `|f(τ)|² y^k θ(t, τ)` over `ModularGroup.fd` for `f ∈ S_k(Γ_1(1))` establishes strict Petersson self-pairing positivity (`0 < levelOnePeterssonSelf f ↔ f ≠ 0`), continuity of `levelOneThetaIntegral f` on `Ioi 0`, modular inversion `Φ_f(1 / t) = t • Φ_f(t)` (`levelOneThetaIntegral_inv`), and supporting cusp-decay and sub-exponential comparison bounds (`exists_petersson_self_exp_decay_levelOne`, `exp_neg_mul_sqrt_isBigO_rpow`).

**Public declarations** (extracted from source; the module docstring lists none)

`dirichletExp_eq_of_primePow_recurrence`, `rankinCharSqStretch`, `rankinCharSqStretch_def`, `rankinCharSqStretch_zero`, `rankinCharSqStretch_one`, `rankinCharSqStretch_nonneg`, `rankinCharSqStretch_sq`, `abscissaOfAbsConv_rankinCharSqStretch_le_half`, `LSeries_rankinCharSqStretch_eq`, `isMultiplicative_toArithmeticFunction`, `rankinSelfCoeff_eq_convolution`, `abscissaOfAbsConv_rankinSelfCoeff_le_two`, `abscissaOfAbsConv_rankinSelfCoeff_ne_top`, `LSeriesSummable_rankinSelfCoeff_of_two_lt_re`, `LSeries_rankinSelfCoeff_eq_mul_normSqSeq`, `abscissaOfAbsConv_rankinSelfCoeff_le_one_of_continuation`, `eq_sub_one_mul_LSeries_rankinSelfCoeff_of_one_lt_re`, `abscissaOfAbsConv_normSq_le_one_of_rankinSelfCoeff_le_one`, `abscissaOfAbsConv_symmPowerCoeff_le_one_of_rankinSelfCoeff_le_one`, `localCauchyConv`, `localCauchyConv_def`, `localCauchyConv_comm`, `newtonGirard_pow`, `newtonGirard_localCauchyConv`, `natCast_mul_cpow`, `natCast_pow_cpow_eq`, `isMultiplicative_shiftedSymmOne`, `convolution_prime_pow`, `shiftedSymmOne_prime_pow_eq_cauchy`, `rankinSelfCoeff_prime_pow_eq_four_cauchy`, `dirichletExp_rankinSelfLogCoeff`, `dirichletExp_symmOneLogCoeff`, `one_half_le_im_of_mem_fd`, `jacobiTheta₃_le_mul_one_add_sqrt_inv`, `latticeTheta_sub_one_le_two_psi`, `exists_petersson_self_exp_decay_levelOne`, `levelOnePeterssonSelf`, `levelOnePeterssonSelf_def`, `ofReal_levelOnePeterssonSelf`, `levelOnePeterssonSelf_nonneg` …

**Literature-linked results**

- *theorem, close match* — Proves formal log-to-Euler prime-power identities, Newton-Girard local Rankin recurrences, θ(-1/iy) Mellin functional symmetry, and Deligne-free abscissa pullback σ_a ≤ 1. (45 declarations; Rankin 1939; Hecke 1937; Landau 1906)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Hecke 1937](https://doi.org/10.1007/bf01594160), *Über Modulfunktionen und die Dirichletschen Reihen mit Eulerscher Produktentwicklung. I*; [Landau 1906](https://doi.org/10.1007/bf01449495), *Über einen Satz von Tschebyschef*


### Local Rankin–Selberg Factors, Ramanujan's Cauchy Identity, and Self-Convolution Positivity

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.RankinConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/RankinConvolution.lean) · 95 public theorems · 8 definitions · 1,404 lines

This module develops the concrete multiset-symmetric local Rankin–Selberg theory, Ramanujan's formal and complex-analytic Cauchy identities, and unconditional logarithmic and multiplicative positivity for the self-convolution $L(s, f \times f_\rho)$ of any normalized holomorphic newform `f : HeckeRing.GL2.Newform N k` (Rankin 1939, Selberg 1940, and Iwaniec 1997, §§13.1–13.3):

1. **Multiset-symmetric local Rankin–Selberg factors & power sums**: `rankinLocalPoly`, `rankinLocalInvSeries`, `rankinLocalPowerSum`, and `localSym1Coeff`, with symmetry in the two Satake multisets, degree-four pair formulas on `{α₁, β₁}` and `{α₂, β₂}`, power-sum multiplicativity, and self-conjugate nonnegativity.
2. **Ramanujan's formal & analytic Cauchy identities**: the exact `PowerSeries ℂ` identity `((1 - C α₁ * C α₂ * X) * (1 - C α₁ * C β₂ * X) * (1 - C β₁ * C α₂ * X) * (1 - C β₁ * C β₂ * X)) * PowerSeries.mk (fun r ↦ A r * B r) = 1 - C (α₁ * β₁ * α₂ * β₂) * X ^ 2`, explicit prime-power expansion of `rankinLocalInvSeries`, and complex `tsum` evaluation whenever the four pairwise linear products have norm `< 1`.
3. **Unconditional newform self-convolution positivity (without Deligne bounds)**: conjugation of unitary Satake multisets, global definitions `rankinSelfLocalFactor`, `rankinSelfCoeff`, and `rankinSelfLogCoeff`, unconditional logarithmic nonnegativity `0 ≤ rankinSelfLogCoeff f n`, von Mangoldt derivative identity, Ramanujan's prime-power decomposition at good and bad primes, and global multiplicative nonnegativity `0 ≤ rankinSelfCoeff f n` with `‖f.symmPowerCoeff 1 n‖ ^ 2 ≤ (rankinSelfCoeff f n).re`.
4. **Concrete instantiation on Ramanujan's weight-12 discriminant**: bundling `discriminantNewform : HeckeRing.GL2.Newform 1 12` and computing exact rational values at `n = 1, 2, 3, 4, 6`, including strict Cauchy dominance and positive logarithmic weight at `4`.

**Main declarations**

- `ModularSymbols.RankinEdge.Convolution.rankinLocalPoly`, `ModularSymbols.RankinEdge.Convolution.rankinLocalInvSeries`, `ModularSymbols.RankinEdge.Convolution.rankinLocalPowerSum`, `ModularSymbols.RankinEdge.Convolution.localSym1Coeff`, `ModularSymbols.RankinEdge.Convolution.rankinLocalPoly_pair`, `ModularSymbols.RankinEdge.Convolution.rankinLocalPowerSum_eq_mul_sum`, `ModularSymbols.RankinEdge.Convolution.rankinLocalPowerSum_self_conj_nonneg`.
- `ModularSymbols.RankinEdge.Convolution.ramanujan_cauchy_powerSeries`, `ModularSymbols.RankinEdge.Convolution.one_sub_X_sq_mul_rankinLocalInvSeries_pair`, `ModularSymbols.RankinEdge.Convolution.coeff_rankinLocalInvSeries_pair_eq_sum`, `ModularSymbols.RankinEdge.Convolution.ramanujan_cauchy_tsum_eval`.
- `ModularSymbols.RankinEdge.Convolution.unitarySatakeParameters_conj`, `ModularSymbols.RankinEdge.Convolution.rankinSelfLocalFactor`, `ModularSymbols.RankinEdge.Convolution.rankinSelfCoeff`, `ModularSymbols.RankinEdge.Convolution.rankinSelfLogCoeff`, `ModularSymbols.RankinEdge.Convolution.rankinSelfLogCoeff_nonneg`, `ModularSymbols.RankinEdge.Convolution.rankinSelfCoeff_nonneg`, `ModularSymbols.RankinEdge.Convolution.norm_symmPowerCoeff_sq_le_re_rankinSelfCoeff`.
- `ModularSymbols.RankinEdge.Convolution.discriminantNewform`, `ModularSymbols.RankinEdge.Convolution.rankinSelfCoeff_discriminantNewform_two`, `ModularSymbols.RankinEdge.Convolution.rankinSelfCoeff_discriminantNewform_four`, `ModularSymbols.RankinEdge.Convolution.re_rankinSelfLogCoeff_discriminantNewform_two_pos`.

**Literature-linked results**

- *theorem, exact match* — Proves Ramanujan's rational Cauchy identity for ∑ a(p^r) b(p^r) X^r, unconditional nonnegativity of self-convolution log-L and Dirichlet coefficients, and explicit Ramanujan Δ evaluations. (95 declarations; Rankin 1939; Jacquet, Piatetski-Shapiro & Shalika 1981; Shahidi 1981)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Jacquet, Piatetski-Shapiro & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*


### Level-One Rankin--Selberg Unfolding, Entire Continuation, and Petersson Residue

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.RankinSelbergUnfolding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/RankinSelbergUnfolding.lean) · 8 public theorems · 9 definitions · 1,280 lines

This leaf carries out the geometric upper-half-plane Rankin--Selberg unfolding and constructs the entire pole-cleared continuation of `L(s, g × g̅)` for level-`1` cuspidal newforms `g : Newform 1 (k : ℤ)` (`1 ≤ k`), proving strict positivity of the Petersson residue at `s = 1`, exactness of the abscissa of absolute convergence `σ_a(R_g) = 1`, and the real-axis `O((σ - 1)⁻¹)` bound as `σ → 1⁺` (Rankin 1939, Selberg 1940, Shimura 1975, and Iwaniec 1997, Ch. 13):

1. **Parabolic Coset-Ray Decomposition (`cosetRayEquiv1`)**: Bijects nonzero integer lattice pairs `{p : ℤ × ℤ // p ≠ 0}` with `Bool × {c : ℕ // 0 < c} × (PSL(2, ℤ) ⧸ H_∞)` via Bézout row lifts in `SL(2, ℤ)`, expressing `(1 / 2) * (θ(t, w) - 1)` as a double `tsum` over positive radial scales and parabolic cosets, and proves that the open unit strip `{0 < Re(w) < 1}` is a fundamental domain for `H_∞`.
2. **Horizontal Parseval and Vertical Gamma Strip Integration (`strip_lintegral_normSq_im_rpow`)**: Integrates `|g(z)|² y^{σ + k}` over `{0 < Re(z) < 1}` against hyperbolic measure `dx dy / y²` by combining horizontal Fourier-Parseval orthogonality with mode-by-mode vertical Mellin Gamma integration.
3. **Entire Regularized Continuation, Positive Petersson Residue, and Exact Abscissa `σ_a = 1`**: Constructs `entireLevelOneRankinReg f` (`Differentiable ℂ`) from `levelOneThetaWeakFEPair f`, evaluates `entireLevelOneRankinReg f 1 = (π (4π)^k / (2 Γ(k))) * levelOnePeterssonSelf f` with strictly positive real part whenever `f ≠ 0`, proves `entireLevelOneRankinReg g.toCuspForm s = (s - 1) * LSeries (rankinSelfCoeff g) s` across `{1 < Re(s)}`, deduces `abscissaOfAbsConv (rankinSelfCoeff g) = 1`, and establishes `LSeries (rankinSelfCoeff g) σ = O((σ - 1)⁻¹)` on `𝓝[>] 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`entireLevelOneRankinReg`, `entireLevelOneRankinReg_def`, `differentiable_entireLevelOneRankinReg`, `entireLevelOneRankinReg_one`, `re_entireLevelOneRankinReg_one_pos`, `entireLevelOneRankinReg_eq_sub_one_mul_LSeries`, `toCuspForm_ne_zero`, `abscissaOfAbsConv_rankinSelfCoeff_eq_one`, `isBigO_LSeries_rankinSelfCoeff_nhdsWithin_one`

**Literature-linked results**

- *theorem, exact match* — Proves entire differentiability of (s - 1) L(s, g × ḡ), strict positivity of the Petersson residue at s = 1, and exact abscissa of absolute convergence σ_a = 1. (8 declarations; Rankin 1939; Hoffstein & Lockhart 1994; Shahidi 1981)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Hoffstein & Lockhart 1994](https://doi.org/10.2307/2118543), *Coefficients of Maass Forms and the Siegel Zero*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*


### Shifted `Sym¹` Continuation, `2-4-1-2` Bounds, and Level-One Theta `WeakFEPair`

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.RealEdgeAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/RealEdgeAsymptotic.lean) · 17 public theorems · 3 definitions · 1,031 lines

This leaf establishes three analytic bridges supporting the headline Rankin edge non-vanishing synthesis (Rankin 1939, Selberg 1940, and Iwaniec 1997, Chapters 5 and 13):

1. **Shifted `Sym¹` `LSeries` Continuation (`LSeriesSummable_and_eq_shiftedSymmOne`)**: Whenever `abscissaOfAbsConv (g.symmPowerCoeff 1) ≤ 1`, the vertically shifted sequence `n ↦ g.symmPowerCoeff 1 n * n^{-iu}` converges absolutely on `{1 < w.re}` and equals `ModularForm.L hk g.toCuspForm (w + iu + (k - 1) / 2)`.
2. **Deligne-Regime `2-4-1-2` Real-Axis Norm Lower Bound (`one_le_norm_scaled_twoFourOneTwo`)**: Under `HasDeligneGoodPrimeBound`, comparing `LSeries (auxTwoFourOneTwoLogCoeff f t) σ ≥ 0` termwise against the global logarithmic sum of `ζ(σ)^2 * L(σ + it + (k - 1)/2, f)^4 * R_f(σ) * L(σ + 2it, χ_f)^2` bounds all ramified prime powers uniformly by the summable `σ, t`-independent geometric tail `badPrimeTailWeight N`, yielding `1 ≤ ‖(C_N * ζ(σ))^2 * L(σ + it + (k - 1)/2, f)^4 * R_f(σ) * L(σ + 2it, χ_f)^2‖` across `1 < σ` without any meromorphic continuation of `R_f`.
3. **Sub-Exponential Cusp-Theta Decay and `levelOneThetaWeakFEPair`**: Balancing exponential cuspidal decay against Montgomery's Jacobi-theta tail via AM--GM proves `levelOneThetaIntegral f t - levelOnePeterssonSelf f = O(t ^ r)` as `t → ∞` for every `r : ℝ`, packaging `levelOneThetaIntegral f` into `levelOneThetaWeakFEPair f : WeakFEPair ℂ`.

**Public declarations** (extracted from source; the module docstring lists none)

`LSeriesSummable_and_eq_shiftedSymmOne`, `LSeriesSummable_shiftedSymmOne_of_three_halves_lt_re`, `localNineFactorCauchy`, `localNineFactorCauchy_def`, `mul_localNineFactorCauchy_succ`, `badPrimeTailWeight`, `badPrimeTailWeight_def`, `badPrimeTailWeight_nonneg`, `summable_badPrimeTailWeight`, `abscissaOfAbsConv_rankinSelfCoeff_le_one_of_deligne`, `exp_LSeries_symmOneLogCoeff_eq_L`, `exp_LSeries_rankinNormSqLogCoeff_eq`, `one_le_norm_scaled_twoFourOneTwo_of_deligne`, `levelOneThetaIntegral_sub_isBigO_rpow`, `levelOneThetaWeakFEPair`, `levelOneThetaWeakFEPair_f`, `levelOneThetaWeakFEPair_f₀`, `levelOneThetaWeakFEPair_g₀`, `levelOneThetaWeakFEPair_k`, `levelOneThetaWeakFEPair_ε`

**Literature-linked results**

- *theorem, close match* — Proves shifted Sym¹ Dirichlet continuation, summability of bad-prime log-L tails, 2-4-1-2 lower bounds under Deligne's bound, and polynomial growth of split theta integrals. (17 declarations; Rankin 1939; Rankin 1939; Shahidi 1981)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Rankin 1939](https://doi.org/10.1017/s0305004100021095), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. I. The zeros of the function sum tau(n)/n s on the line Re s = 13/2*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*


### Algebraic and Trigonometric Positivity of `GL(2)` Satake Power Sums

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.SatakePositivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/SatakePositivity.lean) · 88 public theorems · 10 definitions · 1,398 lines

This module develops the algebraic, spectral, and Euler-logarithmic positivity theory of `GL(2)` Satake power sums without assuming Deligne's Ramanujan--Petersson temperedness bound, following:

- R. A. Rankin (1939), *Contributions to the theory of Ramanujan's function $\tau(n)$ and similar arithmetical functions II*, Proc. Cambridge Philos. Soc. **35**, 357--372, and
- H. Iwaniec (1997), *Topics in Classical Automorphic Forms*, Graduate Studies in Mathematics, Vol. 17, American Mathematical Society, Chapters 5 and 13.

**Main mathematical pillars**

- **Self-Rankin power sums and Landau's four-factor `1-2-1` weight (`satakeTrace`, `rankinSelfTrace`, `landauFourWeight`)**: For arbitrary complex Satake parameters `(α, β) ∈ ℂ × ℂ` and every exponent `m : ℕ`, the four-term Rankin--Selberg power trace factors as `|α^m + β^m|^2`, hence has zero imaginary part and nonnegative real part (`0 ≤ rankinSelfTrace α β m` in `ComplexOrder`). Combining with `ζ(s)` and `L(s ± it, f)` yields `landauFourWeight z = ‖1 + z‖ ^ 2 ≥ 0`.
- **Squared-Rankin `1-2-2` strict positivity and sharp AM-GM pole-zero optimality (`strictRankinWeight`, `quadraticSatakeWeight`)**: Completing the square yields `strictRankinWeight z = 2 * ‖z + 1/2‖ ^ 2 + 1/2 ≥ 1/2 > 0` for all `z : ℂ`, with unique global minimum `1/2` at `z = -1/2`. For arbitrary real weights `(c₀, c₁, c₂)`, global nonnegativity `∀ z : ℂ, 0 ≤ c₀ + 2 * c₁ * z.re + c₂ * ‖z‖ ^ 2` holds if and only if `0 ≤ c₀ ∧ 0 ≤ c₂ ∧ c₁ ^ 2 ≤ c₀ * c₂`, forcing `2 * c₁ ≤ c₀ + c₂` with equality if and only if `c₀ = c₁ ∧ c₂ = c₁`. Omitting `c₀ > 0` (`c₀ = 0, c₁ = 1, c₂ = 2`) fails at `z = -1/4`, where the quadratic form evaluates to `-3/8 < 0`.
- **Petersson-adjoint Satake pairs and Rankin's `2-4-1-2` factored identity without temperedness (`IsPeterssonAdjointPair`, `rankinFactoredWeight`)**: Whenever `‖u‖ = 1`, `α * β = u`, and `α + β = u * conj (α + β)` (realized unconditionally by both unit-circle tempered pairs and real complementary-series pairs such as `(2, 1/2)`), Newton's second-order recurrence propagates Petersson self-duality `satakeTrace α β m = u ^ m * conj (satakeTrace α β m)` to every `m : ℕ`. This yields Rankin's exact norm-square identity `‖(1 + (c * α)^m) * (1 + (c * β)^m)‖ ^ 2 = 2 + 4 * Re(c^m S_m) + ‖S_m‖ ^ 2 + 2 * Re(c^(2m) u^m)` for every unit-modulus twist `‖c‖ = 1`, without assuming `‖α‖ = 1` or `‖β‖ = 1`.
- **Iwaniec's `1-2-2-2-1-1` six-factor weight and open unit disk Euler-logarithm bounds (`iwaniecSixWeight`)**: Cancellation of imaginary parts between `2 * ‖z‖ ^ 2` and `2 * Re(z ^ 2)` gives the universal identity `iwaniecSixWeight z = (1 + 2 * z.re) ^ 2 ≥ 0` on `ℂ`, together with convergent Euler-logarithm `HasSum` identities and multiplicative inverse-Euler bounds `≤ 1` on the open convergence disk `0 ≤ r < 1`.

**Literature-linked results**

- *theorem, close match* — Proves Deligne-free nonnegativity of Rankin and Iwaniec Euler-logarithm series for Petersson-adjoint Satake pairs together with necessity of the ζ(s) pole factor. (88 declarations; Rankin 1939; Hoffstein & Lockhart 1994; Jacquet & Shalika 1981)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Hoffstein & Lockhart 1994](https://doi.org/10.2307/2118543), *Coefficients of Maass Forms and the Siegel Zero*; [Jacquet & Shalika 1981](https://doi.org/10.2307/2374050), *On Euler Products and the Classification of Automorphic Forms II*


### Rankin's Method and Non-Vanishing on the Edge of Convergence

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.Summary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/Summary.lean) · 71 public theorems · 5 definitions · 1,421 lines

This headline module synthesizes the theory of nonnegative Dirichlet series, Pringsheim--Landau singularity pullbacks, formal Dirichlet exponentials, cubic Newton power-sum coercivity, and Rankin--Selberg self-convolutions to establish edge non-vanishing theorems on the boundary line $\mathrm{Re}(s) = (k + 1) / 2$ for holomorphic modular newforms (Rankin 1939, Selberg 1940, Hecke 1937, Atkin--Li 1978, and Iwaniec 1997, Chapters 5 and 13):

1. **Multiplicative Auxiliary Rankin--Landau & $\chi^2$-Twisted Quartet Positivity (Part 1)**: Exponentiating `auxLandauLogCoeff`, `auxSquaredRankinLogCoeff`, and `auxTwoFourOneTwoLogCoeff` via `DirichletExp.dirichletExp` produces global nonnegative Dirichlet sequences `auxLandauCoeff`, `auxSquaredRankinCoeff`, and `auxTwoFourOneTwoCoeff` without assuming Deligne's Ramanujan--Petersson bound. We prove `auxSquaredRankinCoeff` dominates `1 / 2` at every prime (forcing divergence at $s = 1$ and $1 \le \sigma_a$), establish global `ModularForm.L` and good-prime log-$L$ identities for Rankin's $\chi^2$-twisted quartet attached to $g = f_0 \otimes \chi$ ($\chi_{f_0} = 1$), and prove sharpness of the $\zeta(w)$ factor at unitary Satake trace $-1 / 4$.
2. **Unconditional $\sigma_a(R_f) \le 2$ & Zero-Deligne Landau Abscissa Pullback (Part 2)**: Hecke's unconditional bound $\sigma_a(R_f) \le 2$, Ramanujan's global identity $L(R_f, s) = L(2s, \chi_0) \sum |\lambda_f(n)|^2 n^{-s}$, and the unconditional Landau abscissa pullback $\sigma_a(R_f) \le 1$, $\sigma_a(|\lambda_f|^2) \le 1$, and $\sigma_a(\lambda_f) \le 1$ whenever $(w - 1) L(R_f, w)$ extends holomorphically past $w = 1$.
3. **Exact 9-Factor Rankin--Landau Convolution & Prime-Cube Divergence (Part 3)**: We construct the four-factor global Dirichlet convolution `rankinLandauProductCoeff f t`, prove the unconditional 9-root Newton--Girard prime-power recurrence, identify `auxLandauCoeff f t = rankinLandauProductCoeff f t`, deduce global nonnegativity across good and bad primes alike, and combine the $r = 0, 1, 2$ recurrences with universal cubic Newton coercivity to establish $\neg \mathrm{LSeriesSummable}$ at $s = 1 / 3$ and $1 / 3 \le \sigma_a$.
4. **Flagship Master Edge Non-Vanishing Theorems on $\mathrm{Re}(s) = (k + 1) / 2$ (Part 4)**:
- *Master Theorem A (Universal Zero-Deligne Half-Plane Pole-Cancellation)*: if $(w - 1) R_f(w)$ extends holomorphically to $\{\sigma_1 < \mathrm{Re}(w)\}$ for some $\sigma_1 < 1 / 3$, then `ModularForm.L` and `ModularForm.Λ` vanish nowhere on $\mathrm{Re}(s) \ge (k + 1) / 2$ (for all ordinates $t \in \mathbb{R}$, including $t = 0$ and self-dual forms, as well as all primitive twists $f \otimes \psi$).
- *Master Theorem B (One-Sided Real-Axis Rankin $O((\sigma - 1)^{-1})$ Criterion)*: under `HasDeligneGoodPrimeBound` and the real-ray bound $R_f(\sigma) = O((\sigma - 1)^{-1})$ as $\sigma \to 1^+$ (requiring zero complex continuation of $R_f$), uniform bad-prime tail control and the $2$-$4$-$1$-$2$ dominance engine prove $L((k + 1) / 2 + i t, f) \ne 0$ whenever $t \ne 0 \vee \chi_f \ne 1$.
5. **Unconditional Level-One Cuspidal Edge Non-Vanishing, Open Critical Strip Localization, & Concrete Realizations (Part 5)**: Combining geometric Rankin--Selberg unfolding (`Unfolding.entireLevelOneRankinReg`) with Master Theorem A proves **100% unconditionally** that for every level-`1` cuspidal newform `g : Newform 1 k` (`0 < k`), `ModularForm.L` and `ModularForm.Λ` vanish nowhere on $\mathrm{Re}(s) \ge (k + 1) / 2$ (equivalently $\mathrm{Re}(w) \ge 1$ in unitary normalization), all zeros of `ModularForm.Λ` lie strictly inside the open critical strip $(k - 1) / 2 < \mathrm{Re}(s) < (k + 1) / 2$, instantiating unconditionally on Ramanujan's discriminant $\Delta$ alongside character Eisenstein forms and central-zero sharpness witnesses.

**Main declarations**

- `ModularSymbols.RankinEdge.auxLandauCoeff`, `ModularSymbols.RankinEdge.auxSquaredRankinCoeff`, `ModularSymbols.RankinEdge.auxTwoFourOneTwoCoeff`, and `ModularSymbols.RankinEdge.rankinLandauProductCoeff`: global nonnegative Rankin--Landau sequences.
- `ModularSymbols.RankinEdge.levelOne_L_and_Λ_ne_zero_of_le_re`, `ModularSymbols.RankinEdge.levelOne_unitary_edge_ne_zero`, `ModularSymbols.RankinEdge.levelOne_Λ_zero_mem_open_critical_strip`, and `ModularSymbols.RankinEdge.discriminantNewform_edge_nonvanishing_package`: flagship edge non-vanishing, open-critical-strip zero confinement, and Ramanujan $\Delta$ instantiations.

**Literature-linked results**

- *theorem, exact match* — Proves unconditional nonvanishing L(s, f) ≠ 0 on the edge of convergence Re(s) = (k+1)/2 for holomorphic newforms alongside quantitative Deligne quartet bounds and central-point vanishing sharpness. (71 declarations; Rankin 1939; Rankin 1939; Shahidi 1981; Jacquet, Piatetski-Shapiro & Shalika 1981)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Bump 1997](https://doi.org/10.1017/cbo9780511609572), *Automorphic Forms and Representations*; [Goldfeld 2006](https://doi.org/10.1017/cbo9780511542923), *Automorphic Forms and L-Functions for the Group GL(n, R)*; [Rankin 1939](https://doi.org/10.1017/s0305004100021095), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. I. The zeros of the function sum tau(n)/n s on the line Re s = 13/2*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*; [Jacquet, Piatetski-Shapiro & Shalika 1981](https://doi.org/10.2307/2374103), *On Euler Products and the Classification of Automorphic Representations I*


### Twisted Newform Nebentypus Relations and Auxiliary Rankin Log-L Nonnegativity

`PaperLib.NumberTheory.ModularSymbols.RankinEdgeNonvanishing.TwistedRankinLog` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/ModularSymbols/RankinEdgeNonvanishing/TwistedRankinLog.lean) · 75 public theorems · 10 definitions · 1,385 lines

This module formalizes character-twisted unitarily normalized Satake parameters for holomorphic modular newforms, the $\chi^2$ conjugate-twist recovery identity $(f_0 \otimes \chi)^\rho \otimes \chi^2 = f_0 \otimes \chi$ for newforms $f_0$ of trivial nebentypus, and unconditional nonnegativity of three auxiliary prime-power logarithmic-$L$ coefficient sequences (`auxLandauLogCoeff`, `auxSquaredRankinLogCoeff`, and `auxTwoFourOneTwoLogCoeff`) attached to any newform $f$ and vertical shift $t \in \mathbb{R}$ without assuming the Ramanujan–Petersson–Deligne bound. Under `HasDeligneGoodPrimeBound`, all three sequences are `LSeriesSummable` on $\mathrm{Re}(s) > 1$, satisfy real-axis positivity on $\sigma > 1$, and decompose into constituent logarithmic-$L$ Dirichlet series. Explicit evaluations on Ramanujan's discriminant newform $\Delta$ and its quadratic twist modulo $4$ are paired with a sharpness counterexample at trace $z = -1/4$.

**Public declarations** (extracted from source; the module docstring lists none)

`norm_dirichletLift_of_coprime`, `conj_dirichletLift`, `conj_symmPowerCoeff_one_eq`, `conj_unitarySatakeParameters`, `conj_symmPowerLogDerivCoeff_one`, `conj_symmPowerCoeff_one_of_coprime`, `map_conj_unitarySatakeParameters_of_coprime`, `conj_symmPowerLogDerivCoeff_one_prime_pow`, `primitiveTwist_dirichletLift_of_coprime`, `primitiveTwist_symmPowerCoeff_one_prime`, `primitiveTwist_unitarySatakeParameters`, `primitiveTwist_symmPowerLogDerivCoeff_one_prime_pow`, `norm_primitiveTwist_symmPowerLogDerivCoeff_one_prime_pow`, `primitiveTwistLevel_conj_eq`, `coe_conj_primitiveTwist`, `primitiveTwistLevel_inv_of_χ_eq_one`, `coe_conj_primitiveTwist_of_χ_eq_one`, `primitiveTwist_conj_symmPowerCoeff_one_eq`, `primitiveTwist_conj_sq_symmPowerCoeff_one_prime`, `primitiveTwist_conj_sq_unitarySatakeParameters`, `primitiveTwistLevel_conj_sq_of_χ_eq_one`, `coe_primitiveTwist_conj_sq_of_χ_eq_one`, `shiftedPrimePowTerm`, `norm_shiftedPrimePowTerm`, `auxLandauLogCoeff`, `auxSquaredRankinLogCoeff`, `auxTwoFourOneTwoLogCoeff`, `auxLandauLogCoeff_zero`, `auxLandauLogCoeff_one`, `auxLandauLogCoeff_eq_zero_of_not_isPrimePow`, `auxLandauLogCoeff_prime_pow`, `re_auxLandauLogCoeff_prime_pow`, `auxLandauLogCoeff_nonneg`, `auxSquaredRankinLogCoeff_zero`, `auxSquaredRankinLogCoeff_one`, `auxSquaredRankinLogCoeff_eq_zero_of_not_isPrimePow`, `auxSquaredRankinLogCoeff_prime_pow`, `re_auxSquaredRankinLogCoeff_prime_pow_eq_sq`, `one_div_two_mul_le_re_auxSquaredRankinLogCoeff_prime_pow`, `one_half_le_re_auxSquaredRankinLogCoeff_prime` …

**Literature-linked results**

- *theorem, close match* — Proves conjugate-twist recovery (f_0 ⊗ χ)^ρ ⊗ χ² = f_0 ⊗ χ for trivial-nebentypus newforms, unconditional prime-power nonnegativity of auxiliary Rankin log-L coefficients, and unzeta-sign counterexamples. (75 declarations; Atkin & Li 1978; Rankin 1939; Rankin 1939; Shahidi 1981)

**Sources**: [Iwaniec 1997](https://doi.org/10.1090/gsm/017), *Topics in Classical Automorphic Forms*; [Miyake 1989](https://doi.org/10.1007/3-540-29593-3), *Modular Forms*; [Diamond & Shurman 2005](https://doi.org/10.1007/b138781), *A First Course in Modular Forms*; [Atkin & Li 1978](https://doi.org/10.1007/bf01390245), *Twists of newforms and pseudo-eigenvalues of W-operators*; [Rankin 1939](https://doi.org/10.1017/s0305004100021095), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. I. The zeros of the function sum tau(n)/n s on the line Re s = 13/2*; [Rankin 1939](https://doi.org/10.1017/s0305004100021101), *Contributions to the theory of Ramanujan's function tau(n) and similar arithmetical functions. II. The order of the Fourier coefficients of integral modular forms*; [Shahidi 1981](https://doi.org/10.2307/2374219), *On Certain L-Functions*


