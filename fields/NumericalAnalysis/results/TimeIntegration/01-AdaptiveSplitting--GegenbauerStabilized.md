# Time Integration — AdaptiveSplitting – GegenbauerStabilized

Area `PaperLib.NumericalAnalysis.TimeIntegration` of DeepMind's PaperLib: 254 modules, 12,209 public theorems, 2,107 definitions. This file is part 1 of 4 (79 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptiveSplitting` | 62 | Adaptive Sub-Stepped Forward Euler and Combined-Step Strang Splitting |
| `AdditiveSplitting` | 70 | Block Operators and Multicomponent Additive Splitting on Hilbert Spaces |
| `AlgebraicStability` | 64 | Linear Stability Functions, Algebraic $B$-Stability, and Symplectic Integrators |
| `AutonomousTaylor` | 42 | Order-One Consistency, Stage Barriers, and Autonomous Taylor Asymptotics |
| `AveragedVectorField` | 50 | Averaged Vector Field (AVF) Method, Energy Preservation, and Quadrature Exactness |
| `BSeries/Assignment` | 18 | Multinomial Tree Assignments and Butcher Composition Product |
| `BSeries/Composition` | 24 | Formal B-Series and Formal B-Series Composition on Real Normed Spaces |
| `BSeries/ElementaryDiff` | 63 | Elementary Differentials, Tree Stumps, Formal Taylor Evaluation, and Jet Compatibility |
| `BSeries/Pruning` | 78 | Subtree Poset, Connes--Kreimer Pruning, and Automorphism Orbits |
| `BSeries/RootedTree` | 119 | Butcher Rooted Trees, Arborescence Realizations, Symmetry, and the Forest Algebra |
| `BackwardDifference` | 26 | Backward Finite-Difference Quotients, Grid L² Stability, and Taylor Remainders |
| `BogackiShampine` | 35 | Bogacki–Shampine 3(2) Embedded Runge–Kutta Pair |
| `Boris` | 120 | Boris and Modified Boris Integrators for Lorentz Dynamics |
| `BoscarinoIMEX` | 158 | Stiffly Accurate Boscarino–Pareschi–Russo Type II IMEX Runge–Kutta Tableaus |
| `ButcherOrder` | 24 | Non-Autonomous Banach Flows and Hairer–Nørsett–Wanner Runge–Kutta Local Error |
| `ButcherOrderExt` | 23 | Butcher Superconvergence Order Theorem and Non-Autonomous Local Error Bounds |
| `ButcherOrderExtra` | 2 | Butcher's Fundamental Simplifying-Assumption Order Theorem |
| `ButcherSeries` | 33 | B-Series Taylor Expansions and Butcher's Fundamental Order Theorem |
| `ButcherTree` | 83 | Butcher Rooted Trees, Elementary Weights, and Arbitrary-Order Conditions |
| `ButcherTrees` | 103 | Rooted Butcher Trees, Elementary Weights, and Simplifying Assumptions |
| `CMPreserving` | 42 | Completely Monotonicity-Preserving Discrete Fractional Time-Stepping Schemes |
| `CalvoIMEX` | 28 | Calvo–de Frutos–Novo Third-Order IMEX-RK Tableau `Calvo(3,4,3)` |
| `CaputoL1` | 46 | Uniform-Grid Caputo L1 Quadrature and Truncation Error Analysis |
| `CaputoL21Sigma/Dissipation` | 10 | Nonuniform $L2$-$1_\sigma$ Caputo Discretization: Energy Dissipation, Coercivity, and Sharpness |
| `CaputoL21Sigma/Energy` | 12 | Nonuniform $L2$-$1_\sigma$ Caputo Discretization: Modified Energy Kernels and Antitonicity |
| `CaputoL21Sigma/Kernel` | 51 | Nonuniform $L2$-$1_\sigma$ Caputo Discretization: Definitions, Algebra, and Quadrature Weights |
| `CaputoL21Sigma/Monotonicity` | 15 | Nonuniform $L2$-$1_\sigma$ Caputo Discretization: Positivity, Bracketing, and Monotonicity |
| `CarryoverStrang` | 28 | Carryover Strang Splitting, Linear Invariants, and Bilinear Commutator Defects |
| `ChebyshevRatioBounds` | 6 | Damped Chebyshev Stability Polynomial Lower Bounds and Derivative Ratio Bounds |
| `ChebyshevStabilized` | 46 | Damped Chebyshev Stabilized Runge–Kutta–Chebyshev Stability Theory |
| `ChebyshevStageRecurrence` | 45 | Damped Chebyshev Stage Recurrences, Vector-Space Iteration, and Uniform Consistency |
| `Collocation` | 33 | Collocation Runge–Kutta Methods |
| `ComplexForwardEuler` | 40 | Complex Forward Euler Sub-Stepping and Polynomial Stability Regions |
| `ComplexSplitting` | 76 | Complex-Coefficient Splitting Schemes |
| `ContactIntegrator` | 42 | Forced Nonholonomic Variational Integrators and Discrete Contact Integrators |
| `CoordinateDiscreteGradient` | 79 | Coordinate Increment Discrete Gradients and Energy-Preserving Step Relations |
| `CorrectedMidpoint` | 62 | Implicit Midpoint Method with Explicit Corrector Iterations |
| `DIRKTableaus` | 96 | Stiffly Accurate DIRK and ARS(2,2,2) Tableaus |
| `DeferredCorrection` | 88 | Non-Autonomous Runge–Kutta Methods, Abstract Deferred Correction, and Dahlquist Stability |
| `DelayCollocation` | 65 | Embedded Collocation Runge–Kutta Integrators and Discontinuity Tracking for Delay Equations |
| `DiscreteGradient` | 43 | Discrete Gradient Methods for Skew-Gradient Dynamical Systems |
| `DiscreteGradientOrder` | 32 | Coordinate Increment Discrete Gradients: Second-Order Jets and Global Convergence |
| `DiscreteGradientSolver` | 32 | Local Banach Contraction Solvability for Coordinate Increment Discrete Gradients |
| `DiscreteGronwall` | 30 | Discrete Polarization and Explicit, Implicit, and Lagged Discrete Grönwall Bounds |
| `DiscreteMultiplier` | 93 | Discrete Multiplier Method and Conservation Law Multipliers for ODEs |
| `DiscreteNoether` | 87 | Higher-Order Discrete Variational Calculus, Discrete Noether's Theorem, and Moving Frames |
| `DissipativeGradient` | 77 | Discrete Gradients for Dissipative and Conservative Flows |
| `EmbeddedRungeKutta` | 52 | Embedded Runge–Kutta Pairs, Zero-Node Extensions, and Gauss–Legendre Error Estimation |
| `ExplicitHeun` | 56 | Explicit Runge–Kutta Evaluation and Heun Second-Order Convergence |
| `ExplicitImplicitNull` | 35 | Explicit-Implicit-Null Time Integration and Richardson Extrapolation |
| `ExponentialCollocation` | 45 | Exponential Collocation Methods, Radau IIA Substeps, and Fornberg $\varphi$-Weights |
| `ExponentialIntegrator/AdamsMoulton` | 75 | Variable-Step Exponential Adams–Moulton Quadrature and Rescaled $\varphi$-Moments |
| `ExponentialIntegrator/AffineBalance` | 46 | Exponential-$\varphi_1$ Affine Energy Balance, Dissipative Matrices, and EAVF Integrators |
| `ExponentialIntegrator/AugmentedMatrix` | 89 | Augmented Block Matrix Exponentials, ETD-$s$ Multistep Schemes, and Cox–Matthews ETDRK4 |
| `ExponentialIntegrator/Basic` | 12 | Mild-Solution Duhamel Theory, Uniform Stiff $\varphi$-Bounds, and Generator Recurrence |
| `ExponentialIntegrator/ComplexMatrixInverse` | 18 | Complex Matrix Exponential Integrals, Exact Inverse Identities, and Neumann Series |
| `ExponentialIntegrator/Convergence` | 6 | Stiff Global Convergence of Exponential Euler and Two-Stage ExpRK Integrators |
| `ExponentialIntegrator/Defs` | 27 | Entire $\varphi$-Operators, Mild Solutions, and Explicit Exponential Runge–Kutta Schemes |
| `ExponentialIntegrator/ForcedLinear` | 64 | Variable-Step $\varphi_1$ Exponential Integrators for Forced Linear Systems |
| `ExponentialIntegrator/LagrangeWeights` | 47 | Arbitrary-Stage Collocation Linear Exponential Runge–Kutta Integrators |
| `ExponentialIntegrator/PhiSeries` | 41 | Entire $\varphi$-Function Power Series, Matrix API, and Exact Duhamel Equivalence |
| `ExponentialIntegrator/Substepping` | 43 | Banach-Space $\varphi$-Series Bounds, Duhamel Calculus, and Niesen–Wright Substepping |
| `ExponentialRosenbrock/Convergence` | 20 | Stiff Convergence Theory for Exponential Rosenbrock Methods and `epi3` Order Reduction |
| `ExponentialRosenbrock/Defs` | 107 | Explicit Exponential Rosenbrock Methods, $\varphi$-Weights, and Canonical Schemes |
| `ExponentialRosenbrock/OrderConditions` | 31 | Stiff Order Conditions and Classification of Exponential Rosenbrock Methods |
| `ExponentialRosenbrock/OrderFive` | 23 | Stiff Order-Five Operator Factorizations and Banach-Space Convergence of `exprb53` |
| `ExtendedButcherTableau` | 91 | Extended Butcher Tableaux and Multiderivative Runge–Kutta Methods |
| `FaaDiBrunoButcher` | 89 | Faà-di-Bruno Butcher Trees, General-Order Conditions, and Canonical Runge–Kutta Tableaus |
| `FilteredTrigonometric` | 139 | Filtered Trigonometric Integrators and Harmonic-Oscillator Energy Analysis |
| `ForceGradient` | 118 | Force-Gradient and Hessian-Free Symplectic Integrators |
| `ForwardEuler` | 31 | Forward Euler Truncation and Global Error on Invariant Domains |
| `ForwardEulerError` | 23 | Localized First-Order Convergence of the Forward Euler Method |
| `ForwardEulerErrorExt` | 13 | Local Truncation and Global Error Bounds for the Forward Euler Method |
| `FractionalL1` | 56 | Fractional L1 Caputo Time-Stepping Operators, Discrete Coercivity, and Complementary Kernels |
| `FractionalL1Gronwall` | 12 | Discrete Fractional L1 Gronwall Inequalities and Mittag-Leffler Lower Barriers |
| `FractionalStep` | 76 | General Two-Split Fractional-Step Methods, Order Conditions, and Adjoint Invariance |
| `GaussCollocation` | 22 | Gauss–Legendre Collocation Runge–Kutta Methods and Petrov–Galerkin Equivalence |
| `GaussRungeKutta` | 45 | Gauss–Legendre Runge–Kutta Stability, Linear Propagators, and Symplectic Structure |
| `GegenbauerStabilized` | 63 | Gegenbauer-Stabilized Explicit Runge–Kutta Methods (RKG2) |

### Adaptive Sub-Stepped Forward Euler and Combined-Step Strang Splitting

`PaperLib.NumericalAnalysis.TimeIntegration.AdaptiveSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/AdaptiveSplitting.lean) · 62 public theorems · 4 definitions · 789 lines

Abstract symmetric Strang operator splitting, combined interior step telescoping (half-step fusion and interior-step merging), bridges to `TauCeti.Semigroups.StronglyContinuousSemigroup.strangStep` and `StronglyContinuousGroup.strangStep`, uniform and state-adaptive forward Euler sub-stepping with exact half-step additivity and CFL strong-stability preservation, Lipschitz and exponential stability estimates on normed spaces, and non-commutativity, accuracy, and sharpness results on `[Nontrivial E]`.

**Main declarations**

- `strangSplitStep`, `strangCombinedInteriorStep`, `strangSplitStep_eq_comp`, `strangSplitStep_congr`, `strangSplitStep_iterate_eq_fused`, `strangSplitStep_iterate_eq_combined`, `strangSplitStep_iterate_eq_combined_of_pos`, `strangSplitStep_iterate_le_of_mono`: abstract symmetric Strang splitting and exact combined interior step telescoping over arbitrary horizons.
- `TauCeti.Semigroups.strangSplitStep_realOperator_eq`, `TauCeti.Semigroups.strangCombinedInteriorStep_realOperator_eq`, `TauCeti.Semigroups.strangSplitStep_realOperator_iterate_eq_pow`, `TauCeti.Semigroups.strangSplitStep_realOperator_iterate_eq_combined`, `TauCeti.Semigroups.StronglyContinuousSemigroup.strangStep_pow_succ_eq_comp`, `TauCeti.Semigroups.strangSplitStep_group_eq`, `TauCeti.Semigroups.strangSplitStep_group_iterate_eq_combined`: bridges between abstract Strang splitting and `C₀`-semigroup / `C₀`-group propagators.
- `substepForwardEuler`, `substepForwardEuler_iterate_div`, `substepForwardEuler_half_comp`, `substepForwardEuler_smul_id`, `substepForwardEuler_id`, `strangSplitStep_substepForwardEuler_iterate_eq_combined`, `substepForwardEuler_strong_stability`, `adaptiveSubstepForwardEuler`, `adaptiveSubstepForwardEuler_const_selector`, `adaptiveSubstepForwardEuler_eq_forwardEulerStep_of_eq_one`, `strangSplitStep_adaptiveSubstepForwardEuler_iterate_eq_combined`, `adaptiveSubstepForwardEuler_strong_stability`: uniform and state-adaptive forward Euler sub-stepping, exact half-step additivity, Strang telescoping, and CFL strong stability.
- `norm_strangSplitStep_sub_le`, `norm_strangSplitStep_iterate_sub_le`, `norm_strangSplitStep_iterate_sub_le_exp`, `norm_forwardEulerStep_sub_le`, `norm_forwardEulerStep_sub_le_abs`, `norm_substepForwardEuler_sub_le`, `norm_substepForwardEuler_sub_le_exp`, `norm_adaptiveSubstepForwardEuler_sub_le_of_eq`, `norm_adaptiveSubstepForwardEuler_sub_le_exp_of_eq`, `norm_adaptiveSubstepForwardEuler_sub_fixed_le_exp`, `norm_strangSplitStep_substepForwardEuler_iterate_sub_le`, `norm_strangSplitStep_substepForwardEuler_iterate_sub_le_exp`: Lipschitz and exponential stability estimates on normed groups and real normed vector spaces.
- `substepForwardEuler_two_id_ne_forwardEulerStep_id`, `exists_strangSplitStep_noncomm_witness`, `substepForwardEuler_two_id_local_error_lt`, `substepForwardEuler_lipschitz_sharp_witness`: non-commutativity, separation, accuracy, and sharpness results on nontrivial spaces.

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Strang 1968](https://doi.org/10.1137/0705041), *On the Construction and Comparison of Difference Schemes*


### Block Operators and Multicomponent Additive Splitting on Hilbert Spaces

`PaperLib.NumericalAnalysis.TimeIntegration.AdditiveSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/AdditiveSplitting.lean) · 70 public theorems · 16 definitions · 952 lines

Reusable block-operator decomposition and multicomponent additive splitting theory on finite `L²` direct sums `PiLp 2 H` and finite-dimensional real Hilbert spaces, following Samarskii and Vabishchevich. All results in this module are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. Block operators on `PiLp 2 H`: coordinate orthogonal projectors `NumericalAnalysis.coordProjOp`, entry projections `NumericalAnalysis.blockEntry`, block matrix assembly `NumericalAnalysis.blockMatrixOp`, self-adjointness characterization `NumericalAnalysis.isSelfAdjoint_blockMatrixOp_iff`, diagonal extraction `NumericalAnalysis.diagBlockOp`, strict lower/upper triangular parts `NumericalAnalysis.strictLowerBlockOp` / `NumericalAnalysis.strictUpperBlockOp`, alternating-triangular splittings `NumericalAnalysis.lowerHalfTriangOp` / `NumericalAnalysis.upperHalfTriangOp`, and row/column splittings `NumericalAnalysis.rowSplitOp` / `NumericalAnalysis.colSplitOp`.
2. Multicomponent additive splittings: `A^{1/2}` / `A^{-1/2}` symmetrization `NumericalAnalysis.symmSplitOp`, intertwining for row and column splittings, componentwise splitting schemes `NumericalAnalysis.IsComponentwiseSplittingScheme`, and additive-averaged regularized schemes `NumericalAnalysis.IsRegularizedAdditiveScheme` with stability for `σ ≥ p / 2`.

**Main definitions**

- `NumericalAnalysis.singleCLM`: continuous linear coordinate inclusion `H i →L[ℝ] PiLp 2 H`.
- `NumericalAnalysis.coordProjOp`: coordinate orthogonal projector onto the `i`-th summand of `PiLp 2 H`.
- `NumericalAnalysis.blockEntry`: the `(i, j)`-block operator entry `H j →L[ℝ] H i` of an operator on `PiLp 2 H`.
- `NumericalAnalysis.rowSplitOp`, `NumericalAnalysis.colSplitOp`: row- and column-splitting summands `coordProjOp H i ∘L A` and `A ∘L coordProjOp H i`.
- `NumericalAnalysis.blockMatrixOp`: assembly of a block operator on `PiLp 2 H` from entry operators.
- `NumericalAnalysis.diagBlockOp`, `NumericalAnalysis.strictLowerBlockOp`, `NumericalAnalysis.strictUpperBlockOp`: diagonal, strict lower-triangular, and strict upper-triangular parts of a block operator.
- `NumericalAnalysis.lowerHalfTriangOp`, `NumericalAnalysis.upperHalfTriangOp`: alternating triangular summands `L + (1 / 2) • D` and `(1 / 2) • D + U`.
- `NumericalAnalysis.IsComponentwiseSplittingScheme`: sequential substep predicate for componentwise splitting schemes.
- `NumericalAnalysis.IsRegularizedAdditiveStep`, `NumericalAnalysis.IsRegularizedAdditiveScheme`, `NumericalAnalysis.regularizedAuxSubstep`: regularized additive operator-difference scheme and its auxiliary additive-averaged substeps.
- `NumericalAnalysis.symmSplitOp`: square-root symmetrization `CFC.sqrt A ∘L R ∘L CFC.sqrt A`.

**Main results**

- `NumericalAnalysis.sum_coordProjOp_eq_one`, `NumericalAnalysis.coordProjOp_nonneg`, `NumericalAnalysis.blockMatrixOp_blockEntry`, `NumericalAnalysis.sum_rowSplitOp_eq`, `NumericalAnalysis.sum_colSplitOp_eq`: resolution of the identity and block reconstruction.
- `NumericalAnalysis.isSelfAdjoint_blockMatrixOp_iff`, `NumericalAnalysis.IsPosDefOp.diagBlockOp`, `NumericalAnalysis.eq_strictLower_add_diag_add_strictUpper`, `NumericalAnalysis.lowerHalfTriangOp_add_upperHalfTriangOp`, `NumericalAnalysis.lowerHalfTriangOp_adjoint_of_isSelfAdjoint`: adjoints and triangular decompositions.
- `NumericalAnalysis.componentwiseSplitting_stability`: unconditional stability of componentwise splitting for `σ ≥ 1 / 2`.
- `NumericalAnalysis.regularizedAdditiveStep_eq_average`, `NumericalAnalysis.isRegularizedAdditiveStep_rowSplit_iff`, `NumericalAnalysis.isRegularizedAdditiveStep_colSplit_iff`, `NumericalAnalysis.regularizedAdditive_stability`: additive-averaged representation, `A^{1/2}` / `A^{-1/2}` symmetrization equivalence, and unconditional stability for `σ ≥ p / 2`.

**Sources**: [Vabishchevich 2013](https://doi.org/10.1515/9783110321463), *Additive Operator-Difference Schemes: Splitting Schemes*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*


### Linear Stability Functions, Algebraic $B$-Stability, and Symplectic Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.AlgebraicStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/AlgebraicStability.lean) · 64 public theorems · 10 definitions · 1,044 lines

Flags: 1 formalization caveat

Complex stability functions, Burrage–Butcher nonlinear $B$-stability, symplectic Runge–Kutta maps, and Poincaré modified-Hamiltonian potentials.

**Main declarations**

- `ButcherTableau.stabilityPencil`, `ButcherTableau.stabilityFunction`, `ButcherTableau.IsAStable`, `ButcherTableau.IsLStable`, `ButcherTableau.burrageButcherMatrix`, `ButcherTableau.IsAlgebraicallyStable`, `ButcherTableau.IsSymplecticTableau`.
- `Matrix.det_one_add_vecMulVec`, `ButcherTableau.stabilityFunction_eq_det_div`, `ButcherTableau.tendsto_stabilityFunction_cobounded_zero`.
- `ButcherTableau.norm_stageOut_sub_sq`, `Matrix.PosSemidef.sum_inner_nonneg`, `ButcherTableau.norm_stageOut_sub_le_of_dissipative`, `ButcherTableau.IsAlgebraicallyStable.isAStable`.
- `ButcherTableau.IsSymplecticTableau.bilinear_stageOut_self`, `infinitesimally_symplectic_of_hamiltonian`, `ButcherTableau.IsSymplecticTableau.omega_fderiv_stageOut`, `canonicalSymplecticForm`, `ButcherTableau.IsSymplecticTableau.darboux_fderiv_stageOut`, `exists_modifiedHamiltonian_on_convex`, `eqOn_of_fderiv_eq_on_convex`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Burrage & Butcher 1979](https://doi.org/10.1137/0716004), *Stability Criteria for Implicit Runge–Kutta Methods*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*


### Order-One Consistency, Stage Barriers, and Autonomous Taylor Asymptotics

`PaperLib.NumericalAnalysis.TimeIntegration.AutonomousTaylor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/AutonomousTaylor.lean) · 42 public theorems · 1 definitions · 1,132 lines

Asymptotic consistency characterizations and quantitative $O(h)$ global convergence for general explicit Runge–Kutta Butcher tableaus, linear-autonomous and classical stage-order barriers, Kutta's classical 3-stage 3rd-order explicit tableau, and derivative-recovery / jet-vanishing local-order equivalences for `ODE.autonomousJet` and `ODE.autonomousTaylorStep` on real normed and Banach spaces.

**Main declarations**

- **Explicit RK stage continuity, consistency `iff`, and $O(h)$ global convergence**: `ButcherTableau.continuous_explicitStages`, `ButcherTableau.tendsto_explicitStages_zero`, `ButcherTableau.isLittleO_smul_explicitStages_sub`, `ButcherTableau.norm_explicitStages_sub_self_le`, `ButcherTableau.isLittleO_explicitStep_sub_of_isOrderOne`, `ButcherTableau.isLittleO_localTruncationDefect_flowOfLipschitz_of_isOrderOne`, `ButcherTableau.isOrderOne_of_isLittleO_const`, `ButcherTableau.isOrderOne_iff_forall_isLittleO`, `ButcherTableau.isOrderOne_iff_forall_flowOfLipschitz_isLittleO`, `ButcherTableau.exists_isOrderOne_explicitStep_isLittleO_and_not`, `ButcherTableau.norm_localTruncationDefect_explicitStep_le`, `ButcherTableau.norm_explicitStep_iterate_sub_flowOfLipschitz_le`, `ButcherTableau.exists_explicitStep_iterate_sub_flowOfLipschitz_le`.
- **Stage-order barriers and Kutta's classical 3-stage RK3 tableau**: `ButcherTableau.not_isLinearAutonomousOrder_of_lt`, `ButcherTableau.not_isLittleO_explicitStep_linear_of_isExplicit`, `ButcherTableau.exists_not_isLittleO_explicitStep_linear_of_isExplicit`, `ButcherTableau.not_isOrderThree_of_two_stage`, `ButcherTableau.IsOrderThree.isLinearAutonomousOrder_three`, `ButcherTableau.kuttaRK3Tableau`, `ButcherTableau.kuttaRK3Tableau_def`, `ButcherTableau.kuttaRK3Tableau_matrix_apply`, `ButcherTableau.kuttaRK3Tableau_weights_apply`, `ButcherTableau.kuttaRK3Tableau_nodes_apply`, `ButcherTableau.kuttaRK3Tableau_isExplicit`, `ButcherTableau.kuttaRK3Tableau_isNodeConsistent`, `ButcherTableau.kuttaRK3Tableau_isOrderThree`, `ButcherTableau.kuttaRK3Tableau_isLinearAutonomousOrder_three`, `ButcherTableau.not_kuttaRK3Tableau_isLinearAutonomousOrder_four`, `ButcherTableau.kuttaRK3Tableau_rowSumNorm`, `ButcherTableau.kuttaRK3Tableau_weightNorm`.
- **Jet-vanishing order equivalence and asymptotic API for `ODE.autonomousJet` / `ODE.autonomousTaylorStep`**: `ODE.autonomousJet_two_of_hasFDerivAt`, `ODE.autonomousJet_succ_pi_apply`, `ODE.contDiff_of_hasDerivAt_autonomous`, `ODE.iteratedDeriv_flowOfLipschitz_eq_autonomousJet`, `ODE.contDiff_autonomousTaylorStep`, `ODE.iteratedDeriv_autonomousTaylorStep_zero_of_le`, `ODE.iteratedDeriv_autonomousTaylorStep_zero_of_gt`, `NumericalAnalysis.forall_iteratedDeriv_zero_iff_isBigO_pow`, `ODE.isBigO_autonomousTaylorStep_sub_of_iteratedDeriv_eq`, `ODE.isBigO_autonomousTaylorStep_sub_of_hasDerivAt`, `ODE.isBigO_autonomousTaylorStep_sub_flowOfLipschitz`, `ODE.autonomousJet_id`, `ODE.exists_autonomousTaylorStep_isBigO_and_not_succ`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Averaged Vector Field (AVF) Method, Energy Preservation, and Quadrature Exactness

`PaperLib.NumericalAnalysis.TimeIntegration.AveragedVectorField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/AveragedVectorField.lean) · 50 public theorems · 7 definitions · 941 lines

Geometric numerical integration theory for the Averaged Vector Field (AVF) method on real normed and inner product spaces: core step definitions, time-symmetry, affine equivariance, exact Hamiltonian conservation for constant skew-adjoint operators and skew-symmetric matrices, closed-form chord monomial integrals, Simpson quadrature exactness along cubic chords, and concrete examples and counterexamples (quartic oscillator, implicit midpoint energy drift, and non-constant skew-matrix counterexample).

**Main definitions**

- `PaperLib.NumericalAnalysis.avfMap`: the averaged vector field map `∫ ξ in (0 : ℝ)..1, f ((1 - ξ) • x + ξ • x')` along the chord from `x` to `x'`.
- `PaperLib.NumericalAnalysis.IsAVFStep`: the AVF step relation `x' = x + h • avfMap f x x'`.
- `PaperLib.NumericalAnalysis.quarticOscillatorHamiltonian`, `PaperLib.NumericalAnalysis.quarticOscillatorField`: planar quartic oscillator Hamiltonian and vector field.
- `PaperLib.NumericalAnalysis.nonConstantSkewHamiltonian`, `PaperLib.NumericalAnalysis.nonConstantSkewMatrix`, `PaperLib.NumericalAnalysis.nonConstantSkewField`: planar counterexample with a state-dependent skew-symmetric structure matrix.

**Main results**

- Core AVF properties, time-symmetry, and affine equivariance: `PaperLib.NumericalAnalysis.avfMap_self`, `PaperLib.NumericalAnalysis.avfMap_pi_apply`, `PaperLib.NumericalAnalysis.isAVFStep_zero`, `PaperLib.NumericalAnalysis.isAVFStep_iff_div`, `PaperLib.NumericalAnalysis.avfMap_comm`, `PaperLib.NumericalAnalysis.isAVFStep_swap_iff`, `PaperLib.NumericalAnalysis.exists_isAVFStep_and_not`, `PaperLib.NumericalAnalysis.avfMap_comp_affine`, `PaperLib.NumericalAnalysis.IsAVFStep.map_affine`.
- Exact Hamiltonian energy conservation: `PaperLib.NumericalAnalysis.IsAVFStep.inner_hamiltonian_eq`, `PaperLib.NumericalAnalysis.IsAVFStep.inner_hamiltonian_eq_of_continuous`, `PaperLib.NumericalAnalysis.IsAVFStep.matrix_hamiltonian_eq`.
- Chord monomial integrals and Simpson exactness: `PaperLib.NumericalAnalysis.integral_one_sub_pow_mul_pow`, `PaperLib.NumericalAnalysis.integral_chord_pow`, `PaperLib.NumericalAnalysis.integral_chord_pow_one`, `PaperLib.NumericalAnalysis.integral_chord_pow_two`, `PaperLib.NumericalAnalysis.integral_chord_pow_three`, `PaperLib.NumericalAnalysis.avfMap_affine`, `PaperLib.NumericalAnalysis.avfMap_cubic_eq_simpson`, `PaperLib.NumericalAnalysis.continuousLinearMap_avfMap_cubic_eq_simpsonAvg`, `PaperLib.NumericalAnalysis.avfMap_real_cubic_eq_simpsonAvg`.
- Concrete non-vacuity and sharpness witnesses: `PaperLib.NumericalAnalysis.quarticOscillator_isAVFStep_iff`, `PaperLib.NumericalAnalysis.quarticOscillator_hamiltonian_eq`, `PaperLib.NumericalAnalysis.exists_quarticOscillator_avfStep`, `PaperLib.NumericalAnalysis.quarticOscillator_implicitMidpoint_ne`, `PaperLib.NumericalAnalysis.exists_quarticOscillator_implicitMidpoint_ne`, `PaperLib.NumericalAnalysis.nonConstantSkewField_isAVFStep`, `PaperLib.NumericalAnalysis.nonConstantSkew_hamiltonian_drift`, `PaperLib.NumericalAnalysis.nonConstantSkew_hamiltonian_ne`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Quispel & McLaren 2008](https://doi.org/10.1088/1751-8113/41/4/045206), *A new class of energy-preserving numerical integration methods*; [McLachlan, Quispel & Robidoux 1999](https://doi.org/10.1098/rsta.1999.0363), *Geometric integration using discrete gradients*


### Multinomial Tree Assignments and Butcher Composition Product

`PaperLib.NumericalAnalysis.TimeIntegration.BSeries.Assignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/BSeries/Assignment.lean) · 18 public theorems · 6 definitions · 1,016 lines

Valid tree assignment matrices `IsTreeAssignment` / `treeAssignments`, the multinomial assignment decomposition of Connes--Kreimer pruning on grafted multisets (`pruning_graft_sum_smul`), the nonemptiness characterization of the subtree partial order (`nonempty_treeAssignments_iff_le`), and the Butcher composition product `butcherMul`, identity character `butcherId`, and recursive right inverse `butcherInv` on `BSeriesMap` and `butcherSpace`.

**Main declarations**

- `PaperLib.NumericalAnalysis.BSeries.IsTreeAssignment`, `PaperLib.NumericalAnalysis.BSeries.treeAssignments`, `PaperLib.NumericalAnalysis.BSeries.mem_treeAssignments`, `PaperLib.NumericalAnalysis.BSeries.pruning_graft_sum_smul`, `PaperLib.NumericalAnalysis.BSeries.nonempty_treeAssignments_iff_le`: multinomial tree assignment matrices and the assignment decomposition of Connes--Kreimer pruning.
- `PaperLib.NumericalAnalysis.BSeries.butcherMul`, `PaperLib.NumericalAnalysis.BSeries.butcherId`, `PaperLib.NumericalAnalysis.BSeries.butcherInv`, `PaperLib.NumericalAnalysis.BSeries.butcherMul_mem_butcherSpace`, `PaperLib.NumericalAnalysis.BSeries.butcherInv_mem_butcherSpace`, `PaperLib.NumericalAnalysis.BSeries.butcherId_butcherMul`, `PaperLib.NumericalAnalysis.BSeries.butcherMul_butcherId`, `PaperLib.NumericalAnalysis.BSeries.butcherMul_butcherInv`, `PaperLib.NumericalAnalysis.BSeries.eq_butcherInv_of_butcherMul_eq_butcherId`: Butcher composition product, identity character, and unique right inverse on normalized B-series characters.

**Sources**: [Butcher 1972](https://doi.org/10.1090/s0025-5718-1972-0305608-0), *An Algebraic Theory of Integration Methods*; [Hairer & Wanner 1974](https://doi.org/10.1007/bf02268387), *On the Butcher group and general multi-value methods*; [Chartier, Hairer & Vilmart 2010](https://doi.org/10.1007/s10208-010-9065-1), *Algebraic Structures of B-series*; [Connes & Kreimer 1998](https://doi.org/10.1007/s002200050499), *Hopf Algebras, Renormalization and Noncommutative Geometry*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Formal B-Series and Formal B-Series Composition on Real Normed Spaces

`PaperLib.NumericalAnalysis.TimeIntegration.BSeries.Composition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/BSeries/Composition.lean) · 24 public theorems · 3 definitions · 306 lines

Formal B-series `bseriesSeries f a y₀ ∈ HahnSeries ℕ E` associated with a vector field `f : E → E`, a B-series coefficient map `a : BSeriesMap`, and a base point `y₀ : E` on a real normed space `E`, together with formal B-series composition `bseriesComposition f a b y₀ ∈ HahnSeries ℕ E`, degree-by- degree coefficient formulas, truncation invariance, linearity, and identity laws.

**Main declarations**

- `PaperLib.NumericalAnalysis.BSeries.bseriesTerm`, `PaperLib.NumericalAnalysis.BSeries.bseriesSeries`, `PaperLib.NumericalAnalysis.BSeries.coeff_bseriesSeries_zero`, `PaperLib.NumericalAnalysis.BSeries.coeff_bseriesSeries_succ`, `PaperLib.NumericalAnalysis.BSeries.coeff_bseriesSeries_one`, `PaperLib.NumericalAnalysis.BSeries.coeff_bseriesSeries_eq_sum_treesLeOrder`, `PaperLib.NumericalAnalysis.BSeries.bseriesSeries_zero`, `PaperLib.NumericalAnalysis.BSeries.bseriesSeries_add`, `PaperLib.NumericalAnalysis.BSeries.bseriesSeries_smul`, `PaperLib.NumericalAnalysis.BSeries.bseriesSeries_sub`, `PaperLib.NumericalAnalysis.BSeries.bseriesSeries_butcherId`, `PaperLib.NumericalAnalysis.BSeries.bseriesSeries_coeff_eq_of_eq_on_treesLeOrder`: formal B-series in step size `HahnSeries ℕ E`, degree coefficients, finite truncation sum, linearity, unit law, and truncation agreement.
- `PaperLib.NumericalAnalysis.BSeries.bseriesComposition`, `PaperLib.NumericalAnalysis.BSeries.coeff_bseriesComposition_zero`, `PaperLib.NumericalAnalysis.BSeries.coeff_bseriesComposition_succ`, `PaperLib.NumericalAnalysis.BSeries.coeff_bseriesComposition_succ_eq_sum_treesLeOrder`, `PaperLib.NumericalAnalysis.BSeries.bseriesComposition_zero_right`, `PaperLib.NumericalAnalysis.BSeries.bseriesComposition_add_right`, `PaperLib.NumericalAnalysis.BSeries.bseriesComposition_smul_right`, `PaperLib.NumericalAnalysis.BSeries.bseriesComposition_sub_right`, `PaperLib.NumericalAnalysis.BSeries.bseriesComposition_butcherId_left`, `PaperLib.NumericalAnalysis.BSeries.bseriesComposition_butcherId_right`: formal B-series composition via formal Taylor evaluation of elementary differentials, degree-by-degree truncation, right-linearity, and left and right identity laws.

