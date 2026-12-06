# Control — Dissipativity – LinearSystems

Area `PaperLib.Optimization.Control` of DeepMind's PaperLib: 429 modules, 15,741 public theorems, 3,016 definitions. This file is part 3 of 6 (78 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Dissipativity/Basic` | 106 | General Dissipativity, Supply Rates, Available Storage, and System Indices |
| `Dissipativity/Discrete` | 93 | Discrete-Time Dissipativity, Available Storage, and System Indices |
| `Disturbance/Basic` | 28 | Strongly Stable Linear Dynamical Systems and Disturbance-Action Control |
| `Disturbance/Envelope` | 25 | Disturbance-Action Comparator Envelope and Exponential Truncation Bounds |
| `DisturbanceDecoupling` | 78 | Controlled and Conditioned Invariance and Output-Feedback Disturbance Decoupling |
| `DuBoisReymond` | 6 | Du Bois--Reymond--Erdmann Necessary Condition for Discontinuous Bolza Problems |
| `DynamicCoverage` | 23 | Dynamic Coverage Descent, Convex Damping, and Relaxed Lloyd Updates |
| `EigenstructureAssignment` | 37 | Parametric and Conjugate-Pair Eigenstructure Assignment |
| `EllipticLagrangian` | 33 | Elliptic PDE-Constrained Lagrangians, Error Identities, Critical Cones, and Box Admissibility |
| `EnergyOptimalTPBVP` | 62 | Energy-Optimal Second-Order Control and Affine-Linear TPBVP Inversion |
| `EnergyStorage/Basic` | 87 | Discrete-Time Energy Storage Dynamics and Optimization |
| `EnergyStorage/Reachability` | 57 | Reachable State Envelopes and Dynamic Programming for Energy Storage |
| `EnsembleReachability/Basic` | 62 | Ensemble Reachability Foundations, Smooth Bump Mollification, and Necessity |
| `EnsembleReachability/DirrSchonlein` | 25 | Dirr–Schönlein Spectral Mergelyan Sufficiency for Uniform Ensemble Reachability |
| `EnsembleReachability/UniformEquivalence` | 42 | Uniform Ensemble Reachability Equivalences, Similarity Invariance, and Spectral Obstructions |
| `EventTriggered` | 25 | Integral Gronwall Inequalities and Active-Segment Subdivision Bounds |
| `FeldbaumSwitching` | 12 | Feldbaum Real-Spectrum Switching and Uniqueness Theorem |
| `FilippovCesari` | 27 | Admissible Measurable Controls, Weak-`L²` Limit Passage, and Filippov–Cesari Existence |
| `FilippovCompactness` | 6 | Filippov Trajectory Compactness and Nonlinear Closure |
| `FilippovInclusion` | 57 | Filippov Differential Inclusions, Convexification, and Existence |
| `FilippovPontryagin` | 31 | Optimal Control Trajectories, Pontryagin Maximum Principle, and Filippov Feedback Bridges |
| `FiniteHorizonLQR` | 25 | Finite-Horizon Continuous-Time LQR Optimality and Uniqueness |
| `FixedTimeControl/BarrierTransform` | 41 | Unified Asymmetric Barrier Transformations and Fixed-Time Dynamic Surface Control |
| `FixedTimeControl/Comparison` | 18 | Practical Fixed-Time Stability and Differential Inequality Comparison |
| `FixedTimeControl/PowerInequalities` | 31 | Power Inequalities and Radial Basis Feature Bounds for Fixed-Time Control |
| `FrequencyOutputGain` | 6 | Frequency-Domain SISO Output-to-Output Gain and Plancherel $H_\infty$ Bridge |
| `FrequencyResponse` | 10 | Imaginary-Axis SISO Frequency Response and Uniform Frequency Margins |
| `FundamentalLemma` | 53 | Block Hankel Subspaces, Persistency of Excitation, and Willems' Fundamental Lemma |
| `Galerkin/Convergence` | 19 | Convergence and Error Estimates for Spectral Galerkin Optimal Control |
| `Galerkin/SpectralProjection` | 51 | Spectral Projections and Galerkin Semigroup Operators |
| `GaussianLQGOptimality` | 4 | Optimality of Linear Causal Policies for Time-Varying Gaussian LQG Control |
| `GaussianLQGSeparation` | 10 | Orthogonal Kalman Estimation and Separation Principle for Time-Varying Gaussian LQG |
| `GeodesicEnergyVariation` | 7 | Continuity and First-Order Variation of Minimum Geodesic Energy |
| `GlobalProjectedFlow` | 53 | Globally Projected Dynamical Systems and Fukushima–Gao Lyapunov Theory |
| `HJBVerification` | 57 | Continuous-Time Hamilton–Jacobi–Bellman Verification, Envelope Duality, and Penalizers |
| `HamiltonJacobiBellman/Bolza` | 65 | Finite-Horizon Bolza Optimal Control and Dynamic Programming |
| `HamiltonJacobiBellman/TreeDP` | 66 | Discrete Semi-Lagrangian Dynamic Programming and Pruned Tree Structure Algorithm |
| `HamiltonJacobiBellman/Viscosity/Basic` | 30 | Bellman Hamiltonian and Terminal-Value HJB Viscosity Existence |
| `HamiltonJacobiBellman/Viscosity/Comparison` | 13 | Kružkov–Crandall–Lions HJB Comparison, Verification, and 2D Benchmark |
| `Hankel` | 40 | Signal Shifts, Trajectory Stacking, Block Hankel Matrices, and Persistency of Excitation |
| `HybridControl/Bellman` | 39 | Hybrid Optimal Control Value Function, Dynamic Programming, and Bellman QVI |
| `HybridControl/Comparison` | 2 | Barles Comparison Principle and Uniqueness for the Hybrid Bellman QVI |
| `HybridControl/Cost` | 30 | Hybrid Optimal Control Exit Times and Discounted Cost Functionals |
| `HybridControl/Trajectory` | 67 | Hybrid Optimal Control Trajectories and Switching Schedules |
| `HyperbolicSmoothing` | 75 | Hyperbolic Tangent Smoothing, Composite Smooth Control, Lawden Primer-Vector Minimization, |
| `InfiniteHorizonBellman` | 70 | Infinite-Horizon Discrete Bellman Equations, CLFs, and First-Hitting Approximations |
| `InfiniteHorizonLQR` | 29 | Infinite-Horizon Continuous-Time LQR Optimality and Uniqueness |
| `InputStability` | 14 | Regional Discrete-Time ISS Power Bounds, Zero-Disturbance Convergence, and MPC Witnesses |
| `InputToStateCBF/LyapunovGainBarrier` | 104 | Discrete-Time Input-to-State Stability, Nonlinear Small-Gain, and Control Barrier Functions |
| `IntegralControl/DecentralizedPairing` | 33 | Decentralized Permutation-Diagonal Compensators, Quartic Stability, and Discrete Local Decay |
| `IntegralControl/GrosdidierMorariHolt` | 43 | Proper MIMO Rational Transfer Matrices, State-Space Bridge, and GMH Criterion |
| `IntegralControl/RelativeGainArray` | 29 | Bristol's Relative Gain Array: Algebraic Properties, Schur Gain Ratios, and `Fin 2` Formulas |
| `IntegralQuadratic/MeanValue` | 5 | Zemouche–Boutayeb Componentwise Differential Mean Value Theorem |
| `IntegralQuadratic/Polytope` | 11 | Polytopic Matrix Intervals and Affine LMI Vertex Reduction |
| `InvariantSet` | 103 | Positive and Control Invariant Sets, Precursor Iteration, and Causal Disturbance Feedback |
| `InvariantTube/MaxInvariant` | 25 | Maximal Positive Invariant Sets |
| `InvariantTube/MinimalRPI` | 24 | Minimal Robust Positive Invariant (RPI) Set |
| `InvariantTube/QuadraticRiccati` | 33 | Quadratic Forms on Euclidean Space and Positive-Definite Stabilizing DARE Theory |
| `InverseOptimality/Basic` | 39 | General Non-Affine CLF Completion of Squares and Cardano--Lyapunov Inverse Optimality |
| `InverseOptimality/Quadratic` | 39 | Quadratic CLF Inverse Optimality, Minimum-Modulus Switching, and Witnesses |
| `KKLObserver` | 52 | Continuous-Time Kazantzis–Kravaris/Luenberger (KKL) Observers and $H_2$ Norm |
| `KalmanRiccati` | 49 | Discrete-Time Kalman Filtering, Riccati Duality, and Schur-Complement LMIs |
| `KalmanYakubovichPopov` | 4 | The Kalman–Yakubovich–Popov LMI Theorem for SISO Systems |
| `KelleyVariation` | 20 | Kelley Second-Order Needle-Pulse Variation Limit |
| `LMIRegion/Basic` | 53 | LMI Regions, Extended LMI Regions, and Regional Matrix Stability |
| `LMIRegion/Characterization` | 40 | Chilali--Gahinet LMI Stability Criterion and Dissipative-Hamiltonian Characterization |
| `LQG/BellmanGap` | 19 | Discrete-Time LQG Bellman Gap and Stationary Kalman Covariance Decomposition |
| `LQG/ExpectedRegret` | 19 | Expected Cost and Regret Decomposition for Discrete-Time LQG Control |
| `LQG/GaussianFilterMoments` | 9 | Noise-Only Stationary Kalman Filter Moments and Independence |
| `LQG/GaussianShockModel` | 37 | Gaussian LQG Shock Model and Noise-Only Linearity Helpers |
| `LQG/GaussianStationaryMoments` | 10 | Stationary LQG Second Moments Derived from Gaussian Shock Models |
| `LQG/PurifiedRollout` | 93 | Purified Noise-Only Rollout, Causal Output-Feedback Filtering, and LQG Trajectory Cost |
| `LegendreClebsch` | 5 | Kelley's Generalized Legendre–Clebsch Condition |
| `LieObservability` | 39 | Observability of One-Parameter Automorphism Flows on Topological and Lie Groups |
| `LinearQuadraticRiccati` | 75 | Continuous-Time Linear-Quadratic Regulator (LQR) and Differential Riccati Theory |
| `LinearQuadraticTracking/Basic` | 53 | Time-Varying Finite-Horizon Linear-Quadratic Tracking and Completion of Squares |
| `LinearQuadraticTracking/DynamicProgramming` | 38 | Finite-Horizon LQT Dynamic Programming and Exact One-Iteration DDP Equivalence |
| `LinearSystems/KalmanPBHLyapunov` | 47 | Kalman Controllability and Observability, PBH Rank Tests, and Lyapunov Stability Theorems |

### General Dissipativity, Supply Rates, Available Storage, and System Indices

