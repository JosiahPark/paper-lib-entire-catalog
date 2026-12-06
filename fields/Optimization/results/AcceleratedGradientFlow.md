# Accelerated Gradient Flow

Area `PaperLib.Optimization.AcceleratedGradientFlow` of DeepMind's PaperLib: 10 modules, 355 public theorems, 83 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BesselTrajectoryOscillation` | 50 | Bessel Quadratic Trajectories and Strongly Convex Oscillation Bounds |
| `DirectionalSubgradientFlow` | 16 | Directional Subgradient Damped Flows and Sparsity-Promoting Lasso Selection |
| `EulerScalingLimit` | 56 | Accelerated Gradient Step-Size Scaling Limits, Momentum Asymptotics, and Euler Stability |
| `GeneralizedProximalRate` | 29 | Generalized Proximal Momentum Acceleration: Weighted Summability and Cubic Strongly Convex Rates |
| `HigherOrderRate` | 19 | Higher-Order `O(μ^{-(α - 2) / 2} t^{-α})` Convergence for Strongly Convex Objectives |
| `LowFrictionCounterexample` | 43 | Low-Friction Counterexamples to Inverse-Quadratic Accelerated Gradient Flow Convergence |
| `PhaseTransitionRate` | 31 | Lyapunov Phase Transition at `r = 3`, Power-Convexity Cure, and Sharpness of Constant `2` |
| `SingularDampedEquation` | 61 | Singular Damped Gradient Equations: Integral Identities, Slope Bounds, and Uniqueness |
| `SingularDampedFlow` | 17 | Singular Damped Gradient Flows: Global Existence and Smoothed Convergence |
| `SpeedRestarting` | 33 | Speed-Restarted Accelerated Gradient Flow and Linear Convergence |

### Bessel Quadratic Trajectories and Strongly Convex Oscillation Bounds

`PaperLib.Optimization.AcceleratedGradientFlow.BesselTrajectoryOscillation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/BesselTrajectoryOscillation.lean) · 50 public theorems · 7 definitions · 1,442 lines

Flags: 1 formalization caveat

Exact Bessel representations for quadratic objectives under singular damped gradient flow and Sturm–Picone oscillation bounds for one-dimensional strongly convex objectives:

- `Optimization.besselDampedTrajectory`, `Optimization.singularDampedFlow_linear_apply`: closed-form scalar Bessel trajectory (`r > 0`).
- `Optimization.diagQuadObj`, `Optimization.diagQuadGrad`, `Optimization.exists_diagQuadObj_sub_le_inv_cube`, `Optimization.tendsto_cesaro_cube_mul_diagQuadObj_sub`, `Optimization.exists_ge_cube_mul_diagQuadObj_sub_ge`: separable quadratics, `O(1 / t^3)` decay, and Hankel Cesàro and frequent-oscillation lower bounds (`r = 3`).
- `Optimization.besselJNatZero_one_one_lt`, `Optimization.pi_lt_besselJNatZero_one_succ_sub`, `Optimization.besselJNatZero_one_gap_strictAnti`, `Optimization.besselJNatZero_one_succ_sub_lt_first`: `J_1` zero upper bound and gap monotonicity.
- `Optimization.singularDampedFlow_stationary`, `Optimization.oscillationRoot`, `Optimization.oscillationRoot_zero_lt`, `Optimization.oscillationRoot_succ_sub_lt`, `Optimization.pi_div_sqrt_lt_oscillationRoot_add_two_sub`, `Optimization.oscillationRoot_bounds_of_hasDerivAt`: discreteness, ordered enumeration, and `O(1 / √μ)` and `Ω(1 / √L)` root-spacing bounds for `C^1` strongly convex 1D flows (`r = 3`).

**Main declarations**

- `Optimization.besselDampedTrajectory`, `Optimization.diagQuadObj`, `Optimization.exists_diagQuadObj_sub_le_inv_cube`, `Optimization.tendsto_cesaro_cube_mul_diagQuadObj_sub`, `Optimization.exists_ge_cube_mul_diagQuadObj_sub_ge`.
- `Optimization.besselJNatZero_one_one_lt`, `Optimization.pi_lt_besselJNatZero_one_succ_sub`, `Optimization.besselJNatZero_one_gap_strictAnti`.
- `Optimization.oscillationRoot`, `Optimization.oscillationRoot_bounds_of_hasDerivAt`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Wibisono, Wilson & Jordan 2016](https://doi.org/10.1073/pnas.1614734113), *A variational perspective on accelerated methods in optimization*; [Polyak 1964](https://doi.org/10.1016/0041-5553(64)90137-5), *Some methods of speeding up the convergence of iteration methods*


### Directional Subgradient Damped Flows and Sparsity-Promoting Lasso Selection

`PaperLib.Optimization.AcceleratedGradientFlow.DirectionalSubgradientFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/DirectionalSubgradientFlow.lean) · 16 public theorems · 6 definitions · 734 lines

