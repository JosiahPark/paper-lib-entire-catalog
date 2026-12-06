# First Order — SafeguardedLBFGS – Subgradient

Area `PaperLib.Optimization.FirstOrder` of DeepMind's PaperLib: 471 modules, 17,050 public theorems, 2,462 definitions. This file is part 6 of 7 (63 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `SafeguardedLBFGS` | 65 | Limited-Memory BFGS (L-BFGS), Two-Loop Recursion, and Safeguarded Global Convergence |
| `SchmidtRecursion` | 26 | Quadratic Perturbed Gradient Recursions and Harmonic Smoothing Sums |
| `SecantConvergence` | 39 | Scalar Secant Convergence Theory: One-Sided Monotone, Golden-Ratio, and Power-Root Rates |
| `SelectionNorm` | 64 | Hypergeometric Selection Probabilities and Block-Structured Selection Norms |
| `SemiProximalAdmm/Basic` | 34 | Two-Block Semi-Proximal ADMM: Subproblems, Existence, and KKT Optimality |
| `SemiProximalAdmm/Convergence` | 12 | Two-Block Semi-Proximal ADMM: Golden-Ratio Lyapunov Contraction and Global Convergence |
| `SemismoothCalculus` | 43 | Multifunction-Relative Semismoothness, Shapiro's Lemma, and Piecewise-Affine Maps |
| `SemismoothChainRule` | 14 | Nonlinear Semismooth Chain Rule and Sublevel-Set Semismooth Newton Convergence |
| `SemismoothLocalNewton` | 10 | Smooth and Composition Semismoothness, Norm/Hinge Jacobians, and Qi–Sun Local Newton Convergence |
| `SemismoothNewton` | 23 | Damped Inexact Semismooth Newton Method and Convergence Analysis |
| `SemismoothProjection` | 34 | Generalized Jacobians and Strong Semismoothness of Concrete Metric Projections |
| `SemismoothRoot` | 38 | Undamped Semismooth Newton Root-Finding and Piecewise-Polyhedral Error Bounds |
| `SemismoothSimplex` | 72 | Simplex and $\ell_1$-Ball Projections, Han–Sun Generalized Jacobians, and Strong Semismoothness |
| `SeparableNetwork` | 27 | Separable Product-Space Objectives and Network Gradient Bounds |
| `SeparableProximal` | 26 | Separable Extended-Real Proximal Operators and Blockwise Smoothness on `PiLp 2` |
| `SignMomentum` | 60 | Sign-Momentum First-Order Updates, Exponential Moving Averages, and Static Regret |
| `SilverStepsize` | 46 | Silver Stepsize Schedule and Exact Sublinear Convergence |
| `SimplexMirror` | 64 | Simplex Mirror Potentials, Essential Smoothness, Three-Point Inequality, and Trajectory Bounds |
| `SimplexMixture/Basic` | 51 | Simplex Mixture Log-Likelihood, First-Order KKT Optimality, and Uniqueness |
| `SimplexMixture/MultiplicativeIter` | 46 | Peters–Walker Multiplicative Iteration, KL–Pinsker Ascent, and Spectral Contraction |
| `SimplexMixture/Zangwill` | 28 | Zangwill Global Convergence, Boundary Zero Convergence, and Hybrid Alternating Ascent |
| `SlantDifferentiability` | 59 | Slant Differentiability, Calculus Rules, and Box-Projection Slanting Derivatives |
| `SmoothConvexDescent` | 31 | Smooth Convex Descent on Real Hilbert Spaces |
| `SmoothConvexInterpolation` | 20 | Functions of Bounded Curvature and Smooth Strongly Convex Interpolation |
| `SmoothInterpolation` | 18 | Smooth Strongly Convex Interpolation and Composite Minimizers in Hilbert Spaces |
| `SmoothUnitNormalization` | 24 | Smooth Unit Normalization and the Pseudo-Huber Potential |
| `SmoothedDualityGap` | 20 | Proximal-Smoothed Duality Gap for Equality-Constrained Quadratic Programs |
| `SmoothedNorm` | 44 | The Smoothed Euclidean Norm, Conjugate Duality, and Dual Proximal Maps |
| `SmoothedNormalizedDescent` | 19 | Local $(L_0, L_1)$-Smoothness Bounds, Hessian Criteria, and Smoothed Normalized Descent |
| `Smoothness` | 37 | Coordinate-Free `L`-Smoothness and Euclidean Closed-Ball Projection |
| `SolisWets` | 18 | Essential Infimum Sublevels and the Solis–Wets Random Search Convergence Theorem |
| `SpanFirstOrder` | 18 | Horizon-Independent Span-Based First-Order Methods and Gradient Lower Bounds |
| `SpectralFeatureTransfer` | 7 | Multi-Layer Feedforward Postactivations and Spectral Moment Transfer |
| `SpectralInitialization` | 15 | Spectral Initialization for Non-Convex Phase Retrieval |
| `SpectralProjectedGradient` | 34 | Spectral Projected Gradient (SPG) Step Sizes, Descent, and Line Search |
| `SpectralTruncation` | 53 | Spectral Magnitude Clamping, Truncated Inverses, and Subspace Preconditioning |
| `SphericalSmoothing` | 10 | Spherical Smoothing and Stokes Gradient Identity |
| `SplitEquality/Basic` | 16 | Split Equality Problems, Product Projections, and Subgradient Half-Spaces |
| `SplitEquality/MaingeRecurrence` | 3 | Maingé–He–Yang Subsequence-Controlled Contraction-Perturbation Recurrence |
| `SplittingEnvelope` | 19 | Forward–Backward and Douglas–Rachford Envelopes in Hilbert Spaces |
| `SplittingNewton` | 26 | Truncated Splitting-Newton Direction Recurrences and Superlinear Convergence |
| `StagewiseRestart` | 23 | Stagewise Minibatch and Geometric-Decay Restart Schedulers |
| `StochasticAveraging` | 12 | Coupled Stochastic Averaging Weights and Running Averages |
| `StochasticDiagConvergence` | 6 | Non-Convex Convergence of Stochastic Diagonal Preconditioned Optimization |
| `StochasticDiagPrecond` | 41 | Stochastic Diagonal Preconditioned Optimization: Recurrences, Bounds, and Noise Lemmas |
| `StochasticGradientABC` | 33 | Stochastic Gradient Descent under the Expected-Smoothness ABC Condition |
| `StochasticRisk` | 40 | Stochastic Convex Optimization Excess Risk and Heavy-Tailed Subgradient Moments |
| `StochasticSparsification` | 23 | Coordinatewise Unbiased Stochastic Sparsification |
| `StochasticVI` | 16 | Stochastic Projected Variational Inequalities and Sublinear $O(1/k)$ Convergence |
| `StrictFejer` | 21 | Subgradient Superiorized DSAP and Strict Fejér Monotonicity |
| `StringAveraging` | 28 | Canonical String Schemes and Dynamic String-Averaging Projection Convergence |
| `StringProjection` | 53 | Index Strings, String Projections, and Feasibility Dissipation |
| `StripeProjection/Basic` | 72 | Hyperplanes, Stripes, and Metric Projections in Hilbert Spaces |
| `StripeProjection/ResesopKaczmarz` | 56 | RESESOP-Kaczmarz Algorithm for Inexact Multi-Subproblem Linear Systems |
| `StripeProjection/Witnesses` | 1 | Benchmark and Hypothesis-Sharpness Witnesses for RESESOP-Kaczmarz |
| `StrongConvexComposite` | 24 | Closed Proper Strongly Convex Functionals and Composite Subdifferential Calculus |
| `StrongSmooth` | 15 | Strong Convexity, Smoothness Coercivity, and Gradient-Step Contraction |
| `StrongSubgradient` | 17 | Strongly Convex Constrained Subgradient Calculus, Proximal-Gradient Descent, and Contraction |
| `StronglyConvexAPG` | 63 | Strongly Convex Constant-Momentum Accelerated Proximal Gradient (APG) |
| `StronglyConvexFista` | 53 | Strongly Convex FISTA (Chambolle–Pock Algorithm 5) |
| `Subgradient/DiminishingStep` | 31 | Diminishing Step-Size Schedules, Best-Iterate Optimality, and Shor's Trapping Theorem |
| `Subgradient/HoffmanOrthant` | 42 | Partially Nonnegative Cones, Coordinate Projections, and Hoffman's Error Bound |
| `Subgradient/PiecewiseQuadratic` | 60 | Concave Piecewise-Quadratic Envelopes and Projected Subgradient Ascent |

### Limited-Memory BFGS (L-BFGS), Two-Loop Recursion, and Safeguarded Global Convergence

`PaperLib.Optimization.FirstOrder.SafeguardedLBFGS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SafeguardedLBFGS.lean) · 65 public theorems · 9 definitions · 1,369 lines

Flags: 1 formalization caveat

Operator-theoretic foundations and global convergence theory for curvature-guarded limited-memory BFGS (`L-BFGS`) with Nocedal–Wright two-loop recursion and gradient-norm-safeguarded descent directions on real inner product and Hilbert spaces (for safeguarded modified `L-BFGS` without $C^2$ or strong-convexity assumptions), building on `PaperLib.Optimization.invBfgsStepOp` and `PaperLib.Optimization.lbfgsOp` from `PaperLib.Optimization.FirstOrder.Panoc.LBFGS`.

**Main declarations**

- **Curvature-guarded inverse BFGS & Nocedal–Wright two-loop recursion**: `Optimization.guardedInvBfgsStepOp`, `Optimization.guardedLbfgsTwoLoopApply`, `Optimization.guardedLbfgsOp`, with `_def`, `_of_pos`, `_of_nonpos`, `_apply_of_pos`, `_apply_of_nonpos`, `Optimization.guardedInvBfgsStepOp_apply_secant`, `Optimization.isSymmetric_guardedInvBfgsStepOp`, `Optimization.inner_guardedInvBfgsStepOp_self`, `Optimization.inner_guardedInvBfgsStepOp_nonneg`, `Optimization.isSelfAdjoint_guardedInvBfgsStepOp`, `Optimization.isSPD_guardedInvBfgsStepOp`, `Optimization.guardedLbfgsOp_nil`, `Optimization.guardedLbfgsOp_cons`, `Optimization.guardedLbfgsOp_eq_lbfgsOp_filter`, `Optimization.guardedLbfgsOp_apply_eq_guardedLbfgsTwoLoopApply`, `Optimization.isSymmetric_guardedLbfgsOp`, `Optimization.inner_guardedLbfgsOp_nonneg`, `Optimization.isSelfAdjoint_guardedLbfgsOp`, `Optimization.isSPD_guardedLbfgsOp`.
- **Safeguarded modified L-BFGS direction & Armijo trajectory**: `Optimization.lbfgsBeta`, `Optimization.lbfgsSafeguardDir`, `Optimization.inner_lbfgsSafeguardDir_le`, `Optimization.inner_lbfgsSafeguardDir_lt_zero`, `Optimization.mul_norm_rpow_le_norm_lbfgsSafeguardDir`, `Optimization.norm_lbfgsSafeguardDir_le`, `Optimization.lbfgsArmijoExp`, `Optimization.exists_lbfgsArmijo`, `Optimization.lbfgsArmijoExp_spec`, `Optimization.lbfgsArmijoExp_min`, `Optimization.IsModifiedLbfgsSeq`, `Optimization.modifiedLbfgsState`, `Optimization.modifiedLbfgsIter`, `Optimization.isModifiedLbfgsSeq_modifiedLbfgsIter`.
- **Armijo well-definedness, monotonicity, and finite-dimensional global convergence**: `Optimization.armijo_spec_of_isModifiedLbfgsSeq`, `Optimization.armijo_lt_of_isModifiedLbfgsSeq`, `Optimization.f_succ_le_of_isModifiedLbfgsSeq`, `Optimization.antitone_comp_of_isModifiedLbfgsSeq`, `Optimization.mem_sublevel_of_isModifiedLbfgsSeq`, `Optimization.exists_subseq_of_isModifiedLbfgsSeq`, `Optimization.grad_eq_zero_of_subseq_isModifiedLbfgsSeq`, `Optimization.isMinOn_of_subseq_isModifiedLbfgsSeq`, `Optimization.tendsto_grad_norm_zero_of_isModifiedLbfgsSeq`, `Optimization.tendsto_obj_of_convexOn_of_isModifiedLbfgsSeq`, `Optimization.tendsto_obj_isMinOn_of_convexOn_of_isModifiedLbfgsSeq`.
- **Non-vacuity and sharpness witnesses**: `Optimization.anisotropic_quadratic_lbfgs_witness`, `Optimization.not_isCompact_sublevel_and_no_subseq_exp_witness`, `Optimization.stalls_of_zero_tau1_witness`.

**Sources**: [Bazaraa, Sherali & Shetty 2005](https://doi.org/10.1002/0471787779), *Nonlinear Programming*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Liu & Nocedal 1989](https://doi.org/10.1007/bf01589116), *On the limited memory BFGS method for large scale optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Bottou, Curtis & Nocedal 2018](https://doi.org/10.1137/16m1080173), *Optimization Methods for Large-Scale Machine Learning*


### Quadratic Perturbed Gradient Recursions and Harmonic Smoothing Sums

`PaperLib.Optimization.FirstOrder.SchmidtRecursion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SchmidtRecursion.lean) · 26 public theorems · 0 definitions · 662 lines

Self-contained discrete inequality infrastructure for inexact proximal-gradient, accelerated first-order, and Moreau–Nesterov smoothing methods:

1. **Quadratic root inequalities**: closed-form upper bounds `t ≤ b / 2 + √(c + b ^ 2 / 4)` and `t ≤ √c + b` (with squared companion `t ^ 2 ≤ (√c + b) ^ 2`) for nonnegative solutions of `t ^ 2 ≤ c + b * t`.
2. **Schmidt–Le Roux–Bach discrete quadratic recursions**: prefix-maximum resolution of both the exclusive recursion `t k ^ 2 ≤ T k + ∑ i ∈ Finset.range k, ν i * t i` (`k ≥ 1`) and the inclusive recursion `t k ^ 2 ≤ T k + ∑ i ∈ Finset.range (k + 1), ν i * t i` (`k ≥ 1`) under nonnegativity `0 ≤ t k`, `0 ≤ ν k`, initial bound `t 0 ^ 2 ≤ T 0`, and `Monotone T`.
3. **Perturbed geometric square-root contractions**: for `ρ (k + 1) ≤ (1 - 2 * q) * ρ k + a * √(ρ k) + b` (`0 ≤ ρ k`), both the signed Young contraction (`0 < q ≤ 1`, arbitrary `a, b : ℝ`, asymptotic level `ν_Y = b / q + a ^ 2 / (4 * q ^ 2)`) and the exact fixed-point clipped contraction (`0 < q ≤ 1 / 2`, `0 ≤ a`, `0 ≤ b`, asymptotic level `ν_★ = ((a + √(a ^ 2 + 8 * q * b)) / (4 * q)) ^ 2`, with one-step clipped contraction for `max 0 (ρ k - ν_★)` and unrolled horizon bounds).
4. **Harmonic partial sum bounds via `ζ(2)` and `ζ(4)`**: strict and non-strict uniform bounds `< π ^ 2 / 6` and `< π ^ 4 / 90` for `∑ k ∈ Finset.range K, 1 / ((k : ℝ) + 1) ^ p` (`p = 2, 4`), general harmonically dominated sequences `0 ≤ f k ≤ δ / (k + 1)`, and capped harmonic schedules `δ_k = min δ̄ (δ / (k + 1))`.
5. **Non-vacuity and hypothesis-sharpness counterexamples**: nontrivial sequence attaining the tight quadratic recursion bound with equality, counterexamples refuting the quadratic recursion when `t 0 ^ 2 ≤ T 0` or `Monotone T` is dropped, and an explicit counterexample showing that the unclipped signed contraction around the exact fixed point `ν_★` fails when `ρ 0 < ν_★`.

**Main declarations**

- **Quadratic root inequalities**: `Optimization.le_add_sqrt_of_sq_le_add_mul`, `Optimization.le_sqrt_add_of_sq_le_add_mul`, `Optimization.sq_le_sq_sqrt_add_of_sq_le_add_mul`.
- **Schmidt–Le Roux–Bach discrete quadratic recursions**: `Optimization.le_of_sq_le_add_sum_range_mul`, `Optimization.le_sqrt_add_sum_of_sq_le_add_sum_range_mul`, `Optimization.sq_le_sq_sqrt_add_sum_of_sq_le_add_sum_range_mul`, `Optimization.le_of_sq_le_add_sum_range_succ_mul`, `Optimization.le_sqrt_add_sum_of_sq_le_add_sum_range_succ_mul`, `Optimization.sq_le_sq_sqrt_add_sum_of_sq_le_add_sum_range_succ_mul`.
- **Perturbed geometric square-root contractions**: `Optimization.sub_le_one_sub_mul_sub_of_le_one_sub_two_mul_add_sqrt`, `Optimization.le_add_pow_mul_sub_of_le_one_sub_two_mul_add_sqrt`, `Optimization.max_sub_fixedPoint_le_of_le_one_sub_two_mul_add_sqrt`, `Optimization.le_fixedPoint_add_pow_mul_max_of_le_one_sub_two_mul_add_sqrt`, `Optimization.le_fixedPoint_add_pow_mul_of_le_one_sub_two_mul_add_sqrt`.
- **Harmonic partial sum bounds via `ζ(2)` and `ζ(4)`**: `Optimization.sum_range_one_div_succ_sq_lt`, `Optimization.sum_range_one_div_succ_sq_le`, `Optimization.sum_range_one_div_succ_pow_four_lt`, `Optimization.sum_range_one_div_succ_pow_four_le`, `Optimization.sum_range_sq_le_of_le_div_succ`, `Optimization.sum_range_pow_four_le_of_le_div_succ`, `Optimization.sum_range_min_div_succ_sq_le`, `Optimization.sum_range_min_div_succ_pow_four_le`.
- **Non-vacuity and sharpness witnesses**: `Optimization.exists_sq_le_add_sum_range_succ_mul_eq_bound`, `Optimization.exists_not_le_sqrt_add_sum_without_init`, `Optimization.exists_not_le_sqrt_add_sum_without_monotone`, `Optimization.exists_not_unclipped_fixedPoint_contraction`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Combettes & Pesquet 2015](https://doi.org/10.1137/140971233), *Stochastic Quasi-Fejér Block-Coordinate Fixed Point Iterations with Random Sweeping*; [Attouch, Bolte & Svaiter 2011](https://doi.org/10.1007/s10107-011-0484-9), *Convergence of descent methods for semi-algebraic and tame problems: proximal algorithms, forward-backward splitting, and regularized Gauss-Seidel methods*


### Scalar Secant Convergence Theory: One-Sided Monotone, Golden-Ratio, and Power-Root Rates

`PaperLib.Optimization.FirstOrder.SecantConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SecantConvergence.lean) · 39 public theorems · 6 definitions · 1,463 lines

Flags: 2 formalization caveats

Reusable scalar root-finding convergence theory built on `Optimization.secantStep`, `Optimization.secantIter`, and `Optimization.newtonStep1D` (`PaperLib.Optimization.FirstOrder.ExactLineSearch`): divided differences and clamped secant operators; nonsmooth chord-ratio contraction and smooth one-sided derivative-magnitude monotonicity (`|x - a| < |y - a| → |φ' x| < |φ' y|`) with Darboux constant sign, root uniqueness, global monotone convergence of `secantIter` and `newtonStep1D`, and a `0 < φ'' x * φ x` criterion; local `C²` superlinear convergence of order `Real.goldenRatio`; linear convergence of `x ^ m` (`m ≥ 2`) at `Optimization.secantPowerRate m`; and positive/sharpness witnesses.

**Main declarations**

- **Divided differences & clamped secant**: `Optimization.dividedDiff`, `Optimization.dividedDiff_def`, `Optimization.dividedDiff_symm`, `Optimization.dividedDiff_self`, `Optimization.secantStep_eq_sub_div_dividedDiff`, `Optimization.secantStep_sub_root_div`, `Optimization.exists_hasDerivAt_eq_dividedDiff`, `Optimization.clampedSecantStep`, `Optimization.clampedSecantStep_def`, `Optimization.clampedSecantStep_mem_Icc`, `Optimization.clampedSecantStep_eq_secantStep`, `Optimization.clampedSecantIter`, `Optimization.clampedSecantIter_zero`, `Optimization.clampedSecantIter_one`, `Optimization.clampedSecantIter_add_two`, `Optimization.clampedSecantIter_mem_Icc`, `Optimization.clampedSecantIter_eq_secantIter`.
- **One-sided monotone secant & Newton**: `Optimization.secantStep_contraction_of_chord_ratio`, `Optimization.deriv_const_sign_of_oneSided_abs_deriv_strictMono`, `Optimization.strictMonoOn_or_strictAntiOn_of_oneSided_abs_deriv_strictMono`, `Optimization.eq_root_of_oneSided_abs_deriv_strictMono`, `Optimization.dividedDiff_ratio_of_oneSided_abs_deriv_strictMono`, `Optimization.secantStep_contraction_of_oneSided_abs_deriv_strictMono`, `Optimization.secantIter_global_convergence_of_oneSided_abs_deriv_strictMono`, `Optimization.oneSided_abs_deriv_strictMono_of_second_deriv_mul_pos`, `Optimization.secantIter_global_convergence_of_second_deriv_mul_pos`, `Optimization.newtonStep1D_contraction_of_oneSided_abs_deriv_strictMono`, `Optimization.newtonIter_global_convergence_of_oneSided_abs_deriv_strictMono`.
- **Local `C²` golden-ratio superlinear convergence**: `Optimization.secantStep_add_sub`, `Optimization.tendsto_div_rpow_goldenRatio`, `Optimization.tendsto_secantStep_sub_div_mul`, `Optimization.tendsto_secantIter_goldenRatio_of_tendsto`, `Optimization.exists_ball_secantIter_tendsto_and_goldenRatio`.
- **Power-root linear convergence**: `Optimization.exists_secantPowerRate`, `Optimization.secantPowerRate`, `Optimization.secantPowerRate_mem_Ioo`, `Optimization.secantPowerRate_spec`, `Optimization.secantPowerRate_unique`, `Optimization.secantIter_pow_geometric`, `Optimization.secantIter_pow_linear_convergence`.
- **Witnesses**: `Optimization.secantConvergence_sq_sub_one_witness`, `Optimization.secantConvergence_neg_sqrt_sharpness`, `Optimization.secantPowerRate_two_eq_inv_goldenRatio`.

**Sources**: [Bazaraa, Sherali & Shetty 2005](https://doi.org/10.1002/0471787779), *Nonlinear Programming*; [Mangasarian 1994](https://doi.org/10.1137/1.9781611971255), *Nonlinear Programming*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*


### Hypergeometric Selection Probabilities and Block-Structured Selection Norms

`PaperLib.Optimization.FirstOrder.SelectionNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SelectionNorm.lean) · 64 public theorems · 28 definitions · 906 lines

Flags: 2 formalization caveats

Hypergeometric rank-selection probabilities `randomThenGreedyWeight` and Euclidean coordinate and block-selection norms (`randomUniformNorm`, `randomThenGreedyNorm`, `blockGreedyNorm`, `blockRandomNorm`, `randomBlocksGreedyNorm`, `partitionGreedyNorm`, and `partitionRandomBlocksGreedyNorm`) on `EuclideanSpace ℝ ι` and `PiLp 2 (fun g : γ ↦ EuclideanSpace ℝ (β g))`.

**Main declarations**

- Hypergeometric probabilities: `Optimization.randomThenGreedyCount`, `Optimization.randomThenGreedyWeight`, `Optimization.randomThenGreedyWeight_nonneg`, `Optimization.randomThenGreedyWeight_le_one`, `Optimization.randomThenGreedyWeight_eq_div_of_lt`, `Optimization.randomThenGreedyWeight_eq_div_of_le`, `Optimization.randomThenGreedyWeight_eq_zero_of_tail`, `Optimization.randomThenGreedyCount_succ_add`, `Optimization.randomThenGreedyWeight_antitone`, `Optimization.sum_range_randomThenGreedyCount`, `Optimization.sum_range_randomThenGreedyWeight`, `Optimization.card_filter_powersetCard_rank_lt`.
- Randomized and block-structured selection norms: `Optimization.restrictEuclideanLM`, `Optimization.topKSqNormSqOn`, `Optimization.topKNormOn`, `Optimization.topKSeminormOn`, `Optimization.div_card_mul_sum_sq_le_topKSqNormSqOn`, `Optimization.expect_powersetCard_sum`, `Optimization.randomUniformNormSq`, `Optimization.randomUniformNorm`, `Optimization.randomUniformSeminorm`, `Optimization.randomUniformNormSq_eq`, `Optimization.randomThenGreedyNormSq`, `Optimization.randomThenGreedyNorm`, `Optimization.randomThenGreedySeminorm`, `Optimization.randomThenGreedyNormSq_eq_orderedWeightedNormSq`, `Optimization.randomThenGreedyNormSq_equiv`, `Optimization.randomThenGreedyNorm_eq_zero_iff`, `Optimization.blockProjLM`, `Optimization.blockGreedyNormSq`, `Optimization.blockGreedyNorm`, `Optimization.blockGreedySeminorm`, `Optimization.blockGreedyNormSq_equiv`, `Optimization.blockRandomNormSq`, `Optimization.blockRandomNorm`, `Optimization.blockRandomSeminorm`, `Optimization.blockRandomNormSq_eq`, `Optimization.randomBlocksGreedyNormSq`, `Optimization.randomBlocksGreedyNorm`, `Optimization.randomBlocksGreedySeminorm`, `Optimization.randomBlocksGreedyNormSq_eq`, `Optimization.randomBlocksGreedyNormSq_equiv`, `Optimization.partitionGreedyNormSq`, `Optimization.partitionGreedyNorm`, `Optimization.partitionGreedySeminorm`, `Optimization.partitionGreedyNormSq_equiv`, `Optimization.partitionRandomBlocksGreedyNormSq`, `Optimization.partitionRandomBlocksGreedyNorm`, `Optimization.partitionRandomBlocksGreedySeminorm`, `Optimization.partitionRandomBlocksGreedyNormSq_eq`, `Optimization.partitionRandomBlocksGreedyNormSq_equiv`.
- Non-vacuity witnesses: `Optimization.randomThenGreedyWeight_fin3_2_1`, `Optimization.randomThenGreedyNormSq_fin3_witness`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bogdan, van den Berg, Sabatti et al. 2015](https://doi.org/10.1214/15-aoas842), *SLOPE - Adaptive variable selection via convex optimization*


### Two-Block Semi-Proximal ADMM: Subproblems, Existence, and KKT Optimality

`PaperLib.Optimization.FirstOrder.SemiProximalAdmm.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemiProximalAdmm/Basic.lean) · 34 public theorems · 10 definitions · 925 lines

Flags: 2 formalization caveats

This module develops the foundational structure of the two-block semi-proximal alternating direction method of multipliers (`spADMM`) for solving the linearly constrained nonsmooth convex optimization problem `min_{x ∈ X, y ∈ Y} f(x) + g(y)` subject to `A x + B y = c`, where `f` and `g` are proper, lower semicontinuous convex functionals on real Hilbert spaces, `A : X →L[ℝ] Z` and `B : Y →L[ℝ] Z` are bounded linear operators, and `S : X →L[ℝ] X`, `T : Y →L[ℝ] Y` are self-adjoint proximal operators satisfying strict positive definiteness of `S + β A† A` and `T + β B† B` (Fazel, Pong, Sun, and Tseng, *SIAM J. Matrix Anal. Appl.* 34(3), 946–977, 2013, Appendix B):

1. **Augmented Lagrangian & KKT Optimality (`Optimization.spAdmmAugLag`, `Optimization.IsSpAdmmKKT`)**: augmented Lagrangian `ℒ_β(x, y; z)`, KKT system `A x* + B y* = c`, `A† z* ∈ ∂f(x*)`, `B† z* ∈ ∂g(y*)`, saddle-point dominance, and primal optimality on `A x + B y = c`.
2. **Semi-Proximal Subproblems, Existence/Uniqueness, and Iteration**: subproblem objectives `spAdmmXObj` and `spAdmmYObj`, full equivalence between global subproblem minimality and subdifferential optimality on Hilbert spaces, finite-dimensional existence and uniqueness of minimizers, canonical step functions `spAdmmStepX`, `spAdmmStepY`, `spAdmmStepZ`, `spAdmmStep`, `spAdmmIter`, relational run predicate `IsSpAdmmRun`, and fixed-point KKT equivalence.

**Main declarations**

- **Augmented Lagrangian & KKT**: `Optimization.spAdmmAugLag`, `Optimization.spAdmmAugLag_def`, `Optimization.spAdmmAugLag_of_eq`, `Optimization.IsSpAdmmKKT`, `Optimization.isSpAdmmKKT_def`, `Optimization.isSpAdmmKKT_iff`, `Optimization.IsSpAdmmKKT.add_le_of_eq`, `Optimization.IsSpAdmmKKT.le_spAdmmAugLag`.
- **Subproblems & iteration**: `Optimization.spAdmmXObj`, `Optimization.spAdmmXObj_def`, `Optimization.spAdmmYObj`, `Optimization.spAdmmYObj_def`, `Optimization.spAdmmYObj_eq_spAdmmXObj`, `Optimization.isMinOn_spAdmmXObj_iff_mem_subdifferential`, `Optimization.isMinOn_spAdmmYObj_iff_mem_subdifferential`, `Optimization.existsUnique_isMinOn_spAdmmXObj`, `Optimization.existsUnique_isMinOn_spAdmmYObj`, `Optimization.spAdmmStepX`, `Optimization.spAdmmStepX_def`, `Optimization.spAdmmStepY`, `Optimization.spAdmmStepY_def`, `Optimization.spAdmmStepY_eq_spAdmmStepX`, `Optimization.spAdmmStepZ`, `Optimization.spAdmmStepZ_def`, `Optimization.spAdmmStep`, `Optimization.spAdmmStep_def`, `Optimization.spAdmmIter`, `Optimization.spAdmmIter_def`, `Optimization.spAdmmIter_zero`, `Optimization.spAdmmIter_succ`, `Optimization.isMinOn_spAdmmStepX`, `Optimization.mem_subdifferential_spAdmmStepX`, `Optimization.eq_spAdmmStepX_iff_isMinOn`, `Optimization.eq_spAdmmStepX_iff_mem_subdifferential`, `Optimization.isMinOn_spAdmmStepY`, `Optimization.mem_subdifferential_spAdmmStepY`, `Optimization.eq_spAdmmStepY_iff_isMinOn`, `Optimization.eq_spAdmmStepY_iff_mem_subdifferential`, `Optimization.spAdmmStep_eq_self_iff_isSpAdmmKKT`, `Optimization.IsSpAdmmRun`, `Optimization.isSpAdmmRun_def`, `Optimization.isSpAdmmRun_iff`, `Optimization.isSpAdmmRun_spAdmmIter`, `Optimization.IsSpAdmmRun.eq_spAdmmIter`.

**Literature-linked results**

- *theorem, close match* — Augmented-Lagrangian saddle-point lower bound and primal optimality of KKT points on the linear constraint subspace Ax + By = c. (7 declarations; Boyd, Parikh, Chu et al. 2011)
- *theorem, exact match* — Hilbert-space subdifferential characterization of semi-proximal ADMM subproblems, finite-dimensional existence and uniqueness under S + beta A*A > 0 and T + beta B*B > 0, and equivalence of fixed points with KKT triples. (27 declarations; Fazel, Pong, Sun & Tseng 2013)

**Sources**: [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Fazel, Pong, Sun & Tseng 2013](https://doi.org/10.1137/110853996), *Hankel Matrix Rank Minimization with Applications to System Identification and Realization*; [Glowinski & Le Tallec 1989](https://doi.org/10.1137/1.9781611970838), *Augmented Lagrangian and Operator-Splitting Methods in Nonlinear Mechanics*


### Two-Block Semi-Proximal ADMM: Golden-Ratio Lyapunov Contraction and Global Convergence

`PaperLib.Optimization.FirstOrder.SemiProximalAdmm.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemiProximalAdmm/Convergence.lean) · 12 public theorems · 7 definitions · 1,228 lines

