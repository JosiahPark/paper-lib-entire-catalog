# Combinatorial — Submodular – WeightedSetCover

Area `PaperLib.Optimization.Combinatorial` of DeepMind's PaperLib: 180 modules, 8,491 public theorems, 1,911 definitions. This file is part 3 of 3 (38 modules).

[← All areas](../../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Submodular` | 127 | Submodular Set Functions, Polymatroids, and Tight-Set Uncrossing |
| `SubmodularBounds` | 11 | Complement Submodularity and Marginal-Return Decomposition Bounds |
| `SubmodularCover` | 50 | Wolsey's Submodular Set Cover and Target-Truncated Greedy Approximation |
| `SubmodularFlow` | 75 | Submodular Flow Polyhedra and Edmonds–Giles Box-Integrality |
| `SubmodularGreedy` | 29 | Nemhauser–Wolsey–Fisher Greedy Approximation for Submodular Optimization |
| `SubmodularObjectives` | 18 | Classical Submodular Set Function Objectives |
| `SubmodularSampling` | 35 | Marginal-Bounded Random Subset Inequalities for Submodular Functions |
| `SubmodularSupermodular` | 25 | Narasimhan–Bilmes Submodular–Supermodular Procedure (SSP) |
| `SubsetMarginal` | 22 | Marginal Realization on Fixed-Cardinality Subset Simplices |
| `SubtourElimination/Basic` | 68 | Miller–Tucker–Zemlin Subtour Elimination and Rooted Directed Tours |
| `SubtourElimination/DantzigFulkersonJohnson` | 20 | Dantzig–Fulkerson–Johnson Subtour Elimination and Rooted Directed Tours |
| `SubtourElimination/MTZ` | 58 | Miller–Tucker–Zemlin and Dantzig–Fulkerson–Johnson Subtour Elimination |
| `Supermodular` | 37 | Supermodular Set Functions, Complement Duality, and Set-System Minimality |
| `SupermodularExt` | 76 | Supermodular Set Functions, Complement Duality, Set Reductions, and Extreme Points |
| `TotallyMonotone` | 27 | Quadrangle Inequality, Monge Matrices, and Total Monotonicity |
| `TrafficAssignment/Basic` | 58 | Static Traffic Assignment: Feasible Flows, Wardrop Equilibrium, and Congestion Gaps |
| `TrafficAssignment/Beckmann` | 18 | Beckmann Potential Functions, Convexity, and Variational Derivative |
| `TrafficAssignment/Equilibrium` | 7 | Wardrop–Beckmann Equivalence, Existence, and Link-Flow Uniqueness |
| `TravelingSalesman` | 87 | Traveling Salesman Tour Weights, Path-to-Cycle Reduction, and Jonker–Volgenant Reduction |
| `TravelingSalesman/Path` | 75 | Path Traveling Salesman Problem: Cutset ILP, Path Bijections, and Tour Reduction |
| `TravelingSalesman/Tour` | 89 | Tour Traveling Salesman Problem: Cutset ILP, Cycle Bijections, and LP Relaxation |
| `TreeMetricEmbedding` | 13 | Probabilistic Tree Metric Embeddings (Fakcharoenphol–Rao–Talwar) |
| `TspPolytope` | 65 | Travelling Salesman Polytope, Subtour Elimination, Comb Inequalities, and Bipartite Cut Weights |
| `TwoCommodityFlow` | 43 | Split-Depot Routing Graphs, Balanced Depot Partitions, and Two-Commodity Cut Calculus |
| `UnitStar` | 35 | Unit-Capacity Sink-Adjacent Vertex Star Insertion |
| `UnrelatedMachineRounding/Basic` | 22 | Lenstra–Shmoys–Tardos LP Rounding over Linearly Ordered Fields |
| `UnrelatedMachineRounding/PhaseOne` | 9 | Common-Denominator Support Reduction over `ℚ` (Phase 1) |
| `UnrelatedMachineRounding/PhaseOneComplexity` | 4 | Bit-Length Bounds and Multi-Tape Polynomial Time for Phase 1 |
| `UnrelatedMachineRounding/PhaseTwo` | 9 | Bipartite Alternating-Path Matching on Sparse Supports (Phase 2) |
| `UnrelatedMachineRounding/PhaseTwoComplexity` | 1 | Deterministic Multi-Tape Polynomial Time for Phase 2 |
| `UnrelatedMachineRounding/Rounding` | 3 | Constructive Polynomial-Time Lenstra–Shmoys–Tardos LP Rounding over `ℚ` |
| `VariableNeighborhoodSearch` | 66 | Variable Neighborhood Descent, General Variable Neighborhood Search, and Dual-Bound Gaps |
| `VehicleRouting` | 73 | Directed Routing Networks, Time-Window Sets, and Two-Stage Stochastic Routing |
| `VehicleRouting/Basic` | 122 | Vehicle Routing Networks, Simple Directed Routes, and Resource Feasibility |
| `VehicleRouting/Capacitated` | 73 | Capacitated Vehicle Routing Problem: Carriers, Feasibility, and Invariances |
| `VehicleRouting/PickupDelivery` | 72 | Requester-Group Coupling, Route Shortcutting, and Post-Processing Surgery |
| `VehicleRouting/Successor` | 63 | Successor-Variable Constraint-Programming Formulation and Path Equivalence |
| `WeightedSetCover` | 116 | Weighted Set Cover, Weighted Set Partitioning, and Downward-Closed Uncrossing |

### Submodular Set Functions, Polymatroids, and Tight-Set Uncrossing

`PaperLib.Optimization.Combinatorial.Submodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/Submodular.lean) · 127 public theorems · 12 definitions · 928 lines

This module develops the combinatorial optimization foundations of submodular set functions, polymatroid rank functions, matroid finite-subset rank functions, extended polymatroids, polymatroids, base polyhedra, and tight-set uncrossing on finite ground sets:

- **Discrete marginal returns and diminishing returns**: `marginalReturn`, linearity, prefix telescoping (`sum_marginalReturn`), and `isSubmodular_iff_marginalReturn_antitone` over any partially ordered abelian group.
- **Contraction and polymatroid rank functions**: `contractSetFn`, `IsPolymatroidFn`, closure rules, disjoint subadditivity `submodular_union_le_add_of_disjoint`, singleton bound `submodular_le_sum_singleton`, and subadditivity `IsPolymatroidFn.union_le_add`.
- **Matroid finite-subset rank bridge**: for any `M : Matroid E` (requiring neither `[Finite E]` nor `[RankFinite M]`), `Matroid.finsetRk M S = (M.eRk (S : Set E)).toNat` coerces back to `M.eRk (S : Set E)` in `ℕ∞`, attains its maximum on independent subsets, characterizes finite independent sets, bases (`Matroid.IsBasis'`), and global bases (`Matroid.IsBase`), and yields polymatroid rank functions in `ℕ` and in any ordered semiring `K`.
- **Polyhedra, tight-set uncrossing, and separation witnesses**: `extendedPolymatroid`, `polymatroid`, `basePolyhedron`, convexity, monotone nonnegativity, tight-set uncrossing and modularity (`IsTightSet.uncross`, `IsTightSet.map_union_add_map_inter`), and explicit `Fin 2` separation witnesses across all three polyhedra.

**Main declarations**

- `marginalReturn`, `sum_marginalReturn`, `isSubmodular_iff_marginalReturn_antitone`, `TauCeti.IsSubmodular.marginalReturn_le_of_subset`: marginal returns, prefix telescoping, and diminishing returns characterization.
- `contractSetFn`, `IsPolymatroidFn`, `submodular_union_le_add_of_disjoint`, `submodular_le_sum_singleton`, `IsPolymatroidFn.union_le_add`: set-function contraction, polymatroid rank functions, and subadditivity.
- `Matroid.finsetRk`, `Matroid.coe_finsetRk`, `Matroid.exists_indep_card_eq_finsetRk`, `Matroid.isGreatest_card_indep_finsetRk`, `Matroid.isBasis'_coe_finset_iff`, `Matroid.isBase_coe_finset_iff`, `Matroid.isPolymatroidFn_finsetRk`, `Matroid.isPolymatroidFn_cast_finsetRk`: finite-subset rank bridge from `Matroid E` to polymatroid rank functions.
- `extendedPolymatroid`, `polymatroid`, `basePolyhedron`, `convex_extendedPolymatroid`, `convex_polymatroid`, `convex_basePolyhedron`: polymatroid polyhedra and their convexity.
- `IsTightSet`, `IsTightSet.map_union_add_map_inter`, `IsTightSet.uncross`, `IsTightSet.union`, `IsTightSet.inter`, `isSublattice_setOf_isTightSet`: tight sets, modular equality, and uncrossing.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Edmonds 2003](https://doi.org/10.1007/3-540-36478-1_2), *Submodular Functions, Matroids, and Certain Polyhedra*


### Complement Submodularity and Marginal-Return Decomposition Bounds

`PaperLib.Optimization.Combinatorial.SubmodularBounds` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubmodularBounds.lean) · 11 public theorems · 0 definitions · 247 lines

This module extends `PaperLib.Optimization.Combinatorial.Submodular` with complement closure and general two-set marginal-return upper bounds for submodular functions, all proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

- **Complement closure**: for any submodular function `f : L → K` on a Boolean algebra `L`, the complement function `a ↦ f aᶜ` is submodular (`PaperLib.IsSubmodular.compl`), with the finite-set specialization `S ↦ f (Finset.univ \ S)` (`PaperLib.IsSubmodular.sdiff_univ`).
- **Marginal-return subset and two-set bounds**: for any submodular function `f : Finset E → K` into a preordered abelian group, `f B ≤ f A + ∑ j ∈ B \ A, marginalReturn f j (A ∩ B) -` `∑ j ∈ A \ B, marginalReturn f j (A.erase j)` (`PaperLib.IsSubmodular.le_add_sum_marginalReturn_sub`), along with subset, empty-context, and singleton-context specializations.
- **Concrete examples on `Fin 2`**: complement submodularity of `cutFnFinTwo` and violation of the empty-context marginal bound for the non-submodular function `cardSqFinTwo`.

**Main results**

- `PaperLib.IsSubmodular.compl`, `PaperLib.IsSubmodular.sdiff_univ`: complement closure of submodularity.
- `PaperLib.IsSubmodular.le_add_sum_marginalReturn_of_subset`, `PaperLib.IsSubmodular.sum_marginalReturn_erase_le_sub`: subset telescoping bounds.
- `PaperLib.IsSubmodular.le_add_sum_marginalReturn_sub`, `PaperLib.IsSubmodular.le_add_sum_marginalReturn_sub_union`: two-set marginal-return decompositions (intersection-context and union-context forms).
- `PaperLib.IsSubmodular.le_empty_add_sum_marginalReturn`, `PaperLib.IsSubmodular.le_singleton_add_sum_marginalReturn_of_mem`, `PaperLib.IsSubmodular.le_singleton_add_sum_marginalReturn_of_notMem`: empty-set and singleton specializations.
- `PaperLib.Optimization.isSubmodular_sdiff_univ_cutFnFinTwo`, `PaperLib.Optimization.not_le_empty_add_sum_marginalReturn_cardSqFinTwo`: concrete `Fin 2` examples.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Wolsey's Submodular Set Cover and Target-Truncated Greedy Approximation

`PaperLib.Optimization.Combinatorial.SubmodularCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubmodularCover.lean) · 50 public theorems · 9 definitions · 1,005 lines

Foundational theory and logarithmic approximation guarantees for Wolsey's submodular set cover problem via target truncation:

1. **Target truncation and multi-constraint truncated sums**: `Optimization.truncateSetFn`, preservation of monotonicity (`Optimization.monotone_truncateSetFn`), submodularity (`Optimization.isSubmodular_truncateSetFn`), and polymatroidity (`Optimization.isPolymatroidFn_truncateSetFn`), the monotone submodular difference bound `Optimization.sub_le_sum_marginalReturn_of_monotone`, a `Fin 2` counterexample showing monotonicity is necessary for truncation to preserve submodularity, and the per-component truncated sum `Optimization.sumTruncateSetFn` with polymatroid closure and saturation characterizations.
2. **Greedy submodular cover trajectories and constructive algorithm**: `Optimization.IsGreedyCoverStep`, prefix sets `Optimization.greedyPrefix`, relational trajectories `Optimization.IsGreedyCoverRun` with duplicate-freeness (`Optimization.nodup_of_isGreedyCoverRun`), and the constructive greedy cover operators `Optimization.greedyCoverList` and `Optimization.greedyCoverSet` with completeness (`Optimization.isGreedyCoverRun_greedyCoverList`).
3. **Wolsey's logarithmic approximation theorems**: positivity of step gains, monotonicity of price-to-gain ratios (`Optimization.stepRatio_mono_of_isGreedyCoverRun`), Wolsey's logarithmic cost bound (`Optimization.wolsey_greedy_cover_cost_le`), maximum-singleton and cardinality-scaled corollaries (`Optimization.wolsey_greedy_cover_cost_le_of_le_maxInit`, `Optimization.wolsey_greedy_cover_cost_le_card_mul_maxInit`), and concrete `Fin 2` and `Fin 3` witnesses (`Optimization.wolsey_fin2_witness`, `Optimization.wolsey_harmonic_fin3_witness`).

**Main declarations**

- `Optimization.truncateSetFn`, `Optimization.monotone_truncateSetFn`, `Optimization.isSubmodular_truncateSetFn`, `Optimization.isPolymatroidFn_truncateSetFn`, `Optimization.sub_le_sum_marginalReturn_of_subset`, `Optimization.sub_le_sum_marginalReturn_of_monotone`, `Optimization.sumTruncateSetFn`, `Optimization.isPolymatroidFn_sumTruncateSetFn`, `Optimization.sumTruncateSetFn_le`, `Optimization.sumTruncateSetFn_eq_iff`.
- `Optimization.IsGreedyCoverStep`, `Optimization.greedyPrefix`, `Optimization.nodup_of_isGreedyCoverRun`, `Optimization.IsGreedyCoverRun`, `Optimization.greedyCoverList`, `Optimization.greedyCoverSet`, `Optimization.isGreedyCoverRun_greedyCoverList`, `Optimization.cover_le_greedyCoverSet`.
- `Optimization.stepRatio_mono_of_isGreedyCoverRun`, `Optimization.wolsey_greedy_cover_cost_le`, `Optimization.wolsey_greedy_cover_cost_le_of_le_maxInit`, `Optimization.wolsey_greedy_cover_cost_le_card_mul_maxInit`, `Optimization.greedyCoverSet_cost_le`, `Optimization.wolsey_fin2_witness`, `Optimization.wolsey_harmonic_fin3_witness`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Wolsey 1982](https://doi.org/10.1007/bf02579435), *An analysis of the greedy algorithm for the submodular set covering problem*


### Submodular Flow Polyhedra and Edmonds–Giles Box-Integrality

`PaperLib.Optimization.Combinatorial.SubmodularFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubmodularFlow.lean) · 75 public theorems · 23 definitions · 1,499 lines

This module develops the polyhedral theory of submodular flows on finite directed multigraphs `D : DirectedMultigraph V A` (permitting parallel arcs and self-loops) and proves the **Edmonds–Giles box-integrality theorem (1977)** unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Optimization.outCut`, `PaperLib.Optimization.inCut`, `PaperLib.Optimization.netCutFlow`, `PaperLib.Optimization.vertexNetOutflow`: outgoing/incoming cuts `δ⁺_D(U)`, `δ⁻_D(U)`, net cut flow `ρ_{D, y}(U)`, and vertex net outflow `∂_D(y)(v)`.
- `PaperLib.Optimization.submodularFlowPolyhedron`, `PaperLib.Optimization.boxSubmodularFlowPolyhedron`: `P(D, f)` and `P(D, f, ℓ, u)`.
- `PaperLib.Optimization.IsTightCut`, `PaperLib.Optimization.tightCuts`, `PaperLib.Optimization.activeLowerArcs`, `PaperLib.Optimization.activeUpperArcs`: active cut and box constraints.
- `PaperLib.Optimization.cutIncidenceMatrix`, `PaperLib.Optimization.boxCirculationPolytope`, `PaperLib.Optimization.basePolyhedronStarDigraph`, `PaperLib.Optimization.basePolyhedronCutFn`.

**Main results**

- `PaperLib.Optimization.netCutFlow_eq_sum_vertexNetOutflow`, `PaperLib.Optimization.netCutFlow_union_add_inter`: vertex-sum, modularity, and linearity.
- `PaperLib.Optimization.isCompact_boxSubmodularFlowPolyhedron`, `PaperLib.Optimization.mem_extremePoints_boxSubmodularFlowPolyhedron_iff`, `PaperLib.Optimization.convexHull_extremePoints_boxSubmodularFlowPolyhedron`: compactness, extreme-point characterization, finiteness, Krein–Milman recovery, and LP attainment.
- `PaperLib.Optimization.IsTightCut.uncross`, `PaperLib.Optimization.isSublattice_tightCuts`, `PaperLib.Optimization.exists_maximal_chain_of_isSublattice`, `PaperLib.Optimization.sum_eq_zero_of_isSublattice_chain`: uncrossing and sublattice chains.
- `PaperLib.Optimization.isTotallyUnimodular_cutIncidenceMatrix_of_monotone`: total unimodularity of monotone-chain cut incidence matrices via consecutive-ones matrices.
- `PaperLib.Optimization.extremePoints_boxSubmodularFlowPolyhedron_subset_intPoints`, `PaperLib.Optimization.integerHull_boxSubmodularFlowPolyhedron_eq`, `PaperLib.Optimization.exists_mem_intPoints_isMaxOn_boxSubmodularFlowPolyhedron`, `PaperLib.Optimization.exists_mem_intPoints_isMinOn_boxSubmodularFlowPolyhedron`: Edmonds–Giles box-integrality, integer-hull exactness, and integral linear optimization.
- Circulations, base-polyhedron reduction, and parallel-arc/empty/non-submodular witnesses.

**Literature-linked results**

- *theorem, exact match* — Compactness and active-constraint vertex characterization, tight-set uncrossing, maximal-chain spanning of finite sublattices, total unimodularity of monotone-chain cut incidence matrices, Edmonds-Giles box-integrality, integer-hull exactness, integral linear optimization, and specializations to circulations and base polyhedra. (38 declarations; Edmonds & Giles 1977; Fujishige 2005; Schrijver 2003; Fulkerson & Gross 1965)
- *theorem, broader than source* — Concrete parallel-arc positive witness, infeasible empty-polytope boundary witness, and 3-star non-submodular fractional-vertex sharpness witness. (9 declarations; Edmonds & Giles 1977; Fujishige 2005; Schrijver 2003)

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Edmonds & Giles 1977](https://doi.org/10.1016/s0167-5060(08)70734-9), *A Min-Max Relation for Submodular Functions on Graphs*; [Fulkerson & Gross 1965](https://doi.org/10.2140/pjm.1965.15.835), *Incidence matrices and interval graphs*; [Hoffman & Kruskal 1957](https://doi.org/10.1515/9781400881987-014), *Integral Boundary Points of Convex Polyhedra*


### Nemhauser–Wolsey–Fisher Greedy Approximation for Submodular Optimization

`PaperLib.Optimization.Combinatorial.SubmodularGreedy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubmodularGreedy.lean) · 29 public theorems · 4 definitions · 492 lines

This module formalizes the Nemhauser–Wolsey–Fisher (1978) approximation guarantees for cardinality- constrained greedy optimization of submodular and supermodular set functions over finite ground sets `Finset E` (with universe-polymorphic `E : Type*` and `[DecidableEq E]`):

