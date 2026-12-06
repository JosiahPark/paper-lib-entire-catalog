# Edge Connectivity

Area `PaperLib.Combinatorics.EdgeConnectivity` of DeepMind's PaperLib: 10 modules, 399 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CyclicEdgeConnectivity` | 36 | Cyclic Edge Cuts and Cyclic Edge Connectivity |
| `DiamBound` | 17 | Diameter Bounds for Global Edge Connectivity (Chartrand and Plesník–Znám) |
| `Mader` | 38 | Local and Upper Edge Connectivity, Cut-Tree Bridges, and Mader's Theorem |
| `MaximalEdgeConnectivity` | 29 | Maximal Edge-Connectivity, Minimal Edge-Cuts, Chartrand's Theorem, and Hamidoune's Lemma |
| `Orientation` | 24 | Strong Orientations of Graphs and Nash–Williams's Theorem |
| `RainbowCut` | 109 | Rainbow Cuts, Rainbow Disconnection Colorings, and Rainbow Disconnection Number |
| `RainbowExtremal` | 39 | Extremal Size Bounds for the Rainbow Disconnection Number |
| `SpanningTreePacking` | 48 | Edge-Cut Characterization, Crossing Edges, and the Nash-Williams--Tutte Theorem |
| `SplittingOff` | 13 | Mader's Lemma and Lovász's Even-Degree Splitting-Off |
| `TreeConnectivity` | 46 | Multigraph $m$-Tree-Connectivity and Fundamental Spanning-Tree Edge Exchange |

### Cyclic Edge Cuts and Cyclic Edge Connectivity

`PaperLib.Combinatorics.EdgeConnectivity.CyclicEdgeConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/CyclicEdgeConnectivity.lean) · 36 public theorems · 5 definitions · 644 lines

This module develops cyclic edge cuts and the cyclic edge connectivity invariant $\lambda_c(G) \in \mathbb{N} \cup \{\infty\}$ for canonical simple graphs `SimpleGraph V`:

1. **Cyclic edge cuts (`SimpleGraph.IsCyclicEdgeCut`)**: edge subsets `F ⊆ G.edgeSet` such that `G.deleteEdges F` has at least two distinct connected components that each fail to be acyclic, equivalently `G.deleteEdges F` contains two cycles in distinct connected components. Includes definitional/iff APIs, isomorphism invariance, and vanishing on subsingletons and acyclic graphs.
2. **Cyclic edge connectivity (`SimpleGraph.cyclicEdgeConnectivity`)**: the infimum in `ℕ∞` of `F.encard` over all cyclic edge cuts `F` of `G` (taking value `⊤` when no cyclic edge cut exists or all cyclic edge cuts are infinite), with upper-bound and threshold characterizations, finiteness equivalence, the unconditional bound `G.edgeConnectivity ≤ G.cyclicEdgeConnectivity`, isomorphism invariance, and `⊤` evaluation on subsingletons, `⊥`, and acyclic graphs.
3. **Finite order and degree criteria**: establishes `3 ≤ Nat.card V` for non-acyclic finite graphs, `6 ≤ Fintype.card V` for finite graphs admitting a cyclic edge cut (whence `G.cyclicEdgeConnectivity = ⊤` for `Fintype.card V ≤ 5`), `¬ H.IsAcyclic` for nonempty finite graphs of minimum degree at least `2`, and the cut criterion showing that `G.edgeBoundaryFinset S` is a cyclic edge cut whenever `S` and `Sᶜ` are nonempty and both induced subgraphs `G[S]` and `G[Sᶜ]` have minimum degree at least `2`.
4. **Concrete non-vacuity and sharpness witnesses**: verifies `cyclicEdgeConnectivity = ⊤` on `K₄`, `pathGraph 4`, and `cycleGraph 4` (contrasting `edgeConnectivity = 2`), constructs the barbell graph `SimpleGraph.twoTrianglesBridge` on `Fin 6` proving connectedness and `edgeConnectivity = cyclicEdgeConnectivity = 1`, and proves `cyclicEdgeConnectivity = 9` on `K₆` (contrasting `edgeConnectivity = 5`).

**Main declarations**

- `SimpleGraph.IsCyclicEdgeCut`, `SimpleGraph.isCyclicEdgeCut_def`, `SimpleGraph.isCyclicEdgeCut_iff`, `SimpleGraph.IsCyclicEdgeCut.subset_edgeSet`, `SimpleGraph.IsCyclicEdgeCut.nontrivial`, `SimpleGraph.isCyclicEdgeCut_iff_exists_isCycle`, `SimpleGraph.not_isCyclicEdgeCut_of_subsingleton`, `SimpleGraph.IsAcyclic.not_isCyclicEdgeCut`, `SimpleGraph.not_isCyclicEdgeCut_bot`, `SimpleGraph.Iso.isCyclicEdgeCut_iff`.
- `SimpleGraph.cyclicEdgeConnectivity`, `SimpleGraph.cyclicEdgeConnectivity_def`, `SimpleGraph.cyclicEdgeConnectivity_le_of_isCyclicEdgeCut`, `SimpleGraph.cyclicEdgeConnectivity_le_card_of_isCyclicEdgeCut`, `SimpleGraph.le_cyclicEdgeConnectivity_iff`, `SimpleGraph.cyclicEdgeConnectivity_lt_top_iff_exists`, `SimpleGraph.edgeConnectivity_le_cyclicEdgeConnectivity`, `SimpleGraph.Iso.cyclicEdgeConnectivity_eq`, `SimpleGraph.IsAcyclic.cyclicEdgeConnectivity_eq_top`, `SimpleGraph.cyclicEdgeConnectivity_eq_top_of_subsingleton`, `SimpleGraph.cyclicEdgeConnectivity_bot`.
- `SimpleGraph.three_le_natCard_of_not_isAcyclic`, `SimpleGraph.six_le_card_of_isCyclicEdgeCut`, `SimpleGraph.cyclicEdgeConnectivity_eq_top_of_card_le_five`, `SimpleGraph.not_isAcyclic_of_two_le_degree`, `SimpleGraph.isCyclicEdgeCut_edgeBoundaryFinset_of_two_le_degree`, `SimpleGraph.cyclicEdgeConnectivity_le_card_edgeBoundaryFinset`.
- `SimpleGraph.cyclicEdgeConnectivity_top_fin_four`, `SimpleGraph.cyclicEdgeConnectivity_pathGraph_four`, `SimpleGraph.cyclicEdgeConnectivity_cycleGraph_four`, `SimpleGraph.edgeConnectivity_cycleGraph_four_eq_two`, `SimpleGraph.twoTrianglesBridge`, `SimpleGraph.twoTrianglesBridge_def`, `SimpleGraph.twoTrianglesBridge_adj`, `SimpleGraph.connected_twoTrianglesBridge`, `SimpleGraph.edgeConnectivity_twoTrianglesBridge`, `SimpleGraph.cyclicEdgeConnectivity_twoTrianglesBridge`, `SimpleGraph.edgeConnectivity_top_fin_six`, `SimpleGraph.cyclicEdgeConnectivity_top_fin_six`.

**Literature-linked results**

- *theorem, close match* — Equivalence with two cyclic components, bound lambda(G) &lt;= lambda_c(G), finiteness threshold |V| >= 6, minimum-degree cut criteria, and separation witnesses. (36 declarations; Lou & Holton 1993; Esfahanian & Hakimi 1988)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Lou & Holton 1993](https://doi.org/10.1016/0012-365x(93)90229-m), *Lower bound of cyclic edge connectivity for n-extendability of regular graphs*; [Esfahanian & Hakimi 1988](https://doi.org/10.1016/0020-0190(88)90025-7), *On computing a conditional edge-connectivity of a graph*


### Diameter Bounds for Global Edge Connectivity (Chartrand and Plesník–Znám)

`PaperLib.Combinatorics.EdgeConnectivity.DiamBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/DiamBound.lean) · 17 public theorems · 3 definitions · 1,198 lines

