# Successive Convex

Area `PaperLib.Optimization.SuccessiveConvex` of DeepMind's PaperLib: 8 modules, 205 public theorems, 16 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 63 | Recursive Strongly-Concave Quadratic Surrogates and Ball-Constrained Maximization |
| `Convergence` | 7 | Stochastic Surrogate Tracking for Successive Convex Approximation |
| `Duality` | 11 | KKT Subproblem Duality and Strong-Concavity Perturbation Stability |
| `InnerApprox` | 50 | Tight Inner Approximations and Block Coordinate Ascent |
| `InnerApproxKKT` | 6 | Successive Convex Inner Approximation and Marks–Wright KKT Convergence |
| `Majorants` | 52 | First-Order Convex Majorants and Perspective Convexity for Successive Convex Approximation |
| `Stationarity` | 11 | KKT Stationarity and Pathwise CSSCA Convergence |
| `StochasticConvergence` | 5 | Almost-Sure CSSCA Convergence and Deterministic MM-SCA Convergence |

### Recursive Strongly-Concave Quadratic Surrogates and Ball-Constrained Maximization

`PaperLib.Optimization.SuccessiveConvex.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SuccessiveConvex/Basic.lean) · 63 public theorems · 5 definitions · 1,134 lines

Flags: 1 formalization caveat

Reusable real inner product and Hilbert space infrastructure for recursive strongly-concave quadratic surrogate functions in Successive Convex/Concave Approximation (SCA / CSSCA):

1. **Recursive quadratic surrogate sequences**: Given curvature `ε : ℝ`, averaging weights `τ : ℕ → ℝ`, initial parameters `(p₀, q₀)`, iterates `x : ℕ → E`, value estimates `v : ℕ → ℝ`, and gradient estimates `g : ℕ → E`, `Optimization.quadSurrogateEval` defines the recursive surrogate sequence `f_r : E → ℝ` together with closed-form linear coefficients `Optimization.quadSurrogateCoeff` and constant offsets `Optimization.quadSurrogateConst`, satisfying `f_r(y) = ε * ‖y‖ ^ 2 + ⟪p_r, y⟫_ℝ + q_r` (`Optimization.quadSurrogateEval_eq_quadratic`) and preserving minorization under convex averaging weights `0 < τ r` and `τ r ≤ 1`.
2. **Smoothness, gradient, and strong concavity**: Fréchet differentiability (`Optimization.hasFDerivAt_quadSurrogateEval`, `Optimization.differentiable_quadSurrogateEval`), Hilbert-space gradient formula `∇f_r(y) = (2 * ε) • y + p_r` (`Optimization.hasGradientAt_quadSurrogateEval`, `Optimization.gradient_quadSurrogateEval`), `(2 * (-ε))`-Lipschitz gradient continuity for `ε < 0` (`Optimization.norm_gradient_quadSurrogateEval_sub_le`, `Optimization.lipschitzWith_gradient_quadSurrogateEval`), `(2 * (-ε))`-strong concavity (`Optimization.strongConcaveOn_quadSurrogateEval`), and exact quadratic expansion (`Optimization.quadSurrogateEval_eq_add_inner_add_sq`, `Optimization.quadSurrogateEval_le_add_inner_add_sq`).
3. **Closed-ball level sets, open-set non-attainment, and unique radial-projection maximizer**: Square completion for general quadratics `Optimization.qQuad` (`Optimization.qQuad_eq_sub_sq`), metric-ball and emptiness characterization of closed level sets (`Optimization.mem_levelSet_qQuad_iff_dist_le`, `Optimization.levelSet_qQuad_eq_closedBall`, `Optimization.levelSet_qQuad_eq_empty`, `Optimization.nonempty_levelSet_qQuad_iff`), non-attainment of maxima on open level sets when the unconstrained center lies outside (`Optimization.not_exists_isMaxOn_open_levelSet_qQuad`), explicit closed-form radial-projection maximizer `Optimization.qQuadBallMax` on `Metric.closedBall c₁ R` with existence, uniqueness, and quadratic growth (`Optimization.qQuadBallMax_mem_closedBall`, `Optimization.isMaxOn_qQuadBallMax_closedBall`, `Optimization.unique_isMaxOn_qQuadBallMax_closedBall`), specializations to `quadSurrogateEval` on closed balls and nonempty closed surrogate level sets (`Optimization.existsUnique_isMaxOn_quadSurrogateEval_closedBall`, `Optimization.existsUnique_isMaxOn_quadSurrogateEval_levelSet`), and first-order variational inequality characterization (`Optimization.inner_gradient_nonpos_of_isMaxOn_convex`, `Optimization.isMaxOn_iff_inner_gradient_nonpos_of_concaveOn`).
4. **Concrete `EuclideanSpace ℝ (Fin 2)` witnesses**: An explicit `Fin 2` recursive quadratic surrogate witness with `ε = -1` and `τ r = 1 / (r + 2)` (`Optimization.quadSurrogate_finTwo_positive_witness`) and an explicit `Fin 2` open level-set non-attainment witness (`Optimization.quadSurrogate_finTwo_openLevelSet_negative_witness`).

**Main declarations**

- **Quadratic forms and recursive surrogates**: `Optimization.qQuad`, `Optimization.qQuad_def`, `Optimization.qQuad_apply`, `Optimization.quadSurrogateEval`, `Optimization.quadSurrogateEval_def`, `Optimization.quadSurrogateEval_zero`, `Optimization.quadSurrogateEval_succ`, `Optimization.quadSurrogateCoeff`, `Optimization.quadSurrogateCoeff_def`, `Optimization.quadSurrogateCoeff_zero`, `Optimization.quadSurrogateCoeff_succ`, `Optimization.quadSurrogateConst`, `Optimization.quadSurrogateConst_def`, `Optimization.quadSurrogateConst_zero`, `Optimization.quadSurrogateConst_succ`, `Optimization.quadSurrogateEval_eq_quadratic`, `Optimization.quadSurrogateEval_eq_qQuad`, `Optimization.quadSurrogateEval_le_of_minorant`, `Optimization.quadSurrogateEval_lt_of_strict_minorant`.
- **Smoothness, gradient, and strong concavity**: `Optimization.hasFDerivAt_qQuad`, `Optimization.differentiable_qQuad`, `Optimization.hasGradientAt_qQuad`, `Optimization.gradient_qQuad`, `Optimization.norm_gradient_qQuad_sub_le`, `Optimization.strongConcaveOn_qQuad`, `Optimization.strictConcaveOn_qQuad`, `Optimization.qQuad_eq_add_inner_add_sq`, `Optimization.qQuad_le_add_inner_add_sq`, `Optimization.hasFDerivAt_quadSurrogateEval`, `Optimization.differentiable_quadSurrogateEval`, `Optimization.hasGradientAt_quadSurrogateEval`, `Optimization.gradient_quadSurrogateEval`, `Optimization.norm_gradient_quadSurrogateEval_sub_le`, `Optimization.lipschitzWith_gradient_quadSurrogateEval`, `Optimization.strongConcaveOn_quadSurrogateEval`, `Optimization.strictConcaveOn_quadSurrogateEval`, `Optimization.concaveOn_quadSurrogateEval`, `Optimization.quadSurrogateEval_eq_add_inner_add_sq`, `Optimization.quadSurrogateEval_le_add_inner_add_sq`, `Optimization.quadSurrogateEval_le_add_inner`.
- **Level sets, non-attainment, radial-projection maximizer, and variational inequality**: `Optimization.qQuad_eq_sub_sq`, `Optimization.mem_levelSet_qQuad_iff_dist_le`, `Optimization.levelSet_qQuad_eq_closedBall`, `Optimization.levelSet_qQuad_eq_empty`, `Optimization.nonempty_levelSet_qQuad_iff`, `Optimization.nonempty_open_levelSet_qQuad_iff`, `Optimization.exists_gt_of_mem_open_levelSet_qQuad`, `Optimization.not_exists_isMaxOn_open_levelSet_qQuad`, `Optimization.qQuadBallMax`, `Optimization.qQuadBallMax_def`, `Optimization.qQuadBallMax_of_norm_sub_le`, `Optimization.qQuadBallMax_of_lt_norm_sub`, `Optimization.qQuadBallMax_zero_radius`, `Optimization.qQuadBallMax_center`, `Optimization.qQuadBallMax_mem_closedBall`, `Optimization.qQuad_le_qQuadBallMax_add_mul_norm_sq`, `Optimization.isMaxOn_qQuadBallMax_closedBall`, `Optimization.eq_qQuadBallMax_of_isMaxOn_closedBall`, `Optimization.unique_isMaxOn_qQuadBallMax_closedBall`, `Optimization.isMaxOn_qQuadBallMax_quadSurrogateEval_closedBall`, `Optimization.existsUnique_isMaxOn_quadSurrogateEval_closedBall`, `Optimization.existsUnique_isMaxOn_quadSurrogateEval_levelSet`, `Optimization.inner_gradient_nonpos_of_isMaxOn_convex`, `Optimization.isMaxOn_of_concaveOn_of_inner_gradient_nonpos`, `Optimization.isMaxOn_iff_inner_gradient_nonpos_of_concaveOn`, `Optimization.isMaxOn_quadSurrogateEval_iff_inner_gradient_nonpos`.
- **Concrete `Fin 2` witnesses**: `Optimization.quadSurrogate_finTwo_positive_witness`, `Optimization.quadSurrogate_finTwo_openLevelSet_negative_witness`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Basic (Recursive Strongly-Concave Quadratic Surrogates and Ball-Constrained Maximization). (15 declarations; Liu, Lau & Kananian 2019; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Basic (Recursive Strongly-Concave Quadratic Surrogates and Ball-Constrained Maximization). (15 declarations; Liu, Lau & Kananian 2019; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Basic (Recursive Strongly-Concave Quadratic Surrogates and Ball-Constrained Maximization). (15 declarations; Liu, Lau & Kananian 2019; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Basic (Recursive Strongly-Concave Quadratic Surrogates and Ball-Constrained Maximization). (15 declarations; Liu, Lau & Kananian 2019; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Basic (Recursive Strongly-Concave Quadratic Surrogates and Ball-Constrained Maximization). (3 declarations; Liu, Lau & Kananian 2019; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Liu, Lau & Kananian 2019](https://doi.org/10.1109/tsp.2019.2925601), *Stochastic Successive Convex Approximation for Non-Convex Constrained Stochastic Optimization*; [Scutari, Facchinei, Song et al. 2014](https://doi.org/10.1109/tsp.2013.2293126), *Decomposition by Partial Linearization: Parallel Optimization of Multi-Agent Systems*; [Razaviyayn, Hong & Luo 2013](https://doi.org/10.1137/120891009), *A Unified Convergence Analysis of Block Successive Minimization Methods for Nonsmooth Optimization*


### Stochastic Surrogate Tracking for Successive Convex Approximation

`PaperLib.Optimization.SuccessiveConvex.Convergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SuccessiveConvex/Convergence.lean) · 7 public theorems · 0 definitions · 1,287 lines

