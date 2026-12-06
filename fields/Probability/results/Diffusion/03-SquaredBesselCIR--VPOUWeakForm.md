# Diffusion — SquaredBesselCIR – VPOUWeakForm

Area `PaperLib.Probability.Diffusion` of DeepMind's PaperLib: 207 modules, 5,641 public theorems, 970 definitions. This file is part 3 of 3 (37 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SquaredBesselCIR/Defs` | 44 | Squared Bessel and Cox–Ingersoll–Ross Diffusions: Definitions, Space-Time Itô Calculus, and Clock |
| `SquaredBesselCIR/Existence` | 1 | Global Strong Existence and Pathwise Uniqueness for CIR Diffusions |
| `SquaredBesselCIR/FellerBranching` | 8 | Strong SDE Theory for Feller Branching and Squared Bessel / CIR Diffusions |
| `SquaredBesselCIR/FellerBranchingMartingale` | 14 | Feller Branching Exponential Martingale and Law Uniqueness |
| `SquaredBesselCIR/FellerIto` | 11 | Continuous $L^2$ Itô Integrals and Continuous-Time Doob Maximal Inequality |
| `SquaredBesselCIR/FellerItoFormula` | 4 | Set-Integral Itô Formulas for $L^2$ Itô Processes |
| `SquaredBesselCIR/FellerItoProcess` | 7 | Continuous $L^2$ Itô Processes |
| `SquaredBesselCIR/FellerLaplace` | 34 | Feller Branching Laplace Exponent, Backward Kolmogorov PDE, and Path-Law Uniqueness |
| `SquaredBesselCIR/FellerLipschitzSDE` | 5 | Globally Lipschitz One-Dimensional Itô SDEs: Existence, Moment Bounds, and Uniqueness |
| `SquaredBesselCIR/TimeChange` | 2 | Exponential Time-Change Isomorphism Between Squared Bessel and CIR Diffusions |
| `SquaredBesselCIR/Transition` | 6 | Conditional Laplace Transform and Noncentral Chi-Squared Transition Laws for BESQ and CIR |
| `SquaredBesselCIR/Uniqueness` | 9 | Pathwise Uniqueness and Yamada–Watanabe Smoothings for CIR Diffusions |
| `StationaryFokkerPlanck` | 101 | Formal Fokker–Planck Adjoint, Speed-Density Stationarity, and Multivariate Gibbs Equilibria |
| `StationaryOrnsteinUhlenbeck` | 28 | Canonical 2D Stationary Independent Ornstein–Uhlenbeck Process and Discrete AR(1) Kernels |
| `Sticky/FellerWentzell` | 21 | Feller–Wentzell Sticky Generator Domain and Kink-Subtraction Equivalence |
| `Sticky/LocalTime` | 38 | Semimartingale Local Time, Tanaka's Formula, and Diffeomorphism Scaling |
| `Sticky/LogNormalKernel` | 26 | Log-Normal Transition Tail Monotonicity, Sticky Excursion Kernels, and Convex Stopping |
| `Sticky/MartingaleReprL1` | 3 | `L¹` Brownian Martingale Representation Theorem |
| `Sticky/VolkonskiiClock` | 41 | Volkonskii Sticky Time-Delay Clocks, Occupation Identity, and Atom Decomposition |
| `TimeChangeIto` | 4 | Time-Changed Stochastic Integrals and Dominated Optional Sampling |
| `TimeChangeReflected` | 93 | Time-Changed Reflected Brownian Motion for Piecewise-Continuous Diffusions |
| `TimeReversal` | 22 | Time Reversal of Multidimensional Additive-Noise Diffusions and Girsanov Entropy Bounds |
| `TransitionAction` | 58 | Control-Diffusion Realizations, Transition-Density Action Bounds, and Maurey Variance |
| `TubularProjection` | 44 | Tubular Metric Projection and Saisho Dyadic Step-Projection on $C^{2,\alpha}$ Domains |
| `TwoBarrierControl` | 18 | Càglàd Initial-Jump Control and Unconstrained `C¹` Uniqueness for Two-Barrier Reflected SDEs |
| `TwoBarrierExistence` | 9 | Two-Barrier Reflected Brownian SDEs: Existence and Pathwise Uniqueness |
| `TwoBarrierSDE` | 30 | Two-Barrier Reflected Brownian SDEs: Definition and Stieltjes Identities |
| `UnadjustedLangevin/Convergence` | 7 | Wasserstein Convergence of the Unadjusted Langevin Algorithm |
| `UnadjustedLangevin/GaussianWitness` | 2 | Concrete Gaussian Witness and Step-Size Boundary Sharpness for ULA |
| `UnadjustedLangevin/Gibbs` | 26 | Boltzmann–Gibbs Measures, Moments, Mollification, and Fisher Information |
| `UnadjustedLangevin/Invariance` | 3 | Gibbs Measure Invariance for Overdamped Langevin Diffusions |
| `UnderdampedLangevin` | 40 | Underdamped Langevin Dynamics: Phase-Space Gibbs Factorization and Generator Stationarity |
| `UnderdampedLangevinEuler` | 45 | Regularized Underdamped Langevin Euler–Maruyama Kernels and Dyadic Step Increments |
| `VPOUHarmonicity` | 42 | Reverse-Time VP-OU Generator and Doob $h$-Harmonicity |
| `VPOUHeatKernel` | 68 | Variance-Preserving Ornstein–Uhlenbeck Heat Kernel and Fokker–Planck Equation |
| `VPOUWeakContinuity` | 7 | Score-Drift $L^4$ Moment Envelope and $H^{-1}$ Dual-Norm Continuity for the VP-OU Weak Form |
| `VPOUWeakForm` | 32 | Weak Formulation, Integration by Parts, and Dual-Norm Estimates for the VP-OU Generator |

### Squared Bessel and Cox–Ingersoll–Ross Diffusions: Definitions, Space-Time Itô Calculus, and Clock

`PaperLib.Probability.Diffusion.SquaredBesselCIR.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/Defs.lean) · 44 public theorems · 9 definitions · 817 lines

This module defines $\delta$-dimensional squared Bessel ($\mathrm{BESQ}^\delta$) and Cox–Ingersoll–Ross ($\mathrm{CIR}$) diffusions on arbitrary raw filtrations under standard Lean axioms, proves algebraic closure rules and the space-time exponential-affine Itô formula for one-dimensional continuous Brownian Itô processes, and constructs the exponential time-change clock, transition scale factor, time-changed filtration, and Lévy-verified time-changed Brownian motion.

**Main declarations**

- `ProbabilityTheory.IsSquaredBesselProcess`, `ProbabilityTheory.isSquaredBesselProcess_def`, `ProbabilityTheory.isSquaredBesselProcess_iff`, `ProbabilityTheory.IsSquaredBesselProcess.isItoProcess`, `ProbabilityTheory.IsSquaredBesselProcess.ae_nonneg`: squared Bessel SDE predicate and API.
- `ProbabilityTheory.IsCIRProcess`, `ProbabilityTheory.isCIRProcess_def`, `ProbabilityTheory.isCIRProcess_iff`, `ProbabilityTheory.IsCIRProcess.isItoProcess`, `ProbabilityTheory.IsCIRProcess.ae_nonneg`, `ProbabilityTheory.isSquaredBesselProcess_iff_isCIRProcess`: Cox–Ingersoll–Ross SDE predicate and specialization at `(δ, 0, 2)`.
- `ProbabilityTheory.IsItoProcess.smul`, `ProbabilityTheory.IsItoProcess.sub`, `ProbabilityTheory.IsItoProcess.mul`, `ProbabilityTheory.IsItoProcess.of_contDiff_time`, `ProbabilityTheory.IsItoProcess.exp_affine_spaceTime`: algebraic closure and space-time exponential-affine Itô calculus.
- `ProbabilityTheory.cirTimeChange`, `ProbabilityTheory.cirInvClock`, `ProbabilityTheory.cirEta`, `ProbabilityTheory.cirClock`, `ProbabilityTheory.cirTimeChangedFiltration`, `ProbabilityTheory.cirScaleIntegrand`, `ProbabilityTheory.integral_Ioc_cirClock`, `ProbabilityTheory.integrableOn_Ioc_cirClock`: exponential time-change clock, inverse clock, transition scale factor, and Lebesgue change-of-variables formulas.
- `ProbabilityTheory.cirTimeChangedBrownian`, `ProbabilityTheory.brownianIntegrable_cirScaleIntegrand`, `ProbabilityTheory.cirTimeChangedBrownian_ae_eq_of_le`, `ProbabilityTheory.ae_continuous_cirTimeChangedBrownian`, `ProbabilityTheory.isFilteredPreBrownianReal_cirTimeChangedBrownian`: construction, sample-path continuity, and Paul Lévy verification of the time-changed Brownian motion.

**Sources**: [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Pitman & Yor 1981](https://doi.org/10.1007/bfb0088732), *Bessel processes and infinitely divisible laws*; [Göing-Jaeschke & Yor 2003](https://doi.org/10.3150/bj/1068128980), *A survey and some generalizations of Bessel processes*; [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Le Gall 2016](https://doi.org/10.1007/978-3-319-31089-3), *Brownian Motion, Martingales, and Stochastic Calculus*


### Global Strong Existence and Pathwise Uniqueness for CIR Diffusions

`PaperLib.Probability.Diffusion.SquaredBesselCIR.Existence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/Existence.lean) · 1 public theorems · 2 definitions · 1,492 lines

This module proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) global strong existence and pathwise uniqueness for the Cox–Ingersoll–Ross ($\mathrm{CIR}$) stochastic differential equation $$\mathrm{d}X_t = (a + b X_t)\,\mathrm{d}t + c\sqrt{X_t}\,\mathrm{d}W_t$$ for all $a \ge 0$, $b, c \in \mathbb{R}$, and every $\mathcal{F}_0$-strongly measurable almost surely nonnegative initial datum $\xi$, on an arbitrary filtered probability space $(\Omega, \mathcal{A}, (\mathcal{F}_t)_{t \ge 0}, P)$ without right-continuity or completeness assumptions on the filtration.

**Main declarations**

- `PaperLib.ProbabilityTheory.existsUnique_isCIRProcess`: global strong existence and pathwise uniqueness of nonnegative solutions to the CIR SDE for all $a \ge 0$, $b, c \in \mathbb{R}$, and every $\mathcal{F}_0$-strongly measurable almost surely nonnegative initial datum $\xi$.
- ##
- `\label{thm:diffusion-cir-existence}`: `PaperLib.ProbabilityTheory.existsUnique_isCIRProcess`.

**Literature-linked results**

- *theorem, exact match* — Global strong existence and pathwise uniqueness of nonnegative solutions to the Cox-Ingersoll-Ross SDE on an arbitrary filtered probability space. (1 declaration; Cox, Ingersoll & Ross 1985; Yamada & Watanabe 1971; Watanabe & Yamada 1971)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Watanabe & Yamada 1971](https://doi.org/10.1215/kjm/1250523620), *On the uniqueness of solutions of stochastic differential equations II*


### Strong SDE Theory for Feller Branching and Squared Bessel / CIR Diffusions

`PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerBranching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/FellerBranching.lean) · 8 public theorems · 13 definitions · 1,482 lines

Strong stochastic differential equation theory for the one-dimensional Feller branching / Cox–Ingersoll–Ross (CIR) / squared Bessel equation $$\mathrm{d}X_t = (b X_t + c)\,\mathrm{d}t + \sqrt{2 a \max(X_t, 0)}\,\mathrm{d}W_t$$ under standard Lean axioms: `ProbabilityTheory.IsFellerBranchingSDE`, `ProbabilityTheory.isFellerBranchingSDE_iff`, Yamada–Watanabe pathwise uniqueness (`ProbabilityTheory.indistinguishable_of_isFellerBranchingSDE`), strong existence (`ProbabilityTheory.exists_isFellerBranchingSDE`, `ProbabilityTheory.exists_isFellerBranchingSDE_const`), nonnegativity preservation (`ProbabilityTheory.IsFellerBranchingSDE.ae_nonneg`) and sharpness for $c < 0$ (`ProbabilityTheory.not_ae_nonneg_of_neg_drift`), the diffusion-generator martingale-problem identity (`ProbabilityTheory.IsFellerBranchingSDE.setIntegral_diffusionGenerator`), and the zero-drift shift equivalence (`ProbabilityTheory.isFellerBranchingSDE_add_linear_drift_iff`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsFellerBranchingSDE`, `isFellerBranchingSDE_iff`, `indistinguishable_of_isFellerBranchingSDE`, `IsFellerBranchingSDE.ae_nonneg`, `not_ae_nonneg_of_neg_drift`, `IsFellerBranchingSDE.setIntegral_diffusionGenerator`, `isFellerBranchingSDE_add_linear_drift_iff`, `exists_isFellerBranchingSDE`, `exists_isFellerBranchingSDE_const`

**Sources**: [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*


### Feller Branching Exponential Martingale and Law Uniqueness

`PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerBranchingMartingale` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/FellerBranchingMartingale.lean) · 14 public theorems · 4 definitions · 1,126 lines

Flags: 1 formalization caveat

This module proves the Laplace-transform exponential martingale identities and Skorokhod-path law uniqueness for nonnegative continuous $L^2$ Itô solutions of the Feller branching / squared Bessel SDE $$dX_t = c\,dt + \sqrt{2 a X_t^+}\,dW_t \qquad (a \ge 0,\; c \ge 0)$$ under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.setIntegral_fellerLaplace_eq_of_isL2ItoProcess`: set-integral Laplace martingale identity on any $\mathcal{F}_s$-measurable event $A$.
- `ProbabilityTheory.fellerExpIdentity_of_isL2ItoProcess`: finite-dimensional exponential martingale transition identity on $(\Omega, P)$.
- `ProbabilityTheory.toSkorokhodOfContinuous`, `ProbabilityTheory.toSkorokhodOfContinuous_apply`, `ProbabilityTheory.toSkorokhodOfContinuous_eq_ofContinuous_of_mem`, `ProbabilityTheory.toSkorokhodOfContinuous_eq_zero_of_notMem`, `ProbabilityTheory.continuous_toSkorokhodOfContinuous`, `ProbabilityTheory.ae_continuous_toSkorokhodOfContinuous`, `ProbabilityTheory.measurable_toSkorokhodOfContinuous`, `ProbabilityTheory.toSkorokhodOfContinuous_ae_eq`: measurable canonical `SkorokhodSpace ℝ` path realization of an almost surely continuous process.
- `ProbabilityTheory.fellerExpIdentity_map_toSkorokhodOfContinuous` and `ProbabilityTheory.map_toSkorokhodOfContinuous_eq_of_isL2ItoProcess`: induced exponential martingale identity and law uniqueness in `SkorokhodSpace ℝ` for nonnegative Feller branching $L^2$ Itô processes starting at $0$.
- `ProbabilityTheory.isL2ItoProcess_zero_feller`, `ProbabilityTheory.fellerExpIdentity_zero_process`, and `ProbabilityTheory.not_fellerExpIdentity_zero_of_pos_drift`: base and sharpness witnesses.

**Sources**: [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Pitman & Yor 1981](https://doi.org/10.1007/bfb0088732), *Bessel processes and infinitely divisible laws*; [Göing-Jaeschke & Yor 2003](https://doi.org/10.3150/bj/1068128980), *A survey and some generalizations of Bessel processes*; [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*


### Continuous $L^2$ Itô Integrals and Continuous-Time Doob Maximal Inequality

`PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerIto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/FellerIto.lean) · 11 public theorems · 2 definitions · 1,449 lines

