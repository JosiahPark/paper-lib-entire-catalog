# SDE

Area `PaperLib.Probability.SDE` of DeepMind's PaperLib: 14 modules, 204 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CaratheodoryApprox` | 41 | Radially Truncated Carathéodory Approximations for Multidimensional SDEs |
| `CompletedWienerSpace` | 17 | Completed Canonical Wiener Space, Usual Conditions, and Path-Law Uniqueness |
| `ConcavePrimitives` | 44 | Smooth Concave Steklov Primitives for Lyapunov and Osgood SDE Potentials |
| `DyadicStepEstimate` | 7 | Dyadic One-Step Feynman–Kac Error Estimate for Penalized Parabolic Solutions |
| `KilledParabolicDiffusion` | 7 | Killed Parabolic Diffusions, Dirichlet Fundamental Solutions, and Positive Transition Densities |
| `LanWuEstimates` | 2 | Uniform Lyapunov Non-Explosion and Osgood Cauchy Estimates for Carathéodory SDE Approximations |
| `LanWuExistence` | 1 | Lan–Wu Multidimensional Strong SDE Existence under Local Weak Monotonicity |
| `OrnsteinUhlenbeckLamperti/OrnsteinUhlenbeckDiffusion` | 34 | Linear Gaussian Ornstein–Uhlenbeck Laws, Geometric Brownian Motion, and Lamperti Reduction |
| `ParabolicIncrementEst` | 1 | Deterministic Parabolic `C^{2, γ}` Increment and Good-Step Remainder Bounds |
| `PathwiseFlow` | 23 | Time-Dependent Pathwise Additive-Noise Flows on Compact Horizons |
| `PenalizedFeynmanKac` | 2 | Penalized Feynman–Kac Identification for Killed Drift-Diffusions |
| `PenalizedSemigroupEst` | 21 | Penalized Semigroup Regularity and Filtered Brownian Maximal Estimates |
| `ShiftedSemigroup` | 3 | Joint Continuity of Shifted Markov Semigroups |
| `StrongSolutionMap` | 1 | Yamada–Watanabe Universal Measurable Strong Solution Map |

### Radially Truncated Carathéodory Approximations for Multidimensional SDEs

`PaperLib.Probability.SDE.CaratheodoryApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/CaratheodoryApprox.lean) · 41 public theorems · 9 definitions · 1,397 lines

Constructs the radially truncated Carathéodory approximation scheme $X^{(R, n)}$ on $[0, T]$ for multidimensional Itô SDEs with Carathéodory coefficients $(b, \sigma)$ whose closed-ball suprema `ProbabilityTheory.caratheodoryBallSup b σ R` are locally integrable on $[0, T]$, and proves under standard Lean axioms:

1. **Strictly left-continuous uniform grid floor** (`caratheodoryGridPt`, `caratheodoryGridIdx`, `caratheodoryGridFloor`) partitioning $(0, T]$ into $(t_j, t_{j+1}]$ with $t_j = j T / n$.
2. **Radial truncation bounds** (`caratheodoryTruncDrift`, `caratheodoryTruncSigma`) dominated pointwise by `caratheodoryBallSup b σ R`.
3. **Recursive continuous adapted scheme and semimartingale representation** (`caratheodoryApprox`, `caratheodoryDelay`, `caratheodoryApprox_ae_eq`, `caratheodoryApprox_localIto_ae_eq`).
4. **Uniform-in-$R'$ stopped $L^1$ delay modulus** (`exists_nat_integral_stopped_delay_le`): for every $R > 0$ and $\varepsilon > 0$, there exists $N \ge 1$ such that for all $n \ge N$, all $R' \ge R$, and all $s \in [0, T]$, $\mathbb{E}[\mathbf{1}_{\{s \le \tau_R\}} \|X^{(R', n)}_s - \tilde X^{(R', n)}_s\|] \le \varepsilon$, where $\tau_R = \mathrm{exitBallTime}(X^{(R', n)}, R)$.

**Public declarations** (extracted from source; the module docstring lists none)

`caratheodoryGridPt`, `caratheodoryGridIdx`, `caratheodoryGridFloor`, `caratheodoryTruncDrift`, `caratheodoryTruncSigma`, `caratheodoryApprox`, `caratheodoryDelay`, `exists_nat_integral_stopped_delay_le`

**Sources**: [Lan & Wu 2014](https://doi.org/10.1016/j.spa.2014.07.010), *New sufficient conditions of existence, moment estimations and non confluence for SDEs with non-Lipschitzian coefficients*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


### Completed Canonical Wiener Space, Usual Conditions, and Path-Law Uniqueness

`PaperLib.Probability.SDE.CompletedWienerSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/CompletedWienerSpace.lean) · 17 public theorems · 12 definitions · 1,143 lines

