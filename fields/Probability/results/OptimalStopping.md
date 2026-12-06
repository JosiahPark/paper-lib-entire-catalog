# Optimal Stopping

Area `PaperLib.Probability.OptimalStopping` of DeepMind's PaperLib: 24 modules, 1,025 public theorems, 184 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BrownianExitIdentities` | 5 | Exact Brownian Exit and Post-Exit Quadratic Cost Identities |
| `BrownianExitTimes` | 36 | Brownian Exit and Post-Exit Stopping Times, Almost-Sure Finiteness, and Laplace Transforms |
| `BrownianOptionalSampling` | 24 | Brownian Martingales, Quadratic Running-Cost IBP, and Continuous-Time Optional Sampling |
| `ConcaveMollification` | 16 | Piecewise-`C²` Polynomial Mollification for Geometric Brownian Motion Operators |
| `DayanikKaratzas` | 126 | Dayanik–Karatzas Geometric Framework for Brownian Optimal Stopping |
| `DiscountedVerification` | 2 | Discounted Superharmonic Verification for Piecewise-`C²` Optimal Stopping |
| `DoubleTangency` | 77 | Parametric Double-Tangency Implicit Function Theory and Chord Envelopes |
| `DriftedBrownianExit` | 38 | Drifted Brownian Exit Times, Exponential Integrability, and Laplace Transforms |
| `FreeBoundary` | 39 | Parabolic Free-Boundary Continuation and Obstacle Equations |
| `KhasminskiiBound` | 39 | Continuous-Time Khasminskii Exponential Moment Bounds and Markov Grid Iteration |
| `OddsTheorem` | 80 | Bruss's Odds Theorem of Optimal Stopping |
| `ProphetCascade` | 49 | Power-Cascade Bounds for Nonnegative I.I.D. Prophet Inequalities |
| `ProphetInequality` | 7 | Prophet Inequalities for Nonnegative I.I.D. Random Variables |
| `RandomIntervention` | 52 | Random-Intervention and Sampled Stopping Times |
| `RandomizedStopping` | 28 | Randomized Hazard Stopping Times, Regularized Payoffs, and Empirical Hoeffding Bounds |
| `RelativeRanks` | 55 | Relative Ranks, Rényi's Independence Theorem, and the Candidate Markov Chain |
| `RelaxedStopping` | 56 | Relaxed Stopping Rules, Sequential Hazard Weights, and Snell Convexification |
| `ReservationThreshold` | 65 | Stationary Threshold Optimal Stopping and Reservation Indices |
| `SecretaryProblem` | 26 | The Classical Rank-Based Secretary Problem |
| `SmoothFit` | 30 | Smooth-Fit Boundary Identities and Convex Stopping Payoffs |
| `SnellEnvelope` | 47 | Finite-Horizon Optimal Stopping and the Snell Envelope |
| `SnellProphet/ExtremalStoppingRules` | 70 | Extremal Optimal Stopping Rules, Doob Decomposition of the Snell Envelope, and Markovian Bellman |
| `SnellProphet/ProphetInequalityWald` | 26 | Krengel–Sucheston–Garling Prophet Inequality and Wald's Stopped-Sum Identities |
| `StoppedMeasureChange` | 32 | Dyadic Stopping-Time Approximations and Stopped Change of Measure |

### Exact Brownian Exit and Post-Exit Quadratic Cost Identities

`PaperLib.Probability.OptimalStopping.BrownianExitIdentities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/BrownianExitIdentities.lean) · 5 public theorems · 0 definitions · 975 lines

Exact expected discounted payoff and quadratic running-cost identities for a continuous filtered pre-Brownian motion `IsFilteredPreBrownianReal ℱ W P` at one-sided hitting times, two-sided interval exit times, and two-stage post-exit lower-hitting times.

**Main declarations**

- All declarations live in `ProbabilityTheory` (zero proxy structs, zero stochastic integrals):
- **One-sided exit cost**: `expected_lowerHit_quadratic_cost`.
- **Two-sided interval exit identities**: `expected_twoSided_exit_harmonic`, `expected_twoSided_exit_cost`.
- **Two-stage post-exit stopping identities on exit events**: `setIntegral_exp_neg_mul_postUpperLowerHitTime`, `setIntegral_postUpperHit_quadratic_cost`.

**Sources**: [Kac 1949](https://doi.org/10.1090/s0002-9947-1949-0027960-x), *On Distributions of Certain Wiener Functionals*; [Dayanik & Karatzas 2003](https://doi.org/10.1016/s0304-4149(03)00076-0), *On the optimal stopping problem for one-dimensional diffusions*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*


### Brownian Exit and Post-Exit Stopping Times, Almost-Sure Finiteness, and Laplace Transforms

`PaperLib.Probability.OptimalStopping.BrownianExitTimes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/BrownianExitTimes.lean) · 36 public theorems · 4 definitions · 755 lines

One-sided, two-sided, and two-stage post-exit hitting stopping times for a continuous adapted process `W : ℝ≥0 → Ω → ℝ` on a raw filtration `ℱ`, together with pathwise boundary specifications, stopping-time and measurability theorems, almost-sure finiteness, and exact one-sided Laplace transforms for a filtered pre-Brownian motion `IsFilteredPreBrownianReal ℱ W P`.

**Main declarations**

- All declarations live in `ProbabilityTheory` (zero proxy structs):
- **Stopping time definitions**: `lowerHitTime`, `lowerHitTime_def`, `upperHitTime`, `upperHitTime_def`, `exitIntervalTime`, `exitIntervalTime_def`, `postUpperLowerHitTime`, `postUpperLowerHitTime_def`, `lowerHitTime_eq_upperHitTime_neg`.
- **Pathwise specifications and bounds**: `upperHitTime_spec_of_lt_top`, `lowerHitTime_spec_of_lt_top`, `add_le_of_le_upperHitTime`, `le_add_of_le_lowerHitTime`, `exitIntervalTime_bounds_of_le`, `upperHitTime_le_postUpperLowerHitTime`, `postUpperLowerHitTime_eq_upperHitTime_of_le`, `postUpperLowerHitTime_spec_of_lt_top`, `le_add_of_le_postUpperLowerHitTime`, `postUpperLowerHitTime_le_lowerHitTime_of_le`.
- **Raw-filtration stopping-time and measurability properties**: `isStoppingTime_upperHitTime`, `isStoppingTime_lowerHitTime`, `isStoppingTime_exitIntervalTime`, `isStoppingTime_postUpperLowerHitTime`, `measurable_upperHitTime`, `measurable_lowerHitTime`, `measurable_exitIntervalTime`, `measurable_postUpperLowerHitTime`.
- **One-sided Laplace transforms and almost-sure finiteness**: `integral_indicator_exp_neg_mul_upperHitTime`, `ae_upperHitTime_lt_top`, `ae_lowerHitTime_lt_top`, `ae_exitIntervalTime_lt_top`, `ae_postUpperLowerHitTime_lt_top`, `integral_exp_neg_mul_upperHitTime`, `integral_exp_neg_mul_lowerHitTime`.
- **Non-vacuity witnesses**: `upperHitTime_linear_witness`, `postUpperLowerHitTime_tent_witness`.

**Sources**: [Kac 1949](https://doi.org/10.1090/s0002-9947-1949-0027960-x), *On Distributions of Certain Wiener Functionals*; [Dayanik & Karatzas 2003](https://doi.org/10.1016/s0304-4149(03)00076-0), *On the optimal stopping problem for one-dimensional diffusions*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*


### Brownian Martingales, Quadratic Running-Cost IBP, and Continuous-Time Optional Sampling

`PaperLib.Probability.OptimalStopping.BrownianOptionalSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/BrownianOptionalSampling.lean) · 24 public theorems · 2 definitions · 997 lines

Probabilistic foundation connecting `PaperLib.Probability.OptimalStopping.DayanikKaratzas` fundamental solutions (`brownianPhi`, `brownianPsi`) and the quadratic running-cost potential `quadraticRunningCostPotential` to a filtered pre-Brownian motion `TauCeti.Probability.IsFilteredPreBrownianReal ℱ W P` with continuous sample paths on `[0, ∞)`, together with continuous-time optional sampling on raw filtrations via dyadic ceiling approximations.

**Main declarations**

- All declarations live in `ProbabilityTheory` (zero proxy structs, zero stochastic integrals):
- **Discounted exponential martingales and negation symmetry**: `isFilteredPreBrownianReal_neg`, `discountedBrownianPsi_eq_mul_exponentialMartingale`, `discountedBrownianPhi_eq_mul_exponentialMartingale`, `martingale_discountedBrownianPsi`, `martingale_discountedBrownianPhi`.
- **Quadratic running-cost integration-by-parts martingale and local domination**: `quadraticPotentialMartingale`, `quadraticPotentialMartingale_def`, `quadraticPotentialMartingale_zero`, `quadraticPotentialMartingale_nonneg`, `continuous_quadraticPotentialMartingale`, `integrable_add_sq_of_isFilteredPreBrownianReal`, `setIntegral_add_sq_of_isFilteredPreBrownianReal`, `martingale_quadraticPotentialMartingale`, `exists_integrable_bound_exponentialMartingale`, `exists_integrable_bound_quadraticPotentialMartingale`.
- **Continuous-time optional sampling (unconditional and on stopping-time events)**: `stoppedValueReal`, `stoppedValueReal_def`, `stoppedValueReal_coe`, `stoppedValueReal_top`, `stoppedValueReal_eq_stoppedValue_of_ne_top`, `integral_stoppedValue_min_eq_of_dominated`, `integral_stoppedValueReal_eq_of_dominated`, `setIntegral_stoppedValue_min_eq_of_le_of_dominated`, `setIntegral_stoppedValueReal_eq_of_le_of_dominated`.
- **Non-vacuity witnesses**: `quadraticPotentialMartingale_zero_process_witness`, `stoppedValueReal_witness`.

**Sources**: [Dayanik & Karatzas 2003](https://doi.org/10.1016/s0304-4149(03)00076-0), *On the optimal stopping problem for one-dimensional diffusions*; [Kac 1949](https://doi.org/10.1090/s0002-9947-1949-0027960-x), *On Distributions of Certain Wiener Functionals*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Le Gall 2016](https://doi.org/10.1007/978-3-319-31089-3), *Brownian Motion, Martingales, and Stochastic Calculus*


### Piecewise-`C²` Polynomial Mollification for Geometric Brownian Motion Operators

`PaperLib.Probability.OptimalStopping.ConcaveMollification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/ConcaveMollification.lean) · 16 public theorems · 3 definitions · 1,134 lines

Explicit `C²` polynomial B-spline mollifier `polyMollifierKernel`, the geometric Brownian motion infinitesimal generator `gbmOperator`, uniform approximation `abs_polyMollify_sub_le_of_compact`, the concave-kink verification bound `gbmOperator_polyMollify_le`, and the convex-kink sharpness witness `exists_not_gbmOperator_polyMollify_le_convex_kink`.

**Main declarations**

- `ProbabilityTheory.polyMollifierKernel`, `ProbabilityTheory.contDiff_polyMollifierKernel`, `ProbabilityTheory.integral_polyMollifierKernel`: compactly supported `C²` polynomial kernel.
- `ProbabilityTheory.gbmOperator`: Black–Scholes / geometric Brownian motion differential operator.
- `ProbabilityTheory.polyMollify`, `ProbabilityTheory.contDiffOn_polyMollify`, `ProbabilityTheory.deriv_polyMollify`, `ProbabilityTheory.deriv_deriv_polyMollify`, `ProbabilityTheory.abs_polyMollify_sub_le_of_compact`, `ProbabilityTheory.gbmOperator_polyMollify_le`: smooth approximation of piecewise-`C²` functions with concave kinks.
- `ProbabilityTheory.exists_not_gbmOperator_polyMollify_le_convex_kink`: sharpness witness showing that omitting concave-kink ordering (`dR ≤ dL`) falsifies `gbmOperator_polyMollify_le`.

