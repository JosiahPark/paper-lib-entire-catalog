# Stochastic Airy Beta

Area `PaperLib.Probability.StochasticAiryBeta` of DeepMind's PaperLib: 9 modules, 172 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 42 | The General-β Stochastic Airy Quadratic Form and Compact-Support Orthogonal Density |
| `KellerBound` | 12 | Sz.-Nagy Interpolation and Keller's Ground-State Potential Bound on `AiryFormSpace` |
| `LeftTail` | 5 | Sharp Left-Tail Asymptotics for the Tracy--Widom `β` Distribution |
| `LeftTailLower` | 2 | Left-Tail Lower Bound and Strict Positivity of the Tracy--Widom β Distribution |
| `NoiseLaw` | 22 | Path-Law Invariance, Atomlessness, and Tracy--Widom β Law for the Stochastic Airy Operator |
| `RightTail` | 3 | Right-Tail Upper Bound and Exact Stretched-Exponential Limit for Tracy--Widom `β` |
| `RightTailLower` | 2 | Right-Tail Lower Bound and Strict Positivity of the Tracy--Widom `β` Distribution |
| `Scaling` | 59 | Spatial Rescaling, Generalized Airy Forms, and Loewner Comparison |
| `Spectrum` | 25 | General-β Stochastic Airy Spectrum and Compact-Support Courant--Fischer Characterizations |

### The General-β Stochastic Airy Quadratic Form and Compact-Support Orthogonal Density

`PaperLib.Probability.StochasticAiryBeta.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/Basic.lean) · 42 public theorems · 5 definitions · 834 lines

Constructs the compactly supported form subspace `airyCompactSubspace` (`L_c*`) and the finite-codimension `L²`-orthogonal subspaces `airyOrthSubspace h` inside `AiryFormSpace` (`L*`), proves density of `L_c* ∩ (span h)⊥` inside `L* ∩ (span h)⊥` via a continuous linear right inverse onto the finite-dimensional range of the constraint map, and develops the general-`β` stochastic Airy quadratic form `betaAiryForm β B hB` (`H_β(B)`), its compact-support integration-by-parts formula, its operator norm bound, its Gårding inequality, and its `δ`-weighted Gårding lower bound.

**Main declarations**

- `ProbabilityTheory.HasAiryCompactSupport`: predicate that `airyEval u` vanishes on `[L, ∞)` for some `L ≥ 0`.
- `ProbabilityTheory.airyDeriv_ae_zero_Ioc_of_airyEval_eq_zero`, `ProbabilityTheory.airyDeriv_ae_zero_of_airyEval_eq_zero`: vanishing of `airyEval u` on `[a, b]` or `[L, ∞)` forces `airyDeriv u = 0` almost everywhere there.
- `ProbabilityTheory.airyCompactSubspace`: submodule `L_c* ≤ AiryFormSpace` of compactly supported form elements, with density `ProbabilityTheory.dense_airyCompactSubspace`.
- `ProbabilityTheory.airyOrthSubspace`: finite-codimension submodule of `u ∈ AiryFormSpace` `L²`-orthogonal to `h : Fin r → AiryL2`.
- `ProbabilityTheory.exists_airyCompact_inter_orth_approx`, `ProbabilityTheory.closure_airyCompact_inf_airyOrthSubspace`: density of `airyCompactSubspace ⊓ airyOrthSubspace h` in `airyOrthSubspace h`.
- `ProbabilityTheory.IsAdmissibleNoise.const_mul`, `ProbabilityTheory.IsAdmissibleNoise.add_const`, `ProbabilityTheory.IsAdmissibleNoise.congr_Ici`: admissibility closure properties.
- `ProbabilityTheory.betaAiryForm`: the bounded symmetric general-`β` stochastic Airy bilinear form `H_β(B)` on `AiryFormSpace`.
- `ProbabilityTheory.betaAiryForm_apply_eq_integral`, `ProbabilityTheory.abs_betaAiryForm_apply_le`, `ProbabilityTheory.betaAiryForm_compactSupport_eq`: integral expansion, boundedness, and compact-support integration by parts for `betaAiryForm`.
- `ProbabilityTheory.betaAiryForm_garding`, `ProbabilityTheory.betaAiryForm_eq_delta_integral_add`, `ProbabilityTheory.betaAiryForm_garding_delta`, `ProbabilityTheory.le_betaAiryForm_of_garding_delta`: standard and `δ`-weighted Gårding bounds.

**Literature-linked results**

- *theorem, close match* — Proves density of compactly supported form elements inside finite-codimension L2-orthogonal subspaces of AiryFormSpace. (19 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007)
- *theorem, close match* — Establishes admissible-noise scaling, compact-support integration by parts, boundedness, and delta-weighted Garding inequalities for betaAiryForm. (23 declarations; Ramírez, Rider & Virág 2011; Krishnapur, Rider & Virág 2015)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*; [Krishnapur, Rider & Virág 2015](https://doi.org/10.1002/cpa.21573), *Universality of the Stochastic Airy Operator*


### Sz.-Nagy Interpolation and Keller's Ground-State Potential Bound on `AiryFormSpace`

`PaperLib.Probability.StochasticAiryBeta.KellerBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/KellerBound.lean) · 12 public theorems · 0 definitions · 1,007 lines

