# Mixed Metric Dimension

Area `PaperLib.Combinatorics.MixedMetricDimension` of DeepMind's PaperLib: 8 modules, 136 public theorems, 62 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 33 | Edge Metric Dimension, Structural Membership Laws, and Maximal-Neighbor Characterization |
| `Complexity` | 19 | $\mathrm{NP}$-Completeness and Search Hardness of Mixed Metric Dimension |
| `GadgetCompleteness` | 5 | Completeness of the 3-SAT Gadget for Mixed Metric Dimension |
| `GadgetSoundness` | 22 | 3-SAT Gadget Construction and Unconditional Soundness for Mixed Metric Dimension |
| `GirthBound` | 9 | Girth Upper Bound for Mixed Metric Dimension and Sharpness Families |
| `GraphFamilies` | 18 | Exact Mixed Metric Dimension of Cycles, Complete Bipartite Graphs, Trees, and Grids |
| `PathCharacterization` | 6 | Characterization of Graphs with Mixed Metric Dimension Two |
| `PolyTimeVerification` | 24 | Polynomial-Time Graph Distances and $\mathrm{NP}$ Membership of Mixed Metric Dimension |

### Edge Metric Dimension, Structural Membership Laws, and Maximal-Neighbor Characterization

`PaperLib.Combinatorics.MixedMetricDimension.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedMetricDimension/Basic.lean) · 33 public theorems · 5 definitions · 548 lines

Flags: 1 formalization caveat

This module extends `PaperLib.Combinatorics.SimpleGraph.MetricDimension` with edge metric generators and edge metric dimension, the 0--1 linear-inequality characterization of mixed metric generators and mixed metric dimension, twin and simplicial/leaf membership laws for mixed metric generators, the complement-singleton generator criterion, and the exact characterization of finite simple graphs satisfying `G.mixedMetricDim = Fintype.card V` via maximal neighbors.

**Main declarations**

- `SimpleGraph.IsEdgeMetricGenerator`, `SimpleGraph.edgeMetricDim`: edge metric generators and edge metric dimension on `SimpleGraph V`, with `IsMixedMetricGenerator.isEdgeMetricGenerator`, `edgeMetricDim_le_mixedMetricDim`, and `max_metricDim_edgeMetricDim_le_mixedMetricDim`.
- `SimpleGraph.Connected.isMixedMetricGenerator_iff_linear_ineq`, `SimpleGraph.Connected.mixedMetricDim_eq_sInf_linear_program`: equivalence between mixed metric generators / `mixedMetricDim` on finite connected graphs and 0--1 indicator vectors satisfying pairwise distance-difference linear constraints.
- `SimpleGraph.AreTrueTwins`, `SimpleGraph.AreFalseTwins`, `SimpleGraph.IsMaximalNeighbor`: closed-neighborhood twins, open-neighborhood twins, and maximal neighbors (`u ∈ N(v)` with `N[v] ⊆ N[u]`).
- `SimpleGraph.AreTrueTwins.mem_of_isMixedMetricGenerator`, `SimpleGraph.AreFalseTwins.mem_or_mem_of_isMetricGenerator`, `SimpleGraph.AreFalseTwins.mem_or_mem_of_isMixedMetricGenerator`, `SimpleGraph.IsSimplicial.mem_of_isMixedMetricGenerator`, `SimpleGraph.IsLeaf.mem_of_isMixedMetricGenerator`, `SimpleGraph.mem_of_degree_eq_one_of_isMixedMetricGenerator`: structural forced-membership laws.
- `SimpleGraph.isMixedMetricGenerator_compl_singleton_of_forall_adj`, `SimpleGraph.mixedMetricDim_eq_card_iff_forall_exists_isMaximalNeighbor`: complement-singleton mixed metric generator criterion and characterization of `G.mixedMetricDim = Fintype.card V`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for edge metric dimension, mixed metric generators, linear-inequality characterizations, and structural membership laws. (33 declarations; Chartrand, Eroh, Johnson & Oellermann 2000; Kelenc, Tratnik & Yero 2018; Oellermann & Peters-Fransen 2007)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Chartrand, Eroh, Johnson & Oellermann 2000](https://doi.org/10.1016/s0166-218x(00)00198-0), *Resolvability in graphs and the metric dimension of a graph*; [Kelenc, Tratnik & Yero 2018](https://doi.org/10.1016/j.dam.2018.05.052), *Uniquely identifying the edges of a graph: The edge metric dimension*; [Oellermann & Peters-Fransen 2007](https://doi.org/10.1016/j.dam.2006.06.009), *The strong metric dimension of graphs and digraphs*


### $\mathrm{NP}$-Completeness and Search Hardness of Mixed Metric Dimension

`PaperLib.Combinatorics.MixedMetricDimension.Complexity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedMetricDimension/Complexity.lean) · 19 public theorems · 5 definitions · 781 lines