This module establishes the Lyapunov contraction and global convergence theory of the two-block semi-proximal alternating direction method of multipliers (`spADMM`) for solving `min f(x) + g(y)` subject to `A x + B y = c` across the full dual step-size interval `τ ∈ (0, (1 + √5) / 2)` (Fazel, Pong, Sun, and Tseng, *SIAM J. Matrix Anal. Appl.* 34(3), 946–977, 2013, Appendix B):

1. **Golden-Ratio Lyapunov Energy & Contraction (`Optimization.spAdmmLyapunovCoeff`, `Optimization.spAdmmLyapunov`, `Optimization.spAdmmLyapunov_contraction`, `Optimization.antitone_spAdmmLyapunov_iter`)**: nonnegativity of `max (1 - τ) (1 - τ⁻¹)`, one-step energy dissipation for any `τ > 0`, and antitonicity for `0 < τ < (1 + √5) / 2`.
2. **Global Primal–Dual & Nonsmooth Objective Convergence (`Optimization.tendsto_diff_spAdmmIter`, `Optimization.tendsto_spAdmmIter`, `Optimization.IsSpAdmmRun.tendsto`)**: vanishing increments and primal residual, sequential subdifferential graph closedness, full primal–dual convergence to a KKT solution, and extended-real objective convergence `f(x^{l+1}) → f(x^∞)`, `g(y^{l+1}) → g(y^∞)`.
3. **Nonsmooth Over-Relaxed Witness & Sharpness Counterexamples**: two-dimensional nonsmooth witness at `τ = 3 / 2 ∈ (1, (1 + √5) / 2)`, oscillation counterexample at `τ = 2`, and geometric divergence when `S + β A† A ≻ 0` holds without `S ⪰ 0`.

**Main declarations**

- **Lyapunov energy & contraction**: `Optimization.spAdmmLyapunovCoeff`, `Optimization.spAdmmLyapunovCoeff_def`, `Optimization.spAdmmLyapunovCoeff_nonneg`, `Optimization.spAdmmLyapunov`, `Optimization.spAdmmLyapunov_def`, `Optimization.spAdmmLyapunov_nonneg`, `Optimization.spAdmmLyapunov_contraction`, `Optimization.antitone_spAdmmLyapunov_iter`.
- **Global convergence**: `Optimization.tendsto_diff_spAdmmIter`, `Optimization.tendsto_spAdmmIter`, `Optimization.IsSpAdmmRun.tendsto`.
- **Witnesses & hypothesis sharpness**: `Optimization.exists_isSpAdmmKKT_and_tendsto_goldenRatio`, `Optimization.not_tendsto_spAdmmIter_of_tau_eq_two`, `Optimization.not_tendsto_spAdmmIter_of_neg_proximal`.

**Literature-linked results**

- *theorem, exact match* — One-step Lyapunov contraction, global primal-dual iterate and nonsmooth objective convergence of two-block semi-proximal ADMM across the full golden-ratio step-size interval tau in (0, (1 + sqrt(5))/2), plus sharpness counterexamples at tau = 2 and indefinite S. (12 declarations; Fazel, Pong, Sun & Tseng 2013)

**Sources**: [Fazel, Pong, Sun & Tseng 2013](https://doi.org/10.1137/110853996), *Hankel Matrix Rank Minimization with Applications to System Identification and Realization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Multifunction-Relative Semismoothness, Shapiro's Lemma, and Piecewise-Affine Maps

`PaperLib.Optimization.FirstOrder.SemismoothCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemismoothCalculus.lean) · 43 public theorems · 6 definitions · 1,022 lines

Core theory of multifunction-relative semismoothness and strong semismoothness on real normed spaces (Qi–Sun, Sun–Sun, Zhao–Sun–Toh): compact upper-semicontinuous generalized-Jacobian multifunctions (`IsCompactUSCAt`), right directional derivatives (`HasRightDirDerivAt`), Shapiro's finite-dimensional Bouligand approximation lemma, algebraic / affine-composition / finite `PiLp 2` block-diagonal closure laws, and finite closed-cover piecewise-affine strong semismoothness.

**Main declarations**

- `Optimization.IsCompactUSCAt`, `Optimization.isCompactUSCAt_def`, `Optimization.isCompactUSCAt_iff`, `Optimization.isCompactUSCAt_of_closed_graph`, `Optimization.isCompactUSCAt_clarkeJacobian`: compact upper-semicontinuous multifunctions and compactness/USC of `VariationalAnalysis.clarkeJacobian`.
- `Optimization.HasRightDirDerivAt`, `Optimization.hasRightDirDerivAt_def`, `Optimization.hasRightDirDerivAt_iff`, `Optimization.HasRightDirDerivAt.eventually_norm_sub_le`: right directional differentiability, Lipschitzness, and Shapiro's lemma.
- `Optimization.IsSemismoothWrtAt`, `Optimization.IsStronglySemismoothWrtAt`, `Optimization.isStronglySemismoothWrtAt_affine`, `Optimization.IsStronglySemismoothWrtAt.add`, `Optimization.IsStronglySemismoothWrtAt.smul`, `Optimization.IsStronglySemismoothWrtAt.sub`, `Optimization.IsStronglySemismoothWrtAt.id_sub`, `Optimization.IsStronglySemismoothWrtAt.comp_affine`: semismoothness definitions and calculus.
- `Optimization.piLpBlockDiagCLM`, `Optimization.blockDiagSet`, `Optimization.isStronglySemismoothWrtAt_blockDiag`: finite `PiLp 2` block-diagonal products.
- `Optimization.lipschitzWith_of_piecewiseAffine`, `Optimization.isCompactUSCAt_piecewiseAffine`, `Optimization.isStronglySemismoothWrtAt_of_piecewiseAffine`, `Optimization.clarkeJacobian_subset_piecewiseAffine`, `Optimization.hasRightDirDerivAt_of_piecewiseAffine_convex`, `Optimization.isStronglySemismoothWrtAt_piecewiseAffine_convex`, `Optimization.isStronglySemismoothWrtAt_clarkeJacobian_of_piecewiseAffine_convex`: piecewise-affine strong semismoothness wrt active-piece and Clarke generalized Jacobians.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Qi & Sun 1993](https://doi.org/10.1007/bf01581275), *A nonsmooth version of Newton's method*; [Mifflin 1977](https://doi.org/10.1137/0315061), *Semismooth and Semiconvex Functions in Constrained Optimization*; [Sun & Sun 2005](https://doi.org/10.1007/s10107-005-0577-4), *Strong Semismoothness of the Fischer-Burmeister SDC and SOC Complementarity Functions*


### Nonlinear Semismooth Chain Rule and Sublevel-Set Semismooth Newton Convergence

`PaperLib.Optimization.FirstOrder.SemismoothChainRule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemismoothChainRule.lean) · 14 public theorems · 1 definitions · 776 lines

Smooth-to-semismooth bridge (`ContDiffAt ℝ 2` implies strong semismoothness), nonlinear composition chain rule for multifunction-relative strong semismoothness, and sublevel-set global and local Q-superlinear convergence of the damped inexact Semismooth Newton (`SSN`) method under standard Lean axioms (Facchinei and Pang, *Finite-Dimensional Variational Inequalities and Complementarity Problems*, Vol. II, Springer, 2003, Proposition 7.4.4, Theorem 7.5.17, and Section 7.5; Qi and Sun, *Mathematical Programming* 58, 1993, 353–367).

**Main declarations**

- Smooth bridge: `isStronglySemismoothWrtAt_of_contDiffAt`, `isStronglySemismoothWrtAt_of_contDiff`.
- Chain rule: `compJacobianSet`, `compJacobianSet_def`, `mem_compJacobianSet_iff`, `IsCompactUSCAt.comp`, `HasRightDirDerivAt.comp_of_lipschitzOnWith`, `IsStronglySemismoothWrtAt.comp`.
- Sublevel `SSN`: `armijo_sublevel_invariant`, `ssn_global_convergence_sublevel`, `ssn_eventually_unit_step_sublevel`, `ssn_superlinear_convergence_sublevel`, `ssn_superlinear_convergence_galerkin_sublevel`.
- Witnesses on `EuclideanSpace ℝ (Fin 2)`: `exists_stronglySemismooth_comp_nonsmooth_fin2`, `exists_sublevel_strongConvex_not_univ_fin2`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Qi & Sun 1993](https://doi.org/10.1007/bf01581275), *A nonsmooth version of Newton's method*; [Mifflin 1977](https://doi.org/10.1137/0315061), *Semismooth and Semiconvex Functions in Constrained Optimization*; [Sun & Sun 2005](https://doi.org/10.1007/s10107-005-0577-4), *Strong Semismoothness of the Fischer-Burmeister SDC and SOC Complementarity Functions*


### Smooth and Composition Semismoothness, Norm/Hinge Jacobians, and Qi–Sun Local Newton Convergence

`PaperLib.Optimization.FirstOrder.SemismoothLocalNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemismoothLocalNewton.lean) · 10 public theorems · 1 definitions · 797 lines

Foundational semismoothness bridges, explicit strongly semismooth generalized Jacobians, and the classical Qi–Sun (1993) local Q-superlinear convergence theorem for semismooth Newton:

- **Smooth maps and $C^1$-outer composition**: every $C^1$ map at $x$ is semismooth with respect to `{fderiv ℝ f}` and with respect to `VariationalAnalysis.clarkeJacobian f` in arbitrary real normed spaces (`Optimization.isSemismoothWrtAt_fderiv_of_contDiffAt`, `Optimization.isSemismoothWrtAt_of_contDiffAt`), and semismoothness is preserved under post-composition with a $C^1$ map (`Optimization.IsSemismoothWrtAt.comp_contDiffAt`).
- **Euclidean norm and hinge strong semismoothness**: explicit generalized Jacobian `Optimization.normJacobian` of `norm` on finite-dimensional real inner product spaces with strong semismoothness everywhere (`Optimization.isStronglySemismoothWrtAt_norm`), and strong semismoothness of the scalar hinge `t ↦ max t 0` via piecewise-affine reduction (`Optimization.isStronglySemismoothWrtAt_posPart`).
- **Qi–Sun (1993) local Q-superlinear convergence**: for a semismooth equation $F(x) = 0$ with uniformly bounded generalized Jacobian inverses near a root $x^\star$, the semismooth Newton iteration remains in a neighborhood of $x^\star$, converges to $x^\star$, and converges Q-superlinearly (`Optimization.semismoothNewton_local_superlinear`).

**Main declarations**

- `Optimization.IsSemismoothWrtAt.congr_jacobian`, `Optimization.isSemismoothWrtAt_fderiv_of_contDiffAt`, `Optimization.isSemismoothWrtAt_of_contDiffAt`, `Optimization.IsSemismoothWrtAt.comp_contDiffAt`.
- `Optimization.normJacobian`, `Optimization.normJacobian_def`, `Optimization.normJacobian_zero`, `Optimization.normJacobian_of_ne_zero`, `Optimization.isStronglySemismoothWrtAt_norm`, `Optimization.isStronglySemismoothWrtAt_posPart`.
- `Optimization.semismoothNewton_local_superlinear`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Qi & Sun 1993](https://doi.org/10.1007/bf01581275), *A nonsmooth version of Newton's method*; [Mifflin 1977](https://doi.org/10.1137/0315061), *Semismooth and Semiconvex Functions in Constrained Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Damped Inexact Semismooth Newton Method and Convergence Analysis

`PaperLib.Optimization.FirstOrder.SemismoothNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemismoothNewton.lean) · 23 public theorems · 2 definitions · 889 lines

Flags: 1 formalization caveat

Global convergence, eventual unit-step acceptance, and local Q-superlinear $O(\|x^j - \bar x\|^{1+\tau})$ convergence of the damped inexact Semismooth Newton (`SSN`) method for strongly convex $C^{1,1}$ objectives on real inner product spaces, together with Armijo backtracking, coercivity-based operator invertibility, Galerkin and norm-residual descent criteria, and domain-authentic `[Nontrivial]` witnesses on `EuclideanSpace ℝ (Fin 2)`.

**Main declarations**

- Armijo backtracking and operator invertibility: `Optimization.armijoExp`, `Optimization.exists_armijo`, `Optimization.armijoExp_spec`, `Optimization.armijoExp_min`, `Optimization.armijoExp_eq_zero`, `Optimization.posDefEquiv`, `Optimization.norm_posDefEquiv_symm_le`.
- Inexact Newton descent criteria: `Optimization.min_rpow_le_rpow_mul`, `Optimization.inner_grad_le_of_galerkin`, `Optimization.inner_grad_le_of_norm_residual_le`, `Optimization.inner_grad_le_of_min_pow`.
- Convergence theorems: `Optimization.ssn_global_convergence`, `Optimization.ssn_local_step_bound`, `Optimization.ssn_eventually_unit_step`, `Optimization.ssn_superlinear_convergence`, `Optimization.ssn_superlinear_convergence_galerkin`.
- Domain-authentic witnesses on `EuclideanSpace ℝ (Fin 2)`: `Optimization.exists_stronglySemismooth_nonsmooth_fin2`, `Optimization.not_isSemismoothWrtAt_zero_norm_fin2`, `Optimization.not_isSemismoothWrtAt_sqrt_fin2`, `Optimization.exists_ascent_of_unguarded_min_pow_fin2`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Qi & Sun 1993](https://doi.org/10.1007/bf01581275), *A nonsmooth version of Newton's method*; [Mifflin 1977](https://doi.org/10.1137/0315061), *Semismooth and Semiconvex Functions in Constrained Optimization*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Generalized Jacobians and Strong Semismoothness of Concrete Metric Projections

`PaperLib.Optimization.FirstOrder.SemismoothProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemismoothProjection.lean) · 34 public theorems · 11 definitions · 1,108 lines

Explicit generalized Jacobians, symmetry and PSD (`0 ≤ ⟪M v, v⟫ ≤ ‖v‖ ^ 2`) bounds, and strong semismoothness for Euclidean metric projections onto signed cones, boxes, $\ell_\infty$-balls, and Euclidean $\ell_2$ closed balls, together with rank-one and diagonal operator primitives.

**Main declarations**

- Operator primitives: `Optimization.rankOneCLM`, `Optimization.realSign`, `Optimization.diagCLM`, `Optimization.signDiagCLM`, with symmetry, operator-norm bounds, and continuity.
- Signed cones, boxes, and $\ell_\infty$-balls: `Optimization.projSignedCone`, `Optimization.projSignedConeJacobian`, `Optimization.isStronglySemismoothWrtAt_projSignedCone`, `Optimization.projBox`, `Optimization.projBoxJacobian`, `Optimization.isStronglySemismoothWrtAt_projBox`, `Optimization.projLinfBall`, `Optimization.projLinfBallJacobian`, `Optimization.isStronglySemismoothWrtAt_projLinfBall`.
- Euclidean $\ell_2$ closed ball: `Optimization.projClosedBallJacobian`, `Optimization.projClosedBallJacobian_symm_psd`, `Optimization.isCompactUSCAt_projClosedBallJacobian`, `Optimization.hasRightDirDerivAt_projClosedBall`, `Optimization.isStronglySemismoothWrtAt_projClosedBall`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Qi & Sun 1993](https://doi.org/10.1007/bf01581275), *A nonsmooth version of Newton's method*; [Sun & Sun 2005](https://doi.org/10.1007/s10107-005-0577-4), *Strong Semismoothness of the Fischer-Burmeister SDC and SOC Complementarity Functions*; [Sun & Sun 2002](https://doi.org/10.1137/s0036142901393814), *Strong Semismoothness of Eigenvalues of Symmetric Matrices and Its Application to Inverse Eigenvalue Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*


### Undamped Semismooth Newton Root-Finding and Piecewise-Polyhedral Error Bounds

`PaperLib.Optimization.FirstOrder.SemismoothRoot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemismoothRoot.lean) · 38 public theorems · 3 definitions · 987 lines

Domain-agnostic infrastructure for local root-finding of nonsmooth equations `F x = 0`: ratio-free Q-quadratic convergence (`ConvergesQQuadraticallyTo`) with guarded `Filter.limsup` equivalences, Banach perturbation of `IsCompactUSCAt` multifunctions and Qi–Sun local Q-superlinear / Q-quadratic semismooth Newton convergence, the piecewise-affine Robinson–Hoffman polyhedral error bound on bounded sets, and positive plus hypothesis-sharpness examples.

**Main declarations**

- `ConvergesQQuadraticallyTo`, `convergesQQuadraticallyTo_def`, `convergesQQuadraticallyTo_iff`, `ConvergesQQuadraticallyTo.tendsto`, `tendsto_dist_zero`, `eventually_dist_zero_imp`, `convergesQSuperlinearlyTo`, `convergesQLinearlyTo`, `summable_dist`, `unique_limit`, `convergesQQuadraticallyTo_congr`, `convergesQQuadraticallyTo_of_forall_dist_le_mul_sq`, `limsup_dist_div_sq_le_of_eventually_le`, `eventually_dist_le_mul_sq_of_gt_limsup`, `convergesQQuadraticallyTo_iff_limsup_dist_div_sq`.
- `isUnit_clm_iff_bijective`, `isUnit_clm_iff_injective`, `isUnit_clm_iff_ker_eq_bot`, `IsCompactUSCAt.exists_ball_isUnit_and_norm_inverse_le`, `semismoothNewtonStep`, `semismoothNewtonStep_def`, `semismoothNewtonIter`, `semismoothNewtonIter_def`, `semismoothNewtonIter_zero`, `semismoothNewtonIter_succ`, `semismoothNewtonStep_of_eq_zero`, `semismoothNewtonIter_eq_const_of_eq_zero`, `apply_sub_semismoothNewtonStep`, `norm_sub_le_of_apply_sub_eq_neg`, `norm_semismoothNewtonStep_sub_le`, `exists_ball_semismoothNewton_qSuperlinear`, `exists_ball_semismoothNewton_qQuadratic`, `exists_ball_clarkeSemismoothNewton_qSuperlinear`, `exists_ball_clarkeSemismoothNewton_qQuadratic`.
- `exists_piecewiseAffine_polyhedral_error_bound`, `convergesQQuadraticallyTo_dyadic_finTwo`, `not_convergesQQuadraticallyTo_half_pow_sq_finTwo`, `isStronglySemismoothWrtAt_mul_abs_zero`, `semismoothNewtonIter_mul_abs`, `not_exists_clampedRamp_error_bound_univ`, `not_exists_sq_error_bound_Icc`.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Qi & Sun 1993](https://doi.org/10.1007/bf01581275), *A nonsmooth version of Newton's method*; [Mifflin 1977](https://doi.org/10.1137/0315061), *Semismooth and Semiconvex Functions in Constrained Optimization*; [Robinson 1981](https://doi.org/10.1007/bfb0120929), *Some continuity properties of polyhedral multifunctions*


### Simplex and $\ell_1$-Ball Projections, Han–Sun Generalized Jacobians, and Strong Semismoothness

`PaperLib.Optimization.FirstOrder.SemismoothSimplex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SemismoothSimplex.lean) · 72 public theorems · 15 definitions · 1,222 lines

Flags: 1 formalization caveat

Euclidean metric projections onto the standard probability simplex `stdSimplex` and the $\ell_1$-ball `l1Ball L` in `EuclideanSpace ℝ d`, their finite closed-convex piecewise-affine decompositions, the Han–Sun generalized Jacobians (`hsJacobianSimplex`, `hsJacobianL1Ball`), the explicit active-set formula `simplexActiveMatrix x = diagCLM r - (1 / nnz r) • rankOneCLM r r`, symmetry and PSD bounds (`0 ≤ ⟪M v, v⟫ ≤ ‖v‖ ^ 2`), and strong semismoothness with respect to both the Han–Sun and Clarke generalized Jacobians.

**Main declarations**

- Standard simplex: `Optimization.stdSimplex`, `Optimization.projSimplex`, `Optimization.exists_projSimplex_eq_max`, `Optimization.eq_projSimplex_of_eq_max`, `Optimization.lipschitzWith_one_projSimplex`.
- Simplex generalized Jacobian: `Optimization.simplexIndicator`, `Optimization.simplexPieceJacobian`, `Optimization.simplexPiece`, `Optimization.hsJacobianSimplex`, `Optimization.simplexActiveSupport`, `Optimization.simplexActiveMatrix`, `Optimization.simplexActiveMatrix_eq_diag_sub_rankOne`, `Optimization.simplexActiveMatrix_mem_hsJacobianSimplex`, `Optimization.hsJacobianSimplex_symm_psd`, `Optimization.isStronglySemismoothWrtAt_projSimplex`, `Optimization.isStronglySemismoothWrtAt_clarkeJacobian_projSimplex`.
- $\ell_1$-ball projection & generalized Jacobian: `Optimization.l1Ball`, `Optimization.projL1Ball`, `Optimization.eq_projL1Ball_iff`, `Optimization.lipschitzWith_one_projL1Ball`, `Optimization.hsJacobianL1Ball`, `Optimization.hsJacobianL1Ball_of_lt`, `Optimization.hsJacobianL1Ball_of_gt`, `Optimization.projL1BallActiveMatrix`, `Optimization.projL1BallActiveMatrix_mem_hsJacobianL1Ball`, `Optimization.hsJacobianL1Ball_symm_psd`, `Optimization.isStronglySemismoothWrtAt_projL1Ball`, `Optimization.isStronglySemismoothWrtAt_clarkeJacobian_projL1Ball`.

**Sources**: [Clarke 1990](https://doi.org/10.1137/1.9781611971309), *Optimization and Nonsmooth Analysis*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Duchi, Shalev-Shwartz, Singer & Chandra 2008](https://doi.org/10.1145/1390156.1390191), *Efficient projections onto the l1-ball for learning in high dimensions*; [Qi & Sun 1993](https://doi.org/10.1007/bf01581275), *A nonsmooth version of Newton's method*; [Sun & Sun 2005](https://doi.org/10.1007/s10107-005-0577-4), *Strong Semismoothness of the Fischer-Burmeister SDC and SOC Complementarity Functions*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*


### Separable Product-Space Objectives and Network Gradient Bounds

`PaperLib.Optimization.FirstOrder.SeparableNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SeparableNetwork.lean) · 27 public theorems · 3 definitions · 441 lines

This module defines finite-sum separable network objectives (`PaperLib.Optimization.networkCost`), coordinatewise network gradient fields (`PaperLib.Optimization.networkGrad`), and consensus-anchored shifted network gradient differences (`PaperLib.Optimization.networkGradDiff`) on the `ℓ²` product space `PiLp 2 (fun _ : ι ↦ H)`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.networkCost`: aggregate cost `∑ i, f i (x i)` over a finite index type.
- `PaperLib.Optimization.networkGrad`: aggregate gradient `WithLp.toLp 2 (fun i ↦ g i (x i))`.
- `PaperLib.Optimization.networkGradDiff`: shifted gradient difference `WithLp.toLp 2 (fun i ↦ g i (y i + x₀) - g i x₀)` anchored at a consensus point `x₀`.

**Main results**

- `PaperLib.Optimization.lipschitzWith_networkGrad`: global Lipschitz bound for `networkGrad` from uniformly bounded coordinatewise Lipschitz constants.
- `PaperLib.Optimization.hasGradientAt_networkCost`: aggregate Hilbert gradient of `networkCost`.
- `PaperLib.Optimization.convexOn_networkCost`, `PaperLib.Optimization.strongConvexOn_networkCost`: preservation of convexity and strong convexity on `PiLp 2`.
- `PaperLib.Optimization.mul_norm_sq_le_inner_networkGradDiff`, `PaperLib.Optimization.norm_sq_networkGradDiff_le_mul_inner`: global strong-monotonicity and Baillon–Haddad cocoercivity bounds for `networkGradDiff`.
- `PaperLib.Optimization.exists_networkGradDiff_cocoercive_on_closedBall`, `PaperLib.Optimization.exists_networkGradDiff_lipschitz_on_isCompact`: local closed-ball cocoercivity (in finite dimension) and compact-set Lipschitz bounds for `networkGradDiff`.

**Literature-linked results**

- *theorem, close match* — Algebraic identities, Lipschitz continuity, Hilbert gradients, convexity and strong convexity preservation, and global/local cocoercivity bounds for separable network objectives. (27 declarations; Nesterov 2014; Beck 2017; Bauschke & Combettes 2017)

**Sources**: [Nesterov 2014](https://openalex.org/W3141595720), *Introductory Lectures on Convex Optimization: A Basic Course*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Separable Extended-Real Proximal Operators and Blockwise Smoothness on `PiLp 2`

`PaperLib.Optimization.FirstOrder.SeparableProximal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SeparableProximal.lean) · 26 public theorems · 1 definitions · 678 lines

Coordinatewise factorization of extended-real regularizers, subdifferentials, Moreau–Yosida resolvents, proximal operators, proximal-gradient steps, and gradient mappings on finite Hilbert direct sums `PiLp 2 E`, together with global-from-block Lipschitz gradient bounds and directional blockwise smoothness estimates.

**Main declarations**