This module builds continuous-time $L^2$ Itô integration directly on `TauCeti` under standard Lean axioms:

- `ProbabilityTheory.runningSupNorm`: extended-nonnegative running supremum over nonnegative rationals in $[0, T]$, with sample-path dominance, finiteness, measurability, and the continuous-time Doob $L^2$ maximal inequality `ProbabilityTheory.lintegral_sq_runningSupNorm_le_of_martingale`.
- `ProbabilityTheory.exists_isItoIntegral_of_brownianIntegrable`: existence of a continuous, predictable, square-integrable martingale realization of `TauCeti.Probability.IsItoIntegral` for every `TauCeti.BrownianIntegrable` integrand, with the Itô isometry, square compensator martingale, and Doob $L^2$ maximal bound.
- `ProbabilityTheory.exists_bounded_simpleGains_approx_of_isItoIntegral`, `ProbabilityTheory.properties_of_isItoIntegral_brownianIntegrable`, `ProbabilityTheory.isItoIntegral_zero`, and `ProbabilityTheory.isItoIntegral_sub_of_brownianIntegrable`: bounded simple-strategy approximation, transferred $L^2$/maximal properties for any realization, zero-integrand base case, and closure under subtraction.

**Public declarations** (extracted from source; the module docstring lists none)

`runningSupNorm`, `runningSupNorm_def`, `runningSupNorm_apply`, `le_runningSupNorm_of_continuous`, `runningSupNorm_ne_top_of_continuous`, `measurable_runningSupNorm`, `lintegral_sq_runningSupNorm_le_of_martingale`, `exists_isItoIntegral_of_brownianIntegrable`, `exists_bounded_simpleGains_approx_of_isItoIntegral`, `properties_of_isItoIntegral_brownianIntegrable`, `isItoIntegral_zero`, `isItoIntegral_sub_of_brownianIntegrable`

**Sources**: [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Le Gall 2016](https://doi.org/10.1007/978-3-319-31089-3), *Brownian Motion, Martingales, and Stochastic Calculus*


### Set-Integral Itô Formulas for $L^2$ Itô Processes

`PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerItoFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/FellerItoFormula.lean) · 4 public theorems · 1 definitions · 1,476 lines

This module develops both spatial $C^2$ and space-time set-integral Itô formulas for continuous $L^2$ Itô processes on `TauCeti` and `PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerItoProcess` under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.setIntegral_ito_space` and `ProbabilityTheory.integral_ito_space`: spatial $C^2$ Itô formula over any $\mathcal{F}_s$-measurable event $A$ (and over $\Omega$).
- `ProbabilityTheory.setIntegral_ito_spaceTime` and `ProbabilityTheory.integral_ito_spaceTime`: space-time Itô formula on $[s, t] \times \mathbb{R}$ over $A \in \mathcal{F}_s$ (and $\Omega$).

**Sources**: [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*


### Continuous $L^2$ Itô Processes

`PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerItoProcess` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/FellerItoProcess.lean) · 7 public theorems · 1 definitions · 349 lines

This module develops continuous $L^2$ Itô processes on `TauCeti` and `PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerIto` under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsL2ItoProcess`: continuous, strongly predictable $L^2$ Itô process $X_t = X_0 + \int_0^t \mu_u\,\mathrm{d}u + I_t$ driven by an almost surely continuous filtered pre-Brownian motion $(\mathcal{F}, W, P)$.
- `ProbabilityTheory.IsL2ItoProcess.lintegral_sq_runningSupNorm_lt_top` and `ProbabilityTheory.IsL2ItoProcess.memLp_eval`: maximal $L^2$ integrability and pointwise $L^2(P)$ regularity.
- `ProbabilityTheory.IsL2ItoProcess.sub`, `ProbabilityTheory.IsL2ItoProcess.add_linear_time`, `ProbabilityTheory.IsL2ItoProcess.add_linear_time_iff`, `ProbabilityTheory.isL2ItoProcess_zero_diff_affine`, and `ProbabilityTheory.not_isL2ItoProcess_zero_of_pos_drift`: closure under subtraction and affine time shifts, together with base and sharpness witnesses.

**Sources**: [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Applebaum 2004](https://doi.org/10.1017/cbo9780511755323), *Lévy Processes and Stochastic Calculus*


### Feller Branching Laplace Exponent, Backward Kolmogorov PDE, and Path-Law Uniqueness

`PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerLaplace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/FellerLaplace.lean) · 34 public theorems · 3 definitions · 873 lines

This module develops the analytic Laplace-transform machinery for the zero-linear-drift Feller branching diffusion with immigration $\mathrm{d}X_t = c\,\mathrm{d}t + \sqrt{2 a X_t}\,\mathrm{d}W_t$ ($a \ge 0$, $c \ge 0$) under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.fellerLaplacePsi`, `ProbabilityTheory.fellerLaplaceFactor`, `ProbabilityTheory.fellerLaplaceSpaceTime`: the Laplace exponent $\psi_a(h, \lambda)$, immigration prefactor $\Phi_{a,c}(h, \lambda)$, and space-time exponential martingale test function $F(r, x) = \Phi_{a,c}(t - r, \lambda)\,e^{-\psi_a(t - r, \lambda) x}$.
- `ProbabilityTheory.hasDerivAt_fellerLaplaceSpaceTime_time`, `ProbabilityTheory.hasDerivAt_fellerLaplaceSpaceTime_space`, `ProbabilityTheory.hasDerivAt_deriv_fellerLaplaceSpaceTime_space`, `ProbabilityTheory.hasDerivAt_deriv_deriv_fellerLaplaceSpaceTime_space`, `ProbabilityTheory.fellerLaplaceSpaceTime_pde`: exact time and spatial derivatives and the backward Kolmogorov equation $\partial_r F + c\,\partial_x F + a x\,\partial_{xx} F = 0$.
- `ProbabilityTheory.abs_fellerLaplaceSpaceTime_le`, `ProbabilityTheory.abs_deriv_fellerLaplaceSpaceTime_time_le`, `ProbabilityTheory.abs_deriv_fellerLaplaceSpaceTime_space_le`, `ProbabilityTheory.abs_deriv_deriv_fellerLaplaceSpaceTime_space_le`, `ProbabilityTheory.abs_deriv_third_fellerLaplaceSpaceTime_space_le`, `ProbabilityTheory.abs_fellerLaplaceSpaceTime_time_taylor_le`, `ProbabilityTheory.abs_fellerLaplaceSpaceTime_space_taylor_le`: uniform derivative bounds and second/third-order Taylor remainder bounds on $r \le t$, $x \ge 0$.
- `ProbabilityTheory.measure_eq_of_integral_exp_neg_sum_eq`, `ProbabilityTheory.measure_eq_of_feller_exp_martingale`: multivariate half-space Laplace transform uniqueness and Skorokhod path-law uniqueness from the Feller exponential transition identity.
- `ProbabilityTheory.dirac_zero_feller_exp_identity`, `ProbabilityTheory.not_dirac_zero_feller_exp_identity_of_pos_drift`: positive and negative Dirac-path witnesses.

**Sources**: [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Pitman & Yor 1981](https://doi.org/10.1007/bfb0088732), *Bessel processes and infinitely divisible laws*; [Ethier & Kurtz 1986](https://doi.org/10.1002/9780470316658), *Markov Processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*


### Globally Lipschitz One-Dimensional Itô SDEs: Existence, Moment Bounds, and Uniqueness

`PaperLib.Probability.Diffusion.SquaredBesselCIR.FellerLipschitzSDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/FellerLipschitzSDE.lean) · 5 public theorems · 1 definitions · 1,453 lines

Strong $L^2$ theory for 1D Itô SDEs driven by an a.s. continuous filtered pre-Brownian motion under standard Lean axioms:

- `ProbabilityTheory.lintegral_sq_runningSupNorm_le_of_linear_growth`: uniform linear-growth Gronwall $L^2$ running-supremum bound independent of Lipschitz constants.
- `ProbabilityTheory.indistinguishable_of_lipschitz_itoSDE`: pathwise uniqueness for globally Lipschitz coefficients.
- `ProbabilityTheory.exists_lipschitz_itoSDE`: strong existence via Picard iteration.
- `ProbabilityTheory.affine_itoSDE_solution`, `ProbabilityTheory.not_zero_itoSDE_of_unit_initial`: base and sharpness witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`lintegral_sq_runningSupNorm_le_of_linear_growth`, `indistinguishable_of_lipschitz_itoSDE`, `exists_lipschitz_itoSDE`, `affine_itoSDE_solution`, `not_zero_itoSDE_of_unit_initial`

**Sources**: [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*


### Exponential Time-Change Isomorphism Between Squared Bessel and CIR Diffusions

`PaperLib.Probability.Diffusion.SquaredBesselCIR.TimeChange` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/TimeChange.lean) · 2 public theorems · 2 definitions · 1,107 lines

This module proves that rescaling a $\delta$-dimensional squared Bessel process ($\mathrm{BESQ}^\delta$) with $\delta = 4a / c^2$ ($a \ge 0, b \ne 0, c > 0$) by $e^{bt}$ along the deterministic exponential clock $C_{b,c}(t) = \frac{c^2}{4b}(1 - e^{-bt})$ produces a Cox–Ingersoll–Ross ($\mathrm{CIR}$) diffusion driven by the Lévy-verified time-changed Brownian motion, and constructs explicit `[Nontrivial]` Wiener-space witnesses (`Y_t = W_t^2` and `X_t = e^{-t} Y_{C_{-1,1}(t)}`) showing that neither SDE predicate is vacuous or drift-insensitive.

**Main declarations**

- `ProbabilityTheory.isCIRProcess_of_isSquaredBesselProcess`: space-time rescaling theorem sending $\mathrm{BESQ}^{4a/c^2}$ to $\mathrm{CIR}(a, b, c)$.
- `ProbabilityTheory.exists_nontrivial_squaredBessel_and_cir_witness`: constructive Wiener-space existence and non-degeneracy witness for `IsSquaredBesselProcess` and `IsCIRProcess`.

**Sources**: [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Pitman & Yor 1981](https://doi.org/10.1007/bfb0088732), *Bessel processes and infinitely divisible laws*; [Göing-Jaeschke & Yor 2003](https://doi.org/10.3150/bj/1068128980), *A survey and some generalizations of Bessel processes*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*


### Conditional Laplace Transform and Noncentral Chi-Squared Transition Laws for BESQ and CIR

`PaperLib.Probability.Diffusion.SquaredBesselCIR.Transition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/Transition.lean) · 6 public theorems · 2 definitions · 755 lines

This module derives the affine exponential conditional Laplace transform of a Cox–Ingersoll–Ross ($\mathrm{CIR}$) diffusion via space-time Itô calculus and Riccati ODE splicing, proves Laplace uniqueness for probability measures supported on $[0, \infty)$, and identifies the exact noncentral chi-squared transition laws of both $\mathrm{CIR}$ and squared Bessel ($\mathrm{BESQ}^\delta$) processes together with the Poisson-weighted cdf series expansion.

**Main declarations**

- `ProbabilityTheory.condExp_exp_neg_mul_isCIRProcess`: conditional Laplace transform $\mathbb{P}[e^{-\theta X_{t_2}} \mid \mathcal{F}_{t_1}]$ for $\theta \ge 0$.
- `ProbabilityTheory.eq_of_integral_exp_neg_mul_eq_of_pos`, `ProbabilityTheory.eq_of_integral_exp_neg_mul_eq`: half-line Laplace transform uniqueness for probability measures supported on $[0, \infty)$.
- `ProbabilityTheory.condExp_Iic_isCIRProcess`: exact noncentral chi-squared transition cdf for $\mathrm{CIR}(a, b, c)$ processes ($a \ge 0, c > 0$).
- `ProbabilityTheory.condExp_Iic_isSquaredBesselProcess`: exact noncentral chi-squared transition cdf for $\delta$-dimensional squared Bessel processes ($\delta \ge 0$).
- `ProbabilityTheory.noncentralChiSquared_cdf_eq_tsum`: Poisson-weighted series representation of `cdf (noncentralChiSquaredMeasure k l) x`.

**Sources**: [Feller 1951](https://doi.org/10.2307/1969318), *Two Singular Diffusion Problems*; [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*; [Pitman & Yor 1981](https://doi.org/10.1007/bfb0088732), *Bessel processes and infinitely divisible laws*; [Overbeck & Rydén 1997](https://doi.org/10.1017/s0266466600005880), *Estimation in the Cox-Ingersoll-Ross Model*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*


### Pathwise Uniqueness and Yamada–Watanabe Smoothings for CIR Diffusions

`PaperLib.Probability.Diffusion.SquaredBesselCIR.Uniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/SquaredBesselCIR/Uniqueness.lean) · 9 public theorems · 5 definitions · 1,019 lines

This module constructs explicit $C^2$ Yamada–Watanabe smoothings of $|\cdot|$ and proves unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) pathwise uniqueness for the Cox–Ingersoll–Ross ($\mathrm{CIR}$) stochastic differential equation $$\mathrm{d}X_t = (a + b X_t)\,\mathrm{d}t + c\sqrt{X_t}\,\mathrm{d}W_t$$ on an arbitrary filtered probability space $(\Omega, \mathcal{A}, (\mathcal{F}_t)_{t \ge 0}, P)$ without right-continuity or completeness assumptions on the filtration.

**Main declarations**

