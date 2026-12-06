# Submodularity Ratio

Area `PaperLib.Optimization.SubmodularityRatio` of DeepMind's PaperLib: 15 modules, 525 public theorems, 101 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdditiveWeakSubmodularity` | 31 | Additive Weak Submodularity and Partition-Matroid Greedy Approximation |
| `Basic` | 17 | Submodularity Ratio of Set Functions |
| `BatchGreedy` | 50 | Supermodularity Ratio and Batch Greedy Maximization |
| `Closure` | 25 | Global Submodularity Ratio Predicate and Closure Laws |
| `Constrained` | 71 | Family-Constrained Monotonicity, Submodularity, and Greedy Maximization |
| `Curvature` | 19 | Total and Restricted Curvature of Submodular Set Functions |
| `CurvatureBounds` | 54 | Curvature-Based Approximation Guarantees for Greedy Submodular Maximization |
| `CurvatureGreedy` | 13 | Curvature-Greedy Set Maximization (Conforti–Cornuéjols) |
| `ExtendedGreedy` | 28 | Extended Greedy Curvature Bounds for Submodular Maximization |
| `GeneralizedCurvature` | 39 | Set-Function Curvature and Approximate-Submodularity Ratios |
| `Greedy` | 22 | Candidate-Pool Greedy and Noisy-Surrogate Maximization under Submodularity Ratio |
| `Resilient` | 47 | Oblivious and Two-Stage Resilient Greedy Set Maximization |
| `WeakSubmodular` | 39 | Weak DR-Submodularity and Two-Sided Weak Submodularity Ratios |
| `WeakSubmodularity` | 19 | Weak-Submodularity Constant and Greedy Approximation Guarantees |
| `WeightedGreedy` | 51 | Weighted Greedy Set Cover and Knapsack Maximization under Submodularity Ratio |

### Additive Weak Submodularity and Partition-Matroid Greedy Approximation

`PaperLib.Optimization.SubmodularityRatio.AdditiveWeakSubmodularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/AdditiveWeakSubmodularity.lean) · 31 public theorems · 12 definitions · 1,410 lines

Flags: 2 formalization caveats

Foundational theory of additively weakly submodular set functions `f : Finset E → ℝ`, their cardinality-bounded and set-difference weak-submodularity constants, and approximation guarantees for partition-matroid and cardinality-constrained greedy maximization:

1. **Additive weak submodularity and weak-submodularity constants**: `IsMonotoneSetFn`, `IsAdditiveWeakSubmodular`, `IsBoundedWeakSubmodular`, `boundedWeakSubmodularityConst`, `weakSubmodularityConst`, and `sdiffWeakSubmodularityConst`, together with budget monotonicity and comparison inequalities.
2. **Telescoping and partition-matroid / cardinality greedy engines**: `sub_le_sum_marginalReturn_add_card_mul`, `feasiblePartitionPool`, `IsPartitionGreedyTrajectory`, `canonicalPartitionGreedyStep`, `canonicalPartitionGreedySeq`, `greedy_partitionMatroid_approx_sdiff`, `greedy_partitionMatroid_approx`, `greedy_partitionMatroid_approx_of_superadditive`, `canonicalPartitionGreedySeq_approx_of_superadditive`, `greedy_cardinality_approx_of_step_dom`, and `greedy_cardinality_approx_of_superadditive`.
3. **Separation witness**: `exists_nontrivial_additiveWeakSubmodular_not_isSubmodular` exhibiting a monotone set function on `Fin 2` with `f ∅ = 0` and weak-submodularity constant `2` that is not submodular.

**Main declarations**

- `IsMonotoneSetFn`, `IsAdditiveWeakSubmodular`, `IsBoundedWeakSubmodular`, `boundedWeakSubmodularityConst`, `weakSubmodularityConst`, `sdiffWeakSubmodularityConst`.
- `sub_le_sum_marginalReturn_add_card_mul`, `feasiblePartitionPool`, `IsPartitionGreedyTrajectory`, `canonicalPartitionGreedyStep`, `canonicalPartitionGreedySeq`, `exists_isPartitionGreedyTrajectory_canonical`.
- `greedy_partitionMatroid_approx_sdiff`, `greedy_partitionMatroid_approx`, `greedy_partitionMatroid_approx_of_superadditive`, `canonicalPartitionGreedySeq_approx_of_superadditive`, `greedy_cardinality_approx_of_step_dom`, `greedy_cardinality_approx_of_superadditive`.
- `exists_nontrivial_additiveWeakSubmodular_not_isSubmodular`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.AdditiveWeakSubmodularity (Additive Weak Submodularity and Partition-Matroid Greedy Approximation). (15 declarations; Fisher, Nemhauser & Wolsey 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Nemhauser, Wolsey & Fisher 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.AdditiveWeakSubmodularity (Additive Weak Submodularity and Partition-Matroid Greedy Approximation). (15 declarations; Fisher, Nemhauser & Wolsey 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Nemhauser, Wolsey & Fisher 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.AdditiveWeakSubmodularity (Additive Weak Submodularity and Partition-Matroid Greedy Approximation). (1 declaration; Fisher, Nemhauser & Wolsey 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Nemhauser, Wolsey & Fisher 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Murota 2003](https://doi.org/10.1137/1.9780898718508), *Discrete Convex Analysis*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Summers & Kamgarpour 2019](https://doi.org/10.23919/ecc.2019.8795800), *Performance guarantees for greedy maximization of non-submodular controllability metrics*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Submodularity Ratio of Set Functions

`PaperLib.Optimization.SubmodularityRatio.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/Basic.lean) · 17 public theorems · 2 definitions · 343 lines

Flags: 1 formalization caveat

Foundational theory of the submodularity ratio $\gamma_{U, k}(f)$ of a real-valued set function `f : Finset E → ℝ`, its multiplicative contraction inequality, range and antitonicity laws, and exact equivalence with submodularity for monotone set functions:

1. **Active pairs and submodularity ratio (`activeSubmodularPairs`, `submodularityRatio`)**: defined over disjoint pairs `(L, S)` with `L ⊆ U`, `S.card ≤ k`, `Disjoint L S`, and `contractSetFn f L S ≠ 0` (defaulting to `1` when no active pair exists).
2. **Multiplicative and monotonicity laws**: `Monotone.submodularityRatio_mul_contractSetFn_le`, `0 ≤ submodularityRatio f U k ≤ 1` for `1 ≤ k`, antitonicity in `U` and `k`, and exact characterization `isSubmodular_iff_one_le_submodularityRatio` for monotone set functions, paired with a `[Nontrivial]` fractional witness `submodularityRatio = 1 / 2` on `Fin 2`.

**Main declarations**

