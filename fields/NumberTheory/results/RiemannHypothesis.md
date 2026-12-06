# Riemann Hypothesis

Area `PaperLib.NumberTheory.RiemannHypothesis` of DeepMind's PaperLib: 23 modules, 521 public theorems, 50 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ConditionalBounds` | 19 | Conditional Analytic Bounds under the Riemann Hypothesis |
| `Dedekind` | 44 | Completed Dedekind Zeta Functions and the Dedekind Riemann Hypothesis |
| `DensityHypothesis` | 54 | Zero-Density Counting Functions and the Density Hypothesis for Dirichlet $L$-Functions |
| `DirichletQuasi` | 54 | The Quasi-Riemann Hypothesis for Dirichlet $L$-Functions |
| `Generalized` | 38 | The Generalized Riemann Hypothesis for Dirichlet L-Functions |
| `GonekNegativeMoment` | 20 | Shifted Negative Moments of the Riemann Zeta Function and Gonek's Conjecture |
| `Lindelof` | 39 | Vertical-Line Growth of the Riemann Zeta Function and the Lindelöf Hypothesis |
| `LinearIndependence` | 6 | Linear Independence Conjecture for Zeros of the Riemann Zeta Function |
| `Littlewood` | 16 | Littlewood's Theorem: Conditional Lindelöf Bounds from the Riemann Hypothesis |
| `Mertens` | 37 | Mertens, Odd Mertens, and Farey Exponential Sum Equivalences for RH and QRH |
| `MertensEquivalence` | 9 | Mertens Function Equivalence for the Quasi-Riemann Hypothesis and PNT from $M(x) = o(x)$ |
| `MoebiusMollification` | 6 | Quantitative Möbius Mollification under the Riemann Hypothesis |
| `Quasi` | 17 | The Quasi-Riemann Hypothesis for the Riemann Zeta Function |
| `RiemannConstant` | 20 | The Riemann Constant and the Anti-Riemann Hypothesis |
| `SimpleZeros` | 39 | Simple Zeros of the Riemann Zeta Function and Gamma-Weighted Derivative Series |
| `StripBounds` | 9 | Vertical-Strip Bounds Under the Quasi-Riemann Hypothesis |
| `Titchmarsh` | 2 | Titchmarsh's Horizontal Reciprocal Bound Avoiding Zeta Zeros |
| `TuranLocalization` | 34 | Turán's Localization Criterion for Zero-Free Regions of the Riemann Zeta Function |
| `VonKoch` | 13 | Von Koch's Conditional Prime-Counting Error Bounds under the Riemann Hypothesis |
| `ZeroDensity` | 20 | Zero-Density Bounds and the Density Hypothesis for the Riemann Zeta Function |
| `ZeroFreeGrowth` | 8 | Subpower Vertical Growth on Zero-Free Half-Planes for $\zeta$ and Dirichlet $L$-Functions |
| `ZeroFreeMobius` | 4 | Power-Saving Summatory Möbius Bounds on Zero-Free Half-Planes |
| `ZetaCriticalRatio` | 13 | Critical-Line Zeta Ratio Estimates and Reciprocal Zeta Growth under RH |

### Conditional Analytic Bounds under the Riemann Hypothesis

`PaperLib.NumberTheory.RiemannHypothesis.ConditionalBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/ConditionalBounds.lean) · 19 public theorems · 1 definitions · 982 lines

This module establishes conditional analytic growth bounds under standard Lean axioms for `riemannZeta` and `logDeriv riemannZeta` assuming `RiemannHypothesis`, together with the Hadamard three-circles theorem on concentric annuli:

1. **Hadamard three-circles theorem**: modulus interpolation `M₁ ^ (1 - θ) * M₃ ^ θ` on concentric annuli `{w | r₁ ≤ ‖w - z₀‖ ≤ r₃}` (`θ = log (r₂ / r₁) / log (r₃ / r₁)`), proved from Mathlib's Hadamard three-lines theorem, with an exact sharpness witness on `z ↦ z ^ 2`.
2. **Canonical holomorphic branch of `log ζ`**: under `RiemannHypothesis`, a unique holomorphic logarithm `RiemannHypothesis.logZeta` on `{s | 1 / 2 < s.re ∧ 0 < s.im}` agreeing with the Euler-product Dirichlet series `LSeries (1 : DirichletCharacter ℂ 1).eulerLogCoeff` on `{s | 1 < s.re ∧ 0 < s.im}`.
3. **Sub-logarithmic bounds via Borel–Carathéodory, three-circles, and Cauchy estimates**: `O((log s.im) ^ α)` bounds (`α ∈ (0, 1)`) on every half-plane `σ₀ ≤ s.re` (`1 / 2 < σ₀`), `4 ≤ s.im`, for `hRH.logZeta`, `iteratedDeriv n hRH.logZeta`, `logDeriv riemannZeta`, and `deriv (logDeriv riemannZeta)`.
4. **The Lindelöf hypothesis and vertical-strip bounds from `RiemannHypothesis`**: subpolynomial bounds `‖riemannZeta s‖ ≤ C * |s.im| ^ ε` for `1 / 2 ≤ s.re` (via Phragmén–Lindelöf and the functional equation), yielding `RiemannHypothesis.lindelofHypothesis` and convexity bounds for `σ₀ ≤ s.re ≤ 1 / 2`.

**Main declarations**

- `Complex.norm_le_interp_of_annulus`, `Complex.norm_le_interp_of_annulus_sq_witness`.
- `RiemannHypothesis.exists_differentiableOn_logZeta`, `RiemannHypothesis.logZeta`, `RiemannHypothesis.differentiableOn_logZeta`, `RiemannHypothesis.exp_logZeta`, `RiemannHypothesis.re_logZeta`, `RiemannHypothesis.deriv_logZeta`, `RiemannHypothesis.logZeta_eq_LSeries_eulerLogCoeff`, `RiemannHypothesis.norm_logZeta_le_inv_re_sub_one`, `RiemannHypothesis.logZeta_eq_of_eqOn_exp_comp`.
- `RiemannHypothesis.exists_norm_logZeta_le_log_rpow`, `RiemannHypothesis.exists_norm_iteratedDeriv_logZeta_le_log_rpow`, `RiemannHypothesis.exists_norm_logDeriv_riemannZeta_le_log_rpow`, `RiemannHypothesis.exists_norm_deriv_logDeriv_riemannZeta_le_log_rpow`.
- `RiemannHypothesis.exists_norm_riemannZeta_le_of_half_lt_re`, `RiemannHypothesis.exists_norm_riemannZeta_le_of_half_le_re`, `RiemannHypothesis.lindelofHypothesis`, `RiemannHypothesis.lindelofHypothesisOn_of_half_le`, `RiemannHypothesis.exists_norm_riemannZeta_le_of_le_half`.

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*


### Completed Dedekind Zeta Functions and the Dedekind Riemann Hypothesis

`PaperLib.NumberTheory.RiemannHypothesis.Dedekind` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/Dedekind.lean) · 44 public theorems · 3 definitions · 844 lines

Flags: states conjecture(s)

This module defines the canonical entire completed Dedekind zeta function `NumberField.dedekindXi` for an arbitrary number field `K`, establishes its analytic, functional-equation, positivity, Schwarz-reflection, rational-agreement, strip-confinement, and order-at-most-`1` properties under standard Lean axioms , and formulates the canonical open-conjecture predicates `NumberField.RiemannHypothesis K` and `DedekindRiemannHypothesis` (`PaperLib/CONJECTURES.md` pattern).

**Main declarations**

- `NumberField.dedekindXi`, `NumberField.dedekindXi_def`: entire completed Dedekind zeta function $\xi_K(s) = \frac{1}{2} s(s - 1)\Lambda_{K,0}(s) + F_0(K) = \frac{1}{2} s(s - 1)\Lambda_K(s)$.
- `NumberField.differentiable_dedekindXi`, `NumberField.analyticOnNhd_dedekindXi`, `NumberField.continuous_dedekindXi`, `NumberField.dedekindXi_one_sub`, `NumberField.dedekindXi_half_sub`, `NumberField.dedekindXi_zero`, `NumberField.dedekindXi_one`, `NumberField.dedekindXi_zero_ne_zero`, `NumberField.dedekindXi_one_ne_zero`, `NumberField.dedekindXi_ofReal_im_eq_zero`, `NumberField.dedekindXi_conj`, `NumberField.dedekindXi_criticalLine_im_eq_zero`: entireness, functional equation, endpoint values, real-axis reality, Schwarz reflection, and critical-line reality.
- `NumberField.dedekindXi_eq_mul_completedDedekindZeta`, `NumberField.dedekindXi_eq_mul_dedekindZetaMulSubOne`, `NumberField.dedekindXi_eq_mul_dedekindZetaCont`, `NumberField.dedekindXi_eq_mul_dedekindZetaC`, `NumberField.dedekindXi_eq_mul_dedekindZeta`, `NumberField.dedekindXi_real_pos_of_one_lt`, `NumberField.dedekindXi_ne_zero_fn`, `NumberField.dedekindXi_rat_eq_riemannXi`: Gamma–zeta factorizations, positivity on $(1, \infty)$, and specialization $\xi_{\mathbb{Q}}(s) = \xi(s)$.
- `NumberField.dedekindXi_ne_zero_of_one_le_re`, `NumberField.dedekindXi_ne_zero_of_re_le_zero`, `NumberField.re_mem_Ioo_of_dedekindXi_eq_zero`, `NumberField.dedekindXi_eq_zero_iff_dedekindZetaCont_eq_zero`, `NumberField.dedekindXi_eq_zero_iff_dedekindZetaC_eq_zero`, `NumberField.dedekindZetaC_one_sub_eq_zero_iff`, `NumberField.dedekindZetaC_one_sub_conj_eq_zero_iff`, `NumberField.orderLE_dedekindXi_one`: strip confinement $0 < \mathrm{Re}(s) < 1$, critical-strip zero symmetries, and growth order `TauCeti.OrderLE (dedekindXi K) 1`.
- `NumberField.RiemannHypothesis`, `NumberField.riemannHypothesis_def`, `NumberField.riemannHypothesis_iff`, `DedekindRiemannHypothesis`, `dedekindRiemannHypothesis_def`, `dedekindRiemannHypothesis_iff`, `NumberField.riemannHypothesis_iff_dedekindZetaCont`, `NumberField.riemannHypothesis_iff_dedekindXi`, `NumberField.riemannHypothesis_iff_ne_zero_of_half_lt_re`, `NumberField.riemannHypothesis_iff_dedekindXi_ne_zero_of_half_lt_re`, `NumberField.riemannHypothesis_rat_iff`, `DedekindRiemannHypothesis.numberField`, `DedekindRiemannHypothesis.riemannHypothesis`, `NumberField.RiemannHypothesis.dedekindZetaC_ne_zero_of_half_lt_re`, `NumberField.RiemannHypothesis.dedekindZetaC_ne_zero_of_re_lt_half`, `NumberField.RiemannHypothesis.dedekindXi_ne_zero_of_ne_half`, `NumberField.dedekindZetaC_one_eq_zero`: canonical open-conjecture `Prop` predicates, equivalences under standard Lean axioms, conditional eliminators, and boundary sharpness at the simple pole $s = 1$.

**Literature-linked results**

- *conjecture, exact match* — States the Riemann Hypothesis for the Dedekind zeta function of a number field K. (1 declaration; Davenport 1980; Gelbart & Miller 2003)
- *conjecture, exact match* — States the Dedekind Riemann Hypothesis across all number fields. (1 declaration; Davenport 1980; Gelbart & Miller 2003)

**Sources**: [Neukirch 1999](https://doi.org/10.1007/978-3-662-03983-0), *Algebraic Number Theory*; [Narkiewicz 2004](https://doi.org/10.1007/978-3-662-07001-7), *Elementary and Analytic Theory of Algebraic Numbers*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Gelbart & Miller 2003](https://doi.org/10.1090/s0273-0979-03-00995-9), *Riemann’s zeta function and beyond*


### Zero-Density Counting Functions and the Density Hypothesis for Dirichlet $L$-Functions

`PaperLib.NumberTheory.RiemannHypothesis.DensityHypothesis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/DensityHypothesis.lean) · 54 public theorems · 8 definitions · 975 lines

Flags: states conjecture(s)

