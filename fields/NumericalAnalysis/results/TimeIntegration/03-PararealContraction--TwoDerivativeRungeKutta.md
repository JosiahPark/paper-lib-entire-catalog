# Time Integration — PararealContraction – TwoDerivativeRungeKutta

Area `PaperLib.NumericalAnalysis.TimeIntegration` of DeepMind's PaperLib: 254 modules, 12,209 public theorems, 2,107 definitions. This file is part 3 of 4 (77 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PararealContraction` | 25 | Parareal Time-Parallel Iteration and Strictly Lower-Triangular Toeplitz Contraction |
| `PararealConvergence` | 5 | Nonlinear Parareal Convergence and Superlinear Error Bounds |
| `PararealFlowSplitting` | 36 | Nonlinear Parareal Convergence, Variational Flow Perturbation, and Substep Lipschitz Bounds |
| `PararealRecurrence` | 46 | Two-Parameter Parareal Error Recurrences and Predictor–Corrector Bounds |
| `PartitionedRungeKutta` | 59 | Linear Symmetry and Partitioned Runge–Kutta Schemes |
| `Patankar` | 63 | Production–Destruction Systems and Modified Patankar–Euler Integrators |
| `PeacemanRachford` | 20 | Peaceman-Rachford Alternating Direction Implicit Splitting and Relaxation |
| `PerturbedRungeKutta` | 47 | Mixed-Precision Perturbed Runge–Kutta Schemes and Linear-Autonomous Stage Expansions |
| `PoissonIntegrator` | 77 | Hilbert-Space Almost-Poisson Brackets and Exact-Quadrature Poisson Integrators |
| `PolarizedDiscreteGradient` | 39 | Dahlby–Owren Multi-Step Polarizations and Polarized Discrete Gradients |
| `ProjectedStep` | 49 | Projected One-Step Time Integration and Contractive Truncation Error Bounds |
| `ProjectiveForwardEuler` | 41 | Projective Forward Euler and Variable-Step Projective Integration |
| `ProjectorSplitting` | 10 | Projector Splitting Integrator and Curvature-Independent Error Bounds |
| `QuadraticInvariant` | 75 | Affine-Quadratic Invariants, Implicit Midpoint, and Symplectic DISRK Composition |
| `RKCQConvergence` | 25 | Runge–Kutta Convolution Quadrature Convergence and Fractional Specializations |
| `RKCQKernelBounds` | 9 | Holomorphic Functional Calculus Bounds for Convolution Quadrature Kernels |
| `RKCQPeanoKernel` | 6 | Peano-Kernel Bromwich Error Reduction for Runge–Kutta Convolution Quadrature |
| `RKCQSharpness` | 2 | Sharpness Counterexamples for RKCQ Convergence Hypotheses |
| `RKCQStability` | 21 | Runge–Kutta Convolution Quadrature Stability, Spectral Inclusion, and Rank-One Splitting |
| `RKCQTransferBounds` | 3 | Runge--Kutta Convolution Quadrature Transfer-Error Vertical Integral Bounds |
| `RKCQWeights` | 34 | Runge–Kutta Convolution Quadrature Generating Symbols and Weights |
| `RKMK` | 25 | Runge–Kutta–Munthe–Kaas (RKMK) Integrators on Lie Groups and Algebras |
| `RKMKOrderFour` | 12 | Fourth-Order Butcher Conditions and Explicit RKMK4 Convergence |
| `RadauCollocation` | 57 | Radau IIA Collocation Runge–Kutta Methods |
| `RadauCollocationExt` | 40 | Right Legendre–Gauss–Radau Quadrature on `[0, 1]` and Radau IIA Collocation |
| `RadauRungeKutta` | 77 | Radau Runge–Kutta Methods, Stability at Infinity, and Symplectic-Dual Adjoint Tableaus |
| `Relaxation/AnalyticOrder` | 29 | Analytic Local-Order Theory for Non-Autonomous Runge–Kutta Methods |
| `Relaxation/Basic` | 49 | Embedded Runge–Kutta Sets, Multiple Relaxation Operators, and Linear/Affine Invariants |
| `Relaxation/OrderFour` | 32 | Order-Three and Order-Four Analytic Butcher Order Theory and Classical RK4 |
| `RelaxationRungeKutta` | 111 | Relaxation Runge–Kutta Methods for Nonlinear Convex Invariants |
| `ResolventNewton` | 7 | Resolvent–Newton Integral Steps for Evolution Equations |
| `Richardson` | 41 | Richardson Extrapolation and Order-Four Richardson–Strang Splitting |
| `RosenbrockWanner` | 65 | Linearly Implicit Rosenbrock–Wanner Methods for Differential–Algebraic Equations |
| `RungeKutta` | 122 | One-Step Numerical Flows, Runge–Kutta Tableaus, and Strong Stability Preservation |
| `RungeKutta/ButcherOrder` | 41 | Runge–Kutta Butcher Order Conditions, Classical Tableaux, and Global Convergence |
| `RungeKutta/DahlquistStability` | 61 | Dahlquist Stability Functions, Explicit Barriers, and A/L/B-Stability |
| `RungeKutta/KraaijevangerMonotonicity` | 12 | Kraaijevanger Algebraic Absolute Monotonicity for Runge–Kutta Methods |
| `RungeKutta/MultiratePartitionedRK` | 66 | Partitioned Runge–Kutta Methods, Kronecker Stability, and Kraaijevanger SSP Necessity |
| `RungeKuttaFour` | 56 | Explicit Fourth-Order Runge–Kutta Discretization |
| `RungeKuttaPerturbation` | 16 | Runge–Kutta Stage Perturbation Stability and Variable-Step Discrete Grönwall Estimates |
| `SDIRK` | 84 | Singly Diagonally Implicit Runge–Kutta Tableaus and Fourth-Order Algebraic Stability |
| `SStability` | 48 | Prothero–Robinson $S$-Stability and Alexander DIRK3 Stability |
| `ScalarAuxiliaryVariable/Basic` | 83 | Scalar Auxiliary Variable (SAV) Continuous Gradient-Flow Theory |
| `ScalarAuxiliaryVariable/Scheme` | 46 | SAV Time-Stepping Schemes, Sherman–Morrison Decoupling, and Commuting Symmetry |
| `SchrodingerPotential` | 56 | Sobolev Potential Multiplication, Unitary Phase Propagators, and Laplacian Commutators |
| `SchrodingerStrang` | 20 | Strang Splitting Error Analysis for the Linear Schrödinger Equation |
| `SchrodingerStrangSharpness` | 3 | Sharpness of `C_b⁴` Regularity for Schrödinger Strang Splitting |
| `SecantAdjoint` | 66 | Secant Linearization, Oblique Projectors, and Piecewise Adjoint Integration by Parts |
| `SecondOrderSSP` | 6 | Two-Stage Strong Stability Preserving Runge-Kutta Time Integration |
| `SelectiveQuenching` | 45 | Variable-Step Integrators and Selective Quenching Error Control |
| `SeparableSplitting` | 145 | Separable Symplectic Splitting Integrators |
| `ShengSuzuki` | 45 | Sheng–Suzuki Splitting Order Barrier and Yoshida–Forest Negative-Weight Analysis |
| `SignatureMatrix` | 91 | Signature Matrices, Transversals, and Offset Duality for DAEs |
| `SobolevTruncation` | 11 | Sobolev Integral Peano Remainders for Time Discretizations |
| `SolutionSplitting/FrameSplitting` | 47 | Tight Operator Frames and Block Operator Splittings on Direct-Sum Hilbert Spaces |
| `SolutionSplitting/OperatorSchemes` | 29 | Continuous Energy Estimates and Samarskii Two- and Three-Level Operator Schemes |
| `SolutionSplitting/SplitSchemes` | 39 | Diagonal and Alternating-Triangular Solution Splitting Schemes |
| `SpectralDeferredCorrection` | 36 | Explicit Spectral Deferred Correction on Collocation Nodes |
| `SplitRungeKutta` | 79 | Split Mixed-Precision Runge–Kutta Methods |
| `SplitSDC` | 116 | Zero-to-Node Split Spectral Deferred Correction and Preconditioners |
| `SymmetricAdjoint` | 54 | Symmetric Adjoint Tableaus and Inner/Outer Theta-Methods |
| `SymmetricCollocation` | 38 | Symmetric Gauss–Legendre Collocation and Forward–Backward Reversibility |
| `SymmetricComposition` | 23 | Analytic Order of One-Step Integrators and Symmetric Composition |
| `SymmetricFlow` | 60 | Adjoint and Symmetric One-Step Flows and Logarithmic Divided Differences |
| `SymmetricMethod` | 62 | Symmetric One-Step Methods, Adjoints, and Even-Order Theorem |
| `SymmetricStepOrder` | 27 | Symmetric One-Step Integrators: Order Two and Local Convergence |
| `SymplecticCollocation` | 40 | Symplectic Collocation, Time-Reversibility, $\mu$-Parametrization, and Alekseev–Gröbner Order |
| `SymplecticDIRK` | 52 | Symplectic Diagonally Implicit Runge–Kutta Tableaus and Iterated Midpoint Composition |
| `SymplecticPartitionedRK/Basic` | 25 | Symplectic Adjoint Butcher Tableaus and OCP Order Conditions |
| `SymplecticPartitionedRK/OrderReduction` | 6 | Explicit `s`-Stage Order-`s` Characterization and Order-Reduction Impossibility |
| `SymplecticPartitionedRK/StageOrder` | 100 | Internal Stage Orders and Canonical Explicit and Implicit Tableaus |
| `TaylorRecurrence` | 69 | Univariate Taylor Coefficient Recurrences and Differential Convolutions |
| `ThetaMethod` | 53 | Theta-Method Weighted Discretization, Energy Identities, and Truncation Bounds |
| `ThreeStageSplitting/Basic` | 53 | Three-Stage Symmetric Splitting Integrators and Hyperbola Resonance |
| `ThreeStageSplitting/Stability` | 38 | Linear Stability Intervals and BCSS Energy-Error Bound for Three-Stage Splitting |
| `TwoDerivativeRungeKutta/Basic` | 111 | Two-Derivative Runge–Kutta Tableaus, Order Conditions, and Stage Solvability |
| `TwoDerivativeRungeKutta/HermiteBirkhoff` | 56 | Hermite–Birkhoff Collocation Tableaus and Taylor Remainder Bounds |

### Parareal Time-Parallel Iteration and Strictly Lower-Triangular Toeplitz Contraction

`PaperLib.NumericalAnalysis.TimeIntegration.PararealContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PararealContraction.lean) · 25 public theorems · 3 definitions · 823 lines

Reusable time-parallel theory for the discrete Parareal time-parallel multiple-shooting algorithm on arbitrary seminormed additive commutative groups, together with constant-subdiagonal specialization of `Matrix.blockBidiagNeg` / `Matrix.blockBidiagPosInv` and the algebraic and operator-norm theory of strict subdiagonal shifts and strictly lower-triangular geometric Toeplitz matrices over rings and over `ℝ`.

**Main declarations**

- `NumericalAnalysis.Parareal.descProd_const`, `NumericalAnalysis.Parareal.blockBidiagPosInv_const_apply`, `NumericalAnalysis.Parareal.isUnit_blockBidiagNeg`, `NumericalAnalysis.Parareal.blockBidiagNeg_inv`, `NumericalAnalysis.Parareal.blockBidiagNeg_const_inv_apply`: constant-sequence descending product reduction, unitness and nonsingular inverse formulas for `Matrix.blockBidiagNeg`.
- `NumericalAnalysis.Parareal.subdiagShiftMatrix`, `NumericalAnalysis.Parareal.strictLowerToeplitz`, `NumericalAnalysis.Parareal.blockBidiagPosInv_const_mul_subdiagShiftMatrix`, `NumericalAnalysis.Parareal.strictLowerToeplitz_pow_apply`, `NumericalAnalysis.Parareal.strictLowerToeplitz_pow_eq_zero`: strict subdiagonal shift $S_n(\alpha)$, strictly lower-triangular geometric Toeplitz matrix $T_n(\beta)$, factorization $B_+^{-1}(n, \beta) S_n(\alpha) = \alpha \cdot T_n(\beta)$, closed-form entrywise powers via Pascal's hockey-stick identity, and finite-step nilpotency $T_n(\beta)^n = 0$ over rings.
- `NumericalAnalysis.Parareal.strictLowerToeplitz_pow_nonneg`, `NumericalAnalysis.Parareal.sum_abs_strictLowerToeplitz_pow_le`, `NumericalAnalysis.Parareal.linfty_opNorm_strictLowerToeplitz_pow_le`, `NumericalAnalysis.Parareal.strictLowerToeplitz_pow_mulVec_le`: entrywise nonnegativity, row-sum bounds, $\ell^\infty$ operator-norm contraction estimates, and entrywise vector bounds over `ℝ`.
- `NumericalAnalysis.Parareal.pararealError`, `NumericalAnalysis.Parareal.pararealError_eq_zero_of_le`, `NumericalAnalysis.Parareal.norm_pararealIter_le_sum`, `NumericalAnalysis.Parareal.norm_pararealIter_le_of_growth`, `NumericalAnalysis.Parareal.pararealError_norm_le_vec`, `NumericalAnalysis.Parareal.pararealError_sup_le`: Parareal error relative to `seqTraj` / `pararealIter` on seminormed groups, finite-step termination, growth stability, entrywise Toeplitz-power error domination, and the Gander–Vandewalle contraction estimate.

**Sources**: [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Golub & Van Loan 2013](https://doi.org/10.56021/9781421407944), *Matrix Computations*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*; [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*


### Nonlinear Parareal Convergence and Superlinear Error Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.PararealConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PararealConvergence.lean) · 5 public theorems · 1 definitions · 487 lines

This module establishes the Gander–Vandewalle superlinear convergence error bound for the parareal predictor–corrector iteration with autonomous fine and coarse propagators $F, G : E \to E$ on a normed commutative additive group $E$:

1. **Domain-restricted Gander–Vandewalle error bound (`norm_pararealIter_sub_seqTraj_le_on`)**: when the fine sequential trajectory $\mathcal{T}_F(x_0)(n)$ and the parareal iterates $y^i_n$ starting from $y^0 = \mathcal{T}_G(x_0)$ remain in a subset $S \subseteq E$ on which the local truncation defect satisfies $\|F(x) - G(x)\| \le \alpha \Delta t^{p+1}$, the defect difference $F - G$ is $(\gamma \Delta t^{p+1})$-Lipschitz, and $G$ is $(1 + \beta \Delta t)$-Lipschitz, the error at sweep $i$ and time slice $n$ satisfies $$\|y^i_n - \mathcal{T}_F(x_0)(n)\| \le \frac{\alpha}{\gamma} \frac{(\gamma \Delta t^{p+1})^{i+1}}{(i + 1)!} (1 + \beta \Delta t)^{n - i - 1} \prod_{j=0}^{i} (n - j).$$
2. **Global Gander–Vandewalle error bound (`norm_pararealIter_sub_seqTraj_le_of_order`)**: specialization to $S = \mathrm{univ}$ for globally Lipschitz propagators on $E$.
3. **Special cases, sharpness, and localization**: exact-coarse vanishing (`parareal_error_bound_exact_coarse`), exact sharpness at sweep $i = 0$ for constant-drift propagation on any normed space (`parareal_error_bound_shift_sharp`), and invariant-interval localization for forward Euler on expansive linear ODEs $u' = a u$ (`parareal_error_bound_linear_growth_on`).

**Main declarations**

- `NumericalAnalysis.norm_pararealIter_sub_seqTraj_le_on`: Gander–Vandewalle nonlinear parareal error bound on an invariant domain $S \subseteq E$.
- `NumericalAnalysis.norm_pararealIter_sub_seqTraj_le_of_order`: global Gander–Vandewalle nonlinear parareal error bound on $E$.
- `NumericalAnalysis.parareal_error_bound_exact_coarse`: exact zero error and zero upper bound when $G = F$.
- `NumericalAnalysis.parareal_error_bound_shift_sharp`: sharp constant-drift bound on any normed space achieving equality at sweep $i = 0$ for all $n \in \mathbb{N}$.
- `NumericalAnalysis.parareal_error_bound_linear_growth_on`: invariant-interval localization on $\mathbb{R}$ for forward Euler $F(x) = (1 + a \Delta t) x$ and $G(x) = x$.

**Sources**: [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*


### Nonlinear Parareal Convergence, Variational Flow Perturbation, and Substep Lipschitz Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.PararealFlowSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PararealFlowSplitting.lean) · 36 public theorems · 3 definitions · 952 lines

This module develops the quantitative convergence and perturbation theory for nonlinear parareal predictor–corrector iterations, continuous-time Lipschitz ordinary differential equation flows, and substep $C^1$ time-stepping propagators:

1. **Falling-product polynomials and Gander–Hairer binomial error envelopes (`pararealFallingProd`, `pararealErrorBound`)**: falling-product evaluation over `Finset.Icc 1 k`, vanishing for $n < k$, factorial-binomial identity $\pi_{n, k} / k! = \binom{n}{k}$, power bound $\pi_{n, k} \le n^k$, binomial-form identity, and the Pascal step inequality governing superlinear contraction.
2. **Initial-error maximum and Gander–Hairer nonlinear parareal convergence (`pararealInitMaxError`, `norm_pararealIter_sub_seqTraj_le_errorBound`)**: slicewise initial maximum error over `{1, ..., N}`, one-step predictor–corrector error recurrence on seminormed commutative additive groups, Gander–Hairer superlinear error bound and its $n^k / k!$ corollary, coarse-rollout error accumulation, consecutive-iterate and coarse stopping-residual bounds, and a scalar sharpness counterexample separating pointwise smallness $\|F - G\|_\infty \le \varepsilon$ from Lipschitz smallness of $F - G$.
3. **Space–time propagator splitting, variational ODE flow perturbation, and substep $C^1$ Lipschitz accumulation (`norm_sub_sub_le_of_intermediate`, `norm_flowOfLipschitz_sub_lipschitz`, `norm_iterate_sub_lipschitz_of_fderiv`)**: Lipschitz splitting across intermediate propagators, Grönwall state and variational Fréchet-derivative perturbation bounds for `TauCeti.flowOfLipschitz` on Banach spaces, and discrete Alekseev–Gröbner accumulation of $C^1$ substep truncation errors into slice-level defect Lipschitz constants $\mathcal{O}(\Delta T \, \Delta t_g^p)$.

**Main definitions**

- `NumericalAnalysis.pararealFallingProd`, `NumericalAnalysis.pararealErrorBound`: falling-product polynomial $\prod_{j=1}^k (n+1-j)$ and Gander–Hairer error envelope $(\max(1,\beta))^{n-k} (\alpha^k / k!) \pi_{n,k} \delta$.
- `NumericalAnalysis.pararealInitMaxError`: slicewise initial maximum error over $\{1, \dots, N\}$.

**Main results**

- `NumericalAnalysis.pararealFallingProd_eq_descFactorial`, `NumericalAnalysis.pararealFallingProd_div_factorial_eq_choose`, `NumericalAnalysis.pararealFallingProd_le_pow`, `NumericalAnalysis.pararealErrorBound_eq_choose`, `NumericalAnalysis.pararealErrorBound_pascal_le`: descending-factorial and binomial characterizations, monomial upper bound, and Pascal step inequality for `pararealErrorBound`.
- `NumericalAnalysis.norm_pararealStep_sub_seqTraj_succ_le`, `NumericalAnalysis.norm_pararealIter_sub_seqTraj_le_errorBound`, `NumericalAnalysis.norm_pararealIter_sub_seqTraj_le_pow`, `NumericalAnalysis.pararealInitMaxError_seqTraj_le`, `NumericalAnalysis.norm_pararealIter_succ_sub_le`, `NumericalAnalysis.norm_coarse_pararealIter_succ_sub_le`, `NumericalAnalysis.exists_pointwise_small_not_pararealErrorBound`: Gander–Hairer nonlinear parareal convergence, coarse-rollout initialization bound, stopping-residual bound, and Lipschitz-defect sharpness.
- `NumericalAnalysis.norm_sub_sub_le_of_intermediate`, `NumericalAnalysis.norm_flowOfLipschitz_sub_le_gronwall`, `NumericalAnalysis.norm_fderiv_flowOfLipschitz_sub_le`, `NumericalAnalysis.norm_flowOfLipschitz_sub_lipschitz`, `NumericalAnalysis.norm_fderiv_flowOfLipschitz_lipschitz`: intermediate propagator splitting and variational ODE flow perturbation bounds for `TauCeti.flowOfLipschitz`.
- `NumericalAnalysis.norm_iterate_sub_le`, `NumericalAnalysis.norm_fderiv_iterate_sub_le`, `NumericalAnalysis.norm_iterate_sub_lipschitz_of_fderiv`: substep $C^1$ integrator trajectory, derivative, and slice-defect Lipschitz accumulation bounds.

**Sources**: [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*; [Maday & Turinici 2002](https://doi.org/10.1016/s1631-073x(02)02467-6), *A parareal in time procedure for the control of partial differential equations*


### Two-Parameter Parareal Error Recurrences and Predictor–Corrector Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.PararealRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PararealRecurrence.lean) · 46 public theorems · 5 definitions · 892 lines

This module develops the discrete comparison theory and closed-form binomial error bounds for two-parameter parareal and surrogate-accelerated predictor–corrector recurrences:

1. **Exact reference recurrence and binomial bounds (`pararealRecurrenceExact`, `pararealHomogBound`, `pararealRecurrenceBound`)**: recursive reference sequence $E_{k, i}$ with $E_{k, 0} = 0$, $E_{0, i+1} = B E_{0, i} + \gamma$, and $E_{k+1, i+1} = B E_{k+1, i} + A E_{k, i} + \Lambda$, closed-form homogeneous and inhomogeneous binomial sums over `Finset.range (i - k)` (vanishing automatically on the subdiagonal $i \le k$), closed-interval `Finset.Icc 0 (i - k - 1)` representation when $k + 1 \le i$, and unconditional algebraic equality `pararealRecurrenceExact A B γ Λ k i = pararealRecurrenceBound A B γ Λ k i` for all $A, B, \gamma, \Lambda \in \mathbb{R}$ and $k, i \in \mathbb{N}$.
2. **Double-index comparison principles (`pararealRecurrence_le_on`, `pararealRecurrence_le`, `pararealRecurrence_le_of_nonneg_init`, `pararealRecurrence_le_homogeneous`)**: finite-horizon and global comparison theorems under $A \ge 0$ and $B \ge 0$, relaxation of the initial sweep growth factor $\beta_0 \le B$ for non-negative initial sweeps, homogeneous ($\Lambda = 0$) bounds, and subdiagonal vanishing $E_{k, i} \le 0$ ($E_{k, i} = 0$ when $E_{k, i} \ge 0$) for $i \le k$.
3. **Hockey-stick identity, power envelopes, and monotonicity (`sum_range_choose_add_eq`, `pararealHomogBound_le_choose_mul_max_pow`)**: upper-index hockey-stick summation $\sum_{l=0}^{m-1} \binom{l+k}{l} = \binom{m+k}{k+1}$, exact evaluation at $B = 1$, superlinear factor-$\binom{i}{k+1}$ envelope bound with $\max(1, B)^{i - k - 1}$, and non-negativity and monotonicity in all parameters $A, B, \gamma, \Lambda$ and in the slice index $i$.
4. **Seminormed predictor–corrector parareal error bounds (`norm_sub_seqTraj_pararealPredictor_le`, `norm_sub_seqTraj_pararealIter_le`)**: finite-horizon error estimates on arbitrary seminormed abelian groups for surrogate-corrected parareal iterations with defect $\eta \|U^{k+1}_i - U^k_i\| + \Lambda$, homogeneous and power-envelope specializations, and classical `pararealIter` error bounds.
5. **Sign-sharpness counterexamples (`exists_gt_pararealRecurrenceBound_of_neg_left`, `exists_gt_pararealRecurrenceBound_of_neg_right`)**: explicit counterexample sequences showing failure of the comparison principle whenever $A < 0$ or $B < 0$.

**Main definitions**

- `NumericalAnalysis.pararealRecurrenceExact`: recursive two-parameter parareal reference sequence.
- `NumericalAnalysis.pararealHomogBound`: closed-form homogeneous parareal binomial bound.
- `NumericalAnalysis.pararealRecurrenceBound`: closed-form inhomogeneous parareal binomial bound.

**Main results**

- `NumericalAnalysis.pararealHomogBound_eq_Icc`, `NumericalAnalysis.pararealRecurrenceBound_eq_add_sum_homog`, `NumericalAnalysis.pararealRecurrenceExact_eq_bound`: closed-interval summation rewriting for $k + 1 \le i$, additive superposition over inhomogeneous sweeps, and unconditional equality between the recursive reference sequence and the closed-form binomial formula.
- `NumericalAnalysis.pararealRecurrence_le_on`, `NumericalAnalysis.pararealRecurrence_le`, `NumericalAnalysis.pararealRecurrence_le_on_of_nonneg_init`, `NumericalAnalysis.pararealRecurrence_le_of_nonneg_init`, `NumericalAnalysis.pararealRecurrence_le_on_homogeneous`, `NumericalAnalysis.pararealRecurrence_le_homogeneous`, `NumericalAnalysis.pararealRecurrence_le_zero_of_le`, `NumericalAnalysis.pararealRecurrence_eq_zero_of_le`: double-index comparison theorems and subdiagonal vanishing.
- `NumericalAnalysis.sum_range_choose_add_eq`, `NumericalAnalysis.pararealHomogBound_one_right`, `NumericalAnalysis.pararealHomogBound_le_choose_mul_max_pow`, `NumericalAnalysis.pararealHomogBound_nonneg`, `NumericalAnalysis.pararealRecurrenceBound_nonneg`, `NumericalAnalysis.pararealHomogBound_mono_params`, `NumericalAnalysis.pararealRecurrenceBound_mono_params`, `NumericalAnalysis.pararealHomogBound_mono_right`, `NumericalAnalysis.pararealRecurrenceBound_mono_right`: hockey-stick identity, power-envelope bound, non-negativity, and parameter and slice monotonicity.
- `NumericalAnalysis.norm_sub_seqTraj_pararealPredictor_le`, `NumericalAnalysis.norm_sub_seqTraj_pararealPredictor_le_homog`, `NumericalAnalysis.norm_sub_seqTraj_pararealPredictor_le_choose_mul_max_pow`, `NumericalAnalysis.norm_sub_seqTraj_pararealIter_le`: seminormed error bounds for surrogate predictor–corrector and classical parareal iterations.
- `NumericalAnalysis.exists_gt_pararealRecurrenceBound_of_neg_left`, `NumericalAnalysis.exists_gt_pararealRecurrenceBound_of_neg_right`: sign-sharpness counterexamples for $A < 0$ and $B < 0$.

**Sources**: [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*; [Gander 2015](https://doi.org/10.1007/978-3-319-23321-5_3), *50 Years of Time Parallel Time Integration*


### Linear Symmetry and Partitioned Runge–Kutta Schemes

`PaperLib.NumericalAnalysis.TimeIntegration.PartitionedRungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PartitionedRungeKutta.lean) · 59 public theorems · 15 definitions · 1,423 lines

Linear symmetry of Runge–Kutta tableaus (`R_T(z) R_T(-z) = 1`), the exact polynomial step identity `Q_T(h L) y₁ = P_T(h L) y₀`, equivalence between linear symmetry, quadratic-Hamiltonian symplecticity, and quadratic energy conservation, and partitioned Runge–Kutta (PRK) tableaus with the Cooper–Sanz-Serna symplectic criterion, symplectic Euler, and Störmer–Verlet.

**Main declarations**

- `ButcherTableau.denomMatrix`, `ButcherTableau.denomPoly`, `ButcherTableau.numPoly`, `ButcherTableau.numPoly_eq_denomPoly_add_sum_adjugate`, `ButcherTableau.aeval_denomPoly_stageOut_eq_aeval_numPoly`.
- `ButcherTableau.IsLinearlySymmetric`, `ButcherTableau.isLinearlySymmetric_iff_poly`, `ButcherTableau.IsLinearlySymmetric.of_symmAdjoint_eq`, `ButcherTableau.IsLinearlySymmetric.of_reflectedAdjoint_eq`, `ButcherTableau.IsLinearlySymmetric.stageOut_neg_eq`, `ButcherTableau.IsLinearlySymmetric.preserves_bilinear_of_skew`, `ButcherTableau.IsLinearlySymmetric.quadHamiltonian_symplectic_and_energy`, `ButcherTableau.harmonicVecField`, `ButcherTableau.isLinearlySymmetric_of_harmonic_symplectic`, `ButcherTableau.isLinearlySymmetric_of_harmonic_energy`.
- `NumericalAnalysis.PartitionedButcherTableau`, `NumericalAnalysis.PartitionedButcherTableau.stageMap`, `NumericalAnalysis.PartitionedButcherTableau.stageOut`, `NumericalAnalysis.PartitionedButcherTableau.IsStageSolution`, `NumericalAnalysis.PartitionedButcherTableau.IsSymplectic`, `NumericalAnalysis.PartitionedButcherTableau.IsSymplectic.bilinear_stageOut_self`, `NumericalAnalysis.PartitionedButcherTableau.IsSymplectic.omega_fderiv_stageOut`, `NumericalAnalysis.PartitionedButcherTableau.IsSymplectic.pairingSymplecticForm_fderiv_stageOut`, `NumericalAnalysis.symplecticEulerPRK`, `NumericalAnalysis.symplecticEulerAdjointPRK`, `NumericalAnalysis.lobattoIIIBTwoTableau`, `NumericalAnalysis.stormerVerletPRK`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Sanz-Serna & Calvo 1994](https://doi.org/10.1007/978-1-4899-3093-4), *Numerical Hamiltonian Problems*; [Cooper 1987](https://doi.org/10.1093/imanum/7.1.1), *Stability of Runge-Kutta Methods for Trajectory Problems*; [Sanz-Serna 1988](https://doi.org/10.1007/bf01954907), *Runge-Kutta schemes for Hamiltonian systems*


### Production–Destruction Systems and Modified Patankar–Euler Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.Patankar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Patankar.lean) · 63 public theorems · 6 definitions · 964 lines

Flags: 2 formalization caveats

This module develops the reusable finite-dimensional matrix and positivity theory for production–destruction differential systems (PDS), Hadamard-modulated controlled PDS (CPDS), and the linearly implicit Modified Patankar–Euler (MPE) time-marching scheme on `ι → ℝ` for any finite index type `[Fintype ι] [DecidableEq ι]`:

1. **Production–destruction and Hadamard-modulated fluxes**: `NumericalAnalysis.pdsFlux`, `NumericalAnalysis.cpdsFlux`, exact trace identity `NumericalAnalysis.sum_hadamard_mulVec_one`, and mass conservation under transposition symmetry (`NumericalAnalysis.sum_pdsFlux_eq_zero_of_transpose`, `NumericalAnalysis.sum_cpdsFlux_eq_trace_of_transpose`, `NumericalAnalysis.sum_cpdsFlux_eq_zero_of_transpose`, `NumericalAnalysis.colBalance_of_transpose`, `NumericalAnalysis.colBalance_hadamard_of_transpose`).
2. **Patankar matrix and boundary-safe consistency**: `NumericalAnalysis.invDiag`, `NumericalAnalysis.patankarMatrix`, column-sum vanishing (`NumericalAnalysis.colSum_patankarMatrix`), unconditional flux identities valid up to boundary zeros `x i = 0` (`NumericalAnalysis.patankarMatrix_mulVec_self`, `NumericalAnalysis.patankarMatrix_hadamard_mulVec_self`), and uniform entrywise bounds (`NumericalAnalysis.abs_patankarMatrix_apply_le`, `NumericalAnalysis.sum_abs_patankarMatrix_col_le`).
3. **Modified Patankar–Euler step matrix**: `NumericalAnalysis.mpeStepMatrix`, Z-matrix structure (`NumericalAnalysis.isZMatrix_mpeStepMatrix`), unit column sums (`NumericalAnalysis.colSum_mpeStepMatrix`, `NumericalAnalysis.vecMul_one_mpeStepMatrix`), exact $\ell^1$-coercivity (`NumericalAnalysis.sum_abs_le_sum_abs_mpeStepMatrix_mulVec`), injectivity and unit invertibility (`NumericalAnalysis.mulVec_injective_mpeStepMatrix`, `NumericalAnalysis.isUnit_mpeStepMatrix`), homotopy positivity of the determinant (`NumericalAnalysis.det_mpeStepMatrix_pos`), strict column diagonal dominance and nonsingular M-matrix structure (`NumericalAnalysis.isStrictlyColDiagDominant_mpeStepMatrix`, `NumericalAnalysis.isPMatrix_mpeStepMatrix`, `NumericalAnalysis.isNonsingularMMatrix_mpeStepMatrix`), and entrywise nonnegativity of the inverse (`NumericalAnalysis.isEntrywiseNonneg_inv_mpeStepMatrix`).
4. **MPE step operator, invariants, continuity, and $O(\Delta t^2)$ residual**: `NumericalAnalysis.mpeStep`, linear-system characterization (`NumericalAnalysis.mpeStepMatrix_mulVec_mpeStep`, `NumericalAnalysis.eq_mpeStep_of_mpeStepMatrix_mulVec_eq`), $\ell^1$-contraction (`NumericalAnalysis.sum_abs_inv_mpeStepMatrix_mulVec_le`), unconditional nonnegativity and positivity preservation (`NumericalAnalysis.mpeStep_nonneg`, `NumericalAnalysis.mpeStep_pos`), exact mass conservation (`NumericalAnalysis.sum_mpeStep`), invariant box inclusion (`NumericalAnalysis.mpeStep_mem_Icc_sum`), parameter continuity right up to boundary states (`NumericalAnalysis.continuousOn_mpeStep_param`), and exact first-order local residual estimates (`NumericalAnalysis.mpeStep_sub_self`, `NumericalAnalysis.mpeStepMatrix_mulVec_mpeStep_sub_self`, `NumericalAnalysis.mpeStep_sub_euler`, `NumericalAnalysis.sum_abs_mpeStep_sub_euler_le`).
5. **Non-vacuity and sharpness witnesses**: concrete `Fin 3` interior and boundary PDS witnesses, boundary-guard sharpness on `Fin 2`, positivity/conservation contrast against explicit Euler at large step size `Δt = 10`, and negative step-size sharpness.

**Main declarations**

- `NumericalAnalysis.pdsFlux`, `NumericalAnalysis.pdsFlux_def`, `NumericalAnalysis.pdsFlux_apply`, `NumericalAnalysis.cpdsFlux`, `NumericalAnalysis.cpdsFlux_def`, `NumericalAnalysis.cpdsFlux_apply`, `NumericalAnalysis.cpdsFlux_eq_pdsFlux_hadamard`, `NumericalAnalysis.cpdsFlux_one_one`, `NumericalAnalysis.sum_hadamard_mulVec_one`, `NumericalAnalysis.sum_pdsFlux_eq_zero_of_transpose`, `NumericalAnalysis.sum_cpdsFlux_eq_trace_of_transpose`, `NumericalAnalysis.sum_cpdsFlux_eq_zero_of_transpose`, `NumericalAnalysis.colBalance_of_transpose`, `NumericalAnalysis.colBalance_hadamard_of_transpose`.
- `NumericalAnalysis.invDiag`, `NumericalAnalysis.invDiag_def`, `NumericalAnalysis.invDiag_apply`, `NumericalAnalysis.invDiag_apply_self`, `NumericalAnalysis.invDiag_apply_of_ne`, `NumericalAnalysis.patankarMatrix`, `NumericalAnalysis.patankarMatrix_def`, `NumericalAnalysis.patankarMatrix_apply`, `NumericalAnalysis.patankarMatrix_apply_self`, `NumericalAnalysis.patankarMatrix_apply_of_ne`, `NumericalAnalysis.patankarMatrix_apply_self_of_diag_zero`, `NumericalAnalysis.colSum_patankarMatrix`, `NumericalAnalysis.patankarMatrix_mulVec_self`, `NumericalAnalysis.patankarMatrix_hadamard_mulVec_self`, `NumericalAnalysis.abs_patankarMatrix_apply_le`, `NumericalAnalysis.sum_abs_patankarMatrix_col_le`.
- `NumericalAnalysis.mpeStepMatrix`, `NumericalAnalysis.mpeStepMatrix_def`, `NumericalAnalysis.mpeStepMatrix_zero`, `NumericalAnalysis.mpeStepMatrix_apply_self`, `NumericalAnalysis.mpeStepMatrix_apply_of_ne`, `NumericalAnalysis.mpeStepMatrix_apply_self_of_diag_zero`, `NumericalAnalysis.isZMatrix_mpeStepMatrix`, `NumericalAnalysis.colSum_mpeStepMatrix`, `NumericalAnalysis.vecMul_one_mpeStepMatrix`, `NumericalAnalysis.one_le_mpeStepMatrix_diag`, `NumericalAnalysis.sum_abs_le_sum_abs_mpeStepMatrix_mulVec`, `NumericalAnalysis.mulVec_injective_mpeStepMatrix`, `NumericalAnalysis.isUnit_mpeStepMatrix`, `NumericalAnalysis.det_mpeStepMatrix_pos`, `NumericalAnalysis.isStrictlyColDiagDominant_mpeStepMatrix`, `NumericalAnalysis.isPMatrix_mpeStepMatrix`, `NumericalAnalysis.isNonsingularMMatrix_mpeStepMatrix`, `NumericalAnalysis.isEntrywiseNonneg_inv_mpeStepMatrix`.
- `NumericalAnalysis.mpeStep`, `NumericalAnalysis.mpeStep_def`, `NumericalAnalysis.mpeStep_apply`, `NumericalAnalysis.mpeStep_zero`, `NumericalAnalysis.mpeStepMatrix_mulVec_mpeStep`, `NumericalAnalysis.eq_mpeStep_of_mpeStepMatrix_mulVec_eq`, `NumericalAnalysis.sum_abs_inv_mpeStepMatrix_mulVec_le`, `NumericalAnalysis.mpeStep_nonneg`, `NumericalAnalysis.mpeStep_pos`, `NumericalAnalysis.sum_mpeStep`, `NumericalAnalysis.mpeStep_mem_Icc_sum`, `NumericalAnalysis.continuousOn_mpeStep_param`, `NumericalAnalysis.mpeStep_sub_self`, `NumericalAnalysis.mpeStepMatrix_mulVec_mpeStep_sub_self`, `NumericalAnalysis.mpeStep_sub_euler`, `NumericalAnalysis.sum_abs_mpeStep_sub_euler_le`.
- `NumericalAnalysis.mpe_finThree_interior_witness`, `NumericalAnalysis.mpe_finThree_boundary_witness`, `NumericalAnalysis.patankarMatrix_boundary_guard_sharpness`, `NumericalAnalysis.mpe_sharpness_vs_explicit_euler_finTwo`, `NumericalAnalysis.mpeStepMatrix_neg_step_sharpness`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Burchard, Deleersnijder & Meister 2003](https://doi.org/10.1016/s0168-9274(03)00101-6), *A high-order conservative Patankar-type discretisation for stiff systems of production–destruction equations*; [Kopecz & Meister 2018](https://doi.org/10.1016/j.apnum.2017.09.004), *On order conditions for modified Patankar–Runge–Kutta schemes*


### Peaceman-Rachford Alternating Direction Implicit Splitting and Relaxation

`PaperLib.NumericalAnalysis.TimeIntegration.PeacemanRachford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PeacemanRachford.lean) · 20 public theorems · 3 definitions · 266 lines

This module develops the Peaceman-Rachford alternating direction implicit (ADI) two-half-step splitting relation on planar scalar fields, modal half-step amplification factors on rectangular Dirichlet Fourier sine eigenmodes, non-vacuity and separation witnesses, and explicit Euler vorticity relaxation stability and fixed-point characterizations.

**Main declarations**

- `IsPeacemanRachfordADIStep`, `adiHalfStepFactor`, `isPeacemanRachfordADIStep_sineMode2D`, `exists_nontrivial_isPeacemanRachfordADIStep`, `not_isPeacemanRachfordADIStep_unit_mismatch`: Peaceman-Rachford ADI two-half-step splitting on genuine non-constant 2D sine eigenmodes.
- `explicitEulerRelaxationStep`, `explicitEulerRelaxationStep_sub_eq`, `explicitEulerRelaxationStep_fixedPoint_iff`, `explicitEuler_amplification_abs_le_one_iff`: explicit Euler vorticity relaxation update and amplification stability.

**Sources**: [Strikwerda 2004](https://doi.org/10.1137/1.9780898717938), *Finite Difference Schemes and Partial Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Peaceman & Rachford 1955](https://doi.org/10.1137/0103003), *The Numerical Solution of Parabolic and Elliptic Differential Equations*


### Mixed-Precision Perturbed Runge–Kutta Schemes and Linear-Autonomous Stage Expansions

`PaperLib.NumericalAnalysis.TimeIntegration.PerturbedRungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PerturbedRungeKutta.lean) · 47 public theorems · 5 definitions · 910 lines

