# Girth Ramsey Theory

Area `PaperLib.Combinatorics.GirthRamseyTheory` of DeepMind's PaperLib: 11 modules, 265 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BernoulliGraph` | 20 | Bernoulli Subset Weights, Edge-Sampled Graphs, and Quantitative Short-Cycle Alteration |
| `CycleGirth` | 22 | Cycle Graphs, Extended Girth, Transversal Alteration, and Forest Containment |
| `ErdosGirth` | 5 | Erdős's High-Girth High-Chromatic Theorem |
| `ErdosGirthPower` | 9 | Erdős's Quantitative Power-Law High-Girth Independence Bound |
| `ForestRamsey` | 11 | Chromatic Forest Arrowing and Chvátal's Tree–Clique Ramsey Theorem |
| `GirthRamsey` | 11 | Arbitrary-Girth Vertex-Ramsey and Edge-Ramsey Dichotomies |
| `InducedVertexRamsey` | 34 | Induced Vertex-Ramsey Arrows, Complement Duality, and Disjoint-Union Invariance |
| `MinimalCycleRigidity` | 5 | Minimal-Girth Cycle Rigidity for Spanning Edge Subgraphs |
| `OrderedGirthRamsey` | 62 | Ordered Girth Ramsey Theory and Forests of Copies |
| `RamseyArrows` | 60 | Vertex and Edge Ramsey Arrows, Chromatic Bounds, and Multicolor Graph Ramsey Numbers |
| `SubgraphGirthConjecture` | 26 | The Erdős–Hajnal High-Chromatic High-Girth Subgraph Conjecture |

### Bernoulli Subset Weights, Edge-Sampled Graphs, and Quantitative Short-Cycle Alteration

`PaperLib.Combinatorics.GirthRamseyTheory.BernoulliGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/BernoulliGraph.lean) · 20 public theorems · 4 definitions · 721 lines

This module develops independent Bernoulli subset weights on finite sets, edge-sampled simple graphs, exact expectations and first-moment bounds for short-cycle embeddings and fixed-size independent sets in Erdős–Rényi edge-sampled graphs, and Erdős's quantitative probabilistic alteration witness producing finite graphs with bounded independence number whose short cycles admit a small vertex transversal:

1. **Bernoulli subset weights (`Finset.bernoulliWeight`)**: normalization on `F.powerset`, inclusion and disjointness marginal sums `p ^ #B` and `(1 - p) ^ #B` for `B ⊆ F`, discrete first-moment strict realization, and nontrivial separation witnesses on `Fin 2`.
2. **Edge-sampled simple graphs (`SimpleGraph.edgeSampleGraph`)**: exact expectation identities and upper bounds for short-cycle copies (`SimpleGraph.sum_bernoulliWeight_shortCycleCopies_eq`, `SimpleGraph.sum_bernoulliWeight_shortCycleCopies_le`) and `a`-independent sets (`SimpleGraph.sum_bernoulliWeight_indepSets_eq`, `SimpleGraph.sum_bernoulliWeight_indepSets_le`) on `(⊤ : SimpleGraph (Fin n)).edgeFinset`.
3. **Quantitative short-cycle alteration**: `SimpleGraph.sum_bernoulliWeight_quantitative_alteration_lt_one` establishes the combined first-moment bound `< 1` at Erdős's explicit parameters, and `SimpleGraph.exists_shortCycle_transversal_and_indepSetFree` deduces the existence of `1 ≤ n`, `2 ≤ a`, `G : SimpleGraph (Fin n)`, and a short-cycle vertex transversal `U : Finset (Fin n)` with `2 * #U < n`, `2 * k * (a - 1) ≤ n`, and `G.IndepSetFree a`.

**Main declarations**

- `Finset.bernoulliWeight`, `Finset.bernoulliWeight_def`, `Finset.bernoulliWeight_empty_right`, `Finset.bernoulliWeight_self`, `Finset.bernoulliWeight_nonneg`, `Finset.sum_bernoulliWeight_powerset`, `Finset.sum_bernoulliWeight_filter_subset`, `Finset.sum_bernoulliWeight_filter_disjoint`, `Finset.exists_mem_powerset_lt_of_sum_bernoulliWeight_lt`, `Finset.exists_nontrivial_bernoulliWeight_pos_and_ne`, `Finset.exists_nontrivial_bernoulliWeight_eq_zero`: Bernoulli subset weights, marginals, first-moment realization, and nontrivial separation witnesses on `Fin 2`.
- `SimpleGraph.edgeSampleGraph`, `SimpleGraph.edgeSampleGraph_def`, `SimpleGraph.edgeSampleGraph_adj`, `SimpleGraph.instDecidableRelEdgeSampleGraphAdj`, `SimpleGraph.exists_nontrivial_edgeSampleGraph_adj_and_not_adj`, `SimpleGraph.card_image_map_edgeFinset_cycleGraph`, `SimpleGraph.sum_bernoulliWeight_shortCycleCopies_eq`, `SimpleGraph.sum_bernoulliWeight_shortCycleCopies_le`, `SimpleGraph.sum_bernoulliWeight_indepSets_eq`, `SimpleGraph.sum_bernoulliWeight_indepSets_le`: edge-sampled simple graphs, exact expectation identities, and expectation upper bounds.
- `SimpleGraph.sum_bernoulliWeight_quantitative_alteration_lt_one`, `SimpleGraph.exists_shortCycle_transversal_and_indepSetFree`: Erdős's quantitative combined first-moment bound and short-cycle transversal / independence-free graph witness.

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Erdős 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Cycle Graphs, Extended Girth, Transversal Alteration, and Forest Containment

