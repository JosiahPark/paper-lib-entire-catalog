# Cactus Graph

Area `PaperLib.Combinatorics.CactusGraph` of DeepMind's PaperLib: 10 modules, 412 public theorems, 130 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Attach` | 55 | Pointed Graph Attachment, Block Decomposition, and Cactus Preservation |
| `Basic` | 57 | Cactus Graphs and Block-Cut Transfer Foundations |
| `BlockCutPath` | 41 | Path-Shaped Block-Cut Graphs and Cycle-Attachment Decomposition |
| `Chains` | 45 | Triangular, Square, and Ortho/Para Chain Cactus Graphs |
| `Characterization` | 57 | Structural Characterizations of Cactus Graphs |
| `CycleAttachment` | 53 | Block Convexity, Cycle Metric, and Pointed Cycle Attachment |
| `CyclicSnake` | 68 | Cyclic Snakes, Variable Cyclic Snakes, and Canonical Inductive Model |
| `CyclicSnakeClassification` | 13 | Classification of Cyclic Snakes and Concrete Cactus Witnesses |
| `FundamentalCycles` | 6 | Fundamental-Cycle Characterization and Extremal Edge Bound for Cactus Graphs |
| `Recognition` | 17 | Linear-Time DFS Recognition of Cactus Graphs |

### Pointed Graph Attachment, Block Decomposition, and Cactus Preservation

`PaperLib.Combinatorics.CactusGraph.Attach` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/Attach.lean) · 55 public theorems · 21 definitions · 975 lines

Pointed graph attachment `SimpleGraph.attachGraph G v₀ A H` joins `G` at `v₀` to `A ⊆ W` of `H` on `V ⊕ W`. We develop its adjacency API, left/right induced-subgraph isomorphisms (`attachLeftSet`, `attachRightSet`, `attachLeftIso`, `attachRightIso`), connectedness, cut-vertex and block decompositions, `IsCactus` / `IsUniformCactus` preservation, canonical triangle (`P_2`/`C_3`) and square (`P_3`/`C_4`) attachments and symmetries, and concrete 2-block witnesses.

**Main declarations**