`PaperLib.Optimization.Control.Dissipativity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Dissipativity/Basic.lean) · 106 public theorems · 21 definitions · 1,477 lines

Flags: 1 formalization caveat

Coordinate-free foundations for continuous-time dissipativity theory of input–state–output systems `ẋ = f(x, u)`, `y = h(x, u)` on real normed and inner product spaces:

1. **Quadratic supply rates**: `PaperLib.Dynamics.l2GainSupplyRate`, `PaperLib.Dynamics.passivitySupplyRate'`, `PaperLib.Dynamics.ifpSupplyRate`, and `PaperLib.Dynamics.ofpSupplyRate`, with monotonicity and the `ofpSupplyRate`-to-`l2GainSupplyRate` completion-of-squares bound.
2. **Admissible control trajectories**: `PaperLib.Dynamics.IsControlTrajectoryOn` on `[t₀, t₁] ⊆ [0, ∞)` with `AEStronglyMeasurable` and `L²`-integrable controls/outputs, bridged from `PaperLib.Dynamics.IsForwardControlTrajectoryOn`, with restriction (`mono`), shifting (`shift`), concatenation (`concat`), and interval integrability of inner products and supply rates.
3. **Dissipativity and available storage**: `PaperLib.Dynamics.IsSupplyRate`, `PaperLib.Dynamics.HasStorageFunction`, `PaperLib.Dynamics.IsDissipative`, `PaperLib.Dynamics.availableStorageSet`, and `PaperLib.Dynamics.availableStorage'` (nonnegativity, storage minimality, and Willems's storage-function theorems).
4. **System indices and differential criteria**: `PaperLib.Dynamics.HasL2GainStorage`, `PaperLib.Dynamics.HasL2Gain`, `PaperLib.Dynamics.IsPassiveStorage`, `PaperLib.Dynamics.IsPassive`, `PaperLib.Dynamics.HasIFPStorage`, `PaperLib.Dynamics.HasIFP`, `PaperLib.Dynamics.IsInputStrictlyPassive`, `PaperLib.Dynamics.HasOFPStorage`, `PaperLib.Dynamics.HasOFP`, `PaperLib.Dynamics.IsOutputStrictlyPassive`, OFP-to-`L₂`-gain (`HasL2GainStorage.of_hasOFPStorage`, `HasL2Gain.of_hasOFP`), and differential criteria via FTC-2.
5. **Concrete `EuclideanSpace ℝ (Fin 1)` witnesses**: positive certificates and negative sharpness counterexamples for `f x u = -x + u`, `h x u = x`.

**Main declarations**

- `PaperLib.Dynamics.l2GainSupplyRate`, `PaperLib.Dynamics.passivitySupplyRate'`, `PaperLib.Dynamics.ifpSupplyRate`, `PaperLib.Dynamics.ofpSupplyRate`, `PaperLib.Dynamics.mul_ofpSupplyRate_le_l2GainSupplyRate`.
- `PaperLib.Dynamics.IsControlTrajectoryOn`, `PaperLib.Dynamics.IsForwardControlTrajectoryOn.isControlTrajectoryOn`, `PaperLib.Dynamics.IsControlTrajectoryOn.mono`, `PaperLib.Dynamics.IsControlTrajectoryOn.shift`, `PaperLib.Dynamics.IsControlTrajectoryOn.concat`, `PaperLib.Dynamics.IsControlTrajectoryOn.intervalIntegrable_inner`, `PaperLib.Dynamics.IsControlTrajectoryOn.intervalIntegrable_l2GainSupplyRate`, `PaperLib.Dynamics.IsControlTrajectoryOn.intervalIntegrable_passivitySupplyRate`, `PaperLib.Dynamics.IsControlTrajectoryOn.intervalIntegrable_ifpSupplyRate`, `PaperLib.Dynamics.IsControlTrajectoryOn.intervalIntegrable_ofpSupplyRate`.
- `PaperLib.Dynamics.IsSupplyRate`, `PaperLib.Dynamics.HasStorageFunction`, `PaperLib.Dynamics.IsDissipative`, `PaperLib.Dynamics.availableStorageSet`, `PaperLib.Dynamics.availableStorage'`, `PaperLib.Dynamics.zero_mem_availableStorageSet`, `PaperLib.Dynamics.availableStorage_nonneg`, `PaperLib.Dynamics.bddAbove_availableStorageSet_of_hasStorageFunction`, `PaperLib.Dynamics.availableStorage_le_storage`, `PaperLib.Dynamics.hasStorageFunction_availableStorage`, `PaperLib.Dynamics.hasStorageFunction_availableStorage_of_isDissipative`.
- `PaperLib.Dynamics.HasL2GainStorage`, `PaperLib.Dynamics.HasL2Gain`, `PaperLib.Dynamics.IsPassiveStorage`, `PaperLib.Dynamics.IsPassive`, `PaperLib.Dynamics.HasIFPStorage`, `PaperLib.Dynamics.HasIFP`, `PaperLib.Dynamics.IsInputStrictlyPassive`, `PaperLib.Dynamics.HasOFPStorage`, `PaperLib.Dynamics.HasOFP`, `PaperLib.Dynamics.IsOutputStrictlyPassive`, `PaperLib.Dynamics.HasL2GainStorage.of_hasOFPStorage`, `PaperLib.Dynamics.HasL2Gain.of_hasOFP`, `PaperLib.Dynamics.hasStorageFunction_of_hasDerivWithinAt_le`, `PaperLib.Dynamics.hasL2GainStorage_of_deriv`, `PaperLib.Dynamics.isPassiveStorage_of_deriv`, `PaperLib.Dynamics.hasIFPStorage_of_deriv`, `PaperLib.Dynamics.hasOFPStorage_of_deriv`.
- `PaperLib.Dynamics.not_hasL2Gain_firstOrderLag_half`, `PaperLib.Dynamics.not_hasIFP_firstOrderLag_one`, `PaperLib.Dynamics.not_hasOFP_firstOrderLag_two`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Basic (General Dissipativity, Supply Rates, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Basic (General Dissipativity, Supply Rates, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Basic (General Dissipativity, Supply Rates, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Basic (General Dissipativity, Supply Rates, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Basic (General Dissipativity, Supply Rates, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Basic (General Dissipativity, Supply Rates, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Basic (General Dissipativity, Supply Rates, Available Storage, and System Indices). (13 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Basic (General Dissipativity, Supply Rates, Available Storage, and System Indices). (3 declarations; Willems 1972; Willems 1972)

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Kokotović, Khalil & O'Reilly 1999](https://doi.org/10.1137/1.9781611971118), *Singular Perturbation Methods in Control: Analysis and Design*; [Willems 1972](https://doi.org/10.1007/bf00276493), *Dissipative dynamical systems part I: General theory*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*


### Discrete-Time Dissipativity, Available Storage, and System Indices

`PaperLib.Optimization.Control.Dissipativity.Discrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Dissipativity/Discrete.lean) · 93 public theorems · 17 definitions · 1,328 lines

Flags: 1 formalization caveat

Coordinate-free foundations for discrete-time dissipativity theory of nonlinear input–state–output systems `x (k + 1) = f (x k) (u k)`, `y k = h (x k) (u k)` built directly on `PaperLib.Dynamics.stateRollout`, `PaperLib.Dynamics.rolledOutOutput`, and the quadratic supply rates from `PaperLib.Optimization.Control.Dissipativity.Basic`:

1. **Admissible discrete-time trajectories and inputs**: `PaperLib.Dynamics.IsDiscreteAdmissibleTrajectory` on a finite horizon `N : ℕ` and `PaperLib.Dynamics.IsDiscreteAdmissibleInput` over all `t : ℕ`, with monotonicity, time-shift (`shift`), and concatenation (`concat`).
2. **Discrete storage functions, dissipativity, and available storage**: `PaperLib.Dynamics.HasDiscreteStorageFunction`, one-step characterizations (`hasDiscreteStorageFunction_of_step`, `hasDiscreteStorageFunction_iff_step`, `hasDiscreteStorageFunction_univ_iff_step`), `PaperLib.Dynamics.IsDiscreteDissipative`, `PaperLib.Dynamics.discreteAvailableStorageSet`, and `PaperLib.Dynamics.discreteAvailableStorage` (nonnegativity, storage minimality, and Willems's storage-function theorems).
3. **Discrete system indices**: `PaperLib.Dynamics.HasDiscreteL2GainStorage`, `PaperLib.Dynamics.HasDiscreteL2Gain`, `PaperLib.Dynamics.IsDiscretePassiveStorage`, `PaperLib.Dynamics.IsDiscretePassive`, `PaperLib.Dynamics.HasDiscreteIFPStorage`, `PaperLib.Dynamics.HasDiscreteIFP`, `PaperLib.Dynamics.IsDiscreteInputStrictlyPassive`, `PaperLib.Dynamics.HasDiscreteOFPStorage`, `PaperLib.Dynamics.HasDiscreteOFP`, `PaperLib.Dynamics.IsDiscreteOutputStrictlyPassive`, monotonicity, zero-index passivity equivalences, and OFP-to-`L₂`-gain (`HasDiscreteL2GainStorage.of_hasDiscreteOFPStorage`, `HasDiscreteL2Gain.of_hasDiscreteOFP`, `IsDiscreteOutputStrictlyPassive.exists_hasDiscreteL2Gain`).
4. **Concrete `EuclideanSpace ℝ (Fin 1)` witnesses**: positive certificates and negative sharpness bounds for first-order discrete lag and feedthrough systems `f x u = (1 / 2 : ℝ) • x + u`.

**Main declarations**

- `PaperLib.Dynamics.IsDiscreteAdmissibleTrajectory`, `PaperLib.Dynamics.IsDiscreteAdmissibleInput`, `PaperLib.Dynamics.IsDiscreteAdmissibleInput.shift`, `PaperLib.Dynamics.IsDiscreteAdmissibleInput.concat`.
- `PaperLib.Dynamics.HasDiscreteStorageFunction`, `PaperLib.Dynamics.hasDiscreteStorageFunction_of_step`, `PaperLib.Dynamics.hasDiscreteStorageFunction_iff_step`, `PaperLib.Dynamics.hasDiscreteStorageFunction_univ_iff_step`, `PaperLib.Dynamics.IsDiscreteDissipative`, `PaperLib.Dynamics.discreteAvailableStorageSet`, `PaperLib.Dynamics.discreteAvailableStorage`, `PaperLib.Dynamics.zero_mem_discreteAvailableStorageSet`, `PaperLib.Dynamics.discreteAvailableStorage_nonneg`, `PaperLib.Dynamics.bddAbove_discreteAvailableStorageSet_of_hasDiscreteStorageFunction`, `PaperLib.Dynamics.discreteAvailableStorage_le_storage`, `PaperLib.Dynamics.hasDiscreteStorageFunction_discreteAvailableStorage`, `PaperLib.Dynamics.hasDiscreteStorageFunction_discreteAvailableStorage_of_isDiscreteDissipative`.
- `PaperLib.Dynamics.HasDiscreteL2GainStorage`, `PaperLib.Dynamics.HasDiscreteL2Gain`, `PaperLib.Dynamics.hasDiscreteL2Gain_iff_isDiscreteDissipative`, `PaperLib.Dynamics.IsDiscretePassiveStorage`, `PaperLib.Dynamics.IsDiscretePassive`, `PaperLib.Dynamics.isDiscretePassive_iff_isDiscreteDissipative`, `PaperLib.Dynamics.HasDiscreteIFPStorage`, `PaperLib.Dynamics.HasDiscreteIFP`, `PaperLib.Dynamics.IsDiscreteInputStrictlyPassive`, `PaperLib.Dynamics.hasDiscreteIFP_zero_iff_isDiscretePassive`, `PaperLib.Dynamics.HasDiscreteOFPStorage`, `PaperLib.Dynamics.HasDiscreteOFP`, `PaperLib.Dynamics.IsDiscreteOutputStrictlyPassive`, `PaperLib.Dynamics.hasDiscreteOFP_zero_iff_isDiscretePassive`, `PaperLib.Dynamics.HasDiscreteL2GainStorage.of_hasDiscreteOFPStorage`, `PaperLib.Dynamics.HasDiscreteL2Gain.of_hasDiscreteOFP`, `PaperLib.Dynamics.IsDiscreteOutputStrictlyPassive.exists_hasDiscreteL2Gain`.
- `PaperLib.Dynamics.not_hasDiscreteL2Gain_discreteLag_one`, `PaperLib.Dynamics.not_isDiscretePassive_discreteLag`, `PaperLib.Dynamics.not_hasDiscreteIFP_discreteFeedthrough_one`, `PaperLib.Dynamics.not_hasDiscreteOFP_discreteFeedthrough_one`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Discrete (Discrete-Time Dissipativity, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Discrete (Discrete-Time Dissipativity, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Discrete (Discrete-Time Dissipativity, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Discrete (Discrete-Time Dissipativity, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Discrete (Discrete-Time Dissipativity, Available Storage, and System Indices). (15 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Discrete (Discrete-Time Dissipativity, Available Storage, and System Indices). (14 declarations; Willems 1972; Willems 1972)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in Control.Dissipativity.Discrete (Discrete-Time Dissipativity, Available Storage, and System Indices). (4 declarations; Willems 1972; Willems 1972)

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Kokotović, Khalil & O'Reilly 1999](https://doi.org/10.1137/1.9781611971118), *Singular Perturbation Methods in Control: Analysis and Design*; [Willems 1972](https://doi.org/10.1007/bf00276493), *Dissipative dynamical systems part I: General theory*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*


### Strongly Stable Linear Dynamical Systems and Disturbance-Action Control

`PaperLib.Optimization.Control.Disturbance.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Disturbance/Basic.lean) · 28 public theorems · 8 definitions · 723 lines

Foundational definitions and algebraic/operator-norm identities for discrete-time linear dynamical systems with additive disturbances and Disturbance-Action Control (DAC) policies:

1. **Linear plants and Euclidean matrix-vector action (`Optimization.LinearPlant`, `Optimization.matMulVecEuc`)**: state-space pairs `(A, B)` over `ℝ`, Euclidean action `matMulVecEuc` with `@[simp]` linearity, associativity, and `ℓ²` operator-norm bound `norm_matMulVecEuc_le`.
2. **Closed-loop trajectories and DAC policies (`Optimization.ldsNextState`, `Optimization.ldsTraj`, `Optimization.dacControl`)**: recursive state rollout `x (t + 1) = A x t + B u t + w t`, variation-of-constants expansion `ldsTraj_add_eq_pow_add_sum`, finite-memory Disturbance-Action Control `dacControl`, and invertible disturbance reparameterization `dacControl_comp_inv`.
3. **Strong stability and finite-horizon unrolling (`Optimization.IsStronglyStable`, `Optimization.transferPsi`)**: similarity contraction `A = Q * L * Q⁻¹` with `‖Q‖ ≤ κ`, `‖Q⁻¹‖ ≤ κ`, and `‖L‖ ≤ 1 - α`, power bound `IsStronglyStable.norm_pow_le`, geometric sum bound `sum_one_sub_pow_le`, disturbance-state transfer matrices `transferPsi`, and exact `(h + 1)`-step unrolling `ldsTraj_add_eq_unroll`.

**Main declarations**

- `Optimization.LinearPlant`, `Optimization.matMulVecEuc`, `Optimization.ldsNextState`, `Optimization.ldsTraj`, `Optimization.dacControl`, `Optimization.IsStronglyStable`, `Optimization.transferPsi`, `Optimization.dampedPlant`.
- `Optimization.matMulVecEuc_apply`, `Optimization.matMulVecEuc_add`, `Optimization.matMulVecEuc_smul`, `Optimization.matMulVecEuc_zero`, `Optimization.zero_matMulVecEuc`, `Optimization.one_matMulVecEuc`, `Optimization.matMulVecEuc_mul`, `Optimization.matMulVecEuc_sum_right`, `Optimization.norm_matMulVecEuc_le`.
- `Optimization.ldsNextState_def`, `Optimization.ldsTraj_def`, `Optimization.ldsTraj_zero`, `Optimization.ldsTraj_succ`, `Optimization.ldsTraj_add_eq_pow_add_sum`, `Optimization.ldsTraj_eq_pow_add_sum`, `Optimization.ldsTraj_zero_init_eq_sum`.
- `Optimization.dacControl_def`, `Optimization.dacControl_comp_inv`.
- `Optimization.isStronglyStable_def`, `Optimization.IsStronglyStable.pow_eq`, `Optimization.IsStronglyStable.norm_pow_le`, `Optimization.sum_one_sub_pow_le`, `Optimization.isStronglyStable_dampedPlant`.
- `Optimization.transferPsi_def`, `Optimization.sum_transferPsi_mulVec`, `Optimization.ldsTraj_add_eq_unroll`, `Optimization.ldsTraj_zero_dac_eq_unroll`, `Optimization.ldsTraj_zero_dac_eq_of_lt`.

**Literature-linked results**

- *theorem, close match* — Proves geometric power-norm decay under strong stability, affine unrolling of DAC trajectories in terms of transfer matrices Psi, and strong stability of damped plants. (5 declarations; Agarwal, Bullins, Hazan et al. 2019; Simchowitz, Singh & Hazan 2020)

**Sources**: [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Agarwal, Bullins, Hazan et al. 2019](https://arxiv.org/abs/1902.08721), *Online Control with Adversarial Disturbances*; [Simchowitz, Singh & Hazan 2020](https://arxiv.org/abs/2001.09254), *Improper Learning for Non-Stochastic Control*


### Disturbance-Action Comparator Envelope and Exponential Truncation Bounds

`PaperLib.Optimization.Control.Disturbance.Envelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Disturbance/Envelope.lean) · 25 public theorems · 8 definitions · 881 lines

Convex comparator balls, uniform closed-loop state and control norm bounds, ideal and finite-window surrogate trajectories/costs, and exponential horizon-truncation guarantees for strongly stable linear plants under Disturbance-Action Control (DAC), all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **DAC comparator envelope**: exponentially decaying matrix norm ball `{ M | ∀ i : Fin h, ‖M i‖ ≤ 2 * κ ^ 4 * (1 - α) ^ (i.1 + 1) }`, proved convex, closed, containing zero, and inducing a uniform Euclidean action bound.
2. **Uniform closed-loop trajectory bounds**: under `(κ, α)`-strong stability (`1 ≤ κ`, `0 < α ≤ 1`, `‖plant.B‖ ≤ κ`), zero initial state, bounded disturbances `‖w s‖ ≤ W`, exploration noise `‖n s‖ ≤ 1`, and comparator policies `M s ∈ dacComparatorSet h dx du κ α`, controls stay within `Umax := 2 * κ ^ 4 * W / α + δ` and states stay within `Xmax := κ ^ 2 * (κ * Umax + W) / α`.
3. **Ideal and finite-window surrogates**: exponential state-truncation bounds, `G * D`-Lipschitz cost-approximation bounds, and `O(G D^2 / T)` horizon selection via `Real.one_sub_le_exp_neg`.

**Main definitions**

- `Optimization.dacComparatorSet`: exponentially decaying matrix norm ball of DAC policies.
- `Optimization.idealState`, `Optimization.stationaryIdealState`: ideal surrogate states induced by an `(h + 1)`-step policy window and by a stationary DAC policy.
- `Optimization.dacTraj`: zero-initialized closed-loop state trajectory under a stationary DAC policy.
- `Optimization.idealCost`, `Optimization.stationaryIdealCost`: ideal surrogate stage costs.
- `Optimization.windowState`, `Optimization.windowCost`: finite-window truncated state and cost.

**Main results**

- **Comparator envelope**: `Optimization.mem_dacComparatorSet_iff`, `Optimization.convex_dacComparatorSet`, `Optimization.isClosed_dacComparatorSet`, `Optimization.zero_mem_dacComparatorSet`, `Optimization.norm_dacControl_le`.
- **Uniform closed-loop bounds**: `Optimization.norm_ldsTraj_le_of_control_bound`, `Optimization.norm_ldsTraj_le`.
- **Surrogate bounds & state truncation**: `Optimization.norm_windowState_le`, `Optimization.norm_idealState_le`, `Optimization.norm_ldsTraj_sub_windowState_le`, `Optimization.norm_dacTraj_sub_stationaryIdealState_le_of_le`, `Optimization.norm_dacTraj_sub_stationaryIdealState_le`.
- **Cost truncation & horizon selection**: `Optimization.abs_cost_sub_windowCost_le`, `Optimization.abs_cost_sub_windowCost_le_div`, `Optimization.abs_cost_sub_stationaryIdealCost_le`, `Optimization.abs_cost_sub_stationaryIdealCost_le_div`, `Optimization.abs_cost_sub_idealCost_le`, `Optimization.abs_cost_sub_idealCost_le_div`.

**Literature-linked results**

- *theorem, close match* — Proves uniform state-norm envelopes and exponential horizon-truncation bounds separating true DAC rollout states and costs from finite-window and stationary ideal surrogates. (6 declarations; Agarwal, Bullins, Hazan et al. 2019; Cohen, Hassidim, Koren et al. 2018; Simchowitz, Singh & Hazan 2020)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Agarwal, Bullins, Hazan et al. 2019](https://arxiv.org/abs/1902.08721), *Online Control with Adversarial Disturbances*; [Cohen, Hassidim, Koren et al. 2018](https://arxiv.org/abs/1806.07104), *Online Linear Quadratic Control*; [Simchowitz, Singh & Hazan 2020](https://arxiv.org/abs/2001.09254), *Improper Learning for Non-Stochastic Control*


### Controlled and Conditioned Invariance and Output-Feedback Disturbance Decoupling

`PaperLib.Optimization.Control.DisturbanceDecoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/DisturbanceDecoupling.lean) · 78 public theorems · 21 definitions · 1,106 lines

This module develops geometric control theory for finite-dimensional linear systems over a field $k$, culminating in the Wonham–Basile–Marro state-feedback and output-injection friend theorems, combined output-feedback invariance, the Hamano–Furuta static output-feedback disturbance decoupling theorem, matrix and continuous-time matrix-exponential bridges over $\mathbb{R}$, and concrete separation witnesses on `Fin 2 → ℝ` and `Fin 3 → ℝ`:

1. **Controlled and conditioned invariance of submodules (`LinearMap`)**:
- Controlled invariance `LinearMap.IsControlledInvariant` ($A(W) \subseteq W + \mathrm{im}(B)$), lattice closure (`.bot`, `.top`, `.sup`, `.iSup`), and the Wonham–Basile–Marro state-feedback friend equivalence `LinearMap.isControlledInvariant_iff_exists_friend`.
- Conditioned invariance `LinearMap.IsConditionedInvariant` ($A(W \cap \ker C) \subseteq W$), lattice closure (`.bot`, `.top`, `.inf`), and the Basile–Marro output-injection friend equivalence `LinearMap.isConditionedInvariant_iff_exists_friend`.
- Combined static output-feedback invariance `LinearMap.exists_outputFeedback_invariant_iff` and the Hamano–Furuta static output-feedback disturbance decoupling theorem `LinearMap.exists_outputFeedback_decoupling_iff` (together with state-feedback disturbance decoupling `LinearMap.exists_stateFeedback_decoupling_iff`).
2. **Matrix and continuous-time ODE bridges (`Matrix`)**:
- Matrix predicates `Matrix.IsControlledInvariant` and `Matrix.IsConditionedInvariant` via `Matrix.mulVecLin`, friend equivalences (`Matrix.isControlledInvariant_iff_exists_friend`, `Matrix.isConditionedInvariant_iff_exists_friend`), output-feedback invariance `Matrix.exists_outputFeedback_invariant_iff`, and matrix disturbance decoupling `Matrix.exists_outputFeedback_decoupling_iff`.
- Continuous-time matrix-exponential annihilation `Matrix.exp_mul_eq_zero_of_forall_pow_mul_eq_zero`: if $T M^r D = 0$ for all $r \in \mathbb{N}$, then $T \exp(t M) D = 0$ for all $t \in \mathbb{R}$.
- Concrete positive and negative witnesses on `Fin 2 → ℝ` and `Fin 3 → ℝ`, including a three-dimensional system admitting state-feedback decoupling while lacking any intermediate $(A, B)$- and $(C, A)$-invariant subspace for static output feedback.

**Main declarations**

- `LinearMap.IsControlledInvariant`, `LinearMap.isControlledInvariant_def`, `LinearMap.isControlledInvariant_iff`, `LinearMap.IsControlledInvariant.bot`, `LinearMap.IsControlledInvariant.top`, `LinearMap.IsControlledInvariant.sup`, `LinearMap.IsControlledInvariant.iSup`, `LinearMap.isControlledInvariant_iff_exists_friend`.
- `LinearMap.IsConditionedInvariant`, `LinearMap.isConditionedInvariant_def`, `LinearMap.isConditionedInvariant_iff`, `LinearMap.IsConditionedInvariant.bot`, `LinearMap.IsConditionedInvariant.top`, `LinearMap.IsConditionedInvariant.inf`, `LinearMap.isConditionedInvariant_iff_exists_friend`.
- `LinearMap.exists_outputFeedback_invariant_iff`, `LinearMap.exists_outputFeedback_decoupling_iff`, `LinearMap.exists_stateFeedback_decoupling_iff`.
- `Matrix.IsControlledInvariant`, `Matrix.isControlledInvariant_def`, `Matrix.isControlledInvariant_iff`, `Matrix.IsConditionedInvariant`, `Matrix.isConditionedInvariant_def`, `Matrix.isConditionedInvariant_iff`, `Matrix.isControlledInvariant_iff_exists_friend`, `Matrix.isConditionedInvariant_iff_exists_friend`, `Matrix.exists_outputFeedback_invariant_iff`, `Matrix.exists_outputFeedback_decoupling_iff`, `Matrix.exists_stateFeedback_decoupling_iff`, `Matrix.exp_mul_eq_zero_of_forall_pow_mul_eq_zero`.
- Concrete witnesses on `Fin 2 → ℝ` and `Fin 3 → ℝ`: `Matrix.exists_outputFeedback_decoupling_witness_fin_two`, `Matrix.exists_outputFeedback_decoupling_witness_fin_three`.

**Sources**: [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Wonham & Morse 1970](https://doi.org/10.1137/0308001), *Decoupling and Pole Assignment in Linear Multivariable Systems: A Geometric Approach*; [Basile & Marro 1969](https://doi.org/10.1007/bf00931370), *Controlled and conditioned invariant subspaces in linear system theory*


### Du Bois--Reymond--Erdmann Necessary Condition for Discontinuous Bolza Problems

`PaperLib.Optimization.Control.DuBoisReymond` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/DuBoisReymond.lean) · 6 public theorems · 0 definitions · 1,229 lines

Nonsmooth Du Bois--Reymond--Erdmann necessary optimality condition in radial convex subdifferential form for controlled-linear Bolza optimal control problems with Borel dynamics, cone control constraints, state constraints, and Lebesgue--Borel Lagrangians satisfying Cesari--Clarke time-Lipschitz Condition `(S)`.

**Main declarations**

- `OptimalControl.duBoisReymond_bolza`: Du Bois--Reymond--Erdmann necessary condition for extended-real Lagrangians satisfying domain-propagating Condition `(S)` and open radial effective domains, without requiring lower semicontinuity in `(s, u)` (Bettiol--Mariconda, *J. Math. Anal. Appl.* 489 (2020), Theorem 3.1).
- `OptimalControl.duBoisReymond_bolza_of_finite`: finite-valued Du Bois--Reymond--Erdmann necessary condition under literal Condition `(S)` without lower semicontinuity or openness hypotheses on `(s, u) ↦ Λ(s, y, u)` (Bettiol--Mariconda, *Appl. Math. Optim.* 83 (2021), Theorem 2).
- `OptimalControl.duBoisReymond_bolza_of_isBolzaMin`, `OptimalControl.duBoisReymond_bolza_of_finite_of_isBolzaMin`: specializations to global minimizers.
- `OptimalControl.not_duBoisReymond_without_conditionS`, `OptimalControl.not_duBoisReymond_without_domainPropagation`: sharpness counterexamples showing that both time-Lipschitz Condition `(S)` and domain propagation are necessary.

**Sources**: [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Cesari 1983](https://doi.org/10.1007/978-1-4613-8165-5), *Optimization—Theory and Applications*; [Milyutin & Osmolovskii 1998](https://doi.org/10.1090/mmono/180), *Calculus of Variations and Optimal Control*; [Loewen & Rockafellar 1996](https://doi.org/10.1137/s0363012994275932), *New Necessary Conditions for the Generalized Problem of Bolza*; [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*


### Dynamic Coverage Descent, Convex Damping, and Relaxed Lloyd Updates

`PaperLib.Optimization.Control.DynamicCoverage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/DynamicCoverage.lean) · 23 public theorems · 2 definitions · 747 lines

Quantitative coverage-cost descent guarantees under spatial density drift, model mismatch, convex density damping, and relaxed Euclidean Lloyd updates in the `Metric` namespace under standard Lean axioms:

- **Convex-damped density updates**: `Metric.convexDampedDensity α ρ_curr ρ_cand`, with exact difference scaling in pointwise and $L^\infty$ seminorms.
- **Dynamic coverage descent**: `Metric.coverageCost_lt_of_density_diff`, `Metric.coverageCost_true_lt_of_model_error`, `Metric.error_bound_strict_mono_of_coverage_descent`, and `Metric.exists_damping_coeff_coverageCost_lt`.
- **Relaxed domain-restricted Euclidean Lloyd updates**: `Metric.relaxedDomainLloydStep`, convex domain and Voronoi-cell invariance (`Metric.relaxedDomainLloydStep_mem_of_convex`, `Metric.relaxedDomainLloydStep_mem_domainVoronoiCell`, `Metric.relaxedDomainLloydStep_mem_interior_domainVoronoiCell`), quantitative quadratic descent `Metric.coverageCost_relaxedDomainLloydStep_le`, and strict descent `Metric.coverageCost_relaxedDomainLloydStep_lt` for $\alpha \in (0, 2)$.
- **One-dimensional witnesses and sharpness**: concrete interval witnesses and counterexamples on `(0, 2) ⊆ ℝ`.

**Main declarations**

- `Metric.convexDampedDensity`, `Metric.convexDampedDensity_def`, `Metric.convexDampedDensity_apply`, `Metric.convexDampedDensity_sub_self`, `Metric.eLpNorm_convexDampedDensity_sub`, `Metric.toReal_eLpNorm_convexDampedDensity_sub`
- `Metric.coverageCost_lt_of_density_diff`, `Metric.coverageCost_true_lt_of_model_error`, `Metric.error_bound_strict_mono_of_coverage_descent`, `Metric.exists_damping_coeff_coverageCost_lt`
- `Metric.relaxedDomainLloydStep`, `Metric.relaxedDomainLloydStep_def`, `Metric.relaxedDomainLloydStep_apply`, `Metric.relaxedDomainLloydStep_zero`, `Metric.relaxedDomainLloydStep_one`, `Metric.relaxedDomainLloydStep_mem_of_convex`, `Metric.relaxedDomainLloydStep_mem_domainVoronoiCell`, `Metric.relaxedDomainLloydStep_mem_interior_domainVoronoiCell`, `Metric.coverageCost_relaxedDomainLloydStep_le`, `Metric.coverageCost_relaxedDomainLloydStep_lt`
- `Metric.exists_dynamicCoverageDescent_witness_real`, `Metric.exists_convexDamping_witness_real`, `Metric.coverageCost_relaxedDomainLloydStep_real_Ioo_lt`, `Metric.exists_densityJump_descent_failure_real`, `Metric.exists_modelError_descent_failure_real`

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Du, Faber & Gunzburger 1999](https://doi.org/10.1137/s0036144599352836), *Centroidal Voronoi Tessellations: Applications and Algorithms*; [Du, Emelianenko & Ju 2006](https://doi.org/10.1137/040617364), *Convergence of the Lloyd Algorithm for Computing Centroidal Voronoi Tessellations*


### Parametric and Conjugate-Pair Eigenstructure Assignment

`PaperLib.Optimization.Control.EigenstructureAssignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EigenstructureAssignment.lean) · 37 public theorems · 9 definitions · 741 lines

Matrix-theoretic eigenstructure assignment for finite-dimensional linear time-invariant control systems $\dot{x}(t) = A x(t) + B u(t)$ under full-state feedback $u = F x$, proved under standard Lean axioms:

1. **Rosenbrock controllability pencil**: `Matrix.ctrlPencil` ($[A - s I_n \;\; B]$), kernel dimension and basis extraction (`Matrix.finrank_ker_ctrlPencil_of_rank_eq`, `Matrix.exists_ctrlPencil_kernel_basis`), full row rank from real Kalman controllability (`Matrix.rank_ctrlPencil_eq_card_of_isControllable`), and assignable eigenpairs.
2. **Distinct-eigenvalue modal nonsingularity**: `Matrix.linearIndependent_col_of_mul_diagonal`, `Matrix.isUnit_det_of_mul_diagonal`, and `Matrix.ModalDecomposition.ofDistinctModes`.
3. **Parametric eigenstructure assignment**: `Matrix.feedbackGainOfAssign` ($F = Z \widehat{V}^{-1}$), closed-loop modal identities, and charpoly invariance.
4. **Conjugate-pair surgical replacement, real feedback, and left-modal perturbation**: `Matrix.replacePairCols`, `Matrix.twoColInputMatrix`, `Matrix.conjugatePairAssign_realFeedback`, `Matrix.replacePairCols_inv_transpose_col_eq_iff`, and a `Fin 4`, `q = 3` benchmark.

**Main declarations**

- `Matrix.ctrlPencil`, `Matrix.finrank_ker_ctrlPencil_of_rank_eq`, `Matrix.exists_ctrlPencil_kernel_basis`, `Matrix.rank_ctrlPencil_eq_card_of_isControllable`, `Matrix.assignable_eigenpair_of_mul_eq_zero`, `Matrix.mulVec_top_ne_zero_of_injective_right`.
- `Matrix.linearIndependent_col_of_mul_diagonal`, `Matrix.isUnit_det_of_mul_diagonal`, `Matrix.ModalDecomposition.ofDistinctModes`.
- `Matrix.feedbackGainOfAssign`, `Matrix.closedLoop_mul_rightModal_of_assign`, `Matrix.closedLoop_mulVec_col_of_assign`, `Matrix.closedLoop_leftModal_of_assign`, `Matrix.closedLoop_charpoly_eq_diagonal`, `Matrix.closedLoop_charpoly_eq`.
- `Matrix.replacePairCols`, `Matrix.twoColInputMatrix`, `Matrix.conj_assignable_eigenpair`, `Matrix.conjugatePairAssign_closedLoop`, `Matrix.conjugatePairAssign_gain_im_eq_zero`, `Matrix.conjugatePairAssign_gain_map_re_ofReal`, `Matrix.conjugatePairAssign_realFeedback`, `Matrix.replacePairCols_inv_transpose_col_eq_iff`, `Matrix.exists_conjugatePair_realFeedback_fin_four`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Wonham & Morse 1970](https://doi.org/10.1137/0308001), *Decoupling and Pole Assignment in Linear Multivariable Systems: A Geometric Approach*


### Elliptic PDE-Constrained Lagrangians, Error Identities, Critical Cones, and Box Admissibility

`PaperLib.Optimization.Control.EllipticLagrangian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EllipticLagrangian.lean) · 33 public theorems · 9 definitions · 681 lines

Foundational functional-analytic framework for elliptic PDE-constrained optimization over convex and finite box-constrained admissible parameter sets in real Banach and Hilbert spaces:

1. **Elliptic Lagrangian**: `Optimization.ellipticLagrangian` pairing an output functional `J : V → P → ℝ` with a weak-form bilinear state operator `a : P → V →L[ℝ] V →L[ℝ] ℝ` and right-hand side `l : P → StrongDual ℝ V`, reducing to `J u μ` at exact state solutions.
2. **Linear-quadratic output functionals**: `Optimization.linearQuadraticFunctional` and its exact Fréchet state gradient `Optimization.linearQuadraticStateGrad`, together with the exact second-order Taylor expansion `Optimization.linearQuadraticFunctional_sub_eq` and Fréchet differentiability `Optimization.hasFDerivAt_linearQuadraticFunctional_state`.
3. **Non-conforming dual-corrected (NCD) functionals and error identities**: `Optimization.ncdCorrectedFunctional`, the dual-residual representation `Optimization.ncdCorrected_error_identity_dual`, and the primal-residual representation `Optimization.ncdCorrected_error_identity_primal`.
4. **Critical cone**: `Optimization.criticalCone` defined as the orthogonal slice of `Optimization.bouligandTangentCone`, proving closedness, zero membership, nonnegative scaling, additivity, and convexity for convex constraint sets.
5. **First-order stationarity**: `Optimization.firstOrderStationarity_iff_metricProj_eq` characterizing variational-inequality stationarity via fixed points of `metricProj Ω (x - α • g)` for arbitrary positive step sizes `α > 0`, together with normal-cone and projected-gradient equivalences.
6. **Finite box-constrained admissible sets**: `Optimization.boxAdmissibleSet` on `EuclideanSpace ℝ ι`, bridging directly to `BoxProjection.extendedBox` and `BoxProjection.extendedEuclideanBoxProj` to prove nonemptiness, closedness, convexity, compactness, coordinatewise projection clamping, and box stationarity.
7. **Non-degenerate two-dimensional witness**: `Optimization.exists_ellipticLagrangian_box_witness` realizing a compact `[0, 2] × [1, 3]` box with active and inactive coordinates, projected-gradient stationarity, critical-cone separation, and non-trivial dual and primal NCD error identities.

**Main declarations**

- `Optimization.ellipticLagrangian`, `Optimization.ellipticLagrangian_def`, `Optimization.ellipticLagrangian_eq_of_stateSol`.
- `Optimization.linearQuadraticFunctional`, `Optimization.linearQuadraticFunctional_def`, `Optimization.linearQuadraticStateGrad`, `Optimization.linearQuadraticStateGrad_def`, `Optimization.linearQuadraticStateGrad_apply`, `Optimization.linearQuadraticFunctional_sub_eq`, `Optimization.hasFDerivAt_linearQuadraticFunctional_state`.
- `Optimization.ncdCorrectedFunctional`, `Optimization.ncdCorrectedFunctional_def`, `Optimization.ncdCorrectedFunctional_eq_of_stateSol`, `Optimization.ncdCorrected_error_identity_dual`, `Optimization.ncdCorrected_error_identity_primal`.
- `Optimization.criticalCone`, `Optimization.criticalCone_def`, `Optimization.mem_criticalCone_iff`, `Optimization.zero_mem_criticalCone`, `Optimization.smul_mem_criticalCone`, `Optimization.add_mem_criticalCone`, `Optimization.convex_criticalCone`, `Optimization.isClosed_criticalCone`.
- `Optimization.firstOrderStationarity_iff_metricProj_eq`, `Optimization.firstOrderStationarity_iff_neg_mem_normalCone`, `Optimization.firstOrderStationarity_iff_projectedGradient_eq_zero`.
- `Optimization.boxAdmissibleSet`, `Optimization.boxAdmissibleSet_def`, `Optimization.mem_boxAdmissibleSet_iff`, `Optimization.boxAdmissibleSet_eq_extendedBox`, `Optimization.nonempty_boxAdmissibleSet_iff`, `Optimization.isClosed_boxAdmissibleSet`, `Optimization.convex_boxAdmissibleSet`, `Optimization.isCompact_boxAdmissibleSet`, `Optimization.metricProj_boxAdmissibleSet_eq_extendedEuclideanBoxProj`, `Optimization.metricProj_boxAdmissibleSet_apply`, `Optimization.firstOrderStationarity_boxAdmissibleSet_iff`.
- `Optimization.exists_ellipticLagrangian_box_witness`.

**Sources**: [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Li & Yong 1995](https://doi.org/10.1007/978-1-4612-4260-4), *Optimal Control Theory for Infinite Dimensional Systems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hinze 2005](https://doi.org/10.1007/s10589-005-4559-5), *A Variational Discretization Concept in Control Constrained Optimization: The Linear-Quadratic Case*


### Energy-Optimal Second-Order Control and Affine-Linear TPBVP Inversion

`PaperLib.Optimization.Control.EnergyOptimalTPBVP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EnergyOptimalTPBVP.lean) · 62 public theorems · 10 definitions · 1,250 lines

Variational, matrix-exponential, and controllability-Gramian foundations for continuous-time minimum-energy optimal control of second-order dynamical systems and LTI two-point boundary-value problems (TPBVPs):

1. **Second-order Hamiltonian minimization**: `Dynamics.secondOrderDynamics`, `Dynamics.controlEffortCost`, `Dynamics.energyControlHamiltonian`, Pontryagin equivalence on `WithLp 2 (E × E)`, completion of squares around $u^\star = -\lambda_v$, and polar optimality.
2. **Augmented state-costate field and Pontryagin optimality**: `Dynamics.energyOptimalAugmentedField`, coordinate Jacobian expansion, Hilbert-adjoint identification on `EuclideanSpace ℝ (Fin d)`, affine specialization, and global fixed-endpoint minimum-effort optimality via `Dynamics.bolzaCost_le_of_pontryagin_fixed_endpoint`.
3. **Linear TPBVP inversion, Gramian bridge, and Clohessy–Wiltshire**: `Dynamics.linearTPBVPInitialCostate`, `Dynamics.energyOptimalHamMatrix`, exact block exponential `Dynamics.exp_energyOptimalHamMatrix`, global LTI optimality `Dynamics.ltiEnergyOptimalTPBVP_optimal`, second-order LTI controllability, and Clohessy–Wiltshire controllability and TPBVP invertibility.
4. **Scaling invariance and witnesses**: uniform coordinate scaling under $\kappa \neq 0$, `Dynamics.witness_doubleIntegrator_tpbvp`, and `Dynamics.witness_cw_tpbvp_invertible`.

**Public declarations** (extracted from source; the module docstring lists none)

`secondOrderDynamics`, `secondOrderDynamics_def`, `controlEffortCost`, `controlEffortCost_def`, `controlEffortCost_nonneg`, `controlEffortCost_smul`, `energyControlHamiltonian`, `energyControlHamiltonian_def`, `energyControlHamiltonian_eq_pontryaginHamiltonian`, `energyControlHamiltonian_sub_neg_costate`, `energyControlHamiltonian_ge_neg_costate`, `energyControlHamiltonian_eq_min_iff`, `energyControlHamiltonian_min_iff`, `energyControlHamiltonian_polar_le`, `energyControlHamiltonian_polar_min_iff_of_nonneg`, `energyOptimalAugmentedField`, `energyOptimalAugmentedField_def`, `energyOptimalAugmentedField_coord`, `energyOptimalAugmentedField_adjoint_eq`, `energyOptimalAugmentedField_affine`, `controlEffortCost_le_of_pontryagin_secondOrder`, `controlEffortCost_le_of_energyOptimal_affine`, `linearTPBVPInitialCostate`, `linearTPBVPInitialCostate_def`, `linearTPBVP_solves_boundary`, `linearTPBVP_boundary_eq_iff`, `existsUnique_costate_of_isUnit_block₁₂`, `energyOptimalHamMatrix`, `energyOptimalHamMatrix_def`, `exp_energyOptimalHamMatrix`, `isUnit_exp_energyOptimalHamMatrix_toBlocks₁₂_of_isControllable`, `ltiEnergyOptimalTPBVP_optimal`, `secondOrderSystemMatrix`, `secondOrderSystemMatrix_def`, `secondOrderInputMatrix`, `secondOrderInputMatrix_def`, `isControllable_secondOrderSystemMatrix`, `isUnit_secondOrder_energyOptimal_block₁₂`, `secondOrderHamMatrix_compatible_augmentedField`, `cwStiffnessMatrix` …

**Sources**: [Cesari 1983](https://doi.org/10.1007/978-1-4613-8165-5), *Optimization—Theory and Applications*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Miele, Weeks & Ciarcià 2007](https://doi.org/10.1007/s10957-007-9166-4), *Optimal Trajectories for Spacecraft Rendezvous*; [Starek, Schmerling, Maher et al. 2016](https://doi.org/10.2514/1.g001913), *Fast, Safe, Propellant-Efficient Spacecraft Motion Planning Under Clohessy-Wiltshire-Hill Dynamics*


### Discrete-Time Energy Storage Dynamics and Optimization

`PaperLib.Optimization.Control.EnergyStorage.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EnergyStorage/Basic.lean) · 87 public theorems · 19 definitions · 1,229 lines

Foundational model for discrete-time energy storage devices, finite- and infinite-horizon schedules, complementarity-enforced state dynamics, schedule restriction and splicing, finite-horizon compactness and optimal attainment, and infinite-horizon series convergence under standard Lean axioms.

**Main declarations**

- **Devices**: `EnergyStorage.Device`, `EnergyStorage.Device.Valid`, `EnergyStorage.Device.Valid.of_sMin_le_zero`, `EnergyStorage.Device.Valid.of_rho_eq_one`, `EnergyStorage.Device.roundTripEff`.
- **Schedules & feasibility**: `EnergyStorage.Schedule`, `EnergyStorage.InfiniteSchedule`, `EnergyStorage.Schedule.restrict`, `EnergyStorage.InfiniteSchedule.trunc`, `EnergyStorage.Schedule.splice`, `EnergyStorage.Schedule.ofNetRate`, `EnergyStorage.IsFeasibleFrom`, `EnergyStorage.IsFeasible`, `EnergyStorage.IsInfiniteFeasible`.
- **Objectives & theorems**: `EnergyStorage.objective`, `EnergyStorage.infinitePartialObj`, `EnergyStorage.infiniteSeriesObj`, `EnergyStorage.pCharge_eq_of_state_eq`, `EnergyStorage.pDischarge_eq_of_state_eq`, `EnergyStorage.state_eq_sum_between`, `EnergyStorage.state_last_eq_sum`, `EnergyStorage.isFeasibleFrom_splice_iff`, `EnergyStorage.objective_splice`, `EnergyStorage.isCompact_feasibleSet`, `EnergyStorage.exists_isMaxOn_objective`, `EnergyStorage.exists_isMaxOn_objective_fixedEnd`, `EnergyStorage.summable_infiniteObj_of_summable_price`, `EnergyStorage.continuousOn_infiniteSeriesObj_of_summable_price`, `EnergyStorage.isCompact_infiniteFeasibleSet`, `EnergyStorage.exists_isMaxOn_infiniteSeriesObj`.

**Literature-linked results**

- *theorem, close match* — Proves nonemptiness and Weierstrass optimal attainment over finite horizons and Tychonoff compactness / optimal schedule attainment for infinite-horizon summable price series. (6 declarations; van de Ven, Hegde, Massoulie & Salonidis 2013; Boyd & Vandenberghe 2004; Rockafellar 1970)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Grüne & Pannek 2017](https://doi.org/10.1007/978-3-319-46024-6), *Nonlinear Model Predictive Control*; [van de Ven, Hegde, Massoulie & Salonidis 2013](https://doi.org/10.1109/tsg.2012.2232943), *Optimal Control of End-User Energy Storage*


### Reachable State Envelopes and Dynamic Programming for Energy Storage

`PaperLib.Optimization.Control.EnergyStorage.Reachability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EnergyStorage/Reachability.lean) · 57 public theorems · 7 definitions · 995 lines

Closed-form lower and upper reachable state envelopes, semigroup composition laws, constructive attainment of the entire reachable terminal interval via net-rate convex combinations, and fixed-endpoint splicing and Bellman splitting theorems for discrete-time energy storage schedules, all proved under standard Lean axioms.

**Main definitions**

- `EnergyStorage.minReachableFrom`, `EnergyStorage.maxReachableFrom`: closed-form lower and upper reachable state envelopes after `T` steps from an initial state `s0`.
- `EnergyStorage.minReachable`, `EnergyStorage.maxReachable`: lower and upper reachable state envelopes from `dev.sInit`.
- `EnergyStorage.minReachableNetRate`, `EnergyStorage.maxReachableNetRate`: greedy net-rate profiles steering `Schedule.ofNetRate` along the lower and upper reachable envelopes.
- `EnergyStorage.Schedule.suffix`: extraction of the `T₂`-step suffix of a `(T₁ + T₂)`-step schedule.

**Main results**

- `EnergyStorage.minReachableFrom_le_maxReachableFrom`, `EnergyStorage.minReachableFrom_le_state`, `EnergyStorage.state_le_maxReachableFrom`: envelope ordering and trajectory containment for every feasible schedule.
- `EnergyStorage.minReachableFrom_add`, `EnergyStorage.maxReachableFrom_add`, `EnergyStorage.minReachable_add`, `EnergyStorage.maxReachable_add`: semigroup composition laws for the lower and upper reachable envelopes.
- `EnergyStorage.exists_isFeasibleFrom_state_eq_of_mem_Icc`, `EnergyStorage.mem_Icc_reachable_iff_exists_isFeasibleFrom`, `EnergyStorage.mem_Icc_reachable_iff_exists_isFeasible`: constructive attainment and exact closed-interval characterization of reachable terminal states.
- `EnergyStorage.isFeasibleFrom_splice_fixedEnd`, `EnergyStorage.isMaxOn_splice_fixedMid`, `EnergyStorage.isMaxOn_splice_fixedEnd`, `EnergyStorage.isMaxOn_splice_of_bellman`, `EnergyStorage.exists_split_isMaxOn_fixedEnd`: fixed-endpoint splicing and Bellman splitting and recombination theorems.

**Literature-linked results**

- *theorem, close match* — Proves fixed-endpoint schedule splicing feasibility and Bellman dynamic-programming optimality splitting across intermediate state-of-charge checkpoints. (5 declarations; van de Ven, Hegde, Massoulie & Salonidis 2013; Bellman 1954)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Grüne & Pannek 2017](https://doi.org/10.1007/978-3-319-46024-6), *Nonlinear Model Predictive Control*; [van de Ven, Hegde, Massoulie & Salonidis 2013](https://doi.org/10.1109/tsg.2012.2232943), *Optimal Control of End-User Energy Storage*; [Bellman 1954](https://doi.org/10.1090/s0002-9904-1954-09848-8), *The theory of dynamic programming*


### Ensemble Reachability Foundations, Smooth Bump Mollification, and Necessity

`PaperLib.Optimization.Control.EnsembleReachability.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EnsembleReachability/Basic.lean) · 62 public theorems · 9 definitions · 1,470 lines

Foundational infrastructure for uniform ensemble reachability of parameter-dependent linear control systems $(A(\theta), B(\theta))$ over $\mathbb{R}$ or $\mathbb{C}$ (`RCLike 𝕜`):

1. **Ensemble forced responses and parameter continuity**: `Matrix.continuousForcedResponse`, `Matrix.polyForcedResponse`, linearity/congruence APIs, identification with `Matrix.linearVariationOfConstants` over $\mathbb{R}$, and continuity in $\theta \in P$.
2. **Uniform ensemble reachability predicates**: `Matrix.IsContinuousUniformEnsembleReachableAt`, `Matrix.IsContinuousUniformEnsembleReachable`, `Matrix.IsDiscreteUniformEnsembleReachable`, and `Matrix.IsPolynomialEnsembleReachable` on general topological spaces `P`, plus `[CompactSpace P]` and `sSup` characterizations on nonempty compact parameter spaces.
3. **Polynomial-to-discrete and polynomial-to-continuous transfer**: `Matrix.isDiscreteUniformEnsembleReachable_of_poly`, normalized $C^\infty$ bump `Matrix.smoothTimeBump`, iterated integration by parts `Matrix.continuousForcedResponse_smoothTimeBump_iteratedDeriv`, `Matrix.mollifiedExp`, `Matrix.polyBumpControl`, `Matrix.l2_opNorm_mollifiedExp_sub_one_le`, and `Matrix.isContinuousUniformEnsembleReachableAt_of_poly`.
4. **Pointwise controllability necessity `(N1)` and `Fin 2` witnesses**: containment in `Matrix.reachableSubmodule`, closedness-based `(N1)` necessity for continuous, discrete, and polynomial ensemble reachability, and concrete `Fin 2` witnesses and counterexamples.

**Main declarations**

- `Matrix.continuousForcedResponse`, `Matrix.polyForcedResponse`, `Matrix.continuousForcedResponse_eq_linearVariationOfConstants`, `Matrix.continuous_polyForcedResponse`, `Matrix.continuous_controlTrajectory`, `Matrix.continuous_continuousForcedResponse`.
- `Matrix.IsContinuousUniformEnsembleReachableAt`, `Matrix.IsContinuousUniformEnsembleReachable`, `Matrix.IsDiscreteUniformEnsembleReachable`, `Matrix.IsPolynomialEnsembleReachable`.
- `Matrix.controlTrajectory_eq_polyForcedResponse`, `Matrix.isDiscreteUniformEnsembleReachable_of_poly`.
- `Matrix.smoothTimeBump`, `Matrix.mollifiedExp`, `Matrix.polyBumpControl`, `Matrix.continuousForcedResponse_smoothTimeBump_iteratedDeriv`, `Matrix.continuousForcedResponse_polyBumpControl`, `Matrix.l2_opNorm_mollifiedExp_sub_one_le`, `Matrix.isContinuousUniformEnsembleReachableAt_of_poly`, `Matrix.isContinuousUniformEnsembleReachable_of_poly`.
- `Matrix.polyForcedResponse_mem_reachableSubmodule`, `Matrix.continuousForcedResponse_mem_reachableSubmodule`, `Matrix.IsContinuousUniformEnsembleReachableAt.isControllable`, `Matrix.IsContinuousUniformEnsembleReachable.isControllable`, `Matrix.IsDiscreteUniformEnsembleReachable.isControllable`, `Matrix.IsPolynomialEnsembleReachable.isControllable`.
- `Matrix.isPolynomialEnsembleReachable_const_shiftMatrixFinTwo`, `Matrix.isDiscreteUniformEnsembleReachable_const_shiftMatrixFinTwo`, `Matrix.isContinuousUniformEnsembleReachableAt_const_shiftMatrixFinTwo`, `Matrix.not_ensembleReachable_const_one_singleInputFinTwo`, `Matrix.const_shiftMatrixFinTwo_isControllable_not_ensembleReachable`.

**Literature-linked results**

- *theorem, close match* — Proves pointwise Kalman controllability necessity for every form of uniform ensemble reachability and exhibits pointwise-controllable constant ensembles that fail ensemble reachability. (6 declarations; Helmke & Schönlein 2014; Dirr & Schönlein 2021; Beauchard, Coron & Rouchon 2010)

**Sources**: [Coron 2009](https://doi.org/10.1090/surv/136), *Control and Nonlinearity*; [Zabczyk 2020](https://doi.org/10.1007/978-0-8176-4733-9), *Mathematical Control Theory*; [Kailath 1980](https://openalex.org/W2798813531), *Linear systems*; [Helmke & Schönlein 2014](https://doi.org/10.1016/j.sysconle.2014.05.015), *Uniform ensemble controllability for one-parameter families of time-invariant linear systems*; [Dirr & Schönlein 2021](https://doi.org/10.1016/j.jde.2021.02.032), *Uniform and L-ensemble reachability of parameter-dependent linear systems*; [Beauchard, Coron & Rouchon 2010](https://doi.org/10.1007/s00220-010-1008-9), *Controllability Issues for Continuous-Spectrum Systems and Ensemble Controllability of Bloch Equations*


### Dirr–Schönlein Spectral Mergelyan Sufficiency for Uniform Ensemble Reachability

`PaperLib.Optimization.Control.EnsembleReachability.DirrSchonlein` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EnsembleReachability/DirrSchonlein.lean) · 25 public theorems · 3 definitions · 1,195 lines

Dirr–Schönlein sufficient conditions for uniform ensemble reachability of parameter-dependent linear control systems `(A θ, B θ)` over compact real intervals `Set.Icc a b`, homeomorphs of `unitInterval`, and planar Jordan arcs `Complex.IsJordanArc K`, together with real descent and sharpness witnesses. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `Matrix.blockDiagAlgHom`: projection algebra homomorphism extracting the `(j, j)` diagonal block from `blockTriangularSubalgebra R R (fun c ↦ ((blockFinEquiv h hsum).symm c).1)`.

**Main results**

- `Matrix.isHermitePivot_map_iff`, `Matrix.hermiteIndices_map`: field-extension invariance of Hermite pivots and Hermite indices.
- `Matrix.blockDiagAlgHom_def`, `Matrix.blockDiagAlgHom_apply`, `Matrix.blockTriangular_aeval`, `Matrix.aeval_blockDiagAlgHom`, `Matrix.aeval_mulVec_single_block_eq_zero_of_lt`, `Matrix.aeval_mulVec_single_block_eq`, `Matrix.charpoly_eq_prod_blockDiagAlgHom`, `Matrix.separable_charpoly_blockDiagAlgHom`, `Matrix.spectrum_blockDiagAlgHom_subset`: functional calculus, characteristic-polynomial factorization, and spectral containment for diagonal blocks of block upper-triangular matrices.
- `Matrix.exists_poly_norm_aeval_mulVec_single_sub_lt`: single-block spectral Mergelyan approximation for continuous cyclic companion families.
- `Matrix.isPolynomialEnsembleReachable_of_isHermiteConstant_of_separable`, `Matrix.dirrSchonlein_of_homeomorph_unitInterval`, `Matrix.isDiscreteUniformEnsembleReachable_of_isHermiteConstant_of_separable`, `Matrix.isContinuousUniformEnsembleReachable_of_isHermiteConstant_of_separable`, `Matrix.isContinuousUniformEnsembleReachableAt_of_isHermiteConstant_of_separable`, `Matrix.isPolynomialEnsembleReachable_of_isJordanArc`, `Matrix.dirrSchonlein_of_isJordanArc`, `Matrix.dirrSchonlein_of_Icc`, `Matrix.isPolynomialEnsembleReachable_of_complex_map`, `Matrix.dirrSchonlein_real`: Dirr–Schönlein uniform ensemble reachability sufficiency and real descent.
- `Matrix.dirrSchonlein_real_fin_two_witness`, `Matrix.dirrSchonlein_complex_Icc_witness`, `Matrix.dirrSchonlein_separable_sharpness_witness`: positive non-diagonal witnesses and separability sharpness counterexample.

**Literature-linked results**

- *theorem, exact match* — Proves the Dirr-Schonlein spectral sufficiency theorems for uniform ensemble reachability over Jordan arcs and compact intervals under constant Hermite indices and disjoint eigenvalue paths. (6 declarations; Dirr & Schönlein 2021; Helmke & Schönlein 2014)

**Sources**: [Coron 2009](https://doi.org/10.1090/surv/136), *Control and Nonlinearity*; [Zabczyk 2020](https://doi.org/10.1007/978-0-8176-4733-9), *Mathematical Control Theory*; [Dirr & Schönlein 2021](https://doi.org/10.1016/j.jde.2021.02.032), *Uniform and L-ensemble reachability of parameter-dependent linear systems*; [Helmke & Schönlein 2014](https://doi.org/10.1016/j.sysconle.2014.05.015), *Uniform ensemble controllability for one-parameter families of time-invariant linear systems*


### Uniform Ensemble Reachability Equivalences, Similarity Invariance, and Spectral Obstructions

`PaperLib.Optimization.Control.EnsembleReachability.UniformEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EnsembleReachability/UniformEquivalence.lean) · 42 public theorems · 4 definitions · 1,472 lines

This module develops the equivalence, structural invariance, and spectral obstruction theory for uniform ensemble reachability of parameter-dependent linear systems `(A(θ), B(θ))` over `RCLike 𝕜`:

1. **Discrete ↔ polynomial equivalence**: `Matrix.polyForcedResponse_eq_controlTrajectory`, `Matrix.isPolynomialEnsembleReachable_of_discrete`, and `Matrix.isDiscreteUniformEnsembleReachable_iff_isPolynomialEnsembleReachable`.
2. **Continuous → polynomial transfer**: uniform Taylor approximation on compact `P` (`Matrix.exists_polyForcedResponse_norm_sub_continuousForcedResponse_lt`) and transfer theorems `Matrix.isPolynomialEnsembleReachable_of_continuous_at` and `Matrix.isPolynomialEnsembleReachable_of_continuous`.
3. **Four-way equivalence and final-time independence**: `Matrix.uniformEnsembleReachability_tfae`, `Matrix.isContinuousUniformEnsembleReachableAt_iff_of_pos`, `Matrix.isContinuousUniformEnsembleReachable_iff_forall_pos`, and `Matrix.isContinuousUniformEnsembleReachable_iff_isDiscrete`.
4. **Complete uniform ensemble reachability**: `Matrix.IsContinuousCompleteEnsembleReachableAt` and equivalence with uniform ensemble reachability (`Matrix.isContinuousCompleteEnsembleReachableAt_iff`).
5. **Finite discrete parameter spaces and parallel connection**: `Matrix.parallelBlockA`, `Matrix.parallelBlockB`, trajectory/polynomial slices, and controllability equivalences.
6. **Continuous similarity invariance**: conjugation by continuous nonsingular `T(θ)` on compact `P` preserves polynomial, discrete, and continuous uniform ensemble reachability.
7. **SISO `(N2)` spectral disjointness necessity**: for `m = Fin 1` over compact Hausdorff `P`, uniform ensemble reachability forces disjoint complexified spectra at distinct parameters.
8. **Exact reachability impossibility and witnesses**: Baire-category impossibility of exact polynomial, discrete, and $L^1$ continuous ensemble reachability on infinite compact Hausdorff `P` for `0 < n`, a positive `Bool`/`Fin 2` parallel witness, and the $k = 0$ harmonic oscillator witness on `[-1, 1]`.

**Main declarations**

- `Matrix.polyForcedResponse_eq_controlTrajectory`, `Matrix.isPolynomialEnsembleReachable_of_discrete`, `Matrix.isDiscreteUniformEnsembleReachable_iff_isPolynomialEnsembleReachable`.
- `Matrix.exists_polyForcedResponse_norm_sub_continuousForcedResponse_lt`, `Matrix.isPolynomialEnsembleReachable_of_continuous_at`, `Matrix.isPolynomialEnsembleReachable_of_continuous`.
- `Matrix.uniformEnsembleReachability_tfae`, `Matrix.isContinuousUniformEnsembleReachableAt_iff_of_pos`, `Matrix.isContinuousUniformEnsembleReachable_iff_forall_pos`, `Matrix.isContinuousUniformEnsembleReachable_iff_isDiscrete`.
- `Matrix.IsContinuousCompleteEnsembleReachableAt`, `Matrix.isContinuousCompleteEnsembleReachableAt_def`, `Matrix.IsContinuousCompleteEnsembleReachableAt.isContinuousUniformEnsembleReachableAt`, `Matrix.isContinuousCompleteEnsembleReachableAt_iff_at`, `Matrix.isContinuousCompleteEnsembleReachableAt_iff`.
- `Matrix.parallelBlockA`, `Matrix.parallelBlockA_def`, `Matrix.parallelBlockA_apply`, `Matrix.parallelBlockB`, `Matrix.parallelBlockB_def`, `Matrix.parallelBlockB_apply`, `Matrix.controlTrajectory_parallelBlock`, `Matrix.polyForcedResponse_parallelBlock`, `Matrix.isControllable_parallelBlock_iff_isPolynomialEnsembleReachable`, `Matrix.isControllable_parallelBlock_iff_isDiscreteUniformEnsembleReachable`, `Matrix.isControllable_parallelBlock_iff_isContinuousUniformEnsembleReachable`, `Matrix.isControllable_parallelBlock_iff_isContinuousUniformEnsembleReachableAt`.
- `Matrix.polyForcedResponse_conj`, `Matrix.isPolynomialEnsembleReachable_conj_iff`, `Matrix.isDiscreteUniformEnsembleReachable_conj_iff`, `Matrix.isContinuousUniformEnsembleReachable_conj_iff`, `Matrix.isContinuousUniformEnsembleReachableAt_conj_iff`.
- `Matrix.IsPolynomialEnsembleReachable.disjoint_spectrum_complex_of_fin_one`, `Matrix.IsContinuousUniformEnsembleReachable.disjoint_spectrum_complex_of_fin_one`, `Matrix.IsContinuousUniformEnsembleReachableAt.disjoint_spectrum_complex_of_fin_one`, `Matrix.IsDiscreteUniformEnsembleReachable.disjoint_spectrum_complex_of_fin_one`, `Matrix.IsPolynomialEnsembleReachable.disjoint_spectrum_of_fin_one`, `Matrix.IsContinuousUniformEnsembleReachable.disjoint_spectrum_of_fin_one`, `Matrix.IsContinuousUniformEnsembleReachableAt.disjoint_spectrum_of_fin_one`, `Matrix.IsDiscreteUniformEnsembleReachable.disjoint_spectrum_of_fin_one`.
- `Matrix.not_exact_polyForcedResponse_of_infinite`, `Matrix.not_exact_controlTrajectory_of_infinite`, `Matrix.not_exact_continuousForcedResponse_of_infinite`, `Matrix.isUniformEnsembleReachable_bool_fin_two_witness`, `Matrix.harmonicOscillator_isControllable_not_ensembleReachable`.

**Literature-linked results**

- *theorem, close match* — Proves similarity invariance of uniform ensemble reachability, impossibility of exact ensemble reachability on infinite parameter spaces, and the harmonic-oscillator spectral obstruction witness. (6 declarations; Helmke & Schönlein 2014; Dirr & Schönlein 2021; Beauchard, Coron & Rouchon 2010)

**Sources**: [Coron 2009](https://doi.org/10.1090/surv/136), *Control and Nonlinearity*; [Zabczyk 2020](https://doi.org/10.1007/978-0-8176-4733-9), *Mathematical Control Theory*; [Helmke & Schönlein 2014](https://doi.org/10.1016/j.sysconle.2014.05.015), *Uniform ensemble controllability for one-parameter families of time-invariant linear systems*; [Dirr & Schönlein 2021](https://doi.org/10.1016/j.jde.2021.02.032), *Uniform and L-ensemble reachability of parameter-dependent linear systems*; [Beauchard, Coron & Rouchon 2010](https://doi.org/10.1007/s00220-010-1008-9), *Controllability Issues for Continuous-Spectrum Systems and Ensemble Controllability of Bloch Equations*


### Integral Gronwall Inequalities and Active-Segment Subdivision Bounds

`PaperLib.Optimization.Control.EventTriggered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/EventTriggered.lean) · 25 public theorems · 5 definitions · 521 lines

Flags: 1 formalization caveat

This module develops two paper-independent analytical and combinatorial tools for continuous-time control and piecewise interval analysis under standard Lean axioms:

1. **Integral Grönwall–Bellman inequalities with monotone forcing (`namespace intervalIntegral`)**:
- `intervalIntegral.le_mul_exp_of_integral_le`, `intervalIntegral.norm_le_mul_exp_of_norm_integral_le`, and `intervalIntegral.norm_le_mul_exp_of_le_add_mul_norm_integral`.
2. **Active-segment counting and integral decompositions on `Order.IsStrictIntervalSubdivision` (`namespace Order`)**:
- Uniform nodal grids `Order.uniformGrid`, strict interval subdivision and quasi-uniformity (`Order.isStrictIntervalSubdivision_uniformGrid`, `Order.IsQuasiUniformSubdivision`), segment lengths `Order.subdivSegLen`, active-segment index sets `Order.activeSegs`, linear cardinality bounds (`Order.IsStrictIntervalSubdivision.activeSegs_card_lt`, `Order.IsStrictIntervalSubdivision.activeSegs_card_le`), interval-integral segment decomposition (`Order.IsStrictIntervalSubdivision.integral_eq_sum_seg`), prefix integral bound (`Order.IsStrictIntervalSubdivision.integral_prefix_le_sum_activeSegs`), and the concrete uniform-grid witness `Order.witness_uniformGrid_activeSegs`.

**Public declarations** (extracted from source; the module docstring lists none)

`le_mul_exp_of_integral_le`, `norm_le_mul_exp_of_norm_integral_le`, `norm_le_mul_exp_of_le_add_mul_norm_integral`, `uniformGrid`, `isStrictIntervalSubdivision_uniformGrid`, `subdivSegLen`, `IsQuasiUniformSubdivision`, `isQuasiUniformSubdivision_uniformGrid`, `activeSegs`, `activeSegs_mono`, `IsStrictIntervalSubdivision.segLen_pos`, `IsStrictIntervalSubdivision.segLen_nonneg`, `IsStrictIntervalSubdivision.sum_segLen_eq`, `IsStrictIntervalSubdivision.activeSegs_eq_empty_of_le`, `IsStrictIntervalSubdivision.activeSegs_left`, `IsStrictIntervalSubdivision.activeSegs_eq_univ_of_le`, `IsStrictIntervalSubdivision.activeSegs_card_lt`, `IsStrictIntervalSubdivision.activeSegs_card_le`, `IsStrictIntervalSubdivision.integral_eq_sum_seg`, `IsStrictIntervalSubdivision.integral_prefix_le_sum_activeSegs`, `witness_uniformGrid_activeSegs`

**Sources**: [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; Rudin 1991, *Functional analysis*; [Girard 2014](https://doi.org/10.1109/tac.2014.2366855), *Dynamic Triggering Mechanisms for Event-Triggered Control*; [LaSalle 1976](https://doi.org/10.1137/1.9781611970432), *The Stability of Dynamical Systems*


### Feldbaum Real-Spectrum Switching and Uniqueness Theorem

`PaperLib.Optimization.Control.FeldbaumSwitching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FeldbaumSwitching.lean) · 12 public theorems · 5 definitions · 1,489 lines

Establishes Feldbaum's zero-counting theorem, global bounded null-controllability under real nonpositive spectra, and uniqueness of time-optimal scalar bang-bang controls for $\dot{x}(t) = A x(t) + b u(t)$ ($u(t) \in [-1, 1]$) when $A \in M_n(\mathbb{R})$ has split real characteristic polynomial and $(A, b)$ is Kalman controllable.

**Main Results**

- `Matrix.switchingFunction_ne_zero_of_isControllable` and `Matrix.ncard_zeros_switchingFunction_le`: nonzero costates generate nonzero switching functions $\varphi(t) = c \cdot e^{-t A} b$ with finitely many real zeros and at most $n - 1$ zeros.
- `Matrix.unbounded_integral_abs_switchingFunction_of_real_nonpos_spectrum`, `Matrix.exists_unitBoxControl_steer_zero_of_real_nonpos_spectrum`, and `Matrix.exists_unitBoxControl_steer_zero_of_isNilpotent`: unbounded $L^1$ norm of switching functions and global bounded null-controllability under real nonpositive (or nilpotent) spectra.
- `Matrix.HasAtMostNSwitchIntervals`, `Matrix.timeOptimal_scalar_realSpectrum_of_controllable_to_zero`, `Matrix.timeOptimal_scalar_realNonposSpectrum`, and `Matrix.timeOptimal_scalar_isNilpotent`: Pontryagin–Feldbaum existence, at-most-$(n-1)$-switch alternating bang-bang structure, and a.e. uniqueness of time-optimal controls.
- `Matrix.not_exists_unitBoxControl_steer_zero_fin_one_pos_eigenvalue` and `Matrix.timeOptimal_fin_one_integrator_witness`: sharpness and base-case examples.
- All results are proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Sources**: [Hermes & LaSalle 1969](https://doi.org/10.1016/s0076-5392(08)x6004-7), *Functional Analysis and Time Optimal Control*; [Cesari 1983](https://doi.org/10.1007/978-1-4613-8165-5), *Optimization—Theory and Applications*; [Bellman, Glicksberg & Gross 1956](https://doi.org/10.1090/qam/78516), *On the bang-bang control problem*


### Admissible Measurable Controls, Weak-`L²` Limit Passage, and Filippov–Cesari Existence

`PaperLib.Optimization.Control.FilippovCesari` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FilippovCesari.lean) · 27 public theorems · 1 definitions · 1,094 lines

This module establishes the variational existence foundation of continuous-time optimal control on compact intervals `[a, b]` in real normed and Hilbert spaces:

1. **Admissible Lebesgue-measurable controls** (`ODE.IsAdmissibleControlOn`): controls `u : ℝ → W` that are almost-everywhere measurable on `Icc a b` and satisfy `u t ∈ U` for all `t ∈ Icc a b`, closed under constant controls, measurable switching, and convex combinations, admitting everywhere-`U`-valued Borel regularizations on null sets, and enjoying strong measurability, `MemLp _ 2`, and `IntegrableOn` bounds on bounded constraint sets.
2. **Weak-`L²` closure, integral convex semicontinuity, and control-affine limit passage**: norm closure, convexity, and Mazur sequential weak closure of `{v : Lp W 2 μ | ∀ᵐ t ∂μ, v t ∈ U}`, sequential weak lower semicontinuity of integral convex control costs `∫ t in a..b, Ψ (v t)`, and uniform trajectory limit passage along control-affine dynamics `x' = f x + G x u`.
3. **Carathéodory well-posedness on invariant compact sets and Filippov–Cesari existence**: global existence and uniqueness on subinterval-invariant compact sets via `ODE.radialProj` (`ODE.existsUnique_controlAffine_sol_of_compact_invariance`) and the Filippov–Cesari existence theorem (`ODE.exists_optimal_controlAffine_on_Icc`) producing a Borel-measurable optimal control minimizing `∫ t in a..b, (L₀ (x t) + Ψ (u t))` over all admissible controls and trajectories.

**Main declarations**

- `ODE.IsAdmissibleControlOn`, `ODE.isAdmissibleControlOn_def`, `ODE.isAdmissibleControlOn_iff`, `ODE.isAdmissibleControlOn_const`, `ODE.IsAdmissibleControlOn.piecewise_measurableSet`, `ODE.IsAdmissibleControlOn.convexComb`, `ODE.IsAdmissibleControlOn.exists_measurable_ae_eq`, `ODE.IsAdmissibleControlOn.aestronglyMeasurable`, `ODE.IsAdmissibleControlOn.norm_le`.
- `ODE.isClosed_setOf_ae_mem_Lp`, `ODE.convex_setOf_ae_mem_Lp`, `ODE.isWeakSeqClosed_setOf_ae_mem_Lp`, `ODE.integral_le_liminf_of_tendsto_toWeakSpace_Lp`, `ODE.integral_le_of_tendsto_toWeakSpace_Lp_of_tendsto`, `ODE.exists_subseq_tendstoUniformlyOn_controlAffine_of_tendsto_toWeakSpace_Lp`.
- `ODE.existsUnique_controlAffine_sol_of_compact_invariance`, `ODE.exists_optimal_controlAffine_on_Icc`.

**Sources**: [Cesari 1983](https://doi.org/10.1007/978-1-4613-8165-5), *Optimization—Theory and Applications*; [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; Rudin 1991, *Functional analysis*; [Filippov 1962](https://doi.org/10.1137/0301006), *On Certain Questions in the Theory of Optimal Control*; [Warga 1972](https://doi.org/10.1016/c2013-0-11669-8), *Optimal Control of Differential and Functional Equations*


### Filippov Trajectory Compactness and Nonlinear Closure

`PaperLib.Optimization.Control.FilippovCompactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FilippovCompactness.lean) · 6 public theorems · 1 definitions · 737 lines

This module establishes the Filippov trajectory compactness and closure theorem for Carathéodory controlled differential equations $\dot{x}(t) = f(x(t), u(t))$ with measurable controls taking values in a Suslin space $U$:

1. `OptimalControl.exists_subseq_tendstoUniformlyOn_caratheodory`: Arzelà–Ascoli uniform subsequence extraction on $[a, b]$ for equicontinuous sequences of Carathéodory trajectories in a finite-dimensional normed space.
2. `OptimalControl.filippov_limit_realizable`: nonlinear Filippov closure / realizability theorem requiring compact convexity of the velocity set $f(x, A)$ only along the limit trajectory $r_{\lim}(t)$, proved via Rademacher's differentiability theorem, Hahn–Banach hyperplane separation, and Filippov's measurable implicit function theorem.
3. `OptimalControl.filippov_trajectory_compactness` and `OptimalControl.filippov_trajectory_compactness_univ`: full nonlinear Filippov trajectory compactness on closed state domains $K$ and globally on $E$.
4. `OptimalControl.witness_filippov_chattering_fin1` and `OptimalControl.witness_filippov_nonconvex_counterexample_fin1`: concrete 1D chattering and non-convex velocity witnesses demonstrating non-vacuity and necessity of velocity convexity.

**Public declarations** (extracted from source; the module docstring lists none)

`exists_subseq_tendstoUniformlyOn_caratheodory`, `filippov_limit_realizable`, `filippov_trajectory_compactness`, `filippov_trajectory_compactness_univ`, `witness_filippov_chattering_fin1`, `witness_filippov_nonconvex_counterexample_fin1`

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Cesari 1983](https://doi.org/10.1007/978-1-4613-8165-5), *Optimization—Theory and Applications*; [Aubin & Cellina 1984](https://doi.org/10.1007/978-3-642-69512-4), *Differential Inclusions*; [Filippov 1962](https://doi.org/10.1137/0301006), *On Certain Questions in the Theory of Optimal Control*; [Smirnov 2001](https://doi.org/10.1090/gsm/041), *Introduction to the Theory of Differential Inclusions*


### Filippov Differential Inclusions, Convexification, and Existence

`PaperLib.Optimization.Control.FilippovInclusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FilippovInclusion.lean) · 57 public theorems · 7 definitions · 1,306 lines

Flags: 1 formalization caveat

Filippov sliding-mode regime classification, essential set-valued convexification of discontinuous vector fields, Filippov differential inclusion solutions and their equivalence with `ODE.IsDiffInclusionSolOn` / `ODE.IsDiffInclusionSol`, Peano/Filippov existence of solutions for bounded measurable discontinuous vector fields via radial hat mollification, Hahn-Banach separation, Arzelà-Ascoli compactness, and Rademacher differentiation, together with relay, planar sliding-mode, and sharpness witnesses.

**Main declarations**

- **Sec. 1**: `Optimization.FilippovRegime`, `Optimization.FilippovRegime.IsSliding`, `Optimization.filippovRegime`, `Optimization.filippovRegime_trichotomy`, `Optimization.filippovSlidingVec_mem_openSegment_of_isSliding`.
- **Sec. 2**: `Optimization.filippovConvexification`, `Optimization.convex_filippovConvexification`, `Optimization.isClosed_filippovConvexification`, `Optimization.isCompact_filippovConvexification_of_bdd`, `Optimization.nonempty_filippovConvexification_of_bdd`, `Optimization.filippovConvexification_congr_ae`, `Optimization.apply_mem_filippovConvexification_of_continuousAt`, `Optimization.filippovConvexification_eq_singleton_of_continuousAt`, `Optimization.filippovSlidingVec_mem_filippovConvexification`.
- **Sec. 3**: `Optimization.IsFilippovSolutionOn`, `Optimization.IsFilippovSolutionOn.isDiffInclusionSolOn`, `Optimization.isFilippovSolutionOn_of_isDiffInclusionSolOn`, `Optimization.isFilippovSolutionOn_Icc_iff_isDiffInclusionSolOn`, `Optimization.IsFilippovSolutionOn.isDiffInclusionSol`, `Optimization.isFilippovSolutionOn_Ici_iff_isDiffInclusionSol`.
- **Sec. 4**: `Optimization.filippovHatKernel`, `Optimization.filippovMollify`, `Optimization.exists_isFilippovSolutionOn_of_bounded_aestronglyMeasurable`, `Optimization.exists_isFilippovSolutionOn_of_bounded_measurable`.
- **Sec. 5**: `Optimization.witness_relay_filippovConvexification_and_no_classical`, `Optimization.witness_planarSliding_filippov`, `Optimization.sharpness_convexHull_essential`, `Optimization.sharpness_nullSet_exclusion_essential`, `Optimization.sharpness_boundedness_essential_blowup`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Aubin & Cellina 1984](https://doi.org/10.1007/978-3-642-69512-4), *Differential Inclusions*; [Smirnov 2001](https://doi.org/10.1090/gsm/041), *Introduction to the Theory of Differential Inclusions*; [Filippov 1962](https://doi.org/10.1137/0301006), *On Certain Questions in the Theory of Optimal Control*; [Cesari 1983](https://doi.org/10.1007/978-1-4613-8165-5), *Optimization—Theory and Applications*


### Optimal Control Trajectories, Pontryagin Maximum Principle, and Filippov Feedback Bridges

`PaperLib.Optimization.Control.FilippovPontryagin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FilippovPontryagin.lean) · 31 public theorems · 2 definitions · 895 lines

Continuous-time Carathéodory admissible controls and trajectories over control constraint sets `Ω : Set U`, dynamics `f : ℝ → E → U → E`, running Lagrangian cost `L : ℝ → E → U → ℝ`, and terminal cost `Φ : E → ℝ`, bridging `Dynamics.bolzaCost`, `Dynamics.pontryaginHamiltonian`, `Dynamics.minimizedHamiltonian`, `Dynamics.IsPiecewiseAdmissibleProcess`, Carathéodory existence/uniqueness and $L^1$-Grönwall stability, fixed-horizon and free-horizon Pontryagin maximum principles, Mangasarian and Arrow sufficiency via absolutely continuous inner-product integration by parts, control-affine trajectory compactness, and closed-loop Filippov differential inclusion bridges.

**Main declarations**

- **Sec. 1**: `Optimization.IsAdmissibleControl`, `Optimization.IsAdmissibleTrajectory`, `Dynamics.IsPiecewiseAdmissibleProcess.isAdmissibleTrajectory`.
- **Sec. 2**: `Optimization.existsUnique_caratheodoryTrajectory`, `Optimization.caratheodoryTrajectory_stability`.
- **Sec. 3**: `Optimization.pontryagin_maximum_principle_fixedHorizon_admissible`, `Optimization.pontryagin_maximum_principle_freeHorizon_admissible`.
- **Sec. 4**: `Optimization.bolzaCost_le_of_pontryagin_free_endpoint`, `Optimization.bolzaCost_le_of_arrow_free_endpoint`.
- **Sec. 5**: `Optimization.exists_subseq_tendstoUniformlyOn_controlAffine_admissible`.
- **Sec. 6**: `Optimization.IsAdmissibleTrajectory.isFilippovSolutionOn_feedback`, `Optimization.isAdmissibleTrajectory_feedback_of_isFilippovSolutionOn`, `Optimization.exists_isFilippovSolutionOn_feedback`.
- **Sec. 7**: `Optimization.witness_doubleIntegrator_admissibleTrajectory`, `Optimization.witness_linearQuadratic_arrow_optimal`, `Optimization.sharpness_nonLipschitz_nonUniqueness`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Cesari 1983](https://doi.org/10.1007/978-1-4613-8165-5), *Optimization—Theory and Applications*; [Filippov 1962](https://doi.org/10.1137/0301006), *On Certain Questions in the Theory of Optimal Control*; [Smirnov 2001](https://doi.org/10.1090/gsm/041), *Introduction to the Theory of Differential Inclusions*; [Seierstad & Sydsaeter 1977](https://doi.org/10.2307/2525753), *Sufficient Conditions in Optimal Control Theory*


### Finite-Horizon Continuous-Time LQR Optimality and Uniqueness

`PaperLib.Optimization.Control.FiniteHorizonLQR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FiniteHorizonLQR.lean) · 25 public theorems · 4 definitions · 708 lines

Finite-horizon continuous-time linear-quadratic regulator (LQR) admissibility, exact completion of squares along Differential Riccati Equation solutions, closed-loop Carathéodory optimal state-feedback synthesis, global optimality, and almost-everywhere control / pointwise state uniqueness over `ℝ` for arbitrary finite index types under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Finite-Horizon LQR Admissibility & Completion of Squares**: `Optimization.IsFiniteHorizonAdmissible`, `Optimization.IsFiniteHorizonAdmissible.of_hasDerivAt`, general symmetric DRE completion of squares `Optimization.IsFiniteHorizonAdmissible.intervalIntegral_lqrStageCost_eq_completion`, and finite-horizon DRE completion `Optimization.finiteHorizonLQRCost_eq_completion_of_squares`.
2. **Closed-Loop Optimal Synthesis & Uniqueness**: `Optimization.LQRProblem.finiteOptimalState`, `Optimization.LQRProblem.finiteOptimalControl`, `Optimization.LQRProblem.isFiniteHorizonAdmissible_finiteOptimal`, `Optimization.LQRProblem.finiteHorizonLQRCost_finiteOptimal`, `Optimization.LQRProblem.finiteHorizonLQRCost_finiteOptimal_le`, and `Optimization.LQRProblem.finiteHorizonLQRCost_eq_optimal_iff`.

**Main declarations**

- `Optimization.IsFiniteHorizonAdmissible`, `Optimization.isFiniteHorizonAdmissible_def`, `Optimization.isFiniteHorizonAdmissible_iff`, `Optimization.IsFiniteHorizonAdmissible.of_hasDerivAt`, `Optimization.IsFiniteHorizonAdmissible.intervalIntegrable_lqrStageCost`, `Optimization.IsFiniteHorizonAdmissible.intervalIntegrable_lqrStageCost_and_residual`, `Optimization.IsFiniteHorizonAdmissible.intervalIntegral_lqrStageCost_eq_completion`.
- `Optimization.finiteHorizonLQRCost_eq_completion_of_squares`, `Optimization.finiteHorizonLQRCost_ge_riccati_quad`.
- `Optimization.LQRProblem.finiteOptimalState`, `Optimization.LQRProblem.finiteOptimalControl`, `Optimization.LQRProblem.isFiniteHorizonAdmissible_finiteOptimal`, `Optimization.LQRProblem.finiteHorizonLQRCost_finiteOptimal`, `Optimization.LQRProblem.finiteHorizonLQRCost_finiteOptimal_le`, `Optimization.LQRProblem.finiteHorizonLQRCost_eq_optimal_iff`.

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Reid 1972](https://doi.org/10.1016/s0076-5392(08)x6067-9), *Riccati Differential Equations*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*


### Unified Asymmetric Barrier Transformations and Fixed-Time Dynamic Surface Control

`PaperLib.Optimization.Control.FixedTimeControl.BarrierTransform` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FixedTimeControl/BarrierTransform.lean) · 41 public theorems · 6 definitions · 834 lines

This module develops the analytical foundation for fixed-time safe tracking control under asymmetric time-varying state constraints $-h_1(t) < x(t) < h_2(t)$ as well as unconstrained regimes ($h_1 = h_2 \to +\infty$) in a single unified coordinate transformation, together with fixed-time dynamic surface control (FDSC) filter dissipation and adaptive gain nonnegativity.

**Main definitions**

- `PaperLib.Optimization.unifiedNTF`, `PaperLib.Optimization.unifiedNTFInv`, `PaperLib.Optimization.unifiedNTFEquiv`: unified asymmetric nonlinear transformation function $\xi = \frac{h_1 + h_2}{4} \ln \frac{h_1 + x}{h_2 - x}$, its hyperbolic-tangent inverse $x = \frac{h_2 - h_1}{2} + \frac{h_1 + h_2}{2} \tanh \frac{2\xi}{h_1 + h_2}$, and bundled equivalence `Set.Ioo (-h₁) h₂ ≃ ℝ`.
- `PaperLib.Optimization.unifiedNTFSensitivity`, `PaperLib.Optimization.unifiedNTFDrift`: non-autonomous ODE state sensitivity $\varphi = \frac{\partial \xi}{\partial x}$ and time-varying barrier drift $\psi$.
- `PaperLib.Optimization.fdscFilterRHS`: right-hand side of the fixed-time dynamic surface control (FDSC) filter with odd-symmetric real powers.

**Main results**

- `PaperLib.Optimization.unifiedNTF_strictMonoOn`, `PaperLib.Optimization.unifiedNTFInv_strictMono`, `PaperLib.Optimization.unifiedNTFInv_unifiedNTF`, `PaperLib.Optimization.unifiedNTF_unifiedNTFInv`: strict monotonicity, midpoint evaluation, and left/right inverse identities.
- `PaperLib.Optimization.tendsto_unifiedNTF_left`, `PaperLib.Optimization.tendsto_unifiedNTF_right`, `PaperLib.Optimization.tendsto_unifiedNTF_symmetric_atTop`: boundary blow-up limits as $x \to (-h_1)^+$ and $x \to h_2^-$ and unconstrained convergence $\xi \to x$ as $h_1 = h_2 = H \to +\infty$.
- `PaperLib.Optimization.unifiedNTFInv_mem_Ioo`, `PaperLib.Optimization.unifiedNTFInv_mem_Icc_margin`, `PaperLib.Optimization.mem_Icc_margin_of_abs_unifiedNTF_le`, `PaperLib.Optimization.mem_Icc_margin_of_mem_Ioo_of_abs_unifiedNTF_le`, `PaperLib.Optimization.mem_Ioo_of_abs_unifiedNTF_le`: safe-set containment $-h_1 < x < h_2$ with explicit exponential boundary margins from bounded transformed coordinates.
- `PaperLib.Optimization.unifiedNTFSensitivity_eq_cosh_sq`, `PaperLib.Optimization.one_le_unifiedNTFSensitivity`, `PaperLib.Optimization.unifiedNTFSensitivity_le_cosh_sq`, `PaperLib.Optimization.hasDerivWithinAt_unifiedNTF`, `PaperLib.Optimization.hasDerivAt_unifiedNTF`, `PaperLib.Optimization.hasDerivAt_unifiedNTFInv`, `PaperLib.Optimization.abs_unifiedNTFInv_sub_le`: sensitivity lower bound $\varphi \ge 1$, upper $\cosh^2$ bound, exact time-varying chain rule, and Mean-Value-Theorem tracking contraction.
- `PaperLib.Optimization.fdsc_lyapunov_deriv_le`, `PaperLib.Optimization.fdsc_lyapunov_deriv_le_of_eq`, `PaperLib.Optimization.nonneg_of_rightDeriv_nonneg_on_neg_Ico`, `PaperLib.Optimization.nonneg_of_rightDeriv_nonneg_on_neg`, `PaperLib.Optimization.exists_neg_of_neg_initial_rightDeriv_nonneg`: FDSC quadratic-plus-filter Lyapunov dissipation inequality, barrier-zero nonnegativity for right-differentiable adaptive parameter estimates, and initial-value sharpness.

**Sources**: [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Clarke, Ledyaev, Stern & Wolenski 1998](https://doi.org/10.1007/b97650), *Nonsmooth Analysis and Control Theory*; [Luo 2012](https://doi.org/10.1007/978-3-642-22461-4), *Discontinuous Dynamical Systems*; [Xu, Liang, Li & Hou 2022](https://doi.org/10.1016/j.amc.2022.127186), *Adaptive command filtered fixed-time control of nonlinear systems with input quantization*; [Parsegov, Polyakov & Shcherbakov 2013](https://doi.org/10.1134/s106456241301033x), *Nonlinear fixed-time control protocol for uniform allocation of agents on a segment*; [Bhat & Bernstein 2000](https://doi.org/10.1137/s0363012997321358), *Finite-Time Stability of Continuous Autonomous Systems*


### Practical Fixed-Time Stability and Differential Inequality Comparison

`PaperLib.Optimization.Control.FixedTimeControl.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FixedTimeControl/Comparison.lean) · 18 public theorems · 5 definitions · 663 lines

Continuous-time finite-time, fixed-time, and practical fixed-time stability predicates on real normed spaces, together with the differential-inequality comparison principle for `v' ≤ -k₁ * v ^ γ - k₂ * v ^ β + δ` (`k₁, k₂ > 0`, `0 < γ < 1 < β`, `0 < θ < 1`, `0 < δ`), Polyakov's exact `δ = 0` fixed-time extinction theorem, a uniform class-$\mathcal{K}_\infty$ Lyapunov criterion for practical fixed-time stability, and a sharpness counterexample showing the necessity of radial unboundedness and uniform decrescence across `δ > 0`.

**Main definitions**

- `PaperLib.ODE.IsFiniteTimeStable`, `PaperLib.ODE.IsFixedTimeStable`, `PaperLib.ODE.IsPracticallyFixedTimeStable`: continuous-time finite-time, fixed-time, and practical fixed-time stability predicates at `0`, with `_def` and `@[grind =]` (non-`@[simp]`) `_iff` characterizations.
- `PaperLib.ODE.practicalFixedTimeSettlingBound`: settling-time upper bound `(k₁ * (1 - θ) * (1 - γ))⁻¹ + (k₂ * (1 - θ) * (β - 1))⁻¹`.
- `PaperLib.ODE.practicalFixedTimeResidualBound`: residual ultimate bound `min ((δ / (k₁ * θ)) ^ γ⁻¹) ((δ / (k₂ * θ)) ^ β⁻¹)`.

**Main results**

- `PaperLib.ODE.IsFixedTimeStable.isPracticallyFixedTimeStable`: fixed-time stability implies practical fixed-time stability.
- `PaperLib.ODE.practicalFixedTimeSettlingBound_pos`, `PaperLib.ODE.practicalFixedTimeResidualBound_pos`: positivity of the settling-time and residual bounds.
- `PaperLib.ODE.neg_mul_rpow_add_le_of_practicalFixedTimeResidualBound_lt`: algebraic dissipation estimate absorbing `δ` above `PaperLib.ODE.practicalFixedTimeResidualBound`.
- `PaperLib.ODE.le_max_practicalFixedTimeResidualBound_of_deriv_le`, `PaperLib.ODE.le_practicalFixedTimeResidualBound_of_deriv_le`, `PaperLib.ODE.exists_settlingTime_practicalFixedTime_of_deriv_le`: forward invariance, global upper bound, and uniform fixed-time convergence to the residual set.
- `PaperLib.ODE.eq_zero_of_fixedTime_deriv_le`: exact Polyakov `δ = 0` fixed-time extinction.
- `PaperLib.ODE.isPracticallyFixedTimeStable_of_lyapunov`: uniform class-$\mathcal{K}_\infty$ Lyapunov criterion for `PaperLib.ODE.IsPracticallyFixedTimeStable`.
- `PaperLib.ODE.not_isPracticallyFixedTimeStable_without_radial_unboundedness`: counterexample on `ℝ` showing why radial unboundedness and uniform lower bounds across `δ > 0` are essential.

**Sources**: [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Luo 2012](https://doi.org/10.1007/978-3-642-22461-4), *Discontinuous Dynamical Systems*; [Aubin & Cellina 1984](https://doi.org/10.1007/978-3-642-69512-4), *Differential Inclusions*; [Bhat & Bernstein 2000](https://doi.org/10.1137/s0363012997321358), *Finite-Time Stability of Continuous Autonomous Systems*; [Parsegov, Polyakov & Shcherbakov 2013](https://doi.org/10.1134/s106456241301033x), *Nonlinear fixed-time control protocol for uniform allocation of agents on a segment*; [Cortés 2008](https://doi.org/10.1109/mcs.2008.919306), *Discontinuous dynamical systems*; [Xu, Liang, Li & Hou 2022](https://doi.org/10.1016/j.amc.2022.127186), *Adaptive command filtered fixed-time control of nonlinear systems with input quantization*


### Power Inequalities and Radial Basis Feature Bounds for Fixed-Time Control

`PaperLib.Optimization.Control.FixedTimeControl.PowerInequalities` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FixedTimeControl/PowerInequalities.lean) · 31 public theorems · 3 definitions · 521 lines

Elementary real-power difference bounds, mean-value integral inequalities, finite-sum `L^p` norm comparisons, odd-denominator signed powers, radial basis function (RBF) neural network kernel bounds, and sharpness witnesses:

1. **Power difference bounds**: `PaperLib.Real.abs_rpow_sub_ge_abs_rpow_sub` and `PaperLib.Real.rpow_sub_ge_rpow_sub` establishing `|x₂| ^ p - x₁ ^ p ≤ |x₁ - x₂| ^ p` and `x₂ ^ p - x₁ ^ p ≤ (x₁ - x₂) ^ p` for `0 < x₁`, `x₂ ≤ x₁`, and `1 < p`.
2. **Mean-value power integral inequality**: `PaperLib.Real.mul_sub_le_div_rpow_sub_nonneg` and `PaperLib.Real.mul_sub_le_div_rpow_sub` establishing `x₁ ^ p * (x₂ - x₁) ≤ (1 / (1 + p)) * (x₂ ^ (1 + p) - x₁ ^ (1 + p))` for `0 < p`, `0 ≤ x₁`, and `0 ≤ x₂` (or `0 < x₂`).
3. **Finite-sum power comparisons**: `PaperLib.Real.sum_abs_rpow_le` and `PaperLib.Fin.sum_abs_rpow_le` bounding `(∑ i ∈ s, |x i|) ^ p` by `max ((s.card : ℝ) ^ (p - 1)) 1 * ∑ i ∈ s, |x i| ^ p` for all `0 < p`.
4. **Odd-denominator signed power**: `PaperLib.Real.signedRpow`, `PaperLib.Real.signedRpow_def`, `@[simp]` evaluation lemmas (`PaperLib.Real.signedRpow_zero`, `PaperLib.Real.signedRpow_neg`, `PaperLib.Real.signedRpow_nonneg`, `PaperLib.Real.signedRpow_nonpos`), `PaperLib.Real.mul_signedRpow_eq_abs_rpow`, `PaperLib.Real.rpow_sub_ge_signedRpow_sub`, `PaperLib.Real.mul_sub_signedRpow_le`, `PaperLib.Real.sub_rpow_mul_signedRpow_le`, and `PaperLib.Real.mul_sub_abs_rpow_le`.
5. **RBF neural network feature bounds**: `PaperLib.Optimization.rbfKernel`, `PaperLib.Optimization.rbfFeatureVec`, `PaperLib.Optimization.rbfKernel_pos`, `PaperLib.Optimization.rbfKernel_le_one`, `PaperLib.Optimization.norm_rbfFeatureVec_le`, and `PaperLib.Optimization.abs_inner_rbfFeatureVec_add_le`.
6. **Sharpness results**: positive and negative witnesses demonstrating sharpness of `1 < p` in `PaperLib.Real.rpow_sub_ge_rpow_sub`, `0 ≤ x₁` in `PaperLib.Real.mul_sub_le_div_rpow_sub`, and `max ((s.card : ℝ) ^ (p - 1)) 1` in `PaperLib.Real.sum_abs_rpow_le`.

**Main definitions**

- `PaperLib.Real.signedRpow`: odd-denominator signed power `x ↦ sign(x) * |x| ^ (m / n)`.
- `PaperLib.Optimization.rbfKernel`: Gaussian radial basis function kernel.
- `PaperLib.Optimization.rbfFeatureVec`: Gaussian RBF neural network feature vector in `EuclideanSpace ℝ (Fin N)`.

**Main results**

- `PaperLib.Real.abs_rpow_sub_ge_abs_rpow_sub`, `PaperLib.Real.rpow_sub_ge_rpow_sub`.
- `PaperLib.Real.mul_sub_le_div_rpow_sub_nonneg`, `PaperLib.Real.mul_sub_le_div_rpow_sub`.
- `PaperLib.Real.sum_abs_rpow_le`, `PaperLib.Fin.sum_abs_rpow_le`.
- `PaperLib.Real.signedRpow_def`, `PaperLib.Real.signedRpow_zero`, `PaperLib.Real.signedRpow_neg`, `PaperLib.Real.signedRpow_nonneg`, `PaperLib.Real.signedRpow_nonpos`, `PaperLib.Real.mul_signedRpow_eq_abs_rpow`, `PaperLib.Real.rpow_sub_ge_signedRpow_sub`, `PaperLib.Real.mul_sub_signedRpow_le`, `PaperLib.Real.sub_rpow_mul_signedRpow_le`, `PaperLib.Real.mul_sub_abs_rpow_le`.
- `PaperLib.Optimization.rbfKernel_def`, `PaperLib.Optimization.rbfKernel_pos`, `PaperLib.Optimization.rbfKernel_le_one`, `PaperLib.Optimization.rbfFeatureVec_def`, `PaperLib.Optimization.rbfFeatureVec_apply`, `PaperLib.Optimization.norm_rbfFeatureVec_le`, `PaperLib.Optimization.abs_inner_rbfFeatureVec_add_le`.
- `PaperLib.Real.rpow_sub_ge_rpow_sub_sharp_pos`, `PaperLib.Real.rpow_sub_ge_rpow_sub_sharp_neg`, `PaperLib.Real.mul_sub_le_div_rpow_sub_sharp_pos`, `PaperLib.Real.mul_sub_le_div_rpow_sub_sharp_neg`, `PaperLib.Real.sum_abs_rpow_le_sharp_pos_gt_one`, `PaperLib.Real.sum_abs_rpow_le_sharp_pos_lt_one`, `PaperLib.Real.sum_abs_rpow_le_sharp_neg_one`, `PaperLib.Real.sum_abs_rpow_le_sharp_neg_card_rpow`.

**Sources**: [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Clarke, Ledyaev, Stern & Wolenski 1998](https://doi.org/10.1007/b97650), *Nonsmooth Analysis and Control Theory*; [Luo 2012](https://doi.org/10.1007/978-3-642-22461-4), *Discontinuous Dynamical Systems*; [Bhat & Bernstein 2000](https://doi.org/10.1137/s0363012997321358), *Finite-Time Stability of Continuous Autonomous Systems*; [Parsegov, Polyakov & Shcherbakov 2013](https://doi.org/10.1134/s106456241301033x), *Nonlinear fixed-time control protocol for uniform allocation of agents on a segment*; [Xu, Liang, Li & Hou 2022](https://doi.org/10.1016/j.amc.2022.127186), *Adaptive command filtered fixed-time control of nonlinear systems with input quantization*


### Frequency-Domain SISO Output-to-Output Gain and Plancherel $H_\infty$ Bridge

`PaperLib.Optimization.Control.FrequencyOutputGain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FrequencyOutputGain.lean) · 6 public theorems · 0 definitions · 840 lines

This module bridges continuous-time $\mathcal{L}_2[0, \infty)$ output-to-output gains over $\mathcal{L}_{2e}[0, \infty)$ inputs (`PaperLib.Optimization.Control.CausalOutputGain`) with single-input single-output (SISO) rational transfer functions (`PaperLib.Optimization.Control.TransferFunction`) via controller-canonical companion impulse-response convolution (`PaperLib.Optimization.Control.CompanionRealization`) and Plancherel's theorem on $L^1(\mathbb{R}, \mathbb{C}) \cap L^2(\mathbb{R}, \mathbb{C})$.

**Main declarations**

- **Plancherel $H_\infty$ upper bound and exact output-to-output gain identity (`namespace Dynamics`)**: `Dynamics.iSup_numerRatioSq_lt_top`, `Dynamics.sisoOutputToOutputGain_le_iSup_numerRatioSq`, `Dynamics.sisoOutputToOutputGain_lt_top`, `Dynamics.sisoOutputToOutputGain_eq_iSup_numerRatioSq`, `Dynamics.sisoOutputToOutputGain_eq_iSup_numerRatioSq_of_isHurwitzStable`.
- **Non-vacuity and sharpness witnesses (under standard Lean axioms)**: `Dynamics.fin2_companion_sisoOutputToOutputGain_witnesses`.

**Sources**: [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; Rudin 1991, *Functional analysis*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*; [Anderson 1967](https://doi.org/10.1137/0305011), *A System Theory Criterion for Positive Real Matrices*


### Imaginary-Axis SISO Frequency Response and Uniform Frequency Margins

`PaperLib.Optimization.Control.FrequencyResponse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FrequencyResponse.lean) · 10 public theorems · 1 definitions · 343 lines

This module develops the imaginary-axis SISO frequency response `Matrix.sisoFreqResp` for real state-space triples `(A, B, C)` and proves uniform strict frequency-domain margin and Hurwitz perturbation lemmas:

1. **Imaginary-axis SISO frequency response**: `Matrix.sisoFreqResp`, `Matrix.sisoFreqResp_def`, bridge `Matrix.sisoFreqResp_eq_sisoTransferFun` to `Matrix.sisoTransferFun`, and Hermitian conjugate symmetry `Matrix.sisoFreqResp_neg_eq_star` / `Matrix.re_sisoFreqResp_neg`.
2. **Continuity, high-frequency decay, and uniform frequency margin**: continuity along `jℝ` for Hurwitz-stable `A` (`Matrix.continuous_sisoFreqResp_of_isHurwitzStable`), cobounded and imaginary-axis decay to `0` (`Matrix.tendsto_sisoFreqResp_atTop_zero`, `Matrix.tendsto_sisoFreqResp_atBot_zero`), uniform strict upper bound `Matrix.exists_lt_of_isHurwitzStable_forall_re_lt`, and Hurwitz spectral-shift preservation `Matrix.exists_pos_hurwitz_add_smul_and_re_lt`.

**Main declarations**

- `Matrix.sisoFreqResp`, `Matrix.sisoFreqResp_def`, `Matrix.sisoFreqResp_eq_sisoTransferFun`, `Matrix.sisoFreqResp_neg_eq_star`, `Matrix.re_sisoFreqResp_neg`.
- `Matrix.continuous_sisoFreqResp_of_isHurwitzStable`, `Matrix.tendsto_sisoFreqResp_atTop_zero`, `Matrix.tendsto_sisoFreqResp_atBot_zero`, `Matrix.exists_lt_of_isHurwitzStable_forall_re_lt`, `Matrix.exists_pos_hurwitz_add_smul_and_re_lt`.

**Sources**: [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Anderson 1967](https://doi.org/10.1137/0305011), *A System Theory Criterion for Positive Real Matrices*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*


### Block Hankel Subspaces, Persistency of Excitation, and Willems' Fundamental Lemma

`PaperLib.Optimization.Control.FundamentalLemma` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/FundamentalLemma.lean) · 53 public theorems · 16 definitions · 1,440 lines

This module develops behavioral controllability, block Hankel trajectory subspaces, persistency of excitation, the Markovsky–Dörfler generalized fundamental lemma, the Nerode shift state-space realization of causal input–output partitions, and Willems' Fundamental Lemma for one-sided complete linear time-invariant behaviors (`LTIBehavior`):

1. **Controllability, block Hankel matrices, and Generalized Fundamental Lemma**: behavioral concatenation controllability `LTIBehavior.IsControllable`, `hankelMatrix`, `hankelMatrixFlat`, `hankelRange`, `IsPersistentlyExciting`, excitation horizon bounds `mul_le_of_isPersistentlyExciting` and `le_of_isPersistentlyExciting`, shift-invariance inclusion `LTIBehavior.hankelRange_le_restricted`, and `LTIBehavior.restricted_eq_hankelRange_iff`.
2. **State–input spanning, Nerode shift realization, and Willems' Fundamental Lemma**: `exists_hankel_weights_state_input`, input–output block-splitting utilities (`joinVec`, `fstVec`, `sndVec`, `joinSignal`, `joinTraj`, `causalConv`), `LTIBehavior.zeroInputSubmodule`, `LTIBehavior.IsInputOutputPartition`, Nerode shift realization structure identities (`LTIBehavior.inputDim_eq_of_isInputOutputPartition`, `LTIBehavior.order_eq_finrank_zeroInputSubmodule`, `LTIBehavior.lag_le_order_of_isInputOutputPartition`), and Willems' Fundamental Lemma `LTIBehavior.restricted_eq_hankelRange_of_isPersistentlyExciting` with rank corollary `LTIBehavior.rank_hankelMatrix_eq_of_isPersistentlyExciting`.
3. **Concrete first-order SISO system and excitation sharpness**: `sisoFirstOrderBehavior`, causal input–output partition, complexity `(1, 1, 1)`, exact controllability characterization `b ≠ 0`, impulse Fundamental Lemma witness, and zero-input non-spanning sharpness witness.

**Main declarations**

- `PaperLib.BehavioralControl.LTIBehavior.IsControllable`, `PaperLib.BehavioralControl.hankelMatrix`, `PaperLib.BehavioralControl.hankelMatrixFlat`, `PaperLib.BehavioralControl.hankelRange`, `PaperLib.BehavioralControl.IsPersistentlyExciting`, `PaperLib.BehavioralControl.le_of_isPersistentlyExciting`, `PaperLib.BehavioralControl.LTIBehavior.hankelRange_le_restricted`, `PaperLib.BehavioralControl.LTIBehavior.restricted_eq_hankelRange_iff`
- `PaperLib.BehavioralControl.exists_hankel_weights_state_input`, `PaperLib.BehavioralControl.LTIBehavior.zeroInputSubmodule`, `PaperLib.BehavioralControl.LTIBehavior.IsInputOutputPartition`, `PaperLib.BehavioralControl.LTIBehavior.inputDim_eq_of_isInputOutputPartition`, `PaperLib.BehavioralControl.LTIBehavior.order_eq_finrank_zeroInputSubmodule`, `PaperLib.BehavioralControl.LTIBehavior.lag_le_order_of_isInputOutputPartition`, `PaperLib.BehavioralControl.LTIBehavior.restricted_eq_hankelRange_of_isPersistentlyExciting`, `PaperLib.BehavioralControl.LTIBehavior.rank_hankelMatrix_eq_of_isPersistentlyExciting`
- `PaperLib.BehavioralControl.sisoFirstOrderBehavior`, `PaperLib.BehavioralControl.isInputOutputPartition_sisoFirstOrderBehavior`, `PaperLib.BehavioralControl.complexity_sisoFirstOrderBehavior`, `PaperLib.BehavioralControl.isControllable_sisoFirstOrderBehavior_iff`

**Sources**: [Van Overschee & De Moor 1996](https://doi.org/10.1007/978-1-4613-0465-4), *Subspace Identification for Linear Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Willems, Rapisarda, Markovsky & De Moor 2005](https://doi.org/10.1016/j.sysconle.2004.09.003), *A note on persistency of excitation*; [van Waarde, De Persis, Camlibel & Tesi 2020](https://doi.org/10.1109/lcsys.2020.2986991), *Willems’ Fundamental Lemma for State-Space Systems and Its Extension to Multiple Datasets*; [Markovsky & Dorfler 2022](https://doi.org/10.1109/tac.2022.3209954), *Identifiability in the Behavioral Setting*


### Convergence and Error Estimates for Spectral Galerkin Optimal Control

`PaperLib.Optimization.Control.Galerkin.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Galerkin/Convergence.lean) · 19 public theorems · 4 definitions · 1,298 lines

This module establishes the mild-solution theory, Grönwall state error estimates, uniform-in-control tail vanishing, uniform-in-control state convergence, optimal value convergence, and optimal control error estimates for spectral Galerkin approximations of semilinear Hilbert-space optimal control problems, following Chekroun, Kröner, and Liu:

1. **Admissible controls, mild solutions, and cost functionals**: `OptimalControl.IsBoundedAdmissibleControl`, `OptimalControl.IsAbstractMildSolution`, `OptimalControl.IsGalerkinMildSolution`, `OptimalControl.abstractControlCost`, and ODE-to-mild equivalence `OptimalControl.isGalerkinMildSolution_of_hasDerivAt`.
2. **Grönwall Galerkin state error estimates**: projected state error bound `OptimalControl.norm_galerkin_sub_proj_le` and $L^1$-to-$L^2$ state error bound `OptimalControl.integral_norm_galerkin_sub_le`.
3. **Uniform tail vanishing and uniform-in-control state convergence**: pointwise tail bound `OptimalControl.norm_galerkinProjPerp_mildSolution_le`, uniform-in-control tail vanishing `OptimalControl.tendsto_sup_norm_galerkinProjPerp_mildSolution`, and uniform-in-control Galerkin state convergence `OptimalControl.tendsto_sup_norm_galerkin_sub_mildSolution`.
4. **Optimal control cost and control error estimates**: cost perturbation estimate `OptimalControl.abs_abstractControlCost_sub_galerkin_le`, local-growth optimal control error estimate `OptimalControl.galerkin_optimalControl_error_estimate`, unconditional optimal value convergence `OptimalControl.tendsto_galerkin_optimalValue`, and optimal control convergence `OptimalControl.tendsto_galerkin_optimalControl`.
5. **Infinite-dimensional $\ell^2(\mathbb{N})$ non-vacuity witness**: `OptimalControl.witness_galerkinApproximation_lpTwo`, instantiating the framework on the dissipative diagonal multiplication semigroup with multiplier `k ↦ k + 1` on `lp (fun _ : ℕ ↦ ℝ) 2` and a genuinely infinite-dimensional initial datum `y₀ k = (1 / 2) ^ k` whose complementary projections `galerkinProjPerp e N y₀` are nonzero for every `N`.

**Main declarations**

- `OptimalControl.IsBoundedAdmissibleControl`, `OptimalControl.IsAbstractMildSolution`, `OptimalControl.IsGalerkinMildSolution`, `OptimalControl.abstractControlCost`.
- `OptimalControl.isGalerkinMildSolution_of_hasDerivAt`.
- `OptimalControl.norm_galerkin_sub_proj_le`, `OptimalControl.integral_norm_galerkin_sub_le`.
- `OptimalControl.norm_galerkinProjPerp_mildSolution_le`, `OptimalControl.tendsto_sup_norm_galerkinProjPerp_mildSolution`, `OptimalControl.tendsto_sup_norm_galerkin_sub_mildSolution`.
- `OptimalControl.abs_abstractControlCost_sub_galerkin_le`, `OptimalControl.galerkin_optimalControl_error_estimate`, `OptimalControl.tendsto_galerkin_optimalValue`, `OptimalControl.tendsto_galerkin_optimalControl`.
- `OptimalControl.witness_galerkinApproximation_lpTwo`.

**Literature-linked results**

- *theorem, close match* — Proves uniform-in-control tail vanishing and Galerkin mild-solution convergence, optimal value convergence, and quantitative error estimates for approximate optimal controls. (7 declarations; Chekroun, Kröner & Liu 2017; Lasiecka & Triggiani 2000; Pazy 1983)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Lasiecka & Triggiani 2000](https://doi.org/10.1017/cbo9781107340848), *Control Theory for Partial Differential Equations*; [Bensoussan, Da Prato, Delfour & Mitter 2007](https://doi.org/10.1007/978-0-8176-4581-6), *Representation and Control of Infinite Dimensional Systems*; [Chekroun, Kröner & Liu 2017](https://arxiv.org/abs/1704.00427), *Galerkin approximations of nonlinear optimal control problems in Hilbert spaces*


### Spectral Projections and Galerkin Semigroup Operators

`PaperLib.Optimization.Control.Galerkin.SpectralProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Galerkin/SpectralProjection.lean) · 51 public theorems · 8 definitions · 690 lines

This module develops the functional-analytic foundations for eigenmode spectral Galerkin approximations of abstract evolution equations on real Hilbert spaces, following Chekroun, Kröner, and Liu:

1. **Ball-Lipschitz regularity**: `OptimalControl.IsBallLipschitzOn` and `OptimalControl.IsBallLipschitz` for mappings that are Lipschitz on every closed ball centered at the origin.
2. **Spectral Galerkin subspaces, projections, and truncated flows**: finite-dimensional eigenmode subspaces `OptimalControl.galerkinSubspace`, explicit orthogonal projections `OptimalControl.galerkinProj` and `OptimalControl.galerkinProjPerp`, truncated generators `OptimalControl.galerkinGen`, truncated semigroup flows `OptimalControl.galerkinFlow`, and full approximating semigroup operators `OptimalControl.galerkinSemigroupOp`, together with identification with `Submodule.starProjection`, Parseval identities, strong convergence, and uniform exponential stability bounds.
3. **Spectral semigroup identities and generator consistency**: eigenmode action `OptimalControl.realOperator_eigenvec`, projection commutation `OptimalControl.galerkinProj_comp_realOperator`, `OptimalControl.realOperator_comp_galerkinProj`, and `OptimalControl.galerkinProjPerp_comp_realOperator`, high-mode exponential tail contraction `OptimalControl.norm_galerkinProjPerp_realOperator_le`, and strong generator consistency `OptimalControl.tendsto_galerkinGen_of_mem_domain`.

**Main declarations**

- `OptimalControl.IsBallLipschitzOn`, `OptimalControl.IsBallLipschitz`, `OptimalControl.IsBallLipschitz.exists_const`, `OptimalControl.IsBallLipschitzOn.mono_radius`.
- `OptimalControl.galerkinSubspace`, `OptimalControl.galerkinProj`, `OptimalControl.galerkinProjPerp`, `OptimalControl.galerkinGen`, `OptimalControl.galerkinFlow`, `OptimalControl.galerkinSemigroupOp`.
- `OptimalControl.galerkinProj_eq_starProjection`, `OptimalControl.norm_galerkinProj_sq`, `OptimalControl.norm_sq_eq_norm_galerkinProj_sq_add_perp`, `OptimalControl.norm_galerkinProj_le_one`, `OptimalControl.norm_galerkinProjPerp_le_one`, `OptimalControl.norm_galerkinProjPerp_sq_eq_tsum`, `OptimalControl.tendsto_galerkinProj`, `OptimalControl.tendsto_galerkinProjPerp`, `OptimalControl.hasDerivAt_galerkinFlow`, `OptimalControl.norm_galerkinFlow_le`, `OptimalControl.norm_galerkinSemigroupOp_le`.
- `OptimalControl.realOperator_eigenvec`, `OptimalControl.inner_eigenvec_realOperator`, `OptimalControl.galerkinProj_comp_realOperator`, `OptimalControl.realOperator_comp_galerkinProj`, `OptimalControl.galerkinProjPerp_comp_realOperator`, `OptimalControl.norm_galerkinProjPerp_realOperator_le`, `OptimalControl.tendsto_galerkinGen_of_mem_domain`.

**Literature-linked results**

- *theorem, close match* — Proves differentiability and uniform norm bounds for Galerkin semigroup operators, commutation with eigenmode projections, and strong convergence of truncated generators. (5 declarations; Chekroun, Kröner & Liu 2017; Pazy 1983; Engel & Nagel 2000)

**Sources**: [Pazy 1983](https://doi.org/10.1007/978-1-4612-5561-1), *Semigroups of Linear Operators and Applications to Partial Differential Equations*; [Engel & Nagel 2000](https://doi.org/10.1007/b97696), *One-Parameter Semigroups for Linear Evolution Equations*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Chekroun, Kröner & Liu 2017](https://arxiv.org/abs/1704.00427), *Galerkin approximations of nonlinear optimal control problems in Hilbert spaces*


### Optimality of Linear Causal Policies for Time-Varying Gaussian LQG Control

`PaperLib.Optimization.Control.GaussianLQGOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/GaussianLQGOptimality.lean) · 4 public theorems · 6 definitions · 573 lines

Building on `PaperLib.Optimization.Control.GaussianLQGSeparation`, we synthesize the optimal purified-output causal feedback gain via a finite Neumann series for the strictly block lower-triangular feedback loop and prove that the resulting linear causal output-feedback policy globally minimizes the extended Lebesgue expected quadratic cost over ALL Borel-measurable causal output-feedback policies under arbitrary positive semidefinite Gaussian covariances.

**Main declarations**

- `Optimization.LinearOutputGain.measurable_toPolicy`.
- `Optimization.gaussianLQGPurifiedOptimalGain`, `Optimization.gaussianLQGPurifiedOptimalGain_mem_causalGainSet`.
- `Optimization.exists_linearOutputGain_isMin_expectedQuadraticCostENNReal`, `Optimization.exists_gaussianLQG_optimality_fin_one_witness`.

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Wonham 1968](https://doi.org/10.1137/0306023), *On the Separation Theorem of Stochastic Control*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Orthogonal Kalman Estimation and Separation Principle for Time-Varying Gaussian LQG

`PaperLib.Optimization.Control.GaussianLQGSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/GaussianLQGSeparation.lean) · 10 public theorems · 10 definitions · 1,404 lines

Elementary, axiom-free formalization of pathwise disturbed LQR completion of squares, orthogonal $L^2$ Kalman state estimation over arbitrary positive semidefinite (possibly singular) disturbance covariances, and the stochastic separation decomposition of expected finite-horizon quadratic cost.

**Main declarations**

- `Optimization.lqgRiccatiMatrix`, `Optimization.lqgStateFeedbackGain`, `Optimization.lqgControlHessian`, `Optimization.posDef_lqgControlHessian`.
- `Optimization.tvStateRollout_eq_ctrl_add_noise`, `Optimization.tvStateRollout_noise_eq_batch`, `Optimization.tvStateRollout_ctrl_eq_batch`, `Optimization.lqgNoiseState`, `Optimization.lqgNoiseState_def`, `Optimization.lqgNoiseObs`, `Optimization.lqgNoiseObs_def`, `Optimization.lqgNoiseObsPrefix`, `Optimization.lqgNoiseObsPrefix_apply`.
- `Optimization.exists_kalmanEstimator_of_gaussian`, `Optimization.lqgBaselineCost`, `Optimization.expectedQuadraticCost_eq_baseline_add_feedback`, `Optimization.exists_gaussianLQG_separation_fin_one_witness`.

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Wonham 1968](https://doi.org/10.1137/0306023), *On the Separation Theorem of Stochastic Control*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*


### Continuity and First-Order Variation of Minimum Geodesic Energy

`PaperLib.Optimization.Control.GeodesicEnergyVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/GeodesicEnergyVariation.lean) · 7 public theorems · 2 definitions · 642 lines

Coordinate Jacobian matrices, total directional matrix derivatives (including the inverse-metric formula), continuity of the minimum geodesic energy value function along continuous curves in a time-varying smooth uniformly bounded metric, and first-order Euler comparison-curve upper-right Dini slope bounds under standard Lean axioms.

**Main declarations**

- **Coordinate Jacobians and directional matrix derivatives**: `Dynamics.coordJacobian`, `Dynamics.coordJacobian_def`, `Dynamics.coordJacobian_mulVec_ofLp`, `Dynamics.matrixTotalDeriv`, `Dynamics.matrixTotalDeriv_def`, `Dynamics.matrixTotalDeriv_inv`, `Dynamics.continuousOn_matrixTotalDeriv_comp`.
- **Continuity and first-order variation of minimum geodesic energy**: `Dynamics.continuousOn_minGeodesicEnergy`, `Dynamics.eventually_slope_minGeodesicEnergy_lt`.

**Sources**: [Bellaïche & Risler 1996](https://doi.org/10.1007/978-3-0348-9210-0), *Sub-Riemannian Geometry*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Manchester & Slotine 2017](https://doi.org/10.1109/tac.2017.2668380), *Control Contraction Metrics: Convex and Intrinsic Criteria for Nonlinear Feedback Design*; [Lohmiller & Slotine 1998](https://doi.org/10.1016/s0005-1098(98)00019-3), *On Contraction Analysis for Non-linear Systems*


### Globally Projected Dynamical Systems and Fukushima–Gao Lyapunov Theory

`PaperLib.Optimization.Control.GlobalProjectedFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/GlobalProjectedFlow.lean) · 53 public theorems · 8 definitions · 1,251 lines

Globally projected dynamical systems $\dot{x} = \beta(P_K(x - \alpha F(x)) - x)$ for Stampacchia variational inequalities $\mathrm{VI}(K, F)$ on a nonempty complete convex subset $K$ of a real inner product space $E$:

1. **Squared-distance envelope (`PaperLib.Optimization.halfDistSq`)**: nonnegativity, zero-locus equivalence $d_K(x) = 0 \iff x \in K$, two-sided quadratic sandwich, and exact Fréchet derivative / gradient.
2. **Globally projected field (`PaperLib.Optimization.globalProjField`)**: variational-inequality rest-point equivalence, global and domain-restricted Lipschitz continuity, and Xia–Wang exponential set approach and positive invariance on $[0, T]$, $[0, T)$, and $[0, \infty)$.
3. **Fukushima–Gao smooth Lyapunov theory (`PaperLib.Optimization.fukushimaLyapunov`)**: Gao projection step inequality, envelope decomposition, quadratic lower and Lipschitz upper bounds on $K$, exact Fréchet derivative, unconditional-step-size ($\forall \alpha, \beta > 0$) smooth monotone Lyapunov stability, and smooth strongly monotone global exponential decay.
4. **Gao non-smooth radial contraction**: pointwise radial inequality on $K$ without differentiability of $F$, and sharp `/ 4` and `/ 8` trajectory exponential decay bounds.
5. **Planar witnesses (`EuclideanSpace ℝ (Fin 2)`)**: active-boundary witness `PaperLib.Optimization.activeBoundaryField` ($z^* = (0, 1)$, $F(z^*) \neq 0$) and step-size sharpness witness `PaperLib.Optimization.largeSkewField` ($\alpha = 1 > 4\nu / L^2 = 4 / 101$).

**Main declarations**

- `PaperLib.Optimization.halfDistSq`, `PaperLib.Optimization.halfDistSq_def`, `PaperLib.Optimization.halfDistSq_nonneg`, `PaperLib.Optimization.halfDistSq_le_half_norm_sub_sq`, `PaperLib.Optimization.halfDistSq_eq_zero_iff`, `PaperLib.Optimization.halfDistSq_of_mem`, `PaperLib.Optimization.abs_halfDistSq_sub_inner_le`, `PaperLib.Optimization.hasFDerivAt_halfDistSq`, `PaperLib.Optimization.differentiable_halfDistSq`, `PaperLib.Optimization.hasGradientAt_halfDistSq`.
- `PaperLib.Optimization.globalProjField`, `PaperLib.Optimization.globalProjField_def`, `PaperLib.Optimization.globalProjField_zero_beta`, `PaperLib.Optimization.globalProjField_eq_zero_iff_isVariationalInequalitySol`, `PaperLib.Optimization.lipschitzOnWith_globalProjField`, `PaperLib.Optimization.lipschitzWith_globalProjField`, `PaperLib.Optimization.continuousOn_globalProjField`, `PaperLib.Optimization.continuous_globalProjField`, `PaperLib.Optimization.norm_sub_hilbertProjection_le_exp_Icc`, `PaperLib.Optimization.mem_of_globalProjField_Icc`, `PaperLib.Optimization.norm_sub_hilbertProjection_le_exp_Ico`, `PaperLib.Optimization.mem_of_globalProjField_Ico`, `PaperLib.Optimization.norm_sub_hilbertProjection_le_exp_of_globalProjField`, `PaperLib.Optimization.mem_of_globalProjField`.
- `PaperLib.Optimization.inner_sub_hilbertProjection_step_ge`, `PaperLib.Optimization.fukushimaLyapunov`, `PaperLib.Optimization.fukushimaLyapunov_def`, `PaperLib.Optimization.fukushimaLyapunov_self_of_isVariationalInequalitySol`, `PaperLib.Optimization.fukushimaLyapunov_eq_sub_halfDistSq`, `PaperLib.Optimization.norm_sub_sq_le_fukushimaLyapunov`, `PaperLib.Optimization.half_norm_sub_sq_le_fukushimaLyapunov`, `PaperLib.Optimization.fukushimaLyapunov_nonneg`, `PaperLib.Optimization.fukushimaLyapunov_le_of_norm_sub_le`, `PaperLib.Optimization.fukushimaLyapunov_le_of_lipschitzOn`, `PaperLib.Optimization.hasFDerivAt_fukushimaLyapunov`, `PaperLib.Optimization.fukushimaLyapunov_le_of_monotone`, `PaperLib.Optimization.lyapunovStable_globalProjField_of_monotone`, `PaperLib.Optimization.fukushimaLyapunov_le_exp_of_stronglyMonotone`, `PaperLib.Optimization.norm_sub_le_exp_of_stronglyMonotone_eq_zero`.
- `PaperLib.Optimization.inner_sub_hilbertProjection_radial_ge`, `PaperLib.Optimization.norm_sub_le_exp_Icc_of_globalProjField_stronglyMonotone`, `PaperLib.Optimization.norm_sub_le_exp_of_globalProjField_stronglyMonotone`, `PaperLib.Optimization.norm_sub_le_exp_div_eight_of_globalProjField_stronglyMonotone`.
- `PaperLib.Optimization.activeBoundaryField`, `PaperLib.Optimization.activeBoundaryFDeriv`, `PaperLib.Optimization.isStronglyMonotoneOperatorOn_activeBoundaryField`, `PaperLib.Optimization.lipschitzWith_activeBoundaryField`, `PaperLib.Optimization.hasFDerivAt_activeBoundaryField`, `PaperLib.Optimization.isVariationalInequalitySol_euclidNonnegOrthant_activeBoundaryField_iff`, `PaperLib.Optimization.largeSkewField`, `PaperLib.Optimization.largeSkewFDeriv`, `PaperLib.Optimization.isStronglyMonotoneOperatorOn_largeSkewField`, `PaperLib.Optimization.norm_largeSkewField_sub_eq`, `PaperLib.Optimization.isVariationalInequalitySol_euclidNonnegOrthant_largeSkewField_iff`.

**Sources**: [Fukushima 1992](https://doi.org/10.1007/bf01585696), *Equivalent differentiable optimization problems and descent methods for asymmetric variational inequality problems*; [Dupuis & Nagurney 1993](https://doi.org/10.1007/bf02073589), *Dynamical systems and variational inequalities*; [Nagurney & Zhang 1996](https://doi.org/10.1007/978-1-4615-2301-7), *Projected Dynamical Systems and Variational Inequalities with Applications*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Continuous-Time Hamilton–Jacobi–Bellman Verification, Envelope Duality, and Penalizers

`PaperLib.Optimization.Control.HJBVerification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HJBVerification.lean) · 57 public theorems · 12 definitions · 978 lines

Flags: 4 formalization caveats

Reusable continuous-time finite-horizon Hamilton–Jacobi–Bellman (HJB) verification theory, Hamiltonian–Lagrangian envelope duality, HJB PDE residual penalizers, and distributional initial-state optimal control over a real Hilbert space `H` and control type `U` with `Ω : Set U`.

**Main declarations**

- **Sec. 1**: `hjbHamiltonian`, `IsHJBMaximizer`, `hjbHamiltonian_eq_of_isHJBMaximizer`, `neg_inner_sub_le_hjbHamiltonian`, `hjbHamiltonian_eq_neg_pontryaginHamiltonian`, `hasGradientAt_hjbHamiltonian_costate`, `lagrangian_eq_inner_gradCostate_sub_hjbHamiltonian`, `lagrangian_eq_inner_gradCostate_sub_hjbHamiltonian_of_danskin`.
- **Sec. 2**: `hjbResidual`, `IsClassicalHJBSolution`, `IsClassicalHJBSolution.of_contDiffOn`, `hasDerivAt_comp_spaceTime`, `hjb_verification_le_bolzaCost`, `hjb_verification_eq_bolzaCost`, `hjb_verification_isOptimal`, `hjb_valueFunction_eq`, `hjb_subtrajectory_cost_eq`, `hjb_shock_reinit_optimal`.
- **Sec. 3**: `hjbTimePenalty`, `hjbFinalPenalty`, `hjbGradPenalty`, `hjbPenalizedCost`, `hjbTimePenalty_nonneg`, `hjbFinalPenalty_nonneg`, `hjbGradPenalty_nonneg`, `bolzaCost_le_hjbPenalizedCost`, `hjbTimePenalty_eq_zero_of_isClassicalHJBSolution`, `hjbFinalPenalty_eq_zero_of_isClassicalHJBSolution`, `hjbGradPenalty_eq_zero_of_isClassicalHJBSolution`, `hjbPenalizedCost_eq_bolzaCost_of_isClassicalHJBSolution`, `hjb_penalized_verification_isOptimal`, `hjbPenalizedCost_eq_ode_form`.
- **Sec. 4**: `expectedBolzaCost`, `expectedBolzaCost_le_of_ae_le`, `expectedBolzaCost_eq_iff_ae_eq_of_ae_le`.
- **Sec. 5**: `quadHJBValue`, `quadHJBState`, `quadHJBControl`, `quadHJB_hamiltonian_and_lagrangian_witness`, `isClassicalHJBSolution_quadHJBValue`, `quadHJB_optimal_and_strict_witness`, `quadHJB_zero_penalties_witness`, `quadHJB_zero_value_penalty_sharpness_witness`.

**Sources**: [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Cannarsa & Sinestrari 2004](https://doi.org/10.1007/b138356), *Semiconcave Functions, Hamilton-Jacobi Equations, and Optimal Control*


### Finite-Horizon Bolza Optimal Control and Dynamic Programming

`PaperLib.Optimization.Control.HamiltonJacobiBellman.Bolza` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HamiltonJacobiBellman/Bolza.lean) · 65 public theorems · 9 definitions · 1,213 lines

Finite-horizon deterministic Bolza optimal control on Banach state spaces `E` with admissible Borel-measurable open-loop controls valued in a subset `A` of a second-countable Borel control space `U`. Under Bardi–Capuzzo-Dolcetta regularity (`OptimalControl.IsBolzaRegularOn`), each admissible control induces an $L^1$-Carathéodory-Lipschitz vector field (`ODE.IsCaratheodoryLipschitzOn`), yielding a unique global continuous and absolutely continuous state trajectory (`OptimalControl.bolzaTrajectory`), Grönwall state-perturbation estimates, semigroup cocycle and control-splicing identities, Bellman's Dynamic Programming Principle (DPP) for the discounted value function (`OptimalControl.bolzaValue`), and explicit spatial and temporal Lipschitz bounds on `E × [t₀, T]`.

**Main declarations**

- `OptimalControl.admissibleControls`, `OptimalControl.constControl`, `OptimalControl.spliceControl`: Borel-measurable admissible controls on `[t, T]`, constant controls, and piecewise splicing at `τ`.
- `OptimalControl.IsBolzaRegularOn`, `OptimalControl.isBolzaRegularOn_iff`, `OptimalControl.IsBolzaRegularOn.isCaratheodoryLipschitzOn`: Bardi–Capuzzo-Dolcetta uniform boundedness and state-Lipschitz hypotheses and bridge to `ODE.IsCaratheodoryLipschitzOn`.
- `OptimalControl.bolzaTrajectory`, `OptimalControl.bolzaTrajectory_init`, `OptimalControl.continuousOn_bolzaTrajectory`, `OptimalControl.absolutelyContinuousOnInterval_bolzaTrajectory`, `OptimalControl.bolzaTrajectory_eq_add_intervalIntegral`, `OptimalControl.eqOn_bolzaTrajectory_of_eq_add_intervalIntegral`, `OptimalControl.ae_hasDerivAt_bolzaTrajectory`, `OptimalControl.hasDerivWithinAt_bolzaTrajectory_of_continuousWithinAt`, `OptimalControl.hasDerivAt_bolzaTrajectory_of_continuousAt`, `OptimalControl.norm_bolzaTrajectory_sub_init_le`, `OptimalControl.norm_bolzaTrajectory_sub_bolzaTrajectory_le`, `OptimalControl.bolzaTrajectory_cocycle`, `OptimalControl.bolzaTrajectory_spliceControl_left`, `OptimalControl.bolzaTrajectory_spliceControl_right`: Carathéodory trajectories, uniqueness, classical derivative at continuity points, linear growth, Grönwall stability, and cocycle laws.
- `OptimalControl.bolzaCostFun`, `OptimalControl.bolzaValue`, `OptimalControl.nonempty_image_bolzaCostFun`, `OptimalControl.bddBelow_image_bolzaCostFun`, `OptimalControl.bolzaValue_terminal`, `OptimalControl.abs_bolzaValue_le`, `OptimalControl.bolzaValue_dpp`: discounted Bolza cost, value function, terminal condition, uniform bounds, and Bellman Dynamic Programming Principle.
- `OptimalControl.bolzaSpatialLip`, `OptimalControl.bolzaTemporalLip`, `OptimalControl.abs_bolzaValue_sub_le_state`, `OptimalControl.abs_bolzaValue_sub_le_time`, `OptimalControl.lipschitzOnWith_uncurry_bolzaValue`, `OptimalControl.continuousOn_uncurry_bolzaValue`: quantitative spatial and temporal Lipschitz continuity and joint continuity of the value function on `E × [t₀, T]`.

**Literature-linked results**

- *theorem, close match* — Proves Bellman's Dynamic Programming Principle and joint space-time Lipschitz continuity of the discounted finite-horizon Bolza value function. (5 declarations; Bardi & Capuzzo-Dolcetta 1997; Fleming & Soner 2006; Bellman 1954)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Bellman 1954](https://doi.org/10.1090/s0002-9904-1954-09848-8), *The theory of dynamic programming*


### Discrete Semi-Lagrangian Dynamic Programming and Pruned Tree Structure Algorithm

`PaperLib.Optimization.Control.HamiltonJacobiBellman.TreeDP` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HamiltonJacobiBellman/TreeDP.lean) · 66 public theorems · 32 definitions · 1,056 lines

Domain-agnostic theory of discrete-time semi-Lagrangian dynamic programming and the pruned tree structure algorithm (TSA) for finite-horizon discounted Bolza optimal control over real normed vector spaces with finite discrete control sets: uniform grids, explicit Euler rollouts with telescoping sums and discrete Grönwall bounds, backward semi-Lagrangian Bellman optimality and Lipschitz propagation, mixed-radix `M`-ary Euler trees with exact node-wise Bellman agreement, geometrically `ε_T`-pruned trees with canonical greedy builder `buildGreedyPrunedTree`, `pruningRatio`, quadratic-threshold `O(dt)` error bounds, and planar `EuclideanSpace ℝ (Fin 2)` witnesses for strict node compression and linear-vs-quadratic threshold sharpness.

**Main declarations**

- `uniformTimeStep`, `uniformGridTime`, `eulerStep`, `eulerTraj`, `discreteBolzaCostFrom`, `discreteBolzaCost`, `slBellmanStep`, `slBellmanValue`, `slLipConst`, `slUniformLipBound`, `slGreedyAction`, `slOptimalControlSeq`, `isLeast_discreteBolzaCost`.
- `eulerTreeNode`, `radixAncestor`, `radixDigit`, `fullTreeCard`, `eulerTreeValue`.
- `PrunedEulerTree`, `buildGreedyPrunedTree`, `pruningRatio`, `prunedTreeValue`, `prunedGreedyControl`, `abs_prunedTreeValue_sub_slBellmanValue_le`, `abs_prunedTreeValue_root_sub_le_linear_dt`, `quadratic_vs_linear_threshold_sharpness`.

**Literature-linked results**

- *theorem, close match* — Proves geometric pruning-ratio bounds, error estimates between pruned-tree and full semi-Lagrangian Bellman values, and quadratic versus linear pruning threshold sharpness. (6 declarations; Alla, Falcone & Saluzzi 2019; Falcone & Ferretti 2013)

**Sources**: [Falcone & Ferretti 2013](https://doi.org/10.1137/1.9781611973051), *Semi-Lagrangian Approximation Schemes for Linear and Hamilton-Jacobi Equations*; [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Alla, Falcone & Saluzzi 2019](https://doi.org/10.1137/18m1203900), *An Efficient DP Algorithm on a Tree-Structure for Finite Horizon Optimal Control Problems*


### Bellman Hamiltonian and Terminal-Value HJB Viscosity Existence

`PaperLib.Optimization.Control.HamiltonJacobiBellman.Viscosity.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HamiltonJacobiBellman/Viscosity/Basic.lean) · 30 public theorems · 4 definitions · 1,236 lines

Bellman Hamiltonian calculus, Crandall–Lions terminal-value viscosity subsolutions, supersolutions, and solutions on `EuclideanSpace ℝ (Fin d) × [t₀, T]`, classical differentiability bridges, and existence of the discounted Bolza value function `OptimalControl.bolzaValue` as a bounded viscosity solution via Bellman's Dynamic Programming Principle:

1. Bellman Hamiltonian (`OptimalControl.bellmanHamiltonian`), compact attainment (`OptimalControl.exists_mem_argmax_bellmanHamiltonian`), `(x, p)`-Lipschitz estimates, and temporal continuity.
2. Crandall–Lions terminal-value viscosity subsolutions, supersolutions, and solutions (`OptimalControl.IsTerminalHJBSubsol`, `OptimalControl.IsTerminalHJBSupersol`, `OptimalControl.IsTerminalHJBSol`), space-time Fréchet decomposition, and classical bridges.
3. Existence: `OptimalControl.bolzaValue` is a viscosity subsolution (`OptimalControl.isTerminalHJBSubsol_bolzaValue`), viscosity supersolution (`OptimalControl.isTerminalHJBSupersol_bolzaValue`), and viscosity solution (`OptimalControl.isTerminalHJBSol_bolzaValue`).

**Main declarations**

- `OptimalControl.bellmanHamiltonian`, `OptimalControl.exists_mem_argmax_bellmanHamiltonian`, `OptimalControl.abs_bellmanHamiltonian_sub_le_grad`, `OptimalControl.abs_bellmanHamiltonian_sub_le_state`, `OptimalControl.abs_bellmanHamiltonian_sub_le_state_grad`, `OptimalControl.continuousOn_bellmanHamiltonian_time`.
- `OptimalControl.IsTerminalHJBSubsol`, `OptimalControl.IsTerminalHJBSupersol`, `OptimalControl.IsTerminalHJBSol`, `OptimalControl.isTerminalHJBSubsol_iff`, `OptimalControl.isTerminalHJBSupersol_iff`, `OptimalControl.isTerminalHJBSol_iff`, `OptimalControl.le_of_isTerminalHJBSubsol_differentiableAt`, `OptimalControl.ge_of_isTerminalHJBSupersol_differentiableAt`, `OptimalControl.eq_of_isTerminalHJBSol_differentiableAt`, `OptimalControl.isTerminalHJBSubsol_of_classical`, `OptimalControl.isTerminalHJBSupersol_of_classical`, `OptimalControl.isTerminalHJBSol_of_classical`.
- `OptimalControl.isTerminalHJBSubsol_bolzaValue`, `OptimalControl.isTerminalHJBSupersol_bolzaValue`, `OptimalControl.isTerminalHJBSol_bolzaValue`.

**Literature-linked results**

- *theorem, close match* — Proves classical-viscosity consistency and establishes via Bellman's Dynamic Programming Principle that the discounted Bolza value function is a viscosity solution of the terminal-value HJB equation. (5 declarations; Crandall & Lions 1983; Crandall, Evans & Lions 1984; Bardi & Capuzzo-Dolcetta 1997)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Crandall & Lions 1983](https://doi.org/10.1090/s0002-9947-1983-0690039-8), *Viscosity solutions of Hamilton-Jacobi equations*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*


### Kružkov–Crandall–Lions HJB Comparison, Verification, and 2D Benchmark

`PaperLib.Optimization.Control.HamiltonJacobiBellman.Viscosity.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HamiltonJacobiBellman/Viscosity/Comparison.lean) · 13 public theorems · 6 definitions · 1,471 lines

Comparison principle, global uniqueness, classical feedback verification, and concrete non-degenerate two-dimensional benchmark witnesses for the terminal-value Hamilton–Jacobi–Bellman equation on `EuclideanSpace ℝ (Fin d) × [t₀, T]`:

1. Kružkov–Crandall–Lions variable-doubling comparison principle on unbounded Euclidean space (`OptimalControl.terminalHJB_comparison`) and global uniqueness of `OptimalControl.bolzaValue` among bounded viscosity solutions (`OptimalControl.eq_bolzaValue_of_isTerminalHJBSol`).
2. Classical verification theorem and optimal feedback synthesis along Carathéodory trajectories (`OptimalControl.bolzaCostFun_eq_of_feedback_argmax`).
3. Non-degenerate two-dimensional (`d = 2`) benchmark verifying `IsBolzaRegularOn` (`OptimalControl.isBolzaRegularOn_hjbWitness2D`), computing the exact non-constant closed-form value function (`OptimalControl.bolzaValue_hjbWitness2D_eq`, `OptimalControl.bolzaValue_hjbWitness2D_nonconstant`), and exhibiting smooth functions matching the terminal datum that fail the supersolution or subsolution inequalities (`OptimalControl.not_isTerminalHJBSupersol_hjbWitness2D_sub`, `OptimalControl.not_isTerminalHJBSubsol_hjbWitness2D_add`).

**Main declarations**

- `OptimalControl.terminalHJB_comparison`, `OptimalControl.eq_bolzaValue_of_isTerminalHJBSol`, `OptimalControl.bolzaCostFun_eq_of_feedback_argmax`.
- `OptimalControl.WitnessState2D`, `OptimalControl.hjbWitness2DF`, `OptimalControl.hjbWitness2DG`, `OptimalControl.hjbWitness2DL`, `OptimalControl.hjbWitness2DW`, `OptimalControl.hjbWitness2DA`, `OptimalControl.isBolzaRegularOn_hjbWitness2D`, `OptimalControl.bolzaValue_hjbWitness2D_eq`, `OptimalControl.bolzaValue_hjbWitness2D_nonconstant`, `OptimalControl.not_isTerminalHJBSupersol_hjbWitness2D_sub`, `OptimalControl.not_isTerminalHJBSubsol_hjbWitness2D_add`.

**Literature-linked results**

- *theorem, exact match* — Proves the variable-doubling comparison principle on unbounded Euclidean space, global uniqueness of the Bolza value function, and classical feedback verification. (5 declarations; Crandall, Evans & Lions 1984; Crandall, Ishii & Lions 1992; Bardi & Capuzzo-Dolcetta 1997)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Crandall, Evans & Lions 1984](https://doi.org/10.1090/s0002-9947-1984-0732102-x), *Some properties of viscosity solutions of Hamilton-Jacobi equations*; [Crandall, Ishii & Lions 1992](https://doi.org/10.1090/s0273-0979-1992-00266-5), *User’s guide to viscosity solutions of second order partial differential equations*


### Signal Shifts, Trajectory Stacking, Block Hankel Matrices, and Persistency of Excitation

`PaperLib.Optimization.Control.Hankel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/Hankel.lean) · 40 public theorems · 9 definitions · 475 lines

This module develops finite-horizon signal shifting, trajectory stacking and concatenation, block Hankel matrices with past/future row partitioning, and persistency of excitation over arbitrary commutative rings and fields:

1. **Signal shift, stacking, and trajectory concatenation**: `PaperLib.Matrix.signalShift`, `PaperLib.Matrix.iterate_signalShift_const`, `PaperLib.Matrix.stackTraj`, `PaperLib.Matrix.stackTrajLinearEquiv`, and `PaperLib.Matrix.appendTraj` with block evaluation identities.
2. **Block Hankel matrices and past/future row partitioning**: `PaperLib.Matrix.blockHankel`, `PaperLib.Matrix.hankelMatrix`, `PaperLib.Matrix.hankelPast`, `PaperLib.Matrix.hankelFuture`, and the partitioned matrix–vector product equivalence `PaperLib.Matrix.hankelMatrix_mulVec_eq_stackTraj_appendTraj_iff`.
3. **Persistency of excitation**: `PaperLib.Matrix.IsPersistentlyExciting` with surjectivity and transpose injectivity characterizations (`PaperLib.Matrix.isPersistentlyExciting_iff_surjective_mulVecLin`, `PaperLib.Matrix.isPersistentlyExciting_iff_injective_vecMul`), downward order monotonicity (`PaperLib.Matrix.IsPersistentlyExciting.mono`), necessary sample-length bounds (`PaperLib.Matrix.IsPersistentlyExciting.length_bound`, `PaperLib.Matrix.IsPersistentlyExciting.sub_one_le_length`), and non-persistency of constant and `T`-shifted signals (`PaperLib.Matrix.not_isPersistentlyExciting_const`, `PaperLib.Matrix.not_isPersistentlyExciting_iterate_signalShift_const`).

**Main declarations**

- `PaperLib.Matrix.signalShift`, `PaperLib.Matrix.iterate_signalShift_const`, `PaperLib.Matrix.stackTraj`, `PaperLib.Matrix.stackTrajLinearEquiv`, `PaperLib.Matrix.appendTraj`.
- `PaperLib.Matrix.blockHankel`, `PaperLib.Matrix.hankelMatrix`, `PaperLib.Matrix.hankelPast`, `PaperLib.Matrix.hankelFuture`, `PaperLib.Matrix.hankelMatrix_mulVec_eq_stackTraj_appendTraj_iff`.
- `PaperLib.Matrix.IsPersistentlyExciting`, `PaperLib.Matrix.isPersistentlyExciting_iff_surjective_mulVecLin`, `PaperLib.Matrix.isPersistentlyExciting_iff_injective_vecMul`, `PaperLib.Matrix.IsPersistentlyExciting.mono`, `PaperLib.Matrix.IsPersistentlyExciting.length_bound`, `PaperLib.Matrix.IsPersistentlyExciting.sub_one_le_length`, `PaperLib.Matrix.not_isPersistentlyExciting_const`, `PaperLib.Matrix.not_isPersistentlyExciting_iterate_signalShift_const`.

**Sources**: [Van Overschee & De Moor 1996](https://doi.org/10.1007/978-1-4613-0465-4), *Subspace Identification for Linear Systems*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Willems, Rapisarda, Markovsky & De Moor 2005](https://doi.org/10.1016/j.sysconle.2004.09.003), *A note on persistency of excitation*; [van Waarde, De Persis, Camlibel & Tesi 2020](https://doi.org/10.1109/lcsys.2020.2986991), *Willems’ Fundamental Lemma for State-Space Systems and Its Extension to Multiple Datasets*


### Hybrid Optimal Control Value Function, Dynamic Programming, and Bellman QVI

`PaperLib.Optimization.Control.HybridControl.Bellman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HybridControl/Bellman.lean) · 39 public theorems · 7 definitions · 1,482 lines

Value function, nonlocal intervention operator, Bellman Hamiltonian, dynamic programming principle (DPP), uniform continuity on empty targets, and quasi-variational inequality (QVI) viscosity solution theorems for deterministic continuous-time hybrid optimal control.

**Main declarations**

- **Value function & operators** (`namespace PaperLib.Dynamics`): `interventionOp`, `bellmanHam`, `hybridPayoffSet`, `hybridValue`, `hybridValue_nonneg`, `hybridValue_le_div`, `hybridValue_eq_zero_of_mem`, `hybridValue_le_add_of_mem`, `hybridValue_le_intervention`.
- **Trajectory bounds & DPP** (`namespace PaperLib.Dynamics`): `norm_flowSegment_sub_init_le`, `norm_hybridTrajFrom_sub_init_le`, `hybridValue_dpp_le`, `hybridValue_dpp_ge`, `hybridValue_dpp`, `uniformContinuous_hybridValue`.
- **QVI viscosity solutions** (`namespace PaperLib.Dynamics`): `IsQVISubsol`, `IsQVISupersol`, `IsQVISol`, `isQVISubsol_hybridValue`, `isQVISupersol_hybridValue`, `isQVISol_hybridValue`.

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Bensoussan & Lions 1984](https://openalex.org/W1524099673), *Impulse Control and Quasi-Variational Inequalities*


### Barles Comparison Principle and Uniqueness for the Hybrid Bellman QVI

`PaperLib.Optimization.Control.HybridControl.Comparison` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HybridControl/Comparison.lean) · 2 public theorems · 0 definitions · 791 lines

This module establishes the Barles-type viscosity comparison principle and value-function uniqueness theorem for the discounted infinite-horizon hybrid Bellman quasi-variational inequality (QVI) on finite-dimensional real inner product spaces with finite mode sets, together with concrete non-vacuity and active-switching witnesses on `EuclideanSpace ℝ (Fin 1)`, all proved under standard Lean axioms.

**Main results**

- `PaperLib.Optimization.Control.HybridControl.le_of_isQVISubsol_isQVISupersol`: Barles-type QVI comparison principle for bounded continuous nonnegative viscosity sub- and supersolutions on a finite-dimensional real inner product space with finite mode set `Q`, assuming `0 < lam`, `0 < c₀ ≤ C`, and continuous `ℓ ≥ 0` and `C`.
- `PaperLib.Optimization.Control.HybridControl.eq_hybridValue_of_isQVISol`: uniqueness characterization identifying any bounded continuous nonnegative viscosity solution on `univ` (with `target = ∅`) with `PaperLib.Dynamics.hybridValue`.

**Literature-linked results**

- *theorem, exact match* — Proves the Barles viscosity comparison principle between subsolutions and supersolutions of the hybrid Bellman QVI and deduces uniqueness of the hybrid optimal value function. (2 declarations; Barles 1985; Dharmatti & Ramaswamy 2005; Branicky, Borkar & Mitter 2002; Bensoussan & Lions 1982)

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Bensoussan & Lions 1982](https://doi.org/10.1016/s0168-2024(08)x7013-4), *Applications of Variational Inequalities in Stochastic Control*; [Goebel, Sanfelice & Teel 2012](https://doi.org/10.1515/9781400842636), *Hybrid Dynamical Systems: Modeling, Stability, and Robustness*; [Haddad, Chellaboina & Nersesov 2006](https://doi.org/10.1515/9781400865246), *Impulsive and Hybrid Dynamical Systems: Stability, Dissipativity, and Control*; [Barles 1985](https://doi.org/10.1137/0323027), *Deterministic Impulse Control Problems*; [Dharmatti & Ramaswamy 2005](https://doi.org/10.1137/040618072), *Hybrid Control Systems and Viscosity Solutions*; [Branicky, Borkar & Mitter 2002](https://doi.org/10.1109/cdc.1994.411615), *A unified framework for hybrid control*


### Hybrid Optimal Control Exit Times and Discounted Cost Functionals

`PaperLib.Optimization.Control.HybridControl.Cost` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HybridControl/Cost.lean) · 30 public theorems · 4 definitions · 902 lines

Guarded `WithTop ℝ` target-exit times and discounted running-plus-switching cost functionals for deterministic continuous-time hybrid optimal control, built on `PaperLib.Dynamics.hybridTrajFrom` and `PaperLib.Dynamics.activeMode` from `PaperLib.Optimization.Control.HybridControl.Trajectory`.

**Main declarations**

- `PaperLib.Dynamics.exitTime`, `PaperLib.Dynamics.exitTime_def`, `PaperLib.Dynamics.exitTime_eq_top_iff`, `PaperLib.Dynamics.exitTime_nonneg`, `PaperLib.Dynamics.exitTime_le_of_mem`, `PaperLib.Dynamics.exitTime_eq_zero_of_mem`, `PaperLib.Dynamics.not_mem_exit_of_lt`, `PaperLib.Dynamics.mem_target_of_exitTime_eq_coe`, `PaperLib.Dynamics.exitTime_congr_on`, `PaperLib.Dynamics.exitTime_cons_zero`, `PaperLib.Dynamics.exitTime_split`, `PaperLib.Dynamics.exitTime_splice`: guarded `WithTop ℝ` exit times with right-continuous attainment on closed targets and splitting/splicing identities.
- `PaperLib.Dynamics.runningCostIntegral`, `PaperLib.Dynamics.switchingCostSum`, `PaperLib.Dynamics.hybridCost`, `PaperLib.Dynamics.runningCostIntegral_def`, `PaperLib.Dynamics.runningCostIntegral_top`, `PaperLib.Dynamics.runningCostIntegral_coe`, `PaperLib.Dynamics.switchingCostSum_def`, `PaperLib.Dynamics.switchingCostSum_nil`, `PaperLib.Dynamics.switchingCostSum_cons`, `PaperLib.Dynamics.hybridCost_def`, `PaperLib.Dynamics.hybridCost_eq`: discounted running-cost integrals, switching-cost sums, and total hybrid objective functionals.
- `PaperLib.Dynamics.integrableOn_exp_neg_mul_Ioi`, `PaperLib.Dynamics.integral_exp_neg_Ioi`, `PaperLib.Dynamics.runningCostIntegral_nonneg`, `PaperLib.Dynamics.runningCostIntegral_le`, `PaperLib.Dynamics.switchingCostSum_nonneg`, `PaperLib.Dynamics.hybridCost_nonneg`, `PaperLib.Dynamics.hybridCost_nil_le`, `PaperLib.Dynamics.hybridCost_cons_zero`, `PaperLib.Dynamics.hybridCost_split`, `PaperLib.Dynamics.hybridCost_splice`: integrability, nonnegativity, upper bounds (`M_ℓ / λ`), jump equations, and splitting/splicing identities.

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Bensoussan & Lions 1984](https://openalex.org/W1524099673), *Impulse Control and Quasi-Variational Inequalities*


### Hybrid Optimal Control Trajectories and Switching Schedules

`PaperLib.Optimization.Control.HybridControl.Trajectory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HybridControl/Trajectory.lean) · 67 public theorems · 8 definitions · 1,345 lines

Foundational control, Carathéodory mode-flow, switching-schedule, and hybrid-trajectory infrastructure for deterministic continuous-time hybrid optimal control in Banach spaces, built on `ODE.IsCaratheodoryLipschitzOn` from `PaperLib.Analysis.ODE.Caratheodory`.

**Main declarations**

- `PaperLib.Dynamics.IsAdmissibleControl`, `PaperLib.Dynamics.isAdmissibleControl_def`, `PaperLib.Dynamics.isAdmissibleControl_iff`, `PaperLib.Dynamics.isAdmissibleControl_const`, `PaperLib.Dynamics.IsAdmissibleControl.shift`, `PaperLib.Dynamics.IsAdmissibleControl.splice`: measurable open-loop controls valuing in `U : Set A`.
- `PaperLib.Dynamics.isCaratheodoryLipschitzOn_hybrid`, `PaperLib.Dynamics.flowSegment`, `PaperLib.Dynamics.flowSegment_def`, `PaperLib.Dynamics.flowSegment_self`, `PaperLib.Dynamics.continuousOn_flowSegment`, `PaperLib.Dynamics.flowSegment_eq_add_intervalIntegral`, `PaperLib.Dynamics.ae_hasDerivAt_flowSegment`, `PaperLib.Dynamics.flowSegment_congr_ae`, `PaperLib.Dynamics.flowSegment_add`, `PaperLib.Dynamics.flowSegment_shift`, `PaperLib.Dynamics.dist_flowSegment_le`, `PaperLib.Dynamics.norm_flowSegment_sub_le`: Carathéodory mode flows with cocycle, time-shift, speed, and Grönwall stability estimates.
- `PaperLib.Dynamics.IsPermittedSchedule`, `PaperLib.Dynamics.finalMode`, `PaperLib.Dynamics.activeMode`, `PaperLib.Dynamics.prefixSchedule`, `PaperLib.Dynamics.suffixSchedule`: discrete switching schedules, right-continuous active-mode tracking, and schedule splitting.
- `PaperLib.Dynamics.hybridTrajFrom`, `PaperLib.Dynamics.continuousOn_hybridTrajFrom`, `PaperLib.Dynamics.hybridTrajFrom_split`, `PaperLib.Dynamics.hybridTrajFrom_splice_le`, `PaperLib.Dynamics.hybridTrajFrom_splice_ge`, `PaperLib.Dynamics.dist_hybridTrajFrom_le`, `PaperLib.Dynamics.norm_hybridTrajFrom_sub_le`: inductive hybrid trajectories, continuity, splitting, splicing, and Grönwall bounds.

**Sources**: [Bardi & Capuzzo-Dolcetta 1997](https://doi.org/10.1007/978-0-8176-4755-1), *Optimal Control and Viscosity Solutions of Hamilton-Jacobi-Bellman Equations*; [Bensoussan & Lions 1984](https://openalex.org/W1524099673), *Impulse Control and Quasi-Variational Inequalities*


### Hyperbolic Tangent Smoothing, Composite Smooth Control, Lawden Primer-Vector Minimization,

`PaperLib.Optimization.Control.HyperbolicSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/HyperbolicSmoothing.lean) · 75 public theorems · 7 definitions · 1,359 lines

Flags: 3 formalization caveats

and Grönwall Homotopy Convergence

**Main declarations**

- `Dynamics.tanhStepPlus`, `Dynamics.tanhStepMinus`, `Dynamics.tanhStepPlus_add_tanhStepMinus`, `Dynamics.tanhStepMinus_eq_tanhStepPlus_neg`, `Dynamics.tanhStepPlus_eq_inv_one_add_exp`, `Dynamics.tanhStepMinus_eq_inv_one_add_exp`, `Dynamics.strictMono_tanhStepPlus`, `Dynamics.strictAnti_tanhStepMinus`, `Dynamics.hasDerivAt_tanhStepPlus`, `Dynamics.hasDerivAt_tanhStepMinus`, `Dynamics.contDiff_tanhStepPlus`, `Dynamics.contDiff_tanhStepMinus`, `Dynamics.lipschitzWith_tanhStepPlus`, `Dynamics.lipschitzWith_tanhStepMinus`, `Dynamics.one_sub_tanhStepPlus_le_exp`, `Dynamics.tanhStepPlus_le_exp`, `Dynamics.one_sub_tanhStepMinus_le_exp`, `Dynamics.tanhStepMinus_le_exp`, `Dynamics.tendsto_tanhStepPlus_pos`, `Dynamics.tendsto_tanhStepPlus_neg`, `Dynamics.tendsto_tanhStepMinus_neg`, `Dynamics.tendsto_tanhStepMinus_pos`.
- `Dynamics.cscModeWeight`, `Dynamics.discreteModeIndicator`, `Dynamics.cscWeightedSum`, `Dynamics.discreteWeightedSum`, `Dynamics.cscModeWeight_mem_Ioo`, `Dynamics.contDiff_cscModeWeight`, `Dynamics.contDiff_cscWeightedSum`, `Dynamics.cscModeWeight_eq_diff_add_overlap`, `Dynamics.tanhStepMinus_mul_one_sub_le_exp`, `Dynamics.tanhStepMinus_last_le_sum_cscModeWeight`, `Dynamics.sum_cscModeWeight_le_tanhStepMinus_last_add`, `Dynamics.sum_discreteModeIndicator`, `Dynamics.discreteWeightedSum_eq_top`, `Dynamics.discreteWeightedSum_eq_mid`, `Dynamics.discreteWeightedSum_eq_zero_of_lt_last`, `Dynamics.abs_cscModeWeight_sub_discreteModeIndicator_le`, `Dynamics.abs_cscWeightedSum_sub_discreteWeightedSum_le`, `Dynamics.tendsto_cscModeWeight_of_notMem_range`, `Dynamics.tendsto_cscWeightedSum_of_notMem_range`, `Dynamics.cscModeWeight_zero_at_threshold`, `Dynamics.tendsto_cscModeWeight_at_threshold`.
- `Dynamics.primerUnitDir`, `Dynamics.primerUnitDir_zero`, `Dynamics.norm_primerUnitDir`, `Dynamics.inner_primerUnitDir`, `Dynamics.isMinOn_inner_unitSphere_primerUnitDir`, `Dynamics.eq_primerUnitDir_of_inner_eq_neg_norm`, `Dynamics.contDiffAt_primerUnitDir`.
- `Dynamics.dist_le_of_smooth_homotopy_ODE`, `Dynamics.tendsto_uniform_of_smooth_homotopy_ODE`.
- `Dynamics.witness_csc_two_threshold_convergence`, `Dynamics.witness_csc_threshold_boundary_split`, `Dynamics.witness_primerUnitDir_euclidean3`.

**Sources**: [Betts 2010](https://doi.org/10.1137/1.9780898718577), *Practical Methods for Optimal Control and Estimation Using Nonlinear Programming*; [Cesari 1983](https://doi.org/10.1007/978-1-4613-8165-5), *Optimization—Theory and Applications*; [Miele, Weeks & Ciarcià 2007](https://doi.org/10.1007/s10957-007-9166-4), *Optimal Trajectories for Spacecraft Rendezvous*; [Kameswaran & Biegler 2007](https://doi.org/10.1007/s10589-007-9098-9), *Convergence rates for direct transcription of optimal control problems using collocation at Radau points*


### Infinite-Horizon Discrete Bellman Equations, CLFs, and First-Hitting Approximations

`PaperLib.Optimization.Control.InfiniteHorizonBellman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InfiniteHorizonBellman.lean) · 70 public theorems · 15 definitions · 1,417 lines

Flags: 2 formalization caveats

Infinite-horizon discrete-time nonlinear optimal control, Bellman optimality equations, discrete Control Lyapunov Functions (CLFs), global asymptotic stability (GAS), free-final-time first-hitting approximations, composite outer-hitting/local-Lyapunov stabilization, and scalar quadratic benchmarks and sharpness counterexamples:

1. **Autonomous rollout and stationary feedback iteration (`Dynamics.autonomousRollout`, `Dynamics.feedbackControlSeq`)**: specialization of `PaperLib.Dynamics.stateRollout` to time-invariant transition maps `f : X → U → X`, strict control causality, Markov time-shift, and exact rollout identification `(fun z ↦ f z (π z))^[t] x₀` along stationary feedback sequences.
2. **Extended-real and real infinite-horizon optimal cost (`Dynamics.infiniteHorizonCost`, `Dynamics.infiniteHorizonValue`, `Dynamics.infiniteHorizonOptCost`)**: `ℝ≥0∞` series formulation and guarded `ℝ` projection, `0`-step and `T`-step horizon splits, summability equivalences, zero-equilibrium pinning, and extended-real and real Bellman optimality equations.
3. **Bellman functions, policies, discrete CLFs, and global asymptotic stability (`Dynamics.IsBellmanFunction`, `Dynamics.IsBellmanPolicy`, `Dynamics.IsDiscreteCLF`, `Dynamics.IsDiscreteLyapunovStableAtZero`, `Dynamics.IsDiscreteGAS`)**: implication from Bellman policy to Bellman function, equilibrium pinning `π 0 = 0` and `f 0 0 = 0`, strict positivity, CLF property, closed-loop telescoping identity, stage-cost summability and decay to `0`, and GAS on normed additive commutative groups under continuity at `0` and radial stage-cost separation.
4. **Free-final-time first-hitting optimal control (`Dynamics.hittingLevelSet`, `Dynamics.hittingCost`, `Dynamics.hittingFeasible`, `Dynamics.hittingLevelValue`)**: sublevel target sets `{x | W x ≤ M}`, lower bounds and interior value `M`, outer Bellman optimality outside `hittingLevelSet W M`, finite-time entry under outer Bellman policies, two-sided non-asymptotic cost sandwich against `infiniteHorizonOptCost`, `M → 0⁺` convergence, and composite outer-hitting + local-Lyapunov GAS (`Dynamics.isDiscreteGAS_compositePolicy`).
5. **Closed-form scalar benchmark and nonnegativity sharpness counterexample**: exact scalar quadratic benchmark (`f x u = u`, `c x u = x ^ 2 + u ^ 2`) instantiating the full pipeline, and the indefinite Riccati root `J x = (2 - √5) * x ^ 2` on `f x u = 2 * x + u` proving that `IsBellmanPolicy` with `J 0 = 0` and positive-definite `c` fails to imply `IsDiscreteGAS` when `0 ≤ J` is dropped.

**Main declarations**

- `Dynamics.autonomousRollout`, `Dynamics.autonomousRollout_def`, `Dynamics.autonomousRollout_zero`, `Dynamics.autonomousRollout_succ`, `Dynamics.autonomousRollout_add`, `Dynamics.autonomousRollout_congr_control`, `Dynamics.feedbackControlSeq`, `Dynamics.feedbackControlSeq_def`, `Dynamics.feedbackControlSeq_apply`, `Dynamics.autonomousRollout_feedbackControlSeq`.
- `Dynamics.infiniteHorizonCost`, `Dynamics.infiniteHorizonValue`, `Dynamics.infiniteHorizonOptCost`, `Dynamics.infiniteHorizonCost_zero_step_split`, `Dynamics.infiniteHorizonCost_split_horizon`, `Dynamics.infiniteHorizonCost_ne_top_iff_summable`, `Dynamics.toReal_infiniteHorizonCost`, `Dynamics.infiniteHorizonValue_ne_top_iff`, `Dynamics.infiniteHorizonOptCost_nonneg`, `Dynamics.infiniteHorizonOptCost_eq_sInf`, `Dynamics.infiniteHorizonOptCost_le_tsum`, `Dynamics.infiniteHorizonValue_zero`, `Dynamics.infiniteHorizonOptCost_zero`, `Dynamics.infiniteHorizonValue_eq_bellman`, `Dynamics.infiniteHorizonValue_le_sum_add`, `Dynamics.infiniteHorizonOptCost_eq_ciInf`, `Dynamics.infiniteHorizonOptCost_le_sum_add`.
- `Dynamics.IsBellmanFunction`, `Dynamics.IsBellmanPolicy`, `Dynamics.IsBellmanPolicy.isBellmanFunction`, `Dynamics.IsDiscreteCLF`, `Dynamics.IsDiscreteLyapunovStableAtZero`, `Dynamics.IsDiscreteGAS`, `Dynamics.IsBellmanPolicy.apply_zero_eq_zero`, `Dynamics.IsBellmanPolicy.pos_of_ne_zero`, `Dynamics.IsBellmanPolicy.step_zero_eq_zero`, `Dynamics.IsBellmanPolicy.isDiscreteCLF`, `Dynamics.IsBellmanPolicy.sum_stageCost_eq_sub`, `Dynamics.IsBellmanPolicy.summable_stageCost`, `Dynamics.IsBellmanPolicy.tsum_stageCost_le`, `Dynamics.IsBellmanPolicy.tendsto_stageCost_zero`, `Dynamics.IsBellmanPolicy.isDiscreteGAS`.
- `Dynamics.hittingLevelSet`, `Dynamics.hittingCost`, `Dynamics.hittingFeasible`, `Dynamics.hittingLevelValue`, `Dynamics.bddBelow_image_hittingCost`, `Dynamics.le_hittingLevelValue`, `Dynamics.hittingLevelValue_eq_of_mem`, `Dynamics.hittingLevelValue_eq_ciInf_of_notMem`, `Dynamics.exists_mem_hittingLevelSet_of_outerBellman`, `Dynamics.exists_mem_hittingLevelSet_of_summable_of_le`, `Dynamics.exists_mem_hittingLevelSet_of_summable_of_lt`, `Dynamics.exists_mem_hittingLevelSet_of_summable_of_metric`, `Dynamics.infiniteHorizonOptCost_add_sub_sSup_le_hittingLevelValue`, `Dynamics.hittingLevelValue_le_infiniteHorizonOptCost_add`, `Dynamics.tendsto_hittingLevelValue_nhdsWithin_zero`, `Dynamics.isPositiveInvariantSet_compositePolicy`, `Dynamics.isDiscreteGAS_compositePolicy`.
- `Dynamics.scalarDirectBenchmark`, `Dynamics.exists_bellmanPolicy_neg_not_isDiscreteGAS`.

**Sources**: [Grüne & Pannek 2011](https://doi.org/10.1007/978-0-85729-501-9), *Nonlinear Model Predictive Control*; [Borrelli, Bemporad & Morari 2003](https://doi.org/10.1007/3-540-36225-8), *Constrained Optimal Control of Linear and Hybrid Systems*; [Damm, Grüne, Stieler & Worthmann 2014](https://doi.org/10.1137/120888934), *An Exponential Turnpike Theorem for Dissipative Discrete Time Optimal Control Problems*; [LaSalle 1976](https://doi.org/10.1137/1.9781611970432), *The Stability of Dynamical Systems*


### Infinite-Horizon Continuous-Time LQR Optimality and Uniqueness

`PaperLib.Optimization.Control.InfiniteHorizonLQR` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InfiniteHorizonLQR.lean) · 29 public theorems · 11 definitions · 1,437 lines

Flags: 2 formalization caveats

Infinite-horizon continuous-time linear-quadratic regulator (LQR) optimality, stabilizing algebraic Riccati solutions, detectability-driven asymptotic stability of admissible trajectories, and concrete low-dimensional and sharpness witnesses over `ℝ` under standard Lean axioms (building on finite-horizon LQR results in `PaperLib.Optimization.Control.FiniteHorizonLQR`):

1. **Infinite-Horizon LQR, Stabilizing CARE, and Detectability**: existence and uniqueness of the stabilizing PSD CARE solution `LQRProblem.stabilizingCARE`, admissible infinite-horizon controls `Optimization.IsInfiniteHorizonAdmissible` (assuming only finite-horizon admissibility and `L¹([0, ∞))` stage cost, without assuming state convergence), proof of `Optimization.tendsto_zero_of_isInfiniteHorizonAdmissible_of_isDetectable` via Hurwitz variation of constants and tail-splitting Cauchy–Schwarz, infinite-horizon completion of squares, global optimality, and uniqueness (`LQRProblem.infiniteHorizon_lqr_theorem`).
2. **Parametric 1D, 2D Double-Integrator, and Unstabilizable Sharpness Witnesses**: closed-form 1D parametric CARE/LQR witness (`Optimization.scalarLQR_closedForm_witness`), 2D double-integrator witness (`Optimization.doubleIntegratorLQR_witness`), and unstabilizable scalar sharpness witness (`Optimization.unstabilizableScalarLQR_sharpness`).

**Main declarations**

- `Optimization.LQRProblem.existsUnique_posSemidef_isStabilizingCARE`, `Optimization.LQRProblem.stabilizingCARE`, `Optimization.LQRProblem.posSemidef_stabilizingCARE`, `Optimization.LQRProblem.isSymm_stabilizingCARE`, `Optimization.LQRProblem.isStabilizingCARE_stabilizingCARE`, `Optimization.LQRProblem.isCARE_stabilizingCARE`, `Optimization.LQRProblem.isHurwitzStable_closedLoop_stabilizingCARE`, `Optimization.LQRProblem.eq_stabilizingCARE_of_isStabilizingCARE`.
- `Optimization.IsInfiniteHorizonAdmissible`, `Optimization.isInfiniteHorizonAdmissible_def`, `Optimization.isInfiniteHorizonAdmissible_iff`, `Optimization.IsInfiniteHorizonAdmissible.of_hasDerivAt`, `Optimization.tendsto_zero_of_isInfiniteHorizonAdmissible_of_isDetectable`.
- `Optimization.LQRProblem.infiniteOptimalState`, `Optimization.LQRProblem.infiniteOptimalControl`, `Optimization.LQRProblem.isInfiniteHorizonAdmissible_infiniteOptimal`, `Optimization.LQRProblem.infiniteHorizonLQRCost_eq_completion_of_squares`, `Optimization.LQRProblem.infiniteHorizonLQRCost_infiniteOptimal`, `Optimization.LQRProblem.infiniteHorizonLQRCost_infiniteOptimal_le`, `Optimization.LQRProblem.infiniteHorizonLQRCost_eq_optimal_iff`, `Optimization.LQRProblem.infiniteHorizon_lqr_theorem`.
- `Optimization.scalarLQRProblem`, `Optimization.scalarCareValue`, `Optimization.scalarCareSolution`, `Optimization.scalarLQR_closedForm_witness`, `Optimization.doubleIntegratorLQRProblem`, `Optimization.doubleIntegratorCARESol`, `Optimization.doubleIntegratorLQR_witness`, `Optimization.unstabilizableScalarLQRProblem`, `Optimization.unstabilizableScalarLQR_sharpness`.

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Curtain & Zwart 1995](https://doi.org/10.1007/978-1-4612-4224-6), *An Introduction to Infinite-Dimensional Linear Systems Theory*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Laub 1979](https://doi.org/10.1109/tac.1979.1102178), *A Schur method for solving algebraic Riccati equations*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*


### Regional Discrete-Time ISS Power Bounds, Zero-Disturbance Convergence, and MPC Witnesses

`PaperLib.Optimization.Control.InputStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InputStability.lean) · 14 public theorems · 1 definitions · 343 lines

Regional discrete-time input-to-state stability (ISS) extensions for constrained optimal control and model predictive control, extending `Dynamics.IsDiscreteISSOn`, `Dynamics.IsDiscreteISSLyapunovOn`, `Dynamics.isDiscreteISSOn_of_lyapunov`, `Dynamics.discreteDisturbanceTraj`, and `Dynamics.disturbanceSup`:

1. **Global homogeneous power upper bounds on bounded domains (`namespace PaperLib.Dynamics`)**: extension of a local degree-`n` power bound `V x ≤ c_loc * ‖x‖ ^ n` on `{x ∈ Ω | ‖x‖ ≤ δ}` and a uniform upper bound `V x ≤ M` across `Ω` to the global bound `V x ≤ max c_loc (M / δ ^ n) * ‖x‖ ^ n` (`PaperLib.Dynamics.pow_upper_bound_of_local_and_bddAbove`, `PaperLib.Dynamics.exists_pow_upper_bound_of_local_and_bddAbove`).
2. **Zero-disturbance convergence and power-bounded ISS criteria (`namespace PaperLib.Dynamics`)**: RPI projection `PaperLib.Dynamics.IsDiscreteISSLyapunovOn.isRobustPositiveInvariantSet`, zero-disturbance asymptotic convergence `PaperLib.Dynamics.IsDiscreteISSOn.tendsto_norm_zero_of_zero_disturbance` and `PaperLib.Dynamics.IsDiscreteISSOn.tendsto_zero_of_zero_disturbance`, and homogeneous degree-`n` Lyapunov/ISS constructors `PaperLib.Dynamics.isDiscreteISSLyapunovOn_of_pow_bounds` and `PaperLib.Dynamics.isDiscreteISSOn_of_pow_bounds`.
3. **Nonlinear two-dimensional witness and decay-rate sharpness (`namespace PaperLib.Dynamics`)**: a nonlinear contracting witness on `Fin 2 → ℝ` (`PaperLib.Dynamics.planarNonlinearISSStep`) with explicit nonlinearity (`PaperLib.Dynamics.not_isLinearMap_planarNonlinearISSStep_zero`) admitting a quadratic ISS-Lyapunov function on the compact closed unit ball, and a general neutral-decay sharpness counterexample (`PaperLib.Dynamics.not_isDiscreteISSOn_fst`, `PaperLib.Dynamics.exists_isRobustPositiveInvariantSet_not_isDiscreteISSOn`) showing that non-strict dissipation `V (g x w) - V x ≤ 0` on a robust positive invariant ball fails `Dynamics.IsDiscreteISSOn` on any nontrivial normed additive group.

**Main declarations**

- `PaperLib.Dynamics.pow_upper_bound_of_local_and_bddAbove`, `PaperLib.Dynamics.exists_pow_upper_bound_of_local_and_bddAbove`.
- `PaperLib.Dynamics.IsDiscreteISSLyapunovOn.isRobustPositiveInvariantSet`, `PaperLib.Dynamics.IsDiscreteISSOn.tendsto_norm_zero_of_zero_disturbance`, `PaperLib.Dynamics.IsDiscreteISSOn.tendsto_zero_of_zero_disturbance`, `PaperLib.Dynamics.isDiscreteISSLyapunovOn_of_pow_bounds`, `PaperLib.Dynamics.isDiscreteISSOn_of_pow_bounds`.
- `PaperLib.Dynamics.planarNonlinearISSStep`, `PaperLib.Dynamics.not_isLinearMap_planarNonlinearISSStep_zero`, `PaperLib.Dynamics.isRobustPositiveInvariantSet_planarNonlinearISSStep`, `PaperLib.Dynamics.isDiscreteISSLyapunovOn_planarNonlinearISSStep`, `PaperLib.Dynamics.isDiscreteISSOn_planarNonlinearISSStep`, `PaperLib.Dynamics.exists_nonlinear_isDiscreteISSLyapunovOn_fin_two`, `PaperLib.Dynamics.not_isDiscreteISSOn_fst`, `PaperLib.Dynamics.exists_isRobustPositiveInvariantSet_not_isDiscreteISSOn`.
- Following J. B. Rawlings, D. Q. Mayne, and M. Diehl (*Model Predictive Control: Theory, Computation, and Design*, 2nd ed., 2017, Proposition 2.16) and D. Limon et al. (*Nonlinear Model Predictive Control*, LNCIS 384, Springer, 2009, 1--26):
- `\label{subsec:ctrl-iss-power-bounds}`, `\label{prop:ctrl-iss-rmd-upper-bound}`: `PaperLib.Dynamics.pow_upper_bound_of_local_and_bddAbove`, `PaperLib.Dynamics.exists_pow_upper_bound_of_local_and_bddAbove`.
- `\label{subsec:ctrl-iss-criteria}`, `\label{prop:ctrl-iss-zero-disturbance}`, `\label{cor:ctrl-iss-pow-criterion}`: `PaperLib.Dynamics.IsDiscreteISSLyapunovOn.isRobustPositiveInvariantSet`, `PaperLib.Dynamics.IsDiscreteISSOn.tendsto_norm_zero_of_zero_disturbance`, `PaperLib.Dynamics.IsDiscreteISSOn.tendsto_zero_of_zero_disturbance`, `PaperLib.Dynamics.isDiscreteISSLyapunovOn_of_pow_bounds`, `PaperLib.Dynamics.isDiscreteISSOn_of_pow_bounds`.
- `\label{subsec:ctrl-iss-witnesses}`, `\label{prop:ctrl-iss-witnesses}`: `PaperLib.Dynamics.planarNonlinearISSStep`, `PaperLib.Dynamics.not_isLinearMap_planarNonlinearISSStep_zero`, `PaperLib.Dynamics.isRobustPositiveInvariantSet_planarNonlinearISSStep`, `PaperLib.Dynamics.isDiscreteISSLyapunovOn_planarNonlinearISSStep`, `PaperLib.Dynamics.isDiscreteISSOn_planarNonlinearISSStep`, `PaperLib.Dynamics.exists_nonlinear_isDiscreteISSLyapunovOn_fin_two`, `PaperLib.Dynamics.not_isDiscreteISSOn_fst`, `PaperLib.Dynamics.exists_isRobustPositiveInvariantSet_not_isDiscreteISSOn`.

**Sources**: [Grüne & Pannek 2011](https://doi.org/10.1007/978-0-85729-501-9), *Nonlinear Model Predictive Control*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Praly & Wang 1996](https://doi.org/10.1007/bf01211516), *Stabilization in spite of matched unmodeled dynamics and an equivalent definition of input-to-state stability*; [Hespanha, Liberzon & Teel 2008](https://doi.org/10.1016/j.automatica.2008.03.021), *Lyapunov conditions for input-to-state stability of impulsive systems*


### Discrete-Time Input-to-State Stability, Nonlinear Small-Gain, and Control Barrier Functions

`PaperLib.Optimization.Control.InputToStateCBF.LyapunovGainBarrier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InputToStateCBF/LyapunovGainBarrier.lean) · 104 public theorems · 12 definitions · 1,386 lines

Discrete-time Sontag comparison function calculus with $\mathcal{K}_\infty$ inversion, dissipative and geometric ISS-Lyapunov sufficiency, the Jiang--Teel--Praly nonlinear discrete-time small-gain theorem for two coupled subsystems, and Ames-type discrete exponential, nonlinear class-$\mathcal{K}$, and input-to-state safety (ISSf) control barrier functions on seminormed spaces, proved under standard Lean axioms.

**Main declarations**

- **Comparison functions and $\mathcal{K}_\infty$ inversion**: `IsClassK`, `IsClassKInfty`, `IsClassKL`, transport equivalences (`isClassK_iff_ode`, `isClassKInfty_iff_ode`, `isClassKL_iff_ode`), closure laws (`comp`, `const_mul`, `add`, `max`, `min`), weak triangle inequalities, and `classKInftyInv` with `IsClassKInfty.surjOn_Ici`, `IsClassKInfty.isClassKInfty_inv`, `IsClassKInfty.classKInftyInv_apply_self`, `IsClassKInfty.apply_classKInftyInv`, and `IsClassKInfty.classKInftyInv_comp`.
- **Discrete-time trajectories and ISS-Lyapunov sufficiency**: `discreteStepTraj`, `prefixSupNorm`, `IsDiscreteISS`, `IsDiscreteISSLyapunov`, `discreteISSLyapunov_implies_iss`, and `discreteISS_of_geometricLyapunov`.
- **Nonlinear discrete small-gain theorem**: `discreteSmallGain_interconnection_iss` and `discreteSmallGain_interconnection_iss_add`.
- **Discrete control barrier functions and ISSf**: `safeSuperlevelSet`, `IsDiscreteExpCBF`, `IsDiscreteAdmissibleExpCBF`, `discreteCBF_forwardInvariance`, `discreteCBF_forwardInvariance_of_admissible`, `discreteCBF_forwardInvariance_classK`, and `discreteCBF_issf_invariant`.
- **Witnesses**: `witness_classKInfty_sq_sqrt`, `witness_discreteISSLyapunov_linear`, `witness_nonlinear_smallGain_interconnection`, `witness_smallGain_id_sharpness`, and `witness_discreteExpCBF`.

**Literature-linked results**

- *theorem, close match* — Proves forward invariance of safe superlevel sets for discrete exponential, class-K, and ISSf control barrier functions together with coupled small-gain witnesses. (6 declarations; Ames, Xu, Grizzle & Tabuada 2016; Ames, Coogan, Egerstedt et al. 2019; Kolathaya & Ames 2019; Jiang, Teel & Praly 1994)

**Sources**: [Grüne & Pannek 2017](https://doi.org/10.1007/978-3-319-46024-6), *Nonlinear Model Predictive Control*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Hahn 1967](https://doi.org/10.1007/978-3-642-50085-5), *Stability of Motion*; [Jiang, Teel & Praly 1994](https://doi.org/10.1007/bf01211469), *Small-gain theorem for ISS systems and applications*; [Ames, Xu, Grizzle & Tabuada 2016](https://doi.org/10.1109/tac.2016.2638961), *Control Barrier Function Based Quadratic Programs for Safety Critical Systems*; [Ames, Coogan, Egerstedt et al. 2019](https://doi.org/10.23919/ecc.2019.8796030), *Control Barrier Functions: Theory and Applications*; [Kolathaya & Ames 2019](https://doi.org/10.1109/lcsys.2018.2853698), *Input-to-State Safety With Control Barrier Functions*


### Decentralized Permutation-Diagonal Compensators, Quartic Stability, and Discrete Local Decay

`PaperLib.Optimization.Control.IntegralControl.DecentralizedPairing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/IntegralControl/DecentralizedPairing.lean) · 33 public theorems · 1 definitions · 1,491 lines

This module develops four reusable pillars for decentralized multivariable integral control, quartic discrete-time Cayley–Möbius stability criteria, and discrete-time nonlinear local exponential stability:

1. **Decentralized permutation-diagonal compensators (`PaperLib.Matrix`)**: `PaperLib.Matrix.decentralizedCompensator` (`σ⁻¹.permMatrix R * Matrix.diagonal c`), its entrywise, right-multiplication, `mulVec`, unit-permutation, determinant, and invertibility APIs.
2. **Exact `Fin 2` open-RHP gain-sign and RGA pairing characterization (`PaperLib.Matrix`)**: exact fixed-gain open-RHP and Hurwitz equivalences, positive-RGA sign-uniform stabilization and wrong-sign failure, sequential loop-closing gain-ratio criteria and negative-RGA tradeoffs, zero- diagonal impossibility, positive-gain existence equivalence, and open-LHP eigenvalue failure.
3. **Cayley–Möbius quartic unit-disk and `Fin 4` matrix Schur criteria (`PaperLib.Polynomial`, `PaperLib.Matrix`)**: `PaperLib.Polynomial.hasRootsInUnitDisk_quartic_iff` and minimal form, Faddeev–Le Verrier / Newton trace expansion `PaperLib.Matrix.charpoly_fin_four_eq_traces`, and `PaperLib.Matrix.isSchurStable_fin_four_iff_cayley` / `PaperLib.Matrix.isSchurStable_fin_four_of_cayley`.
4. **Discrete-time nonlinear local exponential stability (`PaperLib.Dynamics`)**: Euclidean-space (`EuclideanSpace ℝ n`) invariant Lyapunov-ellipsoid and prescribed-ball local Schur decay for every rate `θ ∈ (ρ(M), 1)` with uniform constant `C ≥ 1` (`PaperLib.Dynamics.exists_invariant_nhds_localSchurDecay_of_hasFDerivAt`, `PaperLib.Dynamics.exists_ball_localSchurDecay_of_hasFDerivAt`, `PaperLib.Dynamics.exists_localSchurDecay_of_hasFDerivAt`, and existential rate form `PaperLib.Dynamics.exists_rate_localSchurDecay_of_hasFDerivAt`), together with private positive and sharpness witnesses.

**Main declarations**

- `PaperLib.Matrix.decentralizedCompensator`, `PaperLib.Matrix.decentralizedCompensator_apply`, `PaperLib.Matrix.mul_decentralizedCompensator_apply`, `PaperLib.Matrix.decentralizedCompensator_mul_diagonal`, `PaperLib.Matrix.mulVec_decentralizedCompensator`, `PaperLib.Matrix.mulVec_decentralizedCompensator_apply`, `PaperLib.Matrix.decentralizedCompensator_one`, `PaperLib.Matrix.det_decentralizedCompensator`, `PaperLib.Matrix.isUnit_decentralizedCompensator_iff`.
- `PaperLib.Matrix.isHurwitzStable_neg_mul_decentralizedCompensator_fin_two_iff`, `PaperLib.Matrix.forall_re_pos_spectrum_mul_decentralizedCompensator_fin_two_iff`, `PaperLib.Matrix.forall_re_pos_spectrum_mul_decentralizedCompensator_of_pos_rga`, `PaperLib.Matrix.isHurwitzStable_neg_mul_decentralizedCompensator_of_pos_rga`, `PaperLib.Matrix.not_forall_re_pos_spectrum_mul_decentralizedCompensator_of_pos_rga_other_signs`, `PaperLib.Matrix.forall_re_pos_spectrum_mul_decentralizedCompensator_of_sequential_fst`, `PaperLib.Matrix.forall_re_pos_spectrum_mul_decentralizedCompensator_of_sequential_snd`, `PaperLib.Matrix.sequential_signs_opposite_of_neg_rga`, `PaperLib.Matrix.forall_re_pos_spectrum_mul_decentralizedCompensator_iff_of_neg_rga`, `PaperLib.Matrix.not_forall_re_pos_spectrum_mul_decentralizedCompensator_of_diag_zero`, `PaperLib.Matrix.exists_pos_gains_neg_isHurwitzStable_fin_two_iff`, `PaperLib.Matrix.exists_openLHP_eigenvalue_fin_two_of_det_neg_or_diag_neg`, `PaperLib.Matrix.not_isHurwitzStable_neg_fin_two_of_det_neg_or_diag_neg`.
- `PaperLib.Polynomial.hasRootsInUnitDisk_quartic_iff`, `PaperLib.Polynomial.hasRootsInUnitDisk_quartic_iff_minimal`, `PaperLib.Matrix.charpoly_fin_four_eq_traces`, `PaperLib.Matrix.det_one_sub_fin_four`, `PaperLib.Matrix.det_one_add_fin_four`, `PaperLib.Matrix.isSchurStable_fin_four_iff_cayley`, `PaperLib.Matrix.isSchurStable_fin_four_iff_cayley_minimal`, `PaperLib.Matrix.isSchurStable_fin_four_of_cayley`.
- `PaperLib.Dynamics.exists_invariant_nhds_localSchurDecay_of_hasFDerivAt`, `PaperLib.Dynamics.exists_ball_localSchurDecay_of_hasFDerivAt`, `PaperLib.Dynamics.exists_localSchurDecay_of_hasFDerivAt`, `PaperLib.Dynamics.exists_rate_localSchurDecay_of_hasFDerivAt`.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Johnson & Shapiro 1986](https://doi.org/10.1137/0607069), *Mathematical Aspects of the Relative Gain Array*


### Proper MIMO Rational Transfer Matrices, State-Space Bridge, and GMH Criterion

`PaperLib.Optimization.Control.IntegralControl.GrosdidierMorariHolt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/IntegralControl/GrosdidierMorariHolt.lean) · 43 public theorems · 10 definitions · 1,489 lines

Flags: 2 formalization caveats

Finite-dimensional continuous-time multivariable integral-control theory: proper open-loop stable rational MIMO transfer matrices, state-space realizations and asymptotic disturbance-rejection tracking, the Grosdidier–Morari–Holt (GMH) eigenvalue criterion, Koppel's determinant corollary, and imaginary-axis boundary sharpness.

**Main declarations**

- `PaperLib.Dynamics.ProperRationalTransfer`, `IsProper`, `IsOpenLoopStable`, `eval`, `dcGain`, `closedLoopPoly`, `IsIntegralControllable`, `eval_zero`, `closedLoopPoly_monic`, `closedLoopPoly_natDegree`, `isUnit_det_dcGain_of_closedLoopPoly_stable`, `isIntegralControllable_iff_stable`.
- `PaperLib.Matrix.integralClosedLoopMatrix`, `ofStateSpace`, `isProper_ofStateSpace`, `isOpenLoopStable_ofStateSpace`, `eval_ofStateSpace`, `dcGain_ofStateSpace`, `denom_pow_mul_charpoly_integralClosedLoopMatrix`, `det_dcGain_ofStateSpace_ne_zero`, `PaperLib.Matrix.isHurwitzStable_integralClosedLoopMatrix_iff`, `exists_tracking_gain_ofStateSpace`, `PaperLib.Matrix.tendsto_trackingError_of_isHurwitzStable_integralClosedLoop`.
- `PaperLib.Matrix.isHurwitzStable_neg_iff_forall_charpoly_pos`, `PaperLib.Matrix.isHurwitzStable_neg_iff_forall_spectrum_pos`, `PaperLib.Matrix.pos_det_of_neg_isHurwitzStable`, `pos_det_dcGain_of_neg_isHurwitzStable`, `isIntegralControllable_of_neg_dcGain_isHurwitzStable`, `exists_pos_re_root_closedLoopPoly_of_neg_re_charpoly`, `not_isIntegralControllable_of_exists_neg_re_charpoly`, `exists_pos_re_root_closedLoopPoly_of_neg_re_spectrum`, `not_isIntegralControllable_of_exists_neg_re_spectrum`.
- `PaperLib.Dynamics.exists_isIntegralControllable_and_not_of_imagAxis_dcGain`.

**Sources**: [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Marden 1949](https://doi.org/10.1090/surv/003), *Geometry of Polynomials*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Duan & Yu 2013](https://doi.org/10.1201/b15060), *LMIs in Control Systems*; [Johnson & Shapiro 1986](https://doi.org/10.1137/0607069), *Mathematical Aspects of the Relative Gain Array*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*


### Bristol's Relative Gain Array: Algebraic Properties, Schur Gain Ratios, and `Fin 2` Formulas

`PaperLib.Optimization.Control.IntegralControl.RelativeGainArray` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/IntegralControl/RelativeGainArray.lean) · 29 public theorems · 3 definitions · 530 lines

Flags: 1 formalization caveat

This module develops Bristol's relative gain array (RGA) $\Lambda(A) := A \odot (A^{-1})^{\mathsf{T}}$ for square matrices over commutative rings and fields, reusing `Matrix.hadamard` (`Mathlib.LinearAlgebra.Matrix.Hadamard`) and `Matrix.inv_inv_apply_self_eq_sub` (`TauCeti.LinearAlgebra.Matrix.SchurComplement`):

1. **Definition and evaluation API**: `PaperLib.Matrix.relativeGainArray` and `PaperLib.Matrix.relativeGainArray_apply`.
2. **Algebraic normalization and invariance properties**: row and column sums equal to `1` when `IsUnit A.det` (`PaperLib.Matrix.sum_row_relativeGainArray`, `PaperLib.Matrix.sum_col_relativeGainArray`), identity and nonsingular diagonal matrices (`PaperLib.Matrix.relativeGainArray_one`, `PaperLib.Matrix.relativeGainArray_diagonal`), transpose compatibility (`PaperLib.Matrix.relativeGainArray_transpose`), bijection reindexing and permutation-matrix equivariance (`PaperLib.Matrix.relativeGainArray_submatrix_equiv`, `PaperLib.Matrix.relativeGainArray_reindex`, `PaperLib.Matrix.relativeGainArray_permMatrix_mul`, `PaperLib.Matrix.relativeGainArray_mul_permMatrix`, `PaperLib.Matrix.relativeGainArray_permMatrix_mul_permMatrix`, `PaperLib.Matrix.relativeGainArray_mul_permMatrix_inv_diag`), and left/right nonsingular diagonal scaling invariance (`PaperLib.Matrix.relativeGainArray_diagonal_mul`, `PaperLib.Matrix.relativeGainArray_mul_diagonal`, `PaperLib.Matrix.relativeGainArray_diagonal_mul_diagonal`).
3. **Open-loop vs. closed-loop Schur-complement gain ratio over a field**: `PaperLib.Matrix.inv_apply_self_ne_zero`, `PaperLib.Matrix.schurComplement_ne_zero`, `PaperLib.Matrix.relativeGainArray_diag_mul_schurComplement`, and `PaperLib.Matrix.relativeGainArray_diag_eq_div_schurComplement`.
4. **Explicit `Fin 2` RGA formulas, sign criteria, and realizability**: `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero_eq_one_one`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_one_eq_one_zero`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero`, `PaperLib.Matrix.relativeGainArray_fin_two_one_one`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_one`, `PaperLib.Matrix.relativeGainArray_fin_two_one_zero`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero_add_zero_one`, ordered-field sign criteria (`PaperLib.Matrix.relativeGainArray_fin_two_zero_zero_pos_iff`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero_neg_iff`), and real positive-diagonal realizability (`PaperLib.Matrix.exists_fin_two_diag_pos_relativeGainArray_pos_and_neg`).

**Main declarations**

- `PaperLib.Matrix.relativeGainArray`, `PaperLib.Matrix.relativeGainArray_apply`.
- `PaperLib.Matrix.sum_row_relativeGainArray`, `PaperLib.Matrix.sum_col_relativeGainArray`, `PaperLib.Matrix.relativeGainArray_one`, `PaperLib.Matrix.relativeGainArray_transpose`, `PaperLib.Matrix.relativeGainArray_diagonal`, `PaperLib.Matrix.relativeGainArray_submatrix_equiv`, `PaperLib.Matrix.relativeGainArray_reindex`, `PaperLib.Matrix.relativeGainArray_permMatrix_mul`, `PaperLib.Matrix.relativeGainArray_mul_permMatrix`, `PaperLib.Matrix.relativeGainArray_permMatrix_mul_permMatrix`, `PaperLib.Matrix.relativeGainArray_mul_permMatrix_inv_diag`, `PaperLib.Matrix.relativeGainArray_diagonal_mul`, `PaperLib.Matrix.relativeGainArray_mul_diagonal`, `PaperLib.Matrix.relativeGainArray_diagonal_mul_diagonal`.
- `PaperLib.Matrix.inv_apply_self_ne_zero`, `PaperLib.Matrix.schurComplement_ne_zero`, `PaperLib.Matrix.relativeGainArray_diag_mul_schurComplement`, `PaperLib.Matrix.relativeGainArray_diag_eq_div_schurComplement`.
- `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero_eq_one_one`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_one_eq_one_zero`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero`, `PaperLib.Matrix.relativeGainArray_fin_two_one_one`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_one`, `PaperLib.Matrix.relativeGainArray_fin_two_one_zero`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero_add_zero_one`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero_pos_iff`, `PaperLib.Matrix.relativeGainArray_fin_two_zero_zero_neg_iff`, `PaperLib.Matrix.exists_fin_two_diag_pos_relativeGainArray_pos_and_neg`.

**Sources**: [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Johnson & Shapiro 1986](https://doi.org/10.1137/0607069), *Mathematical Aspects of the Relative Gain Array*; [Chu, Wang & Zhang 2010](https://doi.org/10.7153/mia-13-51), *Schur convexity and Hadamard's inequality*


### Zemouche–Boutayeb Componentwise Differential Mean Value Theorem

`PaperLib.Optimization.Control.IntegralQuadratic.MeanValue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/IntegralQuadratic/MeanValue.lean) · 5 public theorems · 2 definitions · 212 lines

Componentwise Differential Mean Value Theorem (DMV) for multivariate real-valued vector maps $F : (\iota \to \mathbb{R}) \to (\kappa \to \mathbb{R})$ on line segments and convex hulls, expressing finite differences $F(y_1) - F(y_2)$ in exact linear-parameter-varying (LPV) Jacobian form `dmvJacobian F s *ᵥ (y₁ - y₂)` evaluated at row-wise intermediate points $s_i \in \mathrm{conv}\{y_1, y_2\}$.

**Main definitions**

- `PaperLib.AdjointSensitivity.dmvJacobian`: row-wise Jacobian matrix whose `(i, j)` entry evaluates the `j`-th partial derivative of `F · i` at `s i`.

**Main results**

- `PaperLib.AdjointSensitivity.dmvJacobian_eq_sum`: double-sum expansion $\sum_{i \in \kappa} \sum_{j \in \iota} e_{\kappa}(i) e_{\iota}(j)^T \partial_{x_j} F_i(s_i)$.
- `PaperLib.AdjointSensitivity.exists_dmvJacobian_mulVec_of_differentiableOn`: Zemouche–Boutayeb DMV theorem for maps continuous on `convexHull ℝ {y₁, y₂}` and differentiable on `openSegment ℝ y₁ y₂`, yielding `s : κ → ι → ℝ` in `convexHull ℝ {y₁, y₂}` and in `openSegment ℝ y₁ y₂` (hence `s i ≠ y₁` and `s i ≠ y₂` whenever `y₁ ≠ y₂`) with `F y₁ - F y₂ = dmvJacobian F s *ᵥ (y₁ - y₂)`.
- `PaperLib.AdjointSensitivity.exists_dmvJacobian_mulVec`: global `Differentiable ℝ F` specialization.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Fazlyab, Ribeiro, Morari & Preciado 2018](https://doi.org/10.1137/17m1136845), *Analysis of Optimization Algorithms via Integral Quadratic Constraints: Nonstrongly Convex Problems*; [Lessard, Recht & Packard 2016](https://doi.org/10.1137/15m1009597), *Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints*


### Polytopic Matrix Intervals and Affine LMI Vertex Reduction

`PaperLib.Optimization.Control.IntegralQuadratic.Polytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/IntegralQuadratic/Polytope.lean) · 11 public theorems · 2 definitions · 409 lines

Entrywise matrix interval polytopes $\mathcal{G}_m^n(a, b) = \{M \in \mathbb{R}^{m \times n} \mid a_{ij} \le M_{ij} \le b_{ij}\}$, their extreme-point vertex sets $\mathcal{V}_{\mathcal{G}_m^n(a, b)}$, the multilinear convex-hull characterization $\mathcal{G}_m^n(a, b) = \mathrm{conv}(\mathcal{V})$, and exact finite vertex reduction for affine Linear Matrix Inequalities (LMIs).

**Main definitions**

- `PaperLib.Matrix.MatrixBox`: entrywise matrix interval $\mathcal{G}_m^n$ with `Membership` instance.
- `PaperLib.Matrix.MatrixBox.vertices`: vertex set where each entry lies in `{box.lower i j, box.upper i j}`.

**Main results**

- `PaperLib.Matrix.MatrixBox.convex`: convexity of `{M | M ∈ box}` in `Matrix m n ℝ`.
- `PaperLib.Matrix.MatrixBox.convexHull_vertices_eq`: exact identity `convexHull ℝ box.vertices = {M | M ∈ box}` whenever `∀ i j, box.lower i j ≤ box.upper i j`.
- `PaperLib.Matrix.MatrixBox.forall_mem_posSemidef_iff_vertices`, `PaperLib.Matrix.MatrixBox.forall_mem_posDef_iff_vertices`, `PaperLib.Matrix.MatrixBox.forall_mem_neg_posSemidef_iff_vertices`, `PaperLib.Matrix.MatrixBox.forall_mem_neg_posDef_iff_vertices`: necessary and sufficient finite vertex reduction for positive semidefinite and negative definite affine matrix inequalities over `box : MatrixBox m n`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Duan & Yu 2013](https://doi.org/10.1201/b15060), *LMIs in Control Systems*; [Lessard, Recht & Packard 2016](https://doi.org/10.1137/15m1009597), *Analysis and Design of Optimization Algorithms via Integral Quadratic Constraints*; [Mansouri, Manamanni, Guelton & Djemai 2008](https://doi.org/10.1016/j.nahs.2008.09.010), *Robust pole placement controller design in LMI region for uncertain and disturbed switched systems*


### Positive and Control Invariant Sets, Precursor Iteration, and Causal Disturbance Feedback

`PaperLib.Optimization.Control.InvariantSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InvariantSet.lean) · 103 public theorems · 14 definitions · 958 lines

Two foundational pillars of discrete-time robust control theory:

1. **Invariant sets and robust precursor fixed-point iterations (`namespace Dynamics`)**: positive, robust positive, control, and robust control invariant set predicates on arbitrary types `X`, `U`, `W`; singleton/zero recovery bridges; constraint and disturbance monotonicity; closure under arbitrary unions; state-feedback policy bridges; autonomous and controlled robust precursor operators and decreasing fixed-point iterations; stabilization, exact fixed-point iff, and `IsGreatest` maximality; plus `[Nontrivial]` positive/negative witnesses on `Fin 2 → ℚ`.
2. **Linear uncertain trajectories and Goulart–Kerrigan–Maciejowski causal disturbance feedback (`namespace Matrix`)**: recursive linear uncertain state trajectories `Matrix.disturbanceTrajectory` over semirings and commutative rings, strict causality, time-shift semigroup identities, linearity, variation-of-constants convolution unwinding, exact bridges to `Matrix.controlTrajectory` and `PaperLib.Dynamics.stateRollout`, causal affine disturbance-feedback policies `Matrix.causalDisturbanceFeedback`, nominal trajectories and disturbance sensitivity matrices, explicit parameterized state unwinding, and exact equivalence with closed-loop affine state-feedback laws $u_k = K x_k + b_k$.

**Main declarations**

- `Dynamics.IsPositiveInvariantSet`, `Dynamics.IsRobustPositiveInvariantSet`, `Dynamics.IsControlInvariantSet`, `Dynamics.IsRobustControlInvariantSet`, `Dynamics.isRobustPositiveInvariantSet_singleton_iff`, `Dynamics.isRobustPositiveInvariantSet_singleton_zero_iff`, `Dynamics.isRobustControlInvariantSet_singleton_iff`, `Dynamics.isRobustControlInvariantSet_singleton_zero_iff`, `Dynamics.IsRobustPositiveInvariantSet.isRobustControlInvariantSet_of_policy`.
- `Dynamics.robustPrecursorAut`, `Dynamics.robustPrecursorAutIter`, `Dynamics.robustPrecursorAutIter_antitone`, `Dynamics.robustPrecursorAutIter_succ_eq_iff`, `Dynamics.isGreatest_robustPrecursorAutIter_of_succ_eq`, `Dynamics.robustPrecursorCtrl`, `Dynamics.robustPrecursorCtrlIter`, `Dynamics.robustPrecursorCtrlIter_antitone`, `Dynamics.robustPrecursorCtrlIter_succ_eq_iff`, `Dynamics.isGreatest_robustPrecursorCtrlIter_of_succ_eq`, `Dynamics.robustPrecursorAutIter_subset_robustPrecursorCtrlIter`.
- `Matrix.disturbanceTrajectory`, `Matrix.disturbanceTrajectory_congr`, `Matrix.disturbanceTrajectory_add_time`, `Matrix.disturbanceTrajectory_add_one_eq_shift`, `Matrix.disturbanceTrajectory_zero_disturbance_eq_controlTrajectory`, `Matrix.disturbanceTrajectory_eq_controlTrajectory_add_controlTrajectory`, `Matrix.disturbanceTrajectory_eq_stateRollout`, `Matrix.disturbanceTrajectory_eq_pow_add_sum`.
- `Matrix.causalDisturbanceFeedback`, `Matrix.nominalDisturbanceTraj`, `Matrix.disturbanceSensitivityMatrix`, `Matrix.disturbanceTrajectory_causalDisturbanceFeedback_eq`, `Matrix.closedLoopFeedbackOffset`, `Matrix.closedLoopFeedbackGain`, `Matrix.disturbanceTrajectory_closedLoopFeedback_eq`, `Matrix.closedLoopStateFeedback_eq_causalDisturbanceFeedback`.

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Goulart, Kerrigan & Maciejowski 2006](https://doi.org/10.1016/j.automatica.2005.08.023), *Optimization over state feedback policies for robust control with constraints*; [Mayne, Rawlings, Rao & Scokaert 2000](https://doi.org/10.1016/s0005-1098(99)00214-9), *Constrained model predictive control: Stability and optimality*; [Kurzhanski & Varaiya 2002](https://doi.org/10.1080/1055678021000012426), *On Ellipsoidal Techniques for Reachability Analysis. Part I: External Approximations*


### Maximal Positive Invariant Sets

`PaperLib.Optimization.Control.InvariantTube.MaxInvariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InvariantTube/MaxInvariant.lean) · 25 public theorems · 1 definitions · 390 lines

Theory of the maximal positive invariant subset $\mathcal{O}_\infty(g, \mathbb{X})$ of a constraint set $\mathbb{X}$ under an autonomous discrete-time map $g : X \to X$ under standard Lean axioms, built directly on `Dynamics.IsPositiveInvariantSet`:

1. **Definition and order-theoretic maximality**: `PaperLib.Dynamics.maxPositiveInvariantSet` as the union of all positive invariant subsets of `𝕏` under `g`, `IsPositiveInvariantSet` closure, and the `IsGreatest` characterization.
2. **Orbit characterization and structural preservation**: infinite-horizon forward-iterate characterization `∀ k : ℕ, g^[k] x ∈ 𝕏` and `⋂ k : ℕ, (g^[k]) ⁻¹' 𝕏`, fixed-point membership, monotonicity in `𝕏`, closedness under continuous maps, compactness in `T2Space`, convexity under affine maps `x ↦ Φ x + c`, and algebraic rewriting of affine closed-loop feedback steps on `EuclideanSpace ℝ n` (plus a `Matrix.mulVec` form over arbitrary rings).
3. **Concrete `EuclideanSpace ℝ (Fin 2)` examples**: contracting (`s ↦ (1 / 2 : ℝ) • s`, yielding `Metric.closedBall 0 1`) and expanding (`s ↦ (2 : ℝ) • s`, collapsing to `{0}`) witnesses on the closed unit ball `Metric.closedBall 0 1` in `EuclideanSpace ℝ (Fin 2)`.

**Main definitions**

- `PaperLib.Dynamics.maxPositiveInvariantSet`: the maximal positive invariant subset $\mathcal{O}_\infty(g, \mathbb{X})$ of `𝕏` under `g`.

**Main results**

- `PaperLib.Dynamics.maxPositiveInvariantSet_def`, `PaperLib.Dynamics.mem_maxPositiveInvariantSet_iff`, `PaperLib.Dynamics.isPositiveInvariantSet_maxPositiveInvariantSet`, `PaperLib.Dynamics.subset_maxPositiveInvariantSet_of_isPositiveInvariantSet`, `PaperLib.Dynamics.isGreatest_maxPositiveInvariantSet`.
- `PaperLib.Dynamics.maxPositiveInvariantSet_subset_init`, `PaperLib.Dynamics.step_mem_maxPositiveInvariantSet`, `PaperLib.Dynamics.iterate_mem_maxPositiveInvariantSet`, `PaperLib.Dynamics.mem_maxPositiveInvariantSet_iff_forall_iterate`, `PaperLib.Dynamics.maxPositiveInvariantSet_eq_iInter_preimage`, `PaperLib.Dynamics.mem_maxPositiveInvariantSet_of_fixed`, `PaperLib.Dynamics.maxPositiveInvariantSet_mono`, `PaperLib.Dynamics.maxPositiveInvariantSet_empty`, `PaperLib.Dynamics.maxPositiveInvariantSet_inter`, `PaperLib.Dynamics.maxPositiveInvariantSet_iInter`, `PaperLib.Dynamics.maxPositiveInvariantSet_eq_self_of_mapsTo`.
- `PaperLib.Dynamics.isClosed_maxPositiveInvariantSet`, `PaperLib.Dynamics.isCompact_maxPositiveInvariantSet`, `PaperLib.Dynamics.convex_maxPositiveInvariantSet`, `PaperLib.Dynamics.affine_closedLoop_mulVec_eq`, `PaperLib.Dynamics.affine_closedLoop_step_eq`, `PaperLib.Dynamics.isCompact_maxPositiveInvariantSet_affine_closedLoop`, `PaperLib.Dynamics.convex_maxPositiveInvariantSet_affine_closedLoop`.
- `PaperLib.Dynamics.maxPositiveInvariantSet_contracting_fin_two`, `PaperLib.Dynamics.maxPositiveInvariantSet_expanding_fin_two`.

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Mayne, Seron & Raković 2004](https://doi.org/10.1016/j.automatica.2004.08.019), *Robust model predictive control of constrained linear systems with bounded disturbances*


### Minimal Robust Positive Invariant (RPI) Set

`PaperLib.Optimization.Control.InvariantTube.MinimalRPI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InvariantTube/MinimalRPI.lean) · 24 public theorems · 1 definitions · 518 lines

Theory of the minimal robust positive invariant (mRPI) set $F_\infty(\Phi, W)$ for a Schur-stable linear transition matrix $\Phi \in \mathbb{R}^{n \times n}$ under bounded additive disturbances $w_k \in W \subseteq \mathbb{R}^n$:

**Main definitions**

- `PaperLib.Matrix.minimalRPI`: minimal robust positive invariant set $F_\infty(\Phi, W)$ of infinite disturbance response sums $\sum_{k=0}^\infty \Phi^k w_k$.

**Main results**

- `PaperLib.Matrix.minimalRPI_def`, `PaperLib.Matrix.mem_minimalRPI_iff`.
- `PaperLib.Matrix.exists_norm_pow_toEuclideanLin_le`, `PaperLib.Matrix.exists_uniform_norm_pow_toEuclideanLin_le`, `PaperLib.Matrix.summable_pow_toEuclideanLin_of_isSchurStable`.
- `PaperLib.Matrix.minimalRPI_empty`, `PaperLib.Matrix.minimalRPI_singleton_zero`, `PaperLib.Matrix.minimalRPI_nonempty`, `PaperLib.Matrix.zero_mem_minimalRPI`, `PaperLib.Matrix.minimalRPI_mono`, `PaperLib.Matrix.mem_minimalRPI_step`, `PaperLib.Matrix.subset_minimalRPI_of_zero_mem`, `PaperLib.Matrix.image_add_minimalRPI_eq`, `PaperLib.Matrix.isRobustPositiveInvariantSet_minimalRPI`, `PaperLib.Matrix.isBounded_minimalRPI`, `PaperLib.Matrix.isCompact_minimalRPI`, `PaperLib.Matrix.isClosed_minimalRPI`, `PaperLib.Matrix.convex_minimalRPI`, `PaperLib.Matrix.zero_mem_interior_minimalRPI`, `PaperLib.Matrix.minimalRPI_subset_of_isRobustPositiveInvariantSet`, `PaperLib.Matrix.exists_isMaxOn_inner_minimalRPI`, `PaperLib.Matrix.le_sSup_inner_minimalRPI`.
- `PaperLib.Matrix.minimalRPI_half_closedBall_one`, `PaperLib.Matrix.not_isSchurStable_one_fin_two_minimalRPI`.

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Schneider 1993](https://doi.org/10.1017/cbo9780511526282), *Convex Bodies: The Brunn–Minkowski Theory*; [Mayne, Seron & Raković 2004](https://doi.org/10.1016/j.automatica.2004.08.019), *Robust model predictive control of constrained linear systems with bounded disturbances*


### Quadratic Forms on Euclidean Space and Positive-Definite Stabilizing DARE Theory

`PaperLib.Optimization.Control.InvariantTube.QuadraticRiccati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InvariantTube/QuadraticRiccati.lean) · 33 public theorems · 1 definitions · 680 lines