This module defines uniform zero-density counting functions for arbitrary complex Dirichlet characters (handling both nonprincipal characters $\chi \neq 1$ and principal characters $\chi = 1$ uniformly), establishes their basic structural properties (monotonicity, antitonicity, Borel measurability, level and primitive-character invariance, and vanishing in zero-free half-planes), proves unconditional logarithmic and power upper bounds, and formalizes the canonical open-conjecture predicate `DirichletDensityHypothesis` together with its implication from `GeneralizedRiemannHypothesis` and unconditional boundary and sharpness witnesses.

**Main declarations**

- `DirichletCharacter.zeroDensityOrder`, `DirichletCharacter.zeroDensityOrder_def`, `DirichletCharacter.zeroDensityOrder_one`, `DirichletCharacter.zeroDensityOrder_of_ne_one`, `DirichletCharacter.zeroDensityOrder_eq_analyticOrderNatAt_LFunction`, `DirichletCharacter.zeroDensityOrder_eq_zero_iff`, `DirichletCharacter.zeroDensityOrder_pos_of_eq_zero`, `DirichletCharacter.zeroDensityOrder_changeLevel`: uniform analytic zero multiplicity for arbitrary Dirichlet characters $\chi$ modulo $q \ge 1$, agreeing with `analyticOrderNatAt χ.LFunction` throughout the open critical strip $0 < \mathrm{Re}(\rho) < 1$ and invariant under level raising on $\mathrm{Re}(\rho) > 0$.
- `DirichletCharacter.finite_LFunction_zeros_strip`, `DirichletCharacter.zeroDensityFinsetFrom`, `DirichletCharacter.zeroDensityFinsetFrom_def`, `DirichletCharacter.mem_zeroDensityFinsetFrom`, `DirichletCharacter.zeroDensityFinset`, `DirichletCharacter.zeroDensityFinset_def`, `DirichletCharacter.mem_zeroDensityFinset`: finite sets of critical-strip zeros of $L(s, \chi)$ with $\sigma \le \mathrm{Re}(\rho) < 1$ and $T_0 \le |\mathrm{Im}(\rho)| \le T$ (or $|\mathrm{Im}(\rho)| \le T$).
- `DirichletCharacter.zeroDensityCountFrom`, `DirichletCharacter.zeroDensityCountFrom_def`, `DirichletCharacter.zeroDensityCount`, `DirichletCharacter.zeroDensityCount_def`, `DirichletCharacter.zeroDensityCountFrom_zero`, `DirichletCharacter.zeroDensitySum`, `DirichletCharacter.zeroDensitySum_def`, `DirichletCharacter.zeroDensitySumFrom`, `DirichletCharacter.zeroDensitySumFrom_def`, `DirichletCharacter.zeroDensitySumFrom_zero`: multiplicity-weighted zero counts $N(\sigma, T, \chi)$ and character-summed zero-density functions $\sum_{\chi \bmod l} N(\sigma, T, \chi)$ (and their band variants from height $T_0$).
- `DirichletCharacter.zeroDensityCountFrom_le_zeroDensityCount`, `DirichletCharacter.zeroDensitySumFrom_le_zeroDensitySum`, `DirichletCharacter.zeroDensitySum_nonneg`, `DirichletCharacter.zeroDensitySumFrom_nonneg`, `DirichletCharacter.zeroDensityCountFrom_mono_T`, `DirichletCharacter.zeroDensityCountFrom_anti_sigma`, `DirichletCharacter.zeroDensityCount_mono_T`, `DirichletCharacter.zeroDensityCount_anti_sigma`, `DirichletCharacter.zeroDensitySum_mono_T`, `DirichletCharacter.zeroDensitySum_anti_sigma`, `DirichletCharacter.antitone_zeroDensityCount_sigma`, `DirichletCharacter.antitone_zeroDensitySum_sigma`, `DirichletCharacter.measurable_zeroDensitySum_sigma`: comparison, nonnegativity, monotonicity in $T$, antitonicity in $\sigma$, and Borel measurability in $\sigma$.
- `DirichletCharacter.zeroDensityFinsetFrom_changeLevel`, `DirichletCharacter.zeroDensityCountFrom_changeLevel`, `DirichletCharacter.zeroDensityCount_changeLevel`, `DirichletCharacter.zeroDensityCountFrom_primitiveCharacter`, `DirichletCharacter.zeroDensityCount_primitiveCharacter`, `DirichletCharacter.zeroDensityCountFrom_eq_zero_of_one_le`, `DirichletCharacter.zeroDensityCount_eq_zero_of_one_le`, `DirichletCharacter.zeroDensitySum_eq_zero_of_one_le`, `DirichletCharacter.zeroDensitySum_one_eq_zero`, `DirichletCharacter.zeroDensityCount_eq_zero_of_quasiRiemannHypothesis`, `DirichletCharacter.zeroDensitySum_eq_zero_of_generalizedQuasiRiemannHypothesis`: invariance under level change and reduction to the inducing primitive character, plus vanishing for $\sigma \ge 1$ and beyond quasi-Riemann abscissas.
- `DirichletCharacter.exists_zeroDensityCount_le_log`, `DirichletCharacter.exists_zeroDensitySum_le_log`, `DirichletCharacter.exists_zeroDensitySum_half_rpow_le`: unconditional $O((T + 1)\log(q(T + 4)))$, $O(l T \log(l(T + 4)))$, and $O_\varepsilon((l T)^{1 + \varepsilon})$ zero-count bounds.
- `DirichletCharacter.DensityHypothesis`, `DirichletCharacter.densityHypothesis_def`, `DirichletCharacter.densityHypothesis_iff`, `DirichletCharacter.densityHypothesis_of_generalizedRiemannHypothesis`, `DirichletCharacter.densityHypothesis_at_half`, `DirichletCharacter.densityHypothesis_at_one`, `DirichletCharacter.exists_one_le_zeroDensitySum_modOne_half`, `DirichletCharacter.not_zeroDensitySum_modOne_half_isBigO_rpow_of_neg`, `DirichletCharacter.not_zeroDensitySum_modOne_half_isBigO_inv`, `DirichletCharacter.not_exists_zeroDensitySum_modOne_half_le_inv`: the Dirichlet density hypothesis predicate, implication from GRH, unconditional endpoint witnesses at $\sigma = 1 / 2$ and $\sigma = 1$, and negative sharpness witnesses via Hardy's critical-line zero of $\zeta(s)$.

**Literature-linked results**

- *conjecture, exact match* — States the density hypothesis for zeros of Dirichlet L-functions. (1 declaration; Ingham 1940; Huxley 1971)

**Sources**: [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Ingham 1940](https://doi.org/10.1093/qmath/os-11.1.201), *On the estimation of N(sigma, T)*; [Huxley 1971](https://doi.org/10.1007/bf01418933), *On the difference between consecutive primes*


### The Quasi-Riemann Hypothesis for Dirichlet $L$-Functions

`PaperLib.NumberTheory.RiemannHypothesis.DirichletQuasi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/DirichletQuasi.lean) · 54 public theorems · 3 definitions · 621 lines

Flags: states conjecture(s)

This module formalizes the canonical open-conjecture predicates for the quasi-Riemann hypothesis for individual complex Dirichlet characters (`DirichletCharacter.QuasiRiemannHypothesis`), for all nonprincipal Dirichlet characters of a fixed modulus (`DirichletCharacter.ModQuasiRiemannHypothesis`, denoted $\mathrm{QRH}[q, \sigma_0]$ in the analytic number theory literature), and globally across all moduli and Dirichlet characters (`GeneralizedQuasiRiemannHypothesis`, denoted $\mathrm{GQRH}(\sigma_0)$), together with their monotonicity, eliminators, critical-strip symmetry bounds via the functional equation, equivalence with the Riemann and Generalized Riemann Hypotheses at $\sigma_0 = 1/2$, holomorphy of the logarithmic derivative $\frac{L'}{L}(s, \chi)$, level-change and inversion invariance, unconditional positive base cases, and unconditional boundary-sharpness witnesses.

**Main declarations**

- `DirichletCharacter.QuasiRiemannHypothesis`, `DirichletCharacter.quasiRiemannHypothesis_def`, `DirichletCharacter.quasiRiemannHypothesis_iff`, `DirichletCharacter.quasiRiemannHypothesis_iff_of_ne_one`, `DirichletCharacter.ModQuasiRiemannHypothesis`, `DirichletCharacter.modQuasiRiemannHypothesis_def`, `DirichletCharacter.modQuasiRiemannHypothesis_iff`, `DirichletCharacter.modQuasiRiemannHypothesis_iff_forall_quasi`, `GeneralizedQuasiRiemannHypothesis`, `generalizedQuasiRiemannHypothesis_def`, `generalizedQuasiRiemannHypothesis_iff`: canonical open-conjecture predicates for a single character, for all nonprincipal characters modulo $q$, and globally across all moduli and characters.
- `DirichletCharacter.QuasiRiemannHypothesis.mono`, `DirichletCharacter.ModQuasiRiemannHypothesis.mono`, `DirichletCharacter.QuasiRiemannHypothesis.LFunction_ne_zero`, `DirichletCharacter.QuasiRiemannHypothesis.LFunction_ne_zero_of_ne_one`, `DirichletCharacter.ModQuasiRiemannHypothesis.LFunction_ne_zero`, `DirichletCharacter.ModQuasiRiemannHypothesis.LFunction_primitiveCharacter_ne_zero`, `GeneralizedQuasiRiemannHypothesis.mono`, `GeneralizedQuasiRiemannHypothesis.dirichlet`, `GeneralizedQuasiRiemannHypothesis.modQuasiRiemannHypothesis`, `GeneralizedQuasiRiemannHypothesis.quasiRiemannHypothesis`, `GeneralizedQuasiRiemannHypothesis.LFunction_ne_zero`, `GeneralizedQuasiRiemannHypothesis.riemannZeta_ne_zero_of_gt_re`: monotonicity in the abscissa $\sigma_0$, specialization, and direct nonvanishing eliminators.
- `DirichletCharacter.QuasiRiemannHypothesis.re_le_of_LFunction_eq_zero`, `DirichletCharacter.QuasiRiemannHypothesis.one_sub_le_re_of_LFunction_eq_zero`, `DirichletCharacter.QuasiRiemannHypothesis.re_mem_Icc_of_LFunction_eq_zero`, `DirichletCharacter.ModQuasiRiemannHypothesis.re_mem_Icc_of_LFunction_eq_zero`, `DirichletCharacter.ModQuasiRiemannHypothesis.re_mem_Icc_of_primitiveCharacter_LFunction_eq_zero`: two-sided critical-strip confinement $1 - \sigma_0 \le \mathrm{Re}(s) \le \sigma_0$ via the functional equation and reflection $s \mapsto 1 - \bar{s}$.
- `DirichletCharacter.quasiRiemannHypothesis_half_iff_riemannHypothesis`, `DirichletCharacter.modQuasiRiemannHypothesis_half_iff`, `generalizedQuasiRiemannHypothesis_half_iff`, `GeneralizedRiemannHypothesis.dirichletQuasiRiemannHypothesis`, `GeneralizedRiemannHypothesis.modQuasiRiemannHypothesis`, `GeneralizedRiemannHypothesis.generalizedQuasiRiemannHypothesis`, `DirichletCharacter.quasiRiemannHypothesis_changeLevel_iff`, `DirichletCharacter.quasiRiemannHypothesis_primitiveCharacter_iff`, `DirichletCharacter.quasiRiemannHypothesis_inv_iff`, `DirichletCharacter.quasiRiemannHypothesis_modOne_half_iff`, `DirichletCharacter.quasiRiemannHypothesis_one_half_iff`: identification with `DirichletCharacter.RiemannHypothesis`, `_root_.RiemannHypothesis`, and `GeneralizedRiemannHypothesis` at $\sigma_0 = 1/2$, implications from `GeneralizedRiemannHypothesis`, and invariance under level change, reduction to the primitive character, and character inversion.
- `DirichletCharacter.QuasiRiemannHypothesis.LFunction_pos_of_isQuadratic`, `DirichletCharacter.ModQuasiRiemannHypothesis.LFunction_pos_of_isQuadratic`: real-axis positivity $L(\beta, \chi) > 0$ for $\beta > \sigma_0$ on nonprincipal quadratic characters.
- `DirichletCharacter.QuasiRiemannHypothesis.differentiableAt_logDeriv_LFunction`, `DirichletCharacter.QuasiRiemannHypothesis.differentiableOn_logDeriv_LFunction`, `DirichletCharacter.QuasiRiemannHypothesis.differentiableOn_logDeriv_LFunction_of_ne_one`, `GeneralizedQuasiRiemannHypothesis.differentiableAt_logDeriv_LFunction`, `GeneralizedQuasiRiemannHypothesis.differentiableOn_logDeriv_LFunction_of_ne_one`: holomorphy of the logarithmic derivative $\frac{L'}{L}(s, \chi)$ on the zero-free half-plane $\mathrm{Re}(s) > \sigma_0$ (away from $s = 1$ when $\chi = 1$).
- `DirichletCharacter.quasiRiemannHypothesis_one`, `DirichletCharacter.quasiRiemannHypothesis_of_one_le`, `DirichletCharacter.modQuasiRiemannHypothesis_one`, `DirichletCharacter.modQuasiRiemannHypothesis_of_one_le`, `DirichletCharacter.modQuasiRiemannHypothesis_mod_one`, `DirichletCharacter.modQuasiRiemannHypothesis_mod_two`, `generalizedQuasiRiemannHypothesis_one`, `generalizedQuasiRiemannHypothesis_of_one_le`, `DirichletCharacter.not_modQuasiRiemannHypothesis_five_of_neg`, `DirichletCharacter.not_quasiRiemannHypothesis_trivChar_two_of_neg`, `not_generalizedQuasiRiemannHypothesis_of_lt_half`: unconditional positive base-case witnesses ($\sigma_0 \ge 1$ and moduli $q = 1, 2$) and unconditional negative sharpness witnesses (for $\sigma_0 < 0$ via the trivial zero at $s = 0$ of the even primitive character modulo $5$ and the deleted Euler factor zero at $s = 0$ of the imprimitive principal character modulo $2$, and for $\sigma_0 < 1/2$ via Hardy's critical-line zero for $\mathrm{GQRH}(\sigma_0)$).

**Literature-linked results**

- *conjecture, exact match* — States the Quasi-Riemann Hypothesis for an individual Dirichlet L-function at abscissa σ₀. (1 declaration; Montgomery 1971; Ingham 1940)
- *conjecture, exact match* — States the Quasi-Riemann Hypothesis uniformly across nontrivial Dirichlet characters modulo q. (1 declaration; Montgomery 1971; Ingham 1940)
- *conjecture, exact match* — States the Generalized Quasi-Riemann Hypothesis across all Dirichlet characters. (1 declaration; Montgomery 1971; Ingham 1940)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Ingham 1940](https://doi.org/10.1093/qmath/os-11.1.201), *On the estimation of N(sigma, T)*


### The Generalized Riemann Hypothesis for Dirichlet L-Functions

`PaperLib.NumberTheory.RiemannHypothesis.Generalized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/Generalized.lean) · 38 public theorems · 2 definitions · 515 lines