Banach-space perturbation analysis for Runge–Kutta schemes with a low-precision or approximate stage right-hand side (`perturbedExplicitStep`, `perturbedStep`) following Grant's mixed-precision Runge–Kutta local truncation error estimate, together with recursive linear-autonomous stage polynomials (`iterStageCoeff`), linear-autonomous order conditions (`IsLinearAutonomousOrder`), exact truncated exponential Taylor expansions for explicit linear Runge–Kutta steps, and the canonical $p$-stage $p$th-order explicit linear Taylor Butcher tableau (`linearTaylorTableau`).

**Main declarations**

- `ButcherTableau.perturbedExplicitStep`, `ButcherTableau.perturbedStep`: mixed-precision Runge–Kutta one-step maps combining an approximate stage vector field `fPert` with an exact readout vector field `f` via `stageOut`, `explicitStages`, and `stages`.
- `ButcherTableau.norm_explicitStages_perturbed_sub_le`, `ButcherTableau.norm_perturbedExplicitStep_sub_explicitStep_le`, `ButcherTableau.norm_perturbedExplicitStep_sub_le`, `ButcherTableau.norm_perturbedExplicitStep_local_error_le`, `ButcherTableau.norm_stages_perturbed_sub_le`, `ButcherTableau.norm_perturbedStep_sub_rkStep_le`, `ButcherTableau.norm_perturbedStep_local_error_le`: Grant-type $\mathcal{O}(\varepsilon h^2)$ stage and one-step perturbation bounds and $\mathcal{O}(|h|^{p+1}) + \mathcal{O}(\varepsilon h^2)$ local truncation error estimates on real normed and Banach spaces without requiring derivatives of `fPert - f`.
- `ButcherTableau.iterStageCoeff`, `ButcherTableau.iterStageCoeff_eq_zero_of_lt`, `ButcherTableau.explicitStages_linearMap`, `ButcherTableau.explicitStep_linearMap`, `ButcherTableau.perturbedExplicitStep_linearMap`, `ButcherTableau.IsLinearAutonomousOrder`, `ButcherTableau.explicitStep_linearMap_eq_taylor`: recursive stage polynomial coefficients $d_{i,l}$, exact finite power-series expansions of explicit and mixed-precision Runge–Kutta steps on linear autonomous systems, and reduction to the exact truncated exponential series when `IsLinearAutonomousOrder s` holds.
- `ButcherTableau.linearTaylorTableau`, `ButcherTableau.linearTaylorTableau_isExplicit`, `ButcherTableau.linearTaylorTableau_isNodeConsistent`, `ButcherTableau.linearTaylorTableau_isLinearAutonomousOrder`: canonical $p$-stage $p$th-order explicit linear Taylor Butcher tableau for every $p \ge 1$.
- `ButcherTableau.exists_isLinearAutonomousOrder_and_not`, `ButcherTableau.exists_perturbedExplicitStep_ne_explicitStep`: nontrivial positive and negative separation witnesses.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Hilbert-Space Almost-Poisson Brackets and Exact-Quadrature Poisson Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.PoissonIntegrator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PoissonIntegrator.lean) · 77 public theorems · 10 definitions · 1,436 lines

General Hilbert-space formalization of almost-Poisson brackets (`A : W → W →L[ℝ] W →L[ℝ] ℝ` without assuming the Jacobi identity), skew-adjoint operator realizations `J : W → W →L[ℝ] W`, the Average Vector Field (AVF) and midpoint-frozen Poisson integrators, exactness of Gauss–Legendre quadrature along polynomial-gradient chords (`1`-point implicit midpoint equivalence for quadratic Hamiltonians and `2`-point exactness for cubic Hamiltonians), Galerkin subspace projection, and Cohen–Hairer conservation of linear and quadratic Casimirs.

**Main declarations**

- `NumericalAnalysis.IsSkewSymmetricBracket`, `NumericalAnalysis.bracketOfOp`, `NumericalAnalysis.isSkewSymmetricBracket_bracketOfOp_iff`, `NumericalAnalysis.isSkewSymmetricBracket_bracketOfOp_iff_adjoint`: skew-symmetric brackets and skew-adjoint operator realizations.
- `NumericalAnalysis.IsBracketCasimirVec`, `NumericalAnalysis.IsBracketCasimir`, `NumericalAnalysis.hasDerivAt_comp_eq_zero_of_isSkewSymmetricBracket`, `NumericalAnalysis.energy_eq_of_poissonFlow`, `NumericalAnalysis.casimir_eq_of_poissonFlow`: Casimirs and continuous-time energy/Casimir conservation.
- `NumericalAnalysis.avfGrad`, `NumericalAnalysis.intervalIntegral_gradient_div`, `NumericalAnalysis.inner_avfGrad_sub_eq`, `NumericalAnalysis.IsPoissonBracketStep`, `NumericalAnalysis.IsPoissonBracketStep.energy_eq`, `NumericalAnalysis.energy_eq_of_isPoissonBracketStep_seq`, `NumericalAnalysis.avfGrad_comp_subtypeL`, `NumericalAnalysis.isPoissonBracketStep_submodule_iff`, `NumericalAnalysis.energy_eq_of_isPoissonBracketStep_submodule`: AVF gradient, chord identity, discrete energy conservation, and Hilbert-subspace Galerkin projection.
- `NumericalAnalysis.quadAvfGrad`, `NumericalAnalysis.IsQuadPoissonBracketStep`, `NumericalAnalysis.unitRule_eval_sum_pow_smul_eq_integral`, `NumericalAnalysis.quadAvfGrad_eq_avfGrad_of_poly`, `NumericalAnalysis.IsQuadPoissonBracketStep.energy_eq_of_poly`, `NumericalAnalysis.intervalIntegral_bilinear_chord`, `NumericalAnalysis.quad_eval_bilinear_chord`, `NumericalAnalysis.intervalIntegral_inner_chord_self`: quadrature-discretized AVF steps and vector-valued bilinear/polynomial chord integration.
- `NumericalAnalysis.hasGradientAt_quadratic`, `NumericalAnalysis.quadratic_sub_eq_inner_midpoint`, `NumericalAnalysis.quadAvfGrad_gaussLegendre_zero`, `NumericalAnalysis.isPoissonBracketStep_iff_gaussLegendre_zero_of_quadratic`, `NumericalAnalysis.energy_eq_of_isQuadPoissonBracketStep_gaussLegendre_zero_quadratic`, `NumericalAnalysis.quadAvfGrad_gaussLegendre_one_eq_avfGrad_of_deg_two`, `NumericalAnalysis.hasGradientAt_cubic_of_symmBilin`, `NumericalAnalysis.energy_eq_of_isQuadPoissonBracketStep_gaussLegendre_one_cubic`: quadratic midpoint equivalence and `2`-point Gauss–Legendre exactness for cubic Hamiltonians.
- `NumericalAnalysis.inner_eq_of_isPoissonBracketStep`, `NumericalAnalysis.inner_eq_of_isQuadPoissonBracketStep`, `NumericalAnalysis.quadratic_eq_of_isPoissonBracketStep_of_casimirVec`, `NumericalAnalysis.quadratic_eq_of_isQuadPoissonBracketStep_of_casimirVec`, `NumericalAnalysis.quadratic_eq_of_isQuadPoissonBracketStep_midpoint_of_isBracketCasimir`, `NumericalAnalysis.quadratic_eq_of_isQuadPoissonBracketStep_constBracket_of_isBracketCasimir`: Cohen–Hairer linear and quadratic Casimir conservation.
- `NumericalAnalysis.not_isSkewSymmetricBracket_id_plane`, `NumericalAnalysis.harmonicOscillator_gaussLegendre_zero_witness`, `NumericalAnalysis.cubicHamiltonian_gaussLegendre_one_witness`, `NumericalAnalysis.cubicHamiltonian_gaussLegendre_zero_energy_drift`, `NumericalAnalysis.nonSkewBracket_energy_drift`, `NumericalAnalysis.crossProduct_midpoint_casimir_witness`, `NumericalAnalysis.crossProduct_leftFrozen_casimir_drift`: `[Nontrivial]` positive and sharpness witnesses on `EuclideanSpace ℝ (Fin 2)` and `EuclideanSpace ℝ (Fin 3)`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Quispel & McLaren 2008](https://doi.org/10.1088/1751-8113/41/4/045206), *A new class of energy-preserving numerical integration methods*; [Cohen & Hairer 2011](https://doi.org/10.1007/s10543-011-0310-z), *Linear energy-preserving integrators for Poisson systems*; [Gonzalez 1996](https://doi.org/10.1007/bf02440162), *Time integration and discrete Hamiltonian systems*


### Dahlby–Owren Multi-Step Polarizations and Polarized Discrete Gradients

`PaperLib.NumericalAnalysis.TimeIntegration.PolarizedDiscreteGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/PolarizedDiscreteGradient.lean) · 39 public theorems · 7 definitions · 582 lines

Reusable foundations for multi-step polarized energies and polarized discrete gradients on finite-dimensional Euclidean spaces:

1. **Multi-step and permutation-free polarizations**: cyclic left-shift `cyclicShiftTuple`, Dahlby–Owren cyclic-shift polarizations `IsMultiStepPolarization`, permutation-invariant polarizations `IsPermutationFreePolarization`, coincidence at $p = 2$, and reversal invariance.
2. **Polarized discrete gradients and symmetrization**: $p$-step polarized discrete gradients `IsPolarizedDiscreteGradient`, symmetric polarized discrete gradients `IsSymmetricPolarizedDiscreteGradient`, automatic argument-swap symmetry of $\overline{U}$ at $p = 2$, and Dahlby–Owren reversal symmetrization `symmetrizePolarizedGrad`.
3. **Functoriality and dimensional characterization**: linear pullback along arbitrary matrices `B : Matrix m n ℝ`, coordinatewise sum lifting from `IsScalarPolarizedDiscreteGradient`, automatic 1D reversal symmetry under continuity (`[Unique n]`), and a non-symmetric 2D affine polarized discrete gradient witness for a quadratic energy.

**Main declarations**

- `NumericalAnalysis.cyclicShiftTuple`, `NumericalAnalysis.cyclicShiftTuple_def`, `NumericalAnalysis.cyclicShiftTuple_apply`, `NumericalAnalysis.cyclicShiftTuple_const`.
- `NumericalAnalysis.IsMultiStepPolarization`, `NumericalAnalysis.isMultiStepPolarization_def`, `NumericalAnalysis.isMultiStepPolarization_iff`, `NumericalAnalysis.IsMultiStepPolarization.const`, `NumericalAnalysis.IsMultiStepPolarization.cyclicShift`.
- `NumericalAnalysis.IsPermutationFreePolarization`, `NumericalAnalysis.isPermutationFreePolarization_def`, `NumericalAnalysis.isPermutationFreePolarization_iff`, `NumericalAnalysis.IsPermutationFreePolarization.const`, `NumericalAnalysis.IsPermutationFreePolarization.perm`, `NumericalAnalysis.IsPermutationFreePolarization.isMultiStepPolarization`, `NumericalAnalysis.IsPermutationFreePolarization.rev_eq`, `NumericalAnalysis.isMultiStepPolarization_two_iff_isPermutationFreePolarization`.
- `NumericalAnalysis.symmetrizePolarizedGrad`, `NumericalAnalysis.symmetrizePolarizedGrad_def`, `NumericalAnalysis.symmetrizePolarizedGrad_apply`.
- `NumericalAnalysis.IsPolarizedDiscreteGradient`, `NumericalAnalysis.isPolarizedDiscreteGradient_def`, `NumericalAnalysis.isPolarizedDiscreteGradient_iff`, `NumericalAnalysis.IsPolarizedDiscreteGradient.secant`, `NumericalAnalysis.IsPolarizedDiscreteGradient.consistent`, `NumericalAnalysis.IsSymmetricPolarizedDiscreteGradient`, `NumericalAnalysis.isSymmetricPolarizedDiscreteGradient_def`, `NumericalAnalysis.isSymmetricPolarizedDiscreteGradient_iff`, `NumericalAnalysis.IsSymmetricPolarizedDiscreteGradient.toPolarized`, `NumericalAnalysis.IsSymmetricPolarizedDiscreteGradient.rev`, `NumericalAnalysis.ubar_two_swap_of_isPolarizedDiscreteGradient`, `NumericalAnalysis.isSymmetricPolarizedDiscreteGradient_symmetrizePolarizedGrad`, `NumericalAnalysis.isSymmetricPolarizedDiscreteGradient_of_unique`.
- `NumericalAnalysis.IsMultiStepPolarization.comp_mulVec`, `NumericalAnalysis.IsPermutationFreePolarization.comp_mulVec`, `NumericalAnalysis.IsPolarizedDiscreteGradient.comp_mulVec`, `NumericalAnalysis.IsSymmetricPolarizedDiscreteGradient.comp_mulVec`, `NumericalAnalysis.IsScalarPolarizedDiscreteGradient`, `NumericalAnalysis.isScalarPolarizedDiscreteGradient_def`, `NumericalAnalysis.isScalarPolarizedDiscreteGradient_iff`, `NumericalAnalysis.IsScalarPolarizedDiscreteGradient.secant`, `NumericalAnalysis.IsScalarPolarizedDiscreteGradient.consistent`, `NumericalAnalysis.isMultiStepPolarization_sum`, `NumericalAnalysis.isPolarizedDiscreteGradient_sum`, `NumericalAnalysis.isSymmetricPolarizedDiscreteGradient_sum`, `NumericalAnalysis.exists_isPolarizedDiscreteGradient_not_symmetric_fin_two`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Dahlby & Owren 2011](https://doi.org/10.1137/100810174), *A General Framework for Deriving Integral Preserving Numerical Methods for PDEs*; [Gonzalez 1996](https://doi.org/10.1007/bf02440162), *Time integration and discrete Hamiltonian systems*


### Projected One-Step Time Integration and Contractive Truncation Error Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.ProjectedStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ProjectedStep.lean) · 49 public theorems · 4 definitions · 703 lines

Under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), this module develops abstract Banach- and Hilbert-space error propagation theory for projected discrete time-stepping schemes $x_{k+1} = P(F(x_k))$ (such as rank-truncated matrix product state and low-rank tensor-network integrators, projected gradient/manifold integrators, and nonlinearly compressed explicit one-step schemes) compared against their untruncated reference rollouts $y_{k+1} = F(y_k)$.

**Main definitions**

- `PaperLib.NumericalAnalysis.projectedRollout`: projected discrete rollout `x_0 = x₀`, `x_{k+1} = P (F x_k)`.
- `PaperLib.NumericalAnalysis.untruncatedRollout`: untruncated reference discrete rollout `y_0 = x₀`, `y_{k+1} = F y_k`.
- `PaperLib.NumericalAnalysis.projectedTruncationError`: global projection-induced truncation error `e_k = projectedRollout P F x₀ k - untruncatedRollout F y₀ k`.
- `PaperLib.NumericalAnalysis.explicitEulerLinear`: linear explicit Euler one-step operator `I + Δt • L` on a real module.

**Main results**

- `PaperLib.NumericalAnalysis.projectedRollout_eq_iterate`, `PaperLib.NumericalAnalysis.untruncatedRollout_eq_iterate`, `PaperLib.NumericalAnalysis.projectedTruncationError_succ_eq`: function-iteration characterizations and exact one-step decomposition into local projection defect plus propagated map discrepancy.
- `PaperLib.NumericalAnalysis.nonneg_of_forall_norm_proj_sub_le`, `PaperLib.NumericalAnalysis.norm_comp_nonexpansive_sub_le`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_succ_le_of_step`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_succ_le`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_geom_sum`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_same_le_sum`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_sum_of_zero`: automatic tolerance nonnegativity, nonexpansive composition Lipschitz bound, one-step norm recurrence, and general geometric-sum error bounds on seminormed additive commutative groups.
- `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_mul_of_eq_one`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_mul_of_eq_one_of_zero`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_mul_of_nonexpansive`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_of_lt_one`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_of_lt_one_of_zero`, `PaperLib.NumericalAnalysis.div_one_sub_pow_mul_le`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_inv_one_sub`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_inv_one_sub_of_zero`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_of_one_lt`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_le_of_one_lt_of_zero`: closed-form linear, contractive, uniform-in-time, and exponential truncation bounds.
- `PaperLib.NumericalAnalysis.lipschitzConst_nonneg_of_nontrivial`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_contractive_euler_le`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_contractive_euler_le_of_zero`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_contractive_euler_le_div`: automatic Lipschitz-constant nonnegativity and uniform-in-time truncation error bounds for `(1 - γ * Δt)`-contractive explicit Euler maps on nontrivial normed spaces.
- `PaperLib.NumericalAnalysis.norm_explicitEulerLinear_sq`, `PaperLib.NumericalAnalysis.norm_explicitEulerLinear_neg_smul_id_add_sq`, `PaperLib.NumericalAnalysis.norm_explicitEulerLinear_sub_le_of_dissipative`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_dissipative_euler_le`: exact Hilbert-space squared-norm identities, coercive dissipativity contraction criterion for `L = -γ I + B`, and resulting uniform projected truncation error bound.
- `PaperLib.NumericalAnalysis.projectedTruncationError_add_const_id`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_add_const_id`, `PaperLib.NumericalAnalysis.projectedTruncationError_add_const_mul`, `PaperLib.NumericalAnalysis.norm_projectedTruncationError_add_const_mul`, `PaperLib.NumericalAnalysis.exists_subsingleton_contractive_euler_counterexample`: exact equality attainment on `ℝ` in the neutral and contractive regimes, and a concrete subsingleton counterexample demonstrating necessity of `[Nontrivial E]`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Kieri, Lubich & Walach 2016](https://doi.org/10.1137/15m1026791), *Discretized Dynamical Low-Rank Approximation in the Presence of Small Singular Values*


### Projective Forward Euler and Variable-Step Projective Integration

`PaperLib.NumericalAnalysis.TimeIntegration.ProjectiveForwardEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ProjectiveForwardEuler.lean) · 41 public theorems · 8 definitions · 539 lines

Flags: 1 formalization caveat

Projective Forward Euler (`PFE`) inner-stage sequences, slope-extrapolation and divided-difference step operators, the `(K + 1)`-stage explicit Runge–Kutta Butcher tableau `pfeTableau`, closed-form linear stability polynomials `pfeStabilityPoly`, and variable-step projective integration (`piInnerPoly`, `piStabilityPoly`, `variableFESteps`) acting on linear differential equations over complex modules (Gear–Kevrekidis 2003, Lafitte–Melis–Samaey 2016).

**Main declarations**

- **Projective Forward Euler stages and step operators (`NumericalAnalysis`)**: `NumericalAnalysis.pfeInnerStage`, `NumericalAnalysis.pfeInnerStage_zero`, `NumericalAnalysis.pfeInnerStage_succ`, `NumericalAnalysis.pfeInnerStage_eq_iterate`, `NumericalAnalysis.pfeInnerStage_zero_step`, `NumericalAnalysis.pfeInnerStage_eq_add_sum`, `NumericalAnalysis.pfeStep`, `NumericalAnalysis.pfeStep_def`, `NumericalAnalysis.pfeStep_apply`, `NumericalAnalysis.pfeStep_eq_succ_extrapolation`, `NumericalAnalysis.pfeStep_one_eq_two_step_fe`, `NumericalAnalysis.pfeDivDiffStep`, `NumericalAnalysis.pfeDivDiffStep_def`, `NumericalAnalysis.pfeDivDiffStep_apply`, `NumericalAnalysis.pfeDivDiffStep_eq_pfeStep`, `NumericalAnalysis.pfeDivDiffStep_one_eq_two_step_fe`.
- **Variable-step Projective Integration and linear stability polynomials (`NumericalAnalysis`)**: `NumericalAnalysis.pfeStabilityPoly`, `NumericalAnalysis.pfeStabilityPoly_def`, `NumericalAnalysis.pfeStabilityPoly_eval`, `NumericalAnalysis.piInnerPoly`, `NumericalAnalysis.piInnerPoly_def`, `NumericalAnalysis.piInnerPoly_eval`, `NumericalAnalysis.piInnerPoly_eval_eq_zero_iff`, `NumericalAnalysis.piStabilityPoly`, `NumericalAnalysis.piStabilityPoly_def`, `NumericalAnalysis.piStabilityPoly_eval`, `NumericalAnalysis.piStabilityPoly_const_eq_pfeStabilityPoly`, `NumericalAnalysis.variableFESteps`, `NumericalAnalysis.variableFESteps_zero`, `NumericalAnalysis.variableFESteps_succ`, `NumericalAnalysis.variableFESteps_const_eq_pfeInnerStage`, `NumericalAnalysis.variableFESteps_linear_eq_aeval_piInnerPoly`, `NumericalAnalysis.aeval_piStabilityPoly_apply`, `NumericalAnalysis.pfeStep_linear_eq_aeval`.
- **Runge–Kutta Butcher tableau realization (`ButcherTableau`)**: `ButcherTableau.pfeTableau`, `ButcherTableau.pfeTableau_def`, `ButcherTableau.pfeTableau_matrix_apply`, `ButcherTableau.pfeTableau_weights_apply`, `ButcherTableau.pfeTableau_nodes_apply`, `ButcherTableau.pfeTableau_zero`, `ButcherTableau.pfeTableau_isExplicit`, `ButcherTableau.pfeTableau_isNodeConsistent`, `ButcherTableau.pfeTableau_isOrderOne`, `ButcherTableau.pfeTableau_explicitStages_eq_pfeInnerStage`, `ButcherTableau.pfeTableau_explicitStep_eq_pfeStep`, `ButcherTableau.pfeTableau_explicitStep_div_eq_pfeDivDiffStep`, `ButcherTableau.det_pfeTableau_stabilityPencil`, `ButcherTableau.pfeTableau_stabilityFunction_eq`, `ButcherTableau.pfeTableau_explicitStabilityPoly_eq`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Gear & Kevrekidis 2003](https://doi.org/10.1137/s1064827501388157), *Projective Methods for Stiff Differential Equations: Problems with Gaps in Their Eigenvalue Spectrum*; [Lafitte, Melis & Samaey 2017](https://doi.org/10.1016/j.jcp.2017.03.027), *A high-order relaxation method with projective integration for solving nonlinear systems of hyperbolic conservation laws*


### Projector Splitting Integrator and Curvature-Independent Error Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.ProjectorSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ProjectorSplitting.lean) · 10 public theorems · 1 definitions · 1,000 lines

Under standard Lean axioms, this module develops the Lubich–Oseledets (2014) projector splitting integrator (PSI) for matrix differential equations $\dot W = F(W)$ on `Matrix (Fin m) (Fin n) ℝ` equipped with the Frobenius norm (`Matrix.Norms.Frobenius`), together with the curvature-independent local and global error bounds of Kieri–Lubich–Walach (2016, Theorem 2.1).

**Main declarations**

- `NumericalAnalysis.IsProjectorSplittingStep`, `NumericalAnalysis.isProjectorSplittingStep_iff`: predicate characterizing one step of size `h ≥ 0` from `Y₀ = U₀ * S₀ * V₀ᵀ` to `Y₁ = U₁ * (L (t₀ + h))ᵀ` via the `K`, `S`, and `L` substeps.
- `NumericalAnalysis.isProjectorSplittingStep_eq_add_integral`: exact integral representation of `Y₁ - U₀ * S₀ * V₀ᵀ` by telescoping the `K`, `S`, and `L` factor flows.
- `NumericalAnalysis.isProjectorSplittingStep_eq_add_smul_of_const`, `NumericalAnalysis.isProjectorSplittingStep_eq_flowOfLipschitz_of_const`: exactness of PSI on constant tangent matrix fields `F ≡ A`.
- `NumericalAnalysis.norm_one_sub_mul_transpose_mul_one_sub_le_of_rank_residual`: residual density lemma showing that a rank-`r` normal-residual bound `‖F Y - Y.lowRankTangentProj (F Y)‖ ≤ ε` extends to every `U * S * Vᵀ` with orthonormal `U, V` without requiring invertibility of `S`.
- `NumericalAnalysis.norm_sub_flowOfLipschitz_isProjectorSplittingStep_le`: curvature-independent local error bound `‖Y₁ - Φ_h(Y₀)‖ ≤ h * ε + 6 * Λ * B * h ^ 2`.
- `NumericalAnalysis.norm_isProjectorSplittingStep_traj_sub_flowOfLipschitz_le_horizon`: horizon-uniform global error bound over `[0, T]` via `NumericalAnalysis.norm_sub_flowOfLipschitz_le_horizon`.
- `NumericalAnalysis.exists_isProjectorSplittingStep`: unconditional existence of a PSI step for any globally Lipschitz vector field `F` via `Matrix.canonicalThinSVD`.
- `NumericalAnalysis.exists_isProjectorSplittingStep_exact_const_witness`, `NumericalAnalysis.exists_isProjectorSplittingStep_residual_witness`: nontrivial `2 × 2` rank-`1` exactness and sharpness witnesses attaining the residual term `h * ε`.

**Sources**: [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Lubich & Oseledets 2013](https://doi.org/10.1007/s10543-013-0454-0), *A projector-splitting integrator for dynamical low-rank approximation*; [Kieri, Lubich & Walach 2016](https://doi.org/10.1137/15m1026791), *Discretized Dynamical Low-Rank Approximation in the Presence of Small Singular Values*


### Affine-Quadratic Invariants, Implicit Midpoint, and Symplectic DISRK Composition

`PaperLib.NumericalAnalysis.TimeIntegration.QuadraticInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/QuadraticInvariant.lean) · 75 public theorems · 12 definitions · 1,040 lines

Exact affine-quadratic increment identities for arbitrary and symplectic Runge–Kutta methods, characterization and conservation/equivariance/time-symmetry of the implicit midpoint step, diagonally implicit symplectic Runge–Kutta (DISRK) composition tableaus, Yoshida's fourth-order symmetric composition weights, and non-vacuity and sharpness witnesses.

**Main declarations**

- `ButcherTableau.affineQuadratic_stageOut_sub`, `ButcherTableau.IsSymplecticTableau.bilin_add_linear_stageOut`, `ButcherTableau.IsSymplecticTableau.affineQuadratic_stageOut`, `ButcherTableau.IsSymplecticTableau.affineQuadratic_rkStep`, `ButcherTableau.IsSymplecticTableau.matrixQuadratic_stageOut`, `NumericalAnalysis.hasFDerivAt_affineQuadratic`, `NumericalAnalysis.fderiv_affineQuadratic_apply`, `NumericalAnalysis.fderiv_affineQuadratic_eq_zero_iff`, `ButcherTableau.IsSymplecticTableau.affineQuadratic_stageOut_of_fderiv`.
- `NumericalAnalysis.IsMidpointStep`, `NumericalAnalysis.isMidpointStep_zero`, `NumericalAnalysis.isMidpointStep_iff_div`, `NumericalAnalysis.isMidpointStep_swap_iff`, `NumericalAnalysis.isMidpointStep_iff_implicitMidpointTableau`, `NumericalAnalysis.IsMidpointStep.eq_rkStep`, `ButcherTableau.IsStageSolution.map_affine`, `ButcherTableau.stageOut_map_affine`, `NumericalAnalysis.IsMidpointStep.map_affine`, `NumericalAnalysis.IsMidpointStep.affineQuadratic`, `NumericalAnalysis.IsMidpointStep.matrixQuadratic`.
- `ButcherTableau.disrkComposition`, `ButcherTableau.disrkComposition_isDiagonallyImplicit`, `ButcherTableau.disrkComposition_isNodeConsistent`, `ButcherTableau.disrkComposition_isSymplecticTableau`, `ButcherTableau.disrkComposition_isOrderOne`, `NumericalAnalysis.IsMidpointComposition`, `NumericalAnalysis.isMidpointComposition_zero`, `NumericalAnalysis.isMidpointComposition_one`, `NumericalAnalysis.isMidpointComposition_iff_disrkComposition`, `NumericalAnalysis.IsMidpointComposition.affineQuadratic`, `NumericalAnalysis.IsMidpointComposition.matrixQuadratic`, `NumericalAnalysis.isMidpointComposition_swap_iff`.
- `NumericalAnalysis.yoshidaFourthWeights`, `NumericalAnalysis.yoshidaFourthWeights_two_eq_zero`, `NumericalAnalysis.sum_yoshidaFourthWeights`, `NumericalAnalysis.sum_yoshidaFourthWeights_cube`, `NumericalAnalysis.disrkComposition_yoshidaFourthWeights_isSymplecticTableau`, `NumericalAnalysis.harmonicOscillator2D_midpoint_energy`, `NumericalAnalysis.harmonicOscillator2D_yoshida_energy`, `NumericalAnalysis.bilinearConstraint3D_midpoint_invariant`, `NumericalAnalysis.bilinearConstraint3D_yoshida_invariant`, `NumericalAnalysis.forwardEuler_harmonicOscillator2D_energy_ne`, `NumericalAnalysis.backwardEuler_harmonicOscillator2D_energy_ne`, `NumericalAnalysis.exists_quadraticInvariant_witnesses`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Sanz-Serna & Calvo 1994](https://doi.org/10.1007/978-1-4899-3093-4), *Numerical Hamiltonian Problems*; [Cooper 1987](https://doi.org/10.1093/imanum/7.1.1), *Stability of Runge-Kutta Methods for Trajectory Problems*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*


### Runge–Kutta Convolution Quadrature Convergence and Fractional Specializations

`PaperLib.NumericalAnalysis.TimeIntegration.RKCQConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKCQConvergence.lean) · 25 public theorems · 4 definitions · 1,311 lines

Defines discrete and continuous Runge–Kutta convolution quadrature (RKCQ) operational convolutions and proves the Banjai–Lubich–Melenk (2011) Theorem 5 convergence theorem together with fractional-calculus corollaries and base-case convergence theorems under standard Lean axioms:

- `NumericalAnalysis.rkcqDiscreteConv`: discrete RKCQ stage convolution `(𝒦_h f)_k^i`.
- `NumericalAnalysis.rkcqStepEndpoint`: Banjai–Lubich–Melenk step-endpoint RKCQ approximation at `t_{k+1} = (k + 1) h`, collapsing to `rkcqDiscreteConv ... k i` under stiff accuracy (`rkcqStepEndpoint_eq_rkcqDiscreteConv_of_stifflyAccurate`).
- `NumericalAnalysis.continuousOpConv`: operational continuous convolution `K(∂_t) f(t)` via Bromwich half-plane inversion of `K(s) / s^m` and `m`-fold differentiation, with identifications `continuousOpConv_riemannLiouvilleIntegral` and `continuousOpConv_riemannLiouvilleDerivOrder`.
- `NumericalAnalysis.banjaiLubichMelenk_rkcq_convergence`: unconditional theorem formalizing Banjai, Lubich, and Melenk (2011), *Numer. Math.* 119, Theorem 5 at step endpoints `t_{k+1} = (k + 1) h`.
- `NumericalAnalysis.rkcq_riemannLiouvilleIntegral_convergence` and `NumericalAnalysis.rkcq_riemannLiouvilleDeriv_convergence`: specializations to left Riemann–Liouville fractional integrals `J_-^α` and derivatives `D_-^α`.
- `ButcherTableau.lobattoIIIC2Tableau` and `NumericalAnalysis.rkcq_inv_convergence_lobattoIIIC2`: direct `O(h^2)` convergence for `K(s) = s⁻¹` with 2-stage Lobatto IIIC without requiring initial derivative vanishing.
- `NumericalAnalysis.bromwichHalfPlaneReal_cpow_neg`: Bromwich half-plane inversion of `s ↦ s ^ (-β : ℂ)` (`β ≥ 2`).

**Public declarations** (extracted from source; the module docstring lists none)

`lobattoIIIC2Tableau`, `lobattoIIIC2Tableau_nodes_mem_Icc`, `lobattoIIIC2Tableau_isUnit_det`, `lobattoIIIC2Tableau_matrix_inv`, `lobattoIIIC2Tableau_stabilityAtInfinity`, `lobattoIIIC2Tableau_stabilityFunction`, `lobattoIIIC2Tableau_isAStable`, `lobattoIIIC2Tableau_norm_stabilityFunction_imag_lt`, `lobattoIIIC2Tableau_hasStageOrder_one`, `lobattoIIIC2Tableau_isOrder_two`, `rkcqDiscreteConv`, `rkcqStepEndpoint`, `rkcqStepEndpoint_eq_rkcqDiscreteConv_of_stifflyAccurate`, `continuousOpConv`, `bromwichHalfPlaneReal_cpow_neg`, `continuousOpConv_riemannLiouvilleIntegral`, `continuousOpConv_riemannLiouvilleDerivOrder`, `banjaiLubichMelenk_rkcq_convergence`, `rkcq_riemannLiouvilleIntegral_convergence`, `rkcq_riemannLiouvilleDeriv_convergence`, `rkcqWeightReal_inv_eq`, `rkcq_inv_convergence_lobattoIIIC2`

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Banjai, Lubich & Melenk 2011](https://doi.org/10.1007/s00211-011-0378-z), *Runge–Kutta convolution quadrature for operators arising in wave propagation*; [Lubich & Ostermann 1993](https://doi.org/10.1090/s0025-5718-1993-1153166-7), *Runge-Kutta methods for parabolic equations and convolution quadrature*


### Holomorphic Functional Calculus Bounds for Convolution Quadrature Kernels

`PaperLib.NumericalAnalysis.TimeIntegration.RKCQKernelBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKCQKernelBounds.lean) · 9 public theorems · 0 definitions · 777 lines

This module establishes algebraic identities, uniform contour bounds, and right-half-plane Cauchy derivative estimates for the holomorphic functional calculus applied to scaled operators and matrices, tailored to Runge--Kutta convolution quadrature error analysis.

**Main results**

- `PaperLib.NumericalAnalysis.holomorphicCalculusOn_mulVec_of_eigenvector`: action of `K(M)` on an eigenvector `M *ᵥ v = lam₀ • v` yields `K lam₀ • v`.
- `PaperLib.NumericalAnalysis.holomorphicCalculusOn_mul_eq_mul_of_intertwine` and `PaperLib.NumericalAnalysis.holomorphicCalculusOn_mul_right_eq_of_commute`: intertwining and projection-commutation identities `K(B) * Q = Q * K(M)` and `K(M) * Q = K(B) * Q`.
- `PaperLib.NumericalAnalysis.holomorphicCalculusOn_smul_eq_comp`: scaling identity equating `K(h⁻¹ • M)` on `{w | σ₀ < w.re}` with `(z ↦ K (h⁻¹ * z))(M)` on `{w | σ₀ * h < w.re}`.
- `PaperLib.NumericalAnalysis.exists_norm_holomorphicCalculusOn_smul_le_of_compact_family`: uniform rectangle-contour norm bound `‖K(h⁻¹ • M x)‖ ≤ C * h ^ (-μ)` for compact families of Banach-algebra elements with uniformly bounded spectra in the open right half-plane.
- `PaperLib.NumericalAnalysis.exists_norm_deriv_le_of_halfPlane_bound` and `PaperLib.NumericalAnalysis.exists_norm_sub_le_of_halfPlane_bound`: Cauchy derivative and local Lipschitz bounds on shifted right half-planes for polynomially bounded holomorphic kernels.
- All results are proved under standard Lean axioms.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; Rudin 1991, *Functional Analysis*; [Banjai, Lubich & Melenk 2011](https://doi.org/10.1007/s00211-011-0378-z), *Runge–Kutta convolution quadrature for operators arising in wave propagation*; [Lubich & Ostermann 1993](https://doi.org/10.1090/s0025-5718-1993-1153166-7), *Runge-Kutta methods for parabolic equations and convolution quadrature*


### Peano-Kernel Bromwich Error Reduction for Runge–Kutta Convolution Quadrature

`PaperLib.NumericalAnalysis.TimeIntegration.RKCQPeanoKernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKCQPeanoKernel.lean) · 6 public theorems · 2 definitions · 1,101 lines

