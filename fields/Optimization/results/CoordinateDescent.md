# Coordinate Descent

Area `PaperLib.Optimization.CoordinateDescent` of DeepMind's PaperLib: 8 modules, 217 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AcceleratedDescent` | 30 | Accelerated Randomized Coordinate Descent (APPROX) |
| `BlockDecomp` | 44 | Orthogonal Block Decompositions and Blockwise Lipschitz Gradients |
| `BlockDescent` | 31 | Randomized Block Coordinate Descent (`O(1/k)` Convex and PL Linear Rates) |
| `ExponentialDual` | 31 | Luo–Tseng Global Linear Convergence for Composite Exponential Coordinate Descent |
| `GradientDominance` | 7 | Polyak–Łojasiewicz Gradient Dominance and Quadratic Growth |
| `ProductSampling` | 24 | Coordinate Product Sampling and Finite-Prefix Conditional Expectations |
| `RestartedDescent` | 17 | Restarted Accelerated Randomized Coordinate Descent under PL / Quadratic Growth |
| `SignedRoot` | 33 | Signed Exponential Coordinate Slices and Quadratic-Root Scaling |

### Accelerated Randomized Coordinate Descent (APPROX)

`PaperLib.Optimization.CoordinateDescent.AcceleratedDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CoordinateDescent/AcceleratedDescent.lean) · 30 public theorems · 8 definitions · 894 lines

This module develops Tseng's momentum sequence `Optimization.tsengTheta`, the uniform-sampling accelerated randomized coordinate descent method APPROX (`Optimization.approxStep`, `Optimization.approxIter`, `Optimization.approxY`, `Optimization.approxZ`, `Optimization.approxV`), and the Fercoq–Richtárik Lyapunov recurrence and $O(1/k^2)$ convergence guarantee:

1. **Tseng extrapolation sequence (`Optimization.tsengTheta`)**: exact algebraic recurrence $(1 - \theta_{k+1}) / \theta_{k+1}^2 = 1 / \theta_k^2$, antitonicity, and two-sided rational bounds `(2 - θ₀) / (k + (2 - θ₀) / θ₀) ≤ tsengTheta θ₀ k ≤ 2 / (k + 2 / θ₀)`.
2. **APPROX Lyapunov recurrence and $O(1/k^2)$ rate**: `Optimization.approx_lyapunov_recurrence` (Fercoq–Richtárik Eq. (52)), `Optimization.approx_sub_expectation_le` (`k ≥ 1`), and `Optimization.approx_sub_expectation_le_zero` (`k = 0`), yielding `𝔼[f (y^k) - f yStar] ≤ (4 M^2 / (k - 1 + 2 M)^2) * C₀`.
3. **Witnesses**: exact `EuclideanSpace ℝ (Fin 2)` APPROX witness and `k = 0` sharpness witness.

**Public declarations** (extracted from source; the module docstring lists none)

`tsengThetaStep`, `tsengThetaStep_def`, `tsengTheta`, `tsengTheta_zero`, `tsengTheta_succ`, `tsengTheta_def`, `tsengThetaStep_sq_eq`, `tsengThetaStep_pos`, `tsengTheta_pos`, `tsengTheta_inv_sq_eq`, `tsengTheta_succ_lt_one`, `tsengTheta_le_one`, `tsengTheta_succ_le`, `antitone_tsengTheta`, `tsengTheta_le_div`, `div_le_tsengTheta`, `approxStep`, `approxStep_def`, `approxStep_fst_eq_rbcdStep`, `approxIter`, `approxIter_zero`, `approxIter_succ`, `approxY`, `approxY_def`, `approxY_zero`, `approxZ`, `approxZ_def`, `approxV`, `approxV_def`, `approxIterFin`, `approxIter_eq_approxIterFin`, `approxY_eq_approxIterFin`, `approxZ_eq_approxIterFin`, `approx_lyapunov_recurrence`, `approx_sub_expectation_le`, `approx_sub_expectation_le_zero`, `exists_nontrivial_approx_witness`, `exists_approx_lyapunov_zero_failure`

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Fercoq & Richtárik 2015](https://doi.org/10.1137/130949993), *Accelerated, Parallel, and Proximal Coordinate Descent*; [Nesterov 2012](https://doi.org/10.1137/100802001), *Efficiency of Coordinate Descent Methods on Huge-Scale Optimization Problems*


### Orthogonal Block Decompositions and Blockwise Lipschitz Gradients

`PaperLib.Optimization.CoordinateDescent.BlockDecomp` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CoordinateDescent/BlockDecomp.lean) · 44 public theorems · 7 definitions · 658 lines

This module develops coordinate-free orthogonal block decompositions of real Hilbert spaces, block-weighted inner products and norms, blockwise Lipschitz continuity of Fréchet gradients with the associated blockwise quadratic descent lemma, composition with bounded linear adjoints, and the canonical instantiation on `EuclideanSpace ℝ (Fin m)` induced by any row-index partition `blockOf : Fin m → Fin M` (including contiguous block sizes `∑ i, m i = m`).

**Main declarations**

- `Optimization.IsOrthogonalBlockFamily`, `Optimization.isOrthogonalBlockFamily_def`, `Optimization.isOrthogonalBlockFamily_iff`: orthogonal family of isometric block lifts `U i : B i →L[ℝ] E` satisfying `U_i† ∘ U_i = id` and `∑ i, U_i ∘ U_i† = id`.
- `Optimization.IsOrthogonalBlockFamily.adjoint_comp_eq_zero_of_ne`, `Optimization.IsOrthogonalBlockFamily.inner_lift_eq_zero_of_ne`, `Optimization.IsOrthogonalBlockFamily.inner_lift_self`, `Optimization.IsOrthogonalBlockFamily.norm_lift`, `Optimization.IsOrthogonalBlockFamily.sum_lift_adjoint`, `Optimization.IsOrthogonalBlockFamily.norm_sq_eq_sum_adjoint`, `Optimization.IsOrthogonalBlockFamily.inner_eq_sum_adjoint`: orthogonality, Pythagoras, and block reconstruction identities.
- `Optimization.blockWeightedNormSq`, `Optimization.blockWeightedInner`, `Optimization.blockWeightedNormSq_nonneg`, `Optimization.blockWeightedInner_self`: block-weighted norms `∑ i, w i * ‖U_i† x‖ ^ 2` and inner products.
- `Optimization.HasBlockLipschitzGrad`, `Optimization.HasBlockLipschitzGrad.block_descent_le`, `Optimization.HasBlockLipschitzGrad.of_hasLipschitzGrad`, `Optimization.HasBlockLipschitzGrad.comp_adjoint`: blockwise gradient smoothness and descent.
- `Optimization.partitionBlockIndex`, `Optimization.partitionBlockU`, `Optimization.isOrthogonalBlockFamily_partition`, `Optimization.contiguousBlockOf`, `Optimization.matrixBlockNormSq_pos`: Euclidean row-partition instantiation and nonzero-block matrix norm positivity.
- `Optimization.exists_nontrivial_partitionBlock_witness`, `Optimization.exists_nonorthogonal_not_isOrthogonalBlockFamily`: positive and negative witnesses.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov 2012](https://doi.org/10.1137/100802001), *Efficiency of Coordinate Descent Methods on Huge-Scale Optimization Problems*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*


### Randomized Block Coordinate Descent (`O(1/k)` Convex and PL Linear Rates)

`PaperLib.Optimization.CoordinateDescent.BlockDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CoordinateDescent/BlockDescent.lean) · 31 public theorems · 6 definitions · 1,073 lines

