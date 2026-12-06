# Stochastic Compositional

Area `PaperLib.Optimization.StochasticCompositional` of DeepMind's PaperLib: 7 modules, 147 public theorems, 38 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcscpgConvergence` | 2 | Tracking Mean-Square Error Bounds for Accelerated Constrained Stochastic Compositional |
| `AcscpgLyapunov` | 1 | One-Step Lyapunov Descent Inequality for ACSCPG |
| `CompositionalProximal` | 20 | Accelerated Constrained Stochastic Compositional Proximal Gradient (ACSCPG) Iteration |
| `EuclidProx` | 21 | Euclidean Constrained Proximal Operators and Smooth Descent Bounds |
| `HuberPenalty` | 51 | One-Sided Huber Penalty and Composite Constraint Smoothing |
| `ProblemRegularity` | 28 | Stochastic Compositional Optimization Problem Specification and Regularity |
| `StepRecurrence` | 24 | Polynomial-Step Contraction Recurrences and Extrapolation-Smoothing Weights |

### Tracking Mean-Square Error Bounds for Accelerated Constrained Stochastic Compositional

`PaperLib.Optimization.StochasticCompositional.AcscpgConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticCompositional/AcscpgConvergence.lean) · 2 public theorems · 10 definitions · 1,490 lines

Proximal Gradient

**Main declarations**

- `PaperLib.Optimization.ewma_tracking_mse_le`
- `PaperLib.Optimization.acscpg_tracking_mse_le`

**Literature-linked results**

- *theorem, exact match* — Non-asymptotic polynomial tracking mean-square error bounds for general EWMA trackers and the objective and constraint inner estimators along ACSCPG trajectories. (2 declarations; Thomdapu, Vardhan & Rajawat 2023; Wang, Fang & Liu 2016; Chen, Sun & Yin 2021)

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Thomdapu, Vardhan & Rajawat 2023](https://doi.org/10.1109/tsp.2023.3244326), *Stochastic Compositional Gradient Descent Under Compositional Constraints*; [Wang, Fang & Liu 2016](https://doi.org/10.1007/s10107-016-1017-3), *Stochastic compositional gradient descent: algorithms for minimizing compositions of expected-value functions*; [Chen, Sun & Yin 2021](https://doi.org/10.1109/tsp.2021.3092377), *Solving Stochastic Compositional Optimization is Nearly as Easy as Solving Stochastic Optimization*


### One-Step Lyapunov Descent Inequality for ACSCPG

`PaperLib.Optimization.StochasticCompositional.AcscpgLyapunov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticCompositional/AcscpgLyapunov.lean) · 1 public theorems · 2 definitions · 1,074 lines

One-step Lyapunov descent inequality for the Accelerated Constrained Stochastic Compositional Proximal Gradient (ACSCPG) algorithm on `Optimization.CompositionalProblem`:

- **`Optimization.acscpg_lyapunov_step_le`**: Complete one-step descent inequality for `2 * α_t * 𝔼[F(x_{t+1}) - F(x⋆)] + 2 * δ_t * 𝔼[P(x_{t+1}) - P(x⋆)] +` `2 * α_t * 𝔼[R(x_{t+1}) - R(x⋆)] + 𝔼[‖x_{t+1} - x⋆‖ ^ 2]`, including all four cubic smoothness powers `α_t ^ 3 + α_t ^ 2 * δ_t + α_t * δ_t ^ 2 + δ_t ^ 3` together with the tracking-error Young-inequality terms in `γ > 0` and variance-regularization terms in `η > 0`.

**Main declarations**

- `Optimization.acscpg_lyapunov_step_le`

**Literature-linked results**

