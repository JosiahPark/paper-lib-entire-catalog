# Control — PositiveSystem – SectorPositiveReal

Area `PaperLib.Optimization.Control` of DeepMind's PaperLib: 429 modules, 15,741 public theorems, 3,016 definitions. This file is part 5 of 6 (73 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PositiveSystem/Defs` | 51 | Discrete-Time Causal SISO Linear Systems, Convolution Readout, and Positivity |
| `PositiveSystem/DominantPole` | 10 | Constructive Simple Dominant-Pole Positive Realization |
| `PositiveSystem/Hankel` | 47 | Hankel Matrices, Bounded Hankel Operators, and Kronecker's Realization Theorem |
| `PositiveSystem/ModalDominantPole` | 13 | Modal Dominant-Pole Positive Realizations and Boundary-Spectrum Obstructions |
| `PositiveSystem/Rationality` | 53 | Rational Generating Series, Spectral Decay, Dominant Poles, and Finite-Hankel-Rank Kernels |
| `ProjectedLaSalle` | 21 | Carathéodory Projected Dynamical Systems, EVI, and Projected LaSalle Invariance |
| `ProjectedWellPosedness` | 37 | Global Existence, Uniqueness, and Hyperrectangle Projection for Projected Flows |
| `PurifiedOutputConvexity` | 13 | Purified-Output GainNorm, Joint Lipschitz Regularity, and Strong Convexity |
| `PurifiedOutputCost` | 43 | Purified-Output LQG Cost Functional and Probabilistic $L^2$ Expectation Bridge |
| `PurifiedOutputEnvelope` | 28 | Purified-Output Minimax Envelope, Reduced Gain Sets, and Danskin Smoothness |
| `QParameterization` | 69 | Finite-Horizon Output-Feedback Q-Parameterization and Block-Causal Matrix Algebra |
| `QuadraticBolza` | 14 | Control-Affine Quadratic Bolza Optimal Control on Box Constraints |
| `QuadraticForm` | 86 | Bivariate Laurent Quadratic Differential Forms |
| `QuadraticHjbPde` | 23 | Control-Affine Quadratic Hamilton–Jacobi–Bellman Equations and Pontryagin Bridge |
| `QuotientTransversality` | 13 | Quotient Transversality and Singularity Obstructions in Surgical Eigenstructure Assignment |
| `RadialSubdiffExtension` | 23 | Radial Perspective Slopes, Suslin Selection, and McShane–Whitney Extension |
| `RationalTransferMatrix/Eval` | 69 | Complex and Infinite-Frequency Evaluation of Proper Transfer Matrices |
| `RationalTransferMatrix/FeedbackHomotopy` | 29 | Feedback Interconnections and Homotopy Stability Continuation in $\mathcal{RH}_\infty$ |
| `RationalTransferMatrix/Proper` | 69 | Proper Rational Transfer Matrices and the Stable Subalgebra $\mathcal{RH}_\infty$ |
| `Reachability/BoundaryInvariance` | 8 | Boundary Invariance, Minimum-Time Reachability, and Analytic Switching |
| `Reachability/LinearSet` | 44 | Continuous-Time LTI Reachable Sets, Bang-Bang Control, and Reachability Gramians |
| `ReachabilityGame` | 27 | Zero-Sum Reachability Games, Support Functions, and Ellipsoidal Bounds |
| `ReachabilityQVI` | 30 | State-Constrained Reachability Value Functions and Obstacle HJB–QVI Existence |
| `ReachabilityQVIUniqueness` | 4 | Global Viscosity Uniqueness for the Obstacle HJB–QVI via Hybrid QVI Reduction |
| `RecedingHorizon` | 72 | Sampled-Data Receding-Horizon Optimal Control and Control-Lyapunov Dissipation |
| `RecurrentEquilibriumNet/Basic` | 49 | Recurrent Equilibrium Networks and Equilibrium-Layer Well-Posedness |
| `RecurrentEquilibriumNet/DirectParameterization` | 50 | Unconstrained Direct Parameterization of Acyclic RENs |
| `RecurrentEquilibriumNet/DissipationIQC` | 23 | Incremental $(Q, S, R)$-IQCs, REN Dissipation LMIs, and Feedback Contraction |
| `RecurrentEquilibriumNet/Smoothness` | 15 | $C^\infty$-Smoothness of the Direct Acyclic REN Parameterization |
| `RecursiveLeastSquares` | 17 | Weighted Recursive Least Squares and Exact Quadratic Minimization |
| `RegularPerturbation/Sensitivity` | 37 | Regular Perturbation and First-Order Sensitivity for Weakly-Controlled ODEs |
| `RegularizedControl/SecantBarrier` | 48 | Secant Interior Penalty Barriers and Multiplier Asymptotics |
| `RegularizedControl/Smoothing` | 61 | $L^2$-Norm Regularization of Sign, Bang-Bang, and Positive-Part Switches |
| `RegularizedControl/SphericalCap` | 63 | Closed-Form Linear Minimization over Spherical Caps |
| `RelativeFrame` | 60 | LVLH Rotating Frame, ECI–Hill Transformations, and Hill–Clohessy–Wiltshire Dynamics |
| `Representation` | 81 | Discrete-Time Behavioral Representations and Laurent Shift Operators |
| `Riccati/BandedInverseDecay` | 58 | Graph-Block-Banded Matrices, Spatial Exponential Decay, and Banded Neumann Inverses |
| `Riccati/Basic` | 33 | Discrete-Time Riccati Operator, Completion of Squares, and Loewner Monotonicity |
| `Riccati/BoundedRealParseval` | 8 | Discrete-Time Transfer Matrices, Unit-Circle Resolvent Invertibility, and Parseval Bounds |
| `Riccati/ComplexBoundedReal` | 5 | Complex Bounded Real KYP Lemma, Kronecker Lifting, and Boundary Sharpness |
| `Riccati/ContinuousAlgebraic` | 70 | Continuous-Time Algebraic Riccati Equations, State-Dependent Sensitivity, and Saturating Penalties |
| `Riccati/ContinuousExistence` | 35 | Continuous-Time Stabilizability, Lyapunov Positivity, and Kleinman–Newton CARE Existence |
| `Riccati/ContinuousFiniteHorizon` | 67 | Continuous-Time Matrix Differential Riccati Equations and Finite-Horizon LQR |
| `Riccati/ContinuousFiniteHorizonExt` | 19 | Finite-Horizon Continuous-Time LQR and Backward Differential Riccati Equations |
| `Riccati/ContinuousPBH` | 8 | Real Popov–Belevitch–Hautus Criteria for Continuous-Time Detectability and Stabilizability |
| `Riccati/ContinuousSolution` | 29 | Canonical Continuous-Time Algebraic Riccati Solution, Lyapunov Integral, and Cross-Term Reduction |
| `Riccati/Convergence` | 17 | Exponential Convergence of Riccati Iteration and Time-Varying Schur Linear Recursions |
| `Riccati/CrossCovariance` | 37 | Cross-Covariance Filtering DARE, LQR Duality, and Arbitrary-PSD Convergence |
| `Riccati/CrossTerm` | 40 | Cross-Term Continuous Algebraic Riccati Equations, Block Positivity, and LMI Duality |
| `Riccati/CrossTermConvergence` | 50 | Global DARE Value-Iteration Convergence, Kalman Duality, and Cross-Term Reduction |
| `Riccati/DiscreteBoundedReal` | 5 | Real Discrete-Time Bounded Real Riccati Fixed-Point and KYP Lemma |
| `Riccati/Doubling` | 93 | Hermitian Slab Quadratic Forms, Schur-Complement Riccati Doubling, and Cayley Midpoint Slabs |
| `Riccati/FiniteHorizon` | 11 | Finite-Horizon LQR Dynamic Programming |
| `Riccati/GameRiccati` | 18 | Game-Theoretic Discrete-Time Riccati Operators and KYP Block Matrices |
| `Riccati/HamiltonianShooting` | 72 | Hamiltonian Shooting, Two-Point Boundary Matrices, and Riccati–Lyapunov Decoupling |
| `Riccati/InfiniteHorizon` | 20 | Infinite-Horizon Stabilizing DARE Theory, Controllable Stabilizability, and `Fin 2` Witnesses |
| `Riccati/Kleinman` | 56 | Continuous-Time Stabilizability, Detectability, and Kleinman Iteration |
| `Riccati/PeriodicMonodromy` | 18 | Periodic PDARE Monotonicity, Monodromy Stability, and Discounted LQR Optimality |
| `Riccati/PeriodicParametric` | 21 | Periodic Parametric Discrete-Time Algebraic Riccati Equations |
| `Riccati/Perturbation` | 32 | Symmetric Spectral Extremal Bridges, Weighted Operator Norms, and Riccati Perturbation Theory |
| `Riccati/PolicyIteration` | 17 | Discrete-Time Riccati Policy Iteration |
| `Riccati/RealPBH` | 11 | Open Cones, Similarity Invariance, and Real PBH Detectability/Stabilizability |
| `Riccati/SpatialDecay` | 9 | Spatial Exponential Decay for Discrete-Time Algebraic Riccati Equations |
| `Riccati/StateDependent` | 20 | State-Dependent Algebraic Riccati Equations, Smooth Parameter Dependence, and SDRE Stability |
| `Riccati/TimeVarying` | 73 | Finite-Horizon Time-Varying LQR with Cross-Terms and Matrix Trajectories |
| `RobustInvariantSet` | 70 | Continuous-Time Admissible Sets, Maximal Robust Positively Invariant Sets, and Barrier Conditions |
| `RobustOutputSet` | 35 | Maximal Output Admissible Sets, Finite Determination, and Schur Stability Algebra |
| `RolloutSensitivity` | 35 | Parameterized State Rollout Sensitivity and Recursive Fréchet Chain Rules |
| `SampledDataLQ/Discretization` | 43 | Sampled-Data Linear-Quadratic Integral Discretization |
| `SampledDataLQ/VanLoan` | 43 | Van Loan Block-Triangular Matrix Exponentials and Sampled Process Noise Gramians |
| `SchurLMI` | 15 | 2×2 Block Schur Complements, Linearizing LMI Bounds, and Quadratic Lyapunov Decay |
| `SecondOrderLinearization` | 95 | Pointwise Second-Order Linearization and Local Quadratic Fixed-Point Convergence |
| `SectorPositiveReal` | 38 | Strict Positive Realness and Sector Kalman–Yakubovich–Popov Bridge |

### Discrete-Time Causal SISO Linear Systems, Convolution Readout, and Positivity

`PaperLib.Optimization.Control.PositiveSystem.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/PositiveSystem/Defs.lean) · 51 public theorems · 14 definitions · 745 lines

Foundational definitions and characterizations for discrete-time causal single-input single-output (SISO) linear time-invariant systems, their causal $\ell^1(\mathbb{N})$-to-$\mathbb{R}$ convolution readout operators on bounded bi-infinite inputs, external positivity, and internal positivity:

1. **Discrete-time causal SISO linear systems (`PositiveSystem.LinearStateSpace`)**: state-space realizations $(A, b, c, d)$ of positive state dimension $n > 0$, recursive state trajectories `LinearStateSpace.stateSeq`, output trajectories `LinearStateSpace.outputSeq`, impulse response sequences `LinearStateSpace.impulseResponse`, discrete variation-of-constants `LinearStateSpace.stateSeq_eq_pow_add_sum`, and zero-state causal convolution `LinearStateSpace.outputSeq_zero_state_eq_conv`.
2. **Bounded bi-infinite inputs & causal readout (`PositiveSystem.causalReadout`)**: amplitude-bounded signals `PositiveSystem.IsBoundedInput`, causal convolution series `PositiveSystem.causalReadoutSeq`, summability on $\ell^1(\mathbb{N})$ (`PositiveSystem.summable_causalReadout`), continuous linear readout functionals `PositiveSystem.causalReadout`, and finite-sum truncation for inputs vanishing before a threshold (`PositiveSystem.causalReadoutSeq_eq_sum_of_vanishes_before`).
3. **External positivity (`PositiveSystem.IsExternallyPositive`)**: preservation of past nonnegativity under causal convolution, and its characterization on $\ell^1(\mathbb{N})$ by coordinatewise nonnegativity (`PositiveSystem.isExternallyPositive_iff_nonneg`).
4. **Internal positivity (`PositiveSystem.IsInternallyPositive`)**: state-and-output nonnegativity `PositiveSystem.IsPositiveRealization`, entrywise nonnegativity `PositiveSystem.IsEntrywiseNonneg`, the equivalence `PositiveSystem.isPositiveRealization_iff_entrywiseNonneg`, entrywise-nonnegative realization characterization `PositiveSystem.isInternallyPositive_iff_exists_entrywiseNonneg`, coordinatewise nonnegativity `PositiveSystem.IsInternallyPositive.nonneg`, and inclusion into external positivity `PositiveSystem.IsInternallyPositive.isExternallyPositive`.
5. **Concrete `Fin 2` witnesses**: a non-diagonal two-dimensional positive realization with $\ell^1$ impulse response, a non-positive realization sharing the same internally positive impulse response, and a sign-changing two-dimensional realization failing both positivity notions.

**Main declarations**

- `PositiveSystem.LinearStateSpace`, `PositiveSystem.LinearStateSpace.stateSeq`, `PositiveSystem.LinearStateSpace.outputSeq`, `PositiveSystem.LinearStateSpace.impulseResponse`, `PositiveSystem.LinearStateSpace.stateSeq_eq_pow_add_sum`, `PositiveSystem.LinearStateSpace.outputSeq_zero_state_eq_conv`.
- `PositiveSystem.IsBoundedInput`, `PositiveSystem.IsBoundedInput.abs_le`, `PositiveSystem.causalReadoutSeq`, `PositiveSystem.summable_causalReadout`, `PositiveSystem.causalReadout`, `PositiveSystem.causalReadout_apply`, `PositiveSystem.causalReadoutSeq_eq_sum_of_vanishes_before`, `PositiveSystem.causalReadoutSeq_eq_sum_of_vanishes_before_of_le`, `PositiveSystem.causalReadoutSeq_nat_eq_sum`, `PositiveSystem.causalReadoutSeq_impulseResponse_eq_outputSeq`.
- `PositiveSystem.IsExternallyPositive`, `PositiveSystem.isExternallyPositive_iff_nonneg`.
- `PositiveSystem.IsPositiveRealization`, `PositiveSystem.IsEntrywiseNonneg`, `PositiveSystem.isPositiveRealization_iff_entrywiseNonneg`, `PositiveSystem.IsInternallyPositive`, `PositiveSystem.isInternallyPositive_iff_exists_entrywiseNonneg`, `PositiveSystem.IsInternallyPositive.nonneg`, `PositiveSystem.IsInternallyPositive.mem_l1`, `PositiveSystem.IsInternallyPositive.isExternallyPositive`.
- `PositiveSystem.posWitnessFin2`, `PositiveSystem.nonposRealizationWitnessFin2`, `PositiveSystem.negImpulseWitnessFin2`, `PositiveSystem.exists_fin2_positive_and_nonpositive_witnesses`.

**Literature-linked results**

- *theorem, close match* — Establishes 2D separating witnesses distinguishing internally positive realizations, non-positive realizations of positive impulse responses, and non-positive systems. (5 declarations; Farina & Rinaldi 2000; Berman & Plemmons 1994)

**Sources**: [Farina & Rinaldi 2000](https://doi.org/10.1002/9781118033029), *Positive Linear Systems: Theory and Applications*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Ohta, Maeda & Kodama 1984](https://doi.org/10.1137/0322013), *Reachability, Observability, and Realizability of Continuous-Time Positive Systems*


### Constructive Simple Dominant-Pole Positive Realization

`PaperLib.Optimization.Control.PositiveSystem.DominantPole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/PositiveSystem/DominantPole.lean) · 10 public theorems · 10 definitions · 860 lines

This module establishes conic closure, finite-prefix shift grafting, finite-impulse-response (FIR) internal positivity, and Farina and Rinaldi's constructive invariant cross-polytope cone positive realization theorem for discrete-time causal single-input single-output (SISO) linear systems with a strictly dominant simple real pole:

1. **Conic closure, finite-prefix shift grafting, and FIR internal positivity**: `PositiveSystem.IsInternallyPositive.zero`, `PositiveSystem.IsInternallyPositive.smul`, `PositiveSystem.IsInternallyPositive.add`, `PositiveSystem.IsInternallyPositive.sum`, finite-type index realization `PositiveSystem.isInternallyPositive_of_fintype_realization`, arbitrary delay / finite-prefix grafting `PositiveSystem.isInternallyPositive_of_shift`, and characterization of finitely supported (FIR) internal positivity by coordinatewise nonnegativity (`PositiveSystem.isInternallyPositive_of_eventually_zero`, `PositiveSystem.isInternallyPositive_iff_nonneg_of_eventually_zero`).
2. **Constructive cross-polytope cone positive realization for simple dominant-pole systems**: explicit invariant polyhedral cone construction on multi-step cross-polytope generators proving `PositiveSystem.isInternallyPositive_of_dominantPole_realization` for strictly dominant simple poles, together with a concrete sign-changing-subdominant witness (`PositiveSystem.subdominantAltImpulse`, `PositiveSystem.isInternallyPositive_subdominantAltImpulse`).

**Main declarations**

- `PositiveSystem.isInternallyPositive_of_fintype_realization`, `PositiveSystem.IsInternallyPositive.zero`, `PositiveSystem.IsInternallyPositive.smul`, `PositiveSystem.IsInternallyPositive.add`, `PositiveSystem.IsInternallyPositive.sum`, `PositiveSystem.isInternallyPositive_of_shift`, `PositiveSystem.isInternallyPositive_of_eventually_zero`, `PositiveSystem.isInternallyPositive_iff_nonneg_of_eventually_zero`.
- `PositiveSystem.isInternallyPositive_of_dominantPole_realization`, `PositiveSystem.subdominantAltImpulse`, `PositiveSystem.isInternallyPositive_subdominantAltImpulse`.

**Literature-linked results**

- *theorem, close match* — Proves convex-cone and shift-grafting closure of internal positivity and constructs an invariant-cone positive realization for any externally positive system with a strictly dominant simple real pole. (5 declarations; Farina & Rinaldi 2000; Ohta, Maeda & Kodama 1984; Berman & Plemmons 1994)

**Sources**: [Farina & Rinaldi 2000](https://doi.org/10.1002/9781118033029), *Positive Linear Systems: Theory and Applications*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Ohta, Maeda & Kodama 1984](https://doi.org/10.1137/0322013), *Reachability, Observability, and Realizability of Continuous-Time Positive Systems*


### Hankel Matrices, Bounded Hankel Operators, and Kronecker's Realization Theorem

`PaperLib.Optimization.Control.PositiveSystem.Hankel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/PositiveSystem/Hankel.lean) · 47 public theorems · 13 definitions · 1,176 lines

Infinite and truncated Hankel matrices, bounded $\ell^\infty(\mathbb{N}) \to \ell^\infty(\mathbb{N})$ Hankel operators on $\ell^1(\mathbb{N})$ symbols, controllability and observability bridges for discrete-time SISO linear systems, and Kronecker's minimal realization theorem:

1. **Hankel matrices, ranks, and column-space characterization**: infinite and finite-truncation Hankel matrices `PositiveSystem.hankelMatrix`, `PositiveSystem.truncHankelMatrix`, shifted Hankel matrices `PositiveSystem.shiftedHankelMatrix`, `PositiveSystem.truncShiftedHankelMatrix`, Hankel and shifted Hankel ranks `PositiveSystem.hankelRank`, `PositiveSystem.shiftedHankelRank`, finite Hankel rank `PositiveSystem.HasFiniteHankelRank`, uniform truncation rank boundedness `PositiveSystem.hasFiniteHankelRank_iff_bddAbove`, shift rank inequalities `PositiveSystem.shiftedHankelRank_le_hankelRank` and `PositiveSystem.hankelRank_le_shiftedHankelRank_add_one`, shift invariance `PositiveSystem.hasFiniteHankelRank_iff_shifted`, `PositiveSystem.hasFiniteHankelRank_shift`, `PositiveSystem.hasFiniteHankelRank_add_right`, and finite-dimensional column-span equivalence `PositiveSystem.hasFiniteHankelRank_iff_finite_columnSpan`.
2. **Controllability, observability, minimality, and matrix bridges**: SISO controllability `PositiveSystem.IsControllable`, observability `PositiveSystem.IsObservable`, minimality `PositiveSystem.IsMinimal`, canonical equivalences `PositiveSystem.isControllable_iff_matrix` and `PositiveSystem.isObservable_iff_matrix` with `Matrix.IsControllable` and `Matrix.IsObservable`, and finite-horizon Cayley–Hamilton criteria `PositiveSystem.isControllable_iff_span_fin` and `PositiveSystem.isObservable_iff_forall_lt`.
3. **Kronecker's minimal realization theorem and linear recurrences**: realization rank bound `PositiveSystem.shiftedHankelRank_realization_le`, finiteness of realizable impulse responses `PositiveSystem.hasFiniteHankelRank_of_realization`, Kronecker's minimal realization existence and state-dimension optimality `PositiveSystem.exists_minimal_realization_of_hasFiniteHankelRank`, realizability equivalence `PositiveSystem.hasFiniteHankelRank_iff_exists_realization`, constant-coefficient linear recurrence equivalence `PositiveSystem.hasFiniteHankelRank_iff_exists_recurrence`, and internal positivity inclusion `PositiveSystem.IsInternallyPositive.hasFiniteHankelRank`.
4. **Bounded $\ell^\infty(\mathbb{N}) \to \ell^\infty(\mathbb{N})$ Hankel operator**: for `g : lp (fun _ : ℕ ↦ ℝ) 1`, the continuous linear Hankel operator `PositiveSystem.hankelCLM g`, norm bound `PositiveSystem.norm_hankelCLM_le`, linearity in the symbol $g$, evaluation on basis pulses `PositiveSystem.hankelCLM_single`, and operator-range finite-dimensionality equivalence `PositiveSystem.hasFiniteHankelRank_iff_finiteDimensional_range_hankelCLM`.

**Main declarations**

- `PositiveSystem.hankelMatrix`, `PositiveSystem.truncHankelMatrix`, `PositiveSystem.shiftedHankelMatrix`, `PositiveSystem.truncShiftedHankelMatrix`, `PositiveSystem.hankelRank`, `PositiveSystem.shiftedHankelRank`, `PositiveSystem.HasFiniteHankelRank`, `PositiveSystem.hasFiniteHankelRank_iff_bddAbove`, `PositiveSystem.shiftedHankelRank_le_hankelRank`, `PositiveSystem.hankelRank_le_shiftedHankelRank_add_one`, `PositiveSystem.hasFiniteHankelRank_iff_shifted`, `PositiveSystem.hasFiniteHankelRank_shift`, `PositiveSystem.hasFiniteHankelRank_add_right`, `PositiveSystem.hasFiniteHankelRank_iff_finite_columnSpan`.
- `PositiveSystem.IsControllable`, `PositiveSystem.IsObservable`, `PositiveSystem.IsMinimal`, `PositiveSystem.reachableSubmodule_eq_span`, `PositiveSystem.isControllable_iff_matrix`, `PositiveSystem.isObservable_iff_matrix`, `PositiveSystem.isControllable_iff_span_fin`, `PositiveSystem.isObservable_iff_forall_lt`.
- `PositiveSystem.shiftedHankelRank_realization_le`, `PositiveSystem.hasFiniteHankelRank_of_realization`, `PositiveSystem.exists_minimal_realization_of_hasFiniteHankelRank`, `PositiveSystem.hasFiniteHankelRank_iff_exists_realization`, `PositiveSystem.hasFiniteHankelRank_iff_exists_recurrence`, `PositiveSystem.IsInternallyPositive.hasFiniteHankelRank`.
- `PositiveSystem.summable_hankel_mul`, `PositiveSystem.hankelCLM`, `PositiveSystem.hankelCLM_def`, `PositiveSystem.hankelCLM_apply_coe`, `PositiveSystem.norm_hankelCLM_le`, `PositiveSystem.hankelCLM_zero`, `PositiveSystem.hankelCLM_add`, `PositiveSystem.hankelCLM_smul`, `PositiveSystem.hankelCLM_neg`, `PositiveSystem.hankelCLM_sub`, `PositiveSystem.hankelCLM_single`, `PositiveSystem.hasFiniteHankelRank_iff_finiteDimensional_range_hankelCLM`.

**Literature-linked results**

- *theorem, exact match* — Proves Kronecker's minimal realization theorem equating finite Hankel rank, existence of a finite-dimensional minimal state-space realization, linear recurrence, and finite-rank Hankel operator. (5 declarations; Kalman 1963; Peller 2003; Fazel, Pong, Sun & Tseng 2013)

**Sources**: [Peller 2003](https://doi.org/10.1007/978-0-387-21681-2), *Hankel Operators and Their Applications*; [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Farina & Rinaldi 2000](https://doi.org/10.1002/9781118033029), *Positive Linear Systems: Theory and Applications*; [Kalman 1963](https://doi.org/10.1137/0301010), *Mathematical Description of Linear Dynamical Systems*; [Fazel, Pong, Sun & Tseng 2013](https://doi.org/10.1137/110853996), *Hankel Matrix Rank Minimization with Applications to System Identification and Realization*


### Modal Dominant-Pole Positive Realizations and Boundary-Spectrum Obstructions

`PaperLib.Optimization.Control.PositiveSystem.ModalDominantPole` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/PositiveSystem/ModalDominantPole.lean) · 13 public theorems · 2 definitions · 1,432 lines

This module extends discrete-time dominant-pole positive realization theory to higher-multiplicity real poles and cyclotomic families of simple poles of equal modulus, and establishes the Karlin–Wielandt peripheral-eigenvector rationality obstruction separating internal positivity from external positivity among rational $\ell^1(\mathbb{N})$ impulse responses:

1. **Binomial modes and higher-multiplicity real dominant poles**: upper-bidiagonal Jordan block realization of binomial geometric modes $t \mapsto \binom{t}{m} \rho^t$ (`PositiveSystem.isInternallyPositive_choose_mul_pow`) and Gregory–Newton forward-difference tail decomposition proving internal positivity for higher-multiplicity dominant real poles $P(t) \rho^t + h_t$ with positive leading coefficient (`PositiveSystem.isInternallyPositive_of_polyDominantPole`).
2. **Block-cyclic upsampling and cyclotomic multiple simple dominant poles**: phase-shifted upsampling closure (`PositiveSystem.isInternallyPositive_upsample`) and $n$-fold decimation proving internal positivity when the dominant spectral contribution satisfies $f(t + n) = \rho^n f(t)$ with $f(r) > 0$ for all $0 \le r < n$ (`PositiveSystem.isInternallyPositive_of_cyclicDominantPole`).
3. **Karlin–Wielandt peripheral rationality and irrational-cosine non-realizability**: root-of-unity constraint $\mu^k = 1$ ($1 \le k \le m$) for unit-modulus eigenvalues of entrywise nonnegative power-bounded matrices (`PositiveSystem.exists_pow_eq_one_of_nonneg_powerBounded_eigenvector`), the damped irrational- frequency cosine impulse response `PositiveSystem.irrationalCosineImpulse` which belongs to $\ell^1(\mathbb{N})$, is externally positive, and has finite Hankel rank yet fails internal positivity (`PositiveSystem.not_isInternallyPositive_irrationalCosine`), and strictness of the inclusion of internally positive systems inside externally positive finite-Hankel-rank systems (`PositiveSystem.exists_hasFiniteHankelRank_externallyPositive_not_internallyPositive`).

**Main declarations**

- `PositiveSystem.isInternallyPositive_choose_mul_pow`, `PositiveSystem.isInternallyPositive_of_polyDominantPole`.
- `PositiveSystem.isInternallyPositive_upsample`, `PositiveSystem.isInternallyPositive_of_cyclicDominantPole`.
- `PositiveSystem.exists_pow_eq_one_of_nonneg_powerBounded_eigenvector`, `PositiveSystem.irrationalCosineImpulse`, `PositiveSystem.irrationalCosineImpulse_def`, `PositiveSystem.irrationalCosineImpulse_apply`, `PositiveSystem.irrationalCosineImpulse_nonneg`, `PositiveSystem.memℓp_irrationalCosineImpulse`, `PositiveSystem.isExternallyPositive_irrationalCosineImpulse`, `PositiveSystem.hasFiniteHankelRank_irrationalCosineImpulse`, `PositiveSystem.not_isInternallyPositive_irrationalCosine`, `PositiveSystem.exists_hasFiniteHankelRank_externallyPositive_not_internallyPositive`.

**Literature-linked results**

- *theorem, close match* — Proves internal positivity for higher-multiplicity real and cyclotomic dominant poles, establishes the Perron-Frobenius root-of-unity constraint on peripheral poles, and proves the irrational-cosine counterexample. (6 declarations; Farina & Rinaldi 2000; Berman & Plemmons 1994; Ohta, Maeda & Kodama 1984)

**Sources**: [Farina & Rinaldi 2000](https://doi.org/10.1002/9781118033029), *Positive Linear Systems: Theory and Applications*; [Berman & Plemmons 1994](https://doi.org/10.1137/1.9781611971262), *Nonnegative Matrices in the Mathematical Sciences*; [Ohta, Maeda & Kodama 1984](https://doi.org/10.1137/0322013), *Reachability, Observability, and Realizability of Continuous-Time Positive Systems*


### Rational Generating Series, Spectral Decay, Dominant Poles, and Finite-Hankel-Rank Kernels

`PaperLib.Optimization.Control.PositiveSystem.Rationality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/PositiveSystem/Rationality.lean) · 53 public theorems · 7 definitions · 1,350 lines

Formalization of Kronecker's rationality equivalence for formal generating series, minimal realization spectral-radius decay transfer, simple dominant-pole positive realization criteria and $\ell^p$ density in the cone of internally positive systems, nilpotent minimal-realization characterizations of finite-impulse-response (FIR) sequences, and finite-Hankel-rank Mercer sequence kernels:

1. **Formal generating series and Kronecker rationality (`PositiveSystem.generatingSeries`, `PositiveSystem.IsRationalGeneratingSeries`)**: formal power series $\Phi_g(X) = \sum_{t=0}^\infty g_t X^t \in \mathbb{R}[[X]]$, rational and strictly proper rational generating series, Kronecker's equivalence `PositiveSystem.hasFiniteHankelRank_iff_isRationalGeneratingSeries`, and vector-space, geometric, and finite-support closure of `PositiveSystem.HasFiniteHankelRank`.
2. **Minimal realization spectral decay, dominant-pole positivity, and $\ell^p$ density**: observability/controllability decay transfer `PositiveSystem.tendsto_smul_pow_of_isMinimal_of_tendsto` and strict contraction `PositiveSystem.tendsto_pow_div_of_isMinimal_of_tendsto`, uniform exponential decay of summable finite-Hankel-rank sequences `PositiveSystem.exists_exponential_bound_of_hasFiniteHankelRank_of_memℓp`, the asymptotic simple dominant-pole criterion `PositiveSystem.isInternallyPositive_of_hasFiniteHankelRank_tendsto_div`, and $\ell^p(\mathbb{N})$ density ($1 \le p \le \infty$) of simple dominant-pole systems inside `PositiveSystem.IsInternallyPositive` (`PositiveSystem.exists_dominantPole_approx_of_isInternallyPositive`).
3. **Zero spectral radius and nilpotent minimal realizations**: nilpotency from arbitrary-rate geometric decay (`PositiveSystem.isNilpotent_of_tendsto_div_all_pos`, `PositiveSystem.isNilpotent_iff_tendsto_div_all_pos`), minimal-realization nilpotency equivalence for FIR sequences (`PositiveSystem.eventually_zero_iff_isNilpotent_minimal`, `PositiveSystem.eventually_zero_iff_pow_eq_zero_minimal`), and super-exponential decay characterization `PositiveSystem.eventually_zero_iff_tendsto_div_all_pos_of_hasFiniteHankelRank`.
4. **Finite-Hankel-rank Mercer sequence kernels (`RKHS.IsFiniteHankelRankKernel`)**: Mercer kernels whose sections all have finite Hankel rank, finitely supported kernels `RKHS.IsFinitelySupportedKernel`, and verification that the Tuned/Correlated (`RKHS.tcKernel`), Diagonal/Correlated (`RKHS.dcKernel`), and second-order Stable Spline (`RKHS.ssKernel`) kernels are finite-Hankel-rank Mercer kernels.

**Main declarations**

- `PositiveSystem.generatingSeries`, `PositiveSystem.coeff_generatingSeries`, `PositiveSystem.IsRationalGeneratingSeries`, `PositiveSystem.isRationalGeneratingSeries_iff_ne_zero`, `PositiveSystem.IsStrictlyProperRationalSeries`, `PositiveSystem.isStrictlyProperRationalSeries_iff`, `PositiveSystem.hasFiniteHankelRank_iff_isRationalGeneratingSeries`.
- `PositiveSystem.HasFiniteHankelRank.zero`, `PositiveSystem.HasFiniteHankelRank.smul`, `PositiveSystem.HasFiniteHankelRank.add`, `PositiveSystem.HasFiniteHankelRank.neg`, `PositiveSystem.HasFiniteHankelRank.sub`, `PositiveSystem.HasFiniteHankelRank.sum`, `PositiveSystem.hasFiniteHankelRank_pow`, `PositiveSystem.hasFiniteHankelRank_of_eventually_zero`.
- `PositiveSystem.tendsto_smul_pow_of_isMinimal_of_tendsto`, `PositiveSystem.tendsto_pow_div_of_isMinimal_of_tendsto`, `PositiveSystem.tendsto_pow_div_of_isMinimal_of_tendsto_zpow`, `PositiveSystem.exists_exponential_bound_of_hasFiniteHankelRank_of_memℓp`, `PositiveSystem.isInternallyPositive_of_hasFiniteHankelRank_tendsto_div`, `PositiveSystem.rpow_add_one_sub_rpow_le_one`, `PositiveSystem.exists_dominantPole_approx_of_isInternallyPositive`.
- `PositiveSystem.isNilpotent_of_tendsto_div_all_pos`, `PositiveSystem.isNilpotent_iff_tendsto_div_all_pos`, `PositiveSystem.eventually_zero_iff_pow_eq_zero_minimal`, `PositiveSystem.eventually_zero_iff_isNilpotent_minimal`, `PositiveSystem.eventually_zero_iff_tendsto_div_all_pos_of_hasFiniteHankelRank`.
- `RKHS.IsFiniteHankelRankKernel`, `RKHS.hasFiniteHankelRank_seqKerFun`, `RKHS.IsFinitelySupportedKernel`, `RKHS.isFiniteHankelRankKernel_of_isFinitelySupported`, `RKHS.isStableKernel_of_isFinitelySupported`, `RKHS.isFiniteHankelRankKernel_tcKernel`, `RKHS.isFiniteHankelRankKernel_dcKernel`, `RKHS.isFiniteHankelRankKernel_ssKernel`.

**Literature-linked results**

- *theorem, close match* — Proves finite Hankel rank of the tuned-correlated (TC), diagonal-correlated (DC), and stable-spline (SS) system-identification kernels, with non-finitely-supported witnesses. (5 declarations; Chen, Ohlsson & Ljung 2012; Peller 2003; Fazel, Pong, Sun & Tseng 2013)

**Sources**: [Farina & Rinaldi 2000](https://doi.org/10.1002/9781118033029), *Positive Linear Systems: Theory and Applications*; [Peller 2003](https://doi.org/10.1007/978-0-387-21681-2), *Hankel Operators and Their Applications*; [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Chen, Ohlsson & Ljung 2012](https://doi.org/10.1016/j.automatica.2012.05.026), *On the estimation of transfer functions, regularizations and Gaussian processes-Revisited*; [Fazel, Pong, Sun & Tseng 2013](https://doi.org/10.1137/110853996), *Hankel Matrix Rank Minimization with Applications to System Identification and Realization*


### Carathéodory Projected Dynamical Systems, EVI, and Projected LaSalle Invariance

`PaperLib.Optimization.Control.ProjectedLaSalle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/ProjectedLaSalle.lean) · 21 public theorems · 1 definitions · 946 lines

Unconditional Carathéodory projected dynamical systems theory on closed convex subsets `P` of real Hilbert spaces, built on `PaperLib.Optimization.vectorFieldProj`, `ODE.IsAbsolutelyContinuousOn`, `ODE.isConservativeField_of_hasGradientAt`, `ODE.inner_eq_zero_of_mem_normalCone_of_hasDerivAt`, and `Dynamics.exists_shiftedLimitCurve_of_isCompact_of_lipschitz`.

**Main declarations**

- **Carathéodory solutions**: `PaperLib.Optimization.IsProjectedFlowSol`, `PaperLib.Optimization.isProjectedFlowSol_def`, `PaperLib.Optimization.isProjectedFlowSol_iff`, `PaperLib.Optimization.IsProjectedFlowSol.continuousOn`, `PaperLib.Optimization.IsProjectedFlowSol.intervalIntegrable_vectorFieldProj`, `PaperLib.Optimization.IsProjectedFlowSol.eq_add_integral`, `PaperLib.Optimization.isProjectedFlowSol_of_hasDerivAt`, `PaperLib.Optimization.IsProjectedFlowSol.shift`, `PaperLib.Optimization.vectorFieldProj_eq_zero_of_isProjectedFlowSol_eq_const`, `PaperLib.Optimization.isProjectedFlowSol_const_iff`, `PaperLib.Optimization.IsProjectedFlowSol.lipschitzOnWith_Icc`, `PaperLib.Optimization.IsProjectedFlowSol.lipschitzOnWith_Ici_of_bound`.
- **Quadratic EVI & decay**: `PaperLib.Optimization.half_norm_sub_sq_eq_integral_inner_vectorFieldProj`, `PaperLib.Optimization.half_norm_sub_sq_le_integral_inner`, `PaperLib.Optimization.half_norm_sub_sq_add_integral_le`, `PaperLib.Optimization.antitoneOn_half_norm_sub_sq_of_isProjectedFlowSol`, `PaperLib.Optimization.mem_closedBall_of_isProjectedFlowSol`, `PaperLib.Optimization.norm_sub_sq_le_exp_of_isProjectedFlowSol`, `PaperLib.Optimization.norm_sub_le_exp_of_isProjectedFlowSol`.
- **Projected & unconstrained LaSalle**: `PaperLib.Optimization.exists_omegaLimit_isProjectedFlowSol_of_lasalle`, `PaperLib.Optimization.tendsto_of_projectedLaSalle`, `PaperLib.Optimization.tendsto_of_unconstrainedLaSalle`.

**Sources**: [Dupuis & Nagurney 1993](https://doi.org/10.1007/bf02073589), *Dynamical systems and variational inequalities*; [Nagurney & Zhang 1996](https://doi.org/10.1007/978-1-4615-2301-7), *Projected Dynamical Systems and Variational Inequalities with Applications*; [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*


### Global Existence, Uniqueness, and Hyperrectangle Projection for Projected Flows

`PaperLib.Optimization.Control.ProjectedWellPosedness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/ProjectedWellPosedness.lean) · 37 public theorems · 4 definitions · 993 lines

This module establishes global existence and uniqueness of Carathéodory projected flow solutions $\dot{z}(t) = \Pi_P(z(t), F(z(t)))$ on compact convex subsets of finite-dimensional real Hilbert spaces, together with exact coordinatewise metric and directional vector-field projections onto closed hyperrectangles (`PaperLib.Optimization.boxSet` and `PaperLib.Optimization.unitBoxSet`) in `EuclideanSpace ℝ ι`:

1. **Hyperrectangles (`PaperLib.Optimization.boxSet`, `PaperLib.Optimization.unitBoxSet`)**: closedness, convexity, compactness, nonemptiness characterization, exact coordinatewise Hilbert metric projection `hilbertProjection_boxSet_apply`, scalar interval directional projection `PaperLib.Optimization.scalarBoxProj`, coordinatewise directional projection `PaperLib.Optimization.boxProj`, identification `vectorFieldProj (boxSet l u) x v = boxProj l u x v`, and complementarity equilibrium characterization `vectorFieldProj_boxSet_eq_zero_iff`.
2. **Uniqueness of Carathéodory projected flow solutions**: `PaperLib.Optimization.eqOn_Ici_of_isProjectedFlowSol` proves forward uniqueness on `[0, ∞)` in any complete real Hilbert space whenever `P` is convex and `F` is locally/globally Lipschitz on `P`, via the projected-flow variational inequality and the $L^1$ Grönwall inequality.
3. **Global existence on compact convex sets and hyperrectangles**: `PaperLib.Optimization.exists_isProjectedFlowSol_of_isCompact_convex` constructs global Carathéodory projected flow solutions from any initial state `x₀ ∈ P` for continuous vector fields on compact convex subsets of finite-dimensional real Hilbert spaces via projected Euler schemes and perturbed Marchaud differential-inclusion limit curves, yielding `PaperLib.Optimization.existsUnique_isProjectedFlowSol_of_isCompact_convex` and `PaperLib.Optimization.existsUnique_isProjectedFlowSol_boxSet` for Lipschitz fields.
4. **Concrete witnesses on `EuclideanSpace ℝ (Fin 2)`**: boundary/interior hyperrectangle projection witnesses, an explicit boundary-clamping trajectory witness, and a negative constant-boundary curve witness.

**Main declarations**

- `PaperLib.Optimization.boxSet`, `PaperLib.Optimization.boxSet_def`, `PaperLib.Optimization.mem_boxSet_iff`, `PaperLib.Optimization.nonempty_boxSet_iff`, `PaperLib.Optimization.convex_boxSet`, `PaperLib.Optimization.isClosed_boxSet`, `PaperLib.Optimization.isBounded_boxSet`, `PaperLib.Optimization.isCompact_boxSet`, `PaperLib.Optimization.isComplete_boxSet`.
- `PaperLib.Optimization.unitBoxSet`, `PaperLib.Optimization.unitBoxSet_def`, `PaperLib.Optimization.mem_unitBoxSet_iff`, `PaperLib.Optimization.zero_mem_unitBoxSet`, `PaperLib.Optimization.one_mem_unitBoxSet`, `PaperLib.Optimization.nonempty_unitBoxSet`, `PaperLib.Optimization.convex_unitBoxSet`, `PaperLib.Optimization.isClosed_unitBoxSet`, `PaperLib.Optimization.isBounded_unitBoxSet`, `PaperLib.Optimization.isCompact_unitBoxSet`, `PaperLib.Optimization.isComplete_unitBoxSet`.
- `PaperLib.Optimization.hilbertProjection_boxSet_apply`, `PaperLib.Optimization.scalarBoxProj`, `PaperLib.Optimization.scalarBoxProj_def`, `PaperLib.Optimization.scalarBoxProj_of_lt_of_lt`, `PaperLib.Optimization.scalarBoxProj_of_le_of_neg`, `PaperLib.Optimization.scalarBoxProj_of_ge_of_pos`, `PaperLib.Optimization.scalarBoxProj_of_lt_of_le_of_nonneg`, `PaperLib.Optimization.scalarBoxProj_of_lt_of_ge_of_nonpos`, `PaperLib.Optimization.scalarBoxProj_eq_zero_iff`, `PaperLib.Optimization.scalarBoxProj_eq_zero_iff_of_lt`, `PaperLib.Optimization.boxProj`, `PaperLib.Optimization.boxProj_def`, `PaperLib.Optimization.boxProj_apply`, `PaperLib.Optimization.vectorFieldProj_boxSet_eq`, `PaperLib.Optimization.vectorFieldProj_boxSet_eq_zero_iff`, `PaperLib.Optimization.vectorFieldProj_unitBoxSet_eq_zero_iff`.
- `PaperLib.Optimization.eqOn_Ici_of_isProjectedFlowSol`, `PaperLib.Optimization.exists_isProjectedFlowSol_of_isCompact_convex`, `PaperLib.Optimization.existsUnique_isProjectedFlowSol_of_isCompact_convex`, `PaperLib.Optimization.existsUnique_isProjectedFlowSol_boxSet`.

**Sources**: [Dupuis & Nagurney 1993](https://doi.org/10.1007/bf02073589), *Dynamical systems and variational inequalities*; [Nagurney & Zhang 1996](https://doi.org/10.1007/978-1-4615-2301-7), *Projected Dynamical Systems and Variational Inequalities with Applications*; [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*


### Purified-Output GainNorm, Joint Lipschitz Regularity, and Strong Convexity

`PaperLib.Optimization.Control.PurifiedOutputConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/PurifiedOutputConvexity.lean) · 13 public theorems · 1 definitions · 1,050 lines

Euclidean Frobenius norm isomorphism, joint continuity, bounded-domain `LipschitzOnWith` regularity, and uniform strong convexity for `Optimization.purifiedLinearCost` (`PaperLib.Optimization.Control.PurifiedOutputCost`):

1. **Euclidean gain isomorphism**: `gainToEuclidean` (`Matrix (Fin T × m) (Fin T × p) ℝ ≃L[ℝ] EuclideanSpace ℝ ((Fin T × m) × (Fin T × p))`), proving `‖gainToEuclidean T m p K‖ ^ 2 = (Kᵀ * K).trace` and `‖K‖ ≤ ‖gainToEuclidean T m p K‖`.
2. **Continuity and bounded-domain Lipschitz bounds**: `continuous_purifiedLinearCost`, `exists_lipschitzOnWith_purifiedCostMats`, and `exists_lipschitzOnWith_purifiedLinearCost` on bounded subsets `X ×ˢ Y`.
3. **Concavity, convexity, and strong convexity**: `concaveOn_purifiedLinearCost_cov`, `convexOn_purifiedLinearCost_gain`, `posDef_forall_exists_algebraMap_le`, and `strongConvexOn_purifiedLinearCost_euclidean` with modulus `2 * μR * μw` when `R t ≥ μR • 1` and `Sw ≥ μw • 1`, plus a concrete `Fin 1` strong-convexity witness.

**Main declarations**

- `Optimization.gainToEuclidean`, `Optimization.norm_gainToEuclidean_sq`, `Optimization.norm_le_norm_gainToEuclidean`, `Optimization.abs_trace_mul_le_card_sq`
- `Optimization.continuous_purifiedLinearCost`, `Optimization.exists_lipschitzOnWith_purifiedCostMats`, `Optimization.exists_lipschitzOnWith_purifiedLinearCost`
- `Optimization.concaveOn_purifiedLinearCost_cov`, `Optimization.convexOn_purifiedLinearCost_gain`, `Optimization.posDef_forall_exists_algebraMap_le`, `Optimization.strongConvexOn_purifiedLinearCost_euclidean`, `Optimization.exists_strongConvexOn_purifiedLinearCost_fin_one_witness`

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Skaf & Boyd 2010](https://doi.org/10.1109/tac.2010.2046053), *Design of Affine Controllers via Convex Optimization*; [Vial 1982](https://doi.org/10.1016/0304-4068(82)90026-x), *Strong convexity of sets and functions*; [Negahban & Wainwright 2010](https://doi.org/10.48550/arxiv.1009.2118), *Restricted strong convexity and weighted matrix completion: Optimal bounds with noise*


### Purified-Output LQG Cost Functional and Probabilistic $L^2$ Expectation Bridge

`PaperLib.Optimization.Control.PurifiedOutputCost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/PurifiedOutputCost.lean) · 43 public theorems · 7 definitions · 1,088 lines

Reusable quadratic cost matrices and $L^2$ expectation identities for finite-horizon time-varying linear-quadratic-Gaussian (LQG) control in the purified-output parameterization (`Optimization.TimeVaryingLQG`), supporting distributionally robust minimax and Frank--Wolfe solvers:

1. **Matrix symmetrization and purified-output cost functional**: `symPart`, block-diagonal and trajectory-sum cost matrices (`purifiedInitStateCostMat`, `purifiedProcessTrajectoryCostMat`, `purifiedMeasTrajectoryCostMat`, `purifiedProcessCostMat`, `purifiedMeasCostMat`), and the bilinear-trace cost `purifiedLinearCost`, together with symmetry, positive semidefiniteness, nonnegativity, and symmetrization invariance (`purifiedLinearCost_eq_symPart`).
2. **Probabilistic $L^2$ expectation bridge**: exact equality between `expectedQuadraticCost` (and `expectedQuadraticCostENNReal`) under `purifiedToOutputPolicy A B C K` and `purifiedLinearCost` for zero-mean, block-uncorrelated square-integrable disturbances (`TauCeti.covMatrix`), plus an independence-to-`crossCovMatrix` zeroing bridge and a concrete `Fin 1` non-vacuity witness.

**Main declarations**

- `Optimization.symPart`, `Optimization.purifiedInitStateCostMat`, `Optimization.purifiedProcessTrajectoryCostMat`, `Optimization.purifiedMeasTrajectoryCostMat`, `Optimization.purifiedProcessCostMat`, `Optimization.purifiedMeasCostMat`, `Optimization.purifiedLinearCost`, `Optimization.purifiedLinearCost_nonneg`, `Optimization.purifiedLinearCost_eq_symPart`
- `Optimization.crossCovMatrix_eq_zero_of_indepFun`, `Optimization.integrable_quadraticTrajectoryCost_purifiedToOutputPolicy`, `Optimization.expectedQuadraticCost_purifiedToOutputPolicy_eq`, `Optimization.expectedQuadraticCostENNReal_purifiedToOutputPolicy_eq`, `Optimization.exists_purifiedLinearCost_fin_one_witness`

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Kushner 1967](https://doi.org/10.1016/s0076-5392(08)x6039-4), *Stochastic Stability and Control*; [Skaf & Boyd 2010](https://doi.org/10.1109/tac.2010.2046053), *Design of Affine Controllers via Convex Optimization*; [Wang, Matni & Doyle 2019](https://doi.org/10.1109/tac.2018.2890753), *A System-Level Approach to Controller Synthesis*


### Purified-Output Minimax Envelope, Reduced Gain Sets, and Danskin Smoothness

`PaperLib.Optimization.Control.PurifiedOutputEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/PurifiedOutputEnvelope.lean) · 28 public theorems · 6 definitions · 868 lines

Reduced compact causal gain sets, Lipschitz stability of optimal purified gains, and domain-restricted Danskin smoothness for `Optimization.purifiedLinearCost` (`PaperLib.Optimization.Control.PurifiedOutputConvexity`), supporting game-theoretic saddle-point existence and regularized iterated best-response / Frank--Wolfe convergence in distributionally robust LQG control:

1. **Reduced causal gain sets**: `purifiedBestGain`, `reducedCausalGainSet`, and `augReducedCausalGainSet` (containing `0`), proving closedness, convexity, compactness for bounded `𝒢'`, and exact `IsMinOn` equivalence with `causalGainSet`.
2. **Danskin envelope smoothness**: continuous linear covariance gradient `purifiedCostCovGrad`, bounded-gain `LipschitzOnWith` regularity, Lipschitz stability of `xBest` on `𝒢'`, and domain-restricted Danskin differentiability (`HasFDerivWithinAt`) plus gradient `LipschitzOnWith` of `purifiedEnvelope` on `𝒢'`, together with a concrete `Fin 1` witness.

**Main declarations**

- `Optimization.matrixElemTopSpace`, `Optimization.zero_mem_causalGainSet`, `Optimization.isClosed_causalGainSet`, `Optimization.existsUnique_isMinOn_purified_set`, `Optimization.purifiedBestGain`, `Optimization.reducedCausalGainSet`, `Optimization.isCompact_reducedCausalGainSet`, `Optimization.augReducedCausalGainSet`, `Optimization.isCompact_augReducedCausalGainSet`, `Optimization.isMinOn_causalGainSet_iff_isMinOn_reducedCausalGainSet`, `Optimization.isMinOn_causalGainSet_iff_isMinOn_augReducedCausalGainSet`
- `Optimization.purifiedCostCovGrad`, `Optimization.hasFDerivAt_purifiedLinearCost_cov`, `Optimization.exists_lipschitzOnWith_purifiedCostCovGrad`, `Optimization.exists_lipschitzOnWith_argmin_purifiedLinearCost`, `Optimization.purifiedEnvelope`, `Optimization.concaveOn_purifiedEnvelope`, `Optimization.hasFDerivWithinAt_purifiedEnvelope`, `Optimization.exists_lipschitzOnWith_purifiedCostCovGrad_argmin`, `Optimization.exists_purifiedOutputEnvelope_fin_one_witness`

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Danskin 1966](https://doi.org/10.1137/0114053), *The Theory of Max-Min, with Applications*; [Skaf & Boyd 2010](https://doi.org/10.1109/tac.2010.2046053), *Design of Affine Controllers via Convex Optimization*


### Finite-Horizon Output-Feedback Q-Parameterization and Block-Causal Matrix Algebra

`PaperLib.Optimization.Control.QParameterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/QParameterization.lean) · 69 public theorems · 12 definitions · 1,137 lines

This module develops finite-horizon control-theoretic infrastructure for linear discrete-time plants with causal affine output feedback, block lower-triangular matrices, the exact Youla / Q-parameterization bijection $(F, f) \leftrightarrow (Q, r)$ over commutative rings, Hennet's polyhedral containment characterization (including nonemptiness sharpness), and Big-$M$ zero-indicator linearizations:

1. **Block lower-triangular and strictly block lower-triangular matrices**: `Matrix.IsBlockLowerTriangular` and `Matrix.IsStrictBlockLowerTriangular` on `Matrix (Fin T × m) (Fin T × n) R`, connected to `Matrix.IsLowerBlockTriangularBy Prod.fst Prod.fst`, closed under addition, scalar multiplication, and matrix multiplication, with nilpotency (`N ^ T = 0`) and explicit Neumann-series invertibility (`IsUnit (1 - N)` and `IsUnit (1 + N)`) for every strictly block lower-triangular matrix `N`.
2. **Finite-horizon lifted system matrices**:
- State propagation `Matrix.statePropMatrix` ($J : \mathrm{Fin}\,(T+1) \times n_x \times n_x$),
- Process-noise Toeplitz matrix `Matrix.disturbanceToeplitzMatrix` ($H$),
- Input Toeplitz matrix `Matrix.inputToeplitzMatrix` ($S = H (I_T \otimes B)$),
- Output lifting `Matrix.outputLiftMatrix` ($\bar{C} = [I_T \otimes C \;\; 0]$),
- Performance lifting `Matrix.perfLiftMatrix` ($\bar{D} = I_{T+1} \otimes D$), and the fundamental strict-causality property `Matrix.isStrictBlockLowerTriangular_outputLift_mul_inputToeplitz` ($\bar{C} S$ is strictly block lower triangular).
3. **Exact finite-horizon Q-parameterization**:
- `Matrix.qParamGain` ($Q = F (1 - \bar{C} S F)^{-1}$),
- `Matrix.qParamOffset` ($r = (1 + Q \bar{C} S) f$),
- `Matrix.qParamInvGain` ($F = (1 + Q \bar{C} S)^{-1} Q$),
- `Matrix.qParamInvOffset` ($f = (1 + Q \bar{C} S)^{-1} r$), preserving block lower triangularity and satisfying exact mutual-inverse identities over any commutative ring `R`, together with the closed-loop trajectory unwinding $x = (H + S Q \bar{C} H) w + S Q v + (I + S Q \bar{C}) J x_0 + S r$ and $u = Q \bar{C} H w + Q v + Q \bar{C} J x_0 + r$.
4. **Hennet's polyhedral containment lemma**: `Matrix.matrixPolyhedron_subset_iff` over linearly ordered fields assuming nonemptiness of the inner polyhedron, plus an explicit empty-polyhedron counterexample proving sharpness of nonemptiness.
5. **Big-$M$ zero-indicator equivalence**: `Matrix.eq_zero_of_binary_abs_le` and `Matrix.indicator_zero_iff_exists_bigM` over linearly ordered rings.

**Main declarations**

- `Matrix.IsBlockLowerTriangular`, `Matrix.IsStrictBlockLowerTriangular`, `Matrix.isBlockLowerTriangular_iff_isLowerBlockTriangularBy`, `Matrix.IsStrictBlockLowerTriangular.pow_eq_zero`, `Matrix.IsStrictBlockLowerTriangular.isUnit_one_sub`, `Matrix.IsStrictBlockLowerTriangular.isUnit_one_add`, `Matrix.IsStrictBlockLowerTriangular.isBlockLowerTriangular_one_sub_inv`, `Matrix.IsStrictBlockLowerTriangular.isBlockLowerTriangular_one_add_inv`.
- `Matrix.statePropMatrix`, `Matrix.disturbanceToeplitzMatrix`, `Matrix.inputToeplitzMatrix`, `Matrix.outputLiftMatrix`, `Matrix.perfLiftMatrix`, `Matrix.isStrictBlockLowerTriangular_outputLift_mul_inputToeplitz`.
- `Matrix.qParamGain`, `Matrix.qParamOffset`, `Matrix.qParamInvGain`, `Matrix.qParamInvOffset`, `Matrix.isBlockLowerTriangular_qParamGain`, `Matrix.isBlockLowerTriangular_qParamInvGain`, `Matrix.qParamInvGain_qParamGain`, `Matrix.qParamGain_qParamInvGain`, `Matrix.qParamInvOffset_qParamOffset`, `Matrix.qParamOffset_qParamInvOffset`, `Matrix.closedLoopState_eq_qParam`, `Matrix.closedLoopInput_eq_qParam`.
- `Matrix.matrixPolyhedron_subset_iff`, `Matrix.exists_matrixPolyhedron_subset_not_exists_lambda`.
- `Matrix.indicator_zero_iff_exists_bigM`, `Matrix.exists_qParam_fin_two_witness`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Skaf & Boyd 2010](https://doi.org/10.1109/tac.2010.2046053), *Design of Affine Controllers via Convex Optimization*; [Goulart, Kerrigan & Maciejowski 2006](https://doi.org/10.1016/j.automatica.2005.08.023), *Optimization over state feedback policies for robust control with constraints*; [Wang, Matni & Doyle 2019](https://doi.org/10.1109/tac.2018.2890753), *A System-Level Approach to Controller Synthesis*


### Control-Affine Quadratic Bolza Optimal Control on Box Constraints

`PaperLib.Optimization.Control.QuadraticBolza` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/QuadraticBolza.lean) · 14 public theorems · 3 definitions · 1,431 lines

Existence of optimal controls, Pontryagin maximum principle with backward adjoint equation, and explicit saturated-box feedback characterization for fixed-horizon control-affine Bolza problems \[ \max_{u(\cdot) \in \prod_{k=0}^{m-1} [0, u_{\max, k}]} \int_0^T \Bigl(-L_0(x(t)) - \frac{1}{2} \sum_{k=0}^{m-1} c_k\, u_k(t)^2\Bigr)\,dt \] subject to the Carathéodory control-affine dynamics \[ x(t) = x_0 + \int_0^t \Bigl(F_{\mathrm{drift}}(x(s)) + \sum_{k=0}^{m-1} u_k(s)\, F_k(x(s))\Bigr)\,ds, \] where $F_{\mathrm{drift}}$ is the drift vector field (`F₀ : E → E`) and $F_0, \dots, F_{m-1}$ are the control vector fields (`F : Fin m → E → E`).

**Main declarations**

- `Dynamics.controlBox`, `Dynamics.controlBox_def`, `Dynamics.mem_controlBox_iff`, `Dynamics.isCompact_controlBox`, `Dynamics.convex_controlBox`: box control constraint set $\prod_{k=0}^{m-1} [0, u_{\max, k}]$.
- `Dynamics.IsAdmissibleBoxTraj`, `Dynamics.isAdmissibleBoxTraj_def`, `Dynamics.isAdmissibleBoxTraj_iff`: admissible Carathéodory trajectory-control pairs on `[0, T]`.
- `Dynamics.quadraticBolzaObj`, `Dynamics.quadraticBolzaObj_def`, `Dynamics.quadraticBolzaObj_apply`: quadratic Bolza objective functional.
- `Dynamics.exists_maximizer_quadraticBolza_box`: existence of a globally optimal admissible pair under continuity, nonnegativity of quadratic penalties, nonemptiness, and a priori state bounds.
- `Dynamics.pontryagin_maximizer_quadraticBolza_box`: Pontryagin maximum principle on a ball around an optimal trajectory, producing the backward adjoint curve `lam` with terminal condition `lam T = 0`, adjoint integral and a.e. differential equations, and a.e. Hamiltonian maximization.
- `Dynamics.box_quadratic_maximizer_eq`, `Dynamics.ae_eq_box_quadratic_maximizer_of_pontryagin`: closed-form saturated box projection formula for strictly positive quadratic control weights.
- `Dynamics.quadraticBolza_scalar_witness`, `Dynamics.not_exists_maximizer_quadraticBolza_noncompact_witness`: concrete non-vacuity and noncompactness sharpness witnesses under standard Lean axioms.

**Sources**: [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Warga 1972](https://doi.org/10.1016/c2013-0-11669-8), *Optimal Control of Differential and Functional Equations*; [Filippov 1962](https://doi.org/10.1137/0301006), *On Certain Questions in the Theory of Optimal Control*; [Clarke & Vinter 1987](https://doi.org/10.1137/0325071), *The Relationship between the Maximum Principle and Dynamic Programming*; [Hager 1979](https://doi.org/10.1137/0317026), *Lipschitz Continuity for Constrained Processes*


### Bivariate Laurent Quadratic Differential Forms

`PaperLib.Optimization.Control.QuadraticForm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/QuadraticForm.lean) · 86 public theorems · 12 definitions · 1,082 lines

This module develops discrete-time quadratic differential forms (QDFs) represented by bivariate Laurent polynomial matrices `Matrix ι κ (LaurentPolynomial.BivariateLaurent R)`, pullbacks along univariate Laurent matrix operators, diagonal reduction $\phi(\sigma^{-1}, \sigma)$, $\ell^2$ quadratic cost functionals, Fréchet and Gâteaux derivatives, and global convexity:

1. **Bivariate matrix dual, symmetry, and differential forms**: `bivarMatDual`, `IsSymmBivarMat`, `bivarScalarForm`, `bilinearDiffForm`, `quadDiffForm`, and `IsNonnegQDF`.
2. **Pullback along Laurent matrix operators**: variable lifts `liftVarX` and `liftVarY`, the congruence pullback `pullbackBivarMat`, symmetry/nonnegativity preservation, and pullback identities for `bilinearDiffForm` and `quadDiffForm`.
3. **Diagonal specialization $\phi(\sigma^{-1}, \sigma)$**: `diagEval`, `diagLaurentMat`, and compatibility with `bivarMatDual`, `laurentAdjointMat`, and `pullbackBivarMat`.
4. **$\ell^2$ quadratic cost, calculus, and convexity**: `qdfCost`, summability and inner-product representation `tsum_bilinearDiffForm_eq_inner` and `qdfCost_eq_inner`, self-adjointness, exact second-order expansion `qdfCost_add`, Fréchet/Gâteaux derivatives `hasFDerivAt_qdfCost` and `hasGateauxDerivAt_qdfCost`, and global convexity `convexOn_qdfCost_of_nonneg` and `convexOn_qdfCost`.

**Main declarations**

- `PaperLib.BehavioralControl.bivarMatDual`, `PaperLib.BehavioralControl.IsSymmBivarMat`, `PaperLib.BehavioralControl.bivarScalarForm`, `PaperLib.BehavioralControl.bilinearDiffForm`, `PaperLib.BehavioralControl.quadDiffForm`, `PaperLib.BehavioralControl.IsNonnegQDF`
- `PaperLib.BehavioralControl.liftVarX`, `PaperLib.BehavioralControl.liftVarY`, `PaperLib.BehavioralControl.pullbackBivarMat`, `PaperLib.BehavioralControl.bilinearDiffForm_pullbackBivarMat`, `PaperLib.BehavioralControl.quadDiffForm_pullbackBivarMat`, `PaperLib.BehavioralControl.IsNonnegQDF.pullback`
- `PaperLib.BehavioralControl.diagEval`, `PaperLib.BehavioralControl.diagLaurentMat`, `PaperLib.BehavioralControl.laurentAdjointMat_diagLaurentMat`, `PaperLib.BehavioralControl.diagLaurentMat_pullbackBivarMat`
- `PaperLib.BehavioralControl.qdfCost`, `PaperLib.BehavioralControl.summable_bilinearDiffForm_l2`, `PaperLib.BehavioralControl.tsum_bilinearDiffForm_eq_inner`, `PaperLib.BehavioralControl.qdfCost_eq_inner`, `PaperLib.BehavioralControl.qdfCost_one_eq_norm_sq`, `PaperLib.BehavioralControl.qdfCost_pullback`, `PaperLib.BehavioralControl.isSelfAdjoint_laurentMatrixCLM_diagLaurentMat`, `PaperLib.BehavioralControl.qdfCost_nonneg_of_isNonnegQDF`, `PaperLib.BehavioralControl.qdfCost_add`, `PaperLib.BehavioralControl.hasFDerivAt_qdfCost`, `PaperLib.BehavioralControl.hasGateauxDerivAt_qdfCost`, `PaperLib.BehavioralControl.convexOn_qdfCost_of_nonneg`, `PaperLib.BehavioralControl.convexOn_qdfCost`

**Sources**: [Van Overschee & De Moor 1996](https://doi.org/10.1007/978-1-4613-0465-4), *Subspace Identification for Linear Systems*; Rudin 1991, *Functional analysis*; [Willems & Trentelman 1998](https://doi.org/10.1137/s0363012996303062), *On Quadratic Differential Forms*; [Willems 1986](https://doi.org/10.1016/0005-1098(86)90066-x), *From time series to linear system—Part I. Finite dimensional linear time invariant systems*


### Control-Affine Quadratic Hamilton–Jacobi–Bellman Equations and Pontryagin Bridge

`PaperLib.Optimization.Control.QuadraticHjbPde` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/QuadraticHjbPde.lean) · 23 public theorems · 9 definitions · 1,163 lines

Continuous-time stochastic optimal control on state space $\mathbb{R}^{d_x}$ and control space $\mathbb{R}^{d_u}$ over $[0, T]$ ($T \ge 0$) in the `Optimization` namespace:

1. **Inverse-weighted control norm, running Hamiltonian, and HJB–Pontryagin operators**: `Optimization.invWeightedNormSq`, `Optimization.controlAffineHamiltonian`, `Optimization.optimalFeedbackControl`, `Optimization.classicalHjbSpatialOp`, `Optimization.IsClassicalHjbSolution`, `Optimization.pontryaginPdeSpatialOp`, and `Optimization.IsPontryaginPdeSolution`.
2. **Definiteness, completion of squares, and Hamiltonian gradient chain rule**: positivity and definiteness of `Optimization.invWeightedNormSq` for positive definite $R$, the dual quadratic identity `Optimization.invWeightedNormSq_mul_transpose_gradient`, completion of squares `Optimization.controlAffineHamiltonian_eq_completion_of_squares`, unique global minimization at `Optimization.optimalFeedbackControl`, and the multivariable gradient chain rule `Optimization.gradient_invWeightedNormSq_chain_rule`.
3. **Differentiated HJB gradient identity and two-way HJB–Pontryagin bridge**: the exact spatial gradient identity `Optimization.gradient_classicalHjbSpatialOp_eq_pontryaginPdeSpatialOp`, forward passage from $C^3$ classical HJB solutions to reverse-time Pontryagin PDE solutions (`Optimization.IsClassicalHjbSolution.gradient_isPontryaginPdeSolution`), and converse spatial integration on $\mathbb{R}^{d_x}$ via the origin residual integral (`Optimization.exists_classicalHjbSolution_shift_of_gradient_isPontryaginPdeSolution`, compare Fleming–Soner, *Controlled Markov Processes and Viscosity Solutions*, 2006).

**Main declarations**

- `Optimization.invWeightedNormSq`, `Optimization.controlAffineHamiltonian`, `Optimization.optimalFeedbackControl`, `Optimization.classicalHjbSpatialOp`, `Optimization.IsClassicalHjbSolution`, `Optimization.pontryaginPdeSpatialOp`, `Optimization.IsPontryaginPdeSolution`.
- `Optimization.invWeightedNormSq_nonneg`, `Optimization.invWeightedNormSq_pos`, `Optimization.invWeightedNormSq_eq_zero_iff`, `Optimization.invWeightedNormSq_mul_transpose_gradient`, `Optimization.controlAffineHamiltonian_eq_completion_of_squares`, `Optimization.controlAffineHamiltonian_optimalFeedbackControl_le`, `Optimization.controlAffineHamiltonian_eq_optimalFeedbackControl_iff`, `Optimization.gradient_invWeightedNormSq_chain_rule`.
- `Optimization.gradient_classicalHjbSpatialOp_eq_pontryaginPdeSpatialOp`, `Optimization.IsClassicalHjbSolution.gradient_isPontryaginPdeSolution`, `Optimization.exists_classicalHjbSolution_shift_of_gradient_isPontryaginPdeSolution`.

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity solutions of Hamilton-Jacobi equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Clarke & Vinter 1987](https://doi.org/10.1137/0325071), *The Relationship between the Maximum Principle and Dynamic Programming*


### Quotient Transversality and Singularity Obstructions in Surgical Eigenstructure Assignment

`PaperLib.Optimization.Control.QuotientTransversality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/QuotientTransversality.lean) · 13 public theorems · 4 definitions · 709 lines

This module characterizes when complex-conjugate surgical column replacement produces a nonsingular closed-loop right modal matrix $\widehat{V} = V_{(i, j) \leftarrow (\hat{v}, \overline{\hat{v}})}$ as $\hat{v}$ ranges over a complex linear subspace $\mathcal{S} \subseteq \mathbb{C}^n$ of admissible eigenvector directions, proved under standard Lean axioms:

1. **Subspace nullity bounds**: nontrivial right nullvectors (`Matrix.exists_ne_zero_mulVec_of_lt`) for wide matrices $|m| < |q|$ and two-dimensional kernel lower bounds (`Matrix.two_le_finrank_ker_of_add_two_le`) when $|m| + 2 \le |q|$.
2. **Unperturbed column span and quotient dimension**: the span `Matrix.unperturbedSpan` ($\mathcal{W}_{-ij}$) of columns $\{V_{\bullet, k} : k \notin \{i, j\}\}$, conjugation invariance under involution symmetry (`Matrix.star_mem_unperturbedSpan_of_perm`), and the exact dimension formulas $\dim \mathcal{W}_{-ij} + 2 = |n|$ and $\dim(\mathbb{K}^n / \mathcal{W}_{-ij}) = 2$ (`Matrix.finrank_unperturbedSpan_add_two`, `Matrix.finrank_quotient_unperturbedSpan`).
3. **Quotient transversality solvability, converse, and singularity obstruction**: sufficiency of $\mathcal{S} + \mathcal{W}_{-ij} = \mathbb{C}^n$ via the real $+1$-eigenspace of the induced conjugation involution on $\mathbb{C}^n / \mathcal{W}_{-ij}$ (`Matrix.exists_isUnit_det_replacePairCols_of_sup_eq_top`), the converse necessity (`Matrix.sup_unperturbedSpan_eq_top_of_isUnit_det_replacePairCols`), the exact equivalence for conjugation-invariant subspaces (`Matrix.exists_isUnit_det_replacePairCols_iff_sup_eq_top`), and universal determinant vanishing when $\mathcal{S} \subseteq \mathcal{W}_{-ij}$ (`Matrix.det_replacePairCols_eq_zero_of_le_unperturbedSpan`).
4. **Concrete `Fin 4`, `q = 3` benchmarks**: constructive four-state, three-input witnesses for both quotient-transversality solvability and nontrivial singularity obstruction (`Matrix.exists_quotient_transversality_solvable_fin_four`, `Matrix.exists_quotient_singularity_obstruction_fin_four`).

**Main declarations**

- `Matrix.exists_ne_zero_mulVec_of_lt`, `Matrix.two_le_finrank_ker_of_add_two_le`.
- `Matrix.unperturbedSpan`, `Matrix.unperturbedSpan_def`, `Matrix.mem_unperturbedSpan_of_ne`, `Matrix.star_mem_unperturbedSpan_of_perm`, `Matrix.finrank_unperturbedSpan_add_two`, `Matrix.finrank_quotient_unperturbedSpan`.
- `Matrix.exists_isUnit_det_replacePairCols_of_sup_eq_top`, `Matrix.sup_unperturbedSpan_eq_top_of_isUnit_det_replacePairCols`, `Matrix.exists_isUnit_det_replacePairCols_iff_sup_eq_top`, `Matrix.det_replacePairCols_eq_zero_of_le_unperturbedSpan`.
- `Matrix.exists_quotient_transversality_solvable_fin_four`, `Matrix.exists_quotient_singularity_obstruction_fin_four`.

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nichols & Kautsky 2001](https://doi.org/10.1137/s0895479899362867), *Robust Eigenstructure Assignment in Quadratic Matrix Polynomials: Nonsingular Case*; [Morse 1973](https://doi.org/10.1137/0311037), *Structural Invariants of Linear Multivariable Systems*


### Radial Perspective Slopes, Suslin Selection, and McShane–Whitney Extension

`PaperLib.Optimization.Control.RadialSubdiffExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RadialSubdiffExtension.lean) · 23 public theorems · 4 definitions · 637 lines

Interval characterization of the radial perspective convex subdifferential $\partial_\mu \bigl(\Lambda(s, y, u / \mu)\,\mu\bigr)\big|_{\mu = 1}$, Suslin measurable projection and Borel selection of slope witnesses for Borel-reduced Lagrangians, and the McShane–Whitney $W^{1,1}$ Lipschitz-potential extension on full-measure subsets of compact intervals.

**Main declarations**