This module constructs the canonical completed $m$-dimensional Wiener probability space in an arbitrary universe `u`, proves that its augmented natural filtration satisfies the usual conditions (completeness and right-continuity), establishes null-augmentation and Doob–Dynkin measurable factorization results for standard Borel codomains, identifies the raw natural filtration with pullbacks of coordinate evaluations on $C([0, T], \mathbb{R}^m)$, and proves uniqueness of the continuous-path law on $C([0, T], \mathbb{R}^m)$ for any filtered independent pre-Brownian motion with almost surely continuous sample paths on a filtration satisfying the usual conditions.

**Main declarations**

- `PaperLib.ProbabilityTheory.CompletedWienerSpace`, `PaperLib.ProbabilityTheory.completedWienerCoord`, `PaperLib.ProbabilityTheory.completedWienerMeasurableSpace`, `PaperLib.ProbabilityTheory.completedWienerMeasure`, `PaperLib.ProbabilityTheory.completedWienerRawFiltration`, `PaperLib.ProbabilityTheory.completedWienerFiltration`: canonical universe-polymorphic completed Wiener space, coordinate Brownian motion, completed ambient $\sigma$-algebra, Wiener measure, and raw and null-augmented natural filtrations.
- `PaperLib.ProbabilityTheory.isFilteredIndepPreBrownian_completedWiener`, `PaperLib.ProbabilityTheory.satisfiesUsualConditions_completedWienerFiltration`, `PaperLib.ProbabilityTheory.completedWienerFiltration_eq_nullAug`: filtered Brownian structure and usual conditions (completeness and right-continuity via Blumenthal-type future-increment independence).
- `PaperLib.ProbabilityTheory.exists_measurable_ae_eq_of_nullAug`, `PaperLib.ProbabilityTheory.exists_measurable_comp_of_measurable_comap`, `PaperLib.ProbabilityTheory.rawWienerFiltration_eq_comap_eval`, `PaperLib.ProbabilityTheory.rawWienerFiltration_eq_comap_continuousPathOnIcc`: null-augmentation modification, Doob–Dynkin factorization, and finite-horizon continuous-path pullback identities.
- `PaperLib.ProbabilityTheory.isProbabilityMeasure_map_continuousPathOnIcc`, `PaperLib.ProbabilityTheory.map_continuousPathOnIcc_eq_completedWiener`: uniqueness of the $C([0, T], \mathbb{R}^m)$ path law for any almost surely continuous filtered independent pre-Brownian motion.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Smooth Concave Steklov Primitives for Lyapunov and Osgood SDE Potentials