**Sources**: [Jacka 1991](https://doi.org/10.1111/j.1467-9965.1991.tb00007.x), *Optimal Stopping and the American Put*; [Carr, Jarrow & Myneni 1992](https://doi.org/10.1111/j.1467-9965.1992.tb00040.x), *Alternative Characterizations of American Put Options*; [Lamberton 2002](https://doi.org/10.1007/s00245-001-0033-7), *Brownian Optimal Stopping and Random Walks*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Bensoussan & Lions 1982](https://doi.org/10.1016/s0168-2024(08)x7013-4), *Applications of Variational Inequalities in Stochastic Control*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


### Dayanik–Karatzas Geometric Framework for Brownian Optimal Stopping

`PaperLib.Probability.OptimalStopping.DayanikKaratzas` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/DayanikKaratzas.lean) · 126 public theorems · 17 definitions · 1,064 lines

One-dimensional Dayanik–Karatzas scale transformation and greatest non-positive convex minorant framework for discounted Brownian optimal stopping ($\alpha > 0$): generator $\mathcal{G}$, resolvent $\mathcal{G} - \alpha$, fundamental solutions $\phi_\alpha, \psi_\alpha$, scale ratio $F_\alpha = \psi_\alpha/\phi_\alpha$, order isomorphism $\mathbb{R} \simeq_o (0, \infty)$, forward/inverse transforms, first/second-derivative formulas, convexity transfer, horizontal-ray and double-tangency greatest non-positive convex minorants, quadratic running-cost potential, and positive/negative non-vacuity witnesses.

**Main declarations**

- `brownianGenerator`, `brownianResolvent`, `brownianDecayRate`, `brownianPhi`, `brownianPsi`, `brownianResolvent_brownianPhi`, `brownianResolvent_brownianPsi`.
- `brownianScaleRatio`, `brownianScaleRatioInv`, `brownianScaleOrderIso`, `dayanikTransform`, `dayanikInverseTransform`.
- `hasDerivAt_dayanikTransform`, `hasDerivAt_deriv_dayanikTransform`, `deriv_deriv_dayanikTransform_{pos,neg,eq_zero,nonneg,nonpos}_iff`, `{convex,concave,strictConvex,strictConcave}On_dayanikTransform_of_resolvent_*`, `hasDerivAt_dayanikInverseTransform`, `brownianResolvent_dayanikInverseTransform`, `brownianResolvent_dayanikInverseTransform_affine`.
- `IsNonposConvexMinorantOn`, `IsGreatestNonposConvexMinorantOn`, `antitoneOn_Ici_of_convexOn_bddAbove`, `horizontalRayMinorant`, `chordLine`, `doubleTangencyMinorant`, `quadraticRunningCostPotential`.

**Sources**: [Dayanik & Karatzas 2003](https://doi.org/10.1016/s0304-4149(03)00076-0), *On the optimal stopping problem for one-dimensional diffusions*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*


### Discounted Superharmonic Verification for Piecewise-`C²` Optimal Stopping

`PaperLib.Probability.OptimalStopping.DiscountedVerification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/DiscountedVerification.lean) · 2 public theorems · 0 definitions · 795 lines

Superharmonic discounted stopped-expectation verification theorem `expected_discounted_stopped_le_of_piecewise_concavity` on geometric Brownian motion, proved via polynomial mollification (`PaperLib.Probability.OptimalStopping.ConcaveMollification`), discounted Itô upper bounds (`PaperLib.Probability.StochasticCalculus.ItoFormula.DiscountedIto`), and Fatou limits in space and time, together with the Wiener-space positive witness `exists_expected_discounted_stopped_le_witness`.

**Main declarations**

- `ProbabilityTheory.expected_discounted_stopped_le_of_piecewise_concavity`: superharmonic discounted stopped-expectation verification theorem for piecewise-`C²` concave-kink functions.
- `ProbabilityTheory.exists_expected_discounted_stopped_le_witness`: non-vacuity witness on `(ℕ → C(unitInterval, ℝ), stdWienerInfinitePi)`.

**Sources**: [Jacka 1991](https://doi.org/10.1111/j.1467-9965.1991.tb00007.x), *Optimal Stopping and the American Put*; [Carr, Jarrow & Myneni 1992](https://doi.org/10.1111/j.1467-9965.1992.tb00040.x), *Alternative Characterizations of American Put Options*; [Grigelionis & Shiryaev 1966](https://doi.org/10.1137/1111060), *On Stefan's Problem and Optimal Stopping Rules for Markov Processes*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Bensoussan & Lions 1982](https://doi.org/10.1016/s0168-2024(08)x7013-4), *Applications of Variational Inequalities in Stochastic Control*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


### Parametric Double-Tangency Implicit Function Theory and Chord Envelopes

`PaperLib.Probability.OptimalStopping.DoubleTangency` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/DoubleTangency.lean) · 77 public theorems · 7 definitions · 863 lines

One-dimensional parametric double-tangency (chord pasting) system for a left obstacle $H_l : \mathbb{R} \to \mathbb{R}$ and right obstacle family $H_r : \mathbb{R} \to \mathbb{R} \to \mathbb{R}$ (spatial coordinate $y$, parameter $c$): spatial Jacobian and explicit inverse, local and global $C^n$ implicit function regularity via `TauCeti.Analysis.Calculus.ImplicitFunctionTheorem`, exact Crámer implicit derivative formulas, and global $C^1$ smooth-fit, convexity, and parameter-sensitivity theory for the chord envelope.

**Main declarations**

- All declarations live in `ProbabilityTheory`:
- Predicate & residual: `IsDoubleTangency`, `doubleTangencyResidual`, `isDoubleTangency_iff_residual_eq_zero`, `isDoubleTangency_congr`.
- Spatial Jacobian: `doubleTangencyJacobian`, `doubleTangencyJacobianInv`, `doubleTangencyJacobianEquiv`, `hasFDerivAt_doubleTangencyResidual_snd`, `isInvertible_fderiv_doubleTangencyResidual_comp_inr`.
- Implicit function & regularity: `contDiffAt_doubleTangencyResidual`, `contDiffAt_doubleTangencyResidual_of_contDiffAt`, `exists_isOpen_contDiffOn_doubleTangency`, `exists_isOpen_contDiffOn_doubleTangency_of_contDiffAt`, `contDiffAt_of_continuousAt_isDoubleTangency`, `contDiffOn_of_continuousOn_isDoubleTangency` (`_c2` variants).
- Crámer implicit derivatives: `mul_deriv_second_left_eq_deriv_param`, `deriv_second_left_mul_eq_deriv_param_div`, `hasDerivAt_leftContact_eq`, `deriv_second_right_mul_eq`, `hasDerivAt_rightContact_eq`, `leftContact_deriv_neg_iff`, `leftContact_deriv_nonpos_iff`, `leftContact_deriv_pos_iff`, `rightContact_deriv_neg_iff`.
- Chord envelope: `doubleTangencyEnvelope`, `doubleTangencyEnvelopeDeriv`, `hasDerivAt_doubleTangencyEnvelope`, `continuous_doubleTangencyEnvelope`, `continuous_deriv_doubleTangencyEnvelope`, `contDiff_one_doubleTangencyEnvelope`, `convexOn_doubleTangencyEnvelope`, `hasDerivAt_doubleTangencyEnvelope_param_chord`, `hasDerivAt_doubleTangencyEnvelope_param_chord_eq_ratio`, `deriv_doubleTangencyEnvelope_param_chord_neg_iff`, `deriv_doubleTangencyEnvelope_param_chord_neg`.
- Witnesses on `ℝ`: `isDoubleTangency_quadratic_witness`, `exists_isDoubleTangency`, `not_isDoubleTangency_quadratic_witness`, `exists_not_isDoubleTangency`, `hasDerivAt_doubleTangencyEnvelope_quadratic_param`.

**Sources**: [Dayanik & Karatzas 2003](https://doi.org/10.1016/s0304-4149(03)00076-0), *On the optimal stopping problem for one-dimensional diffusions*; [Grigelionis & Shiryaev 1966](https://doi.org/10.1137/1111060), *On Stefan's Problem and Optimal Stopping Rules for Markov Processes*; [Moustakides 1986](https://doi.org/10.1214/aos/1176350164), *Optimal Stopping Times for Detecting Changes in Distributions*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


### Drifted Brownian Exit Times, Exponential Integrability, and Laplace Transforms

`PaperLib.Probability.OptimalStopping.DriftedBrownianExit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/DriftedBrownianExit.lean) · 38 public theorems · 4 definitions · 963 lines

One-sided and two-sided hitting stopping times for `driftedProcess W μ t ω = W t ω + μ * t`, pathwise specifications, raw-filtration stopping-time and measurability theorems, almost-sure finiteness, critical exponential integrability on `(a, b)`, and exact two-sided, one-sided, and critical-parameter Laplace transforms for `IsFilteredPreBrownianReal ℱ W P`.

**Main declarations (`ProbabilityTheory`)**

- `driftedProcess`, `driftedLowerHitTime`, `driftedUpperHitTime`, `driftedExitIntervalTime`, `_def`/`@[simp] _apply`/`_of_le`/`_eq_upperHitTime_neg` API, stopping-time, measurability, and pathwise specification theorems.
- `ae_driftedExitIntervalTime_lt_top`, `integrable_exp_half_sq_driftedExitIntervalTime`, `integral_indicator_exp_neg_mul_driftedLowerHitTime`, `ae_driftedLowerHitTime_lt_top_of_nonpos`, `ae_driftedLowerHitTime_lt_top`, `ae_driftedUpperHitTime_lt_top_of_nonneg`, `ae_driftedUpperHitTime_lt_top`.
- `integral_exp_mul_driftedUpperHitTime_lt_lower`, `integral_exp_mul_driftedLowerHitTime_lt_upper`, `integrable_exp_mul_driftedLowerHitTime`, `integral_exp_mul_driftedLowerHitTime`, `integral_exp_half_sq_driftedUpperHitTime_lt_lower`.
- `driftedHitTime_linear_witness`.

**Sources**: [Kac 1949](https://doi.org/10.1090/s0002-9947-1949-0027960-x), *On Distributions of Certain Wiener Functionals*; [Dayanik & Karatzas 2003](https://doi.org/10.1016/s0304-4149(03)00076-0), *On the optimal stopping problem for one-dimensional diffusions*; [Lamberton 2002](https://doi.org/10.1007/s00245-001-0033-7), *Brownian Optimal Stopping and Random Walks*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*


### Parabolic Free-Boundary Continuation and Obstacle Equations

`PaperLib.Probability.OptimalStopping.FreeBoundary` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/FreeBoundary.lean) · 39 public theorems · 14 definitions · 643 lines

This module formalizes space-time partial and one-sided directional spatial derivatives, one-dimensional parabolic diffusion operators, homogeneous value and inhomogeneous excess-over-payoff free-boundary continuation PDEs, their equivalence under continuation-region payoff regularity, and the off-boundary parabolic obstacle system:

1. **Space-time partial and directional spatial derivatives**: `ProbabilityTheory.timeDeriv`, `ProbabilityTheory.spaceDeriv`, `ProbabilityTheory.upperSpaceDeriv`, `ProbabilityTheory.lowerSpaceDeriv`, and `ProbabilityTheory.spaceSecondDeriv`, together with consistency of one-sided and two-sided spatial derivatives (`ProbabilityTheory.upperSpaceDeriv_eq_spaceDeriv`, `ProbabilityTheory.lowerSpaceDeriv_eq_spaceDeriv`).
2. **Excess-over-payoff transform and parabolic operators**: `ProbabilityTheory.excessOverPayoff`, `ProbabilityTheory.oneDimDiffusionGenerator`, `ProbabilityTheory.parabolicOperator`, and `ProbabilityTheory.payoffSource`, with coordinatewise differentiation rules on continuation half-lines.
3. **Value, excess, and off-boundary obstacle formulations**: `ProbabilityTheory.SolvesValueFreeBoundaryPDE`, `ProbabilityTheory.SolvesExcessFreeBoundaryPDE`, `ProbabilityTheory.SolvesParabolicObstacleOffBoundary`, the bidirectional equivalence `ProbabilityTheory.solvesExcessFreeBoundaryPDE_iff_solvesValueFreeBoundaryPDE`, the off-boundary obstacle bridge `ProbabilityTheory.SolvesValueFreeBoundaryPDE.solvesParabolicObstacleOffBoundary`, and explicit examples and counterexamples.