- `OptimalControl.radialMuSlope`, `OptimalControl.radialMuLeftSup`, `OptimalControl.radialMuRightInf`: perspective secant slope and left/right endpoints of `OptimalControl.radialMuSubdiff`.
- `OptimalControl.mem_radialMuSubdiff_iff_radialMuLeftSup_le_and_le_radialMuRightInf`: exact interval characterization of `OptimalControl.radialMuSubdiff`.
- `OptimalControl.radialMuLeftSup_ne_bot_of_isOpen`, `OptimalControl.radialMuRightInf_ne_top_of_isOpen`: finiteness criteria from radial domain openness.
- `OptimalControl.nullMeasurableSet_radialMuLeftSup_gt`, `OptimalControl.nullMeasurableSet_radialMuRightInf_lt`, `OptimalControl.exists_borel_subset_radialMuLeftSup_gt_and_selector`, `OptimalControl.exists_borel_subset_radialMuRightInf_lt_and_selector`: universal measurability and Borel slope selection on positive-measure subsets via `MeasurableProjection` and `FilippovSelection`.
- `OptimalControl.mcshaneAcExtension`, `OptimalControl.memW11_and_ae_abs_deriv_le_of_mcshaneAcExtension`: McShane–Whitney $W^{1,1}$ selection between $\alpha$ and $\beta$ with a.e. derivative bounded by an integrable weight.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Clarke, Ledyaev, Stern & Wolenski 1998](https://doi.org/10.1007/b97650), *Nonsmooth Analysis and Control Theory*; [McShane 1934](https://doi.org/10.1090/s0002-9904-1934-05978-0), *Extension of range of functions*; [Whitney 1934](https://doi.org/10.1090/s0002-9947-1934-1501735-3), *Analytic extensions of differentiable functions defined in closed sets*; [Rockafellar 1980](https://doi.org/10.4153/cjm-1980-020-7), *Generalized Directional Derivatives and Subgradients of Nonconvex Functions*


### Complex and Infinite-Frequency Evaluation of Proper Transfer Matrices

`PaperLib.Optimization.Control.RationalTransferMatrix.Eval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RationalTransferMatrix/Eval.lean) · 69 public theorems · 8 definitions · 831 lines

Complex frequency evaluation `evalComplex` and infinite-frequency feedthrough evaluation `evalInfty` for real rational functions (`RatFunc ℝ`) and rational transfer matrices (`Matrix m p (RatFunc ℝ)`), building on `PaperLib.Optimization.Control.RationalTransferMatrix.Proper`:

1. **Scalar complex evaluation (`RatFunc.evalComplex`)**: Evaluation at `s : ℂ` via reduced numerator and denominator, arithmetic laws, bundled subalgebra/subring `RatFunc.evalComplexSubalgebra` and `RatFunc.evalComplexSubring`, bundled homomorphisms `RatFunc.evalComplexAlgHom` and `RatFunc.evalComplexRingHom`, and conjugate symmetry `RatFunc.evalComplex_star`.
2. **Scalar infinite-frequency evaluation and asymptotics (`RatFunc.evalInfty`)**: Feedthrough limit `r(∞)` on proper rational functions (`RatFunc.IsProper`), homomorphism laws under `+`, `-`, `*`, scalar multiplication, finite sums and products, high-frequency limits along `Filter.cocompact ℂ` and `Bornology.cobounded ℂ`, and frequency-domain unit/inversion criteria for `RatFunc.IsProperRHInfty`.
3. **Matrix evaluation (`Matrix.evalComplex`, `Matrix.evalInfty`)**: Entrywise complex and infinite-frequency matrix evaluation, ring and block-matrix homomorphism laws on `Matrix.IsRHInfty` and `Matrix.IsProperRatFunc`, determinant preservation, conjugate symmetry along the imaginary axis, and high-frequency matrix convergence.
4. **Non-vacuity witnesses**: Explicit scalar and `2 × 2` transfer-matrix evaluation witnesses.

**Main declarations**

- `RatFunc.evalComplex`, `RatFunc.evalComplexSubalgebra`, `RatFunc.evalComplexSubring`, `RatFunc.evalComplexAlgHom`, `RatFunc.evalComplexRingHom`, `RatFunc.evalComplex_star`.
- `RatFunc.evalInfty`, `RatFunc.evalInfty_div_of_natDegree_le`, `RatFunc.IsProper.evalInfty_add`, `RatFunc.IsProper.evalInfty_mul`, `RatFunc.IsProper.evalInfty_sum`, `RatFunc.IsProper.evalInfty_prod`, `RatFunc.IsProper.tendsto_evalComplex_cocompact`, `RatFunc.IsProper.tendsto_evalComplex_cobounded`.
- `RatFunc.IsProperRHInfty.evalDenom_ne_zero`, `RatFunc.IsProperRHInfty.exists_mul_eq_one_iff_eval`, `RatFunc.IsProperRHInfty.inv_of_eval_ne_zero`.
- `Matrix.evalComplex`, `Matrix.evalInfty`, `Matrix.IsRHInfty.evalComplex_add`, `Matrix.IsRHInfty.evalComplex_mul`, `Matrix.IsRHInfty.evalComplex_det`, `Matrix.evalComplex_neg_I_mul`, `Matrix.IsProperRatFunc.evalInfty_add`, `Matrix.IsProperRatFunc.evalInfty_mul`, `Matrix.IsProperRatFunc.evalInfty_det`, `Matrix.IsProperRatFunc.tendsto_evalComplex_cocompact`.
- `RatFunc.exists_evalComplex_evalInfty_witnesses`, `Matrix.exists_evalComplex_evalInfty_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Proves ring/determinant homomorphism laws for infinite-frequency feedthrough evaluation and convergence of complex frequency evaluations along cocompact/cobounded filters. (5 declarations; Kailath 1980; Gohberg, Lancaster & Rodman 2009)

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Gohberg, Lancaster & Rodman 2009](https://doi.org/10.1137/1.9780898719024), *Matrix Polynomials*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Smith 1989](https://doi.org/10.1109/9.35819), *On stabilization and the existence of coprime factorizations*


### Feedback Interconnections and Homotopy Stability Continuation in $\mathcal{RH}_\infty$

`PaperLib.Optimization.Control.RationalTransferMatrix.FeedbackHomotopy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RationalTransferMatrix/FeedbackHomotopy.lean) · 29 public theorems · 1 definitions · 958 lines

Closed-loop internal stability theory and imaginary-axis homotopy continuation for proper complex Hurwitz-stable real rational transfer matrices (`Matrix.IsRHInfty`, `Matrix.RHInfty`), building on `PaperLib.Optimization.Control.RationalTransferMatrix.Proper` and `PaperLib.Optimization.Control.RationalTransferMatrix.Eval`:

1. **Units and matrix inversion in $\mathcal{RH}_\infty^{n \times n}$**: Cramer-adjugate and frequency-domain characterizations of matrices `M` in `Matrix.IsRHInfty` with `IsUnit M ∧ M⁻¹.IsRHInfty`, together with unit characterizations for the square ring `Matrix.RHInfty n n`.
2. **Gang-of-Four negative-feedback interconnection (`Matrix.feedbackInterconnection`)**: Closed-loop block transfer matrix on `m ⊕ p` for plant `G : Matrix m p (RatFunc ℝ)` and controller `H : Matrix p m (RatFunc ℝ)`, block projection `@[simp]` lemmas, well-posedness symmetry (`Matrix.isUnit_one_add_mul_comm_iff`), push-through and Woodbury sensitivity identities, two-sided block inverse equations, and internal stability equivalences in terms of `(1 + H * G)⁻¹.IsRHInfty`, determinant units in $\mathcal{RH}_\infty$, and nonsingularity of `1 + G(s) H(s)` on `{s : ℂ | 0 ≤ s.re}` and at `∞`.
3. **Homotopy stability continuation**: Imaginary-axis zero-exclusion continuation via root-locus continuity (`Polynomial.continuous_maxRootRe`) and connectedness of `Set.Icc (0 : ℝ) 1`, yielding return-difference continuation (`IsRHInfty.homotopy_isUnit_and_inv_isRHInfty_of_imagAxis`), affine homotopy continuation from any $\mathcal{RH}_\infty$-invertible baseline (`IsRHInfty.affine_homotopy_isUnit_and_inv_isRHInfty_of_imagAxis`), and feedback homotopy continuation (`IsRHInfty.homotopy_wellPosed_and_isRHInfty_of_imagAxis` and `IsRHInfty.homotopy_det_ne_zero_of_imagAxis`).
4. **Non-vacuity and sharpness witnesses**: Coupled `2 × 2` MIMO feedback stability witness in `Matrix.RHInfty (Fin 2) (Fin 2)`, a well-posed `1 × 1` boundary instability witness when imaginary-axis nonvanishing fails at a single frequency, and an ill-posed `1 × 1` totalized-inverse boundary witness.

**Main declarations**

- `Matrix.IsRHInfty.isUnit_and_inv_isRHInfty_iff_det`, `Matrix.IsRHInfty.isUnit_and_inv_isRHInfty_iff_eval`, `Matrix.RHInfty.isUnit_iff`, `Matrix.RHInfty.isUnit_iff_det`, `Matrix.RHInfty.isUnit_iff_eval`.
- `Matrix.feedbackInterconnection`, `Matrix.feedbackInterconnection_def`, `Matrix.isUnit_one_add_mul_comm_iff`, `Matrix.mul_one_add_mul_inv_eq`, `Matrix.one_sub_mul_inv_mul_eq_inv`, `Matrix.fromBlocks_mul_feedbackInterconnection`, `Matrix.feedbackInterconnection_mul_fromBlocks`, `Matrix.fromBlocks_feedback_inv`.
- `Matrix.IsRHInfty.feedbackInterconnection_isRHInfty_iff_inv`, `Matrix.IsRHInfty.feedbackInterconnection_isRHInfty_iff_det`, `Matrix.IsRHInfty.feedbackInterconnection_isRHInfty_iff`, `Matrix.IsRHInfty.feedbackInterconnection_isRHInfty_iff_eval_real`, `Matrix.IsRHInfty.feedbackInterconnection_isRHInfty_iff_of_isUnit`, `Matrix.IsRHInfty.feedbackInterconnection_isRHInfty_of_det_ne_zero`.
- `Matrix.IsRHInfty.homotopy_isUnit_and_inv_isRHInfty_of_imagAxis`, `Matrix.IsRHInfty.affine_homotopy_isUnit_and_inv_isRHInfty_of_imagAxis`, `Matrix.IsRHInfty.homotopy_wellPosed_and_isRHInfty_of_imagAxis`, `Matrix.IsRHInfty.homotopy_det_ne_zero_of_imagAxis`.
- `Matrix.exists_fin_two_feedbackInterconnection_witness`, `Matrix.exists_wellPosed_not_feedbackInterconnection_isRHInfty`, `Matrix.exists_feedbackInterconnection_isRHInfty_not_det_ne_zero`.

**Literature-linked results**

- *theorem, close match* — Proves determinant and unit criteria for internal RH_infty feedback stability and homotopy continuation of RH_infty invertibility across paths with nonvanishing imaginary-axis determinants. (6 declarations; Smith 1989; Curtain & Zwart 1995; Vidyasagar 2002)

**Sources**: [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*; [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Smith 1989](https://doi.org/10.1109/9.35819), *On stabilization and the existence of coprime factorizations*


### Proper Rational Transfer Matrices and the Stable Subalgebra $\mathcal{RH}_\infty$

`PaperLib.Optimization.Control.RationalTransferMatrix.Proper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RationalTransferMatrix/Proper.lean) · 69 public theorems · 3 definitions · 807 lines

Extensions of scalar and matrix rational properness (`PaperLib.RatFunc.IsProper`, `PaperLib.Matrix.IsProperRatFunc` from `PaperLib.Optimization.Control.ContinuousBehavioral.ProperRational`), scalar proper complex Hurwitz-stable real rational functions (`RatFunc.IsRHInfty`), entrywise $\mathcal{RH}_\infty$ transfer matrices (`Matrix.IsRHInfty`), the subtype ring/module `Matrix.RHInfty`, and non-vacuity and sharpness witnesses:

1. **Numerator/denominator arithmetic and `RatFunc.IsProper` closure**: Negation and scalar-multiplication formulas for `RatFunc.num` and `RatFunc.denom`, fraction representations for addition and multiplication, cross-degree bounds, and properness closure under negation (`iff`), scalar multiplication, natural powers, finite products, and inversion.
2. **Scalar $\mathcal{RH}_\infty$ rational functions (`RatFunc.IsProperRHInfty`)**: Proper real rational functions whose reduced denominator maps to a complex Hurwitz-stable polynomial (`Polynomial.IsComplexHurwitzStable`), closed under `0`, `1`, constants, rational clearing, negation, addition, subtraction, multiplication, scalar multiplication, powers, finite sums/products, and unit/inverse characterizations.
3. **Matrix properness extensions (`Matrix.IsProperRatFunc`)**: Closure under scalar multiplication, negation (`iff`), powers, block formation, determinants, and adjugates over arbitrary fields.
4. **Matrix $\mathcal{RH}_\infty$ transfer matrices (`Matrix.IsRHInfty`, `Matrix.RHInfty`)**: Entrywise $\mathcal{RH}_\infty$ predicate closed under matrix ring and block operations, determinant, and adjugate, together with the subtype `Matrix.RHInfty m p` equipped with `AddCommGroup`, `Module ℝ`, and square-matrix `Ring` instances.
5. **Non-vacuity and sharpness witnesses**: Scalar and `2 × 2` witnesses separating properness, $\mathcal{RH}_\infty$, and invertibility.

**Main declarations**

- `RatFunc.finset_prod_closed`, `RatFunc.finset_sum_closed`, `RatFunc.denom_neg_eq`, `RatFunc.num_neg_eq`, `RatFunc.denom_smul`, `RatFunc.num_smul`, `RatFunc.natDegree_add_cross_le`, `RatFunc.natDegree_mul_num_le`, `RatFunc.add_eq_div`, `RatFunc.mul_eq_div`, `RatFunc.isProper_neg_iff`, `RatFunc.isProper_smul`, `RatFunc.isProper_pow`, `RatFunc.isProper_prod`, `RatFunc.isProper_inv_iff`.
- `RatFunc.IsProperRHInfty`, `RatFunc.isProperRHInfty_def`, `RatFunc.isProperRHInfty_iff`, `RatFunc.isProperRHInfty_div`, `RatFunc.IsProperRHInfty.inv_iff`, `RatFunc.IsProperRHInfty.exists_mul_eq_one_iff`.
- `Matrix.IsProperRatFunc.smul`, `Matrix.isProperRatFunc_neg_iff`, `Matrix.IsProperRatFunc.pow`, `Matrix.IsProperRatFunc.fromBlocks`, `Matrix.IsProperRatFunc.det`, `Matrix.IsProperRatFunc.adjugate`.
- `Matrix.IsRHInfty`, `Matrix.isRHInfty_def`, `Matrix.isRHInfty_iff`, `Matrix.IsRHInfty.isProperRatFunc`, `Matrix.IsRHInfty.det`, `Matrix.IsRHInfty.adjugate`.
- `Matrix.RHInfty`, `Matrix.RHInfty.instAddCommGroup`, `Matrix.RHInfty.instModule`, `Matrix.RHInfty.instRing`.
- `RatFunc.exists_isProperRHInfty_witnesses`, `Matrix.exists_rhInfty_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Proves closure of RH_infty matrices under block formation, multiplication, determinants, and adjugates, with explicit 2D stability witnesses. (5 declarations; Smith 1989; Curtain & Zwart 1995; Gohberg, Lancaster & Rodman 2009)

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Gohberg, Lancaster & Rodman 2009](https://doi.org/10.1137/1.9780898719024), *Matrix Polynomials*; [Smith 1989](https://doi.org/10.1109/9.35819), *On stabilization and the existence of coprime factorizations*


### Boundary Invariance, Minimum-Time Reachability, and Analytic Switching

`PaperLib.Optimization.Control.Reachability.BoundaryInvariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Reachability/BoundaryInvariance.lean) · 8 public theorems · 1 definitions · 813 lines

Extensions of `PaperLib.Optimization.Control.Reachability.LinearSet`: trajectory continuity, piecewise concatenation, backward boundary invariance, minimum-time frontier attainment, directional PMP attainment, and polytopic finite switching.

**Main results**

- `PaperLib.Dynamics.continuousOn_ltiTrajectory`: continuity of the LTI Duhamel trajectory.
- `PaperLib.Dynamics.ltiTrajectory_piecewise`: piecewise control concatenation formula.
- `PaperLib.Dynamics.ltiTrajectory_mem_frontier_of_terminal_mem_frontier`: backward boundary invariance of reachable frontiers.
- `PaperLib.Dynamics.exists_isLeast_ltiReachableSet`: minimum hitting time existence.
- `PaperLib.Dynamics.mem_frontier_ltiReachableSet_of_isLeast`: minimum-time frontier membership.
- `PaperLib.Dynamics.ltiTrajectory_mem_frontier_of_isLeast`: minimum-time trajectory frontier invariance.
- `PaperLib.Dynamics.exists_ltiPMP_isMaxOn`: directional PMP attainment on compact convex sets.
- `PaperLib.Dynamics.exists_piecewiseConst_ltiPMP`: polytopic finite-switching PMP theorem.

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton-Jacobi Equations, and Optimal Control*; [Neustadt 1960](https://doi.org/10.1016/0022-247x(60)90015-9), *Synthesizing time optimal control systems*; [Halkin 1974](https://doi.org/10.2307/1911976), *Necessary Conditions for Optimal Control Problems with Infinite Horizons*


### Continuous-Time LTI Reachable Sets, Bang-Bang Control, and Reachability Gramians

`PaperLib.Optimization.Control.Reachability.LinearSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Reachability/LinearSet.lean) · 44 public theorems · 7 definitions · 1,440 lines

This module develops continuous-time linear time-invariant (LTI) reachable sets on Euclidean space $\mathbb{R}^n$, Pontryagin's exposed-point bang-bang principle under hyperrectangular box control constraints, and the reachability Gramian ellipsoid characterization of $\mathcal{L}^2$-energy-bounded reachability:

1. **Continuous-time LTI Duhamel trajectories and reachable sets**: `PaperLib.Dynamics.ltiTrajectory` $\Phi(A, B, t, x_0, u) = e^{tA} x_0 + \int_0^t e^{(t - \tau)A} B u(\tau)\,d\tau$ built on `Matrix.linearVariationOfConstants`, initial-value, zero-control, initial-state shift, control-linearity, almost-everywhere invariance, and ODE differentiation identities, together with `PaperLib.Dynamics.ltiReachableSet`, initial-state shift `PaperLib.Dynamics.ltiReachableSet_shift`, convexity `PaperLib.Dynamics.convex_ltiReachableSet`, and compactness `PaperLib.Dynamics.isCompact_ltiReachableSet` via weak sequential compactness in $L^2([0, T]; \mathbb{R}^m)$.
2. **Box constraints and exposed-point bang-bang principle**: `PaperLib.Dynamics.boxControlSet`, convexity, compactness, and nonemptiness characterization, the adjoint switching vector `PaperLib.Dynamics.switchingVec` $\psi_i(t; c) = \langle c, e^{(T - t)A} b_i \rangle$ and integral pairing identity `PaperLib.Dynamics.inner_ltiTrajectory_zero_eq_integral_switchingVec`, the saturated bang-bang control `PaperLib.Dynamics.bangBangControl`, measurability and box admissibility, and the unconditional Pontryagin exposed-point bang-bang theorem `PaperLib.Dynamics.bangBangControl_achieves_exposedPoint`.
3. **Continuous-time reachability Gramian and $\mathcal{L}^2$-norm ellipsoids**: `PaperLib.Dynamics.ltiReachabilityGramian` $W_R(0, T) = \int_0^T e^{(T-\tau)A} B B^\top e^{(T-\tau)A^\top}\,d\tau$, bridge to `Matrix.weightedControllabilityGramian`, symmetry, positive semidefiniteness, Kalman controllability equivalence for $T > 0$, Pythagorean minimum-energy decomposition, and the exact ellipsoid characterization `PaperLib.Dynamics.mem_ltiL2ReachableSet_iff_of_posDef`.

**Main definitions**

- `PaperLib.Dynamics.ltiTrajectory`: continuous-time LTI Duhamel trajectory.
- `PaperLib.Dynamics.ltiReachableSet`: continuous-time LTI reachable set.
- `PaperLib.Dynamics.boxControlSet`: hyperrectangular box control set.
- `PaperLib.Dynamics.switchingVec`: adjoint switching vector.
- `PaperLib.Dynamics.bangBangControl`: saturated bang-bang control.
- `PaperLib.Dynamics.ltiReachabilityGramian`: continuous-time reachability Gramian.
- `PaperLib.Dynamics.ltiL2ReachableSet`: $\mathcal{L}^2$-energy-bounded reachable set.

**Main results**

- `PaperLib.Dynamics.ltiTrajectory_def`, `PaperLib.Dynamics.ltiTrajectory_zero`, `PaperLib.Dynamics.ltiTrajectory_zero_control`, `PaperLib.Dynamics.ltiTrajectory_shift`, `PaperLib.Dynamics.ltiTrajectory_add_control`, `PaperLib.Dynamics.ltiTrajectory_smul_control`, `PaperLib.Dynamics.ltiTrajectory_congr_ae`, `PaperLib.Dynamics.hasDerivAt_ltiTrajectory`.
- `PaperLib.Dynamics.ltiReachableSet_def`, `PaperLib.Dynamics.mem_ltiReachableSet_iff`, `PaperLib.Dynamics.ltiReachableSet_shift`, `PaperLib.Dynamics.convex_ltiReachableSet`, `PaperLib.Dynamics.isCompact_ltiReachableSet`.
- `PaperLib.Dynamics.boxControlSet_def`, `PaperLib.Dynamics.mem_boxControlSet_iff`, `PaperLib.Dynamics.convex_boxControlSet`, `PaperLib.Dynamics.isCompact_boxControlSet`, `PaperLib.Dynamics.boxControlSet_nonempty_iff`.
- `PaperLib.Dynamics.switchingVec_def`, `PaperLib.Dynamics.switchingVec_apply`, `PaperLib.Dynamics.continuous_switchingVec`, `PaperLib.Dynamics.inner_ltiTrajectory_zero_eq_integral_switchingVec`.
- `PaperLib.Dynamics.bangBangControl_def`, `PaperLib.Dynamics.bangBangControl_apply`, `PaperLib.Dynamics.bangBangControl_eq_ite`, `PaperLib.Dynamics.measurable_bangBangControl`, `PaperLib.Dynamics.bangBangControl_mem_boxControlSet`, `PaperLib.Dynamics.bangBangControl_achieves_exposedPoint`.
- `PaperLib.Dynamics.ltiReachabilityGramian_def`, `PaperLib.Dynamics.ltiReachabilityGramian_zero`, `PaperLib.Dynamics.ltiReachabilityGramian_eq_weightedControllabilityGramian`, `PaperLib.Dynamics.isSymm_ltiReachabilityGramian`, `PaperLib.Dynamics.posSemidef_ltiReachabilityGramian`, `PaperLib.Dynamics.ltiL2ReachableSet_def`, `PaperLib.Dynamics.mem_ltiL2ReachableSet_iff`, `PaperLib.Dynamics.mem_ltiL2ReachableSet_iff_of_posDef`.

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Neustadt 1960](https://doi.org/10.1016/0022-247x(60)90015-9), *Synthesizing time optimal control systems*; [Li & Yong 1991](https://doi.org/10.1137/0329049), *Necessary Conditions for Optimal Control of Distributed Parameter Systems*


### Zero-Sum Reachability Games, Support Functions, and Ellipsoidal Bounds

`PaperLib.Optimization.Control.ReachabilityGame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/ReachabilityGame.lean) · 27 public theorems · 4 definitions · 796 lines

Perturbation bounds, separable Hamiltonian saddle values, convex-body support-function representations, ellipsoidal support norms, and empirical Frobenius least-squares means for two-player zero-sum reachability and robust optimal control games over $\mathbb{R}$:

- **Minimax and maximin perturbation bounds**: uniform $L^\infty$ sensitivity bounds (`OptimalControl.abs_minimaxValue_sub_le`, `OptimalControl.abs_maximinValue_sub_le`) bounding the shift in upper and lower game values under uniform payoff perturbations.
- **Separable control-disturbance Hamiltonians**: the decoupled Hamiltonian (`OptimalControl.separableGameHamiltonian`) and exact minimax/maximin value identities (`OptimalControl.minimaxValue_add_eq_separableGameHamiltonian`, `OptimalControl.maximinValue_add_eq_separableGameHamiltonian`, `OptimalControl.maximinValue_add_eq_minimaxValue`), establishing the Isaacs saddle-value condition automatically for additive control and disturbance payoffs.
- **Convex-body support-function evaluation**: infimum support identity (`OptimalControl.sInf_inner_eq_neg_innerSupportFun`) and minimax/maximin value formulas on compact convex control and disturbance bodies (`OptimalControl.separableInnerGame_eq_supportFun`, `OptimalControl.maximinValue_separableInnerGame_eq_supportFun`).
- **Ellipsoids, weighted quadratic norms, and Loewner monotonicity**: inverse-matrix ellipsoidal constraint sets (`OptimalControl.matrixEllipsoid`), weighted quadratic seminorms (`OptimalControl.weightedQuadNorm`), exact support-function evaluations over positive-definite ellipsoids (`OptimalControl.sSup_dotProduct_matrixEllipsoid_eq`, `OptimalControl.sInf_dotProduct_matrixEllipsoid_eq`), Loewner-order monotonicity (`OptimalControl.weightedQuadNorm_mono_of_posSemidef_sub`), and closed-form ellipsoidal bilinear game values (`OptimalControl.minimaxValue_ellipsoidal_bilinear_eq`, `OptimalControl.maximinValue_ellipsoidal_bilinear_eq`).
- **Empirical Frobenius least-squares mean optimality**: sample-average matrix estimator (`OptimalControl.frobeniusMeanMatrix`), exact bias-variance decomposition (`OptimalControl.sum_frobeniusInner_eq_bias_variance`), and global least-squares optimality (`OptimalControl.sum_frobeniusInner_frobeniusMeanMatrix_le`).

**Main declarations**

- `OptimalControl.abs_minimaxValue_sub_le`, `OptimalControl.abs_maximinValue_sub_le`.
- `OptimalControl.separableGameHamiltonian`, `OptimalControl.separableGameHamiltonian_def`, `OptimalControl.minimaxValue_add_eq_separableGameHamiltonian`, `OptimalControl.maximinValue_add_eq_separableGameHamiltonian`, `OptimalControl.maximinValue_add_eq_minimaxValue`.
- `OptimalControl.sInf_inner_eq_neg_innerSupportFun`, `OptimalControl.separableInnerGame_eq_supportFun`, `OptimalControl.maximinValue_separableInnerGame_eq_supportFun`.
- `OptimalControl.matrixEllipsoid`, `OptimalControl.matrixEllipsoid_def`, `OptimalControl.mem_matrixEllipsoid_iff`, `OptimalControl.zero_mem_matrixEllipsoid`, `OptimalControl.nonempty_matrixEllipsoid`, `OptimalControl.weightedQuadNorm`, `OptimalControl.weightedQuadNorm_def`, `OptimalControl.weightedQuadNorm_nonneg`, `OptimalControl.weightedQuadNorm_zero_right`, `OptimalControl.weightedQuadNorm_sq_of_posSemidef`, `OptimalControl.weightedQuadNorm_pos_of_posDef`, `OptimalControl.sSup_dotProduct_matrixEllipsoid_eq`, `OptimalControl.sInf_dotProduct_matrixEllipsoid_eq`, `OptimalControl.weightedQuadNorm_mono_of_posSemidef_sub`, `OptimalControl.minimaxValue_ellipsoidal_bilinear_eq`, `OptimalControl.maximinValue_ellipsoidal_bilinear_eq`.
- `OptimalControl.frobeniusMeanMatrix`, `OptimalControl.frobeniusMeanMatrix_def`, `OptimalControl.frobeniusMeanMatrix_apply`, `OptimalControl.sum_frobeniusInner_eq_bias_variance`, `OptimalControl.sum_frobeniusInner_frobeniusMeanMatrix_le`.

**Sources**: [Isaacs 1965](https://openalex.org/W2888914392), *Differential Games*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Evans & Souganidis 1983](https://doi.org/10.21236/ada127758), *Differential Games and Representation Formulas for Solutions of Hamilton-Jacobi-Isaacs Equations*; [Kurzhanski & Varaiya 2002](https://doi.org/10.1080/1055678021000012426), *On Ellipsoidal Techniques for Reachability Analysis. Part I: External Approximations*; [Kurzhanski & Varaiya 2002](https://doi.org/10.1080/1055678021000012435), *On Ellipsoidal Techniques for Reachability Analysis. Part II: Internal Approximations Box-valued Constraints*


### State-Constrained Reachability Value Functions and Obstacle HJB–QVI Existence

`PaperLib.Optimization.Control.ReachabilityQVI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/ReachabilityQVI.lean) · 30 public theorems · 7 definitions · 1,374 lines

Flags: 2 formalization caveats

Forward-horizon state-constrained reachability value functions on real inner product spaces and their characterization as continuous viscosity solutions of the first-order obstacle Hamilton–Jacobi–Bellman quasi-variational inequality (HJB–QVI): $$\min\bigl\{w(t, x) - g(x),\; \partial_t w(t, x) + H(x, \nabla_x w(t, x))\bigr\} = 0 \quad (t > 0,\; x \in E), \qquad w(0, x) = \max\{\nu(x), g(x)\},$$ with Hamiltonian $H(x, p) = -\inf_{u \in A} \langle p, f(x, u) \rangle$.

**Main definitions**

- `PaperLib.OptimalControl.reachTrajectorySet`, `PaperLib.OptimalControl.reachPayoff`, `PaperLib.OptimalControl.reachValue`, `PaperLib.OptimalControl.reachHamiltonian`: reachability trajectories, minimax-type obstacle payoff, value function, and control Hamiltonian, together with `_def`, `_apply`, and `_iff` APIs.
- `PaperLib.OptimalControl.IsObstacleHJBQVISubsolOn`, `PaperLib.OptimalControl.IsObstacleHJBQVISupersolOn`, `PaperLib.OptimalControl.IsObstacleHJBQVISolOn`: viscosity subsolution, supersolution, and solution predicates for the obstacle HJB–QVI on $I \times E$, with `_def`, `_iff`, and `.mono_I` open-interval restriction lemmas.

**Main results**

- `PaperLib.OptimalControl.reachValue_zero`, `PaperLib.OptimalControl.le_reachValue_self`, `PaperLib.OptimalControl.reachHamiltonian_pos_homog`, `PaperLib.OptimalControl.abs_reachHamiltonian_sub_x_le`, `PaperLib.OptimalControl.abs_reachHamiltonian_sub_p_le`: structural properties of the value function and Hamiltonian.
- `PaperLib.OptimalControl.reachValue_dpp`: finite-horizon Dynamic Programming Principle.
- `PaperLib.OptimalControl.abs_reachValue_sub_x_le`, `PaperLib.OptimalControl.abs_reachValue_sub_t_le`, `PaperLib.OptimalControl.abs_reachValue_sub_le`, `PaperLib.OptimalControl.continuousOn_reachValue`: spatial, temporal, and joint space-time Lipschitz continuity of `reachValue`.
- `PaperLib.OptimalControl.isObstacleHJBQVISubsolOn_reachValue`, `PaperLib.OptimalControl.isObstacleHJBQVISupersolOn_reachValue`, `PaperLib.OptimalControl.isObstacleHJBQVISolOn_reachValue`: viscosity existence for `reachValue`.

**Sources**: [Bensoussan & Lions 1984](https://openalex.org/W1524099673), *Impulse Control and Quasi-Variational Inequalities*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity solutions of Hamilton-Jacobi equations*; [Evans & Souganidis 1983](https://doi.org/10.21236/ada127758), *Differential Games and Representation Formulas for Solutions of Hamilton-Jacobi-Isaacs Equations*


### Global Viscosity Uniqueness for the Obstacle HJB–QVI via Hybrid QVI Reduction

`PaperLib.Optimization.Control.ReachabilityQVIUniqueness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/ReachabilityQVIUniqueness.lean) · 4 public theorems · 0 definitions · 1,315 lines

Global viscosity uniqueness on $[0, T] \times E$ and $[0, \infty) \times E$ for the first-order obstacle Hamilton–Jacobi–Bellman quasi-variational inequality (HJB–QVI) $$\min\bigl\{w(t, x) - g(x),\; \partial_t w(t, x) + H(x, \nabla_x w(t, x))\bigr\} = 0,$$ obtained without growth conditions at spatial infinity by reducing to a two-mode forward evolutionary hybrid HJB–QVI via Kružkov's bounded monotone transformation $v(t, x) = -\arctan(w(t, x))$.

**Main results**

- `PaperLib.OptimalControl.isObstacleHJBQVISolOn_Ioc_of_Ioo`: terminal-time viscosity extension from $(0, T)$ to $(0, T]$ using the Crandall–Ishii–Lions terminal barrier $\pm\varepsilon / (T - t)$.
- `PaperLib.OptimalControl.isFwdHybridQVISolOn_neg_arctan_of_isObstacleHJBQVISolOn`: reduction of an obstacle HJB–QVI viscosity solution on $(0, T]$ under a positively $1$-homogeneous Hamiltonian to a two-mode forward hybrid HJB–QVI via $v(t, x) = -\arctan(w(t, x))$.
- `PaperLib.OptimalControl.obstacleHJBQVI_uniqueness`: global comparison and uniqueness on $[0, T] \times E$ for continuous viscosity solutions of the obstacle HJB–QVI matching at $t = 0$.
- `PaperLib.OptimalControl.eq_reachValue_of_isObstacleHJBQVISolOn`: global uniqueness on $[0, \infty) \times E$ identifying any continuous viscosity solution starting from $\max\{\nu, g\}$ with `reachValue`.

**Sources**: [Bensoussan & Lions 1984](https://openalex.org/W1524099673), *Impulse Control and Quasi-Variational Inequalities*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*; [Ishii 1989](https://doi.org/10.1002/cpa.3160420103), *On uniqueness and existence of viscosity solutions of fully nonlinear second‐order elliptic PDE's*; [Evans & Souganidis 1983](https://doi.org/10.21236/ada127758), *Differential Games and Representation Formulas for Solutions of Hamilton-Jacobi-Isaacs Equations*


### Sampled-Data Receding-Horizon Optimal Control and Control-Lyapunov Dissipation

`PaperLib.Optimization.Control.RecedingHorizon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RecedingHorizon.lean) · 72 public theorems · 9 definitions · 1,294 lines

Continuous-time sampled-data receding-horizon optimal control (model predictive control via control-Lyapunov terminal pairs) on real normed vector spaces along Carathéodory / absolutely continuous trajectories:

1. **Carathéodory controlled trajectories and shift-concatenation calculus**: `Dynamics.IsACTrajectoryOn`, `Dynamics.mpcShiftState`, `Dynamics.mpcShiftControl`, `Dynamics.isACTrajectoryOn_mpcShift`, `Dynamics.lipschitzOnWith_of_isACTrajectoryOn_bound`, and `Dynamics.uniformContinuousOn_of_isACTrajectoryOn_bound`.
2. **Constrained finite-horizon Bolza problem and control-Lyapunov terminal pairs**: `Dynamics.IsFeasibleOCP`, `Dynamics.isFeasibleOCP_inter_preimage_iff`, `Dynamics.IsOptimalOCP`, `Dynamics.IsTerminalCLFPair`, `Dynamics.mem_terminal_at_end_of_isClosed`, and `Dynamics.IsTerminalCLFPair.of_Ico`.
3. **Recursive feasibility and fundamental one-step Bolza dissipation**: `Dynamics.isFeasibleOCP_mpcShift`, `Dynamics.intervalIntegrable_mpcShift`, `Dynamics.bolzaCost_mpcShift_eq`, `Dynamics.bolzaCost_mpcShift_le`, `Dynamics.exists_isFeasibleOCP_step_dissipation`, and `Dynamics.bolzaCost_step_le_of_isOptimalOCP`.
4. **Sampled-data closed-loop rollouts and asymptotic output regulation**: `Dynamics.sampledDataState`, `Dynamics.sampledDataControl`, `Dynamics.IsSampledDataMPCSequence`, `Dynamics.sampledDataMPC_recursiveFeasibility`, `Dynamics.sampledDataMPC_integrable_stageCost`, and `Dynamics.sampledDataMPC_tendsto_output_zero` (with bounded-velocity and compact-constraint specializations) under standard Lean axioms.
5. **Linear-quadratic convergence witness and hypothesis-sharpness counterexamples**: `Dynamics.exists_sampledDataMPC_exponential_witness`, `Dynamics.exists_not_recursiveFeasible_of_horizon_lt_sampling`, and `Dynamics.exists_not_recursiveFeasible_without_terminalInvariance`.

**Main declarations**

- `Dynamics.IsACTrajectoryOn`, `Dynamics.mpcShiftState`, `Dynamics.mpcShiftControl`, `Dynamics.isACTrajectoryOn_mpcShift`.
- `Dynamics.IsFeasibleOCP`, `Dynamics.IsOptimalOCP`, `Dynamics.IsTerminalCLFPair`.
- `Dynamics.isFeasibleOCP_mpcShift`, `Dynamics.bolzaCost_mpcShift_le`.
- `Dynamics.sampledDataState`, `Dynamics.sampledDataControl`, `Dynamics.IsSampledDataMPCSequence`, `Dynamics.sampledDataMPC_recursiveFeasibility`, `Dynamics.sampledDataMPC_integrable_stageCost`, `Dynamics.sampledDataMPC_tendsto_output_zero`.

**Sources**: [Grüne & Pannek 2011](https://doi.org/10.1007/978-0-85729-501-9), *Nonlinear Model Predictive Control*; [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Mayne, Rawlings, Rao & Scokaert 2000](https://doi.org/10.1016/s0005-1098(99)00214-9), *Constrained model predictive control: Stability and optimality*; [Trélat & Bourdin 2016](https://doi.org/10.3934/mcrf.2016.6.53), *Optimal sampled-data control, and generalizations on time scales*; [Sontag 1989](https://doi.org/10.1016/0167-6911(89)90028-5), *A ‘universal’ construction of Artstein's theorem on nonlinear stabilization*


### Recurrent Equilibrium Networks and Equilibrium-Layer Well-Posedness

`PaperLib.Optimization.Control.RecurrentEquilibriumNet.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RecurrentEquilibriumNet/Basic.lean) · 49 public theorems · 12 definitions · 1,300 lines

Reusable optimization infrastructure for Recurrent Equilibrium Networks (RENs), slope-restricted activation functions on $[0, 1]$, neuron-layer incremental integral quadratic constraints (IQCs), constructive forward substitution and finite-step fixed-point convergence for acyclic networks, general equilibrium-layer well-posedness via Banach contraction on `EuclideanSpace ℝ (Fin n_v)`, and global Lipschitz continuity of the equilibrium, state-transition, and output maps.

**Main declarations**

- **Slope-restricted activations on $[0, 1]$**: `PaperLib.Optimization.IsSlopeRestrictedOnZeroOne`, `PaperLib.Optimization.isSlopeRestrictedOnZeroOne_def`, `PaperLib.Optimization.isSlopeRestrictedOnZeroOne_iff`, `PaperLib.Optimization.IsSlopeRestrictedOnZeroOne.apply`, `PaperLib.Optimization.isSlopeRestrictedOnZeroOne_iff_monotone_lipschitz`, `PaperLib.Optimization.isSlopeRestrictedOnZeroOne_iff_two_mul_sub_id_lipschitz`, `PaperLib.Optimization.IsSlopeRestrictedOnZeroOne.monotone`, `PaperLib.Optimization.IsSlopeRestrictedOnZeroOne.abs_sub_le`, `PaperLib.Optimization.IsSlopeRestrictedOnZeroOne.abs_two_mul_sub_le`, `PaperLib.Optimization.IsSlopeRestrictedOnZeroOne.comp_affine`, `PaperLib.Optimization.isSlopeRestrictedOnZeroOne_relu`, `PaperLib.Optimization.hardSigmoid`, `PaperLib.Optimization.hardSigmoid_def`, `PaperLib.Optimization.hardSigmoid_apply`, `PaperLib.Optimization.isSlopeRestrictedOnZeroOne_hardSigmoid`, `PaperLib.Optimization.isSlopeRestrictedOnZeroOne_tanh`, `PaperLib.Optimization.sigmoid_eq_half_add_half_tanh`, `PaperLib.Optimization.isSlopeRestrictedOnZeroOne_sigmoid`.
- **Neuron-layer incremental IQCs**: `PaperLib.Optimization.neuronLayer_incremental_iqc`, `PaperLib.Optimization.dotProduct_iqcBlock_mulVec`, `PaperLib.Optimization.neuronLayer_block_iqc`.
- **REN architecture, equilibrium predicates, and readout maps**: `PaperLib.Optimization.RecurrentEquilibriumNet`, `PaperLib.Optimization.RecurrentEquilibriumNet.IsAcyclic`, `PaperLib.Optimization.RecurrentEquilibriumNet.isAcyclic_def`, `PaperLib.Optimization.RecurrentEquilibriumNet.isAcyclic_iff`, `PaperLib.Optimization.RecurrentEquilibriumNet.IsEquilibrium`, `PaperLib.Optimization.RecurrentEquilibriumNet.isEquilibrium_def`, `PaperLib.Optimization.RecurrentEquilibriumNet.isEquilibrium_iff`, `PaperLib.Optimization.RecurrentEquilibriumNet.IsWellPosed`, `PaperLib.Optimization.RecurrentEquilibriumNet.isWellPosed_def`, `PaperLib.Optimization.RecurrentEquilibriumNet.isWellPosed_iff`, `PaperLib.Optimization.RecurrentEquilibriumNet.equilibrium`, `PaperLib.Optimization.RecurrentEquilibriumNet.equilibrium_def`, `PaperLib.Optimization.RecurrentEquilibriumNet.isEquilibrium_equilibrium`, `PaperLib.Optimization.RecurrentEquilibriumNet.eq_equilibrium_of_isEquilibrium`, `PaperLib.Optimization.RecurrentEquilibriumNet.nextState`, `PaperLib.Optimization.RecurrentEquilibriumNet.nextState_def`, `PaperLib.Optimization.RecurrentEquilibriumNet.nextState_apply`, `PaperLib.Optimization.RecurrentEquilibriumNet.output`, `PaperLib.Optimization.RecurrentEquilibriumNet.output_def`, `PaperLib.Optimization.RecurrentEquilibriumNet.output_apply`.
- **Acyclic forward substitution and fixed-point convergence**: `PaperLib.Optimization.RecurrentEquilibriumNet.acyclicPrefix`, `PaperLib.Optimization.RecurrentEquilibriumNet.acyclicPrefix_zero`, `PaperLib.Optimization.RecurrentEquilibriumNet.acyclicPrefix_succ`, `PaperLib.Optimization.RecurrentEquilibriumNet.acyclicEquilibrium`, `PaperLib.Optimization.RecurrentEquilibriumNet.acyclicEquilibrium_def`, `PaperLib.Optimization.RecurrentEquilibriumNet.isEquilibrium_acyclicEquilibrium`, `PaperLib.Optimization.RecurrentEquilibriumNet.eq_acyclicEquilibrium_of_isEquilibrium`, `PaperLib.Optimization.RecurrentEquilibriumNet.isWellPosed_of_isAcyclic`, `PaperLib.Optimization.RecurrentEquilibriumNet.equilibrium_eq_acyclicEquilibrium`, `PaperLib.Optimization.RecurrentEquilibriumNet.fixedPointIter`, `PaperLib.Optimization.RecurrentEquilibriumNet.fixedPointIter_zero`, `PaperLib.Optimization.RecurrentEquilibriumNet.fixedPointIter_succ`, `PaperLib.Optimization.RecurrentEquilibriumNet.fixedPointIter_eq_acyclicEquilibrium_of_le`.
- **General LMI well-posedness and global Lipschitz continuity**: `PaperLib.Optimization.RecurrentEquilibriumNet.isWellPosed_of_posDef_diagSub`, `PaperLib.Optimization.RecurrentEquilibriumNet.lipschitz_equilibrium_of_posDef_diagSub`, `PaperLib.Optimization.RecurrentEquilibriumNet.lipschitz_nextState_of_posDef_diagSub`, `PaperLib.Optimization.RecurrentEquilibriumNet.lipschitz_output_of_posDef_diagSub`.
- **Concrete `Fin 2` witnesses**: `PaperLib.Optimization.exists_ren_isWellPosed_finTwo`, `PaperLib.Optimization.exists_ren_not_isEquilibrium_unique_finTwo`, `PaperLib.Optimization.not_posDef_diagSub_two_smul_one_finTwo`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Revay, Wang & Manchester 2024](https://doi.org/10.1109/tac.2023.3294101), *Recurrent Equilibrium Networks: Flexible Dynamic Models With Guaranteed Stability and Robustness*; [Lessard, Recht & Packard 2016](https://doi.org/10.1137/15m1009597), *Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints*


### Unconstrained Direct Parameterization of Acyclic RENs

`PaperLib.Optimization.Control.RecurrentEquilibriumNet.DirectParameterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RecurrentEquilibriumNet/DirectParameterization.lean) · 50 public theorems · 22 definitions · 995 lines

This module constructs an explicit unconstrained parameterization of acyclic recurrent equilibrium networks (aRENs) that automatically satisfy the strict discrete-time $(Q, S, R)$-dissipation LMI `RecurrentEquilibriumNet.dissipationLMIMatrix P Λ Q S R` positive definite for every unconstrained parameter tuple (and every unconstrained Euclidean parameter vector $\theta \in \mathbb{R}^N$). Global $C^\infty$-smoothness of these maps is proved in `PaperLib.Optimization.Control.RecurrentEquilibriumNet.Smoothness`.

**Main declarations**

- `PaperLib.Optimization.DirectAcyclicRENParams`: unconstrained parameter tuple structure.
- `PaperLib.Optimization.DirectAcyclicRENParams.storageMatrix`, `.iqcMultiplier`, `.strictLowerMatrix`, `.couplingScale`, `.residualMatrix`, `.dynamicsBlock`, `.toRecurrentEquilibriumNet`.
- `PaperLib.Optimization.DirectAcyclicRENParams.storageMatrix_posDef`, `.iqcMultiplier_pos`, `.residualMatrix_posDef`, `.isAcyclic_toRecurrentEquilibriumNet`, `.isWellPosed_toRecurrentEquilibriumNet`, `.dissipationLMIMatrix_posDef`, `.satisfiesIncrementalQSRIQC`, `.contraction`, `.incrementalL2Gain`.
- `PaperLib.Optimization.DirectAcyclicRENParams.paramDim`, `.equivEuclidean`, `.euclideanL2GainNet`, `.euclideanL2GainNet_isAcyclic`, `.euclideanL2GainNet_isWellPosed`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Revay, Wang & Manchester 2024](https://doi.org/10.1109/tac.2023.3294101), *Recurrent Equilibrium Networks: Flexible Dynamic Models With Guaranteed Stability and Robustness*; [Willems 1972](https://doi.org/10.1007/bf00276493), *Dissipative dynamical systems part I: General theory*


### Incremental $(Q, S, R)$-IQCs, REN Dissipation LMIs, and Feedback Contraction

`PaperLib.Optimization.Control.RecurrentEquilibriumNet.DissipationIQC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RecurrentEquilibriumNet/DissipationIQC.lean) · 23 public theorems · 5 definitions · 1,440 lines

