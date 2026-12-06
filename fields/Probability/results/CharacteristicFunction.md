# Characteristic Function

Area `PaperLib.Probability.CharacteristicFunction` of DeepMind's PaperLib: 15 modules, 304 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AnalyticStrip` | 7 | Analytic Strip Extension of Characteristic Functions and Marcinkiewicz's Theorem |
| `CharacteristicMoments/Basic` | 11 | Moments and Exponential Determinacy from Characteristic-Function Smoothness |
| `CharacteristicMoments/CircleLift` | 6 | Continuous Phase Lifting for Circle-Valued and Hermitian Maps |
| `ContinuousMap` | 4 | Characteristic-Function Uniqueness on Continuous Function Spaces and $L^2$ Stability |
| `ExchangeableExtremeLawInterop/ExchangeableExtremeBridge` | 21 | Exchangeable Extreme Laws, Convex Mixtures, and Characteristic Functions |
| `ExpCharFun/Basic` | 49 | Real/Imaginary Characteristic Function Calculus, Exponential/Gamma Laws, and Simultaneous ECF SLLN |
| `ExpCharFun/Characterization` | 11 | Henze–Meintanis Characterization of the Exponential Distribution |
| `ExpCharFun/LaplaceTrig` | 19 | Complex Laplace Moments and Bilateral Exponential-Trigonometric Integrals |
| `FourierMetric/Defs` | 53 | Fourier–Stieltjes Transforms, Homogeneous Sobolev Norms, and Zolotarev Fourier Metrics |
| `FourierMetric/Plancherel` | 6 | Plancherel Representation of Cumulative Distribution Differences |
| `FourierMetric/Witnesses` | 6 | Witnesses and Sharpness Bounds for Zolotarev Fourier Metrics |
| `LaplaceTailInversion` | 12 | Laplace-Type Tail Inversion via Exponential Tilting and Voigt Saddlepoint Integrals |
| `LevyInversionPolya/InversionPolyaCumulant` | 45 | Characteristic Functions: Bochner Positivity, Moment Taylor, Lévy Inversion, and Pólya's Criterion |
| `Stability/Inversion` | 29 | Gaussian-Smoothed Densities, Fourier Inversion, and Characteristic-to-Covariance Stability |
| `Stability/Ushakov` | 25 | Ushakov's Characteristic-Function Bound, Gaussian Smoothing, and Continuous Logarithm Lifting |

### Analytic Strip Extension of Characteristic Functions and Marcinkiewicz's Theorem

`PaperLib.Probability.CharacteristicFunction.AnalyticStrip` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/AnalyticStrip.lean) · 7 public theorems · 0 definitions · 721 lines

This module develops two classical foundational results of analytic probability theory under standard Lean axioms:

1. **Linnik--Ostrovskii Strip Extension and Ridge Theorem**: if the characteristic function `charFun μ` of a probability measure `μ` on `ℝ` admits an analytic extension `F` on the open disk `Metric.ball (0 : ℂ) r` (`0 < r`), then the symmetric interval `Set.Ioo (-r) r` lies in `ProbabilityTheory.integrableExpSet id μ`, the complex Laplace--Fourier transform `z ↦ ProbabilityTheory.complexMGF id μ (Complex.I * z)` is holomorphic on the entire open horizontal strip `{z : ℂ | |z.im| < r}`, agrees with `charFun μ` on `ℝ` and with `F` on `Metric.ball (0 : ℂ) r`, and obeys the ridge inequality `‖ProbabilityTheory.complexMGF id μ (Complex.I * z)‖ ≤ ProbabilityTheory.mgf id μ (-z.im)`.
2. **Marcinkiewicz's Theorem (1939)**: if `charFun μ t = Complex.exp (P.eval (t : ℂ))` for all `t : ℝ` where `P : Polynomial ℂ` satisfies `P.eval 0 = 0`, then `P.natDegree ≤ 2` and `P.eval z = -((σ : ℂ) ^ 2) * z ^ 2 + Complex.I * (a : ℂ) * z` for some `σ ≥ 0` and `a : ℝ`.

**Main results**

- `PaperLib.MeasureTheory.Ioo_subset_integrableExpSet_of_analyticOnNhd_charFun`: analyticity of `charFun μ` on `Metric.ball 0 r` implies `Set.Ioo (-r) r ⊆ ProbabilityTheory.integrableExpSet id μ`.
- `PaperLib.MeasureTheory.complexMGF_I_mul_ofReal`: identification of `complexMGF id μ (I * t)` with `charFun μ t` on the real line.
- `PaperLib.MeasureTheory.differentiableOn_complexMGF_I_mul_strip`, `PaperLib.MeasureTheory.analyticOnNhd_complexMGF_I_mul_strip`: holomorphicity of `z ↦ complexMGF id μ (I * z)` on the horizontal strip `{z : ℂ | |z.im| < r}`.
- `PaperLib.MeasureTheory.complexMGF_I_mul_eq_on_ball_of_analyticOnNhd_charFun`: identity of the strip extension with the local analytic continuation `F` on `Metric.ball 0 r`.
- `PaperLib.MeasureTheory.norm_complexMGF_I_mul_le_mgf`: the Linnik--Ostrovskii ridge inequality `‖complexMGF id μ (I * z)‖ ≤ mgf id μ (-z.im)`.
- `PaperLib.MeasureTheory.marcinkiewicz_of_charFun_eq_exp_polynomial`: Marcinkiewicz's theorem forcing any polynomial exponent `P` of a characteristic function with `P.eval 0 = 0` to be quadratic of Gaussian form.

**Literature-linked results**

- *theorem, exact match* — Linnik–Ostrovskii analytic strip extension and ridge inequality for characteristic functions, together with Marcinkiewicz's theorem for exp(P(t)). (7 declarations; Linnik & Ostrovskii 2008; Ushakov 1999)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Feller 1968](https://openalex.org/W2587926013), *An Introduction to Probability Theory and Its Applications, Vol. 1*; [Linnik & Ostrovskii 2008](https://doi.org/10.1090/mmono/048), *Decomposition of Random Variables and Vectors*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*


### Moments and Exponential Determinacy from Characteristic-Function Smoothness