**Main declarations**

- `ProbabilityTheory.timeDeriv`, `ProbabilityTheory.spaceDeriv`, `ProbabilityTheory.upperSpaceDeriv`, `ProbabilityTheory.lowerSpaceDeriv`, `ProbabilityTheory.spaceSecondDeriv`: partial time, partial spatial, right-hand spatial, left-hand spatial, and second-order spatial derivatives of space-time functions on `ℝ × ℝ`.
- `ProbabilityTheory.excessOverPayoff`, `ProbabilityTheory.oneDimDiffusionGenerator`, `ProbabilityTheory.parabolicOperator`, `ProbabilityTheory.payoffSource`: excess-over-payoff transform `V - G`, one-dimensional spatial diffusion generator, parabolic continuation operator, and inhomogeneous payoff source `-parabolicOperator mu a G`.
- `ProbabilityTheory.SolvesValueFreeBoundaryPDE`, `ProbabilityTheory.SolvesExcessFreeBoundaryPDE`, `ProbabilityTheory.SolvesParabolicObstacleOffBoundary`: homogeneous value free-boundary PDE, inhomogeneous excess free-boundary PDE, and complementary parabolic obstacle system off the free boundary `x = b(t)`.
- `ProbabilityTheory.solvesExcessFreeBoundaryPDE_iff_solvesValueFreeBoundaryPDE`: equivalence between the excess and value free-boundary PDEs under continuation-region regularity of `G`.
- `ProbabilityTheory.SolvesValueFreeBoundaryPDE.solvesParabolicObstacleOffBoundary`: derivation of the off-boundary parabolic obstacle system from a value free-boundary solution along a continuous boundary curve `b`.

**Sources**: [Grigelionis & Shiryaev 1966](https://doi.org/10.1137/1111060), *On Stefan's Problem and Optimal Stopping Rules for Markov Processes*; [Jacka 1991](https://doi.org/10.1111/j.1467-9965.1991.tb00007.x), *Optimal Stopping and the American Put*; [Carr, Jarrow & Myneni 1992](https://doi.org/10.1111/j.1467-9965.1992.tb00040.x), *Alternative Characterizations of American Put Options*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Bensoussan & Lions 1982](https://doi.org/10.1016/s0168-2024(08)x7013-4), *Applications of Variational Inequalities in Stochastic Control*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*


### Continuous-Time Khasminskii Exponential Moment Bounds and Markov Grid Iteration

`PaperLib.Probability.OptimalStopping.KhasminskiiBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/KhasminskiiBound.lean) · 39 public theorems · 3 definitions · 983 lines

This module develops continuous-time Khasminskii exponential moment bounds from conditional tail-increment inequalities together with iterated Markov time-grid conditional expectation bounds, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Moment-to-exponential comparison inequalities**: convexity power-increment inequality (`PaperLib.ProbabilityTheory.add_pow_succ_sub_pow_succ_le`), discrete summation-by-parts telescoping (`PaperLib.ProbabilityTheory.sum_pow_mul_sub_eq_sum_sub_pow_mul_tail`, `PaperLib.ProbabilityTheory.pow_succ_le_sum_sub_pow_mul_tail_add`), factorial moment recursion (`PaperLib.ProbabilityTheory.le_factorial_mul_pow_of_succ_le`), geometric-series comparison (`PaperLib.ProbabilityTheory.le_inv_one_sub_of_le_tsum_of_le_pow`), and Taylor partial-sum dominated convergence (`PaperLib.ProbabilityTheory.integral_exp_le_inv_one_sub_of_moment_le`) from factorial moment bounds to $\int_\Omega \exp(X)\,\mathrm{d}P \le (1 - \delta)^{-1}$.
2. **Uniform partition grids, mesh oscillation, and continuous-time Khasminskii bounds**: uniform discretization `PaperLib.ProbabilityTheory.khasminskiiGrid` of $[0, T]$, vanishing mesh oscillation `PaperLib.ProbabilityTheory.khasminskiiMeshOsc` for continuous nondecreasing paths, bounded-process moment recursion, and monotone-truncation passage to unbounded continuous nondecreasing adapted processes satisfying $P[A_T - A_t \mid \mathcal{F}_t] \le \delta$ with $0 \le \delta < 1$ almost surely (`PaperLib.ProbabilityTheory.khasminskii_lintegral_exp_le_inv_one_sub`, `PaperLib.ProbabilityTheory.integrable_exp_of_khasminskii`, `PaperLib.ProbabilityTheory.khasminskii_integral_exp_le_inv_one_sub`).
3. **Shifted Markov time-grid tower iteration and active linear-drift example**: one-step and $k$-step conditional expectation tower bounds along `PaperLib.ProbabilityTheory.markovTimeGrid` ($T_i = T - (k - i) T_\delta$), together with a nontrivial linear-drift example on $\mathbb{R}$ with $A_1(0) = 1 / 2 > 0$.

**Main definitions**

- `PaperLib.ProbabilityTheory.khasminskiiGrid`: uniform partition point $t_{n, k} = \frac{k}{n + 1} T$ on $[0, T]$.
- `PaperLib.ProbabilityTheory.markovTimeGrid`: shifted Markov time grid $T_i = T - (k - i) T_\delta$.
- `PaperLib.ProbabilityTheory.khasminskiiMeshOsc`: pathwise maximum increment along `khasminskiiGrid T n`.

**Main results**

- `PaperLib.ProbabilityTheory.add_pow_succ_sub_pow_succ_le`, `PaperLib.ProbabilityTheory.sum_pow_mul_sub_eq_sum_sub_pow_mul_tail`, `PaperLib.ProbabilityTheory.pow_succ_le_sum_sub_pow_mul_tail_add`, `PaperLib.ProbabilityTheory.le_factorial_mul_pow_of_succ_le`, `PaperLib.ProbabilityTheory.le_inv_one_sub_of_le_tsum_of_le_pow`, `PaperLib.ProbabilityTheory.integral_exp_le_inv_one_sub_of_moment_le`: elementary convexity, summation-by-parts, factorial-moment, and Taylor exponential comparison inequalities.
- `PaperLib.ProbabilityTheory.khasminskiiGrid_zero`, `PaperLib.ProbabilityTheory.khasminskiiGrid_add_one`, `PaperLib.ProbabilityTheory.khasminskiiGrid_mem_Icc`, `PaperLib.ProbabilityTheory.khasminskiiGrid_mono`, `PaperLib.ProbabilityTheory.khasminskiiGrid_sub_succ`, `PaperLib.ProbabilityTheory.tendsto_khasminskiiMeshOsc_zero`: grid bounds, step size, and vanishing mesh oscillation for continuous nondecreasing sample paths.
- `PaperLib.ProbabilityTheory.khasminskii_bdd_grid_sum_integral_le`, `PaperLib.ProbabilityTheory.khasminskii_bdd_grid_step_le`, `PaperLib.ProbabilityTheory.khasminskii_bdd_moment_succ_le`, `PaperLib.ProbabilityTheory.khasminskii_bdd_integral_exp_le_inv_one_sub`: bounded-process discretization, moment recursion, and exponential moment bound.
- `PaperLib.ProbabilityTheory.khasminskii_lintegral_exp_le_inv_one_sub`, `PaperLib.ProbabilityTheory.integrable_exp_of_khasminskii`, `PaperLib.ProbabilityTheory.khasminskii_integral_exp_le_inv_one_sub`: Lebesgue exponential moment bound, automatic exponential integrability, and Bochner exponential moment bound under Khasminskii's condition.
- `PaperLib.ProbabilityTheory.markovTimeGrid_zero`, `PaperLib.ProbabilityTheory.markovTimeGrid_self`, `PaperLib.ProbabilityTheory.markovTimeGrid_succ`, `PaperLib.ProbabilityTheory.markovTimeGrid_mono`, `PaperLib.ProbabilityTheory.integral_exp_markovTimeGrid_succ_le`, `PaperLib.ProbabilityTheory.integral_exp_markovTimeGrid_self_le`: one-step and $k$-step exponential moment tower bounds along `markovTimeGrid`.
- `PaperLib.ProbabilityTheory.exists_khasminskii_process`: active linear-drift example on $\mathbb{R}$.

**Sources**: [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*


### Bruss's Odds Theorem of Optimal Stopping

`PaperLib.Probability.OptimalStopping.OddsTheorem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/OddsTheorem.lean) · 80 public theorems · 15 definitions · 1,433 lines

This module develops Bruss's odds theorem for finite-horizon optimal stopping on independent indicator random variables `I : Fin n → Ω → ℝ` taking values in `{0, 1}`.

**Main declarations**

- `ProbabilityTheory.brussOdds`, `ProbabilityTheory.oddsTailSum`, `ProbabilityTheory.tailComplProd`, `ProbabilityTheory.brussThreshold`, `ProbabilityTheory.brussValue`: deterministic odds, tail sums, complement products, optimal starting threshold, and value formulas (`brussOdds_def`, `brussOdds_apply`, `brussOdds_nonneg`, `one_add_brussOdds`, `inv_one_add_brussOdds`, `prob_eq_brussOdds_div_one_add`, `brussOdds_div_one_add_eq`, `oddsTailSum_def`, `oddsTailSum_one`, `oddsTailSum_eq_zero_of_lt`, `oddsTailSum_nonneg`, `oddsTailSum_anti`, `oddsTailSum_eq_add_succ`, `tailComplProd_def`, `tailComplProd_one`, `tailComplProd_eq_one_of_lt`, `tailComplProd_nonneg`, `tailComplProd_pos`, `tailComplProd_mono`, `tailComplProd_eq_mul_succ`, `tailComplProd_one_sub_mul_prod_one_add`, `brussThreshold_def`, `one_le_brussThreshold`, `brussThreshold_le`, `brussThreshold_eq_one_of_lt`, `one_le_oddsTailSum_brussThreshold`, `one_le_oddsTailSum_of_two_le_brussThreshold`, `oddsTailSum_succ_brussThreshold_lt_one`, `brussThreshold_eq_iff`, `brussValue_def`, `brussValue_eq_div_prod_one_add`, `brussValue_eq_exp_neg_sum_log`, `brussValue_eq_zero_of_lt`, `brussValue_nonneg`, `brussValue_rec`, `tailComplProd_sub_brussValue`, `tailComplProd_succ_sub_brussValue`, `brussValue_le_brussValue_brussThreshold`).
- `ProbabilityTheory.brussFiltration`, `ProbabilityTheory.IsBrussIndicator`, `ProbabilityTheory.brussThresholdStoppingTime`, `ProbabilityTheory.brussStoppingTime`, `ProbabilityTheory.IsBrussAdmissible`, `ProbabilityTheory.brussWinEvent`: indicator filtration, threshold stopping times, admissible stopping rules, and last-success winning events (`brussFiltration_apply`, `brussFiltration_zero`, `indep_comap_brussFiltration`, `isBrussIndicator_def`, `isBrussIndicator_iff`, `isBrussIndicator_setIndicator`, `brussThresholdStoppingTime_def`, `one_le_brussThresholdStoppingTime`, `isStoppingTime_brussThresholdStoppingTime`, `brussStoppingTime_def`, `one_le_brussStoppingTime`, `brussStoppingTime_le`, `isStoppingTime_brussStoppingTime`, `isBrussAdmissible_def`, `isBrussAdmissible_iff`, `IsBrussAdmissible.of_isStoppingTime`, `brussWinEvent_def`, `measurableSet_brussWinEvent`, `brussWinEvent_brussStoppingTime_eq`).
- `ProbabilityTheory.integral_brussIndicator_eq_measureReal`, `ProbabilityTheory.measureReal_brussWinEvent_brussStoppingTime`, `ProbabilityTheory.measureReal_brussWinEvent_brussStoppingTime_brussThreshold`, `ProbabilityTheory.measureReal_brussWinEvent_le_brussValue`, `ProbabilityTheory.isGreatest_brussWinProb`, `ProbabilityTheory.isGreatest_brussWinProb_isBrussAdmissible`, `ProbabilityTheory.isGreatest_brussWinProb_bounded`, `ProbabilityTheory.bruss_odds_theorem`, `ProbabilityTheory.iIndepSet.bruss_odds_theorem`: Bruss's odds theorem for independent indicator variables and independent event sequences.
- `ProbabilityTheory.brussBernoulliMeasure`, `ProbabilityTheory.brussBernoulliInd`: canonical Bernoulli product realization on `Fin n → Bool`, non-vacuity witnesses on `Fin 3 → Bool`, and boundary sharpness witness when `p j = 1`.

