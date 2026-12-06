# Sliding Mode

Area `PaperLib.Optimization.SlidingMode` of DeepMind's PaperLib: 7 modules, 215 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdaptiveLyapunov` | 34 | Adaptive Lyapunov Analysis and Exact Schur Stability for Discrete Sliding Mode Control |
| `DiscreteSlidingMode` | 34 | Discrete-Time Sliding Mode Control for Affine Euler-Discretized Plants |
| `FiniteTimeLyapunov` | 26 | Continuous-Time Signed Power Calculus and Fast-Terminal Finite-Time Lyapunov Comparison |
| `IntegralSlidingMode` | 29 | Continuous-Time Integral Sliding Mode Control and Matched Disturbance Rejection |
| `Quantization` | 31 | Uniform Mid-Tread Quantization and Causal Slope Prediction |
| `QuasiSlidingMode` | 28 | Discrete-Time Quasi-Sliding Mode Reaching, Band Invariance, and Ultimate Boundedness |
| `SuperTwisting` | 33 | Super-Twisting Second-Order Sliding Mode Control and Moreno–Osorio Lyapunov Analysis |

### Adaptive Lyapunov Analysis and Exact Schur Stability for Discrete Sliding Mode Control

`PaperLib.Optimization.SlidingMode.AdaptiveLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SlidingMode/AdaptiveLyapunov.lean) · 34 public theorems · 5 definitions · 589 lines

Flags: 2 formalization caveats

This module develops the separable quadratic Lyapunov calculus, first-order adaptation cancellation, quadratic remainder sharpness, sign-mismatch instability, and exact $2 \times 2$ Schur-stability and Stein-Lyapunov characterization for discrete-time adaptive sliding mode control:

1. **Separable quadratic Lyapunov function and exact Taylor difference**: the function `SlidingMode.quadraticLyapunov` $V(s, e) = \frac{1}{2} s^2 + \frac{1}{2}\kappa e^2$ with nonnegativity, strict positivity for $\kappa > 0$, exact first-, second-, and third-order derivatives via `HasDerivAt` and `deriv`, the exact two-variable Taylor difference identity `SlidingMode.quadraticLyapunov_sub_eq_taylor`, and its discrete forward-difference form `SlidingMode.fwdDiff_quadraticLyapunov_eq`.
2. **Additive and multiplicative adaptation laws, remainder sharpness, and sign sensitivity**: the parameter-error updates `SlidingMode.additiveErrorStep` and `SlidingMode.multiplicativeErrorStep`, exact one-step Lyapunov difference identities `SlidingMode.additiveLyapunovDiff_eq` and `SlidingMode.multiplicativeLyapunovDiff_eq` isolating the first-order decay $-(1-\rho)s^2$ from the positive-semidefinite quadratic remainder, the sharpness counterexample `SlidingMode.additiveLyapunovDiff_at_zero_pos` showing strict Lyapunov increase at $s = 0, e \neq 0$, and `SlidingMode.wrongSign_firstOrder_lyapunov_eq` showing that reversing the adaptation sign doubles the cross term to $+2 a s e$.
3. **Exact $2 \times 2$ closed-loop Schur stability, Stein certificate, and exponential decay**: the coupled closed-loop matrices `SlidingMode.scaledAdditiveErrorMatrix` and `SlidingMode.additiveErrorMatrix`, the exact Schur stability equivalences `SlidingMode.isSchurStable_scaledAdditiveErrorMatrix_iff` ($a b < 1 - \rho$) and `SlidingMode.isSchurStable_additiveErrorMatrix_iff` ($T^2 / \kappa < 1 - \rho$), the sign-mismatch instability theorem `SlidingMode.not_isSchurStable_scaledAdditiveErrorMatrix_of_mul_neg`, global exponential convergence `SlidingMode.exists_exp_decay_scaledAdditiveAdaptive` and `SlidingMode.tendsto_zero_scaledAdditiveAdaptive`, and strict positive-definite Stein Lyapunov existence `SlidingMode.exists_posDef_stein_scaledAdditiveErrorMatrix`.

**Main declarations**

- `SlidingMode.quadraticLyapunov`, `SlidingMode.quadraticLyapunov_zero`, `SlidingMode.quadraticLyapunov_nonneg`, `SlidingMode.quadraticLyapunov_eq_zero_iff`, `SlidingMode.quadraticLyapunov_pos_of_ne_zero`, `SlidingMode.hasDerivAt_quadraticLyapunov_fst`, `SlidingMode.hasDerivAt_quadraticLyapunov_snd`, `SlidingMode.deriv_quadraticLyapunov_fst`, `SlidingMode.deriv_quadraticLyapunov_snd`, `SlidingMode.deriv_second_quadraticLyapunov_fst`, `SlidingMode.deriv_second_quadraticLyapunov_snd`, `SlidingMode.deriv_mixed_quadraticLyapunov`, `SlidingMode.deriv_third_quadraticLyapunov_fst`, `SlidingMode.deriv_third_quadraticLyapunov_snd`, `SlidingMode.quadraticLyapunov_sub_eq_taylor`, `SlidingMode.fwdDiff_quadraticLyapunov_eq`.
- `SlidingMode.additiveErrorStep`, `SlidingMode.multiplicativeErrorStep`, `SlidingMode.additiveLyapunovDiff_eq`, `SlidingMode.multiplicativeLyapunovDiff_eq`, `SlidingMode.additiveLyapunovDiff_at_zero_pos`, `SlidingMode.wrongSign_firstOrder_lyapunov_eq`.
- `SlidingMode.scaledAdditiveErrorMatrix`, `SlidingMode.additiveErrorMatrix`, `SlidingMode.scaledAdditiveErrorMatrix_mulVec`, `SlidingMode.scaledAdditiveErrorMatrix_trace`, `SlidingMode.scaledAdditiveErrorMatrix_det`, `SlidingMode.isSchurStable_scaledAdditiveErrorMatrix_iff`, `SlidingMode.not_isSchurStable_scaledAdditiveErrorMatrix_of_mul_neg`, `SlidingMode.isSchurStable_additiveErrorMatrix_iff`, `SlidingMode.scaledAdditive_iter_eq`, `SlidingMode.exists_exp_decay_scaledAdditiveAdaptive`, `SlidingMode.tendsto_zero_scaledAdditiveAdaptive`, `SlidingMode.exists_posDef_stein_scaledAdditiveErrorMatrix`.

**Sources**: [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*; [Bandyopadhyay & Kamal 2014](https://doi.org/10.1007/978-3-319-08621-7), *Stabilization and Control of Fractional Order Systems: A Sliding Mode Approach*; [Yau 2004](https://doi.org/10.1016/j.chaos.2004.02.004), *Design of adaptive sliding mode controller for chaos synchronization with uncertainties*; [Fei & Ding 2012](https://doi.org/10.1007/s11071-012-0556-2), *Adaptive sliding mode control of dynamic system using RBF neural network*


### Discrete-Time Sliding Mode Control for Affine Euler-Discretized Plants

`PaperLib.Optimization.SlidingMode.DiscreteSlidingMode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SlidingMode/DiscreteSlidingMode.lean) · 34 public theorems · 11 definitions · 437 lines