`PaperLib.Combinatorics.GirthRamseyTheory.CycleGirth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/CycleGirth.lean) · 22 public theorems · 0 definitions · 475 lines

This module develops foundational cycle-girth characterizations, chromatic-independence bounds, short-cycle edge and vertex transversal alteration lemmas, and Szekeres–Wilf minimum-degree colorability and forest containment theorems for simple graphs.

**Main declarations**

- `SimpleGraph.not_isAcyclic_cycleGraph`, `SimpleGraph.isAcyclic_cycleGraph_iff`, `SimpleGraph.egirth_cycleGraph_of_le_two`, `SimpleGraph.egirth_cycleGraph_of_three_le`, `SimpleGraph.girth_cycleGraph_of_three_le`, `SimpleGraph.card_edgeFinset_cycleGraph`, `SimpleGraph.le_egirth_iff_forall_free_cycleGraph`, `SimpleGraph.cliqueFree_of_lt_egirth`: acyclicity, extended girth, girth, and edge count of `cycleGraph n`, together with short-cycle freeness and clique-freeness criteria from lower bounds on `egirth`.
- `SimpleGraph.not_isAcyclic_of_three_le_chromaticNumber`, `SimpleGraph.egirth_eq_coe_girth_of_not_isAcyclic`, `SimpleGraph.le_girth_of_le_egirth_of_three_le_chromaticNumber`, `SimpleGraph.Colorable.natCard_le_mul_indepNum`, `SimpleGraph.not_colorable_of_mul_indepNum_lt_natCard`, `SimpleGraph.IndepSetFree.indepNum_le`, `SimpleGraph.IndepSetFree.induce`: non-acyclicity of graphs with chromatic number at least `3`, comparison between `egirth` and `girth`, color-class upper bounds on vertex cardinality via `indepNum`, and `IndepSetFree` monotonicity and `indepNum` bounds.
- `SimpleGraph.le_egirth_deleteEdges_of_forall_isCycle`, `SimpleGraph.le_egirth_induce_compl_of_forall_isCycle`, `SimpleGraph.le_egirth_induce_compl_of_forall_copy_cycleGraph`: short-cycle alteration lower bounds on the extended girth of edge-deleted subgraphs `G.deleteEdges S` and vertex-deleted induced subgraphs `G.induce Uᶜ`.
- `SimpleGraph.colorable_of_forall_nonempty_exists_ncard_lt`, `SimpleGraph.exists_nonempty_forall_ncard_ge_of_not_colorable`, `SimpleGraph.IsAcyclic.isContained_of_forall_ncard_neighborSet_ge`, `SimpleGraph.IsAcyclic.isContained_of_not_colorable`: Szekeres–Wilf degeneracy colorability, dense induced-subgraph extraction for non-`d`-colorable graphs, greedy forest embedding into minimum-degree graphs, and forest containment in graphs of high chromatic number.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Szekeres & Wilf 1968](https://doi.org/10.1016/s0021-9800(68)80081-x), *An inequality for the chromatic number of a graph*; [Erdős 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Erdős's High-Girth High-Chromatic Theorem

`PaperLib.Combinatorics.GirthRamseyTheory.ErdosGirth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/ErdosGirth.lean) · 5 public theorems · 0 definitions · 143 lines

This module proves Erdős's 1959 theorem establishing the existence of finite simple graphs with arbitrarily large girth and simultaneously arbitrarily small independence ratio—hence arbitrarily large chromatic number—by combining quantitative Bernoulli random-graph short-cycle and independent-set expectation bounds with short-cycle vertex-transversal alteration:

1. **High extended girth and small independence ratio**: `SimpleGraph.exists_egirth_ge_and_mul_indepNum_lt` constructs, for every `g : ℕ` and every `k : ℕ` with `1 ≤ k`, a nonempty finite vertex set `Fin n` (`1 ≤ n`) and a simple graph `G : SimpleGraph (Fin n)` with `(g : ℕ∞) ≤ G.egirth` and `k * G.indepNum < n`.
2. **High extended girth, non-colorability, and chromatic number**: `SimpleGraph.exists_egirth_ge_and_not_colorable` and `SimpleGraph.exists_egirth_ge_and_chromaticNumber_ge` deduce the existence of finite simple graphs of extended girth at least `g` that are not `k`-colorable, respectively have chromatic number at least `k`, for all `g k : ℕ`.
3. **Non-acyclic finite girth and triangle-free high-chromatic corollaries**: `SimpleGraph.exists_not_isAcyclic_and_girth_ge_and_chromaticNumber_ge` upgrades the extended girth bound to a non-acyclic finite graph `G : SimpleGraph (Fin n)` with `g ≤ G.girth` and `(k : ℕ∞) ≤ G.chromaticNumber`, and `SimpleGraph.exists_cliqueFree_three_and_chromaticNumber_ge` specializes `g = 4` to obtain triangle-free finite simple graphs of arbitrarily large chromatic number.

