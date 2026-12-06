# Vertex Span

Area `PaperLib.Combinatorics.VertexSpan` of DeepMind's PaperLib: 4 modules, 361 public theorems, 43 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 91 | Vertex Spans of Simple Graphs: Traversal Pairs, Product Subgraphs, and Basic Bounds |
| `BridgeMetric` | 63 | Bridge Reachability Sets, Isometric Component Metrics, and Bridge Cuts |
| `Metric` | 114 | Metric Bridges, Standard Graph Constructions, and Radii for Vertex Span |
| `PerfectBinaryTree` | 93 | Perfect Binary Trees: Combinatorial, Metric, and Structural Theory |

### Vertex Spans of Simple Graphs: Traversal Pairs, Product Subgraphs, and Basic Bounds

`PaperLib.Combinatorics.VertexSpan.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/VertexSpan/Basic.lean) · 91 public theorems · 15 definitions · 1,102 lines

Flags: 6 formalization caveats

Reusable Layer-3 foundations for the Banič–Taranenko vertex spans of simple graphs: strong vertex span $\sigma_{\boxtimes}(G)$, direct (tensor) vertex span $\sigma_{\times}(G)$, and Cartesian (box) vertex span $\sigma_{\square}(G)$, formulated equivalently via connected-domain traversal pairs, finite strict path traversals, and connected spanning-projection subgraphs of $G \boxtimes G$, $G \times G$, and $G \square G$.

**Main declarations**

- **Adjacency-or-equality & products**: `AdjOrEq`, `adjOrEq_def`, `adjOrEq_iff`, `adjOrEq_refl`, `adjOrEq_symm`, `strongProd_adjOrEq_iff`, `boxProd_le_strongProd`, `tensorProd_le_strongProd`, `Iso.boxProdCongr`.
- **Traversal pairs, product subgraphs & spans**: `pairDistMin`, `IsTraversalPair`, `IsStrictTraversalPair`, `Subgraph.SpansBothFactors`, `Subgraph.projDistMin`, `traversalSubgraph`, `Subgraph.Connected.exists_isStrictTraversalPair`, `traversalSpanSet`, `traversalVertexSpan`, `traversalSpanSet_eq_traversalPairDistSet`, `traversalSpanSet_eq_strictPathDistSet`, `strongVertexSpan`, `directVertexSpan`, `cartesianVertexSpan`, `traversalSpanSet_bddAbove`, `le_traversalVertexSpan_of_subgraph`, `traversalVertexSpan_le_iff_forall_subgraph`, `exists_connected_subgraph_strongProd_eq`, `exists_connected_subgraph_tensorProd_eq`, `exists_connected_subgraph_boxProd_eq`.
- **Structural bounds & invariance**: `Connected.traversalVertexSpan_mono`, `Connected.directVertexSpan_le_strongVertexSpan`, `Connected.cartesianVertexSpan_le_strongVertexSpan`, `Iso.strongVertexSpan_eq`, `Iso.directVertexSpan_eq`, `Iso.cartesianVertexSpan_eq`, `*_eq_zero_of_subsingleton`, `*_of_isEmpty`, `Connected.*VertexSpan_le_toNat_radius`, `Connected.coe_*VertexSpan_le_radius`, `Connected.one_le_directVertexSpan_of_nontrivial`, `Connected.cartesianVertexSpan_eq_zero_of_directVertexSpan_eq_zero`, `Connected.le_directVertexSpan_of_iso`, `Connected.le_strongVertexSpan_of_iso`, `Connected.cartesianVertexSpan_lt_of_isBipartite_of_forall_dist_ge`.
- **Off-diagonal box subgraph, universal vertices & paths**: `offDiagBoxSubgraph`, `offDiagVert`, `offDiagVert_reachable_left`, `offDiagVert_reachable_right`, `strongVertexSpan_le_one_of_isUniversal`, `strongVertexSpan_eq_one_of_isUniversal`, `directVertexSpan_eq_one_of_isUniversal`, `strongVertexSpan_pathGraph`, `directVertexSpan_pathGraph`, `cartesianVertexSpan_pathGraph`.
- **Witnesses**: `vertexSpan_pathGraph_two_witness`, `vertexSpan_pathGraph_three_witness`, `vertexSpan_top_fin_three_witness`, `vertexSpan_bot_fin_two_witness`.

**Literature-linked results**

- *theorem, close match* — Proves hierarchy inequalities among Cartesian, direct, and strong vertex spans, subgraph-path reductions on finite graphs, graph-radius upper bounds, and concrete path/complete/edgeless evaluations. (91 declarations; Winkler 1984; Graham & Winkler 1985; Wilkeit 1990; Ma, Wu & Zhang 2012)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Winkler 1984](https://doi.org/10.1016/0166-218x(84)90069-6), *Isometric embedding in products of complete graphs*; [Graham & Winkler 1985](https://doi.org/10.1090/s0002-9947-1985-0776391-5), *On isometric embeddings of graphs*; [Wilkeit 1990](https://doi.org/10.1016/0095-8956(90)90073-9), *Isometric embeddings in Hamming graphs*; [Ma, Wu & Zhang 2012](https://doi.org/10.1016/j.ipl.2012.02.001), *Proximity and average eccentricity of a graph*


### Bridge Reachability Sets, Isometric Component Metrics, and Bridge Cuts

`PaperLib.Combinatorics.VertexSpan.BridgeMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/VertexSpan/BridgeMetric.lean) · 63 public theorems · 2 definitions · 786 lines

