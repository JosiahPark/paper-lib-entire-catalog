# Time Integration — GeneralLinear – Parareal

Area `PaperLib.NumericalAnalysis.TimeIntegration` of DeepMind's PaperLib: 254 modules, 12,209 public theorems, 2,107 definitions. This file is part 2 of 4 (86 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GeneralLinear/Basic` | 33 | General Linear Time-Integration Methods: Stage Propagation, Strict Stability, and Base Cases |
| `GeneralLinear/ErrorExpansion` | 2 | Asymptotic Global Error Expansions for Strictly Stable General Linear Methods |
| `GeneralLinear/JetDefect` | 9 | Local Defect Jets, Perturbation Calculus, and Discrete Gronwall Trajectory Bounds |
| `GeneralLinear/LinearEvolution` | 14 | Smooth Compact-Tube Extensions and Projected Linear Evolution for General Linear Methods |
| `GeneralLinear/SpectralSplit` | 7 | Spectral Splitting, Group Inverses, and Boundary-Layer Decay for Strictly Stable GLMs |
| `GeneralizedAlpha` | 118 | Chung–Hulbert Generalized-$\alpha$ Scheme and Effective Mass Operators |
| `GonzalezDiscreteGradient` | 26 | Gonzalez Discrete Gradients and Partitioned Discrete Derivatives |
| `GraggMidpoint` | 53 | Gragg Modified Midpoint Discretization |
| `HarmonicGronwall` | 20 | Harmonic-Weight Discrete Grönwall–Bellman Inequalities |
| `HermiteBirkhoff/Basic` | 44 | Two-Derivative Hermite–Birkhoff Tableaus and Banach Quadrature Remainder |
| `HermiteBirkhoff/Convergence` | 13 | HBPC Local Accuracy, Lipschitz Stability, and Global Convergence |
| `HermiteBirkhoff/Scheme` | 32 | HBPC Predictor–Corrector Stage Equations and Contraction Solvers |
| `HierarchicalHamiltonian` | 42 | Hierarchical Hamiltonians, Analytic Order, and Implicit Midpoint Symplecticity |
| `HierarchicalSplitting` | 58 | Hierarchical Non-Separable Symplectic Splitting Integrators |
| `HomogeneousProjection/ExactProjection` | 48 | Exact, Modulating, Multi-Invariant, and Alternating Homogeneous Projection Methods |
| `HomogeneousProjection/PseudoProjection` | 37 | Multi-Invariant Nonlinear Homogeneous Generators and Pseudo-Projection Methods |
| `HomogeneousProjection/Symmetries` | 99 | Symmetries and Flow Homogeneity for Homogeneous Projection Methods |
| `HornerPadeBeta` | 46 | Horner Evaluation, Iterative Padé–Cayley Beta Algorithms, and Low-Order Expansions |
| `IMEXAsymptotic` | 69 | IMEX Runge–Kutta Type Classification and Stiff-Relaxation Asymptotics |
| `IMEXRungeKutta` | 85 | Stiffly Accurate Implicit–Explicit Runge–Kutta Methods for Semi-Discrete DAEs |
| `ImplicitGronwall` | 31 | Implicit Discrete Grönwall Product Factors and Recurrence Estimates |
| `ImplicitSymmetric` | 33 | Implicit One-Step Flows, Smooth Divided Differences, and Local ODE Flows |
| `ImplicitTVD` | 47 | Implicit Harten Incremental TVD Theory and Periodic Grid Stability |
| `IndexTwoDAE` | 43 | Runge–Kutta Discretization of Index-2 Hessenberg Differential-Algebraic Equations |
| `IntegratingFactor` | 33 | BDF2, Adams–Bashforth (AB2), and Exponential Integrating-Factor (IF-AB2) Integrators |
| `JetDAE` | 79 | Jet-Prolongation DAEs, Determinant Invariance, and Structural Amenability |
| `KahanDiscretization` | 117 | Kahan–Hirota–Kimura Discretization of Quadratic Vector Fields |
| `KuttaThreeEighths` | 49 | Kutta's Fourth-Order Three-Eighths Runge–Kutta Method and Simpson's Three-Eighths Rule |
| `LadyWindermere` | 19 | Exact-Flow Lady Windermere's Fan and Global Error Bounds |
| `LieGroupIntegrators` | 38 | Geometric Lie-Group Integrators: `dexp⁻¹` Truncations, Permanence, and Magnus Quadratures |
| `LinearStabilityThreshold/PowerBounded` | 13 | Three-Way Power-Boundedness Equivalence on $\mathrm{SL}_2(\mathbb{R})$ |
| `LinearStabilityThreshold/RootMultiplicity` | 39 | Linear Stability Thresholds of Self-Adjoint Splitting and Force-Gradient Integrators |
| `LinearStabilityThreshold/TransferMatrix` | 64 | Polynomial Transfer Matrices of Multi-Stage Splitting and Force-Gradient Integrators |
| `LobattoIIIC` | 55 | Lobatto IIIC Runge–Kutta Methods |
| `LocalDiscreteGradient` | 13 | Open-Domain Discrete Gradients on Euclidean Spaces |
| `MGRIT` | 127 | Three-Level Multigrid Reduction in Time (F-MGRIT) |
| `MagnusExpansion` | 36 | Second- and Fourth-Order Magnus Expansions and Propagator Error Bounds |
| `MagnusOrderFour` | 8 | Order-4 Magnus Integrator Convergence and Arbitrary-Order Rollout Bounds |
| `MagnusSplitting` | 66 | Magnus Integral Exponentials, Non-Autonomous Symmetric Splitting, and Richardson Extrapolation |
| `MemoryLocalization` | 31 | Markovian Exponential-Memory Localization and Continuous-Time Energy Estimates |
| `MemoryTheta` | 32 | Two-Level $\sigma$-Weighted Memory Discretizations, Stability, and Schur Elimination |
| `MixedPrecisionDIRK` | 88 | Mixed-Precision Diagonally Implicit Runge–Kutta Methods and Stabilized Corrections |
| `ModifiedShuOsher` | 93 | Modified Shu–Osher Representations and Internal Stability |
| `ModulationAveraging` | 18 | Modulation Equations and Smooth-Kernel Temporally Averaged Vector Fields |
| `ModulationStability` | 7 | Grönwall Stability and $O(\varepsilon\eta)$ Averaging Error Estimates |
| `Monoimplicit` | 24 | Monoimplicit Runge–Kutta Tableaus and Single-Stage Reduction |
| `MultiderivativeMultistep/Basic` | 92 | Multiderivative Linear Multistep Methods: Core Definitions, Consistency, and Zero-Stability |
| `MultiderivativeMultistep/BrownMethod` | 50 | Alternating Binomial Harmonic Sums and Brown $(K, L)$ Methods |
| `MultiderivativeMultistep/StiffStability` | 42 | Gear Stiff Stability and the Jeltsch–Meneguette Equivalence |
| `MultiderivativeRK` | 42 | Two-Stage Fourth-Order Multiderivative Time Integration |
| `MultilevelPFASST` | 52 | Multilevel PFASST V-Cycle and Lagrange Stage-Space Transfers |
| `MultipleShooting` | 63 | Block-Bidiagonal Multiple-Shooting Formulation and Nilpotent Preconditioning of Parareal |
| `MultirateVariationalIntegrator` | 38 | Multirate Discrete Variational Integrators and Lagrange–d'Alembert Mechanics |
| `MultiscaleParareal` | 60 | Multiscale Parareal Iteration, Superlinear Contraction, IMEX Relaxation, and Block Partitions |
| `Multistep/Adams` | 78 | Explicit Adams–Bashforth and Adams–Moulton Multistep Methods |
| `Multistep/BDF` | 29 | Backward Differentiation Formulas: Order, $G$-Stability, and Zero-Instability of $\mathrm{BDF}7$ |
| `Multistep/Basic` | 38 | Linear Multistep Methods: Core Definitions, Consistency, and Taylor Defect Bounds |
| `Multistep/CharacteristicRatio` | 8 | Characteristic Ratio and Order-Sharp Asymptotics for Linear Multistep Methods |
| `Multistep/ComplexRoot` | 4 | Complex Polynomial Dahlquist Root Condition and Homogeneous Recurrence Bounds |
| `Multistep/Dahlquist` | 10 | Dahlquist Zero-Stability Equivalence and Multistep Convergence |
| `Multistep/FejerRiesz` | 13 | Real Fejér–Riesz Spectral Factorization and Positive-Real Harmonic Principle |
| `Multistep/GStability` | 14 | Dahlquist $G$-Stability, $G$-Norms, and Implicit Discrete Grönwall Bounds |
| `Multistep/SchurVonNeumann` | 27 | Schur and von Neumann Stability Polynomials, Quadratic Criteria, and Two-Step Recurrences |
| `Multistep/StabilityRegion` | 56 | Linear Multistep Stability Regions, Adams–Moulton Schemes, and Leap-Frog |
| `Multistep/VariableBDF2` | 54 | Variable-Step BDF2 Method and Discrete Orthogonal Convolution Kernels |
| `Newmark` | 95 | Newmark-$\beta$ Consistency, Discrete Energy Stability, Adjoint Stepping, and Realizations |
| `NewmarkBeta` | 54 | Newmark-Beta Time-Integration Schemes, Algebraic Equivalence, and Energy Balance |
| `NonautonomousOneStep` | 40 | Non-Autonomous One-Step Numerical Methods: Stability and Convergence |
| `NonstandardFiniteDifference` | 26 | Nonstandard Finite Difference Denominators and Semi-Implicit Gain-Loss Schemes |
| `NonuniformCaputoL1` | 37 | Nonuniform $L1$ Caputo Discretization: Kernel Monotonicity, MBP, Coercivity, and Consistency |
| `Nystrom/Basic` | 110 | Runge–Kutta–Nyström Tableaus, Stage Equations, and Order Conditions |
| `Nystrom/OrderBarrier` | 24 | Coupled RKN Convergence and Explicit Runge–Kutta Order Barriers |
| `Nystrom/Reduction` | 36 | First-Order to Second-Order ODE Reduction and Jacobian Error Propagation |
| `OperatorDifference` | 69 | Operator-Difference Schemes on Hilbert Spaces |
| `OperatorSplitting` | 56 | Lax–Richtmyer Equivalence, Harten TVD Schemes, and Operator Splitting |
| `OscillatoryBlockExp` | 99 | Schur–Sylvester Determinants, Exponential-Difference Blocks, and Oscillatory Block Exponentials |
| `OscillatoryDamping` | 28 | Smooth Compactly Supported Averaging Kernels and Oscillatory Damping Factors |
| `OscillatoryTaylor` | 54 | Taylor Quadrature and Remainder Bounds for Oscillatory Monomial-Exponential Integrals |
| `PadeCayleyOrder` | 6 | Order of Accuracy of Diagonal Padé Symplectic Integrators |
| `PadeCayleySymplectic` | 45 | Diagonal Padé Approximations, Cayley Transforms, and Symplectic Integration |
| `ParallelIMEXSDC` | 89 | Diagonal Implicit–Explicit Parallel Spectral Deferred Correction for Semi-Discrete DAEs |
| `Parareal` | 55 | Non-Autonomous Sequential Propagators and Parareal Predictor–Corrector Iteration |
| `Parareal/Basic` | 32 | Parareal Time-Parallel Integration and Convergence Bounds |
| `Parareal/Convergence` | 31 | Two-Level and Multi-Level Parareal Error Convergence Theory |
| `Parareal/Recurrence` | 15 | Discrete Parareal Error Recurrence and Generating-Function Binomial Bounds |
| `Parareal/Witnesses` | 5 | Concrete Two-Level and Three-Level Parareal Examples on `ℝ` |

### General Linear Time-Integration Methods: Stage Propagation, Strict Stability, and Base Cases

`PaperLib.NumericalAnalysis.TimeIntegration.GeneralLinear.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GeneralLinear/Basic.lean) · 33 public theorems · 8 definitions · 849 lines

Core theory of $r$-stage general linear time-integration methods on real vector and Banach spaces: stage propagation operators $B \otimes I_E$, one-step stage maps, iterated discrete trajectories, strict zero-stability (uniform $\ell^\infty$ power boundedness together with a simple principal eigenvalue at $1$ and no other eigenvalues on the unit circle), and asymptotic starting-error expansions.

**Main declarations**

- `NumericalAnalysis.GeneralLinearMethod`, `NumericalAnalysis.stageAction`, `NumericalAnalysis.GeneralLinearMethod.step`, `NumericalAnalysis.GeneralLinearMethod.trajectory`: stage propagation action, single-step map, and iterated discrete stage trajectories.
- `NumericalAnalysis.norm_stageAction_le`: operator-norm bound $\|(B \otimes I_E) Y\|_\infty \le \|B\|_\infty \|Y\|_\infty$.
- `NumericalAnalysis.GeneralLinearMethod.IsStrictlyStable`, `NumericalAnalysis.HasStageStartingExpansion`: strict stability and truncated stage starting error expansions.
- `NumericalAnalysis.hasStageStartingExpansion_of_contDiff`: $C^{p+L}$ Banach-space starting expansion theorem.
- `NumericalAnalysis.forwardEulerLinearGLM`, `NumericalAnalysis.isStrictlyStable_forwardEulerLinearGLM`, `NumericalAnalysis.forwardEulerLinearGLM_trajectory_apply`, `NumericalAnalysis.forwardEulerLinearGLM_asymptotic_expansion`: unconditional forward Euler base case.
- `NumericalAnalysis.parasiticOscillationGLM`, `NumericalAnalysis.parasiticOscillationGLM_powerBounded`, `NumericalAnalysis.not_isStrictlyStable_parasiticOscillationGLM`, `NumericalAnalysis.parasiticOscillationGLM_no_asymptotic_expansion`: power-bounded parasitic-root counterexample refuting smooth global error expansions without strict stability.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Jackiewicz 2009](https://doi.org/10.1002/9780470522165), *General Linear Methods for Ordinary Differential Equations*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Butcher 2006](https://doi.org/10.1017/s0962492906220014), *General linear methods*; [Butcher 1966](https://doi.org/10.1090/s0025-5718-1966-0189251-x), *On the convergence of numerical solutions to ordinary differential equations*; [Skeel 1976](https://doi.org/10.1137/0713055), *Analysis of Fixed-Stepsize Methods*; [Stetter 1973](https://doi.org/10.1007/978-3-642-65471-8), *Analysis of Discretization Methods for Ordinary Differential Equations*


### Asymptotic Global Error Expansions for Strictly Stable General Linear Methods

`PaperLib.NumericalAnalysis.TimeIntegration.GeneralLinear.ErrorExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GeneralLinear/ErrorExpansion.lean) · 2 public theorems · 7 definitions · 1,428 lines

Hairer–Nørsett–Wanner global error expansion for strictly stable general linear methods (Section III.9, Theorem 9.1, pp. 435–437) and shifted stage-component re-expansion.

**Main declarations**

- `NumericalAnalysis.GeneralLinearMethod.exists_asymptotic_global_error_expansion`.
- `NumericalAnalysis.GeneralLinearMethod.exists_shifted_component_error_expansion`.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Stetter 1973](https://doi.org/10.1007/978-3-642-65471-8), *Analysis of Discretization Methods for Ordinary Differential Equations*; [Skeel 1976](https://doi.org/10.1137/0713055), *Analysis of Fixed-Stepsize Methods*


### Local Defect Jets, Perturbation Calculus, and Discrete Gronwall Trajectory Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.GeneralLinear.JetDefect` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GeneralLinear/JetDefect.lean) · 9 public theorems · 0 definitions · 1,383 lines

Analytic jet-vanishing, parametric partial differentiation, step-size perturbation, boundary-layer derivative estimation, and discrete Gronwall tube-stability foundations for $r$-stage general linear time-integration methods on real normed and Banach spaces.

**Main declarations**

- `NumericalAnalysis.contDiff_parametric_iteratedDeriv`: $C^K$ joint regularity of $m$-fold parametric partial $h$-derivatives of $C^{K+m}$ maps on $X \times \mathbb{R}$.
- `NumericalAnalysis.iteratedDeriv_defect_eq_zero_on_Icc`: vanishing of local defect $h$-jets up to order $p$ across the closed interval $[t_0, t_{\mathrm{final}}]$ from an interior $O(h^{p+1})$ consistency bound.
- `NumericalAnalysis.iteratedDeriv_pow_smul_shift_sub_zero`: $h = 0$ jet formulas for shifted difference perturbations $h^m (g(t + h) - L(g(t)))$.
- `NumericalAnalysis.pow_smul_shift_sub_taylor_bound`: uniform $O(h^{m+d+1})$ Taylor expansion of $h^m (g(t + h) - L(g(t)))$ requiring only $C^{d+1}$ smoothness of $g$.
- `NumericalAnalysis.iteratedDeriv_smul_increment_perturbation_zero`: $h = 0$ jet formulas for nonlinear increment perturbations $-h (\Phi(t, Y(h) + h^m w, h) - \Phi(t, Y(h), h))$.
- `NumericalAnalysis.boundary_layer_jet_deriv_bound`: polynomial-exponential derivative bound $C_\beta (n + 1)^m r_0^n$ for scaled initial-layer stage perturbations along $t_0 + n u$.
- `NumericalAnalysis.discrete_gronwall_tube_trajectory_bound`: inductive tube containment and discrete Gronwall $O(h^M)$ trajectory bound under uniform and geometric step defects.
- `NumericalAnalysis.forwardEulerLinearGLM_localDefect_jets_zero`, `NumericalAnalysis.forwardEulerLinearGLM_gronwall_global_error_bound`: concrete forward Euler instantiations on the scalar exponential test problem.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Stetter 1973](https://doi.org/10.1007/978-3-642-65471-8), *Analysis of Discretization Methods for Ordinary Differential Equations*


### Smooth Compact-Tube Extensions and Projected Linear Evolution for General Linear Methods

`PaperLib.NumericalAnalysis.TimeIntegration.GeneralLinear.LinearEvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GeneralLinear/LinearEvolution.lean) · 14 public theorems · 2 definitions · 940 lines

Analytic leaf infrastructure for asymptotic global error expansions of general linear time-integration methods:

1. Smooth compact-tube extension (`exists_smooth_tube_extension`), extending any $C^M$ ($M \ge 1$) increment map defined on an open neighborhood $\Omega \subseteq \mathbb{R} \times F \times \mathbb{R}$ of a compact reference curve $t \mapsto (t, \gamma(t), 0)$ ($t \in [t_0, t_{\mathrm{final}}]$) in a finite-dimensional real normed space $F$ to a globally $C^M$ map $\Phi_{\mathrm{ext}}$ that agrees with $\Phi$ on a uniform tube around $\gamma$ and satisfies a uniform Lipschitz bound in the state variable.
2. Global existence, $C^{k+1}$ regularity, and continuous-linear projector invariance (`exists_contDiff_linear_ode`) for non-autonomous inhomogeneous linear ordinary differential equations $u'(t) = A(t) u(t) + b(t)$ on real Banach spaces via global Picard iteration and inductive derivative bootstrapping.
3. Bundled continuous-linear stage propagation operators (`stageActionCLM`), stage-projected linear differential equations (`exists_stage_projected_linear_ode`), and non-vacuous concrete witnesses (`exists_reciprocal_increment_tube_extension`, `exists_rankOne_stage_linear_ode_closed_form`).

**Main declarations**

- `NumericalAnalysis.stageActionCLM`, `NumericalAnalysis.stageActionCLM_apply`, `NumericalAnalysis.stageActionCLM_zero`, `NumericalAnalysis.stageActionCLM_one`, `NumericalAnalysis.stageActionCLM_add`, `NumericalAnalysis.stageActionCLM_sub`, `NumericalAnalysis.stageActionCLM_smul`, `NumericalAnalysis.stageActionCLM_mul`, `NumericalAnalysis.norm_stageActionCLM_le`: bundled continuous linear stage propagation operator $B \otimes I_E : E^r \toL[\mathbb{R}] E^r$ and its algebra and operator-norm properties.
- `NumericalAnalysis.exists_smooth_tube_extension`: global $C^M$ compact-tube extension and uniform state-Lipschitz estimate around a smooth reference curve on finite-dimensional normed spaces.
- `NumericalAnalysis.exists_contDiff_linear_ode`: global $C^{k+1}$ existence and projector invariance for non-autonomous linear ODEs on real Banach spaces.
- `NumericalAnalysis.exists_stage_projected_linear_ode`: stage-space specialization of `exists_contDiff_linear_ode` under matrix stage action `stageAction P`.
- `NumericalAnalysis.exists_reciprocal_increment_tube_extension`, `NumericalAnalysis.exists_rankOne_stage_linear_ode_closed_form`: concrete non-vacuous instances for singular reciprocal increments and rank-one stage-projected non-autonomous linear ODEs.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Stetter 1973](https://doi.org/10.1007/978-3-642-65471-8), *Analysis of Discretization Methods for Ordinary Differential Equations*; [Jackiewicz 2009](https://doi.org/10.1002/9780470522165), *General Linear Methods for Ordinary Differential Equations*


### Spectral Splitting, Group Inverses, and Boundary-Layer Decay for Strictly Stable GLMs

`PaperLib.NumericalAnalysis.TimeIntegration.GeneralLinear.SpectralSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GeneralLinear/SpectralSplit.lean) · 7 public theorems · 2 definitions · 1,145 lines

Spectral projector and group-inverse decomposition of the stage propagation matrix $B$ of a strictly stable $r$-stage general linear time-integration method, geometric decay of complementary stage powers $(I_r - P) B^n$, Banach-space solvability of inhomogeneous stage boundary-layer recurrences $\eta(n + 1) - (B \otimes I_E)\eta(n) = R(n)$ with geometric forcing, polynomial-times- geometric rate absorption, away-from-initial $O(h^M)$ step-power bounds, and worked examples on scalar $1$-stage and damped $2$-stage methods.

**Main declarations**

- `NumericalAnalysis.poly_geometric_le_geometric`: absorbs any polynomial factor $(n + 1)^d$ into a strictly larger geometric base $r_1 \in (r_0, 1)$ when $r_0 \in (0, 1)$.
- `NumericalAnalysis.geometric_le_step_pow_of_away`: bounds geometric transients $r_0^N$ by $C_\delta h^M$ of arbitrary step order $M \in \mathbb{N}$ uniformly on away-from-initial grid points $\delta \le N h$.
- `NumericalAnalysis.GeneralLinearMethod.IsStrictlyStable.exists_spectral_split`: constructs the principal spectral projector $P$, complementary group inverse $S$ of $I_r - B$, and geometric decay bound $\|(I_r - P) B^n\|_\infty \le C_{\mathrm{dec}} \rho^n$ ($\rho \in (0, 1)$) for any strictly stable general linear method with $r \ge 1$.
- `NumericalAnalysis.exists_decaying_stage_recurrence`: solves the Banach-space stage difference equation $\eta(n + 1) - (B \otimes I_E)\eta(n) = R(n)$ for a geometrically decaying sequence $\eta$ with prescribed complementary initial projection $(I_r - P)\eta(0) = (I_r - P)w_0$ and principal initial condition $P\eta(0) = -\sum_{m=0}^\infty P R(m)$.
- `NumericalAnalysis.forwardEulerLinearGLM_spectral_split`, `NumericalAnalysis.dampedTwoStageGLM`, `NumericalAnalysis.isStrictlyStable_dampedTwoStageGLM`, `NumericalAnalysis.dampedTwoStageGLM_joint_boundary_layer_decay`: worked examples for the $1$-stage forward Euler method and a damped $2$-stage method.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Jackiewicz 2009](https://doi.org/10.1002/9780470522165), *General Linear Methods for Ordinary Differential Equations*; [Skeel 1976](https://doi.org/10.1137/0713055), *Analysis of Fixed-Stepsize Methods*


### Chung–Hulbert Generalized-$\alpha$ Scheme and Effective Mass Operators

`PaperLib.NumericalAnalysis.TimeIntegration.GeneralizedAlpha` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GeneralizedAlpha.lean) · 118 public theorems · 24 definitions · 1,007 lines

This module develops the parameter hierarchy, $\alpha$-level affine combinations, Newmark predictor-corrector kinematics, and displacement-form and acceleration-form effective mass operators for the Chung–Hulbert generalized-$\alpha$ time-integration scheme for second-order evolution systems, together with symmetry, coercivity, strict positive definiteness, predictor- corrector system equivalences, and nontrivial parameter predicate witnesses.

**Main declarations**

- `GeneralizedAlphaScheme`, `newmarkScheme`, `averageAccelerationScheme`, `chungHulbertScheme`
- `GeneralizedAlphaScheme.IsNewmark`, `GeneralizedAlphaScheme.IsSecondOrder`, `GeneralizedAlphaScheme.IsAdmissible`
- `alphaCombo`, `GeneralizedAlphaScheme.alphaMCombo`, `GeneralizedAlphaScheme.alphaFCombo`, `GeneralizedAlphaScheme.alphaTime`
- `GeneralizedAlphaScheme.displUpdate`, `GeneralizedAlphaScheme.velUpdate`, `GeneralizedAlphaScheme.displPred`, `GeneralizedAlphaScheme.velPred`, `GeneralizedAlphaScheme.displCorr`, `GeneralizedAlphaScheme.velCorr`, `GeneralizedAlphaScheme.displToAccel`, `GeneralizedAlphaScheme.displToVel`
- `GeneralizedAlphaScheme.effectiveMassMatrix`, `GeneralizedAlphaScheme.accelEffectiveMatrix`, `GeneralizedAlphaScheme.generalizedAlphaLHS`, `GeneralizedAlphaScheme.accelEffectiveRHS`, `GeneralizedAlphaScheme.displEffectiveRHS`
- `GeneralizedAlphaScheme.exists_isNewmark`, `GeneralizedAlphaScheme.exists_not_isNewmark`, `GeneralizedAlphaScheme.exists_isSecondOrder`, `GeneralizedAlphaScheme.exists_not_isSecondOrder`, `GeneralizedAlphaScheme.exists_isAdmissible`, `GeneralizedAlphaScheme.exists_not_isAdmissible`

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Chung & Hulbert 1993](https://doi.org/10.1115/1.2900803), *A Time Integration Algorithm for Structural Dynamics With Improved Numerical Dissipation: The Generalized-α Method*; [Hilber, Hughes & Taylor 1977](https://doi.org/10.1002/eqe.4290050306), *Improved numerical dissipation for time integration algorithms in structural dynamics*


### Gonzalez Discrete Gradients and Partitioned Discrete Derivatives

`PaperLib.NumericalAnalysis.TimeIntegration.GonzalezDiscreteGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GonzalezDiscreteGradient.lean) · 26 public theorems · 3 definitions · 607 lines

Flags: 1 formalization caveat

Hilbert-space infrastructure for Gonzalez discrete gradients and partitioned discrete derivatives:

1. **Hilbert-space gradient identities (`PaperLib.NumericalAnalysis.gradient_inner_right`, `PaperLib.NumericalAnalysis.gradient_quadratic`)**: extensions of Mathlib's `gradient` for right-slot inner products and self-adjoint quadratic forms `u ↦ (1 / 2) * ⟪u, A u⟫_ℝ`.
2. **Gonzalez midpoint-corrected discrete gradient (`PaperLib.NumericalAnalysis.gonzalezDiscreteGrad`)**: rank-one directionality correction along `y - x` relative to `thetaWeight 0 x y`, unconditional directionality `⟪gonzalezDiscreteGrad f x y, y - x⟫_ℝ = f y - f x`, exactness on linear and quadratic forms, and Lipschitz-gradient midpoint consistency `(K / 4) * ‖y - x‖`.
3. **Partitioned Gonzalez discrete gradients (`PaperLib.NumericalAnalysis.partitionedGonzalezGrad₁`, `PaperLib.NumericalAnalysis.partitionedGonzalezGrad₂`)**: endpoint-averaged discrete derivatives on product Hilbert spaces `E₁ × E₂`, partitioned directionality, separable kinetic-minus-potential splitting, and exact velocity formulas for configuration-dependent and constant self-adjoint mass operators.

**Main definitions**

- `PaperLib.NumericalAnalysis.gonzalezDiscreteGrad`: Gonzalez midpoint-corrected discrete gradient of `f : E → ℝ` between `x` and `y`.
- `PaperLib.NumericalAnalysis.partitionedGonzalezGrad₁`, `PaperLib.NumericalAnalysis.partitionedGonzalezGrad₂`: partitioned Gonzalez discrete gradients of `F : E₁ → E₂ → ℝ` across `(q₀, v₀) → (q₁, v₁)`.

**Main results**

- `PaperLib.NumericalAnalysis.gradient_inner_right`, `PaperLib.NumericalAnalysis.gradient_quadratic`: right inner-product and self-adjoint quadratic-form gradient formulas.
- `PaperLib.NumericalAnalysis.gonzalezDiscreteGrad_self`, `PaperLib.NumericalAnalysis.inner_gonzalezDiscreteGrad_sub`, `PaperLib.NumericalAnalysis.smul_inner_gonzalezDiscreteGrad_of_sub_eq`, `PaperLib.NumericalAnalysis.gonzalezDiscreteGrad_quadratic`, `PaperLib.NumericalAnalysis.norm_gonzalezDiscreteGrad_sub_gradient_le`: diagonal consistency, unconditional directionality, quadratic exactness, and sharp Lipschitz midpoint consistency.
- `PaperLib.NumericalAnalysis.inner_partitionedGonzalezGrad_add`, `PaperLib.NumericalAnalysis.partitionedGonzalezGrad₁_sub_potential`, `PaperLib.NumericalAnalysis.partitionedGonzalezGrad₂_sub_potential`, `PaperLib.NumericalAnalysis.partitionedGonzalezGrad₂_kinetic`, `PaperLib.NumericalAnalysis.partitionedGonzalezGrad₂_constKinetic`: partitioned directionality, kinetic-minus-potential splitting, and kinetic-energy discrete gradient formulas.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Gonzalez 1996](https://doi.org/10.1007/bf02440162), *Time integration and discrete Hamiltonian systems*; [McLachlan, Quispel & Robidoux 1999](https://doi.org/10.1098/rsta.1999.0363), *Geometric integration using discrete gradients*


### Gragg Modified Midpoint Discretization

`PaperLib.NumericalAnalysis.TimeIntegration.GraggMidpoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GraggMidpoint.lean) · 53 public theorems · 4 definitions · 742 lines

This module formalizes Gragg's modified midpoint method (leapfrog substepping with three-point endpoint smoothing) for ordinary differential equations on real modules and seminormed spaces:

1. **Leapfrog substeps, smoothed step, four-division macro-step, and multi-step rollout**: the recursive leapfrog pair (`graggMidpointSubstep`), the general $(m + 1)$-substep smoothed operator (`graggMidpointStep`), the four-division macro-step across $H = 4 h$ (`graggMidpointFourStep`) with explicit 5-evaluation expansion (`graggMidpointFourStep_eq_evals`), and the discrete multi-step iteration (`graggMidpointFourStepIter`) advancing from $t_n = n H$ with substep $h = H / 4$.
2. **Consistency, autonomous invariance, equilibrium preservation, and quadratic exactness**: zero-step identities (`graggMidpointSubstep_zero_h`, `graggMidpointStep_zero_h`, `graggMidpointFourStep_zero_h`, `graggMidpointFourStepIter_zero_step`), autonomous time-invariance (`graggMidpointSubstep_autonomous_eq`, `graggMidpointStep_autonomous_eq`, `graggMidpointFourStep_autonomous_eq`), equilibrium stationarity (`graggMidpointSubstep_eq_self_of_equilibrium`, `graggMidpointStep_eq_self_of_equilibrium`, `graggMidpointFourStep_eq_self_of_equilibrium`, `graggMidpointFourStepIter_eq_self_of_equilibrium`), constant-velocity exactness (`graggMidpointStep_const`, `graggMidpointFourStep_const`, `graggMidpointFourStepIter_const`), composite trapezoidal quadrature reduction (`graggMidpointFourStep_stateIndependent`), and exact integration of quadratic trajectories (`graggMidpointStep_exact_quadratic`, `graggMidpointStep_exact_quadratic_trajectory`, `graggMidpointFourStep_exact_quadratic`, `graggMidpointFourStep_total_step_exact_quadratic`, `graggMidpointFourStepIter_exact_quadratic`, `graggMidpointFourStepIter_exact_quadratic_trajectory`).
3. **Submodule invariance and linear symmetry**: closure under invariant $\mathbb{R}$-submodules (`graggMidpointSubstep_mem_submodule`, `graggMidpointStep_mem_submodule`, `graggMidpointFourStep_mem_submodule`, `graggMidpointFourStepIter_mem_submodule`), linear-map equivariance (`map_graggMidpointSubstep`, `map_graggMidpointStep`, `map_graggMidpointFourStep`, `map_graggMidpointFourStepIter`), and fixed-point linear symmetry preservation (`map_graggMidpointStep_eq_self`, `map_graggMidpointFourStep_eq_self`, `map_graggMidpointFourStepIter_eq_self`).
4. **Lipschitz stability and second-order separation witnesses**: explicit one-step and multi-step Lipschitz perturbation bounds on real seminormed spaces (`norm_graggMidpointSubstep_sub_le`, `norm_graggMidpointStep_sub_le`, `norm_graggMidpointFourStep_sub_le`, `norm_graggMidpointFourStepIter_sub_le`), together with concrete scalar separation witnesses confirming exactness on $t^2$ (`graggMidpointFourStep_quadratic_witness`) and nonzero truncation error on $t^3$ (`graggMidpointFourStep_cubic_eval`, `graggMidpointFourStep_not_exact_cubic`).

**Main declarations**

- `graggMidpointSubstep`, `graggMidpointStep`, `graggMidpointFourStep`, `graggMidpointFourStepIter`: Gragg modified midpoint leapfrog substeps, smoothed step, four-division macro-step, and discrete trajectory iteration.
- `graggMidpointStep_zero_h`, `graggMidpointFourStep_zero_h`, `graggMidpointStep_autonomous_eq`, `graggMidpointFourStep_autonomous_eq`, `graggMidpointStep_eq_self_of_equilibrium`, `graggMidpointFourStepIter_eq_self_of_equilibrium`: zero-step consistency, autonomous time-invariance, and equilibrium preservation.
- `graggMidpointStep_exact_quadratic`, `graggMidpointFourStep_exact_quadratic`, `graggMidpointFourStep_total_step_exact_quadratic`, `graggMidpointFourStepIter_exact_quadratic`, `graggMidpointFourStep_stateIndependent`: quadratic trajectory exactness and composite trapezoidal quadrature reduction.
- `graggMidpointSubstep_mem_submodule`, `graggMidpointStep_mem_submodule`, `graggMidpointFourStep_mem_submodule`, `graggMidpointFourStepIter_mem_submodule`, `map_graggMidpointFourStepIter_eq_self`: submodule and linear-symmetry invariance.
- `norm_graggMidpointStep_sub_le`, `norm_graggMidpointFourStepIter_sub_le`, `graggMidpointFourStep_quadratic_witness`, `graggMidpointFourStep_not_exact_cubic`: seminormed Lipschitz stability and second-order sharpness witnesses.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Gragg 1965](https://doi.org/10.1137/0702030), *On Extrapolation Algorithms for Ordinary Initial Value Problems*


### Harmonic-Weight Discrete Grönwall–Bellman Inequalities

`PaperLib.NumericalAnalysis.TimeIntegration.HarmonicGronwall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HarmonicGronwall.lean) · 20 public theorems · 1 definitions · 481 lines

This module develops the closed-form Gamma-quotient representation, recurrence identities, monotonicity, regime bounds ($\mu \in (0, 1)$, $\mu = 1$, and $\mu > 1$), asymptotics, and discrete Grönwall–Bellman inequalities for the harmonic-weight recurrence $e_n \le \frac{\mu}{n} \sum_{i=1}^{n-1} e_i + \delta$ ($1 \le n \le N$, $\mu > 0$).

**Main definitions**

- `NumericalAnalysis.harmonicGronwallFactor`: the explicit Gamma–factorial factor $F_\mu(n) = \frac{\Gamma(n + \mu)}{n!} \sum_{k=0}^{n-1} \frac{k!}{\Gamma(k + 1 + \mu)}$.

**Main results**

- `NumericalAnalysis.harmonicGronwallFactor_step`, `NumericalAnalysis.harmonicGronwallFactor_rec`, `NumericalAnalysis.harmonicGronwallFactor_eq_of_ne_one`, `NumericalAnalysis.harmonicGronwallFactor_eq_harmonic`, `NumericalAnalysis.harmonicGronwallFactor_mono`: one-step and harmonic-weight recurrence identities, telescoping closed form for $\mu \ne 1$, harmonic-number identity at $\mu = 1$, and monotonicity in $n \ge 1$ for all $\mu > 0$.
- `NumericalAnalysis.harmonicGronwallFactor_lt_of_lt_one`, `NumericalAnalysis.harmonicGronwallFactor_le_of_lt_one`, `NumericalAnalysis.harmonicGronwallFactor_le_log_add_one`, `NumericalAnalysis.isEquivalent_harmonicGronwallFactor_atTop`, `NumericalAnalysis.exists_const_mul_rpow_ge_harmonicGronwallFactor`: uniform bound $\frac{1}{1 - \mu}$ for $\mu \in (0, 1)$, logarithmic bound $\log n + 1$ at $\mu = 1$, and asymptotic equivalence $F_\mu(n) \sim \frac{n^{\mu - 1}}{(\mu - 1)\,\Gamma(\mu)}$ with uniform polynomial upper bound for $\mu > 1$.
- `NumericalAnalysis.harmonic_gronwall_le`, `NumericalAnalysis.harmonic_gronwall_le_of_lt_one`, `NumericalAnalysis.harmonic_gronwall_le_of_eq_one`, `NumericalAnalysis.exists_const_harmonic_gronwall_of_gt_one`: general harmonic-weight discrete Grönwall–Bellman inequality and its three parameter-regime bounds.
- `NumericalAnalysis.harmonicGronwallFactor_two`, `NumericalAnalysis.harmonic_gronwall_sharp`: exact evaluation $F_2(n) = n$ and sharpness of the general inequality for all $\mu > 0$.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Ye, Gao & Ding 2006](https://doi.org/10.1016/j.jmaa.2006.05.061), *A generalized Gronwall inequality and its application to a fractional differential equation*


### Two-Derivative Hermite–Birkhoff Tableaus and Banach Quadrature Remainder

`PaperLib.NumericalAnalysis.TimeIntegration.HermiteBirkhoff.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HermiteBirkhoff/Basic.lean) · 44 public theorems · 15 definitions · 979 lines

