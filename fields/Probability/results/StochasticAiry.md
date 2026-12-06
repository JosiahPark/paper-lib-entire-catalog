# Stochastic Airy

Area `PaperLib.Probability.StochasticAiry` of DeepMind's PaperLib: 17 modules, 363 public theorems, 109 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BilinearForm` | 17 | Pathwise Stochastic Airy Bilinear Form and Gårding Coercivity |
| `BoundaryLocalTime` | 1 | Exponential Moments of the Origin Boundary Local Time |
| `ChenSelfIntersection` | 6 | Chen's Gaussian Tail Bound for Unit Brownian Self-Intersection Local Time |
| `FeynmanKacTrace` | 6 | Feynman–Kac Trace Formula and Dirichlet Trace Variance Limit for the Stochastic Airy Operator |
| `FormAgreement` | 1 | Agreement Between Pathwise Stochastic Airy Bilinear Form and White Noise Quadratic Form |
| `FormCompactness` | 28 | Pointwise Evaluation, Boundary Trace, Injectivity, and Rellich Compactness on `SAOFormDomain` |
| `FormDomain` | 51 | Weighted Sobolev–Airy Form Domain on the Half-Line |
| `LocalTime` | 47 | Occupation Local Times, Range-Support Intersection, and Pathwise `L²` Bounds |
| `LocalTimeBounds` | 4 | Occupation-Time Identity and Midpoint `h`-Transform `L²` Inequality |
| `LocalTimeConvergence` | 11 | Almost-Sure `L²` Local-Time Convergence for Reflected Bridges and Unreflected Paths |
| `LocalTimeMeasurability` | 16 | Joint Measurability of Reflected Bridge Local Times and Self-Intersection Energy |
| `Operator` | 48 | Stochastic Airy Operator: Self-Adjoint Realization and Variational Spectrum |
| `ReflectedBridge` | 43 | Reflected Brownian Heat Kernel, Continuous Modification, and Endpoint-Mixture Bridge |
| `ReflectedCoupling` | 3 | Midpoint Markov Factorization and Désiré André Reflection Bound for Reflected Brownian Bridges |
| `SlowOscillation` | 12 | Slow Rational Oscillation of Brownian Sample Paths |
| `Tolerance` | 24 | Ghosh–Peres Regular Conditional Tolerance of Random Counting Measures |
| `WhiteNoise` | 45 | Scaled Real White Noise on `(0, ∞)` and Dyadic Wiener–Itô Construction |

### Pathwise Stochastic Airy Bilinear Form and Gårding Coercivity

`PaperLib.Probability.StochasticAiry.BilinearForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/BilinearForm.lean) · 17 public theorems · 8 definitions · 1,270 lines

Flags: 1 formalization caveat

Constructs the pathwise integration-by-parts noise form `saoNoiseForm` and the symmetric continuous stochastic Airy bilinear form `saoBilinearForm β w W ω : SAOFormDomain w →L[ℝ] SAOFormDomain w →L[ℝ] ℝ`, proves pathwise Gårding coercivity `exists_garding_saoBilinearForm`, establishes Borel measurability (`measurable_saoBilinearForm`) and continuity congruence (`saoBilinearForm_congr_cont`), and proves the finite-interval integration-by-parts formula `saoNoiseForm_saoEmbedCore_eq_neg_integral` on the smooth compactly supported core `saoFormCore w`.

**Main declarations**

- `ProbabilityTheory.saoNoiseForm`, `ProbabilityTheory.saoNoiseForm_symm`, `ProbabilityTheory.saoNoiseForm_zero_left`, `ProbabilityTheory.saoNoiseForm_zero_right`, `ProbabilityTheory.saoNoiseForm_zero_process`, `ProbabilityTheory.saoNoiseForm_add_left`, `ProbabilityTheory.saoNoiseForm_smul_left`, `ProbabilityTheory.abs_saoNoiseForm_le`: pathwise integration-by-parts noise form and its bilinearity, symmetry, and boundedness.
- `ProbabilityTheory.saoBilinearForm`, `ProbabilityTheory.saoBilinearForm_apply`, `ProbabilityTheory.saoBilinearForm_apply_coe`, `ProbabilityTheory.saoBilinearForm_apply_top`, `ProbabilityTheory.saoBilinearForm_symm`, `ProbabilityTheory.saoBilinearForm_zero_process`: continuous symmetric stochastic Airy bilinear form on `SAOFormDomain w`.
- `ProbabilityTheory.exists_garding_saoBilinearForm`: pathwise Gårding coercivity `‖u‖ ^ 2 / 2 ≤ saoBilinearForm β w W ω u u + γ * ‖saoToL2 w u‖ ^ 2`.
- `ProbabilityTheory.measurable_saoBilinearForm`, `ProbabilityTheory.saoBilinearForm_congr_cont`: Borel measurability when evaluations `W s` are measurable and congruence for continuous paths.
- `ProbabilityTheory.saoNoiseForm_saoEmbedCore_eq_neg_integral`: exact integration-by-parts evaluation on `saoFormCore w`.

**Literature-linked results**

- *theorem, close match* — Proves symmetry, boundedness, pathwise Garding coercivity, Borel measurability, and core integration-by-parts agreement for saoBilinearForm. (17 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007; Gorin & Shkolnikov 2018)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*


### Exponential Moments of the Origin Boundary Local Time

`PaperLib.Probability.StochasticAiry.BoundaryLocalTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/BoundaryLocalTime.lean) · 1 public theorems · 6 definitions · 1,272 lines

Establishes the uniform-in-space exponential moment bound for the origin boundary local time `originBoundaryLocalTime t x B` of a diagonal reflected Brownian bridge `X_t^{x,x}` (`[GL0, Lem. 5.6]`): for every `α : ℝ`, there exist `C_b > 0` and `c_b > 0` such that for all `t > 0` and `x > 0`, `ω ↦ exp (α * originBoundaryLocalTime t x B ω)` is integrable under `reflectedBridgeMeasure P_B` with expectation at most `C_b * exp (c_b * (√t + t))`.

**Main declarations**