This module establishes the Peano-kernel reduction of the Runge–Kutta convolution quadrature (RKCQ) step-endpoint convergence error to a one-dimensional vertical Bromwich contour integral of the scalar transfer-symbol error `PaperLib.NumericalAnalysis.rkcqTransferError`.

**Public declarations** (extracted from source; the module docstring lists none)

`iteratedDerivWithin_eq_taylor_integral_of_vanish`, `iteratedDeriv_volterraConv_eq`, `bromwichHalfPlaneReal_conv_pow_eq`, `rkcqTransferError`, `rkcqStepEndpoint_peano_eq_bromwich`, `abs_opConv_sub_stepEndpoint_le_integral_transferError`

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Banjai, Lubich & Melenk 2011](https://doi.org/10.1007/s00211-011-0378-z), *Runge–Kutta convolution quadrature for operators arising in wave propagation*; [Lubich & Ostermann 1993](https://doi.org/10.1090/s0025-5718-1993-1153166-7), *Runge-Kutta methods for parabolic equations and convolution quadrature*


### Sharpness Counterexamples for RKCQ Convergence Hypotheses

`PaperLib.NumericalAnalysis.TimeIntegration.RKCQSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKCQSharpness.lean) · 2 public theorems · 1 definitions · 865 lines

Proves unmarked standard-Lean-axioms sharpness counterexamples showing that key hypotheses of `NumericalAnalysis.banjaiLubichMelenk_rkcq_convergence` cannot be omitted:

- `NumericalAnalysis.not_rkcq_convergence_without_initial_vanishing`: dropping vanishing initial derivatives `f^{(j)}(0) = 0` fails even for Backward Euler (`p = 1, q = 1, R(∞) = 0`), `K(s) = s`, and constant `f ≡ 1`.
- `NumericalAnalysis.not_rkcq_convergence_without_strict_infinity_stability`: dropping strict stability at infinity `|R(∞)| < 1` fails even for an `A`-stable, order-`1`, stage-order-`1` tableau with `|R(iy)| < 1` on `y ≠ 0` and `R(∞) = 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`not_rkcq_convergence_without_initial_vanishing`, `not_rkcq_convergence_without_strict_infinity_stability`

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Banjai, Lubich & Melenk 2011](https://doi.org/10.1007/s00211-011-0378-z), *Runge–Kutta convolution quadrature for operators arising in wave propagation*


### Runge–Kutta Convolution Quadrature Stability, Spectral Inclusion, and Rank-One Splitting

`PaperLib.NumericalAnalysis.TimeIntegration.RKCQStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKCQStability.lean) · 21 public theorems · 7 definitions · 1,487 lines

Flags: 3 formalization caveats

Develops stability-function asymptotics, exponential-circle spectral inclusion, exact rank-one spectral splitting of `ButcherTableau.rkcqSymbol`, and classical/stage-order defect bounds for Runge–Kutta convolution quadrature under standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`isNodeConsistent_of_hasStageOrder`, `treeWeight_tallBushy`, `exists_norm_stabilityFunction_sub_cexp_le`, `hasStrictDerivAt_stabilityFunction_zero`, `tendsto_stabilityFunction_cobounded`, `norm_stabilityFunction_lt_one_of_re_neg`, `exists_norm_stabilityFunction_lt_exp_of_re_le`, `exists_step_spectrum_rkcqSymbol_expCircle`, `exists_pos_re_bound_spectrum_rkcqSymbol_away_one`, `rkcqRightEigvec`, `rkcqRightEigvec_zero`, `rkcqLeftEigvec`, `rkcqLeftEigvec_zero`, `rkcqRankOneProj`, `rkcqRankOneProj_apply`, `rkcqSymbol_mulVec_rkcqRightEigvec`, `rkcqLeftEigvec_vecMul_rkcqSymbol`, `dotProduct_invWeights_rkcqRightEigvec`, `rkcqRankOneProj_idem`, `commute_rkcqSymbol_rkcqRankOneProj`, `exists_rkcqLocalBranch`

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Banjai, Lubich & Melenk 2011](https://doi.org/10.1007/s00211-011-0378-z), *Runge–Kutta convolution quadrature for operators arising in wave propagation*; [Lubich & Ostermann 1993](https://doi.org/10.1090/s0025-5718-1993-1153166-7), *Runge-Kutta methods for parabolic equations and convolution quadrature*


### Runge--Kutta Convolution Quadrature Transfer-Error Vertical Integral Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.RKCQTransferBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKCQTransferBounds.lean) · 3 public theorems · 10 definitions · 1,129 lines

This module combines the spectral inclusion and rank-one splitting of `RKCQStability`, the holomorphic functional calculus bounds of `RKCQKernelBounds`, and the transfer-error operator of `RKCQPeanoKernel` to prove uniform exponential-circle bounds on the RKCQ kernel symbol and the uniform vertical-line integral bound on the scalar RKCQ transfer error.

**Main results**

- `PaperLib.NumericalAnalysis.exists_norm_holomorphicCalculusOn_smul_le_of_norm_and_spectrum`: uniform norm bound `‖K(h⁻¹ • M)‖ ≤ C * h ^ (-μ)` over all complex `s × s` matrices `M` with uniformly bounded operator norm and spectrum confined to a right-half-plane box.
- `PaperLib.NumericalAnalysis.exists_norm_rkcqKernelSymbol_expCircle_le`: uniform exponential-circle norm bound `‖K(γ(ζ)/h)‖ ≤ C * (1 + h ^ (-μ))` on `‖ζ‖ = exp(-σ₁ h)`.
- `PaperLib.NumericalAnalysis.exists_integral_rkcqTransferError_le`: integrability and uniform convergence bound on `∫ y, ‖rkcqTransferError ... (σ₁ + i y)‖ / ‖σ₁ + i y‖ ^ (r + 1)`.
- All results are proved under standard Lean axioms.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Banjai, Lubich & Melenk 2011](https://doi.org/10.1007/s00211-011-0378-z), *Runge–Kutta convolution quadrature for operators arising in wave propagation*; [Banjai, Messner & Schanz 2012](https://doi.org/10.1016/j.cma.2012.07.007), *Runge–Kutta convolution quadrature for the Boundary Element Method*


### Runge–Kutta Convolution Quadrature Generating Symbols and Weights

`PaperLib.NumericalAnalysis.TimeIntegration.RKCQWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKCQWeights.lean) · 34 public theorems · 5 definitions · 1,449 lines

Flags: 2 formalization caveats

Develops the spectral and Cauchy-integral foundations for Runge–Kutta convolution quadrature (RKCQ) weights associated with a Butcher tableau `T` and a holomorphic Laplace transfer symbol `K : ℂ → ℂ`:

- The RKCQ generating matrix pencil `A + (z / (1 - z)) 𝟙 bᵀ`, generating symbol `γ(z)`, and spectral lower bound `c₀ ≤ Re μ` for `μ ∈ σ(γ(z))` on `closedBall 0 r` (`r < 1`) under A-stability, `IsUnit A.det`, and `‖R(∞)‖ < 1`, together with step-size spectral inclusion on arbitrary right half-planes `Re s > σ₀`.
- Matrix-valued kernel symbol `K(γ(z) / h)` via the holomorphic functional calculus, contour weights `W_n = (2πi)⁻¹ ∮ z^{-n-1} K(γ(z)/h) dz`, Taylor-derivative formula, radius independence, entry reality under Schwarz conjugate symmetry, and Cauchy-product multiplicativity.

**Public declarations** (extracted from source; the module docstring lists none)

`rkcqPencil`, `rkcqSymbol`, `det_rkcqPencil_eq`, `rkcqPencil_det_ne_zero`, `rkcqPencil_mul_rkcqSymbol`, `rkcqSymbol_mul_rkcqPencil`, `differentiableOn_rkcqSymbol`, `det_sub_smul_rkcqSymbol_mul_eq`, `re_pos_of_mem_spectrum_rkcqSymbol`, `exists_pos_re_bound_spectrum_rkcqSymbol`, `exists_step_spectrum_rkcqSymbol_subset`, `spectrum_rkcqSymbol_subset_of_nonpos`, `rkcqSymbol_eq_shermanMorrison`, `rkcqKernelSymbol`, `rkcqKernelSymbol_eq_of_subset`, `rkcqKernelSymbol_one`, `rkcqKernelSymbol_id`, `rkcqKernelSymbol_mul`, `differentiableOn_rkcqKernelSymbol`, `rkcqWeight`, `rkcqWeight_eq_iteratedDeriv`, `rkcqWeight_eq_of_radius`, `rkcqWeightReal`, `im_rkcqWeight_eq_zero`, `ofReal_rkcqWeightReal_eq`, `rkcqWeight_one`, `rkcqWeightReal_one`, `rkcqWeight_id`, `rkcqWeightReal_id`, `rkcqWeight_mul`, `rkcqWeightReal_mul`

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Lubich 1988](https://doi.org/10.1007/bf01398686), *Convolution quadrature and discretized operational calculus. I*; [Lubich & Ostermann 1993](https://doi.org/10.1090/s0025-5718-1993-1153166-7), *Runge-Kutta methods for parabolic equations and convolution quadrature*; [Banjai, Lubich & Melenk 2011](https://doi.org/10.1007/s00211-011-0378-z), *Runge–Kutta convolution quadrature for operators arising in wave propagation*


### Runge–Kutta–Munthe–Kaas (RKMK) Integrators on Lie Groups and Algebras

`PaperLib.NumericalAnalysis.TimeIntegration.RKMK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKMK.lean) · 25 public theorems · 7 definitions · 1,007 lines

Explicit Runge–Kutta–Munthe–Kaas (RKMK) methods for differential equations `Y'(t) = A(t) * Y(t)` in a normed real algebra `R` (or its closed unit subgroups `K ≤ Rˣ`):

- Recursive explicit RKMK stage generators `ButcherTableau.rkmkStagesF`, `ButcherTableau.rkmkTheta`, accumulated increment `ButcherTableau.rkmkExplicitInc`, step `ButcherTableau.rkmkExplicitStep`, and rollout `ButcherTableau.rkmkExplicitRollout`.
- Unconditional invariance in every (not necessarily closed) real Lie subalgebra `g ≤ R` and closed Lie-subgroup permanence `ButcherTableau.rkmkExplicitRollout_mem_of_mem_lieSubalgebra`.
- Exact reduction `ButcherTableau.rkmkExplicitInc_eq_explicitStepNonauto` to non-autonomous explicit Runge–Kutta starting from `Ω₀ = 0`.
- Canonical tableaus `NumericalAnalysis.explicitMidpointTableau` and `NumericalAnalysis.classicalRK4Tableau`, exact equality between midpoint RK2-MK (`j = 1`) and `magnus2Gen`, and explicit 4-stage `RKMK4` formulas.
- Rigorous order-2 local error $O(h^3)$ and global convergence $O(h^2)$ for arbitrary explicit order-2 Butcher tableaus with `1 ≤ j` and `c_i ∈ [0, 1]`.

**Main declarations**

- `ButcherTableau.rkmkStagesF`, `ButcherTableau.rkmkTheta`, `ButcherTableau.rkmkExplicitInc`, `ButcherTableau.rkmkExplicitStep`, `ButcherTableau.rkmkExplicitRollout`: explicit RKMK recursion.
- `ButcherTableau.rkmkStagesF_mem`, `ButcherTableau.rkmkExplicitInc_mem`, `ButcherTableau.rkmkExplicitRollout_mem_of_mem_lieSubalgebra`: Lie-subalgebra and closed-subgroup permanence.
- `ButcherTableau.rkmkExplicitInc_eq_explicitStepNonauto`: reduction to `ButcherTableau.explicitStepNonauto`.
- `NumericalAnalysis.explicitMidpointTableau`, `NumericalAnalysis.classicalRK4Tableau`, `NumericalAnalysis.rkmkExplicitInc_explicitMidpoint_one`, `NumericalAnalysis.rkmkExplicitInc_classicalRK4_three`: midpoint = Magnus2 and RKMK4 realizations.
- `ButcherTableau.norm_rkmkExplicitStep_local_le`, `ButcherTableau.norm_rkmkExplicitRollout_sub_dysonSeries_le`: $O(h^3)$ local error and $O(h^2)$ global convergence against `LieGroup.dysonSeries`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Munthe-Kaas 1999](https://doi.org/10.1016/s0168-9274(98)00030-0), *High order Runge-Kutta methods on manifolds*; [Iserles, Munthe-Kaas, Nørsett & Zanna 2000](https://doi.org/10.1017/s0962492900002154), *Lie-group methods*


### Fourth-Order Butcher Conditions and Explicit RKMK4 Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.RKMKOrderFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RKMKOrderFour.lean) · 12 public theorems · 4 definitions · 1,423 lines

Fourth-order convergence theory for explicit Runge–Kutta–Munthe–Kaas (RKMK) integrators solving `Y'(t) = A(t) * Y(t)` in a Banach real algebra `R`:

- Verification of `ButcherTableau.IsOrderFour` for `NumericalAnalysis.classicalRK4Tableau`.
- $O(h^5)$ Lie-algebra matching `ButcherTableau.norm_rkmkExplicitInc_sub_magnus4Gen_le` against `NumericalAnalysis.magnus4Gen` for arbitrary explicit order-4 tableaus with `3 ≤ j`.
- $O(h^5)$ local truncation error `ButcherTableau.norm_rkmkExplicitStep_orderFour_local_le`, $O(h^4)$ global convergence `ButcherTableau.norm_rkmkExplicitRollout_orderFour_sub_dysonSeries_le`, and direct corollaries for classical RKMK4 (`j = 3`).

**Main declarations**

- `NumericalAnalysis.classicalRK4Tableau_isOrderFour`, `ButcherTableau.rkmkOrderFourStageConst`, `ButcherTableau.rkmkOrderFourIncConst`, `ButcherTableau.norm_rkmkExplicitInc_sub_magnus4Gen_le`, `ButcherTableau.norm_rkmkExplicitStep_orderFour_local_le`, `ButcherTableau.norm_rkmkExplicitRollout_orderFour_sub_dysonSeries_le`, `NumericalAnalysis.norm_rkmkExplicitStep_classicalRK4_local_le`, `NumericalAnalysis.norm_rkmkExplicitRollout_classicalRK4_sub_dysonSeries_le`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Munthe-Kaas 1999](https://doi.org/10.1016/s0168-9274(98)00030-0), *High order Runge-Kutta methods on manifolds*; [Iserles, Munthe-Kaas, Nørsett & Zanna 2000](https://doi.org/10.1017/s0962492900002154), *Lie-group methods*


### Radau IIA Collocation Runge–Kutta Methods

`PaperLib.NumericalAnalysis.TimeIntegration.RadauCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RadauCollocation.lean) · 57 public theorems · 9 definitions · 533 lines

Right-endpoint collocation nodes, stiff accuracy and last-stage readout collapse for autonomous and non-autonomous Runge–Kutta schemes, and the canonical 1-, 2-, and 3-stage Radau IIA implicit Runge–Kutta collocation Butcher tableaus (Hairer and Wanner, *Solving Ordinary Differential Equations II: Stiff and Differential-Algebraic Problems*, 1991, §IV.5, Table 5.5), including Butcher simplifying assumptions $C(s)$ and $B(2s - 1)$, classical order conditions up to order 3, and single-step $O(h^4)$ superconvergence for the 2-stage Radau IIA scheme.

**Main declarations**

- `ButcherTableau.HasRightEndpointNode`, `ButcherTableau.hasRightEndpointNode_def`, `ButcherTableau.hasRightEndpointNode_iff`, `ButcherTableau.collocation_hasRightEndpointNode`, `ButcherTableau.collocation_isStifflyAccurate`, `ButcherTableau.HasRightEndpointNode.isStifflyAccurate_collocation`, `ButcherTableau.IsStifflyAccurate.stageOut_eq_last_stage`, `ButcherTableau.IsStifflyAccurate.stageOutNonauto_eq_last_stage`: right-endpoint node predicate, stiff accuracy of collocation tableaus with right endpoint `1`, and last-stage readout collapse.
- `ButcherTableau.radauIIA1Nodes`, `ButcherTableau.radauIIA1`, `ButcherTableau.radauIIA1_eq_backwardEulerTableau`, `ButcherTableau.radauIIA1_hasRightEndpointNode`, `ButcherTableau.radauIIA1_isStifflyAccurate`, `ButcherTableau.radauIIA1_isOrderOne`, `ButcherTableau.not_radauIIA1_isOrderTwo`: 1-stage Radau IIA collocation method ($s = 1$, order 1).
- `ButcherTableau.radauIIA2Nodes`, `ButcherTableau.radauIIA2`, `ButcherTableau.radauIIA2_isExactOfDegree_two`, `ButcherTableau.radauIIA2_weights`, `ButcherTableau.radauIIA2_matrix`, `ButcherTableau.radauIIA2_hasRightEndpointNode`, `ButcherTableau.radauIIA2_isStifflyAccurate`, `ButcherTableau.radauIIA2_hasStageOrder`, `ButcherTableau.radauIIA2_hasQuadratureOrder`, `ButcherTableau.radauIIA2_isOrderOne`, `ButcherTableau.radauIIA2_isOrderTwo`, `ButcherTableau.radauIIA2_isOrderThree`, `ButcherTableau.norm_radauIIA2_stageOut_sub_exact_le`: 2-stage Radau IIA collocation method ($s = 2$, $C(2)$, $B(3)$, order 3, $O(h^4)$ single-step superconvergence).
- `ButcherTableau.radauIIA3Nodes`, `ButcherTableau.radauIIA3`, `ButcherTableau.strictMono_radauIIA3Nodes`, `ButcherTableau.injective_radauIIA3Nodes`, `ButcherTableau.radauIIA3Nodes_mem_Icc`, `ButcherTableau.radauIIA3_isExactOfDegree_four`, `ButcherTableau.radauIIA3_weights`, `ButcherTableau.radauIIA3_hasRightEndpointNode`, `ButcherTableau.radauIIA3_isStifflyAccurate`, `ButcherTableau.radauIIA3_hasStageOrder`, `ButcherTableau.radauIIA3_hasQuadratureOrder`, `ButcherTableau.radauIIA3_isOrderOne`, `ButcherTableau.radauIIA3_isOrderTwo`, `ButcherTableau.radauIIA3_isOrderThree`: 3-stage Radau IIA collocation method ($s = 3$, $C(3)$, $B(5)$, order 3).

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Hairer & Wanner 1999](https://doi.org/10.1016/s0377-0427(99)00134-x), *Stiff differential equations solved by Radau methods*


### Right Legendre–Gauss–Radau Quadrature on `[0, 1]` and Radau IIA Collocation

`PaperLib.NumericalAnalysis.TimeIntegration.RadauCollocationExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RadauCollocationExt.lean) · 40 public theorems · 3 definitions · 731 lines

Scales the `(M + 1)`-point flipped Legendre–Gauss–Radau quadrature rule from `[-1, 1]` to `[0, 1]` (`Quadrature.radauRightUnitNodes`, `Quadrature.radauRightUnitRule`) and constructs the `(M + 1)`-stage Radau IIA collocation Runge–Kutta Butcher tableau `ButcherTableau.radauCollocation` for every `M : ℕ`:

1. **Unit-interval right Gauss–Radau quadrature**: affine scaling `(flgrNode (M + 1) j + 1) / 2`, equivalence with reflected left-Radau nodes `(1 - lgrNode (M + 1) j.rev) / 2`, strict monotonicity on `(0, 1]` with fixed right endpoint `τ M = 1`, weight identity `flgrWeight (M + 1) j / 2 > 0`, unit weight norm, and degree-`2M` polynomial exactness.
2. **Radau IIA collocation tableau**: identification with `backwardEulerTableau` at `M = 0`, Butcher simplifying assumptions $C(M + 1)$ and $B(2M + 1)$, classical order conditions through order `3`, and unconditional algebraic stability `(radauCollocation M).IsAlgebraicallyStable` for every `M : ℕ` proved via the exact Burrage–Butcher polynomial remainder identity using the Radau degree-`(2M + 1)` remainder polynomial `(X - 1) * P_M^{(1, 0)}(X)^2`.
3. **Concrete witnesses and Lobatto IIIA separation**: explicit `M = 1` (2-stage, 3rd-order) Radau IIA tableau `[5/12, -1/12; 3/4, 1/4]` with `IsAStable` and `IsLStable`, alongside the negative theorem showing that every collocation tableau on `[0, 1]` with `τ 0 = 0` and `weights 0 ≠ 0` (including `gaussLobattoUnitNodes M` for all `M ≥ 1`, even `M = 1`) fails algebraic stability.

**Main declarations**

- `Quadrature.radauRightUnitNodes`, `Quadrature.radauRightUnitNodes_eq_reflected_lgrNode`, `Quadrature.strictMono_radauRightUnitNodes`, `Quadrature.injective_radauRightUnitNodes`, `Quadrature.radauRightUnitNodes_mem_Ioc`, `Quadrature.radauRightUnitNodes_pos`, `Quadrature.radauRightUnitNodes_last`.
- `Quadrature.radauRightUnitRule`, `Quadrature.radauRightUnitRule_weights_eq_flgrWeight_div_two`, `Quadrature.isPositive_radauRightUnitRule`, `Quadrature.isExactOfDegree_radauRightUnitRule`, `Quadrature.weightNorm_radauRightUnitRule`.
- `ButcherTableau.radauCollocation`, `ButcherTableau.radauCollocation_zero_eq_backwardEuler`, `ButcherTableau.radauCollocation_weights_pos`, `ButcherTableau.radauCollocation_hasStageOrder`, `ButcherTableau.radauCollocation_hasQuadratureOrder`, `ButcherTableau.radauCollocation_isAlgebraicallyStable`, `ButcherTableau.radauCollocation_one_eq`, `ButcherTableau.radauCollocation_one_isLStable`, `ButcherTableau.not_isAlgebraicallyStable_collocation_of_node_zero`, `ButcherTableau.not_isAlgebraicallyStable_gaussLobattoCollocation`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Hairer & Wanner 1999](https://doi.org/10.1016/s0377-0427(99)00134-x), *Stiff differential equations solved by Radau methods*


### Radau Runge–Kutta Methods, Stability at Infinity, and Symplectic-Dual Adjoint Tableaus

`PaperLib.NumericalAnalysis.TimeIntegration.RadauRungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RadauRungeKutta.lean) · 77 public theorems · 7 definitions · 826 lines

Flags: 3 formalization caveats

Develops the stability limit at infinity $R_T(\infty)$, the inverse-weight vector $b^- = b^\top A^{-1}$, the symplectic-dual (adjoint) Butcher tableau $\bar{T} = (\bar{A}, b, \bar{c})$, Butcher's simplifying assumption $D(r)$, duality between $C(q)$ and $D(r)$ under the adjoint tableau, and explicit verified 3-stage 5th-order Radau IIA and Radau IA Butcher tableaus together with the companion 3-point Radau IIA unit quadrature rule.

**Main declarations**

- Stability at infinity and inverse weights: `ButcherTableau.stabilityAtInfinity`, `ButcherTableau.stabilityAtInfinity_def`, `ButcherTableau.stabilityAtInfinity_eq_of_mulVec_eq_one`, `ButcherTableau.invWeights`, `ButcherTableau.invWeights_def`, `ButcherTableau.invWeights_apply`, `ButcherTableau.sum_invWeights_eq_one_sub_stabilityAtInfinity`, `ButcherTableau.invWeights_eq_single`, `ButcherTableau.stabilityAtInfinity_eq_zero`.
- Adjoint (symplectic-dual) Butcher tableau and Butcher simplifying assumption $D(r)$: `ButcherTableau.adjointTableau`, `ButcherTableau.adjointTableau_def`, `ButcherTableau.adjointTableau_matrix_apply`, `ButcherTableau.adjointTableau_weights_apply`, `ButcherTableau.adjointTableau_nodes_apply`, `ButcherTableau.adjointTableau_adjointTableau`, `ButcherTableau.det_adjointTableau_matrix`, `ButcherTableau.isUnit_det_adjointTableau_matrix_iff`, `ButcherTableau.adjointTableau_matrix_inv`, `ButcherTableau.adjointTableau_stabilityAtInfinity`, `ButcherTableau.HasAdjointOrder`, `ButcherTableau.hasAdjointOrder_def`, `ButcherTableau.hasAdjointOrder_iff`, `ButcherTableau.HasAdjointOrder.mono`, `ButcherTableau.adjointTableau_hasQuadratureOrder`, `ButcherTableau.HasAdjointOrder.adjointTableau_hasStageOrder`, `ButcherTableau.HasStageOrder.adjointTableau_hasAdjointOrder`.
- 3-stage Radau IIA and Radau IA Butcher tableaus and companion unit quadrature rule: `ButcherTableau.radauIIA3Tableau`, `ButcherTableau.radauIA3Tableau`, `ButcherTableau.radauIIA3UnitRule`, along with weight positivity, determinant (`1 / 60`), stiff accuracy, `R(∞) = 0`, inverse weights `![0, 0, 1]`, sharp $B(5)$, $C(3)/D(2)$ (Radau IIA) and $C(2)/D(3)$ (Radau IA) simplifying-assumption certificates, classical order 3, and degree-4 quadrature exactness.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Butcher 1964](https://doi.org/10.1090/s0025-5718-1964-0159424-9), *Implicit Runge-Kutta Processes*; [Hairer & Wanner 1999](https://doi.org/10.1016/s0377-0427(99)00134-x), *Stiff differential equations solved by Radau methods*


### Analytic Local-Order Theory for Non-Autonomous Runge–Kutta Methods

`PaperLib.NumericalAnalysis.TimeIntegration.Relaxation.AnalyticOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Relaxation/AnalyticOrder.lean) · 29 public theorems · 4 definitions · 704 lines

Linear-invariant preservation, analytic local truncation order `HasLocalOrderAt`, smoothness bootstrapping for non-autonomous ODE solutions, normed-space Taylor and stage-increment asymptotic lemmas via autonomization, and sufficiency of classical order-1 and order-2 Butcher conditions for analytic orders 1 and 2 (`HasOrder 1`, `HasOrder 2`).

**Main declarations**

- `ButcherTableau.stageOutNonauto_preserves_linear`, `ButcherTableau.explicitStepNonauto_preserves_linear`.
- `ButcherTableau.HasLocalOrderAt` (`hasLocalOrderAt_def`, `hasLocalOrderAt_iff`, `mono`, `congr_eventuallyEq`), `ButcherTableau.contDiffAt_solution_of_hasDerivAt`, `ButcherTableau.HasOrder` (`hasOrder_def`, `hasOrder_iff`, `hasLocalOrderAt_of_le`), `ButcherTableau.IsExplicit.tendsto_explicitStagesNonauto`, `ButcherTableau.HasOrder.explicitStepNonauto`.
- `ButcherTableau.isBigO_taylorMap`, `ButcherTableau.isBigO_multilinearDiagSub`, `ButcherTableau.autonomizedField`, `ButcherTableau.contDiffAt_autonomizedField`, `ButcherTableau.autonomizedCurve_hasDerivAt`, `ButcherTableau.stageShift`, `ButcherTableau.stageShift_isBigO_one`, `ButcherTableau.stageShift_bootstrap`, `ButcherTableau.stageOutNonauto_hasLocalOrderAt_of_stageApprox`, `ButcherTableau.odeSolution_iteratedDeriv_one_two`, `ButcherTableau.stageApprox_order_two`.
- `ButcherTableau.IsOrderOne.hasLocalOrderAt_one`, `ButcherTableau.IsOrderTwo.hasLocalOrderAt_two`, `ButcherTableau.IsOrderOne.hasOrder_one`, `ButcherTableau.IsOrderTwo.hasOrder_two`, `ButcherTableau.forwardEulerTableau_hasOrder_one`, `ButcherTableau.heunTableau_hasOrder_two`.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*


### Embedded Runge–Kutta Sets, Multiple Relaxation Operators, and Linear/Affine Invariants

`PaperLib.NumericalAnalysis.TimeIntegration.Relaxation.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Relaxation/Basic.lean) · 49 public theorems · 14 definitions · 451 lines

Embedded Runge–Kutta sets `(A, b^0, ..., b^{ℓ-1}, c)` (`EmbeddedButcherSet`), order-profile and consistency predicates, multiple-relaxation Runge–Kutta (MRRK) search directions, relaxation updates, Euclidean synthesis and Jacobian–direction operators, and exact preservation of linear, autonomous affine, and space–time affine invariants.

**Main declarations**

- `NumericalAnalysis.EmbeddedButcherSet`, `NumericalAnalysis.EmbeddedButcherSet.toButcherTableau` (`toButcherTableau_def`, `toButcherTableau_matrix`, `toButcherTableau_weights`, `toButcherTableau_nodes`).
- `NumericalAnalysis.EmbeddedButcherSet.IsNodeConsistent`, `NumericalAnalysis.EmbeddedButcherSet.IsExplicit`, `NumericalAnalysis.EmbeddedButcherSet.IsWeightConsistent`, `NumericalAnalysis.EmbeddedButcherSet.HasOrderProfile`, `NumericalAnalysis.EmbeddedButcherSet.HasMinOrder`.
- `NumericalAnalysis.EmbeddedButcherSet.mrrkTotalGamma`, `NumericalAnalysis.EmbeddedButcherSet.mrrkTotalTime`, `NumericalAnalysis.EmbeddedButcherSet.mrrkDirection`, `NumericalAnalysis.EmbeddedButcherSet.mrrkStepUpdate`, `NumericalAnalysis.EmbeddedButcherSet.mrrkUpdate`, `NumericalAnalysis.EmbeddedButcherSet.mrrkUpdate_eq_add_smul_effWeights`, `NumericalAnalysis.EmbeddedButcherSet.mrrkStepUpdate_add_neg_single_zero`.
- `NumericalAnalysis.EmbeddedButcherSet.mrrkDirOp`, `NumericalAnalysis.EmbeddedButcherSet.norm_mrrkDirOp_apply_le`, `NumericalAnalysis.EmbeddedButcherSet.norm_mrrkDirOp_le`, `NumericalAnalysis.EmbeddedButcherSet.mrrkGradDirMatrix`, `NumericalAnalysis.EmbeddedButcherSet.mrrkGradDirMatrix_toEuclideanLin`.
- `NumericalAnalysis.EmbeddedButcherSet.mrrkStepUpdate_preserves_affine`, `NumericalAnalysis.EmbeddedButcherSet.mrrkUpdate_preserves_affine`, `NumericalAnalysis.EmbeddedButcherSet.mrrkUpdate_preserves_linear`, `NumericalAnalysis.EmbeddedButcherSet.mrrkUpdate_spaceTime_sub_eq`, `NumericalAnalysis.EmbeddedButcherSet.mrrkUpdate_preserves_spaceTime_iff`, `NumericalAnalysis.EmbeddedButcherSet.mrrkUpdate_preserves_spaceTime_iff_weightConsistent`.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Ketcheson 2019](https://doi.org/10.1137/19m1263662), *Relaxation Runge-Kutta Methods: Conservation and Stability for Inner-Product Norms*; [Ranocha, Sayyari, Dalcin et al. 2020](https://doi.org/10.1137/19m1263480), *Relaxation Runge-Kutta Methods: Fully Discrete Explicit Entropy-Stable Schemes for the Compressible Euler and Navier-Stokes Equations*; [Li & Li 2024](https://doi.org/10.1137/23m1606034), *Multiple Relaxation Exponential Runge–Kutta Methods for the Nonlinear Schrödinger Equation*; [Verner 1978](https://doi.org/10.1137/0715051), *Explicit Runge–Kutta Methods with Estimates of the Local Truncation Error*


### Order-Three and Order-Four Analytic Butcher Order Theory and Classical RK4

`PaperLib.NumericalAnalysis.TimeIntegration.Relaxation.OrderFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Relaxation/OrderFour.lean) · 32 public theorems · 2 definitions · 602 lines

Classical order-4 algebraic Butcher conditions (`ButcherTableau.IsClassicalOrderFour`), higher iterated derivatives of autonomized ODE flows, stage-increment asymptotic expansions up to order 4, sufficiency of classical order-3 and order-4 Butcher conditions for `HasOrder 3` and `HasOrder 4`, and the classical 4-stage explicit RK4 Butcher tableau (`ButcherTableau.rk4Tableau`).

**Main declarations**

