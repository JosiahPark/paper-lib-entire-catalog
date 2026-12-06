# Labeled Tree

Area `PaperLib.Combinatorics.LabeledTree` of DeepMind's PaperLib: 15 modules, 482 public theorems, 148 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Cayley` | 40 | Leaf Contraction, Moon's Degree Formula, and Cayley's Labeled Tree Theorem |
| `ChildDegree` | 20 | Child Degrees and Harmonic Expected Out-Degrees in Increasing Trees |
| `EdgeCompletion` | 28 | Edge-Completion Enumeration for Labeled Trees |
| `ForestCompletion` | 35 | Forest Completion Counts and Spanning-Tree Containment Probabilities |
| `ForestHook` | 59 | Hooks, Depth, and Mahonian Statistics on Rooted Forests |
| `ForestHookFormula` | 20 | Rising-Factorial Hook-Length Formula for Rooted Forests and Labeled Trees |
| `ForestMahonian` | 17 | Bijective Equidistribution of Forest Mahonian Statistics |
| `IncreasingTree` | 49 | Increasing Trees, Parent-Map Enumeration, and Induced Sector Subtrees |
| `OutDegree` | 26 | Rooted Tree Out-Degree Enumeration and Subtree Disjointness |
| `RootedAut` | 29 | Rooted Tree Automorphism Wreath Structure and Cardinality |
| `RootedCanonLabel` | 54 | Rooted Tree Canonical Labeling and Orbit Partition |
| `RootedForest` | 37 | Rooted Forests and Parent-Map Tree Characterizations |
| `RootedForestCount` | 11 | Generalized Cayley Rooted Forest Formula and Meir--Moon Tree Distance Enumeration |
| `RootedForestPrufer` | 33 | Generalized Prüfer Bijection and Decorated Rooted Forest Enumeration |
| `RootedPrufer` | 24 | Rooted Prüfer Bijection for Arbitrary Roots |

### Leaf Contraction, Moon's Degree Formula, and Cayley's Labeled Tree Theorem