`PaperLib.Probability.SDE.ConcavePrimitives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/ConcavePrimitives.lean) · 44 public theorems · 6 definitions · 912 lines

This module constructs $C^2$ concave Steklov-regularized primitives for coercive Lyapunov growth moduli and Osgood local weak-monotonicity moduli in multidimensional stochastic differential equations under standard Lean axioms:

1. **Lyapunov Steklov primitive** (`lyapunovSteklovAvg`, `lyapunovSteklovPrimitive`, `lyapunovComposite`): for a continuous, nondecreasing, nonnegative modulus $\gamma : [0, \infty) \to [0, \infty)$, $\bar{\gamma}(r) = \int_r^{r+1} \gamma(u \vee 0)\, \mathrm{d}u$ is $C^1$ and nondecreasing, $\Phi(r) = \int_0^r (\bar{\gamma}(u) + 1)^{-1}\, \mathrm{d}u$ is $C^2$, concave, satisfies $\Phi'(r)(1 + \gamma(r)) \le 1$, diverges as $r \to \infty$ under $\int_0^\infty (\gamma(r) + 1)^{-1}\,\mathrm{d}r = \infty$, and yields a $C^2$ coercive composite potential $W = \Phi \circ V$ with Itô drift bound $\le f(s)$ under `HasCoerciveLyapunovBound`.
2. **Osgood Steklov primitive** (`osgoodSteklovAvg`, `osgoodSteklovPrimitive`, `osgoodNormSqPotential`): for a continuous, nondecreasing, nonnegative modulus $\eta : [0, 1) \to [0, \infty)$ and $0 < c < 1$, $\delta, \varepsilon > 0$, $\Psi_{c,\delta,\varepsilon}(r) = \int_0^r (\bar{\eta}_{c,\varepsilon}(u) + \delta)^{-1}\, \mathrm{d}u$ is $C^2$, nondecreasing, concave, satisfies $\Psi' \le \delta^{-1}$, $\Psi'(r)\,\eta(r) \le 1$ on $[0, c]$, grows arbitrarily large at any $a \in (0, 1)$ under the Osgood divergence condition, and gives the radial Itô drift bound for $z \mapsto \Psi_{c,\delta,\varepsilon}(\|z\|^2)$.

**Main declarations**

- `PaperLib.ProbabilityTheory.lyapunovSteklovAvg`, `PaperLib.ProbabilityTheory.lyapunovSteklovPrimitive`, `PaperLib.ProbabilityTheory.lyapunovComposite`, `PaperLib.ProbabilityTheory.contDiff_lyapunovSteklovAvg`, `PaperLib.ProbabilityTheory.contDiff_lyapunovSteklovPrimitive`, `PaperLib.ProbabilityTheory.deriv_lyapunovSteklovPrimitive`, `PaperLib.ProbabilityTheory.deriv_lyapunovSteklovPrimitive_mul_one_add_le_one`, `PaperLib.ProbabilityTheory.deriv_deriv_lyapunovSteklovPrimitive_nonpos`, `PaperLib.ProbabilityTheory.tendsto_lyapunovSteklovPrimitive_atTop`, `PaperLib.ProbabilityTheory.contDiff_lyapunovComposite`, `PaperLib.ProbabilityTheory.lyapunovComposite_nonneg`, `PaperLib.ProbabilityTheory.tendsto_lyapunovComposite_cobounded`, `PaperLib.ProbabilityTheory.lyapunovComposite_ito_drift_le`.
- `PaperLib.ProbabilityTheory.osgoodSteklovAvg`, `PaperLib.ProbabilityTheory.osgoodSteklovPrimitive`, `PaperLib.ProbabilityTheory.osgoodNormSqPotential`, `PaperLib.ProbabilityTheory.contDiff_osgoodSteklovPrimitive`, `PaperLib.ProbabilityTheory.deriv_osgoodSteklovPrimitive`, `PaperLib.ProbabilityTheory.deriv_osgoodSteklovPrimitive_le_inv_delta`, `PaperLib.ProbabilityTheory.deriv_osgoodSteklovPrimitive_mul_le_one`, `PaperLib.ProbabilityTheory.deriv_deriv_osgoodSteklovPrimitive_nonpos`, `PaperLib.ProbabilityTheory.exists_osgoodSteklovPrimitive_ge`, `PaperLib.ProbabilityTheory.contDiff_osgoodNormSqPotential`, `PaperLib.ProbabilityTheory.osgoodNormSqPotential_ito_drift_le`.

**Sources**: [Lan & Wu 2014](https://doi.org/10.1016/j.spa.2014.07.010), *New sufficient conditions of existence, moment estimations and non confluence for SDEs with non-Lipschitzian coefficients*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*


### Dyadic One-Step Feynman–Kac Error Estimate for Penalized Parabolic Solutions

`PaperLib.Probability.SDE.DyadicStepEstimate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/DyadicStepEstimate.lean) · 7 public theorems · 1 definitions · 1,235 lines

This module establishes the pathwise localized-SDE increment identity on dyadic grids and the quantitative `O(h^{1 + θ})` one-step Feynman–Kac martingale error estimate for the penalized semigroup solution `penalizedVal Q b k m t φ` evaluated along a filtered drift-diffusion stopped upon exiting `midExhaustion Q k`.

**Main definitions**

- `PaperLib.ProbabilityTheory.dyadicPt`: the dyadic grid point `j * t₁ / 2^n` in `ℝ≥0`.

**Main results**

- `PaperLib.ProbabilityTheory.dyadicPt_coe`, `PaperLib.ProbabilityTheory.dyadicPt_zero`, `PaperLib.ProbabilityTheory.dyadicPt_pow`, `PaperLib.ProbabilityTheory.dyadicPt_mono`, `PaperLib.ProbabilityTheory.dyadicPt_le`, `PaperLib.ProbabilityTheory.dyadicPt_succ_sub`: elementary properties of dyadic grid points.
- `PaperLib.ProbabilityTheory.one_step_feynman_kac_error`: uniform `O((t₁ / 2^n)^{1 + θ})` bound on the expectation of each stopped dyadic increment of the exponentially discounted penalized semigroup value.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*


### Killed Parabolic Diffusions, Dirichlet Fundamental Solutions, and Positive Transition Densities