- **Greedy maximization (`greedySubmodularStep`, `greedySubmodularSet`)**: starting from `∅`, each step selects an element `e ∈ Q \ S` maximizing `marginalReturn f e S = f (insert e S) - f S` when `Q \ S` is nonempty, and leaves `S` fixed once `Q ⊆ S`.
- **Primal approximation theorem (`nemhauser_wolsey_fisher_greedy_bound_pow`, `nemhauser_wolsey_fisher_greedy_bound`)**: for any normalized (`f ∅ = 0`), monotone, submodular function `f : Finset E → ℝ` and any `S ⊆ Q` with `S.card ≤ k`, `(1 - (1 - 1 / k)^k) * f S ≤ f (greedySubmodularSet f Q k)` and `(1 - Real.exp (-1)) * f S ≤ f (greedySubmodularSet f Q k)`.
- **Sharpness witness (`submodular_greedy_fin_two_witness`)**: explicit construction on `Fin 2` attaining exact equality in the finite-step bound for `k = 1`.
- **Dual greedy minimization (`greedySupermodularMinStep`, `greedySupermodularMinSet`, `nemhauser_wolsey_fisher_supermodular_min_bound`)**: for any antitone supermodular function `f : Finset E → ℝ` and any `S ⊆ Q` with `S.card ≤ k`, greedily maximizing one-step decrease `f S - f (insert e S)` achieves `(1 - Real.exp (-1)) * (f ∅ - f S) ≤ f ∅ - f (greedySupermodularMinSet f Q k)`.

**Main declarations**

- `Optimization.Combinatorial.greedySubmodularStep`, `Optimization.Combinatorial.greedySubmodularSet`, `Optimization.Combinatorial.greedySubmodularStep_maximizes`, `Optimization.Combinatorial.card_greedySubmodularSet`.
- `Optimization.Combinatorial.nemhauser_wolsey_fisher_greedy_bound_pow`, `Optimization.Combinatorial.nemhauser_wolsey_fisher_greedy_bound`.
- `Optimization.Combinatorial.submodular_greedy_fin_two_witness`.
- `Optimization.Combinatorial.greedySupermodularMinStep`, `Optimization.Combinatorial.greedySupermodularMinSet`, `Optimization.Combinatorial.nemhauser_wolsey_fisher_supermodular_min_bound_pow`, `Optimization.Combinatorial.nemhauser_wolsey_fisher_supermodular_min_bound`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Classical Submodular Set Function Objectives

`PaperLib.Optimization.Combinatorial.SubmodularObjectives` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubmodularObjectives.lean) · 18 public theorems · 7 definitions · 505 lines

Flags: 2 formalization caveats

Standard submodular and polymatroid objective functions on finite ground sets `Finset E`:

1. **Facility Location (`Optimization.facilityLocation`)**: $f_{\mathrm{FL}}(A) = \sum_{i \in E} \max_{j \in A} s_{ij}$ (with $\max_{j \in \emptyset} s_{ij} = 0$), normalized, monotone, and submodular whenever $s_{ij} \ge 0$.
2. **Graph Cut (`Optimization.graphCut`)**: $f_{\mathrm{GC}}(A) = \sum_{i \in E} \sum_{j \in A} s_{ij} - \lambda \sum_{i \in A} \sum_{j \in A} s_{ij}$, normalized and submodular whenever $s_{ij} \ge 0$ and $\lambda \ge 0$.
3. **Log-Determinant (`Optimization.logDetSetFn`)**: $f_{\mathrm{LD}}(A) = \log \det(S_A)$ for a matrix $S \in \mathbb{R}^{E \times E}$, normalized at $\emptyset$.
4. **Probabilistic Set Cover (`Optimization.probSetCover`)**: $f_{\mathrm{PSC}}(A) = \sum_{i \in E} \left(1 - \prod_{j \in A} (1 - p_{ij})\right)$, normalized, monotone, and submodular whenever $0 \le p_{ij} \le 1$.
5. **Saturated Coverage (`Optimization.saturatedCoverage`)**: $f_{\mathrm{SC}}(A) = \sum_{i \in E} \min\left(\alpha, \sum_{j \in A} s_{ij}\right)$, normalized, monotone, and submodular whenever $\alpha \ge 0$ and $s_{ij} \ge 0$.
6. **Feature-Based Concave-Over-Modular Coverage (`Optimization.featureCoverage`)**: $f_{\mathrm{FB}}(A) = \sum_{\ell \in F} \psi\left(\sum_{j \in A} x_{j\ell}\right)$, normalized, monotone, and submodular whenever $x_{j\ell} \ge 0$, $\psi(0) = 0$, and $\psi$ is monotone and concave on $[0, \infty)$.

**Main declarations**

- `Optimization.facilityLocation`, `Optimization.isPolymatroidFn_facilityLocation`.
- `Optimization.graphCut`, `Optimization.isSubmodular_graphCut`.
- `Optimization.logDetSetFn`, `Optimization.logDetSetFn_empty`.
- `Optimization.probSetCover`, `Optimization.isPolymatroidFn_probSetCover`.
- `Optimization.saturatedCoverage`, `Optimization.isPolymatroidFn_saturatedCoverage`.
- `Optimization.featureCoverage`, `Optimization.isPolymatroidFn_featureCoverage`.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Bach 2013](https://doi.org/10.1561/2200000039), *Learning with Submodular Functions: A Convex Optimization Perspective*; [Nemhauser, Wolsey & Fisher 1978](https://doi.org/10.1007/bf01588971), *An analysis of approximations for maximizing submodular set functions—I*


### Marginal-Bounded Random Subset Inequalities for Submodular Functions

`PaperLib.Optimization.Combinatorial.SubmodularSampling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubmodularSampling.lean) · 35 public theorems · 3 definitions · 761 lines

This module develops Buchbinder–Feldman–Naor–Schwartz affine lower bounds on the expected value of a (not necessarily monotone) submodular set function under an arbitrarily correlated random-subset distribution via the Lovász extension and Jensen's inequality:

- **Telescoping level-set representation and hypercube lower bounds**: over any linearly ordered commutative ring `K`, `lovaszExtension_add_empty_eq_sum_chainPrefix` expresses `lovaszExtension f x + f ∅` as a nonincreasing convex combination of `f ∅`, interior prefix values, and `f Finset.univ`, yielding the two-sided bound `one_sub_mul_empty_add_mul_univ_le_lovaszExtension_add_empty` alongside the one-sided bounds `one_sub_mul_empty_le_lovaszExtension_add_empty` (requiring neither `q ≤ 1` nor submodularity) and `mul_univ_le_lovaszExtension_add_empty` (requiring neither `0 ≤ p` nor submodularity).
- **Inclusion marginal vectors and `PMF` bridges**: `ProbabilityTheory.setMarginal` and `PMF.setMarginal` record elementwise inclusion probabilities `∑ S with e ∈ S, μ S`, with standard unit-interval bounds (`ProbabilityTheory.IsProbDist.setMarginal_nonneg`, `ProbabilityTheory.IsProbDist.setMarginal_le_one`) and pushforward characterization via `PMF.toReal_map_mem_true`.
- **Lovász–Jensen inequality and BFNS random-subset bounds**: for any (possibly signed) submodular `f : Finset E → ℝ`, `TauCeti.IsSubmodular.lovaszExtension_setMarginal_add_empty_le_sum` lower bounds `∑ S, μ S * f S` by `lovaszExtension f (setMarginal μ) + f ∅`, yielding two-sided, upper-marginal, lower-marginal, and union-shifted (`TauCeti.IsSubmodular.union_left`, `TauCeti.IsSubmodular.one_sub_mul_le_pmf_expect_union_of_notMem`, `TauCeti.IsSubmodular.one_sub_mul_le_pmf_expect_union`) expectation inequalities for both `ProbabilityTheory.IsProbDist` and `PMF (Finset E)`.
- **Tightness and hypothesis-sharpness witnesses**: explicit `Fin 2` witnesses demonstrating exact equality under a correlated non-product distribution on a strictly decreasing nonnegative submodular function, together with counterexamples when either submodularity or global nonnegativity is dropped.

**Main declarations**

- `lovaszExtension_add_empty_eq_sum_chainPrefix`, `one_sub_mul_empty_add_mul_univ_le_lovaszExtension_add_empty`, `one_sub_mul_empty_le_lovaszExtension_add_empty`, `mul_univ_le_lovaszExtension_add_empty`.
- `ProbabilityTheory.setMarginal`, `PMF.setMarginal`, `PMF.toReal_map_mem_true`, `ProbabilityTheory.IsProbDist.setMarginal_nonneg`, `ProbabilityTheory.IsProbDist.setMarginal_le_one`.
- `TauCeti.IsSubmodular.union_left`, `TauCeti.IsSubmodular.inter_left`, `TauCeti.IsSubmodular.lovaszExtension_setMarginal_add_empty_le_sum`, `TauCeti.IsSubmodular.lovaszExtension_setMarginal_add_empty_le_pmf_expect`.
- `TauCeti.IsSubmodular.one_sub_mul_empty_add_mul_univ_le_sum`, `TauCeti.IsSubmodular.one_sub_mul_empty_add_mul_univ_le_pmf_expect`, `TauCeti.IsSubmodular.one_sub_mul_empty_le_sum`, `TauCeti.IsSubmodular.one_sub_mul_empty_le_pmf_expect`, `TauCeti.IsSubmodular.mul_univ_le_sum`, `TauCeti.IsSubmodular.mul_univ_le_pmf_expect`, `TauCeti.IsSubmodular.one_sub_mul_le_sum_union_of_notMem`, `TauCeti.IsSubmodular.one_sub_mul_le_sum_union`, `TauCeti.IsSubmodular.one_sub_mul_le_pmf_expect_union_of_notMem`, `TauCeti.IsSubmodular.one_sub_mul_le_pmf_expect_union`.
- `exists_correlated_tight_submodular_sampling_fin_two`, `exists_nonneg_not_isSubmodular_lt_one_sub_mul_empty_fin_two`, `exists_isSubmodular_pos_empty_lt_one_sub_mul_empty_fin_two`.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Buchbinder, Feldman, Naor & Schwartz 2015](https://doi.org/10.1137/130929205), *A tight linear time (1/2)-approximation for unconstrained submodular maximization*; [Calinescu, Chekuri, Pál & Vondrák 2011](https://doi.org/10.1137/080733991), *Maximizing a monotone submodular function subject to a matroid constraint*; [Feige, Mirrokni & Vondrák 2011](https://doi.org/10.1137/090779346), *Maximizing non-monotone submodular functions*


### Narasimhan–Bilmes Submodular–Supermodular Procedure (SSP)

`PaperLib.Optimization.Combinatorial.SubmodularSupermodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubmodularSupermodular.lean) · 25 public theorems · 10 definitions · 536 lines

This module develops the Narasimhan–Bilmes Submodular–Supermodular Procedure (SSP) for minimizing the difference $f(S) - g(S)$ of two submodular set functions on a finite ground set $\iota$:

- **Local-minimum sequence convergence**: `ConvergesToLocalMin`, `convergesToLocalMin_def`, and `convergesToLocalMin_iff`.
- **Permutation-based modular lower bound**: `sspPerm` (placing elements of $S$ before elements of $S^c$), `exists_chainPrefix_sspPerm_eq`, and the modular approximation `sspModularApprox g S T = g ∅ + ∑ e ∈ T, greedyVec (fun U ↦ g U - g ∅) (sspPerm S) e`, together with global lower bounding (`sspModularApprox_le`), tightness at $S$ (`sspModularApprox_eq`), agreement at `Finset.univ` (`sspModularApprox_univ`), and the marginal-difference lower bound (`sspModularApprox_ge_sdiff`).
- **SSP local optimality and submodular subproblems**: `IsSSPLocalMin` and preservation of submodularity under subtracting the modular approximation (`isSubmodular_sub_sspModularApprox`).
- **SSP iteration and finite stabilization**: `sspMinimizer`, `sspStep`, strict descent outside SSP local minima (`sspStep_lt_of_not_isSSPLocalMin`), the trajectory `sspSeq`, the finite-horizon output `sspOutput` at $K = |\mathrm{Finset}\,\iota|$, local optimality of `sspOutput` (`isSSPLocalMin_sspOutput`), monotone objective descent (`sspOutput_le`), sequence convergence (`convergesToLocalMin_sspSeq`), and concrete `Fin 2` witnesses (`exists_isSSPLocalMin_diff_submodular_fin_two`, `exists_sspStep_strict_decrease_fin_two`).

**Main declarations**