- **Attachment & induced-subgraph isomorphisms**: `SimpleGraph.attachGraph`, `SimpleGraph.attachGraph_def`, `SimpleGraph.attachGraph_adj_inl_inl`, `SimpleGraph.attachGraph_adj_inr_inr`, `SimpleGraph.attachGraph_adj_inl_inr`, `SimpleGraph.attachGraph_adj_inr_inl`, `SimpleGraph.instDecidableRelAttachGraphAdj`, `SimpleGraph.attachGraphInlEmb`, `SimpleGraph.attachGraphInrEmb`, `SimpleGraph.attachLeftSet`, `SimpleGraph.attachLeftSet_def`, `SimpleGraph.mem_attachLeftSet_iff`, `SimpleGraph.mem_attachLeftSet_inl`, `SimpleGraph.mem_attachLeftSet_inr`, `SimpleGraph.attachRightSet`, `SimpleGraph.attachRightSet_def`, `SimpleGraph.mem_attachRightSet_iff`, `SimpleGraph.mem_attachRightSet_inl`, `SimpleGraph.mem_attachRightSet_inr`, `SimpleGraph.attachRightSet_nonempty`, `SimpleGraph.attachLeftIso`, `SimpleGraph.attachLeftIso_apply`, `SimpleGraph.attachLeftIso_symm_apply`, `SimpleGraph.attachRightIso`, `SimpleGraph.attachRightIso_apply`, `SimpleGraph.attachRightIso_symm_apply`, `SimpleGraph.attachGraphInlInduceIso`, `SimpleGraph.attachGraphInlInduceIso_apply`, `SimpleGraph.attachGraphInlInduceIso_symm_apply`, `SimpleGraph.attachGraphCongrRight`.
- **Connectedness, cut vertices & blocks**: `SimpleGraph.connected_attachGraph`, `SimpleGraph.connected_induce_attachRightSet`, `SimpleGraph.connected_attachGraph_of_connected`, `SimpleGraph.nonempty_of_connected_induce_attachRightSet`, `SimpleGraph.connected_attachGraph_iff`, `SimpleGraph.isBlock_attachGraph_iff_or`, `SimpleGraph.isBlock_attachGraph_iff`, `SimpleGraph.blockCount_attachGraph`, `SimpleGraph.isCutVertex_attachGraph_inr_iff`, `SimpleGraph.isCutVertex_attachGraph_inl_iff`, `SimpleGraph.isCutVertex_attachGraph_iff`, `SimpleGraph.isCutVertex_attachGraph_iff_of_not_isCutVertex`.
- **Canonical blocks, cactus preservation & witnesses**: `SimpleGraph.pathGraphTwoSwapIso`, `SimpleGraph.attachTriangleSwapIso`, `SimpleGraph.attachTriangleAtInrZeroIsoInrOne`, `SimpleGraph.attachTriangleIso`, `SimpleGraph.connected_induce_attachTriangle`, `SimpleGraph.not_isCutVertex_induce_attachTriangle`, `SimpleGraph.attachSquareIso`, `SimpleGraph.connected_induce_attachSquare`, `SimpleGraph.not_isCutVertex_induce_attachSquare`, `SimpleGraph.IsCactus.attachGraph`, `SimpleGraph.IsCactus.attachGraph_of_iso_cycleGraph`, `SimpleGraph.IsCactus.attachTriangle`, `SimpleGraph.IsCactus.attachSquare`, `SimpleGraph.IsUniformCactus.attachGraph`, `SimpleGraph.IsUniformCactus.attachTriangle`, `SimpleGraph.IsUniformCactus.attachSquare`, `SimpleGraph.twoTriangleCactus`, `SimpleGraph.twoTriangleCactus_def`, `SimpleGraph.isUniformCactus_twoTriangleCactus`, `SimpleGraph.isCactus_twoTriangleCactus`, `SimpleGraph.isCutVertex_twoTriangleCactus_iff`, `SimpleGraph.blockCount_twoTriangleCactus`, `SimpleGraph.not_isUniformCactus_twoTriangleCactus_four`, `SimpleGraph.twoSquareCactus`, `SimpleGraph.twoSquareCactus_def`, `SimpleGraph.isUniformCactus_twoSquareCactus`, `SimpleGraph.isCactus_twoSquareCactus`, `SimpleGraph.isCutVertex_twoSquareCactus_iff`, `SimpleGraph.blockCount_twoSquareCactus`, `SimpleGraph.not_isUniformCactus_twoSquareCactus_three`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Norman 1953](https://doi.org/10.2307/1969824), *The Dissimilarity Characteristic of Husimi Trees*; [Hedetniemi, Laskar & Pfaff 1986](https://doi.org/10.1016/0166-218x(86)90089-2), *A linear algorithm for finding a minimum dominating set in a cactus*


### Cactus Graphs and Block-Cut Transfer Foundations

`PaperLib.Combinatorics.CactusGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/Basic.lean) · 57 public theorems · 5 definitions · 581 lines

Flags: 1 formalization caveat

Foundational Layer 3 theory of cactus graphs and $i$-uniform cactus graphs on canonical Mathlib `SimpleGraph` carriers, extending Layer 2 `TauCeti` cut-vertex and block theory.

**Main declarations**

- **Cut-vertex and block isomorphism bridges**: `SimpleGraph.Iso.isCutVertex_iff`, `SimpleGraph.Iso.isBlock_image_iff`, `SimpleGraph.IsBlock.eq_of_inter_nontrivial`, `SimpleGraph.IsBlock.ncard_inter_le_one_of_ne`, `SimpleGraph.blockCount`, `SimpleGraph.blockCount_def`, `SimpleGraph.Iso.blockCount_eq`, `SimpleGraph.Iso.ncard_inter_isCutVertex_image_eq`, `SimpleGraph.Iso.ncard_isBlock_and_mem_eq`, `SimpleGraph.IsBlock.nontrivial_of_connected`, `SimpleGraph.not_isCutVertex_of_preconnected_induce_compl`, `SimpleGraph.isBlock_univ_of_forall_not_isCutVertex`, `SimpleGraph.isBlock_iff_eq_univ_of_forall_not_isCutVertex`, `SimpleGraph.blockCount_eq_one_of_forall_not_isCutVertex`.
- **Cactus graph and $i$-uniform cactus hierarchy**: `SimpleGraph.IsEdgeBlock`, `SimpleGraph.isEdgeBlock_iff`, `SimpleGraph.Iso.isEdgeBlock_image_iff`, `SimpleGraph.isEdgeBlock_iff_nonempty_iso_completeGraph_two`, `SimpleGraph.IsCycleBlock`, `SimpleGraph.isCycleBlock_iff`, `SimpleGraph.Iso.isCycleBlock_image_iff`, `SimpleGraph.IsCycleBlock.ncard_eq`, `SimpleGraph.IsCycleBlock.three_le_ncard`, `SimpleGraph.IsCycleBlock.not_isEdgeBlock`, `SimpleGraph.IsCactus`, `SimpleGraph.isCactus_iff`, `SimpleGraph.IsCactus.isEdgeBlock_or_isCycleBlock_of_nontrivial`, `SimpleGraph.Iso.isCactus_iff`, `SimpleGraph.IsTree.isCactus`, `SimpleGraph.IsUniformCactus`, `SimpleGraph.isUniformCactus_iff`, `SimpleGraph.Iso.isUniformCactus_iff`, `SimpleGraph.IsUniformCactus.isCactus`.
- **General cycle/complete families and `[Nontrivial]` positive and negative witnesses**: `SimpleGraph.not_isCutVertex_cycleGraph`, `SimpleGraph.isBlock_cycleGraph_iff`, `SimpleGraph.blockCount_cycleGraph`, `SimpleGraph.isUniformCactus_cycleGraph`, `SimpleGraph.isCactus_cycleGraph`, `SimpleGraph.not_isUniformCactus_cycleGraph_of_ne`, `SimpleGraph.not_isCutVertex_completeGraph`, `SimpleGraph.isBlock_completeGraph_iff`, `SimpleGraph.connected_cycleGraph_three`, `SimpleGraph.not_isCutVertex_cycleGraph_three`, `SimpleGraph.isBlock_cycleGraph_three_iff`, `SimpleGraph.blockCount_cycleGraph_three`, `SimpleGraph.isUniformCactus_cycleGraph_three`, `SimpleGraph.isCactus_cycleGraph_three`, `SimpleGraph.not_isUniformCactus_cycleGraph_three_four`, `SimpleGraph.connected_cycleGraph_four`, `SimpleGraph.not_isCutVertex_cycleGraph_four`, `SimpleGraph.isBlock_cycleGraph_four_iff`, `SimpleGraph.blockCount_cycleGraph_four`, `SimpleGraph.isUniformCactus_cycleGraph_four`, `SimpleGraph.isCactus_cycleGraph_four`, `SimpleGraph.not_isUniformCactus_cycleGraph_four_three`, `SimpleGraph.connected_pathGraph_three`, `SimpleGraph.isBlock_pathGraph_three_iff`, `SimpleGraph.blockCount_pathGraph_three`, `SimpleGraph.isCactus_pathGraph_three`, `SimpleGraph.not_isUniformCactus_pathGraph_three_three`, `SimpleGraph.connected_completeGraph_four`, `SimpleGraph.not_isCutVertex_completeGraph_four`, `SimpleGraph.isBlock_completeGraph_four_iff`, `SimpleGraph.not_isCactus_completeGraph_four`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Uhlenbeck 1953](https://doi.org/10.1073/pnas.39.4.315), *On the Number of Husimi Trees*; [Harary & Norman 1953](https://doi.org/10.2307/1969824), *The Dissimilarity Characteristic of Husimi Trees*


### Path-Shaped Block-Cut Graphs and Cycle-Attachment Decomposition

`PaperLib.Combinatorics.CactusGraph.BlockCutPath` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/BlockCutPath.lean) · 41 public theorems · 15 definitions · 936 lines

Universe-polymorphic structural theory of simple graphs whose block-cut incidence graph is isomorphic to a path graph `pathGraph (2 * k - 1)`, together with automatic finiteness without ambient `[Finite V]` assumptions and block-cut decomposition/extension/restriction lemmas across pointed cycle attachments `attachCycle`.

**Main declarations**

- **Block-cut functoriality and automatic finiteness**: `SimpleGraph.Iso.blockCutGraphIso`, `SimpleGraph.exists_isBlock_mem_univ`, `SimpleGraph.finite_of_finite_blockVertex`, `SimpleGraph.isBlock_finite_of_iso_cycleGraph`, `SimpleGraph.finite_of_blockCutGraph_iso_pathGraph`.
- **Blocks and cut vertices along a block-cut path**: `SimpleGraph.blockAlongPath`, `SimpleGraph.blockAlongPath_spec`, `SimpleGraph.cutAlongPath`, `SimpleGraph.cutAlongPath_spec`, `SimpleGraph.blockAlongPathEquiv`, `SimpleGraph.cutAlongPathEquiv`, `SimpleGraph.blockCount_eq_of_blockCutGraph_iso_pathGraph`, `SimpleGraph.mem_blockAlongPath_cutAlongPath_iff`, `SimpleGraph.cutAlongPath_mem_inter_succ`, `SimpleGraph.blockAlongPath_inter_eq_empty_of_lt`, `SimpleGraph.blockAlongPath_inter_succ_eq_singleton`, `SimpleGraph.blockAlongPath_zero_inter_isCutVertex_eq_empty`, `SimpleGraph.blockAlongPath_zero_inter_isCutVertex_eq_singleton`, `SimpleGraph.blockAlongPath_last_inter_isCutVertex_eq_singleton`, `SimpleGraph.blockAlongPath_succ_inter_isCutVertex_eq_pair`, `SimpleGraph.cutAlongPath_coe_ne_succ`, `SimpleGraph.cutAlongPath_dist_bounds`, `SimpleGraph.blockAlongPath_pathGraphRevIso`, `SimpleGraph.cutAlongPath_pathGraphRevIso`.
- **Cycle-attachment decomposition and block-cut path extension/restriction**: `SimpleGraph.attachCycleDecompIso`, `SimpleGraph.liftAttachBlockCut`, `SimpleGraph.attachCycleNewCut`, `SimpleGraph.attachCycleNewBlock`, `SimpleGraph.attachCycleBlockCutExtend`, `SimpleGraph.attachCycleBlockCutRestrict`, `SimpleGraph.attachCycleInlInduceIso`, `SimpleGraph.pathGraphCongr`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Norman 1953](https://doi.org/10.2307/1969824), *The Dissimilarity Characteristic of Husimi Trees*; [Burkard & Krarup 1998](https://doi.org/10.1007/bf02684332), *A linear algorithm for the pos/neg-weighted 1-median problem on a cactus*


### Triangular, Square, and Ortho/Para Chain Cactus Graphs

`PaperLib.Combinatorics.CactusGraph.Chains` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/Chains.lean) · 45 public theorems · 14 definitions · 778 lines

Layer 3 theory of triangular cacti, chain triangular cacti, square cacti, chain square cacti, ortho-square and para-square blocks, and ortho-chain / para-chain square cacti built on canonical Mathlib `SimpleGraph` carriers and Layer 3 `CactusGraph.Basic` / `CactusGraph.Attach` APIs.

**Main declarations**

- **Triangular and chain triangular cacti**: `SimpleGraph.IsTriangularCactus`, `SimpleGraph.isTriangularCactus_iff`, `SimpleGraph.IsTriangularCactus.isCactus`, `SimpleGraph.Iso.isTriangularCactus_iff`, `SimpleGraph.IsTriangularCactus.attachTriangle`, `SimpleGraph.IsChainTriangularCactus`, `SimpleGraph.isChainTriangularCactus_iff`, `SimpleGraph.IsChainTriangularCactus.isTriangularCactus`, `SimpleGraph.Iso.isChainTriangularCactus_iff`.
- **Square, chain square, ortho-square, and para-square cacti**: `SimpleGraph.IsSquareCactus`, `SimpleGraph.isSquareCactus_iff`, `SimpleGraph.IsSquareCactus.isCactus`, `SimpleGraph.Iso.isSquareCactus_iff`, `SimpleGraph.IsSquareCactus.attachSquare`, `SimpleGraph.IsChainSquareCactus`, `SimpleGraph.isChainSquareCactus_iff`, `SimpleGraph.IsChainSquareCactus.isSquareCactus`, `SimpleGraph.Iso.isChainSquareCactus_iff`, `SimpleGraph.IsOrthoSquareBlock`, `SimpleGraph.isOrthoSquareBlock_iff`, `SimpleGraph.Iso.isOrthoSquareBlock_image_iff`, `SimpleGraph.IsParaSquareBlock`, `SimpleGraph.isParaSquareBlock_iff`, `SimpleGraph.Iso.isParaSquareBlock_image_iff`, `SimpleGraph.IsOrthoChainSquareCactus`, `SimpleGraph.isOrthoChainSquareCactus_iff`, `SimpleGraph.IsOrthoChainSquareCactus.isChainSquareCactus`, `SimpleGraph.Iso.isOrthoChainSquareCactus_iff`, `SimpleGraph.IsParaChainSquareCactus`, `SimpleGraph.isParaChainSquareCactus_iff`, `SimpleGraph.IsParaChainSquareCactus.isChainSquareCactus`, `SimpleGraph.Iso.isParaChainSquareCactus_iff`.
- **Ortho/para mutual exclusivity and characterization**: `SimpleGraph.IsOrthoSquareBlock.not_isParaSquareBlock_of_exists_ne_isCutVertex`, `SimpleGraph.isOrthoSquareBlock_iff_adj_of_ncard_le_two`, `SimpleGraph.isParaSquareBlock_iff_not_adj_of_ncard_le_two`, `SimpleGraph.isOrthoSquareBlock_iff_not_isParaSquareBlock`.
- **Concrete positive and negative witnesses**: `SimpleGraph.isTriangularCactus_cycleGraph_three`, `SimpleGraph.isChainTriangularCactus_cycleGraph_three`, `SimpleGraph.not_isSquareCactus_cycleGraph_three`, `SimpleGraph.not_isChainSquareCactus_cycleGraph_three`, `SimpleGraph.isChainTriangularCactus_twoTriangleCactus`, `SimpleGraph.isSquareCactus_cycleGraph_four`, `SimpleGraph.isChainSquareCactus_cycleGraph_four`, `SimpleGraph.isOrthoChainSquareCactus_cycleGraph_four`, `SimpleGraph.isParaChainSquareCactus_cycleGraph_four`, `SimpleGraph.not_isTriangularCactus_cycleGraph_four`, `SimpleGraph.not_isChainTriangularCactus_cycleGraph_four`, `SimpleGraph.orthoThreeSquareCactus`, `SimpleGraph.orthoThreeSquareCactus_def`, `SimpleGraph.paraThreeSquareCactus`, `SimpleGraph.paraThreeSquareCactus_def`, `SimpleGraph.isOrthoChainSquareCactus_orthoThreeSquareCactus`, `SimpleGraph.not_isParaChainSquareCactus_orthoThreeSquareCactus`, `SimpleGraph.isParaChainSquareCactus_paraThreeSquareCactus`, `SimpleGraph.not_isOrthoChainSquareCactus_paraThreeSquareCactus`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Sadeghieh, Alikhani, Ghanbari & Khalaf 2017](https://doi.org/10.1080/23311835.2017.1305638), *Hosoya polynomial of some cactus chains*; [Harary & Uhlenbeck 1953](https://doi.org/10.1073/pnas.39.4.315), *On the Number of Husimi Trees*


### Structural Characterizations of Cactus Graphs

`PaperLib.Combinatorics.CactusGraph.Characterization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/Characterization.lean) · 57 public theorems · 7 definitions · 1,450 lines