This module establishes linear-size 3-SAT regularization (`Computability.normalizeThreeSAT`), the polynomial-time Karp reduction `Computability.threeSATToMixedMetricDim`, unconditional $\mathrm{NP}$-completeness of `Computability.mixedMetricDimLanguage` and `Computability.connectedMixedMetricDimLanguage`, the $\mathrm{P} = \mathrm{NP}$ collapse equivalence, and the polynomial-time Turing equivalence between computing `mixedMetricDim` on connected graphs and deciding `mixedMetricDimLanguage`.

**Main declarations**

- `Computability.normalizeThreeSAT`, `Computability.isSatisfiable_normalizeThreeSAT_iff`, `Computability.mdimEveryVarOccurs_normalizeThreeSAT`, `Computability.mdimClauseConsistent_normalizeThreeSAT`.
- `Computability.threeSATToMixedMetricDim`, `Computability.threeSATToMixedMetricDim_mem_iff`, `Computability.computableInPolyTime_threeSATToMixedMetricDim`, `Computability.polyTimeManyOneReducible_threeSAT_mixedMetricDim`, `Computability.mixedMetricDimLanguage_isNPHard`, `Computability.mixedMetricDimLanguage_isNPComplete`, `Computability.connectedMixedMetricDimLanguage_isNPHard`, `Computability.connectedMixedMetricDimLanguage_isNPComplete`, `Computability.inP_mixedMetricDimLanguage_iff_eq`.
- `Computability.inP_mixedMetricDimLanguage_of_computableInPolyTime_search`, `Computability.exists_computableInPolyTime_mixedMetricDim_connected_iff_inP`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for NP-completeness, 3-SAT regularization, Karp reduction, and search hardness of mixed metric dimension. (19 declarations; Khuller, Raghavachari & Rosenfeld 1996; Kelenc, Tratnik & Yero 2018; Oellermann & Peters-Fransen 2007)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Khuller, Raghavachari & Rosenfeld 1996](https://doi.org/10.1016/0166-218x(95)00106-2), *Landmarks in graphs*; [Kelenc, Tratnik & Yero 2018](https://doi.org/10.1016/j.dam.2018.05.052), *Uniquely identifying the edges of a graph: The edge metric dimension*; [Oellermann & Peters-Fransen 2007](https://doi.org/10.1016/j.dam.2006.06.009), *The strong metric dimension of graphs and digraphs*


### Completeness of the 3-SAT Gadget for Mixed Metric Dimension

`PaperLib.Combinatorics.MixedMetricDimension.GadgetCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedMetricDimension/GadgetCompleteness.lean) · 5 public theorems · 12 definitions · 1,431 lines

This module constructs the truth-assignment candidate mixed metric basis `SimpleGraph.mdimTruthBasis Φ τ` of cardinality `2 * Φ.clauses.length + Φ.numVars` in `SimpleGraph.mdimSATGraph Φ` and proves that, under the 3-SAT regularity conditions `1 ≤ Φ.clauses.length`, `SimpleGraph.mdimEveryVarOccurs Φ`, and `SimpleGraph.mdimClauseConsistent Φ`, every satisfying truth assignment `τ` generates all vertices and edges of `SimpleGraph.mdimSATGraph Φ`. Both regularity hypotheses are structurally necessary for the `2 * Φ.clauses.length + Φ.numVars` upper bound: an unused variable leaves `F_i` of degree `1` (forcing `F_i` into every mixed metric generator), while complementary literals in a single clause `c_j` connect both `T_i` and `F_i` to `c_j^2` and equalize distances to `c_j^1 c_j^2` and `c_j^2 c_j^4`; both conditions are enforced by linear-size clause normalization in `Complexity.lean`. Combining completeness with unconditional soundness from `GadgetSoundness.lean` yields the exact threshold equivalence on both `SimpleGraph.mdimSATGraph Φ` and `SimpleGraph.mdimSATFinGraph Φ`.

**Main declarations**

- `SimpleGraph.mdimTruthBasis`, `SimpleGraph.card_mdimTruthBasis`.
- `SimpleGraph.isMixedMetricGenerator_mdimTruthBasis`.
- `SimpleGraph.mixedMetricDim_mdimSATGraph_eq_of_isSatisfiable`.
- `SimpleGraph.mixedMetricDim_mdimSATGraph_eq_iff_isSatisfiable`.
- `SimpleGraph.mixedMetricDim_mdimSATFinGraph_le_iff_isSatisfiable`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for completeness of the 3-SAT gadget reduction constructing candidate mixed metric bases from truth assignments. (5 declarations; Khuller, Raghavachari & Rosenfeld 1996; Kelenc, Tratnik & Yero 2018)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Khuller, Raghavachari & Rosenfeld 1996](https://doi.org/10.1016/0166-218x(95)00106-2), *Landmarks in graphs*; [Kelenc, Tratnik & Yero 2018](https://doi.org/10.1016/j.dam.2018.05.052), *Uniquely identifying the edges of a graph: The edge metric dimension*


### 3-SAT Gadget Construction and Unconditional Soundness for Mixed Metric Dimension

`PaperLib.Combinatorics.MixedMetricDimension.GadgetSoundness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedMetricDimension/GadgetSoundness.lean) · 22 public theorems · 21 definitions · 1,081 lines