Flags: states conjecture(s)

This module formalizes the canonical open-conjecture predicates for the Riemann hypothesis for individual complex Dirichlet characters (`DirichletCharacter.RiemannHypothesis`) and the Generalized Riemann Hypothesis across all moduli and characters (`GeneralizedRiemannHypothesis`), together with their unconditional critical-strip zero symmetries, equivalences in Lean with standard axioms, conditional nonvanishing and real-axis positivity consequences, and unconditional boundary-sharpness witnesses.

**Main declarations**

- `DirichletCharacter.LFunction_eq_zero_iff_completedLFunction_eq_zero`, `DirichletCharacter.LFunction_primitiveCharacter_eq_zero_iff`, `DirichletCharacter.LFunction_one_sub_eq_zero_iff`, `DirichletCharacter.LFunction_one_sub_conj_eq_zero_iff`, `riemannZeta_one_sub_eq_zero_iff`, `riemannZeta_one_sub_conj_eq_zero_iff`: unconditional critical-strip zero symmetries for Dirichlet $L$-functions and the Riemann zeta function (building on `TauCeti`'s `DirichletCharacter.gammaFactor_ne_zero_of_re_pos`).
- `DirichletCharacter.RiemannHypothesis`, `DirichletCharacter.riemannHypothesis_def`, `DirichletCharacter.riemannHypothesis_iff`, `GeneralizedRiemannHypothesis`, `generalizedRiemannHypothesis_def`, `generalizedRiemannHypothesis_iff`: canonical open-conjecture predicates for an individual Dirichlet character and for all moduli.
- `DirichletCharacter.riemannHypothesis_iff_re_pos`, `DirichletCharacter.riemannHypothesis_iff_re_pos_of_ne_one`, `DirichletCharacter.riemannHypothesis_iff_ne_zero_of_half_lt_re`, `DirichletCharacter.riemannHypothesis_iff_ne_zero_of_half_lt_re_of_ne_one`, `DirichletCharacter.riemannHypothesis_iff_gammaFactor_ne_zero`, `DirichletCharacter.riemannHypothesis_changeLevel_iff`, `DirichletCharacter.riemannHypothesis_primitiveCharacter_iff`, `DirichletCharacter.riemannHypothesis_inv_iff`, `DirichletCharacter.riemannHypothesis_modOne_iff`, `DirichletCharacter.riemannHypothesis_one_iff`, `riemannHypothesis_iff_strip`, `riemannHypothesis_iff_ne_zero_of_half_lt_re`: proved in Lean with standard axioms, reformulations and invariance under level change, reduction to the primitive character, inversion, and identification with Mathlib's `RiemannHypothesis` on principal characters.
- `generalizedRiemannHypothesis_iff_isPrimitive`, `generalizedRiemannHypothesis_iff_ne_zero_of_half_lt_re`, `GeneralizedRiemannHypothesis.dirichlet`, `GeneralizedRiemannHypothesis.riemannHypothesis`, `DirichletCharacter.RiemannHypothesis.LFunction_ne_zero_of_half_lt_re`, `DirichletCharacter.RiemannHypothesis.LFunction_ne_zero_of_half_lt_re_of_ne_one`, `DirichletCharacter.RiemannHypothesis.LFunction_ne_zero_of_re_lt_half`, `riemannZeta_ne_zero_of_half_lt_re`, `GeneralizedRiemannHypothesis.LFunction_ne_zero_of_half_lt_re`, `GeneralizedRiemannHypothesis.LFunction_ne_zero_of_half_lt_re_of_ne_one`, `DirichletCharacter.RiemannHypothesis.LFunction_pos_of_isQuadratic`, `DirichletCharacter.RiemannHypothesis.LFunction_nonneg_half_of_isQuadratic`, `GeneralizedRiemannHypothesis.LFunction_pos_of_isQuadratic`: global GRH equivalences and conditional nonvanishing and quadratic real-axis positivity results.
- `DirichletCharacter.LFunction_trivChar_two_zero`, `DirichletCharacter.LFunction_trivChar_two_imag_zero`, `riemannZeta_ne_zero_of_real_mem_Ioo`: unconditional imaginary-axis zeros of the imprimitive principal character modulo $2$ and nonvanishing of $\zeta(\sigma)$ for real $0 < \sigma < 1$.

**Literature-linked results**

- *conjecture, exact match* — States the Generalized Riemann Hypothesis for a single Dirichlet character χ. (1 declaration; Montgomery 1971; Gelbart & Miller 2003)
- *conjecture, exact match* — States the Generalized Riemann Hypothesis for all Dirichlet L-functions. (1 declaration; Montgomery 1971; Gelbart & Miller 2003)

**Sources**: [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Gelbart & Miller 2003](https://doi.org/10.1090/s0273-0979-03-00995-9), *Riemann’s zeta function and beyond*


### Shifted Negative Moments of the Riemann Zeta Function and Gonek's Conjecture

`PaperLib.NumberTheory.RiemannHypothesis.GonekNegativeMoment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/GonekNegativeMoment.lean) · 20 public theorems · 6 definitions · 456 lines

Flags: states conjecture(s)

This module formalizes Gonek's conjecture (S. M. Gonek, *Mathematika* **36** (1989), 71–88) on the uniform order of magnitude of shifted negative moments of the Riemann zeta function near the critical line:

1. **Small-shift scaling factor and extended-real shifted negative moment**: `RiemannZeta.gonekSmallShiftScale` encoding the three transition regimes ($0 < k < 1/2$, $k = 1/2$, $k > 1/2$) for $0 < \delta \le 1$, and `RiemannZeta.gonekShiftedNegMoment` defined via the extended-nonnegative-real Lebesgue integral over $[1, T]$ so that poles of $\lvert \zeta(s) \rvert^{-2k}$ evaluate faithfully without division-by-zero truncation.
2. **Canonical open-conjecture predicates**: `RiemannZeta.GonekNegativeMomentUpperAt`, `RiemannZeta.GonekNegativeMomentLowerAt`, `RiemannZeta.GonekNegativeMomentConjectureAt`, and `RiemannZeta.GonekNegativeMomentConjecture`.
3. **Conditional Riemann-hypothesis reduction to Bochner integrals**: under an explicit `(hRH : RiemannHypothesis)` binder (under standard Lean axioms), $\zeta(1/2 + \delta / \log T + it)$ is continuous and nonvanishing on $[1, T]$ for all $T > 1$ and $\delta > 0$, so `gonekShiftedNegMoment` is finite and agrees with the real interval integral $T^{-1} \int_1^T \lVert \zeta(1/2 + \delta / \log T + it) \rVert^{-2k}\,dt$.
4. **Unconditional two-sided bounds in the Euler-product half-plane ($\sigma = 2$)**: under standard Lean axioms, $\frac{1}{3} \le \lVert \zeta(2 + it) \rVert \le 2$ for all $t \in \mathbb{R}$, yielding explicit positive constant upper and lower bounds for the negative moment along $\sigma = 2$.

**Main declarations**

- `RiemannZeta.gonekSmallShiftScale`, `RiemannZeta.gonekSmallShiftScale_def`, `RiemannZeta.gonekSmallShiftScale_of_lt_half`, `RiemannZeta.gonekSmallShiftScale_of_eq_half`, `RiemannZeta.gonekSmallShiftScale_of_half_lt`, `RiemannZeta.gonekSmallShiftScale_pos`.
- `RiemannZeta.gonekShiftedNegMoment`, `RiemannZeta.gonekShiftedNegMoment_def`, `RiemannZeta.GonekNegativeMomentUpperAt`, `RiemannZeta.gonekNegativeMomentUpperAt_def`, `RiemannZeta.gonekNegativeMomentUpperAt_iff`, `RiemannZeta.GonekNegativeMomentLowerAt`, `RiemannZeta.gonekNegativeMomentLowerAt_def`, `RiemannZeta.gonekNegativeMomentLowerAt_iff`, `RiemannZeta.GonekNegativeMomentConjectureAt`, `RiemannZeta.gonekNegativeMomentConjectureAt_def`, `RiemannZeta.gonekNegativeMomentConjectureAt_iff`, `RiemannZeta.GonekNegativeMomentConjecture`, `RiemannZeta.gonekNegativeMomentConjecture_def`, `RiemannZeta.gonekNegativeMomentConjecture_iff`.
- `RiemannZeta.riemannZeta_shifted_ne_zero_of_rh`, `RiemannZeta.gonekShiftedNegMoment_eq_ofReal_integral_of_rh`, `RiemannZeta.gonekShiftedNegMoment_lt_top_of_rh`.
- `RiemannZeta.one_third_le_norm_riemannZeta_two_add_mul_I`, `RiemannZeta.norm_riemannZeta_two_add_mul_I_le_two`, `RiemannZeta.intervalIntegral_norm_riemannZeta_two_rpow_neg_bounds`.

**Literature-linked results**

- *conjecture, exact match* — States Gonek's shifted negative-moment conjecture for the Riemann zeta function at parameter k. (1 declaration; Gonek 1989)
- *conjecture, exact match* — States Gonek's shifted negative-moment conjecture for all k > 0. (1 declaration; Gonek 1989)

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Gonek 1989](https://doi.org/10.1112/s0025579300013589), *On Negative Moments of the Riemann Zeta‐Function*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*


### Vertical-Line Growth of the Riemann Zeta Function and the Lindelöf Hypothesis

`PaperLib.NumberTheory.RiemannHypothesis.Lindelof` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/Lindelof.lean) · 39 public theorems · 2 definitions · 927 lines

Flags: states conjecture(s)

This module formalizes the canonical open-conjecture predicate for vertical-line subpolynomial growth of the Riemann zeta function (`LindelofHypothesisOn` and `LindelofHypothesis`), together with unconditional vertical-line symmetry and continuity, (under standard Lean axioms) equivalent reformulations, unconditional positive and negative abscissa witnesses, and (under standard Lean axioms) conditional moment and logarithmic consequences of the Lindelöf hypothesis:

1. **Canonical open conjecture predicates**: `LindelofHypothesisOn σ` asserting $\zeta(\sigma + it) = O(t^{\varepsilon})$ as $t \to +\infty$ for every $\varepsilon > 0$, and its critical-line specialization `LindelofHypothesis` at $\sigma = 1/2$.
2. **Unconditional vertical-line symmetry and continuity**: modulus conjugation symmetry $\lVert \zeta(\sigma - it) \rVert = \lVert \zeta(\sigma + it) \rVert$ and continuity of $t \mapsto \zeta(\sigma + it)$ on every vertical line $\sigma \ne 1$.
3. **Under standard Lean axioms, equivalences**: equivalence of `LindelofHypothesisOn σ` and `LindelofHypothesis` with little-$o$ growth, lower-tail ($t \to -\infty$) and cocompact ($|t| \to \infty$) big-$O$ and little-$o$ growth, explicit tail and global bounds on $[1, \infty)$ and $\mathbb{R}$, positive-logarithm decay $\log^+ \lVert \zeta(\sigma + it) \rVert = o(\log t)$, and Hardy's $Z$-function growth $Z(t) = O(t^{\varepsilon})$.
4. **Unconditional positive and negative abscissa witnesses**: boundedness $\lVert \zeta(\sigma + it) \rVert \le \mathrm{Re}\,\zeta(\sigma)$ for $\sigma > 1$ (giving `LindelofHypothesisOn σ` for all $\sigma > 1$, in particular $\sigma = 2$), and an explicit quadratic lower bound on $\sigma = -3/2$ via the functional equation with exact $\cosh(\pi t)$ cancellation refuting `LindelofHypothesisOn (-3 / 2)`.
5. **Under standard Lean axioms, conditional consequences**: power and real-exponent modulus bounds, upper bounds $O(T^{1 + \varepsilon})$ for continuous $p$-th moments and even moments of $\zeta(1/2 + it)$ and Hardy's $Z$-function, eventual logarithmic growth $\log \lVert \zeta(1/2 + it) \rVert \le \varepsilon \log t$, and vanishing of $\lVert \zeta(1/2 + it) \rVert / t^{\varepsilon}$.

**Main declarations**

- `LindelofHypothesisOn`, `lindelofHypothesisOn_def`, `lindelofHypothesisOn_iff`, `LindelofHypothesis`, `lindelofHypothesis_def`, `lindelofHypothesis_iff`, `lindelofHypothesisOn_half_iff`.
- `norm_riemannZeta_add_neg_mul_I`, `continuous_riemannZeta_vertical`.
- `lindelofHypothesisOn_iff_isLittleO`, `lindelofHypothesis_iff_isLittleO`, `lindelofHypothesisOn_iff_isBigO_atBot`, `lindelofHypothesis_iff_isBigO_atBot`, `lindelofHypothesisOn_iff_isBigO_cocompact`, `lindelofHypothesis_iff_isBigO_cocompact`, `lindelofHypothesisOn_iff_isLittleO_cocompact`, `lindelofHypothesis_iff_isLittleO_cocompact`, `lindelofHypothesisOn_iff_exists_bound`, `lindelofHypothesis_iff_exists_bound`, `lindelofHypothesisOn_iff_forall_one_le`, `lindelofHypothesis_iff_forall_one_le`, `lindelofHypothesisOn_iff_forall_abs`, `lindelofHypothesis_iff_forall_abs`, `lindelofHypothesisOn_iff_posLog_isLittleO_log`, `lindelofHypothesis_iff_posLog_isLittleO_log`, `lindelofHypothesis_iff_hardyZ`.
- `norm_riemannZeta_le_re_of_one_lt`, `riemannZeta_vertical_isBigO_one_of_one_lt`, `lindelofHypothesisOn_of_one_lt`, `lindelofHypothesisOn_two`, `norm_riemannZeta_five_halves_ge`, `norm_riemannZeta_neg_three_halves_ge`, `not_lindelofHypothesisOn_neg_three_halves`.
- `LindelofHypothesis.pow_isBigO`, `LindelofHypothesis.pow_isLittleO`, `LindelofHypothesis.rpow_norm_isBigO`, `LindelofHypothesis.integral_rpow_norm_isBigO`, `LindelofHypothesis.integral_even_moment_isBigO`, `LindelofHypothesis.integral_hardyZ_pow_isBigO`, `LindelofHypothesis.eventually_log_norm_le`, `LindelofHypothesis.tendsto_norm_div_rpow`.

**Literature-linked results**

- *conjecture, exact match* — States the vertical-line Lindelöf subpolynomial growth hypothesis for the Riemann zeta function at abscissa σ. (1 declaration; Hardy & Littlewood 1916; Patterson 1988)
- *conjecture, exact match* — States the Lindelöf Hypothesis on the critical line Re(s) = 1/2. (1 declaration; Hardy & Littlewood 1916; Patterson 1988)

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*


### Linear Independence Conjecture for Zeros of the Riemann Zeta Function

`PaperLib.NumberTheory.RiemannHypothesis.LinearIndependence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/LinearIndependence.lean) · 6 public theorems · 3 definitions · 213 lines

Flags: states conjecture(s)

This module defines `RiemannZeta.HomogeneousLinearIndependenceConjecture`, the classical homogeneous Linear Independence Conjecture (Wintner 1941; Ingham 1942) asserting that the positive ordinates `γ > 0` of critical-line zeros `1/2 + iγ` of the Riemann zeta function are linearly independent over `ℚ`, together with its strictly stronger inhomogeneous counterpart `RiemannZeta.LinearIndependenceConjecture`, which adjoins `1` to the positive ordinates, and proves foundational algebraic consequences of the inhomogeneous form:

1. `RiemannZeta.LinearIndependenceConjecture.to_homogeneous`: the inhomogeneous conjecture implies the classical homogeneous conjecture.
2. `RiemannZeta.LinearIndependenceConjecture.ordinate_irrational`: no ordinate `γ` of a critical-line zero `1/2 + iγ` is rational.
3. `RiemannZeta.LinearIndependenceConjecture.sub_ne_rat`: no difference `γ₂ - γ₁` between ordinates of critical-line zeros `1/2 + iγ₁` and `1/2 + iγ₂` is a nonzero rational.
4. `RiemannZeta.not_linearIndependenceConjecture_of_rat_sub`: contrapositive refutation whenever two critical-line zero ordinates differ by a nonzero rational.

**Main declarations**

- `RiemannZeta.HomogeneousLinearIndependenceConjecture`: classical Wintner–Ingham linear independence conjecture over `ℚ` for the positive critical-line zero ordinates.
- `RiemannZeta.LinearIndependenceConjecture`: inhomogeneous linear independence conjecture over `ℚ` for `1` together with the positive critical-line zero ordinates.
- `RiemannZeta.linearIndependenceConjecture_def`, `RiemannZeta.linearIndependenceConjecture_iff`: definitional unfolding lemmas.
- `RiemannZeta.LinearIndependenceConjecture.to_homogeneous`: implies the homogeneous form.
- `RiemannZeta.LinearIndependenceConjecture.ordinate_irrational`: irrationality of every critical-line zero ordinate.
- `RiemannZeta.LinearIndependenceConjecture.sub_ne_rat`: non-existence of nonzero rational gaps between critical-line zero ordinates.
- `RiemannZeta.not_linearIndependenceConjecture_of_rat_sub`: refutation lemma from a rational gap.

**Literature-linked results**

- *conjecture, exact match* — States the linear independence conjecture over ℚ for positive imaginary parts of nontrivial zeros of the Riemann zeta function. (1 declaration; Montgomery 1973; Patterson 1988)

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*


### Littlewood's Theorem: Conditional Lindelöf Bounds from the Riemann Hypothesis

`PaperLib.NumberTheory.RiemannHypothesis.Littlewood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/Littlewood.lean) · 16 public theorems · 0 definitions · 944 lines

This module formalizes in Lean with standard axioms Littlewood's conditional uniform subpolynomial upper bounds for both `ζ(s)` and `ζ(s)⁻¹` on closed half-planes `Re(s) ≥ σ₀ > 1 / 2`, vertical-strip convexity bounds across arbitrary left half-planes under `LindelofHypothesis` and `RiemannHypothesis` (reusing `RiemannHypothesis.lindelofHypothesis` from `PaperLib.NumberTheory.RiemannHypothesis.ConditionalBounds`), and unconditional convergence-half-plane reciprocal bounds together with real-axis trivial-zero sharpness witnesses:

1. **Unconditional base cases and real-axis sharpness**: Möbius `L`-series identity `ζ(s)⁻¹ = L(μ, s)` and uniform bound `‖ζ(s)⁻¹‖ ≤ Re ζ(Re s)` on `Re(s) > 1`, together with vanishing `ζ(-2) = 0`, off-axis nonvanishing on `Re(s) ≤ 0`, and punctured blowup `‖ζ(-2 + it)⁻¹‖ → +∞` as `t → 0` (`t ≠ 0`).
2. **Holomorphic logarithm of `ζ` and Borel–Carathéodory bound under `RiemannHypothesis`**: construction of the normalized holomorphic branch of `log ζ` on `{s : ℂ | 1 / 2 < s.re ∧ 2 < s.im}` agreeing with `Complex.log ∘ riemannZeta` on `Re(s) ≥ 2` and satisfying `‖L s‖ ≤ C_δ log t` on concentric discs reaching `Re(s) ≥ 1 / 2 + δ`.
3. **Hadamard three-circles interpolation and Littlewood strip bounds**: subpolynomial growth `‖ζ(σ + it)‖ ≤ C |t|^ε` and `‖ζ(σ + it)⁻¹‖ ≤ C |t|^ε` uniformly for `σ ≥ σ₀ > 1 / 2` and `|t| ≥ 2`, and uniform strip bounds `‖ζ(σ + it)‖ ≤ C |t|^{max(0, 1/2 - σ) + ε}` for `σ ≥ a`, `|t| ≥ 2` under `LindelofHypothesis` and `RiemannHypothesis`.

**Main declarations**

- `RiemannZeta.inv_riemannZeta_eq_LSeries_moebius`, `RiemannZeta.norm_inv_riemannZeta_le_re_of_one_lt`, `RiemannZeta.exists_norm_inv_riemannZeta_vertical_le_of_one_lt`, `RiemannZeta.inv_riemannZeta_vertical_isBigO_one_of_one_lt`, `RiemannZeta.riemannZeta_neg_two`, `RiemannZeta.riemannZeta_ne_zero_of_re_le_zero_of_im_ne_zero`, `RiemannZeta.tendsto_norm_inv_riemannZeta_neg_two_nhdsNE`, `RiemannZeta.not_exists_norm_inv_riemannZeta_neg_two_le`.
- `RiemannHypothesis.exists_holomorphic_log_zeta`, `RiemannHypothesis.exists_log_zeta_bound`.
- `RiemannHypothesis.zeta_bound_of_half_lt`, `RiemannHypothesis.inv_zeta_bound_of_half_lt`, `LindelofHypothesis.zeta_bound_of_half_le`, `LindelofHypothesis.lindelofHypothesisOn_of_half_le`, `LindelofHypothesis.zeta_bound_of_le`, `RiemannHypothesis.zeta_bound_of_le`.

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*


### Mertens, Odd Mertens, and Farey Exponential Sum Equivalences for RH and QRH

`PaperLib.NumberTheory.RiemannHypothesis.Mertens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/Mertens.lean) · 37 public theorems · 2 definitions · 1,362 lines