**Sources**: [Bruss 2000](https://doi.org/10.1214/aop/1019160340), *Sum the odds to one and stop*; [Ferguson 1989](https://doi.org/10.1214/ss/1177012493), *Who Solved the Secretary Problem?*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Power-Cascade Bounds for Nonnegative I.I.D. Prophet Inequalities

`PaperLib.Probability.OptimalStopping.ProphetCascade` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/ProphetCascade.lean) · 49 public theorems · 21 definitions · 1,466 lines

Flags: 3 formalization caveats

This module develops the discrete power-cascade sequence, continuation probabilities, and single-level kernel and dynamic-programming inequalities underlying the `149 / 200 = 0.745` prophet inequality for nonnegative, integrable, independent and identically distributed random variables under standard Lean axioms, following Correa, Foncea, Hoeksma, Oosterwijk, and Vredeveld (2017) and Kertz (1986).

**Main declarations**

- `ProbabilityTheory.iidProphetRatio`: competitive ratio `149 / 200 = 0.745` (`_def`, `_eq_decimal`, `_pos`, `_lt_one`).
- `ProbabilityTheory.iidNaturalFiltration`: 0-based natural filtration generated by `X 0, ..., X k` intersected with `m0` (`_def`, `_apply`, `_eq_iSup`, `_eq_natural`, `measurable_iidNaturalFiltration_of_le`, `measurable_iidNaturalFiltration`, `stronglyMeasurable_iidNaturalFiltration_of_le`, `stronglyAdapted_iidNaturalFiltration`).
- `ProbabilityTheory.finMax`: finite-horizon maximum `max_{j < n} X j ω` (`_def`, `_zero`, `_one`, `_succ`, `le_finMax`, `_le_iff`, `lt_finMax_iff`, `_nonneg`, `_le_sum`, `measurable_finMax`, `integrable_finMax`).
- `ProbabilityTheory.firstExceedanceTime`: earliest date `k < n - 1` with `t k ≤ X k ω`, defaulting to `n - 1` (`_def`, `zero_le_firstExceedanceTime`, `_le`, `_one`, `_le_iff`, `isStoppingTime_firstExceedanceTime`, `isAdmissibleStoppingTime_firstExceedanceTime`).
- `ProbabilityTheory.iidDpValue`, `ProbabilityTheory.iidProphetThreshold`, `ProbabilityTheory.prophetCascadeStep`, `ProbabilityTheory.prophetCascadeZ`, `ProbabilityTheory.iidContinuationProb`, `ProbabilityTheory.iidQuantileThreshold`: backward dynamic-programming values/thresholds and power-cascade continuation probabilities and quantiles.
- `ProbabilityTheory.prophetCascadeZ_zero`, `ProbabilityTheory.iidContinuationProb_mem_Icc`, `ProbabilityTheory.iidContinuationProb_lt_one`, `ProbabilityTheory.prophet_kernel_bound`, `ProbabilityTheory.iidDpValue_ge_iidProphetRatio_mul_integral`: cascade termination, sub-unit continuation probabilities, pointwise kernel inequality, and dynamic-programming lower bound.

**Sources**: [Correa, Foncea, Hoeksma et al. 2021](https://doi.org/10.1287/moor.2020.1105), *Posted Price Mechanisms and Optimal Threshold Strategies for Random Arrivals*; [Kertz 1986](https://doi.org/10.1016/0047-259x(86)90095-3), *Stop rule and supremum expectations of i.i.d. random variables: A complete comparison by conjugate duality*; [Hill & Kertz 1982](https://doi.org/10.1214/aop/1176993861), *Comparisons of Stop Rule and Supremum Expectations of I.I.D. Random Variables*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Edgar & Sucheston 1992](https://doi.org/10.1017/cbo9780511574740), *Stopping Times and Directed Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Prophet Inequalities for Nonnegative I.I.D. Random Variables

`PaperLib.Probability.OptimalStopping.ProphetInequality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/ProphetInequality.lean) · 7 public theorems · 7 definitions · 782 lines

This module proves the `149 / 200 = 0.745` prophet inequality for finite sequences of nonnegative, integrable, independent and identically distributed random variables under standard Lean axioms, following Correa, Foncea, Hoeksma, Oosterwijk, and Vredeveld (2017) and Kertz (1986).

**Main declarations**

- `ProbabilityTheory.integral_finMax_eq_integral_one_sub_cdf_pow`: layer-cake identity for `∫ ω, finMax X n ω ∂P`.
- `ProbabilityTheory.iid_prophet_inequality_threshold`: `149 / 200` prophet inequality for `firstExceedanceTime X n (iidProphetThreshold P (X 0) n)`.
- `ProbabilityTheory.iid_prophet_inequality_quantile_threshold`: `149 / 200` prophet inequality for `firstExceedanceTime X n (iidQuantileThreshold P (X 0) n)` under `[NullSingletonClass (P.map (X 0))]`.
- `ProbabilityTheory.iid_prophet_inequality`, `ProbabilityTheory.iid_prophet_inequality_of_iIndepFun`: `149 / 200` prophet inequalities for `snellEnvelope X (iidNaturalFiltration X) P (n - 1) 0` and `firstOptimalStoppingTime X (iidNaturalFiltration X) P (n - 1) 0`.
- `ProbabilityTheory.exists_iid_prophet_witness_fin_one`, `ProbabilityTheory.exists_iid_prophet_witness_fin_two`: explicit Bernoulli product witnesses.

**Sources**: [Correa, Foncea, Hoeksma et al. 2021](https://doi.org/10.1287/moor.2020.1105), *Posted Price Mechanisms and Optimal Threshold Strategies for Random Arrivals*; [Kertz 1986](https://doi.org/10.1016/0047-259x(86)90095-3), *Stop rule and supremum expectations of i.i.d. random variables: A complete comparison by conjugate duality*; [Hill & Kertz 1982](https://doi.org/10.1214/aop/1176993861), *Comparisons of Stop Rule and Supremum Expectations of I.I.D. Random Variables*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Edgar & Sucheston 1992](https://doi.org/10.1017/cbo9780511574740), *Stopping Times and Directed Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Random-Intervention and Sampled Stopping Times

`PaperLib.Probability.OptimalStopping.RandomIntervention` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/RandomIntervention.lean) · 52 public theorems · 7 definitions · 916 lines

This module formalizes the Dupuis–Wang random-intervention and sampled stopping-time framework on a general linearly ordered time index `ι`, proved unconditionally under standard Lean axioms:

1. **Induced discrete stopped filtration (`PaperLib.ProbabilityTheory.stoppedFiltration`)**: Given a filtration `ℱ : Filtration ι mΩ` and a pointwise nondecreasing sequence `T : ℕ → Ω → WithTop ι` of `ℱ`-stopping times, `stoppedFiltration hT hmono : Filtration ℕ mΩ` assigns to each `n : ℕ` the stopping-time `σ`-algebra `(hT n).measurableSpace`.
2. **Sampled stopping times and forward stopping-time transfer (`PaperLib.ProbabilityTheory.sampledStoppingTime`)**: Evaluates `T` along an extended-natural random index `N : Ω → ℕ∞` (mapping `⊤` to `⊤` and `(n : ℕ)` to `T n ω`), satisfies exact minimum-commutation identities `sampledStoppingTime_min` and `sampledStoppingTime_min_const` under `hmono` alone, and transfers any `stoppedFiltration`-stopping time `N` to an `ℱ`-stopping time (`isStoppingTime_sampledStoppingTime`) without any topological assumptions on `ι`.
3. **Intervention indices, reconstruction, uniqueness, and full `iff` characterizations (`PaperLib.ProbabilityTheory.interventionIndex`, `PaperLib.ProbabilityTheory.posInterventionIndex`)**: Establishes order-theoretic level sets, exact pathwise reconstruction without any `T n ω → ⊤` unboundedness hypothesis, index uniqueness on finite sample sequences, converse stopping-time measurability on second-countable order topologies (`isStoppingTime_interventionIndex`, `isStoppingTime_posInterventionIndex`), and full bidirectional `iff` characterizations on both the full `ℕ` grid (`isStoppingTime_and_mem_grid_iff`) and the constrained positive-index `1 ≤ n` grid (`isStoppingTime_and_mem_posGrid_iff`).
4. **First sampled hitting times (`PaperLib.ProbabilityTheory.firstSampledHittingTime`)**: Defines the first positive-index hitting time `N = inf {n ≥ 1 : Z n ω ∈ A}` of a sampled state sequence, proves its level-set, attainment, pre-hit avoidance, and discrete stopping-time properties, and includes negative sharpness separations on `(Bool, ℝ≥0)`.

**Main definitions**

- `PaperLib.ProbabilityTheory.stoppedFiltration`: discrete `ℕ`-filtration `n ↦ (hT n).measurableSpace` induced by a nondecreasing sequence of `ℱ`-stopping times.
- `PaperLib.ProbabilityTheory.sampledStoppingTime`: random-intervention stopping time `T_{N(ω)}(ω)` along a random index `N : Ω → ℕ∞`.
- `PaperLib.ProbabilityTheory.interventionIndex`, `PaperLib.ProbabilityTheory.posInterventionIndex`: full and positive-index (`1 ≤ n`) intervention indices in `ℕ∞`.
- `PaperLib.ProbabilityTheory.firstSampledHittingTime`: first positive-index hitting time of a sampled observation sequence `Z` into `A`.

**Main results**

- `PaperLib.ProbabilityTheory.sampledStoppingTime_min`, `PaperLib.ProbabilityTheory.sampledStoppingTime_min_const`, `PaperLib.ProbabilityTheory.isStoppingTime_sampledStoppingTime`: minimum commutation and forward stopping-time transfer.
- `PaperLib.ProbabilityTheory.sampledStoppingTime_interventionIndex`, `PaperLib.ProbabilityTheory.sampledStoppingTime_posInterventionIndex`, `PaperLib.ProbabilityTheory.sampledStoppingTime_eq_iff`, `PaperLib.ProbabilityTheory.sampledStoppingTime_eq_iff_of_one_le`: exact reconstruction and pointwise index uniqueness.
- `PaperLib.ProbabilityTheory.isStoppingTime_interventionIndex`, `PaperLib.ProbabilityTheory.isStoppingTime_posInterventionIndex`, `PaperLib.ProbabilityTheory.isStoppingTime_and_mem_grid_iff`, `PaperLib.ProbabilityTheory.isStoppingTime_and_mem_posGrid_iff`, `PaperLib.ProbabilityTheory.existsUnique_sampledStoppingTime_of_lt_top`, `PaperLib.ProbabilityTheory.existsUnique_posSampledStoppingTime_of_lt_top`: converse measurability and bidirectional characterizations of unconstrained and constrained sampled stopping times.
- `PaperLib.ProbabilityTheory.isStoppingTime_firstSampledHittingTime`, `PaperLib.ProbabilityTheory.isStoppingTime_sampledStoppingTime_firstSampledHittingTime`: measurability and forward transfer for first sampled hitting times.
- `PaperLib.ProbabilityTheory.exists_offGrid_isStoppingTime_not_sampledStoppingTime`, `PaperLib.ProbabilityTheory.exists_zeroIndex_sampledStoppingTime_not_posSampledStoppingTime`, `PaperLib.ProbabilityTheory.exists_mem_grid_not_isStoppingTime`: sharpness separations on `(Bool, ℝ≥0)`.

**Sources**: [Dupuis & Wang 2002](https://doi.org/10.1017/s0001867800011435), *Optimal stopping with random intervention times*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Randomized Hazard Stopping Times, Regularized Payoffs, and Empirical Hoeffding Bounds

`PaperLib.Probability.OptimalStopping.RandomizedStopping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/RandomizedStopping.lean) · 28 public theorems · 2 definitions · 916 lines