Core two-derivative Hermite–Birkhoff Runge–Kutta tableau representations, quadrature order conditions, Banach-space two-point Hermite–Taylor Peano-5 defect analysis, and $C^q$ stage quadrature truncation bounds:

1. **Two-derivative Butcher tableaus and quadrature order**: `TwoDerivTableau`, canonical projection `TwoDerivTableau.ofButcherTableau` from `NumericalAnalysis.TwoDerivativeButcherTableau` with `hasQuadratureOrder_ofButcherTableau_iff`, row-sum norms, boundary node and FSAL-stage predicates (`IsZeroInitialNode`, `IsExplicitFirstStage`, `IsTerminalUnitNode`), `HasRowQuadratureOrder` and `HasQuadratureOrder`, monotonicity, and exact polynomial integration equivalence `hasRowQuadratureOrder_iff_integral_poly`.
2. **Banach-space two-point Hermite–Taylor defect**: `hermiteTwoPointMap`, `hermiteTwoPointDefect`, `hermiteTwoPointDefect_eq_peano_five`, and `norm_hermiteTwoPointDefect_le` ($M_5 |\Delta t|^5 / 720$, handling signed $\Delta t$).
3. **Stage quadrature operator and truncation error**: `quadEval` and `norm_quadEval_sub_exact_le` ($O(|\Delta t|^{q+1})$ for $C^q$ derivatives).

**Main declarations**

- `HermiteBirkhoff.TwoDerivTableau`, `HermiteBirkhoff.TwoDerivTableau.ofButcherTableau`, `HermiteBirkhoff.TwoDerivTableau.hasQuadratureOrder_ofButcherTableau_iff`, `HermiteBirkhoff.TwoDerivTableau.rowWeightNorm1`, `HermiteBirkhoff.TwoDerivTableau.rowWeightNorm2`, `HermiteBirkhoff.TwoDerivTableau.rowSumNorm1`, `HermiteBirkhoff.TwoDerivTableau.rowSumNorm2`, `HermiteBirkhoff.TwoDerivTableau.maxNodeNorm`, `HermiteBirkhoff.TwoDerivTableau.IsZeroInitialNode`, `HermiteBirkhoff.TwoDerivTableau.IsExplicitFirstStage`, `HermiteBirkhoff.TwoDerivTableau.IsTerminalUnitNode`, `HermiteBirkhoff.TwoDerivTableau.HasRowQuadratureOrder`, `HermiteBirkhoff.TwoDerivTableau.HasQuadratureOrder`, `HermiteBirkhoff.TwoDerivTableau.hasRowQuadratureOrder_iff_integral_poly`.
- `HermiteBirkhoff.hermiteTwoPointMap`, `HermiteBirkhoff.hermiteTwoPointDefect`, `HermiteBirkhoff.hermiteTwoPointDefect_eq_peano_five`, `HermiteBirkhoff.norm_hermiteTwoPointDefect_le`, `HermiteBirkhoff.quadEval`, `HermiteBirkhoff.norm_quadEval_sub_exact_le`.

**Sources**: [Lorentz, Jetter & Riemenschneider 1984](https://doi.org/10.1017/cbo9780511662959), *Birkhoff Interpolation*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Kastlunger & Wanner 1972](https://doi.org/10.1007/bf02236372), *Runge Kutta processes with multiple nodes*; [Chan & Tsai 2009](https://doi.org/10.1007/s11075-009-9349-1), *On explicit two-derivative Runge-Kutta methods*; [Manikantan & Schütz 2024](https://doi.org/10.1016/j.apnum.2024.07.011), *Multi-step Hermite-Birkhoff predictor-corrector schemes*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*


### HBPC Local Accuracy, Lipschitz Stability, and Global Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.HermiteBirkhoff.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HermiteBirkhoff/Convergence.lean) · 13 public theorems · 1 definitions · 1,262 lines

Error propagation and order-amplification theory for two-derivative Hermite–Birkhoff predictor–corrector (HBPC) methods in real Banach spaces:

1. **Predictor and limiting accuracy**: `norm_hbpcPredictor_sub_exact_le` ($O(|\Delta t|^5)$) and `norm_limitingHBRK_sub_exact_le` ($O(|\Delta t|^{q+1})$ for quadrature order $q \ge 1$).
2. **Corrector order amplification**: `norm_hbpcCorrectorStep_sub_limiting_le` ($O(|\Delta t|)$ gain per sweep) and `norm_resolvedStep_local_error_le` (local error $O(|\Delta t|^{\min(4 + k, q) + 1})$).
3. **Discrete Lipschitz stability and global convergence**: `norm_resolvedPredictor_sub_le`, `norm_resolvedCorrectorStep_sub_le`, `norm_resolvedCorrectorIter_sub_le`, `norm_resolvedStep_sub_le` ($1 + \Lambda|\Delta t|$), `norm_hbpc_global_error_flowOfLipschitz_le`, and `exists_hbpc_global_error_flowOfLipschitz_le` ($O(\Delta t^{\min(4 + k, q)})$), together with canonical two-stage Hermite tableau and concrete ODE examples.

**Main declarations**

- `HermiteBirkhoff.norm_hbpcPredictor_sub_exact_le`, `HermiteBirkhoff.norm_limitingHBRK_sub_exact_le`, `HermiteBirkhoff.norm_hbpcCorrectorStep_sub_limiting_le`, `HermiteBirkhoff.norm_resolvedStep_local_error_le`.
- `HermiteBirkhoff.norm_resolvedPredictor_sub_le`, `HermiteBirkhoff.norm_resolvedCorrectorStep_sub_le`, `HermiteBirkhoff.norm_resolvedCorrectorIter_sub_le`, `HermiteBirkhoff.norm_resolvedStep_sub_le`, `HermiteBirkhoff.norm_hbpc_global_error_flowOfLipschitz_le`, `HermiteBirkhoff.exists_hbpc_global_error_flowOfLipschitz_le`.
- `HermiteBirkhoff.hermiteTwoStageTableau`, `HermiteBirkhoff.witness_hermiteTwoStageTableau_order_four`, `HermiteBirkhoff.witness_not_hermiteTwoStageTableau_order_five`, `HermiteBirkhoff.witness_hermiteTwoStage_resolvedStep_exp`.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Kastlunger & Wanner 1972](https://doi.org/10.1007/bf02236372), *Runge Kutta processes with multiple nodes*; [Manikantan & Schütz 2024](https://doi.org/10.1016/j.apnum.2024.07.011), *Multi-step Hermite-Birkhoff predictor-corrector schemes*


### HBPC Predictor–Corrector Stage Equations and Contraction Solvers

`PaperLib.NumericalAnalysis.TimeIntegration.HermiteBirkhoff.Scheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HermiteBirkhoff/Scheme.lean) · 32 public theorems · 12 definitions · 618 lines

Relational and constructive Banach-space stage equations for two-derivative Hermite–Birkhoff predictor–corrector (HBPC) methods:

1. **Generalized stage residuals and fixed-point maps**: `stageResidual`, `stageFixedPointMap`, and the exact equivalence `stageResidual_eq_zero_iff`.
2. **Relational scheme predicates**: `IsLimitingHBRK`, `limitingHBRKMap`, `IsHbpcPredictor`, `IsHbpcCorrectorStep`, their nonlinear stage residual characterizations, and the fixed-point consistency theorem `isHbpcCorrectorStep_self_iff_isLimitingHBRK`.
3. **Contraction solvability and constructive step maps**: `one_sub_mul_norm_sub_le_of_stageResidual`, `contractingWith_stageFixedPointMap`, `existsUnique_stageResidual_eq_zero`, `resolvedStage`, `contractingWith_limitingHBRKMap`, `existsUnique_isLimitingHBRK`, `resolvedLimitingHBRK`, `resolvedPredictor`, `resolvedCorrectorStep`, `resolvedCorrectorIter`, and `resolvedStep`.

**Main declarations**

- `HermiteBirkhoff.stageResidual`, `HermiteBirkhoff.stageFixedPointMap`, `HermiteBirkhoff.stageResidual_eq_zero_iff`, `HermiteBirkhoff.IsLimitingHBRK`, `HermiteBirkhoff.limitingHBRKMap`, `HermiteBirkhoff.isLimitingHBRK_iff_fixedPoint`, `HermiteBirkhoff.IsHbpcPredictor`, `HermiteBirkhoff.IsHbpcCorrectorStep`, `HermiteBirkhoff.isHbpcPredictor_iff_forall_stageResidual`, `HermiteBirkhoff.isHbpcCorrectorStep_iff_forall_stageResidual`, `HermiteBirkhoff.isHbpcCorrectorStep_self_iff_isLimitingHBRK`.
- `HermiteBirkhoff.one_sub_mul_norm_sub_le_of_stageResidual`, `HermiteBirkhoff.contractingWith_stageFixedPointMap`, `HermiteBirkhoff.existsUnique_stageResidual_eq_zero`, `HermiteBirkhoff.resolvedStage`, `HermiteBirkhoff.contractingWith_limitingHBRKMap`, `HermiteBirkhoff.existsUnique_isLimitingHBRK`, `HermiteBirkhoff.resolvedLimitingHBRK`, `HermiteBirkhoff.isLimitingHBRK_resolvedLimitingHBRK`, `HermiteBirkhoff.eq_resolvedLimitingHBRK_of_isLimitingHBRK`, `HermiteBirkhoff.resolvedPredictor`, `HermiteBirkhoff.resolvedCorrectorStep`, `HermiteBirkhoff.resolvedCorrectorIter`, `HermiteBirkhoff.resolvedStep`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Manikantan & Schütz 2024](https://doi.org/10.1016/j.apnum.2024.07.011), *Multi-step Hermite-Birkhoff predictor-corrector schemes*; [Kastlunger & Wanner 1972](https://doi.org/10.1007/bf02236372), *Runge Kutta processes with multiple nodes*


### Hierarchical Hamiltonians, Analytic Order, and Implicit Midpoint Symplecticity

`PaperLib.NumericalAnalysis.TimeIntegration.HierarchicalHamiltonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HierarchicalHamiltonian.lean) · 42 public theorems · 8 definitions · 1,341 lines

Hamiltonian-level theory for $d$-level hierarchical splitting integrators on Hilbert block phase spaces `(WithLp 2 (Fin d → F)) × (WithLp 2 (Fin d → F))`, bridging scalar Hamiltonians $H(q, p) = \sum_{i < d} K_i(q_0, \dots, q_{i-1}, p_i) + V(q)$ directly to Fréchet symplecticity under $C^2$ regularity and analytic local truncation orders $2$, $4$, and $2(m + 1)$ under $C^\infty$ regularity, together with general Hilbert-space Fréchet symplecticity of the implicit midpoint method for arbitrary $C^2$ Hamiltonians.

**Main declarations**

- `HierarchicalSplitting.stdHamVec`, `HierarchicalSplitting.stdSymplecticForm_stdHamVec`, `HierarchicalSplitting.stdHamVec_eq_hamiltonianVectorField`: Hilbert-space canonical Hamiltonian vector field via Riesz duality and finite-dimensional identification with `TauCeti`.
- `HierarchicalSplitting.IsHierarchicalKinetic`, `HierarchicalSplitting.hierarchicalKineticGp`, `HierarchicalSplitting.hierarchicalKineticGq`, `HierarchicalSplitting.hierarchicalPotentialGV`, `HierarchicalSplitting.hierarchicalHamiltonian`, `HierarchicalSplitting.hierarchicalHamVec`, `HierarchicalSplitting.hierarchicalHamVec_eq_stdHamVec`, `HierarchicalSplitting.hierarchicalHamVec_eq_hamiltonianVectorField`, `HierarchicalSplitting.IsHierarchicalKinetic.isHierarchicalGradient`: scalar hierarchical Hamiltonians, partial gradients, and unconditional strict-hierarchy inheritance.
- `IsHierarchicalKinetic.isSymplecticFDerivAt_kineticEulerStepLp_of_contDiffAt`, `IsHierarchicalKinetic.isSymplecticFDerivAt_kineticEulerStepLp_of_contDiff`, `isSymplecticFDerivAt_potentialKickStepLp_of_contDiffAt`, `isSymplecticFDerivAt_potentialKickStepLp_of_contDiff`, `IsHierarchicalKinetic.isSymplecticFDerivAt_hierarchicalSplittingStepLp_of_contDiff`, `IsHierarchicalKinetic.isSymplecticFDerivAt_yoshidaTripleStep_of_contDiff`: Fréchet symplecticity directly from $C^2$ regularity of $K_i$ and $V$.
- `contDiff_hierarchicalSplittingStepLp`, `hierarchicalSplittingStepLp_zero`, `IsHierarchicalKinetic.hierarchicalSplittingStepLp_neg_comp`, `hasDerivAt_hierarchicalSplittingStepLp_zero`, `hasSmoothLocalOrderFor_one_of_hasDerivAt_zero`, `hasSmoothLocalOrderFor_one_hierarchicalSplittingStepLp`, `IsHierarchicalKinetic.hasSmoothLocalOrderFor_two_hierarchicalSplittingStepLp`, `yoshidaTripleStep_eq_composeStep`, `IsHierarchicalKinetic.hasSmoothLocalOrderFor_four_yoshidaTripleStep`, `IsHierarchicalKinetic.hasSmoothLocalOrderFor_iteratedYoshida`: $C^\infty$ smoothness, consistency, and analytic orders $2$, $4$, and $2(m + 1)$.
- `stdSymplecticForm_eq_pairingSymplecticForm`, `isSymplecticLinear_of_implicitMidpoint_fderiv`, `isSymplecticFDerivAt_implicitMidpoint_of_contDiffAt`, `isSymplecticFDerivAt_implicitMidpoint_hamiltonianVectorField`, `hierarchicalHamiltonian_twoLevel_witness`: Hilbert-space implicit midpoint symplecticity and concrete non-separable $2$-level curved witness.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*


### Hierarchical Non-Separable Symplectic Splitting Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.HierarchicalSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HierarchicalSplitting.lean) · 58 public theorems · 22 definitions · 1,427 lines

General $d$-level hierarchical splitting theory for non-separable Hamiltonians $H(q, p) = \sum_{i < d} K_i(q_0, \dots, q_{i-1}, p_i) + V(q)$ on block phase spaces $(\mathrm{Fin}\ d \to E) \times (\mathrm{Fin}\ d \to E)$, together with quadratic Baker–Campbell–Hausdorff commutator cancellation for palindromic $5$-stage compositions and fourth-order Yoshida triple-step composition.

**Main declarations**

- `HierarchicalSplitting.bch2`, `HierarchicalSplitting.palindromic_bch2_cancellation`, `HierarchicalSplitting.bch2_ne_add_of_bracket_ne_zero`: quadratic Baker–Campbell–Hausdorff truncation and exact commutator cancellation for palindromic $5$-stage compositions.
- `HierarchicalSplitting.yoshidaAlpha`, `HierarchicalSplitting.yoshidaBeta`, `HierarchicalSplitting.yoshidaTripleWeights`, `HierarchicalSplitting.yoshida_sum_eq_one`, `HierarchicalSplitting.yoshida_cube_sum_eq_zero`, `HierarchicalSplitting.yoshidaTripleStep`, `HierarchicalSplitting.yoshidaTripleStep_neg_comp`, `HierarchicalSplitting.yoshidaTripleStep_reversibility`, `HierarchicalSplitting.isSymplecticFDerivAt_yoshidaTripleStep`: fourth-order Yoshida triple composition weights and geometric structure preservation.
- `HierarchicalSplitting.IsHierarchicalGradient`, `HierarchicalSplitting.kineticEulerStep`, `HierarchicalSplitting.potentialKickStep`, `HierarchicalSplitting.kineticEulerStep_add`, `HierarchicalSplitting.kineticEulerStep_neg_comp`, `HierarchicalSplitting.hasDerivAt_kineticEulerStep`: strictly hierarchical kinetic-potential partial gradients and exact one-parameter Euler sub-flows.
- `HierarchicalSplitting.forwardHalfKineticStep`, `HierarchicalSplitting.backwardHalfKineticStep`, `HierarchicalSplitting.hierarchicalSplittingStep`, `HierarchicalSplitting.explicitForwardQ`, `HierarchicalSplitting.explicitMidP`, `HierarchicalSplitting.explicitBackwardP`, `HierarchicalSplitting.explicitFinalQ`, `HierarchicalSplitting.explicitSweepStep`, `HierarchicalSplitting.IsGeneralizedStormerVerlet`, `HierarchicalSplitting.isGeneralizedStormerVerlet_iff_eq_explicitSweep`, `HierarchicalSplitting.hierarchicalSplittingStep_eq_explicitSweep`, `HierarchicalSplitting.hierarchicalSplittingStep_isGeneralizedStormerVerlet`, `HierarchicalSplitting.hierarchicalSplittingStep_neg_comp`, `HierarchicalSplitting.hierarchicalSplittingStep_momentum_reversibility`: palindromic $(2 d + 1)$-stage composition, unconditional global equivalence with generalized Störmer–Verlet, and time-reversibility.
- `HierarchicalSplitting.kineticEulerStepLp`, `HierarchicalSplitting.potentialKickStepLp`, `HierarchicalSplitting.hierarchicalSplittingStepLp`, `HierarchicalSplitting.isSymplecticFDerivAt_kineticEulerStepLp`, `HierarchicalSplitting.isSymplecticFDerivAt_potentialKickStepLp`, `HierarchicalSplitting.isSymplecticFDerivAt_hierarchicalSplittingStepLp`: Fréchet symplecticity on Hilbert/inner-product block phase spaces `(WithLp 2 (Fin d → F)) × (WithLp 2 (Fin d → F))`.
- `HierarchicalSplitting.not_exists_stormerVerlet_bilinear_at_two`, `HierarchicalSplitting.nonlinear_twoLevel_hierarchical_witness`: sharpness and non-vacuity witnesses.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*


### Exact, Modulating, Multi-Invariant, and Alternating Homogeneous Projection Methods

`PaperLib.NumericalAnalysis.TimeIntegration.HomogeneousProjection.ExactProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HomogeneousProjection/ExactProjection.lean) · 48 public theorems · 10 definitions · 1,106 lines

Structure-preserving one-step numerical integration via continuous homogeneous symmetry flows in `namespace PaperLib.NumericalAnalysis`, formalized under standard Lean axioms.

**Main definitions**

- `IsProjectionMethodAt`, `IsProjectionMethod`: pointwise and global standard projection method predicates.
- `homProjTime`, `homProjStep`, `modProjTime`, `modProjStep`: closed-form scalar projection times and projected steps for exact and invariant-modulating homogeneous projection.
- `homProjDir`: displacement direction realizing `homProjStep` as a standard projection method.
- `commutingLinearAction`, `multiLinearHomProjStep`: multi-parameter commuting linear flow and simultaneous multi-invariant linear homogeneous projection step.
- `altHomProjStep`: `j`-step cyclic alternating homogeneous projection sequence.

**Main results**

- `homProjTime_eq_modProjTime`, `homProjStep_eq_modProjStep`, `apply_modProjStep_on`, `apply_modProjStep`, `apply_homProjStep_on`, `apply_homProjStep`: exact and modulated invariant preservation along flow-homogeneous directions.
- `eventually_apply_modProjStep_within`, `eventually_apply_modProjStep`, `norm_modProjStep_sub_flow_isBigO_within`, `norm_modProjStep_sub_flow_isBigO`, `eventually_apply_homProjStep_within`, `eventually_apply_homProjStep`, `norm_homProjStep_sub_flow_isBigO_within`, `norm_homProjStep_sub_flow_isBigO`, `exists_uniform_bound_homProjStep_sub_flow`: asymptotic invariant preservation, order-`p` local error retention, and uniform compact estimates.
- `homProjDir_eq_intervalIntegral`, `isProjectionMethodAt_homProjStep`, `isProjectionMethodAt_homProjStep_dir`, `homProjDir_linearAction`: equivalence with standard projection methods and closed-form linear matrix exponential displacement direction.
- `commutingLinearAction_zero`, `commutingLinearAction_eq_prod`, `apply_commutingLinearAction`, `apply_multiLinearHomProjStep`, `norm_multiLinearHomProjStep_sub_flow_isBigO`: commuting product factorization, simultaneous multi-invariant preservation, and order-`p` retention.
- `altHomProjStep_zero`, `altHomProjStep_succ`, `apply_last_altHomProjStep`, `norm_altHomProjStep_sub_flow_isBigO`: cyclic alternating sub-step invariant restoration and full-cycle order-`p` local error retention.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Hairer 2000](https://doi.org/10.1023/a:1022344502818), *Symmetric Projection Methods for Differential Equations on Manifolds*; [Calvo, Hernández-Abreu, Montijano & Rández 2006](https://doi.org/10.1137/04061979x), *On the Preservation of Invariants by Explicit Runge–Kutta Methods*


### Multi-Invariant Nonlinear Homogeneous Generators and Pseudo-Projection Methods

`PaperLib.NumericalAnalysis.TimeIntegration.HomogeneousProjection.PseudoProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HomogeneousProjection/PseudoProjection.lean) · 37 public theorems · 7 definitions · 1,497 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module develops multi-invariant nonlinear homogeneous generators, orthogonal minimum-norm projection generators, local exact flow existence, scaling-equivariant time-1 local error bounds, single-step spatial invariant contraction, and $r$-stage superlinear iterated pseudo-projection convergence in `namespace PaperLib.NumericalAnalysis`.

**Main definitions**

- `PaperLib.NumericalAnalysis.gradDirectionMatrix`: coupling matrix `⟪v_j(z), ∇ H_i(z)⟫`.
- `PaperLib.NumericalAnalysis.nonlinearHomGenerator`: nonlinear homogeneous generator `g_V(z; k)`.
- `PaperLib.NumericalAnalysis.nonlinearHomBasisField`: basis vector fields `g_{V, r}(z)`.
- `PaperLib.NumericalAnalysis.pseudoCorrectStep`: unit-time pseudo-homogeneous corrector step.
- `PaperLib.NumericalAnalysis.pseudoHomProjStep`: single-stage pseudo-homogeneous projection step.
- `PaperLib.NumericalAnalysis.iteratedPseudoHomProjStep`: `r`-stage iterated projection step.

**Main results**

- `PaperLib.NumericalAnalysis.nonlinearHomGenerator_zero`, `PaperLib.NumericalAnalysis.nonlinearHomGenerator_add`, `PaperLib.NumericalAnalysis.nonlinearHomGenerator_smul`, `PaperLib.NumericalAnalysis.inner_nonlinearHomGenerator_gradient`, `PaperLib.NumericalAnalysis.isSymm_gradDirectionMatrix_gradient`, `PaperLib.NumericalAnalysis.isUnit_det_gradDirectionMatrix_of_linearIndependent`, `PaperLib.NumericalAnalysis.norm_nonlinearHomGenerator_gradient_le`, `PaperLib.NumericalAnalysis.norm_nonlinearHomGenerator_gradient_lt`: linearity, Euler identity, Gram symmetry/invertibility, and strict orthogonal minimum-norm optimality.
- `PaperLib.NumericalAnalysis.nonlinearHomGenerator_eq_sum_basisField`, `PaperLib.NumericalAnalysis.contDiffAt_nonlinearHomBasisField`, `PaperLib.NumericalAnalysis.contDiffAt_nonlinearHomGenerator`, `PaperLib.NumericalAnalysis.exists_localFlow_nonlinearHomGenerator`: basis decomposition, `ContDiffAt` regularity, and local exact flow with exponential scaling.
- `PaperLib.NumericalAnalysis.norm_forwardEulerStep_local_error_le`, `PaperLib.NumericalAnalysis.norm_oneStep_timeOne_sub_flow_le`, `PaperLib.NumericalAnalysis.norm_forwardEulerStep_nonlinearHomGenerator_sub_le`, `PaperLib.NumericalAnalysis.norm_heunStep_nonlinearHomGenerator_sub_le`: time-1 local error bounds for scaling-equivariant integrators, forward Euler (`q = 1`), and Heun (`q = 2`).
- `PaperLib.NumericalAnalysis.pseudoCorrectStep_spatial_contraction`, `PaperLib.NumericalAnalysis.iteratedPseudoHomProjStep_zero`, `PaperLib.NumericalAnalysis.iteratedPseudoHomProjStep_one`, `PaperLib.NumericalAnalysis.iteratedPseudoHomProjStep_succ`, `PaperLib.NumericalAnalysis.abs_apply_pseudoHomProjStep_sub_isBigO`, `PaperLib.NumericalAnalysis.norm_pseudoHomProjStep_sub_flow_isBigO`, `PaperLib.NumericalAnalysis.abs_apply_iteratedPseudoHomProjStep_sub_isBigO`, `PaperLib.NumericalAnalysis.norm_iteratedPseudoHomProjStep_sub_flow_isBigO`, `PaperLib.NumericalAnalysis.iteratedPseudoHomProjStep_heun_of_contDiffAt`: spatial contraction, $r$-stage $O(|h|^{(p+1)(q+1)^r})$ invariant preservation, order-`p` state retention, and Heun specialization (`O(|h|^{(p+1) 3^r})`).

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Sanz-Serna & Calvo 1994](https://doi.org/10.1007/978-1-4899-3093-4), *Numerical Hamiltonian Problems*; [Calvo, Hernández-Abreu, Montijano & Rández 2006](https://doi.org/10.1137/04061979x), *On the Preservation of Invariants by Explicit Runge–Kutta Methods*


### Symmetries and Flow Homogeneity for Homogeneous Projection Methods

`PaperLib.NumericalAnalysis.TimeIntegration.HomogeneousProjection.Symmetries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HomogeneousProjection/Symmetries.lean) · 99 public theorems · 26 definitions · 1,223 lines

Reusable symmetry, flow-homogeneity, and coordinate-Euclideanization infrastructure in `namespace PaperLib.NumericalAnalysis`, formalized under standard Lean axioms.

**Main definitions**

- `IsFlowHomogeneous`, `IsFlowHomogeneousOn`: global and subset flow homogeneity of degree `k` under a one-parameter flow `ψ`.
- `linearAction`, `quadraticFormFun`, `matrixLeftRightAction`: one-parameter linear and left-right matrix exponential actions and real quadratic forms.
- `isotropicAction`, `IsPositiveCone`, `perspectiveFun`, `auxVarHomogenize`: isotropic exponential dilations, positive cones, perspective functions, and auxiliary-variable homogenization.
- `weightedAction`, `weightedMonomial`, `IsWeightedHomogeneousPoly`: weighted exponential dilations and weighted-homogeneous multivariate polynomials.
- `mechanicalHamiltonian`, `scaledProdAction`, `geodesicKinetic`, `nBodyCollisionFree`, `nBodyScalingAction`, `nBodyHamiltonian`: natural mechanical, Riemannian geodesic, and gravitational `N`-body Hamiltonians and scaling actions.
- `conjFlow`, `TriangularMap`, `choleskyKineticEquiv`: conjugate flows, triangular coordinate maps with explicit back-substitution inverses, and Cholesky kinetic Euclideanization.

**Main results**

- `isFlowHomogeneousOn_iff_inner_gradient`, `isFlowHomogeneous_iff_inner_gradient`: equivalence with Euler's infinitesimal equation `⟪g x, gradient H x⟫_ℝ = k * H x`.
- `apply_eq_of_inner_gradient_eq_zero`, `div_eq_of_weak_invariants`: exact invariant and weak-invariant quotient conservation along differentiable flows.
- `hasDerivAt_linearAction`, `isFlowHomogeneous_quadraticFormFun_iff_sylvester`: Sylvester equation characterization `Aᵀ * S + S * A = κ • S` for quadratic forms.
- `isFlowHomogeneous_matrixLeftRightAction_det`, `rankDeficientStraighteningOn`, `inner_gradient_rankDeficientStraightening`, `isFlowHomogeneousOn_rankDeficientStraightening_of_inner_gradient`: matrix left-right determinant homogeneity and subset/infinitesimal straightening for rank-deficient linear actions.
- `starConvex_sublevel_of_isFlowHomogeneous`, `convexOn_perspectiveFun`, `isFlowHomogeneousOn_mvPolynomial_div`: star-convexity of sublevel sets, convexity of perspective functions, and homogeneity of rational polynomial quotients.
- `isFlowHomogeneous_weightedPoly`, `isFlowHomogeneousOn_mechanicalHamiltonian`, `isFlowHomogeneous_geodesicKinetic_vel`, `isFlowHomogeneousOn_nBodyHamiltonian`: flow homogeneity for weighted polynomials, mechanical systems, geodesic flows, and `N`-body Hamiltonians.
- `isFlowHomogeneousOn_conjFlow`, `isFlowHomogeneous_conjFlow_equiv`, `choleskyKineticEquiv_comp_symm`, `isFlowHomogeneous_choleskyKinetic`: conjugate homogeneity transfer and Cholesky kinetic Euclideanization.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Hairer, Lubich & Wanner 2003](https://doi.org/10.1017/s0962492902000144), *Geometric numerical integration illustrated by the Störmer–Verlet method*


### Horner Evaluation, Iterative Padé–Cayley Beta Algorithms, and Low-Order Expansions

`PaperLib.NumericalAnalysis.TimeIntegration.HornerPadeBeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/HornerPadeBeta.lean) · 46 public theorems · 9 definitions · 669 lines

Flags: 1 formalization caveat

This module formalizes Horner's polynomial evaluation rule over semirings, the parallel (`P-FSIA`) and alternative (`A-FSIA`) iterative recurrences for the diagonal Padé even/odd polynomial coefficients $a^\ell_j$ and $b^\ell_j$ and the Padé–Cayley scaling parameter $\beta(\ell, c) = n_\ell(-c) / d_\ell(-c)$, equivalence proofs showing that both algorithms compute `Matrix.padeCayleyBeta l c` for every order $\ell \ge 1$, explicit rational formulas and $\mathcal{O}(c^7)$ Taylor expansions at $c = 0$ for $1 \le \ell \le 6$, pole-free positivity intervals for $d_\ell(-c)$, the small-$c$ limit $\beta(\ell, c) \to 1/2$ as $c \to 0$, and non-degenerate positive and negative witnesses.

**Main declarations**

- `Matrix.hornerEval`, `Matrix.hornerEval_eq_sum`: Horner's nested evaluation algorithm over any semiring `[Semiring A]` and proof of equivalence with $\sum_{i=0}^s c_i x^i$ over any commutative semiring `[CommSemiring A]`.
- `Matrix.pFsiaCoeffA`, `Matrix.pFsiaCoeffB`, `Matrix.pFsiaGenBeta`, `Matrix.pFsiaGenBeta_eq_padeCayleyBeta`: parallel iterative algorithm (`P-FSIA`) and proof that it equals `Matrix.padeCayleyBeta l c` for every $\ell \ge 1$.
- `Matrix.aFsiaStep`, `Matrix.aFsiaCoeffB`, `Matrix.aFsiaCoeffA`, `Matrix.aFsiaFullCoeffB`, `Matrix.aFsiaGenBeta`, `Matrix.aFsiaGenBeta_eq_padeCayleyBeta`: alternative single-loop iterative algorithm (`A-FSIA`) and proof that it equals `Matrix.padeCayleyBeta l c` for every $\ell \ge 1$.
- `Matrix.padeCayleyBeta_one` through `Matrix.padeCayleyBeta_six`: explicit rational formulas for $\beta(\ell, c)$ ($1 \le \ell \le 6$).
- `Matrix.padeEvenPoly_one_pos` through `Matrix.padeEvenPoly_six_pos`, `Matrix.padeEvenPoly_four_pos_exact`: strict positivity of $d_\ell(-c)$ on pole-free domains for $1 \le \ell \le 6$, including the exact interval $[0, 90 - 2\sqrt{1605})$ for $\ell = 4$.
- `Matrix.padeCayleyBeta_one_taylor` through `Matrix.padeCayleyBeta_six_taylor`: sixth-order $\mathcal{O}(c^7)$ Taylor expansions of $\beta(\ell, c)$ at $c = 0$ for $1 \le \ell \le 6$.
- `Matrix.padeCayleyBeta_zero_val`, `Matrix.padeCayleyBeta_tendsto_half`: boundary value $\beta(\ell, 0) = 1/2$ and limit $\lim_{c \to 0} \beta(\ell, c) = 1/2$ for $\ell \ge 1$.
- `Matrix.witness_pFsia_aFsia_eq_four`, `Matrix.witness_padeEvenPoly_four_pole_exceeded`: non-degenerate positive agreement witness at $\ell = 4, c = 2$ and sharpness counterexample at $c = 9.87509754$ for the $\ell = 4$ denominator pole.

**Sources**: [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*


### IMEX Runge–Kutta Type Classification and Stiff-Relaxation Asymptotics

`PaperLib.NumericalAnalysis.TimeIntegration.IMEXAsymptotic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/IMEXAsymptotic.lean) · 69 public theorems · 5 definitions · 743 lines

Type A, Type CK (Carpenter–Kennedy), and Type ARS (Ascher–Ruuth–Spiteri) structural classifications for composite implicit–explicit (IMEX) Runge–Kutta Butcher tableaus, lower-triangular forward-elimination lemmas in real vector spaces, singular-perturbation stage convergence lemmas for stiff relaxation and Helmholtz stage equations, Type ARS characterizations of `ars111Tableau`, `ars222Tableau`, and `ars443Tableau`, the Boscarino–Pareschi–Russo three-stage second-order GSA IMEX-RK family `bpr222GSATableau`, and a four-stage second-order Type A GSA IMEX-RK tableau `typeAGSA2Tableau`.

**Main definitions**

- `IMEXButcherTableau.IsTypeA`, `IMEXButcherTableau.IsTypeCK`, `IMEXButcherTableau.IsTypeARS`: invertibility and zero-first-row / zero-first-column structural predicates for implicit Butcher tableaus.
- `bpr222GSATableau`: Boscarino–Pareschi–Russo 3-stage second-order GSA ARS IMEX-RK tableau family.
- `typeAGSA2Tableau`: 4-stage second-order Type A GSA SDIRK–explicit IMEX-RK tableau.

**Main results**

- `IMEXButcherTableau.isTypeA_iff_forall_diag_ne_zero`, `IMEXButcherTableau.isTypeCK_iff_of_isDiagonallyImplicit`, `IMEXButcherTableau.isTypeARS_iff_of_isDiagonallyImplicit`, `IMEXButcherTableau.IsTypeARS.isTypeCK`, `IMEXButcherTableau.not_isTypeA_of_isTypeCK`, `IMEXButcherTableau.not_hasSharedNodes_of_isTypeA`: equivalences between matrix invertibility and nonvanishing diagonal entries for diagonally implicit tableaus, and node separation for Type A schemes.
- `IMEXButcherTableau.eq_zero_of_isTypeA_of_isDiagonallyImplicit`, `IMEXButcherTableau.eq_zero_of_isTypeCK_of_isDiagonallyImplicit`, `IMEXButcherTableau.stiff_relaxation_stage_solve`, `IMEXButcherTableau.tendsto_stiff_relaxation_stage`, `IMEXButcherTableau.tendsto_stiff_relaxation_stage_const`, `IMEXButcherTableau.tendsto_helmholtz_relaxation_stage`: triangular forward-elimination and singular-perturbation stage convergence lemmas for stiff relaxation and Helmholtz systems.
- `ars111Tableau_isTypeARS`, `ars222Tableau_isTypeARS`, `ars443Tableau_isTypeARS`, `bpr222GSATableau_isIMEXOrderTwo`, `bpr222GSATableau_isTypeARS`, `typeAGSA2Tableau_isTypeA`, `typeAGSA2Tableau_isStifflyAccurate`, `typeAGSA2Tableau_isIMEXOrderTwo`: canonical Type ARS and Type A GSA IMEX-RK characterizations and order verifications.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Boscarino 2007](https://doi.org/10.1137/060656929), *Error Analysis of IMEX Runge–Kutta Methods Derived from Differential-Algebraic Systems*; [Boscarino, Pareschi & Russo 2013](https://doi.org/10.1137/110842855), *Implicit-Explicit Runge–Kutta Schemes for Hyperbolic Systems and Kinetic Equations in the Diffusion Limit*; [Ascher, Ruuth & Spiteri 1997](https://doi.org/10.1016/s0168-9274(97)00056-1), *Implicit-explicit Runge-Kutta methods for time-dependent partial differential equations*


### Stiffly Accurate Implicit–Explicit Runge–Kutta Methods for Semi-Discrete DAEs

`PaperLib.NumericalAnalysis.TimeIntegration.IMEXRungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/IMEXRungeKutta.lean) · 85 public theorems · 15 definitions · 1,002 lines

Stiff accuracy for Runge–Kutta Butcher tableaus, composite implicit–explicit (IMEX) Butcher tableaus with classical and coupled order conditions up to order 3, semi-discrete differential–algebraic equation (DAE) stage systems and their Kronecker-product block matrix formulation, forward-substitution unique solvability under shifted-pencil invertibility, algebraic constraint preservation for singular block mass matrices $\mathrm{diag}(I, 0)$, and canonical Ascher–Ruuth–Spiteri tableaus `ars111Tableau` and `ars443Tableau`.

**Main declarations**