Proves the sharp one-dimensional Sz.-Nagy interpolation inequality on compact intervals for absolutely continuous functions vanishing at the endpoints, lifts it together with the pointwise supremum interpolation bound to the global Airy form space `AiryFormSpace` (`L^*`) via density of `airyCompactSubspace` (`L_c^*`), establishes Keller's `L^2` potential lower bound for negative ground-state energies of Schrödinger-type operators `-κ d²/dx² + W`, and verifies non-vacuity via an explicit compactly supported piecewise-linear test function in a constant negative square well.

**Main declarations**

- `ProbabilityTheory.integrable_airyEval_sq`, `ProbabilityTheory.integral_airyEval_sq`, `ProbabilityTheory.integral_airyDeriv_sq`: `L^2(0, ∞)` integral identities for `airyEval u` and `airyDeriv u`.
- `ProbabilityTheory.sq_le_integral_mul_integral_deriv_interval`, `ProbabilityTheory.airyEval_sq_le_norm_mul_norm_deriv`: sharp Agmon-type pointwise interpolation `u(x)^2 ≤ ‖J u‖_{L^2} ‖u'‖_{L^2}` on compact intervals and globally on `AiryFormSpace`.
- `ProbabilityTheory.sq_integral_pow_four_le_szNagy_interval`, `ProbabilityTheory.integral_pow_four_le_szNagy_interval`: sharp one-dimensional Sz.-Nagy interpolation inequality `∫_a^b v(x)^4 dx ≤ 3^{-1/2} (∫_a^b v(x)^2 dx)^{3/2} (∫_a^b v'(x)^2 dx)^{1/2}` on compact intervals.
- `ProbabilityTheory.integrable_pow_four_airyEval`, `ProbabilityTheory.continuous_integral_pow_four_airyEval`, `ProbabilityTheory.integral_pow_four_airyEval_le_szNagy`: `L^4(0, ∞)` integrability, norm continuity, and the global Sz.-Nagy inequality on `AiryFormSpace`.
- `ProbabilityTheory.keller_ground_state_potential_bound`: Keller's ground-state potential bound `(16 / 3) √κ E^{3/2} ≤ ∫_0^∞ max(-W(x), 0)^2 dx`.
- `ProbabilityTheory.exists_keller_ground_state_witness`: explicit non-vacuity witness using a compactly supported tent function and a constant negative well on `(0, 1]`.

**Literature-linked results**

- *theorem, close match* — Proves the sharp one-dimensional Sz.-Nagy L4 interpolation inequality on AiryFormSpace and Keller's L3/2-type potential bound for negative Schrodinger ground-state energies. (12 declarations; Keller 1961; Ramírez, Rider & Virág 2011)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Keller 1961](https://doi.org/10.1063/1.1703708), *Lower Bounds and Isoperimetric Inequalities for Eigenvalues of the Schrödinger Equation*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*


### Sharp Left-Tail Asymptotics for the Tracy--Widom `β` Distribution