This module develops the metric and structural theory of bridges in `SimpleGraph V` for arbitrary vertex types `V`, generalizing the finite-vertex `SimpleGraph.edgeSide` API of `TauCeti` to arbitrary carriers and proving isometric preservation of graph distances on bridge components:

- **Bridge reachability sets**: defines `SimpleGraph.bridgeReachSet G x y` as the set of vertices reachable from `x` after deleting `s(x, y)`, identifies it with the connected-component support and with `(G.edgeSide x y : Set V)` when `[Fintype V]`, and establishes disjointness, complementation in preconnected graphs, cardinality/nontriviality dichotomy for connected finite graphs, and exact boundary-crossing uniqueness.
- **Induced connectivity, path avoidance, and isometric metric decomposition**: proves that `G.induce (G.bridgeReachSet x y)` is always connected, that every trail (hence every path) between vertices of `G.bridgeReachSet x y` avoids a bridge `s(x, y)` and remains inside `G.bridgeReachSet x y`, that `G.induce (G.bridgeReachSet x y)` is an isometric subgraph of `G` for both `edist` and `dist`, and that distances across a bridge decompose additively as `G.dist u v = G.dist u x + 1 + G.dist y v`.
- **Component eccentricity and cut-predicate bridge certificates**: proves finiteness, distance upper bounds, attainment, and nontriviality lower bounds (`≥ 1`) for the eccentricity of `x` in `G.induce (G.bridgeReachSet x y)` on finite vertex types, and introduces the cut certificate `SimpleGraph.IsBridgeCut G S x y` identifying bridges and their reachability sets without walk induction.
- **Concrete witnesses**: verifies all structural and metric statements on `pathGraph 3` (positive witness on `Fin 3`) and `cycleGraph 3` (negative sharpness witness on `Fin 3`).

**Main declarations**