- `PaperLib.ProbabilityTheory.exists_yamadaWatanabe_smoothing`: explicit $C^2$ Yamada–Watanabe approximations $\varphi_k$ of $|\cdot|$ satisfying $|z| \le \varphi_k(z) + e^{-k(k-1)}$, $|\varphi_k'| \le 1$, $0 \le \varphi_k''$, $\varphi_k''(z)|z| \le 1/k$, and $\varphi_k''(z) \le 1 / (k e^{-k(k+1)})$.
- `PaperLib.ProbabilityTheory.indist_of_isCIRProcess`: pathwise uniqueness for `IsCIRProcess` with arbitrary parameters $a, b, c \in \mathbb{R}$, proved via `exists_yamadaWatanabe_smoothing`, localization on bounded balls, and Grönwall's inequality.
- ##
- `\label{subsec:diffusion-cir-yw-smoothing}`, `\label{lem:diffusion-cir-yw-smoothing}`: `PaperLib.ProbabilityTheory.exists_yamadaWatanabe_smoothing`.
- `\label{subsec:diffusion-cir-uniqueness-main}`, `\label{thm:diffusion-cir-uniqueness}`: `PaperLib.ProbabilityTheory.indist_of_isCIRProcess`.

**Literature-linked results**

- *theorem, exact match* — Explicit C^2 Yamada-Watanabe smoothings of |.| and pathwise uniqueness for Cox-Ingersoll-Ross diffusions. (2 declarations; Yamada & Watanabe 1971; Cox, Ingersoll & Ross 1985)
- *theorem, related* — Auxiliary square-root 1/2-Holder inequality and predictability/measurability helper lemmas for CIR diffusions. (7 declarations; Revuz & Yor 1999)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Yamada & Watanabe 1971](https://doi.org/10.1215/kjm/1250523691), *On the uniqueness of solutions of stochastic differential equations*; [Cox, Ingersoll & Ross 1985](https://doi.org/10.2307/1911242), *A Theory of the Term Structure of Interest Rates*


### Formal Fokker–Planck Adjoint, Speed-Density Stationarity, and Multivariate Gibbs Equilibria

`PaperLib.Probability.Diffusion.StationaryFokkerPlanck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/StationaryFokkerPlanck.lean) · 101 public theorems · 10 definitions · 1,226 lines

This module develops the one-dimensional and finite-coordinate formal $L^2$ Fokker–Planck (forward Kolmogorov) operators, probability current, Feller speed-density stationary equilibria with zero-flux drift inversion, and multivariate gradient-potential Boltzmann–Gibbs equilibria:

1. **1D probability current and Fokker–Planck operators** (`probabilityCurrent`, `fokkerPlanckAdjoint`, `itoFokkerPlanckAdjoint`), divergence form $\mathcal{L}^*_{b,a} p = -(\mathcal{J}_{b,a}(p))'$, scaling homogeneity, $C^2$ linearity, and $L^2(\mathbb{R})$ integration-by-parts duality against `diffusionGenerator` and `itoGenerator`.
2. **1D stationary speed weight, normalized speed density, and drift inversion** (`stationarySpeedWeight`, `stationarySpeedDensity`): bridge $w_{b,\sigma,x_0} = \frac{1}{2} m_{b,\sigma^2,x_0}$ to `speedDensity`, zero-flux stationarity, Lebesgue probability normalization (`InformationTheory.IsProbDensity`), basepoint invariance, and algebraic drift recovery $b(x) = \frac{(a p)'(x)}{2 p(x)}$.
3. **Multivariate Fokker–Planck operator and Boltzmann–Gibbs stationary densities** (`multivariateFokkerPlanckAdjoint`, `gradientDrift`, `isotropicDiffusionMatrix`, `gibbsStationaryWeight`, `gibbsStationaryDensity`), Clairaut–Schwarz symmetry on $C^2(\mathbb{R}^\iota)$, $L^2(\mathbb{R}^\iota)$ duality against `multivariateDiffusionGenerator`, and gradient-potential Gibbs equilibria, together with Ornstein–Uhlenbeck, planar quadratic Gibbs, and hypothesis-sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.probabilityCurrent`, `ProbabilityTheory.fokkerPlanckAdjoint`, `ProbabilityTheory.itoFokkerPlanckAdjoint`, `ProbabilityTheory.fokkerPlanckAdjoint_eq_neg_deriv_probabilityCurrent`, `ProbabilityTheory.integral_diffusionGenerator_mul_eq_integral_mul_fokkerPlanckAdjoint`, `ProbabilityTheory.integral_itoGenerator_mul_eq_integral_mul_itoFokkerPlanckAdjoint`.
- `ProbabilityTheory.stationarySpeedWeight`, `ProbabilityTheory.stationarySpeedDensity`, `ProbabilityTheory.stationarySpeedWeight_eq_half_speedDensity`, `ProbabilityTheory.probabilityCurrent_stationarySpeedWeight`, `ProbabilityTheory.itoFokkerPlanckAdjoint_stationarySpeedWeight`, `ProbabilityTheory.isProbDensity_stationarySpeedDensity`, `ProbabilityTheory.stationarySpeedDensity_basepoint_invariant`, `ProbabilityTheory.probabilityCurrent_eq_zero_and_drift_eq_of_fokkerPlanckAdjoint_eq_zero`.
- `ProbabilityTheory.multivariateFokkerPlanckAdjoint`, `ProbabilityTheory.coordPartial_comm_of_contDiff_two`, `integral_multivariateDiffusionGenerator_mul_eq_integral_mul_multivariateFokkerPlanckAdjoint`.
- `ProbabilityTheory.gradientDrift`, `ProbabilityTheory.isotropicDiffusionMatrix`, `ProbabilityTheory.gibbsStationaryWeight`, `ProbabilityTheory.gibbsStationaryDensity`, `ProbabilityTheory.multivariateFokkerPlanckAdjoint_gibbsStationaryWeight`, `ProbabilityTheory.isProbDensity_gibbsStationaryDensity`, `ProbabilityTheory.multivariateFokkerPlanckAdjoint_gibbsStationaryDensity`.

**Sources**: [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Gardiner 1983](https://doi.org/10.1007/978-3-662-02377-8), *Handbook of Stochastic Methods*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Feller 1954](https://doi.org/10.1090/s0002-9947-1954-0063607-6), *Diffusion Processes in One Dimension*


### Canonical 2D Stationary Independent Ornstein–Uhlenbeck Process and Discrete AR(1) Kernels

`PaperLib.Probability.Diffusion.StationaryOrnsteinUhlenbeck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/StationaryOrnsteinUhlenbeck.lean) · 28 public theorems · 8 definitions · 728 lines

This module constructs the canonical two-dimensional stationary independent Ornstein–Uhlenbeck continuous path process on `[0, ∞)` (`ProbabilityTheory.stationaryOU2DSpace`, `ProbabilityTheory.stationaryOU2DMeasure`, `ProbabilityTheory.stationaryIndependentOU2D`), the two-dimensional Duhamel pathwise map `ProbabilityTheory.ouDuhamelMap2D`, scaled planar Brownian motion `ProbabilityTheory.scaledWienerPath2D`, and the exact 1D and 2D diagonal discrete Gaussian AR(1) step kernels `ProbabilityTheory.discreteOU1DKernel` and `ProbabilityTheory.discreteOU2DKernel`. Built on two independent copies of `stdWienerInfinitePi` and the stationary Gaussian product initial law of `ouDuhamelMap2D`, Borel measurability, independence of the two coordinate path processes, exact stationarity of all one-dimensional marginals, exact auto- and cross-covariances, the pathwise Langevin integral equation, and the conditional moments of `discreteOU2DKernel`.

**Main declarations**

- `ProbabilityTheory.stationaryOU2DSpace`, `ProbabilityTheory.stationaryOU2DMeasure`, `ProbabilityTheory.scaledWienerPath`, `ProbabilityTheory.scaledWienerPath2D`, `ProbabilityTheory.ouDuhamelMap2D`, `ProbabilityTheory.continuous_ouDuhamelMap2D`, `ProbabilityTheory.stationaryIndependentOU2D`, `ProbabilityTheory.stationaryIndependentOU2D_apply`, `ProbabilityTheory.indepFun_stationaryIndependentOU2D_coords`, `ProbabilityTheory.hasLaw_stationaryIndependentOU2D_eval`, `ProbabilityTheory.covariance_stationaryIndependentOU2D_fst`, `ProbabilityTheory.covariance_stationaryIndependentOU2D_snd`, `ProbabilityTheory.covariance_stationaryIndependentOU2D_cross`, `ProbabilityTheory.stationaryIndependentOU2D_integral_eq`.
- `ProbabilityTheory.discreteOU1DKernel`, `ProbabilityTheory.discreteOU2DKernel`, `ProbabilityTheory.memLp_sub_discreteOU2DKernel`, `ProbabilityTheory.integral_fst_sub_discreteOU2DKernel`, `ProbabilityTheory.integral_snd_sub_discreteOU2DKernel`, `ProbabilityTheory.integral_cent_sq_discreteOU2DKernel`, `ProbabilityTheory.integral_cent_cross_discreteOU2DKernel`, `ProbabilityTheory.integral_cent_pow_four_discreteOU2DKernel`.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Doob 1942](https://doi.org/10.2307/1968873), *The Brownian Movement and Stochastic Equations*


### Feller–Wentzell Sticky Generator Domain and Kink-Subtraction Equivalence

`PaperLib.Probability.Diffusion.Sticky.FellerWentzell` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/Sticky/FellerWentzell.lean) · 21 public theorems · 2 definitions · 746 lines

This module develops the one-dimensional Feller–Wentzell sticky domain $C^L((0, \infty))$ at an interior threshold $\zeta > 0$ for the geometric-volatility operator $L f(x) = \frac{1}{2} \sigma^2 x^2 f''(x)$, its exact $C^2$-plus-kink representation, and classical solutions of the backward sticky pricing PDE:

1. **Sticky Feller–Wentzell domain**: `PaperLib.ProbabilityTheory.InStickyFellerDomainIoi σ ζ ρ f` requires `f` to be continuous on `(0, ∞)`, $C^2$ on `(0, ∞) \ {ζ}`, and to admit finite one-sided first and second derivatives `dL, dR, d2L, d2R` at `ζ` satisfying the sticky flux-curvature law $\frac{1}{2}\sigma^2 \zeta^2 f''(\zeta-) = \frac{1}{2}\sigma^2 \zeta^2 f''(\zeta+) = \frac{1}{2\rho}(f'(\zeta+) - f'(\zeta-))$.
2. **Exact kink-subtraction equivalence**: for `0 < σ`, `0 < ζ`, `0 < ρ`, `InStickyFellerDomainIoi σ ζ ρ f` holds if and only if there exists `φ : ℝ → ℝ` with `ContDiffOn ℝ 2 φ (Ioi 0)` such that `f x = φ x + ρ * σ ^ 2 * ζ ^ 2 * deriv (deriv φ) ζ * max (x - ζ) 0` for all `x > 0` (`PaperLib.ProbabilityTheory.inStickyFellerDomainIoi_iff_exists_contDiffOn`).
3. **Right-derivative evaluation and discontinuity criterion**: `ProbabilityTheory.rightDeriv` evaluates spatial and temporal right derivatives uniformly across the threshold `ζ`, establishing `d2R ≠ 0 ↔ dR ≠ dL` (`PaperLib.ProbabilityTheory.stickyBoundary_d2R_ne_zero_iff`) and the exact local-time drift cancellation identity at `ζ`.
4. **Sticky parabolic pricing solutions and examples**: `PaperLib.ProbabilityTheory.IsStickyPricingClassicalSol` formalizes classical $C^{1, L}([0, T) \times (0, \infty))$ solutions of the backward sticky pricing equation, accompanied by explicit closed-form kinked positive and negative examples (including non-membership of smooth $x^2$ and the call payoff $(x - \zeta)_+$).

**Main declarations**

- `PaperLib.ProbabilityTheory.InStickyFellerDomainIoi`, `PaperLib.ProbabilityTheory.inStickyFellerDomainIoi_iff_exists_contDiffOn`: sticky Feller–Wentzell domain on `(0, ∞)` and exact $C^2$ kink-subtraction characterization.
- `PaperLib.ProbabilityTheory.stickyBoundary_d2R_ne_zero_iff`, `PaperLib.ProbabilityTheory.InStickyFellerDomainIoi.d2R_ne_zero_iff_dR_ne_dL`: equivalence between nonvanishing second derivative at `ζ` and slope discontinuity `dR ≠ dL`.
- `PaperLib.ProbabilityTheory.inStickyFellerDomainIoi_iff_of_contDiffOn`, `PaperLib.ProbabilityTheory.InStickyFellerDomainIoi.add`, `PaperLib.ProbabilityTheory.InStickyFellerDomainIoi.smul`: smooth-membership criterion and vector-space closure.
- `PaperLib.ProbabilityTheory.IsStickyPricingClassicalSol`, `PaperLib.ProbabilityTheory.IsStickyPricingClassicalSol.inStickyFellerDomainIoi`, `PaperLib.ProbabilityTheory.IsStickyPricingClassicalSol.kink_jump_eq_neg_rho_time_rightDeriv`: classical sticky pricing PDE solutions (using `ProbabilityTheory.rightDeriv`), and threshold local-time cancellation.
- `PaperLib.ProbabilityTheory.exists_nontrivial_inStickyFellerDomainIoi_kink`, `PaperLib.ProbabilityTheory.not_inStickyFellerDomainIoi_sq`, `PaperLib.ProbabilityTheory.not_inStickyFellerDomainIoi_callPayoff`, `PaperLib.ProbabilityTheory.exists_nontrivial_isStickyPricingClassicalSol`, `PaperLib.ProbabilityTheory.exists_nontrivial_not_isStickyPricingClassicalSol`: explicit positive and negative examples.

**Literature-linked results**

- *theorem, close match* — Proves exact C2-plus-kink equivalence for the sticky Feller-Wentzell domain, right-derivative flux-curvature identities, and positive and negative pricing PDE witnesses. (21 declarations; Feller 1952; Engelbert & Peskir 2014)

**Sources**: [Itô & McKean 1996](https://doi.org/10.1007/978-3-642-62025-6), *Diffusion Processes and their Sample Paths*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Feller 1952](https://doi.org/10.2307/1969644), *The Parabolic Differential Equations and the Associated Semi-Groups of Transformations*; [Engelbert & Peskir 2014](https://doi.org/10.1080/17442508.2014.899600), *Stochastic differential equations for sticky Brownian motion*


### Semimartingale Local Time, Tanaka's Formula, and Diffeomorphism Scaling

`PaperLib.Probability.Diffusion.Sticky.LocalTime` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/Sticky/LocalTime.lean) · 38 public theorems · 3 definitions · 1,473 lines

This module develops one-dimensional semimartingale local time and Tanaka's formula under standard Lean axioms for continuous Brownian Itô processes (`ProbabilityTheory.IsItoProcess`), together with the `C²` monotone diffeomorphism scaling law for local time, deterministic Skorokhod reflection, and domain-authentic `[Nontrivial]` witnesses on Wiener space.

**Main declarations**

- `PaperLib.ProbabilityTheory.symmSign`, `PaperLib.ProbabilityTheory.symmSign_def`, `PaperLib.ProbabilityTheory.symmSign_zero`, `PaperLib.ProbabilityTheory.mul_symmSign_eq_abs`.
- `PaperLib.ProbabilityTheory.smoothAbs`, `PaperLib.ProbabilityTheory.smoothAbs_def`, `PaperLib.ProbabilityTheory.smoothAbs_apply`, `PaperLib.ProbabilityTheory.contDiff_smoothAbs`, `PaperLib.ProbabilityTheory.deriv_smoothAbs`, `PaperLib.ProbabilityTheory.deriv_deriv_smoothAbs`, `PaperLib.ProbabilityTheory.tendsto_deriv_smoothAbs`.
- `PaperLib.ProbabilityTheory.IsItoProcess.localTime`, `PaperLib.ProbabilityTheory.IsItoProcess.localTime_def`, `PaperLib.ProbabilityTheory.IsItoProcess.localTime_apply`, `PaperLib.ProbabilityTheory.IsItoProcess.abs_sub_eq_add_localTime`, `PaperLib.ProbabilityTheory.IsItoProcess.ae_monotone_localTime`, `PaperLib.ProbabilityTheory.IsItoProcess.ae_localTime_nonneg`, `PaperLib.ProbabilityTheory.IsItoProcess.ae_localTime_eq_of_forall_ne`, `PaperLib.ProbabilityTheory.IsItoProcess.posPart_sub_eq_add_localTime_indist`, `PaperLib.ProbabilityTheory.IsItoProcess.posPart_const_sub_eq_add_localTime_indist`, `PaperLib.ProbabilityTheory.IsItoProcess.call_integral_eq_indicator_Ici_and_Ioi_indist`, `PaperLib.ProbabilityTheory.IsItoProcess.localTime_comp_contDiffOn`, `PaperLib.ProbabilityTheory.IsItoProcess.localTime_log_eq_inv_mul`.
- `PaperLib.ProbabilityTheory.skorokhod_reflection_eq_sSup`.
- `PaperLib.ProbabilityTheory.exists_wiener_localTime_tanaka`, `PaperLib.ProbabilityTheory.exists_wiener_not_indist_abs_without_localTime`.

**Literature-linked results**

- *theorem, close match* — Establishes algebraic and C-infinity mollification properties of symmSign and smoothAbs. (18 declarations; Engelbert & Peskir 2014; Warren 1997)
- *theorem, close match* — Proves Tanaka's formula, nonnegativity, monotonicity, level-set support, C2 diffeomorphism scaling, and Skorokhod reflection for Ito-process local time. (20 declarations; Engelbert & Peskir 2014; Warren 1997)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Engelbert & Peskir 2014](https://doi.org/10.1080/17442508.2014.899600), *Stochastic differential equations for sticky Brownian motion*; [Warren 1997](https://doi.org/10.1007/bfb0119287), *Branching processes, the Ray-Knight theorem, and sticky Brownian motion*


### Log-Normal Transition Tail Monotonicity, Sticky Excursion Kernels, and Convex Stopping

`PaperLib.Probability.Diffusion.Sticky.LogNormalKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/Sticky/LogNormalKernel.lean) · 26 public theorems · 4 definitions · 1,169 lines

Flags: 3 formalization caveats

This module develops three analytic and probabilistic engines for geometric Brownian motion, sticky drifted Brownian excursion kernels, and convex optional stopping on positive continuous martingales:

1. **GBM log-normal transition density and tail time-monotonicity**: `PaperLib.ProbabilityTheory.gbmTransitionDensity` defines the transition density of `TauCeti.Probability.geometricBrownianMotion`, bridges Lebesgue expectations on `(0, ∞)` to `ProbabilityTheory.IsPreBrownianReal` (`PaperLib.ProbabilityTheory.lintegral_geometricBrownianMotion_eq`), and constructs the explicit compact interval `PaperLib.ProbabilityTheory.gbmTailCompact μ σ x T ⊆ (0, ∞)` outside which `t ↦ gbmTransitionDensity μ σ t x y` is monotone nondecreasing on `[0, T]` (`PaperLib.ProbabilityTheory.monotoneOn_gbmTransitionDensity_of_notMem_gbmTailCompact`, `PaperLib.ProbabilityTheory.exists_compact_Ioi_monotoneOn_gbmTransitionDensity`).
2. **Drifted sticky excursion kernel and spatial-tail stickiness antitonicity**: `PaperLib.ProbabilityTheory.stickyExcursionKernel` and `PaperLib.ProbabilityTheory.stickyDriftedDensity` model the transition density of sticky drifted Brownian motion at `0`, recover the exact drifted Gaussian density at `ρ = 0` by improper integration over `(0, ∞)` (`PaperLib.ProbabilityTheory.setIntegral_Ioi_stickyExcursionKernel`), and prove that `ρ ↦ stickyDriftedDensity ν ρ T w` is antitone on `[0, ∞)` whenever `Real.sqrt (3 * T_max + ν ^ 2 * T_max ^ 2) ≤ |w|` and `0 < T ≤ T_max` (`PaperLib.ProbabilityTheory.antitoneOn_stickyDriftedDensity`).
3. **Optional-stopping convex expectation monotonicity on `(0, ∞)`**: for any continuous `(ℱ, Q)`-martingale `Z : ℝ≥0 → Ω → ℝ` taking values in `(0, ∞)`, any `h : ℝ → ℝ` convex on `(0, ∞)`, and any ordered `ℱ`-stopping times `τ₂ ≤ τ₁ ≤ T` on a raw filtration `ℱ`, we prove both the unconditional `ℝ≥0∞` Lebesgue integral monotonicity for nonnegative `h` (`PaperLib.ProbabilityTheory.lintegral_convex_stopped_mono`) and `L¹(Q)` integrability plus Bochner expectation monotonicity `∫ ω, h (Z (τ₂ ω) ω) ∂Q ≤ ∫ ω, h (Z (τ₁ ω) ω) ∂Q` whenever `h (Z T ·)` is `Q`-integrable (`PaperLib.ProbabilityTheory.integrable_and_integral_convex_stopped_mono`).

**Main declarations**

- `PaperLib.ProbabilityTheory.gbmTransitionDensity`, `PaperLib.ProbabilityTheory.gbmTailCompact`, `PaperLib.ProbabilityTheory.lintegral_geometricBrownianMotion_eq`, `PaperLib.ProbabilityTheory.isCompact_gbmTailCompact`, `PaperLib.ProbabilityTheory.gbmTailCompact_subset_Ioi`, `PaperLib.ProbabilityTheory.monotoneOn_gbmTransitionDensity_of_notMem_gbmTailCompact`, `PaperLib.ProbabilityTheory.exists_compact_Ioi_monotoneOn_gbmTransitionDensity`: GBM transition density bridge and explicit tail time-monotonicity.
- `PaperLib.ProbabilityTheory.stickyExcursionKernel`, `PaperLib.ProbabilityTheory.stickyDriftedDensity`, `PaperLib.ProbabilityTheory.setIntegral_Ioi_stickyExcursionKernel`, `PaperLib.ProbabilityTheory.antitoneOn_stickyDriftedDensity`: drifted sticky excursion kernel, Gaussian boundary recovery, and stickiness antitonicity in the spatial tail.
- `PaperLib.ProbabilityTheory.lintegral_convex_stopped_mono`, `PaperLib.ProbabilityTheory.integrable_and_integral_convex_stopped_mono`: optional-stopping convex expectation monotonicity on `(0, ∞)` without filtration usual conditions or pathwise domination.

**Literature-linked results**

- *theorem, close match* — Proves log-normal density identification and exterior time-monotonicity of the geometric Brownian transition density outside gbmTailCompact. (14 declarations; Harrison & Lemoine 1981; Warren 1997)
- *theorem, close match* — Establishes drifted Gaussian limit recovery at zero stickiness, spatial-tail stickiness antitonicity for stickyDriftedDensity, and convex optional-stopping monotonicity. (12 declarations; Engelbert & Peskir 2014; Harrison & Lemoine 1981; Warren 1997)

**Sources**: [Borodin & Salminen 2002](https://doi.org/10.1007/978-3-0348-8163-0), *Handbook of Brownian Motion - Facts and Formulae*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Engelbert & Peskir 2014](https://doi.org/10.1080/17442508.2014.899600), *Stochastic differential equations for sticky Brownian motion*; [Harrison & Lemoine 1981](https://doi.org/10.1017/s0021900200097758), *Sticky Brownian motion as the limit of storage processes*; [Warren 1997](https://doi.org/10.1007/bfb0119287), *Branching processes, the Ray-Knight theorem, and sticky Brownian motion*


### `L¹` Brownian Martingale Representation Theorem

`PaperLib.Probability.Diffusion.Sticky.MartingaleReprL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/Sticky/MartingaleReprL1.lean) · 3 public theorems · 4 definitions · 809 lines

This module extends the finite-horizon Brownian Martingale Representation Theorem from square- integrable random variables (`MemLp ξ 2 P`, proved in `PaperLib.Probability.StochasticCalculus.MartingaleRepresentation`) to arbitrary integrable terminal random variables (`Integrable ξ P`) on raw filtrations satisfying `ℱ T ≤ (Filtration.natural W hmeas).nullAugment P T`, without right-continuity or ambient null-completion assumptions on `ℱ`.

**Main declarations**

- `PaperLib.ProbabilityTheory.exists_locallyBrownianIntegrable_condExp_ae_eq_of_integrable`: `L¹` Brownian martingale representation for conditional expectations `P[ξ | ℱ t]` (`t ≤ T`) and terminal `ξ`.
- `PaperLib.ProbabilityTheory.exists_locallyBrownianIntegrable_martingale_ae_eq`: `L¹` Brownian martingale representation for any `(ℱ, P)`-martingale `M` on `[0, T]`.
- `PaperLib.ProbabilityTheory.exists_wiener_l1_martingale_repr`: `[Nontrivial]` Wiener-space witness representing `|W 1|`.

**Literature-linked results**

- *theorem, close match* — Proves finite-horizon L1 Brownian martingale representation via locally Brownian-integrable integrands without right-continuity or ambient completion assumptions. (3 declarations; Dudley 1977; Engelbert & Peskir 2014)

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Dudley 1977](https://doi.org/10.1214/aop/1176995898), *Wiener Functionals as Ito Integrals*; [Engelbert & Peskir 2014](https://doi.org/10.1080/17442508.2014.899600), *Stochastic differential equations for sticky Brownian motion*


### Volkonskii Sticky Time-Delay Clocks, Occupation Identity, and Atom Decomposition

`PaperLib.Probability.Diffusion.Sticky.VolkonskiiClock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/Sticky/VolkonskiiClock.lean) · 41 public theorems · 5 definitions · 770 lines

Flags: 3 formalization caveats

This module develops the pathwise and measure-theoretic Volkonskii time-delay calculus for one-dimensional diffusions with a sticky threshold:

1. **Pathwise sticky clock and continuous inverse**: given a stickiness parameter `ρ : ℝ≥0` and a path `ℓ : ℝ≥0 → ℝ` representing local time at a threshold, `PaperLib.ProbabilityTheory.stickyClock ρ ℓ` defines the delayed clock $A_\rho(u) = u + \rho \max(\ell(u), 0)$ and `PaperLib.ProbabilityTheory.stickyInvClock ρ ℓ` defines its right-inverse $\gamma_\rho(t) = \sup\{u \ge 0 : A_\rho(u) \le t\}$. When `ℓ 0 = 0`, `Monotone ℓ`, and `Continuous ℓ`, `stickyClock ρ ℓ` and `stickyInvClock ρ ℓ` are mutually inverse homeomorphisms of `ℝ≥0`, `stickyInvClock ρ ℓ` is $1$-Lipschitz and antitone in `ρ`, and positivity of local time is invariant under the delay (`0 < ℓ (stickyInvClock ρ ℓ T) ↔ 0 < ℓ T`).
2. **Filtration measurability and stopping-time property**: for any adapted continuous monotone process `L : ℝ≥0 → Ω → ℝ` starting at `0`, `ω ↦ (stickyInvClock ρ (L · ω) t : WithTop ℝ≥0)` is an `ℱ`-stopping time bounded above by `t` on any raw filtration `ℱ` (requiring neither completeness nor right-continuity).
3. **Pathwise occupation-time decomposition**: if `z : ℝ≥0 → ℝ` spends zero Lebesgue time at `ζ` on `(0, stickyInvClock ρ ℓ t]` and `ℓ` is flat on every closed interval where `z` avoids `ζ`, then the time-delayed path `s ↦ z (stickyInvClock ρ ℓ s)` spends Lebesgue time `stickyInvClock ρ ℓ t` away from `ζ` and Lebesgue time `ρ * ℓ (stickyInvClock ρ ℓ t)` at `ζ` over `(0, t]`.
4. **Volkonskii speed-measure atom decomposition**: decomposing a speed measure `m` on a measurable state set `J` at an atom `ζ ∈ J` with mass `m {ζ} = ENNReal.ofReal ρ` into its atomless-at-`ζ` part `m.restrict ({ζ}ᶜ)` expresses the full Volkonskii additive functional `AX` as `stickyClock ρ (fun v ↦ L ζ (γZ v)) (AZ u)` and factors the inverse clock as `γX t = γZ (stickyInvClock ρ (fun v ↦ L ζ (γZ v)) t)`.

**Main declarations**

- `PaperLib.ProbabilityTheory.stickyClock`, `PaperLib.ProbabilityTheory.stickyInvClock`: pathwise sticky delay clock and its inverse.
- `PaperLib.ProbabilityTheory.stickyClock_stickyInvClock`, `PaperLib.ProbabilityTheory.stickyInvClock_stickyClock`, `PaperLib.ProbabilityTheory.stickyInvClock_le_iff`, `PaperLib.ProbabilityTheory.le_stickyInvClock_iff`: two-sided inverse and Galois correspondence laws.
- `PaperLib.ProbabilityTheory.lipschitzWith_stickyInvClock`, `PaperLib.ProbabilityTheory.continuous_stickyInvClock`, `PaperLib.ProbabilityTheory.stickyInvClock_anti_left`, `PaperLib.ProbabilityTheory.apply_stickyInvClock_pos_iff`: $1$-Lipschitz continuity, antitonicity in stickiness, and local-time positivity equivalence.
- `PaperLib.ProbabilityTheory.isStoppingTime_stickyInvClock`, `PaperLib.ProbabilityTheory.measurable_stickyInvClock_of_adapted`: stopping-time and `ℱ t`-measurability properties on raw filtrations.
- `PaperLib.ProbabilityTheory.setIntegral_Ioc_indicator_compl_stickyInvClock`, `PaperLib.ProbabilityTheory.setIntegral_Ioc_indicator_singleton_stickyInvClock`, `PaperLib.ProbabilityTheory.stickyInvClock_occupation_identities`: pathwise occupation-time identities.
- `PaperLib.ProbabilityTheory.speedClock`, `PaperLib.ProbabilityTheory.volkonskii_atom_clock_eq`, `PaperLib.ProbabilityTheory.volkonskii_atom_invClock_eq`, `PaperLib.ProbabilityTheory.volkonskii_atom_timeChange_eq`, `PaperLib.ProbabilityTheory.exists_continuous_inv_volkonskii_atom`: Volkonskii speed-measure atom decomposition.

**Literature-linked results**

- *theorem, close match* — Proves homeomorphic inversion, 1-Lipschitz continuity, raw-filtration stopping-time measurability, and occupation-time decompositions for stickyClock and stickyInvClock. (36 declarations; Volkonskii 1958; Engelbert & Peskir 2014; Harrison & Lemoine 1981)
- *theorem, close match* — Establishes atom decomposition identities and inverse time-change equivalence for Volkonskii speed-measure clocks. (7 declarations; Volkonskii 1958; Engelbert & Peskir 2014)

**Sources**: [Itô & McKean 1996](https://doi.org/10.1007/978-3-642-62025-6), *Diffusion Processes and their Sample Paths*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Volkonskii 1958](https://doi.org/10.1137/1103025), *Random Substitution of Time in Strong Markov Processes*; [Engelbert & Peskir 2014](https://doi.org/10.1080/17442508.2014.899600), *Stochastic differential equations for sticky Brownian motion*; [Harrison & Lemoine 1981](https://doi.org/10.1017/s0021900200097758), *Sticky Brownian motion as the limit of storage processes*


### Time-Changed Stochastic Integrals and Dominated Optional Sampling

`PaperLib.Probability.Diffusion.TimeChangeIto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TimeChangeIto.lean) · 4 public theorems · 1 definitions · 1,460 lines

This module develops continuous-time dominated optional sampling for almost-surely continuous martingales together with the `L²` time-change identification theorem for Itô integrals against `PaperLib.ProbabilityTheory.timeChangedBrownian` on an arbitrary filtered probability space carrying a continuous filtered pre-Brownian motion:

1. **A.s.-continuous dominated optional sampling (`PaperLib.MeasureTheory.Martingale`)**: `setIntegral_stoppedValue_min_eq_of_le_continuous_ae` for bounded stopping times `σ ≤ τ ≤ T` when sample-path continuity holds `P`-almost surely.
2. **Time-change stochastic integral identification (`PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE`)**: `brownianIntegrable_timeChanged_comp` and `itoIntegral_timeChanged_comp_ae_eq`, identifying the `timeChangedBrownian` Itô integral of any `reflectedSDEFiltration`-Brownian-integrable `H` with the stopped original-time `B`-Itô integral of `H(C_v ω, ω) * (timeChangedVol μ σ (Y_v ω))⁻¹` evaluated at `(timeChangeInv B μ σ S_b S_0 t ω).untopA`. Includes the unit-integrand corollary `itoIntegral_timeChanged_one_ae_eq`.

**Main declarations**

- `PaperLib.MeasureTheory.Martingale.setIntegral_stoppedValue_min_eq_of_le_continuous_ae`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.brownianIntegrable_timeChanged_comp`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.itoIntegral_timeChanged_comp_ae_eq`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE.itoIntegral_timeChanged_one_ae_eq`

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Øksendal 2003](https://doi.org/10.1007/978-3-642-14394-6), *Stochastic Differential Equations*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*


### Time-Changed Reflected Brownian Motion for Piecewise-Continuous Diffusions

`PaperLib.Probability.Diffusion.TimeChangeReflected` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TimeChangeReflected.lean) · 93 public theorems · 13 definitions · 1,341 lines

This module develops continuous-time optional sampling, compactly supported piecewise-continuous Feller scale functions and inverses, and time-changed upper-reflected Brownian motions on an arbitrary filtered probability space carrying a continuous Brownian motion via Lévy's martingale characterization:

1. **Optional sampling (`PaperLib.MeasureTheory.Martingale`)**: `setIntegral_stoppedValue_min_eq_of_le_continuous` for `L²`-bounded continuous martingales.
2. **Piecewise-continuous Feller scale (`PaperLib.ProbabilityTheory`)**: `IsCompactPiecewiseSDE`, `compactScaleDeriv`, `compactScaleFunction`, `compactScaleInv`, and `timeChangedVol`.
3. **Time-changed reflected Brownian motion (`PaperLib.ProbabilityTheory`)**: `skorokhodUpperReflect`, `skorokhodUpperRegulator`, `timeChangeClock`, `timeChangeInv`, `reflectedSDEFiltration`, `timeChangedBrownian`, `isFilteredPreBrownianReal_timeChanged`, and the glued Wiener space instantiation `gluedWienerFiltration` / `isFilteredPreBrownianReal_timeChanged_glued`.

**Main declarations**

- `PaperLib.MeasureTheory.Martingale.setIntegral_stoppedValue_min_eq_of_le_continuous`
- `PaperLib.ProbabilityTheory.IsCompactPiecewiseSDE`, `PaperLib.ProbabilityTheory.compactScaleDeriv`, `PaperLib.ProbabilityTheory.compactScaleFunction`, `PaperLib.ProbabilityTheory.compactScaleInv`, `PaperLib.ProbabilityTheory.timeChangedVol`
- `PaperLib.ProbabilityTheory.skorokhodUpperReflect`, `PaperLib.ProbabilityTheory.skorokhodUpperRegulator`, `PaperLib.ProbabilityTheory.timeChangeClock`, `PaperLib.ProbabilityTheory.timeChangeInv`, `PaperLib.ProbabilityTheory.reflectedSDEFiltration`, `PaperLib.ProbabilityTheory.timeChangedBrownian`, `PaperLib.ProbabilityTheory.isFilteredPreBrownianReal_timeChanged`, `PaperLib.ProbabilityTheory.gluedWienerFiltration`, `PaperLib.ProbabilityTheory.isFilteredPreBrownianReal_gluedWienerFiltration`, `PaperLib.ProbabilityTheory.isFilteredPreBrownianReal_timeChanged_glued`

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Feller 1954](https://doi.org/10.1090/s0002-9947-1954-0063607-6), *Diffusion Processes in One Dimension*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*


### Time Reversal of Multidimensional Additive-Noise Diffusions and Girsanov Entropy Bounds

`PaperLib.Probability.Diffusion.TimeReversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TimeReversal.lean) · 22 public theorems · 11 definitions · 1,225 lines

Flags: **1 megatheorem** (stated, not proved) · 2 results depend on megatheorems

This module formalizes multidimensional additive-noise forward and reverse Itô stochastic differential equations on $[0, T]$, topological support invariance under mutual absolute continuity, the Haussmann–Pardoux / Cattiaux–Conforti–Gentil–Léonard time-reversal and Girsanov relative-entropy stability pillar, topological support and exact-score corollaries, and unconditional base-case, Gaussian heat-kernel, and hypothesis-sharpness theorems:

1. **Topological support under mutual absolute continuity and discrete mixtures** (`MeasureTheory.Measure.support_eq_of_absolutelyContinuous`, `MeasureTheory.Measure.support_finset_sum_time_reversal`, `MeasureTheory.Measure.support_finset_sum_smul_dirac`): equality of `Measure.support` under mutual absolute continuity, finite-sum union law, and exact evaluation `{x k : k ∈ s}` for finite positive Dirac mixtures on $T_1$ spaces.
2. **Spatial logarithmic density score, Girsanov penalty, additive-noise SDEs, and regularity** (`ProbabilityTheory.logDensityScore`, `ProbabilityTheory.girsanovScorePenalty`, `ProbabilityTheory.IsForwardAdditiveSDE`, `ProbabilityTheory.IsReverseAdditiveSDE`, `ProbabilityTheory.IsHaussmannPardouxRegular`): Euclidean score $\nabla_x \log p(t, x)$, path-space Girsanov relative-entropy penalty $\frac{1}{2}\delta^2 \int_0^T b(t)^2\,\mathrm{d}t$, pathwise-continuous filtered Brownian realizations of the forward SDE $\mathrm{d}X_t = a(X_t, t)\,\mathrm{d}t + b(t)\,\mathrm{d}B_t$ on $[0, T]$ and reverse SDE on $[0, T - \varepsilon]$ ($\varepsilon \in (0, T)$) with continuous sample paths up to $\tau = T$, and parabolic positive-density / local-Lipschitz score regularity.
3. **Time-reversal and Girsanov relative-entropy megatheorem and corollaries** (`ProbabilityTheory.haussmann_pardoux_reverse_diffusion`, `ProbabilityTheory.support_reverse_eq_support_initial`, `ProbabilityTheory.exact_score_reverse_diffusion`): existence of a reverse SDE realization on $[0, T]$ with mutual absolute continuity at terminal time $\tau = T$, forward and reverse Kullback–Leibler divergence bounds with Girsanov score-mismatch penalty `girsanovScorePenalty b T δ`, topological support preservation, and exact terminal marginal recovery when $\delta = 0$ and $\nu_0 = (X_T)_* P_{\mathrm{F}}$.
4. **Unconditional zero-dimensional base case, Brownian heat-kernel witness, and sharpness** (`ProbabilityTheory.exists_reverseAdditiveSDE_fin_zero`, `ProbabilityTheory.exists_wiener_forwardSDE_and_haussmannPardouxRegular`, `ProbabilityTheory.not_absolutelyContinuous_reverse_of_zero_diffusion`, `ProbabilityTheory.not_support_eq_of_not_absolutelyContinuous_init`): proved under standard Lean axioms without invoking the time-reversal pillar.

**Megatheorems (literature results taken as axioms)**

- `haussmann_pardoux_reverse_diffusion` — Haussmann–Pardoux Diffusion Time Reversal and Girsanov Relative-Entropy Stability [Haussmann & Pardoux 1986; Anderson 1982]

**Main declarations**

- `MeasureTheory.Measure.support_eq_of_absolutelyContinuous`, `MeasureTheory.Measure.support_finset_sum_time_reversal`, `MeasureTheory.Measure.support_finset_sum_smul_dirac`
- `ProbabilityTheory.logDensityScore`, `ProbabilityTheory.logDensityScore_eq_inv_smul_gradient`, `ProbabilityTheory.girsanovScorePenalty`
- `ProbabilityTheory.IsForwardAdditiveSDE`, `ProbabilityTheory.IsReverseAdditiveSDE`, `ProbabilityTheory.IsHaussmannPardouxRegular`
- `ProbabilityTheory.haussmann_pardoux_reverse_diffusion`, `ProbabilityTheory.support_reverse_eq_support_initial`, `ProbabilityTheory.exact_score_reverse_diffusion`
- `ProbabilityTheory.exists_reverseAdditiveSDE_fin_zero`, `ProbabilityTheory.exists_wiener_forwardSDE_and_haussmannPardouxRegular`, `ProbabilityTheory.not_absolutelyContinuous_reverse_of_zero_diffusion`, `ProbabilityTheory.not_support_eq_of_not_absolutelyContinuous_init`
- *:
- `\label{sec:diff-time-reversal}`: module overview.
- `\label{prop:diff-tr-measure-support}`: `support_eq_of_absolutelyContinuous`, `support_finset_sum_time_reversal`, `support_finset_sum_smul_dirac`.
- `\label{def:diff-tr-sde-and-regularity}`: `logDensityScore`, `logDensityScore_eq_inv_smul_gradient`, `girsanovScorePenalty`, `IsForwardAdditiveSDE`, `IsReverseAdditiveSDE`, `IsHaussmannPardouxRegular`.
- `\label{thm:diff-tr-haussmann-pardoux}`: `haussmann_pardoux_reverse_diffusion` (U. G. Haussmann and E. Pardoux, *Annals of Probability* 14(4):1188–1205, 1986; P. Cattiaux, G. Conforti, I. Gentil, and C. Léonard, *Annals of Probability* 51(5):1860–1916, 2023; R. S. Liptser and A. N. Shiryaev, *Statistics of Random Processes I*, 2nd ed., Springer, 2001, Ch. 7; D. W. Stroock and S. R. S. Varadhan, *Multidimensional Diffusion Processes*, Springer, 2006, Chs. 6–7).
- `\label{cor:diff-tr-support}`: `support_reverse_eq_support_initial` (J. Pidstrigach, *Advances in Neural Information Processing Systems* 35:18812–18825, 2022), `exact_score_reverse_diffusion`.
- `\label{prop:diff-tr-sharpness}`: `exists_reverseAdditiveSDE_fin_zero`, `exists_wiener_forwardSDE_and_haussmannPardouxRegular`, `not_absolutelyContinuous_reverse_of_zero_diffusion`, `not_support_eq_of_not_absolutelyContinuous_init`.

**Sources**: [Liptser & Shiryayev 1977](https://doi.org/10.1007/978-1-4757-1665-8), *Statistics of Random Processes I*; [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Haussmann & Pardoux 1986](https://doi.org/10.1214/aop/1176992362), *Time Reversal of Diffusions*; [Anderson 1982](https://doi.org/10.1016/0304-4149(82)90051-5), *Reverse-time diffusion equation models*


### Control-Diffusion Realizations, Transition-Density Action Bounds, and Maurey Variance

`PaperLib.Probability.Diffusion.TransitionAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TransitionAction.lean) · 58 public theorems · 4 definitions · 1,245 lines