- `ButcherTableau.IsStifflyAccurate`, `ButcherTableau.stageOut_eq_last_of_isStageSolution`, `ButcherTableau.collocation_isStifflyAccurate_of_last_eq_one`, `backwardEulerTableau_isStifflyAccurate`, `not_forwardEulerTableau_isStifflyAccurate`, `not_implicitMidpointTableau_isStifflyAccurate`.
- `IMEXButcherTableau`, `IMEXButcherTableau.HasSharedNodes`, `IMEXButcherTableau.IsDIRKExplicit`, `IMEXButcherTableau.IsNodeConsistent`, `IMEXButcherTableau.IsStifflyAccurate`, `IMEXButcherTableau.IsIMEXOrderOne`, `IMEXButcherTableau.IsIMEXOrderTwo`, `IMEXButcherTableau.IsIMEXOrderThree`, `IMEXButcherTableau.isIMEXOrderThree_iff_of_hasSharedNodes`, `IMEXButcherTableau.exists_not_isIMEXOrderThree_mixed_bushy`.
- `IMEXButcherTableau.IsDAEStageSolution`, `IMEXButcherTableau.odeStageOut`, `IMEXButcherTableau.odeStageOut_eq_last_of_isDAEStageSolution`, `IMEXButcherTableau.isDAEStageSolution_toLin'_iff_kronecker_mulVec`.
- `IMEXButcherTableau.forwardDAEStages`, `IMEXButcherTableau.isDAEStageSolution_forwardDAEStages`, `IMEXButcherTableau.eq_forwardDAEStages_of_isDAEStageSolution`, `IMEXButcherTableau.existsUnique_isDAEStageSolution`.
- `daeMassOp`, `not_injective_daeMassOp`, `IMEXButcherTableau.sum_implicit_matrix_smul_snd_eq_zero`, `IMEXButcherTableau.snd_comp_eq_zero_of_isDiagonallyImplicit`, `IMEXButcherTableau.snd_comp_eq_zero_of_isDiagonallyImplicit_succ`, `IMEXButcherTableau.snd_comp_succ_eq_zero_of_first_col_zero`, `IMEXButcherTableau.exists_odeStageOut_snd_comp_ne_zero`.
- `ars111Tableau`, `ars111Tableau_isNodeConsistent`, `ars111Tableau_isDIRKExplicit`, `ars111Tableau_isStifflyAccurate`, `ars111Tableau_isIMEXOrderOne`, `not_ars111Tableau_isIMEXOrderTwo`, `ars111Tableau_stage_one_eq`, `ars111Tableau_snd_comp_last_eq_zero`.
- `ars443Tableau`, `ars443Tableau_isNodeConsistent`, `ars443Tableau_isDIRKExplicit`, `ars443Tableau_isStifflyAccurate`, `ars443Tableau_isIMEXOrderThree`, `ars443Tableau_implicit_diag_succ`, `ars443Tableau_snd_comp_last_eq_zero`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Kunkel & Mehrmann 2006](https://doi.org/10.4171/017), *Differential-Algebraic Equations: Analysis and Numerical Solution*; [Ascher, Ruuth & Spiteri 1997](https://doi.org/10.1016/s0168-9274(97)00056-1), *Implicit-explicit Runge-Kutta methods for time-dependent partial differential equations*; [Boscarino 2007](https://doi.org/10.1137/060656929), *Error Analysis of IMEX Runge–Kutta Methods Derived from Differential-Algebraic Systems*


### Implicit Discrete Grönwall Product Factors and Recurrence Estimates

`PaperLib.NumericalAnalysis.TimeIntegration.ImplicitGronwall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ImplicitGronwall.lean) · 31 public theorems · 3 definitions · 408 lines

This module develops implicit discrete Grönwall product factors (`gronwallUpperProd`, `gronwallLowerProd`), the auxiliary difference sequence (`gronwallAuxSeq`), and discrete sum-form and multi-step recurrence bounds for implicit time-stepping schemes.

**Main declarations**

- `gronwallUpperProd`, `gronwallLowerProd`, `gronwallAuxSeq`: upper and lower implicit discrete Grönwall product factors and the auxiliary product-sum sequence.
- `gronwallUpperProd_pos`, `one_le_gronwallUpperProd`, `gronwallLowerProd_pos`, `gronwallLowerProd_nonneg`, `gronwallLowerProd_le_one`, `gronwallUpperProd_ne_zero`, `gronwallAuxSeq_eq_div_gronwallUpperProd`: positivity, monotonicity, non-vanishing, and quotient representation of the Grönwall product factors and auxiliary sequence.
- `gronwallAuxSeq_succ_sub`, `gronwallAuxSeq_le_zero`, `add_sum_le_mul_gronwallUpperProd`, `le_mul_gronwallUpperProd`, `le_mul_gronwallUpperProd_of_forall_le`, `le_mul_gronwallUpperProd_of_sup`: auxiliary difference recurrence and sum-form implicit discrete Grönwall bounds under pointwise, uniform, and supremum step-size conditions.
- `le_mul_gronwallUpperProd_of_step_le`, `le_mul_inv_pow_of_step_le`, `mul_gronwallLowerProd_le_of_le_step`, `mul_inv_pow_le_of_le_step`: variable-weight and constant-weight multi-step upper and lower implicit recurrence estimates.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*


### Implicit One-Step Flows, Smooth Divided Differences, and Local ODE Flows

`PaperLib.NumericalAnalysis.TimeIntegration.ImplicitSymmetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ImplicitSymmetric.lean) · 33 public theorems · 5 definitions · 972 lines

Flags: 2 formalization caveats

This module develops the analytic infrastructure for applying the Hairer–Lubich–Wanner even-order symmetry theorem to nonlinear implicit one-step numerical schemes on open domains `U ⊆ E`, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Smooth divided differences**: unconditional swap symmetry of `dslope`, exact identification of `logDivDiff` with `dslope Real.log 1` and its real-analyticity and `C^n`/`C^∞` smoothness on `(0, ∞)`, and the integral representation and joint `C^n`/`C^∞` regularity of `(r₀, r₁) ↦ dslope V r₀ r₁` on convex open subsets of `ℝ`.
2. **Picard-resolved implicit one-step flows**: definition of `implicitOneStepFlow fDisc τ x` as the Picard fixed-point limit on real Banach spaces, local Banach contraction and Implicit Function Theorem `C^(n+1)` regularity (`exists_ball_implicitOneStepFlow_spec`), local time-reversibility for swap-symmetric `fDisc`, and order-1 and order-2 local accuracy.
3. **Canonical local autonomous ODE flows**: `HasLocalIntegralCurveOn` and `localODEFlow` on open subsets `U`, local uniqueness for `C¹` vector fields, finite-dimensional `C^(n+1)` regularity and time-symmetry via smooth compactly supported bump localization, and the master second-order theorem `isOfOrderOn_two_implicitOneStepFlow_localODEFlow`.
4. **Riccati blow-up benchmarks**: positive order-2 symmetry for the geometric-mean scheme `x₁ * x₀` versus asymmetry of backward Euler `x₁ ^ 2` on `(0, ∞)` for `x' = x ^ 2`.

**Main definitions**

- `NumericalAnalysis.implicitOneStepFlow`: Picard-resolved implicit one-step numerical flow.
- `NumericalAnalysis.HasLocalIntegralCurveOn`: reachability along a local integral curve in `U`.
- `NumericalAnalysis.localODEFlow`: canonical local autonomous ODE flow on `U`.
- `NumericalAnalysis.riccatiGeomMeanDisc`, `NumericalAnalysis.riccatiBackwardEulerDisc`: geometric-mean and backward-Euler discretizations for the scalar Riccati ODE `x' = x ^ 2`.

**Main results**

- `NumericalAnalysis.dslope_comm`, `NumericalAnalysis.logDivDiff_eq_dslope_log`, `NumericalAnalysis.analyticAt_logDivDiff`, `NumericalAnalysis.contDiffAt_logDivDiff`, `NumericalAnalysis.contDiffOn_logDivDiff`, `NumericalAnalysis.dslope_eq_intervalIntegral_deriv`, `NumericalAnalysis.contDiffOn_enat_uncurry_dslope`, `NumericalAnalysis.contDiffOn_uncurry_dslope`, `NumericalAnalysis.contDiffOn_top_uncurry_dslope`.
- `NumericalAnalysis.exists_ball_implicitOneStepFlow_spec`, `NumericalAnalysis.isSymmetricOneStepOn_implicitOneStepFlow`, `NumericalAnalysis.isOfOrderOn_one_implicitOneStepFlow`, `NumericalAnalysis.isOfOrderOn_two_implicitOneStepFlow`.
- `NumericalAnalysis.HasLocalIntegralCurveOn.unique`, `NumericalAnalysis.HasLocalIntegralCurveOn.localODEFlow_eq`, `NumericalAnalysis.exists_ball_localODEFlow_spec`, `NumericalAnalysis.isSymmetricOneStepOn_localODEFlow`, `NumericalAnalysis.isOfOrderOn_two_implicitOneStepFlow_localODEFlow`.
- `NumericalAnalysis.isSymmetricOneStepOn_implicitOneStepFlow_riccatiGeomMeanDisc`, `NumericalAnalysis.isOfOrderOn_two_riccatiGeomMeanDisc`, `NumericalAnalysis.not_swap_symm_riccatiBackwardEulerDisc`, `NumericalAnalysis.not_isSymmetricOneStepOn_implicitOneStepFlow_riccatiBackwardEulerDisc`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*


### Implicit Harten Incremental TVD Theory and Periodic Grid Stability

`PaperLib.NumericalAnalysis.TimeIntegration.ImplicitTVD` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ImplicitTVD.lean) · 47 public theorems · 7 definitions · 1,109 lines

Unconditional total-variation diminishing (TVD) and maximum-principle theory for implicit incremental finite-difference and finite-volume schemes on `ℤ → ℝ` and on periodic finite grids `Fin N → ℝ` (`[NeZero N]`), together with applications to implicit Rusanov / local Lax–Friedrichs steps and explicit-vs-implicit CFL separation witnesses, proved under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.hasBoundedDiscreteTV_of_hartenImplicitIncremental`, `NumericalAnalysis.discreteTotalVariation_le_of_hartenImplicitIncremental`, `NumericalAnalysis.discreteTotalVariation_le_of_hartenImplicitIncremental_of_bounded`, `NumericalAnalysis.hasBoundedDiscreteTV_of_hartenBackwardEuler`, `NumericalAnalysis.discreteTotalVariation_le_of_hartenBackwardEuler`, `NumericalAnalysis.abs_sub_zero_le_discreteTotalVariation`, `NumericalAnalysis.bddAbove_range_of_hasBoundedDiscreteTV`, `NumericalAnalysis.bddBelow_range_of_hasBoundedDiscreteTV`, `NumericalAnalysis.mem_Icc_of_hartenImplicitIncremental`, `NumericalAnalysis.mem_Icc_of_hartenImplicitIncremental_of_hasBoundedDiscreteTV`: Harten's unconditional implicit incremental TVD theorem (general summable-coefficient and bounded-coefficient forms), pure backward-Euler specialization, and global maximum principles.
- `NumericalAnalysis.IsImplicitConservativeFVStep`, `NumericalAnalysis.isImplicitConservativeFVStep_def`, `NumericalAnalysis.isImplicitConservativeFVStep_iff`, `NumericalAnalysis.hasBoundedDiscreteTV_of_isImplicitConservativeFVStep_rusanovFlux`, `NumericalAnalysis.discreteTotalVariation_le_of_isImplicitConservativeFVStep_rusanovFlux`, `NumericalAnalysis.isImplicitConservativeFVStep_rusanovFlux_bounds`: implicit conservative finite-volume formulation and unconditional TVD and $L^\infty$ bounds for implicit Rusanov / local Lax–Friedrichs schemes for all $\lambda \ge 0$.
- `NumericalAnalysis.periodicNext`, `NumericalAnalysis.periodicPrev`, `NumericalAnalysis.periodicShiftEquiv`, `NumericalAnalysis.periodicTotalVariation`, `NumericalAnalysis.periodicConservativeFVStep`, `NumericalAnalysis.IsPeriodicImplicitConservativeFVStep`, `NumericalAnalysis.periodicTotalVariation_const`, `NumericalAnalysis.periodicTotalVariation_nonneg`, `NumericalAnalysis.periodicTotalVariation_eq_zero_iff_const`, `NumericalAnalysis.periodicTotalVariation_le_of_hartenIncremental`, `NumericalAnalysis.mem_Icc_of_periodicHartenIncremental`, `NumericalAnalysis.periodicTotalVariation_le_of_hartenImplicitIncremental`, `NumericalAnalysis.mem_Icc_of_periodicHartenImplicitIncremental`, `NumericalAnalysis.periodicTotalVariation_le_of_explicitRusanov`, `NumericalAnalysis.periodicConservativeFVStep_rusanovFlux_bounds`, `NumericalAnalysis.periodicTotalVariation_le_of_implicitRusanov`, `NumericalAnalysis.isPeriodicImplicitConservativeFVStep_rusanovFlux_bounds`: periodic finite-grid index shifts, discrete total variation on `Fin N → ℝ`, explicit conditional and implicit unconditional Harten TVD theorems and maximum principles, and Rusanov applications.
- `NumericalAnalysis.periodicTotalVariation_step4`, `NumericalAnalysis.explicitRusanov_not_tvd_and_not_mem_Icc_witness`, `NumericalAnalysis.implicitRusanov_tvd_and_mem_Icc_witness`, `NumericalAnalysis.implicitRusanov_int_step_witness`: concrete periodic and infinite-grid witnesses separating explicit CFL breakdown at $\lambda \alpha > 1$ from unconditional implicit TVD stability.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Gottlieb, Ketcheson & Shu 2011](https://doi.org/10.1142/7498), *Strong Stability Preserving Runge-Kutta and Multistep Time Discretizations*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90136-5), *High resolution schemes for hyperbolic conservation laws*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*


### Runge–Kutta Discretization of Index-2 Hessenberg Differential-Algebraic Equations

`PaperLib.NumericalAnalysis.TimeIntegration.IndexTwoDAE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/IndexTwoDAE.lean) · 43 public theorems · 14 definitions · 1,144 lines

This module develops the discrete theory of implicit Runge–Kutta methods applied to semi-explicit index-2 Hessenberg differential-algebraic equations (DAEs) on `Fin nx → ℝ` and `Fin nz → ℝ`, following Hairer–Lubich–Roche (1989, Chapter 4, Theorems 4.2 and 4.4). It establishes the exact algebraic equivalence between the stage-derivative and eliminated stage formulations for invertible Butcher tableaus, proves the local perturbation theorem exhibiting $\mathcal{O}(\delta + \theta)$ differential sensitivity and $\mathcal{O}(h^{-1})(\delta + \theta)$ algebraic sensitivity, analyzes the complementary oblique normal and tangent projections together with one-step contraction stability when $R(\infty) = 0$, and provides a concrete Backward Euler test problem demonstrating joint non-vacuity and sharpness of the $h^{-1}$ algebraic blowup. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `ButcherTableau.IsIndexTwoDAESolution`: continuous semi-explicit index-2 Hessenberg DAE solution $x'(t) = f(t, x(t), z(t))$, $g(x(t)) = 0$ on $I \subseteq \mathbb{R}$.
- `ButcherTableau.invWeightNorm`: $\ell^1$-norm $\sum_j |b^{-}_j|$ of the inverse weights $b^{-} = b^{\top} A^{-1}$.
- `ButcherTableau.IsDAEStageDerivSolution`, `ButcherTableau.IsDAEStageSolution`, `ButcherTableau.IsPerturbedDAEStageSolution`: stage-derivative, eliminated, and perturbed Runge–Kutta stage systems for index-2 Hessenberg DAEs.
- `ButcherTableau.daeDiffStepUpdate`, `ButcherTableau.daeDiffStepUpdateFromDeriv`, `ButcherTableau.daeAlgStepUpdate`: differential and algebraic Runge–Kutta step updates.
- `ButcherTableau.daeNormalProj`, `ButcherTableau.daeTangentProj`: complementary oblique normal projection $P = K(JK)^{-1}J$ and tangent projection $Q = I - P$.
- `ButcherTableau.testIndexTwoF`, `ButcherTableau.testIndexTwoG`, `ButcherTableau.testIndexTwoJ`, `ButcherTableau.testIndexTwoK`: canonical 2D/1D Hessenberg index-2 test problem and its Jacobians.

**Main results**

- `ButcherTableau.daeAlgStepUpdate_eq_add_sum_sub`, `ButcherTableau.daeAlgStage_eq_iff_stageDeriv`, `ButcherTableau.daeAlgStepUpdate_eq_fromDeriv`, `ButcherTableau.isDAEStageDerivSolution_iff_isDAEStageSolution`, `ButcherTableau.daeDiffStepUpdate_eq_fromDeriv`, `ButcherTableau.daeDiffStepUpdate_eq_sum_invWeights`: algebraic elimination of stage derivatives and $b^{-}$-representation of the differential and algebraic step updates.
- `ButcherTableau.norm_daeStage_sub_le_of_pair`, `ButcherTableau.norm_daeStage_sub_le`, `ButcherTableau.norm_daeDiffStep_sub_le`, `ButcherTableau.norm_daeAlgStep_sub_le`: Hairer–Lubich–Roche Theorem 4.2 stagewise and main-step perturbation bounds.
- `ButcherTableau.daeNormalProj_add_daeTangentProj`, `ButcherTableau.daeNormalProj_mul_self`, `ButcherTableau.daeTangentProj_mul_self`, `ButcherTableau.mul_daeTangentProj_eq_zero`, `ButcherTableau.daeNormalProj_mul_eq_self`, `ButcherTableau.daeTangentProj_mul_eq_zero`, `ButcherTableau.daeNormalProj_mul_daeTangentProj`: algebraic identities for the oblique normal and tangent projections.
- `ButcherTableau.norm_daeDiffStep_sub_le_one_add`: Hairer–Lubich–Roche Theorem 4.4 one-step oblique-projection contraction bound $(1 + \Lambda h)\|\delta\|$ when $R(\infty) = 0$.
- `ButcherTableau.backwardEuler_indexTwoDAE_alg_blowup_sharp`, `ButcherTableau.backwardEuler_indexTwoDAE_nonvacuous`: sharp $h^{-1}$ algebraic sensitivity amplification and joint non-vacuity witness for 1-stage Backward Euler.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Kunkel & Mehrmann 2006](https://doi.org/10.4171/017), *Differential-Algebraic Equations: Analysis and Numerical Solution*


### BDF2, Adams–Bashforth (AB2), and Exponential Integrating-Factor (IF-AB2) Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.IntegratingFactor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/IntegratingFactor.lean) · 33 public theorems · 8 definitions · 350 lines

This module develops multistep time-discretization operators for stiff periodic pseudodifferential and moving-interface equations:

- Second-order backward differentiation formula (BDF2) discrete derivative and modified Helmholtz reformulation with parameter $c(\tau) = \sqrt{3/(2\tau)}$.
- Second-order Adams–Bashforth (AB2) explicit step and midpoint extrapolation with quadratic polynomial exactness and truncation error identity.
- Trapezoidal exponential integrating-factor Adams–Bashforth (IF-AB2) propagators $e_k^{(p)}(\lambda, \tau, L^n, L^{n+1})$ and $e_k^{(p)}(\lambda, \tau, L^{n-1}, L^n, L^{n+1})$ with multiplicative semigroup factorization, zero-mode reduction, and unconditional modal contraction (A-stability).

**Main declarations**

- `bdf2Derivative`, `bdf2HelmholtzRhs`, `bdf2HelmholtzParam`, `ab2Step`, `ab2HalfStepExtrapolation`, `expIntFactorStep`, `expIntFactorTwoStep`, `ifAb2Step`: BDF2, AB2, and trapezoidal IF-AB2 time-stepping operators.
- `bdf2_eq_iff_helmholtz`, `bdf2Derivative_quadratic_exact`, `ab2Step_quadratic_exact`, `ab2HalfStepExtrapolation_quadratic_error`, `expIntFactorTwoStep_eq_mul`, `ifAb2Step_eq_factored`, `expIntFactorStep_zero_mode`, `ifAb2Step_zero_mode`, `expIntFactorStep_pos`, `expIntFactorStep_le_one`, `expIntFactorStep_lt_one`, `norm_ifAb2Step_homogeneous_le`: modified Helmholtz reformulation, quadratic exactness, semigroup factorization, and unconditional A-stability.

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Cox & Matthews 2002](https://doi.org/10.1006/jcph.2002.6995), *Exponential Time Differencing for Stiff Systems*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Jet-Prolongation DAEs, Determinant Invariance, and Structural Amenability

`PaperLib.NumericalAnalysis.TimeIntegration.JetDAE` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/JetDAE.lean) · 79 public theorems · 16 definitions · 1,003 lines

Analytic and structural theory of nonlinear differential-algebraic equation (DAE) systems in infinite-jet form `F i t X = 0` over any nontrivially normed field `𝕜` and finite index type `ι`. Connects signature bounds to Pryce's system Jacobian `systemJacobian F c d t X`, establishes Nedialkov–Pryce determinant invariance across tight offset pairs, proves the trajectory chain rule and Griewank's partial-derivative shift identity for `totalJetDeriv`, and proves invariance of the system Jacobian and preservation of `S`-amenability under single-row, multi-row, and stagewise DAE differentiation.

**Main definitions**

- `NumericalAnalysis.jetProlong`, `NumericalAnalysis.IsJetDAESolutionOn`, `NumericalAnalysis.IsJetDAESolutionNear`: infinite jet prolongation and global/local DAE trajectories.
- `NumericalAnalysis.updateJet`, `NumericalAnalysis.partialJet`: coordinate jet updates and partial jet derivatives.
- `NumericalAnalysis.HasOrderBound`, `NumericalAnalysis.HasSignatureBound`, `NumericalAnalysis.systemJacobian`: order bounds, signature bounds, and Pryce's system Jacobian.
- `NumericalAnalysis.totalJetDeriv`, `NumericalAnalysis.diffRowDAE`, `NumericalAnalysis.diffMultiDAE`, `NumericalAnalysis.sssStageEquation`: formal total jet derivative, row/multi-row DAE differentiation, and Pryce's stage equations.
- `NumericalAnalysis.IsSAmenableWith`, `NumericalAnalysis.IsSAmenableAt`: structural (`S`-)amenability at a jet point.
- `NumericalAnalysis.daeIndexOneJet`, `NumericalAnalysis.daeCancelledJet`: concrete `Fin 2` real DAE examples illustrating index-1 amenability and numerical Jacobian cancellation.

**Main results**

- `NumericalAnalysis.HasSignatureBound.exists_hasOrderBound`, `NumericalAnalysis.HasSignatureBound.partialJet_eq_zero_of_lt`, `NumericalAnalysis.systemJacobian_eq_zero_of_lt`, `NumericalAnalysis.systemJacobian_eq_partialJet_of_eq`: uniform order bounds and signature control of Jacobian entries.
- `NumericalAnalysis.det_systemJacobian_eq_zero_of_not_isTightOffsets`, `NumericalAnalysis.det_systemJacobian_eq_of_isTightOffsets`, `NumericalAnalysis.isTightOffsets_of_det_systemJacobian_ne_zero`: Nedialkov–Pryce determinant invariance across tight offset pairs.
- `NumericalAnalysis.totalJetDeriv_eq_sum_range`, `NumericalAnalysis.deriv_jetProlong_comp_eq_totalJetDeriv`, `NumericalAnalysis.IsJetDAESolutionNear.diffRowDAE`: finite-order truncation, trajectory chain rule, and preservation of smooth local solutions under row differentiation.
- `NumericalAnalysis.totalJetDeriv_updateJet_succ`, `NumericalAnalysis.partialJet_totalJetDeriv_succ`, `NumericalAnalysis.totalJetDeriv_updateJet_of_gt`, `NumericalAnalysis.totalJetDeriv_updateJet_of_indep`, `NumericalAnalysis.HasOrderBound.totalJetDeriv`: Griewank's affine dependence and partial-derivative shift identities.
- `NumericalAnalysis.HasSignatureBound.diffRowDAE`, `NumericalAnalysis.HasSignatureBound.diffMultiDAE`, `NumericalAnalysis.systemJacobian_diffRowDAE_sub_one`, `NumericalAnalysis.systemJacobian_diffRowDAE_shift`, `NumericalAnalysis.systemJacobian_diffMultiDAE`, `NumericalAnalysis.systemJacobian_diffMultiDAE_toNat`, `NumericalAnalysis.partialJet_sssStageEquation`: signature-bound preservation and system Jacobian invariance under differentiation and stage formation.
- `NumericalAnalysis.isSAmenableAt_iff_exists_isCanonicalOffsets`, `NumericalAnalysis.isSAmenableAt_iff_exists_isNormalizedOffsets`, `NumericalAnalysis.IsSAmenableAt.diffRowDAE`, `NumericalAnalysis.IsSAmenableWith.diffMultiDAE`, `NumericalAnalysis.IsSAmenableAt.diffMultiDAE`, `NumericalAnalysis.exists_jetDAE_witnesses`: equivalences, unconditional preservation of structural amenability, and concrete `Fin 2` examples.

**Sources**: [Kunkel & Mehrmann 2006](https://doi.org/10.4171/017), *Differential-Algebraic Equations: Analysis and Numerical Solution*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Pryce 2001](https://doi.org/10.1023/a:1021998624799), *A Simple Structural Analysis Method for DAEs*


### Kahan–Hirota–Kimura Discretization of Quadratic Vector Fields

`PaperLib.NumericalAnalysis.TimeIntegration.KahanDiscretization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/KahanDiscretization.lean) · 117 public theorems · 17 definitions · 1,036 lines

Flags: 1 formalization caveat

This module develops quadratic vector fields on modules (with symmetric bilinear quadratic part), their $R$-module structure and canonical correspondence with Mathlib's `QuadraticMap`, the Kahan–Hirota–Kimura (KHK) symmetric bilinear discretization operator, linear and affine equivariance of Kahan steps, explicit birational forward and backward time-step inversion, Fréchet differentiability and the closed-form Jacobian of the KHK map over complete nontrivially normed fields, and a coupled two-dimensional birational step instantiation.

**Main declarations**

- `QuadraticVectorField`, `QuadraticVectorField.toQuadraticMap`, `QuadraticVectorField.ofQuadraticMap`, `QuadraticVectorField.eval`, `QuadraticVectorField.jacobian`, `QuadraticVectorField.mapLinearEquiv`, `QuadraticVectorField.affineTransform`
- `QuadraticVectorField.kahanRHS`, `QuadraticVectorField.polarize`, `QuadraticVectorField.IsKahanStep`, `QuadraticVectorField.kahanOp`, `QuadraticVectorField.jacobianMatrix`, `QuadraticVectorField.kahanMatrix`, `QuadraticVectorField.kahanMap`, `QuadraticVectorField.kahanMapJacobian`
- `QuadraticVectorField.kahanMap_neg_kahanMap`, `QuadraticVectorField.hasFDerivAt_eval`, `QuadraticVectorField.hasFDerivAt_kahanMap`, `QuadraticVectorField.twoDimKahanField`, `QuadraticVectorField.kahanMap_neg_kahanMap_twoDimKahanField`

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Celledoni, McLachlan, Owren & Quispel 2012](https://doi.org/10.1088/1751-8113/46/2/025201), *Geometric properties of Kahan's method*


### Kutta's Fourth-Order Three-Eighths Runge–Kutta Method and Simpson's Three-Eighths Rule

`PaperLib.NumericalAnalysis.TimeIntegration.KuttaThreeEighths` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/KuttaThreeEighths.lean) · 49 public theorems · 8 definitions · 821 lines

Closed 4-point Newton–Cotes (`Simpson 3/8`) unit quadrature on real Banach spaces alongside Kutta's (1901) 4-stage fourth-order `3/8`-rule explicit Runge–Kutta tableau and its fifth-order Banach-space local truncation error under standard Lean axioms:

1. **Simpson `3/8` quadrature (`namespace Quadrature`)**: explicit weights of `closedNewtonCotesRule 3`, positivity, unit weight norm, non-exactness at degree `4`, and the `M₄ / 12 * h ^ 5` Bochner-integral remainder bound.
2. **Kutta's `3/8`-rule tableau and step (`namespace ButcherTableau`)**: explicit tableau `kuttaThreeEighths`, order-4 rooted-tree conditions (`IsOrderFour`), closed-form stages and step, equivalence with `explicitStepNonauto` and `explicitStep`, Dahlquist polynomial, quadrature reduction, and one-step Lipschitz stability.
3. **Fifth-order Banach-space local error (`namespace ButcherTableau`)**: `O(h ^ 5)` discrepancy between stage increment and Simpson `3/8` quadrature along `y'(t) = f(t, y(t))` for `C^4` vector fields, full `O(h ^ 5)` local truncation error, and non-exactness on `y' = y`.

**Main declarations**

- `Quadrature.closedNewtonCotesRule_three`, `Quadrature.norm_simpsonThreeEighths_sub_integral_le`
- `ButcherTableau.kuttaThreeEighths`, `ButcherTableau.kuttaThreeEighths_isOrderFour`, `ButcherTableau.kuttaThreeEighthsStep`, `ButcherTableau.norm_kuttaThreeEighthsStep_sub_le`
- `ButcherTableau.exists_kuttaThreeEighths_stage_quad_diff_le`, `ButcherTableau.exists_kuttaThreeEighthsStep_local_error_le`, `ButcherTableau.kuttaThreeEighthsStep_exp_error_ne_zero`

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Exact-Flow Lady Windermere's Fan and Global Error Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.LadyWindermere` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/LadyWindermere.lean) · 19 public theorems · 0 definitions · 489 lines

Under standard Lean axioms, global error propagation along an exact evolution semigroup via Lady Windermere's fan, specialized to autonomous Banach-space differential equations generated by globally Lipschitz vector fields (`TauCeti.flowOfLipschitz`). Whereas numerical-flow stability estimates require the discrete step map itself to have a Lipschitz increment, the exact-flow telescoping decomposition transports local consistency defects evaluated along an arbitrary discrete trajectory `y : ℕ → E` through the Lipschitz constant of the exact flow. This applies directly to splitting, projection, and multistage schemes whose numerical step maps need not be globally Lipschitz.

**Main declarations**

- `NumericalAnalysis.monotone_gronwallEnvelope`, `NumericalAnalysis.gronwallEnvelope_mono_left`, `NumericalAnalysis.mul_sum_exp_zero_eq_gronwallEnvelope`, `NumericalAnalysis.mul_sum_exp_le_gronwallEnvelope`: monotonicity of `gronwallEnvelope` on `[0, ∞)` and majorization of weighted discrete exponential sums by `gronwallEnvelope`.
- `NumericalAnalysis.norm_succ_sub_semigroup_le`, `NumericalAnalysis.norm_sub_semigroup_le_exp_sum`, `NumericalAnalysis.norm_sub_semigroup_le_gronwallEnvelope`, `NumericalAnalysis.norm_sub_semigroup_le_horizon`, `NumericalAnalysis.norm_sub_semigroup_pow_le_gronwallEnvelope`: one-step error transport, exact Lady Windermere exponential telescoping sum, uniform and horizon-uniform local defect bounds, and order-`p` global convergence bound for an abstract exact flow `φ : ℝ → E → E`.
- `NumericalAnalysis.norm_flowOfLipschitz_sub_le`, `NumericalAnalysis.norm_sub_flowOfLipschitz_le_exp_sum`, `NumericalAnalysis.norm_sub_flowOfLipschitz_le_gronwallEnvelope`, `NumericalAnalysis.norm_sub_flowOfLipschitz_pow_le_gronwallEnvelope`, `NumericalAnalysis.norm_sub_flowOfLipschitz_le_horizon`: specialization of the exact-flow Lady Windermere bounds to `TauCeti.flowOfLipschitz`, including multi-source local defect bounds over a compact time horizon `[0, T]`.
- `NumericalAnalysis.norm_drift_succ_sub_flowOfLipschitz_zero`, `NumericalAnalysis.norm_drift_sub_flowOfLipschitz_zero`, `NumericalAnalysis.lt_norm_drift_sub_flowOfLipschitz_zero`, `NumericalAnalysis.exists_lt_norm_sub_flowOfLipschitz_zero`, `NumericalAnalysis.exists_unit_step_lt_norm_sub_flowOfLipschitz_zero`: exactness and sharpness witnesses on constant-drift trajectories for the zero vector field, proving that the `gronwallEnvelope 0 (n * h) = n * h` factor on `ϑ / h` cannot be replaced by `1`.
- Following Hairer, Nørsett & Wanner, *Solving Ordinary Differential Equations I: Nonstiff Problems*, 2nd ed., Springer, 1993, Section II.3:
- `\label{lem:na-lady-windermere-gronwall}`: `monotone_gronwallEnvelope`, `gronwallEnvelope_mono_left`, `mul_sum_exp_zero_eq_gronwallEnvelope`, `mul_sum_exp_le_gronwallEnvelope`.
- `\label{thm:na-lady-windermere-semigroup}`: `norm_succ_sub_semigroup_le`, `norm_sub_semigroup_le_exp_sum`, `norm_sub_semigroup_le_gronwallEnvelope`, `norm_sub_semigroup_le_horizon`, `norm_sub_semigroup_pow_le_gronwallEnvelope`.
- `\label{thm:na-lady-windermere-flow}`: `norm_flowOfLipschitz_sub_le`, `norm_sub_flowOfLipschitz_le_exp_sum`, `norm_sub_flowOfLipschitz_le_gronwallEnvelope`, `norm_sub_flowOfLipschitz_pow_le_gronwallEnvelope`, `norm_sub_flowOfLipschitz_le_horizon`.
- `\label{prop:na-lady-windermere-sharpness}`: `norm_drift_succ_sub_flowOfLipschitz_zero`, `norm_drift_sub_flowOfLipschitz_zero`, `lt_norm_drift_sub_flowOfLipschitz_zero`, `exists_lt_norm_sub_flowOfLipschitz_zero`, `exists_unit_step_lt_norm_sub_flowOfLipschitz_zero`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*


### Geometric Lie-Group Integrators: `dexp⁻¹` Truncations, Permanence, and Magnus Quadratures

`PaperLib.NumericalAnalysis.TimeIntegration.LieGroupIntegrators` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/LieGroupIntegrators.lean) · 38 public theorems · 10 definitions · 1,232 lines

Numerical time-integration theory for differential equations `Y'(t) = A(t) * Y(t)` evolving on the units `Rˣ` of a normed real algebra `R` (or a matrix Lie group `G ≤ GL(n, ℝ)`), and on a state manifold or set `N` acted on by `Rˣ`:

- Finite-order Bernoulli truncations `dexpInvTrunc` of `LieGroup.magnusDexpInv`, unconditionally preserving arbitrary real Lie subalgebras without topological closedness, together with geometric truncation error bounds on `‖x‖ ≤ r < π`.
- Right-incremental exponential propagators `lieGroupExpStep`, `lieGroupExpRollout`, and `lieGroupActionRollout`, proving unconditional closed-subgroup permanence via `TauCeti.Lie.unitsLieAlgebraLieEquiv_symm_mem_lieSubalgebraOfSubgroup_iff` as well as orbit and invariant preservation under any left group action.
- Blanes–Casas–Ros second-order midpoint Magnus (`magnus2Gen`, `magnus2Step`) and fourth-order Magnus (`magnus4Gen`, `magnus4Step`) integrators, closed Lie-subalgebra invariance, $O(h^3)$ one-step local truncation error, and $O(h^2)$ global convergence against `LieGroup.dysonSeries`.

**Main declarations**

- `NumericalAnalysis.dexpInvTrunc`, `NumericalAnalysis.dexpInvTrunc_mem`, `NumericalAnalysis.norm_magnusDexpInv_sub_dexpInvTrunc_le`: truncated inverse differential exponential, arbitrary Lie-subalgebra invariance, and geometric truncation remainder estimate.
- `NumericalAnalysis.lieGroupExpStep`, `NumericalAnalysis.lieGroupExpUnitStep`, `NumericalAnalysis.lieGroupExpRollout`, `NumericalAnalysis.lieGroupActionRollout`, `NumericalAnalysis.lieGroupExpRollout_mem_of_mem_lieSubalgebra`, `NumericalAnalysis.lieGroupActionRollout_invariant`: right-incremental exponential propagators, closed Lie-subgroup permanence, and group-orbit / invariant preservation.
- `NumericalAnalysis.magnus2Gen`, `NumericalAnalysis.magnus4Gen`, `NumericalAnalysis.magnus2Step`, `NumericalAnalysis.magnus4Step`, `NumericalAnalysis.magnus2Gen_mem`, `NumericalAnalysis.magnus4Gen_mem_of_isClosed`, `NumericalAnalysis.norm_magnus2Step_local_le`, `NumericalAnalysis.norm_magnus2Rollout_sub_dysonSeries_le`: Blanes–Casas–Ros second- and fourth-order Magnus schemes, closed-subalgebra invariance, local defect $O(h^3)$, and global convergence $O(h^2)$.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Iserles, Munthe-Kaas, Nørsett & Zanna 2000](https://doi.org/10.1017/s0962492900002154), *Lie-group methods*; [Munthe-Kaas 1999](https://doi.org/10.1016/s0168-9274(98)00030-0), *High order Runge-Kutta methods on manifolds*; [Iserles & Nørsett 1999](https://doi.org/10.1098/rsta.1999.0362), *On the solution of linear differential equations in Lie groups*; [Blanes, Casas, Oteo & Ros 2008](https://doi.org/10.1016/j.physrep.2008.11.001), *The Magnus expansion and some of its applications*


### Three-Way Power-Boundedness Equivalence on $\mathrm{SL}_2(\mathbb{R})$

`PaperLib.NumericalAnalysis.TimeIntegration.LinearStabilityThreshold.PowerBounded` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/LinearStabilityThreshold/PowerBounded.lean) · 13 public theorems · 4 definitions · 534 lines

Developed under standard Lean axioms, spectral and geometric stability characterization for $2 \times 2$ real matrices of unit determinant, following Blanes, Casas, and Murua:

1. Entrywise and operator-norm power-boundedness `IsPowerBoundedMatrix` along matrix powers $A^n$.
2. Trichotomy on $\mathrm{SL}_2(\mathbb{R})$: $A$ is power-bounded if and only if $|\mathrm{tr}(A)/2| < 1$ or $A = \pm I_2$, proved via the Chebyshev trace recurrence and nilpotent Jordan normal form at $|\mathrm{tr}(A)/2| = 1$.
3. Equivalence between power-boundedness, complex diagonalizability with unit-modulus eigenvalues (`IsDiagModulusOneComplex`), and real similarity to the planar rotation matrix at angle $\arccos(\mathrm{tr}(A)/2)$ (`IsSimilarToRotationArccos`).

