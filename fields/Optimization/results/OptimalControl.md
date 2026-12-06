# Optimal Control

Area `PaperLib.Optimization.OptimalControl` of DeepMind's PaperLib: 5 modules, 172 public theorems, 23 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `GaussianBuresSchrodingerInterop/GaussianBuresBridge` | 26 | Bridge: Gaussian Entropic Optimal Transport, Bures Distance, and Schrödinger Duality |
| `LQR/ContinuousCAREPontryagin` | 43 | Continuous-Time CARE LQR Optimality, Hamiltonian Spectrum, and Discrete Pontryagin Equations |
| `LQR/DiscreteRiccatiBellman` | 41 | Discrete-Time LQR: Bellman Dynamic Programming, Stochastic Certainty Equivalence, and DARE |
| `TimeOptimalControl/Basic` | 40 | Bounded Null-Controllability and Time-Optimal Control of Linear Systems |
| `TimeOptimalControl/GeneralPosition` | 22 | Polyhedral General Position and the Pontryagin–Fattorini Bang-Bang Theorem |

### Bridge: Gaussian Entropic Optimal Transport, Bures Distance, and Schrödinger Duality

`PaperLib.Optimization.OptimalControl.GaussianBuresSchrodingerInterop.GaussianBuresBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalControl/GaussianBuresSchrodingerInterop/GaussianBuresBridge.lean) · 26 public theorems · 1 definitions · 1,312 lines

Cross-stack interoperability bridge connecting closed-form nondegenerate multivariate Gaussian entropic optimal transport (`MeasureTheory.gaussianEntropicCrossCov`, `MeasureTheory.gaussianEntropicCov`, `MeasureTheory.gaussianEntropicBures`, `MeasureTheory.gaussianEntropicPlan`, `MeasureTheory.gaussianEntropicPotentialFst`, `MeasureTheory.gaussianEntropicPotentialSnd`) with `TauCeti.entropicDualValue`, `TauCeti.schroedingerValue`, `TauCeti.sinkhornDivergence`, `TauCeti.gaussianWassersteinSq`, and `Matrix.buresWasserstein`:

1. **Block covariance symmetry, positive definiteness, and spectral representation**:
- `gaussianEntropicCov_symm_posDef`: joint covariance symmetry and strict positive definiteness.
- `gaussianEntropicCrossCov_zero`, `trace_gaussianEntropicCrossCov_zero`, `gaussianEntropicBures_zero`: exact `ε = 0` recovery of Bures–Wasserstein covariance distance.
- `trace_gaussianEntropicCrossCov_eq_sum_eigenvalues`, `det_smul_gaussianEntropicCrossCov_add_one_eq_prod_eigenvalues`, `gaussianEntropicBures_eq_sum_eigenvalues`: exact spectral eigenvalue decompositions via `A^{1/2} B A^{1/2}`.
2. **Quadratic Schrödinger dual potentials and static Schrödinger value**:
- `integrable_and_integral_entropicGibbsFactor_gaussianEntropicPotentials`
- `integral_gaussianEntropicPotentialFst_and_Snd`, `entropicDualValue_gaussianEntropicPotentials`, `exists_ae_eq_add_const_of_entropicDualValue_eq_gaussian`
- `schroedingerValue_tilted_gaussian_eq`: static Schrödinger value and unique minimizer bridge.
3. **Zero-regularization (`ε → 0⁺`) and infinite-regularization (`ε → ∞`) limits**:
- `gaussianEntropicBures_zeroReg_limit`, `entropicTransportCost_gaussian_tendsto_zeroReg`
- `gaussianEntropicCrossCov_tendsto_atTop_zero`, `gaussianEntropicBures_tendsto_atTop`, `klDiv_gaussianEntropicPlan_prod_tendsto_atTop`, `etvDist_gaussianEntropicPlan_prod_tendsto_atTop`, `entropicTransportCost_gaussian_tendsto_atTop`
4. **Debiased Gaussian Sinkhorn divergence and self-bias vanishing**:
- `gaussianEntropicBuresDebiased`, `gaussianEntropicBuresDebiased_def`, `gaussianEntropicBures_selfDebiased_zero`, `gaussianEntropicBures_self_pos`, `sinkhornDivergence_multivariateGaussian_eq`, `sinkhornDivergence_multivariateGaussian_zeroReg_limit`, `sinkhornDivergence_multivariateGaussian_tendsto_atTop`
5. **Non-vacuity witness (`Fin 2`)**:
- `gaussianBuresSchrodinger_finTwo_witness`

**Public declarations** (extracted from source; the module docstring lists none)

`gaussianEntropicCov_symm_posDef`, `gaussianEntropicCrossCov_zero`, `trace_gaussianEntropicCrossCov_zero`, `gaussianEntropicBures_zero`, `trace_gaussianEntropicCrossCov_eq_sum_eigenvalues`, `det_smul_gaussianEntropicCrossCov_add_one_eq_prod_eigenvalues`, `gaussianEntropicBures_eq_sum_eigenvalues`, `integrable_and_integral_entropicGibbsFactor_gaussianEntropicPotentials`, `entropicDualValue_gaussianEntropicPotentials`, `integral_gaussianEntropicPotentialFst_and_Snd`, `exists_ae_eq_add_const_of_entropicDualValue_eq_gaussian`, `schroedingerValue_tilted_gaussian_eq`, `gaussianEntropicBures_zeroReg_limit`, `entropicTransportCost_gaussian_tendsto_zeroReg`, `gaussianEntropicCrossCov_tendsto_atTop_zero`, `gaussianEntropicBures_tendsto_atTop`, `klDiv_gaussianEntropicPlan_prod_tendsto_atTop`, `etvDist_gaussianEntropicPlan_prod_tendsto_atTop`, `entropicTransportCost_gaussian_tendsto_atTop`, `gaussianEntropicBuresDebiased`, `gaussianEntropicBuresDebiased_def`, `sinkhornDivergence_multivariateGaussian_eq`, `gaussianEntropicBures_selfDebiased_zero`, `gaussianEntropicBures_self_pos`, `sinkhornDivergence_multivariateGaussian_zeroReg_limit`, `sinkhornDivergence_multivariateGaussian_tendsto_atTop`, `gaussianBuresSchrodinger_finTwo_witness`

**Sources**: [Villani 2013](https://doi.org/10.1007/978-3-540-71050-9), *Optimal Transport: Old and New*; [Santambrogio 2015](https://doi.org/10.1007/978-3-319-20828-2), *Optimal Transport for Applied Mathematicians: Calculus of Variations, PDEs, and Modeling*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bhatia, Jain & Lim 2018](https://doi.org/10.1016/j.exmath.2018.01.002), *On the Bures–Wasserstein distance between positive definite matrices*


### Continuous-Time CARE LQR Optimality, Hamiltonian Spectrum, and Discrete Pontryagin Equations

`PaperLib.Optimization.OptimalControl.LQR.ContinuousCAREPontryagin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalControl/LQR/ContinuousCAREPontryagin.lean) · 43 public theorems · 3 definitions · 1,398 lines