- *theorem, exact match* — One-step expected Lyapunov descent inequality coupling composite objective, Huber constraint penalty, convex regularizer, tracking-error Young terms, and cubic smoothness remainders. (1 declaration; Thomdapu, Vardhan & Rajawat 2023; Wang, Fang & Liu 2016; Chen, Sun & Yin 2021)

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Thomdapu, Vardhan & Rajawat 2023](https://doi.org/10.1109/tsp.2023.3244326), *Stochastic Compositional Gradient Descent Under Compositional Constraints*; [Wang, Fang & Liu 2016](https://doi.org/10.1007/s10107-016-1017-3), *Stochastic compositional gradient descent: algorithms for minimizing compositions of expected-value functions*; [Chen, Sun & Yin 2021](https://doi.org/10.1109/tsp.2021.3092377), *Solving Stochastic Compositional Optimization is Nearly as Easy as Solving Stochastic Optimization*


### Accelerated Constrained Stochastic Compositional Proximal Gradient (ACSCPG) Iteration

`PaperLib.Optimization.StochasticCompositional.CompositionalProximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticCompositional/CompositionalProximal.lean) · 20 public theorems · 12 definitions · 735 lines

Stochastic iteration definition, block σ-algebra measurability, independence and martingale orthogonality, and pathwise / expected squared iterate displacement bounds for `Optimization.CompositionalProblem`:

1. **ACSCPG iteration state and updates**:
- `Optimization.AcscpgState`, `Optimization.acscpgStep`, `Optimization.acscpgStateSeq`, `Optimization.acscpgX`, `Optimization.acscpgW`, `Optimization.acscpgY`, `Optimization.acscpgZ`, `Optimization.acscpgErgodic`, initial values (`acscpgX_one`, `acscpgW_one`, `acscpgY_one`, `acscpgZ_one`), step relations (`acscpgStateSeq_succ`, `acscpgX_succ`, `acscpgW_succ`, `acscpgY_succ`, `acscpgZ_succ`, `acscpgX_eq_convex_comb`), and feasibility preservation (`acscpgX_mem`, `acscpgErgodic_mem`).
2. **Block σ-algebra measurability and martingale orthogonality**:
- `Optimization.measurable_acscpgStateSeq_blockSigma`, `Optimization.measurable_acscpg_components`, `Optimization.indepFun_acscpgX_xi`, `Optimization.indepFun_acscpgStep_next_xi`, `Optimization.integral_indepFun_real_eq`, `Optimization.integral_indepFun_inner_sub_eq_zero`.
3. **Successive iterate displacement bounds**:
- `Optimization.acscpg_step_norm_le` (`‖x_{t+1} - x_t‖ ≤ C_lin * (α_t + δ_t)`) and `Optimization.acscpg_step_norm_sq_le` (`𝔼[‖x_{t+1} - x_t‖ ^ 2] ≤ C_step * (α_t ^ 2 + δ_t ^ 2)`).

**Main declarations**

- `Optimization.AcscpgState`, `Optimization.acscpgStep`, `Optimization.acscpgStateSeq`, `Optimization.acscpgX`, `Optimization.acscpgW`, `Optimization.acscpgY`, `Optimization.acscpgZ`, `Optimization.acscpgErgodic`, `Optimization.acscpgX_one`, `Optimization.acscpgW_one`, `Optimization.acscpgY_one`, `Optimization.acscpgZ_one`, `Optimization.acscpgStateSeq_succ`, `Optimization.acscpgX_succ`, `Optimization.acscpgW_succ`, `Optimization.acscpgY_succ`, `Optimization.acscpgZ_succ`, `Optimization.acscpgX_eq_convex_comb`, `Optimization.acscpgX_mem`, `Optimization.acscpgErgodic_mem`.
- `Optimization.measurable_acscpgStateSeq_blockSigma`, `Optimization.measurable_acscpg_components`, `Optimization.indepFun_acscpgX_xi`, `Optimization.indepFun_acscpgStep_next_xi`, `Optimization.integral_indepFun_real_eq`, `Optimization.integral_indepFun_inner_sub_eq_zero`.
- `Optimization.acscpg_step_norm_le`, `Optimization.acscpg_step_norm_sq_le`.

**Literature-linked results**

- *theorem, close match* — Convex-combination extrapolation identities, constraint-set invariance, block sigma-algebra measurability, sample independence, martingale orthogonality, and squared step-norm bounds. (20 declarations; Thomdapu, Vardhan & Rajawat 2023; Wang, Fang & Liu 2016; Chen, Sun & Yin 2021)

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Thomdapu, Vardhan & Rajawat 2023](https://doi.org/10.1109/tsp.2023.3244326), *Stochastic Compositional Gradient Descent Under Compositional Constraints*; [Wang, Fang & Liu 2016](https://doi.org/10.1007/s10107-016-1017-3), *Stochastic compositional gradient descent: algorithms for minimizing compositions of expected-value functions*; [Chen, Sun & Yin 2021](https://doi.org/10.1109/tsp.2021.3092377), *Solving Stochastic Compositional Optimization is Nearly as Easy as Solving Stochastic Optimization*


### Euclidean Constrained Proximal Operators and Smooth Descent Bounds

`PaperLib.Optimization.StochasticCompositional.EuclidProx` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticCompositional/EuclidProx.lean) · 21 public theorems · 2 definitions · 505 lines

Foundational Euclidean gradient, smoothness descent, and constrained proximal operator API built on `PaperLib.VariationalAnalysis.proxOn` and `TauCeti.moreauYosidaResolvent` for stochastic compositional optimization:

1. **Canonical Euclidean gradient (`Optimization.euclidGrad`)**:
- Riesz representation `euclidGrad φ x = (InnerProductSpace.toDual ℝ E).symm (fderiv ℝ φ x)` on any complete real inner product space, with inner-product evaluation, norm equality, adjoint chain rule `euclidGrad (φ ∘ ψ) x = (fderiv ℝ ψ x).adjoint (euclidGrad φ (ψ x))`, convex supporting-tangent inequality, vector-valued $L$-smoothness remainder bound `‖ψ y - ψ x - fderiv ℝ ψ x (y - x)‖ ≤ (L / 2) * ‖y - x‖ ^ 2`, and scalar $L$-smooth descent inequality `φ y ≤ φ x + ⟪euclidGrad φ x, y - x⟫_ℝ + (L / 2) * ‖y - x‖ ^ 2`.
2. **Constrained Euclidean proximal operator (`Optimization.euclidProx`)**:
- Real-stepsize constrained proximal mapping `euclidProx R X α z = PaperLib.VariationalAnalysis.proxOn (fun y ↦ (R y : EReal))` `X α.toNNReal z`, with domain membership `euclidProx R X α z ∈ X`, global `1`-Lipschitz continuity, continuity, measurability, first-order proximal optimality inequality, three-point proximal descent `‖xbar - y‖ ^ 2 + 2 * α * (R xbar - R y)` bounded by `‖x - y‖ ^ 2 - ‖xbar - x‖ ^ 2 + 2 * α * ⟪v, y - xbar⟫_ℝ`, step-displacement bound `‖euclidProx R X α (x - α • v) - x‖ ≤ α * (‖v‖ + 2 * L_R)`, and automatic Lipschitz continuity of globally convex functions on compact convex sets.
3. **Positive and negative witnesses**:
- Concrete evaluation of `Optimization.euclidProx` on the closed unit box in `EuclideanSpace ℝ (Fin 2)` and non-uniqueness counterexample on the non-convex set `{-1, 1} ⊆ ℝ`.

**Main declarations**

- `Optimization.euclidGrad`, `Optimization.euclidGrad_def`, `Optimization.inner_euclidGrad_left`, `Optimization.inner_euclidGrad_right`, `Optimization.norm_euclidGrad`, `Optimization.hasFDerivAt_of_differentiableAt`, `Optimization.euclidGrad_comp`, `Optimization.lipschitzWith_fderiv_iff_euclidGrad`, `Optimization.convexOn_tangent_le`, `Optimization.norm_sub_fderiv_apply_le_of_lipschitzWith`, `Optimization.sub_le_add_half_norm_sq_of_lipschitzWith_euclidGrad`.
- `Optimization.euclidProx`, `Optimization.euclidProx_def`, `Optimization.euclidProx_mem`, `Optimization.lipschitzWith_euclidProx`, `Optimization.continuous_euclidProx`, `Optimization.measurable_euclidProx`, `Optimization.euclidProx_optimality`, `Optimization.norm_euclidProx_sub_sq_le`, `Optimization.norm_euclidProx_sub_le_of_lipschitzOn`, `Optimization.exists_lipschitzOnWith_of_convexOn_univ_isCompact`.
- `Optimization.euclidProx_unitBox_witness`, `Optimization.not_subsingleton_proxSetOn_twoPoints`.

**Literature-linked results**

- *theorem, close match* — Adjoint Fréchet chain rule for euclidGrad, vector and scalar L-smoothness quadratic remainder bounds, continuity and measurability of euclidProx, three-point proximal descent inequality, and compact Lipschitzness. (21 declarations; Parikh & Boyd 2014; Wang, Fang & Liu 2016)

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Parikh & Boyd 2014](https://doi.org/10.1561/2400000003), *Proximal Algorithms*; [Wang, Fang & Liu 2016](https://doi.org/10.1007/s10107-016-1017-3), *Stochastic compositional gradient descent: algorithms for minimizing compositions of expected-value functions*


### One-Sided Huber Penalty and Composite Constraint Smoothing

`PaperLib.Optimization.StochasticCompositional.HuberPenalty` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticCompositional/HuberPenalty.lean) · 51 public theorems · 3 definitions · 723 lines

Foundational theory of the scalar one-sided Huber penalty `Optimization.oneSidedHuber` and its separable Euclidean composite extension `Optimization.sumOneSidedHuber` on `EuclideanSpace ℝ (Fin J)`:

1. **Scalar one-sided Huber penalty (`Optimization.oneSidedHuber`)**:
- Piecewise quadratic–linear penalty `ℓ_C(x)` equal to `0` for `x ≤ 0`, `x ^ 2 / 2` for `0 < x ≤ C`, and `C * x - C ^ 2 / 2` for `x > C`, with definitional unfolding, branch evaluations, nonnegativity, exact zero characterization for `0 < C`, monotonicity in both `x` and `C`, and positive-part quadratic bounds.
2. **Differentiability, `1`-smoothness, and convexity**:
- Global differentiability with clamped derivative `min (max x 0) C`, `1`-Lipschitz derivative, supporting tangent lower bound, `1`-smooth quadratic descent upper bound, and global convexity.
3. **Composite penalty on `EuclideanSpace ℝ (Fin J)` (`Optimization.sumOneSidedHuber`)**:
- Separable sum `L_C(w) = ∑ j : Fin J, oneSidedHuber C (w j)` and gradient field `Optimization.gradSumOneSidedHuber`, with Fréchet differentiability, `1`-Lipschitz gradient, norm bound `‖∇ L_C(w)‖ ^ 2 ≤ J * C ^ 2`, global convexity, `1`-smooth descent, and the Cauchy–Schwarz aggregate constraint-violation bound.
4. **Positive and negative sharpness witnesses**:
- Active three-regime evaluation witness, composite `EuclideanSpace ℝ (Fin 2)` penalty witness, and non-convexity counterexample for negative threshold `C = -1`.

**Main declarations**

- `Optimization.oneSidedHuber`, `Optimization.oneSidedHuber_def`, `Optimization.oneSidedHuber_of_nonpos`, `Optimization.oneSidedHuber_of_mem_Icc`, `Optimization.oneSidedHuber_of_nonneg_of_le`, `Optimization.oneSidedHuber_of_gt`, `Optimization.oneSidedHuber_of_pos_of_gt`, `Optimization.oneSidedHuber_zero`, `Optimization.oneSidedHuber_zero_left`, `Optimization.oneSidedHuber_self`, `Optimization.oneSidedHuber_nonneg`, `Optimization.oneSidedHuber_eq_zero_iff`, `Optimization.oneSidedHuber_mono`, `Optimization.oneSidedHuber_mono_const`, `Optimization.oneSidedHuber_eq_half_posPart_sq`, `Optimization.half_posPart_sq_le_oneSidedHuber`, `Optimization.oneSidedHuber_le_half_posPart_sq`, `Optimization.oneSidedHuber_le_sq_div_two`.
- `Optimization.hasDerivAt_oneSidedHuber`, `Optimization.differentiable_oneSidedHuber`, `Optimization.deriv_oneSidedHuber`, `Optimization.deriv_oneSidedHuber_nonneg`, `Optimization.deriv_oneSidedHuber_le`, `Optimization.abs_deriv_oneSidedHuber_le`, `Optimization.deriv_oneSidedHuber_mono`, `Optimization.lipschitzWith_deriv_oneSidedHuber`, `Optimization.continuous_oneSidedHuber`, `Optimization.continuous_deriv_oneSidedHuber`, `Optimization.oneSidedHuber_tangent_le`, `Optimization.oneSidedHuber_sub_le`, `Optimization.convexOn_oneSidedHuber`.
- `Optimization.sumOneSidedHuber`, `Optimization.sumOneSidedHuber_def`, `Optimization.sumOneSidedHuber_apply`, `Optimization.sumOneSidedHuber_zero`, `Optimization.sumOneSidedHuber_zero_left`, `Optimization.sumOneSidedHuber_nonneg`, `Optimization.sumOneSidedHuber_eq_zero_iff`, `Optimization.sumOneSidedHuber_mono`, `Optimization.gradSumOneSidedHuber`, `Optimization.gradSumOneSidedHuber_def`, `Optimization.gradSumOneSidedHuber_apply`, `Optimization.norm_gradSumOneSidedHuber_sq_le`, `Optimization.hasFDerivAt_sumOneSidedHuber`, `Optimization.differentiable_sumOneSidedHuber`, `Optimization.lipschitzWith_gradSumOneSidedHuber`, `Optimization.continuous_sumOneSidedHuber`, `Optimization.sumOneSidedHuber_tangent_le`, `Optimization.convexOn_sumOneSidedHuber`, `Optimization.sumOneSidedHuber_sub_le`, `Optimization.sq_sum_posPart_le_two_mul_sumOneSidedHuber`.
- `Optimization.oneSidedHuber_witness_pos`, `Optimization.sumOneSidedHuber_witness_pos`, `Optimization.not_convexOn_oneSidedHuber_of_neg`.

**Literature-linked results**

- *theorem, close match* — Nonnegativity, feasible-orthant vanishing, convexity, global differentiability, and 1-Lipschitz gradient descent bounds for scalar and composite one-sided Huber penalties. (51 declarations; Huber 1964; Thomdapu, Vardhan & Rajawat 2023; Parikh & Boyd 2014)

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Huber 1964](https://doi.org/10.1214/aoms/1177703732), *Robust Estimation of a Location Parameter*; [Thomdapu, Vardhan & Rajawat 2023](https://doi.org/10.1109/tsp.2023.3244326), *Stochastic Compositional Gradient Descent Under Compositional Constraints*; [Parikh & Boyd 2014](https://doi.org/10.1561/2400000003), *Proximal Algorithms*


### Stochastic Compositional Optimization Problem Specification and Regularity

`PaperLib.Optimization.StochasticCompositional.ProblemRegularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticCompositional/ProblemRegularity.lean) · 28 public theorems · 7 definitions · 710 lines