**Main declarations**

- `SimpleGraph.exists_egirth_ge_and_mul_indepNum_lt`: existence of a nonempty finite simple graph `G : SimpleGraph (Fin n)` (`1 ≤ n`) with `(g : ℕ∞) ≤ G.egirth` and `k * G.indepNum < n` for `1 ≤ k`.
- `SimpleGraph.exists_egirth_ge_and_not_colorable`: existence of a nonempty finite simple graph `G : SimpleGraph (Fin n)` (`1 ≤ n`) with `(g : ℕ∞) ≤ G.egirth` and `¬ G.Colorable k`.
- `SimpleGraph.exists_egirth_ge_and_chromaticNumber_ge`: existence of a finite simple graph `G : SimpleGraph (Fin n)` with `(g : ℕ∞) ≤ G.egirth` and `(k : ℕ∞) ≤ G.chromaticNumber`.
- `SimpleGraph.exists_not_isAcyclic_and_girth_ge_and_chromaticNumber_ge`: existence of a non-acyclic finite simple graph `G : SimpleGraph (Fin n)` with `g ≤ G.girth` and `(k : ℕ∞) ≤ G.chromaticNumber`.
- `SimpleGraph.exists_cliqueFree_three_and_chromaticNumber_ge`: existence of a triangle-free finite simple graph `G : SimpleGraph (Fin n)` with `(k : ℕ∞) ≤ G.chromaticNumber`.

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Erdős 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Erdős's Quantitative Power-Law High-Girth Independence Bound

`PaperLib.Combinatorics.GirthRamseyTheory.ErdosGirthPower` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/ErdosGirthPower.lean) · 9 public theorems · 2 definitions · 508 lines

This module strengthens Erdős's 1959 high-girth probabilistic alteration theorem to a quantitative power-law upper bound on the independence number: for every girth threshold `g : ℕ`, there exists an explicit exponent `ε > 0` (`ε = 1 / (8 * max g 3)`) such that arbitrarily large finite simple graphs `G : SimpleGraph (Fin n)` simultaneously satisfy `(g : ℕ∞) ≤ G.egirth` and `(G.indepNum : ℝ) ≤ (n : ℝ) ^ (1 - ε)`. The proof uses a logarithm-free integer-power parameter choice on Bernoulli edge-sampled random graphs (`Finset.bernoulliWeight`, `SimpleGraph.edgeSampleGraph`) combined with short-cycle vertex-transversal alteration.

**Main declarations**

- `SimpleGraph.exists_egirth_ge_and_indepNum_le_rpow`: for every `g : ℕ`, there exists `ε > 0` such that for all `N₀ : ℕ`, there exist `n ≥ N₀` and `G : SimpleGraph (Fin n)` with `(g : ℕ∞) ≤ G.egirth` and `(G.indepNum : ℝ) ≤ (n : ℝ) ^ (1 - ε)`.
- `SimpleGraph.exists_isInducedSubgraphFree_and_cliqueFree_and_indepNum_le_rpow`: for any non-acyclic graph `H` and any `k ≥ 2`, there exists `ε > 0` yielding arbitrarily large finite induced-`H`-free, `(k + 1)`-clique-free graphs with `(G.indepNum : ℝ) ≤ (n : ℝ) ^ (1 - ε)`.
- `SimpleGraph.exists_forall_isInducedSubgraphFree_and_cliqueFree_and_indepNum_le_rpow`: finite family extension excluding simultaneously a finite family `H i` of non-acyclic graphs and `(k + 1)`-cliques (`2 ≤ k`) while achieving `(G.indepNum : ℝ) ≤ (n : ℝ) ^ (1 - ε)`.
- `SimpleGraph.not_forall_indepNum_ge_rpow_of_not_isAcyclic`: refutation of uniform `n ^ (1 - ε)` independence-number lower bounds for induced-`H`-free, `(k + 1)`-clique-free graphs whenever `H` is non-acyclic and `2 ≤ k`.
- `SimpleGraph.exists_isInducedSubgraphFree_cycleGraph_three_indepNum_le_rpow`, `SimpleGraph.exists_isInducedSubgraphFree_cycleGraph_four_indepNum_le_rpow`, `SimpleGraph.not_forall_indepNum_ge_rpow_cycleGraph_three`, `SimpleGraph.not_forall_indepNum_ge_rpow_cycleGraph_four`, `SimpleGraph.exists_nontrivial_power_girth_cycleGraph_witnesses`: concrete `[Nontrivial]` witnesses on `cycleGraph 3` and `cycleGraph 4`.