Flags: 2 formalization caveats

This module develops the foundational algebra and convergence theory for discrete-time sliding mode control (DSMC) of scalar and multi-input multi-output (MIMO) forward-Euler affine plants, including uncertainty-damped modifications and multiplicative/additive model-mismatch dynamics:

1. **Sliding surface and reaching contraction**: the tracking error `SlidingMode.slidingVar` and the geometric reaching condition `SlidingMode.IsSlidingReaching`, together with exponential decay, convergence to zero, absolute summability, eventual tolerance bounds, and nontrivial positive/negative witnesses.
2. **Scalar forward-Euler affine discrete plant and baseline/modified DSMC**: the forward-Euler step `SlidingMode.eulerAffineStep`, the baseline control law `SlidingMode.baselineDSMC` (characterizing exact geometric sliding decay via an equivalence), the uncertainty-damped modification `SlidingMode.modifiedDSMC` (achieving strictly faster contraction under a positive damping gain below $2\rho$), and the dual-control propagation formula under state/drift perturbations.
3. **MIMO forward-Euler affine discrete plant**: the vector step `SlidingMode.mimoEulerAffineStep` and nonsingular baseline feedback law `SlidingMode.mimoBaselineDSMC` on `n → ℝ` for any finite index type `n`.
4. **Uncertain multiplicative and additive Euler plants**: the uncertain plant steps `SlidingMode.multiplicativeEulerStep` and `SlidingMode.additiveEulerStep`, their exact mutual reparameterizations, adaptive DSMC feedback laws `SlidingMode.multiplicativeAdaptiveDSMC` and `SlidingMode.additiveAdaptiveDSMC`, residual error dynamics, and nominal recovery when the parameter estimate matches the true parameter.

**Main declarations**