- `ButcherTableau.IsClassicalOrderFour` (`isClassicalOrderFour_def`, `isClassicalOrderFour_iff`, `isOrderThree`, `isOrderTwo`, `isOrderOne`).
- `ButcherTableau.IsOrderThree.hasLocalOrderAt_three`, `ButcherTableau.IsClassicalOrderFour.hasLocalOrderAt_four`, `ButcherTableau.IsOrderThree.hasOrder_three`, `ButcherTableau.IsClassicalOrderFour.hasOrder_four`.
- `ButcherTableau.rk4Tableau`, `ButcherTableau.rk4Tableau_def`, `ButcherTableau.rk4Tableau_isNodeConsistent`, `ButcherTableau.rk4Tableau_isExplicit`, `ButcherTableau.rk4Tableau_isClassicalOrderFour`, `ButcherTableau.not_shuOsherRK3Tableau_isClassicalOrderFour`, `ButcherTableau.shuOsherRK3Tableau_hasOrder_three`, `ButcherTableau.rk4Tableau_hasOrder_three`, `ButcherTableau.rk4Tableau_hasOrder_four`.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Butcher 1963](https://doi.org/10.1017/s1446788700027932), *Coefficients for the study of Runge-Kutta integration processes*; [Butcher 1972](https://doi.org/10.1090/s0025-5718-1972-0305608-0), *An Algebraic Theory of Integration Methods*


### Relaxation Runge–Kutta Methods for Nonlinear Convex Invariants

`PaperLib.NumericalAnalysis.TimeIntegration.RelaxationRungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RelaxationRungeKutta.lean) · 111 public theorems · 15 definitions · 1,053 lines

Structure-preserving relaxation time-stepping methods following Ketcheson (2019) and Ranocha, Sayyari, Dalcin, Parsani, and Ketcheson (2020): general Runge–Kutta linear-invariant conservation, steady-state preservation, and stage-weighted entropy production estimates; affine state and time relaxation updates; secular and conservative relaxation equations; multi-step conservative and dissipative (monotone / strongly stable) rollouts; strict convexity of the scalar secular relaxation gap and global uniqueness and existence on `(0, Γ]` and `(0, ∞)` of the positive relaxation parameter; and concrete harmonic-oscillator explicit Heun RRK and non-strictly-convex / initial-slope sharpness witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ButcherTableau.rkEntropyChange`: stage-weighted explicit Runge–Kutta entropy production estimate `h * ∑ i, b i * dJ (Y i) (f (Y i))`.
- `NumericalAnalysis.relaxationStep`, `NumericalAnalysis.relaxationTime`: affine state update `uOld + γ • (uNew - uOld)` and relaxed physical time update `tOld + γ * dt`.
- `NumericalAnalysis.secularRelaxationGap`, `NumericalAnalysis.IsSecularRelaxation`, `NumericalAnalysis.IsConservativeRelaxation`, `NumericalAnalysis.IsStronglyStableStep`: scalar secular relaxation residual, secular and conservative relaxation equations, and strong stability.
- `NumericalAnalysis.relaxationRollout`, `NumericalAnalysis.relaxationTimeSeq`, `NumericalAnalysis.rrkStep`, `NumericalAnalysis.rrkRollout`: general variable-step relaxation rollouts, relaxed time sequences, and explicit relaxation Runge–Kutta (RRK) steps and rollouts.
- `NumericalAnalysis.harmonicField`, `NumericalAnalysis.harmonicNormSq`, `NumericalAnalysis.heunHarmonicRelaxParam`, `NumericalAnalysis.heunDecayRelaxParam`: planar harmonic-oscillator and linear-decay benchmark systems and closed-form Heun relaxation parameters.

**Main results**

- `ButcherTableau.stageOut_preserves_linear`, `ButcherTableau.explicitStages_preserves_linear`, `ButcherTableau.explicitStep_preserves_linear`, `ButcherTableau.explicitRollout_preserves_linear`, `ButcherTableau.explicitStages_const_of_eq_zero`, `ButcherTableau.explicitStep_eq_self_of_eq_zero`, `ButcherTableau.explicitRollout_eq_self_of_eq_zero`, `ButcherTableau.rkEntropyChange_eq_zero`, `ButcherTableau.rkEntropyChange_nonpos`: linear-invariant conservation, steady-state preservation, and stage entropy sign bounds for explicit Runge–Kutta methods.
- `NumericalAnalysis.relaxationTimeSeq_eq_add_sum`, `NumericalAnalysis.monotone_relaxationTimeSeq`, `NumericalAnalysis.strictMono_relaxationTimeSeq`, `NumericalAnalysis.linear_relaxationRollout_eq`, `NumericalAnalysis.relaxationRollout_eq_self_of_fixedPoint`, `NumericalAnalysis.invariant_relaxationRollout_eq_add_sum`, `NumericalAnalysis.invariant_relaxationRollout_eq`, `NumericalAnalysis.antitone_invariant_relaxationRollout`, `NumericalAnalysis.invariant_rrkRollout_eq`, `NumericalAnalysis.antitone_invariant_rrkRollout_of_rkEntropyChange`: exact time accumulation, unconditional linear-invariant and equilibrium preservation, nonlinear conservation, and monotone dissipation for relaxation and explicit RRK rollouts.
- `NumericalAnalysis.hasDerivAt_comp_relaxationStep`, `NumericalAnalysis.strictConvexOn_secularRelaxationGap`, `NumericalAnalysis.isSecularRelaxation_unique_pos`, `NumericalAnalysis.isConservativeRelaxation_unique_pos`, `NumericalAnalysis.existsUnique_Ioc_isSecularRelaxation`, `NumericalAnalysis.existsUnique_Ioc_isConservativeRelaxation`, `NumericalAnalysis.existsUnique_pos_isSecularRelaxation`, `NumericalAnalysis.existsUnique_pos_isConservativeRelaxation`: Fréchet initial-slope formula, strict convexity of the secular gap, and bounded-interval and global-ray existence and uniqueness of positive relaxation parameters.
- `NumericalAnalysis.harmonicNormSq_heunStep`, `NumericalAnalysis.isConservativeRelaxation_heunHarmonicRelaxParam`, `NumericalAnalysis.eq_heunHarmonicRelaxParam_of_isConservativeRelaxation`, `NumericalAnalysis.harmonicNormSq_rrkRollout_heun`, `NumericalAnalysis.isSecularRelaxation_heunDecayRelaxParam`, `NumericalAnalysis.heunDecayRelaxParam_dissipative`, `NumericalAnalysis.exists_convexOn_nonunique_pos_isConservativeRelaxation`, `NumericalAnalysis.not_isSecularRelaxation_forwardEuler_linearDecay_pos`: explicit Heun harmonic-oscillator energy conservation, linear-decay secular dissipation, and sharpness of strict convexity and the strict initial-slope condition.

**Sources**: [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Ketcheson 2019](https://doi.org/10.1137/19m1263662), *Relaxation Runge-Kutta Methods: Conservation and Stability for Inner-Product Norms*; [Ranocha, Sayyari, Dalcin et al. 2020](https://doi.org/10.1137/19m1263480), *Relaxation Runge-Kutta Methods: Fully Discrete Explicit Entropy-Stable Schemes for the Compressible Euler and Navier-Stokes Equations*


### Resolvent–Newton Integral Steps for Evolution Equations

`PaperLib.NumericalAnalysis.TimeIntegration.ResolventNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ResolventNewton.lean) · 7 public theorems · 1 definitions · 156 lines

Flags: 1 formalization caveat

Fixed-point equivalence and differentiability theory for shifted resolvent–Newton integral reformulations of nonlinear evolution initial-value problems `z'(t) = G(z(t))`, `z(0) = z₀` in real Banach spaces.

**Main definitions**

- `PaperLib.NumericalAnalysis.TimeIntegration.newtonIntegralRHS`: the shifted resolvent–Newton integral right-hand side `-U(t) + γ • (z₀ + ∫_0^t U(s) ds)`.

**Main results**

- `PaperLib.NumericalAnalysis.TimeIntegration.newtonIntegralRHS_zero`, `PaperLib.NumericalAnalysis.TimeIntegration.newtonIntegralRHS_add`, `PaperLib.NumericalAnalysis.TimeIntegration.newtonIntegralRHS_smul`: evaluation at `0` and linearity in `(z₀, U)`.
- `PaperLib.NumericalAnalysis.TimeIntegration.hasDerivAt_newtonIntegralRHS`: derivative `-U'(t) + γ • U(t)` under continuity and differentiability of `U`.
- `PaperLib.NumericalAnalysis.TimeIntegration.eq_of_newtonIntegralRHS_fixedPoint`, `PaperLib.NumericalAnalysis.TimeIntegration.hasDerivAt_of_newtonIntegralRHS_fixedPoint`, `PaperLib.NumericalAnalysis.TimeIntegration.newtonIntegralRHS_fixedPoint_of_hasDerivAt`: equivalence between fixed points of the resolvent–Newton integral equation and classical solutions of `z'(t) = G(z(t))`, `z(0) = z₀` under standard Lean axioms.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Richardson Extrapolation and Order-Four Richardson–Strang Splitting

`PaperLib.NumericalAnalysis.TimeIntegration.Richardson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Richardson.lean) · 41 public theorems · 17 definitions · 1,452 lines

Abstract Richardson extrapolation over real vector spaces and normed spaces, asymptotic error-order cancellation for step-halving expansions, Banach-algebra exponential Taylor remainders and time-symmetry cancellation, and fourth-order convergence of Richardson-extrapolated Strang–Marchuk operator splitting on real Banach spaces with concrete active and non-commuting matrix witnesses.

**Main declarations**

- `NumericalAnalysis.richardsonExtrap`, `NumericalAnalysis.richardsonExtrap_def`, `NumericalAnalysis.richardsonExtrap_zero`, `NumericalAnalysis.richardsonExtrap_two`, `NumericalAnalysis.richardsonExtrap_two_eq`, `NumericalAnalysis.richardsonExtrap_four`, `NumericalAnalysis.richardsonExtrap_four_eq`, `NumericalAnalysis.richardsonExtrap_const`, `NumericalAnalysis.richardsonExtrap_add`, `NumericalAnalysis.richardsonExtrap_sub`, `NumericalAnalysis.richardsonExtrap_neg`, `NumericalAnalysis.richardsonExtrap_smul`, `NumericalAnalysis.richardsonExtrap_linear`, `NumericalAnalysis.map_richardsonExtrap`, `NumericalAnalysis.richardsonExtrap_half_pow_smul`, `NumericalAnalysis.norm_richardsonExtrap_sub_le_pair`, `NumericalAnalysis.norm_richardsonExtrap_sub_le`: abstract Richardson extrapolation operator, algebraic API, and asymptotic order-cancellation estimates.
- `NumericalAnalysis.strangCommutator`, `NumericalAnalysis.strangCommutator_def`, `NumericalAnalysis.strangCommutator_apply`, `NumericalAnalysis.strangCommutator_self`, `NumericalAnalysis.strangModifiedGen`, `NumericalAnalysis.strangModifiedGen_def`, `NumericalAnalysis.strangStep_ofBounded_zero`, `NumericalAnalysis.strangStep_ofBounded_eq_exp`, `NumericalAnalysis.norm_strangStep_ofBounded_le`, `NumericalAnalysis.norm_strangStep_ofBounded_sub_modifiedExp_le`, `NumericalAnalysis.norm_strangStep_ofBounded_pow_sub_modifiedExp_le`: third-order Strang commutator generator, modified exponential expansion, and local $O(h^5)$ / global $O(h^4)$ modified-flow error bounds for `StronglyContinuousSemigroup.strangStep`.
- `NumericalAnalysis.strangRichardsonStep`, `NumericalAnalysis.strangRichardsonStep_def`, `NumericalAnalysis.strangRichardsonStep_zero_time`, `NumericalAnalysis.strangRichardsonStep_zero_steps`, `NumericalAnalysis.strangRichardsonStep_of_commute`, `NumericalAnalysis.norm_strangRichardsonStep_sub_exp_le`: Richardson-extrapolated Strang splitting propagator, exactness for commuting generators, and global fourth-order convergence $O((T/K)^4)$ on real Banach spaces.
- `NumericalAnalysis.richardsonExtrap_two_quad_quartic`, `NumericalAnalysis.exists_richardsonExtrap_two_cancellation_witness`, `NumericalAnalysis.exists_strangRichardson_noncomm_twoByTwo_witness`, `NumericalAnalysis.exists_strangStep_vs_richardson_upperTriangular_witness`: active asymptotic cancellation witness and non-commuting $2 \times 2$ matrix separation witnesses.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Richardson 1911](https://doi.org/10.1098/rsta.1911.0009), *IX. The approximate arithmetical solution by finite differences of physical problems involving differential equations, with an application to the stresses in a masonry dam*; [Strang 1968](https://doi.org/10.1137/0705041), *On the Construction and Comparison of Difference Schemes*


### Linearly Implicit Rosenbrock–Wanner Methods for Differential–Algebraic Equations

`PaperLib.NumericalAnalysis.TimeIntegration.RosenbrockWanner` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RosenbrockWanner.lean) · 65 public theorems · 15 definitions · 949 lines

Banach-space and finite-dimensional matrix theory for embedded $s$-stage linearly implicit Rosenbrock–Wanner time integrators applied to differential–algebraic equations (DAEs) $M y'(t) = F(y(t), t)$:

1. **Embedded $s$-stage Rosenbrock–Wanner tableaux (`RosenbrockWannerTableau`)**: strict lower-triangular evaluation coefficients $\alpha$, constant-diagonal lower-triangular linearization coefficients $\gamma$, primary and embedded quadrature updates, and linear-map equivariance over arbitrary real modules.
2. **Banach-space stage equations and linear invariant preservation**: stage evaluation states `stageState`, stage evaluation times `stageTime`, general continuous-linear-operator stage equations `IsStageSol`, derivative annihilation under strong-dual orthogonality on open subsets of $E \times \mathbb{R}$, and exact preservation of linear invariants $\varphi(M y)$ across all stages, the primary update, and the embedded update.
3. **Finite-dimensional matrix DAE specialization and unique stage solvability**: coordinate matrix stage equations `IsMatrixStageSol`, equivalence with `IsStageSol`, dot-product linear-invariant preservation, recursive matrix stage solver `matrixStages`, and unique solvability `existsUnique_isMatrixStageSol` under nonsingularity of the common stage matrix $M - \gamma_0 \Delta t \, J_y$.
4. **Neumann-series and index-one block-DAE Schur-complement solvability**: consistent matrix-norm Neumann-series invertibility (`isUnit_one_sub_of_norm_lt_one_matrix`, `isUnit_one_sub_smul_of_norm_lt_one`, `exists_pos_forall_isUnit_one_sub_smul`), the block Rosenbrock stage matrix `indexOneDAERosenbrockMatrix` for semi-explicit index-one DAEs, exact Schur-complement invertibility equivalence `isUnit_indexOneDAERosenbrockMatrix_iff`, and explicit and asymptotic step-size solvability thresholds.
5. **Non-vacuity and sharpness witnesses**: the $1$-stage Rosenbrock–Euler tableau `rosenbrockEulerTableau`, non-triviality separation against `zeroTableau`, concrete linear invariant preservation on $\mathbb{R}^2$, and a sharpness counterexample showing failure of quadratic invariant conservation on the planar harmonic oscillator.

**Main declarations**

- `NumericalAnalysis.RosenbrockWannerTableau`, `NumericalAnalysis.RosenbrockWannerTableau.IsStrictlyLowerAlpha`, `NumericalAnalysis.RosenbrockWannerTableau.IsLowerGammaWithDiag`, `NumericalAnalysis.RosenbrockWannerTableau.IsLinearlyImplicit`, `NumericalAnalysis.RosenbrockWannerTableau.update`, `NumericalAnalysis.RosenbrockWannerTableau.embeddedUpdate`.
- `NumericalAnalysis.RosenbrockWannerTableau.stageState`, `NumericalAnalysis.RosenbrockWannerTableau.stageTime`, `NumericalAnalysis.RosenbrockWannerTableau.IsStageSol`, `NumericalAnalysis.strongDual_comp_fderiv_eq_zero`, `NumericalAnalysis.strongDual_deriv_eq_zero`, `NumericalAnalysis.RosenbrockWannerTableau.IsStageSol.invariant_stage_of_orthog`, `NumericalAnalysis.RosenbrockWannerTableau.IsStageSol.invariant_stage`, `NumericalAnalysis.RosenbrockWannerTableau.IsStageSol.invariant_update`, `NumericalAnalysis.RosenbrockWannerTableau.IsStageSol.invariant_embeddedUpdate`.
- `NumericalAnalysis.RosenbrockWannerTableau.IsMatrixStageSol`, `NumericalAnalysis.RosenbrockWannerTableau.isMatrixStageSol_iff_isStageSol`, `NumericalAnalysis.RosenbrockWannerTableau.IsMatrixStageSol.dotProduct_mulVec_stage`, `NumericalAnalysis.RosenbrockWannerTableau.IsMatrixStageSol.dotProduct_mulVec_update`, `NumericalAnalysis.RosenbrockWannerTableau.IsMatrixStageSol.dotProduct_mulVec_embeddedUpdate`, `NumericalAnalysis.RosenbrockWannerTableau.matrixStages`, `NumericalAnalysis.RosenbrockWannerTableau.existsUnique_isMatrixStageSol`.
- `NumericalAnalysis.isUnit_one_sub_of_norm_lt_one_matrix`, `NumericalAnalysis.isUnit_one_sub_smul_of_norm_lt_one`, `NumericalAnalysis.exists_pos_forall_isUnit_one_sub_smul`, `NumericalAnalysis.indexOneDAERosenbrockMatrix`, `NumericalAnalysis.isUnit_indexOneDAERosenbrockMatrix_iff`, `NumericalAnalysis.isUnit_indexOneDAERosenbrockMatrix_of_norm_lt_one`, `NumericalAnalysis.exists_pos_forall_isUnit_indexOneDAERosenbrockMatrix`.
- `NumericalAnalysis.RosenbrockWannerTableau.rosenbrockEulerTableau`, `NumericalAnalysis.RosenbrockWannerTableau.zeroTableau`, `NumericalAnalysis.exists_linearInvariant_preserved_fin_two`, `NumericalAnalysis.harmonicOscillator_quadratic_invariant_not_preserved`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Kunkel & Mehrmann 2006](https://doi.org/10.4171/017), *Differential-Algebraic Equations: Analysis and Numerical Solution*; [Rosenbrock 1963](https://doi.org/10.1093/comjnl/5.4.329), *Some general implicit processes for the numerical solution of differential equations*; [Kaps & Rentrop 1979](https://doi.org/10.1007/bf01396495), *Generalized Runge-Kutta methods of order four with stepsize control for stiff ordinary differential equations*


### One-Step Numerical Flows, Runge–Kutta Tableaus, and Strong Stability Preservation

`PaperLib.NumericalAnalysis.TimeIntegration.RungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RungeKutta.lean) · 122 public theorems · 27 definitions · 1,159 lines

Flags: 1 formalization caveat

Banach-space convergence, implicit stage solvability, classical order conditions, and strong stability preservation for one-step time integrators and Runge–Kutta schemes.

**Main declarations**

- `oneStepIncrement`, `localTruncationDefect`, `HasLipschitzIncrement`, `gronwallEnvelope`, `norm_iterate_sub_le_geom_sum`, `norm_iterate_sub_le_gronwallEnvelope`, `norm_iterate_sub_flowOfLipschitz_le_gronwallEnvelope`.
- `ButcherTableau`, `ButcherTableau.IsNodeConsistent`, `ButcherTableau.IsExplicit`, `ButcherTableau.IsDiagonallyImplicit`, `ButcherTableau.rowSumNorm`, `ButcherTableau.weightNorm`, `ButcherTableau.stageMap`, `ButcherTableau.stageOut`, `ButcherTableau.IsStageSolution`, `ButcherTableau.contractingWith_stageMap`, `ButcherTableau.stages`, `ButcherTableau.rkIncrement`, `ButcherTableau.rkStep`.
- `ButcherTableau.IsOrderOne`, `ButcherTableau.IsOrderTwo`, `ButcherTableau.IsOrderThree`, `forwardEulerTableau`, `implicitMidpointTableau`, `backwardEulerTableau`, `shuOsherRK3Tableau`, `norm_implicitMidpoint_local_error_le_of_stage_eq`, `norm_implicitMidpoint_stages_local_error_le`.
- `forwardEulerStep`, `shuOsherStages`, `gottlieb_shu_osher_ssp`, `shuOsherRK3Alpha`, `shuOsherRK3Beta`, `shuOsherRK3_strong_stability`, `shuOsherRK3Tableau_isStageSolution`, `shuOsherStages_three_eq_stageOut`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*; [Shu & Osher 1988](https://doi.org/10.1016/0021-9991(88)90177-5), *Efficient implementation of essentially non-oscillatory shock-capturing schemes*; [Gottlieb, Ketcheson & Shu 2011](https://doi.org/10.1142/7498), *Strong Stability Preserving Runge-Kutta and Multistep Time Discretizations*; [Butcher 1964](https://doi.org/10.1090/s0025-5718-1964-0159424-9), *Implicit Runge-Kutta Processes*


### Runge–Kutta Butcher Order Conditions, Classical Tableaux, and Global Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.RungeKutta.ButcherOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RungeKutta/ButcherOrder.lean) · 41 public theorems · 1 definitions · 1,026 lines

Equivalence between the eight explicit fourth-order Butcher algebraic equations (`IsOrderFour`) and the rooted-tree order-4 condition (`IsOrder 4`), algebraic stage-count barriers for explicit node-consistent Runge–Kutta methods (`s = 1, 3`, complementing `not_isOrderThree_of_two_stage`), canonical classical Runge–Kutta tableaux (`implicitTrapezoidTableau := outerThetaTableau (1 / 2)`, together with norm, step-map, and exact-order extensions for upstream `classicRK4Tableau`, `NumericalAnalysis.explicitMidpointTableau`, `ButcherTableau.kuttaRK3Tableau`, and `ButcherTableau.kuttaThreeEighths`), general Banach-space order-1 local truncation error bounds, and the general one-step Runge–Kutta global convergence theorem.

**Main declarations**

- `ButcherTableau.isOrderFour_iff_isOrder_four`: equivalence of `ButcherTableau.IsOrderFour` and `ButcherTableau.IsOrder 4` under node consistency.
- `ButcherTableau.not_isOrderTwo_of_isExplicit_one`, `ButcherTableau.not_isOrderFour_of_isExplicit_three`: explicit stage-count barriers for orders 2 and 4 (complementing upstream `ButcherTableau.not_isOrderThree_of_two_stage`).
- `NumericalAnalysis.RungeKutta.classicRK4Tableau_isOrderFour`, `NumericalAnalysis.RungeKutta.classicRK4Tableau_rowSumNorm`, `NumericalAnalysis.RungeKutta.classicRK4Tableau_weightNorm`, `NumericalAnalysis.RungeKutta.classicRK4Tableau_explicitStep_eq_rk4Step`: norm, order-4, and step-map properties of the classical 4-stage RK4 tableau.
- `NumericalAnalysis.RungeKutta.implicitTrapezoidTableau`, `NumericalAnalysis.RungeKutta.explicitMidpointTableau_rowSumNorm`, `NumericalAnalysis.RungeKutta.explicitMidpointTableau_weightNorm`, `NumericalAnalysis.RungeKutta.not_explicitMidpointTableau_isOrderThree`, `NumericalAnalysis.RungeKutta.explicitMidpointTableau_explicitStep_apply`, `NumericalAnalysis.RungeKutta.not_kuttaRK3Tableau_isOrderFour`, `NumericalAnalysis.RungeKutta.kuttaThreeEighths_rowSumNorm`, `NumericalAnalysis.RungeKutta.kuttaThreeEighths_isOrder_four`, `NumericalAnalysis.RungeKutta.not_kuttaThreeEighths_isOrder_five`: classical implicit trapezoid API and exact-order/norm extensions of upstream canonical tableaux.
- `ButcherTableau.norm_stageOut_sub_exact_le_of_isOrderOne`, `ButcherTableau.norm_rkStep_local_error_le_of_isOrderOne`, `ButcherTableau.norm_explicitStep_local_error_le_of_isOrderOne`: general order-1 local truncation error bounds for arbitrary `s`-stage implicit or explicit Butcher tableaux in any real normed space.
- `NumericalAnalysis.RungeKutta.rk_global_error_bound`, `NumericalAnalysis.RungeKutta.rk_global_error_bound_of_eq_zero`, `NumericalAnalysis.RungeKutta.explicitRK_global_error_bound`, `NumericalAnalysis.RungeKutta.rk_global_error_orderOne_flowOfLipschitz`: general Banach-space Runge–Kutta global convergence theorems (implicit contraction and explicit unconditional forms).
- `NumericalAnalysis.RungeKutta.exists_butcherOrder_hierarchy_witnesses`: combined separation and sharpness witness across orders 1 through 4 and explicit stage-count barriers.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Butcher 1963](https://doi.org/10.1017/s1446788700027932), *Coefficients for the study of Runge-Kutta integration processes*; [Butcher 1972](https://doi.org/10.1090/s0025-5718-1972-0305608-0), *An Algebraic Theory of Integration Methods*


### Dahlquist Stability Functions, Explicit Barriers, and A/L/B-Stability

`PaperLib.NumericalAnalysis.TimeIntegration.RungeKutta.DahlquistStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RungeKutta/DahlquistStability.lean) · 61 public theorems · 1 definitions · 1,263 lines

This module develops the linear and nonlinear stability theory of general `s`-stage Runge–Kutta methods represented by `ButcherTableau s` (extending `AlgebraicStability`, `DeferredCorrection`, `RadauCollocation`, `VolumePreserving`, and `RungeKutta.ButcherOrder`):

- **Explicit Runge–Kutta stability polynomials and barriers**: nilpotency (`A ^ s = 0`) of strictly lower-triangular Butcher matrices, unit determinant `det (I - z A) = 1`, finite Neumann series `(I - z A)⁻¹ = ∑_{k < s} z^k A^k`, polynomial representation `explicitStabilityPoly` of the Dahlquist stability function `R(z)`, exact matching with the exponential Taylor truncation `Dahlquist.expTaylorPoly p` for `s = p ∈ {2, 3, 4}`, boundedness of the stability region `{z : ℂ | ‖R z‖ ≤ 1}`, and unconditional impossibility of A-stability (whenever `∑ b_i ≠ 0`), L-stability (for every explicit tableau, with no weight condition), and algebraic stability (whenever `∃ i, b_i ≠ 0`).
- **Nonautonomous BN-stability and symplectic conservation**: exact nonautonomous Burrage–Butcher identity on real inner product spaces, one-step and multi-step variable-step contraction bounds for algebraically stable tableaux on dissipative vector fields, and nonautonomous one-step and multi-step quadratic invariant conservation for symplectic tableaux.
- **Concrete stability profiles and separation witnesses**: explicit closed-form stability functions and A/L/algebraic/symplectic classifications for explicit RK2/RK3/RK4 methods, the 2-stage implicit trapezoidal rule (`implicitTrapezoidTableau` — A-stable but neither L-stable nor algebraically stable), the 2-stage third-order Radau IIA collocation method (`radauIIA2` — L-stable and algebraically stable, not symplectic), and the 2-stage fourth-order Gauss–Legendre collocation method (`gaussLegendreTwoTableau` — order 4, symplectic, algebraically stable, A-stable, not L-stable), plus a sharpness witness for the zero-weight explicit A-stable edge case.

**Main declarations**

- `ButcherTableau.IsExplicit.complexMatrix_pow_eq_zero`, `ButcherTableau.IsExplicit.det_stabilityPencil`, `ButcherTableau.IsExplicit.stabilityPencil_inv_eq_sum`, `ButcherTableau.explicitStabilityPoly`, `ButcherTableau.IsExplicit.stabilityFunction_eq_eval_explicitStabilityPoly`: explicit nilpotency, Neumann inverse, and polynomial representation of the Dahlquist stability function.
- `ButcherTableau.explicitStabilityPoly_coeff_one_of_isOrderOne`, `ButcherTableau.explicitStabilityPoly_coeff_two_of_isOrderTwo`, `ButcherTableau.explicitStabilityPoly_coeff_three_of_isOrderThree`, `ButcherTableau.explicitStabilityPoly_coeff_four_of_isOrderFour`, `ButcherTableau.IsExplicit.stabilityFunction_eq_expTaylorPoly_two`, `ButcherTableau.IsExplicit.stabilityFunction_eq_expTaylorPoly_three`, `ButcherTableau.IsExplicit.stabilityFunction_eq_expTaylorPoly_four`: order-condition coefficient identities and exact exponential Taylor truncations for `p ∈ {2, 3, 4}`.
- `ButcherTableau.IsExplicit.isBounded_stabilityRegion`, `ButcherTableau.IsExplicit.not_isAStable`, `ButcherTableau.IsExplicit.not_isLStable`, `ButcherTableau.IsExplicit.not_isAlgebraicallyStable`, `NumericalAnalysis.RungeKutta.not_isAStable_of_isExplicit`, `NumericalAnalysis.RungeKutta.exists_isExplicit_isAStable_zero_weights`: explicit Dahlquist stability barriers and zero-weight sharpness witness.
- `ButcherTableau.norm_stageOutNonauto_sub_sq`, `ButcherTableau.IsAlgebraicallyStable.norm_stageOutNonauto_sub_le_of_dissipative`, `ButcherTableau.IsAlgebraicallyStable.norm_rollout_sub_le_of_dissipative`: nonautonomous Burrage–Butcher identity and one-step / variable-step multi-step BN-stability.
- `ButcherTableau.IsSymplecticTableau.bilinear_stageOutNonauto_self`, `ButcherTableau.IsSymplecticTableau.bilinear_rollout_self`: nonautonomous and multi-step quadratic invariant conservation for symplectic tableaux.
- `NumericalAnalysis.RungeKutta.implicitTrapezoidTableau_stabilityFunction`, `NumericalAnalysis.RungeKutta.implicitTrapezoidTableau_isAStable`, `NumericalAnalysis.RungeKutta.radauIIA2_stabilityFunction`, `NumericalAnalysis.RungeKutta.radauIIA2_isLStable`, `NumericalAnalysis.RungeKutta.gaussLegendreTwoTableau_stabilityFunction`, `NumericalAnalysis.RungeKutta.gaussLegendreTwoTableau_isAStable`, `NumericalAnalysis.RungeKutta.exists_dahlquist_stability_separation`: concrete stability profiles and five-method separation witness across explicit, A-stable, L-stable, algebraically stable, and symplectic classes.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Burrage & Butcher 1979](https://doi.org/10.1137/0716004), *Stability Criteria for Implicit Runge–Kutta Methods*; [Crouzeix 1979](https://doi.org/10.1007/bf01397651), *Sur la B-stabilité des méthodes de Runge-Kutta*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*


### Kraaijevanger Algebraic Absolute Monotonicity for Runge–Kutta Methods

`PaperLib.NumericalAnalysis.TimeIntegration.RungeKutta.KraaijevangerMonotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RungeKutta/KraaijevangerMonotonicity.lean) · 12 public theorems · 1 definitions · 687 lines

This module formalizes Kraaijevanger's algebraic absolute monotonicity condition for general `s`-stage Runge–Kutta methods represented by `ButcherTableau s`, together with its structural consequences for linear positivity preservation, entrywise tableau non-negativity, explicit positive-weight necessity, and verification on the optimal 3-stage, 3rd-order Shu–Osher tableau.

**Main definitions**

- `PaperLib.NumericalAnalysis.RungeKutta.IsKraaijevangerAbsolutelyMonotonicAt`: the six-condition Kraaijevanger algebraic absolute monotonicity predicate for a Butcher tableau `T` at step ratio `r : ℝ`.

**Main results**

- `PaperLib.NumericalAnalysis.RungeKutta.isKraaijevangerAbsolutelyMonotonicAt_iff`: unfolding characterization of `IsKraaijevangerAbsolutelyMonotonicAt`.
- `PaperLib.NumericalAnalysis.RungeKutta.IsKraaijevangerAbsolutelyMonotonicAt.nonneg`, `IsKraaijevangerAbsolutelyMonotonicAt.isUnit_det`, `IsKraaijevangerAbsolutelyMonotonicAt.stageMatrix_nonneg`, `IsKraaijevangerAbsolutelyMonotonicAt.stageWeight_nonneg`, `IsKraaijevangerAbsolutelyMonotonicAt.outputMatrix_nonneg`, `IsKraaijevangerAbsolutelyMonotonicAt.outputWeight_nonneg`: componentwise projections of the six defining conditions.
- `PaperLib.NumericalAnalysis.RungeKutta.isKraaijevangerAbsolutelyMonotonicAt_zero_iff`: at `r = 0`, algebraic absolute monotonicity is equivalent to `A ≥ 0` and `b ≥ 0`.
- `PaperLib.NumericalAnalysis.RungeKutta.dahlquist_stage_and_step_nonneg`: non-negativity of all stages and the step output on the real Dahlquist test equation `y' = λ y` whenever `-r ≤ h * λ ≤ 0` and `0 ≤ y₀`.
- `PaperLib.NumericalAnalysis.RungeKutta.not_isKraaijevangerAbsolutelyMonotonicAt_of_neg_matrix`: any negative coefficient `a_{ij} < 0` unconditionally precludes algebraic absolute monotonicity at every `r : ℝ`, whether the tableau is explicit or implicit.
- `PaperLib.NumericalAnalysis.RungeKutta.kraaijevanger_positive_weights_necessary_of_explicit`: for an explicit tableau that is algebraically absolutely monotonic at some `r > 0`, we have `A ≥ 0`, `b ≥ 0`, and every active stage has strictly positive weight `0 < b_k`.
- `shuOsherRK3Tableau_isKraaijevangerAbsolutelyMonotonicAt_one`: the explicit 3-stage, 3rd-order Shu–Osher tableau is Kraaijevanger absolutely monotonic at `r = 1`.

**Sources**: [Kraaijevanger 1991](https://doi.org/10.1007/bf01933264), *Contractivity of Runge-Kutta methods*; [Higueras 2005](https://doi.org/10.1137/s0036142903427068), *Representations of Runge--Kutta Methods and Strong Stability Preserving Methods*; [Gottlieb, Ketcheson & Shu 2011](https://doi.org/10.1142/7498), *Strong Stability Preserving Runge-Kutta and Multistep Time Discretizations*


### Partitioned Runge–Kutta Methods, Kronecker Stability, and Kraaijevanger SSP Necessity

`PaperLib.NumericalAnalysis.TimeIntegration.RungeKutta.MultiratePartitionedRK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RungeKutta/MultiratePartitionedRK.lean) · 66 public theorems · 23 definitions · 1,062 lines

Flags: 1 formalization caveat

Partitioned Runge–Kutta (PRK) Butcher tableaus, P-series order-3 reduction and 5-stage order-4 coupling separation, non-autonomous stage solvability, coordinate mask matrices, additive linear invariants, Hundsdorfer–Steininger Kronecker linear stability, partitioned Shu–Osher strong stability, and Kraaijevanger positive-weight necessity.

**Main declarations**

- `ButcherTableau.IsAbsolutelyMonotonicAt`, `ButcherTableau.kraaijevanger_neg_matrix_refutes`, `ButcherTableau.kraaijevanger_active_zero_weight_refutes`, `ButcherTableau.kraaijevanger_positive_weights_necessary`, `ButcherTableau.kraaijevanger_nonautonomous_interval_violation`.
- `NumericalAnalysis.RungeKutta.MultirateButcherTableau`, `HasSharedNodes`, `HasSharedWeights`, `IsInternallyConsistent`, `IsExplicit`, `IsPSeriesOrderOne`, `IsPSeriesOrderTwo`, `IsPSeriesOrderThree`, `HasOrderFourCoupling`, `isPSeriesOrderThree_iff_of_shared`, `exists_orderFour_coupling_separation`, `stageMapNonauto`, `stageOutNonauto`, `explicitStagesNonauto`, `explicitStepNonauto`, `existsUnique_isStageSolutionNonauto_of_isExplicit`, `maskMatrix`, `partitionEquiv`, `explicitStepNonauto_eq_maskMatrix`, `additiveInvariant_stageOutNonauto_eq`, `exists_additiveInvariant_drift_of_weights_ne`, `kroneckerColId`, `kroneckerPencil`, `kroneckerStabilityMatrix`, `det_kroneckerPencil_of_isExplicit`, `kroneckerStabilityMatrix_mulVec_eq_explicitStep`, `partitionedShuOsherStages`, `partitionedShuOsher_convex_ssp`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Hairer 1981](https://doi.org/10.1007/bf01395956), *Order conditions for numerical methods for partitioned ordinary differential equations*; [Günther, Kværnø & Rentrop 2001](https://doi.org/10.1023/a:1021967112503), *Multirate Partitioned Runge-Kutta Methods*; [Gear & Wells 1984](https://doi.org/10.1007/bf01934907), *Multirate linear multistep methods*; [Kraaijevanger 1991](https://doi.org/10.1007/bf01933264), *Contractivity of Runge-Kutta methods*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*


### Explicit Fourth-Order Runge–Kutta Discretization

`PaperLib.NumericalAnalysis.TimeIntegration.RungeKuttaFour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RungeKuttaFour.lean) · 56 public theorems · 8 definitions · 626 lines

This module formalizes the classical explicit fourth-order Runge–Kutta (RK4) numerical integration scheme for ordinary differential equations on real modules and seminormed spaces:

1. **Stage evaluations, increment, step operator, and trajectory rollout**: the four stage evaluations (`rk4Stage1`, `rk4Stage2`, `rk4Stage3`, `rk4Stage4`), weighted increment (`rk4Increment`), one-step transition map (`rk4Step`), and discrete trajectory rollout (`rk4Trajectory`) for a general vector field $f : \mathbb{R} \to E \to E$, with autonomous systems recovered via the time-independent specialization $(t, z) \mapsto F(z)$.
2. **Zero-step consistency, equilibrium preservation, constant-velocity exactness, and Simpson quadrature reduction**: zero-step identities (`rk4Stage2_zero`, `rk4Stage3_zero`, `rk4Stage4_zero`, `rk4Increment_zero`, `rk4Step_zero`), autonomous time-invariance (`rk4Increment_autonomous_eq`, `rk4Step_autonomous_eq`), equilibrium stationarity (`rk4Increment_eq_zero_of_equilibrium`, `rk4Step_eq_self_of_equilibrium`, `rk4Trajectory_eq_self_of_equilibrium`), constant-velocity exactness (`rk4Increment_const`, `rk4Step_const`, `rk4Trajectory_const`), reduction to Simpson's $1/3$ quadrature rule for state-independent vector fields (`rk4Step_stateIndependent`), and exact integration of cubic polynomials (`rk4Step_cubic_eq_antideriv_sub`, `rk4Step_cubic_smul_eq`).
3. **Stability polynomial, affine operator Taylor expansion, and Lipschitz stability**: the fourth-order Runge–Kutta stability polynomial $R_4(z) = 1 + z + z^2/2 + z^3/6 + z^4/24$ (`rk4StabilityPoly`), exact fourth-order operator Taylor expansions on affine-linear vector fields (`rk4Increment_of_affine`, `rk4Step_of_affine`, `rk4Step_of_linear`, `rk4Step_linearMap_autonomous`), Dahlquist linear test identities (`rk4Step_smul_autonomous`, `rk4Step_mul_autonomous`, `rk4Trajectory_smul_autonomous`), and sharp one-step and multi-step Lipschitz stability bounds on seminormed spaces (`norm_rk4Stage1_sub_le`, `norm_rk4Stage2_sub_le`, `norm_rk4Stage3_sub_le`, `norm_rk4Stage4_sub_le`, `norm_rk4Increment_sub_le`, `norm_rk4Step_sub_le`, `norm_rk4Trajectory_sub_le`).

**Main declarations**

- `rk4Stage1`, `rk4Stage2`, `rk4Stage3`, `rk4Stage4`, `rk4Increment`, `rk4Step`, `rk4Trajectory`: explicit fourth-order Runge–Kutta stages, increment, one-step transition operator, and trajectory rollout.
- `rk4Increment_zero`, `rk4Step_zero`, `rk4Step_autonomous_eq`, `rk4Step_eq_self_of_equilibrium`, `rk4Trajectory_const`, `rk4Step_stateIndependent`, `rk4Step_cubic_eq_antideriv_sub`, `rk4Step_cubic_smul_eq`: consistency, equilibrium preservation, Simpson quadrature reduction, and cubic exactness.
- `rk4StabilityPoly`, `rk4Increment_of_affine`, `rk4Step_of_affine`, `rk4Step_of_linear`, `rk4Step_smul_autonomous`, `rk4Trajectory_smul_autonomous`, `rk4Step_linearMap_autonomous`: fourth-order stability polynomial, affine-linear operator Taylor expansion, and Dahlquist test identities.
- `norm_rk4Increment_sub_le`, `norm_rk4Step_sub_le`, `norm_rk4Trajectory_sub_le`: sharp one-step and multi-step Lipschitz stability bounds on real seminormed spaces.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Runge–Kutta Stage Perturbation Stability and Variable-Step Discrete Grönwall Estimates

`PaperLib.NumericalAnalysis.TimeIntegration.RungeKuttaPerturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/RungeKuttaPerturbation.lean) · 16 public theorems · 0 definitions · 568 lines

A priori perturbation bounds for implicit and explicit Runge–Kutta stage equations and step readouts in the Lipschitz contraction regime $|h| \|A\|_\infty L \le \theta < 1$, together with variable-step discrete Grönwall global error propagation and sharpness witnesses.

**Main declarations**

- `ButcherTableau.norm_stage_sub_of_perturbed_le`, `ButcherTableau.norm_stage_apply_sub_of_perturbed_le`, `ButcherTableau.norm_step_sub_of_perturbed_le`, `ButcherTableau.norm_step_sub_of_perturbed_uniform_le`, `ButcherTableau.norm_stage_sub_of_perturbed_const_le`, `ButcherTableau.norm_step_sub_of_perturbed_const_le`, `ButcherTableau.norm_step_sub_of_perturbed_const_uniform_le`.
- `ButcherTableau.norm_grid_sub_le_exp_sum`, `ButcherTableau.norm_grid_sub_le_of_local_error`, `ButcherTableau.norm_grid_sub_le_of_local_error_zero_init`, `ButcherTableau.norm_grid_sub_le_of_zero_local_error`, `ButcherTableau.norm_euler_grid_sub_le_of_local_error`.
- `ButcherTableau.norm_stage_sub_of_perturbed_zero_rhs_le`, `ButcherTableau.exists_perturbed_stage_zero_rhs_eq`, `ButcherTableau.exists_perturbed_stage_sharp`, `ButcherTableau.exists_grid_zero_init_sharp`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Singly Diagonally Implicit Runge–Kutta Tableaus and Fourth-Order Algebraic Stability

`PaperLib.NumericalAnalysis.TimeIntegration.SDIRK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SDIRK.lean) · 84 public theorems · 7 definitions · 926 lines