This module develops real matrix quadratic forms `PaperLib.Matrix.quadForm` on `EuclideanSpace ℝ n` together with their calculus, convexity, and positive-definite stabilizing discrete-time algebraic Riccati equation (DARE) theory. All results are proved under standard Lean axioms:

1. **Quadratic forms on `EuclideanSpace ℝ n`**: definition `PaperLib.Matrix.quadForm`, bridges to `Matrix.toQuadraticForm'` and `dotProduct`, algebraic linearity (`0`, `-`, `+`, `•`), semidefinite/definite positivity and uniform quadratic bounds via `TauCeti.exists_uniform_quadratic_bounds`, Fréchet derivative, gradient, arbitrary-order `ContDiff ℝ k`, `ConvexOn`, and `StrongConvexOn` (including empty index types `IsEmpty n`), as well as separable sums on `EuclideanSpace ℝ (n ⊕ m)`.
2. **Stabilizing DARE under `Q.PosDef`, `R.PosDef`, and `IsStabilizable`**: observability from full-rank Gram factorizations `Q = Lᵀ * L`, existence and uniqueness of the stabilizing DARE solution `PaperLib.Matrix.existsUnique_isStabilizingDARE_of_posDef`, strict positive definiteness `PaperLib.Matrix.posDef_of_isStabilizingDARE`, closed-loop Lyapunov identity `PaperLib.Matrix.closedLoop_lyapunov_eq_of_isStabilizingDARE`, and one-step terminal-cost cancellation `PaperLib.Matrix.quadForm_dare_one_step_eq_zero`.
3. **Concrete `Fin 2` witnesses**: positive golden-ratio DARE and `2`-strong-convexity witness alongside negative semidefinite-not-definite and indefinite nonconvex witnesses.