`PaperLib.Probability.CharacteristicFunction.CharacteristicMoments.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/CharacteristicMoments/Basic.lean) · 11 public theorems · 0 definitions · 679 lines

This module establishes the classical bridge between smoothness of a characteristic function at the origin and finiteness of moments of a real probability (or finite Borel) measure:

- Order-2 differentiability of `t ↦ (charFun μ t).re` at `0` forces `MemLp id 2 μ` via Fatou's lemma applied to `(1 - Real.cos (t * x)) / t ^ 2 → x ^ 2 / 2`.
- By induction on `k`, twisting `μ` by the nonnegative polynomial density `x ^ (2 * k)` converts `(-1) ^ k * iteratedDeriv (2 * k) (charFun μ)` into the characteristic function of a finite measure, so `ContDiffAt ℝ (2 * k) (charFun μ) 0` implies `MemLp id (2 * k) μ`.
- Infinite differentiability `ContDiffAt ℝ ⊤ (charFun μ) 0` therefore gives finite moments of all orders, global `ContDiff ℝ ⊤ (charFun μ)`, and `iteratedDeriv m (charFun μ) 0 = I ^ m * ∫ x^m`.
- Combined with geometric factorial moment growth `∫ x ^ (2 * k) ∂μ ≤ C * (2 * k)! / r ^ (2 * k)`, this yields finite exponential moments `∫ exp (a * |x|) ∂μ < ∞` for some `0 < a`, and hence uniquely identifies `μ` with any measure `ν` having `0 ∈ interior (integrableExpSet id ν)` and matching derivatives of `charFun` at `0`.

**Main declarations**

- `PaperLib.MeasureTheory.memLp_two_of_contDiffAt_re_charFun_zero`, `PaperLib.MeasureTheory.memLp_two_of_contDiffAt_charFun_zero`: `C²` regularity at `0` implies finite second moment.
- `PaperLib.MeasureTheory.memLp_two_mul_of_contDiffAt_charFun_zero`, `PaperLib.MeasureTheory.memLp_of_contDiffAt_top_charFun_zero`, `PaperLib.MeasureTheory.integrable_pow_of_contDiffAt_top_charFun_zero`: even-order and `C^∞` moment existence from regularity of `charFun μ` at `0`.
- `PaperLib.MeasureTheory.contDiff_charFun_of_contDiffAt_top_zero`, `PaperLib.MeasureTheory.iteratedDeriv_charFun_zero_of_contDiffAt_top`: global `C^∞` regularity and derivative-moment identities from `C^∞` regularity at `0`.
- `PaperLib.MeasureTheory.exists_integrable_exp_abs_of_forall_integral_pow_le`, `PaperLib.MeasureTheory.measure_eq_of_forall_iteratedDeriv_charFun_zero_eq`: exponential-moment bound and measure determinacy from matching Taylor derivatives of `charFun` at `0`.
- `PaperLib.MeasureTheory.eq_dirac_zero_of_iteratedDeriv_two_charFun_zero`, `PaperLib.ProbabilityTheory.ae_eq_zero_of_iteratedDeriv_two_charFun_zero`: vanishing second derivative at `0` forces a probability measure (or random variable) to be concentrated at `0`.

**Literature-linked results**

- *theorem, exact match* — Even-moment finiteness from origin smoothness of characteristic functions, Carleman/exponential moment determinacy, and radial holomorphic extensions. (11 declarations; Ushakov 1999; Linnik & Ostrovskii 2008)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Parthasarathy 1977](https://doi.org/10.1007/978-1-349-03365-2), *Introduction to Probability and Measure*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*; [Linnik & Ostrovskii 2008](https://doi.org/10.1090/mmono/048), *Decomposition of Random Variables and Vectors*


### Continuous Phase Lifting for Circle-Valued and Hermitian Maps

`PaperLib.Probability.CharacteristicFunction.CharacteristicMoments.CircleLift` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/CharacteristicMoments/CircleLift.lean) · 6 public theorems · 0 definitions · 199 lines

This module lifts continuous `Circle`-valued functions on `ℝ` normalized at `0` uniquely to continuous real phase functions vanishing at `0` via Mathlib's covering-space lifting theorem (`Circle.isCoveringMap_exp.existsUnique_continuousMap_lifts`), preserves oddness under Hermitian conjugate symmetry `u (-t) = star (u t)`, and applies the lift to characterize continuous Hermitian maps `φ : ℝ → ℂ` with `φ 0 = 1` solving the functional equation `φ t * φ (-t) = (φ t + φ (-t)) / 2`.

**Main declarations**

- `PaperLib.Complex.existsUnique_continuous_exp_I_mul_eq`: unique continuous real phase lift `ρ` with `ρ 0 = 0` and `u t = exp (I * ρ t)` for continuous unit-circle maps with `u 0 = 1`.
- `PaperLib.Complex.existsUnique_odd_continuous_exp_I_mul_eq`: oddness `ρ (-t) = -ρ t` of the phase lift under Hermitian symmetry `u (-t) = star (u t)`.
- `PaperLib.Complex.hermitian_mul_neg_eq_mean_iff`: a continuous Hermitian map `φ : ℝ → ℂ` with `φ 0 = 1` satisfies `∀ t, φ t * φ (-t) = (φ t + φ (-t)) / 2` if and only if there exists a continuous odd real function `ρ` with `ρ 0 = 0` and `φ t = (1 + exp (I * ρ t)) / 2`.
- `PaperLib.Complex.half_one_add_exp_I_mul_mul_neg`: unconditional sufficiency for any odd `ρ : ℝ → ℝ`.
- `PaperLib.Complex.half_one_add_exp_I_mul_two_arctan`: exact representation `(λ : ℂ) / (λ - I * t)` via `ρ t = 2 * Real.arctan (t / λ)`.
- `PaperLib.Complex.zero_mul_neg_eq_mean_not_half_one_add_exp`: counterexample showing `φ ≡ 0` satisfies `φ t * φ (-t) = (φ t + φ (-t)) / 2` without having the phase representation when `φ 0 = 1` is dropped.

**Literature-linked results**

- *theorem, close match* — Unique odd continuous phase lifting for circle-valued maps and characterization of Hermitian solutions to φ(t) φ(-t) = (φ(t) + φ(-t)) / 2. (6 declarations; Ushakov 1999)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bochner 1955](https://doi.org/10.1525/9780520345294), *Harmonic Analysis and the Theory of Probability*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*


### Characteristic-Function Uniqueness on Continuous Function Spaces and $L^2$ Stability

`PaperLib.Probability.CharacteristicFunction.ContinuousMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/ContinuousMap.lean) · 4 public theorems · 0 definitions · 318 lines

This module establishes, under standard Lean axioms, finite-dimensional characteristic-function uniqueness for Borel probability measures on continuous function spaces `C(Y, ℝ)` and curried continuous map spaces `C(X, C(Z, ℝ))`, together with a pointwise Lipschitz bound for `u ↦ e^{iu}` and the resulting $L^2$ stability estimate for complex exponential expectations.

**Main results**

- `PaperLib.ProbabilityTheory.measure_eq_of_charFun_eval`: two Borel probability measures on `C(Y, ℝ)` (for locally compact, second-countable `Y`) coincide whenever all their finite-dimensional evaluation characteristic functions agree.
- `PaperLib.ProbabilityTheory.measure_eq_of_charFun_eval_curry`: extension of the uniqueness theorem via `Homeomorph.curry` to Borel probability measures on `C(X, C(Z, ℝ))` for locally compact, second-countable `X` and `Z`.
- `PaperLib.ProbabilityTheory.norm_cexp_ofReal_mul_I_sub_le`: pointwise Lipschitz estimate `‖Complex.exp (↑u * Complex.I) - Complex.exp (↑v * Complex.I)‖ ≤ |u - v|`.
- `PaperLib.ProbabilityTheory.norm_integral_cexp_sub_le`: $L^2$ stability bound `‖∫ ω, e^{i f(ω)} dμ - ∫ ω, e^{i g(ω)} dμ‖ ≤ √(∫ ω, (f ω - g ω)^2 dμ)` on any probability space.

**Literature-linked results**

- *theorem, close match* — Uniqueness of Borel probability measures on continuous function spaces C(Y, R) and curried spaces C(X, C(Z, R)) from finite-dimensional evaluation characteristic functions. (2 declarations; Billingsley 1999; Kallenberg 2021)
- *theorem, close match* — Pointwise 1-Lipschitz bound for u |-> exp(i u) and resulting L^2 stability inequality for complex exponential expectations on a probability space. (2 declarations; Kallenberg 2021; Billingsley 1999)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Exchangeable Extreme Laws, Convex Mixtures, and Characteristic Functions