- **Separable sum functional**: `Optimization.separableSum`, `Optimization.separableSum_def`, `Optimization.separableSum_apply`, `Optimization.separableSum_ne_bot`, `Optimization.separableSum_ne_top_iff`, `Optimization.toReal_separableSum`, `Optimization.isProper_separableSum`, `Optimization.lowerSemicontinuous_separableSum`, `Optimization.convex_epigraph_separableSum`, `Optimization.separableSum_blockInsert_sub`.
- **Coordinatewise proximal factorization**: `Optimization.mem_subdifferential_separableSum_iff`, `Optimization.mem_moreauYosidaResolvent_separableSum_iff`, `Optimization.proximalMap_separableSum`, `Optimization.proximalMap_separableSum_apply`, `Optimization.proxGradStep_separableSum_apply`, `Optimization.proxGradStep_separableSum_zero_apply`, `Optimization.proxGradStep_separableSum_apply_of_ne_top`, `Optimization.gradMapping_separableSum_apply`, `Optimization.gradMapping_separableSum_apply_of_pos`, `Optimization.norm_sq_gradMapping_separableSum`, `Optimization.norm_sq_gradMapping_separableSum_of_pos`, `Optimization.blockInsert_proxGradStep_eq_add_blockEmbedCLM`.
- **Blockwise and global smoothness**: `Optimization.lipschitzWith_grad_of_blockSmooth`, `Optimization.lipschitzWith_of_blockSmooth`, `Optimization.hasFDerivAt_blockInsert_comp`, `Optimization.hasDerivAt_add_smul_blockEmbedCLM`, `Optimization.blockInsert_apply_le_add_inner_add_div_norm_sq`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Combettes & Wajs 2005](https://doi.org/10.1137/050626090), *Signal Recovery by Proximal Forward-Backward Splitting*


### Sign-Momentum First-Order Updates, Exponential Moving Averages, and Static Regret

`PaperLib.Optimization.FirstOrder.SignMomentum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SignMomentum.lean) · 60 public theorems · 11 definitions · 868 lines

Flags: 1 formalization caveat

Foundational theory for sign-based first-order optimization with momentum (Signum and Lion-style sign-momentum updates), coordinatewise exponential moving averages, and online convex optimization static regret bounds on `EuclideanSpace ℝ (Fin d)`:

1. **Scalar sign identities and quadratic bounds**: unit magnitude `|Real.sign x| ≤ 1`, polar decomposition `|x| * Real.sign x = x` and `Real.sign x * x = |x|`, positive-denominator sign invariance `Real.sign (x / c) = Real.sign x` (`0 < c`), and the interpolated sign-momentum quadratic bound `(s₁ + γ * s₂) ^ 2 ≤ (1 + |γ|) ^ 2`.
2. **Coordinatewise exponential moving averages**: `Optimization.emaStep` and 1-based rollout `Optimization.emaRollout` over an arbitrary index type `ι : Type*`, constant-input and bias-corrected formulas (`Optimization.emaRollout_const`, `Optimization.emaHat_const`), geometric-series expansion (`Optimization.emaRollout_const_decay_eq_sum`), and bounded-gradient envelopes (`Optimization.abs_emaRollout_le`).
3. **Signum first-order optimizer**: hyperparameter bundle `Optimization.SignumParams` with admissibility `Optimization.SignumParams.IsAdmissible` (`0 < lr`, `0 ≤ beta1 < 1`) and decoupled weight decay, optimizer state `Optimization.SignumState`, bias-corrected moment `Optimization.signumFirstMomentHat`, transition `Optimization.signumStep`, rollout `Optimization.signumRollout`, bias-correction sign invariance (`Optimization.sign_signumFirstMomentHat_eq`), zero-gradient stationarity (`Optimization.signumStep_params_of_zero`), and coordinate step bounds (`Optimization.abs_signumStep_params_sub_le`).
4. **Online convex optimization static regret and summation by parts**: `Optimization.staticRegret`, Euclidean coordinatewise convexity and linearized regret bounds (`Optimization.sub_le_sum_gradient_mul`, `Optimization.staticRegret_le_sum_gradient_mul`) via `TauCeti.Analysis.Convex.Differentiability`'s `ConvexOn.inner_gradient_sub_le`, harmonic inverse-square-root, square-root, and geometric tail bounds (`Optimization.sum_inv_sqrt_le`, `Optimization.sum_sqrt_Icc_le`, `Optimization.sum_pow_Icc_le`), and exact summation-by-parts identities and upper bounds for weighted squared-distance telescoping under both monotone and non-monotone weights (`Optimization.sum_weighted_sq_sub_eq`, `Optimization.sum_weighted_sq_sub_le_of_nonneg`, `Optimization.sum_weighted_sq_sub_le_of_monotone`, `Optimization.sum_weighted_sq_sub_le_variation`).
5. **Positive, negative, and sharpness witnesses**: admissibility witnesses, EMA blowup when `1 < β t`, nonconvex violation of the coordinatewise gradient inequality, and failure of telescoping when preconditioning weights are non-monotone.

**Main declarations**

- **Scalar sign lemmas**: `Optimization.abs_sign_le_one`, `Optimization.abs_mul_sign_self`, `Optimization.sign_mul_self_eq_abs`, `Optimization.sign_div_pos`, `Optimization.sign_add_mul_sign_sq_le`.
- **Exponential moving averages**: `Optimization.emaStep`, `Optimization.emaStep_def`, `Optimization.emaStep_apply`, `Optimization.emaRollout`, `Optimization.emaRollout_def`, `Optimization.emaRollout_zero`, `Optimization.emaRollout_succ`, `Optimization.emaRollout_const`, `Optimization.emaHat_const`, `Optimization.emaRollout_const_decay_eq_sum`, `Optimization.abs_emaRollout_le`.
- **Signum optimizer**: `Optimization.SignumParams`, `Optimization.SignumParams.IsAdmissible`, `Optimization.SignumParams.isAdmissible_iff`, `Optimization.SignumParams.IsAdmissible.lr_pos`, `Optimization.SignumParams.IsAdmissible.beta1_nonneg`, `Optimization.SignumParams.IsAdmissible.beta1_lt_one`, `Optimization.signumDefaultParams`, `Optimization.signumDefaultParams_def`, `Optimization.signumDefaultParams_isAdmissible`, `Optimization.SignumState`, `Optimization.SignumState.init`, `Optimization.SignumState.init_def`, `Optimization.signumFirstMomentHat`, `Optimization.signumFirstMomentHat_def`, `Optimization.signumStep`, `Optimization.signumStep_def`, `Optimization.signumStep_params_eq_hat`, `Optimization.signumRollout`, `Optimization.signumRollout_add`, `Optimization.sign_signumFirstMomentHat_eq`, `Optimization.sign_signumFirstMomentHat_signumStep_eq`, `Optimization.signumStep_params_of_zero`, `Optimization.signumStep_params_of_zero_of_weightDecay_zero`, `Optimization.abs_signumStep_params_sub_le`, `Optimization.signumRollout_init_firstMoment_eq_emaRollout`.
- **Static regret & summation by parts**: `Optimization.staticRegret`, `Optimization.staticRegret_def`, `Optimization.staticRegret_zero`, `Optimization.staticRegret_succ`, `Optimization.sub_le_sum_gradient_mul`, `Optimization.staticRegret_le_sum_gradient_mul`, `Optimization.sum_inv_sqrt_le`, `Optimization.sum_sqrt_Icc_le`, `Optimization.sum_pow_Icc_le`, `Optimization.sum_weighted_sq_sub_eq`, `Optimization.sum_weighted_sq_sub_le_of_nonneg`, `Optimization.sum_weighted_sq_sub_le_of_monotone`, `Optimization.sum_weighted_sq_sub_le_variation`.
- **Witnesses**: `Optimization.exists_signumParams_isAdmissible`, `Optimization.not_signumParams_isAdmissible_lr_zero`, `Optimization.exists_emaRollout_exceeds_of_beta_gt_one`, `Optimization.exists_nonconvex_violates_gradient_ineq`, `Optimization.exists_nonmonotone_weights_exceeds_telescoping`.

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Polyak 1964](https://doi.org/10.1016/0041-5553(64)90137-5), *Some methods of speeding up the convergence of iteration methods*; [Bubeck 2015](https://doi.org/10.1561/2200000050), *Convex Optimization: Algorithms and Complexity*


### Silver Stepsize Schedule and Exact Sublinear Convergence

`PaperLib.Optimization.FirstOrder.SilverStepsize` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SilverStepsize.lean) · 46 public theorems · 7 definitions · 975 lines

Coordinate-free convergence theory for the Silver Stepsize Schedule of Altschuler and Parrilo applied to unconstrained gradient descent on convex `1`-smooth (and rescaled `L`-smooth) objectives over arbitrary real inner product spaces:

1. **Silver ratio and recursive schedule (`Optimization.silverRatio`, `Optimization.silverStep`)**: the silver ratio `ρ := 1 + √2` (`silverRatio ^ 2 = 2 * silverRatio + 1`), recursive dyadic stepsize schedule `π_1 = [√2]`, `π_{k + 1} = [π_k, 1 + ρ^{k - 1}, π_k]`, positivity, and exact block-sum identities.
2. **Gradient descent and interpolation (`Optimization.gdIter`, `Optimization.bregman_sub_half_norm_grad_sq_nonneg`)**: discrete gradient descent iterates and the convex `1`-smoothness interpolation inequality.
3. **Silver Stepsize Lyapunov inequality and convergence (`Optimization.silverStepsize_lyapunov_nonneg`, `Optimization.silverStepsize_gd_sub_le`, `Optimization.silverStepsize_gd_sub_le_of_hasLipschitzGrad`)**: inductive Lyapunov certificate and exact `1 / (4 * ρ ^ k - 2)` suboptimality rate.
4. **Nontrivial witnesses and Huber sharpness (`Optimization.huber`, `Optimization.silverStepsize_quadratic_witness`, `Optimization.silverStepsize_huber_sharpness_witness`, `Optimization.exists_not_silverStepsize_gd_sub_le_of_nonconvex`)**: quadratic witness on `[Nontrivial E]`, exact Huber sharpness at `k = 1`, and a `1`-smooth nonconvex counterexample.

**Main declarations**

- **Silver schedule**: `Optimization.silverRatio`, `Optimization.silverRatio_def`, `Optimization.silverRatio_pos`, `Optimization.two_lt_silverRatio`, `Optimization.silverRatio_sq`, `Optimization.silverStep`, `Optimization.silverStep_def`, `Optimization.silverStep_zero`, `Optimization.silverStep_one`, `Optimization.silverStep_one_zero`, `Optimization.silverStep_one_of_ne_zero`, `Optimization.silverStep_succ_lt`, `Optimization.silverStep_succ_mid`, `Optimization.silverStep_succ_mirror`, `Optimization.silverStep_succ_shift`, `Optimization.silverStep_eq_zero_of_le`, `Optimization.silverStep_pos`, `Optimization.silverStep_nonneg`, `Optimization.sum_silverStep_range`, `Optimization.sum_silverStep_Ico`.
- **Gradient descent & rate**: `Optimization.gdIter`, `Optimization.gdIter_def`, `Optimization.gdIter_zero`, `Optimization.gdIter_succ`, `Optimization.gdIter_congr`, `Optimization.gdIter_add`, `Optimization.sum_Ico_smul_grad_gdIter`, `Optimization.bregman_sub_half_norm_grad_sq_nonneg`, `Optimization.silverStepsize_lyapunov_nonneg`, `Optimization.silverStepsize_gd_sub_le`, `Optimization.silverStepsize_gd_sub_le_of_hasLipschitzGrad`.
- **Huber & witnesses**: `Optimization.huber`, `Optimization.huber_def`, `Optimization.huber_of_abs_le`, `Optimization.huber_of_lt_abs`, `Optimization.huber_neg`, `Optimization.huber_zero`, `Optimization.huber_nonneg`, `Optimization.isMinOn_huber_zero`, `Optimization.huberDeriv`, `Optimization.huberDeriv_def`, `Optimization.hasDerivAt_huber`, `Optimization.monotone_huberDeriv`, `Optimization.convexOn_huber`, `Optimization.hasLipschitzGrad_huber`, `Optimization.silverStepsize_quadratic_witness`, `Optimization.silverStepsize_huber_sharpness_witness`, `Optimization.exists_not_silverStepsize_gd_sub_le_of_nonconvex`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Altschuler & Parrilo 2024](https://doi.org/10.1007/s10107-024-02164-2), *Acceleration by stepsize hedging: Silver Stepsize Schedule for smooth convex optimization*; [Altschuler & Parrilo 2024](https://doi.org/10.1145/3708502), *Acceleration by Stepsize Hedging: Multi-Step Descent and the Silver Stepsize Schedule*; [Taylor, Hendrickx & Glineur 2016](https://doi.org/10.1007/s10107-016-1009-3), *Smooth strongly convex interpolation and exact worst-case performance of first-order methods*


### Simplex Mirror Potentials, Essential Smoothness, Three-Point Inequality, and Trajectory Bounds

`PaperLib.Optimization.FirstOrder.SimplexMirror` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SimplexMirror.lean) · 64 public theorems · 11 definitions · 1,063 lines

This module develops the finite-dimensional simplex mirror-map theory on `A → ℝ` for a finite nonempty index type `A`:

1. **Canonical domains, `ℓ₁` / `ℓ_∞` dual norms, and essential smoothness**: the unit hypercube `Optimization.simplexUnitHypercube A = [0, 1]^A` containing `{p : A → ℝ | ProbabilityTheory.IsProbDist p}`, the `ℓ₁` vector norm `Optimization.l1VecNorm`, coordinate vertices `Optimization.simplexUnitVec`, the gradient sup-norm `Optimization.gradInfNorm` equivalent to `‖fderiv ℝ f p‖`, the essential smoothness predicate `Optimization.IsSimplexMirror`, intrinsic/topological interior coincidence, Bregman nonnegativity, and the uniform simplex potential bound `Optimization.simplexMirrorBound`.
2. **Bregman mirror subproblem, interior preservation, and three-point inequality**: the mirror proximal objective `Optimization.simplexMirrorObj` and minimizer predicate `Optimization.IsSimplexMirrorStep`, existence of a minimizer on the compact simplex via lower semicontinuity, forced interiority of every minimizer by boundary-steepness contradiction, and the simplex three-point descent inequality (`Optimization.IsSimplexMirror.IsSimplexMirrorStep.three_point_le`).
3. **`ℓ₁` strong convexity, uniqueness, and vertex-divergence local Lipschitz bound**: `ℓ₁` strong convexity `Optimization.IsSimplexStrongConvex`, quadratic Bregman lower bound, uniqueness of the mirror step, and the local Lipschitz bound controlled by vertex Bregman divergences (`Optimization.IsSimplexMirror.abs_sub_le_of_bregmanDivergence_vertex_le`).
4. **Concrete witnesses**: positive witness `Optimization.halfSqNormMirror` satisfying `IsSimplexMirror` and `(Fintype.card A : ℝ)⁻¹`-strong convexity, and negative boundary-flatness counterexample `Optimization.not_isSimplexMirror_zero_sub_nonneg` on `Fin 2`.

**Main declarations**

- `Optimization.simplexUnitHypercube`, `_def`, `mem_simplexUnitHypercube_iff`, `convex_simplexUnitHypercube`, `isProbDist_subset_simplexUnitHypercube`, `interior_simplexUnitHypercube_nonempty`.
- `Optimization.l1VecNorm`, `_def`, `_eq_norm_toLp`, `_nonneg`, `_zero`, `_neg`, `_sub_comm`, `_add_le`, `_eq_zero_iff`, `_of_isProbDist`, `abs_sum_mul_le_l1VecNorm_mul_norm`, `abs_sum_sub_mul_le_l1VecNorm_mul_norm`.
- `Optimization.simplexUnitVec`, `_def`, `_apply_self`, `_apply_ne`, `_eq_pi_single`, `isProbDist_simplexUnitVec`, `sum_smul_simplexUnitVec`.
- `Optimization.gradInfNorm`, `_def`, `_nonneg`, `_le_norm_fderiv`, `norm_fderiv_le_card_mul_gradInfNorm`, `tendsto_gradInfNorm_iff_tendsto_norm_fderiv`.
- `Optimization.IsSimplexMirror`, `isSimplexMirror_{def,iff,iff_gradInfNorm}`, `IsSimplexMirror.{convex_effDom,convexOn_toReal,continuousOn_toReal_interior}`, `IsSimplexMirror.{intrinsicInterior_effDom_eq_interior,mem_effDom_of_isProbDist}`, `IsSimplexMirror.{bregmanDivergence_nonneg,mirrorBound_nonneg,abs_toReal_le_mirrorBound}`, `Optimization.simplexMirrorBound`, `simplexMirrorBound_def`.
- `Optimization.simplexMirrorObj`, `_def`, `isMaxOn_neg_simplexMirrorObj_iff`, `Optimization.IsSimplexMirrorStep`, `isSimplexMirrorStep_{def,iff,iff_isMaxOn}`, `IsSimplexMirror.exists_isSimplexMirrorStep`, `IsSimplexMirror.IsSimplexMirrorStep.{mem_interior_effDom,three_point_le}`.
- `Optimization.IsSimplexStrongConvex`, `isSimplexStrongConvex_{def,iff}`, `IsSimplexStrongConvex.bregmanDivergence_ge`, `IsSimplexMirrorStep.eq_of_isSimplexStrongConvex`, `IsSimplexMirror.{toReal,abs}_sub_le_of_bregmanDivergence_vertex_le`.
- `Optimization.halfSqNormMirror`, `_def`, `toReal_halfSqNormMirror`, `isSimplexMirror_halfSqNormMirror`, `isSimplexStrongConvex_halfSqNormMirror`, `not_isSimplexMirror_zero_sub_nonneg`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Bregman 1967](https://doi.org/10.1016/0041-5553(67)90040-7), *The relaxation method of finding the common point of convex sets and its application to the solution of problems in convex programming*; [Beck & Teboulle 2003](https://doi.org/10.1016/s0167-6377(02)00231-6), *Mirror descent and nonlinear projected subgradient methods for convex optimization*; [Bubeck 2015](https://doi.org/10.1561/2200000050), *Convex Optimization: Algorithms and Complexity*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*


### Simplex Mixture Log-Likelihood, First-Order KKT Optimality, and Uniqueness

`PaperLib.Optimization.FirstOrder.SimplexMixture.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SimplexMixture/Basic.lean) · 51 public theorems · 7 definitions · 922 lines

Flags: 3 formalization caveats

Foundational theory for maximizing weighted mixture log-likelihoods `L(p) = ∑ i, w i * log (∑ j, p j * K i j)` over `{p : ι → ℝ | IsProbDist p}`:

1. **Simplex geometry**: convexity, compactness, and closedness of `{p : ι → ℝ | IsProbDist p}` bridged from `TauCeti`'s `Convexity.StdSimplex`.
2. **Mixture functionals and derivatives**: `linearResponse`, `mixtureLogLik`, `psiCoord`, `mixtureHessian`, Euler homogeneity `∑ j, p j * psiCoord K w p j = 1`, directional first and second derivatives (`HasDerivAt`), and global concavity (`ConcaveOn`).
3. **KKT equivalence, level-set compactness, and uniqueness**: 4-way `List.TFAE` between maximality, variational inequality, `IsMixtureKKT`, and `∀ j, psiCoord K w p j ≤ 1`; compactness of `ascentLevelSet`; existence; and uniqueness under weighted injectivity or strict negative definiteness of `mixtureHessian` on `{u | ∑ j, u j = 0}`.
4. **Nontrivial binary witnesses**: positive and negative KKT witnesses on `Fin 2` via `diagMixKernel` and `ProbabilityTheory.binaryPrior`.

**Main definitions**

- `PaperLib.Optimization.SimplexMixture.linearResponse`, `PaperLib.Optimization.SimplexMixture.mixtureLogLik`, `PaperLib.Optimization.SimplexMixture.psiCoord`, `PaperLib.Optimization.SimplexMixture.mixtureHessian`, `PaperLib.Optimization.SimplexMixture.IsMixtureKKT`, `PaperLib.Optimization.SimplexMixture.ascentLevelSet`.
- `PaperLib.Optimization.SimplexMixture.diagMixKernel`.

**Main results**

- `PaperLib.Optimization.SimplexMixture.convex_isProbDist`, `PaperLib.Optimization.SimplexMixture.isCompact_isProbDist`, `PaperLib.Optimization.SimplexMixture.isClosed_isProbDist`.
- `PaperLib.Optimization.SimplexMixture.sum_mul_psiCoord_eq_one`, `PaperLib.Optimization.SimplexMixture.hasDerivAt_mixtureLogLik_line`, `PaperLib.Optimization.SimplexMixture.hasDerivAt_weighted_sum_psiCoord_line`, `PaperLib.Optimization.SimplexMixture.concaveOn_mixtureLogLik`, `PaperLib.Optimization.SimplexMixture.mixtureLogLik_sub_le_weighted_sum`.
- `PaperLib.Optimization.SimplexMixture.isMixtureKKT_tfae`, `PaperLib.Optimization.SimplexMixture.isCompact_ascentLevelSet`, `PaperLib.Optimization.SimplexMixture.exists_isMixtureKKT_and_isMaxOn`, `PaperLib.Optimization.SimplexMixture.eq_of_isMixtureKKT_of_injective`, `PaperLib.Optimization.SimplexMixture.existsUnique_isMixtureKKT_of_injective`.
- `PaperLib.Optimization.SimplexMixture.isMixtureKKT_diagMixKernel_half`, `PaperLib.Optimization.SimplexMixture.not_isMixtureKKT_diagMixKernel_third`, `PaperLib.Optimization.SimplexMixture.exists_nontrivial_isMixtureKKT`, `PaperLib.Optimization.SimplexMixture.exists_nontrivial_not_isMixtureKKT`.

**Sources**: [McLachlan & Peel 2000](https://doi.org/10.1002/0471721182), *Finite Mixture Models*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Lindsay 1983](https://doi.org/10.1214/aos/1176346059), *The Geometry of Mixture Likelihoods: A General Theory*; [Wu 1983](https://doi.org/10.1214/aos/1176346060), *On the Convergence Properties of the EM Algorithm*


### Peters–Walker Multiplicative Iteration, KL–Pinsker Ascent, and Spectral Contraction

`PaperLib.Optimization.FirstOrder.SimplexMixture.MultiplicativeIter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SimplexMixture/MultiplicativeIter.lean) · 46 public theorems · 8 definitions · 1,130 lines

Flags: 1 formalization caveat

Multiplicative iteration, EM/KL–Pinsker monotonicity, and weighted spectral contraction for simplex mixture log-likelihood maximization built on `PaperLib.Optimization.FirstOrder.SimplexMixture.Basic`, `TauCeti.InformationTheory.KullbackLeibler.Finite`, and `TauCeti.InformationTheory.KullbackLeibler.Pinsker`:

1. **Peters–Walker multiplicative map (`psiBar`, `psiBarIter`)**: simplex invariance, active positive-response invariance, interior invariance, continuity, and KKT fixed-point equivalence.
2. **KL–Pinsker bridge and EM ascent**: exact bridge between discrete relative entropy on `IsProbDist.toPMF.toMeasure` and `TauCeti.klDiv_eq_ofReal_sum_log_singleton` / `TauCeti.two_mul_sq_measureReal_sub_le_klDiv`, KL lower bound for `psiBar`, strict likelihood ascent whenever `psiBar K w p ≠ p`, and vanishing step size `‖p_{s+1} - p_s‖ → 0`.
3. **Peters–Walker Jacobian and weighted spectral contraction**: Fréchet derivative `Id - Q` on `zeroSumSubspace ι`, `petersWalkerQ` invariance, `weightedInner` symmetry, Rayleigh spectrum contained in `[0, 1]` via exact Fisher sum-of-squares decomposition, and strict contraction `ρ ∈ [0, 1)` under weighted injectivity of `linearResponse K` on `zeroSumSubspace ι`.

**Main definitions**

- `PaperLib.Optimization.SimplexMixture.psiBar`, `PaperLib.Optimization.SimplexMixture.psiBarIter`.
- `PaperLib.Optimization.SimplexMixture.zeroSumSubspace`, `PaperLib.Optimization.SimplexMixture.weightedInner`, `PaperLib.Optimization.SimplexMixture.petersWalkerQLinear`, `PaperLib.Optimization.SimplexMixture.petersWalkerQ`.

**Main results**

- `PaperLib.Optimization.SimplexMixture.isProbDist_psiBar`, `PaperLib.Optimization.SimplexMixture.linearResponse_psiBar_pos`.
- `PaperLib.Optimization.SimplexMixture.klDiv_toPMF_toMeasure_eq_ofReal_sum`, `PaperLib.Optimization.SimplexMixture.two_mul_sq_sub_le_sum_mul_log_div`, `PaperLib.Optimization.SimplexMixture.two_mul_sq_psiBar_sub_le_mixtureLogLik_sub`, `PaperLib.Optimization.SimplexMixture.mixtureLogLik_lt_mixtureLogLik_psiBar_of_ne`, `PaperLib.Optimization.SimplexMixture.tendsto_psiBarIter_succ_sub_zero`.
- `PaperLib.Optimization.SimplexMixture.hasFDerivAt_psiBar_of_psiCoord_eq_one`, `PaperLib.Optimization.SimplexMixture.weightedInner_id_sub_petersWalkerQ_mem_Icc`, `PaperLib.Optimization.SimplexMixture.exists_lt_one_weightedInner_id_sub_petersWalkerQ_le`.

**Sources**: [McLachlan & Peel 2000](https://doi.org/10.1002/0471721182), *Finite Mixture Models*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Peters, Jr. & Walker 1978](https://doi.org/10.1137/0135032), *An Iterative Procedure for Obtaining Maximum-Likelihood Estimates of the Parameters for a Mixture of Normal Distributions*; [Lindsay 1983](https://doi.org/10.1214/aos/1176346059), *The Geometry of Mixture Likelihoods: A General Theory*; [Wu 1983](https://doi.org/10.1214/aos/1176346060), *On the Convergence Properties of the EM Algorithm*


### Zangwill Global Convergence, Boundary Zero Convergence, and Hybrid Alternating Ascent

`PaperLib.Optimization.FirstOrder.SimplexMixture.Zangwill` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SimplexMixture/Zangwill.lean) · 28 public theorems · 3 definitions · 1,076 lines

Global convergence theory for simplex mixture log-likelihood maximization built on `PaperLib.Optimization.FirstOrder.SimplexMixture.Basic` and `PaperLib.Optimization.FirstOrder.SimplexMixture.MultiplicativeIter`:

1. **Zangwill global convergence theorems**: general set-valued (`zangwill_clusterPt_of_isCompact`) and continuous (`zangwill_clusterPt_of_continuousOn`, `zangwill_tendsto_of_isCompact`) Zangwill theorems on compact sets in arbitrary/Hausdorff topological spaces.
2. **Discrete Ostrowski convergence and Peters–Walker global convergence**: discrete ball-locking for finite cluster sets (`tendsto_of_isCompact_dist_tendsto_zero_of_finite_clusterPt`), boundary zero convergence to `IsMixtureKKT`, finiteness of `psiBar` fixed points under injectivity, and full convergence of `psiBarIter`.
3. **Continuous boundary-escaping ascent and hybrid alternating iteration**: `simplexAscentStep` with quantitative quadratic ascent bound and strict increase outside `IsMixtureKKT`, and global convergence of `hybridAlternatingIter` from arbitrary active-positive distributions (including simplex boundary faces).
4. **Nontrivial binary contraction and boundary-escape witnesses**: explicit `8 / 9` contraction on `diagMixKernel`, convergence of `psiBarIter` to the boundary optimum `(1, 0)` of `boundaryMixKernel`, boundary trap `(0, 1)` of pure `psiBarIter`, and escape of `hybridAlternatingIter`.

**Main definitions**

- `PaperLib.Optimization.SimplexMixture.simplexAscentStep`: continuous boundary-escaping projected gradient ascent step on the probability simplex.
- `PaperLib.Optimization.SimplexMixture.hybridAlternatingIter`: alternating hybrid iteration applying `simplexAscentStep` on even steps and `psiBar` on odd steps.
- `PaperLib.Optimization.SimplexMixture.boundaryMixKernel`: asymmetric binary mixture kernel `[[2, 1], [3, 1]]` with boundary KKT optimum `(1, 0)` and non-KKT fixed point `(0, 1)`.

**Main results**

- `PaperLib.Optimization.SimplexMixture.zangwill_clusterPt_of_isCompact`, `PaperLib.Optimization.SimplexMixture.zangwill_clusterPt_of_continuousOn`, `PaperLib.Optimization.SimplexMixture.zangwill_tendsto_of_isCompact`, `PaperLib.Optimization.SimplexMixture.tendsto_of_isCompact_dist_tendsto_zero_of_finite_clusterPt`.
- `PaperLib.Optimization.SimplexMixture.isMixtureKKT_of_tendsto_psiBarIter`, `PaperLib.Optimization.SimplexMixture.finite_fixedPoints_psiBar`, `PaperLib.Optimization.SimplexMixture.exists_tendsto_psiBarIter_fixedPoint`, `PaperLib.Optimization.SimplexMixture.tendsto_psiBarIter_of_pos`.
- `PaperLib.Optimization.SimplexMixture.continuousOn_simplexAscentStep`, `PaperLib.Optimization.SimplexMixture.isProbDist_simplexAscentStep`, `PaperLib.Optimization.SimplexMixture.linearResponse_simplexAscentStep_pos_and_ge`, `PaperLib.Optimization.SimplexMixture.mixtureLogLik_lt_simplexAscentStep_of_not_isMixtureKKT`, `PaperLib.Optimization.SimplexMixture.mapClusterPt_isMixtureKKT_hybridAlternatingIter_even`, `PaperLib.Optimization.SimplexMixture.tendsto_hybridAlternatingIter_of_injective`.
- `PaperLib.Optimization.SimplexMixture.diagMixKernel_half_id_sub_petersWalkerQ`, `PaperLib.Optimization.SimplexMixture.isMixtureKKT_boundaryMixKernel_one`, `PaperLib.Optimization.SimplexMixture.psiBarIter_boundaryMixKernel_zero`, `PaperLib.Optimization.SimplexMixture.tendsto_psiBarIter_boundaryMixKernel_half`, `PaperLib.Optimization.SimplexMixture.tendsto_hybridAlternatingIter_boundaryMixKernel_zero`.

**Sources**: [McLachlan & Peel 2000](https://doi.org/10.1002/0471721182), *Finite Mixture Models*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Wu 1983](https://doi.org/10.1214/aos/1176346060), *On the Convergence Properties of the EM Algorithm*; [Lindsay 1983](https://doi.org/10.1214/aos/1176346059), *The Geometry of Mixture Likelihoods: A General Theory*


### Slant Differentiability, Calculus Rules, and Box-Projection Slanting Derivatives

`PaperLib.Optimization.FirstOrder.SlantDifferentiability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SlantDifferentiability.lean) · 59 public theorems · 5 definitions · 1,329 lines

Foundational theory of slant differentiability (Chen–Nashed–Qi; Hintermüller–Ito–Kunisch) on real normed spaces:

1. **Definitions, equivalences, and congruence**: `Optimization.HasSlantFuncAt`, `Optimization.IsSlantlyDifferentiableAt`, `Optimization.HasSlantFuncOn`, and `Optimization.IsSlantlyDifferentiableOn`, with `_def`/`_iff` API, eventual-bound and little-$o$ characterizations (`Optimization.hasSlantFuncAt_iff_eventually`, `Optimization.hasSlantFuncAt_iff_isLittleO`), local congruence, and monotonicity on sets.
2. **Differentiability, semismoothness, and calmness bridges**: bridges with Fréchet differentiability under continuity of the slanting function (`Optimization.hasSlantFuncAt_of_hasFDerivAt`, `Optimization.HasSlantFuncAt.hasFDerivAt_of_continuousAt`, `Optimization.hasSlantFuncOn_fderiv_of_contDiffOn`), the embedding from multifunction-relative semismoothness (`Optimization.IsSemismoothWrtAt.hasSlantFuncAt`), and local calmness (`VariationalAnalysis.IsMapCalmAt` / `VariationalAnalysis.IsMapCalmAtWith`) and continuity from locally bounded slanting functions (`Optimization.HasSlantFuncAt.calm_of_locallyBounded`, `Optimization.HasSlantFuncAt.isMapCalmAtWith`, `Optimization.HasSlantFuncAt.isMapCalmAt`, `Optimization.HasSlantFuncAt.continuousAt_of_locallyBounded`).
3. **Algebraic, product, and chain-rule calculus**: constant, continuous linear, affine, sum, negation, difference, scalar multiple, linear post-composition, finite `PiLp 2` block-diagonal, coordinatewise `diagCLM` on `EuclideanSpace ℝ d`, `WithLp 2 (F₁ × F₂)` pairing via `WithLp.inlL` / `WithLp.inrL`, `2 × 2` block pairing via `ContinuousLinearMap.blockOp`, and the general and specialized chain rules (`Optimization.HasSlantFuncAt.comp`, `Optimization.HasSlantFuncAt.comp_of_isMapCalmAt`, `Optimization.HasSlantFuncAt.comp_of_locallyBounded`, `Optimization.HasSlantFuncAt.comp_hasFDerivAt`, `Optimization.HasSlantFuncAt.comp_of_hasFDerivAt`, `Optimization.HasSlantFuncAt.comp_of_hasFDerivAt_of_locallyBounded`).
4. **Box-projection slanting derivatives**: explicit slanting functions for compact scalar box projections `t ↦ max a (min b t)` (`Optimization.hasSlantFuncOn_projIcc_of_branch`, `Optimization.hasSlantFuncOn_projIcc`), extended-real scalar box projections (`Optimization.hasSlantFuncOn_extendedScalarBoxProj`), and Euclidean box projections (`Optimization.hasSlantFuncOn_projBox`, `Optimization.hasSlantFuncOn_extendedEuclideanBoxProj`).
5. **Positive witnesses, sharpness counterexamples, and pointwise calmness converse**: positive nondifferentiable box-projection witnesses on `ℝ` and `EuclideanSpace ℝ (Fin 2)`, an unbounded indicator slanting-function counterexample refuting unguarded continuity at a point (`Optimization.exists_hasSlantFuncAt_not_continuousAt_indicator`), a global `1`-Lipschitz staircase map failing `IsSlantlyDifferentiableOn` on every open neighborhood of `0` (`Optimization.exists_lipschitzWith_not_isSlantlyDifferentiableOn`), and the Hahn–Banach pointwise calmness converse (`Optimization.exists_locallyBounded_hasSlantFuncAt_of_calm`, `Optimization.exists_locallyBounded_hasSlantFuncAt_of_isMapCalmAt`).

**Main declarations**

