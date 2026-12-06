# Inventory Control

Area `PaperLib.Optimization.InventoryControl` of DeepMind's PaperLib: 12 modules, 299 public theorems, 70 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BaseStock` | 54 | Base-Stock and $(s, S)$ Policies and Long-Run Average Costs |
| `BellmanOptimality` | 18 | Stochastic Inventory Control: Bellman Verification and Finite-Horizon Optimality |
| `CostBalancing` | 37 | Stochastic Inventory Control: Marginal Cost Accounting and Cost-Balancing Policy |
| `CostBalancingBound` | 4 | Stochastic Inventory Control: Competitive Guarantees for Randomized Cost Balancing |
| `CostBalancingCharging` | 18 | Stochastic Inventory Control: Pathwise Charging and Stage Disintegration for Cost Balancing |
| `CostStructure` | 25 | Stochastic Multi-Location Inventory Control: Expected Costs and Structural Bounds |
| `KConvexity` | 61 | Scarf $K$-Convexity, $(s, S)$ Minimizers, and Bellman Dynamic Programming |
| `LinearOptimality` | 5 | Stochastic Inventory Control: Infinite-Horizon Linear Base-Stock Optimality |
| `Model` | 64 | Stochastic Multi-Location Inventory Control: Dynamics, Policies, and Trajectory Rollout |
| `StationarySS` | 2 | Stochastic Inventory Control: Infinite-Horizon Stationary $(s, S)$ Optimality |
| `TerminalBound` | 8 | Stochastic Multi-Location Inventory Control: Terminal-State Bounds and Witnesses |
| `VanishingDiscount` | 3 | Stochastic Inventory Control: Vanishing-Discount Relative Value Envelope |

### Base-Stock and $(s, S)$ Policies and Long-Run Average Costs

`PaperLib.Optimization.InventoryControl.BaseStock` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/BaseStock.lean) · 54 public theorems · 13 definitions · 1,030 lines

Base-stock and $(s, S)$ inventory control policies, single-period expected holding costs, and exact long-run average cost evaluation and minimizer existence for decoupled stationary base-stock policies under i.i.d. bounded demands.

**Main declarations**

- **Policy constructors and trajectories**: `baseStockFeedback`, `baseStockPolicy`, `stationaryBaseStockPolicy`, `decoupledBaseStockPolicy`, `decoupledStationaryBaseStockPolicy`, `sSFeedback`, `sSPolicy`, `stationarySSPolicy`, `decoupledSSPolicy`, `decoupledStationarySSPolicy`, `isStationaryPolicy_decoupledStationaryBaseStockPolicy`, `isStationaryPolicy_decoupledStationarySSPolicy`, `baseStockTraj`, `baseStockTraj_order_eq_prev_demand`, `baseStockTraj_state_eq_sub`, `baseStockTraj_mem_Icc`.
- **Expected holding cost**: `expectedHoldingCost`, `expectedHoldingCost_nonneg`, `expectedHoldingCost_convexOn`, `expectedHoldingCost_continuous`, `expectedHoldingCost_tendsto_cocompact`, `exists_isMinOn_expectedHoldingCost`, `exists_isMinOn_Ici_of_isRegularHoldingCost`.
- **Long-run average cost of stationary base-stock policies**: `stationaryBaseStockLimit`, `tendsto_expectedFiniteCostENN_decoupledStationaryBaseStock`, `expectedInfiniteCostENN_decoupledStationaryBaseStock_eq`, `expectedInfiniteCost_decoupledStationaryBaseStock_eq`, `exists_isMinOn_stationaryBaseStockLimit`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*; [Beyer & Sethi 1997](https://doi.org/10.1023/a:1022651322174), *Average Cost Optimality in Inventory Models with Markovian Demands*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*


### Stochastic Inventory Control: Bellman Verification and Finite-Horizon Optimality

`PaperLib.Optimization.InventoryControl.BellmanOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/BellmanOptimality.lean) · 18 public theorems · 2 definitions · 1,308 lines

Past-future demand disintegration along causal rollout kernels, coordinate stage-cost disintegration and multi-location lower bounds, and finite-horizon Bellman verification of Scarf $(s, S)$ and base-stock optimality under independent bounded demands.

**Main declarations**

- **Past-future demand disintegration**: `truncDemand`, `futDemand`, `invState_truncDemand`, `rolloutKernel_truncDemand`, `rolloutKernel_map_castLE`, `lintegral_truncDemand_futDemand`, `lintegral_coord_step_eq`, `sum_coord_stage_le_expectedFiniteCostENN`.
- **Finite-horizon Bellman optimality**: `exists_finite_optimal_sSPolicy`, `exists_finite_optimal_baseStockPolicy`, `exists_finite_optimal_decoupledBaseStockPolicy`, `twoLocationBernoulli_finite_optimal_witness`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*; [Levi, Pál, Roundy & Shmoys 2007](https://doi.org/10.1287/moor.1060.0205), *Approximation Algorithms for Stochastic Inventory Control Models*


### Stochastic Inventory Control: Marginal Cost Accounting and Cost-Balancing Policy

`PaperLib.Optimization.InventoryControl.CostBalancing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/CostBalancing.lean) · 37 public theorems · 16 definitions · 1,141 lines