`PaperLib.Probability.CharacteristicFunction.ExchangeableExtremeLawInterop.ExchangeableExtremeBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/ExchangeableExtremeLawInterop/ExchangeableExtremeBridge.lean) · 21 public theorems · 0 definitions · 750 lines

This module bridges the convex-geometric and Fourier-analytic characterizations of exchangeable probability measures on path space `ℕ → α` within standard Lean axioms.

**Main results**

- `mem_exchangeableProbabilityMeasures_infinitePi_const`, `exchangeableProbabilityMeasures_convexMix`, `exchangeableProbabilityMeasures_finsetSum_smul`, and `not_mem_extremePoints_exchangeable_convexMix_of_ne`: closure of `exchangeableProbabilityMeasures α` under binary, bundled, and finite convex mixtures, and non-extremality of nontrivial mixtures.
- `exchangeable_extreme_iid_permInvariant_iff`, `exchangeable_extreme_eq_deFinettiDirac_iff`, and `mem_extremePoints_exchangeable_iff_charFun_eq_prod`: characterizations of `extremePoints ℝ≥0∞ (exchangeableProbabilityMeasures α)` via i.i.d. infinite product laws, Dirac de Finetti barycenters, and coordinatewise factorization of finite-marginal characteristic functions.
- `exchangeableLaw_charFun_prefixProj_perm`, `exchangeable_extreme_charFun_prefixProj_eq_prod`, `exchangeable_extreme_charFunDual_prefixProj_eq_prod`, and `exchangeable_extreme_integral_prefixProj_prod_eq_prod`: permutation invariance and extreme-point product factorization for finite-marginal laws, characteristic functions, and expectations.

**Literature-linked results**

- *theorem, exact match* — Hewitt–Savage / de Finetti extreme-point characterizations of exchangeable probability laws via i.i.d. product measures and finite-marginal characteristic functions. (21 declarations; Hewitt & Savage 1955; Kallenberg 2005)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Parthasarathy 1977](https://doi.org/10.1007/978-1-349-03365-2), *Introduction to Probability and Measure*; [Hewitt & Savage 1955](https://doi.org/10.1090/s0002-9947-1955-0076206-8), *Symmetric Measures on Cartesian Products*; [Kallenberg 2005](https://doi.org/10.1007/0-387-28861-9), *Probabilistic Symmetries and Invariance Principles*


### Real/Imaginary Characteristic Function Calculus, Exponential/Gamma Laws, and Simultaneous ECF SLLN

`PaperLib.Probability.CharacteristicFunction.ExpCharFun.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/ExpCharFun/Basic.lean) · 49 public theorems · 1 definitions · 1,016 lines

This module develops elementary real/imaginary characteristic function calculus, explicit rational characteristic function formulas and identities for scale-parametrized exponential and shape-2 gamma distributions, trigonometric decompositions of the empirical characteristic function, and the simultaneous almost sure strong law of large numbers for empirical characteristic functions without any finite-moment hypothesis.

**Main declarations**