`PaperLib.Probability.StochasticAiryBeta.LeftTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/LeftTail.lean) · 5 public theorems · 4 definitions · 1,475 lines

Establishes the matching asymptotic left-tail upper bound `(a ^ 3)⁻¹ * Real.log ((twBetaLaw β).real (Iio (-a))) ≤ -((1 / 24 : ℝ) * β) + ε` and deduces the exact cubic logarithmic limit `\lim_{a \to \infty} a^{-3} \log \mathrm{TW}_\beta((-\infty, -a)) = -\beta / 24` (together with `Iic (-a)` and `a ^ (-3 : ℝ)` variants) for every `β > 0`, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `ProbabilityTheory.eventually_inv_pow_three_mul_log_twBetaLaw_Iio_le`: asymptotic left-tail upper bound via disjoint unit-`L²` flat-top trapezoid trial functions, independent Gaussian Wiener--Airy quadratic integrals, and the Mills ratio bound.
- `ProbabilityTheory.tendsto_inv_pow_three_mul_log_twBetaLaw_Iio`, `ProbabilityTheory.tendsto_rpow_neg_three_mul_log_twBetaLaw_Iio`, `ProbabilityTheory.tendsto_inv_pow_three_mul_log_twBetaLaw_Iic`, `ProbabilityTheory.tendsto_rpow_neg_three_mul_log_twBetaLaw_Iic`: exact `-((1 / 24 : ℝ) * β)` left-tail convergence theorems.

**Literature-linked results**

- *theorem, close match* — Proves the asymptotic cubic left-tail upper bound and exact -beta / 24 logarithmic left-tail limit for the Tracy-Widom beta distribution. (5 declarations; Ramírez, Rider & Virág 2011; Tracy & Widom 1994)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*


### Left-Tail Lower Bound and Strict Positivity of the Tracy--Widom β Distribution

`PaperLib.Probability.StochasticAiryBeta.LeftTailLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/LeftTailLower.lean) · 2 public theorems · 5 definitions · 1,106 lines

Establishes strict positivity `(twBetaLaw β).real (Iio a) > 0` for all `β > 0` and `a ∈ ℝ` together with the asymptotic left-tail lower bound `-((1 / 24 : ℝ) * β) - ε ≤ (a ^ 3)⁻¹ * Real.log ((twBetaLaw β).real (Iio (-a)))` as `a → +∞`, proved via Cameron--Martin piecewise-linear shifts on `stdWienerInfinitePi` and the `δ`-weighted Gårding inequality under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `ProbabilityTheory.twBetaLaw_Iio_pos`: strict positivity `(twBetaLaw β).real (Iio a) > 0` for all `β > 0` and `a ∈ ℝ`.
- `ProbabilityTheory.eventually_le_inv_pow_three_mul_log_twBetaLaw_Iio`: asymptotic left-tail lower bound `-((1 / 24 : ℝ) * β) - ε ≤ (a ^ 3)⁻¹ * Real.log ((twBetaLaw β).real (Iio (-a)))`.

**Literature-linked results**

- *theorem, close match* — Proves strict lower-tail positivity and the matching -beta / 24 cubic logarithmic left-tail lower bound for the Tracy-Widom beta distribution. (2 declarations; Ramírez, Rider & Virág 2011; Tracy & Widom 1994)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*


### Path-Law Invariance, Atomlessness, and Tracy--Widom β Law for the Stochastic Airy Operator

`PaperLib.Probability.StochasticAiryBeta.NoiseLaw` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/NoiseLaw.lean) · 22 public theorems · 5 definitions · 1,214 lines

Flags: 1 formalization caveat

Defines the Tracy--Widom `β` probability measure `twBetaLaw β` on `ℝ` as the pushforward of `-Λ_0^β` under standard Brownian motion, proves Borel measurability and almost-sure admissibility on the canonical continuous-path Wiener space `C(ℝ≥0, ℝ)` (`canonicalWienerMeasure`), establishes full distributional invariance for arbitrary `IsBrownianReal` realizations, proves atomlessness and continuity of `cdf (twBetaLaw β)` for all `β > 0` via Brownian bridge gluing and strict ramp monotonicity, and derives the joint independent centered Gaussian law of the Wiener--Airy quadratic integrals `wienerAiryQuadIntegral` on pairwise interior-disjoint compactly supported intervals.

**Main declarations**