Structural predicates for singly diagonally implicit Runge–Kutta (`IsSDIRK`) and classical fourth-order (`IsOrderFour`) Butcher tableaus, together with full order, algebraic $B$-stability, $A$-stability, and non-$L$-stability verification for the 2-stage 3rd-order Nørsett (1974) and 3-stage 4th-order Crouzeix (1979) SDIRK tableaus.

**Main declarations**

- `ButcherTableau.IsSDIRK`, `ButcherTableau.isSDIRK_def`, `ButcherTableau.isSDIRK_iff`, `ButcherTableau.IsSDIRK.isDiagonallyImplicit`, `ButcherTableau.IsSDIRK.diag_eq`, `ButcherTableau.not_isSDIRK_of_diag_ne`, `implicitMidpointTableau_isSDIRK`, `dirk2Tableau_isSDIRK`, `dirk3Tableau_isSDIRK`, `exists_isDiagonallyImplicit_not_isSDIRK`.
- `ButcherTableau.IsOrderFour`, `ButcherTableau.isOrderFour_def`, `ButcherTableau.isOrderFour_iff`, `ButcherTableau.IsOrderFour.isOrderThree`, `ButcherTableau.IsOrderFour.isOrderTwo`, `ButcherTableau.IsOrderFour.isOrderOne`, `not_implicitMidpointTableau_isOrderFour`.
- `norsettSdirk3Gamma`, `norsettSdirk3Tableau`, `norsettSdirk3Tableau_isNodeConsistent`, `norsettSdirk3Tableau_isSDIRK`, `norsettSdirk3Tableau_isOrderThree`, `not_norsettSdirk3Tableau_isOrderFour`, `norsettSdirk3Tableau_burrageButcher_quad`, `norsettSdirk3Tableau_isAlgebraicallyStable`, `norsettSdirk3Tableau_stabilityFunction`, `norsettSdirk3Tableau_isAStable`, `not_norsettSdirk3Tableau_isLStable`, `norsettSdirk3Tableau_norm_stageOut_sub_le_of_dissipative`.
- `crouzeixSdirk4Alpha`, `crouzeixSdirk4Diag`, `crouzeixSdirk4Tableau`, `crouzeixSdirk4Tableau_isNodeConsistent`, `crouzeixSdirk4Tableau_isSDIRK`, `crouzeixSdirk4Tableau_isOrderFour`, `crouzeixSdirk4Tableau_quad5_gt`, `crouzeixSdirk4Tableau_weights_pos`, `crouzeixSdirk4Tableau_burrageButcher_quad`, `crouzeixSdirk4Tableau_isAlgebraicallyStable`, `crouzeixSdirk4Tableau_stabilityFunction`, `crouzeixSdirk4Tableau_isAStable`, `not_crouzeixSdirk4Tableau_isLStable`, `crouzeixSdirk4Tableau_norm_stageOut_sub_le_of_dissipative`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Nørsett 1974](https://doi.org/10.1007/bf01933119), *One-step methods of hermite type for numerical integration of stiff systems*; [Crouzeix 1979](https://doi.org/10.1007/bf01397651), *Sur la B-stabilité des méthodes de Runge-Kutta*; [Alexander 1977](https://doi.org/10.1137/0714068), *Diagonally Implicit Runge–Kutta Methods for Stiff O.D.E.’s*; [Burrage & Butcher 1979](https://doi.org/10.1137/0716004), *Stability Criteria for Implicit Runge–Kutta Methods*


### Prothero–Robinson $S$-Stability and Alexander DIRK3 Stability

`PaperLib.NumericalAnalysis.TimeIntegration.SStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SStability.lean) · 48 public theorems · 9 definitions · 1,475 lines

Flags: 3 formalization caveats

Scalar non-autonomous Prothero–Robinson linear stage and step operators for Runge–Kutta Butcher tableaus, the exact affine error-defect decomposition, the separation between uniform $S$-stability, pointwise $S$-stability on $C^2$ forcing, and strong $S$-stability, implications for $A$-stability, and the complete stability and uniqueness theory of Alexander's 3-stage, 3rd-order stiffly accurate SDIRK method (`dirk3Tableau`), proved under standard Lean axioms.

**Main declarations**

- `ButcherTableau.protheroRobinsonStages`, `ButcherTableau.protheroRobinsonStep`, `ButcherTableau.protheroRobinsonStageResidual`, `ButcherTableau.protheroRobinsonStepResidual`, `ButcherTableau.protheroRobinsonDefect`, `ButcherTableau.protheroRobinsonStep_sub_eq`, `ButcherTableau.protheroRobinsonDefect_eq_step_sub`, `ButcherTableau.protheroRobinsonStages_isStageSolutionNonauto`, `ButcherTableau.protheroRobinsonStep_eq_stageOutNonauto`: exact Prothero–Robinson stage solve, affine error decomposition $y_1 - g(t_0 + h) = R_T(h\lambda)(y_0 - g(t_0)) + d$, and correspondence with non-autonomous Runge–Kutta stages.
- `ButcherTableau.IsSStable`, `ButcherTableau.IsSStableAt`, `ButcherTableau.IsStronglySStable`, `ButcherTableau.not_isSStable_of_exists_defect`, `ButcherTableau.isAStable_of_isSStable`, `ButcherTableau.isAStable_of_isSStableAt`, `ButcherTableau.isStronglySStable_of_isStifflyAccurate`: Prothero–Robinson stability notions, defect obstruction to uniform $S$-stability, $A$-stability consequences, and strong $S$-stability for stiffly accurate invertible tableaus with final node $1$.
- `NumericalAnalysis.det_dirk3Tableau_stabilityPencil`, `NumericalAnalysis.dirk3Tableau_stabilityFunction`, `NumericalAnalysis.dirk3Tableau_isAStable`, `NumericalAnalysis.dirk3Tableau_isLStable`, `NumericalAnalysis.not_isSStable_backwardEulerTableau`, `NumericalAnalysis.not_isSStable_dirk3Tableau`, `NumericalAnalysis.backwardEulerTableau_isStronglySStable`, `NumericalAnalysis.dirk3Tableau_isStronglySStable`, `NumericalAnalysis.dirk3Tableau_isSStableAt`, `NumericalAnalysis.alexander_dirk3_cubic`, `NumericalAnalysis.alexander_dirk3_mem_Icc`, `NumericalAnalysis.alexander_dirk3_uniqueness`: $A$-stability, $L$-stability, failure of uniform $S$-stability, strong/pointwise $S$-stability, and Alexander's classification and uniqueness of `dirk3Tableau`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Prothero & Robinson 1974](https://doi.org/10.1090/s0025-5718-1974-0331793-2), *On the stability and accuracy of one-step methods for solving stiff systems of ordinary differential equations*; [Alexander 1977](https://doi.org/10.1137/0714068), *Diagonally Implicit Runge–Kutta Methods for Stiff O.D.E.’s*


### Scalar Auxiliary Variable (SAV) Continuous Gradient-Flow Theory

`PaperLib.NumericalAnalysis.TimeIntegration.ScalarAuxiliaryVariable.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ScalarAuxiliaryVariable/Basic.lean) · 83 public theorems · 14 definitions · 881 lines

Foundational real inner-product-space theory of Shen–Xu–Yang's Scalar Auxiliary Variable (SAV) reformulation for dissipative gradient flows $\partial_t \phi = \mathcal{G}\mu$. Core operator predicates (`IsSymmetricLinear`, `IsPosSemidefLinear`, `IsNegSemidefLinear`) are formulated on general real linear maps `H →ₗ[ℝ] H` over any `[NormedAddCommGroup H] [InnerProductSpace ℝ H]` without completeness or finite-dimensionality restrictions, so that both bounded Hilbert-space operators and unbounded symmetric differential operators on smooth pre-Hilbert spaces (such as $-\varepsilon^2 \Delta$ and $\Delta$ on smooth periodic functions) instantiate the same theorems.

**Main declarations**

- `PaperLib.ScalarAuxiliaryVariable.IsSymmetricLinear`, `PaperLib.ScalarAuxiliaryVariable.IsPosSemidefLinear`, `PaperLib.ScalarAuxiliaryVariable.IsNegSemidefLinear`: symmetry, positive semidefiniteness, and dissipative negative semidefiniteness of `H →ₗ[ℝ] H`, with bridges to `LinearMap.IsSymmetric`, `LinearMap.IsPositive`, and `IsSelfAdjoint`, three-point and midpoint polarization identities, and Cauchy–Schwarz kernel characterization `IsNegSemidefLinear.eq_zero_of_inner_eq_zero`.
- `PaperLib.ScalarAuxiliaryVariable.freeEnergy`, `PaperLib.ScalarAuxiliaryVariable.savModifiedEnergy`, `PaperLib.ScalarAuxiliaryVariable.shiftEnergy`: original free energy $\frac{1}{2}\langle \phi, \mathcal{L}\phi \rangle + \mathcal{E}_1(\phi)$, quadratized SAV modified energy $\frac{1}{2}\langle \phi, \mathcal{L}\phi \rangle + r^2$, nonnegativity `savModifiedEnergy_nonneg`, exact square-root recovery `savModifiedEnergy_sqrt_eq_freeEnergy`, positivity shift `exists_shiftEnergy_ge_pos`, and variational-derivative gauge invariance `hasDerivAt_shiftEnergy_comp_iff` and `hasFDerivAt_shiftEnergy_iff`.
- `PaperLib.ScalarAuxiliaryVariable.savChemPotential`, `PaperLib.ScalarAuxiliaryVariable.savAuxRHS`, `PaperLib.ScalarAuxiliaryVariable.sav_consistency_of_continuousOn_hasDerivAt_Ioo`, `PaperLib.ScalarAuxiliaryVariable.sav_consistency_of_hasDerivWithinAt`: continuous SAV chemical potential and scalar auxiliary ODE right-hand side, together with the exact consistency theorem proving $r(t) = \sqrt{\mathcal{E}_1(\phi(t))}$, $\mu(t) = \mathcal{L}\phi(t) + U(\phi(t))$, and modified energy agreement across $[a, b]$ whenever $r(a) = \sqrt{\mathcal{E}_1(\phi(a))}$.
- `PaperLib.ScalarAuxiliaryVariable.sav_dissipation_pairing`, `PaperLib.ScalarAuxiliaryVariable.hasDerivAt_savModifiedEnergy`, `PaperLib.ScalarAuxiliaryVariable.hasDerivAt_savModifiedEnergy_clm`, `PaperLib.ScalarAuxiliaryVariable.antitoneOn_savModifiedEnergy`, `PaperLib.ScalarAuxiliaryVariable.antitoneOn_savModifiedEnergy_clm`: exact continuous SAV energy dissipation law $\frac{\mathrm{d}}{\mathrm{d}t}\bigl[\frac{1}{2}\langle \phi, \mathcal{L}\phi \rangle + r^2\bigr] = \langle \mu, \mathcal{G}\mu \rangle$ and energy monotonicity on $[a, b]$.
- `PaperLib.ScalarAuxiliaryVariable.exists_decaying_sav_trajectory`, `PaperLib.ScalarAuxiliaryVariable.sharpness_half_factor_savModifiedEnergy`, `PaperLib.ScalarAuxiliaryVariable.sharpness_negSemidef_savModifiedEnergy`: concrete multi-dimensional `EuclideanSpace ℝ (Fin 2)` decaying SAV trajectory and sharpness witnesses for the factor $\frac{1}{2}$ on $\langle \phi, \mathcal{L}\phi \rangle$ and for `IsNegSemidefLinear G`.

**Sources**: [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; Rudin 1991, *Functional Analysis*; [Shen, Xu & Yang 2017](https://doi.org/10.1016/j.jcp.2017.10.021), *The scalar auxiliary variable (SAV) approach for gradient flows*; [Shen, Xu & Yang 2019](https://doi.org/10.1137/17m1150153), *A New Class of Efficient and Robust Energy Stable Schemes for Gradient Flows*; [Shen & Xu 2018](https://doi.org/10.1137/17m1159968), *Convergence and Error Analysis for the Scalar Auxiliary Variable (SAV) Schemes to Gradient Flows*


### SAV Time-Stepping Schemes, Sherman–Morrison Decoupling, and Commuting Symmetry

`PaperLib.NumericalAnalysis.TimeIntegration.ScalarAuxiliaryVariable.Scheme` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ScalarAuxiliaryVariable/Scheme.lean) · 46 public theorems · 8 definitions · 869 lines

Discrete time-integration theory for Shen–Xu–Yang's Scalar Auxiliary Variable (SAV) gradient-flow schemes on general real inner product spaces (`[NormedAddCommGroup H] [InnerProductSpace ℝ H]`):

- **SAV-BDF1 (`IsSAVBDF1Step`)**: exact three-point discrete energy dissipation identity `savBDF1_energy_sub_eq`, unconditional single-step energy stability `savBDF1_energy_le` for all `0 ≤ dt`, and variable-step multi-step telescoping energy bounds `savBDF1_chain_energy_sub_eq` and `savBDF1_chain_energy_le`.
- **SAV Crank–Nicolson (`IsSAVCNStep`)**: exact second-order discrete energy balance `savCN_energy_sub_eq` (with arbitrary explicit or implicit midpoint predictor `ϕ_star`), exact skew-symmetric energy conservation `savCN_energy_eq_of_skew`, and unconditional energy stability `savCN_energy_le` and `savCN_chain_energy_le`.
- **Constant-Coefficient Two-Solve Decoupling (`savStepOperator`)**: automatic Sherman–Morrison denominator positivity `one_le_shermanMorrison_denom` (`1 ≤ 1 - (1 / 2) * ⟪b, x₂⟫_ℝ`) for every positive semidefinite `L` and negative semidefinite `G` without symmetry or commutation, exact two-solve reconstruction and uniqueness for SAV-BDF1 (`isSAVBDF1Step_of_two_solves`, `savBDF1_unique_of_injective`) and SAV-CN (`isSAVCNStep_of_two_solves`, `savCN_unique_of_injective`).
- **Commuting Symmetry, Injectivity, and Coercivity**: characterization `isSymmetricLinear_savStepOperator_iff` (`IsSymmetricLinear (savStepOperator L G c₀ dt) ↔ G.comp L = L.comp G` for symmetric `L, G` and `c₀ * dt ≠ 0`), unconditional injectivity when either `L` or `G` is symmetric, coercivity `‖x‖ ^ 2 ≤ ⟪x, savStepOperator L G c₀ dt x⟫_ℝ` for both $L^2$ (`G = (-c) • id`) and $H^{-1}$ (`G = -(M.comp M)`) gradient flows, and concrete `EuclideanSpace ℝ (Fin 2)` benchmarks.

**Main declarations**

- `PaperLib.ScalarAuxiliaryVariable.savNonlinearVec`, `PaperLib.ScalarAuxiliaryVariable.IsSAVBDF1Step`, `PaperLib.ScalarAuxiliaryVariable.savBDF1_energy_sub_eq`, `PaperLib.ScalarAuxiliaryVariable.savBDF1_energy_le`, `PaperLib.ScalarAuxiliaryVariable.savBDF1_chain_energy_sub_eq`, `PaperLib.ScalarAuxiliaryVariable.savBDF1_chain_energy_le`.
- `PaperLib.ScalarAuxiliaryVariable.IsSAVCNStep`, `PaperLib.ScalarAuxiliaryVariable.savCN_energy_sub_eq`, `PaperLib.ScalarAuxiliaryVariable.savCN_energy_eq_of_skew`, `PaperLib.ScalarAuxiliaryVariable.savCN_energy_le`, `PaperLib.ScalarAuxiliaryVariable.savCN_chain_energy_sub_eq`, `PaperLib.ScalarAuxiliaryVariable.savCN_chain_energy_le`.
- `PaperLib.ScalarAuxiliaryVariable.savStepOperator`, `PaperLib.ScalarAuxiliaryVariable.inner_sol_savStepOperator_nonpos`, `PaperLib.ScalarAuxiliaryVariable.one_le_shermanMorrison_denom`, `PaperLib.ScalarAuxiliaryVariable.savBDF1Denom`, `PaperLib.ScalarAuxiliaryVariable.savBDF1AuxUpdate`, `PaperLib.ScalarAuxiliaryVariable.isSAVBDF1Step_of_two_solves`, `PaperLib.ScalarAuxiliaryVariable.savBDF1_unique_of_injective`, `PaperLib.ScalarAuxiliaryVariable.savCNAuxSum`, `PaperLib.ScalarAuxiliaryVariable.isSAVCNStep_of_two_solves`, `PaperLib.ScalarAuxiliaryVariable.savCN_unique_of_injective`.
- `PaperLib.ScalarAuxiliaryVariable.isSymmetricLinear_comp_iff`, `PaperLib.ScalarAuxiliaryVariable.isSymmetricLinear_savStepOperator_iff`, `PaperLib.ScalarAuxiliaryVariable.injective_savStepOperator_of_isSymmetricLinear_right`, `PaperLib.ScalarAuxiliaryVariable.injective_savStepOperator_of_isSymmetricLinear_left`, `PaperLib.ScalarAuxiliaryVariable.norm_sq_le_inner_savStepOperator_neg_smul_id`, `PaperLib.ScalarAuxiliaryVariable.norm_sq_le_inner_savStepOperator_neg_sq`, `PaperLib.ScalarAuxiliaryVariable.exists_noncommuting_savStepOperator_not_symmetric`, `PaperLib.ScalarAuxiliaryVariable.exists_strictly_dissipative_savBDF1Step`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Brezis 2010](https://doi.org/10.1007/978-0-387-70914-7), *Functional Analysis, Sobolev Spaces and Partial Differential Equations*; [Shen, Xu & Yang 2017](https://doi.org/10.1016/j.jcp.2017.10.021), *The scalar auxiliary variable (SAV) approach for gradient flows*; [Shen & Xu 2018](https://doi.org/10.1137/17m1159968), *Convergence and Error Analysis for the Scalar Auxiliary Variable (SAV) Schemes to Gradient Flows*; [Shen, Xu & Yang 2019](https://doi.org/10.1137/17m1150153), *A New Class of Efficient and Robust Energy Stable Schemes for Gradient Flows*


### Sobolev Potential Multiplication, Unitary Phase Propagators, and Laplacian Commutators

`PaperLib.NumericalAnalysis.TimeIntegration.SchrodingerPotential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SchrodingerPotential.lean) · 56 public theorems · 14 definitions · 1,411 lines

Develops bounded smooth potentials `HasBoundedDerivs`, unitary potential phase propagators `exp(-i t V)` on `L²(E, ℂ)`, the distributional Laplacian `laplacianOp : H²(E, ℂ) →L[ℂ] L²(E, ℂ)`, potential multiplication on `H²(E, ℂ)`, and commutators `[Δ, V]` and `[Δ, [Δ, V]]`.

**Public declarations** (extracted from source; the module docstring lists none)

`HasBoundedDerivs`, `hasBoundedDerivs_def`, `hasBoundedDerivs_iff`, `HasBoundedDerivs.contDiff`, `HasBoundedDerivs.norm_iteratedFDeriv_le`, `HasBoundedDerivs.continuous`, `HasBoundedDerivs.abs_apply_le`, `HasBoundedDerivs.nonneg`, `HasBoundedDerivs.mono_order`, `HasBoundedDerivs.of_le_zero`, `HasBoundedDerivs.mono_bound`, `HasBoundedDerivs.fderiv_apply`, `HasBoundedDerivs.laplacian`, `mulPotentialOp`, `coeFn_mulPotentialOp`, `norm_mulPotentialOp_apply_le`, `norm_mulPotentialOp_le`, `inner_mulPotentialOp_right`, `isSelfAdjoint_mulPotentialOp`, `re_inner_neg_I_mulPotentialOp_eq_zero`, `potentialPropagator`, `coeFn_potentialPropagator`, `potentialPropagator_zero`, `potentialPropagator_add`, `potentialPropagator_add_apply`, `norm_potentialPropagator_apply`, `norm_potentialPropagator_taylor_two_le`, `hasDerivAt_potentialPropagator_apply`, `potentialPropagator_eq_exp`, `laplacianOp`, `laplacianOp_def`, `toDistr_laplacianOp`, `norm_laplacianOp_apply_le`, `laplacianOp_toBesselPotentialSpaceCLM`, `coeFn_laplacianOp_toBesselPotentialSpaceCLM`, `inner_laplacianOp_eq`, `re_inner_I_laplacianOp_eq_zero`, `norm_h2_eq_norm_sub_laplacian`, `schrodingerPropagator_comp_sobolevToLp2`, `hasDerivAt_sobolevToLp2_schrodingerPropagatorH` …

**Sources**: [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I: Basic Theory*; [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Jahnke & Lubich 2000](https://doi.org/10.1023/a:1022396519656), *Error Bounds for Exponential Operator Splittings*


### Strang Splitting Error Analysis for the Linear Schrödinger Equation

`PaperLib.NumericalAnalysis.TimeIntegration.SchrodingerStrang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SchrodingerStrang.lean) · 20 public theorems · 3 definitions · 1,046 lines

Establishes the Jahnke--Lubich second-order `O(t_n h²)` global error theory for Strang time-splitting applied to `i ∂_t ψ = -Δ ψ + V ψ` on a finite-dimensional real inner product space `E` under `V ∈ C_b⁴(E, ℝ; M)` and `ψ ∈ C([a, b], H²(E, ℂ))`. (The sharpness counterexample showing that `V ∈ C_b²` alone is strictly insufficient is proved in `PaperLib.NumericalAnalysis.TimeIntegration.SchrodingerStrangSharpness`.)

**Main declarations**

- `SchrodingerSplitting.strangStep`, `norm_strangStep_apply`, `norm_strangStep_iterate_sub`: unitary Strang step on `L²(E, ℂ)` and `n`-step `L²` stability.
- `SchrodingerSplitting.IsSchrodingerH2Solution`, `norm_sobolevToLp2_isSchrodingerH2Solution`, `eqOn_isSchrodingerH2Solution`, `exists_isSchrodingerH2Solution`, `norm_isSchrodingerH2Solution_le`: `H²` TDSE solutions, `L²` conservation, uniqueness, global existence for `V ∈ C_b²`, and exponential `H²` growth bounds.
- `SchrodingerSplitting.duhamel_isSchrodingerH2Solution`, `norm_sobolevToLp2_sub_schrodingerPropagator_le`, `norm_schrodingerPropagator_mulPotentialOp_comm_le`, `norm_midpoint_sub_integral_le`, `norm_midpoint_schrodinger_comm_le`: Duhamel formula, commutator bound, Banach-valued midpoint Peano remainder, and second-commutator midpoint bound for `V ∈ C_b⁴`.
- `SchrodingerSplitting.strangErrorCoeff`, `norm_strangStep_sub_isSchrodingerH2Solution_le`, `norm_strangStep_iterate_sub_isSchrodingerH2Solution_le`: Jahnke--Lubich `O(h³)` local and `O(t_n h²)` global error bounds for `V ∈ C_b⁴` and `H²` solutions.

**Sources**: [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I: Basic Theory*; [Jahnke & Lubich 2000](https://doi.org/10.1023/a:1022396519656), *Error Bounds for Exponential Operator Splittings*; [Strang 1968](https://doi.org/10.1137/0705041), *On the Construction and Comparison of Difference Schemes*


### Sharpness of `C_b⁴` Regularity for Schrödinger Strang Splitting

`PaperLib.NumericalAnalysis.TimeIntegration.SchrodingerStrangSharpness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SchrodingerStrangSharpness.lean) · 3 public theorems · 8 definitions · 754 lines

Establishes a quantitative sharpness counterexample on `E = ℝ` showing that `V ∈ C_b²(ℝ, ℝ; 1)` alone is strictly insufficient for an `O(h³)` local (or `O(t_n h²)` global) Strang splitting error bound on `H²`-bounded exact solutions of `i ∂_t ψ = -Δ ψ + V ψ`.

**Main declarations**

- `SchrodingerSplitting.hasBoundedDerivs_oscillatoryCos`: uniform `C_b²(ℝ, ℝ; 1)` bound for the oscillatory cosine family `V_ω(x) = ω⁻² cos(ω x)` (`ω ≥ 1`).
- `SchrodingerSplitting.exists_cb2_strangStep_quadratic_lower_bound`: universal `Ω(h²)` one-step Strang error lower bound at `h = 2π / ω²` on uniformly `H²`-bounded solutions.
- `SchrodingerSplitting.exists_cb2_strangStep_sub_exact_lower_bound`: failure of any uniform `C h³ C₀` one-step (and `C (n h) h² C₀` global) bound under `V ∈ C_b²(ℝ, ℝ; 1)`.

**Sources**: [Lubich 2008](https://doi.org/10.4171/067), *From Quantum to Classical Molecular Dynamics: Reduced Models and Numerical Analysis*; [Taylor 2011](https://doi.org/10.1007/978-1-4419-7055-8), *Partial Differential Equations I: Basic Theory*; [Jahnke & Lubich 2000](https://doi.org/10.1023/a:1022396519656), *Error Bounds for Exponential Operator Splittings*


### Secant Linearization, Oblique Projectors, and Piecewise Adjoint Integration by Parts

`PaperLib.NumericalAnalysis.TimeIntegration.SecantAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SecantAdjoint.lean) · 66 public theorems · 11 definitions · 959 lines

Banach- and Hilbert-space infrastructure for secant error representations and dual/adjoint time-stepping analysis: integral-averaged Fréchet secant operators in one and two state variables, compact-interval perturbation invertibility and dimension-free uniform secant approximation, non-orthogonal oblique projectors on real Hilbert spaces, space-time $L^2$ pairings with piecewise-$C^1$ integration by parts, continuous piecewise-linear nodal interpolation, and sharpness counterexamples.

**Main declarations**

- `NumericalAnalysis.secantPoint`, `NumericalAnalysis.secantFDeriv`, `NumericalAnalysis.secantFDerivFst`, `NumericalAnalysis.secantFDerivSnd`, `NumericalAnalysis.secantFDeriv_apply_sub`, `NumericalAnalysis.secantFDeriv_apply_sub_of_contDiff`, `NumericalAnalysis.secantFDerivFst_add_secantFDerivSnd_apply_sub`, `NumericalAnalysis.secantFDerivFst_add_secantFDerivSnd_apply_sub_of_contDiff`.
- `NumericalAnalysis.isUnit_adjoint_iff`, `NumericalAnalysis.adjoint_ringInverse`, `NumericalAnalysis.isUnit_clm_iff_det_ne_zero`, `NumericalAnalysis.exists_pos_isUnit_of_norm_sub_lt`, `NumericalAnalysis.exists_pos_forall_mem_Icc_isUnit_of_norm_sub_lt`, `NumericalAnalysis.exists_pos_forall_mem_Icc_norm_secantFDerivFst_and_secantFDerivSnd_sub_lt`, `NumericalAnalysis.exists_pos_forall_mem_Icc_norm_secantFDeriv_sub_lt`.
- `NumericalAnalysis.obliqueProjector`, `NumericalAnalysis.obliqueProjector_comp_right`, `NumericalAnalysis.comp_obliqueProjector_left`, `NumericalAnalysis.obliqueProjector_idem`, `NumericalAnalysis.adjoint_obliqueProjector`, `NumericalAnalysis.adjoint_comp_adjoint_obliqueProjector`, `NumericalAnalysis.inner_adjoint_obliqueProjector_apply`.
- `NumericalAnalysis.l2TimeInner`, `NumericalAnalysis.l2TimeInner_adjoint_apply`, `NumericalAnalysis.l2TimeInner_neg_deriv_left`, `NumericalAnalysis.l2TimeInner_neg_deriv_left_piecewise`, `NumericalAnalysis.uniformNode`, `NumericalAnalysis.piecewiseLinearInterp`, `NumericalAnalysis.piecewiseLinearInterp_apply_node`, `NumericalAnalysis.continuous_piecewiseLinearInterp`, `NumericalAnalysis.hasDerivAt_piecewiseLinearInterp_of_mem_Ioo`, `NumericalAnalysis.l2TimeInner_neg_deriv_sub_piecewiseLinearInterp`.
- `NumericalAnalysis.exists_nonlinear_secant_and_nonorthogonal_obliqueProjector`, `NumericalAnalysis.exists_piecewise_ibp_jump_counterexample`, `NumericalAnalysis.exists_obliqueProjector_singular_counterexample`.

**Sources**: Rudin 1991, *Functional Analysis*; [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Stewart 2011](https://doi.org/10.1137/100792093), *On the Numerical Analysis of Oblique Projectors*; [Afriat 1957](https://doi.org/10.1017/s0305004100032916), *Orthogonal and oblique projectors and the characteristics of pairs of vector spaces*


### Two-Stage Strong Stability Preserving Runge-Kutta Time Integration

`PaperLib.NumericalAnalysis.TimeIntegration.SecondOrderSSP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SecondOrderSSP.lean) · 6 public theorems · 2 definitions · 128 lines

Formalizes the two-stage second-order strong stability preserving Runge-Kutta (SSP-RK2 / Heun) time integrator on real vector spaces, establishing its Shu-Osher convex combination structure, convex invariant-set preservation under forward-Euler step-size conditions, and exact integration of time-affine right-hand sides (with the exact quadratic truncation residual of forward Euler).

**Main declarations**

- `NumericalAnalysis.TimeIntegration.forwardEulerStep`: single forward Euler step $y^n + \Delta t \, f(t^n, y^n)$.
- `NumericalAnalysis.TimeIntegration.sspRK2Step`: two-stage second-order SSP-RK2 step $y^{(1)} = y^n + \Delta t \, f(t^n, y^n)$, $y^{n+1} = \frac{1}{2} y^n + \frac{1}{2} y^{(1)} + \frac{1}{2} \Delta t \, f(t^n + \Delta t, y^{(1)})$.
- `NumericalAnalysis.TimeIntegration.sspRK2Step_eq_convex_comb`: Shu-Osher convex combination decomposition into two forward Euler steps.
- `NumericalAnalysis.TimeIntegration.sspRK2Step_invariant_convex`: preservation of convex invariant sets under the forward-Euler CFL condition.
- `NumericalAnalysis.TimeIntegration.sspRK2Step_affine_rhs`: exact integration of time-affine right-hand sides $f(t, y) = a + (t - t^n) \cdot b$.
- `NumericalAnalysis.TimeIntegration.forwardEulerStep_affine_rhs_residual`: exact quadratic residual of forward Euler on time-affine right-hand sides.

**Sources**: [Gottlieb, Ketcheson & Shu 2011](https://doi.org/10.1142/7498), *Strong Stability Preserving Runge-Kutta and Multistep Time Discretizations*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Shu & Osher 1988](https://doi.org/10.1016/0021-9991(88)90177-5), *Efficient implementation of essentially non-oscillatory shock-capturing schemes*; [Gottlieb, Shu & Tadmor 2001](https://doi.org/10.1137/s003614450036757x), *Strong Stability-Preserving High-Order Time Discretization Methods*


### Variable-Step Integrators and Selective Quenching Error Control

`PaperLib.NumericalAnalysis.TimeIntegration.SelectiveQuenching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SelectiveQuenching.lean) · 45 public theorems · 9 definitions · 964 lines

Variable-step one-step rollouts over arbitrary non-uniform meshes `xs : ℕ → ℝ`, discrete product-sum and exponential telescoping Grönwall global error bounds in terms of `gronwallEnvelope`, pre-step and post-step selective quenching multi-method rollouts on `X × X × X`, evaluation cost accounting comparing post-step and pre-step quenching, global error control under arbitrary threshold functionals (specialized to absolute `absQuench` and mixed `mixedQuench` criteria), inter-quench trajectory coincidence, and concrete exponential-growth separation witnesses on nontrivial real normed spaces.

**Main declarations**

- `NumericalAnalysis.varStepRollout`, `NumericalAnalysis.varStepRollout_uniform_eq_iterate`, `NumericalAnalysis.varStepRollout_shift`, `NumericalAnalysis.norm_varStepRollout_sub_le_geom`, `NumericalAnalysis.norm_varStepRollout_sub_le_exp`: variable-step rollout and discrete Grönwall global error bounds over non-uniform meshes.
- `NumericalAnalysis.preStepQuenchStep`, `NumericalAnalysis.preStepQuenchRollout`, `NumericalAnalysis.postStepQuenchStep`, `NumericalAnalysis.postStepQuenchRollout`, `NumericalAnalysis.postStepQuenchRollout_snd_snd`, `NumericalAnalysis.preStepQuenchRollout_snd_snd`, `NumericalAnalysis.postStepQuenchRollout_eq_ref_of_quench`, `NumericalAnalysis.postStepQuenchRollout_of_not_quench`, `NumericalAnalysis.postStepQuenchRollout_interQuench_eq`, `NumericalAnalysis.postStepQuenchRollout_interQuench_snd_fst_eq`: pre-step and post-step selective quenching multi-method rollouts, reference component invariance, and inter-quench evolution.
- `NumericalAnalysis.postStepEvalCount`, `NumericalAnalysis.preStepEvalCount`, `NumericalAnalysis.postStepEvalCount_le_preStepEvalCount`, `NumericalAnalysis.postStepEvalCount_lt_preStepEvalCount_of_exists_quench`: propagator evaluation count bounds showing strict savings of post-step over pre-step quenching whenever a quench fires.
- `NumericalAnalysis.norm_postStepQuenchRollout_sub_le_of_bound`, `NumericalAnalysis.norm_postStepQuenchRollout_snd_fst_sub_le_of_bound`, `NumericalAnalysis.absQuench`, `NumericalAnalysis.mixedQuench`, `NumericalAnalysis.norm_postStepQuenchRollout_absQuench_sub_le`, `NumericalAnalysis.norm_postStepQuenchRollout_absQuench_le`, `NumericalAnalysis.norm_postStepQuenchRollout_mixedQuench_sub_le`, `NumericalAnalysis.norm_postStepQuenchRollout_mixedQuench_le`: global error bounds for post-step selective quenching under general, absolute, and mixed error thresholds.
- `NumericalAnalysis.exists_unquenched_gt_and_postStepQuench_le`: nontrivial normed-space separation witness exhibiting exponential unquenched divergence alongside uniformly bounded post-step quenched iterates and strict evaluation-count savings.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Deuflhard & Bornemann 2002](https://doi.org/10.1007/978-0-387-21582-2), *Scientific Computing with Ordinary Differential Equations*; [Söderlind 2002](https://doi.org/10.1023/a:1021160023092), *Automatic Control and Adaptive Time-Stepping*


### Separable Symplectic Splitting Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.SeparableSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SeparableSplitting.lean) · 145 public theorems · 22 definitions · 1,012 lines

Canonical phase-space splitting integrators on product spaces `P × Q`: nonlinear drift and kick shears, multi-stage splitting schemes encoded via `List (R ⊕ R)`, substep concatenation, exact time-reversibility of palindromic schemes, classical leapfrog and Laskar–Robutel $\mathcal{SABA}$ / $\mathcal{SBAB}$ families (including $5$-point Gauss–Lobatto $\mathcal{SBAB}_4$), Fréchet symplecticity on inner-product phase spaces `E × E`, stage evaluation cost accounting, and non-vacuity separation witnesses.

**Main declarations**

- `SeparableSplitting.driftStep`, `SeparableSplitting.kickStep`, `SeparableSplitting.driftStep_driftStep`, `SeparableSplitting.kickStep_kickStep`, `SeparableSplitting.driftStep_neg_comp_driftStep`, `SeparableSplitting.kickStep_neg_comp_kickStep`.
- `SeparableSplitting.elemStage`, `SeparableSplitting.splittingStep`, `SeparableSplitting.substepConcatStep`, `SeparableSplitting.IsConsistentWeights`, `SeparableSplitting.IsTimeSymmetricWeights`, `SeparableSplitting.splittingStep_reverse_neg`, `SeparableSplitting.IsTimeSymmetricWeights.splittingStep_neg_self`, `SeparableSplitting.IsTimeSymmetricWeights.substepConcatStep_neg_self`.
- `SeparableSplitting.leapfrogDKDWeights`, `SeparableSplitting.leapfrogKDKWeights`, `SeparableSplitting.splittingStep_leapfrogDKD`, `SeparableSplitting.splittingStep_leapfrogKDK`, `SeparableSplitting.sabaStages`, `SeparableSplitting.sbabStages`, `SeparableSplitting.sbab4DriftList`, `SeparableSplitting.sbab4KickList`, `SeparableSplitting.sbab4Weights`, `SeparableSplitting.sbab4Weights_pos`, `SeparableSplitting.isConsistentWeights_sbab4Weights`, `SeparableSplitting.isTimeSymmetricWeights_sbab4Weights`.
- `SeparableSplitting.pairingSymplecticForm`, `SeparableSplitting.IsSymplecticLinear`, `SeparableSplitting.IsSymplecticFDerivAt`, `SeparableSplitting.isSymplecticFDerivAt_driftStep`, `SeparableSplitting.isSymplecticFDerivAt_kickStep`, `SeparableSplitting.isSymplecticFDerivAt_splittingStep`, `SeparableSplitting.isSymplecticFDerivAt_substepConcatStep`.
- `SeparableSplitting.driftCount`, `SeparableSplitting.kickCount`, `SeparableSplitting.stageEvalCost`, `SeparableSplitting.parallelSubstepCost`, `SeparableSplitting.correctorSubstepCost`, `SeparableSplitting.stageEvalCost_sbab4Weights`, `SeparableSplitting.parallelSubstepCost_sbab4Weights`, `SeparableSplitting.correctorSubstepCost_sbab4Weights`, `SeparableSplitting.not_isConsistentWeights_nil`, `SeparableSplitting.not_isTimeSymmetricWeights_lieTrotter`, `SeparableSplitting.not_isSymplecticLinear_scaleLeft`, `SeparableSplitting.not_isSymplecticFDerivAt_scaleLeft`, `SeparableSplitting.exists_splittingStep_lieTrotter_not_reversible`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Laskar & Robutel 2001](https://doi.org/10.1023/a:1012098603882), *High order symplectic integrators for perturbed Hamiltonian systems*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*; [McLachlan & Quispel 2002](https://doi.org/10.1017/s0962492902000053), *Splitting methods*


### Sheng–Suzuki Splitting Order Barrier and Yoshida–Forest Negative-Weight Analysis

`PaperLib.NumericalAnalysis.TimeIntegration.ShengSuzuki` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ShengSuzuki.lean) · 45 public theorems · 12 definitions · 1,248 lines