This module establishes the classical diameter criteria guaranteeing that the global edge connectivity of a finite simple graph equals its minimum degree:

1. **Chartrand's theorem (1966)**: every finite nontrivial simple graph `G` with `G.ediam ≤ 2` (or connected with `G.diam ≤ 2`) satisfies `G.edgeConnectivity = G.minDegree`.
2. **Plesník–Znám's theorem (1989)**: every finite nontrivial bipartite simple graph `G` with `G.ediam ≤ 3` (or connected bipartite with `G.diam ≤ 3`) satisfies `G.edgeConnectivity = G.minDegree`.
3. **Concrete witnesses and sharpness counterexamples**:
- boundary equality witnesses on `cycleGraph 5` (`ediam = 2`), `cycleGraph 4` (`ediam = 2`, bipartite), and `cycleGraph 6` (`ediam = 3`, bipartite);
- `SimpleGraph.twoTrianglesBridgeGraph` on `Fin 6` (two triangles joined by a bridge), witnessing `ediam = 3`, `minDegree = 2`, `edgeConnectivity = 1`, and non-bipartiteness, showing that `ediam ≤ 2` in Chartrand's theorem and bipartiteness in Plesník–Znám's theorem are sharp;
- `SimpleGraph.bipartiteDiamFourGraph` on `Fin 12` (two copies of `K_{3,3} - e` joined by two crossing edges), witnessing bipartiteness, `ediam = 4`, `minDegree = 3`, and `edgeConnectivity = 2`, showing that `ediam ≤ 3` in Plesník–Znám's theorem is sharp.

**Main declarations**

- `SimpleGraph.edgeConnectivity_eq_minDegree_of_ediam_le_two`, `SimpleGraph.toNat_edgeConnectivity_eq_minDegree_of_ediam_le_two`, `SimpleGraph.Connected.edgeConnectivity_eq_minDegree_of_diam_le_two`, `SimpleGraph.Connected.toNat_edgeConnectivity_eq_minDegree_of_diam_le_two`.
- `SimpleGraph.IsBipartite.edgeConnectivity_eq_minDegree_of_ediam_le_three`, `SimpleGraph.IsBipartite.toNat_edgeConnectivity_eq_minDegree_of_ediam_le_three`, `SimpleGraph.Connected.edgeConnectivity_eq_minDegree_of_isBipartite_of_diam_le_three`, `SimpleGraph.Connected.toNat_edgeConnectivity_eq_minDegree_of_isBipartite_of_diam_le_three`.
- `SimpleGraph.edgeConnectivity_cycleGraph_five`, `SimpleGraph.edgeConnectivity_cycleGraph_four`, `SimpleGraph.edgeConnectivity_cycleGraph_six`, `SimpleGraph.twoTrianglesBridgeGraph`, `SimpleGraph.chartrand_sharpness_twoTrianglesBridgeGraph`, `SimpleGraph.bipartiteDiamFourGraph`, `SimpleGraph.plesnikZnam_sharpness_bipartiteDiamFourGraph`.

**Literature-linked results**

- *theorem, close match* — Chartrand's theorem for diameter at most 2, Plesnik-Znam's theorem for bipartite graphs of diameter at most 3, cycle boundary witnesses, and sharpness counterexamples. (17 declarations; Chartrand 1966; Hellwig & Volkmann 2008; Dankelmann & Volkmann 1997)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand 1966](https://doi.org/10.1137/0114065), *A Graph-Theoretic Approach to a Communications Problem*; [Hellwig & Volkmann 2008](https://doi.org/10.1016/j.disc.2007.06.035), *Maximally edge-connected and vertex-connected graphs and digraphs: A survey*; [Dankelmann & Volkmann 1997](https://doi.org/10.1002/(sici)1097-0118(199709)26:1<27::aid-jgt4>3.0.co;2-j), *Degree sequence conditions for maximally edge-connected graphs and digraphs*


### Local and Upper Edge Connectivity, Cut-Tree Bridges, and Mader's Theorem

`PaperLib.Combinatorics.EdgeConnectivity.Mader` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/Mader.lean) · 38 public theorems · 6 definitions · 1,348 lines

Flags: 1 formalization caveat

This module develops local edge reachability `SimpleGraph.edgeReachability`, upper edge connectivity `SimpleGraph.upperEdgeConnectivity`, their bridges to Layer 2 multigraph edge reachability and Gomory–Hu cut trees, the degree-deficiency sum `SimpleGraph.degreeDeficiencySum`, and Mader's theorem bounding the number of edges of a graph with bounded upper edge connectivity, together with concrete separation and sharpness witnesses.

**Main declarations**