- `ProbabilityTheory.integral_exp_originBoundaryLocalTime_le`.

**Literature-linked results**

- *theorem, close match* — Establishes the uniform-in-space exponential moment bound for the origin boundary local time of a diagonal reflected Brownian bridge. (1 declaration; Gaudreau Lamarre 2021; Gorin & Shkolnikov 2018)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Gaudreau Lamarre 2021](https://doi.org/10.1214/21-ejp654), *Semigroups for one-dimensional Schrödinger operators with multiplicative Gaussian noise*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*


### Chen's Gaussian Tail Bound for Unit Brownian Self-Intersection Local Time

`PaperLib.Probability.StochasticAiry.ChenSelfIntersection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/ChenSelfIntersection.lean) · 6 public theorems · 6 definitions · 1,474 lines

Establishes Chen's Gaussian tail decay and exponential-square integrability for the unit-time Brownian self-intersection local time `unitBrownianSelfInter B` (`P_B`-measurable Brownian motion `B`):

1. Uniform-in-`n` `k`-th moment bounds for mollified `L²(ℝ)` occupation energies via Gaussian Fourier representation, Fubini–Tonelli over Brownian increments, upper-triangular Gaussian peel-off, simplex Beta integrals, and Stirling-free factorial bounds.
2. Passage to `n → ∞` at `τ = 1` via almost-sure `L²(ℝ)` convergence and Fatou's lemma for `unitBrownianSelfInter B`, plus power-series Tonelli and Markov's inequality for the tail.

**Main declarations**

- `ProbabilityTheory.integrable_unrefrMollifiedOcc_normSq_pow`, `ProbabilityTheory.integral_unrefrMollifiedOcc_normSq_pow_le`: `L^k` integrability and uniform-in-`n` `k`-th moment bound for mollified occupation `L²` energies.
- `ProbabilityTheory.integrable_pow_unitBrownianSelfInter`, `ProbabilityTheory.integral_unitBrownianSelfInter_pow_le`: `k`-th moment integrability and `(8 : ℝ) ^ k * Real.sqrt (k.factorial : ℝ)` bound for `unitBrownianSelfInter B`.
- `ProbabilityTheory.integrable_exp_sq_unitBrownianSelfInter`, `ProbabilityTheory.chen_tail_unitBrownianSelfInter`: `Integrable (exp (c * L₀²)) P_B` and `P_B.real {ω | r < unitBrownianSelfInter B ω} ≤ C * Real.exp (-c * r ^ 2)`.

**Literature-linked results**

- *theorem, close match* — Proves uniform k-th moment bounds for mollified occupation L2 energies together with exponential-square integrability and Gaussian tail decay for unit Brownian self-intersection local time. (6 declarations; Bass & Chen 2004; Chen & Li 2003; König & Mörters 2002)

**Sources**: [Chen 2010](https://doi.org/10.1090/surv/157), *Random Walk Intersections: Large Deviations and Related Topics*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Bass & Chen 2004](https://doi.org/10.1214/009117904000000504), *Self-intersection local time: Critical exponent, large deviations, and laws of the iterated logarithm*; [Chen & Li 2003](https://doi.org/10.1007/s00440-003-0298-7), *Large and moderate deviations for intersection local times*; [König & Mörters 2002](https://doi.org/10.1214/aop/1039548368), *Brownian intersection local times: Upper tail asymptotics and thick points*


### Feynman–Kac Trace Formula and Dirichlet Trace Variance Limit for the Stochastic Airy Operator

`PaperLib.Probability.StochasticAiry.FeynmanKacTrace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/FeynmanKacTrace.lean) · 6 public theorems · 0 definitions · 236 lines

Flags: **1 megatheorem** (stated, not proved) · 3 results depend on megatheorems

Provides the Feynman–Kac semigroup trace identity (`feynmanKac_saoSemigroupTrace`, after Gorin–Shkolnikov 2018, Gaudreau Lamarre–Shkolnikov 2019, and Gaudreau Lamarre 2021) and deduces from it the `β = 2` Dirichlet trace variance limit (`tendsto_variance_saoSemigroupTrace_dirichlet`, after Gaudreau Lamarre–Ghosal–Liao 2020) for `saoSemigroupTrace β w W`, together with standard-Lean-axioms base-case positivity and sharpness results. Note that under the Robin boundary condition `f'(0) = w₀ f(0)` (`w = (w₀ : ℝ)`), the quadratic form boundary term is `+w₀ φ(0)²` and the Feynman–Kac killing factor is `exp(-w₀ 𝔏_t^0(X_t^{x,x}))`, matching Tanaka's normalization `(1 / (2ε)) ∫ 1_{[0, ε)}`.

**Megatheorems (literature results taken as axioms)**

- `feynmanKac_saoSemigroupTrace` — Feynman–Kac Formula for the Stochastic Airy Semigroup Trace [Gorin & Shkolnikov 2018; Gaudreau Lamarre & Shkolnikov 2019; Gaudreau Lamarre 2021]

**Main declarations**

- `ProbabilityTheory.saoEigenval_const_zero_pos`: strict positivity of all eigenvalues of the deterministic Airy operator (`W = 0`) for Dirichlet (`w = ⊤`) and nonnegative Robin (`0 ≤ w₀`) boundary conditions (standard Lean axioms).
- `ProbabilityTheory.saoSemigroupTrace_zero_of_nonpos`: vanishing of `saoSemigroupTrace` for nonpositive time `t ≤ 0` (standard Lean axioms).
- `ProbabilityTheory.not_tendsto_variance_saoSemigroupTrace_const_zero`: sharpness of the noise hypothesis in the `β = 2` Dirichlet trace variance limit (`W = 0` gives variance `0`) (standard Lean axioms).
- `ProbabilityTheory.feynmanKac_saoSemigroupTrace`: `megatheorem` giving the reflected Brownian-bridge Feynman–Kac identity for `saoSemigroupTrace β w W (t / 2)`.
- `ProbabilityTheory.feynmanKac_saoSemigroupTrace_of_isBrownianReal`: `@[megatheorem_corollary]` removing the marginal measurability hypothesis on `W` via continuous measurable modification.
- `ProbabilityTheory.tendsto_variance_saoSemigroupTrace_dirichlet`: `@[megatheorem_corollary]` deducing `Var[Tr(exp(-t H_{2, ∞}))] → (4 * π)⁻¹` as `t → 0+` from `feynmanKac_saoSemigroupTrace`.
- `ProbabilityTheory.tendsto_variance_saoSemigroupTrace_dirichlet_of_isBrownianReal`: `@[megatheorem_corollary]` removing the marginal measurability hypothesis on `W`.