`PaperLib.Combinatorics.LabeledTree.Cayley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/Cayley.lean) · 40 public theorems · 3 definitions · 938 lines

This module develops the leaf deletion and attachment bijection for combinatorial trees on `SimpleGraph V`, proves Moon's multinomial formula enumerating labeled trees with prescribed vertex degrees, and deduces Cayley's `n ^ (n - 2)` labeled tree enumeration theorem:

1. **Leaf attachment and deletion bijection**: `SimpleGraph.attachLeaf` adjoins an edge `{u₀, w}` to a graph on `{x : V // x ≠ u₀}`. Together with induced restriction `G.induce {u₀}ᶜ`, this furnishes the explicit equivalence `SimpleGraph.attachLeafTreeEquiv` between trees `T` on `V` satisfying `T.neighborSet u₀ = {w}` and trees `T'` on `{x : V // x ≠ u₀}`, with exact neighborhood-cardinality (`ncard`) tracking and the neighbor lower bound `SimpleGraph.IsTree.two_le_ncard_neighborSet_of_ncard_neighborSet_eq_one` for `3 ≤ Nat.card V`.
2. **Moon's multinomial degree-sequence formula**: on a finite vertex type `V` with `2 ≤ Fintype.card V`, every tree has positive neighborhood cardinalities (`SimpleGraph.IsTree.pos_ncard_neighborSet`) summing after subtracting `1` to `Fintype.card V - 2` (`SimpleGraph.IsTree.sum_ncard_neighborSet_sub_one`), and the number of labeled trees with `(T.neighborSet v).ncard = f v + 1` equals `Nat.multinomial Finset.univ f` when `∑ v, f v = Fintype.card V - 2` and `0` otherwise (`SimpleGraph.natCard_isTree_ncard_neighborSet_eq_succ`, `SimpleGraph.ncard_setOf_isTree_ncard_neighborSet_eq`).
3. **Cayley's labeled tree formula**: for any finite nonempty vertex type `V`, `Nat.card {T : SimpleGraph V // T.IsTree} = (Nat.card V) ^ (Nat.card V - 2)` (`SimpleGraph.natCard_isTree`, `SimpleGraph.ncard_setOf_isTree`, `SimpleGraph.fintypeCard_isTree`), whereas empty vertex types carry `0` trees (`SimpleGraph.natCard_isTree_of_isEmpty`, `SimpleGraph.ncard_setOf_isTree_of_isEmpty`).
4. **Concrete separation and sharpness witnesses**: small-vertex evaluations on `Fin 2`, `Fin 3`, and `Fin 4` (including path and star degree sequences) together with non-vacuity and connected non-tree witnesses on `Fin 3`.

**Main declarations**

- `SimpleGraph.attachLeaf`, `SimpleGraph.attachLeaf_def`, `SimpleGraph.attachLeaf_adj`, `SimpleGraph.induce_compl_singleton_attachLeaf`, `SimpleGraph.attachLeaf_induce_compl_singleton`
- `SimpleGraph.neighborSet_attachLeaf_self`, `SimpleGraph.neighborSet_attachLeaf_target`, `SimpleGraph.neighborSet_attachLeaf_of_ne`, `SimpleGraph.ncard_neighborSet_attachLeaf_self`, `SimpleGraph.ncard_neighborSet_attachLeaf_target`, `SimpleGraph.ncard_neighborSet_attachLeaf_of_ne`, `SimpleGraph.ncard_neighborSet_induce_compl_singleton_target`, `SimpleGraph.ncard_neighborSet_induce_compl_singleton_of_ne`
- `SimpleGraph.IsTree.attachLeaf`, `SimpleGraph.IsTree.induce_compl_singleton_of_neighborSet_eq_singleton`, `SimpleGraph.IsTree.induce_compl_singleton_of_ncard_neighborSet_eq_one`, `SimpleGraph.attachLeafTreeEquiv`, `SimpleGraph.IsTree.pos_ncard_neighborSet`, `SimpleGraph.IsTree.two_le_ncard_neighborSet_of_ncard_neighborSet_eq_one`
- `SimpleGraph.IsTree.sum_ncard_neighborSet_sub_one`, `SimpleGraph.natCard_isTree_ncard_neighborSet_eq_succ`, `SimpleGraph.ncard_setOf_isTree_ncard_neighborSet_eq_succ`, `SimpleGraph.natCard_isTree_ncard_neighborSet_eq`, `SimpleGraph.ncard_setOf_isTree_ncard_neighborSet_eq`
- `SimpleGraph.natCard_isTree_of_isEmpty`, `SimpleGraph.ncard_setOf_isTree_of_isEmpty`, `SimpleGraph.natCard_isTree`, `SimpleGraph.ncard_setOf_isTree`, `SimpleGraph.fintypeCard_isTree`
- `SimpleGraph.ncard_setOf_isTree_fin_two`, `SimpleGraph.ncard_setOf_isTree_fin_three`, `SimpleGraph.ncard_setOf_isTree_fin_four`, `SimpleGraph.ncard_setOf_isTree_fin_four_path_degrees`, `SimpleGraph.ncard_setOf_isTree_fin_four_star_degrees`, `SimpleGraph.exists_isTree_fin_three`, `SimpleGraph.exists_connected_and_not_isTree_fin_three`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*; [Robinson 1971](https://doi.org/10.1016/0095-8956(71)90020-7), *Comparison of labeled trees with valency three*


### Child Degrees and Harmonic Expected Out-Degrees in Increasing Trees

`PaperLib.Combinatorics.LabeledTree.ChildDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/ChildDegree.lean) · 20 public theorems · 1 definitions · 463 lines

Flags: 1 formalization caveat

This module develops out-degree (`SimpleGraph.childDeg`) combinatorics and exact harmonic degree identities for increasing trees on linearly ordered vertex types `[LinearOrder V]`, proved under standard Lean axioms:

1. **Child degrees, rooted-tree children, and total vertex degrees** (`SimpleGraph.childDeg`, `SimpleGraph.IsOrderIncreasingTree.isChild_iff_adj_and_lt`, `SimpleGraph.IsOrderIncreasingTree.childDeg_eq_ncard_children`, `SimpleGraph.childDeg_minVertex_eq_degree`, `SimpleGraph.IncreasingTree.degree_eq_childDeg_add_one_of_ne_minVertex`, `SimpleGraph.sum_childDeg_eq_card_sub_one`): for any vertex `v`, `childDeg T v = Set.ncard {w : V | T.Adj v w ∧ v < w}` counts neighbors larger than `v`, agrees with `(hT.children r v).ncard` in an increasing tree, satisfies `T.1.degree v = childDeg T.1 v + 1` for `v ≠ minVertex V` (and `= childDeg` at `minVertex V`), and sums over `V` to `Fintype.card V - 1`.
2. **Exact harmonic child-degree sums and uniform expectations** (`SimpleGraph.sum_childDeg_fin_eq_factorial_mul_harmonic_sub`, `SimpleGraph.inv_card_mul_sum_childDeg_fin_eq_harmonic_sub`, `SimpleGraph.sum_childDeg_minVertex_eq_factorial_mul_harmonic`, `SimpleGraph.inv_card_mul_sum_childDeg_minVertex_eq_harmonic`, `SimpleGraph.sum_childDeg_one_Icc_eq_factorial_mul_harmonic`, `SimpleGraph.inv_card_mul_sum_childDeg_one_Icc_eq_harmonic`): across all increasing trees on `Fin (n + 1)`, vertex `k` has total child-degree sum `n! * (harmonic n - harmonic k.1)` and uniform expectation `harmonic n - harmonic k.1`; in particular, for any finite nonempty linear order `V`, the root `minVertex V` has child-degree sum `(Fintype.card V - 1)! * harmonic (Fintype.card V - 1)` and uniform expectation `harmonic (Fintype.card V - 1)`.
3. **Small-order witnesses** (`SimpleGraph.sum_childDeg_zero_fin_three`, `SimpleGraph.childDeg_starGraph_fin_three_zero`, `SimpleGraph.childDeg_pathGraph_three_zero`): explicit evaluations on `Fin 3` separating `starGraph 0` (`childDeg = 2`) from `pathGraph 3` (`childDeg = 1`), with sum `2! * harmonic 2 = 3`.

**Main declarations**

- `SimpleGraph.childDeg`, `SimpleGraph.childDeg_def`, `SimpleGraph.childDeg_eq_card_filter`, `SimpleGraph.childDeg_of_isMax`, `SimpleGraph.childDeg_comap_orderIso`, `SimpleGraph.childDeg_minVertex_eq_ncard_neighborSet`, `SimpleGraph.childDeg_minVertex_eq_degree`
- `SimpleGraph.IsOrderIncreasingTree.isChild_iff_adj_and_lt`, `SimpleGraph.IsOrderIncreasingTree.children_eq_setOf_adj_and_lt`, `SimpleGraph.IsOrderIncreasingTree.childDeg_eq_ncard_children`, `SimpleGraph.IncreasingTree.degree_eq_childDeg_add_one_of_ne_minVertex`, `SimpleGraph.sum_childDeg_eq_card_sub_one`
- `SimpleGraph.sum_childDeg_fin_eq_factorial_mul_harmonic_sub`, `SimpleGraph.inv_card_mul_sum_childDeg_fin_eq_harmonic_sub`, `SimpleGraph.sum_childDeg_minVertex_eq_factorial_mul_harmonic`, `SimpleGraph.inv_card_mul_sum_childDeg_minVertex_eq_harmonic`, `SimpleGraph.sum_childDeg_one_Icc_eq_factorial_mul_harmonic`, `SimpleGraph.inv_card_mul_sum_childDeg_one_Icc_eq_harmonic`
- `SimpleGraph.sum_childDeg_zero_fin_three`, `SimpleGraph.childDeg_starGraph_fin_three_zero`, `SimpleGraph.childDeg_pathGraph_three_zero`

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*


### Edge-Completion Enumeration for Labeled Trees

`PaperLib.Combinatorics.LabeledTree.EdgeCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/EdgeCompletion.lean) · 28 public theorems · 0 definitions · 957 lines

This module develops exact edge-completion formulas for labeled trees on a finite vertex type `V` of cardinality `n = Nat.card V`, building on Moon's multinomial degree-sequence formula and Cayley's `n ^ (n - 2)` theorem in `PaperLib.Combinatorics.LabeledTree.Cayley`:

1. **Permutation conjugation invariance**: pulling back along vertex bijections preserves treehood (`SimpleGraph.isTree_comap_equiv_iff`), and `Equiv.Perm V` acts transitively on injective `Fin m → V` tuples, proving that single-edge, two-adjacent-edge, and two-disjoint-edge tree-completion counts depend only on `Nat.card V`.
2. **Single-edge completion**: for distinct `i ≠ j : V`, `Nat.card V * Nat.card {T : SimpleGraph V // T.IsTree ∧ T.Adj i j}` equals `2 * (Nat.card V) ^ (Nat.card V - 2)` (`SimpleGraph.mul_natCard_isTree_adj`), giving `1` when `Nat.card V = 2` (`SimpleGraph.natCard_isTree_adj_of_card_eq_two`) and `2 * n ^ (n - 3)` when `3 ≤ n` (`SimpleGraph.natCard_isTree_adj`).
3. **Multinomial degree moments and two-adjacent-edge completion**: polynomial differentiation of `(X + C (n - 1)) ^ m` in `ℕ[X]` yields the falling-factorial moment identity `SimpleGraph.sum_multinomial_mul_descFactorial`, the quadratic tree-degree sum `SimpleGraph.sum_isTree_ncard_neighborSet_mul_pred`, and for pairwise distinct `i, j, k : V` the count `3 * n ^ (n - 4)` when `4 ≤ n` (`SimpleGraph.natCard_isTree_adj_adj_share`) and `1` when `n = 3` (`SimpleGraph.natCard_isTree_adj_adj_share_of_card_eq_three`).
4. **Two-disjoint-edge completion**: double counting ordered pairs of distinct edges in trees on `V` gives `4 * n ^ (n - 4)` for pairwise distinct `i, j, k, l : V` (`SimpleGraph.natCard_isTree_adj_adj_disjoint`).
5. **`Set.ncard` forms and concrete witnesses**: `Set.ncard` versions of all completion formulas and concrete evaluations and sharpness witnesses on `Fin 2`, `Fin 3`, `Fin 4`, and `Fin 5`.

**Main declarations**

- `SimpleGraph.isTree_comap_equiv_iff`, `SimpleGraph.natCard_isTree_adj_eq`, `SimpleGraph.natCard_isTree_adj_adj_share_eq`, `SimpleGraph.natCard_isTree_adj_adj_disjoint_eq`
- `SimpleGraph.mul_natCard_isTree_adj`, `SimpleGraph.natCard_isTree_adj_of_card_eq_two`, `SimpleGraph.natCard_isTree_adj`, `SimpleGraph.mul_ncard_setOf_isTree_adj`, `SimpleGraph.ncard_setOf_isTree_adj_of_card_eq_two`, `SimpleGraph.ncard_setOf_isTree_adj`
- `SimpleGraph.sum_multinomial_mul_descFactorial`, `SimpleGraph.sum_isTree_ncard_neighborSet_mul_pred`, `SimpleGraph.natCard_isTree_adj_adj_share_of_card_eq_three`, `SimpleGraph.natCard_isTree_adj_adj_share`, `SimpleGraph.ncard_setOf_isTree_adj_adj_share_of_card_eq_three`, `SimpleGraph.ncard_setOf_isTree_adj_adj_share`
- `SimpleGraph.natCard_isTree_adj_adj_disjoint`, `SimpleGraph.ncard_setOf_isTree_adj_adj_disjoint`
- `SimpleGraph.ncard_setOf_isTree_adj_fin_two`, `SimpleGraph.ncard_setOf_isTree_adj_fin_three`, `SimpleGraph.ncard_setOf_isTree_adj_adj_share_fin_three`, `SimpleGraph.ncard_setOf_isTree_adj_fin_four`, `SimpleGraph.ncard_setOf_isTree_adj_adj_share_fin_four`, `SimpleGraph.ncard_setOf_isTree_adj_adj_disjoint_fin_four`, `SimpleGraph.ncard_setOf_isTree_adj_fin_five`, `SimpleGraph.ncard_setOf_isTree_adj_adj_share_fin_five`, `SimpleGraph.ncard_setOf_isTree_adj_adj_disjoint_fin_five`, `SimpleGraph.exists_isTree_adj_adj_disjoint_fin_four`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*; [Robinson 1971](https://doi.org/10.1016/0095-8956(71)90020-7), *Comparison of labeled trees with valency three*


### Forest Completion Counts and Spanning-Tree Containment Probabilities

`PaperLib.Combinatorics.LabeledTree.ForestCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/ForestCompletion.lean) · 35 public theorems · 5 definitions · 1,355 lines

This module establishes Moon's exact forest-completion enumeration theorem on `SimpleGraph V` and deduces the exact containment probability of any spanning forest in a uniform spanning tree of the complete graph `K_V = (⊤ : SimpleGraph V)` under standard Lean axioms:

1. **Forest component-count and maximality identities**: every connected component `c` of an acyclic graph `F : SimpleGraph V` induces a tree (`SimpleGraph.IsAcyclic.isTree_induce_supp` and `SimpleGraph.IsAcyclic.isTree_connectedComponent`), finite acyclic graphs satisfy `F.edgeFinset.card + Fintype.card F.ConnectedComponent = Fintype.card V` (`SimpleGraph.IsAcyclic.card_edgeFinset_add_card_connectedComponent`), trees admit a unique tree completion (`SimpleGraph.IsTree.natCard_isTree_le`), and non-acyclic graphs admit `0` tree completions (`SimpleGraph.not_isAcyclic_natCard_isTree_le_eq_zero`).
2. **Component contraction and cross-edge fiber bijection**: `SimpleGraph.contractComponents F T` contracts the connected components of `F` inside a supergraph `T`. When `F ≤ T` and `T` is a tree, `T` introduces no intra-component chords beyond `F` (`SimpleGraph.IsAcyclic.adj_of_le_of_mem_supp`), every edge of `contractComponents F T` lifts to a unique edge of `T` (`SimpleGraph.IsAcyclic.existsUnique_edge_map_connectedComponentMk`), and `contractComponents F T` is itself a tree (`SimpleGraph.IsTree.contractComponents_of_le`). Conversely, `SimpleGraph.liftComponents F T₀ φ` adjoins any cross-edge selection `φ` over a component tree `T₀ : SimpleGraph F.ConnectedComponent` to `F`, yielding an explicit equivalence `SimpleGraph.IsAcyclic.treeCompletionFiberEquiv` whose finite fiber cardinality is `∏ c : F.ConnectedComponent, c.supp.ncard ^ (T₀.neighborSet c).ncard` (`SimpleGraph.IsAcyclic.natCard_isTree_le_contractComponents_eq`).
3. **Moon's forest-completion formula and uniform spanning tree containment**: summing the fiber product over component trees `T₀` grouped by shifted degree sequences via Moon's multinomial formula (`SimpleGraph.natCard_isTree_ncard_neighborSet_eq_succ`) and the multinomial theorem (`Finset.sum_pow_eq_sum_piAntidiag`) yields `Fintype.card V * Nat.card {T : SimpleGraph V // T.IsTree ∧ F ≤ T} = (Fintype.card V) ^ (Fintype.card F.ConnectedComponent - 1) * ∏ c : F.ConnectedComponent, c.supp.ncard` (`SimpleGraph.IsAcyclic.mul_natCard_isTree_le`) and the disconnected division-free form `SimpleGraph.IsAcyclic.natCard_isTree_le_of_not_connected`. Combining this with Cayley's `n ^ (n - 2)` count for `(⊤ : SimpleGraph V).spanningTrees` (`SimpleGraph.card_spanningTrees_top`) gives the exact containment probability `(∏ c : F.ConnectedComponent, (c.supp.ncard : ℝ)) / (Fintype.card V : ℝ) ^ F.edgeFinset.card` under `(⊤ : SimpleGraph V).uniformSpanningTree` (`SimpleGraph.IsAcyclic.uniformSpanningTree_top_real_le`, `SimpleGraph.IsAcyclic.uniformOn_spanningTrees_top_real_le`).
4. **Concrete witnesses**: evaluations on `Fin 3` and `Fin 4` for single edges, a disjoint two-edge matching, and the non-acyclic triangle `⊤` on `Fin 3`.

**Main declarations**

- `SimpleGraph.IsAcyclic.isTree_induce_supp`, `SimpleGraph.IsAcyclic.card_edgeFinset_add_card_connectedComponent`, `SimpleGraph.IsTree.eq_of_isTree_of_le`, `SimpleGraph.IsTree.natCard_isTree_le`, `SimpleGraph.not_isAcyclic_natCard_isTree_le_eq_zero`
- `SimpleGraph.contractComponents`, `SimpleGraph.contractComponents_def`, `SimpleGraph.contractComponents_adj`, `SimpleGraph.Connected.contractComponents`, `SimpleGraph.IsAcyclic.adj_of_le_of_mem_supp`, `SimpleGraph.IsAcyclic.existsUnique_edge_map_connectedComponentMk`, `SimpleGraph.IsTree.contractComponents_of_le`
- `SimpleGraph.liftComponents`, `SimpleGraph.liftComponents_def`, `SimpleGraph.le_liftComponents`, `SimpleGraph.liftComponents_adj`, `SimpleGraph.contractComponents_liftComponents`, `SimpleGraph.IsAcyclic.isTree_liftComponents`, `SimpleGraph.IsAcyclic.treeCompletionFiberEquiv`, `SimpleGraph.crossEdgeEquiv`, `SimpleGraph.natCard_crossEdge_eq_mul`, `SimpleGraph.IsAcyclic.natCard_isTree_le_contractComponents_eq`
- `SimpleGraph.IsAcyclic.natCard_isTree_le_of_two_le_card_connectedComponent`, `SimpleGraph.IsAcyclic.natCard_isTree_le_of_not_connected`, `SimpleGraph.IsAcyclic.mul_natCard_isTree_le`, `SimpleGraph.IsAcyclic.mul_ncard_setOf_isTree_le`, `SimpleGraph.card_spanningTrees_top`, `SimpleGraph.IsAcyclic.uniformSpanningTree_top_real_le`, `SimpleGraph.IsAcyclic.uniformOn_spanningTrees_top_real_le`, `SimpleGraph.not_isAcyclic_uniformSpanningTree_top_real_le_eq_zero`, `SimpleGraph.not_isAcyclic_uniformOn_spanningTrees_top_real_le_eq_zero`
- `SimpleGraph.natCard_isTree_edge_fin_three`, `SimpleGraph.uniformSpanningTree_top_real_edge_fin_three`, `SimpleGraph.natCard_isTree_edge_fin_four`, `SimpleGraph.uniformSpanningTree_top_real_edge_fin_four`, `SimpleGraph.natCard_isTree_matching_fin_four`, `SimpleGraph.uniformSpanningTree_top_real_matching_fin_four`, `SimpleGraph.natCard_isTree_top_fin_three`, `SimpleGraph.uniformSpanningTree_top_real_top_fin_three`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*


### Hooks, Depth, and Mahonian Statistics on Rooted Forests

`PaperLib.Combinatorics.LabeledTree.ForestHook` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/ForestHook.lean) · 59 public theorems · 15 definitions · 1,037 lines

This module develops the directed parent-child and ancestor-descendant structure on a rooted forest `(F, roots)` (`SimpleGraph.IsRootedForest`), defines vertex hooks `hF.hook u`, hook lengths `hF.hookLength u`, and total forest depth `hF.depth`, proves the recursive child decomposition of hooks and the equivalence between non-root hook sums, `∑ u, (h(u) - 1)`, and root-distance sums, and develops the Björner–Wachs left/right hook lengths and major/comajor indices alongside the Mallows–Riordan inversion/coinversion indices on finite linearly ordered vertex types.

**Main declarations**

- `SimpleGraph.IsRootedForest.IsChild`, `SimpleGraph.IsRootedForest.isChild_def`, `SimpleGraph.IsRootedForest.isChild_iff`, `SimpleGraph.IsRootedForest.isChild_iff_adj_and_dist_lt`: directed parent-to-child relation away from `roots`.
- `SimpleGraph.IsRootedForest.IsAncestor`, `SimpleGraph.IsRootedForest.isAncestor_def`, `SimpleGraph.IsRootedForest.isAncestor_iff`, `SimpleGraph.IsRootedForest.dist_iterate_forestParent`, `SimpleGraph.IsRootedForest.isAncestor_iff_eq_or_exists_isChild`, `SimpleGraph.IsRootedForest.IsChild.isAncestor_unique`: iterated-parent ancestor partial order and unique-child step along paths from roots.
- `SimpleGraph.IsRootedForest.children`, `SimpleGraph.IsRootedForest.hook`, `SimpleGraph.IsRootedForest.ancestors`, `SimpleGraph.IsRootedForest.hookLength`, `SimpleGraph.IsRootedForest.depth`, `SimpleGraph.IsRootedForest.hookLength_eq_one_add_sum_children`, `SimpleGraph.IsRootedForest.depth_eq_sum_hookLength_sub_one`, `SimpleGraph.IsRootedForest.depth_eq_sum_dist_rootOf`, `SimpleGraph.IsRootedForest.hookLength_optionTree_some`: finite child sets, hooks, ancestor sets, hook lengths, total depth, and `Option`-tree compatibility.
- `SimpleGraph.IsRootedForest.leftHookLength`, `SimpleGraph.IsRootedForest.rightHookLength`, `SimpleGraph.IsRootedForest.maj`, `SimpleGraph.IsRootedForest.comaj`, `SimpleGraph.IsRootedForest.vertexInv`, `SimpleGraph.IsRootedForest.vertexCoinv`, `SimpleGraph.IsRootedForest.inv`, `SimpleGraph.IsRootedForest.coinv`, `SimpleGraph.IsRootedForest.maj_add_comaj_eq_depth`, `SimpleGraph.IsRootedForest.inv_add_coinv_eq_depth`: left/right hook lengths and Mahonian statistics on linearly ordered rooted forests, together with root-preserving graph-isomorphism and order-isomorphism invariance and a concrete `Fin 3` witness separating `maj` from `inv` pointwise.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Björner & Wachs 1989](https://doi.org/10.1016/0097-3165(89)90028-9), *q-Hook length formulas for forests*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*


### Rising-Factorial Hook-Length Formula for Rooted Forests and Labeled Trees

`PaperLib.Combinatorics.LabeledTree.ForestHookFormula` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/ForestHookFormula.lean) · 20 public theorems · 11 definitions · 1,023 lines

This module develops the finite carrier `SimpleGraph.RootedForest V` of rooted forests on a vertex type `V`, its component-counting invariant `SimpleGraph.RootedForest.numComponents`, vertex-type transport and disjoint-sum operations on rooted forests, and proves the tree hook-product identity together with the rising-factorial hook-length formula for rooted forests over any characteristic zero field (both in evaluation form and as a polynomial identity in `K[X]`).

**Main declarations**

- `SimpleGraph.RootedForest`, `SimpleGraph.instFintypeRootedForest`, `SimpleGraph.card_rootedForest`: finite subtype of rooted forests `(F, roots)` on `V`, with cardinality `(|V| + 1) ^ (|V| - 1)`.
- `SimpleGraph.IsRootedForest.rootsEquivConnectedComponent`, `SimpleGraph.RootedForest.numComponents`, `SimpleGraph.RootedForest.numComponents_eq_card_connectedComponent`: component count of a finite rooted forest and its equality with the number of connected components.
- `SimpleGraph.RootedForest.equivCongr`, `SimpleGraph.RootedForest.numComponents_equivCongr`, `SimpleGraph.RootedForest.hookLength_equivCongr`, `SimpleGraph.IsRootedForest.sum`, `SimpleGraph.RootedForest.sum`, `SimpleGraph.IsRootedForest.hookLength_sum_inl`, `SimpleGraph.IsRootedForest.hookLength_sum_inr`, `SimpleGraph.RootedForest.numComponents_sum`: bijective transport and disjoint sum of rooted forests and compatibility with hook lengths and component counts.
- `SimpleGraph.sum_isTree_prod_inv_hookLength_root`, `SimpleGraph.sum_isTree_prod_inv_hookLength`: labeled-tree inverse hook-product identities summing to `|V|⁻¹ * (|V| - 1)!` at a fixed root and `(|V| - 1)!` across all roots.
- `SimpleGraph.sum_rootedForest_pow_numComponents_prod_inv_hookLength`, `SimpleGraph.sum_rootedForest_prod_inv_hookLength`, `SimpleGraph.sum_rootedForest_C_prod_inv_hookLength_mul_X_pow`: rising-factorial hook-length identity `∑ F, z ^ comp(F) * ∏ v, h_F(v)⁻¹ = ∏ j < |V|, (z + j)`, its `z = 1` specialization `|V|!`, and the corresponding identity in `Polynomial K`.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Björner & Wachs 1989](https://doi.org/10.1016/0097-3165(89)90028-9), *q-Hook length formulas for forests*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*


### Bijective Equidistribution of Forest Mahonian Statistics

`PaperLib.Combinatorics.LabeledTree.ForestMahonian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/ForestMahonian.lean) · 17 public theorems · 23 definitions · 1,299 lines

This module constructs an explicit root-preserving graph-isomorphism bijection on finite linearly ordered rooted forests sending `(maj, comaj)` to `(inv, coinv)`, and lifts it to `SimpleGraph.DecoratedRootedForest V X Y` while preserving vertex hook lengths, edge labels, and root labels. All results are proved under standard Lean axioms.

**Main declarations**

- `SimpleGraph.maj_cyclicShift_succ`: cyclic rotation by `finRotate (m + 1)` on a tree over `Fin (m + 1)` rooted at `r` (`r.1 < m`) increments `IsRootedForest.maj` by `1`.
- `SimpleGraph.rootedForestMajInvPerm`, `SimpleGraph.rootedForestMajInvEquiv`, `SimpleGraph.rootedForestMajInvIso`, `SimpleGraph.rootedForestMajInvIso_mem_roots_iff`, `SimpleGraph.hookLength_rootedForestMajInvEquiv`, `SimpleGraph.depth_rootedForestMajInvEquiv`, `SimpleGraph.inv_rootedForestMajInvEquiv`, `SimpleGraph.coinv_rootedForestMajInvEquiv`, `SimpleGraph.maj_rootedForestMajInvEquiv_symm`, `SimpleGraph.comaj_rootedForestMajInvEquiv_symm`.
- `SimpleGraph.DecoratedRootedForest.toRootedForest`, `SimpleGraph.decoratedRootedForestMajInvEquiv`, `SimpleGraph.decoratedRootedForestMajInvIso`, `SimpleGraph.hookLength_decoratedRootedForestMajInvEquiv`, `SimpleGraph.inv_decoratedRootedForestMajInvEquiv`, `SimpleGraph.coinv_decoratedRootedForestMajInvEquiv`, `SimpleGraph.edgeLabel_decoratedRootedForestMajInvEquiv`, `SimpleGraph.rootLabel_decoratedRootedForestMajInvEquiv`.

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Björner & Wachs 1989](https://doi.org/10.1016/0097-3165(89)90028-9), *q-Hook length formulas for forests*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*


### Increasing Trees, Parent-Map Enumeration, and Induced Sector Subtrees

`PaperLib.Combinatorics.LabeledTree.IncreasingTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/IncreasingTree.lean) · 49 public theorems · 9 definitions · 910 lines