- `PaperLib.MeasureTheory.charFun_re_eq_integral_cos`, `PaperLib.MeasureTheory.charFun_im_eq_integral_sin`: real and imaginary parts of a real measure's characteristic function as cosine and sine integrals.
- `PaperLib.MeasureTheory.charFun_im_eq_zero_of_map_neg_eq`, `PaperLib.MeasureTheory.charFun_im_eq_zero_iff_map_neg_eq`, `PaperLib.MeasureTheory.charFun_eq_ofReal_re_of_map_neg_eq`: symmetry characterization and real characteristic functions for symmetric measures.
- `PaperLib.MeasureTheory.charFun_sub_eq_mul_conj_of_indepFun`, `PaperLib.MeasureTheory.charFun_sub_re_of_indepFun`, `PaperLib.MeasureTheory.charFun_sub_im_of_indepFun`, `PaperLib.MeasureTheory.charFun_sub_eq_ofReal_re_mul_conj_of_indepFun`, `PaperLib.MeasureTheory.charFun_sub_re_of_map_neg_eq`, `PaperLib.MeasureTheory.charFun_sub_im_of_map_neg_eq`, `PaperLib.MeasureTheory.charFun_add_eq_mul_of_indepFun`, `PaperLib.MeasureTheory.charFun_add_eq_mul_of_indepFun_re`, `PaperLib.MeasureTheory.charFun_add_eq_mul_of_indepFun_im`: characteristic function decompositions for independent differences and sums, with symmetric-component specializations.
- `PaperLib.ProbabilityTheory.exponentialPDFReal_inv`, `PaperLib.ProbabilityTheory.charFun_expMeasure_inv`, `PaperLib.ProbabilityTheory.charFun_expMeasure_inv_re`, `PaperLib.ProbabilityTheory.charFun_expMeasure_inv_im`, `PaperLib.ProbabilityTheory.charFun_expMeasure_inv_im_sub_mul_re`, `PaperLib.ProbabilityTheory.charFun_expMeasure_one`, `PaperLib.ProbabilityTheory.charFun_expMeasure_one_re`, `PaperLib.ProbabilityTheory.charFun_expMeasure_one_im`, `PaperLib.ProbabilityTheory.charFun_expMeasure_one_im_sub_mul_re`: scale-parametrized exponential density, characteristic function parts, algebraic identity, and unit-scale specializations.
- `PaperLib.ProbabilityTheory.integrable_cexp_gammaMeasure_inv`, `PaperLib.ProbabilityTheory.complexMGF_id_gammaMeasure_inv`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_inv`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_two_inv`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_two_inv_re`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_two_inv_im`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_two_inv_rel`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_two_one`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_two_one_re`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_two_one_im`, `PaperLib.ProbabilityTheory.charFun_gammaMeasure_two_one_rel`, `PaperLib.ProbabilityTheory.charFun_sub_expMeasure_inv_eq_zero`, `PaperLib.ProbabilityTheory.charFun_div_sub_expMeasure_inv_eq_zero`, `PaperLib.ProbabilityTheory.charFun_sub_gammaMeasure_two_inv_eq_zero`, `PaperLib.ProbabilityTheory.charFun_div_sub_gammaMeasure_two_inv_eq_zero`: scale-parametrized gamma complex MGF and characteristic function, shape-2 real/imaginary formulas, algebraic identity, unit-scale specializations, and symmetric-difference identities for exponential and shape-2 gamma laws.
- `PaperLib.ProbabilityTheory.empiricalCharFun_re_eq_cos`, `PaperLib.ProbabilityTheory.empiricalCharFun_im_eq_sin`, `PaperLib.ProbabilityTheory.continuous_charFun_real`, `PaperLib.ProbabilityTheory.uniformContinuous_charFun_real`, `PaperLib.ProbabilityTheory.uniformContinuous_charFun_real_re`, `PaperLib.ProbabilityTheory.uniformContinuous_charFun_real_im`, `PaperLib.ProbabilityTheory.ae_tendsto_uniform_empiricalCharFun_Icc`, `PaperLib.ProbabilityTheory.ae_tendsto_sSup_empiricalCharFun_Icc`, `PaperLib.ProbabilityTheory.ae_tendsto_empiricalCharFun`, `PaperLib.ProbabilityTheory.ae_tendsto_empiricalCharFun_re`, `PaperLib.ProbabilityTheory.ae_tendsto_empiricalCharFun_im`: empirical CF trigonometric decompositions, uniform continuity of real characteristic functions and their cosine/sine parts, compact-interval uniform a.s. SLLN, and simultaneous a.s. SLLN for all `t : ℝ` without finite-mean hypotheses.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [van der Vaart & Wellner 1996](https://doi.org/10.1007/978-1-4757-2545-2), *Weak Convergence and Empirical Processes*; [Feuerverger & Mureika 1977](https://doi.org/10.1214/aos/1176343742), *The Empirical Characteristic Function and Its Applications*; [Henze & Meintanis 2005](https://doi.org/10.1007/s001840400322), *Recent and classical tests for exponentiality: a partial review with comparisons*


### Henze–Meintanis Characterization of the Exponential Distribution

`PaperLib.Probability.CharacteristicFunction.ExpCharFun.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/ExpCharFun/Characterization.lean) · 11 public theorems · 0 definitions · 449 lines

This module proves the Henze–Meintanis characteristic-function characterization of the exponential distribution for probability measures concentrated on `[0, ∞)`, its scale-parametrized and random-variable formulations, its symmetric-difference extension for independent random variables `V - U` with `V` symmetric around zero, and a convolution sharpness counterexample showing that the nonnegativity support hypothesis cannot be dropped.

**Main declarations**

- `PaperLib.ProbabilityTheory.eq_expMeasure_one_of_charFun_im_eq_mul_re`: sufficiency of `(charFun μ t).im = t * (charFun μ t).re` for `μ = expMeasure 1` under a.s. nonnegativity.
- `PaperLib.ProbabilityTheory.eq_expMeasure_one_iff_charFun_im_eq_mul_re`, `PaperLib.ProbabilityTheory.eq_expMeasure_one_iff_charFun_im_eq_mul_re_of_measure_Iio_zero`: unit exponential characterization in both a.s.-nonnegative and `μ (Set.Iio 0) = 0` forms.
- `PaperLib.ProbabilityTheory.eq_expMeasure_inv_iff_charFun_im_eq`, `PaperLib.ProbabilityTheory.eq_expMeasure_inv_iff_charFun_im_eq_of_measure_Iio_zero`: scale-`θ` exponential characterizations (`expMeasure θ⁻¹`, `0 < θ`).
- `PaperLib.ProbabilityTheory.hasLaw_expMeasure_inv_iff_charFun_im_eq`, `PaperLib.ProbabilityTheory.hasLaw_expMeasure_one_iff_charFun_im_eq`: random-variable formulations.
- `PaperLib.ProbabilityTheory.hasLaw_expMeasure_inv_iff_charFun_sub_eq_zero`, `PaperLib.ProbabilityTheory.hasLaw_expMeasure_inv_iff_charFun_sub_eq_zero_of_ne_zero`, `PaperLib.ProbabilityTheory.hasLaw_expMeasure_inv_iff_charFun_sub_eq_zero_of_charFun_ne_zero`: symmetric-difference characterizations for `V - U` with `V ⟂ᵢ[P] U` and symmetric `V`.
- `PaperLib.ProbabilityTheory.exists_measure_charFun_im_eq_mul_re_ne_expMeasure_one`: sharpness counterexample (`Exp(1) ∗ N(0, 1)`) showing that the nonnegativity support hypothesis cannot be dropped.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Henze & Meintanis 2005](https://doi.org/10.1007/s001840400322), *Recent and classical tests for exponentiality: a partial review with comparisons*; [Baringhaus & Henze 1991](https://doi.org/10.1007/bf00053372), *A class of consistent tests for exponentiality based on the empirical Laplace transform*


### Complex Laplace Moments and Bilateral Exponential-Trigonometric Integrals

`PaperLib.Probability.CharacteristicFunction.ExpCharFun.LaplaceTrig` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/ExpCharFun/LaplaceTrig.lean) · 19 public theorems · 0 definitions · 475 lines

This module evaluates half-line complex polynomial-exponential Laplace moments, half-line real cosine and sine Laplace transforms, full-line bilateral weight and parity-classified exponential-trigonometric integrals, and the explicit low-order closed forms appearing in weighted empirical characteristic function statistics.

**Main declarations**

- `PaperLib.Real.integrableOn_pow_mul_cexp_neg_mul_Ioi`, `PaperLib.Real.integral_pow_mul_cexp_neg_mul_Ioi`: integrability and evaluation $\int_0^\infty t^m \mathrm{e}^{-a t}\,dt = m! / a^{m+1}$ for $\mathrm{Re}(a) > 0$ and $m \in \mathbb{N}$.
- `PaperLib.Real.integrableOn_pow_mul_cos_mul_exp_neg_Ioi`, `PaperLib.Real.integrableOn_pow_mul_sin_mul_exp_neg_Ioi`, `PaperLib.Real.integral_pow_mul_cos_mul_exp_neg_Ioi`, `PaperLib.Real.integral_pow_mul_sin_mul_exp_neg_Ioi`: half-line cosine and sine Laplace transforms for $\lambda > 0$, $z \in \mathbb{R}$, and $m \in \mathbb{N}$.
- `PaperLib.Real.integrable_abs_pow_mul_exp_neg_abs`, `PaperLib.Real.integral_abs_pow_mul_exp_neg_abs`: full-line bilateral weight integrability and evaluation $\int_{-\infty}^\infty |t|^m \mathrm{e}^{-\lambda |t|}\,dt = 2 m! / \lambda^{m+1}$.
- `PaperLib.Real.integrable_pow_mul_cos_mul_exp_neg_abs`, `PaperLib.Real.integrable_pow_mul_sin_mul_exp_neg_abs`, `PaperLib.Real.integral_pow_mul_cos_mul_exp_neg_abs_even`, `PaperLib.Real.integral_pow_mul_cos_mul_exp_neg_abs_odd`, `PaperLib.Real.integral_pow_mul_sin_mul_exp_neg_abs_even`, `PaperLib.Real.integral_pow_mul_sin_mul_exp_neg_abs_odd`: full-line integrability and parity-split closed forms for $t^m \cos(tz) \mathrm{e}^{-\lambda |t|}$ and $t^m \sin(tz) \mathrm{e}^{-\lambda |t|}$.
- `PaperLib.Real.integral_cos_mul_exp_neg_abs`, `PaperLib.Real.integral_sq_mul_cos_mul_exp_neg_abs`, `PaperLib.Real.integral_mul_sin_mul_exp_neg_abs`, `PaperLib.Real.integral_pow_four_mul_cos_mul_exp_neg_abs`, `PaperLib.Real.integral_pow_three_mul_sin_mul_exp_neg_abs`: explicit rational closed forms for $m = 0, 1, 2, 3, 4$.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Henze & Meintanis 2005](https://doi.org/10.1007/s001840400322), *Recent and classical tests for exponentiality: a partial review with comparisons*; [Feuerverger & Mureika 1977](https://doi.org/10.1214/aos/1176343742), *The Empirical Characteristic Function and Its Applications*


### Fourier–Stieltjes Transforms, Homogeneous Sobolev Norms, and Zolotarev Fourier Metrics

`PaperLib.Probability.CharacteristicFunction.FourierMetric.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/FourierMetric/Defs.lean) · 53 public theorems · 5 definitions · 727 lines