**Literature-linked results**

- *theorem, exact match* — Axiomatizes the reflected-Brownian-bridge Feynman-Kac trace formula for the stochastic Airy heat semigroup under Dirichlet and Robin boundary conditions. (1 declaration; Gorin & Shkolnikov 2018; Gaudreau Lamarre & Shkolnikov 2019; Gaudreau Lamarre 2021)
- *theorem, close match* — Deduces the Feynman-Kac semigroup trace identity for general IsBrownianReal processes without marginal Borel measurability by passing to a continuous measurable modification. (1 declaration; Gorin & Shkolnikov 2018; Gaudreau Lamarre & Shkolnikov 2019; Gaudreau Lamarre 2021)
- *theorem, exact match* — Deduces the small-time limit 1 / (4 * pi) of the variance of the beta = 2 Dirichlet stochastic Airy semigroup trace from the Feynman-Kac trace formula. (1 declaration; Gaudreau Lamarre, Ghosal & Liao 2020; Gorin & Shkolnikov 2018)
- *theorem, close match* — Extends the beta = 2 Dirichlet semigroup trace variance limit to general IsBrownianReal processes without marginal measurability assumptions. (1 declaration; Gaudreau Lamarre, Ghosal & Liao 2020; Gorin & Shkolnikov 2018)
- *theorem, close match* — Proves deterministic zero-noise eigenvalue positivity, nonpositive-time trace vanishing, and zero-noise sharpness of the Dirichlet trace variance limit. (3 declarations; Ramírez, Rider & Virág 2011; Gorin & Shkolnikov 2018)

**Sources**: [Simon 2004](https://doi.org/10.1090/chel/351), *Functional Integration and Quantum Physics*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*; [Gaudreau Lamarre & Shkolnikov 2019](https://doi.org/10.1214/18-aihp923), *Edge of spiked beta ensembles, stochastic Airy semigroups and reflected Brownian motions*; [Gaudreau Lamarre 2021](https://doi.org/10.1214/21-ejp654), *Semigroups for one-dimensional Schrödinger operators with multiplicative Gaussian noise*; [Gaudreau Lamarre, Ghosal & Liao 2020](https://doi.org/10.1007/s00023-020-00921-5), *Spectral Rigidity of Random Schrödinger Operators via Feynman-Kac Formulas*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*


### Agreement Between Pathwise Stochastic Airy Bilinear Form and White Noise Quadratic Form

`PaperLib.Probability.StochasticAiry.FormAgreement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/FormAgreement.lean) · 1 public theorems · 0 definitions · 480 lines

Connects the pathwise integration-by-parts bilinear form `saoBilinearForm β w W ω` with the dyadic Wiener–Itô scaled white noise quadratic form `saoQuadraticForm w (saoWhiteNoise β W)` on the smooth compactly supported core `saoFormCore w`: for every standard real Brownian motion `W`, `saoBilinearForm β w W ω (saoEmbedCore w φ hφ) (saoEmbedCore w φ hφ) = saoQuadraticForm w (saoWhiteNoise β W) φ ω` almost surely.

**Main declarations**

- `ProbabilityTheory.ae_saoBilinearForm_saoEmbedCore_eq_saoQuadraticForm`: almost-sure agreement between the pathwise bilinear form `saoBilinearForm β w W ω` and `saoQuadraticForm w (saoWhiteNoise β W) φ ω` on `saoFormCore w`.

**Literature-linked results**

- *theorem, close match* — Proves almost-sure agreement on the smooth compactly supported core between the pathwise integration-by-parts stochastic Airy bilinear form and the dyadic white-noise quadratic form. (1 declaration; Ramírez, Rider & Virág 2011; Gorin & Shkolnikov 2018)

**Sources**: [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*


### Pointwise Evaluation, Boundary Trace, Injectivity, and Rellich Compactness on `SAOFormDomain`

`PaperLib.Probability.StochasticAiry.FormCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/FormCompactness.lean) · 28 public theorems · 4 definitions · 845 lines

Flags: 2 formalization caveats

Establishes continuous `1/2`-Hölder pointwise evaluation `saoEval w`, continuous boundary trace `saoTraceZero w` at the origin, injectivity `saoToL2_injective`, unit-interval trace bounds, and Rellich compactness `isCompactOperator_saoToL2` of the inclusion `SAOFormDomain w →L[ℝ] L²((0, ∞))`.

**Main declarations**

- `ProbabilityTheory.saoTraceZero`, `ProbabilityTheory.saoTraceZero_saoEmbedCore`, `ProbabilityTheory.saoTraceZero_top`: continuous boundary trace at `0` vanishing at `w = ⊤`.
- `ProbabilityTheory.saoEval`, `ProbabilityTheory.saoEvalCLM`, `ProbabilityTheory.continuous_saoEval`, `ProbabilityTheory.saoToL2_ae_eq_saoEval`: continuous pointwise representative on `[0, ∞)` agreeing almost everywhere with `saoToL2 w u`.
- `ProbabilityTheory.abs_saoEval_sub_le`, `ProbabilityTheory.sq_saoEval_le`, `ProbabilityTheory.sq_saoTraceZero_le_scaled`, `ProbabilityTheory.sq_saoEval_add_one_le`, `ProbabilityTheory.sqrt_mul_sq_saoEval_add_one_le`, `ProbabilityTheory.setIntegral_Ioi_saoToL2_sq_le`: Sobolev–Hölder, boundary, unit-interval, and confining tail estimates.
- `ProbabilityTheory.saoToL2_injective`, `ProbabilityTheory.isCompactOperator_saoToL2`: injectivity and Rellich compactness of `saoToL2 w`.