This module develops reusable combinatorics of increasing (heap-ordered) trees on `SimpleGraph V` for a linearly ordered vertex type `[LinearOrder V]`, proved under standard Lean axioms:

1. **Increasing trees and structural characterizations** (`SimpleGraph.IsOrderIncreasingTree`, `SimpleGraph.isOrderIncreasingTree_tfae`): parent-decreasing trees rooted at a global minimum `r`, strictly increasing root-path supports, and (for finite `V`) unique smaller neighbors.
2. **Bundled increasing trees, order transport, and enumeration** (`SimpleGraph.IncreasingTree`, `SimpleGraph.IncreasingTree.congrOrderIso`, `SimpleGraph.minVertex`, `SimpleGraph.increasingTreeEquivParentMap`, `SimpleGraph.increasingTreeFinSuccEquiv`, `SimpleGraph.fintypeCard_increasingTree`, `SimpleGraph.fintypeCard_increasingTree_Icc`).
3. **Descendant sectors and induced subtree decomposition** (`SimpleGraph.IsTree.adj_of_mem_sector_of_mem_compl_sector_iff`, `SimpleGraph.IsOrderIncreasingTree.induce_sector`, `SimpleGraph.IsOrderIncreasingTree.induce_compl_sector`, `SimpleGraph.IncreasingTree.induceSector`, `SimpleGraph.IncreasingTree.induceComplSector`).
4. **Small-order and separation witnesses** on `Fin 2`, `Fin 3`, and `ℤ` (`hasse ℤ`).