Reusable optimization and robust-control infrastructure for quadratic $(Q, S, R)$-supply rates, discrete-time incremental integral quadratic constraints (IQCs), strict dissipation linear matrix inequality (LMI) certificates for Recurrent Equilibrium Networks (RENs), incremental $\ell_2$-gain and passivity corollaries, and global exponential contraction plus finite incremental $\ell_2$-gain for IQC-certified feedback interconnections.

**Main declarations**

- **Quadratic $(Q, S, R)$-supply rates and incremental IQCs**: `PaperLib.Optimization.qsrSupplyRate`, `PaperLib.Optimization.qsrSupplyRate_def`, `PaperLib.Optimization.qsrSupplyRate_apply`, `PaperLib.Optimization.qsrSupplyRate_eq_dotProduct_fromBlocks`, `PaperLib.Optimization.qsrSupplyRate_l2Gain`, `PaperLib.Optimization.qsrSupplyRate_passivity`, `PaperLib.Optimization.qsrSupplyRate_zero_right`, `PaperLib.Optimization.SatisfiesTrajectoryQSRIQC`, `PaperLib.Optimization.satisfiesTrajectoryQSRIQC_def`, `PaperLib.Optimization.satisfiesTrajectoryQSRIQC_iff`, `PaperLib.Optimization.SatisfiesIncrementalQSRIQC`, `PaperLib.Optimization.satisfiesIncrementalQSRIQC_def`, `PaperLib.Optimization.satisfiesIncrementalQSRIQC_iff`, `PaperLib.Optimization.exists_qsrSupplyRate_le_neg_dotProduct_add`.
- **REN dissipation LMI and storage-decay theorems** (in `PaperLib.Optimization.RecurrentEquilibriumNet`): `.dissipationLMIMatrix`, `.dissipationLMIMatrix_def`, `.isSymm_dissipationLMIMatrix`, `.isWellPosed_of_dissipationLMIMatrix_posDef`, `.dissipation_identity`, `.storage_decay_of_dissipationLMIMatrix_posDef`, `.satisfiesIncrementalQSRIQC_of_dissipationLMIMatrix_posDef`, `.contraction_of_dissipationLMIMatrix_posDef`, `.incrementalL2Gain_of_dissipationLMIMatrix_posDef`, `.incrementalPassivity_of_dissipationLMIMatrix_posDef`.
- **Feedback interconnection contraction and $\ell_2$-gain**: `PaperLib.Optimization.feedback_composite_storage_step`, `PaperLib.Optimization.feedback_contraction_of_storage`, `PaperLib.Optimization.feedback_l2Gain_of_storage`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Revay, Wang & Manchester 2024](https://doi.org/10.1109/tac.2023.3294101), *Recurrent Equilibrium Networks: Flexible Dynamic Models With Guaranteed Stability and Robustness*; [Lessard, Recht & Packard 2016](https://doi.org/10.1137/15m1009597), *Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints*; [Willems 1972](https://doi.org/10.1007/bf00276493), *Dissipative dynamical systems part I: General theory*; [Scherer 2022](https://doi.org/10.1109/mcs.2022.3157117), *Dissipativity and Integral Quadratic Constraints: Tailored Computational Robustness Tests for Complex Interconnections*


### $C^\infty$-Smoothness of the Direct Acyclic REN Parameterization

`PaperLib.Optimization.Control.RecurrentEquilibriumNet.Smoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RecurrentEquilibriumNet/Smoothness.lean) · 15 public theorems · 0 definitions · 636 lines

This module proves global $C^\infty$-smoothness (`ContDiff ℝ (⊤ : ℕ∞ω)`) of the direct acyclic REN parameterization constructed in `PaperLib.Optimization.Control.RecurrentEquilibriumNet.DirectParameterization`:

1. General spectral-power composition smoothness for `storageMatrix`, `iqcMultiplier`, and `dynamicsBlock` over any normed real vector space `E`.
2. Global $C^\infty$-smoothness of every constructed matrix/scalar map composed with the unconstrained Euclidean bijection `equivEuclidean`: `storageMatrix`, `iqcMultiplier`, `multiplierLowerBound`, `strictLowerMatrix`, `baseFloor`, `couplingScale`, `residualMatrix`, `dynamicsBlock`, `stateMatrix`, `matrixB₁`, and `matrixB₂`.
3. `DirectAcyclicRENParams.unconstrained_euclidean_acyclic_ren_l2Gain_parameterization`: bundled unconstrained Euclidean theorem combining acyclicity, well-posedness, strict `ℓ₂`-gain dissipation LMI, incremental `ℓ₂`-gain at most `γ > 0`, global exponential contraction, and global $C^\infty$-smoothness of `P`, `Λ`, and all 9 REN blocks `(A, B₁, B₂, C₁, D₁₁, D₁₂, C₂, D₂₁, D₂₂)`.

**Main declarations**

- `PaperLib.Optimization.DirectAcyclicRENParams.contDiff_storageMatrix`, `.contDiff_iqcMultiplier`, `.contDiff_dynamicsBlock`.
- `PaperLib.Optimization.DirectAcyclicRENParams.contDiff_euclidean_storageMatrix`, `.contDiff_euclidean_iqcMultiplier`, `.contDiff_euclidean_multiplierLowerBound`, `.contDiff_euclidean_strictLowerMatrix`, `.contDiff_euclidean_baseFloor`, `.contDiff_euclidean_couplingScale`, `.contDiff_euclidean_residualMatrix`, `.contDiff_euclidean_dynamicsBlock`, `.contDiff_euclidean_stateMatrix`, `.contDiff_euclidean_matrixB₁`, `.contDiff_euclidean_matrixB₂`.
- `PaperLib.Optimization.DirectAcyclicRENParams` theorem `unconstrained_euclidean_acyclic_ren_l2Gain_parameterization`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Revay, Wang & Manchester 2024](https://doi.org/10.1109/tac.2023.3294101), *Recurrent Equilibrium Networks: Flexible Dynamic Models With Guaranteed Stability and Robustness*


### Weighted Recursive Least Squares and Exact Quadratic Minimization

`PaperLib.Optimization.Control.RecursiveLeastSquares` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RecursiveLeastSquares.lean) · 17 public theorems · 3 definitions · 584 lines

This module formalizes weighted recursive least squares (RLS) over $\mathbb{R}$ on canonical `Matrix` carriers for arbitrary finite index types $n$ and $m$ (including empty index types, requiring no `[Nonempty]` assumptions), building on the positive-definite Sherman–Morrison–Woodbury theory in `PaperLib.LinearAlgebra.Matrix.Woodbury`.

**Main declarations**

- **Block-diagonal helpers**: `Matrix.PosDef.fromBlocks_diag` and `Matrix.fromBlocks_diag_inv`.
- **Core RLS functionals and sequences**:
- `Matrix.rlsCost` (with `Matrix.rlsCost_def`, `Matrix.rlsCost_zero`, `Matrix.rlsCost_succ`).
- `Matrix.rlsCovSeq` (with `Matrix.rlsCovSeq_def`, `Matrix.rlsCovSeq_zero`, `Matrix.rlsCovSeq_succ`).
- `Matrix.rlsThetaSeq` (with `Matrix.rlsThetaSeq_def`, `Matrix.rlsThetaSeq_zero`, `Matrix.rlsThetaSeq_succ`).
- **Covariance positivity, information-matrix identity, and Kalman gain**: `Matrix.rlsCovSeq_posDef_and_inv`, `Matrix.rlsCovSeq_posDef`, `Matrix.rlsCovSeq_inv_eq`, `Matrix.rlsCovSeq_capacitance_posDef`, `Matrix.rlsCovSeq_succ_mul_transpose_mul`.
- **Completion of squares and exact global minimization**: `Matrix.rlsCost_eq_quad_add_min`, `Matrix.rlsCost_rlsThetaSeq_le`, `Matrix.rlsCost_eq_min_iff`, `Matrix.isMinOn_rlsCost_iff`, `Matrix.existsUnique_isMinOn_rlsCost`.
- **Sharpness counterexample**: `Matrix.exists_rlsCost_unbounded_below_of_indefinite_prior`.

**Sources**: [Van Overschee & De Moor 1996](https://doi.org/10.1007/978-1-4613-0465-4), *Subspace Identification for Linear Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lee, Morf & Friedlander 1981](https://doi.org/10.1109/tassp.1981.1163587), *Recursive least squares ladder estimation algorithms*; [Moore 1983](https://doi.org/10.1109/tac.1983.1103142), *Persistence of excitation in extended least squares*; [Bitmead 1984](https://doi.org/10.1109/tit.1984.1056898), *Persistence of excitation conditions and the convergence of adaptive schemes*


### Regular Perturbation and First-Order Sensitivity for Weakly-Controlled ODEs

`PaperLib.Optimization.Control.RegularPerturbation.Sensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RegularPerturbation/Sensitivity.lean) · 37 public theorems · 5 definitions · 1,477 lines

Flags: 1 formalization caveat

First-order regular perturbation sensitivity, backward adjoint duality, and $\mathcal{O}(\epsilon^2)$ suboptimality of zeroth-order Pontryagin controls for weakly-controlled nonlinear ordinary differential equations \[ x_\epsilon(t) = x_0 + \int_0^t \bigl(f_0(x_\epsilon(s)) + \epsilon\, u(s)\, g(x_\epsilon(s))\bigr)\,ds \] on finite-dimensional real inner product spaces.

**Main definitions**

- `PaperLib.Dynamics.cutoffControlField`: smooth radial bump localization of a controlled vector field.
- `PaperLib.Dynamics.linearVarTraj`: forward linearized variational state trajectory.
- `PaperLib.Dynamics.linearAdjointTraj`: backward linear adjoint trajectory.
- `PaperLib.Dynamics.extremalControlSelector`: pointwise Hamiltonian-maximizing zeroth-order control selector.
- `PaperLib.Dynamics.perturbedTerminalCostSet`: set of terminal costs attained by admissible controls on `[0, T]`.

**Main results**

- `PaperLib.Dynamics.exists_isRegularControlField_cutoffControlField`, `PaperLib.Dynamics.pontryagin_maximum_principle_freeEndpoint_bounded`: smooth radial bump localization and normal free-endpoint Pontryagin Maximum Principle for bounded trajectories.
- `PaperLib.Dynamics.norm_sub_fderiv_le_of_lipschitzOn_fderiv`, `PaperLib.Dynamics.abs_sub_inner_gradient_le_of_lipschitzOn_gradient`: second-order Taylor remainder bounds on convex sets.
- `PaperLib.Dynamics.linearAdjoint_inner_linearVarTraj`: $L^1$-AC adjoint duality pairing.
- `PaperLib.Dynamics.exists_perturbed_expansion_constants`, `PaperLib.Dynamics.exists_bounded_perturbedTraj`, `PaperLib.Dynamics.isMaxOn_extremalControlSelector`, `PaperLib.Dynamics.aestronglyMeasurable_extremalControlSelector`, `PaperLib.Dynamics.extremalControlSelector_Icc_neg_one_one`, `PaperLib.Dynamics.zerothControlCost_sub_le`, `PaperLib.Dynamics.abs_optimalCost_sub_zerothControlCost_le`, `PaperLib.Dynamics.optimalCost_sub_zerothControlCost_isBigO`, `PaperLib.Dynamics.not_isBigO_sq_of_nonoptimal_zerothControl`: uniform $\mathcal{O}(\epsilon)$ and $\mathcal{O}(\epsilon^2)$ state/cost expansions, small-$\epsilon$ trajectory existence, extremal Hamiltonian selection, $\mathcal{O}(\epsilon^2)$ suboptimality, and sharpness.

**Literature-linked results**

- *theorem, narrower than source* — Proves quadratic O(epsilon^2) suboptimality of unperturbed Pontryagin extremal controls in regularly perturbed Mayer problems. (4 declarations; Ralph & Dempe 1995; Halkin 1974)