Robbins–Siegmund linear tracking and almost-sure quadratic surrogate tracking for Constrained Successive Convex/Concave Approximation (SCA / CSSCA):

1. **Robbins–Siegmund linear surrogate tracking**: Exact Hilbert-space convex-combination perturbation identity `‖(1 - τ) • u + δ‖ ^ 2 + τ * (1 - τ) * ‖u - τ⁻¹ • δ‖ ^ 2 = (1 - τ) * ‖u‖ ^ 2 + ‖δ‖ ^ 2 / τ` (`Optimization.norm_one_sub_smul_add_sq_add_mul_norm_sq`), nonexpansive step bound (`Optimization.norm_one_sub_smul_add_sq_le`), and almost-sure convergence with weighted square-summability for adapted $L^2$ linear tracking recurrences (`Optimization.ae_tendsto_zero_and_summable_of_linear_tracking_of_condExp_le`, `Optimization.ae_tendsto_zero_and_summable_of_linear_tracking`).
2. **Almost-sure quadratic surrogate tracking for `Optimization.quadSurrogateEval`**: Almost-sure convergence and weighted square-summability of surrogate gradient errors and value errors at iterates, together with uniform convergence over bounded sets along bounded trajectories (`Optimization.tendsto_ae_quadSurrogate_trackingOn`, `Optimization.tendsto_ae_quadSurrogate_tracking`, `Optimization.tendsto_ae_quadSurrogate_tracking_of_second_moment`).