This module establishes the classical structural equivalences for cactus graphs on canonical Mathlib `SimpleGraph` carriers:

1. **Simple cycle subgraphs (`SimpleGraph.IsSimpleCycleSubgraph`)**: subgraphs `C : G.Subgraph` whose coerced graph `C.coe` is isomorphic to `cycleGraph n` for some `n ≥ 3`, proved equivalent to being the subgraph traced by a cycle walk `c.toSubgraph` (`c.IsCycle`).
2. **Unique edge-cycle property (`SimpleGraph.HasUniqueEdgeCycles`)**: no edge of `G` belongs to two distinct simple cycle subgraphs; invariant under graph isomorphism and hereditary under graph embeddings, induced subgraphs, and spanning subgraphs.
3. **2-connected block characterization (`SimpleGraph.IsTwoConnectedCactus`)**: every vertex subset `S : Set V` inducing a `2`-vertex-connected subgraph induces a cycle `cycleGraph n` (`n ≥ 3`); invariant under graph isomorphism and hereditary under graph embeddings and induced subgraphs.
4. **Four-way characterization (`SimpleGraph.isCactus_tfae`)**: for any finite connected simple graph `G`, the following are equivalent:
- `G.IsCactus` (every block is a singleton, edge, or cycle),
- `¬ SimpleGraph.diamondGraph.IsTopologicalMinor G` (no diamond topological minor / subdivision),
- `G.IsTwoConnectedCactus` (every `2`-vertex-connected induced subgraph is a cycle),
- `G.HasUniqueEdgeCycles` (every edge lies in at most one simple cycle subgraph). For arbitrary finite (possibly disconnected) graphs, the last three conditions remain equivalent (`SimpleGraph.not_isTopologicalMinor_diamondGraph_iff_isTwoConnectedCactus`, `SimpleGraph.isTwoConnectedCactus_iff_hasUniqueEdgeCycles`).
5. **Concrete witnesses**: `SimpleGraph.diamondGraph` fails all four conditions, while `cycleGraph n` (`n ≥ 3`, in particular `cycleGraph 4`) and `SimpleGraph.twoTriangleCactus` satisfy all four.