This module develops the nonsmooth continuous-time directional-subgradient extension of the `r = 3` damped second-order ODE `X''(t) + (3 / t) • X'(t) + G(X(t), X'(t)) = 0` on real Hilbert spaces:

1. **Rockafellar's directional derivative supremum and `IsDirectionalSubgradient`**: for globally convex `f : H → ℝ` continuous at `x`, `(f(x + s • p) - f(x)) / s → sSup {⟪ξ, p⟫ | ξ ∈ ∂f(x)}` as `s → 0⁺`, guaranteeing the existence of directional subgradients `G(x, p) ∈ ∂f(x)` maximizing `⟪ξ, p⟫` over `∂f(x)`.
2. **Nonsmooth `O(1 / t^2)` Lyapunov rate (`IsNonsmoothDampedSol`)**: along any `[0, α)` solution of `X''(t) + (3 / t) • X'(t) + G(X(t), X'(t)) = 0`, the right-hand difference quotient of `dampedLyapunovEnergy 3 f xStar X X'` converges to `2 * s * (f(X(s)) - f(xStar) - ⟪X(s) - xStar, G(X(s), X'(s))⟫) ≤ 0`, yielding monotonicity of the Lyapunov energy and `f(X(t)) - f(xStar) ≤ 2 * ‖x₀ - xStar‖^2 / t^2` on `(0, α)` (with automatic local Lipschitzness in finite dimensions).
3. **Sparsity-promoting Lasso directional subgradient (`lassoSparseSubgrad`)**: for `lassoObj A y lam x = 1 / 2 * ‖y - A x‖^2 + lam * ∑ i, |x_i|` (`lam ≥ 0`), we construct the soft-thresholded directional subgradient `lassoSparseSubgrad`, prove `IsDirectionalSubgradient` and Borel measurability in coordinates, and verify its soft-threshold formula at `x_i = p_i = 0`.

**Main declarations**

