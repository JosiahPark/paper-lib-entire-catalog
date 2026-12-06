# Wiener Index

Area `PaperLib.Combinatorics.WienerIndex` of DeepMind's PaperLib: 10 modules, 161 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BranchSwap` | 16 | Off-Path Subtree Decompositions and Branch-Swap Tree Preservation |
| `BranchTransfer` | 4 | Wiener-Index Difference Formulas for Off-Path Branch Swapping and Transfer |
| `Caterpillar` | 9 | Caterpillars Maximize the Wiener Index Among Trees with Fixed Degree Sequence |
| `CaterpillarValley` | 12 | V-Shaped Spine Optimality and Exact Regimes for Greedy Caterpillars |
| `EdgeCut` | 34 | Wiener Index, Zelinka–Jordan Edge Differences, Tree Edge Cuts, and Centroids |
| `GreedyCharacterization` | 10 | Structural Characterization of Rooted Greedy Trees |
| `GreedyConstruction` | 5 | Explicit Realization of Greedy Trees from Graphical Tree Degree Sequences |
| `GreedyMinimization` | 13 | Greedy Trees Uniquely Minimize the Wiener Index for Given Degree Sequence |
| `GreedyTree` | 28 | Rooted Tree Ancestry and Greedy Trees of Prescribed Degree Sequence |
| `PathSwitching` | 30 | Tree Degree Sequences, Path-Slice Decompositions, and Tail-Swap 2-Switches |

### Off-Path Subtree Decompositions and Branch-Swap Tree Preservation

`PaperLib.Combinatorics.WienerIndex.BranchSwap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/BranchSwap.lean) · 16 public theorems · 2 definitions · 662 lines

Given an indexed simple path `p : Fin (L + 1) → V` (`1 ≤ L`) in a finite tree `T`, we formalize off-path subtree decompositions (`SimpleGraph.IsTree.edgeSide_eq_insert_biUnion_erase`) and the **off-path branch-swap operation** `SimpleGraph.branchSwapGraph`, proving exact vertex-degree formulas, `degreeMultiset` / `nonLeafDegreeSeq` preservation, and tree preservation (`SimpleGraph.IsTree.isTree_branchSwapGraph`).

**Main declarations**

- `SimpleGraph.branchSwapGraph`, `SimpleGraph.starEdgeEmb`, `SimpleGraph.mem_map_starEdgeEmb`: off-path branch swap between two vertices `y` and `x` and star-edge embedding helper.
- `SimpleGraph.IsTree.edgeSide_sub_subset_of_adj_ne`: if `w ≠ u` are neighbors of `v`, then `T.edgeSide w v ⊆ T.edgeSide v u \ {v}`.
- `SimpleGraph.IsTree.disjoint_edgeSide_of_adj_ne`: distinct neighbors of a tree vertex span disjoint `edgeSide` subtrees.
- `SimpleGraph.IsTree.edgeSide_eq_insert_biUnion_erase`: `T.edgeSide v u` decomposes into `{v}` and the disjoint union of `T.edgeSide w v` over `w ∈ (T.neighborFinset v).erase u`.
- `SimpleGraph.pathSlice_zero_eq_edgeSide`, `SimpleGraph.pathSlice_last_eq_edgeSide`, `SimpleGraph.IsTree.offPath_mem_props`: endpoint `pathSlice` identities and off-path invariants.
- `SimpleGraph.IsTree.card_edgeSide_eq_one_iff_degree_eq_one` / `SimpleGraph.IsTree.card_pathSlice_ends_eq_one_iff`: leaf-endpoint slice characterization.
- `SimpleGraph.IsTree.degree_branchSwapGraph_zero`, `degree_branchSwapGraph_last`, `degree_branchSwapGraph_of_ne`, `degreeMultiset_branchSwapGraph_eq`: exact degree formulas and degree-sequence preservation.
- `SimpleGraph.IsTree.isTree_branchSwapGraph`: tree preservation under off-path branch swapping.
- `SimpleGraph.isTree_branchSwapGraph_star_fin4`: `[Nontrivial]` non-vacuity witness on `Fin 4`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Fischermann, Hoffmann, Rautenbach et al. 2002](https://doi.org/10.1016/s0166-218x(01)00357-2), *Wiener index versus maximum degree in trees*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*


### Wiener-Index Difference Formulas for Off-Path Branch Swapping and Transfer

`PaperLib.Combinatorics.WienerIndex.BranchTransfer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/BranchTransfer.lean) · 4 public theorems · 1 definitions · 931 lines

