# Discrete Allocation

Area `PaperLib.Optimization.DiscreteAllocation` of DeepMind's PaperLib: 5 modules, 289 public theorems, 51 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `PairwiseSwap` | 58 | Pairwise 1:1 Swap Neighborhoods, Rank-2 Updates, and Descent Convergence |
| `PartitionAssignment` | 46 | Capacitated Partition Assignments, Binary Indicator Matrices, and Catch-All Hall Feasibility |
| `SeparableProximity` | 42 | Separable Unimodal and Strictly Convex Integer Proximity |
| `TabuSearch` | 63 | Deterministic Tabu Search and Aspiration Calculus |
| `WeightedError` | 80 | Site and Global L1 Allocation Error, WMAPE Bounds, and Epigraph Linearization |

### Pairwise 1:1 Swap Neighborhoods, Rank-2 Updates, and Descent Convergence

`PaperLib.Optimization.DiscreteAllocation.PairwiseSwap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DiscreteAllocation/PairwiseSwap.lean) · 58 public theorems · 13 definitions · 921 lines

Reusable local-search infrastructure for capacitated partition assignments over finite item sets `O`, target sets `J`, and attribute sets `I`:

1. **Pairwise `1:1` swap (`swapAssign`)**: transposition precomposition `σ ∘ Equiv.swap o₁ o₂` with involution, commutativity, self-cancellation, same-target fixpoint, and pointwise evaluation.
2. **Capacity preservation, eligibility, and rank-2 update**: target fiber-cardinality invariance (`card_filter_swapAssign_eq`), feasibility equivalence (`isAssignFeasible_swapAssign_iff`), two-site update of `assignInducedQty`, two-column `L¹` cancellation (`sum_abs_sub_assignInducedQty_swapAssign`), and global `L¹` lower bound.
3. **Swap local optimality and descent (`IsSwapLocalMinimum`, `swapStepFrom`, `swapStep`, `swapDescentLoop`)**: `IsMinOn`/`IsLocalMinimum` bridges, feasibility preservation, monotone descent, finite-chain termination, convergence in at most `(f '' {σ | Feas σ}).ncard` steps (`exists_swapDescentLoop_converged_of_finite`), and dual-bound / `L¹` sandwiches.
4. **Non-vacuity and separation witnesses on `Fin 4`**: explicit `Fin 4 × Fin 2` capacitated `L¹` instance with a strict swap local minimum of objective `8` separated from the global minimum of objective `0`, plus `swapDescentLoop` convergence on an improving instance.

**Main declarations**

- `Optimization.swapAssign`, `Optimization.swapAssign_def`, `Optimization.swapAssign_apply`, `Optimization.swapAssign_self`, `Optimization.swapAssign_comm`, `Optimization.swapAssign_swapAssign`, `Optimization.swapAssign_involutive`, `Optimization.swapAssign_apply_left`, `Optimization.swapAssign_apply_right`, `Optimization.swapAssign_apply_of_ne`, `Optimization.swapAssign_eq_self_of_eq`.
- `Optimization.card_filter_swapAssign_eq`, `Optimization.isAssignFeasible_swapAssign_iff`, `Optimization.assignInducedQty_swapAssign_apply_eq`, `Optimization.assignInducedQty_swapAssign_apply`, `Optimization.sum_abs_sub_assignInducedQty_swapAssign`, `Optimization.sum_abs_rowSum_sub_le_sum_abs_sub_assignInducedQty`.
- `Optimization.IsSwapLocalMinimum`, `Optimization.isSwapLocalMinimum_def`, `Optimization.isSwapLocalMinimum_iff`, `Optimization.isSwapLocalMinimum_of_isMinOn`, `Optimization.swapStepFrom`, `Optimization.swapStep`, `Optimization.swapDescentLoop`, `Optimization.swapDescentLoop_converges_of_ncard_le`, `Optimization.exists_swapDescentLoop_converged_of_finite`, `Optimization.swapDescentLoop_sandwich`, `Optimization.exists_swapDescentLoop_l1_sandwich`.
- `Optimization.isSwapLocalMinimum_swapWitnessLocal`, `Optimization.exists_strictSwapLocalMinimum_lt_global`, `Optimization.swapDescentLoop_swapWitnessInit_converges`, `Optimization.swapDescentLoop_swapWitnessInit_trapped`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.PairwiseSwap (Pairwise 1:1 Swap Neighborhoods, Rank-2 Updates, and Descent Convergence). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.PairwiseSwap (Pairwise 1:1 Swap Neighborhoods, Rank-2 Updates, and Descent Convergence). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.PairwiseSwap (Pairwise 1:1 Swap Neighborhoods, Rank-2 Updates, and Descent Convergence). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.PairwiseSwap (Pairwise 1:1 Swap Neighborhoods, Rank-2 Updates, and Descent Convergence). (13 declarations; Korte & Vygen 2012; Glover 1989)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Murota 2003](https://doi.org/10.1137/1.9780898718508), *Discrete Convex Analysis*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Glover 1989](https://doi.org/10.1287/ijoc.1.3.190), *Tabu Search—Part I*


### Capacitated Partition Assignments, Binary Indicator Matrices, and Catch-All Hall Feasibility

`PaperLib.Optimization.DiscreteAllocation.PartitionAssignment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DiscreteAllocation/PartitionAssignment.lean) · 46 public theorems · 7 definitions · 825 lines