**Main definitions**

- `PaperLib.Matrix.quadForm`: real quadratic form `⟪x, Q x⟫_ℝ` on `EuclideanSpace ℝ n`.

**Main results**

- `PaperLib.Matrix.quadForm_def`, `PaperLib.Matrix.quadForm_apply`, `PaperLib.Matrix.quadForm_eq_toQuadraticForm'`, `PaperLib.Matrix.quadForm_eq_dotProduct`, `PaperLib.Matrix.quadForm_zero`, `PaperLib.Matrix.quadForm_neg`, `PaperLib.Matrix.quadForm_add`, `PaperLib.Matrix.quadForm_smul`, `PaperLib.Matrix.quadForm_sub`, `PaperLib.Matrix.quadForm_transpose`, `PaperLib.Matrix.quadForm_transpose_mul_mul`, `PaperLib.Matrix.quadForm_nonneg`, `PaperLib.Matrix.quadForm_pos`, `PaperLib.Matrix.quadForm_eq_zero_iff`, `PaperLib.Matrix.exists_pos_mul_norm_sq_le_quadForm`, `PaperLib.Matrix.exists_quadForm_le_pos_mul_norm_sq`.
- `PaperLib.Matrix.hasFDerivAt_quadForm_sub`, `PaperLib.Matrix.hasGradientAt_quadForm_sub`, `PaperLib.Matrix.contDiff_quadForm_sub`, `PaperLib.Matrix.convexOn_quadForm_sub`, `PaperLib.Matrix.strongConvexOn_quadForm_sub`, `PaperLib.Matrix.quadForm_fromBlocks`, `PaperLib.Matrix.hasGradientAt_quadForm_sum`, `PaperLib.Matrix.contDiff_quadForm_sum`, `PaperLib.Matrix.strongConvexOn_quadForm_sum`.
- `PaperLib.Matrix.isObservable_of_transpose_mul_self_posDef`, `PaperLib.Matrix.existsUnique_isStabilizingDARE_of_posDef`, `PaperLib.Matrix.posDef_of_isStabilizingDARE`, `PaperLib.Matrix.closedLoop_lyapunov_eq_of_isStabilizingDARE`, `PaperLib.Matrix.quadForm_dare_one_step_eq_zero`.
- `PaperLib.Matrix.goldenRatio_dare_quadForm_witness_fin_two`, `PaperLib.Matrix.not_strongConvexOn_quadForm_diagonal_fin_two`, `PaperLib.Matrix.not_convexOn_quadForm_diagonal_fin_two`.

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Horn & Johnson 1985](https://doi.org/10.1017/cbo9780511810817), *Matrix Analysis*; [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Bini, Iannazzo & Meini 2011](https://doi.org/10.1137/1.9781611972092), *Numerical Solution of Algebraic Riccati Equations*; [Mayne, Seron & Raković 2004](https://doi.org/10.1016/j.automatica.2004.08.019), *Robust model predictive control of constrained linear systems with bounded disturbances*


### General Non-Affine CLF Completion of Squares and Cardano--Lyapunov Inverse Optimality

`PaperLib.Optimization.Control.InverseOptimality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InverseOptimality/Basic.lean) · 39 public theorems · 9 definitions · 1,064 lines

This module establishes the general infinite-horizon completion-of-squares framework for non-affine control Lyapunov functions (CLFs) together with the Cardano--Lyapunov inverse optimal controller for depressed-cubic CLF structures:

1. **Extended-nonnegative weights and infinite-horizon completion of squares**: `Dynamics.invNonneg`, `Dynamics.IsCLFTrajectory`, `Dynamics.IsCLFTrajectory.of_hasFDerivAt`, the class-$\mathcal{K}_\infty$ asymptotic decay lemma `Dynamics.tendsto_zero_of_hasDerivAt_le_neg_classKInf`, and the general `ℝ≥0∞` infinite-horizon dissipation identity `Dynamics.lintegral_cost_eq_of_isCLFTrajectory` handling degenerate origin weights where $R(0) = +\infty$.
2. **Cardano--Lyapunov inverse optimal feedback for depressed-cubic CLFs** ($\dot{V}(u) = \phi(u) + \beta(u) v + v^3$): `Dynamics.cardanoLyapunovQ`, `Dynamics.cardanoLyapunovKappa`, `Dynamics.cardanoLyapunovOptKappa`, `Dynamics.cardanoInvWeight`, `Dynamics.cardanoStateCost`, `Dynamics.cardanoStageCost`, `Dynamics.cardanoCost`, closed-loop class-$\mathcal{K}_\infty$ dissipation, joint continuity, stage-cost positive definiteness and infinite zero-state control penalty, and inverse optimality with almost-everywhere uniqueness via `Real.cardanoRoot`.

**Main declarations**

- `Dynamics.invNonneg`, `Dynamics.IsCLFTrajectory`, `Dynamics.IsCLFTrajectory.of_hasFDerivAt`, `Dynamics.tendsto_zero_of_hasDerivAt_le_neg_classKInf`, `Dynamics.lintegral_cost_eq_of_isCLFTrajectory`.
- `Dynamics.cardanoLyapunovQ`, `Dynamics.cardanoLyapunovKappa`, `Dynamics.cardanoLyapunovOptKappa`, `Dynamics.cardanoInvWeight`, `Dynamics.cardanoStateCost`, `Dynamics.cardanoStageCost`, `Dynamics.cardanoCost`, `Dynamics.cardanoLyapunovOptKappa_cubic_eq`, `Dynamics.cardanoLyapunovOptKappa_dissipation_le`, `Dynamics.continuous_cardanoLyapunovOptKappa`, `Dynamics.cardanoStageCost_pos_of_ne`, `Dynamics.tendsto_invNonneg_cardanoInvWeight_atTop`, `Dynamics.depressedCubic_cardano_eq_zero_iff`, `Dynamics.cardanoCost_eq_add_excess`, `Dynamics.cardanoCost_minimal`, `Dynamics.cardanoCost_eq_iff_ae_eq`.

**Literature-linked results**

- *theorem, close match* — Proves continuity of the Cardano-Lyapunov feedback law, exact completion-of-squares excess identity, global inverse optimality, and almost-everywhere uniqueness of the optimal control. (5 declarations; Freeman & Kokotovic 1996; Sontag 1989)

**Sources**: [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Coron 2009](https://doi.org/10.1090/surv/136), *Control and Nonlinearity*; [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*; [Freeman & Kokotovic 1996](https://doi.org/10.1137/s0363012993258732), *Inverse Optimality in Robust Stabilization*; [Sontag 1989](https://doi.org/10.1016/0167-6911(89)90028-5), *A ‘universal’ construction of Artstein's theorem on nonlinear stabilization*


### Quadratic CLF Inverse Optimality, Minimum-Modulus Switching, and Witnesses

`PaperLib.Optimization.Control.InverseOptimality.Quadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/InverseOptimality/Quadratic.lean) · 39 public theorems · 9 definitions · 1,007 lines