This module formalizes the classical Littlewood (1912) equivalence between the Quasi-Riemann Hypothesis $\mathrm{QRH}(\beta)$ (`QuasiRiemannHypothesis β`), the classical Riemann Hypothesis (`RiemannHypothesis` at $\beta = 1/2$), power-saving bounds on the Mertens summatory Möbius function $M(n) = \sum_{k=1}^n \mu(k)$ (`moebiusSum`) and odd Mertens function $M_{\mathrm{odd}}(n) = \sum_{1 \le k \le n,\, k \text{ odd}} \mu(k)$ (`oddMoebiusSum`), and the Farey exponential sum $\sum_{r \in \mathcal{F}(Q) \setminus \{0\}} e^{2\pi i r}$ over `Rat.fareyFinset Q \ {0}`:

- **Mertens and odd Mertens functions (`moebiusSum`, `oddMoebiusSum`)**: definitions, small-value evaluations at $0, 1, 2$, step recurrence `moebiusSum_succ`, and unconditional linear bounds `abs_moebiusSum_le` and `abs_oddMoebiusSum_le`;
- **Parity decomposition and asymptotic equivalence**: exact parity identity `moebiusSum_eq_oddMoebiusSum_sub` ($M(n) = M_{\mathrm{odd}}(n) - M_{\mathrm{odd}}(\lfloor n/2 \rfloor)$), dyadic telescoping `oddMoebiusSum_eq_sum_moebiusSum_div_pow`, and Big-$O$ equivalence `moebiusSum_isBigO_iff_oddMoebiusSum_isBigO` for every real exponent $\alpha > 0$;
- **Ramanujan coprime exponential sum and Farey exponential sum**: `sum_coprime_exp_two_pi_I_div` ($\sum_{1 \le k \le q,\, \gcd(k, q) = 1} e^{2\pi i k / q} = \mu(q)$ for $q \ge 1$) and `sum_fareyFinset_sdiff_zero_exp` ($\sum_{r \in \mathcal{F}(Q) \setminus \{0\}} e^{2\pi i r} = M(Q)$ for all $Q \in \mathbb{N}$), plus `sum_fareyFinset_exp` for $Q \ge 1$;
- **Forward analytic direction (`quasiRiemannHypothesis_of_moebiusSum_isBigO`)**: partial summation via `TauCeti.LSeries.differentiableOn_mul_integral_of_isBigO` and analytic continuation of $(s - 1)\zeta(s) G(s) = s - 1$ (`riemannZeta₁`) across $s = 1$ show that $M(n) = O_\varepsilon(n^{\beta + \varepsilon})$ for all $\varepsilon > 0$ implies `QuasiRiemannHypothesis β` for every $\beta \in \mathbb{R}$;
- **Reverse analytic direction (`QuasiRiemannHypothesis.moebiusSum_isBigO`)**: under `QuasiRiemannHypothesis β`, constructing a holomorphic branch of $\log \zeta(s)$ on the simply connected zero-free quadrant $\{\mathrm{Re}(s) > \beta,\, \mathrm{Im}(s) > 1\}$ via `TauCeti.exists_differentiableOn_eqOn_exp_comp`, applying `Complex.borelCaratheodory` and Hadamard's three-circles interpolation to establish `exists_norm_inv_riemannZeta_le_on_strip` ($|\zeta(s)|^{-1} = O(|t|^\eta)$), and shifting `TauCeti.norm_truncatedPerron_LSeries_sub_sum_le` at $x = N + \frac{1}{2}$, $c = 2$, $T = x^3$ to $\mathrm{Re}(s) = \beta + \varepsilon / 2$ via `Complex.integral_boundary_rect_eq_zero_of_differentiableOn` on $(s - 1)\,\zeta_1(s)^{-1}\,x^s / s$ yields $M(n) = O_\varepsilon(n^{\beta + \varepsilon})$;
- **Full equivalences, unconditional base cases, and sharpness witnesses**: `quasiRiemannHypothesis_iff_moebiusSum_isBigO`, `quasiRiemannHypothesis_iff_oddMoebiusSum_isBigO`, `quasiRiemannHypothesis_iff_fareyExpSum_isBigO`, `riemannHypothesis_iff_moebiusSum_isBigO`, `riemannHypothesis_iff_oddMoebiusSum_isBigO`, `riemannHypothesis_iff_fareyExpSum_isBigO`, unconditional $O(n)$ bounds, and unconditional refutations for every $\alpha < 1/2$.