- `activeSubmodularPairs`, `submodularityRatio`: active disjoint `(L, S)` pairs and the submodularity ratio $\gamma_{U, k}(f)$.
- `Monotone.submodularityRatio_mul_contractSetFn_le`, `Monotone.submodularityRatio_nonneg`, `submodularityRatio_le_one`, `submodularityRatio_anti_set`, `submodularityRatio_anti_card`.
- `TauCeti.IsSubmodular.one_le_submodularityRatio_of_monotone`, `isSubmodular_iff_one_le_submodularityRatio_two`, `isSubmodular_iff_one_le_submodularityRatio`.
- `exists_nontrivial_monotone_submodularityRatio_eq_half`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Basic (Submodularity Ratio of Set Functions). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Basic (Submodularity Ratio of Set Functions). (2 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*


### Supermodularity Ratio and Batch Greedy Maximization

`PaperLib.Optimization.SubmodularityRatio.BatchGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/BatchGreedy.lean) · 50 public theorems · 6 definitions · 761 lines

Flags: 1 formalization caveat

This module develops the theory of the supermodularity ratio $\eta_{U, q}(f)$ of a real-valued set function `f : Finset E → ℝ` and batch greedy subset maximization under standard Lean axioms (Jagalur-Mohan and Marzouk, 2021): supermodular active pairs (`Optimization.activeSupermodularPairs`), supermodularity ratio (`Optimization.supermodularityRatio`), multiplicative lower bound, `[0, 1]` range, antitonicity, supermodularity equivalence (`Optimization.isSubmodular_neg_iff_one_le_supermodularityRatio`), a nontrivial fractional witness, batch greedy trajectories (`Optimization.batchGreedyBatch`, `Optimization.batchGreedyStep`, `Optimization.batchGreedySeq`, `Optimization.batchGreedySet`), and product approximation bounds (`Optimization.batch_greedy_approx`, `Optimization.batch_greedy_approx_of_sum_eq`, `Optimization.batch_greedy_approx_sup'`, `Optimization.batch_greedy_approx_sup'_of_sum_eq`).

**Main declarations**

- `Optimization.activeSupermodularPairs`, `Optimization.supermodularityRatio`, `Optimization.supermodularityRatio_le_one`, `Optimization.supermodularityRatio_mul_sum_marginalReturn_le`, `Optimization.supermodularityRatio_nonneg`, `Optimization.supermodularityRatio_anti_set`, `Optimization.supermodularityRatio_anti_card`.
- `Optimization.one_le_supermodularityRatio_of_isSubmodular_neg`, `Optimization.isSubmodular_neg_iff_one_le_supermodularityRatio_two`, `Optimization.isSubmodular_neg_iff_one_le_supermodularityRatio`, `Optimization.exists_nontrivial_monotone_supermodularityRatio_eq_half`.
- `Optimization.batch_greedy_defect_le_prod`, `Optimization.batchGreedyBatch`, `Optimization.batchGreedyStep`, `Optimization.batchGreedySeq`, `Optimization.batchGreedySet`, `Optimization.card_batchGreedySet`, `Optimization.card_batchGreedySet_eq_of_sum_eq`.
- `Optimization.div_mul_sum_marginalReturn_le_batchGreedyBatch`, `Optimization.batch_greedy_approx`, `Optimization.batch_greedy_approx_of_sum_eq`, `Optimization.batch_greedy_approx_sup'`, `Optimization.batch_greedy_approx_sup'_of_sum_eq`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.BatchGreedy (Supermodularity Ratio and Batch Greedy Maximization). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.BatchGreedy (Supermodularity Ratio and Batch Greedy Maximization). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.BatchGreedy (Supermodularity Ratio and Batch Greedy Maximization). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.BatchGreedy (Supermodularity Ratio and Batch Greedy Maximization). (5 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*


### Global Submodularity Ratio Predicate and Closure Laws

`PaperLib.Optimization.SubmodularityRatio.Closure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/Closure.lean) · 25 public theorems · 1 definitions · 536 lines

Global multiplicative submodularity-ratio predicate `HasSubmodularityRatio f γ`, bridges to the parameterized submodularity ratio `submodularityRatio f U k` and `TauCeti.IsSubmodular`, closure operations under shifts, nonnegative scaling, finite sums, and upper truncation `min (f ·) c`, together with the quadratic cardinality example and concrete `Fin 2` sharpness counterexamples:

1. **Global submodularity-ratio predicate (`Optimization.HasSubmodularityRatio`)**: `γ * contractSetFn f L S ≤ ∑ x ∈ S, marginalReturn f x L` for all disjoint `L, S : Finset E`, with `Optimization.hasSubmodularityRatio_def`, `Optimization.hasSubmodularityRatio_iff`, and `Optimization.HasSubmodularityRatio.apply`.
2. **Bridges and parameter bounds**: `Monotone.hasSubmodularityRatio_submodularityRatio`, `Monotone.le_submodularityRatio_of_hasSubmodularityRatio`, `TauCeti.IsSubmodular.hasSubmodularityRatio_one`, `Monotone.hasSubmodularityRatio_zero`, `Optimization.HasSubmodularityRatio.mono_param`, `Optimization.HasSubmodularityRatio.le_one_of_exists`, `Optimization.HasSubmodularityRatio.nonneg_of_maximal`, and `Monotone.le_submodularityRatio_of_hasSubmodularityRatio_of_exists`.
3. **Closure laws**: `Optimization.HasSubmodularityRatio.sub_const`, `Optimization.HasSubmodularityRatio.add_const`, `Optimization.HasSubmodularityRatio.smul_nonneg`, `Optimization.HasSubmodularityRatio.add`, `Optimization.HasSubmodularityRatio.sum`, `Monotone.min_const`, `Optimization.HasSubmodularityRatio.min_const`, and `TauCeti.IsSubmodular.min_const`.
4. **Examples and sharpness counterexamples (`Fin 2`)**: `Optimization.cardSq_hasSubmodularityRatio`, `Optimization.exists_monotone_hasSubmodularityRatio_neg`, `Optimization.exists_hasSubmodularityRatio_gt_one_not_le_submodularityRatio`, `Optimization.exists_not_hasSubmodularityRatio_add_of_not`, `Optimization.exists_not_hasSubmodularityRatio_smul_neg`, and `Optimization.exists_not_hasSubmodularityRatio_min_const_of_not_monotone`.

**Main declarations**