- `Optimization.tendsto_directional_quotient_eq_sSup`, `Optimization.IsDirectionalSubgradient`, `Optimization.exists_isDirectionalSubgradient`.
- `Optimization.IsNonsmoothDampedSol`, `Optimization.tendsto_right_slope_dampedLyapunovEnergy_nonsmooth`, `Optimization.sub_min_le_of_isNonsmoothDampedSol`.
- `Optimization.softThreshold`, `Optimization.lassoObj`, `Optimization.lassoSparseSubgrad`, `Optimization.isDirectionalSubgradient_lassoSparseSubgrad`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Alvarez, Attouch, Bolte & Redont 2002](https://doi.org/10.1016/s0021-7824(01)01253-3), *A second-order gradient-like dissipative dynamical system with Hessian-driven damping.*


### Accelerated Gradient Step-Size Scaling Limits, Momentum Asymptotics, and Euler Stability

`PaperLib.Optimization.AcceleratedGradientFlow.EulerScalingLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/EulerScalingLimit.lean) · 56 public theorems · 14 definitions · 1,421 lines

Discrete accelerated gradient schemes and singular damped flow `X'' + (r / t) X' + g(X) = 0`:

- `Optimization.nesterovTheta`, `Optimization.nesterovThetaMomentum`, logarithmic drift, `O(log k / k^2)` remainder, summability, and `Optimization.not_bigO_inv_sq_nesterovThetaMomentum`.
- `Optimization.dampedNesterovIter`, `Optimization.thetaNesterovIter`, and `Optimization.smoothedEulerPos`: velocity bounds, `O(δ^2) + o_s(1)` error, and scaling limits.
- `Optimization.eulerCharPoly`, Schur–Jury criteria, and `2 / L < 2 / √L` step-size separation.

**Main declarations**

- `Optimization.nesterovTheta`, `Optimization.nesterovThetaMomentum`, `Optimization.exists_abs_nesterovThetaMomentum_sub_le_log_div_sq`, `Optimization.summable_abs_nesterovThetaMomentum_sub`, `Optimization.not_bigO_inv_sq_nesterovThetaMomentum`.
- `Optimization.dampedNesterovIter`, `Optimization.thetaNesterovIter`, `Optimization.smoothedEulerPos`, `Optimization.smoothedEulerVel`.
- `Optimization.tendsto_max_norm_dampedNesterovIter_sub_singularDampedFlow`, `Optimization.tendsto_max_norm_thetaNesterovIter_sub_singularDampedFlow`, `Optimization.eulerCharPoly`, `Optimization.gradEulerMultiplier`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Wibisono, Wilson & Jordan 2016](https://doi.org/10.1073/pnas.1614734113), *A variational perspective on accelerated methods in optimization*; [Shi, Du, Jordan & Su 2021](https://doi.org/10.1007/s10107-021-01681-8), *Understanding the acceleration phenomenon via high-resolution differential equations*


### Generalized Proximal Momentum Acceleration: Weighted Summability and Cubic Strongly Convex Rates

`PaperLib.Optimization.AcceleratedGradientFlow.GeneralizedProximalRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/GeneralizedProximalRate.lean) · 29 public theorems · 6 definitions · 1,246 lines

For composite convex optimization `min_{x ∈ H} g(x) + ψ(x)` on a complete real Hilbert space `H` with `L`-smooth `g` and proper lower semicontinuous convex regularizer `ψ : H → EReal`, this module develops the high-friction generalized Nesterov forward–backward proximal-gradient scheme with momentum coefficient `(k - 1) / (k + r - 1)` (`r ≥ 3`, equivalent to `TauCeti.chambolleDossalWeight (r - 1)`):

- **Generalized Nesterov rational weights (`Optimization.genNesterovWeight`)**: correspondence between `TauCeti.chambolleDossalWeight (r - 1)` and momentum ratio `m / (m + r)` (`k = m + 1`), admissibility characterization `3 ≤ r`, and $O(1 / k^2)$ suboptimality decay `Optimization.compositeObj_sub_le_of_chambolleDossal`.
- **Discrete Lyapunov energy drop, weighted summability, and dense-block $o(1 / k^2)$ decay**: strict friction `3 < r` yields summability of `(k + r - 1) (F(x_k) - F(x^\star))` (`Optimization.summable_mul_compositeObj_sub_of_three_lt`), the exact series bound `(r - 1)^2 ‖x_0 - x^\star‖^2 / (2 s (r - 3))` (`Optimization.tsum_mul_compositeObj_sub_le_of_three_lt`), and vanishing geometric block infima `Optimization.tendsto_inf_sq_mul_compositeObj_sub_zero`.
- **Composite strongly convex proximal-gradient inequality and $O(1 / k^3)$ rate (`9 / 2 ≤ r`)**: strengthened proximal-gradient descent `Optimization.compositeObj_proxGradStep_sub_le_strongConvex` and cubic Lyapunov potential `Optimization.cubicProxLyapunov` establishing condition-number-free $O(1 / (s^{3/2} \sqrt{\mu} k^3))$ suboptimality decay `Optimization.compositeObj_sub_le_cubic_of_strongConvexOn`.

**Main declarations**

- `Optimization.genNesterovWeight`, `Optimization.compositeObj_sub_le_of_chambolleDossal`, `Optimization.summable_mul_compositeObj_sub_of_three_lt`, `Optimization.tsum_mul_compositeObj_sub_le_of_three_lt`, `Optimization.tendsto_inf_sq_mul_compositeObj_sub_zero`.
- `Optimization.cubicProxRateConst`, `Optimization.cubicProxLyapunov`, `Optimization.compositeObj_proxGradStep_sub_le_strongConvex`, `Optimization.compositeObj_sub_le_cubic_of_strongConvexOn`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Wibisono, Wilson & Jordan 2016](https://doi.org/10.1073/pnas.1614734113), *A variational perspective on accelerated methods in optimization*


### Higher-Order `O(μ^{-(α - 2) / 2} t^{-α})` Convergence for Strongly Convex Objectives

`PaperLib.Optimization.AcceleratedGradientFlow.HigherOrderRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/HigherOrderRate.lean) · 19 public theorems · 7 definitions · 831 lines