Marginal cost accounting and the randomized cost-balancing Markov policy of Levi--Pál--Roundy--Shmoys (2007) and Levi--Shi (2013) for single-location finite-horizon stochastic inventory control with fixed-plus-linear ordering costs `c(z) = K * 1_{z > 0} + m * z` (`0 ≤ K`, `0 ≤ m`) and piecewise-linear holding/backorder costs `r(z) = a * max 0 z + b * max 0 (-z)` (`0 < a`, `m ≤ b`).

**Main declarations**

- `Optimization.InventoryControl.pwLinearHoldingCost`, `isRegularHoldingCost_pwLinearHoldingCost`, `adjHoldingWeight`, `adjBacklogWeight`, `cumDemRange`, `scalarState`, `marginalHoldingCost`, `oneStepBacklogCost`, `initialConst`, `marginalHoldingCost_eq_posPart_sub`, `sum_stageCost_pwLinear_eq_marginal`.
- `Optimization.InventoryControl.expMarginalHolding`, `expOneStepBacklog`, `balancingOrder`, `balancingCost`, `holdingKOrder`, `balancingProb`, `costBalancing_params_spec`, `costBalancingPolicy`, `costBalancingPolicy_isMarkov`, `costBalancingPolicy_apply`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Birge & Louveaux 2011](https://doi.org/10.1007/978-1-4614-0237-4), *Introduction to Stochastic Programming*; [Levi, Pál, Roundy & Shmoys 2007](https://doi.org/10.1287/moor.1060.0205), *Approximation Algorithms for Stochastic Inventory Control Models*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*


### Stochastic Inventory Control: Competitive Guarantees for Randomized Cost Balancing

`PaperLib.Optimization.InventoryControl.CostBalancingBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/CostBalancingBound.lean) · 4 public theorems · 1 definitions · 1,173 lines

Competitive-ratio upper and lower bounds for the single-location cost-balancing Markov policy of Levi--Pál--Roundy--Shmoys (2007) and Levi--Shi (2013) under independent bounded demands, fixed-plus-linear ordering costs `c(z) = K * 1_{z > 0} + m * z` (`0 ≤ K`, `0 ≤ m`), and piecewise-linear holding/backorder costs `r(z) = a * max 0 z + b * max 0 (-z)` (`0 < a`, `m ≤ b`).

**Main declarations**

- `Optimization.InventoryControl.expectedFiniteCostENN_costBalancing_linear_le`: tight 2-approximation guarantee for `costBalancingPolicy` when `K = 0`.
- `Optimization.InventoryControl.expectedFiniteCostENN_costBalancing_affine_le`: 3-approximation guarantee for `costBalancingPolicy` for general `0 ≤ K`.
- `Optimization.InventoryControl.exists_costBalancing_linear_ratio_ge`: asymptotic tightness of the competitive ratio `2` (`2 - ε` lower bound for every `ε > 0`) on single-period Bernoulli instances with `0 < m ≤ b` and `0 < a`.
- `Optimization.InventoryControl.bernoulli_costBalancing_affine_witness`: concrete non-vacuity witness on fair Bernoulli demands with positive setup cost `K = 1` and `m = 2 ≤ b = 3`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Levi, Pál, Roundy & Shmoys 2007](https://doi.org/10.1287/moor.1060.0205), *Approximation Algorithms for Stochastic Inventory Control Models*


### Stochastic Inventory Control: Pathwise Charging and Stage Disintegration for Cost Balancing

`PaperLib.Optimization.InventoryControl.CostBalancingCharging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/CostBalancingCharging.lean) · 18 public theorems · 1 definitions · 994 lines