**Main declarations**

- `SimpleGraph.IsSimpleCycleSubgraph`, `SimpleGraph.isSimpleCycleSubgraph_def`, `SimpleGraph.isSimpleCycleSubgraph_iff`, `SimpleGraph.Iso.isSimpleCycleSubgraph_map_iff`, `SimpleGraph.Walk.IsCycle.isSimpleCycleSubgraph_toSubgraph`, `SimpleGraph.isSimpleCycleSubgraph_iff_exists_isCycle`, `SimpleGraph.IsSimpleCycleSubgraph.isVertexConnected_two`.
- `SimpleGraph.HasUniqueEdgeCycles`, `SimpleGraph.hasUniqueEdgeCycles_def`, `SimpleGraph.hasUniqueEdgeCycles_iff`, `SimpleGraph.Iso.hasUniqueEdgeCycles_iff`, `SimpleGraph.HasUniqueEdgeCycles.induce`, `SimpleGraph.HasUniqueEdgeCycles.mono`.
- `SimpleGraph.IsTwoConnectedCactus`, `SimpleGraph.isTwoConnectedCactus_def`, `SimpleGraph.isTwoConnectedCactus_iff`, `SimpleGraph.Iso.isTwoConnectedCactus_iff`, `SimpleGraph.IsTwoConnectedCactus.induce`, `SimpleGraph.not_isTopologicalMinor_induce`.
- `SimpleGraph.isCactus_iff_not_isTopologicalMinor_diamondGraph`, `SimpleGraph.not_isTopologicalMinor_diamondGraph_iff_isTwoConnectedCactus`, `SimpleGraph.isTwoConnectedCactus_iff_hasUniqueEdgeCycles`, `SimpleGraph.isCactus_iff_isTwoConnectedCactus`, `SimpleGraph.isCactus_iff_hasUniqueEdgeCycles`, `SimpleGraph.isCactus_tfae`.
- Concrete witnesses: `SimpleGraph.isTopologicalMinor_diamondGraph_self`, `SimpleGraph.not_isCactus_diamondGraph`, `SimpleGraph.not_isTwoConnectedCactus_diamondGraph`, `SimpleGraph.not_hasUniqueEdgeCycles_diamondGraph`, `SimpleGraph.not_isTopologicalMinor_diamondGraph_cycleGraph`, `SimpleGraph.isTwoConnectedCactus_cycleGraph`, `SimpleGraph.hasUniqueEdgeCycles_cycleGraph`, `SimpleGraph.not_isTopologicalMinor_diamondGraph_cycleGraph_four`, `SimpleGraph.isTwoConnectedCactus_cycleGraph_four`, `SimpleGraph.hasUniqueEdgeCycles_cycleGraph_four`, `SimpleGraph.not_isTopologicalMinor_diamondGraph_twoTriangleCactus`, `SimpleGraph.isTwoConnectedCactus_twoTriangleCactus`, `SimpleGraph.hasUniqueEdgeCycles_twoTriangleCactus`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Uhlenbeck 1953](https://doi.org/10.1073/pnas.39.4.315), *On the Number of Husimi Trees*; [Hedetniemi, Laskar & Pfaff 1986](https://doi.org/10.1016/0166-218x(86)90089-2), *A linear algorithm for finding a minimum dominating set in a cactus*


### Block Convexity, Cycle Metric, and Pointed Cycle Attachment

`PaperLib.Combinatorics.CactusGraph.CycleAttachment` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/CycleAttachment.lean) · 53 public theorems · 12 definitions · 848 lines