This module develops coordinate-free randomized block coordinate descent (RBCD) on real Hilbert spaces equipped with an orthogonal block family `U i : B i →L[ℝ] E` and blockwise Lipschitz gradient constants `L : Fin M → ℝ`:

1. **Importance block sampling (`Optimization.alphaBlockPMF`)**: `p_i = L_i^α / ∑_j L_j^α` interpolating between uniform (`α = 0`) and Lipschitz-proportional (`α = 1`) sampling, together with `Optimization.meanBlockLip` (`L̄_α = M⁻¹ ∑_j L_j^α`) and `Optimization.maxBlockLip`.
2. **RBCD iteration and deterministic block decrease**: `Optimization.rbcdStep`, `Optimization.rbcdIter`, `Optimization.rbcdIterFin`, one-step block decrease `f (rbcdStep U L g i y) ≤ f y - (2 * L i)⁻¹ * ‖(U i).adjoint (g y)‖ ^ 2`, monotonicity of function values, and Nesterov's convex smoothness bound `f y - f yStar ≤ (1 / 2) * (∑ j, L_j^α) * blockWeightedNormSq U (fun i ↦ L_i^(1 - α)) ...`.
3. **Nesterov `O(1/k)` sublinear convergence** (`Optimization.rbcd_sub_expectation_le`): under convexity and level-set radius bound `R`, `𝔼[f (rbcdIter ... ω k) - fStar] ≤ (2 * M * meanBlockLip L α / (k + 4)) * R ^ 2`.
4. **Polyak–Łojasiewicz linear convergence** (`Optimization.rbcd_pl_expectation_le` and `Optimization.rbcd_pl_expectation_le_one`): for `α ∈ [0, 1]`, `𝔼[f (rbcdIter ... ω k) - fStar] ≤ (1 - μ / (M * meanBlockLip L α * maxBlockLip L ^ (1 - α))) ^ k
- (f y₀ - fStar)`, collapsing at `α = 1` to `(1 - μ / (M * meanBlockLip L 1)) ^ k`.
5. **Witnesses**: concrete `EuclideanSpace ℝ (Fin 2)` exact sublinear/linear witness and an explicit `Fin 3` unequal-block counterexample showing `meanBlockLip L 1` cannot replace `maxBlockLip L` when `α < 1`.

