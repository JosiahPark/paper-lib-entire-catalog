# Model Free Control

Area `PaperLib.Optimization.ModelFreeControl` of DeepMind's PaperLib: 3 modules, 85 public theorems, 17 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 21 | Ultra-Local Models, Intelligent Proportional Controllers, and Operational Laplace Identities |
| `Estimator` | 27 | Sliding-Window Algebraic and Closed-Loop Boxcar Estimators for Model-Free Control |
| `SecondOrder` | 37 | Second-Order Ultra-Local Models, Intelligent PD Control, and Algebraic Estimators |

### Ultra-Local Models, Intelligent Proportional Controllers, and Operational Laplace Identities

`PaperLib.Optimization.ModelFreeControl.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ModelFreeControl/Basic.lean) · 21 public theorems · 4 definitions · 744 lines

This module develops the continuous-time foundations of SISO first-order model-free control (MFC) on canonical `Mathlib` and `TauCeti` types:

1. **Ultra-local models and intelligent proportional (iP) control**: `Dynamics.IsUltraLocalSolOn`, `Dynamics.IsUltraLocalSol`, and `Dynamics.ipControl`, with complete definitional and `@[simp]` evaluation APIs.
2. **Exact cancellation, exponential stability, ISS, and CICS**:
- Exact closed-loop error ODE `e' = -K_P e + (F - Fhat)` and F-cancellation `e' + K_P e = 0` (`Dynamics.hasDerivAt_sub_of_ipControl`, `Dynamics.hasDerivAt_sub_of_ipControl_exact`).
- Exact exponential solution `e t = e t₀ * exp (-K_P * (t - t₀))` and bidirectional stability characterization `Tendsto e atTop (𝓝 0) ↔ 0 < K_P` (`Dynamics.eq_mul_exp_of_hasDerivAt`, `Dynamics.tendsto_zero_iff_pos_of_hasDerivAt`).
- Perturbed variation-of-constants identity, exponential Input-to-State Stability (ISS), positively invariant tracking-error corridor, and Converging-Input Converging-State (CICS) theorem (`Dynamics.eq_variationOfConstants_scalar`, `Dynamics.abs_le_iss_scalar`, `Dynamics.abs_le_of_iss_corridor`, `Dynamics.tendsto_zero_of_ipControl_cics`).
3. **Laplace-domain operational identities**: using `TauCeti.integrableOn_mul_cexp_neg_mul` and `TauCeti.differentiableOn_integral_mul_cexp_neg_mul`, establishes linear growth, half-plane integrability, the first operational equation `z * Y(z) = Φ / z + α * U(z) + y(0)` (`Dynamics.laplaceTransform_ultraLocal_eq`), and holomorphic differentiation `Y(z) + z * deriv Y z = -Φ / z ^ 2 + α * deriv U z` (`Dynamics.laplaceTransform_ultraLocal_deriv_eq`).
4. **Non-vacuity and sharpness witnesses**: closed-form active iP tracking trajectory for `F(t) = sin t` and sharpness counterexample for `K_P = 0`.

**Main declarations**

- `Dynamics.IsUltraLocalSolOn`, `Dynamics.isUltraLocalSolOn_def`, `Dynamics.isUltraLocalSolOn_iff`, `Dynamics.IsUltraLocalSol`, `Dynamics.isUltraLocalSol_def`, `Dynamics.isUltraLocalSol_iff`.
- `Dynamics.ipControl`, `Dynamics.ipControl_def`, `Dynamics.ipControl_apply`, `Dynamics.ipControl_eq_of_hasDerivAt`, `Dynamics.hasDerivAt_sub_of_ipControl`, `Dynamics.hasDerivAt_sub_of_ipControl_exact`, `Dynamics.eq_mul_exp_of_hasDerivAt`, `Dynamics.tendsto_zero_iff_pos_of_hasDerivAt`.
- `Dynamics.eq_variationOfConstants_scalar`, `Dynamics.abs_le_iss_scalar`, `Dynamics.abs_le_of_iss_corridor`, `Dynamics.tendsto_zero_of_ipControl_cics`.
- `Dynamics.laplaceTransform`, `Dynamics.laplaceTransform_def`, `Dynamics.laplaceTransform_apply`, `Dynamics.laplaceTransform_ultraLocal_eq`, `Dynamics.laplaceTransform_ultraLocal_deriv_eq`.
- `Dynamics.exists_ipControl_sin_witness_and_sharpness`.

**Sources**: [Grüne & Pannek 2011](https://doi.org/10.1007/978-0-85729-501-9), *Nonlinear Model Predictive Control*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Fliess & Join 2013](https://doi.org/10.1080/00207179.2013.810345), *Model-free control*; [Mboup, Join & Fliess 2008](https://doi.org/10.1007/s11075-008-9236-1), *Numerical differentiation with annihilators in noisy environment*; [Lafont, Balmat, Pessel & Fliess 2014](https://doi.org/10.1016/j.compag.2014.11.008), *A model-free control strategy for an experimental greenhouse with an application to fault accommodation*


### Sliding-Window Algebraic and Closed-Loop Boxcar Estimators for Model-Free Control

`PaperLib.Optimization.ModelFreeControl.Estimator` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ModelFreeControl/Estimator.lean) · 27 public theorems · 4 definitions · 877 lines

This module formalizes the two real-time remainder estimators `Fhat` for the first-order ultra-local model `y' = F + α * u` and their low-pass filtering properties:

1. **Quadratic probability kernel and sliding-window algebraic estimator**: `Dynamics.mfcAlgebraicKernel` (`w_τ(s) = 6 s (τ - s) / τ ^ 3`) and `Dynamics.mfcAlgebraicEst` over `[t - τ, t]`, together with the equivalent unshifted-variable representation (`Dynamics.mfcAlgebraicEst_eq_intervalIntegral`), unit-mass and lag-moment identities, exact control cancellation (`Dynamics.mfcAlgebraicEst_eq_kernel_integral`), exact constant-`F` recovery (`Dynamics.mfcAlgebraicEst_eq_const`), `L^∞` unit gain, `L`-Lipschitz tracking error `≤ L * τ / 2`, and quadratic `O(1 / (ω * τ)^2)` sinusoidal roll-off (`Dynamics.abs_mfcAlgebraicEst_sin_le`).
2. **Boxcar moving-average filter and closed-loop iP estimator**: `Dynamics.boxcarFilter` and `Dynamics.mfcBoxcarEst`, exact closed-loop residual identity `Dynamics.mfcBoxcarEst_eq_boxcarFilter_sub`, ideal closed-loop cancellation `Dynamics.mfcBoxcarEst_eq_boxcarFilter_of_closedLoop`, constant recovery, `L^∞` unit gain, `L`-Lipschitz error `≤ L * τ / 2`, and `O(1 / (|ω| * τ))` sinusoidal attenuation (`Dynamics.abs_boxcarFilter_sin_le`).
3. **Non-vacuity witness**: `Dynamics.exists_mfcAlgebraicEst_linear_witness` verifying exact cancellation and exact `1`-Lipschitz bias `τ / 2` on `y(t) = t ^ 2 / 2 + 3 * t` (`F(t) = t`, `α = 3`, `u ≡ 1`).

**Main declarations**