- `SimpleGraph.edgeReachability`: local edge connectivity `λ(u, v) : ℕ∞` between two vertices `u` and `v`, defined as the supremum of natural thresholds `k` at which `u` and `v` are `k`-edge-reachable.
- `SimpleGraph.edgeReachability_def`, `SimpleGraph.isEdgeReachable_iff_le_edgeReachability`, `SimpleGraph.isEdgeReachable_enat_iff_le_edgeReachability`, `SimpleGraph.edgeReachability_comm`, `SimpleGraph.edgeReachability_self`, `SimpleGraph.edgeReachability_mono`, `SimpleGraph.edgeReachability_le_degree`, `SimpleGraph.edgeConnectivity_eq_iInf_edgeReachability`, `SimpleGraph.edgeConnectivity_le_edgeReachability`, `SimpleGraph.Iso.isEdgeReachable_iff`, `SimpleGraph.Iso.edgeReachability_eq`, `SimpleGraph.edgeReachability_ofSimpleGraph`: core API and Layer 2 multigraph bridge.
- `SimpleGraph.upperEdgeConnectivity`: upper edge connectivity `λ⁺(G) : ℕ∞`, the supremum of `G.edgeReachability u v` over all pairs of distinct vertices `u ≠ v`.
- `SimpleGraph.upperEdgeConnectivity_def`, `SimpleGraph.upperEdgeConnectivity_eq_zero_of_subsingleton`, `SimpleGraph.edgeReachability_le_upperEdgeConnectivity`, `SimpleGraph.le_upperEdgeConnectivity_iff_exists_isEdgeReachable`, `SimpleGraph.le_upperEdgeConnectivity_iff_exists_isEdgeReachable_of_nontrivial`, `SimpleGraph.upperEdgeConnectivity_le_maxDegree`, `SimpleGraph.edgeConnectivity_le_upperEdgeConnectivity`, `SimpleGraph.upperEdgeConnectivity_mono`, `SimpleGraph.Iso.upperEdgeConnectivity_eq`, `SimpleGraph.upperEdgeConnectivity_top`, `SimpleGraph.upperEdgeConnectivity_bot`: core API, monotonicity, isomorphism invariance, and extremal evaluations.
- `SimpleGraph.unitPairCapacity`, `SimpleGraph.unitPairCapacity_def`, `SimpleGraph.edgeCutCapacity_one_ofSimpleGraph_eq_pairCutCapacity`, `SimpleGraph.edgeReachability_eq_pairMinimumValue`, `SimpleGraph.edgeReachability_le_iff_pairMinimumValue_le`, `SimpleGraph.exists_cutTree_edgeReachability`: bridge from `SimpleGraph.edgeReachability` to `TauCeti.TerminalCut.pairMinimumValue` and Gomory–Hu cut trees (`TauCeti.TerminalCut.IsCutTree`).
- `SimpleGraph.degreeDeficiencySum`, `SimpleGraph.degreeDeficiencySum_def`, `SimpleGraph.degreeDeficiencySum_eq_sum_filter`, `SimpleGraph.degreeDeficiencySum_zero`, `SimpleGraph.add_degreeDeficiencySum_eq_sum_max`: the degree-deficiency sum `σ_k(G) = ∑_{d(x) ≤ k} (k - d(x))` and its identity `2 |E(G)| + σ_k(G) = ∑_x max(k, d(x))`.
- `SimpleGraph.sum_max_degree_le_of_upperEdgeConnectivity_le`, `SimpleGraph.le_upperEdgeConnectivity_of_degreeDeficiencySum`, `SimpleGraph.le_upperEdgeConnectivity_of_mul_lt_two_mul_card_edgeFinset`, `SimpleGraph.le_upperEdgeConnectivity_of_degreeDeficiencySum_rat`: Mader's theorem in contrapositive, integer, edge-only, and rational (`ℚ`) forms.
- `SimpleGraph.upperEdgeConnectivity_top_fin_four`, `SimpleGraph.upperEdgeConnectivity_cycleGraph_four`, `SimpleGraph.edgeConnectivity_pathGraph_three`, `SimpleGraph.upperEdgeConnectivity_pathGraph_three`, `SimpleGraph.upperEdgeConnectivity_bot_fin_three`, `SimpleGraph.chordedCycleFourGraph`, `SimpleGraph.mader_sharpness_cycleGraph_four_and_chordedCycleFourGraph`: non-vacuity and sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Bridges between local edge reachability and cut trees, global vs upper edge connectivity, Mader's theorem bounding edge count from upper edge connectivity, and witnesses. (38 declarations; Nagamochi & Ibaraki 1992; Frank 1992; Gusfield 1983)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Lovász 2007](https://doi.org/10.1090/chel/361), *Combinatorial Problems and Exercises*; [Nagamochi & Ibaraki 1992](https://doi.org/10.1137/0405004), *Computing Edge-Connectivity in Multigraphs and Capacitated Graphs*; [Frank 1992](https://doi.org/10.1137/0405003), *Augmenting Graphs to Meet Edge-Connectivity Requirements*; [Jackson 1988](https://doi.org/10.1002/jgt.3190120314), *Some remarks on Arc-connectivity, vertex splitting, and orientation in graphs and digraphs*; [Gusfield 1983](https://doi.org/10.1016/0020-0190(83)90031-5), *Connectivity and edge-disjoint spanning trees*


### Maximal Edge-Connectivity, Minimal Edge-Cuts, Chartrand's Theorem, and Hamidoune's Lemma

`PaperLib.Combinatorics.EdgeConnectivity.MaximalEdgeConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/MaximalEdgeConnectivity.lean) · 29 public theorems · 6 definitions · 694 lines

This module develops maximal edge-connectivity, edge-cuts and minimal/minimum edge-cuts on `SimpleGraph V`, Chartrand's degree condition (1966), and Hamidoune's interior-vertex lemma (1980) for minimal edge-cuts, together with concrete sharpness witnesses:

1. **Maximal edge-connectivity (`SimpleGraph.IsMaximallyEdgeConnected`)**: the property `G.IsEdgeConnected G.minDegree`, equivalent to `G.edgeConnectivity = G.minDegree` whenever `Nontrivial V` (and unconditionally true on `Subsingleton V`), together with isomorphism invariance.
2. **Edge-cuts and minimal edge-cuts (`SimpleGraph.IsEdgeCut`, `SimpleGraph.IsMinimalEdgeCut`, `SimpleGraph.IsMinEdgeCut`)**: characterization of `k`-edge-connectivity via edge-cuts, existence of finite minimum edge-cuts on nontrivial finite graphs, and the exact two-component partition theorem for minimal edge-cuts of connected graphs.
3. **Chartrand's Theorem (1966)**: every finite graph with `Fintype.card V ≤ 2 * G.minDegree + 1` is maximally edge-connected (equivalently `δ(G) ≥ (n - 1) / 2` over `ℝ`).
4. **Hamidoune's Lemma (1980) for minimal edge-cuts**: if `G` is a finite connected graph and `S` is a minimal edge-cut (or more generally, every edge of `S` touching component `C` leaves `C`) with `S.card < G.minDegree`, then every component of `G - S` contains an interior vertex incident with no edge in `S`.
5. **Non-vacuity and sharpness witnesses**: `(cycleGraph 4).IsMaximallyEdgeConnected`, a `Fin 6` two-triangle bridge witness (`δ = 2`, `λ = 1`, `n = 2δ + 2 = 6`) showing sharpness of Chartrand's theorem, and a `Fin 10` non-minimal edge-cut witness (`S.card = 3 < 4 = δ`) having a component with zero interior vertices, showing sharpness of the minimality hypothesis in Hamidoune's lemma.

**Main declarations**

- `SimpleGraph.IsMaximallyEdgeConnected`, `SimpleGraph.isMaximallyEdgeConnected_def`, `SimpleGraph.isMaximallyEdgeConnected_iff`, `SimpleGraph.isMaximallyEdgeConnected_iff_le_edgeConnectivity`, `SimpleGraph.isMaximallyEdgeConnected_iff_edgeConnectivity_eq`, `SimpleGraph.IsMaximallyEdgeConnected.of_subsingleton`, `SimpleGraph.IsMaximallyEdgeConnected.nontrivial_of_not`, `SimpleGraph.not_isMaximallyEdgeConnected_iff`, `SimpleGraph.Iso.isMaximallyEdgeConnected_iff`.
- `SimpleGraph.IsEdgeCut`, `SimpleGraph.isEdgeCut_def`, `SimpleGraph.isEdgeCut_iff`, `SimpleGraph.IsMinimalEdgeCut`, `SimpleGraph.isMinimalEdgeCut_def`, `SimpleGraph.isMinimalEdgeCut_iff`, `SimpleGraph.IsMinimalEdgeCut.isEdgeCut`, `SimpleGraph.IsMinEdgeCut`, `SimpleGraph.isMinEdgeCut_def`, `SimpleGraph.isMinEdgeCut_iff`, `SimpleGraph.IsMinEdgeCut.isEdgeCut`, `SimpleGraph.IsMinEdgeCut.isMinimalEdgeCut`, `SimpleGraph.IsEdgeCut.nonempty_of_connected`, `SimpleGraph.isEdgeConnected_iff_forall_isEdgeCut`, `SimpleGraph.exists_isMinEdgeCut_encard_eq_edgeConnectivity`, `SimpleGraph.Connected.two_component_of_isMinimalEdgeCut`, `SimpleGraph.Connected.two_component_finset_of_isMinimalEdgeCut`.
- `SimpleGraph.isMaximallyEdgeConnected_of_card_le_two_mul_minDegree_add_one`, `SimpleGraph.edgeConnectivity_eq_minDegree_of_card_le_two_mul_minDegree_add_one`.
- `SimpleGraph.exists_interior_vertex_of_edgeBoundaryFinset_subset`, `SimpleGraph.Connected.exists_interior_vertex_of_isMinimalEdgeCut_lt_minDegree`.
- `SimpleGraph.isMaximallyEdgeConnected_cycleGraph_four`, `SimpleGraph.not_isMaximallyEdgeConnected_twoTriangleBridge_fin6`, `SimpleGraph.exists_isEdgeCut_no_interior_vertex_fin10`.

**Literature-linked results**

- *theorem, close match* — Two-component decomposition of minimal edge cuts, Chartrand's minimum-degree theorem n &lt;= 2 delta + 1, Hamidoune's interior-vertex lemma, and sharpness witnesses. (27 declarations; Chartrand 1966; Hamidoune 1981; Hellwig & Volkmann 2008)

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Chartrand 1966](https://doi.org/10.1137/0114065), *A Graph-Theoretic Approach to a Communications Problem*; [Hamidoune 1981](https://doi.org/10.1016/0095-8956(81)90085-x), *Quelques problèmes de connexité dans les graphes orientés*; [Hellwig & Volkmann 2008](https://doi.org/10.1016/j.disc.2007.06.035), *Maximally edge-connected and vertex-connected graphs and digraphs: A survey*


### Strong Orientations of Graphs and Nash–Williams's Theorem

`PaperLib.Combinatorics.EdgeConnectivity.Orientation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/Orientation.lean) · 24 public theorems · 0 definitions · 1,329 lines