- `Optimization.HasSubmodularityRatio`, `Optimization.hasSubmodularityRatio_def`, `Optimization.hasSubmodularityRatio_iff`, `Optimization.HasSubmodularityRatio.apply`.
- `Monotone.hasSubmodularityRatio_submodularityRatio`, `Monotone.le_submodularityRatio_of_hasSubmodularityRatio`, `TauCeti.IsSubmodular.hasSubmodularityRatio_one`, `Monotone.hasSubmodularityRatio_zero`, `Optimization.HasSubmodularityRatio.mono_param`, `Optimization.HasSubmodularityRatio.le_one_of_exists`, `Optimization.HasSubmodularityRatio.nonneg_of_maximal`, `Monotone.le_submodularityRatio_of_hasSubmodularityRatio_of_exists`.
- `Optimization.HasSubmodularityRatio.sub_const`, `Optimization.HasSubmodularityRatio.add_const`, `Optimization.HasSubmodularityRatio.smul_nonneg`, `Optimization.HasSubmodularityRatio.add`, `Optimization.HasSubmodularityRatio.sum`, `Monotone.min_const`, `Optimization.HasSubmodularityRatio.min_const`, `TauCeti.IsSubmodular.min_const`.
- `Optimization.cardSq_hasSubmodularityRatio`, `Optimization.exists_monotone_hasSubmodularityRatio_neg`, `Optimization.exists_hasSubmodularityRatio_gt_one_not_le_submodularityRatio`, `Optimization.exists_not_hasSubmodularityRatio_add_of_not`, `Optimization.exists_not_hasSubmodularityRatio_smul_neg`, `Optimization.exists_not_hasSubmodularityRatio_min_const_of_not_monotone`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Closure (Global Submodularity Ratio Predicate and Closure Laws). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Closure (Global Submodularity Ratio Predicate and Closure Laws). (10 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*


### Family-Constrained Monotonicity, Submodularity, and Greedy Maximization

`PaperLib.Optimization.SubmodularityRatio.Constrained` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/Constrained.lean) · 71 public theorems · 8 definitions · 1,407 lines

Theory of set functions that are monotone or submodular only over a restricted set family `ℱ : Set (Finset E)`, together with the family-constrained greedy algorithm and its $(1 - (1 - 1/p)^p)$ and $(1 - e^{-1})$ cardinality-constrained approximation guarantees:

1. **Family-restricted monotonicity (`IsMonotoneOver`)**: `isMonotoneOver_def`, `isMonotoneOver_iff`, `IsMonotoneOver.apply`, `IsMonotoneOver.mono`, `isMonotoneOver_univ_iff`, single-element insert characterization `isMonotoneOver_iff_insert` on lower sets, and closure under addition, nonnegative scalar multiplication, and finite sums.
2. **Family-restricted submodularity (`IsSubmodularOver`)**: diminishing marginal returns restricted to `insert i T ∈ ℱ`, pairwise insert characterization `isSubmodularOver_iff_pair` and `isSubmodularOver_iff_pair_sub` on lower sets, equivalence with `TauCeti.IsSubmodular` on `Set.univ` (`isSubmodularOver_univ_iff`), closure under sums and nonnegative scaling, and the disjoint increment bound `IsSubmodularOver.sub_le_sum_marginalReturn`.
3. **Constrained greedy trajectories and guarantees**: feasible candidates `greedyCandidates`, functional step/sequence/output operators (`greedyFamilyStep`, `greedyFamilySeq`, `greedyFamilyOut`), relational any-tie-breaking trajectory predicates `IsGreedyFamilyStep` and `IsGreedyFamilyRun`, exact cardinality `IsGreedyFamilyRun.card_eq_min`, and the cardinality- constrained approximation theorems `IsGreedyFamilyRun.approx_of_step_contract` and `IsGreedyFamilyRun.approx_of_isSubmodularOver` (specialized to `greedyFamilyOut`), alongside concrete `Fin 3` witnesses for local submodularity, greedy execution, tight `3 / 4` ratio, and sharpness of `2 * p`-bounded monotonicity.

**Main declarations**

- `IsMonotoneOver`, `isMonotoneOver_univ_iff`, `isMonotoneOver_iff_insert`, `IsMonotoneOver.add`, `IsMonotoneOver.smul`, `IsMonotoneOver.sum`.
- `IsSubmodularOver`, `isSubmodularOver_iff_pair`, `isSubmodularOver_iff_pair_sub`, `isSubmodularOver_univ_iff`, `IsSubmodularOver.add`, `IsSubmodularOver.smul`, `IsSubmodularOver.sum`, `IsSubmodularOver.sub_le_sum_marginalReturn`.
- `greedyCandidates`, `greedyFamilyStep`, `greedyFamilySeq`, `greedyFamilyOut`, `IsGreedyFamilyStep`, `IsGreedyFamilyRun`, `greedyFamilyOut_isGreedyFamilyRun`, `IsGreedyFamilyRun.card_eq_min`.
- `IsGreedyFamilyRun.approx_of_step_contract`, `greedyFamilyOut_approx_of_step_contract`, `IsGreedyFamilyRun.approx_of_isSubmodularOver`, `greedyFamilyOut_approx_of_isSubmodularOver`, `IsGreedyFamilyRun.approx_of_isSubmodularOver_of_nonneg`, `greedyFamilyOut_approx_of_isSubmodularOver_of_nonneg`.
- `exists_isSubmodularOver_not_isSubmodular_fin_three`, `exists_greedyFamilyOut_fin_three`, `exists_isGreedyFamilyRun_tight_fin_three`, `exists_isMonotoneOver_card_le_not_approx_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Constrained (Family-Constrained Monotonicity, Submodularity, and Greedy Maximization). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Călinescu, Chekuri, Pál & Vondrák 2007)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Constrained (Family-Constrained Monotonicity, Submodularity, and Greedy Maximization). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Călinescu, Chekuri, Pál & Vondrák 2007)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Constrained (Family-Constrained Monotonicity, Submodularity, and Greedy Maximization). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Călinescu, Chekuri, Pál & Vondrák 2007)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Constrained (Family-Constrained Monotonicity, Submodularity, and Greedy Maximization). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Călinescu, Chekuri, Pál & Vondrák 2007)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Constrained (Family-Constrained Monotonicity, Submodularity, and Greedy Maximization). (11 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Călinescu, Chekuri, Pál & Vondrák 2007)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Călinescu, Chekuri, Pál & Vondrák 2007](https://openalex.org/W2621717961), *Maximizing a Submodular Set Function subject to a Matroid Constraint*


### Total and Restricted Curvature of Submodular Set Functions

`PaperLib.Optimization.SubmodularityRatio.Curvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/Curvature.lean) · 19 public theorems · 5 definitions · 416 lines

Flags: 3 formalization caveats