Develops the theory (under standard Lean axioms) surrounding Sheu-type two-sided control-affine action bounds for transition densities of uniformly elliptic Euclidean diffusions:

- **Diffusion covariance and uniform ellipticity**: `ProbabilityTheory.diffCovMat`, `ProbabilityTheory.IsUniformlyEllipticDiffCoeff`, Rayleigh equivalence (`ProbabilityTheory.isUniformlyEllipticDiffCoeff_iff_rayleigh`), positive definiteness, and two-sided determinant bounds `lam0 ^ d ≤ (diffCovMat g y).det ≤ lam1 ^ d`.
- **Controlled diffusion realizations and Sheu bounds**: `ProbabilityTheory.IsControlDiffusionRealization` and `ProbabilityTheory.HasSheuTransitionActionBounds` with projection APIs and elliptic prefactor bounds (`ProbabilityTheory.HasSheuTransitionActionBounds.le_upper_of_elliptic`).
- **Gaussian second-moment integral and Sheu-to-Maurey variance bounds**: `ProbabilityTheory.integrable_exp_neg_div`, `ProbabilityTheory.integrable_norm_sq_mul_exp_neg`, `ProbabilityTheory.integral_norm_sq_mul_exp_neg`, `ProbabilityTheory.integrable_density_of_sheuUpper`, `ProbabilityTheory.integrable_density_of_sheuUpperBound`, `ProbabilityTheory.integral_inner_eq_integral_density`, `ProbabilityTheory.memLp_inner_realization_of_sheuUpper`, `ProbabilityTheory.memLp_inner_realization_of_sheuUpperBound`, `ProbabilityTheory.maureyVariance_le_of_sheuUpper`, `ProbabilityTheory.maureyVariance_le_of_hasSheuBounds`, and `ProbabilityTheory.maureyVariance_le_of_hasSheuBounds_exp`.
- **Base-case witness and sharpness counterexamples**: `ProbabilityTheory.exists_brownian_controlDiffusionRealization_sheu`, `ProbabilityTheory.not_isUniformlyEllipticDiffCoeff_zero`, `ProbabilityTheory.not_isControlDiffusionRealization_nonpos`, and `ProbabilityTheory.not_hasSheuTransitionActionBounds_zero_density`.