**Main declarations**

- `SimpleGraph.IsOrderIncreasingTree`, `SimpleGraph.isOrderIncreasingTree_def`, `SimpleGraph.isOrderIncreasingTree_iff`, `SimpleGraph.isOrderIncreasingTree_iff_uniquePath_isChain`, `SimpleGraph.isOrderIncreasingTree_tfae`, `SimpleGraph.isOrderIncreasingTree_iff_isTree_and_existsUnique_lt_adj`
- `SimpleGraph.IncreasingTree`, `SimpleGraph.IncreasingTree.instFintype`, `SimpleGraph.IncreasingTree.congrOrderIso`, `SimpleGraph.minVertex`, `SimpleGraph.increasingTreeEquivParentMap`, `SimpleGraph.increasingTreeFinSuccEquiv`, `SimpleGraph.orderIsoFinOfCardEq`, `SimpleGraph.fintypeCard_increasingTree`, `SimpleGraph.fintypeCard_increasingTree_Icc`
- `SimpleGraph.IsTree.root_mem_compl_sector`, `SimpleGraph.IsTree.rootParent_mem_compl_sector`, `SimpleGraph.IsTree.adj_of_mem_sector_of_mem_compl_sector_iff`, `SimpleGraph.IsOrderIncreasingTree.le_of_isAncestor`, `SimpleGraph.IsOrderIncreasingTree.lt_of_isAncestor_ne`, `SimpleGraph.IsOrderIncreasingTree.le_of_mem_sector`, `SimpleGraph.IsOrderIncreasingTree.induce_sector`, `SimpleGraph.IsOrderIncreasingTree.induce_compl_sector`, `SimpleGraph.IncreasingTree.induceSector`, `SimpleGraph.IncreasingTree.induceComplSector`
- `SimpleGraph.fintypeCard_increasingTree_fin_two`, `SimpleGraph.isOrderIncreasingTree_top_fin_two`, `SimpleGraph.fintypeCard_increasingTree_fin_three`, `SimpleGraph.not_isOrderIncreasingTree_top_fin_three`, `SimpleGraph.isTree_and_not_isOrderIncreasingTree_star_two_fin_three`, `SimpleGraph.hasse_int_unique_lt_adj_and_not_isOrderIncreasingTree`, `SimpleGraph.isOrderIncreasingTree_starGraph_fin_three`, `SimpleGraph.isOrderIncreasingTree_pathGraph_three`

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Björner & Wachs 1989](https://doi.org/10.1016/0097-3165(89)90028-9), *q-Hook length formulas for forests*


### Rooted Tree Out-Degree Enumeration and Subtree Disjointness

`PaperLib.Combinatorics.LabeledTree.OutDegree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/OutDegree.lean) · 26 public theorems · 4 definitions · 989 lines

This module develops the enumerative theory of vertex out-degrees and out-degree count sequences on finite rooted trees, together with subtree out-degree preservation and disjointness criteria:

1. **Basic rooted out-degree identities**: `SimpleGraph.IsTree.outDegree_eq_zero_of_subsingleton`, `SimpleGraph.IsTree.sum_univ_outDegree`, `SimpleGraph.IsTree.outDegree_root_pos_of_nontrivial`, and `SimpleGraph.IsTree.outDegree_lt_card`.
2. **Multinomial enumeration by vertex out-degree**: `SimpleGraph.natCard_isTree_rooted_outDegree_eq` shows that on a finite nonempty vertex type `V`, the number of rooted trees `(r, T)` having out-degree function `f : V → ℕ` equals `Nat.multinomial Finset.univ f` when `∑ v, f v = Fintype.card V - 1` and `0` otherwise.
3. **Out-degree count sequences (Stanley, *Enumerative Combinatorics*, Vol. 2, Ch. 5)**: `SimpleGraph.IsTree.outDegreeCounts`, `SimpleGraph.IsOutDegreeCountSeq`, `SimpleGraph.outDegreeCountDenom`, `SimpleGraph.outDegreeCountDenom_dvd_factorial_mul`, `SimpleGraph.natCard_isTree_rooted_outDegreeCounts_mul_denom`, and `SimpleGraph.natCard_isTree_rooted_outDegreeCounts_eq`, proving that the number of rooted trees on `V` (`|V| = k`) with exactly `c j` vertices of out-degree `j` equals `(k - 1)! * k! / ((∏ j < k, (j!) ^ (c j)) * (∏ j < k, (c j)!))` when `c` is a valid out-degree count sequence and `0` otherwise.
4. **Subtree out-degrees and equal-size subtree disjointness**: `SimpleGraph.IsTree.outDegree_subtreeGraph_eq`, `SimpleGraph.IsTree.disjoint_subtreeVerts_of_ncard_eq`, `SimpleGraph.IsTree.ne_root_of_disjoint_subtreeVerts`, and `SimpleGraph.IsTree.ne_root_of_ncard_subtreeVerts_eq`.
5. **Non-vacuity and concrete sharpness witnesses on `Fin 3` and `Fin 4`**.

**Main declarations**

- `SimpleGraph.IsTree.outDegree_eq_zero_of_subsingleton`
- `SimpleGraph.IsTree.sum_univ_outDegree`
- `SimpleGraph.IsTree.outDegree_root_pos_of_nontrivial`
- `SimpleGraph.natCard_isTree_rooted_outDegree_eq`
- `SimpleGraph.IsTree.outDegree_lt_card`
- `SimpleGraph.IsTree.outDegreeCounts`, `SimpleGraph.IsTree.outDegreeCounts_def`, `SimpleGraph.IsTree.outDegreeCounts_eq_zero_of_le`, `SimpleGraph.IsTree.sum_range_outDegreeCounts`, `SimpleGraph.IsTree.sum_mul_outDegreeCounts`, `SimpleGraph.IsTree.isOutDegreeCountSeq_outDegreeCounts`
- `SimpleGraph.IsOutDegreeCountSeq`, `SimpleGraph.isOutDegreeCountSeq_def`, `SimpleGraph.isOutDegreeCountSeq_iff`
- `SimpleGraph.outDegreeCountDenom`, `SimpleGraph.outDegreeCountDenom_def`, `SimpleGraph.outDegreeCountDenom_pos`, `SimpleGraph.outDegreeCountDenom_dvd_factorial_mul`
- `SimpleGraph.natCard_isTree_rooted_outDegreeCounts_mul_denom`, `SimpleGraph.natCard_isTree_rooted_outDegreeCounts_eq`
- `SimpleGraph.IsTree.outDegree_subtreeGraph_eq`
- `SimpleGraph.IsTree.disjoint_subtreeVerts_of_ncard_eq`, `SimpleGraph.IsTree.ne_root_of_disjoint_subtreeVerts`, `SimpleGraph.IsTree.ne_root_of_ncard_subtreeVerts_eq`
- `SimpleGraph.outDegree_pathGraph_three_witness`, `SimpleGraph.natCard_isTree_rooted_outDegreeCounts_fin_three_witness`, `SimpleGraph.natCard_isTree_rooted_outDegree_fin_four_witness`, `SimpleGraph.natCard_isTree_rooted_outDegreeCounts_fin_four_witness`, `SimpleGraph.outDegree_subtreeGraph_fin_three_witness`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*; [Cori & Vauquelin 1981](https://doi.org/10.4153/cjm-1981-078-2), *Planar Maps are Well Labeled Trees*


### Rooted Tree Automorphism Wreath Structure and Cardinality

`PaperLib.Combinatorics.LabeledTree.RootedAut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/RootedAut.lean) · 29 public theorems · 13 definitions · 909 lines