Foundational theory of the total curvature $\kappa_f$ (Conforti--Cornu\'ejols 1984) and the cardinality-restricted curvature $\kappa_k(f)$ (Iyer--Jegelka--Bilmes 2013) of a real-valued set function `f : Finset E → ℝ` on a finite ground type `E`:

1. **Maximum singleton value (`Optimization.maxSingleton`)**: $\max_{e \in E} f(\{e\})$, defaulting to `0` when `E` is empty.
2. **Total curvature (`Optimization.totalCurvature`)**: $\kappa_f = 1 - \min_{e \in E : f(\{e\}) > 0} \frac{\Delta_f(e \mid E \setminus \{e\})}{f(\{e\})}$, defaulting to `0` when no singleton has strictly positive value.
3. **Restricted curvature (`Optimization.restrictedCurvature`)**: $\kappa_k(f) = 1 - \min_{|A| < k,\, e \notin A : f(\{e\}) > 0} \frac{\Delta_f(e \mid A)}{f(\{e\})}$, defaulting to `0` when no active `(A, e)` pair exists.
4. **Range, comparison, marginal-gain, and modular-vanishing theorems**: `0 ≤ κ_k(f) ≤ κ_f ≤ 1` for normalized monotone submodular functions (`IsPolymatroidFn f`), monotonicity of `κ_k(f)` in `k`, lower bounds `(1 - κ_f) f({e}) ≤ Δ_f(e | A)` and `(1 - κ_k(f)) f({e}) ≤ Δ_f(e | A)` for `|A| < k`, and vanishing curvature for modular functions.

**Main declarations**

- `Optimization.maxSingleton`: maximum singleton value $\max_{e \in E} f(\{e\})$.
- `Optimization.totalCurvature`: total curvature $\kappa_f$.
- `Optimization.restrictedCurvature`: cardinality-restricted curvature $\kappa_k(f)$.
- `Optimization.totalCurvature_nonneg`, `Optimization.totalCurvature_le_one`, `Optimization.one_sub_totalCurvature_mul_le_marginalReturn`.
- `Optimization.restrictedCurvature_zero`, `Optimization.restrictedCurvature_nonneg`, `Optimization.restrictedCurvature_le_one`, `Optimization.restrictedCurvature_le_totalCurvature`, `Optimization.restrictedCurvature_mono`, `Optimization.one_sub_restrictedCurvature_mul_le_marginalReturn`.
- `Optimization.totalCurvature_finsetSum_eq_zero`, `Optimization.exists_nontrivial_polymatroid_curvature_eq_half`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Curvature (Total and Restricted Curvature of Submodular Set Functions). (15 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Curvature (Total and Restricted Curvature of Submodular Set Functions). (4 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Iyer, Jegelka & Bilmes 2013](https://doi.org/10.48550/arxiv.1311.2110), *Curvature and Optimal Algorithms for Learning and Minimizing Submodular Functions*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Curvature-Based Approximation Guarantees for Greedy Submodular Maximization

`PaperLib.Optimization.SubmodularityRatio.CurvatureBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/CurvatureBounds.lean) · 54 public theorems · 10 definitions · 1,468 lines

Flags: 3 formalization caveats

Curvature-refined cardinality-constrained greedy approximation bounds for monotone submodular set functions on finite ground sets, proved under standard Lean axioms:

1. **Subset total curvature (`Optimization.totalCurvatureOn`)**: Conforti--Cornu\'ejols total curvature on `U : Finset E`, agreeing with `Optimization.totalCurvature` on `Finset.univ`.
2. **Conforti--Cornu\'ejols total curvature bound (`Optimization.totalCurvatureBound`)**: $\frac{1}{\alpha}(1 - (1 - \alpha / N)^N)$, geometric-sum expansion, antitonicity on `[0, N]`, and `Optimization.IsGreedyFamilyRun.approx_of_curvature_le`, specialized to `totalCurvatureOn`, `totalCurvature`, and `restrictedCurvature f (2 * p)`.
3. **Greedy curvature (`Optimization.greedyCurvature`, `Optimization.greedyCurvatureBound`)**: trajectory-dependent greedy curvature $\alpha_G$, linear bound $1 - \alpha(1 - 1/N)$, hierarchy `greedyCurvature ≤ totalCurvatureOn ≤ totalCurvature`, and `Optimization.greedyCurvature_approx`.
4. **Elemental curvature (`Optimization.elementalCurvature`, `Optimization.elementalCurvatureBound`)**: Wang--Moran--Wang--Pan elemental curvature $\alpha_E$ and its greedy bound $1 - (\sum_{r=1}^{N-1} \alpha^r / \sum_{r=0}^{N-1} \alpha^r)^N$.
5. **Sharpness and sanity witnesses**: `Optimization.exists_polymatroid_restrictedCurvature_not_approx`, modular vanishing, and a `Fin 2` witness.

**Public declarations** (extracted from source; the module docstring lists none)

`totalCurvatureOn`, `totalCurvatureOn_def`, `totalCurvatureOn_univ`, `totalCurvatureOn_empty`, `totalCurvatureOn_nonneg`, `totalCurvatureOn_le_one`, `totalCurvatureOn_le_totalCurvature`, `one_sub_totalCurvatureOn_mul_le_marginalReturn`, `totalCurvatureOn_finsetSum_eq_zero`, `totalCurvatureBound`, `totalCurvatureBound_def`, `totalCurvatureBound_zero`, `totalCurvatureBound_one_nat`, `totalCurvatureBound_one`, `totalCurvatureBound_eq_sum`, `totalCurvatureBound_antitoneOn`, `totalCurvatureBound_nonneg`, `totalCurvatureBound_le_one`, `fundamentalBound_le_totalCurvatureBound`, `fundamentalBound_anti`, `IsGreedyFamilyRun.approx_of_curvature_le`, `totalCurvatureOn_approx`, `totalCurvature_approx`, `restrictedCurvature_approx`, `greedyCurvature`, `greedyCurvature_def`, `greedyCurvature_zero`, `greedyCurvatureBound`, `greedyCurvatureBound_def`, `greedyCurvatureBound_zero`, `greedyCurvatureBound_one_nat`, `greedyCurvatureBound_one`, `greedyCurvatureBound_antitone`, `greedyCurvature_nonneg`, `greedyCurvature_le_one`, `greedyCurvature_le_totalCurvatureOn`, `greedyCurvature_le_totalCurvature`, `one_sub_greedyCurvature_mul_le_marginalReturn`, `greedyCurvatureBound_le_totalCurvatureBound`, `greedyCurvature_approx` …

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.CurvatureBounds (Curvature-Based Approximation Guarantees for Greedy Submodular Maximization). (15 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.CurvatureBounds (Curvature-Based Approximation Guarantees for Greedy Submodular Maximization). (15 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.CurvatureBounds (Curvature-Based Approximation Guarantees for Greedy Submodular Maximization). (15 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.CurvatureBounds (Curvature-Based Approximation Guarantees for Greedy Submodular Maximization). (9 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Iyer, Jegelka & Bilmes 2013](https://doi.org/10.48550/arxiv.1311.2110), *Curvature and Optimal Algorithms for Learning and Minimizing Submodular Functions*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Curvature-Greedy Set Maximization (Conforti–Cornuéjols)

`PaperLib.Optimization.SubmodularityRatio.CurvatureGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/CurvatureGreedy.lean) · 13 public theorems · 4 definitions · 1,280 lines

Curvature-dependent approximation guarantees for cardinality-constrained greedy maximization of monotone submodular set functions `g : Finset E → ℝ` over a finite ground domain `D : Finset E`, proved under standard Lean axioms:

1. **Prefix-length, output-step, and domain-monotonicity helpers**: `Optimization.IsGreedyFamilyRun.card_prefix_and_out_eq`, `Optimization.sum_step_gains_of_seq_zero`, `Optimization.submodularCurvature_mono`.
2. **Conforti–Cornuéjols (1984) curvature-greedy guarantee**: `Optimization.curvatureGreedyFactor`, `Optimization.curvatureExpFactor`, their range and antitonicity bounds (`Optimization.curvatureExpFactor_nonneg`, `Optimization.curvatureExpFactor_le_one`, `Optimization.curvatureGreedyFactor_le_one`, `Optimization.curvatureExpFactor_le_curvatureGreedyFactor`, `Optimization.curvatureExpFactor_anti`), the main curvature-dependent greedy theorems (`Optimization.IsGreedyFamilyRun.approx_of_submodularCurvature`, `Optimization.greedyFamilyOut_approx_of_submodularCurvature`), and a concrete `Fin 3` witness with strictly fractional curvature (`Optimization.exists_nontrivial_submodularCurvature_fin_three`).

**Main declarations**

- `Optimization.IsGreedyFamilyRun.card_prefix_and_out_eq`, `Optimization.sum_step_gains_of_seq_zero`, `Optimization.submodularCurvature_mono`.
- `Optimization.curvatureGreedyFactor`, `Optimization.curvatureExpFactor`, `Optimization.curvatureExpFactor_nonneg`, `Optimization.curvatureExpFactor_le_one`, `Optimization.curvatureGreedyFactor_le_one`, `Optimization.curvatureExpFactor_le_curvatureGreedyFactor`, `Optimization.curvatureExpFactor_anti`.
- `Optimization.IsGreedyFamilyRun.approx_of_submodularCurvature`, `Optimization.greedyFamilyOut_approx_of_submodularCurvature`.
- `Optimization.exists_nontrivial_submodularCurvature_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.CurvatureGreedy (Curvature-Greedy Set Maximization (Conforti–Cornuéjols)). (13 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Iyer, Jegelka & Bilmes 2013](https://doi.org/10.48550/arxiv.1311.2110), *Curvature and Optimal Algorithms for Learning and Minimizing Submodular Functions*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Extended Greedy Curvature Bounds for Submodular Maximization

`PaperLib.Optimization.SubmodularityRatio.ExtendedGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/ExtendedGreedy.lean) · 28 public theorems · 6 definitions · 1,253 lines

Flags: 2 formalization caveats

Trajectory-dependent a posteriori and curvature-refined approximation bounds for unconstrained and cardinality-constrained greedy maximization of monotone submodular set functions, proved under standard Lean axioms:

1. **Block upper bounds and extended greedy curvature (`Optimization.extGreedyBlockUpper`, `Optimization.extGreedyIndexVal`, `Optimization.extGreedyValidIndices`, `Optimization.extGreedyCurvature`, `Optimization.extGreedyCurvatureStd`, `Optimization.extGreedyBound`)**: modular marginal-return block upper bounds starting from an intermediate greedy iterate, index-wise upper-bound profile across block boundaries and the terminal unconstrained iterate, extended greedy curvature $\alpha_u$, and the resulting approximation ratio lower bound $f(S_N) / \alpha_u$.
2. **Greedy prefixes and contracted block trajectories (`Optimization.IsGreedyFamilyRun.prefix_eq_budget`, `Optimization.greedyFamilySeq_unconstrained_eq_budget`, `Optimization.IsGreedyFamilyRun.contract_block_run`, `Optimization.totalCurvatureOn_contractSetFn_le`, `Optimization.elementalCurvature_contractSetFn_le`)**: exact agreement between unconstrained and budget-`N` greedy trajectories up to step `min N U.card`, contracted greedy dynamics on remaining blocks, and contraction-monotonicity of subset total and elemental curvatures.
3. **Extended greedy approximation theorems and tightening comparisons (`Optimization.le_extGreedyCurvature_of_approx`, `Optimization.extGreedyBound_le_ratio`, `Optimization.extGreedy_approx`, `Optimization.extGreedy_approx_totalCurvature`, `Optimization.extGreedy_approx_elementalCurvature`, `Optimization.extGreedy_totalCurvature_ge`, `Optimization.extGreedy_elementalCurvature_ge`)**: general extended greedy guarantee from any block approximation ratio $\beta > 0$, specializations to the standard $(1 - (1 - 1/N)^N)$, Conforti--Cornu\'ejols total-curvature, and Wang--Moran--Wang--Pan elemental-curvature block factors, and dominance of the curvature-refined extended bounds over the standard extended greedy bound.
4. **Special index evaluations and witness (`Optimization.extGreedyCurvature_one_eq`, `Optimization.extGreedyCurvature_twoN_eq`, `Optimization.exists_polymatroid_extGreedy_tight`)**: closed forms at indices `1` and `2 * N`, plus a concrete `Fin 3` polymatroid witness with `totalCurvature = 1` where the extended greedy bound strictly exceeds `1 - (1 - 1 / 2) ^ 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`extGreedyBlockUpper`, `extGreedyBlockUpper_def`, `extGreedyBlockUpper_empty`, `le_extGreedyBlockUpper`, `extGreedyIndexVal`, `extGreedyIndexVal_def`, `extGreedyValidIndices`, `extGreedyValidIndices_def`, `mem_extGreedyValidIndices_iff`, `extGreedyCurvature`, `extGreedyCurvature_def`, `extGreedyCurvatureStd`, `extGreedyCurvatureStd_def`, `extGreedyBound`, `extGreedyBound_def`, `extGreedyBound_antitone`, `IsGreedyFamilyRun.prefix_eq_budget`, `greedyFamilySeq_unconstrained_eq_budget`, `IsGreedyFamilyRun.contract_block_run`, `totalCurvatureOn_contractSetFn_le`, `elementalCurvature_contractSetFn_le`, `extGreedyCurvature_mono_subset`, `extGreedyCurvature_antitone_beta`, `extGreedyBound_mono_subset`, `le_extGreedyCurvature_of_approx`, `extGreedyBound_le_ratio`, `extGreedy_approx`, `extGreedy_approx_totalCurvature`, `extGreedy_approx_elementalCurvature`, `extGreedy_totalCurvature_ge`, `extGreedy_elementalCurvature_ge`, `extGreedyCurvature_one_eq`, `extGreedyCurvature_twoN_eq`, `exists_polymatroid_extGreedy_tight`

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.ExtendedGreedy (Extended Greedy Curvature Bounds for Submodular Maximization). (15 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.ExtendedGreedy (Extended Greedy Curvature Bounds for Submodular Maximization). (13 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Iyer, Jegelka & Bilmes 2013](https://doi.org/10.48550/arxiv.1311.2110), *Curvature and Optimal Algorithms for Learning and Minimizing Submodular Functions*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Set-Function Curvature and Approximate-Submodularity Ratios

`PaperLib.Optimization.SubmodularityRatio.GeneralizedCurvature` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/GeneralizedCurvature.lean) · 39 public theorems · 9 definitions · 740 lines

Flags: 4 formalization caveats

Total curvature and approximate-submodularity ratios of real-valued set functions `f : Finset E → ℝ` over a finite ground domain `D : Finset E`, proved under standard Lean axioms:

1. **Submodular curvature (`Optimization.submodularCurvature`)**: total curvature $c_g(D) \in [0, 1]$ of a monotone submodular set function over `D`, its fundamental marginal-return lower bound `(1 - c_g(D)) * (g {e} - g ∅) ≤ g (insert e S) - g S`, subset/union curvature bounds, and finite-sum upper bound `submodularCurvature_sum_le`.
2. **Approximate-submodularity ratios and finite-sum bounds**: inverse generalized curvature (`Optimization.invGenCurvature`), superadditivity ratio (`Optimization.superadditivityRatio`), and bipartite subadditivity ratio (`Optimization.bipartiteSubadditivityRatio`), their `[0, 1]` range bounds, multiplicative laws, finite-sum bounds (`invGenCurvature_sum_le`, `le_superadditivityRatio_sum`, `le_bipartiteSubadditivityRatio_sum`, `le_submodularityRatio_sum`), and a fractional `Fin 2` benchmark witness.

**Main declarations**

- `Optimization.activeCurvatureElems`, `Optimization.submodularCurvature`, `Optimization.one_sub_submodularCurvature_mul_le`, `Optimization.submodularCurvature_sum_le`.
- `Optimization.activeInvCurvatureTriples`, `Optimization.invGenCurvature`, `Optimization.one_sub_invGenCurvature_mul_sdiff_le`, `Optimization.invGenCurvature_sum_le`.
- `Optimization.activeSuperadditivitySets`, `Optimization.superadditivityRatio`, `Optimization.superadditivityRatio_mul_sum_le`, `Optimization.le_superadditivityRatio_sum`.
- `Optimization.activeBipartitePairs`, `Optimization.bipartiteSubadditivityRatio`, `Optimization.bipartiteSubadditivityRatio_mul_le`, `Optimization.le_bipartiteSubadditivityRatio_sum`, `Optimization.le_submodularityRatio_sum`, `Optimization.exists_fractional_curvature_and_ratios_fin_two`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.GeneralizedCurvature (Set-Function Curvature and Approximate-Submodularity Ratios). (15 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.GeneralizedCurvature (Set-Function Curvature and Approximate-Submodularity Ratios). (15 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.GeneralizedCurvature (Set-Function Curvature and Approximate-Submodularity Ratios). (9 declarations; Conforti & Cornuéjols 1984; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Iyer, Jegelka & Bilmes 2013](https://doi.org/10.48550/arxiv.1311.2110), *Curvature and Optimal Algorithms for Learning and Minimizing Submodular Functions*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Candidate-Pool Greedy and Noisy-Surrogate Maximization under Submodularity Ratio

`PaperLib.Optimization.SubmodularityRatio.Greedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/Greedy.lean) · 22 public theorems · 3 definitions · 461 lines