- `Optimization.Combinatorial.ConvergesToLocalMin`, `Optimization.Combinatorial.convergesToLocalMin_def`, `Optimization.Combinatorial.convergesToLocalMin_iff`: monotone nonincreasing objective sequences that eventually stabilize in value.
- `Optimization.Combinatorial.sspPerm`, `Optimization.Combinatorial.sspPerm_antitone`, `Optimization.Combinatorial.exists_chainPrefix_sspPerm_eq`: enumeration placing elements of $S$ ahead of elements outside $S$.
- `Optimization.Combinatorial.sspModularApprox`, `Optimization.Combinatorial.sspModularApprox_def`, `Optimization.Combinatorial.sspModularApprox_apply`, `Optimization.Combinatorial.sspModularApprox_le`, `Optimization.Combinatorial.sspModularApprox_eq`, `Optimization.Combinatorial.sspModularApprox_univ`, `Optimization.Combinatorial.sspModularApprox_ge_sdiff`: modular minorant $m_S(T)$ of a submodular set function $g$ built from Edmonds' greedy vector along `sspPerm S`.
- `Optimization.Combinatorial.IsSSPLocalMin`, `Optimization.Combinatorial.isSSPLocalMin_def`, `Optimization.Combinatorial.isSSPLocalMin_iff`, `Optimization.Combinatorial.isSubmodular_sub_sspModularApprox`: SSP local minima and submodularity of the majorized subproblem $T \mapsto f(T) - m_S(T)$.
- `Optimization.Combinatorial.sspMinimizer`, `Optimization.Combinatorial.sspMinimizer_le`, `Optimization.Combinatorial.sspStep`, `Optimization.Combinatorial.sspStep_def`, `Optimization.Combinatorial.sspStep_of_isSSPLocalMin`, `Optimization.Combinatorial.sspStep_lt_of_not_isSSPLocalMin`, `Optimization.Combinatorial.sspSeq`, `Optimization.Combinatorial.sspSeq_zero`, `Optimization.Combinatorial.sspSeq_succ`, `Optimization.Combinatorial.sspOutput`, `Optimization.Combinatorial.sspOutput_def`, `Optimization.Combinatorial.isSSPLocalMin_sspOutput`, `Optimization.Combinatorial.convergesToLocalMin_sspSeq`, `Optimization.Combinatorial.sspOutput_le`: SSP majorization-minimization dynamics, strict descent, and finite convergence.
- `Optimization.Combinatorial.exists_isSSPLocalMin_diff_submodular_fin_two`, `Optimization.Combinatorial.exists_sspStep_strict_decrease_fin_two`: non-degenerate finite witnesses on `Fin 2`.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Narasimhan & Bilmes 2012](https://doi.org/10.48550/arxiv.1207.1404), *A submodular-supermodular procedure with applications to discriminative structure learning*


### Marginal Realization on Fixed-Cardinality Subset Simplices

`PaperLib.Optimization.Combinatorial.SubsetMarginal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubsetMarginal.lean) · 22 public theorems · 3 definitions · 609 lines

This module develops the combinatorial realization theory for marginal inclusion probabilities over fixed-cardinality subsets (Dziubiński–Roy, *Hide and seek with multiple objects*, Games Econ. Behav. 107, 2018):

1. **Subset marginals on `Convexity.StdSimplex`**: for any ground type `α : Type*` and subset predicate `p : Finset α → Prop`, `Optimization.finsetMarginal σ x` computes the inclusion probability $\mathbb{P}_{X \sim \sigma}(x \in X)$ of $x \in \alpha$ under a finitely supported simplex weight `σ : Convexity.StdSimplex ℝ {X : Finset α // p X}`. API lemmas establish nonnegativity, upper bound $1$, evaluation at pure vertices and convex combinations, pushforward invariance under subtype embeddings, and total expected cardinality identities.
2. **Fractional support**: `Optimization.fractionalSupport ρ` records the elements of a finite ground set whose target marginals lie strictly in $(0, 1)$, together with cardinality and subset bounds relative to the full support.
3. **Dziubiński–Roy marginal decomposition**: `Optimization.exists_stdSimplex_finsetMarginal_eq` and `Optimization.exists_stdSimplex_finsetMarginal_eq_iff` prove that any vector $\rho : \alpha \to [0, 1]$ on a finite type $\alpha$ with $\sum_x \rho_x = r \in \mathbb{N}$ arises as the marginal inclusion vector of a mixed distribution $\sigma$ over $r$-element subsets whose support size is at most $|\{x \mid 0 < \rho_x < 1\}| + 1$ (hence at most $|\mathrm{supp}(\rho)| + 1$). An analogous statement for $\{X : \mathrm{Finset}\,\alpha \mid |X| \le r\}$ follows immediately by embedding (`exists_stdSimplex_finsetMarginal_card_le`).
4. **Sharpness and non-vacuity witnesses**: explicit finite witnesses on `Fin 3` verify non-vacuous realization at fractional marginals $(2/3, 2/3, 2/3)$ and show that integrality of the marginal sum $\sum_x \rho_x = r$ is necessary (`not_exists_stdSimplex_half_fin_three`).

**Main declarations**

- `Optimization.finsetMarginal`, `Optimization.finsetMarginal_def`, `Optimization.finsetMarginal_apply`, `Optimization.finsetMarginal_eq_sum_univ`, `Optimization.finsetMarginal_nonneg`, `Optimization.finsetMarginal_le_one`, `Optimization.finsetMarginal_single`, `Optimization.finsetMarginal_convexCombPair`, `Optimization.finsetMarginal_map_subtype`, `Optimization.sum_finsetMarginal_eq`, `Optimization.sum_finsetMarginal_eq_card`, `Optimization.sum_finsetMarginal_le_card`, `Optimization.finsetMarginal_eq_zero_of_not_mem_support`: marginal inclusion probability and API.
- `Optimization.subsetCardEquivPowersetCard`: equivalence between `{X : Finset α // X.card = r}` and `Finset.powersetCard r Finset.univ`.
- `Optimization.fractionalSupport`, `Optimization.mem_fractionalSupport_iff`, `Optimization.fractionalSupport_subset_support`: strictly fractional coordinates of a marginal vector.
- `Optimization.exists_stdSimplex_finsetMarginal_eq`, `Optimization.exists_stdSimplex_finsetMarginal_card_le`, `Optimization.exists_stdSimplex_finsetMarginal_eq_iff`: Dziubiński–Roy marginal realization and support-size bound on fixed-cardinality and bounded-cardinality subset simplices.
- `Optimization.exists_stdSimplex_two_thirds_fin_three`, `Optimization.not_exists_stdSimplex_half_fin_three`, `Optimization.exists_stdSimplex_empty_zero`: non-vacuity and integrality-necessity witnesses.

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Dziubiński & Roy 2018](https://doi.org/10.1007/978-3-319-99660-8_8), *Hide and seek game with multiple resources*


### Miller–Tucker–Zemlin Subtour Elimination and Rooted Directed Tours

`PaperLib.Optimization.Combinatorial.SubtourElimination.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubtourElimination/Basic.lean) · 68 public theorems · 7 definitions · 1,433 lines

Reusable combinatorial optimization infrastructure for Miller–Tucker–Zemlin (MTZ) subtour elimination constraints and rooted directed tours on `Option N` (with depot `none` and customer set `N`), over arbitrary finite types `N`:

1. **Complete loopless digraph and rooted tour sequences** (`PaperLib.Optimization.completeLooplessDigraph`, `PaperLib.Optimization.tourNodes`, `PaperLib.Optimization.isDirectedCycle_none_cons_map_some`): augmented closed tours `none :: L.map some ++ [none]` on `Option N`, length/membership/indexing APIs, and the directed-cycle bridge to `Digraph.IsDirectedCycle` in `completeLooplessDigraph`.
2. **Tour arcs, canonical flows, and order potentials** (`PaperLib.Optimization.IsTourArc`, `PaperLib.Optimization.tourArcFlow`, `PaperLib.Optimization.tourOrderPotential`): consecutive tour-arc indicator `tourArcFlow L`, uniqueness of outgoing/incoming arcs, canonical position potentials `tourOrderPotential L` in `[1, |N|]`, and `tourArcFlow` injectivity on nonempty duplicate-free customer lists.
3. **MTZ tour-flow equivalence** (`PaperLib.Optimization.IsMTZTourFlow`, `PaperLib.Optimization.isMTZTourFlow_tourArcFlow_tourOrderPotential`, `PaperLib.Optimization.IsMTZTourFlow.existsUnique_tourList`, `PaperLib.Optimization.exists_isMTZTourFlow_iff_exists_tourList`): exact bidirectional characterization showing `(x, u)` satisfies the MTZ tour-flow constraints iff `x = tourArcFlow L` for a unique nonempty duplicate-free list `L` ordered strictly by `u`, plus the `[DecidableEq N]` punctured-sum equivalence `PaperLib.Optimization.isMTZTourFlow_iff_erase`.
4. **Finiteness, customer selection, and arc-weight sum identities** (`PaperLib.Optimization.finite_isMTZTourFlow_x`, `PaperLib.Optimization.sum_tourArcFlow_out_some`, `PaperLib.Optimization.sum_tourArcFlow_weight`, `PaperLib.Optimization.sum_tourArcFlow_weight_split`): finiteness of feasible MTZ arc flows, customer visit indicator conservation, and exact objective sum decompositions along `L`.
5. **Non-vacuity and subtour-separation witnesses on `Fin 2` and `Fin 3`** (`PaperLib.Optimization.exists_isMTZTourFlow_fin2`, `PaperLib.Optimization.exists_degreeFlow_not_isMTZTourFlow_fin3`): a concrete 2-customer tour witness and a 3-customer degree-preserving flow (`none → 0 → none` with disconnected 2-cycle `1 ↔ 2`) demonstrating that MTZ constraints are strictly necessary to exclude disconnected subtours.

**Main declarations**

- `PaperLib.Optimization.completeLooplessDigraph`, `PaperLib.Optimization.completeLooplessDigraph_adj`, `PaperLib.Optimization.tourNodes`, `PaperLib.Optimization.isDirectedCycle_none_cons_map_some`
- `PaperLib.Optimization.IsTourArc`, `PaperLib.Optimization.IsTourArc.ne`, `PaperLib.Optimization.IsTourArc.right_unique`, `PaperLib.Optimization.IsTourArc.left_unique`
- `PaperLib.Optimization.tourArcFlow`, `PaperLib.Optimization.isBinary_tourArcFlow`, `PaperLib.Optimization.tourArcFlow_eq_one_iff`, `PaperLib.Optimization.tourArcFlow_eq_zero_iff`, `PaperLib.Optimization.tourArcFlow_self`, `PaperLib.Optimization.tourArcFlow_eq_iff`
- `PaperLib.Optimization.tourOrderPotential`, `PaperLib.Optimization.tourOrderPotential_getElem`, `PaperLib.Optimization.one_le_tourOrderPotential`, `PaperLib.Optimization.tourOrderPotential_le_card`
- `PaperLib.Optimization.IsMTZTourFlow`, `PaperLib.Optimization.isMTZTourFlow_iff_erase`, `PaperLib.Optimization.isMTZTourFlow_tourArcFlow_tourOrderPotential`, `PaperLib.Optimization.IsMTZTourFlow.exists_tourList`, `PaperLib.Optimization.IsMTZTourFlow.existsUnique_tourList`, `PaperLib.Optimization.exists_isMTZTourFlow_iff_exists_tourList`
- `PaperLib.Optimization.finite_isMTZTourFlow_x`, `PaperLib.Optimization.sum_tourArcFlow_out_some`, `PaperLib.Optimization.sum_tourArcFlow_weight`, `PaperLib.Optimization.sum_tourArcFlow_weight_split`
- `PaperLib.Optimization.exists_isMTZTourFlow_fin2`, `PaperLib.Optimization.exists_degreeFlow_not_isMTZTourFlow_fin3`

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.Basic (Miller–Tucker–Zemlin Subtour Elimination and Rooted Directed Tours). (15 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.Basic (Miller–Tucker–Zemlin Subtour Elimination and Rooted Directed Tours). (15 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.Basic (Miller–Tucker–Zemlin Subtour Elimination and Rooted Directed Tours). (15 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.Basic (Miller–Tucker–Zemlin Subtour Elimination and Rooted Directed Tours). (15 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.Basic (Miller–Tucker–Zemlin Subtour Elimination and Rooted Directed Tours). (8 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Pferschy & Staněk 2016](https://doi.org/10.1007/s10100-016-0437-8), *Generating subtour elimination constraints for the TSP from pure integer solutions*; [Padberg & Rinaldi 1991](https://doi.org/10.1137/1033004), *A Branch-and-Cut Algorithm for the Resolution of Large-Scale Symmetric Traveling Salesman Problems*; [Held & Karp 1971](https://doi.org/10.1007/bf01584070), *The traveling-salesman problem and minimum spanning trees: Part II*


### Dantzig–Fulkerson–Johnson Subtour Elimination and Rooted Directed Tours

`PaperLib.Optimization.Combinatorial.SubtourElimination.DantzigFulkersonJohnson` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubtourElimination/DantzigFulkersonJohnson.lean) · 20 public theorems · 1 definitions · 933 lines

Reusable combinatorial optimization infrastructure for Dantzig–Fulkerson–Johnson (DFJ) subtour elimination constraints and rooted directed tours on `Option N` (with depot `none` and customer set `N`), over arbitrary finite types `N`:

1. **DFJ rooted tour flows** (`PaperLib.Optimization.IsDFJTourFlow`, `PaperLib.Optimization.isDFJTourFlow_def`, `PaperLib.Optimization.isDFJTourFlow_iff`): binary loopless arc flows `x : Option N → Option N → ℝ` coupled with vertex-activation variables `u : Option N → ℝ` (`u none ∈ {0, 1}`, `0 ≤ u (some j) ≤ u none`), directed in-degree and out-degree balance `∑ b, x a b = u a` and `∑ a, x a b = u b`, and exponentially many subtour elimination cuts `∑ i ∈ H, ∑ j ∈ H, [i ≠ j] x (some i) (some j) ≤ |H| - 1` over all nonempty customer subsets `H ⊆ N`.
2. **Basic properties and canonical tour flows** (`PaperLib.Optimization.IsDFJTourFlow.eq_zero_of_u_none_eq_zero`, `PaperLib.Optimization.isDFJTourFlow_zero`, `PaperLib.Optimization.isDFJTourFlow_tourArcFlow`): collapse `(x, u) = (0, 0)` when the depot is inactive (`u none = 0`), feasibility of the zero flow `(0, 0)`, and feasibility of canonical tour arc flows `tourArcFlow L` for nonempty duplicate-free customer lists `L`.
3. **Equivalence with MTZ tour flows and unique tour reconstruction** (`PaperLib.Optimization.isDFJTourFlow_iff_exists_isMTZTourFlow`, `PaperLib.Optimization.IsDFJTourFlow.existsUnique_tourList`): exact equivalence when `u none = 1` with Miller–Tucker–Zemlin tour flows `IsMTZTourFlow x p`, proved via permutation 1-factor cycle decomposition (`Digraph.IsOneFactor`, `Digraph.permCycleList`) on the active vertex subtype `{a : Option N // u a = 1}` and ruling out depot-disjoint cycles with DFJ cuts.
4. **Cycle separation for violated DFJ subtour inequalities** (`PaperLib.Optimization.exists_subtour_cycle_of_not_dfj`): under binary, loopless, depot-activation, and directed degree-balance conditions, failure of the DFJ cuts holds if and only if the induced customer digraph `{ Adj i j := x (some i) (some j) = 1 }` contains a directed cycle `C`, and any such cycle's vertex set `C.toFinset` violates the DFJ cut.
5. **Concrete witnesses on `Fin 2` and `Fin 3`** (`PaperLib.Optimization.exists_isDFJTourFlow_fin3`, `PaperLib.Optimization.exists_degreeFlow_not_isDFJTourFlow_fin3`, `PaperLib.Optimization.exists_sumDegree_eq_two_not_directedFlow_fin2`): a 3-customer Hamiltonian DFJ tour witness, a 3-customer degree-balanced flow with a disconnected 2-cycle violating the DFJ cut on `{1, 2}`, and a 2-customer undirected-degree-2 flow satisfying all DFJ cuts while violating directed degree balance.

**Main declarations**

- `PaperLib.Optimization.IsDFJTourFlow`, `PaperLib.Optimization.isDFJTourFlow_def`, `PaperLib.Optimization.isDFJTourFlow_iff`
- `PaperLib.Optimization.IsDFJTourFlow.isBinary`, `PaperLib.Optimization.IsDFJTourFlow.self_eq_zero`, `PaperLib.Optimization.IsDFJTourFlow.isBinary_u_none`, `PaperLib.Optimization.IsDFJTourFlow.u_some_nonneg`, `PaperLib.Optimization.IsDFJTourFlow.u_some_le_u_none`, `PaperLib.Optimization.IsDFJTourFlow.sum_out_eq`, `PaperLib.Optimization.IsDFJTourFlow.sum_in_eq`, `PaperLib.Optimization.IsDFJTourFlow.dfj_cut`, `PaperLib.Optimization.IsDFJTourFlow.isBinary_u`
- `PaperLib.Optimization.IsDFJTourFlow.eq_zero_of_u_none_eq_zero`, `PaperLib.Optimization.isDFJTourFlow_zero`, `PaperLib.Optimization.isDFJTourFlow_tourArcFlow`
- `PaperLib.Optimization.isDFJTourFlow_iff_exists_isMTZTourFlow`, `PaperLib.Optimization.IsDFJTourFlow.existsUnique_tourList`
- `PaperLib.Optimization.exists_subtour_cycle_of_not_dfj`
- `PaperLib.Optimization.exists_isDFJTourFlow_fin3`, `PaperLib.Optimization.exists_degreeFlow_not_isDFJTourFlow_fin3`, `PaperLib.Optimization.exists_sumDegree_eq_two_not_directedFlow_fin2`

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.DantzigFulkersonJohnson (Dantzig–Fulkerson–Johnson Subtour Elimination and Rooted Directed Tours). (15 declarations; Padberg & Rinaldi 1991; Held & Karp 1971; Pferschy & Staněk 2016)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.DantzigFulkersonJohnson (Dantzig–Fulkerson–Johnson Subtour Elimination and Rooted Directed Tours). (5 declarations; Padberg & Rinaldi 1991; Held & Karp 1971; Pferschy & Staněk 2016)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Padberg & Rinaldi 1991](https://doi.org/10.1137/1033004), *A Branch-and-Cut Algorithm for the Resolution of Large-Scale Symmetric Traveling Salesman Problems*; [Pferschy & Staněk 2016](https://doi.org/10.1007/s10100-016-0437-8), *Generating subtour elimination constraints for the TSP from pure integer solutions*; [Held & Karp 1971](https://doi.org/10.1007/bf01584070), *The traveling-salesman problem and minimum spanning trees: Part II*


### Miller–Tucker–Zemlin and Dantzig–Fulkerson–Johnson Subtour Elimination

`PaperLib.Optimization.Combinatorial.SubtourElimination.MTZ` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SubtourElimination/MTZ.lean) · 58 public theorems · 8 definitions · 900 lines

Reusable combinatorial optimization theory for Miller–Tucker–Zemlin (MTZ) node-potential orderings and Dantzig–Fulkerson–Johnson (DFJ) subtour-elimination inequalities on directed arc matrices `z : V → V → ℝ`:

1. **Predicates and elementary properties**:
- `PaperLib.Optimization.IsMtzOrdered`: finite-vertex MTZ potential system `s u - s v + |V| * z u v ≤ |V| - 1` (`u ≠ v`) with `0 ≤ s u ≤ |V| - 1`, together with its arc-reversal duality (`PaperLib.Optimization.IsMtzOrdered.reverse`).
- `PaperLib.Optimization.IsSubtourFree`: DFJ subtour-elimination inequalities `∑ u ∈ S, ∑ v ∈ S, z u v ≤ |S| - 1` over all nonempty finite vertex subsets `S : Finset V`.
- `PaperLib.Optimization.IsDirectedCycle` and `PaperLib.Optimization.IsSimpleDirectedCycle`: directed cycle predicates on vertex lists `L : List V`, with elementary cycle-simplification extraction (`PaperLib.Optimization.IsDirectedCycle.exists_simple`).
2. **Cycle elimination and MTZ soundness**:
- `PaperLib.Optimization.IsMtzOrdered.no_directed_cycle`, `PaperLib.Optimization.IsMtzOrdered.no_directed_cycle_of_adj_ne`, `PaperLib.Optimization.IsMtzOrdered.no_directed_cycle_of_nodup`: potential-telescoping elimination of directed cycles.
- `PaperLib.Optimization.IsSubtourFree.no_directed_cycle`: elimination of directed cycles for nonnegative subtour-free matrices.
- `PaperLib.Optimization.IsMtzOrdered.isSubtourFree` and `PaperLib.Optimization.IsMtzOrdered.isSubtourFree_of_inDegree_le_one`: extremal-vertex proof that MTZ ordering together with looplessness and unit out-degree (or unit in-degree) bounds implies `IsSubtourFree z`.
3. **Transitive-predecessor rank and MTZ completeness**:
- `PaperLib.Optimization.predecessorCount`, `PaperLib.Optimization.predecessorCount_lt_card`, `PaperLib.Optimization.isMtzOrdered_predecessorCount`: explicit rank in `Fin (Fintype.card V)` constructing an integer-valued MTZ ordering on any acyclic binary arc matrix.
- `PaperLib.Optimization.exists_isMtzOrdered_of_isSubtourFree`, `PaperLib.Optimization.exists_fin_isMtzOrdered_of_isSubtourFree`, `PaperLib.Optimization.isSubtourFree_iff_exists_isMtzOrdered`, and `PaperLib.Optimization.isSubtourFree_iff_exists_isMtzOrdered_of_inDegree`.
4. **Explicit chain-arc construction and sharpness witnesses**:
- `PaperLib.Optimization.IsChainArc`, `PaperLib.Optimization.chainArc`, `PaperLib.Optimization.chainOrder`, `PaperLib.Optimization.isMtzOrdered_of_chain`, `PaperLib.Optimization.isSubtourFree_of_chain`.
- Sharpness and LP-relaxation gap witnesses on `Fin 2` and `Fin 3` separating out-degree bounds, looplessness, `2`-cycle subtours, and binary integrality.

**Main declarations**

- `PaperLib.Optimization.IsMtzOrdered`, `PaperLib.Optimization.IsSubtourFree`, `PaperLib.Optimization.IsDirectedCycle`, `PaperLib.Optimization.IsSimpleDirectedCycle`, `PaperLib.Optimization.IsMtzOrdered.reverse`.
- `PaperLib.Optimization.IsMtzOrdered.no_directed_cycle_of_adj_ne`, `PaperLib.Optimization.IsMtzOrdered.no_directed_cycle`, `PaperLib.Optimization.IsMtzOrdered.no_directed_cycle_of_nodup`, `PaperLib.Optimization.IsSubtourFree.no_directed_cycle`.
- `PaperLib.Optimization.IsMtzOrdered.isSubtourFree`, `PaperLib.Optimization.IsMtzOrdered.isSubtourFree_of_inDegree_le_one`.
- `PaperLib.Optimization.predecessorCount`, `PaperLib.Optimization.exists_fin_isMtzOrdered_of_isSubtourFree`, `PaperLib.Optimization.exists_isMtzOrdered_of_isSubtourFree`, `PaperLib.Optimization.isSubtourFree_iff_exists_isMtzOrdered`, `PaperLib.Optimization.isSubtourFree_iff_exists_isMtzOrdered_of_inDegree`.
- `PaperLib.Optimization.IsChainArc`, `PaperLib.Optimization.chainArc`, `PaperLib.Optimization.chainOrder`, `PaperLib.Optimization.isMtzOrdered_of_chain`, `PaperLib.Optimization.isSubtourFree_of_chain`.

**Literature-linked results**

- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.MTZ (Miller–Tucker–Zemlin and Dantzig–Fulkerson–Johnson Subtour Elimination). (15 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.MTZ (Miller–Tucker–Zemlin and Dantzig–Fulkerson–Johnson Subtour Elimination). (15 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.MTZ (Miller–Tucker–Zemlin and Dantzig–Fulkerson–Johnson Subtour Elimination). (15 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)
- *theorem, close match* — Proved theorems, bounds, and optimality properties in SubtourElimination.MTZ (Miller–Tucker–Zemlin and Dantzig–Fulkerson–Johnson Subtour Elimination). (13 declarations; Pferschy & Staněk 2016; Padberg & Rinaldi 1991; Held & Karp 1971)

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Pferschy & Staněk 2016](https://doi.org/10.1007/s10100-016-0437-8), *Generating subtour elimination constraints for the TSP from pure integer solutions*; [Padberg & Rinaldi 1991](https://doi.org/10.1137/1033004), *A Branch-and-Cut Algorithm for the Resolution of Large-Scale Symmetric Traveling Salesman Problems*; [Held & Karp 1971](https://doi.org/10.1007/bf01584070), *The traveling-salesman problem and minimum spanning trees: Part II*


### Supermodular Set Functions, Complement Duality, and Set-System Minimality

`PaperLib.Optimization.Combinatorial.Supermodular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/Supermodular.lean) · 37 public theorems · 5 definitions · 498 lines

This module develops foundational theory for supermodular set functions (reusing the canonical lattice supermodularity predicate `PaperLib.Optimization.PseudoBoolean.IsSupermodular`), complement duality between submodular and supermodular set functions, zero-shift normalization, and subset-minimal versus cardinally-minimal members of finite set systems:

1. **Supermodular set functions, sign duality, and increasing marginal returns**: `Optimization.isSupermodular_finsetSum`, sign duality `Optimization.isSupermodular_iff_isSubmodular_neg` and `Optimization.isSubmodular_iff_isSupermodular_neg` with `TauCeti.IsSubmodular` over any preordered abelian group, `Optimization.marginalReturn_le_of_subset_of_isSupermodular`, and the increasing-marginal-returns characterization `Optimization.isSupermodular_iff_marginalReturn_monotone`.
2. **Complement duality**: `Optimization.complDual`, involution `Optimization.complDual_complDual`, monotonicity preservation `Optimization.monotone_complDual_iff`, and exact duality equivalences `Optimization.isSubmodular_complDual_iff`, `Optimization.isSupermodular_complDual_iff`, and `Optimization.isPolymatroidFn_complDual_iff` over any preordered abelian group.
3. **Set-system minimality on `Finset E`**: `Optimization.IsSubsetMinimal`, `Optimization.IsCardinallyMinimal`, `Optimization.IsCardinallyMinimal.isSubsetMinimal`, existence theorems `Optimization.exists_isCardinallyMinimal`, `Optimization.exists_isSubsetMinimal`, and `Optimization.exists_isSubsetMinimal_subset`, and the single-element-deletion criterion `Optimization.isSubsetMinimal_le_iff_erase_of_monotone` for monotone threshold predicates.
4. **Zero-shift normalization**: `Optimization.shiftZero`, preservation of marginal returns, monotonicity, submodularity, and supermodularity over any preordered abelian group.
5. **Non-vacuity witnesses**: a monotone supermodular real set function on `Fin 2` and a monotone set system on `Fin 3` separating subset-minimality from cardinal minimality.

**Main declarations**

- `Optimization.isSupermodular_finsetSum`, `Optimization.isSupermodular_iff_isSubmodular_neg`, `Optimization.isSubmodular_iff_isSupermodular_neg`, `Optimization.marginalReturn_le_of_subset_of_isSupermodular`, `Optimization.isSupermodular_iff_marginalReturn_monotone`: modular additive set functions, sign duality with `TauCeti.IsSubmodular`, and increasing marginal returns.
- `Optimization.complDual`, `Optimization.complDual_complDual`, `Optimization.monotone_complDual_iff`, `Optimization.isSubmodular_complDual_iff`, `Optimization.isSupermodular_complDual_iff`, `Optimization.isPolymatroidFn_complDual_iff`: complement duality on finite ground sets.
- `Optimization.IsSubsetMinimal`, `Optimization.IsCardinallyMinimal`, `Optimization.IsCardinallyMinimal.isSubsetMinimal`, `Optimization.exists_isCardinallyMinimal`, `Optimization.exists_isSubsetMinimal`, `Optimization.exists_isSubsetMinimal_subset`, `Optimization.isSubsetMinimal_le_iff_erase_of_monotone`: set-system minimality.
- `Optimization.shiftZero`, `Optimization.marginalReturn_shiftZero`, `Optimization.monotone_shiftZero_iff`, `Optimization.isSubmodular_shiftZero_iff`, `Optimization.isSupermodular_shiftZero_iff`: zero-shift normalization.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Topkis 1978](https://doi.org/10.1287/opre.26.2.305), *Minimizing a Submodular Function on a Lattice*


### Supermodular Set Functions, Complement Duality, Set Reductions, and Extreme Points

`PaperLib.Optimization.Combinatorial.SupermodularExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/SupermodularExt.lean) · 76 public theorems · 11 definitions · 1,007 lines

Complement duality ($f^\#(A) = f(E) - f(E \setminus A)$) for submodular and supermodular (`PaperLib.GeneralizedPermutahedron.IsSupermodular`) set functions, supermodular polyhedra $SP(g)$ and base polyhedra $B'(g) = B(f^\#)$, tight-set uncrossing, real and integral base domination, upper/lower set reductions $f^v$ and $g^v$ (Fujishige 2005, Theorem 3.3), compactness, extreme-point characterization $\mathrm{ext}(B(f)) = \{y^\sigma\}$ and integrality (Fujishige--Tomizawa 1983, Theorem 3.4), and `Fin 2` witnesses under standard Lean axioms.

**Main declarations**

- `Optimization.dualSetFn`, `Optimization.supermodularPolyhedron`, `Optimization.supermodularBasePolyhedron`, `Optimization.basePolyhedron_eq_supermodularBasePolyhedron_dualSetFn`, `Optimization.isTightSet_union_and_inter_of_isSupermodular`, `Optimization.intVectors`, `Optimization.exists_mem_basePolyhedron_ge`, `Optimization.exists_mem_basePolyhedron_ge_of_mem_intVectors`, `Optimization.exists_mem_supermodularBasePolyhedron_le`, `Optimization.exists_mem_supermodularBasePolyhedron_le_of_mem_intVectors`, `Optimization.setReduction`, `Optimization.isSubmodular_setReduction`, `Optimization.extendedPolymatroid_setReduction`, `Optimization.extendedPolymatroid_setReduction_inter_intVectors`, `Optimization.supermodularReduction`, `Optimization.isSupermodular_supermodularReduction`, `Optimization.supermodularPolyhedron_supermodularReduction`, `Optimization.supermodularPolyhedron_supermodularReduction_inter_intVectors`, `Optimization.isCompact_supermodularBasePolyhedron`, `Optimization.mem_basePolyhedron_extremePoints_iff`, `Optimization.exists_perm_greedyVec_of_mem_extremePoints_basePolyhedron`, `Optimization.basePolyhedron_eq_convexHull_greedyVec`, `Optimization.extremePoints_basePolyhedron_subset_intVectors`, `Optimization.basePolyhedron_inter_intVectors_eq_convexHull_inter_intVectors`.

**Sources**: [Fujishige 2005](https://doi.org/10.1016/s0167-5060(05)x8001-3), *Submodular Functions and Optimization*; [Murota 2003](https://doi.org/10.1137/1.9780898718508), *Discrete Convex Analysis*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Fujishige & Tomizawa 1983](https://doi.org/10.15807/jorsj.26.309), *A note on submodular functions on distributive lattices*


### Quadrangle Inequality, Monge Matrices, and Total Monotonicity

`PaperLib.Optimization.Combinatorial.TotallyMonotone` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TotallyMonotone.lean) · 27 public theorems · 5 definitions · 377 lines

This module develops the general order-theoretic and algebraic infrastructure for quadrangle inequalities (Yao, 1980), Monge matrices, and totally monotone matrices for row minimization over an arbitrary ordered commutative additive monoid `α`:

1. **Quadrangle inequality and Monge property**: `IsQuadrangle` (`w a c + w b d ≤ w a d + w b c` for `a ≤ b ≤ c ≤ d`), `IsMonge` (`M r₁ c₁ + M r₂ c₂ ≤ M r₁ c₂ + M r₂ c₁` for `r₁ ≤ r₂`, `c₁ ≤ c₂`), row/column potential shift invariance (`IsQuadrangle.add_potential`, `IsMonge.add_row_col`), and monotone pullback preservation.
2. **Total monotonicity and DP matrix padding**: `IsTotallyMonotoneMin` (`r₁ < r₂ → c₁ < c₂ → M r₂ c₁ ≤ M r₂ c₂ → M r₁ c₁ ≤ M r₁ c₂`), the bridge `IsMonge.isTotallyMonotoneMin`, and the `WithTop α` dynamic programming matrix `dpMatrix dp w kMin` (lower-triangular in `(j, k)` coordinates via `k ≤ j`, indexing upper-triangular entries `w k j`) proving `IsQuadrangle.isTotallyMonotoneMin_dpMatrix`.
3. **Leftmost row minima**: `IsLeftmostRowMin`, uniqueness (`IsLeftmostRowMin.eq`), existence on nonempty column lists (`exists_isLeftmostRowMin`), sublist restriction (`IsLeftmostRowMin.of_sublist`), and row-index monotonicity for totally monotone matrices (`IsTotallyMonotoneMin.leftmost_rowMin_mono`).
4. **Non-vacuity and separation witnesses**: explicit finite witnesses exhibiting a `Fin 3 × Fin 3` Monge/quadrangle cost matrix (`exists_isQuadrangle_matrix`) and a `Fin 2 × Fin 2` matrix whose leftmost row minima decrease and which therefore fails total monotonicity (`exists_not_isTotallyMonotoneMin`).

**Main declarations**

- `Optimization.IsQuadrangle`, `Optimization.isQuadrangle_def`, `Optimization.isQuadrangle_iff`
- `Optimization.IsMonge`, `Optimization.isMonge_def`, `Optimization.isMonge_iff`, `Optimization.IsMonge.toIsQuadrangle`, `Optimization.IsMonge.add_row_col`
- `Optimization.IsTotallyMonotoneMin`, `Optimization.isTotallyMonotoneMin_def`, `Optimization.isTotallyMonotoneMin_iff`, `Optimization.IsTotallyMonotoneMin.lt_of_lt`, `Optimization.IsMonge.isTotallyMonotoneMin`
- `Optimization.dpMatrix`, `Optimization.dpMatrix_def`, `Optimization.dpMatrix_apply`, `Optimization.IsQuadrangle.isTotallyMonotoneMin_dpMatrix`
- `Optimization.IsLeftmostRowMin`, `Optimization.isLeftmostRowMin_def`, `Optimization.isLeftmostRowMin_iff`, `Optimization.IsLeftmostRowMin.eq`, `Optimization.IsLeftmostRowMin.of_sublist`, `Optimization.IsTotallyMonotoneMin.leftmost_rowMin_mono`, `Optimization.exists_isLeftmostRowMin`
- `Optimization.exists_isQuadrangle_matrix`, `Optimization.exists_not_isTotallyMonotoneMin`

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Yao 1980](https://doi.org/10.1145/800141.804691), *Efficient dynamic programming using quadrangle inequalities*; [Aggarwal, Klawe, Moran et al. 1987](https://doi.org/10.1007/bf01840359), *Geometric applications of a matrix-searching algorithm*; [Burkard, Klinz & Rudolf 1996](https://doi.org/10.1016/0166-218x(95)00103-x), *Perspectives of Monge properties in optimization*


### Static Traffic Assignment: Feasible Flows, Wardrop Equilibrium, and Congestion Gaps

`PaperLib.Optimization.Combinatorial.TrafficAssignment.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TrafficAssignment/Basic.lean) · 58 public theorems · 11 definitions · 823 lines

Reusable infrastructure for static multi-commodity traffic assignment on explicit directed multigraphs (`TauCeti.SimplePath`, `TauCeti.Assignment`), all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), covering:

1. **Feasible multi-commodity path flows**: `IsFeasiblePathFlow`, `feasiblePathFlowSet`, convexity, closedness, compactness, and exact reachability-and-demand nonemptiness.
2. **Induced link flows**: `inducedLinkFlow` via `TauCeti.totalArcFlow` and `TauCeti.pathFlowToArc`, together with nonnegativity, linearity, and continuity.
3. **Travel times and Wardrop user equilibrium**: `linkTravelTime`, `pathTravelTime`, `minPathTravelTime`, `IsWardropEquilibrium`, and the shortest-path travel-time equality characterization under nonnegative link costs.
4. **System travel time, gaps, and BPR latencies**: `totalSystemTravelTime`, `shortestPathTravelTime`, `tapGap`, `relativeGap`, path-sum decomposition, nonnegativity, exact zero-gap equilibrium characterizations, and bridge lemmas for `Optimization.bprLatency`.

**Main definitions**

- `PaperLib.TrafficAssignment.IsFeasiblePathFlow`, `PaperLib.TrafficAssignment.feasiblePathFlowSet`, `PaperLib.TrafficAssignment.inducedLinkFlow`, `PaperLib.TrafficAssignment.linkTravelTime`, `PaperLib.TrafficAssignment.pathTravelTime`, `PaperLib.TrafficAssignment.minPathTravelTime`, `PaperLib.TrafficAssignment.IsWardropEquilibrium`, `PaperLib.TrafficAssignment.shortestPathTravelTime`, `PaperLib.TrafficAssignment.totalSystemTravelTime`, `PaperLib.TrafficAssignment.tapGap`, `PaperLib.TrafficAssignment.relativeGap`.

**Main results**

- `PaperLib.TrafficAssignment.nonempty_simplePath_iff_nonempty_arrowWalk`, `PaperLib.TrafficAssignment.convex_feasiblePathFlowSet`, `PaperLib.TrafficAssignment.isClosed_feasiblePathFlowSet`, `PaperLib.TrafficAssignment.isCompact_feasiblePathFlowSet`, `PaperLib.TrafficAssignment.nonempty_feasiblePathFlowSet_iff`.
- `PaperLib.TrafficAssignment.inducedLinkFlow_nonneg`, `PaperLib.TrafficAssignment.inducedLinkFlow_add`, `PaperLib.TrafficAssignment.inducedLinkFlow_smul`, `PaperLib.TrafficAssignment.continuous_inducedLinkFlow`.
- `PaperLib.TrafficAssignment.minPathTravelTime_le_pathTravelTime`, `PaperLib.TrafficAssignment.exists_simplePath_pathTravelTime_eq_minPathTravelTime`, `PaperLib.TrafficAssignment.isWardropEquilibrium_iff_eq_minPathTravelTime`.
- `PaperLib.TrafficAssignment.totalSystemTravelTime_inducedLinkFlow_eq_sum_path`, `PaperLib.TrafficAssignment.shortestPathTravelTime_le_totalSystemTravelTime`, `PaperLib.TrafficAssignment.tapGap_nonneg`, `PaperLib.TrafficAssignment.tapGap_eq_zero_iff_isWardropEquilibrium`, `PaperLib.TrafficAssignment.relativeGap_eq_div_sub_one`, `PaperLib.TrafficAssignment.relativeGap_nonneg`, `PaperLib.TrafficAssignment.relativeGap_eq_zero_iff_isWardropEquilibrium`.
- `PaperLib.TrafficAssignment.bprLatency_nonneg`, `PaperLib.TrafficAssignment.bprLatency_pos`, `PaperLib.TrafficAssignment.continuous_bprLatency`, `PaperLib.TrafficAssignment.strictMonoOn_bprLatency`.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*; [Carlier, Jimenez & Santambrogio 2008](https://doi.org/10.1137/060672832), *Optimal Transportation with Traffic Congestion and Wardrop Equilibria*; [Paccagnan, Gentile, Parise et al. 2018](https://doi.org/10.1109/tac.2018.2849946), *Nash and Wardrop Equilibria in Aggregative Games With Coupling Constraints*


### Beckmann Potential Functions, Convexity, and Variational Derivative

`PaperLib.Optimization.Combinatorial.TrafficAssignment.Beckmann` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TrafficAssignment/Beckmann.lean) · 18 public theorems · 2 definitions · 509 lines

Beckmann potential integration and first-order optimality theory for static multi-commodity traffic assignment, all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Link potentials**: `beckmannLinkPotential costFn e x = ∫ y in (0 : ℝ)..x, costFn e y`, continuity on `[0, ∞)` under `ContinuousOn (costFn e) (Set.Ici 0)`, the exact integral first-order monotonicity inequality `mul_sub_le_beckmannLinkPotential_sub` (and strict `<` counterpart `mul_sub_lt_beckmannLinkPotential_sub`), and convexity / strict convexity on `[0, ∞)`.
2. **Beckmann objective and directional variational derivative**: `beckmannObj`, continuity and convexity on nonnegative link flows and on `feasiblePathFlowSet`, summed first-order inequalities, the right-directional slope limit along feasible segments `h + ε • (h' - h)`, and variational inequality satisfied by every feasible Beckmann minimizer.

**Main definitions**

- `PaperLib.TrafficAssignment.beckmannLinkPotential`, `PaperLib.TrafficAssignment.beckmannObj`.

**Main results**

- `PaperLib.TrafficAssignment.beckmannLinkPotential_def`, `PaperLib.TrafficAssignment.beckmannLinkPotential_zero`, `PaperLib.TrafficAssignment.continuousOn_beckmannLinkPotential_Ici`, `PaperLib.TrafficAssignment.mul_sub_le_beckmannLinkPotential_sub`, `PaperLib.TrafficAssignment.mul_sub_lt_beckmannLinkPotential_sub`, `PaperLib.TrafficAssignment.convexOn_beckmannLinkPotential_Ici`, `PaperLib.TrafficAssignment.strictConvexOn_beckmannLinkPotential_Ici`, `PaperLib.TrafficAssignment.tendsto_beckmannLinkPotential_segment_slope`.
- `PaperLib.TrafficAssignment.beckmannObj_def`, `PaperLib.TrafficAssignment.beckmannObj_zero`, `PaperLib.TrafficAssignment.continuousOn_beckmannObj`, `PaperLib.TrafficAssignment.continuousOn_beckmannObj_inducedLinkFlow`, `PaperLib.TrafficAssignment.convexOn_beckmannObj`, `PaperLib.TrafficAssignment.convexOn_beckmannObj_inducedLinkFlow`, `PaperLib.TrafficAssignment.sum_cost_mul_sub_le_beckmannObj_sub`, `PaperLib.TrafficAssignment.sum_cost_mul_sub_lt_beckmannObj_sub`, `PaperLib.TrafficAssignment.tendsto_beckmannObj_segment_slope`, `PaperLib.TrafficAssignment.variationalInequality_of_isMinOn_beckmannObj`.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Rockafellar 1970](https://doi.org/10.1515/9781400873173), *Convex Analysis*; [Carlier, Jimenez & Santambrogio 2008](https://doi.org/10.1137/060672832), *Optimal Transportation with Traffic Congestion and Wardrop Equilibria*; [Paccagnan, Gentile, Parise et al. 2018](https://doi.org/10.1109/tac.2018.2849946), *Nash and Wardrop Equilibria in Aggregative Games With Coupling Constraints*


### Wardrop–Beckmann Equivalence, Existence, and Link-Flow Uniqueness

`PaperLib.Optimization.Combinatorial.TrafficAssignment.Equilibrium` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TrafficAssignment/Equilibrium.lean) · 7 public theorems · 0 definitions · 328 lines

Main optimization theorems for static multi-commodity traffic assignment:

1. **Wardrop–Beckmann equivalence**: `isWardropEquilibrium_iff_variationalInequality` and `isMinOn_beckmannObj_iff_isWardropEquilibrium` (under `ContinuousOn` and `MonotoneOn` link latencies on `[0, ∞)`).
2. **Existence**: `exists_isMinOn_beckmannObj` and `exists_isWardropEquilibrium` under nonnegative demands, reachability for positive demands, and `ContinuousOn` link latencies on `[0, ∞)`.
3. **Link-flow uniqueness**: `inducedLinkFlow_eq_of_isMinOn_beckmannObj` and `inducedLinkFlow_eq_of_isWardropEquilibrium` under `ContinuousOn` and `StrictMonoOn` link latencies on `[0, ∞)`.

**Main declarations**

- `PaperLib.TrafficAssignment.sum_cost_mul_sub_inducedLinkFlow_eq`, `PaperLib.TrafficAssignment.isWardropEquilibrium_iff_variationalInequality`, `PaperLib.TrafficAssignment.isMinOn_beckmannObj_iff_isWardropEquilibrium`.
- `PaperLib.TrafficAssignment.exists_isMinOn_beckmannObj`, `PaperLib.TrafficAssignment.exists_isWardropEquilibrium`.
- `PaperLib.TrafficAssignment.inducedLinkFlow_eq_of_isMinOn_beckmannObj`, `PaperLib.TrafficAssignment.inducedLinkFlow_eq_of_isWardropEquilibrium`.

**Sources**: [Facchinei & Pang 2004](https://doi.org/10.1007/b97544), *Finite-Dimensional Variational Inequalities and Complementarity Problems*; [Kinderlehrer & Stampacchia 2000](https://doi.org/10.1137/1.9780898719451), *An Introduction to Variational Inequalities and Their Applications*; [Carlier, Jimenez & Santambrogio 2008](https://doi.org/10.1137/060672832), *Optimal Transportation with Traffic Congestion and Wardrop Equilibria*; [Paccagnan, Gentile, Parise et al. 2018](https://doi.org/10.1109/tac.2018.2849946), *Nash and Wardrop Equilibria in Aggregative Games With Coupling Constraints*


### Traveling Salesman Tour Weights, Path-to-Cycle Reduction, and Jonker–Volgenant Reduction

`PaperLib.Optimization.Combinatorial.TravelingSalesman` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TravelingSalesman.lean) · 87 public theorems · 15 definitions · 1,460 lines

Reusable combinatorial optimization infrastructure for ATSP and STSP on `Digraph V` and `SimpleGraph V` over an ordered commutative monoid `W`:

1. **Directed path and cycle weights** (`directedPathWeight`, `directedCycleWeight`): append/map laws, cyclic rotation invariance, order bounds, and `(⊤ : Digraph V)` vs `(⊤ : Digraph V).loopless` Hamiltonian cycle equivalence.
2. **Vertex-anchored path-to-circuit reduction** (`zeroIncomingWeight`): exact equivalence `exists_directedCycle_weight_eq_iff_directedPath`.
3. **Undirected walk weights and Jonker–Volgenant (1983/1986) reduction** (`simpleWalkWeight`, `jvWeight`, `jvCycle`): walk weights via `Walk.darts`, symmetric `V ⊕ V` weights, alternating cycles `jvCycle`, dart-count structure, and optimality equivalence for nonnegative and shifted signed costs.
4. **Non-vacuity witnesses on `Fin 3`** (`tspWitnessCost`, `jvCycle_tspWitnessCost_opt_isMin`).

**Main declarations**

- `Optimization.directedPathWeight`, `Optimization.directedCycleWeight`, `Optimization.directedCycleWeight_rotate`, `Optimization.isDirectedCycle_top_loopless_iff`
- `Optimization.zeroIncomingWeight`, `Optimization.exists_directedCycle_weight_eq_iff_directedPath`
- `Optimization.simpleWalkWeight`, `Optimization.jvWeight`, `Optimization.jvCycle`, `Optimization.jvCycle_isHamiltonianCycle`, `Optimization.simpleWalkWeight_jvCycle`
- `Optimization.jvLLCount`, `Optimization.jvRRCount`, `Optimization.jvLRCount`, `Optimization.jvRLCount`, `Optimization.jvMatchCount`, `Optimization.jvCrossNonMatchCount`, `Optimization.jv_hamiltonianCycle_structure`, `Optimization.jv_matching_orientation_and_cycle_of_matchCount_eq`, `Optimization.jv_weight_ge_of_matchCount_lt`, `Optimization.jv_weight_ge_of_llCount_pos`
- `Optimization.jv_exists_walk_weight_eq_iff`, `Optimization.jv_directedCycle_min_of_hamiltonianCycle_min`, `Optimization.jvCycle_isMin_of_directedCycle_isMin`, `Optimization.jv_shifted_exists_walk_weight_eq_iff`, `Optimization.jv_shifted_directedCycle_min_of_hamiltonianCycle_min`, `Optimization.jvCycle_shifted_isMin_of_directedCycle_isMin`
- `Optimization.tspWitnessCost`, `Optimization.jvCycle_tspWitnessCost_opt_isMin`, `Optimization.directedCycleWeight_zeroIncomingWeight_tspWitnessCost`

**Sources**: [Applegate, Bixby, Chvátal & Cook 2006](https://zbmath.org/?q=an:1130.90036), *The Traveling Salesman Problem: A Computational Study*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Jonker & Volgenant 1983](https://doi.org/10.1016/0167-6377(83)90048-2), *Transforming asymmetric into symmetric traveling salesman problems*


### Path Traveling Salesman Problem: Cutset ILP, Path Bijections, and Tour Reduction

`PaperLib.Optimization.Combinatorial.TravelingSalesman.Path` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TravelingSalesman/Path.lean) · 75 public theorems · 11 definitions · 1,389 lines

This module develops the cutset integer linear programming (ILP) formulation and continuous LP relaxation of the asymmetric Path Traveling Salesman Problem (Path-TSP) with prescribed start vertex `v₀` and end vertex `v_d` on finite vertex types `V`, built on `Matrix V V R`, `PaperLib.UnitCommitment.IsBinaryMatrix`, `PaperLib.UnitCommitment.IsUnitBoxMatrix`, `Digraph.IsDirectedPathFromTo`, and `PaperLib.Optimization.Combinatorial.TravelingSalesman.Tour`.

**Main declarations**

- **Feasibility predicates and matrix encodings**: `PaperLib.Optimization.TravelingSalesman.SatisfiesPathDegree`, `PaperLib.Optimization.TravelingSalesman.SatisfiesPathOutCutset`, `PaperLib.Optimization.TravelingSalesman.SatisfiesPathInCutset`, `PaperLib.Optimization.TravelingSalesman.IsPathLPFeasible`, `PaperLib.Optimization.TravelingSalesman.IsPathILPFeasible`, `PaperLib.Optimization.TravelingSalesman.closePathWithReturnArc`, `PaperLib.Optimization.TravelingSalesman.pathToMatrix`, `PaperLib.Optimization.TravelingSalesman.pathListCost`.
- **Path cut-flow algebra, cutset equivalence, and loop exclusion**: `PaperLib.Optimization.TravelingSalesman.path_cut_flow_sub_eq_of_satisfiesPathDegree`, `PaperLib.Optimization.TravelingSalesman.path_cut_flow_diff_of_satisfiesPathDegree`, `PaperLib.Optimization.TravelingSalesman.satisfiesPathOutCutset_iff_satisfiesPathInCutset`, `PaperLib.Optimization.TravelingSalesman.hasZeroDiagonal_of_satisfiesPathOutCutset`, `PaperLib.Optimization.TravelingSalesman.not_isPathLPFeasible_of_eq`, `PaperLib.Optimization.TravelingSalesman.not_isPathILPFeasible_of_eq`.
- **Return-arc bijection with Tour-TSP**: `PaperLib.Optimization.TravelingSalesman.IsPathLPFeasible.isTourLPFeasible_closePath`, `PaperLib.Optimization.TravelingSalesman.isPathLPFeasible_iff_isTourLPFeasible_closePath`, `PaperLib.Optimization.TravelingSalesman.isPathILPFeasible_iff_isTourILPFeasible_closePath`, `PaperLib.Optimization.TravelingSalesman.tourCost_closePathWithReturnArc`.
- **Hamiltonian directed-path bijection**: `PaperLib.Optimization.TravelingSalesman.tourCost_pathToMatrix`, `PaperLib.Optimization.TravelingSalesman.isPathILPFeasible_pathToMatrix`, `PaperLib.Optimization.TravelingSalesman.existsUnique_directedPathFromTo_of_isPathILPFeasible`, `PaperLib.Optimization.TravelingSalesman.isPathILPFeasible_iff_exists_directedPathFromTo`.
- **Existence, attainment, LP lower bound, and finite separation witnesses**: `PaperLib.Optimization.TravelingSalesman.exists_isPathILPFeasible_of_ne`, `PaperLib.Optimization.TravelingSalesman.exists_isMinOn_pathCost_ilp`, `PaperLib.Optimization.TravelingSalesman.exists_optimal_directedPathFromTo`, `PaperLib.Optimization.TravelingSalesman.IsPathILPFeasible.isPathLPFeasible`, `PaperLib.Optimization.TravelingSalesman.convex_isPathLPFeasible`, `PaperLib.Optimization.TravelingSalesman.bddBelow_image_pathCost_isPathLPFeasible`, `PaperLib.Optimization.TravelingSalesman.pathLPOptVal_le_pathILPOptVal`, `PaperLib.Optimization.TravelingSalesman.fin3PathCostMatrix`, `PaperLib.Optimization.TravelingSalesman.isPathILPFeasible_fin3Path`, `PaperLib.Optimization.TravelingSalesman.fin3Path_optimal_of_isPathLPFeasible`, `PaperLib.Optimization.TravelingSalesman.fin4PathSubtourMatrix`, `PaperLib.Optimization.TravelingSalesman.fin4PathBlockCostMatrix`, `PaperLib.Optimization.TravelingSalesman.satisfiesPathDegree_fin4PathSubtourMatrix`, `PaperLib.Optimization.TravelingSalesman.not_satisfiesPathOutCutset_fin4PathSubtourMatrix`, `PaperLib.Optimization.TravelingSalesman.tourCost_fin4PathSubtourMatrix_lt_of_isPathILPFeasible`, `PaperLib.Optimization.TravelingSalesman.exists_isPathILPFeasible_fin4PathBlockCost_eq_five`.

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Padberg & Rinaldi 1991](https://doi.org/10.1137/1033004), *A Branch-and-Cut Algorithm for the Resolution of Large-Scale Symmetric Traveling Salesman Problems*; [Padberg & Rinaldi 1987](https://doi.org/10.1016/0167-6377(87)90002-2), *Optimization of a 532-city symmetric traveling salesman problem by branch and cut*; [Kruskal 1956](https://doi.org/10.1090/s0002-9939-1956-0078686-7), *On the shortest spanning subtree of a graph and the traveling salesman problem*


### Tour Traveling Salesman Problem: Cutset ILP, Cycle Bijections, and LP Relaxation

`PaperLib.Optimization.Combinatorial.TravelingSalesman.Tour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TravelingSalesman/Tour.lean) · 89 public theorems · 13 definitions · 1,398 lines

This module develops the Dantzig–Fulkerson–Johnson cutset integer linear programming (ILP) formulation and continuous linear programming (LP) relaxation of the asymmetric Tour Traveling Salesman Problem (Tour-TSP) on finite vertex types `V`, built directly on `Matrix V V R`, `PaperLib.UnitCommitment.IsBinaryMatrix`, `PaperLib.UnitCommitment.IsUnitBoxMatrix`, `PaperLib.UnitCommitment.grandSum`, `Equiv.Perm V`, `Digraph.IsDirectedCycle`, `Digraph.HasDirectedHamiltonCycle`, `Digraph.IsOneFactor`, `Digraph.permCycleList`, and `Digraph.permCycleCount`.

**Main declarations**

- All declarations below reside in `namespace PaperLib.Optimization.TravelingSalesman`.
- **Objective and feasibility predicates**: `PaperLib.Optimization.TravelingSalesman.tourCost`, `PaperLib.Optimization.TravelingSalesman.tourCost_eq_grandSum_hadamard`, `PaperLib.Optimization.TravelingSalesman.SatisfiesDegree`, `PaperLib.Optimization.TravelingSalesman.SatisfiesOutCutset`, `PaperLib.Optimization.TravelingSalesman.SatisfiesInCutset`, `PaperLib.Optimization.TravelingSalesman.HasZeroDiagonal`, `PaperLib.Optimization.TravelingSalesman.IsTourLPFeasible`, `PaperLib.Optimization.TravelingSalesman.IsTourILPFeasible`, `PaperLib.Optimization.TravelingSalesman.IsAssignmentILPFeasible`.
- **Cut-flow conservation and loop exclusion**: `PaperLib.Optimization.TravelingSalesman.cut_flow_eq_of_satisfiesDegree`, `satisfiesOutCutset_iff_satisfiesInCutset_of_satisfiesDegree`, `PaperLib.Optimization.TravelingSalesman.hasZeroDiagonal_of_satisfiesOutCutset`, `PaperLib.Optimization.TravelingSalesman.not_exists_isTourILPFeasible_fin_one`, `satisfiesDegree_and_outCutset_and_not_hasZeroDiagonal_fin_one`.
- **Single-cycle permutation and Hamiltonian directed-cycle bijections**: `PaperLib.Optimization.TravelingSalesman.permToMatrix`, `PaperLib.Optimization.TravelingSalesman.tourCost_permToMatrix`, `PaperLib.Optimization.TravelingSalesman.isTourILPFeasible_permToMatrix_iff`, `PaperLib.Optimization.TravelingSalesman.existsUnique_perm_of_isTourILPFeasible`, `PaperLib.Optimization.TravelingSalesman.isTourILPFeasible_iff_exists_perm`, `PaperLib.Optimization.TravelingSalesman.cycleToMatrix`, `PaperLib.Optimization.TravelingSalesman.tourListCost`, `PaperLib.Optimization.TravelingSalesman.tourListCost_isRotated`, `PaperLib.Optimization.TravelingSalesman.tourCost_cycleToMatrix`, `PaperLib.Optimization.TravelingSalesman.isTourILPFeasible_iff_exists_directedCycle`, `PaperLib.Optimization.TravelingSalesman.isTourILPFeasible_iff_exists_directedCycle_head`, `PaperLib.Optimization.TravelingSalesman.existsUnique_directedCycle_head_of_isTourILPFeasible`.
- **Existence, LP relaxation lower bound, and `Fin 4` subtour separation**: `PaperLib.Optimization.TravelingSalesman.exists_isTourILPFeasible_of_two_le_card`, `PaperLib.Optimization.TravelingSalesman.exists_isMinOn_tourCost_ilp`, `PaperLib.Optimization.TravelingSalesman.exists_optimal_anchored_directedCycle`, `PaperLib.Optimization.TravelingSalesman.IsTourILPFeasible.isTourLPFeasible`, `PaperLib.Optimization.TravelingSalesman.convex_isTourLPFeasible`, `PaperLib.Optimization.TravelingSalesman.tourLPOptVal_le_tourILPOptVal`, `PaperLib.Optimization.TravelingSalesman.fin4TwoCycleMatrix`, `PaperLib.Optimization.TravelingSalesman.fin4BlockCostMatrix`, `PaperLib.Optimization.TravelingSalesman.isAssignmentILPFeasible_fin4TwoCycleMatrix`, `PaperLib.Optimization.TravelingSalesman.not_satisfiesOutCutset_fin4TwoCycleMatrix`, `PaperLib.Optimization.TravelingSalesman.tourCost_fin4TwoCycleMatrix_lt_of_isTourILPFeasible`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Padberg & Rinaldi 1991](https://doi.org/10.1137/1033004), *A Branch-and-Cut Algorithm for the Resolution of Large-Scale Symmetric Traveling Salesman Problems*; [Padberg & Rinaldi 1987](https://doi.org/10.1016/0167-6377(87)90002-2), *Optimization of a 532-city symmetric traveling salesman problem by branch and cut*; [Kruskal 1956](https://doi.org/10.1090/s0002-9939-1956-0078686-7), *On the shortest spanning subtree of a graph and the traveling salesman problem*


### Probabilistic Tree Metric Embeddings (Fakcharoenphol–Rao–Talwar)

`PaperLib.Optimization.Combinatorial.TreeMetricEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TreeMetricEmbedding.lean) · 13 public theorems · 4 definitions · 1,119 lines

This module formalizes the Fakcharoenphol–Rao–Talwar (FRT) probabilistic embedding of finite metric spaces into hierarchically well-separated trees (`HierarchicalTree`) with expected distortion `O(log |X|)`.

**Main definitions**

- `PaperLib.Optimization.TreeMetricEmbedding.HierarchicalTree`: a finite hierarchical cluster tree on `X` with representative vertices `center i x ∈ X`, level radii `radius i ≥ 0`, leaf identity `center 0 x = x`, and common root `center M x = center M y`.
- `PaperLib.Optimization.TreeMetricEmbedding.HierarchicalTree.label`: the hierarchical cluster address `(center i x, …, center M x)` of `x` at level `i`.
- `PaperLib.Optimization.TreeMetricEmbedding.HierarchicalTree.edgeWeight`, `PaperLib.Optimization.TreeMetricEmbedding.HierarchicalTree.treeDist`: tree edge weights `3 * radius i` and induced ultrametric-type tree distance.

**Main results**

- `PaperLib.Optimization.TreeMetricEmbedding.HierarchicalTree.dist_le_treeDist`: domination `dist x y ≤ T.treeDist x y` whenever consecutive cluster representatives satisfy `dist (T.center i x) (T.center (i + 1) x) ≤ T.edgeWeight i`.
- `PaperLib.Optimization.TreeMetricEmbedding.exists_prob_hierarchicalTree_embedding`: FRT probabilistic tree embedding with uniform finite distribution and expected distortion at most `144 * Real.log (Fintype.card X)`.
- `PaperLib.Optimization.TreeMetricEmbedding.exists_hierarchicalTree_weighted_bound`: single-tree weighted-distortion corollary for any nonnegative pair weights `w : X → X → ℝ`.

**Sources**: [Fakcharoenphol, Rao & Talwar 2004](https://doi.org/10.1016/j.jcss.2004.04.011), *A tight bound on approximating arbitrary metrics by tree metrics*


### Travelling Salesman Polytope, Subtour Elimination, Comb Inequalities, and Bipartite Cut Weights

`PaperLib.Optimization.Combinatorial.TspPolytope` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TspPolytope.lean) · 65 public theorems · 19 definitions · 977 lines

Foundational polyhedral and graph-theoretic infrastructure for the symmetric Travelling Salesman Problem (TSP) polytope on finite simple graphs `G : SimpleGraph V` with real edge-weight vectors `x : Sym2 V → ℝ`:

1. **Induced edge sets, weighted edge sums, and weighted degrees**: `Optimization.TspPolytope.inducedEdges`, `Optimization.TspPolytope.edgeWeightSum`, and `Optimization.TspPolytope.weightedDeg`, together with membership, subset, empty, singleton, unordered-pair cardinality/weight bounds, and neighborhood-sum equivalences.
2. **Monotone Dantzig--Fulkerson--Johnson (DFJ) TSP LP relaxation**: `Optimization.TspPolytope.IsDegreeConstrained` (degree upper bounds `x(δ(v)) ≤ 2`), `Optimization.TspPolytope.IsSubtourEliminated`, `Optimization.TspPolytope.IsBoxConstrained`, and `Optimization.TspPolytope.IsTspLpFeasible`, together with projection lemmas and the extended subtour inequality `Optimization.TspPolytope.IsTspLpFeasible.edgeWeightSum_le_card_sub_one` covering all nonempty proper vertex subsets `1 ≤ |S| ≤ |V| - 1`.
3. **Chvátal combs and comb inequalities**: `Optimization.TspPolytope.Comb`, tooth cardinality bounds (`Optimization.TspPolytope.Comb.card_tooth_add_two_le`, `Optimization.TspPolytope.Comb.card_tooth_le_card_sub_one`, `Optimization.TspPolytope.Comb.card_tooth_sdiff_hand_le_card_sub_one`), `Optimization.TspPolytope.combLhs`, `Optimization.TspPolytope.combRhs`, and `Optimization.TspPolytope.SatisfiesComb`.
4. **Bipartite cut-edge decomposition API**: `Optimization.TspPolytope.bipartiteCutEdges` and `Optimization.TspPolytope.bipartiteCutWeight`, symmetry, empty-set vanishing, partition additivity under `G.IsBipartiteWith C₁ C₂` (disjoint unions, set differences, indexed disjoint unions, singleton expansions, and induced-edge decomposition `Optimization.TspPolytope.edgeWeightSum_eq_bipartiteCutWeight`), and singleton-cut degree upper bounds.
5. **Canonical six-vertex witnesses**: `Optimization.TspPolytope.threeToothCombFinSix`, `Optimization.TspPolytope.cycleSixHamiltonian_isTspLpFeasible_and_satisfiesComb`, and `Optimization.TspPolytope.exists_isTspLpFeasible_not_satisfiesComb_finSix`.

**Main declarations**

- `Optimization.TspPolytope.inducedEdges`, `Optimization.TspPolytope.inducedEdges_def`, `Optimization.TspPolytope.mem_inducedEdges`, `Optimization.TspPolytope.inducedEdges_subset`, `Optimization.TspPolytope.inducedEdges_empty`, `Optimization.TspPolytope.inducedEdges_singleton`, `Optimization.TspPolytope.card_inducedEdges_pair_le`, `Optimization.TspPolytope.edgeWeightSum`, `Optimization.TspPolytope.edgeWeightSum_def`, `Optimization.TspPolytope.edgeWeightSum_empty`, `Optimization.TspPolytope.edgeWeightSum_singleton`, `Optimization.TspPolytope.edgeWeightSum_pair_le`, `Optimization.TspPolytope.weightedDeg`, `Optimization.TspPolytope.weightedDeg_def`, `Optimization.TspPolytope.weightedDeg_eq_sum_neighborFinset`.
- `Optimization.TspPolytope.IsDegreeConstrained`, `Optimization.TspPolytope.IsSubtourEliminated`, `Optimization.TspPolytope.IsBoxConstrained`, `Optimization.TspPolytope.IsTspLpFeasible`, `Optimization.TspPolytope.IsTspLpFeasible.nonneg`, `Optimization.TspPolytope.IsTspLpFeasible.edgeWeightSum_le_card_sub_one`.
- `Optimization.TspPolytope.Comb`, `Optimization.TspPolytope.Comb.tooth_nonempty`, `Optimization.TspPolytope.Comb.card_tooth_add_two_le`, `Optimization.TspPolytope.Comb.card_tooth_le_card_sub_one`, `Optimization.TspPolytope.Comb.card_tooth_sdiff_hand_le_card_sub_one`, `Optimization.TspPolytope.combLhs`, `Optimization.TspPolytope.combRhs`, `Optimization.TspPolytope.SatisfiesComb`.
- `Optimization.TspPolytope.bipartiteCutEdges`, `Optimization.TspPolytope.bipartiteCutWeight`, `Optimization.TspPolytope.bipartiteCutWeight_symm`, `Optimization.TspPolytope.bipartiteCutWeight_disjUnion_left`, `Optimization.TspPolytope.bipartiteCutWeight_disjUnion_right`, `Optimization.TspPolytope.bipartiteCutWeight_sdiff_left`, `Optimization.TspPolytope.bipartiteCutWeight_sdiff_right`, `Optimization.TspPolytope.bipartiteCutWeight_biUnion_left`, `Optimization.TspPolytope.bipartiteCutWeight_biUnion_right`, `Optimization.TspPolytope.bipartiteCutWeight_eq_sum_singleton_left`, `Optimization.TspPolytope.bipartiteCutWeight_eq_sum_singleton_right`, `Optimization.TspPolytope.edgeWeightSum_eq_bipartiteCutWeight`, `Optimization.TspPolytope.bipartiteCutWeight_singleton_left_le_weightedDeg`, `Optimization.TspPolytope.bipartiteCutWeight_singleton_right_le_weightedDeg`.

**Sources**: [Applegate, Bixby, Chvátal & Cook 2006](https://zbmath.org/?q=an:1130.90036), *The Traveling Salesman Problem: A Computational Study*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Dantzig, Fulkerson & Johnson 1954](https://doi.org/10.1287/opre.2.4.393), *Solution of a large-scale traveling-salesman problem*; [Grötschel & Padberg 1979](https://doi.org/10.1007/bf01582116), *On the symmetric travelling salesman problem I: Inequalities*


### Split-Depot Routing Graphs, Balanced Depot Partitions, and Two-Commodity Cut Calculus

`PaperLib.Optimization.Combinatorial.TwoCommodityFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/TwoCommodityFlow.lean) · 43 public theorems · 17 definitions · 1,012 lines

Reusable graph-theoretic and polyhedral foundations for two-commodity flow vehicle and location routing formulations on split-depot undirected graphs, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Split-depot routing graph (`Optimization.SplitDepotVertex`, `Optimization.splitDepotGraph`, `Optimization.splitDepotEdgeFinset`)**: canonical vertex type `D ⊕ F ⊕ D` partitioning real depots (`realDepot`), facilities (`facilityVertex`), and copy depots (`copyDepot`), carrying a `SimpleGraph (SplitDepotVertex D F)` with depot-to-facility and inter-facility edges and zero depot-to-depot edges.
2. **Undirected cuts and depot stars (`Optimization.facilityCut`, `Optimization.cutEdgeVal`, `Optimization.vertexIncWeight`, `Optimization.facilityInternalEdges`, `Optimization.depotStarCount`)**: explicit edge-cut, vertex incidence weight, internal edge, and depot-star evaluation operators over `Sym2 (SplitDepotVertex D F)`.
3. **Balanced depot partitions (`Optimization.IsBalancedDepotPartition`, `Optimization.elemDepotPartition`)**: partitions `(X₁, X₂)` of `D ⊕ D` selecting at most one copy of each depot into `X₁ ∪ X₂` with `|X₁ ∪ X₂| = |D|`, together with the elementary singleton-complement partition `elemDepotPartition d`.
4. **Cut-degree conservation and path constraints (`Optimization.SatisfiesPathConstraint`, `Optimization.IsInducedSimpleRoute`, `Optimization.isInducedSimpleRoute_elemPathConstraint_violated_iff`)**: conservation law `∑ i ∈ S, vertexIncWeight ξ (facilityVertex i) = cutEdgeVal ξ S + 2 * ∑ e ∈ E(S), ξ e` and exact equivalence showing that a simple induced route `(d, vs, dbar)` satisfies `dbar ≠ d` if and only if the elementary path constraint attached to `d` is violated.
5. **Concrete 3-depot witness (`Optimization.exists_nontrivial_elemPathConstraint_witness`)**: explicit `Fin 3` routing witness separating an open return-mismatching route from a closed return-matching route.

**Main definitions**

- `Optimization.SplitDepotVertex`, `Optimization.realDepot`, `Optimization.facilityVertex`, `Optimization.copyDepot`: split-depot disjoint sum vertex type and constructors.
- `Optimization.splitDepotAdj`, `Optimization.splitDepotGraph`, `Optimization.splitDepotEdgeFinset`: adjacency predicate, `SimpleGraph` instance, and finite edge set.
- `Optimization.facilityCut`, `Optimization.cutEdgeVal`, `Optimization.vertexIncWeight`, `Optimization.facilityInternalEdges`: facility edge cuts, cut sums, vertex incidence weights, and internal facility edges.
- `Optimization.depotNode`, `Optimization.depotStarCount`, `Optimization.IsBalancedDepotPartition`, `Optimization.elemDepotPartition`, `Optimization.SatisfiesPathConstraint`, `Optimization.IsInducedSimpleRoute`: depot-star weights, balanced depot partitions, path constraints, and induced simple routes.

**Main results**

- `Optimization.sum_vertexIncWeight_eq_cutEdgeVal_add_two_mul_internal`, `Optimization.cutEdgeVal_eq_sum_vertexIncWeight_sub_two_mul_internal`: cut-degree conservation identities over a commutative semiring and commutative ring.
- `Optimization.depotStarCount_eq_sum_real_add_sum_copy`: decomposition of `depotStarCount` into real-depot and copy-depot contributions.
- `Optimization.isBalancedDepotPartition_elemDepotPartition`: balancedness of `elemDepotPartition d` for every `d : D`.
- `Optimization.isInducedSimpleRoute_elemPathConstraint_violated_iff`: exact characterization of depot return mismatch (`dbar ≠ d`) via violation of the elementary path constraint.
- `Optimization.exists_nontrivial_elemPathConstraint_witness`: concrete `Fin 3` non-vacuity and separation witness.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Baldacci, Hadjiconstantinou & Mingozzi 2004](https://doi.org/10.1287/opre.1040.0111), *An exact algorithm for the capacitated vehicle routing problem based on a two-commodity network flow formulation*


### Unit-Capacity Sink-Adjacent Vertex Star Insertion

`PaperLib.Optimization.Combinatorial.UnitStar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/UnitStar.lean) · 35 public theorems · 26 definitions · 1,326 lines

Theory of inserting a unit-capacity sink-adjacent vertex `none : Option V` fed by candidate star arcs `(some i, none)` (`i ∈ S`) and `(none, some t)` over `TauCeti.SplitHom`, `TauCeti.ResidualHom`, `TauCeti.Flow.mixedSplitEquiv`, and `TauCeti.TerminalCut.smallest`, verified under standard Lean axioms.

**Main declarations**

- **Star-inserted network & mixed-cut API**: `StarHom`, `instFintypeStarHom`, `StarHom.orig`, `StarHom.star`, `StarHom.sink`, `StarHom.eq_star`, `StarHom.eq_sink`, `starArcCap`, `starArcCap_orig`, `starArcCap_star`, `starArcCap_sink`, `starArcCap_nonneg`, `starVertCap`, `starVertCap_some`, `starVertCap_none`, `starVertCap_nonneg`, `IsMaxMixedFlow`, `isMaxMixedFlow_def`, `isMaxMixedFlow_iff`, `mixedCutVal`, `mixedCutVal_def`, `mixedCutVal_le_arrowSum`, `val_le_mixedCutVal`, `exists_isMaxMixedFlow`, `IsMaxMixedFlow.val_eq_mixedCutVal`, `canonicalSplitMinCut`, `mem_canonicalSplitMinCut_iff`, `unsaturatedCutEntries`, `mem_unsaturatedCutEntries_iff`.
- **Bounds, monotonicity & single-arc subplan extraction**: `liftBaseFlow`, `val_liftBaseFlow`, `liftBaseFlow_orig`, `liftBaseFlow_star`, `liftBaseFlow_sink`, `respectsVertexCapacity_liftBaseFlow`, `liftStarSubFlow`, `val_liftStarSubFlow`, `unitStar_flow_le_add_one`, `unitStar_mono`, `mixedCutVal_le_unitStar`, `unitStar_mixedCutVal_le_add_one`, `exists_unitStar_single_arc_subplan`.
- **Canonical residual min-cut containment & repaired cut-entry theorem**: `unitStar_canonicalSplitMinCut_eq_of_eq`, `unitStar_canonicalSplitMinCut_subset`, `unitStar_cut_entry_sourceSide`, `unitStar_unsaturatedCutEntries_eq_empty_of_eq`, `unitStar_unsaturatedCutEntries_card_le_one`.
- **Sharpness witness**: `exists_unitStar_saturated_cut_entry_ge_two`.

**Sources**: [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Wood 1993](https://doi.org/10.1016/0895-7177(93)90236-r), *Deterministic network interdiction*


### Lenstra–Shmoys–Tardos LP Rounding over Linearly Ordered Fields

`PaperLib.Optimization.Combinatorial.UnrelatedMachineRounding.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/UnrelatedMachineRounding/Basic.lean) · 22 public theorems · 6 definitions · 833 lines

This module formalizes the general polyhedral–combinatorial core of the Lenstra–Shmoys–Tardos (1990) LP rounding theorem for scheduling unrelated parallel machines ($R \parallel C_{\max}$) over an arbitrary linearly ordered field $K$ and finite job and machine index types $I$ and $M$, under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.UnrelatedMachineRounding.IsFeasibleFractional`: feasibility of a fractional assignment matrix $x : I \to M \to K$ for processing times $p$ and capacities $C$.
- `PaperLib.Optimization.UnrelatedMachineRounding.supportEdges`: positive-support edge set $E(x) = \{(i, j) : x_{ij} > 0\}$.
- `PaperLib.Optimization.UnrelatedMachineRounding.machineSupport`: machine support fiber $N_x(i) = \{j \in M : x_{ij} > 0\}$.
- `PaperLib.Optimization.UnrelatedMachineRounding.assignedLoad`: machine load $\sum_{\sigma(i) = j} p_{ij}$ under an integral assignment $\sigma : I \to M$.
- `PaperLib.Optimization.UnrelatedMachineRounding.supportMaxProc`: maximum positive-support processing time $p^{\max}_j(p, x)$ on machine $j$ (defaulting to $0$ on empty support).
- `PaperLib.Optimization.UnrelatedMachineRounding.supportConstraintMap`: support-restricted assignment–load linear operator $A_{p, E} : (E \to K) \to_K (I \oplus M \to K)$.

**Main results**

- `PaperLib.Optimization.UnrelatedMachineRounding.nullspace_pivot`: a nonzero kernel vector of $A_{p, E(x)}$ yields a strict support-reducing pivot preserving feasibility and machine loads.
- `PaperLib.Optimization.UnrelatedMachineRounding.exists_sparse_feasible_fractional`: existence of a feasible fractional assignment $x^*$ with $E(x^*) \subseteq E(x)$, identical machine loads, and $\ker(A_{p, E(x^*)}) = \bot$.
- `PaperLib.Optimization.UnrelatedMachineRounding.card_inter_supportEdges_le`: bipartite density bound $|E \cap (S \times T)| \le |S| + |T|$ whenever $\ker(A_{p, E}) = \bot$.
- `PaperLib.Optimization.UnrelatedMachineRounding.hall_condition_of_ker_eq_bot`: Hall's marriage condition on jobs of support degree at least $2$.
- `PaperLib.Optimization.UnrelatedMachineRounding.lenstraShmoysTardos_rounding`: general Lenstra–Shmoys–Tardos LP rounding theorem over any linearly ordered field.
- `PaperLib.Optimization.UnrelatedMachineRounding.lenstraShmoysTardos_rounding_real_fin`: specialization to $\mathbb{R}$ and finite index types `Fin n`, `Fin m`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*


### Common-Denominator Support Reduction over `ℚ` (Phase 1)

`PaperLib.Optimization.Combinatorial.UnrelatedMachineRounding.PhaseOne` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/UnrelatedMachineRounding/PhaseOne.lean) · 9 public theorems · 17 definitions · 1,479 lines

This module formalizes the algorithm and correctness proof for Phase 1 of the Lenstra–Shmoys–Tardos (1990) LP rounding algorithm on finitely encoded rational instances over `ℚ`. Starting from a common-denominator integer representation `(N₀, D₀)` of the fractional assignment `x`, Phase 1 iterates `n * m` times: each step builds the support-restricted constraint matrix `A_{p, E}`, computes a kernel basis via fraction-free Bareiss–Jordan elimination, clears denominators, selects the minimum-ratio pivot by integer cross-multiplication, and updates `(N, D)`. The accompanying bit-length bounds and deterministic multi-tape polynomial-time certificates are proved in `PaperLib.Optimization.Combinatorial.UnrelatedMachineRounding.PhaseOneComplexity`.

**Main definitions**

- `PaperLib.Optimization.UnrelatedMachineRounding.RationalRoundingInstance`: finitely encoded rational instance `(numJobs, numMachines, procTimes, capacities, assignment)`.
- `PaperLib.Optimization.UnrelatedMachineRounding.IsWellFormedFeasible`: rectangular shape, nonnegativity, and fractional feasibility predicate.
- `PaperLib.Optimization.UnrelatedMachineRounding.Phase1State`: common-denominator state `(numTable, denom)`.
- `PaperLib.Optimization.UnrelatedMachineRounding.initPhase1`, `supportList`, `constraintRatTable`, `phase1Step`, `phase1Run`, `phase1Support`: common-denominator support reduction algorithm.

**Main results**

- `PaperLib.Optimization.UnrelatedMachineRounding.phase1Iterate_spec`: per-iterate feasibility, bounded numerators `N^{(t)}_{ij} ≤ D_t`, support inclusion, preserved machine loads, and the single-step kernel/support-decrease dichotomy for every step `t`.
- `PaperLib.Optimization.UnrelatedMachineRounding.phase1Support_spec`: final-iterate correctness, `ker (supportConstraintMap) = ⊥` at termination, and support graph equivalence under standard Lean axioms.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*


### Bit-Length Bounds and Multi-Tape Polynomial Time for Phase 1

`PaperLib.Optimization.Combinatorial.UnrelatedMachineRounding.PhaseOneComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/UnrelatedMachineRounding/PhaseOneComplexity.lean) · 4 public theorems · 3 definitions · 817 lines

This module proves polynomial bit-length bounds and deterministic multi-tape Turing machine polynomial-time computability for Phase 1 (`phase1Run` and `phase1Support`) of the Lenstra–Shmoys–Tardos (1990) LP rounding algorithm under standard Lean axioms.

**Main results**

- `PaperLib.Optimization.UnrelatedMachineRounding.phase1Run_denom_bound`: intermediate common denominator bound `D_t ≤ 2 ^ (n * m * L) * B_p ^ (t * (n * m + 1))` for every step `t`.
- `PaperLib.Optimization.UnrelatedMachineRounding.phase1Run_enc_length_bound`: polynomial binary encoding-length bound on every intermediate Phase 1 state `(N^{(t)}, D_t)` for `t ≤ n * m`.
- `PaperLib.Optimization.UnrelatedMachineRounding.phase1Support_computableInPolyTime`: deterministic multi-tape polynomial-time certificate for `phase1Support`.
- `PaperLib.Optimization.UnrelatedMachineRounding.phase1Support_instance_poly`: projection-composed polynomial-time certificate directly on `RationalRoundingInstance`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*


### Bipartite Alternating-Path Matching on Sparse Supports (Phase 2)

`PaperLib.Optimization.Combinatorial.UnrelatedMachineRounding.PhaseTwo` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/UnrelatedMachineRounding/PhaseTwo.lean) · 9 public theorems · 16 definitions · 1,314 lines

This module formalizes the algorithm and correctness proof for Phase 2 of the Lenstra–Shmoys–Tardos (1990) LP rounding algorithm: given unary dimensions `n, m` and a Boolean adjacency matrix `G` satisfying `deg_G(i) ≥ 1` for all `i < n` and Hall's condition on jobs of degree at least `2`, degree-`1` jobs are assigned directly to their unique neighbor while jobs of degree at least `2` are matched injectively via `n` rounds of layered alternating-path augmentation under standard Lean axioms. The deterministic multi-tape polynomial-time certificate is proved in `PaperLib.Optimization.Combinatorial.UnrelatedMachineRounding.PhaseTwoComplexity`.

**Main definitions**

- `PaperLib.Optimization.UnrelatedMachineRounding.MatchingInput`: bipartite adjacency input `(numJobs, numMachines, adj)`.
- `PaperLib.Optimization.UnrelatedMachineRounding.BipartiteMatchState`: partial matching arrays `(leftMatch, rightMatch)`.
- `PaperLib.Optimization.UnrelatedMachineRounding.ReachState`: BFS reachability and parent arrays.
- `PaperLib.Optimization.UnrelatedMachineRounding.TraceState`: alternating-path trace state.
- `PaperLib.Optimization.UnrelatedMachineRounding.phase2MatchState`: iterative augmenting-path matching over `i₀ = 0, ..., n - 1`.
- `PaperLib.Optimization.UnrelatedMachineRounding.phase2Assign`: final integral machine assignment `List ℕ` of length `n`.

**Main results**

- `PaperLib.Optimization.UnrelatedMachineRounding.augStep_spec`: single-pass preservation of the symmetric partial-matching invariant and coverage of job `i₀` of degree at least `2`.
- `PaperLib.Optimization.UnrelatedMachineRounding.phase2MatchState_prefix_spec`: per-prefix partial-matching invariant and coverage of all jobs `i < k` of degree at least `2`.
- `PaperLib.Optimization.UnrelatedMachineRounding.phase2Assign_spec`: full correctness of Phase 2 (symmetric partial-matching invariant, coverage of all degree-`≥ 2` jobs, valid machine indices, support edges, and injectivity on jobs of degree at least `2`).

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*


### Deterministic Multi-Tape Polynomial Time for Phase 2

`PaperLib.Optimization.Combinatorial.UnrelatedMachineRounding.PhaseTwoComplexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/UnrelatedMachineRounding/PhaseTwoComplexity.lean) · 1 public theorems · 1 definitions · 482 lines

This module certifies deterministic multi-tape Turing machine polynomial-time computability (`Turing.MultiTapeTM.ComputableInPolyTime`) for Phase 2 (`phase2Assign`) of the Lenstra–Shmoys–Tardos (1990) LP rounding algorithm under standard Lean axioms.

**Main results**

- `PaperLib.Optimization.UnrelatedMachineRounding.phase2Assign_computableInPolyTime`: deterministic multi-tape polynomial-time certificate for `phase2Assign`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*


### Constructive Polynomial-Time Lenstra–Shmoys–Tardos LP Rounding over `ℚ`

`PaperLib.Optimization.Combinatorial.UnrelatedMachineRounding.Rounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/UnrelatedMachineRounding/Rounding.lean) · 3 public theorems · 1 definitions · 343 lines

This module combines Phase 1 (`phase1Support`) and Phase 2 (`phase2Assign`) into the end-to-end deterministic polynomial-time rounding algorithm `lstRound` on finitely encoded rational instances `RationalRoundingInstance`, proves its polynomial-time certificate and additive load guarantee `C_j + supportMaxProc p x j`, and gives a non-vacuity witness example and sharpness theorem under standard Lean axioms.

**Main definitions**

- `PaperLib.Optimization.UnrelatedMachineRounding.lstRound`: two-phase Lenstra–Shmoys–Tardos LP rounding algorithm over `ℚ`.

**Main results**

- `PaperLib.Optimization.UnrelatedMachineRounding.lstRound_computableInPolyTime`: deterministic multi-tape polynomial-time certificate for `lstRound`.
- `PaperLib.Optimization.UnrelatedMachineRounding.lstRound_spec`: positive-support validity and `C_j + supportMaxProc p x j` machine-load guarantee for every well-formed feasible instance.
- `PaperLib.Optimization.UnrelatedMachineRounding.lstRound_sharpness`: Archimedean sharpness of the unit coefficient on `supportMaxProc`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Schrijver 2003](https://openalex.org/W2988480584), *Combinatorial Optimization: Polyhedra and Efficiency*


### Variable Neighborhood Descent, General Variable Neighborhood Search, and Dual-Bound Gaps

`PaperLib.Optimization.Combinatorial.VariableNeighborhoodSearch` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/VariableNeighborhoodSearch.lean) · 66 public theorems · 16 definitions · 941 lines

Domain-agnostic mathematical infrastructure for Variable Neighborhood Descent (VND), General Variable Neighborhood Search (GVNS), and dual-bound optimality-gap / objective-ratio calculus on an arbitrary solution space `X : Type*` and an ordered objective codomain `α : Type*`, proved unconditionally under standard Lean axioms:

1. **Monotone improvement acceptance (`PaperLib.Optimization.acceptIfBetter`)**: strict-improvement acceptance step on `[LT α]` with component characterizations, objective descent (`[Preorder α]`), and invariant preservation.
2. **Local optimality and ordered VND (`PaperLib.Optimization.IsLocalMinimum`, `PaperLib.Optimization.vndSweepFrom`, `PaperLib.Optimization.vndSweep`, `PaperLib.Optimization.vndLoop`)**: neighborhood local optimality, `IsMinOn` bridge, ordered sweep characterizations, fuel-bounded VND loop, fuel stability, and finite-image convergence (`PaperLib.Optimization.exists_vndLoop_converged_of_finite`) in at most `(f '' {y | Feas y}).ncard` iterations.
3. **General Variable Neighborhood Search (`PaperLib.Optimization.gvnsRound`, `PaperLib.Optimization.gvnsLoop`, `PaperLib.Optimization.gvnsRun`)**: canonical shake-and-VND rounds allowing uphill shaking followed by incumbent-compared VND intensification, initial VND intensification in `gvnsRun`, feasibility preservation, monotone descent, VND-local optimality of converged runs, and dual-bound sandwich inequalities (`PaperLib.Optimization.gvnsRun_sandwich`).
4. **Dual-bound optimality gap and reference objective ratio (`PaperLib.Optimization.optimalityGap`, `PaperLib.Optimization.objectiveRatio`)**: explicitly guarded calculus over `ℝ`, including tightness monotonicity, ratio comparisons, and the reciprocal identity `PaperLib.Optimization.optimalityGap_eq_inv_objectiveRatio_sub_one`.

**Main declarations**

- `PaperLib.Optimization.acceptIfBetter`, `PaperLib.Optimization.acceptIfBetter_fst_eq_true_iff`, `PaperLib.Optimization.acceptIfBetter_fst_eq_false_iff`, `PaperLib.Optimization.acceptIfBetter_snd_le`, `PaperLib.Optimization.acceptIfBetter_snd_lt_of_fst`, `PaperLib.Optimization.acceptIfBetter_preserves`.
- `PaperLib.Optimization.IsLocalMinimum`, `PaperLib.Optimization.isLocalMinimum_of_isMinOn`, `PaperLib.Optimization.vndSweepFrom`, `PaperLib.Optimization.vndSweep`, `PaperLib.Optimization.vndSweep_snd_le`, `PaperLib.Optimization.vndSweep_fst_eq_true_iff_exists_lt`, `PaperLib.Optimization.vndSweep_fst_eq_false_iff_isLocalMinimum`, `PaperLib.Optimization.vndLoop`, `PaperLib.Optimization.vndLoop_isLocalMinimum_of_fst`, `PaperLib.Optimization.vndLoop_converges_of_ncard_le`, `PaperLib.Optimization.exists_vndLoop_converged_of_finite`.
- `PaperLib.Optimization.gvnsRound`, `PaperLib.Optimization.gvnsRound_of_lt`, `PaperLib.Optimization.gvnsRound_of_not_lt`, `PaperLib.Optimization.gvnsRound_fst_eq_zero_iff`, `PaperLib.Optimization.gvnsRound_snd_lt_of_fst_eq_zero`, `PaperLib.Optimization.gvnsRound_snd_eq_of_fst_ne_zero`, `PaperLib.Optimization.gvnsLoop`, `PaperLib.Optimization.gvnsRun`, `PaperLib.Optimization.gvnsRun_preserves`, `PaperLib.Optimization.gvnsRun_obj_le`, `PaperLib.Optimization.gvnsRound_snd_le_shake`, `PaperLib.Optimization.gvnsRun_isLocalMinimum_of_converged`, `PaperLib.Optimization.gvnsRun_isLocalMinimum_of_finite`, `PaperLib.Optimization.gvnsRun_sandwich`.
- `PaperLib.Optimization.optimalityGap`, `PaperLib.Optimization.optimalityGap_nonneg`, `PaperLib.Optimization.optimalityGap_le_of_le`, `PaperLib.Optimization.optimalityGap_mono_left`, `PaperLib.Optimization.objectiveRatio`, `PaperLib.Optimization.objectiveRatio_lt_one_iff`, `PaperLib.Optimization.one_lt_objectiveRatio_iff`, `PaperLib.Optimization.objectiveRatio_le_one_iff`, `PaperLib.Optimization.one_le_objectiveRatio_iff`, `PaperLib.Optimization.optimalityGap_eq_inv_objectiveRatio_sub_one`.

**Sources**: [Siarry & Michalewicz 2007](https://doi.org/10.1007/978-3-540-72960-0), *Advances in Metaheuristics for Hard Optimization*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*; [Mladenović & Hansen 1997](https://doi.org/10.1016/s0305-0548(97)00031-2), *Variable neighborhood search*; [Hansen & Mladenović 2001](https://doi.org/10.1016/s0377-2217(00)00100-4), *Variable neighborhood search: Principles and applications*


### Directed Routing Networks, Time-Window Sets, and Two-Stage Stochastic Routing

`PaperLib.Optimization.Combinatorial.VehicleRouting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/VehicleRouting.lean) · 73 public theorems · 27 definitions · 1,014 lines

Foundational carriers and basic structural results for capacitated vehicle routing with time windows (`VRPTW`) and finite-scenario two-stage stochastic time-window assignment vehicle routing (`TWAVRP`) over a directed graph on depot `none` and customer vertices `some i` (`i : C`), all proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.VehicleRouting.RoutingNetwork`: deterministic operational parameters on `Digraph (Option C)` (depot window, vehicle capacity, arc transportation costs, arc travel times, customer demands, and customer service times), together with `PaperLib.VehicleRouting.RoutingNetwork.serviceTimeExt`.
- `PaperLib.VehicleRouting.TimeWindowSet`: feasible endogenous time-window set for a customer, either continuous (fixed-width subintervals of an exogenous window) or discrete (a nonempty finite sequence of candidate windows with strictly increasing lower and upper endpoints), together with `IsContinuous`, `IsDiscrete`, `exogWindow`, `IsFeasible`, and `maxWidth`.
- `PaperLib.VehicleRouting.chainArcs`, `PaperLib.VehicleRouting.routeArcs`, `PaperLib.VehicleRouting.routeCost`, `PaperLib.VehicleRouting.routeSetCost`, `PaperLib.VehicleRouting.routeDemand`, `PaperLib.VehicleRouting.RouteUsesGraphArcs`, `PaperLib.VehicleRouting.IsElementaryRoute`, `PaperLib.VehicleRouting.IsRouteSetFor`, `PaperLib.VehicleRouting.RouteArrivalFeasible`, `PaperLib.VehicleRouting.arrivalTimeSet`, `PaperLib.VehicleRouting.feasibleRouteSets`, and `PaperLib.VehicleRouting.vrptwOptVal`: route primitives, arrival-time polytopes, and deterministic `VRPTW` optimal value.
- `PaperLib.VehicleRouting.TwavrpProblem`: finite-scenario sample-average two-stage stochastic time-window assignment vehicle routing instance, together with `exogWindows`, `IsFeasibleAssignment`, `PaperLib.VehicleRouting.expectedRoutingCost`, `IsFeasibleSolution`, `optVal`, and `conceptualOptVal`.

**Main results**

- `PaperLib.VehicleRouting.TimeWindowSet.isContinuous_or_isDiscrete`, `PaperLib.VehicleRouting.TimeWindowSet.not_isContinuous_and_isDiscrete`, `PaperLib.VehicleRouting.TimeWindowSet.mem_continuous_iff`, `PaperLib.VehicleRouting.TimeWindowSet.mem_continuous_iff_exists`, `PaperLib.VehicleRouting.TimeWindowSet.le_exogWindow_of_mem`, `PaperLib.VehicleRouting.TimeWindowSet.length_le_maxWidth`, `PaperLib.VehicleRouting.TimeWindowSet.exists_mem_length_eq_maxWidth`, `PaperLib.VehicleRouting.TimeWindowSet.nonempty_mem`: structural properties and membership characterizations of continuous and discrete time-window sets.
- `PaperLib.VehicleRouting.arrivalTimeSet_mono`, `PaperLib.VehicleRouting.feasibleRouteSets_mono`, `PaperLib.VehicleRouting.le_vrptwOptVal`, `PaperLib.VehicleRouting.vrptwOptVal_anti`, `PaperLib.VehicleRouting.finite_isRouteSetFor`, `PaperLib.VehicleRouting.finite_feasibleRouteSets`, `PaperLib.VehicleRouting.exists_optimal_routeSet`, `PaperLib.VehicleRouting.vrptwOptVal_ne_top_iff`: monotonicity, lower bounds, finiteness of valid and feasible route sets for finite `C`, and attainment of `VRPTW`.
- `PaperLib.VehicleRouting.TwavrpProblem.nonempty_scenarios`, `PaperLib.VehicleRouting.TwavrpProblem.le_exogWindows_of_feasible`, `PaperLib.VehicleRouting.expectedRoutingCost_eq_sum`, `PaperLib.VehicleRouting.expectedRoutingCost_nonneg`, `PaperLib.VehicleRouting.TwavrpProblem.optVal_le_of_feasible`, `PaperLib.VehicleRouting.TwavrpProblem.le_optVal`, `PaperLib.VehicleRouting.TwavrpProblem.optVal_nonneg`, `PaperLib.VehicleRouting.TwavrpProblem.conceptualOptVal_le_of_feasible`, `PaperLib.VehicleRouting.TwavrpProblem.le_conceptualOptVal`, `PaperLib.VehicleRouting.TwavrpProblem.conceptualOptVal_nonneg`, `PaperLib.VehicleRouting.TwavrpProblem.conceptualOptVal_le_optVal`, `PaperLib.VehicleRouting.exists_nondegenerate_twavrp_solution`: basic properties of `TWAVRP` instances, objective bounds and comparison, and non-degeneracy witness.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*; [Boyd & Vandenberghe 2004](https://doi.org/10.1017/cbo9780511804441), *Convex Optimization*


### Vehicle Routing Networks, Simple Directed Routes, and Resource Feasibility

`PaperLib.Optimization.Combinatorial.VehicleRouting.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/VehicleRouting/Basic.lean) · 122 public theorems · 31 definitions · 950 lines