This module develops the recursive semidirect-product decomposition and cardinality formula for the automorphism group of a finite rooted tree `(T, r)`, building on the canonical labeling and child subtree infrastructure in `PaperLib.Combinatorics.LabeledTree.RootedCanonLabel`:

1. **Automorphism group wreath / semidirect decomposition & cardinality formula**: the child-subtree product `SimpleGraph.RootedAutBase`, the isomorphism-class permutation product `SimpleGraph.RootedAutTop`, the conjugation action `SimpleGraph.rootedAutSemidirectAct`, the explicit group isomorphism `SimpleGraph.rootedAutSubgroupMulEquivSemidirect` decomposing `rootedAutSubgroup T r` as `(∏ c, Aut(T_c)) ⋊ (∏ C, Perm C)`, and the exact cardinality formula `SimpleGraph.natCard_rootedAutSubgroup_eq`.
2. **Concrete `[Nontrivial]` witnesses**: exact automorphism counts and orbit separations on `pathGraph 3` (at midpoint `1` and endpoint `0`) and `starGraph (0 : Fin 4)` (at center `0`).

**Main declarations**

- `SimpleGraph.RootedAutBase`, `SimpleGraph.RootedAutTop`, `SimpleGraph.rootedAutSemidirectAct`, `SimpleGraph.rootedAutSubgroupMulEquivSemidirect`, `SimpleGraph.natCard_rootedAutSubgroup_eq`
- `SimpleGraph.natCard_rootedAutSubgroup_pathGraph_three_mid`, `SimpleGraph.same_orbit_pathGraph_three_mid_leaves`, `SimpleGraph.natCard_rootedAutSubgroup_pathGraph_three_end`, `SimpleGraph.distinct_orbits_pathGraph_three_end`, `SimpleGraph.natCard_rootedAutSubgroup_starGraph_four`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Cori & Vauquelin 1981](https://doi.org/10.4153/cjm-1981-078-2), *Planar Maps are Well Labeled Trees*; [Robinson 1971](https://doi.org/10.1016/0095-8956(71)90020-7), *Comparison of labeled trees with valency three*


### Rooted Tree Canonical Labeling and Orbit Partition

`PaperLib.Combinatorics.LabeledTree.RootedCanonLabel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/RootedCanonLabel.lean) · 54 public theorems · 21 definitions · 1,343 lines

This module develops rooted tree isomorphisms, child-subtree decomposition, Edmonds' canonical nested sorted-list labeling for finite rooted trees, and the Colbourn–Booth orbit-partition theorem:

1. **Rooted tree isomorphisms, automorphisms, and child subtrees**: `SimpleGraph.RootedTreeIso`, `SimpleGraph.rootedAutSubgroup` (the subgroup of `T ≃g T` fixing the root `r`), `SimpleGraph.subtreeVerts` / `SimpleGraph.subtreeGraph`, `SimpleGraph.IsTree.isTree_subtreeGraph`, the root-children partition of `V \ {r}` into disjoint child subtrees (`SimpleGraph.IsTree.existsUnique_child_mem_subtreeVerts`, `SimpleGraph.IsTree.rootChildrenSubtreeSigmaEquiv`), and subtree isomorphism gluing (`SimpleGraph.glueRootedTreeIso`).
2. **Edmonds' canonical nested sorted-list labeling (`SimpleGraph.CanonTree`)**: the inductive rooted tree shape `CanonTree.node (children : List CanonTree)` with computable `LinearOrder`, the canonical labeling `SimpleGraph.canonLabel`, and **Edmonds' isomorphism theorem** (`SimpleGraph.canonLabel_eq_iff_nonempty_rootedTreeIso`).
3. **Colbourn–Booth orbit-partition theorem**: `SimpleGraph.rootPathLabels` (the list of canonical labels along `hT.uniquePath r v`) and `SimpleGraph.same_orbit_rootedAut_iff_rootPathLabels_eq`.

**Main declarations**

- `SimpleGraph.RootedTreeIso`, `SimpleGraph.rootedAutSubgroup`, `SimpleGraph.mem_rootedAutSubgroup_iff`
- `SimpleGraph.subtreeVerts`, `SimpleGraph.subtreeGraph`, `SimpleGraph.IsTree.isTree_subtreeGraph`, `SimpleGraph.IsTree.existsUnique_child_mem_subtreeVerts`, `SimpleGraph.IsTree.rootChildrenSubtreeSigmaEquiv`, `SimpleGraph.glueRootedTreeIso`
- `SimpleGraph.CanonTree`, `SimpleGraph.canonLabel`, `SimpleGraph.canonLabel_eq_iff_nonempty_rootedTreeIso`
- `SimpleGraph.rootPathLabels`, `SimpleGraph.same_orbit_rootedAut_iff_rootPathLabels_eq`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Cori & Vauquelin 1981](https://doi.org/10.4153/cjm-1981-078-2), *Planar Maps are Well Labeled Trees*; [Robinson 1971](https://doi.org/10.1016/0095-8956(71)90020-7), *Comparison of labeled trees with valency three*


### Rooted Forests and Parent-Map Tree Characterizations

`PaperLib.Combinatorics.LabeledTree.RootedForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/RootedForest.lean) · 37 public theorems · 12 definitions · 564 lines