Reusable foundations for discrete partition-assignment problems in which a finite set of items `O` is partitioned across targets `J` subject to item-target eligibility constraints, exact target capacities on non-free targets, and optional uncapacitated ("free" / catch-all) targets:

- **Assignment indicator matrices and binary equivalence**: `assignIndicator`, binary-matrix and row/column/grand-sum evaluations, injectivity, and unique recovery of an assignment function from any binary matrix with unit row sums (`existsUnique_assign_of_isBinaryMatrix_rowSum_eq_one`).
- **Feasibility predicates**: assignment-form `IsAssignFeasible`, matrix-form `IsAssignMatrixFeasible`, and exact equivalence between the two formulations (`isAssignMatrixFeasible_assignIndicator_iff`, `isAssignMatrixFeasible_iff_exists_assign`).
- **Induced aggregated weights and demand conservation**: `assignInducedQty`, `matrixInducedQty`, identification under `assignIndicator`, and row-sum / grand-sum conservation laws.
- **Finite attainment**: finiteness of feasible assignment sets and minimum attainment for both function-form (`exists_min_of_isAssignFeasible`) and matrix-form objectives (`exists_min_of_isAssignMatrixFeasible` via `PaperLib.UnitCommitment.exists_max_of_finite_binary`).
- **Exact three-target catch-all Hall feasibility and priority greedy constructor**: deterministic list-based `greedyCatchAllAssign` on `Fin 3` with catch-all target `2`, sufficiency under the three Hall capacity bounds (`greedyCatchAllAssign_feasible_of_bounds`), necessity (`bounds_of_isAssignFeasible_fin3`), and complete characterization (`exists_isAssignFeasible_fin3_iff`).

**Main declarations**