- `ProbabilityTheory.measurableSet_isAdmissibleNoise_nat_continuousMap`, `ProbabilityTheory.measurableSet_admissible_continuousMap`, `ProbabilityTheory.ae_admissible_canonicalWienerMeasure`: Borel admissibility on `C(ℝ≥0, ℝ)`.
- `ProbabilityTheory.measurable_airyPathEigenvalue_continuousMap_add_ramp`, `ProbabilityTheory.measurable_betaAiryPathEigenvalue_continuousMap`, `ProbabilityTheory.measurable_betaAiryPathEigenvalue_airyWienerPath`: Borel measurability of `betaAiryPathEigenvalue` on `C(ℝ≥0, ℝ)` and on `ℕ → C(unitInterval, ℝ)`.
- `ProbabilityTheory.twBetaLaw`, `ProbabilityTheory.instIsProbabilityMeasureTwBetaLaw`: the Tracy--Widom `β` law on `ℝ`.
- `ProbabilityTheory.brownianToContinuousMap`, `ProbabilityTheory.IsBrownianReal.ae_admissible`, `ProbabilityTheory.IsBrownianReal.map_path_eq_canonicalWienerMeasure`, `ProbabilityTheory.IsBrownianReal.hasLaw_betaAiryPathEigenvalue_seq`, `ProbabilityTheory.IsBrownianReal.hasLaw_neg_betaAiryPathEigenvalue_zero`: path-law invariance for general `IsBrownianReal` processes.
- `ProbabilityTheory.canonicalWienerMeasure_betaAiryPathEigenvalue_eq_zero`, `ProbabilityTheory.IsBrownianReal.measure_betaAiryPathEigenvalue_eq_zero`, `ProbabilityTheory.nullSingletonClass_twBetaLaw`, `ProbabilityTheory.continuous_cdf_twBetaLaw`: atomlessness and CDF continuity for `β > 0`.
- `ProbabilityTheory.wienerAiryQuadIntegral`, `ProbabilityTheory.betaAiryForm_compactSupport_interval_eq`, `ProbabilityTheory.IsBrownianReal.hasLaw_wienerAiryQuadIntegral_pi`: compact-interval quadratic form decomposition and joint product Gaussian law of Wiener integrals.

**Literature-linked results**

- *theorem, close match* — Establishes almost-sure Brownian noise admissibility, path-law invariance across IsBrownianReal realizations, atomlessness and CDF continuity of twBetaLaw, and independent Gaussian laws for disjoint Wiener-Airy integrals. (22 declarations; Ramírez, Rider & Virág 2011; Tracy & Widom 1994; Krishnapur, Rider & Virág 2015)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*; [Krishnapur, Rider & Virág 2015](https://doi.org/10.1002/cpa.21573), *Universality of the Stochastic Airy Operator*


### Right-Tail Upper Bound and Exact Stretched-Exponential Limit for Tracy--Widom `β`

`PaperLib.Probability.StochasticAiryBeta.RightTail` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/RightTail.lean) · 3 public theorems · 11 definitions · 1,480 lines

Establishes the matching asymptotic right-tail upper bound `a ^ (-3 / 2) * Real.log ((twBetaLaw β).real (Ioi a)) ≤ -(2 / 3 : ℝ) * β + ε` as `a → +∞` for every `β > 0`, and deduces the exact stretched-exponential logarithmic limit `\lim_{a \to \infty} a^{-3/2} \log \mathrm{TW}_\beta((a, \infty)) = -2 \beta / 3` (together with the closed-tail `Ici a` variant), under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `ProbabilityTheory.eventually_rpow_neg_three_halves_mul_log_twBetaLaw_Ioi_le`: asymptotic right-tail upper bound `a ^ (-3 / 2) * log ((twBetaLaw β).real (Ioi a)) ≤ -(2 / 3) * β + ε`.
- `ProbabilityTheory.tendsto_rpow_neg_three_halves_mul_log_twBetaLaw_Ioi`, `ProbabilityTheory.tendsto_rpow_neg_three_halves_mul_log_twBetaLaw_Ici`: exact `-(2 / 3 : ℝ) * β` right-tail convergence theorems.

**Literature-linked results**

- *theorem, close match* — Proves the asymptotic right-tail upper bound via IMS localization and Keller's bound and deduces the exact -(2 / 3) * beta stretched-exponential right-tail limit for twBetaLaw. (3 declarations; Ramírez, Rider & Virág 2011; Keller 1961; Tracy & Widom 1994)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Keller 1961](https://doi.org/10.1063/1.1703708), *Lower Bounds and Isoperimetric Inequalities for Eigenvalues of the Schrödinger Equation*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*


### Right-Tail Lower Bound and Strict Positivity of the Tracy--Widom `β` Distribution