This module develops three interconnected pillars of linear-quadratic and Pontryagin optimal control under standard Lean axioms:

1. **Continuous-time infinite-horizon LQR optimality and Hurwitz stabilization**:
- Optimal closed-loop state trajectory `careOptimalTrajectory` and feedback control `careOptimalControl`, with exponential decay, asymptotic stabilization to `0`, and exact finite-horizon completion of squares `care_completionOfSquares_finiteHorizon`.
- Infinite-horizon LQR global optimality and uniqueness of optimal feedback `care_completionOfSquares_optimality`: for any stabilizing CARE solution `P` with `R.PosDef`, the infinite-horizon quadratic cost of `(x*, u*)` is integrable on `[0, ∞)` and equals `x₀ ⬝ᵥ (P *ᵥ x₀)`, which is a global lower bound over all stabilizing admissible pairs `(x, u)` with equality iff `u t = -(Matrix.careGain B R P *ᵥ x t)` for all `t ≥ 0`.
2. **Symplectic Hamiltonian matrix `H` and spectrum symmetry**:
- The `2n × 2n` LQR Hamiltonian matrix `careHamiltonianMatrix A B R Q` with symplectic symmetry `(Matrix.J n ℝ * H).IsSymm`, `Hᵀ * J + J * H = 0`, `J⁻¹ * H * J = -Hᵀ`, invariant Lagrangian graph of any CARE solution `P`, and block-triangular characteristic polynomial factorization `careHamiltonianMatrix_charpoly_eq_mul`.
- Characteristic polynomial evenness `careHamiltonianMatrix_charpoly_eval_neg` and full symplectic spectrum symmetry `λ ∈ σ(H) ↔ -λ ∈ σ(H) ↔ star λ ∈ σ(H) ↔ -star λ ∈ σ(H)`.
- Absence of purely imaginary eigenvalues `careHamiltonianMatrix_no_imag_spectrum` under stabilizability and detectability (both for `Q = Cᵀ * C` and for general `Q.PosSemidef` with `Matrix.IsContinuousDetectable A (CFC.sqrt Q)`).
3. **Discrete-time Pontryagin costate optimality equations**:
- Necessary conditions `discretePontryagin_costate_necessary` (unconstrained) and `discretePontryagin_costate_necessary_constrained` (convex control constraints).
- Global sufficiency `discretePontryagin_costate_sufficient_linear_convex` and exact necessary-and-sufficient characterizations `discretePontryagin_costate_necessary_sufficient` and `discretePontryagin_costate_necessary_sufficient_unconstrained` for affine dynamics with differentiable jointly convex stage costs and convex terminal cost.
4. **Non-degenerate positive and negative witnesses**:
- Concrete `2 × 2` continuous CARE optimal LQR and Hamiltonian spectrum witness (`P = (1+√2) I₂`, Hamiltonian spectrum `{±√2}`).
- Concrete `2 × 2` harmonic-oscillator negative witness with purely imaginary Hamiltonian eigenvalue `i` when stabilizability and detectability fail.
- Concrete `2`-step linear-quadratic discrete Pontryagin witness and `1`-step non-convex stationary non-minimizer witness.