This module constructs the 3-SAT-to-MDIM graph gadget `SimpleGraph.mdimSATGraph Φ` on `MDimGadgetVert Φ.numVars Φ.clauses.length = (Fin n × Fin 6) ⊕ (Fin m × Fin 6)` together with its canonical `Fin (6 * n + 6 * m)` representation `SimpleGraph.mdimSATFinGraph Φ`, establishes forced generator membership in each variable and clause gadget, proves connectedness when `1 ≤ m`, and proves unconditional soundness (`(mdimSATGraph Φ).mixedMetricDim ≤ 2 * m + n → Φ.IsSatisfiable`).

**Main declarations**

- `SimpleGraph.MDimGadgetVert`, `SimpleGraph.mdimXAdj`, `SimpleGraph.mdimYAdj`, `SimpleGraph.mdimClauseHasLit`, `SimpleGraph.mdimEveryVarOccurs`, `SimpleGraph.mdimClauseConsistent`, `SimpleGraph.mdimCrossAdj`, `SimpleGraph.mdimSATAdjBool`, `SimpleGraph.mdimSATGraph`, `SimpleGraph.mdimGadgetEquiv`, `SimpleGraph.mdimSATFinGraph`, `SimpleGraph.mdimSATGraphIso`, `SimpleGraph.mdimXAdjNat`, `SimpleGraph.mdimYAdjNat`, `SimpleGraph.mdimSATFinGraph_adj_decide_eq`.
- `SimpleGraph.mem_clause_leaves_of_isMixedMetricGenerator_mdimSATGraph`, `SimpleGraph.mem_truth_pair_of_isMixedMetricGenerator_mdimSATGraph`, `SimpleGraph.two_mul_clauses_add_vars_le_mixedMetricDim_mdimSATGraph`.
- `SimpleGraph.connected_mdimSATGraph`, `SimpleGraph.connected_mdimSATFinGraph`, `SimpleGraph.isSatisfiable_of_mixedMetricDim_mdimSATGraph_le`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for 3-SAT-to-MDIM gadget construction and soundness extracting satisfying assignments from mixed metric bases. (22 declarations; Khuller, Raghavachari & Rosenfeld 1996; Kelenc, Tratnik & Yero 2018)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Khuller, Raghavachari & Rosenfeld 1996](https://doi.org/10.1016/0166-218x(95)00106-2), *Landmarks in graphs*; [Kelenc, Tratnik & Yero 2018](https://doi.org/10.1016/j.dam.2018.05.052), *Uniquely identifying the edges of a graph: The edge metric dimension*


### Girth Upper Bound for Mixed Metric Dimension and Sharpness Families

`PaperLib.Combinatorics.MixedMetricDimension.GirthBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedMetricDimension/GirthBound.lean) · 9 public theorems · 2 definitions · 730 lines

This module proves that every finite graph `G` containing a cycle (`¬ G.IsAcyclic`) satisfies the girth upper bound `G.mixedMetricDim ≤ Fintype.card V - G.girth + 3`, via the isometric and chordless embedding of any shortest cycle `Copy (cycleGraph G.girth) G`, and establishes equality (`G.mixedMetricDim = Fintype.card V - G.girth + 3`) across four distinct sharpness families:

1. Cycle graphs `SimpleGraph.cycleGraph n` (`3 ≤ n`),
2. Complete graphs `(⊤ : SimpleGraph V)` (`3 ≤ Fintype.card V`),
3. Complete bipartite graphs `SimpleGraph.completeBipartiteGraph α β` with `Fintype.card α = 2` and `2 ≤ Fintype.card β` (`K_{2, t}`), and
4. Connected graphs of order `3 ≤ Fintype.card V` in which every vertex possesses a maximal neighbor (`∀ v, ∃ u, G.IsMaximalNeighbor u v`).

**Main declarations**

- `SimpleGraph.edist_copy_cycleGraph_of_girth`: any shortest-cycle copy `φ : Copy (cycleGraph G.girth) G` is an isometric embedding.
- `SimpleGraph.adj_copy_cycleGraph_iff_of_girth`: any shortest-cycle copy is an induced subgraph.
- `SimpleGraph.mixedMetricDim_le_card_sub_girth_add_three`: `G.mixedMetricDim ≤ Fintype.card V - G.girth + 3` for every finite graph `G` with `¬ G.IsAcyclic`.
- `SimpleGraph.mixedMetricDim_eq_card_sub_girth_add_three_cycleGraph`, `SimpleGraph.mixedMetricDim_eq_card_sub_girth_add_three_top`, `SimpleGraph.girth_completeBipartiteGraph_of_two_le`, `SimpleGraph.mixedMetricDim_eq_card_sub_girth_add_three_completeBipartiteGraph_two`, `SimpleGraph.Connected.girth_eq_three_of_forall_exists_isMaximalNeighbor`, `SimpleGraph.Connected.mixedMetricDim_eq_card_sub_girth_add_three_of_isMaximalNeighbor`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for girth upper bound for mixed metric dimension via isometric shortest cycles and sharpness families. (9 declarations; Sedlar & Škrekovski 2021; Sedlar & Škrekovski 2021; Kelenc, Tratnik & Yero 2018)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Sedlar & Škrekovski 2021](https://doi.org/10.1016/j.dam.2021.05.004), *Mixed metric dimension of graphs with edge disjoint cycles*; [Sedlar & Škrekovski 2021](https://doi.org/10.1016/j.amc.2021.126238), *Extremal mixed metric dimension with respect to the cyclomatic number*; [Kelenc, Tratnik & Yero 2018](https://doi.org/10.1016/j.dam.2018.05.052), *Uniquely identifying the edges of a graph: The edge metric dimension*


### Exact Mixed Metric Dimension of Cycles, Complete Bipartite Graphs, Trees, and Grids

`PaperLib.Combinatorics.MixedMetricDimension.GraphFamilies` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedMetricDimension/GraphFamilies.lean) · 18 public theorems · 3 definitions · 1,062 lines

This module evaluates the exact mixed metric dimension of four fundamental families of graphs:

1. **Cycle graphs (`SimpleGraph.cycleGraph n`)**: for every `3 ≤ n`, `(cycleGraph n).mixedMetricDim = 3`, witnessed for `4 ≤ n` by the three-vertex basis `SimpleGraph.cycleMixedBasis n hn = {0, 1, (n + 1) / 2}`.
2. **Complete bipartite graphs (`SimpleGraph.completeBipartiteGraph α β`)**: for finite parts with `2 ≤ Fintype.card α` and `2 ≤ Fintype.card β`, the mixed metric dimension equals `Fintype.card α + Fintype.card β - 1` when `Fintype.card α = 2 ∨ Fintype.card β = 2`, and `Fintype.card α + Fintype.card β - 2` when `3 ≤ Fintype.card α` and `3 ≤ Fintype.card β`.
3. **Finite trees (`SimpleGraph.IsTree`)**: for every finite tree `G`, the set `G.leafSet` of degree-`1` leaves is a minimum mixed metric generator and `G.mixedMetricDim = G.leafFinset.card`.
4. **Cartesian grid graphs (`(pathGraph r).boxProd (pathGraph t)`)**: for `2 ≤ r` and `2 ≤ t`, the mixed metric dimension equals `3`, witnessed by the three-corner basis `SimpleGraph.gridMixedBasis r t hr ht = {(0, 0), (0, t - 1), (r - 1, 0)}`.

**Main declarations**

- `SimpleGraph.cycleMixedBasis`, `SimpleGraph.isMixedMetricGenerator_cycleMixedBasis`, `SimpleGraph.two_mul_dist_cycleGraph_le`, `SimpleGraph.exists_mem_cycleMixedBasis_two_mul_dist_add_one_lt`, `SimpleGraph.mixedMetricDim_cycleGraph`.
- `SimpleGraph.mixedMetricDim_completeBipartiteGraph`, `SimpleGraph.mixedMetricDim_completeBipartiteGraph_two_left`, `SimpleGraph.mixedMetricDim_completeBipartiteGraph_two_right`, `SimpleGraph.mixedMetricDim_completeBipartiteGraph_of_three_le`, `SimpleGraph.mixedMetricDim_completeBipartiteGraph_fin`.
- `SimpleGraph.IsTree.isMixedMetricGenerator_leafSet`, `SimpleGraph.IsTree.mixedMetricDim_eq_card_leafFinset`, `SimpleGraph.IsTree.mixedMetricDim_eq_ncard_leafSet`.
- `SimpleGraph.gridMixedBasis`, `SimpleGraph.isMixedMetricGenerator_gridMixedBasis`, `SimpleGraph.mixedMetricDim_boxProd_pathGraph`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for exact mixed metric dimension of cycles, complete bipartite graphs, trees, and grid graphs. (18 declarations; Chartrand, Eroh, Johnson & Oellermann 2000; Kelenc, Tratnik & Yero 2018; Raza, Liu & Qu 2019)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Balakrishnan & Ranganathan 2000](https://doi.org/10.1007/978-1-4419-8505-7), *A Textbook of Graph Theory*; [Chartrand, Eroh, Johnson & Oellermann 2000](https://doi.org/10.1016/s0166-218x(00)00198-0), *Resolvability in graphs and the metric dimension of a graph*; [Kelenc, Tratnik & Yero 2018](https://doi.org/10.1016/j.dam.2018.05.052), *Uniquely identifying the edges of a graph: The edge metric dimension*; [Raza, Liu & Qu 2019](https://doi.org/10.1109/access.2019.2961191), *On Mixed Metric Dimension of Rotationally Symmetric Graphs*


### Characterization of Graphs with Mixed Metric Dimension Two

`PaperLib.Combinatorics.MixedMetricDimension.PathCharacterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedMetricDimension/PathCharacterization.lean) · 6 public theorems · 1 definitions · 308 lines