For `μ`-strongly convex objectives (`0 < μ`) and high-friction damping `r ≥ 3`, the continuous-time damped equation `X''(t) + (r / t) • X'(t) + ∇f(X(t)) = 0` achieves polynomial decay of order `t^{-α}` for every `2 ≤ α ≤ 2 * r / 3` (reaching `O(t^{-2 r / 3})` at the endpoint `α = 2 * r / 3`, and in particular `O(t^{-3})` as soon as `r ≥ 9 / 2`):

1. **Higher-order energy `higherDampedEnergy` and shifted functional `shiftedHigherEnergy`**: for `α > 2`, `higherDampedEnergy r α f xStar X X' t = t^α * (f(X(t)) - f(xStar)) + (2 * r - α)^2 * t^(α - 2) / 8 * ‖X(t) + (2 * t / (2 * r - α)) • X'(t) - xStar‖^2` and `shiftedHigherEnergy` subtracts `(α - 2) * (2 * r - α) * t^(α - 2) / 8 * ‖X(t) - xStar‖^2`, decreasing monotonically on `[t_α, ∞)` where `t_α = √((α - 2) * (2 * r - α) / (2 * μ))`.
2. **Threshold energy estimate at `t_α`**: decomposing `higherDampedAnchor` into `dampedAnchor` and `X(t) - xStar` bounds `higherDampedEnergy r α f xStar X X' t_α ≤ 2 * (r - 1)^2 * t_α^(α - 2) * ‖x₀ - xStar‖^2`.
3. **Bootstrap step and global `O(μ^{-(α - 2) / 2} t^{-α})` theorem**: an inductive bootstrap along the uniform partition of `[2, α]` upgrades `α = 2` to any `2 ≤ α ≤ 2 * r / 3` with explicit `(r, α)`-only constant `higherOrderRateConst r α`.

**Main declarations**

- `Optimization.higherDampedAnchor`, `Optimization.higherDampedEnergy`, `Optimization.shiftedHigherEnergy`, `Optimization.higherTransitionTime`.
- `Optimization.higherOrderRateConst`, `Optimization.higherOrderRateConst_pos`, `Optimization.sub_min_le_higherOrder_of_strongConvexOn`, `Optimization.sub_min_singularDampedFlow_higherOrder_le`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Wibisono, Wilson & Jordan 2016](https://doi.org/10.1073/pnas.1614734113), *A variational perspective on accelerated methods in optimization*; [Shi, Du, Jordan & Su 2021](https://doi.org/10.1007/s10107-021-01681-8), *Understanding the acceleration phenomenon via high-resolution differential equations*


### Low-Friction Counterexamples to Inverse-Quadratic Accelerated Gradient Flow Convergence

`PaperLib.Optimization.AcceleratedGradientFlow.LowFrictionCounterexample` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/LowFrictionCounterexample.lean) · 43 public theorems · 17 definitions · 1,466 lines

Flags: 1 formalization caveat

When `0 < r < 3`, the continuous-time accelerated gradient flow `\ddot{X}(t) + (r / t) \dot{X}(t) + \nabla f(X(t)) = 0` (`X(0) = x_0`, `\dot{X}(0) = 0`) fails to achieve a universal $O(1 / t^2)$ objective suboptimality rate across smooth convex functions:

- **Quadratic Bessel breakdown (`0 < r < 2`)**: `Optimization.singularDampedFlow` for `\lambda x` equals `Optimization.besselQuadSol`, with unbounded `t^2 (\lambda / 2) X(t)^2` as `t \to \infty`.
- **Smoothed Huber family (`Optimization.huberSmoothObj`)**: convex `(1 / \delta)`-smooth approximations of `|x|` with gradient `Optimization.huberSmoothGrad` and unique minimizer `0`.
- **Piecewise-smooth `|x|` trajectory and Huber transfer (`1 < r < 3`)**: explicit `C^1` trajectory `Optimization.absDampedPos` whose energy `Optimization.absDampedLyapunov` diverges across dyadic blocks, refuting universal $O(1 / t^2)$ convergence across smooth convex functions on `0 < r < 3`.