- `Dynamics.mfcAlgebraicKernel`, `Dynamics.mfcAlgebraicKernel_def`, `Dynamics.mfcAlgebraicKernel_apply`, `Dynamics.continuous_mfcAlgebraicKernel`, `Dynamics.mfcAlgebraicKernel_nonneg`, `Dynamics.integral_mfcAlgebraicKernel_eq_one`, `Dynamics.integral_tau_sub_mul_mfcAlgebraicKernel`.
- `Dynamics.mfcAlgebraicEst`, `Dynamics.mfcAlgebraicEst_def`, `Dynamics.mfcAlgebraicEst_apply`, `Dynamics.mfcAlgebraicEst_eq_intervalIntegral`, `Dynamics.mfcAlgebraicEst_eq_at_window`, `Dynamics.mfcAlgebraicEst_eq_kernel_integral`, `Dynamics.mfcAlgebraicEst_eq_const`, `Dynamics.abs_mfcAlgebraicEst_le`, `Dynamics.abs_mfcAlgebraicEst_sub_le_of_lipschitz`, `Dynamics.abs_mfcAlgebraicEst_sin_le`.
- `Dynamics.boxcarFilter`, `Dynamics.boxcarFilter_def`, `Dynamics.boxcarFilter_apply`, `Dynamics.mfcBoxcarEst`, `Dynamics.mfcBoxcarEst_def`, `Dynamics.mfcBoxcarEst_apply`, `Dynamics.mfcBoxcarEst_eq_boxcarFilter_sub`, `Dynamics.mfcBoxcarEst_eq_boxcarFilter_of_closedLoop`, `Dynamics.mfcBoxcarEst_eq_const_of_closedLoop`, `Dynamics.boxcarFilter_const`, `Dynamics.abs_boxcarFilter_le`, `Dynamics.abs_boxcarFilter_sub_le_of_lipschitz`, `Dynamics.abs_boxcarFilter_sin_le`.
- `Dynamics.exists_mfcAlgebraicEst_linear_witness`.