Foundational carriers, node encodings, directed route predicates, arc-sum telescoping bounds, and bypass-arc cardinality obstructions for Pickup-and-Delivery Problems with Time Windows (PDPTW) and capacitated vehicle routing over general request sets `R`, vehicle sets `K`, and time domains `τ`.

**Main definitions**

- **Nodes and encodings**: `PaperLib.VehicleRouting.Node`, `PaperLib.VehicleRouting.nodeSumEquiv`, `PaperLib.VehicleRouting.instFintypeNode`, `PaperLib.VehicleRouting.nodeFinEquiv`, `PaperLib.VehicleRouting.Node.isPickup`, `PaperLib.VehicleRouting.Node.isDropoff`, `PaperLib.VehicleRouting.Node.isRequest`, `PaperLib.VehicleRouting.Node.isStartDepot`, `PaperLib.VehicleRouting.Node.isEndDepot`, and `PaperLib.VehicleRouting.Node.isDepot`.
- **Simple paths, networks, plans, and feasibility**: `PaperLib.VehicleRouting.IsSimplePath`, `PaperLib.VehicleRouting.pathArcSum`, `PaperLib.VehicleRouting.VRPNetwork`, `PaperLib.VehicleRouting.RoutePlan`, `PaperLib.VehicleRouting.IsWellPosedNetwork`, `PaperLib.VehicleRouting.IsConsistentWindows`, `PaperLib.VehicleRouting.IsBalancedDemand`, `PaperLib.VehicleRouting.IsTriangleTravelTime`, `PaperLib.VehicleRouting.IsStandardArcDomain`, `PaperLib.VehicleRouting.HasBypassArcs`, `PaperLib.VehicleRouting.NoBypassArcs`, `PaperLib.VehicleRouting.standardArcDigraph`, `PaperLib.VehicleRouting.IsTimeFeasibleRoute`, `PaperLib.VehicleRouting.IsLoadFeasibleRoute`, `PaperLib.VehicleRouting.IsPathFeasible`, `PaperLib.VehicleRouting.routeDuration`, and `PaperLib.VehicleRouting.totalRouteDuration`.
- **Concrete PDPTW witnesses (`Fin 2` over `ℤ`)**: `PaperLib.VehicleRouting.benchmarkNetwork`, `PaperLib.VehicleRouting.benchmarkPlan`, `PaperLib.VehicleRouting.benchmarkTightCapNetwork`, `PaperLib.VehicleRouting.benchmarkNoBypassNetwork`, and `PaperLib.VehicleRouting.benchmarkSplitPlan`.

