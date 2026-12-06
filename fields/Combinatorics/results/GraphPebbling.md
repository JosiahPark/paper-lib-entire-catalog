# Graph Pebbling

Area `PaperLib.Combinatorics.GraphPebbling` of DeepMind's PaperLib: 9 modules, 394 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BoxProduct` | 54 | Cartesian Box-Product Fiber Composition for Graph Pebbling |
| `Defs` | 124 | Graph Pebbling Distributions, Legal Moves, Walk Transport, and Optimal Pebbling Numbers |
| `PathGraph` | 5 | Exact Pebbling Numbers of Path Graphs and Separation Witnesses |
| `PebblingNumber` | 50 | Classical Worst-Case Graph Pebbling Numbers and Reachability Barriers |
| `Rooted` | 45 | Rooted Graph Pebbling Numbers and Transfer Helpers |
| `Tree` | 25 | Subtree Accumulation, Exact Root Solvability on Trees, and Optimal Path Bounds |
| `TreeFormula` | 25 | Chung's Rooted Tree Pebbling Theorem |
| `WeightBound` | 45 | Hurlbert--Chung Weight Function, Single-Stack Reachability, and Small-Graph Pebbling Numbers |
| `WeightMethod` | 21 | Hurlbert's Weight Function Lemma and Cycle Pebbling Numbers |

### Cartesian Box-Product Fiber Composition for Graph Pebbling

`PaperLib.Combinatorics.GraphPebbling.BoxProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/BoxProduct.lean) · 54 public theorems · 3 definitions · 686 lines

Lifting of pebbling distributions and legal move sequences into fibers and slices of the Cartesian box product `G □ H`, together with the Herscovici--Hester--Hurlbert fiber-wise product composition theorem and resulting upper bounds on `optimalDemandPebblingNumber` and `optimalPebblingNumber`:

1. **Fiber lifts, slice lifts, and fiber-wise distributions**: vertical fiber lift `SimpleGraph.pebblingLiftLeft`, horizontal slice lift `SimpleGraph.pebblingLiftRight`, and fiber-wise product distribution `SimpleGraph.pebblingBoxFiberDist`, with evaluation, additivity, monotonicity, sum decomposition, and pebble-size formulas.
2. **Move lifting and composition**: `SimpleGraph.PebblingStep.boxProdLeft`, `SimpleGraph.PebblingSteps.boxProdLeft`, `SimpleGraph.PebblingStep.boxProdRight`, `SimpleGraph.PebblingSteps.boxProdRight`, minimum positive pile-size preservation `SimpleGraph.le_pebblingBoxFiberDist_of_pos`, and the Herscovici--Hester--Hurlbert composition theorems `SimpleGraph.IsDemandSolvable.pebblingBoxFiberDist` and `SimpleGraph.IsPebblingSolvable.pebblingBoxFiberDist`.
3. **Optimal pebbling bounds on `G □ H`**: `SimpleGraph.optimalDemandPebblingNumber_boxProd_le_sum`, `SimpleGraph.optimalPebblingNumber_boxProd_le_sum`, `SimpleGraph.optimalDemandPebblingNumber_boxProd_le_mul`, `SimpleGraph.optimalPebblingNumber_boxProd_le_mul`, and box-product commutativity.
4. **Concrete sharpness witnesses**: the `3`-pebble optimal-pebbling bound on `(⊤ : SimpleGraph (Fin 2)) □ (⊤ : SimpleGraph (Fin 2))` strictly beating `2 * 2 = 4`, and equality on edgeless box products `(⊥ : SimpleGraph V) □ (⊥ : SimpleGraph W)`.

**Main declarations**

- `SimpleGraph.pebblingLiftLeft`, `SimpleGraph.pebblingLiftRight`, `SimpleGraph.pebblingBoxFiberDist`
- `SimpleGraph.pebblingBoxFiberDist_eq_sum_pebblingLiftLeft`, `SimpleGraph.pebblingSize_pebblingBoxFiberDist`
- `SimpleGraph.PebblingStep.boxProdLeft`, `SimpleGraph.PebblingSteps.boxProdLeft`, `SimpleGraph.PebblingStep.boxProdRight`, `SimpleGraph.PebblingSteps.boxProdRight`
- `SimpleGraph.le_pebblingBoxFiberDist_of_pos`
- `SimpleGraph.IsDemandSolvable.pebblingBoxFiberDist`, `SimpleGraph.IsPebblingSolvable.pebblingBoxFiberDist`
- `SimpleGraph.optimalDemandPebblingNumber_boxProd_le_sum`, `SimpleGraph.optimalPebblingNumber_boxProd_le_sum`, `SimpleGraph.optimalDemandPebblingNumber_boxProd_le_mul`, `SimpleGraph.optimalPebblingNumber_boxProd_le_mul`
- `SimpleGraph.optimalPebblingNumber_top_fin_two_boxProd_le`, `SimpleGraph.optimalPebblingNumber_top_fin_two_boxProd_lt_mul`, `SimpleGraph.optimalPebblingNumber_bot_boxProd_bot`

**Literature-linked results**

- *theorem, related* — Fiber-wise product composition theorems and upper bounds on pebbling and optimal pebbling numbers of G box H. (18 declarations; Herscovici 2002; Clarke, Hochberg & Hurlbert 1997; Moews 1992)
- *theorem, related* — Fiber-wise product composition theorems and upper bounds on pebbling and optimal pebbling numbers of G box H. (2 declarations; Herscovici 2002; Clarke, Hochberg & Hurlbert 1997; Moews 1992)
- *theorem, related* — Fiber-wise product composition theorems and upper bounds on pebbling and optimal pebbling numbers of G box H. (18 declarations; Herscovici 2002; Clarke, Hochberg & Hurlbert 1997; Moews 1992)
- *theorem, related* — Fiber-wise product composition theorems and upper bounds on pebbling and optimal pebbling numbers of G box H. (16 declarations; Herscovici 2002; Clarke, Hochberg & Hurlbert 1997; Moews 1992)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Herscovici 2002](https://doi.org/10.1002/jgt.10080), *Graham's pebbling conjecture on products of cycles*; [Clarke, Hochberg & Hurlbert 1997](https://doi.org/10.1002/(sici)1097-0118(199706)25:2<119::aid-jgt3>3.0.co;2-p), *Pebbling in diameter two graphs and products of paths*; [Moews 1992](https://doi.org/10.1016/0095-8956(92)90043-w), *Pebbling graphs*


### Graph Pebbling Distributions, Legal Moves, Walk Transport, and Optimal Pebbling Numbers

`PaperLib.Combinatorics.GraphPebbling.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/Defs.lean) · 124 public theorems · 13 definitions · 912 lines