**Public declarations** (extracted from source; the module docstring lists none)

`alphaBlockPMF`, `alphaBlockPMF_def`, `alphaBlockPMF_apply`, `alphaBlockPMF_toReal`, `alphaBlockPMF_zero`, `meanBlockLip`, `meanBlockLip_def`, `meanBlockLip_apply`, `meanBlockLip_zero`, `mul_meanBlockLip_eq_sum`, `meanBlockLip_pos`, `maxBlockLip`, `maxBlockLip_def`, `le_maxBlockLip`, `maxBlockLip_pos`, `meanBlockLip_one_le_maxBlockLip`, `rbcdStep`, `rbcdStep_def`, `rbcdStep_apply`, `rbcdIter`, `rbcdIter_zero`, `rbcdIter_succ`, `rbcdIter_def`, `rbcdIterFin`, `rbcdIter_eq_rbcdIterFin`, `rbcdStep_sub_le`, `rbcdStep_le`, `antitone_rbcdIter_apply`, `rbcdIter_le_init`, `sub_le_half_weighted_norm_sq_of_hasBlockLipschitzGrad`, `sq_sub_le_blockWeightedNormSq_mul`, `rbcd_sub_expectation_le`, `rbcd_pl_step_expectation_le`, `rbcd_pl_expectation_le`, `rbcd_pl_expectation_le_one`, `exists_nontrivial_rbcd_witness`, `exists_rbcd_meanBlockLip_counterexample`

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov 2012](https://doi.org/10.1137/100802001), *Efficiency of Coordinate Descent Methods on Huge-Scale Optimization Problems*; [Fercoq & Richtárik 2015](https://doi.org/10.1137/130949993), *Accelerated, Parallel, and Proximal Coordinate Descent*; [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*


### Luo–Tseng Global Linear Convergence for Composite Exponential Coordinate Descent

`PaperLib.Optimization.CoordinateDescent.ExponentialDual` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CoordinateDescent/ExponentialDual.lean) · 31 public theorems · 8 definitions · 1,471 lines

Global linear convergence of exact cyclic coordinate descent (and block-separable parallel coordinate updates) for composite exponential objectives `z ↦ (∑ e : S, q e * Real.exp (E z e)) + ∑ r : Fin M, c r * z r` with arbitrary linear coupling `E : (Fin M → ℝ) →ₗ[ℝ] (S → ℝ)`, including rank-deficient couplings with nontrivial kernel `LinearMap.ker E ≠ ⊥` (following Zhi-Quan Luo and Paul Tseng, *On the convergence of the coordinate descent method for convex differentiable minimization*, Journal of Optimization Theory and Applications 72(1):7–35, 1992, Theorem 2.1).

**Main declarations**