**Public declarations** (extracted from source; the module docstring lists none)

`careOptimalTrajectory`, `careOptimalTrajectory_def`, `careOptimalTrajectory_apply`, `careOptimalTrajectory_zero`, `careOptimalControl`, `careOptimalControl_def`, `careOptimalControl_apply`, `careOptimalControl_zero`, `hasDerivAt_careOptimalTrajectory`, `continuous_careOptimalTrajectory`, `continuous_careOptimalControl`, `exists_exp_decay_careOptimalTrajectory`, `tendsto_careOptimalTrajectory_atTop_zero`, `care_completionOfSquares_finiteHorizon`, `integrableOn_stageCost_careOptimal`, `integral_stageCost_careOptimal`, `care_completionOfSquares_optimality`, `careHamiltonianMatrix`, `careHamiltonianMatrix_def`, `careHamiltonianMatrix_toBlocks₁₁`, `careHamiltonianMatrix_toBlocks₁₂`, `careHamiltonianMatrix_toBlocks₂₁`, `careHamiltonianMatrix_toBlocks₂₂`, `careHamiltonianMatrix_apply`, `isSymm_J_mul_careHamiltonianMatrix`, `transpose_careHamiltonianMatrix_mul_J_add`, `inv_J_mul_careHamiltonianMatrix_mul_J`, `careHamiltonianMatrix_invariantGraph`, `careHamiltonianMatrix_lagrangianGraph`, `careHamiltonianMatrix_charpoly_eq_mul`, `careHamiltonianMatrix_charpoly_eval_neg`, `careHamiltonianMatrix_spectrum_neg`, `careHamiltonianMatrix_spectrum_star`, `careHamiltonianMatrix_spectrum_neg_star`, `careHamiltonianMatrix_no_imag_spectrum`, `careHamiltonianMatrix_not_mem_imag_spectrum`, `careHamiltonianMatrix_no_imag_spectrum_of_posSemidef`, `discretePontryagin_costate_necessary`, `discretePontryagin_costate_necessary_constrained`, `discretePontryagin_costate_sufficient_linear_convex` …