**Sources**: [Hairer & Wanner 1974](https://doi.org/10.1007/bf02268387), *On the Butcher group and general multi-value methods*; [Chartier, Hairer & Vilmart 2010](https://doi.org/10.1007/s10208-010-9065-1), *Algebraic Structures of B-series*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Elementary Differentials, Tree Stumps, Formal Taylor Evaluation, and Jet Compatibility

`PaperLib.NumericalAnalysis.TimeIntegration.BSeries.ElementaryDiff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/BSeries/ElementaryDiff.lean) · 63 public theorems · 12 definitions · 1,024 lines

Higher Fréchet derivative permutation symmetry over `ℝ`, Butcher elementary differentials and `n`-stump differentials on general real normed spaces, formal power series in the step size via `HahnSeries ℕ M`, formal multilinear Cauchy evaluation, formal Taylor evaluation over positive integer compositions, the one-dimensional polynomial jet formula via Faà di Bruno's theorem, and compatibility of formal Taylor evaluation with continuous multilinear map evaluation and tree grafting.

**Main declarations**

- `PaperLib.NumericalAnalysis.BSeries.iteratedFDeriv_comp_perm`, `PaperLib.NumericalAnalysis.BSeries.iteratedFDeriv_comp_perm_of_contDiff_infty`: permutation symmetry of higher Fréchet derivatives over `ℝ`.
- `PaperLib.NumericalAnalysis.BSeries.elementaryDiff`, `PaperLib.NumericalAnalysis.BSeries.elementaryDiff_tau`, `PaperLib.NumericalAnalysis.BSeries.elementaryDiff_graft_ofFn`, `PaperLib.NumericalAnalysis.BSeries.contDiff_elementaryDiff`: recursive elementary differentials `𝐅_f(t) : E → E` on unlabelled rooted trees and their `C^∞` smoothness.
- `PaperLib.NumericalAnalysis.BSeries.treeStump`, `PaperLib.NumericalAnalysis.BSeries.stumpDiff`, `PaperLib.NumericalAnalysis.BSeries.stumpDiff_tau`, `PaperLib.NumericalAnalysis.BSeries.stumpDiff_zero_apply`, `PaperLib.NumericalAnalysis.BSeries.stumpDiff_graft_ofFn`, `PaperLib.NumericalAnalysis.BSeries.stumpDiff_apply_elementaryDiff`: `n`-stump grafting `t *^n` and continuous `n`-multilinear stump differentials `𝐅_f(t *^n)(y₀) : E [×n]→L[ℝ] E`.
- `PaperLib.NumericalAnalysis.BSeries.ofCoeff`, `PaperLib.NumericalAnalysis.BSeries.constSeries`, `PaperLib.NumericalAnalysis.BSeries.hPowSMul`, `PaperLib.NumericalAnalysis.BSeries.formalMultilinearEval`, `PaperLib.NumericalAnalysis.BSeries.posCompositions`, `PaperLib.NumericalAnalysis.BSeries.formalTaylorEval`: formal series in step size `HahnSeries ℕ M`, degree shifts, formal multilinear Cauchy evaluation, positive integer compositions, and formal Taylor evaluation.
- `PaperLib.NumericalAnalysis.BSeries.jetPoly`, `PaperLib.NumericalAnalysis.BSeries.coeff_formalTaylorEval_eq_iteratedDeriv`, `PaperLib.NumericalAnalysis.BSeries.coeff_formalTaylorEval_eq_iteratedDeriv_self`, `PaperLib.NumericalAnalysis.BSeries.formalTaylorEval_clm_apply`, `PaperLib.NumericalAnalysis.BSeries.formalTaylorEval_multilinear_apply`, `PaperLib.NumericalAnalysis.BSeries.formalTaylorEval_elementaryDiff_graft_ofFn`: polynomial jet formula, Leibniz compatibility for continuous linear/multilinear maps, and formal tree-grafting recurrence.

**Sources**: [Butcher 1972](https://doi.org/10.1090/s0025-5718-1972-0305608-0), *An Algebraic Theory of Integration Methods*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Chartier, Hairer & Vilmart 2010](https://doi.org/10.1007/s10208-010-9065-1), *Algebraic Structures of B-series*; [Leipnik & Pearce 2007](https://doi.org/10.1017/s1446181100003527), *The multivariate Faà di Bruno formula and multivariate Taylor expansions with explicit integral remainder term*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Subtree Poset, Connes--Kreimer Pruning, and Automorphism Orbits

`PaperLib.NumericalAnalysis.TimeIntegration.BSeries.Pruning` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/BSeries/Pruning.lean) · 78 public theorems · 22 definitions · 996 lines

Root-preserving arborescence embeddings, ancestor-closed rooted sub-arborescences, complement forests, the subtree partial order on unlabelled Butcher trees, Connes--Kreimer / Butcher pruning, free automorphism-group orbits on embeddings, and the symmetric cherry-tree benchmark.

**Main declarations**

- `PaperLib.NumericalAnalysis.BSeries.RootEmbedding`, `PaperLib.NumericalAnalysis.BSeries.FiniteArborescence.IsRootedSubarborescence`, `PaperLib.NumericalAnalysis.BSeries.FiniteArborescence.inducedArborescence`, `PaperLib.NumericalAnalysis.BSeries.rootedSubarborescencesOf`, `PaperLib.NumericalAnalysis.BSeries.FiniteArborescence.descendantArborescence`, `PaperLib.NumericalAnalysis.BSeries.FiniteArborescence.orphanedRoots`, `PaperLib.NumericalAnalysis.BSeries.complementForest`, `PaperLib.NumericalAnalysis.BSeries.forestOrder_complementForest_add_card`: root-preserving embeddings, rooted sub-arborescences, orphaned roots, and induced complement forests.
- `PaperLib.NumericalAnalysis.BSeries.instPartialOrderRootedTree`, `PaperLib.NumericalAnalysis.BSeries.subtreesOf`, `PaperLib.NumericalAnalysis.BSeries.pruning`, `PaperLib.NumericalAnalysis.BSeries.pruningOpt`, `PaperLib.NumericalAnalysis.BSeries.embeddingPruningSum`, `PaperLib.NumericalAnalysis.BSeries.card_rootEmbedding_eq`, `PaperLib.NumericalAnalysis.BSeries.pruning_toRootedTree_eq_sum`, `PaperLib.NumericalAnalysis.BSeries.embeddingPruningSum_eq_symmetry_smul_pruning`, `PaperLib.NumericalAnalysis.BSeries.pruning_eq_inv_symmetry_smul_embeddingPruningSum`, `PaperLib.NumericalAnalysis.BSeries.pruning_self`, `PaperLib.NumericalAnalysis.BSeries.pruning_tau`, `PaperLib.NumericalAnalysis.BSeries.pruning_tau_eq_children`, `PaperLib.NumericalAnalysis.BSeries.forestEval_pruning_tau`: subtree partial order, Connes--Kreimer pruning, free automorphism orbit formulas, and base identities.
- `PaperLib.NumericalAnalysis.BSeries.cherryTree`, `PaperLib.NumericalAnalysis.BSeries.order_cherryTree`, `PaperLib.NumericalAnalysis.BSeries.symmetryNat_cherryTree`, `PaperLib.NumericalAnalysis.BSeries.pruning_cherryTree_self`, `PaperLib.NumericalAnalysis.BSeries.embeddingPruningSum_cherryTree_self`, `PaperLib.NumericalAnalysis.BSeries.embeddingPruningSum_cherryTree_ne_pruning`: symmetric cherry-tree benchmark showing the automorphism-orbit divisor `σ([τ²]) = 2`.

**Sources**: [Connes & Kreimer 1998](https://doi.org/10.1007/s002200050499), *Hopf Algebras, Renormalization and Noncommutative Geometry*; [Chartier, Hairer & Vilmart 2010](https://doi.org/10.1007/s10208-010-9065-1), *Algebraic Structures of B-series*; [Butcher 1972](https://doi.org/10.1090/s0025-5718-1972-0305608-0), *An Algebraic Theory of Integration Methods*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Butcher Rooted Trees, Arborescence Realizations, Symmetry, and the Forest Algebra

`PaperLib.NumericalAnalysis.TimeIntegration.BSeries.RootedTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/BSeries/RootedTree.lean) · 119 public theorems · 59 definitions · 1,493 lines

Unlabelled finite rooted trees, edge-preserving equivalences and automorphism groups of finite directed out-arborescences, free multiset grafting, bounded-order finiteness, tree symmetry factors, the commutative forest algebra, normalized Butcher characters, derivative maps, and unique homomorphic extensions to the forest algebra.

**Main definitions and results**

- `FiniteArborescence`, `FiniteArborescence.edge`, `ArborescenceEquiv`, `ArborescenceAut`, `FiniteArborescence.depth`, `FiniteArborescence.card_edges_add_one`, `ArborescenceEquiv.map_root`, `FiniteArborescence.graftFamily`: finite directed out-arborescences, depth grading, edge-count identity, root preservation, automorphisms, and indexed grafting.
- `RootedTree`, `graft`, `RootedTree.children`, `tau`, `RootedTree.induction_on`, `RootedTree.order`, `treesOfOrder`, `treesLeOrder`, `RootedTree.Vertex`, `RootedTree.toArborescence`, `FiniteArborescence.toRootedTree`, `nonempty_arborescenceEquiv_iff`: unlabelled rooted trees, grafting equivalence, induction, bounded-order finiteness, and the arborescence-tree bridge.
- `RootedTree.symmetryNat`, `RootedTree.symmetry`, `symmetryNat_graft`, `symmetryNat_graft_sum_smul`, `symmetry_graft`, `symmetry_graft_sum_smul`, `card_arborescenceAut_eq_symmetryNat`: integer/real symmetry factors and automorphism-group count.
- `Forest`, `forestOrder`, `ForestSpace`, `ofForest`, `ofTree`, `BSeriesMap`, `butcherSpace`, `derivMap`, `forestEval`, `existsUnique_forestSpace_algHom`: forests, the forest algebra, the Butcher hyperplane, derivative maps, and unique homomorphic extension.

**Sources**: [Butcher 1972](https://doi.org/10.1090/s0025-5718-1972-0305608-0), *An Algebraic Theory of Integration Methods*; [Connes & Kreimer 1998](https://doi.org/10.1007/s002200050499), *Hopf Algebras, Renormalization and Noncommutative Geometry*; [Chartier, Hairer & Vilmart 2010](https://doi.org/10.1007/s10208-010-9065-1), *Algebraic Structures of B-series*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Backward Finite-Difference Quotients, Grid L² Stability, and Taylor Remainders

`PaperLib.NumericalAnalysis.TimeIntegration.BackwardDifference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/BackwardDifference.lean) · 26 public theorems · 1 definitions · 527 lines

Flags: 1 formalization caveat

This module introduces the backward finite-difference quotient operator `backwardDiffQuot` on vector-valued curves $w : \mathbb{R} \to E$ and establishes single-interval and uniform time-grid $L^2$ stability bounds for $C^1$ Banach-space curves together with the exact backward Taylor integral remainder identity and sharp $\frac{1}{3} (\Delta t)^2$ backward-Euler truncation error estimates for $C^2$ Banach-space and scalar curves.

**Main declarations**

- `backwardDiffQuot`, `backwardDiffQuot_def`, `backwardDiffQuot_apply`, `backwardDiffQuot_add`, `backwardDiffQuot_neg`, `backwardDiffQuot_sub`, `backwardDiffQuot_smul`, `backwardDiffQuot_const`, `smul_backwardDiffQuot`, `backwardDiffQuot_real_eq_div`: backward finite-difference quotient and its $\mathbb{R}$-linear and scalar-division API.
- `norm_sub_sq_le_sub_mul_integral_norm_deriv_sq`, `sum_norm_sub_sq_le_mul_integral_norm_deriv_sq`, `mul_sum_norm_backwardDiffQuot_sq_le_integral_norm_deriv_sq_of_contDiffOn`, `mul_sum_norm_backwardDiffQuot_sq_le_integral_norm_deriv_sq`, `pow_three_mul_sum_norm_backwardDiffQuot_sq_le_of_contDiffOn`, `pow_three_mul_sum_norm_backwardDiffQuot_sq_le`, `mul_sum_norm_sub_sq_le_sq_mul_integral_norm_deriv_sq`: single-interval and uniform time-grid $L^2$ bounds for $C^1$ Banach-space curves.
- `sub_smul_derivWithin_sub_eq_integral`, `norm_backwardDiffQuot_sub_deriv_sq_le`, `mul_sum_norm_backwardDiffQuot_sub_deriv_sq_le_third_of_contDiffOn`, `mul_sum_norm_backwardDiffQuot_sub_deriv_sq_le_third`, `mul_sum_norm_backwardDiffQuot_sub_deriv_sq_le`: exact backward Taylor integral remainder and sharp $\frac{1}{3} (\Delta t)^2$ backward-Euler truncation remainder bounds on Banach spaces.
- `mul_sum_backwardDiffQuot_sq_le_integral_deriv_sq_of_contDiffOn`, `mul_sum_backwardDiffQuot_sq_le_integral_deriv_sq`, `pow_three_mul_sum_backwardDiffQuot_sq_le`, `mul_sum_backwardDiffQuot_sub_deriv_sq_le_third`, `mul_sum_backwardDiffQuot_sub_deriv_sq_le`: scalar $\mathbb{R}$-valued specializations of the time-grid $L^2$ and Taylor remainder bounds.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*


### Bogacki–Shampine 3(2) Embedded Runge–Kutta Pair

`PaperLib.NumericalAnalysis.TimeIntegration.BogackiShampine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/BogackiShampine.lean) · 35 public theorems · 1 definitions · 307 lines

This module defines the classical 4-stage explicit Bogacki–Shampine 3(2) embedded Runge–Kutta Butcher tableau `NumericalAnalysis.bogackiShampineTableau` (Bogacki and Shampine, 1989) on top of `EmbeddedButcherTableau 4` and establishes its structural, order, First-Same-As-Last (FSAL), and explicit-stage evaluation properties under standard Lean axioms.

**Main declarations**

- `NumericalAnalysis.bogackiShampineTableau`: the 4-stage explicit Bogacki–Shampine 3(2) embedded Runge–Kutta Butcher tableau with nodes `c = (0, 1/2, 3/4, 1)`, primary third-order weights `b = (2/9, 1/3, 4/9, 0)`, and embedded second-order weights `b̂ = (7/24, 1/4, 1/3, 1/8)`.
- `NumericalAnalysis.bogackiShampineTableau_isExplicit`, `NumericalAnalysis.bogackiShampineTableau_isNodeConsistent`, `NumericalAnalysis.bogackiShampineTableau_isStifflyAccurate`: explicitness, node consistency, and stiff accuracy (the First-Same-As-Last property).
- `NumericalAnalysis.bogackiShampineTableau_isOrderOne`, `NumericalAnalysis.bogackiShampineTableau_isOrderTwo`, `NumericalAnalysis.bogackiShampineTableau_isOrderThree`, `NumericalAnalysis.bogackiShampineTableau_embedded_isOrderOne`, `NumericalAnalysis.bogackiShampineTableau_embedded_isOrderTwo`, `NumericalAnalysis.not_bogackiShampineTableau_embedded_isOrderThree`: exact third-order primary Butcher accuracy and strict second-order embedded Butcher accuracy.
- `NumericalAnalysis.bogackiShampineTableau_explicitStages_one`, `NumericalAnalysis.bogackiShampineTableau_explicitStages_two`, `NumericalAnalysis.bogackiShampineTableau_explicitStages_three`, `NumericalAnalysis.bogackiShampineTableau_stageOut_apply`, `NumericalAnalysis.bogackiShampineTableau_embeddedStageOut_apply`, `NumericalAnalysis.bogackiShampineTableau_errorEstimate_apply`, `NumericalAnalysis.bogackiShampineTableau_fsal_stage_eq_stageOut`: closed-form stage equations, primary and embedded readouts, embedded local error estimator, and autonomous FSAL stage reuse.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Bogacki & Shampine 1989](https://doi.org/10.1016/0893-9659(89)90079-7), *A 3(2) pair of Runge–Kutta formulas*


### Boris and Modified Boris Integrators for Lorentz Dynamics

`PaperLib.NumericalAnalysis.TimeIntegration.Boris` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Boris.lean) · 120 public theorems · 21 definitions · 1,426 lines

This module develops continuous-time charged-particle Lorentz dynamics on `EuclideanSpace ℝ (Fin 3)`, parallel and perpendicular magnetic-field projections, the magnetic moment and its strong-field rescaling, the Boris Cayley magnetic rotation isometry, algebraic equivalence between the staggered one-step Boris velocity integrator and the symmetric two-step Boris position scheme, discrete kinetic-power and axial angular momentum conservation laws, the Lubich–Shi modified Boris scheme with grad-B force and parallel velocity initialization, and the perpendicular nondegeneracy operator on `(ℝ ∙ B x)ᗮ`.

**Main definitions**

- `NumericalAnalysis.euclidCross`, `NumericalAnalysis.fieldParallelProj`, `NumericalAnalysis.fieldPerpProj`: continuous bilinear Euclidean cross product and orthogonal magnetic-field projections on `EuclideanSpace ℝ (Fin 3)`.
- `NumericalAnalysis.IsLorentzSolutionOn`, `NumericalAnalysis.magneticMoment`: continuous Lorentz trajectories and the first adiabatic invariant `μ_B(x, v) = ‖v × B(x)‖ ^ 2 / (2 * ‖B(x)‖ ^ 3)`.
- `NumericalAnalysis.borisCayley`: the Boris Cayley magnetic rotation bundled as a linear isometric equivalence on `EuclideanSpace ℝ (Fin 3)`.
- `NumericalAnalysis.borisHalfVelStep`, `NumericalAnalysis.borisCenteredVel`, `NumericalAnalysis.borisSecondDiff`, `NumericalAnalysis.borisForwardVel`, `NumericalAnalysis.IsTwoStepBorisOn`, `NumericalAnalysis.borisTrajectoryPairs`, `NumericalAnalysis.borisTrajectory`: staggered velocity update, symmetric finite-difference operators, two-step Boris predicate, and explicit trajectory rollout.
- `NumericalAnalysis.modifiedBorisForce`, `NumericalAnalysis.modifiedBorisInitVel`, `NumericalAnalysis.IsModifiedBorisOn`, `NumericalAnalysis.modifiedBorisTrajectory`, `NumericalAnalysis.borisNondegeneracyMap`: modified Boris grad-B force, parallel initial velocity, trajectory rollout, and perpendicular nondegeneracy operator on `(ℝ ∙ B x)ᗮ`.

**Main results**

- `NumericalAnalysis.IsLorentzSolutionOn.energy_eq`, `NumericalAnalysis.IsLorentzSolutionOn.angularMomentum_eq`: exact conservation of total energy and axial angular momentum for continuous Lorentz trajectories.
- `NumericalAnalysis.magneticMoment_eq_norm_fieldPerpProj_sq`, `NumericalAnalysis.magneticMoment_inv_smul`: perpendicular-projection identity and strong-field scaling `μ_{(1 / ε) • B₁}(x, v) = ε * μ_{B₁}(x, v)` for `0 < ε`.
- `NumericalAnalysis.borisCayley_eq_iff`, `NumericalAnalysis.borisSecondDiff_eq_iff_borisForwardVel_eq`, `NumericalAnalysis.isTwoStepBorisOn_borisTrajectory`, `NumericalAnalysis.IsTwoStepBorisOn.eq_borisTrajectory`: implicit-midpoint characterization of the Cayley rotation, one-step/two-step Boris equivalence, and rollout existence and uniqueness.
- `NumericalAnalysis.IsTwoStepBorisOn.kinetic_power_step`, `NumericalAnalysis.IsTwoStepBorisOn.angularMomentum_step`, `NumericalAnalysis.IsTwoStepBorisOn.angularMomentum_const`: exact discrete kinetic-power and axial angular momentum conservation laws.
- `NumericalAnalysis.modifiedBorisForce_inv_smul`, `NumericalAnalysis.euclidCross_modifiedBorisInitVel_B`, `NumericalAnalysis.isModifiedBorisOn_modifiedBorisTrajectory`, `NumericalAnalysis.IsModifiedBorisOn.eq_modifiedBorisTrajectory`, `NumericalAnalysis.borisNondegeneracyMap_bijective_of_lt`: strong-field force invariance, well-posedness of modified Boris rollouts, and smallness nondegeneracy criterion.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Hairer & Lubich 2018](https://doi.org/10.1007/s10543-018-0713-1), *Energy behaviour of the Boris method for charged-particle dynamics*


### Stiffly Accurate Boscarino–Pareschi–Russo Type II IMEX Runge–Kutta Tableaus

`PaperLib.NumericalAnalysis.TimeIntegration.BoscarinoIMEX` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/BoscarinoIMEX.lean) · 158 public theorems · 6 definitions · 1,155 lines

Stiffly accurate Type II implicit–explicit (IMEX) Runge–Kutta Butcher tableaus of Boscarino–Pareschi–Russo, featuring non-padded implicit initial stages (`c ≠ ĉ`):

1. The 2-stage, 2nd-order BPR Type II IMEX tableau `bpr2Tableau` with parameter `η = 1 / √2` and coupling parameter `δ = 1 - 1 / (2 * η) = 1 - η = dirk2Nu`.
2. The unique cubic parameter `bpr3Gamma ∈ [2 / 5, 1 / 2]` solving `6 x^3 - 18 x^2 + 9 x - 1 = 0` together with its tight 12-digit rational enclosure.
3. The exact 4-stage, 3rd-order BPR Type II IMEX tableau `bpr3Tableau` in `ℚ[γ]` (implicitly stiffly accurate, DIRK–explicit, satisfying all classical and coupled order-3 IMEX conditions) and its 12-digit decimal approximation `bpr3ApproxTableau` with entrywise distance `< 10 ^ (-9 : ℤ)`.

**Main definitions**

- `bpr2Eta`, `bpr2Delta`, `bpr2Tableau`: 2-stage, 2nd-order BPR Type II IMEX parameter and tableau.
- `bpr3Gamma`, `bpr3Tableau`: unique cubic parameter `γ ∈ [2 / 5, 1 / 2]` and exact 4-stage, 3rd-order BPR Type II IMEX tableau.
- `bpr3ApproxTableau`: 12-digit decimal approximation of `bpr3Tableau`.

**Main results**

- `bpr2Delta_eq_sub_eta`, `bpr2Delta_eq_dirk2Nu`, `bpr2Tableau_implicit_isNodeConsistent`, `bpr2Tableau_explicit_isNodeConsistent`, `bpr2Tableau_isDIRKExplicit`, `bpr2Tableau_isIMEXOrderTwo`, `bpr2Tableau_isIMEXOrderOne`, `not_bpr2Tableau_hasSharedNodes`, `not_bpr2Tableau_isIMEXOrderThree`, `bpr2Tableau_snd_comp_eq_zero`: order, non-shared nodes, and unconditional DAE constraint preservation for `bpr2Tableau`.
- `existsUnique_bpr3Gamma_root`, `bpr3Gamma_mem_Icc`, `bpr3Gamma_poly`, `bpr3Gamma_eq_of_mem_Icc`, `bpr3Gamma_eq_dirk3Nu`, `bpr3Gamma_ne_zero`, `bpr3Gamma_gt`, `bpr3Gamma_lt`: uniqueness, SDIRK identification, and 12-digit rational enclosure for `bpr3Gamma`.
- `bpr3Tableau_implicit_diag`, `bpr3Tableau_implicit_isNodeConsistent`, `bpr3Tableau_explicit_isNodeConsistent`, `bpr3Tableau_isDIRKExplicit`, `bpr3Tableau_isStifflyAccurate`, `not_bpr3Tableau_explicit_isStifflyAccurate`, `bpr3Tableau_isIMEXOrderThree`, `bpr3Tableau_isIMEXOrderTwo`, `bpr3Tableau_isIMEXOrderOne`, `not_bpr3Tableau_hasSharedNodes`, `bpr3Tableau_snd_comp_eq_zero`: stiff accuracy, order-3 IMEX conditions, and unconditional DAE constraint preservation for `bpr3Tableau`.
- `bpr3ApproxTableau_implicit_isNodeConsistent`, `bpr3ApproxTableau_explicit_isNodeConsistent`, `bpr3ApproxTableau_isDIRKExplicit`, `bpr3ApproxTableau_isStifflyAccurate`, `not_bpr3ApproxTableau_hasSharedNodes`, `bpr3ApproxTableau_implicit_matrix_dist_lt`, `bpr3ApproxTableau_implicit_weights_dist_lt`, `bpr3ApproxTableau_implicit_nodes_dist_lt`, `bpr3ApproxTableau_explicit_matrix_dist_lt`, `bpr3ApproxTableau_explicit_weights_dist_lt`, `bpr3ApproxTableau_explicit_nodes_dist_lt`: structural verification and `< 10 ^ (-9 : ℤ)` entrywise perturbation bounds for `bpr3ApproxTableau`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Boscarino, Pareschi & Russo 2013](https://doi.org/10.1137/110842855), *Implicit-Explicit Runge–Kutta Schemes for Hyperbolic Systems and Kinetic Equations in the Diffusion Limit*; [Boscarino 2007](https://doi.org/10.1137/060656929), *Error Analysis of IMEX Runge–Kutta Methods Derived from Differential-Algebraic Systems*


### Non-Autonomous Banach Flows and Hairer–Nørsett–Wanner Runge–Kutta Local Error

`PaperLib.NumericalAnalysis.TimeIntegration.ButcherOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ButcherOrder.lean) · 24 public theorems · 3 definitions · 872 lines

Global Banach-space non-autonomous evolution operators `ODE.nonautoFlow` on `[0, T]` with Cauchy–Lipschitz uniqueness, two-parameter cocycle law, autonomous reduction to `TauCeti.flowOfLipschitz`, and forward Grönwall stability; Faà-di-Bruno elementary-differential jet expansions along ODE orbits and explicit Runge–Kutta stage slopes and increments; Runge–Kutta stage and step autonomization identities on `ℝ × E`; and the Hairer–Nørsett–Wanner general-order `O(h^{p+1})` local truncation error theorem for autonomous and non-autonomous explicit Runge–Kutta schemes of arbitrary Butcher order `p ≥ 1`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ODE.IsBoundedLipschitzNonauto`: standing global spatial Lipschitz, uniform norm bound, and time continuity hypotheses on `[0, T]` for a non-autonomous vector field `F : ℝ → E → E`.
- `ODE.nonautoFlow`: global two-parameter non-autonomous Banach evolution operator on `[0, T]`, guarded outside `[0, T]`.

**Main results**

- `ODE.exists_eq_hasDerivWithinAt_of_isBoundedLipschitzNonauto`, `ODE.nonautoFlow_self`, `ODE.hasDerivWithinAt_nonautoFlow`, `ODE.continuousOn_nonautoFlow`, `ODE.eq_nonautoFlow_of_hasDerivWithinAt`, `ODE.nonautoFlow_trans`, `ODE.nonautoFlow_const`, `ODE.norm_nonautoFlow_sub_le`, `ODE.norm_nonautoFlow_sub_init_le`, `ODE.norm_nonautoFlow_le`: Picard–Lindelöf existence, Cauchy–Lipschitz uniqueness, cocycle identity, autonomous specialization, and Grönwall stability bounds.
- `ODE.iteratedDerivWithin_comp_eq_sum_elemDiff`, `ButcherTableau.iteratedDeriv_explicitStageSlope_zero`, `ButcherTableau.iteratedDeriv_explicitIncrement_zero`, `ButcherTableau.iteratedDeriv_explicitIncrement_zero_of_hasFaaButcherOrder`: Faà-di-Bruno elementary-differential jet expansions along ODE trajectories and explicit Runge–Kutta stages.
- `ButcherTableau.explicitStages_autonomize`, `ButcherTableau.explicitStep_autonomize`: Runge–Kutta stage and step autonomization identities on `ℝ × E`.
- `ButcherTableau.norm_explicitStep_local_error_le`, `ButcherTableau.exists_explicitStep_sub_flowOfLipschitz_le`, `ButcherTableau.exists_explicitStepNonauto_sub_nonautoFlow_le`: trajectory, autonomous, and non-autonomous Hairer–Nørsett–Wanner general-order `O(h^{p+1})` local truncation error bounds.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Butcher Superconvergence Order Theorem and Non-Autonomous Local Error Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.ButcherOrderExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ButcherOrderExt.lean) · 23 public theorems · 1 definitions · 1,099 lines

Quadrature error bounds from $B(p)$ via `Quadrature.UnitRule`, Butcher's superconvergence theorem deducing classical tree-order `ButcherTableau.IsOrder p` from simplifying assumptions $B(p)$, $C(q)$, and $D(r)$ with $p \le 2q + 2$ and $p \le q + r + 1$, the converse necessity of $B(p)$ for node-consistent methods, sharp order-5 certificates for the 3-stage Radau IIA and Radau IA methods, non-autonomous $O(|h|^{q+1})$ stage-error bounds from $C(q)$, and $O(|h|^{p+1})$ local truncation error bounds for autonomous and non-autonomous Runge–Kutta steps of order `p`.

**Main declarations**

- Quadrature order bridge and integral error: `ButcherTableau.toUnitRule`, `ButcherTableau.toUnitRule_def`, `ButcherTableau.toUnitRule_nodes`, `ButcherTableau.toUnitRule_weights`, `ButcherTableau.toUnitRule_weightNorm`, `ButcherTableau.hasQuadratureOrder_iff_toUnitRule`, `ButcherTableau.norm_integral_sub_evalInterval_le_of_hasQuadratureOrder`.
- Butcher's superconvergence theorem and 3-stage Radau order certificates: `ButcherTableau.elemWeight_eq_of_children_le_stageOrder`, `ButcherTableau.elemWeight_eq_of_le_stageOrder`, `ButcherTableau.sum_weights_nodes_pow_mul_elemWeight_eq`, `ButcherTableau.isOrder_of_quadrature_stage_adjoint`, `ButcherTableau.IsOrder.hasQuadratureOrder`, `ButcherTableau.radauIIA3Tableau_isOrder_five`, `ButcherTableau.not_radauIIA3Tableau_isOrder_six`, `ButcherTableau.radauIA3Tableau_nodes_mem_Icc`, `ButcherTableau.radauIA3Tableau_isOrder_five`, `ButcherTableau.not_radauIA3Tableau_isOrder_six`.
- Non-autonomous stage-order error bounds: `ButcherTableau.norm_stage_taylor_defect_le_of_hasStageOrder`, `ButcherTableau.norm_stage_sub_exact_le_of_hasStageOrder`.
- Local step error bounds `O(|h|^{p+1})` and Radau specializations: `ButcherTableau.exists_norm_stageOut_sub_flowOfLipschitz_le_of_isOrder`, `ButcherTableau.exists_norm_stageOutNonauto_sub_exact_le_of_isOrder`, `ButcherTableau.exists_norm_stageOutNonauto_sub_exact_le_of_isOrder_of_lipschitz`, `ButcherTableau.exists_norm_stageOutNonauto_sub_exact_le_radauIIA3`, `ButcherTableau.exists_norm_stageOutNonauto_sub_exact_le_radauIA3`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Butcher's Fundamental Simplifying-Assumption Order Theorem

`PaperLib.NumericalAnalysis.TimeIntegration.ButcherOrderExtra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ButcherOrderExtra.lean) · 2 public theorems · 0 definitions · 317 lines

Proves Butcher's theorem (1964) relating simplifying assumptions `B(p)` (`HasQuadratureOrder p`), `C(q)` (`HasStageOrder q`), and `D(r)` (`HasAdjointOrder r`) to classical Runge–Kutta order `p` on Butcher trees:

- `ButcherTableau.elemWeight_eq_of_hasStageOrder`: under `C(q)`, every Butcher tree `τ` with `τ.order ≤ q + 1` satisfies `T.elemWeight τ i = c_i^{|τ|-1} |τ| / γ(τ)`.
- `ButcherTableau.isOrder_of_simplifyingAssumptions`: if `T` satisfies `B(p)`, `C(q)`, and `D(r)` with `p ≤ q + r + 1` and `p ≤ 2 * q + 2`, then `T.IsOrder p`.

**Public declarations** (extracted from source; the module docstring lists none)

`elemWeight_eq_of_hasStageOrder`, `isOrder_of_simplifyingAssumptions`

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### B-Series Taylor Expansions and Butcher's Fundamental Order Theorem

`PaperLib.NumericalAnalysis.TimeIntegration.ButcherSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ButcherSeries.lean) · 33 public theorems · 14 definitions · 1,481 lines

Truncated B-series expansions for Runge–Kutta steps and exact ODE flows, Fréchet Taylor bounds, Picard-integral B-series expansion of `TauCeti.flowOfLipschitz`, forward order theorem, and converse Butcher theorem (`ButcherTableau.isAnalyticLocalOrder_iff_isOrder`).

**Main declarations**

- `ButcherTree.exactBSeriesSum`, `ButcherTableau.bSeriesStepSum`, `ButcherTableau.bSeriesStepSum_eq_exactBSeriesSum_of_isOrder`, `ButcherTree.norm_sub_taylorSum_fderiv_le`, `ButcherTree.exists_norm_flowOfLipschitz_sub_exactBSeriesSum_le_of_bound`, `ButcherTree.exists_norm_flowOfLipschitz_sub_exactBSeriesSum_le_at`, `ButcherTree.exists_norm_flowOfLipschitz_sub_exactBSeriesSum_le`, `ButcherTableau.exists_norm_stageOut_sub_bSeriesStepSum_le_of_isStageSolution_of_bound`, `ButcherTableau.exists_norm_stageOut_sub_bSeriesStepSum_le_of_isStageSolution`, `ButcherTableau.exists_norm_rkStep_sub_bSeriesStepSum_le`, `ButcherTableau.exists_norm_explicitStep_sub_bSeriesStepSum_le_of_bound`, `ButcherTableau.exists_norm_explicitStep_sub_bSeriesStepSum_le_at`, `ButcherTableau.exists_norm_explicitStep_sub_bSeriesStepSum_le`, `ButcherTableau.exists_norm_explicitStep_sub_flowOfLipschitz_le_of_isOrder_at`, `ButcherTableau.exists_norm_explicitStep_sub_flowOfLipschitz_le_of_isOrder`, `ButcherTableau.IsAnalyticLocalOrder`, `ButcherTableau.IsOrder.isAnalyticLocalOrder`, `ButcherTableau.IsAnalyticLocalOrder.isOrder`, `ButcherTableau.isAnalyticLocalOrder_iff_isOrder`, `heunTableau_isAnalyticLocalOrder_two`, `not_heunTableau_isAnalyticLocalOrder_three`, `shuOsherRK3Tableau_isAnalyticLocalOrder_three`, `not_shuOsherRK3Tableau_isAnalyticLocalOrder_four`, `classicRK4Tableau_isAnalyticLocalOrder_four`, `not_classicRK4Tableau_isAnalyticLocalOrder_five`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Butcher Rooted Trees, Elementary Weights, and Arbitrary-Order Conditions

`PaperLib.NumericalAnalysis.TimeIntegration.ButcherTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ButcherTree.lean) · 83 public theorems · 17 definitions · 1,016 lines

Rooted planar Butcher trees, order, density, ordered combinatorial coefficients, computable enumeration up to arbitrary order, unordered tree isomorphism invariance, Banach-space elementary differentials, Runge–Kutta elementary weights and tree weights, exact equivalence with classical Runge–Kutta order conditions up to order 5, Butcher's adjoint simplifying assumption $D(1)$, and canonical order-separation witnesses.

**Main declarations**

- `ButcherTree`, `ButcherTree.leaf`, `ButcherTree.order`, `ButcherTree.density`, `ButcherTree.ordCoeff`, `ButcherTree.forestsOfOrder`, `ButcherTree.treesOfOrder`, `ButcherTree.treesUpToOrder`, `ButcherTree.mem_treesOfOrder_iff`, `ButcherTree.nodup_treesOfOrder`, `ButcherTree.mem_treesUpToOrder_iff`, `ButcherTree.IsTreeIso`, `ButcherTree.elemDiff`.
- `ButcherTableau.elemWeight`, `ButcherTableau.treeWeight`, `ButcherTableau.IsOrder`, `ButcherTableau.isOrder_zero_iff`, `ButcherTableau.isOrder_one_iff_isOrderOne`, `ButcherTableau.isOrder_two_iff_isOrderTwo`, `ButcherTableau.isOrder_three_iff_isOrderThree`, `ButcherTableau.isOrder_four_iff`, `ButcherTableau.isOrder_five_iff`, `ButcherTableau.HasAdjointOrderOne`.
- `classicRK4Tableau`, `forwardEulerTableau_isOrder_one`, `not_forwardEulerTableau_isOrder_two`, `implicitMidpointTableau_isOrder_two`, `not_implicitMidpointTableau_isOrder_three`, `shuOsherRK3Tableau_isOrder_three`, `not_shuOsherRK3Tableau_isOrder_four`, `classicRK4Tableau_isOrder_four`, `not_classicRK4Tableau_isOrder_five`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Rooted Butcher Trees, Elementary Weights, and Simplifying Assumptions

`PaperLib.NumericalAnalysis.TimeIntegration.ButcherTrees` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ButcherTrees.lean) · 103 public theorems · 12 definitions · 1,333 lines

Rooted Butcher trees (`NumericalAnalysis.ButcherTree`), tree order and tree density, Runge–Kutta stage vectors $\Phi(t)$ and elementary weights $\varphi(t)$, algebraic Butcher tree order conditions (`ButcherTableau.HasButcherOrder`), Butcher's internal consistency simplifying assumption $D(q)$ (`ButcherTableau.HasInternalConsistencyOrder`), Butcher's fundamental simplifying-assumption order-reduction theorem ($B(p)$, $C(q)$, $D(r)$ with $p \le q + r + 1$ and $p \le 2q + 2$), explicit Runge–Kutta stage-order and $C(q)$/$D(q)$ impossibility barriers for $q \ge 2$, and concrete positive and negative witnesses on Forward Euler, Heun RK2, Shu–Osher RK3, and Implicit Midpoint tableaus.

**Main declarations**

- `NumericalAnalysis.ButcherTree`, `NumericalAnalysis.ButcherTree.leaf`, `NumericalAnalysis.ButcherTree.bushy`, `NumericalAnalysis.ButcherTree.tall`, `NumericalAnalysis.ButcherTree.ind`, `NumericalAnalysis.ButcherTree.order`, `NumericalAnalysis.ButcherTree.internalNodes`, `NumericalAnalysis.ButcherTree.density`, `NumericalAnalysis.ButcherTree.order_leaf`, `NumericalAnalysis.ButcherTree.order_bushy`, `NumericalAnalysis.ButcherTree.order_tall`, `NumericalAnalysis.ButcherTree.order_mem_children_lt`, `NumericalAnalysis.ButcherTree.one_le_order`, `NumericalAnalysis.ButcherTree.one_le_density`, `NumericalAnalysis.ButcherTree.density_pos`, `NumericalAnalysis.ButcherTree.density_leaf`, `NumericalAnalysis.ButcherTree.density_bushy`, `NumericalAnalysis.ButcherTree.density_tall`.
- `NumericalAnalysis.ButcherTree.stageVector`, `NumericalAnalysis.ButcherTree.elementaryWeight`, `NumericalAnalysis.ButcherTree.stageVector_leaf`, `NumericalAnalysis.ButcherTree.stageVector_node`, `NumericalAnalysis.ButcherTree.stageVector_bushy`, `NumericalAnalysis.ButcherTree.stageVector_tall_eq_pow_mulVec`, `NumericalAnalysis.ButcherTree.elementaryWeight_leaf`, `NumericalAnalysis.ButcherTree.elementaryWeight_bushy`, `NumericalAnalysis.ButcherTree.elementaryWeight_tall_two`.
- `ButcherTableau.HasButcherOrder`, `ButcherTableau.HasButcherOrder.mono`, `ButcherTableau.HasButcherOrder.hasQuadratureOrder`, `ButcherTableau.hasButcherOrder_one_iff`, `ButcherTableau.hasButcherOrder_two_iff`, `ButcherTableau.hasButcherOrder_three_iff`, `ButcherTableau.IsExplicit.order_le_stages`, `ButcherTableau.IsExplicit.not_hasButcherOrder_succ`.
- `ButcherTableau.HasInternalConsistencyOrder`, `ButcherTableau.HasInternalConsistencyOrder.mono`, `ButcherTableau.hasStageOrder_one_iff_isNodeConsistent`, `ButcherTableau.HasInternalConsistencyOrder.hasQuadratureOrder_succ`, `ButcherTableau.hasButcherOrder_of_simplifying`, `ButcherTableau.isOrderThree_of_hasInternalConsistencyOrder_one`.
- `ButcherTableau.IsExplicit.nodes_eq_zero_of_hasStageOrder`, `ButcherTableau.IsExplicit.not_hasStageOrder_two`, `ButcherTableau.IsExplicit.weights_mul_one_sub_nodes_eq_zero_of_hasInternalConsistencyOrder`, `ButcherTableau.IsExplicit.not_hasInternalConsistencyOrder_two`.
- `ButcherTableau.forwardEulerTableau_hasButcherOrder_one`, `ButcherTableau.not_forwardEulerTableau_hasButcherOrder_two`, `ButcherTableau.not_forwardEulerTableau_hasInternalConsistencyOrder_one`, `ButcherTableau.not_forwardEulerTableau_hasInternalConsistencyOrder_two`, `ButcherTableau.heunTableau_hasButcherOrder_two`, `ButcherTableau.not_heunTableau_hasButcherOrder_three`, `ButcherTableau.heunTableau_hasInternalConsistencyOrder_one`, `ButcherTableau.not_heunTableau_hasInternalConsistencyOrder_two`, `ButcherTableau.shuOsherRK3Tableau_hasButcherOrder_three`, `ButcherTableau.not_shuOsherRK3Tableau_hasButcherOrder_four`, `ButcherTableau.not_shuOsherRK3Tableau_hasInternalConsistencyOrder_one`, `ButcherTableau.implicitMidpointTableau_hasButcherOrder_two`, `ButcherTableau.not_implicitMidpointTableau_hasButcherOrder_three`, `ButcherTableau.implicitMidpointTableau_hasInternalConsistencyOrder_one`, `ButcherTableau.not_implicitMidpointTableau_hasInternalConsistencyOrder_two`, `ButcherTableau.exists_isExplicit_and_hasStageOrder`, `ButcherTableau.exists_isExplicit_and_hasInternalConsistencyOrder`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Completely Monotonicity-Preserving Discrete Fractional Time-Stepping Schemes

`PaperLib.NumericalAnalysis.TimeIntegration.CMPreserving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CMPreserving.lean) · 42 public theorems · 4 definitions · 1,335 lines