- `Optimization.expCompositeObj`, `Optimization.expCompositeCoordDeriv`, `Optimization.expBregmanDiv`, `Optimization.hasDerivAt_expCompositeObj_update`, `Optimization.deriv_expCompositeObj_update`, `Optimization.convexOn_expCompositeObj_update`, `Optimization.expCompositeCoordDeriv_eq_zero_iff_isMinOn`: composite exponential objective, partial coordinate derivatives, weighted Bregman divergence, and univariate coordinate slice calculus and optimality.
- `Optimization.expCompositeCoordDeriv_eq_zero_of_isMinOn`, `Optimization.expCompositeObj_sub_eq_expBregmanDiv`, `Optimization.expBregmanDiv_nonneg`, `Optimization.expBregmanDiv_eq_zero_iff`, `Optimization.map_eq_of_isMinOn_expCompositeObj`: stationarity, exact Bregman suboptimality identity, and uniqueness of `E zStar`.
- `Optimization.abs_le_one_add_exp_sub_one_sub`, `Optimization.exp_neg_div_two_mul_sq_le_exp_sub`, `Optimization.exp_sub_le_exp_div_two_mul_sq`, `Optimization.abs_exp_sub_exp_le`, `Optimization.exists_abs_le_of_expBregmanDiv_le`, `Optimization.exists_quadratic_bounds_expBregmanDiv`, `Optimization.exists_polyak_lojasiewicz_expCompositeObj`: scalar exponential estimates, sublevel boundedness, and subspace Polyak–Łojasiewicz inequality.
- `Optimization.IsExactCyclicCoordSweep`, `Optimization.IsExactCyclicCoordSeq`, `Optimization.luo_tseng_expComposite_linear_convergence`, `Optimization.expCompositeCoordDeriv_eq_of_disjoint_block_support`, `Optimization.isExactCyclicCoordSweep_of_parallel_block_updates`: exact cyclic sweeps, Luo–Tseng linear convergence, and block-separable parallel update bridge.
- `Optimization.exists_rank_deficient_expComposite_witness`, `Optimization.exists_unattained_sublinear_expComposite_counterexample`: rank-deficient witness and unattained-infimum `1 / (2 * k + 1)` sublinear counterexample.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Luo & Tseng 1992](https://doi.org/10.1007/bf00939948), *On the convergence of the coordinate descent method for convex differentiable minimization*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*


### Polyak–Łojasiewicz Gradient Dominance and Quadratic Growth

`PaperLib.Optimization.CoordinateDescent.GradientDominance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CoordinateDescent/GradientDominance.lean) · 7 public theorems · 0 definitions · 445 lines

This module proves Karimi–Nutini–Schmidt's implication from the smooth Polyak–Łojasiewicz (PL) gradient-dominance inequality to the global quadratic growth condition on arbitrary real Hilbert spaces (without convexity or finite dimensionality via discrete gradient-descent path telescoping), together with the converse implication from quadratic growth to PL for convex differentiable functions, finite-dimensional and convex attainment of `Optimization.HasQuadraticGrowthOn`, and nonconvex PL and quartic sharpness witnesses.

**Main declarations**

- `Optimization.hasLipschitzGrad_norm_grad_sq_le_two_mul_sub`: self-bounding gradient inequality `‖g x‖ ^ 2 ≤ 2 * L * (f x - fStar)` for any global lower bound `fStar ≤ f`.
- `Optimization.isPolyakLojasiewicz_infDist_sq_le`, `Optimization.hasQuadraticGrowthOn_of_isPolyakLojasiewicz_convex`, `Optimization.hasQuadraticGrowthOn_of_isPolyakLojasiewicz_finiteDimensional`: Karimi–Nutini–Schmidt PL-to-quadratic-growth theorems on real Hilbert spaces.
- `Optimization.isPolyakLojasiewicz_of_hasQuadraticGrowthOn`: convex differentiable QG-to-PL converse (`μ / 4`-PL from `μ`-quadratic growth).
- `Optimization.exists_nonconvex_pl_and_quadraticGrowth_witness`, `Optimization.not_isPolyakLojasiewicz_pow_four_div_four`: nonconvex PL/QG witness via `TauCeti.plNonconvexWitness` and quartic sharpness counterexample.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*; [Luo & Tseng 1992](https://doi.org/10.1007/bf00939948), *On the convergence of the coordinate descent method for convex differentiable minimization*


### Coordinate Product Sampling and Finite-Prefix Conditional Expectations

`PaperLib.Optimization.CoordinateDescent.ProductSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CoordinateDescent/ProductSampling.lean) · 24 public theorems · 7 definitions · 449 lines