Pathwise cumulative-order charging inequalities, coupled stage-`k` rollout disintegration, and one-step balancing inequalities for the single-location randomized cost-balancing policy of Levi--Pál--Roundy--Shmoys (2007) and Levi--Shi (2013).

**Main declarations**

- `Optimization.InventoryControl.cumOrders`, `sum_marginalHoldingCost_lt_le`, `sum_oneStepBacklogCost_ge_le`, `sum_fixedCost_crossing_le`: pathwise cumulative-order charging inequalities for marginal holding, one-step backlog, and setup costs.
- `Optimization.InventoryControl.lintegral_cb_pair_stage_eq`, `costBalancingPolicy_stage_le`, `finiteAvgCostENN_pwLinear_eq_marginal`: stage-`k` coupled disintegration, one-step balancing inequalities (`2` for `K = 0`, `3` for `0 ≤ K`), and exact `ℝ≥0∞` marginal decomposition of `finiteAvgCostENN`.
- `Optimization.InventoryControl.pathwise_charging_witness`: concrete positive witness on `Fin 2` verifying strict positivity and the pathwise holding, backlog, and setup charging inequalities.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Levi, Pál, Roundy & Shmoys 2007](https://doi.org/10.1287/moor.1060.0205), *Approximation Algorithms for Stochastic Inventory Control Models*


### Stochastic Multi-Location Inventory Control: Expected Costs and Structural Bounds

`PaperLib.Optimization.InventoryControl.CostStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/CostStructure.lean) · 25 public theorems · 6 definitions · 687 lines

Expected finite-horizon and long-run average costs for multi-location stochastic inventory control problems (`Optimization.InventoryControl.InventoryProblem`), together with monotonicity, scaling, subadditive/linear decoupling, and exact finite-horizon linear cost transformations.

**Main declarations**

- `Optimization.InventoryControl.stageCostENN`, `finiteAvgCostENN`, `expectedFiniteCostENN`, `expectedFiniteCost`, `expectedInfiniteCostENN`, `expectedInfiniteCost`.
- `Optimization.InventoryControl.expectedFiniteCostENN_congr_policy`, `expectedInfiniteCostENN_congr_policy`, `expectedFiniteCostENN_mono_ordering`, `expectedInfiniteCostENN_mono_ordering`, `expectedFiniteCostENN_le_mul_of_ordering_le`, `expectedInfiniteCostENN_le_mul_of_ordering_le`.
- `Optimization.InventoryControl.expectedFiniteCostENN_decoupled_of_subadditive`, `expectedInfiniteCostENN_decoupled_of_subadditive`, `expectedFiniteCostENN_decoupled_eq_sum_of_linear`.
- `Optimization.InventoryControl.expectedFiniteCost_add_linear`, `expectedFiniteCost_costTransform`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*; [Beyer & Sethi 1997](https://doi.org/10.1023/a:1022651322174), *Average Cost Optimality in Inventory Models with Markovian Demands*


### Scarf $K$-Convexity, $(s, S)$ Minimizers, and Bellman Dynamic Programming

`PaperLib.Optimization.InventoryControl.KConvexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/KConvexity.lean) · 61 public theorems · 7 definitions · 1,447 lines

