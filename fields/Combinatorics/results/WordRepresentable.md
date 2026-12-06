# Word Representable

Area `PaperLib.Combinatorics.WordRepresentable` of DeepMind's PaperLib: 9 modules, 299 public theorems, 40 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 95 | Word-Representable Graphs and Permutation Representations |
| `Characterization` | 11 | Semi-Transitive Orientation Characterization of Word-Representable Graphs |
| `CircleGraph` | 15 | Circle Graphs and 2-Uniform Word Representations |
| `Comparability` | 35 | Comparability Graphs, Order Dimension, Hasse Diagrams, and Crown Graphs |
| `CyclicOrder` | 24 | Cyclic Interval Triple Orderings and Clique Block Structure |
| `Neighborhood` | 27 | Neighborhood Comparability, Representation Number API, and 2-Uniform Constructions |
| `Orientation` | 50 | Semi-Transitive Orientations, 4-Cycle Rigidity, and Grid Line Graphs |
| `Pullback` | 19 | Homomorphism Pullbacks, Cycle Forcing, and Source Shifting for Semi-Transitive Orientations |
| `Uniformization` | 23 | Uniformization, Cyclic-Shift Invariance, and Hereditary Closure of Word Representations |

### Word-Representable Graphs and Permutation Representations

`PaperLib.Combinatorics.WordRepresentable.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/Basic.lean) · 95 public theorems · 13 definitions · 1,295 lines

Flags: 2 formalization caveats

Foundational theory of word-representable simple graphs, $k$-uniform word representations, permutation representations, the representation number $\mathcal{R}(G)$, and the permutation representation number $\mathcal{R}^p(G)$ on arbitrary (finite or infinite) `SimpleGraph` carriers.

**Main declarations**

- **Subword filtering and alternation**: `List.FilterAB`, `List.filterAB_iff_eq_filter`, `List.FilterAB.unique`, `List.AlternatesIn`, `List.alternatesIn_iff_filter`, `List.AlternatesIn.symm`, `List.alternatesIn_comm`, `List.AlternatesIn.map_of_injective`, `List.instDecidableAlternatesIn`.
- **Uniform and permutation words**: `List.IsKUniform`, `List.isKUniform_iff_count`, `List.IsPermWord`, `List.isPermWord_iff`, `List.IsPermWord.isKUniform_one`, `List.IsPermWord.perm_toList`, `List.IsPermWord.sublist_or_sublist_rev`, `List.IsPermWord.not_sublist_rev_of_sublist`, `List.alternatesIn_flatten_iff`, `List.alternatesIn_flatten_ofFn_iff`.
- **Graph word-representability and invariants**: `SimpleGraph.WordRepresents`, `SimpleGraph.IsKWordRepresentable`, `SimpleGraph.IsWordRepresentable`, `SimpleGraph.IsPermKRepresentable`, `SimpleGraph.IsPermRepresentable`, `SimpleGraph.repNumENat`, `SimpleGraph.repNum`, `SimpleGraph.permRepNumENat`, `SimpleGraph.permRepNum`.
- **Monotonicity, complete graphs, isomorphism invariance, and benchmarks**: `SimpleGraph.IsKWordRepresentable.mono`, `SimpleGraph.IsPermKRepresentable.mono`, `SimpleGraph.IsPermKRepresentable.isKWordRepresentable`, `SimpleGraph.IsPermRepresentable.isWordRepresentable`, `SimpleGraph.repNumENat_le_permRepNumENat`, `SimpleGraph.IsPermRepresentable.repNum_le_permRepNum`, `SimpleGraph.isPermKRepresentable_top_one`, `SimpleGraph.permRepNum_top`, `SimpleGraph.repNum_top`, `SimpleGraph.isPermKRepresentable_one_iff_eq_top`, `SimpleGraph.Iso.wordRepresents_iff`, `SimpleGraph.Iso.isKWordRepresentable_iff`, `SimpleGraph.Iso.isPermKRepresentable_iff`, `SimpleGraph.Iso.repNumENat_eq`, `SimpleGraph.Iso.permRepNumENat_eq`, `SimpleGraph.Iso.repNum_eq`, `SimpleGraph.Iso.permRepNum_eq`, `SimpleGraph.permRepNum_bot_fin_two`, `SimpleGraph.permRepNum_top_fin_three`.

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Semi-Transitive Orientation Characterization of Word-Representable Graphs

`PaperLib.Combinatorics.WordRepresentable.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/Characterization.lean) · 11 public theorems · 5 definitions · 1,394 lines

This module proves the Halldórsson–Kitaev–Pyatkin characterization theorem identifying finite word-representable graphs with finite semi-transitively orientable graphs, together with the first-occurrence semi-transitive orientation associated to a `k`-uniform word representation and concrete consequences for line graphs of complete bipartite graphs and cycles:

1. **First-occurrence orientation (`Digraph.firstOccurrenceOrientation`)**: orienting `u → v` whenever `G.Adj u v` and `w.idxOf u < w.idxOf v` yields an acyclic orientation of `G` whenever `G.WordRepresents w`, and a semi-transitive orientation whenever `w` is `k`-uniform with `1 ≤ k` (`SimpleGraph.WordRepresents.isSemiTransitiveOrientationOf_firstOccurrenceOrientation`).
2. **Characterization theorem (`SimpleGraph.isWordRepresentable_iff_semiTransitivelyOrientable`)**: for every finite simple graph `G`, `G.IsWordRepresentable ↔ G.SemiTransitivelyOrientable`.
- Forward (`IsWordRepresentable → SemiTransitivelyOrientable`): from `exists_isKUniform_wordRepresents` and the first-occurrence orientation.
- Backward (`SemiTransitivelyOrientable → IsWordRepresentable`): from a semi-transitive orientation `D`, every non-edge `{u, v}` is separated by a `2`-uniform word preserving all `D`-arcs in `a b a b` order—via two topological sorts of `D` when `u, v` are incomparable under reachability, or a topological sort of a doubled-vertex DAG `V × Bool` forcing `u₂ < v₁` (acyclic by `Digraph.IsShortcutFree.adj_of_arrowWalk`) when `u` reaches `v`.
3. **Corollaries and benchmarks**: word-representability of line graphs of finite complete bipartite graphs `(completeBipartiteGraph α β).lineGraph` and word-representability of every `cycleGraph n`.

**Main declarations**

- `Digraph.firstOccurrenceOrientation`, `Digraph.firstOccurrenceOrientation_def`, `Digraph.firstOccurrenceOrientation_adj`, `Digraph.firstOccurrenceOrientation_isAcyclic`, `Digraph.firstOccurrenceOrientation_isOrientationOf`
- `SimpleGraph.WordRepresents.isOrientationOf_firstOccurrenceOrientation`, `SimpleGraph.WordRepresents.isSemiTransitiveOrientationOf_firstOccurrenceOrientation`
- `SimpleGraph.IsWordRepresentable.semiTransitivelyOrientable`, `SimpleGraph.SemiTransitivelyOrientable.isWordRepresentable`, `SimpleGraph.isWordRepresentable_iff_semiTransitivelyOrientable`
- `SimpleGraph.completeBipartiteGraph_lineGraph_isWordRepresentable`, `SimpleGraph.cycleGraph_isWordRepresentable`

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Circle Graphs and 2-Uniform Word Representations

`PaperLib.Combinatorics.WordRepresentable.CircleGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/CircleGraph.lean) · 15 public theorems · 1 definitions · 929 lines

Equivalence between finite circle graphs (`SimpleGraph.IsCircleGraph`, defined on top of the canonical chord-placement carrier `SimpleGraph.IsCircleChordGraph` from `PaperLib.Combinatorics.StructuralDecomposition.StringGraph`) and $2$-word-representable graphs, together with an occurrence-position characterization of alternation in $2$-uniform words and two structural obstructions to $2$-word-representability: the triangular prism $K_2 \mathbin{\square} K_3$ and an asteroidal triple contained in the neighborhood of a single vertex. All results hold under standard Lean axioms.

**Main declarations**

- **Occurrence-position API for $2$-uniform words**: `List.IsKUniform.exists_two_indices`, `List.alternatesIn_iff_indices_interleave`.
- **Circle graphs and equivalence with $2$-word-representability**: `SimpleGraph.IsCircleGraph`, `SimpleGraph.isCircleGraph_def`, `SimpleGraph.isCircleGraph_iff`, `SimpleGraph.isCircleChordGraph_iff_isKWordRepresentable_two`, `SimpleGraph.isCircleGraph_iff_isKWordRepresentable_two`, `SimpleGraph.Iso.isCircleGraph_iff`, `SimpleGraph.IsCircleGraph.of_embedding`.
- **Obstructions to $2$-word-representability**: `SimpleGraph.not_isKWordRepresentable_two_triangularPrism`, `SimpleGraph.not_isCircleGraph_triangularPrism`, `SimpleGraph.not_isKWordRepresentable_two_of_asteroidal_neighbor`, `SimpleGraph.not_isCircleGraph_of_asteroidal_neighbor`.
- **Concrete circle graphs**: `SimpleGraph.isCircleGraph_top`, `SimpleGraph.isCircleGraph_top_fin_three`, `SimpleGraph.isCircleGraph_cycleGraph_four`.

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [de Fraysseix 1984](https://doi.org/10.1016/s0195-6698(84)80005-0), *A Characterization of Circle Graphs*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Comparability Graphs, Order Dimension, Hasse Diagrams, and Crown Graphs

`PaperLib.Combinatorics.WordRepresentable.Comparability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/Comparability.lean) · 35 public theorems · 4 definitions · 699 lines