**Main declarations**

- `NumericalAnalysis.IsPowerBoundedMatrix`, `NumericalAnalysis.isPowerBoundedMatrix_iff_opNorm_le`: uniform boundedness of matrix powers $A^n$ ($n \in \mathbb{N}$).
- `NumericalAnalysis.IsDiagModulusOneComplex`, `NumericalAnalysis.rotationMatrix2`, `NumericalAnalysis.IsSimilarToRotationArccos`: complex unit-modulus diagonalizability and real arccos-rotation similarity.
- `NumericalAnalysis.isPowerBoundedMatrix_iff_abs_lt_one_or`, `NumericalAnalysis.isPowerBoundedMatrix_iff_isSimilarToRotationArccos`, `NumericalAnalysis.isPowerBoundedMatrix_iff_isDiagModulusOneComplex`: three-way stability equivalence on $\mathrm{SL}_2(\mathbb{R})$.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Blanes, Casas & Murua 2008](https://doi.org/10.48550/arxiv.0812.0377), *Splitting and composition methods in the numerical integration of differential equations*; [Blanes, Casas & Sanz-Serna 2014](https://doi.org/10.1137/130932740), *Numerical Integrators for the Hybrid Monte Carlo Method*


### Linear Stability Thresholds of Self-Adjoint Splitting and Force-Gradient Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.LinearStabilityThreshold.RootMultiplicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/LinearStabilityThreshold/RootMultiplicity.lean) · 39 public theorems · 6 definitions · 1,138 lines

Flags: 2 formalization caveats

Developed under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module establishes the algebraic and spectral theory of linear stability thresholds for self-adjoint splitting and force-gradient time integrators applied to the scalar harmonic oscillator $y'' = -\omega^2 y$, uniting `PaperLib.NumericalAnalysis.TimeIntegration.LinearStabilityThreshold.TransferMatrix` and `PaperLib.NumericalAnalysis.TimeIntegration.LinearStabilityThreshold.PowerBounded` with the Blanes–Casas–Murua root-multiplicity characterization and exact sharpness witnesses:

1. Stability threshold $z_*$ (`stabilityThreshold`) and polynomial stability bound $z^*$ (`polyStabilityBound`), with the universal inequality $z_* \le z^*$ for all self-adjoint stage lists (`stabilityThreshold_le_polyStabilityBound`).
2. Local extremum parity lemma (`even_rootMultiplicity_of_nonpos_nhds`) for real polynomials.
3. Exact characterization of $z_*$ via the interior roots of $\mathfrak{p}(z)^2 - 1$ of even multiplicity (`violatingEvenRoots`, `mem_violatingEvenRoots_iff`, `stabilityThreshold_eq_polyStabilityBound_of_forall_even_root_zero`, `stabilityThreshold_eq_min_violating_even_root`, `stabilityThreshold_eq_sInf_violatingEvenRoots`).
4. Explicit benchmark and sharpness stage-triple witnesses (`strangBABTriples`, `doubleStrangTriples`, `jordanDefectTriples`).

**Main definitions**

- `NumericalAnalysis.stabilityThreshold`: supremum of $z_0 \ge 0$ on which $K(z)$ is power-bounded over $[0, z_0)$.
- `NumericalAnalysis.polyStabilityBound`: supremum of $z_0 \ge 0$ on which $|p(z)| \le 1$ over $[0, z_0)$.
- `NumericalAnalysis.violatingEvenRoots`: interior roots of $\mathfrak{p}(z)^2 - 1$ in $(0, z^*)$ of even multiplicity at which $(K_{01}(z), K_{10}(z)) \ne (0, 0)$.
- `NumericalAnalysis.strangBABTriples`: two-stage Strang $\mathrm{BAB}$ scheme with $z_* = z^* = 2$.
- `NumericalAnalysis.doubleStrangTriples`: three-stage double-Strang scheme with benign interior even-multiplicity root $z_1 = 2\sqrt{2} \in (0, 4)$ and $z_* = z^* = 4$.
- `NumericalAnalysis.jordanDefectTriples`: three-stage force-gradient scheme with Jordan-defective interior even-multiplicity root $z_1 = 2$ and strict gap $z_* = 2 < \sqrt{2 + 2\sqrt{5}} = z^*$.

**Main results**

- `NumericalAnalysis.stabilityThreshold_le_polyStabilityBound`: universal inequality $z_* \le z^*$.
- `NumericalAnalysis.even_rootMultiplicity_of_nonpos_nhds`: even root multiplicity at local nonpositive extrema of real polynomials.
- `NumericalAnalysis.stabilityThreshold_eq_polyStabilityBound_of_forall_even_root_zero`: optimality criterion $z_* = z^*$ when all interior even-multiplicity roots have vanishing off-diagonal transfer entries.
- `NumericalAnalysis.stabilityThreshold_eq_min_violating_even_root`, `NumericalAnalysis.stabilityThreshold_eq_sInf_violatingEvenRoots`: defect formula equating $z_*$ to the smallest violating interior even-multiplicity root.
- `NumericalAnalysis.stabilityThreshold_strangBABTriples`, `NumericalAnalysis.doubleStrangTriples_benign_even_root`, `NumericalAnalysis.stabilityThreshold_doubleStrangTriples`, `NumericalAnalysis.jordanDefectTriples_two_mem_violatingEvenRoots`, `NumericalAnalysis.stabilityThreshold_jordanDefectTriples`, `NumericalAnalysis.not_isPowerBoundedMatrix_jordanDefectTriples_at_two`: exact values and Jordan-defect separation on the three canonical stage-triple witnesses.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Blanes, Casas & Murua 2008](https://doi.org/10.48550/arxiv.0812.0377), *Splitting and composition methods in the numerical integration of differential equations*; [Blanes, Casas & Sanz-Serna 2014](https://doi.org/10.1137/130932740), *Numerical Integrators for the Hybrid Monte Carlo Method*; [Chin 1997](https://doi.org/10.1016/s0375-9601(97)00003-0), *Symplectic integrators from composite operator factorizations*


### Polynomial Transfer Matrices of Multi-Stage Splitting and Force-Gradient Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.LinearStabilityThreshold.TransferMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/LinearStabilityThreshold/TransferMatrix.lean) · 64 public theorems · 12 definitions · 1,071 lines

Developed under standard Lean axioms, algebraic and parity theory of $2 \times 2$ polynomial transfer matrices for multi-stage splitting and force-gradient time integrators applied to the scalar harmonic oscillator $y'' = -\omega^2 y$: stage-matrix factorization, symplectic unit-determinant invariant, reflection conjugation, consistency, velocity- and position-symmetric palindromic structures, diagonal equality, degree bounds, and fourth-order Taylor asymptotics.

**Main declarations**

- `NumericalAnalysis.stabilityPosMatPoly`, `NumericalAnalysis.stabilityFGMatPoly`, `NumericalAnalysis.stabilityStageMatPoly`, `NumericalAnalysis.stabilityMatrixPoly`, `NumericalAnalysis.stabilityMatrix`, `NumericalAnalysis.stabilityPoly`, `NumericalAnalysis.reflectSignMatrix`: polynomial and real transfer matrices, half-trace stability polynomial, and phase-space reflection matrix $\mathrm{diag}(1, -1)$.
- `NumericalAnalysis.det_stabilityMatrixPoly`, `NumericalAnalysis.det_stabilityMatrix`, `NumericalAnalysis.conj_stabilityMatrix_neg`: unit-determinant and reflection-conjugation invariants.
- `NumericalAnalysis.IsConsistentStageTriples`, `NumericalAnalysis.IsVelocitySymmetricTriples`, `NumericalAnalysis.IsPositionSymmetricTriples`, `NumericalAnalysis.IsSelfAdjointStageTriples`, `NumericalAnalysis.stabilityMatrixPoly_diag_eq`, `NumericalAnalysis.stabilityPoly_comp_neg_X`, `NumericalAnalysis.natDegree_stabilityPoly_le`, `NumericalAnalysis.stabilityPoly_sub_quadratic_isBigO`: consistency, self-adjointness, diagonal equality, parity, degree bounds, and fourth-order consistency expansion.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Blanes, Casas & Murua 2008](https://doi.org/10.48550/arxiv.0812.0377), *Splitting and composition methods in the numerical integration of differential equations*; [Chin 1997](https://doi.org/10.1016/s0375-9601(97)00003-0), *Symplectic integrators from composite operator factorizations*; [Omelyan, Mryglod & Folk 2002](https://doi.org/10.1103/physreve.66.026701), *Construction of high-order force-gradient algorithms for integration of motion in classical and quantum systems*; [McLachlan & Quispel 2002](https://doi.org/10.1017/s0962492902000053), *Splitting methods*


### Lobatto IIIC Runge–Kutta Methods

`PaperLib.NumericalAnalysis.TimeIntegration.LobattoIIIC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/LobattoIIIC.lean) · 55 public theorems · 2 definitions · 601 lines

Exact algebraic, order, invertibility, and stability properties of the canonical 2-stage (second-order) and 3-stage (fourth-order) Lobatto IIIC implicit Runge–Kutta Butcher tableaus (`ButcherTableau.lobattoIIICTwoTableau` and `ButcherTableau.lobattoIIICThreeTableau`), including node consistency, stiff accuracy, determinant and explicit inverse formulas, sharp quadrature order $B(2)$ / $B(4)$ and stage order $C(1)$ / $C(2)$, classical order 2 / 4, rank-one algebraic stability, $A$-stability, and $L$-stability.

**Main declarations**

- `ButcherTableau.lobattoIIICTwoTableau`: 2-stage, 2nd-order Lobatto IIIC Butcher tableau with nodes `![0, 1]`, weights `![1 / 2, 1 / 2]`, and invertible coefficient matrix.
- `ButcherTableau.lobattoIIICTwoTableau_det`, `ButcherTableau.isUnit_lobattoIIICTwoTableau_matrix`, `ButcherTableau.inv_lobattoIIICTwoTableau_matrix`, `ButcherTableau.lobattoIIICTwoTableau_isNodeConsistent`, `ButcherTableau.lobattoIIICTwoTableau_isStifflyAccurate`, `ButcherTableau.lobattoIIICTwoTableau_hasQuadratureOrder_two`, `ButcherTableau.not_lobattoIIICTwoTableau_hasQuadratureOrder_three`, `ButcherTableau.lobattoIIICTwoTableau_hasStageOrder_one`, `ButcherTableau.not_lobattoIIICTwoTableau_hasStageOrder_two`, `ButcherTableau.lobattoIIICTwoTableau_isOrderTwo`, `ButcherTableau.not_lobattoIIICTwoTableau_isOrderThree`, `ButcherTableau.lobattoIIICTwoTableau_burrageButcher_quad`, `ButcherTableau.lobattoIIICTwoTableau_isAlgebraicallyStable`, `ButcherTableau.lobattoIIICTwoTableau_stabilityFunction`, `ButcherTableau.lobattoIIICTwoTableau_isAStable`, `ButcherTableau.lobattoIIICTwoTableau_isLStable`.
- `ButcherTableau.lobattoIIICThreeTableau`: 3-stage, 4th-order Lobatto IIIC Butcher tableau with nodes `![0, 1 / 2, 1]`, weights `![1 / 6, 2 / 3, 1 / 6]`, and invertible coefficient matrix.
- `ButcherTableau.lobattoIIICThreeTableau_det`, `ButcherTableau.isUnit_lobattoIIICThreeTableau_matrix`, `ButcherTableau.inv_lobattoIIICThreeTableau_matrix`, `ButcherTableau.lobattoIIICThreeTableau_isNodeConsistent`, `ButcherTableau.lobattoIIICThreeTableau_isStifflyAccurate`, `ButcherTableau.lobattoIIICThreeTableau_hasQuadratureOrder_four`, `ButcherTableau.not_lobattoIIICThreeTableau_hasQuadratureOrder_five`, `ButcherTableau.lobattoIIICThreeTableau_hasStageOrder_two`, `ButcherTableau.not_lobattoIIICThreeTableau_hasStageOrder_three`, `ButcherTableau.lobattoIIICThreeTableau_isOrderFour`, `ButcherTableau.lobattoIIICThreeTableau_burrageButcher_quad`, `ButcherTableau.lobattoIIICThreeTableau_isAlgebraicallyStable`, `ButcherTableau.lobattoIIICThreeTableau_stabilityFunction`, `ButcherTableau.lobattoIIICThreeTableau_isAStable`, `ButcherTableau.lobattoIIICThreeTableau_isLStable`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Burrage & Butcher 1979](https://doi.org/10.1137/0716004), *Stability Criteria for Implicit Runge–Kutta Methods*


### Open-Domain Discrete Gradients on Euclidean Spaces

`PaperLib.NumericalAnalysis.TimeIntegration.LocalDiscreteGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/LocalDiscreteGradient.lean) · 13 public theorems · 1 definitions · 645 lines

Localization of discrete gradients and skew-gradient energy preservation to open subsets $\Omega \subseteq \mathbb{R}^n$ (`Fin n → ℝ`), together with verification that the averaged vector field, Gonzalez midpoint, and Itoh–Abe coordinate increment constructions are valid discrete gradients on open convex domains (and open hyperrectangles for Itoh–Abe) whenever $H \in C^1(\Omega)$, even when $H$ fails to be differentiable on $\partial\Omega$.

**Public declarations** (extracted from source; the module docstring lists none)

`IsDiscreteGradientOn`, `isDiscreteGradientOn_def`, `isDiscreteGradientOn_iff`, `IsDiscreteGradientOn.continuousOn`, `IsDiscreteGradientOn.meanValue`, `IsDiscreteGradientOn.consistent`, `IsDiscreteGradientOn.mono`, `isDiscreteGradientOn_univ_iff`, `IsDiscreteGradient.isDiscreteGradientOn`, `discreteSkewGradientStep_preserves_hamiltonian_on`, `isDiscreteGradientOn_avgDiscreteGradient`, `isDiscreteGradientOn_midpointDiscreteGradient`, `isDiscreteGradientOn_coordDiscreteGradient`, `exists_isDiscreteGradientOn_not_global`

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [McLachlan, Quispel & Robidoux 1999](https://doi.org/10.1098/rsta.1999.0363), *Geometric integration using discrete gradients*


### Three-Level Multigrid Reduction in Time (F-MGRIT)

`PaperLib.NumericalAnalysis.TimeIntegration.MGRIT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MGRIT.lean) · 127 public theorems · 34 definitions · 1,461 lines

Scalar interlevel discrepancy and contraction theory for exponential-Euler and implicit-Euler temporal propagators, together with normed-space three-level affine full approximation scheme (FAS) multigrid reduction in time with F-relaxation (F-MGRIT), coupled error recursions, fixed-point consistency, exact finite-step grid termination, strict lower-triangular nilpotency of the error-propagation operator, and abstract scalar modal one-step contraction.

**Main declarations**

- `NumericalAnalysis.MGRIT.expEulerFactor`, `NumericalAnalysis.MGRIT.implEulerFactor`, `NumericalAnalysis.MGRIT.alpha`, `NumericalAnalysis.MGRIT.theta`, `NumericalAnalysis.MGRIT.contractionFactor`, `NumericalAnalysis.MGRIT.universalRate`, `NumericalAnalysis.MGRIT.initConst`: scalar exponential-Euler / implicit-Euler modal propagation factors, normalized interlevel discrepancies, universal contraction constant $q_\ast = 2 e^{-1} + e^{-2} < 1$, and initialization constant $C_{\mathrm{init}} = 4$.
- `NumericalAnalysis.MGRIT.alpha_le_min`, `NumericalAnalysis.MGRIT.theta_le_min`, `NumericalAnalysis.MGRIT.theta_le_alpha`, `NumericalAnalysis.MGRIT.contractionFactor_le_universalRate`, `NumericalAnalysis.MGRIT.contractionFactor_le_universalRate_mul_min`, `NumericalAnalysis.MGRIT.min_mul_min_pow_le`, `NumericalAnalysis.MGRIT.mul_exp_neg_two_mul_le`, `NumericalAnalysis.MGRIT.div_one_add_mul_sq_le`, `NumericalAnalysis.MGRIT.initKernelSum_le`: sharp uniform and frequency-dependent interlevel factor bounds, coarsening-robust exponent interpolation, noise-integrability bounds, and deterministic initialization kernel sum bound.
- `NumericalAnalysis.MGRIT.fineStep`, `NumericalAnalysis.MGRIT.midStep`, `NumericalAnalysis.MGRIT.coarseStep`, `NumericalAnalysis.MGRIT.tau1`, `NumericalAnalysis.MGRIT.psi1`, `NumericalAnalysis.MGRIT.comp1`, `NumericalAnalysis.MGRIT.restrict`, `NumericalAnalysis.MGRIT.prolong`, `NumericalAnalysis.MGRIT.tau2`, `NumericalAnalysis.MGRIT.coarseSolve`, `NumericalAnalysis.MGRIT.fRelax`, `NumericalAnalysis.MGRIT.outerStep`, `NumericalAnalysis.MGRIT.initSeq`, `NumericalAnalysis.MGRIT.iterate`, `NumericalAnalysis.MGRIT.refSeq`, `NumericalAnalysis.MGRIT.error`, `NumericalAnalysis.MGRIT.auxIterate`, `NumericalAnalysis.MGRIT.auxError`, `NumericalAnalysis.MGRIT.coarseDev`: general normed-space three-level affine F-MGRIT operators, iterates, reference trajectory, and coupled error sequences.
- `NumericalAnalysis.MGRIT.eq_refSeq_of_outerStep_eq`, `NumericalAnalysis.MGRIT.auxError_succ`, `NumericalAnalysis.MGRIT.coarseDev_succ`, `NumericalAnalysis.MGRIT.error_succ_block`, `NumericalAnalysis.MGRIT.error_succ_cpoint`, `NumericalAnalysis.MGRIT.error_eq_zero_of_le`, `NumericalAnalysis.MGRIT.iterate_eq_refSeq_of_le`, `NumericalAnalysis.MGRIT.errorStepSeq`, `NumericalAnalysis.MGRIT.errorOp`, `NumericalAnalysis.MGRIT.errorOp_apply_errorVec`, `NumericalAnalysis.MGRIT.errorOp_strictLowerTriangular`, `NumericalAnalysis.MGRIT.errorOp_pow_eq_zero`, `NumericalAnalysis.MGRIT.norm_le_of_scalar_coupled_recursions`, `NumericalAnalysis.MGRIT.errorOp_real_witness_ne_zero`, `NumericalAnalysis.MGRIT.errorOp_real_witness_sq_eq_zero`: FAS fixed-point consistency, coupled error recursions, finite termination, strict lower-triangular nilpotency of `errorOp`, modal contraction, and nontrivial sharpness witnesses on `ℝ`.

**Sources**: [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Falgout, Friedhoff, Kolev et al. 2014](https://doi.org/10.1137/130944230), *Parallel Time Integration with Multigrid*


### Second- and Fourth-Order Magnus Expansions and Propagator Error Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.MagnusExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MagnusExpansion.lean) · 36 public theorems · 9 definitions · 1,482 lines

Second- and fourth-order Magnus exponential integrators for non-autonomous linear ODEs $Y'(t) = A(t) Y(t)$ in real Banach algebras and $C^\star$-rings, following Magnus (1954), Iserles–Munthe-Kaas–Nørsett–Zanna (2000), and Hochbruck–Lubich (2003).

**Main declarations**

- `magnusTerm1`, `magnusTerm2`, `magnusOrder2`, `magnusOrder4`, `star_magnus*`, `exp_magnus*_mem_unitary`, `norm_magnusTerm*`: Magnus truncations, skew-adjointness, unitarity, and norm bounds.
- `leftDysonTerm`, `continuous_leftDysonTerm`, `op_leftDysonTerm`, `hasSum_leftDysonTerm`, `norm_leftDysonTerm_le`, `leftDysonTerm_one_shift_eq_magnusTerm1`, `leftDysonTerm_two_shift_eq`: left Dyson iterated integrals and exact Dyson–Magnus identities.
- `norm_linearPropagator_sub_exp_magnusOrder2_le`, `norm_linearPropagator_sub_exp_magnusOrder4_le`, `norm_linearPropagator_sub_exp_magnusOrder4_le_of_contDiff`: $O(h^3)$ and $O(h^5)$ local error bounds in real Banach $C^\star$-rings.
- `norm_leftOrderedProd_sub_leftOrderedProd_le_of_mem_unitary`, `norm_linearPropagator_sub_leftOrderedProd_magnusOrder2_le`, `norm_linearPropagator_sub_leftOrderedProd_magnusOrder4_le`: unitary telescoping and global propagator error bounds.
- `magnusWitnessPath`, `magnusWitnessPath_skewAdjoint`, `magnusTerm2_magnusWitnessPath_ne_zero`, `magnusWitnessPath_order2_and_order4_bounds`: concrete $2 \times 2$ non-autonomous Pauli witness.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Blanes, Casas, Oteo & Ros 2008](https://doi.org/10.1016/j.physrep.2008.11.001), *The Magnus expansion and some of its applications*; [Iserles & Nørsett 1999](https://doi.org/10.1098/rsta.1999.0362), *On the solution of linear differential equations in Lie groups*; [Iserles, Munthe-Kaas, Nørsett & Zanna 2000](https://doi.org/10.1017/s0962492900002154), *Lie-group methods*


### Order-4 Magnus Integrator Convergence and Arbitrary-Order Rollout Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.MagnusOrderFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MagnusOrderFour.lean) · 8 public theorems · 2 definitions · 1,288 lines

Arbitrary-order exponential rollout convergence and Blanes–Casas–Ros fourth-order Magnus convergence theory solving `Y'(t) = A(t) * Y(t)` in a Banach real algebra `R`:

- Arbitrary-order exponential-generator global convergence engine `NumericalAnalysis.norm_expGenRollout_sub_dysonSeries_le_pow` for any convergence order `p : ℕ`.
- `n`-th order Taylor chain remainder bound `NumericalAnalysis.norm_taylor_chain_le`.
- Fourth-order Blanes–Casas–Ros Magnus rollout `NumericalAnalysis.magnus4Rollout`, sharp $O(h^5)$ Lie-algebra series defect `NumericalAnalysis.norm_magnusSum_sub_magnus4Gen_le`, $O(h^5)$ local truncation error `NumericalAnalysis.norm_magnus4Step_local_le`, and $O(h^4)$ global convergence `NumericalAnalysis.norm_magnus4Rollout_sub_dysonSeries_le`.

**Main declarations**

- `NumericalAnalysis.norm_expGenRollout_sub_dysonSeries_le_pow`: arbitrary-order global convergence of right-incremental exponential rollouts against `LieGroup.dysonSeries`.
- `NumericalAnalysis.norm_taylor_chain_le`: `n`-th order Taylor remainder estimate on `[a, b]`.
- `NumericalAnalysis.magnus4Rollout`, `NumericalAnalysis.norm_magnusSum_sub_magnus4Gen_le`, `NumericalAnalysis.norm_magnus4Step_local_le`, `NumericalAnalysis.norm_magnus4Rollout_sub_dysonSeries_le`: fourth-order Blanes–Casas–Ros Magnus rollout, $O(h^5)$ generator and step defects, and $O(h^4)$ global convergence.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Iserles & Nørsett 1999](https://doi.org/10.1098/rsta.1999.0362), *On the solution of linear differential equations in Lie groups*; [Blanes, Casas, Oteo & Ros 2008](https://doi.org/10.1016/j.physrep.2008.11.001), *The Magnus expansion and some of its applications*; [Iserles, Munthe-Kaas, Nørsett & Zanna 2000](https://doi.org/10.1017/s0962492900002154), *Lie-group methods*


### Magnus Integral Exponentials, Non-Autonomous Symmetric Splitting, and Richardson Extrapolation

`PaperLib.NumericalAnalysis.TimeIntegration.MagnusSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MagnusSplitting.lean) · 66 public theorems · 11 definitions · 1,457 lines

Develops Banach-algebra and Hilbert-space theory for first-order Magnus integral exponentials, second-order Baker–Campbell–Hausdorff remainders and commutator obstructions, non-autonomous symmetric three-exponential integral splitting, backward-time Hilbert adjoint duality for left Dyson propagators, and three-level `(h, h / 2, h / 4)` Richardson extrapolation:

1. **Quadratic exponential truncation** (`NormedSpace.expQuadTrunc`, cubic tail & Lipschitz).
2. **Second-order BCH remainder & Lie–Trotter obstruction** (`NormedSpace.bchSecondOrderBound`).
3. **Non-autonomous symmetric integral splitting** (`NumericalAnalysis.leftHalfIntegral`, etc.).
4. **First-order Magnus accuracy, planar counterexample, and Dyson Hilbert adjoint**.
5. **Three-level `(h, h / 2, h / 4)` Richardson extrapolation** (`richardsonExtrapolate23`).

**Main declarations**

- `NormedSpace.expQuadTrunc`, `NormedSpace.norm_exp_sub_expQuadTrunc_le`, `NormedSpace.norm_exp_sub_one_add_le`, `NormedSpace.norm_exp_le_max_one_mul_exp`, `NormedSpace.norm_exp_sub_exp_le`, `NormedSpace.bchSecondOrderBound`, `NormedSpace.norm_exp_mul_exp_sub_exp_bch_le`, `NormedSpace.tendsto_inv_sq_smul_exp_mul_exp_sub_exp_add`, `NormedSpace.not_exists_norm_exp_mul_exp_sub_exp_add_le_cube`, `Matrix.not_exists_norm_exp_mul_exp_sub_exp_add_fin_two`.
- `NumericalAnalysis.leftHalfIntegral`, `NumericalAnalysis.rightHalfIntegral`, `NumericalAnalysis.stepIntegral`, `NumericalAnalysis.norm_integral_sub_taylor_le`, `NumericalAnalysis.norm_rightHalfIntegral_sub_leftHalfIntegral_sub_deriv_le`, `NumericalAnalysis.norm_rightHalfIntegral_sub_leftHalfIntegral_sub_secondDeriv_le`, `NumericalAnalysis.exists_norm_exp_symmetric_integral_splitting_sub_le`.
- `NumericalAnalysis.exists_norm_dysonSeriesLeft_sub_exp_integral_le`, `NumericalAnalysis.exists_norm_dysonSeriesLeft_apply_sub_exp_integral_le`, `NumericalAnalysis.exists_norm_symmetric_integral_splitting_sub_dysonSeriesLeft_le`, `Matrix.dysonSeriesLeft_magnusWitnessGen_pi_ne_exp_integral`, `NumericalAnalysis.hasDerivAt_inner_adjoint_time_reversed_eq_zero`, `NumericalAnalysis.inner_adjoint_time_reversed_eq`, `NumericalAnalysis.adjoint_dysonSeriesLeft`.
- `NumericalAnalysis.richardsonExtrapolate23`, `NumericalAnalysis.richardsonExtrapolate23_quad_cubic`, `NumericalAnalysis.norm_richardsonExtrapolate23_sub_le`, `NumericalAnalysis.richardsonExtrapolate23_quartic`, `NumericalAnalysis.exists_richardsonExtrapolate23_quartic_ne_zero`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Blanes, Casas, Oteo & Ros 2008](https://doi.org/10.1016/j.physrep.2008.11.001), *The Magnus expansion and some of its applications*


### Markovian Exponential-Memory Localization and Continuous-Time Energy Estimates

`PaperLib.NumericalAnalysis.TimeIntegration.MemoryLocalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MemoryLocalization.lean) · 31 public theorems · 1 definitions · 455 lines

Reusable Banach-space, normed-space, and symmetric-bilinear infrastructure for localizing Volterra convolution operators with finite exponential-sum kernels into Markovian systems of first-order ordinary differential equations, together with continuous-time a priori energy-dissipation estimates.

**Main declarations**

- `NumericalAnalysis.expMemoryAux` and its algebraic, norm, and operator-commutation API (`expMemoryAux_def`, `expMemoryAux_zero`, `expMemoryAux_zero_fun`, `expMemoryAux_zero_rate`, `expMemoryAux_congr`, `expMemoryAux_eq_exp_smul_integral`, `expMemoryAux_add`, `expMemoryAux_neg`, `expMemoryAux_sub`, `expMemoryAux_smul`, `norm_expMemoryAux_le`, `norm_expMemoryAux_le_of_norm_le`, `map_expMemoryAux_of_intervalIntegrable`, `map_expMemoryAux`, `expMemoryAux_const`).
- ODE localization, Duhamel uniqueness, and multi-mode convolution collapse: `NumericalAnalysis.hasDerivAt_expMemoryAux`, `NumericalAnalysis.hasDerivAt_expMemoryAux_of_continuous`, `NumericalAnalysis.deriv_expMemoryAux`, `NumericalAnalysis.deriv_expMemoryAux_add_smul_sub`, `NumericalAnalysis.eq_expMemoryAux_of_hasDerivAt`, `NumericalAnalysis.eq_expMemoryAux_of_hasDerivAt_Ioo`, `NumericalAnalysis.sum_map_expMemoryAux_eq_intervalIntegral_of_continuousOn`, `NumericalAnalysis.sum_map_expMemoryAux_eq_intervalIntegral`.
- Continuous-time bilinear energy estimate and bilinear chain rule: `NumericalAnalysis.bilinear_young_le`, `NumericalAnalysis.bilinear_aux_eq_sub_of_ode`, `NumericalAnalysis.memory_pointwise_energy_eq`, `NumericalAnalysis.memory_pointwise_dissipation_le`, `NumericalAnalysis.memory_pointwise_young_le`, `NumericalAnalysis.intervalIntegral_memory_energy_le`, `NumericalAnalysis.intervalIntegral_memory_energy_le_of_ode`, `NumericalAnalysis.hasDerivAt_clm_bilinear_self`.