Trajectory operators and exponential approximation bounds for candidate-pool greedy maximization of monotone set functions governed by the submodularity ratio $\gamma_{U, k}(f)$ and multiplicative noisy surrogates:

1. **Step-gain defect recurrences**: `greedy_defect_le_pow`, `greedy_approx_of_step_gain`, and `noisy_greedy_defect_le`.
2. **Candidate-pool greedy iterator**: `greedyPoolStep`, `greedyPoolSeq`, `greedyPoolSet` with monotonicity, subset, cardinality, and telescoping step-gain identities.
3. **Exponential approximation guarantees**: `(1 - exp(-β * γ))` approximate-submodular bound (`greedy_approx_of_submodularityRatio`) and multiplicative noisy-surrogate bound (`noisy_greedy_approx_of_submodular`).

**Main declarations**

- `greedy_defect_le_pow`, `greedy_approx_of_step_gain`, `noisy_greedy_defect_le`.
- `greedyPoolStep`, `greedyPoolSeq`, `greedyPoolSet`, `sum_step_gains_greedyPoolSeq`.
- `greedy_approx_of_submodularityRatio`, `noisy_greedy_approx_of_submodular`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Greedy (Candidate-Pool Greedy and Noisy-Surrogate Maximization under Submodularity Ratio). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Greedy (Candidate-Pool Greedy and Noisy-Surrogate Maximization under Submodularity Ratio). (7 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*


### Oblivious and Two-Stage Resilient Greedy Set Maximization

`PaperLib.Optimization.SubmodularityRatio.Resilient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/Resilient.lean) · 47 public theorems · 11 definitions · 1,320 lines

Flags: 3 formalization caveats

Two-stage resilient greedy algorithms and worst-case approximation guarantees for maximizing monotone (weakly submodular or submodular) set functions `f : Finset E → ℝ` over a finite ground pool `D` subject to cardinality selection budget `K` and adversarial deletion budget `A < K`, proved under standard Lean axioms:

1. **Top-`p` singleton selection and cut-set augmentation**: `Optimization.IsTopSingletonSet`, `Optimization.topSingletonSeq`, `Optimization.topSingletonSet`, `Optimization.topSingletonSet_isTopSingletonSet`, `Optimization.sum_le_sum_of_topSingleton`, and `Optimization.exists_cutSet_subset`.
2. **Bogunovic–Zhao–Cevher (2018) oblivious-greedy maximization**: `Optimization.IsObliviousGreedyRun`, `Optimization.obliviousGreedySet`, `Optimization.obliviousGreedySet_isObliviousGreedyRun`, `Optimization.obliviousBalanceProb`, `Optimization.obliviousGreedyFactor`, `Optimization.obliviousGreedyFactor_mono`, `Optimization.IsObliviousGreedyRun.approx`, `Optimization.obliviousGreedySet_approx`, and `Optimization.obliviousGreedySet_approx_of_ceil`.
3. **Tzoumas–Jadbabaie–Pappas (2018) two-stage resilient greedy maximization**: `Optimization.resilientBalanceFactor`, `Optimization.resilientGreedyFactor`, `Optimization.IsResilientGreedyRun`, `Optimization.resilientGreedySet`, `Optimization.resilientGreedySet_isResilientGreedyRun`, `Optimization.IsResilientGreedyRun.approx`, `Optimization.resilientGreedySet_approx`, and a concrete `Fin 3` witness (`Optimization.exists_resilientGreedySet_fin_three`).

**Main declarations**

- `Optimization.IsTopSingletonSet`, `Optimization.topSingletonSeq`, `Optimization.topSingletonSet`, `Optimization.topSingletonSet_isTopSingletonSet`, `Optimization.sum_le_sum_of_topSingleton`, `Optimization.exists_cutSet_subset`.
- `Optimization.IsObliviousGreedyRun`, `Optimization.obliviousGreedySet`, `Optimization.obliviousGreedySet_isObliviousGreedyRun`, `Optimization.obliviousBalanceProb`, `Optimization.obliviousGreedyFactor`, `Optimization.obliviousGreedyFactor_mono`, `Optimization.IsObliviousGreedyRun.approx`, `Optimization.obliviousGreedySet_approx`, `Optimization.obliviousGreedySet_approx_of_ceil`.
- `Optimization.resilientBalanceFactor`, `Optimization.resilientGreedyFactor`, `Optimization.IsResilientGreedyRun`, `Optimization.resilientGreedySet`, `Optimization.resilientGreedySet_isResilientGreedyRun`, `Optimization.IsResilientGreedyRun.approx`, `Optimization.resilientGreedySet_approx`.
- `Optimization.exists_resilientGreedySet_fin_three`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Resilient (Oblivious and Two-Stage Resilient Greedy Set Maximization). (15 declarations; Tzoumas, Jadbabaie & Pappas 2018; Bogunovic, Zhao & Cevher 2018; Nemhauser, Wolsey & Fisher 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Resilient (Oblivious and Two-Stage Resilient Greedy Set Maximization). (15 declarations; Tzoumas, Jadbabaie & Pappas 2018; Bogunovic, Zhao & Cevher 2018; Nemhauser, Wolsey & Fisher 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Resilient (Oblivious and Two-Stage Resilient Greedy Set Maximization). (15 declarations; Tzoumas, Jadbabaie & Pappas 2018; Bogunovic, Zhao & Cevher 2018; Nemhauser, Wolsey & Fisher 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.Resilient (Oblivious and Two-Stage Resilient Greedy Set Maximization). (2 declarations; Tzoumas, Jadbabaie & Pappas 2018; Bogunovic, Zhao & Cevher 2018; Nemhauser, Wolsey & Fisher 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Tzoumas, Jadbabaie & Pappas 2018](https://doi.org/10.48550/arxiv.1804.01013), *Resilient Non-Submodular Maximization over Matroid Constraints*; [Bogunovic, Zhao & Cevher 2018](https://doi.org/10.48550/arxiv.1802.07073), *Robust Maximization of Non-Submodular Objectives*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Weak DR-Submodularity and Two-Sided Weak Submodularity Ratios

`PaperLib.Optimization.SubmodularityRatio.WeakSubmodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/WeakSubmodular.lean) · 39 public theorems · 5 definitions · 622 lines