This module develops foundational Fourier-analytic tools for Borel measures on $\mathbb{R}$, formalized under standard Lean axioms:

1. **Angular-frequency Fourier–Stieltjes transform**: `PaperLib.ProbabilityTheory.measureFourier μ ξ` defined as `charFun μ (-ξ) = ∫ x, exp (-i ξ x) ∂μ`, together with its evaluation, convolution, dilation, translation, $C^1$ regularity, first-derivative, and uniqueness APIs.
2. **Homogeneous negative-order Sobolev seminorms**: `PaperLib.MeasureTheory.homSobolevSq q g` and `PaperLib.MeasureTheory.homSobolevNorm q g` representing $\int_{\mathbb{R}} |\xi|^{-2q} \|g(\xi)\|^2\,d\xi$ and its square root for $q \in \mathbb{R}$, including $L^2$ dilation scaling.
3. **Zolotarev–Gabetta–Toscani–Wennberg Fourier metrics**: `PaperLib.ProbabilityTheory.fourierEMetric r μ ν` and `PaperLib.ProbabilityTheory.fourierMetric r μ ν` for $r > 0$, $$d_r(\mu, \nu) = \sup_{\xi \neq 0} \frac{|\widehat{\mu}(\xi) - \widehat{\nu}(\xi)|}{|\xi|^r},$$ with finiteness under matching first moments, metric axioms, convolution sub-additivity, and degree-$r$ scaling homogeneity.

**Main definitions**

- `PaperLib.ProbabilityTheory.measureFourier`: angular-frequency Fourier–Stieltjes transform of a Borel measure on `ℝ`.
- `PaperLib.MeasureTheory.homSobolevSq`, `PaperLib.MeasureTheory.homSobolevNorm`: squared and unsquared homogeneous negative-order Sobolev seminorms on `ℝ → ℂ`.
- `PaperLib.ProbabilityTheory.fourierEMetric`, `PaperLib.ProbabilityTheory.fourierMetric`: extended and real-valued Zolotarev–Gabetta–Toscani–Wennberg Fourier metrics.

**Main results**

- `PaperLib.ProbabilityTheory.measureFourier_apply`, `PaperLib.ProbabilityTheory.measureFourier_conv`, `PaperLib.ProbabilityTheory.measureFourier_map_mul`, `PaperLib.ProbabilityTheory.measureFourier_map_add_const`, `PaperLib.ProbabilityTheory.hasDerivAt_measureFourier`, `PaperLib.ProbabilityTheory.deriv_measureFourier_zero`, `PaperLib.ProbabilityTheory.measure_eq_of_measureFourier`, `PaperLib.ProbabilityTheory.norm_measureFourier_sub_dirac_le`, `PaperLib.ProbabilityTheory.norm_one_sub_measureFourier_le_of_nonneg`.
- `PaperLib.MeasureTheory.homSobolevSq_comp_mul`.
- `PaperLib.ProbabilityTheory.fourierEMetric_ne_top_of_firstMoment_eq`, `PaperLib.ProbabilityTheory.fourierMetric_eq_zero_iff`, `PaperLib.ProbabilityTheory.fourierMetric_triangle`, `PaperLib.ProbabilityTheory.fourierMetric_conv_le`, `PaperLib.ProbabilityTheory.fourierMetric_map_mul`.

**Literature-linked results**

- *theorem, exact match* — Symmetry, extended triangle inequality, scaling homogeneity of degree `r` under dilations, and subadditivity under independent convolution. (53 declarations; Gabetta, Toscani & Wennberg 1995; Zolotarev 1976)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Gabetta, Toscani & Wennberg 1995](https://doi.org/10.1007/bf02179298), *Metrics for probability distributions and the trend to equilibrium for solutions of the Boltzmann equation*; [Zolotarev 1976](https://doi.org/10.1070/sm1976v030n03abeh002280), *Metric distances in spaces of random variables and their distributions*


### Plancherel Representation of Cumulative Distribution Differences

`PaperLib.Probability.CharacteristicFunction.FourierMetric.Plancherel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/FourierMetric/Plancherel.lean) · 6 public theorems · 0 definitions · 494 lines

This module establishes, under standard Lean axioms, the $L^1(\mathbb{R}) \cap L^2(\mathbb{R})$ integrability of differences of cumulative distribution functions `cdf μ - cdf ν` for Borel probability measures on $\mathbb{R}$ with finite first moments, evaluates the angular-frequency Bochner–Fourier transform of `cdf μ - cdf ν` as $$\mathcal{F}_B(\mathrm{cdf}\,\mu - \mathrm{cdf}\,\nu)(\xi) = \frac{1}{\sqrt{2\pi}} \frac{\widehat{\mu}(\xi) - \widehat{\nu}(\xi)}{i\xi},$$ and deduces the Plancherel / homogeneous $\dot{H}_{-1}$ Sobolev identity $$\int_{\mathbb{R}} (\mathrm{cdf}\,\mu(x) - \mathrm{cdf}\,\nu(x))^2\,dx = \frac{1}{2\pi} \int_{\mathbb{R}} \frac{\|\widehat{\mu}(\xi) - \widehat{\nu}(\xi)\|^2}{\xi^2}\,d\xi = \frac{1}{2\pi} \|\widehat{\mu} - \widehat{\nu}\|_{\dot{H}_{-1}}^2,$$ together with the half-line expectation identity $\int_{(0,\infty)} (1 - \mathrm{cdf}\,\mu(x))\,dx = \int_{\mathbb{R}} x\,d\mu(x)$ for probability measures supported on $[0, \infty)$.

**Main results**

- `PaperLib.ProbabilityTheory.integrable_cdf_sub_cdf`: $L^1(\mathbb{R})$ integrability of `cdf μ - cdf ν`.
- `PaperLib.ProbabilityTheory.memLp_two_cdf_sub_cdf`: $L^2(\mathbb{R})$ membership of `cdf μ - cdf ν`.
- `PaperLib.ProbabilityTheory.bochnerFourier_cdf_sub_cdf`: explicit pointwise Bochner–Fourier transform of `cdf μ - cdf ν` at $\xi \neq 0$.
- `PaperLib.ProbabilityTheory.integral_cdf_sub_sq_eq`: Plancherel identity relating the $L^2(\mathbb{R})$ distance of CDFs to the $\dot{H}_{-1}$ Fourier distance.
- `PaperLib.ProbabilityTheory.integral_cdf_sub_sq_eq_homSobolevSq`: homogeneous $\dot{H}_{-1}$ Sobolev formulation of the CDF Plancherel identity.
- `PaperLib.ProbabilityTheory.integral_one_sub_cdf_Ioi_eq`: half-line survival integral identity for nonnegative laws.

**Literature-linked results**

- *theorem, exact match* — Plancherel identity equating the L2 norm squared of `F_μ - F_ν` for finite-first-moment probability measures with the homogeneous `H^{-1}` Fourier integral `∫ |φ_μ(ξ) - φ_ν(ξ)|^2 / |ξ|^2 dξ`. (6 declarations; Baringhaus & Franz 2003; Gabetta, Toscani & Wennberg 1995)

**Sources**: [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Baringhaus & Franz 2003](https://doi.org/10.1016/s0047-259x(03)00079-4), *On a new multivariate two-sample test*; [Gabetta, Toscani & Wennberg 1995](https://doi.org/10.1007/bf02179298), *Metrics for probability distributions and the trend to equilibrium for solutions of the Boltzmann equation*


### Witnesses and Sharpness Bounds for Zolotarev Fourier Metrics

`PaperLib.Probability.CharacteristicFunction.FourierMetric.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/FourierMetric/Witnesses.lean) · 6 public theorems · 0 definitions · 521 lines