**Sources**: [Alon & Spencer 2000](https://doi.org/10.1002/0471722154), *The Probabilistic Method*; [Erdős 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Chromatic Forest Arrowing and Chvátal's Tree–Clique Ramsey Theorem

`PaperLib.Combinatorics.GirthRamseyTheory.ForestRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/ForestRamsey.lean) · 11 public theorems · 0 definitions · 359 lines

This module establishes chromatic-number sufficiency criteria for vertex-Ramsey and edge-Ramsey arrowing of finite families of nonempty finite forests, derives the resulting multicolor product upper bound for forest edge-Ramsey numbers, proves Chvátal's exact formula for tree–clique Ramsey numbers together with its path–clique specialization, and formalizes the disconnected-matching counterexample showing that connectivity is indispensable for Chvátal's lower bound.

**Main declarations**

- `SimpleGraph.isVertexRamsey_of_forall_isAcyclic_of_not_colorable_sum`, `SimpleGraph.isEdgeRamsey_of_forall_isAcyclic_of_not_colorable_prod`: chromatic sum and product sufficiency criteria forcing vertex-Ramsey and edge-Ramsey arrowing of finite families of nonempty finite acyclic graphs.
- `SimpleGraph.edgeRamseyNumber_le_prod_sub_one_add_one`: multicolor product upper bound `edgeRamseyNumber H ≤ 1 + ∏ i, (Nat.card (W i) - 1)` for finite families of nonempty finite forests.
- `SimpleGraph.IsAcyclic.edgeRamseyNumber₂_completeGraph_le`, `SimpleGraph.Connected.le_edgeRamseyNumber₂_completeGraph`, `SimpleGraph.IsTree.edgeRamseyNumber₂_completeGraph`, `SimpleGraph.edgeRamseyNumber₂_pathGraph_completeGraph`: forest–clique upper bound, connected–clique block-coloring lower bound, Chvátal's exact tree–clique Ramsey theorem `R(T, K_m) = (|W| - 1)(m - 1) + 1`, and the path–clique formula `R(P_{t+1}, K_m) = t(m - 1) + 1`.
- `SimpleGraph.isAcyclic_sum_iff`, `SimpleGraph.edgeRamseyNumber₂_sum_completeGraph_fin_two_fin_three`, `SimpleGraph.edgeRamseyNumber₂_sum_completeGraph_fin_two_lt`, `SimpleGraph.exists_isAcyclic_not_connected_edgeRamseyNumber₂_lt`: acyclicity of disjoint graph sums and exact evaluation `R(K₂ ⊕g K₂, K₃) = 5 < 7`, witnessing the necessity of connectivity in Chvátal's lower bound.

**Sources**: [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*; [Chvátal 1977](https://doi.org/10.1002/jgt.3190010118), *Tree-complete graph Ramsey numbers*; [Szekeres & Wilf 1968](https://doi.org/10.1016/s0021-9800(68)80081-x), *An inequality for the chromatic number of a graph*


### Arbitrary-Girth Vertex-Ramsey and Edge-Ramsey Dichotomies

`PaperLib.Combinatorics.GirthRamseyTheory.GirthRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/GirthRamsey.lean) · 11 public theorems · 2 definitions · 241 lines

This module combines constant-labeling extended-girth obstructions for Ramsey arrows, Erdős's 1959 high-girth high-chromatic theorem, and chromatic sum and product sufficiency criteria for forest arrowing to prove exact arbitrary-girth dichotomies for vertex-Ramsey and edge-Ramsey relations on finite simple graphs.

**Main declarations**

- `SimpleGraph.exists_not_isAcyclic_and_girth_ge_and_isVertexRamsey`, `SimpleGraph.forall_exists_egirth_ge_isVertexRamsey_iff`, `SimpleGraph.forall_exists_not_isAcyclic_girth_ge_isVertexRamsey_iff`: arbitrary-girth vertex-Ramsey dichotomy.
- `SimpleGraph.exists_not_isAcyclic_and_girth_ge_and_isEdgeRamsey`, `SimpleGraph.forall_exists_egirth_ge_isEdgeRamsey_iff`, `SimpleGraph.forall_exists_not_isAcyclic_girth_ge_isEdgeRamsey_iff`, `SimpleGraph.forall_exists_egirth_ge_isEdgeRamsey₂_iff`, `SimpleGraph.forall_exists_not_isAcyclic_girth_ge_isEdgeRamsey₂_iff`: multicolor and two-color arbitrary-girth edge-Ramsey dichotomies.
- `SimpleGraph.exists_nontrivial_egirth_ge_isEdgeRamsey₂_separation`: nontrivial separation witness.