This module develops the structural connection between permutation word representations of graphs, comparability graphs, Dushnik–Miller poset dimension, Hasse diagrams of height-$1$ posets, and the exact permutation representation number of crown graphs:

1. **Halldórsson–Kitaev–Pyatkin poset dimension bridge & Kitaev–Seif comparability theorem**:
- `Order.posetDim_le_imp_isPermKRepresentable`: every finite poset $P$ with $\dim(P) \le k$ ($k \ge 1$) has permutation $k$-representable comparability graph.
- `SimpleGraph.IsPermKRepresentable.exists_partialOrder_posetDim_le`: every permutation $k$-representation of a graph $G$ induces a partial order on the vertex set whose comparability graph is $G$ and whose order dimension is at most $k$.
- `SimpleGraph.IsPermRepresentable.isComparabilityGraph`, `SimpleGraph.IsComparabilityGraph.isPermRepresentable`, `SimpleGraph.isPermRepresentable_iff_isComparabilityGraph`: finite permutation-representable graphs coincide with finite comparability graphs, with $\mathcal{R}^p(G) = \min\{\dim(P) : G_P = G\}$ (`Order.permRepNum_comparabilityGraph_le`, `SimpleGraph.IsPermRepresentable.exists_partialOrder_posetDim_le_permRepNum`).
- `SimpleGraph.IsBipartite.isComparabilityGraph`, `SimpleGraph.IsBipartite.isPermRepresentable`: every bipartite graph is a comparability graph, and every finite bipartite graph is permutation-representable.
2. **Hasse diagram characterization of bipartite comparability graphs**:
- `Order.hasse_le_comparabilityGraph`, `Order.comparabilityGraph_eq_hasse_iff_no_chain`, `Order.comparabilityGraph_eq_hasse_imp_isBipartite`, `Order.nonempty_comparabilityGraph_iso_hasse_iff_isBipartite`, `SimpleGraph.isBipartite_iff_exists_transitiveOrientation_iso_hasse`: a finite comparability graph $G = G_P$ is bipartite if and only if $P$ has no $3$-element chain $x < y < z$, if and only if $G = \mathcal{H}(P)$, if and only if $G \cong \mathcal{H}(Q)$ for a poset $Q$.
3. **Crown graphs $H_{n, n}$, single-forcing-class rigidity, and $\mathcal{R}^p(H_{n, n}) = n$**:
- `SimpleGraph.isBipartiteWith_crownGraph`, `SimpleGraph.isBipartite_crownGraph`, `SimpleGraph.crownGraphIsoComparabilityStandardExample`: bipartiteness of the canonical crown graph `SimpleGraph.crownGraph n` on `Fin 2 × Fin n` and graph isomorphism with the comparability graph of `Order.StandardExample n`.
- `SimpleGraph.connected_crownGraph`, `SimpleGraph.IsBipartite.forall_sameEdgeClass_of_connected`, `SimpleGraph.forall_sameEdgeClass_crownGraph`, `SimpleGraph.nonempty_orderIso_or_orderDual_of_forall_sameEdgeClass`: for $n \ge 3$, $H_{n, n}$ is connected with a single Gallai forcing class, so every compatible partial order is order-isomorphic to $S_n$ or $S_n^{\mathrm{op}}$.
- `SimpleGraph.permRepNum_crownGraph`, `SimpleGraph.permRepNumENat_crownGraph`: for every $n \ge 2$, $\mathcal{R}^p(H_{n, n}) = n$.

**Public declarations** (extracted from source; the module docstring lists none)

`posetDim_le_imp_isPermKRepresentable`, `IsPermKRepresentable.finite`, `IsPermRepresentable.finite`, `IsPermKRepresentable.exists_partialOrder_posetDim_le`, `IsPermRepresentable.isComparabilityGraph`, `IsComparabilityGraph.isPermRepresentable`, `isPermRepresentable_iff_isComparabilityGraph`, `IsPermRepresentable.exists_partialOrder_posetDim_le_permRepNum`, `IsBipartite.isComparabilityGraph`, `IsBipartite.isPermRepresentable`, `permRepNum_comparabilityGraph_le`, `hasse_le_comparabilityGraph`, `comparabilityGraph_eq_hasse_iff_no_chain`, `comparabilityGraph_eq_hasse_imp_isBipartite`, `isBipartite_comparabilityGraph_iff_no_chain`, `comparabilityGraph_eq_hasse_iff_isBipartite`, `nonempty_comparabilityGraph_iso_hasse_iff_isBipartite`, `isBipartite_iff_exists_transitiveOrientation_iso_hasse`, `isBipartiteWith_crownGraph`, `isBipartite_crownGraph`, `crownGraphIsoComparabilityStandardExample`, `crownGraphIsoComparabilityStandardExample_zero`, `crownGraphIsoComparabilityStandardExample_one`, `crownGraphIsoComparabilityStandardExample_symm_atom`, `crownGraphIsoComparabilityStandardExample_symm_coatom`, `isComparabilityGraph_crownGraph`, `isPermRepresentable_crownGraph`, `connected_crownGraph`, `IsBipartite.forall_sameEdgeClass_of_connected`, `forall_sameEdgeClass_crownGraph`, `nonempty_orderIso_or_orderDual_of_forall_sameEdgeClass`, `posetDim_eq_of_forall_sameEdgeClass`, `crownGraph_nonempty_orderIso_standardExample_or_dual`, `isPermKRepresentable_crownGraph`, `permRepNum_crownGraph`, `permRepNumENat_crownGraph`