Reusable graph-theoretic foundations for block path convexity, dihedral automorphisms and shortest-path distances on `cycleGraph m`, and general pointed `m`-cycle attachment `attachCycle` on canonical `SimpleGraph` carriers under standard Lean axioms.

**Main declarations**

- **Block existence without finiteness and block path convexity**: `SimpleGraph.exists_isBlock_superset_of_connected`, `SimpleGraph.IsBlock.mem_support_of_isPath`, `SimpleGraph.IsBlock.induce_dist_eq`.
- **Cycle automorphisms, shortest-path metric, and edge count**: `SimpleGraph.cycleGraphRotateIso`, `SimpleGraph.cycleGraphReflectIso`, `SimpleGraph.cycleGraph_dist_eq`, `SimpleGraph.cycleGraph_dist_le_half`, `SimpleGraph.cycleGraph_dist_pos_iff`, `SimpleGraph.exists_cycleGraph_iso_zero_and_dist`, `SimpleGraph.cycleGraph_edgeSet_ncard`.
- **Pointed `m`-cycle attachment and structural preservation**: `SimpleGraph.attachGraphCongrLeft`, `SimpleGraph.attachCycle`, `SimpleGraph.attachCycle_def`, `SimpleGraph.attachCycleCongrLeft`, `SimpleGraph.attachCycleIso`, `SimpleGraph.pathGraphRevIso`, `SimpleGraph.attachCycleSwapIso`, `SimpleGraph.connected_attachCycle`, `SimpleGraph.isBlock_attachCycle_iff`, `SimpleGraph.blockCount_attachCycle`, `SimpleGraph.isCutVertex_attachCycle_iff_of_connected`, `SimpleGraph.IsCactus.attachCycle`, `SimpleGraph.IsUniformCactus.attachCycle`, `SimpleGraph.edgeSet_ncard_attachCycle`, `SimpleGraph.dist_attachCycle_inl_inr`, `SimpleGraph.dist_attachCycle_inl_inl`, `SimpleGraph.dist_attachCycle_inl_inr_of_connected`.
- **Concrete two-cycle cactus witness**: `SimpleGraph.isUniformCactus_attachCycle_cycleGraph_four`, `SimpleGraph.edgeSet_ncard_attachCycle_cycleGraph_four`, `SimpleGraph.blockCount_attachCycle_cycleGraph_four`, `SimpleGraph.isCutVertex_attachCycle_cycleGraph_four_iff`, `SimpleGraph.dist_attachCycle_cycleGraph_four_zero_inr_one`, `SimpleGraph.dist_attachCycle_cycleGraph_four_two_inr_one`, `SimpleGraph.not_isUniformCactus_attachCycle_cycleGraph_four_three`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Zmazek & Žerovnik 2003](https://doi.org/10.1016/s0166-218x(03)00452-9), *The obnoxious center problem on weighted cactus graphs*; [Burkard & Krarup 1998](https://doi.org/10.1007/bf02684332), *A linear algorithm for the pos/neg-weighted 1-median problem on a cactus*


### Cyclic Snakes, Variable Cyclic Snakes, and Canonical Inductive Model

`PaperLib.Combinatorics.CactusGraph.CyclicSnake` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/CyclicSnake.lean) · 68 public theorems · 23 definitions · 1,040 lines