**Sources**: [Grüne & Pannek 2011](https://doi.org/10.1007/978-0-85729-501-9), *Nonlinear Model Predictive Control*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Mboup, Join & Fliess 2008](https://doi.org/10.1007/s11075-008-9236-1), *Numerical differentiation with annihilators in noisy environment*; [Fliess & Join 2013](https://doi.org/10.1080/00207179.2013.810345), *Model-free control*; [Lafont, Balmat, Pessel & Fliess 2014](https://doi.org/10.1016/j.compag.2014.11.008), *A model-free control strategy for an experimental greenhouse with an application to fault accommodation*


### Second-Order Ultra-Local Models, Intelligent PD Control, and Algebraic Estimators

`PaperLib.Optimization.ModelFreeControl.SecondOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/ModelFreeControl/SecondOrder.lean) · 37 public theorems · 9 definitions · 868 lines

This module develops the continuous-time foundations of SISO second-order model-free control (MFC) on canonical `Mathlib` types:

1. **Second-order ultra-local models and intelligent proportional-derivative (iPD) control**: `Dynamics.IsSecondOrderUltraLocalOn`, `Dynamics.IsSecondOrderUltraLocal`, and `Dynamics.ipdErrorControl`, together with closed-loop error cancellation (`Dynamics.hasDerivAt_ipd_error_closedLoop`).
2. **Riachy's derivative-free integral reformulation**: `Dynamics.riachyAuxOutput` (`y_aux(t) = e(t) + K_d ∫_c^t e(σ) dσ`), showing that `y_aux'(t) = e'(t) + K_d e(t)` (`Dynamics.hasDerivAt_riachyAuxOutput`) and that `y_aux` satisfies a first-order ultra-local model with effective remainder `F(t) + K_d e'(t)` (`Dynamics.hasDerivAt_deriv_riachyAuxOutput`).
3. **Second-order sliding-window algebraic remainder estimator**: the quartic Beta-type probability kernel `Dynamics.secondOrderAlgebraicKernel`, the annihilating quadratic weight `Dynamics.secondOrderAlgebraicWeight`, the sliding-window estimator `Dynamics.secondOrderAlgebraicEst`, exact control and state cancellation via twice integration by parts (`Dynamics.secondOrderAlgebraicEst_eq_kernel_integral`), exact recovery of constant remainders (`Dynamics.secondOrderAlgebraicEst_eq_const`), and uniform approximation error bounds (`Dynamics.abs_secondOrderAlgebraicEst_sub_le`).
4. **Quadratic Hurwitz criterion and Lyapunov exponential stabilization**: exact equivalence `Dynamics.isQuadraticHurwitz_iff_pos` (`IsQuadraticHurwitz K_d K_p ↔ 0 < K_d ∧ 0 < K_p`), the strict quadratic Lyapunov energy `Dynamics.ipdLyapunovEnergy`, negative-definite dissipation `Dynamics.hasDerivAt_ipdLyapunovEnergy`, explicit exponential energy decay `Dynamics.ipdLyapunovEnergy_le_exp`, asymptotic convergence `Dynamics.tendsto_zero_of_secondOrder_ipd`, and concrete Hurwitz and undamped trajectories (`Dynamics.exists_secondOrder_ipd_witness_and_sharpness`).

**Main declarations**

- `Dynamics.IsSecondOrderUltraLocalOn`, `Dynamics.isSecondOrderUltraLocalOn_def`, `Dynamics.isSecondOrderUltraLocalOn_iff`, `Dynamics.IsSecondOrderUltraLocal`, `Dynamics.isSecondOrderUltraLocal_def`, `Dynamics.isSecondOrderUltraLocal_iff`, `Dynamics.isSecondOrderUltraLocalOn_univ`.
- `Dynamics.ipdErrorControl`, `Dynamics.ipdErrorControl_def`, `Dynamics.ipdErrorControl_apply`, `Dynamics.hasDerivAt_ipd_error_closedLoop`.
- `Dynamics.riachyAuxOutput`, `Dynamics.riachyAuxOutput_def`, `Dynamics.riachyAuxOutput_apply`, `Dynamics.hasDerivAt_riachyAuxOutput`, `Dynamics.hasDerivAt_deriv_riachyAuxOutput`.
- `Dynamics.secondOrderAlgebraicKernel`, `Dynamics.secondOrderAlgebraicKernel_def`, `Dynamics.secondOrderAlgebraicKernel_apply`, `Dynamics.secondOrderAlgebraicKernel_nonneg`, `Dynamics.integral_secondOrderAlgebraicKernel_eq_one`.
- `Dynamics.secondOrderAlgebraicWeight`, `Dynamics.secondOrderAlgebraicWeight_def`, `Dynamics.secondOrderAlgebraicWeight_apply`, `Dynamics.integral_secondOrderAlgebraicWeight_eq_zero`, `Dynamics.integral_mul_secondOrderAlgebraicWeight_eq_zero`.
- `Dynamics.secondOrderAlgebraicEst`, `Dynamics.secondOrderAlgebraicEst_def`, `Dynamics.secondOrderAlgebraicEst_apply`, `Dynamics.secondOrderAlgebraicEst_eq_kernel_integral`, `Dynamics.secondOrderAlgebraicEst_eq_const`, `Dynamics.abs_secondOrderAlgebraicEst_sub_le`.
- `Dynamics.IsQuadraticHurwitz`, `Dynamics.isQuadraticHurwitz_def`, `Dynamics.isQuadraticHurwitz_iff`, `Dynamics.isQuadraticHurwitz_iff_pos`.
- `Dynamics.ipdLyapunovEnergy`, `Dynamics.ipdLyapunovEnergy_def`, `Dynamics.ipdLyapunovEnergy_apply`, `Dynamics.ipdLyapunovEnergy_nonneg`, `Dynamics.ipdLyapunovEnergy_le_mul`, `Dynamics.sq_le_ipdLyapunovEnergy`, `Dynamics.hasDerivAt_ipdLyapunovEnergy`, `Dynamics.ipdLyapunovEnergy_le_exp`, `Dynamics.tendsto_zero_of_secondOrder_ipd`, `Dynamics.exists_secondOrder_ipd_witness_and_sharpness`.

**Sources**: [Grüne & Pannek 2011](https://doi.org/10.1007/978-0-85729-501-9), *Nonlinear Model Predictive Control*; [Abou-Kandil, Freiling, Ionescu & Jank 2003](https://doi.org/10.1007/978-3-0348-8081-7), *Matrix Riccati Equations in Control and Systems Theory*; [Fliess & Join 2013](https://doi.org/10.1080/00207179.2013.810345), *Model-free control*; [Mboup, Join & Fliess 2008](https://doi.org/10.1007/s11075-008-9236-1), *Numerical differentiation with annihilators in noisy environment*; [Lafont, Balmat, Pessel & Fliess 2014](https://doi.org/10.1016/j.compag.2014.11.008), *A model-free control strategy for an experimental greenhouse with an application to fault accommodation*