**Public declarations** (extracted from source; the module docstring lists none)

`diffCovMat`, `diffCovMat_def`, `diffCovMat_apply`, `posSemidef_diffCovMat`, `isHermitian_diffCovMat`, `inner_toEuclideanCLM_diffCovMat`, `IsUniformlyEllipticDiffCoeff`, `isUniformlyEllipticDiffCoeff_def`, `isUniformlyEllipticDiffCoeff_iff`, `isUniformlyEllipticDiffCoeff_iff_rayleigh`, `lam0_pos`, `lam0_le_lam1`, `lam1_pos`, `eigenvalues₀_last_ge`, `eigenvalues₀_zero_le`, `rayleigh_lower`, `rayleigh_upper`, `posDef_diffCovMat`, `det_diffCovMat_pos`, `pow_card_le_det_diffCovMat`, `det_diffCovMat_le_pow_card`, `IsControlDiffusionRealization`, `isControlDiffusionRealization_def`, `isControlDiffusionRealization_iff`, `isFilteredIndepPreBrownian`, `isProbabilityMeasure`, `horizon_pos`, `ae_continuous_driver`, `adapted`, `ae_continuous_state`, `locallyBrownianIntegrable`, `ae_intervalIntegrable_drift`, `ae_sde_integral_eq`, `density_nonneg`, `density_continuous`, `joint_measurable`, `map_eq_withDensity`, `HasSheuTransitionActionBounds`, `hasSheuTransitionActionBounds_def`, `hasSheuTransitionActionBounds_iff` …

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Freidlin & Wentzell 2012](https://doi.org/10.1007/978-3-642-25847-3), *Random Perturbations of Dynamical Systems*; [Sheu 1991](https://doi.org/10.1214/aop/1176990440), *Some Estimates of the Transition Density of a Nondegenerate Diffusion Markov Process*; [Bakry & Émery 1985](https://doi.org/10.1007/bfb0075847), *Diffusions hypercontractives*


### Tubular Metric Projection and Saisho Dyadic Step-Projection on $C^{2,\alpha}$ Domains

`PaperLib.Probability.Diffusion.TubularProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TubularProjection.lean) · 44 public theorems · 6 definitions · 1,448 lines

Uniform tubular metric projection, radial increment clamping, Saisho's oscillation estimate, and Arzelà–Ascoli precompactness on domains satisfying `HasCkHolderDefiningBoundary 2 α r₀ M Ω`.

**Main definitions**

- `PaperLib.ProbabilityTheory.tubularProjection`, `PaperLib.ProbabilityTheory.clampIncrement`.
- `PaperLib.ProbabilityTheory.skorokhodStepState`, `PaperLib.ProbabilityTheory.skorokhodStepPush`, `PaperLib.ProbabilityTheory.skorokhodStepLocalTime`, `PaperLib.ProbabilityTheory.skorokhodDyadicInterp`.

**Main results**

- `PaperLib.ProbabilityTheory.inner_inwardUnitNormal_ge_neg_mul_norm_sq`, `PaperLib.ProbabilityTheory.lipschitzOnWith_inwardUnitNormal`, `PaperLib.ProbabilityTheory.tubularProjection_normal_eq`, `PaperLib.ProbabilityTheory.norm_tubularProjection_sub_le`.
- `PaperLib.ProbabilityTheory.skorokhodStep_oscillation_le`, `PaperLib.ProbabilityTheory.skorokhodDyadicInterp_oscillation_le`, `PaperLib.ProbabilityTheory.exists_subseq_tendsto_skorokhodDyadicInterp`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Tubular Metric Projection and Saisho Dyadic Step-Projection on $C^{2,\alpha}$ Domains. (44 declarations; Lions & Sznitman 1984; Saisho 1987)

**Sources**: [Stroock & Varadhan 1997](https://doi.org/10.1007/3-540-28999-2), *Multidimensional Diffusion Processes*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*; [Saisho 1987](https://doi.org/10.1007/bf00699100), *Stochastic differential equations for multi-dimensional domain with reflecting boundary*


### Càglàd Initial-Jump Control and Unconstrained `C¹` Uniqueness for Two-Barrier Reflected SDEs

`PaperLib.Probability.Diffusion.TwoBarrierControl` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TwoBarrierControl.lean) · 18 public theorems · 5 definitions · 726 lines

Representation of continuous two-barrier reflected Brownian SDE solutions on $[\alpha, \beta]$ ($\alpha < \beta$) via an initial-jump càglàd finite-variation control $\xi(0) = 0$, $\xi(t) = \ell^+_t - \ell^-_t$ ($t > 0$) under filtration null-completeness, continuous-variation boundary-support Stieltjes identities, and unconstrained `C¹` pathwise uniqueness via exit-time localization, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.cagladTwoBarrierControl`, `ProbabilityTheory.cagladTwoBarrierDriver`, `ProbabilityTheory.cagladTwoBarrierState`: null-set-regularized càglàd control, continuous Itô driver, and constrained state process.
- `ProbabilityTheory.isCagladBVZero_cagladTwoBarrierControl`, `ProbabilityTheory.cagladTwoBarrierControl_stronglyAdapted`, `ProbabilityTheory.cagladJumpPos_cagladTwoBarrierControl_zero`, `ProbabilityTheory.cagladJumpNeg_cagladTwoBarrierControl_zero`, `ProbabilityTheory.cagladJump_cagladTwoBarrierControl_of_pos`: finite-variation, adaptedness, and initial-jump structure.
- `ProbabilityTheory.ae_setIntegral_cagladContPos_cagladTwoBarrierControl`, `ProbabilityTheory.ae_setIntegral_cagladContNeg_cagladTwoBarrierControl`: continuous-variation boundary-support Stieltjes integral identities on $[\alpha, \beta]$.
- `ProbabilityTheory.isItoProcess_cagladTwoBarrierDriver`, `ProbabilityTheory.indist_of_unconstrained_cagladReflectedSDE`: unconstrained `C¹` Itô representation and pathwise uniqueness.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*


### Two-Barrier Reflected Brownian SDEs: Existence and Pathwise Uniqueness

`PaperLib.Probability.Diffusion.TwoBarrierExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TwoBarrierExistence.lean) · 9 public theorems · 9 definitions · 1,232 lines

`L²` Grönwall pathwise uniqueness criterion (`indist_zero_of_ito_diff_sSup`), Picard strong existence and uniqueness for Lipschitz and `C¹` coefficients on a nondegenerate compact interval $[\alpha, \beta]$ ($\alpha < \beta$), and Wiener-space non-vacuity and barrier-sharpness witnesses, proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.indist_zero_of_ito_diff_sSup`: `L²` Grönwall pathwise uniqueness criterion for continuous Itô difference processes controlled by the running supremum.
- `ProbabilityTheory.indist_of_isTwoBarrierReflectedSDESolution`, `ProbabilityTheory.exists_isTwoBarrierReflectedSDESolution`, `ProbabilityTheory.existsUnique_twoBarrierReflectedSDESolution`, `ProbabilityTheory.existsUnique_twoBarrierReflectedSDESolution_of_contDiffOn`, `ProbabilityTheory.existsUnique_twoBarrierReflectedSDESolution_of_contDiff`: `L²` pathwise uniqueness and Picard existence for Lipschitz and `C¹` coefficients on $[\alpha, \beta]$.
- `ProbabilityTheory.exists_isTwoBarrierReflectedSDESolution_brownian`, `ProbabilityTheory.exists_isTwoBarrierReflectedSDESolution_initialJump`, `ProbabilityTheory.not_isTwoBarrierReflectedSDESolution_of_le`: non-vacuity and sharpness witnesses.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*


### Two-Barrier Reflected Brownian SDEs: Definition and Stieltjes Identities

`PaperLib.Probability.Diffusion.TwoBarrierSDE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/TwoBarrierSDE.lean) · 30 public theorems · 1 definitions · 455 lines

Solution predicate, fixed-point characterization against the two-barrier Skorokhod reflection operators `RoughPath.twoBarrierReflect`, `twoBarrierRegPos`, and `twoBarrierRegNeg`, coefficient clamping invariance on $[\alpha, \beta]$, and Stieltjes boundary-support integration identities for one-dimensional two-barrier reflected Brownian SDEs on a nondegenerate compact interval $[\alpha, \beta]$ ($\alpha < \beta$), proved under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.IsTwoBarrierReflectedSDESolution`, `ProbabilityTheory.isTwoBarrierReflectedSDESolution_iff`, `ProbabilityTheory.isTwoBarrierReflectedSDESolution_def`: solution predicate and API.
- `ProbabilityTheory.isTwoBarrierReflectedSDESolution_iff_eq_twoBarrierReflect`, `ProbabilityTheory.isTwoBarrierReflectedSDESolution_clamp`: fixed-point characterization via `RoughPath.twoBarrierReflect` and clamping invariance on $[\alpha, \beta]$.
- `ProbabilityTheory.ae_setIntegral_comp_isTwoBarrierReflectedSDESolution_pos`, `ProbabilityTheory.ae_setIntegral_comp_isTwoBarrierReflectedSDESolution_neg`, `ProbabilityTheory.ae_setIntegral_indicator_singleton_isTwoBarrierReflectedSDESolution_pos`, `ProbabilityTheory.ae_setIntegral_indicator_singleton_isTwoBarrierReflectedSDESolution_neg`: almost-sure boundary-support Stieltjes integration identities on $(0, T]$.

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Kruk, Lehoczky, Ramanan & Shreve 2007](https://doi.org/10.1214/009117906000000890), *An explicit formula for the Skorokhod map on [0, a]*; [Lions & Sznitman 1984](https://doi.org/10.1002/cpa.3160370408), *Stochastic differential equations with reflecting boundary conditions*


### Wasserstein Convergence of the Unadjusted Langevin Algorithm

`PaperLib.Probability.Diffusion.UnadjustedLangevin.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/UnadjustedLangevin/Convergence.lean) · 7 public theorems · 0 definitions · 1,465 lines

This module establishes the one-step $L^2$-Wasserstein contraction theory of Dalalyan and Karagulyan (2019) for the Unadjusted Langevin Algorithm (ULA) and its deterministic and stochastic gradient perturbations on `EuclideanSpace ℝ (Fin d)` when the potential `U` is differentiable, `μ`-strongly convex (`0 < μ`), and has `L`-Lipschitz gradient (`(μ : ℝ) ≤ L`):

1. **Deterministic gradient-step contraction (`PaperLib.ProbabilityTheory.norm_sub_smul_gradient_sub_le`)**: applies Baillon–Haddad cocoercivity to `z ↦ U z - (μ / 2) * ‖z‖ ^ 2` to prove `‖(x - y) - h • (gradient U x - gradient U y)‖ ≤ max (1 - μ * h) ((L : ℝ) * h - 1) * ‖x - y‖`.
2. **Stationary Langevin short-time discretization bounds**: for `Y₀ ~ gibbsMeasure volume 1 U` independent of a standard `d`-dimensional Brownian motion `W`, bounds path displacement by `s * √((L : ℝ) * d) + √(2 * d * s)` and drift discretization error by `(7 * √2 / 6) * (L : ℝ) * (h ^ 3 * d) ^ (1 / 2 : ℝ)` and `1.65 * (L : ℝ) * (h ^ 3 * d) ^ (1 / 2 : ℝ)` for `0 ≤ h ≤ 2 / (L : ℝ)`.
3. **Dalalyan–Karagulyan Proposition 2 (`PaperLib.ProbabilityTheory.wassersteinEDist_sq_perturbedUla_le`, `PaperLib.ProbabilityTheory.wassersteinEDist_perturbedUla_le`, `PaperLib.ProbabilityTheory.wassersteinEDist_ula_le`)**: proves the squared and unsquared one-step $W_2$ contraction bounds for perturbed and exact ULA.

**Main results**

- `PaperLib.ProbabilityTheory.norm_sub_smul_gradient_sub_le`.
- `PaperLib.ProbabilityTheory.rpow_integral_norm_langevinFlow_sub_le`, `PaperLib.ProbabilityTheory.rpow_integral_norm_integral_gradient_langevinFlow_sub_le_sharp`, `PaperLib.ProbabilityTheory.rpow_integral_norm_integral_gradient_langevinFlow_sub_le`.
- `PaperLib.ProbabilityTheory.wassersteinEDist_sq_perturbedUla_le`, `PaperLib.ProbabilityTheory.wassersteinEDist_perturbedUla_le`, `PaperLib.ProbabilityTheory.wassersteinEDist_ula_le`.

**Literature-linked results**

- *theorem, close match* — Nonasymptotic Wasserstein-2 contraction and discretization error bounds for the unadjusted and perturbed Langevin algorithms under strong convexity and gradient Lipschitzness. (7 declarations; Dalalyan 2016; Durmus & Moulines 2019; Dalalyan & Karagulyan 2019)

**Sources**: [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Dalalyan 2016](https://doi.org/10.1111/rssb.12183), *Theoretical Guarantees for Approximate Sampling from Smooth and Log-Concave Densities*; [Durmus & Moulines 2019](https://doi.org/10.3150/18-bej1073), *High-dimensional Bayesian inference via the unadjusted Langevin algorithm*; [Dalalyan & Karagulyan 2019](https://doi.org/10.1016/j.spa.2019.02.016), *User-friendly guarantees for the Langevin Monte Carlo with inaccurate gradient*


### Concrete Gaussian Witness and Step-Size Boundary Sharpness for ULA

`PaperLib.Probability.Diffusion.UnadjustedLangevin.GaussianWitness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/UnadjustedLangevin/GaussianWitness.lean) · 2 public theorems · 1 definitions · 738 lines