**Main declarations**

- `moebiusSum`, `moebiusSum_def`, `oddMoebiusSum`, `oddMoebiusSum_def`
- `moebiusSum_zero`, `moebiusSum_one`, `moebiusSum_two`, `moebiusSum_succ`, `oddMoebiusSum_zero`, `oddMoebiusSum_one`, `oddMoebiusSum_two`, `abs_moebiusSum_le`, `abs_oddMoebiusSum_le`
- `moebiusSum_eq_oddMoebiusSum_sub`, `oddMoebiusSum_eq_sum_moebiusSum_div_pow`, `moebiusSum_isBigO_iff_oddMoebiusSum_isBigO`
- `sum_coprime_exp_two_pi_I_div`, `sum_fareyFinset_sdiff_zero_exp`, `sum_fareyFinset_exp`
- `exists_norm_inv_riemannZeta_le_on_strip`, `quasiRiemannHypothesis_of_moebiusSum_isBigO`, `QuasiRiemannHypothesis.moebiusSum_isBigO`, `QuasiRiemannHypothesis.oddMoebiusSum_isBigO`, `QuasiRiemannHypothesis.fareyExpSum_isBigO`
- `quasiRiemannHypothesis_iff_moebiusSum_isBigO`, `quasiRiemannHypothesis_iff_oddMoebiusSum_isBigO`, `quasiRiemannHypothesis_iff_fareyExpSum_isBigO`, `RiemannHypothesis.moebiusSum_isBigO`, `RiemannHypothesis.oddMoebiusSum_isBigO`, `RiemannHypothesis.fareyExpSum_isBigO`, `riemannHypothesis_iff_moebiusSum_isBigO`, `riemannHypothesis_iff_oddMoebiusSum_isBigO`, `riemannHypothesis_iff_fareyExpSum_isBigO`
- `moebiusSum_isBigO_one`, `oddMoebiusSum_isBigO_one`, `fareyExpSum_isBigO_one`, `not_moebiusSum_isBigO_of_lt_half`, `not_oddMoebiusSum_isBigO_of_lt_half`, `not_fareyExpSum_isBigO_of_lt_half`

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Báez-Duarte 2002](https://doi.org/10.48550/arxiv.math/0202141), *A strengthening of the Nyman-Beurling criterion for the Riemann Hypothesis*


### Mertens Function Equivalence for the Quasi-Riemann Hypothesis and PNT from $M(x) = o(x)$

`PaperLib.NumberTheory.RiemannHypothesis.MertensEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/MertensEquivalence.lean) · 9 public theorems · 0 definitions · 1,384 lines

This module establishes the classical Littlewood–Titchmarsh equivalence between the Quasi-Riemann Hypothesis `QuasiRiemannHypothesis σ` ($1 / 2 \le \sigma \le 1$) and the Mertens growth bound $M(x) = \sum_{1 \le n \le x} \mu(n) = O(x^{\sigma + \varepsilon})$ for every $\varepsilon > 0$, together with an elementary proof of the Prime Number Theorem $\psi(x) \sim x$ from the sublinear Mertens estimate $M(x) = o(x)$ via Dirichlet's hyperbola method:

1. **Effective truncated Perron bound for bounded arithmetic coefficients**: for any $f : \mathbb{N} \to \mathbb{C}$ with $\lVert f(n) \rVert \le B$ ($B \ge 0$), at half-integers $x = m + 1 / 2$ ($m \ge 2$), $c = 1 + 1 / \log x$, and $T \ge 2$, the truncated Perron integral approximates $\sum_{n=1}^{m} f(n)$ within $O(B\,x \log x / T)$.
2. **Mertens growth from the Quasi-Riemann Hypothesis**: shifting the truncated Perron contour for $\zeta(s)^{-1}$ into the zero-free strip $\mathrm{Re}(s) > \sigma$ using vertical-strip growth bounds for $\zeta(s)^{-1}$ yields $M(x) = O(x^{\sigma + \varepsilon})$ for every $\varepsilon > 0$.
3. **Quasi-Riemann Hypothesis from Mertens growth and full equivalence**: $M(x) = O(x^{\sigma + \varepsilon})$ forces the abscissa of ordinary convergence of $\sum \mu(n) n^{-s}$ to be at most $\sigma$, analytically continuing $\zeta(s)^{-1}$ to $\mathrm{Re}(s) > \sigma$ and ruling out zeros there. This yields full `↔` equivalences for `QuasiRiemannHypothesis σ` ($1 / 2 \le \sigma \le 1$) and `RiemannHypothesis`, plus unconditional base-case ($\sigma = 1$) and sharpness ($\sigma = 1 / 4$) witnesses.
4. **Elementary deduction of $\psi(x) \sim x$ from $M(x) = o(x)$**: applying Dirichlet's two-parameter hyperbola identity to $\mu \ast h$, where $h(n) = \log n - \sigma_0(n) + 2\gamma$ satisfies $S_h(y) = O(\sqrt{y})$ and $S_{\mu \ast h}(x) = \psi(x) - \lfloor x \rfloor + 2\gamma$, yields $\psi(x) \sim x$ directly from $M(x) = o(x)$ without appealing to contour integration or analytic Prime Number Theorem machinery.

**Main declarations**

- `RiemannZeta.exists_perron_bounded_error_le`: effective truncated Perron error bound $O(B\,x \log x / T)$ for uniformly bounded coefficients.
- `QuasiRiemannHypothesis.summatory_moebius_isBigO`: `QuasiRiemannHypothesis σ` ($1 / 2 \le \sigma \le 1$) implies $M(x) = O(x^{\sigma + \varepsilon})$ for every $\varepsilon > 0$.
- `RiemannZeta.quasiRiemannHypothesis_of_summatory_moebius_isBigO`: for $\sigma \ge 0$, $M(x) = O(x^{\sigma + \varepsilon})$ for every $\varepsilon > 0$ implies `QuasiRiemannHypothesis σ`.
- `RiemannZeta.quasiRiemannHypothesis_iff_summatory_moebius_isBigO`, `RiemannZeta.riemannHypothesis_iff_summatory_moebius_isBigO`, `RiemannHypothesis.summatory_moebius_isBigO`: Mertens equivalences for `QuasiRiemannHypothesis` and `RiemannHypothesis`.
- `RiemannZeta.summatory_moebius_isBigO_one_add`, `RiemannZeta.not_summatory_moebius_isBigO_quarter`: unconditional base-case ($\sigma = 1$) and sharpness ($\sigma = 1 / 4$) witnesses.
- `Chebyshev.isEquivalent_psi_id_of_summatory_moebius_isLittleO`: elementary hyperbola-method deduction of $\psi(x) \sim x$ from $M(x) = o(x)$.

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*


### Quantitative Möbius Mollification under the Riemann Hypothesis

`PaperLib.NumberTheory.RiemannHypothesis.MoebiusMollification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/MoebiusMollification.lean) · 6 public theorems · 1 definitions · 919 lines

This module develops the quantitative Perron contour-shift approximation of $1/\zeta(s)$ by truncated Möbius Dirichlet polynomials $$M_N(s) = \sum_{k=1}^N \frac{\mu(k)}{k^s}$$ on the half-plane $\mathrm{Re}(s) > 1/2$ under `RiemannHypothesis`, and proves the resulting $L^2\bigl(\mathbb{R}, \frac{dt}{2\pi}\bigr)$ convergence used in the Báez-Duarte–Bagchi–Noor completeness theorem under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Pointwise convergence for $\mathrm{Re}(s) > 1$** (`RiemannHypothesis.moebiusPartialSum` and `RiemannHypothesis.tendsto_moebiusPartialSum_of_one_lt_re`): unconditionally, $M_N(s) \to \zeta(s)^{-1}$ as $N \to \infty$ whenever $\mathrm{Re}(s) > 1$.
2. **Quantitative vertical-line error bound under RH** (`RiemannHypothesis.exists_bound_moebiusPartialSum_sub_invZeta`): applying Gaussian-smoothed Perron contour shifting (`PaperLib.Beurling.vertical_integral_sub_residue_eq_of_neg_pos`) and the zero-order growth bound on `RiemannHypothesis.invZeta` yields, for any $\delta \in (0, 1/4]$, a constant $C > 0$ such that $$\|M_N(\tfrac{1}{2} + \delta + it) - \mathrm{invZeta}(\tfrac{1}{2} + \delta + it)\| \le C\,(1 + |t|)^{1/8}\,N^{-\delta / 8}$$ uniformly for all $N \ge 1$ and $t \in \mathbb{R}$.
3. **Critical-line $L^2$ mollification convergence** (`RiemannHypothesis.memLp_zetaHalfDiv_mul_moebiusPartialSum_sub_invZeta` and `RiemannHypothesis.tendsto_zetaHalfDiv_mul_moebiusPartialSum_sub_invZeta_Lp`): for fixed $\delta \in (0, 1/4]$, the product $t \mapsto (\zeta(\frac{1}{2} + it)/(\frac{1}{2} + it))(M_N(\frac{1}{2} + \delta + it) - \mathrm{invZeta}(\frac{1}{2} + \delta + it))$ lies in $L^2(\mathbb{R}, \nu_{\mathrm{M}})$ and converges to $0$ in $L^2$-norm as $N \to \infty$.