Reusable theory for completely monotonicity-preserving ($\mathcal{CM}$-preserving) discrete convolution Caputo time-stepping schemes on Banach spaces, real lattices, and $L^p$ spaces. Covers the discrete convolution Caputo operator $\mathcal{D}_\tau^\alpha$ and boundary weights $\delta_n$, the exact Abel summation identity, the $\mathcal{CM}$-preserving weight class `NumericalAnalysis.IsCMPreservingWeights` and its tail/integral consequences, verification for the classical L1 scheme and the Grünwald–Letnikov scheme (built on `NumericalAnalysis.grunwaldCoeff`), discrete fractional comparison principles, and the discrete $L^s$-norm Caputo inequality.

**Main declarations**

- `NumericalAnalysis.discreteCaputoDelta`, `NumericalAnalysis.discreteCaputoDelta_def`, `NumericalAnalysis.discreteCaputoDelta_zero`, `NumericalAnalysis.discreteCaputoDelta_succ`, `NumericalAnalysis.discreteCaputoDelta_one`, `NumericalAnalysis.eq_discreteCaputoDelta_sub_succ`, `NumericalAnalysis.discreteCaputo`, `NumericalAnalysis.discreteCaputo_def`, `NumericalAnalysis.discreteCaputo_zero`, `NumericalAnalysis.discreteCaputo_eq_delta_add_sum`, `NumericalAnalysis.discreteCaputo_add`, `NumericalAnalysis.discreteCaputo_smul`, `NumericalAnalysis.discreteCaputo_sub`, `NumericalAnalysis.discreteCaputo_const`, `NumericalAnalysis.discreteCaputo_eq_sum_delta`: boundary weights $\delta_n = -\sum_{k=0}^{n-1} \omega_k$, the discrete convolution Caputo operator $\mathcal{D}_\tau^\alpha$, linearity, and exact Abel summation-by-parts identities.
- `NumericalAnalysis.IsCMPreservingWeights`, `NumericalAnalysis.IsCMPreservingWeights.discreteCaputoDelta_eq_tsum_tail`, `NumericalAnalysis.IsCMPreservingWeights.discreteCaputoDelta_neg`, `NumericalAnalysis.IsCMPreservingWeights.abs_omega_eq_neg`, `NumericalAnalysis.IsCMPreservingWeights.abs_delta_eq_neg`, `NumericalAnalysis.IsCMPreservingWeights.abs_discreteCaputoDelta_eq_tsum_abs`, `NumericalAnalysis.IsCMPreservingWeights.sum_abs_delta_le`: $\mathcal{CM}$-preserving weight predicate and its core sign, tail-series, and cumulative bound consequences.
- `NumericalAnalysis.l1Weight`, `NumericalAnalysis.l1Weight_zero`, `NumericalAnalysis.l1Weight_succ`, `NumericalAnalysis.discreteCaputoDelta_l1Weight_succ`, `NumericalAnalysis.discreteCaputoDelta_l1Weight`, `NumericalAnalysis.hasSum_l1Weight_zero`, `NumericalAnalysis.isCMPreservingWeights_l1Weight`: the classical L1 fractional weights and verification of the $\mathcal{CM}$-preserving axioms via two-step mean-value estimates.
- `NumericalAnalysis.discreteCaputoDelta_grunwaldCoeff`, `NumericalAnalysis.grunwaldCoeff_strictMonoOn`, `NumericalAnalysis.abs_discreteCaputoDelta_grunwaldCoeff_bounds`, `NumericalAnalysis.hasSum_grunwaldCoeff_zero`, `NumericalAnalysis.isCMPreservingWeights_grunwaldCoeff`: exact boundary-weight identity, strict monotonicity, two-sided algebraic decay bounds via harmonic sum estimates, zero infinite sum, and verification of `IsCMPreservingWeights` for the Grünwald–Letnikov weights `grunwaldCoeff`.
- `NumericalAnalysis.discreteCaputo_le_of_monotone`, `NumericalAnalysis.discreteCaputo_comparison`, `NumericalAnalysis.IsCMPreservingWeights.discreteCaputo_comparison`, `NumericalAnalysis.norm_Lp_rpow_mul_discreteCaputo_le_integral`, `NumericalAnalysis.norm_Lp_rpow_mul_discreteCaputo_le_integral_of_nonneg`: discrete fractional comparison principles with time-dependent monotone nonlinearities, the discrete $L^s$-norm Caputo inequality for $s > 1$ (including its nonnegative specialization), and positive/negative sharpness witnesses.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Liao, Li & Zhang 2018](https://doi.org/10.1137/17m1131829), *Sharp Error Estimate of the Nonuniform L1 Formula for Linear Reaction-Subdiffusion Equations*


### Calvo–de Frutos–Novo Third-Order IMEX-RK Tableau `Calvo(3,4,3)`

`PaperLib.NumericalAnalysis.TimeIntegration.CalvoIMEX` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CalvoIMEX.lean) · 28 public theorems · 5 definitions · 429 lines

Defines the 4-stage (3-implicit, 3-explicit, order-3) Calvo–de Frutos–Novo IMEX Runge–Kutta tableau family `calvoIMEX3Tableau α₁` and its canonical instance `calvo343Tableau` (`α₁ = -0.35`), and proves node consistency, DIRK–explicit triangular structure, stiff accuracy of the implicit part (and non-stiff-accuracy of the explicit part), all classical and coupled order-3 IMEX Butcher conditions, unconditional DAE constraint preservation at implicit stages, and the `10 ^ (-24)` rational approximation bound for `γ = 1767732205903 / 4055673282236`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `NumericalAnalysis.TimeIntegration.calvo343Alpha1`: canonical parameter choice `-(7 / 20)`.
- `NumericalAnalysis.TimeIntegration.calvoIMEX3Alpha2`: dependent explicit stage weight `α₂(α₁)`.
- `NumericalAnalysis.TimeIntegration.calvoIMEX3Tableau`: 4-stage order-3 IMEX-RK tableau family parameterized by `α₁ : ℝ`.
- `NumericalAnalysis.TimeIntegration.calvo343Tableau`: canonical `Calvo(3,4,3)` IMEX-RK tableau.

**Main results**

- `NumericalAnalysis.TimeIntegration.dirk3Nu_mul_one_sub_ne_zero`, `NumericalAnalysis.TimeIntegration.dirk3Nu_mul_one_sub_mul_calvoIMEX3Alpha2`: denominator nonvanishing and cancellation identity for `α₂(α₁)`.
- `NumericalAnalysis.TimeIntegration.calvoIMEX3Tableau_hasSharedNodes`, `NumericalAnalysis.TimeIntegration.calvoIMEX3Tableau_isNodeConsistent`, `NumericalAnalysis.TimeIntegration.calvoIMEX3Tableau_isDIRKExplicit`: shared nodes, node consistency, and DIRK–explicit structure for all `α₁ : ℝ`.
- `NumericalAnalysis.TimeIntegration.calvoIMEX3Tableau_implicit_isStifflyAccurate`, `NumericalAnalysis.TimeIntegration.not_calvoIMEX3Tableau_explicit_isStifflyAccurate`: stiff accuracy of the implicit part and failure of stiff accuracy for the explicit part.
- `NumericalAnalysis.TimeIntegration.calvoIMEX3Tableau_isIMEXOrderThree`, `NumericalAnalysis.TimeIntegration.calvoIMEX3Tableau_snd_comp_succ_eq_zero`: classical and coupled order-3 IMEX Butcher conditions and unconditional DAE algebraic constraint preservation.
- `NumericalAnalysis.TimeIntegration.calvo343Tableau_isNodeConsistent`, `NumericalAnalysis.TimeIntegration.calvo343Tableau_isDIRKExplicit`, `NumericalAnalysis.TimeIntegration.calvo343Tableau_implicit_isStifflyAccurate`, `NumericalAnalysis.TimeIntegration.not_calvo343Tableau_explicit_isStifflyAccurate`, `NumericalAnalysis.TimeIntegration.calvo343Tableau_isIMEXOrderThree`, `NumericalAnalysis.TimeIntegration.calvo343Tableau_snd_comp_last_eq_zero`: canonical `Calvo(3,4,3)` specializations.
- `NumericalAnalysis.TimeIntegration.abs_gamma_rat_sub_dirk3Nu_lt`: `10 ^ (-24)` rational approximation bound `|(1767732205903 / 4055673282236 : ℝ) - dirk3Nu| < 10 ^ (-24 : ℤ)`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*


### Uniform-Grid Caputo L1 Quadrature and Truncation Error Analysis

`PaperLib.NumericalAnalysis.TimeIntegration.CaputoL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CaputoL1.lean) · 46 public theorems · 5 definitions · 1,378 lines

1. **Quadrature weights and discrete operator**: `MeasureTheory.caputoL1Weight`, `caputoL1DiffSum`, `caputoL1Seq`, and `caputoL1` for uniform grids $t_n = a + n\,\Delta\eta$ ($\Delta\eta > 0$, $\alpha < 1$): weights and positivity, summation-by-parts history rearrangement, cell-kernel integrals and affine exactness, Lin–Xu $\mathcal{O}(\Delta\eta^{2 - \alpha})$ error bounds, and the quadratic witness $t^2$.

**Main declarations**

- `MeasureTheory.caputoL1Weight`, `MeasureTheory.caputoL1Weight_def`, `MeasureTheory.caputoL1DiffSum`, `MeasureTheory.caputoL1DiffSum_def`, `MeasureTheory.caputoL1DiffSum_zero`, `MeasureTheory.caputoL1DiffSum_const`, `MeasureTheory.caputoL1DiffSum_zero_fun`, `MeasureTheory.caputoL1DiffSum_add`, `MeasureTheory.caputoL1DiffSum_neg`, `MeasureTheory.caputoL1DiffSum_sub`, `MeasureTheory.caputoL1DiffSum_smul`, `MeasureTheory.caputoL1DiffSum_congr`, `MeasureTheory.caputoL1Seq`, `MeasureTheory.caputoL1Seq_def`, `MeasureTheory.caputoL1`, `MeasureTheory.caputoL1_def`, `MeasureTheory.caputoL1Seq_const`, `MeasureTheory.caputoL1_const`, `MeasureTheory.caputoL1_zero`, `MeasureTheory.caputoL1Seq_add`, `MeasureTheory.caputoL1Seq_neg`, `MeasureTheory.caputoL1Seq_sub`, `MeasureTheory.caputoL1Seq_smul`, `MeasureTheory.caputoL1_add`, `MeasureTheory.caputoL1_neg`, `MeasureTheory.caputoL1_sub`, `MeasureTheory.caputoL1_smul`.
- `MeasureTheory.caputoL1Weight_zero`, `MeasureTheory.caputoL1Weight_pos`, `MeasureTheory.sum_caputoL1Weight_range`, `MeasureTheory.caputoL1Weight_succ_lt`, `MeasureTheory.caputoL1Weight_sub_one_gt`, `MeasureTheory.strictAnti_caputoL1Weight`, `MeasureTheory.caputoL1Weight_lt_one_of_pos`, `MeasureTheory.caputoL1Weight_ne_one_of_pos`, `MeasureTheory.tendsto_caputoL1Weight_atTop`, `MeasureTheory.caputoL1DiffSum_eq_sub_history`, `MeasureTheory.caputoL1Weight_sub_succ_pos`, `MeasureTheory.sum_caputoL1_history_weights`.
- `MeasureTheory.integral_Ioo_rpow_eq_caputoL1Weight`, `MeasureTheory.caputoDeriv_sub_caputoL1_eq_sum`, `MeasureTheory.caputoL1_affine_eq_caputoDeriv`.
- `MeasureTheory.abs_caputoDeriv_sub_caputoL1_le`, `MeasureTheory.abs_caputoDeriv_sub_caputoL1_le_of_contDiff`, `MeasureTheory.abs_caputoDeriv_sub_caputoL1_le_sharp`, `MeasureTheory.abs_caputoDeriv_sub_caputoL1_le_linXu`.
- `MeasureTheory.caputoDeriv_sq_zero`, `MeasureTheory.caputoL1_sq_zero`, `MeasureTheory.caputoDeriv_sub_caputoL1_sq_zero`, `MeasureTheory.caputoDeriv_sub_caputoL1_sq_zero_pos`.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Lin & Xu 2007](https://doi.org/10.1016/j.jcp.2007.02.001), *Finite difference/spectral approximations for the time-fractional diffusion equation*


### Nonuniform $L2$-$1_\sigma$ Caputo Discretization: Energy Dissipation, Coercivity, and Sharpness

`PaperLib.NumericalAnalysis.TimeIntegration.CaputoL21Sigma.Dissipation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CaputoL21Sigma/Dissipation.lean) · 10 public theorems · 0 definitions · 407 lines

Establishes the discrete energy dissipation and positive semidefiniteness theorems for the variable-step Alikhanov $L2$-$1_\sigma$ Caputo fractional derivative operator $\tilde{\mathbb{D}}_\tau^\alpha$ ($0 < \alpha < 1$) on strictly increasing temporal grids $t_0 < t_1 < \cdots < t_N$ satisfying the adjacent step-ratio condition $r_k \ge r_* = 4036 / 10000$:

- universal ratio threshold bracketing `NumericalAnalysis.l21RatioThreshold_mem_Ioo` and `NumericalAnalysis.l21RatioThreshold_le_four_sevenths`;
- step-level discrete energy dissipation inequality for arbitrary increment sequences `NumericalAnalysis.l21Kernel_mul_sum_ge` and for the $L2$-$1_\sigma$ Caputo operator `NumericalAnalysis.l21Caputo_mul_diff_ge`;
- summed discrete energy dissipation `NumericalAnalysis.sum_l21Caputo_mul_diff_ge` and unconditional gradient-paired positive semidefiniteness `NumericalAnalysis.l21Kernel_inner_nonneg`, `NumericalAnalysis.l21Caputo_inner_nonneg`, and `NumericalAnalysis.sum_l21Caputo_mul_diff_nonneg`;
- uniform-grid off-diagonal sharpness witness `NumericalAnalysis.l21Kernel_uniform_offdiag_lt_four_elevenths_diag` (demonstrating why the lower bound $\frac{4}{11} A_{n-k}^{(n)} \le B_{n-k}^{(n)}$ must use the local step $\tau_k$ rather than the final step $\tau_n$ for $k < n$) and strict positive-dissipation witness `NumericalAnalysis.exists_l21Caputo_dissipation_strict`.

**Main declarations**

- `NumericalAnalysis.l21RatioThreshold_mem_Ioo`, `NumericalAnalysis.l21RatioThreshold_le_four_sevenths`.
- `NumericalAnalysis.l21Kernel_mul_sum_ge`, `NumericalAnalysis.l21Caputo_mul_diff_ge`, `NumericalAnalysis.sum_l21Caputo_mul_diff_ge`, `NumericalAnalysis.l21Kernel_inner_nonneg`, `NumericalAnalysis.l21Caputo_inner_nonneg`, `NumericalAnalysis.sum_l21Caputo_mul_diff_nonneg`.
- `NumericalAnalysis.l21Kernel_uniform_offdiag_lt_four_elevenths_diag`, `NumericalAnalysis.exists_l21Caputo_dissipation_strict`.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Alikhanov 2014](https://doi.org/10.1016/j.jcp.2014.09.031), *A new difference scheme for the time fractional diffusion equation*; [Liao, McLean & Zhang 2019](https://doi.org/10.1137/16m1175742), *A Discrete Grönwall Inequality with Applications to Numerical Schemes for Subdiffusion Problems*; [Liao, Tang & Zhou 2023](https://doi.org/10.1007/s11425-022-2229-5), *Positive definiteness of real quadratic forms resulting from the variable-step L1-type approximations of convolution operators*


### Nonuniform $L2$-$1_\sigma$ Caputo Discretization: Modified Energy Kernels and Antitonicity

`PaperLib.NumericalAnalysis.TimeIntegration.CaputoL21Sigma.Energy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CaputoL21Sigma/Energy.lean) · 12 public theorems · 2 definitions · 767 lines

Defines the modified discrete energy convolution kernels $C_{n-k}^{(n)}$ ($1 \le k \le n$) and the nonnegative discrete history energy functional $\mathcal{G}[v^n]$ associated with the variable-step Alikhanov $L2$-$1_\sigma$ operator $\tilde{\mathbb{D}}_\tau^\alpha$, and establishes the structural properties required for discrete energy dissipation whenever adjacent time-step ratios satisfy $r_k \ge r_* = 4036 / 10000$:

- exact diagonal bridge `NumericalAnalysis.l21Kernel_diag_eq_half_l21EnergyKernel`: $B_0^{(n)} = \frac{1}{2} C_0^{(n)} + \frac{\alpha}{2 - \alpha} a_0^{(n)}$;
- positivity `NumericalAnalysis.l21EnergyKernel_pos`, strict monotonicity `NumericalAnalysis.l21EnergyKernel_strictMono`, and functional nonnegativity `NumericalAnalysis.l21EnergyFunctional_nonneg`;
- cross-level antitonicity of the initial modified kernel `NumericalAnalysis.l21EnergyKernel_first_le_prev` ($C_{n-1}^{(n)} \le C_{n-2}^{(n-1)}$) and of adjacent modified kernel differences `NumericalAnalysis.l21EnergyKernel_diff_antitone` ($C_{n-j-1}^{(n)} - C_{n-j}^{(n)} \le C_{n-j-2}^{(n-1)} - C_{n-j-1}^{(n-1)}$).

**Main declarations**

- `NumericalAnalysis.l21EnergyKernel`, `NumericalAnalysis.l21EnergyKernel_def`, `NumericalAnalysis.l21EnergyKernel_offdiag`, `NumericalAnalysis.l21EnergyKernel_diag_of_le_one`, `NumericalAnalysis.l21EnergyKernel_diag_of_two_le`, `NumericalAnalysis.l21Kernel_diag_eq_half_l21EnergyKernel`.
- `NumericalAnalysis.l21EnergyFunctional`, `NumericalAnalysis.l21EnergyFunctional_def`, `NumericalAnalysis.l21EnergyFunctional_zero`.
- `NumericalAnalysis.l21EnergyKernel_pos`, `NumericalAnalysis.l21EnergyKernel_strictMono`, `NumericalAnalysis.l21EnergyFunctional_nonneg`.
- `NumericalAnalysis.l21EnergyKernel_first_le_prev`, `NumericalAnalysis.l21EnergyKernel_diff_antitone`.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Liao, McLean & Zhang 2019](https://doi.org/10.1137/16m1175742), *A Discrete Grönwall Inequality with Applications to Numerical Schemes for Subdiffusion Problems*; [Liao, Tang & Zhou 2023](https://doi.org/10.1007/s11425-022-2229-5), *Positive definiteness of real quadratic forms resulting from the variable-step L1-type approximations of convolution operators*


### Nonuniform $L2$-$1_\sigma$ Caputo Discretization: Definitions, Algebra, and Quadrature Weights

`PaperLib.NumericalAnalysis.TimeIntegration.CaputoL21Sigma.Kernel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CaputoL21Sigma/Kernel.lean) · 51 public theorems · 11 definitions · 621 lines

Defines the second-order nonuniform Alikhanov $L2$-$1_\sigma$ finite-difference approximation of the left-sided Caputo fractional derivative ${}_0^C D_t^\alpha w(t_{n-\sigma})$ of order $\alpha \in (0, 1)$ at the offset point $t_{n-\sigma} = (1 - \sigma) t_n + \sigma t_{n-1}$ with $\sigma = \alpha / 2$ on an arbitrary strictly increasing temporal grid $t_0 < t_1 < \cdots < t_N$.

**Main declarations**

- `NumericalAnalysis.l21Sigma`, `NumericalAnalysis.l21Offset`, `NumericalAnalysis.l21Weight`, `NumericalAnalysis.l21Weight_mul_sub`: Alikhanov offset parameter $\sigma = \alpha / 2$, shifted temporal node $t_{n-\sigma}$, weighted state $w^{n-\sigma}$, and weighted quadratic identity.
- `NumericalAnalysis.l21CoeffA`, `NumericalAnalysis.l21CoeffB`, `NumericalAnalysis.l21Kernel`, `NumericalAnalysis.l21Caputo`, `NumericalAnalysis.l21RatioThreshold`: piecewise-linear and quadratic correction integral coefficients $a_{n-k}^{(n)}$, $b_{n-k}^{(n)}$, composite discrete kernels $B_{n-k}^{(n)}$, discrete $L2$-$1_\sigma$ Caputo operator $\tilde{\mathbb{D}}_\tau^\alpha$, and universal step-ratio threshold $r_* = 4036 / 10000$.
- `NumericalAnalysis.l21Caputo_add`, `NumericalAnalysis.l21Caputo_sub`, `NumericalAnalysis.l21Caputo_smul`, `NumericalAnalysis.l21Caputo_congr`, `NumericalAnalysis.l21History_eq_sum`, `NumericalAnalysis.l21Caputo_eq_sum`, `NumericalAnalysis.l21Caputo_split`: linearity, prefix congruence, and summation-by-parts identities.
- `NumericalAnalysis.l21CoeffA_diag`, `NumericalAnalysis.l21CoeffA_diag_pos`, `NumericalAnalysis.mul_l21CoeffA_diag_eq_rlKernel`, `NumericalAnalysis.l21CoeffA_eq_integral`, `NumericalAnalysis.l21CoeffA_eq_sub`, `NumericalAnalysis.l21CoeffA_pos`, `NumericalAnalysis.integral_sub_midpoint_mul_eq`, `NumericalAnalysis.hasDerivAt_rlKernel_sub`, `NumericalAnalysis.continuousOn_rlKernel_sub`, `NumericalAnalysis.continuousOn_rlKernel_sub_deriv`, `NumericalAnalysis.rlKernel_sub_deriv_pos`, `NumericalAnalysis.rlKernel_sub_deriv_mono`, `NumericalAnalysis.l21CoeffB_pos`, `NumericalAnalysis.l21CoeffA_sub_l21CoeffB_ge`: closed-form formulas, positivity, shifted Riemann–Liouville derivative bounds, and adjacent step-ratio lower bounds for $a_{n-k}^{(n)}$ and $b_{n-k}^{(n)}$.
- `NumericalAnalysis.l21QuadAvg`, `NumericalAnalysis.l21QuadMoment`, `NumericalAnalysis.l21QuadKernel`, `NumericalAnalysis.l21Kernel_eq_l21QuadKernel`: abstract $L2$-$1_\sigma$ quadrature-moment kernel induced by a general weight function $g$.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Alikhanov 2014](https://doi.org/10.1016/j.jcp.2014.09.031), *A new difference scheme for the time fractional diffusion equation*; [Liao, McLean & Zhang 2019](https://doi.org/10.1137/16m1175742), *A Discrete Grönwall Inequality with Applications to Numerical Schemes for Subdiffusion Problems*; [Sun & Wu 2005](https://doi.org/10.1016/j.apnum.2005.03.003), *A fully discrete difference scheme for a diffusion-wave system*


### Nonuniform $L2$-$1_\sigma$ Caputo Discretization: Positivity, Bracketing, and Monotonicity

`PaperLib.NumericalAnalysis.TimeIntegration.CaputoL21Sigma.Monotonicity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CaputoL21Sigma/Monotonicity.lean) · 15 public theorems · 0 definitions · 695 lines

Establishes positivity, pointwise and $L1$-comparison bracketing, strict monotonicity, and dominant-diagonal separation for the composite nonuniform $L2$-$1_\sigma$ discrete convolution kernels $B_{n-k}^{(n)}$ ($1 \le k \le n$) on strictly increasing temporal grids $t_0 < t_1 < \cdots < t_N$:

- general quadrature-moment bounds `NumericalAnalysis.l21QuadAvg_right_sub_ge`, `NumericalAnalysis.l21QuadMoment_bounds`, `NumericalAnalysis.l21QuadMoment_div_gridRatio_le`, and strict monotonicity `NumericalAnalysis.l21QuadKernel_strictMono` for positive convex $C^1$ weight functions $g$ whenever adjacent step ratios satisfy $r_j \ge r_* = 4036 / 10000$;
- unconditional kernel positivity `NumericalAnalysis.l21Kernel_pos` and diagonal bounds `NumericalAnalysis.l21Kernel_diag_gt` ($B_0^{(n)} > \frac{4}{11\Gamma(2-\alpha)}\tau_n^{-\alpha}$), `NumericalAnalysis.l21Kernel_diag_ge`;
- uniform $L1$-kernel comparison `NumericalAnalysis.l21Kernel_ge_four_elevenths_l1Kernel` ($\frac{4}{11} A_{n-k}^{(n)} \le B_{n-k}^{(n)}$) and `NumericalAnalysis.l21Kernel_diag_le` ($B_0^{(n)} \le \frac{24}{11} A_0^{(n)}$) under $r_j \ge 4 / 7$;
- dominant-diagonal separation `NumericalAnalysis.l21Kernel_first_gt_second` and `NumericalAnalysis.l21Kernel_sub_prev_gt` under $r_j \ge 4 / 7$, and strict monotonicity `NumericalAnalysis.l21Kernel_strictMono_of_threshold` under $r_j \ge 4036 / 10000$ (together with `NumericalAnalysis.l21Kernel_strictMono` under $r_j \ge 4 / 7$).

**Main declarations**

- `NumericalAnalysis.l21QuadAvg_right_sub_ge`, `NumericalAnalysis.l21QuadMoment_bounds`, `NumericalAnalysis.l21QuadMoment_div_gridRatio_le`, `NumericalAnalysis.l21QuadKernel_strictMono`.
- `NumericalAnalysis.l21Kernel_pos`, `NumericalAnalysis.l21Kernel_diag_gt`, `NumericalAnalysis.l21Kernel_diag_ge`, `NumericalAnalysis.l21Kernel_ge_four_elevenths_l1Kernel`, `NumericalAnalysis.l21Kernel_diag_le`.
- `NumericalAnalysis.l21Kernel_second_le_rlKernel`, `NumericalAnalysis.half_gridStep_mul_rlKernel_deriv_lt`, `NumericalAnalysis.l21Kernel_first_gt_second`, `NumericalAnalysis.l21Kernel_sub_prev_gt`, `NumericalAnalysis.l21Kernel_strictMono_of_threshold`, `NumericalAnalysis.l21Kernel_strictMono`.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Alikhanov 2014](https://doi.org/10.1016/j.jcp.2014.09.031), *A new difference scheme for the time fractional diffusion equation*; [Liao, McLean & Zhang 2019](https://doi.org/10.1137/16m1175742), *A Discrete Grönwall Inequality with Applications to Numerical Schemes for Subdiffusion Problems*; [Liao, Tang & Zhou 2023](https://doi.org/10.1007/s11425-022-2229-5), *Positive definiteness of real quadratic forms resulting from the variable-step L1-type approximations of convolution operators*; [Sun & Wu 2005](https://doi.org/10.1016/j.apnum.2005.03.003), *A fully discrete difference scheme for a diffusion-wave system*


### Carryover Strang Splitting, Linear Invariants, and Bilinear Commutator Defects

`PaperLib.NumericalAnalysis.TimeIntegration.CarryoverStrang` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CarryoverStrang.lean) · 28 public theorems · 7 definitions · 424 lines

Under standard Lean axioms, abstract theory for linear invariant preservation across forward Euler, explicit two-stage Heun RK2, general convex-combination Shu–Osher SSP Runge–Kutta stages (specialized to the optimal 3-stage order-3 Shu–Osher scheme), and Strang operator splitting (`strangSplitStep`), together with exact step-level invariant drift for stage-filtered updates and algebraic second-order versus first-order commutator expansions for non-commuting linear operators $A_h, A_v$ under both symmetric Strang splitting and explicit-then-implicit (trapezoidal) carryover Strang splitting.

**Main declarations**

- `forwardEulerStep_preserves_linear`, `heunStep_preserves_linear`, `shuOsherStages_preserves_linear`, `shuOsherRK3_preserves_linear`, `strangSplitStep_preserves_invariant`: preservation of any linear functional invariant `I` (such as total mass or total energy) across forward Euler, two-stage Heun RK2, arbitrary convex-combination Shu–Osher SSP-RK schemes, 3-stage order-3 Shu–Osher SSP-RK3, and `strangSplitStep`.
- `filteredStageStep`, `filteredStageStep_def`, `filteredStageStep_invariant_drift`, `filteredStageStep_iterate_drift_of_const`: exact single-step and `k`-step linear invariant drift formulas for a stage-filtered explicit update, showing why nonlinear stage filters break exact conservation while leaving the unfiltered scheme conservative.
- `linearSplitExactTaylor2`, `linearStrangApprox`, `linearTwoStageHeunSplit`, `linearFrozenHorizTwoStage`, `linearCarryoverStrangRepairedLHS`, `linearCarryoverStrangFrozenLHS`: exact second-order Taylor propagator and algebraic linear splitting propagators.
- `linearTwoStageHeunSplit_eq_exactTaylor2`, `linearStrangApprox_sub_exactTaylor2`, `linearFrozenHorizTwoStage_sub_exactTaylor2`, `linearCarryoverStrangRepairedLHS_sub_implicitExactTaylor2`, `linearCarryoverStrangFrozenLHS_sub_implicitExactTaylor2`, `exists_linearFrozenHoriz_defect_witness`, `exists_linearCarryoverStrangFrozen_defect_witness`: exact algebraic comparison of symmetric Strang splitting and repaired explicit-then-implicit carryover Strang splitting ($O(\Delta t^3)$ local error for arbitrary non-commuting $A_h, A_v$, including $A_v^2 \ne 0$) against frozen-state two-stage horizontal schemes ($O(\Delta t^2)$ defect proportional to $-\frac{1}{2}\Delta t^2 A_h(A_h + A_v)$ or $-\frac{1}{4}\Delta t^2 A_h A_v$), with explicit $2 \times 2$ non-commuting separation witnesses.

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Gottlieb, Ketcheson & Shu 2011](https://doi.org/10.1142/7498), *Strong Stability Preserving Runge-Kutta and Multistep Time Discretizations*; [Strang 1968](https://doi.org/10.1137/0705041), *On the Construction and Comparison of Difference Schemes*


### Damped Chebyshev Stability Polynomial Lower Bounds and Derivative Ratio Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.ChebyshevRatioBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ChebyshevRatioBounds.lean) · 6 public theorems · 0 definitions · 1,075 lines

Sharp real-analytic lower bounds and logarithmic-derivative ratio estimates for damped Chebyshev stabilized Runge–Kutta–Chebyshev (RKC) stability polynomials `R_s^ε(z) = T_s(ω₀ + ω₁ z) / T_s(ω₀)`:

- Damped normalization bound `1 + ε ≤ T_s(ω₀(s, ε))` for all `s ≥ 1` and `ε ≥ 0`.
- Left-shift containment `-1 ≤ ω₀(s, ε) - ω₁(s, ε) β(ε) s²` across the entire van der Houwen–Sommeijer damped stability interval `[-β(ε) s², 0]`, yielding the universal trough bound `-(1 + ε)⁻¹ ≤ R_s^ε(z)` on `[-β(ε) s², 0]`.
- Rational-derivative ratio estimate `((m² - 1) / (6 m²) + x⁻¹) (1 - R_m^ε(-x)) ≤ 1` for all `m ≥ 2`, `ε ∈ [0, 1/2]`, and `x ∈ (0, ℓ_m^ε]`, obtained via convexity/logarithmic-derivative comparison of `U_{m-1}` above its largest root `cos(π / m)` and a fifth-order hyperbolic positivity proof at the origin.

**Main declarations**

- `NumericalAnalysis.one_add_le_eval_T_rkcOmegaZero`: quantitative damping growth bound `1 + ε ≤ T_s(ω₀(s, ε))`.
- `NumericalAnalysis.neg_one_le_rkcOmegaZero_sub_rkcOmegaOne_mul_rkcBeta`: containment of the damped interval endpoint `ω₀ - ω₁ β(ε) s² ≥ -1`.
- `NumericalAnalysis.neg_inv_one_add_le_rkcStabilityPoly`: universal trough bound `-(1 + ε)⁻¹ ≤ R_s^ε(z)` for `z ∈ [-β(ε) s², 0]`.
- `NumericalAnalysis.rkcStabilityPoly_ratio_bound_le_one`: sharp ratio inequality `((m² - 1) / (6 m²) + x⁻¹) (1 - R_m^ε(-x)) ≤ 1` for `m ≥ 2`, `ε ∈ [0, 1/2]`, `x ∈ (0, ℓ_m^ε]`.
- `NumericalAnalysis.rkcStabilityPoly_trough_sharpness_two`, `NumericalAnalysis.rkcStabilityPoly_ratio_sharpness_two`: concrete `m = 2` trough and `m = 2, ε = 0` ratio base-case specializations.

**Sources**: [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Trefethen 2013](https://openalex.org/W253307310), *Approximation Theory and Approximation Practice*; [Verwer, Hundsdorfer & Sommeijer 1990](https://doi.org/10.1007/bf01386405), *Convergence properties of the Runge-Kutta-Chebyshev method*; [Sommeijer, Shampine & Verwer 1998](https://doi.org/10.1016/s0377-0427(97)00219-7), *RKC: An explicit solver for parabolic PDEs*


### Damped Chebyshev Stabilized Runge–Kutta–Chebyshev Stability Theory

`PaperLib.NumericalAnalysis.TimeIntegration.ChebyshevStabilized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ChebyshevStabilized.lean) · 46 public theorems · 8 definitions · 843 lines

Flags: 1 formalization caveat

Algebraic and real-analytic stability theory for damped Chebyshev stabilized explicit Runge–Kutta–Chebyshev (RKC / ROCK) methods (van der Houwen & Sommeijer 1980, Verwer–Hundsdorfer–Sommeijer 1990).

**Main declarations**

