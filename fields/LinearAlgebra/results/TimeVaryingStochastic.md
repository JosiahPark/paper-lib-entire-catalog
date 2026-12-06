# Time Varying Stochastic

Area `PaperLib.LinearAlgebra.TimeVaryingStochastic` of DeepMind's PaperLib: 2 modules, 82 public theorems, 8 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 58 | Time-Varying Doubly Stochastic Matrix Products and Consensus Convergence |
| `Majorization` | 24 | Doubly Stochastic Majorization, Sorted-Trajectory Convergence, and Coordinate Stability |

### Time-Varying Doubly Stochastic Matrix Products and Consensus Convergence

`PaperLib.LinearAlgebra.TimeVaryingStochastic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TimeVaryingStochastic/Basic.lean) · 58 public theorems · 5 definitions · 1,441 lines

Flags: 1 formalization caveat

Finite-dimensional theory of time-varying doubly stochastic matrix transition products $\Phi(k, s) = W_k W_{k-1} \cdots W_s$, periodic strong connectivity over sliding $B$-step windows, quadratic consensus variance contraction, and Nedić–Ozdaglar (2009) Proposition 1 geometric convergence in both scalar entrywise form and `PiLp 2` Kronecker-lifted operator form over an arbitrary real inner product space `E`:

1. **Transition matrix products** (`Matrix.transitionProd`, `Matrix.timeVaryingTransition`): backward-indexed products $\Phi(k, s) = W_k \cdots W_s$ for $s \le k$ and $\Phi(k, s) = I$ for $k < s$, splitting laws (`Matrix.transitionProd_add`, `Matrix.timeVaryingTransition_mul`), closure under `doublyStochastic ℝ ι`, row/column sums `1`, mean and `completeConsensus` invariance, and Duhamel telescoping expansions for forced linear iterations `x (k + 1) = W k *ᵥ x k + u k` and `y (k + 1) = kronIdMap (W k) (y k) + u k`.
2. **Periodic strong connectivity** (`Matrix.IsPeriodicStronglyConnected`): directed arc-set connectivity over every $B$-step window $\{k + 1, \dots, k + B\}$, with cut crossing and monotonicity properties.
3. **One-$B$-block quadratic variance contraction & Nedić–Ozdaglar Proposition 1**: variance identity for doubly stochastic matrices, single-row variance lower bound, cut-balance preservation, cut-tracking over $B$ steps, elementary path Cauchy–Schwarz inequality, one-block quadratic variance contraction, entrywise convergence `Matrix.abs_timeVaryingTransition_sub_inv_card_le`, and lifted Hilbert-space convergence `Matrix.norm_kronIdMap_timeVaryingTransition_sub_le` (covering $N = 1$ seamlessly).
4. **Concrete witnesses**: a genuinely time-varying periodic `Fin 3` lazy symmetric witness (`B = 2`, `η = 1 / 2`), and a `Fin 2` swap counterexample without self-loops (`B = 1`, `η = 1 / 2`) witnessing sharpness of positive self-loops.

**Main declarations**

- `Matrix.transitionProd`, `Matrix.timeVaryingTransition`, `Matrix.transitionProd_add`, `Matrix.timeVaryingTransition_mul`, `Matrix.transitionProd_mem_doublyStochastic`, `Matrix.timeVaryingTransition_mem_doublyStochastic`, `Matrix.mulVec_recurrence_eq_timeVaryingTransition`, `Matrix.kronIdMap_recurrence_eq_timeVaryingTransition`.
- `Matrix.IsPeriodicStronglyConnected`, `Matrix.isPeriodicStronglyConnected_iff`.
- `Matrix.sum_sub_mean_sq_sub_mulVec_eq`, `Matrix.single_row_variance_lower_bound`, `Matrix.sum_cut_doublyStochastic_eq`, `Matrix.sum_fin_succ_sub_sq_ge`, `Matrix.variance_transitionProd_le_of_isPeriodicStronglyConnected`, `Matrix.abs_timeVaryingTransition_sub_inv_card_le`, `Matrix.norm_kronIdMap_timeVaryingTransition_sub_le`.
- `Matrix.lazyPeriodicFinThree`, `Matrix.lazyPeriodicFinThree_properties`, `Matrix.swapFinTwo`, `Matrix.swapFinTwo_sharpness`.

**Sources**: [Seneta 1981](https://doi.org/10.1007/0-387-32792-4), *Non-negative Matrices and Markov Chains*; [Horn & Johnson 2013](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Nedić, Olshevsky, Ozdaglar & Tsitsiklis 2008](https://doi.org/10.1109/cdc.2008.4738860), *Distributed subgradient methods and quantization effects*; [Tsitsiklis, Bertsekas & Athans 1986](https://doi.org/10.1109/tac.1986.1104412), *Distributed asynchronous deterministic and stochastic gradient optimization algorithms*


### Doubly Stochastic Majorization, Sorted-Trajectory Convergence, and Coordinate Stability

`PaperLib.LinearAlgebra.TimeVaryingStochastic.Majorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/LinearAlgebra/TimeVaryingStochastic/Majorization.lean) · 24 public theorems · 3 definitions · 564 lines