**Sources**: [Brunner 2004](https://doi.org/10.1017/cbo9780511543234), *Collocation Methods for Volterra Integral and Related Functional Differential Equations*; Rudin 1991, *Functional Analysis*


### Two-Level $\sigma$-Weighted Memory Discretizations, Stability, and Schur Elimination

`PaperLib.NumericalAnalysis.TimeIntegration.MemoryTheta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MemoryTheta.lean) · 32 public theorems · 1 definitions · 746 lines

Reusable vector-space, normed-space, Hilbert-space, and symmetric-bilinear infrastructure for Samarskii $\sigma$-weighted two-level time discretizations `sigmaWeight σ a b = σ • b + (1 - σ) • a` applied to localized exponential-memory systems: algebraic/convexity APIs, exact bridge to `thetaWeight`, bilinear difference-quotient identities, single-step and multi-step unconditional energy stability for `1 / 2 ≤ σ`, sharpness witnesses for `σ < 1 / 2`, and decoupled Schur-complement elimination in both bilinear-form and Hilbert inner-product settings. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.sigmaWeight`: Samarskii's two-level $\sigma$-weighted state `σ • b + (1 - σ) • a`.

**Main results**

- Algebraic, convexity, and `thetaWeight` bridge API: `NumericalAnalysis.sigmaWeight_zero`, `NumericalAnalysis.sigmaWeight_one`, `NumericalAnalysis.sigmaWeight_half`, `NumericalAnalysis.sigmaWeight_self`, `NumericalAnalysis.sigmaWeight_add`, `NumericalAnalysis.sigmaWeight_smul`, `NumericalAnalysis.map_sigmaWeight`, `NumericalAnalysis.sigmaWeight_sub`, `NumericalAnalysis.sigmaWeight_eq_sub_add_midpoint`, `NumericalAnalysis.eq_of_sigmaWeight`, `NumericalAnalysis.sigmaWeight_eq_thetaWeight`, `NumericalAnalysis.thetaWeight_eq_sigmaWeight`, `NumericalAnalysis.norm_sigmaWeight_le`.
- Bilinear difference-quotient identity, lower bound, and sharpness: `NumericalAnalysis.bilinear_sigmaWeight_sub`, `NumericalAnalysis.bilinear_sigmaWeight_diffQuot`, `NumericalAnalysis.half_sub_div_le_bilinear_sigmaWeight_diffQuot`, `NumericalAnalysis.bilinear_sigmaWeight_diffQuot_lt_of_lt_half`, `NumericalAnalysis.exists_bilinear_sigmaWeight_diffQuot_lt_of_lt_half`.
- Two-level localized memory energy identity, unconditional stability, and sharpness: `NumericalAnalysis.twoLevel_step_energy_eq`, `NumericalAnalysis.twoLevel_step_energy_le`, `NumericalAnalysis.twoLevel_memory_energy_le`, `NumericalAnalysis.exists_sigmaWeight_scalar_blowup_of_lt_half`, `NumericalAnalysis.exists_twoLevel_memory_energy_lt_of_lt_half`.
- Decoupled Schur-complement elimination in bilinear and inner-product settings: `NumericalAnalysis.schur_aux_next_eq`, `NumericalAnalysis.schur_sigmaWeight_aux_eq`, `NumericalAnalysis.schur_reduced_primal_eq`, `NumericalAnalysis.schur_aux_next_backwardEuler_eq`, `NumericalAnalysis.schur_reduced_primal_backwardEuler_eq`, `NumericalAnalysis.inner_schur_aux_next_eq`, `NumericalAnalysis.inner_schur_sigmaWeight_aux_eq`, `NumericalAnalysis.eq_schur_aux_next_of_forall_inner`.

**Sources**: [Vabishchevich 2013](https://doi.org/10.1515/9783110321463), *Additive Operator-Difference Schemes: Splitting Schemes*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Mixed-Precision Diagonally Implicit Runge–Kutta Methods and Stabilized Corrections

`PaperLib.NumericalAnalysis.TimeIntegration.MixedPrecisionDIRK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MixedPrecisionDIRK.lean) · 88 public theorems · 15 definitions · 1,484 lines

Banach- and Hilbert-space theory for mixed-precision diagonally implicit Runge–Kutta (DIRK) methods, explicit fixed-point corrections, and linearly implicit stabilized corrections (including explicit–implicit–null resolvent preconditioning via Lax–Milgram coercivity).

**Main declarations**

- Part 1 (`MPDIRK`): `IsMPDIRKStageSolution`, `mpDirkStages`, `isMPDIRKStageSolution_mpDirkStages`, `eq_mpDirkStages_of_isMPDIRKStageSolution`, `existsUnique_isMPDIRKStageSolution`, `mpDirkIncrement`, `mpDirkStep`, `mpDirkStep_self`, `norm_mpDirkStages_sub_le`, `norm_mpDirkIncrement_sub_le`, `norm_mpDirkStep_sub_le`, `hasLipschitzIncrement_mpDirkStep`, `norm_mpDirkStages_sub_stages_le`, `norm_mpDirkStep_sub_rkStep_le`, `norm_mpDirkStep_iterate_sub_rkStep_iterate_le`, `exists_mpDirkStep_ne_rkStep`.
- Part 2 (`ExplicitCorr`): `explicitCorrStep`, `explicitCorrIter`, `contractingWith_explicitCorrStep`, `norm_explicitCorrIter_sub_le`, `tendsto_explicitCorrIter`, `explicitCorrIter_neg_mul`, `explicitCorrIter_oscillation_eq_one`, `not_tendsto_explicitCorrIter_of_eq_one`, `tendsto_norm_explicitCorrIter_atTop_of_one_lt`, `not_tendsto_explicitCorrIter_of_one_lt`, `mpDirkExplicitCorrStages`, `mpDirkExplicitCorrStep`, `norm_mpDirkExplicitCorrStages_sub_stages_le`, `norm_mpDirkExplicitCorrStep_sub_rkStep_le`, `norm_mpDirkExplicitCorrStep_iterate_sub_rkStep_iterate_le`.
- Part 3 (`StabCorr` & EIN): `IsStabCorrStep`, `stabResidual`, `stabCorrUpdate`, `stabCorrIter`, `isStabCorrStep_iff_eq_stabCorrUpdate`, `stabCorrUpdate_one`, `stabCorrUpdate_eq_self_iff`, `stabCorrUpdate_sub_eq`, `stabCorrUpdate_sub_eq_of_isFixedPt`, `stabCorrUpdate_affine_eq`, `dissipativeResolventEquiv`, `norm_dissipativeResolventEquiv_le_one`, `norm_stabCorrIter_ein_sub_le`, `mpDirkStabCorrStages`, `mpDirkStabCorrStep`, `norm_mpDirkStabCorrStages_sub_stages_le`, `norm_mpDirkStabCorrStep_sub_rkStep_le`, `norm_mpDirkStabCorrStep_iterate_sub_rkStep_iterate_le`, `exists_explicit_diverges_and_ein_converges`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Duchemin & Eggers 2014](https://doi.org/10.1016/j.jcp.2014.01.013), *The Explicit–Implicit–Null method: Removing the numerical instability of PDEs*; [Dutt, Greengard & Rokhlin 2000](https://doi.org/10.1023/a:1022338906936), *Spectral Deferred Correction Methods for Ordinary Differential Equations*


### Modified Shu–Osher Representations and Internal Stability

`PaperLib.NumericalAnalysis.TimeIntegration.ModifiedShuOsher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ModifiedShuOsher.lean) · 93 public theorems · 14 definitions · 1,348 lines

Algebraic nilpotency and finite Neumann-series inversion for strictly lower-triangular matrices over rings and commutative rings, modified Shu–Osher representations `(α, β, v, α_{S+1}, β_{S+1}, v_{S+1})` of explicit Runge–Kutta methods, convex-functional strong stability preservation (SSP) under CFL step-size bounds, exact Butcher tableau equivalence, Ketcheson complex internal-stability vectors and perturbation error identities on complex normed spaces, and canonical 3-stage Shu–Osher witnesses and non-SSP counterexamples.

**Main declarations**

- `Matrix.IsStrictlyLower`, `Matrix.pow_apply_eq_zero_of_isStrictlyLower`, `Matrix.pow_eq_zero_of_isStrictlyLower`, `Matrix.isStrictlyLower_mul_lower`, `Matrix.mul_neumannInv_of_isStrictlyLower`, `Matrix.neumannInv_mul_of_isStrictlyLower`, `Matrix.det_one_sub_eq_one_of_isStrictlyLower`, `Matrix.isUnit_det_one_sub_of_isStrictlyLower`, `Matrix.inv_one_sub_eq_sum_pow_of_isStrictlyLower`: strictly lower-triangular nilpotency and finite Neumann inverse identities.
- `ModifiedShuOsherTableau`, `ModifiedShuOsherTableau.IsExplicit`, `ModifiedShuOsherTableau.HasRowSumOne`, `ModifiedShuOsherTableau.HasSSPCoeff`, `ModifiedShuOsherTableau.stages`, `ModifiedShuOsherTableau.step`, `ModifiedShuOsherTableau.perturbedStages`, `ModifiedShuOsherTableau.perturbedStep`, `ModifiedShuOsherTableau.stages_convex_le_of_hasSSPCoeff`, `ModifiedShuOsherTableau.step_convex_le_of_hasSSPCoeff`: modified Shu–Osher tableaux, unperturbed and stage-perturbed evaluation, and convex SSP bounds.
- `ModifiedShuOsherTableau.toButcherTableau`, `ModifiedShuOsherTableau.toButcherTableau_isExplicit`, `ModifiedShuOsherTableau.toButcherTableau_isNodeConsistent`, `ModifiedShuOsherTableau.stages_eq_explicitStages_toButcherTableau`, `ModifiedShuOsherTableau.step_eq_explicitStep_toButcherTableau`: conversion to Butcher form and exact equivalence with `ButcherTableau.explicitStages` and `ButcherTableau.explicitStep`.
- `ModifiedShuOsherTableau.internalStabilityMatrix`, `ModifiedShuOsherTableau.internalStabilityVec`, `ModifiedShuOsherTableau.det_internalStabilityPencil_eq_one`, `ModifiedShuOsherTableau.internalStabilityVec_dotProduct_v_add_outV_eq_stabilityFunction`, `ModifiedShuOsherTableau.perturbedStages_sub_stages_eq`, `ModifiedShuOsherTableau.perturbedStep_sub_step_eq`, `ModifiedShuOsherTableau.norm_perturbedStep_sub_step_le`: Ketcheson internal stability functions, relation to `ButcherTableau.stabilityFunction`, and exact stage-perturbation amplification bounds on complex normed spaces.
- `shuOsherRK3Modified`, `shuOsherRK3Modified_isExplicit`, `shuOsherRK3Modified_hasRowSumOne`, `shuOsherRK3Modified_hasSSPCoeff_one`, `not_shuOsherRK3Modified_hasSSPCoeff_of_one_lt`, `shuOsherRK3Modified_toButcherTableau`, `shuOsherRK3Modified_step_eq_shuOsherStages`, `shuOsherRK3Modified_internal_perturbation_witness`, `ModifiedShuOsherTableau.not_hasSSPCoeff_of_outAlpha_zero_outBeta_one`, `nonSSPExplicitModifiedTableau`: canonical 3-stage SSP-RK3 modified Shu–Osher witness, internal amplification / damping witness, and non-SSP explicit separation witness.

**Sources**: [Gottlieb, Ketcheson & Shu 2011](https://doi.org/10.1142/7498), *Strong Stability Preserving Runge-Kutta and Multistep Time Discretizations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Shu & Osher 1988](https://doi.org/10.1016/0021-9991(88)90177-5), *Efficient implementation of essentially non-oscillatory shock-capturing schemes*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*; [Ketcheson 2008](https://doi.org/10.1137/07070485x), *Highly Efficient Strong Stability-Preserving Runge–Kutta Methods with Low-Storage Implementations*


### Modulation Equations and Smooth-Kernel Temporally Averaged Vector Fields

`PaperLib.NumericalAnalysis.TimeIntegration.ModulationAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ModulationAveraging.lean) · 18 public theorems · 4 definitions · 499 lines

Analytical infrastructure for highly oscillatory differential equations $\frac{du}{dt} + \frac{1}{\varepsilon}\mathcal{L} u = \mathcal{N}(u)$ and smooth-kernel temporal averaging of modulation vector fields:

1. **Modulation transformation and vector fields**: `modulationTransform`, `modulationVecField`, exact differential equivalence `hasDerivAt_modulationTransform_iff`, strongly continuous group formulation `groupModulationVecField`, and norm/Lipschitz preservation under unitary groups (`norm_groupModulationVecField_of_isUnitary`, `norm_groupModulationVecField_sub_of_isUnitary`).
2. **Smooth-kernel temporally averaged vector field `averagedVecField`**: normalized `[-1/2, 1/2]` representation (`averagedVecField_eq_normalized`), scalar and oscillatory factorization (`averagedVecField_smul`, `averagedVecField_smul_osc`), pointwise norm and spatial Lipschitz preservation (`norm_averagedVecField_le`, `norm_averagedVecField_sub_le`), Fubini/interval integrability identities (`intervalIntegrable_averagedVecField_comp`, `integral_averagedVecField_eq_integral_shift`), and commutation with `TauCeti.timeDependentSuspension` (`lipschitzWith_timeDependentSuspension_averagedVecField`, `lipschitzWith_timeDependentSuspension_smul_averagedVecField`).

**Main declarations**

- `NumericalAnalysis.modulationTransform`, `NumericalAnalysis.modulationVecField`, `NumericalAnalysis.hasDerivAt_modulationTransform_iff`, `NumericalAnalysis.groupModulationVecField`, `NumericalAnalysis.norm_groupModulationVecField_of_isUnitary`, `NumericalAnalysis.norm_groupModulationVecField_sub_of_isUnitary`.
- `NumericalAnalysis.averagedVecField`, `NumericalAnalysis.averagedVecField_eq_normalized`, `NumericalAnalysis.averagedVecField_smul`, `NumericalAnalysis.averagedVecField_smul_osc`, `NumericalAnalysis.norm_averagedVecField_le`, `NumericalAnalysis.norm_averagedVecField_sub_le`, `NumericalAnalysis.intervalIntegrable_averagedVecField_comp`, `NumericalAnalysis.integral_averagedVecField_eq_integral_shift`, `NumericalAnalysis.lipschitzWith_timeDependentSuspension_averagedVecField`, `NumericalAnalysis.lipschitzWith_timeDependentSuspension_smul_averagedVecField`.

**Sources**: [Sanders, Verhulst & Murdock 2007](https://doi.org/10.1007/978-0-387-48918-6), *Averaging Methods in Nonlinear Dynamical Systems*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Castella, Chartier, Méhats & Murua 2015](https://doi.org/10.1007/s10208-014-9235-7), *Stroboscopic Averaging for the Nonlinear Schrödinger Equation*


### Grönwall Stability and $O(\varepsilon\eta)$ Averaging Error Estimates

`PaperLib.NumericalAnalysis.TimeIntegration.ModulationStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ModulationStability.lean) · 7 public theorems · 0 definitions · 909 lines

Quantitative single-orbit and two-orbit Lipschitz stability bounds comparing solutions of slow modulated differential equations $y'(t) = \varepsilon N(t, y(t))$ and smooth-kernel temporally averaged modulation equations $z'(t) = \varepsilon N_\eta(t, z(t))$ on Banach spaces:

1. **Grönwall trajectory stability**: exponential initial-data divergence bound `‖y t - z t‖ ≤ ‖y 0 - z 0‖ * exp (ε K t)` inside any subset `S`.
2. **Time-shift averaging defect estimates**: sharp $O(\eta)$ bounds on `‖∫₀ᵗ (N(τ, g(τ)) - N_η(τ, g(τ))) dτ‖` and on the two-trajectory defect difference without requiring time differentiation (`∂₁ N`).
3. **First-order averaging error and initial-data Lipschitz bounds**: single-orbit $O(\varepsilon\eta)$ averaging error on `[0, T]`, initial-data Lipschitz continuity on convex `S`, and direct specializations to `TauCeti.timeDependentFlow`.

**Main results**

- **Grönwall stability**: `NumericalAnalysis.norm_sub_le_exp_of_hasDerivAt`.
- **Time-shift averaging defects**: `NumericalAnalysis.integral_sub_averaged_bound`, `NumericalAnalysis.integral_sub_averaged_diff_bound`.
- **Single-orbit and two-orbit averaging error bounds**: `NumericalAnalysis.norm_sub_averaged_le_of_hasDerivAt`, `NumericalAnalysis.norm_sub_averaged_diff_le_of_hasDerivAt`.
- **Global flow specializations**: `NumericalAnalysis.norm_timeDependentFlow_sub_averaged_le`, `NumericalAnalysis.norm_timeDependentFlow_averaged_diff_le`.

**Sources**: [Sanders, Verhulst & Murdock 2007](https://doi.org/10.1007/978-0-387-48918-6), *Averaging Methods in Nonlinear Dynamical Systems*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*


### Monoimplicit Runge–Kutta Tableaus and Single-Stage Reduction

`PaperLib.NumericalAnalysis.TimeIntegration.Monoimplicit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Monoimplicit.lean) · 24 public theorems · 3 definitions · 638 lines

Cash's class of monoimplicit Runge–Kutta Butcher tableaus—whose coefficient matrices decompose into a matrix of zero complex spectral radius plus a matrix of rank at most one—together with nilpotency of strictly lower-triangular stage matrices, exact forward-substitution reduction of rank-one perturbations to a single vector-valued implicit equation, Banach-space smooth local stage solvability via the $C^\infty$ implicit function theorem, and separation witnesses.

**Main declarations**

- `PaperLib.ButcherTableau.IsMonoimplicit`, `PaperLib.ButcherTableau.isMonoimplicit_def`, `PaperLib.ButcherTableau.isMonoimplicit_iff`: monoimplicit Runge–Kutta Butcher tableaus admitting a decomposition `T.matrix = L + R` with `R.rank ≤ 1` and `spectralRadius ℂ (L.map Complex.ofReal) = 0`.
- `PaperLib.Matrix.pow_eq_zero_of_strictLower`, `PaperLib.Matrix.spectralRadius_complex_eq_zero_of_strictLower`, `PaperLib.Matrix.rank_vecMulVec_le_one`, `PaperLib.ButcherTableau.isMonoimplicit_of_strictLower_add_smul_vecMulVec`, `PaperLib.ButcherTableau.isMonoimplicit_of_strictLower_add_vecMulVec`: nilpotency and vanishing complex spectral radius of strictly lower-triangular matrices, rank-one outer-product bounds, and monoimplicitness of rank-one perturbations of strictly lower-triangular stage matrices.
- `PaperLib.ButcherTableau.monoStageProfile`, `PaperLib.ButcherTableau.monoStageProfile_def`, `PaperLib.ButcherTableau.monoStageProfile_apply`, `PaperLib.ButcherTableau.monoStageProfile_zero`, `PaperLib.ButcherTableau.monoStageProfile_zero_step_zero_shift`, `PaperLib.ButcherTableau.isStageSolution_strictLower_add_smul_vecMulVec_iff`, `PaperLib.ButcherTableau.isStageSolution_strictLower_add_vecMulVec_iff`: recursive forward-substituted stage profile and exact equivalence between the $s$-stage Runge–Kutta system for `L + α • Matrix.vecMulVec u v` and a single implicit equation on `E`.
- `PaperLib.ButcherTableau.exists_contDiffAt_localStages`, `PaperLib.ButcherTableau.eventually_exists_contDiffAt_stages`, `PaperLib.ButcherTableau.IsSymplecticTableau.eventually_omega_fderiv_localStep`: smooth local existence, uniqueness, and symplecticity of Runge–Kutta stage and step maps on real Banach spaces.
- `PaperLib.ButcherTableau.IsExplicit.isMonoimplicit`, `PaperLib.ButcherTableau.implicitMidpointTableau_isMonoimplicit`, `PaperLib.ButcherTableau.diagIdentityTwoTableau`, `PaperLib.ButcherTableau.diagIdentityTwoTableau_isDiagonallyImplicit`, `PaperLib.ButcherTableau.not_diagIdentityTwoTableau_isMonoimplicit`: positive and negative separation witnesses for `PaperLib.ButcherTableau.IsMonoimplicit`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Cash & Singhal 1982](https://doi.org/10.1093/imanum/2.2.211), *Mono-implicit Runge—Kutta Formulae for the Numerical Integration of Stiff Differential Systems*; [Burrage, Chipman & Muir 1994](https://doi.org/10.1137/0731047), *Order Results for Mono-Implicit Runge–Kutta Methods*


### Multiderivative Linear Multistep Methods: Core Definitions, Consistency, and Zero-Stability

`PaperLib.NumericalAnalysis.TimeIntegration.MultiderivativeMultistep.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MultiderivativeMultistep/Basic.lean) · 92 public theorems · 18 definitions · 926 lines

Core algebraic and analytic foundations for $(K, L)$ multiderivative linear multistep integrators on normed vector spaces: step-state and step-derivative coefficient arrays, real vector-space operations, canonical identification of $(K, 1)$ methods with classical $K$-step linear multistep methods, generating polynomials $\rho$ and $\sigma_i$, forward-derivative stencils, normed-space truncation defects, algebraic error constants, polynomial and shifted-monomial consistency characterizations, normalized companion-matrix zero-stability and Dahlquist's root-condition equivalence, and linear test stability polynomials, regions of absolute stability, $A$-stability, $A_0$-stability, and strong stability. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.MultiderivMultistep`, `PaperLib.MultiderivMultistep.equivLinearMultistep`, `PaperLib.MultiderivMultistep.rhoPoly`, `PaperLib.MultiderivMultistep.sigmaPoly`, `PaperLib.MultiderivMultistep.IsForwardDerivativeStencil`: core $(K, L)$ method structure, $(K, 1)$ linear multistep equivalence, generating polynomials, and forward-derivative stencils.
- `PaperLib.MultiderivMultistep.multiderivDefect`, `PaperLib.MultiderivMultistep.errorConstant`, `PaperLib.MultiderivMultistep.IsConsistent`, `PaperLib.MultiderivMultistep.IsConsistentOfOrder`: normed-space truncation defect, algebraic error constants, and consistency predicates.
- `PaperLib.MultiderivMultistep.normalizedLinearMultistep`, `PaperLib.MultiderivMultistep.companionMatrix`, `PaperLib.MultiderivMultistep.IsZeroStable`: normalized companion matrix and zero-stability.
- `PaperLib.MultiderivMultistep.stabilityPoly`, `PaperLib.MultiderivMultistep.stabilityLeadingCoeff`, `PaperLib.MultiderivMultistep.stabilityRegion`, `PaperLib.MultiderivMultistep.IsAStable`, `PaperLib.MultiderivMultistep.IsA0Stable`, `PaperLib.MultiderivMultistep.IsStronglyStable`: linear stability polynomial, region of absolute stability, $A$-stability, $A_0$-stability, and strong stability.

**Main results**

- `PaperLib.MultiderivMultistep.multiderivDefect_monomial`, `PaperLib.MultiderivMultistep.errorConstant_zero_eq_eval_one`, `PaperLib.MultiderivMultistep.errorConstant_one_eq_deriv_sub_eval_one`, `PaperLib.MultiderivMultistep.isConsistentOfOrder_iff_polynomial_defect_eq_zero`, `PaperLib.MultiderivMultistep.isConsistentOfOrder_iff_shifted_monomial_defect_eq_zero`: monomial defect identity and polynomial / shifted-monomial consistency equivalences.
- `PaperLib.MultiderivMultistep.isZeroStable_iff_satisfiesDahlquistRootCondition`: companion-matrix zero-stability equivalence with Dahlquist's root condition.
- `PaperLib.MultiderivMultistep.equivLinearMultistep_isMultistepAStable_iff`, `PaperLib.MultiderivMultistep.IsAStable.isA0Stable`, `PaperLib.MultiderivMultistep.IsStronglyStable.isZeroStable`: compatibility of $(K, 1)$ $A$-stability with classical linear multistep methods, $A$-stability implies $A_0$-stability, and strong stability implies zero-stability.

**Literature-linked results**

- *theorem, exact match* — Proves exact equivalence with classical linear multistep A-stability when L = 1, the implications IsAStable → IsA0Stable and IsStronglyStable → IsZeroStable, and nonzero scalar-rescaling invariance of stability properties. (7 declarations; Jeltsch 1977)

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Jeltsch 1977](https://doi.org/10.1137/0714052), *Stiff Stability of Multistep Multiderivative Methods*


### Alternating Binomial Harmonic Sums and Brown $(K, L)$ Methods

`PaperLib.NumericalAnalysis.TimeIntegration.MultiderivativeMultistep.BrownMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MultiderivativeMultistep/BrownMethod.lean) · 50 public theorems · 8 definitions · 1,290 lines

Flags: 2 formalization caveats

Algebraic and stability foundations for Brown's $(K, L)$ multiderivative linear multistep methods (Brown 1977; Jeltsch 1979; Meneguette 1987): alternating binomial harmonic sums $H_{K, L}$, Meneguette's step-number thresholds $K_L^\ast$ and $K_L$, Pascal–harmonic recurrences and strict positivity of $H_{K, L}$, the canonical positive-leading Brown $(K, L)$ method $\mathcal{B}_{K, L}$ and its positive characteristic polynomial, maximal consistency order $p = K + L - 1$, exact $(K + L)$-th error constant, Vandermonde scaling uniqueness of Brown $(K, L)$ methods, and Meneguette's reduction of $A_0$-stability to positive leading perturbations of the characteristic polynomial. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.MultiderivMultistep.brownHarmonicSum`, `PaperLib.MultiderivMultistep.meneguetteStarThreshold`, `PaperLib.MultiderivMultistep.meneguetteThreshold`: alternating binomial harmonic sums $H_{K, L}$ and Meneguette's step-number thresholds $K_L^\ast$ and $K_L$.
- `PaperLib.MultiderivMultistep.IsBrownMethod`, `PaperLib.MultiderivMultistep.canonicalBrownMethod`, `PaperLib.MultiderivMultistep.brownPosCoeff`, `PaperLib.MultiderivMultistep.brownPosPoly`: Brown $(K, L)$ methods, canonical normalization $\mathcal{B}_{K, L}$, and positive characteristic coefficients and polynomial.

**Main results**

- `PaperLib.MultiderivMultistep.meneguetteStarThreshold_lt_meneguetteThreshold`: strict separation $K_L^\ast < K_L$ between Meneguette's step-number thresholds.
- `PaperLib.MultiderivMultistep.brownHarmonicSum_sub_pred`, `PaperLib.MultiderivMultistep.brownHarmonicSum_eq_sum_div`, `PaperLib.MultiderivMultistep.brownHarmonicSum_one_right`, `PaperLib.MultiderivMultistep.one_le_brownHarmonicSum`, `PaperLib.MultiderivMultistep.brownHarmonicSum_pos`, `PaperLib.MultiderivMultistep.brownHarmonicSum_strictMono_left`: Pascal–harmonic recurrence, telescoping representation, classical harmonic specialization, and strict positivity / monotonicity of $H_{K, L}$.
- `PaperLib.MultiderivMultistep.isBrownMethod_canonicalBrownMethod`, `PaperLib.MultiderivMultistep.errorConstant_canonicalBrownMethod_add`, `PaperLib.MultiderivMultistep.isBrownMethod_iff_exists_smul_canonicalBrownMethod`, `PaperLib.MultiderivMultistep.IsBrownMethod.beta_last_top_ne_zero`, `PaperLib.MultiderivMultistep.IsBrownMethod.not_isConsistentOfOrder_add`: maximal order, exact leading error constant, and scaling uniqueness of Brown $(K, L)$ methods.
- `PaperLib.MultiderivMultistep.IsBrownMethod.isA0Stable_iff_canonical_perturbed_roots`, `PaperLib.MultiderivMultistep.IsBrownMethod.isA0Stable_iff_brownPosPoly_perturbed_roots`, and (in `PaperLib.MultiderivMultistep`) `IsBrownMethod.isA0Stable_iff_rhoPoly_perturbed_roots_of_alpha_last_pos`: Meneguette's reduction of $A_0$-stability to positive leading polynomial perturbations.

**Literature-linked results**

- *theorem, exact match* — Proves K_L* &lt; K_L, verifies canonicalBrownMethod achieves exact order K + L − 1 with nonvanishing (K + L)-th error constant and is unique up to nonzero scaling, and reduces A_0-stability to Schur root location of positive leading perturbations. (8 declarations; Jeltsch 1979)

**Sources**: [Brown 1977](https://doi.org/10.1137/0714066), *Some Characteristics of Implicit Multistep Multi-Derivative Integration Formulas*; [Jeltsch 1979](https://doi.org/10.1007/bf01404873), *A0-Stability and stiff stability of Brown's multistep multiderivative methods*; [Jeltsch & Kratz 1978](https://doi.org/10.1007/bf01403904), *On the stability properties of Brown's multistep multiderivative methods*


### Gear Stiff Stability and the Jeltsch–Meneguette Equivalence

`PaperLib.NumericalAnalysis.TimeIntegration.MultiderivativeMultistep.StiffStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MultiderivativeMultistep/StiffStability.lean) · 42 public theorems · 7 definitions · 1,228 lines

Topological, asymptotic, and zero-location theory for the absolute stability region $\mathcal{S}(\mathcal{M})$ of a $(K, L)$ multiderivative linear multistep method: openness of $\mathcal{S}(\mathcal{M})$ in $\mathbb{C}$, stability near $\infty$ when all roots of $\sigma_L$ lie strictly inside the unit disk, sectorial $A(\alpha)$-stability and Gear stiff stability, the Jeltsch–Meneguette equivalence between Gear stiff stability and $A_0$-stability plus strong stability for consistent methods stable near $\infty$, and explicit positive and sharpness witnesses. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.MultiderivMultistep.stabilitySector`, `PaperLib.MultiderivMultistep.IsAAlphaStable`, `PaperLib.MultiderivMultistep.IsStifflyStable`: open left-half-plane sectors $S_\alpha$, $A(\alpha)$-stability, and Gear stiff stability.
- `PaperLib.MultiderivMultistep.backwardEuler`, `PaperLib.MultiderivMultistep.parasiticTwoStep`, `PaperLib.MultiderivMultistep.inconsistentSecondDeriv`: explicit $(1, 1)$, $(2, 1)$, and $(1, 2)$ multiderivative methods serving as positive and sharpness witnesses.

**Main results**

- `PaperLib.MultiderivMultistep.isOpen_stabilityRegion`, `PaperLib.MultiderivMultistep.exists_pos_mem_stabilityRegion_of_norm_gt`, and `PaperLib.MultiderivMultistep.IsForwardDerivativeStencil.exists_pos_mem_stabilityRegion_of_norm_gt` give openness of $\mathcal{S}(\mathcal{M})$ and stability outside a bounded disk.
- `PaperLib.MultiderivMultistep.IsAStable.isAAlphaStable`, `PaperLib.MultiderivMultistep.IsStifflyStable.isA0Stable`, `PaperLib.MultiderivMultistep.IsStifflyStable.isStronglyStable`, `PaperLib.MultiderivMultistep.IsStifflyStable.exists_isAAlphaStable`, and `PaperLib.MultiderivMultistep.isStifflyStable_iff_isA0Stable_and_isStronglyStable` (along with its `PaperLib.MultiderivMultistep.IsForwardDerivativeStencil` specialization) prove that $A$-stability implies $A(\alpha)$-stability and establish the Jeltsch–Meneguette stiff-stability implications and equivalence.
- `PaperLib.MultiderivMultistep.backwardEuler_isStifflyStable`, `PaperLib.MultiderivMultistep.not_isStifflyStable_parasiticTwoStep`, `PaperLib.MultiderivMultistep.not_isAAlphaStable_inconsistentSecondDeriv_of_mem_Ioo`, `PaperLib.MultiderivMultistep.exists_not_isAAlphaStable_inconsistentSecondDeriv`: positive stiff-stability witness and sharpness counterexamples.

**Literature-linked results**

- *theorem, exact match* — Proves openness of the absolute stability region and stability outside a disk when σ_L is Schur-stable, establishes implications from stiff stability to A_0- and strong stability, and verifies sharpness via parasiticTwoStep and inconsistentSecondDeriv. (8 declarations; Jeltsch 1977)

**Sources**: [Jeltsch 1977](https://doi.org/10.1137/0714052), *Stiff Stability of Multistep Multiderivative Methods*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*


### Two-Stage Fourth-Order Multiderivative Time Integration

`PaperLib.NumericalAnalysis.TimeIntegration.MultiderivativeRK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MultiderivativeRK.lean) · 42 public theorems · 8 definitions · 1,025 lines

Flags: 2 formalization caveats

Two-stage two-derivative Runge–Kutta methods following Seal, Güçlü, and Christlieb (2014) and Li and Du (2016) for autonomous systems $y'(t) = L(y(t))$ with $G(y) = DL(y)[L(y)]$:

1. Explicit parametric step `twoDerivStage` / `twoDerivStep`, canonical Li–Du step `liDuStage` / `liDuStep`, linear-invariant preservation, and algebraic uniqueness `isTwoDerivOrderFour_iff`.
2. Linear-autonomous degree-4 expansion `liDuStep_linear_eq_taylor4`, complex stability polynomial `liDuStabilityPoly`, and sharp imaginary-axis CFL bound `|y| ≤ 2 * Real.sqrt 2`.
3. Nonlinear Banach-space Fréchet chain rule (`iteratedDeriv 2/3/4`), $O(\|\delta\|^3)$ quadratic Taylor remainder, $O(h^5)$ local truncation error `norm_liDuStep_sub_exact_le`, `hasLipschitzIncrement_liDuStep`, $O(h^4)$ global convergence for `TauCeti.flowOfLipschitz`, and low-precision operator perturbation bounds `norm_liDuStep_perturbed_sub_le`.
4. Two-interval time-integral flux reconstruction `reconstructFluxVal` / `reconstructFluxDeriv`, $2 \times 2$ equivalence, affine reproduction, and $O(h^2)$ / $O(h)$ error bounds.

**Main declarations**

- `NumericalAnalysis.twoDerivStage`, `NumericalAnalysis.twoDerivStep`, `NumericalAnalysis.liDuStage`, `NumericalAnalysis.liDuStep`, `NumericalAnalysis.IsTwoDerivOrderFour`, `NumericalAnalysis.isTwoDerivOrderFour_iff`.
- `NumericalAnalysis.liDuStep_linear_eq_taylor4`, `NumericalAnalysis.liDuStabilityPoly`, `NumericalAnalysis.normSq_liDuStabilityPoly_imag`, `NumericalAnalysis.norm_liDuStabilityPoly_imag_le_one_iff`.
- `NumericalAnalysis.contDiff_autonomous_ode_solution`, `NumericalAnalysis.iteratedDeriv_autonomous_ode_two`, `NumericalAnalysis.iteratedDeriv_autonomous_ode_three`, `NumericalAnalysis.iteratedDeriv_autonomous_ode_four`, `NumericalAnalysis.norm_contDiff3_quadratic_taylor_sub_le`, `NumericalAnalysis.norm_liDuStep_sub_exact_le`, `NumericalAnalysis.hasLipschitzIncrement_liDuStep`, `NumericalAnalysis.norm_liDuStep_iterate_sub_flowOfLipschitz_le`, `NumericalAnalysis.norm_liDuStep_perturbed_sub_le`.
- `NumericalAnalysis.reconstructFluxVal`, `NumericalAnalysis.reconstructFluxDeriv`, `NumericalAnalysis.flux_system_iff_reconstructFlux`, `NumericalAnalysis.reconstructFlux_affine_eq`, `NumericalAnalysis.norm_reconstructFluxVal_sub_le`, `NumericalAnalysis.norm_reconstructFluxDeriv_sub_le`.

**Sources**: [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Seal, Güçlü & Christlieb 2013](https://doi.org/10.1007/s10915-013-9787-8), *High-Order Multiderivative Time Integrators for Hyperbolic Conservation Laws*; [Li & Du 2016](https://doi.org/10.1137/15m1052512), *A Two-Stage Fourth Order Time-Accurate Discretization for Lax--Wendroff Type Flow Solvers I. Hyperbolic Conservation Laws*


### Multilevel PFASST V-Cycle and Lagrange Stage-Space Transfers

`PaperLib.NumericalAnalysis.TimeIntegration.MultilevelPFASST` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MultilevelPFASST.lean) · 52 public theorems · 10 definitions · 921 lines

This module formalizes stage-space and global $P$-step Lagrange polynomial transfer operators across collocation grids, inter-step shift coupling and preconditioned fixed-point formulations, the recursive multilevel parallel full approximation scheme in space and time (PFASST) V-cycle for arbitrary level counts `L = levels + 1`, exact fixed-point consistency for fine collocation solutions, and concrete two-level Radau IIA transfer and degree-sharpness examples.

**Main definitions**

- `SpectralDeferredCorrection.lagrangeTransfer`: linear stage-space Lagrange transfer preserving the step initial value (`index 0`) and interpolating the `m₁ + 1` stage values onto `cDst`.
- `SpectralDeferredCorrection.globalTransfer`: global $P$-step lifting of `lagrangeTransfer`.
- `SpectralDeferredCorrection.stepShiftOp`, `SpectralDeferredCorrection.stepShiftLinearMap`: inter-step shift coupling operator `(E ⊗ H)` and its `ℝ`-linear map bundling.
- `SpectralDeferredCorrection.globalInitRHS`: global initial-value right-hand side `b`.
- `SpectralDeferredCorrection.globalOp`, `SpectralDeferredCorrection.globalPrecondSeq`, `SpectralDeferredCorrection.globalPrecondPar`: global collocation operator and sequential / parallel preconditioners.
- `SpectralDeferredCorrection.pfasstCoarseSweep`, `SpectralDeferredCorrection.pfasstVCycle`: recursive multilevel FAS coarse sweep and multilevel PFASST V-cycle on `L = levels + 1` levels.

**Main results**

- `SpectralDeferredCorrection.lagrangeTransfer_const`, `SpectralDeferredCorrection.lagrangeTransfer_self`, `SpectralDeferredCorrection.lagrangeTransfer_last_eq_of_end`, `SpectralDeferredCorrection.lagrangeTransfer_comp_eq_of_le`, `SpectralDeferredCorrection.lagrangeTransfer_comp_eq_id`, `SpectralDeferredCorrection.lagrangeTransfer_eval_poly`, `SpectralDeferredCorrection.norm_lagrangeTransfer_succ_le`: constant, identity, endpoint, polynomial, round-trip exactness (`m₂ ≤ m₁`), and Lebesgue-sum stability bounds for stage-space Lagrange transfers.
- `SpectralDeferredCorrection.globalTransfer_globalInitRHS`, `SpectralDeferredCorrection.globalOp_eq_globalInitRHS_iff`, `SpectralDeferredCorrection.globalPicard_fixedPoint`, `SpectralDeferredCorrection.globalPicard_fixedPoint_iff`, `SpectralDeferredCorrection.globalPicard_fixedPoint_iff_of_inv`: initial-RHS preservation and preconditioned defect-correction fixed-point equivalence.
- `SpectralDeferredCorrection.pfasstCoarseSweep_fixedPoint_of_tau_eq`, `SpectralDeferredCorrection.pfasstVCycle_fixedPoint_of_sol`, `SpectralDeferredCorrection.pfasstVCycle_eq_self_iff_of_levels_zero`: exact FAS fixed-point consistency for multilevel PFASST V-cycles and single-level equivalence.
- `SpectralDeferredCorrection.lagrangeTransfer_radau1_radau2_comp_eq_id`, `SpectralDeferredCorrection.lagrangeTransfer_radau2_radau1_comp_ne`: two-level Radau IIA round-trip exactness and negative degree sharpness when `mCoarse > mFine`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Emmett & Minion 2012](https://doi.org/10.2140/camcos.2012.7.105), *Toward an efficient parallel in time method for partial differential equations*; [Dutt, Greengard & Rokhlin 2000](https://doi.org/10.1023/a:1022338906936), *Spectral Deferred Correction Methods for Ordinary Differential Equations*; [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*


### Block-Bidiagonal Multiple-Shooting Formulation and Nilpotent Preconditioning of Parareal

`PaperLib.NumericalAnalysis.TimeIntegration.MultipleShooting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MultipleShooting.lean) · 63 public theorems · 11 definitions · 1,242 lines

Operator-theoretic formulation of Parareal multiple-shooting time integration over arbitrary real normed spaces $E$: block lower-bidiagonal linear time-stepping operators `blockLowerBidiag` and `blockLowerBidiagOp` on $\ell^2(\mathrm{Fin}\ N; E)$, explicit lower-triangular power inverses `blockLowerTriPowers` and `blockLowerTriPowersOp` computed via sequential forward substitution `forwardSub` without invertibility assumptions on the propagator, unforced and forced shooting right-hand sides `shootingRHS` and `forcedShootingRHS`, exact $C_0$-semigroup orbit characterization, nilpotent preconditioned defect operators `precondDefectOp` satisfying $(\mathrm{precondDefectOp}\ N\ F\ G)^N = 0$, dimension-independent Krylov subspace stabilization at step $N$, equivalence of the Parareal predictor–corrector sweep (`pararealStep`, `pararealPrecondStep`) with preconditioned Richardson iteration converging in at most $N$ iterations to the fine solution, and Hilbert/Banach $L^2$-in-time defect norm bounds.

**Main declarations**

- `NumericalAnalysis.MultipleShooting.blockLowerBidiag`, `NumericalAnalysis.MultipleShooting.blockLowerBidiagOp`, `NumericalAnalysis.MultipleShooting.blockLowerTriPowers`, `NumericalAnalysis.MultipleShooting.blockLowerTriPowersOp`, `NumericalAnalysis.MultipleShooting.forwardSub`, `NumericalAnalysis.MultipleShooting.shootingRHS`, `NumericalAnalysis.MultipleShooting.forcedShootingRHS`, `NumericalAnalysis.MultipleShooting.precondDefectOp`, `NumericalAnalysis.MultipleShooting.pararealStep`, `NumericalAnalysis.MultipleShooting.pararealPrecondStep`: block lower-bidiagonal and lower-triangular power operators, forward substitution, shooting right-hand sides, preconditioned defect operator, and Parareal predictor–corrector sweeps.
- `NumericalAnalysis.MultipleShooting.forwardSub_eq_blockLowerTriPowers`, `NumericalAnalysis.MultipleShooting.blockLowerBidiagOp_comp_blockLowerTriPowersOp`, `NumericalAnalysis.MultipleShooting.blockLowerTriPowersOp_comp_blockLowerBidiagOp`, `NumericalAnalysis.MultipleShooting.blockLowerBidiagEquiv`, `NumericalAnalysis.MultipleShooting.blockLowerBidiagOp_eq_shootingRHS_iff`, `NumericalAnalysis.MultipleShooting.blockLowerBidiagOp_eq_forcedShootingRHS_iff`, `NumericalAnalysis.MultipleShooting.blockLowerBidiagOp_eq_shootingRHS_iff_pow`, `NumericalAnalysis.MultipleShooting.semigroup_orbit_eq_shootingRHS`, `NumericalAnalysis.MultipleShooting.precond_blockLowerBidiag_eq_iff`: unconditional two-sided inversion of the block lower-bidiagonal operator, shooting orbit characterizations, and preconditioned system equivalence.
- `NumericalAnalysis.MultipleShooting.precondDefectOp_apply`, `NumericalAnalysis.MultipleShooting.precondDefectOp_pow_apply_eq_zero_of_lt`, `NumericalAnalysis.MultipleShooting.precondDefectOp_pow_eq_zero`, `NumericalAnalysis.MultipleShooting.krylovSubspace_precond_stabilizes`, `NumericalAnalysis.MultipleShooting.pararealStep_eq_pararealPrecondStep`, `NumericalAnalysis.MultipleShooting.pararealPrecondStep_iterate_eq_of_le`, `NumericalAnalysis.MultipleShooting.pararealStep_iterate_eq_of_le`, `NumericalAnalysis.MultipleShooting.semigroup_pararealStep_iterate_eq_of_le`, `NumericalAnalysis.MultipleShooting.norm_precondDefectOp_le`, `NumericalAnalysis.MultipleShooting.norm_precondDefectOp_le_mul`: explicit lower-triangular defect expansion, index-$N$ nilpotency, dimension-independent Krylov stabilization, finite-step Parareal convergence, and $L^2$-in-time operator norm bounds.

**Sources**: [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Saad 2003](https://doi.org/10.1137/1.9780898718003), *Iterative Methods for Sparse Linear Systems*; [Lions, Maday & Turinici 2001](https://doi.org/10.1016/s0764-4442(00)01793-6), *Résolution d'EDP par un schéma en temps « pararéel »*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*; [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*


### Multirate Discrete Variational Integrators and Lagrange–d'Alembert Mechanics

`PaperLib.NumericalAnalysis.TimeIntegration.MultirateVariationalIntegrator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MultirateVariationalIntegrator.lean) · 38 public theorems · 10 definitions · 1,448 lines

Discrete multirate variational mechanics on real normed spaces `E_s` (slow variables) and `E_f` (fast variables) with macro step count `n_s` and macro-to-micro step ratio `p > 0`:

1. Fast substep trajectory restriction `fastSlice` on `Fin (n_s * p + 1) → E_f`, encoding inter-macro-step continuity `q_k^{f,p} = q_{k+1}^{f,0}`, together with algebraic API lemmas.
2. Multirate discrete action sum `multirateActionSum`, discrete virtual work `multirateVirtualWork`, and fixed-endpoint variations `IsMultirateFixedEndpointVariation`.
3. Forced discrete multirate Euler–Lagrange equations `IsMultirateForcedEulerLagrange` (interior slow nodes, macro-boundary fast nodes, and interior micro nodes), exact first variation `hasDerivAt_multirateActionSum`, and the discrete multirate Lagrange–d'Alembert principle `isStationary_multirateLagrangeDAlembert_iff`.
4. Discrete multirate Legendre transforms (`multirateMomentumSMinus`, `multirateMomentumSPlus`, `multirateMomentumFZeroMinus`, `multirateMomentumFLastPlus`) and momentum matching `isMultirateForcedEulerLagrange_iff_momentum_matching`.
5. Discrete forced Noether's theorem (`multirate_forced_noether_step`, `multirate_forced_noether_telescoping`, and `multirate_forced_noether_conservation`).
6. Non-vacuity and sharpness witnesses on decoupled quadratic multirate oscillators.

**Main declarations**

- Substep trajectories & variations: `fastSlice`, `fastSlice_def`, `fastSlice_zero_zero`, `fastSlice_last_last`, `fastSlice_last_eq_succ_zero`, `multirateActionSum`, `multirateActionSum_def`, `multirateActionSum_zero`, `multirateVirtualWork`, `multirateVirtualWork_def`, `multirateVirtualWork_zero_steps`, `multirateVirtualWork_zero_variation`, `IsMultirateFixedEndpointVariation`, `isMultirateFixedEndpointVariation_def`, `isMultirateFixedEndpointVariation_iff`, `isMultirateFixedEndpointVariation_zero`, `IsMultirateFixedEndpointVariation.add`, `IsMultirateFixedEndpointVariation.smul`, `isMultirateFixedEndpointVariation_singleSlow`, `isMultirateFixedEndpointVariation_singleFast`.
- Forced multirate Euler–Lagrange & Lagrange–d'Alembert principle: `IsMultirateForcedEulerLagrange`, `isMultirateForcedEulerLagrange_iff`, `multirateMomentumSMinus`, `multirateMomentumSMinus_def`, `multirateMomentumSMinus_apply`, `multirateMomentumSPlus`, `multirateMomentumSPlus_def`, `multirateMomentumSPlus_apply`, `multirateMomentumFZeroMinus`, `multirateMomentumFZeroMinus_def`, `multirateMomentumFZeroMinus_apply`, `multirateMomentumFLastPlus`, `multirateMomentumFLastPlus_def`, `multirateMomentumFLastPlus_apply`, `hasDerivAt_multirateActionSum`, `hasDerivAt_multirateActionSum_of_isMultirateFixedEndpointVariation`, `isStationary_multirateLagrangeDAlembert_iff`, `isMultirateForcedEulerLagrange_iff_momentum_matching`.
- Discrete forced Noether's theorem: `multirate_forced_noether_step`, `multirate_forced_noether_telescoping`, `multirate_forced_noether_conservation`.
- Witnesses: `isMultirateForcedEulerLagrange_freeDecoupled_affine`, `not_isStationary_multirateFreeDecoupled_spike`, `not_isMultirateForcedEulerLagrange_microSpike`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Marsden & West 2001](https://doi.org/10.1017/s096249290100006x), *Discrete mechanics and variational integrators*; [Leyendecker & Ober-Blöbaum 2013](https://doi.org/10.1007/978-94-007-5404-1_5), *A Variational Approach to Multirate Integration for Constrained Systems*


### Multiscale Parareal Iteration, Superlinear Contraction, IMEX Relaxation, and Block Partitions

`PaperLib.NumericalAnalysis.TimeIntegration.MultiscaleParareal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/MultiscaleParareal.lean) · 60 public theorems · 10 definitions · 842 lines

This module develops five interlocking components of multiscale and parallel-in-time numerical integration:

1. **Prefix-skipping optimized parareal (`optPararealStep`, `optPararealIter`)**: prefix-preserving parareal predictor–corrector sweeps that freeze already-converged slices $n < k$, exact equivalence with standard parareal (`optPararealIter_eq_pararealIter`), prefix exactness, unconditional finite-horizon convergence, and finite-horizon fixed-point characterization.
2. **Multiscale projection–lifting parareal (`multiscaleFineProp`, `multiscalePararealIter`, `optMultiscalePararealIter`)**: coarse-space parareal iteration driven by lifted-fine-projected slice propagators $u \mapsto P_n(F_n(L_n(u)))$, equivalence of standard and prefix-skipping multiscale iterations, finite-horizon convergence, and exact closure reduction when $P_n \circ F_n \circ L_n = F_{M,n}$.
3. **Superlinear binomial parareal contraction (`norm_pararealIter_sub_seqTraj_le`, `norm_optPararealIter_sub_seqTraj_le`)**: finite-horizon error bound $\|y^k_n - \mathcal{T}_F(y_0)(n)\| \le \binom{n}{k} \varepsilon^k \max(1, L_G)^{n-k} E_0$ on seminormed commutative additive groups and strict error decay for $\varepsilon < 1$.
4. **Algebraic IMEX relaxation convex combination (`imexRelaxUpdate`)**: convex-combination formulation of implicit–explicit relaxation steps, implicit linear-solve equivalence, uniform-in-$\varepsilon$ positivity and convex-hull interval containment, $O(\varepsilon / (\Delta t\,\tau))$ asymptotic-preserving deviation estimate, and $\varepsilon \to 0$ asymptotic-preserving convergence.
5. **Local stability-clamped time step and static block partitions (`clampedTimeStep`, `blockPartitionStart`, `blockPartitionEnd`, `blockPartitionSize`)**: stability-clamped step bounds, exact load-balanced block sizes, endpoint and block-adjacency identities, interval partition union and pairwise disjointness on $\{1, \dots, W\}$, and total work conservation.

**Main declarations**

- `optPararealStep`, `optPararealIter`, `optPararealStep_of_le`, `optPararealStep_succ_of_le`, `optPararealIter_eq_pararealIter`, `optPararealIter_eq_seqTraj_of_le`, `optPararealIter_eq_seqTraj_of_horizon`, `isPararealFixedPointOn_optPararealIter`: prefix-skipping parareal operator, equivalence with `pararealIter`, and finite-step exact convergence.
- `multiscaleFineProp`, `multiscalePararealIter`, `optMultiscalePararealIter`, `optMultiscalePararealIter_eq_multiscalePararealIter`, `multiscalePararealIter_eq_seqTraj_of_le`, `multiscalePararealIter_eq_seqTraj_of_horizon`, `multiscalePararealIter_eq_of_closure`, `optMultiscalePararealIter_eq_of_closure`: projection–lifting multiscale parareal operators, equivalence, convergence, and exact closure reduction.
- `norm_pararealIter_sub_seqTraj_le`, `norm_optPararealIter_sub_seqTraj_le`, `norm_pararealIter_diag_lt_of_lt_one`: superlinear binomial parareal error estimate and strict diagonal contraction.
- `imexRelaxUpdate`, `imexRelaxUpdate_eq_implicit_solve`, `imexRelaxUpdate_nonneg`, `imexRelaxUpdate_mem_Icc`, `imexRelaxUpdate_sub_eqVal`, `abs_imexRelaxUpdate_sub_eqVal_le`, `tendsto_imexRelaxUpdate_zero`: IMEX relaxation convex combination and asymptotic-preserving properties.
- `clampedTimeStep`, `clampedTimeStep_pos`, `clampedTimeStep_le_stab`, `clampedTimeStep_le_max`, `blockPartitionStart`, `blockPartitionEnd`, `blockPartitionSize`, `blockPartitionSize_eq`, `blockPartitionStart_le_succ_blockPartitionEnd`, `blockPartitionStart_succ`, `blockPartitionStart_zero`, `blockPartitionEnd_last`, `biUnion_Icc_blockPartition`, `pairwiseDisjoint_Icc_blockPartition`, `sum_blockPartitionSize`: clamped time step and static block partition identities.

**Sources**: [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Lions, Maday & Turinici 2001](https://doi.org/10.1016/s0764-4442(00)01793-6), *Résolution d'EDP par un schéma en temps « pararéel »*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*; [Maday & Turinici 2002](https://doi.org/10.1016/s1631-073x(02)02467-6), *A parareal in time procedure for the control of partial differential equations*


### Explicit Adams–Bashforth and Adams–Moulton Multistep Methods

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.Adams` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/Adams.lean) · 78 public theorems · 12 definitions · 971 lines

General $k$-step Adams linear multistep methods ($\rho_k(\zeta) = \zeta^k - \zeta^{k-1}$), lag-indexed explicit Adams–Bashforth schemes ($\mathrm{AB}1$–$\mathrm{AB}4$), and the implicit Adams–Moulton trapezoidal scheme ($\mathrm{AM}2$): exact Frobenius companion-matrix power formulas, companion idempotence for $m \ge k - 1$, unit row-sum companion norm $\|C_{\rho_k}^n\|_\infty = 1$, universal zero-stability, consistency characterization via lag-weight sums, exact consistency orders and leading error constants, uniqueness of $\mathrm{AB}2$, multistep $A$-stability separation between $\mathrm{AM}2$ and explicit Adams–Bashforth schemes, and unconditional Banach-space global $O(h^p)$ convergence of explicit Adams–Bashforth methods without upper step-size restrictions.

**Main declarations**

- `LinearMultistep.adamsAlpha`, `LinearMultistep.adamsMethod`, `LinearMultistep.adamsBashforthBeta`, `LinearMultistep.adamsBashforth`, `LinearMultistep.adamsBashforthStep`, `LinearMultistep.ab1`, `LinearMultistep.ab2`, `LinearMultistep.ab3`, `LinearMultistep.ab4`, `LinearMultistep.am2`: general $k$-step Adams and explicit Adams–Bashforth constructors, explicit vector-space step map, canonical explicit schemes $\mathrm{AB}1$–$\mathrm{AB}4$, and implicit trapezoidal method $\mathrm{AM}2$.
- `LinearMultistep.adamsBashforth_step_eq_iff`, `LinearMultistep.existsUnique_adamsBashforth_step_solution`: exact equivalence between the multistep recurrence and the lag-indexed explicit step update, and unconditional unique explicit step solvability.
- `LinearMultistep.rhoPoly_adamsMethod`, `LinearMultistep.satisfiesDahlquistRootCondition_adamsMethod`, `LinearMultistep.companionMatrix_adamsMethod_apply`, `LinearMultistep.companionMatrix_pow_adamsMethod_apply`, `LinearMultistep.companionMatrix_pow_succ_adamsMethod_of_ge`, `LinearMultistep.matrixInfNorm_companionMatrix_pow_adamsMethod`, `LinearMultistep.isZeroStable_adamsMethod`, `LinearMultistep.isZeroStable_adamsBashforth`: generating polynomial, Dahlquist root condition, closed-form companion powers, companion idempotence, exact norm $\|C_{\rho_k}^n\|_\infty = 1$, and universal zero-stability.
- `LinearMultistep.isConsistent_adamsBashforth_iff`, `LinearMultistep.isConvergentOnConstantComplexODEs_adamsBashforth_iff`, `LinearMultistep.isConsistentOfOrder_ab1`, `LinearMultistep.errorConstant_ab1_two`, `LinearMultistep.isConsistentOfOrder_ab2`, `LinearMultistep.errorConstant_ab2_three`, `LinearMultistep.isConsistentOfOrder_two_adamsBashforth_two_iff`, `LinearMultistep.isConsistentOfOrder_ab3`, `LinearMultistep.errorConstant_ab3_four`, `LinearMultistep.isConsistentOfOrder_ab4`, `LinearMultistep.errorConstant_ab4_five`, `LinearMultistep.isConsistentOfOrder_am2`, `LinearMultistep.errorConstant_am2_three`: lag-sum consistency and Dahlquist-convergence characterization, exact orders and error constants, and uniqueness of $\mathrm{AB}2$.
- `LinearMultistep.isMultistepAStable_am2`, `LinearMultistep.not_isMultistepAStable_adamsBashforth`, `LinearMultistep.not_isMultistepAStable_ab2`, `LinearMultistep.exists_real_instability_ab2`: multistep $A$-stability of $\mathrm{AM}2$ versus universal failure of multistep $A$-stability for consistent explicit Adams–Bashforth methods.
- `LinearMultistep.adamsBashforthDefectFactor`, `LinearMultistep.adamsBashforth_global_error_bound`: unconditional global $O(h^p)$ Banach-space convergence bound for explicit Adams–Bashforth methods for every $h > 0$.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*


### Backward Differentiation Formulas: Order, $G$-Stability, and Zero-Instability of $\mathrm{BDF}7$

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.BDF` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/BDF.lean) · 29 public theorems · 8 definitions · 458 lines

Concrete analysis of the Backward Differentiation Formulas ($\mathrm{BDF}k$) and Forward Euler: normalized realizations $\mathrm{BDF}1$–$\mathrm{BDF}3$ and $\mathrm{BDF}7$, exact consistency orders and leading error constants, Dahlquist's Hilbert-space $G$-norm identity and nonlinear dissipative stability of $\mathrm{BDF}1$ and $\mathrm{BDF}2$, zero-stability and multistep $A$-stability of $\mathrm{BDF}1$–$\mathrm{BDF}2$, zero-stability and failure of $A$-stability for $\mathrm{BDF}3$, and zero-instability of $\mathrm{BDF}7$ via Rouché's theorem.

**Main declarations**

- `LinearMultistep.bdfUnnormRho`, `LinearMultistep.bdfUnnormRho_def`, `LinearMultistep.bdf1`, `LinearMultistep.bdf2`, `LinearMultistep.bdf3`, `LinearMultistep.bdf7`, `LinearMultistep.forwardEuler`: unnormalized $\mathrm{BDF}k$ generating polynomials and concrete multistep methods.
- `LinearMultistep.isConsistentOfOrder_bdf1`, `LinearMultistep.errorConstant_two_bdf1`, `LinearMultistep.isConsistentOfOrder_bdf2`, `LinearMultistep.errorConstant_three_bdf2`, `LinearMultistep.isConsistentOfOrder_bdf3`, `LinearMultistep.errorConstant_four_bdf3`: order-$k$ consistency and exact leading error constants.
- `LinearMultistep.bdf2GNorm`, `LinearMultistep.bdf2_g_identity`, `LinearMultistep.bdf1_dissipative_contractive`, `LinearMultistep.bdf2_dissipative_g_stable`: Hilbert-space $G$-stability identity and dissipative contractivity.
- `LinearMultistep.isZeroStable_bdf1`, `LinearMultistep.isMultistepAStable_bdf1`, `LinearMultistep.isZeroStable_bdf2`, `LinearMultistep.isMultistepAStable_bdf2`, `LinearMultistep.isZeroStable_bdf3`, `LinearMultistep.not_isMultistepAStable_bdf3`, `LinearMultistep.exists_root_norm_gt_one_bdfUnnormRho_seven`, `LinearMultistep.not_satisfiesDahlquistRootCondition_bdfUnnormRho_seven`, `LinearMultistep.not_isZeroStable_bdf7`: linear stability classification and $\mathrm{BDF}7$ zero-instability.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Curtiss & Hirschfelder 1952](https://doi.org/10.1073/pnas.38.3.235), *Integration of Stiff Equations*; [Dahlquist 1978](https://doi.org/10.1007/bf01932018), *G-stability is equivalent to A-stability*; [Dahlquist 1956](https://doi.org/10.7146/math.scand.a-10454), *Convergence and stability in the numerical integration of ordinary differential equations*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*; [Calvo, Grande & Grigorieff 1990](https://doi.org/10.1007/bf01386395), *On the zero stability of the variable order variable stepsize BDF-Formulas*


### Linear Multistep Methods: Core Definitions, Consistency, and Taylor Defect Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/Basic.lean) · 38 public theorems · 15 definitions · 509 lines

Flags: 1 formalization caveat

Core definitions for $k$-step linear multistep integrators on vector and Banach spaces—generating polynomials $\rho, \sigma$, algebraic error constants, companion matrices, zero-stability, the Dahlquist root condition, and multistep $A$-stability—together with the polynomial exactness characterization of order-$p$ consistency and the $C^{p+1}$ Banach-space Taylor integral-remainder defect bound.

**Main declarations**

- `LinearMultistep`, `LinearMultistep.rhoPoly`, `LinearMultistep.sigmaPoly`, `LinearMultistep.IsNormalized`, `LinearMultistep.IsExplicit`, `LinearMultistep.multistepDefect`, `LinearMultistep.errorConstant`, `LinearMultistep.IsConsistent`, `LinearMultistep.IsConsistentOfOrder`, `LinearMultistep.companionMatrix`, `LinearMultistep.matrixInfNorm`, `LinearMultistep.IsZeroStable`, `LinearMultistep.SatisfiesDahlquistRootCondition`, `LinearMultistep.stabilityPoly`, `LinearMultistep.IsMultistepAStable`: core multistep structures, stability polynomials, and predicates.
- `LinearMultistep.errorConstant_zero_eq_eval_one`, `LinearMultistep.errorConstant_one_eq_deriv_sub_eval_one`, `LinearMultistep.isConsistent_iff`, `LinearMultistep.isConsistentOfOrder_iff_polynomial_defect_eq_zero`, `LinearMultistep.norm_multistepDefect_le_of_isConsistentOfOrder`: algebraic and polynomial consistency characterizations and Banach-space Taylor defect bound.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Dahlquist 1956](https://doi.org/10.7146/math.scand.a-10454), *Convergence and stability in the numerical integration of ordinary differential equations*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*


### Characteristic Ratio and Order-Sharp Asymptotics for Linear Multistep Methods

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.CharacteristicRatio` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/CharacteristicRatio.lean) · 8 public theorems · 2 definitions · 563 lines

Complex characteristic ratio $\chi_{\mathcal{M}}(z) = \rho(e^z) / \sigma(e^z)$ of a $k$-step linear multistep method $\mathcal{M} = (\alpha, \beta)$, general $N$-th order Taylor expansion of $\rho(e^z) - z \sigma(e^z)$ around $z = 0$ in terms of the Dahlquist error constants $C_q(\mathcal{M})$, asymptotic expansion of $\chi_{\mathcal{M}}(z) - z$ and its leading term under order-$p$ consistency and $\sigma(1) \ne 0$, real step-size specializations $\chi_{\mathcal{M}}(\lambda h) - \lambda h = O(h^{p+1})$ and $\chi_{\mathcal{M}}(\lambda h) / h - \lambda = O(h^p)$, and exact order sharpness when $C_{p+1}(\mathcal{M}) \ne 0$.

**Main declarations**

- `LinearMultistep.characteristicRatio`, `LinearMultistep.characteristicRatio_def`, `LinearMultistep.characteristicRatio_apply`: characteristic ratio $\rho(e^z) / \sigma(e^z)$.
- `LinearMultistep.aeval_rhoPoly_sub_mul_sigmaPoly_exp_sub_isBigO`: general Taylor remainder bound $\rho(e^z) - z \sigma(e^z) - \sum_{q=0}^N C_q(\mathcal{M}) z^q = O(\|z\|^{N+1})$ as $z \to 0$.
- `LinearMultistep.characteristicRatio_sub_isBigO`, `LinearMultistep.characteristicRatio_sub_leading_isBigO`: complex neighborhood asymptotics $\chi_{\mathcal{M}}(z) - z = O(\|z\|^{p+1})$ and $\chi_{\mathcal{M}}(z) - z - \frac{C_{p+1}(\mathcal{M})}{\sigma(1)} z^{p+1} = O(\|z\|^{p+2})$.
- `LinearMultistep.characteristicRatio_scale_sub_isBigO`, `LinearMultistep.characteristicRatio_scale_div_sub_isBigO`: real step-size specializations along $h \to 0$ and $h \to 0$ ($h \ne 0$).
- `LinearMultistep.not_characteristicRatio_sub_isBigO_succ`: sharpness showing $\chi_{\mathcal{M}}(\lambda h) - \lambda h \notin O(h^{p+2})$ when $C_{p+1}(\mathcal{M}) \ne 0$ and $\lambda \ne 0$.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*


### Complex Polynomial Dahlquist Root Condition and Homogeneous Recurrence Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.ComplexRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/ComplexRoot.lean) · 4 public theorems · 2 definitions · 355 lines

Uniform remainder coefficient bounds `(X ^ n %ₘ P).coeff j` and homogeneous linear-recurrence stability estimates for monic complex polynomials `P : ℂ[X]` (and non-monic complex-coefficient recurrences with nonzero leading coefficient) satisfying `LinearMultistep.SatisfiesDahlquistRootCondition P`.

**Main declarations**

- `Polynomial.exists_norm_X_pow_modByMonic_le_of_satisfiesDahlquistRootCondition`: uniform `ℂ`-norm bound on all coefficients of `X ^ n %ₘ P` when `P` is monic and satisfies the Dahlquist root condition.
- `LinearMultistep.eval_complex_recurrence_eq_modByMonic`: exact representation of `u n` via `(X ^ n %ₘ P).coeff` and the initial tuple `(u 0, ..., u (d - 1))`.
- `LinearMultistep.exists_complex_homogeneous_recurrence_bound`: uniform constant `C ≥ 1` bounding `‖u n‖ ≤ C * ‖fun r : Fin d ↦ u r‖` for every homogeneous complex recurrence solution of `P`.
- `LinearMultistep.exists_complex_recurrence_bound_of_leading_ne_zero`: uniform finite-horizon stability estimate for complex-coefficient recurrences `∑ j, c j * u (m + j) = 0` with `c (Fin.last d) ≠ 0`.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Dahlquist 1956](https://doi.org/10.7146/math.scand.a-10454), *Convergence and stability in the numerical integration of ordinary differential equations*; [Miller 1971](https://doi.org/10.1093/imamat/8.3.397), *On the Location of Zeros of Certain Classes of Polynomials with Applications to Numerical Analysis*


### Dahlquist Zero-Stability Equivalence and Multistep Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.Dahlquist` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/Dahlquist.lean) · 10 public theorems · 3 definitions · 905 lines

Dahlquist's fundamental theory for normalized $k$-step linear multistep methods on Banach spaces: the equivalence between uniform companion-matrix power boundedness (zero-stability) and the Dahlquist root condition over $\mathbb{C}$, Banach-contraction solvability of implicit steps, the global $O(h^p)$ error estimate under zero-stability and consistency, and necessity of zero-stability and consistency from convergence on constant complex scalar ODEs.

**Main declarations**

- `LinearMultistep.isZeroStable_iff_satisfiesDahlquistRootCondition`: Dahlquist root-condition characterization of zero-stability.
- `LinearMultistep.existsUnique_step_solution`: Banach-contraction solvability of implicit multistep equations when $|h|\,|\beta_k|\,L < 1$.
- `LinearMultistep.global_error_bound_of_isZeroStable`: global $O(h^p)$ Banach-space error bound via an adapted companion norm and discrete Grönwall envelope.
- `LinearMultistep.IsConvergentOnConstantComplexODEs`, `LinearMultistep.isConvergentOnConstantComplexODEs_def`, `LinearMultistep.isConvergentOnConstantComplexODEs_iff`, `LinearMultistep.isZeroStable_and_isConsistent_of_convergent`, `LinearMultistep.isConvergentOnConstantComplexODEs_of_isZeroStable_of_isConsistent`, `LinearMultistep.isConvergentOnConstantComplexODEs_iff_isZeroStable_and_isConsistent`, `LinearMultistep.exists_isConvergentOnConstantComplexODEs`, `LinearMultistep.exists_not_isConvergentOnConstantComplexODEs`: necessity, sufficiency, equivalence, and separation witnesses for convergence on constant complex scalar ODEs.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Dahlquist 1956](https://doi.org/10.7146/math.scand.a-10454), *Convergence and stability in the numerical integration of ordinary differential equations*


### Real Fejér–Riesz Spectral Factorization and Positive-Real Harmonic Principle

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.FejerRiesz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/FejerRiesz.lean) · 13 public theorems · 1 definitions · 904 lines