**Sources**: [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Ralph & Dempe 1995](https://doi.org/10.1007/bf01585934), *Directional derivatives of the solution of a parametric nonlinear program*; [Halkin 1974](https://doi.org/10.2307/1911976), *Necessary Conditions for Optimal Control Problems with Infinite Horizons*


### Secant Interior Penalty Barriers and Multiplier Asymptotics

`PaperLib.Optimization.Control.RegularizedControl.SecantBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RegularizedControl/SecantBarrier.lean) · 48 public theorems · 4 definitions · 738 lines

Flags: 2 formalization caveats

Domain-independent real-analytic foundations for the secant interior penalty barrier `secantPenalty p = (Real.cos (Real.pi / 2 * p))⁻¹` on `(-1, 1)` and the associated a posteriori multiplier estimate `approxSopicMultiplier ρ S P = -ρ * secantPenalty P / S` used in smooth homotopy continuation for state-only path inequality constraints (SOPICs):

1. **Secant penalty, derivatives, and symmetry**: `PaperLib.Optimization.secantPenalty`, `PaperLib.Optimization.secantPenaltyDeriv`, and `PaperLib.Optimization.secantPenaltySecondDeriv`, together with even/odd reflection symmetries, explicit values at `0`, interior cosine positivity, and the sharp lower bound `1 ≤ secantPenalty p` on `(-1, 1)` with equality iff `p = 0`.
2. **Smoothness, strict monotonicity, strict convexity, and blow-up**: analytic `HasDerivAt` identities on `(-1, 1)`, `ContDiffOn ℝ n` regularity for every smoothness order `n`, strict positivity of `secantPenaltySecondDeriv` on `(-1, 1)`, strict monotonicity on `[0, 1)`, strict antitonicity on `(-1, 0]`, strict convexity on `(-1, 1)`, boundary blow-up to `+∞` as `p → 1⁻` and `p → (-1)⁺`, and vanishing scaled penalty `ρ * secantPenalty p → 0` as `ρ → 0`.
3. **A posteriori SOPIC multiplier and active-boundary asymptotic equivalence**: positivity of `PaperLib.Optimization.approxSopicMultiplier ρ S P` on `0 < ρ`, `S < 0`, `P ∈ (-1, 1)`, vanishing limit as `ρ → 0`, and the active-boundary asymptotic equivalence `approxSopicMultiplier ρ S (P S) / (ρ * secantPenaltyDeriv (P S) * P' S) → 1` as `S → 0⁻`, established from one-sided slope limits, left-hand differentiability at `0`, and Lagrange's Mean Value Theorem, and instantiated on both linear (`P S = 1 + S / c`) and fractional-linear (`P S = c / (c - S)`) constraint normalizations.
4. **Concrete and sharpness witnesses**: exact evaluations at `p = 1 / 2` (`secantPenalty (1 / 2)`, `secantPenaltyDeriv (1 / 2)`, and `secantPenaltySecondDeriv (1 / 2)`), together with sharpness counterexamples at `p = 2` (outside `(-1, 1)`), `(S, P) = (1, 1 / 2)` (`S > 0`), and `p = -1 / 2` (outside `[0, 1)`).

**Main definitions**

- `PaperLib.Optimization.secantPenalty`, `PaperLib.Optimization.secantPenaltyDeriv`, `PaperLib.Optimization.secantPenaltySecondDeriv`.
- `PaperLib.Optimization.approxSopicMultiplier`.

**Main results**

- `PaperLib.Optimization.secantPenalty_def`, `PaperLib.Optimization.secantPenalty_zero`, `PaperLib.Optimization.secantPenalty_neg`, `PaperLib.Optimization.cos_pi_div_two_mul_pos`, `PaperLib.Optimization.one_le_secantPenalty`, `PaperLib.Optimization.secantPenalty_pos`, `PaperLib.Optimization.secantPenalty_eq_one_iff`.
- `PaperLib.Optimization.hasDerivAt_secantPenalty`, `PaperLib.Optimization.contDiffOn_secantPenalty`, `PaperLib.Optimization.hasDerivAt_secantPenaltyDeriv`, `PaperLib.Optimization.secantPenaltyDeriv_pos`, `PaperLib.Optimization.secantPenaltySecondDeriv_pos`, `PaperLib.Optimization.strictMonoOn_secantPenalty`, `PaperLib.Optimization.strictAntiOn_secantPenalty`, `PaperLib.Optimization.strictConvexOn_secantPenalty`, `PaperLib.Optimization.tendsto_secantPenalty_nhdsLT_one`, `PaperLib.Optimization.tendsto_secantPenalty_nhdsGT_neg_one`, `PaperLib.Optimization.tendsto_mul_secantPenalty_zero`.
- `PaperLib.Optimization.approxSopicMultiplier_def`, `PaperLib.Optimization.approxSopicMultiplier_pos`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_zero_of_ne_zero`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_zero`.
- `PaperLib.Optimization.tendsto_approxSopicMultiplier_div_deriv_of_slope`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_div_deriv_of_tendsto_slope`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_div_deriv_of_hasDerivWithinAt`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_div_deriv_nhdsLT_zero`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_div_deriv_of_hasDerivAt`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_div_deriv_of_hasDerivAt_nhdsLT_zero`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_div_deriv_linear`, `PaperLib.Optimization.tendsto_approxSopicMultiplier_div_deriv_inv`.
- `PaperLib.Optimization.secantPenalty_half`, `PaperLib.Optimization.secantPenaltyDeriv_half`, `PaperLib.Optimization.secantPenaltySecondDeriv_half`, `PaperLib.Optimization.secantPenalty_two`, `PaperLib.Optimization.approxSopicMultiplier_nonneg_residual_neg`, `PaperLib.Optimization.secantPenalty_zero_lt_neg_half`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Bonnans & Shapiro 2000](https://doi.org/10.1007/978-1-4612-1394-9), *Perturbation Analysis of Optimization Problems*; [Mangasarian & Fromovitz 1967](https://doi.org/10.1016/0022-247x(67)90163-1), *The Fritz John necessary optimality conditions in the presence of equality and inequality constraints*; [Ralph & Dempe 1995](https://doi.org/10.1007/bf01585934), *Directional derivatives of the solution of a parametric nonlinear program*


### $L^2$-Norm Regularization of Sign, Bang-Bang, and Positive-Part Switches

`PaperLib.Optimization.Control.RegularizedControl.Smoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RegularizedControl/Smoothing.lean) · 61 public theorems · 3 definitions · 607 lines

Flags: 1 formalization caveat

This module formalizes (without `sorry`, under standard Lean axioms) the scalar $L^2$-norm smoothing family used in smooth continuation methods for bang-bang and complementarity-constrained optimal control:

1. **Smoothed signum (`PaperLib.Optimization.l2Sign`)**: $\sigma_\rho(s) = s / \sqrt{s^2 + \rho^2}$, its oddness in $s$, evenness in $\rho$, exact signum evaluation at $\rho = 0$, strict interior bounds $(-1, 1)$ for $\rho \neq 0$, global bounds $[-1, 1]$, infinite differentiability, exact first derivative $\rho^2 / (s^2 + \rho^2)^{3/2}$, strict monotonicity for $\rho \neq 0$, parameter-contraction monotonicity in $|\rho|$, and punctured/one-sided limits as $\rho \to 0$.
2. **Smoothed bang-bang control (`PaperLib.Optimization.l2BangBang`)**: affine rescaling $u_\rho(s) = ((u_{\max} + u_{\min}) + (u_{\max} - u_{\min}) \sigma_\rho(s)) / 2$, switch-point midpoint evaluation, strict interior containment in $(u_{\min}, u_{\max})$ for $u_{\min} < u_{\max}$ and $\rho \neq 0$, closed box containment in $[u_{\min}, u_{\max}]$, $C^\infty$ regularity, strict monotonicity, and convergence to $u_{\max}$ ($s > 0$) and $u_{\min}$ ($s < 0$) as $\rho \to 0$.
3. **Smoothed positive part (`PaperLib.Optimization.l2PosPart`)**: $\psi_\rho(s) = (s / 2)(1 + \sigma_\rho(s))$, exact recovery of $\max(0, s)$ at $\rho = 0$, global domination $\psi_\rho(s) \le \max(0, s)$, uniform approximation bound $|\psi_\rho(s) - \max(0, s)| \le |\rho| / 2$ (strict for $\rho \neq 0$), convergence $\psi_\rho(s) \to \max(0, s)$ as $\rho \to 0$, and $C^\infty$ regularity for $\rho \neq 0$.

**Main definitions**

- `PaperLib.Optimization.l2Sign`: $L^2$-norm smoothed signum $\sigma_\rho(s) = s / \sqrt{s^2 + \rho^2}$.
- `PaperLib.Optimization.l2BangBang`: affine smoothed bang-bang control switch $u_\rho(s)$.
- `PaperLib.Optimization.l2PosPart`: $L^2$-norm smoothed positive part $\psi_\rho(s) = (s / 2)(1 + \sigma_\rho(s))$.

**Main results**

- Signum properties: `PaperLib.Optimization.l2Sign_def`, `PaperLib.Optimization.l2Sign_zero`, `PaperLib.Optimization.l2Sign_neg`, `PaperLib.Optimization.l2Sign_neg_left`, `PaperLib.Optimization.l2Sign_zero_left`, `PaperLib.Optimization.l2Sign_zero_left_of_pos`, `PaperLib.Optimization.l2Sign_zero_left_of_neg`, `PaperLib.Optimization.abs_l2Sign_lt_one`, `PaperLib.Optimization.abs_l2Sign_le_one`, `PaperLib.Optimization.contDiff_l2Sign`, `PaperLib.Optimization.hasDerivAt_l2Sign`, `PaperLib.Optimization.strictMono_l2Sign`, `PaperLib.Optimization.tendsto_l2Sign_pos`, `PaperLib.Optimization.tendsto_l2Sign_neg`, `PaperLib.Optimization.tendsto_l2Sign_nhdsGT_pos`, `PaperLib.Optimization.tendsto_l2Sign_nhdsGT_neg`.
- Bang-bang properties: `PaperLib.Optimization.l2BangBang_def`, `PaperLib.Optimization.l2BangBang_zero_switch`, `PaperLib.Optimization.l2BangBang_lt_of_lt`, `PaperLib.Optimization.lt_l2BangBang_of_lt`, `PaperLib.Optimization.l2BangBang_mem_Ioo`, `PaperLib.Optimization.l2BangBang_mem_Icc`, `PaperLib.Optimization.contDiff_l2BangBang`, `PaperLib.Optimization.hasDerivAt_l2BangBang`, `PaperLib.Optimization.strictMono_l2BangBang`, `PaperLib.Optimization.tendsto_l2BangBang_pos`, `PaperLib.Optimization.tendsto_l2BangBang_neg`, `PaperLib.Optimization.tendsto_l2BangBang_nhdsGT_pos`, `PaperLib.Optimization.tendsto_l2BangBang_nhdsGT_neg`.
- Positive-part properties: `PaperLib.Optimization.l2PosPart_def`, `PaperLib.Optimization.l2PosPart_zero_left`, `PaperLib.Optimization.l2PosPart_zero_right`, `PaperLib.Optimization.l2PosPart_le_max`, `PaperLib.Optimization.abs_l2PosPart_sub_max_le`, `PaperLib.Optimization.abs_l2PosPart_sub_max_lt`, `PaperLib.Optimization.forall_abs_l2PosPart_sub_max_lt`, `PaperLib.Optimization.tendsto_l2PosPart`, `PaperLib.Optimization.contDiff_l2PosPart`, `PaperLib.Optimization.hasDerivAt_l2PosPart`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*


### Closed-Form Linear Minimization over Spherical Caps

`PaperLib.Optimization.Control.RegularizedControl.SphericalCap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RegularizedControl/SphericalCap.lean) · 63 public theorems · 10 definitions · 1,041 lines

Flags: 2 formalization caveats

Domain-independent coordinate-free theory for minimizing a linear functional `α ↦ ⟪p, α⟫` over a closed spherical cap `sphericalCap e δMax = {α : E | ‖α‖ = 1 ∧ Real.cos δMax ≤ ⟪e, α⟫}` in an arbitrary real inner product space `E`, where `‖e‖ = 1` and `δMax ∈ (0, π)`:

1. **Orthogonal decomposition and cap definition**: `PaperLib.Optimization.capParallel`, `PaperLib.Optimization.capPerp`, and `PaperLib.Optimization.sphericalCap`, together with Pythagorean norm decomposition `‖p‖ ^ 2 = capParallel e p ^ 2 + ‖capPerp e p‖ ^ 2` and monotonicity of caps.
2. **Closed-form switch, multiplier, and minimizer**: `PaperLib.Optimization.sphericalCapSwitch`, `PaperLib.Optimization.sphericalCapMultiplier`, `PaperLib.Optimization.sphericalCapMinimizerVec`, and `PaperLib.Optimization.sphericalCapMinimizer`, together with positive-scaling homogeneity.
3. **Geometric switching equivalence**: exact equivalence `sphericalCapSwitch e δMax p ≤ 0 ↔ -(‖p‖⁻¹ • p) ∈ sphericalCap e δMax` across all three angular regimes `δMax < π / 2`, `δMax = π / 2`, and `δMax > π / 2`.
4. **Nondegeneracy, feasibility, global optimality, and uniqueness**: necessary and sufficient nondegeneracy `sphericalCapMinimizerVec e δMax p ≠ 0 ↔ capPerp e p ≠ 0 ∨ capParallel e p < 0`, cap membership, active-boundary equation `⟪e, α*⟫ = Real.cos δMax` when `0 ≤ S` and `capPerp e p ≠ 0`, exact dual-gap identity `⟪p, α⟫ - ⟪p, α*⟫ = ‖w‖ * (1 - ⟪α*, α⟫) + μ* * (⟪e, α⟫ - ⟪e, α*⟫)`, strict global optimality and uniqueness, and characterization of degenerate-ray rim minimizers.
5. **KKT equivalence and scaling invariance**: primal-dual KKT stationarity and complementarity for minimizing `T * ⟪p, α⟫` (`T > 0`) on `sphericalCap e δMax`, showing independence of `T`.
6. **Smooth $L^2$-regularized continuation**: `PaperLib.Optimization.regSphericalCapMultiplier`, `PaperLib.Optimization.regSphericalCapMinimizerVec`, and `PaperLib.Optimization.regSphericalCapMinimizer` built from `PaperLib.Optimization.l2PosPart`, with convergence to the nonsmooth multiplier and minimizer as `ρ → 0`.

**Main definitions**

- `PaperLib.Optimization.capParallel`: parallel component `⟪e, p⟫` of `p` along axis `e`.
- `PaperLib.Optimization.capPerp`: orthogonal component `p - capParallel e p • e`.
- `PaperLib.Optimization.sphericalCap`: closed spherical cap `{α : E | ‖α‖ = 1 ∧ Real.cos δMax ≤ ⟪e, α⟫}`.
- `PaperLib.Optimization.sphericalCapSwitch`: switching function `capParallel e p + Real.cot δMax * ‖capPerp e p‖`.
- `PaperLib.Optimization.sphericalCapMultiplier`: Lagrange multiplier `max 0 (S_δ(p))`.
- `PaperLib.Optimization.sphericalCapMinimizerVec`: unnormalized minimizer vector `-(p - μ*(p) • e)`.
- `PaperLib.Optimization.sphericalCapMinimizer`: unit spherical-cap minimizer `‖w(p)‖⁻¹ • w(p)`.
- `PaperLib.Optimization.regSphericalCapMultiplier`: $L^2$-smoothed multiplier `l2PosPart ρ (S_δ(p))`.
- `PaperLib.Optimization.regSphericalCapMinimizerVec`: $L^2$-smoothed minimizer vector.
- `PaperLib.Optimization.regSphericalCapMinimizer`: $L^2$-smoothed normalized direction.

**Main results**

- Orthogonal decomposition and cap properties: `PaperLib.Optimization.inner_capPerp_left`, `PaperLib.Optimization.norm_sq_eq_capParallel_sq_add_norm_sq_capPerp`, `PaperLib.Optimization.self_mem_sphericalCap`, `PaperLib.Optimization.sphericalCap_mono`.
- Switching and feasibility: `PaperLib.Optimization.sphericalCapSwitch_le_zero_iff`, `PaperLib.Optimization.sphericalCapMinimizerVec_ne_zero_iff`, `PaperLib.Optimization.norm_sphericalCapMinimizer_eq_one`, `PaperLib.Optimization.inner_sphericalCapMinimizer_eq_cos`, `PaperLib.Optimization.sphericalCapMinimizer_mem`, `PaperLib.Optimization.sphericalCapMinimizer_eq_neg_inv_smul_of_nonpos`.
- Global optimality and uniqueness: `PaperLib.Optimization.inner_sub_inner_sphericalCapMinimizer`, `PaperLib.Optimization.isMinOn_sphericalCapMinimizer`, `PaperLib.Optimization.inner_sphericalCapMinimizer_lt_of_ne`, `PaperLib.Optimization.eq_sphericalCapMinimizer_of_isMinOn`, `PaperLib.Optimization.isMinOn_sphericalCap_degenerate_rim`.
- KKT and scaling invariance: `PaperLib.Optimization.sphericalCapMinimizer_kkt_stationarity`, `PaperLib.Optimization.sphericalCapMinimizer_kkt_complementarity`, `PaperLib.Optimization.isMinOn_smul_sphericalCap`, `PaperLib.Optimization.sphericalCapMinimizer_smul`.
- Regularized convergence: `PaperLib.Optimization.tendsto_regSphericalCapMultiplier`, `PaperLib.Optimization.tendsto_regSphericalCapMinimizerVec`, `PaperLib.Optimization.tendsto_regSphericalCapMinimizer`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*; [Mangasarian & Fromovitz 1967](https://doi.org/10.1016/0022-247x(67)90163-1), *The Fritz John necessary optimality conditions in the presence of equality and inequality constraints*


### LVLH Rotating Frame, ECI–Hill Transformations, and Hill–Clohessy–Wiltshire Dynamics

`PaperLib.Optimization.Control.RelativeFrame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RelativeFrame.lean) · 60 public theorems · 12 definitions · 1,034 lines

Coordinate-exact theory of the Local-Vertical Local-Horizontal (LVLH, or Hill) rotating frame on $\mathbb{R}^3$ (`Fin 3 → ℝ`, bridged to `EuclideanSpace ℝ (Fin 3)` via `PaperLib.Dynamics.vecNorm_eq_euclideanSpace_norm`) attached to a circular equatorial reference orbit of radius `r₀` and mean motion `n`, together with ECI ↔ Hill state transformations, moving-frame transport identities, exact nonlinear Hill equations of motion, and a quantitative quadratic linearization error bound relative to the linearized Clohessy–Wiltshire system. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Dynamics.lvlhRadialUnit`, `Dynamics.lvlhAlongTrackUnit`, `Dynamics.lvlhCrossTrackUnit`: orthonormal triad vectors of the planar LVLH frame.
- `Dynamics.lvlhFrame`, `Dynamics.lvlhAngularVel`: attitude matrix $R_{\mathrm{LVLH}}(n, t) \in \mathrm{SO}(3)$ and constant angular velocity vector $\Omega_{\mathrm{LVLH}}(n) = (0, 0, n)^\top$.
- `Dynamics.eciPosOfHill`, `Dynamics.eciVelOfHill`, `Dynamics.hillPosOfEci`, `Dynamics.hillVelOfEci`, `Dynamics.hillToEciEquiv`: coordinate transformations and phase-space equivalence between Hill relative coordinates and inertial ECI coordinates.
- `Dynamics.exactHillDrift`, `Dynamics.linearHillDrift`: exact nonlinear Hill relative-motion drift and linearized Clohessy–Wiltshire drift vector fields.

**Main results**

- `Dynamics.circularEquatorialPos_eq_smul_lvlhRadialUnit`, `Dynamics.circularEquatorialVel_eq_smul_lvlhAlongTrackUnit`: reference orbit triad alignment.
- `Dynamics.lvlhFrame_zero`, `Dynamics.lvlhFrame_add`, `Dynamics.lvlhFrame_transpose_eq_neg`, `Dynamics.lvlhFrame_mem_specialOrthogonalGroup`, `Dynamics.hasDerivAt_lvlhFrame`, `Dynamics.bodyAngularVel_lvlhFrame`, `Dynamics.spatialAngularVel_lvlhFrame`: $\mathrm{SO}(3)$ group structure, entrywise derivative, and angular velocity of `Dynamics.lvlhFrame`.
- `Dynamics.hillPosOfEci_eciPosOfHill`, `Dynamics.eciPosOfHill_hillPosOfEci`, `Dynamics.hillVelOfEci_eciOfHill`, `Dynamics.eciVelOfHill_hillOfEci`, `Dynamics.vecNorm_eciPosOfHill`: mutual invertibility and time-independent orbital radius formula.
- `Dynamics.hasDerivAt_eciPosOfHill`, `Dynamics.hasDerivAt_eciVelOfHill`: first- and second-order moving-frame transport formulas along LVLH curves.
- `Dynamics.hasDerivAt_eci_twoBody_thrust_iff_exactHill`, `Dynamics.isTwoBodySolOn_circularEquatorial_of_zero_hill`: exact ECI–Hill trajectory equivalence and equilibrium property of the zero relative state.
- `Dynamics.cwGenerator_mulVec_eq`, `Dynamics.exactHillDrift_zero_eq_linearHillDrift`, `Dynamics.vecNorm_exactHillDrift_sub_linearHillDrift_le`: bridge to `Dynamics.cwGenerator`, reference-orbit exactness, and quadratic linearization remainder bound.
- `Dynamics.exactHillDrift_zero_witness`, `Dynamics.exactHillDrift_ne_linearHillDrift_at_r0`, `Dynamics.exactHillDrift_sub_linearHillDrift_half_witness`: concrete evaluation and sharpness checks.

**Sources**: [Siegel & Moser 1971](https://doi.org/10.1007/978-3-642-87284-6), *Lectures on Celestial Mechanics*; [Arnold, Kozlov & Neishtadt 2006](https://doi.org/10.1007/978-3-540-48926-9), *Mathematical Aspects of Classical and Celestial Mechanics*; [Starek, Schmerling, Maher et al. 2016](https://doi.org/10.2514/1.g001913), *Fast, Safe, Propellant-Efficient Spacecraft Motion Planning Under Clohessy-Wiltshire-Hill Dynamics*; [Walker, Ireland & Owens 1985](https://doi.org/10.1007/bf01227493), *A set modified equinoctial orbit elements*


### Discrete-Time Behavioral Representations and Laurent Shift Operators

`PaperLib.Optimization.Control.Representation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Representation.lean) · 81 public theorems · 15 definitions · 1,328 lines

Reusable algebraic infrastructure for discrete-time linear shift-invariant behavioral control systems over univariate Laurent polynomial rings `R[T;T⁻¹]` acting on trajectories `ℤ → (ι → R)`:

1. **Shift and scalar Laurent operators**: shift automorphisms `seqShift`, `seqShiftLM`, `seqShiftUnit`, the algebra map `laurentOpAlgHom`, the scalar operator `laurentOp`, its finite-sum expansion, and Dirac-delta faithfulness (`laurentOp_eq_zero_iff`).
2. **Matrix Laurent operators, behaviors, and unimodularity**: `laurentMatrixOp`, `laurentMatrixOpEquiv`, reciprocal adjoint `laurentAdjointMat`, `kernelBehavior`, `imageBehavior`, `IsControllableBehavior`, and `IsUnimodularLaurent`.
3. **PID structure, surjectivity, and kernel dimension over a field**: `isPrincipalIdealRing_laurentPolynomial`, `surjective_laurentOp_of_ne_zero`, `kerLaurentOpEquivFin`, `finiteDimensional_ker_laurentOp`, `finrank_ker_laurentOp`, and `not_finite_ker_laurentOp_zero`.
4. **Smith normal form decomposition and adjoint finiteness**: `exists_behavioral_decomposition`, `controllable_subbehavior_le`, `controllable_subbehavior_unique`, `finiteDimensional_kernelBehavior_iff_injective_mulVec`, `finiteDimensional_kernelBehavior_of_injective_mulVec`, and `finiteDimensional_kernelBehavior_laurentAdjointMat_of_injective_vecMul`.
5. **Concrete witnesses over `ℝ`**: unimodular vs non-unimodular matrices, nontrivial autonomous-plus-controllable decomposition, and full-row-rank vs rank-deficient adjoint kernels.

**Main declarations**

- `PaperLib.BehavioralControl.seqShift`, `PaperLib.BehavioralControl.seqShiftLM`, `PaperLib.BehavioralControl.seqShiftUnit`
- `PaperLib.BehavioralControl.laurentOpAlgHom`, `PaperLib.BehavioralControl.laurentOp`, `PaperLib.BehavioralControl.laurentOp_apply`, `PaperLib.BehavioralControl.laurentOp_eq_zero_iff`
- `PaperLib.BehavioralControl.laurentMatrixOp`, `PaperLib.BehavioralControl.laurentMatrixOpEquiv`, `PaperLib.BehavioralControl.laurentAdjointMat`
- `PaperLib.BehavioralControl.kernelBehavior`, `PaperLib.BehavioralControl.imageBehavior`, `PaperLib.BehavioralControl.IsControllableBehavior`, `PaperLib.BehavioralControl.IsUnimodularLaurent`, `PaperLib.BehavioralControl.isUnimodularLaurent_iff_exists_monomial`
- `PaperLib.BehavioralControl.isPrincipalIdealRing_laurentPolynomial`, `PaperLib.BehavioralControl.surjective_laurentOp_of_ne_zero`, `PaperLib.BehavioralControl.kerLaurentOpEquivFin`, `PaperLib.BehavioralControl.finiteDimensional_ker_laurentOp`, `PaperLib.BehavioralControl.finrank_ker_laurentOp`, `PaperLib.BehavioralControl.not_finite_ker_laurentOp_zero`
- `PaperLib.BehavioralControl.exists_behavioral_decomposition`, `PaperLib.BehavioralControl.controllable_subbehavior_le`, `PaperLib.BehavioralControl.controllable_subbehavior_unique`, `PaperLib.BehavioralControl.finiteDimensional_kernelBehavior_iff_injective_mulVec`, `PaperLib.BehavioralControl.finiteDimensional_kernelBehavior_of_injective_mulVec`, `PaperLib.BehavioralControl.finiteDimensional_kernelBehavior_laurentAdjointMat_of_injective_vecMul`

**Sources**: [Van Overschee & De Moor 1996](https://doi.org/10.1007/978-1-4613-0465-4), *Subspace Identification for Linear Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Willems 1986](https://doi.org/10.1016/0005-1098(86)90066-x), *From time series to linear system—Part I. Finite dimensional linear time invariant systems*; [Willems 1986](https://doi.org/10.1016/0005-1098(86)90005-1), *From time series to linear system—Part II. Exact modelling*; [Willems 1987](https://doi.org/10.1016/0005-1098(87)90120-8), *From time series to linear system—Part III*


### Graph-Block-Banded Matrices, Spatial Exponential Decay, and Banded Neumann Inverses

`PaperLib.Optimization.Control.Riccati.BandedInverseDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/BandedInverseDecay.lean) · 58 public theorems · 8 definitions · 1,337 lines

This module develops graph-block-banded matrices (`Matrix.IsGraphBlockBanded`), spatial exponential decay (`Matrix.HasSpatialExpDecay`) in the Euclidean spectral operator norm, closed-ball volume growth on bounded-outdegree digraphs (`Matrix.digraphClosedBall`), and network-size-independent Neumann-series off-diagonal exponential decay for inverses of graph-banded positive-definite and uniformly well-conditioned matrices:

1. **Graph-block-banded matrices and spatial exponential decay (`IsGraphBlockBanded`, `HasSpatialExpDecay`)**: block-bandedness with respect to `Digraph.edist`, closure under ring operations and transposition on symmetric digraphs, `HasSpatialExpDecay` in `Matrix.Norms.L2Operator`, closure under linear combinations, transposition, and entrywise limits (`HasSpatialExpDecay.of_tendsto`).
2. **Closed-ball volume growth, banded-SED products, and Neumann inverse decay**: degree-based exponential closed-ball bound `(Δ + 1) ^ r`, banded-times-SED multiplication without decay-rate loss (`IsGraphBlockBanded.mul_hasSpatialExpDecay`, `HasSpatialExpDecay.mul_isGraphBlockBanded`), convergent banded power-series decay (`IsGraphBlockBanded.hasSpatialExpDecay_tsum_pow`), positive-definite Neumann contraction (`posDef_inv_eq_neumann_tsum`), and network-size-independent spatial exponential decay of `S⁻¹` (`IsGraphBlockBanded.hasSpatialExpDecay_inv_of_posDef`) and of `H⁻¹ = (Hᵀ * H)⁻¹ * Hᵀ` for uniformly well-conditioned banded square matrices (`IsGraphBlockBanded.hasSpatialExpDecay_inv_of_norm_bounds`), plus Loewner monotonicity of the Euclidean spectral operator norm and Schur power-norm bounds.
3. **Concrete non-vacuity and sharpness witnesses**: `Fin 3` path-graph positive and negative witnesses for `IsGraphBlockBanded` and `HasSpatialExpDecay` (including disconnected unreachable-block vanishing).

**Main declarations**

- `Matrix.IsGraphBlockBanded`, `Matrix.isGraphBlockBanded_def`, `Matrix.isGraphBlockBanded_iff`, `Matrix.sigmaBlock_mul`, `Matrix.IsGraphBlockBanded.mul`, `Matrix.IsGraphBlockBanded.pow`
- `Matrix.HasSpatialExpDecay`, `Matrix.hasSpatialExpDecay_def`, `Matrix.hasSpatialExpDecay_iff`, `Matrix.HasSpatialExpDecay.of_tendsto`
- `Matrix.digraphClosedBall`, `Matrix.card_digraphClosedBall_le_pow`, `Matrix.IsGraphBlockBanded.mul_hasSpatialExpDecay`, `Matrix.HasSpatialExpDecay.mul_isGraphBlockBanded`, `Matrix.IsGraphBlockBanded.hasSpatialExpDecay_tsum_pow`, `Matrix.posDef_inv_eq_neumann_tsum`, `Matrix.IsGraphBlockBanded.hasSpatialExpDecay_inv_of_posDef`, `Matrix.IsGraphBlockBanded.hasSpatialExpDecay_inv_of_norm_bounds`
- `Matrix.PosSemidef.l2_opNorm_le_of_posSemidef_sub`, `Matrix.IsSchurStable.exists_l2_opNorm_pow_bound`
- `Matrix.exists_isGraphBlockBanded_and_not_fin_three`, `Matrix.exists_hasSpatialExpDecay_and_not_fin_three`

**Literature-linked results**

- *theorem, close match* — Algebraic closure of graph-banded and exponentially decaying matrices, exponential growth bound for digraph balls, and causal/anticausal geometric convolution estimates. (6 declarations; Demko, Moss & Smith 1984)

**Sources**: [Demko, Moss & Smith 1984](https://doi.org/10.1090/s0025-5718-1984-0758197-9), *Decay Rates for Inverses of Band Matrices*; [Demko 1977](https://doi.org/10.1137/0714041), *Inverses of Band Matrices and Local Convergence of Spline Projections*; [Shin, Anitescu & Zavala 2022](https://doi.org/10.1137/21m1391079), *Exponential Decay of Sensitivity in Graph-Structured Nonlinear Programs*


### Discrete-Time Riccati Operator, Completion of Squares, and Loewner Monotonicity

`PaperLib.Optimization.Control.Riccati.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/Basic.lean) · 33 public theorems · 6 definitions · 503 lines

Core definitions and single-step algebraic foundations for discrete-time linear-quadratic regulation (LQR) and the discrete-time algebraic Riccati equation (DARE) on canonical `Matrix` carriers over $\mathbb{R}$, handling empty index types (`IsEmpty n`, `IsEmpty m`, `IsEmpty p`) without extra hypotheses:

- Observable semidefinite Stein positivity bridge (`Matrix.posDef_of_isSchurStable_of_posSemidef_steinLinearMap_sub_of_isObservable`).
- The LQR control-Hessian `Matrix.lqrControlHessian`, Kalman–LQR feedback gain `Matrix.lqrGain`, discrete-time Riccati operator `Matrix.riccatiStep`, stabilizing DARE predicate `Matrix.IsStabilizingDARE`, finite-horizon LQR cost functional `Matrix.lqrFiniteCost`, and backward Riccati value iteration `Matrix.riccatiIter`.
- Single-step completion of squares, stabilized Joseph representation, Loewner monotonicity of `Matrix.riccatiStep` and zero-initialized `Matrix.riccatiIter`, Stein equation along DARE solutions, and finite-horizon telescoping identities.

**Main declarations**

- `Matrix.posDef_of_isSchurStable_of_posSemidef_steinLinearMap_sub_of_isObservable`.
- `Matrix.lqrControlHessian`, `Matrix.lqrGain`, `Matrix.riccatiStep`, `Matrix.IsStabilizingDARE`, `Matrix.lqrFiniteCost`, `Matrix.riccatiIter`.
- `Matrix.posDef_lqrControlHessian`, `Matrix.isUnit_lqrControlHessian`, `Matrix.posDef_inv_lqrControlHessian`, `Matrix.lqr_step_completion_of_squares`, `Matrix.le_lqr_step_cost`, `Matrix.lqr_step_cost_eq_iff`, `Matrix.lqr_matrix_joseph_completion_of_squares`, `Matrix.riccatiStep_eq_joseph`, `Matrix.posSemidef_riccatiStep`, `Matrix.posSemidef_riccatiIter`, `Matrix.posSemidef_riccatiStep_sub_riccatiStep`, `Matrix.posSemidef_riccatiIter_succ_sub`, `Matrix.steinLinearMap_of_dare`, `Matrix.sum_stageCost_eq_of_dare`.

**Literature-linked results**

- *theorem, close match* — Joseph-form completion of squares, positive semidefiniteness and Loewner monotonicity of the discrete Riccati operator, and telescoping stage-cost identity. (8 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Bittanti, Laub & Willems 1991](https://doi.org/10.1007/978-3-642-58223-3), *The Riccati Equation*


### Discrete-Time Transfer Matrices, Unit-Circle Resolvent Invertibility, and Parseval Bounds

`PaperLib.Optimization.Control.Riccati.BoundedRealParseval` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/BoundedRealParseval.lean) · 8 public theorems · 2 definitions · 516 lines

Discrete-time frequency-response transfer matrices $G(e^{i\theta}) = C(e^{i\theta} I - A)^{-1} B + D$, unit-circle invertibility and continuity of the resolvent for Schur-stable matrices, compact uniform frequency-response bounds, and finite-horizon forced/unforced energy bounds via Parseval's identity and truncated resolvent polynomials.

**Main declarations**

- `Matrix.discreteTransferMatrix`, `Matrix.discreteTransferMatrix_def`, `Matrix.discreteTransferMatrix_apply`.
- `Matrix.isUnit_exp_smul_sub_of_tendsto_pow_zero`, `Matrix.isUnit_exp_smul_sub_of_isSchurStable`, `Matrix.continuous_exp_smul_sub_inv`.
- `Matrix.sum_forced_norm_sq_le`, `Matrix.sum_unforced_norm_sq_le`, `Matrix.forall_freq_bound_of_compact`.

**Literature-linked results**

- *theorem, close match* — Unit-circle invertibility and continuity of the resolvent for Schur-stable matrices and finite-horizon forced/unforced energy bounds via Parseval's identity. (5 declarations; Kailath 1980)

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Youla, Castriota & Carlin 1959](https://doi.org/10.1109/tct.1959.1086518), *Bounded Real Scattering Matrices and the Foundations of Linear Passive Network Theory*


### Complex Bounded Real KYP Lemma, Kronecker Lifting, and Boundary Sharpness

`PaperLib.Optimization.Control.Riccati.ComplexBoundedReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/ComplexBoundedReal.lean) · 5 public theorems · 4 definitions · 796 lines

This module extends the strict discrete-time bounded real Kalman–Yakubovich–Popov (KYP) lemma to complex state-space realizations via $2n \times 2n$ realification and $J$-invariant averaging, derives dimension-independent Kronecker state replications over arbitrary (possibly empty) finite index types `d`, and proves sharpness at unit gain ($\gamma = 1$) on `Fin 1`.

**Main results**

- `Matrix.exists_discreteBoundedReal_kyp_complex`: complex discrete-time bounded real KYP lemma for Schur-stable realizations with strict unit-circle gain $\gamma < 1$.
- `Matrix.discreteBoundedReal_kyp_kronecker`: dimension-independent Kronecker lifting of real strict discrete-time bounded real KYP solutions by `⊗ₖ (1 : Matrix d d ℝ)`.
- `Matrix.discreteBoundedReal_kyp_complex_kronecker`: dimension-independent Kronecker lifting of complex strict discrete-time bounded real KYP solutions by `⊗ₖ (1 : Matrix d d ℂ)`.
- `Matrix.not_discreteBoundedReal_kyp_fin_one_sharpness`: unit-gain (`γ = 1`) sharpness result on `Fin 1` showing `(A, B, C, D) = (0, 1, 1, 0)` admits no strict KYP solution.

**Literature-linked results**

- *theorem, close match* — Complex discrete-time bounded real KYP lemma via realification and J-invariant averaging, Kronecker-lifted state replications, and scalar sharpness witnesses. (5 declarations; Rantzer 2015)

**Sources**: [Rantzer 2015](https://doi.org/10.1109/tac.2015.2465571), *On the Kalman-Yakubovich-Popov Lemma for Positive Systems*; [Curtain 1996](https://doi.org/10.1016/0167-6911(95)00045-3), *The Kalman-Yakubovich-Popov Lemma for Pritchard-Salamon systems*


### Continuous-Time Algebraic Riccati Equations, State-Dependent Sensitivity, and Saturating Penalties

`PaperLib.Optimization.Control.Riccati.ContinuousAlgebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/ContinuousAlgebraic.lean) · 70 public theorems · 14 definitions · 1,007 lines

Continuous-time LQR and control-affine HJB theory, continuous-time algebraic Riccati equations (CARE), state-dependent parameter sensitivity, and saturating control penalties over `ℝ`:

1. Unconstrained quadratic HJB Hamiltonian minimization (`Matrix.quadAffineHamiltonian`, `Matrix.quadAffineMinimizer`, completion of squares, `IsLeast`, and `sInf` equivalence).
2. CARE (`Matrix.careResidual`, `Matrix.careGain`, `Matrix.careClosedLoop`, `Matrix.IsContinuousARE`, `Matrix.IsStabilizingCARE`), HJB-to-CARE reduction, trajectory derivative and `[0, T]` integral completion of squares, difference Sylvester identity, uniqueness of `Matrix.IsStabilizingCARE`, state-dependent quadratic form gradient, and smooth CARE parameter sensitivity.
3. Saturating `tanh`/`artanh` control penalties (`Real.tanhClamp`, `Real.artanhUnclamp`, `Real.artanhPenalty`, `Real.separableArtanhPenalty`, `Real.separableTanhMinimizer`), closed-form antiderivative, strict convexity, and Legendre–Pontryagin minimization.
4. Concrete `[Nontrivial]` `Fin 2` and `ℝ` witnesses.

**Main declarations**

- `Matrix.quadAffineHamiltonian`, `Matrix.quadAffineMinimizer`, `Matrix.quadAffineHamiltonian_eq_completion_of_squares`, `Matrix.quadAffineHamiltonian_minimizer`, `Matrix.quadAffineHamiltonian_minimizer_le`, `Matrix.quadAffineHamiltonian_eq_minimizer_iff`, `Matrix.isLeast_range_quadAffineHamiltonian`, `Matrix.sInf_range_quadAffineHamiltonian`.
- `Matrix.careResidual`, `Matrix.careGain`, `Matrix.careClosedLoop`, `Matrix.IsContinuousARE`, `Matrix.IsStabilizingCARE`, `Matrix.quadAffineMinimizer_two_smul_mulVec`, `Matrix.reducedHamiltonian_two_smul_eq_careResidual`, `Matrix.hasDerivAt_quadForm_of_hasDerivAt_trajectory`, `Matrix.integral_stageCost_eq_of_isContinuousARE`, `Matrix.careClosedLoop_sub_sylvester_eq_zero`, `Matrix.eq_of_isStabilizingCARE`, `Matrix.hasDerivAt_update_quadForm`, `Matrix.care_sensitivity_sylvester`, `Matrix.care_sensitivity_sylvester_const_stateCost`, `Matrix.transpose_sub_mul_eq_careClosedLoop_transpose`, `Matrix.existsUnique_care_sensitivity_of_isHurwitzStable`, `Matrix.existsUnique_care_sensitivity_of_isStrictlyAccretive`, `Matrix.care_sensitivity_eq_zero_of_isHurwitzStable`, `Matrix.care_sensitivity_eq_zero_of_isStrictlyAccretive`.
- `Real.tanhClamp`, `Real.artanhUnclamp`, `Real.artanhPenalty`, `Real.strictMono_tanhClamp`, `Real.bijOn_tanhClamp`, `Real.hasDerivAt_tanhClamp`, `Real.artanhPenalty_eq_closed_form`, `Real.hasDerivAt_artanhPenalty`, `Real.artanhPenalty_nonneg`, `Real.artanhPenalty_eq_zero_iff`, `Real.artanhPenalty_neg`, `Real.strictConvexOn_artanhPenalty`, `Real.legendre_artanhPenalty_le`, `Real.legendre_artanhPenalty_eq_iff`, `Real.separableArtanhPenalty`, `Real.separableTanhMinimizer`, `Real.legendre_separableArtanhPenalty_le`, `Real.legendre_separableArtanhPenalty_eq_iff`.
- `Matrix.isStabilizingCARE_sqrtTwo_smul_one_fin_two`, `Matrix.isContinuousARE_neg_sqrtTwo_smul_one_fin_two`, `Matrix.not_isStabilizingCARE_neg_sqrtTwo_smul_one_fin_two`, `Matrix.exists_isStabilizingCARE_and_not_fin_two`, `Matrix.care_sensitivity_fin_two_witness`, `Real.artanhPenalty_legendre_witness`.

**Literature-linked results**

- *theorem, close match* — Unconstrained quadratic HJB minimization, uniqueness of CARE parameter sensitivity via Hurwitz Lyapunov equations, and Legendre-Fenchel optimality of saturating artanh penalties. (6 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*


### Continuous-Time Stabilizability, Lyapunov Positivity, and Kleinman–Newton CARE Existence

`PaperLib.Optimization.Control.Riccati.ContinuousExistence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/ContinuousExistence.lean) · 35 public theorems · 2 definitions · 1,225 lines

This module develops the existence, uniqueness, strict positive definiteness, and Loewner comparison theory for continuous-time algebraic Riccati equations (CARE) over `ℝ`, together with continuous-time stabilizability, detectability, and Lyapunov stability/positivity criteria on arbitrary finite index types:

1. **Continuous-time stabilizability, detectability, and spectral-shift invariance**:
- `Matrix.IsContinuousStabilizable` and `Matrix.IsContinuousDetectable` with complete `_def`, `@[simp, grind =] _iff`, Hurwitz-triviality, and transpose-duality APIs (`Matrix.isContinuousDetectable_iff_isContinuousStabilizable_transpose`, `Matrix.isContinuousStabilizable_iff_isContinuousDetectable_transpose`).
- Spectral-shift Hurwitz criteria (`Matrix.isHurwitzStable_add_smul_one_iff`, `Matrix.isHurwitzStable_add_smul_one_of_lt`), plus shift, negation, and nonzero-scaling invariance of `Matrix.IsObservable`, `Matrix.IsControllable`, `Matrix.IsContinuousStabilizable`, and `Matrix.IsContinuousDetectable`.
- Kleinman–Bass Gramian feedback proof of `Matrix.IsControllable.isContinuousStabilizable` and transpose-dual `Matrix.IsObservable.isContinuousDetectable`.
2. **Continuous-time Lyapunov stability, monotonicity, and positivity criteria**:
- Strict Lyapunov Hurwitz criteria (`Matrix.isHurwitzStable_of_posDef_lyapunov`, `Matrix.isHurwitzStable_of_posDef_lyapunov_right`).
- Detectable semidefinite Lyapunov stability (`Matrix.isHurwitzStable_of_posSemidef_lyapunov_of_isContinuousDetectable`).
- Hurwitz Lyapunov monotonicity/positivity (`Matrix.IsHurwitzStable.posSemidef_of_lyapunov_nonpos`, `Matrix.IsHurwitzStable.posSemidef_of_lyapunov_right_nonpos`, `Matrix.posDef_of_isHurwitzStable_of_posSemidef_lyapunov_of_isObservable`).
3. **CARE stabilization, Riccati comparison, Kleinman–Newton existence, and filtering duality**:
- Detectable CARE closed-loop stabilization (`Matrix.isHurwitzStable_careClosedLoop_of_posSemidef_residual_nonpos`).
- Riccati Loewner comparison theorems (`Matrix.posSemidef_sub_of_isContinuousARE_of_lyapunov_feedback`, `Matrix.posSemidef_sub_of_isStabilizingCARE_of_isHurwitzStable_residual_nonpos`, `Matrix.posSemidef_sub_of_isStabilizingCARE_of_residual_nonpos`).
- Kleinman–Newton CARE existence, uniqueness, and strict positive definiteness (`Matrix.existsUnique_isStabilizingCARE_of_isContinuousStabilizable`, `Matrix.existsUnique_posDef_isContinuousARE_of_isObservable`, and the dual filtering CARE theorem `Matrix.existsUnique_posDef_dualCARE_of_isControllable`).
4. **Concrete `Fin 2` witnesses**:
- Positive witness: controllable and observable `Fin 2` CARE existence, positive definiteness, and Riccati comparison.
- Sharpness witness: stabilizable-but-not-controllable `Fin 2` pair where a spectral shift destroys stabilizability and eliminates all positive semidefinite CARE solutions.

**Main declarations**

- `Matrix.IsContinuousStabilizable`, `Matrix.isContinuousStabilizable_def`, `Matrix.isContinuousStabilizable_iff`, `Matrix.IsHurwitzStable.isContinuousStabilizable`, `Matrix.IsContinuousDetectable`, `Matrix.isContinuousDetectable_def`, `Matrix.isContinuousDetectable_iff`, `Matrix.IsHurwitzStable.isContinuousDetectable`, `Matrix.isContinuousDetectable_iff_isContinuousStabilizable_transpose`, `Matrix.isContinuousStabilizable_iff_isContinuousDetectable_transpose`.
- `Matrix.isHurwitzStable_add_smul_one_iff`, `Matrix.isHurwitzStable_add_smul_one_of_lt`, `Matrix.isObservable_add_smul_one_iff`, `Matrix.isControllable_add_smul_one_iff`, `Matrix.isObservable_neg_iff`, `Matrix.isControllable_neg_iff`, `Matrix.isObservable_smul_right_iff`, `Matrix.isControllable_smul_right_iff`, `Matrix.isContinuousStabilizable_smul_right_iff`, `Matrix.isContinuousDetectable_smul_right_iff`, `Matrix.IsControllable.isContinuousStabilizable`, `Matrix.IsObservable.isContinuousDetectable`.
- `Matrix.isHurwitzStable_of_posDef_lyapunov`, `Matrix.isHurwitzStable_of_posDef_lyapunov_right`, `Matrix.isHurwitzStable_of_posSemidef_lyapunov_of_isContinuousDetectable`, `Matrix.IsHurwitzStable.posSemidef_of_lyapunov_nonpos`, `Matrix.IsHurwitzStable.posSemidef_of_lyapunov_right_nonpos`, `Matrix.posDef_of_isHurwitzStable_of_posSemidef_lyapunov_of_isObservable`.
- `Matrix.isHurwitzStable_careClosedLoop_of_posSemidef_residual_nonpos`, `Matrix.posSemidef_sub_of_isContinuousARE_of_lyapunov_feedback`, `Matrix.posSemidef_sub_of_isStabilizingCARE_of_isHurwitzStable_residual_nonpos`, `Matrix.posSemidef_sub_of_isStabilizingCARE_of_residual_nonpos`, `Matrix.existsUnique_isStabilizingCARE_of_isContinuousStabilizable`, `Matrix.existsUnique_posDef_isContinuousARE_of_isObservable`, `Matrix.existsUnique_posDef_dualCARE_of_isControllable`.
- `Matrix.careExistence_controllable_observable_fin_two_witness`, `Matrix.careExistence_stabilizable_shift_sharpness_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Stabilizability-detectability duality, Loewner comparison for CARE residuals, and existence, uniqueness, and strict positive definiteness of stabilizing primal and dual CARE solutions. (8 declarations; Wonham 1968)

**Sources**: [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Continuous-Time Matrix Differential Riccati Equations and Finite-Horizon LQR

`PaperLib.Optimization.Control.Riccati.ContinuousFiniteHorizon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/ContinuousFiniteHorizon.lean) · 67 public theorems · 12 definitions · 1,493 lines

Flags: 2 formalization caveats

Continuous-time finite-horizon linear-quadratic regulation (LQR) and time-varying matrix differential Riccati equations (DREs) on canonical `Matrix` carriers over $\mathbb{R}$ for general finite index types `ι` and `κ` (without nonemptyness assumptions):

1. **Matrix DREs & Time-Reversal Bridge**: `Matrix.matrixDRERHS`, `Matrix.IsTimeVaryingMatrixDREOn`, `Matrix.IsMatrixDREOn`, time-reversal bridge via `Matrix.toEuclideanCLM` to `ODE.IsOperatorRiccatiSolOn`, uniqueness, symmetry/PSD preservation, existence on $[t_0, t_f]$, and canonical solutions `Matrix.timeVaryingMatrixDRESol` and `Matrix.matrixDRESol`.
2. **Backward Linear Matrix Sylvester ODE**: `Matrix.IsBackwardSylvesterOn`, interval uniqueness and existence via `ODE.{eqOn_Icc,exists}_hasDerivWithinAt_linear*`, `Matrix.backwardSylvesterSol`, and DRE reduction.
3. **Finite-Horizon LQR Completion of Squares & Optimality**: `Matrix.lqrContinuousFeedback`, `Matrix.lqrContinuousCost`, `Matrix.IsControlledStateTrajectoryOn`, integral completion of squares, closed-loop trajectory existence, feedback optimality, and optimal-control uniqueness.
4. **Block Positive-Definite Schur Complement Equivalences**: `Matrix.posDef_fromBlocks_iff_schurComplement₁₁` and `Matrix.posDef_fromBlocks_iff_schurComplement₂₂`.
5. **Concrete `Fin 2` Witnesses**: non-degenerate `Fin 2` DRE, LQR optimality gap, block Schur complement, and backward Sylvester witnesses.

**Main declarations**

- `Matrix.matrixDRERHS`, `Matrix.IsTimeVaryingMatrixDREOn`, `Matrix.IsMatrixDREOn`, `Matrix.isOperatorRiccatiSolOn_toEuclideanCLM`, `Matrix.isTimeVaryingMatrixDREOn_of_isOperatorRiccatiSolOn`, `Matrix.eqOn_Icc_of_isTimeVaryingMatrixDREOn`, `Matrix.isSymm_of_isTimeVaryingMatrixDREOn`, `Matrix.posSemidef_of_isTimeVaryingMatrixDREOn`, `Matrix.existsUnique_isTimeVaryingMatrixDREOn`, `Matrix.timeVaryingMatrixDRESol`, `Matrix.matrixDRESol`.
- `Matrix.IsBackwardSylvesterOn`, `Matrix.eqOn_Icc_of_isBackwardSylvesterOn`, `Matrix.existsUnique_isBackwardSylvesterOn`, `Matrix.backwardSylvesterSol`, `Matrix.isMatrixDREOn_of_isBackwardSylvesterOn`, `Matrix.eqOn_matrixDRESol_of_isBackwardSylvesterOn`.
- `Matrix.lqrContinuousFeedback`, `Matrix.lqrContinuousCost`, `Matrix.IsControlledStateTrajectoryOn`, `Matrix.lqrContinuousCost_eq_completion_of_squares`, `Matrix.existsUnique_lqrClosedLoopTrajectoryOn`, `Matrix.lqrContinuousCost_feedback_eq`, `Matrix.lqrContinuousCost_feedback_le`, `Matrix.eqOn_feedback_of_lqrContinuousCost_eq`, `Matrix.eqOn_closedLoop_of_lqrContinuousCost_eq`.
- `Matrix.posDef_fromBlocks_iff_schurComplement₁₁`, `Matrix.posDef_fromBlocks_iff_schurComplement₂₂`.
- `Matrix.continuousFiniteHorizonLQR_fin2_witness`, `Matrix.posDef_fromBlocks_fin2_witnesses`, `Matrix.backwardSylvester_fin2_witness`.

**Literature-linked results**

- *theorem, close match* — Global positive-semidefinite DRE solution properties, completion of squares for continuous-time finite-horizon LQR, and optimality and uniqueness of the Riccati feedback law. (7 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Zabczyk 2020](https://doi.org/10.1007/978-0-8176-4733-9), *Mathematical Control Theory*


### Finite-Horizon Continuous-Time LQR and Backward Differential Riccati Equations

`PaperLib.Optimization.Control.Riccati.ContinuousFiniteHorizonExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/ContinuousFiniteHorizonExt.lean) · 19 public theorems · 1 definitions · 880 lines

Textbook finite-horizon continuous-time LQR theory via the backward matrix differential Riccati equation (DRE) on canonical `Matrix` carriers over `ℝ` (Kirk 1970; Sage–White 1977).

**Public declarations** (extracted from source; the module docstring lists none)

`continuousLqrCost`, `continuousLqrCost_def`, `continuousLqrCost_self`, `continuousLqrCost_nonneg`, `continuousLqrCost_congr`, `eqOn_of_hasDerivAt_backwardRiccati`, `isSymm_of_hasDerivAt_backwardRiccati`, `posSemidef_of_hasDerivAt_backwardRiccati`, `posDef_of_hasDerivAt_backwardRiccati`, `exists_unique_hasDerivAt_backwardRiccati_posSemidef`, `exists_unique_hasDerivAt_backwardRiccati_posDef`, `careClosedLoop_mulVec`, `continuousLqrCost_eq_completion_of_squares`, `exists_hasDerivAt_continuousLqrOptimalTrajectory`, `continuousLqrCost_optimal_eq`, `continuousLqrCost_optimal_le`, `continuousLqrCost_eq_optimal_iff`, `posDef_of_hasDerivAt_backwardRiccati_of_isObservable`, `continuousLqr_fin_two_witness`, `not_posDef_backwardRiccati_unobservable_fin_two_witness`

**Literature-linked results**

- *theorem, close match* — Uniqueness and positivity of backward differential Riccati solutions, global optimality of continuous-time LQR feedback, and strict positivity under observability. (8 declarations; Zabczyk 2020)

**Sources**: [Zabczyk 2020](https://doi.org/10.1007/978-0-8176-4733-9), *Mathematical Control Theory*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Real Popov–Belevitch–Hautus Criteria for Continuous-Time Detectability and Stabilizability

`PaperLib.Optimization.Control.Riccati.ContinuousPBH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/ContinuousPBH.lean) · 8 public theorems · 0 definitions · 537 lines

This module establishes the real Popov–Belevitch–Hautus (PBH) spectral criteria characterizing `Matrix.IsContinuousDetectable` and `Matrix.IsContinuousStabilizable` over $\mathbb{R}$, along with block-matrix permanence results for Hurwitz-stable systems and concrete `Fin 2` witnesses:

1. **Real PBH criterion for `Matrix.IsContinuousDetectable`**: `Matrix.isContinuousDetectable_iff_pbh` shows that `(A, C)` is continuously detectable if and only if no nonzero complex eigenvector of `A` with right half-plane eigenvalue `0 ≤ z.re` lies in the kernel of `C`.
2. **Real PBH criterion for `Matrix.IsContinuousStabilizable`**: `Matrix.isContinuousStabilizable_iff_pbh` dualizes the test to left eigenvectors of `A` (right eigenvectors of `Aᵀ`) in the kernel of `Bᵀ`.
3. **Hurwitz block permanence**: If a partitioned matrix `Matrix.fromBlocks A₁₁ A₁₂ A₂₁ A₂₂` is Hurwitz stable, then both `(A₁₁, A₂₁)` and `(A₂₂, A₁₂)` are continuously detectable (`Matrix.IsHurwitzStable` block detectability lemmas), and dually `(A₁₁, A₁₂)` and `(A₂₂, A₂₁)` are continuously stabilizable.
4. **Concrete `Fin 2` witnesses**: Positive and negative `Fin 2` examples distinguishing detectability of unstable pairs from undetectable pairs.

**Main declarations**

- `Matrix.isContinuousDetectable_iff_pbh`: real PBH criterion for `Matrix.IsContinuousDetectable`.
- `Matrix.isContinuousStabilizable_iff_pbh`: real PBH criterion for `Matrix.IsContinuousStabilizable`.
- `Matrix.IsHurwitzStable.isContinuousDetectable_fromBlocks₁₁`, `Matrix.IsHurwitzStable.isContinuousDetectable_fromBlocks₂₂`: detectability of diagonal blocks of a Hurwitz-stable partitioned matrix.
- `Matrix.IsHurwitzStable.isContinuousStabilizable_fromBlocks₁₁`, `Matrix.IsHurwitzStable.isContinuousStabilizable_fromBlocks₂₂`: stabilizability of diagonal blocks of a Hurwitz-stable partitioned matrix.
- `Matrix.exists_isContinuousDetectable_unstable_pbh_fin_two`, `Matrix.exists_not_isContinuousDetectable_pbh_fin_two`: `Fin 2` PBH detectability witnesses.

**Literature-linked results**

- *theorem, close match* — Popov-Belevitch-Hautus spectral characterizations of continuous-time detectability and stabilizability over R and block-matrix permanence under Hurwitz blocks. (6 declarations; Kailath 1980)

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Zabczyk 2020](https://doi.org/10.1007/978-0-8176-4733-9), *Mathematical Control Theory*


### Canonical Continuous-Time Algebraic Riccati Solution, Lyapunov Integral, and Cross-Term Reduction

`PaperLib.Optimization.Control.Riccati.ContinuousSolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/ContinuousSolution.lean) · 29 public theorems · 4 definitions · 599 lines

Flags: 1 formalization caveat

This module packages the canonical stabilizing solution and optimal state-feedback gain of the continuous-time algebraic Riccati equation (CARE) over `ℝ` under strict positive definiteness of both state and control weights, proves its closed-loop Lyapunov integral representation, and establishes the canonical Schur-complement reduction for cross-term (`S ≠ 0`) quadratic costs:

1. **Positive-definite state-cost observability and CARE existence/uniqueness**:
- `Matrix.isObservable_sqrt_of_posDef`: for `Q.PosDef`, the pair `(A, CFC.sqrt Q)` is observable.
- `Matrix.existsUnique_isStabilizingCARE_of_posDef` and `Matrix.existsUnique_posDef_isContinuousARE_of_posDef`: under `Q.PosDef`, `R.PosDef`, and `IsContinuousStabilizable A B`, there exists a unique stabilizing CARE solution, which coincides with the unique positive-definite CARE solution.
2. **Canonical CARE solution and optimal feedback API**:
- `Matrix.careSolution` (`careSolution_def`, `careSolution_eq_of_isStabilizingCARE`, `careSolution_eq_zero_of_not_exists`, `isStabilizingCARE_careSolution`, `isContinuousARE_careSolution`, `isSymm_careSolution`, `posDef_careSolution`, `isHurwitzStable_careClosedLoop_careSolution`).
- `Matrix.careOptimalFeedback` (`careOptimalFeedback_def`, `careOptimalFeedback_apply`, `careOptimalFeedback_eq`, `add_mul_careOptimalFeedback_eq_careClosedLoop`, `isHurwitzStable_add_mul_careOptimalFeedback`).
3. **Hurwitz Lyapunov integral representation**:
- `Matrix.eq_lyapunovIntegral_of_isHurwitzStable`: every solution `X` of `Aᵀ * X + X * A + W = 0` with `A.IsHurwitzStable` equals the improper matrix-exponential integral `∫ t in Set.Ici 0, exp (t • Aᵀ) * W * exp (t • A)`.
- `Matrix.careSolution_eq_lyapunovIntegral`: closed-loop Lyapunov integral representation of `careSolution A B R Q` with integrand weight `Q + Kᵀ * R * K`.
4. **Cross-term LQR Schur-complement reduction**:
- `Matrix.lqrCrossTermDrift` (`A - B * R⁻¹ * Sᵀ`) and `Matrix.lqrSchurStateCost` (`Q - S * R⁻¹ * Sᵀ`) with `_def` and `_apply` APIs.
- `Matrix.posDef_lqrSchurStateCost`, `Matrix.quadForm_fromBlocks_eq_canonical`, `Matrix.drift_lqrCrossTerm_eq`, and `Matrix.isContinuousStabilizable_lqrCrossTermDrift_iff`.
5. **Concrete `Fin 1` and `Fin 2` witnesses**:
- Positive `Fin 1` cross-term and CARE witness (`Matrix.careSolution_fin_one_witness`), positive `Fin 2` witness (`Matrix.careSolution_fin_two_witness`), and non-stabilizable `Fin 2` sharpness witness (`Matrix.careSolution_nonStabilizable_fin_two_witness`).

**Main declarations**

- `Matrix.isObservable_sqrt_of_posDef`, `Matrix.existsUnique_isStabilizingCARE_of_posDef`, `Matrix.existsUnique_posDef_isContinuousARE_of_posDef`.
- `Matrix.careSolution`, `Matrix.careSolution_def`, `Matrix.careSolution_eq_of_isStabilizingCARE`, `Matrix.careSolution_eq_zero_of_not_exists`, `Matrix.isStabilizingCARE_careSolution`, `Matrix.isContinuousARE_careSolution`, `Matrix.isSymm_careSolution`, `Matrix.posDef_careSolution`, `Matrix.isHurwitzStable_careClosedLoop_careSolution`.
- `Matrix.careOptimalFeedback`, `Matrix.careOptimalFeedback_def`, `Matrix.careOptimalFeedback_apply`, `Matrix.careOptimalFeedback_eq`, `Matrix.add_mul_careOptimalFeedback_eq_careClosedLoop`, `Matrix.isHurwitzStable_add_mul_careOptimalFeedback`.
- `Matrix.eq_lyapunovIntegral_of_isHurwitzStable`, `Matrix.careSolution_eq_lyapunovIntegral`.
- `Matrix.lqrCrossTermDrift`, `Matrix.lqrCrossTermDrift_def`, `Matrix.lqrCrossTermDrift_apply`, `Matrix.lqrSchurStateCost`, `Matrix.lqrSchurStateCost_def`, `Matrix.lqrSchurStateCost_apply`, `Matrix.posDef_lqrSchurStateCost`, `Matrix.quadForm_fromBlocks_eq_canonical`, `Matrix.drift_lqrCrossTerm_eq`, `Matrix.isContinuousStabilizable_lqrCrossTermDrift_iff`.
- `Matrix.careSolution_fin_one_witness`, `Matrix.careSolution_fin_two_witness`, `Matrix.careSolution_nonStabilizable_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Existence and uniqueness of the positive-definite stabilizing CARE solution and Schur-complement reduction eliminating cross-term quadratic weights. (6 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Exponential Convergence of Riccati Iteration and Time-Varying Schur Linear Recursions

`PaperLib.Optimization.Control.Riccati.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/Convergence.lean) · 17 public theorems · 0 definitions · 1,078 lines

Global exponential convergence of discrete-time Riccati value iteration from arbitrary positive semidefinite initializations, Loewner monotonicity of detectability, and asymptotic convergence of time-varying Schur-stable linear matrix recursions on canonical `Matrix` carriers over $\mathbb{R}$, handling empty index types without extra hypotheses:

1. **Loewner monotonicity of detectability**:
- `Matrix.exists_mul_eq_of_posSemidef_sub`: Loewner dominance $C_1^\top C_1 \preceq C_2^\top C_2$ implies left-factorization $M C_2 = C_1$.
- `Matrix.isDetectable_of_posSemidef_sub` and `Matrix.isDetectable_sqrt_of_posSemidef_sub`: detectability is upward closed in the Loewner order on $C^\top C$ and on positive-semidefinite state weights $Q$ via `CFC.sqrt Q`.
- `Matrix.existsUnique_isStabilizingDARE_of_posSemidef`: unique stabilizing DARE solution for any `Q.PosSemidef`, `R.PosDef`, stabilizable `(A, B)`, and detectable `(A, CFC.sqrt Q)`.
2. **Global exponential convergence of Riccati value iteration**:
- `Matrix.posSemidef_joseph_sub_riccatiStep`, `Matrix.posSemidef_conj_pow_sub_riccatiIter_sub`, and `Matrix.posSemidef_conj_pow_init_sub_riccatiIter_sub`: Joseph upper bound and exponential upper Loewner sandwich for `riccatiIter A B Q R P₀`.
- `Matrix.posSemidef_riccatiIter_sub_riccatiIter_zero` and `Matrix.posSemidef_sub_riccatiIter_zero_of_isStabilizingDARE`: lower Loewner comparison with zero-initialized value iteration.
- `Matrix.exists_frobenius_riccatiIter_bound`, `Matrix.tendsto_riccatiIter`, and `Matrix.tendsto_lqrGain_riccatiIter`: exponential Frobenius-norm convergence of `riccatiIter A B Q R P₀ k` to the unique stabilizing DARE solution `Pstar` and convergence of the induced LQR gains from any `P₀.PosSemidef`.
3. **Time-varying Schur-stable linear matrix recursions**:
- `Matrix.IsSchurStable.tendsto_leftLinearRecursion` and `Matrix.IsSchurStable.tendsto_rightLinearRecursion`: asymptotic convergence of $X_{k+1} = F_k X_k + G_k$ to $(I - F)^{-1} G$ and $Y_{k+1} = Y_k F_k + G_k$ to $G (I - F)^{-1}$ when $F_k \to F$, $G_k \to G$, and `F.IsSchurStable`.
4. **Concrete finite-dimensional witnesses**:
- `Matrix.isDetectable_sqrt_posSemidef_witness_fin_two`, `Matrix.exists_frobenius_riccatiIter_bound_fin_two`, and `Matrix.exists_isStabilizingDARE_riccatiIter_zero_not_tendsto_fin_two`: explicit `Fin 2` checks and a sharpness counterexample showing that detectability is essential for convergence of zero-initialized Riccati iteration even when a stabilizing DARE solution exists.

**Main declarations**

- `Matrix.exists_mul_eq_of_posSemidef_sub`, `Matrix.isDetectable_of_posSemidef_sub`, `Matrix.isDetectable_sqrt_of_posSemidef_sub`, `Matrix.existsUnique_isStabilizingDARE_of_posSemidef`.
- `Matrix.posSemidef_joseph_sub_riccatiStep`, `Matrix.posSemidef_conj_pow_sub_riccatiIter_sub`, `Matrix.posSemidef_conj_pow_init_sub_riccatiIter_sub`, `Matrix.posSemidef_riccatiIter_sub_riccatiIter_zero`, `Matrix.posSemidef_sub_riccatiIter_zero_of_isStabilizingDARE`, `Matrix.exists_frobenius_riccatiIter_bound`, `Matrix.tendsto_riccatiIter`, `Matrix.tendsto_lqrGain_riccatiIter`.
- `Matrix.IsSchurStable.tendsto_leftLinearRecursion`, `Matrix.IsSchurStable.tendsto_rightLinearRecursion`.
- `Matrix.isDetectable_sqrt_posSemidef_witness_fin_two`, `Matrix.exists_frobenius_riccatiIter_bound_fin_two`, `Matrix.exists_isStabilizingDARE_riccatiIter_zero_not_tendsto_fin_two`.

**Literature-linked results**

- *theorem, close match* — Loewner monotonicity of detectability, global exponential Frobenius convergence of discrete-time Riccati iteration and feedback gain, and convergence of time-varying Schur linear recursions. (8 declarations; Bittanti, Laub & Willems 1991)

**Sources**: [Bittanti, Laub & Willems 1991](https://doi.org/10.1007/978-3-642-58223-3), *The Riccati Equation*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Cross-Covariance Filtering DARE, LQR Duality, and Arbitrary-PSD Convergence

`PaperLib.Optimization.Control.Riccati.CrossCovariance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/CrossCovariance.lean) · 37 public theorems · 5 definitions · 1,163 lines

Discrete-time Kalman filtering algebraic Riccati equations (filter DARE) with correlated process and measurement noise (`Cov(w_k, v_k) = L`), reduction to the standard discrete-time LQR Riccati operator via the shifted transition matrix $F_s := F - L V^{-1} H$ and Schur-complement process covariance $W_s := W - L V^{-1} L^\top$, existence, uniqueness, automatic stabilization of every positive-semidefinite fixed point, convergence from arbitrary positive-semidefinite initializations, and non-trivial `Fin 2` non-vacuity and sharpness witnesses over $\mathbb{R}$, handling empty index types (`IsEmpty nx`, `IsEmpty nz`) without extra hypotheses:

1. **Filtering Riccati operators**: innovation covariance `Matrix.filterInnovCov`, Kalman filter gain `Matrix.filterKalmanGain`, one-step covariance update `Matrix.filterRiccatiStep`, forward filter Riccati iteration `Matrix.filterRiccatiIter`, and stabilizing filter DARE predicate `Matrix.IsStabilizingFilterDARE`.
2. **Cross-covariance LQR duality**: exact reduction of `Matrix.filterKalmanGain`, `Matrix.filterRiccatiStep`, `Matrix.filterRiccatiIter`, and `Matrix.IsStabilizingFilterDARE` to `Matrix.lqrGain`, `Matrix.riccatiStep`, `Matrix.riccatiIter`, and `Matrix.IsStabilizingDARE` on `(F_s^\top, H^\top, W_s, V)`, together with the detectability-stabilizability shift equivalence `Matrix.isStabilizable_transpose_sub_iff` and block-covariance Schur-complement equivalence `Matrix.fromBlocks_posSemidef_iff_sub_posSemidef`.
3. **Existence, uniqueness, automatic stabilization, and arbitrary-PSD convergence**: `Matrix.existsUnique_isStabilizingFilterDARE`, `Matrix.existsUnique_isStabilizingFilterDARE_of_fromBlocks`, `Matrix.isStabilizingFilterDARE_of_posSemidef`, `Matrix.tendsto_filterRiccatiIter`, and `Matrix.tendsto_filterRiccatiIter_loewnerLim`.
4. **Concrete `Fin 2` witnesses**: positive stabilizing cross-covariance filter DARE witness (`Matrix.filterDARE_crossCovariance_fin_two_witness`) and sharpness witness showing that nonzero cross-covariance can destroy stabilizability of `(F_s, \sqrt{W_s})` and eliminate all stabilizing filter DARE solutions (`Matrix.filterDARE_crossCovariance_shift_sharpness_fin_two_witness`).

**Main declarations**

- `Matrix.filterInnovCov`, `Matrix.filterKalmanGain`, `Matrix.filterRiccatiStep`, `Matrix.filterRiccatiIter`, `Matrix.IsStabilizingFilterDARE`.
- `Matrix.filterKalmanGain_eq_transpose_lqrGain_add`, `Matrix.filterClosedLoop_eq_transpose_lqrClosedLoop`, `Matrix.filterRiccatiStep_eq_riccatiStep`, `Matrix.filterRiccatiIter_eq_riccatiIter`, `Matrix.posSemidef_filterRiccatiStep`, `Matrix.posSemidef_filterRiccatiIter`, `Matrix.isStabilizingFilterDARE_iff_isStabilizingDARE`, `Matrix.isStabilizable_transpose_sub_iff`, `Matrix.fromBlocks_posSemidef_iff_sub_posSemidef`, `Matrix.posSemidef_schurSub_of_fromBlocks`.
- `Matrix.eq_of_isStabilizingFilterDARE`, `Matrix.isStabilizingFilterDARE_loewnerLim_filterRiccatiIter`, `Matrix.existsUnique_isStabilizingFilterDARE`, `Matrix.existsUnique_isStabilizingFilterDARE_of_fromBlocks`, `Matrix.isStabilizingFilterDARE_of_posSemidef`, `Matrix.tendsto_filterRiccatiIter`, `Matrix.tendsto_filterRiccatiIter_loewnerLim`.
- `Matrix.filterDARE_crossCovariance_fin_two_witness`, `Matrix.filterDARE_crossCovariance_shift_sharpness_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Existence, uniqueness, automatic stabilization, and arbitrary-PSD global convergence of the cross-covariance filtering algebraic Riccati equation. (7 declarations; Anderson & Moore 1981)

**Sources**: [Anderson & Moore 1981](https://doi.org/10.1137/0319002), *Detectability and Stabilizability of Time-Varying Discrete-Time Linear Systems*; [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*


### Cross-Term Continuous Algebraic Riccati Equations, Block Positivity, and LMI Duality

`PaperLib.Optimization.Control.Riccati.CrossTerm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/CrossTerm.lean) · 40 public theorems · 6 definitions · 832 lines