This module develops inverse optimal stabilization and control-effort reduction for quadratic control Lyapunov functions ($\dot{V}(u) = \phi(u) + \beta(u) v - v^2$) together with concrete non-vacuity and hypothesis-sharpness witnesses:

1. **Quadratic CLF inverse optimality and minimum-modulus switching**: `Dynamics.quadLyapunovTheta`, `Dynamics.quadLyapunovKappa`, `Dynamics.quadLyapunovOptKappa`, `Dynamics.quadLyapunovDualKappa`, `Dynamics.quadLyapunovSwitchKappa`, `Dynamics.quadInvWeight`, `Dynamics.quadStateCost`, `Dynamics.quadStageCost`, `Dynamics.quadCost`, closed-form square-root and rationalized switching formulas, exact input-modulus comparisons, continuity off $\{\beta = 0\}$ and jump discontinuity along $\{\beta = 0\}$, stage-cost positive definiteness and infinite zero-state penalty, and complete almost-everywhere minimizer characterization.
2. **Concrete non-vacuity and hypothesis-sharpness witnesses**: explicit closed-form scalar trajectories witnessing joint satisfiability of all hypotheses in both the Cardano--Lyapunov and quadratic switching inverse-optimality theorems (with a 4x control-effort reduction), together with counterexamples illustrating failure of state-cost nonnegativity at `m = 1` (below the gain lower bound), failure of depressed-cubic root uniqueness when `0 < α vVal ∨ β = 0` fails, and failure of switching modulus minimality at `m = 0`.