**Main results**

- **Encodings and path equivalence**: `PaperLib.VehicleRouting.card_node`, `PaperLib.VehicleRouting.isSimplePath_iff_exists_arrowWalk_isPath`, `PaperLib.VehicleRouting.pathArcSum_nonneg`, `PaperLib.VehicleRouting.head_add_pathArcSum_le_getLast`, and `PaperLib.VehicleRouting.add_pathArcSum_le_of_isChain`.
- **Duration bounds and no-bypass obstruction**: `PaperLib.VehicleRouting.start_time_add_routeDuration_le_end_time`, `PaperLib.VehicleRouting.routeDuration_le_maxShift`, `PaperLib.VehicleRouting.totalRouteDuration_le_card_mul_maxShift`, `PaperLib.VehicleRouting.totalRouteDuration_le_card_mul_maxShift_int`, `PaperLib.VehicleRouting.exists_pickup_mem_of_noBypass`, and `PaperLib.VehicleRouting.not_exists_isPathFeasible_noBypass_of_card_lt`.
- **Concrete feasibility and sharpness theorems**: `PaperLib.VehicleRouting.benchmarkNetwork_properties`, `PaperLib.VehicleRouting.isPathFeasible_benchmarkPlan`, `PaperLib.VehicleRouting.not_exists_isLoadFeasibleRoute_benchmarkTightCapNetwork`, `PaperLib.VehicleRouting.not_isPathFeasible_benchmarkTightCapNetwork`, `PaperLib.VehicleRouting.isPathFeasible_benchmarkSplitPlan`, and `PaperLib.VehicleRouting.not_isPathFeasible_benchmarkNoBypassNetwork`.