Foundational definitions and structural API for optimal graph pebbling and demand $T$-pebbling on `SimpleGraph V`:

1. **Distributions and single stacks**: total pebble count `SimpleGraph.pebblingSize` and isolated single-stack configuration `SimpleGraph.pebblingSingleStack` (without `[DecidableEq V]`).
2. **Legal moves and multi-step sequences**: single-step relation `SimpleGraph.PebblingStep`, computable move operator `SimpleGraph.pebblingMove`, reflexive-transitive closure `SimpleGraph.PebblingSteps`, size loss, superposition, pointwise monotonicity, supergraph monotonicity, and graph isomorphism transport.
3. **Walk transport**: edge halving `SimpleGraph.PebblingSteps.pebblingSingleStack_adj` and walk transport `SimpleGraph.Walk.pebblingSteps_pebblingSingleStack`.
4. **Solvability and optimal pebbling numbers**: `SimpleGraph.CanReachTarget`, `SimpleGraph.PebblingReachable`, `SimpleGraph.IsDemandSolvable`, `SimpleGraph.IsPebblingSolvable`, `SimpleGraph.IsOptimalDemandPebblingNumber`, `SimpleGraph.IsOptimalPebblingNumber`, `SimpleGraph.optimalDemandPebblingNumber` ($o_T(G)$), and `SimpleGraph.optimalPebblingNumber` ($o(G) = o_1(G)$), with attainment, bounds, subadditivity, isomorphism invariance, and `Fin 2` benchmarks.

**Main declarations**

- `SimpleGraph.pebblingSize`, `SimpleGraph.pebblingSingleStack`, `SimpleGraph.pebblingMove`
- `SimpleGraph.PebblingStep`, `SimpleGraph.PebblingSteps`
- `SimpleGraph.PebblingStep.pebblingSize_add_one`, `SimpleGraph.PebblingSteps.pebblingSize_le`, `SimpleGraph.PebblingSteps.exists_le_of_le`, `SimpleGraph.PebblingSteps.finset_sum`
- `SimpleGraph.PebblingSteps.pebblingSingleStack_adj`, `SimpleGraph.Walk.pebblingSteps_pebblingSingleStack`, `SimpleGraph.Walk.canReachTarget_pebblingSingleStack`
- `SimpleGraph.CanReachTarget`, `SimpleGraph.PebblingReachable`, `SimpleGraph.IsDemandSolvable`, `SimpleGraph.IsPebblingSolvable`
- `SimpleGraph.IsOptimalDemandPebblingNumber`, `SimpleGraph.IsOptimalPebblingNumber`, `SimpleGraph.optimalDemandPebblingNumber`, `SimpleGraph.optimalPebblingNumber`

**Literature-linked results**