Flags: 1 formalization caveat

Schur-convex lower-hinge contraction, ascending order-statistic prefix-sum monotonicity, sorted-trajectory convergence, and coordinate asymptotic stability for time-varying doubly stochastic iterations `x (t + 1) = W t *ᵥ x t` over a finite index type `ι` (without requiring periodic strong connectivity or positive self-loops):

1. **Lower hinge functional (`Matrix.lowerHingeSum`)**: `lowerHingeSum r x = ∑ i, max (r - x i) 0`, nonnegativity, zero-characterization (`lowerHingeSum_eq_zero_iff`), and single-step / multi-step contraction under doubly stochastic matrices (`lowerHingeSum_mulVec_le`, `lowerHingeSum_transitionProd_le`, `lowerHingeSum_timeVaryingTransition_le`).
2. **Ascending sorted entries (`Matrix.sortedEntry`)**: `sortedEntry x k` via `Multiset.sort (· ≤ ·)`, monotonicity (`sortedEntry_mono`), forward and converse coordinate realization (`exists_eq_sortedEntry`, `exists_sortedEntry_eq`), and additive rearrangement invariance (`sum_map_sortedEntry`, `sum_sortedEntry`).
3. **Least-`m` prefix sums (`Matrix.leastPrefixSum`)**: `leastPrefixSum m x = ∑ k, if (k : ℕ) < m then sortedEntry x k else 0`, variational lower bound `(m : ℝ) * r - lowerHingeSum r x ≤ leastPrefixSum m x` (`sub_lowerHingeSum_le_leastPrefixSum`) with equality at `r = sortedEntry x ⟨m - 1, _⟩` (`sub_lowerHingeSum_eq_leastPrefixSum`), and monotonicity `leastPrefixSum m x ≤ leastPrefixSum m (W *ᵥ x)` under doubly stochastic averaging (`leastPrefixSum_le_mulVec_of_mem_doublyStochastic`).
4. **Sorted-trajectory convergence and coordinate asymptotic stability**: every order statistic `t ↦ sortedEntry (x t) k` converges along any time-varying doubly stochastic recurrence (`exists_tendsto_sortedEntry_of_doublyStochastic_recurrence`), every coordinate with vanishing step increments `x t i - x (t + 1) i → 0` (in particular with square-summable increments) converges (`exists_tendsto_coord_of_doublyStochastic_recurrence`, `exists_tendsto_coord_of_summable_sq_sub`), and `swapFinTwo` on `![0, 1]` witnesses sharpness of the vanishing-increment hypothesis (`swapFinTwo_sortedEntry_const_not_tendsto_coord`).

**Main declarations**

- `Matrix.lowerHingeSum`, `Matrix.lowerHingeSum_nonneg`, `Matrix.lowerHingeSum_eq_zero_iff`, `Matrix.lowerHingeSum_mulVec_le`.
- `Matrix.sortedEntry`, `Matrix.sortedEntry_mono`, `Matrix.exists_eq_sortedEntry`, `Matrix.exists_sortedEntry_eq`, `Matrix.sum_map_sortedEntry`, `Matrix.sum_sortedEntry`.
- `Matrix.leastPrefixSum`, `Matrix.sortedEntry_eq_leastPrefixSum_sub`, `Matrix.sub_lowerHingeSum_le_leastPrefixSum`, `Matrix.sub_lowerHingeSum_eq_leastPrefixSum`, `Matrix.leastPrefixSum_le_mulVec_of_mem_doublyStochastic`.
- `Matrix.exists_tendsto_sortedEntry_of_doublyStochastic_recurrence`, `Matrix.exists_tendsto_coord_of_doublyStochastic_recurrence`, `Matrix.exists_tendsto_coord_of_summable_sq_sub`, `Matrix.swapFinTwo_sortedEntry_const_not_tendsto_coord`.

**Sources**: [Marshall, Olkin & Arnold 2010](https://doi.org/10.1007/978-0-387-68276-1), *Inequalities: Theory of Majorization and Its Applications*; [Seneta 1981](https://doi.org/10.1007/0-387-32792-4), *Non-negative Matrices and Markov Chains*; [Bliman & Ferrari-Trecate 2008](https://doi.org/10.1016/j.automatica.2007.12.010), *Average consensus problems in networks of agents with delayed communications*