This module provides the concrete quadratic-potential witness and step-size boundary sharpness results accompanying Dalalyan and Karagulyan (2019) Proposition 2 on `EuclideanSpace ℝ (Fin d)`:

1. `PaperLib.ProbabilityTheory.gibbsMeasure_half_norm_sq_eq_stdGaussian`: identifies the stationary Gibbs measure `MeasureTheory.gibbsMeasure volume 1 (fun x ↦ (1 / 2 : ℝ) * ‖x‖ ^ 2)` with `stdGaussian (EuclideanSpace ℝ (Fin d))` via characteristic functions.
2. An unnamed `example` instantiating the one-step $L^2$-Wasserstein bound at step size `h = 1` on a unit-mean shifted Gaussian initialization.
3. `PaperLib.ProbabilityTheory.not_contraction_ula_at_boundary`: proves that at the boundary step size `h = 2 / (L : ℝ) = 2`, the one-step ULA map strictly increases the $L^2$-Wasserstein distance to the stationary Gaussian law, refuting any contraction `W₂(Law(X_next), π) ≤ c * W₂(Law(X), π)` with `c ≤ 1`.

**Main results**

- `PaperLib.ProbabilityTheory.gibbsMeasure_half_norm_sq_eq_stdGaussian`.
- `PaperLib.ProbabilityTheory.not_contraction_ula_at_boundary`.