- `Polynomial.Chebyshev.one_sub_X_sq_mul_U_sq`, `Polynomial.Chebyshev.one_sub_sq_mul_eval_U_sq`, `Polynomial.Chebyshev.eval_U_real_ge_of_one_le`, `Polynomial.Chebyshev.eval_U_real_pos_of_one_le`, `Polynomial.Chebyshev.eval_derivative_T_real_ge_sq_of_one_le`, `Polynomial.Chebyshev.eval_derivative_T_real_pos_of_one_le`, `Polynomial.Chebyshev.eval_T_real_strictMonoOn`, `Polynomial.Chebyshev.abs_eval_T_real_lt_of_abs_lt`, `Polynomial.Chebyshev.abs_eval_T_real_le_of_abs_le`: Chebyshev Pell identity, lower bounds for `U_n` and `T_s'` on `[1, ∞)`, strict monotonicity of `T_s` on `[1, ∞)`, and sharp comparison bounds `|T_s(x)| ≤ T_s(y)` and `|T_s(x)| < T_s(y)`.
- `NumericalAnalysis.rkcBeta`, `NumericalAnalysis.rkcOmegaZero`, `NumericalAnalysis.rkcOmegaOne`, `NumericalAnalysis.rkcStabilityLimit`, `NumericalAnalysis.rkcStabilityPoly`: damped RKC parameters `β(ε)`, `ω₀(s, ε)`, `ω₁(s, ε)`, stability limit `ℓ_s^ε`, and damped Chebyshev stability polynomial `R_s^ε(z)` with their `_def`, zero-damping, single-stage, positivity, and endpoint derivative APIs (`hasDerivAt_rkcStabilityPoly`, `hasDerivAt_rkcStabilityPoly_zero`, `hasDerivAt_rkcStabilityPoly_neg_limit`).
- `NumericalAnalysis.rkcBeta_mul_sq_lt_rkcStabilityLimit`, `NumericalAnalysis.rkcBeta_mul_sq_le_rkcStabilityLimit`, `NumericalAnalysis.abs_rkcStabilityPoly_le_one`, `NumericalAnalysis.abs_rkcStabilityPoly_lt_one`: van der Houwen–Sommeijer quadratic stability domain lower bound `β(ε) s² < ℓ_s^ε` for `ε > 0` and contraction `|R_s^ε(z)| ≤ 1` on `[-ℓ_s^ε, 0]` (strict `< 1` on `(-ℓ_s^ε, 0)` for `ε > 0`).
- `NumericalAnalysis.rkcMu`, `NumericalAnalysis.rkcNu`, `NumericalAnalysis.rkcKappa`, `NumericalAnalysis.rkcNu_add_rkcKappa`, `NumericalAnalysis.rkc_linear_recurrence_eq`, `NumericalAnalysis.rkc_linear_recurrence_eq_stage`: damped Chebyshev three-term recurrence coefficients, partition of unity `ν_j + κ_j = 1`, and closed-form solution of the forced linear recurrence in terms of `T_j` and `U_{j-1}`.
- `NumericalAnalysis.rkcStabilityLimit_two_zero_damping`, `NumericalAnalysis.abs_rkcStabilityPoly_two_zero_damping_eq_one`: concrete `s = 2`, `ε = 0` sharpness witness showing `ℓ_2^0 = 8` and `|R_2^0(-4)| = 1`.

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Mason & Handscomb 2002](https://doi.org/10.1201/9781420036114), *Chebyshev Polynomials*; [Verwer, Hundsdorfer & Sommeijer 1990](https://doi.org/10.1007/bf01386405), *Convergence properties of the Runge-Kutta-Chebyshev method*; [Sommeijer, Shampine & Verwer 1998](https://doi.org/10.1016/s0377-0427(97)00219-7), *RKC: An explicit solver for parabolic PDEs*


### Damped Chebyshev Stage Recurrences, Vector-Space Iteration, and Uniform Consistency

`PaperLib.NumericalAnalysis.TimeIntegration.ChebyshevStageRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ChebyshevStageRecurrence.lean) · 45 public theorems · 6 definitions · 1,084 lines

General vector-space theory for damped Runge–Kutta–Chebyshev (RKC) stage recurrences, stage abscissas, closed-form forced three-term Chebyshev recurrences, and uniform-in-stage first-order local consistency on normed and Banach spaces.

**Main declarations**

- `NumericalAnalysis.rkcCoeffMu`, `NumericalAnalysis.rkcForcedIter`, `NumericalAnalysis.rkc_forced_recurrence_eq`: unified forcing coefficients `μ̃₁ = ω₁ / ω₀` (`μ̃_j = μ_j` for `j ≥ 2`), forced three-term damped Chebyshev recurrence over arbitrary real vector spaces, and closed-form second-kind Chebyshev representation `d_j = ∑_{k=1}^j (T_k(ω₀) / T_j(ω₀)) U_{j-k}(ω₀) r_k` (with `b_j = 1 / T_j(ω₀)`).
- `NumericalAnalysis.rkcStageC`, `NumericalAnalysis.rkcStageWeight`: RKC stage abscissas `c_j` satisfying `0 = c₀ ≤ c_j ≤ c_s = 1` for `j ≤ s`, and strictly positive quadrature weights `w_{j,k} = (T_k(ω₀) / T_j(ω₀)) U_{j-k}(ω₀) μ̃_k` summing to `c_j` (`1` at `j = s`).
- `NumericalAnalysis.rkcStageIter`, `NumericalAnalysis.rkcStageIter_sub_eq_sum`, `NumericalAnalysis.rkcPhi`, `NumericalAnalysis.rkcStageIter_affine`: general real vector-space RKC stage iteration, exact stage-weight residual formula, continuous difference quotient `Φ_s^ε(z) = (R_s^ε(z) - 1) / z` (`Φ_s^ε(0) = 1` for `s ≥ 1`), and exact affine response formula `R_s^ε(h λ) y + h Φ_s^ε(h λ) b`.
- `NumericalAnalysis.norm_rkcStageIter_sub_le`, `NumericalAnalysis.norm_rkcStageIter_sub_euler_le`, `NumericalAnalysis.flowOfLipschitz_mem_closedBall_of_bound`, `NumericalAnalysis.norm_flowOfLipschitz_sub_le_of_ball`, `NumericalAnalysis.norm_localTruncationDefect_rkcStageIter_le`: uniform-in-`s` stage ball radius bound, `O(h²)` Euler comparison, local closed-ball flow invariance, and `O(h²)` local truncation defect relative to the exact autonomous ODE flow.

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Verwer, Hundsdorfer & Sommeijer 1990](https://doi.org/10.1007/bf01386405), *Convergence properties of the Runge-Kutta-Chebyshev method*; [Sommeijer, Shampine & Verwer 1998](https://doi.org/10.1016/s0377-0427(97)00219-7), *RKC: An explicit solver for parabolic PDEs*


### Collocation Runge–Kutta Methods

`PaperLib.NumericalAnalysis.TimeIntegration.Collocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/Collocation.lean) · 33 public theorems · 2 definitions · 705 lines

Collocation Runge–Kutta Butcher tableaus generated by `M + 1` real abscissae `ξ : Fin (M + 1) → ℝ`, their equivalence with Banach-valued collocation polynomials, Butcher simplifying assumptions $B(d + 1)$ and $C(M + 1)$, stage defect and contraction error bounds, single-step quadrature superconvergence, and canonical witnesses (implicit midpoint, trapezoidal Lobatto, and 3-point equidistant Lobatto).

**Main declarations**

- `ButcherTableau.collocation`: the `(M + 1)`-stage collocation Runge–Kutta Butcher tableau generated by nodes `ξ : Fin (M + 1) → ℝ`.
- `ButcherTableau.collocation_weights_eq_interpolatoryUnitRule`, `ButcherTableau.collocation_sum_matrix_mul_eval_poly`, `ButcherTableau.collocation_hasStageOrder`, `ButcherTableau.collocation_isNodeConsistent`, `ButcherTableau.collocation_hasQuadratureOrder`, `ButcherTableau.collocation_isOrderOne`, `ButcherTableau.collocation_isOrderTwo`, `ButcherTableau.collocation_isOrderThree`, `ButcherTableau.collocation_matrix_of_node_zero`, `ButcherTableau.collocation_matrix_eq_weights_of_node_one`.
- `ButcherTableau.collocationPoly`: Banach-valued collocation polynomial `t ↦ y₀ + ∫ s in t₀..t, Lagrange.nodalReconstruct (fun j ↦ t₀ + h * ξ j) K s`, with `collocationPoly_left`, `collocationPoly_node`, `collocationPoly_right`, `hasDerivAt_collocationPoly`, `hasDerivAt_collocationPoly_node`, and `isStageSolutionNonauto_collocation_iff`.
- `ButcherTableau.norm_collocation_stage_defect_le`, `ButcherTableau.norm_collocation_stage_sub_exact_le`, `ButcherTableau.norm_collocation_stageOut_sub_exact_le`, `ButcherTableau.norm_collocation_superconvergence_le`: stage accuracy and single-step quadrature superconvergence estimates in real Banach spaces.
- `ButcherTableau.collocation_midpoint`, `ButcherTableau.collocation_trapezoidal`, `ButcherTableau.collocation_trapezoidal_isOrderTwo`, `ButcherTableau.not_collocation_trapezoidal_isOrderThree`, `ButcherTableau.collocation_simpson_isOrderThree`: concrete collocation witnesses.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Brunner 2004](https://doi.org/10.1017/cbo9780511543234), *Collocation Methods for Volterra Integral and Related Functional Differential Equations*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Complex Forward Euler Sub-Stepping and Polynomial Stability Regions

`PaperLib.NumericalAnalysis.TimeIntegration.ComplexForwardEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ComplexForwardEuler.lean) · 40 public theorems · 4 definitions · 505 lines

General theory of complex Forward Euler (`cFE`) sub-stepping on arbitrary complex modules, Dahlquist linear stability regions for complex polynomials, linear-operator polynomial equivalence, universal complex realization of normalized stability polynomials, and the algebraic obstruction against purely real second-order `cFE` weights.

**Main declarations**

- **Polynomial stability regions (`Dahlquist`)**: `Dahlquist.polyStabilityRegion`, `Dahlquist.polyStabilityRegion_def`, `Dahlquist.mem_polyStabilityRegion`, `Dahlquist.norm_apply_mul_le_of_mem_stabilityRegion`, `Dahlquist.norm_mul_le_of_mem_stabilityRegion`, `Dahlquist.norm_mul_le_iff_mem_stabilityRegion`, `Dahlquist.norm_pow_mul_le_of_mem_stabilityRegion`, `Dahlquist.poly_eval_star_of_real_coeffs`, `Dahlquist.polyStabilityRegion_conj_iff_of_real_coeffs`, `Dahlquist.polyStabilityRegion_conj_iff_expTaylorPolynomial`.
- **Complex Forward Euler sub-stepping (`NumericalAnalysis`)**: `NumericalAnalysis.complexEulerStep`, `NumericalAnalysis.complexEulerStep_def`, `NumericalAnalysis.complexEulerStep_apply`, `NumericalAnalysis.complexEulerStep_zero`, `NumericalAnalysis.complexEulerRollout`, `NumericalAnalysis.complexEulerRollout_def`, `NumericalAnalysis.complexEulerRollout_zero`, `NumericalAnalysis.complexEulerRollout_succ_last`, `NumericalAnalysis.complexEulerRollout_snoc`, `NumericalAnalysis.complexEulerRollout_zero_step`, `NumericalAnalysis.complexEulerRollout_fin_one`, `NumericalAnalysis.complexEulerRollout_fin_two`, `NumericalAnalysis.complexEulerRollout_fin_three`.
- **Complex Forward Euler stability polynomials & linear equivalence**: `NumericalAnalysis.cfeStabilityPoly`, `NumericalAnalysis.cfeStabilityPoly_def`, `NumericalAnalysis.eval_cfeStabilityPoly`, `NumericalAnalysis.cfeStabilityPoly_zero`, `NumericalAnalysis.cfeStabilityPoly_succ_last`, `NumericalAnalysis.cfeStabilityPoly_snoc`, `NumericalAnalysis.eval_cfeStabilityPoly_zero`, `NumericalAnalysis.coeff_cfeStabilityPoly_zero`, `NumericalAnalysis.coeff_cfeStabilityPoly_one`, `NumericalAnalysis.two_mul_coeff_cfeStabilityPoly_two_add_sum_sq`, `NumericalAnalysis.natDegree_cfeStabilityPoly_le`, `NumericalAnalysis.cfeStabilityPoly_fin_one`, `NumericalAnalysis.cfeStabilityPoly_fin_two`, `NumericalAnalysis.cfeStabilityPoly_fin_three`, `NumericalAnalysis.complexEulerRollout_linear_eq_aeval`, `NumericalAnalysis.complexEulerRollout_dahlquist`.
- **Universal complex realization & real-weight obstruction**: `NumericalAnalysis.exists_cfeStabilityPoly_eq`, `NumericalAnalysis.not_exists_real_cfe_second_order`, `NumericalAnalysis.not_exists_real_cfe_eq_expTaylorPolynomial`, `NumericalAnalysis.cfeStabilityPoly_rk2_witness`, `NumericalAnalysis.exists_cfeStabilityPoly_eq_expTaylorPolynomial`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*


### Complex-Coefficient Splitting Schemes

`PaperLib.NumericalAnalysis.TimeIntegration.ComplexSplitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ComplexSplitting.lean) · 76 public theorems · 24 definitions · 1,352 lines

This file develops the algebraic, symmetry, unitarity, differentiation, order-condition, and asymptotic local-error theory for operator splitting methods with complex coefficients in complete normed `ℂ`-algebras, using only standard Lean axioms.

**Main Definitions**

- `NumericalAnalysis.ComplexSplittingScheme`: an `s`-stage splitting scheme with complex coefficients `a : Fin s → ℂ` and `b : Fin (s + 1) → ℂ`.
- `NumericalAnalysis.ComplexSplittingScheme.eval`: the exponential product `exp (b_s h B) * exp (a_{s-1} h A) * ... * exp (a_0 h A) * exp (b_0 h B)`.
- `NumericalAnalysis.ComplexSplittingScheme.conj`, `scale`, `rev`, `compose`: algebraic transformations and composition of splitting schemes.
- `NumericalAnalysis.ComplexSplittingScheme.IsSymmetricConjugate`, `IsPalindromic`, `IsRealA`, `IsRealCoeffs`, `IsConsistent`, `IsPositiveRealPart`: structural predicates.
- `NumericalAnalysis.PairSplittingScheme` and `IsOrder1`–`IsOrder4`: pair-indexed splitting schemes and polynomial order conditions up to order four.
- `NumericalAnalysis.lieTrotterScheme`, `NumericalAnalysis.strangScheme`, `NumericalAnalysis.strangCompose3`, and `NumericalAnalysis.IsTripleCompOrder4`: classical low-order schemes and triple-composition fourth-order conditions.

**Main Results**

- `NumericalAnalysis.ComplexSplittingScheme.eval_compose`: composition corresponds to operator product.
- `NumericalAnalysis.ComplexSplittingScheme.isSymmetricConjugate_compose_conj` and `isPalindromic_compose_conj`: duality between palindromic and symmetric-conjugate schemes under half-step composition with the complex conjugate.
- `NumericalAnalysis.ComplexSplittingScheme.eval_mul_eval_neg_of_isPalindromic` and `conj_eval_mul_eval_neg_of_isSymmetricConjugate`: time-reversibility and adjoint identities.
- `NumericalAnalysis.ComplexSplittingScheme.star_eval_eq_eval_neg_of_isSymmetricConjugate` and `eval_mem_unitary_of_isRealCoeffs`: adjoint and unitarity preservation for skew-adjoint generators.
- `NumericalAnalysis.ComplexSplittingScheme.hasDerivAt_eval_zero`: first-order derivative at zero time step.
- `NumericalAnalysis.strangCompose3_isOrder4_of_isTripleCompOrder4`: triple composition order-four criterion implies all fourth-order pair splitting conditions.
- `NumericalAnalysis.lieTrotter_isBigO_order1` and `NumericalAnalysis.strang_isBigO_order2`: asymptotic local-error bounds in any complete normed `ℂ`-algebra.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Blanes, Casas, Chartier & Murua 2012](https://doi.org/10.1090/s0025-5718-2012-02657-3), *Optimized high-order splitting methods for some classes of parabolic equations*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*; [Strang 1968](https://doi.org/10.1137/0705041), *On the Construction and Comparison of Difference Schemes*


### Forced Nonholonomic Variational Integrators and Discrete Contact Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.ContactIntegrator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ContactIntegrator.lean) · 42 public theorems · 15 definitions · 1,315 lines

Variational mechanics with external discrete forces, affine nonholonomic velocity constraints, discrete Herglotz action principles for dissipative/contact systems, and contactomorphism preservation bridged to `TauCeti.innerProductContactForm`:

1. Forced discrete Lagrange–d'Alembert principle (`↔`) on real normed spaces `E`, a rank-free finite-dimensional matrix annihilator equivalence on `Fin n → ℝ`, discrete affine nonholonomic constraint maps, admissible variations, and the forced nonholonomic discrete Lagrange–d'Alembert equivalence (`↔`).
2. Discrete Herglotz variational mechanics for action-dependent discrete Lagrangians `Ld : E → E → ℝ → ℝ → ℝ`: partial Fréchet/scalar derivatives, coordinate-partial evaluation on `Fin n → ℝ`, implicit-function-theorem existence of perturbed discrete action families, exact first-variation recurrences, local and terminal discrete Herglotz variational principles (`↔`), and the action-explicit (`D₄ = 0`) specialization.
3. Discrete contact momenta, momentum-matching equivalence (`↔`), and conformal pullback / contactomorphism / coorientation-preservation theorems for smooth discrete contact steps on `V × V × ℝ` equipped with `TauCeti.innerProductContactForm V`.
4. Concrete positive and negative benchmark witnesses: an explicit global contactomorphism for the damped free-particle midpoint contact integrator on `ℝ × ℝ × ℝ` with conformal factor `1 / 3`, and a non-stationary spike counterexample.

**Main declarations**

- Forced & nonholonomic mechanics: `IsForcedDiscreteEulerLagrange`, `isStationary_forcedDiscreteLA_iff_isForcedDiscreteEulerLagrange`, `exists_transpose_mulVec_iff_forall_mulVec_eq_zero`, `discreteConstraintMap`, `discreteConstraintSet`, `mem_discreteConstraintSet_diag`, `IsAdmissibleVariation`, `IsNonholonomicForcedDiscreteEL`, `isStationary_nonholonomicForcedDiscreteLA_iff`.
- Discrete Herglotz principle: `discreteHerglotzD1`, `discreteHerglotzD2`, `discreteHerglotzD3`, `discreteHerglotzD4`, `discreteHerglotzD1_single`, `discreteHerglotzD2_single`, `IsDiscreteHerglotzAction`, `IsDiscreteHerglotzEL`, `exists_discreteHerglotzAction_family`, `hasDerivAt_discreteHerglotzAction_succ`, `hasDerivAt_discreteHerglotzAction_single`, `hasDerivAt_discreteHerglotzAction_last_of_pairing_zero`, `isDiscreteHerglotzLocalStationary_iff_isDiscreteHerglotzEL`, `isDiscreteHerglotzStationary_iff_isDiscreteHerglotzEL`, `isDiscreteHerglotzEL_of_indep_sndAction`.
- Contact momenta & contactomorphisms: `discreteContactMomentumMinus`, `discreteContactMomentumPlus`, `isDiscreteHerglotzEL_iff_contactMomentum_match`, `mpullback_innerProductContactForm_of_discreteHerglotzStep`, `isContactomorphism_of_discreteHerglotzStep`, `preservesCoorientation_of_discreteHerglotzStep`.
- Witnesses: `dampedFreeParticleContactStep`, `isContactomorphism_dampedFreeParticleContactStep`, `preservesCoorientation_dampedFreeParticleContactStep`, `not_isDiscreteHerglotzStationary_dampedFreeParticle_spike`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Vermeeren, Bravetti & Seri 2019](https://doi.org/10.1088/1751-8121/ab4767), *Contact variational integrators*; [Marsden & West 2001](https://doi.org/10.1017/s096249290100006x), *Discrete mechanics and variational integrators*


### Coordinate Increment Discrete Gradients and Energy-Preserving Step Relations

`PaperLib.NumericalAnalysis.TimeIntegration.CoordinateDiscreteGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CoordinateDiscreteGradient.lean) · 79 public theorems · 12 definitions · 886 lines

Coordinate increment splicing and Itoh–Abe discrete gradients on `Fin m → ℝ`, unconditional discrete gradient telescoping identities, interval-integral representations and local Lipschitz estimates on closed sup-norm balls, abstract adjoint and time-symmetric one-step relations and maps, forward/adjoint/symmetric coordinate increment discrete gradient (CIDG) step relations with exact energy conservation, and concrete nonlinear positive and non-skew negative witnesses.

**Main declarations**

- **Coordinate increment splicing & Itoh–Abe discrete gradient**: `NumericalAnalysis.coordIncPrefix`, `NumericalAnalysis.coordIncPrefixSucc`, `NumericalAnalysis.coordIncSegment`, `NumericalAnalysis.coordIncDiscreteGrad`, `NumericalAnalysis.coordIncDiscreteGrad_self`, `NumericalAnalysis.coordIncDiscreteGrad_congr`, `NumericalAnalysis.coordIncDiscreteGrad_const`, `NumericalAnalysis.coordIncDiscreteGrad_add`, `NumericalAnalysis.coordIncDiscreteGrad_sub`, `NumericalAnalysis.coordIncDiscreteGrad_neg`, `NumericalAnalysis.coordIncDiscreteGrad_const_smul`, `NumericalAnalysis.coordIncDiscreteGrad_add_const`, `NumericalAnalysis.tendsto_coordIncDiscreteGrad_pert_of_ne`, `NumericalAnalysis.tendsto_coordIncDiscreteGrad_pert_of_eq`, `NumericalAnalysis.tendsto_coordIncDiscreteGrad_pert`, `NumericalAnalysis.dotProduct_coordIncDiscreteGrad_sub`, `NumericalAnalysis.dotProduct_coordIncDiscreteGrad_sub_swap`, `NumericalAnalysis.norm_coordIncSegment_sub_le`, `NumericalAnalysis.dist_coordIncSegment_le`, `NumericalAnalysis.coordIncSegment_mem_closedBall`, `NumericalAnalysis.coordIncDiscreteGrad_eq_intervalIntegral`, `NumericalAnalysis.norm_coordIncDiscreteGrad_le`, `NumericalAnalysis.norm_coordIncDiscreteGrad_sub_le`.
- **Abstract one-step adjoint & time-symmetry**: `NumericalAnalysis.IsAdjointStepRel`, `NumericalAnalysis.IsTimeSymmetricStepRel`, `NumericalAnalysis.IsAdjointStepMap`, `NumericalAnalysis.IsTimeSymmetricStepMap`, `NumericalAnalysis.isTimeSymmetricStepRel_comp_adjoint`, `NumericalAnalysis.isTimeSymmetricStepMap_comp_adjoint`.
- **CIDG step relations & exact energy conservation**: `NumericalAnalysis.IsCoordIncStepForward`, `NumericalAnalysis.IsCoordIncStepAdjoint`, `NumericalAnalysis.IsCoordIncStepSymm`, `NumericalAnalysis.isCoordIncStepAdjoint_iff_forward_neg`, `NumericalAnalysis.isCoordIncStepSymm_symm`, `NumericalAnalysis.IsCoordIncStepForward.energy_eq`, `NumericalAnalysis.IsCoordIncStepAdjoint.energy_eq`, `NumericalAnalysis.IsCoordIncStepSymm.energy_eq`, `NumericalAnalysis.eq_of_forall_isCoordIncStepForward`, `NumericalAnalysis.eq_of_forall_isCoordIncStepAdjoint`, `NumericalAnalysis.eq_of_forall_isCoordIncStepSymm`.
- **Witnesses**: `NumericalAnalysis.exists_isCoordIncStepForward_stdSymplectic2D_nontrivial`, `NumericalAnalysis.exists_isCoordIncStepForward_not_energy_preserving_of_nonSkew`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Itoh & Abe 1988](https://doi.org/10.1016/0021-9991(88)90132-5), *Hamiltonian-conserving discrete canonical equations based on variational difference quotients*; [McLachlan, Quispel & Robidoux 1999](https://doi.org/10.1098/rsta.1999.0363), *Geometric integration using discrete gradients*


### Implicit Midpoint Method with Explicit Corrector Iterations

`PaperLib.NumericalAnalysis.TimeIntegration.CorrectedMidpoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/CorrectedMidpoint.lean) · 62 public theorems · 4 definitions · 1,274 lines

Formalization of the $n$-stage implicit midpoint method augmented by $n - 1$ explicit fixed-point corrector steps (`correctedMidpoint n`): its Butcher tableau structure, node consistency, diagonal implicitness, classical order $2$, simplifying assumptions $B(2)$ and $C(1)$ (and failure of order $3$, $B(3)$, and $C(2)$), equivalence with explicit fixed-point corrector iterations (`correctedMidpointIter`, `correctedMidpointStep`), linear-system contraction convergence versus spectral-radius divergence (including complex conjugate eigenvalues of real matrices), and arbitrary-step $A$-stability with explicit lower-triangular stability-pencil inversion, non-$L$-stability, and failure of algebraic stability for $n \ge 2$.

**Main declarations**

- `ButcherTableau.correctedMidpoint`, `ButcherTableau.correctedMidpoint_def`, `ButcherTableau.correctedMidpoint_matrix_apply`, `ButcherTableau.correctedMidpoint_weights_apply`, `ButcherTableau.correctedMidpoint_nodes_apply`, `ButcherTableau.correctedMidpoint_rowSumNorm`, `ButcherTableau.correctedMidpoint_weightNorm`, `ButcherTableau.correctedMidpoint_one_eq_implicitMidpointTableau`: the $n$-stage corrected implicit midpoint Butcher tableau, entry/norm API, and identification with `implicitMidpointTableau` at $n = 1$.
- `ButcherTableau.correctedMidpoint_isNodeConsistent`, `ButcherTableau.correctedMidpoint_isDiagonallyImplicit`, `ButcherTableau.not_correctedMidpoint_isExplicit`, `ButcherTableau.correctedMidpoint_isOrderOne`, `ButcherTableau.correctedMidpoint_isOrderTwo`, `ButcherTableau.not_correctedMidpoint_isOrderThree`, `ButcherTableau.correctedMidpoint_hasQuadratureOrder_two`, `ButcherTableau.not_correctedMidpoint_hasQuadratureOrder_three`, `ButcherTableau.correctedMidpoint_hasStageOrder_one`, `ButcherTableau.not_correctedMidpoint_hasStageOrder_two`: structural properties, classical order conditions, and Butcher simplifying assumptions.
- `ButcherTableau.correctedMidpointIter`, `ButcherTableau.correctedMidpointStep`, `ButcherTableau.isStageSolution_correctedMidpoint_of_step1`, `ButcherTableau.isStageSolution_correctedMidpoint_iff`, `ButcherTableau.stageOut_correctedMidpointIter_eq`, `ButcherTableau.rkStep_correctedMidpoint_eq`: stepwise explicit-corrector fixed-point iteration, stage-equation equivalence, and readout agreement.
- `ButcherTableau.norm_correctedMidpointIter_linear_sub_le`, `ButcherTableau.tendsto_correctedMidpointIter_linear`, `ButcherTableau.tendsto_correctedMidpointStep_linear`, `ButcherTableau.existsUnique_correctedMidpoint_linear_fixedPt`, `ButcherTableau.tendsto_correctedMidpointIter_matrix`, `ButcherTableau.diverges_correctedMidpointIter_of_real_eig`, `ButcherTableau.diverges_correctedMidpointIter_of_complex_eig`: Banach-space and matrix contraction convergence when $\|(\tau / 2) K\| < 1$, and divergence under real or complex eigenvalues with modulus strictly exceeding $1$.
- `ButcherTableau.det_correctedMidpoint_stabilityPencil`, `ButcherTableau.correctedMidpointStabilityPencilInv`, `ButcherTableau.correctedMidpoint_stabilityPencil_mul_inv`, `ButcherTableau.correctedMidpoint_inv_mul_stabilityPencil`, `ButcherTableau.correctedMidpoint_inv_coeff_eq`, `ButcherTableau.correctedMidpoint_veceq_stab_scalar`, `ButcherTableau.correctedMidpoint_stabilityPencil_inv_mulVec_one`, `ButcherTableau.correctedMidpoint_stabilityFunction`, `ButcherTableau.correctedMidpoint_isAStable`, `ButcherTableau.not_correctedMidpoint_isLStable`, `ButcherTableau.not_correctedMidpoint_isAlgebraicallyStable`, `ButcherTableau.not_correctedMidpoint_isSymplecticTableau`: arbitrary-step stability-pencil inversion, invariant $(1, 1)$-Padé stability function $(z + 2) / (2 - z)$, $A$-stability for all $n \ge 1$, non-$L$-stability, and non-algebraic stability for $n \ge 2$, together with $n = 1, 2, 3$, pole $z = 2$, and stability-separation witnesses.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Dutt, Greengard & Rokhlin 2000](https://doi.org/10.1023/a:1022338906936), *Spectral Deferred Correction Methods for Ordinary Differential Equations*; [Burrage & Butcher 1979](https://doi.org/10.1137/0716004), *Stability Criteria for Implicit Runge–Kutta Methods*


### Stiffly Accurate DIRK and ARS(2,2,2) Tableaus

`PaperLib.NumericalAnalysis.TimeIntegration.DIRKTableaus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DIRKTableaus.lean) · 96 public theorems · 9 definitions · 691 lines

Canonical diagonally implicit Runge–Kutta (DIRK) Butcher tableaus and the 2nd-order stiffly accurate Ascher–Ruuth–Spiteri IMEX-RK tableau `ARS(2,2,2)`.

**Main declarations**

- `dirk2Nu`, `dirk2Tableau`, `dirk2Tableau_isNodeConsistent`, `dirk2Tableau_isDiagonallyImplicit`, `dirk2Tableau_isStifflyAccurate`, `dirk2Tableau_isOrderTwo`, `not_dirk2Tableau_isExplicit`, `not_dirk2Tableau_isOrderThree`, `dirk2Tableau_isAStable`, `dirk2Tableau_isLStable`.
- `existsUnique_dirk3Nu_root`, `dirk3Nu`, `dirk3Nu_mem_Icc`, `dirk3Nu_poly`, `dirk3Nu_gt`, `dirk3Nu_lt`, `dirk3Beta1`, `dirk3Beta2`, `dirk3Tableau`, `dirk3Tableau_isNodeConsistent`, `dirk3Tableau_isDiagonallyImplicit`, `dirk3Tableau_isStifflyAccurate`, `dirk3Tableau_isOrderThree`, `not_dirk3Tableau_isExplicit`.
- `ars222Delta`, `ars222Tableau`, `ars222Tableau_hasSharedNodes`, `ars222Tableau_isNodeConsistent`, `ars222Tableau_isDIRKExplicit`, `ars222Tableau_isStifflyAccurate`, `ars222Tableau_isIMEXOrderTwo`, `not_ars222Tableau_isIMEXOrderThree`, `ars222Tableau_snd_comp_last_eq_zero`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Ascher, Ruuth & Spiteri 1997](https://doi.org/10.1016/s0168-9274(97)00056-1), *Implicit-explicit Runge-Kutta methods for time-dependent partial differential equations*


### Non-Autonomous Runge–Kutta Methods, Abstract Deferred Correction, and Dahlquist Stability

`PaperLib.NumericalAnalysis.TimeIntegration.DeferredCorrection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DeferredCorrection.lean) · 88 public theorems · 14 definitions · 874 lines

Non-autonomous Runge–Kutta stage equations and Butcher simplifying assumptions $B(p)$ / $C(q)$, abstract Banach-space deferred correction (DeC) contraction and accuracy-order theory, and Dahlquist boundedness / non-$A$-stability for nonconstant polynomial amplification factors including truncated exponential Taylor polynomials.

**Main declarations**

- `ButcherTableau.stageMapNonauto`, `ButcherTableau.stageOutNonauto`, `ButcherTableau.IsStageSolutionNonauto`, `ButcherTableau.explicitStagesNonauto`, `ButcherTableau.explicitStepNonauto`, `ButcherTableau.stageMapNonauto_const`, `ButcherTableau.stageOutNonauto_const`, `ButcherTableau.explicitStagesNonauto_const`, `ButcherTableau.explicitStepNonauto_const`, `ButcherTableau.isStageSolutionNonauto_explicitStagesNonauto`, `ButcherTableau.eq_explicitStagesNonauto_of_isStageSolutionNonauto`, `ButcherTableau.existsUnique_isStageSolutionNonauto_of_isExplicit`, `ButcherTableau.contractingWith_stageMapNonauto`, `ButcherTableau.existsUnique_isStageSolutionNonauto`.
- `ButcherTableau.HasQuadratureOrder`, `ButcherTableau.HasStageOrder`, `ButcherTableau.HasQuadratureOrder.mono`, `ButcherTableau.HasQuadratureOrder.isOrderOne`, `ButcherTableau.HasQuadratureOrder.isOrderTwo`, `ButcherTableau.HasQuadratureOrder.isOrderThree`, `ButcherTableau.HasStageOrder.mono`, `ButcherTableau.HasStageOrder.isNodeConsistent`, `ButcherTableau.isOrderThree_of_hasStageOrder_two`, `forwardEulerTableau_hasQuadratureOrder_one`, `not_forwardEulerTableau_hasQuadratureOrder_two`, `forwardEulerTableau_hasStageOrder`, `implicitMidpointTableau_hasQuadratureOrder_two`, `not_implicitMidpointTableau_hasQuadratureOrder_three`, `implicitMidpointTableau_hasStageOrder_one`, `not_implicitMidpointTableau_hasStageOrder_two`, `heunTableau_hasQuadratureOrder_two`, `not_heunTableau_hasQuadratureOrder_three`, `heunTableau_hasStageOrder_one`, `not_heunTableau_hasStageOrder_two`.
- `DeferredCorrection.IsIteration`, `DeferredCorrection.isIteration_const_of_eq_zero`, `DeferredCorrection.resolvedStep`, `DeferredCorrection.resolvedIter`, `DeferredCorrection.isIteration_resolvedIter`, `DeferredCorrection.IsIteration.eq_resolvedIter`, `DeferredCorrection.IsIteration.eq_of_injective`, `DeferredCorrection.norm_step_sub_le`, `DeferredCorrection.norm_iter_sub_le`, `DeferredCorrection.tendsto_of_lt_one`, `DeferredCorrection.unique_zero`, `DeferredCorrection.contractingWith_resolvedStep`, `DeferredCorrection.existsUnique_zero`, `DeferredCorrection.norm_iter_sub_exact_min_le`, `DeferredCorrection.norm_iter_sub_exact_succ_min_le`, `DeferredCorrection.norm_iter_sub_le_pow`, `DeferredCorrection.exists_isIteration_and_not`.
- `Dahlquist.expTaylorPolynomial`, `Dahlquist.expTaylorPoly`, `Dahlquist.expTaylorPoly_eq_eval`, `Dahlquist.natDegree_expTaylorPolynomial`, `Dahlquist.leadingCoeff_expTaylorPolynomial`, `Dahlquist.stabilityRegion`, `Dahlquist.IsAStableAmplification`, `ButcherTableau.IsAStable.isAStableAmplification`, `Dahlquist.isBounded_stabilityRegion_poly`, `Dahlquist.not_isAStableAmplification_poly`, `Dahlquist.isBounded_stabilityRegion_expTaylorPoly`, `Dahlquist.not_isAStableAmplification_expTaylorPoly`, `Dahlquist.isAStableAmplification_expTaylorPoly_zero`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Dutt, Greengard & Rokhlin 2000](https://doi.org/10.1023/a:1022338906936), *Spectral Deferred Correction Methods for Ordinary Differential Equations*; [Dahlquist 1963](https://doi.org/10.1007/bf01963532), *A special stability problem for linear multistep methods*


### Embedded Collocation Runge–Kutta Integrators and Discontinuity Tracking for Delay Equations

`PaperLib.NumericalAnalysis.TimeIntegration.DelayCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DelayCollocation.lean) · 65 public theorems · 12 definitions · 1,086 lines

History-candidate trajectory splicing, enclosed ordinary vector fields for multi-delay state- and time-dependent retarded functional differential equations, constrained-step invariance and one-step early termination of explicit-stage collocation completion, Banach contraction and geometric waveform convergence of unconstrained collocation Runge–Kutta stage-slope operators on overlapping steps ($h > \tau$ or $\tau = 0$), additive constant-delay discontinuity propagation lattices, sample-grid sign-change root enclosures and Lipschitz uniqueness for state-dependent derivative jumps, and concrete overlapping-step and threshold sharpness witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `ButcherTableau.historySplice`: spliced history-candidate trajectory across `tPrev`.
- `ButcherTableau.enclosedDelayField`, `ButcherTableau.enclosedConstDelayField`: enclosed ordinary vector fields for multi-delay and constant-delay retarded equations.
- `ButcherTableau.ddeStageMap`, `ButcherTableau.ddeStageOut`, `ButcherTableau.ddeExplicitCollocationStep`: enclosed Runge–Kutta stage operators and explicit-stage collocation completion operator.
- `ButcherTableau.collocationLebesgueIntConst`: integrated `[0, 1]` Lebesgue constant for collocation nodes.
- `ButcherTableau.ddeCollocationSlopeMap`, `ButcherTableau.ddeCollocationIterPoly`: unconstrained collocation stage-slope fixed-point operator and iterated waveform polynomials.
- `ButcherTableau.propagatedDiscontinuities`, `ButcherTableau.discontinuityResidual`, `ButcherTableau.uniformSamplePoint`: propagated constant-delay discontinuity lattice, state-dependent jump residual, and uniform sample grid.

**Main results**

- `ButcherTableau.continuous_historySplice`, `ButcherTableau.norm_historySplice_sub_le`: continuity and perturbation stability of `historySplice`.
- `ButcherTableau.hasDerivWithinAt_enclosedDelayField_iff`, `ButcherTableau.hasDerivWithinAt_enclosedDelayField_iff_of_eqOn_Iic`: derivative exactness of enclosed delay fields.
- `ButcherTableau.ddeExplicitCollocationStep_eq_of_step_le_delay`, `ButcherTableau.ddeExplicitCollocationStep_idempotent_of_step_le_delay`: constrained-step candidate independence and one-step waveform idempotence.
- `ButcherTableau.norm_collocationPoly_sub_le_on_Icc`, `ButcherTableau.isFixedPt_ddeCollocationSlopeMap_iff`, `ButcherTableau.contractingWith_ddeCollocationSlopeMap`, `ButcherTableau.existsUnique_isFixedPt_ddeCollocationSlopeMap`, `ButcherTableau.norm_ddeCollocationIterPoly_sub_le`, `ButcherTableau.norm_ddeCollocationIterPoly_sub_apriori_le`, `ButcherTableau.tendstoUniformlyOn_ddeCollocationIterPoly`: exact collocation characterization, Banach contraction, and geometric uniform waveform convergence on unconstrained steps.
- `ButcherTableau.mono_propagatedDiscontinuities`, `ButcherTableau.add_nsmul_mem_propagatedDiscontinuities`, `ButcherTableau.exists_stateDepDiscontinuity_of_sign_change`, `ButcherTableau.strictMonoOn_sub_stateDepDelay`, `ButcherTableau.unique_stateDepDiscontinuity_of_lipschitz`: discontinuity propagation lattice inclusion, sign-change root enclosure, and Lipschitz uniqueness.
- `ButcherTableau.unconstrained_midpoint_dde_witness`, `ButcherTableau.not_exists_fixedPt_ddeCollocationSlopeMap_threshold`: overlapping-step positive witness and critical contraction-threshold sharpness counterexample.

**Sources**: [Bellen & Zennaro 2003](https://doi.org/10.1093/acprof:oso/9780198506546.001.0001), *Numerical Methods for Delay Differential Equations*; [Brunner 2004](https://doi.org/10.1017/cbo9780511543234), *Collocation Methods for Volterra Integral and Related Functional Differential Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*


### Discrete Gradient Methods for Skew-Gradient Dynamical Systems

`PaperLib.NumericalAnalysis.TimeIntegration.DiscreteGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DiscreteGradient.lean) · 43 public theorems · 8 definitions · 925 lines