`PaperLib.Probability.SDE.KilledParabolicDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/KilledParabolicDiffusion.lean) · 7 public theorems · 1 definitions · 920 lines

This module formalizes filtered multidimensional Itô drift-diffusions $\mathrm{d}X_t = b(t, X_t)\,\mathrm{d}t + \mathrm{d}B_t$, connects the double-penalized parabolic Dirichlet fundamental solution `TauCeti.PDE.parabolicDirichletKernel` directly to forward-path and convex-slice strict positivity, proves the Friedman–Ikeda–Watanabe killed-diffusion transition-density identity under standard Lean axioms, and provides standard-Lean-axioms positive and negative witnesses.

**Main definitions**

- `PaperLib.ProbabilityTheory.IsFilteredDriftDiffusion`: filtered probability space `(Ω, ℱ, P)` carrying a continuous `ℱ`-adapted `EuclideanSpace ℝ ι`-valued process `X` driven by an `ℱ`-adapted independent multidimensional Brownian motion `B` with drift `b` on `[0, T]`.

**Main results**

- `PaperLib.ProbabilityTheory.isFilteredDriftDiffusion_iff`, `PaperLib.ProbabilityTheory.IsFilteredDriftDiffusion.isProbabilityMeasure`: definitional characterization and probability-measure projection for `IsFilteredDriftDiffusion`.
- `PaperLib.ProbabilityTheory.parabolicDirichletKernel_pos_of_hasForwardPathIn`, `PaperLib.ProbabilityTheory.parabolicDirichletKernel_pos_of_convex_slices`: direct strict positivity of `TauCeti.PDE.parabolicDirichletKernel` along continuous forward-in-time paths and across convex time slices joined by a continuous interior spine (standard Lean axioms).
- `PaperLib.ProbabilityTheory.friedman_ikeda_watanabe_killed_diffusion_kernel_eq`: theorem identifying the sub-Markov transition law of a filtered drift-diffusion killed upon exiting a bounded open space-time domain `Q` with `TauCeti.PDE.parabolicDirichletKernel Q b`.
- `PaperLib.ProbabilityTheory.exists_filteredDriftDiffusion_piGluedWienerProcess`, `PaperLib.ProbabilityTheory.not_isFilteredDriftDiffusion_diag_brownian`: standard Lean axioms zero-drift canonical Wiener realization and diagonal-coordinate non-independence counterexample.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I. Basic Theory*


### Uniform Lyapunov Non-Explosion and Osgood Cauchy Estimates for Carathéodory SDE Approximations

`PaperLib.Probability.SDE.LanWuEstimates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/LanWuEstimates.lean) · 2 public theorems · 0 definitions · 1,452 lines

This module establishes the two uniform-in-truncation quantitative probability estimates underlying the Lan–Wu multidimensional strong SDE existence theorem under standard Lean axioms:

1. **Uniform-in-truncation Lyapunov non-explosion bound** (`exists_lyapunov_exitBallTime_prob_le`): under `HasCoerciveLyapunovBound`, applying the vector $C^2$ Itô formula to the smooth concave composite potential `lyapunovComposite V γ` stopped at `exitBallTime X R` and controlling the delay error via `exists_nat_integral_stopped_delay_le` yields arbitrarily small exit probabilities uniformly in all sufficiently fine time grids $n \ge N$ and all larger truncation radii $R' \ge R$.
2. **Uniform-in-truncation Osgood Cauchy bound** (`exists_osgood_cauchy_prob_le`): under `HasLocalWeakMonotonicity`, applying the vector $C^2$ Itô formula to the radial Osgood potential `osgoodNormSqPotential` on differences $X^{(R_1, n_1)} - X^{(R_2, n_2)}$ stopped before exiting either ball of radius $R$ or reaching separation $\alpha \in (0, \varepsilon_0)$ yields arbitrarily small uniform-supremum discrepancy probabilities uniformly in $n_1, n_2 \ge N$ and $R_1, R_2 \ge R$.

**Main declarations**

- `PaperLib.ProbabilityTheory.exists_lyapunov_exitBallTime_prob_le`
- `PaperLib.ProbabilityTheory.exists_osgood_cauchy_prob_le`