Pure 1D real analysis of Scarf $K$-convexity, $(s, S)$ threshold minimizers, finite-horizon $K$-convex Bellman dynamic programming, and discounted infinite-horizon $(s, S)$ optimality:

- **Scarf $K$-convexity (`Optimization.InventoryControl.IsKConvex`)**: division-free 3-point formulation, equivalence to Scarf's secant-slope formulation (`isKConvex_iff_scarf`), `0`-convexity as convexity (`isKConvex_zero_iff_convexOn`), and closure under monotonicity, addition, nonnegative scaling, translation, limits, and probability integrals.
- **Scarf $(s, S)$ minimizers (`Optimization.InventoryControl.scarfThreshold`, `Optimization.InventoryControl.isKConvex_sS_value`)**: global minimizer `S` and threshold `s := sInf {x ≤ S | g x ≤ g S + K}` attaining `sInf_{y ≥ x} ((if x < y then K else 0) + g y)`, with preservation of $K$-convexity, continuity, lower boundedness, and right-tail coercivity.
- **Finite-horizon Bellman DP (`Optimization.InventoryControl.bellmanStep`, `Optimization.InventoryControl.bellmanVal`)**: backward recursion over convex coercive stage costs and bounded-support demands, establishing $K$-convexity, continuity, nonnegativity, and period-wise $(s_k, S_k)$ optimality for `m ≥ 0` and `m = 0`.
- **Infinite-horizon discounted DP (`Optimization.InventoryControl.discBellmanVal`)**: for stationary `m = 0` data with `β ∈ [0, 1)`, monotone pointwise convergence, uniform geometric convergence on `(-∞, B]`, continuity, $K$-convexity, exact Bellman equation, and stationary $(s, S)$ optimality, illustrated on `K = 1`, `L y = y ^ 2`, `ν = Measure.dirac 1`.

**Main declarations**