**Literature-linked results**

- *theorem, close match* — Arc-sum telescoping bounds, absence of bypass arcs in standard PDPTW digraphs, and route-duration feasibility bounds. (4 declarations; Berbeglia, Cordeau, Gribkovskaia & Laporte 2007; Toth & Vigo 2002)

**Sources**: [Toth & Vigo 2002](https://doi.org/10.1016/s0166-218x(01)00351-1), *Models, relaxations and exact approaches for the capacitated vehicle routing problem*; [Berbeglia, Cordeau, Gribkovskaia & Laporte 2007](https://doi.org/10.1007/s11750-007-0009-0), *Static pickup and delivery problems: a classification scheme and survey*; [Lysgaard, Letchford & Eglese 2004](https://doi.org/10.1007/s10107-003-0481-8), *A new branch-and-cut algorithm for the capacitated vehicle routing problem*


### Capacitated Vehicle Routing Problem: Carriers, Feasibility, and Invariances

`PaperLib.Optimization.Combinatorial.VehicleRouting.Capacitated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/VehicleRouting/Capacitated.lean) · 73 public theorems · 26 definitions · 785 lines

Foundational data structures, closed-loop route representations, symmetric-difference solution distance, capacity-feasibility and fixed-fleet optimality predicates, existence and finiteness theorems, and route-reversal, route-permutation, and empty-route invariances for the Capacitated Vehicle Routing Problem (CVRP) over a general customer index type `ι`, proved under standard Lean axioms.

**Main definitions**

- **Instance, route, and solution carriers**: `PaperLib.VehicleRouting.CVRP.Instance`, `PaperLib.VehicleRouting.CVRP.Route`, `PaperLib.VehicleRouting.CVRP.Solution`, `PaperLib.VehicleRouting.CVRP.Solution.numRoutes`, `PaperLib.VehicleRouting.CVRP.Solution.customers`, `PaperLib.VehicleRouting.CVRP.Instance.IsAdmissible`, `PaperLib.VehicleRouting.CVRP.Instance.IsMetric`, `PaperLib.VehicleRouting.CVRP.routeVertices`.
- **Edge sets and solution distance**: `PaperLib.VehicleRouting.CVRP.pairEdges`, `PaperLib.VehicleRouting.CVRP.routeEdges`, `PaperLib.VehicleRouting.CVRP.routeEdgeSet`, `PaperLib.VehicleRouting.CVRP.solutionEdgeSet`, `PaperLib.VehicleRouting.CVRP.solutionDist`.
- **Costs, feasibility, and optimality**: `PaperLib.VehicleRouting.CVRP.pairCost`, `PaperLib.VehicleRouting.CVRP.Instance.routeDemand`, `PaperLib.VehicleRouting.CVRP.Instance.routeCost`, `PaperLib.VehicleRouting.CVRP.Instance.totalCost`, `PaperLib.VehicleRouting.CVRP.Instance.IsRouteCapFeasible`, `PaperLib.VehicleRouting.CVRP.IsRoutePartition`, `PaperLib.VehicleRouting.CVRP.Instance.IsFeasible`, `PaperLib.VehicleRouting.CVRP.Instance.IsFixedFleetFeasible`, `PaperLib.VehicleRouting.CVRP.Instance.IsOptimal`, `PaperLib.VehicleRouting.CVRP.Instance.IsFixedFleetOptimal`, `PaperLib.VehicleRouting.CVRP.Instance.excessViolation`.
- **Canonical constructions**: `PaperLib.VehicleRouting.CVRP.singletonRoutesSolution`, `PaperLib.VehicleRouting.CVRP.dropEmptyRoutes`.

**Main results**

- **Solution distance pseudometric**: `PaperLib.VehicleRouting.CVRP.solutionDist_self`, `PaperLib.VehicleRouting.CVRP.solutionDist_comm`, `PaperLib.VehicleRouting.CVRP.solutionDist_eq_zero_iff`, `PaperLib.VehicleRouting.CVRP.solutionDist_triangle`.
- **Costs and excess violation**: `PaperLib.VehicleRouting.CVRP.Instance.routeCost_reverse`, `PaperLib.VehicleRouting.CVRP.Instance.routeCost_nonneg`, `PaperLib.VehicleRouting.CVRP.Instance.totalCost_nonneg`, `PaperLib.VehicleRouting.CVRP.Instance.excessViolation_eq_zero_iff`, `PaperLib.VehicleRouting.CVRP.Instance.isFeasible_iff_excessViolation_eq_zero`.
- **Existence, bounds, and finiteness**: `PaperLib.VehicleRouting.CVRP.isFeasible_singletonRoutesSolution`, `PaperLib.VehicleRouting.CVRP.exists_isFeasible_iff`, `PaperLib.VehicleRouting.CVRP.totalDemand_le_card_mul_capacity`, `PaperLib.VehicleRouting.CVRP.Instance.IsFeasible.length_customers_eq`, `PaperLib.VehicleRouting.CVRP.Instance.IsFeasible.numRoutes_le`, `PaperLib.VehicleRouting.CVRP.Instance.IsFeasible.length_route_le`, `PaperLib.VehicleRouting.CVRP.Instance.IsFeasible.set_finite`, `PaperLib.VehicleRouting.CVRP.exists_isOptimal_of_exists_isFeasible`, `PaperLib.VehicleRouting.CVRP.exists_isFixedFleetOptimal_of_exists`, `PaperLib.VehicleRouting.CVRP.Instance.IsAdmissible.exists_isOptimal`.
- **Reversal, permutation, and empty-route invariances**: `PaperLib.VehicleRouting.CVRP.solutionEdgeSet_reverse_route`, `PaperLib.VehicleRouting.CVRP.solutionEdgeSet_reverse_all`, `PaperLib.VehicleRouting.CVRP.solutionEdgeSet_perm`, `PaperLib.VehicleRouting.CVRP.Instance.totalCost_perm`, `PaperLib.VehicleRouting.CVRP.Instance.isFeasible_perm`, `PaperLib.VehicleRouting.CVRP.solutionEdgeSet_dropEmptyRoutes`, `PaperLib.VehicleRouting.CVRP.totalCost_dropEmptyRoutes`, `PaperLib.VehicleRouting.CVRP.isFeasible_dropEmptyRoutes_of_partition`.

**Literature-linked results**

- *theorem, exact match* — Route-reversal cost invariance for symmetric CVRP instances and exact characterizations of capacity/fleet feasibility and optimality. (5 declarations; Toth & Vigo 2002; Lysgaard, Letchford & Eglese 2004)

**Sources**: [Toth & Vigo 2002](https://doi.org/10.1016/s0166-218x(01)00351-1), *Models, relaxations and exact approaches for the capacitated vehicle routing problem*; [Lysgaard, Letchford & Eglese 2004](https://doi.org/10.1007/s10107-003-0481-8), *A new branch-and-cut algorithm for the capacitated vehicle routing problem*


### Requester-Group Coupling, Route Shortcutting, and Post-Processing Surgery

`PaperLib.Optimization.Combinatorial.VehicleRouting.PickupDelivery` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/VehicleRouting/PickupDelivery.lean) · 72 public theorems · 17 definitions · 1,223 lines

Group-penalized pickup-and-delivery routing, local-search cardinality obstructions for all-or-none requester coupling, transitive chain and arc-sum shortcutting, arrival-load recomputation, and objective-preserving post-processing surgery for partially served requester groups over general request sets `R`, vehicle fleets `K`, requester sets `U`, and ordered time domains `τ`.

**Main definitions**

- **Requester groups and service indicators**: `PaperLib.VehicleRouting.requesterSet`, `PaperLib.VehicleRouting.IsGroupCoupled`, `PaperLib.VehicleRouting.unservedGroupPenalty`, and `PaperLib.VehicleRouting.servedPred`.
- **Shortcut closure, request removal, and load recomputation**: `PaperLib.VehicleRouting.HasShortcutClosure`, `PaperLib.VehicleRouting.keepNode`, `PaperLib.VehicleRouting.removeRequestsRoute`, `PaperLib.VehicleRouting.recomputeRouteLoad`, `PaperLib.VehicleRouting.recomputePlanLoad`, `PaperLib.VehicleRouting.removeRequestsPlan`, `PaperLib.VehicleRouting.hasUnservedGroupMember`, and `PaperLib.VehicleRouting.postProcessPartialPlan`.

**Main results**

- **Requester coupling and pair-insertion obstruction**: `PaperLib.VehicleRouting.pairwiseDisjoint_requesterSet`, `PaperLib.VehicleRouting.sum_card_requesterSet`, `PaperLib.VehicleRouting.isGroupCoupled_iff_eq_of_groupOf_eq`, `PaperLib.VehicleRouting.isGroupCoupled_iff_lt`, `PaperLib.VehicleRouting.unservedGroupPenalty_le_card`, `PaperLib.VehicleRouting.card_unserved_le_unservedGroupPenalty`, `PaperLib.VehicleRouting.unservedGroupPenalty_eq_card_unserved_of_isGroupCoupled`, `PaperLib.VehicleRouting.eq_false_on_requesterSet_of_card_toggle_le_two`, and `PaperLib.VehicleRouting.not_exists_pair_toggle_of_three_le_card`.
- **Shortcut-closed digraphs, chain filtering, and route request removal**: `PaperLib.VehicleRouting.hasShortcutClosure_standardArcDigraph`, `PaperLib.VehicleRouting.HasShortcutClosure.hasBypassArcs`, `PaperLib.VehicleRouting.isChain_filter_of_trans`, `PaperLib.VehicleRouting.isChain_filter_of_trans_on`, `PaperLib.VehicleRouting.pathArcSum_sublist_le`, `PaperLib.VehicleRouting.pathArcSum_filter_le`, `PaperLib.VehicleRouting.head?_removeRequestsRoute_of_startDepot`, `PaperLib.VehicleRouting.getLast?_removeRequestsRoute_of_endDepot`, and `PaperLib.VehicleRouting.idxOf_removeRequestsRoute_lt_of_idxOf_lt`.
- **Arrival-load recomputation and request-removal feasibility**: `PaperLib.VehicleRouting.eq_recomputeRouteLoad_of_isLoadFeasibleRoute`, `PaperLib.VehicleRouting.isChain_recomputeRouteLoad_of_nodup`, `PaperLib.VehicleRouting.recomputeRouteLoad_removeRequestsRoute_bounds`, `PaperLib.VehicleRouting.isTimeFeasibleRoute_removeRequestsRoute`, `PaperLib.VehicleRouting.isLoadFeasibleRoute_removeRequestsPlan`, `PaperLib.VehicleRouting.isPathFeasible_removeRequestsPlan`, `PaperLib.VehicleRouting.routeDuration_sublist_le`, `PaperLib.VehicleRouting.routeDuration_removeRequestsRoute_le`, and `PaperLib.VehicleRouting.totalRouteDuration_removeRequestsPlan_le`.
- **Partial-group post-processing surgery and triangle-inequality sharpness**: `PaperLib.VehicleRouting.isPathFeasible_postProcessPartialPlan`, `PaperLib.VehicleRouting.isGroupCoupled_postProcessPartialPlan`, `PaperLib.VehicleRouting.unservedGroupPenalty_postProcessPartialPlan_eq`, `PaperLib.VehicleRouting.card_unserved_postProcessPartialPlan_eq`, `PaperLib.VehicleRouting.totalRouteDuration_postProcessPartialPlan_le`, and `PaperLib.VehicleRouting.exists_removeRequests_infeasible_without_triangle`.

**Literature-linked results**

- *theorem, close match* — Preservation of time-window, load, and path feasibility and non-increase of route duration under request-removal shortcutting. (4 declarations; Berbeglia, Cordeau, Gribkovskaia & Laporte 2007)

**Sources**: [Berbeglia, Cordeau, Gribkovskaia & Laporte 2007](https://doi.org/10.1007/s11750-007-0009-0), *Static pickup and delivery problems: a classification scheme and survey*; [Toth & Vigo 2002](https://doi.org/10.1016/s0166-218x(01)00351-1), *Models, relaxations and exact approaches for the capacitated vehicle routing problem*


### Successor-Variable Constraint-Programming Formulation and Path Equivalence

`PaperLib.Optimization.Combinatorial.VehicleRouting.Successor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/VehicleRouting/Successor.lean) · 63 public theorems · 16 definitions · 1,441 lines