This module develops two-way block Schur-complement positivity criteria, continuous-time algebraic Riccati equations with state–control cross weighting (cross-term CARE), shifted-system reductions to standard CARE, and the Ait Rami–Zhou linear matrix inequality (LMI) and semidefinite programming (SDP) duality theory over `ℝ`:

1. **Principal block positivity and two-way Schur-complement characterizations**:
- Principal block inheritance for `Matrix.PosSemidef` (`Matrix.PosSemidef.fromBlocks₁₁`, `Matrix.PosSemidef.fromBlocks₂₂`) and `Matrix.PosDef` (`Matrix.PosDef.of_fromBlocks₁₁`, `Matrix.PosDef.of_fromBlocks₂₂`).
- Semidefinite and strict positive-definite Schur-complement equivalences around either diagonal block (`Matrix.posSemidef_fromBlocks₂₂_iff_of_posDef`, `Matrix.posSemidef_fromBlocks₁₁_iff_of_posDef`, `Matrix.posDef_fromBlocks₂₂_iff`, `Matrix.posDef_fromBlocks₁₁_iff`).
2. **Cross-term CARE, shifted-system reduction, uniqueness, and existence**:
- `Matrix.crossCAREResidual`, `Matrix.crossCAREGain`, `Matrix.crossCAREClosedLoop`, `Matrix.IsCrossCARE`, and `Matrix.IsStabilizingCrossCARE` with complete `_def` and `@[simp, grind =]` `_apply`/`_iff` APIs.
- Exact reduction to standard CARE at shifted drift `A - B * R⁻¹ * S` and Schur-complement state weight `Q - Sᵀ * R⁻¹ * S`, uniqueness of stabilizing solutions, and existence/uniqueness under continuous stabilizability and detectability (`Matrix.eq_of_isStabilizingCrossCARE`, `Matrix.existsUnique_posSemidef_isStabilizingCrossCARE_factorized`, `Matrix.existsUnique_posSemidef_isStabilizingCrossCARE`).
3. **Ait Rami–Zhou Schur-complement LMI and trace SDP optimality**:
- Block LMI pencil `Matrix.crossCARELMI`, semidefinite/strict LMI equivalences, Loewner maximality `P - X ≥ 0` and trace maximization `X.trace ≤ P.trace` (with equality iff `X = P`) over all symmetric LMI-feasible matrices `X`, and equivalence between existence of a stabilizing cross-term CARE solution and strict LMI feasibility under stabilizability (`Matrix.exists_isStabilizingCrossCARE_iff_exists_posDef_crossCARELMI`).
4. **Concrete `Fin 2` witnesses**:
- Coupled `Fin 2` cross-term witness (`S ≠ 0`) verifying `Matrix.IsStabilizingCrossCARE`, LMI semidefiniteness, and a strict trace gap `X.trace < P.trace` for a strictly LMI-feasible `X`.
- `Fin 2` sharpness counterexample showing `Matrix.IsContinuousStabilizable` cannot be omitted in `Matrix.exists_isStabilizingCrossCARE_iff_exists_posDef_crossCARELMI`.

**Main declarations**

- `Matrix.PosSemidef.fromBlocks₁₁`, `Matrix.PosSemidef.fromBlocks₂₂`, `Matrix.PosDef.of_fromBlocks₁₁`, `Matrix.PosDef.of_fromBlocks₂₂`, `Matrix.posSemidef_fromBlocks₂₂_iff_of_posDef`, `Matrix.posSemidef_fromBlocks₁₁_iff_of_posDef`, `Matrix.posDef_fromBlocks₂₂_iff`, `Matrix.posDef_fromBlocks₁₁_iff`.
- `Matrix.crossCAREResidual`, `Matrix.isSymm_crossCAREResidual`, `Matrix.crossCAREResidual_zero_cross`, `Matrix.crossCAREGain`, `Matrix.crossCAREGain_zero_cross`, `Matrix.crossCAREClosedLoop`, `Matrix.IsCrossCARE`, `Matrix.IsStabilizingCrossCARE`, `Matrix.crossCAREResidual_eq_careResidual`, `Matrix.crossCAREClosedLoop_eq_careClosedLoop`, `Matrix.isCrossCARE_iff_isContinuousARE`, `Matrix.isStabilizingCrossCARE_iff_isStabilizingCARE`, `Matrix.eq_of_isStabilizingCrossCARE`, `Matrix.existsUnique_posSemidef_isStabilizingCrossCARE_factorized`, `Matrix.existsUnique_posSemidef_isStabilizingCrossCARE`.
- `Matrix.crossCARELMI`, `Matrix.isSymm_crossCARELMI`, `Matrix.posSemidef_crossCARELMI_iff`, `Matrix.posDef_crossCARELMI_iff`, `Matrix.posSemidef_crossCARELMI_of_isCrossCARE`, `Matrix.posSemidef_sub_of_isStabilizingCrossCARE_of_posSemidef_crossCARELMI`, `Matrix.trace_le_of_isStabilizingCrossCARE_of_posSemidef_crossCARELMI`, `Matrix.trace_eq_iff_of_isStabilizingCrossCARE_of_posSemidef_crossCARELMI`, `Matrix.exists_isStabilizingCrossCARE_iff_exists_posDef_crossCARELMI`.
- `Matrix.crossCARE_fin_two_witness`, `Matrix.crossCARELMI_stabilizable_sharpness_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Block Schur-complement positivity criteria, uniqueness of stabilizing cross-term CARE solutions, and maximal-trace SDP/LMI duality characterization. (8 declarations; Rami & Ghaoui 1996)

**Sources**: [Rami & Ghaoui 1996](https://doi.org/10.1109/9.544005), *LMI optimization for nonstandard Riccati equations arising in stochastic control*; [Ait Rami, Moore & Zhou 2002](https://doi.org/10.1137/s0363012900371083), *Indefinite Stochastic Linear Quadratic Control and Generalized Differential Riccati Equation*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Global DARE Value-Iteration Convergence, Kalman Duality, and Cross-Term Reduction

`PaperLib.Optimization.Control.Riccati.CrossTermConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/CrossTermConvergence.lean) · 50 public theorems · 4 definitions · 996 lines

Extensions of infinite-horizon discrete-time algebraic Riccati equation (DARE) theory and predictor Kalman filtering over $\mathbb{R}$, handling empty index types (`IsEmpty n`, `IsEmpty m`, `IsEmpty p`) without extra hypotheses:

1. **Loewner squeeze and global DARE convergence from arbitrary $P_0 \succeq 0$**: matrix squeeze lemmas (`Matrix.tendsto_zero_of_posSemidef_sandwich`, `Matrix.tendsto_of_posSemidef_sandwich`), upper contraction from $P_0 \succeq P_\star$ without detectability, semidefinite-dominance existence (`Matrix.isStabilizingDARE_loewnerLim_riccatiIter_of_posSemidef_sub`), and global convergence `Matrix.tendsto_riccatiIter_of_posSemidef` from every $P_0 \succeq 0$.
2. **Forward Kalman–Riccati transpose duality**: exact identities linking `ProbabilityTheory.kalmanCovarianceStep`, `ProbabilityTheory.predictorKalmanGain`, and time-invariant `ProbabilityTheory.predictorKalmanCovTV` to transposed `Matrix.riccatiStep`, `Matrix.lqrGain`, and `Matrix.riccatiIter`, plus global filter convergence.
3. **Generalized cross-term LQR and DARE reduction**: `Matrix.lqrGainCross`, `Matrix.riccatiStepCross`, `Matrix.riccatiIterCross`, and `Matrix.IsStabilizingCrossDARE` for stage cost $x^\top Q x + 2 x^\top S u + u^\top R u$, exact reduction to $(A - B R^{-1} S^\top, B, Q - S R^{-1} S^\top, R)$, completion of squares, existence, uniqueness, and global convergence, together with `Fin 2` sharpness and non-vacuity witnesses.

**Main declarations**

- `Matrix.tendsto_zero_of_posSemidef_sandwich`, `Matrix.tendsto_of_posSemidef_sandwich`, `Matrix.tendsto_riccatiIter_of_isStabilizingDARE_of_posSemidef_sub`, `Matrix.tendsto_riccatiIter_of_isStabilizingDARE_of_loewnerLim_eq`, `Matrix.isStabilizingDARE_loewnerLim_riccatiIter_of_posSemidef_sub`, `Matrix.existsUnique_isStabilizingDARE_of_posSemidef_sub`, `Matrix.tendsto_riccatiIter_of_isStabilizingDARE`, `Matrix.tendsto_riccatiIter_of_posSemidef`, `Matrix.isStabilizingDARE_loewnerLim_riccatiIter_of_posDef`, `Matrix.existsUnique_isStabilizingDARE_of_Q_posDef`, `Matrix.tendsto_riccatiIter_of_posDef_left`.
- `Matrix.kalmanCovarianceStep_eq_riccatiStep_transpose`, `Matrix.predictorKalmanGain_eq_transpose_lqrGain_transpose`, `Matrix.predictorKalmanCovTV_const_eq_riccatiIter_transpose`, `Matrix.tendsto_predictorKalmanCovTV_const_of_posSemidef`.
- `Matrix.lqrGainCross`, `Matrix.riccatiStepCross`, `Matrix.riccatiIterCross`, `Matrix.IsStabilizingCrossDARE`, `Matrix.isStabilizable_sub_mul_iff`, `Matrix.lqrGainCross_eq_lqrGain_add`, `Matrix.closedLoop_lqrGainCross_eq`, `Matrix.riccatiStepCross_eq_riccatiStep`, `Matrix.lqr_step_cross_completion_of_squares`, `Matrix.posSemidef_riccatiStepCross`, `Matrix.riccatiIterCross_eq_riccatiIter`, `Matrix.posSemidef_riccatiIterCross`, `Matrix.isStabilizingCrossDARE_iff_isStabilizingDARE`, `Matrix.eq_of_isStabilizingCrossDARE`, `Matrix.isStabilizingCrossDARE_loewnerLim_riccatiIterCross`, `Matrix.existsUnique_isStabilizingCrossDARE`, `Matrix.tendsto_riccatiIterCross_of_posSemidef`, `Matrix.tendsto_riccatiIterCross_of_isStabilizingCrossDARE`, `Matrix.existsUnique_isStabilizingCrossDARE_of_posDef`, `Matrix.tendsto_riccatiIterCross_of_posDef`.
- `Matrix.not_tendsto_riccatiIter_zero_of_not_isDetectable_fin_two`, `Matrix.isStabilizingCrossDARE_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Shifted-system equivalence between cross-term and standard DAREs, existence/uniqueness, and global convergence of cross-term Riccati iteration. (8 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Bittanti, Laub & Willems 1991](https://doi.org/10.1007/978-3-642-58223-3), *The Riccati Equation*


### Real Discrete-Time Bounded Real Riccati Fixed-Point and KYP Lemma

`PaperLib.Optimization.Control.Riccati.DiscreteBoundedReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/DiscreteBoundedReal.lean) · 5 public theorems · 2 definitions · 616 lines

Strict real discrete-time bounded real lemma, game-theoretic algebraic Riccati fixed-point convergence via finite-horizon dynamic programming and Loewner monotone limits, and explicit quantitative conditioning bounds over arbitrary (possibly empty) finite index types.

**Main declarations**

- `Matrix.exists_discreteBoundedReal_riccati_kyp_quantitative`, `Matrix.exists_discreteBoundedReal_riccati_kyp`.
- `Matrix.exists_discreteBoundedReal_riccati`, `Matrix.exists_discreteBoundedReal_kyp_quantitative`, `Matrix.exists_discreteBoundedReal_kyp`.

**Literature-linked results**

- *theorem, close match* — Strict real discrete-time bounded real lemma, existence of game-theoretic algebraic Riccati fixed points via monotone limits, and quantitative KYP conditioning bounds. (5 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Lindquist, Michaletzky & Picci 1995](https://doi.org/10.1137/s0363012992238667), *Zeros of Spectral Factors, the Geometry of Splitting Subspaces, and the Algebraic Riccati Inequality*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Hermitian Slab Quadratic Forms, Schur-Complement Riccati Doubling, and Cayley Midpoint Slabs

`PaperLib.Optimization.Control.Riccati.Doubling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/Doubling.lean) · 93 public theorems · 15 definitions · 1,453 lines

This module develops the operator-algebraic and variational foundations of Hermitian two-face slab quadratic forms, single-slab Dirichlet-to-Neumann (DtN) Schur-complement minimization, iterative two-slab gluing (Riccati doubling) under neutral modes, and Cayley-transformed midpoint slab discretizations on canonical `Matrix` carriers over `[RCLike 𝕜]` and `ℂ`.

**Main declarations**

- `Matrix.slabQuadForm`, `Matrix.slabBlockMatrix`, `Matrix.slabSchurDtN`, `Matrix.slabQuadForm_eq_re_slabBlockMatrix`, `Matrix.isHermitian_slabBlockMatrix`, `Matrix.posDef_fst_of_posDef_slabBlockMatrix`, `Matrix.posDef_snd_of_posDef_slabBlockMatrix`, `Matrix.posDef_add_of_posDef_slabBlockMatrix`, `Matrix.isHermitian_slabSchurDtN`, `Matrix.posSemidef_slabSchurDtN`, `Matrix.posDef_slabSchurDtN_of_posDef_slabBlockMatrix`, `Matrix.slabQuadForm_eq_add_schur`, `Matrix.le_slabQuadForm`, `Matrix.slabQuadForm_eq_slabSchurDtN_iff`.
- `Matrix.slabGlueP`, `Matrix.slabGlueQ`, `Matrix.slabGlueR`, `Matrix.slabGlueStep`, `Matrix.slabGlueIter`, `Matrix.slabQuadForm_add_slabQuadForm_eq`, `Matrix.slabQuadForm_slabGlue_le`, `Matrix.slabQuadForm_add_eq_slabGlue_iff`, `Matrix.posSemidef_slabBlockMatrix_slabGlue`, `Matrix.posDef_slabGlueP`, `Matrix.posDef_slabGlueR`, `Matrix.posSemidef_slabSchurDtN_slabGlue_sub`, `Matrix.posSemidef_sub_slabSchurDtN_slabGlue`, `Matrix.posDef_fst_slabGlueIter`, `Matrix.posDef_snd_slabGlueIter`, `Matrix.posSemidef_slabBlockMatrix_slabGlueIter`, `Matrix.slabDoublingDtN`, `Matrix.posSemidef_slabDoublingDtN`, `Matrix.posSemidef_slabDoublingDtN_succ_sub`, `Matrix.posSemidef_sub_slabDoublingDtN`, `Matrix.tendsto_re_slabDoublingDtN`, `Matrix.existsUnique_tendsto_slabDoublingDtN`.
- `Matrix.midpointDMinus`, `Matrix.midpointDPlus`, `Matrix.midpointSlabP`, `Matrix.midpointSlabQ`, `Matrix.midpointSlabR`, `Matrix.midpointSlabQuadForm_eq`, `Matrix.posSemidef_slabBlockMatrix_midpointSlab`, `Matrix.posDef_midpointSlabP`, `Matrix.posDef_midpointSlabR`, `Matrix.cayleyDecayFactor`, `Matrix.norm_cayleyDecayFactor_lt_one_iff`, `Matrix.norm_cayleyDecayFactor_eq_one_iff`, `Matrix.midpointSlab_cayley_equilibrium`, `Matrix.midpointSlab_cayley_flux`.
- `Matrix.midpointSlab_fin_two_witness`, `Matrix.not_le_slabQuadForm_neg_one_fin_two`, `Matrix.not_slabQuadForm_slabGlue_le_neg_one_fin_two`.

**Literature-linked results**

- *theorem, close match* — Variational minimization identity for two-slab Schur-complement gluing, monotonicity and convergence of Riccati doubling, and Cayley contraction criterion. (7 declarations; Lin & Xu 2006)

**Sources**: [Lin & Xu 2006](https://doi.org/10.1137/040617650), *Convergence Analysis of Structure-Preserving Doubling Algorithms for Riccati-Type Matrix Equations*; [Chu, Fan & Lin 2004](https://doi.org/10.1016/j.laa.2004.10.010), *A structure-preserving doubling algorithm for continuous-time algebraic Riccati equations*; [Chu, Fan, Lin & Wang 2004](https://doi.org/10.1080/00207170410001714988), *Structure-Preserving Algorithms for Periodic Discrete-Time Algebraic Riccati Equations*


### Finite-Horizon LQR Dynamic Programming

`PaperLib.Optimization.Control.Riccati.FiniteHorizon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/FiniteHorizon.lean) · 11 public theorems · 2 definitions · 273 lines

Dynamic programming completion of squares, optimal closed-loop trajectory and feedback control, global optimality, and uniqueness of the finite-horizon discrete-time linear-quadratic regulator (LQR) on canonical `Matrix` carriers over $\mathbb{R}$, handling empty index types without extra hypotheses.

**Main declarations**

- `Matrix.lqrFiniteCost_eq_completion_of_squares`.
- `Matrix.lqrOptimalTrajectory`, `Matrix.lqrOptimalTrajectory_def`, `Matrix.lqrOptimalTrajectory_zero`, `Matrix.lqrOptimalTrajectory_succ`.
- `Matrix.lqrOptimalControl`, `Matrix.lqrOptimalControl_def`, `Matrix.lqrOptimalControl_of_lt`, `Matrix.lqrOptimalControl_of_le`.
- `Matrix.controlTrajectory_lqrOptimalControl`, `Matrix.lqrFiniteCost_lqrOptimalControl`, `Matrix.lqrFiniteCost_lqrOptimalControl_le`, `Matrix.lqrFiniteCost_eq_optimal_iff`.

**Literature-linked results**

- *theorem, close match* — Dynamic programming completion of squares, exact optimal cost evaluation, global optimality, and uniqueness of the finite-horizon discrete-time LQR controller. (5 declarations; Zabczyk 2020)

**Sources**: [Zabczyk 2020](https://doi.org/10.1007/978-0-8176-4733-9), *Mathematical Control Theory*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Game-Theoretic Discrete-Time Riccati Operators and KYP Block Matrices

`PaperLib.Optimization.Control.Riccati.GameRiccati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/GameRiccati.lean) · 18 public theorems · 5 definitions · 393 lines

Game-theoretic discrete-time algebraic Riccati Hessian, feedback gain, step operator, zero-initialized value iteration, completion of squares, and general Hermitian/real Schur–KYP block matrices over arbitrary (possibly empty) finite index types.

**Main declarations**

- `Matrix.kypBlock`, `Matrix.kypBlock_def`, `Matrix.kypBlock_isHermitian`, `Matrix.kypBlock_posSemidef_iff`, `Matrix.real_kypBlock_posSemidef_iff`.
- `Matrix.riccatiGameHessian`, `Matrix.riccatiGameHessian_def`, `Matrix.riccatiGameHessian_apply`, `Matrix.isSymm_riccatiGameHessian`.
- `Matrix.riccatiGameGain`, `Matrix.riccatiGameGain_def`, `Matrix.riccatiGameGain_apply`, `Matrix.riccatiGameHessian_mul_riccatiGameGain`, `Matrix.transpose_riccatiGameGain_mul_riccatiGameHessian`.
- `Matrix.riccatiGameStep`, `Matrix.riccatiGameStep_def`, `Matrix.riccatiGameStep_apply`, `Matrix.isSymm_riccatiGameStep`.
- `Matrix.riccatiGameIter`, `Matrix.riccatiGameIter_def`, `Matrix.riccatiGameIter_zero`, `Matrix.riccatiGameIter_succ`.
- `Matrix.riccatiGame_completion_of_squares`.

**Literature-linked results**

- *theorem, close match* — Hermitian/real KYP block positive-semidefiniteness equivalences, symmetry of game-theoretic Riccati operators, and minimax completion of squares. (6 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Freund & Jarre 2004](https://doi.org/10.1080/10556780410001654232), *An extension of the positive real lemma to descriptor systems*


### Hamiltonian Shooting, Two-Point Boundary Matrices, and Riccati–Lyapunov Decoupling

`PaperLib.Optimization.Control.Riccati.HamiltonianShooting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/HamiltonianShooting.lean) · 72 public theorems · 8 definitions · 1,112 lines

Paper-independent algebraic and operator-norm foundations for Hamiltonian multiple shooting and Riccati–Lyapunov decoupling in finite-horizon linear-quadratic optimal control on canonical `Matrix` carriers:

1. **LQR Hamiltonian Matrix & Symplectic Exponential Flow**: `Matrix.lqrHamiltonianOfInv`, `Matrix.lqrHamiltonian`, infinitesimal symplecticity `Hᵀ * Matrix.J n R + Matrix.J n R * H = 0` for symmetric `R` and `Q`, and symplectic group membership `NormedSpace.exp H ∈ Matrix.symplecticGroup n ℝ` and `NormedSpace.exp (t • lqrHamiltonian A B R Q) ∈ Matrix.symplecticGroup n ℝ`.
2. **Two-Point Boundary Matrices & Operator Norms**: `Matrix.lqrBoundaryInitial`, `Matrix.lqrBoundaryTerminal`, their action on block vectors, and exact Euclidean operator-norm identities `‖lqrBoundaryInitial n ℝ‖ = 1` and `‖lqrBoundaryTerminal G‖ ^ 2 = 1 + ‖G‖ ^ 2` for nonempty index types.
3. **Subdiagonal Shift & Block Multiple-Shooting Matrix**: `Matrix.subdiagShiftMatrix`, `Matrix.lqrShootingMatrix`, exact Kronecker perturbation identity `lqrShootingMatrix m B₀ B_T Φ₁ - lqrShootingMatrix m B₀ B_T Φ₂ = -(S_m ⊗ₖ (Φ₁ - Φ₂))`, and exact Euclidean operator-norm identities `‖subdiagShiftMatrix m 𝕜‖ = 1` and `‖lqrShootingMatrix m B₀ B_T Φ₁ - lqrShootingMatrix m B₀ B_T Φ₂‖ = ‖Φ₁ - Φ₂‖` for `2 ≤ m`.
4. **Riccati–Lyapunov Decoupling Transformation**: `Matrix.riccatiLyapunovTransform`, `Matrix.riccatiLyapunovTransformInv`, triangular LDU-type factorizations, exact ring-level two-sided inverses without invertibility assumptions, Euclidean operator-norm bounds `≤ (1 + ‖W‖) * (1 + ‖P‖)`, and endpoint boundary-decoupling identities.
5. **Non-Vacuity & Sharpness Witnesses**: concrete `Fin 1` and `Fin 2` witnesses verifying the Hamiltonian flow, boundary norms, non-commutative Riccati–Lyapunov decoupling, and sharpness of `2 ≤ m` at `m = 1`.

**Main declarations**

- `Matrix.lqrHamiltonianOfInv`, `Matrix.lqrHamiltonian`, `Matrix.isInfinitesimallySymplectic_lqrHamiltonianOfInv`, `Matrix.isInfinitesimallySymplectic_lqrHamiltonian`, `Matrix.exp_mem_symplecticGroup`, `Matrix.exp_smul_lqrHamiltonian_mem_symplecticGroup`.
- `Matrix.lqrBoundaryInitial`, `Matrix.lqrBoundaryTerminal`, `Matrix.l2_opNorm_lqrBoundaryInitial_le`, `Matrix.l2_opNorm_lqrBoundaryInitial`, `Matrix.l2_opNorm_lqrBoundaryTerminal_sq`.
- `Matrix.subdiagShiftMatrix`, `Matrix.l2_opNorm_subdiagShiftMatrix_le`, `Matrix.l2_opNorm_subdiagShiftMatrix`, `Matrix.lqrShootingMatrix`, `Matrix.lqrShootingMatrix_sub`, `Matrix.l2_opNorm_lqrShootingMatrix_sub`.
- `Matrix.riccatiLyapunovTransform`, `Matrix.riccatiLyapunovTransformInv`, `Matrix.riccatiLyapunovTransform_eq_mul`, `Matrix.riccatiLyapunovTransformInv_eq_mul`, `Matrix.riccatiLyapunovTransform_mul_inv`, `Matrix.inv_mul_riccatiLyapunovTransform`, `Matrix.l2_opNorm_riccatiLyapunovTransform_le`, `Matrix.l2_opNorm_riccatiLyapunovTransformInv_le`, `Matrix.lqrBoundaryInitial_mul_inv_add_lqrBoundaryTerminal_mul_inv`.
- `Matrix.hamiltonianShooting_fin1_witness`, `Matrix.subdiagShiftMatrix_one_sharpness`, `Matrix.riccatiLyapunovTransform_fin2_witness`.

**Literature-linked results**

- *theorem, close match* — Infinitesimal symplecticity of the LQR Hamiltonian, symplectic exponential flow, operator-norm perturbation bound for shooting matrices, and invertibility of the Riccati-Lyapunov decoupling transform. (6 declarations; Laub 1979)

**Sources**: [Laub 1979](https://doi.org/10.1109/tac.1979.1102178), *A Schur method for solving algebraic Riccati equations*; [Ahlbrandt & Peterson 1996](https://doi.org/10.1007/978-1-4757-2467-7), *Discrete Hamiltonian Systems: Difference Equations, Continued Fractions, and Riccati Equations*; [Van Dooren 1981](https://doi.org/10.1137/0902010), *A Generalized Eigenvalue Approach for Solving Riccati Equations*


### Infinite-Horizon Stabilizing DARE Theory, Controllable Stabilizability, and `Fin 2` Witnesses

`PaperLib.Optimization.Control.Riccati.InfiniteHorizon` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/InfiniteHorizon.lean) · 20 public theorems · 0 definitions · 715 lines

Infinite-horizon discrete-time algebraic Riccati equation (DARE) existence, uniqueness, optimality, and strict positivity via zero-initialized value iteration, controllable stabilizability and observable detectability over $\mathbb{R}$, and concrete `Fin 2` golden-ratio and undetectable witnesses, handling empty index types (`IsEmpty n`, `IsEmpty m`, `IsEmpty p`) without extra hypotheses.

**Main declarations**

- `Matrix.controlTrajectory_closedLoop_feedback`.
- `Matrix.hasSum_stageCost_of_isStabilizingDARE`, `Matrix.summable_stageCost_of_isStabilizingDARE`, `Matrix.tsum_stageCost_of_isStabilizingDARE`, `Matrix.le_tsum_stageCost_of_isStabilizingDARE`, `Matrix.tsum_stageCost_eq_iff_of_isStabilizingDARE`, `Matrix.eq_of_isStabilizingDARE`, `Matrix.posSemidef_sub_riccatiIter_zero_of_isSchurStable`, `Matrix.tendsto_riccatiIter_zero`, `Matrix.riccatiStep_loewnerLim_riccatiIter`, `Matrix.isStabilizingDARE_loewnerLim_riccatiIter`, `Matrix.existsUnique_isStabilizingDARE`.
- `Matrix.IsControllable.isStabilizable`, `Matrix.IsObservable.isDetectable`, `Matrix.posDef_loewnerLim_riccatiIter_of_isObservable`.
- `Matrix.isStabilizingDARE_goldenRatio_smul_one_fin_two`, `Matrix.riccatiStep_conjGoldenRatio_smul_one_fin_two`, `Matrix.not_isStabilizingDARE_conjGoldenRatio_smul_one_fin_two`, `Matrix.exists_isStabilizingDARE_and_not_fin_two`, `Matrix.riccatiStep_undetectable_zero_fin_two`.

**Literature-linked results**