**Main declarations**

- `Dynamics.quadLyapunovTheta`, `Dynamics.quadLyapunovKappa`, `Dynamics.quadLyapunovOptKappa`, `Dynamics.quadLyapunovDualKappa`, `Dynamics.quadLyapunovSwitchKappa`, `Dynamics.quadInvWeight`, `Dynamics.quadStateCost`, `Dynamics.quadStageCost`, `Dynamics.quadCost`.
- `Dynamics.quadLyapunovOptKappa_eq`, `Dynamics.quadLyapunovDualKappa_eq`, `Dynamics.quadLyapunovOptKappa_eq_half`, `Dynamics.quadLyapunovDualKappa_eq_half`, `Dynamics.quadLyapunovOptKappa_quad_eq`, `Dynamics.quadLyapunovDualKappa_quad_eq`, `Dynamics.quadLyapunovSwitchKappa_quad_eq`, `Dynamics.quad_dissipation_le_of_quad_eq`, `Dynamics.quadStageCost_pos_of_ne`, `Dynamics.tendsto_invNonneg_quadInvWeight_atTop`, `Dynamics.quadLyapunovSwitchKappa_eq_rational`, `Dynamics.abs_quadLyapunovSwitchKappa_eq_min`, `Dynamics.continuousAt_quadLyapunovSwitchKappa_of_ne`, `Dynamics.not_continuousAt_quadLyapunovSwitchKappa_of_zero`, `Dynamics.quadCost_eq_add_excess`, `Dynamics.quadCost_minimal`, `Dynamics.quadCost_eq_iff_ae_mem`.
- `Dynamics.cardanoCLFWitness_trajectory`, `Dynamics.quadSwitchCLFWitness_trajectories`, `Dynamics.sharpness_cardanoStateCost_m_lt_two`, `Dynamics.sharpness_quadStateCost_m_lt_two`, `Dynamics.sharpness_depressedCubic_two_roots_of_degenerate`, `Dynamics.sharpness_quadLyapunovSwitchKappa_m_zero`.