- `IsKConvex`, `isKConvex_def`, `isKConvex_iff`, `isKConvex_iff_scarf`, `isKConvex_zero_iff_convexOn`, `IsKConvex.mono`, `IsKConvex.add`, `IsKConvex.smul_nonneg`, `IsKConvex.translate`, `IsKConvex.integral`, `IsKConvex.of_tendsto`.
- `scarfThreshold`, `scarfThreshold_le`, `apply_scarfThreshold`, `lt_apply_of_lt_scarfThreshold`, `le_add_of_scarfThreshold_le`, `sS_value_eq_sInf`, `sS_value_attained`, `isKConvex_sS_value`, `continuous_sS_value`, `exists_sS_minimizers`.
- `bellmanStep`, `bellmanRem`, `bellmanVal`, `bellmanVal_finite_horizon_sS_optimality`, `bellmanVal_isKConvex`, `bellmanVal_continuous`, `bellmanVal_nonneg`, `bellmanVal_sS_optimal`, `bellmanVal_zero_isKConvex`, `bellmanVal_zero_sS_optimal`.
- `discBellmanVal`, `bellmanVal_stationary_mono`, `bellmanVal_stationary_le_upperBound`, `tendsto_bellmanVal_stationary`, `discBellmanVal_isKConvex`, `discBellmanVal_continuous`, `discBellmanVal_bellman_eq`, `discBellmanVal_sS_optimal`.
- `oneStepSqVal`, `bellmanVal_one_sq_dirac`, `isKConvex_one_oneStepSqVal`, `not_isKConvex_zero_oneStepSqVal`, `discBellmanVal_witness_sq_dirac`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*; [Beyer & Sethi 1997](https://doi.org/10.1023/a:1022651322174), *Average Cost Optimality in Inventory Models with Markovian Demands*


### Stochastic Inventory Control: Infinite-Horizon Linear Base-Stock Optimality

`PaperLib.Optimization.InventoryControl.LinearOptimality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/LinearOptimality.lean) · 5 public theorems · 0 definitions · 501 lines

Infinite-horizon long-run average-cost stationary base-stock optimality under linear ordering costs `c(z) = m * z` (`0 ≤ m`) and i.i.d. bounded demands, together with integrable order bounds under finite stage cost and a two-location Bernoulli witness.

**Main declarations**

- `Optimization.InventoryControl.integrable_order_of_linear_lower_bound`: integrability of per-period coordinates `u k j` on `demandLaw ⊗ₘ rolloutKernel π x₀ N` whenever finite-horizon cost is finite and `c(∑ l, u l) ≥ m * u j` (`0 < m`).
- `Optimization.InventoryControl.exists_infinite_optimal_decoupledStationaryBaseStock`: existence of a single initial-state-free stationary target vector `S : Fin M → ℝ` simultaneously optimizing every single-location projection `P.loc i` and the coupled `M`-location problem `P` across all initial states `x₀` and all causal Markov policies `π`.
- `Optimization.InventoryControl.twoLocationBernoulli_linear_optimal_witness`: finite-cost optimality witness on the two-location Bernoulli problem.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*; [Beyer & Sethi 1997](https://doi.org/10.1023/a:1022651322174), *Average Cost Optimality in Inventory Models with Markovian Demands*


### Stochastic Multi-Location Inventory Control: Dynamics, Policies, and Trajectory Rollout

`PaperLib.Optimization.InventoryControl.Model` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/Model.lean) · 64 public theorems · 21 definitions · 860 lines

Discrete-time stochastic multi-location inventory control models over `M` locations with nonnegative order quantities `u_k ∈ ℝ≥0^M` and nonnegative demands `w_k ∈ ℝ≥0^M`:

**Main declarations**

- `Optimization.InventoryControl.invState`, `invState_def`, `invState_apply`, `invState_zero`, `invState_succ`, `invState_succ_init`, `measurable_invState`.
- `Optimization.InventoryControl.MarkovPolicy`, `CausalPolicy`, `MarkovPolicy.toCausal`, `IsStationaryPolicy`, `deterministicCausalPolicy`, `deterministicMarkovPolicy`, `SingleMarkovPolicy`, `SingleMarkovPolicy.toMulti`, `piKernel`, `decoupledPolicy`, `decoupledPolicy_map_eval`, `decoupledPolicy_map_coord_pi`, `decoupledPolicy_eq_toMulti`.
- `Optimization.InventoryControl.stepKernel`, `rolloutKernel`, `rolloutKernel_isMarkov`, `lintegral_rolloutKernel_succ`, `rolloutKernel_snoc_integral`, `rolloutKernel_restrict_eq`, `deterministicTrajectory`, `rolloutKernel_deterministic`, `rolloutKernel_decoupled_map`.
- `Optimization.InventoryControl.InventoryProblem`, `InventoryProblem.loc`, `IsRegularOrderingCost`, `isRegularOrderingCost_fixedPlusLinear`, `IsRegularHoldingCost`, `IsIndependentBoundedDemand`, `IsIIDBoundedDemand`, `IsBoundedDemandUpTo`, `isBoundedDemandUpTo_loc`, `isIndependentBoundedDemand_loc`, `isIIDBoundedDemand_loc`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Shapiro, Dentcheva & Ruszczyński 2009](https://doi.org/10.1137/1.9780898718751), *Lectures on Stochastic Programming*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*; [Levi, Pál, Roundy & Shmoys 2007](https://doi.org/10.1287/moor.1060.0205), *Approximation Algorithms for Stochastic Inventory Control Models*


### Stochastic Inventory Control: Infinite-Horizon Stationary $(s, S)$ Optimality

`PaperLib.Optimization.InventoryControl.StationarySS` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/StationarySS.lean) · 2 public theorems · 0 definitions · 1,474 lines

Infinite-horizon average-cost stationary $(s, S)$ optimality and coordinate lower bounds under fixed-plus-linear ordering costs `K * 1_{z > 0} + m * z` (`0 ≤ K`, `0 ≤ m`) and i.i.d. bounded demands.

**Main declarations**

- `Optimization.InventoryControl.exists_infinite_optimal_stationarySSPolicy`: stationary `(s, S)` optimality on `P.loc i` and coordinate lower bound on any `M`-location problem `Q`.
- `Optimization.InventoryControl.twoLocationBernoulli_sS_optimal_witness`: finite-cost stationary $(s, S)$ optimality and coordinate lower-bound witness on `twoLocationBernoulliProblem`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*; [Beyer & Sethi 1997](https://doi.org/10.1023/a:1022651322174), *Average Cost Optimality in Inventory Models with Markovian Demands*


### Stochastic Multi-Location Inventory Control: Terminal-State Bounds and Witnesses

`PaperLib.Optimization.InventoryControl.TerminalBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/TerminalBound.lean) · 8 public theorems · 2 definitions · 901 lines