**Sources**: [Borrelli, Bemporad & Morari 2017](https://doi.org/10.1017/9781139061759), *Predictive Control for Linear and Hybrid Systems*; [Sastry 1999](https://doi.org/10.1007/978-1-4757-3108-8), *Nonlinear Systems*; [Wonham 1968](https://doi.org/10.1137/0306044), *On a Matrix Riccati Equation of Stochastic Control*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Benner, Li & Penzl 2008](https://doi.org/10.1002/nla.622), *Numerical solution of large-scale Lyapunov equations, Riccati equations, and linear-quadratic optimal control problems*


### Discrete-Time LQR: Bellman Dynamic Programming, Stochastic Certainty Equivalence, and DARE

`PaperLib.Optimization.OptimalControl.LQR.DiscreteRiccatiBellman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalControl/LQR/DiscreteRiccatiBellman.lean) · 41 public theorems · 8 definitions · 1,247 lines

This module develops discrete-time linear-quadratic regulator (LQR) synthesis over finite-dimensional real state and input spaces under standard Lean axioms:

1. **Discrete Riccati operator and backward Bellman recursion**: backward Riccati value matrices, time-varying feedback gains, and quadratic Bellman value functions on canonical `Matrix` carriers over `ℝ`, with symmetry, positive semidefiniteness, stabilized Joseph form, and Loewner monotonicity.
2. **Finite-horizon Bellman dynamic programming**: single-step `IsLeast` characterization and complete finite-horizon value-function optimality and uniqueness of the optimal state-feedback law.
3. **Stochastic additive-noise LQR and certainty equivalence**: noisy affine trajectories, pathwise costs, trace-covariance evaluation, zero cross-expectation under independence, expected-cost completion of squares with additive noise penalty `∑ Tr(P_{t+1} Σ_w)`, and certainty-equivalence optimality.
4. **Infinite-horizon DARE monotone fixed-point and stabilization**: unified convergence, unique stabilizing solution, closed-loop Schur stability, and infinite-horizon optimal feedback.

**Main definitions**

- `PaperLib.Optimization.OptimalControl.LQR.riccatiStep`: discrete-time Riccati operator $\mathcal{T}_{A, B, Q, R}(P)$.
- `PaperLib.Optimization.OptimalControl.LQR.backwardRiccati`: backward Riccati value-function matrices $P_t = P^{(N - t)}$ with terminal condition $P_N = P_f$.
- `PaperLib.Optimization.OptimalControl.LQR.backwardGain`: time-varying backward LQR feedback gain $K_t = (R + B^\top P_{t+1} B)^{-1} B^\top P_{t+1} A$.
- `PaperLib.Optimization.OptimalControl.LQR.bellmanValueQuad`: quadratic Bellman value function $V_P(x) = x^\top P x$.
- `PaperLib.Optimization.OptimalControl.LQR.stochasticTrajectory`: noisy affine state trajectory $x(t, \omega)$ under additive disturbance $w(t, \omega)$.
- `PaperLib.Optimization.OptimalControl.LQR.stochasticFiniteCost`: pathwise finite-horizon stochastic LQR cost $J_N(\omega)$.
- `PaperLib.Optimization.OptimalControl.LQR.stochasticOptimalTrajectory`, `PaperLib.Optimization.OptimalControl.LQR.stochasticOptimalControl`: certainty-equivalence closed-loop trajectory and state-feedback law.

**Main results**

- `PaperLib.Optimization.OptimalControl.LQR.isSymm_riccatiStep`, `PaperLib.Optimization.OptimalControl.LQR.posSemidef_riccatiStep`, `PaperLib.Optimization.OptimalControl.LQR.riccatiStep_loewner_mono`, `PaperLib.Optimization.OptimalControl.LQR.riccatiStep_eq_joseph`, `PaperLib.Optimization.OptimalControl.LQR.backwardRiccati_step`, `PaperLib.Optimization.OptimalControl.LQR.posSemidef_backwardRiccati`, `PaperLib.Optimization.OptimalControl.LQR.bellmanValueQuad_nonneg`: structural, positivity, Joseph, and monotonicity properties of the backward Riccati recursion.
- `PaperLib.Optimization.OptimalControl.LQR.bellman_oneStep_isLeast`, `PaperLib.Optimization.OptimalControl.LQR.finiteHorizonLQR_bellman_optimalGain`: single-step and finite-horizon Bellman dynamic programming optimality and feedback uniqueness.
- `PaperLib.Optimization.OptimalControl.LQR.integral_quadForm_eq_trace_mul`, `PaperLib.Optimization.OptimalControl.LQR.integral_cross_quadForm_eq_zero_of_indep`: trace covariance identity and zero cross-expectation under independence.
- `PaperLib.Optimization.OptimalControl.LQR.stochasticLQR_pathwise_completionOfSquares`
- `PaperLib.Optimization.OptimalControl.LQR.stochasticLQR_completionOfSquares_expectedCost`
- `PaperLib.Optimization.OptimalControl.LQR.stochasticLQR_completionOfSquares_expectedCost_of_indep`
- `PaperLib.Optimization.OptimalControl.LQR.stochasticLQR_certaintyEquivalence_optimal`
- `PaperLib.Optimization.OptimalControl.LQR.stochasticLQR_certaintyEquivalence_optimal_of_indep`: stochastic LQR completion of squares and certainty-equivalence optimality.
- `PaperLib.Optimization.OptimalControl.LQR.dare_monotoneFixedPoint_stabilizing`, `PaperLib.Optimization.OptimalControl.LQR.dare_monotoneFixedPoint_stabilizing_of_posSemidef`: infinite-horizon DARE monotone convergence, unique stabilizing solution, and optimal feedback.

**Sources**: Bertsekas 2017, *Dynamic Programming and Optimal Control, Volume I*; Lancaster & Rodman 1995, *Algebraic Riccati Equations*; Anderson & Moore 1990, *Optimal Control: Linear Quadratic Methods*


### Bounded Null-Controllability and Time-Optimal Control of Linear Systems

`PaperLib.Optimization.OptimalControl.TimeOptimalControl.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalControl/TimeOptimalControl/Basic.lean) · 40 public theorems · 5 definitions · 1,428 lines