Flags: 1 formalization caveat

This module develops deterministic and probabilistic calculus for capped randomized hazard stopping times, their regularized payoff functionals, stability under uniform approximation and right-continuous limits, and finite-sample Hoeffding concentration bounds for empirical averages of bounded independent random variables, all formalized under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.cappedHazardStoppingTime`: capped deterministic hitting time of a path `A : ℝ → ℝ` at threshold `z` on `[0, T]`.
- `PaperLib.ProbabilityTheory.regularizedHazardPayoff`: regularized deterministic payoff functional `(∫ t in 0..T, y t * g t * ϱ (A t)) + y T * (1 - ∫ z in 0..(A T), ϱ z)`.

**Main results**

- `PaperLib.ProbabilityTheory.integral_Ioi_cappedHazardStoppingTime_mul_density`: pushforward integration identity over `(0, ∞)` recovering `regularizedHazardPayoff`.
- `PaperLib.ProbabilityTheory.integral_prod_cappedHazardStoppingTime_min` and `PaperLib.ProbabilityTheory.integral_prod_cappedHazardStoppingTime`: product-space Fubini representations for stopped payoffs.
- `PaperLib.ProbabilityTheory.integral_indepFun_cappedHazardStoppingTime_min` and `PaperLib.ProbabilityTheory.integral_indepFun_cappedHazardStoppingTime`: Fubini representations under `IndepFun`.
- `PaperLib.ProbabilityTheory.limsup_abs_sub_stopped_sq_le`: `limsup` stability bound under uniform convergence of squared hazard integrands on `K ×ˢ Icc 0 T`.
- `PaperLib.ProbabilityTheory.tendsto_integral_min_of_rightContinuous`: dominated convergence for right-continuous payoffs as stopping times converge almost surely from above.
- `PaperLib.ProbabilityTheory.hoeffding_avg_ge_le`, `PaperLib.ProbabilityTheory.hoeffding_avg_le_le`, `PaperLib.ProbabilityTheory.hoeffding_unit_avg_ge_le`, and `PaperLib.ProbabilityTheory.hoeffding_unit_avg_le_le`: finite-sample Hoeffding tail bounds for empirical averages of bounded independent random variables.
- `PaperLib.ProbabilityTheory.not_cappedHazardStoppingTime_le_iff_at_horizon`, `PaperLib.ProbabilityTheory.not_tendsto_integral_min_of_not_rightContinuous`, and `PaperLib.ProbabilityTheory.exists_hoeffding_mean_hypothesis_counterexample`: sharpness counterexamples for the horizon bound, right-continuity, and mean hypotheses.

**Sources**: [Dupuis & Wang 2002](https://doi.org/10.1017/s0001867800011435), *Optimal stopping with random intervention times*; [Chow & Robbins 1963](https://doi.org/10.1007/bf00535296), *On optimal stopping rules*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Boucheron, Lugosi & Massart 2013](https://doi.org/10.1093/acprof:oso/9780199535255.001.0001), *Concentration Inequalities: A Nonasymptotic Theory of Independence*


### Relative Ranks, Rényi's Independence Theorem, and the Candidate Markov Chain

`PaperLib.Probability.OptimalStopping.RelativeRanks` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/RelativeRanks.lean) · 55 public theorems · 11 definitions · 1,244 lines

Foundational combinatorial, measure-theoretic, and Markov-chain theory for the classical secretary problem (best-choice optimal stopping over $N$ linearly ordered candidates arriving in uniformly random order $\sigma \in \mathrm{Perm}(\mathrm{Fin}\,N)$):

1. **Absolute and relative ranks**: `PaperLib.Equiv.Perm.absRank σ k` counts arrivals $j \in \mathrm{Fin}\,N$ at least as good as $k$ ($\sigma(j) \le \sigma(k)$), and `PaperLib.Equiv.Perm.relRank σ k` counts arrivals $j \le k$ at least as good as $k$. An arrival $k$ is a relative best (*candidate*) when `relRank σ k = 1`, and is the overall best when `absRank σ k = 1` (equivalently `relRank σ k = 1` and `relRank σ j ≠ 1` for all $j > k$).
2. **Rényi's relative-rank bijection and independence theorem**: `PaperLib.Equiv.Perm.relRankEquiv N` establishes an explicit bijection $\mathrm{Perm}(\mathrm{Fin}\,N) \simeq \prod_{k \in \mathrm{Fin}\,N} \mathrm{Fin}(k + 1)$ via downward induction from $N - 1$ to $0$. Under `Equiv.Perm.uniformMeasure (Fin N)`, the coordinates `relRank σ k` are mutually independent (`iIndepFun_relRank_uniformMeasure`) and uniformly distributed on $\{1, \dots, k + 1\}$ (`uniformMeasure_real_relRank_eq`), yielding exact closed-form probabilities for candidate arrival times, no-candidate tails, and winning probabilities from any starting index (`uniformMeasure_real_firstCandidateAfter`, `uniformMeasure_real_noCandidateAfter`, `uniformMeasure_real_firstCandidateFrom`, `uniformMeasure_real_noCandidateFrom`, `uniformMeasure_real_winAtFrom`).
3. **Relative-rank filtration and conditional best-rank law**: `PaperLib.Equiv.Perm.relativeRankFiltration N` is the 1-based filtration generated by `relRank · j` for $j + 1 \le m$, with sigma-finiteness, future-rank independence, and the conditional expectation identity $\mathbb{E}[\mathbf{1}_{\{\mathrm{absRank}(\sigma, k) = 1\}} \mid \mathcal{F}_{k+1}] = \mathbf{1}_{\{\mathrm{relRank}(\sigma, k) = 1\}} \frac{k + 1}{N}$ (`condExp_indicator_absRank_eq_one_relativeRankFiltration`).
4. **Harmonic tail sums and the candidate Markov chain**: `PaperLib.ProbabilityTheory.harmonicTail k N` packages the harmonic tail $\sum_{j=k}^{N-1} j^{-1}$, and `PaperLib.ProbabilityTheory.candidateKernel N` on `CandidateState N := Option (Fin N)` (with absorbing state `none` and candidate states `some r`) realizes the Markov transition law of consecutive relative records, accompanied by the transition operator `PaperLib.ProbabilityTheory.candidateTransitionOp`, the telescoping normalization identity `sum_Ioc_transition_add_div_eq_one`, and concrete positive and negative benchmark witnesses on `Fin 3`.

**Main declarations**

- `PaperLib.Equiv.Perm.absRank`, `PaperLib.Equiv.Perm.relRank`, `PaperLib.Equiv.Perm.absRank_eq_val_succ`, `PaperLib.Equiv.Perm.relRank_pos`, `PaperLib.Equiv.Perm.relRank_le`, `PaperLib.Equiv.Perm.relRank_zero`, `PaperLib.Equiv.Perm.absRank_eq_one_iff`, `PaperLib.Equiv.Perm.relRank_eq_one_iff`.
- `PaperLib.Equiv.Perm.relRankEquiv`, `PaperLib.Equiv.Perm.iIndepFun_relRank_uniformMeasure`, `PaperLib.Equiv.Perm.uniformMeasure_real_relRank_eq`, `PaperLib.Equiv.Perm.uniformMeasure_real_relRank_eq_one`, `PaperLib.Equiv.Perm.absRank_eq_one_iff_relRank`, `PaperLib.Equiv.Perm.uniformMeasure_real_absRank_eq_one_and_relRank_eq_one`, `PaperLib.Equiv.Perm.uniformMeasure_real_firstCandidateAfter`, `PaperLib.Equiv.Perm.uniformMeasure_real_noCandidateAfter`, `PaperLib.Equiv.Perm.uniformMeasure_real_firstCandidateFrom`, `PaperLib.Equiv.Perm.uniformMeasure_real_noCandidateFrom`, `PaperLib.Equiv.Perm.uniformMeasure_real_winAtFrom`.
- `PaperLib.Equiv.Perm.relativeRankFiltration`, `PaperLib.Equiv.Perm.monotone_relativeRankFiltration`, `PaperLib.Equiv.Perm.instSigmaFiniteFiltrationRelativeRankFiltration`, `PaperLib.Equiv.Perm.measurable_relRank_relativeRankFiltration`, `PaperLib.Equiv.Perm.indep_relativeRankFiltration_future`, `PaperLib.Equiv.Perm.condExp_indicator_absRank_eq_one_relativeRankFiltration`.
- `PaperLib.ProbabilityTheory.harmonicTail`, `PaperLib.ProbabilityTheory.harmonicTail_self`, `PaperLib.ProbabilityTheory.harmonicTail_of_le`, `PaperLib.ProbabilityTheory.harmonicTail_succ_left`, `PaperLib.ProbabilityTheory.harmonicTail_nonneg`, `PaperLib.ProbabilityTheory.harmonicTail_anti`, `PaperLib.ProbabilityTheory.harmonicTail_strictAnti`.
- `PaperLib.ProbabilityTheory.CandidateState`, `PaperLib.ProbabilityTheory.candidateTransitionPMF`, `PaperLib.ProbabilityTheory.candidateKernel`, `PaperLib.ProbabilityTheory.instIsMarkovKernelCandidateKernel`, `PaperLib.ProbabilityTheory.candidateTransitionOp`, `PaperLib.ProbabilityTheory.sum_Ioc_transition_add_div_eq_one`, `PaperLib.ProbabilityTheory.exists_relRank_witness_fin_three`, `PaperLib.ProbabilityTheory.exists_not_relRank_eq_one_fin_three`.

**Sources**: [Ferguson 1989](https://doi.org/10.1214/ss/1177012493), *Who Solved the Secretary Problem?*; [Chow, Moriguti, Robbins & Samuels 1964](https://doi.org/10.1007/bf02759948), *Optimal selection based on relative rank (the secretary problem)*; [Gilbert & Mosteller 1966](https://doi.org/10.1080/01621459.1966.10502008), *Recognizing the Maximum of a Sequence*; [Lindley 1961](https://doi.org/10.2307/2985407), *Dynamic Programming and Decision Theory*


### Relaxed Stopping Rules, Sequential Hazard Weights, and Snell Convexification

`PaperLib.Probability.OptimalStopping.RelaxedStopping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/RelaxedStopping.lean) · 56 public theorems · 9 definitions · 956 lines

Finite-horizon relaxed (randomized) stopping rules on `[n, N]`, sequential hazard-rate stopping weights, Bellman–Snell convexification without relaxation gap, sharp non-indifference uniqueness of relaxed maximizers, and pathwise discrete total-variation $L^2$ stability of expected rewards.

**Main declarations**

- `ProbabilityTheory.IsRelaxedStoppingRule`, `ProbabilityTheory.relaxedStoppedValue`, `ProbabilityTheory.relaxedSurvivalMass`, `ProbabilityTheory.IsRelaxedStoppingRule.relaxedSurvivalMass_nonneg`, `ProbabilityTheory.IsRelaxedStoppingRule.relaxedSurvivalMass_le_one`: admissible `[n, N]`-rules, survival mass bounds, relaxed stopped payoff, convex closure, and $L^1$ integrability.
- `ProbabilityTheory.diracStoppingRule`, `ProbabilityTheory.hazardStoppingWeights`: Dirac pure-time embedding, sequential hazard-rate weights, prefix survival-product identity, recursive mass law, terminal-stopping admissibility, sub-unit sharpness, and Dirac coincidence.
- `ProbabilityTheory.integral_snellEnvelope_sub_relaxedStoppedValue`, `ProbabilityTheory.condExp_relaxedStoppedValue_ae_le_snellEnvelope`, `ProbabilityTheory.integral_relaxedStoppedValue_le_snellEnvelope`, `ProbabilityTheory.integral_relaxedStoppedValue_le_firstOptimalStoppingTime`, `ProbabilityTheory.isGreatest_integral_relaxedStoppedValue`, `ProbabilityTheory.sSup_integral_relaxedStoppedValue_eq_sSup_stoppedValue`: Bellman–Snell convexification and absence of a relaxation gap.
- `ProbabilityTheory.ae_eq_diracStoppingRule_of_integral_relaxedStoppedValue_eq`, `ProbabilityTheory.exists_relaxed_maximizer_not_ae_dirac`: sharp non-indifference uniqueness and fair-coin indifference counterexample.
- `ProbabilityTheory.discreteRuleTvDist`, `ProbabilityTheory.discreteRuleTvDist_dirac_dirac`, `ProbabilityTheory.discreteRuleTvDist_dirac_right`, `ProbabilityTheory.abs_integral_relaxedStoppedValue_sub_le_l2_tv`, `ProbabilityTheory.abs_integral_stoppedValue_sub_le_sqrt_measureReal_ne`: pathwise discrete total-variation pseudometric and $L^2$ expected-reward stability.