**Literature-linked results**

- *theorem, close match* — Proves 1/2-Holder continuity, origin trace bounds, confining tail decay, L2 injectivity, and Rellich compactness of the SAOFormDomain inclusion. (28 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Davies 1989](https://doi.org/10.1017/cbo9780511566158), *Heat Kernels and Spectral Theory*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*


### Weighted Sobolev–Airy Form Domain on the Half-Line

`PaperLib.Probability.StochasticAiry.FormDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/FormDomain.lean) · 51 public theorems · 19 definitions · 698 lines

Constructs the weighted Sobolev–Airy Hilbert form domain `SAOFormDomain w` on the open positive half-line `(0, ∞)` for both Robin (`w = (w₀ : ℝ)`) and Dirichlet (`w = ⊤`) boundary conditions, together with its smooth compactly supported form core `saoFormCore w`, coordinate projections, and dense `L²((0, ∞))` embedding `denseRange_saoToL2`.

**Main declarations**

- `ProbabilityTheory.saoHalfLineMeasure`, `ProbabilityTheory.SAOHalfLineL2`, `ProbabilityTheory.airyPotential`: Lebesgue measure on `(0, ∞)`, `L²((0, ∞))`, and `V(x) = x`.
- `ProbabilityTheory.halfLineInner`, `ProbabilityTheory.halfLineL2NormSq`, `ProbabilityTheory.halfLineL2Norm`, `ProbabilityTheory.saoStarNormSq`: half-line `L²` inner product, `L²` norm, and weighted Sobolev–Airy norm `‖·‖_*²`, with `ProbabilityTheory.abs_halfLineInner_le_mul_halfLineL2Norm` and `ProbabilityTheory.halfLineL2NormSq_add`.
- `ProbabilityTheory.saoFormCore`: smooth (`C^∞`) compactly supported form core.
- `ProbabilityTheory.StarJetHalfLine`, `ProbabilityTheory.SAOFormDomain`, `ProbabilityTheory.saoEmbedCore`, `ProbabilityTheory.saoToL2`, `ProbabilityTheory.saoDerivL2`, `ProbabilityTheory.saoSqrtWeightL2`: jet space, form domain, and coordinate projections.
- `ProbabilityTheory.denseRange_saoToL2`: density of `saoToL2 w` in `L²((0, ∞))`.

**Literature-linked results**

- *theorem, close match* — Establishes Hilbert-space norm identities, core closure properties, contractive coordinate projections, and density of SAOFormDomain in L2((0, infinity)). (51 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007; Gorin & Shkolnikov 2018)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Fukushima, Oshima & Takeda 2011](https://doi.org/10.1515/9783110218091), *Dirichlet Forms and Symmetric Markov Processes*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*


### Occupation Local Times, Range-Support Intersection, and Pathwise `L²` Bounds

`PaperLib.Probability.StochasticAiry.LocalTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/LocalTime.lean) · 47 public theorems · 11 definitions · 889 lines

Flags: 3 formalization caveats