Continuous-time constrained linear control theory on `[0, ∞)` for finite index types `d` and `l`:

1. **Measurable constrained controls and linear trajectories**: `PaperLib.Matrix.IsMeasurableControlOnIci`, `PaperLib.Matrix.boxControlConstraint`, time-shift and piecewise gluing closure, interval integrability under bounded constraints, the cocycle identity for `Matrix.linearVariationOfConstants`, and equivalence with the Carathéodory integral equation $z(t) + \int_0^t A z = z_0 + \int_0^t B u$.
2. **Bounded null-controllability of Hurwitz controllable systems (Evans, Theorem 2.5)**: open-left-half-plane spectrum equivalence for `Matrix.IsHurwitzStable`, rank equivalence for `Matrix.IsControllable`, and `PaperLib.Matrix.exists_boxControl_linearVariationOfConstants_eq_zero`.
3. **Filippov–Evans existence of time-optimal controls**: `PaperLib.Matrix.IsTimeOptimalLinearControl` and `PaperLib.Matrix.exists_isLeast_timeOptimal_linearVariationOfConstants` on nonempty compact convex sets.
4. **Explicit 1D damped closed-form solution and sharpness witnesses**: optimal time $T = \lambda^{-1} \log(1 + \lambda a^{-1} |c|)$, extremal bang control, a.e. uniqueness on `(0, T]`, and counterexamples for Hurwitz and controllability.