Flags: 1 formalization caveat

Universe-polymorphic structural theory of uniform cyclic snakes ($kC_n$) and variable cyclic snakes on canonical `SimpleGraph` and `blockCutGraph` carriers under standard Lean axioms, without convenience finiteness typeclasses on the ambient vertex type.

**Main declarations**

- **Intrinsic cyclic snake and variable cyclic snake predicates**: `SimpleGraph.IsCyclicSnake`, `SimpleGraph.IsVariableCyclicSnake`, `SimpleGraph.IsVariableCyclicSnakeWithString`, `SimpleGraph.IsCyclicSnakeWithString`, `SimpleGraph.IsLinearCyclicSnake`, `SimpleGraph.IsEvenCyclicSnake`, `SimpleGraph.isLinearCyclicSnake_iff_forall_isBlock_dist`, `SimpleGraph.IsVariableCyclicSnake.edgeSet_ncard_eq`, `SimpleGraph.IsCyclicSnake.edgeSet_ncard_eq`.
- **Canonical recursive construction and existence**: `SimpleGraph.VariableSnakeCarrier`, `SimpleGraph.CyclicSnakeCarrier`, `SimpleGraph.variableSnakeAttachVertex`, `SimpleGraph.variableCyclicSnake`, `SimpleGraph.variableCyclicSnakeSuccIso`, `SimpleGraph.cyclicSnake`, `SimpleGraph.cyclicSnakeIsoVariable`, `SimpleGraph.cyclicSnakeSuccIso`, `SimpleGraph.variableSnakeBaseEmb`, `SimpleGraph.cyclicSnakeBaseEmb`, `SimpleGraph.variableSnakeFirstBlock`, `SimpleGraph.cyclicSnakeFirstBlock`, `SimpleGraph.variableSnakeLastBlock`, `SimpleGraph.variableSnakeLastCut`, `SimpleGraph.isVariableCyclicSnakeWithString_variableCyclicSnake`, `SimpleGraph.isVariableCyclicSnake_variableCyclicSnake`, `SimpleGraph.isCyclicSnakeWithString_cyclicSnake`, `SimpleGraph.isCyclicSnake_cyclicSnake`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Barrientos 2001](https://openalex.org/W132247431), *Graceful labelings of cyclic snakes*; [Harary & Uhlenbeck 1953](https://doi.org/10.1073/pnas.39.4.315), *On the Number of Husimi Trees*


### Classification of Cyclic Snakes and Concrete Cactus Witnesses

`PaperLib.Combinatorics.CactusGraph.CyclicSnakeClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/CyclicSnakeClassification.lean) · 13 public theorems · 1 definitions · 875 lines

Classification of finite-block-count cyclic snakes and variable cyclic snakes up to graph isomorphism (`nonempty_iso_variableCyclicSnake`, `nonempty_iso_cyclicSnake`), pointed end-block and reversal classification for `(k, n)`-cyclic snakes, and concrete positive and negative cactus and bouquet witnesses.

**Main declarations**

- **Isomorphism classification**: `SimpleGraph.IsVariableCyclicSnakeWithString.nonempty_iso_variableCyclicSnake`, `SimpleGraph.IsCyclicSnakeWithString.nonempty_iso_cyclicSnake`.
- **Pointed end-block and reversal classification**: `SimpleGraph.IsCyclicSnake.exists_blockCutGraphIso_firstBlock`, `SimpleGraph.IsCyclicSnake.exists_iso_cyclicSnake_firstBlock_of_phi`, `SimpleGraph.IsCyclicSnake.exists_iso_cyclicSnake_firstBlock`, `SimpleGraph.IsCyclicSnake.exists_iso_cyclicSnake_lastBlock_of_firstBlock`.
- **Concrete cyclic snake and non-snake witnesses**: `SimpleGraph.isCyclicSnake_cycleGraph_four`, `SimpleGraph.isCyclicSnake_twoSquareCactus`, `SimpleGraph.not_isCyclicSnake_pathGraph_three`, `SimpleGraph.threeSquareBouquet`, `SimpleGraph.threeSquareBouquet_def`, `SimpleGraph.isUniformCactus_threeSquareBouquet`, `SimpleGraph.blockCount_threeSquareBouquet`, `SimpleGraph.not_isCyclicSnake_threeSquareBouquet`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Barrientos 2001](https://openalex.org/W132247431), *Graceful labelings of cyclic snakes*; [Sadeghieh, Alikhani, Ghanbari & Khalaf 2017](https://doi.org/10.1080/23311835.2017.1305638), *Hosoya polynomial of some cactus chains*


### Fundamental-Cycle Characterization and Extremal Edge Bound for Cactus Graphs

`PaperLib.Combinatorics.CactusGraph.FundamentalCycles` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/FundamentalCycles.lean) · 6 public theorems · 2 definitions · 322 lines

Develops the spanning-tree fundamental-cycle characterization of finite cactus graphs and the sharp extremal edge bound `|E(G)| ≤ ⌊3(|V| - 1)/2⌋`.

**Main declarations**

- `SimpleGraph.HasDisjointFundamentalPaths`, `SimpleGraph.hasDisjointFundamentalPaths_def`, `SimpleGraph.hasDisjointFundamentalPaths_iff`: pairwise edge-disjointness of unique `T`-paths between endpoints of distinct co-tree chords relative to a spanning tree `T ≤ G`.
- `SimpleGraph.isCactus_iff_hasDisjointFundamentalPaths`: a finite graph `G` with spanning tree `T ≤ G` is a cactus iff `G.HasDisjointFundamentalPaths T hT`.
- `SimpleGraph.isCactus_iff_disjoint_fundamentalCycles`: equivalence in terms of pairwise edge-disjointness of the fundamental cycles `fundamentalCycle hTG hT hc`.
- `SimpleGraph.IsCactus.two_mul_card_edgeFinset_le`, `SimpleGraph.IsCactus.card_edgeFinset_le`: sharp edge bounds `2 * |E(G)| ≤ 3 * (|V| - 1)` and `|E(G)| ≤ ⌊3(|V| - 1)/2⌋`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Harary & Uhlenbeck 1953](https://doi.org/10.1073/pnas.39.4.315), *On the Number of Husimi Trees*; [Harary & Norman 1953](https://doi.org/10.2307/1969824), *The Dissimilarity Characteristic of Husimi Trees*


### Linear-Time DFS Recognition of Cactus Graphs

`PaperLib.Combinatorics.CactusGraph.Recognition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/CactusGraph/Recognition.lean) · 17 public theorems · 30 definitions · 1,217 lines