**Main declarations**

- `Optimization.besselQuadSol`, `Optimization.isSingularDampedGradSol_besselQuadSol`, `Optimization.exists_gt_sq_mul_quad_singularDampedFlow_of_lt_two`.
- `Optimization.huberSmoothObj`, `Optimization.huberSmoothGrad`, `Optimization.absDampedPos`, `Optimization.absDampedLyapunov`.
- `Optimization.exists_gt_absDampedLyapunov_of_lt_three`, `Optimization.exists_smooth_convex_gt_sq_mul_singularDampedFlow_of_lt_three`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Polyak 1964](https://doi.org/10.1016/0041-5553(64)90137-5), *Some methods of speeding up the convergence of iteration methods*


### Lyapunov Phase Transition at `r = 3`, Power-Convexity Cure, and Sharpness of Constant `2`

`PaperLib.Optimization.AcceleratedGradientFlow.PhaseTransitionRate` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/PhaseTransitionRate.lean) · 31 public theorems · 5 definitions · 954 lines

This module develops the smooth continuous-time Lyapunov convergence theory of the singular damped second-order gradient equation `X''(t) + (r / t) • X'(t) + ∇f(X(t)) = 0` on real inner product spaces, the fractional-power convexity cure in the low-friction regime `1 < r < 3`, and the sharpness of the optimal numerator `2` at `r = 3`:

1. **Damped Lyapunov energy and high-friction rates (`r ≥ 3`)**: for `dampedLyapunovEnergy r f xStar X X' t = 2 * t^2 / (r - 1) * (f(X(t)) - f(xStar)) + (r - 1) * ‖X(t) + (t / (r - 1)) • X'(t) - xStar‖^2`, we establish the exact derivative identity `E'(t) = 4 * t / (r - 1) * (f(X(t)) - f(xStar)) - 2 * t * ⟪X(t) - xStar, g(X(t))⟫`, monotonicity for `r ≥ 3`, the `O(1 / t^2)` objective bound `f(X(t)) - f(xStar) ≤ (r - 1)^2 * ‖x₀ - xStar‖^2 / (2 * t^2)` (giving `2 * ‖x₀ - xStar‖^2 / t^2` at `r = 3`), anchor boundedness `‖dampedAnchor r xStar X X' t‖^2 ≤ ‖x₀ - xStar‖^2`, and for `r > 3` global Lebesgue integrability and the weighted integral bound `∫ t in Ioi 0, t * (f(X(t)) - f(xStar)) ≤ (r - 1)^2 * ‖x₀ - xStar‖^2 / (2 * (r - 3))`.
2. **First-order gradient-flow comparison and power-convexity rate (`1 < r < 3`)**: we record the `O(1 / (2 t))` Lyapunov bound for `X'(t) + ∇f(X(t)) = 0`, and prove that when `1 < r` and `x ↦ (f x - f xStar)^((r - 1) / 2)` is convex, `dampedLyapunovEnergy` remains nonincreasing and recovers `f(X(t)) - f(xStar) ≤ (r - 1)^2 * ‖x₀ - xStar‖^2 / (2 * t^2)`.
3. **Sharpness of the constant `2` at `r = 3`**: we prove that no differentiable function on `ℝ` agreeing with `x ↦ x` on `[0, ∞)` can attain a global minimum at `0`, construct the smooth `L`-Lipschitz-gradient ramp family `smoothedRampObj L` with global minimum `-1 / (2 * L)` at `xStar = -1 / L`, identify the exact trajectory `x₀ - t^2 / 8` on `[0, 2 * √(2 * x₀)]`, and prove that for every `L > 0` and every `C < 2`, no bound `C * (x₀ - xStar)^2 / t^2` holds globally.

**Main declarations**