Foundational theory of $\alpha$-weakly diminishing-returns ($\alpha$-weakly DR) submodular functions (Kuhnle et al. 2018) and $(\gamma, \beta)$-weakly submodular set functions (Thiéry--Ward 2022) on finite subsets `Finset E → ℝ`:

1. **Weak DR-submodularity (`Optimization.IsWeaklyDRSubmodular`)**: $\alpha\,\Delta_f(v \mid B) \le \Delta_f(v \mid A)$ for all $A \subseteq B$ and $v \notin B$, with exact equivalence to `TauCeti.IsSubmodular f` at $\alpha = 1$.
2. **Lower and upper weak submodularity (`Optimization.IsLowerWeaklySubmodular`, `Optimization.IsUpperWeaklySubmodular`, `Optimization.IsWeaklySubmodularPair`)**: the lower ratio inequality $\gamma\,(f(B) - f(A)) \le \sum_{v \in B \setminus A} \Delta_f(v \mid A)$ and upper ratio inequality $\sum_{v \in B \setminus A} \Delta_f(v \mid B \setminus \{v\}) \le \beta\,(f(B) - f(A))$ for $A \subseteq B$, together with closure under sums and nonnegative scaling, pair-contraction inequality, and equivalence with `submodularityRatio`.
3. **Weak-DR to $(\alpha, \alpha^{-1})$-weakly submodular bridge and Thiéry--Ward lower bound**: any $\alpha$-weakly DR-submodular function ($\alpha > 0$) is $(\alpha, \alpha^{-1})$-weakly submodular, and $\phi(\gamma, \beta) := \beta(1 - \gamma) + \gamma^2 \ge 3 / 4$ whenever $\gamma \le 1$ and $\beta \ge 1$.
4. **Nontrivial finite witnesses**: `Fin 2` quadratic cardinality witnesses separating submodularity, weak DR-submodularity (`α = 1 / 3`), and two-sided weak submodularity (`(γ, β) = (1 / 2, 3 / 2)`).