`PaperLib.Probability.StochasticAiryBeta.RightTailLower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/RightTailLower.lean) · 2 public theorems · 6 definitions · 1,219 lines

Establishes strict positivity of the upper tail probabilities `(twBetaLaw β).real (Ioi a) > 0` for all `a : ℝ` and `β > 0`, and proves the asymptotic right-tail lower bound `-(2 / 3 : ℝ) * β - ε ≤ a ^ (-(3 : ℝ) / 2) * Real.log ((twBetaLaw β).real (Ioi a))` as `a → +∞`, under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `ProbabilityTheory.twBetaLaw_Ioi_pos`: strict positivity `(twBetaLaw β).real (Ioi a) > 0`.
- `ProbabilityTheory.eventually_le_rpow_neg_three_halves_mul_log_twBetaLaw_Ioi`: asymptotic right-tail lower bound `-(2 / 3) * β - ε ≤ a ^ (-3 / 2) * log ((twBetaLaw β).real (Ioi a))`.

**Literature-linked results**

- *theorem, close match* — Proves strict upper-tail positivity and the matching -(2 / 3) * beta stretched-exponential right-tail lower bound for twBetaLaw via shifted hyperbolic-secant trial functions. (2 declarations; Ramírez, Rider & Virág 2011; Tracy & Widom 1994)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Forrester 2010](https://doi.org/10.1515/9781400835416), *Log-Gases and Random Matrices*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Tracy & Widom 1994](https://doi.org/10.1007/bf02100489), *Level-spacing distributions and the Airy kernel*


### Spatial Rescaling, Generalized Airy Forms, and Loewner Comparison

`PaperLib.Probability.StochasticAiryBeta.Scaling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/Scaling.lean) · 59 public theorems · 8 definitions · 1,479 lines

Flags: 1 formalization caveat

Develops the deterministic generalized Airy bilinear form `generalizedAiryForm a b` (`A_{a,b}`), its positivity criteria, the spatial dilation equivalence `airySpatialDilate hs` (`(S_s f)(y) = f(y / s)`), noise admissibility under spatial rescaling (`IsAdmissibleNoise.spatialScale`), the rescaled stochastic Airy form `rescaledBetaAiryForm` (`H_β^s(B)`), its Gårding bound and pathwise scaling identity `betaAiryForm_spatialScale_eq`, its spectrum `rescaledBetaAiryEigenvalue` (`Λ_r^{β,s}(B)`) with compact-support Courant--Fischer formulas, and the Loewner difference identity `γ H_{β'}(B) - H_β^s(B) = A_{γ - s, γ - s⁻²}` yielding `(β / β')^{1/3} ≤ s ≤ (β' / β)^{1/3}` and spectral comparison.

**Public declarations** (extracted from source; the module docstring lists none)

`integrable_mul_airyEval_mul`, `generalizedAiryForm`, `generalizedAiryForm_apply`, `generalizedAiryForm_symm`, `generalizedAiryForm_zero`, `generalizedAiryForm_add`, `generalizedAiryForm_smul`, `generalizedAiryForm_sub`, `generalizedAiryForm_neg`, `abs_generalizedAiryForm_apply_le`, `generalizedAiryForm_compactSupport_eq`, `norm_airyDeriv_pos_iff`, `integral_mul_airyEval_sq_nonneg`, `integral_mul_airyEval_sq_pos_iff`, `airySpatialDilate`, `airyEval_airySpatialDilate`, `airyDeriv_airySpatialDilate_ae`, `airySpatialDilate_symm`, `airySpatialDilate_one`, `airySpatialDilate_comp_airySpatialDilate`, `inner_airyDeriv_airySpatialDilate`, `norm_airyDeriv_airySpatialDilate_sq`, `inner_airyFormInclusion_airySpatialDilate`, `norm_airyFormInclusion_airySpatialDilate_sq`, `airySpatialDilate_mem_airyCompactSubspace`, `airySpatialDilate_mem_airyCompactSubspace_iff`, `generalizedAiryForm_airySpatialDilate`, `generalizedAiryForm_nonneg_iff`, `generalizedAiryForm_pos_iff`, `IsAdmissibleNoise.spatialScale`, `rescaledBetaAiryForm`, `rescaledBetaAiryForm_def`, `rescaledBetaAiryForm_apply_eq_integral`, `integrable_rescaledBetaAiryForm_integrand`, `rescaledBetaAiryForm_symm`, `rescaledBetaAiryForm_congr_Ici`, `rescaledBetaAiryForm_congr_C`, `rescaledBetaAiryForm_add_const`, `rescaledBetaAiryForm_compactSupport_eq`, `rescaledBetaAiryForm_garding` …