- `Optimization.dampedAnchor`, `Optimization.dampedLyapunovEnergy`, `Optimization.hasDerivAt_dampedLyapunovEnergy`.
- `Optimization.sub_min_le_of_three_le`, `Optimization.sub_min_le_two_div_sq_of_three`, `Optimization.integrableOn_mul_sub_min_of_three_lt`, `Optimization.setIntegral_mul_sub_min_le_of_three_lt`.
- `Optimization.gradientFlowEnergy`, `Optimization.sub_min_le_of_gradient_flow`, `Optimization.star_ineq_of_rpow_convex`, `Optimization.sub_min_le_of_rpow_convex`, `Optimization.smoothedRampObj`, `Optimization.sharpness_two_singularDampedFlow`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Wibisono, Wilson & Jordan 2016](https://doi.org/10.1073/pnas.1614734113), *A variational perspective on accelerated methods in optimization*


### Singular Damped Gradient Equations: Integral Identities, Slope Bounds, and Uniqueness

`PaperLib.Optimization.AcceleratedGradientFlow.SingularDampedEquation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/SingularDampedEquation.lean) · 61 public theorems · 6 definitions · 1,117 lines

Flags: 1 formalization caveat

This module develops the solution predicate, weighted Volterra integral representations, exact initial curvature asymptotics, velocity-slope supremum estimates, smoothed first-order vector fields, global uniqueness, and symmetry group for the singular second-order damped equation $$\ddot{X}(t) + \frac{r}{t}\dot{X}(t) + g(X(t)) = 0 \quad (t > 0), \qquad X(0) = x_0,\quad \dot{X}(0) = 0.$$

**Main declarations**

- `Optimization.IsSingularDampedGradSol`: global `C^1([0, ∞))` solution predicate with differentiable velocity on `(0, ∞)` (yielding `C^2((0, ∞))` when `g` is continuous), weighted integral equations (`rpow_smul_vel_eq_neg_integral`, `vel_eq_sub_integral_sub`, `deriv_vel_eq_integral_sub`), and `t → 0⁺` curvature/displacement limits (`tendsto_deriv_vel_nhdsGT_zero`, `tendsto_inv_sq_smul_sub_init_nhdsGT_zero`).
- `Optimization.velSlopeSup`: velocity-slope supremum `M(t) = sup_{u ∈ (0, t]} ‖X'(u)‖ / u`, short-time slope estimates (`velSlopeSup_le_of_lt_two_mul_add_three`, `velSlopeSup_le_of_three`), and contraction uniqueness (`velSlopeSup_sub_le_mul`, `eqOn_Ici_of_isSingularDampedGradSol`).
- `Optimization.smoothedDampedField`, `Optimization.smoothedDampedFlow`, `Optimization.smoothedDampedVel`: globally Lipschitz smoothed trajectories `X_δ`.
- `Optimization.IsSingularDampedGradSol.comp_div_const`, `Optimization.scaleInvariant_damping_iff`, `Optimization.IsSingularDampedGradSol.map_linearIsometryEquiv`, `Optimization.isSingularDampedGradSol_const`: time-scaling invariance, characterization of `c / t` as the unique scale-invariant damping schedule, orthogonal equivariance, and parabolic constant-force solutions.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Alvarez, Attouch, Bolte & Redont 2002](https://doi.org/10.1016/s0021-7824(01)01253-3), *A second-order gradient-like dissipative dynamical system with Hessian-driven damping.*


### Singular Damped Gradient Flows: Global Existence and Smoothed Convergence

`PaperLib.Optimization.AcceleratedGradientFlow.SingularDampedFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/SingularDampedFlow.lean) · 17 public theorems · 5 definitions · 1,188 lines

Flags: 2 formalization caveats

Building on `PaperLib.Optimization.AcceleratedGradientFlow.SingularDampedEquation`, this module establishes smoothed Arzelà–Ascoli velocity/displacement envelopes, global existence and uniqueness of solutions to `X''(t) + (r / t) • X'(t) + g(X(t)) = 0` (`X(0) = x₀`, `X'(0) = 0`) for any `r > 0` and `L`-Lipschitz `g : H → H` on a complete real normed space `H`, and quantitative uniform convergence `sup_{t ∈ [0, T]} ‖X_δ(t) - X(t)‖ → 0` as `δ → 0⁺`.

**Main declarations**

- `Optimization.velSlopeSup_smoothedDampedVel_delta_le`, `Optimization.velSlopeSup_smoothedDampedVel_le`, `Optimization.norm_smoothedDampedVel_and_flow_le_on_Icc`: smoothed velocity-slope and uniform equicontinuity/boundedness envelopes on `[0, √(6 / L)]`.
- `Optimization.localSingularHorizon`, `Optimization.exists_isSingularDampedGradSol`, `Optimization.singularDampedFlow`, `Optimization.singularDampedVel`, `Optimization.isSingularDampedGradSol_singularDampedFlow`, `Optimization.eqOn_singularDampedFlow_of_isSingularDampedGradSol`, `Optimization.existsUnique_isSingularDampedGradSol_Ici`: global existence and uniqueness via Banach contraction of the desingularized Volterra operator on `C([0, T₀], H)` glued across overlap with `ODE.nonautFlowGlobal`.
- `Optimization.tendsto_sSup_smoothedDampedFlow_sub`: uniform convergence of `smoothedDampedFlow` to `singularDampedFlow` on `[0, T]` as `δ → 0⁺`.
- `Optimization.exists_nontrivial_singularDampedFlow`: concrete `[Nontrivial H]` witness.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*; [Wibisono, Wilson & Jordan 2016](https://doi.org/10.1073/pnas.1614734113), *A variational perspective on accelerated methods in optimization*


### Speed-Restarted Accelerated Gradient Flow and Linear Convergence

`PaperLib.Optimization.AcceleratedGradientFlow.SpeedRestarting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/AcceleratedGradientFlow/SpeedRestarting.lean) · 33 public theorems · 10 definitions · 1,233 lines