**Main declarations**

- `Optimization.IsWeaklyDRSubmodular`, `Optimization.IsLowerWeaklySubmodular`, `Optimization.IsUpperWeaklySubmodular`, `Optimization.IsWeaklySubmodularPair`, `Optimization.weakSubmodularPhi`.
- `Optimization.IsWeaklyDRSubmodular.isLowerWeaklySubmodular`, `Optimization.IsWeaklyDRSubmodular.isUpperWeaklySubmodular`, `Optimization.IsWeaklyDRSubmodular.isWeaklySubmodularPair`.
- `Optimization.isWeaklyDRSubmodular_one_iff_isSubmodular`, `Optimization.isLowerWeaklySubmodular_one_iff_isSubmodular`, `Optimization.isLowerWeaklySubmodular_iff_forall_le_submodularityRatio`.
- `Optimization.thieryWard_phi_ge_three_quarters`, `Optimization.exists_nontrivial_isWeaklyDRSubmodular_strict`, `Optimization.exists_nontrivial_isWeaklySubmodularPair_strict`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeakSubmodular (Weak DR-Submodularity and Two-Sided Weak Submodularity Ratios). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeakSubmodular (Weak DR-Submodularity and Two-Sided Weak Submodularity Ratios). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeakSubmodular (Weak DR-Submodularity and Two-Sided Weak Submodularity Ratios). (9 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*


### Weak-Submodularity Constant and Greedy Approximation Guarantees

`PaperLib.Optimization.SubmodularityRatio.WeakSubmodularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/WeakSubmodularity.lean) · 19 public theorems · 3 definitions · 480 lines

Flags: 1 formalization caveat

Foundational theory of weak submodularity and the weak-submodularity constant $c_U(f)$ of a real-valued set function `f : Finset E → ℝ`, its equivalence with submodularity and bounded marginal-return ratio bounds, its inverse relationship to the submodularity ratio $\gamma_{V, k}(f)$, and the $(1 - e^{-1 / c_D(f)})$ greedy maximization guarantee:

1. **Weakly submodular set functions (`IsWeaklySubmodular`)**: monotone set functions whose marginal returns satisfy $\Delta_f(i \mid Y) \le c\,\Delta_f(i \mid X)$ for some $c > 0$ and all $X \subseteq Y$ with $i \notin Y$, including `IsWeaklySubmodular.of_isSubmodular`.
2. **Nested triples and weak-submodularity constant (`weakSubmodularTriples`, `weakSubmodularityConstant`)**: supremum of $\Delta_f(i \mid Y) / \Delta_f(i \mid X)$ over triples $(X, Y, i)$ with $X \subseteq Y \subset U$ and $i \in U \setminus Y$ (defaulting to `1` when empty), lower-bound `1 ≤ weakSubmodularityConstant f U`, positivity, submodularity equivalence `isSubmodular_iff_weakSubmodularityConstant_le_one`, two-sided marginal-return ratio bound `weakSubmodularityConstant_le_div_of_bounds`, and `isWeaklySubmodular_of_pos_marginalReturn`.
3. **Submodularity-ratio bridge and greedy approximation**: multiplicative contraction inequality `contractSetFn_le_weakSubmodularityConstant_mul_sum`, inverse bridge `inv_weakSubmodularityConstant_le_submodularityRatio`, exponential greedy approximation bound `greedy_approx_of_weakSubmodularityConstant`, and concrete `[Nontrivial]` witness `exists_nontrivial_weakSubmodularityConstant_eq_three` on `Fin 2`.

**Main declarations**

- `Optimization.IsWeaklySubmodular`, `Optimization.isWeaklySubmodular_def`, `Optimization.isWeaklySubmodular_iff`, `Optimization.IsWeaklySubmodular.of_isSubmodular`.
- `Optimization.weakSubmodularTriples`, `Optimization.weakSubmodularTriples_def`, `Optimization.mem_weakSubmodularTriples_iff`, `Optimization.weakSubmodularTriples_nonempty_of_nonempty`.
- `Optimization.weakSubmodularityConstant`, `Optimization.weakSubmodularityConstant_def`, `Optimization.weakSubmodularityConstant_of_empty`, `Optimization.div_marginalReturn_le_weakSubmodularityConstant`, `Optimization.marginalReturn_le_weakSubmodularityConstant_mul`, `Optimization.one_le_weakSubmodularityConstant`, `Optimization.weakSubmodularityConstant_pos`, `Optimization.isSubmodular_iff_weakSubmodularityConstant_le_one`, `Optimization.weakSubmodularityConstant_le_div_of_bounds`, `Optimization.isWeaklySubmodular_of_pos_marginalReturn`.
- `Optimization.contractSetFn_le_weakSubmodularityConstant_mul_sum`, `Optimization.inv_weakSubmodularityConstant_le_submodularityRatio`, `Optimization.greedy_approx_of_weakSubmodularityConstant`.
- `Optimization.exists_nontrivial_weakSubmodularityConstant_eq_three`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeakSubmodularity (Weak-Submodularity Constant and Greedy Approximation Guarantees). (15 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeakSubmodularity (Weak-Submodularity Constant and Greedy Approximation Guarantees). (4 declarations; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017; Fisher, Nemhauser & Wolsey 1978)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*; [Conforti & Cornuéjols 1984](https://doi.org/10.1016/0166-218x(84)90003-9), *Submodular set functions, matroids and the greedy algorithm: Tight worst-case bounds and some generalizations of the Rado-Edmonds theorem*; [Fisher, Nemhauser & Wolsey 1978](https://doi.org/10.1007/bfb0121195), *An analysis of approximations for maximizing submodular set functions—II*


### Weighted Greedy Set Cover and Knapsack Maximization under Submodularity Ratio

`PaperLib.Optimization.SubmodularityRatio.WeightedGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/SubmodularityRatio/WeightedGreedy.lean) · 51 public theorems · 16 definitions · 1,279 lines