This module proves Nash–Williams's strong orientation theorem (1960) for finite multigraphs and simple graphs: a finite graph admits a `k`-arc-strong orientation if and only if it is `(2 * k)`-edge-connected.

**Main declarations**

- `Graph.Orientation.isEdgeReachable_two_mul_of_isArcReachable`: local `(2 * k)`-edge-reachability from mutual `k`-arc-reachability, without finiteness hypotheses.
- `Graph.Orientation.isEdgeConnected_two_mul_of_isArcStrong`: converse direction of Nash–Williams's theorem without finiteness hypotheses.
- `Graph.Orientation.isArcStrong_iff_forall_cut`, `Graph.Orientation.isArcStrong_iff_forall_finset_cut`, `Graph.Orientation.isArcStrong_iff_forall_cut_out_in`: cut characterizations of `k`-arc-strength for orientations of finite multigraphs.
- `Sym2.exists_directedWeight_of_le_pairCutCapacity`: weight-level Nash–Williams decomposition.
- `Graph.IsEdgeConnected.le_pairCutCapacity_pairCapacity`, `Graph.exists_isArcStrong_orientation_of_isEdgeConnected`, `Graph.exists_isArcStrong_orientation_iff`: **Nash–Williams's orientation theorem** for finite multigraphs, and `Graph.exists_stronglyConnected_orientation_of_isEdgeConnected_two` at `k = 1`.
- `Graph.Orientation.isArcReachable_orientedQuiver_iff`, `Graph.Orientation.isArcStrong_orientedQuiver_iff`: transport of `k`-arc-reachability and `k`-arc-strength to `TauCeti.DoubledQuiver.OrientedQuiver`.
- `SimpleGraph.exists_isArcStrong_graphOrientation_iff`, `SimpleGraph.exists_isArcStrong_orientation_of_isEdgeConnected`, `SimpleGraph.exists_isArcStrong_orientation_iff`, `SimpleGraph.exists_stronglyConnected_orientation_of_isEdgeConnected_two`: **Nash–Williams's orientation theorem** for finite simple graphs.
- Non-vacuity and sharpness witnesses: `SimpleGraph.exists_isArcStrong_orientation_top_fin_five`, `SimpleGraph.exists_isArcStrong_orientation_top_fin_four`, `SimpleGraph.not_exists_isArcStrong_two_orientation_top_fin_four`, `SimpleGraph.exists_isArcStrong_orientation_cycleGraph_four`, `SimpleGraph.not_exists_isArcStrong_two_orientation_cycleGraph_four`, `SimpleGraph.not_exists_isArcStrong_one_orientation_pathGraph_three`, `SimpleGraph.exists_isArcStrong_zero_and_not_one_bot_fin_two`, `Graph.exists_isArcStrong_two_and_not_three_banana_four`.

**Literature-linked results**

- *theorem, close match* — Nash-Williams's strong orientation theorem characterizing 2k-edge-connected finite multigraphs and simple graphs as admitting k-arc-strong orientations, recovering Robbins' theorem at k = 1. (24 declarations; Nash-Williams 1960; Robbins 1939; Frank 1992)