Asymptotic terminal-state vanishing under finite long-run average cost for regular convex coercive holding costs and uniformly bounded demands, together with a non-degenerate two-location Bernoulli inventory control witness.

**Main declarations**

- `Optimization.InventoryControl.tendsto_div_nat_zero_of_step_le_of_avg_bdd`, `tendsto_div_nat_zero_of_step_ge_of_avg_bdd`.
- `Optimization.InventoryControl.IsRegularHoldingCost.exists_linear_lower_bound`.
- `Optimization.InventoryControl.tendsto_expected_terminal_abs_invState_div_zero`, `tendsto_expected_terminal_invState_sub_div_zero`.
- `Optimization.InventoryControl.bernoulliStepLaw`, `twoLocationBernoulliProblem`, `twoLocationBernoulliProblem_regular`, `expectedFiniteCostENN_zeroPolicy_lt_top`, `twoLocationBernoulliProblem_finite_cost`.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*; [Beyer & Sethi 1997](https://doi.org/10.1023/a:1022651322174), *Average Cost Optimality in Inventory Models with Markovian Demands*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*


### Stochastic Inventory Control: Vanishing-Discount Relative Value Envelope

`PaperLib.Optimization.InventoryControl.VanishingDiscount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/InventoryControl/VanishingDiscount.lean) · 3 public theorems · 1 definitions · 739 lines

Schäl's vanishing-discount relative value envelope for infinite-horizon discounted `(s, S)` dynamic programming and the finite-horizon Abelian-Cesàro inequality connecting Cesàro partial sums to `(1 - β)`-scaled discounted sums.

**Main declarations**

- `Optimization.InventoryControl.vanishing_discount_sS_envelope`: existence of stationary thresholds `s_star ≤ S_star`, average cost `ρ_star ≥ 0`, and a Borel-measurable finite relative value envelope `hInf : ℝ → ℝ≥0∞` satisfying the `(s_star, S_star)` superharmonic Bellman inequality everywhere, together with a discount sequence `β_seq → 1⁻` along which `(1 - β_seq k) * discBellmanVal K (β_seq k) L ν x` asymptotically dominates `ρ_star`.
- `Optimization.InventoryControl.abelian_cesaro_bound`: finite-horizon Abelian-Cesàro inequality bounding `(1 - β) * ∑_{k < M_hor} β^k * a k` in terms of Cesàro partial-sum bounds without infinite series.
- `Optimization.InventoryControl.bernoulliStepLaw_vanishing_discount_witness`: concrete non-vacuity witness for `vanishing_discount_sS_envelope` under `bernoulliStepLaw` and quadratic holding cost.

**Sources**: [Puterman 1994](https://doi.org/10.1002/9780470316887), *Markov Decision Processes*; [Hernández-Lerma & Lasserre 1996](https://doi.org/10.1007/978-1-4612-0729-0), *Discrete-Time Markov Control Processes*; [Schäl 1993](https://doi.org/10.1287/moor.18.1.163), *Average Optimality in Dynamic Programming with General State Space*; [Zheng 1991](https://doi.org/10.2307/3214683), *A simple proof for optimality of (s, S) policies in infinite-horizon inventory systems*; [Beyer & Sethi 1997](https://doi.org/10.1023/a:1022651322174), *Average Cost Optimality in Inventory Models with Markovian Demands*