- *theorem, related* — Weight-loss, superposition, walk-transport, and supergraph monotonicity properties of legal graph pebbling sequences. (18 declarations; Chung 1989; Bunde, Chambers, Cranston et al. 2007; Hurlbert 2012)
- *theorem, related* — Weight-loss, superposition, walk-transport, and supergraph monotonicity properties of legal graph pebbling sequences. (18 declarations; Chung 1989; Bunde, Chambers, Cranston et al. 2007; Hurlbert 2012)
- *theorem, related* — Weight-loss, superposition, walk-transport, and supergraph monotonicity properties of legal graph pebbling sequences. (17 declarations; Chung 1989; Bunde, Chambers, Cranston et al. 2007; Hurlbert 2012)
- *theorem, related* — Weight-loss, superposition, walk-transport, and supergraph monotonicity properties of legal graph pebbling sequences. (18 declarations; Chung 1989; Bunde, Chambers, Cranston et al. 2007; Hurlbert 2012)
- *theorem, related* — Weight-loss, superposition, walk-transport, and supergraph monotonicity properties of legal graph pebbling sequences. (18 declarations; Chung 1989; Bunde, Chambers, Cranston et al. 2007; Hurlbert 2012)
- *theorem, related* — Weight-loss, superposition, walk-transport, and supergraph monotonicity properties of legal graph pebbling sequences. (18 declarations; Chung 1989; Bunde, Chambers, Cranston et al. 2007; Hurlbert 2012)
- *theorem, related* — Weight-loss, superposition, walk-transport, and supergraph monotonicity properties of legal graph pebbling sequences. (17 declarations; Chung 1989; Bunde, Chambers, Cranston et al. 2007; Hurlbert 2012)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Chung 1989](https://doi.org/10.1137/0402041), *Pebbling in Hypercubes*; [Bunde, Chambers, Cranston et al. 2007](https://doi.org/10.1002/jgt.20278), *Pebbling and optimal pebbling in graphs*; [Hurlbert 2012](https://doi.org/10.1016/j.dam.2012.03.010), *General graph pebbling*


### Exact Pebbling Numbers of Path Graphs and Separation Witnesses

`PaperLib.Combinatorics.GraphPebbling.PathGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/PathGraph.lean) · 5 public theorems · 0 definitions · 389 lines

This module establishes the exact rooted and global worst-case pebbling numbers of finite path graphs `SimpleGraph.pathGraph n` (`1 ≤ n`), together with concrete separation witnesses on `pathGraph 3` and the two-vertex edgeless graph `⊥ : SimpleGraph (Fin 2)`:

1. **Exact rooted path pebbling number**: `SimpleGraph.rootPebblingNumber_pathGraph`: $\pi(P_n, r) = 2^r + 2^{n - 1 - r} - 1$.
2. **Endpoint maximality and global path pebbling number**: `SimpleGraph.rootPebblingNumber_pathGraph_le_endpoints` and `SimpleGraph.pebblingNumber_pathGraph` ($\pi(P_n) = 2^{n - 1}$).
3. **Separation witnesses**: `SimpleGraph.pebblingNumber_bot_fin_two` ($\pi(\overline{K}_2) = \infty$) and `SimpleGraph.rootPebblingNumber_pathGraph_three_witness` ($\pi(P_3, 1) = 3 < 4 = \pi(P_3, 0)$).

**Main declarations**

- `SimpleGraph.rootPebblingNumber_pathGraph`
- `SimpleGraph.rootPebblingNumber_pathGraph_le_endpoints`
- `SimpleGraph.pebblingNumber_pathGraph`
- `SimpleGraph.pebblingNumber_bot_fin_two`
- `SimpleGraph.rootPebblingNumber_pathGraph_three_witness`

**Literature-linked results**

- *theorem, related* — Exact formulas for rootPebblingNumber and pebblingNumber of pathGraph n and separation witnesses on P_3 and K_2^c. (5 declarations; Chung 1989; Clarke, Hochberg & Hurlbert 1997; Hurlbert 2013)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Chung 1989](https://doi.org/10.1137/0402041), *Pebbling in Hypercubes*; [Clarke, Hochberg & Hurlbert 1997](https://doi.org/10.1002/(sici)1097-0118(199706)25:2<119::aid-jgt3>3.0.co;2-p), *Pebbling in diameter two graphs and products of paths*; [Hurlbert 2013](https://doi.org/10.1201/b16132-83), *Graph Pebbling*


### Classical Worst-Case Graph Pebbling Numbers and Reachability Barriers

`PaperLib.Combinatorics.GraphPebbling.PebblingNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/PebblingNumber.lean) · 50 public theorems · 6 definitions · 853 lines

This module develops classical worst-case demand $T$-pebbling and unit-demand pebbling numbers $\pi_T(G), \pi(G) \in \mathbb{N} \cup \{\infty\}$ on finite simple graphs, together with general neighborhood-barrier and bounded-stack perturbation theorems for target reachability on arbitrary (possibly infinite) simple graphs:

1. **Sub-distribution extraction and universal pebbling predicates**: extraction of a sub-distribution `D₀ ≤ D` of any prescribed size `t ≤ pebblingSize D` (`SimpleGraph.exists_le_pebblingSize_eq`), universal `T`-pebbling and unit-demand pebbling predicates `SimpleGraph.IsDemandPebblingUniversal` and `SimpleGraph.IsPebblingUniversal`, equivalence between exact-size (`|D| = t`) and threshold (`t ≤ |D|`) formulations, upward size monotonicity, downward demand monotonicity, supergraph monotonicity, and graph isomorphism invariance.
2. **Classical worst-case pebbling numbers in `ℕ∞` and blocking characterization**: `SimpleGraph.demandPebblingNumber` ($\pi_T(G)$) and `SimpleGraph.pebblingNumber` ($\pi(G) = \pi_1(G)$), Galois connection lemmas (`demandPebblingNumber_le_coe_iff`, `pebblingNumber_le_coe_iff`), blocking predicates `SimpleGraph.IsDemandPebblingBlocking` and `SimpleGraph.IsPebblingBlocking`, and the blocking-supremum formulas `SimpleGraph.demandPebblingNumber_eq_sSup_blocking_add_one` and `SimpleGraph.pebblingNumber_eq_sSup_blocking_add_one`.
3. **Monotonicity, bounds, Pigeonhole connectivity characterization, and exact benchmarks**: zero-demand and empty-graph evaluations, monotonicity, comparisons `o_T(G) ≤ π_T(G)`, `|V| ≤ π(G)`, and `2 ^ G.dist u v ≤ π(G)` for reachable pairs, the Pigeonhole upper bound `SimpleGraph.pebblingNumber_le_of_preconnected`, the finiteness equivalences `SimpleGraph.pebblingNumber_lt_top_iff`, `SimpleGraph.pebblingNumber_lt_top_iff_connected`, and `SimpleGraph.pebblingNumber_eq_top_iff_not_connected`, and exact evaluations `π(K_V) = |V|` (`SimpleGraph.pebblingNumber_top`) and `π(⊥) = ⊤` on nontrivial vertex types (`SimpleGraph.pebblingNumber_bot_of_nontrivial`).
4. **Reachability barriers and bounded-stack perturbations**: the single-step vertex-increment bound `SimpleGraph.PebblingStep.apply_le_add_one`, the neighborhood-barrier theorem `SimpleGraph.not_pebblingReachable_add_of_forall_adj`, and the demand-`2` bounded single-stack perturbation theorems `SimpleGraph.not_canReachTarget_two_add_pebblingSingleStack_one` and `SimpleGraph.not_canReachTarget_two_add_pebblingSingleStack_two` on arbitrary `SimpleGraph V` (without `[Fintype V]`).

**Main declarations**

- `SimpleGraph.exists_le_pebblingSize_eq`
- `SimpleGraph.IsDemandPebblingUniversal`, `SimpleGraph.IsPebblingUniversal`, `SimpleGraph.isDemandPebblingUniversal_iff_forall_le`, `SimpleGraph.isPebblingUniversal_iff_forall_le`
- `SimpleGraph.demandPebblingNumber`, `SimpleGraph.pebblingNumber`, `SimpleGraph.demandPebblingNumber_le_coe_iff`, `SimpleGraph.pebblingNumber_le_coe_iff`, `SimpleGraph.lt_demandPebblingNumber_iff`, `SimpleGraph.lt_pebblingNumber_iff`, `SimpleGraph.demandPebblingNumber_eq_top_iff`, `SimpleGraph.pebblingNumber_eq_top_iff`
- `SimpleGraph.IsDemandPebblingBlocking`, `SimpleGraph.IsPebblingBlocking`, `SimpleGraph.demandPebblingNumber_eq_sSup_blocking_add_one`, `SimpleGraph.pebblingNumber_eq_sSup_blocking_add_one`
- `SimpleGraph.optimalDemandPebblingNumber_le_demandPebblingNumber`, `SimpleGraph.optimalPebblingNumber_le_pebblingNumber`, `SimpleGraph.card_le_pebblingNumber`, `SimpleGraph.two_pow_dist_le_pebblingNumber`
- `SimpleGraph.pebblingNumber_le_of_preconnected`, `SimpleGraph.pebblingNumber_lt_top_iff`, `SimpleGraph.pebblingNumber_lt_top_iff_connected`, `SimpleGraph.pebblingNumber_eq_top_iff_not_connected`, `SimpleGraph.pebblingNumber_top`, `SimpleGraph.pebblingNumber_bot_of_nontrivial`
- `SimpleGraph.PebblingStep.apply_le_add_one`, `SimpleGraph.not_pebblingReachable_add_of_forall_adj`, `SimpleGraph.not_canReachTarget_two_add_pebblingSingleStack_one`, `SimpleGraph.not_canReachTarget_two_add_pebblingSingleStack_two`

**Literature-linked results**