**Sources**: [Lovász 2007](https://doi.org/10.1090/chel/361), *Combinatorial Problems and Exercises*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Nash-Williams 1960](https://doi.org/10.4153/cjm-1960-049-6), *On Orientations, Connectivity and Odd-Vertex-Pairings in Finite Graphs*; [Robbins 1939](https://doi.org/10.2307/2303897), *A Theorem on Graphs, with an Application to a Problem of Traffic Control*; [Frank 1992](https://doi.org/10.1137/0405003), *Augmenting Graphs to Meet Edge-Connectivity Requirements*


### Rainbow Cuts, Rainbow Disconnection Colorings, and Rainbow Disconnection Number

`PaperLib.Combinatorics.EdgeConnectivity.RainbowCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/RainbowCut.lean) · 109 public theorems · 6 definitions · 1,185 lines

This module develops rainbow edge sets, rainbow edge cuts, rainbow disconnection colorings, and the rainbow disconnection number $\mathrm{rd}(G)$ of simple graphs (`SimpleGraph V`), built on Mathlib's `SimpleGraph.EdgeLabeling` (`G.edgeSet → α`), `SimpleGraph.lineGraph`, Mathlib's edge connectivity, and PaperLib's Mader-type edge connectivity API (`SimpleGraph.edgeConnectivity`, `SimpleGraph.edgeReachability`, `SimpleGraph.upperEdgeConnectivity`):

1. **Rainbow edge sets (`PaperLib.SimpleGraph.IsRainbowSet`)**: `c` is injective on edges of `G` in `F`, with monotonicity, injective relabeling, subgraph/isomorphism transport, cardinality bounds, and incidence-set rainbow-ness for proper edge colorings.
2. **Rainbow cuts (`PaperLib.SimpleGraph.IsRainbowCut`)**: `F ⊆ G.edgeSet` separating `u` and `v` and rainbow under `c`, with symmetry, local edge-reachability lower bound `G.edgeReachability u v ≤ F.encard`, subgraph/isomorphism transport, incidence-set cuts, and size-`≤ 1` cuts in acyclic graphs.
3. **Rainbow disconnection colorings (`PaperLib.SimpleGraph.IsRainbowDisconnectionColoring`)**: every pair `u ≠ v` admits a rainbow cut, with finite-cut equivalences, all-but-one-vertex incidence criterion, and implications from proper edge colorings and acyclicity.
4. **Rainbow disconnection number (`PaperLib.SimpleGraph.IsKRainbowDisconnectionColorable`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber`)**: `ℕ∞`-valued infimum $\mathrm{rd}(G) = \inf \{k \in \mathbb{N} \mid G \text{ is } k\text{-rainbow-disconnection-colorable}\}$, with threshold equivalences, monotonicity, isomorphism invariance, $\mathrm{rd}(G) = 0 \iff G = \bot$, and $\mathrm{rd}(G) \le 1 \iff G.\mathrm{IsAcyclic}$.
5. **Connectivity, chromatic-index, Mader, and tree bounds**: proves $\lambda(G) \le \lambda^+(G) \le \mathrm{rd}(G) \le \chi'(G) \le \Delta(G) + 1$, $\mathrm{rd}(G) = 1 \iff G.\mathrm{IsTree}$ for nontrivial connected graphs, and the Mader bound $2 |E(G)| \le (k + 1)(|V| - 1)$ whenever $\mathrm{rd}(G) \le k$ and $k + 1 \le |V|$.
6. **Extension/lifting lemmas and complete graphs**: proves the finite edge-addition bound $\mathrm{rd}(G) \le \mathrm{rd}(H) + |E(G) \setminus E(H)|$, the connected minimum-size bound $|V| + k - 2 \le |E(G)|$ for $k \le \mathrm{rd}(G)$, missing-color cone and fresh-color single-extra-edge lifting lemmas, and $\mathrm{rd}(K_n) = n - 1$ for every finite vertex type.
7. **Exact evaluations and `[Nontrivial]` witnesses**: `⊥` (`Fin 2`), `pathGraph 3`, $K_2$, $K_3$ (with $\mathrm{rd}(K_3) = 2 < 3 = \chi'(K_3)$), $K_4$, and positive/negative separations.

**Main declarations**

- `PaperLib.SimpleGraph.IsRainbowSet`, `PaperLib.SimpleGraph.isRainbowSet_def`, `PaperLib.SimpleGraph.isRainbowSet_iff`, `PaperLib.SimpleGraph.isRainbowSet_iff_forall`, `PaperLib.SimpleGraph.IsRainbowSet.mono`, `PaperLib.SimpleGraph.IsRainbowSet.encard_le_card`, `PaperLib.SimpleGraph.IsRainbowSet.finite_of_subset`, `PaperLib.SimpleGraph.IsRainbowSet.ncard_le_card`, `PaperLib.SimpleGraph.IsProperEdgeColoring.isRainbowSet_incidenceSet`
- `PaperLib.SimpleGraph.IsRainbowCut`, `PaperLib.SimpleGraph.isRainbowCut_def`, `PaperLib.SimpleGraph.isRainbowCut_iff`, `PaperLib.SimpleGraph.IsRainbowCut.ne`, `PaperLib.SimpleGraph.IsRainbowCut.symm`, `PaperLib.SimpleGraph.IsRainbowCut.edgeReachability_le`, `PaperLib.SimpleGraph.IsRainbowCut.edgeReachability_le_card`, `PaperLib.SimpleGraph.isRainbowCut_incidenceSet_of_isRainbowSet`, `PaperLib.SimpleGraph.IsProperEdgeColoring.isRainbowCut_incidenceSet`, `PaperLib.SimpleGraph.IsAcyclic.exists_isRainbowCut`
- `PaperLib.SimpleGraph.IsRainbowDisconnectionColoring`, `PaperLib.SimpleGraph.isRainbowDisconnectionColoring_def`, `PaperLib.SimpleGraph.isRainbowDisconnectionColoring_iff`, `PaperLib.SimpleGraph.isRainbowDisconnectionColoring_iff_finset`, `PaperLib.SimpleGraph.isRainbowDisconnectionColoring_of_forall_ne_isRainbowSet_incidenceSet`, `PaperLib.SimpleGraph.IsProperEdgeColoring.isRainbowDisconnectionColoring`, `PaperLib.SimpleGraph.IsAcyclic.isRainbowDisconnectionColoring`
- `PaperLib.SimpleGraph.IsKRainbowDisconnectionColorable`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_le_iff_isKRainbowDisconnectionColorable`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_eq_add_one_iff`, `PaperLib.SimpleGraph.isKRainbowDisconnectionColorable_zero_iff`, `PaperLib.SimpleGraph.isKRainbowDisconnectionColorable_one_iff`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_mono`, `PaperLib.SimpleGraph.Iso.rainbowDisconnectionNumber_eq`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_le_ncard_edgeSet`
- `PaperLib.SimpleGraph.upperEdgeConnectivity_le_rainbowDisconnectionNumber`, `PaperLib.SimpleGraph.edgeConnectivity_le_rainbowDisconnectionNumber`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_le_chromaticNumber_lineGraph`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_le_maxDegree_add_one`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_bounds`, `PaperLib.SimpleGraph.two_mul_card_edgeFinset_le_of_rainbowDisconnectionNumber_le`, `PaperLib.SimpleGraph.ncard_edgeSet_le_of_rainbowDisconnectionNumber_le`, `PaperLib.SimpleGraph.isTree_iff_connected_and_rainbowDisconnectionNumber_le_one`, `PaperLib.SimpleGraph.Connected.rainbowDisconnectionNumber_eq_one_iff`
- `PaperLib.SimpleGraph.rainbowDisconnectionNumber_le_add_ncard_sdiff`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_sup_edge_le`, `PaperLib.SimpleGraph.isRainbowDisconnectionColoring_of_isProperEdgeColoring_cone`, `PaperLib.SimpleGraph.isKRainbowDisconnectionColorable_of_le_of_degree_lt`, `PaperLib.SimpleGraph.isKRainbowDisconnectionColorable_succ_of_le_of_subsingleton`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_top`, `PaperLib.SimpleGraph.Connected.card_add_sub_two_le_ncard_edgeSet_of_le_rainbowDisconnectionNumber`
- `PaperLib.SimpleGraph.rainbowDisconnectionNumber_bot_fin_two`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_pathGraph_three`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_top_fin_two`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_top_fin_three`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_lt_chromaticNumber_lineGraph_top_fin_three`, `PaperLib.SimpleGraph.rainbowDisconnectionNumber_top_fin_four`, `PaperLib.SimpleGraph.exists_nontrivial_isRainbowSet_separation`, `PaperLib.SimpleGraph.exists_nontrivial_isRainbowCut_separation`, `PaperLib.SimpleGraph.exists_nontrivial_isRainbowDisconnectionColoring_separation`

**Literature-linked results**

- *theorem, close match* — Lower bounds via local and upper edge connectivity lambda^+(G) &lt;= rd(G), upper bounds via chromatic index and acyclicity, and exact evaluations on small graphs. (109 declarations; Chartrand, Devereaux, Haynes et al. 2018; Chartrand, Okamoto & Zhang 2009)

**Sources**: [Li & Sun 2012](https://doi.org/10.1007/978-1-4614-3119-0), *Rainbow Connections of Graphs*; [Chartrand & Zhang 2008](https://doi.org/10.1201/9780429438868), *Chromatic Graph Theory*; [Chartrand, Devereaux, Haynes et al. 2018](https://doi.org/10.7151/dmgt.2061), *Rainbow disconnection in graphs*; [Chartrand, Okamoto & Zhang 2009](https://doi.org/10.1002/net.20339), *Rainbow trees in graphs and generalized connectivity*


### Extremal Size Bounds for the Rainbow Disconnection Number

`PaperLib.Combinatorics.EdgeConnectivity.RainbowExtremal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/RainbowExtremal.lean) · 39 public theorems · 3 definitions · 1,035 lines