- **Core definitions & API**: `Optimization.HasSlantFuncAt`, `Optimization.IsSlantlyDifferentiableAt`, `Optimization.HasSlantFuncOn`, `Optimization.IsSlantlyDifferentiableOn`, `Optimization.hasSlantFuncAt_iff_eventually`, `Optimization.hasSlantFuncAt_iff_isLittleO`, `Optimization.HasSlantFuncAt.congr_of_eventuallyEq`, `Optimization.HasSlantFuncOn.mono`, `Optimization.IsSlantlyDifferentiableOn.mono`.
- **Bridges & calmness**: `Optimization.hasSlantFuncAt_of_hasFDerivAt`, `Optimization.HasSlantFuncAt.hasFDerivAt_of_continuousAt`, `Optimization.hasSlantFuncOn_fderiv_of_contDiffOn`, `Optimization.isSlantlyDifferentiableOn_of_contDiffOn`, `Optimization.IsSemismoothWrtAt.hasSlantFuncAt`, `Optimization.HasSlantFuncAt.calm_of_locallyBounded`, `Optimization.HasSlantFuncAt.isMapCalmAtWith`, `Optimization.HasSlantFuncAt.isMapCalmAt`, `Optimization.HasSlantFuncAt.continuousAt_of_locallyBounded`.
- **Calculus & products**: `Optimization.hasSlantFuncAt_const`, `Optimization.hasSlantFuncAt_clm`, `Optimization.HasSlantFuncAt.add`, `Optimization.HasSlantFuncAt.neg`, `Optimization.HasSlantFuncAt.sub`, `Optimization.HasSlantFuncAt.const_smul`, `Optimization.HasSlantFuncAt.clm_comp`, `Optimization.hasSlantFuncAt_euclidean_coordwise`, `Optimization.hasSlantFuncAt_withLp_prod`, `Optimization.HasSlantFuncAt.comp`, `Optimization.HasSlantFuncAt.comp_of_isMapCalmAt`, `Optimization.HasSlantFuncAt.comp_hasFDerivAt`, `Optimization.HasSlantFuncAt.comp_of_hasFDerivAt`, `Optimization.HasSlantFuncAt.comp_of_locallyBounded`.
- **Box projections**: `Optimization.hasSlantFuncOn_projIcc_of_branch`, `Optimization.hasSlantFuncOn_projIcc`, `Optimization.hasSlantFuncOn_extendedScalarBoxProj`, `Optimization.hasSlantFuncOn_projBox`, `Optimization.hasSlantFuncOn_extendedEuclideanBoxProj`.
- **Witnesses & converse**: `Optimization.exists_hasSlantFuncOn_projIcc_not_differentiableAt`, `Optimization.exists_hasSlantFuncOn_projBox_fin2_not_differentiableAt`, `Optimization.exists_hasSlantFuncAt_not_continuousAt_indicator`, `Optimization.exists_lipschitzWith_not_isSlantlyDifferentiableOn`, `Optimization.exists_locallyBounded_hasSlantFuncAt_of_calm`, `Optimization.exists_locallyBounded_hasSlantFuncAt_iff_calm`, `Optimization.exists_locallyBounded_hasSlantFuncAt_of_isMapCalmAt`, `Optimization.exists_locallyBounded_hasSlantFuncAt_iff_isMapCalmAt`.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Clarke, Ledyaev, Stern & Wolenski 1998](https://doi.org/10.1007/b97650), *Nonsmooth Analysis and Control Theory*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hintermüller, Ito & Kunisch 2002](https://doi.org/10.1137/s1052623401383558), *The Primal-Dual Active Set Strategy as a Semismooth Newton Method*; [Chen, Qi & Sun 1998](https://doi.org/10.1090/s0025-5718-98-00932-6), *Global and superlinear convergence of the smoothing Newton method and its application to general box constrained variational inequalities*; [Qi 2000](https://doi.org/10.1137/s1052623497324047), *A Regularized Smoothing Newton Method for Box Constrained Variational Inequality Problems with P0-Functions*


### Smooth Convex Descent on Real Hilbert Spaces

`PaperLib.Optimization.FirstOrder.SmoothConvexDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SmoothConvexDescent.lean) · 31 public theorems · 2 definitions · 507 lines

Coordinate-free theory of `β`-smoothness (`Optimization.IsBetaSmoothOn`) for real-valued functions on convex subsets of a real inner product space `E`, defined directly on top of `PaperLib.Optimization.IsLipschitzGradOn` and bridged to `TauCeti.HasLipschitzGrad` and `Optimization.apply_gradDescentStep_le` / `Optimization.hasLipschitzGrad_affineQuadObj`.

**Main declarations**

- **Core predicate & structural API**: `Optimization.IsBetaSmoothOn`, `Optimization.isBetaSmoothOn_def`, `Optimization.isBetaSmoothOn_iff`, `Optimization.isBetaSmoothOn_univ_iff_hasLipschitzGrad`, `Optimization.IsBetaSmoothOn.convex`, `Optimization.IsBetaSmoothOn.isLipschitzGradOn`, `Optimization.IsBetaSmoothOn.nonneg`, `Optimization.IsBetaSmoothOn.hasFDerivAt`, `Optimization.IsBetaSmoothOn.hasGradientAt`, `Optimization.IsBetaSmoothOn.continuousOn_grad`, `Optimization.IsBetaSmoothOn.lipschitz_bound`, `Optimization.IsBetaSmoothOn.mono_const`, `Optimization.IsBetaSmoothOn.mono_set`, `Optimization.IsBetaSmoothOn.of_hasGradientAt`.
- **Descent lemma & gradient descent**: `Optimization.isBetaSmoothOn_descent_lemma`, `Optimization.isBetaSmoothOn_univ_apply_gradDescentStep_le`, `Optimization.isBetaSmoothOn_gradient_step_descent_sharp`, `Optimization.isBetaSmoothOn_gradient_step_descent`, `Optimization.isBetaSmoothOn_gradient_step_le`.
- **Second-order criterion & quadratic forms**: `Optimization.isBetaSmoothOn_of_hasFDerivAt_norm_le`, `Optimization.isBetaSmoothOn_of_hasGradientAt_norm_le`, `Optimization.hasFDerivAt_quadratic_form`, `Optimization.hasGradientAt_quadratic_form`, `Optimization.isBetaSmoothOn_quadratic_form`, `Optimization.isBetaSmoothOn_quadratic_form_on`, `Optimization.opNorm_toEuclideanLin_eq_max_eigenvalue`, `Optimization.isBetaSmoothOn_matrix_quadratic`, `Optimization.isBetaSmoothOn_posDef_matrix_quadratic`.
- **Non-vacuity & sharpness witnesses**: `Optimization.isBetaSmoothOn_scalar_quadratic`, `Optimization.scalar_quadratic_gradient_step_tight`, `Optimization.isBetaSmoothOn_diag2_quadratic`, `Optimization.not_isBetaSmoothOn_diag2_quadratic_of_lt`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Bubeck 2015](https://doi.org/10.1561/2200000050), *Convex Optimization: Algorithms and Complexity*


### Functions of Bounded Curvature and Smooth Strongly Convex Interpolation

`PaperLib.Optimization.FirstOrder.SmoothConvexInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SmoothConvexInterpolation.lean) · 20 public theorems · 3 definitions · 918 lines

Coordinate-free theory of functions of bounded curvature (`Optimization.HasBoundedCurvature`), their subgradient quadratic upper and lower bounds, the exact two-point smooth strongly convex interpolation theorem of Taylor, Hendrickx, and Glineur, and the difference-of-convex descent lemma of Abbaszadehpeivasti, de Klerk, and Zamani on arbitrary real inner product spaces.

**Main declarations**

- `Optimization.HasBoundedCurvature`, `Optimization.hasBoundedCurvature_def`, `Optimization.hasBoundedCurvature_iff`: functions `f : E → ℝ` with minimum curvature `μ` and maximum curvature `L` on a real inner product space `E`.
- `Optimization.HasBoundedCurvature.strongConvexOn`, `Optimization.HasBoundedCurvature.convexOn_half_mul_norm_sq_sub`, `Optimization.HasBoundedCurvature.convexOn_sub_half_mul_norm_sq`, `Optimization.HasBoundedCurvature.mono`, `Optimization.HasBoundedCurvature.neg`, `Optimization.HasBoundedCurvature.comp_add_right`, `Optimization.HasBoundedCurvature.add_const`, `Optimization.hasBoundedCurvature_half_mul_norm_sq`, `Optimization.hasBoundedCurvature_neg_self_iff_hasLipschitzGrad`, `Optimization.hasBoundedCurvature_half_mul_norm_sq_sub_iff`, `Optimization.not_hasBoundedCurvature_half_mul_norm_sq_of_lt`, `Optimization.not_hasBoundedCurvature_half_mul_norm_sq_of_gt`: structural properties, Lipschitz-gradient bridge, and quadratic witnesses.
- `Optimization.HasBoundedCurvature.add_inner_add_half_le_of_mem_subdifferential`, `Optimization.HasBoundedCurvature.le_add_inner_add_half_of_mem_subdifferential`: subgradient quadratic lower and upper bounds without differentiability assumptions.
- `Optimization.pepInterpolationResidual`, `Optimization.pepInterpolationResidual_def`, `Optimization.IsBoundedCurvatureInterpolable`, `Optimization.HasBoundedCurvature.pepInterpolationResidual_nonpos`, `Optimization.isBoundedCurvatureInterpolable_iff`: exact smooth strongly convex interpolation characterization.
- `Optimization.sub_div_two_mul_norm_sub_sq_le_of_hasBoundedCurvature`: difference-of-convex descent lemma.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Taylor, Hendrickx & Glineur 2016](https://doi.org/10.1007/s10107-016-1009-3), *Smooth strongly convex interpolation and exact worst-case performance of first-order methods*; [Drori & Taylor 2021](https://doi.org/10.1016/j.jco.2021.101590), *On the oracle complexity of smooth strongly convex minimization*


### Smooth Strongly Convex Interpolation and Composite Minimizers in Hilbert Spaces

`PaperLib.Optimization.FirstOrder.SmoothInterpolation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SmoothInterpolation.lean) · 18 public theorems · 3 definitions · 892 lines

Reusable variational-analytic and first-order optimization theory on complete real Hilbert spaces under standard Lean axioms:

- The extended-real smooth strongly convex function class `Optimization.IsSmoothStronglyConvexProper` ($\mathcal{F}_{\mu, L}(H)$) unifying $\Gamma_0(H)$ at $(\mu, L) = (0, \infty)$ with finite $\mu$-strongly convex $L$-smooth potentials for $L < \infty$, together with quadratic norm-square members.
- The extended-real curvature coefficient `Optimization.interpCurvatureCoeff` and the co-coercive smooth strongly convex interpolation residual `Optimization.smoothInterpResidual`, together with pointwise nonnegativity (`Optimization.smoothInterpResidual_nonneg`).
- The Taylor–Hendrickx–Glineur necessary and sufficient interpolation theorem (`Optimization.exists_isSmoothStronglyConvexProper_interpolating_iff`) characterizing when a finite family of triplets $(x_i, F_i, u_i)_{i \in J}$ admits an interpolating function in $\mathcal{F}_{\mu, L}(H)$ for $0 \le \mu$ and $\mu < L \le \infty$.
- Forward-backward contraction (`Optimization.contractingWith_proximalOp_sub_inv_smul_gradient`), Fermat subdifferential optimality (`Optimization.isMinOn_composite_iff_neg_gradient_mem_subdifferential`), and existence and uniqueness of global composite minimizers (`Optimization.existsUnique_isMinOn_composite`) for $\min_{x \in H} f(x) + g(x)$ with $0 < \mu < L$ and $g \in \Gamma_0(H)$.

**Main declarations**

- **Function class $\mathcal{F}_{\mu, L}(H)$**: `Optimization.IsSmoothStronglyConvexProper`, `Optimization.isSmoothStronglyConvexProper_def`, `Optimization.isSmoothStronglyConvexProper_iff`, `Optimization.isSmoothStronglyConvexProper_zero_top_iff`, `Optimization.isSmoothStronglyConvexProper_coe_iff`, `Optimization.isSmoothStronglyConvexProper_half_mul_norm_sub_sq`, `Optimization.isSmoothStronglyConvexProper_half_mul_norm_sq`.
- **Curvature coefficient & interpolation residual**: `Optimization.interpCurvatureCoeff`, `Optimization.interpCurvatureCoeff_def`, `Optimization.interpCurvatureCoeff_top`, `Optimization.interpCurvatureCoeff_coe`, `Optimization.interpCurvatureCoeff_nonneg`, `Optimization.smoothInterpResidual`, `Optimization.smoothInterpResidual_def`, `Optimization.smoothInterpResidual_apply`, `Optimization.smoothInterpResidual_self`, `Optimization.smoothInterpResidual_nonneg`.
- **Smooth strongly convex interpolation**: `Optimization.exists_isSmoothStronglyConvexProper_interpolating_iff`.
- **Composite minimization**: `Optimization.contractingWith_proximalOp_sub_inv_smul_gradient`, `Optimization.isMinOn_composite_iff_neg_gradient_mem_subdifferential`, `Optimization.existsUnique_isMinOn_composite`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Peypouquet 2015](https://doi.org/10.1007/978-3-319-13710-0), *Convex Optimization in Normed Spaces*; [Taylor, Hendrickx & Glineur 2016](https://doi.org/10.1007/s10107-016-1009-3), *Smooth strongly convex interpolation and exact worst-case performance of first-order methods*; [Parikh & Boyd 2014](https://doi.org/10.1561/2400000003), *Proximal Algorithms*


### Smooth Unit Normalization and the Pseudo-Huber Potential

`PaperLib.Optimization.FirstOrder.SmoothUnitNormalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SmoothUnitNormalization.lean) · 24 public theorems · 2 definitions · 641 lines

Coordinate-free theory of the smooth unit normalization operator `Optimization.unitNormalize g = (1 / √(‖g‖² + 1)) • g` and its convex smooth potential `Optimization.pseudoHuberPotential x = √(‖x‖² + 1) - 1` on arbitrary real inner product spaces.

**Main declarations**

- `Optimization.unitNormalize`: smooth normalization map `(1 / √(‖g‖² + 1)) • g`, with `norm_unitNormalize`, `norm_unitNormalize_lt_one`, `norm_unitNormalize_le_norm`, `norm_unitNormalize_sub_le`, and `lipschitzWith_one_unitNormalize`.
- `Optimization.pseudoHuberPotential`: smooth convex pseudo-Huber potential `√(‖x‖² + 1) - 1`, with `hasFDerivAt_pseudoHuberPotential`, `hasGradientAt_pseudoHuberPotential`, `convexOn_pseudoHuberPotential`, and `inner_unitNormalize_sub_ge_norm_sq`.
- `Optimization.mul_norm_sq_le_inner_unitNormalize_sub_of_mem_closedBall`, `Optimization.mul_norm_sub_le_norm_unitNormalize_sub_of_mem_closedBall`, `Optimization.strongConvexOn_closedBall_pseudoHuberPotential`: local strong monotonicity of `unitNormalize` and local strong convexity of `pseudoHuberPotential` on `Metric.closedBall 0 R` with modulus `((R² + 1) √(R² + 1))⁻¹`.
- `Optimization.monotone_unitNormalize_real`, `Optimization.strictMono_unitNormalize_real`, `Optimization.mul_norm_sq_le_inner_of_monotone_lipschitz_real`: 1D monotonicity and cocoercivity criteria.
- `Optimization.exists_unitNormalize_norm_lt_one_pos`, `Optimization.not_isStronglyMonotoneOperatorOn_unitNormalize`: nontriviality and separation witnesses showing `unitNormalize` is globally cocoercive and locally strongly monotone on balls yet never globally strongly monotone on any nontrivial real inner product space.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*


### Proximal-Smoothed Duality Gap for Equality-Constrained Quadratic Programs

`PaperLib.Optimization.FirstOrder.SmoothedDualityGap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SmoothedDualityGap.lean) · 20 public theorems · 5 definitions · 690 lines

First-order primal-dual saddle-point theory and proximal-smoothed duality gap analysis for convex equality-constrained quadratic programs over finite index types `ι` and `κ`: $$\min_{x \in \mathbb{R}^\iota} \; \tfrac{1}{2} \langle x, Q x \rangle + \langle c, x \rangle \qquad \text{subject to} \qquad A x = b.$$

**Main declarations**

- `Optimization.qpEqLagrangian`, `Optimization.IsQPEqSaddlePoint`, `Optimization.qpEqSaddleSet`, `Optimization.isQPEqSaddlePoint_iff`, `Optimization.isClosed_qpEqSaddleSet`, `Optimization.convex_qpEqSaddleSet`.
- `Optimization.qpSmoothedGap`, `Optimization.bddAbove_qpSmoothedGap_range`, `Optimization.le_qpSmoothedGap`, `Optimization.qpSmoothedGap_le_iff`, `Optimization.qpSmoothedGap_nonneg`, `Optimization.qpSmoothedGap_eq_of_mem_qpEqSaddleSet`, `Optimization.HasSmoothedGapQuadGrowth`.
- `Optimization.exists_hasSmoothedGapQuadGrowth_fin2`, `Optimization.exists_not_bddAbove_qpSmoothedGap_zero_fin2`.

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Chambolle & Pock 2016](https://doi.org/10.1017/s096249291600009x), *An introduction to continuous optimization for imaging*; [Boyd, Parikh, Chu et al. 2011](https://doi.org/10.1561/2200000016), *Distributed Optimization and Statistical Learning via the Alternating Direction Method of Multipliers*; [Goldstein, O'Donoghue, Setzer & Baraniuk 2014](https://doi.org/10.1137/120896219), *Fast Alternating Direction Optimization Methods*


### The Smoothed Euclidean Norm, Conjugate Duality, and Dual Proximal Maps

`PaperLib.Optimization.FirstOrder.SmoothedNorm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SmoothedNorm.lean) · 44 public theorems · 2 definitions · 942 lines

This module develops the convex analysis and Hilbert proximal calculus of the smoothed Euclidean norm `Optimization.smoothedNorm α t := Real.sqrt (α + ‖t‖ ^ 2)` (`α ≥ 0`) and its extended-real Legendre–Fenchel conjugate `Optimization.smoothedNormDual α s`:

- **Smoothed Euclidean norm (`Optimization.smoothedNorm`)**: `1`-Lipschitz continuity (`abs_smoothedNorm_sub_le`), global convexity on any real seminormed space (`convexOn_smoothedNorm`), extended-real properness/lower-semicontinuity/epigraphical convexity, and Fréchet differentiability and gradient formula `(Real.sqrt (α + ‖t‖ ^ 2))⁻¹ • t` for `α > 0`.
- **Extended-real Fenchel conjugate (`Optimization.smoothedNormDual`)**: exact computation on any real inner product space (`fenchelConjugate_smoothedNorm_eq`), specialization at `α = 0` to the characteristic indicator of the closed unit ball (`smoothedNormDual_zero_alpha`), properness, epigraphical convexity, lower semicontinuity, completeness-free biconjugation (`fenchelConjugate_smoothedNormDual_eq`), and the closed unit-ball variational supremum formula (`smoothedNorm_eq_sSup_closedBall`).
- **Subdifferentials and dual Hilbert proximal operators**: complete characterization of `TauCeti.subdifferential (innerₗ E) (smoothedNormDual α)` both at `α = 0` (normal cone of the unit ball) and for `α > 0` (`mem_subdifferential_smoothedNormDual_iff_of_pos`, which is empty on the unit sphere), together with closed-form radial proximal formulas `VariationalAnalysis.proximalOp (smoothedNormDual α) σ w` via the unique root `r ∈ (0, 1)` of `r * (1 + σ * Real.sqrt α / Real.sqrt (1 - r ^ 2)) = ‖w‖` (`w ≠ 0`).
- **Nontrivial positive, negative, and sharpness witnesses**: concrete calculations on `EuclideanSpace ℝ (Fin 2)` and `ℝ` verifying `smoothedNorm_eq_sSup_closedBall`, `proximalOp` at `α = 0` and `α = 1`, `⊤` evaluation outside the closed unit ball, and emptiness of the subdifferential on the boundary `|p| = 1` for `α > 0`.

**Main declarations**

- `Optimization.smoothedNorm`, `Optimization.smoothedNorm_def`, `Optimization.smoothedNorm_apply`, `Optimization.smoothedNorm_zero`, `Optimization.smoothedNorm_neg`, `Optimization.smoothedNorm_zero_alpha`, `Optimization.smoothedNorm_nonneg`, `Optimization.smoothedNorm_pos`, `Optimization.abs_smoothedNorm_sub_le`, `Optimization.continuous_smoothedNorm`, `Optimization.convexOn_smoothedNorm`, `Optimization.isProperPotential_smoothedNorm_ereal`, `Optimization.lowerSemicontinuous_smoothedNorm_ereal`, `Optimization.convex_epigraph_smoothedNorm_ereal`, `Optimization.hasFDerivAt_smoothedNorm`, `Optimization.hasGradientAt_smoothedNorm`, `Optimization.gradient_smoothedNorm`.
- `Optimization.smoothedNormDual`, `Optimization.smoothedNormDual_def`, `Optimization.smoothedNormDual_of_norm_le`, `Optimization.smoothedNormDual_of_one_lt_norm`, `Optimization.smoothedNormDual_zero_alpha`, `Optimization.smoothedNormDual_ne_bot`, `Optimization.smoothedNormDual_nonpos_of_norm_le`, `Optimization.fenchelConjugate_smoothedNorm_eq`, `Optimization.isProperPotential_smoothedNormDual`, `Optimization.convex_epigraph_smoothedNormDual`, `Optimization.lowerSemicontinuous_smoothedNormDual`, `Optimization.fenchelConjugate_smoothedNormDual_eq`, `Optimization.smoothedNorm_eq_sSup_closedBall`.
- `Optimization.mem_subdifferential_smoothedNormDual_zero_iff`, `Optimization.smul_mem_subdifferential_smoothedNormDual_of_norm_lt_one`, `Optimization.mem_subdifferential_smoothedNormDual_iff_of_pos`, `Optimization.subdifferential_smoothedNormDual_eq_empty_of_one_le_norm`, `Optimization.proximalOp_smoothedNormDual_zero_alpha`, `Optimization.proximalOp_smoothedNormDual_zero`, `Optimization.existsUnique_radial_smoothedNormDual_root`, `Optimization.eq_proximalOp_smoothedNormDual_iff_of_pos`, `Optimization.norm_proximalOp_smoothedNormDual_lt_one_of_pos`, `Optimization.proximalOp_smoothedNormDual_eq_smul_of_pos`, `Optimization.existsUnique_radial_proximalOp_smoothedNormDual_of_pos`.
- `Optimization.smoothedNorm_witness_sSup_closedBall`, `Optimization.proximalOp_smoothedNormDual_zero_alpha_witness`, `Optimization.proximalOp_smoothedNormDual_pos_witness`, `Optimization.smoothedNormDual_eq_top_witness`, `Optimization.subdifferential_smoothedNormDual_boundary_empty_witness`.

**Sources**: [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Hiriart-Urruty & Lemaréchal 2001](https://doi.org/10.1007/978-3-642-56468-0), *Fundamentals of Convex Analysis*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Parikh & Boyd 2014](https://doi.org/10.1561/2400000003), *Proximal Algorithms*


### Local $(L_0, L_1)$-Smoothness Bounds, Hessian Criteria, and Smoothed Normalized Descent

`PaperLib.Optimization.FirstOrder.SmoothedNormalizedDescent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SmoothedNormalizedDescent.lean) · 19 public theorems · 1 definitions · 651 lines

Extensions of nonconvex local $(L_0, L_1)$-smoothness (`Optimization.IsLocalL0L1Smooth`) on real Hilbert spaces `H` together with smoothed normalized gradient descent:

- **Radius and global specializations**: positive-radius (`isLocalL0L1Smooth_pos_iff`) and global Lipschitz (`isLocalL0L1Smooth_zero_right_iff`, `IsLocalL0L1Smooth.of_zero_right`) characterizations.
- **Closed-ball boundedness and scaling invariances**: uniform boundedness of `‖gradient f‖` and `|f|` on every metric closed ball in arbitrary (possibly infinite-dimensional) Hilbert spaces via uniform segment subdivision (`IsLocalL0L1Smooth.exists_norm_gradient_le_on_closedBall`, `IsLocalL0L1Smooth.exists_abs_le_on_closedBall`), and rescaling invariances (`IsLocalL0L1Smooth.scale`, `IsLocalL0L1Smooth.scale_one_div`).
- **Hessian sufficient condition via Grönwall integration**: global Lipschitz deduction (`isLocalL0L1Smooth_zero_of_norm_fderiv_gradient_le`), exponential gradient-increment bound (`norm_gradient_sub_le_exp_of_norm_fderiv_gradient_le`), and deduction of `IsLocalL0L1Smooth L₀ L₁ f` from `‖fderiv ℝ (gradient f) x‖ ≤ (L₀ + L₁ * ‖gradient f x‖) / 2` (`isLocalL0L1Smooth_of_norm_fderiv_gradient_le`).
- **Smoothed normalized gradient operator and one-step descent**: `Optimization.smoothedNormalize`, norm/continuity/measurability properties, the inexact gradient alignment inequality (`Optimization.inner_smoothedNormalize_ge`), and the one-step smoothed normalized gradient descent bound (`Optimization.IsLocalL0L1Smooth.apply_sub_smul_smoothedNormalize_le`).
- **Benchmark separation witnesses**: `Real.cosh` and `t ↦ t ^ 4` are locally `(L₀, L₁)`-smooth on `ℝ` yet not globally `L₀`-smooth for any `L₀`.

**Main declarations**

- **Characterizations, ball bounds & scaling**: `Optimization.isLocalL0L1Smooth_pos_iff`, `Optimization.isLocalL0L1Smooth_zero_right_iff`, `Optimization.IsLocalL0L1Smooth.of_zero_right`, `Optimization.IsLocalL0L1Smooth.exists_norm_gradient_le_on_closedBall`, `Optimization.IsLocalL0L1Smooth.exists_abs_le_on_closedBall`, `Optimization.IsLocalL0L1Smooth.scale`, `Optimization.IsLocalL0L1Smooth.scale_one_div`.
- **Hessian sufficient condition**: `Optimization.isLocalL0L1Smooth_zero_of_norm_fderiv_gradient_le`, `Optimization.norm_gradient_sub_le_exp_of_norm_fderiv_gradient_le`, `Optimization.isLocalL0L1Smooth_of_norm_fderiv_gradient_le`.
- **Smoothed normalization & one-step descent**: `Optimization.smoothedNormalize`, `Optimization.smoothedNormalize_def`, `Optimization.smoothedNormalize_zero_vec`, `Optimization.norm_smoothedNormalize_le_one`, `Optimization.continuous_smoothedNormalize_of_pos`, `Optimization.measurable_smoothedNormalize`, `Optimization.inner_smoothedNormalize_ge`, `Optimization.IsLocalL0L1Smooth.apply_sub_smul_smoothedNormalize_le`.
- **Benchmark separation witnesses**: `Optimization.isLocalL0L1Smooth_cosh_and_not_lipschitz`, `Optimization.isLocalL0L1Smooth_pow_four_and_not_lipschitz`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Bauschke, Bolte & Teboulle 2016](https://doi.org/10.1287/moor.2016.0817), *A Descent Lemma Beyond Lipschitz Gradient Continuity: First-Order Methods Revisited and Applications*; [Lu, Freund & Nesterov 2018](https://doi.org/10.1137/16m1099546), *Relatively Smooth Convex Optimization by First-Order Methods, and Applications*; [Ghadimi & Lan 2013](https://doi.org/10.1137/120880811), *Stochastic First- and Zeroth-Order Methods for Nonconvex Stochastic Programming*


### Coordinate-Free `L`-Smoothness and Euclidean Closed-Ball Projection

`PaperLib.Optimization.FirstOrder.Smoothness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Smoothness.lean) · 37 public theorems · 2 definitions · 480 lines

Coordinate-free `L`-smoothness (`HasLipschitzGrad`) on real inner product spaces, first-order supporting-hyperplane and strong-convexity bridges, and the explicit Euclidean closed-ball projection `projClosedBall` onto `Metric.closedBall c r`.

**Main declarations**

- `TauCeti.HasLipschitzGrad`, `TauCeti.hasLipschitzGrad_def`, `TauCeti.hasLipschitzGrad_iff`: coordinate-free `L`-smoothness (`0 ≤ L`, `HasFDerivAt f (innerSL ℝ (g x)) x`, and `‖g x - g y‖ ≤ L * ‖x - y‖`), quadratic sandwich bounds (`abs_sub_sub_inner_le`), Fermat stationarity (`grad_eq_zero_of_isMin`), and self-bounding gradient inequalities (`norm_grad_sq_le_two_mul_sub_of_isMin`).
- `ConvexOn.add_inner_le_of_hasFDerivAt`, `StrongConvexOn.add_inner_add_half_le_of_hasFDerivAt`, `StrongConvexOn.half_mul_norm_sub_sq_le_of_isMin`, `StrongConvexOn.le_of_hasLipschitzGrad`: first-order convex and strongly convex bridges.
- `TauCeti.projClosedBall`: explicit Euclidean closed-ball projection onto `Metric.closedBall c r`, with closed-ball range, idempotency, continuity, measurability, variational inequality (`inner_sub_projClosedBall_nonpos`), firm Pythagorean decrease, and nonexpansiveness.
- `TauCeti.hasLipschitzGrad_half_norm_sq`, `TauCeti.not_hasLipschitzGrad_half_norm_sq_of_lt`: concrete non-vacuity and sharpness witnesses on nontrivial real inner product spaces.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*


### Essential Infimum Sublevels and the Solis–Wets Random Search Convergence Theorem

`PaperLib.Optimization.FirstOrder.SolisWets` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SolisWets.lean) · 18 public theorems · 4 definitions · 516 lines

Reusable probability-one convergence theory for monotone random search optimization on arbitrary measurable spaces (`Optimization.RandomSearch`), following Solis and Wets (1981):

1. **Essential infimum and optimality regions**: `Optimization.RandomSearch.essentialInfOn` (wrapping `essInf` over the restricted measure `ν.restrict S`), `Optimization.RandomSearch.essentialInfSublevel` ($R_{\varepsilon, M}$), and positivity of the reference measure $\nu(R_{\varepsilon, M}) > 0$ whenever $\nu(S) > 0$.
2. **Probability-one Solis–Wets convergence**: filtered conditional-expectation hitting bounds (`Optimization.RandomSearch.solisWets_tendsto_prob_one`) and unconditional deterministic-schedule descent (`Optimization.RandomSearch.solisWets_tendsto_prob_one_of_uncond`), together with the divergent-series criterion via $1 - p \le \exp(-p)$.
3. **Exact evaluations and sharpness counterexamples**: exact evaluation of the essential infimum and optimality-sublevel volume on `[0, 1]` under Lebesgue volume (`f x = x`), failure of probability-one convergence to the null global-minimizer singleton `{0}`, and failure of $\prod (1 - p_k) = 0$ for summable $p_k = (k + 2)^{-2}$.

**Main declarations**