**Main declarations**

- **Linear surrogate tracking**: `Optimization.norm_one_sub_smul_add_sq_add_mul_norm_sq`, `Optimization.norm_one_sub_smul_add_sq_le`, `Optimization.ae_tendsto_zero_and_summable_of_linear_tracking_of_condExp_le`, `Optimization.ae_tendsto_zero_and_summable_of_linear_tracking`.
- **Quadratic surrogate tracking**: `Optimization.tendsto_ae_quadSurrogate_trackingOn`, `Optimization.tendsto_ae_quadSurrogate_tracking`, `Optimization.tendsto_ae_quadSurrogate_tracking_of_second_moment`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Convergence (Stochastic Surrogate Tracking for Successive Convex Approximation). (7 declarations; Liu, Lau & Kananian 2019; Robbins & Siegmund 1971; Razaviyayn, Hong & Luo 2013)

**Sources**: [Borkar 2008](https://doi.org/10.1007/978-93-86279-38-5), *Stochastic Approximation*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Liu, Lau & Kananian 2019](https://doi.org/10.1109/tsp.2019.2925601), *Stochastic Successive Convex Approximation for Non-Convex Constrained Stochastic Optimization*; [Robbins & Siegmund 1971](https://doi.org/10.1016/b978-0-12-604550-5.50015-8), *A Convergence Theorem for Non Negative Almost Supermartingales and Some Applications*; [Razaviyayn, Hong & Luo 2013](https://doi.org/10.1137/120891009), *A Unified Convergence Analysis of Block Successive Minimization Methods for Nonsmooth Optimization*


### KKT Subproblem Duality and Strong-Concavity Perturbation Stability

`PaperLib.Optimization.SuccessiveConvex.Duality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SuccessiveConvex/Duality.lean) · 11 public theorems · 1 definitions · 677 lines

Constrained subproblem duality and strong-concavity perturbation stability for Successive Convex/Concave Approximation (SCA / CSSCA) in real normed and Hilbert spaces:

1. **2D Hahn–Banach KKT multipliers and Slater bounds**: Existence, complementary slackness, Lagrangian global optimality, variational inequality, and explicit Slater multiplier upper bound `λ ≤ (f₀ xHat - f₀ x_s) / f₁ x_s` for concave constrained subproblems (`Optimization.exists_lagrange_multiplier_concave_subproblem`, `Optimization.exists_kkt_multiplier_concave_subproblem`).
2. **Strong-concavity quadratic growth, perturbation stability, and radial-projection Lipschitz continuity**: Quadratic growth for `StrongConcaveOn` maximizers (`Optimization.strongConcaveOn_quadratic_growth_of_isMaxOn`), $O(\sqrt{\Delta})$ maximizer stability under unconstrained and Slater-constrained uniform perturbations (`Optimization.norm_sub_le_of_strongConcaveOn_perturbation`, `Optimization.norm_sub_le_of_strongConcaveOn_slater_perturbation`), and explicit Lipschitz continuity of the closed-ball radial-projection maximizer `Optimization.qQuadBallMax` (`Optimization.norm_qQuadBallMax_sub_le`).
3. **Concrete `EuclideanSpace ℝ (Fin 2)` witness**: An explicit `Fin 2` Slater-constrained quadratic subproblem KKT multiplier and radial-projection witness (`Optimization.exists_kkt_multiplier_finTwo_witness`).

**Main declarations**

- **Subproblem KKT multipliers**: `Optimization.exists_lagrange_multiplier_concave_subproblem`, `Optimization.eq_zero_of_forall_inner_sub_nonpos`, `Optimization.exists_kkt_multiplier_concave_subproblem`.
- **Strong-concavity perturbation stability and ball-projection Lipschitzness**: `Optimization.strongConcaveOn_quadratic_growth_of_isMaxOn`, `Optimization.strongConcaveOn_add_concaveOn`, `Optimization.norm_sub_sq_le_of_strongConcaveOn_perturbation`, `Optimization.norm_sub_le_of_strongConcaveOn_perturbation`, `Optimization.norm_sub_sq_le_of_strongConcaveOn_slater_perturbation`, `Optimization.norm_sub_le_of_strongConcaveOn_slater_perturbation`, `Optimization.norm_qQuadBallMax_sub_le`.
- **Concrete `Fin 2` witness**: `Optimization.exists_kkt_multiplier_finTwo_witness`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Duality (KKT Subproblem Duality and Strong-Concavity Perturbation Stability). (11 declarations; Liu, Lau & Kananian 2019; Scutari & Sun 2018; Rockafellar 1970)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Liu, Lau & Kananian 2019](https://doi.org/10.1109/tsp.2019.2925601), *Stochastic Successive Convex Approximation for Non-Convex Constrained Stochastic Optimization*; [Scutari & Sun 2018](https://doi.org/10.1007/978-3-319-97142-1_3), *Parallel and Distributed Successive Convex Approximation Methods for Big-Data Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*


### Tight Inner Approximations and Block Coordinate Ascent

`PaperLib.Optimization.SuccessiveConvex.InnerApprox` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SuccessiveConvex/InnerApprox.lean) · 50 public theorems · 2 definitions · 696 lines

This module develops the abstract tight inner-approximation and block coordinate ascent (BCA--SCA) monotonicity and convergence framework:

- **Tight majorant and minorant families** (`Optimization.IsTightMajorantOn`, `Optimization.IsTightMinorantOn`): global upper/lower bounding on a feasible domain `S` coupled with exact value agreement at the expansion point `x₀ ∈ S`, negation duality (`Optimization.isTightMinorantOn_iff_isTightMajorantOn_neg`), algebraic closure under addition, nonnegative scaling, finite sums, and finite extrema, feasibility transfer (`Optimization.IsTightMajorantOn.le_of_majorant_le_zero`), anchor self-feasibility (`Optimization.IsTightMajorantOn.majorant_self_le_zero`), and convexity of surrogate sublevel sets (`Optimization.convex_sublevel_of_convexOn`).
- **Epigraph SCA ascent** (`Optimization.sca_epigraph_anchor_feasible`, `Optimization.sca_epigraph_ascent`): anchor self-feasibility for the inner-approximated epigraph subproblem and transfer of constraint feasibility and min-objective lower bounds from tight surrogates back to the original nonconvex epigraph problem.
- **Multi-block coordinate ascent (BCA)** (`Optimization.bca_two_block_ascent`, `Optimization.bca_three_block_ascent`, `Optimization.bca_four_block_ascent`, `Optimization.bca_seq_feasible_and_monotone`, `Optimization.bca_seq_tendsto_of_bddAbove`): sweep-level feasibility invariance, weak and strict objective ascent across 2-, 3-, and 4-block updates, sequence-level feasibility and monotonicity by induction, convergence of bounded-above monotone objective sequences to `⨆ i, f i`, and vanishing successive differences.
- **Positive and sharpness witnesses**: concrete quadratic majorant/minorant families, an explicit nonconvex epigraph SCA step, a 3-block BCA witness, an untight global majorant demonstrating failure of anchor self-feasibility without tightness, and sharpness witnesses for `BddAbove` and `Monotone` in sequence convergence.

**Main declarations**

- `Optimization.IsTightMajorantOn`, `Optimization.isTightMajorantOn_def`, `Optimization.isTightMajorantOn_iff`, `Optimization.IsTightMajorantOn.le`, `Optimization.IsTightMajorantOn.self_eq`, `Optimization.IsTightMajorantOn.le_of_majorant_le_zero`, `Optimization.IsTightMajorantOn.majorant_self_le_zero`, `Optimization.convex_sublevel_of_convexOn`.
- `Optimization.IsTightMinorantOn`, `Optimization.isTightMinorantOn_def`, `Optimization.isTightMinorantOn_iff`, `Optimization.isTightMinorantOn_iff_isTightMajorantOn_neg`, `Optimization.IsTightMinorantOn.le`, `Optimization.IsTightMinorantOn.self_eq`, `Optimization.IsTightMinorantOn.le_of_le_minorant`, `Optimization.IsTightMinorantOn.le_minorant_self`, `Optimization.concave_superlevel_of_concaveOn`.
- `Optimization.sca_epigraph_anchor_feasible`, `Optimization.sca_epigraph_ascent`, `Optimization.sca_epigraph_ascent_inf'`, `Optimization.sca_epigraph_strict_ascent`.
- `Optimization.bca_two_block_ascent`, `Optimization.bca_three_block_ascent`, `Optimization.bca_three_block_strict_ascent`, `Optimization.bca_four_block_ascent`, `Optimization.bca_four_block_strict_ascent`, `Optimization.bca_seq_feasible_and_monotone`, `Optimization.bca_seq_tendsto_of_bddAbove`, `Optimization.bca_seq_tendsto_of_step`.
- Positive and sharpness witnesses: `Optimization.isTightMajorantOn_neg_sq`, `Optimization.isTightMinorantOn_sq`, `Optimization.sca_epigraph_witness`, `Optimization.bca_three_block_witness`, `Optimization.untight_majorant_anchor_infeasible_witness`, `Optimization.not_bddAbove_natCast_tendsto`, `Optimization.not_monotone_alternating_tendsto`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.InnerApprox (Tight Inner Approximations and Block Coordinate Ascent). (15 declarations; Marks & Wright 1978; Razaviyayn, Hong & Luo 2013; Razaviyayn, Hong, Luo & Pang 2014)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.InnerApprox (Tight Inner Approximations and Block Coordinate Ascent). (15 declarations; Marks & Wright 1978; Razaviyayn, Hong & Luo 2013; Razaviyayn, Hong, Luo & Pang 2014)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.InnerApprox (Tight Inner Approximations and Block Coordinate Ascent). (15 declarations; Marks & Wright 1978; Razaviyayn, Hong & Luo 2013; Razaviyayn, Hong, Luo & Pang 2014)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.InnerApprox (Tight Inner Approximations and Block Coordinate Ascent). (5 declarations; Marks & Wright 1978; Razaviyayn, Hong & Luo 2013; Razaviyayn, Hong, Luo & Pang 2014)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Marks & Wright 1978](https://doi.org/10.1287/opre.26.4.681), *Technical Note—A General Inner Approximation Algorithm for Nonconvex Mathematical Programs*; [Razaviyayn, Hong & Luo 2013](https://doi.org/10.1137/120891009), *A Unified Convergence Analysis of Block Successive Minimization Methods for Nonsmooth Optimization*; [Razaviyayn, Hong, Luo & Pang 2014](https://doi.org/10.48550/arxiv.1406.3665), *Parallel Successive Convex Approximation for Nonsmooth Nonconvex Optimization*


### Successive Convex Inner Approximation and Marks–Wright KKT Convergence

`PaperLib.Optimization.SuccessiveConvex.InnerApproxKKT` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SuccessiveConvex/InnerApproxKKT.lean) · 6 public theorems · 0 definitions · 507 lines