Constructs the dyadic-power mollified and limiting interior occupation local time `reflectedLocalTime`, the unit Brownian self-intersection functional `unitBrownianSelfInter`, the origin boundary local time `originBoundaryLocalTime`, and the Robin–Dirichlet boundary killing weight `boundaryKillWeight` for reflected Brownian bridges on `(0, ∞)`. Establishes Borel measurability on `SAOHalfLineL2`, pathwise `L²` integrability of the mollified and limiting local times, and range-support intersection via the intermediate value theorem. (Joint measurability, almost-sure `L²` convergence, Chen's sub-Gaussian tail, midpoint `h`-transform, and boundary exponential moments are developed in `LocalTimeMeasurability`, `LocalTimeConvergence`, `ChenSelfIntersection`, and `LocalTimeBounds`.)

**Main declarations**

- `ProbabilityTheory.localTimeScale`, `ProbabilityTheory.reflectedMollifiedOcc`, `ProbabilityTheory.pathReflectedLocalTime`, `ProbabilityTheory.reflectedLocalTimeEndpoints`, `ProbabilityTheory.reflectedLocalTime`: reflected-kernel mollified and limiting local times.
- `ProbabilityTheory.unrefrMollifiedOcc`, `ProbabilityTheory.pathUnrefrLocalTime`, `ProbabilityTheory.unitBrownianSelfInter`: unreflected mollified local time and unit Brownian self-intersection functional `L₀`.
- `ProbabilityTheory.pathOriginBoundaryLocalTime`, `ProbabilityTheory.originBoundaryLocalTime`, `ProbabilityTheory.boundaryKillWeight`: origin boundary local time and Robin–Dirichlet weight.
- `ProbabilityTheory.integral_brownianHeatKernel_mul_eq`, `ProbabilityTheory.memLp_reflectedMollifiedOcc`, `ProbabilityTheory.memLp_reflectedLocalTime`, `ProbabilityTheory.memLp_pathUnrefrLocalTime`, `ProbabilityTheory.exists_mem_Icc_eq_of_halfLineInner_reflectedLocalTime_ne_zero`: heat-kernel convolution, pathwise `L²` membership, and range-support overlap theorem.

**Literature-linked results**

- *theorem, close match* — Proves nonnegativity, L2 integrability of mollified and limiting occupation local times, and path-range support properties. (47 declarations; Gorin & Shkolnikov 2018; Bass & Chen 2004)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*; [Bass & Chen 2004](https://doi.org/10.1214/009117904000000504), *Self-intersection local time: Critical exponent, large deviations, and laws of the iterated logarithm*


### Occupation-Time Identity and Midpoint `h`-Transform `L²` Inequality

`PaperLib.Probability.StochasticAiry.LocalTimeBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/LocalTimeBounds.lean) · 4 public theorems · 5 definitions · 1,213 lines

Establishes the two reflected-local-time identities and moment comparison inequalities needed for the Feynman–Kac covariance analysis of the stochastic Airy operator (origin boundary local-time exponential moments are developed in `BoundaryLocalTime`):

1. **Occupation-time identity**: `halfLineInner_pathReflectedLocalTime_airyPotential_of_tendsto` and `ae_halfLineInner_reflectedLocalTime_airyPotential`, proving that for diagonal reflected Brownian bridges `X_t^{x,x}`, `⟨L_t(X_t^{x,x}), V⟩_{L²((0, ∞))} = ∫₀ᵗ X_t^{x,x}(s) ds` almost surely, where `V(a) = a` is `airyPotential`.
2. **Midpoint `h`-transform `L²` inequality**: `lintegral_halfLineL2NormSq_reflectedLocalTime_le_of_lowerSemicontinuous` and `lintegral_halfLineL2NormSq_reflectedLocalTime_le`, dominating `𝔼[Φ(‖L_t(X_t^{x,x})‖₂²)]` for monotone lower semicontinuous (or continuous) `Φ : ℝ → ℝ≥0∞` by `4√2 · 𝔼[Φ(8 (t / 2)^{3/2} L₀)]` via midpoint Markov factorization, spatial unconditioning, Brownian scaling, and heat-kernel `L²` contraction.

**Main declarations**

- `ProbabilityTheory.halfLineInner_pathReflectedLocalTime_airyPotential_of_tendsto`, `ProbabilityTheory.ae_halfLineInner_reflectedLocalTime_airyPotential`.
- `ProbabilityTheory.lintegral_halfLineL2NormSq_reflectedLocalTime_le_of_lowerSemicontinuous`, `ProbabilityTheory.lintegral_halfLineL2NormSq_reflectedLocalTime_le`.

**Literature-linked results**

- *theorem, close match* — Proves the Airy-potential occupation-time identity and midpoint h-transform L2 norm comparison inequality for diagonal reflected Brownian bridge local times. (4 declarations; Gorin & Shkolnikov 2018; Bass & Chen 2004)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Simon 2004](https://doi.org/10.1090/chel/351), *Functional Integration and Quantum Physics*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*; [Bass & Chen 2004](https://doi.org/10.1214/009117904000000504), *Self-intersection local time: Critical exponent, large deviations, and laws of the iterated logarithm*


### Almost-Sure `L²` Local-Time Convergence for Reflected Bridges and Unreflected Paths

`PaperLib.Probability.StochasticAiry.LocalTimeConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/LocalTimeConvergence.lean) · 11 public theorems · 4 definitions · 1,431 lines

Establishes the quantitative `O(4⁻ⁿ)` `L²(ℝ)`-Cauchy increment bound for mollified unreflected Brownian occupation densities and proves almost-sure `L²` convergence of `unrefrMollifiedOcc` to `pathUnrefrLocalTime` and (via spatial unconditioning and midpoint Markov factorization) of `reflectedMollifiedOcc` to `reflectedLocalTime`.

**Main declarations**

- `ProbabilityTheory.integral_brownianHeatKernel_sub_isBrownianReal`, `ProbabilityTheory.integral_unrefrMollifiedOcc_mul_eq`, `ProbabilityTheory.integral_unrefrMollifiedOcc_sub_sq_le`, `ProbabilityTheory.ae_summable_unrefrMollifiedOcc_norm`, `ProbabilityTheory.ae_summable_unrefrMollifiedOcc_add_norm`, `ProbabilityTheory.tendsto_unrefrMollifiedOcc_path_L2`, `ProbabilityTheory.tendsto_unrefrMollifiedOcc_L2_ae`, `ProbabilityTheory.tendsto_unrefrMollifiedOcc_add_L2_ae`, `ProbabilityTheory.tendsto_reflectedMollifiedOcc_path_L2`, `ProbabilityTheory.ae_summable_reflectedMollifiedOcc`, `ProbabilityTheory.tendsto_reflectedMollifiedOcc_L2_ae`.

**Literature-linked results**

- *theorem, close match* — Establishes geometric L2-Cauchy increment decay and almost-sure L2 convergence for unreflected and reflected Brownian bridge mollified occupation local times. (11 declarations; Gorin & Shkolnikov 2018; Bass & Chen 2004)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Chen 2010](https://doi.org/10.1090/surv/157), *Random Walk Intersections: Large Deviations and Related Topics*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*; [Bass & Chen 2004](https://doi.org/10.1214/009117904000000504), *Self-intersection local time: Critical exponent, large deviations, and laws of the iterated logarithm*


### Joint Measurability of Reflected Bridge Local Times and Self-Intersection Energy

`PaperLib.Probability.StochasticAiry.LocalTimeMeasurability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/LocalTimeMeasurability.lean) · 16 public theorems · 1 definitions · 628 lines

Establishes joint Borel measurability for the pathwise local-time constructions in `PaperLib.Probability.StochasticAiry.LocalTime`:

1. Measurability of pathwise range intervals and `L²`-norm differences on countable rational clamps.
2. Joint Borel measurability of `reflectedLocalTimeEndpoints t x y B`, `reflectedLocalTime t x B`, and `fun q : ℝ × (Ω_B × ℝ) × ℝ ↦ reflectedLocalTime t q.1 B q.2.1 q.2.2`, together with Borel measurability into `SAOHalfLineL2` (`measurable_reflectedLocalTime_toLp`, `measurable_reflectedLocalTime_toLp_joint`).
3. Measurability of `halfLineL2NormSq (reflectedLocalTime t x B ω)` and `halfLineInner` pairings against the Airy potential `airyPotential` and between two independent reflected local times.
4. Borel measurability of `originBoundaryLocalTime` (including jointly in `(x, ω)`), `pathUnrefrLocalTime`, and `unitBrownianSelfInter`.

**Main declarations**

- `ProbabilityTheory.measurable_uncurry_reflectedLocalTimeEndpoints`, `ProbabilityTheory.measurable_uncurry_reflectedLocalTime`, `ProbabilityTheory.measurable_reflectedLocalTime_prod`, `ProbabilityTheory.measurable_reflectedLocalTime_joint`, `ProbabilityTheory.measurable_reflectedLocalTime_toLp`, `ProbabilityTheory.stronglyMeasurable_reflectedLocalTime_toLp`, `ProbabilityTheory.measurable_reflectedLocalTime_toLp_joint`, `ProbabilityTheory.stronglyMeasurable_reflectedLocalTime_toLp_joint`.
- `ProbabilityTheory.measurable_halfLineL2NormSq_reflectedLocalTime`, `ProbabilityTheory.measurable_halfLineInner_reflectedLocalTime_airyPotential`, `ProbabilityTheory.measurable_halfLineInner_reflectedLocalTime_prod`, `ProbabilityTheory.measurable_halfLineInner_reflectedLocalTime_prod_at`.
- `ProbabilityTheory.measurable_originBoundaryLocalTime`, `ProbabilityTheory.measurable_originBoundaryLocalTime_joint`, `ProbabilityTheory.measurable_uncurry_pathUnrefrLocalTime`, `ProbabilityTheory.measurable_unitBrownianSelfInter`.

**Literature-linked results**

- *theorem, close match* — Proves joint Borel and strong L2 measurability of reflected bridge local times, Airy-potential pairings, origin boundary local time, and Brownian self-intersection energy. (16 declarations; Gorin & Shkolnikov 2018; Bass & Chen 2004)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*; [Bass & Chen 2004](https://doi.org/10.1214/009117904000000504), *Self-intersection local time: Critical exponent, large deviations, and laws of the iterated logarithm*


### Stochastic Airy Operator: Self-Adjoint Realization and Variational Spectrum

`PaperLib.Probability.StochasticAiry.Operator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/Operator.lean) · 48 public theorems · 13 definitions · 1,323 lines