This module constructs the canonical infinite-product probability space `Ω := ℕ → Fin M` equipped with `MeasureTheory.Measure.infinitePi` for independent coordinate-block sampling (`Optimization.coordSampleMeasure`, `Optimization.iidSampleMeasure`, `Optimization.uniformIidMeasure`), proves measurability and Bochner integrability of arbitrary finite-prefix random functionals, and establishes exact finite-sum, one-step, and multi-step epoch conditional-expectation tower identities without ambient filtration boilerplate.

**Main declarations**

- `Optimization.uniformFinPMF`, `Optimization.coordSampleMeasure`, `Optimization.iidSampleMeasure`, `Optimization.uniformIidMeasure`: uniform PMF on `Fin M` and infinite-product, i.i.d., and uniform coordinate sampling measures on `ℕ → Fin M`, with `IsProbabilityMeasure` instances.
- `Optimization.prefixView`, `Optimization.blockView`, `Optimization.measurable_prefixView`, `Optimization.measurable_blockView`: finite-prefix and shifted-block coordinate projections.
- `Optimization.integrable_comp_prefixView`, `Optimization.integral_comp_prefixView`, `Optimization.integral_prefix_step_eq`, `Optimization.integral_prefix_step_iid_eq`, `Optimization.integral_prefix_step_uniform_eq`, `Optimization.integral_prefix_block_eq`, `Optimization.integral_prefix_block_iid_eq`: finite-sum integration and exact conditional expectation identities for one-step and multi-step randomized algorithms.
- `Optimization.exists_nontrivial_coordSampleMeasure_witness`, `Optimization.exists_nonuniform_not_uniformIidMeasure_integral`: positive and negative separation witnesses on `Fin 2`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2012](https://doi.org/10.1137/100802001), *Efficiency of Coordinate Descent Methods on Huge-Scale Optimization Problems*; [Fercoq & Richtárik 2015](https://doi.org/10.1137/130949993), *Accelerated, Parallel, and Proximal Coordinate Descent*


### Restarted Accelerated Randomized Coordinate Descent under PL / Quadratic Growth

`PaperLib.Optimization.CoordinateDescent.RestartedDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CoordinateDescent/RestartedDescent.lean) · 17 public theorems · 4 definitions · 976 lines

This module develops monotone-restarted APPROX (`Optimization.monotoneRestartStep`, `Optimization.restartedApproxIter`) for convex block-Lipschitz-smooth objectives satisfying a Polyak–Łojasiewicz inequality:

1. **Block-smooth to global-smooth convexity bridge**: `Optimization.hasLipschitzGrad_of_hasBlockLipschitzGrad_convex` shows that a convex function with `HasBlockLipschitzGrad U L f g` along an orthogonal block family has globally `(M * maxBlockLip L)`-Lipschitz gradient, yielding global quadratic growth via `Optimization.hasQuadraticGrowthOn_of_isPolyakLojasiewicz_convex`.
2. **One-epoch conditional restart contraction**: `Optimization.approx_cond_restart_lyapunov_le` and `Optimization.approx_cond_restart_expectation_le`, proving expected contraction by `ζ ∈ (0, 1)` whenever the epoch length satisfies `2 M (√((maxBlockLip L / μ + 1) / ζ) - 1) + 1 ≤ k`.
3. **Multi-epoch schedules, fixed-period, and doubling restarts**: `Optimization.restartedApproxIter_schedule_expectation_le`, `Optimization.restartedApproxIter_fixed_expectation_le`, and `Optimization.restartedApproxIter_doubling_expectation_le` (recovering the explicit `exp (-4 / ((p + 2) * 2^i * K₀))` per-inner-iteration linear rate without knowing `μ`).
4. **Sharpness counterexample**: `Optimization.exists_approx_restart_short_epoch_failure` gives a concrete `EuclideanSpace ℝ (Fin 2)` example showing that an epoch length `K < 2 M (√((maxBlockLip L / μ + 1) / ζ) - 1) + 1` need not contract by `ζ`.

**Public declarations** (extracted from source; the module docstring lists none)

`monotoneRestartStep`, `monotoneRestartStep_def`, `apply_monotoneRestartStep`, `hasLipschitzGrad_of_hasBlockLipschitzGrad_convex`, `approx_cond_restart_lyapunov_le`, `approx_cond_restart_expectation_le`, `cumSteps`, `cumSteps_def`, `cumSteps_zero`, `cumSteps_succ`, `restartedApproxIter`, `restartedApproxIter_def`, `restartedApproxIter_zero`, `restartedApproxIter_succ`, `restartedApproxIterFin`, `restartedApproxIter_eq_restartedApproxIterFin`, `antitone_restartedApproxIter_apply`, `restartedApproxIter_schedule_expectation_le`, `restartedApproxIter_fixed_expectation_le`, `restartedApproxIter_doubling_expectation_le`, `exists_approx_restart_short_epoch_failure`

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Fercoq & Richtárik 2015](https://doi.org/10.1137/130949993), *Accelerated, Parallel, and Proximal Coordinate Descent*; [Drusvyatskiy & Lewis 2018](https://doi.org/10.1287/moor.2017.0889), *Error Bounds, Quadratic Growth, and Linear Convergence of Proximal Methods*


### Signed Exponential Coordinate Slices and Quadratic-Root Scaling

`PaperLib.Optimization.CoordinateDescent.SignedRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/CoordinateDescent/SignedRoot.lean) · 33 public theorems · 3 definitions · 413 lines