**Sources**: [Lan & Wu 2014](https://doi.org/10.1016/j.spa.2014.07.010), *New sufficient conditions of existence, moment estimations and non confluence for SDEs with non-Lipschitzian coefficients*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*


### Lan–Wu Multidimensional Strong SDE Existence under Local Weak Monotonicity

`PaperLib.Probability.SDE.LanWuExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/LanWuExistence.lean) · 1 public theorems · 0 definitions · 931 lines

This module proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) the Lan–Wu multidimensional strong SDE existence theorem: on any filtered probability space satisfying the usual conditions carrying a continuous $m$-dimensional Brownian motion $B$, every Carathéodory SDE on $[0, T]$ with locally integrable closed-ball suprema, local weak monotonicity (Osgood modulus), and a coercive $C^2$ Lyapunov generator bound admits an adapted everywhere sample-continuous strong solution.

**Main declarations**

- `PaperLib.ProbabilityTheory.exists_caratheodoryStrongSDE_of_localWeakMonotonicity`

**Sources**: [Lan & Wu 2014](https://doi.org/10.1016/j.spa.2014.07.010), *New sufficient conditions of existence, moment estimations and non confluence for SDEs with non-Lipschitzian coefficients*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*


### Linear Gaussian Ornstein–Uhlenbeck Laws, Geometric Brownian Motion, and Lamperti Reduction

`PaperLib.Probability.SDE.OrnsteinUhlenbeckLamperti.OrnsteinUhlenbeckDiffusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/OrnsteinUhlenbeckLamperti/OrnsteinUhlenbeckDiffusion.lean) · 34 public theorems · 6 definitions · 1,187 lines

This module develops closed-form transition laws, ergodic stationarity, quadratic Wasserstein contraction, geometric Brownian variance and generator formulas, and Lamperti unit-diffusion intertwining for one-dimensional and finite-dimensional stochastic differential equations, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Ornstein–Uhlenbeck transition law, multidimensional coordinates, and variation of constants**: closed-form Gaussian transition law $\mathcal{N}(e^{-\theta t} x_0, \frac{\sigma^2}{2\theta}(1 - e^{-2\theta t}))$, exact first two moments, Chapman–Kolmogorov composition, product-measure coordinate means and diagonal covariances, and pathwise variation-of-constants semigroup and forced linear ODE identities.
2. **Stationary Gaussian invariance, detailed balance, uniqueness, and $W_2$ convergence**: invariance and $L^2(\pi)$-symmetry of $\pi_{\theta,\sigma} = \mathcal{N}(0, \sigma^2/(2\theta))$, uniqueness of $\pi_{\theta,\sigma}$ among Gaussian invariant laws, exponential variance decay, synchronous Gaussian coupling bounds for $W_2(P_t(x_0), P_t(y_0))$ and $W_2(P_t(x_0), \pi)$, and convergence $W_2(P_t(x_0), \pi) \to 0$ as $t \to \infty$.
3. **Geometric Brownian motion variance and generator actions**: exact variance of `TauCeti.Probability.geometricBrownianMotion` and explicit Itô generator actions on $\log$ and power observables.
4. **Lamperti unit-diffusion transform and generator intertwining**: unit-diffusion transform $h(x) = \int_{x_0}^x \sigma(u)^{-1}\,\mathrm{d}u$, first and second derivatives, strict monotonicity, exact reduced-drift and unit-volatility identities, and $C^2$ generator intertwining.

**Main definitions**

- `PaperLib.Probability.SDE.ornsteinUhlenbeckKernelLaw`: closed-form Gaussian transition law $P_t(x_0)$ of the centered one-dimensional Ornstein–Uhlenbeck process.
- `PaperLib.Probability.SDE.multiOUKernelLaw`: multidimensional isotropic Ornstein–Uhlenbeck transition law on $\mathbb{R}^d$ as a product of independent coordinate transition laws.
- `PaperLib.Probability.SDE.multiOUVariationOfConstants`: pathwise variation-of-constants flow $X_t^i = e^{-\theta t}(x_0^i + \sigma I_t^i)$.
- `PaperLib.Probability.SDE.ornsteinUhlenbeckStationaryLaw`: stationary centered Gaussian law $\pi_{\theta,\sigma} = \mathcal{N}(0, \mathrm{toNNReal}(\sigma^2/(2\theta)))$.
- `PaperLib.Probability.SDE.lampertiUnitDiffusionTransform`: Lamperti variance-stabilizing coordinate transform $h(x) = \int_{x_0}^x \sigma(u)^{-1}\,\mathrm{d}u$.

**Main results**