- `Optimization.assignIndicator`, `Optimization.isBinaryMatrix_assignIndicator`, `Optimization.rowSum_assignIndicator`, `Optimization.colSum_assignIndicator`, `Optimization.grandSum_assignIndicator`, `Optimization.existsUnique_assign_of_isBinaryMatrix_rowSum_eq_one`: assignment indicator matrices and unique assignment-matrix correspondence.
- `Optimization.IsAssignFeasible`, `Optimization.IsAssignMatrixFeasible`, `Optimization.isAssignMatrixFeasible_assignIndicator_iff`, `Optimization.isAssignMatrixFeasible_iff_exists_assign`, `Optimization.existsUnique_assign_of_isAssignMatrixFeasible`: capacitated assignment feasibility and binary matrix equivalence.
- `Optimization.assignInducedQty`, `Optimization.matrixInducedQty`, `Optimization.matrixInducedQty_assignIndicator`, `Optimization.rowSum_assignInducedQty`, `Optimization.rowSum_matrixInducedQty`, `Optimization.grandSum_assignInducedQty`, `Optimization.grandSum_matrixInducedQty`: induced aggregated quantities and demand conservation.
- `Optimization.finite_isAssignFeasible`, `Optimization.exists_min_of_isAssignFeasible`, `Optimization.exists_min_of_isAssignMatrixFeasible`: finiteness and attainment of optima.
- `Optimization.greedyCatchAllAssign`, `Optimization.greedyCatchAllAssign_feasible_of_bounds`, `Optimization.bounds_of_isAssignFeasible_fin3`, `Optimization.exists_isAssignFeasible_fin3_iff`, `Optimization.exists_isAssignMatrixFeasible_fin3_iff`: exact three-target catch-all Hall feasibility and priority greedy construction.
- `Optimization.naiveCatchAllAssign`, `Optimization.exists_greedyCatchAllAssign_feasible_fin_four`, `Optimization.exists_greedy_succeeds_naive_fails_fin_two`, `Optimization.not_exists_isAssignFeasible_fin_two_of_joint_deficit`: positive non-vacuity and negative sharpness witnesses on `Fin 3`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.PartitionAssignment (Capacitated Partition Assignments, Binary Indicator Matrices, and Catch-All Hall Feasibility). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.PartitionAssignment (Capacitated Partition Assignments, Binary Indicator Matrices, and Catch-All Hall Feasibility). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.PartitionAssignment (Capacitated Partition Assignments, Binary Indicator Matrices, and Catch-All Hall Feasibility). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.PartitionAssignment (Capacitated Partition Assignments, Binary Indicator Matrices, and Catch-All Hall Feasibility). (1 declaration; Korte & Vygen 2012; Glover 1989)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Murota 2003](https://doi.org/10.1137/1.9780898718508), *Discrete Convex Analysis*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Glover 1989](https://doi.org/10.1287/ijoc.1.3.190), *Tabu Search—Part I*


### Separable Unimodal and Strictly Convex Integer Proximity

`PaperLib.Optimization.DiscreteAllocation.SeparableProximity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DiscreteAllocation/SeparableProximity.lean) · 42 public theorems · 12 definitions · 813 lines

Integer-proximity and min-norm rounding results over finite index sets: $L^q$ ($q \ge 1$) and $L^\infty$ simplex rounding (`Optimization.simplexRound_isMinOn_lq`, `Optimization.simplexRound_isMinOn_linf`), separable unimodal and strictly convex proximity (`Optimization.not_exists_opposite_overshoot`, `Optimization.not_exists_opposite_overshoot_strictConvex`), $|\iota| - 1$ bounds, floor/ceiling rounding at $|\iota| = 2$, and `Fin 3`/`Fin 2` witnesses (`Optimization.cubicQuarticCounterObj`, `Optimization.unimodalFin2WitnessObj`).

**Public declarations** (extracted from source; the module docstring lists none)

`simplexIntegerSet`, `simplexIntegerSet_def`, `mem_simplexIntegerSet_iff`, `roundingDeficit`, `roundingDeficit_def`, `IsTopFractionalSubset`, `isTopFractionalSubset_def`, `isTopFractionalSubset_iff`, `simplexRound`, `simplexRound_def`, `simplexRound_apply`, `exists_isTopFractionalSubset`, `roundingDeficit_nonneg`, `roundingDeficit_le_card`, `sum_simplexRound_eq`, `simplexRound_mem_simplexIntegerSet`, `simplexRound_le_K`, `simplexRound_isMinOn_lq_of_sum_eq`, `simplexRound_isMinOn_lq`, `simplexRound_isMinOn_linf`, `continuousBoxSimplex`, `continuousBoxSimplex_def`, `mem_continuousBoxSimplex_iff`, `nonempty_continuousBoxSimplex`, `not_exists_opposite_overshoot`, `one_sided_rounding_bound`, `proximity_bound_of_two_le_card`, `exact_floor_ceil_of_card_eq_two`, `nonnegSimplex`, `nonnegSimplex_def`, `mem_nonnegSimplex_iff`, `nonnegIntegerSimplex`, `nonnegIntegerSimplex_def`, `mem_nonnegIntegerSimplex_iff`, `not_exists_opposite_overshoot_strictConvex`, `one_sided_rounding_bound_strictConvex`, `proximity_bound_strictConvex_of_two_le_card`, `exact_floor_ceil_strictConvex_of_card_eq_two`, `cubicQuarticCounterObj`, `cubicQuarticCounterObj_def` …

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.SeparableProximity (Separable Unimodal and Strictly Convex Integer Proximity). (15 declarations; Korte & Vygen 2012; Boyd & Vandenberghe 2004)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.SeparableProximity (Separable Unimodal and Strictly Convex Integer Proximity). (15 declarations; Korte & Vygen 2012; Boyd & Vandenberghe 2004)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.SeparableProximity (Separable Unimodal and Strictly Convex Integer Proximity). (12 declarations; Korte & Vygen 2012; Boyd & Vandenberghe 2004)

**Sources**: [Murota 2003](https://doi.org/10.1137/1.9780898718508), *Discrete Convex Analysis*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Deterministic Tabu Search and Aspiration Calculus

`PaperLib.Optimization.DiscreteAllocation.TabuSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DiscreteAllocation/TabuSearch.lean) · 63 public theorems · 12 definitions · 941 lines