Flags: 2 formalization caveats

This module develops the continuous-time speed-restarting scheme for the singular damped ODE `X''(t) + (3 / t) • X'(t) + ∇f(X(t)) = 0` on complete real Hilbert spaces under `μ`-strong convexity and `L`-smoothness (`0 < μ ≤ L`):

1. **Speed-restarting time `speedRestartTime` and mechanical energy dissipation**: `speedRestartTime X' = sSup {t > 0 | ∀ u ∈ (0, t), 0 < ⟪X' u, deriv X' u⟫}` marks the first instant at which the speed `‖X'(t)‖` stops strictly increasing. Along any solution of the `r = 3` damped equation, `f(X(t)) + ‖X'(t)‖^2 / 2` is nonincreasing on `[0, ∞)` and `f(X(t))` decreases monotonically before `speedRestartTime`.
2. **Short-time velocity sandwich and restart time bounds**: for `x₀ ≠ xStar` (`g(x₀) ≠ 0`), on `(0, 4 / (5 * √L)]` the velocity satisfies `t / 5 * ‖g(x₀)‖ ≤ ‖X'(t)‖` and `0 < ⟪X'(t), X''(t)⟫`, while any active restart horizon is bounded above by `4 * exp(speedUpperConst * L / μ) / (5 * √L)`, giving `4 / (5 * √L) ≤ speedRestartTime X' ≤ 4 * exp(speedUpperConst * L / μ) / (5 * √L)` and the constant-factor suboptimality contraction `f(X(T)) - f(xStar) ≤ (1 - speedDecayConst * μ / L) * (f(x₀) - f(xStar))`. At `x₀ = xStar`, `speedRestartTime = 0 < 4 / (5 * √L)`.
3. **Piecewise restarted trajectory `speedRestartedFlow` and global linear convergence**: gluing canonical `r = 3` epochs across cumulative restart times yields a continuous trajectory on `[0, ∞)` satisfying the restarted ODE on each active epoch and achieving global exponential decay `f(X^{sr}(t)) - f(xStar) ≤ speedLinearPrefactor (L / μ) * L * ‖x₀ - xStar‖^2 / 2 * exp(-speedLinearRate (L / μ) * t * √L)`.

**Main declarations**

- `Optimization.speedRestartTime`, `Optimization.speedDecayConst`, `Optimization.speedUpperConst`, `Optimization.speedLinearPrefactor`, `Optimization.speedLinearRate`.
- `Optimization.speedRestartTime_bounds`, `Optimization.sub_min_speedRestartTime_le`, `Optimization.speedRestartedFlow`, `Optimization.continuousOn_speedRestartedFlow`, `Optimization.sub_min_speedRestartedFlow_le`.

**Sources**: [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [O’Donoghue & Candès 2013](https://doi.org/10.1007/s10208-013-9150-3), *Adaptive Restart for Accelerated Gradient Schemes*; [Attouch, Chbani, Peypouquet & Redont 2016](https://doi.org/10.1007/s10107-016-0992-8), *Fast convergence of inertial dynamics and algorithms with asymptotic vanishing viscosity*