Flags: 1 formalization caveat

Formalizes adjacency-list representations on `Fin n`, a linear-time $O(|V| + |E|)$ depth-first search (DFS) cycle-marking decider for cactus graphs, its `Decidable` instance on `SimpleGraph (Fin n)`, and concrete positive and negative benchmark witnesses:

1. **Adjacency-list representation (`SimpleGraph.IsAdjList`, `SimpleGraph.CactusAdjListGraph`, `SimpleGraph.toAdjList`)**: duplicate-free adjacency lists on `Fin n` of total length `2 * |E|`.
2. **Linear-time DFS cycle-marking decider (`SimpleGraph.isCactusDFS`, `SimpleGraph.isCactusDFSSteps`, `SimpleGraph.instDecidableIsCactusFin`)**: iterative DFS spanning-tree and back-edge cycle marking with `isCactusDFSSteps n adj ≤ 3 * (n + |E| + 1)` (`SimpleGraph.isCactusDFSSteps_le`, `SimpleGraph.CactusAdjListGraph.isCactusDFSSteps_le_inputSize`) and exact correctness (`SimpleGraph.isCactusDFS_eq_true_iff`).
3. **Concrete benchmark witnesses**: `cycleGraph 4` and `twoTriangleCactusFin5` (`true`), and `diamondGraph` and `completeGraph (Fin 4)` (`false`).