This module develops rooted forests on `SimpleGraph V`, their canonical bijection with trees on `Option V`, the parent-map characterization and permutation-equivariance criterion for rooted trees, and the edge--non-root bijection on rooted forests.

**Main declarations**

- `SimpleGraph.IsRootedForest`, `SimpleGraph.isRootedForest_def`, `SimpleGraph.isRootedForest_iff`, `SimpleGraph.IsRootedForest.isAcyclic`, `SimpleGraph.IsRootedForest.existsUnique_root`, `SimpleGraph.IsTree.isRootedForest_singleton`, `SimpleGraph.isRootedForest_empty`
- `SimpleGraph.optionTreeOfForest`, `SimpleGraph.isTree_optionTreeOfForest`, `SimpleGraph.isRootedForest_of_optionTree`, `SimpleGraph.rootedForestEquivTreeOption`
- `SimpleGraph.IsTree.rootParent`, `SimpleGraph.IsTree.rootParent_self`, `SimpleGraph.IsTree.adj_rootParent_of_ne`, `SimpleGraph.IsTree.dist_rootParent_add_one`, `SimpleGraph.IsTree.rootParent_eq_iff`, `SimpleGraph.IsTree.adj_iff_rootParent`, `SimpleGraph.IsTree.iterate_rootParent_dist`, `SimpleGraph.IsTree.comap_perm_eq_iff_rootParent`
- `SimpleGraph.graphOfParentMap`, `SimpleGraph.isTree_graphOfParentMap`, `SimpleGraph.rootedTreeEquivParentMap`
- `SimpleGraph.IsRootedForest.rootOf`, `SimpleGraph.IsRootedForest.forestParent`, `SimpleGraph.IsRootedForest.forestParent_eq_iff`, `SimpleGraph.IsRootedForest.edgeEquivNonRoot`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*