- `PaperLib.Probability.SDE.ornsteinUhlenbeckKernelLaw_chapmanKolmogorov`: Chapman–Kolmogorov semigroup consistency for `ornsteinUhlenbeckKernelLaw`.
- `PaperLib.Probability.SDE.covariance_eval_multiOUKernelLaw`: diagonal covariance of the multidimensional Ornstein–Uhlenbeck transition law.
- `PaperLib.Probability.SDE.hasDerivAt_multiOUVariationOfConstants`: forced linear ODE satisfied by `multiOUVariationOfConstants`.
- `PaperLib.Probability.SDE.ornsteinUhlenbeck_stationaryGaussian_invariance`, `PaperLib.Probability.SDE.ornsteinUhlenbeckKernelLaw_detailedBalance`, `PaperLib.Probability.SDE.ornsteinUhlenbeckKernelLaw_stationaryGaussian_unique`: invariance, reversibility, and Gaussian uniqueness of $\pi_{\theta,\sigma}$.
- `PaperLib.Probability.SDE.wassersteinEDist_two_ornsteinUhlenbeckKernelLaw_le`, `PaperLib.Probability.SDE.wassersteinEDist_two_ornsteinUhlenbeckKernelLaw_stationary_le`, `PaperLib.Probability.SDE.tendsto_wassersteinEDist_two_ornsteinUhlenbeckKernelLaw_stationary`: synchronous Gaussian coupling bounds and convergence to stationarity in $W_2$.
- `PaperLib.Probability.SDE.variance_geometricBrownianMotion`, `PaperLib.Probability.SDE.geometricBrownianGenerator_log`, `PaperLib.Probability.SDE.geometricBrownianGenerator_rpow`: variance of geometric Brownian motion and Itô generator identities on $\log$ and power observables.
- `PaperLib.Probability.SDE.lampertiUnitDiffusionTransform_itoDrift`, `PaperLib.Probability.SDE.lampertiUnitDiffusionTransform_generator_intertwining`: unit-diffusion drift reduction and $C^2$ generator intertwining under the Lamperti transform.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Villani 2008](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport*


### Deterministic Parabolic `C^{2, γ}` Increment and Good-Step Remainder Bounds

`PaperLib.Probability.SDE.ParabolicIncrementEst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/ParabolicIncrementEst.lean) · 1 public theorems · 0 definitions · 690 lines

This module proves deterministic increment and second-order Taylor remainder bounds for elements of `TauCeti.ParabolicC2HolderSpace` and applies them to bound the pathwise one-step Feynman–Kac remainder of the discounted penalized semigroup value `penalizedVal Q b k m t φ` on steps where a continuous trajectory solves the localized drift integral equation.

**Main results**

- `PaperLib.ProbabilityTheory.good_step_pointwise_error`: deterministic pointwise bound on the one-step discounted increment minus its first- and second-order spatial differential martingale terms for a classical backward penalized parabolic solution.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*


### Time-Dependent Pathwise Additive-Noise Flows on Compact Horizons

`PaperLib.Probability.SDE.PathwiseFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/PathwiseFlow.lean) · 23 public theorems · 5 definitions · 776 lines

Flags: 1 formalization caveat

This module develops reusable deterministic and measurable pathwise flow theory on `[0, T]` for scalar time-dependent additive-noise integral equations `γ(t) = x₀ + ∫₀ᵗ a(s, γ(s)) ds + (w(t) - w(0))`:

1. **Integral-equation predicate (`PaperLib.ProbabilityTheory.SolvesTimeDepAdditiveEqOn`)**: defines continuous-path solutions on `[0, T]` with definitional unfolding, `@[grind =]` characterization, projection accessors, `t = 0` evaluation, and downward horizon restriction (`.mono_horizon`).
2. **Quantitative Grönwall stability, uniqueness, and a priori bounds**: proves quantitative Grönwall stability `abs_sub_le_of_solvesTimeDepAdditiveEqOn` across different initial states, time-dependent drifts, and driving paths via `TauCeti.le_mul_exp_of_le_add_mul_integral`, pathwise uniqueness `eqOn_of_solvesTimeDepAdditiveEqOn`, and the uniform exponential growth bound `abs_le_of_solvesTimeDepAdditiveEqOn`.
3. **Bielecki-weighted pathwise flow (`PaperLib.ProbabilityTheory.timeDepAdditiveFlow`)**: proves existence (`exists_solvesTimeDepAdditiveEqOn`) via a Bielecki-weighted `exp (-2 * k * t)` Banach contraction on `C(Set.Icc 0 T, ℝ)`, constructs `timeDepAdditiveFlow`, establishes its integral equation, uniqueness, causality (`timeDepAdditiveFlow_congr_on_Icc`), Lipschitz stability in `(x₀, w)` (`abs_timeDepAdditiveFlow_sub_le`), continuity of the induced path-space evaluation map `C(Set.Icc 0 t, ℝ) → ℝ`, and `ℱ`-adapted measurability (`stronglyMeasurable_timeDepAdditiveFlow`) via `ContinuousMap.measurable_iff_eval`.
4. **Non-vacuity and linear ODE witnesses**: supplies positive and negative witnesses (`exists_solvesTimeDepAdditiveEqOn_and_not`) and private/example verification for the genuinely time-dependent linear ODE `a(t, x) = 2 * t * x`.

**Main declarations**