**Public declarations** (extracted from source; the module docstring lists none)

`moebiusPartialSum`, `moebiusPartialSum_def`, `moebiusPartialSum_zero`, `tendsto_moebiusPartialSum_of_one_lt_re`, `exists_bound_moebiusPartialSum_sub_invZeta`, `memLp_zetaHalfDiv_mul_moebiusPartialSum_sub_invZeta`, `tendsto_zetaHalfDiv_mul_moebiusPartialSum_sub_invZeta_Lp`

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Báez-Duarte 2002](https://doi.org/10.48550/arxiv.math/0202141), *A strengthening of the Nyman-Beurling criterion for the Riemann Hypothesis*; [Conrey 1989](https://doi.org/10.1515/crll.1989.399.1), *More than two fifths of the zeros of the Riemann zeta function are on the critical line*


### The Quasi-Riemann Hypothesis for the Riemann Zeta Function

`PaperLib.NumberTheory.RiemannHypothesis.Quasi` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/Quasi.lean) · 17 public theorems · 1 definitions · 189 lines

Flags: states conjecture(s)

This module formalizes the canonical open-conjecture predicate for the Quasi-Riemann Hypothesis `QuasiRiemannHypothesis β` (asserting that every nontrivial zero of the Riemann zeta function $\zeta(s)$ in the open critical strip $0 < \mathrm{Re}(s) < 1$ satisfies $\mathrm{Re}(s) \le \beta$), together with its functional-equation strip symmetry, right-half-plane nonvanishing equivalence, monotonicity and relations with `RiemannHypothesis` and `GeneralizedRiemannHypothesis`, and unconditional base-case and sharpness witnesses.

**Main declarations**

- `QuasiRiemannHypothesis`, `quasiRiemannHypothesis_def`, `quasiRiemannHypothesis_iff`, `QuasiRiemannHypothesis.re_le`: canonical open-conjecture predicate, unfolding API, and critical-strip eliminator.
- `quasiRiemannHypothesis_iff_strip`, `QuasiRiemannHypothesis.mem_Icc_of_zero`: functional-equation symmetry localizing all critical-strip zeros to $\mathrm{Re}(s) \in [1 - \beta, \beta]$.
- `quasiRiemannHypothesis_iff_ne_zero_of_lt_re`, `QuasiRiemannHypothesis.riemannZeta_ne_zero_of_lt_re`, `QuasiRiemannHypothesis.riemannZeta_ne_zero_of_re_lt`: equivalence with right-half-plane nonvanishing on $\mathrm{Re}(s) > \beta$ (for $\beta \ge 0$) and two-sided nonvanishing eliminators away from $s = 1$.
- `QuasiRiemannHypothesis.mono`, `quasiRiemannHypothesis_half_iff`, `RiemannHypothesis.quasiRiemannHypothesis`, `GeneralizedRiemannHypothesis.quasiRiemannHypothesis`: monotonicity in $\beta$, exact equivalence at $\beta = 1 / 2$ with `RiemannHypothesis`, and implications from `RiemannHypothesis` and `GeneralizedRiemannHypothesis` for $\beta \ge 1 / 2$.
- `quasiRiemannHypothesis_of_one_le`, `quasiRiemannHypothesis_one`, `not_quasiRiemannHypothesis_of_lt_half`, `not_quasiRiemannHypothesis_zero`, `not_quasiRiemannHypothesis_quarter`: unconditional validity for $\beta \ge 1$ and unconditional refutation for all $\beta < 1 / 2$ via Hardy's critical-line zeros (`riemannZetaCriticalLineZero`).

**Literature-linked results**

- *conjecture, exact match* — States the Quasi-Riemann Hypothesis constraining nontrivial zeta zeros to Re(s) ≤ β. (1 declaration; Montgomery 1971; Patterson 1988)

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*


### The Riemann Constant and the Anti-Riemann Hypothesis

`PaperLib.NumberTheory.RiemannHypothesis.RiemannConstant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/RiemannConstant.lean) · 20 public theorems · 3 definitions · 235 lines

Flags: 1 formalization caveat · states conjecture(s)

This module defines the supremum of real parts of nontrivial zeros of the Riemann zeta function, $\Theta := \sup \{ \mathrm{Re}(s) : 0 < \mathrm{Re}(s) < 1,\ \zeta(s) = 0 \}$ (`RiemannZeta.riemannConstant`), together with the extreme boundary predicate `RiemannZeta.AntiRiemannHypothesis` asserting $\Theta = 1$.

**Main declarations**

- `RiemannZeta.criticalStripZeroReSet`, `RiemannZeta.criticalStripZeroReSet_def`, `RiemannZeta.mem_criticalStripZeroReSet_iff`: set of real parts of critical-strip zeros of $\zeta(s)$ and its membership API.
- `RiemannZeta.riemannConstant`, `RiemannZeta.riemannConstant_def`: the Riemann constant $\Theta = \sup \mathrm{criticalStripZeroReSet}$.
- `RiemannZeta.AntiRiemannHypothesis`, `RiemannZeta.antiRiemannHypothesis_def`, `RiemannZeta.antiRiemannHypothesis_iff`: the extreme-abscissa predicate $\Theta = 1$.
- `RiemannZeta.half_mem_criticalStripZeroReSet`, `RiemannZeta.criticalStripZeroReSet_nonempty`, `RiemannZeta.bddAbove_criticalStripZeroReSet`, `RiemannZeta.half_le_riemannConstant`, `RiemannZeta.riemannConstant_le_one`, `RiemannZeta.riemannConstant_mem_Icc`, `RiemannZeta.re_le_riemannConstant_of_zero`, `RiemannZeta.riemannConstant_eq_sSup_all_zeros`: unconditional localization $\Theta \in [1/2, 1]$, universal upper bound on $\mathrm{Re}(s)$ for all zeros of $\zeta$, and equality with the supremum over all zeros.
- `RiemannZeta.riemannConstant_le_iff_quasiRiemannHypothesis`, `RiemannZeta.riemannConstant_eq_half_iff_riemannHypothesis`, `RiemannZeta.riemannConstant_eq_sInf_quasiRiemannHypothesis`: characterizations of `QuasiRiemannHypothesis β`, `RiemannHypothesis`, and $\Theta$ as the infimum of admissible quasi-Riemann abscissae.
- `RiemannZeta.antiRiemannHypothesis_iff_forall_lt_one`, `RiemannZeta.antiRiemannHypothesis_iff_not_quasiRiemannHypothesis`, `RiemannZeta.riemannHypothesis_not_antiRiemannHypothesis`, `RiemannZeta.antiRiemannHypothesis_not_riemannHypothesis`: zero-density characterization of `AntiRiemannHypothesis` and mutual exclusion with `RiemannHypothesis`.

**Literature-linked results**

- *conjecture, exact match* — States the anti-Riemann hypothesis that the supremum of real parts of nontrivial zeta zeros equals 1. (1 declaration; Ingham 1940; Patterson 1988)

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*; [Ingham 1940](https://doi.org/10.1093/qmath/os-11.1.201), *On the estimation of N(sigma, T)*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*


### Simple Zeros of the Riemann Zeta Function and Gamma-Weighted Derivative Series

`PaperLib.NumberTheory.RiemannHypothesis.SimpleZeros` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/SimpleZeros.lean) · 39 public theorems · 3 definitions · 519 lines

Flags: states conjecture(s)

This module formalizes `RiemannZeta.IsNontrivialZero` for nontrivial zeros of $\zeta(s)$ in the open critical strip $0 < \mathrm{Re}(s) < 1$, proves the closed-form derivative formula and unconditional simplicity of every trivial zero $s = -2m$ ($m \ge 1$), and defines the canonical open-conjecture predicates `RiemannZeta.SimpleZerosConjecture` and `RiemannZeta.GammaOverZetaDerivSummableConjecture` with their unconditional equivalences and sub-exponential derivative-bound sufficiency theorems (E. C. Titchmarsh, *The Theory of the Riemann Zeta-Function*, 2nd ed., rev. D. R. Heath-Brown, Oxford Univ. Press, 1986, §§2.12, 9.4, 14.27–14.29; H. L. Montgomery, *Proc. Sympos. Pure Math.* 24, 1973, 181–193; S. M. Gonek, *Mathematika* 36, 1989, 71–88). Every theorem is proved under standard Lean axioms.

**Main declarations**

- `RiemannZeta.IsNontrivialZero`, `RiemannZeta.isNontrivialZero_iff_ne_trivial`, `RiemannZeta.isNontrivialZero_iff_mem_zetaZeroSupport`, `RiemannZeta.IsNontrivialZero.conj`, `RiemannZeta.IsNontrivialZero.one_sub`, `RiemannZeta.IsNontrivialZero.im_ne_zero`, `RiemannZeta.IsNontrivialZero.twenty_seven_halves_lt_abs_im`, `RiemannZeta.exists_isNontrivialZero`, `RiemannZeta.finite_isNontrivialZero_abs_im_le`, `RiemannZeta.riemannHypothesis_iff_isNontrivialZero`.
- `RiemannZeta.deriv_riemannZeta_neg_two_mul_nat`, `RiemannZeta.deriv_riemannZeta_neg_two_mul_nat_ne_zero`, `RiemannZeta.deriv_riemannZeta_neg_two_mul_nat_add_one`, `RiemannZeta.deriv_riemannZeta_neg_two_mul_nat_add_one_ne_zero`.
- `RiemannZeta.SimpleZerosConjecture`, `RiemannZeta.simpleZerosConjecture_iff_forall_ne_one`, `RiemannZeta.simpleZerosConjecture_iff_im_pos`, `RiemannZeta.GammaOverZetaDerivSummableConjecture`, `RiemannZeta.gammaOverZetaDerivSummableConjecture_iff_complex`, `RiemannZeta.gammaOverZetaDerivSummableConjecture_of_exp_bound`, `RiemannZeta.simpleZerosConjecture_of_exp_lower_bound`, `RiemannZeta.gammaOverZetaDerivSummableConjecture_of_exp_lower_bound`.

**Literature-linked results**

- *conjecture, exact match* — States the simple zeros conjecture for nontrivial zeros of the Riemann zeta function. (1 declaration; Montgomery 1973; Conrey 1989)
- *conjecture, exact match* — States the joint simple-zeros and gamma-weighted reciprocal-derivative summability conjecture for nontrivial zeta zeros. (1 declaration; Gonek 1989; Montgomery 1973)

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*; [Montgomery 1973](https://doi.org/10.1090/pspum/024/9944), *The pair correlation of zeros of the zeta function*; [Conrey 1989](https://doi.org/10.1515/crll.1989.399.1), *More than two fifths of the zeros of the Riemann zeta function are on the critical line*; [Gonek 1989](https://doi.org/10.1112/s0025579300013589), *On Negative Moments of the Riemann Zeta‐Function*


### Vertical-Strip Bounds Under the Quasi-Riemann Hypothesis

`PaperLib.NumberTheory.RiemannHypothesis.StripBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/StripBounds.lean) · 9 public theorems · 0 definitions · 800 lines