This module proves that for a finite connected simple graph `G` on `V` (`2 ≤ Fintype.card V`), `G.mixedMetricDim = 2` holds if and only if `G` is isomorphic to the path graph `SimpleGraph.pathGraph (Fintype.card V)`.

**Main declarations**

- `SimpleGraph.pathEndpoints`: the two-element endpoint `Finset` `{0, n - 1}` of `pathGraph n` for `2 ≤ n`.
- `SimpleGraph.isMixedMetricGenerator_pathEndpoints`: `{0, n - 1}` is a mixed metric generator of `pathGraph n` for `2 ≤ n`.
- `SimpleGraph.mixedMetricDim_pathGraph`: `(pathGraph n).mixedMetricDim = 2` for `2 ≤ n`.
- `SimpleGraph.Connected.nonempty_iso_pathGraph_of_mixedMetricDim_eq_two`: every finite connected graph with `G.mixedMetricDim = 2` has `2 ≤ Fintype.card V` and is isomorphic to `pathGraph (Fintype.card V)`.
- `SimpleGraph.Connected.mixedMetricDim_eq_two_iff_nonempty_iso_pathGraph`: for any finite connected graph `G` with `2 ≤ Fintype.card V`, `G.mixedMetricDim = 2 ↔ Nonempty (G ≃g pathGraph |V|)`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for characterization of connected graphs with mixed metric dimension two as path graphs. (6 declarations; Chartrand, Eroh, Johnson & Oellermann 2000; Kelenc, Tratnik & Yero 2018; Sedlar & Škrekovski 2021)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Chartrand, Eroh, Johnson & Oellermann 2000](https://doi.org/10.1016/s0166-218x(00)00198-0), *Resolvability in graphs and the metric dimension of a graph*; [Kelenc, Tratnik & Yero 2018](https://doi.org/10.1016/j.dam.2018.05.052), *Uniquely identifying the edges of a graph: The edge metric dimension*; [Sedlar & Škrekovski 2021](https://doi.org/10.1016/j.dam.2021.05.004), *Mixed metric dimension of graphs with edge disjoint cycles*


### Polynomial-Time Graph Distances and $\mathrm{NP}$ Membership of Mixed Metric Dimension

`PaperLib.Combinatorics.MixedMetricDimension.PolyTimeVerification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MixedMetricDimension/PolyTimeVerification.lean) · 24 public theorems · 13 definitions · 877 lines

This module defines the decision instances and languages for the Mixed Metric Dimension Problem (`MDIM`), establishes deterministic polynomial-time graph connectivity and shortest-path vertex and vertex-edge distance algorithms via bounded Breadth-First Search, and proves $\mathrm{NP}$ membership for both `Computability.connectedMixedMetricDimLanguage` and `Computability.mixedMetricDimLanguage`.

**Main declarations**

- `Computability.MixedMetricDimInstance`, `Computability.encodeMixedMetricDim`, `Computability.encodeMixedMetricDim_injective`, `Computability.mixedMetricDimLanguage`, `Computability.connectedMixedMetricDimLanguage`, `Computability.yesWitnessMixedMetricDim`, `Computability.noWitnessMixedMetricDim`, `Computability.exists_mem_and_not_mem_mixedMetricDimLanguage`.
- `Computability.computableInPolyTime_numVertices_finGraph`, `Computability.finGraphBfs`, `Computability.isConnectedFinGraphBool`, `Computability.inP_connectedFinGraph`, `Computability.finGraphDist`, `Computability.finGraphDist_eq_dist`, `Computability.computableInPolyTime_finGraphDist`, `Computability.finGraphEdgeDist`, `Computability.finGraphEdgeDist_eq_edgeDist`, `Computability.computableInPolyTime_finGraphEdgeDist`.
- `Computability.connectedMixedMetricDimLanguage_inNP`, `Computability.mixedMetricDimLanguage_inNP`.

**Literature-linked results**

- *theorem, close match* — Theorems and lemmas for deterministic polynomial-time shortest-path vertex and vertex-edge distance verification and NP membership of MDIM. (24 declarations; Khuller, Raghavachari & Rosenfeld 1996; Kelenc, Tratnik & Yero 2018)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Khuller, Raghavachari & Rosenfeld 1996](https://doi.org/10.1016/0166-218x(95)00106-2), *Landmarks in graphs*; [Kelenc, Tratnik & Yero 2018](https://doi.org/10.1016/j.dam.2018.05.052), *Uniquely identifying the edges of a graph: The edge metric dimension*