- *theorem, related* — Neighborhood-barrier lower bounds, bounded-stack reachability bounds, and upper bounds on pi_T(G). (10 declarations; Chung 1989; Moews 1992; Hurlbert 2012)
- *theorem, related* — Neighborhood-barrier lower bounds, bounded-stack reachability bounds, and upper bounds on pi_T(G). (18 declarations; Chung 1989; Moews 1992; Hurlbert 2012)
- *theorem, related* — Neighborhood-barrier lower bounds, bounded-stack reachability bounds, and upper bounds on pi_T(G). (18 declarations; Chung 1989; Moews 1992; Hurlbert 2012)
- *theorem, related* — Neighborhood-barrier lower bounds, bounded-stack reachability bounds, and upper bounds on pi_T(G). (4 declarations; Chung 1989; Moews 1992; Hurlbert 2012)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chung 1989](https://doi.org/10.1137/0402041), *Pebbling in Hypercubes*; [Moews 1992](https://doi.org/10.1016/0095-8956(92)90043-w), *Pebbling graphs*; [Hurlbert 2012](https://doi.org/10.1016/j.dam.2012.03.010), *General graph pebbling*


### Rooted Graph Pebbling Numbers and Transfer Helpers

`PaperLib.Combinatorics.GraphPebbling.Rooted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/Rooted.lean) · 45 public theorems · 4 definitions · 544 lines

This module develops the rooted worst-case graph pebbling theory extending `PaperLib.Combinatorics.GraphPebbling.Defs` and `PaperLib.Combinatorics.GraphPebbling.PebblingNumber`:

1. **In-place transfer helpers**: `SimpleGraph.PebblingSteps.transfer_mul`, `SimpleGraph.CanReachTarget.of_two_pow_walk`, and `SimpleGraph.PebblingReachable.of_two_pow_walk` / `of_two_pow_dist`.
2. **Rooted pebbling universality and rooted pebbling numbers**: `SimpleGraph.IsDemandRootPebblingUniversal`, `SimpleGraph.IsRootPebblingUniversal`, `SimpleGraph.demandRootPebblingNumber` ($\pi_T(G, r)$), and `SimpleGraph.rootPebblingNumber` ($\pi(G, r) = \pi_1(G, r)$) in `ℕ∞`, with `_def` and `@[simp]` `_iff` / Galois API.
3. **Supremum relation, finiteness, and rooted lower bounds**: `SimpleGraph.demandPebblingNumber_eq_iSup_demandRootPebblingNumber`, `SimpleGraph.pebblingNumber_eq_iSup_rootPebblingNumber`, `SimpleGraph.rootPebblingNumber_le_pebblingNumber`, `SimpleGraph.rootPebblingNumber_lt_top_iff_forall_reachable`, `SimpleGraph.rootPebblingNumber_lt_top_iff_preconnected`, `SimpleGraph.rootPebblingNumber_eq_sSup_blocking_add_one`, `SimpleGraph.add_one_le_rootPebblingNumber_of_blocking`, `SimpleGraph.two_pow_dist_le_rootPebblingNumber`, supergraph antitonicity, and graph isomorphism invariance.

**Main declarations**

- `SimpleGraph.PebblingSteps.transfer_mul`
- `SimpleGraph.CanReachTarget.of_two_pow_walk`, `SimpleGraph.PebblingReachable.of_two_pow_walk`, `SimpleGraph.PebblingReachable.of_two_pow_dist`
- `SimpleGraph.IsDemandRootPebblingUniversal`, `SimpleGraph.IsRootPebblingUniversal`
- `SimpleGraph.demandRootPebblingNumber`, `SimpleGraph.rootPebblingNumber`
- `SimpleGraph.demandPebblingNumber_eq_iSup_demandRootPebblingNumber`, `SimpleGraph.pebblingNumber_eq_iSup_rootPebblingNumber`, `SimpleGraph.rootPebblingNumber_le_pebblingNumber`
- `SimpleGraph.rootPebblingNumber_lt_top_iff_forall_reachable`, `SimpleGraph.rootPebblingNumber_lt_top_iff_preconnected`, `SimpleGraph.rootPebblingNumber_eq_sSup_blocking_add_one`
- `SimpleGraph.add_one_le_rootPebblingNumber_of_blocking`, `SimpleGraph.two_pow_dist_le_rootPebblingNumber`

**Literature-linked results**

- *theorem, related* — Distance-power reachability bounds, in-place move transfer lemmas, and inequalities between rooted and global pebbling numbers. (7 declarations; Chung 1989; Moews 1992; Clarke, Hochberg & Hurlbert 1997)
- *theorem, related* — Distance-power reachability bounds, in-place move transfer lemmas, and inequalities between rooted and global pebbling numbers. (18 declarations; Chung 1989; Moews 1992; Clarke, Hochberg & Hurlbert 1997)
- *theorem, related* — Distance-power reachability bounds, in-place move transfer lemmas, and inequalities between rooted and global pebbling numbers. (18 declarations; Chung 1989; Moews 1992; Clarke, Hochberg & Hurlbert 1997)
- *theorem, related* — Distance-power reachability bounds, in-place move transfer lemmas, and inequalities between rooted and global pebbling numbers. (2 declarations; Chung 1989; Moews 1992; Clarke, Hochberg & Hurlbert 1997)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Chung 1989](https://doi.org/10.1137/0402041), *Pebbling in Hypercubes*; [Moews 1992](https://doi.org/10.1016/0095-8956(92)90043-w), *Pebbling graphs*; [Clarke, Hochberg & Hurlbert 1997](https://doi.org/10.1002/(sici)1097-0118(199706)25:2<119::aid-jgt3>3.0.co;2-p), *Pebbling in diameter two graphs and products of paths*


### Subtree Accumulation, Exact Root Solvability on Trees, and Optimal Path Bounds

`PaperLib.Combinatorics.GraphPebbling.Tree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/Tree.lean) · 25 public theorems · 1 definitions · 717 lines

Exact characterization of target and global pebbling solvability on finite trees `(hG : G.IsTree)` via the bottom-up rooted subtree accumulation `SimpleGraph.IsTree.treeMaxPebbles`, together with exact optimal pebbling evaluations on small path graphs `SimpleGraph.pathGraph n` and a tree sharpness counterexample for the Hurlbert--Chung dyadic weight bound.

**Main declarations**