**Main declarations**

- `PaperLib.Matrix.IsMeasurableControlOnIci`, `PaperLib.Matrix.isMeasurableControlOnIci_def`, `PaperLib.Matrix.isMeasurableControlOnIci_iff`, `PaperLib.Matrix.isMeasurableControlOnIci_const`, `PaperLib.Matrix.IsMeasurableControlOnIci.shift_add`, `PaperLib.Matrix.IsMeasurableControlOnIci.ite_lt`, `PaperLib.Matrix.IsMeasurableControlOnIci.ite_le`, `PaperLib.Matrix.IsMeasurableControlOnIci.piecewise_shift`, `PaperLib.Matrix.IsMeasurableControlOnIci.intervalIntegrable_mulVec`.
- `PaperLib.Matrix.boxControlConstraint`, `PaperLib.Matrix.boxControlConstraint_def`, `PaperLib.Matrix.mem_boxControlConstraint_iff`, `PaperLib.Matrix.isCompact_boxControlConstraint`, `PaperLib.Matrix.convex_boxControlConstraint`, `PaperLib.Matrix.nonempty_boxControlConstraint`.
- `PaperLib.Matrix.linearVariationOfConstants_add_time`, `PaperLib.Matrix.integralEq_linearVariationOfConstants_neg`, `PaperLib.Matrix.eq_linearVariationOfConstants_neg_iff_integralEq`.
- `PaperLib.Matrix.isHurwitzStable_iff_spectrum_map_ofReal`, `PaperLib.Matrix.isControllable_iff_rank_controllabilityMatrix`, `PaperLib.Matrix.IsHurwitzStable.exists_boxControl_linearVariationOfConstants_eq_zero`, `PaperLib.Matrix.exists_boxControl_linearVariationOfConstants_eq_zero`, `PaperLib.Matrix.exists_boxControl_linearVariationOfConstants_eq_zero_fin`.
- `PaperLib.Matrix.IsTimeOptimalLinearControl`, `PaperLib.Matrix.isTimeOptimalLinearControl_def`, `PaperLib.Matrix.isTimeOptimalLinearControl_iff`, `PaperLib.Matrix.IsTimeOptimalLinearControl.isLeast`, `PaperLib.Matrix.exists_isLeast_timeOptimal_linearVariationOfConstants`, `PaperLib.Matrix.exists_isLeast_timeOptimal_linearVariationOfConstants_of_hurwitz`.
- `PaperLib.Real.scalarDampedOptimalTime`, `PaperLib.Real.scalarDampedOptimalControl`, `PaperLib.Real.isLeast_scalarDampedTimeOptimal`, `PaperLib.Matrix.isTimeOptimalLinearControl_fin_one_damped`.
- `PaperLib.Matrix.not_exists_boxControl_linearVariationOfConstants_eq_zero_of_not_hurwitz`, `PaperLib.Matrix.not_exists_boxControl_linearVariationOfConstants_eq_zero_of_not_controllable`.