- `Optimization.RandomSearch.essentialInfOn`, `Optimization.RandomSearch.essentialInfOn_def`, `Optimization.RandomSearch.essentialInfSublevel`, `Optimization.RandomSearch.essentialInfSublevel_def`, `Optimization.RandomSearch.mem_essentialInfSublevel_iff`, `Optimization.RandomSearch.essentialInfSublevel_subset`, `Optimization.RandomSearch.essentialInfOn_ne_top`, `Optimization.RandomSearch.measure_essentialInfSublevel_pos`.
- `Optimization.RandomSearch.SolisWetsIncumbent`, `Optimization.RandomSearch.solisWetsIncumbent_def`, `Optimization.RandomSearch.solisWetsIncumbent_iff`, `Optimization.RandomSearch.solisWetsIncumbent_essentialInfSublevel`, `Optimization.RandomSearch.SolisWetsConditionH2`, `Optimization.RandomSearch.solisWetsConditionH2_def`, `Optimization.RandomSearch.solisWetsConditionH2_iff`, `Optimization.RandomSearch.tendsto_prod_one_sub_zero_of_not_summable`, `Optimization.RandomSearch.solisWets_tendsto_prob_one`, `Optimization.RandomSearch.solisWets_tendsto_prob_one_of_uncond`.
- `Optimization.RandomSearch.essInf_id_unitInterval`, `Optimization.RandomSearch.volume_essentialInfSublevel_id_unitInterval`, `Optimization.RandomSearch.zero_measure_argmin_counterexample`, `Optimization.RandomSearch.summable_one_sub_prod_ge_half`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Solis & Wets 1981](https://doi.org/10.1287/moor.6.1.19), *Minimization by Random Search Techniques*


### Horizon-Independent Span-Based First-Order Methods and Gradient Lower Bounds

`PaperLib.Optimization.FirstOrder.SpanFirstOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SpanFirstOrder.lean) · 18 public theorems · 2 definitions · 603 lines

Horizon-independent span-based first-order iteration (`PaperLib.Optimization.spanFirstOrderIter`) on real modules and real inner product spaces, the open anytime gradient-norm lower-bound conjecture of Diakonikolas and Wang (`PaperLib.Optimization.AnytimeSpanGradNormConjecture`), and an unconditional constant-step quadratic lower bound (`PaperLib.Optimization.exists_hasLipschitzGrad_const_step_grad_sq_lower_bound`), all proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Optimization.spanFirstOrderIter`, `PaperLib.Optimization.spanFirstOrderIter_def`, `PaperLib.Optimization.spanFirstOrderIter_apply`, `PaperLib.Optimization.spanFirstOrderIter_zero`, `PaperLib.Optimization.spanFirstOrderIter_one`: horizon-independent span-based first-order iteration and its unfolding equations.
- `PaperLib.Optimization.spanFirstOrderIter_congr_le`, `PaperLib.Optimization.spanFirstOrderIter_congr`, `PaperLib.Optimization.spanFirstOrderIter_sub_mem_span`, `PaperLib.Optimization.spanFirstOrderIter_smul_left`: strict lower-triangular coefficient congruence, past-gradient span membership, and scalar gradient-weight rescaling.
- `PaperLib.Optimization.spanFirstOrderIter_succ_of_stepSeq`, `PaperLib.Optimization.spanFirstOrderIter_succ_of_const`, `PaperLib.Optimization.spanFirstOrderIter_eq_iterate_of_const`: specialization to variable-stepsize and constant-step gradient descent.
- `PaperLib.Optimization.spanFirstOrderIter_translate`, `PaperLib.Optimization.hasLipschitzGrad_comp_add_right`: translation equivariance of span-based iterates and translation invariance of `L`-smoothness.
- `PaperLib.Optimization.AnytimeSpanGradNormConjecture`, `PaperLib.Optimization.anytimeSpanGradNormConjecture_iff`, `PaperLib.Optimization.AnytimeSpanGradNormConjecture.exists_for_init`, `PaperLib.Optimization.AnytimeSpanGradNormConjecture.exists_zero_init`: the open anytime span-method gradient-norm conjecture of Diakonikolas and Wang (2022, Section 2.3, Conjecture 1) and its translation-normalized consequences.
- `PaperLib.Optimization.exists_hasLipschitzGrad_const_step_grad_sq_lower_bound_of_nontrivial`, `PaperLib.Optimization.exists_hasLipschitzGrad_const_step_grad_sq_lower_bound`: unconditional `(1 / 8) * (L * (f x₀ - f xStar) / K)` squared-gradient lower bound for constant-step span methods under standard Lean axioms.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Diakonikolas & Wang 2022](https://doi.org/10.1137/21m1395302), *Potential Function-Based Framework for Minimizing Gradients in Convex and Min-Max Optimization*; [Carmon, Duchi, Hinder & Sidford 2019](https://doi.org/10.1007/s10107-019-01431-x), *Lower bounds for finding stationary points II: first-order methods*; [Drori & Taylor 2021](https://doi.org/10.1016/j.jco.2021.101590), *On the oracle complexity of smooth strongly convex minimization*


### Multi-Layer Feedforward Postactivations and Spectral Moment Transfer

`PaperLib.Optimization.FirstOrder.SpectralFeatureTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SpectralFeatureTransfer.lean) · 7 public theorems · 1 definitions · 205 lines

Paper-independent formulation of the bias-free multi-layer feedforward postactivation map `PaperLib.Optimization.mlpPostAct`, one-step Euclidean norm-squared transfer under matrix spectral norms and Lipschitz activations vanishing at zero, deterministic multi-layer norm bounds under spectral width scaling, and almost-everywhere expected squared postactivation upper bounds.

**Main declarations**

- `PaperLib.Optimization.mlpPostAct`: 1-based layer-indexed forward postactivations `h^{(ℓ)}(z)` of a bias-free feedforward network with layer widths `d : ℕ → ℕ`, elementwise activation `σ : ℝ → ℝ`, and weight matrices `W ℓ : Matrix (Fin (d ℓ)) (Fin (d (ℓ - 1))) ℝ`.
- `PaperLib.Optimization.mlpPostAct_zero`, `PaperLib.Optimization.mlpPostAct_succ`, `PaperLib.Optimization.mlpPostAct_apply`, `PaperLib.Optimization.mlpPostAct_of_one_le`: definitional and recursive layer identities.
- `PaperLib.Optimization.norm_sq_mlpPostAct_succ_le`: one-step Euclidean norm-squared bound `‖h^{(k+1)}(z)‖_2^2 ≤ K^2 * spectralNorm (W (k + 1))^2 * ‖h^{(k)}(z)‖_2^2`.
- `PaperLib.Optimization.norm_sq_mlpPostAct_le`: deterministic multi-layer bound `‖h^{(m)}(z)‖_2^2 ≤ (C^2 * K^2)^m * (d m / d 0) * ‖z‖_2^2` under layerwise spectral scaling `spectralNorm (W j) ≤ C * √(d j / d (j - 1))`.
- `PaperLib.Optimization.integral_norm_sq_mlpPostAct_le`: expected squared postactivation upper bound `E[‖h^{(m)}(z)‖_2^2] ≤ (C^2 * K^2)^m * (d m / d 0) * E[‖z‖_2^2]` when the spectral scaling holds `ℙ`-almost everywhere.

**Literature-linked results**

- *theorem, close match* — Deterministic and expected squared postactivation moment upper bounds under Lipschitz activations vanishing at zero and spectral norm transfer. (7 declarations; Horn & Johnson 2012; Foucart & Rauhut 2013; Lan 2020)

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*


### Spectral Initialization for Non-Convex Phase Retrieval

`PaperLib.Optimization.FirstOrder.SpectralInitialization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SpectralInitialization.lean) · 15 public theorems · 6 definitions · 1,408 lines

Spectral initialization matrix, variational characterization of leading Rayleigh-quotient initializations, `ℓ²` operator-norm concentration at `O(n log n)` Gaussian sample complexity, and the `‖x_s‖ / 8` phase-invariant accuracy guarantee:

1. **Spectral initialization matrix (`spectralInitMatrix`)**: positive semidefiniteness, Hermitian symmetry, and exact Gaussian fourth-moment expectation `𝔼[M] = ‖x_s‖² • I_n + x_s x_sᴴ`.
2. **Leading Rayleigh-quotient spectral initializers (`IsSpectralInitializer`)**: universal existence in every dimension `n`, nonnegative/positive scaling equivariance, and `‖x_s‖ / 8` phase-distance concentration bound at `m ≥ C n log n` samples.
3. **Sun--Qu--Wright region `Z₁` (`sqwRegionZ1`) & `n = 1` global benign landscape**: uniform negative second-order directional curvature along `x_s` on `Z₁` at `O(n (log n)³)` sample complexity, and almost-sure global second-order benign landscape in dimension `n = 1`.

**Main declarations**

- `Optimization.spectralInitMatrix`, `Optimization.spectralInitMatrix_def`, `Optimization.posSemidef_spectralInitMatrix`, `Optimization.isHermitian_spectralInitMatrix`, `Optimization.integral_spectralInitMatrix_pi_properComplexGaussianMeasure`.
- `Optimization.IsSpectralInitializer`, `Optimization.isSpectralInitializer_def`, `Optimization.isSpectralInitializer_iff`, `Optimization.exists_isSpectralInitializer`, `Optimization.isSpectralInitializer_smul_nonneg`, `Optimization.isSpectralInitializer_smul_iff_of_pos`, `Optimization.spectralInitMatrix_opNorm_concentration`, `Optimization.spectralInit_phaseDist_le_div_eight`.
- `Optimization.sqwRegionZ1`, `Optimization.sqwRegionZ1_def`, `Optimization.mem_sqwRegionZ1_iff`, `Optimization.secondDeriv_phaseQuarticLoss_neg_on_sqwRegionZ1`, `Optimization.phaseQuarticLoss_benign_landscape_fin_one`.

**Sources**: [Foucart & Rauhut 2013](https://doi.org/10.1007/978-0-8176-4948-7), *A Mathematical Introduction to Compressive Sensing*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Candès, Li & Soltanolkotabi 2015](https://doi.org/10.1109/tit.2015.2399924), *Phase Retrieval via Wirtinger Flow: Theory and Algorithms*


### Spectral Projected Gradient (SPG) Step Sizes, Descent, and Line Search

`PaperLib.Optimization.FirstOrder.SpectralProjectedGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SpectralProjectedGradient.lean) · 34 public theorems · 2 definitions · 641 lines

Coordinate-free foundations for the Spectral Projected Gradient (SPG) method of Birgin, Martínez, and Raydan over arbitrary real inner product and Hilbert spaces, combining safeguarded Barzilai–Borwein step sizes with convex metric projections and Armijo backtracking:

1. **Safeguarded Barzilai–Borwein step size (`Optimization.safeguardedBBStep`)**: clamping the long Barzilai–Borwein step `Optimization.bbStepLong` into `[αMin, αMax]` via `max αMin (min αMax (bbStepLong s y))`, with interval containment, strict positivity for `0 < αMin`, invariance under sign negation and nonzero scaling, and exact agreement with `bbStepLong` and comparison with `Optimization.bbStepShort` inside the `[1 / L, 1 / μ]` spectral bracket of strongly convex smooth objectives.
2. **SPG search direction (`Optimization.spgDirection`)**: the projected gradient displacement `TauCeti.projGradStep P g α x - x`, with convex feasibility along `[0, 1]` line segments.
3. **Descent, stationarity, Armijo line search, and Fejér contraction**: quadratic descent bound `⟪g x, spgDirection P g α x⟫_ℝ ≤ -(1 / α) * ‖spgDirection P g α x‖ ^ 2`, strict descent away from fixed points, constrained minimality equivalence for convex objectives, bridge to `Optimization.metricProj` via `Optimization.inner_grad_metricProj_sub_le_zero`, Armijo threshold and dyadic backtracking via `Optimization.armijoBacktrackExp`, and one-step Fejér contraction via `TauCeti.exists_fejer_contraction_projGradStep`.
4. **Witnesses (`Optimization.spg_box_descent_witness`, `Optimization.spg_unbounded_bb_sharpness`)**: concrete `EuclideanSpace ℝ (Fin 2)` witness on `Optimization.unitBox` exhibiting active boundary clamping, strict descent, Armijo feasibility, and constrained stationarity, together with a sharpness witness showing raw `bbStepLong` collapsing to `0` at orthogonal pairs (`⟪s, y⟫_ℝ = 0`) and blowing up above `αMax` while `safeguardedBBStep` stays strictly in `[αMin, αMax]`.

**Main declarations**

- **Safeguarded BB step**: `Optimization.safeguardedBBStep` (`_def`, `_zero_left`, `_zero_right`, `_neg`, `_smul`, `_mem_Icc`, `_pos`, `_eq_bbStepLong`, `_eq_min_of_le`, `_eq_max_of_le`, `_eq_of_strongConvex_smooth`), `Optimization.one_div_le_safeguardedBBStep`, `Optimization.safeguardedBBStep_le_one_div`, `Optimization.bbStepShort_le_safeguardedBBStep`, `Optimization.bbStepShort_le_safeguardedBBStep_of_strongConvex_smooth`.
- **SPG direction & properties**: `Optimization.spgDirection` (`_def`, `_apply`, `_eq_zero_iff`), `Optimization.add_spgDirection_eq_projGradStep`, `Optimization.add_spgDirection_mem`, `Optimization.add_smul_spgDirection_mem`, `Optimization.inner_grad_spgDirection_le`, `Optimization.inner_grad_spgDirection_nonpos`, `Optimization.inner_grad_spgDirection_lt_zero`, `Optimization.spgDirection_eq_zero_iff_isMinOn`, `Optimization.inner_grad_spgDirection_eq_zero_iff`, `Optimization.exists_fejer_contraction_spgDirection`, `Optimization.exists_fejer_contraction_safeguardedBB`, `Optimization.isConvexProj_metricProj`, `Optimization.inner_grad_spgDirection_metricProj_le`, `Optimization.exists_armijo_spgStep`, `Optimization.armijoBacktrackExp_spgDirection_mem_and_lt`.
- **Witnesses**: `Optimization.spg_box_descent_witness`, `Optimization.spg_unbounded_bb_sharpness`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Birgin, Martínez & Raydan 2000](https://doi.org/10.1137/s1052623497330963), *Nonmonotone Spectral Projected Gradient Methods on Convex Sets*; [Barzilai & Borwein 1988](https://doi.org/10.1093/imanum/8.1.141), *Two-Point Step Size Gradient Methods*; [Grippo, Lampariello & Lucidi 1986](https://doi.org/10.1137/0723046), *A Nonmonotone Line Search Technique for Newton’s Method*; [Wang, Liu & Yang 2005](https://doi.org/10.1016/j.cam.2004.10.018), *Convergence properties of nonmonotone spectral projected gradient methods*


### Spectral Magnitude Clamping, Truncated Inverses, and Subspace Preconditioning

`PaperLib.Optimization.FirstOrder.SpectralTruncation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SpectralTruncation.lean) · 53 public theorems · 4 definitions · 828 lines

Reusable matrix-theoretic infrastructure for spectral magnitude clamping, truncated spectral inversion, Frobenius non-expansiveness, and orthogonal subspace preconditioning on real finite matrices `Matrix ι ι ℝ`:

1. **Scalar magnitude clamping (`Matrix.absClamp`)**: clamping `|x|` into `[ω, Ω]` via `min (max |x| ω) Ω`, symmetry, interval bounds, positivity, and the contraction inequality `|absClamp ω Ω x - h| ≤ |x - h|` for `0 ≤ ω ≤ h ≤ Ω`.
2. **Real Frobenius entrywise sum-of-squares expansion**: `Matrix.frobenius_norm_sq_eq_sum_sq_real` (combined with real orthogonal Frobenius invariance from `PaperLib.NumericalAnalysis.LinearAlgebra.OrthogonalDiagonal`).
3. **Spectral magnitude clamping and truncated inverse (`Matrix.spectralAbsClamp`, `Matrix.spectralAbsClampInv`)**: continuous functional calculus realizations, eigenvector-unitary and orthogonal-eigendecomposition formulas, Hermiticity, positive definiteness, inverse duality, sharp Loewner and `L2Operator` norm bounds, and Frobenius non-expansiveness `Matrix.frobenius_norm_spectralAbsClamp_sub_le` onto `{H | ω • 1 ≤ H ∧ H ≤ Ω • 1}`.
4. **Subspace truncated inverse operator (`Matrix.subspaceTruncatedInv`)**: `V * spectralAbsClampInv ω Ω S * Vᵀ + ρ • (1 - V * Vᵀ)` for isometric `Vᵀ * V = 1`, Hermiticity, real congruence positivity (combined with complementary projector positivity from `PaperLib.Probability.PointProcess.DeterminantalPointProcess.Basic`), sharp general Loewner bounds `min Ω⁻¹ ρ • 1 ≤ T ≤ max ω⁻¹ ρ • 1` and specialized bounds (`Ω⁻¹ • 1 ≤ T`, `T ≤ ω⁻¹ • 1`, `T ≤ (2 / ω) • 1`), positive definiteness, and orthogonal subspace action decomposition.
5. **Concrete `Fin 2` witnesses**: positive witnesses on indefinite diagonal and rank-1 subspace matrices together with a `0`-matrix sharpness counterexample showing `ω • 1 ≤ H` cannot be omitted from Frobenius non-expansiveness.

**Main declarations**

- **Scalar magnitude clamping**: `Matrix.absClamp`, `Matrix.absClamp_def`, `Matrix.absClamp_neg`, `Matrix.absClamp_abs`, `Matrix.absClamp_of_mem_Icc`, `Matrix.absClamp_of_le`, `Matrix.absClamp_of_ge`, `Matrix.le_absClamp`, `Matrix.absClamp_le`, `Matrix.absClamp_mem_Icc`, `Matrix.absClamp_nonneg`, `Matrix.absClamp_pos`, `Matrix.absClamp_ne_zero`, `Matrix.abs_absClamp_sub_le`.
- **Real Frobenius entrywise expansion**: `Matrix.frobenius_norm_sq_eq_sum_sq_real`.
- **Spectral magnitude clamping & truncated inverse**: `Matrix.spectralAbsClamp`, `Matrix.spectralAbsClampInv`, `Matrix.spectralAbsClamp_def`, `Matrix.spectralAbsClampInv_def`, `Matrix.spectralAbsClamp_diagonal`, `Matrix.spectralAbsClampInv_diagonal`, `Matrix.spectralAbsClamp_neg`, `Matrix.spectralAbsClampInv_neg`, `Matrix.spectralAbsClamp_eq_eigenvectorUnitary`, `Matrix.spectralAbsClampInv_eq_eigenvectorUnitary`, `Matrix.spectralAbsClamp_eq_of_eigendecomp`, `Matrix.spectralAbsClampInv_eq_of_eigendecomp`, `Matrix.isHermitian_spectralAbsClamp`, `Matrix.isHermitian_spectralAbsClampInv`, `Matrix.spectralAbsClamp_mul_spectralAbsClampInv`, `Matrix.spectralAbsClampInv_mul_spectralAbsClamp`, `Matrix.spectralAbsClampInv_eq_inv`, `Matrix.inv_spectralAbsClampInv`, `Matrix.posDef_spectralAbsClamp`, `Matrix.posDef_spectralAbsClampInv`, `Matrix.smul_one_le_spectralAbsClamp`, `Matrix.spectralAbsClamp_le_smul_one`, `Matrix.inv_smul_one_le_spectralAbsClampInv`, `Matrix.spectralAbsClampInv_le_inv_smul_one`, `Matrix.l2_opNorm_spectralAbsClamp_le`, `Matrix.l2_opNorm_spectralAbsClampInv_le`, `Matrix.frobenius_norm_spectralAbsClamp_sub_le`.
- **Subspace truncated inverse**: `Matrix.subspaceTruncatedInv`, `Matrix.subspaceTruncatedInv_def`, `Matrix.isHermitian_subspaceTruncatedInv`, `Matrix.posSemidef_mul_mul_transpose_of_posSemidef`, `Matrix.min_inv_smul_one_le_subspaceTruncatedInv`, `Matrix.subspaceTruncatedInv_le_max_inv_smul_one`, `Matrix.inv_smul_one_le_subspaceTruncatedInv`, `Matrix.subspaceTruncatedInv_le_inv_smul_one`, `Matrix.subspaceTruncatedInv_le_two_div_smul_one`, `Matrix.posDef_subspaceTruncatedInv`, `Matrix.subspaceTruncatedInv_mulVec_decomp`.
- **Concrete `Fin 2` witnesses**: `Matrix.spectralAbsClamp_fin_two_witness`, `Matrix.spectralAbsClamp_indefinite_fin_two_witness`, `Matrix.subspaceTruncatedInv_fin_two_witness`, `Matrix.spectralAbsClamp_frobenius_sharpness_fin_two`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Golub & Pereyra 1973](https://doi.org/10.1137/0710036), *The Differentiation of Pseudo-Inverses and Nonlinear Least Squares Problems Whose Variables Separate*


### Spherical Smoothing and Stokes Gradient Identity

`PaperLib.Optimization.FirstOrder.SphericalSmoothing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SphericalSmoothing.lean) · 10 public theorems · 2 definitions · 1,242 lines

Zeroth-order spherical smoothing and one-point spherical gradient estimation on finite-dimensional real inner product spaces, built on `TauCeti.Probability.{uniformSphereMeasure,uniformBallMeasure}` and `NonsmoothOptimization.ballSmoothedFun`, establishing the polar Stokes identity relating spherical boundary integrals of `f` to unit-ball volume averages of `gradient f`, together with differentiability of `ballSmoothedFun` on local balls, Lipschitz gradient bias and second-moment bounds, and two-dimensional quadratic unbiasedness and variance-blowup witnesses under standard Lean axioms.

**Main declarations**

- `Optimization.sphericalGradEst`: one-point spherical gradient estimator `(((Module.finrank ℝ E : ℝ) / δ) * f (x + δ • u)) • u` for `u` on `Metric.sphere (0 : E) 1`.
- `Optimization.integral_sphericalGradEst_eq_integral_gradient`, `Optimization.integral_sphericalGradEst_eq_integral_gradient_of_lipschitz`, `Optimization.hasFDerivAt_ballSmoothedFun`, `Optimization.gradient_ballSmoothedFun_eq_integral_sphericalGradEst`: Stokes polar spherical gradient identity and local-ball Fréchet gradient formula for `NonsmoothOptimization.ballSmoothedFun`.
- `Optimization.norm_integral_sphericalGradEst_sub_gradient_le`, `Optimization.integral_norm_sphericalGradEst_sq_le`: `L * δ` first-order smoothing bias bound under `L`-Lipschitz gradients and `(dim E * M / δ) ^ 2` spherical second-moment bound.
- `Optimization.exists_euclideanPlane_quadratic_sphericalGradEst_unbiased`, `Optimization.exists_euclideanPlane_sphericalGradEst_variance_blowup`: nontrivial witnesses on `EuclideanSpace ℝ (Fin 2)` verifying exact unbiasedness on `f(y) = 1 - (1 / 2) * ‖y‖ ^ 2` and sharp `1 / δ ^ 2` second-moment blowup as `δ → 0⁺` when `f(0) ≠ 0`.

**Sources**: [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Nesterov & Spokoiny 2017](https://doi.org/10.1007/s10208-015-9296-2), *Random Gradient-Free Minimization of Convex Functions*; [Ghadimi & Lan 2013](https://doi.org/10.1137/120880811), *Stochastic First- and Zeroth-Order Methods for Nonconvex Stochastic Programming*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


### Split Equality Problems, Product Projections, and Subgradient Half-Spaces

`PaperLib.Optimization.FirstOrder.SplitEquality.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SplitEquality/Basic.lean) · 16 public theorems · 2 definitions · 461 lines

Reusable Hilbert-space infrastructure for split equality problems (`PaperLib.Optimization.splitEqualitySet`), weak-convergence transfer on `L²` products `WithLp 2 (H₁ × H₂)` and under continuous linear maps, projected fixed-point reformulation, contraction-induced viscosity fixed points via Banach's fixed point theorem, and subgradient-linearized affine half-spaces (`PaperLib.Optimization.affineHalfspace`).

**Main declarations**

- **Weak convergence & Hilbert projection bridges (`PaperLib.Optimization`)**: `PaperLib.Optimization.tendsto_toWeakSpace_continuousLinearMap`, `PaperLib.Optimization.tendsto_toWeakSpace_prod_iff`, `PaperLib.Optimization.isWeaklyDemiclosedAtZero_hilbertProjection`.
- **Split equality solution set & fixed-point characterization (`PaperLib.Optimization`)**: `PaperLib.Optimization.splitEqualitySet`, `PaperLib.Optimization.splitEqualitySet_def`, `PaperLib.Optimization.mem_splitEqualitySet_iff`, `PaperLib.Optimization.isClosed_splitEqualitySet`, `PaperLib.Optimization.convex_splitEqualitySet`, `PaperLib.Optimization.mem_splitEqualitySet_iff_eq_sub_cqStep`, `PaperLib.Optimization.contractingWith_hilbertProjection_prod`, `PaperLib.Optimization.existsUnique_hilbertProjection_prod_fixedPt`.
- **Affine subgradient half-spaces (`PaperLib.Optimization`)**: `PaperLib.Optimization.affineHalfspace`, `PaperLib.Optimization.affineHalfspace_def`, `PaperLib.Optimization.mem_affineHalfspace_iff`, `PaperLib.Optimization.isClosed_affineHalfspace`, `PaperLib.Optimization.convex_affineHalfspace`, `PaperLib.Optimization.sublevel_subset_affineHalfspace_of_mem_subdifferential`, `PaperLib.Optimization.le_norm_mul_norm_sub_of_mem_affineHalfspace`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Zhao 2014](https://doi.org/10.1080/02331934.2014.883515), *Solving split equality fixed-point problem of quasi-nonexpansive mappings without prior knowledge of operators norms*; [Dong, He & Zhao 2014](https://doi.org/10.1080/02331934.2014.895897), *Solving the split equality problem without prior knowledge of operator norms*; [Censor & Elfving 1994](https://doi.org/10.1007/bf02142692), *A multiprojection algorithm using Bregman projections in a product space*


### Maingé–He–Yang Subsequence-Controlled Contraction-Perturbation Recurrence

`PaperLib.Optimization.FirstOrder.SplitEquality.MaingeRecurrence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SplitEquality/MaingeRecurrence.lean) · 3 public theorems · 0 definitions · 331 lines

Non-monotone two-inequality scalar convergence lemma (Maingé 2008; He–Yang 2013) governing Halpern, viscosity, and self-adaptive projection algorithms in Hilbert spaces when the Lyapunov error sequence `θ n` does not decay monotonically:

**Main declarations**

- `PaperLib.Optimization.mainge_tendsto_zero_of_forall_pos`: eventual form with the threshold relative error condition `∀ ε > 0, ∀ᶠ k, τ (φ k) ≤ ε`.
- `PaperLib.Optimization.mainge_tendsto_zero_eventually`: eventual `limsup`-guarded form matching the standard Banach/Hilbert Halpern–viscosity reduction.
- `PaperLib.Optimization.mainge_tendsto_zero`: global `∀ n` form (`0 < δ n < 1`, `∑ δ n = ∞`, `ζ n → 0`, and `η (φ k) → 0 → IsBoundedUnder (· ≤ ·) atTop (τ ∘ φ) ∧ limsup (τ ∘ φ) atTop ≤ 0`).

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Maingé 2008](https://doi.org/10.1007/s11228-008-0102-z), *Strong Convergence of Projected Subgradient Methods for Nonsmooth and Nonstrictly Convex Minimization*; [He & Yang 2013](https://doi.org/10.1155/2013/942315), *Solving the Variational Inequality Problem Defined on Intersection of Finite Level Sets*; [Xu 2002](https://doi.org/10.1112/s0024610702003332), *Iterative Algorithms for Nonlinear Operators*


### Forward–Backward and Douglas–Rachford Envelopes in Hilbert Spaces

`PaperLib.Optimization.FirstOrder.SplittingEnvelope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SplittingEnvelope.lean) · 19 public theorems · 5 definitions · 1,348 lines

Real-valued forward–backward (`FB`) and Douglas–Rachford (`DR`) splitting envelopes associated with a structured composite objective $F(x) = f(x) + g(x)$ on a real Hilbert space $H$, where $f : H \to \mathbb{R}$ is differentiable with $L$-Lipschitz gradient $\nabla f : H \to H$ and $g : H \to \overline{\mathbb{R}}$ is proper, lower semicontinuous, and convex:

1. **Operators and envelopes**: forward–backward step $p_\mu(x) = \mathrm{prox}_{\mu g}(x - \mu \nabla f(x))$ (`Optimization.fbStep`), generalized gradient mapping $G_\mu(x) = \mu^{-1}(x - p_\mu(x))$ (`Optimization.fbGradMap`), quadratic majorant $J_\mu(x, y)$ (`Optimization.fbMajorant`), forward–backward envelope $\mathcal{F}_\mu(x)$ (`Optimization.fbEnvelope`), and Douglas–Rachford envelope $\mathcal{D}_\mu(z) = \mathcal{F}_\mu(\mathrm{prox}_{\mu f}(z))$ (`Optimization.drEnvelope`).
2. **Quadratic-majorant representation, sandwich bounds, and differentiability**: representation $\mathcal{F}_\mu(x) = F(p_\mu(x)) - \mu\langle \nabla f(x), G_\mu(x)\rangle + \frac{\mu}{2}\|G_\mu(x)\|^2$ (`Optimization.fbEnvelope_eq_sub_inner_add_norm_sq`), sandwich inequalities $F(p_\mu(x)) \le \mathcal{F}_\mu(x) \le F(x)$ (`Optimization.compositeObj_fbStep_le_fbEnvelope`, `Optimization.fbEnvelope_le_compositeObj`), and gradient formula $\nabla \mathcal{F}_\mu(x) = (I - \mu \nabla^2 f(x)) G_\mu(x)$ (`Optimization.hasGradientAt_fbEnvelope`).
3. **Convex quadratic smooth component**: when $f(x) = \frac{1}{2}\langle Q x, x\rangle + \langle q, x\rangle$ for a bounded symmetric operator $Q$ satisfying $m I \preceq Q \preceq L I$ ($0 \le m \le L$, $0 < \mu < 1/L$), exact strong convexity and smoothness constants $\tilde{m}, \tilde{L}$ of both $\mathcal{F}_\mu$ and $\mathcal{D}_\mu$ (`Optimization.fbEnvelope_quadratic_strongConvexOn`, `Optimization.fbEnvelope_quadratic_hasLipschitzGrad`, `Optimization.drEnvelope_quadratic_strongConvexOn`, `Optimization.drEnvelope_quadratic_hasLipschitzGrad`).
4. **Non-vacuity and sharpness witnesses**: concrete calculations on $\mathbb{R}$ verifying exact values and tightness of the smoothness and strong convexity constants.

**Main declarations**

- `Optimization.fbStep`, `Optimization.fbGradMap`, `Optimization.fbMajorant`, `Optimization.fbEnvelope`, `Optimization.drEnvelope`.
- `Optimization.fbEnvelope_eq_sub_inner_add_norm_sq`, `Optimization.compositeObj_fbStep_le_fbEnvelope`, `Optimization.fbEnvelope_le_compositeObj`, `Optimization.hasGradientAt_fbEnvelope`.
- `Optimization.fbEnvelope_quadratic_strongConvexOn`, `Optimization.fbEnvelope_quadratic_hasLipschitzGrad`, `Optimization.drEnvelope_quadratic_strongConvexOn`, `Optimization.drEnvelope_quadratic_hasLipschitzGrad`.
- `Optimization.exists_nontrivial_fbEnvelope_real`, `Optimization.not_strongConvexOn_fbEnvelope_quadratic_of_gt`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Themelis, Stella & Patrinos 2018](https://doi.org/10.1137/16m1080240), *Forward-backward envelope for the sum of two nonconvex functions: Further properties and nonmonotone linesearch algorithms*; [Parikh & Boyd 2014](https://doi.org/10.1561/2400000003), *Proximal Algorithms*


### Truncated Splitting-Newton Direction Recurrences and Superlinear Convergence

`PaperLib.Optimization.FirstOrder.SplittingNewton` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/SplittingNewton.lean) · 26 public theorems · 7 definitions · 957 lines

Theory and convergence results for regularized matrix-splitting Newton methods on finite-dimensional Euclidean spaces `EuclideanSpace ℝ ι`:

1. **Positive-semidefinite regularization contraction (`Matrix`)**: for real matrices `M, H : Matrix ι ι ℝ` with `M.PosSemidef` and `H.PosDef`, `M + H` is positive definite and invertible, `(M + H)⁻¹ * M` has complex spectral radius `< 1`, and `((M + H)⁻¹ * M) ^ k → 0`. A `Fin 2` counterexample shows sharpness when `M` is not positive semidefinite.
2. **Truncated splitting-Newton direction recurrence (`Optimization.splittingNewtonDir`)**: `d₀ = (M + H)⁻¹ *ᵥ g`, `d_{j+1} = (M + H)⁻¹ *ᵥ (g + M *ᵥ d_j)`, with closed-form geometric series identity `d_t = (1 - ((M + H)⁻¹ * M) ^ (t + 1)) *ᵥ (H⁻¹ *ᵥ g)` whenever `IsUnit (M + H)` and `IsUnit H`.
3. **Outer splitting-Newton iteration and Q-superlinear convergence**: `Optimization.splittingNewtonStep`, `Optimization.splittingNewtonIter`, stationary fixed points, Fréchet derivative at stationary points, `convergesQSuperlinearlyTo_splittingNewtonIter` under `α t → 1` (and `α t = 1 - δ ^ (t + 1)` for `δ ∈ [0, 1)`), plus `Fin 2` witnesses.

**Main declarations**