This module establishes unconditional bounds on $\zeta(s)$, $\zeta(s)^{-1}$, and $(\zeta' / \zeta)(s)$ in the half-plane $\mathrm{Re}(s) \ge 3 / 2$, together with conditional vertical-strip growth estimates under `QuasiRiemannHypothesis σ` ($1 / 2 \le \sigma \le 1$) and the resulting implication to `LindelofHypothesisOn`:

1. **Unconditional bounds on $\mathrm{Re}(s) \ge 3 / 2$**: uniform upper bounds on $\lVert \zeta(s) \rVert$, $\lVert \zeta(s) \rVert^{-1}$ (via the Möbius Dirichlet series), and $\lVert (\zeta' / \zeta)(s) \rVert$ (via the von Mangoldt Dirichlet series).
2. **Conditional strip bounds under `QuasiRiemannHypothesis σ`**: for $1 / 2 \le \sigma \le 1$, $\delta > 0$, and $\varepsilon > 0$, Borel–Carathéodory on a holomorphic logarithm branch combined with Hadamard's three-circles theorem and Cauchy's derivative estimate yields $\lVert \zeta(s) \rVert \le C\,(|\mathrm{Im}(s)| + 2)^{\varepsilon}$, $\lVert \zeta(s) \rVert^{-1} \le C\,(|\mathrm{Im}(s)| + 2)^{\varepsilon}$, and $\lVert (\zeta' / \zeta)(s) \rVert \le C\,\log(|\mathrm{Im}(s)| + 2)$ for $\mathrm{Re}(s) \ge \sigma + \delta$, $|\mathrm{Im}(s)| \ge 1$.
3. **Lindelöf consequences and unconditional witness**: `QuasiRiemannHypothesis σ` ($\sigma \le 1$) implies `LindelofHypothesisOn α` for every $\alpha > \sigma$; `RiemannHypothesis` implies `LindelofHypothesisOn α` for every $\alpha > 1 / 2$; and `quasiRiemannHypothesis_one` specializes to the unconditional bound $\lVert \zeta(s) \rVert^{-1} \le C\,(|\mathrm{Im}(s)| + 2)^{\varepsilon}$ on $\mathrm{Re}(s) \ge 1 + \delta$, $|\mathrm{Im}(s)| \ge 1$.

**Main declarations**

- `RiemannZeta.norm_riemannZeta_le_three_of_three_halves_le_re`, `RiemannZeta.inv_norm_riemannZeta_le_of_three_halves_le_re`, `RiemannZeta.norm_logDeriv_riemannZeta_le_of_three_halves_le_re`: unconditional uniform bounds on $\mathrm{Re}(s) \ge 3 / 2$.
- `QuasiRiemannHypothesis.exists_norm_riemannZeta_le_rpow_of_le_re`, `QuasiRiemannHypothesis.exists_inv_norm_riemannZeta_le_rpow_of_le_re`, `QuasiRiemannHypothesis.exists_norm_logDeriv_riemannZeta_le_log_of_le_re`: conditional vertical-strip growth bounds under `QuasiRiemannHypothesis σ` for $1 / 2 \le \sigma \le 1$.
- `QuasiRiemannHypothesis.lindelofHypothesisOn_of_lt`, `RiemannHypothesis.lindelofHypothesisOn_of_half_lt`, `RiemannZeta.exists_inv_norm_riemannZeta_le_rpow_of_one_lt_re`: implication to vertical-line Lindelöf growth and the unconditional $\mathrm{Re}(s) \ge 1 + \delta$ reciprocal bound.

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Hardy & Littlewood 1916](https://doi.org/10.1007/bf02422942), *Contributions to the theory of the riemann zeta-function and the theory of the distribution of primes*


### Titchmarsh's Horizontal Reciprocal Bound Avoiding Zeta Zeros

`PaperLib.NumberTheory.RiemannHypothesis.Titchmarsh` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/Titchmarsh.lean) · 2 public theorems · 4 definitions · 1,206 lines

This module formalizes in Lean with standard axioms Titchmarsh's conditional horizontal contour-shifting bound for `ζ(σ ± i T_m)⁻¹` (Titchmarsh, *The Theory of the Riemann Zeta-Function*, 2nd ed., Theorem 14.16) on top of the conditional half-plane and strip bounds established in `PaperLib.NumberTheory.RiemannHypothesis.Littlewood`:

1. **Multiscale logarithmic integral averaging**: bounding the Lebesgue integral of `log (1 + 4 δ_k^2 / (y - γ)^2)` across `(T, T + 1)` by `O(δ_k^{1/2})` uniformly in `γ`, and summing across dyadic scales `δ_k = 4^{-(k + 1)}` with weights `(3 / 2)^k` against the local zero-counting bound `O(log T)` to produce an ordinate `T' ∈ (T, T + 1)` avoiding all zeta zero ordinates `{|ρ.im|}` with `G_k(T') ≤ K₀ (2 / 3)^k log T`.
2. **Horizontal crossing and functional-equation extension**: combining the local partial-fraction expansion of `logDeriv riemannZeta` on `closedBall (2 + y * I) 3` with exact integration of `Re (1 / (u + iy - (1/2 + iγ)))` along `[σ, 1/2 + 2 δ_k]` for `|σ - 1/2| ≤ 2 δ_k`, Littlewood's half-plane reciprocal bound on `Re(s) ≥ 1/2 + 2 δ_k`, and Stirling lower bounds on the functional-equation factor `2 (2π)^{-w} Γ(w) cos(π w / 2)` for `σ < 1/2 - 2 δ_k`.
3. **Continuous and universal sequence forms**: establishing both the per-`(a, ε)` continuous-height theorem (`RiemannHypothesis.exists_good_height_and_inv_zeta_bound`) and the single universal sequence theorem (`RiemannHypothesis.exists_good_height_seq_inv_zeta_bound`) producing `T : ℕ → ℝ` (`T m ∈ [m, m + 1]`) independent of `a, b, ε` such that `‖ζ(σ ± i T_m)⁻¹‖ ≤ C_{a,b,ε} T_m^ε` uniformly for all `m ≥ 2` and `σ ∈ [a, b]`.

**Main declarations**

- `RiemannHypothesis.exists_good_height_and_inv_zeta_bound`, `RiemannHypothesis.exists_good_height_seq_inv_zeta_bound`.

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*


### Turán's Localization Criterion for Zero-Free Regions of the Riemann Zeta Function

`PaperLib.NumberTheory.RiemannHypothesis.TuranLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/TuranLocalization.lean) · 34 public theorems · 4 definitions · 475 lines

This module formalizes Turán's semi-global zero-free localization criterion relating local upper bounds on prime Dirichlet exponential sums to local zero-free half-strips of the Riemann zeta function, together with monotonicity properties, unconditional $\mathrm{Re}(s) \ge 1$ base cases, positive and negative non-vacuity witnesses, and (under standard Lean axioms) conditional eliminators:

1. **Canonical predicates**: `TuranPrimeSumBound D E c T β`, `TuranZeroFreeRegion E T β`, `TuranLocalizationCriterionAt D E c T β`, and `TuranLocalizationCriterion`, with `_def` and `_iff` unfolding APIs and conjugate symmetry.
2. **Monotonicity**: monotonicity of `TuranPrimeSumBound` in the constant `c`, logarithmic/power exponents, vertical exponent `E`, and radial parameter `β`, and of `TuranZeroFreeRegion` in `β ^ 2` and `E`.
3. **Unconditional base cases and witnesses**: unconditional validity when `1 - β ^ 2 ≥ 1` (including `β = 0`), non-vacuous positive and negative witnesses for `TuranPrimeSumBound`, a negative witness for `TuranZeroFreeRegion` via `ζ(-2) = 0`, and a small-`T` negative witness for `TuranLocalizationCriterionAt`.
4. **Conditional consequences**: direct, coordinate, negative-imaginary, and `|s.im|` eliminators for `TuranZeroFreeRegion`, `TuranLocalizationCriterionAt`, and `TuranLocalizationCriterion` (including its `E = 1 / 2` specialization).

**Main declarations**

- `TuranPrimeSumBound`, `turanPrimeSumBound_def`, `turanPrimeSumBound_iff`, `TuranZeroFreeRegion`, `turanZeroFreeRegion_def`, `turanZeroFreeRegion_iff`, `turanZeroFreeRegion_iff_re_im`, `turanZeroFreeRegion_iff_neg_im`, `TuranLocalizationCriterionAt`, `turanLocalizationCriterionAt_def`, `turanLocalizationCriterionAt_iff`, `TuranLocalizationCriterion`, `turanLocalizationCriterion_def`, `turanLocalizationCriterion_iff`.
- `turanPrimeSumBound_of_le`, `turanPrimeSumBound_of_exponent_le`, `turanPrimeSumBound_of_E_le`, `turanPrimeSumBound_of_beta_le`, `turanZeroFreeRegion_of_sq_le`, `turanZeroFreeRegion_of_E_le`, `turanZeroFreeRegion_mono`.
- `turanZeroFreeRegion_of_one_le_sub_sq`, `turanZeroFreeRegion_zero`, `turanLocalizationCriterionAt_of_one_le_sub_sq`, `turanLocalizationCriterionAt_zero`, `turanPrimeSumBound_witness`, `not_turanPrimeSumBound_witness`, `not_turanZeroFreeRegion_half_one_two`, `not_turanLocalizationCriterionAt_one_half_one_one_two`.
- `TuranZeroFreeRegion.riemannZeta_ne_zero`, `TuranZeroFreeRegion.riemannZeta_ne_zero_re_im`, `TuranZeroFreeRegion.riemannZeta_ne_zero_of_neg_im`, `TuranZeroFreeRegion.riemannZeta_ne_zero_of_abs_im`, `TuranLocalizationCriterionAt.riemannZeta_ne_zero`, `TuranLocalizationCriterionAt.riemannZeta_ne_zero_of_abs_im`, `TuranLocalizationCriterion.exists_threshold`, `TuranLocalizationCriterion.exists_threshold_half`, `TuranLocalizationCriterion.exists_threshold_zeta_ne_zero`.

**Sources**: [Turán 1984](https://openalex.org/W1496620437), *On a New Method of Analysis and Its Applications*; [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Ingham 1940](https://doi.org/10.1093/qmath/os-11.1.201), *On the estimation of N(sigma, T)*


### Von Koch's Conditional Prime-Counting Error Bounds under the Riemann Hypothesis

`PaperLib.NumberTheory.RiemannHypothesis.VonKoch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/VonKoch.lean) · 13 public theorems · 0 definitions · 835 lines

This module establishes von Koch's (1901) conditional error bounds for Chebyshev's functions $\psi(x)$, $\vartheta(x)$, and the prime-counting function $\pi(\lfloor x \rfloor_+)$ relative to the logarithmic integral $\mathrm{Li}(x)$ and the Cauchy principal-value logarithmic integral $\mathrm{li}(x)$, first under the Quasi-Riemann Hypothesis `QuasiRiemannHypothesis β` for $\frac{1}{2} \le \beta < 1$ and then specializing to the classical `RiemannHypothesis` at $\beta = \frac{1}{2}$.

**Main declarations**

- `RiemannZeta.exists_sum_zetaZeroOrder_div_norm_le`: unconditional bound $\sum_{\rho \in [0, 1] \times [-T', T']} m_\rho / \|\rho\| \le C \log^2(T' + 2)$ for all $T' \ge 2$.
- `QuasiRiemannHypothesis.exists_abs_psi_sub_self_le_rpow_mul_log_sq`, `QuasiRiemannHypothesis.exists_abs_theta_sub_self_le_rpow_mul_log_sq`: $|\psi(x) - x|, |\vartheta(x) - x| \le C x^\beta (\log x)^2$ for $x \ge 2$ under `QuasiRiemannHypothesis β` ($\frac{1}{2} \le \beta < 1$).
- `QuasiRiemannHypothesis.exists_abs_primeCounting_sub_logIntegral_le_rpow_mul_log`, `QuasiRiemannHypothesis.exists_abs_primeCounting_sub_pvLogIntegral_le_rpow_mul_log`: $|\pi(\lfloor x \rfloor_+) - \mathrm{Li}(x)|, |\pi(\lfloor x \rfloor_+) - \mathrm{li}(x)| \le C x^\beta \log x$ for $x \ge 2$ under `QuasiRiemannHypothesis β` ($\frac{1}{2} \le \beta < 1$).
- `RiemannHypothesis.exists_abs_psi_sub_self_le_sqrt_mul_log_sq`, `RiemannHypothesis.exists_abs_theta_sub_self_le_sqrt_mul_log_sq`, `RiemannHypothesis.exists_abs_primeCounting_sub_logIntegral_le_sqrt_mul_log`, `RiemannHypothesis.exists_abs_primeCounting_sub_pvLogIntegral_le_sqrt_mul_log`, and `Asymptotics.IsBigO` versions: von Koch's $\mathcal{O}(\sqrt{x}\log^2 x)$ and $\mathcal{O}(\sqrt{x}\log x)$ error bounds under `RiemannHypothesis`.

**Sources**: [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [von Koch 1901](https://doi.org/10.1007/bf02403071), *Sur la distribution des nombres premiers*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*


### Zero-Density Bounds and the Density Hypothesis for the Riemann Zeta Function

`PaperLib.NumberTheory.RiemannHypothesis.ZeroDensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/ZeroDensity.lean) · 20 public theorems · 3 definitions · 494 lines

Flags: states conjecture(s)

This module formalizes two-parameter zero-density bounds `RiemannZeta.HasZeroDensityBound A B` for the multiplicity-weighted zero-counting function `RiemannZeta.zetaZeroCount σ T` of the Riemann zeta function $\zeta(s)$, together with the canonical open-conjecture predicates for the logarithmic Density Hypothesis (`RiemannZeta.LogDensityHypothesis`) and the $\varepsilon$-form Density Hypothesis (`RiemannZeta.DensityHypothesis`).

**Main declarations**

- `RiemannZeta.HasZeroDensityBound`, `RiemannZeta.hasZeroDensityBound_def`, `RiemannZeta.hasZeroDensityBound_iff`: two-parameter zero-density bound predicate $N(\sigma, T) \le C T^{A(1 - \sigma)} (\log T)^B$ for $T \ge 2$ and $\sigma \ge 1 / 2$, together with its unfolding API.
- `RiemannZeta.zetaZeroCount_eq_zero_of_one_le`, `RiemannZeta.hasZeroDensityBound_iff_le_one`, `RiemannZeta.hasZeroDensityBound_iff_three_le`, `RiemannZeta.HasZeroDensityBound.mono_left`, `RiemannZeta.HasZeroDensityBound.mono_right`: vanishing of $N(\sigma, T)$ for $\sigma \ge 1$, equivalent $\sigma \in [1 / 2, 1]$ and $T \ge 3$ formulations, and monotonicity in $A$ and $B$.
- `RiemannZeta.LogDensityHypothesis`, `RiemannZeta.logDensityHypothesis_def`, `RiemannZeta.logDensityHypothesis_iff`, `RiemannZeta.DensityHypothesis`, `RiemannZeta.densityHypothesis_def`, `RiemannZeta.densityHypothesis_iff`, `RiemannZeta.LogDensityHypothesis.densityHypothesis`, `RiemannZeta.logDensityHypothesis_iff_card`: logarithmic and $\varepsilon$-form Density Hypothesis predicates, their implication, and equivalence between multiplicity-weighted and distinct-zero counts.
- `RiemannZeta.hasZeroDensityBound_two_one_of_riemannHypothesis`, `RiemannZeta.logDensityHypothesis_of_riemannHypothesis`, `RiemannZeta.densityHypothesis_of_riemannHypothesis`, `RiemannZeta.logDensityHypothesis_of_generalizedRiemannHypothesis`: conditional derivations of the $(2, 1)$ zero-density bound and both Density Hypotheses from `RiemannHypothesis` and `GeneralizedRiemannHypothesis`.
- `RiemannZeta.exists_hasZeroDensityBound_twelve_fifths`, `RiemannZeta.not_hasZeroDensityBound_of_neg`, `RiemannZeta.not_hasZeroDensityBound_zero_of_neg`: unconditional Huxley witness at $A = 12 / 5$ and unconditional refutations for $A < 0$ and for $A = 0, B < 0$.

**Literature-linked results**

- *conjecture, exact match* — States the logarithmic zero-density hypothesis for the Riemann zeta function. (1 declaration; Ingham 1940; Huxley 1971)
- *conjecture, exact match* — States the zero-density hypothesis for the Riemann zeta function. (1 declaration; Ingham 1940; Huxley 1971)

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Montgomery 1971](https://doi.org/10.1007/bfb0060851), *Topics in Multiplicative Number Theory*; [Ingham 1940](https://doi.org/10.1093/qmath/os-11.1.201), *On the estimation of N(sigma, T)*; [Huxley 1971](https://doi.org/10.1007/bf01418933), *On the difference between consecutive primes*


### Subpower Vertical Growth on Zero-Free Half-Planes for $\zeta$ and Dirichlet $L$-Functions

`PaperLib.NumberTheory.RiemannHypothesis.ZeroFreeGrowth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/ZeroFreeGrowth.lean) · 8 public theorems · 0 definitions · 789 lines

This module establishes uniform subpower vertical growth bounds for both $\zeta(s)$ and $\zeta(s)^{-1}$ under `QuasiRiemannHypothesis θ`, and for both $L(s, \chi)$ and $L(s, \chi)^{-1}$ under `DirichletCharacter.QuasiRiemannHypothesis χ θ` for nonprincipal Dirichlet characters $\chi \neq 1$, together with holomorphy of the reciprocal functions on $\mathrm{Re}(s) > \theta$ and the twisted Möbius Dirichlet series identity on $\mathrm{Re}(s) > 1$.

**Main declarations**

- `QuasiRiemannHypothesis.exists_norm_riemannZeta_add_inv_le`: under `QuasiRiemannHypothesis θ` ($1/2 \le \theta < 1$), for every $b > \theta$ and $\nu > 0$, $\|\zeta(\sigma + it)\| + \|\zeta(\sigma + it)^{-1}\| \le C (1 + |t|)^\nu$ uniformly for $\sigma \ge b$ and $|t| \ge 4$.
- `QuasiRiemannHypothesis.differentiableOn_invZeta_of_lt_re`, `QuasiRiemannHypothesis.differentiableOn_invZeta`, `QuasiRiemannHypothesis.exists_norm_invZeta_le_of_lt_re`: holomorphy and half-plane subpower growth of `(w - 1) / riemannZeta₁ w` (`RiemannHypothesis.invZeta`) on $\mathrm{Re}(w) > \theta$ for $\theta \ge 0$.
- `DirichletCharacter.QuasiRiemannHypothesis.exists_norm_LFunction_add_inv_le`: under `χ.QuasiRiemannHypothesis θ` ($\chi \neq 1$, $1/2 \le \theta < 1$), for every $b > \theta$ and $\nu > 0$, $\|L(\sigma + it, \chi)\| + \|L(\sigma + it, \chi)^{-1}\| \le C (1 + |t|)^\nu$ uniformly for $\sigma \ge b$ and $|t| \ge 4$.
- `DirichletCharacter.LSeries_moebius_mul_eq_inv_LFunction`: Dirichlet series identity $\sum_{n \ge 1} \mu(n) \chi(n) n^{-s} = L(s, \chi)^{-1}$ for $\mathrm{Re}(s) > 1$.
- `DirichletCharacter.QuasiRiemannHypothesis.differentiableOn_inv_LFunction`, `DirichletCharacter.QuasiRiemannHypothesis.exists_norm_inv_LFunction_le`: holomorphy and half-plane subpower growth of $L(w, \chi)^{-1}$ on $\mathrm{Re}(w) > \theta$ for $\chi \neq 1$.

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Davenport 1980](https://doi.org/10.1007/978-1-4757-5927-3), *Multiplicative Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*


### Power-Saving Summatory Möbius Bounds on Zero-Free Half-Planes

`PaperLib.NumberTheory.RiemannHypothesis.ZeroFreeMobius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/ZeroFreeMobius.lean) · 4 public theorems · 0 definitions · 203 lines

This module derives power-saving upper bounds for the Mertens function $M(x) = \sum_{1 \le n \le x} \mu(n)$ and its Dirichlet-character twists $M(x, \chi) = \sum_{1 \le n \le x} \mu(n)\chi(n)$ from zero-free half-plane hypotheses (`QuasiRiemannHypothesis θ` and `DirichletCharacter.QuasiRiemannHypothesis χ θ` for $\chi \neq 1$), specializing at $\theta = 1/2$ to the classical Riemann Hypothesis and the Generalized Riemann Hypothesis for Dirichlet $L$-functions.

**Main declarations**

- `QuasiRiemannHypothesis.exists_abs_mertens_le`: under `QuasiRiemannHypothesis θ` ($1/2 \le \theta < 1$), for every $\varepsilon > 0$, $|M(x)| \le C x^{\theta + \varepsilon}$ for all $x \ge 1$.
- `RiemannHypothesis.exists_abs_mertens_le`: under `RiemannHypothesis`, $|M(x)| \le C x^{1/2 + \varepsilon}$ for every $\varepsilon > 0$ and all $x \ge 1$.
- `DirichletCharacter.QuasiRiemannHypothesis.exists_norm_moebius_mul_sum_le`: for a nonprincipal Dirichlet character $\chi \neq 1$ modulo $N \ge 1$ satisfying `χ.QuasiRiemannHypothesis θ` ($1/2 \le \theta < 1$), $\left\|\sum_{1 \le n \le x} \mu(n)\chi(n)\right\| \le C x^{\theta + \varepsilon}$ for every $\varepsilon > 0$ and all $x \ge 1$.
- `DirichletCharacter.RiemannHypothesis.exists_norm_moebius_mul_sum_le`: under `χ.RiemannHypothesis` ($\chi \neq 1$), $\left\|\sum_{1 \le n \le x} \mu(n)\chi(n)\right\| \le C x^{1/2 + \varepsilon}$ for every $\varepsilon > 0$ and all $x \ge 1$.

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Tenenbaum 2015](https://doi.org/10.1090/gsm/163), *Introduction to Analytic and Probabilistic Number Theory*; [Montgomery & Vaughan 2006](https://doi.org/10.1017/cbo9780511618314), *Multiplicative Number Theory I*; [Edwards 1974](https://openalex.org/W1538733621), *Riemann's Zeta Function*


### Critical-Line Zeta Ratio Estimates and Reciprocal Zeta Growth under RH

`PaperLib.NumberTheory.RiemannHypothesis.ZetaCriticalRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumberTheory/RiemannHypothesis/ZetaCriticalRatio.lean) · 13 public theorems · 1 definitions · 728 lines

This module establishes the critical-line analytic ingredients needed for Báez-Duarte–Bagchi Möbius mollification under `RiemannHypothesis`, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Uniform critical-line ratio bound** (`RiemannHypothesis.exists_norm_riemannZeta_half_le`): using the local partial-fraction expansion of `logDeriv riemannZeta` (`ZetaLogDeriv`) and monotonicity along horizontal segments $\sigma \mapsto \log\|\zeta(\sigma + it)\| + K(t)\sigma$, for every $\varepsilon > 0$ there exist $\delta_0 \in (0, 1/4]$ and $C > 0$ such that $\|\zeta(\frac{1}{2} + it)\| \le C (1 + |t|)^\varepsilon \|\zeta(\frac{1}{2} + \delta + it)\|$ uniformly for all $0 < \delta \le \delta_0$ and all $t \in \mathbb{R}$.
2. **$L^2$ convergence of the mollified ratio** (`RiemannHypothesis.exists_delta_memLp_and_tendsto_zetaRatioSubDiv_Lp`): since $\{t \in \mathbb{R} : \zeta(\frac{1}{2} + it) = 0\}$ is countable (hence Lebesgue-null), dominated convergence against $L^2(\mathbb{R}, \nu_{\mathrm{M}})$ shows that $(\zeta(\frac{1}{2} + it) / \zeta(\frac{1}{2} + \delta + it) - 1) / (\frac{1}{2} + it) \to 0$ in `MeasureTheory.Lp ℂ 2 mellinVerticalMeasure` as $\delta \to 0^+$.
3. **Holomorphic reciprocal zeta and zero-order vertical growth** (`RiemannHypothesis.invZeta`): under `RiemannHypothesis`, `invZeta w := (w - 1) / riemannZeta₁ w` is holomorphic on $\mathrm{Re}(w) > \frac{1}{2}$, satisfies $\|\mathrm{invZeta}(w)\| \ll_{\sigma_0, \varepsilon} (1 + |\mathrm{Im}(w)|)^\varepsilon$ uniformly on $\mathrm{Re}(w) \ge \sigma_0 > \frac{1}{2}$, and satisfies $\zeta(1 + \delta)^{-1} \to 0$ as $\delta \to 0^+$.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_norm_riemannZeta_half_le`, `countable_setOf_riemannZeta_half_eq_zero`, `volume_setOf_riemannZeta_half_eq_zero`, `exists_norm_riemannZeta_half_add_im_le`, `memLp_zetaHalfDiv_mellinVerticalMeasure`, `exists_delta_memLp_and_tendsto_zetaRatioSubDiv_Lp`, `invZeta`, `invZeta_def`, `invZeta_one`, `invZeta_eq_inv_riemannZeta`, `differentiableOn_invZeta`, `invZeta_eq_LSeries_moebius`, `exists_norm_invZeta_le_of_half_lt_re`, `tendsto_inv_riemannZeta_one_add_zero`

**Sources**: [Titchmarsh & Heath-Brown 1987](https://openalex.org/W2106226212), *The Theory of the Riemann Zeta-Function*; [Patterson 1988](https://doi.org/10.1017/cbo9780511623707), *An Introduction to the Theory of the Riemann Zeta-Function*; [Báez-Duarte 2002](https://doi.org/10.48550/arxiv.math/0202141), *A strengthening of the Nyman-Beurling criterion for the Riemann Hypothesis*; [Li 1997](https://doi.org/10.1006/jnth.1997.2137), *The Positivity of a Sequence of Numbers and the Riemann Hypothesis*