Building on `PaperLib.Combinatorics.WienerIndex.BranchSwap`, we prove the exact closed-form Wiener-index difference identity for `SimpleGraph.branchSwapGraph` along any indexed tree path `p : Fin (L + 1) → V` (`1 ≤ L`), together with its two primary specializations:

1. **Full off-path component swap** (`SimpleGraph.IsTree.wienerIndex_fullBranchSwap_sub`), and
2. **Degree-equalizing branch transfer** (`SimpleGraph.IsTree.exists_branchTransfer_of_degree_lt`).

**Main declarations**

- `SimpleGraph.IsTree.wienerIndex_branchSwapGraph_sub`: master Wiener-index difference formula.
- `SimpleGraph.IsTree.wienerIndex_fullBranchSwap_sub`: full off-path component swap identity.
- `SimpleGraph.IsTree.exists_branchTransfer_of_degree_lt`: degree-swapping branch transfer when `T.degree (p (Fin.last L)) < T.degree (p 0)`.
- `SimpleGraph.branchSwapGraph_star_fin4_witness`: concrete `[Nontrivial]` non-vacuity witness.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Fischermann, Hoffmann, Rautenbach et al. 2002](https://doi.org/10.1016/s0166-218x(01)00357-2), *Wiener index versus maximum degree in trees*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*


### Caterpillars Maximize the Wiener Index Among Trees with Fixed Degree Sequence

`PaperLib.Combinatorics.WienerIndex.Caterpillar` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/Caterpillar.lean) · 9 public theorems · 2 definitions · 805 lines

This file proves that every finite tree maximizing the Wiener index within its degree-sequence class is a caterpillar (`SimpleGraph.IsCaterpillar`), derives the exact closed-form Wiener index of a parameterized caterpillar `caterpillarGraph p`, establishes the global `pathGraph n` upper bound `(Fintype.card V - 1)^2 ≤ W(T) ≤ W(P_n)` for all finite trees, and computes the minimal `10`-vertex counterexample (`123 < 124`) showing that the greedy caterpillar need not maximize `wienerIndex` when there are `4` or more internal vertices.

**Main declarations**