Flags: 1 formalization caveat

Domain-agnostic mathematical infrastructure for deterministic Tabu Search with finite move tenures and aspiration-criterion overrides on an arbitrary state space `X : Type*`, move type `M : Type*`, feasibility predicate `Feas : X → Prop`, and linearly ordered objective codomain `α : Type*`:

1. **Search state (`TabuState`, `TabuState.init`)**: bundles the current iterate `current`, incumbent `best`, and move-tenure map `tenure : M → ℕ`, with initial state `TabuState.init`.
2. **Tenure updates and admissibility (`updateTenure`, `IsTabuMove`, `IsAdmissibleMove`)**: sets the chosen move's tenure to `T` and decrements all other moves by `1` (clamped at `0`), declaring a move admissible when it preserves `Feas` and is either non-tabu or satisfies the aspiration criterion `f (applyMove m st.current) < f st.best`.
3. **Deterministic move selection and iteration (`selectBestAdmissible`, `tabuStep`, `tabuLoop`, `tabuRun`)**: structural list recursion selecting the first-occurring minimum-`f` admissible move, step transitions updating `best` via `acceptIfBetter`, multi-step iteration, and runner returning the final incumbent.
4. **Invariants, dual-bound sandwich, and gap monotonicity**: feasibility and incumbent-ordering preservation (`tabuStep_preserves`, `tabuLoop_preserves`, `tabuRun_preserves`), antitone incumbent objective (`tabuStep_best_le`, `tabuLoop_best_antitone`, `tabuRun_best_le_init`), dual-bound sandwich (`tabuRun_sandwich`), `optimalityGap` monotonicity (`optimalityGap_tabuRun_le`), tabu marking (`tabuStep_chosen_isTabu`), and aspiration-driven incumbent improvement (`tabuStep_aspiration_improves_best`).
5. **Non-vacuity and separation witnesses on `Fin 3`**: a 3-state witness where `0` is a strict local minimum for all moves so pure strict-improvement descent (`vndLoop`) stays at `0`, while `tabuRun` with `T = 1` worsens `0 → 1`, forbids `1 → 0` via tabu tenure, and reaches the global minimum `2`; plus a reachable aspiration-criterion trigger witness.

**Main declarations**