**Sources**: [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Glen, Kitaev & Pyatkin 2018](https://doi.org/10.1016/j.dam.2018.03.013), *On the representation number of a crown graph*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Cyclic Interval Triple Orderings and Clique Block Structure

`PaperLib.Combinatorics.WordRepresentable.CyclicOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/CyclicOrder.lean) · 24 public theorems · 6 definitions · 1,160 lines

This module develops cyclic consecutive-occurrence intervals and the existential and universal cyclic triple order predicates $\exists(a b c a)$ and $\forall(a b c a)$ for $k$-uniform word representations of simple graphs (`List.OccursBefore`, `List.BetweenConsecutive`, `List.CyclicExistsOrder`, `List.CyclicForallOrder`), proving:

1. **Rotation, reversal, and mixed transitivity** for cyclic triple orders (`List.betweenConsecutive_rotate_iff`, `List.cyclicExistsOrder_rotate_iff`, `List.cyclicExistsOrder_reverse_iff`, `List.cyclicForallOrder_rotate_iff`, `List.cyclicForallOrder_reverse_iff`, `List.CyclicForallOrder.cyclicExistsOrder`, `List.CyclicExistsOrder.trans_of_cyclicForallOrder`, `List.CyclicForallOrder.trans_cyclicExistsOrder`).
2. **Non-adjacency and adjacency trichotomies** (`SimpleGraph.cyclicExistsOrder_of_not_adj`, `SimpleGraph.xor_cyclicForallOrder_of_adj`) together with cyclic-order elimination helpers (`SimpleGraph.not_cyclicExistsOrder_self`, `SimpleGraph.not_cyclicExistsOrder_of_cyclicForallOrder`, `SimpleGraph.cyclicForallOrder_rotate_triangle`, `SimpleGraph.cyclicForallOrder_of_clique_four`).
3. **Uniform clique block structure** (`SimpleGraph.exists_cyclicForallOrder_chain_of_clique`): every finite clique in a graph represented by a $k$-uniform word admits a linear ordering starting at any chosen vertex `a₀` compatible with universal cyclic triple order and with first-occurrence order when the word starts at `a₀`.

**Main declarations**

- `List.OccursBefore`, `List.occursBefore_def`, `List.occursBefore_iff`, `List.occursBefore_reverse_iff`
- `List.BetweenConsecutive`, `List.betweenConsecutive_def`, `List.betweenConsecutive_iff`, `List.betweenConsecutive_rotate_iff`
- `List.CyclicExistsOrder`, `List.cyclicExistsOrder_def`, `List.cyclicExistsOrder_iff`, `List.cyclicExistsOrder_rotate_iff`, `List.cyclicExistsOrder_reverse_iff`
- `List.CyclicForallOrder`, `List.cyclicForallOrder_def`, `List.cyclicForallOrder_iff`, `List.cyclicForallOrder_rotate_iff`, `List.cyclicForallOrder_reverse_iff`, `List.CyclicForallOrder.cyclicExistsOrder`
- `List.CyclicExistsOrder.trans_of_cyclicForallOrder`, `List.CyclicForallOrder.trans_cyclicExistsOrder`
- `SimpleGraph.cyclicExistsOrder_of_not_adj`, `SimpleGraph.xor_cyclicForallOrder_of_adj`, `SimpleGraph.not_cyclicExistsOrder_self`, `SimpleGraph.not_cyclicExistsOrder_of_cyclicForallOrder`, `SimpleGraph.cyclicForallOrder_rotate_triangle`, `SimpleGraph.cyclicForallOrder_of_clique_four`, `SimpleGraph.exists_cyclicForallOrder_chain_of_clique`

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Neighborhood Comparability, Representation Number API, and 2-Uniform Constructions

`PaperLib.Combinatorics.WordRepresentable.Neighborhood` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/Neighborhood.lean) · 27 public theorems · 1 definitions · 832 lines

This module extends the word-representable graph library with four groups of reusable results:

1. **Kitaev–Pyatkin neighborhood comparability theorem**: for every word-representable simple graph `G` and every vertex `v`, the induced subgraph on `G.neighborSet v` is a comparability graph (`SimpleGraph.IsWordRepresentable.isComparabilityGraph_neighborSet`).
2. **Extended-natural representation number (`repNumENat`) API**: characterizations of `⊤`, finiteness, lower bounds `1`, `2`, `3`, exact characterizations of values `1`, `2`, `3`, and monotonicity under graph embeddings (`SimpleGraph.repNumENat_eq_top_iff`, `SimpleGraph.repNumENat_ne_top_iff`, `SimpleGraph.one_le_repNumENat`, `SimpleGraph.repNumENat_le_iff`, `SimpleGraph.repNumENat_le_of_embedding`, `SimpleGraph.repNumENat_eq_one_iff`, `SimpleGraph.two_le_repNumENat_of_not_adj`, `SimpleGraph.repNumENat_eq_two_of_isKWordRepresentable_two`, `SimpleGraph.three_le_repNumENat_of_not_isKWordRepresentable_two`, `SimpleGraph.repNumENat_eq_three`).
3. **Factor insertion rules for `2`-uniform words**: inserting `[z, p, q, z]` around an adjacent pair `[p, q]` or `[z, p, z]` around a single letter `[p]` preserves all existing alternations and makes `z` alternate precisely with `{p, q}` or `{p}` (`List.count_insert_pair_self`, `List.count_insert_pair_ne`, `List.alternatesIn_insert_pair_of_ne`, `List.alternatesIn_insert_pair`, `List.count_insert_single_self`, `List.count_insert_single_ne`, `List.alternatesIn_insert_single_of_ne`, `List.alternatesIn_insert_single`).
4. **Graph constructions preserving `k`-word-representability and concrete witnesses**: edgeless graphs are `2`-word-representable (`SimpleGraph.isKWordRepresentable_bot_two`), vertex partitions with no cross-edges preserve `k`-word-representability for `k ≥ 2` (`SimpleGraph.IsKWordRepresentable.of_partition`, `SimpleGraph.repNumENat_le_max_of_partition`), true-twin duplication preserves `k`-word-representability (`SimpleGraph.trueTwinProd`, `SimpleGraph.trueTwinProd_adj`, `SimpleGraph.IsKWordRepresentable.of_trueTwin_prod`), path graphs are `2`-word-representable (`SimpleGraph.isKWordRepresentable_pathGraph_two`), and non-vacuity witnesses on `pathGraph 3` and `⊤ : SimpleGraph (Fin 3)` (`SimpleGraph.repNumENat_pathGraph_three`, `SimpleGraph.isComparabilityGraph_neighborSet_top_fin_three`).

**Public declarations** (extracted from source; the module docstring lists none)

`IsWordRepresentable.isComparabilityGraph_neighborSet`, `repNumENat_eq_top_iff`, `repNumENat_ne_top_iff`, `one_le_repNumENat`, `repNumENat_le_iff`, `repNumENat_le_of_embedding`, `repNumENat_eq_one_iff`, `two_le_repNumENat_of_not_adj`, `repNumENat_eq_two_of_isKWordRepresentable_two`, `three_le_repNumENat_of_not_isKWordRepresentable_two`, `repNumENat_eq_three`, `count_insert_pair_self`, `count_insert_pair_ne`, `alternatesIn_insert_pair_of_ne`, `alternatesIn_insert_pair`, `count_insert_single_self`, `count_insert_single_ne`, `alternatesIn_insert_single_of_ne`, `alternatesIn_insert_single`, `isKWordRepresentable_bot_two`, `IsKWordRepresentable.of_partition`, `repNumENat_le_max_of_partition`, `trueTwinProd`, `trueTwinProd_adj`, `IsKWordRepresentable.of_trueTwin_prod`, `isKWordRepresentable_pathGraph_two`, `repNumENat_pathGraph_three`, `isComparabilityGraph_neighborSet_top_fin_three`

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Glen, Kitaev & Pyatkin 2018](https://doi.org/10.1016/j.dam.2018.03.013), *On the representation number of a crown graph*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Semi-Transitive Orientations, 4-Cycle Rigidity, and Grid Line Graphs

`PaperLib.Combinatorics.WordRepresentable.Orientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/Orientation.lean) · 50 public theorems · 7 definitions · 920 lines