Complex-polynomial and harmonic-analysis infrastructure for spectral factorization on the unit circle and exterior positive-real continuation:

**Main declarations**

- `Polynomial.revPoly`, `Polynomial.coeff_revPoly_le`, `Polynomial.coeff_revPoly_gt`, `Polynomial.natDegree_revPoly_le`, `Polynomial.revPoly_revPoly`, `Polynomial.revPoly_mul`, `Polynomial.revPoly_add`, `Polynomial.revPoly_smul`, `Polynomial.aeval_mul_revPoly_exp_I`, `Polynomial.exp_phase_symm_form`, `Polynomial.sum_diag_coeff_eq_coeff_mul_revPoly`: degree-$k$ reciprocal polynomial $P^{\mathrm{rev}}(z) = z^k P(z^{-1})$ and its Toeplitz diagonal-sum identity.
- `Polynomial.injOn_exp_Ioo`: injectivity of $\theta \mapsto e^{i\theta}$ on unit-length open intervals.
- `Polynomial.exists_real_fejerRiesz_factorization`: real Fejér–Riesz spectral factorization of $\mathrm{Re}(P(e^{i\theta})\overline{Q(e^{i\theta})}) \ge 0$ into $|\delta(e^{i\theta})|^2$.
- `Polynomial.re_div_pos_of_unitCircle_nonneg`: exterior positive-real harmonic principle on $\{|\zeta| > 1\}$ from non-negativity on the unit circle and positivity at $\infty$.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; Rudin 1991, *Functional Analysis*; [Fejér 1916](https://doi.org/10.1515/crll.1916.146.53), *Über trigonometrische Polynome*; [Dahlquist 1978](https://doi.org/10.1007/bf01932018), *G-stability is equivalent to A-stability*


### Dahlquist $G$-Stability, $G$-Norms, and Implicit Discrete Grönwall Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.GStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/GStability.lean) · 14 public theorems · 4 definitions · 990 lines

Quadratic-form $G$-norm infrastructure, Dahlquist's $G$-stability theorem on arbitrary real inner product spaces, implicit discrete Grönwall inequalities with dissipation sums, and positive / sharpness witnesses on $\mathbb{R}$.

**Main declarations**

- `LinearMultistep.gNormSq`, `LinearMultistep.gNormSq_def`, `LinearMultistep.gNormSq_zero`, `LinearMultistep.gNormSq_neg`, `LinearMultistep.gNormSq_smul`, `LinearMultistep.gNormSq_nonneg_of_posDef`, `LinearMultistep.gNormSq_eq_zero_iff_of_posDef`, `LinearMultistep.exists_pos_le_gNormSq_of_posDef`, `LinearMultistep.exists_gNormSq_le_of_posDef`: $G$-norm quadratic form and spectral bounds.
- `LinearMultistep.dahlquist_g_stability`: Dahlquist's $G$-stability theorem.
- `LinearMultistep.discrete_gronwall_dissipation_implicit_Icc`, `LinearMultistep.discrete_gronwall_dissipation_implicit`, `LinearMultistep.discrete_gronwall_cumulative_implicit`: implicit discrete Grönwall bounds.
- `LinearMultistep.exists_gStability_witness_bdf1`, `LinearMultistep.not_exists_posDef_gStability_of_neg_bdf1`: non-vacuity and sharpness witnesses.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Dahlquist 1978](https://doi.org/10.1007/bf01932018), *G-stability is equivalent to A-stability*


### Schur and von Neumann Stability Polynomials, Quadratic Criteria, and Two-Step Recurrences

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.SchurVonNeumann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/SchurVonNeumann.lean) · 27 public theorems · 3 definitions · 823 lines

Classical root-stability hierarchy for polynomials over $\mathbb{C}$-algebras, exact real quadratic criteria, two-step scalar recurrence boundedness, and reciprocal spatial root splitting, proved under standard Lean axioms:

1. **Stability hierarchy**: `LinearMultistep.IsSchurPolynomial` ($|\zeta| < 1$) implies `LinearMultistep.SatisfiesDahlquistRootCondition`, which implies `LinearMultistep.IsVonNeumannPolynomial` ($|\zeta| \le 1$).
2. **Real quadratic criteria**: for `LinearMultistep.quadraticStabilityPoly` $P_{b, c}(X) = X^2 - 2 b X + c$ ($b, c \in \mathbb{R}$), exact algebraic characterizations of Schur stability, von Neumann stability, and the Dahlquist root condition.
3. **Two-step recurrence boundedness**: uniform boundedness of all solutions of $u_{n + 2} - 2 b u_{n + 1} + c u_n = 0$ on $\mathbb{N}$ is equivalent to the Dahlquist root condition on $X^2 - 2 b X + c$ over both $\mathbb{C}$ and $\mathbb{R}$.
4. **Reciprocal spatial quadratics**: when $\kappa^2 - 2 b \kappa + 1 = 0$ has no unit-circle roots, there exists a root with $0 < |\kappa| < 1$ and $\kappa \ne \kappa^{-1}$, and bounded half-line solutions equal $\varphi_0 \kappa^m$.

**Main declarations**

- `LinearMultistep.IsSchurPolynomial`, `LinearMultistep.IsVonNeumannPolynomial`, `LinearMultistep.IsSchurPolynomial.satisfiesDahlquistRootCondition`, `LinearMultistep.SatisfiesDahlquistRootCondition.isVonNeumannPolynomial`, `LinearMultistep.IsSchurPolynomial.isVonNeumannPolynomial`.
- `LinearMultistep.quadraticStabilityPoly`, `LinearMultistep.monic_quadraticStabilityPoly`, `LinearMultistep.natDegree_quadraticStabilityPoly`, `LinearMultistep.aeval_quadraticStabilityPoly`, `LinearMultistep.derivative_quadraticStabilityPoly`.
- `LinearMultistep.isSchurPolynomial_quadraticStabilityPoly_iff`, `LinearMultistep.satisfiesDahlquistRootCondition_quadraticStabilityPoly_iff`, `LinearMultistep.isVonNeumannPolynomial_quadraticStabilityPoly_iff`, `LinearMultistep.satisfiesDahlquistRootCondition_quadraticStabilityPoly_of_abs_lt_one`, `LinearMultistep.satisfiesDahlquistRootCondition_quadraticStabilityPoly_one_iff`, `LinearMultistep.norm_eq_one_of_quadratic_one`, `LinearMultistep.forall_norm_eq_one_quadratic_one_iff`.
- `LinearMultistep.bounded_twoStep_complex_iff_satisfiesDahlquistRootCondition`, `LinearMultistep.bounded_twoStep_iff_satisfiesDahlquistRootCondition`.
- `LinearMultistep.exists_subUnit_root_of_no_unit_root`, `LinearMultistep.eq_pow_of_bounded_right_twoStep`, `LinearMultistep.eq_pow_of_bounded_left_twoStep`.
- `LinearMultistep.exists_satisfiesDahlquistRootCondition_not_isSchurPolynomial`, `LinearMultistep.exists_isVonNeumannPolynomial_not_satisfiesDahlquistRootCondition`.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Miller 1971](https://doi.org/10.1093/imamat/8.3.397), *On the Location of Zeros of Certain Classes of Polynomials with Applications to Numerical Analysis*; [Dahlquist 1956](https://doi.org/10.7146/math.scand.a-10454), *Convergence and stability in the numerical integration of ordinary differential equations*


### Linear Multistep Stability Regions, Adams–Moulton Schemes, and Leap-Frog

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.StabilityRegion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/StabilityRegion.lean) · 56 public theorems · 5 definitions · 466 lines

Complex absolute stability regions $\mathcal{S}(\mathcal{M})$ and boundary-locus membership for linear multistep methods, concrete higher-order step-indexed implicit Adams–Moulton methods (`adamsMoulton2`–`adamsMoulton4`, $k = 2, 3, 4$, orders $3, 4, 5$) and explicit $2$-step Leap-Frog ($\mathrm{LF}$), generating-polynomial evaluation identities for $\mathrm{AB}2$–$\mathrm{AB}4$, the $1$-step order-$2$ trapezoidal rule (`am2`), `adamsMoulton2`–`adamsMoulton4`, and $\mathrm{LF}$, exact consistency orders, error constants, zero-stability, and stability-region characterizations.

**Main declarations**

- `LinearMultistep.adamsMoulton2`, `LinearMultistep.adamsMoulton3`, `LinearMultistep.adamsMoulton4`, `LinearMultistep.leapFrog`: step-indexed implicit Adams–Moulton schemes ($k = 2, 3, 4$, orders $3, 4, 5$) and explicit Leap-Frog ($\mathrm{LF}$).
- `LinearMultistep.aeval_rhoPoly_ab2`, `LinearMultistep.aeval_rhoPoly_ab3`, `LinearMultistep.aeval_rhoPoly_ab4`, `LinearMultistep.aeval_rhoPoly_am2`, `LinearMultistep.aeval_rhoPoly_adamsMoulton2`, `LinearMultistep.aeval_rhoPoly_adamsMoulton3`, `LinearMultistep.aeval_rhoPoly_adamsMoulton4`, `LinearMultistep.aeval_rhoPoly_leapFrog`, `LinearMultistep.aeval_sigmaPoly_ab2`, `LinearMultistep.aeval_sigmaPoly_ab3`, `LinearMultistep.aeval_sigmaPoly_ab4`, `LinearMultistep.aeval_sigmaPoly_am2`, `LinearMultistep.aeval_sigmaPoly_adamsMoulton2`, `LinearMultistep.aeval_sigmaPoly_adamsMoulton3`, `LinearMultistep.aeval_sigmaPoly_adamsMoulton4`, `LinearMultistep.aeval_sigmaPoly_leapFrog`, `LinearMultistep.sigmaPoly_eval_one_ab2`, `LinearMultistep.sigmaPoly_eval_one_ab3`, `LinearMultistep.sigmaPoly_eval_one_ab4`, `LinearMultistep.sigmaPoly_eval_one_am2`, `LinearMultistep.sigmaPoly_eval_one_adamsMoulton2`, `LinearMultistep.sigmaPoly_eval_one_adamsMoulton3`, `LinearMultistep.sigmaPoly_eval_one_adamsMoulton4`, `LinearMultistep.sigmaPoly_eval_one_leapFrog`: complex generating-polynomial formulas.
- `LinearMultistep.isConsistentOfOrder_adamsMoulton2`, `LinearMultistep.errorConstant_four_adamsMoulton2`, `LinearMultistep.isConsistentOfOrder_adamsMoulton3`, `LinearMultistep.errorConstant_five_adamsMoulton3`, `LinearMultistep.isConsistentOfOrder_adamsMoulton4`, `LinearMultistep.errorConstant_six_adamsMoulton4`, `LinearMultistep.isConsistentOfOrder_leapFrog`, `LinearMultistep.errorConstant_three_leapFrog`, `LinearMultistep.isZeroStable_adamsMoulton2`, `LinearMultistep.isZeroStable_adamsMoulton3`, `LinearMultistep.isZeroStable_adamsMoulton4`, `LinearMultistep.isZeroStable_leapFrog`: consistency orders, leading error constants, and zero-stability.
- `LinearMultistep.absStabilityRegion`, `LinearMultistep.absStabilityRegion_def`, `LinearMultistep.mem_absStabilityRegion_iff`, `LinearMultistep.isMultistepAStable_iff_leftHalfPlane_subset_absStabilityRegion`, `LinearMultistep.mem_absStabilityRegion_am2_iff`, `LinearMultistep.absStabilityRegion_leapFrog`, `LinearMultistep.not_isMultistepAStable_leapFrog`, `LinearMultistep.not_mem_absStabilityRegion_of_eval_eq_zero_norm_ge_one`, `LinearMultistep.mem_frontier_absStabilityRegion_of_mem_closure`: absolute stability regions, characterizations of the $1$-step trapezoidal rule (`am2`) and $\mathrm{LF}$, and boundary locus.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*


### Variable-Step BDF2 Method and Discrete Orthogonal Convolution Kernels

`PaperLib.NumericalAnalysis.TimeIntegration.Multistep.VariableBDF2` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Multistep/VariableBDF2.lean) · 54 public theorems · 5 definitions · 1,233 lines

Flags: 3 formalization caveats

This module develops the variable-step second-order backward differentiation formula ($\mathrm{BDF}2$, initialized by backward Euler $\mathrm{BDF}1$ at $n = 1$) together with its discrete orthogonal convolution (DOC) kernels following Liao–Zhang (Math. Comput. 90, 2021), Liao–Ji–Wang–Zhang (J. Sci. Comput. 92, 2022), and Di–Wei–Zhang–Zhao (J. Sci. Comput. 92, 2022).

**Main declarations**

- `NumericalAnalysis.VariableBDF2.stepRatio`, `NumericalAnalysis.VariableBDF2.bdf2Kernel`, `NumericalAnalysis.VariableBDF2.bdf2Diff`: adjacent step ratios $r_k = \tau_k / \tau_{k-1}$, variable-step $\mathrm{BDF}2$ convolution weights $b^{(n)}_j$, and the vector-space difference operator $D_2 w^n$ with its linearity and linear-map commutation API.
- `NumericalAnalysis.VariableBDF2.docRatio`, `NumericalAnalysis.VariableBDF2.docKernel`, `NumericalAnalysis.VariableBDF2.sum_docKernel_mul_bdf2Kernel`, `NumericalAnalysis.VariableBDF2.sum_bdf2Kernel_mul_docKernel`, `NumericalAnalysis.VariableBDF2.sum_docKernel_smul_bdf2Diff`: DOC kernels $\theta^{(n)}_j$, left and right orthogonality identities, and exact vector-space inversion $\sum_{m=1}^n \theta^{(n)}_{n-m} D_2 w^m = w^n - w^{n-1}$.
- `NumericalAnalysis.VariableBDF2.docKernel_pos`, `NumericalAnalysis.VariableBDF2.sum_docKernel_row`, `NumericalAnalysis.VariableBDF2.sum_sum_docKernel`, `NumericalAnalysis.VariableBDF2.sum_docKernel_col_le`: strict positivity, exact row and double summation identities, and the $2 \tau_{\max}$ column-sum estimate.
- `NumericalAnalysis.VariableBDF2.bdf2_ratio_cubic_nonneg`, `NumericalAnalysis.VariableBDF2.bdf2Kernel_posSemidef`, `NumericalAnalysis.VariableBDF2.docKernel_posSemidef`, `NumericalAnalysis.VariableBDF2.docKernel_sum_posSemidef`: elementary algebraic proof of positive semi-definiteness of the $\mathrm{BDF}2$ and DOC kernels under $r_k \le 4.8645$.
- `NumericalAnalysis.VariableBDF2.variableStep_discrete_gronwall`: variable-step discrete Grönwall inequality via `discrete_gronwall_exp_sum`.
- `NumericalAnalysis.VariableBDF2.bdf1_truncation_error_derivWithin_le`, `NumericalAnalysis.VariableBDF2.bdf1_truncation_error_le`, `NumericalAnalysis.VariableBDF2.bdf2_truncation_error_derivWithin_le`, `NumericalAnalysis.VariableBDF2.bdf2_truncation_error_le`, `NumericalAnalysis.VariableBDF2.bdf2_truncation_error_le_max`: Peano-kernel temporal truncation error bounds for $\mathrm{BDF}1$ startup and variable-step $\mathrm{BDF}2$.
- `NumericalAnalysis.VariableBDF2.docKernel_nonuniform_witness`, `NumericalAnalysis.VariableBDF2.bdf2Kernel_posSemidef_sharp`, `NumericalAnalysis.VariableBDF2.docKernel_posSemidef_sharp`: nonuniform non-vacuity witness and step-ratio sharpness counterexamples.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Liao, Ji & Zhang 2020](https://doi.org/10.1093/imanum/draa075), *An adaptive BDF2 implicit time-stepping method for the phase field crystal model*; [Liao, Ji, Wang & Zhang 2022](https://doi.org/10.1007/s10915-022-01861-4), *Mesh-Robustness of an Energy Stable BDF2 Scheme with Variable Steps for the Cahn–Hilliard Model*; [Li & Liao 2022](https://doi.org/10.1137/21m1462398), *Stability of Variable-Step BDF2 and BDF3 Methods*


### Newmark-$\beta$ Consistency, Discrete Energy Stability, Adjoint Stepping, and Realizations

`PaperLib.NumericalAnalysis.TimeIntegration.Newmark` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Newmark.lean) · 95 public theorems · 21 definitions · 949 lines