Reusable discrete-gradient infrastructure on Euclidean spaces $\mathbb{R}^n$ (`Fin n → ℝ`), including the discrete-gradient consistency and mean-value axioms, energy preservation for skew-gradient integrators, and full verification of the three canonical discrete gradient constructions (mean-value / averaged vector field, Gonzalez midpoint, and Itoh–Abe coordinate increment) together with linear-gradient preservation and nonlinear Hamiltonian witnesses.

**Main declarations**

- **Core predicates & energy preservation**: `NumericalAnalysis.IsDiscreteGradient`, `NumericalAnalysis.isDiscreteGradient_def`, `NumericalAnalysis.isDiscreteGradient_iff`, `NumericalAnalysis.IsLinearGradientPreserving`, `NumericalAnalysis.IsDiscreteSkewGradientStep`, `NumericalAnalysis.isDiscreteSkewGradientStep_iff_div`, `NumericalAnalysis.discreteSkewGradientStep_preserves_hamiltonian`.
- **Averaged vector field (mean-value) discrete gradient**: `NumericalAnalysis.avgDiscreteGradient`, `NumericalAnalysis.avgDiscreteGradient_def`, `NumericalAnalysis.avgDiscreteGradient_apply`, `NumericalAnalysis.avgDiscreteGradient_diag`, `NumericalAnalysis.dotProduct_avgDiscreteGradient_sub`, `NumericalAnalysis.continuous_avgDiscreteGradient`, `NumericalAnalysis.isDiscreteGradient_avgDiscreteGradient`, `NumericalAnalysis.isLinearGradientPreserving_avgDiscreteGradient`.
- **Gonzalez midpoint discrete gradient**: `NumericalAnalysis.midpointDiscreteGradient`, `NumericalAnalysis.midpointDiscreteGradient_def`, `NumericalAnalysis.midpointDiscreteGradient_self`, `NumericalAnalysis.midpointDiscreteGradient_of_ne`, `NumericalAnalysis.dotProduct_midpointDiscreteGradient_sub`, `NumericalAnalysis.continuous_midpointDiscreteGradient`, `NumericalAnalysis.isDiscreteGradient_midpointDiscreteGradient`, `NumericalAnalysis.isLinearGradientPreserving_midpointDiscreteGradient`.
- **Itoh–Abe coordinate increment discrete gradient**: `NumericalAnalysis.coordHybrid`, `NumericalAnalysis.coordDiscreteGradient`, `NumericalAnalysis.coordDiscreteGradient_def`, `NumericalAnalysis.coordDiscreteGradient_apply`, `NumericalAnalysis.coordDiscreteGradient_self`, `NumericalAnalysis.dotProduct_coordDiscreteGradient_sub`, `NumericalAnalysis.continuous_coordDiscreteGradient`, `NumericalAnalysis.isDiscreteGradient_coordDiscreteGradient`, `NumericalAnalysis.isLinearGradientPreserving_coordDiscreteGradient`.
- **Witnesses**: `NumericalAnalysis.coupledQuarticHamiltonian`, `NumericalAnalysis.isDiscreteGradient_coupledQuartic_avg`, `NumericalAnalysis.isDiscreteGradient_coupledQuartic_midpoint`, `NumericalAnalysis.isDiscreteGradient_coupledQuartic_coord`, `NumericalAnalysis.exists_not_isDiscreteGradient`, `NumericalAnalysis.exists_nonSkew_not_energyPreserving`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [McLachlan, Quispel & Robidoux 1999](https://doi.org/10.1098/rsta.1999.0363), *Geometric integration using discrete gradients*; [Gonzalez 1996](https://doi.org/10.1007/bf02440162), *Time integration and discrete Hamiltonian systems*; [Itoh & Abe 1988](https://doi.org/10.1016/0021-9991(88)90132-5), *Hamiltonian-conserving discrete canonical equations based on variational difference quotients*


### Coordinate Increment Discrete Gradients: Second-Order Jets and Global Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.DiscreteGradientOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DiscreteGradientOrder.lean) · 32 public theorems · 11 definitions · 1,339 lines

Totalized set-indexed coordinate increment discrete gradient (CIDG) one-step maps with unconditional energy conservation, quadratic expansions of Itoh–Abe discrete gradients on closed balls, smooth (`C^2` operator, `C^3` Hamiltonian) local solvability, time-symmetry, first-order local truncation bounds for CIDG-I/II, second-order (`O(|h|^3)` local, `O(h^2)` global) convergence for symmetric composite CIDG-C, and a 2D symplectic harmonic oscillator witness.

**Main declarations**

- **Totalized step maps & closed-ball bridge**: `NumericalAnalysis.cidgForwardStepOn`, `NumericalAnalysis.cidgAdjointStepOn`, `NumericalAnalysis.cidgSymmStepOn`, `*_eq_of_unique`, `*_zero`, `*_energy_eq`, `cidgSymmStepOn_iterate_energy_eq`, `*_closedBall_eq`, `cidgSymmStepOn_closedBall_isCoordIncStepSymm`, `cidgSymmStepOn_closedBall_neg_self`.
- **Second-order discrete gradient expansion**: `NumericalAnalysis.coordIncWeightForward`, `NumericalAnalysis.coordIncWeightAdjoint`, `NumericalAnalysis.coordIncSecondTerm`, `NumericalAnalysis.coordIncSecondTermAdjoint`, `NumericalAnalysis.exists_norm_coordIncDiscreteGrad_sub_secondTerm_le`.
- **Smooth order, global convergence & witness**: `NumericalAnalysis.contDiffOn_noncanonicalHamiltonianVec`, `NumericalAnalysis.exists_cidgStepOn_closedBall_jet`, `NumericalAnalysis.exists_cidgStepOn_local_truncation_le`, `NumericalAnalysis.exists_cidgSymmStepOn_global_error_le`, `NumericalAnalysis.exists_cidgSymmStepOn_harmonicOscillator2D_witness`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Itoh & Abe 1988](https://doi.org/10.1016/0021-9991(88)90132-5), *Hamiltonian-conserving discrete canonical equations based on variational difference quotients*; [McLachlan, Quispel & Robidoux 1999](https://doi.org/10.1098/rsta.1999.0363), *Geometric integration using discrete gradients*


### Local Banach Contraction Solvability for Coordinate Increment Discrete Gradients

`PaperLib.NumericalAnalysis.TimeIntegration.DiscreteGradientSolver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DiscreteGradientSolver.lean) · 32 public theorems · 4 definitions · 1,061 lines

Local Banach fixed-point solvability and uniqueness on closed sup-norm balls `Metric.closedBall c r` (`Fin m → ℝ`) for the forward (`cidgForwardBallStep`), adjoint (`cidgAdjointBallStep`), and symmetric composite (`cidgSymmBallStep`) coordinate increment discrete gradient integrators, together with exact energy conservation, local adjoint inversion, local time-symmetry, and a nonlinear non-separable 2D instantiation witness.

**Main declarations**

- `NumericalAnalysis.mapsTo_cidgForwardBallMap`, `NumericalAnalysis.mapsTo_cidgAdjointBallMap`, `NumericalAnalysis.contractingWith_cidgForwardBallMap`, `NumericalAnalysis.contractingWith_cidgAdjointBallMap`: self-mapping and `ContractingWith` certificates on `↥(Metric.closedBall c r)`.
- `NumericalAnalysis.half_contr_of_contr`, `NumericalAnalysis.half_ball_of_ball`, `NumericalAnalysis.cidgForwardBallStep`, `NumericalAnalysis.cidgAdjointBallStep`, `NumericalAnalysis.cidgSymmBallStep`, `NumericalAnalysis.cidgForwardBallStep_zero`, `NumericalAnalysis.cidgAdjointBallStep_zero`, `NumericalAnalysis.cidgSymmBallStep_zero`.
- `NumericalAnalysis.cidgForwardBallStep_mem_closedBall`, `NumericalAnalysis.cidgAdjointBallStep_mem_closedBall`, `NumericalAnalysis.cidgSymmBallStep_mem_closedBall`, `NumericalAnalysis.dist_cidgSymmBallStep_center_le`, `NumericalAnalysis.cidgSymmBallStep_mem_closedBall_add`, `NumericalAnalysis.cidgSymmBallStep_mem_three_quarter_closedBall`.
- `NumericalAnalysis.cidgForwardBallStep_isCoordIncStepForward`, `NumericalAnalysis.cidgAdjointBallStep_isCoordIncStepAdjoint`, `NumericalAnalysis.cidgSymmBallStep_isCoordIncStepSymm`.
- `NumericalAnalysis.dist_cidgForwardBallStep_sub_le`, `NumericalAnalysis.dist_cidgAdjointBallStep_sub_le`, `NumericalAnalysis.dist_cidgSymmBallStep_sub_le`.
- `NumericalAnalysis.eq_cidgForwardBallStep_of_isCoordIncStepForward`, `NumericalAnalysis.existsUnique_isCoordIncStepForward_closedBall`, `NumericalAnalysis.eq_cidgAdjointBallStep_of_isCoordIncStepAdjoint`, `NumericalAnalysis.existsUnique_isCoordIncStepAdjoint_closedBall`, `NumericalAnalysis.eq_cidgSymmBallStep_of_isCoordIncStepSymm`.
- `NumericalAnalysis.cidgForwardBallStep_energy_eq`, `NumericalAnalysis.cidgAdjointBallStep_energy_eq`, `NumericalAnalysis.cidgSymmBallStep_energy_eq`.
- `NumericalAnalysis.cidgAdjointBallStep_cidgForwardBallStep_neg`, `NumericalAnalysis.cidgForwardBallStep_cidgAdjointBallStep_neg`, `NumericalAnalysis.cidgSymmBallStep_neg_self`, `NumericalAnalysis.cidgForwardBallStep_cidgAdjointBallStep_neg_of_symm`.
- `NumericalAnalysis.exists_cidgSymmBallStep_stdSymplectic2D_nontrivial`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [McLachlan, Quispel & Robidoux 1999](https://doi.org/10.1098/rsta.1999.0363), *Geometric integration using discrete gradients*; [Itoh & Abe 1988](https://doi.org/10.1016/0021-9991(88)90132-5), *Hamiltonian-conserving discrete canonical equations based on variational difference quotients*


### Discrete Polarization and Explicit, Implicit, and Lagged Discrete Grönwall Bounds

`PaperLib.NumericalAnalysis.TimeIntegration.DiscreteGronwall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DiscreteGronwall.lean) · 30 public theorems · 0 definitions · 843 lines

This module establishes discrete polarization identities, elementary quadratic absorption bounds, and explicit, implicit, and lagged-dissipation discrete Bihari–Grönwall–Bellman energy inequalities on sequences and uniform time meshes (both under implicit step-size bounds $a \Delta t \le 1/2$ and unconditionally under linear $\sqrt{E_n}$ forcing on $\Delta t = T / N$).

**Main declarations**

- `sub_mul_self_eq_half`, `two_mul_sub_mul_self_eq`, `mul_le_quarter_sq_add_sq`, `sq_add_le_two_mul_sq`: discrete polarization identities and elementary quadratic inequalities.
- `prod_one_add_eq_one_add_sum`, `add_sum_mul_prod_one_add_eq`, `prod_one_add_le_exp_sum`, `discrete_gronwall_prod`, `discrete_gronwall_exp_sum`, `discrete_gronwall_pow`, `discrete_gronwall_exp`, `discrete_gronwall_time_mesh`, `discrete_gronwall_affine_exp`, `discrete_gronwall_step_affine_pow`, `discrete_gronwall_step_affine_exp`: telescoping product identities and variable-weight, constant-weight, time-mesh, affine-forcing, and stepwise affine Duhamel explicit discrete Grönwall inequalities.
- `sum_Icc_one_eq_sum_range_add`, `implicit_step_absorb`, `implicit_discrete_gronwall_pow`, `implicit_discrete_gronwall_exp`: index splitting, single-step absorption, and power and exponential implicit discrete Grönwall inequalities on finite time meshes.
- `sum_Icc_sub_pred_add_lagged_eq`, `implicit_lagged_energy_gronwall_le`, `implicit_lagged_dissipation_sum_le`, `implicit_lagged_diss_only_sum_le`, `implicit_lagged_quad_sum_le`, `unconditional_uniform_grid_energy_gronwall_le`, `unconditional_uniform_grid_dissipation_sum_le`, `unconditional_uniform_grid_diss_only_sum_le`, `unconditional_uniform_grid_quad_sum_le`: lagged-dissipation discrete energy Grönwall bounds under $a \Delta t \le 1/2$ and unconditional uniform-grid $\Delta t = T / N$ energy and cumulative dissipation bounds under linear $\sqrt{E_n}$ forcing.
- `discrete_gronwall_nonneg_forcing_exp_sum`, `discrete_gronwall_nonneg_forcing_exp_sum_of_le`: discrete Grönwall inequalities with non-negative cumulative dissipation and forcing sums.

**Sources**: [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*


### Discrete Multiplier Method and Conservation Law Multipliers for ODEs

`PaperLib.NumericalAnalysis.TimeIntegration.DiscreteMultiplier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DiscreteMultiplier.lean) · 93 public theorems · 17 definitions · 1,323 lines

Flags: 1 formalization caveat

Banach-space and finite-dimensional theory of conserved quantities, conservation law multipliers, and conservative one-step numerical methods via the Discrete Multiplier Method (DMM), following Wan, Bihlo, and Nave (2017):

1. Local ODE solutions (`IsLocalODESolOn`), conserved quantities (`IsConservedQuantityOn`) with constancy on preconnected domains, and local Picard–Lindelöf existence on open product domains `I ×ˢ U` (`exists_isLocalODESolOn_of_continuousOn_locallyLipschitz`).
2. Velocity-dependent and state-dependent conservation law multipliers (`IsGenConservationLawMultiplier`, `IsConservationLawMultiplier`, `IsConservationLawMultiplierOn`) and the Wan–Bihlo–Nave characterization (Theorem 4 of Wan–Bihlo–Nave 2017): equivalence between existence of a unique continuous multiplier `Λ(t, x) = D_x ψ(t, x)` with `Λ(t, x) f(t, x) = -∂_t ψ(t, x)` and `ψ` being a conserved quantity, plus the autonomous specialization.
3. One-step DMM difference operators (`discreteStateDiff`, `discreteTimeDiff`, `discretePartialTimeDiff`), consistency in the `C^2` supremum norm (`c2Norm`, `IsConsistentOneStepMap`), the Wan–Bihlo–Nave discrete multiplier conservation theorem (Theorem 17 of Wan–Bihlo–Nave 2017: `isConservativeOneStepMethodOn_of_discreteMultiplier`), multi-step inductive conservation, and conservative vs. Lipschitz invariant error bounds.
4. Finite-dimensional coordinate and Euclidean matrix bridges (`matrixToCLM`, `rectJacobianMatrix`, `euclideanMatrixToCLM`, `euclideanJacobianMatrix`) and concrete non-vacuity and sharpness witnesses (planar harmonic oscillator midpoint DMM vs. Forward Euler, non-autonomous quadratic ODE, and coordinate matrix multiplier).

**Main declarations**

- `NumericalAnalysis.IsLocalODESolOn`, `NumericalAnalysis.IsConservedQuantityOn`, `NumericalAnalysis.IsConservedQuantityOn.eq_const`, `NumericalAnalysis.exists_isLocalODESolOn_of_continuousOn_locallyLipschitz`.
- `NumericalAnalysis.IsGenConservationLawMultiplier`, `NumericalAnalysis.IsConservationLawMultiplier`, `NumericalAnalysis.IsConservationLawMultiplierOn`, `NumericalAnalysis.isConservationLawMultiplier_of_fderiv`, `NumericalAnalysis.eq_fderiv_and_apply_eq_neg_deriv_of_isConservationLawMultiplier`, `NumericalAnalysis.existsUnique_isConservationLawMultiplier_iff_isConservedQuantityOn`, `NumericalAnalysis.isConservedQuantityOn_autonomous_iff`.
- `NumericalAnalysis.discreteStateDiff`, `NumericalAnalysis.discreteTimeDiff`, `NumericalAnalysis.discretePartialTimeDiff`, `NumericalAnalysis.IsConservativeOneStepMethodOn`, `NumericalAnalysis.IsConservativeOneStepMethod`, `NumericalAnalysis.c2Norm`, `NumericalAnalysis.IsConsistentOneStepMap`, `NumericalAnalysis.isConservativeOneStepMethodOn_of_discreteMultiplier`, `NumericalAnalysis.eq_of_isConservativeOneStepMethodOn_iterate`.
- `NumericalAnalysis.norm_psi_step_sub_exact_le_of_lipschitz`, `NumericalAnalysis.norm_psi_step_sub_exact_le_of_conservative`.
- `NumericalAnalysis.matrixToCLM`, `NumericalAnalysis.rectJacobianMatrix`, `NumericalAnalysis.euclideanMatrixToCLM`, `NumericalAnalysis.euclideanJacobianMatrix`, `NumericalAnalysis.exists_harmonicOscillator_dmm_vs_euler_witness`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Wan, Bihlo & Nave 2016](https://doi.org/10.1137/140997944), *The Multiplier Method to Construct Conservative Finite Difference Schemes for Ordinary and Partial Differential Equations*


### Higher-Order Discrete Variational Calculus, Discrete Noether's Theorem, and Moving Frames

`PaperLib.NumericalAnalysis.TimeIntegration.DiscreteNoether` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DiscreteNoether.lean) · 87 public theorems · 15 definitions · 1,366 lines

Reusable theory of arbitrary-order (`n : ℕ`) discrete jet spaces over the whole-line lattice `ℤ`, proved entirely under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), extending `namespace VariationalIntegrator` with:

1. Whole-line lattice forward/backward shifts (`shiftFwd`, `shiftBwd`), forward difference operators (`fwdDiff`), telescoping conservation on `ℤ`, and arbitrary-order discrete jets (`discreteJet`).
2. Order-`n` discrete slot partial derivatives (`discreteSlotPartial`), the discrete Euler–Lagrange operator (`discreteEulerOp`), finite-support discrete action sums (`discreteJetSum`), finite-support discrete Hamilton's principle (`isStationary_discreteJetSum_iff_discreteEulerOp_eq_zero`), and the exact `n = 1, d = 1` bridge to `IsScalarDiscreteEulerLagrange`.
3. Discrete variational symmetries (`IsDiscreteVariationalSymmetry`), infinitesimal prolongation (`discreteProlongVec`), general-order discrete Noether currents (`discreteNoetherCurrent`), the fundamental telescoping identity (`fwdDiff_discreteNoetherCurrent_add`), discrete Noether's theorem (`fwdDiff_discreteNoetherCurrent_eq_zero`), differentiation of smooth 1-parameter Lie symmetry families (`discreteProlongVec_eq_zero_of_invariant`), and explicit order-`1` and order-`2` current specializations.
4. Equivariant discrete right moving frames (`IsRightMovingFrameOn`), single-frame and multi-frame invariantization (`invariantize`, `invariantizeAt`, `multiInvariantize`), `G`-invariance of invariantized observables, and Jacobian covariance of `discreteEulerOp` under `G`-invariant discrete Lagrangians.
5. Non-vacuity and sharpness witnesses for the second-order discrete biharmonic Lagrangian `(w 2 0 - 2 * w 1 0 + w 0 0) ^ 2 / 2` versus non-invariant perturbations and moving-frame invariantization.

**Main definitions**

- `VariationalIntegrator.shiftFwd`, `VariationalIntegrator.shiftBwd`, `VariationalIntegrator.fwdDiff`, `VariationalIntegrator.discreteJet`: lattice shifts, forward differences, and order-`n` forward discrete jets on `ℤ`.
- `VariationalIntegrator.discreteSlotPartial`, `VariationalIntegrator.discreteEulerOp`, `VariationalIntegrator.discreteJetSum`: slot partial derivatives, order-`n` discrete Euler–Lagrange operator, and finite-window discrete action sums.
- `VariationalIntegrator.IsDiscreteVariationalSymmetry`, `VariationalIntegrator.discreteProlongVec`, `VariationalIntegrator.discreteNoetherCurrent`: prolonged diagonal symmetries, infinitesimal prolongation, and discrete Noether currents.
- `VariationalIntegrator.IsRightMovingFrameOn`, `VariationalIntegrator.jetSlice`, `VariationalIntegrator.invariantize`, `VariationalIntegrator.invariantizeAt`, `VariationalIntegrator.multiInvariantize`: discrete right moving frames and single- and multi-frame invariantization operators.

**Main results**

- `VariationalIntegrator.sum_fwdDiff_range`, `VariationalIntegrator.eq_const_of_fwdDiff_eq_zero`: telescoping difference sums and whole-line conservation on `ℤ`.
- `VariationalIntegrator.hasDerivAt_discreteJetSum`, `VariationalIntegrator.isStationary_discreteJetSum_iff_discreteEulerOp_eq_zero`, `VariationalIntegrator.isStationary_discreteJetSum_Icc_iff_discreteEulerOp_eq_zero`, `VariationalIntegrator.isScalarDiscreteEulerLagrange_iff_discreteEulerOp_eq_zero`: higher-order discrete Hamilton's principle and two-point scalar bridge.
- `VariationalIntegrator.fwdDiff_discreteNoetherCurrent_add`, `VariationalIntegrator.fwdDiff_discreteNoetherCurrent_eq_zero`, `VariationalIntegrator.discreteNoetherCurrent_eq_const`, `VariationalIntegrator.discreteProlongVec_eq_zero_of_invariant`, `VariationalIntegrator.discreteNoetherCurrent_eq_const_of_invariant`: fundamental telescoping identity and arbitrary-order discrete Noether's theorem.
- `VariationalIntegrator.invariantize_smul_eq`, `VariationalIntegrator.multiInvariantize_smul_eq`, `VariationalIntegrator.isDiscreteVariationalSymmetry_multiInvariantize`, `VariationalIntegrator.discreteEulerOp_eq_sum_fderiv_smul`, `VariationalIntegrator.discreteEulerOp_smul_eq_zero_iff`: moving-frame invariantization and Jacobian covariance of the discrete Euler–Lagrange operator.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Hydon & Mansfield 2011](https://doi.org/10.1098/rspa.2011.0158), *Extensions of Noether's Second Theorem: from continuous to discrete systems*; [Marsden & West 2001](https://doi.org/10.1017/s096249290100006x), *Discrete mechanics and variational integrators*


### Discrete Gradients for Dissipative and Conservative Flows

`PaperLib.NumericalAnalysis.TimeIntegration.DissipativeGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/DissipativeGradient.lean) · 77 public theorems · 8 definitions · 880 lines

Structure-preserving discrete gradient calculus on real inner product spaces `H` and `EuclideanSpace ℝ (Fin d)` for dissipative ($\dot{x} = B(x) \nabla E(x)$ with $B \le 0$) and conservative ($\langle \nabla I(x), B(x) \nabla E(x) \rangle = 0$) systems:

1. `NumericalAnalysis.IsDiscreteGrad` and `NumericalAnalysis.IsConsistentDiscreteGrad`: algebraic closure, continuity-implies-consistency, and 1D scalar uniqueness.
2. Average Vector Field (`NumericalAnalysis.avgVectorField`), Gonzalez midpoint (`NumericalAnalysis.gonzalezDiscreteGradient`), and Itoh–Abe coordinate (`NumericalAnalysis.itohAbeDiscreteGradient`) discrete gradients, consistency, discrete chain rule proofs, and exact evaluations on affine, quadratic-affine, and diagonal quadratic-affine functionals.
3. Continuous dissipative flow monotonicity and invariant conservation, discrete step predicate `NumericalAnalysis.IsDiscreteGradStep`, divided-difference equivalences, single-step and multi-step energy dissipation and invariant conservation, plus positive and sharpness witnesses.

**Main declarations**

- `NumericalAnalysis.IsDiscreteGrad`, `NumericalAnalysis.IsConsistentDiscreteGrad`, `NumericalAnalysis.IsDiscreteGrad.real_eq_div`, `NumericalAnalysis.isDiscreteGrad_real_unique`
- `NumericalAnalysis.avgVectorField`, `NumericalAnalysis.isDiscreteGrad_avgVectorField`, `NumericalAnalysis.gonzalezDiscreteGradient`, `NumericalAnalysis.isDiscreteGrad_gonzalezDiscreteGradient`, `NumericalAnalysis.itohAbeDiscreteGradient`, `NumericalAnalysis.isDiscreteGrad_itohAbeDiscreteGradient`
- `NumericalAnalysis.antitoneOn_of_dissipativeFlow`, `NumericalAnalysis.invariant_eq_of_conservativeFlow`, `NumericalAnalysis.IsDiscreteGradStep`, `NumericalAnalysis.discrete_energy_le_of_isDiscreteGradStep`, `NumericalAnalysis.discrete_conserved_eq_of_isDiscreteGradStep`

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [McLachlan, Quispel & Robidoux 1999](https://doi.org/10.1098/rsta.1999.0363), *Geometric integration using discrete gradients*; [Gonzalez 1996](https://doi.org/10.1007/bf02440162), *Time integration and discrete Hamiltonian systems*; [Quispel & McLaren 2008](https://doi.org/10.1088/1751-8113/41/4/045206), *A new class of energy-preserving numerical integration methods*; [Itoh & Abe 1988](https://doi.org/10.1016/0021-9991(88)90132-5), *Hamiltonian-conserving discrete canonical equations based on variational difference quotients*


### Embedded Runge–Kutta Pairs, Zero-Node Extensions, and Gauss–Legendre Error Estimation

`PaperLib.NumericalAnalysis.TimeIntegration.EmbeddedRungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/EmbeddedRungeKutta.lean) · 52 public theorems · 10 definitions · 1,142 lines

Under standard Lean axioms, this module develops embedded Runge–Kutta Butcher tableaus `EmbeddedButcherTableau`, local truncation defect comparisons, the classical Heun–Euler 2(1) pair `heunEulerTableau`, canonical `c₀ = 0` embedded extensions `ButcherTableau.extendWithZeroNode` (including first-same-as-last stage reuse under stiff accuracy and Vandermonde existence and uniqueness of order-`s` embedded weights), and linear-autonomous stage uniqueness, diagonal Padé `(4, 4)` stability, and exact embedded error estimation for the 4-stage order-8 Gauss–Legendre collocation scheme `ButcherTableau.gaussCollocation 3`.

**Main declarations**

- `EmbeddedButcherTableau`, `EmbeddedButcherTableau.embeddedTableau`, `EmbeddedButcherTableau.embeddedStageOut`, `EmbeddedButcherTableau.errorEstimate`, `EmbeddedButcherTableau.errorEstimate_eq_smul_sum`, `EmbeddedButcherTableau.errorEstimate_zero_step`, `EmbeddedButcherTableau.errorEstimate_eq_defect_sub`, `EmbeddedButcherTableau.abs_norm_sub_le_norm_errorEstimate`, `EmbeddedButcherTableau.norm_errorEstimate_le_of_localError`: embedded Runge–Kutta tableaus, embedded readouts, error estimators, and local truncation defect bounds.
- `heunEulerTableau`, `heunEulerTableau_isOrderTwo`, `heunEulerTableau_embedded_isOrderOne`, `not_heunEulerTableau_embedded_isOrderTwo`, `heunEulerTableau_errorEstimate_explicitStages`: classical explicit Heun–Euler 2(1) embedded pair and closed-form stage error estimator.
- `ButcherTableau.extendWithZeroNode`, `ButcherTableau.extendWithZeroNode_isNodeConsistent_iff`, `ButcherTableau.extendWithZeroNode_isExplicit_iff`, `ButcherTableau.extendWithZeroNode_stage_zero_eq`, `ButcherTableau.extendWithZeroNode_isStageSolution_iff`, `ButcherTableau.extendWithZeroNode_stageOut_eq`, `ButcherTableau.extendWithZeroNode_errorEstimate_eq`, `ButcherTableau.extendWithZeroNode_fsal_stage_reuse`, `ButcherTableau.HasQuadratureOrderUpTo`, `ButcherTableau.existsUnique_embeddedWeights_hasQuadratureOrderUpTo`, `ButcherTableau.not_embedded_hasQuadratureOrderUpTo_succ_of_ne_zero`: canonical `(s + 1)`-stage extension prepending `c₀ = 0`, stiffly accurate FSAL reuse, Vandermonde order-`s` embedded weights, and the order-`s + 1` obstruction for `γ₀ ≠ 0`.
- `eq_of_isStageSolution_gaussCollocation_linear_nonpos`, `pade44Numer`, `pade44Numer_pos_of_nonneg`, `existsUnique_gaussCollocation_three_linear_nonpos`, `gaussCollocation_three_stageOut_linear_nonpos`, `gaussCollocation_three_extended_errorEstimate_linear_nonpos`, `exists_gaussCollocation_three_extended_errorEstimate_witness`: stage uniqueness on dissipative linear scalar equations for all `(M + 1)`-stage Gauss–Legendre collocation schemes, diagonal Padé `(4, 4)` stability of 4-stage Gauss–Legendre, and exact `O(u^5)` embedded error formula.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Explicit Runge–Kutta Evaluation and Heun Second-Order Convergence

`PaperLib.NumericalAnalysis.TimeIntegration.ExplicitHeun` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExplicitHeun.lean) · 56 public theorems · 5 definitions · 955 lines

Lipschitz-free recursive stage evaluation for explicit Butcher tableaus over arbitrary real modules, unconditional stability and consistency of explicit rollouts, complete characterization of the classical two-stage explicit Heun (improved Euler / RK2) method, sharp third-order local truncation error via the trapezoidal Peano antiderivative, and second-order global convergence for `TauCeti.flowOfLipschitz`.

**Main declarations**

- `ButcherTableau.explicitStages`, `ButcherTableau.explicitStep`, `ButcherTableau.explicitRollout`, `ButcherTableau.isStageSolution_explicitStages`, `ButcherTableau.eq_explicitStages_of_isStageSolution`, `ButcherTableau.existsUnique_isStageSolution_of_isExplicit`, `ButcherTableau.norm_explicitStages_sub_le`, `ButcherTableau.hasLipschitzIncrement_explicitStep`, `ButcherTableau.stages_eq_explicitStages`, `ButcherTableau.rkStep_eq_explicitStep`: Lipschitz-free recursive computation, uniqueness, unconditional increment regularity, and contraction agreement for explicit Runge–Kutta stages and steps.
- `heunTableau`, `heunTableau_isNodeConsistent`, `heunTableau_isExplicit`, `heunTableau_isOrderOne`, `heunTableau_isOrderTwo`, `not_heunTableau_isOrderThree`, `det_heunTableau_stabilityPencil`, `heunTableau_stabilityFunction`, `not_heunTableau_isAStable`, `not_heunTableau_isAlgebraicallyStable`, `not_heunTableau_isSymplecticTableau`: classical 2-stage explicit Heun Butcher tableau, classical order properties, quadratic polynomial stability function, and non-$A$/algebraic stability.
- `heunStep`, `heunTableau_explicitStep_eq_heunStep`, `isStageSolution_heunTableau_iff`, `heunStep_eq_rkStep`, `heun_hasLipschitzIncrement`: closed-form explicit Heun map, tableau equivalence, and sharp Lipschitz increment constant `L + h₀ * L ^ 2 / 2`.
- `norm_heunStep_local_error_le`, `norm_heunStep_iterate_sub_flowOfLipschitz_le`, `exists_heunStep_iterate_sub_flowOfLipschitz_le`: sharp third-order local truncation error `(L * M₂ / 4 + M₃ / 12) * h ^ 3` and $O(h^2)$ global convergence along `TauCeti.flowOfLipschitz`.
- `exists_explicit_order_separation`, `heunStep_id_ne_forwardEulerStep_id`, `heun_hasLipschitzIncrement_id_and_not`, `heunStep_local_error_quadratic_witness`: order and stability separation witnesses across explicit and implicit schemes on `[Nontrivial E]`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Explicit-Implicit-Null Time Integration and Richardson Extrapolation

`PaperLib.NumericalAnalysis.TimeIntegration.ExplicitImplicitNull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExplicitImplicitNull.lean) · 35 public theorems · 6 definitions · 638 lines

Flags: 1 formalization caveat

Amplification factors, stability thresholds, and asymptotic error-order cancellation for the explicit-implicit-null (EIN) time-stepping method and its first-order Richardson extrapolation. Splitting a stiff evolution operator $L = (L - \lambda I) + \lambda I$ treats the stabilizing shift $\lambda I$ implicitly and the residual $(L - \lambda I)$ explicitly, achieving unconditional stability for $\lambda \ge e / 2$ in the one-step scheme and for $\lambda \ge \tfrac{2}{3} e$ in the second-order Richardson-extrapolated scheme (Douglas & Dupont 1971; Concus & Golub 1973; Duchemin & Eggers 2014).

**Main declarations**

- `NumericalAnalysis.richardsonError`, `NumericalAnalysis.richardsonError_def`, `NumericalAnalysis.richardsonError_apply`, `NumericalAnalysis.richardsonError_real`, `NumericalAnalysis.richardsonExtrap_one_error_order`: step-halving error estimator and simultaneous $O(\Delta t^3)$ extrapolation and $O(\Delta t^3)$ error-indicator bounds.
- `NumericalAnalysis.einAmp1`, `NumericalAnalysis.einAmp1_def`, `NumericalAnalysis.einAmp1_apply`, `NumericalAnalysis.einAmp1_eq`, `NumericalAnalysis.einAmp1_zero`, `NumericalAnalysis.einAmpHalf`, `NumericalAnalysis.einAmpHalf_def`, `NumericalAnalysis.einAmpHalf_apply`, `NumericalAnalysis.einAmpHalf_eq`, `NumericalAnalysis.einAmpRichardson`, `NumericalAnalysis.einAmpRichardson_def`, `NumericalAnalysis.einAmpRichardson_apply`, `NumericalAnalysis.einAmpRichardson_eq`, `NumericalAnalysis.einAmpRichardson_zero`: scalar EIN amplification factors for full step, two half steps, and first-order Richardson extrapolation.
- `NumericalAnalysis.abs_einAmp1_lt_one_iff_fixed_dt`, `NumericalAnalysis.abs_einAmp1_lt_one_of_ge`, `NumericalAnalysis.unconditional_abs_einAmp1_lt_one_iff`, `NumericalAnalysis.abs_einAmpRichardson_lt_one_of_ge`, `NumericalAnalysis.einAmpRichardson_large_dt_limit`, `NumericalAnalysis.unconditional_abs_einAmpRichardson_lt_one_iff`, `NumericalAnalysis.abs_einAmp1_zero_lt_one_iff`, `NumericalAnalysis.abs_einAmpRichardson_zero_lt_one_iff`: fixed-step and unconditional stability classifications and explicit limit ($\lambda = 0$) CFL thresholds.
- `NumericalAnalysis.einStabilityAmp1`, `NumericalAnalysis.einStabilityAmp1_def`, `NumericalAnalysis.einStabilityAmp1_apply`, `NumericalAnalysis.einStabilityAmpRichardson`, `NumericalAnalysis.einStabilityAmpRichardson_def`, `NumericalAnalysis.einStabilityAmpRichardson_apply`, `NumericalAnalysis.einStabilityAmp1_eq_einAmp1`, `NumericalAnalysis.einStabilityAmpRichardson_eq_einAmpRichardson`, `NumericalAnalysis.isA0Stable_einStabilityAmp1`, `NumericalAnalysis.isA0Stable_einStabilityAmpRichardson`, `NumericalAnalysis.hasExpOrder_einStabilityAmp1`, `NumericalAnalysis.hasExpOrder_einStabilityAmpRichardson`, `NumericalAnalysis.einAmpRichardson_truncation_identity`, `NumericalAnalysis.abs_einAmpRichardson_sub_taylor2_le`: rational stability functions in $(r, z)$ coordinates, $A_0$-stability, exponential approximation orders $1$ and $2$, and uniform cubic truncation bounds.

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*; [Duchemin & Eggers 2014](https://doi.org/10.1016/j.jcp.2014.01.013), *The Explicit–Implicit–Null method: Removing the numerical instability of PDEs*


### Exponential Collocation Methods, Radau IIA Substeps, and Fornberg $\varphi$-Weights

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialCollocation.lean) · 45 public theorems · 6 definitions · 944 lines