This module develops the theory of shortcut-free and semi-transitive digraphs, semi-transitive orientations of simple graphs, the Kitaev–Saito 4-cycle orientation forcing lemma, and the semi-transitive orientability of line graphs of complete bipartite graphs via canonical grid orientations on arbitrary universe-polymorphic vertex types:

1. **Shortcut-free digraphs (`Digraph.IsShortcutFree`)**: absence of non-transitive shortcuts across injective directed paths on `n ≥ 4` vertices (`a 0 → a 1 → ... → a (n - 1)` with `a 0 → a (n - 1)` forces `a i → a j` for `i < j`), closure under arc reversal (`Digraph.isShortcutFree_reverse_iff`), induced subdigraphs (`Digraph.IsShortcutFree.induce`), embeddings and isomorphisms (`Digraph.Iso.isShortcutFree_iff`), and chordal completion along `TauCeti.ArrowWalk`s in acyclic digraphs (`Digraph.IsShortcutFree.adj_of_arrowWalk`).
2. **Semi-transitive digraphs (`Digraph.IsSemiTransitive`)**: conjunction of directed acyclicity and shortcut-freeness (`D.IsAcyclic ∧ D.IsShortcutFree`), implying asymmetry (`Digraph.IsSemiTransitive.isOriented`) and looplessness (`Digraph.IsSemiTransitive.isLoopless`), together with closure under arc reversal, induced subdigraphs, and isomorphisms.
3. **Semi-transitive orientations (`Digraph.IsSemiTransitiveOrientationOf`, `SimpleGraph.SemiTransitivelyOrientable`)**: hereditary closure under graph embeddings (`SimpleGraph.SemiTransitivelyOrientable.of_embedding`), induced subgraph containment (`SimpleGraph.SemiTransitivelyOrientable.of_isIndContained`), and graph isomorphisms (`SimpleGraph.Iso.semiTransitivelyOrientable_iff`), together with semi-transitive orientability of edgeless (`⊥`) and complete (`⊤`) graphs on arbitrary vertex types via well-ordering.
4. **4-cycle orientation rigidity (`Digraph.IsSemiTransitive.adj_of_four_cycle`, `Digraph.IsSemiTransitiveOrientationOf.eq_of_four_cycle_of_not_iso_top`)**: in any semi-transitive orientation of a graph `G`, if `a → b → c` is a directed 2-path on a 4-cycle `a - b - c - d - a` whose induced 4-vertex subgraph is not isomorphic to `K₄` (equivalently, `¬ G.Adj a c ∨ ¬ G.Adj b d`), then the remaining two cycle edges are uniquely oriented as `a → d` and `d → c`.
5. **Line graphs of complete bipartite graphs and grid orientations**: explicit graph isomorphism `SimpleGraph.completeBipartiteGraphLineGraphIso` identifying `(completeBipartiteGraph α β).lineGraph` with the Cartesian box product `(⊤ : SimpleGraph α) □ (⊤ : SimpleGraph β)`, the canonical monotonic grid orientation `Digraph.gridOrientation`, and universal semi-transitive orientability `SimpleGraph.semiTransitivelyOrientable_completeBipartiteGraph_lineGraph` for arbitrary types `α` and `β`.