- *theorem, close match* — Infinite-horizon discrete-time LQR cost optimality and uniqueness, uniqueness of stabilizing DARE solutions, and strict positive definiteness under observability. (8 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Zabczyk 2020](https://doi.org/10.1007/978-0-8176-4733-9), *Mathematical Control Theory*


### Continuous-Time Stabilizability, Detectability, and Kleinman Iteration

`PaperLib.Optimization.Control.Riccati.Kleinman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/Kleinman.lean) · 56 public theorems · 8 definitions · 1,076 lines

This module develops continuous-time Hurwitz stabilizability and detectability, the Lyapunov stability criterion under Hurwitz detectability, Kleinman's Newton–Lyapunov iteration for the continuous-time algebraic Riccati equation (CARE), and general existence, uniqueness, and positive-definiteness theorems on canonical real `Matrix` carriers (including empty index types):

1. **Hurwitz stabilizability and detectability**: `Matrix.IsHurwitzStabilizable`, `Matrix.IsHurwitzDetectable`, additive/subtractive and transpose dual characterizations, and automatic stabilizability/detectability for Hurwitz-stable or square-invertible systems.
2. **Detectability Lyapunov criterion**: `Matrix.isHurwitzStable_of_lyapunov_of_isHurwitzDetectable`, deducing Hurwitz stability of `A` from `Aᵀ * P + P * A = -(Cᵀ * C + G)` with `P, G ≥ 0` and Hurwitz detectability of `(A, C)`.
3. **Kleinman Newton–Lyapunov step and convergence**: continuous Lyapunov equation solving via `Matrix.infiniteControllabilityGramian` (`Matrix.kleinmanLyapunov`), the exact algebraic Kleinman step identity (`Matrix.careClosedLoop_lyapunov_sub_eq`, `Matrix.kleinman_next_lyapunov_eq`), closed-loop Hurwitz stability and Loewner antitone descent of the Kleinman sequence (`Matrix.kleinmanGainIter`, `Matrix.kleinmanIter`), Loewner-antitone convergence via `tendsto_atTop_ciInf` and polarization (`Matrix.tendsto_dotProduct_mulVec_of_posSemidef_antitone`, `Matrix.exists_tendsto_of_posSemidef_antitone`), and convergence to a stabilizing CARE solution (`Matrix.kleinmanLim`, `Matrix.isStabilizingCARE_kleinmanLim`).
4. **Existence, uniqueness, and positive definiteness**: `Matrix.existsUnique_isStabilizingCARE_of_factored`, `Matrix.existsUnique_isStabilizingCARE`, `Matrix.posDef_of_isStabilizingCARE_of_posDef`, and `Matrix.existsUnique_isStabilizingCARE_and_posDef_of_posDef`.
5. **Nontrivial `Fin 2` existence and sharpness witnesses**: an unstable open-loop `Fin 2` system with rank-1 input admitting a unique stabilizing CARE solution, alongside detectability-failure (`Q = 0`) and stabilizability-failure (`B = 0`) sharpness counterexamples.

**Main declarations**

- `Matrix.IsHurwitzStabilizable`, `Matrix.isHurwitzStabilizable_def`, `Matrix.isHurwitzStabilizable_iff`, `Matrix.isHurwitzStabilizable_iff_exists_add`, `Matrix.IsHurwitzStable.isHurwitzStabilizable`, `Matrix.isHurwitzStabilizable_of_isUnit_right`.
- `Matrix.IsHurwitzDetectable`, `Matrix.isHurwitzDetectable_def`, `Matrix.isHurwitzDetectable_iff`, `Matrix.isHurwitzDetectable_iff_exists_sub`, `Matrix.isHurwitzDetectable_iff_exists_add`, `Matrix.IsHurwitzStable.isHurwitzDetectable`, `Matrix.isHurwitzDetectable_of_isUnit_right`, `Matrix.isHurwitzDetectable_iff_isHurwitzStabilizable_transpose`, `Matrix.isHurwitzStabilizable_iff_isHurwitzDetectable_transpose`.
- `Matrix.isHurwitzStable_of_lyapunov_of_isHurwitzDetectable`.
- `Matrix.isSymm_cfc_sqrt`, `Matrix.PosSemidef.transpose_cfc_sqrt_mul_cfc_sqrt`, `Matrix.kleinmanLyapunov`, `Matrix.kleinmanLyapunov_def`, `Matrix.isSymm_kleinmanLyapunov`, `Matrix.posSemidef_kleinmanLyapunov`, `Matrix.kleinmanLyapunov_lyapunov_eq`, `Matrix.eq_kleinmanLyapunov_of_lyapunov_eq`, `Matrix.existsUnique_lyapunov_eq_of_isHurwitzStable`, `Matrix.careClosedLoop_lyapunov_sub_eq`, `Matrix.kleinman_next_lyapunov_eq`, `Matrix.isHurwitzStable_careGain_of_lyapunov`, `Matrix.kleinmanGainIter`, `Matrix.kleinmanGainIter_zero`, `Matrix.kleinmanGainIter_succ`, `Matrix.kleinmanIter`, `Matrix.kleinmanIter_def`, `Matrix.kleinmanIter_zero`, `Matrix.kleinmanIter_succ`, `Matrix.isSymm_kleinmanIter`, `Matrix.posSemidef_kleinmanIter`, `Matrix.isHurwitzStable_kleinmanGainIter`, `Matrix.kleinmanIter_lyapunov_eq`, `Matrix.posSemidef_kleinmanIter_sub_succ`, `Matrix.tendsto_dotProduct_mulVec_of_posSemidef_antitone`, `Matrix.exists_tendsto_of_posSemidef_antitone`, `Matrix.kleinmanLim`, `Matrix.kleinmanLim_def`, `Matrix.tendsto_kleinmanIter`, `Matrix.posSemidef_kleinmanLim`, `Matrix.isStabilizingCARE_kleinmanLim`.
- `Matrix.existsUnique_isStabilizingCARE_of_factored`, `Matrix.existsUnique_isStabilizingCARE`, `Matrix.posDef_of_isStabilizingCARE_of_posDef`, `Matrix.existsUnique_isStabilizingCARE_and_posDef_of_posDef`.
- `Matrix.kleinmanWitnessAFinTwo`, `Matrix.kleinmanWitnessAFinTwo_def`, `Matrix.kleinmanWitnessAFinTwo_apply`, `Matrix.kleinmanWitnessBFinTwo`, `Matrix.kleinmanWitnessBFinTwo_def`, `Matrix.kleinmanWitnessBFinTwo_apply`, `Matrix.not_isHurwitzStable_kleinmanWitnessAFinTwo`, `Matrix.isHurwitzStabilizable_kleinmanWitness_fin_two`, `Matrix.existsUnique_isStabilizingCARE_kleinmanWitness_fin_two`, `Matrix.not_isHurwitzDetectable_one_zero_fin_two`, `Matrix.exists_two_posSemidef_isContinuousARE_zero_fin_two`, `Matrix.not_isHurwitzStabilizable_one_zero_fin_two`, `Matrix.not_exists_isStabilizingCARE_zero_input_fin_two`.

**Literature-linked results**

- *theorem, close match* — Unique solvability of Hurwitz Lyapunov equations, stabilization invariance and monotone convergence of Kleinman iteration, and existence/uniqueness of stabilizing CARE solutions. (6 declarations; Wonham 1968)

**Sources**: [Feitzinger, Hylla & Sachs 2009](https://doi.org/10.1137/070700978), *Inexact Kleinman-Newton Method for Riccati Equations*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Benner, Li & Penzl 2008](https://doi.org/10.1002/nla.622), *Numerical solution of large-scale Lyapunov equations, Riccati equations, and linear-quadratic optimal control problems*


### Periodic PDARE Monotonicity, Monodromy Stability, and Discounted LQR Optimality

`PaperLib.Optimization.Control.Riccati.PeriodicMonodromy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/PeriodicMonodromy.lean) · 18 public theorems · 5 definitions · 1,021 lines

Closed-loop monodromy stability, Loewner parameter monotonicity, discounted infinite-horizon LQR optimality, and finite-dimensional tightness witnesses for periodic parametric discrete-time algebraic Riccati equations (`Matrix.IsPeriodicPDARE`) on canonical `Matrix` carriers over $\mathbb{R}$, handling empty index types without extra hypotheses:

1. **Periodic feedback gain, closed-loop transitions, and monodromy**: `Matrix.periodicPDAREGain`, `Matrix.periodicPDAREClosedLoop`, `Matrix.periodicPDAREClosedLoopTraj`, and `Matrix.periodicPDAREMonodromy`.
2. **Loewner monotonicity and monodromy stability**: monotonicity of periodic PDARE solutions in the discount schedule $\gamma$ (`Matrix.isPeriodicPDARE_posSemidef_sub`), conjugation of the one-period closed-loop monodromy (`Matrix.periodicPDAREMonodromy_eq_conj`), spectral Schur stability equivalence (`Matrix.isSchurStable_periodicPDAREMonodromy_iff`), automatic stability whenever $\prod_\tau (1 - \gamma(\tau)) \le 1$ (`Matrix.isSchurStable_periodicPDAREMonodromy_of_prod_le_one`), and geometric trajectory decay and convergence to `0`.
3. **Discounted infinite-horizon LQR optimality and tightness witnesses**: exact `HasSum`, global optimality lower bound, and uniqueness of the constant-$\gamma$ PDARE feedback (`γ < 1`), plus `Fin 2` and `Fin 1` positive and sharpness witnesses.

**Main declarations**

- `Matrix.periodicPDAREGain`, `Matrix.periodicPDAREGain_def`, `Matrix.periodicPDAREClosedLoop`, `Matrix.periodicPDAREClosedLoop_def`, `Matrix.periodicPDAREClosedLoopTraj`, `Matrix.periodicPDAREClosedLoopTraj_def`, `Matrix.periodicPDAREClosedLoopTraj_zero`, `Matrix.periodicPDAREClosedLoopTraj_succ`, `Matrix.periodicPDAREMonodromy`, `Matrix.periodicPDAREMonodromy_def`.
- `Matrix.isPeriodicPDARE_posSemidef_sub`, `Matrix.periodicPDAREMonodromy_eq_conj`, `Matrix.isSchurStable_periodicPDAREMonodromy_iff`, `Matrix.isSchurStable_periodicPDAREMonodromy_of_prod_le_one`, `Matrix.periodicPDAREClosedLoopTraj_eq_monodromy_pow`, `Matrix.exists_norm_le_periodicPDAREClosedLoopTraj`, `Matrix.tendsto_periodicPDAREClosedLoopTraj_zero`.
- `Matrix.hasSum_discountedLqrCost_of_pdare`, `Matrix.le_tsum_discountedLqrCost_of_pdare`, `Matrix.tsum_discountedLqrCost_eq_iff_of_pdare`.
- `Matrix.periodicPDARE_fin_two_witnesses`, `Matrix.periodicPDARE_not_schurStable_of_neg_gamma_fin_one`.

**Literature-linked results**

- *theorem, close match* — Loewner monotonicity in the discount parameter, monodromy-power asymptotic decay of closed-loop trajectories, and optimality for discounted infinite-horizon LQR. (7 declarations; Bittanti, Colaneri & Guardabassi 1984)

**Sources**: [Bittanti, Colaneri & Guardabassi 1984](https://doi.org/10.1109/tac.1984.1103613), *Periodic solutions of periodic Riccati equations*; [Hewer 1975](https://doi.org/10.1137/0313077), *Periodicity, Detectability and the Matrix Riccati Equation*


### Periodic Parametric Discrete-Time Algebraic Riccati Equations

`PaperLib.Optimization.Control.Riccati.PeriodicParametric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/PeriodicParametric.lean) · 21 public theorems · 5 definitions · 972 lines

Scalar-parameterized and $T$-periodic discrete-time algebraic Riccati equations (PDAREs) on canonical `Matrix` carriers over $\mathbb{R}$, handling empty index types without extra hypotheses:

1. **Woodbury Riccati identity and inverse invariance**: Loewner inverse antitonicity for positive-definite matrices (`Matrix.PosDef.inv_sub_inv_posSemidef`), Woodbury representation of `Matrix.riccatiStep A B 0 R P` and its inverse when `A` is a unit, factorization through the closed-loop matrix `A - B * lqrGain A B R P`, and invariance of `Matrix.IsControllable` and `Matrix.IsObservable` under matrix inversion over $\mathbb{R}$.
2. **Periodic PDARE definitions and inverse-Stein forcing**: `Matrix.IsPeriodicPDARE`, the inverse-Stein transition matrix `Matrix.periodicPDARESteinMat`, the periodic forcing matrix `Matrix.periodicPDARESteinQ`, and the canonical inverse-Stein candidate `Matrix.periodicPDARESolution`.
3. **Existence, uniqueness, and spectral criterion**: inverse-Stein reduction on `Fin T` (`[NeZero T]`), spectral characterization of `Matrix.periodicPDARESteinMat` in terms of `spectrum ℂ ((A ^ T).map Complex.ofRealHom)` and `spectrum ℂ (A.map Complex.ofRealHom)`, and exact iff existence/uniqueness (`Matrix.existsUnique_isPeriodicPDARE_iff`).

**Main declarations**

- `Matrix.PosDef.inv_sub_inv_posSemidef`, `Matrix.riccatiStep_zero_eq_inv_add`, `Matrix.inv_riccatiStep_zero`, `Matrix.riccatiStep_zero_eq_mul_closedLoop`, `Matrix.isObservable_inv_iff`, `Matrix.isControllable_inv_iff`.
- `Matrix.IsPeriodicPDARE`, `Matrix.isPeriodicPDARE_def`, `Matrix.isPeriodicPDARE_iff`, `Matrix.periodicPDARESteinMat`, `Matrix.periodicPDARESteinMat_def`, `Matrix.periodicPDARESteinQ`, `Matrix.periodicPDARESteinQ_def`, `Matrix.isSymm_periodicPDARESteinQ`, `Matrix.posSemidef_periodicPDARESteinQ`, `Matrix.periodicPDARESolution`, `Matrix.periodicPDARESolution_def`.
- `Matrix.inv_eq_of_isPeriodicPDARE`, `Matrix.steinLinearMap_inv_of_isPeriodicPDARE`, `Matrix.isSchurStable_periodicPDARESteinMat_of_isPeriodicPDARE`, `Matrix.isSchurStable_periodicPDARESteinMat_iff_spectrum`, `Matrix.isSchurStable_periodicPDARESteinMat_iff_spectrum_base`, `Matrix.isPeriodicPDARE_periodicPDARESolution`, `Matrix.eq_periodicPDARESolution_of_isPeriodicPDARE`, `Matrix.existsUnique_isPeriodicPDARE_iff`.

**Literature-linked results**

- *theorem, close match* — Inverse-Stein reformulation of periodic parametric DAREs and exact spectral necessary and sufficient condition for existence and uniqueness of positive-definite solutions. (7 declarations; Bittanti, Colaneri & Guardabassi 1986)

**Sources**: [Bittanti, Colaneri & Guardabassi 1986](https://doi.org/10.1137/0324069), *Analysis of the Periodic Lyapunov and Riccati Equations via Canonical Decomposition*; [Bittanti, Guardabassi, Maffezzoni & Silverman 1978](https://doi.org/10.1137/0316003), *Periodic Systems: Controllability and the Matrix Riccati Equation*


### Symmetric Spectral Extremal Bridges, Weighted Operator Norms, and Riccati Perturbation Theory

`PaperLib.Optimization.Control.Riccati.Perturbation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/Perturbation.lean) · 32 public theorems · 1 definitions · 1,301 lines

Quantitative spectral, operator-norm, and perturbation foundations for discrete-time linear-quadratic regulation (LQR) and the discrete-time algebraic Riccati equation (DARE) over $\mathbb{R}$, built on canonical `Matrix.IsHermitian.eigenvalues₀`, `Matrix.l2CondNumber`, `Matrix.weightedNorm`, `Matrix.weightedOpNorm`, and `Matrix.PosDef.posDef_cfcSqrt`:

1. **Symmetric spectral extremal bridges**: quadratic-form `ℓ²` operator-norm criterion (`Matrix.l2_opNorm_le_of_posSemidef_quad`), exact spectral-norm eigenvalue identities (`Matrix.l2_opNorm_eq_eigenvalues₀_zero`, `Matrix.PosDef.l2_opNorm_inv_eq_inv_eigenvalues₀_last`, `Matrix.PosDef.l2_opNorm_inv_le_inv_eigenvalues₀_last`), and condition-number identity `W.l2CondNumber = λ_max(W) / λ_min(W)` (`Matrix.PosDef.l2CondNumber_eq_eigenvalues₀_zero_div_last`).
2. **`W`-induced matrix operator norm and Schur stability** (extending `PaperLib.NumericalAnalysis.LinearAlgebra.RestrictedAdditiveSchwarz`): action on `Matrix.weightedNorm` (`Matrix.weightedNorm_mulVec_toEuclideanLin_le`), empty-index-free identity and power submultiplicativity (`Matrix.weightedOpNorm_one_le`, `Matrix.weightedOpNorm_pow_le_of_posDef`), condition-number equivalence with the `ℓ²` operator norm (`Matrix.weightedOpNorm_le_sqrt_l2CondNumber_mul_l2_opNorm`, `Matrix.l2_opNorm_le_sqrt_l2CondNumber_mul_weightedOpNorm`), weighted contraction Schur stability (`Matrix.isSchurStable_of_weightedOpNorm_lt_one`), and gain-perturbation closed-loop stability (`Matrix.isSchurStable_closedLoop_of_l2_opNorm_sub`).
3. **Stein contraction, exact Riccati difference, value-iteration convergence, and Woodbury**: strict positive definiteness of DARE solutions with $Q \succ 0$ (`Matrix.posDef_of_dare_of_posDef`), closed-loop $P$-weighted contraction bound `≤ √(1 - λ_min(Q) / λ_max(P))` (`Matrix.weightedOpNorm_closedLoop_le_of_dare`, `Matrix.weightedOpNorm_closedLoop_lt_one_of_dare`), Kalman gain Lipschitz difference (`Matrix.lqrGain_sub_lqrGain`, `Matrix.l2_opNorm_lqrGain_sub_le`), exact bilinear Riccati difference (`Matrix.riccatiStep_sub_riccatiStep_eq_bilinear`) and Loewner linearization bound (`Matrix.posSemidef_transpose_closedLoop_mul_sub_riccatiStep_sub`), geometric convergence of value iteration from $P_f \succeq P$ (`Matrix.riccatiIter_sub_dare_bounds`, `Matrix.l2_opNorm_riccatiIter_sub_dare_le`), policy-evaluation Lyapunov operator `Matrix.lyapunovStep` and DARE error sandwich (`Matrix.lyapunovStep_sub_riccatiStep`, `Matrix.lyapunovStep_sub_dare_bounds`), Woodbury identity (`Matrix.isUnit_one_add_mul_inv_mul`, `Matrix.woodbury_sub_inv_mul`, `Matrix.weightedOpNorm_woodbury_inv_le_one`), and concrete `Fin 2` witnesses.

**Main declarations**

- `Matrix.l2_opNorm_le_of_posSemidef_quad`, `Matrix.l2_opNorm_eq_eigenvalues₀_zero`, `Matrix.PosDef.l2_opNorm_inv_eq_inv_eigenvalues₀_last`, `Matrix.PosDef.l2_opNorm_inv_le_inv_eigenvalues₀_last`, `Matrix.PosDef.l2CondNumber_eq_eigenvalues₀_zero_div_last`.
- `Matrix.weightedOpNorm_sub_le`, `Matrix.weightedNorm_mulVec_toEuclideanLin_le`, `Matrix.weightedOpNorm_one_le`, `Matrix.weightedOpNorm_pow_le_of_posDef`, `Matrix.weightedOpNorm_le_sqrt_l2CondNumber_mul_l2_opNorm`, `Matrix.l2_opNorm_le_sqrt_l2CondNumber_mul_weightedOpNorm`, `Matrix.isSchurStable_of_weightedOpNorm_lt_one`, `Matrix.isSchurStable_closedLoop_of_l2_opNorm_sub`.
- `Matrix.posDef_of_dare_of_posDef`, `Matrix.weightedOpNorm_closedLoop_le_of_dare`, `Matrix.weightedOpNorm_closedLoop_lt_one_of_dare`, `Matrix.isSchurStable_closedLoop_of_dare`, `Matrix.lqrGain_sub_lqrGain`, `Matrix.l2_opNorm_lqrGain_sub_le`, `Matrix.riccatiStep_sub_riccatiStep_eq_bilinear`, `Matrix.posSemidef_transpose_closedLoop_mul_sub_riccatiStep_sub`, `Matrix.riccatiIter_sub_dare_bounds`, `Matrix.l2_opNorm_riccatiIter_sub_dare_le`, `Matrix.lyapunovStep`, `Matrix.lyapunovStep_sub_riccatiStep`, `Matrix.lyapunovStep_sub_dare_bounds`, `Matrix.isUnit_one_add_mul_inv_mul`, `Matrix.woodbury_sub_inv_mul`, `Matrix.weightedOpNorm_woodbury_inv_le_one`, `Matrix.exists_weightedOpNorm_contraction_witness_fin_two`, `Matrix.exists_noncommuting_woodbury_norm_gt_one_fin_two`.

**Literature-linked results**

- *theorem, close match* — Symmetric spectral operator-norm and condition-number formulas, Riccati-Lyapunov perturbation bounds, and weighted operator-norm contraction of Woodbury inverses. (7 declarations; Sun 1998)

**Sources**: [Sun 1998](https://doi.org/10.1137/s0895479895291303), *Perturbation Theory for Algebraic Riccati Equations*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Discrete-Time Riccati Policy Iteration

`PaperLib.Optimization.Control.Riccati.PolicyIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/PolicyIteration.lean) · 17 public theorems · 3 definitions · 621 lines

This module develops Howard–Hewer policy iteration for discrete-time linear-quadratic regulation (LQR) and the discrete-time algebraic Riccati equation (DARE) on canonical `Matrix` carriers over $\mathbb{R}$, handling empty index types (`IsEmpty n`, `IsEmpty m`, `IsEmpty p`) without extra hypotheses. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Matrix.hewerPolicyIter`: coupled policy-iteration recursion `(K_j, P_j)` alternating Stein policy evaluation with Kalman–LQR greedy gain updates.
- `Matrix.hewerGainIter`: feedback gain iterate $K_j$.
- `Matrix.hewerCostIter`: cost-to-go matrix iterate $P_j$.

**Main results**

- `Matrix.isSchurStable_hewerGainIter`: inductive preservation of closed-loop Schur stability along policy iteration under `R.PosDef`, detectability of `(A, C)`, and initial stability of `A - B * K₀`.
- `Matrix.posSemidef_hewerCostIter`, `Matrix.isSymm_hewerCostIter`: symmetry and positive semidefiniteness of every cost-to-go iterate $P_j$.
- `Matrix.posSemidef_hewerCostIter_sub_succ`: Loewner monotone decrease $P_{j+1} \preceq P_j$.
- `Matrix.posSemidef_hewerCostIter_sub_loewnerLim`: lower dominance $P_\star \preceq P_j$ by the stabilizing DARE solution.
- `Matrix.tendsto_hewerCostIter`, `Matrix.tendsto_hewerGainIter`: global entrywise convergence of $(P_j)$ and $(K_j)$ to the unique stabilizing DARE solution $P_\star$ and optimal feedback gain $K_\star$.
- `Matrix.hewerPolicyIter_fin_two_witness`: concrete `Fin 2` non-vacuity and sharpness witness for the unstable identity plant converging to the golden-ratio DARE solution.

**Literature-linked results**

- *theorem, close match* — Preservation of closed-loop Schur stability, Loewner monotone decrease of policy-evaluation costs, and convergence of discrete-time policy iteration to the optimal DARE solution and gain. (6 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Hewer 1975](https://doi.org/10.1137/0313077), *Periodicity, Detectability and the Matrix Riccati Equation*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Open Cones, Similarity Invariance, and Real PBH Detectability/Stabilizability

`PaperLib.Optimization.Control.Riccati.RealPBH` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/RealPBH.lean) · 11 public theorems · 0 definitions · 741 lines

This module establishes topological openness of positive-definite symmetric cones and Hurwitz-stable real matrices, reindexing and block upper-triangular Hurwitz invariance, and the real Popov–Belevitch–Hautus (PBH) spectral criteria for continuous-time detectability and stabilizability:

1. **Topological openness of positive definiteness and Hurwitz stability**:
- `Matrix.eventually_posDef_of_isSymm` and `Matrix.isOpen_posDef_symm`: positive definiteness is an open condition on real symmetric matrices.
- `Matrix.isOpen_isHurwitzStable`: Hurwitz stability is open on `Matrix n n ℝ` via continuous Lyapunov Gramians.
2. **Reindexing and block upper-triangular Hurwitz criteria**:
- `Matrix.isHurwitzStable_submatrix_iff`, `Matrix.isHurwitzStable_fromBlocks_zero₂₁`, `Matrix.isContinuousStabilizable_reindex_iff`, and `Matrix.isContinuousDetectable_reindex_iff`.
3. **Real PBH detectability/stabilizability and output-Gramian invariance**:
- `Matrix.isContinuousDetectable_real_iff_pbh` and `Matrix.isContinuousStabilizable_real_iff_pbh` proved via the Kalman observable canonical decomposition.
- `Matrix.isObservable_of_transpose_mul_eq` and `Matrix.isContinuousDetectable_of_transpose_mul_eq`: observability and continuous detectability depend only on `Cᵀ * C`.

**Main declarations**

- `Matrix.eventually_posDef_of_isSymm`, `Matrix.isOpen_posDef_symm`, `Matrix.isOpen_isHurwitzStable`.
- `Matrix.isHurwitzStable_submatrix_iff`, `Matrix.isHurwitzStable_fromBlocks_zero₂₁`, `Matrix.isContinuousStabilizable_reindex_iff`, `Matrix.isContinuousDetectable_reindex_iff`.
- `Matrix.isContinuousDetectable_real_iff_pbh`, `Matrix.isContinuousStabilizable_real_iff_pbh`, `Matrix.isObservable_of_transpose_mul_eq`, `Matrix.isContinuousDetectable_of_transpose_mul_eq`.

**Literature-linked results**

- *theorem, close match* — Openness of positive-definite and Hurwitz-stable matrix cones, block-triangular Hurwitz stability, and real PBH spectral characterizations of detectability and stabilizability. (7 declarations; Kailath 1980)

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Gilbert 1963](https://doi.org/10.1137/0301009), *Controllability and Observability in Multivariable Control Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*


### Spatial Exponential Decay for Discrete-Time Algebraic Riccati Equations

`PaperLib.Optimization.Control.Riccati.SpatialDecay` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/SpatialDecay.lean) · 9 public theorems · 5 definitions · 1,473 lines

This module proves network-size-independent spatial exponential decay (`Matrix.HasSpatialExpDecay`) for both the optimal feedback gain `K = lqrGain A B R P` (Shin–Anitescu–Zavala, 2022) and the stabilizing solution `P` of the discrete-time algebraic Riccati equation (DARE) (Sperl–Saluzzi– Kalise–Grüne, 2023/2025) on bounded-degree symmetric graphs, via the finite-horizon LQR Karush–Kuhn–Tucker (KKT) saddle-point operator:

1. **Horizon-`N` graph-partitioned LQR KKT saddle-point operator (`lqrKKTFiber`, `lqrKKTMatrix`)**: symmetry, horizon-independent `b`-block-bandedness on `D`, and horizon- and dimension-independent spectral norm bound `‖lqrKKTMatrix A B Q R N‖ ≤ 3 * L + 2`.
2. **Horizon- and dimension-independent coercivity (`lqrKKTMatrix_coercive`)**: using the exact KKT energy identity, forward `ℓ²` geometric convolution along the detectable injection `A - L_det * C`, and backward anticausal `ℓ²` geometric convolution along the stabilizable feedback `A - B * K_stab`, we prove `α * ‖z‖ ≤ ‖(lqrKKTMatrix A B (Cᵀ * C) R N).toEuclideanLin z‖` with `0 < α` depending **only** on `(L, η, κ, μ)` and **independent** of both the horizon `N` and `Fintype.card V`.
3. **Exact finite-horizon dynamic-programming / KKT block-inverse bridge and infinite-horizon limit (`riccatiIter_and_lqrGain_eq_of_lqrKKTMatrix_inv`, `hasSpatialExpDecay_isStabilizingDARE`)**: exact extraction of `lqrGain A B R (riccatiIter A B (Cᵀ * C) R 0 N)` and `riccatiIter A B (Cᵀ * C) R 0 (N + 1)` from `(lqrKKTMatrix A B (Cᵀ * C) R (N + 1))⁻¹`, passing to the infinite-horizon limit `N → ∞` via `HasSpatialExpDecay.of_tendsto` to obtain uniform `(C_P, ρ)` and `(C_K, ρ)` independent of `Fintype.card V`.
4. **Concrete non-vacuity witness**: non-diagonal coupled `Fin 3` path-graph DARE witness with verified stabilizing DARE and spatial exponential decay.

**Main declarations**

- `Matrix.lqrKKTFiber`, `Matrix.lqrKKTMatrix`, `Matrix.isSymm_lqrKKTMatrix`, `Matrix.isGraphBlockBanded_lqrKKTMatrix`, `Matrix.lqrKKTMatrix_opNorm_le`
- `Matrix.lqrKKTCoercivityAlpha`, `Matrix.lqrKKTCoercivityAlpha_pos`, `Matrix.lqrKKTMatrix_coercive`
- `Matrix.riccatiIter_and_lqrGain_eq_of_lqrKKTMatrix_inv`, `Matrix.hasSpatialExpDecay_isStabilizingDARE`, `Matrix.exists_hasSpatialExpDecay_dare_constants`
- `Matrix.exists_coupled_dare_spatial_decay_fin_three`

**Literature-linked results**

- *theorem, close match* — Graph-bandedness and coercivity of the LQR KKT matrix and network-size-independent spatial exponential decay of the stabilizing DARE solution and optimal feedback gain. (7 declarations; Shin, Anitescu & Zavala 2022)

**Sources**: [Shin, Anitescu & Zavala 2022](https://doi.org/10.1137/21m1391079), *Exponential Decay of Sensitivity in Graph-Structured Nonlinear Programs*; [Demko, Moss & Smith 1984](https://doi.org/10.1090/s0025-5718-1984-0758197-9), *Decay Rates for Inverses of Band Matrices*


### State-Dependent Algebraic Riccati Equations, Smooth Parameter Dependence, and SDRE Stability

`PaperLib.Optimization.Control.Riccati.StateDependent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/StateDependent.lean) · 20 public theorems · 10 definitions · 1,243 lines

Flags: 1 formalization caveat

This module develops the canonical stabilizing continuous-time algebraic Riccati equation (CARE) selector, smooth parameter dependence via the implicit function theorem, and Mracek–Cloutier local exponential and asymptotic stability for state-dependent Riccati equation (SDRE) feedback control:

1. **State-dependent stabilizing CARE selector (`Matrix.stabilizingCARE`)**:
- Canonical selector `Matrix.stabilizingCARE A B R Q` with uniqueness (`Matrix.stabilizingCARE_eq_of_isStabilizingCARE`), positive semidefiniteness (`Matrix.posSemidef_stabilizingCARE`), closed-loop CARE satisfaction (`Matrix.isStabilizingCARE_stabilizingCARE`, `Matrix.posSemidef_and_isStabilizingCARE_stabilizingCARE`), and strict positive definiteness under observability (`Matrix.posDef_stabilizingCARE_of_isObservable`).
2. **Local persistence and `C^k` smooth dependence**:
- `Matrix.eventually_isStabilizingCARE`, `Matrix.contDiffAt_stabilizingCARE` (entrywise `C^k` regularity for all `k : ℕ∞ω`), and `Matrix.continuousAt_stabilizingCARE` proved via `ContDiffAt.implicitFunction` on the symmetric matrix subspace.
3. **Mracek–Cloutier SDRE local exponential and asymptotic stability (`ODE`)**:
- Closed-loop SDRE vector field `ODE.sdreClosedLoopField`, Fréchet differentiability at `0` from matrix continuity (`ODE.hasFDerivAt_mulVec_zero_of_continuousAt`, `ODE.hasFDerivAt_sdreClosedLoopField`), local ball exponential decay (`ODE.exists_ball_localExpDecay_sdre`), `ODE.isExpStableOn_sdre`, and `ODE.isAsympStableOn_sdre` (both under point continuity and `C^1` interior-domain assumptions).
4. **Concrete `Fin 2` positive and sharpness witnesses**:
- Explicit smooth state-dependent CARE and SDRE stability witness on `Fin 2` (`Matrix.stateDependentCARE_fin_two_witness`), and an explicit unobservable unstable-mode detectability counterexample on `Fin 2` (`Matrix.not_isContinuousDetectable_fin_two_witness`).

**Main declarations**

- `Matrix.stabilizingCARE`, `Matrix.stabilizingCARE_def`, `Matrix.stabilizingCARE_eq_of_isStabilizingCARE`, `Matrix.posSemidef_stabilizingCARE`, `Matrix.isStabilizingCARE_stabilizingCARE`, `Matrix.posSemidef_and_isStabilizingCARE_stabilizingCARE`, `Matrix.posDef_stabilizingCARE_of_isObservable`, `Matrix.eventually_isStabilizingCARE`, `Matrix.contDiffAt_stabilizingCARE`, `Matrix.continuousAt_stabilizingCARE`.
- `ODE.sdreClosedLoopField`, `ODE.sdreClosedLoopField_def`, `ODE.sdreClosedLoopField_apply`, `ODE.sdreClosedLoopField_zero`, `ODE.hasFDerivAt_mulVec_zero_of_continuousAt`, `ODE.hasFDerivAt_sdreClosedLoopField`, `ODE.exists_ball_localExpDecay_sdre`, `ODE.isExpStableOn_sdre`, `ODE.isAsympStableOn_sdre`, `ODE.isAsympStableOn_sdre_of_contDiffOn`.
- `Matrix.stateDependentCARE_fin_two_witness`, `Matrix.not_isContinuousDetectable_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Smoothness of the stabilizing CARE solution map via the implicit function theorem and local exponential and asymptotic stability of the SDRE closed-loop system. (7 declarations; Banks, Lewis & Tran 2007)

**Sources**: [Banks, Lewis & Tran 2007](https://doi.org/10.1007/s10589-007-9015-2), *Nonlinear feedback controllers and compensators: a state-dependent Riccati equation approach*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Finite-Horizon Time-Varying LQR with Cross-Terms and Matrix Trajectories

`PaperLib.Optimization.Control.Riccati.TimeVarying` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Riccati/TimeVarying.lean) · 73 public theorems · 15 definitions · 1,343 lines

Time-varying discrete-time finite-horizon linear-quadratic regulation (LQR) with stagewise state-input cross-terms $C^{\mathrm{xu}}_k$, over canonical `Matrix` carriers on $\mathbb{R}$ and commutative semirings, handling empty index types (`IsEmpty n`, `IsEmpty m`, `IsEmpty p`) without extra hypotheses:

- **Time-varying state and matrix trajectories**: `Matrix.ltvControlTrajectory` starting at an arbitrary initial step $k_0 \in \mathbb{N}$ ($x_k = x_0$ for $k \le k_0$, $x_{k+1} = A_k x_k + B_k u_k$ for $k \ge k_0$), its matrix-valued counterpart `Matrix.ltvControlMatrixTrajectory`, causal congruence, columnwise characterization, and bridges to `PaperLib.Dynamics.stateRollout` and time-invariant `Matrix.controlTrajectory`.
- **Cross-term stage cost and time-varying Riccati recursion**: `Matrix.stageQuadCost`, `Matrix.stageCostBlock`, `Matrix.tvLqrControlHessian`, `Matrix.tvLqrGain`, `Matrix.tvRiccatiStep`, and backward recursion `Matrix.tvRiccatiMatrix` from terminal weight $S_f$ at horizon $N$.
- **Single-step completion of squares & Joseph representation**: vector and matrix completion of squares, pointwise Bellman optimality, symmetric positive-semidefinite Joseph representation, and propagation of positive semidefiniteness along `Matrix.tvRiccatiMatrix`.
- **Finite-horizon dynamic programming (vector & Frobenius matrix forms)**: exact completion-of-squares telescoping on `[k₀, N)`, global optimality, and **uniqueness** of the optimal feedback trajectory and controls for both vector LQR and matrix-valued Frobenius LQR (`Matrix.tvLqrMatrixFiniteCost`), plus recovery of `Matrix.lqrFiniteCost` when time-invariant with zero cross-terms and `k₀ = 0`, and `Fin 2` witnesses.

**Main declarations**

- `Matrix.ltvControlTrajectory`, `Matrix.ltvControlMatrixTrajectory`, `Matrix.ltvControlTrajectory_eq_stateRollout`, `Matrix.ltvControlTrajectory_const_eq`.
- `Matrix.stageQuadCost`, `Matrix.stageCostBlock`, `Matrix.tvLqrControlHessian`, `Matrix.tvLqrGain`, `Matrix.tvRiccatiStep`, `Matrix.tvRiccatiMatrix`, `Matrix.tvLqrFiniteCost`, `Matrix.tvLqrMatrixFiniteCost`.
- `Matrix.posDef_tvLqrControlHessian`, `Matrix.tv_lqr_step_completion_of_squares`, `Matrix.tv_lqr_matrix_joseph_completion_of_squares`, `Matrix.tvRiccatiStep_eq_joseph`, `Matrix.posSemidef_tvRiccatiStep`, `Matrix.posSemidef_tvRiccatiMatrix`.
- `Matrix.tvLqrFiniteCost_eq_completion_of_squares`, `Matrix.tvLqrOptimalTrajectory`, `Matrix.tvLqrOptimalControl`, `Matrix.tvLqrFiniteCost_lqrOptimalControl`, `Matrix.tvLqrFiniteCost_lqrOptimalControl_le`, `Matrix.tvLqrFiniteCost_eq_optimal_iff`.
- `Matrix.tvLqrOptimalMatrixTrajectory`, `Matrix.tvLqrOptimalMatrixControl`, `Matrix.tvLqrMatrixFiniteCost_eq_sum_cols`, `Matrix.tvLqrMatrixFiniteCost_optimal_le`, `Matrix.tvLqrMatrixFiniteCost_eq_optimal_iff`, `Matrix.tvLqrFiniteCost_const_zero_cross_eq`.
- `Matrix.exists_tvLqr_nonzero_cross_witness_fin2`, `Matrix.exists_tvLqr_indefinite_stageBlock_neg_cost_fin2`.

**Literature-linked results**

- *theorem, close match* — Global optimality and uniqueness of time-varying discrete-time finite-horizon LQR feedback controls with cross terms for both vector and matrix trajectories. (6 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Anderson & Moore 1981](https://doi.org/10.1137/0319002), *Detectability and Stabilizability of Time-Varying Discrete-Time Linear Systems*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Continuous-Time Admissible Sets, Maximal Robust Positively Invariant Sets, and Barrier Conditions

`PaperLib.Optimization.Control.RobustInvariantSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RobustInvariantSet.lean) · 70 public theorems · 22 definitions · 1,202 lines

Foundational set-theoretic, trigonometric-saturation, Carathéodory-trajectory, and Pontryagin barrier theory for continuous-time nonlinear systems with measurable disturbances on real Banach spaces, proved under standard Lean axioms:

1. **Constrained state space and active-constraint geometry (`namespace Dynamics`)**: closed constraint set `Dynamics.constrainedStateSet g = {x | ∀ i, g i x ≤ 0}`, strict interior `Dynamics.strictConstrainedStateSet g = {x | ∀ i, g i x < 0}`, active constraint boundary `Dynamics.activeConstraintBoundary g = {x | ∃ i, g i x = 0}`, active index sets `Dynamics.activeConstraintIndices g x`, partition identities, and topological closedness and openness.
2. **Interval saturation and sinusoidal box extrema (`namespace Real`)**: box clamping `Real.sat x hi lo = max lo (min hi x)`, range membership, endpoint saturation, metric projection optimality `|x - Real.sat x hi lo| ≤ |x - y|`, `1`-Lipschitz continuity, and exact box maximization and minimization of `u ↦ Real.sin (u - δ)` on `[lo, hi]` and symmetric intervals `[-B, B]`.
3. **Continuous-time disturbed Carathéodory trajectories, admissible sets, and MRPI sets (`namespace Dynamics`)**: measurable disturbance processes `Dynamics.MeasurableDisturbanceSet D t₀`, Carathéodory integral solutions `Dynamics.IsCaratheodorySolFrom f d t₀ x₀ x`, time-shift, translation, and gluing concatenation, the admissible set `Dynamics.admissibleSet f D G t₀`, continuous-time robust positive invariance `Dynamics.IsContRobustPosInvariant`, the maximal robust positively invariant (MRPI) set `Dynamics.mrpiSet f D G t₀`, invariance and `IsGreatest` / `sUnion` maximality of the MRPI set, disturbance monotonicity, subsingleton collapse, and semi-permeability / non-reentry criteria.
4. **Barrier sets and Pontryagin invariance-barrier necessary conditions (`namespace Dynamics`)**: interior-relative boundary barriers `Dynamics.barrierSet A G_minus = frontier A ∩ G_minus` (`[\partial \mathcal{A}]_-` and `[\partial \mathcal{M}]_-`), backward adjoint trajectories `Dynamics.IsAdjointTrajectoryOn`, maximized and minimized zero-Hamiltonian conditions, ultimate constraint tangentiality `Dynamics.IsMaxUltimateTangentialAt` and `Dynamics.IsMinUltimateTangentialAt`, bundled barrier necessary conditions `Dynamics.SatisfiesMRPIBarrierConditions` and `Dynamics.SatisfiesAdmissibleBarrierConditions`, Hamiltonian invariance, costate-negation duality, and explicit double-integrator witnesses.

**Main definitions**

- `Dynamics.constrainedStateSet`, `Dynamics.strictConstrainedStateSet`, `Dynamics.activeConstraintBoundary`, `Dynamics.activeConstraintIndices`: inequality-constrained state sets and active constraint indices.
- `Real.sat`: interval saturation (box clamping) operator.
- `Dynamics.MeasurableDisturbanceSet`, `Dynamics.IsCaratheodorySolFrom`, `Dynamics.admissibleSet`, `Dynamics.IsContRobustPosInvariant`, `Dynamics.mrpiSet`: Carathéodory trajectories, admissible sets, and continuous-time MRPI sets.
- `Dynamics.barrierSet`, `Dynamics.IsAdjointTrajectoryOn`, `Dynamics.IsMaxHamiltonianZeroOn`, `Dynamics.IsMinHamiltonianZeroOn`, `Dynamics.IsMaxUltimateTangentialAt`, `Dynamics.IsMinUltimateTangentialAt`, `Dynamics.SatisfiesMRPIBarrierConditions`, `Dynamics.SatisfiesAdmissibleBarrierConditions`: barrier sets and Pontryagin invariance-barrier necessary conditions.

**Main results**

- `Dynamics.strictConstrainedStateSet_subset`, `Dynamics.strictConstrainedStateSet_disjoint_activeConstraintBoundary`, `Dynamics.constrainedStateSet_eq_union`, `Dynamics.isClosed_constrainedStateSet`, `Dynamics.isOpen_strictConstrainedStateSet`, `Dynamics.frontier_constrainedStateSet_subset`.
- `Real.sat_mem_Icc`, `Real.sat_eq_of_mem_Icc`, `Real.sat_eq_right_of_le`, `Real.sat_eq_left_of_ge`, `Real.abs_sub_sat_le`, `Real.lipschitzWith_sat`, `Real.continuous_sat`, `Real.sin_le_sin_sat_add_half_pi`, `Real.sin_sat_sub_half_pi_le_sin`, `Real.sin_le_sin_sat_add_half_pi_symm`, `Real.sin_sat_sub_half_pi_le_sin_symm`.
- `Dynamics.IsCaratheodorySolFrom.apply_self`, `Dynamics.IsCaratheodorySolFrom.of_hasDerivWithinAt`, `Dynamics.IsCaratheodorySolFrom.shift`, `Dynamics.IsCaratheodorySolFrom.translate`, `Dynamics.IsCaratheodorySolFrom.concat`, `Dynamics.isContRobustPosInvariant_mrpiSet`, `Dynamics.isGreatest_mrpiSet`, `Dynamics.mrpiSet_eq_sUnion_rpi`, `Dynamics.mrpiSet_subset_admissibleSet`, `Dynamics.mrpiSet_antitone_disturbance`, `Dynamics.admissibleSet_monotone_disturbance`, `Dynamics.mem_mrpiSet_iff_mem_admissibleSet_of_subsingleton`, `Dynamics.mrpiSet_eq_admissibleSet_of_subsingleton`, `Dynamics.not_mem_mrpiSet_of_exists_notMem`, `Dynamics.not_mem_mrpiSet_of_eventually_notMem`, `Dynamics.not_mem_admissibleSet_of_notMem_before_exit`, `Dynamics.not_mem_admissibleSet_of_notMem_on_Icc`.
- `Dynamics.IsAdjointTrajectoryOn.neg`, `Dynamics.IsAdjointTrajectoryOn.hamiltonian_const_of_fixed_disturbance`, `Dynamics.SatisfiesMRPIBarrierConditions.terminal_mem_boundary`, `Dynamics.SatisfiesAdmissibleBarrierConditions.terminal_mem_boundary`, `Dynamics.IsMaxHamiltonianZeroOn.neg`, `Dynamics.IsMinHamiltonianZeroOn.neg`, `Dynamics.barrier_nonpos_on_Icc_of_deriv_nonpos`, `Dynamics.witness_doubleIntegrator_admissible_barrier`, `Dynamics.witness_doubleIntegrator_mrpi_barrier`.

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Clarke, Ledyaev, Stern & Wolenski 1998](https://doi.org/10.1007/b97650), *Nonsmooth Analysis and Control Theory*; [Goulart, Kerrigan & Maciejowski 2006](https://doi.org/10.1016/j.automatica.2005.08.023), *Optimization over state feedback policies for robust control with constraints*; [Ames, Xu, Grizzle & Tabuada 2016](https://doi.org/10.1109/tac.2016.2638961), *Control Barrier Function Based Quadratic Programs for Safety Critical Systems*; [Kurzhanski & Varaiya 2002](https://doi.org/10.1080/1055678021000012426), *On Ellipsoidal Techniques for Reachability Analysis. Part I: External Approximations*


### Maximal Output Admissible Sets, Finite Determination, and Schur Stability Algebra

`PaperLib.Optimization.Control.RobustOutputSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RobustOutputSet.lean) · 35 public theorems · 8 definitions · 1,031 lines

This module develops algebraic closure properties of discrete-time Schur-stable matrices and the finite-determination theory of maximal robust positive invariant (output admissible) sets for discrete-time linear systems subject to persistent disturbances:

1. **Schur stability algebra and block compositions (`namespace Matrix`)**: invertibility of `1 - A` and unique steady-state equilibria $x = A x + B r$ with explicit formula $\bar{x} = (I - A)^{-1} B r$, explicit block upper-triangular power expansion and Schur stability preservation for block upper-triangular matrices, block diagonal matrices, dependently typed `Matrix.blockDiagonal'`, and Kronecker products `A ⊗ₖ B`.
2. **Linear output admissible sets and finite determination (`namespace Dynamics`)**: the $t$-step output admissible horizon `Dynamics.linearOutputAdmissibleHorizon` and maximal output admissible set `Dynamics.linearOutputAdmissibleSet`, exact unwinding characterizations via `Matrix.disturbanceTrajectory`, closedness, convexity, compactness from bounded horizons, the Gilbert–Tan / Gilbert–Kolmanovsky finite determination theorem under uniform disturbance margins, its zero-disturbance specialization, an explicit `Fin 2 → ℝ` example, and a compact polyhedral `Fin 3 → ℝ` counterexample showing sharpness of strict positive margin (`ε > 0`).

**Main declarations**

- `Matrix.isUnit_one_sub_of_isSchurStable`, `Matrix.mulVec_add_eq_self_iff_eq_one_sub_inv_mulVec`, `Matrix.existsUnique_eq_mulVec_add_of_isSchurStable`, `Matrix.fromBlocks_upper_pow`, `Matrix.IsSchurStable.fromBlocks_upper`, `Matrix.IsSchurStable.fromBlocks_diag`, `Matrix.IsSchurStable.blockDiagonal'`, `Matrix.kronecker_pow`, `Matrix.IsSchurStable.kronecker`.
- `Dynamics.linearOutputAdmissibleHorizon`, `Dynamics.linearOutputAdmissibleSet`, `Dynamics.mem_linearOutputAdmissibleHorizon_iff`, `Dynamics.mem_linearOutputAdmissibleSet_iff`, `Dynamics.isRobustPositiveInvariantSet_linearOutputAdmissibleSet`, `Dynamics.isGreatest_linearOutputAdmissibleSet`, `Dynamics.isClosed_linearOutputAdmissibleHorizon`, `Dynamics.isClosed_linearOutputAdmissibleSet`, `Dynamics.convex_linearOutputAdmissibleHorizon`, `Dynamics.convex_linearOutputAdmissibleSet`, `Dynamics.isCompact_linearOutputAdmissibleHorizon`, `Dynamics.isCompact_linearOutputAdmissibleSet`, `Dynamics.exists_linearOutputAdmissibleHorizon_succ_eq`, `Dynamics.exists_linearOutputAdmissibleHorizon_succ_eq_of_isBounded`, `Dynamics.exists_linearOutputAdmissibleHorizon_succ_eq_zero_disturbance`, `Dynamics.exists_linearOutputAdmissibleSet_nontrivial_witness`, `Dynamics.exists_not_finitelyDetermined_linearOutputAdmissibleHorizon`.

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Camacho & Bordons 1999](https://doi.org/10.1007/978-1-4471-3398-8), *Model Predictive Control*; [Mayne, Rawlings, Rao & Scokaert 2000](https://doi.org/10.1016/s0005-1098(99)00214-9), *Constrained model predictive control: Stability and optimality*; [Goulart, Kerrigan & Maciejowski 2006](https://doi.org/10.1016/j.automatica.2005.08.023), *Optimization over state feedback policies for robust control with constraints*


### Parameterized State Rollout Sensitivity and Recursive Fréchet Chain Rules

`PaperLib.Optimization.Control.RolloutSensitivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/RolloutSensitivity.lean) · 35 public theorems · 4 definitions · 548 lines

Fréchet sensitivity calculus and discrete sensitivity propagators (backpropagation through time) for parameterized discrete-time state rollouts and stage decisions over general real normed spaces, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Parameterized state rollouts and stage decisions** (`Dynamics.paramStateRollout`, `Dynamics.paramStageDecision`): trajectories from `s₀ : S` under stage input maps `m : ℕ → W → U`, decision layers `layer : ℕ → S × U → X`, and state projection `proj : X → S`, built directly on `PaperLib.Dynamics.stateRollout` with strict causality congruence and `PaperLib.Dynamics.rolledOutOutput` identification.
2. **Discrete sensitivity propagator and state-path adjustment** (`Dynamics.rolloutPropagator`, `Dynamics.statePathAdjustment`): continuous linear propagator operators across stages, cocycle composition, stage-interval congruence, recursive state-path sensitivity accumulation, vanishing under zero state Jacobians, and direct-plus-state-path sum splitting.
3. **Stage-0 and recursive Fréchet chain rules**: exact one-step Fréchet derivative formulas for parameterized stage decisions and state transitions in both `HasFDerivAt` and `fderiv` forms, together with inductive differentiability along rollouts.

**Main definitions**

- `Dynamics.paramStateRollout`: parameterized discrete-time state rollout `s_k(w)` starting at `s₀` under transition `(j, s, u) ↦ proj (layer j (s, u))`.
- `Dynamics.paramStageDecision`: parameterized stage-`k` decision `layer k (s_k(w), m k w)`.
- `Dynamics.rolloutPropagator`: discrete sensitivity propagator transporting stage-`j` decision perturbations forward to stage `k`.
- `Dynamics.statePathAdjustment`: cumulative state-path sensitivity adjustment summing indirect parameter effects from strictly earlier stages `j < k`.

**Main results**

- `Dynamics.paramStateRollout_congr`, `Dynamics.paramStateRollout_congr_control`, `Dynamics.paramStageDecision_congr`, `Dynamics.paramStageDecision_eq_rolledOutOutput`: causal congruence and `PaperLib.Dynamics.rolledOutOutput` bridge.
- `Dynamics.rolloutPropagator_comp`, `Dynamics.rolloutPropagator_congr`, `Dynamics.rolloutPropagator_zero_of_lt`, `Dynamics.statePathAdjustment_succ`, `Dynamics.statePathAdjustment_eq_zero_of_Js_zero`, `Dynamics.sum_rolloutPropagator_eq_direct_add_statePath`: cocycle composition, recursive sensitivity accumulation, vanishing criteria, and direct-plus-state-path splitting.
- `Dynamics.hasFDerivAt_paramStateRollout_zero`, `Dynamics.hasFDerivAt_paramStageDecision_step`, `Dynamics.hasFDerivAt_paramStageDecision_zero`, `Dynamics.fderiv_paramStageDecision_zero`, `Dynamics.hasFDerivAt_paramStateRollout_succ`, `Dynamics.fderiv_paramStageDecision_eq`, `Dynamics.fderiv_paramStateRollout_succ`, `Dynamics.differentiableAt_paramStateRollout`, `Dynamics.differentiableAt_paramStageDecision`: stage-0 and recursive Fréchet chain rules and inductive differentiability.

**Sources**: [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Betts 2010](https://doi.org/10.1137/1.9780898718577), *Practical Methods for Optimal Control and Estimation Using Nonlinear Programming*; [Hager 1979](https://doi.org/10.1137/0317026), *Lipschitz Continuity for Constrained Processes*; [Clarke & Vinter 1987](https://doi.org/10.1137/0325071), *The Relationship between the Maximum Principle and Dynamic Programming*


### Sampled-Data Linear-Quadratic Integral Discretization

`PaperLib.Optimization.Control.SampledDataLQ.Discretization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/SampledDataLQ/Discretization.lean) · 43 public theorems · 5 definitions · 999 lines