- `SlidingMode.slidingVar`, `SlidingMode.IsSlidingReaching`, `SlidingMode.IsSlidingReaching.abs_le_pow`, `SlidingMode.IsSlidingReaching.tendsto_zero`, `SlidingMode.IsSlidingReaching.summable_abs`, `SlidingMode.IsSlidingReaching.exists_abs_le_of_pos`, `SlidingMode.exists_isSlidingReaching_nontrivial`, `SlidingMode.exists_not_isSlidingReaching`.
- `SlidingMode.eulerAffineStep`, `SlidingMode.baselineDSMC`, `SlidingMode.modifiedDSMC`, `SlidingMode.baselineDSMC_eq_sliding_form`, `SlidingMode.eulerAffineStep_baselineDSMC_sub_eq`, `SlidingMode.eulerAffineStep_sub_eq_mul_iff`, `SlidingMode.modifiedDSMC_zero_uncertainty`, `SlidingMode.eulerAffineStep_modifiedDSMC_sub_eq`, `SlidingMode.abs_eulerAffineStep_modifiedDSMC_sub_eq`, `SlidingMode.abs_eulerAffineStep_modifiedDSMC_lt_baseline`, `SlidingMode.dualControlPropagation_eq`.
- `SlidingMode.mimoEulerAffineStep`, `SlidingMode.mimoBaselineDSMC`, `SlidingMode.mimoEulerAffineStep_baselineDSMC_sub_eq`.
- `SlidingMode.multiplicativeEulerStep`, `SlidingMode.additiveEulerStep`, `SlidingMode.multiplicativeAdaptiveDSMC`, `SlidingMode.additiveAdaptiveDSMC`, `SlidingMode.multiplicativeEulerStep_eq_additiveEulerStep`, `SlidingMode.additiveEulerStep_eq_multiplicativeEulerStep`, `SlidingMode.multiplicativeEulerStep_adaptive_sub_eq`, `SlidingMode.additiveEulerStep_adaptive_sub_eq`, `SlidingMode.multiplicativeEulerStep_adaptive_sub_eq_nominal`, `SlidingMode.additiveEulerStep_adaptive_sub_eq_nominal`.