- `PaperLib.ProbabilityTheory.SolvesTimeDepAdditiveEqOn`, `PaperLib.ProbabilityTheory.solvesTimeDepAdditiveEqOn_def`, `PaperLib.ProbabilityTheory.solvesTimeDepAdditiveEqOn_iff`, `PaperLib.ProbabilityTheory.SolvesTimeDepAdditiveEqOn.continuousOn`, `PaperLib.ProbabilityTheory.SolvesTimeDepAdditiveEqOn.eq_add_integral`, `PaperLib.ProbabilityTheory.SolvesTimeDepAdditiveEqOn.apply_zero`, `PaperLib.ProbabilityTheory.SolvesTimeDepAdditiveEqOn.mono_horizon`: pathwise time-dependent additive-noise integral equation predicate and API.
- `PaperLib.ProbabilityTheory.abs_sub_le_of_solvesTimeDepAdditiveEqOn`, `PaperLib.ProbabilityTheory.eqOn_of_solvesTimeDepAdditiveEqOn`, `PaperLib.ProbabilityTheory.abs_le_of_solvesTimeDepAdditiveEqOn`: quantitative Grönwall stability, uniqueness, and uniform exponential growth bounds.
- `PaperLib.ProbabilityTheory.exists_solvesTimeDepAdditiveEqOn`, `PaperLib.ProbabilityTheory.timeDepAdditiveFlow`, `PaperLib.ProbabilityTheory.timeDepAdditiveFlow_def`, `PaperLib.ProbabilityTheory.timeDepAdditiveFlow_of_not`, `PaperLib.ProbabilityTheory.timeDepAdditiveFlow_zero`, `PaperLib.ProbabilityTheory.continuous_timeDepAdditiveFlow`, `PaperLib.ProbabilityTheory.solvesTimeDepAdditiveEqOn_timeDepAdditiveFlow`, `PaperLib.ProbabilityTheory.eqOn_timeDepAdditiveFlow_of_solvesTimeDepAdditiveEqOn`, `PaperLib.ProbabilityTheory.timeDepAdditiveFlow_congr_on_Icc`, `PaperLib.ProbabilityTheory.abs_timeDepAdditiveFlow_sub_le`, `PaperLib.ProbabilityTheory.abs_timeDepAdditiveFlow_le`, `PaperLib.ProbabilityTheory.continuous_timeDepAdditiveFlow_pathMap`, `PaperLib.ProbabilityTheory.stronglyMeasurable_timeDepAdditiveFlow`, `PaperLib.ProbabilityTheory.stronglyMeasurable_timeDepAdditiveFlow_of_nonneg`: Bielecki flow construction, causality, stability, growth bounds, and filtration measurability.
- `PaperLib.ProbabilityTheory.exists_solvesTimeDepAdditiveEqOn_and_not`: non-vacuity witness.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Hartman 2002](https://doi.org/10.1137/1.9780898719222), *Ordinary Differential Equations*; [Sussmann 1978](https://doi.org/10.1214/aop/1176995608), *On the Gap Between Deterministic and Stochastic Ordinary Differential Equations*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Davie 2007](https://doi.org/10.1093/imrn/rnm124), *Uniqueness of Solutions of Stochastic Differential Equations*; [Catellier & Gubinelli 2016](https://doi.org/10.1016/j.spa.2016.02.002), *Averaging along irregular curves and regularisation of ODEs*; [Krylov & Röckner 2004](https://doi.org/10.1007/s00440-004-0361-z), *Strong solutions of stochastic equations with singular time dependent drift*


### Penalized Feynman–Kac Identification for Killed Drift-Diffusions

`PaperLib.Probability.SDE.PenalizedFeynmanKac` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/PenalizedFeynmanKac.lean) · 2 public theorems · 0 definitions · 1,273 lines

This module passes from the one-step dyadic Feynman–Kac error estimate `PaperLib.ProbabilityTheory.one_step_feynman_kac_error` through the stopped dyadic telescoping argument and the limits `n → ∞`, `m → ∞`, `t₁ ↑ t`, and `k → ∞` to identify the killed drift-diffusion expectation of a compactly supported continuous test function `φ` with the integral against `TauCeti.PDE.parabolicDirichletKernel`.

**Main results**

- `PaperLib.ProbabilityTheory.measurableSet_stay_in_bounded_open`: measurability of the event that a continuous path remains in a bounded open space-time domain `Q` over `[0, t]`.
- `PaperLib.ProbabilityTheory.integral_killed_drift_diffusion_eq_parabolicDirichletKernel`: for any `[0, 1]`-valued continuous test function `φ` compactly supported in `spaceTimeSlice Q t`, the expectation of `φ (X_t)` on the event `{X_0 ∈ A ∧ ∀ s ∈ [0, t], (s, X_s) ∈ Q}` equals the iterated integral against `parabolicDirichletKernel Q b 0 (X_0) t y * φ y`.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*