- `SimpleGraph.IsTree.exists_degree_eq_wienerIndex_gt_of_not_isCaterpillar`: if a finite tree `T` is not a caterpillar (`¬ T.IsCaterpillar`), a single degree-preserving `tailSwapGraph` surgery at a branched claw strictly increases the Wiener index (`T.wienerIndex + 2 ≤ T'.wienerIndex`).
- `SimpleGraph.IsTree.isCaterpillar_of_wienerIndex_maximal`: every tree maximizing `wienerIndex` among trees on `V` with `T.degreeMultiset` satisfies `T.IsCaterpillar`.
- `SimpleGraph.caterpillarPrefixSize`, `SimpleGraph.caterpillarPrefixSize_def`, `SimpleGraph.card_edgeSide_caterpillarGraph_spine`: cumulative component size `∑_{i ≤ j} (p i + 1)` across the `j`-th spine bridge of `caterpillarGraph p`.
- `SimpleGraph.wienerIndex_caterpillarGraph`: exact closed-form Wiener index of `caterpillarGraph p` (`1 ≤ r`).
- `SimpleGraph.caterpillarGraphZeroIsoPathGraph`: isomorphism `caterpillarGraph (fun _ : Fin n ↦ 0) ≃g pathGraph n`.
- `SimpleGraph.six_mul_wienerIndex_pathGraph`: `6 * (pathGraph n).wienerIndex = n * (n - 1) * (n + 1)`.
- `SimpleGraph.Connected.two_mul_distSum_le`: in any connected graph `G` on `V`, `2 * G.distSum u ≤ Fintype.card V * (Fintype.card V - 1)`.
- `SimpleGraph.IsTree.wienerIndex_le_wienerIndex_pathGraph`: Entringer–Jackson–Snyder upper bound `T.wienerIndex ≤ (pathGraph (Fintype.card V)).wienerIndex` for every finite tree `T`.
- `SimpleGraph.wienerIndex_caterpillar_counterexample_fin10`: on `10` vertices with non-leaf degree sequence `[4, 3, 3, 2]`, `caterpillarGraph ![3, 1, 0, 2]` (the greedy caterpillar) has Wiener index `123`, whereas `caterpillarGraph ![2, 1, 0, 3]` has the same degree multiset and Wiener index `124`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Luo & Zhou 2009](https://doi.org/10.1016/j.mcm.2009.02.010), *On ordinary and reverse Wiener indices of non-caterpillars*; [Fischermann, Hoffmann, Rautenbach et al. 2002](https://doi.org/10.1016/s0166-218x(01)00357-2), *Wiener index versus maximum degree in trees*


### V-Shaped Spine Optimality and Exact Regimes for Greedy Caterpillars

`PaperLib.Combinatorics.WienerIndex.CaterpillarValley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/CaterpillarValley.lean) · 12 public theorems · 6 definitions · 942 lines

This file formalizes the spine-degree parameterization of caterpillars (`caterpillarOfSpineDegs`), derives the exact Wiener-index difference under adjacent spine-degree swaps, proves that every Wiener-maximizing spine degree ordering is **V-shaped (valley-ordered)** (`IsValleyOrdered`), and proves that Wang's greedy caterpillar (`greedyCaterpillarSpineDegs`) maximizes the Wiener index whenever all internal degrees after the two largest are equal (in particular whenever `r ≤ 3`).

**Main declarations**

- `SimpleGraph.spineDegPendants` (`spineDegPendants_def`): converts a spine degree tuple `d : Fin r → ℕ` into pendant leaf counts (`d i` for `r = 1`, `d i - 1` at spine endpoints, `d i - 2` in the spine interior).
- `SimpleGraph.caterpillarOfSpineDegs`: `caterpillarGraph (spineDegPendants d)`.
- `SimpleGraph.degree_caterpillarOfSpineDegs_inl`: every spine vertex `.inl i` has exact degree `d i` (`2 ≤ d i`).
- `SimpleGraph.degreeMultiset_caterpillarOfSpineDegs_comp`: permuting spine degrees preserves `degreeMultiset`.
- `SimpleGraph.wienerIndex_caterpillarOfSpineDegs_swap_sub`: exact Wiener-index difference when swapping two adjacent spine degrees `d k` and `d (k + 1)`.
- `SimpleGraph.IsValleyOrdered` (`isValleyOrdered_iff`): `d` decreases to a minimum at some valley index `m : Fin r` and increases thereafter (`d_0 ≥ … ≥ d_m ≤ … ≤ d_{r-1}`).
- `SimpleGraph.isValleyOrdered_of_caterpillar_wienerIndex_maximal`: every permutation-optimal spine degree tuple `d : Fin r → ℕ` (`2 ≤ d i`) satisfies `IsValleyOrdered d`.
- `SimpleGraph.caterpillarGraphRevIso`: reversal isomorphism `caterpillarGraph (p ∘ Fin.rev) ≃g caterpillarGraph p`.
- `SimpleGraph.greedyCaterpillarPerm`, `SimpleGraph.greedyCaterpillarSpineDegs`: Wang's alternating end-to-center greedy caterpillar spine ordering `(d_0, d_2, d_4, …, d_3, d_1)`.
- `SimpleGraph.wienerIndex_caterpillarOfSpineDegs_le_greedy_of_tail_const`: whenever `∀ k, 2 ≤ k.val → d k = d ⟨r - 1, _⟩`, `greedyCaterpillarSpineDegs d` maximizes `wienerIndex` across all spine permutations `d ∘ σ`.
- `SimpleGraph.wienerIndex_caterpillarOfSpineDegs_le_greedy_of_le_three`: unconditional greedy caterpillar maximization for `r ≤ 3` non-leaf vertices.
- `SimpleGraph.isValleyOrdered_counterexample_fin4`: concrete `[Nontrivial]` witness confirming `![3, 3, 2, 4]` is valley-ordered and strictly beats `greedyCaterpillarSpineDegs ![4, 3, 3, 2]`.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Luo & Zhou 2009](https://doi.org/10.1016/j.mcm.2009.02.010), *On ordinary and reverse Wiener indices of non-caterpillars*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*


### Wiener Index, Zelinka–Jordan Edge Differences, Tree Edge Cuts, and Centroids

`PaperLib.Combinatorics.WienerIndex.EdgeCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/EdgeCut.lean) · 34 public theorems · 5 definitions · 716 lines