**Sources**: [Bandyopadhyay & Kamal 2014](https://doi.org/10.1007/978-3-319-08621-7), *Stabilization and Control of Fractional Order Systems: A Sliding Mode Approach*; [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*; [Sun, Ren & Zhao 2022](https://doi.org/10.1016/j.amc.2022.127479), *Sliding mode control of discrete-time interval type-2 fuzzy Markov jump systems with the preview target signal*; [Mobayen 2015](https://doi.org/10.1115/1.4031087), *A Novel Global Sliding Mode Control Based on Exponential Reaching Law for a Class of Underactuated Systems With External Disturbances*; [Gambhire, Kishore, Londhe & Pawar 2020](https://doi.org/10.1007/s40435-020-00638-7), *Review of sliding mode based control techniques for control system applications*


### Continuous-Time Signed Power Calculus and Fast-Terminal Finite-Time Lyapunov Comparison

`PaperLib.Optimization.SlidingMode.FiniteTimeLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SlidingMode/FiniteTimeLyapunov.lean) · 26 public theorems · 2 definitions · 693 lines

Flags: 1 formalization caveat

This module develops continuous-time analytical infrastructure for terminal and fast-terminal sliding mode control:

1. **Signed fractional power calculus** (`SlidingMode.signedRpow`): the odd signed power map $\lceil x \rfloor^p = |x|^p \mathrm{sgn}(x)$ built from `ODE.scalarSgn`, algebraic evaluation and scaling laws, two-sided inversion between $\lceil \cdot \rfloor^\gamma$ and $\lceil \cdot \rfloor^{1/\gamma}$ for $\gamma > 0$, global continuity and strict monotonicity for $p > 0$, and global $C^1$ differentiability on $\mathbb{R}$ with classical derivative $\gamma |x|^{\gamma - 1}$ for $\gamma > 1$.
2. **Euclidean $\ell^2$–$\ell^{1+\rho}$ norm comparison** (`SlidingMode.norm_rpow_one_add_le_sum_abs_rpow`, `SlidingMode.norm_le_sum_abs`): dimension-free upper bound $\|z\|_2^{1+\rho} \le \sum_i |z_i|^{1+\rho}$ on `EuclideanSpace ℝ ι` for $0 \le \rho \le 1$, specializing at $\rho = 0$ to $\|z\|_2 \le \sum_i |z_i|$.
3. **Fast-terminal Bernoulli finite-time Lyapunov comparison** (`SlidingMode.bernoulliSettlingTime`, `SlidingMode.antitoneOn_of_ae_deriv_le_bernoulli`, `SlidingMode.eq_zero_of_ge_of_ae_deriv_le_bernoulli`, `SlidingMode.euclidean_eq_zero_of_ge_of_ae_inner_deriv_le`): antitonicity and exact finite-time extinction at $t_0 + \frac{1}{\alpha(1-q)} \log\bigl(1 + \frac{\alpha}{\beta} V(t_0)^{1-q}\bigr)$ for locally absolutely continuous nonnegative trajectories obeying $\dot{V} \le -\alpha V - \beta V^q$ almost everywhere ($0 < q < 1$), together with the Euclidean fast-terminal reaching corollary for $\langle S, \dot{S} \rangle \le -k_1 \|S\|^2 - k_2 \|S\|^{1+\rho}$.
4. **Nonsingular terminal sliding manifold reduced extinction** (`SlidingMode.ntsm_reduced_ae_deriv_eq`, `SlidingMode.ntsm_reduced_eq_zero_of_ge`): inversion of $z_1(t) + \beta^{-1} \lceil \dot{z}_1(t) \rfloor^\gamma = 0$ ($\beta > 0$, $\gamma > 1$) to $\dot{z}_1(t) = -\beta^{1/\gamma} \lceil z_1(t) \rfloor^{1/\gamma}$ almost everywhere and exact extinction by time $t_0 + \frac{\gamma}{\gamma - 1} |z_1(t_0)|^{(\gamma - 1)/\gamma} / \beta^{1/\gamma}$.
5. **Nontrivial witnesses and sharpness** (`SlidingMode.exists_bernoulli_finiteTime_witness`, `SlidingMode.exists_linear_decay_pos_for_all_time`): explicit positive finite-time Bernoulli trajectory alongside $C^1$ regularity of $\lceil \cdot \rfloor^{3/2}$, and exponential positivity counterexample when $\beta = 0$.

**Main declarations**

- `SlidingMode.signedRpow`, `SlidingMode.signedRpow_def`, `SlidingMode.signedRpow_zero`, `SlidingMode.signedRpow_of_pos`, `SlidingMode.signedRpow_of_neg`, `SlidingMode.signedRpow_neg`, `SlidingMode.signedRpow_mul_of_pos`, `SlidingMode.abs_signedRpow`, `SlidingMode.mul_signedRpow`, `SlidingMode.signedRpow_inv_signedRpow`, `SlidingMode.signedRpow_signedRpow_inv`, `SlidingMode.continuous_signedRpow`, `SlidingMode.strictMono_signedRpow`, `SlidingMode.hasDerivAt_signedRpow`, `SlidingMode.contDiff_signedRpow_one`.
- `SlidingMode.norm_rpow_one_add_le_sum_abs_rpow`, `SlidingMode.norm_le_sum_abs`.
- `SlidingMode.bernoulliSettlingTime`, `SlidingMode.bernoulliSettlingTime_def`, `SlidingMode.bernoulliSettlingTime_nonneg`, `SlidingMode.bernoulliSettlingTime_zero`, `SlidingMode.antitoneOn_of_ae_deriv_le_bernoulli`, `SlidingMode.eq_zero_of_ge_of_ae_deriv_le_bernoulli`, `SlidingMode.euclidean_eq_zero_of_ge_of_ae_inner_deriv_le`.
- `SlidingMode.ntsm_reduced_ae_deriv_eq`, `SlidingMode.ntsm_reduced_eq_zero_of_ge`.
- `SlidingMode.exists_bernoulli_finiteTime_witness`, `SlidingMode.exists_linear_decay_pos_for_all_time`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*; [Bhat & Bernstein 2000](https://doi.org/10.1137/s0363012997321358), *Finite-Time Stability of Continuous Autonomous Systems*; [Wang, Han, Xie & Zhang 2008](https://doi.org/10.1016/j.cnsns.2008.08.013), *Finite-time chaos control via nonsingular terminal sliding mode control*


### Continuous-Time Integral Sliding Mode Control and Matched Disturbance Rejection

`PaperLib.Optimization.SlidingMode.IntegralSlidingMode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SlidingMode/IntegralSlidingMode.lean) · 29 public theorems · 8 definitions · 1,095 lines

Flags: 2 formalization caveats

This module develops continuous-time Integral Sliding Mode Control (ISMC / PI-SMC) for finite-dimensional linear / feedback-linearized systems with single-channel control input:

1. **Integral sliding variable, PI-SMC inner control, and oblique disturbance projection** (`SlidingMode.integralSlidingVar`, `SlidingMode.piSMCInnerControl`, `SlidingMode.obliqueDisturbanceProj`): defines $s(t) = M \cdot z(t) - \int_0^t M \cdot (A + B K) z(\tau)\,d\tau$, $u(z, s) = K z - m_3^{-1}(k_0 |s|^\alpha \mathrm{sgn}(s) + k_4 s + k_5 \mathrm{sgn}(s)) \mathbf{1}$ ($m_3 = M \cdot (B \mathbf{1})$), and the oblique projection $P_B$ annihilating matched perturbations $B \delta$.
2. **Sliding-variable differentiation and quadratic Lyapunov decay** (`SlidingMode.hasDerivAt_integralSlidingVar`, `SlidingMode.hasDerivAt_quadraticLyapunov_integralSliding`, `SlidingMode.deriv_quadraticLyapunov_integralSliding_le`): differentiates $s(t)$ via FTC and proves $\dot{V}(t) \le -k_4 s(t)^2 - k_0 |s(t)|^{\alpha + 1} - \eta |s(t)| \le -\eta |s(t)| \le 0$.
3. **Finite-time reaching and positive invariance** (`SlidingMode.finite_time_reaching_of_lyapunov_decay`, `SlidingMode.eq_zero_of_eq_zero_of_lyapunov_decay`, `SlidingMode.finite_time_reaching_piSMC`): proves $|s(t)| \le \max(|s(0)| - \eta t, 0)$ for $t \ge 0$ and $s(t) = 0$ for $t \ge |s(0)| / \eta$.
4. **Reduced-order sliding-mode ODE, matched disturbance rejection, and ISS / UUB** (`SlidingMode.integralSliding_reduced_ode`, `SlidingMode.tendsto_zero_of_isHurwitzStable_integralSliding`, `SlidingMode.iss_bound_of_isHurwitzStable_integralSliding`, `SlidingMode.ultimately_bounded_of_isHurwitzStable_integralSliding`): derives $\dot{z} = (A + B K) z + P_B d$ on $(T_r, \infty)$ when $s \equiv 0$ on $[T_r, \infty)$, and deduces CICS convergence, exponential ISS, and uniform ultimate boundedness.
5. **Concrete `Fin 2` witnesses** (`SlidingMode.exists_fin_two_ismc_witness_and_mismatched_sharpness`): explicit `Fin 2` reaching-and-sliding witness under non-vanishing matched disturbance and mismatched-disturbance non-zero steady-state sharpness witness.

**Main declarations**