### Penalized Semigroup Regularity and Filtered Brownian Maximal Estimates

`PaperLib.Probability.SDE.PenalizedSemigroupEst` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/PenalizedSemigroupEst.lean) · 21 public theorems · 3 definitions · 1,222 lines

This module establishes the analytic and probabilistic estimates underpinning the penalized Feynman–Kac proof for killed parabolic diffusions:

1. **Calculus & Taylor Remainder Bounds**: Young-type `rpow` bounds (`rpow_two_add_le`, `rpow_le_of_le_two`), exponential remainder (`abs_exp_neg_sub_one_add_le`), adaptedness of interval integrals (`measurable_intervalIntegral_of_continuous_adapted`), and a second-order Taylor remainder bound under Hölder Hessian (`taylor_two_holder_remainder`).
2. **Penalized Semigroup Regularity & Exterior Decay**: representation of `penalizedVal` as an element of `ParabolicC2HolderSpace` solving the backward penalized PDE on strict sub-slabs (`exists_parabolicC2Holder_penalizedVal`), and uniform exterior killing decay outside `midExhaustion Q k` (`uniform_exterior_killing_penalizedVal`).
3. **Filtered Multidimensional Brownian Estimates**: increment orthogonality, second/fourth moment bounds, Doob `L^4` maximal tail bounds (`measure_exists_norm_brownianVec_sub_ge_le`), and an integrable running-supremum `L^1` bound (`exists_sup_norm_brownianVec_sub_bound`).

**Public declarations** (extracted from source; the module docstring lists none)

`rpow_two_add_le`, `rpow_le_of_le_two`, `abs_exp_neg_sub_one_add_le`, `measurable_intervalIntegral_of_continuous_adapted`, `taylor_two_holder_remainder`, `penalizedVal`, `penalizedVal_eq_leviSemigroup`, `penalizedVal_of_le`, `exists_stage_drift_pot`, `leviSemigroup_eq_integral_kernel`, `penalizedVal_bounds`, `continuousOn_penalizedVal`, `exists_parabolicC2Holder_penalizedVal`, `midExhaustion`, `isOpen_midExhaustion`, `closure_domainExhaustion_subset_midExhaustion`, `uniform_exterior_killing_penalizedVal`, `brownianVec`, `brownianVec_apply`, `integral_mul_brownian_sub_eq_zero`, `integral_mul_brownian_sub_mul_sub`, `integrable_norm_pow_brownianVec_sub`, `measure_exists_norm_brownianVec_sub_ge_le`, `exists_sup_norm_brownianVec_sub_bound`

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*


### Joint Continuity of Shifted Markov Semigroups

`PaperLib.Probability.SDE.ShiftedSemigroup` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/ShiftedSemigroup.lean) · 3 public theorems · 0 definitions · 378 lines

This module establishes $L^2$ Cauchy--Schwarz expectation bounds on measure spaces and joint space-time continuity on $[0, T'] \times E$ for shifted Markov semigroup functionals `(r, y) ↦ ∫ ω, ψ (r + δ) (X r y (r + δ) ω) ∂(P r y)` over a normed additive commutative group `E`.

**Main results**

- `PaperLib.ProbabilityTheory.integral_le_sqrt_integral_sq_of_integrable`: probability-space $L^1$--$L^2$ bound `∫ x, f x ∂μ ≤ Real.sqrt (∫ x, f x ^ 2 ∂μ)`.
- `PaperLib.ProbabilityTheory.abs_integral_mul_le_mul_sqrt`: weighted $L^2$ Cauchy--Schwarz integral bound `|∫ ω, h ω ∂μ| ≤ c * Real.sqrt a * Real.sqrt b`.
- `PaperLib.ProbabilityTheory.continuousOn_shifted_semigroup`: joint continuity on `Icc 0 T' ×ˢ Set.univ` of the shifted Markov semigroup expectation under uniform spatial Lipschitz and temporal $1/2$-Hölder regularity.

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*


### Yamada–Watanabe Universal Measurable Strong Solution Map

`PaperLib.Probability.SDE.StrongSolutionMap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/SDE/StrongSolutionMap.lean) · 1 public theorems · 3 definitions · 1,069 lines

This module proves the Yamada–Watanabe universal measurable strong solution map theorem for multidimensional Carathéodory Itô stochastic differential equations on a finite horizon $[0, T]$ unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.ProbabilityTheory.exists_strongSolutionMap_of_strongExistence_pathwiseUniqueness`

**Sources**: [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