Reusable mathematical infrastructure for exponential collocation (exponential Runge–Kutta collocation) methods on finite-dimensional ODE systems $u'(t) = f(t, u(t))$ via anchor-shifted Duhamel reformulation, zero-augmented unit-interval Radau IIA substeps built on `Quadrature.gaussRadauRightUnitNodes`, block-zero hybrid reduction, and Fornberg origin-derivative $\varphi_k$ expansions. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Zero-Augmented Unit-Interval Radau IIA Grid and Substeps (`Quadrature`)**: zero-augmented grid $0 = c_0 < c_1 < \dots < c_{M+1} = 1$ built on `Quadrature.gaussRadauRightUnitNodes`, positive substeps $\Delta c_j = c_{j+1} - c_j$, telescoping identities, and concrete `1`- and `2`-node evaluations.
2. **Anchor-Shifted ODE and Duhamel Equivalence (`NumericalAnalysis`)**: identity-extracted remainder $g_{t, \Lambda}(s, y) = f(s, y) + \Lambda (u(t) - y)$, two-way classical-solution / anchor-Duhamel equivalence `forall_hasDerivAt_iff_anchorDuhamel`, unit-interval rescaling, and exact subinterval splitting of the Duhamel integral.
3. **Exponential Collocation Matrix and Hybrid Block Reduction**: operator-valued collocation coefficients $A_{ij}^{\mathrm{exp}}(Z) = \int_0^{c_i} \ell_j(\sigma) \exp((c_i - \sigma) Z) \, d\sigma$, nodal reconstruction integral identity, zero-stiffness reduction to classical Runge–Kutta collocation matrices, and block-diagonal zero-block preservation for partitioned systems.
4. **Fornberg Origin Weights and $\varphi_k$ Matrix Expansion**: origin-derivative weights $w_{k,j} = \ell_j^{(k)}(0)$, exact polynomial derivative reconstruction, finite Taylor expansion of cardinal Lagrange polynomials, the exact identity $A_{ij}^{\mathrm{exp}}(Z) = \sum_{k=0}^{M-1} c_i^{k+1} w_{k,j} \varphi_{k+1}(c_i Z)$, concrete $M = 1, 2$ Radau IIA formulas, and stiffness separation witness.

**Main definitions**

- `Quadrature.radauIIANodeZero`: zero-augmented Radau IIA node family `Fin (M + 2) → ℝ`.
- `Quadrature.radauIIASubstep`: consecutive substep differences `c_{j+1} - c_j` on the zero-augmented Radau IIA grid.
- `NumericalAnalysis.anchorRemainder`: identity-extracted anchor-shifted remainder `f t y + Λ *ᵥ (y₀ - y)`.
- `NumericalAnalysis.erkMatrixCoeff`: entrywise exponential collocation matrix coefficient $A_{ij}^{\mathrm{exp}}(Z)$.
- `NumericalAnalysis.fornbergOriginWeight`: Fornberg origin-derivative weight $\ell_j^{(k)}(0)$.

**Main results**

- `Quadrature.gaussRadauRightUnitNodes_pos`, `Quadrature.gaussRadauRightUnitNodes_le_one`, `Quadrature.gaussRadauRightUnitNodes_zero_zero`, `Quadrature.gaussRadauRightUnitNodes_one`, `Quadrature.strictMono_radauIIANodeZero`, `Quadrature.injective_radauIIANodeZero`, `Quadrature.radauIIANodeZero_mem_Icc`, `Quadrature.radauIIANodeZero_last`, `Quadrature.radauIIASubstep_pos`, `Quadrature.sum_radauIIASubstep_lt_eq_nodeZero`, `Quadrature.sum_radauIIASubstep_eq_node`, `Quadrature.sum_radauIIASubstep_eq_one`: Radau IIA unit-node bounds, strict monotonicity, substep positivity, and telescoping partitions of `[0, 1]`.
- `NumericalAnalysis.forall_hasDerivAt_iff_anchorDuhamel`, `NumericalAnalysis.anchorDuhamel_unitInterval`, `NumericalAnalysis.intervalIntegral_exp_subinterval_split`: anchor-shifted Duhamel equivalence, unit-interval rescaling, and semigroup-propagated subinterval splitting.
- `NumericalAnalysis.erkMatrixCoeff_mulVec_eq_integral`, `NumericalAnalysis.sum_erkMatrixCoeff_mulVec_eq_integral`, `NumericalAnalysis.erkMatrixCoeff_zero_eq_collocation`, `NumericalAnalysis.erkMatrixCoeff_zero_eq_collocation_smul_one`, `NumericalAnalysis.phiSeries_fromBlocks_diagonal`, `NumericalAnalysis.exp_fromBlocks_diagonal`, `NumericalAnalysis.exp_fromBlocks_zero_left`, `NumericalAnalysis.phiSeries_fromBlocks_zero_left`, `NumericalAnalysis.erkMatrixCoeff_fromBlocks_diagonal`, `NumericalAnalysis.erkMatrixCoeff_fromBlocks_zero_left`, `NumericalAnalysis.erkMatrixCoeff_fromBlocks_zero_left_eq_collocation`: nodal reconstruction, zero-stiffness classical reduction, and hybrid block-diagonal decoupling.
- `NumericalAnalysis.sum_fornbergOriginWeight_mul_eval_eq`, `NumericalAnalysis.eval_lagrangeBasis_eq_sum_fornbergOriginWeight`, `NumericalAnalysis.erkMatrixCoeff_eq_sum_fornbergOriginWeight_phiSeries`, `NumericalAnalysis.sum_erkMatrixCoeff_mulVec_eq_sum_phiSeries`, `NumericalAnalysis.erkMatrixCoeff_radauIIA_one`, `NumericalAnalysis.fornbergOriginWeight_radauIIA_two`, `NumericalAnalysis.exists_erkMatrixCoeff_ne_collocation`: Fornberg origin-derivative reconstruction, Maclaurin Lagrange expansion, exact $\varphi_k$ representation of `erkMatrixCoeff`, low-stage Radau IIA evaluations, and stiffness separation.

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*; [Hochbruck & Ostermann 2004](https://doi.org/10.1016/j.apnum.2004.08.005), *Exponential Runge–Kutta methods for parabolic problems*; [Fornberg 1988](https://doi.org/10.1090/s0025-5718-1988-0935077-0), *Generation of Finite Difference Formulas on Arbitrarily Spaced Grids*


### Variable-Step Exponential Adams–Moulton Quadrature and Rescaled $\varphi$-Moments

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.AdamsMoulton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/AdamsMoulton.lean) · 75 public theorems · 8 definitions · 1,056 lines

Domain-agnostic theory of rescaled exponential moments $M_m(\tau, L) = m!\,\tau\,\varphi_{m+1}(\tau L)$ built on `NumericalAnalysis.phiSeries`, nodal Lagrange Exponential Time Differencing Adams–Moulton (ETD-AM) quadrature weights, closed-form variable-step stencils and sign structure for orders $1, 2, 3$ ($r = 0, 1, 2$), nonnegativity clamping contraction, and explicit $(r + 1)$-th order local quadrature error bounds via Taylor's theorem.

**Main definitions**

- `NumericalAnalysis.etdMoment`: rescaled exponential moment $M_m(\tau, L) = m!\,\tau\,\varphi_{m+1}(\tau L)$ resolving removable singularities at $\tau = 0$ and $L = 0$.
- `NumericalAnalysis.etdLagrangeWeight`: exponentially weighted Lagrange quadrature weight $W_j(t_0, t_1, L; \mathbf{s}) = \int_{t_0}^{t_1} e^{(t_1 - t) L}\,\ell_j(t)\,dt$.
- `NumericalAnalysis.lagrangeQuadWeight`: classical unweighted Lagrange quadrature weight $w_j(t_0, t_1; \mathbf{s}) = \int_{t_0}^{t_1} \ell_j(t)\,dt$.
- `NumericalAnalysis.etdAMNodes0`, `NumericalAnalysis.etdAMNodes1`, `NumericalAnalysis.etdAMNodes2`: canonical implicit variable-step Adams–Moulton stencils of orders $1, 2, 3$ ($r = 0, 1, 2$).
- `NumericalAnalysis.etdLagrangeLebesgueBound`: explicit algebraic nodal Lebesgue bound $\Lambda_r^{\mathrm{nod}}([a, b]; \mathbf{s}) = \sum_{j=0}^r \prod_{k \ne j} (b - a)/|s_j - s_k|$.

**Main results**

- `NumericalAnalysis.phiSeries_succ_pos`, `NumericalAnalysis.mul_etdMoment_succ_add`, `NumericalAnalysis.etdMoment_zero_of_ne_zero`, `NumericalAnalysis.etdMoment_succ_of_ne_zero`, `NumericalAnalysis.integral_exp_mul_pow_eq_etdMoment`, `NumericalAnalysis.etdMoment_eq_integral_shift`, `NumericalAnalysis.etdMoment_pos`, `NumericalAnalysis.etdMoment_succ_lt`, `NumericalAnalysis.etdMoment_zero_le_mul_exp`: recurrences, Duhamel integral identities, strict positivity, and strict decay of `etdMoment`.
- `NumericalAnalysis.sum_etdLagrangeWeight_mul_eval_eq_integral`, `NumericalAnalysis.sum_lagrangeQuadWeight_mul_eval_eq_integral`, `NumericalAnalysis.sum_etdLagrangeWeight`, `NumericalAnalysis.sum_lagrangeQuadWeight`: degree-$\le r$ polynomial exactness and partition-of-unity sums for pairwise distinct nodes.
- `NumericalAnalysis.etdLagrangeWeight_etdAMNodes0_zero`, `NumericalAnalysis.etdLagrangeWeight_etdAMNodes1_zero`, `NumericalAnalysis.etdLagrangeWeight_etdAMNodes1_one`, `NumericalAnalysis.etdLagrangeWeight_etdAMNodes2_zero`, `NumericalAnalysis.etdLagrangeWeight_etdAMNodes2_one`, `NumericalAnalysis.etdLagrangeWeight_etdAMNodes2_two`, together with `lagrangeQuadWeight_*` and sign laws `*_pos` / `*_neg`: closed-form variable-step weights for $r = 0, 1, 2$ and universal sign structure.
- `NumericalAnalysis.abs_max_zero_sub_le_abs_sub`, `NumericalAnalysis.one_le_etdLagrangeLebesgueBound`, `NumericalAnalysis.sum_abs_etdLagrangeWeight_le`, `NumericalAnalysis.abs_integral_sub_sum_etdLagrangeWeight_le`, `NumericalAnalysis.abs_integral_sub_sum_lagrangeQuadWeight_le`, `NumericalAnalysis.abs_max_zero_sum_etdLagrangeWeight_sub_integral_le`, and separation witnesses `NumericalAnalysis.exists_*`: clamping contraction and $(r + 1)$-th order local error bounds.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*; [Hochbruck & Ostermann 2011](https://doi.org/10.1007/s10543-011-0332-6), *Exponential multistep methods of Adams-type*; [Cox & Matthews 2002](https://doi.org/10.1006/jcph.2002.6995), *Exponential Time Differencing for Stiff Systems*


### Exponential-$\varphi_1$ Affine Energy Balance, Dissipative Matrices, and EAVF Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.AffineBalance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/AffineBalance.lean) · 46 public theorems · 6 definitions · 741 lines

Foundational theory for structure-preserving exponential-gradient integrators on finite-dimensional spaces:

1. **Exponential-$\varphi_1$ reflection and constant-forcing Duhamel identities**: unconditional Banach-algebraic identities $\exp(a) \varphi_1(-a) = \varphi_1(a) = \varphi_1(-a) \exp(a)$ and the constant-forcing Duhamel step formula.
2. **Dissipative structure matrices and singular-free exponential-$\varphi_1$ energy balance**: non-symmetric dissipative matrices `Matrix.IsQuadNonpos` ($x^{\mathsf{T}} J x \le 0$), exact singular-free quadratic-linear energy balance along `NumericalAnalysis.expPhiAffineFlow`, matrix exponential congruence bounds, and quadratic-linear conservation and dissipation laws.
3. **Two-point discrete gradients, AVF, and EAVF**: `NumericalAnalysis.IsTwoPointDiscreteGradient`, `NumericalAnalysis.IsSymmetricTwoPointDiscreteGradient`, Quispel–McLaren AVF (`NumericalAnalysis.avfDiscreteGradient`), bridges to `NumericalAnalysis.IsDiscreteGradient` and `NumericalAnalysis.avgDiscreteGradient`, and EAVF (`NumericalAnalysis.IsEAVFStep`) with exact energy balance and unconditional time-reversal.

**Main declarations**

- **Section 1**: `NumericalAnalysis.exp_mul_phiSeries_one_neg`, `NumericalAnalysis.phiSeries_one_neg_mul_exp`, `NumericalAnalysis.matrix_exp_mul_phiSeries_one_neg`, `NumericalAnalysis.matrix_phiSeries_one_neg_mul_exp`, `NumericalAnalysis.duhamel_const_eq_phiSeries_one`.
- **Section 2**: `Matrix.IsQuadNonpos`, `Matrix.isQuadNonpos_def`, `Matrix.isQuadNonpos_iff`, `Matrix.dotProduct_mulVec_self_eq_zero_of_skewSymm`, `Matrix.IsQuadNonpos.of_skewSymm`, `Matrix.PosSemidef.isQuadNonpos_of_neg`, `Matrix.IsSymm.isQuadNonpos_iff_posSemidef_neg`, `Matrix.isQuadNonpos_iff_posSemidef_neg_transpose_add`, `Matrix.exists_isQuadNonpos_not_isSymm_fin_two`, `NumericalAnalysis.expPhiAffineFlow`, `NumericalAnalysis.expPhiAffineFlow_def`, `NumericalAnalysis.expPhiAffineFlow_zero`, `NumericalAnalysis.expPhiAffineFlow_add`, `NumericalAnalysis.continuous_expPhiAffineFlow`, `NumericalAnalysis.hasDerivAt_expPhiAffineFlow`, `NumericalAnalysis.quadLinearEnergy_expPhiAffineFlow_sub`, `NumericalAnalysis.isSymm_exp_transpose_mul_symm_mul_exp_sub`, `NumericalAnalysis.exp_transpose_mul_symm_mul_exp_sub_eq_zero_of_skew`, `NumericalAnalysis.posSemidef_neg_exp_transpose_mul_symm_mul_exp_sub_of_isQuadNonpos`, `NumericalAnalysis.quadLinearEnergy_expPhiAffineFlow_eq_of_skew`, `NumericalAnalysis.quadLinearEnergy_expPhiAffineFlow_le_of_isQuadNonpos`.
- **Section 3**: `NumericalAnalysis.IsTwoPointDiscreteGradient`, `NumericalAnalysis.isTwoPointDiscreteGradient_def`, `NumericalAnalysis.isTwoPointDiscreteGradient_iff`, `NumericalAnalysis.IsTwoPointDiscreteGradient.secant`, `NumericalAnalysis.IsTwoPointDiscreteGradient.consistent`, `NumericalAnalysis.IsDiscreteGradient.isTwoPointDiscreteGradient`, `NumericalAnalysis.IsSymmetricTwoPointDiscreteGradient`, `NumericalAnalysis.isSymmetricTwoPointDiscreteGradient_def`, `NumericalAnalysis.isSymmetricTwoPointDiscreteGradient_iff`, `NumericalAnalysis.IsSymmetricTwoPointDiscreteGradient.toTwoPointDiscreteGradient`, `NumericalAnalysis.IsSymmetricTwoPointDiscreteGradient.swap`, `NumericalAnalysis.avfDiscreteGradient`, `NumericalAnalysis.avfDiscreteGradient_def`, `NumericalAnalysis.avfDiscreteGradient_self`, `NumericalAnalysis.avfDiscreteGradient_swap`, `NumericalAnalysis.avfDiscreteGradient_grad_eq_avgDiscreteGradient`, `NumericalAnalysis.isSymmetricTwoPointDiscreteGradient_avf`, `NumericalAnalysis.IsEAVFStep`, `NumericalAnalysis.isEAVFStep_def`, `NumericalAnalysis.isEAVFStep_iff`, `NumericalAnalysis.isEAVFStep_zero_iff`, `NumericalAnalysis.IsEAVFStep.energy_eq_of_skew`, `NumericalAnalysis.IsEAVFStep.energy_le_of_isQuadNonpos`, `NumericalAnalysis.isEAVFStep_neg_iff_of_swap`, `NumericalAnalysis.isEAVFStep_neg_iff_of_isSymmetricTwoPointDiscreteGradient`, `NumericalAnalysis.exists_isEAVFStep_conservation_fin_two`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Gonzalez 1996](https://doi.org/10.1007/bf02440162), *Time integration and discrete Hamiltonian systems*; [Quispel & McLaren 2008](https://doi.org/10.1088/1751-8113/41/4/045206), *A new class of energy-preserving numerical integration methods*; [Celledoni, Grimm, McLachlan et al. 2012](https://doi.org/10.1016/j.jcp.2012.06.022), *Preserving energy resp. dissipation in numerical PDEs using the Average Vector Field method*; [Li & Wu 2016](https://doi.org/10.1137/15m1023257), *Exponential Integrators Preserving First Integrals or Lyapunov Functions for Conservative or Dissipative Systems*


### Augmented Block Matrix Exponentials, ETD-$s$ Multistep Schemes, and Cox–Matthews ETDRK4

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.AugmentedMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/AugmentedMatrix.lean) · 89 public theorems · 15 definitions · 1,322 lines

Practical exponential time integration for finite-dimensional semilinear ODEs $u'(t) = L u(t) + N(t, u(t))$ built on the entire $\varphi$-series API (`PhiSeries`), backward finite differences (`FiniteDifference`), and explicit fourth-order Runge–Kutta (`RungeKuttaFour`), keeping `Matrix.Norms.Operator` strictly inside private proof scopes:

1. **Sidje / Al-Mohy–Higham Augmented Block Matrix Exponential**: algebraic block-power laws over arbitrary semirings, simultaneous $\varphi_c(A)$ extraction ($0 \le c \le p$) over complete normed $\mathbb{Q}$-algebras, scaled-time $\Delta t^c \varphi_c(\Delta t L)$ extraction, block vector action identities, and exact Duhamel polynomial-forcing bridge.
2. **ETD-$s$ (Exponential Adams–Bashforth) Multistep Integrators**: rising-factorial operator weights `etdABWeight` with Bochner integral representation, general $s$-step update `etdMultistepUpdate` specializing to `etd1Update` and `etd2Update`, and exactness on arbitrary polynomial-in-time forcing of degree $< s$.
3. **Cox–Matthews ETDRK4 Scheme**: invertibility-free weights `etdrk4Alpha`, `etdrk4Beta`, `etdrk4Gamma`, stiff order-$1$/$2$/$3$ identities for arbitrary matrices, exact $L = 0$ reduction to `rk4Step`, and exactness on constant and quadratic-in-time non-autonomous forcing.

**Main declarations**

- `NumericalAnalysis.extractBlock`, `NumericalAnalysis.extractBlockVec`, `NumericalAnalysis.stackBlockVec`, `NumericalAnalysis.augmentedBlockMatrix`: block extraction, block-vector stacking, and the augmented block matrix.
- `NumericalAnalysis.extractBlock_augmentedBlockMatrix_pow_zero_zero`, `NumericalAnalysis.extractBlock_augmentedBlockMatrix_pow_zero_col`, `NumericalAnalysis.extractBlock_augmentedBlockMatrix_pow_zero_col_of_lt`, `NumericalAnalysis.extractBlock_augmentedBlockMatrix_pow_zero_col_of_le`, `NumericalAnalysis.extractBlock_augmentedBlockMatrix_pow_pos`: algebraic block-power laws.
- `NumericalAnalysis.extractBlock_exp_augmentedBlockMatrix_zero_zero`, `NumericalAnalysis.extractBlock_exp_augmentedBlockMatrix_zero_col`, `NumericalAnalysis.extractBlock_exp_augmentedBlockMatrix_pos`, `NumericalAnalysis.extractBlockVec_exp_augmentedBlockMatrix_zero`, `NumericalAnalysis.extractBlock_exp_augmentedBlockMatrix_three`, `NumericalAnalysis.extractBlock_exp_smul_augmentedBlockMatrix_zero_col`, `NumericalAnalysis.extractBlock_exp_smul_augmentedBlockMatrix_pos`, `NumericalAnalysis.extractBlockVec_exp_smul_augmentedBlockMatrix_zero`, `NumericalAnalysis.extractBlockVec_exp_smul_augmentedBlockMatrix_eq_duhamel`: Sidje / Al-Mohy–Higham augmented exponential theorems and polynomial-forcing Duhamel bridge.
- `NumericalAnalysis.etdABWeight`, `NumericalAnalysis.etdABWeight_mulVec_eq_integral`, `NumericalAnalysis.etdMultistepUpdate`, `NumericalAnalysis.etd1Update`, `NumericalAnalysis.etd2Update`, `NumericalAnalysis.etdMultistepUpdate_zero_step`, `NumericalAnalysis.etdMultistepUpdate_const_forcing`, `NumericalAnalysis.etdMultistepUpdate_poly_forcing`, `NumericalAnalysis.etd2Update_affine_forcing`, `NumericalAnalysis.etdMultistepUpdate_three_quadratic_forcing`: ETD-$s$ hierarchy and exactness.
- `NumericalAnalysis.etdrk4Alpha`, `NumericalAnalysis.etdrk4Beta`, `NumericalAnalysis.etdrk4Gamma`, `NumericalAnalysis.etdrk4Alpha_add_two_beta_add_gamma`, `NumericalAnalysis.etdrk4Beta_add_gamma`, `NumericalAnalysis.etdrk4_stiff_order_three`, `NumericalAnalysis.etdrk4StageA`, `NumericalAnalysis.etdrk4StageB`, `NumericalAnalysis.etdrk4StageC`, `NumericalAnalysis.etdrk4Update`, `NumericalAnalysis.etdrk4Update_zero_step`, `NumericalAnalysis.etdrk4Update_zero_linear`, `NumericalAnalysis.etdrk4Update_const_forcing`, `NumericalAnalysis.etdrk4Update_quadratic_forcing`: Cox–Matthews ETDRK4 and exactness theorems.
- `NumericalAnalysis.exists_augmentedBlockMatrix_exp_ne_zero`, `NumericalAnalysis.etdABWeight_two_zero_ne_phiSeries_three_zero`, `NumericalAnalysis.exists_etdrk4Update_ne_rk4Step`: nontriviality and separation witnesses.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Sidje 1998](https://doi.org/10.1145/285861.285868), *Expokit*; [Al-Mohy & Higham 2011](https://doi.org/10.1137/100788860), *Computing the Action of the Matrix Exponential, with an Application to Exponential Integrators*; [Cox & Matthews 2002](https://doi.org/10.1006/jcph.2002.6995), *Exponential Time Differencing for Stiff Systems*; [Kassam & Trefethen 2005](https://doi.org/10.1137/s1064827502410633), *Fourth-Order Time-Stepping for Stiff PDEs*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Mild-Solution Duhamel Theory, Uniform Stiff $\varphi$-Bounds, and Generator Recurrence

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/Basic.lean) · 12 public theorems · 0 definitions · 317 lines

Stepwise Duhamel variation of constants and nontrivial separation witnesses for `IsMildSolution`, together with uniform stiff operator-norm bounds for $S(m h) \circ \varphi_k(h A)$ and the exact unbounded generator recurrence $h A \varphi_{k+1}(h A) v = \varphi_k(h A) v - \frac{1}{k!} v$ on real Banach spaces over `TauCeti.Semigroups.StronglyContinuousSemigroup`.

**Main declarations**

- `TauCeti.Semigroups.StronglyContinuousSemigroup.isMildSolution_of_continuousOn`, `TauCeti.Semigroups.StronglyContinuousSemigroup.IsMildSolution.apply_add_eq`: continuous-forcing constructor and stepwise Duhamel variation-of-constants identity for mild solutions.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.id_isMildSolution_const`, `TauCeti.Semigroups.StronglyContinuousSemigroup.exists_isMildSolution`, `TauCeti.Semigroups.StronglyContinuousSemigroup.exists_not_isMildSolution`, `TauCeti.Semigroups.StronglyContinuousSemigroup.id_phiOperator`, `TauCeti.Semigroups.StronglyContinuousSemigroup.exists_phiOperator_ne_zero`: nontrivial positive and negative separation witnesses for `IsMildSolution` and nontrivial evaluation witnesses for `phiOperator`.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.norm_realOperator_comp_phiOperator_le`, `TauCeti.Semigroups.StronglyContinuousSemigroup.norm_phiOperator_le`: uniform stiff operator-norm bounds for $S(m h) \circ \varphi_k(h A)$ and $\varphi_k(h A)$.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.phiOperator_succ_smul_generator`, `TauCeti.Semigroups.StronglyContinuousSemigroup.phiOperator_succ_mem_domain`, `TauCeti.Semigroups.StronglyContinuousSemigroup.smul_generator_phiOperator_succ`: exact unbounded generator recurrence on $D(A)$ and extension to all of $X$ via closedness of $A$.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Hochbruck & Ostermann 2005](https://doi.org/10.1137/040611434), *Explicit Exponential Runge-Kutta Methods for Semilinear Parabolic Problems*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Complex Matrix Exponential Integrals, Exact Inverse Identities, and Neumann Series

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.ComplexMatrixInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/ComplexMatrixInverse.lean) · 18 public theorems · 1 definitions · 546 lines

This module establishes exact integral representations, resolvent-free inverse identities, and convergent Neumann-series expansions for complex square matrices $A \in M_\iota(\mathbb{C})$ in terms of the entire $\varphi$-function power series `NumericalAnalysis.phiSeries`:

1. **Single-integral $\varphi_1$ and exact matrix inverse identities**: norm-instance-free matrix-vector Bochner integral $\int_0^t \exp(\mathrm{i} \tau A) v\,d\tau = (t \varphi_1(\mathrm{i} t A)) v$, matrix-valued Bochner integral $\int_0^t \exp(\mathrm{i} \tau A)\,d\tau = t \varphi_1(\mathrm{i} t A)$, singularity-free algebraic relations $A (t \varphi_1(\mathrm{i} t A)) = \mathrm{i} (I - \exp(\mathrm{i} t A))$ and $((-\mathrm{i} t) \varphi_1(\mathrm{i} t A)) A = I - \exp(\mathrm{i} t A)$, and exact inverse identities $A^{-1} = -\mathrm{i} t (I - \exp(\mathrm{i} t A))^{-1} \varphi_1(\mathrm{i} t A) = -\mathrm{i} (I - \exp(\mathrm{i} t A))^{-1} \int_0^t \exp(\mathrm{i} \tau A)\,d\tau$.
2. **Neumann-series inverse expansion for diagonalizable matrices with positive-imaginary spectrum**: invertibility of $A$ and $I - \exp(\mathrm{i} t A)$ when $t > 0$ and every eigenvalue $d_i$ of $A$ satisfies $\mathrm{Im}(d_i) > 0$, entrywise convergence of $\sum_{n=0}^\infty \varphi_0(\mathrm{i} t A)^n = \sum_{n=0}^\infty \exp(\mathrm{i} n t A)$ to $(I - \exp(\mathrm{i} t A))^{-1}$, and the resulting series representation of $A^{-1}$.
3. **Double-integral $\varphi_2$ representations and inverse identity**: $\frac{1}{h} \int_0^h \int_0^s \exp(\mathrm{i} \tau A)\,d\tau\,ds = h \varphi_2(\mathrm{i} h A)$, the algebraic relation $A (h \varphi_2(\mathrm{i} h A)) = \mathrm{i} (I - \varphi_1(\mathrm{i} h A))$, and $A^{-1} = -\mathrm{i} h (I - \varphi_1(\mathrm{i} h A))^{-1} \varphi_2(\mathrm{i} h A)$.

**Main declarations**

- `NumericalAnalysis.intervalIntegral_exp_I_mul_mulVec_eq_smul_phiSeries_one`, `NumericalAnalysis.mul_phiSeries_one_eq_I_smul_one_sub_exp`, `NumericalAnalysis.neg_I_smul_phiSeries_one_mul_eq_one_sub_exp`, `NumericalAnalysis.intervalIntegral_exp_I_mul_eq_smul_phiSeries_one`, `NumericalAnalysis.intervalIntegral_exp_I_mul_eq_I_smul_inv_mul_one_sub_exp`, `NumericalAnalysis.inv_eq_neg_I_smul_inv_one_sub_exp_mul_phiSeries_one`, `NumericalAnalysis.inv_eq_neg_I_smul_inv_one_sub_exp_mul_intervalIntegral`: single-integral $\varphi_1$ identities and exact matrix inverse representations.
- `NumericalAnalysis.isUnit_of_eq_mul_diagonal_mul_inv_of_im_pos`, `NumericalAnalysis.isUnit_one_sub_exp_I_mul_of_diagonalizable_im_pos`, `NumericalAnalysis.hasSum_phiSeries_zero_pow_inv_one_sub_exp`, `NumericalAnalysis.hasSum_exp_I_nsmul_inv_one_sub_exp`, `NumericalAnalysis.tsum_exp_I_nsmul_eq_inv_one_sub_exp`, `NumericalAnalysis.inv_eq_neg_I_smul_tsum_phiSeries_zero_pow_mul_phiSeries_one`: Neumann-series expansion of $(I - \exp(\mathrm{i} t A))^{-1}$ and $A^{-1}$ for diagonalizable matrices with positive eigenvalue imaginary parts.
- `NumericalAnalysis.double_intervalIntegral_exp_I_mul_mulVec_eq_smul_phiSeries_two`, `NumericalAnalysis.double_intervalIntegral_exp_I_mul_eq_smul_phiSeries_two`, `NumericalAnalysis.mul_phiSeries_two_eq_I_smul_one_sub_phiSeries_one`, `NumericalAnalysis.double_intervalIntegral_exp_I_mul_eq_I_smul_inv_mul_one_sub_phiSeries_one`, `NumericalAnalysis.inv_eq_neg_I_smul_inv_one_sub_phiSeries_one_mul_phiSeries_two`: double-integral $\varphi_2$ representations and exact $\varphi_2$ matrix inverse identity.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; Rudin 1991, *Functional Analysis*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Stiff Global Convergence of Exponential Euler and Two-Stage ExpRK Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/Convergence.lean) · 6 public theorems · 1 definitions · 732 lines

Unconditional stiff global error bounds on real Banach spaces over `TauCeti.Semigroups.StronglyContinuousSemigroup`: stiff order-$1$ convergence for Exponential Euler and the Hochbruck–Ostermann stiff order-$2$ convergence theorem for the canonical two-stage explicit Exponential Runge–Kutta scheme, with explicit generator-independent error constants.

**Main declarations**

- `TauCeti.Semigroups.hochbruckOstermannConst`, `TauCeti.Semigroups.hochbruckOstermannConst_pos`, `TauCeti.Semigroups.hochbruckOstermannConst_max_zero`: explicit positive generator-independent error constant for the Hochbruck–Ostermann stiff order-$2$ theorem.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.norm_expEulerIter_sub_le`: unconditional stiff order-$1$ global convergence bound for Exponential Euler iterates.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.norm_expRK2Iter_sub_le`, `TauCeti.Semigroups.exists_hochbruckOstermann_exprk2_bound`: Hochbruck–Ostermann stiff order-$2$ global convergence theorem and its uniform existential formulation.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Hochbruck & Ostermann 2005](https://doi.org/10.1137/040611434), *Explicit Exponential Runge-Kutta Methods for Semilinear Parabolic Problems*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Entire $\varphi$-Operators, Mild Solutions, and Explicit Exponential Runge–Kutta Schemes

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/Defs.lean) · 27 public theorems · 10 definitions · 325 lines

Core definitions and algebraic/evaluative APIs for Duhamel mild solutions, bounded Bochner $\varphi_k(h A)$ operators of a $C_0$-semigroup, Exponential Euler, and two-stage explicit Exponential Runge–Kutta schemes with canonical Hochbruck–Ostermann stiff order-2 operator weights over `TauCeti.Semigroups.StronglyContinuousSemigroup`.

**Main declarations**

- `TauCeti.Semigroups.StronglyContinuousSemigroup.IsMildSolution`: Duhamel mild solutions of $u'(t) = A u(t) + g(t, u(t))$ on $[0, T]$.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.intervalIntegrable_phiIntegrand`, `TauCeti.Semigroups.StronglyContinuousSemigroup.phiOperator`: bounded Bochner $\varphi_k(h A)$ operators and their $[0, 1]$ integrand integrability, recursion, and zero-step evaluations.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.expEulerStep`, `TauCeti.Semigroups.StronglyContinuousSemigroup.expEulerIter`: Exponential Euler step map and discrete trajectory.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.expRK2Stage`, `TauCeti.Semigroups.StronglyContinuousSemigroup.expRK2Step`, `TauCeti.Semigroups.StronglyContinuousSemigroup.expRK2Iter`: two-stage explicit Exponential Runge–Kutta internal stage, step map, and discrete trajectory.
- `TauCeti.Semigroups.StronglyContinuousSemigroup.hochbruckOstermannA21`, `TauCeti.Semigroups.StronglyContinuousSemigroup.hochbruckOstermannB1`, `TauCeti.Semigroups.StronglyContinuousSemigroup.hochbruckOstermannB2`, `TauCeti.Semigroups.StronglyContinuousSemigroup.hochbruckOstermannB1_add_B2`, `TauCeti.Semigroups.StronglyContinuousSemigroup.smul_hochbruckOstermannB2`: canonical Hochbruck–Ostermann stiff order-2 operator coefficients and weight identities.

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Hochbruck & Ostermann 2005](https://doi.org/10.1137/040611434), *Explicit Exponential Runge-Kutta Methods for Semilinear Parabolic Problems*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Variable-Step $\varphi_1$ Exponential Integrators for Forced Linear Systems

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.ForcedLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/ForcedLinear.lean) · 64 public theorems · 10 definitions · 1,429 lines

Banach-space and norm-instance-free matrix theory for forced linear evolution equations $z'(t) = A z(t) + b(t)$ integrated by variable-step left-endpoint and midpoint $\varphi_1$ exponential integrators built on `NumericalAnalysis.phiSeries`.

**Main declarations**