This module establishes the extremal edge-count bounds for the rainbow disconnection number $\mathrm{rd}(G)$ of finite simple graphs (`SimpleGraph V`), building on `PaperLib.Combinatorics.EdgeConnectivity.RainbowCut`, `PaperLib.Combinatorics.EdgeConnectivity.Mader`, and the round-robin $1$-factorization in `PaperLib.Combinatorics.EdgeColoring.Factorization`:

1. **Spanning-tree upper bound**: for any finite connected simple graph `G` on `V`, $\mathrm{rd}(G) + |V| \le |E(G)| + 2$, equivalently $\mathrm{rd}(G) \le |E(G)| - |V| + 2$.
2. **Minimum size of connected graphs with prescribed $\mathrm{rd}(G)$**: constructs the explicit extremal graph `SimpleGraph.minSizeRainbowDisconnectionGraph n k` on `Fin n` (for `1 ≤ k ≤ n - 1`), verifies connectedness, size `n + k - 2`, and `rd = k`, and establishes the polymorphic `IsLeast` and `sInf` characterizations over any `[Fintype V]` for both `rd(G) = k` and `k ≤ rd(G)`.
3. **Universal Mader upper bound**: removes the cardinality guard `k + 1 ≤ |V|` from the Mader size bound, proving `G.edgeSet.ncard ≤ (k + 1) * (Fintype.card V - 1) / 2` (and its `edgeFinset` counterpart) for every finite simple graph `G` and every `k : ℕ` with `G.rainbowDisconnectionNumber ≤ k`.
4. **Cone graphs and maximum size of odd-order connected graphs with prescribed $\mathrm{rd}(G)$**: defines `SimpleGraph.coneGraph H : SimpleGraph (Option V)` (adjoining apex `none` adjacent to every `some x`), proves connectedness, exact edge count `H.edgeSet.ncard + Fintype.card V`, and the upper bound `rd(coneGraph H) ≤ k` whenever `H.lineGraph.Colorable (k - 1)` (`1 ≤ k`). Specializing to the union `SimpleGraph.roundRobinPartialGraph m r` of `r` round-robin $1$-factors on `Option (ZMod (2 * m + 1))` establishes the exact maximum size `(k + 1) * (Fintype.card V - 1) / 2` (in `IsGreatest` and `sSup` form for both `rd(G) = k` and `rd(G) ≤ k`) over every finite vertex type `V` of odd cardinality with `1 ≤ k ≤ |V| - 1`.
5. **Non-vacuity and sharpness witnesses**: concrete evaluations on `Fin 4` (`minSizeRainbowDisconnectionGraph 4 2` with `rd = 2`, size `4`) and `Fin 5` (odd-order maximum-size witness at `n = 5`, `k = 2` with `rd = 2`, size `6`).

**Main declarations**

- `SimpleGraph.Connected.rainbowDisconnectionNumber_add_card_le`, `SimpleGraph.Connected.rainbowDisconnectionNumber_le_ncard_edgeSet_sub_card_add_two`, `SimpleGraph.Connected.rainbowDisconnectionNumber_le_ncard_edgeSet_add_two_sub_card`
- `SimpleGraph.minSizeRainbowDisconnectionGraph`, `SimpleGraph.minSizeRainbowDisconnectionGraph_def`, `SimpleGraph.minSizeRainbowDisconnectionGraph_adj`, `SimpleGraph.connected_minSizeRainbowDisconnectionGraph`, `SimpleGraph.ncard_edgeSet_minSizeRainbowDisconnectionGraph`, `SimpleGraph.rainbowDisconnectionNumber_minSizeRainbowDisconnectionGraph`, `SimpleGraph.exists_connected_rainbowDisconnectionNumber_and_ncard_edgeSet_eq_min`, `SimpleGraph.isLeast_ncard_edgeSet_rainbowDisconnectionNumber_eq`, `SimpleGraph.sInf_ncard_edgeSet_rainbowDisconnectionNumber_eq`, `SimpleGraph.isLeast_ncard_edgeSet_le_rainbowDisconnectionNumber`, `SimpleGraph.sInf_ncard_edgeSet_le_rainbowDisconnectionNumber_eq`
- `SimpleGraph.two_mul_card_edgeFinset_le_of_rainbowDisconnectionNumber_le_universal`, `SimpleGraph.card_edgeFinset_le_div_two_of_rainbowDisconnectionNumber_le`, `SimpleGraph.ncard_edgeSet_le_div_two_of_rainbowDisconnectionNumber_le`
- `SimpleGraph.coneGraph`, `SimpleGraph.coneGraph_def`, `SimpleGraph.coneGraph_adj`, `SimpleGraph.coneGraph_adj_none_none`, `SimpleGraph.coneGraph_adj_none_some`, `SimpleGraph.coneGraph_adj_some_none`, `SimpleGraph.coneGraph_adj_some_some`, `SimpleGraph.connected_coneGraph`, `SimpleGraph.ncard_edgeSet_coneGraph`, `SimpleGraph.isKRainbowDisconnectionColorable_coneGraph_of_colorable_lineGraph`, `SimpleGraph.rainbowDisconnectionNumber_coneGraph_le_of_colorable_lineGraph`
- `SimpleGraph.roundRobinPartialGraph`, `SimpleGraph.roundRobinPartialGraph_def`, `SimpleGraph.roundRobinPartialGraph_adj`, `SimpleGraph.isKFactorable_roundRobinPartialGraph`, `SimpleGraph.ncard_edgeSet_roundRobinPartialGraph`, `SimpleGraph.ncard_edgeSet_coneGraph_roundRobinPartialGraph`, `SimpleGraph.rainbowDisconnectionNumber_coneGraph_roundRobinPartialGraph`, `SimpleGraph.exists_connected_rainbowDisconnectionNumber_and_ncard_edgeSet_eq_max_of_odd`, `SimpleGraph.isGreatest_ncard_edgeSet_rainbowDisconnectionNumber_eq_of_odd`, `SimpleGraph.sSup_ncard_edgeSet_rainbowDisconnectionNumber_eq_of_odd`, `SimpleGraph.isGreatest_ncard_edgeSet_rainbowDisconnectionNumber_le_of_odd`, `SimpleGraph.sSup_ncard_edgeSet_rainbowDisconnectionNumber_le_eq_of_odd`
- `SimpleGraph.witness_minSizeRainbowDisconnectionGraph_four_two`, `SimpleGraph.witness_maxSizeRainbowDisconnection_fin_five_two`