**Main declarations**

- `SimpleGraph.IsAdjList`, `SimpleGraph.CactusAdjListGraph`, `SimpleGraph.toAdjList`, `SimpleGraph.IsAdjList.sum_length_eq_two_mul_card_edgeFinset`, `SimpleGraph.toCactusAdjListGraph`.
- `SimpleGraph.isCactusDFS`, `SimpleGraph.isCactusDFSSteps`, `SimpleGraph.isCactusDFSSteps_le`, `SimpleGraph.isCactusDFS_eq_true_iff`, `SimpleGraph.CactusAdjListGraph.isCactusDFS_eq_true_iff`, `SimpleGraph.CactusAdjListGraph.isCactusDFSSteps_le_inputSize`, `SimpleGraph.instDecidableIsCactusFin`.
- `SimpleGraph.twoTriangleCactusFin5`, `SimpleGraph.isCactusDFS_cycleGraph_four`, `SimpleGraph.isCactusDFS_twoTriangleCactusFin5`, `SimpleGraph.isCactusDFS_diamondGraph`, `SimpleGraph.isCactusDFS_completeGraph_four`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Tarjan 1972](https://doi.org/10.1137/0201010), *Depth-First Search and Linear Graph Algorithms*; [Hedetniemi, Laskar & Pfaff 1986](https://doi.org/10.1016/0166-218x(86)90089-2), *A linear algorithm for finding a minimum dominating set in a cactus*