- **Positive-semidefinite regularization contraction (`Matrix`)**: `Matrix.PosSemidef.add_posDef`, `Matrix.PosSemidef.add_posDef_isUnit`, `Matrix.PosSemidef.spectralRadius_inv_add_mul_lt_one`, `Matrix.PosSemidef.tendsto_pow_inv_add_mul_nhds_zero`, `Matrix.exists_not_posSemidef_inv_add_mul_noncontractive_fin_two`.
- **Truncated splitting-Newton direction recurrence (`Optimization`)**: `Optimization.splittingNewtonDir`, `Optimization.splittingNewtonDir_def`, `Optimization.splittingNewtonDir_zero`, `Optimization.splittingNewtonDir_succ`, `Optimization.splittingNewtonDir_zero_grad`, `Optimization.splittingNewtonDir_zero_reg`, `Optimization.splittingNewtonDir_eq_one_sub_pow_mulVec_inv`, `Optimization.splittingNewtonDir_eq_one_sub_pow_mul_inv_mulVec`.
- **Outer iteration, Fréchet derivative & Q-superlinear convergence (`Optimization`)**: `Optimization.splittingNewtonStep`, `Optimization.splittingNewtonStep_def`, `Optimization.splittingNewtonStep_zero_step`, `Optimization.splittingNewtonStep_fixed_of_grad_zero`, `Optimization.splittingNewtonIter`, `Optimization.splittingNewtonIter_def`, `Optimization.splittingNewtonIter_zero`, `Optimization.splittingNewtonIter_succ`, `Optimization.splittingNewtonIter_fixed_of_grad_zero`, `Optimization.hasFDerivAt_splittingNewtonDir_at_stationary`, `Optimization.convergesQSuperlinearlyTo_splittingNewtonIter`, `Optimization.tendsto_norm_div_splittingNewtonIter`, `Optimization.convergesQSuperlinearlyTo_splittingNewtonIter_geomStep`.
- **Positive and sharpness `Fin 2` witnesses (`Optimization`)**: `Optimization.exists_splittingNewtonIter_qSuperlinear_fin_two`, `Optimization.exists_splittingNewtonIter_not_qSuperlinear_constStep_fin_two`, `Optimization.exists_splittingNewtonIter_not_qSuperlinear_geomStep_one_fin_two`.

**Sources**: [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Broyden, Dennis & Moré 1973](https://doi.org/10.1093/imamat/12.3.223), *On the Local and Superlinear Convergence of Quasi-Newton Methods*; [Chen, Qi & Sun 1998](https://doi.org/10.1090/s0025-5718-98-00932-6), *Global and superlinear convergence of the smoothing Newton method and its application to general box constrained variational inequalities*


### Stagewise Minibatch and Geometric-Decay Restart Schedulers

`PaperLib.Optimization.FirstOrder.StagewiseRestart` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StagewiseRestart.lean) · 23 public theorems · 8 definitions · 539 lines

Non-asymptotic stagewise restart accuracy guarantees and total sample/iteration complexity bounds:

1. **Stagewise minibatch doubling (`Optimization.minibatchRestartK`, `Optimization.minibatchRestartInitSteps`, `Optimization.minibatchRestartStageSteps`, `Optimization.minibatchRestartSampleBudget`)**: exponentially increasing minibatch sizes `m_k = 2^k` (`k ≥ 1`), accuracy guarantee `Optimization.minibatchRestart_error_le`, and sample-budget bounds `Optimization.minibatchRestartSampleBudget_le` and `Optimization.minibatchRestartSampleBudget_le_of_le`.
2. **Stagewise geometric step-size decay (`Optimization.geomRestartK`, `Optimization.geomRestartInitSteps`, `Optimization.geomRestartStageSteps`, `Optimization.geomRestartTotalSteps`)**: halving step sizes `δ_k = δ₀ / 2^k` under an arbitrary contraction rate map `ψ : ℝ → ℝ`, accuracy theorem `Optimization.geomRestart_error_le`, and linear-rate iteration complexity bounds `Optimization.geomRestartTotalSteps_le_of_linear` and `Optimization.geomRestartTotalSteps_le_of_linear_of_le`.
3. **Non-vacuity and sharpness witnesses**: concrete multi-stage witnesses and counterexamples.

**Main declarations**

- `Optimization.minibatchRestartK`, `Optimization.minibatchRestartK_def`, `Optimization.minibatchRestartInitSteps`, `Optimization.minibatchRestartInitSteps_def`, `Optimization.minibatchRestartInitSteps_zero_delta`, `Optimization.minibatchRestartInitSteps_zero_tau`, `Optimization.minibatchRestartStageSteps`, `Optimization.minibatchRestartStageSteps_def`, `Optimization.minibatchRestartStageSteps_zero_tau`, `Optimization.minibatchRestartSampleBudget`, `Optimization.minibatchRestartSampleBudget_def`, `Optimization.minibatchRestartSampleBudget_zero_tau`, `Optimization.minibatchRestart_error_le`, `Optimization.minibatchRestartSampleBudget_le`, `Optimization.minibatchRestartSampleBudget_le_of_le`.
- `Optimization.geomRestartK`, `Optimization.geomRestartK_def`, `Optimization.geomRestartInitSteps`, `Optimization.geomRestartInitSteps_def`, `Optimization.geomRestartInitSteps_zero_delta`, `Optimization.geomRestartStageSteps`, `Optimization.geomRestartStageSteps_def`, `Optimization.geomRestartTotalSteps`, `Optimization.geomRestartTotalSteps_def`, `Optimization.geomRestart_error_le`, `Optimization.geomRestartTotalSteps_le_of_linear`, `Optimization.geomRestartTotalSteps_le_of_linear_of_le`.
- `Optimization.minibatchRestart_error_witness`, `Optimization.geomRestart_linear_witness`, `Optimization.exists_not_minibatchRestart_error_of_zero_tau`, `Optimization.exists_not_minibatchRestart_error_before_K`.

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Ghadimi & Lan 2013](https://doi.org/10.1137/120880811), *Stochastic First- and Zeroth-Order Methods for Nonconvex Stochastic Programming*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*


### Coupled Stochastic Averaging Weights and Running Averages

`PaperLib.Optimization.FirstOrder.StochasticAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StochasticAveraging.lean) · 12 public theorems · 4 definitions · 924 lines

Flags: 2 formalization caveats

Reusable 1-based averaging weights, coupled scalar recurrences, and Bochner-expectation averaging inequalities for first-order and stochastic optimization:

1. **1-based averaging weights (`Optimization.avgGammaProd`)**: `Γ_0 = 1`, `Γ_t = ∏_{i = 1}^t (1 - δ_i)`, positivity, nonnegativity, unit upper bound, antitonicity, bridge `Optimization.avgGammaProd_eq_mul_cumProdWeight` to `Optimization.cumProdWeight`, exact reciprocal telescoping `∑_{i = 1}^t δ_i / Γ_i + 1 = Γ_t⁻¹`, and closed forms for constant, harmonic, quadratic, and capped schedules.
2. **Augmented weights and running averages**: `Optimization.augAvgWeight`, `Optimization.invAugAvgWeight`, `Optimization.weightedRunningAvg`, convex-set invariance, and one-step convexity inequality.
3. **Coupled averaging theorems**: deterministic coupled recurrences `Optimization.averaging_coupled_rec_le` and `Optimization.averaging_coupled_const_rec_le`, Bochner-expectation versions `Optimization.integral_convexOn_weightedRunningAvg_le` and `Optimization.integral_convexOn_weightedRunningAvg_const_le` (both with explicit integrability and via a nonnegative convex objective helper), and the probability-space Jensen corollary `Optimization.convexOn_integral_weightedRunningAvg_le`.
4. **Hypothesis sharpness**: counterexamples showing the necessity of `1 - c₁ * δ > 0` and `c₁ + c₂ > 0`.

**Main declarations**

- `Optimization.avgGammaProd`, `Optimization.avgGammaProd_def`, `Optimization.avgGammaProd_zero`, `Optimization.avgGammaProd_succ`, `Optimization.avgGammaProd_one`, `Optimization.avgGammaProd_pos`, `Optimization.avgGammaProd_nonneg`, `Optimization.avgGammaProd_le_one`, `Optimization.avgGammaProd_antitone`, `Optimization.avgGammaProd_eq_mul_cumProdWeight`, `Optimization.div_avgGammaProd_eq_inv_sub_inv`, `Optimization.sum_Icc_div_avgGammaProd_add_one`, `Optimization.avgGammaProd_mul_sum_Icc_div_avgGammaProd`, `Optimization.avgGammaProd_const`, `Optimization.avgGammaProd_harmonic`, `Optimization.avgGammaProd_quad`, `Optimization.avgGammaProd_min_harmonic`, `Optimization.avgGammaProd_min_quad`.
- `Optimization.augAvgWeight`, `Optimization.augAvgWeight_def`, `Optimization.invAugAvgWeight`, `Optimization.invAugAvgWeight_def`, `Optimization.augAvgWeight_nonneg`, `Optimization.augAvgWeight_pos`, `Optimization.augAvgWeight_lt_one`, `Optimization.augAvgWeight_le_one`, `Optimization.one_sub_augAvgWeight_eq`, `Optimization.augAvgWeight_invAugAvgWeight`, `Optimization.invAugAvgWeight_augAvgWeight`.
- `Optimization.weightedRunningAvg`, `Optimization.weightedRunningAvg_def`, `Optimization.weightedRunningAvg_zero`, `Optimization.weightedRunningAvg_succ`, `Optimization.weightedRunningAvg_apply`, `Optimization.weightedRunningAvg_mem`, `Optimization.weightedRunningAvg_mem_of_convexOn`, `Optimization.convexOn_weightedRunningAvg_succ_le`.
- `Optimization.averaging_coupled_rec_le`, `Optimization.averaging_coupled_const_rec_le`, `Optimization.integrable_convexOn_weightedRunningAvg_of_nonneg`, `Optimization.integral_convexOn_weightedRunningAvg_le`, `Optimization.integral_convexOn_weightedRunningAvg_le_of_nonneg`, `Optimization.integral_convexOn_weightedRunningAvg_const_le`, `Optimization.integral_convexOn_weightedRunningAvg_const_le_of_nonneg`, `Optimization.convexOn_integral_weightedRunningAvg_le`.
- `Optimization.exists_not_averaging_coupled_rec_of_neg_sub`, `Optimization.exists_not_averaging_coupled_const_rec_of_neg_sum`.

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*; [Robbins & Monro 1951](https://doi.org/10.1214/aoms/1177729586), *A Stochastic Approximation Method*


### Non-Convex Convergence of Stochastic Diagonal Preconditioned Optimization

`PaperLib.Optimization.FirstOrder.StochasticDiagConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StochasticDiagConvergence.lean) · 6 public theorems · 5 definitions · 1,441 lines

Expected weighted gradient bounds and `O(log T / √T)` non-convex stochastic convergence theorems for generalized Adam-type diagonal preconditioned methods on `EuclideanSpace ℝ ι` under standard Lean axioms, following Chen, Liu, Sun, and Hong (*On the Convergence of A Class of Adam-Type Algorithms for Non-Convex Optimization*, ICLR 2019, Theorem 3.1 and Corollary 3.1).

**Main declarations**

- `Optimization.stochasticDiagPrecond_expected_weighted_grad_sq_le`
- `Optimization.stochasticDiagPrecond_expected_weighted_grad_sq_le_predictable`
- `Optimization.stochasticDiagPrecond_min_expected_grad_sq_le_cmax`
- `Optimization.stochasticDiagPrecond_min_expected_grad_sq_le`
- `Optimization.stochasticDiagPrecond_bool_witness`
- `Optimization.stochasticDiagPrecond_beta_one_stall_witness`

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Ghadimi & Lan 2013](https://doi.org/10.1137/120880811), *Stochastic First- and Zeroth-Order Methods for Nonconvex Stochastic Programming*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*


### Stochastic Diagonal Preconditioned Optimization: Recurrences, Bounds, and Noise Lemmas

`PaperLib.Optimization.FirstOrder.StochasticDiagPrecond` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StochasticDiagPrecond.lean) · 41 public theorems · 14 definitions · 678 lines

Foundational definitions, pathwise momentum and variation bounds, dimension-independent constants, and causal noise decomposition lemmas for generalized Adam-type diagonal preconditioned methods on `EuclideanSpace ℝ ι` over a probability space `(Ω, m₀, μ)` under standard Lean axioms, following Chen, Liu, Sun, and Hong (*On the Convergence of A Class of Adam-Type Algorithms for Non-Convex Optimization*, ICLR 2019).

**Main declarations**

- `Optimization.adamMomentumSeq` (`adamMomentumSeq_def`, `adamMomentumSeq_zero`, `adamMomentumSeq_succ`, `adamMomentumSeq_apply`, `adamMomentumSeq_zero_apply`, `adamMomentumSeq_succ_apply`), `Optimization.diagPrecondStep` (`diagPrecondStep_def`, `diagPrecondStep_apply`), `Optimization.diagPrecondIter` (`diagPrecondIter_def`, `diagPrecondIter_zero`, `diagPrecondIter_succ`, `diagPrecondIter_one`).
- `Optimization.biasCorrectedStepSeq` (`biasCorrectedStepSeq_def`, `biasCorrectedStepSeq_apply`, `biasCorrectedStepSeq_one`, `biasCorrectedStepSeq_pos`, `Optimization.le_biasCorrectedStepSeq`, `Optimization.biasCorrectedStepSeq_le`, `Optimization.div_biasCorrectedStepSeq_mono`).
- `Optimization.norm_adamMomentumSeq_le`, `Optimization.abs_adamMomentumSeq_apply_le`, `Optimization.sum_sq_diagPrecond_momentum_le`, `Optimization.sum_inv_nat_le_one_add_log`, `Optimization.sum_effectiveStep_l1_le`, `Optimization.sum_effectiveStep_l2_sq_le`.
- `Optimization.adamDiagC₁` (`adamDiagC₁_def`, `adamDiagC₁_nonneg`), `Optimization.adamDiagC₂` (`adamDiagC₂_def`, `adamDiagC₂_nonneg`), `Optimization.adamDiagPredC₂` (`adamDiagPredC₂_def`, `adamDiagPredC₂_nonneg`), `Optimization.adamDiagC₃` (`adamDiagC₃_def`, `adamDiagC₃_nonneg`), `Optimization.adamDiagInitBound` (`adamDiagInitBound_def`), `Optimization.adamDiagPredInitBound` (`adamDiagPredInitBound_def`), `Optimization.adamCorC₁` (`adamCorC₁_def`), `Optimization.adamCorC₂` (`adamCorC₂_def`), `Optimization.adamCorC₃` (`adamCorC₃_def`), `Optimization.adamCorC₄` (`adamCorC₄_def`).
- `Optimization.integral_sum_grad_mul_noise_div_eq_zero`, `Optimization.integral_sum_grad_mul_noise_causal_le`.

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Hazan 2016](https://doi.org/10.1561/2400000013), *Introduction to Online Convex Optimization*; [Ghadimi & Lan 2013](https://doi.org/10.1137/120880811), *Stochastic First- and Zeroth-Order Methods for Nonconvex Stochastic Programming*; [Robbins & Monro 1951](https://doi.org/10.1214/aoms/1177729586), *A Stochastic Approximation Method*


### Stochastic Gradient Descent under the Expected-Smoothness ABC Condition

`PaperLib.Optimization.FirstOrder.StochasticGradientABC` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StochasticGradientABC.lean) · 33 public theorems · 4 definitions · 1,130 lines

Nonconvex stochastic gradient descent (SGD) convergence theory under the general `(A, B, C)` expected-smoothness second-moment condition of Khaled and Richtárik (2020, Corollary 1) on an arbitrary real Hilbert space, together with finite-sum variance decomposition for pairwise independent Hilbert-space random vectors and non-vacuity / sharpness witnesses.

**Main declarations**

- `Optimization.IsStochasticGradABC`, `Optimization.isStochasticGradABC_def`, `Optimization.isStochasticGradABC_iff`: unbiasedness and `(A, B, C)` second-moment condition $\mathbb{E}[\|G(x, \xi)\|^2] \le 2 A (f(x) - f_{\mathrm{low}}) + B \|\nabla f(x)\|^2 + C$.
- `Optimization.integral_norm_sq_eq_norm_integral_sq_add_variance`, `Optimization.integral_inner_eq_inner_integral_of_indepFun`, `Optimization.integral_norm_sum_sq_sub_integral_eq_of_indepFun`, `Optimization.integral_norm_sum_sq_of_indepFun`: variance identity and additivity of variance for pairwise independent square-integrable random vectors in a Hilbert space.
- `Optimization.sgdStepSize`, `Optimization.sgdStepSize_def`, `Optimization.sgdStepSize_A_zero`, `Optimization.sgdStepSize_pos`, `Optimization.sgdStepSize_mul_B_le_one`, `Optimization.sgdStepSize_mul_C_le_half_eps`, `Optimization.sgdStepSize_sq_mul_A_K_le_one`, `Optimization.sgdIterates`, `Optimization.sgdIterates_zero`, `Optimization.sgdIterates_succ`: guarded Khaled–Richtárik stepsize and SGD iteration sequence.
- `Optimization.bernoulli_one_add_inv_pow_ge`, `Optimization.sum_abcWeight_ge_half_mul`, `Optimization.abc_scalar_weighted_bound`, `Optimization.abc_scalar_avg_bound_of_A_zero`, `Optimization.integral_sub_fLow_succ_le_of_abc`, `Optimization.sgdIterates_memLp_and_descent`: deterministic geometric-weight telescoping and stochastic one-step ABC descent.
- `Optimization.sgd_abc_convergence_of_iIndepFun`, `Optimization.sgd_abc_convergence_infinitePi`, `Optimization.sgd_bc_avg_convergence_of_iIndepFun`, `Optimization.sgd_bc_avg_convergence_infinitePi`: Khaled–Richtárik `12`-constant minimum-iterate rate and `A = 0` exact average-iterate rate (`8`-constant form for `B = 2`).
- `Optimization.exists_sgd_abc_gaussian_witness`, `Optimization.not_sgd_abc_without_stepsize_cap`: nontrivial positive and sharpness witnesses.

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Ghadimi & Lan 2013](https://doi.org/10.1137/120880811), *Stochastic First- and Zeroth-Order Methods for Nonconvex Stochastic Programming*; [Bertsekas & Tsitsiklis 2000](https://doi.org/10.1137/s1052623497331063), *Gradient Convergence in Gradient methods with Errors*


### Stochastic Convex Optimization Excess Risk and Heavy-Tailed Subgradient Moments

`PaperLib.Optimization.FirstOrder.StochasticRisk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StochasticRisk.lean) · 40 public theorems · 8 definitions · 1,374 lines

Reusable definitions and structural theorems for stochastic convex optimization on real inner product spaces: minimum population risk, expected excess risk for measure-valued and seed-randomized learning algorithms, quadratic-regularized empirical risk and its strong convexity, and a three-tier hierarchy of heavy-tailed stochastic subgradient moment conditions (uniform, pointwise, and coordinatewise) together with Lyapunov moment monotonicity, population risk Lipschitz continuity, and non-vacuity / separation witnesses.

**Main declarations**

- **Minimum population risk, excess risk, and regularized empirical risk**: `Optimization.minPopulationRisk`, `Optimization.minPopulationRisk_le`, `Optimization.le_minPopulationRisk`, `Optimization.excessRisk`, `Optimization.excessRisk_eq_integral_sub`, `Optimization.excessRisk_nonneg`, `Optimization.seedExcessRisk`, `Optimization.seedExcessRisk_eq_excessRisk`, `Optimization.seedExcessRisk_nonneg`, `Optimization.regEmpiricalRisk`, `Optimization.regEmpiricalRisk_zero`, `Optimization.convexOn_empiricalRisk`, `Optimization.strongConvexOn_regEmpiricalRisk`, `Optimization.convexOn_populationRisk`, `Optimization.strongConvexOn_populationRisk`.
- **Pointwise subgradient supremum and heavy-tailed moment conditions**: `Optimization.subgradSupNormPow`, `Optimization.subgradSupNormPow_nonneg`, `Optimization.norm_rpow_le_subgradSupNormPow`, `Optimization.subgradSupNormPow_le_of_forall_norm_le`, `Optimization.HasUniformSubgradMoment`, `Optimization.HasPointwiseSubgradMoment`, `Optimization.HasCoordSubgradMoment`.
- **Hierarchy, monotonicity, and regularity theorems**: `Optimization.HasUniformSubgradMoment.hasPointwiseSubgradMoment`, `Optimization.hasUniformSubgradMoment_of_uniform_bound`, `Optimization.HasUniformSubgradMoment.abs_populationRisk_sub_le`, `Optimization.HasPointwiseSubgradMoment.lower_moment`, `Optimization.HasUniformSubgradMoment.lower_moment`, `Optimization.HasCoordSubgradMoment.lower_moment`, `Optimization.HasCoordSubgradMoment.integral_norm_grad_sub_rpow_le`, `Optimization.HasCoordSubgradMoment.integral_norm_grad_rpow_le`, `Optimization.HasCoordSubgradMoment.hasPointwiseSubgradMoment`.
- **Non-vacuity and separation witnesses**: `Optimization.exists_hasUniformSubgradMoment_linear`, `Optimization.exists_hasCoordSubgradMoment_linear`, `Optimization.exists_not_hasUniformSubgradMoment`.

**Sources**: [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*; [Yuan, Hong, Ho & Jiang 2018](https://doi.org/10.1016/j.automatica.2017.12.053), *Optimal distributed stochastic mirror descent for strongly convex optimization*; [Bubeck 2015](https://doi.org/10.1561/2200000050), *Convex Optimization: Algorithms and Complexity*


### Coordinatewise Unbiased Stochastic Sparsification

`PaperLib.Optimization.FirstOrder.StochasticSparsification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StochasticSparsification.lean) · 23 public theorems · 4 definitions · 461 lines

Foundational probability and encoding theory for coordinatewise unbiased stochastic sparsification (Wangni et al., NeurIPS 2018) on `EuclideanSpace ℝ ι` over a finite index type `ι`:

- **Product Bernoulli mask law (`Optimization.bernoulliMaskLaw`)**: product probability measure on `ι → ℝ` whose coordinates are independent Bernoulli variables `Ber(1, 0, p i)` (clamped to `[0, 1]`), with exact coordinate expectation `p i`, variance `p i * (1 - p i)`, and mutual / pairwise coordinate independence.
- **Unbiased stochastic sparsifier (`Optimization.stochasticSparsify`)**: coordinatewise rescaled masking `WithLp.toLp 2 (fun i ↦ ω i * (g i / p i))`, together with measurability `Optimization.measurable_stochasticSparsify`, integrability `Optimization.integrable_stochasticSparsify`, exact unbiasedness `Optimization.integral_stochasticSparsify`, exact variance `Optimization.integral_norm_sq_stochasticSparsify_sub`, and second-moment decomposition `Optimization.integral_norm_sq_stochasticSparsify`.
- **Sparse index-value encoding (`Optimization.sparseEncode`, `Optimization.sparseDecode`)**: lossless round-trip reconstruction `Optimization.sparseDecode_sparseEncode`, exact $\ell_0$ support cardinality `Optimization.card_sparseEncode_eq_l0Norm`, and expected support cardinality `Optimization.integral_card_sparseEncode_stochasticSparsify`.

**Main declarations**

- `Optimization.bernoulliMaskLaw`, `Optimization.bernoulliMaskLaw_def`, `Optimization.isProbabilityMeasure_bernoulliMaskLaw`, `Optimization.integral_eval_bernoulliMaskLaw`, `Optimization.variance_eval_bernoulliMaskLaw`, `Optimization.iIndepFun_eval_bernoulliMaskLaw`, `Optimization.indepFun_eval_bernoulliMaskLaw`.
- `Optimization.stochasticSparsify`, `Optimization.stochasticSparsify_def`, `Optimization.stochasticSparsify_apply`, `Optimization.stochasticSparsify_zero_left`, `Optimization.stochasticSparsify_one`, `Optimization.stochasticSparsify_eq_self_of_prob_eq_one`, `Optimization.stochasticSparsify_prob_one`, `Optimization.measurable_stochasticSparsify`, `Optimization.integrable_stochasticSparsify`, `Optimization.integral_stochasticSparsify`, `Optimization.integral_norm_sq_stochasticSparsify_sub`, `Optimization.integral_norm_sq_stochasticSparsify`.
- `Optimization.sparseEncode`, `Optimization.sparseEncode_def`, `Optimization.mem_sparseEncode_iff`, `Optimization.sparseDecode`, `Optimization.sparseDecode_def`, `Optimization.sparseDecode_apply`, `Optimization.sparseDecode_sparseEncode`, `Optimization.card_sparseEncode_eq_l0Norm`, `Optimization.integral_card_sparseEncode_stochasticSparsify`.

**Sources**: [Billingsley 1999](https://doi.org/10.1002/9780470316962), *Convergence of Probability Measures*; [Bogachev 2007](https://doi.org/10.1007/978-3-540-34514-5), *Measure Theory*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Han, Wang & Leung 2020](https://doi.org/10.1109/icdcs47774.2020.00026), *Adaptive Gradient Sparsification for Efficient Federated Learning: An Online Learning Approach*


### Stochastic Projected Variational Inequalities and Sublinear $O(1/k)$ Convergence

`PaperLib.Optimization.FirstOrder.StochasticVI` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StochasticVI.lean) · 16 public theorems · 2 definitions · 577 lines

Deterministic harmonic recurrence bounds, one-step Euclidean projection inequalities, coercivity domain-diameter bounds, and $O(1/k)$ mean-squared error convergence for stochastic projected variational inequality methods on strongly monotone operators:

1. **Harmonic sublinear scalar recurrence (`Optimization.harmonic_sublinear_recurrence`)**: any real sequence `(d_k)` with `d 0 ≤ S` (`0 ≤ S`) and `d (k + 1) ≤ (1 - 2 / (k + 2)) * d k + S / (k + 2) ^ 2` satisfies `d k ≤ S / (k + 1)` for all `k : ℕ`.
2. **Projected VI step and Euclidean expansion (`Optimization.stochasticVIStep`, `Optimization.norm_hilbertProjection_sub_smul_sq_le`)**: metric projection step `P_K(z - γ • g)`, feasibility, fixed-point characterization on variational inequality solutions, and the one-step squared-distance inequality `‖P_K(z - γ • g) - zStar‖ ^ 2 ≤ ‖z - zStar‖ ^ 2 - 2 * γ * ⟪g, z - zStar⟫ + γ ^ 2 * ‖g‖ ^ 2`.
3. **Coercivity / initial-distance bounds (`Optimization.norm_sub_le_of_stronglyMonotone_zero`, `Optimization.norm_sub_le_two_mul_div_of_stronglyMonotone`)**: if `G` is `κ`-strongly monotone (`0 < κ`) on `K` with `zStar ∈ K`, `G zStar = 0`, and `∀ z ∈ K, ‖G z‖ ≤ M`, then `‖z - zStar‖ ≤ M / κ` and `(1 / 2) * ‖z - zStar‖ ^ 2 ≤ M ^ 2 / (2 * κ ^ 2)` for all `z ∈ K`, specializing for `M = 2 * C` (`0 ≤ C`) to `2 * C / κ` and `2 * C ^ 2 / κ ^ 2`.
4. **Stochastic projected VI $O(1/k)$ convergence (`Optimization.stochasticProjectedVI_half_mse_le`, `Optimization.stochasticProjectedVI_mse_le`)**: under step sizes `γ_k = 1 / (κ * (k + 2))`, unbiased inner-product expectations, and second-moment bound `𝔼[‖g_k‖ ^ 2] ≤ 4 * C ^ 2`, the iterates satisfy `𝔼[‖z_k - zStar‖ ^ 2] ≤ 4 * C ^ 2 / (κ ^ 2 * (k + 1))` for all `k : ℕ`.
5. **Non-vacuity and sharpness witnesses**: an explicit witness on `K = Set.Icc (-1 : ℝ) 1` with `G z = z`, `zStar = 0`, `C = 1 / 2`, `κ = 1`, and `P = Measure.dirac ()`, together with a monotone non-strongly-monotone counterexample (`G = 0`) remaining at distance `1`.

**Main declarations**

- **Harmonic recurrence**: `Optimization.harmonic_sublinear_recurrence`.
- **Projected VI step & Euclidean expansion**: `Optimization.stochasticVIStep`, `Optimization.stochasticVIStep_def`, `Optimization.stochasticVIStep_mem`, `Optimization.stochasticVIStep_eq_self`, `Optimization.stochasticVIStep_zero_step`, `Optimization.stochasticVIStep_eq_self_iff`, `Optimization.norm_hilbertProjection_sub_smul_sq_le`, `Optimization.norm_stochasticVIStep_sub_sq_le`.
- **Coercivity bounds**: `Optimization.norm_sub_le_of_stronglyMonotone_zero`, `Optimization.half_norm_sub_sq_le_of_stronglyMonotone_zero`, `Optimization.norm_sub_le_two_mul_div_of_stronglyMonotone`, `Optimization.half_norm_sub_sq_le_two_mul_div_of_stronglyMonotone`.
- **Stochastic VI convergence**: `Optimization.stochasticProjectedVI_half_mse_le`, `Optimization.stochasticProjectedVI_mse_le`.
- **Witnesses**: `Optimization.exists_stochasticProjectedVI_witness`, `Optimization.exists_stochasticVIStep_not_tendsto_of_not_stronglyMonotone`.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nemirovski, Juditsky, Lan & Shapiro 2009](https://doi.org/10.1137/070704277), *Robust Stochastic Approximation Approach to Stochastic Programming*; [Robbins & Monro 1951](https://doi.org/10.1214/aoms/1177729586), *A Stochastic Approximation Method*


### Subgradient Superiorized DSAP and Strict Fejér Monotonicity

`PaperLib.Optimization.FirstOrder.StrictFejer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StrictFejer.lean) · 21 public theorems · 7 definitions · 918 lines

This module formalizes weak superiorization via subgradient-steered dynamic string-averaging projections (Algorithm 1 + Algorithm 2) and Censor–Zaslavski's convergence and strict Fejér monotonicity theorem on complete real inner product spaces:

1. **Subgradient Superiorized DSAP (`subgradSuperDir`, `IsSubgradSuperDSAPSeq`, `subgradSuperDSAPRun`)**: normalized negative subgradient perturbation directions (defaulting to `0` at unconstrained global minimizers where `0 ∈ hilbertSubdiff φ y`), nonemptiness of `hilbertSubdiff φ y` for continuous convex `φ`, constructive execution of Algorithm 1 on any Hilbert space, bounded-perturbation reduction, and vanishing of inner excursions.
2. **Convergence and strict Fejér monotonicity (`strict_fejer_monotone_superiorized_dsap`)**: under bounded regularity of nonempty closed convex constraints `C i`, convexity and continuity of `φ : H → ℝ`, and local `LBar`-Lipschitz continuity around a nonempty subset `CStar` of constrained minimizers `CMin`, every `IsSubgradSuperDSAPSeq` trajectory converges in norm to some `yStar ∈ ⋂ i, C i`, and satisfies the mutually exclusive dichotomy (`Xor`): either `yStar ∈ CMin`, or `yStar ∉ CMin` and there exist `k₀ : ℕ` and `c₀ ∈ (0, 1)` with quantitative and strict squared-distance Fejér decrease toward every `x ∈ CStar` for all `k ≥ k₀`, together with the `Finset.Ico 1 (NSeq k)` tail-sum corollary and `[FiniteDimensional ℝ H]` specializations (including automatic local Lipschitz bounds on compact subsets `CStar`).
3. **Concrete 2D Euclidean witnesses (`strictFejerConstraintFin2`, `strict_fejer_superiorized_dsap_fin2_witness`)**: on `EuclideanSpace ℝ (Fin 2)` with two orthogonal closed halfspaces intersecting in `[0, +∞) × {0}` and `φ(u₀, u₁) = u₀`, Algorithm 1 realizes both alternatives of the strict Fejér dichotomy depending on the initial point, while strictly reducing the objective relative to the unperturbed DSAP limit.

**Main declarations**

- **Subgradient directions & Algorithm 1**: `Optimization.subgradSuperDir` (`_def`, `_of_zero_mem`, `_of_zero_notMem`), `Optimization.norm_subgradSuperDir_le_one`, `Optimization.norm_subgradSuperDir_eq_one`, `Optimization.IsSubgradSuperDSAPSeq` (`_def`, `_iff`, `inner_sum_eq`, `norm_inner_sub_le`, `summable_norm_inner_end_sub`), `Optimization.subgradSuperInnerLoop`, `Optimization.subgradSuperDSAPRun` (`_zero`, `_succ`), `Optimization.isSubgradSuperDSAPSeq_subgradSuperDSAPRun`.
- **Strict Fejér monotonicity**: `Optimization.convex_constrainedMinSet`, `Optimization.isClosed_constrainedMinSet`, `Optimization.strict_fejer_monotone_superiorized_dsap`, `Optimization.strict_fejer_monotone_superiorized_dsap_xor`, `Optimization.strict_fejer_monotone_superiorized_dsap_ico_and_strict`, `Optimization.strict_fejer_monotone_superiorized_dsap_of_finiteDimensional`, `Optimization.strict_fejer_monotone_superiorized_dsap_of_compact_finiteDimensional`.
- **Witnesses**: `Optimization.strictFejerConstraintFin2`, `Optimization.strictFejerObjFin2`, `Optimization.strict_fejer_superiorized_dsap_fin2_witness`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Peypouquet 2015](https://doi.org/10.1007/978-3-319-13710-0), *Convex Optimization in Normed Spaces*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*; [Censor & Zaslavski 2012](https://doi.org/10.1007/s10589-012-9491-x), *Convergence and perturbation resilience of dynamic string-averaging projection methods*; [Bargetz, Reich & Zalas 2017](https://doi.org/10.1007/s11075-017-0310-4), *Convergence properties of dynamic string-averaging projection methods in the presence of perturbations*; [Censor, Davidi & Herman 2010](https://doi.org/10.1088/0266-5611/26/6/065008), *Perturbation resilience and superiorization of iterative algorithms*; [Combettes 2001](https://doi.org/10.1016/s1570-579x(01)80010-0), *Quasi-Fejérian Analysis of Some Optimization Algorithms*


### Canonical String Schemes and Dynamic String-Averaging Projection Convergence

`PaperLib.Optimization.FirstOrder.StringAveraging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StringAveraging.lean) · 28 public theorems · 4 definitions · 699 lines