- `SimpleGraph.bridgeReachSet`, `SimpleGraph.bridgeReachSet_def`, `SimpleGraph.mem_bridgeReachSet`, `SimpleGraph.bridgeReachSet_eq_supp`, `SimpleGraph.coe_edgeSide_eq_bridgeReachSet`, `SimpleGraph.self_mem_bridgeReachSet`, `SimpleGraph.IsBridge.notMem_bridgeReachSet`, `SimpleGraph.IsBridge.notMem_bridgeReachSet_swap`, `SimpleGraph.IsBridge.disjoint_bridgeReachSet`, `SimpleGraph.IsBridge.adj_of_sym2`, `SimpleGraph.Preconnected.adj_of_isBridge`, `SimpleGraph.Iso.image_bridgeReachSet`, `SimpleGraph.Preconnected.mem_bridgeReachSet_or_swap`, `SimpleGraph.Preconnected.mem_bridgeReachSet_swap_iff_notMem`, `SimpleGraph.Preconnected.bridgeReachSet_union_swap`, `SimpleGraph.Connected.nontrivial_bridgeReachSet_or_iff_three_le_card`, `SimpleGraph.left_eq_of_mem_bridgeReachSet_of_notMem_of_adj`, `SimpleGraph.right_eq_of_mem_bridgeReachSet_of_notMem_of_adj`, `SimpleGraph.IsBridge.left_eq_of_mem_bridgeReachSet_of_adj_or_eq`, `SimpleGraph.IsBridge.right_eq_of_mem_bridgeReachSet_of_adj_or_eq`
- `SimpleGraph.connected_induce_bridgeReachSet`, `SimpleGraph.IsBridge.notMem_edges_of_isTrail_of_mem_bridgeReachSet`, `SimpleGraph.IsBridge.notMem_edges_of_isPath_of_mem_bridgeReachSet`, `SimpleGraph.IsBridge.mem_bridgeReachSet_of_mem_support_of_isPath`, `SimpleGraph.IsBridge.edist_induce_bridgeReachSet`, `SimpleGraph.IsBridge.dist_induce_bridgeReachSet`, `SimpleGraph.IsBridge.edist_eq_add_one_add_of_adj`, `SimpleGraph.IsBridge.dist_eq_add_one_add_of_adj`, `SimpleGraph.Connected.edist_eq_add_one_add_of_isBridge`, `SimpleGraph.Connected.dist_eq_add_one_add_of_isBridge`
- `SimpleGraph.eccent_induce_bridgeReachSet_ne_top`, `SimpleGraph.IsBridge.dist_left_le_toNat_eccent_induce_bridgeReachSet`, `SimpleGraph.IsBridge.exists_dist_left_eq_toNat_eccent_induce_bridgeReachSet`, `SimpleGraph.one_le_toNat_eccent_induce_bridgeReachSet_of_nontrivial`, `SimpleGraph.IsBridgeCut`, `SimpleGraph.isBridgeCut_def`, `SimpleGraph.IsBridgeCut.compl`, `SimpleGraph.Iso.isBridgeCut_image_iff`, `SimpleGraph.IsBridgeCut.isBridge`, `SimpleGraph.IsBridgeCut.bridgeReachSet_eq`, `SimpleGraph.isBridge_and_adj_iff_exists_isBridgeCut`
- `SimpleGraph.pathGraph_three_isBridgeCut_zero_one`, `SimpleGraph.pathGraph_three_isBridge_zero_one`, `SimpleGraph.pathGraph_three_bridgeReachSet_zero_one`, `SimpleGraph.pathGraph_three_bridgeReachSet_one_zero`, `SimpleGraph.pathGraph_three_induce_dist_and_eccent_witness`, `SimpleGraph.cycleGraph_three_not_isBridge_zero_one`, `SimpleGraph.cycleGraph_three_bridgeReachSet_zero_one`, `SimpleGraph.cycleGraph_three_not_exists_isBridgeCut_zero_one`

**Literature-linked results**

- *theorem, close match* — Proves isometry of bridge reachability components, shortest-path bridge-crossing identities, eccentricity bounds across bridges, and path vs cycle witnesses. (63 declarations; Farber 1989; Winkler 1984; Ma, Wu & Zhang 2012)