- `SlidingMode.integralSlidingVar`, `_def`, `_apply`, `_zero`.
- `SlidingMode.piSMCInnerControl`, `_def`, `_apply`, `SlidingMode.dotProduct_mulVec_piSMCInnerControl`.
- `SlidingMode.obliqueDisturbanceProj`, `_def`, `_apply`, `_mulVec_eq_zero`, `_add_mulVec`.
- `SlidingMode.continuousOn_integralSlidingVar`, `SlidingMode.hasDerivAt_integralSlidingVar`, `SlidingMode.hasDerivAt_integralSlidingVar_of_continuousOn`, `SlidingMode.hasDerivAt_quadraticLyapunov_integralSliding`, `SlidingMode.deriv_quadraticLyapunov_integralSliding_le`, `SlidingMode.deriv_quadraticLyapunov_integralSliding_le_neg_eta`, `SlidingMode.deriv_quadraticLyapunov_integralSliding_nonpos`, `SlidingMode.mul_deriv_integralSlidingVar_le`.
- `SlidingMode.finite_time_reaching_of_lyapunov_decay`, `SlidingMode.eq_zero_of_eq_zero_of_lyapunov_decay`, `SlidingMode.finite_time_reaching_piSMC`.
- `SlidingMode.integralSliding_reduced_ode`, `SlidingMode.integralSliding_reduced_ode_of_continuousOn`, `SlidingMode.tendsto_zero_of_isHurwitzStable_integralSliding`, `SlidingMode.tendsto_zero_of_isHurwitzStable_integralSliding_matched`, `SlidingMode.iss_bound_of_isHurwitzStable_integralSliding`, `SlidingMode.ultimately_bounded_of_isHurwitzStable_integralSliding`, `SlidingMode.exists_ultimate_bound_of_isHurwitzStable_integralSliding`.
- `SlidingMode.exists_fin_two_ismc_witness_and_mismatched_sharpness`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Bandyopadhyay & Kamal 2014](https://doi.org/10.1007/978-3-319-08621-7), *Stabilization and Control of Fractional Order Systems: A Sliding Mode Approach*; [Sun, Li & Sun 2013](https://doi.org/10.1007/s11071-013-0780-4), *Finite time integral sliding mode control of hypersonic vehicles*; [Mobayen 2014](https://doi.org/10.1007/s11071-014-1362-9), *Design of CNF-based nonlinear integral sliding surface for matched uncertain linear systems with multiple state-delays*


### Uniform Mid-Tread Quantization and Causal Slope Prediction

`PaperLib.Optimization.SlidingMode.Quantization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SlidingMode/Quantization.lean) · 31 public theorems · 6 definitions · 309 lines

Flags: 1 formalization caveat

This module formalizes uniform $n$-bit mid-tread quantization, discrete forward-difference slope estimation, causal constant-slope one-step prediction, combined analog-to-digital conversion (ADC) uncertainty predictors, and continuous-to-discrete sampling-plus-quantization error bounds for discrete-time sliding mode control.

**Main declarations**

- `SlidingMode.quantizationStep`, `SlidingMode.quantizationBound`, `SlidingMode.uniformMidTreadQuantize`: uniform $n$-bit mid-tread quantizer step size $\mathrm{FSR} / 2^n$, half-LSB error bound $\frac{1}{2} \mathrm{FSR} / 2^n$, and nearest-level quantizer.
- `SlidingMode.abs_sub_uniformMidTreadQuantize_le`, `SlidingMode.exists_abs_sub_uniformMidTreadQuantize_eq`: tight half-LSB quantization error bound and sharpness witness at the midpoint of a quantization cell.
- `SlidingMode.discreteSlope`, `SlidingMode.causalPredictedNext`, `SlidingMode.adcUncertaintyPred`: forward-difference slope $\Delta_{[1]} x(i) / T$, causal constant-slope one-step extrapolation $x(i+1) + \Delta_{[1]} x(i)$, and combined sampling and quantization uncertainty predictor $\Delta_{[1]} x(i) + \frac{1}{2} \mathrm{FSR} / 2^n$.
- `SlidingMode.causalPredictedNext_eq_of_affine`, `SlidingMode.causalPredictedNext_sub_actual`, `SlidingMode.exists_causalPredictedNext_ne_actual`: exactness of causal constant-slope prediction on affine signals, second-difference prediction error identity, and quadratic sharpness witness.
- `SlidingMode.abs_sub_sample_le_of_hasDerivAt`, `SlidingMode.abs_sub_quantized_sample_le`: mean-value sampling error bound and combined zero-order-hold sampling plus uniform quantization error bound over a sampling interval $[t_0, t_0 + T]$.

**Sources**: [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*; [Bandyopadhyay & Kamal 2014](https://doi.org/10.1007/978-3-319-08621-7), *Stabilization and Control of Fractional Order Systems: A Sliding Mode Approach*; [Tanwani, Prieur & Fiacchini 2016](https://doi.org/10.1016/j.sysconle.2016.05.008), *Observer-based feedback stabilization of linear systems with event-triggered sampling and dynamic quantization*; [Wakaiki, Cetinkaya & Ishii 2019](https://doi.org/10.1109/tac.2019.2949096), *Stabilization of Networked Control Systems Under DoS Attacks and Output Quantization*


### Discrete-Time Quasi-Sliding Mode Reaching, Band Invariance, and Ultimate Boundedness

`PaperLib.Optimization.SlidingMode.QuasiSlidingMode` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SlidingMode/QuasiSlidingMode.lean) · 28 public theorems · 8 definitions · 973 lines

Flags: 2 formalization caveats

This module develops discrete-time quasi-sliding mode (QSM) reaching laws, positive band invariance, uncertain estimated-surface QSM bounds, and reduced-order ultimate boundedness for sampled-data control systems:

1. **Quasi-sliding mode band predicate and general step-decrease reaching**: the predicate `SlidingMode.IsQuasiSlidingBand` capturing monotone non-crossing approach outside `[-ξ, ξ]` and positive invariance inside `[-ξ, ξ]`, quadratic Lyapunov decrease `IsQuasiSlidingBand.sq_lt_sq`, band invariance `IsQuasiSlidingBand.abs_le_of_le`, and finite-time band entry `SlidingMode.exists_abs_le_of_step_decrease` (and `SlidingMode.isQuasiSlidingBand_and_exists_abs_le_of_step_decrease`).
2. **Gao–Wang–Homaifa (GWH) reaching law and state-feedback DSMC**: the reaching update `SlidingMode.gwhReachingNext` and single-input state-feedback controller `SlidingMode.stateFeedbackDSMC`, closed-loop reaching law identities (`SlidingMode.dotProduct_stateFeedbackDSMC_step`, `SlidingMode.dotProduct_stateFeedbackDSMC_disturbance_step`, `SlidingMode.dotProduct_stateFeedbackDSMC_matched_step`), and QSM band reaching and invariance `SlidingMode.gwhReaching_isQuasiSlidingBand`.
3. **Uncertain estimated-surface QSM reaching and invariance**: `SlidingMode.uncertainQSM_reaching_and_invariance`, establishing quadratic Lyapunov decrease, `IsQuasiSlidingBand ξ s_tilde`, and finite-time entry with ultimate band bounds `|s_tilde k| ≤ ξ` and `|s k| ≤ ξ + γ_s` under interval-bounded delayed parameter and disturbance uncertainties.
4. **Reduced-order ideal sliding matrix and uniform ultimate boundedness**: the equivalent-control closed-loop matrix `SlidingMode.idealSlidingMatrix`, exact matched ideal sliding step and trajectory identities (`SlidingMode.idealSlidingMatrix_step_eq`, `SlidingMode.equivalentControl_eq_of_idealSliding`, `SlidingMode.idealSlidingMatrix_iter_eq`), uniform ultimate boundedness `SlidingMode.ultimately_bounded_of_isSchurStable_idealSliding` via Stein/Schur Euclidean norm contraction, and concrete `Fin 2` positive and sharpness witnesses.

**Main declarations**

- `SlidingMode.IsQuasiSlidingBand`, `SlidingMode.isQuasiSlidingBand_def`, `SlidingMode.isQuasiSlidingBand_iff`, `SlidingMode.IsQuasiSlidingBand.sq_lt_sq`, `SlidingMode.IsQuasiSlidingBand.abs_le_of_le`, `SlidingMode.exists_abs_le_of_step_decrease`, `SlidingMode.isQuasiSlidingBand_of_step_decrease`, `SlidingMode.isQuasiSlidingBand_and_exists_abs_le_of_step_decrease`.
- `SlidingMode.gwhReachingNext`, `SlidingMode.gwhReachingNext_def`, `SlidingMode.gwhReachingNext_zero`, `SlidingMode.stateFeedbackDSMC`, `SlidingMode.stateFeedbackDSMC_def`, `SlidingMode.stateFeedbackDSMC_apply`, `SlidingMode.dotProduct_stateFeedbackDSMC_step`, `SlidingMode.dotProduct_stateFeedbackDSMC_disturbance_step`, `SlidingMode.dotProduct_stateFeedbackDSMC_matched_step`, `SlidingMode.gwhReaching_isQuasiSlidingBand`.
- `SlidingMode.uncertainQSM_reaching_and_invariance`.
- `SlidingMode.idealSlidingMatrix`, `SlidingMode.idealSlidingMatrix_def`, `SlidingMode.idealSlidingMatrix_apply`, `SlidingMode.idealSlidingMatrix_mulVec`, `SlidingMode.dotProduct_idealSlidingMatrix_mulVec`, `SlidingMode.idealSlidingMatrix_step_eq`, `SlidingMode.equivalentControl_eq_of_idealSliding`, `SlidingMode.idealSlidingMatrix_iter_eq`, `SlidingMode.ultimately_bounded_of_isSchurStable_idealSliding`.
- `SlidingMode.finTwo_qsm_positive_witness`, `SlidingMode.finTwo_qsm_band_sharpness_witness`, `SlidingMode.finTwo_idealSliding_unstable_witness`, `SlidingMode.uncertainQSM_gain_sharpness_witness`.

**Sources**: [Bandyopadhyay & Kamal 2014](https://doi.org/10.1007/978-3-319-08621-7), *Stabilization and Control of Fractional Order Systems: A Sliding Mode Approach*; [Haddad & Chellaboina 2008](https://doi.org/10.1515/9781400841042), *Nonlinear Dynamical Systems and Control*; [Mobayen 2015](https://doi.org/10.1115/1.4031087), *A Novel Global Sliding Mode Control Based on Exponential Reaching Law for a Class of Underactuated Systems With External Disturbances*; [Sun, Ren & Zhao 2022](https://doi.org/10.1016/j.amc.2022.127479), *Sliding mode control of discrete-time interval type-2 fuzzy Markov jump systems with the preview target signal*; [Gambhire, Kishore, Londhe & Pawar 2020](https://doi.org/10.1007/s40435-020-00638-7), *Review of sliding mode based control techniques for control system applications*


### Super-Twisting Second-Order Sliding Mode Control and Moreno–Osorio Lyapunov Analysis

`PaperLib.Optimization.SlidingMode.SuperTwisting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SlidingMode/SuperTwisting.lean) · 33 public theorems · 4 definitions · 948 lines