**Literature-linked results**

- *theorem, close match* — Explicit isotropic Gaussian Stationary-law calculation and step-size stability boundary witness for the unadjusted Langevin recursion. (2 declarations; Dalalyan 2016; Durmus & Moulines 2017)

**Sources**: [Robert 1994](https://doi.org/10.1007/978-1-4757-4314-2), *The Bayesian Choice*; [Villani 2003](https://doi.org/10.1090/gsm/058), *Topics in Optimal Transportation*; [Dalalyan 2016](https://doi.org/10.1111/rssb.12183), *Theoretical Guarantees for Approximate Sampling from Smooth and Log-Concave Densities*; [Durmus & Moulines 2017](https://doi.org/10.1214/16-aap1238), *Nonasymptotic convergence analysis for the unadjusted Langevin algorithm*


### Boltzmann–Gibbs Measures, Moments, Mollification, and Fisher Information

`PaperLib.Probability.Diffusion.UnadjustedLangevin.Gibbs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/UnadjustedLangevin/Gibbs.lean) · 26 public theorems · 2 definitions · 1,230 lines

Flags: 1 formalization caveat

This module provides the foundational measure-theoretic and analytic infrastructure for strongly log-concave Boltzmann–Gibbs measures `MeasureTheory.gibbsMeasure (volume : Measure (Euc(d))) 1 U` on `EuclideanSpace ℝ (Fin d)`:

1. **Gibbs measure normalization and polynomial moments**: proves probability normalization (`PaperLib.ProbabilityTheory.isProbabilityMeasure_gibbsMeasure`), polynomial-exponential integrability (`PaperLib.ProbabilityTheory.integrable_norm_pow_mul_exp_neg`), and finiteness of all Wasserstein moments (`PaperLib.ProbabilityTheory.hasFiniteMoment_gibbsMeasure`) when `U` is `μ`-strongly convex on `univ` (`0 < μ`).
2. **Coordinate integration by parts and smooth Fisher information**: establishes coordinatewise integration by parts on `EuclideanSpace ℝ (Fin d)` (`PaperLib.ProbabilityTheory.integral_mul_lineDeriv_eq_neg`) and the smooth Fisher information identity and upper bound `∫ x, ‖gradient U x‖ ^ 2 ∂(gibbsMeasure volume 1 U) ≤ L * d`.
3. **Smooth bump mollification and general Fisher information**: constructs smooth bump mollifications `PaperLib.ProbabilityTheory.mollifyPotential` preserving `μ`-strong convexity and `L`-Lipschitz gradient with uniform exponential-quadratic tail control, and lifts the stationary Fisher information bound `∫ x, ‖gradient U x‖ ^ 2 ∂(gibbsMeasure volume 1 U) ≤ L * d` to arbitrary differentiable `μ`-strongly convex potentials with `L`-Lipschitz gradient.

**Main definitions**

- `PaperLib.ProbabilityTheory.mollifyBump`, `PaperLib.ProbabilityTheory.mollifyPotential`.

**Main results**

- `PaperLib.ProbabilityTheory.isProbabilityMeasure_gibbsMeasure`, `PaperLib.ProbabilityTheory.integrable_norm_rpow_mul_exp_neg`, `PaperLib.ProbabilityTheory.integrable_norm_pow_mul_exp_neg`, `PaperLib.ProbabilityTheory.integrable_norm_pow_gibbsMeasure`, `PaperLib.ProbabilityTheory.hasFiniteMoment_gibbsMeasure`.
- `PaperLib.ProbabilityTheory.norm_single_fin`, `PaperLib.ProbabilityTheory.gradient_apply_eq_fderiv_single`, `PaperLib.ProbabilityTheory.integral_mul_lineDeriv_eq_neg`, `PaperLib.ProbabilityTheory.integral_norm_gradient_sq_gibbsMeasure_eq_sum_fderiv`, `PaperLib.ProbabilityTheory.integral_norm_gradient_sq_gibbsMeasure_le`.
- `PaperLib.ProbabilityTheory.mollifyBump_rIn`, `PaperLib.ProbabilityTheory.mollifyBump_rOut`, `PaperLib.ProbabilityTheory.mollifyPotential_def`, `PaperLib.ProbabilityTheory.mollifyPotential_zero`.

**Literature-linked results**

- *theorem, close match* — Smooth bump-mollified potentials, exponential tail integrability, finite polynomial moments, and Stein-type integration by parts for strongly convex Gibbs measures. (26 declarations; Dalalyan 2016; Durmus & Moulines 2017)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Robert 1994](https://doi.org/10.1007/978-1-4757-4314-2), *The Bayesian Choice*; [Dalalyan 2016](https://doi.org/10.1111/rssb.12183), *Theoretical Guarantees for Approximate Sampling from Smooth and Log-Concave Densities*; [Durmus & Moulines 2017](https://doi.org/10.1214/16-aap1238), *Nonasymptotic convergence analysis for the unadjusted Langevin algorithm*


### Gibbs Measure Invariance for Overdamped Langevin Diffusions

`PaperLib.Probability.Diffusion.UnadjustedLangevin.Invariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/UnadjustedLangevin/Invariance.lean) · 3 public theorems · 0 definitions · 1,431 lines

This module proves that the Boltzmann–Gibbs probability measure `MeasureTheory.gibbsMeasure (volume : Measure (Euc(d))) 1 U` is an invariant distribution for the pathwise overdamped Langevin stochastic differential equation `dY_t = -∇U(Y_t) dt + √2 dW_t` on `EuclideanSpace ℝ (Fin d)` whenever `U` is differentiable, `μ`-strongly convex on `univ` (`0 < μ`), and has `L`-Lipschitz gradient:

1. **Generator stationarity and Fubini independence**: shows via coordinate integration by parts that `∫ x, L_U φ(x) ∂(gibbsMeasure volume 1 U) = 0` for all `C²` test functions `φ` with bounded first and second derivatives, and establishes Fubini independence for `pathwiseFlow` at random initial states independent of the driving Brownian motion `W`.
2. **Smooth Gibbs invariance**: differentiates `s ↦ ∫ x, E[φ₀(Φ_s(x))] ∂(gibbsMeasure volume 1 U)` under the integral sign via the classical Kolmogorov backward PDE (`hasDerivAt_integral_pathwiseFlow`) and uses characteristic functions (`Measure.ext_of_charFun`) to establish Gibbs invariance for smooth potentials with bounded third derivatives.
3. **General Gibbs invariance via mollification**: lifts invariance to arbitrary differentiable `μ`-strongly convex potentials with `L`-Lipschitz gradient (`PaperLib.ProbabilityTheory.hasLaw_langevinFlow_diffSqrt_gibbsMeasure` and `PaperLib.ProbabilityTheory.hasLaw_langevinFlow_gibbsMeasure`) via smooth bump mollification.

**Main results**

- `PaperLib.ProbabilityTheory.hasLaw_langevinFlow_diffSqrt_gibbsMeasure_of_contDiff`, `PaperLib.ProbabilityTheory.hasLaw_langevinFlow_diffSqrt_gibbsMeasure`, `PaperLib.ProbabilityTheory.hasLaw_langevinFlow_gibbsMeasure`.

**Literature-linked results**

- *theorem, close match* — Invariance of the Gibbs measure exp(-U) under the continuous-time overdamped Langevin flow via smooth potential approximation. (3 declarations; Durmus & Moulines 2017; Dalalyan & Karagulyan 2019)

**Sources**: [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Ikeda & Watanabe 1981](https://doi.org/10.1016/s0924-6509(08)x7014-x), *Stochastic Differential Equations and Diffusion Processes*; [Durmus & Moulines 2017](https://doi.org/10.1214/16-aap1238), *Nonasymptotic convergence analysis for the unadjusted Langevin algorithm*; [Dalalyan & Karagulyan 2019](https://doi.org/10.1016/j.spa.2019.02.016), *User-friendly guarantees for the Langevin Monte Carlo with inaccurate gradient*


### Underdamped Langevin Dynamics: Phase-Space Gibbs Factorization and Generator Stationarity

`PaperLib.Probability.Diffusion.UnderdampedLangevin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/UnderdampedLangevin.lean) · 40 public theorems · 8 definitions · 986 lines

Reusable theory of underdamped (kinetic) Langevin dynamics on Euclidean phase space `EuclideanSpace ℝ ι × EuclideanSpace ℝ ι`, covering kinetic Boltzmann–Gibbs product factorization and position marginalization, harmonic/flat-potential normalizability witnesses, and the infinitesimal kinetic Langevin generator with its conservative Liouville + velocity OU decomposition and formal Boltzmann–Gibbs stationarity.

**Main declarations**

- `ProbabilityTheory.positionGibbsDensity`, `ProbabilityTheory.underdampedGibbsDensity`, `ProbabilityTheory.positionGibbsMeasure`, `ProbabilityTheory.underdampedGibbsMeasure`, `ProbabilityTheory.underdampedGibbsDensity_eq_mul`, `ProbabilityTheory.integral_positionGibbsDensity_pos`, `ProbabilityTheory.integral_underdampedGibbsDensity_pos`, `ProbabilityTheory.isProbabilityMeasure_positionGibbsMeasure`, `ProbabilityTheory.integrable_underdampedGibbsDensity`, `ProbabilityTheory.isProbabilityMeasure_underdampedGibbsMeasure`, `ProbabilityTheory.underdampedGibbsMeasure_eq_prod`, `ProbabilityTheory.fst_underdampedGibbsMeasure`, `ProbabilityTheory.snd_underdampedGibbsMeasure`, `ProbabilityTheory.integrable_fst_underdampedGibbsMeasure_iff`, `ProbabilityTheory.integral_fst_underdampedGibbsMeasure`, `ProbabilityTheory.integrable_positionGibbsDensity_hmcHarmonicPotential`, `ProbabilityTheory.positionGibbsMeasure_hmcHarmonicPotential`, `ProbabilityTheory.underdampedGibbsMeasure_hmcHarmonicPotential`, `ProbabilityTheory.not_integrable_positionGibbsDensity_zero`.
- `ProbabilityTheory.velocityLaplacian`, `ProbabilityTheory.hamiltonianLiouvilleOp`, `ProbabilityTheory.velocityOUGenerator`, `ProbabilityTheory.underdampedGenerator`, `ProbabilityTheory.underdampedGenerator_eq_inner_gradient`, `ProbabilityTheory.underdampedGenerator_neg_gradient_eq_add`, `ProbabilityTheory.integral_hamiltonianLiouvilleOp_mul_underdampedGibbsDensity`, `ProbabilityTheory.integral_velocityOUGenerator_fiber_eq_zero`, `ProbabilityTheory.integral_velocityOUGenerator_mul_underdampedGibbsDensity`, `ProbabilityTheory.integral_underdampedGenerator_withDensity_eq_zero`, `ProbabilityTheory.integral_underdampedGenerator_underdampedGibbsMeasure_eq_zero`.

**Sources**: [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Gardiner 1983](https://doi.org/10.1007/978-3-662-02377-8), *Handbook of Stochastic Methods*; [Eberle, Guillin & Zimmer 2019](https://doi.org/10.1214/18-aop1299), *Couplings and quantitative contraction rates for Langevin dynamics*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*


### Regularized Underdamped Langevin Euler–Maruyama Kernels and Dyadic Step Increments

`PaperLib.Probability.Diffusion.UnderdampedLangevinEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/UnderdampedLangevinEuler.lean) · 45 public theorems · 11 definitions · 847 lines

Flags: 1 formalization caveat

Reusable Markov-kernel infrastructure for standard ($\sigma_{\mathrm{pos}} = 0$) and position-regularized ($\sigma_{\mathrm{pos}} > 0$) Euler–Maruyama discretizations of underdamped Langevin dynamics on Euclidean phase space `EuclideanSpace ℝ ι × EuclideanSpace ℝ ι`.

**Main definitions**

- `ProbabilityTheory.dyadicStep`: dyadic step size $\Delta_l = 2^{-l}$ at level $l \in \mathbb{N}$.
- `ProbabilityTheory.phaseEquivSum`, `ProbabilityTheory.phaseWithLpEquivSum`: canonical identifications of phase space $\ell^2(\iota) \times \ell^2(\iota)$ with $\ell^2(\iota \sqcup \iota)$.
- `ProbabilityTheory.uldEulerDrift`, `ProbabilityTheory.uldEulerStep`, `ProbabilityTheory.uldEulerTraj`: deterministic Euler drift, one-step pathwise Euler–Maruyama update, and multi-step pathwise trajectory recursion.
- `ProbabilityTheory.uldNoiseScaleCLE`: diagonal continuous linear equivalence scaling the position and velocity noise components on $\ell^2(\iota \sqcup \iota)$.
- `ProbabilityTheory.uldStepKernel`, `ProbabilityTheory.uldUnitKernel`: one-step and unit-horizon ($2^l$-step) Euler–Maruyama Markov transition kernels.

**Main results**