**Main declarations**

- `Digraph.IsShortcutFree`, `Digraph.isShortcutFree_def`, `Digraph.isShortcutFree_iff`, `Digraph.isShortcutFree_bot`, `Digraph.isShortcutFree_of_isEmpty`, `Digraph.isShortcutFree_reverse_iff`, `Digraph.IsShortcutFree.reverse`, `Digraph.IsShortcutFree.induce`, `Digraph.Iso.isShortcutFree_iff`, `Digraph.IsShortcutFree.adj_of_arrowWalk`
- `Digraph.IsSemiTransitive`, `Digraph.isSemiTransitive_def`, `Digraph.isSemiTransitive_iff`, `Digraph.IsSemiTransitive.isAcyclic`, `Digraph.IsSemiTransitive.isShortcutFree`, `Digraph.IsSemiTransitive.isOriented`, `Digraph.IsSemiTransitive.isLoopless`, `Digraph.isSemiTransitive_bot`, `Digraph.isSemiTransitive_of_isEmpty`, `Digraph.isSemiTransitive_reverse_iff`, `Digraph.IsSemiTransitive.reverse`, `Digraph.IsSemiTransitive.induce`, `Digraph.Iso.isSemiTransitive_iff`
- `Digraph.IsSemiTransitiveOrientationOf`, `Digraph.isSemiTransitiveOrientationOf_def`, `Digraph.isSemiTransitiveOrientationOf_iff`, `Digraph.IsSemiTransitiveOrientationOf.isOrientationOf`, `Digraph.IsSemiTransitiveOrientationOf.isSemiTransitive`, `Digraph.IsSemiTransitiveOrientationOf.isAcyclic`, `Digraph.IsSemiTransitiveOrientationOf.isShortcutFree`, `Digraph.IsSemiTransitiveOrientationOf.induce`, `Digraph.isSemiTransitiveOrientationOf_reverse_iff`, `SimpleGraph.SemiTransitivelyOrientable`, `SimpleGraph.semiTransitivelyOrientable_def`, `SimpleGraph.semiTransitivelyOrientable_iff`, `SimpleGraph.SemiTransitivelyOrientable.of_embedding`, `SimpleGraph.SemiTransitivelyOrientable.of_isIndContained`, `SimpleGraph.Iso.semiTransitivelyOrientable_iff`, `SimpleGraph.semiTransitivelyOrientable_bot`, `SimpleGraph.semiTransitivelyOrientable_top`
- `Digraph.IsSemiTransitive.adj_of_four_cycle`, `Digraph.IsSemiTransitiveOrientationOf.eq_of_four_cycle`, `SimpleGraph.not_isIso_top_fin_four_iff`, `Digraph.IsSemiTransitiveOrientationOf.eq_of_four_cycle_of_not_iso_top`
- `SimpleGraph.completeBipartiteGraphLineGraphIso`, `SimpleGraph.completeBipartiteGraphLineGraphIso_symm_apply`, `Digraph.gridOrientation`, `Digraph.gridOrientation_isSemiTransitiveOrientationOf`, `SimpleGraph.semiTransitivelyOrientable_boxProd_top`, `SimpleGraph.semiTransitivelyOrientable_completeBipartiteGraph_lineGraph`, `SimpleGraph.exists_fin_two_prod_semiTransitivelyOrientable_and_not_isSemiTransitive`

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Brandstädt, Le & Spinrad 1999](https://doi.org/10.1137/1.9780898719796), *Graph Classes: A Survey*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Homomorphism Pullbacks, Cycle Forcing, and Source Shifting for Semi-Transitive Orientations

`PaperLib.Combinatorics.WordRepresentable.Pullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/Pullback.lean) · 19 public theorems · 1 definitions · 698 lines

This module complements `PaperLib.Combinatorics.WordRepresentable.Orientation` and `PaperLib.Combinatorics.WordRepresentable.Characterization` with structural tools on arbitrary universe-polymorphic vertex types:

1. **Chain chordality, transitivity, and non-clique cycle forcing**:
- `Digraph.IsSemiTransitive.adj_of_chain`: forward chordality along any directed list chain of length `≥ 2` in a semi-transitive digraph whose first and last vertices are joined by a chord.
- `Digraph.IsTransitive.isSemiTransitive` and `Digraph.IsTransitiveOrientationOf.isSemiTransitiveOrientationOf`: every transitive loopless digraph (in particular, every transitive orientation of a simple graph) is semi-transitive.
- `Digraph.IsSemiTransitiveOrientationOf.cycle_opposite_of_not_isClique_two` and `Digraph.IsSemiTransitiveOrientationOf.cycle_opposite_of_not_isClique`: in a semi-transitive orientation of `G`, if a cycle of length `m ≥ 4` not inducing a clique has `m - 2` edges oriented forward, then the remaining two cycle edges are forced in the reverse cyclic direction.
2. **Homomorphism pullbacks and rank criteria**:
- `SimpleGraph.Hom.pullbackDigraph`: pullback orientation along a graph homomorphism `φ : G →g H`, preserving orientation and acyclicity.
- `SimpleGraph.Hom.isSemiTransitive_pullback_of_no_shortcut`, `SimpleGraph.Hom.isSemiTransitive_pullback_of_rank`, `SimpleGraph.Hom.isSemiTransitive_pullback_of_rank_three`, and `SimpleGraph.Hom.isSemiTransitive_pullback_of_no_length_three_path`: height/rank-bounded and 3-edge-walk-free criteria for proving semi-transitive orientability of `G` via homomorphisms.
3. **Applications (`3`-colorable graphs, source shifting, and `wheelGraph 5`)**:
- `SimpleGraph.Colorable.semiTransitivelyOrientable` and `SimpleGraph.Colorable.isWordRepresentable`: every `3`-colorable graph is semi-transitively orientable (and word-representable when finite).
- `SimpleGraph.IsWordRepresentable.exists_isSemiTransitiveOrientationOf_isSource`: every vertex of a word-representable graph is a source in some semi-transitive orientation.
- `SimpleGraph.not_isWordRepresentable_wheelGraph_five` and `SimpleGraph.wheelGraph_five_le_top`: the `5`-wheel `wheelGraph 5` is non-word-representable, providing a sharpness witness against monotonicity under non-induced subgraphs.

**Main declarations**

- `Digraph.IsSemiTransitive.adj_of_chain`, `Digraph.IsTransitive.isSemiTransitive`, `Digraph.IsTransitiveOrientationOf.isSemiTransitiveOrientationOf`
- `Digraph.IsSemiTransitiveOrientationOf.cycle_opposite_of_not_isClique_two`, `Digraph.IsSemiTransitiveOrientationOf.cycle_opposite_of_not_isClique`
- `SimpleGraph.Hom.pullbackDigraph`, `SimpleGraph.Hom.pullbackDigraph_def`, `SimpleGraph.Hom.pullbackDigraph_adj`, `SimpleGraph.Hom.isOrientationOf_pullbackDigraph`, `SimpleGraph.Hom.isAcyclic_pullbackDigraph`, `SimpleGraph.Hom.isSemiTransitive_pullback_of_no_shortcut`, `SimpleGraph.Hom.isSemiTransitive_pullback_of_rank`, `SimpleGraph.Hom.isSemiTransitive_pullback_of_rank_three`, `SimpleGraph.Hom.isSemiTransitive_pullback_of_no_length_three_path`
- `SimpleGraph.Colorable.semiTransitivelyOrientable`, `SimpleGraph.Colorable.isWordRepresentable`, `SimpleGraph.IsWordRepresentable.exists_isSemiTransitiveOrientationOf_isSource`, `SimpleGraph.exists_semiTransitivelyOrientable_fin_three`, `SimpleGraph.wheelGraph_five_le_top`, `SimpleGraph.not_isWordRepresentable_wheelGraph_five`

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


### Uniformization, Cyclic-Shift Invariance, and Hereditary Closure of Word Representations

`PaperLib.Combinatorics.WordRepresentable.Uniformization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/WordRepresentable/Uniformization.lean) · 23 public theorems · 2 definitions · 603 lines