### Generalized Cayley Rooted Forest Formula and Meir--Moon Tree Distance Enumeration

`PaperLib.Combinatorics.LabeledTree.RootedForestCount` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/RootedForestCount.lean) · 11 public theorems · 3 definitions · 1,175 lines

Flags: 1 formalization caveat

This module establishes two classical enumeration theorems for labeled trees and forests on a finite vertex type `V`:

1. **Generalized Cayley / Takács rooted forest formula**: For any finite vertex type `V` with `Fintype.card V = s` and any nonempty root subset `R : Finset V` of cardinality `k = R.card`, the number of rooted labeled forests `(F, R)` on `V` equals $$T_{s, k} = \begin{cases} k \cdot s^{s - k - 1} & \text{if } 1 \le k &lt; s, \\ 1 & \text{if } k = s. \end{cases}$$ The proof transports `(F, R)` via `SimpleGraph.rootedForestEquivTreeOption` to trees on `Option V` whose neighborhood of `none` is `Option.some '' R`, uses symmetric group invariance on `k`-subsets of `V`, and sums Moon's multinomial degree-sequence formula (`SimpleGraph.natCard_isTree_ncard_neighborSet_eq_succ`) over `Finset.piAntidiag`.
2. **Backbone--forest decomposition and Meir--Moon labeled tree distance distribution**: For `s = Fintype.card V ≥ 2`, distinct vertices `u ≠ v`, and `1 ≤ ℓ ≤ s - 1`, decomposing a tree `T` with `T.dist u v = ℓ` into its unique `(ℓ + 1)`-vertex path `hT.uniquePath u v` and the complementary rooted forest on those `ℓ + 1` roots yields $$|\{T \text{ tree on } V : \mathrm{dist}_T(u, v) = \ell\}| = (\ell + 1) s^{s - \ell - 2} \frac{(s - 2)!}{(s - \ell - 1)!},$$ and dividing by Cayley's `s^{s - 2}` gives the Meir--Moon uniform labeled tree distance probability `SimpleGraph.meirMoonTreeDistProb s ℓ`.