Successor-pointer Constraint Programming (CP) representation of Pickup-and-Delivery Problems with Time Windows (PDPTW) over general request sets `R`, vehicle sets `K`, and time domains `τ`, establishing the exact structural and duration-preserving equivalence between path-based route plans (`RoutePlan` / `IsPathFeasible`) and Kilby–Shaw / OR-Tools successor assignments (`CPAssignment` / `IsCPFeasible`), together with a subtour separation witness on zero-duration networks.

**Main definitions**

- **Successor carrier and vehicle encoding**: `PaperLib.VehicleRouting.CPAssignment` and `PaperLib.VehicleRouting.vehicleFinEquiv`.
- **Core propagation, standard VRP routing, and CP objective**: `PaperLib.VehicleRouting.IsCoreModelFeasible`, `PaperLib.VehicleRouting.IsStandardVRPRouting`, `PaperLib.VehicleRouting.IsCPFeasible`, and `PaperLib.VehicleRouting.cpTotalDuration`.
- **Conversions between route plans and CP assignments**: `PaperLib.VehicleRouting.traceNextChain`, `PaperLib.VehicleRouting.toRoutePlan`, `PaperLib.VehicleRouting.nextInRoute`, `PaperLib.VehicleRouting.assignedVehicle`, `PaperLib.VehicleRouting.toCPAssignment`, and `PaperLib.VehicleRouting.toCPAssignmentCanonical`.
- **Benchmark and subtour separation witnesses**: `PaperLib.VehicleRouting.benchmarkCPAssignment`, `PaperLib.VehicleRouting.subtourNetwork`, and `PaperLib.VehicleRouting.cyclicCPAssignment`.