- `NumericalAnalysis.forcedLinearDuhamel` (with `_def`, `_zero`, `_zero_forcing`, `_add`, `_smul`, `forcedLinearDuhamel_step_eq`, `hasDerivAt_forcedLinearDuhamel`): Banach-space Duhamel flow.
- `NumericalAnalysis.phi1LeftStep`, `NumericalAnalysis.phi1MidpointStep`, `NumericalAnalysis.phi1LeftTrajectory`, `NumericalAnalysis.phi1MidpointTrajectory` (with `_def`, `_zero`, `_succ`, `_zero_step`, and `_zero_forcing` for steps and trajectories): variable-step left-endpoint and midpoint $\varphi_1$ integrators on real Banach spaces.
- `NumericalAnalysis.duhamelMonomialIntegral_clm_eq`, `NumericalAnalysis.phi1LeftStep_eq_exact_of_constOn_Ico`, `NumericalAnalysis.phi1MidpointStep_eq_exact_of_constOn_Ioo`, `NumericalAnalysis.phi1LeftTrajectory_eq_forcedLinearDuhamel_of_piecewiseConst`, `NumericalAnalysis.phi1MidpointTrajectory_eq_forcedLinearDuhamel_of_piecewiseConst`: monomial Duhamel response and homogeneous, constant-forcing, and piecewise-constant exactness.
- `NumericalAnalysis.phi1MidpointStep_affine_forcing_sub_exact`, `NumericalAnalysis.norm_phi1LeftStep_sub_exact_le`, `NumericalAnalysis.norm_phi1MidpointStep_sub_exact_le`, `NumericalAnalysis.norm_sub_firstOrderTaylor_le_of_contDiffOn`: exact affine midpoint defect, $O(h^2)$ / sharp $O(h^3)$ local truncation bounds, and symmetric $C^2$ Banach Taylor bound.
- `NumericalAnalysis.norm_phi1LeftTrajectory_sub_forcedLinearDuhamel_le`, `NumericalAnalysis.norm_phi1MidpointTrajectory_sub_forcedLinearDuhamel_le`, `NumericalAnalysis.norm_phi1MidpointTrajectory_sub_forcedLinearDuhamel_le_of_contDiffOn`, `NumericalAnalysis.norm_phi1LeftTrajectory_uniform_sub_forcedLinearDuhamel_le`, `NumericalAnalysis.norm_phi1MidpointTrajectory_uniform_sub_forcedLinearDuhamel_le`: global order-1 and order-2 convergence bounds on arbitrary non-uniform and uniform meshes.
- `NumericalAnalysis.matrixForcedLinearDuhamel`, `NumericalAnalysis.matrixPhi1LeftStep`, `NumericalAnalysis.matrixPhi1MidpointStep`, `NumericalAnalysis.matrixPhi1LeftTrajectory`, `NumericalAnalysis.matrixPhi1MidpointTrajectory`, `NumericalAnalysis.toLp_matrix*`, `NumericalAnalysis.matrixForcedLinearDuhamel_step_eq`, `NumericalAnalysis.matrixPhi1LeftTrajectory_zero_forcing`, `NumericalAnalysis.matrixPhi1MidpointTrajectory_zero_forcing`, `NumericalAnalysis.matrixPhi1LeftTrajectory_eq_duhamel_of_piecewiseConst`, `NumericalAnalysis.matrixPhi1MidpointTrajectory_eq_duhamel_of_piecewiseConst`, `NumericalAnalysis.norm_toLp_matrixPhi1LeftTrajectory_sub_le`, `NumericalAnalysis.norm_toLp_matrixPhi1MidpointTrajectory_sub_le`, `NumericalAnalysis.norm_toLp_matrixPhi1MidpointTrajectory_sub_le_of_contDiffOn`, `NumericalAnalysis.isSemilinearMatrixODESolution_matrixForcedLinearDuhamel`: matrix specializations, Euclidean bridges, global convergence, and classical ODE bridge.
- `NumericalAnalysis.phi1LeftStep_linear_forcing_zero_op_defect`, `NumericalAnalysis.phi1MidpointStep_linear_forcing_zero_op_exact`, `NumericalAnalysis.phi1MidpointStep_linear_forcing_id_op_defect_ge`, `NumericalAnalysis.exists_matrixPhi1_midpoint_vs_left_separation`: sharpness and separation witnesses on $\mathbb{R}$ and $\mathbb{R}^2$.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*; [Cox & Matthews 2002](https://doi.org/10.1006/jcph.2002.6995), *Exponential Time Differencing for Stiff Systems*; [Hochbruck & Ostermann 2005](https://doi.org/10.1137/040611434), *Explicit Exponential Runge-Kutta Methods for Semilinear Parabolic Problems*


### Arbitrary-Stage Collocation Linear Exponential Runge–Kutta Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.LagrangeWeights` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/LagrangeWeights.lean) · 47 public theorems · 5 definitions · 965 lines

Banach-space theory of arbitrary-stage collocation linear exponential Runge–Kutta integrators for forced linear evolution equations $u'(t) = A u(t) + g(t)$ on $[t_0, t_0 + T]$, combining shifted Duhamel flows, exponential Lagrange operator weights, stiff $\varphi$-series order conditions, Cauchy–Rolle interpolation remainders, and affine Parareal defect cancellation.

**Main declarations**

- `NumericalAnalysis.forcedLinearFlow` (with `_def`, `forcedLinearFlow_eq_exp_add_integral`, `forcedLinearFlow_self`, `forcedLinearFlow_step_eq`, `hasDerivAt_forcedLinearFlow`, `hasDerivWithinAt_forcedLinearFlow_Icc`, `hasDerivAt_forcedLinearFlow_of_mem_Ioo`): shifted Banach-space Duhamel variation-of-constants flow at $(t_0, z_0)$.
- `NumericalAnalysis.expLagrangeWeight`, `NumericalAnalysis.expLagrangeDefect` (with `_def`, `expLagrangeWeight_apply`, `expLagrangeWeight_zero_step`, `norm_expLagrangeWeight_le`, `sum_norm_expLagrangeWeight_le`, `sum_expLagrangeWeight_eq_phiSeries`, `expLagrangeDefect_eq_zero`): operator weights and stiff order conditions ($1 \le j \le s$).
- `NumericalAnalysis.expLagrangeStep`, `NumericalAnalysis.expLagrangeTrajectory` (with `_def`, `expLagrangeStep_zero_step`, `expLagrangeTrajectory_zero`, `expLagrangeTrajectory_succ`, `expLagrangeTrajectory_uniform_eq_fineIterate`, `expLagrangeStep_poly_forcing_eq_exact`): $s$-stage collocation step, variable-step rollout, and polynomial-forcing exactness.
- `NumericalAnalysis.norm_expLagrangeStep_sub_exact_le_integral`, `NumericalAnalysis.norm_expLagrangeStep_sub_exact_le`, `NumericalAnalysis.norm_fineIterate_expLagrangeStep_sub_exact_le`, `NumericalAnalysis.norm_substepPropagator_expLagrangeStep_sub_exact_le`, `NumericalAnalysis.norm_forcedLinearFlow_sub_expLagrangeTrajectory_le`: $O(\Delta\tau^{s+1})$ local defect, $O(\Delta T \Delta t^s)$ substep error, and $O(\Delta\tau^s)$ global convergence.
- `NumericalAnalysis.expLagrangeStep_sub_expLagrangeStep`, `NumericalAnalysis.norm_expLagrangeStep_sub_sub_norm_le_zero`, `NumericalAnalysis.expLagrangeStep_sub_add_exact_sub_eq`, `NumericalAnalysis.norm_expLagrangeStep_sub_add_exact_sub_le_zero`, `NumericalAnalysis.norm_pararealIterate_expLagrangeStep_sub_forcedLinearFlow_le`: affine state homogeneity, coarse Lipschitz bounds, three-point defect cancellation, and Parareal convergence.
- `NumericalAnalysis.norm_exp_neg_smul_id_le_one`, `NumericalAnalysis.expLagrangeStep_twoStage_affine_real_eq_exact`, `NumericalAnalysis.expLagrangeStep_twoStage_sq_zero_op_error`, `NumericalAnalysis.expLagrangeStep_twoStage_sq_zero_op_error_pos`: dissipative contraction and concrete scalar witnesses on $\mathbb{R}$ for affine exactness and sharp quadratic defect.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Süli & Mayers 2003](https://doi.org/10.1017/cbo9780511801181), *An Introduction to Numerical Analysis*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*; [Hochbruck & Ostermann 2005](https://doi.org/10.1137/040611434), *Explicit Exponential Runge-Kutta Methods for Semilinear Parabolic Problems*; [Lions, Maday & Turinici 2001](https://doi.org/10.1016/s0764-4442(00)01793-6), *Résolution d'EDP par un schéma en temps « pararéel »*; [Gander & Vandewalle 2007](https://doi.org/10.1137/05064607x), *Analysis of the Parareal Time-Parallel Time-Integration Method*


### Entire $\varphi$-Function Power Series, Matrix API, and Exact Duhamel Equivalence

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.PhiSeries` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/PhiSeries.lean) · 41 public theorems · 2 definitions · 783 lines

Flags: 1 formalization caveat

Unified entire $\varphi$-function power series theory over arbitrary topological and Banach algebras (covering $\mathbb{R}$, $\mathbb{C}$, bounded operator algebras $X \to_L X$, and square matrices $\mathrm{Matrix}\,\iota\,\iota\,R$ without exposing matrix norm instances in public signatures), bridged to the Layer 3 $C_0$-semigroup operator `TauCeti.Semigroups.StronglyContinuousSemigroup.phiOperator`, together with the exact two-way Duhamel variation-of-constants equivalence and polynomial-forcing response formulas for matrix semilinear ODEs $u'(t) = L u(t) + N(t, u(t))$.

**Main declarations**

- `NumericalAnalysis.phiSeries`, `NumericalAnalysis.phiSeries_def`, `NumericalAnalysis.phiSeries_eq_tsum`, `NumericalAnalysis.phiSeries_zero`, `NumericalAnalysis.phiSeries_apply_zero`, `NumericalAnalysis.phiSeries_apply_zero_of_algebra`, `NumericalAnalysis.phiSeries_apply_zero_field`: entire $\varphi$-series $\varphi_j(a) = \sum_{k=0}^\infty \frac{1}{(k + j)!} a^k$, $\varphi_0(a) = \exp(a)$, and zero-argument evaluations.
- `NumericalAnalysis.norm_summable_phiSeries_term`, `NumericalAnalysis.summable_phiSeries_term`, `NumericalAnalysis.hasSum_phiSeries`, `NumericalAnalysis.commute_phiSeries`, `NumericalAnalysis.commute_phiSeries_self`, `NumericalAnalysis.mul_phiSeries_succ`, `NumericalAnalysis.phiSeries_succ_mul`, `NumericalAnalysis.phiSeries_succ_eq_inv_mul`, `NumericalAnalysis.phiSeries_succ_eq_mul_inv`, `NumericalAnalysis.phiSeries_succ_eq_div`: summability, commutation, invertibility-free recurrence, and unit/field quotient formulas.
- `NumericalAnalysis.phiSeries_succ_eq_integral`, `NumericalAnalysis.phiSeries_succ_eq_integral_sub`, `NumericalAnalysis.phiSeries_succ_apply_eq_integral`, `NumericalAnalysis.ofBounded_phiOperator_eq_phiSeries`: Bochner integral representations in real Banach algebras and exact bridge to `(ofBounded A).phiOperator j h` for $h \ge 0$.
- `NumericalAnalysis.summable_matrix_phiSeries_term`, `NumericalAnalysis.hasSum_matrix_phiSeries`, `NumericalAnalysis.matrix_phiSeries_zero`, `NumericalAnalysis.matrix_phiSeries_apply_zero`, `NumericalAnalysis.matrix_phiSeries_smul_zero`, `NumericalAnalysis.matrix_mul_phiSeries_succ`, `NumericalAnalysis.matrix_phiSeries_succ_mul`, `NumericalAnalysis.matrix_commute_phiSeries`, `NumericalAnalysis.matrix_phiSeries_entry_hasSum`, `NumericalAnalysis.matrix_phiSeries_mulVec_hasSum`, `NumericalAnalysis.matrix_phiSeries_succ_mulVec_eq_integral`, `NumericalAnalysis.matrix_phiSeries_succ_mulVec_eq_integral_sub`: norm-instance-free matrix $\varphi$-function API over the entrywise product topology.
- `NumericalAnalysis.IsSemilinearMatrixODESolution`, `NumericalAnalysis.isSemilinearMatrixODESolution_def`, `NumericalAnalysis.isSemilinearMatrixODESolution_iff`, `NumericalAnalysis.isSemilinearMatrixODESolution_iff_duhamel`, `NumericalAnalysis.duhamelMonomialIntegral_eq`, `NumericalAnalysis.duhamelPolyForcing_eq`, `NumericalAnalysis.exists_phiSeries_ne_zero`, `NumericalAnalysis.exists_isSemilinearMatrixODESolution`, `NumericalAnalysis.exists_not_isSemilinearMatrixODESolution`: matrix semilinear ODE predicate, full `iff` Duhamel characterization, polynomial-forcing response, and nontrivial witnesses.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; Rudin 1991, *Functional Analysis*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Banach-Space $\varphi$-Series Bounds, Duhamel Calculus, and Niesen–Wright Substepping

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialIntegrator.Substepping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialIntegrator/Substepping.lean) · 43 public theorems · 6 definitions · 842 lines

Reusable Banach-space and bounded-operator theory for entire $\varphi$-functions (`phiSeries`), semigroup-uniform operator norm estimates, two-way variation-of-constants (Duhamel) calculus, and the Niesen–Wright single-$\varphi_p$ substepping recurrence for polynomial-in-time semilinear evolutions $y'(t) = A y(t) + \sum_{j=1}^p \frac{t^{j-1}}{(j-1)!} v_j$.

**Main declarations**

- `NumericalAnalysis.phiSeries_zero_apply`, `NumericalAnalysis.phiSeries_zero_smul`, `NumericalAnalysis.apply_phiSeries_succ`, `NumericalAnalysis.smul_apply_phiSeries_succ`, `NumericalAnalysis.phiSeries_succ_apply_smul`: zero-argument evaluations and vector recurrences for `phiSeries` on bounded operators $A \in \mathcal{L}(E)$.
- `NumericalAnalysis.exp_smul_add_exp_smul`, `NumericalAnalysis.hasDerivAt_exp_smul_apply`, `NumericalAnalysis.IsSemilinearBanachODESolution`, `NumericalAnalysis.isSemilinearBanachODESolution_def`, `NumericalAnalysis.isSemilinearBanachODESolution_iff`, `NumericalAnalysis.IsSemilinearBanachODESolution.continuous`, `NumericalAnalysis.isSemilinearBanachODESolution_iff_duhamel`, `NumericalAnalysis.duhamel_eq_of_hasDerivAt`, `NumericalAnalysis.eq_of_hasDerivAt_linear_forcing`: operator-exponential group law, product derivative, exact two-way Banach-space Duhamel equivalence, and uniqueness for inhomogeneous linear ODEs.
- `NumericalAnalysis.phiSeries_succ_apply_eq_integral_sub`, `NumericalAnalysis.banach_duhamelMonomialIntegral_eq`, `NumericalAnalysis.banach_duhamelPolyForcing_eq`: vector Bochner integral representations and exact Banach-space monomial and polynomial Duhamel response formulas.
- `NumericalAnalysis.norm_phiSeries_smul_le_of_norm_exp_le`, `NumericalAnalysis.norm_phiSeries_smul_le_of_nonpos`, `NumericalAnalysis.norm_phiSeries_le_exp_norm_div_factorial`: semigroup-uniform $\varphi_k$ operator norm bounds (with dissipative specialization $\omega \le 0$) and bounded-norm estimate.
- `NumericalAnalysis.phiCombTraj`, `NumericalAnalysis.phiCombTraj_def`, `NumericalAnalysis.phiCombTraj_zero`, `NumericalAnalysis.phiCombTraj_smul`, `NumericalAnalysis.phiCombTraj_eq_duhamel`, `NumericalAnalysis.hasDerivAt_phiCombTraj`, `NumericalAnalysis.eq_phiCombTraj_of_hasDerivAt`: Niesen–Wright $\varphi$-combination trajectory and its unique characterization as the classical polynomial-forcing ODE solution.
- `NumericalAnalysis.phiSubstepVec`, `NumericalAnalysis.phiSubstepVec_zero`, `NumericalAnalysis.phiSubstepVec_succ`, `NumericalAnalysis.phiSubstepVecSkipZero`, `NumericalAnalysis.phiSubstepVecSkipZero_zero`, `NumericalAnalysis.phiSubstepVecSkipZero_succ_of_eq_zero`, `NumericalAnalysis.phiSubstepVecSkipZero_succ_of_ne_zero`, `NumericalAnalysis.phiSubstepVecSkipZero_eq_phiSubstepVec`, `NumericalAnalysis.phiSubstepUpdate`, `NumericalAnalysis.phiSubstepUpdate_def`, `NumericalAnalysis.phiSubstepUpdate_zero_step`, `NumericalAnalysis.phiCombTraj_add_eq_substep`, `NumericalAnalysis.phiSubstepUpdate_phiCombTraj`, `NumericalAnalysis.phiSubstepIter`, `NumericalAnalysis.phiSubstepIter_zero`, `NumericalAnalysis.phiSubstepIter_succ`, `NumericalAnalysis.phiSubstepIter_eq_phiCombTraj`, `NumericalAnalysis.phiSubstepIter_partition_eq`: Niesen–Wright auxiliary vectors, zero-skipping equivalence, single-$\varphi_p$ substep propagation, and iterated partition propagation.
- `NumericalAnalysis.exists_isSemilinearBanachODESolution`, `NumericalAnalysis.exists_not_isSemilinearBanachODESolution`, `NumericalAnalysis.exists_phiCombTraj_nonconst`, `NumericalAnalysis.exists_phiSubstep_truncation_ne`: nontrivial separation and upper-limit sharpness witnesses.

**Sources**: [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Niesen & Wright 2012](https://doi.org/10.1145/2168773.2168781), *Algorithm 919: A Krylov Subspace Algorithm for Evaluating the φ-Functions Appearing in Exponential Integrators*; [Al-Mohy & Higham 2011](https://doi.org/10.1137/100788860), *Computing the Action of the Matrix Exponential, with an Application to Exponential Integrators*; [Hochbruck & Ostermann 2010](https://doi.org/10.1017/s0962492910000048), *Exponential integrators*


### Stiff Convergence Theory for Exponential Rosenbrock Methods and `epi3` Order Reduction

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialRosenbrock.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialRosenbrock/Convergence.lean) · 20 public theorems · 3 definitions · 980 lines

Banach-space stiff local and global convergence analysis for explicit exponential Rosenbrock methods (`ExpRosenbrockTableau`), together with the classical order-3 error analysis and strict stiff order-reduction counterexample for the two-step exponential multistep scheme `epi3`.

**Main declarations**

- `NumericalAnalysis.norm_trajectory_sub_le_of_local_and_stability`, `NumericalAnalysis.ExpRosenbrockTableau.norm_trajectory_sub_le`: discrete Grönwall global error bounds from $O(h^{p+1})$ local error and $(1 + L h)$-stability.
- `NumericalAnalysis.rosenbrockEuler_exact_sub_step`, `NumericalAnalysis.norm_rosenbrockEuler_step_sub_exact_le`, `NumericalAnalysis.norm_rosenbrockEuler_trajectory_sub_le`: exact Duhamel error identity, stiffness-independent $O(h^3)$ local bound, and $O(h^2)$ global convergence for `EPI2`.
- `NumericalAnalysis.duhamel_order4_sub_le`: fourth-order Duhamel expansion with $O(h^5)$ error.
- `NumericalAnalysis.norm_pexprb43_step_sub_exact_le`, `NumericalAnalysis.norm_pexprb43_trajectory_sub_le`, `NumericalAnalysis.exprb42_weak_cond2_factorization`, `NumericalAnalysis.norm_exprb42_step_sub_exact_le`, `NumericalAnalysis.norm_exprb42_trajectory_sub_le`: stiff $O(h^5)$ local and $O(h^4)$ global convergence for `pexprb43` (strong order 4) and `exprb42` (superconvergent weak order 4).
- `NumericalAnalysis.epi3_defect_factorization`, `NumericalAnalysis.norm_epi3_step_sub_exact_le`, `NumericalAnalysis.stiffClockField`, `NumericalAnalysis.stiffClockSol`, `NumericalAnalysis.hasDerivAt_stiffClockSol`, `NumericalAnalysis.rosenbrockRemainder_stiffClockField_sol`, `NumericalAnalysis.norm_exp_rosenbrockJacobian_stiffClockField_le`, `NumericalAnalysis.epi3Step_stiffClockField_sub_fst`, `NumericalAnalysis.epi3_fails_uniform_stiff_order_three`: classical $O(h^4)$ local error and exact polynomial stiff-clock counterexample proving uniform stiff order reduction of `epi3`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Tokman 2005](https://doi.org/10.1016/j.jcp.2005.08.032), *Efficient integration of large stiff systems of ODEs with exponential propagation iterative (EPI) methods*; [Hochbruck, Ostermann & Schweitzer 2009](https://doi.org/10.1137/080717717), *Exponential Rosenbrock-Type Methods*; [Luân & Ostermann 2016](https://doi.org/10.1016/j.camwa.2016.01.020), *Parallel exponential Rosenbrock methods*; [Tokman 2011](https://doi.org/10.1016/j.jcp.2011.08.023), *A new class of exponential propagation iterative methods of Runge–Kutta type (EPIRK)*


### Explicit Exponential Rosenbrock Methods, $\varphi$-Weights, and Canonical Schemes

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialRosenbrock.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialRosenbrock/Defs.lean) · 107 public theorems · 27 definitions · 992 lines

General Banach-space formulation of explicit $s$-stage exponential Rosenbrock methods built on the entire $\varphi$-series `NumericalAnalysis.phiSeries` and dynamic Rosenbrock linearization (`ODE.rosenbrockJacobian`, `ODE.rosenbrockRemainder`), together with the canonical schemes $\mathrm{EPI2}$ (exponential Rosenbrock–Euler), $\mathrm{exprb42}$, $\mathrm{pexprb43}$, $\mathrm{exprb53}$, and the two-step exponential multistep method $\mathrm{epi3}$.

**Main declarations**

- `NumericalAnalysis.PhiWeight`, `NumericalAnalysis.PhiWeight.eval`, `NumericalAnalysis.PhiWeight.eval_zero`, `NumericalAnalysis.PhiWeight.eval_add`, `NumericalAnalysis.PhiWeight.eval_neg`, `NumericalAnalysis.PhiWeight.eval_sub`, `NumericalAnalysis.PhiWeight.eval_smul`, `NumericalAnalysis.PhiWeight.eval_at_zero`, `NumericalAnalysis.PhiWeight.eval_at_zero_real`, `NumericalAnalysis.PhiWeight.scalarZero`, `NumericalAnalysis.PhiWeight.norm_eval_smul_le_of_norm_exp_le`, `NumericalAnalysis.PhiWeight.norm_eval_smul_le_of_nonpos`: algebraic $\varphi$-weight combinations $\sum_m \alpha_m \varphi_{k_m}(\gamma_m Z)$ evaluating in any real Banach algebra with automatic semigroup-uniform stiff operator bounds.
- `NumericalAnalysis.ExpRosenbrockTableau`, `NumericalAnalysis.ExpRosenbrockTableau.IsExplicit`, `NumericalAnalysis.ExpRosenbrockTableau.stage`, `NumericalAnalysis.ExpRosenbrockTableau.stageDefect`, `NumericalAnalysis.ExpRosenbrockTableau.step`, `NumericalAnalysis.ExpRosenbrockTableau.trajectory`: explicit $s$-stage exponential Rosenbrock tableau, recursive stage evaluation, nonlinear defects, one-step map, and discrete trajectory.
- `NumericalAnalysis.rosenbrock_euler_quadrature_eq`, `NumericalAnalysis.ExpRosenbrockTableau.stage_eq_quadrature`, `NumericalAnalysis.ExpRosenbrockTableau.step_eq_quadrature`, `NumericalAnalysis.ExpRosenbrockTableau.step_affine_eq_exact`, `NumericalAnalysis.ExpRosenbrockTableau.step_clm_eq_exp`: exact completed-weight quadrature reformulation and exact integration of affine and linear Banach-space ODEs.
- `NumericalAnalysis.rosenbrockEulerTableau`, `NumericalAnalysis.exprb42Tableau`, `NumericalAnalysis.pexprb43Tableau`, `NumericalAnalysis.exprb53Tableau`: canonical explicit exponential Rosenbrock tableaux with exact stage, step, and parallelism characterizations.
- `NumericalAnalysis.epi3Remainder`, `NumericalAnalysis.epi3Step`, `NumericalAnalysis.epi3Trajectory`, `NumericalAnalysis.epi3WithEpi2Startup`: two-step exponential multistep scheme $\mathrm{epi3}$ with $\mathrm{EPI2}$ startup and affine exactness.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Hochbruck, Ostermann & Schweitzer 2009](https://doi.org/10.1137/080717717), *Exponential Rosenbrock-Type Methods*; [Luân & Ostermann 2013](https://doi.org/10.1016/j.cam.2013.04.041), *Exponential Rosenbrock methods of order five — construction, analysis and numerical comparisons*; [Luân & Ostermann 2016](https://doi.org/10.1016/j.camwa.2016.01.020), *Parallel exponential Rosenbrock methods*; [Tokman 2005](https://doi.org/10.1016/j.jcp.2005.08.032), *Efficient integration of large stiff systems of ODEs with exponential propagation iterative (EPI) methods*


### Stiff Order Conditions and Classification of Exponential Rosenbrock Methods

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialRosenbrock.OrderConditions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialRosenbrock/OrderConditions.lean) · 31 public theorems · 7 definitions · 626 lines

Formalization of the Luan–Ostermann strong and weakened stiff order conditions up to order 5 for explicit $s$-stage exponential Rosenbrock methods (`NumericalAnalysis.ExpRosenbrockTableau`), together with a complete classification and strict strong-vs.-weak separation of the canonical schemes $\mathrm{EPI2}$ (`rosenbrockEulerTableau`), $\mathrm{exprb42}$ (`exprb42Tableau`), $\mathrm{pexprb43}$ (`pexprb43Tableau`), and $\mathrm{exprb53}$ (`exprb53Tableau`).

**Main declarations**

- `NumericalAnalysis.ExpRosenbrockTableau.psi3`, `NumericalAnalysis.ExpRosenbrockTableau.psi3_def`, `NumericalAnalysis.ExpRosenbrockTableau.psi3_eval`, `NumericalAnalysis.ExpRosenbrockTableau.psi3_eval_of_isExplicit`, `NumericalAnalysis.ExpRosenbrockTableau.psi3_eval_zero`: stage-3 defect combination $\psi_{3,i}(Z) = \sum_{k < i} \frac{c_k^2}{2!} a_{ik}(Z) - c_i^3 \varphi_3(c_i Z)$.
- `NumericalAnalysis.ExpRosenbrockTableau.HasStiffOrderThree`, `NumericalAnalysis.ExpRosenbrockTableau.HasStiffOrderFour`, `NumericalAnalysis.ExpRosenbrockTableau.HasWeakStiffOrderFour`, `NumericalAnalysis.ExpRosenbrockTableau.HasStrongStageCompensation`, `NumericalAnalysis.ExpRosenbrockTableau.HasStiffOrderFive`, `NumericalAnalysis.ExpRosenbrockTableau.HasWeakStiffOrderFive`: strong and Luan–Ostermann weakened stiff order condition predicates up to order 5, with `_def`, `_iff`, and implication bridges (`HasStiffOrderFour.toWeak`, `HasStrongStageCompensation.toWeak`, `HasStiffOrderFive.toWeak`).
- `NumericalAnalysis.not_rosenbrockEulerTableau_hasStiffOrderThree`: strict order-2 barrier for exponential Rosenbrock–Euler (`EPI2`).
- `NumericalAnalysis.exprb42Tableau_hasStiffOrderThree`, `NumericalAnalysis.exprb42Tableau_hasWeakStiffOrderFour`, `NumericalAnalysis.exprb42Tableau_strong_cond2_ne_at_one`, `NumericalAnalysis.not_exprb42Tableau_hasStiffOrderFour`: exact classification of `exprb42` (satisfies strong order 3 and weak stiff order 4, strictly fails strong order 4 at $Z = 1$).
- `NumericalAnalysis.pexprb43Tableau_hasStiffOrderFour`, `NumericalAnalysis.not_pexprb43Tableau_hasWeakStiffOrderFive`: exact classification of `pexprb43` (satisfies strong stiff order 4, fails weak stiff order 5).
- `NumericalAnalysis.exprb53Tableau_hasStiffOrderFour`, `NumericalAnalysis.exprb53Tableau_hasWeakStiffOrderFive`, `NumericalAnalysis.exprb53Tableau_strong_cond3_ne_at_one`, `NumericalAnalysis.not_exprb53Tableau_hasStrongStageCompensation`, `NumericalAnalysis.not_exprb53Tableau_hasStiffOrderFive`: exact classification of `exprb53` (satisfies strong stiff order 4 and weak stiff order 5 with exact $Z$-dependent weak stage cancellation, strictly fails both strong order-5 conditions at $Z = 1$).

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Luân & Ostermann 2013](https://doi.org/10.1137/130920204), *Exponential B-Series: The Stiff Case*; [Luân & Ostermann 2013](https://doi.org/10.1016/j.cam.2013.04.041), *Exponential Rosenbrock methods of order five — construction, analysis and numerical comparisons*; [Hochbruck, Ostermann & Schweitzer 2009](https://doi.org/10.1137/080717717), *Exponential Rosenbrock-Type Methods*; [Luân & Ostermann 2013](https://doi.org/10.1016/j.cam.2013.07.027), *Explicit exponential Runge–Kutta methods of high order for parabolic problems*; [Luân & Ostermann 2016](https://doi.org/10.1016/j.camwa.2016.01.020), *Parallel exponential Rosenbrock methods*


### Stiff Order-Five Operator Factorizations and Banach-Space Convergence of `exprb53`

`PaperLib.NumericalAnalysis.TimeIntegration.ExponentialRosenbrock.OrderFive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExponentialRosenbrock/OrderFive.lean) · 23 public theorems · 4 definitions · 1,177 lines

Formalization of the Luan–Ostermann stiff order-5 operator factorizations and Banach-space local and global convergence theory for the superconvergent three-stage fifth-order exponential Rosenbrock scheme `exprb53` (`exprb53Tableau`):

1. **Shifted $\varphi$-weight factorization**: `PhiWeight.shift` preserving nonnegative scales and maximal scale, with $w(Z) - w(0) \cdot 1 = Z \cdot w^{\mathrm{shift}}(Z)$ in every real Banach algebra (`PhiWeight.eval_sub_scalarZero_eq_mul`) and self-commutation (`PhiWeight.commute_eval_smul_self`).
2. **Exact `exprb53` order-5 operator factorizations**: `exprb53_weak_cond3_factorization` for weak Condition 3 and `ExpRosenbrockTableau.weak_cond4_factorization` (specialized to `exprb53_weak_cond4_factorization`) for non-commuting stage compensation (without assuming $Z$ and $K$ commute).
3. **Arbitrary-order and order-5 Duhamel expansions and stage expansions**: `duhamel_taylor_sub_le`, `duhamel_order5_sub_le`, `exprb53_stage1_sub_exact_eq`, and `exprb53_stage2_sub_exact_eq`.
4. **Stiff local $\mathcal{O}(h^6)$ and global $\mathcal{O}(h^5)$ convergence**: `exprb53LocalConst`, `norm_exprb53_step_sub_exact_le`, `ExpRosenbrockTableau.norm_trajectory_sub_le_of_local`, `norm_exprb53_trajectory_sub_le_of_local`, and `norm_exprb53_trajectory_sub_le` via `discrete_gronwall_step_affine_exp`, plus a non-commuting matrix example `exists_exprb53_weak_cond4_noncommuting`.

**Main declarations**

- `NumericalAnalysis.PhiWeight.shift`, `NumericalAnalysis.PhiWeight.shift_def`, `NumericalAnalysis.PhiWeight.hasNonnegScales_shift`, `NumericalAnalysis.PhiWeight.maxScale_shift`, `NumericalAnalysis.PhiWeight.eval_sub_scalarZero_eq_mul`, `NumericalAnalysis.PhiWeight.commute_eval_smul_self`.
- `NumericalAnalysis.exprb53_weak_cond3_factorization`, `NumericalAnalysis.ExpRosenbrockTableau.weak_cond4_factorization`, `NumericalAnalysis.exprb53_weak_cond4_factorization`.
- `NumericalAnalysis.duhamel_taylor_sub_le`, `NumericalAnalysis.duhamel_order5_sub_le`, `NumericalAnalysis.exprb53_stage1_sub_exact_eq`, `NumericalAnalysis.exprb53_stage2_sub_exact_eq`.
- `NumericalAnalysis.exprb53LocalConst`, `NumericalAnalysis.exprb53LocalConst_def`, `NumericalAnalysis.exprb53LocalConst_nonneg`, `NumericalAnalysis.norm_exprb53_step_sub_exact_le`, `NumericalAnalysis.ExpRosenbrockTableau.norm_trajectory_sub_le_of_local`, `NumericalAnalysis.norm_exprb53_trajectory_sub_le_of_local`, `NumericalAnalysis.norm_exprb53_trajectory_sub_le`, `NumericalAnalysis.exists_exprb53_weak_cond4_noncommuting`.

**Sources**: [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Higham 2008](https://doi.org/10.1137/1.9780898717778), *Functions of Matrices*; [Luân & Ostermann 2013](https://doi.org/10.1016/j.cam.2013.04.041), *Exponential Rosenbrock methods of order five — construction, analysis and numerical comparisons*; [Luân & Ostermann 2013](https://doi.org/10.1137/130920204), *Exponential B-Series: The Stiff Case*


### Extended Butcher Tableaux and Multiderivative Runge–Kutta Methods

`PaperLib.NumericalAnalysis.TimeIntegration.ExtendedButcherTableau` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ExtendedButcherTableau.lean) · 91 public theorems · 19 definitions · 1,423 lines

Banach-space theory of `s`-stage `r`-derivative Runge–Kutta time integrators parameterized by extended Butcher tableaux `(A^{(1)}, ..., A^{(r)}; b^{(1)}, ..., b^{(r)}; c)`, following Kastlunger and Wanner (1972), Hairer and Wanner (1973), and Hairer, Nørsett, and Wanner (1993):

1. **Extended Butcher tableaux and classical `r = 1` equivalence** (`ExtendedButcherTableau`, `equivButcherTableau`, `IsExplicit`, `IsDiagonallyImplicit`, `HasExplicitFirstStage`).
2. **Parametric and exact autonomous stage/readout operators** (`stageMap`, `stageOut`, `IsStageSolution`, `exactJets`, `exactStageMap`, `exactStageOut`, `IsExactStageSolution`, and stage-by-stage decoupling `IsDiagonallyImplicit.isStageSolution_iff`).
3. **Local closed-ball contraction solvability and two-jet perturbation stability** (`localStepThreshold`, `existsUnique_isStageSolution_closedBall`, `norm_stage_sub_of_two_jets_le`, `norm_stageOut_sub_of_two_jets_le`).
4. **Hermite–Birkhoff quadrature/stage order, Kastlunger–Wanner consistency, and Taylor tableaux** (`HasQuadratureOrder`, `HasStageOrder`, `HasConsistencyOrderOn`, `hasConsistencyOrderOn_of_hasStageOrder`, `explicitTaylorTableau`, `implicitTaylorTableau`).

**Main declarations**

- `NumericalAnalysis.ExtendedButcherTableau`, `NumericalAnalysis.equivButcherTableau`, `NumericalAnalysis.ExtendedButcherTableau.IsExplicit`, `NumericalAnalysis.ExtendedButcherTableau.IsDiagonallyImplicit`, `NumericalAnalysis.ExtendedButcherTableau.HasExplicitFirstStage`.
- `NumericalAnalysis.ExtendedButcherTableau.stageMap`, `NumericalAnalysis.ExtendedButcherTableau.stageOut`, `NumericalAnalysis.ExtendedButcherTableau.IsStageSolution`, `NumericalAnalysis.exactJets`, `NumericalAnalysis.ExtendedButcherTableau.exactStageMap`, `NumericalAnalysis.ExtendedButcherTableau.exactStageOut`, `NumericalAnalysis.ExtendedButcherTableau.IsExactStageSolution`, `NumericalAnalysis.ExtendedButcherTableau.IsDiagonallyImplicit.isStageSolution_iff`.
- `NumericalAnalysis.ExtendedButcherTableau.totalMatrixNorm`, `NumericalAnalysis.ExtendedButcherTableau.localStepThreshold`, `NumericalAnalysis.ExtendedButcherTableau.norm_sub_le_of_isStageSolution_closedBall`, `NumericalAnalysis.ExtendedButcherTableau.existsUnique_isStageSolution_closedBall_of_le`, `NumericalAnalysis.ExtendedButcherTableau.existsUnique_isStageSolution_closedBall`, `NumericalAnalysis.ExtendedButcherTableau.norm_stage_sub_of_two_jets_le`, `NumericalAnalysis.ExtendedButcherTableau.norm_stageOut_sub_of_two_jets_le`.
- `NumericalAnalysis.ExtendedButcherTableau.HasQuadratureOrder`, `NumericalAnalysis.ExtendedButcherTableau.HasStageOrder`, `NumericalAnalysis.ExtendedButcherTableau.HasConsistencyOrderOn`, `NumericalAnalysis.ExtendedButcherTableau.hasConsistencyOrderOn_of_hasStageOrder_pred`, `NumericalAnalysis.ExtendedButcherTableau.hasConsistencyOrderOn_of_hasStageOrder`.
- `NumericalAnalysis.explicitTaylorTableau`, `NumericalAnalysis.explicitTaylorTableau_exactStageOut_eq_autonomousTaylorStep`, `NumericalAnalysis.explicitTaylorTableau_hasConsistencyOrderOn`, `NumericalAnalysis.implicitTaylorTableau`, `NumericalAnalysis.implicitTaylorTableau_hasQuadratureOrder`, `NumericalAnalysis.implicitTaylorTableau_hasStageOrder`, `NumericalAnalysis.implicitTaylorTableau_hasConsistencyOrderOn`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Hairer & Wanner 1973](https://doi.org/10.1007/bf02252917), *Multistep-multistage-multiderivative methods for ordinary differential equations*


### Faà-di-Bruno Butcher Trees, General-Order Conditions, and Canonical Runge–Kutta Tableaus

`PaperLib.NumericalAnalysis.TimeIntegration.FaaDiBrunoButcher` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/FaaDiBrunoButcher.lean) · 89 public theorems · 14 definitions · 794 lines

Ordered-partition Butcher trees `ButcherTableau.FaaTree` matching the one-dimensional Faà di Bruno formula, finiteness of `FaaTree q`, tree density `γ(τ)`, recursive stage-slope factor `slopeCoeff(τ)` with the identity `q * slopeCoeff(τ) = γ(τ)`, Banach-space elementary differentials `elemDiff`, recursive Butcher stage and quadrature tree weights, general-order algebraic Runge–Kutta conditions `HasFaaButcherOrder p`, classical quartic conditions `IsOrderFour`, exact equivalence of `HasFaaButcherOrder p` with the classical conditions for `1 ≤ p ≤ 4`, and canonical explicit Runge–Kutta tableaus of orders `1` through `4` (Forward Euler, Explicit Midpoint, Heun RK2, Heun RK3, Gottlieb–Shu–Osher SSP RK3, and classic four-stage RK4) with sharp order barriers and stage-abscissa bounds in `[0, 1]`.

**Main declarations**

- `ButcherTableau.FaaTree`, `ButcherTableau.FaaTree.equivSigma`, `ButcherTableau.FaaTree.instFintype`, `ButcherTableau.FaaTree.density`, `ButcherTableau.FaaTree.slopeCoeff`, `ButcherTableau.FaaTree.elemDiff`, `ButcherTableau.FaaTree.mul_slopeCoeff_eq_density`: Faà-di-Bruno ordered-partition Butcher trees, finiteness, tree density, recursive stage-slope factor, and elementary differentials.
- `ButcherTableau.faaStageWeight`, `ButcherTableau.faaTreeWeight`, `ButcherTableau.HasFaaButcherOrder`, `ButcherTableau.IsOrderFour`, `ButcherTableau.hasFaaButcherOrder_one_iff`, `ButcherTableau.hasFaaButcherOrder_two_iff`, `ButcherTableau.hasFaaButcherOrder_three_iff`, `ButcherTableau.hasFaaButcherOrder_four_iff`: recursive Butcher stage/tree weights, general-order `p` Butcher conditions, classical quartic order conditions, and exact equivalence for `1 ≤ p ≤ 4`.
- `NumericalAnalysis.heunRK3Tableau`, `NumericalAnalysis.forwardEulerTableau_hasFaaButcherOrder_one`, `NumericalAnalysis.heunTableau_hasFaaButcherOrder_two`, `NumericalAnalysis.shuOsherRK3Tableau_hasFaaButcherOrder_three`, `NumericalAnalysis.explicitMidpointTableau_hasFaaButcherOrder_two`, `NumericalAnalysis.heunRK3Tableau_hasFaaButcherOrder_three`, `NumericalAnalysis.classicRK4Tableau_hasFaaButcherOrder_four`, `NumericalAnalysis.not_classicRK4Tableau_hasFaaButcherOrder_five`: canonical explicit Runge–Kutta tableaus of orders `1` through `4` with sharp order barriers and stage-abscissa bounds in `[0, 1]`.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*