This module develops polynomial local truncation consistency, unconditional discrete mechanical energy stability, backward-in-time adjoint stepping and discrete time-reversal duality, and concrete coupled two-degree-of-freedom oscillator realizations for Newmark-$\beta$ and Chung–Hulbert generalized-$\alpha$ time integration:

1. **Second-Order Consistency and Unconditional Discrete Energy Stability**: cubic test trajectories (`cubicTrajectory`, `cubicVelocity`, `cubicAcceleration`), exact cubic local truncation error formulas and quadratic exactness for general Newmark updates, cubic velocity exactness and displacement truncation error for constant-average-acceleration Newmark, the trapezoidal kinematic identities, discrete mechanical energy (`discreteMechanicalEnergy`), and exact one-step energy balance, undamped conservation, and unconditional energy dissipation.
2. **Backward-in-Time Adjoint Newmark Stepping and Time-Reversal Duality**: discrete time-reversed trajectories (`timeRevDispl`, `timeRevVel`, `timeRevAccel`), the backward scheme (`GeneralizedAlphaScheme.backward`) and backward predictors, correctors, and updates, forward and backward step relations (`GeneralizedAlphaScheme.IsForwardNewmarkStep`, `GeneralizedAlphaScheme.IsBackwardNewmarkStep`), velocity-sign duality, single-step and $N$-step time-reversal equivalences, and adjoint/backward-damped effective linear systems (`GeneralizedAlphaScheme.adjointEffectiveMatrix`, `GeneralizedAlphaScheme.backwardEffectiveMatrix`).
3. **Concrete Coupled Oscillator Realizations and Examples**: explicit examples of satisfied and unsatisfied forward and backward Newmark steps on nontrivial vector spaces, and the coupled two-degree-of-freedom oscillator matrices (`coupledMassMatrix`, `coupledDampingMatrix`, `coupledStiffnessMatrix`) with symmetry, positive definiteness/semidefiniteness, and positive-definite Chung–Hulbert effective operators.

**Main declarations**

- `cubicTrajectory`, `cubicVelocity`, `cubicAcceleration`, `discreteMechanicalEnergy`
- `GeneralizedAlphaScheme.displUpdate_sub_cubicTrajectory`, `GeneralizedAlphaScheme.velUpdate_sub_cubicVelocity`, `velUpdate_averageAccelerationScheme_cubic_exact`, `displUpdate_averageAccelerationScheme_sub_cubicTrajectory`, `velUpdate_averageAccelerationScheme_sub`, `displUpdate_averageAccelerationScheme_sub`
- `discreteMechanicalEnergy_averageAccelerationScheme_sub`, `discreteMechanicalEnergy_averageAccelerationScheme_eq_of_damping_zero`, `discreteMechanicalEnergy_averageAccelerationScheme_le`
- `timeRevDispl`, `timeRevVel`, `timeRevAccel`, `GeneralizedAlphaScheme.backward`, `GeneralizedAlphaScheme.backwardDisplPred`, `GeneralizedAlphaScheme.backwardVelPred`, `GeneralizedAlphaScheme.backwardDisplCorr`, `GeneralizedAlphaScheme.backwardVelCorr`, `GeneralizedAlphaScheme.backwardDisplUpdate`, `GeneralizedAlphaScheme.backwardVelUpdate`
- `GeneralizedAlphaScheme.IsForwardNewmarkStep`, `GeneralizedAlphaScheme.IsBackwardNewmarkStep`, `GeneralizedAlphaScheme.isBackwardNewmarkStep_iff_neg`, `GeneralizedAlphaScheme.isForwardNewmarkStep_timeRev_iff`, `GeneralizedAlphaScheme.adjointEffectiveMatrix`, `GeneralizedAlphaScheme.backwardEffectiveMatrix`
- `GeneralizedAlphaScheme.exists_isForwardNewmarkStep`, `GeneralizedAlphaScheme.exists_not_isForwardNewmarkStep`, `GeneralizedAlphaScheme.exists_isBackwardNewmarkStep`, `GeneralizedAlphaScheme.exists_not_isBackwardNewmarkStep`
- `coupledMassMatrix`, `coupledDampingMatrix`, `coupledStiffnessMatrix`, `posDef_effectiveMassMatrix_coupled`, `posDef_accelEffectiveMatrix_coupled`

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Chung & Hulbert 1993](https://doi.org/10.1115/1.2900803), *A Time Integration Algorithm for Structural Dynamics With Improved Numerical Dissipation: The Generalized-α Method*; [Hilber, Hughes & Taylor 1977](https://doi.org/10.1002/eqe.4290050306), *Improved numerical dissipation for time integration algorithms in structural dynamics*; [Kane, Marsden, Ortiz & West 2000](https://doi.org/10.1002/1097-0207(20001210)49:10<1295::aid-nme993>3.0.co;2-w), *Variational integrators and the Newmark algorithm for conservative and dissipative mechanical systems*; [Krenk 2006](https://doi.org/10.1016/j.cma.2005.12.001), *Energy conservation in Newmark based time integration algorithms*


### Newmark-Beta Time-Integration Schemes, Algebraic Equivalence, and Energy Balance

`PaperLib.NumericalAnalysis.TimeIntegration.NewmarkBeta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/NewmarkBeta.lean) · 54 public theorems · 9 definitions · 841 lines

Flags: 4 formalization caveats

Reusable module-space and inner-product-space infrastructure for the two-parameter Newmark-$\beta$ time-stepping family advancing displacement $x_0$, velocity $v_0$, and acceleration $a_0$ across step size $\Delta t$ via $$v_1 = v_0 + \Delta t\bigl((1 - \gamma) a_0 + \gamma a_1\bigr), \qquad x_1 = x_0 + \Delta t\, v_0 + \Delta t^2\bigl((\tfrac{1}{2} - \beta) a_0 + \beta a_1\bigr).$$

**Main definitions**

- `NumericalAnalysis.newmarkDeltaT`, `NumericalAnalysis.newmarkDeltaTT`: first- and second-order Newmark displacement transfer factors $\gamma / (\beta \Delta t)$ and $1 / (\beta \Delta t^2)$.
- `NumericalAnalysis.newmarkVelocityStep`, `NumericalAnalysis.newmarkDisplacementStep`: kinematic Newmark velocity and displacement step formulas over a real vector space.
- `NumericalAnalysis.newmarkAccelUpdate`, `NumericalAnalysis.newmarkVelocityUpdate`: displacement-form Newmark acceleration and velocity update formulas.
- `NumericalAnalysis.newmarkMechanicalEnergy`, `NumericalAnalysis.newmarkModifiedEnergy`: discrete mechanical energy and modified algorithmic Newmark energy for bilinear forms $M, K$.
- `NumericalAnalysis.innerOperatorForm`: bilinear form $(u, w) \mapsto \langle A u, w \rangle$ induced by a linear operator $A$ on a real inner product space.

**Main results**

- `NumericalAnalysis.newmark_displacementStep_iff_accelUpdate`, `NumericalAnalysis.newmark_velocityStep_accelUpdate`, `NumericalAnalysis.newmark_step_iff_updates`, `NumericalAnalysis.newmark_averageAccel_relations`: exact equivalence between the kinematic Newmark step equations and displacement-form updates for $\beta \ne 0$, $\Delta t \ne 0$, and trapezoidal divided-difference identities at $(\gamma, \beta) = (1/2, 1/4)$.
- `NumericalAnalysis.newmark_mechanicalEnergy_diff_identity`, `NumericalAnalysis.newmark_energy_diff_identity`, `NumericalAnalysis.newmark_mechanicalEnergy_diff_of_beta_eq`, `NumericalAnalysis.newmark_averageAccel_energy_eq`, `NumericalAnalysis.newmark_modifiedEnergy_le`, `NumericalAnalysis.newmark_mechanicalEnergy_le_of_beta_eq`, `NumericalAnalysis.newmark_mechanicalEnergy_le_initial_modifiedEnergy`, `NumericalAnalysis.newmark_averageAccel_trajectory_energy_eq`, `NumericalAnalysis.newmark_modifiedEnergy_trajectory_le`, `NumericalAnalysis.newmark_hilbert_averageAccel_energy_eq`, `NumericalAnalysis.newmark_hilbert_modifiedEnergy_le`: exact one-step and multi-step mechanical and modified energy balance identities, exact conservation at $(\gamma, \beta) = (1/2, 1/4)$, unconditional dissipation for $\gamma \ge 1/2$ and $\beta \ge \gamma / 2$, and Hilbert-space operator realizations.
- `NumericalAnalysis.newmark_harmonicOscillator_energy_eq`, `NumericalAnalysis.exists_newmark_harmonicOscillator_witness`, `NumericalAnalysis.exists_newmark_nonConservation_counterexample`, `NumericalAnalysis.exists_newmark_mechanicalEnergy_growth_witness`, `NumericalAnalysis.exists_newmark_strictDissipation_witness`: concrete scalar harmonic-oscillator conservation, non-conservation, mechanical-energy growth, and strict-dissipation witnesses.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Kane, Marsden, Ortiz & West 2000](https://doi.org/10.1002/1097-0207(20001210)49:10<1295::aid-nme993>3.0.co;2-w), *Variational integrators and the Newmark algorithm for conservative and dissipative mechanical systems*; [Wood, Bossak & Zienkiewicz 1980](https://doi.org/10.1002/nme.1620151011), *An alpha modification of Newmark's method*; [Krenk 2006](https://doi.org/10.1016/j.cma.2005.12.001), *Energy conservation in Newmark based time integration algorithms*


### Non-Autonomous One-Step Numerical Methods: Stability and Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.NonautonomousOneStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/NonautonomousOneStep.lean) · 40 public theorems · 4 definitions · 676 lines

Flags: 1 formalization caveat

Discrete Grönwall stability and convergence theory for non-autonomous step-indexed one-step time integrators `y_{m+1} = Φ m h (y_m)` on normed real vector spaces (Gautschi's theorems on stability and consistency-implies-convergence, generalized with an additive coupled-system perturbation rate `η`), together with explicit non-autonomous Euler specialization, autonomous iteration bridges, and concrete non-vacuity and sharpness witnesses.

**Main declarations**

- `NumericalAnalysis.nonautonomousRollout`, `NumericalAnalysis.nonautonomousRollout_congr`, `NumericalAnalysis.nonautonomousRollout_const_eq_iterate`: step-indexed non-autonomous rollout `Nat.rec y₀ (fun m y ↦ Φ m h y)`, congruence, and autonomous `Function.iterate` bridge.
- `NumericalAnalysis.nonautonomousIncrement`, `NumericalAnalysis.nonautonomousIncrement_const`, `NumericalAnalysis.eq_add_smul_nonautonomousIncrement`, `NumericalAnalysis.HasStepLipschitzIncrement`, `NumericalAnalysis.hasStepLipschitzIncrement_const`, `NumericalAnalysis.HasStepLipschitzIncrement.norm_sub_le`: step-indexed increment map, step reconstruction, uniform step-index Lipschitz increment predicate over `[0, N)`, and induced one-step `(1 + h * Λ)` Lipschitz bound.
- `NumericalAnalysis.norm_nonautonomousRollout_sub_le_geom_sum`, `NumericalAnalysis.norm_nonautonomousRollout_sub_le_gronwallEnvelope`, `NumericalAnalysis.norm_nonautonomousRollout_sub_perturbed_le_geom_sum`, `NumericalAnalysis.norm_nonautonomousRollout_sub_perturbed_le_gronwallEnvelope`, `NumericalAnalysis.norm_nonautonomous_stepPerturbed_sub_le_geom_sum`, `NumericalAnalysis.norm_nonautonomous_stepPerturbed_sub_le_gronwallEnvelope`, `NumericalAnalysis.norm_nonautonomousRollout_sub_rollout_le_gronwallEnvelope`: Gautschi stability theorems in finite geometric-sum and `gronwallEnvelope` forms for additive perturbations `δ m` and step-map perturbations `Φ₁` vs `Φ₂`.
- `NumericalAnalysis.norm_nonautonomousRollout_sub_exact_le_geom_sum`, `NumericalAnalysis.norm_nonautonomousRollout_sub_exact_le_gronwallEnvelope`, `NumericalAnalysis.norm_nonautonomousRollout_sub_exact_le_gronwallEnvelope_of_hasStepLipschitz`, `NumericalAnalysis.nonautonomousEulerStep`, `NumericalAnalysis.norm_nonautonomousEulerStep_sub_le_abs`, `NumericalAnalysis.norm_nonautonomousEulerStep_sub_le`, `NumericalAnalysis.hasStepLipschitzIncrement_nonautonomousEulerStep`, `NumericalAnalysis.norm_nonautonomousEulerStep_rollout_sub_exact_le_gronwallEnvelope`: consistency-plus-stability global convergence with local defect bound `C_loc * h ^ (p + 1) + h * η` and first-order specialization to non-autonomous explicit Euler.
- `NumericalAnalysis.nonautonomousEuler_linear_timeVarying_witness`, `NumericalAnalysis.hasStepLipschitzIncrement_eulerLinear`, `NumericalAnalysis.not_hasStepLipschitzIncrement_eulerLinear_zero`, `NumericalAnalysis.exists_hasStepLipschitzIncrement_and_not`, `NumericalAnalysis.norm_nonautonomousRollout_eulerScaling_sub_eq`, `NumericalAnalysis.exists_nonautonomousRollout_exp_growth_witness`, `NumericalAnalysis.exists_nonautonomousRollout_unbounded_growth_witness`: positive time-varying ODE convergence witness on `ℝ`, increment-Lipschitz sharpness witnesses on `[Nontrivial E]`, and exact / asymptotic exponential growth sharpness witnesses for `Λ > 0`.

**Sources**: [Gautschi 2011](https://doi.org/10.1007/978-0-8176-8259-0), *Numerical Analysis*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*


### Nonstandard Finite Difference Denominators and Semi-Implicit Gain-Loss Schemes

`PaperLib.NumericalAnalysis.TimeIntegration.NonstandardFiniteDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/NonstandardFiniteDifference.lean) · 26 public theorems · 6 definitions · 505 lines

Flags: 1 formalization caveat

This module develops the foundational numerical analysis of nonstandard finite difference (NSFD) denominator functions and semi-implicit gain-loss (production-destruction) time-stepping schemes on arbitrary index types $\iota$.

**Main declarations**

- `NumericalAnalysis.IsNsfdDenominator`, `NumericalAnalysis.isNsfdDenominator_iff`, `NumericalAnalysis.IsNsfdDenominator.pos`, `NumericalAnalysis.IsNsfdDenominator.sub_self_isBigO`, `NumericalAnalysis.IsNsfdDenominator.isBigO_self`, `NumericalAnalysis.IsNsfdDenominator.tendsto_zero`: predicate characterizing admissible NSFD denominator functions $\phi(\Delta t) > 0$ with $\phi(\Delta t) = \Delta t + O(\Delta t^2)$ as $\Delta t \to 0^+$.
- `NumericalAnalysis.isNsfdDenominator_id`, `NumericalAnalysis.expNsfdDenominator`, `NumericalAnalysis.expNsfdDenominator_def`, `NumericalAnalysis.expNsfdDenominator_apply`, `NumericalAnalysis.isNsfdDenominator_expNsfdDenominator`: the standard identity denominator $\phi(\Delta t) = \Delta t$ and exact exponential denominator $\phi_\lambda(\Delta t) = (1 - e^{-\lambda \Delta t}) / \lambda$ for $\lambda > 0$.
- `NumericalAnalysis.nsfdGainLossStep`, `NumericalAnalysis.nsfdGainLossStep_def`, `NumericalAnalysis.nsfdGainLossStep_apply`, `NumericalAnalysis.nsfdGainLossStep_eq_iff`, `NumericalAnalysis.nsfdGainLossIter`, `NumericalAnalysis.nsfdGainLossIter_zero`, `NumericalAnalysis.nsfdGainLossIter_succ`: semi-implicit gain-loss NSFD update and its iterated trajectory on $\iota \to \mathbb{R}$.
- `NumericalAnalysis.nsfdGainLossStep_nonneg`, `NumericalAnalysis.nsfdGainLossIter_nonneg`, `NumericalAnalysis.nsfdGainLossIter_mem_of_mapsTo`, `NumericalAnalysis.isBounded_range_nsfdGainLossIter`: unconditional preservation of componentwise nonnegativity and boundedness on positively invariant sets for arbitrary step sizes $\Delta t > 0$.
- `NumericalAnalysis.nsfdGainLossStep_oneStepError_isBigO`, `NumericalAnalysis.nsfdGainLossStep_oneStepError_isBigO_of_contDiffAt`: first-order temporal consistency ($O(\Delta t^2)$ one-step truncation error as $\Delta t \to 0^+$) for smooth solutions of gain-loss differential systems.
- `NumericalAnalysis.fluxGain`, `NumericalAnalysis.fluxLossRate`, `NumericalAnalysis.sum_fluxGain_sub_fluxLossRate_mul_eq_zero`, `NumericalAnalysis.hasDerivAt_sum_of_flux`: telescoping total-mass conservation for conservative pairwise flux production-destruction systems.

**Sources**: [Mickens 1993](https://doi.org/10.1142/2081), *Nonstandard Finite Difference Models of Differential Equations*


### Nonuniform $L1$ Caputo Discretization: Kernel Monotonicity, MBP, Coercivity, and Consistency

`PaperLib.NumericalAnalysis.TimeIntegration.NonuniformCaputoL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/NonuniformCaputoL1.lean) · 37 public theorems · 5 definitions · 1,083 lines

Flags: 1 formalization caveat

Develops the nonuniform $L1$ finite-difference approximation of the left-sided Caputo fractional derivative ${}_0^C D_t^\alpha v(t_n)$ of order $\alpha \in (0, 1)$ on an arbitrary strictly increasing temporal grid $t_0 < t_1 < \cdots < t_N$:

**Main declarations**

- `NumericalAnalysis.rlKernel`, `NumericalAnalysis.rlKernel_def`, `NumericalAnalysis.rlKernel_pos`, `NumericalAnalysis.rlKernel_nonneg`, `NumericalAnalysis.rlKernel_strictAnti`, `NumericalAnalysis.integral_rlKernel`, `NumericalAnalysis.rlKernel_eq_laplace`: Riemann–Liouville kernel $\omega_\beta(x)$, positivity, monotonicity, exact antiderivative, and Euler–Laplace representation on $(0, \infty)$.
- `NumericalAnalysis.gridStep`, `NumericalAnalysis.gridStep_def`, `NumericalAnalysis.gridStep_pos`, `NumericalAnalysis.gridStep_nonneg`, `NumericalAnalysis.gridRatio`, `NumericalAnalysis.gridRatio_def`, `NumericalAnalysis.gridRatio_pos`, `NumericalAnalysis.gridStep_eq_mul_gridRatio`: local temporal grid steps $\tau_k$ and adjacent step ratios $r_k$.
- `NumericalAnalysis.l1Kernel`, `NumericalAnalysis.l1Kernel_def`, `NumericalAnalysis.l1Kernel_eq_integral`, `NumericalAnalysis.l1Kernel_diag`, `NumericalAnalysis.l1Kernel_pos`, `NumericalAnalysis.l1Kernel_lt_pointwise`, `NumericalAnalysis.pointwise_lt_l1Kernel`, `NumericalAnalysis.l1Kernel_strictMono`: nonuniform $L1$ discrete convolution kernels $A_{n-k}^{(n)}$, integral identity, positivity, pointwise kernel bracketing, and strict monotonicity $A_{n-k+1}^{(n)} < A_{n-k}^{(n)}$ on arbitrary strictly increasing grids.
- `NumericalAnalysis.l1Caputo`, `NumericalAnalysis.l1Caputo_def`, `NumericalAnalysis.l1Caputo_zero`, `NumericalAnalysis.l1Caputo_one`, `NumericalAnalysis.l1Caputo_const`, `NumericalAnalysis.l1Caputo_add`, `NumericalAnalysis.l1Caputo_sub`, `NumericalAnalysis.l1Caputo_smul`, `NumericalAnalysis.l1Caputo_congr`, `NumericalAnalysis.l1History_eq_sum`, `NumericalAnalysis.l1Caputo_eq_sum`, `NumericalAnalysis.abs_l1History_le`, `NumericalAnalysis.l1Caputo_nonneg_of_max`: discrete $L1$ Caputo operator, linearity, summation-by-parts decomposition, $\ell^\infty$ history bound, and discrete maximum-principle comparison inequality.
- `NumericalAnalysis.l1Kernel_eq_laplace`, `NumericalAnalysis.l1Kernel_inner_nonneg`, `NumericalAnalysis.l1Caputo_inner_nonneg`, `NumericalAnalysis.l1Caputo_uniform_inner_nonneg`, `NumericalAnalysis.exists_neg_l1Caputo_state_inner`: unconditional positive semidefiniteness of the nonuniform $L1$ convolution kernel and gradient inner product via Laplace transform and Tonelli's theorem, together with the uniform-grid state inner-product inequality and an explicit nonuniform counterexample showing why the backward difference is essential in the outer factor on general nonuniform grids.

**Sources**: [Podlubny 1999](https://doi.org/10.1016/s0076-5392(99)x8001-5), *Fractional Differential Equations*; [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Liao, Li & Zhang 2018](https://doi.org/10.1137/17m1131829), *Sharp Error Estimate of the Nonuniform L1 Formula for Linear Reaction-Subdiffusion Equations*; [Stynes, O'Riordan & Gracia 2017](https://doi.org/10.1137/16m1082329), *Error Analysis of a Finite Difference Method on Graded Meshes for a Time-Fractional Diffusion Equation*


### Runge–Kutta–Nyström Tableaus, Stage Equations, and Order Conditions

`PaperLib.NumericalAnalysis.TimeIntegration.Nystrom.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Nystrom/Basic.lean) · 110 public theorems · 28 definitions · 1,087 lines

Core definitions, norms, Lipschitz-free explicit stage evaluation, coupled position-velocity stability on `E × E`, Banach contraction stage solvability, algebraic order conditions through order 5, and canonical explicit 4th-order (3-stage) and 5th-order (4-stage) Runge–Kutta–Nyström tableaus for second-order differential equations $y'' = f(x, y)$.

**Main declarations**

- `NystromTableau`, `NystromTableau.IsExplicit`, `NystromTableau.IsDiagonallyImplicit`, `NystromTableau.IsPosConsistent`, `NystromTableau.rowSumNorm`, `NystromTableau.posWeightNorm`, `NystromTableau.velWeightNorm`, `NystromTableau.nodeRadius`: Runge–Kutta–Nyström tableau data, structural predicates, and $\ell^\infty$/$\ell^1$ tableau norms.
- `NystromTableau.stageMap`, `NystromTableau.stageOutPos`, `NystromTableau.stageOutVel`, `NystromTableau.stageF`, `NystromTableau.IsStageSolution`, `NystromTableau.explicitStages`, `NystromTableau.explicitStepPos`, `NystromTableau.explicitStepVel`, `NystromTableau.explicitStepF`, `NystromTableau.explicitStep`, `NystromTableau.explicitRollout`, `NystromTableau.isStageSolution_explicitStages`, `NystromTableau.eq_explicitStages_of_isStageSolution`, `NystromTableau.existsUnique_isStageSolution_of_isExplicit`, `NystromTableau.explicitStepPos_eq_add_smul_F`: stage equations, Lipschitz-free explicit recursion, uniqueness, and variable-step rollouts over arbitrary real modules.
- `NystromTableau.norm_explicitStages_sub_le`, `NystromTableau.norm_explicitStep_sub_le`, `NystromTableau.contractingWith_stageMap`, `NystromTableau.stages`, `NystromTableau.isStageSolution_stages`, `NystromTableau.eq_stages_of_isStageSolution`, `NystromTableau.existsUnique_isStageSolution`, `NystromTableau.rkNStep`, `NystromTableau.rkNStep_eq_explicitStep`: coupled `E × E` step stability and Banach contraction stage solvability for implicit and explicit Runge–Kutta–Nyström schemes.
- `NystromTableau.IsOrderOne`, `NystromTableau.IsOrderTwo`, `NystromTableau.IsOrderThree`, `NystromTableau.IsOrderFour`, `NystromTableau.IsOrderFive`, `NumericalAnalysis.nystromFourTableau`, `NumericalAnalysis.nystromFiveTableau`: algebraic Runge–Kutta–Nyström order conditions up to order 5 and canonical 3-stage 4th-order and 4-stage 5th-order explicit tableaus.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Dormand, El-Mikkawy & Prince 1987](https://doi.org/10.1093/imanum/7.2.235), *Families of Runge-Kutta-Nyström Formulae*


### Coupled RKN Convergence and Explicit Runge–Kutta Order Barriers

`PaperLib.NumericalAnalysis.TimeIntegration.Nystrom.OrderBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Nystrom/OrderBarrier.lean) · 24 public theorems · 8 definitions · 1,190 lines

Coupled variable-step convergence for explicit Runge–Kutta–Nyström (RKN) rollouts on `E × E`, linear-autonomous and scalar-ODE impossibility of 3-stage explicit 4th-order Runge–Kutta schemes, Butcher's 1965 algebraic barrier proving that no 5-stage explicit Runge–Kutta tableau achieves autonomous order 5 (alongside a canonical 6-stage explicit 5th-order witness), and the resulting stage-efficiency separation between explicit RKN and explicit RK integrators.

**Main declarations**

- `NystromTableau.explicitRollout_eq_varStepRollout`, `NystromTableau.norm_explicitRollout_sub_le_exp`: identification of `NystromTableau.explicitRollout` with `NumericalAnalysis.varStepRollout` and coupled `E × E` variable-step Grönwall global error bound in terms of `gronwallEnvelope`.
- `ButcherTableau.not_isLinearAutonomousOrder_succ_of_isExplicit`, `ButcherTableau.not_isLinearAutonomousOrder_four_of_isExplicit`, `ButcherTableau.not_isLinearAutonomousOrder_four_of_isExplicit_of_le`, `ButcherTableau.explicitStep_id_three_stage_eq_cubic`, `ButcherTableau.not_rk4_o_h4_three_stage`, `ButcherTableau.not_rk4_local_error_bound_three_stage`: impossibility of explicit order-4 Runge–Kutta methods in ≤ 3 stages both on linear autonomous systems and on the scalar exponential test problem `y' = y`.
- `ButcherTableau.stageRowSum`, `ButcherTableau.IsAutonomousOrderFive`, `ButcherTableau.not_isAutonomousOrderFive_of_isExplicit`, `ButcherTableau.not_isAutonomousOrderFive_of_isExplicit_of_le`, `ButcherTableau.butcherRK5Tableau`, `ButcherTableau.butcherRK5Tableau_isExplicit`, `ButcherTableau.butcherRK5Tableau_isNodeConsistent`, `ButcherTableau.butcherRK5Tableau_isAutonomousOrderFive`, `ButcherTableau.exists_isAutonomousOrderFive_and_not_five_stage`: all 17 Butcher tree order-5 conditions, Butcher's 1965 impossibility theorem for 5-stage explicit Runge–Kutta methods, and sharpness via Butcher's 6-stage explicit 5th-order tableau.
- `NumericalAnalysis.exists_explicit_rkn_vs_rk_stage_efficiency`: bundled stage-efficiency separation showing that 3-stage explicit RKN reaches order 4 while 3-stage explicit RK cannot, and 4-stage explicit RKN reaches order 5 while 5-stage explicit RK cannot.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Butcher 1965](https://doi.org/10.1090/s0025-5718-1965-0179943-x), *On the Attainable Order of Runge-Kutta Methods*; [Butcher 1963](https://doi.org/10.1017/s1446788700027932), *Coefficients for the study of Runge-Kutta integration processes*; [Dormand, El-Mikkawy & Prince 1987](https://doi.org/10.1093/imanum/7.2.235), *Families of Runge-Kutta-Nyström Formulae*


### First-Order to Second-Order ODE Reduction and Jacobian Error Propagation

`PaperLib.NumericalAnalysis.TimeIntegration.Nystrom.Reduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Nystrom/Reduction.lean) · 36 public theorems · 5 definitions · 804 lines

Reusable theory for reducing first-order autonomous and non-autonomous ordinary differential equations $y' = g(x, y)$ on real normed spaces to second-order differential equations $y'' = G(x, y)$ via Fréchet and time differentiation, two-sided Grönwall equivalence for $C^1$ vector fields, coordinate Jacobian expansions on `Fin n → ℝ` and `EuclideanSpace ℝ (Fin n)`, and exact one-step error propagation formulae via 1D mean-value derivatives, Banach-space averaged Jacobians, row-wise coordinate mean-value Jacobians, and coupled `E × E` partial averaged Jacobians.

**Main declarations**

- `ODE.secondOrderRHSAuton`, `ODE.secondOrderRHSNonauto`: induced second-order right-hand sides $g'(y) g(y)$ and $\partial_x g(x, y) + \partial_y g(x, y) g(x, y)$.
- `ODE.hasDerivAt_secondOrderRHSAuton`, `ODE.hasDerivAt_deriv_secondOrderRHSAuton`, `ODE.hasDerivAt_secondOrderRHSNonauto`, `ODE.hasDerivAt_deriv_secondOrderRHSNonauto`: forward differentiation along solutions of $y' = g(y)$ and $y' = g(t, y)$.
- `ODE.eq_of_secondOrderRHSAuton_of_contDiff`, `ODE.hasDerivAt_of_secondOrderRHSAuton_of_contDiff`, `ODE.eq_of_secondOrderRHSNonauto_of_contDiff`, `ODE.hasDerivAt_of_secondOrderRHSNonauto_of_contDiff`, `ODE.isSolution_firstOrder_iff_secondOrderAuton`, `ODE.isSolution_firstOrder_iff_secondOrderNonauto`: two-sided Grönwall equivalence between first-order and reduced second-order initial value problems for $C^1$ vector fields.
- `ODE.secondOrderRHSAuton_pi_apply`, `ODE.secondOrderRHSNonauto_pi_apply`, `ODE.secondOrderRHSAuton_euclidean_apply`, `ODE.secondOrderRHSNonauto_euclidean_apply`: coordinate Jacobian expansions on `Fin n → ℝ` and `EuclideanSpace ℝ (Fin n)`.
- `NumericalAnalysis.exists_mem_uIoo_step_err_eq_local_add_deriv`, `NumericalAnalysis.exists_mem_uIcc_step_err_eq_local_add_deriv`: scalar 1D mean-value error propagation along one explicit Euler-type step.
- `NumericalAnalysis.avgJacobian`, `NumericalAnalysis.avgJacobian_apply`, `NumericalAnalysis.avgJacobian_apply_of_continuousOn`, `NumericalAnalysis.step_err_eq_local_add_avgJacobian`, `NumericalAnalysis.step_err_eq_local_add_avgJacobian_of_contDiff`: Banach-space averaged-Jacobian error propagation.
- `NumericalAnalysis.exists_row_mem_uIcc_step_err_eq_local_add_jacobian`: coordinate row-wise mean-value Jacobian error propagation on `Fin n → ℝ`.
- `NumericalAnalysis.avgPartialFst`, `NumericalAnalysis.avgPartialSnd`, `NumericalAnalysis.avgPartialFst_apply`, `NumericalAnalysis.avgPartialFst_apply_of_contDiff`, `NumericalAnalysis.avgPartialSnd_apply`, `NumericalAnalysis.avgPartialSnd_apply_of_contDiff`, `NumericalAnalysis.sub_eq_avgPartialFst_add_avgPartialSnd`, `NumericalAnalysis.coupled_pos_step_err_eq_local_add_avgPartial`, `NumericalAnalysis.coupled_vel_step_err_eq_local_add_avgPartial`, `NumericalAnalysis.coupled_step_err_eq_local_add_integral`: coupled `E × E` averaged partial Jacobian error propagation for position-velocity steppers.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Stetter 1973](https://doi.org/10.1007/978-3-642-65471-8), *Analysis of Discretization Methods for Ordinary Differential Equations*


### Operator-Difference Schemes on Hilbert Spaces

`PaperLib.NumericalAnalysis.TimeIntegration.OperatorDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/OperatorDifference.lean) · 69 public theorems · 11 definitions · 776 lines

Reusable theory of two-level and three-level operator-difference schemes on real inner product and finite-dimensional Hilbert spaces, following Samarskii and Vabishchevich:

1. Positive-definite operators (`IsPosDefOp`), quadratic-form Loewner ordering (`FormLe`, `FormLt`) accommodating non-self-adjoint preconditioners, and energy inner products and norms (`ContinuousLinearMap.deformedInner`, `ContinuousLinearMap.deformedNorm`).
2. Canonical two-level schemes `τ⁻¹ • B (y^{n+1} - y^n) + A y^n = 0`: Samarskii's stability criterion `FormLe ((τ / 2) • A) B`, step-operator invertibility, and weighted two-level schemes `τ⁻¹ • B (y^{n+1} - y^n) + A (σ y^{n+1} + (1 - σ) y^n) = 0` for `σ ≥ 1 / 2`.
3. Canonical three-level schemes `(2τ)⁻¹ • B (y^{n+1} - y^{n-1}) + R (y^{n+1} - 2y^n + y^{n-1}) + A y^n = 0`: the three-level energy functional `threeLevelEnergy R A`, exact energy identities, and Samarskii's stability criterion `FormLe 0 B`, `IsPosDefOp A`, `FormLt ((1 / 4) • A) R`.

**Main declarations**

- `NumericalAnalysis.IsPosDefOp`, `NumericalAnalysis.FormLe`, `NumericalAnalysis.FormLt`
- `NumericalAnalysis.IsTwoLevelStep`, `NumericalAnalysis.IsTwoLevelScheme`, `NumericalAnalysis.twoLevelStep_deformedNorm_le`, `NumericalAnalysis.twoLevelScheme_stability`, `NumericalAnalysis.isUnit_of_formLe_smul`
- `NumericalAnalysis.IsWeightedTwoLevelStep`, `NumericalAnalysis.IsWeightedTwoLevelScheme`, `NumericalAnalysis.isWeightedTwoLevelStep_iff_isTwoLevelStep`, `NumericalAnalysis.weightedTwoLevelScheme_stability`
- `NumericalAnalysis.threeLevelEnergy`, `NumericalAnalysis.IsThreeLevelStep`, `NumericalAnalysis.IsThreeLevelScheme`, `NumericalAnalysis.threeLevelStep_energy_eq`, `NumericalAnalysis.threeLevelScheme_stability`