Multi-stage exponential operator splitting on `n × n` real matrices, exact `4 × 4` nilpotent test witnesses and third-order Taylor expansions, the Sheng–Suzuki staircase inequality, the universal Sheng–Suzuki splitting order-3 barrier for nonnegative splitting weights, and the Yoshida–Forest fourth-order composition weights together with their dissipative/parabolic positivity obstruction.

**Main declarations**

- `NumericalAnalysis.expSplitProduct`, `NumericalAnalysis.IsConsistentSplitWeights`, `NumericalAnalysis.cumLeft`, `NumericalAnalysis.cumPrev`: multi-stage exponential splitting product, first-order weight consistency, and cumulative partial sums.
- `NumericalAnalysis.nilpChainA`, `NumericalAnalysis.nilpStepB`, `NumericalAnalysis.nilpChainA_pow_three`, `NumericalAnalysis.nilpStepB_sq`, `NumericalAnalysis.nilpStepB_mul_nilpChainA`, `NumericalAnalysis.nilpChainA_sq_mul_nilpStepB_apply`, `NumericalAnalysis.exp_smul_nilpChainA_add_nilpStepB_apply`, `NumericalAnalysis.expSplitProduct_nilpChainA_nilpStepB_apply`, `NumericalAnalysis.expSplitProduct_nilpStepB_nilpChainA_apply`, `NumericalAnalysis.expSplitProduct_comm_of_commute`: exact `4 × 4` nilpotent test matrices and closed-form `(0, 3)` polynomial evaluations for exact and split propagators.
- `NumericalAnalysis.shengSuzuki_staircase_strict_gt`: Sheng–Suzuki staircase inequality `2 / 3 < ∑ j, b j * (cumLeft a j) ^ 2 + ∑ i, a i * (cumPrev b i) ^ 2` for nonnegative consistent splitting weights.
- `NumericalAnalysis.not_orderThree_entrywise_of_nonneg_splittingWeights`, `NumericalAnalysis.not_orderThree_of_nonneg_splittingWeights`: Sheng–Suzuki order-3 barrier for arbitrary nonnegative splitting weights in both entrywise and `L∞` matrix operator norms.
- `NumericalAnalysis.yoshidaForestW1`, `NumericalAnalysis.yoshidaForestW2`, `NumericalAnalysis.yoshidaForestA`, `NumericalAnalysis.yoshidaForestB`, `NumericalAnalysis.yoshidaForestW1_pos`, `NumericalAnalysis.yoshidaForestW2_neg`, `NumericalAnalysis.yoshidaForest_sum_eq_one`, `NumericalAnalysis.yoshidaForest_cube_sum_eq_zero`, `NumericalAnalysis.expSplitProduct_yoshidaForest_nilpChainA_nilpStepB_apply`, `NumericalAnalysis.expSplitProduct_yoshidaForest_nilpStepB_nilpChainA_apply`, `NumericalAnalysis.one_lt_exp_neg_mul_yoshidaForestW2`, `NumericalAnalysis.one_lt_norm_exp_yoshidaForestW2_dissipative`: Yoshida–Forest weights, cancellation of third-order defects on nilpotent witnesses, and backward-substep amplification in dissipative systems.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Sheng 1989](https://doi.org/10.1093/imanum/9.2.199), *Solving Linear Partial Differential Equations by Exponential Splitting*; [Suzuki 1991](https://doi.org/10.1063/1.529425), *General theory of fractal path integrals with applications to many-body theories and statistical physics*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*; [Forest & Ruth 1990](https://doi.org/10.1016/0167-2789(90)90019-l), *Fourth-order symplectic integration*


### Signature Matrices, Transversals, and Offset Duality for DAEs

`PaperLib.NumericalAnalysis.TimeIntegration.SignatureMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SignatureMatrix.lean) · 91 public theorems · 14 definitions · 930 lines

Combinatorial theory of signature matrices `S : Matrix ι ι (WithBot ℤ)` for square differential-algebraic equation (DAE) systems following Pryce's structural analysis (`Σ`-method). Entries lie in `WithBot ℤ`, where `⊥` represents `-∞` (structural absence of a variable from an equation) and finite entries represent highest derivative orders.

**Main declarations**

- Signature matrices & transversals: `NumericalAnalysis.IsNonnegSignature`, `NumericalAnalysis.transversalVal`, `NumericalAnalysis.IsFiniteTransversal`, `NumericalAnalysis.sigVal`, `NumericalAnalysis.IsHighestValTransversal`, `NumericalAnalysis.isFiniteTransversal_iff_transversalVal_ne_bot`, `NumericalAnalysis.sigVal_ne_bot_iff_exists_isFiniteTransversal`, `NumericalAnalysis.exists_isHighestValTransversal_of_sigVal_ne_bot`.
- Offset vectors & structural index: `NumericalAnalysis.IsFeasibleOffsets`, `NumericalAnalysis.IsNormalizedOffsets`, `NumericalAnalysis.normalizeOffsets`, `NumericalAnalysis.structuralIndex`, `NumericalAnalysis.IsTightOffsets`.
- Weak duality, complementary slackness & HVT criteria: `NumericalAnalysis.transversalVal_le_offsets`, `NumericalAnalysis.sigVal_le_offsets`, `NumericalAnalysis.transversalVal_eq_offsets_iff`, `NumericalAnalysis.isTightOffsets_and_isHighestValTransversal_iff`, `NumericalAnalysis.isHighestValTransversal_refl_of_diag_eq`, `NumericalAnalysis.isTightOffsets_of_diag_eq`, `NumericalAnalysis.sigVal_eq_sum_diag_of_lowerTriangular`, `NumericalAnalysis.sigVal_eq_sum_diag_of_upperTriangular`.
- Lattice closure, canonical offsets & row-differentiation signature shifts: `NumericalAnalysis.IsFeasibleOffsets.inf`, `NumericalAnalysis.IsFeasibleOffsets.sup`, `NumericalAnalysis.IsTightOffsets.inf`, `NumericalAnalysis.IsTightOffsets.sup`, `NumericalAnalysis.IsCanonicalOffsets`, `NumericalAnalysis.IsCanonicalOffsets.eq`, `NumericalAnalysis.IsCanonicalOffsets.isNormalizedOffsets`, `NumericalAnalysis.exists_isCanonicalOffsets_of_exists_isTightOffsets`, `NumericalAnalysis.diffRowSig`, `NumericalAnalysis.diffMultiSig`, `NumericalAnalysis.sigVal_diffRowSig`, `NumericalAnalysis.sigVal_diffMultiSig`.
- Concrete `Fin 2` witnesses: `NumericalAnalysis.daeIndexOneSig`, `NumericalAnalysis.isCanonicalOffsets_daeIndexOneSig`, `NumericalAnalysis.exists_signatureMatrix_witnesses`.

**Sources**: [Kunkel & Mehrmann 2006](https://doi.org/10.4171/017), *Differential-Algebraic Equations: Analysis and Numerical Solution*; [Brenan, Campbell & Petzold 1995](https://doi.org/10.1137/1.9781611971224), *Numerical Solution of Initial-Value Problems in Differential-Algebraic Equations*; [Pryce 2001](https://doi.org/10.1023/a:1021998624799), *A Simple Structural Analysis Method for DAEs*


### Sobolev Integral Peano Remainders for Time Discretizations

`PaperLib.NumericalAnalysis.TimeIntegration.SobolevTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SobolevTruncation.lean) · 11 public theorems · 0 definitions · 477 lines

Banach-valued integral Peano representations and $L^1$ truncation bounds on nonuniform temporal meshes for curves $g \colon \mathbb{R} \to F$ with integrable weak derivatives (`TauCeti.HasWeakLineDerivOn` in direction `1`): $W^{1,1}$ fundamental-theorem-of-calculus bounds, $W^{2,1}$ Backward Euler divided-difference and midpoint-average Peano bounds, $W^{3,1}$ Crank–Nicolson divided-difference Peano bounds, $W^{2,1}$ nonuniform two-step linear extrapolation bounds, and exact nonuniform mesh integral telescoping.

**Main declarations**

- `NumericalAnalysis.SobolevTruncation.sub_eq_intervalIntegral_of_hasWeakLineDerivOn`, `NumericalAnalysis.SobolevTruncation.norm_sub_le_setIntegral_of_hasWeakLineDerivOn`.
- `NumericalAnalysis.SobolevTruncation.diffQuot_sub_right_eq_peano`, `NumericalAnalysis.SobolevTruncation.norm_diffQuot_sub_right_le`.
- `NumericalAnalysis.SobolevTruncation.midpointAvg_sub_eval_eq_peano`, `NumericalAnalysis.SobolevTruncation.norm_midpointAvg_sub_eval_le`.
- `NumericalAnalysis.SobolevTruncation.diffQuot_sub_midpoint_eq_peano`, `NumericalAnalysis.SobolevTruncation.norm_diffQuot_sub_midpoint_le`.
- `NumericalAnalysis.SobolevTruncation.nonuniformExtrap_sub_midpoint_eq_peano`, `NumericalAnalysis.SobolevTruncation.norm_nonuniformExtrap_sub_midpoint_le`.
- `NumericalAnalysis.SobolevTruncation.sum_setIntegral_Ioo_mesh_eq`.

**Sources**: [Thomée 1997](https://doi.org/10.1007/978-3-662-03359-3), *Galerkin Finite Element Methods for Parabolic Problems*; [Evans 2010](https://doi.org/10.1090/gsm/019), *Partial Differential Equations*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*


### Tight Operator Frames and Block Operator Splittings on Direct-Sum Hilbert Spaces

`PaperLib.NumericalAnalysis.TimeIntegration.SolutionSplitting.FrameSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SolutionSplitting/FrameSplitting.lean) · 47 public theorems · 6 definitions · 965 lines

Tight-frame restriction and synthesis operators between a complete real Hilbert space `H` and an `ℓ²` finite direct sum `PiLp 2 Hα` of complete real Hilbert spaces `Hα α`, together with lifted block operators, block-diagonal operators, positivity and coercivity characterizations, sharp diagonal-dominance inequalities, and alternating lower/upper triangular block splittings.

**Main declarations**

- `PaperLib.NumericalAnalysis.SolutionSplitting.IsTightFrame`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTightFrame_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTightFrame_iff`, `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis`, `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis_apply`, `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis_adjoint_apply`: tight operator frames `∑ α, (R α).adjoint ∘L R α = 1` and the `ℓ²` synthesis operator `frameSynthesis R : PiLp 2 Hα →L[ℝ] H`.
- `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis_comp_adjoint`, `PaperLib.NumericalAnalysis.SolutionSplitting.inner_frameSynthesis_adjoint`, `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis_adjoint_norm`, `PaperLib.NumericalAnalysis.SolutionSplitting.norm_frameSynthesis_le_one`, `PaperLib.NumericalAnalysis.SolutionSplitting.norm_frameSynthesis_adjoint_le_one`, `PaperLib.NumericalAnalysis.SolutionSplitting.norm_restriction_le_one`, `PaperLib.NumericalAnalysis.SolutionSplitting.norm_restriction_adjoint_le_one`: coisometry, isometric analysis, and operator-norm bounds for tight operator frames.
- `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp_apply`, `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp_component`, `PaperLib.NumericalAnalysis.SolutionSplitting.inner_liftedBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp_isSymmetric`, `PaperLib.NumericalAnalysis.SolutionSplitting.nonneg_liftedBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp_hasDerivAt_adjoint`, `PaperLib.NumericalAnalysis.SolutionSplitting.diagBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.diagBlockOp_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.diagBlockOp_apply`, `PaperLib.NumericalAnalysis.SolutionSplitting.inner_diagBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.diagBlockOp_isSymmetric`, `PaperLib.NumericalAnalysis.SolutionSplitting.nonneg_diagBlockOp`: full lifted block operator, block-diagonal operator, symmetry/positivity preservation, and evolution-equation pullback under `(frameSynthesis R).adjoint`.
- `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis_injective_iff_adjoint_comp_eq_one`, `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis_injective_iff_isometry`, `PaperLib.NumericalAnalysis.SolutionSplitting.frameSynthesis_injective_iff_bounded_below`, `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp_strictPos_iff`, `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp_coercive_iff`: necessary and sufficient injectivity conditions for strict positivity and coercivity of the lifted block operator.
- `PaperLib.NumericalAnalysis.SolutionSplitting.liftedBlockOp_le_card_smul_diagBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.card_inv_smul_liftedBlockOp_le_diagBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.norm_diagBlockOp_adjoint_le`: sharp `Fintype.card ι` block-diagonal upper bound via the pairwise Lagrange identity and norm estimate on lifted states.
- `PaperLib.NumericalAnalysis.SolutionSplitting.lowerTriBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.lowerTriBlockOp_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.lowerTriBlockOp_apply`, `PaperLib.NumericalAnalysis.SolutionSplitting.upperTriBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.upperTriBlockOp_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.upperTriBlockOp_apply`, `PaperLib.NumericalAnalysis.SolutionSplitting.lowerTriBlockOp_add_upperTriBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.lowerTriBlockOp_adjoint`, `PaperLib.NumericalAnalysis.SolutionSplitting.upperTriBlockOp_adjoint`, `PaperLib.NumericalAnalysis.SolutionSplitting.lowerTriBlockOp_comp_upperTriBlockOp_isSymmetric`, `PaperLib.NumericalAnalysis.SolutionSplitting.nonneg_lowerTriBlockOp_comp_upperTriBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.two_mul_inner_lowerTriBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.two_mul_inner_upperTriBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting. norm_lowerTriBlockOp_comp_upperTriBlockOp_adjoint_le`: half-diagonal lower and upper triangular block splittings, mutual adjointness, positivity of the product, quadratic-form halving, and lifted product norm bound.
- `PaperLib.NumericalAnalysis.SolutionSplitting.isTightFrame_euclideanSpace_proj`, `PaperLib.NumericalAnalysis.SolutionSplitting.injective_frameSynthesis_euclideanSpace_proj`, `PaperLib.NumericalAnalysis.SolutionSplitting.exists_isTightFrame_redundant_sharp_finTwo`: canonical coordinate-projection tight frame and redundant tight-frame sharpness witness on `EuclideanSpace ℝ (Fin 2)`.

**Literature-linked results**

- *theorem, exact match* — Tight operator frames, restriction and synthesis operators between a real Hilbert space H and a finite ℓ² direct sum PiLp 2 Hα, and redundant frame witnesses. (16 declarations; Christensen 2016; Rudin 1991)
- *theorem, exact match* — Lifted block operators, block-diagonal positivity and coercivity, diagonal-dominance inequalities, and alternating lower/upper triangular block operator splittings. (31 declarations; Vabishchevich 2013; Vabishchevich 2011; Christensen 2016)

**Sources**: [Christensen 2016](https://doi.org/10.1007/978-3-319-25613-9), *An Introduction to Frames and Riesz Bases*; [Vabishchevich 2013](https://doi.org/10.1515/9783110321463), *Additive Operator-Difference Schemes: Splitting Schemes*; Rudin 1991, *Functional Analysis*; [Vabishchevich 2011](https://doi.org/10.1090/s0025-5718-2011-02492-0), *On a new class of additive (splitting) operator-difference schemes*


### Continuous Energy Estimates and Samarskii Two- and Three-Level Operator Schemes

`PaperLib.NumericalAnalysis.TimeIntegration.SolutionSplitting.OperatorSchemes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SolutionSplitting/OperatorSchemes.lean) · 29 public theorems · 8 definitions · 783 lines

Hilbert-space energy estimates, canonical operator-difference formulations, step solvability, and sharpness witnesses for two-level and three-level weighted time-stepping schemes.

**Main declarations**

- `PaperLib.NumericalAnalysis.SolutionSplitting.inner_self_continuous_cauchy_le`, `PaperLib.NumericalAnalysis.SolutionSplitting.inner_self_continuous_cauchy_le_of_continuousOn`: continuous Cauchy energy estimates on `[0, t]` for `v'(s) = φ s - A (v s)`.
- `PaperLib.NumericalAnalysis.SolutionSplitting.IsTwoLevelCanonicalStep`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelCanonicalStep_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelCanonicalStep_iff`, `PaperLib.NumericalAnalysis.SolutionSplitting.IsTwoLevelWeightedStep`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelWeightedStep_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelWeightedStep_iff`: two-level Samarskii canonical and weighted step predicates.
- `PaperLib.NumericalAnalysis.SolutionSplitting.twoLevelCanonical_step_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.twoLevelCanonical_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelCanonicalStep_of_weighted`, `PaperLib.NumericalAnalysis.SolutionSplitting.twoLevelWeighted_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.existsUnique_twoLevelWeighted_step`: two-level step and telescoping energy bounds, weighted-to-canonical reduction, and step solvability.
- `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelAvg`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelAvg_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelAvg_self`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelDiffQuot`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelDiffQuot_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelDiffQuot_self`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelDiffQuot_zero_step`, `PaperLib.NumericalAnalysis.SolutionSplitting.IsThreeLevelCanonicalStep`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelCanonicalStep_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelCanonicalStep_iff`, `PaperLib.NumericalAnalysis.SolutionSplitting.IsThreeLevelWeightedStep`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelWeightedStep_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelWeightedStep_iff`: three-level averages, difference quotients, and Samarskii canonical and weighted step predicates.
- `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelCanonical_step_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelCanonical_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelCanonicalStep_of_weighted`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelWeighted_canonical_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelWeighted_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.existsUnique_threeLevelWeighted_step_of_nonneg`, `PaperLib.NumericalAnalysis.SolutionSplitting.existsUnique_threeLevelWeighted_step`: three-level step and telescoping energy bounds, weighted-to-canonical reduction, and step solvability.
- `PaperLib.NumericalAnalysis.SolutionSplitting.exists_twoLevelWeighted_energy_growth_finTwo`, `PaperLib.NumericalAnalysis.SolutionSplitting.exists_threeLevelWeighted_energy_growth_finTwo`: concrete sharpness witnesses on `EuclideanSpace ℝ (Fin 2)` for `σ < 1 / 2` (two-level) and `σ < 1 / 4` (three-level).

**Literature-linked results**

- *theorem, exact match* — Continuous Cauchy energy estimates and Samarskii canonical two-level and three-level weighted operator-difference schemes, unconditional energy bounds, step solvability, and energy-growth sharpness witnesses. (29 declarations; Vabishchevich 2013; Vabishchevich 2011)

**Sources**: [Vabishchevich 2013](https://doi.org/10.1515/9783110321463), *Additive Operator-Difference Schemes: Splitting Schemes*; [Thomée 1997](https://doi.org/10.1007/978-3-662-03359-3), *Galerkin Finite Element Methods for Parabolic Problems*; [Vabishchevich 2011](https://doi.org/10.1090/s0025-5718-2011-02492-0), *On a new class of additive (splitting) operator-difference schemes*


### Diagonal and Alternating-Triangular Solution Splitting Schemes

`PaperLib.NumericalAnalysis.TimeIntegration.SolutionSplitting.SplitSchemes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SolutionSplitting/SplitSchemes.lean) · 39 public theorems · 6 definitions · 1,253 lines

Unconditional energy stability, canonical Samarskii reductions, block-decoupled and triangular step solvability, two- and three-level canonical error comparison bounds, and sharpness witnesses for solution-splitting time-stepping schemes on direct-sum Hilbert spaces `PiLp 2 Hα`.

**Main declarations**

- `PaperLib.NumericalAnalysis.SolutionSplitting.twoLevelCanonical_diff_step`, `PaperLib.NumericalAnalysis.SolutionSplitting.twoLevelCanonical_diff_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelCanonical_diff_step`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelCanonical_diff_energy_bound`: two-level and three-level canonical error-difference step identities and cumulative energy error estimates under matching forcing.
- `PaperLib.NumericalAnalysis.SolutionSplitting.IsTwoLevelDiagSplitStep`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelDiagSplitStep_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelDiagSplitStep_iff`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelDiagSplitStep_iff_canonical`, `PaperLib.NumericalAnalysis.SolutionSplitting.nonneg_twoLevelDiagRegularizer`, `PaperLib.NumericalAnalysis.SolutionSplitting.isTwoLevelDiagSplitStep_iff_forall_component`, `PaperLib.NumericalAnalysis.SolutionSplitting.isUnit_one_add_smul_diagBlock`, `PaperLib.NumericalAnalysis.SolutionSplitting.existsUnique_twoLevelDiagSplit_step`, `PaperLib.NumericalAnalysis.SolutionSplitting.twoLevelDiagSplit_step_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.twoLevelDiagSplit_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.twoLevelDiagSplit_synthesized_energy_bound`: two-level explicit-implicit block-diagonal solution splitting scheme, canonical reduction, componentwise decoupling, unique solvability, and unconditional stability for `(Fintype.card ι : ℝ) / 2 ≤ σ`.
- `PaperLib.NumericalAnalysis.SolutionSplitting.IsAltTriFactorizedStep`, `PaperLib.NumericalAnalysis.SolutionSplitting.isAltTriFactorizedStep_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isAltTriFactorizedStep_iff`, `PaperLib.NumericalAnalysis.SolutionSplitting.IsAltTriHalfStepSystem`, `PaperLib.NumericalAnalysis.SolutionSplitting.isAltTriHalfStepSystem_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isAltTriHalfStepSystem_iff`, `PaperLib.NumericalAnalysis.SolutionSplitting.isAltTriHalfStepSystem_iff_factorized`, `PaperLib.NumericalAnalysis.SolutionSplitting.isAltTriFactorizedStep_iff_exists_halfStep`, `PaperLib.NumericalAnalysis.SolutionSplitting.isAltTriFactorizedStep_iff_canonical`, `PaperLib.NumericalAnalysis.SolutionSplitting.nonneg_altTriRegularizer`, `PaperLib.NumericalAnalysis.SolutionSplitting.isUnit_one_add_half_smul_lowerTriBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.isUnit_one_add_half_smul_upperTriBlockOp`, `PaperLib.NumericalAnalysis.SolutionSplitting.existsUnique_altTriFactorized_step`, `PaperLib.NumericalAnalysis.SolutionSplitting.altTriFactorized_step_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.altTriFactorized_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.altTriFactorized_synthesized_energy_bound`: alternating-triangular factorized scheme, Peaceman–Rachford half-step equivalence, triangular factor invertibility, and parameter-free unconditional stability.
- `PaperLib.NumericalAnalysis.SolutionSplitting.IsThreeLevelDiagSplitStep`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelDiagSplitStep_def`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelDiagSplitStep_iff`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelDiagSplitStep_iff_canonical`, `PaperLib.NumericalAnalysis.SolutionSplitting.nonneg_threeLevelDiagRegularizer`, `PaperLib.NumericalAnalysis.SolutionSplitting.isThreeLevelDiagSplitStep_iff_forall_component`, `PaperLib.NumericalAnalysis.SolutionSplitting.existsUnique_threeLevelDiagSplit_step`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelDiagSplit_canonical_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelDiagSplit_energy_bound`, `PaperLib.NumericalAnalysis.SolutionSplitting.threeLevelDiagSplit_synthesized_energy_bound`: three-level explicit-implicit block-diagonal solution splitting scheme, canonical reduction, componentwise decoupling, unique solvability, and unconditional stability for `(Fintype.card ι : ℝ) / 4 ≤ σ`.
- `PaperLib.NumericalAnalysis.SolutionSplitting.exists_twoLevelDiagSplit_energy_growth`, `PaperLib.NumericalAnalysis.SolutionSplitting.exists_threeLevelDiagSplit_energy_growth`: concrete exponential instability witnesses on `Fin p` (`p ≥ 1`) for `σ < (p : ℝ) / 2` (two-level) and `σ < (p : ℝ) / 4` (three-level).

**Literature-linked results**

- *theorem, exact match* — Diagonal and alternating-triangular two- and three-level solution-splitting schemes on direct-sum Hilbert spaces, canonical Samarskii reductions, unconditional energy stability, error comparison bounds, and sharpness witnesses. (39 declarations; Vabishchevich 2013; Vabishchevich 2011)

**Sources**: [Vabishchevich 2013](https://doi.org/10.1515/9783110321463), *Additive Operator-Difference Schemes: Splitting Schemes*; [Thomée 1997](https://doi.org/10.1007/978-3-662-03359-3), *Galerkin Finite Element Methods for Parabolic Problems*; [Vabishchevich 2011](https://doi.org/10.1090/s0025-5718-2011-02492-0), *On a new class of additive (splitting) operator-difference schemes*


### Explicit Spectral Deferred Correction on Collocation Nodes

`PaperLib.NumericalAnalysis.TimeIntegration.SpectralDeferredCorrection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SpectralDeferredCorrection.lean) · 36 public theorems · 5 definitions · 829 lines

Subinterval spectral quadrature weights, subinterval Lebesgue constants, explicit forward-Euler spectral deferred correction (SDC) sweeps, Causley–Seal error-correction and Picard-defect recursions, Banach-space Lagrange quadrature perturbation and truncation bounds, and single-sweep and multi-sweep explicit SDC convergence estimates on general collocation nodes.

**Main declarations**

- `SpectralDeferredCorrection.scaledNode`: affine collocation node `t₀ + dt * τ n`.
- `SpectralDeferredCorrection.quadWeight`: subinterval spectral quadrature weight `∫ s in τ m.castSucc..τ m.succ, (Lagrange.basis Finset.univ τ n).eval s`.
- `SpectralDeferredCorrection.subintervalLebesgue`, `SpectralDeferredCorrection.maxSubintervalLebesgue`: subinterval integrated Lebesgue constant and its maximum across all `M` subintervals, with nonnegativity, weight-norm bounds, and `sum_quadWeight_eq_sub`.
- `SpectralDeferredCorrection.intervalIntegral_nodalReconstruct_scaledNode_eq_sum_quadWeight`: exact spectral quadrature evaluation of Banach-valued nodal Lagrange reconstructions on scaled subintervals.
- `SpectralDeferredCorrection.explicitSweep`: explicit forward-Euler SDC sweep on `Fin (M + 1)` with `explicitSweep_zero`, `explicitSweep_succ`, `explicitSweep_sub_prev_succ` (error-correction equivalence), and `explicitSweep_error_recursion` (Causley–Seal Picard error recursion).
- `SpectralDeferredCorrection.norm_intervalIntegral_nodalReconstruct_sub_le`, `SpectralDeferredCorrection.norm_intervalIntegral_nodalReconstruct_sub_exact_le`: Banach-space subinterval perturbation and `O(dt^{M+2})` smooth truncation bounds for spectral quadrature.
- `SpectralDeferredCorrection.causleySeal_linear_recurrence_le`, `SpectralDeferredCorrection.norm_explicitSweep_error_le`, `SpectralDeferredCorrection.norm_explicitSweep_iterate_error_le`, `SpectralDeferredCorrection.norm_explicitSweep_iterate_error_le_of_lt_one`: discrete linear recurrence bound and single-sweep and multi-sweep explicit SDC error estimates.
- `SpectralDeferredCorrection.quadWeight_trapezoidal_zero`, `SpectralDeferredCorrection.quadWeight_trapezoidal_one`, `SpectralDeferredCorrection.subintervalLebesgue_trapezoidal`, `SpectralDeferredCorrection.maxSubintervalLebesgue_trapezoidal`, `SpectralDeferredCorrection.explicitSweep_zero_field`, `SpectralDeferredCorrection.explicitSweep_trapezoidal_zero_field_one_ne_zero`, `SpectralDeferredCorrection.explicitSweep_trapezoidal_zero_field_zero`: nontrivial concrete witnesses on the 2-node Lobatto (trapezoidal) grid `![0, 1]`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Dutt, Greengard & Rokhlin 2000](https://doi.org/10.1023/a:1022338906936), *Spectral Deferred Correction Methods for Ordinary Differential Equations*; [Huang, Jia & Minion 2006](https://doi.org/10.1016/j.jcp.2005.10.004), *Accelerating the convergence of spectral deferred correction methods*; [Causley & Seal 2019](https://doi.org/10.2140/camcos.2019.14.33), *On the convergence of spectral deferred correction methods*


### Split Mixed-Precision Runge–Kutta Methods

`PaperLib.NumericalAnalysis.TimeIntegration.SplitRungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SplitRungeKutta.lean) · 79 public theorems · 10 definitions · 1,260 lines

Additive high- and low-precision splitting of Runge–Kutta Butcher matrices $A = A^{\mathrm{high}} + A^{\mathrm{low}}$ (`SplitButcherTableau`), module-level split stage equations, Banach contraction well-posedness (`splitStages`, `splitStep`), Grant-type $\mathcal{O}(\varepsilon h^2)$ perturbation bounds without differentiability of $f_{\mathrm{pert}} - f$, $\mathcal{O}(\varepsilon |h|^3)$ perturbation amplification under the quadrature-stage decoupling condition $b_i \, a^{\mathrm{low}}_{ij} = 0$, and concrete two-stage separation witnesses.

**Main declarations**

- `SplitButcherTableau`, `SplitButcherTableau.toButcherTableau`, `SplitButcherTableau.highRowSumNorm`, `SplitButcherTableau.lowRowSumNorm`, `SplitButcherTableau.rowSumNorm_toButcherTableau_le`: split Butcher tableau structure, combined classical Butcher tableau, componentwise $\ell^\infty$ row-sum norms, and triangle inequality.
- `SplitButcherTableau.splitStageMap`, `SplitButcherTableau.IsSplitStageSolution`, `SplitButcherTableau.splitStageMap_self`, `SplitButcherTableau.isSplitStageSolution_self_iff`: split stage fixed-point map over arbitrary real modules and agreement at $f_{\mathrm{pert}} = f$.
- `SplitButcherTableau.contractingWith_splitStageMap`, `SplitButcherTableau.splitStages`, `SplitButcherTableau.isSplitStageSolution_splitStages`, `SplitButcherTableau.eq_splitStages_of_isSplitStageSolution`, `SplitButcherTableau.existsUnique_isSplitStageSolution`, `SplitButcherTableau.splitStages_self`, `SplitButcherTableau.splitStep`, `SplitButcherTableau.splitStep_self`, `SplitButcherTableau.splitStep_eq_perturbedStep_of_highMatrix_eq_zero`: Banach-space contraction solvability and consistency with `ButcherTableau.rkStep` and `ButcherTableau.perturbedStep`.
- `SplitButcherTableau.norm_isSplitStageSolution_sub_le`, `SplitButcherTableau.norm_stageOut_isSplitStageSolution_sub_le`, `SplitButcherTableau.norm_splitStages_sub_stages_le`, `SplitButcherTableau.norm_splitStep_sub_rkStep_le`, `SplitButcherTableau.norm_splitStep_local_error_le`: general Grant-type $\mathcal{O}(\varepsilon h^2)$ perturbation and $\mathcal{O}(|h|^{p+1}) + \mathcal{O}(\varepsilon h^2)$ local truncation error estimates.
- `SplitButcherTableau.norm_isSplitStageSolution_apply_sub_le_of_weight_ne_zero`, `SplitButcherTableau.norm_stageOut_isSplitStageSolution_sub_le_order_three`, `SplitButcherTableau.norm_splitStages_apply_sub_le_of_weight_ne_zero`, `SplitButcherTableau.norm_splitStep_sub_rkStep_order_three_le`, `SplitButcherTableau.norm_splitStep_local_error_order_three_le`: $\mathcal{O}(\varepsilon h^2)$ weighted-stage bound and $\mathcal{O}(\varepsilon |h|^3)$ step perturbation and local truncation error estimates under $b_i \, a^{\mathrm{low}}_{ij} = 0$.
- `decoupledMidpointSplitTableau`, `decoupledMidpointSplitTableau_decoupled`, `norm_decoupledMidpointSplitTableau_splitStep_sub_rkStep_le`, `decoupledMidpointSplitTableau_splitStep_sub_rkStep_cubic_witness`, `coupledMidpointSplitTableau`, `not_coupledMidpointSplitTableau_decoupled`, `exists_coupledMidpointSplitTableau_quadratic_lower_bound`, `exists_splitStep_decoupled_vs_coupled_witness`: concrete two-stage positive (cubic) and negative (strictly quadratic) witnesses.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Higham 2002](https://doi.org/10.1137/1.9780898718027), *Accuracy and Stability of Numerical Algorithms*; [Grant 2022](https://doi.org/10.1007/s10915-022-01801-2), *Perturbed Runge–Kutta Methods for Mixed Precision Applications*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Zero-to-Node Split Spectral Deferred Correction and Preconditioners

`PaperLib.NumericalAnalysis.TimeIntegration.SplitSDC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SplitSDC.lean) · 116 public theorems · 16 definitions · 1,352 lines