**Sources**: [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Farber 1989](https://doi.org/10.1016/0012-365x(89)90268-9), *On diameters and radii of bridged graphs*; [Winkler 1984](https://doi.org/10.1016/0166-218x(84)90069-6), *Isometric embedding in products of complete graphs*; [Ma, Wu & Zhang 2012](https://doi.org/10.1016/j.ipl.2012.02.001), *Proximity and average eccentricity of a graph*


### Metric Bridges, Standard Graph Constructions, and Radii for Vertex Span

`PaperLib.Combinatorics.VertexSpan.Metric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/VertexSpan/Metric.lean) · 114 public theorems · 11 definitions · 1,118 lines

This module develops finite connected metric bridges for `SimpleGraph.eccent`, `SimpleGraph.radius`, and `SimpleGraph.diam`, introduces canonical `SimpleGraph` constructions for wheels, star recognition, and unit-leaf coronas $G \circ K_1$, and establishes exact shortest-path distances, antipodal automorphisms, eccentricities, and radii for paths, cycles, binary hypercubes, binary Hamming graphs, complete bipartite graphs, and complete graphs.

**Main declarations**

- Metric bridges: `SimpleGraph.Connected.edist_ne_top`, `SimpleGraph.Connected.eccent_ne_top`, `SimpleGraph.Connected.radius_ne_top`, `SimpleGraph.Connected.ediam_ne_top`, `SimpleGraph.Connected.coe_toNat_eccent`, `SimpleGraph.Connected.coe_toNat_radius`, `SimpleGraph.Connected.dist_le_toNat_eccent`, `SimpleGraph.Connected.exists_dist_eq_toNat_eccent`, `SimpleGraph.Connected.toNat_radius_le_toNat_eccent`, `SimpleGraph.Connected.exists_mem_center_toNat_eccent_eq`, `SimpleGraph.Connected.toNat_eccent_eq_sSup_range_dist`, `SimpleGraph.Connected.toNat_radius_eq_sInf_range_toNat_eccent`, `SimpleGraph.Connected.diam_eq_sSup_range_toNat_eccent`, `SimpleGraph.Iso.eccent_eq`, `SimpleGraph.Iso.radius_eq`, `SimpleGraph.Iso.toNat_radius_eq`, `SimpleGraph.Iso.ediam_eq`, `SimpleGraph.Iso.diam_eq`, `SimpleGraph.IsUniversal.eccent_eq_one`, `SimpleGraph.IsUniversal.radius_eq_one`, `SimpleGraph.IsUniversal.toNat_radius_eq_one`, `SimpleGraph.degree_eq_card_sub_one_iff_isUniversal`.
- Constructions: `SimpleGraph.wheelGraph`, `SimpleGraph.IsWheel`, `SimpleGraph.IsStar`, `SimpleGraph.coronaK1`, `SimpleGraph.radius_coronaK1`, `SimpleGraph.Connected.toNat_radius_coronaK1`.
- Standard classes: `SimpleGraph.dist_pathGraph_eq_natDist`, `SimpleGraph.eccent_pathGraph`, `SimpleGraph.radius_pathGraph`, `SimpleGraph.cycleDist`, `SimpleGraph.dist_cycleGraph`, `SimpleGraph.cycleAntipodeIso`, `SimpleGraph.dist_cycleGraph_cycleAntipodeIso`, `SimpleGraph.eccent_cycleGraph`, `SimpleGraph.radius_cycleGraph`, `SimpleGraph.hypercubeComplementIso`, `SimpleGraph.dist_hypercubeGraph_complement`, `SimpleGraph.radius_hypercubeGraph`, `SimpleGraph.uniformHammingTwoComplementIso`, `SimpleGraph.dist_uniformHammingGraph_two_complement`, `SimpleGraph.radius_uniformHammingGraph_two`, `SimpleGraph.connected_completeBipartiteGraph`, `SimpleGraph.eccent_completeBipartiteGraph`, `SimpleGraph.radius_completeBipartiteGraph`, `SimpleGraph.completeBipartiteShiftIso`, `SimpleGraph.dist_completeBipartiteGraph_shiftIso`, `SimpleGraph.radius_top_eq_one`, `SimpleGraph.toNat_radius_top_eq_one`.

**Literature-linked results**

- *theorem, close match* — Establishes finite-diameter/radius/eccentricity bridge lemmas together with exact distance and radius computations on cycles, wheels, stars, hypercubes, and coronas. (114 declarations; Ma, Wu & Zhang 2012; Wang, Lu, Belardo & Randić 2018; Farber 1989)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Ma, Wu & Zhang 2012](https://doi.org/10.1016/j.ipl.2012.02.001), *Proximity and average eccentricity of a graph*; [Wang, Lu, Belardo & Randić 2018](https://doi.org/10.1016/j.dam.2018.05.062), *The anti-adjacency matrix of a graph: Eccentricity matrix*; [Farber 1989](https://doi.org/10.1016/0012-365x(89)90268-9), *On diameters and radii of bridged graphs*; [Graham & Winkler 1985](https://doi.org/10.1090/s0002-9947-1985-0776391-5), *On isometric embeddings of graphs*


### Perfect Binary Trees: Combinatorial, Metric, and Structural Theory

`PaperLib.Combinatorics.VertexSpan.PerfectBinaryTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/VertexSpan/PerfectBinaryTree.lean) · 93 public theorems · 15 definitions · 991 lines

Flags: 1 formalization caveat

Canonical inductive formalization of the perfect binary tree $BT_h$ of height $h \in \mathbb{N}$ on $2^{h + 1} - 1$ vertices inside the `SimpleGraph` namespace:

1. **Vertex family and navigation (`SimpleGraph.PerfectBinaryTreeVertex`)**: inductive vertices `.root`, `.left`, `.right` with `DecidableEq`, recursive `Fintype` enumeration of size $2^{h + 1} - 1$, `depth`, `branchSide`, `parent`, extremal leaves `leftmostLeaf` and `rightmostLeaf`, and combinatorial tree distance `treeDist`.
2. **Graph, embeddings, and symmetries (`SimpleGraph.perfectBinaryTree`)**: recursive `SimpleGraph` with computable `DecidableRel`, subtree embeddings `perfectBinaryTreeLeftEmb` and `perfectBinaryTreeRightEmb`, branch-swap involution `swapBranchesIso`, and height-$1$ isomorphism `perfectBinaryTreeOneIsoPathGraph` to `pathGraph 3`.
3. **Walks, shortest-path metric, degrees, and tree characterization**: canonical root walks `walkFromRoot`, exact `edist`/`dist` equal to `treeDist`, extremal path distance bounds, exact vertex degrees, edge count $2^{h + 1} - 2$, connectedness, acyclicity, and `IsTree`.
4. **Metric invariants and witnesses**: exact eccentricity $h + \mathrm{depth}(v)$, radius $h$, diameter $2h$, unique center `{.root}`, and concrete witnesses at heights $h = 1$ and $h = 2$.