### Filtered Trigonometric Integrators and Harmonic-Oscillator Energy Analysis

`PaperLib.NumericalAnalysis.TimeIntegration.FilteredTrigonometric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/FilteredTrigonometric.lean) · 139 public theorems · 20 definitions · 1,269 lines

Reusable scalar and two-dimensional matrix theory for filtered trigonometric integrators (Gautschi, Hairer–Lubich–Wanner, and Grimm–Hochbruck) applied to second-order oscillatory systems $u'' + \omega^2 u = g(u)$, together with sharp fractional trigonometric approximation bounds, one-step $L^2$-in-time integral defect estimates, and exact quadratic-energy and stability comparison for classical harmonic-oscillator time-stepping schemes (exact trigonometric, Forward Euler, Backward Euler, Crank–Nicolson, and Störmer–Verlet).

**Main declarations**

- `NumericalAnalysis.abs_sin_le_rpow`, `NumericalAnalysis.abs_one_sub_cos_le_rpow`, `NumericalAnalysis.abs_sin_sub_le_rpow_one_add`, `NumericalAnalysis.abs_sin_sub_le_rpow`, `NumericalAnalysis.abs_sinc_sub_one_le_sq_div_six`, `NumericalAnalysis.abs_sinc_sub_one_le_rpow`, `NumericalAnalysis.abs_cos_sub_cos_le_rpow`, `NumericalAnalysis.abs_sin_sub_sin_le_rpow`: global fractional trigonometric and $\mathrm{sinc}$ bounds.
- `NumericalAnalysis.intervalIntegral_cos_sub_cos_sq_le`, `NumericalAnalysis.intervalIntegral_sin_sub_sin_sq_le`, `NumericalAnalysis.mul_sq_intervalIntegral_sinc_sub_sinc_sq_le`, `NumericalAnalysis.intervalIntegral_sinc_sub_sinc_sq_le`, `NumericalAnalysis.intervalIntegral_sinc_sub_sinc_sq_le_cube`: sharp one-step $L^2$-in-time integral defect bounds on $[0, k]$.
- `NumericalAnalysis.gautschiPsi`, `NumericalAnalysis.trigFilterPhi`, `NumericalAnalysis.grimmHochbruckPsi1`, `NumericalAnalysis.grimmHochbruckPsi0`, `NumericalAnalysis.grimmHochbruckPsi`, `NumericalAnalysis.one_sub_cos_eq_mul_trigFilterPhi`, `NumericalAnalysis.filteredTrigStep`: canonical trigonometric filters, order-2 consistency, and the filtered trigonometric integrator for $u'' + \omega^2 u = g(u)$.
- `NumericalAnalysis.harmonicEnergy`, `NumericalAnalysis.trigOscillatorMatrix`, `NumericalAnalysis.trigOscillatorStep`, `NumericalAnalysis.forwardEulerOscillatorMatrix`, `NumericalAnalysis.forwardEulerOscillatorStep`, `NumericalAnalysis.backwardEulerOscillatorMatrix`, `NumericalAnalysis.backwardEulerOscillatorStep`, `NumericalAnalysis.crankNicolsonOscillatorMatrix`, `NumericalAnalysis.crankNicolsonOscillatorStep`: exact energy conservation, amplification, and dissipation identities for classical harmonic-oscillator integrators.
- `NumericalAnalysis.stormerVerletOscillatorMatrix`, `NumericalAnalysis.stormerVerletOscillatorStep`, `NumericalAnalysis.stormerVerletModifiedEnergy`, `NumericalAnalysis.stormerVerletModifiedEnergy_pos_iff`, `NumericalAnalysis.stormerVerletOscillatorStep_iterate_bounded`, `NumericalAnalysis.stormerVerletUnstableEigenvalue`, `NumericalAnalysis.stormerVerletUnstableEigenvector`, `NumericalAnalysis.stormerVerletOscillatorStep_unbounded_of_two_lt_abs`, `NumericalAnalysis.exists_harmonicOscillator_scheme_separation`: Störmer–Verlet symplecticity, modified-energy conservation, sharp CFL barrier $|k\omega| < 2$, exponential blowup for $|k\omega| > 2$, and concrete separation witnesses.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Grimm & Hochbruck 2006](https://doi.org/10.1088/0305-4470/39/19/s10), *Error analysis of exponential integrators for oscillatory second-order differential equations*


### Force-Gradient and Hessian-Free Symplectic Integrators

`PaperLib.NumericalAnalysis.TimeIntegration.ForceGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ForceGradient.lean) · 118 public theorems · 28 definitions · 1,451 lines

Developed under standard Lean axioms, fourth-order force-gradient and Chin–Omelyan Hessian-free splitting integrators for $H(q, p) = \frac{1}{2}\langle p, M p\rangle + V(q)$ on real normed and inner-product spaces: Lie brackets $[P, [K, P]]$, self-adjoint reversibility, $\mathcal{O}(h^5)$ agreement, Fréchet symplecticity and 2D cubic counterexamples, and `IsVolumePreservingMap`.

**Main declarations**

- Vector fields (`NumericalAnalysis`): `kineticVectorField`, `potentialVectorField`, `forceGradientVectorField`, `lieBracket_kinetic_potential`, `forceGradientVectorField_eq`, `coordGrad`, `coordHess`, `coordGrad_effectivePotential`.
- Steps & schemes: `positionUpdate`, `momentumUpdate`, `forceGradientStep`, `hessianFreeStep`, `ForceGradientStage`, `forceGradientIntegrator`, `hessianFreeIntegrator`, `IsConsistentStages`, `IsVelocitySymmetric`, `IsPositionSymmetric`, `IsSelfAdjointStages`, `IsSelfAdjointStages.forceGradientIntegrator_neg_cancel`, `IsSelfAdjointStages.hessianFreeIntegrator_neg_cancel`.
- Accuracy, symplecticity & volume: `norm_hessianFreeStep_sub_forceGradientStep_le`, `hessianFreeStep_sub_forceGradientStep_isBigO`, `hessianFreeStep_eq_forceGradientStep_of_linear`, `isSymplecticFDerivAt_forceGradientIntegrator`, `isSymplecticFDerivAt_hessianFreeStep_of_commute`, `isVolumePreservingMap_forceGradientIntegrator`, `isVolumePreservingMap_hessianFreeIntegrator`, `not_isSymplecticFDerivAt_hessianFreeStep_euclid2Cubic`, `not_coordSymplectic_hessianFreeStep_fin2`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Chin 1997](https://doi.org/10.1016/s0375-9601(97)00003-0), *Symplectic integrators from composite operator factorizations*


### Forward Euler Truncation and Global Error on Invariant Domains

`PaperLib.NumericalAnalysis.TimeIntegration.ForwardEuler` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ForwardEuler.lean) · 31 public theorems · 0 definitions · 721 lines

Butcher-tableau realization, subset Lipschitz step stability, sharp second-order local truncation error without second-derivative hypotheses, subset discrete Grönwall and Atkinson global error bounds valid uniformly down to `L_V = 0`, together with quadratic sharpness and subset-invariance counterexamples for the explicit Forward Euler method on normed vector spaces.

**Main results**

- `NumericalAnalysis.forwardEulerTableau_explicitStages_apply`, `NumericalAnalysis.isStageSolution_forwardEulerTableau_iff`, `NumericalAnalysis.forwardEulerTableau_stageOut_const`, `NumericalAnalysis.forwardEulerTableau_explicitStep_eq_forwardEulerStep`, `NumericalAnalysis.forwardEulerTableau_explicitRollout_const_step_eq_iterate`, `NumericalAnalysis.oneStepIncrement_forwardEulerStep_of_ne_zero`, `NumericalAnalysis.forwardEulerStep_iterate_mem_of_mapsTo`, `NumericalAnalysis.forwardEulerStep_eq_rkStep`, `NumericalAnalysis.hasLipschitzIncrement_forwardEulerStep`, `NumericalAnalysis.norm_forwardEulerStep_sub_le_abs_of_mem`, `NumericalAnalysis.norm_forwardEulerStep_sub_le_of_mem`: identification of `forwardEulerStep` with `forwardEulerTableau` and subset step stability.
- `NumericalAnalysis.norm_trajectory_sub_le_of_hasDerivWithinAt`, `NumericalAnalysis.norm_trajectory_sub_le_of_hasDerivAt`, `NumericalAnalysis.norm_forwardEulerStep_local_error_le_of_hasDerivWithinAt`, `NumericalAnalysis.norm_localTruncationDefect_forwardEulerStep_le`, `NumericalAnalysis.norm_forwardEulerStep_local_error_le_of_subset`, `NumericalAnalysis.norm_forwardEulerStep_local_error_le_of_hasDerivAt`: chord displacement and sharp `L_V * M_V / 2 * h ^ 2` local truncation bounds on subsets.
- `NumericalAnalysis.mul_gronwallEnvelope`, `NumericalAnalysis.norm_forwardEulerStep_iterate_sub_le_geom_sum`, `NumericalAnalysis.norm_forwardEulerStep_iterate_sub_le_gronwallEnvelope`, `NumericalAnalysis.norm_forwardEulerStep_iterate_sub_le_exp`, `NumericalAnalysis.norm_forwardEulerStep_iterate_exact_init_sub_le_exp`, `NumericalAnalysis.norm_forwardEulerStep_iterate_sub_le_geom_sum_of_hasDerivAt`, `NumericalAnalysis.norm_forwardEulerStep_iterate_sub_le_gronwallEnvelope_of_hasDerivAt`, `NumericalAnalysis.norm_forwardEulerStep_iterate_sub_le_exp_of_hasDerivAt`, `NumericalAnalysis.norm_forwardEulerStep_iterate_exact_init_sub_le_exp_of_hasDerivAt`, `NumericalAnalysis.norm_forwardEulerStep_iterate_sub_le_exp_of_mapsTo`, `NumericalAnalysis.norm_forwardEulerStep_iterate_exact_init_sub_le_exp_of_mapsTo`: subset discrete Grönwall and Atkinson exponential global error bounds.
- `NumericalAnalysis.forwardEulerStep_id_iterate`, `NumericalAnalysis.forwardEulerStep_linear_exp_witness`, `NumericalAnalysis.forwardEulerStep_sq_subset_invariance_counterexample`: quadratic constant sharpness on `[Nontrivial E]`, and a concrete `ℝ` counterexample showing the necessity of discrete subset invariance.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Localized First-Order Convergence of the Forward Euler Method

`PaperLib.NumericalAnalysis.TimeIntegration.ForwardEulerError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ForwardEulerError.lean) · 23 public theorems · 1 definitions · 615 lines

Normed-space local truncation defect and localized global convergence bounds for the explicit Forward Euler method on arbitrary subsets `U ⊆ E` of a real normed vector space `E`, requiring only first-order differentiability along the trajectory together with localized Lipschitz continuity of the vector field (requiring neither second derivatives nor Banach completeness).

**Main declarations**

- `NumericalAnalysis.eulerRollout`, `NumericalAnalysis.eulerRollout_def`, `NumericalAnalysis.eulerRollout_zero`, `NumericalAnalysis.eulerRollout_succ`, `NumericalAnalysis.eulerRollout_one`, `NumericalAnalysis.eulerRollout_zero_step`, `NumericalAnalysis.eulerRollout_shift`, `NumericalAnalysis.eulerRollout_congr_on`, `NumericalAnalysis.eulerRollout_autonomous_eq_iterate`.
- `NumericalAnalysis.norm_trajectory_sub_le_of_hasDerivWithinAt`, `NumericalAnalysis.norm_local_euler_defect_le`, `NumericalAnalysis.norm_local_euler_defect_le_of_lipschitzOn`, `NumericalAnalysis.norm_autonomous_local_euler_defect_le`.
- `NumericalAnalysis.norm_eulerRollout_sub_le_geom`, `NumericalAnalysis.norm_eulerRollout_sub_le_exp`, `NumericalAnalysis.norm_iserles_euler_sub_le`, `NumericalAnalysis.norm_autonomous_euler_iterate_sub_le`, `NumericalAnalysis.norm_autonomous_euler_iterate_sub_le_iserles`.
- `NumericalAnalysis.norm_eulerRollout_sub_le_of_tube`, `NumericalAnalysis.norm_autonomous_euler_iterate_sub_le_of_tube`.
- `NumericalAnalysis.forwardEulerStep_smul_iterate`, `NumericalAnalysis.forwardEulerStep_id_iterate`, `NumericalAnalysis.le_norm_local_euler_defect_id`, `NumericalAnalysis.le_norm_global_euler_error_id_unit`, `NumericalAnalysis.norm_global_euler_error_id_unit_bounds`, `NumericalAnalysis.exists_global_euler_order_one_sharp`.

**Sources**: [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Local Truncation and Global Error Bounds for the Forward Euler Method

`PaperLib.NumericalAnalysis.TimeIntegration.ForwardEulerErrorExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/ForwardEulerErrorExt.lean) · 13 public theorems · 1 definitions · 539 lines

Forward Euler iteration sequences on normed vector spaces, $O(h^2)$ one-step local truncation error bounds for $C^1$ trajectories of non-autonomous ordinary differential equations $x'(t) = f(x(t), t)$ under state and time Lipschitz continuity, exponential discrete Grönwall error propagation, and $O(h)$ global error estimates for both perturbed and exact forward Euler discretizations on bounded intervals and on $\mathbb{R}$.

**Main declarations**

- `NumericalAnalysis.forwardEulerIterate`, `NumericalAnalysis.forwardEulerIterate_def`, `NumericalAnalysis.forwardEulerIterate_zero`, `NumericalAnalysis.forwardEulerIterate_succ`, `NumericalAnalysis.forwardEulerIterate_succ_eq_forwardEulerStep`: recursive forward Euler sequence on a real vector space and its relation to `forwardEulerStep`.
- `NumericalAnalysis.norm_forwardEuler_local_truncation_le_of_continuousOn`, `NumericalAnalysis.norm_forwardEuler_local_truncation_le`: $O(h^2)$ one-step local truncation error bounds for forward Euler on Banach spaces.
- `NumericalAnalysis.discrete_gronwall_step_euler`, `NumericalAnalysis.discrete_gronwall_step_euler_of_nonneg`: exponential and Grönwall-envelope step bounds for linear recurrences $e_{k+1} \le (1 + L h) e_k + h Q$.
- `NumericalAnalysis.norm_perturbedForwardEuler_sub_le_local`, `NumericalAnalysis.norm_forwardEulerIterate_sub_le_local`, `NumericalAnalysis.norm_forwardEulerIterate_sub_le`: global $O(h + \delta)$ and $O(h)$ error estimates on closed intervals and on $\mathbb{R}$.
- `NumericalAnalysis.forwardEulerIterate_id_zero_one`, `NumericalAnalysis.norm_forwardEulerIterate_exp_sub_le`: explicit specialization to the scalar linear equation $x'(t) = x(t)$.

**Sources**: [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Iserles 2008](https://doi.org/10.1017/cbo9780511995569), *A First Course in the Numerical Analysis of Differential Equations*; [LeVeque 2007](https://doi.org/10.1137/1.9780898717839), *Finite Difference Methods for Ordinary and Partial Differential Equations*


### Fractional L1 Caputo Time-Stepping Operators, Discrete Coercivity, and Complementary Kernels

`PaperLib.NumericalAnalysis.TimeIntegration.FractionalL1` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/FractionalL1.lean) · 56 public theorems · 5 definitions · 1,200 lines

Reusable numerical-analysis theory for the L1 approximation of the Caputo fractional derivative ${}_C D_{t_{n_0}}^\beta$ ($\beta \in (0, 1)$) on arbitrary strictly increasing time grids $t : \mathbb{N} \to \mathbb{R}$:

1. **Mesh steps and L1 quadrature weights** (`l1Step`, `l1MeshWeight`): subinterval-average integral formula, diagonal closed form, positivity, reciprocal-Gamma bounds, and monotonicity.
2. **Discrete L1 Caputo operator and coercivity** (`l1CaputoDiff`): linearity, prefix congruence, affine exactness, inner-product coercivity, Huang–An–Chen norm-Caputo inequality, and the Euclidean $\ell^2$ vector bound.
3. **Complementary discrete kernels** (`l1CompKernelP`, `l1CompKernelG`): Liao–McLean–Zhang / Chen–Huang–Stynes kernels, exact duality, two-sided discrete inversion, forward recurrence for $G_{n,j}$, and sharp pointwise kernel bounds.
4. **Barrier bounds, comparison, and Kopteva stability**: Chebyshev-integral lower bound $\mathcal{D}_N^\beta((t - t_{n_0})^\beta)^j \ge \Gamma(1 + \beta)$, global kernel sum bound, discrete comparison principle, Kopteva stability, and uniform-grid sharpness witnesses.

**Main declarations**

- `NumericalAnalysis.l1Step`, `l1Step_def`, `l1Step_pos`, `l1MeshWeight`, `l1MeshWeight_def`, `l1MeshWeight_eq_integral`, `l1MeshWeight_self`, `l1MeshWeight_pos`, `l1MeshWeight_ge_div_gamma`, `l1MeshWeight_le_div_gamma`, `l1MeshWeight_lt_div_gamma`, `l1MeshWeight_mono`, `l1MeshWeight_strictMono`.
- `NumericalAnalysis.l1CaputoDiff`, `l1CaputoDiff_def`, `l1CaputoDiff_add`, `l1CaputoDiff_smul`, `l1CaputoDiff_sub`, `l1CaputoDiff_neg`, `l1CaputoDiff_const`, `l1CaputoDiff_congr`, `l1CaputoDiff_affine`, `inner_l1CaputoDiff_self_ge`, `l1CaputoDiff_norm_mul_norm_le`, `l1CaputoDiff_sqrt_sum_sq_le`.
- `NumericalAnalysis.l1CompKernelP`, `l1CompKernelP_self`, `l1CompKernelP_rec`, `l1CompKernelP_nonneg`, `l1CompKernelP_pos`, `sum_l1CompKernelP_mul_l1MeshWeight`, `l1CompKernelP_le`, `sum_l1CompKernelP_smul_l1CaputoDiff`, `sum_l1CompKernelP_mul_l1CaputoDiff`, `l1CaputoDiff_l1CompKernelP`, `l1CaputoDiff_sum_l1CompKernelP`.
- `NumericalAnalysis.l1CompKernelG`, `l1CompKernelG_def`, `l1CompKernelG_self`, `mul_l1CompKernelG_eq_l1CompKernelP`, `l1CaputoDiff_sum_l1CompKernelG`, `l1CompKernelG_rec`.
- `NumericalAnalysis.l1CaputoDiff_rpow_ge`, `sum_l1CompKernelP_le`, `le_of_l1CaputoDiff_le`, `kopteva_l1_stability_max`, `kopteva_l1_stability_of_nonneg`, `kopteva_l1_stability`, `kopteva_l1_stability_sub`, `fractionalL1_uniform_half_witness`.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Liao, Li & Zhang 2018](https://doi.org/10.1137/17m1131829), *Sharp Error Estimate of the Nonuniform L1 Formula for Linear Reaction-Subdiffusion Equations*; [Kopteva 2018](https://doi.org/10.1090/mcom/3410), *Error analysis of the L1 method on graded and uniform meshes for a fractional-derivative problem in two and three dimensions*


### Discrete Fractional L1 Gronwall Inequalities and Mittag-Leffler Lower Barriers

`PaperLib.NumericalAnalysis.TimeIntegration.FractionalL1Gronwall` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/FractionalL1Gronwall.lean) · 12 public theorems · 1 definitions · 1,481 lines

Establishes the discrete fractional L1 Gronwall theory for the variable-step L1 Caputo difference operator `l1CaputoDiff` and complementary kernels `l1CompKernelP` and `l1CompKernelG`:

1. **Sharp step-size Gamma–digamma bound and Mittag-Leffler L1 barrier**: uniform step-size estimate $\Gamma(2 - \beta)^{-1/\beta} \le e^{1 - \gamma} < 1585 / 1000$ via log-convexity of $\Gamma$, combined with the Stieltjes spectral representation from `PaperLib.Analysis.SpecialFunctions.MittagLefflerStieltjes` to yield $$\frac{1}{2}\mu E_{\beta, 1}(\mu (t_j - t_{n_0})^\beta) \le \mathcal{D}_N^\beta E_{\beta, 1}(\mu (t - t_{n_0})^\beta)^j.$$
2. **Linear L1 Gronwall inequalities**: `l1_gronwall_linear` and `l1_gronwall_linear_of_step_le`.
3. **Coupled squared L1 Gronwall inequalities**: `l1_gronwall_coupled_sq` and `l1_gronwall_coupled_sq_ratio` for coupled energy-gradient inequalities of the form $\mathcal{D}_N^\beta(u^2 + v^2)^n \le \sum \lambda_{n-k}(u_k + v_k)^2 + (u_n + v_n)g_n$.
4. **Normalized complementary-kernel Gronwall inequalities**: `sum_l1CompKernelG_le`, `l1_gronwall_kernel_P`, and `l1_gronwall_kernel_G`, together with concrete non-vacuity and sharpness witnesses.

**Main declarations**

- `NumericalAnalysis.l1CaputoDiff_mittagLefflerOne_ge`: Mittag-Leffler L1 Caputo lower barrier.
- `NumericalAnalysis.l1_gronwall_linear`, `NumericalAnalysis.l1_gronwall_linear_of_step_le`: discrete linear L1 Gronwall inequalities.
- `NumericalAnalysis.l1_gronwall_coupled_sq`, `NumericalAnalysis.l1_gronwall_coupled_sq_ratio`: coupled squared L1 Gronwall inequalities.
- `NumericalAnalysis.sum_l1CompKernelG_le`, `NumericalAnalysis.l1_gronwall_kernel_P`, `NumericalAnalysis.l1_gronwall_kernel_G`: normalized $G$-kernel sum bound and discrete $P$- and $G$-kernel Gronwall inequalities.
- `NumericalAnalysis.fractionalL1Gronwall_uniform_half_witness`, `NumericalAnalysis.not_l1_gronwall_kernel_G_without_xi_nonneg`, `NumericalAnalysis.not_l1_gronwall_kernel_G_without_psi_nonneg`, `NumericalAnalysis.not_l1_gronwall_kernel_G_zero_base`: concrete non-vacuity and sharpness witnesses.

**Sources**: [Diethelm 2010](https://doi.org/10.1007/978-3-642-14574-2), *The Analysis of Fractional Differential Equations*; [Liao, Li & Zhang 2018](https://doi.org/10.1137/17m1131829), *Sharp Error Estimate of the Nonuniform L1 Formula for Linear Reaction-Subdiffusion Equations*; [Kopteva 2018](https://doi.org/10.1090/mcom/3410), *Error analysis of the L1 method on graded and uniform meshes for a fractional-derivative problem in two and three dimensions*; [Ye, Gao & Ding 2006](https://doi.org/10.1016/j.jmaa.2006.05.061), *A generalized Gronwall inequality and its application to a fractional differential equation*


### General Two-Split Fractional-Step Methods, Order Conditions, and Adjoint Invariance

`PaperLib.NumericalAnalysis.TimeIntegration.FractionalStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/FractionalStep.lean) · 76 public theorems · 17 definitions · 1,093 lines

Compositional `s`-stage two-split fractional-step integrators `M = (α^[1], α^[2])`, adjoint inversion on reversible propagators, Lipschitz flows, strongly continuous operator groups, and matrix exponentials, Baker–Campbell–Hausdorff algebraic order conditions through order `p = 4`, degree-4 Lyndon commutator defects and local error measure `LEM_3`, adjoint invariance of all order conditions and `LEM_3`, and constant-flow consistency / single-slot separation results. All theorems in this module are proved unconditionally under standard Lean axioms.

**Main definitions**

- `NumericalAnalysis.TwoSplitMethod`: an `s`-stage two-split fractional-step method specified by real stage weight vectors `weights1` and `weights2` on `Fin s`.
- `NumericalAnalysis.TwoSplitMethod.adjoint`, `NumericalAnalysis.TwoSplitMethod.IsPalindromic`, `NumericalAnalysis.TwoSplitMethod.subintegrationCount`: time-reversed adjoint method `M*`, palindromic symmetry, and nonzero-weight sub-integration count `f(M)`.
- `NumericalAnalysis.TwoSplitMethod.fractionalStep`, `NumericalAnalysis.TwoSplitMethod.matrixExpStep`: sequential composition of two time-indexed propagators and its linear matrix-exponential specialization.
- `NumericalAnalysis.lieTrotterTwoSplit`, `NumericalAnalysis.strangTwoSplit`: canonical 1-stage Lie–Trotter and 2-stage Strang two-split methods.
- `NumericalAnalysis.TwoSplitMethod.IsSplitOrderOne`, `NumericalAnalysis.TwoSplitMethod.IsOrderOne`, `NumericalAnalysis.TwoSplitMethod.IsOrderTwo`, `NumericalAnalysis.TwoSplitMethod.IsOrderThree`, `NumericalAnalysis.TwoSplitMethod.IsOrderFour`: Baker–Campbell–Hausdorff algebraic order conditions up to order `p = 4`.
- `NumericalAnalysis.TwoSplitMethod.lyndonDefect41`, `NumericalAnalysis.TwoSplitMethod.lyndonDefect42`, `NumericalAnalysis.TwoSplitMethod.lyndonDefect43`, `NumericalAnalysis.TwoSplitMethod.lem3`: degree-4 Lyndon commutator defect functionals `λ_{4,1}, λ_{4,2}, λ_{4,3}` and third-order local error measure `LEM_3`.

**Main results**

- `NumericalAnalysis.TwoSplitMethod.fractionalStep_adjoint_comp_eq_id`, `NumericalAnalysis.TwoSplitMethod.fractionalStep_flowOfLipschitz_adjoint_comp`, `NumericalAnalysis.TwoSplitMethod.fractionalStep_group_adjoint_comp`, `NumericalAnalysis.TwoSplitMethod.matrixExpStep_adjoint_comp_eq_id`: exact adjoint inversion for reversible propagators, Lipschitz vector-field flows, strongly continuous operator groups, and matrix exponentials.
- `NumericalAnalysis.TwoSplitMethod.isOrderThree_alt_iff`, `NumericalAnalysis.TwoSplitMethod.isOrderFour_iff_lem3_eq_zero`: alternative order-3 equivalence under order-1 consistency and characterization of order 4 by `LEM_3 = 0`.
- `NumericalAnalysis.TwoSplitMethod.IsSplitOrderOne.adjoint`, `NumericalAnalysis.TwoSplitMethod.IsOrderTwo.adjoint`, `NumericalAnalysis.TwoSplitMethod.IsOrderThree.adjoint`, `NumericalAnalysis.TwoSplitMethod.IsOrderFour.adjoint`, `NumericalAnalysis.TwoSplitMethod.lyndonDefect41_adjoint`, `NumericalAnalysis.TwoSplitMethod.lyndonDefect42_adjoint`, `NumericalAnalysis.TwoSplitMethod.lyndonDefect43_adjoint`, `NumericalAnalysis.TwoSplitMethod.lem3_adjoint`: adjoint invariance of order properties up to order 4, Lyndon defects, and `LEM_3`.
- `NumericalAnalysis.TwoSplitMethod.isSplitOrderOne_iff_fractionalStep_real`, `NumericalAnalysis.TwoSplitMethod.isSplitOrderOne_mk_butcher_iff`, `NumericalAnalysis.TwoSplitMethod.exists_weights2_sum_one_not_isSplitOrderOne`, `NumericalAnalysis.TwoSplitMethod.exists_weights1_sum_one_not_isSplitOrderOne`, `NumericalAnalysis.lieTrotterTwoSplit_isSplitOrderOne`, `NumericalAnalysis.not_lieTrotterTwoSplit_isOrderTwo`, `NumericalAnalysis.strangTwoSplit_isOrderTwo`: constant-flow exactness characterization, single-slot separation from `ButcherTableau.IsOrderOne`, and canonical scheme orders.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Blanes & Casas 2016](https://doi.org/10.1201/b21563), *A Concise Introduction to Geometric Numerical Integration*; [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Strang 1968](https://doi.org/10.1137/0705041), *On the Construction and Comparison of Difference Schemes*; [Yoshida 1990](https://doi.org/10.1016/0375-9601(90)90092-3), *Construction of higher order symplectic integrators*


### Gauss–Legendre Collocation Runge–Kutta Methods and Petrov–Galerkin Equivalence

`PaperLib.NumericalAnalysis.TimeIntegration.GaussCollocation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GaussCollocation.lean) · 22 public theorems · 1 definitions · 700 lines

The `(M + 1)`-stage Gauss–Legendre collocation Runge–Kutta Butcher tableau `gaussCollocation M` generated by `Quadrature.gaussLegendreUnitNodes M`, its Butcher simplifying assumptions $B(2M + 2)$ and $C(M + 1)$, strict weight positivity, unit weight norm, classical order conditions, and low-order identification with `implicitMidpointTableau`; together with the space-time Petrov–Galerkin weak-form equivalence for linear autonomous evolutions on Banach spaces, a nodal-projection collocation characterization, and concrete `[Nontrivial]` positive and overdetermination witnesses.

**Main declarations**

- `ButcherTableau.gaussCollocation`: the `(M + 1)`-stage Gauss–Legendre collocation Runge–Kutta Butcher tableau `collocation (Quadrature.gaussLegendreUnitNodes M)`, with `gaussCollocation_def`, `gaussCollocation_matrix_apply`, `gaussCollocation_weights_apply`, `gaussCollocation_nodes_apply`, `gaussCollocation_weights_eq_gaussLegendreUnitRule`, `gaussCollocation_weights_pos`, `gaussCollocation_weightNorm`, `gaussCollocation_isNodeConsistent`, `gaussCollocation_hasStageOrder`, `gaussCollocation_hasQuadratureOrder`, `gaussCollocation_isOrderOne`, `gaussCollocation_isOrderTwo`, `gaussCollocation_isOrderThree`, and `gaussCollocation_zero_eq_implicitMidpoint`.
- `ButcherTableau.integral_smul_collocationPoly_eq_evalInterval`, `ButcherTableau.petrovGalerkin_collocationPoly_iff_nodal`, `ButcherTableau.petrovGalerkin_collocationPoly_iff_isStageSolution`, `ButcherTableau.petrovGalerkin_collocationPoly_stageOut_eq`: exact Gauss–Legendre quadrature and Petrov–Galerkin weak-form equivalence on `Polynomial.degreeLE ℝ M` for linear autonomous evolutions `u' = A u` on complete real normed spaces, recovering the `(M + 1)`-stage Gauss–Legendre collocation stage equations and readout.
- `ButcherTableau.isStageSolutionNonauto_collocation_of_nodalProj`, `ButcherTableau.collocationPoly_right_of_nodalProj`: general collocation projection characterization when a `collocationPoly` solves `u' = Π_t (F ∘ u)` via temporal Lagrange nodal projection on injective nodes.
- `ButcherTableau.gaussCollocation_zero_linear_witness`, `ButcherTableau.not_exists_petrovGalerkin_degreeLE_succ_linear`: concrete `[Nontrivial]` positive witness (`M = 0`, `A = id` on `ℝ`) and overdetermination counterexample showing why testing against `Polynomial.degreeLE ℝ (M + 1)` has no solution for `A = id`, `y₀ ≠ 0`, `h ≠ 0`.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [Hairer, Nørsett & Wanner 1993](https://doi.org/10.1007/978-3-540-78862-1), *Solving Ordinary Differential Equations I: Nonstiff Problems*; [Butcher 2016](https://doi.org/10.1002/9781119121534), *Numerical Methods for Ordinary Differential Equations*; [Brugnano, Iavernaro & Trigiante 2012](https://doi.org/10.1137/110856617), *Energy- and Quadratic Invariants-Preserving Integrators Based upon Gauss Collocation Formulae*


### Gauss–Legendre Runge–Kutta Stability, Linear Propagators, and Symplectic Structure

`PaperLib.NumericalAnalysis.TimeIntegration.GaussRungeKutta` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GaussRungeKutta.lean) · 45 public theorems · 3 definitions · 958 lines

Flags: 1 formalization caveat

Algebraic stability of Gauss–Legendre collocation Runge–Kutta tableaus, two-trajectory bilinear invariant conservation for symplectic Runge–Kutta methods, Euclidean spectral norm and condition number bounds for the coupled linear stage system `𝒢_h = I - A ⊗ (h H)` and one-step propagator `Φ = I + (bᵀ ⊗ I) 𝒢_h⁻¹ (1_s ⊗ h H)`, stage-equation realization, symplectic-group membership on Hamiltonian matrices, and non-vacuity and sharpness witnesses, under standard Lean axioms.

**Main declarations**

- `ButcherTableau.gaussCollocation_isAlgebraicallyStable`, `ButcherTableau.IsSymplecticTableau.bilinear_stageOut_eq`: algebraic stability and bilinear conservation (building on `gaussCollocation_isSymplecticTableau` from `SymplecticCollocation`).
- `Matrix.l2_opNorm_replicateRow`, `Matrix.l2_opNorm_replicateRow_fin_one`, `Matrix.l2_opNorm_replicateCol`, `Matrix.l2_opNorm_replicateCol_fin_one`, `Matrix.l2_opNorm_replicateCol_const_one`: exact `ℓ²` operator norms of replicated rows/cols.
- `ButcherTableau.linearStageMatrix`, `ButcherTableau.linearPropagator`, `ButcherTableau.linearStages`: linear stage system, propagator, conditioning, and symplecticity.
- `ButcherTableau.gaussCollocation_zero_linearPropagator_J_witness`, `ButcherTableau.not_forwardEulerTableau_isSymplecticTableau`, `ButcherTableau.forwardEulerTableau_linearPropagator_not_mem_symplecticGroup`: witnesses.

**Sources**: [Hairer, Lubich & Wanner 2002](https://doi.org/10.1007/978-3-662-05018-7), *Geometric Numerical Integration*; [Leimkuhler & Reich 2005](https://doi.org/10.1017/cbo9780511614118), *Simulating Hamiltonian Dynamics*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*


### Gegenbauer-Stabilized Explicit Runge–Kutta Methods (RKG2)

`PaperLib.NumericalAnalysis.TimeIntegration.GegenbauerStabilized` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/NumericalAnalysis/TimeIntegration/GegenbauerStabilized.lean) · 63 public theorems · 15 definitions · 1,127 lines

Algebraic, stability, and order-of-accuracy theory for the second-order explicit Runge–Kutta–Gegenbauer (RKG2) family (O'Sullivan 2019; Skaras–Saxton–Meyer–Aslam 2021) using shifted ultraspherical polynomials $C_s^{(3/2)}(1 + w_1 z)$ of index `3 / 2`.

**Main declarations**

- `NumericalAnalysis.rkg2W1`, `NumericalAnalysis.rkg2B`, `NumericalAnalysis.rkg2A`, `NumericalAnalysis.rkg2Mu`, `NumericalAnalysis.rkg2MuTilde`, `NumericalAnalysis.rkg2Nu`, `NumericalAnalysis.rkg2GammaTilde`, `NumericalAnalysis.rkg2Node`: RKG2 parameters, boundary conventions (`b₀ = b₁ = b₂ = 1 / 15`), and stage abscissas.
- `NumericalAnalysis.rkg2StabilityLimit`, `NumericalAnalysis.rkg2StabilityPoly`, `NumericalAnalysis.rkg2StagePoly`: RKG2 stability interval bound `ℓ_s = (s + 4)(s - 1) / 3` and stability polynomials `R_j(z) = a_j + b_j C_j^{(3/2)}(1 + w_1 z)`.
- `NumericalAnalysis.rkg2StabilityPoly_zero`, `NumericalAnalysis.hasDerivAt_rkg2StabilityPoly_zero`, `NumericalAnalysis.hasDerivAt_deriv_rkg2StabilityPoly_zero`, `NumericalAnalysis.abs_rkg2StabilityPoly_le_one`: second-order polynomial consistency `R_s(0) = R_s'(0) = R_s''(0) = 1` and stability contraction `|R_s(z)| ≤ 1` for `z ∈ [-ℓ_s, 0]` (`s ≥ 2`).
- `NumericalAnalysis.rkg2Stages`, `NumericalAnalysis.rkg2Step`, `NumericalAnalysis.rkg2Stages_linear_eq`, `NumericalAnalysis.rkg2Tableau`, `NumericalAnalysis.rkg2Tableau_isExplicit`, `NumericalAnalysis.rkg2Tableau_isNodeConsistent`, `NumericalAnalysis.rkg2Tableau_isOrderTwo`, `NumericalAnalysis.rkg2Tableau_isOrder_two`, `NumericalAnalysis.rkg2Tableau_explicitStepNonauto_eq_rkg2Step`: three-term RKG2 stage recursion, equivalence with the stability polynomial on linear ODEs, canonical explicit `ButcherTableau s` realization, and proof of classical order 2 (`IsOrder 2`).
- `NumericalAnalysis.rkg2StabilityLimit_two`, `NumericalAnalysis.rkg2_stiff_step_contraction_witness`: concrete `s = 2` and `s = 4` stiffness stability witnesses.

**Sources**: [Hundsdorfer & Verwer 2003](https://doi.org/10.1007/978-3-662-09017-6), *Numerical Solution of Time-Dependent Advection-Diffusion-Reaction Equations*; [Hairer & Wanner 1996](https://doi.org/10.1007/978-3-642-05221-7), *Solving Ordinary Differential Equations II*; [O'Sullivan 2019](https://doi.org/10.1016/j.jcp.2019.03.001), *Runge–Kutta–Gegenbauer explicit methods for advection-diffusion problems*