Flags: 1 formalization caveat

Constructs the unique lower-semibounded Friedrichs self-adjoint realization `saoFriedrichsOp` on `saoFriedrichsDomain` of the pathwise stochastic Airy bilinear form `saoBilinearForm`, derives its compact shifted resolvent, orthonormal eigenbasis `saoEigenbasis`, form-domain eigenfunctions `saoEigenvec`, and ordered diverging variational eigenvalues `saoEigenval`, establishes sequential Rayleigh--Ritz and Courant--Fischer min-max characterizations together with a countable dense rational min-max representation yielding continuity congruence and Borel measurability, and builds the eigenvalue point process `saoEigenprocess` and heat-semigroup trace `saoSemigroupTrace`.

**Main declarations**

- `ProbabilityTheory.not_finiteDimensional_saoHalfLineL2`, `ProbabilityTheory.saoGardingShift`, `ProbabilityTheory.saoShiftedBilinearForm`, `ProbabilityTheory.isCoercive_saoShiftedBilinearForm`: infinite-dimensionality of `L²((0, ∞))` and the Gårding-shifted coercive symmetric bilinear form.
- `ProbabilityTheory.saoEigenbasis`, `ProbabilityTheory.saoEigenvec`, `ProbabilityTheory.saoEigenval`: `ℕ`-indexed orthonormal eigenbasis, form-domain eigenfunctions, and nondecreasing variational eigenvalues diverging to `+∞`.
- `ProbabilityTheory.saoFriedrichsDomain`, `ProbabilityTheory.saoFriedrichsOp`, `ProbabilityTheory.mem_saoFriedrichsDomain_iff`, `ProbabilityTheory.eq_saoFriedrichsOp_of_form_compatible`: unique form-compatible lower-semibounded self-adjoint Friedrichs operator and its compact shifted resolvent.
- `ProbabilityTheory.saoEigenval_eq_seq_rayleigh`, `ProbabilityTheory.saoEigenval_eq_rayleigh_ground`, `ProbabilityTheory.saoEigenval_eq_courantFischer`, `ProbabilityTheory.saoEigenval_eq_iInf_iSup_rat`, `ProbabilityTheory.measurable_saoEigenval`, `ProbabilityTheory.aemeasurable_saoEigenval`: variational min-max characterizations, continuity congruence, and measurability of eigenvalues.
- `ProbabilityTheory.saoEigenprocess`, `ProbabilityTheory.saoSemigroupTrace`, `ProbabilityTheory.not_summable_exp_neg_mul_saoEigenval_of_nonpos`: eigenvalue point process, semigroup trace, measurability, and nonpositive-time divergence.

**Literature-linked results**

- *theorem, close match* — Establishes unique lower-semibounded Friedrichs operator realization, compact shifted resolvent, and diverging discrete spectrum for the pathwise stochastic Airy form. (27 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007)
- *theorem, close match* — Proves Rayleigh-Ritz and Courant-Fischer characterizations, countable rational min-max measurability, and Borel measurability of saoEigenprocess and saoSemigroupTrace. (21 declarations; Ramírez, Rider & Virág 2011; Gorin & Shkolnikov 2018)