This module provides concrete evaluations and sharpness counterexamples for `PaperLib.ProbabilityTheory.fourierMetric` and `PaperLib.ProbabilityTheory.fourierEMetric` on canonical Borel probability laws, formalized under standard Lean axioms:

- **Dirac point masses**: `fourierMetric 1 (Measure.dirac a) (Measure.dirac b) = |a - b|`.
- **Exponential laws**: exact first-order metric `fourierMetric 1 (expMeasure r₁) (expMeasure r₂) = |r₁⁻¹ - r₂⁻¹|`, strict positivity and upper bound `0 < fourierMetric 1 (expMeasure r) (Measure.dirac r⁻¹) ≤ (2 * r)⁻¹`, and divergence `fourierEMetric 2 (expMeasure r₁) (expMeasure r₂) = ⊤` when `r₁ ≠ r₂` (demonstrating sharpness of moment-matching for `r > 1`).
- **Gaussian laws**: finiteness `fourierEMetric 2 (gaussianReal m (σ₁ ^ 2)) (gaussianReal m (σ₂ ^ 2)) ≠ ⊤` under matching means.

**Main results**

- `PaperLib.ProbabilityTheory.fourierMetric_dirac_dirac`
- `PaperLib.ProbabilityTheory.fourierMetric_expMeasure_expMeasure`
- `PaperLib.ProbabilityTheory.fourierMetric_expMeasure_dirac_pos`
- `PaperLib.ProbabilityTheory.fourierMetric_expMeasure_dirac_le`
- `PaperLib.ProbabilityTheory.fourierEMetric_two_expMeasure_eq_top`
- `PaperLib.ProbabilityTheory.fourierEMetric_two_gaussianReal_ne_top`

**Literature-linked results**

- *theorem, close match* — Exact Dirac-pair formula for `fourierMetric`, finiteness for equal-mean Gaussian pairs at order `r = 2`, and `⊤`-divergence witness when first moments differ. (6 declarations; Gabetta, Toscani & Wennberg 1995; Zolotarev 1976)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Dudley 2002](https://doi.org/10.1017/cbo9780511755347), *Real Analysis and Probability*; [Gabetta, Toscani & Wennberg 1995](https://doi.org/10.1007/bf02179298), *Metrics for probability distributions and the trend to equilibrium for solutions of the Boltzmann equation*; [Zolotarev 1976](https://doi.org/10.1070/sm1976v030n03abeh002280), *Metric distances in spaces of random variables and their distributions*


### Laplace-Type Tail Inversion via Exponential Tilting and Voigt Saddlepoint Integrals

`PaperLib.Probability.CharacteristicFunction.LaplaceTailInversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/LaplaceTailInversion.lean) · 12 public theorems · 0 definitions · 873 lines

This module develops complex moment-generating-function tail inversion formulas on $\mathbb{R}$ via exponential tilting and Bochner-Fourier characteristic-function inversion, together with the Laplace-tilted uniform-logarithm identity for threshold exceedances $V - \log U \ge 0$ and the exact Gaussian-Cauchy (Voigt) integral evaluation and saddlepoint upper bounds.

**Main results**

- `PaperLib.ProbabilityTheory.integrable_exp_mul_neg_log_uniform`, `PaperLib.ProbabilityTheory.complexMGF_neg_log_uniform`: exponential integrability and explicit complex moment-generating function $(1 - (t + i\tau))^{-1}$ of $-\log U$ under the standard uniform law on $(0, 1]$ for $t < 1$.
- `PaperLib.ProbabilityTheory.charFun_tilted_eq_complexMGF`: characteristic function of the exponentially tilted probability measure $\mu_t$ expressed as $M_\mu(t + i\tau) / \int e^{tx}\, d\mu(x)$.
- `PaperLib.ProbabilityTheory.measureReal_Ici_zero_eq_re_integral_complexMGF`, `PaperLib.ProbabilityTheory.prob_sub_log_uniform_nonneg_eq`: Fourier-Laplace inversion formulas for $\mu([0, \infty))$ and for the smoothed exceedance probability $(P \otimes \mathrm{Unif}(0,1))(V - \log U \ge 0)$ along $\mathrm{Re}(z) = t \in (0, 1)$.
- `PaperLib.ProbabilityTheory.integral_exp_neg_half_mul_odd_cauchy_eq_zero`, `PaperLib.ProbabilityTheory.voigtIntegral_eq_gaussianQ`, `PaperLib.ProbabilityTheory.voigtTerm_lt_inv_sqrt`, `PaperLib.ProbabilityTheory.voigtTerm_le_inv_sqrt`, `PaperLib.ProbabilityTheory.voigtIntegral_lt_inv_sqrt`, `PaperLib.ProbabilityTheory.voigtIntegral_le_inv_sqrt`: oddness cancellation, exact evaluation of the Gaussian-Cauchy (Voigt) integral as $2\pi e^{c^2\beta/2} Q(c\sqrt{\beta})$, and Mills-ratio upper bounds by $\sqrt{2\pi} / (c\sqrt{\beta})$.
- `PaperLib.ProbabilityTheory.re_integral_gaussian_cauchy_saddlepoint_le`: saddlepoint upper bound for perturbed Gaussian-Cauchy inversion integrals on vertical lines $\mathrm{Re}(z) = t_0 \in (0, 1)$.

**Literature-linked results**

- *theorem, close match* — Exponential-tilting Fourier tail-probability inversion, uniform-logarithm exceedance identity, and Voigt saddlepoint integral bounds. (12 declarations; Daniels 1954; Ushakov 1999)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Dembo & Zeitouni 1998](https://doi.org/10.1007/978-1-4612-5320-4), *Large Deviations Techniques and Applications*; [Daniels 1954](https://doi.org/10.1214/aoms/1177728652), *Saddlepoint Approximations in Statistics*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*


### Characteristic Functions: Bochner Positivity, Moment Taylor, Lévy Inversion, and Pólya's Criterion

`PaperLib.Probability.CharacteristicFunction.LevyInversionPolya.InversionPolyaCumulant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/LevyInversionPolya/InversionPolyaCumulant.lean) · 45 public theorems · 3 definitions · 1,334 lines

Flags: 1 formalization caveat

Unified analytic foundation for characteristic functions of real Borel measures under standard Lean axioms, building on `Mathlib`, `TauCeti`, and `PaperLib.Analysis.Bochner.LevyInversion`.

**Main definitions**

- `expTaylorPoly`: the `k`-term complex exponential Taylor polynomial `∑ j < k, z^j / j!`.
- `tentFunction`: the normalized triangular Fejér/Pólya tent kernel `t ↦ max (1 - |t| / a) 0`.