Flags: 2 formalization caveats

Right-endpoint Legendre–Gauss–Radau quadrature on `[0, 1]` and unified classical collocation Butcher tableaus (`gaussCollocation`, `radauRightCollocation`, `lobattoCollocation`), zero-to-node preconditioned Richardson spectral deferred correction (SDC) and its lower-triangular Gauss–Seidel nodal equivalence, fast-wave slow-wave (FWSW) `(Q_Δ^imp, Q_Δ^exp)` split SDC with unconditional matrix-level consistency, strict-lower slow-matrix necessity, and unique forward-substitution solvability, together with standard SDC preconditioners (`IE`, `EE`, Weiser `LU`, `MIN-SR-NS`, `MIN-SR-FLEX`) and their exact nilpotent iteration properties.

**Main declarations**

- `Quadrature.gaussRadauRightUnitNodes`, `Quadrature.gaussRadauRightUnitRule`, `Quadrature.strictMono_gaussRadauRightUnitNodes`, `Quadrature.injective_gaussRadauRightUnitNodes`, `Quadrature.gaussRadauRightUnitNodes_mem_Ioc`, `Quadrature.gaussRadauRightUnitNodes_last`, `Quadrature.isExactOfDegree_gaussRadauRightUnitRule`, `Quadrature.gaussRadauRightUnitRule_eq_interpolatoryUnitRule`, `Quadrature.isPositive_gaussRadauRightUnitRule`, `Quadrature.weightNorm_gaussRadauRightUnitRule`, `Quadrature.gaussLegendreUnitNodes_last_lt_one`, `Quadrature.gaussLegendreUnitNodes_last_ne_one`: right-endpoint Gauss–Radau quadrature on `[0, 1]` and endpoint separation from Gauss–Legendre nodes.
- `ButcherTableau.radauRightCollocation`, `ButcherTableau.lobattoCollocation`, `ButcherTableau.radauRightCollocation_hasStageOrder`, `ButcherTableau.radauRightCollocation_hasQuadratureOrder`, `ButcherTableau.radauRightCollocation_isStifflyAccurate`, `ButcherTableau.radauRightCollocation_zero_eq_backwardEuler`, `ButcherTableau.lobattoCollocation_hasStageOrder`, `ButcherTableau.lobattoCollocation_hasQuadratureOrder`, `ButcherTableau.lobattoCollocation_isStifflyAccurate`, `ButcherTableau.not_gaussCollocation_zero_isStifflyAccurate`: unified stage order, quadrature order, and stiff accuracy of Gauss–Radau and Gauss–Lobatto collocation tableaus.
- `SpectralDeferredCorrection.IsCollocationSol`, `SpectralDeferredCorrection.richardsonSweep`, `SpectralDeferredCorrection.richardsonSweep_eq`, `SpectralDeferredCorrection.richardsonSweep_eq_self_iff`, `SpectralDeferredCorrection.preconditionedRichardson_iff`, `SpectralDeferredCorrection.preconditionedSweep_nodal_iff`, `SpectralDeferredCorrection.preconditionedSweep_explicit_iff`: zero-to-node collocation equations, preconditioned Richardson cancellation, and Gauss–Seidel nodal equivalence.
- `SpectralDeferredCorrection.IsSplitMatrixSweep`, `SpectralDeferredCorrection.isSplitMatrixSweep_self_iff`, `SpectralDeferredCorrection.IsFWSWNodalSweep`, `SpectralDeferredCorrection.isFWSWNodalSweep_iff_isSplitMatrixSweep`, `SpectralDeferredCorrection.isFWSWNodalSweep_self_iff_isCollocationSol`, `SpectralDeferredCorrection.isFWSWNodalSweep_self_iff_of_lower`, `SpectralDeferredCorrection.not_isFWSWNodalSweep_self_of_isCollocationSol`, `SpectralDeferredCorrection.fwswNodalSweep`, `SpectralDeferredCorrection.isFWSWNodalSweep_fwswNodalSweep`, `SpectralDeferredCorrection.isFWSWNodalSweep_iff_eq_fwswNodalSweep`, `SpectralDeferredCorrection.existsUnique_isFWSWNodalSweep`, `SpectralDeferredCorrection.collocationReadout`: general `(Q_Δ^imp, Q_Δ^exp)` split and FWSW nodal SDC sweeps, slow-diagonal stationary obstruction, and unique forward solvability.
- `SpectralDeferredCorrection.qDeltaIE`, `SpectralDeferredCorrection.sum_qDeltaIE`, `SpectralDeferredCorrection.qDeltaEE`, `SpectralDeferredCorrection.pow_qDeltaEE_eq_zero`, `SpectralDeferredCorrection.sum_qDeltaEE_of_pos`, `SpectralDeferredCorrection.IsWeiserLU`, `SpectralDeferredCorrection.qDeltaLU`, `SpectralDeferredCorrection.IsWeiserLU.pow_one_sub_inv_mul_eq_zero`, `SpectralDeferredCorrection.exists_isWeiserLU_radauRightCollocation_one`, `SpectralDeferredCorrection.not_isUnit_of_isWeiserLU_lobattoCollocation`, `SpectralDeferredCorrection.qDeltaMinSRNS`, `SpectralDeferredCorrection.collocation_matrix_sub_qDeltaMinSRNS_fin_one`, `SpectralDeferredCorrection.sq_collocation_matrix_sub_qDeltaMinSRNS_fin_two`, `SpectralDeferredCorrection.qDeltaMinSRFlex`, `SpectralDeferredCorrection.diagonal_inv_mul_collocation_mulVec_vandermonde`, `SpectralDeferredCorrection.prod_one_sub_qDeltaMinSRFlex_inv_mul_collocation`: Euler, Weiser transpose-LU, and Čaklović–Lunet–Götschel–Ruprecht minimal-spectral-radius preconditioners and their non-stiff and stiff-limit nilpotency theorems.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Ascher & Petzold 1998](https://doi.org/10.1137/1.9781611971392), *Computer Methods for Ordinary Differential Equations and Differential-Algebraic Equations*; [Dutt, Greengard & Rokhlin 2000](https://doi.org/10.1023/a:1022338906936), *Spectral Deferred Correction Methods for Ordinary Differential Equations*; [Minion 2003](https://doi.org/10.4310/cms.2003.v1.n3.a6), *Semi-implicit spectral deferred correction methods for ordinary differential equations*; [Huang, Jia & Minion 2006](https://doi.org/10.1016/j.jcp.2005.10.004), *Accelerating the convergence of spectral deferred correction methods*; [Ruprecht & Speck 2016](https://doi.org/10.1137/16m1060078), *Spectral Deferred Corrections with Fast-wave Slow-wave Splitting*


### Symmetric Adjoint Tableaus and Inner/Outer Theta-Methods

`PaperLib.NumericalAnalysis.TimeIntegration.SymmetricAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymmetricAdjoint.lean) · 54 public theorems · 4 definitions · 676 lines

Symmetric adjoint Runge–Kutta tableaus $T^\dagger = (\mathbf{1} b^\top - A, b, \mathbf{1} - c)$ and stage-reversed reflections, exact step-reversal invariance, determinant formula for linear stability functions, imaginary-axis unitary cancellation, and inner/outer $\theta$-methods with exact $A$/$L$-stability characterizations.

**Main declarations**

- `ButcherTableau.symmAdjoint`, `ButcherTableau.reflectedAdjoint`: symmetric adjoint $(\mathbf{1} b^\top - A, b, \mathbf{1} - c)$ and stage-reversed symmetric adjoint.
- `ButcherTableau.isStageSolution_symmAdjoint_neg_iff`, `ButcherTableau.stageOut_symmAdjoint_neg_eq`, `ButcherTableau.isStageSolution_reflectedAdjoint_neg_iff`, `ButcherTableau.stageOut_reflectedAdjoint_neg_eq`: exact step-reversal identities $\Phi_h \circ \Phi_{-h}^* = \mathrm{id}$.
- `ButcherTableau.stabilityFunction_eq_det_symmAdjoint_div`, `ButcherTableau.symmAdjoint_stabilityFunction_eq_inv`, `ButcherTableau.stabilityFunction_mul_conj_symmAdjoint_imag`, `ButcherTableau.det_stabilityPencil_reflectedAdjoint`, `ButcherTableau.stabilityFunction_reflectedAdjoint`: determinant formula $R_T(z) = \det(I_s + z A^\dagger) / \det(I_s - z A)$, reciprocity $R_{T^\dagger}(z) = R_T(-z)^{-1}$, and imaginary-axis unitary cancellation $R_T(iy)\,\overline{R_{T^\dagger}(iy)} = 1$.
- `ButcherTableau.innerThetaTableau`, `ButcherTableau.outerThetaTableau`, `ButcherTableau.innerThetaTableau_isAStable_iff`, `ButcherTableau.innerThetaTableau_isLStable_iff`, `ButcherTableau.outerThetaTableau_isAStable_iff`, `ButcherTableau.outerThetaTableau_isLStable_iff`, `ButcherTableau.not_outerThetaTableau_half_isSymplecticTableau`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*


### Symmetric Gauss–Legendre Collocation and Forward–Backward Reversibility

`PaperLib.NumericalAnalysis.TimeIntegration.SymmetricCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymmetricCollocation.lean) · 38 public theorems · 9 definitions · 658 lines

Reflection symmetry of shifted Legendre polynomials, Gauss–Legendre unit nodes, Lagrange basis polynomials, and Gauss–Legendre collocation Butcher tableaus under stage reversal `Fin.rev`; reflection-symmetric and backward collocation tableaus; forward and backward collocation steps on real normed and Banach spaces; exact forward–backward reversibility; Banach contraction solvability; and single-cell stage and superconvergent endpoint error bounds (standard Lean axioms).

**Public declarations** (extracted from source; the module docstring lists none)

`shiftedLegendreReal_eval_one_sub`, `gaussLegendreUnitNodes_rev_eq`, `lagrangeBasis_gaussLegendreUnitNodes_eval_one_sub`, `gaussCollocation_weights_rev`, `gaussCollocation_matrix_add_rev`, `IsReflectionSymmetric`, `gaussCollocation_isReflectionSymmetric`, `implicitMidpointTableau_isReflectionSymmetric`, `gaussLegendreTwoTableau_isReflectionSymmetric`, `gaussCollocation_one_eq_gaussLegendreTwoTableau`, `half_le_rowSumNorm_gaussCollocation`, `backwardCollocation`, `rowSumNorm_backwardCollocation`, `cellQuadNode`, `cellQuadNode_rev`, `IsForwardCollocationStep`, `IsBackwardCollocationStep`, `isForwardCollocationStep_iff_stageSolutionNonauto`, `isForwardCollocationStep_iff_isBackwardCollocationStep`, `isForwardCollocationStep_iff_isBackwardCollocationStep_of_isReflectionSymmetric`, `isBackwardCollocationStep_iff_stageSolutionNonauto`, `forwardCollocationStages`, `forwardCollocationRight`, `isForwardCollocationStep_forwardCollocation`, `eq_forwardCollocation_of_isForwardCollocationStep`, `existsUnique_isForwardCollocationStep`, `backwardCollocationStages`, `backwardCollocationLeft`, `isBackwardCollocationStep_backwardCollocation`, `eq_backwardCollocation_of_isBackwardCollocationStep`, `existsUnique_isBackwardCollocationStep`, `norm_forwardCollocation_stage_sub_exact_le`, `norm_forwardCollocation_right_sub_exact_le`, `norm_backwardCollocation_stage_sub_exact_le`, `norm_backwardCollocation_left_sub_exact_le`

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Butcher 1964](https://doi.org/10.1090/s0025-5718-1964-0159424-9), *Implicit Runge-Kutta Processes*


### Analytic Order of One-Step Integrators and Symmetric Composition

`PaperLib.NumericalAnalysis.TimeIntegration.SymmetricComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymmetricComposition.lean) · 23 public theorems · 7 definitions · 1,256 lines

Analytic local truncation order for smooth one-step numerical integrators on real normed spaces, Taylor-jet vanishing equivalences, vanishing-jet Lipschitz increment bounds, the even-order boost for time-symmetric integrators, the Yoshida–Suzuki multi-stage symmetric order-raising theorem (including Yoshida's 3-stage jump, Suzuki's 5-stage jump, and iterated Yoshida compositions of arbitrary even order), and spatial Fréchet derivative order preservation.

**Main declarations**

- `SymmetricComposition.HasSmoothLocalOrder`, `SymmetricComposition.hasSmoothLocalOrder_def`, `SymmetricComposition.hasSmoothLocalOrder_iff`, `SymmetricComposition.HasSmoothLocalOrderFor`, `SymmetricComposition.hasSmoothLocalOrderFor_def`, `SymmetricComposition.hasSmoothLocalOrderFor_iff`, `SymmetricComposition.HasSmoothLocalOrder.of_le`, `SymmetricComposition.HasSmoothLocalOrderFor.isBigO_shift`: smooth local truncation order of a one-step integrator along local $C^\infty$ ODE trajectories.
- `SymmetricComposition.iteratedDeriv_eq_zero_of_isBigO`, `SymmetricComposition.isBigO_of_iteratedDeriv_eq_zero`, `SymmetricComposition.exists_norm_sub_increment_le`: Taylor derivative vanishing characterization of $\mathcal{O}(h^{m + 1})$ remainder and vanishing-jet spatial Lipschitz increment estimate for identity-anchored smooth step maps.
- `SymmetricComposition.HasSmoothLocalOrderFor.even_order_of_symmetric`: time-symmetric integrators ($\Phi_{-h} \circ \Phi_h = \mathrm{id}$) of smooth local order $2n + 1$ automatically attain smooth local order $2n + 2$.
- `SymmetricComposition.composeStep`, `SymmetricComposition.composeStep_def`, `SymmetricComposition.composeStep_nil`, `SymmetricComposition.composeStep_cons`, `SymmetricComposition.composeStep_zero`, `SymmetricComposition.composeStep_neg_self_of_reverse_eq`, `SymmetricComposition.IsYoshidaSuzukiWeights`, `SymmetricComposition.isYoshidaSuzukiWeights_def`, `SymmetricComposition.isYoshidaSuzukiWeights_iff`, `SymmetricComposition.HasSmoothLocalOrderFor.composeStep_of_yoshidaSuzuki`, `SymmetricComposition.yoshidaTripleWeights`, `SymmetricComposition.isYoshidaSuzukiWeights_yoshidaTripleWeights`, `SymmetricComposition.suzukiFiveWeights`, `SymmetricComposition.isYoshidaSuzukiWeights_suzukiFiveWeights`, `SymmetricComposition.iteratedYoshidaWeights`, `SymmetricComposition.HasSmoothLocalOrderFor.composeStep_iteratedYoshidaWeights`: multi-stage palindromic composition integrators and Yoshida–Suzuki order-raising from $2n$ to $2n + 2$.
- `SymmetricComposition.isBigO_fderiv_of_isBigO_smooth`: preservation of $\mathcal{O}(h^{p + 1})$ order under spatial Fréchet differentiation for jointly $C^\infty$ maps.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*; [Suzuki 1991](https://doi.org/10.1063/1.529425), *General theory of fractal path integrals with applications to many-body theories and statistical physics*; [McLachlan 1995](https://doi.org/10.1137/0916010), *On the Numerical Integration of Ordinary Differential Equations by Symmetric Composition Methods*


### Adjoint and Symmetric One-Step Flows and Logarithmic Divided Differences

`PaperLib.NumericalAnalysis.TimeIntegration.SymmetricFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymmetricFlow.lean) · 60 public theorems · 11 definitions · 1,312 lines

Flags: 2 formalization caveats

Local adjointness, time-reversal symmetry, swap-symmetric implicit step relations, the Hairer–Lubich–Wanner even-order theorem for symmetric one-step numerical flows on real normed spaces, scalar Padé-$(1, 1)$ trapezoidal and Forward Euler sharpness witnesses, and the logarithmic divided-difference kernel for entropy- and positivity-preserving discretizations.

**Main declarations**

- `NumericalAnalysis.IsAdjointOneStepOn`, `NumericalAnalysis.IsSymmetricOneStepOn`, `NumericalAnalysis.IsSymmetricStepRel`, `NumericalAnalysis.IsSwapSymmetricOneStep`, `NumericalAnalysis.IsOfOrderOn`, `NumericalAnalysis.IsExactOrderOn`: local adjoint pairs, time-symmetric one-step numerical flows, time-reversal symmetric step relations, swap-symmetric discrete vector fields, and local/exact order of accuracy on open state sets.
- `NumericalAnalysis.IsSwapSymmetricOneStep.isSymmetricStepRel_oneStepEq`, `NumericalAnalysis.isSymmetricOneStepOn_of_locallyUnique_oneStep`: relational step symmetry and local flow symmetry from swap-symmetric implicit one-step discretizations.
- `NumericalAnalysis.IsSymmetricOneStepOn.isOfOrderOn_succ_of_odd`, `NumericalAnalysis.IsSymmetricOneStepOn.isOfOrderOn_two_of_one`, `NumericalAnalysis.IsSymmetricOneStepOn.even_of_isExactOrderOn`: Hairer–Lubich–Wanner even-order promotion for jointly $C^{p+2}$ locally time-symmetric one-step flows on real normed spaces.
- `NumericalAnalysis.expLinearFlow`, `NumericalAnalysis.trapezoidalLinearStep`, `NumericalAnalysis.eulerLinearStep`, `NumericalAnalysis.isExactOrderOn_trapezoidalLinearStep_two`, `NumericalAnalysis.not_isSymmetricOneStepOn_eulerLinearStep`, `NumericalAnalysis.isExactOrderOn_eulerLinearStep_one`: scalar benchmark witnesses contrasting even exact order of symmetric Padé-$(1, 1)$ steps with odd exact order of asymmetric Forward Euler steps.
- `NumericalAnalysis.logDivDiff`, `NumericalAnalysis.logDivDiff_pos`, `NumericalAnalysis.min_le_logDivDiff`, `NumericalAnalysis.logDivDiff_le_max`, `NumericalAnalysis.abs_logDivDiff_sub_one_le`, `NumericalAnalysis.continuousOn_logDivDiff`, `NumericalAnalysis.sub_mul_inv_mul_logDivDiff_div`, `NumericalAnalysis.inv_mul_logDivDiff_div_comm`, `NumericalAnalysis.complex_inv_mul_div_sub_one_ne_of_exp_eq_neg_one`: logarithmic divided-difference kernel, reciprocal sandwich and consistency bounds, telescoping identity, reciprocal swap symmetry, and opposite-sign complex obstruction.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*


### Symmetric One-Step Methods, Adjoints, and Even-Order Theorem

`PaperLib.NumericalAnalysis.TimeIntegration.SymmetricMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymmetricMethod.lean) · 62 public theorems · 9 definitions · 1,404 lines

Implicit one-step relations, relational and functional adjoints, symmetric one-step methods, the Hairer–Lubich–Wanner even-order theorem for symmetric methods, smooth `ContDiff` specializations, second-order global convergence via `RungeKutta.norm_iterate_sub_flowOfLipschitz_le_gronwallEnvelope`, and non-vacuity and sharpness witnesses on the linear exponential ODE `y' = y`.

**Main declarations**

- `NumericalAnalysis.StepRelation`, `NumericalAnalysis.adjointStepRel`, `NumericalAnalysis.IsSymmetricStepRelation`, `NumericalAnalysis.isSymmetricStepRelation_iff_adjointStepRel_eq`, `NumericalAnalysis.isSymmetricStepRelation_of_residual_eq`, `NumericalAnalysis.isSymmetricStepRelation_of_residual_neg`.
- `NumericalAnalysis.IsAdjointMethod`, `NumericalAnalysis.IsSymmetricMethod`, `NumericalAnalysis.IsGlobalAdjointMethod`, `NumericalAnalysis.IsGlobalSymmetricMethod`, `NumericalAnalysis.isSymmetricMethod_iff_isAdjointMethod_self`, `NumericalAnalysis.isGlobalAdjointMethod_comp`, `NumericalAnalysis.isGlobalSymmetricMethod_comp_adjoint_left`, `NumericalAnalysis.isAdjointMethod_of_stepRel`, `NumericalAnalysis.isSymmetricMethod_of_isSymmetricStepRelation`, `NumericalAnalysis.isGlobalSymmetricMethod_of_isSymmetricStepRelation`, `NumericalAnalysis.exists_pos_isSymmetricMethod_of_isSymmetricStepRelation`.
- `NumericalAnalysis.even_order_of_isSymmetricMethod`, `NumericalAnalysis.isLittleO_localTruncationDefect_of_isSymmetricMethod`, `NumericalAnalysis.even_order_of_isSymmetricMethod_increment`, `NumericalAnalysis.even_order_of_isSymmetricMethod_of_hasLipschitzIncrement`.
- `NumericalAnalysis.exists_lipschitz_increment_of_contDiffAt`, `NumericalAnalysis.hasLocalOrder_even_of_contDiffAt_isSymmetricMethod`, `NumericalAnalysis.hasLocalOrder_even_of_contDiff_isSymmetricMethod`, `NumericalAnalysis.order_two_of_isSymmetricMethod_order_one`, `NumericalAnalysis.order_two_of_contDiff_isSymmetricMethod_order_one`.
- `NumericalAnalysis.norm_iterate_sub_flowOfLipschitz_le_of_isSymmetricMethod`, `NumericalAnalysis.exists_global_order_two_of_isSymmetricMethod`.
- `NumericalAnalysis.cayleyStep`, `NumericalAnalysis.linearExpStepRel`, `NumericalAnalysis.isSymmetricMethod_cayleyStep`, `NumericalAnalysis.cayleyStep_local_order_three`, `NumericalAnalysis.cayleyStep_global_order_two`, `NumericalAnalysis.cayleyStep_third_deriv_ne_zero`, `NumericalAnalysis.forwardEulerStep_id_consistent_order_one`, `NumericalAnalysis.not_isSymmetricMethod_forwardEulerStep_id`, `NumericalAnalysis.forwardEulerStep_id_second_deriv_ne_zero`, `NumericalAnalysis.forwardEulerStep_id_not_local_order_three`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*


### Symmetric One-Step Integrators: Order Two and Local Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.SymmetricStepOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymmetricStepOrder.lean) · 27 public theorems · 2 definitions · 965 lines

Signed-step Taylor remainder bounds on closed intervals, `C^3` regularity and derivative jets for autonomous ODE trajectories of `C^2` vector fields, Hairer–Lubich–Wanner's theorem that locally time-symmetric consistent one-step methods automatically attain second order (Hairer–Lubich–Wanner, *Geometric Numerical Integration*, Theorem II.3.2), local closed-ball discrete Grönwall global convergence, and canonical linear-ODE examples on normed spaces.

**Main declarations**

- **Signed-step Taylor remainders & `C^3` ODE trajectories**: `NumericalAnalysis.norm_sub_taylorSum_Icc_le`, `NumericalAnalysis.norm_sub_taylor_one_le`, `NumericalAnalysis.norm_sub_taylor_two_le`, `NumericalAnalysis.odeSecondCoeff`, `NumericalAnalysis.odeSecondCoeff_def`, `NumericalAnalysis.odeSecondCoeff_apply`, `NumericalAnalysis.contDiffOn_odeSecondCoeff`, `NumericalAnalysis.contDiffOn_odeSolution_two`, `NumericalAnalysis.contDiffOn_odeSolution_three`, `NumericalAnalysis.iteratedDerivWithin_one_odeSolution`, `NumericalAnalysis.iteratedDerivWithin_two_odeSolution`, `NumericalAnalysis.iteratedDerivWithin_three_odeSolution`, `NumericalAnalysis.norm_ode_sub_le`, `NumericalAnalysis.norm_ode_sub_taylor_one_le`, `NumericalAnalysis.norm_ode_sub_taylor_two_le`.
- **Hairer–Lubich–Wanner symmetric order-2 theorem**: `NumericalAnalysis.symmetric_secondOrder_error_coeff_eq_zero`, `NumericalAnalysis.symmetric_secondOrder_coeff_eq_half_odeSecondCoeff`, `NumericalAnalysis.norm_sub_ode_le_cubic_of_symmetric`.
- **Local closed-ball discrete Grönwall global convergence**: `NumericalAnalysis.gronwallEnvelope_mono_right`, `NumericalAnalysis.norm_iterate_closedBall_sub_le`, `NumericalAnalysis.norm_iterate_three_quarter_closedBall_sub_le`.
- **Canonical linear-ODE examples**: `NumericalAnalysis.implicitMidpointLinearStep`, `NumericalAnalysis.implicitMidpointLinearStep_def`, `NumericalAnalysis.implicitMidpointLinearStep_apply`, `NumericalAnalysis.implicitMidpointLinearStep_local_symm`, `NumericalAnalysis.norm_implicitMidpointLinearStep_sub_exp_le`, `NumericalAnalysis.exists_implicitMidpointLinearStep_witness`, `NumericalAnalysis.norm_implicitMidpointScalar_sub_exp_le`, `NumericalAnalysis.not_isTimeSymmetric_forwardEulerLinear`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*


### Symplectic Collocation, Time-Reversibility, $\mu$-Parametrization, and Alekseev–Gröbner Order

`PaperLib.NumericalAnalysis.TimeIntegration.SymplecticCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymplecticCollocation.lean) · 40 public theorems · 4 definitions · 1,025 lines

Structural geometric-integration theory for symmetric and symplectic Runge–Kutta collocation methods:

1. **Symmetric nodes & time-reversible tableaus**: reflection symmetry of shifted Legendre polynomials and `Quadrature.gaussLegendreUnitNodes` under `Fin.rev`, symmetry of Lagrange basis polynomials under `τ ↦ 1 - τ`, `ButcherTableau.IsSymmetricTableau`, symmetry of symmetric-node collocation and `gaussCollocation`, non-autonomous and autonomous backward-step reversibility, and Banach-contraction step inversion `T.rkStep (-h) (T.rkStep h y₀) = y₀`.
2. **Symplecticity of $(2M + 1)$-exact collocation & explicit barrier**: Cooper–Lasagni–Sanz-Serna symplecticity (`IsSymplecticTableau`) for every injective collocation tableau whose interpolatory quadrature rule is exact of degree `2 * M + 1` (in particular all `gaussCollocation M`, which are therefore `IsSpecialSymplecticTableau`), together with the impossibility of a consistent explicit symplectic Runge–Kutta tableau.
3. **Vandermonde uniqueness & polynomial collocation**: unique solvability of transposed Vandermonde moment systems on injective nodes, uniqueness of `(A, b)` from simplifying assumptions `B(M + 1)` and `C(M + 1)`, and uniqueness of Banach-valued polynomial collocation interpolants.
4. **$\mu$-parametrization (`ButcherTableau.ofMu`)**: stage-flux reformulation `μ_{ij} = a_{ij} / b_j`, exact equivalence with `IsStageSolution` / `IsStageSolutionNonauto`, and algebraic symplecticity characterization guaranteeing exact symplecticity under `μ_{ii} = 1 / 2` and `μ_{ij} = 1 - μ_{ji}` (`i < j`).
5. **Alekseev–Gröbner superconvergence**: exact first-argument time derivative of `TauCeti.timeDependentFlow`, the nonlinear Alekseev–Gröbner variation-of-constants integral formula, and the resulting order-`d + 1` (`2M + 2 = 2s` for `gaussCollocation M`) local error estimate against `TauCeti.timeDependentFlow`.

**Main declarations**

- `Lagrange.eval_basis_rev_one_sub`, `Quadrature.gaussLegendreUnitNodes_rev`: node and Lagrange basis reflection symmetry under `Fin.rev`.
- `ButcherTableau.IsSymmetricTableau`, `ButcherTableau.collocation_isSymmetricTableau`, `ButcherTableau.gaussCollocation_isSymmetricTableau`, `ButcherTableau.IsSymmetricTableau.isStageSolutionNonauto_neg`, `ButcherTableau.IsSymmetricTableau.isStageSolution_neg`, `ButcherTableau.IsSymmetricTableau.rkStep_neg_rkStep`, `ButcherTableau.not_isSymmetricTableau_forwardEulerTableau`, `ButcherTableau.not_isSymmetricTableau_backwardEulerTableau`.
- `ButcherTableau.collocation_isSymplecticTableau`, `ButcherTableau.gaussCollocation_isSymplecticTableau`, `ButcherTableau.gaussCollocation_isSpecialSymplecticTableau`, `ButcherTableau.eq_zero_weights_of_isExplicit_of_isSymplecticTableau`, `ButcherTableau.not_isSymplecticTableau_of_isExplicit_of_isOrderOne`.
- `ButcherTableau.existsUnique_vandermonde_weights`, `ButcherTableau.eq_collocation_of_hasQuadratureOrder_of_hasStageOrder`, `ButcherTableau.collocationPoly_unique_of_poly`.
- `ButcherTableau.ofMu`, `ButcherTableau.IsStageSolutionMuNonauto`, `ButcherTableau.isStageSolutionNonauto_ofMu_iff`, `ButcherTableau.stageOutNonauto_ofMu`, `ButcherTableau.isSymplecticTableau_ofMu_iff`, `ButcherTableau.isSymplecticTableau_ofMu_of_skewComplement`.
- `NumericalAnalysis.hasDerivAt_timeDependentFlow_fst`, `NumericalAnalysis.alekseev_grobner_formula`, `ButcherTableau.alekseevGrobnerIntegrand`, `ButcherTableau.contDiff_alekseevGrobnerIntegrand`, `ButcherTableau.norm_collocation_stageOut_sub_timeDependentFlow_le`, `ButcherTableau.norm_gaussCollocation_stageOut_sub_timeDependentFlow_le`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Sanz-Serna & Calvo 1994](https://doi.org/10.1007/978-1-4899-3093-4), *Numerical Hamiltonian Problems*; [Sanz-Serna 1988](https://doi.org/10.1007/bf01954907), *Runge-Kutta schemes for Hamiltonian systems*; [Lasagni 1988](https://doi.org/10.1007/bf00945133), *Canonical Runge-Kutta methods*


### Symplectic Diagonally Implicit Runge–Kutta Tableaus and Iterated Midpoint Composition

`PaperLib.NumericalAnalysis.TimeIntegration.SymplecticDIRK` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymplecticDIRK.lean) · 52 public theorems · 5 definitions · 769 lines

Canonical `s`-stage symplectic diagonally implicit Runge–Kutta (DIRK) Butcher tableaus `ButcherTableau.symplecticDIRK b`, the Sanz-Serna–Calvo / Hairer–Lubich–Wanner classification of nonzero-weight node-consistent symplectic DIRK tableaus, equivalence with iterated sub-step composition of the 1-stage implicit midpoint method, classical order conditions (including the 2-stage order-3 barrier), and Yoshida's 3-stage 4th-order symplectic DIRK scheme. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ButcherTableau.symplecticDIRK`: canonical `s`-stage symplectic DIRK tableau generated by a weight vector `b : Fin s → ℝ`.
- `ButcherTableau.symplecticDIRKInterm`: intermediate sub-step state `z_k = y₀ + h • ∑_{j < k} b_j • f(Y_j)` (`k : Fin (s + 1)`).
- `ButcherTableau.yoshidaGamma`, `ButcherTableau.yoshidaWeights`, `ButcherTableau.yoshidaSymplecticDIRK`: Yoshida's 3-stage 4th-order composition parameter, symmetric weights `(γ, 1 - 2γ, γ)`, and symplectic DIRK tableau.

**Main results**

- `ButcherTableau.symplecticDIRK_one_eq_implicitMidpoint`, `ButcherTableau.symplecticDIRK_isNodeConsistent`, `ButcherTableau.symplecticDIRK_isDiagonallyImplicit`, `ButcherTableau.symplecticDIRK_isSymplecticTableau`, `ButcherTableau.symplecticDIRK_hasNonzeroWeights_iff`, `ButcherTableau.symplecticDIRK_isSpecialSymplecticTableau`, `ButcherTableau.symplecticDIRK_isAlgebraicallyStable`: structural invariants of `symplecticDIRK b`.
- `ButcherTableau.eq_symplecticDIRK_of_isDiagonallyImplicit_isSymplecticTableau`, `ButcherTableau.isDiagonallyImplicit_and_isSymplecticTableau_iff_eq_symplecticDIRK`, `ButcherTableau.exists_zero_weight_symplectic_dirk_ne_symplecticDIRK`: classification of node-consistent nonzero-weight symplectic DIRK tableaus and zero-weight sharpness counterexample.
- `ButcherTableau.symplecticDIRK_stageMap_apply`, `ButcherTableau.isStageSolution_symplecticDIRK_iff_interm_half`, `ButcherTableau.isStageSolution_symplecticDIRK_iff_midpoint_avg`, `ButcherTableau.eq_symplecticDIRKInterm_of_rec`, `ButcherTableau.last_eq_stageOut_symplecticDIRK_of_rec`, `ButcherTableau.isStageSolution_symplecticDIRK_iff_exists_interm`, `ButcherTableau.isStageSolution_symplecticDIRK_iff_implicitMidpoint_chain`, `ButcherTableau.eq_symplecticDIRKInterm_of_implicitMidpoint_chain`: sub-step uniqueness and equivalence with iterated 1-stage implicit midpoint steps.
- `ButcherTableau.two_mul_sum_weights_mul_nodes_of_isSymplecticTableau`, `ButcherTableau.two_mul_sum_weights_mul_nodes_symplecticDIRK`, `ButcherTableau.symplecticDIRK_isOrderTwo_iff_isOrderOne`, `ButcherTableau.not_isOrderThree_symplecticDIRK_two`: order-2 sufficiency, order-1 equivalence, and 2-stage order-3 impossibility barrier.
- `ButcherTableau.yoshidaGamma_gt_one`, `ButcherTableau.yoshidaGamma_pos`, `ButcherTableau.one_sub_two_mul_yoshidaGamma_neg`, `ButcherTableau.yoshidaGamma_poly`, `ButcherTableau.yoshidaSymplecticDIRK_isNodeConsistent`, `ButcherTableau.yoshidaSymplecticDIRK_isDiagonallyImplicit`, `ButcherTableau.yoshidaSymplecticDIRK_isSpecialSymplecticTableau`, `ButcherTableau.yoshidaSymplecticDIRK_isOrderThree`, `ButcherTableau.yoshidaSymplecticDIRK_orderFour_bushy`, `ButcherTableau.yoshidaSymplecticDIRK_orderFour_mixed`, `ButcherTableau.yoshidaSymplecticDIRK_orderFour_tall`, `ButcherTableau.yoshidaSymplecticDIRK_orderFour_chain`, `ButcherTableau.not_yoshidaSymplecticDIRK_isAlgebraicallyStable`: classical order conditions up to order 4 and failure of algebraic stability for `yoshidaSymplecticDIRK`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Sanz-Serna & Calvo 1994](https://doi.org/10.1007/978-1-4899-3093-4), *Numerical Hamiltonian Problems*; [Sanz-Serna 1992](https://doi.org/10.1017/s0962492900002282), *Symplectic integrators for Hamiltonian problems: an overview*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*


### Symplectic Adjoint Butcher Tableaus and OCP Order Conditions

`PaperLib.NumericalAnalysis.TimeIntegration.SymplecticPartitionedRK.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymplecticPartitionedRK/Basic.lean) · 25 public theorems · 6 definitions · 355 lines

Symplectic adjoint Butcher tableaus $\bar{a}_{ij} = b_j - b_j a_{ji} / b_i$, equal primal-adjoint nodes, and Hager's optimal control problem (OCP) / symplectic partitioned Runge–Kutta (SPRK) order conditions up to order 4.

**Main declarations**

- `ButcherTableau.symplecticAdjoint`, `ButcherTableau.symplecticAdjoint_isNodeConsistent`, `ButcherTableau.weights_mul_symplecticAdjoint_add`, `ButcherTableau.symplecticAdjoint_symplecticAdjoint`, `ButcherTableau.symplecticAdjoint_eq_self_iff`, `ButcherTableau.HasEqualAdjointNodes`, `ButcherTableau.hasEqualAdjointNodes_iff_weights_sub_sum`.
- `ButcherTableau.IsOCPOrderOne`, `ButcherTableau.IsOCPOrderTwo`, `ButcherTableau.IsOCPOrderThree`, `ButcherTableau.IsOCPOrderFour`, `ButcherTableau.IsOCPOrderTwo.sum_weights_mul_adjoint_nodes`, `ButcherTableau.sum_weights_mul_nodes_mul_adjoint_nodes_eq`, `ButcherTableau.isOCPOrderThree_iff_hasEqualAdjointNodes`, `ButcherTableau.isOCPOrderFour_of_isSymplecticTableau`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Hager 2000](https://doi.org/10.1007/s002110000178), *Runge-Kutta methods in optimal control and the transformed adjoint system*; [Sanz-Serna 1988](https://doi.org/10.1007/bf01954907), *Runge-Kutta schemes for Hamiltonian systems*; [Lasagni 1988](https://doi.org/10.1007/bf00945133), *Canonical Runge-Kutta methods*; [Sanz-Serna 2016](https://doi.org/10.1137/151002769), *Symplectic Runge-Kutta Schemes for Adjoint Equations, Automatic Differentiation, Optimal Control, and More*; [Bonnans & Laurent-Varin 2005](https://doi.org/10.1007/s00211-005-0661-y), *Computation of order conditions for symplectic partitioned Runge-Kutta schemes with application to optimal control*


### Explicit `s`-Stage Order-`s` Characterization and Order-Reduction Impossibility

`PaperLib.NumericalAnalysis.TimeIntegration.SymplecticPartitionedRK.OrderReduction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymplecticPartitionedRK/OrderReduction.lean) · 6 public theorems · 0 definitions · 699 lines