Deterministic regularity, measurability, differentiation-under-the-integral, and convexity theory for constrained stochastic compositional optimization problems: `\min_{x ∈ X} f (𝔼[g(x, ξ)]) + R(x)` subject to `q (𝔼[h(x, ξ)]) ≤ 0`.

**Main declarations**

- `Optimization.CompositionalProblem`, `Optimization.meanMap`, `Optimization.compositionalF`, `Optimization.compositionalQ`, `Optimization.compositionalH`, `Optimization.huberCompositePenalty`, `Optimization.compositionalP`.
- Joint measurability, Fréchet differentiability, gradient norm bounds, Lipschitz gradient constants, and convexity lemmas for `meanMap`, `compositionalF`, `huberCompositePenalty`, `compositionalP`, `compositionalH`, and `compositionalQ`.

**Literature-linked results**

- *theorem, close match* — Joint uncurried measurability, Fréchet differentiability under the integral sign, adjoint Euclidean gradient formulas, Lipschitz gradient constants, and convexity of composite objectives and penalties. (28 declarations; Thomdapu, Vardhan & Rajawat 2023; Wang, Fang & Liu 2016; Chen, Sun & Yin 2021)

**Sources**: [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Thomdapu, Vardhan & Rajawat 2023](https://doi.org/10.1109/tsp.2023.3244326), *Stochastic Compositional Gradient Descent Under Compositional Constraints*; [Wang, Fang & Liu 2016](https://doi.org/10.1007/s10107-016-1017-3), *Stochastic compositional gradient descent: algorithms for minimizing compositions of expected-value functions*; [Chen, Sun & Yin 2021](https://doi.org/10.1109/tsp.2021.3092377), *Solving Stochastic Compositional Optimization is Nearly as Easy as Solving Stochastic Optimization*


### Polynomial-Step Contraction Recurrences and Extrapolation-Smoothing Weights

`PaperLib.Optimization.StochasticCompositional.StepRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/StochasticCompositional/StepRecurrence.lean) · 24 public theorems · 2 definitions · 773 lines

Flags: 1 formalization caveat

Reusable optimization infrastructure for polynomial-step contraction recurrences, exponentially weighted moving-average (EWMA) weights and extrapolation-smoothing identities, and dyadic-tail polynomial sum bounds:

1. **Polynomial-step contraction recurrences**:
- `Optimization.polyRecurrenceBound` and `Optimization.polyRecurrenceBound_def`: explicit asymptotic constant combining the supremum of `s k * k ^ c` over the initial transient window `1 ≤ k ≤ ⌊max C₄ (C₁ * C₄ ^ 2) ^ (1 / b)⌋₊ + 1` with the steady-state ratio `(C₂ + C₃) / (C₄ - 2)`.
- `Optimization.polyRecurrenceBound_eq_of_one_le_mul` and `Optimization.polyRecurrenceBound_nonneg`: reduction of the transient cutoff when `1 ≤ C₁ * C₄` and nonnegativity of the bound.
- `Optimization.polyRecurrence_le`: if `s t ≥ 0` and `s (t + 1) ≤ (1 - C₄ * t ^ (-b) + C₁ * (C₄ * t ^ (-b)) ^ 2) * s t` `+ C₂ * t ^ (-a) + C₃ * t ^ (-c)` for all `t ≥ 1`, where `0 ≤ C₁, C₂, C₃`, `2 < C₄`, `0 ≤ a`, `0 < b ≤ 1`, `0 ≤ c`, and `d = min (a - b) (c - b) ≤ 1`, then `s t ≤ polyRecurrenceBound s C₁ C₂ C₃ C₄ b c * t ^ (-d)` for all `t ≥ 1`.
- `Optimization.exists_not_unmaxedPolyRecurrence` and `Optimization.exists_not_polyRecurrence_of_gt_one`: sharpness counterexamples showing both why the transient window must cover `C₄ ^ (1 / b)` when `C₁ * C₄ < 1` and why the rate exponent saturates at `d ≤ 1` (`d = 4` fails at `t = 6`).
2. **Exponentially weighted moving-average (EWMA) weights and extrapolation identities**:
- `Optimization.ewmaWeight`, `Optimization.ewmaWeight_def`, `Optimization.ewmaWeight_self`, `Optimization.ewmaWeight_succ_of_le`, `Optimization.ewmaWeight_of_gt`, `Optimization.ewmaWeight_nonneg`, `Optimization.sum_Icc_one_ewmaWeight`, `Optimization.sum_Icc_zero_ewmaWeight`.
- `Optimization.extrapolate_convex_comb` and `Optimization.ewma_recurrence_eq_sum`: algebraic inversion between extrapolated points `w = (1 - 1 / β) • x₀ + (1 / β) • x₁` and convex combinations `x₁ = (1 - β) • x₀ + β • w`, together with closed-form EWMA sum expansion of first-order smoothing recurrences in any real vector space.
3. **Dyadic-tail polynomial sum bounds**:
- `Optimization.card_Icc_half_ge` and `Optimization.card_Icc_half_le`: cardinality bounds `(T : ℝ) / 2 ≤ #(Icc (T / 2) T) ≤ (T : ℝ)` for `2 ≤ T`.
- `Optimization.sum_Icc_half_rpow_le`, `Optimization.sum_Icc_ceil_half_rpow_le`, `Optimization.sum_Icc_half_rpow_le_of_even`, `Optimization.sum_Icc_half_rpow_le_of_nonneg`, and `Optimization.exists_not_sum_Icc_half_rpow_le_two`: upper bounds on dyadic tail sums `∑ t ∈ Icc (T / 2) T, (t : ℝ) ^ p` and `∑ t ∈ Icc ((T + 1) / 2) T, (t : ℝ) ^ p` for all real exponents `p : ℝ`, together with the odd-`T` negative-exponent witness `T = 3, p = -2` explaining the `3 ^ (-p)` vs. `2 ^ (-p)` factor on `Icc (T / 2) T`.

**Main declarations**

- `Optimization.polyRecurrenceBound`, `Optimization.polyRecurrenceBound_def`, `Optimization.polyRecurrenceBound_eq_of_one_le_mul`, `Optimization.polyRecurrenceBound_nonneg`, `Optimization.polyRecurrence_le`, `Optimization.exists_not_unmaxedPolyRecurrence`, `Optimization.exists_not_polyRecurrence_of_gt_one`.
- `Optimization.ewmaWeight`, `Optimization.ewmaWeight_def`, `Optimization.ewmaWeight_self`, `Optimization.ewmaWeight_succ_of_le`, `Optimization.ewmaWeight_of_gt`, `Optimization.ewmaWeight_nonneg`, `Optimization.sum_Icc_one_ewmaWeight`, `Optimization.sum_Icc_zero_ewmaWeight`, `Optimization.sum_Icc_zero_ewmaWeight_eq_one`, `Optimization.extrapolate_convex_comb`, `Optimization.ewma_recurrence_eq_sum`.
- `Optimization.card_Icc_half_ge`, `Optimization.card_Icc_half_le`, `Optimization.sum_Icc_half_rpow_le`, `Optimization.sum_Icc_ceil_half_rpow_le`, `Optimization.sum_Icc_half_rpow_le_of_even`, `Optimization.sum_Icc_half_rpow_le_of_nonneg`, `Optimization.exists_not_sum_Icc_half_rpow_le_two`.

**Literature-linked results**

- *theorem, close match* — Explicit polynomial decay bounds for quadratically perturbed diminishing-step recurrences, EWMA simplex normalization and extrapolation identities, dyadic tail rpow sum bounds, and sharpness counterexamples. (24 declarations; Wang, Fang & Liu 2016; Thomdapu, Vardhan & Rajawat 2023; Chen, Sun & Yin 2021)

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Wang, Fang & Liu 2016](https://doi.org/10.1007/s10107-016-1017-3), *Stochastic compositional gradient descent: algorithms for minimizing compositions of expected-value functions*; [Thomdapu, Vardhan & Rajawat 2023](https://doi.org/10.1109/tsp.2023.3244326), *Stochastic Compositional Gradient Descent Under Compositional Constraints*; [Chen, Sun & Yin 2021](https://doi.org/10.1109/tsp.2021.3092377), *Solving Stochastic Compositional Optimization is Nearly as Easy as Solving Stochastic Optimization*