This module develops the foundational distance-sum and Wiener-index theory of finite simple graphs and trees on canonical `SimpleGraph V` carriers: vertex distance sums (`SimpleGraph.distSum`), the Wiener index (`SimpleGraph.wienerIndex`), Zelinka–Jordan adjacent transmission differences, Wiener's edge-cut product formula via `SimpleGraph.edgeSide`, the Jordan–Zelinka unicentroid / adjacent-bicentroid theorem, and sharp star extremal bounds over all trees of a fixed order.

**Main declarations**

- **Vertex distance sums and Wiener index**: `SimpleGraph.distSum`, `SimpleGraph.wienerDoubleSum`, `SimpleGraph.wienerIndex`, `SimpleGraph.even_wienerDoubleSum`, `SimpleGraph.two_mul_wienerIndex`, `SimpleGraph.wienerIndex_le_wienerIndex_iff`, `SimpleGraph.wienerIndex_lt_wienerIndex_iff`, `SimpleGraph.Iso.distSum_eq`, `SimpleGraph.Iso.wienerIndex_eq`, `SimpleGraph.wienerIndex_top`.
- **Tree bridge-side distances & Zelinka–Jordan formula**: `SimpleGraph.IsAcyclic.length_eq_dist_of_isPath`, `SimpleGraph.isTree_of_connected_of_card_edgeFinset`, `SimpleGraph.IsTree.disjoint_edgeSide`, `SimpleGraph.IsTree.edgeSide_union_edgeSide`, `SimpleGraph.IsTree.card_edgeSide_add_card_edgeSide`, `SimpleGraph.IsTree.dist_eq_add_one_of_mem_edgeSide`, `SimpleGraph.IsTree.mem_edgeSide_iff_dist_lt`, `SimpleGraph.IsTree.distSum_add_card_edgeSide`.
- **Wiener's edge-cut formula**: `SimpleGraph.edgeCutProd`, `SimpleGraph.edgeCutProd_mk`, `SimpleGraph.IsTree.wienerDoubleSum_eq_two_mul_sum_edgeFinset`, `SimpleGraph.IsTree.wienerIndex_eq_sum_edgeFinset`.
- **Tree centroids & star lower bound**: `SimpleGraph.IsTreeCentroid`, `SimpleGraph.exists_isTreeCentroid`, `SimpleGraph.IsTree.isTreeCentroid_iff_forall_adj_card_edgeSide_le`, `SimpleGraph.IsTree.adj_and_card_edgeSide_eq_of_isTreeCentroid_ne`, `SimpleGraph.IsTree.card_sub_one_sq_le_wienerIndex`, `SimpleGraph.wienerIndex_starGraph`, `SimpleGraph.wienerIndex_starGraph_lt_pathGraph_four`.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Wiener 1947](https://doi.org/10.1021/ja01193a005), *Structural Determination of Paraffin Boiling Points*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Knor, Škrekovski & Tepeh 2016](https://doi.org/10.1016/j.dam.2016.04.015), *Orientations of graphs with maximum Wiener index*


### Structural Characterization of Rooted Greedy Trees

`PaperLib.Combinatorics.WienerIndex.GreedyCharacterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/GreedyCharacterization.lean) · 10 public theorems · 5 definitions · 834 lines

This file develops the exact local/subtree structural characterization of rooted greedy trees `(T, r)` together with the rooted subtree-size strict dominance inequality under `SubtreeBeats`.

**Main declarations**

- `SimpleGraph.Connected.treeRootHeight_lt_card`: in a connected finite graph `G` on `V`, every vertex `v` satisfies `G.treeRootHeight r v < Fintype.card V`.
- `SimpleGraph.SubtreeBeats`: `T.SubtreeBeats r u₀ w₀` holds when `u₀` and `w₀` have descendants `u` and `w` at equal root height with `T.degree w < T.degree u`.
- `SimpleGraph.IsRepairedGreedyCharacterized`: exact 4-condition structural characterization of a rooted greedy tree `(T, r)`: `(i)` root degree maximality; `(ii)` leaf-height balance (`|h(u) - h(w)| ≤ 1` for leaves `u, w`); `(iii')` strict height degree-antitonicity (`h(w) < h(u) → d(u) ≤ d(w)`); `(iv')` uniform subtree dominance (`u₀ ≠ w₀`, `h(u₀) = h(w₀)`, `SubtreeBeats r u₀ w₀` implies `d(w') ≤ d(u')` for all equal-height descendants `u'` of `u₀` and `w'` of `w₀`).
- `SimpleGraph.IsTree.leaf_height_balance_of_root_max_of_height_antitone`: under conditions `(i)` and `(iii')` on any finite tree, every vertex `u` has height at most `treeRootHeight r w + 1` for every leaf `w` (`T.degree w = 1`), implying leaf-height balance `(ii)`.
- `SimpleGraph.IsTree.card_rootedSubtreeFinset_lt_of_subtreeBeats`: under `IsRepairedGreedyCharacterized`, `SubtreeBeats r u₀ w₀` forces `(hT.rootedSubtreeFinset r w₀).card < (hT.rootedSubtreeFinset r u₀).card`.
- `SimpleGraph.isGreedyTree_iff_isRepairedGreedyCharacterized`: `T.IsGreedyTree r ↔ T.IsTree ∧ T.IsRepairedGreedyCharacterized r`.
- `SimpleGraph.isRepairedGreedyCharacterized_starGraph_fin4`: concrete `[Nontrivial]` witness.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Fischermann, Hoffmann, Rautenbach et al. 2002](https://doi.org/10.1016/s0166-218x(01)00357-2), *Wiener index versus maximum degree in trees*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*


### Explicit Realization of Greedy Trees from Graphical Tree Degree Sequences

`PaperLib.Combinatorics.WienerIndex.GreedyConstruction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/GreedyConstruction.lean) · 5 public theorems · 3 definitions · 645 lines

Given any antitone graphical tree degree sequence `d : Fin n → ℕ` (`1 ≤ n`, `d i ≥ 1` for `n ≥ 2`, and `∑ i, d i = 2 * (n - 1)`), we construct `SimpleGraph.greedyTreeOfDegSeq d` on `Fin n` by attaching each vertex `i > 0` to the earliest index `k` whose cumulative child quota has not yet been exhausted, and prove that it is a greedy tree with exact degree sequence `d`. Transporting along `Fintype.equivFin` yields a greedy tree on any finite tree's vertex type `V` with identical `degreeMultiset` and `nonLeafDegreeSeq`.

**Main declarations**

- `SimpleGraph.greedyTreeOfDegSeq`: explicit greedy tree on `Fin n` for `d : Fin n → ℕ`.
- `SimpleGraph.isGreedyTree_greedyTreeOfDegSeq`: proof of `IsTree`, exact degrees `d`, and `IsGreedyTree` at root `⟨0, hn⟩`.
- `SimpleGraph.IsTree.exists_isGreedyTree_same_degreeMultiset`: every finite tree `T` on `V` admits a greedy tree `T_g` on `V` with `T_g.degreeMultiset = T.degreeMultiset` and `T_g.nonLeafDegreeSeq = T.nonLeafDegreeSeq`.
- `SimpleGraph.greedyTreeOfDegSeq_fin4_star_witness`: concrete `[Nontrivial]` non-vacuity witness.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Fischermann, Hoffmann, Rautenbach et al. 2002](https://doi.org/10.1016/s0166-218x(01)00357-2), *Wiener index versus maximum degree in trees*; [Das & Nadjafi-Arani 2017](https://doi.org/10.1007/s10878-016-0092-y), *On maximum Wiener index of trees and graphs with given radius*


### Greedy Trees Uniquely Minimize the Wiener Index for Given Degree Sequence

`PaperLib.Combinatorics.WienerIndex.GreedyMinimization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/GreedyMinimization.lean) · 13 public theorems · 0 definitions · 883 lines

This file proves Hua Wang's greedy minimization theorem: among all finite trees with a prescribed degree multiset (equivalently, prescribed order and non-leaf degree sequence), the Wiener index is minimized **if and only if** the tree is a greedy tree, and every centroid of a Wiener-minimizing tree serves as a greedy BFS root.

**Main declarations**

- `SimpleGraph.IsTree.sum_two_mul_sub_card_pathSlice_eq_distSum_sub`: along any indexed tree path `p : Fin (L + 1) → V`, `∑ r, (2 r - L) |pathSlice p r| = g_T(p 0) - g_T(p L)`.
- `SimpleGraph.IsTree.degree_le_of_distSum_le_of_wienerIndex_minimal`: in any Wiener-minimal tree `T`, `T.distSum x ≤ T.distSum y → T.degree y ≤ T.degree x`.
- `SimpleGraph.IsTree.card_pathSlice_le_of_distSum_le_of_wienerIndex_minimal`: in any Wiener-minimal tree `T`, `T.distSum (p L) ≤ T.distSum (p 0) → |pathSlice p 0| ≤ |pathSlice p L|`.
- `SimpleGraph.IsTree.wienerIndex_tailSwapGraph_sub_distSum`: expresses the tail-swap Wiener-index change along `p : Fin (L + 3) → V` directly in terms of `T.distSum (p 1) - T.distSum (p (L + 1))`.
- `SimpleGraph.IsTree.card_pathSlice_and_distSum_le_of_tailSwap_minimal`: in any Wiener-minimal tree `T`, `T.distSum (p 1) ≤ T.distSum (p (L + 1))` forces both `|pathSlice p (L + 2)| ≤ |pathSlice p 0|` and `T.distSum (p 0) ≤ T.distSum (p (L + 2))`.
- `SimpleGraph.IsTree.isGreedyTree_of_wienerIndex_minimal_of_isTreeCentroid`: every centroid `r` of a Wiener-minimizing tree `T` satisfies `T.IsGreedyTree r` (covering both unique-centroid and bicentroid trees uniformly).
- `SimpleGraph.IsUnrootedGreedyTree.wienerIndex_le`: for any greedy tree `T₁` on `V₁` and any tree `T₂` on `V₂` with `T₁.degreeMultiset = T₂.degreeMultiset`, `T₁.wienerIndex ≤ T₂.wienerIndex`.
- `SimpleGraph.IsUnrootedGreedyTree.wienerIndex_le_of_nonLeafDegreeSeq_eq`: same bound under equal vertex count and equal `nonLeafDegreeSeq`.
- `SimpleGraph.IsTree.forall_wienerIndex_le_iff_isUnrootedGreedyTree`: exact characterization of Wiener-minimizing trees within a degree sequence (`↔ T.IsUnrootedGreedyTree`).
- `SimpleGraph.IsGreedyBFSOrder.antitone_card_rootedSubtreeFinset`: along any greedy BFS order `e` of `(T, r)`, rooted subtree sizes `|T(e i)|` are antitone.
- `SimpleGraph.wienerIndex_starGraph_le_fin4`: concrete `[Nontrivial]` witness on `Fin 4`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Fischermann, Hoffmann, Rautenbach et al. 2002](https://doi.org/10.1016/s0166-218x(01)00357-2), *Wiener index versus maximum degree in trees*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*


### Rooted Tree Ancestry and Greedy Trees of Prescribed Degree Sequence

`PaperLib.Combinatorics.WienerIndex.GreedyTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/GreedyTree.lean) · 28 public theorems · 11 definitions · 767 lines

For a tree `T` rooted at `r`, we formalize vertex height (`SimpleGraph.treeRootHeight`), ancestry (`SimpleGraph.IsTreeAncestor`, `SimpleGraph.IsTreeSuccessor`), parent/child/sibling relations (`SimpleGraph.IsTreeParent`, `SimpleGraph.IsTreeChild`, `SimpleGraph.AreTreeSiblings`), and rooted subtree vertex sets (`SimpleGraph.IsTree.rootedSubtreeFinset`).

**Main declarations**

- `SimpleGraph.treeRootHeight` (`treeRootHeight_def`), `IsTreeAncestor` (`isTreeAncestor_iff`), `IsTreeSuccessor`, `IsTreeParent` (`isTreeParent_iff`), `IsTreeChild`, `AreTreeSiblings`: metric rooted-tree hierarchy relations.
- `SimpleGraph.IsTree.treeParent` / `rootedSubtreeFinset` (`rootedSubtreeFinset_root`, `rootedSubtreeFinset_of_ne`): canonical parent map and rooted subtree vertex finset `T(v)`, characterized by `x ∈ hT.rootedSubtreeFinset r v ↔ T.IsTreeAncestor r v x`.
- `SimpleGraph.IsGreedyBFSOrder`, `IsGreedyTree`, `IsUnrootedGreedyTree`: greedy rooted and unrooted trees via FIFO parent-monotone, degree-antitone enumerations.
- `SimpleGraph.IsGreedyTree.nonempty_rooted_iso` and `SimpleGraph.IsGreedyTree.wienerIndex_eq_of_degreeMultiset_eq`: any two greedy trees with identical `degreeMultiset` are canonically isomorphic via a root-preserving `T₁ ≃g T₂` and therefore have equal `wienerIndex`.
- `SimpleGraph.isGreedyTree_starGraph_fin4`, `SimpleGraph.starGraph_fin4_hierarchy_witness`: concrete `[Nontrivial]` non-vacuity witnesses.

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Andriantiana, Wagner & Wang 2013](https://doi.org/10.37236/3101), *Greedy Trees, Subtrees and Antichains*; [Fischermann, Hoffmann, Rautenbach et al. 2002](https://doi.org/10.1016/s0166-218x(01)00357-2), *Wiener index versus maximum degree in trees*; [Das & Nadjafi-Arani 2017](https://doi.org/10.1007/s10878-016-0092-y), *On maximum Wiener index of trees and graphs with given radius*


### Tree Degree Sequences, Path-Slice Decompositions, and Tail-Swap 2-Switches

`PaperLib.Combinatorics.WienerIndex.PathSwitching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WienerIndex/PathSwitching.lean) · 30 public theorems · 5 definitions · 1,413 lines