**Literature-linked results**

- *theorem, close match* — Proves positivity criteria for generalized Airy forms and isometric/scaling identities for airySpatialDilate. (27 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007)
- *theorem, close match* — Establishes Garding bounds, compact-support Courant-Fischer characterizations, and Loewner form and eigenvalue comparison across Dyson indices beta. (32 declarations; Ramírez, Rider & Virág 2011; Krishnapur, Rider & Virág 2015)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Tao 2012](https://doi.org/10.1090/gsm/132), *Topics in Random Matrix Theory*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*; [Krishnapur, Rider & Virág 2015](https://doi.org/10.1002/cpa.21573), *Universality of the Stochastic Airy Operator*


### General-β Stochastic Airy Spectrum and Compact-Support Courant--Fischer Characterizations

`PaperLib.Probability.StochasticAiryBeta.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiryBeta/Spectrum.lean) · 25 public theorems · 2 definitions · 774 lines

Flags: 1 formalization caveat

Defines the ordered discrete variational spectrum `betaAiryEigenvalue β B hB` (`Λ_r^β(B)`) and the totalized pathwise eigenvalue functional `betaAiryPathEigenvalue β B` for the general-`β` stochastic Airy quadratic form `betaAiryForm β B hB`, establishes spectral monotonicity, divergence to `+∞`, translation invariance under `B ↦ B + c₀`, orthonormal eigenbasis existence, and proves the ground-state Rayleigh bounds together with the compact-support min-max and max-min Courant--Fischer variational characterizations over `airyCompactSubspace` (`L_c*`) and `airyCompactSubspace ⊓ airyOrthSubspace h`.

**Main declarations**

- `ProbabilityTheory.betaAiryEigenvalue`: `r`-th (`0`-indexed) variational eigenvalue `Λ_r^β(B)` of `betaAiryForm β B hB`.
- `ProbabilityTheory.betaAiryPathEigenvalue`: totalized pathwise `r`-th eigenvalue agreeing with `betaAiryEigenvalue` on admissible paths and returning `0` otherwise.
- `ProbabilityTheory.betaAiryEigenvalue_mono`, `ProbabilityTheory.betaAiryEigenvalue_tendsto_atTop`, `ProbabilityTheory.betaAiryEigenvalue_le_of_form_le`, `ProbabilityTheory.exists_betaAiryEigenbasis`: spectral ordering, divergence, form comparison, and orthonormal eigenbasis existence.
- `ProbabilityTheory.betaAiryEigenvalue_add_const`, `ProbabilityTheory.betaAiryPathEigenvalue_add_const`: invariance under `B ↦ B + c₀`.
- `ProbabilityTheory.betaAiryEigenvalue_zero_le_rayleigh`, `ProbabilityTheory.betaAiryEigenvalue_zero_le_of_norm_eq_one`, `ProbabilityTheory.betaAiryEigenvalue_zero_eq_csInf`, `ProbabilityTheory.betaAiryEigenvalue_zero_eq_csInf_compactSupport`, `ProbabilityTheory.betaAiryEigenvalue_zero_eq_csInf_compactSupport_norm_eq_one`: ground-state variational bounds and infimum formulas.
- `ProbabilityTheory.bddBelow_betaAiryForm_rayleigh`, `ProbabilityTheory.nonempty_airyCompactSubspace_ne_zero`, `ProbabilityTheory.nonempty_airyCompact_inter_orth_ne_zero`: boundedness and nonemptiness witnesses for Rayleigh quotient sets.
- `ProbabilityTheory.betaAiryEigenvalue_eq_csInf_compactSupport_finrank`, `ProbabilityTheory.betaAiryEigenvalue_eq_csSup_compactSupport_orth`: compact-support min-max and max-min Courant--Fischer characterizations of `Λ_r^β(B)`.

**Literature-linked results**

- *theorem, close match* — Proves spectral monotonicity, divergence to infinity, additive-constant noise invariance, orthonormal eigenbasis existence, and compact-support min-max and max-min Courant-Fischer characterizations. (25 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*