**Literature-linked results**

- *theorem, close match* — Spanning-tree upper bound rd(G) + n &lt;= m + 2, minimum-size characterizations for connected graphs of fixed rd(G), and universal Mader upper bounds. (39 declarations; Chartrand, Devereaux, Haynes et al. 2018; Frank 1992; Nagamochi & Ibaraki 1992)

**Sources**: [Li & Sun 2012](https://doi.org/10.1007/978-1-4614-3119-0), *Rainbow Connections of Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Chartrand, Devereaux, Haynes et al. 2018](https://doi.org/10.7151/dmgt.2061), *Rainbow disconnection in graphs*; [Frank 1992](https://doi.org/10.1137/0405003), *Augmenting Graphs to Meet Edge-Connectivity Requirements*; [Nagamochi & Ibaraki 1992](https://doi.org/10.1137/0405004), *Computing Edge-Connectivity in Multigraphs and Capacitated Graphs*


### Edge-Cut Characterization, Crossing Edges, and the Nash-Williams--Tutte Theorem

`PaperLib.Combinatorics.EdgeConnectivity.SpanningTreePacking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/SpanningTreePacking.lean) · 48 public theorems · 4 definitions · 967 lines

This module develops finite edge boundaries, the cut characterization of $k$-edge-connectivity, vertex-partition crossing edge counts, the spanning-tree packing predicate and number $\tau(G)$, and the Nash-Williams--Tutte spanning-tree packing theorem (1961) on canonical `SimpleGraph V`:

1. **Edge boundaries and cut characterization**: `SimpleGraph.edgeBoundaryFinset` collects the edges of a finite simple graph $G$ crossing a vertex subset $S \subseteq V$, proving the complement symmetry, neighborhood-difference counting formula, induced-subgraph degree identity $\sum_{v \in S} d_G(v) = 2 |E(G[S])| + |\partial_G S|$, isomorphism invariance of `IsEdgeConnected` and `edgeConnectivity`, and the cut characterization `G.IsEdgeConnected k ↔ ∀ S, S.Nonempty → Sᶜ.Nonempty → k ≤ |∂_G S|`.
2. **Vertex-partition crossing edge counts**: `SimpleGraph.crossingEdgeFinset` collects the edges of $G$ whose endpoints lie in distinct parts of a `Finpartition` $\pi$ of `Finset.univ`, proving monotonicity, induced-edge decomposition $e_G(\pi) + \sum_{P \in \pi} |E(G[P])| = |E(G)|$, double-counting $2 e_G(\pi) = \sum_{P \in \pi} |\partial_G P|$, the clique upper bound $|E(G)| \le \sum_{P \in \pi} \binom{|P|}{2} + e_G(\pi)$, and isomorphism invariance.
3. **Spanning-tree packings and $\tau(G)$**: `SimpleGraph.HasSpanningTreePacking G k` (existence of $k$ pairwise edge-disjoint spanning trees of $G$) and the `ℕ∞`-valued packing number `SimpleGraph.spanningTreePackingNumber G`, with threshold equivalences, monotonicity, isomorphism invariance, bridge to `SimpleGraph.IsSpanningTree`, and boundary evaluations.
4. **Nash-Williams--Tutte Theorem (1961)**: combining `SimpleGraph.graphicMatroid` with `Matroid.finUnion`, proves that a finite connected graph $G$ packs $k$ edge-disjoint spanning trees if and only if $k (|\pi| - 1) \le e_G(\pi)$ for every vertex partition $\pi$, yielding $\tau(K_n) = \lfloor n / 2 \rfloor$ for $n \ge 2$ and concrete `[Nontrivial]` witnesses.

**Main declarations**

- `SimpleGraph.edgeBoundaryFinset`, `SimpleGraph.IsEdgeConnected.le_card_edgeBoundaryFinset`, `SimpleGraph.isEdgeConnected_iff_forall_card_edgeBoundaryFinset`, `SimpleGraph.sum_degree_eq_two_mul_card_induce_add_card_edgeBoundaryFinset`, `SimpleGraph.Iso.isEdgeConnected_iff`, `SimpleGraph.Iso.edgeConnectivity_eq`.
- `SimpleGraph.crossingEdgeFinset`, `SimpleGraph.card_crossingEdgeFinset_add_sum_card_induce`, `SimpleGraph.two_mul_card_crossingEdgeFinset_eq_sum_card_edgeBoundaryFinset`, `SimpleGraph.card_edgeFinset_le_sum_choose_add_card_crossingEdgeFinset`, `SimpleGraph.Iso.card_crossingEdgeFinset_eq`.
- `SimpleGraph.HasSpanningTreePacking`, `SimpleGraph.spanningTreePackingNumber`, `SimpleGraph.hasSpanningTreePacking_one_iff_connected`, `SimpleGraph.hasSpanningTreePacking_iff_exists_pairwiseDisjoint_isSpanningTree`, `SimpleGraph.hasSpanningTreePacking_iff_le_spanningTreePackingNumber`, `SimpleGraph.Iso.spanningTreePackingNumber_eq`.
- `SimpleGraph.Connected.hasSpanningTreePacking_iff_forall_finpartition`, `SimpleGraph.Connected.le_spanningTreePackingNumber_iff_forall_finpartition`, `SimpleGraph.hasSpanningTreePacking_top_of_two_mul_le`, `SimpleGraph.spanningTreePackingNumber_top`.
- `SimpleGraph.hasSpanningTreePacking_top_fin_four_two`, `SimpleGraph.not_hasSpanningTreePacking_top_fin_four_three`, `SimpleGraph.spanningTreePackingNumber_top_fin_four`, `SimpleGraph.spanningTreePackingNumber_top_fin_three`, `SimpleGraph.not_hasSpanningTreePacking_one_bot_fin_two`, `SimpleGraph.spanningTreePackingNumber_bot_fin_two`.

**Literature-linked results**

- *theorem, close match* — Cut-size characterization of k-edge-connectivity, partition crossing-edge inequalities, and the Nash-Williams-Tutte spanning-tree packing theorem. (48 declarations; Nash-Williams 1961; Tutte 1961; Gusfield 1983)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Lovász 2007](https://doi.org/10.1090/chel/361), *Combinatorial Problems and Exercises*; [Nash-Williams 1961](https://doi.org/10.1112/jlms/s1-36.1.445), *Edge-Disjoint Spanning Trees of Finite Graphs*; [Tutte 1961](https://doi.org/10.1112/jlms/s1-36.1.221), *On the Problem of Decomposing a Graph into n Connected Factors*; [Gusfield 1983](https://doi.org/10.1016/0020-0190(83)90031-5), *Connectivity and edge-disjoint spanning trees*


### Mader's Lemma and Lovász's Even-Degree Splitting-Off

`PaperLib.Combinatorics.EdgeConnectivity.SplittingOff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/SplittingOff.lean) · 13 public theorems · 2 definitions · 884 lines