Deterministic first-order Karush–Kuhn–Tucker stationary-point convergence for successive convex inner-approximation (majorization-minimization / sequential convex programming) algorithms on smooth inequality-constrained nonlinear programs (Marks and Wright, *Operations Research* 26(4), 681–683, 1978):

1. **Positive-scaled KKT transfer**: `Optimization.NonlinearProgram.IsKKTPoint.of_innerApprox_scaled` and its unit-scaling specialization `Optimization.NonlinearProgram.IsKKTPoint.of_innerApprox`, showing that a KKT multiplier vector `lamSub` for an inner-approximating subproblem transfers to `(fun j ↦ c j * lamSub j)` for the original nonlinear program whenever objective and constraint values agree at `x` and each surrogate constraint derivative is a nonnegative multiple `c j` of the true constraint derivative.
2. **Subsequential limit optimality**: `Optimization.NonlinearProgram.isMinOn_of_innerApprox_subseq`, proving that any cluster point `xStar` of a monotone-objective iterate sequence solving convex inner-approximation subproblems is feasible and globally optimal for the limit convex subproblem whenever Slater's condition holds at `xStar`.
3. **Marks–Wright KKT stationary-point convergence**: `Optimization.NonlinearProgram.exists_isKKTPoint_of_innerApprox_subseq`, combining limit subproblem optimality, Boyd–Vandenberghe convex KKT necessity under Slater's condition, and positive-scaled KKT transfer to produce KKT multipliers for the original nonconvex program at `xStar`.
4. **Concrete Euclidean witnesses**: `Optimization.exists_nonconvex_innerApprox_isKKTPoint_fin2` (positive convergence witness on a nonconvex parabolic feasible region in `EuclideanSpace ℝ (Fin 2)`) and `Optimization.exists_concave_min_no_slater_not_isKKTPoint_fin1` (Slater-failure sharpness counterexample on `EuclideanSpace ℝ (Fin 1)`).