**Main declarations**

- `SimpleGraph.natCard_isRootedForest`, `SimpleGraph.natCard_isRootedForest_of_card_lt`, `SimpleGraph.natCard_isRootedForest_univ`, `SimpleGraph.ncard_setOf_isRootedForest`, `SimpleGraph.fintypeCard_isRootedForest`
- `SimpleGraph.natCard_isTree_dist_eq`, `SimpleGraph.ncard_setOf_isTree_dist_eq`, `SimpleGraph.meirMoonTreeDistProb`, `SimpleGraph.meirMoonTreeDistProb_def`, `SimpleGraph.natCard_isTree_dist_eq_div_natCard_isTree`
- `SimpleGraph.natCard_isRootedForest_fin_three_two_witness`, `SimpleGraph.natCard_isTree_dist_eq_fin_three_witness`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*


### Generalized Prüfer Bijection and Decorated Rooted Forest Enumeration

`PaperLib.Combinatorics.LabeledTree.RootedForestPrufer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/RootedForestPrufer.lean) · 33 public theorems · 23 definitions · 1,279 lines

Flags: 2 formalization caveats

This module develops edge- and root-decorated rooted forests on `SimpleGraph V`, proves the generalized Prüfer bijection between `SimpleGraph.DecoratedRootedForest V X Y` and `SimpleGraph.GenPruferSeq V X Y` on finite nonempty linearly ordered vertex types, deduces the forest enumeration formula `(m * |X| + |Y|) ^ (m - 1) * |Y|` and the classical Prüfer bijection for labeled trees, and supplies concrete sharpness and separation witnesses.

**Main declarations**

- `SimpleGraph.DecoratedRootedForest`, `SimpleGraph.GenPruferSeq`, `SimpleGraph.pruferEncode`, `SimpleGraph.pruferDecode`, `SimpleGraph.pruferDecode_pruferEncode`, `SimpleGraph.pruferEncode_pruferDecode`, `SimpleGraph.decoratedRootedForestEquivGenPruferSeq`
- `SimpleGraph.card_genPruferSeq`, `SimpleGraph.card_decoratedRootedForest`, `SimpleGraph.treeEquivPruferCode`
- `SimpleGraph.card_decoratedRootedForest_empty`, `SimpleGraph.card_decoratedRootedForest_fin_two`, `SimpleGraph.card_decoratedRootedForest_fin_three`, `SimpleGraph.exists_isRootedForest_fin_three`, `SimpleGraph.exists_isAcyclic_not_isRootedForest_fin_three`

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*


### Rooted Prüfer Bijection for Arbitrary Roots

`PaperLib.Combinatorics.LabeledTree.RootedPrufer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/LabeledTree/RootedPrufer.lean) · 24 public theorems · 5 definitions · 863 lines

This module specializes the generalized Prüfer bijection of `PaperLib.Combinatorics.LabeledTree.RootedForestPrufer` to trees on a finite nonempty linearly ordered vertex type `V` equipped with an arbitrary distinguished root `r : V` (not necessarily the maximum element of `V`).

**Main declarations**

- `SimpleGraph.rootOfSeq`, `SimpleGraph.rootOfSeq_of_two_le`, `SimpleGraph.rootOfSeq_of_subsingleton`: canonical root extracted from a length-`(|V| - 1)` Prüfer sequence (`c (|V| - 2)` when `2 ≤ |V|`, or the unique vertex when `|V| = 1`).
- `SimpleGraph.encodeLeaf_ne_root_of_lt`, `SimpleGraph.encodeLeaf_last_eq_root`, `SimpleGraph.encodeParentOpt_eq_some_rootParent`, `SimpleGraph.encodeParentOpt_last_eq_none`, `SimpleGraph.encodeParentOpt_penultimate_eq_some_root`, `SimpleGraph.encodeLeaf_injective`: peeling invariants for singleton-rooted trees `(r, T)` under `optionTreeOfForest T {r}`.
- `SimpleGraph.rootedTreeEquivPruferSeq`, `SimpleGraph.rootedTreeEquivPruferSeq_symm_fst`, `SimpleGraph.rootedTreeEquivPruferSeq_last`: explicit bijection `{p : V × SimpleGraph V // p.2.IsTree} ≃ (Fin (Fintype.card V - 1) → V)`.
- `SimpleGraph.rootedTreePeelLeafEquiv`, `SimpleGraph.rootParent_rootedTreePeelLeafEquiv`, `SimpleGraph.edgeEquivRootedTree`, `SimpleGraph.edgeSet_rootedTree`, `SimpleGraph.rootedTreePeelLeafEquiv_isMin_unused`, `SimpleGraph.natCard_rootedTree`, `SimpleGraph.fintypeCard_rootedTree`: leaf-peeling bijection onto `{u : V // u ≠ r}`, edge-set characterization, inverse greedy-leaf specification, and enumeration `|V| ^ (|V| - 1)`.
- `SimpleGraph.card_rootedTree_fin_three`, `SimpleGraph.rootedTreeEquivPruferSeq_fin_four_nonmax`: concrete enumeration and non-maximal-root witnesses on `Fin 3` and `Fin 4`.

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Takács 1990](https://doi.org/10.1016/0097-3165(90)90064-4), *On Cayley's formula for counting forests*; [Meir & Moon 1978](https://doi.org/10.4153/cjm-1978-085-0), *On the Altitude of Nodes in Random Trees*