**Sources**: [Chow & Robbins 1963](https://doi.org/10.1007/bf00535296), *On optimal stopping rules*; [Novikov & Shiryaev 2005](https://doi.org/10.1137/s0040585x97981093), *On an Effective Solution of the Optimal Stopping Problem for Random Walks*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Edgar & Sucheston 1992](https://doi.org/10.1017/cbo9780511574740), *Stopping Times and Directed Processes*


### Stationary Threshold Optimal Stopping and Reservation Indices

`PaperLib.Probability.OptimalStopping.ReservationThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/ReservationThreshold.lean) · 65 public theorems · 11 definitions · 1,211 lines

This module develops stationary threshold optimal stopping theory for independent and identically distributed real-valued rewards with an arbitrary positive service-time scale `c > 0`.

**Main declarations**

- `ProbabilityTheory.posExcess`, `ProbabilityTheory.expectedPosExcess`: pointwise and expected positive excess above a threshold `r` (`posExcess_def`, `posExcess_apply`, `posExcess_nonneg`, `posExcess_eq_indicator`, `posExcess_le_add`, `abs_posExcess_sub_le`, `posExcess_anti`, `expectedPosExcess_def`, `integrable_posExcess`, `integrable_indicator_ge`, `expectedPosExcess_nonneg`, `expectedPosExcess_anti`, `abs_expectedPosExcess_sub_le`, `continuous_expectedPosExcess`, `expectedPosExcess_eq_integral_sub`).
- `ProbabilityTheory.reservationPotential`, `ProbabilityTheory.existsUnique_reservationPotential_eq_zero`, `ProbabilityTheory.reservationThreshold`: reservation potential and unique root (`reservationPotential_def`, `abs_reservationPotential_sub_le`, `continuous_reservationPotential`, `strictAnti_reservationPotential`, `reservationThreshold_spec`, `mul_expectedPosExcess_reservationThreshold`, `reservationThreshold_eq_iff`, `reservationThreshold_nonneg`, `mul_expectedPosExcess_le_of_ge_reservationThreshold`, `reservationThreshold_pos_iff`, `reservationThreshold_eq_zero_of_expectedPosExcess_zero_eq_zero`, `measureReal_ge_reservationThreshold_pos`).
- `ProbabilityTheory.rewardRateRatio`: stationary renewal reward-rate ratio (`rewardRateRatio_def`, `rewardRateRatio_le_div`, `rewardRateRatio_reservationThreshold`, `rewardRateRatio_eq_div_iff`, `isGreatest_rewardRateRatio`, `sSup_rewardRateRatio`).
- `ProbabilityTheory.seqNaturalFiltration`, `ProbabilityTheory.thresholdStoppingTime`, `ProbabilityTheory.stoppedReward`, `ProbabilityTheory.lintegral_enat_eq_tsum_measure_ge`: discrete-time filtration, threshold hitting time, stopped reward, and tail-sum identity.
- `ProbabilityTheory.measure_lt_thresholdStoppingTime`, `ProbabilityTheory.measure_thresholdStoppingTime_eq_succ`, `ProbabilityTheory.ae_thresholdStoppingTime_lt_top`, `ProbabilityTheory.lintegral_thresholdStoppingTime`, `ProbabilityTheory.lintegral_thresholdStoppingTime_lt_top`, `ProbabilityTheory.toReal_lintegral_thresholdStoppingTime`, `ProbabilityTheory.integrable_stoppedReward_thresholdStoppingTime`, `ProbabilityTheory.integral_stoppedReward_thresholdStoppingTime`: geometric distribution and stopped reward expectation of threshold stopping times.
- `ProbabilityTheory.lintegral_posExcess_stoppedReward_le`, `ProbabilityTheory.erealExpectation`, `ProbabilityTheory.renewalRewardRateEReal`, `ProbabilityTheory.renewalRewardRateEReal_le_reservationThreshold_div`, `ProbabilityTheory.renewalRewardRateEReal_thresholdStoppingTime`, `ProbabilityTheory.renewalRewardRateEReal_thresholdStoppingTime_reservationThreshold`: Wald-style excess bound and global optimality over all finite-mean stopping times.
- `ProbabilityTheory.exists_reservationThreshold_pos_bernoulli`, `ProbabilityTheory.exists_measureReal_ge_reservationThreshold_eq_zero`: nontrivial witnesses on `Bool`.

**Sources**: [Chow & Robbins 1963](https://doi.org/10.1007/bf00535296), *On optimal stopping rules*; [Moustakides 1986](https://doi.org/10.1214/aos/1176350164), *Optimal Stopping Times for Detecting Changes in Distributions*; [Grigelionis & Shiryaev 1966](https://doi.org/10.1137/1111060), *On Stefan's Problem and Optimal Stopping Rules for Markov Processes*; [Kertz 1986](https://doi.org/10.1016/0047-259x(86)90095-3), *Stop rule and supremum expectations of i.i.d. random variables: A complete comparison by conjugate duality*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### The Classical Rank-Based Secretary Problem

`PaperLib.Probability.OptimalStopping.SecretaryProblem` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/SecretaryProblem.lean) · 26 public theorems · 15 definitions · 780 lines

Flags: 2 formalization caveats

This module develops the finite-horizon rank-based secretary problem (best-choice problem) and its asymptotic `1 / e` optimal value under standard Lean axioms (Lindley 1961; Dynkin 1963; Gilbert and Mosteller, *J. Amer. Statist. Assoc.*, 1966; Ferguson, *Statist. Sci.*, 1989). Sequential arrivals `f : Fin m → α` from a linearly ordered type `α` are observed via prefix relative-order permutations `ProbabilityTheory.relativeOrderPrefix t f` (`Tuple.sort` of `(f 0, ..., f t)`). We evaluate every skip-then-record policy `ProbabilityTheory.thresholdRankRule m r`, prove by backward dynamic programming that `ProbabilityTheory.secretaryOptValue m` is the greatest winning probability over all behavioral rank-based rules `ProbabilityTheory.RankSecretaryRule m`, and establish `lim_{m → ∞} secretaryOptValue m = Real.exp (-1)`.

**Main declarations**

- `ProbabilityTheory.secretaryThresholdProb`, `ProbabilityTheory.secretaryOptValue`: threshold winning probabilities and finite-horizon optimal secretary values.
- `ProbabilityTheory.secretaryPrefix`, `ProbabilityTheory.relativeOrderPrefix`: prefix tuples, relative-order permutations, and strict-monotonicity invariance.
- `ProbabilityTheory.RankSecretaryRule`, `ProbabilityTheory.rankSecretaryStopProbAt`, `ProbabilityTheory.rankSecretaryWinProb`, `ProbabilityTheory.thresholdRankRule`: behavioral rank-based stopping rules and skip-then-record threshold policies.
- `ProbabilityTheory.rankSecretaryWinProb_thresholdRankRule`, `ProbabilityTheory.rankSecretaryWinProb_le_secretaryOptValue`, `ProbabilityTheory.isGreatest_rankSecretaryWinProb`: threshold evaluation and global optimality.
- `ProbabilityTheory.secretaryOptValue_le_exp_neg_one_add_inv`, `ProbabilityTheory.tendsto_secretaryOptValue`: quantitative upper bound and `1 / e` limit.

**Sources**: [Ferguson 1989](https://doi.org/10.1214/ss/1177012493), *Who Solved the Secretary Problem?*; [Gilbert & Mosteller 1966](https://doi.org/10.1080/01621459.1966.10502008), *Recognizing the Maximum of a Sequence*; [Bruss 2000](https://doi.org/10.1214/aop/1019160340), *Sum the odds to one and stop*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Shiryaev 1996](https://doi.org/10.1007/978-1-4757-2539-1), *Probability*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Smooth-Fit Boundary Identities and Convex Stopping Payoffs

`PaperLib.Probability.OptimalStopping.SmoothFit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/SmoothFit.lean) · 30 public theorems · 2 definitions · 548 lines

Building on `PaperLib.Probability.OptimalStopping.FreeBoundary`, this module establishes value-matching, spatial and temporal smooth-fit derivative identities, continuation-side second spatial derivative limits, and the generic second-derivative discontinuity along a parabolic free boundary `x = b(t)`, together with convexity, Lipschitz continuity, one-sided kink derivatives, and distributional integration by parts for the American put stopping payoff:

1. **Smooth-fit boundary identities and second-derivative jump**: value matching `ProbabilityTheory.value_eq_payoff_at_boundary`, spatial smooth fit `ProbabilityTheory.value_spaceDeriv_eq_payoff_spaceDeriv_at_boundary`, the Fréchet chain rule along `s ↦ (s, b s)` (`ProbabilityTheory.hasDerivAt_comp_boundary`), temporal smooth fit `ProbabilityTheory.value_timeDeriv_eq_payoff_timeDeriv_at_boundary`, continuation-side second spatial derivative limits and right-hand derivatives (`ProbabilityTheory.tendsto_spaceSecondDeriv_at_boundary`, `ProbabilityTheory.value_spaceSecondDeriv_at_boundary`, `ProbabilityTheory.derivWithin_spaceDeriv_at_boundary`, `ProbabilityTheory.upperSpaceDeriv_spaceDeriv_at_boundary`), and failure of `C^2` spatial fit at boundaries where `parabolicOperator mu a G t (b t) ≠ 0` (`ProbabilityTheory.not_differentiableAt_spaceDeriv_at_boundary`).
2. **Convex American put payoff and distributional integration by parts**: `ProbabilityTheory.americanPutPayoff` (`max (K - x) 0`) and its weak first derivative `ProbabilityTheory.americanPutWeakDeriv` (`-1_{(-∞, K)}`), with nonnegativity, antitonicity, global convexity (`ProbabilityTheory.convexOn_americanPutPayoff`), `1`-Lipschitz continuity (`ProbabilityTheory.lipschitzWith_americanPutPayoff`), classical derivatives away from `x = K`, strict kink non-differentiability at `x = K` (`ProbabilityTheory.not_differentiableAt_americanPutPayoff_self`), and distributional integration by parts across `a ≤ K ≤ B` (`ProbabilityTheory.integral_americanPutWeakDeriv_mul`, `ProbabilityTheory.integral_americanPutPayoff_mul_deriv`).

**Main declarations**

- `ProbabilityTheory.value_eq_payoff_at_boundary`, `ProbabilityTheory.value_spaceDeriv_eq_payoff_spaceDeriv_at_boundary`, `ProbabilityTheory.value_timeDeriv_eq_payoff_timeDeriv_at_boundary`: value matching and spatial and temporal smooth-fit identities along a free boundary `x = b(t)`.
- `ProbabilityTheory.hasDerivAt_comp_boundary`, `ProbabilityTheory.tendsto_spaceSecondDeriv_at_boundary`, `ProbabilityTheory.value_spaceSecondDeriv_at_boundary`, `ProbabilityTheory.derivWithin_spaceDeriv_at_boundary`, `ProbabilityTheory.upperSpaceDeriv_spaceDeriv_at_boundary`, `ProbabilityTheory.hasDerivWithinAt_spaceDeriv_Iio_at_boundary`, `ProbabilityTheory.derivWithin_spaceDeriv_Iio_at_boundary`, `ProbabilityTheory.lowerSpaceDeriv_spaceDeriv_at_boundary`, `ProbabilityTheory.derivWithin_Ioi_sub_derivWithin_Iio_spaceDeriv_at_boundary`, `ProbabilityTheory.upperSpaceDeriv_sub_lowerSpaceDeriv_spaceDeriv_at_boundary`, `ProbabilityTheory.not_differentiableAt_spaceDeriv_at_boundary`: boundary curve chain rule, continuation-side second spatial derivative limit and right-hand derivative, and failure of `C^2` spatial fit when `parabolicOperator mu a G t (b t) ≠ 0`.
- `ProbabilityTheory.americanPutPayoff`, `ProbabilityTheory.americanPutWeakDeriv`, `ProbabilityTheory.convexOn_americanPutPayoff`, `ProbabilityTheory.lipschitzWith_americanPutPayoff`, `ProbabilityTheory.hasDerivAt_americanPutPayoff_of_ne`, `ProbabilityTheory.not_differentiableAt_americanPutPayoff_self`, `ProbabilityTheory.integral_americanPutWeakDeriv_mul`, `ProbabilityTheory.integral_americanPutPayoff_mul_deriv`: convex American put payoff, weak derivative, kink calculus, and distributional integration by parts across the strike kink.