**Main declarations**

- `Optimization.NonlinearProgram.IsKKTPoint.of_innerApprox_scaled`
- `Optimization.NonlinearProgram.IsKKTPoint.of_innerApprox`
- `Optimization.NonlinearProgram.isMinOn_of_innerApprox_subseq`
- `Optimization.NonlinearProgram.exists_isKKTPoint_of_innerApprox_subseq`
- `Optimization.exists_nonconvex_innerApprox_isKKTPoint_fin2`
- `Optimization.exists_concave_min_no_slater_not_isKKTPoint_fin1`

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.InnerApproxKKT (Successive Convex Inner Approximation and Marks–Wright KKT Convergence). (6 declarations; Marks & Wright 1978; Razaviyayn, Hong & Luo 2013; Razaviyayn, Hong, Luo & Pang 2014)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Marks & Wright 1978](https://doi.org/10.1287/opre.26.4.681), *Technical Note—A General Inner Approximation Algorithm for Nonconvex Mathematical Programs*; [Razaviyayn, Hong & Luo 2013](https://doi.org/10.1137/120891009), *A Unified Convergence Analysis of Block Successive Minimization Methods for Nonsmooth Optimization*; [Razaviyayn, Hong, Luo & Pang 2014](https://doi.org/10.48550/arxiv.1406.3665), *Parallel Successive Convex Approximation for Nonsmooth Nonconvex Optimization*


### First-Order Convex Majorants and Perspective Convexity for Successive Convex Approximation

`PaperLib.Optimization.SuccessiveConvex.Majorants` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SuccessiveConvex/Majorants.lean) · 52 public theorems · 7 definitions · 798 lines