**Sources**: [Samarskii, Matus & Vabishchevich 2002](https://doi.org/10.1007/978-94-015-9874-3), *Difference Schemes with Operator Factors*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Lax–Richtmyer Equivalence, Harten TVD Schemes, and Operator Splitting

`PaperLib.NumericalAnalysis.TimeIntegration.OperatorSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/OperatorSplitting.lean) · 56 public theorems · 11 definitions · 1,122 lines

Formalizes Lax–Richtmyer equivalence for linear discrete evolutions on `C₀`-semigroups, Harten's incremental TVD and Rusanov / Lax–Friedrichs CFL theory on `ℤ → ℝ` and `ℓ¹(ℤ)`, and Lie–Trotter / Strang–Marchuk operator splitting (quasi-contractivity, `C₀`-group time-reversibility, and Jahnke–Lubich commutator error identities and global `O(h)` / `O(h²)` convergence bounds).

**Main declarations**

- `TauCeti.Semigroups.IsLaxRichtmyerStable`, `TauCeti.Semigroups.isLaxRichtmyerStable_id`, `TauCeti.Semigroups.not_isLaxRichtmyerStable_two_smul_id`, `StronglyContinuousSemigroup.IsConsistentOn`, `StronglyContinuousSemigroup.IsLaxRichtmyerConvergent`, `StronglyContinuousSemigroup.isConsistentOn_realOperator`, `StronglyContinuousSemigroup.isLaxRichtmyerConvergent_realOperator`, `StronglyContinuousSemigroup.isLaxRichtmyerStable_realOperator`, `StronglyContinuousSemigroup.not_isConsistentOn_id_two_smul_id`, `StronglyContinuousSemigroup.not_isLaxRichtmyerConvergent_id_two_smul_id`, `StronglyContinuousSemigroup.isLaxRichtmyerConvergent_iff_isLaxRichtmyerStable`.
- `HasBoundedDiscreteTV`, `discreteTotalVariation`, `hasBoundedDiscreteTV_unitStep`, `discreteTotalVariation_unitStep`, `hasBoundedDiscreteTV_indicator_zero`, `discreteTotalVariation_indicator_zero`, `not_hasBoundedDiscreteTV_intCast`, `conservativeFVStep`, `rusanovFlux`, `lp.hasBoundedDiscreteTV`, `lp.discreteTotalVariation_le_two_mul_norm`, `discreteTotalVariation_le_of_hartenIncremental`, `mem_Icc_of_hartenIncremental`, `discreteTotalVariation_conservativeFVStep_rusanovFlux_le`, `conservativeFVStep_rusanovFlux_bounds`.
- `StronglyContinuousSemigroup.lieTrotterStep`, `StronglyContinuousSemigroup.strangStep`, `StronglyContinuousGroup.strangStep`, `TauCeti.Semigroups.clmCommutator`, `StronglyContinuousSemigroup.ofBounded_commutator_exchange`, `StronglyContinuousSemigroup.lieTrotterStep_ofBounded_sub_eq`, `StronglyContinuousSemigroup.strangStep_ofBounded_sub_eq`, `StronglyContinuousSemigroup.norm_lieTrotterStep_ofBounded_pow_sub_le`, `StronglyContinuousSemigroup.norm_strangStep_ofBounded_pow_sub_le`.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Lax & Richtmyer 1956](https://doi.org/10.1002/cpa.3160090206), *Survey of the stability of linear finite difference equations*; [Harten 1983](https://doi.org/10.1016/0021-9991(83)90136-5), *High resolution schemes for hyperbolic conservation laws*; [Trotter 1959](https://doi.org/10.1090/s0002-9939-1959-0108732-6), *On the Product of Semi-Groups of Operators*; [Strang 1968](https://doi.org/10.1137/0705041), *On the Construction and Comparison of Difference Schemes*; [Jahnke & Lubich 2000](https://doi.org/10.1023/a:1022396519656), *Error Bounds for Exponential Operator Splittings*


### Schur–Sylvester Determinants, Exponential-Difference Blocks, and Oscillatory Block Exponentials

`PaperLib.NumericalAnalysis.TimeIntegration.OscillatoryBlockExp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/OscillatoryBlockExp.lean) · 99 public theorems · 18 definitions · 1,064 lines

Flags: 3 formalization caveats

Reusable matrix-analytic infrastructure for volume-preserving, oscillatory, and damped-oscillatory exponential time integrators on top of `Mathlib.LinearAlgebra.Matrix.SchurComplement`, `PaperLib.LinearAlgebra.Matrix.BlockDeterminant`, `PaperLib.Analysis.Matrix.RealExponential`, and `PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.PhiSeries`:

1. Schur–Sylvester ratios, scalar-weighted Weinstein–Aronszajn commutation, commuting two-stage block determinants, and real matrix exponential symmetry/trace identities (`Matrix`).
2. Stacked block matrix calculus, stage equivalences, and $E(hK)$ (`NumericalAnalysis`).
3. Unit-interval Duhamel formula and `2 × 2` damped-drift, oscillatory, and damped-oscillatory block exponentials with concrete `Fin 2` witnesses (`NumericalAnalysis`).

**Main declarations**

- `Matrix`: `det_sub_mul_inv_mul_eq_div`, `det_add_mul_inv_mul_eq_div`, `det_one_sub_smul_mul_comm`, `det_one_add_smul_mul_comm`, `det_fromBlocks_two_stage_sub`, `det_fromBlocks_two_stage_add`, `det_fromBlocks_two_stage_sub_one`, `det_fromBlocks_two_stage_add_one`, `det_exp_smul_ne_neg_one`, `mul_exp_smul_mul_inv`, `exp_smul_transpose`, `conj_exp_smul_eq_of_conj_neg_transpose`, `det_exp_smul_eq_one_of_conj_neg_transpose`, `conj_exp_smul_eq_of_conj_neg`, `det_exp_smul_eq_one_of_conj_neg`, `exp_fromBlocks_zero`, `det_exp_fromBlocks_zero`, `exp_smul_mul_eq_mul_exp_smul_of_mul_eq`, `trace_mul_eq_zero_of_skew_of_symm`, `det_exp_smul_mul_eq_one_of_skew_of_symm`, `trace_eq_zero_of_det_one_add_half_smul_eq_sub`, `det_exp_smul_eq_one_of_det_one_add_half_smul_eq_sub`.
- `NumericalAnalysis` (blocks & $E(hK)$): `blockMatrixOf`, `blockDiagMatrix`, `rowBlockMatrix`, `colBlockMatrix`, `diagScalarBlockMatrix`, `finOneStageEquiv`, `finTwoProdEquivSum`, `stageSumEquiv`, `det_blockDiagMatrix`, `det_conj_blockDiagMatrix`, `diagScalarBlockMatrix_mul_blockMatrixOf_mul_blockDiagMatrix_mul_inv`, `det_blockMatrixOf_one`, `det_blockMatrixOf_two`, `det_blockMatrixOf_fromBlocks_zero_upper`, `expDiffBlock`, `expDiffMatrix`, `expDiffBlock_mul_expDiffBlock`, `expDiffBlock_fromBlocks_zero`, `conj_expDiffBlock_eq_of_conj_neg_transpose`, `transpose_expDiffBlock_neg_transpose`, `expDiffMatrix_neg_transpose_transpose`, `expDiffBlock_mul_skew_eq`.
- `NumericalAnalysis` (Duhamel & `2 × 2` exponentials): `semilinear_variation_of_constants_unitInterval`, `exp_fromBlocks_zero_one_zero`, `oscPhi0`, `oscPhi1`, `exp_fromBlocks_oscillatory`, `matrixCosh`, `matrixSinh`, `dampedOscBlock11`–`22`, `exp_fromBlocks_damped_oscillatory`, `exists_oscPhi_fin_two_witness`, `exists_dampedOsc_fin_two_witness`.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Smooth Compactly Supported Averaging Kernels and Oscillatory Damping Factors

`PaperLib.NumericalAnalysis.TimeIntegration.OscillatoryDamping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/OscillatoryDamping.lean) · 28 public theorems · 5 definitions · 379 lines

Smooth compactly supported temporal averaging kernels and their high-frequency Fourier damping estimates:

1. **Normalized smooth bump kernel `avgBump`**: constructed from `expNegInvGlue (1 / 4 - s ^ 2)` (`avgBumpRaw`), equal to `ρ₀⁻¹ exp (((s - 1/2)(s + 1/2))⁻¹)` on `(-1 / 2, 1 / 2)` and `0` outside, with positivity on `(-1 / 2, 1 / 2)`, evenness (`avgBump_even`), `C^∞` regularity (`contDiff_avgBump`), unit total integral (`integral_avgBump`, `integral_scaled_avgBump`), and vanishing boundary derivatives of every order (`iteratedDeriv_avgBump_boundary`).
2. **Oscillatory damping factor `avgDamping`**: the complex kernel integral `δ(ω, η) = η⁻¹ ∫_{-η/2}^{η/2} ρ(s / η) exp (i ω s) ds` (`1` for `η ≤ 0`), proving unit bound `‖avgDamping ω η‖ ≤ 1` (`norm_avgDamping_le_one`), `avgDamping 0 η = 1`, evenness and reality (`avgDamping_neg_freq`, `avgDamping_conj_eq`), and arbitrary-order decay `‖avgDamping ω η‖ ≤ avgDampingConst k / (|ω| * η) ^ k` (`norm_avgDamping_le_pow`) by repeated integration by parts.

**Main declarations**

- `NumericalAnalysis.avgBumpRaw`, `NumericalAnalysis.avgBumpMass`, `NumericalAnalysis.avgBump`, `NumericalAnalysis.integral_avgBump`, `NumericalAnalysis.integral_scaled_avgBump`, `NumericalAnalysis.iteratedDeriv_avgBump_boundary`.
- `NumericalAnalysis.avgDamping`, `NumericalAnalysis.avgDamping_eq_normalized`, `NumericalAnalysis.norm_avgDamping_le_one`, `NumericalAnalysis.avgDamping_zero_freq`, `NumericalAnalysis.avgDamping_neg_freq`, `NumericalAnalysis.avgDamping_conj_eq`, `NumericalAnalysis.avgDampingConst`, `NumericalAnalysis.norm_avgDamping_le_pow`.

**Sources**: [Sanders, Verhulst & Murdock 2007](https://doi.org/10.1007/978-0-387-48918-6), *Averaging Methods in Nonlinear Dynamical Systems*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Iserles & Nørsett 2005](https://doi.org/10.1098/rspa.2004.1401), *Efficient quadrature of highly oscillatory integrals using derivatives*


### Taylor Quadrature and Remainder Bounds for Oscillatory Monomial-Exponential Integrals

`PaperLib.NumericalAnalysis.TimeIntegration.OscillatoryTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/OscillatoryTaylor.lean) · 54 public theorems · 6 definitions · 984 lines

This module develops complex oscillatory quadrature theory for monomial-exponential integrals `∫ ξ in 0..τ, ξ ^ q * exp (i * ω * ξ)`, truncated degree-`(r + 1)` Taylor approximations, resonance-split oscillatory quadrature, and exponential-Euler / `sinc ^ 2` Fourier stabilizing filters. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.oscMonomialIntegral`: the oscillatory monomial-exponential integral `I_q(ω, τ) = ∫ ξ in (0 : ℝ)..τ, (ξ : ℂ) ^ q * Complex.exp (Complex.I * ω * ξ)`.
- `NumericalAnalysis.oscMonomialTaylor`: the truncated degree-`(r + 1)` Taylor quadrature `T_{q,r}(ω, τ)` of `oscMonomialIntegral q ω τ`.
- `NumericalAnalysis.oscResonanceSplitTaylor`: the resonance-split oscillatory quadrature integrating the dominant frequency `ω_dom` exactly and Taylor-expanding the low-frequency factor `exp (i * ω_low * ξ)`.
- `NumericalAnalysis.expImagFilter`: the exponential-Euler Fourier stabilizing filter `(1 - exp (-i * x)) / (i * x)` (normalized to `1` at `x = 0`).
- `NumericalAnalysis.sincSqFilter`: the squared-sinc Fourier stabilizing filter `Real.sinc x ^ 2`.

**Main results**

- `NumericalAnalysis.oscMonomialIntegral_eq_exp_mul_phiSeries`, `NumericalAnalysis.oscMonomialIntegral_zero_deg_eq_phiSeries`, `NumericalAnalysis.oscMonomialIntegral_eq_closedForm`: closed-form representations via entire `φ`-functions (`NumericalAnalysis.phiSeries`) and polynomial-exponential sums.
- `NumericalAnalysis.norm_exp_I_mul_ofReal_sub_taylor_le`, `NumericalAnalysis.norm_oscMonomialIntegral_sub_taylor_of_le`, `NumericalAnalysis.norm_oscMonomialIntegral_sub_taylor_nat_le`, `NumericalAnalysis.norm_oscMonomialIntegral_sub_taylor_nat_le_mul`, `NumericalAnalysis.norm_oscMonomialIntegral_sub_taylor_of_lt_of_abs_le_one`, `NumericalAnalysis.norm_oscMonomialIntegral_sub_resonanceSplitTaylor_le`: sharp purely imaginary exponential Taylor remainder, full-Taylor oscillatory quadrature error, high-degree truncation bound, and uniform-in-dominant-frequency resonance-split remainder bounds.
- `NumericalAnalysis.norm_expImagFilter_sub_one_le_half_abs`, `NumericalAnalysis.norm_expImagFilter_sub_one_le`, `NumericalAnalysis.norm_expImagFilter_mul_le`, `NumericalAnalysis.expImagFilter_mul_pi_norm_eq_two`, `NumericalAnalysis.abs_sincSqFilter_sub_one_le_sq_div_three`, `NumericalAnalysis.abs_sincSqFilter_sub_one_le`, `NumericalAnalysis.sq_mul_sincSqFilter`, `NumericalAnalysis.abs_sq_mul_sincSqFilter_le`, `NumericalAnalysis.pi_sq_mul_sincSqFilter_half_pi`: consistency, stability, and sharpness identities for exponential-Euler and squared-sinc stabilizing filters.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Iserles & Nørsett 2004](https://doi.org/10.1007/s10543-004-5243-3), *On Quadrature Methods for Highly Oscillatory Integrals and Their Implementation*; [Iserles & Nørsett 2005](https://doi.org/10.1098/rspa.2004.1401), *Efficient quadrature of highly oscillatory integrals using derivatives*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Order of Accuracy of Diagonal Padé Symplectic Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.PadeCayleyOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PadeCayleyOrder.lean) · 6 public theorems · 0 definitions · 629 lines

This module formalizes the combinatorial Cauchy-product cancellation identity for diagonal Padé polynomials and proves the $2\ell$-th order remainder and matrix approximation error bounds $\|g_\ell(\tau A) - \exp(\tau A)\| = \mathcal{O}(|\tau|^{2\ell + 1})$ as $\tau \to 0$, together with the single-step accuracy and symplecticity theorem for linear Hamiltonian difference schemes. All results depend only on standard Lean axioms.

**Main declarations**

- `Matrix.diagPadeCauchyCoeffEq`: combinatorial identity cancelling terms of order $n \le 2\ell$ in $P_\ell(x) - \exp(x) P_\ell(-x)$.
- `Matrix.diagPadePolySubExpMulNegIsBigO`: Banach algebra remainder bound $\|P_\ell(\tau A) - \exp(\tau A) P_\ell(-\tau A)\| = \mathcal{O}(|\tau|^{2\ell + 1})$ as $\tau \to 0$.
- `Matrix.diagPadeMatSubExpIsBigO`: rational diagonal Padé matrix error bound $\|g_\ell(\tau A) - \exp(\tau A)\| = \mathcal{O}(|\tau|^{2\ell + 1})$ as $\tau \to 0$.
- `Matrix.diagPadeSchemeStepErrorIsBigO`: single-step error bound $\|g_\ell(\tau F) z - \exp(\tau F) z\| = \mathcal{O}(|\tau|^{2\ell + 1})$ for any square real matrix $F$.
- `Matrix.eventually_diagPadeMat_mem_symplecticGroup`: eventual symplecticity $g_\ell(\tau F) \in \mathrm{Sp}_{2m}(\mathbb{R})$ as $\tau \to 0$ for infinitesimally symplectic $F$.
- `Matrix.sds2LSymplecticAndOrder`: combined symplecticity and $2\ell$-th order accuracy theorem for linear Hamiltonian systems $\dot{z} = J^{-1} C z$ ($C^T = C$).

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Feng & Qin 2010](https://doi.org/10.1007/978-3-642-01777-3), *Symplectic Geometric Algorithms for Hamiltonian Systems*; [Feng 1986](https://doi.org/10.4208/jcm.v4.n3.p279), *Difference Schemes for Hamiltonian Formalism and Symplectic Geometry*; [Ehle 1973](https://doi.org/10.1137/0504057), *A-Stable Methods and Padé Approximations to the Exponential*


### Diagonal Padé Approximations, Cayley Transforms, and Symplectic Integration

`PaperLib.NumericalAnalysis.TimeIntegration.PadeCayleySymplectic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PadeCayleySymplectic.lean) · 45 public theorems · 14 definitions · 971 lines

Flags: 2 formalization caveats

This module formalizes diagonal Padé rational matrix approximations, the real matrix Cayley transform, generalized Euler formulas for matrices whose square is a negative scalar multiple of the identity, symplecticity of diagonal Padé integrators for linear Hamiltonian systems, and the Padé–Cayley reduction identity.

**Main declarations**

- `Matrix.padeEta`, `Matrix.padeNumer`, `Matrix.padeDenom`, `Matrix.diagPadePoly`, `Matrix.diagPadeCoeff`: the rational Padé product factor $\eta^\ell_r = (\ell - r) / ((2\ell - r)(r + 1))$, the $(\ell, m)$ Padé numerator and denominator polynomials, and the diagonal Padé polynomial $P_\ell(x)$ over any $\mathbb{R}$-algebra, together with `Matrix.diagPadePoly_eq_one_add_sum_prod` and explicit low-order expansions `Matrix.diagPadePoly_one` through `Matrix.diagPadePoly_four`.
- `Matrix.cayleyRat`, `Matrix.matCayley`, `Matrix.diagPadeMat`: the scalar and matrix Cayley transforms $\phi(x) = (1 + x)(1 - x)^{-1}$ and the diagonal Padé matrix rational function $g_\ell(A) = P_\ell(A) P_\ell(-A)^{-1}$.
- `Matrix.J_mul_diagPadePoly`, `Matrix.diagPadeMat_mem_symplecticGroup`, `Matrix.infinitesimalSymplecticOfJInvMulSymm`, `Matrix.padeSymplecticSchemeStep`: infinitesimal symplecticity of $F = J^{-1} C$ for symmetric $C$ and symplecticity of $g_\ell(\tau F) \in \mathrm{Sp}_{2m}(\mathbb{R})$.
- `Matrix.sqNegOnePowEven`, `Matrix.generalizedEulerFormula`, `Matrix.cayleyEulerAngle`, `Matrix.cayleyEulerFormula`, `Matrix.rudinCayleyEq`: the generalized Euler formula $\exp(y M) = \cos(y\gamma) I + \sin(y\gamma) \hat{M}$ when $M^2 = -\gamma^2 I$ ($\gamma > 0$, $\hat{M} = \gamma^{-1} M$), the Cayley–Euler identity $\phi(y M) = \exp(\delta(y,\gamma)\hat{M}) \in O(n)$ for skew-symmetric $M$ with $\delta(y,\gamma) = 2\arctan(y\gamma)$, and equivalence with Rudin's complex Cayley transform.
- `Matrix.padeOddCoeff`, `Matrix.padeEvenCoeff`, `Matrix.padeOddPoly`, `Matrix.padeEvenPoly`, `Matrix.padeCayleyBeta`, `Matrix.sumRangeEvenAddOdd`, `Matrix.diagPadePolyEqEvenAddMulOdd`, `Matrix.isUnitDetOneSubSmulOfSqEqNeg`, `Matrix.padeCayleyFormula`, `Matrix.padeCayleyFormula_of_nonneg`: even-odd decomposition of $P_\ell(x)$ and the Padé–Cayley identity $g_\ell(X) = \phi(\beta(\ell, c) X)$ whenever $X^2 = -c I$.
- `Matrix.witness_padeSymplecticSchemeStep_fin1`, `Matrix.witness_cayleyEuler_unhatted_ne`: non-degenerate positive and negative witnesses in dimension $2$.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Feng & Qin 2010](https://doi.org/10.1007/978-3-642-01777-3), *Symplectic Geometric Algorithms for Hamiltonian Systems*; [Feng 1986](https://doi.org/10.4208/jcm.v4.n3.p279), *Difference Schemes for Hamiltonian Formalism and Symplectic Geometry*; [Ehle 1973](https://doi.org/10.1137/0504057), *A-Stable Methods and Padé Approximations to the Exponential*


### Diagonal Implicit–Explicit Parallel Spectral Deferred Correction for Semi-Discrete DAEs

`PaperLib.NumericalAnalysis.TimeIntegration.ParallelIMEXSDC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ParallelIMEXSDC.lean) · 89 public theorems · 19 definitions · 1,007 lines

Flags: 2 formalization caveats

Collocation differential-algebraic equation (DAE) systems, diagonal implicit–explicit (IMEX) spectral deferred correction (SDC) preconditioned sweeps in abstract operator and Kronecker-product block-matrix forms, fixed-point consistency, node-local parallel decoupling, Banach contraction convergence, MPI `Reduce`/`Bcast` collective semantics with exact serial–parallel algebraic equivalence, and the Freese–Lunet–Ruprecht parallel-in-time (PinT) performance model.

**Main declarations**

- `SpectralDeferredCorrection.IsCollocationDAESolution`, `SpectralDeferredCorrection.diagIMEXSDCRHS`, `SpectralDeferredCorrection.IsDiagIMEXSDCSweep`, `SpectralDeferredCorrection.isCollocationDAESolution_toLin'_iff_kronecker_mulVec`, `SpectralDeferredCorrection.isDiagIMEXSDCSweep_toLin'_iff_kronecker_mulVec`: real-module and Kronecker-product (`⊗ₖ`) formulations of collocation DAEs and diagonal IMEX SDC sweeps.
- `SpectralDeferredCorrection.isDiagIMEXSDCSweep_self_iff_isCollocationDAESolution`, `SpectralDeferredCorrection.diagIMEXSDCSweep`, `SpectralDeferredCorrection.diagIMEXSDCIterate`, `SpectralDeferredCorrection.diagIMEXSDCStep`, `SpectralDeferredCorrection.isDiagIMEXSDCSweep_iff_eq_diagIMEXSDCSweep`, `SpectralDeferredCorrection.existsUnique_isDiagIMEXSDCSweep`: fixed-point consistency, node-local decoupled sweep map, copy-initialized `K`-sweep iteration, and stiffly accurate step readout.
- `SpectralDeferredCorrection.diagIMEXSDCSweep_error_eq`, `SpectralDeferredCorrection.norm_diagIMEXSDCSweep_sub_le`, `SpectralDeferredCorrection.contractingWith_diagIMEXSDCSweep`, `SpectralDeferredCorrection.existsUnique_isCollocationDAESolution`, `SpectralDeferredCorrection.norm_diagIMEXSDCIterate_sub_le`, `SpectralDeferredCorrection.tendsto_diagIMEXSDCIterate`: sweep error identity, Lipschitz contraction bound, Banach fixed-point solvability, geometric error decay, `K → ∞` convergence, and zero-field examples.
- `SpectralDeferredCorrection.mpiReduceSum`, `SpectralDeferredCorrection.mpiBcast`, `SpectralDeferredCorrection.mpiQuadContrib`, `SpectralDeferredCorrection.mpiIMEXSDCRHS`, `SpectralDeferredCorrection.mpiIMEXSDCSweep`, `SpectralDeferredCorrection.mpiIMEXSDCIterate`, `SpectralDeferredCorrection.mpiIMEXSDCStep`, `SpectralDeferredCorrection.mpiIMEXSDCRHS_eq_diagIMEXSDCRHS`, `SpectralDeferredCorrection.mpiIMEXSDCSweep_eq_diagIMEXSDCSweep`, `SpectralDeferredCorrection.mpiIMEXSDCIterate_eq_diagIMEXSDCIterate`, `SpectralDeferredCorrection.mpiIMEXSDCStep_apply_eq_diagIMEXSDCStep`: MPI collective primitives and exact algebraic equivalence with serial diagonal IMEX SDC.
- `SpectralDeferredCorrection.sdcSeqEvalSolveCount`, `SpectralDeferredCorrection.sdcSeqCost`, `SpectralDeferredCorrection.sdcPinTCost`, `SpectralDeferredCorrection.rkStepCost`, `SpectralDeferredCorrection.sdcPinTSpeedup`, `SpectralDeferredCorrection.sdcPinTEfficiency`, `SpectralDeferredCorrection.sdcSeqEvalCount_eq`, `SpectralDeferredCorrection.sdcSeqSolveCount_eq`, `SpectralDeferredCorrection.sdcSeqCost_div_sdcPinTCost`, `SpectralDeferredCorrection.sdcPinTEfficiency_eq_one_sub`, `SpectralDeferredCorrection.sdcPinTSpeedup_pos`, `SpectralDeferredCorrection.sdcPinTSpeedup_lt`, `SpectralDeferredCorrection.sdcPinTEfficiency_pos`, `SpectralDeferredCorrection.sdcPinTEfficiency_lt_one`, `SpectralDeferredCorrection.sdcPinTSpeedup_strictMono`, `SpectralDeferredCorrection.sdcPinTEfficiency_strictMono`, `SpectralDeferredCorrection.tendsto_sdcPinTSpeedup`, `SpectralDeferredCorrection.tendsto_sdcPinTEfficiency`: Freese–Lunet–Ruprecht PinT cost, speedup, and efficiency model with loop-guard accounting, strict sub-unity bounds, monotonicity, asymptotic optimality, and concrete `SDC44` / `SDC23` witnesses.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Dutt, Greengard & Rokhlin 2000](https://doi.org/10.1023/a:1022338906936), *Spectral Deferred Correction Methods for Ordinary Differential Equations*; [Minion 2003](https://doi.org/10.4310/cms.2003.v1.n3.a6), *Semi-implicit spectral deferred correction methods for ordinary differential equations*; [Ruprecht & Speck 2016](https://doi.org/10.1137/16m1060078), *Spectral Deferred Corrections with Fast-wave Slow-wave Splitting*


### Non-Autonomous Sequential Propagators and Parareal Predictor–Corrector Iteration

`PaperLib.NumericalAnalysis.TimeIntegration.Parareal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Parareal.lean) · 55 public theorems · 6 definitions · 500 lines

This module develops the discrete algebraic and finite-horizon theory of non-autonomous sequential slice propagators, slicewise discrete Picard prefix-sum operators, and abstract parareal predictor–corrector iterations:

1. **Non-autonomous sequential propagators (`seqTraj`, `IsSeqTrajOn`)**: recursive trajectory rollout over arbitrary state types, finite-horizon characterization on `{0, ..., N}`, horizon restriction, orbitwise and pointwise propagator congruence, non-autonomous cocycle (horizon splitting) identity, autonomous iterate specialization, intertwining equivariance, and non-vacuity and non-tautology witnesses.
2. **Slicewise discrete Picard operators (`discretePicardStep`)**: equivalence between horizontal additive slice recurrences and vertical prefix sums on commutative additive monoids, bi-iterative Picard recurrence equivalence, and cumulative telescoping differences on commutative additive groups.
3. **Parareal predictor–corrector iteration (`pararealStep`, `pararealIter`, `IsPararealFixedPointOn`)**: corrected coarse rollout representation, exact-coarse and identity-predictor specializations (recovering `discretePicardStep` for additive increments), unconditional coarse-propagator cancellation at fixed points, prefix exactness propagation, and unconditional exact finite-step convergence in at most `N` sweeps on commutative additive groups.

**Main declarations**

- `seqTraj`, `IsSeqTrajOn`, `discretePicardStep`: non-autonomous sequential rollout, finite-horizon sequential trajectory predicate, and discrete slicewise Picard prefix-sum operator.
- `isSeqTrajOn_iff_eq_seqTraj`, `seqTraj_congr`, `seqTraj_add`, `seqTraj_const_eq_iterate`, `map_seqTraj`, `additive_recurrence_iff_eq_add_sum`, `slice_recurrence_iff_eq_discretePicardStep`, `add_sum_range_sub_eq_add_sub`: finite-horizon uniqueness, cocycle splitting, intertwining, and equivalence of horizontal recurrences with vertical slice sums.
- `pararealStep`, `pararealIter`, `IsPararealFixedPointOn`: parareal predictor–corrector sweep, multi-sweep iterate family, and finite-horizon fixed-point predicate.
- `pararealStep_id_add_eq_discretePicardStep`, `isPararealFixedPointOn_iff_isSeqTrajOn`, `isPararealFixedPointOn_iff_eq_seqTraj`, `pararealStep_eq_self_iff`: Picard recovery under the identity coarse predictor and unconditional fixed-point characterizations independent of `G`.
- `pararealStep_eq_seqTraj_of_le`, `pararealIter_eq_seqTraj_of_le`, `pararealIter_eq_seqTraj_of_horizon`, `isPararealFixedPointOn_pararealIter`, `pararealIter_succ_eq_seqTraj_of_le`: prefix exactness propagation and exact finite-step convergence to `seqTraj`.

**Sources**: [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Lions, Maday & Turinici 2001](https://doi.org/10.1016/s0764-4442(00)01793-6), *Résolution d'EDP par un schéma en temps « pararéel »*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*


### Parareal Time-Parallel Integration and Convergence Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.Parareal.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Parareal/Basic.lean) · 32 public theorems · 3 definitions · 954 lines

Reusable abstract theory of the Lions–Maday–Turinici Parareal parallel-in-time predictor-corrector iteration, establishing finite-step exactness with the sequential fine trajectory (`n ≤ k`), the Gander–Vandewalle / Bal bivariate error recursion and superlinear-to-exact finite-horizon bounds (`k ≥ N`), Banach/normed-group convergence estimates under coarse/fine local truncation and coarse-propagator defect-Lipschitz hypotheses, substepped fine-grid specializations, and concrete scalar exponential-decay and hypothesis-sharpness witnesses on `ℝ`.

**Main declarations**

- `NumericalAnalysis.fineIterate`, `NumericalAnalysis.substepPropagator`: sequential time-stepping rollout of a step-indexed fine propagator `F : ℕ → E → E` and `M`-substep composite coarse-step propagator on `[T_n, T_{n+1}]`.
- `NumericalAnalysis.pararealIterate`: Lions–Maday–Turinici Parareal predictor-corrector iteration `U_n^{(k)}` on `[AddCommGroup E]`, initialized by coarse rollout at `k = 0` and updated by `G n (U_n^{(k+1)}) + F n (U_n^{(k)}) - G n (U_n^{(k)})`.
- `NumericalAnalysis.pararealIterate_eq_fineIterate_of_le`, `NumericalAnalysis.pararealIterate_eq_of_fixedPt`, `NumericalAnalysis.pararealIterate_sub_fineIterate_succ`: exact finite-step termination `pararealIterate G F u₀ k n = fineIterate F u₀ n` for all `n ≤ k`, fixed-point consistency with `fineIterate`, and exact fine-reference defect recursion.
- `NumericalAnalysis.parareal_error_recursion_full_le`, `NumericalAnalysis.parareal_error_recursion_le`, `NumericalAnalysis.parareal_error_recursion_exp_le`: Gander–Vandewalle / Bal explicit binomial upper bound across all `(k, n)`, exact annihilation of the coarse initialization term for `n ≤ k` yielding `e k n ≤ n * (α + β) ^ (n - 1) * γ`, and uniform exponential horizon bound `T * exp ((C₁ + C₂ * T ^ p) * T) * C₃ * η`.
- `NumericalAnalysis.norm_pararealIterate_sub_fineIterate_le_pow`, `NumericalAnalysis.norm_pararealIterate_sub_le`, `NumericalAnalysis.norm_pararealIterate_sub_le_of_step_pow`, `NumericalAnalysis.norm_pararealIterate_sub_le_of_substep_pow`: pre-asymptotic (`k < n`) normed-group contraction toward `fineIterate` and Gander–Vandewalle / Bal finite-horizon global error bounds (`n ≤ N`, `n ≤ k`) against an exact reference trajectory `u`, including coarse-step `C_F * ΔT * Δt ^ q` and single-step `C_F * Δt ^ (q + 1)` hypotheses (with `M`-substep propagation from single fine substeps).
- `NumericalAnalysis.pararealIterate_expDecay_zero_error_pos`, `NumericalAnalysis.pararealIterate_expDecay_two_eq`, `NumericalAnalysis.exists_pararealIterate_lt_iter_error_pos`: concrete scalar `ℝ` witnesses for exponential decay (`G x = (1 + ΔT)⁻¹ * x`, `H x = exp (-ΔT) * x`, `F = H`, `N = 2`) and sharpness of the iteration-count hypothesis `n ≤ k`.

**Sources**: [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*; [Bal 2005](https://doi.org/10.1007/3-540-26825-1_46), *Stability of the Parareal Algorithm*; [Lions, Maday & Turinici 2001](https://doi.org/10.1016/s0764-4442(00)01793-6), *Résolution d'EDP par un schéma en temps « pararéel »*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*


### Two-Level and Multi-Level Parareal Error Convergence Theory

`PaperLib.NumericalAnalysis.TimeIntegration.Parareal.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Parareal/Convergence.lean) · 31 public theorems · 7 definitions · 1,065 lines

Two-level and multi-level Parareal convergence theorems in normed abelian groups built directly on the canonical sequential-trajectory and predictor–corrector operators `seqTraj`, `pararealStep`, and `pararealIter` from `PaperLib.NumericalAnalysis.TimeIntegration.Parareal`:

1. **Two-level Parareal convergence with exact or non-exact fine solvers**: general non-exact-fine binomial and exponential error bounds (`norm_pararealIter_sub_binomial_le`, `norm_pararealIter_sub_le`), Gander–Hairer superlinear convergence (`norm_pararealIter_sub_exactFine_le`), and initial-guess rollout bounds (`norm_pararealIter_sub_binomial_of_init_le`, `norm_pararealIter_sub_of_init_le`) supporting averaged coarse propagators and arbitrary initialized predictors.
2. **Multi-level recursive Parareal**: `exactMultilevelRollout` and `multilevelParareal` with level-consistent step-index offsets (`offset + m` at level `l + 1` and `(offset + m) * N` at level `l`), flattened single-level equivalence `exactMultilevelRollout_eq_seqTraj`, exact finite-step termination `multilevelParareal_eq_exact_of_le`, inductive error unrolling `multilevel_induction_le`, binomial and exponential multi-level error bounds (`multilevelParareal_norm_sub_binomial_le`, `multilevelParareal_norm_sub_le`), geometric-series product estimates (`multilevel_delta0_product_le`, `multilevel_term_product_le`, `multilevel_sum_product_le`), and uniform-coarsening asymptotic bounds (`multilevelParareal_norm_sub_uniform_le`, `multilevelParareal_norm_sub_uniform_geom_le`).

**Main declarations**

- `NumericalAnalysis.Parareal.norm_pararealIter_sub_binomial_le`, `NumericalAnalysis.Parareal.norm_pararealIter_sub_le`, `NumericalAnalysis.Parareal.norm_pararealIter_sub_exactFine_le`, `NumericalAnalysis.Parareal.norm_pararealIter_sub_binomial_of_init_le`, `NumericalAnalysis.Parareal.norm_pararealIter_sub_of_init_le`.
- `NumericalAnalysis.Parareal.exactMultilevelRollout`, `NumericalAnalysis.Parareal.exactMultilevelRollout_eq_seqTraj`, `NumericalAnalysis.Parareal.multilevelParareal`, `NumericalAnalysis.Parareal.multilevelParareal_eq_exact_of_le`, `NumericalAnalysis.Parareal.multilevel_induction_le`, `NumericalAnalysis.Parareal.levelBinomErrorTerm`, `NumericalAnalysis.Parareal.levelBinomAmpFactor`, `NumericalAnalysis.Parareal.levelErrorTerm`, `NumericalAnalysis.Parareal.levelAmpFactor`, `NumericalAnalysis.Parareal.multilevelParareal_norm_sub_binomial_le`, `NumericalAnalysis.Parareal.multilevelParareal_norm_sub_le`, `NumericalAnalysis.Parareal.multilevel_delta0_product_le`, `NumericalAnalysis.Parareal.multilevel_term_product_le`, `NumericalAnalysis.Parareal.multilevel_sum_product_le`, `NumericalAnalysis.Parareal.multilevelParareal_norm_sub_uniform_le`, `NumericalAnalysis.Parareal.multilevelParareal_norm_sub_uniform_geom_le`.

**Sources**: [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*; [Bal 2005](https://doi.org/10.1007/3-540-26825-1_46), *Stability of the Parareal Algorithm*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*


### Discrete Parareal Error Recurrence and Generating-Function Binomial Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.Parareal.Recurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Parareal/Recurrence.lean) · 15 public theorems · 1 definitions · 515 lines

General discrete two-parameter Parareal error recurrence, comparison principles, negative-binomial power series identities, finite Mean Value Theorem binomial coefficient estimates, and closed-form binomial-plus-defect recurrence bounds.

**Main declarations**

- `NumericalAnalysis.Parareal.pararealRecurrence`, `NumericalAnalysis.Parareal.pararealRecurrence_nonneg`, `NumericalAnalysis.Parareal.le_pararealRecurrence_of_le`, `NumericalAnalysis.Parareal.le_pararealRecurrence`.
- `NumericalAnalysis.Parareal.inv_one_sub_pow_hasSum`, `NumericalAnalysis.Parareal.inv_one_sub_pow_eq_tsum`, `NumericalAnalysis.Parareal.binomial_bound_one`, `NumericalAnalysis.Parareal.sum_choose_mul_pow_le_mvt`, `NumericalAnalysis.Parareal.binomial_bound_two`, `NumericalAnalysis.Parareal.pararealRecurrence_le_self`, `NumericalAnalysis.Parareal.pararealRecurrence_le`.

**Sources**: [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*; [Bal 2005](https://doi.org/10.1007/3-540-26825-1_46), *Stability of the Parareal Algorithm*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*


### Concrete Two-Level and Three-Level Parareal Examples on `ℝ`

`PaperLib.NumericalAnalysis.TimeIntegration.Parareal.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Parareal/Witnesses.lean) · 5 public theorems · 0 definitions · 415 lines

Concrete convergence examples and instantiations for `NumericalAnalysis.Parareal`, building on `PaperLib.NumericalAnalysis.TimeIntegration.Parareal.Convergence`:

1. Two-level exact-fine Parareal convergence for the scalar decay equation `u' = -u` with Forward Euler coarse propagation (`pararealIter_linearDecay_exactFine_le` and its concrete specialization `pararealIter_linearDecay_concrete_witness`).
2. A three-level example with a perturbed fine solver (`threeLevelDecayWitness_norm_sub_le`).
3. Three-level non-autonomous examples illustrating level-consistent offset indexing at both zero and nonzero top-level offsets (`threeLevelTimeDependentOffset_exact_witness` and `threeLevelTimeDependentDecayWitness_norm_sub_le`).

**Main declarations**

- `NumericalAnalysis.Parareal.pararealIter_linearDecay_exactFine_le`
- `NumericalAnalysis.Parareal.pararealIter_linearDecay_concrete_witness`
- `NumericalAnalysis.Parareal.threeLevelDecayWitness_norm_sub_le`
- `NumericalAnalysis.Parareal.threeLevelTimeDependentOffset_exact_witness`
- `NumericalAnalysis.Parareal.threeLevelTimeDependentDecayWitness_norm_sub_le`

**Sources**: [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*; [Bal 2005](https://doi.org/10.1007/3-540-26825-1_46), *Stability of the Parareal Algorithm*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*; [Lions, Maday & Turinici 2001](https://doi.org/10.1016/s0764-4442(00)01793-6), *Résolution d'EDP par un schéma en temps « pararéel »*