**Sources**: [Jacka 1991](https://doi.org/10.1111/j.1467-9965.1991.tb00007.x), *Optimal Stopping and the American Put*; [Carr, Jarrow & Myneni 1992](https://doi.org/10.1111/j.1467-9965.1992.tb00040.x), *Alternative Characterizations of American Put Options*; [Grigelionis & Shiryaev 1966](https://doi.org/10.1137/1111060), *On Stefan's Problem and Optimal Stopping Rules for Markov Processes*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*; [Bensoussan & Lions 1982](https://doi.org/10.1016/s0168-2024(08)x7013-4), *Applications of Variational Inequalities in Stochastic Control*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


### Finite-Horizon Optimal Stopping and the Snell Envelope

`PaperLib.Probability.OptimalStopping.SnellEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/SnellEnvelope.lean) · 47 public theorems · 7 definitions · 922 lines

This module develops discrete-time finite-horizon optimal stopping via backward dynamic programming and the Snell envelope `ProbabilityTheory.snellEnvelope`. Given a real-valued reward process `Z : ℕ → Ω → ℝ`, a filtration `ℱ : Filtration ℕ m0`, a measure `μ`, and a finite horizon `N : ℕ`, `snellEnvelope Z ℱ μ N` agrees with `Z` from date `N` onward and satisfies the backward Bellman recursion `U_n(ω) = max (Z_n(ω)) (μ[U_{n + 1} | ℱ n](ω))` for `n < N`.

**Main declarations**

- `ProbabilityTheory.snellEnvelope`: finite-horizon Snell envelope defined by backward dynamic programming (`snellEnvelope_def`, `snellEnvelope_self`, `snellEnvelope_of_ge`, `snellEnvelope_of_lt`, `le_snellEnvelope`).
- `ProbabilityTheory.IsAdmissibleStoppingTime`: stopping times `τ` taking values in `[n, N]` (`isAdmissibleStoppingTime_def`, `isAdmissibleStoppingTime_iff`).
- `ProbabilityTheory.firstOptimalStoppingTime`: first date `k ∈ [n, N]` at which `snellEnvelope Z ℱ μ N k ω ≤ Z k ω` (`firstOptimalStoppingTime_def`, `le_firstOptimalStoppingTime`, `firstOptimalStoppingTime_le`, `firstOptimalStoppingTime_self`, `lt_firstOptimalStoppingTime_iff`, `firstOptimalStoppingTime_le_iff`, `stoppedValue_snellEnvelope_firstOptimalStoppingTime`).
- `ProbabilityTheory.stronglyMeasurable_snellEnvelope`, `ProbabilityTheory.StronglyAdapted.snellEnvelope`, `ProbabilityTheory.integrable_snellEnvelope`, `ProbabilityTheory.condExp_snellEnvelope_succ_le`, `ProbabilityTheory.condExp_snellEnvelope_succ_ae_le`, `ProbabilityTheory.condExp_snellEnvelope_ae_le`, `ProbabilityTheory.supermartingale_stoppedProcess_snellEnvelope`: regularity and supermartingale properties of the Snell envelope.
- `ProbabilityTheory.snellEnvelope_ae_le_of_dom`, `ProbabilityTheory.snellEnvelope_ae_le_of_supermartingale`: Snell minimality among dominating sequences with supermartingale-type conditional expectation decay.
- `ProbabilityTheory.isStoppingTime_firstOptimalStoppingTime`, `ProbabilityTheory.isAdmissibleStoppingTime_firstOptimalStoppingTime`, `ProbabilityTheory.integrable_stoppedValue_of_isAdmissibleStoppingTime`, `ProbabilityTheory.condExp_stoppedValue_snellEnvelope_firstOptimalStoppingTime`, `ProbabilityTheory.condExp_stoppedValue_firstOptimalStoppingTime`, `ProbabilityTheory.condExp_stoppedValue_snellEnvelope_ae_le`, `ProbabilityTheory.condExp_stoppedValue_ae_le_stoppedValue_snellEnvelope`, `ProbabilityTheory.condExp_stoppedValue_ae_le_snellEnvelope`, `ProbabilityTheory.condExp_stoppedValue_ae_le_firstOptimalStoppingTime`, `ProbabilityTheory.integral_stoppedValue_le_snellEnvelope`, `ProbabilityTheory.integral_snellEnvelope_eq_stoppedValue_firstOptimalStoppingTime`, `ProbabilityTheory.integral_stoppedValue_le_firstOptimalStoppingTime`, `ProbabilityTheory.isGreatest_integral_stoppedValue`: Bellman optimality and attainment of the optimal expected reward by `firstOptimalStoppingTime`.
- `ProbabilityTheory.exists_snellEnvelope_strict_continuation`, `ProbabilityTheory.exists_snellEnvelope_immediate_stopping`, `ProbabilityTheory.exists_isAdmissibleStoppingTime`, `ProbabilityTheory.exists_not_isAdmissibleStoppingTime`: sharpness and non-vacuity witnesses on `Bool`.

**Sources**: [Chow & Robbins 1963](https://doi.org/10.1007/bf00535296), *On optimal stopping rules*; [Novikov & Shiryaev 2005](https://doi.org/10.1137/s0040585x97981093), *On an Effective Solution of the Optimal Stopping Problem for Random Walks*; [Hill & Kertz 1982](https://doi.org/10.1214/aop/1176993861), *Comparisons of Stop Rule and Supremum Expectations of I.I.D. Random Variables*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Edgar & Sucheston 1992](https://doi.org/10.1017/cbo9780511574740), *Stopping Times and Directed Processes*; [Williams 1991](https://doi.org/10.1017/cbo9780511813658), *Probability with Martingales*


### Extremal Optimal Stopping Rules, Doob Decomposition of the Snell Envelope, and Markovian Bellman

`PaperLib.Probability.OptimalStopping.SnellProphet.ExtremalStoppingRules` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/SnellProphet/ExtremalStoppingRules.lean) · 70 public theorems · 15 definitions · 1,339 lines

This module extends the finite-horizon discrete-time Snell envelope `ProbabilityTheory.snellEnvelope` with extremal optimal stopping times, the Doob supermartingale decomposition of the Snell envelope, the monotone one-step lookahead (OLA) stopping rule, and the Markovian Bellman dynamic programming reduction.

**Main declarations**

- `ProbabilityTheory.SnellProphet.snellStopped`, `snellCompensator`, `snellMartingalePart`: horizon-stopped Snell envelope and its Doob decomposition `Ũ = M - A`, agreeing a.e. with `MeasureTheory.predictablePart` and `MeasureTheory.martingalePart`.
- `ProbabilityTheory.SnellProphet.IsOptimalStopping`, `minimalOptStopping`, `maximalOptStopping`: optimality on `[n, N]` and minimal/maximal optimal stopping times.
- `ProbabilityTheory.SnellProphet.snell_stopped_isMartingale_upTo_minOpt`, `snell_stopped_isMartingale_upTo_maxOpt`, `isOptimalStopping_iff_between_and_martingale`: stopped martingale properties and complete characterization of optimal stopping times on `[0, N]`.
- `ProbabilityTheory.SnellProphet.oneStepLookahead`, `IsMonotoneStoppingProblem`, `oneStepLookahead_ae_eq_minimalOptStopping`, `isOptimalStopping_oneStepLookahead`: monotone one-step lookahead (OLA) optimality theorem.
- `ProbabilityTheory.SnellProphet.markovBellmanValue`, `markovian_bellman_value_eq_snell`: Markovian backward Bellman recursion and a.e. coincidence with the Snell envelope.
- `ProbabilityTheory.SnellProphet.exists_strictly_separated_extremal_optimal_stopping`, `exists_isMonotoneStoppingProblem_nonconst`, `exists_not_isMonotoneStoppingProblem`, `exists_markovian_bellman_witness`: non-vacuity and sharpness witnesses.

**Sources**: [Chow & Robbins 1963](https://doi.org/10.1007/bf00535296), *On optimal stopping rules*; [Novikov & Shiryaev 2005](https://doi.org/10.1137/s0040585x97981093), *On an Effective Solution of the Optimal Stopping Problem for Random Walks*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Edgar & Sucheston 1992](https://doi.org/10.1017/cbo9780511574740), *Stopping Times and Directed Processes*; [Peskir & Shiryaev 2006](https://doi.org/10.1007/978-3-7643-7390-0), *Optimal Stopping and Free-Boundary Problems*


### Krengel–Sucheston–Garling Prophet Inequality and Wald's Stopped-Sum Identities

`PaperLib.Probability.OptimalStopping.SnellProphet.ProphetInequalityWald` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/SnellProphet/ProphetInequalityWald.lean) · 26 public theorems · 4 definitions · 1,330 lines

This module develops two foundational pillars of discrete-time optimal stopping and sequential analysis:

1. **Krengel–Sucheston–Garling `1 / 2`-Prophet Inequality and Tightness**: For an arbitrary finite sequence `X 0, …, X (n - 1)` (`n ≥ 1`) of independent, nonnegative, integrable random variables (not necessarily identically distributed):
- **General balanced-revenue threshold decomposition (`prophet_general_threshold_bound`, `prophet_general_strict_threshold_bound`)**: for every threshold `t : ℝ`, stopping at the weak exceedance rule `firstExceedanceTime X n (fun _ ↦ t)` (resp. strict exceedance rule `strictExceedanceTime X n (fun _ ↦ t)`) achieves at least `t * μ.real {ω | t ≤ finMax X n ω} +` `μ.real {ω | finMax X n ω < t} * ∫ ω, max (finMax X n ω - t) 0 ∂μ` (resp. with `{ω | t < finMax X n ω}` and `{ω | finMax X n ω ≤ t}`).
- **Samuel-Cahn mean-threshold `1 / 2` bound (`prophet_threshold_half_bound`)**: for the constant threshold `t = prophetMeanThreshold μ X n = (1 / 2) * ∫ ω, finMax X n ω ∂μ`, stopping at `firstExceedanceTime X n (fun _ ↦ t)` (and hence also at `minimalOptStopping X (iidNaturalFiltration X) μ (n - 1) 0` and the Snell envelope `snellEnvelope X (iidNaturalFiltration X) μ (n - 1) 0`) achieves expected reward at least `(1 / 2) * ∫ ω, finMax X n ω ∂μ`.
- **Samuel-Cahn median-threshold `1 / 2` bound (`prophet_median_half_bound`, `prophet_median_half_bound_of_atomless`)**: for the median threshold `m = prophetMedianThreshold μ X n = (μ.map (finMax X n)).quantile (1 / 2)`, at least one of the weak exceedance rule `firstExceedanceTime X n (fun _ ↦ m)` and the strict exceedance rule `strictExceedanceTime X n (fun _ ↦ m)` (and in particular the Snell envelope `snellEnvelope` and `minimalOptStopping`, and both rules whenever `μ.map (finMax X n) {m} = 0`) achieves expected reward at least `(1 / 2) * ∫ ω, finMax X n ω ∂μ`.
- **Tightness / Sharpness (`prophet_half_sharp_witness`)**: for every `ε > 0`, there exist a finite probability space `Bool`, natural filtration, and `2` independent nonnegative integrable random variables `X 0, X 1` with `0 < ∫ ω, finMax X 2 ω ∂μ` such that every admissible stopping time `τ` (as well as the Snell envelope at date `0`) satisfies `∫ ω, stoppedValue X τ ω ∂μ < (1 / 2 + ε) * ∫ ω, finMax X 2 ω ∂μ`.
2. **Wald's Stopped-Sum Identities**: Connecting stopped cumulative partial sums `stoppedPartialSum X τ` and stopped index expectations `∫ ω, ((τ ω).untopD 0 : ℝ) ∂μ` with `WaldIdentity`, `WaldMoment`, and `WaldExponential`:
- **Wald's First Identity (`wald_first_identity_stoppedSum`, `wald_first_identity_stoppedSum_of_le`)**: for both bounded stopping times `τ ≤ N` (under adapted increments with `μ[X k | ℱ k] =ᵐ[μ] fun _ ↦ m`) and unbounded integrable stopping times `Integrable (fun ω ↦ ((τ ω).untopD 0 : ℝ)) μ` (under `prefixFiltration` i.i.d. `L¹` increments), `∫ ω, stoppedPartialSum X τ ω ∂μ = (∫ ω, ((τ ω).untopD 0 : ℝ) ∂μ) * m`.
- **Wald's Second Identity (`wald_second_variance_identity`, `wald_second_variance_identity_of_le`)**: for both bounded stopping times `τ ≤ N` (under adapted `L²` increments with conditional mean `m` and conditional variance `σSq`) and unbounded integrable stopping times `Integrable (fun ω ↦ ((τ ω).untopD 0 : ℝ)) μ` (under step-independent or `prefixFiltration` i.i.d. `L²` increments), `∫ ω, (stoppedPartialSum X τ ω - ((τ ω).untopD 0 : ℝ) * m) ^ 2 ∂μ =` `(∫ ω, ((τ ω).untopD 0 : ℝ) ∂μ) * σSq`.
- **Wald's Exponential Martingale Identity (`wald_exponential_martingale_identity`, `wald_exponential_martingale_identity_of_le`)**: for bounded stopping times `τ ≤ N` and unbounded stopping times under the tilt/upper-bound guard, `∫ ω, Real.exp (θ * stoppedPartialSum X τ ω - ((τ ω).untopD 0 : ℝ) * cgf (X 0) μ θ) ∂μ = 1`.
- **Non-degenerate witness (`exists_nondegenerate_prophet_and_wald_witness`)**.

**Main declarations**

- `ProbabilityTheory.SnellProphet.strictExceedanceTime`: earliest `k < n - 1` with `t k < X k ω`, defaulting to `n - 1`.
- `ProbabilityTheory.SnellProphet.prophetMeanThreshold`: `(1 / 2) * ∫ ω, finMax X n ω ∂μ`.
- `ProbabilityTheory.SnellProphet.prophetMedianThreshold`: `(μ.map (finMax X n)).quantile (1 / 2)`.
- `ProbabilityTheory.SnellProphet.prophet_general_threshold_bound`, `ProbabilityTheory.SnellProphet.prophet_general_strict_threshold_bound`: general balanced-revenue threshold lower bounds for weak and strict first-exceedance stopping rules.
- `ProbabilityTheory.SnellProphet.prophet_threshold_half_bound`: Krengel–Sucheston–Garling `1 / 2` prophet inequality via the mean-half threshold.
- `ProbabilityTheory.SnellProphet.prophet_median_half_bound`, `ProbabilityTheory.SnellProphet.prophet_median_half_bound_of_atomless`: Krengel–Sucheston–Garling `1 / 2` prophet inequality via the median threshold.
- `ProbabilityTheory.SnellProphet.prophet_half_sharp_witness`: sharpness (`< 1 / 2 + ε`) on an explicit two-step independent instance for every `ε > 0`.
- `ProbabilityTheory.SnellProphet.stoppedPartialSum`: stopped cumulative partial sum `stoppedValue (partialSumProcess X) τ`.
- `ProbabilityTheory.SnellProphet.wald_first_identity_stoppedSum`, `ProbabilityTheory.SnellProphet.wald_first_identity_stoppedSum_of_le`: Wald's first identity.
- `ProbabilityTheory.SnellProphet.wald_second_variance_identity`, `ProbabilityTheory.SnellProphet.wald_second_variance_identity_of_le`: Wald's second identity.
- `ProbabilityTheory.SnellProphet.wald_exponential_martingale_identity`, `ProbabilityTheory.SnellProphet.wald_exponential_martingale_identity_of_le`: Wald's fundamental exponential martingale identity.
- `ProbabilityTheory.SnellProphet.exists_nondegenerate_prophet_and_wald_witness`: joint non-vacuity witness.

**Sources**: [Samuel-Cahn 1984](https://doi.org/10.1214/aop/1176993150), *Comparison of Threshold Stop Rules and Maximum for Independent Nonnegative Random Variables*; [Hill & Kertz 1982](https://doi.org/10.1214/aop/1176993861), *Comparisons of Stop Rule and Supremum Expectations of I.I.D. Random Variables*; [Kertz 1986](https://doi.org/10.1016/0047-259x(86)90095-3), *Stop rule and supremum expectations of i.i.d. random variables: A complete comparison by conjugate duality*; [Shiryaev 1978](https://doi.org/10.1007/978-3-540-74011-7), *Optimal Stopping Rules*; [Edgar & Sucheston 1992](https://doi.org/10.1017/cbo9780511574740), *Stopping Times and Directed Processes*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Dyadic Stopping-Time Approximations and Stopped Change of Measure

`PaperLib.Probability.OptimalStopping.StoppedMeasureChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/OptimalStopping/StoppedMeasureChange.lean) · 32 public theorems · 4 definitions · 669 lines