**Main results**

- **Analytic, symmetry, and Hermitian/Bochner positive-definiteness API**: `charFun_zero_eq_one`, `norm_charFun_le_one`, `charFun_uniformContinuous`, `charFun_conv_mul`, `charFun_affine`, `charFun_im_eq_zero_of_symmetric`, `charFun_real_of_symmetric`, `measure_eq_of_charFun_eq`, `charFun_quadForm_eq_integral_norm_sq`, `charFun_quadForm_re_nonneg`, `charFun_positiveDefinite_hermitian`.
- **Sharp `k`-th moment Taylor expansion and second-order cumulant expansion**: `norm_exp_mul_I_sub_taylor_le_pow`, `norm_exp_mul_I_sub_taylor_le_min`, `norm_charFun_sub_taylorSum_le`, `charFun_sub_taylorSum_isBigO`, `charFun_sub_taylorSum_isLittleO`, `charFun_secondOrder_isLittleO`, `cumulant_secondOrder_isLittleO`.
- **Lévy Fourier–Stieltjes inversion and continuity-interval recovery**: `levyFourierInversion_general`, `levyFourierInversion_explicit_quotient`, `levyFourierInversion_continuityInterval`, `levyFourierInversion_continuityInterval_Ioo`, `levyFourierInversion_continuityInterval_Icc`, `levyFourierInversion_density_of_integrable_charFun`.
- **Lévy's tail truncation inequality**: `truncationTailBound_via_charFun`, `truncationTailBound_lt_via_charFun`, `truncationTailBound_radius_via_charFun`.
- **Pólya's criterion via triangular tent kernels and corollaries**: `tentFunction_autocorrelation`, `tentFunction_positiveDefinite`, `polyaEvenConvex_positiveDefinite`, `polyaEvenConvex_isCharacteristicFunction`, `polyaEvenConvex_tendsto_zero_isCharacteristicFunction`, `tentFunction_isCharacteristicFunction`, `laplace_expNegAbs_isCharacteristicFunction`.

**Literature-linked results**

- *theorem, exact match* — Bochner Hermitian positivity, sharp k-th moment Taylor and cumulant expansions, Lévy continuity/inversion formulas, and Pólya's convexity criterion. (45 declarations; Pólya 1949; Ushakov 1999)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bochner 1955](https://doi.org/10.1525/9780520345294), *Harmonic Analysis and the Theory of Probability*; [Pólya 1949](https://openalex.org/W1562638189), *Remarks on Characteristic Functions*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*


### Gaussian-Smoothed Densities, Fourier Inversion, and Characteristic-to-Covariance Stability

`PaperLib.Probability.CharacteristicFunction.Stability.Inversion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/Stability/Inversion.lean) · 29 public theorems · 6 definitions · 1,423 lines

Flags: 4 formalization caveats

This module develops quantitative Fourier-inversion and density-to-moment stability bounds for Gaussian-smoothed probability measures on `EuclideanSpace ℝ (Fin d)`:

1. **Gaussian-smoothed density (`PaperLib.ProbabilityTheory.gaussianConvPDF`)**: for `μ` finite and `Q_Z.PosDef`, `gaussianConvPDF μ Q_Z y := ∫ x, multivariateGaussianPDFReal 0 Q_Z (y - x) ∂μ` is continuous, nonnegative, uniformly bounded, integrable with mass `1` when `μ` is a probability measure, presents `μ ∗ multivariateGaussian 0 Q_Z` as a Lebesgue density, and satisfies the exact Fourier inversion formula against `charFun (μ ∗ multivariateGaussian 0 Q_Z)`.
2. **Pointwise characteristic-function-to-density stability**: `PaperLib.ProbabilityTheory.posDef_of_norm_charFun_conv_multivariateGaussian_sub_le` deduces strict positive definiteness of `Q` (with lower bound `-2 * log (exp (-lamMin / 2) + ε) > 0`) whenever `charFun (μ ∗ multivariateGaussian 0 Q_Z)` is within `ε < 1 - exp (-lamMin / 2)` of a Gaussian characteristic function, and `PaperLib.ProbabilityTheory.abs_gaussianConvPDF_sub_gaussianPDF_le` bounds `|gaussianConvPDF μ Q_Z y - multivariateGaussianPDFReal m Q y|` uniformly by `charFunToPdfBound d lamMin ε`, which vanishes at `0` and tends to `0` as `ε → 0⁺`.
3. **Pointwise density-to-$L^1$ and second-moment stability**: `PaperLib.ProbabilityTheory.lintegral_abs_pdf_sub_le` and `PaperLib.ProbabilityTheory.integral_inner_sq_mul_pdf_le` convert a uniform pointwise density bound `|p y - q y| ≤ B₁` into quantitative $L^1$ and directional second-moment bounds (`pdfToL1Bound`, `pdfToCovBound`).
4. **Uniform Gaussian-bootstrap second-moment bound**: `PaperLib.ProbabilityTheory.gaussian_secondMoment_bound_of_pointwise` bootstraps `∫ ‖y‖ ^ 2 * q y ≤ 2 * (∫ ‖y‖ ^ 2 * p y) + 1` for `B₁ ≤ gaussianBootstrapThreshold d M₂`, yielding `pdfToGaussianCovBound d (∫ ‖y‖ ^ 2 * p y) B₁` independent of `(Q, m)` and tending to `0` as `B₁ → 0⁺`.

**Main declarations**

- `PaperLib.ProbabilityTheory.gaussianConvPDF`, `PaperLib.ProbabilityTheory.gaussianConvPDF_def`, `PaperLib.ProbabilityTheory.gaussianConvPDF_nonneg`, `PaperLib.ProbabilityTheory.gaussianConvPDF_le`, `PaperLib.ProbabilityTheory.continuous_gaussianConvPDF`, `PaperLib.ProbabilityTheory.conv_multivariateGaussian_eq_withDensity`, `PaperLib.ProbabilityTheory.gaussianConvPDF_eq_integral_charFun`.
- `PaperLib.ProbabilityTheory.posDef_of_norm_charFun_conv_multivariateGaussian_sub_le`, `PaperLib.ProbabilityTheory.charFunToPdfBound`, `PaperLib.ProbabilityTheory.charFunToPdfBound_zero`, `PaperLib.ProbabilityTheory.tendsto_charFunToPdfBound_nhdsGT_zero`, `PaperLib.ProbabilityTheory.abs_gaussianConvPDF_sub_gaussianPDF_le`.
- `PaperLib.ProbabilityTheory.pdfToL1Bound`, `PaperLib.ProbabilityTheory.pdfToL1Bound_zero`, `PaperLib.ProbabilityTheory.tendsto_pdfToL1Bound_nhdsGT_zero`, `PaperLib.ProbabilityTheory.lintegral_abs_pdf_sub_le`.
- `PaperLib.ProbabilityTheory.pdfToCovBound`, `PaperLib.ProbabilityTheory.pdfToCovBound_zero`, `PaperLib.ProbabilityTheory.tendsto_pdfToCovBound_nhdsGT_zero`, `PaperLib.ProbabilityTheory.integral_inner_sq_mul_pdf_le`.
- `PaperLib.ProbabilityTheory.gaussianBootstrapThreshold`, `PaperLib.ProbabilityTheory.gaussianBootstrapThreshold_pos`, `PaperLib.ProbabilityTheory.pdfToGaussianCovBound`, `PaperLib.ProbabilityTheory.pdfToGaussianCovBound_zero`, `PaperLib.ProbabilityTheory.tendsto_pdfToGaussianCovBound_nhdsGT_zero`, `PaperLib.ProbabilityTheory.gaussian_secondMoment_bound_of_pointwise`.

**Literature-linked results**

- *theorem, close match* — Exact Gaussian-smoothed Fourier inversion and quantitative characteristic-to-density and covariance stability inequalities. (29 declarations; Ushakov 1999; Esseen 1945)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bochner 1955](https://doi.org/10.1525/9780520345294), *Harmonic Analysis and the Theory of Probability*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*; [Esseen 1945](https://doi.org/10.1007/bf02392223), *Fourier analysis of distribution functions. A mathematical study of the Laplace-Gaussian law*


### Ushakov's Characteristic-Function Bound, Gaussian Smoothing, and Continuous Logarithm Lifting

`PaperLib.Probability.CharacteristicFunction.Stability.Ushakov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/CharacteristicFunction/Stability/Ushakov.lean) · 25 public theorems · 1 definitions · 1,144 lines