- **Rooted subtree pebble accumulation**: `SimpleGraph.IsTree.treeMaxPebbles`, `SimpleGraph.IsTree.treeMaxPebbles_eq_toFinset`, `SimpleGraph.IsTree.treeMaxPebbles_eq`, `SimpleGraph.IsTree.treeMaxPebbles_of_children_empty`, `SimpleGraph.IsTree.le_treeMaxPebbles`, `SimpleGraph.IsTree.treeMaxPebbles_zero`, `SimpleGraph.IsTree.treeMaxPebbles_congr_sector`, `SimpleGraph.IsTree.treeMaxPebbles_mono_sector`, `SimpleGraph.IsTree.treeMaxPebbles_mono`, `SimpleGraph.IsTree.treeMaxPebbles_add_le`, `SimpleGraph.Iso.treeMaxPebbles_eq`.
- **Subtree achievability, step non-increase, and exact root solvability**: `SimpleGraph.IsTree.exists_pebblingSteps_treeMaxPebbles`, `SimpleGraph.IsTree.exists_pebblingSteps_root_treeMaxPebbles`, `SimpleGraph.IsTree.treeMaxPebbles_eq_of_isChild_step`, `SimpleGraph.IsTree.treeMaxPebbles_le_of_pebblingStep`, `SimpleGraph.IsTree.treeMaxPebbles_le_of_pebblingSteps`, `SimpleGraph.IsTree.apply_root_le_treeMaxPebbles`, `SimpleGraph.IsTree.isGreatest_pebblingSteps_root`, `SimpleGraph.IsTree.exists_pebblingSteps_le_root_iff`, `SimpleGraph.IsTree.pebblingReachable_iff_one_le_treeMaxPebbles`, `SimpleGraph.IsTree.isPebblingSolvable_iff_forall_one_le_treeMaxPebbles`.
- **Exact small path graph optimal pebbling numbers and weight-sharpness witness**: `SimpleGraph.pebblingWeight_eq_one_and_not_pebblingReachable_pathGraph_three`, `SimpleGraph.optimalPebblingNumber_pathGraph_one`, `SimpleGraph.optimalPebblingNumber_pathGraph_two`, `SimpleGraph.optimalPebblingNumber_pathGraph_three`, `SimpleGraph.optimalPebblingNumber_pathGraph_four`.

**Literature-linked results**