**Main declarations**

- `SimpleGraph.PerfectBinaryTreeVertex`, `SimpleGraph.instFintypePerfectBinaryTreeVertex`, `SimpleGraph.card_perfectBinaryTreeVertex`
- `SimpleGraph.PerfectBinaryTreeVertex.depth`, `SimpleGraph.PerfectBinaryTreeVertex.depth_le`, `SimpleGraph.PerfectBinaryTreeVertex.depth_eq_zero_iff`, `SimpleGraph.PerfectBinaryTreeVertex.branchSide`, `SimpleGraph.PerfectBinaryTreeVertex.parent`, `SimpleGraph.PerfectBinaryTreeVertex.depth_parent_of_ne_root`, `SimpleGraph.PerfectBinaryTreeVertex.adj_parent_of_ne_root`, `SimpleGraph.PerfectBinaryTreeVertex.leftmostLeaf`, `SimpleGraph.PerfectBinaryTreeVertex.rightmostLeaf`, `SimpleGraph.PerfectBinaryTreeVertex.treeDist`, `SimpleGraph.PerfectBinaryTreeVertex.treeDist_triangle`, `SimpleGraph.PerfectBinaryTreeVertex.treeDist_eq_one_iff_adj`
- `SimpleGraph.perfectBinaryTree`, `SimpleGraph.instDecidableRelPerfectBinaryTreeAdj`, `SimpleGraph.perfectBinaryTreeLeftEmb`, `SimpleGraph.perfectBinaryTreeRightEmb`, `SimpleGraph.swapBranchesIso`, `SimpleGraph.perfectBinaryTreeOneIsoPathGraph`
- `SimpleGraph.walkFromRoot`, `SimpleGraph.walkFromRoot_length`, `SimpleGraph.le_dist_leftmostLeaf_of_mem_walkFromRoot_rightmostLeaf`, `SimpleGraph.le_dist_rightmostLeaf_of_mem_walkFromRoot_leftmostLeaf`
- `SimpleGraph.connected_perfectBinaryTree`, `SimpleGraph.isAcyclic_perfectBinaryTree`, `SimpleGraph.isTree_perfectBinaryTree`, `SimpleGraph.edist_perfectBinaryTree`, `SimpleGraph.dist_perfectBinaryTree`
- `SimpleGraph.degree_perfectBinaryTree_root`, `SimpleGraph.degree_perfectBinaryTree_eq_one_iff`, `SimpleGraph.degree_perfectBinaryTree_eq_three_iff`
- `SimpleGraph.eccent_perfectBinaryTree`, `SimpleGraph.radius_perfectBinaryTree`, `SimpleGraph.toNat_radius_perfectBinaryTree`, `SimpleGraph.diam_perfectBinaryTree`, `SimpleGraph.center_perfectBinaryTree`

**Literature-linked results**

- *theorem, close match* — Proves cardinality 2^{h+1}-1, agreement between combinatorial tree distance and SimpleGraph shortest-path distance, exact radius h, diameter 2h, and uniqueness of the root center. (93 declarations; Pallo 1987; Flajolet & Odlyzko 1982; Ma, Wu & Zhang 2012; Wang, Lu, Belardo & Randić 2018)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Pallo 1987](https://doi.org/10.1016/0020-0190(87)90214-6), *On the rotation distance in the lattice of binary trees*; [Flajolet & Odlyzko 1982](https://doi.org/10.1016/0022-0000(82)90004-6), *The average height of binary trees and other simple trees*; [Ma, Wu & Zhang 2012](https://doi.org/10.1016/j.ipl.2012.02.001), *Proximity and average eccentricity of a graph*; [Wang, Lu, Belardo & Randić 2018](https://doi.org/10.1016/j.dam.2018.05.062), *The anti-adjacency matrix of a graph: Eccentricity matrix*