This module instantiates Censor and Zaslavski's Dynamic String-Averaging Projection (DSAP) framework on canonical parallel Cimmino and cyclic Kaczmarz schemes and proves strong norm convergence and bounded perturbation resilience in real Hilbert spaces:

- **Canonical parallel Cimmino and cyclic Kaczmarz schemes** (`namespace Optimization`): simultaneous singleton-string sets `Optimization.parallelStringSet` with uniform weights `Optimization.uniformStringWeight`, full-sweep cyclic strings `Optimization.cyclicString`, and membership in the uniform string-weight class `Optimization.boundedStringPairs`.
- **Uniform additive quasi-Fejér Cauchy criterion** (`namespace Optimization`): boundedness, tail oscillation, and strong norm convergence to closed target sets under uniform additive quasi-Fejér inequalities with vanishing set distance.
- **Strong convergence and perturbation resilience of DSAP** (`namespace Optimization`): strong norm convergence of perturbed and unperturbed DSAP algorithms under Bauschke–Borwein bounded regularity (`Optimization.dsap_perturbed_tendsto`, `Optimization.dsap_tendsto`), stationary iterate convergence and bounded perturbation resilience of `stringAvgProj`, and unconditional proper-space and finite-dimensional specializations (including parallel Cimmino and cyclic Kaczmarz schemes).

**Main declarations**

- `Optimization.parallelStringSet`, `Optimization.parallelStringSet_def`, `Optimization.mem_parallelStringSet_iff`, `Optimization.card_parallelStringSet`, `Optimization.uniformStringWeight`, `Optimization.uniformStringWeight_def`, `Optimization.uniformStringWeight_apply`, `Optimization.stringAvgProj_parallelStringSet`, `Optimization.parallelStringSet_mem_boundedStringPairs`, `Optimization.boundedStringPairs_nonempty`.
- `Optimization.cyclicString`, `Optimization.cyclicString_def`, `Optimization.length_cyclicString`, `Optimization.mem_cyclicString`, `Optimization.stringAvgProj_cyclicString`, `Optimization.cyclicString_mem_boundedStringPairs`.
- `Optimization.isBounded_range_of_norm_sub_le_add`, `Optimization.norm_sub_le_two_mul_infDist_add_tsum`, `Optimization.exists_mem_and_tendsto_of_norm_sub_le_add_of_tendsto_infDist_zero`.
- `Optimization.dsap_perturbed_tendsto`, `Optimization.dsap_additive_perturbed_tendsto`, `Optimization.dsap_tendsto`, `Optimization.tendsto_iterate_stringAvgProj`, `Optimization.isBoundedPerturbationResilient_stringAvgProj`, `Optimization.dsap_perturbed_tendsto_properSpace`, `Optimization.dsap_additive_perturbed_tendsto_properSpace`, `Optimization.dsap_perturbed_tendsto_finiteDimensional`, `Optimization.dsap_additive_perturbed_tendsto_finiteDimensional`, `Optimization.isBoundedPerturbationResilient_cimmino_properSpace`, `Optimization.isBoundedPerturbationResilient_cyclicString_properSpace`, `Optimization.dsapHalfspaceFamilyFin2`, `Optimization.dsap_halfspace_fin2_witness`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Peypouquet 2015](https://doi.org/10.1007/978-3-319-13710-0), *Convex Optimization in Normed Spaces*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*; [Censor, Elfving & Herman 2001](https://doi.org/10.1016/s1570-579x(01)80009-4), *Averaging Strings of Sequential Iterations for Convex Feasibility Problems*; [Censor & Tom 2003](https://doi.org/10.1080/10556780310001610484), *Convergence of String-Averaging Projection Schemes for Inconsistent Convex Feasibility Problems*; [Censor & Zaslavski 2012](https://doi.org/10.1007/s10589-012-9491-x), *Convergence and perturbation resilience of dynamic string-averaging projection methods*; [Bargetz, Reich & Zalas 2017](https://doi.org/10.1007/s11075-017-0310-4), *Convergence properties of dynamic string-averaging projection methods in the presence of perturbations*


### Index Strings, String Projections, and Feasibility Dissipation

`PaperLib.Optimization.FirstOrder.StringProjection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StringProjection.lean) · 53 public theorems · 8 definitions · 814 lines

This module formalizes Censor and Zaslavski's string-averaging projection operators and their feasibility dissipation calculus on real Hilbert spaces:

- **Index strings, fit sets, and string-averaging operator classes** (`namespace Optimization`): sequential string projections `Optimization.stringProj` via left-to-right composition of `Metric.nearestPointProj`, fit finite string families `Optimization.IsFitStringSet`, admissible positive convex string weights `Optimization.IsAdmissibleStringWeights` and `Optimization.admissibleStringPairs`, convex string-averaging operators `Optimization.stringAvgProj`, and uniform string-weight bounds `Optimization.IsBoundedStringWeights` and `Optimization.boundedStringPairs`.
- **Fixed-point characterization, nonexpansiveness, and uniform feasibility dissipation** (`namespace Optimization`): intersection fixed-point preservation and exact fixed-point characterization `Function.fixedPoints (stringAvgProj Cfam Ω w) = ⋂ i, Cfam i`, $1$-Lipschitz nonexpansiveness of `stringProj` and `stringAvgProj`, cumulative step dissipation `Optimization.stringDissipation`, telescoping Pythagoras and single-string infimum-distance dissipation bounds, and uniform feasibility dissipation across `boundedStringPairs`.

**Main declarations**

- `Optimization.stringProj`, `Optimization.stringProj_def`, `Optimization.stringProj_nil`, `Optimization.stringProj_cons`, `Optimization.stringProj_append`, `Optimization.stringProj_singleton`.
- `Optimization.IsFitStringSet`, `Optimization.isFitStringSet_def`, `Optimization.isFitStringSet_iff`, `Optimization.IsFitStringSet.ne_nil`, `Optimization.IsFitStringSet.length_pos`, `Optimization.IsFitStringSet.exists_mem`, `Optimization.IsFitStringSet.nonempty`.
- `Optimization.IsAdmissibleStringWeights`, `Optimization.isAdmissibleStringWeights_def`, `Optimization.isAdmissibleStringWeights_iff`, `Optimization.IsAdmissibleStringWeights.isFitStringSet`, `Optimization.IsAdmissibleStringWeights.pos`, `Optimization.IsAdmissibleStringWeights.nonneg`, `Optimization.IsAdmissibleStringWeights.sum_eq_one`, `Optimization.IsAdmissibleStringWeights.nonempty_index`, `Optimization.admissibleStringPairs`, `Optimization.admissibleStringPairs_def`, `Optimization.mem_admissibleStringPairs_iff`.
- `Optimization.stringAvgProj`, `Optimization.stringAvgProj_def`, `Optimization.stringAvgProj_singleton`.
- `Optimization.IsBoundedStringWeights`, `Optimization.isBoundedStringWeights_def`, `Optimization.isBoundedStringWeights_iff`, `Optimization.IsBoundedStringWeights.isAdmissibleStringWeights`, `Optimization.IsBoundedStringWeights.length_le`, `Optimization.IsBoundedStringWeights.le_weight`, `Optimization.IsBoundedStringWeights.one_le_qBar`, `Optimization.boundedStringPairs`, `Optimization.boundedStringPairs_def`, `Optimization.mem_boundedStringPairs_iff`, `Optimization.boundedStringPairs_subset_admissibleStringPairs`.
- `Optimization.stringProj_eq_self_of_mem_iInter`, `Optimization.stringAvgProj_eq_self_of_mem_iInter`, `Optimization.IsAdmissibleStringWeights.stringAvgProj_eq_self_of_mem_iInter`, `Optimization.fixedPoints_stringAvgProj_eq_iInter`.
- `Optimization.stringDissipation`, `Optimization.stringDissipation_def`, `Optimization.stringDissipation_nil`, `Optimization.stringDissipation_cons`, `Optimization.stringDissipation_nonneg`, `Optimization.norm_stringProj_sub_le`, `Optimization.lipschitzWith_one_stringProj`, `Optimization.norm_stringAvgProj_sub_le`, `Optimization.lipschitzWith_one_stringAvgProj`, `Optimization.IsAdmissibleStringWeights.lipschitzWith_one_stringAvgProj`, `Optimization.IsAdmissibleStringWeights.norm_stringAvgProj_sub_le`, `Optimization.norm_stringProj_sub_sq_le_sub_stringDissipation`, `Optimization.infDist_sq_le_length_mul_stringDissipation`, `Optimization.norm_stringProj_sub_sq_le_sub_infDist_sq_div`, `Optimization.norm_sub_stringProj_sq_le_length_mul_stringDissipation`, `Optimization.norm_sub_stringProj_sq_le`, `Optimization.norm_sub_stringAvgProj_sq_le`, `Optimization.norm_stringAvgProj_sub_sq_le_sub_div_mul_infDist_sq`, `Optimization.norm_sub_nearestPointProj_sq_le_mul_sub_stringAvgProj_sq`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Peypouquet 2015](https://doi.org/10.1007/978-3-319-13710-0), *Convex Optimization in Normed Spaces*; [Borwein & Lewis 2006](https://doi.org/10.1007/978-0-387-31256-9), *Convex Analysis and Nonlinear Optimization*; [Censor, Elfving & Herman 2001](https://doi.org/10.1016/s1570-579x(01)80009-4), *Averaging Strings of Sequential Iterations for Convex Feasibility Problems*; [Censor & Tom 2003](https://doi.org/10.1080/10556780310001610484), *Convergence of String-Averaging Projection Schemes for Inconsistent Convex Feasibility Problems*; [Censor & Zaslavski 2012](https://doi.org/10.1007/s10589-012-9491-x), *Convergence and perturbation resilience of dynamic string-averaging projection methods*


### Hyperplanes, Stripes, and Metric Projections in Hilbert Spaces

`PaperLib.Optimization.FirstOrder.StripeProjection.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StripeProjection/Basic.lean) · 72 public theorems · 7 definitions · 1,136 lines

Flags: 2 formalization caveats

This module develops affine hyperplanes, closed stripes (two-sided linear inequality slabs), finite stripe intersections, explicit closed-form metric projections onto hyperplanes and stripes in real Hilbert spaces, and coordinatewise nonnegative-orthant projection on `EuclideanSpace ℝ (Fin M)`, establishing their exact identification with `PaperLib.NormedSpace.generalizedProj`, variational / quadratic projection inequalities, and `1`-Lipschitz nonexpansiveness.

**Main declarations**

- `PaperLib.InnerProductSpace.hyperplane`, `PaperLib.InnerProductSpace.hyperplane_def`, `PaperLib.InnerProductSpace.mem_hyperplane_iff`, `PaperLib.InnerProductSpace.hyperplane_neg`, `PaperLib.InnerProductSpace.isClosed_hyperplane`, `PaperLib.InnerProductSpace.convex_hyperplane`, `PaperLib.InnerProductSpace.smul_mem_hyperplane_of_norm_ne_zero`, `PaperLib.InnerProductSpace.hyperplane_nonempty_of_ne_zero`: affine hyperplanes `{x | ⟪u, x⟫_ℝ = α}` and their symmetry, topological, and convexity properties.
- `PaperLib.InnerProductSpace.stripe`, `PaperLib.InnerProductSpace.stripe_def`, `PaperLib.InnerProductSpace.mem_stripe_iff`, `PaperLib.InnerProductSpace.mem_stripe_iff_sub_le_and_le_add`, `PaperLib.InnerProductSpace.stripe_neg`, `PaperLib.InnerProductSpace.stripe_subset_stripe`, `PaperLib.InnerProductSpace.stripe_eq_inter_halfSpaces`, `PaperLib.InnerProductSpace.stripe_zero_eq_hyperplane`, `PaperLib.InnerProductSpace.stripe_eq_empty_of_neg`, `PaperLib.InnerProductSpace.isClosed_stripe`, `PaperLib.InnerProductSpace.convex_stripe`, `PaperLib.InnerProductSpace.hyperplane_subset_stripe`, `PaperLib.InnerProductSpace.stripe_nonempty_of_ne_zero`, `PaperLib.InnerProductSpace.stripe_nonempty_iff`, `PaperLib.InnerProductSpace.interior_stripe`, `PaperLib.InnerProductSpace.interior_hyperplane_eq_empty`, `PaperLib.InnerProductSpace.frontier_hyperplane`, `PaperLib.InnerProductSpace.frontier_stripe_disjoint`, `PaperLib.InnerProductSpace.frontier_stripe`: closed stripes `{x | |⟪u, x⟫_ℝ - α| ≤ ξ}`, degeneracy cases, convexity, closedness, interior, and exact topological frontier as the disjoint union of the two bounding hyperplanes when `u ≠ 0` and `0 < ξ`.
- `PaperLib.InnerProductSpace.stripeInter`, `PaperLib.InnerProductSpace.stripeInter_def`, `PaperLib.InnerProductSpace.mem_stripeInter_iff`, `PaperLib.InnerProductSpace.isClosed_stripeInter`, `PaperLib.InnerProductSpace.convex_stripeInter`: finite intersections of stripes.
- `PaperLib.InnerProductSpace.hyperplaneProj`, `PaperLib.InnerProductSpace.hyperplaneProj_def`, `PaperLib.InnerProductSpace.hyperplaneProj_zero`, `PaperLib.InnerProductSpace.hyperplaneProj_zero_left`, `PaperLib.InnerProductSpace.hyperplaneProj_mem`, `PaperLib.InnerProductSpace.hyperplaneProj_eq_self`, `PaperLib.InnerProductSpace.hyperplaneProj_eq_generalizedProj`, `PaperLib.InnerProductSpace.inner_hyperplaneProj_sub_eq_zero`, `PaperLib.InnerProductSpace.norm_hyperplaneProj_sub`, `PaperLib.InnerProductSpace.norm_hyperplaneProj_sub_sq_add_le`, `PaperLib.InnerProductSpace.norm_hyperplaneProj_sub_sq_add_eq`, `PaperLib.InnerProductSpace.lipschitzWith_one_hyperplaneProj`: closed-form metric projection onto an affine hyperplane, identification with `PaperLib.NormedSpace.generalizedProj`, orthogonality, exact Pythagorean identity, displacement norm, and `1`-Lipschitz nonexpansiveness.
- `PaperLib.InnerProductSpace.stripeProj`, `PaperLib.InnerProductSpace.stripeProj_def`, `PaperLib.InnerProductSpace.stripeProj_zero`, `PaperLib.InnerProductSpace.stripeProj_zero_right`, `PaperLib.InnerProductSpace.stripeProj_zero_left`, `PaperLib.InnerProductSpace.stripeProj_mem`, `PaperLib.InnerProductSpace.stripeProj_eq_self_of_mem`, `PaperLib.InnerProductSpace.stripeProj_eq_generalizedProj`, `PaperLib.InnerProductSpace.stripeProj_eq_sub_posPart`, `PaperLib.InnerProductSpace.norm_stripeProj_sub`, `PaperLib.InnerProductSpace.stripeProj_mem_frontier`, `PaperLib.InnerProductSpace.norm_stripeProj_sub_sq_add_le`, `PaperLib.InnerProductSpace.norm_generalizedProj_sub_sq_le_inner`, `PaperLib.InnerProductSpace.lipschitzWith_one_stripeProj`, `PaperLib.InnerProductSpace.stripeInter_proj_mem`, `PaperLib.InnerProductSpace.norm_generalizedProj_stripeInter_sub_sq_add_le`, `PaperLib.InnerProductSpace.generalizedProj_stripeInter_sub_mem_span`: closed-form metric projection onto a stripe, firm nonexpansiveness of `PaperLib.NormedSpace.generalizedProj`, and generalized-projection properties of finite stripe intersections, including finite-dimensional subspace reduction.
- `PaperLib.InnerProductSpace.posOrthant`, `PaperLib.InnerProductSpace.posPart`, `PaperLib.InnerProductSpace.posOrthant_def`, `PaperLib.InnerProductSpace.mem_posOrthant_iff`, `PaperLib.InnerProductSpace.isClosed_posOrthant`, `PaperLib.InnerProductSpace.convex_posOrthant`, `PaperLib.InnerProductSpace.zero_mem_posOrthant`, `PaperLib.InnerProductSpace.posPart_def`, `PaperLib.InnerProductSpace.posPart_apply`, `PaperLib.InnerProductSpace.posPart_mem`, `PaperLib.InnerProductSpace.posPart_eq_self`, `PaperLib.InnerProductSpace.posPart_eq_generalizedProj`, `PaperLib.InnerProductSpace.norm_posPart_sub_sq`, `PaperLib.InnerProductSpace.norm_posPart_sub_sq_add_le`, `PaperLib.InnerProductSpace.lipschitzWith_one_posPart`: nonnegative orthant and coordinatewise positive part on `EuclideanSpace ℝ (Fin M)` as the metric projection.
- `PaperLib.InnerProductSpace.frontier_stripe_zero_normal_ne_union`, `PaperLib.InnerProductSpace.frontier_stripe_neg_width_ne_union`, `PaperLib.InnerProductSpace.not_lipschitzWith_one_stripeProj_neg_width`: sharpness counterexamples on `EuclideanSpace ℝ (Fin 2)` for `u ≠ 0`, `0 < ξ`, and `0 ≤ ξ` (alongside internal positive verification examples).

**Literature-linked results**

- *theorem, exact match* — Closedness and convexity of hyperplanes and stripes, exact agreement of hyperplaneProj, stripeProj, and posPart with generalized metric projection, variational inequalities, firm/1-Lipschitz nonexpansiveness, Fejér contraction, and finite-dimensional subspace reduction. (72 declarations; Agmon 1954; Motzkin & Schoenberg 1954; Schöpfer & Schuster 2008)

**Sources**: [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Agmon 1954](https://doi.org/10.4153/cjm-1954-037-2), *The Relaxation Method for Linear Inequalities*; [Motzkin & Schoenberg 1954](https://doi.org/10.4153/cjm-1954-038-x), *The Relaxation Method for Linear Inequalities*; [Schöpfer & Schuster 2008](https://doi.org/10.1088/0266-5611/25/1/015013), *Fast regularizing sequential subspace optimization in Banach spaces*


### RESESOP-Kaczmarz Algorithm for Inexact Multi-Subproblem Linear Systems

`PaperLib.Optimization.FirstOrder.StripeProjection.ResesopKaczmarz` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StripeProjection/ResesopKaczmarz.lean) · 56 public theorems · 10 definitions · 1,480 lines

This module formalizes the discrepancy-controlled RESESOP-Kaczmarz algorithm for consistent systems of `Nτ ≥ 1` bounded linear operator equations `A i c = v i` (`i : Fin Nτ`) in real Hilbert spaces with deterministic forward-operator perturbations `‖A i - Aη i‖ ≤ η i`, right-hand-side noise bounds `‖v i - vδ i‖ ≤ δ i`, an a priori solution-norm bound `‖cStar‖ ≤ ρ`, a discrepancy threshold `τ > 1`, optional projection onto a nonempty closed convex constraint set `K ⊆ H`, and finite stripe-history index sets `J n ⊆ Finset.Iic n` containing `n`.

**Main declarations**

- `PaperLib.Optimization.norm_perturbed_apply_sub_le`, `PaperLib.Optimization.exists_norm_perturbed_apply_sub_eq`: combined operator-and-data discrepancy bound `‖Aη c - vδ‖ ≤ η * ρ + δ` and exact sharpness witness for all nonnegative `(η, δ, ρ)`.
- `PaperLib.Optimization.resesopModIdx`, `PaperLib.Optimization.resesopDir`, `PaperLib.Optimization.resesopCenter`, `PaperLib.Optimization.resesopWidth`, `PaperLib.Optimization.resesopStripe`, `PaperLib.Optimization.resesopStripeInter`, `PaperLib.Optimization.resesopIter`, `PaperLib.Optimization.resesopTilde`: cyclic subproblem index, adjoint-residual search directions, stripe centers and half-widths, finite stripe intersections, and the recursive two-stage RESESOP-Kaczmarz sequence `(c_{(n)}, c~_{(n)})`.
- `PaperLib.Optimization.resesopCenter_eq_inner_dir_sub_norm_sq`, `PaperLib.Optimization.not_mem_resesopStripe_of_active`, `PaperLib.Optimization.resesopTilde_singleton_eq`: algebraic stripe-center identity, strict non-membership on active steps, and closed-form single-stripe update.
- `PaperLib.Optimization.mem_resesopStripe_of_sol`, `PaperLib.Optimization.mem_resesopStripeInter_of_sol`, `PaperLib.Optimization.resesopDir_ne_zero_of_active`, `PaperLib.Optimization.opNorm_pos_of_active`: universal stripe containment of every `ρ`-bounded exact solution and active-step nondegeneracy.
- `PaperLib.Optimization.norm_resesopIter_succ_sub_sq_add_le`, `PaperLib.Optimization.sum_norm_resesopIter_sub_sq_le`, `PaperLib.Optimization.summable_norm_resesopIter_sub_sq`: two-stage Pythagorean Fejér monotonicity and square-summability of step displacements.
- `PaperLib.Optimization.norm_resesopResidual_sub_le_opNorm_mul`, `PaperLib.Optimization.card_active_finset_le`, `PaperLib.Optimization.exists_resesopIter_eq_const_and_norm_le`, `PaperLib.Optimization.exists_resesopIter_eq_const_and_norm_le_of_mem`: active-step residual lower bound and quantitative finite-step termination at a discrepancy-feasible point of `K`.
- `PaperLib.Optimization.summable_norm_resesopResidual_sq_exact`, `PaperLib.Optimization.tendsto_norm_resesopResidual_exact`, `PaperLib.Optimization.tendsto_norm_apply_resesopIter_sub_exact`: square-summable residual decay and full subproblem residual convergence to `0` in the exact-data regime `η = δ = 0`.

**Literature-linked results**

- *theorem, close match* — Sharp combined operator-and-data discrepancy bound, universal containment of true solutions in every active RESESOP stripe, strict squared-error drop per active step, monotone residual summability, and finite-discrepancy properties. (56 declarations; Schöpfer & Schuster 2008; Strohmer & Vershynin 2008; Agmon 1954)

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Schöpfer & Schuster 2008](https://doi.org/10.1088/0266-5611/25/1/015013), *Fast regularizing sequential subspace optimization in Banach spaces*; [Strohmer & Vershynin 2008](https://doi.org/10.1007/s00041-008-9030-4), *A Randomized Kaczmarz Algorithm with Exponential Convergence*; [Agmon 1954](https://doi.org/10.4153/cjm-1954-037-2), *The Relaxation Method for Linear Inequalities*


### Benchmark and Hypothesis-Sharpness Witnesses for RESESOP-Kaczmarz

`PaperLib.Optimization.FirstOrder.StripeProjection.Witnesses` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StripeProjection/Witnesses.lean) · 1 public theorems · 0 definitions · 508 lines

Concrete finite-dimensional benchmark evaluations and hypothesis-sharpness counterexamples for the RESESOP-Kaczmarz algorithm developed in `PaperLib.Optimization.FirstOrder.StripeProjection.ResesopKaczmarz`, including finite-dimensional verification examples on `EuclideanSpace ℝ (Fin 2)` for orthant-constrained two-subproblem convergence and non-termination at the critical threshold `τ = 1`.

**Main declarations**

- `PaperLib.Optimization.exists_not_mem_resesopStripe_of_norm_gt_rho`: 1D sharpness counterexample proving that universal stripe containment `cStar ∈ resesopStripe` fails whenever `ρ < ‖cStar‖` is violated.

**Literature-linked results**

- *theorem, close match* — Sharpness counterexample establishing failure of stripe containment when rho underestimates the solution norm, alongside internal finite-dimensional RESESOP-Kaczmarz evaluation examples. (1 declaration; Schöpfer & Schuster 2008; Agmon 1954; Motzkin & Schoenberg 1954)

**Sources**: [Engl, Hanke & Neubauer 1996](https://doi.org/10.1007/978-94-009-1740-8), *Regularization of Inverse Problems*; [Cegielski 2012](https://doi.org/10.1007/978-3-642-30901-4), *Iterative Methods for Fixed Point Problems in Hilbert Spaces*; [Schöpfer & Schuster 2008](https://doi.org/10.1088/0266-5611/25/1/015013), *Fast regularizing sequential subspace optimization in Banach spaces*; [Agmon 1954](https://doi.org/10.4153/cjm-1954-037-2), *The Relaxation Method for Linear Inequalities*; [Motzkin & Schoenberg 1954](https://doi.org/10.4153/cjm-1954-038-x), *The Relaxation Method for Linear Inequalities*


### Closed Proper Strongly Convex Functionals and Composite Subdifferential Calculus

`PaperLib.Optimization.FirstOrder.StrongConvexComposite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StrongConvexComposite.lean) · 24 public theorems · 1 definitions · 535 lines

Reusable theory of closed proper `μ`-strongly convex extended-real functionals on real inner product and Hilbert spaces, building on `Optimization.ProxMoreau.IsClosedProperConvex`, `TauCeti.IsProper`, `TauCeti.IsStrongConvexEReal`, `TauCeti.erealCompositeObj`, `TauCeti.subdifferential`, and `TauCeti.moreauYosidaResolvent`, proved under standard Lean axioms:

1. **Effective-domain and composite closure helpers on `Optimization.ProxMoreau.IsClosedProperConvex`**: convexity of the effective domain `{x | h x ≠ ⊤}`, convexity of `(h ·).toReal` on the effective domain, preservation under `TauCeti.erealCompositeObj`, and embedding into `0`-strong convexity.
2. **Closed proper `μ`-strongly convex functionals (`Optimization.IsClosedProperStrongConvex`)**: conjunction of `0 ≤ μ`, `Optimization.ProxMoreau.IsClosedProperConvex`, and `TauCeti.IsStrongConvexEReal μ`, monotonicity in `μ`, composite sum closure, quadratic regularization (`add_quad`), quadratic de-regularization (`sub_quad`), and the subgradient tangent-paraboloid inequality.
3. **Smooth-plus-nonsmooth subdifferential calculus**: exact subdifferential sum rule `u ∈ ∂(f + h)(x) ↔ u - ∇f(x) ∈ ∂h(x)` for convex differentiable `f : H → ℝ` and proper convex `h : H → EReal`, plus quadratic-perturbation optimality characterizations.
4. **Hilbert-space attainment and minimum-distance minimizers**: unique global minimizers for strongly convex and quadratically penalized functionals, and unique minimum-distance projections onto nonempty minimizer sets of closed proper convex functionals.
5. **Non-vacuity and sharpness witnesses**: `1`-strong convexity of `(x ↦ ‖x‖ ^ 2 / 2)` and failure of positive-modulus strong convexity for constant functionals on nontrivial spaces.

**Main declarations**

- **Extensions on `Optimization.ProxMoreau.IsClosedProperConvex` and strongly convex predicates**: `Optimization.ProxMoreau.IsClosedProperConvex.convex_dom`, `Optimization.ProxMoreau.IsClosedProperConvex.convexOn_toReal`, `Optimization.ProxMoreau.IsClosedProperConvex.erealCompositeObj`, `Optimization.ProxMoreau.IsClosedProperConvex.isClosedProperStrongConvex_zero`, `Optimization.IsClosedProperStrongConvex`, `Optimization.isClosedProperStrongConvex_def`, `Optimization.isClosedProperStrongConvex_iff`, `Optimization.IsClosedProperStrongConvex.mono`, `Optimization.IsClosedProperStrongConvex.of_strongConvexOn_continuous`, `Optimization.IsClosedProperStrongConvex.erealCompositeObj`, `Optimization.IsClosedProperStrongConvex.add_quad`, `Optimization.IsClosedProperStrongConvex.sub_quad`, `Optimization.IsClosedProperStrongConvex.subgradient_ineq`.
- **Composite subdifferential calculus & Hilbert minimizers**: `Optimization.mem_subdifferential_erealCompositeObj_iff`, `Optimization.isMinOn_add_quad_iff_mem_subdifferential`, `Optimization.mem_subdifferential_add_quad_iff`, `Optimization.IsClosedProperStrongConvex.existsUnique_isMin`, `Optimization.existsUnique_isMin_add_quad`, `Optimization.existsUnique_closest_minimizer`.
- **Non-vacuity and sharpness witnesses**: `Optimization.isClosedProperStrongConvex_half_norm_sq`, `Optimization.not_isClosedProperStrongConvex_const_of_pos`.

**Sources**: [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Vial 1982](https://doi.org/10.1016/0304-4068(82)90026-x), *Strong convexity of sets and functions*


### Strong Convexity, Smoothness Coercivity, and Gradient-Step Contraction

`PaperLib.Optimization.FirstOrder.StrongSmooth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StrongSmooth.lean) · 15 public theorems · 0 definitions · 378 lines