**Literature-linked results**

- *theorem, close match* — Proves strict control-effort reduction of minimum-modulus switching, completion-of-squares excess decomposition, and global inverse optimality for quadratic CLFs. (5 declarations; Freeman & Kokotovic 1996; Sontag 1989)

**Sources**: [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Coron 2009](https://doi.org/10.1090/surv/136), *Control and Nonlinearity*; [Vidyasagar 2002](https://doi.org/10.1137/1.9780898719185), *Nonlinear Systems Analysis*; [Freeman & Kokotovic 1996](https://doi.org/10.1137/s0363012993258732), *Inverse Optimality in Robust Stabilization*; [Sontag 1989](https://doi.org/10.1016/0167-6911(89)90028-5), *A ‘universal’ construction of Artstein's theorem on nonlinear stabilization*


### Continuous-Time Kazantzis–Kravaris/Luenberger (KKL) Observers and $H_2$ Norm

`PaperLib.Optimization.Control.KKLObserver` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/KKLObserver.lean) · 52 public theorems · 16 definitions · 1,464 lines

This module develops continuous-time Kazantzis–Kravaris/Luenberger (KKL) observer theory on finite-dimensional real Euclidean spaces `EuclideanSpace ℝ (Fin n)`, `EuclideanSpace ℝ (Fin m)`, and `EuclideanSpace ℝ (Fin nz)`, together with the continuous-time LTI $H_2$ norm via the infinite-horizon controllability Gramian:

1. **KKL immersion PDE and observer error dynamics**:
- `Dynamics.IsKKLImmersion`: first-order partial differential equation `Df(x) ↦ DT(x)(f x) = A T(x) + B h(x)` on a state domain `𝒳 ⊆ EuclideanSpace ℝ (Fin n)`.
- `Dynamics.hasDerivAt_comp_isKKLImmersion` and `Dynamics.hasDerivAt_kklObserverError`: trajectory differentiation along `x' = f(x)` and linear error dynamics `(z - T ∘ x)' = A (z - T ∘ x)` for the KKL observer `z' = A z + B h(x)`.
- `Dynamics.exists_l2_opNorm_kklObserverError_le`, `Dynamics.tendsto_kklObserverError_atTop_zero`, and `Dynamics.norm_stateEstimate_sub_le`: exponential convergence of observer error under Hurwitz stability of `A` and Lipschitz state-reconstruction error bounds for `S ∘ z`.
2. **Continuous-time LTI $H_2$ norm via the infinite controllability Gramian**:
- `Dynamics.ltiH2NormSq` and `Dynamics.ltiH2Norm`: trace of `Matrix.infiniteControllabilityGramian A B` and its square root, nonnegativity under Hurwitz stability (`Dynamics.ltiH2NormSq_nonneg_of_isHurwitzStable`), and the exact closed-form diagonal $H_2$-norm formula `Dynamics.ltiH2NormSq_neg_diagonal` for `A = -Matrix.diagonal d` with `d i > 0`.
3. **Improper-integral KKL immersion formula**:
- `Dynamics.kklIntegralImmersion`: backward improper Bochner integral `ξ ↦ ∫ s in Set.Iic 0, exp ((-s) • A) *ᵥ (B *ᵥ h (Φ s ξ))`.
- `Dynamics.hasFDerivAt_kklIntegralImmersion` and `Dynamics.isKKLImmersion_kklIntegralImmersion`: dominated differentiation under the improper integral sign and flow-semigroup verification of the KKL PDE on `Set.univ` when `A` has exponential decay rate `lamA > 0` dominating the backward flow sensitivity growth rate `μ < lamA`.
4. **Backward exit time, backward distinguishability, and concrete witnesses**:
- `Dynamics.backwardExitTime` and `Dynamics.IsBackwardDistinguishable`: `EReal`-valued backward exit time from an open set `U` and backward `𝒪`-distinguishability with time margin `ε > 0`.
- `Dynamics.kkl_linear_benchmark_witness` and `Dynamics.kkl_integral_immersion_rotational_witness`: concrete 2D Hurwitz controllable KKL observer with exact Sylvester PDE solution, exact $H_2$ norm `√(5 / 12)`, Lipschitz left-inverse, backward distinguishability, and exponential observer convergence, alongside a 2D rotational flow witness for the improper-integral immersion theorem.

**Main declarations**

- `Dynamics.IsKKLImmersion`, `Dynamics.isKKLImmersion_def`, `Dynamics.isKKLImmersion_iff`, `Dynamics.hasDerivAt_comp_isKKLImmersion`, `Dynamics.hasDerivAt_kklObserverError`, `Dynamics.exists_l2_opNorm_kklObserverError_le`, `Dynamics.tendsto_kklObserverError_atTop_zero`, `Dynamics.norm_stateEstimate_sub_le`.
- `Dynamics.ltiH2NormSq`, `Dynamics.ltiH2NormSq_def`, `Dynamics.ltiH2Norm`, `Dynamics.ltiH2Norm_def`, `Dynamics.ltiH2Norm_nonneg`, `Dynamics.sq_ltiH2Norm`, `Dynamics.ltiH2NormSq_nonneg_of_isHurwitzStable`, `Dynamics.ltiH2NormSq_neg_diagonal`, `Dynamics.ltiH2Norm_neg_diagonal`.
- `Dynamics.kklIntegralImmersion`, `Dynamics.kklIntegralImmersion_def`, `Dynamics.hasFDerivAt_kklIntegralImmersion`, `Dynamics.isKKLImmersion_kklIntegralImmersion`.
- `Dynamics.backwardExitTime`, `Dynamics.backwardExitTime_def`, `Dynamics.backwardExitTime_eq_bot_iff`, `Dynamics.IsBackwardDistinguishable`, `Dynamics.isBackwardDistinguishable_def`, `Dynamics.isBackwardDistinguishable_iff`, `Dynamics.isBackwardDistinguishable_univ_iff`, `Dynamics.kkl_linear_benchmark_witness`, `Dynamics.kkl_integral_immersion_rotational_witness`.

**Sources**: [Isidori 1999](https://doi.org/10.1007/bfb0109765), *Nonlinear control systems*; [Coron 2009](https://doi.org/10.1090/surv/136), *Control and Nonlinearity*; [Andrieu & Praly 2006](https://doi.org/10.1137/040617066), *On the Existence of a Kazantzis–Kravaris/Luenberger Observer*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*


### Discrete-Time Kalman Filtering, Riccati Duality, and Schur-Complement LMIs

`PaperLib.Optimization.Control.KalmanRiccati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/KalmanRiccati.lean) · 49 public theorems · 7 definitions · 1,100 lines

Foundational theory for the discrete-time Kalman filter error covariance recursion, its exact transposition duality with discrete-time LQR Riccati equations, the noiseless (`R = 0`) algebraic Riccati lower bound, and Schur-complement / Woodbury linear matrix inequality (LMI) equivalences on canonical real `Matrix` carriers:

1. **Kalman filter covariance recursion and LQR duality**: innovation covariance `Matrix.kalmanInnovationCov`, Kalman gain `Matrix.kalmanGain`, posterior covariance update `Matrix.kalmanCovUpdate`, one-step prior covariance propagation `Matrix.kalmanCovStep`, Joseph stabilized form, Loewner monotonicity, and exact duality `Matrix.kalmanCovStep F H Q R Sigma = Matrix.riccatiStep Fᵀ Hᵀ Q R Sigma`.
2. **Steady-state Kalman DARE and dissipation upper bound**: `Matrix.IsStabilizingKalmanDARE`, `Matrix.kalmanSteadyCov`, existence, uniqueness, and strict positivity under detectability of `(F, H)` and stabilizability of `(F, Q^{1/2})`, and the fundamental implication that any positive-semidefinite solution to the one-step Riccati dissipation inequality `kalmanCovStep F H Q R Sigma ≤ Sigma` upper-bounds `kalmanSteadyCov F H Q R ≤ Sigma`.
3. **Noiseless Kalman DARE (`R = 0`) and universal steady-state lower bound**: `Matrix.IsStabilizingNoiselessKalmanDARE`, uniqueness of stabilizing solutions, and the universal Loewner lower bound `Sigma0 ≤ SigmaR` comparing any noiseless DARE fixed point against any stabilizing noisy steady-state covariance (`R ≥ 0`).
4. **Non-commutative Woodbury matrix-inversion identities and Schur-complement LMIs**: exact identities `L⁻¹ - (L + L * Ups * L)⁻¹ = (L + Ups⁻¹)⁻¹` and `L⁻¹ - (L + L * Ups * L)⁻¹ = Ups * (1 + L * Ups)⁻¹`, together with exact Schur-complement equivalences for both the Riccati dissipation LMI and the single-step covariance lower-bound LMI.

**Main declarations**

- `Matrix.kalmanInnovationCov`, `Matrix.kalmanGain`, `Matrix.kalmanCovUpdate`, `Matrix.kalmanCovStep`, `Matrix.kalmanCovStep_eq_riccatiStep`, `Matrix.kalmanCovUpdate_eq_joseph`, `Matrix.posSemidef_kalmanCovUpdate`, `Matrix.posSemidef_kalmanCovStep`, `Matrix.posSemidef_kalmanCovStep_sub_kalmanCovStep`.
- `Matrix.IsStabilizingKalmanDARE`, `Matrix.kalmanSteadyCov`, `Matrix.isStabilizingKalmanDARE_iff_isStabilizingDARE`, `Matrix.eq_of_isStabilizingKalmanDARE`, `Matrix.existsUnique_isStabilizingKalmanDARE`, `Matrix.isStabilizingKalmanDARE_kalmanSteadyCov`, `Matrix.posSemidef_sub_of_kalmanCovStep_le`, `Matrix.posSemidef_kalmanSteadyCov_sub_of_kalmanCovStep_le`.
- `Matrix.IsStabilizingNoiselessKalmanDARE`, `Matrix.posSemidef_sub_noiseless_of_kalmanCovStep_eq`, `Matrix.posSemidef_sub_noiseless_of_isStabilizingKalmanDARE`, `Matrix.eq_of_isStabilizingNoiselessKalmanDARE`.
- `Matrix.inv_add_inv_eq_inv_sub`, `Matrix.inv_sub_inv_mul_eq`, `Matrix.posSemidef_fromBlocks₂₂_iff`, `Matrix.posSemidef_kalmanUtilityLMI_iff`, `Matrix.posSemidef_kalmanPrivacyLMI_iff`.

**Sources**: [Lasiecka & Triggiani 1991](https://doi.org/10.1007/bfb0006880), *Differential and Algebraic Riccati Equations with Application to Boundary/Point Control Problems: Continuous Theory and Approximation Theory*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Laub 1979](https://doi.org/10.1109/tac.1979.1102178), *A Schur method for solving algebraic Riccati equations*; [Ran & Vreugdenhil 1988](https://doi.org/10.1016/0024-3795(88)90125-5), *Existence and comparison theorems for algebraic Riccati equations for continuous- and discrete-time systems*; [Costa & Marques 1999](https://doi.org/10.1007/pl00009849), *Maximal and Stabilizing Hermitian Solutions for Discrete-Time Coupled Algebraic Riccati Equations*


### The Kalman–Yakubovich–Popov LMI Theorem for SISO Systems

`PaperLib.Optimization.Control.KalmanYakubovichPopov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/KalmanYakubovichPopov.lean) · 4 public theorems · 6 definitions · 1,334 lines

This module proves the strict finite-dimensional Kalman–Yakubovich–Popov (KYP) Linear Matrix Inequality (LMI) theorem under standard Lean axioms without requiring controllability or observability assumptions:

1. **Hahn–Banach LMI duality**: open-cone separation of the negative positive-definite cone `{Z | (-Z).PosDef}` from the affine KYP range in the space of symmetric `(n ⊕ Unit)` matrices.
2. **Skew-symmetric spectral factorization and frequency-domain contradiction**: spectral factorization of a dual positive-semidefinite witness `W = V Vᵀ`, range-kernel reduction producing a skew-symmetric generator `Xtilde * Ω = A * Xtilde + B * uhatᵀ`, and Hermitian eigendecomposition of `j Ω` contradicting `∀ ω, Re W(jω) < γ`.
3. **Strict and Lyapunov-perturbed KYP LMI theorems**: `Matrix.exists_posDef_kyp_strict_of_hurwitz_freq_lt`, `Matrix.exists_posDef_kyp_of_hurwitz_freq_lt`, quadratic dissipation `Matrix.dotProduct_kyp_le_neg_mul`, and concrete `Fin 2` active and Nyquist-threshold sharpness witnesses (`Matrix.kyp_finTwo_witnesses`).

**Main declarations**