This module extends `PaperLib.Combinatorics.WordRepresentable.Basic` with:

1. **Symmetry, filtering, and uniform cyclic-shift invariance** for `List.AlternatesIn` and `List.IsKUniform` (`List.alternatesIn_reverse_iff`, `List.alternatesIn_filter_iff`, `List.isKUniform_nil`, `List.isKUniform_reverse_iff`, `List.isKUniform_rotate_iff`, `List.isKUniform_append_comm`, `List.alternatesIn_append_comm_of_isKUniform`, `List.alternatesIn_rotate_iff_of_isKUniform`).
2. **Word-representability closure properties and finiteness**: reversal and cyclic-rotation invariance of `SimpleGraph.WordRepresents`, automatic finiteness of the vertex type (`SimpleGraph.WordRepresents.finite`, `SimpleGraph.IsKWordRepresentable.finite`, `SimpleGraph.IsWordRepresentable.finite`), hereditary closure under graph embeddings and induced subgraph containment (`SimpleGraph.IsKWordRepresentable.of_embedding`, `SimpleGraph.IsKWordRepresentable.of_embedding`, `SimpleGraph.IsWordRepresentable.of_embedding`, `SimpleGraph.IsWordRepresentable.of_isIndContained`), isomorphism invariance (`SimpleGraph.Iso.isWordRepresentable_iff`), and word-representability of `⊥` and `⊤` on finite vertex types.
3. **Kitaev–Pyatkin uniformization**: every simple graph admitting a `SimpleGraph.WordRepresents` witness admits a `k`-uniform word representation with `k ≥ 1` (`SimpleGraph.exists_isKUniform_wordRepresents`, `SimpleGraph.isWordRepresentable_iff_exists_wordRepresents`).