**Sources**: [Fattorini 1999](https://doi.org/10.1017/cbo9780511574795), *Infinite Dimensional Optimization and Control Theory*; [Coron 2009](https://doi.org/10.1090/surv/136), *Control and Nonlinearity*; [Fattorini 1964](https://doi.org/10.1137/0302005), *Time-Optimal Control of Solutions of Operational Differenital Equations*; [Filippov 1962](https://doi.org/10.1137/0301006), *On Certain Questions in the Theory of Optimal Control*; [Clarke & Vinter 1987](https://doi.org/10.1137/0325071), *The Relationship between the Maximum Principle and Dynamic Programming*


### Polyhedral General Position and the Pontryagin–Fattorini Bang-Bang Theorem

`PaperLib.Optimization.OptimalControl.TimeOptimalControl.GeneralPosition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/OptimalControl/TimeOptimalControl/GeneralPosition.lean) · 22 public theorems · 6 definitions · 1,460 lines

Polyhedral edge characterization, Pontryagin's general position condition for compact convex polyhedra and hyperrectangles, and the Pontryagin–Fattorini bang-bang and finite-switchings theorem for linear time-optimal control in $\mathbb{R}^m$.

**Main declarations**

- `PaperLib.Convex.isFace_isMaxOn_of_isCompactPolyhedron`, `PaperLib.Convex.IsFace.exists_isEdge_subset`, `PaperLib.Convex.existsUnique_extremePoint_isMaxOn_of_isCompactPolyhedron`: polyhedral edge existence in non-singleton faces and unique extreme-point maximization.
- `PaperLib.Convex.isCompactPolyhedron_box`, `PaperLib.Convex.mem_extremePoints_box_iff`, `PaperLib.Convex.exists_isEdge_mem_vectorSpan_box_iff`: hyperrectangle polyhedrality, extreme points, and coordinate-axis edge classification.
- `PaperLib.Matrix.IsInGeneralPosition`, `PaperLib.Matrix.isInGeneralPosition_def`, `PaperLib.Matrix.isInGeneralPosition_iff`, `PaperLib.Matrix.isInGeneralPosition_neg_left_iff`, `PaperLib.Matrix.isInGeneralPosition_box_iff`, `PaperLib.Matrix.isInGeneralPosition_box_of_diagonal_injective`, `PaperLib.Matrix.isInGeneralPosition_box_of_diagonal_strictMono`: general position and Vandermonde.
- `PaperLib.Matrix.HasFiniteVertexSwitchingsOn`, `PaperLib.Matrix.hasFiniteVertexSwitchingsOn_def`, `PaperLib.Matrix.hasFiniteVertexSwitchingsOn_iff`, `PaperLib.Matrix.HasFiniteVertexSwitchingsOn.ae_mem_extremePoints`, `PaperLib.Matrix.HasFiniteVertexSwitchingsOn.exists_strictMono`: piecewise-constant vertex controls.
- `PaperLib.Matrix.timeOptimal_hasFiniteVertexSwitchingsOn_of_isInGeneralPosition`, `PaperLib.Matrix.timeOptimal_neg_hasFiniteVertexSwitchingsOn_of_isInGeneralPosition`, `PaperLib.Matrix.timeOptimal_box_bang_bang_of_isInGeneralPosition`, `PaperLib.Matrix.timeOptimal_neg_box_bang_bang_of_isInGeneralPosition`: Pontryagin–Fattorini theorems.
- `PaperLib.Matrix.not_isInGeneralPosition_fin_two_diagonal_one`, `PaperLib.Matrix.exists_timeOptimal_not_bang_bang_of_not_isInGeneralPosition`: `Fin 2` witnesses.

**Sources**: [Fattorini 1999](https://doi.org/10.1017/cbo9780511574795), *Infinite Dimensional Optimization and Control Theory*; [Clarke 2013](https://doi.org/10.1007/978-1-4471-4820-3), *Functional Analysis, Calculus of Variations and Optimal Control*; [Fattorini 1964](https://doi.org/10.1137/0302005), *Time-Optimal Control of Solutions of Operational Differenital Equations*; [Filippov 1962](https://doi.org/10.1137/0301006), *On Certain Questions in the Theory of Optimal Control*