- `ProbabilityTheory.dyadicStep_zero`, `ProbabilityTheory.dyadicStep_succ`, `ProbabilityTheory.dyadicStep_pos`, `ProbabilityTheory.dyadicStep_le_one`, `ProbabilityTheory.two_pow_mul_dyadicStep`, `ProbabilityTheory.two_mul_dyadicStep_succ`: basic dyadic step-size identities.
- `ProbabilityTheory.inner_phaseEquivSum`, `ProbabilityTheory.norm_sq_phaseEquivSum`, `ProbabilityTheory.map_phaseEquivSum_stdGaussian_prod`: Euclidean inner-product, norm-squared, and standard Gaussian pushforward identities on phase space.
- `ProbabilityTheory.uldEulerTraj_eq_of_lt`, `ProbabilityTheory.uldEulerTraj_add`: prefix locality and flow cocycle identities for Euler–Maruyama trajectories.
- `ProbabilityTheory.isMarkovKernel_uldStepKernel`, `ProbabilityTheory.isMarkovKernel_uldUnitKernel`, `ProbabilityTheory.uldStepKernel_eq_map_uldEulerStep`, `ProbabilityTheory.map_uldEulerTraj_infinitePi_eq_pow_uldStepKernel`, `ProbabilityTheory.map_uldEulerTraj_infinitePi_two_pow_eq_uldUnitKernel`: Markov property and one-step, multi-step, and unit-horizon pathwise Gaussian pushforward representations.
- `ProbabilityTheory.map_add_prod_multivariateGaussian`, `ProbabilityTheory.hasLaw_add_of_hasLaw_prod_dyadicStep_succ`: concatenation of independent isotropic Gaussian increments across adjacent dyadic levels.
- `ProbabilityTheory.map_phaseEquivSum_uldStepKernel_eq_map_stdGaussian`: affine standard-Gaussian representation of position-regularized Euler transitions on $\ell^2(\iota \sqcup \iota)$.
- `ProbabilityTheory.inf_uldStepKernel_univ_pos`, `ProbabilityTheory.mutuallySingular_uldStepKernel_zero_posNoise`, `ProbabilityTheory.inf_uldStepKernel_zero_posNoise_univ`, `ProbabilityTheory.exists_mutuallySingular_uldStepKernel_zero_posNoise`: strictly positive one-step lattice overlap under position regularization ($\sigma_{\mathrm{pos}} > 0$) versus mutual singularity and zero overlap without position regularization ($\sigma_{\mathrm{pos}} = 0$).

**Sources**: [Kloeden & Platen 1992](https://doi.org/10.1007/978-3-662-12616-5), *Numerical Solution of Stochastic Differential Equations*; [Pavliotis 2014](https://doi.org/10.1007/978-1-4939-1323-7), *Stochastic Processes and Applications*; [Eberle, Guillin & Zimmer 2019](https://doi.org/10.1214/18-aop1299), *Couplings and quantitative contraction rates for Langevin dynamics*; [Durmus & Moulines 2017](https://doi.org/10.1214/16-aap1238), *Nonasymptotic convergence analysis for the unadjusted Langevin algorithm*


### Reverse-Time VP-OU Generator and Doob $h$-Harmonicity

`PaperLib.Probability.Diffusion.VPOUHarmonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/VPOUHarmonicity.lean) · 42 public theorems · 5 definitions · 1,071 lines

Flags: 1 formalization caveat

Develops the reverse-time marginal density `ProbabilityTheory.vpouRevMarginalDensity`, Stein score `ProbabilityTheory.vpouScore`, reverse drift `ProbabilityTheory.vpouRevDrift`, and backward space–time operator `ProbabilityTheory.vpouSpaceTimeOp` for the variance-preserving Ornstein–Uhlenbeck (VP-OU) process on a finite-dimensional real inner product space `E`, together with:

- Gaussian tail bounds, spatial $C^2$ regularity, and the backward Fokker–Planck equation for `ProbabilityTheory.vpouRevMarginalDensity`;
- the Tweedie score identity (`ProbabilityTheory.vpouScore_eq_tweedie`), $C^1$ regularity, and linear growth bounds for `ProbabilityTheory.vpouScore` and `ProbabilityTheory.vpouRevDrift`;
- linearity of `ProbabilityTheory.vpouSpaceTimeOp`;
- Doob's $h$-function `ProbabilityTheory.vpouDoobH`, its pointwise bounds, spatial $C^2$ regularity, time differentiability (`ProbabilityTheory.hasDerivAt_vpouDoobH_time`), pointwise backward space–time harmonicity (`ProbabilityTheory.vpouSpaceTimeOp_vpouDoobH_eq_zero`), and uniform spatial gradient, Laplacian, and linear-growth time-derivative bounds.

**Public declarations** (extracted from source; the module docstring lists none)

`vpouRevMarginalDensity`, `vpouRevMarginalDensity_def`, `vpouRevMarginalDensity_apply`, `vpouRevMarginalDensity_nonneg`, `vpouRevMarginalDensity_pos`, `vpouRevMarginalDensity_le_gaussian_tail`, `contDiff_two_vpouRevMarginalDensity_space`, `continuous_vpouRevMarginalDensity`, `hasDerivAt_vpouRevMarginalDensity_fokkerPlanck`, `vpouScore`, `vpouScore_def`, `vpouScore_apply`, `vpouRevDrift`, `vpouRevDrift_def`, `vpouRevDrift_apply`, `gradient_vpouRevMarginalDensity_eq_smul_vpouScore`, `vpouScore_eq_tweedie`, `norm_vpouScore_le`, `norm_add_vpouScore_le`, `contDiff_one_vpouScore`, `continuous_vpouScore`, `contDiff_one_vpouRevDrift`, `continuous_vpouRevDrift`, `norm_vpouRevDrift_le`, `vpouSpaceTimeOp`, `vpouSpaceTimeOp_def`, `vpouSpaceTimeOp_apply`, `vpouSpaceTimeOp_add`, `vpouSpaceTimeOp_neg`, `vpouSpaceTimeOp_sub`, `vpouSpaceTimeOp_smul`, `vpouDoobH`, `vpouDoobH_def`, `vpouDoobH_apply`, `vpouDoobH_of_lt`, `vpouDoobH_of_ge`, `vpouDoobH_terminal`, `vpouDoobH_nonneg`, `vpouDoobH_pos`, `vpouDoobH_le` …

**Sources**: [Revuz & Yor 1999](https://doi.org/10.1007/978-3-662-06400-9), *Continuous Martingales and Brownian Motion*; [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Anderson 1982](https://doi.org/10.1016/0304-4149(82)90051-5), *Reverse-time diffusion equation models*; [Haussmann & Pardoux 1986](https://doi.org/10.1214/aop/1176992362), *Time Reversal of Diffusions*; [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*


### Variance-Preserving Ornstein–Uhlenbeck Heat Kernel and Fokker–Planck Equation

`PaperLib.Probability.Diffusion.VPOUHeatKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/VPOUHeatKernel.lean) · 68 public theorems · 11 definitions · 1,254 lines

Develops the variance-preserving Ornstein–Uhlenbeck (VP-OU) transition density on a finite-dimensional real inner product space `E`, built on `TauCeti.heatKernel`, together with weighted and marginal VP-OU densities, marginal probability measures via `MeasureTheory.weightedLebesgue`, Gaussian tail and polynomial moment bounds, differentiation under the integral sign, and the forward Fokker–Planck partial differential equation.

**Public declarations** (extracted from source; the module docstring lists none)

`vpouMeanCoeff`, `vpouMeanCoeff_def`, `vpouMeanCoeff_apply`, `vpouMeanCoeff_zero`, `vpouMeanCoeff_pos`, `vpouMeanCoeff_nonneg`, `vpouMeanCoeff_le_one`, `hasDerivAt_vpouMeanCoeff`, `contDiff_vpouMeanCoeff`, `vpouVar`, `vpouVar_def`, `vpouVar_apply`, `vpouVar_zero`, `vpouVar_pos`, `vpouVar_nonneg`, `vpouVar_lt_one`, `vpouVar_le_one`, `vpouMeanCoeff_sq_add_vpouVar`, `vpouVar_strictMono`, `hasDerivAt_vpouVar`, `contDiff_vpouVar`, `vpouStd`, `vpouStd_def`, `vpouStd_apply`, `vpouStd_zero`, `vpouStd_nonneg`, `vpouStd_pos`, `vpouStd_sq`, `vpouStd_le_one`, `vpouStd_mono`, `vpouTransitionDensity`, `vpouTransitionDensity_def`, `vpouTransitionDensity_apply`, `vpouTransitionDensity_eq_exp`, `vpouTransitionDensity_pos`, `vpouTransitionDensity_nonneg`, `vpouTransitionDensity_le`, `contDiff_vpouTransitionDensity_space`, `hasFDerivAt_vpouTransitionDensity_space`, `vpouTransitionDensity_le_gaussian_tail` …

**Sources**: [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Karatzas & Shreve 1998](https://doi.org/10.1007/978-1-4612-0949-2), *Brownian Motion and Stochastic Calculus*; [Uhlenbeck & Ornstein 1930](https://doi.org/10.1103/physrev.36.823), *On the Theory of the Brownian Motion*; [Anderson 1982](https://doi.org/10.1016/0304-4149(82)90051-5), *Reverse-time diffusion equation models*; [Haussmann & Pardoux 1986](https://doi.org/10.1214/aop/1176992362), *Time Reversal of Diffusions*


### Score-Drift $L^4$ Moment Envelope and $H^{-1}$ Dual-Norm Continuity for the VP-OU Weak Form

`PaperLib.Probability.Diffusion.VPOUWeakContinuity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/VPOUWeakContinuity.lean) · 7 public theorems · 1 definitions · 790 lines

Develops the $L^4(\rho_t)$ moment norm `ProbabilityTheory.vpouScoreDriftL4` of the reverse score-drift field `x ↦ x + ∇ log ρ_t(x)`, its explicit sub-Gaussian / fourth-moment upper bound `ProbabilityTheory.vpouScoreDriftL4_le`, and first-order weighted $H^1(\rho_t)$ and $H^{-1}(\rho_t)$ dual-norm continuity bounds (`ProbabilityTheory.abs_vpouWeakFormH1_le`, `ProbabilityTheory.abs_vpouWeakForm_le`, and `ProbabilityTheory.weightedH1DualNorm_vpouWeakFormH1_le`) for the backward VP-OU weak bilinear form. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`vpouScoreDriftL4`, `vpouScoreDriftL4_def`, `vpouScoreDriftL4_apply`, `vpouScoreDriftL4_nonneg`, `vpouScoreDriftL4_le`, `abs_vpouWeakFormH1_le`, `abs_vpouWeakForm_le`, `weightedH1DualNorm_vpouWeakFormH1_le`

**Sources**: [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Da Prato 2004](https://doi.org/10.1007/978-3-0348-7909-5), *Kolmogorov Equations for Stochastic PDEs*; [Haussmann & Pardoux 1986](https://doi.org/10.1214/aop/1176992362), *Time Reversal of Diffusions*; [Anderson 1982](https://doi.org/10.1016/0304-4149(82)90051-5), *Reverse-time diffusion equation models*; [Efron 2011](https://doi.org/10.1198/jasa.2011.tm11181), *Tweedie's Formula and Selection Bias*


### Weak Formulation, Integration by Parts, and Dual-Norm Estimates for the VP-OU Generator

`PaperLib.Probability.Diffusion.VPOUWeakForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/Diffusion/VPOUWeakForm.lean) · 32 public theorems · 4 definitions · 1,199 lines

Develops the reverse-time marginal probability measure `ProbabilityTheory.vpouRevMarginalMeasure`, polynomial-growth $L^p$ integrability, the weak space–time bilinear form `ProbabilityTheory.vpouWeakFormH1` on `WeightedSobolev.WeightedH1` (and its pointwise counterpart `ProbabilityTheory.vpouWeakForm` and time-integrated form `ProbabilityTheory.vpouSpaceTimeWeakForm`), integration by parts against `WeightedSobolev.WeightedH1` test functions via smooth cutoffs and the weak Leibniz rule, weak and weak harmonicity of Doob's $h$-function `ProbabilityTheory.vpouDoobH`. All results are proved under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`vpouRevMarginalMeasure`, `vpouRevMarginalMeasure_def`, `vpouRevMarginalMeasure_apply`, `vpouRevMarginalMeasure_eq_weightedLebesgue`, `isProbabilityMeasure_vpouRevMarginalMeasure`, `integrable_norm_pow_vpouRevMarginalMeasure`, `integrable_of_hasPolynomialGrowth_vpouRevMarginalMeasure`, `memLp_two_of_hasPolynomialGrowth_vpouRevMarginalMeasure`, `memLp_four_of_hasPolynomialGrowth_vpouRevMarginalMeasure`, `integrable_of_continuous_hasPolynomialGrowth_vpouRevMarginalMeasure`, `memLp_two_of_continuous_hasPolynomialGrowth_vpouRevMarginalMeasure`, `memLp_four_of_continuous_hasPolynomialGrowth_vpouRevMarginalMeasure`, `hasPolynomialGrowth_id_add_vpouScore`, `vpouWeakFormH1`, `vpouWeakFormH1_def`, `vpouWeakFormH1_apply`, `vpouWeakFormH1_neg`, `vpouWeakFormH1_sub_left`, `vpouWeakForm`, `vpouWeakForm_def`, `vpouWeakForm_apply`, `vpouWeakFormH1_ofContDiffMemLp`, `vpouSpaceTimeWeakForm`, `vpouSpaceTimeWeakForm_def`, `vpouSpaceTimeWeakForm_apply`, `vpou_integral_laplacian_mul_eq_neg_gradient_H1`, `vpou_strong_eq_weakFormH1`, `vpou_strong_eq_weakForm`, `norm_fderiv_gradient_vpouDoobH_le`, `hasPolynomialGrowth_fderiv_gradient_vpouDoobH`, `hasPolynomialGrowth_gradient_vpouDoobH`, `aestronglyMeasurable_deriv_vpouDoobH`, `hasPolynomialGrowth_deriv_vpouDoobH`, `vpouWeakFormH1_vpouDoobH_eq_zero`, `vpouWeakForm_vpouDoobH_eq_zero`, `weightedH1DualNorm_vpouWeakFormH1_vpouDoobH`

**Sources**: [Bogachev, Krylov, Röckner & Shaposhnikov 2015](https://doi.org/10.1090/surv/207), *Fokker–Planck–Kolmogorov Equations*; [Da Prato 2004](https://doi.org/10.1007/978-3-0348-7909-5), *Kolmogorov Equations for Stochastic PDEs*; [Haussmann & Pardoux 1986](https://doi.org/10.1214/aop/1176992362), *Time Reversal of Diffusions*; [Anderson 1982](https://doi.org/10.1016/0304-4149(82)90051-5), *Reverse-time diffusion equation models*