This module develops exact zero-order hold (ZOH) integral discretization of continuous-time linear-quadratic (LQ) output-tracking optimal control problems over finite-dimensional real state, input, and output spaces:

1. **Intra-sample output propagation and exact sampled-data LQ weights**: `PaperLib.Dynamics.zohOutputPropMat` $\Psi(\tau) = [C_c \Phi(\tau) \;\; C_c B_d(\tau) + D_c]$, the exact sampled-data discrete quadratic weight matrix `PaperLib.Dynamics.sampledLQWeight` $Q_d(h) = \int_0^h \Psi(\tau)^\top Q_c \Psi(\tau)\,d\tau$, the reference cross-term matrix `PaperLib.Dynamics.sampledLQRefMat` $M_d(h) = -\int_0^h \Psi(\tau)^\top Q_c\,d\tau$, and the extended quadratic stage cost `PaperLib.Dynamics.sampledLQStageCost`.
2. **Matrix differential equations, symmetry, block structure, and positive semidefiniteness**: continuity of $\tau \mapsto \Psi(\tau)$, step-size matrix ODEs `PaperLib.Dynamics.hasDerivAt_sampledLQWeight` and `PaperLib.Dynamics.hasDerivAt_sampledLQRefMat`, symmetry `PaperLib.Dynamics.isSymm_sampledLQWeight`, off-diagonal block transpose identity `PaperLib.Dynamics.toBlocks₂₁_sampledLQWeight`, and positive semidefiniteness `PaperLib.Dynamics.posSemidef_sampledLQWeight` and `PaperLib.Dynamics.posSemidef_sampledLQWeight_transpose_mul_self`.
3. **Single-step and multi-step exact sampled-data LQ cost equivalence**: single-interval exactness `PaperLib.Dynamics.integral_half_quad_output_sub_eq_sampledLQStageCost` and uniform-grid multi-step exactness `PaperLib.Dynamics.integral_sampled_lq_eq_sum_sampledLQStageCost` on $[a, b]$ as well as `PaperLib.Dynamics.integral_sampled_lq_horizon_eq_sum_sampledLQStageCost` on $[t_0, t_0 + N T_s]$ for all $N \in \mathbb{N}$ and $T_s \ge 0$.
4. **Small-step $h \to 0$ asymptotics and scalar integrator evaluation**: divided-difference limits `PaperLib.Dynamics.tendsto_inv_smul_sampledLQWeight` and `PaperLib.Dynamics.tendsto_inv_smul_sampledLQRefMat` recovering the naive Euler / Riemann integrand at $\tau = 0$, contrasted with `PaperLib.Dynamics.sampledLQWeight_fin_one_integrator` showing that the scalar integrator develops strictly nonzero state-input cross-coupling $(h^2 / 2) I_1$ for every $h > 0$ despite zero continuous-time feedthrough $D_c = 0$.

**Main definitions**

- `PaperLib.Dynamics.zohOutputPropMat`: intra-sample ZOH state-input-to-output propagation matrix.
- `PaperLib.Dynamics.sampledLQWeight`: exact sampled-data discrete quadratic weight matrix.
- `PaperLib.Dynamics.sampledLQRefMat`: exact sampled-data discrete reference cross-term matrix.
- `PaperLib.Dynamics.sampledLQStageCost`: discrete extended linear-quadratic stage cost.

**Main results**

- `PaperLib.Dynamics.zohOutputPropMat_def`, `PaperLib.Dynamics.zohOutputPropMat_zero`, `PaperLib.Dynamics.zohOutputPropMat_mulVec_sumElim`, `PaperLib.Dynamics.continuous_zohOutputPropMat`, `PaperLib.Dynamics.hasDerivAt_zohOutputPropMat`.
- `PaperLib.Dynamics.sampledLQWeight_def`, `PaperLib.Dynamics.sampledLQWeight_zero`, `PaperLib.Dynamics.sampledLQWeight_zero_weight`, `PaperLib.Dynamics.sampledLQWeight_apply`.
- `PaperLib.Dynamics.sampledLQRefMat_def`, `PaperLib.Dynamics.sampledLQRefMat_zero`, `PaperLib.Dynamics.sampledLQRefMat_zero_weight`, `PaperLib.Dynamics.sampledLQRefMat_apply`.
- `PaperLib.Dynamics.sampledLQStageCost_def`, `PaperLib.Dynamics.sampledLQStageCost_zero_state_zero_input`, `PaperLib.Dynamics.sampledLQStageCost_zero_params`, `PaperLib.Dynamics.sampledLQStageCost_eq_toBlocks_of_isSymm`.
- `PaperLib.Dynamics.hasDerivAt_sampledLQWeight`, `PaperLib.Dynamics.hasDerivAt_sampledLQRefMat`, `PaperLib.Dynamics.isSymm_sampledLQWeight`, `PaperLib.Dynamics.toBlocks₁₁_sampledLQWeight`, `PaperLib.Dynamics.toBlocks₁₂_sampledLQWeight`, `PaperLib.Dynamics.toBlocks₂₁_sampledLQWeight`, `PaperLib.Dynamics.toBlocks₂₂_sampledLQWeight`, `PaperLib.Dynamics.dotProduct_sampledLQWeight_mulVec`, `PaperLib.Dynamics.dotProduct_sampledLQRefMat_mulVec`, `PaperLib.Dynamics.posSemidef_sampledLQWeight`, `PaperLib.Dynamics.posSemidef_sampledLQWeight_transpose_mul_self`.
- `PaperLib.Dynamics.integral_half_quad_output_sub_eq_sampledLQStageCost`, `PaperLib.Dynamics.integral_sampled_lq_eq_sum_sampledLQStageCost_timeGridNode`, `PaperLib.Dynamics.integral_sampled_lq_eq_sum_sampledLQStageCost`, `PaperLib.Dynamics.integral_sampled_lq_horizon_eq_sum_sampledLQStageCost`, `PaperLib.Dynamics.integral_sampled_lq_linearVariationOfConstants_eq_sum`.
- `PaperLib.Dynamics.tendsto_inv_smul_sampledLQWeight`, `PaperLib.Dynamics.tendsto_inv_smul_sampledLQRefMat`, `PaperLib.Dynamics.sampledLQWeight_fin_one_integrator`.

**Literature-linked results**

- *theorem, close match* — Exact equivalence between the continuous-time integral LQ tracking cost under zero-order hold and the discrete sum of sampled stage costs, plus small-step limits. (5 declarations; Van Loan 1978)

**Sources**: [Van Loan 1978](https://doi.org/10.1109/tac.1978.1101743), *Computing integrals involving the matrix exponential*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*


### Van Loan Block-Triangular Matrix Exponentials and Sampled Process Noise Gramians

`PaperLib.Optimization.Control.SampledDataLQ.VanLoan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/SampledDataLQ/VanLoan.lean) · 43 public theorems · 7 definitions · 744 lines

This module formalizes Van Loan's block upper-triangular matrix-exponential integral representation (C. F. Van Loan, *IEEE Transactions on Automatic Control* 23(3), 395–404, 1978) and the sampled-data process-noise covariance Gramian for continuous-time linear time-invariant stochastic systems over $\mathbb{R}$:

1. **Van Loan generator, powers, and coupled block differential equations**: `PaperLib.Matrix.vanLoanGenerator` $G_{\mathrm{VL}}(A, S) = \begin{bmatrix} -A & S \\ 0 & A^\top \end{bmatrix} \in M_{n \oplus n}(\mathbb{R})$, explicit block upper-triangular matrix powers `PaperLib.Matrix.vanLoanGenerator_pow`, `PaperLib.Matrix.vanLoanExp` $\Phi_{\mathrm{VL}}(A, S, h) = \exp(h\,G_{\mathrm{VL}}(A, S))$, and the four coupled block ordinary differential equations `PaperLib.Matrix.hasDerivAt_vanLoanExp_toBlocks₁₁`, `PaperLib.Matrix.hasDerivAt_vanLoanExp_toBlocks₁₂`, `PaperLib.Matrix.hasDerivAt_vanLoanExp_toBlocks₂₁`, and `PaperLib.Matrix.hasDerivAt_vanLoanExp_toBlocks₂₂`.
2. **Van Loan's block-exponential integral theorem**: vanishing lower-left block `PaperLib.Matrix.vanLoanExp_toBlocks₂₁`, diagonal exponential blocks `PaperLib.Matrix.vanLoanExp_toBlocks₁₁` and `PaperLib.Matrix.vanLoanExp_toBlocks₂₂` (with `PaperLib.Matrix.transpose_vanLoanExp_toBlocks₂₂`), and the exact Bochner interval-integral identity `PaperLib.Matrix.transpose_vanLoanExp_toBlocks₂₂_mul_toBlocks₁₂` equating $\Phi_{22}(h)^\top \Phi_{12}(h)$ with $\int_0^h \exp(t A)\,S\,\exp(t A)^\top\,dt$.
3. **Sampled-data process-noise covariance Gramian**: `PaperLib.Dynamics.sampledProcessCov` $R_{ww}(A, B, h) = \int_0^h \exp(t A)\,B B^\top\,\exp(t A)^\top\,dt$, the Van Loan block formula `PaperLib.Dynamics.sampledProcessCov_eq_vanLoanExp`, step-size derivative `PaperLib.Dynamics.hasDerivAt_sampledProcessCov`, strict trace monotonicity `PaperLib.Dynamics.strictMono_trace_sampledProcessCov` and step-size injectivity for $B \neq 0$, unconditional symmetry `PaperLib.Dynamics.isSymm_sampledProcessCov`, positive semidefiniteness `PaperLib.Dynamics.posSemidef_sampledProcessCov` for $h \ge 0$, and the Kalman controllability characterization `PaperLib.Dynamics.posDef_sampledProcessCov_of_isControllable` and `PaperLib.Dynamics.isControllable_iff_posDef_sampledProcessCov` for $h > 0$.

**Main declarations**

- `PaperLib.Matrix.vanLoanGenerator`, `PaperLib.Matrix.vanLoanGenerator_def`, `PaperLib.Matrix.vanLoanGenerator_pow`, `PaperLib.Matrix.vanLoanExp`, `PaperLib.Matrix.vanLoanExp_def`, `PaperLib.Matrix.vanLoanExp_zero`, `PaperLib.Matrix.hasDerivAt_vanLoanExp`.
- `PaperLib.Matrix.vanLoanExp_toBlocks₂₁`, `PaperLib.Matrix.vanLoanExp_toBlocks₁₁`, `PaperLib.Matrix.vanLoanExp_toBlocks₂₂`, `PaperLib.Matrix.transpose_vanLoanExp_toBlocks₂₂`, `PaperLib.Matrix.transpose_vanLoanExp_toBlocks₂₂_mul_toBlocks₁₂`, `PaperLib.Matrix.vanLoanExp_toBlocks₁₂`.
- `PaperLib.Dynamics.sampledProcessCov`, `PaperLib.Dynamics.sampledProcessCov_def`, `PaperLib.Dynamics.sampledProcessCov_zero`, `PaperLib.Dynamics.sampledProcessCov_zero_right`, `PaperLib.Dynamics.sampledProcessCov_eq_vanLoanExp`, `PaperLib.Dynamics.sampledProcessCov_eq_weightedControllabilityGramian`.
- `PaperLib.Dynamics.hasDerivAt_sampledProcessCov`, `PaperLib.Dynamics.strictMono_trace_sampledProcessCov`, `PaperLib.Dynamics.sampledProcessCov_ne_of_ne`, `PaperLib.Dynamics.vanLoanExp_one_ne_sampledProcessCov_of_ne_one`, `PaperLib.Dynamics.isSymm_sampledProcessCov`, `PaperLib.Dynamics.dotProduct_sampledProcessCov_mulVec`, `PaperLib.Dynamics.posSemidef_sampledProcessCov`, `PaperLib.Dynamics.posDef_sampledProcessCov_of_isControllable`, `PaperLib.Dynamics.isControllable_of_posDef_sampledProcessCov`, `PaperLib.Dynamics.isControllable_iff_posDef_sampledProcessCov`, `PaperLib.Dynamics.isUnit_sampledProcessCov_of_isControllable`.

**Literature-linked results**

- *theorem, close match* — Van Loan block-exponential power structure and equivalence between strict positive definiteness of the sampled process-noise covariance Gramian and Kalman controllability. (4 declarations; Van Loan 1978)

**Sources**: [Van Loan 1978](https://doi.org/10.1109/tac.1978.1101743), *Computing integrals involving the matrix exponential*


### 2×2 Block Schur Complements, Linearizing LMI Bounds, and Quadratic Lyapunov Decay

`PaperLib.Optimization.Control.SchurLMI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/SchurLMI.lean) · 15 public theorems · 0 definitions · 439 lines

Under standard Lean axioms, this module develops reusable real-matrix inequalities for polytopic linear parameter-varying (LPV) stability and gain-scheduled linear matrix inequality (LMI) synthesis:

1. **2×2 block quadratic forms and Schur-complement bounds**: quadratic-form expansion `Matrix.dotProduct_mulVec_fromBlocks` and Schur-complement quadratic bounds `Matrix.dotProduct_mulVec_inv_mul_le_of_posDef_fromBlocks₂₂`, `Matrix.dotProduct_mulVec_inv_mul_lt_of_posDef_fromBlocks₂₂`, `Matrix.dotProduct_mulVec_inv_mul_le_of_posDef_fromBlocks₁₁`, and `Matrix.dotProduct_mulVec_inv_mul_lt_of_posDef_fromBlocks₁₁` (reusing `Matrix.fromBlocks_posDef_iff_of_posDef₂₂` and `Matrix.fromBlocks_posDef_iff_of_posDef₁₁` from `PaperLib.Optimization.Conic.Dualization`).
2. **LMI linearizing congruence inequalities**: the de Oliveira–Bernussou–Geromel congruence positive-semidefiniteness bound `Matrix.posSemidef_transpose_mul_inv_mul_sub`, quadratic lower bound `Matrix.dotProduct_mulVec_add_transpose_sub_le`, symmetric-sum positivity `Matrix.posDef_add_transpose_of_posDef_sub`, and invertibility certificates `Matrix.mulVec_injective_of_posDef_add_transpose_sub` and `Matrix.isUnit_of_posDef_add_transpose_sub`.
3. **Convexity of positive definiteness and quadratic forms**: convex combinations `Matrix.posDef_sum_smul` and `Matrix.posDef_affine_Icc` (reusing `Matrix.posSemidef_sum_smul` from `PaperLib.Combinatorics.SpectralGraph.TikhonovFilter`), together with Jensen's quadratic inequality `Matrix.dotProduct_mulVec_sum_smul_le`.
4. **Quadratic Lyapunov contraction and exponential decay**: uniform contraction rate extraction `Matrix.exists_contraction_rate_of_forall_stein_posDef` from a finite family of strict Stein inequalities and Euclidean norm-squared exponential decay `Matrix.exists_norm_sq_exp_decay_of_quadratic_lyapunov`.

**Main results**

- `Matrix.dotProduct_mulVec_fromBlocks`, `Matrix.dotProduct_mulVec_inv_mul_le_of_posDef_fromBlocks₂₂`, `Matrix.dotProduct_mulVec_inv_mul_lt_of_posDef_fromBlocks₂₂`, `Matrix.dotProduct_mulVec_inv_mul_le_of_posDef_fromBlocks₁₁`, `Matrix.dotProduct_mulVec_inv_mul_lt_of_posDef_fromBlocks₁₁`.
- `Matrix.posSemidef_transpose_mul_inv_mul_sub`, `Matrix.dotProduct_mulVec_add_transpose_sub_le`, `Matrix.posDef_add_transpose_of_posDef_sub`, `Matrix.mulVec_injective_of_posDef_add_transpose_sub`, `Matrix.isUnit_of_posDef_add_transpose_sub`.
- `Matrix.posDef_sum_smul`, `Matrix.posDef_affine_Icc`, `Matrix.dotProduct_mulVec_sum_smul_le`.
- `Matrix.exists_contraction_rate_of_forall_stein_posDef`, `Matrix.exists_norm_sq_exp_decay_of_quadratic_lyapunov`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Laub 1979](https://doi.org/10.1109/tac.1979.1102178), *A Schur method for solving algebraic Riccati equations*; [Lessard, Recht & Packard 2016](https://doi.org/10.1137/15m1009597), *Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints*; [Fazlyab, Ribeiro, Morari & Preciado 2018](https://doi.org/10.1137/17m1136845), *Analysis of Optimization Algorithms via Integral Quadratic Constraints: Nonstrongly Convex Problems*


### Pointwise Second-Order Linearization and Local Quadratic Fixed-Point Convergence

`PaperLib.Optimization.Control.SecondOrderLinearization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/SecondOrderLinearization.lean) · 95 public theorems · 11 definitions · 1,449 lines

Pointwise second-order Taylor linearization (`Optimization.HasSecondOrderLinearization`), pointwise local Lipschitz continuity (`Optimization.LocallyLipschitzAtPt`), their algebraic, bilinear, and matrix/`EuclideanSpace` calculus on real normed spaces, and Banach fixed-point local quadratic convergence for iteration operators with vanishing first-order linearization.

**Main declarations**

- **Core predicates**: `Optimization.HasSecondOrderLinearization`, `Optimization.LocallyLipschitzAtPt`, `Optimization.hasSecondOrderLinearization_iff_isBigO`, `Optimization.locallyLipschitzAtPt_iff_isBigO`, `Optimization.HasSecondOrderLinearization.congr_of_eventuallyEq`, `Optimization.LocallyLipschitzAtPt.congr_of_eventuallyEq`.
- **Derivative identification and $C^1$/$C^2$ bridges**: `Optimization.HasSecondOrderLinearization.hasFDerivAt`, `Optimization.HasSecondOrderLinearization.fderiv_eq`, `Optimization.HasSecondOrderLinearization.unique`, `Optimization.HasSecondOrderLinearization.locallyLipschitzAtPt`, `Optimization.LocallyLipschitzAtPt.continuousAt`, `Optimization.hasSecondOrderLinearization_const`, `Optimization.locallyLipschitzAtPt_const`, `Optimization.ContinuousLinearMap.hasSecondOrderLinearization`, `Optimization.ContinuousLinearMap.locallyLipschitzAtPt`, `Optimization.ContDiffAt.locallyLipschitzAtPt`, `Optimization.ContDiffAt.hasSecondOrderLinearization`.
- **Algebraic, tuple, composition, and bilinear rules**: `Optimization.HasSecondOrderLinearization.add`, `Optimization.HasSecondOrderLinearization.sub`, `Optimization.HasSecondOrderLinearization.neg`, `Optimization.HasSecondOrderLinearization.smul`, `Optimization.HasSecondOrderLinearization.sum`, `Optimization.HasSecondOrderLinearization.prodMk`, `Optimization.HasSecondOrderLinearization.pi`, `Optimization.hasSecondOrderLinearization_pi_iff`, `Optimization.HasSecondOrderLinearization.comp`, `Optimization.ContinuousLinearMap.comp_hasSecondOrderLinearization`, `Optimization.LocallyLipschitzAtPt.add`, `Optimization.LocallyLipschitzAtPt.sub`, `Optimization.LocallyLipschitzAtPt.neg`, `Optimization.LocallyLipschitzAtPt.smul`, `Optimization.LocallyLipschitzAtPt.sum`, `Optimization.LocallyLipschitzAtPt.prodMk`, `Optimization.LocallyLipschitzAtPt.pi`, `Optimization.locallyLipschitzAtPt_pi_iff`, `Optimization.LocallyLipschitzAtPt.comp`, `Optimization.ContinuousLinearMap.hasSecondOrderLinearization_bilin_of_zero_right`, `Optimization.ContinuousLinearMap.hasSecondOrderLinearization_bilin`, `Optimization.ContinuousLinearMap.locallyLipschitzAtPt_bilin`.
- **Matrix and `EuclideanSpace` calculus, inversion, and positive definiteness**: `Optimization.matrixEntryCLM`, `Optimization.matrixOfCLM`, `Optimization.matrixTransposeCLM`, `Optimization.matrixMulRightCLM`, `Optimization.matrixMulLeftCLM`, `Optimization.matrixMulVecRightCLM`, `Optimization.matrixMulVecLeftCLM`, `Optimization.euclideanMatrixMulVecRightCLM`, `Optimization.euclideanMatrixMulVecLeftCLM`, `Optimization.locallyLipschitzAtPt_matrix_iff`, `Optimization.hasSecondOrderLinearization_matrix_iff`, `Optimization.HasSecondOrderLinearization.matrix`, `Optimization.LocallyLipschitzAtPt.matrix_transpose`, `Optimization.HasSecondOrderLinearization.matrix_transpose`, `Optimization.LocallyLipschitzAtPt.matrix_mul`, `Optimization.HasSecondOrderLinearization.matrix_mul`, `Optimization.HasSecondOrderLinearization.matrix_mul_of_zero_right`, `Optimization.LocallyLipschitzAtPt.matrix_mulVec`, `Optimization.HasSecondOrderLinearization.matrix_mulVec`, `Optimization.HasSecondOrderLinearization.matrix_mulVec_of_zero_right`, `Optimization.LocallyLipschitzAtPt.euclidean_matrix_mulVec`, `Optimization.HasSecondOrderLinearization.euclidean_matrix_mulVec`, `Optimization.HasSecondOrderLinearization.euclidean_matrix_mulVec_of_zero_right`, `Optimization.LocallyLipschitzAtPt.matrix_inv`, `Optimization.ContinuousAt.eventually_posDef`, `Optimization.LocallyLipschitzAtPt.eventually_posDef`.
- **Quadratic fixed-point convergence and witnesses**: `Optimization.HasSecondOrderLinearization.exists_quadratic_convergence_of_mem_nhds`, `Optimization.HasSecondOrderLinearization.exists_quadratic_convergence`, `Optimization.HasSecondOrderLinearization.exists_norm_sub_le_sq_on_compact`, `Optimization.hasSecondOrderLinearization_newton_quad_step`, `Optimization.exists_quadratic_convergence_newton_quad_step`, `Optimization.not_exists_quadratic_convergence_half_smul`, `Optimization.not_tendsto_neg_cube_iterate_one`.

**Sources**: [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hubbard & West 1991](https://doi.org/10.1007/978-1-4612-0937-9), *Differential Equations: A Dynamical Systems Approach*; [Hager 1979](https://doi.org/10.1137/0317026), *Lipschitz Continuity for Constrained Processes*; [Nesterov 2004](https://doi.org/10.1007/s10107-004-0552-5), *Smooth minimization of non-smooth functions*


### Strict Positive Realness and Sector Kalman–Yakubovich–Popov Bridge

`PaperLib.Optimization.Control.SectorPositiveReal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/SectorPositiveReal.lean) · 38 public theorems · 7 definitions · 772 lines

This module develops the algebraic and frequency-domain theory of sector-transformed single-input single-output (SISO) linear time-invariant systems $(A, B, C)$ and **strict positive realness** (`Matrix.IsStrictlyPositiveReal`), bridging directly to the finite-dimensional Kalman–Yakubovich–Popov (KYP) Linear Matrix Inequality theorem (`Matrix.exists_posDef_kyp_of_hurwitz_freq_lt`):

1. **Sector closed-loop matrix and feedback invariants**: the rank-one shifted matrix `Matrix.sectorClosedLoopMatrix A B C lam_m = A - lam_m • Matrix.vecMulVec B C`, its characteristic polynomial `χ_{A - lam_m B Cᵀ} = χ_A + lam_m N_{A, B, C}`, unconditional invariance of the SISO numerator polynomial `Matrix.sisoNumerPoly` under rank-one output feedback over any commutative ring (`Matrix.sisoNumerPoly_add_smul_vecMulVec`, `Matrix.sisoNumerPoly_sectorClosedLoopMatrix`), controllability/observability invariance (`Matrix.isControllable_sectorClosedLoopMatrix_iff`, `Matrix.isObservable_sectorClosedLoopMatrix_iff`), and coprimality of the sector numerator and denominator polynomials `D + lam_M N` and `D + lam_m N` for minimal triples with `lam_m ≠ lam_M`.
2. **Sherman–Morrison transfer identities and sector transform**: the closed-loop transfer identity `G̃(s) = G(s) / (1 + lam_m G(s))` away from eigenvalues of `A` and `A - lam_m B Cᵀ`, the totalization-free sector-transformed rational transfer function `Matrix.sisoSectorTransform` (`1 + (lam_M - lam_m) G̃(s)`), its imaginary-axis frequency response `Matrix.sisoSectorTransformResp`, Hermitian conjugate symmetry, and exact agreement with `(1 + lam_M G(jω)) (1 + lam_m G(jω))⁻¹` whenever `det (jω I - A) ≠ 0`.
3. **Strict positive realness and sector KYP LMI bridge**: `Matrix.IsStrictlyPositiveReal`, exact equivalence with the shifted frequency-domain inequality `Re G̃_{-B}(jω) < (lam_M - lam_m)⁻¹` for `lam_m < lam_M` (`Matrix.isStrictlyPositiveReal_iff_hurwitz_and_freq_lt`), strict and Lyapunov-perturbed KYP LMI existence (`Matrix.exists_posDef_kyp_strict_of_isStrictlyPositiveReal`, `Matrix.exists_posDef_kyp_of_isStrictlyPositiveReal`), sector quadratic dissipation (`Matrix.dotProduct_sector_kyp_le_neg_mul`, `Matrix.dotProduct_sector_lyapunov_le_neg_mul`), and concrete `Fin 2` positive and negative sharpness witnesses (`Matrix.isStrictlyPositiveReal_finTwo_witnesses`).

**Main declarations**

- `Matrix.sectorClosedLoopMatrix`, `Matrix.sectorClosedLoopMatrix_mulVec`, `Matrix.charpoly_sectorClosedLoopMatrix`, `Matrix.sisoDenomPoly_sectorClosedLoopMatrix`, `Matrix.sisoNumerPoly_add_smul_vecMulVec`, `Matrix.sisoNumerPoly_sectorClosedLoopMatrix`.
- `Matrix.isControllable_sectorClosedLoopMatrix_iff`, `Matrix.isObservable_sectorClosedLoopMatrix_iff`, `Matrix.isCoprime_sector_polys_of_minimal`, `Matrix.isCoprime_sector_polys_real`.
- `Matrix.sisoTransferFun_sectorClosedLoopMatrix`, `Matrix.sisoSectorTransform`, `Matrix.sisoSectorTransform_eq_div`, `Matrix.sisoSectorTransform_eq_mul_inv`, `Matrix.sisoSectorTransformResp`, `Matrix.sisoSectorTransformResp_neg_eq_star`, `Matrix.sisoSectorTransformResp_eq_mul_inv_of_isHurwitzStable`.
- `Matrix.IsStrictlyPositiveReal`, `Matrix.isStrictlyPositiveReal_iff_ratio_of_denom_ne_zero`, `Matrix.isStrictlyPositiveReal_iff_hurwitz_and_freq_lt`, `Matrix.exists_posDef_kyp_strict_of_isStrictlyPositiveReal`, `Matrix.exists_posDef_kyp_of_isStrictlyPositiveReal`, `Matrix.dotProduct_sector_kyp_le_neg_mul`, `Matrix.dotProduct_sector_lyapunov_le_neg_mul`.
- `Matrix.isStrictlyPositiveReal_finTwo_witnesses`.

**Sources**: [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Kalman 1963](https://doi.org/10.1073/pnas.49.2.201), *Lyapunov Functions for the Problem of Lur'e in Automatic Control*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*; [Anderson 1967](https://doi.org/10.1137/0305011), *A System Theory Criterion for Positive Real Matrices*; [Lessard, Recht & Packard 2016](https://doi.org/10.1137/15m1009597), *Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints*