This module establishes quantitative local quadratic bounds for characteristic functions of Borel probability measures on finite-dimensional Euclidean spaces, together with Gaussian-smoothed uniform upper and lower bounds, affine/subspace reduction, and continuous logarithm lifting on convex domains:

1. **Finite-dimensional coordinate norms (`EuclideanSpace.l1Norm` and extensions for `ProbabilityTheory.linftyNorm`)**: additional algebraic lemmas for `ProbabilityTheory.linftyNorm` (reused from `PaperLib.Probability.ExtremeValue.AngularDependence`), $\ell_1$/$\ell_\infty$ comparisons and sublevel convexity for `EuclideanSpace.l1Norm` (reused from `PaperLib.Optimization.SparseSphere.Basic`), $\ell_1$-ball volume, and Gaussian tail bounds.
2. **Hyperplane non-concentration and Ushakov's quadratic upper bound**: `PaperLib.ProbabilityTheory.IsHyperplaneConcentrated` characterizes Borel measures supported a.e. on a proper affine hyperplane, and `PaperLib.ProbabilityTheory.norm_charFun_le_one_sub_sq_of_not_isHyperplaneConcentrated` proves that every non-hyperplane-concentrated probability measure satisfies `‖charFun μ t‖ ≤ 1 - c * t.l1Norm ^ 2` near `0`, accompanied by positive and negative witnesses `multivariateGaussian 0 1` and `Measure.dirac 0`.
3. **Uniform bounds under Gaussian smoothing**: `PaperLib.ProbabilityTheory.exists_pos_norm_charFun_conv_multivariateGaussian_le` provides a quadratic upper bound for `‖charFun (μ ∗ multivariateGaussian 0 Q_Z) t‖` near `0` with constants depending only on `Q_Z` (independent of `μ`), and `PaperLib.ProbabilityTheory.exists_pos_le_norm_charFun_conv_multivariateGaussian` gives a uniform positive lower bound depending only on `(M, Q_Z, d)` whenever `∫ x, ‖x‖ ^ 2 ∂μ ≤ M` with finite second moment.
4. **Subspace support reduction**: `PaperLib.ProbabilityTheory.exists_submodule_charFun_reduction` decomposes `EuclideanSpace ℝ (Fin d)` into an orthogonal complement `Sᗮ` where `charFun μ t = cexp (⟪t, m⟫ * I)` (modulus `1`) and a linear subspace `S` on which `‖charFun μ t‖` satisfies a quadratic upper bound near `0` when `S ≠ ⊥`.
5. **Continuous logarithm lifting on convex sets**: `PaperLib.ProbabilityTheory.exists_continuous_cexp_eq_on_convex` lifts a continuous nonvanishing conjugate-symmetric complex function `f` with `f 0 = 1` on any convex set `s` containing `0` to a continuous logarithm `g` with `g 0 = 0`, `cexp (g t) = f t`, and `g (-t) = star (g t)`.
6. **$\ell_1$-ball volume and Gaussian tails on $\ell_1$-complements**: `PaperLib.ProbabilityTheory.volume_l1Norm_le`, `PaperLib.ProbabilityTheory.volume_real_l1Norm_le`, and `PaperLib.ProbabilityTheory.setIntegral_l1Norm_gt_exp_neg_mul_norm_sq_le`.

**Main declarations**

- `PaperLib.ProbabilityTheory.linftyNorm_zero`, `PaperLib.ProbabilityTheory.linftyNorm_neg`, `PaperLib.ProbabilityTheory.linftyNorm_eq_zero_iff`, `PaperLib.ProbabilityTheory.linftyNorm_add_le`, `PaperLib.ProbabilityTheory.linftyNorm_le_l1Norm`, `PaperLib.ProbabilityTheory.l1Norm_le_mul_linftyNorm`, `PaperLib.ProbabilityTheory.convex_l1Norm_le`, `PaperLib.ProbabilityTheory.volume_l1Norm_le`, `PaperLib.ProbabilityTheory.volume_real_l1Norm_le`, `PaperLib.ProbabilityTheory.setIntegral_l1Norm_gt_exp_neg_mul_norm_sq_le`.
- `PaperLib.ProbabilityTheory.IsHyperplaneConcentrated`, `PaperLib.ProbabilityTheory.isHyperplaneConcentrated_def`, `PaperLib.ProbabilityTheory.isHyperplaneConcentrated_iff`.
- `PaperLib.ProbabilityTheory.norm_charFun_le_one_sub_sq_of_not_isHyperplaneConcentrated_norm`, `PaperLib.ProbabilityTheory.norm_charFun_le_one_sub_sq_of_not_isHyperplaneConcentrated`, `PaperLib.ProbabilityTheory.not_isHyperplaneConcentrated_stdGaussian`, `PaperLib.ProbabilityTheory.isHyperplaneConcentrated_dirac`, `PaperLib.ProbabilityTheory.exists_not_isHyperplaneConcentrated_and_isHyperplaneConcentrated`.
- `PaperLib.ProbabilityTheory.posDef_exists_pos_quadratic_bounds`, `PaperLib.ProbabilityTheory.exists_pos_norm_charFun_conv_multivariateGaussian_le`, `PaperLib.ProbabilityTheory.exists_pos_le_norm_charFun_conv_multivariateGaussian`.
- `PaperLib.ProbabilityTheory.exists_submodule_charFun_reduction`.
- `PaperLib.ProbabilityTheory.exists_continuous_cexp_eq_on_convex`, `PaperLib.ProbabilityTheory.continuousOn_cexp_eq_unique`.

**Literature-linked results**

- *theorem, exact match* — Ushakov's local quadratic characteristic-function bounds, Gaussian-smoothed modulus bounds, and continuous logarithm lifting on convex domains. (25 declarations; Ushakov 1999; Bohman 1961)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bochner 1955](https://doi.org/10.1525/9780520345294), *Harmonic Analysis and the Theory of Probability*; [Ushakov 1999](https://doi.org/10.1515/9783110935981), *Selected Topics in Characteristic Functions*; [Bohman 1961](https://doi.org/10.1007/bf02592003), *Approximate Fourier analysis of distribution functions*