- `Optimization.TabuState`, `Optimization.TabuState.init`, `Optimization.TabuState.init_current`, `Optimization.TabuState.init_best`, `Optimization.TabuState.init_tenure`.
- `Optimization.updateTenure`, `Optimization.updateTenure_def`, `Optimization.updateTenure_self`, `Optimization.updateTenure_ne`, `Optimization.updateTenure_le`, `Optimization.updateTenure_le_of_ne`, `Optimization.updateTenure_le_of_le`.
- `Optimization.IsTabuMove`, `Optimization.isTabuMove_def`, `Optimization.isTabuMove_iff`, `Optimization.IsAdmissibleMove`, `Optimization.isAdmissibleMove_def`, `Optimization.isAdmissibleMove_iff`.
- `Optimization.selectBestAdmissible`, `Optimization.selectBestAdmissible_eq_none_iff`, `Optimization.selectBestAdmissible_eq_some_iff`, `Optimization.tabuStep`, `Optimization.tabuLoop`, `Optimization.tabuRun`.
- `Optimization.tabuStep_preserves`, `Optimization.tabuStep_best_le`, `Optimization.tabuStep_chosen_isTabu`, `Optimization.tabuStep_aspiration_improves_best`, `Optimization.not_isAdmissibleMove_next_of_involutive`, `Optimization.tabuLoop_preserves`, `Optimization.tabuLoop_best_antitone`, `Optimization.tabuRun_preserves`, `Optimization.tabuRun_best_le_init`, `Optimization.tabuRun_sandwich`, `Optimization.optimalityGap_tabuRun_le`.
- `Optimization.tabuWitnessApply`, `Optimization.vndLoop_tabuWitness_zero`, `Optimization.tabuRun_tabuWitness_two`, `Optimization.exists_tabuRun_escapes_strict_localMin`, `Optimization.tabuAspirationApply`, `Optimization.exists_tabuSearch_aspiration_trigger`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.TabuSearch (Deterministic Tabu Search and Aspiration Calculus). (15 declarations; Glover 1989; Glover 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.TabuSearch (Deterministic Tabu Search and Aspiration Calculus). (15 declarations; Glover 1989; Glover 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.TabuSearch (Deterministic Tabu Search and Aspiration Calculus). (15 declarations; Glover 1989; Glover 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.TabuSearch (Deterministic Tabu Search and Aspiration Calculus). (15 declarations; Glover 1989; Glover 1990)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.TabuSearch (Deterministic Tabu Search and Aspiration Calculus). (3 declarations; Glover 1989; Glover 1990)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Glover 1989](https://doi.org/10.1287/ijoc.1.3.190), *Tabu Search—Part I*; [Glover 1990](https://doi.org/10.1287/ijoc.2.1.4), *Tabu Search—Part II*


### Site and Global L1 Allocation Error, WMAPE Bounds, and Epigraph Linearization

`PaperLib.Optimization.DiscreteAllocation.WeightedError` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DiscreteAllocation/WeightedError.lean) · 80 public theorems · 7 definitions · 860 lines

Flags: 2 formalization caveats

Reusable matrix-error and forecast-accuracy infrastructure for discrete-allocation and multi-period planning problems over finite index sets `I` (items/recipes) and `J` (sites/facilities). Using `PaperLib.UnitCommitment.rowSum` and `PaperLib.UnitCommitment.grandSum` from `PaperLib.Optimization.IntegerProgramming.UnitCommitment.MatrixSum`, this module formalizes site-level and global L1 discrepancies, Weighted Mean Absolute Percentage Error (WMAPE), the exact equality and strict-gap characterization between global and site WMAPE, multi-period proxy telescoping bounds, and the standard mixed-integer linear programming (MILP) epigraph linearization of the site L1 discrepancy.

**Main declarations**

- **Site and global L1 allocation discrepancies**: `Optimization.siteL1Diff`, `Optimization.globalL1Diff`, metric-like properties (`siteL1Diff_nonneg`, `siteL1Diff_self`, `siteL1Diff_symm`, `siteL1Diff_triangle`, `siteL1Diff_eq_zero_iff`, `globalL1Diff_nonneg`, `globalL1Diff_self`, `globalL1Diff_symm`, `globalL1Diff_triangle`, `globalL1Diff_eq_zero_iff`), the row-wise aggregation bound `Optimization.globalL1Diff_le_siteL1Diff`, the exact same-sign equality characterization `Optimization.globalL1Diff_eq_siteL1Diff_iff`, and the strict gap criterion `Optimization.globalL1Diff_lt_siteL1Diff_of_opposite_sign`.
- **WMAPE metrics and guarded comparison**: `Optimization.wmapeVec`, `Optimization.wmapeSite`, `Optimization.wmapeGlobal`, `Optimization.wmapeGlobal_eq_globalL1Diff_div`, `Optimization.wmapeSite_nonneg`, `Optimization.wmapeGlobal_nonneg`, `Optimization.wmapeGlobal_le_wmapeSite`, `Optimization.wmapeGlobal_eq_wmapeSite_iff`, `Optimization.wmapeGlobal_lt_wmapeSite_of_opposite_sign`, `Optimization.wmapeSite_eq_zero_iff`, `Optimization.wmapeGlobal_eq_zero_iff`, and positive-scale invariance (`wmapeSite_smul_pos`, `wmapeGlobal_smul_pos`).
- **Multi-period proxy telescoping**: `Optimization.siteL1Diff_telescope`, `Optimization.globalL1Diff_telescope`, `Optimization.wmapeSite_telescope_of_const_grandSum`, `Optimization.wmapeGlobal_telescope_of_const_grandSum`, and cumulative area-under-the-curve bounds (`sum_wmapeSite_le_weighted_consecutive_of_const_grandSum`).
- **L1 epigraph linearization**: `Optimization.IsSiteDiffEpigraph`, `Optimization.isSiteDiffEpigraph_iff_abs_le`, `Optimization.siteL1Diff_le_grandSum_of_isSiteDiffEpigraph`, `Optimization.isSiteDiffEpigraph_abs`, `Optimization.grandSum_abs_sub_eq_siteL1Diff`, `Optimization.siteL1Diff_eq_grandSum_iff_of_isSiteDiffEpigraph`, `Optimization.isLeast_grandSum_isSiteDiffEpigraph`, `Optimization.isGLB_grandSum_isSiteDiffEpigraph`, and `Optimization.convex_isSiteDiffEpigraph`.
- **Non-vacuity and sharpness witnesses on `Fin 2 × Fin 2`**: `Optimization.exists_fin2_wmapeGlobal_lt_wmapeSite`, `Optimization.exists_fin2_wmapeGlobal_eq_wmapeSite`, `Optimization.exists_fin2_wmapeSite_lt_wmapeGlobal_of_grandSum_neg`, `Optimization.exists_fin2_grandSum_zero_opposite_sign`, `Optimization.exists_fin2_epigraph_tight_and_strict`, and `Optimization.exists_fin2_telescope_strict`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.WeightedError (Site and Global L1 Allocation Error, WMAPE Bounds, and Epigraph Linearization). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.WeightedError (Site and Global L1 Allocation Error, WMAPE Bounds, and Epigraph Linearization). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.WeightedError (Site and Global L1 Allocation Error, WMAPE Bounds, and Epigraph Linearization). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.WeightedError (Site and Global L1 Allocation Error, WMAPE Bounds, and Epigraph Linearization). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.WeightedError (Site and Global L1 Allocation Error, WMAPE Bounds, and Epigraph Linearization). (15 declarations; Korte & Vygen 2012; Glover 1989)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in DiscreteAllocation.WeightedError (Site and Global L1 Allocation Error, WMAPE Bounds, and Epigraph Linearization). (5 declarations; Korte & Vygen 2012; Glover 1989)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Murota 2003](https://doi.org/10.1137/1.9780898718508), *Discrete Convex Analysis*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Glover 1989](https://doi.org/10.1287/ijoc.1.3.190), *Tabu Search—Part I*