**Sources**: [Kato 1995](https://doi.org/10.1007/978-3-642-66282-9), *Perturbation Theory for Linear Operators*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*


### Reflected Brownian Heat Kernel, Continuous Modification, and Endpoint-Mixture Bridge

`PaperLib.Probability.StochasticAiry.ReflectedBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/ReflectedBridge.lean) · 43 public theorems · 8 definitions · 1,144 lines

Flags: 2 formalization caveats

Develops the one-dimensional reflected Brownian heat kernel on `(0, ∞)`, the pathwise continuous rational-dyadic modification `reflectedContMod` (together with `IsBrownianReal.exists_measurable_modification`), the endpoint-sign mixture construction of reflected Brownian bridges, and spatial unconditioning against the reflected heat kernel.

**Main declarations**

- `ProbabilityTheory.reflectedHeatKernel`, `ProbabilityTheory.reflectedHeatKernel_def`, `ProbabilityTheory.reflectedHeatKernel_eq_div_sqrt_of_pos`, `ProbabilityTheory.reflectedHeatKernel_of_nonpos`, `ProbabilityTheory.reflectedHeatKernel_pos`, `ProbabilityTheory.reflectedHeatKernel_symm`, `ProbabilityTheory.reflectedHeatKernel_diag`, `ProbabilityTheory.integral_Ioi_reflectedHeatKernel_eq_one`, `ProbabilityTheory.inv_sqrt_le_reflectedHeatKernel_diag`, `ProbabilityTheory.reflectedHeatKernel_le`, `ProbabilityTheory.reflectedHeatKernel_half_div_diag_le`.
- `ProbabilityTheory.reflectedContMod`, `ProbabilityTheory.reflectedContMod_zero`, `ProbabilityTheory.continuous_reflectedContMod`, `ProbabilityTheory.measurable_reflectedContMod`, `ProbabilityTheory.measurable_uncurry_reflectedContMod`, `ProbabilityTheory.ae_forall_reflectedContMod_eq`, `ProbabilityTheory.IsBrownianReal.reflectedContMod`, `ProbabilityTheory.IsBrownianReal.exists_measurable_modification`.
- `ProbabilityTheory.reflectedBridgeMeasure`, `ProbabilityTheory.unreflectedMixedBridge`, `ProbabilityTheory.reflectedBrownianBridgeEndpoints`, `ProbabilityTheory.reflectedBrownianBridge`, `ProbabilityTheory.reflectedBrownianBridge_nonneg`, `ProbabilityTheory.continuous_reflectedBrownianBridge`, `ProbabilityTheory.measurable_uncurry_reflectedBrownianBridge`, `ProbabilityTheory.measurable_path_reflectedBrownianBridge`.
- `ProbabilityTheory.lintegral_Ioi_reflectedHeatKernel_mul_reflectedBrownianBridgeEndpoints`.

**Literature-linked results**

- *theorem, close match* — Proves reflected heat-kernel bounds, existence of jointly measurable continuous Brownian modifications, and spatial unconditioning identities for reflected Brownian bridges. (43 declarations; Gorin & Shkolnikov 2018; Ramírez, Rider & Virág 2011)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*


### Midpoint Markov Factorization and Désiré André Reflection Bound for Reflected Brownian Bridges

`PaperLib.Probability.StochasticAiry.ReflectedCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/ReflectedCoupling.lean) · 3 public theorems · 2 definitions · 1,472 lines

Proves the midpoint Markov factorization (`lintegral_reflectedBrownianBridge_midpoint`) and the Désiré André reflection Radon–Nikodym bound (`lintegral_reflectedBrownianBridge_le_two_mul`) for diagonal reflected Brownian bridges `reflectedBrownianBridge t x W` on `(0, ∞)`, together with a canonical Wiener-space witness (`exists_gluedWiener_reflectedBridge_witness`).

**Main declarations**

- `ProbabilityTheory.lintegral_reflectedBrownianBridge_midpoint`: midpoint Markov decomposition of `reflectedBrownianBridge t x W` (`0 < t`, `0 < x`) into independent half-horizon endpoint bridges `reflectedBrownianBridgeEndpoints (t / 2) x y W` integrated against `reflectedHeatKernel (t / 2) x y * reflectedHeatKernel (t / 2) y x / reflectedHeatKernel t x x` over `y ∈ (0, ∞)`.
- `ProbabilityTheory.lintegral_reflectedBrownianBridge_le_two_mul`: global Radon–Nikodym domination of `reflectedBrownianBridge t x W` (`0 < t`, `0 < x`) by `2` times the reflected zero-pinned bridge `s ↦ |x + brownianBridge t.toNNReal W s|`.
- `ProbabilityTheory.exists_gluedWiener_reflectedBridge_witness`: canonical Wiener-space witness on `stdWienerInfinitePi` via `reflectedContMod gluedWienerProcess`.

**Literature-linked results**

- *theorem, close match* — Proves midpoint Markov factorization and factor-of-2 reflection Radon-Nikodym domination for diagonal reflected Brownian bridges. (3 declarations; Gorin & Shkolnikov 2018; Ramírez, Rider & Virág 2011)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*


### Slow Rational Oscillation of Brownian Sample Paths

`PaperLib.Probability.StochasticAiry.SlowOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/SlowOscillation.lean) · 12 public theorems · 2 definitions · 397 lines

Flags: 1 formalization caveat

Defines unit-interval oscillation `saoOscOnUnit` and slow rational oscillation `HasSlowRatOsc` for real processes on `ℝ≥0`, proves measurability (`measurableSet_hasSlowRatOsc`), congruence under sample-path continuity, linear and square-root growth bounds, zero-process base case, and almost-sure validity (`IsBrownianReal.ae_hasSlowRatOsc`) for any standard real Brownian motion.

**Main declarations**

- `ProbabilityTheory.saoOscOnUnit`, `ProbabilityTheory.saoOscOnUnit_def`, `ProbabilityTheory.saoOscOnUnit_nonneg`, `ProbabilityTheory.abs_reflectedContMod_sub_le_saoOscOnUnit`, `ProbabilityTheory.abs_reflectedContMod_nat_succ_sub_le`: unit-interval oscillation of `reflectedContMod`.
- `ProbabilityTheory.HasSlowRatOsc`, `ProbabilityTheory.hasSlowRatOsc_def`, `ProbabilityTheory.hasSlowRatOsc_zero`, `ProbabilityTheory.measurableSet_hasSlowRatOsc`, `ProbabilityTheory.hasSlowRatOsc_congr_of_continuous`, `ProbabilityTheory.hasSlowRatOsc_linear_bound`, `ProbabilityTheory.hasSlowRatOsc_sqrt_bound`, `ProbabilityTheory.IsBrownianReal.ae_hasSlowRatOsc`: slow rational oscillation predicate, growth estimates, measurability, and almost-sure validity under `IsBrownianReal`.

**Literature-linked results**

- *theorem, close match* — Proves Borel measurability, linear and square-root growth bounds, and almost-sure satisfaction of HasSlowRatOsc for standard real Brownian motion. (12 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*


### Ghosh–Peres Regular Conditional Tolerance of Random Counting Measures

`PaperLib.Probability.StochasticAiry.Tolerance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/Tolerance.lean) · 24 public theorems · 8 definitions · 607 lines

Flags: 1 formalization caveat

Regular conditional spatial tolerance for random counting measures on `ℝ` following Ghosh–Peres, together with canonical Borel-measurable interior configuration quantiles, uniformly symmetrized tuple laws, almost-everywhere invariance, a positive continuous-law witness, and the deterministic half-lattice separation showing that bounded-above number rigidity does not imply spatial tolerance.