This module develops degree-multiset and non-leaf degree-sequence invariants of finite trees, component-slice partitions along simple paths in trees (`SimpleGraph.pathSlice`), and the degree-preserving `tailSwapGraph` 2-switch surgery together with its exact Wiener-index difference identity.

**Main declarations**

- **Degree multisets & non-leaf degree sequences**: `SimpleGraph.degreeMultiset`, `SimpleGraph.nonLeafDegreeSeq`, `SimpleGraph.Iso.degreeMultiset_eq`, `SimpleGraph.Iso.nonLeafDegreeSeq_eq`, `SimpleGraph.Connected.one_le_degree_of_nontrivial`, `SimpleGraph.degreeMultiset_eq_of_equiv_degree`, `SimpleGraph.IsTree.degreeMultiset_eq_iff_nonLeafDegreeSeq_eq`.
- **Indexed paths & telescoping path-slice partitions**: `SimpleGraph.IsIndexedTreePath`, `SimpleGraph.Walk.IsPath.isIndexedTreePath_getVert`, `SimpleGraph.pathSlice`, `SimpleGraph.self_mem_pathSlice`, `SimpleGraph.IsTree.disjoint_pathSlice`, `SimpleGraph.IsTree.biUnion_pathSlice_eq_univ`, `SimpleGraph.IsTree.edgeSide_castSucc_eq_biUnion_pathSlice`, `SimpleGraph.IsTree.edgeSide_succ_eq_biUnion_pathSlice`, `SimpleGraph.IsTree.sum_card_pathSlice`.
- **Degree-preserving tail-swap 2-switch surgery**: `SimpleGraph.tailSwapGraph`, `SimpleGraph.IsTree.degree_tailSwapGraph`, `SimpleGraph.IsTree.isTree_tailSwapGraph`, `SimpleGraph.IsTree.wienerIndex_tailSwapGraph_sub`, `SimpleGraph.nonLeafDegreeSeq_star_ne_pathGraph_four`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Dobrynin, Entringer & Gutman 2001](https://doi.org/10.1023/a:1010767517079), *Wiener Index of Trees: Theory and Applications*; [Fischermann, Hoffmann, Rautenbach et al. 2002](https://doi.org/10.1016/s0166-218x(01)00357-2), *Wiener index versus maximum degree in trees*; [Knor, Škrekovski & Tepeh 2016](https://doi.org/10.1016/j.dam.2016.04.015), *Orientations of graphs with maximum Wiener index*