Flags: 3 formalization caveats

Reusable first-order convex majorization inequalities, tightness identities, and perspective convexity results over `ℝ`, `RCLike` inner product spaces, and complex Euclidean spaces for successive convex approximation (SCA):

1. **Power majorants (`powerMajorant`)**: tangent majorant `(c - 1) * x₀ ^ c - c * x₀ ^ (c - 1) * x` for `x ↦ -(x ^ c)` when `1 < c ∨ c < 0`, global majorization `neg_rpow_le_powerMajorant` with equality iff `x = x₀`, reciprocal negative-affine bound `inv_powerMajorant_le_neg_rpow` for `1 < c` on the negative-surrogate domain, and convexity `convexOn_neg_inv_powerMajorant` of `x ↦ -(powerMajorant x x₀ c)⁻¹`.
2. **Negative squared-norm majorants (`negNormSqMajorant`)**: tangent majorant `2 * RCLike.re ⟪c - x₀, x - x₀⟫_𝕜 - ‖x₀ - c‖ ^ 2` for `x ↦ -(‖x - c‖ ^ 2)` on any real or complex inner product space, exact residual identity `neg_norm_sub_sq_eq`, global majorization `neg_norm_sub_sq_le`, equality iff `x = x₀`, and global convexity.
3. **Positive and negative bilinear majorants (`posBilinearMajorant`, `negBilinearMajorant`)**: separable quadratic majorants `((y₀ / x₀) * x ^ 2 + (x₀ / y₀) * y ^ 2) / 2` for `x * y` (`0 < x₀, 0 < y₀`) and `(x - y) ^ 2 / 4 + (x₀ + y₀) ^ 2 / 4 - (x₀ + y₀) * (x + y) / 2` for `-(x * y)`, exact equality characterizations (`y₀ * x = x₀ * y` and `x + y = x₀ + y₀`), and joint convexity on `ℝ × ℝ`.
4. **Quadratic-over-linear majorants (`quadOverLinMajorant`, `quadOverLinMatrixMajorant`)**: tangent majorant `(RCLike.re ⟪x₀, C x₀⟫_𝕜 / y₀ ^ 2) * y - 2 * RCLike.re ⟪x₀, C x⟫_𝕜 / y₀` for `-(RCLike.re ⟪x, C x⟫_𝕜 / y)` when `C` is symmetric and positive semidefinite, joint perspective convexity `convexOn_re_inner_div` on `Set.univ ×ˢ Set.Ioi 0`, global convexity of the majorant, and specialization `quadOverLinMatrixMajorant` to `Matrix (Fin n) (Fin n) ℂ` with `Matrix.PosSemidef` on `EuclideanSpace ℂ (Fin n)`.
5. **Logarithmic tangent majorants (`logLinearMajorant`)**: tangent majorant `Real.log u₀ + (u - u₀) / u₀` for `Real.log u` (`0 < u₀`), global majorization `log_le_logLinearMajorant` with equality iff `u = u₀`, and global convexity.
6. **Sharpness counterexamples**: concrete counterexamples demonstrating failure of quadratic-over-linear majorization when `C` is not positive semidefinite or not symmetric over `ℝ`, and failure of power majorization for `0 < c < 1`.

**Main declarations**