**Main declarations**

- `ProbabilityTheory.countEvent`, `ProbabilityTheory.normalizedInteriorMeasure`, `ProbabilityTheory.orderedInteriorConfig`, `ProbabilityTheory.symmetrizedTupleMeasure`, `ProbabilityTheory.interiorSymmetrizedMeasure`.
- `ProbabilityTheory.measurable_orderedInteriorConfig`, `ProbabilityTheory.orderedInteriorConfig_of_sum_dirac`, `ProbabilityTheory.measurable_interiorSymmetrizedMeasure`, `ProbabilityTheory.isProbabilityMeasure_symmetrizedTupleMeasure`.
- `ProbabilityTheory.boxLebesgue`, `ProbabilityTheory.IsTolerantAt`, `ProbabilityTheory.IsTolerantAbove`, `ProbabilityTheory.IsTolerantAt.congr_ae`, `ProbabilityTheory.IsTolerantAbove.congr_ae`, `ProbabilityTheory.isTolerantAt_empty`.
- `ProbabilityTheory.isTolerantAt_dirac_uniform`, `ProbabilityTheory.isNumberRigidAbove_halfLattice`, `ProbabilityTheory.not_isTolerantAt_halfLattice_Ioo`, `ProbabilityTheory.not_isTolerantAbove_halfLattice`.

**Literature-linked results**

- *theorem, close match* — Proves measurability of ordered quantile configurations, almost-everywhere invariance of tolerance, uniform-atom positive witnesses, and half-lattice separation between number rigidity and tolerance. (24 declarations; Ghosh & Peres 2017; Ramírez, Rider & Virág 2011)

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Anderson, Guionnet & Zeitouni 2009](https://doi.org/10.1017/cbo9780511801334), *An Introduction to Random Matrices*; [Ghosh & Peres 2017](https://doi.org/10.1215/00127094-2017-0002), *Rigidity and tolerance in point processes: Gaussian zeros and Ginibre eigenvalues*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*


### Scaled Real White Noise on `(0, ∞)` and Dyadic Wiener–Itô Construction

`PaperLib.Probability.StochasticAiry.WhiteNoise` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/StochasticAiry/WhiteNoise.lean) · 45 public theorems · 12 definitions · 1,188 lines

Flags: 3 formalization caveats

Defines the predicate `IsScaledWhiteNoise β ξ P` for a centered Gaussian white noise on `L²((0, ∞))` with covariance `(4 / β) ⟪f, g⟫`, establishes its Gaussian law and exponential moment identities (`IsScaledWhiteNoise.hasLaw`, `IsScaledWhiteNoise.mgf`, `IsScaledWhiteNoise.integral_exp_neg_half_eq`, `IsScaledWhiteNoise.integral_exp_neg_half_add_eq`), introduces the smooth-core quadratic form `saoQuadraticForm`, and constructs the canonical dyadic scaled white noise `saoWhiteNoise β W` from any standard real Brownian motion `W`.

**Main declarations**

- `ProbabilityTheory.IsScaledWhiteNoise`, `ProbabilityTheory.IsScaledWhiteNoise.hasLaw`, `ProbabilityTheory.IsScaledWhiteNoise.mgf`, `ProbabilityTheory.IsScaledWhiteNoise.integral_exp_neg_half_eq`, `ProbabilityTheory.IsScaledWhiteNoise.integral_exp_neg_half_add_eq`, `ProbabilityTheory.saoQuadraticForm`: scaled real white noise predicate, exponential moments, and smooth-core quadratic form.
- `ProbabilityTheory.saoDyadicInterval`, `ProbabilityTheory.saoDyadicInd`, `ProbabilityTheory.saoDyadicProj`, `ProbabilityTheory.tendsto_saoDyadicProj`, `ProbabilityTheory.saoDyadicScaleIdx`: orthogonal dyadic step projections and deterministic stopping scales.
- `ProbabilityTheory.saoDyadicWienerSum`, `ProbabilityTheory.saoWhiteNoiseL2`, `ProbabilityTheory.saoWhiteNoise`, `ProbabilityTheory.saoWhiteNoise_congr_rat`, `ProbabilityTheory.ae_saoWhiteNoise_eq_of_ae_rat`, `ProbabilityTheory.measurable_uncurry_saoWhiteNoiseL2`: canonical dyadic scaled white noise, rational-time dependence, and joint Borel measurability.
- `ProbabilityTheory.hasLaw_saoWhiteNoiseL2`, `ProbabilityTheory.mgf_saoWhiteNoiseL2`, `ProbabilityTheory.variance_saoWhiteNoiseL2`, `ProbabilityTheory.covariance_saoWhiteNoiseL2`, `ProbabilityTheory.saoWhiteNoiseL2_eq_of_ae_tendsto_ge`, `ProbabilityTheory.IsBrownianReal.isScaledWhiteNoise_saoWhiteNoise`: exact Gaussian law, exponential moments, covariance, and `IsScaledWhiteNoise` realization.

**Literature-linked results**

- *theorem, close match* — Establishes Gaussian law and Laplace-moment identities, strong L2 convergence of dyadic projections, joint measurability, and IsScaledWhiteNoise verification for saoWhiteNoise. (45 declarations; Ramírez, Rider & Virág 2011; Edelman & Sutton 2007; Gorin & Shkolnikov 2018)

**Sources**: [Bogachev 1998](https://doi.org/10.1090/surv/062), *Gaussian Measures*; [Nualart 2006](https://doi.org/10.1007/3-540-28329-3), *The Malliavin Calculus and Related Topics*; [Ramírez, Rider & Virág 2011](https://doi.org/10.1090/s0894-0347-2011-00703-0), *Beta ensembles, stochastic Airy spectrum, and a diffusion*; [Edelman & Sutton 2007](https://doi.org/10.1007/s10955-006-9226-4), *From Random Matrices to Stochastic Operators*; [Gorin & Shkolnikov 2018](https://doi.org/10.1214/17-aop1229), *Stochastic Airy semigroup through tridiagonal matrices*