This module formalizes real-valued dyadic ceiling stopping-time approximations (including monotonicity, grid refinement antitonicity, countable range, filtration stopping-time preservation, and exact compatibility with `TauCeti.dyadicCeilTime` on nonnegative times), stopping-time Radon–Nikodym change-of-measure relations with canonical `Measure.withDensity` bridges, and stopped Kallianpur–Striebel Bayes conditional expectation formulas:

1. **Real-valued dyadic ceiling stopping-time approximations**: `ProbabilityTheory.dyadicStoppingApprox` rounds `τ : Ω → ℝ` upwards to the mesh `2⁻ᵏ` grid, satisfying the sublevel identity `ProbabilityTheory.dyadicStoppingApprox_le_iff`, sandwich bounds `ProbabilityTheory.le_dyadicStoppingApprox` and `ProbabilityTheory.dyadicStoppingApprox_lt_add_two_zpow_neg`, order preservation `ProbabilityTheory.dyadicStoppingApprox_mono` and `ProbabilityTheory.monotone_dyadicStoppingApprox`, grid-refinement decrease `ProbabilityTheory.antitone_dyadicStoppingApprox`, countable range `ProbabilityTheory.countable_range_dyadicStoppingApprox`, pointwise convergence `ProbabilityTheory.tendsto_dyadicStoppingApprox`, stopping-time preservation `ProbabilityTheory.isStoppingTime_dyadicStoppingApprox`, and exact `ℝ≥0` agreement with `TauCeti.dyadicCeilTime` (`ProbabilityTheory.coe_toNNReal_dyadicStoppingApprox_eq_dyadicCeilTime`).
2. **Stopping-time Radon–Nikodym change-of-measure relation and witnesses**: `ProbabilityTheory.HasStoppingTimeChangeOfMeasure` pairs sub-`σ`-algebra inverse-density integration and global forward-density integration on `mτ`-measurable events, bridged from `Measure.withDensity` via `ProbabilityTheory.trim_withDensity_ofReal_condExp` and `ProbabilityTheory.hasStoppingTimeChangeOfMeasure_of_withDensity`, with explicit four-point product witnesses (`ProbabilityTheory.fourPointUnifMeasure`, `ProbabilityTheory.fourPointTiltedMeasure`, `ProbabilityTheory.exists_fourPoint_hasStoppingTimeChangeOfMeasure`, `ProbabilityTheory.exists_nontrivial_hasStoppingTimeChangeOfMeasure`, `ProbabilityTheory.exists_not_hasStoppingTimeChangeOfMeasure`).
3. **Stopped Kallianpur–Striebel Bayes formulas**: `ProbabilityTheory.condExp_stoppingTime_eq_inv_mul_condExp` and `ProbabilityTheory.condExp_stoppingTime_eq_condExp_div` derive the stopped conditional expectation identities from `HasStoppingTimeChangeOfMeasure`, complemented by `ProbabilityTheory.condExp_withDensity_eq_inv_mul_of_ae_eq` and `ProbabilityTheory.condExp_withDensity_eq_condExp_div_of_ae_eq`, which transport global `Measure.withDensity` tilts directly via `MeasureTheory.condExp_withDensity` without requiring global strict positivity of the stopped conditional density.

**Main definitions**

- `ProbabilityTheory.dyadicStoppingApprox`: dyadic ceiling approximation `τ_k(ω) = 2^(-k) ⌈2^k τ(ω)⌉` for `τ : Ω → ℝ`.
- `ProbabilityTheory.HasStoppingTimeChangeOfMeasure`: stopping-time Radon–Nikodym change-of-measure predicate pairing sub-`σ`-algebra inverse-density integration and global forward-density integration.
- `ProbabilityTheory.fourPointUnifMeasure`, `ProbabilityTheory.fourPointTiltedMeasure`: reference uniform and tilted probability measures on `Fin 2 × Fin 2` for explicit witnesses.

**Main results**

- `ProbabilityTheory.dyadicStoppingApprox_le_iff`, `ProbabilityTheory.le_dyadicStoppingApprox`, `ProbabilityTheory.dyadicStoppingApprox_lt_add_two_zpow_neg`, `ProbabilityTheory.dyadicStoppingApprox_mono`, `ProbabilityTheory.monotone_dyadicStoppingApprox`, `ProbabilityTheory.antitone_dyadicStoppingApprox`, `ProbabilityTheory.countable_range_dyadicStoppingApprox`, `ProbabilityTheory.tendsto_dyadicStoppingApprox`, `ProbabilityTheory.measurable_dyadicStoppingApprox`, `ProbabilityTheory.isStoppingTime_dyadicStoppingApprox`, `ProbabilityTheory.dyadicStoppingApprox_of_nonneg`, `ProbabilityTheory.dyadicStoppingApprox_nonneg`, `ProbabilityTheory.dyadicStoppingApprox_coe_nnreal`, `ProbabilityTheory.coe_toNNReal_dyadicStoppingApprox_eq_dyadicCeilTime`: analytical, order, measurability, filtration, and `TauCeti.dyadicCeilTime` bridge properties of `dyadicStoppingApprox`.
- `ProbabilityTheory.trim_withDensity_ofReal_condExp`, `ProbabilityTheory.hasStoppingTimeChangeOfMeasure_of_withDensity`: canonical `Measure.withDensity` bridges to `HasStoppingTimeChangeOfMeasure`.
- `ProbabilityTheory.fourPointUnifMeasure_ne_fourPointTiltedMeasure`, `ProbabilityTheory.exists_fourPoint_hasStoppingTimeChangeOfMeasure`, `ProbabilityTheory.exists_nontrivial_hasStoppingTimeChangeOfMeasure`, `ProbabilityTheory.not_hasStoppingTimeChangeOfMeasure_self_const_two`, `ProbabilityTheory.exists_not_hasStoppingTimeChangeOfMeasure`: explicit four-point product examples and a counterexample.
- `ProbabilityTheory.condExp_stoppingTime_eq_inv_mul_condExp`, `ProbabilityTheory.condExp_stoppingTime_eq_condExp_div`, `ProbabilityTheory.condExp_withDensity_eq_inv_mul_of_ae_eq`, `ProbabilityTheory.condExp_withDensity_eq_condExp_div_of_ae_eq`: stopped Kallianpur–Striebel Bayes conditional expectation formulas.

**Sources**: [Chow & Robbins 1963](https://doi.org/10.1007/bf00535296), *On optimal stopping rules*; [Grigelionis & Shiryaev 1966](https://doi.org/10.1137/1111060), *On Stefan's Problem and Optimal Stopping Rules for Markov Processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