Uniqueness of the explicit 2-stage and 3-stage OCP-order-$s$ Runge–Kutta families, automatic equal primal-adjoint nodes $c_i = \bar{c}_i$ for explicit 4-stage classical order-4 methods, and impossibility of avoiding internal-stage order reduction for explicit $s$-stage order-$s$ schemes ($s = 3, 4$).

**Main definitions**

- None.

**Main results**

- `ButcherTableau.eq_heunTableau_of_explicit_two_isOCPOrderTwo`
- `ButcherTableau.hasEqualAdjointNodes_of_explicit_three_isOCPOrderThree`
- `ButcherTableau.eq_explicitRK3OCPTableau_of_explicit_three_isOCPOrderThree`
- `ButcherTableau.not_stageOrderAt_three_of_explicit_three_isOCPOrderThree`
- `ButcherTableau.hasEqualAdjointNodes_of_explicit_four_isOrderFour`
- `ButcherTableau.not_stageOrderAt_four_of_explicit_four_isOCPOrderFour`

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Hager 2000](https://doi.org/10.1007/s002110000178), *Runge-Kutta methods in optimal control and the transformed adjoint system*; [Sanz-Serna 2016](https://doi.org/10.1137/151002769), *Symplectic Runge-Kutta Schemes for Adjoint Equations, Automatic Differentiation, Optimal Control, and More*; [Bonnans & Laurent-Varin 2005](https://doi.org/10.1007/s00211-005-0661-y), *Computation of order conditions for symplectic partitioned Runge-Kutta schemes with application to optimal control*


### Internal Stage Orders and Canonical Explicit and Implicit Tableaus

`PaperLib.NumericalAnalysis.TimeIntegration.SymplecticPartitionedRK.StageOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/SymplecticPartitionedRK/StageOrder.lean) · 100 public theorems · 7 definitions · 714 lines

Per-stage primal, adjoint, and tall-tree stage-order conditions together with exact stage-order and OCP-order classifications for the explicit Heun (RK2), classical RK3, classical RK4, implicit trapezoidal, and one-parameter explicit 3-stage OCP-order-3 tableaus.

**Main declarations**

- `ButcherTableau.HasStageOrderAt`, `ButcherTableau.HasAdjointStageOrderAt`, `ButcherTableau.HasTallStageOrderThreeAt`, `ButcherTableau.HasStageOrderAt.mono`, `ButcherTableau.HasAdjointStageOrderAt.mono`, `ButcherTableau.hasStageOrderAt_two_iff`, `ButcherTableau.hasAdjointStageOrderAt_two_iff`, `ButcherTableau.hasStageOrderAt_three_iff`, `ButcherTableau.hasStageOrderAt_four_iff`.
- `rk3ClassicalTableau`, `rk4ClassicalTableau`, `implicitTrapezoidalTableau`, `explicitRK3OCPTableau`, `heunTableau_isOCPOrderTwo`, `heunTableau_hasEqualAdjointNodes`, `rk3ClassicalTableau_isOCPOrderThree`, `rk3ClassicalTableau_hasAdjointStageOrderAt_two_five`, `rk4ClassicalTableau_isOCPOrderFour`, `rk4ClassicalTableau_hasAdjointStageOrderAt_three_five`, `implicitTrapezoidalTableau_isOCPOrderTwo`, `not_hasEqualAdjointNodes_implicitTrapezoidalTableau`, `explicitRK3OCPTableau_isOCPOrderThree`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hager 2000](https://doi.org/10.1007/s002110000178), *Runge-Kutta methods in optimal control and the transformed adjoint system*; [Sanz-Serna 2016](https://doi.org/10.1137/151002769), *Symplectic Runge-Kutta Schemes for Adjoint Equations, Automatic Differentiation, Optimal Control, and More*; [Bonnans & Laurent-Varin 2005](https://doi.org/10.1007/s00211-005-0661-y), *Computation of order conditions for symplectic partitioned Runge-Kutta schemes with application to optimal control*


### Univariate Taylor Coefficient Recurrences and Differential Convolutions

`PaperLib.NumericalAnalysis.TimeIntegration.TaylorRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/TaylorRecurrence.lean) · 69 public theorems · 3 definitions · 782 lines

Flags: 1 formalization caveat

Factorial-normalized univariate Taylor coefficients `NumericalAnalysis.taylorCoeff k u t₀ = (k!)⁻¹ • iteratedDeriv k u t₀` for maps `u : 𝕜 → E` into a normed space or algebra, Moore's differential convolution (`NumericalAnalysis.taylorDdotStep`, `NumericalAnalysis.taylorDdot`), and quadratic-cost recurrences for arithmetic operations and classical transcendental compositions. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.taylorCoeff`: `k`-th factorial-normalized univariate Taylor coefficient `((k.factorial : 𝕜)⁻¹) • iteratedDeriv k u t₀`.
- `NumericalAnalysis.taylorDdotStep`: step differential convolution `(k + 1)⁻¹ • ∑ j ∈ Finset.range (k + 1), ((j + 1) * U (j + 1)) • H (k - j)`.
- `NumericalAnalysis.taylorDdot`: indexed differential convolution `k⁻¹ • ∑ j ∈ Finset.Icc 1 k, (j * U j) • H (k - j)`.

**Main results**

- **Core API, locality, and derivative shift**: `NumericalAnalysis.taylorCoeff_def`, `NumericalAnalysis.taylorCoeff_eq_div`, `NumericalAnalysis.factorial_smul_taylorCoeff`, `NumericalAnalysis.factorial_nsmul_taylorCoeff`, `NumericalAnalysis.factorial_mul_taylorCoeff`, `NumericalAnalysis.taylorCoeff_zero`, `NumericalAnalysis.taylorCoeff_one`, `NumericalAnalysis.taylorCoeff_const`, `NumericalAnalysis.taylorCoeff_zero_fun`, `NumericalAnalysis.taylorCoeff_id`, `NumericalAnalysis.taylorCoeff_pow_sub_smul`, `NumericalAnalysis.taylorCoeff_congr_nhds`, `NumericalAnalysis.taylorCoeff_eq_iff_iteratedDeriv_eq`, `NumericalAnalysis.eq_iff_iteratedDeriv_eq`, `NumericalAnalysis.taylorCoeff_deriv`, `NumericalAnalysis.taylorCoeff_deriv_field`, `NumericalAnalysis.taylorCoeff_succ_eq_inv_smul_deriv`, `NumericalAnalysis.taylorCoeff_succ_eq_inv_mul_deriv`.
- **Linear, Cauchy product, and triangular quotient/reciprocal recurrences**: `NumericalAnalysis.taylorCoeff_neg`, `NumericalAnalysis.taylorCoeff_const_smul`, `NumericalAnalysis.taylorCoeff_const_mul`, `NumericalAnalysis.taylorCoeff_mul_const`, `NumericalAnalysis.taylorCoeff_div_const`, `NumericalAnalysis.taylorCoeff_add`, `NumericalAnalysis.taylorCoeff_sub`, `NumericalAnalysis.taylorCoeff_sum`, `NumericalAnalysis.taylorCoeff_smul`, `NumericalAnalysis.taylorCoeff_smul_antidiagonal`, `NumericalAnalysis.taylorCoeff_mul`, `NumericalAnalysis.taylorCoeff_mul_antidiagonal`, `NumericalAnalysis.taylorCoeff_sq`, `NumericalAnalysis.taylorCoeff_mul_self`, `NumericalAnalysis.taylorCoeff_div`, `NumericalAnalysis.taylorCoeff_inv`, `NumericalAnalysis.taylorCoeff_inv_succ`.
- **Differential convolution and Moore's recurrence**: `NumericalAnalysis.taylorDdotStep_def`, `NumericalAnalysis.taylorDdot_def`, `NumericalAnalysis.taylorDdotStep_zero`, `NumericalAnalysis.taylorDdot_zero`, `NumericalAnalysis.taylorDdot_succ`, `NumericalAnalysis.taylorDdotStep_field`, `NumericalAnalysis.taylorDdot_field`, `NumericalAnalysis.taylorDdotStep_zero_left`, `NumericalAnalysis.taylorDdotStep_zero_right`, `NumericalAnalysis.taylorDdot_zero_left`, `NumericalAnalysis.taylorDdot_zero_right`, `NumericalAnalysis.taylorDdotStep_neg_right`, `NumericalAnalysis.taylorDdot_neg_right`, `NumericalAnalysis.taylorCoeff_succ_of_deriv_eq_smul`, `NumericalAnalysis.taylorCoeff_succ_of_deriv_eq_smul'`, `NumericalAnalysis.taylorCoeff_succ_of_deriv_eq_mul`, `NumericalAnalysis.taylorCoeff_succ_of_deriv_eq_mul'`, `NumericalAnalysis.taylorCoeff_eq_taylorDdot_of_deriv_eq_smul`, `NumericalAnalysis.taylorCoeff_of_deriv_eq_smul_Icc`, `NumericalAnalysis.taylorCoeff_of_deriv_eq_smul_Icc'`, `NumericalAnalysis.taylorCoeff_of_deriv_eq_mul_Icc`, `NumericalAnalysis.taylorCoeff_of_deriv_eq_mul_Icc'`.
- **Elementary nonlinear recurrences and evaluations**: `NumericalAnalysis.taylorCoeff_exp_comp_succ`, `NumericalAnalysis.taylorCoeff_log_comp_succ`, `NumericalAnalysis.taylorCoeff_log_comp_succ_self`, `NumericalAnalysis.taylorCoeff_rpow_const_comp_succ_ddot`, `NumericalAnalysis.taylorCoeff_rpow_const_comp_succ_self_ddot`, `NumericalAnalysis.taylorCoeff_rpow_const_comp_succ`, `NumericalAnalysis.taylorCoeff_cos_comp_succ`, `NumericalAnalysis.taylorCoeff_sin_comp_succ`, `NumericalAnalysis.taylorCoeff_exp`, `NumericalAnalysis.taylorCoeff_exp_zero`, `NumericalAnalysis.taylorDdot_id_exp_zero`, `NumericalAnalysis.exists_taylorCoeff_and_taylorDdot_ne_zero`.

**Sources**: [Moore 1979](https://doi.org/10.1137/1.9781611970906), *Methods and Applications of Interval Analysis*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*


### Theta-Method Weighted Discretization, Energy Identities, and Truncation Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.ThetaMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ThetaMethod.lean) · 53 public theorems · 4 definitions · 710 lines

Reusable Banach-space and Hilbert-space infrastructure for $\theta$-weighted time-stepping discretizations $f^{n,\theta} = \frac{1+\theta}{2} f^{n+1} + \frac{1-\theta}{2} f^n$ covering Crank–Nicolson ($\theta = 0$), Backward Euler ($\theta = 1$), Forward Euler ($\theta = -1$), and general $\theta \in [0, 1]$: algebraic/convexity APIs, shifted time nodes, discrete Bochner-type space–time norms, exact inner-product energy identities and telescoping bounds, sharp Taylor truncation bounds, and time-differentiated orthogonal projection commutation.

**Main declarations**

- `NumericalAnalysis.thetaWeight`, `NumericalAnalysis.thetaTime`, `NumericalAnalysis.discreteL2Sq`, `NumericalAnalysis.discreteVNormSq` and their algebraic, convexity, and triangle-squared APIs (`norm_thetaWeight_le`, `norm_thetaWeight_sq_le`, `discreteL2Sq_add_le`, `discreteVNormSq_add_le`, `le_discreteVNormSq_sup`, `discreteL2Sq_le_discreteVNormSq`).
- `NumericalAnalysis.inner_sub_thetaWeight`, `NumericalAnalysis.inner_div_dt_thetaWeight`, `NumericalAnalysis.half_norm_sq_sub_le_inner_sub_thetaWeight`, `NumericalAnalysis.half_norm_sq_sub_div_le_inner_div_dt_thetaWeight`, `NumericalAnalysis.sum_inner_sub_thetaWeight_eq`, `NumericalAnalysis.half_norm_sq_sub_le_sum_inner_sub_thetaWeight`, `NumericalAnalysis.exists_inner_sub_thetaWeight_ne_sq_diff_norm_sq`, `NumericalAnalysis.exists_not_half_norm_sq_sub_le_of_neg`.
- `NumericalAnalysis.thetaWeight_one_eq_eval`, `NumericalAnalysis.abs_thetaWeight_sub_eval_le`, `NumericalAnalysis.abs_diffQuot_sub_derivWithin_backwardEuler_le`, `NumericalAnalysis.abs_diffQuot_sub_deriv_backwardEuler_le`, `NumericalAnalysis.abs_diffQuot_sub_deriv_crankNicolson_le`, `NumericalAnalysis.abs_diffQuot_sub_derivWithin_theta_le`, `NumericalAnalysis.abs_diffQuot_sub_deriv_theta_le`, `NumericalAnalysis.thetaWeight_eval_sharp_sq`, `NumericalAnalysis.backwardEuler_truncation_sharp_sq`, `NumericalAnalysis.crankNicolson_truncation_sharp_cube`.
- `NumericalAnalysis.inner_deriv_sub_proj_eq_zero`, `NumericalAnalysis.inner_deriv_sub_proj_eq_zero_of_timeDep`, `NumericalAnalysis.inner_sub_proj_diff_eq_zero`, `NumericalAnalysis.inner_deriv_sub_starProjection_eq_zero`, `NumericalAnalysis.inner_deriv_sub_starProjection_eq_zero_of_timeDep`, `NumericalAnalysis.inner_sub_starProjection_diff_eq_zero`, `NumericalAnalysis.exists_timeDep_starProjection_commutation_witness`.

**Sources**: [Thomée 1997](https://doi.org/10.1007/978-3-662-03359-3), *Galerkin Finite Element Methods for Parabolic Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Quarteroni & Valli 1994](https://doi.org/10.1007/978-3-540-85268-1), *Numerical Approximation of Partial Differential Equations*


### Three-Stage Symmetric Splitting Integrators and Hyperbola Resonance

`PaperLib.NumericalAnalysis.TimeIntegration.ThreeStageSplitting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ThreeStageSplitting/Basic.lean) · 53 public theorems · 9 definitions · 737 lines

Foundational theory of the two-parameter family of three-stage palindromic splitting integrators $\psi_h(a, b) = \varphi_{b h}^B \circ \varphi_{a h}^A \circ \varphi_{(1/2 - b) h}^B \circ \varphi_{(1 - 2a) h}^A \circ \varphi_{(1/2 - b) h}^B \circ \varphi_{a h}^A \circ \varphi_{b h}^B$ on separable Hamiltonian and oscillatory systems (Blanes–Casas–Sanz-Serna 2014; Campos–Sanz-Serna 2017):

1. **Stage weights, velocity-Verlet specialization, and FSAL force reuse**: `NumericalAnalysis.threeStageWeights`, consistency, palindromic time-reversibility, Fréchet symplecticity via `SeparableSplitting`, exact specialization at $(a, b) = (1/3, 1/6)$ to three velocity-Verlet substeps of size $h / 3$, and `NumericalAnalysis.threeStageFusedWeights` proving that $I \ge 1$ consecutive steps require only $3 I + 1$ kick evaluations (First Same As Last).
2. **Standard harmonic oscillator propagator matrix**: `NumericalAnalysis.threeStageOscA`, `NumericalAnalysis.threeStageOscB`, `NumericalAnalysis.threeStageOscC`, `NumericalAnalysis.threeStageOscillatorMatrix`, and `NumericalAnalysis.threeStageOscillatorStep`, exact bridge to `SeparableSplitting.splittingStep`, unit determinant $A_h^2 - B_h C_h = 1$, time-reversal conjugation $M(-h, a, b) M(h, a, b) = I_2$, exact $I$-step trigonometric power formula on $|A_h(a, b)| < 1$, and uniform orbit boundedness.
3. **Hyperbola constraint and universal period-2 resonance**: `NumericalAnalysis.IsThreeStageHyperbola` ($6 a b - 2 a - b + 1 / 2 = 0$) and parameterization `NumericalAnalysis.threeStageHyperbolaA`, characterization of the positive-weight locus $(a, b) \in (0, 1/2)^2$ by $b \in (0, 1/4)$, and universal period-$2$ removable resonance $M(h_*, a(b), b) = -I_2$ at $h_* = \sqrt{8(1 - 3b)} / (1 - 2b)$ for all $b < 1/3$.

**Main declarations**

- `NumericalAnalysis.threeStageWeights`, `NumericalAnalysis.threeStageFusedWeights`, `NumericalAnalysis.isConsistentWeights_threeStageWeights`, `NumericalAnalysis.isTimeSymmetricWeights_threeStageWeights`, `NumericalAnalysis.splittingStep_threeStageWeights_neg_self`, `NumericalAnalysis.isSymplecticFDerivAt_threeStageWeights`, `NumericalAnalysis.driftCount_threeStageWeights`, `NumericalAnalysis.kickCount_threeStageWeights`, `NumericalAnalysis.splittingStep_threeStageWeights_vv3`, `NumericalAnalysis.kickCount_threeStageFusedWeights`, `NumericalAnalysis.driftCount_threeStageFusedWeights`, `NumericalAnalysis.splittingStep_threeStageFusedWeights`.
- `NumericalAnalysis.threeStageOscA`, `NumericalAnalysis.threeStageOscB`, `NumericalAnalysis.threeStageOscC`, `NumericalAnalysis.threeStageOscillatorMatrix`, `NumericalAnalysis.threeStageOscillatorStep`, `NumericalAnalysis.threeStageOscillatorStep_eq_splittingStep`, `NumericalAnalysis.threeStageOscillatorMatrix_mulVec`, `NumericalAnalysis.det_threeStageOscillatorMatrix`, `NumericalAnalysis.one_sub_threeStageOscA_sq`, `NumericalAnalysis.threeStageOscillatorMatrix_neg_mul`, `NumericalAnalysis.threeStageOscillatorMatrix_pow_of_abs_lt_one`, `NumericalAnalysis.threeStageOscillatorMatrix_pow_bounded`.
- `NumericalAnalysis.IsThreeStageHyperbola`, `NumericalAnalysis.threeStageHyperbolaA`, `NumericalAnalysis.isThreeStageHyperbola_iff_eq_hyperbolaA`, `NumericalAnalysis.isThreeStageHyperbola_hyperbolaA`, `NumericalAnalysis.isThreeStageHyperbola_vv3`, `NumericalAnalysis.isThreeStageHyperbola_pos_locus`, `NumericalAnalysis.threeStageHyperbolaA_mem_Ioo`, `NumericalAnalysis.threeStageOscA_hyperbola_resonance`, `NumericalAnalysis.threeStageOscB_hyperbola_resonance`, `NumericalAnalysis.threeStageOscC_hyperbola_resonance`, `NumericalAnalysis.threeStageOscillatorMatrix_hyperbola_resonance`, `NumericalAnalysis.threeStageOscillatorMatrix_hyperbola_resonance_pow_bounded`, `NumericalAnalysis.exists_threeStage_hyperbola_resonance_witness`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Blanes, Casas & Sanz-Serna 2014](https://doi.org/10.1137/130932740), *Numerical Integrators for the Hybrid Monte Carlo Method*; [Campos & Sanz-Serna 2017](https://doi.org/10.1016/j.jcp.2017.06.006), *Palindromic 3-stage splitting integrators, a roadmap*; [McLachlan & Quispel 2002](https://doi.org/10.1017/s0962492902000053), *Splitting methods*


### Linear Stability Intervals and BCSS Energy-Error Bound for Three-Stage Splitting

`PaperLib.NumericalAnalysis.TimeIntegration.ThreeStageSplitting.Stability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ThreeStageSplitting/Stability.lean) · 38 public theorems · 6 definitions · 837 lines

Flags: 1 formalization caveat

Sharp connected linear stability intervals, extended-real BCSS energy-error bound $\rho_3(h, b)$, expected harmonic-oscillator energy error, and Hybrid Monte Carlo (HMC) Metropolis acceptance probability lower bounds along the hyperbola $6 a b - 2 a - b + 1 / 2 = 0$ of three-stage palindromic splitting integrators (Blanes–Casas–Sanz-Serna 2014; Campos–Sanz-Serna 2017; Predescu et al. 2012).

**Main declarations**

- **BCSS bound**: `threeStageHyperbolaDenom`, `threeStageHyperbolaNumPoly`, `bcssRho3Real`, `bcssRho3Raw`, `bcssRho3`, `bcssRho3Real_nonneg`, `bcssRho3Real_vv3_eq`, `bcssRho3_eq_bcssRho3Raw_of_pos`, `bcssRho3_vv3_three_sqrt_three`, `one_sub_threeStageOscA_hyperbola_sq`, `threeStageOscB_add_threeStageOscC_hyperbola`, `bcssRho3Real_eq_div` (in `NumericalAnalysis`).
- **Stability interval**: `threeStageStabilityLimit`, `threeStageStabilityLimit_vv3`, `threeStageStabilityLimit_pos`, `threeStageStabilityLimit_lt_three_sqrt_three`, `threeStageStabilityLimit_le_six`, `threeStageStabilityLimit_eq_six_iff`, `threeStageHyperbolaDenom_pos_of_lt_limit`, `threeStageOscillatorMatrix_vv3_three_sqrt_three`, `threeStageOscillatorMatrix_vv3_six`, `threeStageOscillatorMatrix_vv3_six_unbounded`, `threeStageOscillatorMatrix_hyperbola_pow_bounded_of_lt_limit`, `threeStageOscillatorMatrix_unbounded_of_one_lt_abs_A`, `threeStageOscillatorMatrix_hyperbola_stabilityLimit_unbounded`, `bcssRho3_eq_top_at_stabilityLimit`, `continuousOn_bcssRho3Real_Ico_limit`.
- **Expectation, HMC, and witness**: `integral_harmonicEnergyError_threeStage_eq`, `integral_harmonicEnergyError_threeStage_le`, `hmcAcceptanceFactor_bcssRho3Real_le_integral`, `exists_threeStage_stability_separation_witness`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Blanes, Casas & Sanz-Serna 2014](https://doi.org/10.1137/130932740), *Numerical Integrators for the Hybrid Monte Carlo Method*; [Campos & Sanz-Serna 2017](https://doi.org/10.1016/j.jcp.2017.06.006), *Palindromic 3-stage splitting integrators, a roadmap*; [Predescu & Lippert 2012](https://doi.org/10.1080/00268976.2012.681311), *Computationally efficient molecular dynamics integrators with improved sampling accuracy*


### Two-Derivative Runge–Kutta Tableaus, Order Conditions, and Stage Solvability

`PaperLib.NumericalAnalysis.TimeIntegration.TwoDerivativeRungeKutta.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/TwoDerivativeRungeKutta/Basic.lean) · 111 public theorems · 23 definitions · 1,171 lines

Two-derivative Runge–Kutta (TDRK) Butcher tableaus `(A^{(1)}, A^{(2)}, b^{(1)}, b^{(2)}, c)` on `s` stages, structural predicates (node consistency, explicitness, diagonal implicitness, unit-interval abscissae, explicit zero stage, global stiff accuracy), quadrature and stage order conditions together with polynomial and Banach-valued integral exactness characterizations, stage/quadrature operators, Banach contraction stage solvability, and canonical standard Lean axioms tableau witnesses.

**Main declarations (in `namespace NumericalAnalysis`)**

- `TwoDerivativeButcherTableau`: `s`-stage two-derivative Butcher tableau with coefficient matrices `matrix1`, `matrix2`, weight vectors `weights1`, `weights2`, and abscissae `nodes`.
- `TwoDerivativeButcherTableau.IsNodeConsistent`, `TwoDerivativeButcherTableau.IsExplicit`, `TwoDerivativeButcherTableau.IsDiagonallyImplicit`, `TwoDerivativeButcherTableau.IsExplicit.isDiagonallyImplicit`, `TwoDerivativeButcherTableau.IsInUnitInterval`, `TwoDerivativeButcherTableau.IsExplicitStageZero`, `TwoDerivativeButcherTableau.IsGloballyStifflyAccurate`: structural tableau predicates.
- `TwoDerivativeButcherTableau.HasQuadratureOrder`, `TwoDerivativeButcherTableau.HasStageOrder`, `TwoDerivativeButcherTableau.HasQuadratureOrder.mono`, `TwoDerivativeButcherTableau.HasStageOrder.mono`, `TwoDerivativeButcherTableau.HasStageOrder.isNodeConsistent`, `TwoDerivativeButcherTableau.hasStageOrder_one_iff_isNodeConsistent`, `TwoDerivativeButcherTableau.HasStageOrder.hasQuadratureOrder_of_isGloballyStifflyAccurate`, `TwoDerivativeButcherTableau.hasQuadratureOrder_iff_poly`, `TwoDerivativeButcherTableau.hasStageOrder_iff_poly`: two-derivative quadrature and stage order conditions and polynomial exactness equivalences.
- `TwoDerivativeButcherTableau.rowSumNorm1`, `TwoDerivativeButcherTableau.rowSumNorm2`, `TwoDerivativeButcherTableau.weightNorm1`, `TwoDerivativeButcherTableau.weightNorm2`, `TwoDerivativeButcherTableau.sum_abs_matrix1_le_rowSumNorm1`, `TwoDerivativeButcherTableau.sum_abs_matrix2_le_rowSumNorm2`: matrix row-sum and weight norms.
- `TwoDerivativeButcherTableau.quadRule`, `TwoDerivativeButcherTableau.quadOut`, `TwoDerivativeButcherTableau.stageMap`, `TwoDerivativeButcherTableau.stageOut`, `TwoDerivativeButcherTableau.IsStageSolution`, `TwoDerivativeButcherTableau.quadRule_sub`, `TwoDerivativeButcherTableau.quadOut_sub`, `TwoDerivativeButcherTableau.norm_quadRule_le`, `TwoDerivativeButcherTableau.norm_quadOut_le`, `TwoDerivativeButcherTableau.stageOut_eq_last_of_isStageSolution`, `TwoDerivativeButcherTableau.stageMap_zero_eq_of_isExplicitStageZero`, `TwoDerivativeButcherTableau.stageMap_comp_eq_add_quadRule`, `TwoDerivativeButcherTableau.stageOut_comp_eq_add_quadOut`, `TwoDerivativeButcherTableau.quadOut_smul_poly`, `TwoDerivativeButcherTableau.quadRule_smul_poly`: quadrature/stage operators, algebraic identities, norm bounds, and Banach-valued polynomial exactness.
- `TwoDerivativeButcherTableau.contractingWith_stageMap`, `TwoDerivativeButcherTableau.stages`, `TwoDerivativeButcherTableau.isStageSolution_stages`, `TwoDerivativeButcherTableau.stageMap_stages`, `TwoDerivativeButcherTableau.stages_apply_eq`, `TwoDerivativeButcherTableau.eq_stages_of_isStageSolution`, `TwoDerivativeButcherTableau.existsUnique_isStageSolution`, `TwoDerivativeButcherTableau.norm_stages_sub_le`, `TwoDerivativeButcherTableau.tdrkStep`, `TwoDerivativeButcherTableau.norm_tdrkStep_sub_le`: Banach contraction stage solvability and one-step Lipschitz stability.
- `tdrkForwardEulerTableau`, `tdrkTaylorTwoTableau`, `tdrkLobattoHermite4Tableau` and their order, structural, and sharpness witness lemmas.

**Sources**: [Hairer, Nørsett & Wanner 1987](https://doi.org/10.1007/978-3-662-12607-3), *Solving Ordinary Differential Equations I*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Chan & Tsai 2009](https://doi.org/10.1007/s11075-009-9349-1), *On explicit two-derivative Runge-Kutta methods*; [Kastlunger & Wanner 1972](https://doi.org/10.1007/bf02236372), *Runge Kutta processes with multiple nodes*


### Hermite–Birkhoff Collocation Tableaus and Taylor Remainder Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.TwoDerivativeRungeKutta.HermiteBirkhoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/TwoDerivativeRungeKutta/HermiteBirkhoff.lean) · 56 public theorems · 7 definitions · 1,186 lines

Hermite–Birkhoff cardinal basis polynomials $h_j^{(1)}, h_j^{(2)}$ on `s` pairwise distinct real nodes `c : Fin s → ℝ`, degree bounds, Kronecker delta cardinality, remainder factorization and polynomial reconstruction/uniqueness, the associated `s`-stage Hermite–Birkhoff two-derivative collocation Butcher tableau `TwoDerivativeButcherTableau.hermiteBirkhoff` achieving maximal stage and quadrature order `2 * s`, uniqueness among maximal-order tableaus, equidistant Lobatto specializations (identifying `M = 1` with `tdrkLobattoHermite4Tableau`), and Banach-space Taylor remainder error bounds for two-derivative quadrature and stage rules.

**Main declarations (in `namespace NumericalAnalysis`)**

- `HermiteBirkhoff.basisDeriv`, `HermiteBirkhoff.basisValue`: Hermite–Birkhoff cardinal basis polynomials $h_j^{(2)}$ and $h_j^{(1)}$.
- `HermiteBirkhoff.natDegree_basisDeriv_le`, `HermiteBirkhoff.natDegree_basisDeriv_lt`, `HermiteBirkhoff.natDegree_basisDeriv`, `HermiteBirkhoff.natDegree_basisValue_le`, `HermiteBirkhoff.natDegree_basisValue_lt`: degree bounds `< 2 * s`.
- `HermiteBirkhoff.eval_basisValue_self`, `HermiteBirkhoff.eval_basisValue_of_ne`, `HermiteBirkhoff.eval_basisValue_eq_ite`, `HermiteBirkhoff.eval_derivative_basisValue`, `HermiteBirkhoff.eval_basisDeriv`, `HermiteBirkhoff.eval_derivative_basisDeriv_self`, `HermiteBirkhoff.eval_derivative_basisDeriv_of_ne`, `HermiteBirkhoff.eval_derivative_basisDeriv_eq_ite`: cardinal Kronecker delta identities.
- `HermiteBirkhoff.X_sub_C_sq_dvd_of_eval_zero`, `HermiteBirkhoff.prod_X_sub_C_sq_dvd_of_eval_zero`, `HermiteBirkhoff.polyReconstruct`, `HermiteBirkhoff.natDegree_polyReconstruct_le`, `HermiteBirkhoff.natDegree_polyReconstruct_lt`, `HermiteBirkhoff.eval_polyReconstruct`, `HermiteBirkhoff.eval_derivative_polyReconstruct`, `HermiteBirkhoff.prod_X_sub_C_sq_dvd_sub_polyReconstruct`, `HermiteBirkhoff.eq_polyReconstruct_of_natDegree_lt`, `HermiteBirkhoff.eq_of_eq_eval_and_derivative_eval`, `HermiteBirkhoff.existsUnique_natDegree_lt_eval_eq`: remainder factorization, polynomial reconstruction, and uniqueness of Hermite interpolants of degree `< 2 * s`.
- `TwoDerivativeButcherTableau.hermiteBirkhoff`: `s`-stage Hermite–Birkhoff collocation tableau.
- `TwoDerivativeButcherTableau.hermiteBirkhoff_sum_matrix_mul_eval_poly`, `TwoDerivativeButcherTableau.hermiteBirkhoff_sum_weights_mul_eval_poly`, `TwoDerivativeButcherTableau.hermiteBirkhoff_hasStageOrder`, `TwoDerivativeButcherTableau.hermiteBirkhoff_hasQuadratureOrder`, `TwoDerivativeButcherTableau.hermiteBirkhoff_isNodeConsistent`, `TwoDerivativeButcherTableau.hermiteBirkhoff_matrix_of_node_zero`, `TwoDerivativeButcherTableau.hermiteBirkhoff_matrix_eq_weights_of_node_one`, `TwoDerivativeButcherTableau.eq_hermiteBirkhoff_matrix_of_hasStageOrder`, `TwoDerivativeButcherTableau.eq_hermiteBirkhoff_weights_of_hasQuadratureOrder`, `TwoDerivativeButcherTableau.eq_hermiteBirkhoff_of_hasStageOrder_and_hasQuadratureOrder`, `TwoDerivativeButcherTableau.eq_hermiteBirkhoff_of_hasStageOrder_of_isGloballyStifflyAccurate`: maximal stage/quadrature order `2 * s` and characterization/uniqueness theorems.
- `TwoDerivativeButcherTableau.hermiteBirkhoff_equidistant_isInUnitInterval`, `TwoDerivativeButcherTableau.hermiteBirkhoff_equidistant_isExplicitStageZero`, `TwoDerivativeButcherTableau.hermiteBirkhoff_equidistant_isGloballyStifflyAccurate`, `TwoDerivativeButcherTableau.hermiteBirkhoff_equidistant_hasStageOrder`, `TwoDerivativeButcherTableau.hermiteBirkhoff_equidistant_hasQuadratureOrder`, `TwoDerivativeButcherTableau.hermiteBirkhoff_equidistant_one_eq`, `TwoDerivativeButcherTableau.not_hermiteBirkhoff_equidistant_one_hasQuadratureOrder_five`: equidistant Lobatto collocation specializations and sharpness witness.
- `TwoDerivativeButcherTableau.norm_integral_sub_quadOut_le`, `TwoDerivativeButcherTableau.norm_integral_sub_quadRule_le`, `TwoDerivativeButcherTableau.norm_integral_sub_quadOut_le_of_contDiff`, `TwoDerivativeButcherTableau.norm_integral_sub_quadRule_le_of_contDiff`, `TwoDerivativeButcherTableau.norm_integral_sub_quadRule_hermiteBirkhoff_le`, `TwoDerivativeButcherTableau.norm_integral_sub_quadOut_hermiteBirkhoff_le`: Banach-space Taylor remainder error bounds for two-derivative quadrature and stage rules.

**Sources**: [Lorentz, Jetter & Riemenschneider 1984](https://doi.org/10.1017/cbo9780511662959), *Birkhoff Interpolation*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Stoer & Bulirsch 2002](https://doi.org/10.1007/978-0-387-21738-3), *Introduction to Numerical Analysis*; [Kastlunger & Wanner 1972](https://doi.org/10.1007/bf02236372), *Runge Kutta processes with multiple nodes*