- `Matrix.exists_posDef_kyp_strict_of_hurwitz_freq_lt`, `Matrix.exists_posDef_kyp_of_hurwitz_freq_lt`, `Matrix.dotProduct_kyp_le_neg_mul`.
- `Matrix.kyp_finTwo_witnesses`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*; [Kalman 1963](https://doi.org/10.1073/pnas.49.2.201), *Lyapunov Functions for the Problem of Lur'e in Automatic Control*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*; [Anderson 1967](https://doi.org/10.1137/0305011), *A System Theory Criterion for Positive Real Matrices*; [Rantzer 2015](https://doi.org/10.1109/tac.2015.2465571), *On the Kalman-Yakubovich-Popov Lemma for Positive Systems*


### Kelley Second-Order Needle-Pulse Variation Limit

`PaperLib.Optimization.Control.KelleyVariation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/KelleyVariation.lean) · 20 public theorems · 3 definitions · 1,380 lines

Second-order needle-pulse perturbation expansion and variational limit inequality (`Dynamics.kelley_secondOrder_limit`) along interior singular arcs of control-affine Mayer optimal control problems `x'(t) = Q(x(t)) + u(t) • P(x(t))` in finite-dimensional real inner product spaces.

**Main declarations**

- `Dynamics.kelleyPulse`, `Dynamics.kelleyPulse_def`, `Dynamics.kelleyPulse_apply`, `Dynamics.abs_kelleyPulse_le_one`, `Dynamics.kelleyPulse_eq_zero_of_notMem`, `Dynamics.stronglyMeasurable_kelleyPulse`.
- `Dynamics.kelleyHat`, `Dynamics.kelleyHat_def`, `Dynamics.kelleyHat_apply`, `Dynamics.kelleyHat_nonneg`, `Dynamics.kelleyHat_le`, `Dynamics.kelleyHat_eq_zero_of_le_left`, `Dynamics.kelleyHat_eq_zero_of_right_le`, `Dynamics.kelleyHat_eq_zero_of_notMem`, `Dynamics.lipschitzWith_kelleyHat`, `Dynamics.ae_hasDerivAt_kelleyHat`, `Dynamics.integral_kelleyHat`, `Dynamics.integral_kelleyHat_sq`.
- `Dynamics.switchingBracketP_identity`, `Dynamics.bilinear_sub_norm_le`, `Dynamics.integrableOn_smul_continuousOn`, `Dynamics.kelley_secondOrder_limit`.

**Sources**: [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Stefani, Boscain, Gauthier et al. 2014](https://doi.org/10.1007/978-3-319-02132-4), *Geometric Control Theory and Sub-Riemannian Geometry*; [Goh 1966](https://doi.org/10.1137/0304052), *Necessary Conditions for Singular Extremals Involving Multiple Control Variables*; [Krener 1977](https://doi.org/10.1137/0315019), *The High Order Maximal Principle and Its Application to Singular Extremals*; [Agrachev 1998](https://doi.org/10.1023/a:1021871218615), *Feedback-Invariant Optimal Control Theory and Differential Geometry, II. Jacobi Curves for Singular Extremals*


### LMI Regions, Extended LMI Regions, and Regional Matrix Stability

`PaperLib.Optimization.Control.LMIRegion.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LMIRegion/Basic.lean) · 53 public theorems · 8 definitions · 717 lines

Foundational theory of linear matrix inequality (LMI) regions, extended (complex) LMI regions, their geometric and algebraic invariance properties, and regional $\Omega$-stability of complex and real square matrices:

1. **Characteristic functions and regions**: `PaperLib.Matrix.lmiCharFun`, `PaperLib.Matrix.extLMIRegion`, `PaperLib.Matrix.realLMICharFun`, `PaperLib.Matrix.lmiRegion`, complete `_def`/`_apply`/`_iff` APIs, and Hermitian/transpose conjugation laws (`PaperLib.Matrix.conjTranspose_map_ofReal`).
2. **Geometric, topological, and algebraic structure**: symmetry w.r.t. the real axis, real convexity, openness for finite index types, congruence invariance, block-diagonal intersections, affine scaling/rotation and translation laws, and low-dimensional Sylvester criteria.
3. **Regional $\Omega$-stability**: `PaperLib.Matrix.IsComplexOmegaStable` and `PaperLib.Matrix.IsOmegaStable`, spectral and right/left eigenvector characterizations, similarity invariance, diagonal/empty/intersection criteria, and exact specializations to `Matrix.IsHurwitzStable` and `Matrix.IsSchurStable`.
4. **Non-vacuity and sharpness witnesses**: `Fin 2` LMI realization of the open unit disk `{z : ℂ | ‖z‖ < 1}` with concrete `2 × 2` real stable and unstable matrices.

**Main definitions**

- `PaperLib.Matrix.lmiCharFun`, `PaperLib.Matrix.extLMIRegion`, `PaperLib.Matrix.realLMICharFun`, `PaperLib.Matrix.lmiRegion`.
- `PaperLib.Matrix.IsComplexOmegaStable`, `PaperLib.Matrix.IsOmegaStable`.
- `PaperLib.Matrix.unitDiskLMIB`, `PaperLib.Matrix.unitDiskLMIC`.

**Main results**

- `PaperLib.Matrix.isHermitian_lmiCharFun`, `PaperLib.Matrix.conjTranspose_map_ofReal`, `PaperLib.Matrix.isHermitian_realLMICharFun`, `PaperLib.Matrix.realLMICharFun_conj`.
- `PaperLib.Matrix.star_mem_lmiRegion_iff`, `PaperLib.Matrix.convex_extLMIRegion`, `PaperLib.Matrix.convex_lmiRegion`, `PaperLib.Matrix.isOpen_extLMIRegion`, `PaperLib.Matrix.isOpen_lmiRegion`, `PaperLib.Matrix.extLMIRegion_conj_eq`, `PaperLib.Matrix.lmiRegion_conj_eq`, `PaperLib.Matrix.extLMIRegion_fromBlocks_eq_inter`, `PaperLib.Matrix.lmiRegion_fromBlocks_eq_inter`, `PaperLib.Matrix.smul_extLMIRegion_eq`, `PaperLib.Matrix.smul_lmiRegion_eq`, `PaperLib.Matrix.translate_extLMIRegion_eq`, `PaperLib.Matrix.translate_lmiRegion_eq`, `PaperLib.Matrix.posDef_fin_two_iff_re`, `PaperLib.Matrix.neg_posDef_fin_two_iff`, `PaperLib.Matrix.posDef_fin_two_iff_trace_det`, `PaperLib.Matrix.neg_posDef_fin_two_iff_trace_det`, `PaperLib.Matrix.neg_posDef_fin_one_iff`.
- `PaperLib.Matrix.isComplexOmegaStable_iff_forall_mem_spectrum`, `PaperLib.Matrix.isComplexOmegaStable_iff_forall_eigenvector`, `PaperLib.Matrix.isComplexOmegaStable_iff_forall_left_eigenvector`, `PaperLib.Matrix.isComplexOmegaStable_conj_of_isUnit`, `PaperLib.Matrix.isComplexOmegaStable_diagonal_iff`, `PaperLib.Matrix.isComplexOmegaStable_of_isEmpty`, `PaperLib.Matrix.isComplexOmegaStable_inter_iff`.
- `PaperLib.Matrix.isOmegaStable_iff_aeval_charpoly`, `PaperLib.Matrix.isOmegaStable_iff_forall_eigenvector`, `PaperLib.Matrix.isOmegaStable_iff_isHurwitzStable`, `PaperLib.Matrix.isOmegaStable_iff_isSchurStable`.
- `PaperLib.Matrix.mem_lmiRegion_unitDisk_iff`, `PaperLib.Matrix.isOmegaStable_half_one_unitDisk`, `PaperLib.Matrix.not_isOmegaStable_one_unitDisk`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Duan & Yu 2013](https://doi.org/10.1201/b15060), *LMIs in Control Systems*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Mansouri, Manamanni, Guelton & Djemai 2008](https://doi.org/10.1016/j.nahs.2008.09.010), *Robust pole placement controller design in LMI region for uncertain and disturbed switched systems*; [Bisoffi, De Persis & Tesi 2022](https://doi.org/10.1109/tac.2022.3206248), *Learning Controllers for Performance Through LMI Regions*


### Chilali--Gahinet LMI Stability Criterion and Dissipative-Hamiltonian Characterization

`PaperLib.Optimization.Control.LMIRegion.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LMIRegion/Characterization.lean) · 40 public theorems · 11 definitions · 1,099 lines

Lyapunov-type linear matrix inequality (LMI) characterizations of regional $\Omega$-stability for complex and real square matrices over arbitrary finite index types, together with their dissipative-Hamiltonian (DH) factorizations and lifted convex feasible sets:

1. **LMI stability and DH operators**: `PaperLib.Matrix.extLMIStabOp`, `PaperLib.Matrix.realLMIStabOp`, `PaperLib.Matrix.extDHLMIOp`, `PaperLib.Matrix.realDHLMIOp`, complete `_def`/`_apply`/Hermitian/symmetric/complexification/algebraic-identity APIs, and the standard real DH matrix predicate `PaperLib.Matrix.IsDissipativeHamiltonian` with spectral nonpositivity and Hurwitz stability.
2. **Kronecker quadratic, diagonal, and similarity congruence laws**: rank-one left-eigenvector evaluation (`PaperLib.Matrix.extLMIStabOp_quadForm_left_eigenvector`), diagonal reduction (`PaperLib.Matrix.posDef_neg_extLMIStabOp_diagonal_one`), and similarity congruence (`PaperLib.Matrix.extLMIStabOp_conj_similarity`).
3. **Complex and real Chilali--Gahinet theorems**: `PaperLib.Matrix.isComplexOmegaStable_extLMIRegion_iff` (proved via Schur unitary triangularization and upper-triangular diagonal scaling, with no Jordan normal form) and `PaperLib.Matrix.isOmegaStable_lmiRegion_iff` (proved by taking the real part $X_{\mathrm{re}} = \frac{1}{2}(X + \bar{X})$ of a complex certificate).
4. **Complex and real DH characterizations and lifted convexity**: `PaperLib.Matrix.isComplexOmegaStable_extLMIRegion_iff_dh`, `PaperLib.Matrix.isOmegaStable_lmiRegion_iff_dh`, the lifted feasible sets `PaperLib.Matrix.extDHFeasibleSet` and `PaperLib.Matrix.realDHFeasibleSet`, their real convexity, and concrete `Fin 2` Hurwitz and Schur DH witnesses.

**Main definitions**

- `PaperLib.Matrix.extLMIStabOp`, `PaperLib.Matrix.realLMIStabOp`, `PaperLib.Matrix.extDHLMIOp`, `PaperLib.Matrix.realDHLMIOp`.
- `PaperLib.Matrix.IsDissipativeHamiltonian`.
- `PaperLib.Matrix.extDHFeasibleSet`, `PaperLib.Matrix.realDHFeasibleSet`.
- `PaperLib.Matrix.hurwitzWitnessJ`, `PaperLib.Matrix.hurwitzWitnessR`, `PaperLib.Matrix.hurwitzWitnessQ`, `PaperLib.Matrix.hurwitzWitnessP`.

**Main results**

- `PaperLib.Matrix.isHermitian_extLMIStabOp`, `PaperLib.Matrix.isSymm_realLMIStabOp`, `PaperLib.Matrix.realLMIStabOp_map_ofReal`, `PaperLib.Matrix.isHermitian_extDHLMIOp`, `PaperLib.Matrix.extDHLMIOp_eq_extLMIStabOp`, `PaperLib.Matrix.isSymm_realDHLMIOp`, `PaperLib.Matrix.realDHLMIOp_map_ofReal`, `PaperLib.Matrix.realDHLMIOp_eq_realLMIStabOp`.
- `PaperLib.Matrix.IsDissipativeHamiltonian.re_eigenvalue_nonpos`, `PaperLib.Matrix.isHurwitzStable_of_dh_posDef`.
- `PaperLib.Matrix.extLMIStabOp_quadForm_left_eigenvector`, `PaperLib.Matrix.posDef_neg_extLMIStabOp_diagonal_one`, `PaperLib.Matrix.extLMIStabOp_conj_similarity`.
- `PaperLib.Matrix.isComplexOmegaStable_extLMIRegion_iff`, `PaperLib.Matrix.isOmegaStable_lmiRegion_iff`.
- `PaperLib.Matrix.isComplexOmegaStable_extLMIRegion_iff_dh`, `PaperLib.Matrix.isOmegaStable_lmiRegion_iff_dh`.
- `PaperLib.Matrix.convex_extDHFeasibleSet`, `PaperLib.Matrix.isComplexOmegaStable_extLMIRegion_iff_mem_extDHFeasibleSet`, `PaperLib.Matrix.convex_realDHFeasibleSet`, `PaperLib.Matrix.isOmegaStable_lmiRegion_iff_mem_realDHFeasibleSet`.
- `PaperLib.Matrix.mem_lmiRegion_hurwitz_iff`, `PaperLib.Matrix.hurwitzWitness_mem_realDHFeasibleSet`, `PaperLib.Matrix.isOmegaStable_hurwitzWitness`, `PaperLib.Matrix.schurDHWitness_mem_realDHFeasibleSet`, `PaperLib.Matrix.isOmegaStable_half_one_unitDisk_via_dh`.

**Sources**: [Boyd, El Ghaoui, Feron & Balakrishnan 1994](https://doi.org/10.1137/1.9781611970777), *Linear Matrix Inequalities in System and Control Theory*; [Duan & Yu 2013](https://doi.org/10.1201/b15060), *LMIs in Control Systems*; [Horn & Johnson 1991](https://doi.org/10.1017/cbo9780511840371), *Topics in Matrix Analysis*; [Gillis, Mehrmann & Sharma 2018](https://doi.org/10.1002/nla.2153), *Computing the nearest stable matrix pairs*; [Mehl, Mehrmann & Wojtylak 2020](https://doi.org/10.1016/j.laa.2020.05.026), *Distance problems for dissipative Hamiltonian systems and related matrix polynomials*; [Hudon, Hoffner & Guay 2008](https://doi.org/10.1109/cdc.2008.4739446), *Equivalence to dissipative Hamiltonian realization*; [Mansouri, Manamanni, Guelton & Djemai 2008](https://doi.org/10.1016/j.nahs.2008.09.010), *Robust pole placement controller design in LMI region for uncertain and disturbed switched systems*; [Bisoffi, De Persis & Tesi 2022](https://doi.org/10.1109/tac.2022.3206248), *Learning Controllers for Performance Through LMI Regions*


### Discrete-Time LQG Bellman Gap and Stationary Kalman Covariance Decomposition

`PaperLib.Optimization.Control.LQG.BellmanGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LQG/BellmanGap.lean) · 19 public theorems · 2 definitions · 368 lines

Foundational algebraic identities for discrete-time linear-quadratic-Gaussian (LQG) control:

1. **LQR Bellman suboptimality gap**: `Optimization.lqrBellmanGap`, completion-of-squares quadratic form along DARE solutions (`Optimization.lqrBellmanGap_eq_quad_of_dare` and `Optimization.lqrBellmanGap_eq_quad_of_negGain`), nonnegativity, and zero characterization.
2. **Stationary Kalman filter covariances and state-feedback specialization**: innovation state covariance `Optimization.kalmanInnovStateCov`, symmetry, positive semidefiniteness, the exact prior decomposition `kalmanInnovStateCov C SigmaV S + Matrix.kalmanCovUpdate C S SigmaV = S`, and the full-state observation specialization `C = 1, SigmaV = 0, S = SigmaW`.
3. **Two-dimensional `Fin 2` positive and negative witnesses**: `Optimization.exists_lqrBellmanGap_pos_and_zero_fin_two` and `Optimization.exists_kalmanInnovStateCov_add_kalmanCovUpdate_fin_two`.

**Main declarations**

- `Optimization.lqrBellmanGap`, `Optimization.lqrBellmanGap_def`, `Optimization.lqrBellmanGap_apply`, `Optimization.lqrBellmanGap_eq_quad_of_dare`, `Optimization.lqrBellmanGap_eq_quad_of_negGain`, `Optimization.lqrBellmanGap_nonneg_of_dare`, `Optimization.lqrBellmanGap_eq_zero_iff_of_dare`.
- `Optimization.kalmanInnovStateCov`, `Optimization.kalmanInnovStateCov_def`, `Optimization.kalmanInnovStateCov_apply`, `Optimization.isSymm_kalmanInnovStateCov`, `Optimization.posSemidef_kalmanInnovStateCov`, `Optimization.kalmanInnovStateCov_add_kalmanCovUpdate`, `Optimization.kalmanInnovationCov_one_zero`, `Optimization.kalmanGain_one_zero`, `Optimization.kalmanCovUpdate_one_zero`, `Optimization.kalmanInnovStateCov_one_zero`, `Optimization.kalmanCovStep_one_zero`, `Optimization.isStabilizingKalmanDARE_one_zero`.
- `Optimization.exists_lqrBellmanGap_pos_and_zero_fin_two`, `Optimization.exists_kalmanInnovStateCov_add_kalmanCovUpdate_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proves completion-of-squares quadratic representation, nonnegativity, and zero characterization of the LQR Bellman gap along DARE solutions together with the Kalman covariance decomposition. (5 declarations; Chen, Li & Zhou 1998; Mania, Tu & Recht 2019; Bini, Iannazzo & Meini 2011)

**Sources**: [Kushner & Dupuis 2001](https://doi.org/10.1007/978-1-4613-0007-6), *Numerical Methods for Stochastic Control Problems in Continuous Time*; [Bini, Iannazzo & Meini 2011](https://doi.org/10.1137/1.9781611972092), *Numerical Solution of Algebraic Riccati Equations*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Chen, Li & Zhou 1998](https://doi.org/10.1137/s0363012996310478), *Stochastic Linear Quadratic Regulators with Indefinite Control Weight Costs*; [Mania, Tu & Recht 2019](https://arxiv.org/abs/1902.07826), *Certainty Equivalence is Efficient for Linear Quadratic Control*; [Simchowitz, Singh & Hazan 2020](https://arxiv.org/abs/2001.09254), *Improper Learning for Non-Stochastic Control*


### Expected Cost and Regret Decomposition for Discrete-Time LQG Control

`PaperLib.Optimization.Control.LQG.ExpectedRegret` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LQG/ExpectedRegret.lean) · 19 public theorems · 0 definitions · 939 lines

Expected finite-horizon cost and regret decompositions for discrete-time linear-quadratic-Gaussian (LQG) control with randomized causal output-feedback policies on canonical `PurifiedRollout` and `GaussianStationaryMoments` carriers under standard Lean axioms:

1. **Orthogonal quadratic decomposition in expectation**: `Optimization.expected_quad_eq_filtered_add_trace_of_orthog`.
2. **Expected LQG cost and regret decompositions (moment-bundle & Gaussian-shock versions)**: `Optimization.lqgExpectedCost_eq_optimalCost_add_sum_bellmanGap`, `Optimization.lqgRegret_eq_sum_bellmanGap`, `Optimization.lqgRegret_eq_sum_quad_of_negGain`, `Optimization.lqgRegret_nonneg`, `Optimization.lqgOptimalCost_le_lqgExpectedCost`, `Optimization.lqgRegret_lqgOptimalPolicy_eq_zero`, `Optimization.lqgExpectedCost_lqgOptimalPolicy_eq_optimalCost`, their Gaussian-shock counterparts (`*_of_gaussian`), the unconditional extended-nonnegative lower bound `Optimization.lqgOptimalCost_le_lqgExpectedCostENNReal_of_gaussian`, and the state-feedback specializations `Optimization.lqgRegret_stateFeedback_eq_sum_quad` and `Optimization.lqgRegret_stateFeedback_eq_sum_quad_of_gaussian`.
3. **Non-degenerate `Fin 2` Gaussian witness**: `Optimization.exists_lqgRegret_pos_and_zero_fin_two`.

**Main declarations**

- `Optimization.expected_quad_eq_filtered_add_trace_of_orthog`
- `Optimization.lqgExpectedCost_eq_optimalCost_add_sum_bellmanGap`
- `Optimization.lqgRegret_eq_sum_bellmanGap`
- `Optimization.lqgRegret_eq_sum_quad_of_negGain`
- `Optimization.lqgRegret_nonneg`
- `Optimization.lqgOptimalCost_le_lqgExpectedCost`
- `Optimization.lqgRegret_lqgOptimalPolicy_eq_zero`
- `Optimization.lqgExpectedCost_lqgOptimalPolicy_eq_optimalCost`
- `Optimization.lqgExpectedCost_eq_optimalCost_add_sum_bellmanGap_of_gaussian`
- `Optimization.lqgRegret_eq_sum_bellmanGap_of_gaussian`
- `Optimization.lqgRegret_eq_sum_quad_of_negGain_of_gaussian`
- `Optimization.lqgRegret_nonneg_of_gaussian`
- `Optimization.lqgOptimalCost_le_lqgExpectedCost_of_gaussian`
- `Optimization.lqgOptimalCost_le_lqgExpectedCostENNReal_of_gaussian`
- `Optimization.lqgRegret_lqgOptimalPolicy_eq_zero_of_gaussian`
- `Optimization.lqgExpectedCost_lqgOptimalPolicy_eq_optimalCost_of_gaussian`
- `Optimization.lqgRegret_stateFeedback_eq_sum_quad`
- `Optimization.lqgRegret_stateFeedback_eq_sum_quad_of_gaussian`
- `Optimization.exists_lqgRegret_pos_and_zero_fin_two`

**Literature-linked results**

- *theorem, close match* — Proves exact expected LQG regret decomposition as the sum of quadratic Bellman gaps, nonnegativity of regret, and optimality of the certainty-equivalent Kalman-LQR feedback policy. (7 declarations; Campi & Kumar 1998; Mania, Tu & Recht 2019; Simchowitz, Singh & Hazan 2020; Chen, Li & Zhou 1998)

**Sources**: [Kushner & Dupuis 2001](https://doi.org/10.1007/978-1-4613-0007-6), *Numerical Methods for Stochastic Control Problems in Continuous Time*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Campi & Kumar 1998](https://doi.org/10.1137/s0363012997317499), *Adaptive Linear Quadratic Gaussian Control: The Cost-Biased Approach Revisited*; [Mania, Tu & Recht 2019](https://arxiv.org/abs/1902.07826), *Certainty Equivalence is Efficient for Linear Quadratic Control*; [Simchowitz, Singh & Hazan 2020](https://arxiv.org/abs/2001.09254), *Improper Learning for Non-Stochastic Control*; [Chen, Li & Zhou 1998](https://doi.org/10.1137/s0363012996310478), *Stochastic Linear Quadratic Regulators with Indefinite Control Weight Costs*


### Noise-Only Stationary Kalman Filter Moments and Independence

`PaperLib.Optimization.Control.LQG.GaussianFilterMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LQG/GaussianFilterMoments.lean) · 9 public theorems · 3 definitions · 1,078 lines

Proves stationary zero-mean, exact covariance, and statistical independence properties for the noise-only Kalman estimation error `Optimization.noiseOnlyError` and innovation sequence `Optimization.noiseOnlyInnov` relative to the observation prefix `Optimization.noiseOnlyOutputPrefix` and auxiliary randomization `aux` under `Optimization.IsGaussianLQGShocks`.

**Main declarations**

- `Optimization.memLp_noiseOnlyError_of_gaussian`, `Optimization.memLp_noiseOnlyInnov_of_gaussian`, `Optimization.vecMean_noiseOnlyError`, `Optimization.vecCov_noiseOnlyError`, `Optimization.noiseOnlyError_indepFun_noiseOnlyOutputPrefix`, `Optimization.noiseOnlyError_indepFun_aux_noiseOnlyOutputPrefix`, `Optimization.vecMean_noiseOnlyInnov`, `Optimization.vecCov_noiseOnlyInnov`, `Optimization.noiseOnlyInnov_indepFun_aux_noiseOnlyOutputPrefix`.

**Literature-linked results**

- *theorem, close match* — Proves L^2 integrability, zero mean, exact DARE covariance, and independence from past observations and auxiliary randomization for stationary Gaussian Kalman errors and innovations. (9 declarations; Kalman 1963; Campi & Kumar 1998; Simchowitz, Singh & Hazan 2020)

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Kushner & Dupuis 2001](https://doi.org/10.1007/978-1-4613-0007-6), *Numerical Methods for Stochastic Control Problems in Continuous Time*; [Kalman 1963](https://doi.org/10.1137/0301010), *Mathematical Description of Linear Dynamical Systems*; [Campi & Kumar 1998](https://doi.org/10.1137/s0363012997317499), *Adaptive Linear Quadratic Gaussian Control: The Cost-Biased Approach Revisited*; [Simchowitz, Singh & Hazan 2020](https://arxiv.org/abs/2001.09254), *Improper Learning for Non-Stochastic Control*


### Gaussian LQG Shock Model and Noise-Only Linearity Helpers

`PaperLib.Optimization.Control.LQG.GaussianShockModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LQG/GaussianShockModel.lean) · 37 public theorems · 1 definitions · 763 lines

Defines `Optimization.IsGaussianLQGShocks`, builds measure-theoretic product-independence and multivariate Gaussian second-moment extraction helpers, establishes linearity, truncation, measurability, and $L^2(\mu)$ properties of the noise-only Kalman rollout, and proves causal past-future shock independence lemmas used for stationary filtering and regret proofs.

**Main declarations**

- `Optimization.IsGaussianLQGShocks`, `Optimization.isGaussianLQGShocks_iff`, `Optimization.IsGaussianLQGShocks.stateFeedback`, `Optimization.IsGaussianLQGShocks.of_isGaussianRealization`.
- `Optimization.indepFun_prod_of_indepFun`, `Optimization.indepFun_prod_of_indepFun_prod`, `Optimization.moments_of_hasLaw_multivariateGaussian`, `Optimization.vecCov_mulVec_sub_mulVec_indep`.
- `Optimization.measurable_noiseOnlyOutputPrefix`, `Optimization.memLp_noiseOnlyError`, `Optimization.indepFun_past_future`, `Optimization.indepFun_past_v`.

**Literature-linked results**

- *theorem, close match* — Proves measurability, L^2 integrability, and past-future statistical independence for noise-only Gaussian Kalman filtering trajectories. (7 declarations; Bogachev 2007; Billingsley 1999)

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Simchowitz, Singh & Hazan 2020](https://arxiv.org/abs/2001.09254), *Improper Learning for Non-Stochastic Control*


### Stationary LQG Second Moments Derived from Gaussian Shock Models

`PaperLib.Optimization.Control.LQG.GaussianStationaryMoments` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LQG/GaussianStationaryMoments.lean) · 10 public theorems · 2 definitions · 995 lines

Defines `Optimization.IsStationaryLQGMoments` and `Optimization.IsStationaryLQGClosedLoopMoments` and proves them unconditionally from `Optimization.IsGaussianLQGShocks` and a stationary or stabilizing filter DARE solution whenever the extended-nonnegative expected cost `Optimization.lqgExpectedCostENNReal` is finite (and without a separate finiteness hypothesis for `Optimization.kalmanFeedbackPolicy` and `Optimization.lqgOptimalPolicy`).

**Main declarations**

- `Optimization.IsStationaryLQGMoments`, `Optimization.isStationaryLQGMoments_iff`, `Optimization.IsStationaryLQGClosedLoopMoments`, `Optimization.isStationaryLQGClosedLoopMoments_def`.
- `Optimization.memLp_closedLoop_of_lqgExpectedCostENNReal_ne_top`, `Optimization.isStationaryLQGClosedLoopMoments_of_gaussian`, `Optimization.isStationaryLQGClosedLoopMoments_of_kalmanDARE`.
- `Optimization.memLp_kalmanFeedbackPolicy_of_gaussian`, `Optimization.integrable_lqgTrajectoryCost_kalmanFeedbackPolicy_of_gaussian`, `Optimization.lqgExpectedCostENNReal_kalmanFeedbackPolicy_ne_top`, `Optimization.lqgExpectedCostENNReal_lqgOptimalPolicy_ne_top`.
- `Optimization.exists_gaussianLQG_moments_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Derives closed-loop L^2 integrability, stationary orthogonality moments, and finite expected trajectory costs for Gaussian LQG and optimal Kalman-LQR feedback policies. (5 declarations; Campi & Kumar 1998; Simchowitz, Singh & Hazan 2020; Chen, Li & Zhou 1998)

**Sources**: [Kushner & Dupuis 2001](https://doi.org/10.1007/978-1-4613-0007-6), *Numerical Methods for Stochastic Control Problems in Continuous Time*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Campi & Kumar 1998](https://doi.org/10.1137/s0363012997317499), *Adaptive Linear Quadratic Gaussian Control: The Cost-Biased Approach Revisited*; [Simchowitz, Singh & Hazan 2020](https://arxiv.org/abs/2001.09254), *Improper Learning for Non-Stochastic Control*; [Chen, Li & Zhou 1998](https://doi.org/10.1137/s0363012996310478), *Stochastic Linear Quadratic Regulators with Indefinite Control Weight Costs*


### Purified Noise-Only Rollout, Causal Output-Feedback Filtering, and LQG Trajectory Cost

`PaperLib.Optimization.Control.LQG.PurifiedRollout` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LQG/PurifiedRollout.lean) · 93 public theorems · 25 definitions · 1,473 lines

Foundations for finite-horizon discrete-time linear-quadratic-Gaussian (LQG) control with randomized causal output-feedback policies:

1. **Randomized causal policies, stationary Kalman filtering, and purified noise equivalence**: `Optimization.RandCausalPolicy`, closed-loop rollout `Optimization.lqgTrajectoryTriple` and its projections (`Optimization.lqgState`, `Optimization.lqgOutputPrefix`, `Optimization.lqgOutput`, `Optimization.lqgControl`), measurability, stationary filter recursion `Optimization.kalmanFilteredState`, predicted state `Optimization.kalmanPredictedState`, innovation process `Optimization.kalmanInnovationNoise`, purified noise-only rollout (`Optimization.noiseOnlyState`, `Optimization.noiseOnlyOutput`, `Optimization.noiseOnlyOutputPrefix`, `Optimization.noiseOnlyFilteredState`, `Optimization.noiseOnlyError`, `Optimization.noiseOnlyInnov`), exact invariance of estimation error and innovations, bidirectional measurable equivalence of output and noise-only prefixes, and state-feedback filter collapse.
2. **LQG cost, optimal controller, closed-form optimal cost, and regret**: `Optimization.lqgTrajectoryCost`, pathwise Bellman telescoping, `Optimization.lqgExpectedCost`, `Optimization.lqgOptimalCost`, `Optimization.kalmanFilteredPrefix`, `Optimization.kalmanFeedbackPolicy`, `Optimization.lqgOptimalPolicy`, and `Optimization.lqgRegret`.

**Main declarations**

- `Optimization.RandCausalPolicy`, `Optimization.lqgTrajectoryTriple`, `Optimization.lqgState`, `Optimization.lqgOutputPrefix`, `Optimization.lqgOutput`, `Optimization.lqgControl`, `Optimization.measurable_lqgTrajectoryTriple`, `Optimization.kalmanFilteredState`, `Optimization.kalmanPredictedState`, `Optimization.kalmanPredictedState_succ`, `Optimization.kalmanInnovationNoise`, `Optimization.noiseOnlyState`, `Optimization.noiseOnlyOutput`, `Optimization.noiseOnlyOutputPrefix`, `Optimization.noiseOnlyFilteredState`, `Optimization.noiseOnlyError`, `Optimization.noiseOnlyInnov`, `Optimization.lqgState_sub_kalmanFilteredState_eq_noiseOnlyError`, `Optimization.kalmanInnovationNoise_eq_noiseOnlyInnov`, `Optimization.exists_measurable_lqgOutputPrefix_of_noiseOnly`, `Optimization.exists_measurable_noiseOnlyOutputPrefix_of_lqg`, `Optimization.kalmanFilteredState_lqg_one_one`, `Optimization.kalmanInnovationNoise_lqg_one_one`.
- `Optimization.lqgTrajectoryCost`, `Optimization.measurable_lqgTrajectoryCost`, `Optimization.lqgTrajectoryCost_kalmanFilteredState_eq`, `Optimization.lqgExpectedCost`, `Optimization.lqgExpectedCostENNReal`, `Optimization.lqgOptimalCost`, `Optimization.kalmanFilteredPrefix`, `Optimization.kalmanFeedbackPolicy`, `Optimization.lqgOptimalPolicy`, `Optimization.lqgRegret`, `Optimization.exists_purifiedRollout_fin_two_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves measurability and integrability of LQG trajectory costs, measurability of Kalman feedback policies, and vanishing of the Bellman gap along the optimal LQG policy. (5 declarations; Simchowitz, Singh & Hazan 2020; Campi & Kumar 1998; Mania, Tu & Recht 2019)

**Sources**: [Kushner & Dupuis 2001](https://doi.org/10.1007/978-1-4613-0007-6), *Numerical Methods for Stochastic Control Problems in Continuous Time*; [Fleming & Soner 2006](https://doi.org/10.1007/0-387-31071-1), *Controlled Markov Processes and Viscosity Solutions*; [Simchowitz, Singh & Hazan 2020](https://arxiv.org/abs/2001.09254), *Improper Learning for Non-Stochastic Control*; [Campi & Kumar 1998](https://doi.org/10.1137/s0363012997317499), *Adaptive Linear Quadratic Gaussian Control: The Cost-Biased Approach Revisited*; [Mania, Tu & Recht 2019](https://arxiv.org/abs/1902.07826), *Certainty Equivalence is Efficient for Linear Quadratic Control*


### Kelley's Generalized Legendre–Clebsch Condition

`PaperLib.Optimization.Control.LegendreClebsch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LegendreClebsch.lean) · 5 public theorems · 0 definitions · 1,339 lines

This module establishes Kelley's second-order generalized Legendre–Clebsch necessary optimality condition along interior singular arcs of control-affine Mayer optimal control problems `x'(t) = Q(x(t)) + u(t) • P(x(t))` in finite-dimensional real inner product spaces:

1. **Goh transformation and second-variation reduction** (`Dynamics.kelley_goh_transform_ineq`): substituting `w = y₁ - kelleyHat • P(x_star)` into the second-order variational limit from `PaperLib.Optimization.Control.KelleyVariation`, integrating by parts twice, and eliminating linear `u_star` terms via `Dynamics.switchingBracketP_identity` yields the $O(h^4)$-accurate inequality `0 ≤ (1 / 2) ∫ a..b, kelleyHat(t)^2 (-⟪λ(t), [P, [Q, P]](x*(t))⟫) + C₄ h^4`.
2. **Generalized Legendre–Clebsch theorem** (`Dynamics.kelley_legendreClebsch_freeEndpoint_local`, `Dynamics.kelley_legendreClebsch_freeEndpoint`): sending `h → 0⁺` proves `-⟪λ(t₀), [P, [Q, P]](x*(t₀))⟫ ≥ 0` at every interior singular time `t₀ ∈ (a, b)` for both local $C^2$ control-affine trajectories and global regular Ekeland control processes.
3. **Non-vacuity and sharpness witnesses** (`Dynamics.witness_kelley_quadratic_drift`, `Dynamics.witness_kelley_regular`): concrete `EuclideanSpace ℝ (Fin 2)` benchmarks verifying optimality when `-⟪λ, [P, [Q, P]]⟫ > 0` and strict non-optimality when `-⟪λ, [P, [Q, P]]⟫ < 0`, plus global regular control field inhabitation.

**Main declarations**

- `Dynamics.kelley_goh_transform_ineq`.
- `Dynamics.kelley_legendreClebsch_freeEndpoint_local`, `Dynamics.kelley_legendreClebsch_freeEndpoint`.
- `Dynamics.witness_kelley_quadratic_drift`, `Dynamics.witness_kelley_regular`.

**Sources**: [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Stefani, Boscain, Gauthier et al. 2014](https://doi.org/10.1007/978-3-319-02132-4), *Geometric Control Theory and Sub-Riemannian Geometry*; [Goh 1966](https://doi.org/10.1137/0304052), *Necessary Conditions for Singular Extremals Involving Multiple Control Variables*; [Krener 1977](https://doi.org/10.1137/0315019), *The High Order Maximal Principle and Its Application to Singular Extremals*; [Agrachev 1998](https://doi.org/10.1023/a:1021871218615), *Feedback-Invariant Optimal Control Theory and Differential Geometry, II. Jacobi Curves for Singular Extremals*


### Observability of One-Parameter Automorphism Flows on Topological and Lie Groups

`PaperLib.Optimization.Control.LieObservability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LieObservability.lean) · 39 public theorems · 12 definitions · 982 lines

This module develops the general theory of observability and local observability for quotient pairs $(\varphi, \pi_K)$ on topological groups, where $\varphi : \mathbb{R} \to \mathrm{Aut}(G)$ is a continuous one-parameter group of automorphisms and $\pi_K : G \to G / K$ is the canonical projection onto the left coset space of a subgroup $K \le G$. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **One-parameter automorphism flows (`ControlTheory.OneParamMulAut`)**: continuous homomorphisms $\varphi : \mathbb{R} \to \mathrm{Aut}(G)$, conjugation along topological group isomorphisms (`ControlTheory.OneParamMulAut.conj`), and real matrix-exponential flows `ControlTheory.OneParamMulAut.ofMatrixExp` on `Multiplicative (n → ℝ)`.
2. **Quotient-pair observability and invariant subgroups (`ControlTheory.QuotientPair`)**: pointwise and global observability (`IsObservableAt`, `IsObservable`) and local observability (`IsLocallyObservableAt`, `IsLocallyObservable`), forward-invariant unobservable subgroup $I_+ = \{g \in G \mid \forall t \ge 0,\; \varphi(t)(g) \in K\}$ (`unobservableSubgroup`), two-sided invariant subgroup $I$ (`twoSidedUnobservableSubgroup`), and fixed-point subgroup $\mathrm{Fix}(\varphi)$ (`fixedSubgroup`).
3. **Topological characterizations and commutator obstructions**: equivalence of observability with $I_+ = \bot$, equivalence of local observability with discreteness of $I_+$ (Ayala–Hacibekiroglu–Kizil), the global observability criterion $I_+$ discrete and $\mathrm{Fix}(\varphi) \sqcap K = \bot$ (Ayala–Hacibekiroglu), kernel-equivalence invariance, conjugation invariance, and the commutator obstruction showing that if $[G, G] \le K$ (in particular $K = \ker h$ for a homomorphism into a commutative group) and $[G, G]$ is non-discrete, then $(\varphi, \pi_K)$ is neither locally observable nor observable.
4. **One-dimensional subspace observability for linear exponential flows**: exact eigenvector characterization `ControlTheory.isObservable_ofMatrixExp_lineSubgroup_iff` for $K_v = \mathbb{R} v$ ($v \ne 0$) together with concrete positive and eigenvector witnesses.

**Main definitions**

- `ControlTheory.OneParamMulAut`, `ControlTheory.OneParamMulAut.conj`, `ControlTheory.matrixExpMulAut`, `ControlTheory.OneParamMulAut.ofMatrixExp`.
- `ControlTheory.QuotientPair.IsObservableAt`, `ControlTheory.QuotientPair.IsLocallyObservableAt`, `ControlTheory.QuotientPair.IsObservable`, `ControlTheory.QuotientPair.IsLocallyObservable`, `ControlTheory.QuotientPair.unobservableSubgroup`, `ControlTheory.QuotientPair.twoSidedUnobservableSubgroup`, `ControlTheory.QuotientPair.fixedSubgroup`.
- `ControlTheory.lineMultiplicativeSubgroup`.

**Main results**

- `ControlTheory.QuotientPair.isObservableAt_iff_unobservableSubgroup_eq_bot`, `ControlTheory.QuotientPair.isObservable_iff_unobservableSubgroup_eq_bot`, `ControlTheory.QuotientPair.isObservable_iff_isObservableAt`: global and pointwise observability equivalences via triviality of `unobservableSubgroup`.
- `ControlTheory.QuotientPair.isLocallyObservableAt_iff_discreteTopology`, `ControlTheory.QuotientPair.isLocallyObservable_iff_discreteTopology`, `ControlTheory.QuotientPair.isLocallyObservable_iff_isLocallyObservableAt`: Ayala–Hacibekiroglu–Kizil discreteness characterization of local observability.
- `ControlTheory.QuotientPair.isObservable_of_discreteTopology_of_inf_eq_bot`, `ControlTheory.QuotientPair.isObservable_iff_discreteTopology_and_inf_eq_bot`: Ayala–Hacibekiroglu global observability criterion combining discreteness and fixed points.
- `ControlTheory.QuotientPair.isObservable_congr_subgroup`, `ControlTheory.QuotientPair.isLocallyObservable_congr_subgroup`, `ControlTheory.QuotientPair.isObservable_ker_congr`, `ControlTheory.QuotientPair.isLocallyObservable_ker_congr`, `ControlTheory.QuotientPair.isObservable_conj_iff`, `ControlTheory.QuotientPair.isLocallyObservable_conj_iff`: congruence and conjugation invariance of observability and local observability.
- `ControlTheory.QuotientPair.commutator_le_twoSidedUnobservableSubgroup_of_le`, `ControlTheory.QuotientPair.not_isLocallyObservable_of_commutator_le`, `ControlTheory.QuotientPair.not_isObservable_of_commutator_le`, `ControlTheory.QuotientPair.not_isLocallyObservable_ker_of_commGroup`, `ControlTheory.QuotientPair.not_isObservable_ker_of_commGroup`: commutator and abelian-quotient obstructions to observability.
- `ControlTheory.isLocallyObservable_ofMatrixExp_lineSubgroup_iff`, `ControlTheory.isObservable_ofMatrixExp_lineSubgroup_iff`, `ControlTheory.witness_matrixExp_lineSubgroup_observable_and_eigenvector`: eigenvector characterization and explicit two-dimensional witnesses for linear exponential flows modulo one-dimensional subspaces.

**Sources**: [Helgason 2001](https://doi.org/10.1090/gsm/034), *Differential Geometry, Lie Groups, and Symmetric Spaces*; [Coron 2009](https://doi.org/10.1090/surv/136), *Control and Nonlinearity*; [Ayala & Tirao 1998](https://doi.org/10.1090/pspum/064/1654529), *Linear control systems on Lie groups and controllability*; [Sussmann & Jurdjevic 1972](https://doi.org/10.1016/0022-0396(72)90007-1), *Controllability of nonlinear systems*; [Haynes & Hermes 1970](https://doi.org/10.1137/0308033), *Nonlinear Controllability via Lie Theory*


### Continuous-Time Linear-Quadratic Regulator (LQR) and Differential Riccati Theory

`PaperLib.Optimization.Control.LinearQuadraticRiccati` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LinearQuadraticRiccati.lean) · 75 public theorems · 22 definitions · 1,310 lines

Continuous-time finite-horizon and infinite-horizon linear-quadratic regulator (LQR) setup and differential Riccati theory over `ℝ` for arbitrary finite index types under standard Lean axioms (optimality and uniqueness live in `PaperLib.Optimization.Control.FiniteHorizonLQR` and `PaperLib.Optimization.Control.InfiniteHorizonLQR`):

1. **LQR Problem Structure and Bridges**: `Optimization.LQRProblem`, stage and horizon cost functionals (`Optimization.lqrStageCost`, `Optimization.finiteHorizonLQRCost`, `Optimization.infiniteHorizonLQRCost`), and bridges to `Matrix.careResidual`, `Matrix.careGain`, `Matrix.careClosedLoop`, `Matrix.IsContinuousARE`, `Matrix.IsStabilizingCARE`, `Matrix.IsContinuousStabilizable`, `Matrix.IsContinuousDetectable`, and `Matrix.IsHurwitzStable`.
2. **Global Finite-Horizon DRE Existence and Non-Blow-Up**: backward Hamiltonian flow `exp ((t - T) • H)` solving the linear Hamiltonian Radon system (`hasDerivAt_radonX`, `hasDerivAt_radonY`), global invertibility of `X(t)` for all `t ≤ T` via the Hamiltonian energy identity, and global symmetric PSD solution `P(t) = Y(t) * (X(t))⁻¹` solving `LQRProblem.IsDifferentialRiccatiSolOn` on `Set.Iic T`.
3. **Scalar 1D DRE Exact Non-Blow-Up Witnesses**: concrete `1 × 1` LQR instances with constant (`S_T = 1`, `P(t) ≡ 1`) and hyperbolic tangent (`S_T = 0`, `P(t) = tanh (T - t)`) global Riccati solutions on `[0, T]`.

**Main declarations**

- `Optimization.LQRProblem`, `Optimization.lqrStageCost`, `Optimization.finiteHorizonLQRCost`, `Optimization.infiniteHorizonLQRCost`, `Optimization.LQRProblem.careResidual`, `Optimization.LQRProblem.gain`, `Optimization.LQRProblem.closedLoop`, `Optimization.LQRProblem.IsCARE`, `Optimization.LQRProblem.IsStabilizingCARE`, `Optimization.LQRProblem.IsStabilizable`, `Optimization.LQRProblem.IsDetectable`, `Optimization.LQRProblem.IsObservable`.
- `Optimization.LQRProblem.IsDifferentialRiccatiSolOn`, `Optimization.LQRProblem.hamiltonian`, `Optimization.LQRProblem.radonFlow`, `Optimization.LQRProblem.radonX`, `Optimization.LQRProblem.radonY`, `Optimization.LQRProblem.hasDerivAt_radonX`, `Optimization.LQRProblem.hasDerivAt_radonY`, `Optimization.LQRProblem.hasDerivWithinAt_radonX`, `Optimization.LQRProblem.hasDerivWithinAt_radonY`, `Optimization.LQRProblem.isUnit_radonX_of_le`, `Optimization.LQRProblem.riccatiSol`, `Optimization.LQRProblem.hasDerivAt_riccatiSol_of_le`, `Optimization.LQRProblem.isDifferentialRiccatiSolOn_riccatiSol`, `Optimization.LQRProblem.posSemidef_riccatiSol_of_le`, `Optimization.LQRProblem.eqOn_Icc_riccatiSol_of_isDifferentialRiccatiSolOn`.
- `Optimization.scalarUnitTerminalLQR`, `Optimization.scalarZeroTerminalLQR`, `Optimization.riccatiSol_scalarUnitTerminalLQR_eq`, `Optimization.riccatiSol_scalarZeroTerminalLQR_eq`.

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Reid 1972](https://doi.org/10.1016/s0076-5392(08)x6067-9), *Riccati Differential Equations*; [Laub 1979](https://doi.org/10.1109/tac.1979.1102178), *A Schur method for solving algebraic Riccati equations*; [Ran & Vreugdenhil 1988](https://doi.org/10.1016/0024-3795(88)90125-5), *Existence and comparison theorems for algebraic Riccati equations for continuous- and discrete-time systems*; [Willems 1972](https://doi.org/10.1007/bf00276494), *Dissipative dynamical systems Part II: Linear systems with quadratic supply rates*


### Time-Varying Finite-Horizon Linear-Quadratic Tracking and Completion of Squares

`PaperLib.Optimization.Control.LinearQuadraticTracking.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LinearQuadraticTracking/Basic.lean) · 53 public theorems · 10 definitions · 782 lines

Core definitions, backward Riccati and costate recursions, and single-step completion-of-squares theory for time-varying finite-horizon discrete-time linear-quadratic tracking (LQT) on canonical `Matrix` carriers, handling empty index types (`IsEmpty n`, `IsEmpty m`) without extra nonemptiness hypotheses:

1. **Time-varying discrete-time linear state trajectory (`PaperLib.Matrix.tvControlTrajectory`)**: rollout of $x_{k+1} = A_k x_k + B_k u_k$ via `PaperLib.Dynamics.stateRollout`, strict causality, Markov time-shift, and time-invariant reduction to `Matrix.controlTrajectory`.
2. **Finite-horizon LQT cost functional (`PaperLib.Matrix.lqtFiniteCost`)**: quadratic tracking error cost with stage and terminal penalties, base and extension identities, and time-invariant zero-target reduction to `Matrix.lqrFiniteCost`.
3. **Backward LQT Riccati, costate, and constant recursions**: horizon-indexed value matrices `PaperLib.Matrix.lqtBackwardMat` / `PaperLib.Matrix.lqtStageP`, feedback gains `PaperLib.Matrix.lqtFeedbackGain`, costate vectors `PaperLib.Matrix.lqtBackwardVec` / `PaperLib.Matrix.lqtStageQ`, feedforward terms `PaperLib.Matrix.lqtFeedforward`, and scalar offsets `PaperLib.Matrix.lqtBackwardConst` / `PaperLib.Matrix.lqtStageConst`, with symmetry, positive semidefiniteness, stage control-Hessian positivity/invertibility, and LQR/zero-target reductions.
4. **Single-step LQT completion of squares (`PaperLib.Matrix.lqt_step_completion_of_squares`)**: exact quadratic-plus-affine-plus-constant identity, stage-indexed Bellman step identity, pointwise lower bound, and unique minimizer characterization.

**Main declarations**

- `PaperLib.Matrix.tvControlTrajectory`, `PaperLib.Matrix.tvControlTrajectory_def`, `PaperLib.Matrix.tvControlTrajectory_zero`, `PaperLib.Matrix.tvControlTrajectory_succ`, `PaperLib.Matrix.tvControlTrajectory_congr`, `PaperLib.Matrix.tvControlTrajectory_congr_dynamics`, `PaperLib.Matrix.tvControlTrajectory_add_time`, `PaperLib.Matrix.tvControlTrajectory_const_eq_controlTrajectory`.
- `PaperLib.Matrix.lqtFiniteCost`, `PaperLib.Matrix.lqtFiniteCost_def`, `PaperLib.Matrix.lqtFiniteCost_zero`, `PaperLib.Matrix.lqtFiniteCost_succ`, `PaperLib.Matrix.lqtFiniteCost_const_zero_eq_lqrFiniteCost`.
- `PaperLib.Matrix.lqtBackwardMat`, `PaperLib.Matrix.lqtBackwardMat_def`, `PaperLib.Matrix.lqtBackwardMat_zero`, `PaperLib.Matrix.lqtBackwardMat_succ`, `PaperLib.Matrix.isSymm_lqtBackwardMat`, `PaperLib.Matrix.posSemidef_lqtBackwardMat`.
- `PaperLib.Matrix.lqtStageP`, `PaperLib.Matrix.lqtStageP_def`, `PaperLib.Matrix.lqtStageP_self`, `PaperLib.Matrix.lqtStageP_of_le`, `PaperLib.Matrix.lqtStageP_of_lt`, `PaperLib.Matrix.isSymm_lqtStageP`, `PaperLib.Matrix.posSemidef_lqtStageP`, `PaperLib.Matrix.posDef_lqtControlHessian_stage`, `PaperLib.Matrix.isUnit_lqtControlHessian_stage`, `PaperLib.Matrix.lqtStageP_const_eq_riccatiIter`.
- `PaperLib.Matrix.lqtFeedbackGain`, `PaperLib.Matrix.lqtFeedbackGain_def`, `PaperLib.Matrix.lqtFeedbackGain_apply`, `PaperLib.Matrix.lqrControlHessian_mul_lqtFeedbackGain`, `PaperLib.Matrix.transpose_lqtFeedbackGain_mul_lqrControlHessian`.
- `PaperLib.Matrix.lqtBackwardVec`, `PaperLib.Matrix.lqtBackwardVec_def`, `PaperLib.Matrix.lqtBackwardVec_zero`, `PaperLib.Matrix.lqtBackwardVec_succ`, `PaperLib.Matrix.lqtStageQ`, `PaperLib.Matrix.lqtStageQ_def`, `PaperLib.Matrix.lqtStageQ_self`, `PaperLib.Matrix.lqtStageQ_of_le`, `PaperLib.Matrix.lqtStageQ_of_lt`, `PaperLib.Matrix.lqtStageQ_zero_eq_zero`.
- `PaperLib.Matrix.lqtFeedforward`, `PaperLib.Matrix.lqtFeedforward_def`, `PaperLib.Matrix.lqtFeedforward_apply`, `PaperLib.Matrix.lqtControlHessian_mul_lqtFeedforward`, `PaperLib.Matrix.lqtFeedforward_zero_eq_zero`.
- `PaperLib.Matrix.lqtBackwardConst`, `PaperLib.Matrix.lqtBackwardConst_def`, `PaperLib.Matrix.lqtBackwardConst_zero`, `PaperLib.Matrix.lqtBackwardConst_succ`, `PaperLib.Matrix.lqtStageConst`, `PaperLib.Matrix.lqtStageConst_def`, `PaperLib.Matrix.lqtStageConst_self`, `PaperLib.Matrix.lqtStageConst_of_le`, `PaperLib.Matrix.lqtStageConst_of_lt`, `PaperLib.Matrix.lqtStageConst_zero_eq_zero`.
- `PaperLib.Matrix.lqt_step_completion_of_squares`, `PaperLib.Matrix.le_lqt_step_cost`, `PaperLib.Matrix.lqt_step_cost_eq_iff`, `PaperLib.Matrix.lqt_stage_step_completion_of_squares`.

**Literature-linked results**

- *theorem, close match* — Proves symmetry and positive semidefiniteness of the Riccati matrices, positive definiteness and invertibility of stage control Hessians, LQR specialization at zero reference, and single-step completion of squares. (53 declarations; Abou-Kandil, Freiling, Ionescu & Jank 2003)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Bellman & Dreyfus 1962](https://doi.org/10.1515/9781400874651), *Applied Dynamic Programming*


### Finite-Horizon LQT Dynamic Programming and Exact One-Iteration DDP Equivalence

`PaperLib.Optimization.Control.LinearQuadraticTracking.DynamicProgramming` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LinearQuadraticTracking/DynamicProgramming.lean) · 38 public theorems · 17 definitions · 1,115 lines

Dynamic programming completion of squares, closed-loop optimal affine feedback-plus-feedforward control, global optimality and uniqueness, exact one-iteration Differential Dynamic Programming (DDP) equivalence, and concrete 2D tracking and sharpness witnesses for time-varying finite-horizon discrete-time linear-quadratic tracking (LQT) on canonical `Matrix` carriers over $\mathbb{R}$, handling empty index types (`IsEmpty n`, `IsEmpty m`) without extra hypotheses:

1. **Finite-horizon LQT dynamic programming (`PaperLib.Matrix.lqtFiniteCost_eq_completion_of_squares`)**: telescoping completion-of-squares identity, closed-loop optimal state trajectory `PaperLib.Matrix.lqtOptimalTrajectory` and affine controller `PaperLib.Matrix.lqtOptimalControl`, global optimality `PaperLib.Matrix.lqtFiniteCost_lqtOptimalControl_le`, and control uniqueness `PaperLib.Matrix.lqtFiniteCost_eq_optimal_iff`.
2. **Single-iteration DDP for LQT**: backward Q-function expansion (`PaperLib.Matrix.lqtDdpQxx`, `PaperLib.Matrix.lqtDdpQux`, `PaperLib.Matrix.lqtDdpQuu`, `PaperLib.Matrix.lqtDdpQx`, `PaperLib.Matrix.lqtDdpQu`), value Hessian, value half-gradient, and expected reduction (`PaperLib.Matrix.lqtDdpStageP`, `PaperLib.Matrix.lqtDdpStageV`, `PaperLib.Matrix.lqtDdpStageE`), DDP gains (`PaperLib.Matrix.lqtDdpGain`, `PaperLib.Matrix.lqtDdpFeedforward`), and full-step forward rollout (`PaperLib.Matrix.lqtDdpTrajectory`, `PaperLib.Matrix.lqtDdpControl`).
3. **Exact one-iteration DDP equivalence**: backward-pass identification (`PaperLib.Matrix.lqtDdpStageP_eq_lqtStageP`, `PaperLib.Matrix.lqtDdpStageV_eq`, `PaperLib.Matrix.lqtDdpGain_eq_lqtFeedbackGain`, `PaperLib.Matrix.lqtDdpFeedforward_eq`), exact one-step global optimality (`PaperLib.Matrix.lqtDdpControl_eq_lqtOptimalControl`, `PaperLib.Matrix.lqtFiniteCost_lqtDdpControl_eq_optimal`), and exact cost-reduction identity with strict improvement away from optimality (`PaperLib.Matrix.lqtFiniteCost_sub_lqtDdpControl_eq_expectedReduction`, `PaperLib.Matrix.lqtFiniteCost_lqtDdpControl_lt`).
4. **2D tracking, DDP, and control-penalty sharpness witnesses**: `PaperLib.Matrix.lqtFinTwoTrackingWitness`, `PaperLib.Matrix.lqtFinTwoSharpness_zeroPenalty`, and `PaperLib.Matrix.lqtFinTwoSharpness_negDef`.

**Main declarations**

- `PaperLib.Matrix.lqtFiniteCost_eq_completion_of_squares`.
- `PaperLib.Matrix.lqtOptimalTrajectory`, `PaperLib.Matrix.lqtOptimalTrajectory_def`, `PaperLib.Matrix.lqtOptimalTrajectory_zero`, `PaperLib.Matrix.lqtOptimalTrajectory_succ`.
- `PaperLib.Matrix.lqtOptimalControl`, `PaperLib.Matrix.lqtOptimalControl_def`, `PaperLib.Matrix.lqtOptimalControl_of_lt`, `PaperLib.Matrix.lqtOptimalControl_of_le`.
- `PaperLib.Matrix.tvControlTrajectory_lqtOptimalControl`, `PaperLib.Matrix.lqtFiniteCost_lqtOptimalControl`, `PaperLib.Matrix.lqtFiniteCost_lqtOptimalControl_le`, `PaperLib.Matrix.lqtFiniteCost_eq_optimal_iff`.
- `PaperLib.Matrix.lqtDdpStageP`, `PaperLib.Matrix.lqtDdpStageV`, `PaperLib.Matrix.lqtDdpStageE`, `PaperLib.Matrix.lqtDdpQxx`, `PaperLib.Matrix.lqtDdpQux`, `PaperLib.Matrix.lqtDdpQuu`, `PaperLib.Matrix.lqtDdpQx`, `PaperLib.Matrix.lqtDdpQu`, `PaperLib.Matrix.lqtDdpGain`, `PaperLib.Matrix.lqtDdpFeedforward`, `PaperLib.Matrix.lqtDdpTrajectory`, `PaperLib.Matrix.lqtDdpControl`.
- `PaperLib.Matrix.lqtDdpStageP_eq_lqtStageP`, `PaperLib.Matrix.lqtDdpStageV_eq`, `PaperLib.Matrix.lqtDdpQuu_eq_lqrControlHessian`, `PaperLib.Matrix.lqtDdpGain_eq_lqtFeedbackGain`, `PaperLib.Matrix.lqtDdpFeedforward_eq`, `PaperLib.Matrix.lqtDdpTrajectory_eq_lqtOptimalTrajectory`, `PaperLib.Matrix.lqtDdpControl_eq_lqtOptimalControl`, `PaperLib.Matrix.tvControlTrajectory_lqtDdpControl`, `PaperLib.Matrix.lqtFiniteCost_lqtDdpControl_eq_optimal`, `PaperLib.Matrix.lqtFiniteCost_sub_lqtDdpControl_eq_expectedReduction`, `PaperLib.Matrix.lqtFiniteCost_lqtDdpControl_lt`.
- `PaperLib.Matrix.lqtFinTwoTrackingWitness`, `PaperLib.Matrix.lqtFinTwoSharpness_zeroPenalty`, `PaperLib.Matrix.lqtFinTwoSharpness_negDef`.

**Literature-linked results**

- *theorem, close match* — Proves multi-step completion of squares, unique global optimality of the Riccati tracking controller, and exact single-iteration convergence of DDP from any nominal control sequence on time-varying LQT problems. (38 declarations; Murray & Yakowitz 1979)

**Sources**: [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Bellman & Dreyfus 1962](https://doi.org/10.1515/9781400874651), *Applied Dynamic Programming*; [Murray & Yakowitz 1979](https://doi.org/10.1029/wr015i005p01017), *Constrained differential dynamic programming and its application to multireservoir control*


### Kalman Controllability and Observability, PBH Rank Tests, and Lyapunov Stability Theorems

`PaperLib.Optimization.Control.LinearSystems.KalmanPBHLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Control/LinearSystems/KalmanPBHLyapunov.lean) · 47 public theorems · 8 definitions · 1,138 lines

This module provides a unified linear-systems interface connecting the Kalman rank test, controllability and observability Gramians, the Popov–Belevitch–Hautus (PBH) eigenvector and matrix-rank tests, Kalman duality, the discrete-time Stein–Lyapunov stability theorem, and the continuous-time Hurwitz–Lyapunov stability theorem for arbitrary positive-definite forcing matrices `Q ≻ 0`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.Control.LinearSystems.kalmanControllabilityMatrix`, `PaperLib.Optimization.Control.LinearSystems.kalmanObservabilityMatrix`: Kalman controllability and observability matrices over any commutative ring `R`.
- `PaperLib.Optimization.Control.LinearSystems.pbhControllabilityMatrix`, `PaperLib.Optimization.Control.LinearSystems.pbhObservabilityMatrix`: PBH controllability and observability pencil matrices `[λ I - A, B]` and `[λ I - A; C]`.
- `PaperLib.Optimization.Control.LinearSystems.continuousLyapunovIntegral`: the improper continuous-time Lyapunov integral `∫ t in Set.Ici 0, exp (t • Aᵀ) * Q * exp (t • A)`.

**Main results**

- `PaperLib.Optimization.Control.LinearSystems.transpose_kalmanControllabilityMatrix`, `PaperLib.Optimization.Control.LinearSystems.transpose_kalmanObservabilityMatrix`, `PaperLib.Optimization.Control.LinearSystems.transpose_pbhControllabilityMatrix`, `PaperLib.Optimization.Control.LinearSystems.transpose_pbhObservabilityMatrix`: transpose duality identities for Kalman and PBH matrices.
- `PaperLib.Optimization.Control.LinearSystems.rank_pbhObservabilityMatrix_eq_card_iff`, `PaperLib.Optimization.Control.LinearSystems.rank_pbhControllabilityMatrix_eq_card_iff`: full column/row rank of PBH pencils over any field `K` is equivalent to the absence of nonzero unexcited right/left eigenvectors.
- `PaperLib.Optimization.Control.LinearSystems.controllable_tfae_kalman_gramian_pbh`, `PaperLib.Optimization.Control.LinearSystems.observable_tfae_kalman_gramian_pbh`, `PaperLib.Optimization.Control.LinearSystems.observable_iff_dualControllable`, `PaperLib.Optimization.Control.LinearSystems.controllable_iff_dualObservable`: seven-way Kalman, Gramian, and PBH equivalences over `ℝ` and Kalman duality over arbitrary fields `K`.
- `PaperLib.Optimization.Control.LinearSystems.steinSeries_satisfies_steinLyapunov`, `PaperLib.Optimization.Control.LinearSystems.eq_steinSeries_of_steinLyapunov_eq`, `PaperLib.Optimization.Control.LinearSystems.eq_tsum_of_steinLyapunov_eq`, `PaperLib.Optimization.Control.LinearSystems.posSemidef_steinSeries_sub`, `PaperLib.Optimization.Control.LinearSystems.steinLyapunov_posDef_iff_schurStable`, `PaperLib.Optimization.Control.LinearSystems.steinLyapunov_exists_posDef_iff_schurStable`, `PaperLib.Optimization.Control.LinearSystems.steinLyapunov_forall_posDef_iff_schurStable`, `PaperLib.Optimization.Control.LinearSystems.steinLyapunov_posDef_iff_spectralRadius_lt_one`: discrete-time Stein–Lyapunov stability theorem, explicit series formula, and Loewner monotonicity.
- `PaperLib.Optimization.Control.LinearSystems.integrableOn_exp_transpose_mul_exp`, `PaperLib.Optimization.Control.LinearSystems.continuousLyapunovIntegral_apply`, `PaperLib.Optimization.Control.LinearSystems.isSymm_continuousLyapunovIntegral`, `PaperLib.Optimization.Control.LinearSystems.dotProduct_continuousLyapunovIntegral_mulVec`, `PaperLib.Optimization.Control.LinearSystems.posSemidef_continuousLyapunovIntegral`, `PaperLib.Optimization.Control.LinearSystems.posDef_continuousLyapunovIntegral`, `PaperLib.Optimization.Control.LinearSystems.posSemidef_continuousLyapunovIntegral_sub`, `PaperLib.Optimization.Control.LinearSystems.transpose_mul_continuousLyapunovIntegral_add_mul`, `PaperLib.Optimization.Control.LinearSystems.eq_continuousLyapunovIntegral_of_isHurwitzStable`, `PaperLib.Optimization.Control.LinearSystems.continuousLyapunov_posDef_iff_hurwitzStable`, `PaperLib.Optimization.Control.LinearSystems.continuousLyapunov_exists_posDef_iff_hurwitzStable`, `PaperLib.Optimization.Control.LinearSystems.continuousLyapunov_forall_posDef_iff_hurwitzStable`, `PaperLib.Optimization.Control.LinearSystems.continuousLyapunov_tfae`, and `continuousLyapunov_posDef_iff_forall_charpoly_root_re_neg` (in `PaperLib.Optimization.Control.LinearSystems`): continuous-time Lyapunov integral properties and stability theorem for arbitrary `Q ≻ 0`.

**Sources**: Lancaster & Rodman 1995, *Algebraic Riccati Equations*; Anderson & Moore 1990, *Optimal Control: Linear Quadratic Methods*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Hubbard & West 1991](https://doi.org/10.1007/978-1-4612-0937-9), *Differential Equations: A Dynamical Systems Approach*