- *theorem, related* — Exact solvability characterization on finite trees via treeMaxPebbles and optimal pebbling evaluations on path graphs. (18 declarations; Moews 1992; Bunde, Chambers, Cranston et al. 2007; Fu & Shiue 2000)
- *theorem, related* — Exact solvability characterization on finite trees via treeMaxPebbles and optimal pebbling evaluations on path graphs. (7 declarations; Moews 1992; Bunde, Chambers, Cranston et al. 2007; Fu & Shiue 2000)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Moews 1992](https://doi.org/10.1016/0095-8956(92)90043-w), *Pebbling graphs*; [Bunde, Chambers, Cranston et al. 2007](https://doi.org/10.1002/jgt.20278), *Pebbling and optimal pebbling in graphs*; [Fu & Shiue 2000](https://doi.org/10.1016/s0012-365x(00)00008-x), *The optimal pebbling number of the complete m-ary tree*


### Chung's Rooted Tree Pebbling Theorem

`PaperLib.Combinatorics.GraphPebbling.TreeFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/TreeFormula.lean) · 25 public theorems · 5 definitions · 1,410 lines

This module proves Chung's exact formula for the rooted pebbling number of a finite tree:

1. **Monotone tree pebbling potential (`SimpleGraph.pebbleVal`)**: defines the recursive upward potential `pebbleVal` on a finite rooted tree `(T, r)`, proves it never increases at the root under arbitrary pebbling moves (`SimpleGraph.pebbleVal_le_of_pebblingStep`, `SimpleGraph.pebbleVal_le_of_pebblingSteps`), and establishes the exact reachability characterization `SimpleGraph.pebblingReachable_iff_one_le_pebbleVal`.
2. **Rooted path partitions (`SimpleGraph.RootedPathPartition`)**: defines partitions of `T.edgeSet` into edge-disjoint downward simple paths and proves the lower bound `SimpleGraph.sum_two_pow_sub_one_add_one_le_rootPebblingNumber` for any rooted path partition.
3. **Greedy partitions and Chung's formula (`SimpleGraph.IsGreedyRootedPathPartition`, `SimpleGraph.exists_greedyRootedPathPartition`, `SimpleGraph.rootPebblingNumber_tree_eq`)**: proves that every finite rooted tree admits a greedy rooted path partition and computes `T.rootPebblingNumber r = ∑ i, (2 ^ (P.path i).length - 1) + 1` via Hurlbert's tree strategies, illustrated by a sharpness witness on the 5-vertex broom tree (`SimpleGraph.broomTree_rootPebblingNumber_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`pebbleVal`, `pebbleVal_eq_sum`, `pebbleVal_eq`, `pebbleVal_mono_config`, `pebbleVal_le_of_pebblingStep`, `pebbleVal_le_of_pebblingSteps`, `pebblingReachable_iff_one_le_pebbleVal`, `RootedPathPartition`, `path_eq_uniquePath`, `top_isAncestor_bot`, `uniquePath_bot_eq_append`, `mem_support_dist_eq`, `mem_support_isAncestor_top`, `parent_edge_mem_edgeSet_iff`, `existsUnique_path_of_ne_root`, `bot_ne_root`, `bot_ne_top`, `bot_injective`, `sum_two_pow_sub_one_add_one_le_rootPebblingNumber`, `IsGreedyRootedPathPartition`, `isGreedyRootedPathPartition_def`, `isGreedyRootedPathPartition_iff`, `IsGreedyRootedPathPartition.dist_le_length_of_notMem_prefix`, `exists_greedyRootedPathPartition`, `rootPebblingNumber_tree_eq`, `broomTree`, `broomTree_adj`, `broomTree_isTree`, `broomTree_rootPebblingNumber_witness`

**Literature-linked results**

- *theorem, related* — Monotonicity of pebbleVal under moves, exact solvability equivalence, and Chung's exact rooted tree pebbling formula. (18 declarations; Chung 1989; Moews 1992)
- *theorem, related* — Monotonicity of pebbleVal under moves, exact solvability equivalence, and Chung's exact rooted tree pebbling formula. (7 declarations; Chung 1989; Moews 1992)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Chung 1989](https://doi.org/10.1137/0402041), *Pebbling in Hypercubes*; [Moews 1992](https://doi.org/10.1016/0095-8956(92)90043-w), *Pebbling graphs*


### Hurlbert--Chung Weight Function, Single-Stack Reachability, and Small-Graph Pebbling Numbers

`PaperLib.Combinatorics.GraphPebbling.WeightBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/WeightBound.lean) · 45 public theorems · 2 definitions · 821 lines

This module develops the reachability-guarded Hurlbert--Chung distance-halving weight function, its monotonicity under pebbling moves, the exact single-stack reachability characterization, the double-counting lower bound on optimal pebbling numbers, and exact small-graph evaluations:

1. **Reachability-guarded Hurlbert--Chung weight**: `SimpleGraph.pebblingWeight` sums $D(u) 2^{-\mathrm{dist}_G(u, v)}$ over vertices `u` walk-connected to target `v`, with connected and hypercube simplifications, additivity, nonnegativity, pointwise monotonicity, single-stack evaluations, edgeless evaluation, supergraph monotonicity, and isomorphism invariance.
2. **Weight monotonicity, single-stack reachability, and double-counting lower bound**: `SimpleGraph.PebblingStep.pebblingWeight_le`, `SimpleGraph.PebblingSteps.pebblingWeight_le`, reachability and solvability lower bounds, the exact equivalences `SimpleGraph.canReachTarget_pebblingSingleStack_iff` and `SimpleGraph.pebblingReachable_pebblingSingleStack_iff` (proved without `[Fintype V]` via finite-support restriction), and the double-counting lower bounds `SimpleGraph.div_le_optimalDemandPebblingNumber` and `SimpleGraph.div_le_optimalPebblingNumber`.
3. **Complete graphs and low-dimensional hypercubes**: exact evaluations $o(K_V) = 0, 1, 2$ for empty, unique, and nontrivial finite complete graphs, the demand-`2` evaluation $o_2(K_2) = 3 < 4$, the hypercube weight sum $\sum_v 2^{-d_{\mathrm{H}}(u, v)} = (3/2)^n$, the fractional lower bounds $o_T(Q_n) \ge T (4/3)^n$ and $o(Q_n) \ge (4/3)^n$, and exact values $o(Q_0) = 1$, $o(Q_1) = 2$, $o(Q_2) = 3$.

**Main declarations**

- `SimpleGraph.pebblingWeight`, `SimpleGraph.pebblingWeight_def`, `SimpleGraph.Connected.pebblingWeight_eq`, `SimpleGraph.pebblingWeight_hypercubeGraph`, `SimpleGraph.pebblingWeight_zero`, `SimpleGraph.pebblingWeight_add`, `SimpleGraph.pebblingWeight_nonneg`, `SimpleGraph.pebblingWeight_mono`, `SimpleGraph.pebblingWeight_pebblingSingleStack_of_reachable`, `SimpleGraph.pebblingWeight_pebblingSingleStack_of_not_reachable`, `SimpleGraph.pebblingWeight_pebblingSingleStack_self`
- `SimpleGraph.PebblingStep.pebblingWeight_le`, `SimpleGraph.PebblingSteps.pebblingWeight_le`, `SimpleGraph.CanReachTarget.le_pebblingWeight`, `SimpleGraph.PebblingReachable.one_le_pebblingWeight`, `SimpleGraph.IsDemandSolvable.le_pebblingWeight`, `SimpleGraph.IsPebblingSolvable.one_le_pebblingWeight`, `SimpleGraph.canReachTarget_pebblingSingleStack_iff`, `SimpleGraph.pebblingReachable_pebblingSingleStack_iff`, `SimpleGraph.mul_card_le_mul_pebblingSize_of_isDemandSolvable`, `SimpleGraph.mul_card_le_mul_optimalDemandPebblingNumber`, `SimpleGraph.div_le_optimalDemandPebblingNumber`, `SimpleGraph.div_le_optimalPebblingNumber`
- `SimpleGraph.optimalPebblingNumber_top_of_isEmpty`, `SimpleGraph.optimalPebblingNumber_top_of_unique`, `SimpleGraph.optimalPebblingNumber_top_of_nontrivial`, `SimpleGraph.optimalDemandPebblingNumber_top_fin_two_eq_three`, `SimpleGraph.sum_two_zpow_neg_hammingDist`, `SimpleGraph.mul_four_thirds_pow_le_pebblingSize_of_isDemandSolvable_hypercubeGraph`, `SimpleGraph.mul_four_thirds_pow_le_optimalDemandPebblingNumber_hypercubeGraph`, `SimpleGraph.four_thirds_pow_le_optimalPebblingNumber_hypercubeGraph`, `SimpleGraph.optimalPebblingNumber_hypercubeGraph_zero`, `SimpleGraph.optimalPebblingNumber_hypercubeGraph_one`, `SimpleGraph.optimalPebblingNumber_hypercubeGraph_two`

**Literature-linked results**

- *theorem, related* — Monotonicity of pebblingWeight under legal moves, single-stack characterizations, and exact optimal pebbling bounds on hypercubes. (6 declarations; Chung 1989; Moews 1998; Bunde, Chambers, Cranston et al. 2007)
- *theorem, related* — Monotonicity of pebblingWeight under legal moves, single-stack characterizations, and exact optimal pebbling bounds on hypercubes. (18 declarations; Chung 1989; Moews 1998; Bunde, Chambers, Cranston et al. 2007)
- *theorem, related* — Monotonicity of pebblingWeight under legal moves, single-stack characterizations, and exact optimal pebbling bounds on hypercubes. (18 declarations; Chung 1989; Moews 1998; Bunde, Chambers, Cranston et al. 2007)
- *theorem, related* — Monotonicity of pebblingWeight under legal moves, single-stack characterizations, and exact optimal pebbling bounds on hypercubes. (3 declarations; Chung 1989; Moews 1998; Bunde, Chambers, Cranston et al. 2007)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chung 1989](https://doi.org/10.1137/0402041), *Pebbling in Hypercubes*; [Moews 1998](https://doi.org/10.1016/s0012-365x(98)00154-x), *Optimally pebbling hypercubes and powers*; [Bunde, Chambers, Cranston et al. 2007](https://doi.org/10.1002/jgt.20278), *Pebbling and optimal pebbling in graphs*


### Hurlbert's Weight Function Lemma and Cycle Pebbling Numbers

`PaperLib.Combinatorics.GraphPebbling.WeightMethod` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GraphPebbling/WeightMethod.lean) · 21 public theorems · 6 definitions · 1,159 lines

This module develops Hurlbert's subtree weight function method (`SimpleGraph.IsTreeStrategy`, `SimpleGraph.weightFunctionLemma`) for upper-bounding pebbling numbers, establishes the linear / conic strategy-family upper bounds (`SimpleGraph.rootPebblingNumber_le_of_strategyFamily`, `SimpleGraph.pebblingNumber_le_of_natStrategyFamilies`), and computes the exact pebbling numbers of even and odd cycles (`SimpleGraph.pebblingNumber_cycleGraph_even`, `SimpleGraph.pebblingNumber_cycleGraph_odd`).

**Main declarations**

- `SimpleGraph.IsTreeStrategy`, `SimpleGraph.IsNatTreeStrategy`, `SimpleGraph.treeDepthStrategyWeight`: rooted subtree weight functions and canonical depth strategies.
- `SimpleGraph.weightFunctionLemma`, `SimpleGraph.weightFunctionLemma_erase`, `SimpleGraph.weightFunctionLemma_nat`: Hurlbert's Weight Function Lemma.
- `SimpleGraph.rootPebblingNumber_le_of_unsolvable_sum_le`, `SimpleGraph.rootPebblingNumber_le_of_strategyFamily`, `SimpleGraph.rootPebblingNumber_le_of_natStrategyFamily`, `SimpleGraph.pebblingNumber_le_of_natStrategyFamilies`: LP / conic strategy-family bounds.
- `SimpleGraph.pebblingNumber_cycleGraph_even`, `SimpleGraph.pebblingNumber_cycleGraph_odd`: exact pebbling numbers of `C_{2k}` and `C_{2k+1}`.

**Literature-linked results**

- *theorem, related* — Proof of the linear and conic weight-function lemmas and exact pebbling numbers of even and odd cycles. (18 declarations; Hurlbert 2012; Hurlbert 2013; Clarke, Hochberg & Hurlbert 1997)
- *theorem, related* — Proof of the linear and conic weight-function lemmas and exact pebbling numbers of even and odd cycles. (3 declarations; Hurlbert 2012; Hurlbert 2013; Clarke, Hochberg & Hurlbert 1997)

**Sources**: [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Hurlbert 2012](https://doi.org/10.1016/j.dam.2012.03.010), *General graph pebbling*; [Hurlbert 2013](https://doi.org/10.1201/b16132-83), *Graph Pebbling*; [Clarke, Hochberg & Hurlbert 1997](https://doi.org/10.1002/(sici)1097-0118(199706)25:2<119::aid-jgt3>3.0.co;2-p), *Pebbling in diameter two graphs and products of paths*