Cost-sensitive and budget-constrained greedy trajectories and approximation guarantees for monotone set functions under weak submodularity ($\gamma$-submodularity ratio) and global submodularity:

1. **Weighted greedy set cover**: `weightedGreedyCoverStep`, `weightedGreedyCoverSeq`, `weightedGreedyCoverTime`, and `weightedGreedyCoverSet`, with coverage termination (`weightedGreedyCoverSet_spec`), zero-time cost (`weightedGreedyCoverSet_cost_eq_zero_of_time_zero`), general weighted cost bound (`weightedGreedyCoverSet_cost_le_weighted`), uniform-cost bound (`weightedGreedyCoverSet_cost_le_unit`), and submodular specialization (`weightedGreedyCoverSet_cost_le_submodular`).
2. **Unnormalized cardinality-constrained greedy**: `greedyPoolSet_approx_of_weakSubmodular` extending the $(1 - e^{-\gamma})$ approximation bound to arbitrary `f ∅`.
3. **One-step overshooting threshold density greedy**: `greedyThresholdStep`, `greedyThresholdSeq`, `greedyThresholdTime`, `greedyThresholdSet`, and `greedyThresholdSet_approx`.
4. **Singleton-augmented and 3-subset partial-enumeration knapsack greedy**: `greedyBudgetPrefix`, `greedyBudgetAugSet` (`greedyBudgetAugSet_feasible`, `greedyBudgetAugSet_approx`), and `greedySeedGreedySet`, `greedyKnapsackEnumSet` (`greedyKnapsackEnumSet_feasible`, `greedyKnapsackEnumSet_approx`).

**Main declarations**

- `Optimization.weightedGreedyCoverStep`, `Optimization.weightedGreedyCoverSeq`, `Optimization.weightedGreedyCoverTime`, `Optimization.weightedGreedyCoverSet`, `Optimization.weightedGreedyCoverSet_spec`, `Optimization.weightedGreedyCoverSet_cost_eq_zero_of_time_zero`, `Optimization.weightedGreedyCoverSet_cost_le_weighted`, `Optimization.weightedGreedyCoverSet_cost_le_unit`, `Optimization.weightedGreedyCoverSet_cost_le_submodular`.
- `Optimization.greedyPoolSet_approx_of_weakSubmodular`.
- `Optimization.greedyThresholdStep`, `Optimization.greedyThresholdSeq`, `Optimization.greedyThresholdTime`, `Optimization.greedyThresholdSet`, `Optimization.greedyThresholdSet_approx`.
- `Optimization.greedyBudgetPrefix`, `Optimization.greedyBudgetAugSet`, `Optimization.greedyBudgetAugSet_feasible`, `Optimization.greedyBudgetAugSet_approx`.
- `Optimization.greedySeedGreedyCandidates`, `Optimization.greedySeedGreedyStep`, `Optimization.greedySeedGreedySeq`, `Optimization.greedySeedGreedySet`, `Optimization.greedyKnapsackSeeds`, `Optimization.greedyKnapsackEnumSet`, `Optimization.greedyKnapsackEnumSet_feasible`, `Optimization.greedyKnapsackEnumSet_approx`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeightedGreedy (Weighted Greedy Set Cover and Knapsack Maximization under Submodularity Ratio). (15 declarations; Wolsey 1982; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeightedGreedy (Weighted Greedy Set Cover and Knapsack Maximization under Submodularity Ratio). (15 declarations; Wolsey 1982; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeightedGreedy (Weighted Greedy Set Cover and Knapsack Maximization under Submodularity Ratio). (15 declarations; Wolsey 1982; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubmodularityRatio.WeightedGreedy (Weighted Greedy Set Cover and Knapsack Maximization under Submodularity Ratio). (6 declarations; Wolsey 1982; Nemhauser, Wolsey & Fisher 1978; Bian, Buhmann, Krause & Tschiatschek 2017)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Wolsey 1982](https://doi.org/10.1007/bf02579435), *An analysis of the greedy algorithm for the submodular set covering problem*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*; [Bian, Buhmann, Krause & Tschiatschek 2017](https://doi.org/10.48550/arxiv.1703.02100), *Guarantees for Greedy Maximization of Non-submodular Functions with Applications*