**Main declarations**

- `List.alternatesIn_reverse_iff`, `List.alternatesIn_filter_iff`, `List.isKUniform_nil`, `List.isKUniform_reverse_iff`, `List.isKUniform_rotate_iff`, `List.isKUniform_append_comm`, `List.alternatesIn_append_comm_of_isKUniform`, `List.alternatesIn_rotate_iff_of_isKUniform`
- `SimpleGraph.wordRepresents_reverse_iff`, `SimpleGraph.wordRepresents_append_comm_of_isKUniform`, `SimpleGraph.wordRepresents_rotate_iff_of_isKUniform`, `SimpleGraph.WordRepresents.finite`, `SimpleGraph.IsKWordRepresentable.finite`, `SimpleGraph.IsWordRepresentable.finite`, `SimpleGraph.IsKWordRepresentable.of_embedding`, `SimpleGraph.IsWordRepresentable.of_embedding`, `SimpleGraph.IsWordRepresentable.of_isIndContained`, `SimpleGraph.Iso.isWordRepresentable_iff`, `SimpleGraph.isWordRepresentable_bot`, `SimpleGraph.isWordRepresentable_top`
- `SimpleGraph.exists_isKUniform_wordRepresents`, `SimpleGraph.isWordRepresentable_iff_exists_wordRepresents`

**Sources**: [Kitaev 2011](https://doi.org/10.1007/978-3-642-17333-2), *Patterns in Permutations and Words*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Halldórsson, Kitaev & Pyatkin 2015](https://doi.org/10.1016/j.dam.2015.07.033), *Semi-transitive orientations and word-representable graphs*; [Collins, Kitaev & Lozin 2014](https://doi.org/10.1016/j.dam.2014.10.024), *New results on word-representable graphs*