**Main results**

- **Structural invariants and monotonicity**: `PaperLib.VehicleRouting.IsCPFeasible.active_pickup_eq_dropoff`, `PaperLib.VehicleRouting.precedes_of_pos_step`, `PaperLib.VehicleRouting.cpTotalDuration_nonneg`, and `PaperLib.VehicleRouting.toCPAssignmentCanonical_eq_toCPAssignment_of_all_served`.
- **Path–CP equivalence and fleet-wide duration bounds**: `PaperLib.VehicleRouting.IsStandardVRPRouting.mem_toRoutePlan_routes_iff`, `PaperLib.VehicleRouting.IsStandardVRPRouting.totalRouteDuration_toRoutePlan`, `PaperLib.VehicleRouting.IsCPFeasible.toRoutePlan_isPathFeasible`, `PaperLib.VehicleRouting.IsPathFeasible.toRoutePlan_routes_toCPAssignmentCanonical`, `PaperLib.VehicleRouting.IsPathFeasible.toCPAssignment_isCPFeasible`, `PaperLib.VehicleRouting.IsPathFeasible.cpTotalDuration_toCPAssignmentCanonical`, `PaperLib.VehicleRouting.exists_isPathFeasible_served_iff_exists_isCPFeasible`, `PaperLib.VehicleRouting.exists_isPathFeasible_iff_exists_isCPFeasible`, `PaperLib.VehicleRouting.cpTotalDuration_le_card_mul_maxShift`, and `PaperLib.VehicleRouting.cpTotalDuration_le_card_mul_maxShift_int`.
- **Benchmark and subtour separation theorems**: `PaperLib.VehicleRouting.isCPFeasible_benchmarkCPAssignment`, `PaperLib.VehicleRouting.subtourNetwork_properties`, `PaperLib.VehicleRouting.isCoreModelFeasible_cyclicCPAssignment`, `PaperLib.VehicleRouting.not_isStandardVRPRouting_cyclicCPAssignment`, and `PaperLib.VehicleRouting.exists_isCoreModelFeasible_cyclic_not_isCPFeasible`.

**Literature-linked results**

- *theorem, close match* — Exact feasibility and duration equivalence between path-based and successor-variable CP formulations of PDPTW, with cyclic-subtour separation witness. (5 declarations; Berbeglia, Cordeau, Gribkovskaia & Laporte 2007; Toth & Vigo 2002)

**Sources**: [Berbeglia, Cordeau, Gribkovskaia & Laporte 2007](https://doi.org/10.1007/s11750-007-0009-0), *Static pickup and delivery problems: a classification scheme and survey*; [Toth & Vigo 2002](https://doi.org/10.1016/s0166-218x(01)00351-1), *Models, relaxations and exact approaches for the capacitated vehicle routing problem*


### Weighted Set Cover, Weighted Set Partitioning, and Downward-Closed Uncrossing

`PaperLib.Optimization.Combinatorial.WeightedSetCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/Combinatorial/WeightedSetCover.lean) · 116 public theorems · 16 definitions · 1,418 lines

Reusable combinatorial optimization infrastructure for the Weighted Set Cover Problem (WSCP) and Weighted Set Partitioning Problem (WSPP) over finite set families `ℋ : Finset (Finset α)`:

1. **Set-cover objective (`setCoverCost`)**: additive cost `∑ Q ∈ 𝒞, c Q` over an additive commutative monoid `K`, with empty, singleton, insertion, erasure, and subset-monotonicity API.
2. **Nonempty downward closure and cost monotonicity**: `IsNonemptyDownwardClosed` (requiring closure under nonempty subsets so `∅` may be excluded from `ℋ`), `IsSetCostMonotone`, and `IsStrictSetCostMonotone`.
3. **Weighted set partitioning and budget-preserving uncrossing**: `IsWeightedSetPartition` and `exists_isWeightedSetPartition_budget_le_of_cover`, refining any feasible cover `𝒞` in a nonempty downward-closed family `ℋ` into a disjoint nonempty partition `P` without increasing two simultaneous monotone nonnegative costs `(c, w)` or the cardinality `P.card ≤ 𝒞.card`.
4. **Optimality, strict-monotonicity collapse, and extended optimal values**: `IsOptimalSetCover`, `IsOptimalSetPartition`, `IsOptimalSetCover.isWeightedSetPartition_of_strictMono`, `optSetCoverCost` and `optSetPartitionCost` in `WithTop K` (mapping infeasible instances to `⊤`), and `optSetPartitionCost_eq_optSetCoverCost_of_monotone`.
5. **Binary ILP formulation bridge**: `subfamilyIndicator`, `selectedSubfamily`, `binaryCoverCost`, `IsBinaryCoverVector`, and `IsBinaryPartitionVector` built on `Optimization.IsBinary`, proving exact feasibility and optimality equivalences for WSCP unconditionally and for WSPP under `∀ S ∈ ℋ, S ⊆ V ∧ S.Nonempty`.
6. **Non-vacuity and sharpness witnesses on `Fin 2` and `Fin 3`**: strict-monotone collapse witness, overlapping optimal cover under non-strict monotone cost, infinite and finite strict WSCP-vs-WSPP gaps when `IsNonemptyDownwardClosed` or `IsSetCostMonotone` fails, and binary partition ILP sharpness witnesses.

**Main declarations**

- `Optimization.setCoverCost`, `Optimization.setCoverCost_apply`, `Optimization.setCoverCost_empty`, `Optimization.setCoverCost_singleton`, `Optimization.setCoverCost_insert_of_notMem`, `Optimization.setCoverCost_erase_le`, `Optimization.setCoverCost_mono`.
- `Optimization.IsNonemptyDownwardClosed`, `Optimization.isNonemptyDownwardClosed_of_isLowerSet`, `Optimization.IsNonemptyDownwardClosed.singleton_mem`, `Optimization.IsNonemptyDownwardClosed.exists_singleton_mem`, `Optimization.IsSetCostMonotone`, `Optimization.IsStrictSetCostMonotone`, `Optimization.IsStrictSetCostMonotone.isSetCostMonotone`.
- `Optimization.IsWeightedSetPartition`, `Optimization.exists_isWeightedSetPartition_budget_le_of_cover`, `Optimization.exists_isWeightedSetPartition_cost_le_of_cover`, `Optimization.exists_isWeightedSetPartition_of_isCoveredBy`.
- `Optimization.IsOptimalSetCover`, `Optimization.IsOptimalSetPartition`, `Optimization.IsOptimalSetCover.isWeightedSetPartition_of_strictMono`, `Optimization.optSetCoverCost`, `Optimization.optSetPartitionCost`, `Optimization.exists_isOptimalSetCover_of_isCoveredBy`, `Optimization.exists_isOptimalSetPartition_of_isCoveredBy`, `Optimization.optSetCoverCost_le_optSetPartitionCost`, `Optimization.optSetPartitionCost_eq_optSetCoverCost_of_monotone`.
- `Optimization.subfamilyIndicator`, `Optimization.selectedSubfamily`, `Optimization.binaryCoverCost`, `Optimization.IsBinaryCoverVector`, `Optimization.IsBinaryPartitionVector`, `Optimization.isBinaryCoverVector_subfamilyIndicator_iff`, `Optimization.isBinaryPartitionVector_subfamilyIndicator_iff`, `Optimization.isOptimalSetCover_iff_binary`, `Optimization.isOptimalSetPartition_iff_binary`.
- `Optimization.wscpFamilyFin3`, `Optimization.wscpStrictCostFin3`, `Optimization.isOptimalSetCover_wscpWitnessFin3`, `Optimization.exists_isOptimalSetCover_not_isWeightedSetPartition_of_monotone`, `Optimization.exists_optSetCoverCost_lt_optSetPartitionCost_of_not_downwardClosed`, `Optimization.exists_optSetCoverCost_lt_optSetPartitionCost_of_not_monotone`, `Optimization.exists_isBinaryPartitionVector_not_isWeightedSetPartition_fin2`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Korte & Vygen 2012](https://doi.org/10.1007/3-540-29297-7), *Combinatorial Optimization: Theory and Algorithms*