Flags: 1 formalization caveat

This module develops continuous-time second-order sliding mode control via Levant's Super-Twisting Algorithm (STA) in the Filippov differential-inclusion framework, together with Moreno and Osorio's strict quadratic Lyapunov function and unconditional finite-time convergence guarantees:

1. **Super-Twisting control law and Filippov trajectories** (`SlidingMode.superTwistingControl`, `SlidingMode.IsSuperTwistingSolFrom`): the chattering-free control law $u(h, z) = -K_1 |h|^{1/2} \mathrm{sgn}(h) + z$, joint continuity on $\mathbb{R} \times \mathbb{R}$, odd symmetry, Carathéodory–Filippov trajectory characterization on $[t_0, \infty)$ with $\dot{h} = u(h, z)$ and $\dot{z} \in -K_2 \mathrm{Sgn}(h)$, continuity of $h$, $z$, and the closed-loop control signal, and exact classical differentiability (`HasDerivWithinAt` on $[t_0, \infty)$ and `HasDerivAt` on $(t_0, \infty)$) recovered via the fundamental theorem of calculus.
2. **Moreno–Osorio quadratic Lyapunov function and decay rate** (`SlidingMode.morenoOsorioLyapunov`, `SlidingMode.superTwistingRate`): the nonsmooth quadratic form $V(h, z) = 2 K_2 |h| + \frac{1}{2} z^2 + \frac{1}{2}(K_1 |h|^{1/2}\mathrm{sgn}(h) - z)^2$, positive definiteness for $K_2 > 0$, joint continuity, even symmetry, and the explicit Lyapunov decay constant $\gamma(K_1, K_2) > 0$ together with simplified closed-form expressions when $K_1 \ge \sqrt{K_2}$ and $K_1 = \frac{3}{2}\sqrt{K_2}$.
3. **Unconditional finite-time convergence** (`SlidingMode.IsSuperTwistingSolFrom.sqrt_morenoOsorioLyapunov_le`, `SlidingMode.superTwisting_eq_zero_of_ge`, `SlidingMode.superTwisting_eq_zero_of_two_mul_sqrt_lt`, `SlidingMode.superTwisting_eq_zero_three_halves_mul_sqrt`): exact linear decay of $\sqrt{V(h(t), z(t))}$ across isolated switching zeros, forward invariance of the origin $(h, z) = (0, 0)$, and unconditional finite-time convergence of $h(t)$, $z(t)$, the control signal, and $\dot{h}(t)$ to $0$ for every $K_1 > 0$ and $K_2 > 0$.
4. **Nontrivial trajectory and gain-sharpness witnesses** (`SlidingMode.exists_nontrivial_superTwistingSol`, `SlidingMode.exists_superTwisting_no_convergence_of_zero_K₂`): an explicit nontrivial finite-time-convergent parabolic STA trajectory from $(1, 1)$ reaching $(0, 0)$ at $t = 1$ for $(K_1, K_2) = (3, 1)$, and a constant nonzero equilibrium counterexample showing that $K_2 > 0$ cannot be relaxed to $K_2 \ge 0$.