Coordinate-free coercivity, interpolation, and gradient-descent contraction inequalities for differentiable strongly convex and `L`-smooth potentials on arbitrary real inner product spaces (without completeness or finite-dimensionality assumptions).

**Main declarations**

- `TauCeti.strongConvexOn_sub_half_norm_sq_convexOn`, `TauCeti.hasFDerivAt_sub_half_mul_norm_sq`: convexity and Fréchet derivative of the shifted potential `x ↦ f x - m / 2 * ‖x‖ ^ 2`.
- `TauCeti.div_two_mul_norm_grad_sub_sq_le_bregman`, `TauCeti.baillon_haddad_of_convexOn_of_quad_upper_bound`: Bregman lower bound and Baillon–Haddad gradient cocoercivity derived directly from convexity and the quadratic upper bound.
- `TauCeti.nesterov_coercivity_of_strongConvexOn_of_hasLipschitzGrad`: Nesterov's strong-convexity–smoothness interpolation inequality `m * M / (m + M) * ‖x - y‖ ^ 2 + 1 / (m + M) * ‖g x - g y‖ ^ 2 ≤ ⟪g x - g y, x - y⟫_ℝ`.
- `TauCeti.mul_norm_sq_le_inner_grad_sub_of_strongConvexOn`, `TauCeti.mul_norm_le_norm_grad_sub_of_strongConvexOn`, `TauCeti.norm_gradStep_sub_sq_le_of_strongConvexOn_of_hasLipschitzGrad`, `TauCeti.norm_gradStep_sub_le_of_strongConvexOn_of_hasLipschitzGrad`, `TauCeti.norm_gradStep_sub_le_of_strongConvexOn_of_hasLipschitzGrad_of_nontrivial`, `TauCeti.lipschitzWith_gradStep_of_strongConvexOn_of_hasLipschitzGrad`: strong gradient monotonicity and exact `(1 - m * α)` gradient-step contraction for `0 ≤ α ≤ 2 / (m + M)`.
- `TauCeti.strongConvexOn_half_mul_norm_sq`, `TauCeti.nesterov_coercivity_eq_half_mul_norm_sq`, `TauCeti.exists_nontrivial_nesterov_and_gradStep_eq`, `TauCeti.gradStep_half_sq_real_not_contraction_at_three`: non-vacuity equality witnesses on nontrivial inner product spaces and step-size sharpness witness at `α = 3 > 2 / (m + M)` on `ℝ`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Taylor, Hendrickx & Glineur 2016](https://doi.org/10.1007/s10107-016-1009-3), *Smooth strongly convex interpolation and exact worst-case performance of first-order methods*


### Strongly Convex Constrained Subgradient Calculus, Proximal-Gradient Descent, and Contraction

`PaperLib.Optimization.FirstOrder.StrongSubgradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StrongSubgradient.lean) · 17 public theorems · 0 definitions · 627 lines

Constrained first-order subdifferential calculus for strongly convex functions on real inner product spaces, constrained nonsmooth Polyak–Łojasiewicz and error-bound inequalities, linear convergence recurrences from sufficient decrease, domain-restricted proximal-gradient descent, constrained projected-gradient contraction, and Lipschitz step-norm bounds, proved strictly under standard Lean axioms.

**Main declarations**

- **Strongly convex constrained subdifferential calculus**: `Optimization.add_inner_add_half_norm_sub_sq_le_of_mem_subdiffOn`, `Optimization.add_inner_add_half_norm_sub_sq_le_of_hasGradientAt`, `Optimization.mem_subdiffOn_of_strongConvexOn_of_hasGradientAt`, `Optimization.strong_monotonicity_of_mem_subdiffOn`, `Optimization.quadratic_growth_of_strongConvexOn_of_isMinOn`, `Optimization.sub_le_norm_sq_div_two_mul_of_mem_subdiffOn`, `Optimization.norm_sub_minimizer_le_of_mem_subdiffOn`.
- **Linear convergence recurrence**: `Optimization.gap_le_inv_one_add_pow_mul`.
- **Domain-restricted proximal-gradient calculus**: `Optimization.proxGradStep_domainErealRegularizer_mem`, `Optimization.proxGradStep_domainErealRegularizer_sub_mem_subdiffOn`, `Optimization.proxGradStep_domainErealRegularizer_sufficient_decrease`.
- **Constrained projected-gradient contraction and Lipschitz step bound**: `Optimization.norm_metricProj_gradStep_sub_minimizer_le`, `Optimization.norm_metricProj_gradStep_sub_minimizer_le_of_mem_subdiffOn`, `Optimization.norm_metricProj_gradStep_sub_minimizer_le_of_strongConvexOn`, `Optimization.norm_metricProj_gradStep_sub_self_le_of_lipschitzOn`.
- **Concrete witnesses on `EuclideanSpace ℝ (Fin 2)`**: `Optimization.strongSubgradient_closedBall_fin2_witness`, `Optimization.not_contraction_metricProj_gradStep_large_step_witness`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Polyak 1969](https://doi.org/10.1016/0041-5553(69)90061-5), *Minimization of unsmooth functionals*; [Parikh & Boyd 2014](https://doi.org/10.1561/2400000003), *Proximal Algorithms*


### Strongly Convex Constant-Momentum Accelerated Proximal Gradient (APG)

`PaperLib.Optimization.FirstOrder.StronglyConvexAPG` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StronglyConvexAPG.lean) · 63 public theorems · 15 definitions · 993 lines

Nesterov's constant-momentum APG method for minimizing `F(x) = G(x) + ψ(x)` on a real Hilbert space `H`, where `G` is `μ`-strongly convex and `L`-smooth (`0 < μ ≤ L`) and `ψ : H → EReal` is proper, lsc, and convex. A unified surrogate bracket `IsScApgSurrogate` covers both global `HasLipschitzGrad` and domain-restricted objectives on nonempty complete convex `C ⊆ H` via `scApgProjectedGrad` and `domainErealRegularizer`.

**Main declarations**

- `TauCeti.scApgMomentum`, `TauCeti.scApgStep`, `TauCeti.scApgState`, `TauCeti.scApgX`, `TauCeti.scApgY`, `TauCeti.scApgPrevX`, `TauCeti.scApgAnchor`, `TauCeti.scApgLyapunov`, `TauCeti.scApgInitEnergy`, `TauCeti.scApgIterBound`, `TauCeti.scApgDiamIterBound`, `TauCeti.IsScApgSurrogate`, `TauCeti.domainErealRegularizer`, `TauCeti.scApgProjectedGrad`.
- `TauCeti.existsUnique_isMinOn_compositeObj_of_strongConvexOn`, `TauCeti.scApgLyapunov_succ_le`, `TauCeti.scApg_subdifferential_residual_sq_le`, `TauCeti.exists_subdifferential_residual_le_of_surrogate`, `TauCeti.exists_subdifferential_residual_le_of_hasLipschitzGrad`, `TauCeti.exists_subdifferential_residual_le_on_domain`, `TauCeti.exists_subdifferential_residual_le_on_domain_diam`, `TauCeti.exists_nontrivial_scApg_witness`.

**Sources**: [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Lan 2020](https://doi.org/10.1007/978-3-030-39568-1), *First-order and Stochastic Optimization Methods for Machine Learning*; [Nesterov 2004](https://doi.org/10.1007/978-1-4419-8853-9), *Introductory Lectures on Convex Optimization*; [Beck & Teboulle 2009](https://doi.org/10.1137/080716542), *A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems*; [Chambolle & Pock 2016](https://doi.org/10.1017/s096249291600009x), *An introduction to continuous optimization for imaging*


### Strongly Convex FISTA (Chambolle–Pock Algorithm 5)

`PaperLib.Optimization.FirstOrder.StronglyConvexFista` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/StronglyConvexFista.lean) · 53 public theorems · 13 definitions · 1,338 lines

Chambolle–Pock's adaptive-momentum Strongly Convex FISTA algorithm (Algorithm 5 and Theorem 4.10) for minimizing an `L`-smooth, `μ`-strongly convex objective `g : E → ℝ` (`0 < μ ≤ L`, `q = μ / L`) on an arbitrary real inner product space `E`, without requiring completeness or knowledge of the constant asymptotic momentum at initialization.

**Main declarations**

- **Scalar schedule and bounds**: `Optimization.scFistaR`, `Optimization.scFistaR_def`, `Optimization.scFistaR_zero`, `Optimization.scFistaR_one`, `Optimization.scFistaR_succ_succ`, `Optimization.scFistaR_succ`, `Optimization.scFistaAlpha`, `Optimization.scFistaAlpha_def`, `Optimization.scFistaAlpha_zero`, `Optimization.scFistaAlpha_succ`, `Optimization.scFistaLambda`, `Optimization.scFistaLambda_def`, `Optimization.scFistaLambda_zero`, `Optimization.scFistaLambda_one`, `Optimization.scFistaLambda_succ_succ`, `Optimization.scFistaBeta`, `Optimization.scFistaBeta_def`, `Optimization.scFistaBeta_zero`, `Optimization.scFistaBeta_one`, `Optimization.scFistaBeta_succ`, `Optimization.scFistaR_pos`, `Optimization.scFistaAlpha_pos`, `Optimization.scFistaR_ge_q`, `Optimization.scFistaR_le_one`, `Optimization.scFistaR_antitone`, `Optimization.scFistaAlpha_mem_Icc`, `Optimization.scFistaAlpha_antitone`, `Optimization.scFistaAlpha_sq_eq`, `Optimization.scFistaBeta_mem_Icc`, `Optimization.scFistaLambda_nonneg`, `Optimization.scFistaLambda_le_scFistaR`, `Optimization.scFistaLambda_le_linear`, `Optimization.scFistaLambda_le_sublinear`.
- **Iterates and two-sequence equivalence**: `Optimization.scFistaState`, `Optimization.scFistaState_def`, `Optimization.scFistaState_zero`, `Optimization.scFistaState_succ`, `Optimization.scFistaX`, `Optimization.scFistaX_def`, `Optimization.scFistaX_zero`, `Optimization.scFistaX_one`, `Optimization.scFistaX_succ`, `Optimization.scFistaZ`, `Optimization.scFistaZ_def`, `Optimization.scFistaZ_zero`, `Optimization.scFistaZ_one`, `Optimization.scFistaZ_succ`, `Optimization.scFistaY`, `Optimization.scFistaY_def`, `Optimization.scFistaY_zero`, `Optimization.scFistaY_one`, `Optimization.scFistaX_succ_eq_affine`, `Optimization.scFistaZ_succ_eq_sub_grad`, `Optimization.scFistaY_eq_add_scFistaBeta_sub`.
- **Lyapunov decay and mixed linear/sublinear convergence**: `Optimization.scFista_lyapunov_one_le`, `Optimization.scFista_lyapunov_succ_le`, `Optimization.scFista_lyapunov_le`, `Optimization.scFista_obj_sub_le`, `Optimization.scFista_norm_sub_sq_le`.
- **Non-vacuity and sharpness witnesses**: `Optimization.scFista_finTwo_witness`, `Optimization.scFista_not_linear_without_strongConvexity`.

**Sources**: [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nesterov 2018](https://doi.org/10.1007/978-3-319-91578-4), *Lectures on Convex Optimization*; [Bauschke & Combettes 2017](https://doi.org/10.1007/978-3-319-48311-5), *Convex Analysis and Monotone Operator Theory in Hilbert Spaces*; [Chambolle & Pock 2016](https://doi.org/10.1017/s096249291600009x), *An introduction to continuous optimization for imaging*; [Beck & Teboulle 2009](https://doi.org/10.1137/080716542), *A Fast Iterative Shrinkage-Thresholding Algorithm for Linear Inverse Problems*


### Diminishing Step-Size Schedules, Best-Iterate Optimality, and Shor's Trapping Theorem

`PaperLib.Optimization.FirstOrder.Subgradient.DiminishingStep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Subgradient/DiminishingStep.lean) · 31 public theorems · 3 definitions · 719 lines

Deterministic step-size schedules with vanishing step lengths and divergent cumulative time, linear and clipped-orthant decay recurrences, subgradient Lyapunov best-iterate (`limsup`) optimality, and Shor's trapping theorem for full iterate-distance and objective-value convergence:

1. **Diminishing non-summable step sizes** (`PaperLib.Optimization.IsDiminishingStepSize`, `PaperLib.Optimization.sqrtStepSize`): nonnegative sequences $\kappa : \mathbb{N} \to \mathbb{R}$ satisfying $\kappa_t \to 0$ and $\sum_{t=0}^\infty \kappa_t = +\infty$; closure under index shifts and positive scalar multiplication; divergence of partial sums; the canonical square-root schedule $\kappa_t = a / \sqrt{t + 1}$ ($a > 0$), which is diminishing and non-summable without being square-summable; multiplicative linear damping decay $u_{t+1} \le (1 - c \kappa_t) u_t \implies u_t \to 0$; and finite-time extinction $u_{t+1} = \max(0, u_t - \kappa_t b) \implies u_t = 0$ eventually.
2. **Best-iterate (`limsup`) optimality**: under the one-step subgradient Lyapunov inequality $d_{t+1} \le d_t - 2 \kappa_t (\mathrm{target} - \mathrm{val}_t) + \kappa_t^2 B$ with diminishing non-summable $\kappa_t$, every $\varepsilon > 0$ satisfies $\mathrm{target} - \varepsilon < \mathrm{val}_t$ infinitely often, yielding $\mathrm{target} \le M$ whenever $\mathrm{val}_t \le M$ eventually.
3. **Shor's trapping theorem**: combining the squared-distance subgradient Lyapunov inequality with uniform sublevel error-bound control, uniform upper continuity near the optimal set, and locally bounded step growth yields full convergence $d_t \to 0$ and $\mathrm{val}_t \to f^\star$, both in scalar form and for `Metric.infDist` to a target set $\Omega$ in a `PseudoMetricSpace`.
4. **Nonsmooth concave maximization witness and sharpness counterexamples** (`PaperLib.Optimization.absSubgradIter`): unit-supergradient iteration $x_{t+1} = x_t - \kappa_t \,\mathrm{sign}(x_t)$ on $f(x) = -|x|$ converges to $0$ from every initial point under any diminishing non-summable schedule (in particular `sqrtStepSize 1`), stalls at $3/2$ from $x_0 = 2$ under summable geometric steps $\kappa_t = 2^{-(t+2)}$, and oscillates at $\pm 1/2$ from $x_0 = 1/2$ under constant unit steps $\kappa_t = 1$.

**Main definitions**

- `PaperLib.Optimization.IsDiminishingStepSize`: diminishing non-summable step-size predicate.
- `PaperLib.Optimization.sqrtStepSize`: canonical inverse-square-root schedule `a / √(t + 1)`.
- `PaperLib.Optimization.absSubgradIter`: unit-supergradient ascent recurrence on `f(x) = -|x|`.

**Main results**

- **Diminishing step-size API and canonical schedule**: `PaperLib.Optimization.isDiminishingStepSize_def`, `PaperLib.Optimization.isDiminishingStepSize_iff`, `PaperLib.Optimization.IsDiminishingStepSize.nonneg`, `PaperLib.Optimization.IsDiminishingStepSize.tendsto_zero`, `PaperLib.Optimization.IsDiminishingStepSize.not_summable`, `PaperLib.Optimization.IsDiminishingStepSize.shift`, `PaperLib.Optimization.IsDiminishingStepSize.const_mul`, `PaperLib.Optimization.IsDiminishingStepSize.tendsto_sum_range_atTop`, `PaperLib.Optimization.IsDiminishingStepSize.tendsto_sum_Ico_atTop`, `PaperLib.Optimization.sqrtStepSize_def`, `PaperLib.Optimization.sqrtStepSize_apply`, `PaperLib.Optimization.sqrtStepSize_pos`, `PaperLib.Optimization.sqrtStepSize_nonneg`, `PaperLib.Optimization.sqrtStepSize_antitone`, `PaperLib.Optimization.isDiminishingStepSize_sqrtStepSize`, `PaperLib.Optimization.not_summable_sq_sqrtStepSize`, `PaperLib.Optimization.tendsto_zero_of_one_sub_mul_le`, `PaperLib.Optimization.eventually_eq_zero_of_max_zero_sub`.
- **Best-iterate / `limsup` optimality**: `PaperLib.Optimization.frequently_gt_of_subgradient_lyapunov`, `PaperLib.Optimization.le_of_subgradient_lyapunov_of_eventually_le`.
- **Shor's trapping theorem**: `PaperLib.Optimization.tendsto_zero_and_tendsto_of_subgradient_lyapunov`, `PaperLib.Optimization.tendsto_infDist_and_val_of_subgradient_lyapunov`.
- **Witnesses and sharpness counterexamples**: `PaperLib.Optimization.absSubgradIter_zero`, `PaperLib.Optimization.absSubgradIter_succ`, `PaperLib.Optimization.absSubgradIter_sq_succ_le`, `PaperLib.Optimization.tendsto_absSubgradIter_of_isDiminishingStepSize`, `PaperLib.Optimization.tendsto_absSubgradIter_sqrtStepSize_one`, `PaperLib.Optimization.absSubgradIter_pow_half_eq`, `PaperLib.Optimization.summable_step_counterexample`, `PaperLib.Optimization.absSubgradIter_const_one_eq`, `PaperLib.Optimization.const_step_counterexample`.

**Literature-linked results**

- *theorem, close match* — Divergence of partial sums and non-square-summability of sqrtStepSize, scalar damping and clipped-orthant extinction lemmas, Lyapunov best-iterate optimality, and Shor's trapping theorem for iterate-distance and value convergence. (31 declarations; Nedić & Bertsekas 2001)

**Sources**: [Shor 1985](https://doi.org/10.1007/978-3-642-82118-9), *Minimization Methods for Non-Differentiable Functions*; [Beck 2017](https://doi.org/10.1137/1.9781611974997), *First-Order Methods in Optimization*; [Nedić & Bertsekas 2001](https://doi.org/10.1137/s1052623499362111), *Incremental Subgradient Methods for Nondifferentiable Optimization*


### Partially Nonnegative Cones, Coordinate Projections, and Hoffman's Error Bound

`PaperLib.Optimization.FirstOrder.Subgradient.HoffmanOrthant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Subgradient/HoffmanOrthant.lean) · 42 public theorems · 6 definitions · 811 lines

This module develops the Euclidean projection and polyhedral metric-regularity theory for partially nonnegative cones `partialOrthant I = {x ∈ ℝ^ι | ∀ i ∈ I, 0 ≤ x_i}` in `EuclideanSpace ℝ ι`:

1. **Partially nonnegative cones (`PaperLib.Optimization.partialOrthant`)**: membership characterization, nonemptiness (`zero_mem_partialOrthant`, `nonempty_partialOrthant`), convex cone closure (`add_mem_partialOrthant`, `smul_mem_partialOrthant`, `convex_partialOrthant`), closedness (`isClosed_partialOrthant`), and full-space / standard-orthant specializations (`partialOrthant_empty`, `partialOrthant_univ`).
2. **Coordinatewise projection (`PaperLib.Optimization.orthantProj`)**: explicit `max 0` clipping on `I` and identity off `I` (`orthantProj_ofLp_of_mem`, `orthantProj_ofLp_of_notMem`), feasibility, fixed-point characterization, and idempotence (`orthantProj_mem`, `orthantProj_eq_self_iff`, `orthantProj_idem`), the Hilbert projection variational inequality (`inner_sub_orthantProj_le_zero`), and `1`-Lipschitz / Fejér non-expansiveness (`norm_orthantProj_sub_le`, `lipschitzWith_orthantProj`, `norm_orthantProj_sub_of_mem_le`, `norm_orthantProj_sub_sq_of_mem_le`).
3. **Hoffman's error bound and linear-image closedness**: uniform fiber error bound on `partialOrthant I` (`exists_hoffman_bound_partialOrthant`, `exists_infDist_fiber_le_partialOrthant`) proved via Hilbert fiber projection and finite active-face unit-sphere compactness, closedness of every linear image `T '' partialOrthant I` (`isClosed_image_partialOrthant`), and uniform constrained set-preimage metric regularity (`exists_infDist_preimage_le_partialOrthant`).
4. **Planar example and non-polyhedral sharpness**: an explicit planar map `planarDiffProj` on `EuclideanSpace ℝ (Fin 2)` (`image_planarDiffProj_partialOrthant`) and a rotated second-order cone `rotatedSecondOrderCone` in `EuclideanSpace ℝ (Fin 3)` that is a nonempty closed convex cone whose coordinate projection `coordProj32` onto `EuclideanSpace ℝ (Fin 2)` fails both image closedness (`not_isClosed_image_rotatedSecondOrderCone`) and uniform fiber error boundedness (`not_exists_hoffman_bound_rotatedSecondOrderCone`).

**Main definitions**

- `PaperLib.Optimization.partialOrthant`: partially nonnegative cone `{x | ∀ i ∈ I, 0 ≤ x.ofLp i}`.
- `PaperLib.Optimization.orthantProj`: coordinatewise Euclidean projection onto `partialOrthant I`.
- `PaperLib.Optimization.planarDiffProj`: planar difference-onto-first-axis linear map on `EuclideanSpace ℝ (Fin 2)`.
- `PaperLib.Optimization.rotatedSecondOrderCone`: rotated second-order (Lorentz) cone in `EuclideanSpace ℝ (Fin 3)`.
- `PaperLib.Optimization.coordProj32`: coordinate projection from `EuclideanSpace ℝ (Fin 3)` to `EuclideanSpace ℝ (Fin 2)`.

**Main results**

- `PaperLib.Optimization.inner_sub_orthantProj_le_zero`, `PaperLib.Optimization.norm_orthantProj_sub_le`, `PaperLib.Optimization.lipschitzWith_orthantProj`, `PaperLib.Optimization.norm_orthantProj_sub_sq_of_mem_le`: Hilbert variational inequality and non-expansiveness of `orthantProj`.
- `PaperLib.Optimization.exists_hoffman_bound_partialOrthant`, `PaperLib.Optimization.exists_infDist_fiber_le_partialOrthant`: Hoffman's uniform fiber error bound on `partialOrthant I`.
- `PaperLib.Optimization.isClosed_image_partialOrthant`: closedness of `T '' partialOrthant I` for every linear map `T`.
- `PaperLib.Optimization.exists_infDist_preimage_le_partialOrthant`: uniform set-preimage distance bound `Metric.infDist x (partialOrthant I ∩ T ⁻¹' S) ≤ K * Metric.infDist (T x) S`.
- `PaperLib.Optimization.not_isClosed_image_rotatedSecondOrderCone`, `PaperLib.Optimization.not_exists_hoffman_bound_rotatedSecondOrderCone`: non-polyhedral second-order cone sharpness counterexample.

**Literature-linked results**

- *theorem, close match* — Hilbert projection characterization and 1-Lipschitz nonexpansiveness of orthantProj, Hoffman's uniform fiber error bound on partialOrthant, closedness of linear images, metric regularity, and non-polyhedral SOC failure. (42 declarations; Hoffman 1952; Pang 1997)

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Rockafellar & Wets 1998](https://doi.org/10.1007/978-3-642-02431-3), *Variational Analysis*; [Hoffman 1952](https://doi.org/10.6028/jres.049.027), *On approximate solutions of systems of linear inequalities*; [Pang 1997](https://doi.org/10.1007/bf02614322), *Error bounds in mathematical programming*


### Concave Piecewise-Quadratic Envelopes and Projected Subgradient Ascent

`PaperLib.Optimization.FirstOrder.Subgradient.PiecewiseQuadratic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/FirstOrder/Subgradient/PiecewiseQuadratic.lean) · 60 public theorems · 11 definitions · 1,323 lines

This module analyzes finite-minimum concave quadratic envelopes and projected subgradient ascent on partially nonnegative cones `partialOrthant I` in `EuclideanSpace ℝ ι`:

1. **Self-adjoint positive-semidefinite operators (`PaperLib.Optimization.IsSymmPosSemidef`)**: symmetry and quadratic nonnegativity on `EuclideanSpace ℝ ι`, generalized Cauchy–Schwarz (`IsSymmPosSemidef.inner_sq_le`), and the operator-norm curvature inequality `‖H v‖ ^ 2 ≤ ‖H.toContinuousLinearMap‖ * ⟪v, H v⟫_ℝ` (`norm_apply_sq_le_opNorm_mul_inner`).
2. **Concave quadratic pieces, finite-minimum envelopes, and projected subgradient dynamics** (`PaperLib.Optimization.concaveQuadPiece`, `PaperLib.Optimization.concaveQuadGrad`, `PaperLib.Optimization.concaveQuadEnv`, `PaperLib.Optimization.concaveQuadSubgradStep`, `PaperLib.Optimization.concaveQuadSubgradTraj`): exact second-order Taylor expansion (`concaveQuadPiece_taylor`), concavity and continuity on `EuclideanSpace ℝ ι` (`concaveOn_concaveQuadPiece`, `concaveOn_concaveQuadEnv`, `continuous_concaveQuadPiece`, `continuous_concaveQuadEnv`), and active-piece supergradient inequalities (`concaveQuadEnv_le_add_inner_grad_sub_quad`, `concaveQuadEnv_le_add_inner_grad`).
3. **Exact quadratic-Hessian cancellation Lyapunov inequalities** (`PaperLib.Optimization.norm_concaveQuadSubgradStep_sub_sq_le_piece`, `PaperLib.Optimization.norm_concaveQuadSubgradStep_sub_sq_le_env`): once `2 * κ * ‖H_z‖ ≤ 1`, the negative quadratic curvature term cancels the state-dependent gradient growth `κ ^ 2 * ‖H_z(x - y)‖ ^ 2`, yielding a one-step Lyapunov bound whose squared-gradient remainder depends only on the anchor point `y`.
4. **Global objective convergence and active-piece stabilization optimality**:
- Single-piece upper bound (`forall_concaveQuadPiece_le_of_eventually_step`, `sSup_concaveQuadPiece_eq_sSup_concaveQuadEnv_of_eventually_step`) when a diminishing step-size trajectory eventually steps along a fixed piece `zStar`.
- Full optimal-set distance and objective-value convergence under linear factorization with compact reduced superlevel sets (`tendsto_infDist_and_concaveQuadEnv_of_linear_factor`, `tendsto_concaveQuadEnv_of_linear_factor`, `tendsto_sSup_concaveQuadEnv_of_linear_factor`, `tendsto_concaveQuadEnv_concaveQuadSubgradTraj_of_linear_factor`, `tendsto_sSup_concaveQuadEnv_concaveQuadSubgradTraj_of_linear_factor`), combining Hoffman's constrained set-preimage metric regularity with Shor's trapping theorem.
5. **Nonsmooth kinked piecewise-quadratic witness and infinite active-piece switching**: explicit two-piece envelope on `EuclideanSpace ℝ (Fin 1)` over `[0, ∞)` with a nonsmooth kink at its unique maximizer `1`, strict minimax gap `1 / 2 < 1`, global iterate and objective convergence under diminishing non-summable schedules (in particular `sqrtStepSize 1`), and mandatory infinitely-often switching between both active pieces.

**Main definitions**

- `PaperLib.Optimization.IsSymmPosSemidef`: self-adjoint positive-semidefinite predicate on linear operators on `EuclideanSpace ℝ ι`.
- `PaperLib.Optimization.concaveQuadGrad`, `PaperLib.Optimization.concaveQuadPiece`, `PaperLib.Optimization.concaveQuadEnv`: affine piece gradients, concave quadratic pieces, and finite-minimum envelopes.
- `PaperLib.Optimization.concaveQuadSubgradStep`, `PaperLib.Optimization.concaveQuadSubgradTraj`: projected subgradient ascent step and trajectory on `partialOrthant I`.
- `PaperLib.Optimization.kinkQuadH`, `PaperLib.Optimization.kinkQuadP`, `PaperLib.Optimization.kinkQuadR`, `PaperLib.Optimization.kinkQuadSel`, `PaperLib.Optimization.kinkQuadOpt`: concrete two-piece nonsmooth kinked quadratic witness.

**Main results**

- `PaperLib.Optimization.IsSymmPosSemidef.inner_sq_le`, `PaperLib.Optimization.norm_apply_sq_le_opNorm_mul_inner`: generalized Cauchy–Schwarz and the PSD operator-norm squared-image bound.
- `PaperLib.Optimization.concaveQuadPiece_taylor`, `PaperLib.Optimization.concaveOn_concaveQuadPiece`, `PaperLib.Optimization.concaveOn_concaveQuadEnv`, `PaperLib.Optimization.continuous_concaveQuadPiece`, `PaperLib.Optimization.continuous_concaveQuadEnv`, `PaperLib.Optimization.concaveQuadEnv_le_add_inner_grad`: regularity and supergradient bounds.
- `PaperLib.Optimization.norm_concaveQuadSubgradStep_sub_sq_le_piece`, `PaperLib.Optimization.norm_concaveQuadSubgradStep_sub_sq_le_env`: exact quadratic-Hessian Lyapunov step bounds.
- `PaperLib.Optimization.forall_concaveQuadPiece_le_of_eventually_step`, `PaperLib.Optimization.sSup_concaveQuadPiece_eq_sSup_concaveQuadEnv_of_eventually_step`, `PaperLib.Optimization.tendsto_infDist_and_concaveQuadEnv_of_linear_factor`, `PaperLib.Optimization.tendsto_concaveQuadEnv_of_linear_factor`, `PaperLib.Optimization.tendsto_sSup_concaveQuadEnv_of_linear_factor`, `PaperLib.Optimization.tendsto_concaveQuadEnv_concaveQuadSubgradTraj_of_linear_factor`, `PaperLib.Optimization.tendsto_sSup_concaveQuadEnv_concaveQuadSubgradTraj_of_linear_factor`: global convergence and stabilization theorems.
- `PaperLib.Optimization.not_differentiableAt_kinkQuadEnv_kinkQuadOpt`, `PaperLib.Optimization.sSup_kinkQuadEnv_lt_min_sSup_kinkQuadPiece`, `PaperLib.Optimization.tendsto_and_switching_kinkQuadEnv`, `PaperLib.Optimization.tendsto_concaveQuadSubgradTraj_kinkQuadEnv_sqrtStepSize_one`: nonsmoothness, strict minimax gap, convergence, and mandatory active-piece switching on the kinked witness.

**Literature-linked results**

- *theorem, close match* — Operator-norm curvature inequality, active-piece supergradient membership, Sion minimax attainment on reduced compact superlevel sets, Hoffman fiber distance convergence, and O(1/sqrt(T)) projected supergradient ascent. (60 declarations; Nedić & Bertsekas 2001; Pang 1997; Sion 1958)

**Sources**: [Shor 1985](https://doi.org/10.1007/978-3-642-82118-9), *Minimization Methods for Non-Differentiable Functions*; [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Nedić & Bertsekas 2001](https://doi.org/10.1137/s1052623499362111), *Incremental Subgradient Methods for Nondifferentiable Optimization*; [Pang 1997](https://doi.org/10.1007/bf02614322), *Error bounds in mathematical programming*; [Sion 1958](https://doi.org/10.2140/pjm.1958.8.171), *On general minimax theorems*