- **Power majorants**: `Optimization.powerMajorant`, `Optimization.powerMajorant_def`, `Optimization.powerMajorant_apply`, `Optimization.powerMajorant_self`, `Optimization.strictConvexOn_rpow_Ioi`, `Optimization.convexOn_rpow_Ioi`, `Optimization.neg_rpow_le_powerMajorant`, `Optimization.neg_rpow_eq_powerMajorant_iff`, `Optimization.convexOn_powerMajorant`, `Optimization.inv_powerMajorant_le_neg_rpow`, `Optimization.self_mem_neg_powerMajorant_domain`, `Optimization.convexOn_neg_inv_powerMajorant`.
- **Negative squared-norm majorants**: `Optimization.negNormSqMajorant`, `Optimization.negNormSqMajorant_def`, `Optimization.negNormSqMajorant_apply`, `Optimization.negNormSqMajorant_self`, `Optimization.neg_norm_sub_sq_eq`, `Optimization.neg_norm_sub_sq_le`, `Optimization.neg_norm_sub_sq_eq_iff`, `Optimization.convexOn_negNormSqMajorant`.
- **Bilinear majorants**: `Optimization.posBilinearMajorant`, `Optimization.posBilinearMajorant_def`, `Optimization.posBilinearMajorant_apply`, `Optimization.posBilinearMajorant_self`, `Optimization.mul_le_posBilinearMajorant`, `Optimization.mul_eq_posBilinearMajorant_iff`, `Optimization.convexOn_posBilinearMajorant`, `Optimization.negBilinearMajorant`, `Optimization.negBilinearMajorant_def`, `Optimization.negBilinearMajorant_apply`, `Optimization.negBilinearMajorant_self`, `Optimization.neg_mul_le_negBilinearMajorant`, `Optimization.neg_mul_eq_negBilinearMajorant_iff`, `Optimization.convexOn_negBilinearMajorant`.
- **Quadratic-over-linear majorants**: `Optimization.quadOverLinMajorant`, `Optimization.quadOverLinMajorant_def`, `Optimization.quadOverLinMajorant_apply`, `Optimization.quadOverLinMajorant_self`, `Optimization.neg_re_inner_div_le_quadOverLinMajorant`, `Optimization.convexOn_re_inner_div`, `Optimization.convexOn_quadOverLinMajorant`, `Optimization.quadOverLinMatrixMajorant`, `Optimization.quadOverLinMatrixMajorant_def`, `Optimization.quadOverLinMatrixMajorant_apply`, `Optimization.quadOverLinMatrixMajorant_eq_dotProduct`, `Optimization.quadOverLinMatrixMajorant_self`, `Optimization.neg_re_dotProduct_div_le_quadOverLinMatrixMajorant`, `Optimization.convexOn_re_dotProduct_div`, `Optimization.convexOn_quadOverLinMatrixMajorant`.
- **Logarithmic majorants**: `Optimization.logLinearMajorant`, `Optimization.logLinearMajorant_def`, `Optimization.logLinearMajorant_apply`, `Optimization.logLinearMajorant_self`, `Optimization.log_le_logLinearMajorant`, `Optimization.log_eq_logLinearMajorant_iff`, `Optimization.convexOn_logLinearMajorant`.
- **Counterexamples**: `Optimization.quadOverLin_not_psd_counterexample`, `Optimization.quadOverLin_not_symm_counterexample`, `Optimization.powerMajorant_exponent_counterexample`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Majorants (First-Order Convex Majorants and Perspective Convexity for Successive Convex Approximation). (15 declarations; Marks & Wright 1978; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Majorants (First-Order Convex Majorants and Perspective Convexity for Successive Convex Approximation). (15 declarations; Marks & Wright 1978; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Majorants (First-Order Convex Majorants and Perspective Convexity for Successive Convex Approximation). (15 declarations; Marks & Wright 1978; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Majorants (First-Order Convex Majorants and Perspective Convexity for Successive Convex Approximation). (9 declarations; Marks & Wright 1978; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Marks & Wright 1978](https://doi.org/10.1287/opre.26.4.681), *Technical Note—A General Inner Approximation Algorithm for Nonconvex Mathematical Programs*; [Scutari, Facchinei, Song et al. 2014](https://doi.org/10.1109/tsp.2013.2293126), *Decomposition by Partial Linearization: Parallel Optimization of Multi-Agent Systems*; [Razaviyayn, Hong & Luo 2013](https://doi.org/10.1137/120891009), *A Unified Convergence Analysis of Block Successive Minimization Methods for Nonsmooth Optimization*


### KKT Stationarity and Pathwise CSSCA Convergence

`PaperLib.Optimization.SuccessiveConvex.Stationarity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SuccessiveConvex/Stationarity.lean) · 11 public theorems · 1 definitions · 1,445 lines

Constrained KKT stationarity, threshold-upcrossing and compact cluster-point convergence lemmas, and pathwise Constrained Stochastic Successive Convex/Concave Approximation (CSSCA) convergence:

1. **KKT stationarity predicate and upcrossing / cluster-point lemmas**: Constrained KKT stationarity `Optimization.IsKKTStationaryOn`, `Set.univ` and interior characterizations (`Optimization.isKKTStationaryOn_univ_iff`, `Optimization.isKKTStationaryOn_univ_of_mem_interior`), the deterministic real-sequence threshold-upcrossing convergence lemma `Optimization.tendsto_zero_of_summable_mul_of_lipschitz`, and compact unique-cluster-point convergence `Optimization.tendsto_of_isCompact_of_unique_mapClusterPt`.
2. **Subproblem KKT bounds and pathwise CSSCA KKT stationarity**: Gradient-Lipschitz boundedness (`Optimization.bdd_and_lip_on_of_gradient_lip`), uniform Slater KKT multiplier bounds (`Optimization.exists_uniform_kkt_multiplier_seq`), subsequence KKT stationarity (`Optimization.isKKTStationaryOn_of_subseq_tendsto`), pathwise merit descent and subsequential KKT stationarity (`Optimization.cssca_pathwise_subseq_stationarity`), and full-sequence step vanishing and cluster-point KKT stationarity (`Optimization.cssca_pathwise_tendsto_of_lipschitz_oracle`).

**Main declarations**

- **KKT stationarity and convergence lemmas**: `Optimization.IsKKTStationaryOn`, `Optimization.isKKTStationaryOn_def`, `Optimization.isKKTStationaryOn_iff`, `Optimization.isKKTStationaryOn_univ_iff`, `Optimization.isKKTStationaryOn_univ_of_mem_interior`, `Optimization.tendsto_zero_of_summable_mul_of_lipschitz`, `Optimization.tendsto_of_isCompact_of_unique_mapClusterPt`.
- **Subproblem multiplier bounds and pathwise CSSCA convergence**: `Optimization.bdd_and_lip_on_of_gradient_lip`, `Optimization.exists_uniform_kkt_multiplier_seq`, `Optimization.isKKTStationaryOn_of_subseq_tendsto`, `Optimization.cssca_pathwise_subseq_stationarity`, `Optimization.cssca_pathwise_tendsto_of_lipschitz_oracle`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.Stationarity (KKT Stationarity and Pathwise CSSCA Convergence). (11 declarations; Liu, Lau & Kananian 2019; Scutari, Facchinei, Song et al. 2014; Razaviyayn, Hong & Luo 2013)

**Sources**: [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Nocedal & Wright 2006](https://doi.org/10.1007/978-0-387-40065-5), *Numerical Optimization*; [Liu, Lau & Kananian 2019](https://doi.org/10.1109/tsp.2019.2925601), *Stochastic Successive Convex Approximation for Non-Convex Constrained Stochastic Optimization*; [Scutari, Facchinei, Song et al. 2014](https://doi.org/10.1109/tsp.2013.2293126), *Decomposition by Partial Linearization: Parallel Optimization of Multi-Agent Systems*; [Razaviyayn, Hong & Luo 2013](https://doi.org/10.1137/120891009), *A Unified Convergence Analysis of Block Successive Minimization Methods for Nonsmooth Optimization*


### Almost-Sure CSSCA Convergence and Deterministic MM-SCA Convergence

`PaperLib.Optimization.SuccessiveConvex.StochasticConvergence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SuccessiveConvex/StochasticConvergence.lean) · 5 public theorems · 0 definitions · 1,016 lines

Deterministic Majorization–Minimization SCA (MM-SCA) convergence and almost-sure Constrained Stochastic Successive Convex/Concave Approximation (CSSCA) convergence in real Hilbert spaces:

1. **Deterministic MM-SCA convergence**: Monotone objective ascent, primal feasibility, square-summable steps, and cluster-point KKT stationarity for deterministic majorization-minimization SCA (`Optimization.deterministic_mm_sca_monotone_and_tendsto`).
2. **Almost-sure CSSCA KKT stationarity and convergence**: Almost-sure subsequential and full-sequence CSSCA KKT stationarity (`Optimization.cssca_ae_subseq_stationarity`, `Optimization.cssca_ae_stationarity`, `Optimization.cssca_ae_tendsto_of_unique_stationary`), and the `Optimization.quadSurrogateEval` + `Optimization.qQuadBallMax` closed-ball specialization (`Optimization.cssca_qQuadBallMax_ae_stationarity`).

**Main declarations**

- **Deterministic MM-SCA and almost-sure CSSCA convergence**: `Optimization.deterministic_mm_sca_monotone_and_tendsto`, `Optimization.cssca_ae_subseq_stationarity`, `Optimization.cssca_ae_stationarity`, `Optimization.cssca_ae_tendsto_of_unique_stationary`, `Optimization.cssca_qQuadBallMax_ae_stationarity`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SuccessiveConvex.StochasticConvergence (Almost-Sure CSSCA Convergence and Deterministic MM-SCA Convergence). (8 declarations; Liu, Lau & Kananian 2019; Robbins & Siegmund 1971; Razaviyayn, Hong & Luo 2013)

**Sources**: [Borkar 2008](https://doi.org/10.1007/978-93-86279-38-5), *Stochastic Approximation*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Liu, Lau & Kananian 2019](https://doi.org/10.1109/tsp.2019.2925601), *Stochastic Successive Convex Approximation for Non-Convex Constrained Stochastic Optimization*; [Robbins & Siegmund 1971](https://doi.org/10.1016/b978-0-12-604550-5.50015-8), *A Convergence Theorem for Non Negative Almost Supermartingales and Some Applications*; [Razaviyayn, Hong & Luo 2013](https://doi.org/10.1137/120891009), *A Unified Convergence Analysis of Block Successive Minimization Methods for Nonsmooth Optimization*