Flags: 1 formalization caveat

Exact one-dimensional calculus, strict convexity, and closed-form quadratic-root global minimization for signed exponential coordinate slices `t ↦ a * Real.exp (-t) + b * Real.exp t + p * t` arising in coordinate descent for composite exponential objectives, Sinkhorn-type scaling with opposing-sign linear couplings, and quadratic-root dual updates.

**Main declarations**

- `Optimization.signedExpSlice`: the one-dimensional signed exponential slice `signedExpSlice a b p t = a * Real.exp (-t) + b * Real.exp t + p * t`, with unfolding theorem `Optimization.signedExpSlice_def` and evaluation lemmas `Optimization.signedExpSlice_zero`, `Optimization.signedExpSlice_zero_zero_zero`, and `Optimization.signedExpSlice_neg`.
- `Optimization.signedExpRoot`: the positive quadratic root `(p + √(p ^ 2 + 4 * a * b)) / (2 * a)`, with unfolding theorem `Optimization.signedExpRoot_def`, boundary specialization `Optimization.signedExpRoot_zero_mid`, positivity `Optimization.signedExpRoot_pos`, quadratic identity `Optimization.sq_signedExpRoot`, exact rational-root equation `Optimization.mul_signedExpRoot_sub_div_eq`, and uniqueness of the positive solution `Optimization.eq_signedExpRoot_of_pos_of_eq`.
- `Optimization.hasDerivAt_signedExpSlice`, `Optimization.deriv_signedExpSlice`, `Optimization.convexOn_signedExpSlice`, `Optimization.strictConvexOn_signedExpSlice`: exact derivative and global convexity and strict convexity of `Optimization.signedExpSlice`.
- `Optimization.signedExpMinimizer`: the log-root global minimizer `-Real.log (signedExpRoot a b p)`, together with `Optimization.exp_neg_signedExpMinimizer`, `Optimization.exp_signedExpMinimizer`, `Optimization.deriv_signedExpSlice_signedExpMinimizer`, `Optimization.isMinOn_signedExpSlice_signedExpMinimizer`, `Optimization.eq_signedExpMinimizer_of_le`, and `Optimization.isMinOn_univ_signedExpSlice_iff`.
- `Optimization.signedExpRoot_two_three_one`, `Optimization.isMinOn_signedExpSlice_two_three_one`, `Optimization.not_exists_pos_root_zero_one_one`, `Optimization.not_exists_isMinOn_signedExpSlice_zero_one_one`, `Optimization.not_exists_isMinOn_signedExpSlice_one_zero_zero`: explicit rational minimizer witness and hypothesis-sharpness counterexamples.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Luo & Tseng 1992](https://doi.org/10.1007/bf00939948), *On the convergence of the coordinate descent method for convex differentiable minimization*; [Tseng 2001](https://doi.org/10.1023/a:1017501703105), *Convergence of a Block Coordinate Descent Method for Nondifferentiable Minimization*