**Main declarations**

- `SlidingMode.superTwistingControl`, `SlidingMode.continuous_superTwistingControl`, `SlidingMode.IsSuperTwistingSolFrom`, `SlidingMode.IsSuperTwistingSolFrom.continuousOn_fst`, `SlidingMode.IsSuperTwistingSolFrom.continuousOn_snd`, `SlidingMode.IsSuperTwistingSolFrom.continuousOn_control`, `SlidingMode.IsSuperTwistingSolFrom.fst_eq_add_intervalIntegral`, `SlidingMode.IsSuperTwistingSolFrom.hasDerivWithinAt_fst`, `SlidingMode.IsSuperTwistingSolFrom.hasDerivAt_fst`.
- `SlidingMode.morenoOsorioLyapunov`, `SlidingMode.morenoOsorioLyapunov_nonneg`, `SlidingMode.morenoOsorioLyapunov_eq_zero_iff`, `SlidingMode.continuous_morenoOsorioLyapunov`, `SlidingMode.superTwistingRate`, `SlidingMode.superTwistingRate_pos`, `SlidingMode.superTwistingRate_of_sqrt_le`, `SlidingMode.superTwistingRate_three_halves_mul_sqrt`.
- `SlidingMode.IsSuperTwistingSolFrom.sqrt_morenoOsorioLyapunov_le`, `SlidingMode.superTwisting_eq_zero_of_ge`, `SlidingMode.superTwisting_hasDerivAt_zero_of_gt`, `SlidingMode.superTwisting_eq_zero_of_two_mul_sqrt_lt`, `SlidingMode.superTwisting_eq_zero_three_halves_mul_sqrt`.
- `SlidingMode.exists_nontrivial_superTwistingSol`, `SlidingMode.exists_not_isSuperTwistingSolFrom`, `SlidingMode.exists_superTwisting_no_convergence_of_zero_K₂`.

**Sources**: [Filippov 1988](https://doi.org/10.1007/978-94-015-7793-9), *Differential Equations with Discontinuous Righthand Sides*; [Bandyopadhyay & Kamal 2014](https://doi.org/10.1007/978-3-319-08621-7), *Stabilization and Control of Fractional Order Systems: A Sliding Mode Approach*; [Brogliato, Polyakov & Efimov 2019](https://doi.org/10.1109/tac.2019.2953091), *The Implicit Discretization of the Supertwisting Sliding-Mode Control Algorithm*; [Moreno 2012](https://doi.org/10.1093/imamci/dnr036), *A Lyapunov approach to output feedback control using second-order sliding modes*; [Bhat & Bernstein 2000](https://doi.org/10.1137/s0363012997321358), *Finite-Time Stability of Continuous Autonomous Systems*