**Sources**: [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*; [Erdős 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*; [Nešetřil & Rödl 1979](https://doi.org/10.1016/0095-8956(79)90084-4), *A short proof of the existence of highly chromatic hypergraphs without short cycles*; [Chvátal 1977](https://doi.org/10.1002/jgt.3190010118), *Tree-complete graph Ramsey numbers*


### Induced Vertex-Ramsey Arrows, Complement Duality, and Disjoint-Union Invariance

`PaperLib.Combinatorics.GirthRamseyTheory.InducedVertexRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/InducedVertexRamsey.lean) · 34 public theorems · 2 definitions · 562 lines

This module develops the induced vertex-Ramsey arrow relation `SimpleGraph.IsInducedVertexRamsey` on `SimpleGraph`, requiring monochromatic induced target embeddings (`H i ↪g G`) rather than not-necessarily-induced copies (`Copy (H i) G`). We establish its induced color-class characterization (`⊴`), functoriality under induced containment and graph isomorphism, implication to `SimpleGraph.IsVertexRamsey` and extended-girth obstruction, exact De Morgan duality under graph complementation (`SimpleGraph.Embedding.complEquiv`), collapse to `SimpleGraph.IsVertexRamsey` on complete target graphs (`⊤`), single-component factorization and invariance under indexed and binary disjoint unions when all target graphs are connected, and concrete separation and sharpness witnesses on `Fin 3`, `Fin 5`, and the `6`-vertex wheel `K₁ ∨ C₅`.

**Main declarations**

- `SimpleGraph.IsInducedVertexRamsey`, `SimpleGraph.isInducedVertexRamsey_def`, `SimpleGraph.isInducedVertexRamsey_iff`, `SimpleGraph.isInducedVertexRamsey_iff_exists_isIndContained_induce`: induced vertex-Ramsey arrow predicate and induced color-class characterization.
- `SimpleGraph.IsIndContained.isInducedVertexRamsey`, `SimpleGraph.IsInducedVertexRamsey.mono_target`, `SimpleGraph.Iso.isInducedVertexRamsey_iff`, `SimpleGraph.isInducedVertexRamsey_iff_of_target_iso`, `SimpleGraph.IsInducedVertexRamsey.isVertexRamsey`, `SimpleGraph.IsInducedVertexRamsey.egirth_le`: host/target monotonicity under `⊴`, isomorphism invariance, implication to `IsVertexRamsey`, and extended-girth obstruction.
- `SimpleGraph.IsInducedVertexRamsey.compl`, `SimpleGraph.isInducedVertexRamsey_compl_iff`, `SimpleGraph.isInducedVertexRamsey_completeGraph_iff`, `SimpleGraph.isInducedVertexRamsey_bot_iff_compl`, `SimpleGraph.isInducedVertexRamsey_completeGraph_fin_two_iff_not_colorable`, `SimpleGraph.isInducedVertexRamsey_completeGraph_fin_two_iff_le_chromaticNumber`: complement duality, complete-target and edgeless-target specializations, and chromatic-number characterizations.
- `SimpleGraph.Embedding.disjointUnionMk`, `SimpleGraph.Embedding.disjointUnionMk_apply`, `SimpleGraph.Hom.fst_eq_of_walk_disjointUnion`, `SimpleGraph.Connected.exists_disjointUnionMk_comp_eq`, `SimpleGraph.Connected.isIndContained_disjointUnion_iff`, `SimpleGraph.isInducedVertexRamsey_disjointUnion_iff_exists_of_connected`, `SimpleGraph.isInducedVertexRamsey_disjointUnion_iff_of_connected`, `SimpleGraph.isInducedVertexRamsey_sum_iff_of_connected`: canonical fiber embeddings into `disjointUnion` and connected-target disjoint-union invariance.
- `SimpleGraph.not_isInducedVertexRamsey_top_of_ne_top`, `SimpleGraph.isVertexRamsey_top_fin_five_pathGraph_three`, `SimpleGraph.not_isInducedVertexRamsey_top_fin_five_pathGraph_three`, `SimpleGraph.isInducedVertexRamsey_wheel_five_pathGraph_three`, `SimpleGraph.exists_nontrivial_isInducedVertexRamsey_separation`, `SimpleGraph.exists_nontrivial_isVertexRamsey_not_isInducedVertexRamsey`, `SimpleGraph.exists_not_connected_disjointUnion_isInducedVertexRamsey_separation`: complete-host obstruction, separation between `IsVertexRamsey` and `IsInducedVertexRamsey`, positive wheel witness for `(P₃, P₃)`, and sharpness of target connectivity.

**Sources**: [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*; [Nešetřil & Rödl 1976](https://doi.org/10.1016/0095-8956(76)90015-0), *The Ramsey property for graphs with forbidden complete subgraphs*; [Erdős & Hajnal 1966](https://doi.org/10.1007/bf02020444), *On chromatic number of graphs and set-systems*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Minimal-Girth Cycle Rigidity for Spanning Edge Subgraphs

`PaperLib.Combinatorics.GirthRamseyTheory.MinimalCycleRigidity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/MinimalCycleRigidity.lean) · 5 public theorems · 1 definitions · 452 lines

Given a finite simple graph `H` with extended girth `(k : ℕ∞) ≤ H.egirth` (`3 ≤ k`), this module characterizes the spanning edge subgraphs `H[E] := SimpleGraph.fromEdgeSet (E : Set (Sym2 V))` (`E ⊆ H.edgeFinset`) having at most `k` non-isolated vertices:

1. Any `E ⊆ H.edgeFinset` with `E.card < k` defines an acyclic spanning subgraph `H[E]`.
2. Any non-acyclic `E ⊆ H.edgeFinset` whose non-isolated support `supp(H[E])` has size at most `k` satisfies `E.card = k`, equals the edge set `γ.edges` of an unoriented simple cycle `γ ∈ H.cyclesOfLength k`, and satisfies `H[E][supp(H[E])] ≃g cycleGraph k`.
3. Consequently, the finset `H.nonAcyclicEdgeSubsets k` of non-acyclic `E ⊆ H.edgeFinset` with `(H[E]).support.ncard ≤ k` coincides with `(H.cyclesOfLength k).image SimpleCycle.edges`.

**Main declarations**

- `SimpleGraph.isAcyclic_fromEdgeSet_of_lt_egirth`
- `SimpleGraph.iso_cycleGraph_of_card_support_le_egirth`
- `SimpleGraph.nonAcyclicEdgeSubsets`, `SimpleGraph.nonAcyclicEdgeSubsets_def`, `SimpleGraph.mem_nonAcyclicEdgeSubsets`, `SimpleGraph.nonAcyclicEdgeSubsets_eq_image_cyclesOfLength`

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Erdős 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*


### Ordered Girth Ramsey Theory and Forests of Copies

`PaperLib.Combinatorics.GirthRamseyTheory.OrderedGirthRamsey` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/OrderedGirthRamsey.lean) · 62 public theorems · 22 definitions · 977 lines

This module develops the framework for ordered induced graph embeddings, forests of copies, and edge-Ramsey systems on `SimpleGraph`, establishes base cases and hypothesis-sharpness witnesses (including the 10-vertex non-heredity counterexample of five triangles inside a forest of eight triangles) in standard Lean axioms, formalizes the Reiher–Rödl **Ordered Girth Ramsey Property** `SimpleGraph.OrderedGirthRamsey` as a canonical `Prop` predicate, and proves its edge-covered and arbitrary-finite-linear-order consequences under standard Lean axioms.

**Main declarations**

- **Ordered induced embeddings and copies**: `SimpleGraph.OrderedEmbedding`, `OrderedEmbedding.{toOrderedCopy,mk',ofStrictMono,id,comp,induce,mapOrderIso,mapOrderIsoSymm}`, `OrderedEmbedding.{toSubgraph,toSubgraph_isInduced,isoToSubgraphCoe,eq_of_range_eq}`, `OrderedEmbedding.toSubgraph_injective`, `SimpleGraph.IsOrderedInducedCopy`, `SimpleGraph.orderedInducedCopies`, `SimpleGraph.isOrderedInducedCopy_iff_exists_orderedEmbedding`, `SimpleGraph.orderedInducedCopies_comap_orderIso`.
- **Forests of copies**: `SimpleGraph.IsForestOfCopiesOrdering`, `SimpleGraph.IsForestOfCopies`, `IsForestOfCopies.finite`, `SimpleGraph.isForestOfCopies_empty`, `SimpleGraph.isForestOfCopies_singleton`, `SimpleGraph.isForestOfCopies_pair_of_subsingleton_inter`, `SimpleGraph.isForestOfCopies_pair_of_shared_edge`, `IsForestOfCopies.comap_ofLE`, `IsForestOfCopies.map_ofLE`.
- **Edge-Ramsey systems of subgraphs**: `SimpleGraph.IsSystemEdgeRamsey`, `IsSystemEdgeRamsey.mono`, `IsSystemEdgeRamsey.nonempty`, `IsSystemEdgeRamsey.egirth_le`, `SimpleGraph.egirth_le_of_isSystemEdgeRamsey`.
- **Base cases and sharpness witnesses (standard Lean axioms)**: `SimpleGraph.exists_ordered_girth_ramsey_one_color`, `SimpleGraph.exists_ordered_girth_ramsey_bot`, `SimpleGraph.not_isSystemEdgeRamsey_zero_of_eq_bot`, `SimpleGraph.not_exists_ordered_girth_ramsey_edgeCovered_zero`, `SimpleGraph.exists_subset_not_isForestOfCopies_of_isForestOfCopies`.
- **Ordered Girth Ramsey Property and corollaries**: `SimpleGraph.OrderedGirthRamsey`, `SimpleGraph.orderedGirthRamsey_def`, `SimpleGraph.orderedGirthRamsey_iff`, `SimpleGraph.OrderedGirthRamsey.edgeCovered`, `SimpleGraph.OrderedGirthRamsey.of_finite`.

**Sources**: [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*; [Nešetřil & Rödl 1979](https://doi.org/10.1016/0095-8956(79)90084-4), *A short proof of the existence of highly chromatic hypergraphs without short cycles*; [Nešetřil & Rödl 1976](https://doi.org/10.1016/0095-8956(76)90015-0), *The Ramsey property for graphs with forbidden complete subgraphs*; [Erdős 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*


### Vertex and Edge Ramsey Arrows, Chromatic Bounds, and Multicolor Graph Ramsey Numbers

`PaperLib.Combinatorics.GirthRamseyTheory.RamseyArrows` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/RamseyArrows.lean) · 60 public theorems · 5 definitions · 822 lines

Flags: 2 formalization caveats

This module develops vertex-Ramsey and edge-Ramsey arrow relations on `SimpleGraph`, their functoriality under graph containment (`⊑`) and graph isomorphism (`≃g`), chromatic-number specializations, extended-girth obstructions (`SimpleGraph.egirth`), chromatic sum and product inequalities under vertex partitions and edge labelings, the Erdős–Szekeres binomial upper bound for cliques and independent sets, and the finiteness and threshold characterization of two-color and multicolor graph Ramsey numbers.

**Main declarations**

- `SimpleGraph.IsVertexRamsey`, `SimpleGraph.IsEdgeRamsey`, `SimpleGraph.IsEdgeRamsey₂`: vertex-Ramsey, multicolor edge-Ramsey, and two-color edge-Ramsey arrow predicates.
- `SimpleGraph.edgeRamseyNumber`, `SimpleGraph.edgeRamseyNumber₂`: multicolor and two-color graph Ramsey numbers realized as `sInf` over complete graphs `⊤ : SimpleGraph (Fin N)`.
- `SimpleGraph.Copy.isContained_labelGraph_pullback`, `SimpleGraph.EdgeLabeling.labelGraph_compRight_of_injective`, `SimpleGraph.TopEdgeLabeling.labelGraph_one_eq_compl`: monochromatic color-class pullback containment, injective palette relabeling invariance, and two-color complement identity.
- `SimpleGraph.isVertexRamsey_completeGraph_fin_two_iff_not_colorable`, `SimpleGraph.isVertexRamsey_completeGraph_fin_two_iff_le_chromaticNumber`: equivalence between vertex-Ramsey arrows for `K₂` and non-colorability or lower bounds on `chromaticNumber`.
- `SimpleGraph.IsVertexRamsey.egirth_le`, `SimpleGraph.IsEdgeRamsey.egirth_le`: extended-girth monochromatic forcing obstructions.
- `SimpleGraph.colorable_sum_of_forall_induce_colorable`, `SimpleGraph.colorable_prod_of_edgeLabeling`: subadditivity and submultiplicativity of colorability across induced vertex partitions and edge labelings.
- `SimpleGraph.isVertexRamsey_top_of_sum_lt`, `SimpleGraph.exists_isNClique_or_isNIndepSet`, `SimpleGraph.exists_top_isEdgeRamsey₂`, `SimpleGraph.exists_top_isEdgeRamsey`: vertex pigeonhole threshold, Erdős–Szekeres binomial theorem, and two-color and multicolor graph Ramsey theorems.
- `SimpleGraph.edgeRamseyNumber_le_iff`, `SimpleGraph.edgeRamseyNumber₂_le_iff`, `SimpleGraph.edgeRamseyNumber₂_completeGraph_le_choose`: threshold equivalences and Erdős–Szekeres binomial bound for graph Ramsey numbers.

**Sources**: [Graham, Rothschild & Spencer 1990](https://openalex.org/W2798428635), *Ramsey Theory*; [Erdős & Szekeres 2009](https://doi.org/10.1007/978-0-8176-4842-8_3), *A Combinatorial Problem in Geometry*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Erdős 1959](https://doi.org/10.4153/cjm-1959-003-9), *Graph Theory and Probability*


### The Erdős–Hajnal High-Chromatic High-Girth Subgraph Conjecture

`PaperLib.Combinatorics.GirthRamseyTheory.SubgraphGirthConjecture` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GirthRamseyTheory/SubgraphGirthConjecture.lean) · 26 public theorems · 2 definitions · 496 lines

Flags: states conjecture(s)

This module formulates the single-girth subgraph chromatic threshold property and the canonical open **Erdős–Hajnal high-chromatic high-girth subgraph conjecture** (Erdős, 1969), and proves in standard Lean axioms its foundational equivalences, universe-polymorphic transfer theorems, pointwise-least threshold existence and lower bounds, downward monotonicity in target girth, and unconditional low-girth (`g ≤ 3`) and low-chromatic (`k ≤ 2`) base cases:

1. **Subgraph girth–chromatic property and Erdős–Hajnal conjecture**: `SimpleGraph.HasSubgraphGirthChromaticProperty` states at a fixed target girth `g : ℕ` (over `Type 0` finite vertex types so the predicate stays universe-monomorphic) that every chromatic demand `k : ℕ` admits a threshold `N : ℕ` forcing a subgraph `H : G.Subgraph` with `(k : ℕ∞) ≤ H.coe.chromaticNumber` and `(g : ℕ∞) ≤ H.coe.egirth` in every finite simple graph `G` with `(N : ℕ∞) ≤ G.chromaticNumber`. `SimpleGraph.ErdosHajnalSubgraphGirthConjecture` asserts `HasSubgraphGirthChromaticProperty g` for all `4 ≤ g`.
2. **Spanning-subgraph, finite-girth, and universe-polymorphic equivalences**: `SimpleGraph.Subgraph.egirth_spanningCoe` proves `H.spanningCoe.egirth = H.coe.egirth`, yielding the exact single-graph and threshold equivalences with spanning subgraphs `H ≤ G` (`SimpleGraph.exists_subgraph_chromaticNumber_ge_and_egirth_ge_iff_le`, `SimpleGraph.hasSubgraphGirthChromaticProperty_iff_spanning`), non-acyclic `ℕ`-girth subgraphs (`SimpleGraph.hasSubgraphGirthChromaticProperty_iff_not_isAcyclic_girth`), canonical `Fin n` hosts (`SimpleGraph.hasSubgraphGirthChromaticProperty_iff_fin`), and arbitrary universes `Type u` (`SimpleGraph.HasSubgraphGirthChromaticProperty.forall_fintype`, `SimpleGraph.hasSubgraphGirthChromaticProperty_iff_forall_fintype`).
3. **Pointwise-least threshold function, lower bounds, and non-vacuity**: `SimpleGraph.HasSubgraphGirthChromaticProperty.exists_least_threshold` and `SimpleGraph.hasSubgraphGirthChromaticProperty_iff_exists_least_threshold` characterize the property via a pointwise-smallest threshold `f : ℕ → ℕ` satisfying `k ≤ f k` for all `k` (and `k + 1 ≤ N` whenever `4 ≤ g` and `3 ≤ k` via `SimpleGraph.add_one_le_threshold_of_four_le_of_three_le`), while `SimpleGraph.exists_chromaticNumber_ge_and_subgraph_chromaticNumber_ge_egirth_ge` uses Erdős's 1959 high-girth high-chromatic theorem to witness joint non-vacuity at all `(g, k, N)`.
4. **Antitonicity, unconditional base cases, and conditional corollaries**: `SimpleGraph.HasSubgraphGirthChromaticProperty.anti` proves downward monotonicity in `g`, `SimpleGraph.hasSubgraphGirthChromaticProperty_of_le_three` proves `g ≤ 3` unconditionally (so `SimpleGraph.erdosHajnalSubgraphGirthConjecture_iff_forall` equates `4 ≤ g` with all `g : ℕ`), and `SimpleGraph.exists_subgraph_chromaticNumber_ge_and_egirth_ge_of_le_two` handles `k ≤ 2` unconditionally at arbitrary target girth `g`.

**Main declarations**

- `SimpleGraph.HasSubgraphGirthChromaticProperty`: single-girth subgraph girth–chromatic threshold predicate `ℕ → Prop`.
- `SimpleGraph.ErdosHajnalSubgraphGirthConjecture`: canonical open conjecture `Prop` asserting `HasSubgraphGirthChromaticProperty g` for every `g ≥ 4` (Erdős–Hajnal, 1969).
- `SimpleGraph.Subgraph.egirth_spanningCoe`: extended-girth invariance between `H.spanningCoe` and `H.coe`.
- `SimpleGraph.hasSubgraphGirthChromaticProperty_iff_spanning`: spanning-subgraph (`H ≤ G`) reformulation of `HasSubgraphGirthChromaticProperty`.
- `SimpleGraph.hasSubgraphGirthChromaticProperty_iff_not_isAcyclic_girth`: non-acyclic `ℕ`-girth reformulation of `HasSubgraphGirthChromaticProperty`.
- `SimpleGraph.HasSubgraphGirthChromaticProperty.forall_fintype`, `SimpleGraph.hasSubgraphGirthChromaticProperty_iff_forall_fintype`: universe-polymorphic transfer to `Fintype` vertex types in `Type u`.
- `SimpleGraph.HasSubgraphGirthChromaticProperty.exists_least_threshold`, `SimpleGraph.hasSubgraphGirthChromaticProperty_iff_exists_least_threshold`: existence and equivalence of the pointwise-least chromatic threshold function `f : ℕ → ℕ` with `k ≤ f k`.
- `SimpleGraph.add_one_le_threshold_of_four_le_of_three_le`: strict lower bound `k + 1 ≤ N` on any valid threshold when `4 ≤ g` and `3 ≤ k`.
- `SimpleGraph.HasSubgraphGirthChromaticProperty.anti`: downward monotonicity in target girth `g`.
- `SimpleGraph.hasSubgraphGirthChromaticProperty_of_le_three`, `SimpleGraph.least_threshold_eq_self_of_le_three`: unconditional validity for `g ≤ 3` and exact identity `f k = k` for any pointwise-least threshold function.
- `SimpleGraph.exists_subgraph_chromaticNumber_ge_and_egirth_ge_of_le_two`: unconditional acyclic subgraph witnesses for `k ≤ 2` and arbitrary `g`.
- `SimpleGraph.erdosHajnalSubgraphGirthConjecture_iff_forall`, `SimpleGraph.ErdosHajnalSubgraphGirthConjecture.forall_fintype`: full-`ℕ` equivalence and universe-polymorphic elimination interface for `ErdosHajnalSubgraphGirthConjecture`.

**Literature-linked results**

- *conjecture, exact match* — Open Erdős-Hajnal conjecture asserting that for every girth g >= 4 and chromatic demand k, sufficiently high chromatic number forces a subgraph of girth at least g and chromatic number at least k. (1 declaration; Erdős & Hajnal 1966; Rödl 1977)

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Erdős & Hajnal 1966](https://doi.org/10.1007/bf02020444), *On chromatic number of graphs and set-systems*; [Rödl 1977](https://doi.org/10.1090/s0002-9939-1977-0469806-4), *On the Chromatic Number of Subgraphs of a Given Graph*