Flags: 1 formalization caveat

This module develops the symmetric integer weight reduction underlying Nash–Williams's strong orientation theorem (1960):

1. Exact submodularity, posimodularity, and cut-parity identities for `TauCeti.pairCutCapacity` on weights `w : Sym2 V → ℕ`.
2. **Mader's lemma** (`Sym2.exists_pairCutCapacity_singleton_eq_of_minimal`): in a minimal `m`-cut-connected weight function on at least two vertices (`m ≥ 1`), some vertex has singleton cut capacity equal to `m`.
3. **Minimal-weight reduction** (`Sym2.exists_minimal_pairCutCapacity`): every `m`-cut-connected weight bounds a minimal `m`-cut-connected weight with zero diagonal.
4. **Edge splitting-off** (`Sym2.pairSplitOff`) and **Lovász's even-degree splitting-off lemma** (`Sym2.exists_pairSplitOff_le_pairCutCapacity`): at a vertex `s` of even total weight at least `2`, preserving internal cut lower bounds `2 * k` (`1 ≤ k`), any neighbor `u₀` of `s` can be paired with some `v ≠ s` (possibly `v = u₀`) so that splitting off `(s, u₀)` and `(s, v)` preserves all internal cut lower bounds `2 * k` while dropping `pairCutCapacity w {s}` by `2`.

**Main declarations**

- `Sym2.pairCutCapacity_singleton_eq`: singleton cut capacity as a sum over `{s}ᶜ`.
- `Sym2.pairCutCapacity_inter_add_union_eq`: exact submodularity identity for `pairCutCapacity`.
- `Sym2.pairCutCapacity_sdiff_add_sdiff_eq`: exact posimodularity identity for `pairCutCapacity`.
- `Sym2.even_pairCutCapacity_iff_even_sum_singleton`: parity of a cut equals parity of the sum of its singleton cut capacities.
- `Sym2.exists_pairCutCapacity_singleton_eq_of_minimal`: **Mader's lemma**.
- `Sym2.exists_minimal_pairCutCapacity`: minimal `m`-cut-connected subweight extraction.
- `Sym2.pairSplitOff`, `Sym2.pairSplitOff_def`, `Sym2.pairSplitOff_apply_mk_self`, `Sym2.pairSplitOff_pointwise_same`, `Sym2.pairSplitOff_pointwise_ne`, `Sym2.pairCutCapacity_pairSplitOff`, `Sym2.pairCutCapacity_singleton_pairSplitOff`: splitting off two edges incident with `s`.
- `Sym2.exists_pairSplitOff_le_pairCutCapacity`: **Lovász's even-degree splitting-off lemma**.

**Literature-linked results**

- *theorem, close match* — Submodularity, posimodularity, and parity of pair cut capacities, Mader's minimal-weight lemma, and Lovasz's even-degree splitting-off theorem. (13 declarations; Lovász 1976; Gabow 1994; Jackson 1988)

**Sources**: [Lovász 2007](https://doi.org/10.1090/chel/361), *Combinatorial Problems and Exercises*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lovász 1976](https://doi.org/10.1007/bf01902503), *On some connectivity properties of Eulerian graphs*; [Gabow 1994](https://doi.org/10.1145/195058.195436), *Efficient splitting off algorithms for graphs*; [Jackson 1988](https://doi.org/10.1002/jgt.3190120314), *Some remarks on Arc-connectivity, vertex splitting, and orientation in graphs and digraphs*


### Multigraph $m$-Tree-Connectivity and Fundamental Spanning-Tree Edge Exchange

`PaperLib.Combinatorics.EdgeConnectivity.TreeConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/EdgeConnectivity/TreeConnectivity.lean) · 46 public theorems · 1 definitions · 680 lines

This module develops subgraph, restriction, incidence, and degree permanence identities on multigraphs `G : Graph α β`, defines $m$-tree-connectivity (`Graph.IsTreeConnected`), proves its structural properties, edge-connectivity and minimum-degree bounds, and Nash–Williams–Tutte partition characterization, and establishes component non-cut leaf matchings and fundamental spanning-tree edge exchange.

**Public declarations** (extracted from source; the module docstring lists none)

`IsSubgraph.finite_vertexSet`, `IsSubgraph.finite_edgeSet`, `Compatible.union_loopless`, `IsSpanningSubgraph.restrict_edgeSet`, `IsSpanningSubgraph.restrict_eq_of_subset`, `IsSpanningSubgraph.restrict_sdiff_eq_deleteEdges`, `restrict_union`, `incidenceSet_restrict`, `IsSubgraph.incidenceSet_mono`, `IsSubgraph.incidenceSet_eq_inter_edgeSet`, `IsClosedSubgraph.incidenceSet_eq`, `loopSet_inf`, `Compatible.incidenceSet_inf`, `degree_eq_ncard_incidenceSet`, `IsSubgraph.eDegree_mono`, `IsSubgraph.degree_mono`, `IsClosedSubgraph.degree_eq`, `Compatible.degree_union_add_degree_inf`, `Compatible.degree_union_le_add`, `Compatible.degree_union_eq_add_of_disjoint`, `Compatible.degree_deleteEdges_add_degree_inf`, `degree_restrict`, `degree_deleteEdges`, `degree_deleteEdges_singleton_of_inc`, `degree_deleteEdges_singleton_of_not_inc`, `degree_restrict_insert_of_inc`, `degree_restrict_insert_of_not_inc`, `IsTreeConnected`, `isTreeConnected_def`, `isTreeConnected_iff`, `isTreeConnected_zero`, `isTreeConnected_noEdge_singleton`, `isTreeConnected_one_iff_connected`, `IsTreeConnected.anti`, `IsTreeConnected.connected`, `IsTreeConnected.nonempty`, `IsTreeConnected.mono_spanning`, `IsTreeConnected.isEdgeConnected`, `IsTreeConnected.le_degree`, `isTreeConnected_iff_forall_isVertexPartition` …

**Literature-linked results**

- *theorem, close match* — Multigraph subgraph/degree permanence identities, bounds with edge connectivity, Nash-Williams-Tutte partition characterization on multigraphs, and fundamental tree edge exchange. (46 declarations; Nash-Williams 1961; Tutte 1961; Gusfield 1983)

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Nash-Williams 1961](https://doi.org/10.1112/jlms/s1-36.1.445), *Edge-Disjoint Spanning Trees of Finite Graphs*; [Tutte 1961](https://doi.org/10.1112/jlms/s1-36.1.221), *On the Problem of Decomposing a Graph into n Connected Factors*; [Gusfield 1983](https://doi.org/10.1016/0020-0190(83)90031-5), *Connectivity and edge-disjoint spanning trees*


