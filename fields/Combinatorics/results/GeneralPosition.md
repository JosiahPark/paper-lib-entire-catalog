# General Position

Area `PaperLib.Combinatorics.GeneralPosition` of DeepMind's PaperLib: 10 modules, 346 public theorems, 36 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 88 | General Position Sets, Variety Invariants, and Block-Graph Collapse |
| `ComponentPartition` | 19 | Partition Characterization of General Position Sets |
| `ConvexProduct` | 42 | Geodesic Convexity in Cartesian Products and $P_4$-Inner Isometric Edges |
| `Grid` | 8 | General Position Sets in Grid Graphs |
| `IsometricCover` | 34 | General Position Sets, Isometric Covers, Block Graphs, and Trees |
| `IsometricCoverExt` | 38 | Metric Characterizations, Isometric Covers, Partitions, and Bipartite General Position |
| `KneserLowerNumber` | 31 | General Position and Lower General Position Numbers of Kneser Graphs $K(n, 2)$ |
| `LowerNumber` | 29 | Maximal General Position Sets, Lower General Position Number, Trees, and Multipartite Graphs |
| `StrongResolving` | 33 | Strong Resolving Graphs, Outer General Position, and Cartesian Products |
| `UniversalLine` | 24 | Metric Lines and Universal Lines in Simple Graphs |

### General Position Sets, Variety Invariants, and Block-Graph Collapse

`PaperLib.Combinatorics.GeneralPosition.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/Basic.lean) · 88 public theorems · 12 definitions · 1,138 lines

Flags: 5 formalization caveats

This module develops the foundational theory of general position sets and their three standard variants (total, outer, and dual general position sets) on simple graphs:

1. **$X$-positionable vertices (`SimpleGraph.IsPositionable`)**: equivalence between shortest-path and shortest-walk formulations, internal-vertex avoidance, symmetry, reflexivity, adjacency, emptiness, and antitonicity.
2. **The general position variety (`SimpleGraph.IsGeneralPositionSet`, `SimpleGraph.IsTotalGeneralPositionSet`, `SimpleGraph.IsOuterGeneralPositionSet`, `SimpleGraph.IsDualGeneralPositionSet`)**: empty, singleton, and subset closure properties, connections to mutual visibility and total mutual visibility, and implication hierarchy.
3. **Simplicial vertices and general position numbers (`SimpleGraph.simplicialVerts`, `SimpleGraph.simplicialNumber`, `SimpleGraph.generalPositionNumber`, `SimpleGraph.totalGeneralPositionNumber`, `SimpleGraph.outerGeneralPositionNumber`, `SimpleGraph.dualGeneralPositionNumber`)**: finite attainment, cardinality upper bounds, mutual-visibility bound, and variety inequalities.
4. **Isomorphism invariance**: transport of positionability, all four general position predicates, simplicial vertices, and all five numerical invariants along graph isomorphisms `G ≃g H`.
5. **Characterizations and block-graph collapse**: characterization of total general position sets as subsets of `G.simplicialVerts` and `G.totalGeneralPositionNumber = G.simplicialNumber`, characterization of dual general position sets via geodesic convexity of the complement, simpliciality of non-cut vertices in connected block graphs, and collapse of all four invariants to `G.simplicialNumber` on finite connected block graphs.
6. **Concrete non-vacuity and separation witnesses**: non-hereditary dual general position sets on `cycleGraph 5`, exact evaluation on `completeGraph (Fin 4)` and `pathGraph 4`, and vanishing total general position number on `cycleGraph 5`.

**Main declarations**

- **Positionability**: `SimpleGraph.IsPositionable`, `SimpleGraph.isPositionable_def`, `SimpleGraph.isPositionable_iff`, `SimpleGraph.isPositionable_iff_walk`, `SimpleGraph.isPositionable_iff_internalVertices`, `SimpleGraph.IsPositionable.symm`, `SimpleGraph.isPositionable_self`, `SimpleGraph.Adj.isPositionable`, `SimpleGraph.isPositionable_empty`, `SimpleGraph.IsPositionable.anti`.
- **General position predicates**: `SimpleGraph.IsGeneralPositionSet`, `SimpleGraph.isGeneralPositionSet_def`, `SimpleGraph.isGeneralPositionSet_iff`, `SimpleGraph.isGeneralPositionSet_empty`, `SimpleGraph.isGeneralPositionSet_singleton`, `SimpleGraph.IsGeneralPositionSet.subset`, `SimpleGraph.IsGeneralPositionSet.isMutualVisibilitySet`, `SimpleGraph.IsTotalGeneralPositionSet`, `SimpleGraph.isTotalGeneralPositionSet_def`, `SimpleGraph.isTotalGeneralPositionSet_iff`, `SimpleGraph.isTotalGeneralPositionSet_empty`, `SimpleGraph.IsTotalGeneralPositionSet.subset`, `SimpleGraph.IsTotalGeneralPositionSet.isTotalMutualVisibilitySet`, `SimpleGraph.IsOuterGeneralPositionSet`, `SimpleGraph.isOuterGeneralPositionSet_def`, `SimpleGraph.isOuterGeneralPositionSet_iff`, `SimpleGraph.isOuterGeneralPositionSet_empty`, `SimpleGraph.isOuterGeneralPositionSet_singleton`, `SimpleGraph.IsOuterGeneralPositionSet.subset`, `SimpleGraph.IsTotalGeneralPositionSet.isOuterGeneralPositionSet`, `SimpleGraph.IsOuterGeneralPositionSet.isGeneralPositionSet`, `SimpleGraph.IsDualGeneralPositionSet`, `SimpleGraph.isDualGeneralPositionSet_def`, `SimpleGraph.isDualGeneralPositionSet_iff`, `SimpleGraph.isDualGeneralPositionSet_empty`, `SimpleGraph.IsTotalGeneralPositionSet.isDualGeneralPositionSet`, `SimpleGraph.IsDualGeneralPositionSet.isGeneralPositionSet`.
- **Simplicial & general position numbers**: `SimpleGraph.simplicialVerts`, `SimpleGraph.simplicialVerts_def`, `SimpleGraph.mem_simplicialVerts_iff`, `SimpleGraph.simplicialNumber`, `SimpleGraph.simplicialNumber_def`, `SimpleGraph.generalPositionNumber`, `SimpleGraph.generalPositionNumber_def`, `SimpleGraph.totalGeneralPositionNumber`, `SimpleGraph.totalGeneralPositionNumber_def`, `SimpleGraph.outerGeneralPositionNumber`, `SimpleGraph.outerGeneralPositionNumber_def`, `SimpleGraph.dualGeneralPositionNumber`, `SimpleGraph.dualGeneralPositionNumber_def`, finite attainment and upper bounds, and variety inequalities.
- **Isomorphism invariance**: `SimpleGraph.Iso.isPositionable_iff`, `SimpleGraph.Iso.isGeneralPositionSet_image_iff`, `SimpleGraph.Iso.isTotalGeneralPositionSet_image_iff`, `SimpleGraph.Iso.isOuterGeneralPositionSet_image_iff`, `SimpleGraph.Iso.isDualGeneralPositionSet_image_iff`, `SimpleGraph.Iso.simplicialVerts_image`, `SimpleGraph.Iso.simplicialNumber_eq`, `SimpleGraph.Iso.generalPositionNumber_eq`, `SimpleGraph.Iso.totalGeneralPositionNumber_eq`, `SimpleGraph.Iso.outerGeneralPositionNumber_eq`, `SimpleGraph.Iso.dualGeneralPositionNumber_eq`.
- **Characterizations & block-graph collapse**: `SimpleGraph.isTotalGeneralPositionSet_iff_subset_simplicialVerts`, `SimpleGraph.totalGeneralPositionNumber_eq_simplicialNumber`, `SimpleGraph.totalGeneralPositionNumber_eq_zero_iff_simplicialVerts_eq_empty`, `SimpleGraph.isDualGeneralPositionSet_iff_isGeneralPositionSet_and_isConvexSet_compl`, `SimpleGraph.isDualGeneralPositionSet_of_subset_simplicialVerts`, `SimpleGraph.IsBlockGraph.isSimplicial_of_not_isCutVertex`, `SimpleGraph.IsBlockGraph.generalPositionNumber_eq_simplicialNumber`, `SimpleGraph.IsBlockGraph.variety_eq_simplicialNumber`.
- **Concrete witnesses**: `SimpleGraph.isDualGeneralPositionSet_cycleGraph_five_pair`, `SimpleGraph.not_isDualGeneralPositionSet_cycleGraph_five_singleton`, `SimpleGraph.totalGeneralPositionNumber_completeGraph_fin_four`, `SimpleGraph.generalPositionNumber_pathGraph_four`.

**Literature-linked results**

- *theorem, close match* — Inequality chains relating gp_t, gp_o, gp_d, and gp, simplicial-vertex characterization of total general position, complement geodesic convexity of dual general position, and equality of all four invariants on block graphs. (88 declarations; Manuel & Klavžar 2018; Manuel & Klavžar 2018; Anand, Ullas Chandran, Changat et al. 2019; Klavžar & Yero 2019)

**Sources**: [Manuel & Klavžar 2018](https://doi.org/10.1017/s0004972718000473), *A general position problem in graph theory*; [Manuel & Klavžar 2018](https://doi.org/10.3233/fi-2018-1748), *The Graph Theory General Position Problem on Some Interconnection Networks*; [Anand, Ullas Chandran, Changat et al. 2019](https://doi.org/10.1016/j.amc.2019.04.064), *Characterization of general position sets and its applications to cographs and bipartite graphs*; [Klavžar & Yero 2019](https://doi.org/10.1515/math-2019-0088), *The general position problem and strong resolving graphs*; [Harary 1963](https://doi.org/10.4153/cmb-1963-001-x), *A Characterization of Block-Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*


### Partition Characterization of General Position Sets

`PaperLib.Combinatorics.GeneralPosition.ComponentPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/ComponentPartition.lean) · 19 public theorems · 3 definitions · 354 lines

This module develops the Anand–Chandran–Changat–Klavžar–Thomas (2019) characterization of general position sets `S : Set V` in a simple graph `G : SimpleGraph V` in terms of the connected components of the induced subgraph `G.induce S`: `S` is a general position set if and only if every component of `G.induce S` is a clique in `G` and the component vertex subsets form a distance-constant, in-transitive partition of `S`. Both an unconditional extended-distance formulation (`edist` + `Reachable`) and a connected finite-distance (`G.dist`) formulation are established.

**Main declarations**

- **Distance-constant and in-transitive partitions**: `SimpleGraph.IsDistanceConstant`, `SimpleGraph.isDistanceConstant_def`, `SimpleGraph.isDistanceConstant_iff`, `SimpleGraph.isDistanceConstant_empty`, `SimpleGraph.isDistanceConstant_singleton`, `SimpleGraph.Connected.isDistanceConstant_iff_dist`, `SimpleGraph.IsIntransitivePartition`, `SimpleGraph.isIntransitivePartition_def`, `SimpleGraph.isIntransitivePartition_iff`, `SimpleGraph.isIntransitivePartition_empty`, `SimpleGraph.isIntransitivePartition_singleton_iff`, `SimpleGraph.Connected.isIntransitivePartition_iff_dist`, `SimpleGraph.induceComponentSets`, `SimpleGraph.induceComponentSets_def`, `SimpleGraph.mem_induceComponentSets`, `SimpleGraph.induceComponentSets_empty`, `SimpleGraph.sUnion_induceComponentSets`.
- **Partition characterization theorems**: `SimpleGraph.isGeneralPositionSet_iff_induceComponentSets`, `SimpleGraph.Connected.isGeneralPositionSet_iff_components`.

**Literature-linked results**

- *theorem, close match* — Anand-Ullas Chandran-Changat-Klavzar-Thomas theorem characterizing general position sets via cliques and distance-intransitive induced component partitions. (19 declarations; Anand, Ullas Chandran, Changat et al. 2019; Manuel & Klavžar 2018)

**Sources**: [Anand, Ullas Chandran, Changat et al. 2019](https://doi.org/10.1016/j.amc.2019.04.064), *Characterization of general position sets and its applications to cographs and bipartite graphs*; [Manuel & Klavžar 2018](https://doi.org/10.1017/s0004972718000473), *A general position problem in graph theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Geodesic Convexity in Cartesian Products and $P_4$-Inner Isometric Edges

`PaperLib.Combinatorics.GeneralPosition.ConvexProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/ConvexProduct.lean) · 42 public theorems · 3 definitions · 1,141 lines

This module develops subgraph Cartesian products, the characterization of geodesically convex subgraphs in binary and finite-indexed Cartesian product graphs (Hammack–Imrich–Klavžar 2011, Lemma 6.5), $P_4$-inner isometric edges, and vanishing dual general position numbers:

1. **Subgraph Cartesian products and geodesic convexity**:
- Binary subgraph Cartesian product `SimpleGraph.Subgraph.boxProd`, membership and adjacency API, monotonicity, bottom/top identities, inducedness preservation `SimpleGraph.Subgraph.boxProd_isInduced_of_isInduced`, and the product characterization `SimpleGraph.Subgraph.isConvex_boxProd_iff` of geodesically convex subgraphs of `G □ H` for connected factors `G` and `H`.
- Finite-indexed subgraph Cartesian product `SimpleGraph.Subgraph.piBoxProd`, membership and adjacency API, inducedness preservation, and the product characterization `SimpleGraph.Subgraph.isConvex_piBoxProd_iff` for nonempty finite families of connected graphs.
2. **$P_4$-inner isometric edges**:
- `SimpleGraph.IsP4InnerIsometricEdge`, characterizing edges `s(x, y)` arising as the middle edge of an isometrically embedded 4-vertex path `pathGraph 4 ↪g G`.
- Distance-3 endpoint characterization `SimpleGraph.isP4InnerIsometricEdge_iff_exists_edist_eq_three` and graph isomorphism invariance `SimpleGraph.Iso.isP4InnerIsometricEdge_iff`.
3. **Vanishing dual general position numbers via $P_4$-inner isometric edges**:
- Endpoint-pair exclusion `SimpleGraph.IsP4InnerIsometricEdge.not_both_mem_of_isDualGeneralPositionSet` and local vertex exclusion `SimpleGraph.not_mem_of_isDualGeneralPositionSet_of_isP4InnerIsometricEdge`.
- Vanishing dual general position sets and `dualGeneralPositionNumber = 0` when every edge is $P_4$-inner isometric (`SimpleGraph.eq_empty_of_isDualGeneralPositionSet_of_forall_isP4InnerIsometricEdge`, `SimpleGraph.dualGeneralPositionNumber_eq_zero_of_forall_isP4InnerIsometricEdge`).
- Girth-`6` and minimum-degree-`2` sufficient condition for $P_4$-inner isometric edges (`SimpleGraph.isP4InnerIsometricEdge_of_six_le_egirth_of_two_le_degree`, `SimpleGraph.isP4InnerIsometricEdge_of_six_le_egirth`) and the exact equivalence `SimpleGraph.dualGeneralPositionNumber_eq_zero_iff_two_le_minDegree_of_six_le_girth` for finite connected graphs of girth at least `6`.
4. **Concrete non-vacuity witnesses**:
- Positive and negative $P_4$-inner isometric edge witnesses on `pathGraph 4` (`SimpleGraph.isP4InnerIsometricEdge_pathGraph_four_middle`, `SimpleGraph.not_isP4InnerIsometricEdge_pathGraph_four_end`).
- Positive and negative subgraph convexity witnesses on `pathGraph 3 □ pathGraph 3` (`SimpleGraph.isConvex_boxProd_witness`, `SimpleGraph.isConvex_boxProd_bot_witness`, `SimpleGraph.not_isConvex_boxProd_lShape_witness`).
- Vanishing dual general position witness on `cycleGraph 6` (`SimpleGraph.dualGeneralPositionNumber_cycleGraph_six`) and girth-`5` sharpness witness on `cycleGraph 5` (`SimpleGraph.two_le_dualGeneralPositionNumber_cycleGraph_five`).

**Main declarations**

- **Binary subgraph Cartesian products**: `SimpleGraph.Subgraph.boxProd`, `SimpleGraph.Subgraph.boxProd_def`, `SimpleGraph.Subgraph.mem_verts_boxProd`, `SimpleGraph.Subgraph.boxProd_adj`, `SimpleGraph.Subgraph.boxProd_adj_left`, `SimpleGraph.Subgraph.boxProd_adj_right`, `SimpleGraph.Subgraph.boxProd_bot_left`, `SimpleGraph.Subgraph.boxProd_bot_right`, `SimpleGraph.Subgraph.boxProd_top_top`, `SimpleGraph.Subgraph.boxProd_mono`, `SimpleGraph.Subgraph.boxProd_isInduced_of_isInduced`, `SimpleGraph.Subgraph.isConvex_top_induce_iff`, `SimpleGraph.Subgraph.IsInduced.eq_of_verts_eq`, `SimpleGraph.Subgraph.IsConvex.boxProd`, `SimpleGraph.Subgraph.isConvex_boxProd_iff`.
- **Indexed subgraph Cartesian products**: `SimpleGraph.Subgraph.piBoxProd`, `SimpleGraph.Subgraph.piBoxProd_def`, `SimpleGraph.Subgraph.mem_verts_piBoxProd`, `SimpleGraph.Subgraph.piBoxProd_adj`, `SimpleGraph.Subgraph.piBoxProd_eq_bot_of_exists_eq_bot`, `SimpleGraph.Subgraph.piBoxProd_top`, `SimpleGraph.Subgraph.piBoxProd_mono`, `SimpleGraph.Subgraph.piBoxProd_isInduced_of_isInduced`, `SimpleGraph.Subgraph.IsConvex.piBoxProd`, `SimpleGraph.Subgraph.isConvex_piBoxProd_iff`.
- **$P_4$-inner isometric edges**: `SimpleGraph.IsP4InnerIsometricEdge`, `SimpleGraph.isP4InnerIsometricEdge_def`, `SimpleGraph.isP4InnerIsometricEdge_iff`, `SimpleGraph.IsP4InnerIsometricEdge.mem_edgeSet`, `SimpleGraph.isP4InnerIsometricEdge_iff_exists_edist_eq_three`, `SimpleGraph.Iso.isP4InnerIsometricEdge_iff`.
- **Vanishing dual general position numbers**: `SimpleGraph.IsP4InnerIsometricEdge.not_both_mem_of_isDualGeneralPositionSet`, `SimpleGraph.not_mem_of_isDualGeneralPositionSet_of_isP4InnerIsometricEdge`, `SimpleGraph.eq_empty_of_isDualGeneralPositionSet_of_forall_isP4InnerIsometricEdge`, `SimpleGraph.dualGeneralPositionNumber_eq_zero_of_forall_isP4InnerIsometricEdge`, `SimpleGraph.isP4InnerIsometricEdge_of_six_le_egirth_of_two_le_degree`, `SimpleGraph.isP4InnerIsometricEdge_of_six_le_egirth`, `SimpleGraph.dualGeneralPositionNumber_eq_zero_iff_two_le_minDegree_of_six_le_girth`.
- **Concrete witnesses**: `SimpleGraph.isP4InnerIsometricEdge_pathGraph_four_middle`, `SimpleGraph.not_isP4InnerIsometricEdge_pathGraph_four_end`, `SimpleGraph.isConvex_boxProd_witness`, `SimpleGraph.isConvex_boxProd_bot_witness`, `SimpleGraph.not_isConvex_boxProd_lShape_witness`, `SimpleGraph.dualGeneralPositionNumber_cycleGraph_six`, `SimpleGraph.two_le_dualGeneralPositionNumber_cycleGraph_five`.

**Literature-linked results**

- *theorem, exact match* — Characterization of nonempty geodesically convex subgraphs of a Cartesian product of connected graphs as Cartesian products of geodesically convex factor subgraphs. (1 declaration; Hammack, Imrich & Klavžar 2011)
- *theorem, close match* — Geodesic convexity in finite Cartesian products and Tian-Klavzar characterization of graphs of girth at least six having vanishing dual general position number. (41 declarations; Hammack, Imrich & Klavžar 2011; Tian & Klavžar 2024; Klavžar, Patkós, Rus & Yero 2021)

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Tian & Klavžar 2024](https://doi.org/10.1007/s40840-024-01788-z), *Variety of General Position Problems in Graphs*; [Klavžar, Patkós, Rus & Yero 2021](https://doi.org/10.1007/s00025-021-01438-x), *On General Position Sets in Cartesian Products*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### General Position Sets in Grid Graphs

`PaperLib.Combinatorics.GeneralPosition.Grid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/Grid.lean) · 8 public theorems · 1 definitions · 599 lines

This module establishes foundational general-position properties of finite grid graphs `pathGraph r □ pathGraph s`:

1. **Corner and degree-two constraints (`SimpleGraph.ncard_le_three_of_zero_mem_pathGraph_boxProd`, `SimpleGraph.ncard_le_three_of_degree_eq_two_pathGraph_boxProd`, `SimpleGraph.ne_of_mem_isGeneralPositionSet_pathGraph_boxProd_zero`)**: any general position set containing a degree-two corner vertex has cardinality at most `3`, and its non-corner vertices have pairwise distinct coordinates.
2. **Exact general position numbers of grids (`SimpleGraph.generalPositionNumber_pathGraph_two_boxProd_two`, `SimpleGraph.generalPositionNumber_pathGraph_two_boxProd`, `SimpleGraph.ncard_le_four_of_isGeneralPositionSet_pathGraph_boxProd`, `SimpleGraph.generalPositionNumber_pathGraph_boxProd`)**: universal upper bound `≤ 4` on `pathGraph r □ pathGraph s` via the Erdős–Szekeres monotone-triple pigeonhole argument, together with exact values `gp(P_2 □ P_2) = 2`, `gp(P_2 □ P_s) = 3` (`3 ≤ s`), and `gp(P_r □ P_s) = 4` (`3 ≤ r, 3 ≤ s`).

**Main declarations**

- **Corner & coordinate properties**: `SimpleGraph.ncard_le_three_of_zero_mem_pathGraph_boxProd`, `SimpleGraph.ncard_le_three_of_degree_eq_two_pathGraph_boxProd`, `SimpleGraph.ne_of_mem_isGeneralPositionSet_pathGraph_boxProd_zero`.
- **General position numbers**: `SimpleGraph.generalPositionNumber_pathGraph_two_boxProd_two`, `SimpleGraph.generalPositionNumber_pathGraph_two_boxProd`, `SimpleGraph.ncard_le_four_of_isGeneralPositionSet_pathGraph_boxProd`, `SimpleGraph.generalPositionNumber_pathGraph_boxProd_le_four`, `SimpleGraph.generalPositionNumber_pathGraph_boxProd`.

**Literature-linked results**

- *theorem, close match* — Exact evaluation of the general position number of finite two-dimensional grid graphs P_m boxProd P_n (equal to 3 on ladders and 4 when m, n >= 3). (8 declarations; Manuel & Klavžar 2018; Klavžar, Patkós, Rus & Yero 2021; Manuel & Klavžar 2018)

**Sources**: [Manuel & Klavžar 2018](https://doi.org/10.3233/fi-2018-1748), *The Graph Theory General Position Problem on Some Interconnection Networks*; [Klavžar, Patkós, Rus & Yero 2021](https://doi.org/10.1007/s00025-021-01438-x), *On General Position Sets in Cartesian Products*; [Manuel & Klavžar 2018](https://doi.org/10.1017/s0004972718000473), *A general position problem in graph theory*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### General Position Sets, Isometric Covers, Block Graphs, and Trees

`PaperLib.Combinatorics.GeneralPosition.IsometricCover` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/IsometricCover.lean) · 34 public theorems · 1 definitions · 630 lines

Foundational API extending `SimpleGraph.IsGeneralPositionSet` and `SimpleGraph.generalPositionNumber` (`PaperLib.Combinatorics.GeneralPosition.Basic`) in simple graphs `G : SimpleGraph V` (Manuel–Klavžar 2018), reusing `PaperLib.SimpleGraph.Subgraph.IsConvex` and `PaperLib.SimpleGraph.IsBlockGraph` (`PaperLib.Combinatorics.SimpleGraph.BlockGraph.Basic`) and `PaperLib.SimpleGraph.IsGeodesicBetween` / `PaperLib.SimpleGraph.IsCollinearTriple` (`PaperLib.Combinatorics.SimpleGraph.IntervalIndex.Basic`).

**Main declarations**

- **Walk, betweenness, and clique characterizations**: `SimpleGraph.isGeneralPositionSet_iff_encard_le_two`, `SimpleGraph.isGeneralPositionSet_iff_forall_not_isGeodesicBetween`, `SimpleGraph.isGeneralPositionSet_iff_forall_not_isCollinearTriple`, `SimpleGraph.IsGeneralPositionSet.of_encard_le_two`, `SimpleGraph.IsClique.isGeneralPositionSet`, `SimpleGraph.isGeneralPositionSet_top`, `SimpleGraph.Iso.isGeneralPositionSet_preimage_iff`, `SimpleGraph.exists_finset_isGeneralPositionSet_card_eq`, `SimpleGraph.one_le_generalPositionNumber`, `SimpleGraph.two_le_generalPositionNumber`, `SimpleGraph.generalPositionNumber_top`.
- **Isometric cover lemma and subgraph transport**: `SimpleGraph.Subgraph.IsIsometricCover`, `SimpleGraph.Subgraph.isIsometricCover_def`, `SimpleGraph.Subgraph.isIsometricCover_iff`, `SimpleGraph.Subgraph.isGeneralPositionSet_image_iff_of_edist_eq`, `SimpleGraph.Subgraph.isGeneralPositionSet_preimage_of_edist_eq`, `SimpleGraph.Subgraph.IsConvex.isGeneralPositionSet_image`, `SimpleGraph.Subgraph.IsConvex.isGeneralPositionSet_preimage`, `SimpleGraph.Subgraph.IsConvex.generalPositionNumber_coe_le`, `SimpleGraph.Subgraph.IsIsometricCover.generalPositionNumber_le_sum`.
- **Simplicial bridges for block graphs and trees**: `SimpleGraph.IsSimplicial.not_isGeodesicBetween`, `SimpleGraph.isGeneralPositionSet_isSimplicial`, `SimpleGraph.IsBlockGraph.generalPositionNumber_eq_ncard_isSimplicial`, `SimpleGraph.IsBlockGraph.generalPositionNumber_eq_card_isSimplicial`, `SimpleGraph.IsTree.isSimplicial_iff_degree_le_one`, `SimpleGraph.IsTree.generalPositionNumber_eq_card_leaves`, `SimpleGraph.generalPositionNumber_pathGraph`.

**Literature-linked results**

- *theorem, close match* — Manuel-Klavzar isometric-cover upper bound for general position numbers, convex-subgraph heredity, simplicial characterization on block graphs, and exact formulas for cliques, trees, paths, and 4-cycles. (34 declarations; Manuel & Klavžar 2018; Harary 1963; Manuel & Klavžar 2018)

**Sources**: [Manuel & Klavžar 2018](https://doi.org/10.1017/s0004972718000473), *A general position problem in graph theory*; [Harary 1963](https://doi.org/10.4153/cmb-1963-001-x), *A Characterization of Block-Graphs*; [Manuel & Klavžar 2018](https://doi.org/10.3233/fi-2018-1748), *The Graph Theory General Position Problem on Some Interconnection Networks*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Metric Characterizations, Isometric Covers, Partitions, and Bipartite General Position

`PaperLib.Combinatorics.GeneralPosition.IsometricCoverExt` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/IsometricCoverExt.lean) · 38 public theorems · 5 definitions · 991 lines

This module develops structural and metric characterizations of general position sets in simple graphs, the isometric-cover upper bound, component-partition characterizations, bipartite independence, and isometric embeddings into Cartesian products and cycles:

1. **Metric characterizations (`SimpleGraph.isPositionable_iff_edist_ne`, `SimpleGraph.Preconnected.isGeneralPositionSet_iff_dist_lt`)**: equivalence between `IsPositionable` / `IsGeneralPositionSet` and avoidance of triangle equality in `edist` (and `dist` on reachable/preconnected graphs).
2. **Isometric maps and covers (`SimpleGraph.generalPositionNumber_le_of_forall_edist_eq`, `SimpleGraph.generalPositionNumber_le_sum_of_isometricCover`)**: preservation of general position sets along distance-preserving maps and isometric subgraphs, and the isometric-cover inequality $\mathrm{gp}(G) \le \sum_i \mathrm{gp}(H_i)$.
3. **Component-partition characterization and bipartite graphs (`SimpleGraph.IsDistanceConstantPartition`, `SimpleGraph.IsIntransitiveDistancePartition`, `SimpleGraph.Connected.isGeneralPositionSet_iff_isClique_and_isIntransitiveDistancePartition`, `SimpleGraph.Connected.isIndepSet_of_isBipartite_of_three_le_ncard`)**: characterization of general position sets in connected graphs via clique components forming an intransitive distance-constant partition, independence of general position sets of size at least `3` in connected bipartite graphs, and a disconnected sharpness counterexample $K_2 \sqcup K_1$.
4. **Product-layer and cycle-arc isometries (`SimpleGraph.edist_boxProdLeft`, `SimpleGraph.edist_prod_map_of_edist_eq`, `SimpleGraph.edist_induce_prod_of_edist_eq`, `SimpleGraph.isConvexSet_Icc_pathGraph`, `SimpleGraph.edist_pathGraph_cycleGraph_add`)**: isometricity of layers and Cartesian products of isometric maps/subsets, convexity of intervals in `pathGraph n`, and isometric embeddings of paths of order $m \le \lfloor s/2 \rfloor + 1$ into `cycleGraph s`.

**Main declarations**

- **Metric characterizations**: `SimpleGraph.isPositionable_of_not_reachable`, `SimpleGraph.isPositionable_iff_edist_ne`, `SimpleGraph.isPositionable_iff_dist_ne`, `SimpleGraph.Preconnected.isPositionable_iff_dist_ne`, `SimpleGraph.Preconnected.isPositionable_iff_dist_lt`, `SimpleGraph.isGeneralPositionSet_iff_edist_ne`, `SimpleGraph.Preconnected.isGeneralPositionSet_iff_dist_ne`, `SimpleGraph.Preconnected.isGeneralPositionSet_iff_dist_lt`, `SimpleGraph.Preconnected.isGeneralPositionSet_iff_forall_ne_dist_lt`.
- **Isometric embeddings & covers**: `SimpleGraph.isPositionable_preimage_of_forall_edist_eq`, `SimpleGraph.isGeneralPositionSet_image_iff_of_forall_edist_eq`, `SimpleGraph.isGeneralPositionSet_preimage_of_forall_edist_eq`, `SimpleGraph.generalPositionNumber_le_of_forall_edist_eq`, `SimpleGraph.Subgraph.isGeneralPositionSet_preimage_of_edist_eq`, `SimpleGraph.Subgraph.ncard_inter_le_generalPositionNumber_of_edist_eq`, `SimpleGraph.ncard_inter_le_generalPositionNumber_of_edist_eq`, `SimpleGraph.generalPositionNumber_le_sum_of_isometricCover`, `SimpleGraph.generalPositionNumber_le_sum_of_isometricSet_cover`.
- **Partitions & bipartite graphs**: `SimpleGraph.inducedComponentPartition`, `SimpleGraph.inducedComponentPartition_def`, `SimpleGraph.mem_inducedComponentPartition_iff`, `SimpleGraph.IsDistanceConstantPartition`, `SimpleGraph.isDistanceConstantPartition_def`, `SimpleGraph.isDistanceConstantPartition_iff`, `SimpleGraph.IsIntransitiveDistancePartition`, `SimpleGraph.isIntransitiveDistancePartition_def`, `SimpleGraph.isIntransitiveDistancePartition_iff`, `SimpleGraph.Connected.isGeneralPositionSet_iff_isClique_and_isIntransitiveDistancePartition`, `SimpleGraph.Connected.isIndepSet_of_isBipartite_of_three_le_ncard`, `SimpleGraph.Connected.isIndepSet_of_isBipartite_of_three_le_generalPositionNumber`, `SimpleGraph.exists_isBipartite_disconnected_three_le_not_isIndepSet`.
- **Product & cycle isometries**: `SimpleGraph.Reachable.dist_boxProd_eq`, `SimpleGraph.Connected.dist_boxProd_eq`, `SimpleGraph.edist_boxProdLeft`, `SimpleGraph.edist_boxProdRight`, `SimpleGraph.edist_prod_map_of_edist_eq`, `SimpleGraph.induceProdIsoBoxProd`, `SimpleGraph.induceProdIsoBoxProd_apply`, `SimpleGraph.induceProdIsoBoxProd_symm_apply`, `SimpleGraph.edist_induce_prod_of_edist_eq`, `SimpleGraph.isConvexSet_Icc_pathGraph`, `SimpleGraph.edist_induce_Icc_pathGraph`, `SimpleGraph.edist_pathGraph_cycleGraph_add`.

**Literature-linked results**

- *theorem, close match* — Extended-distance characterizations of positionability, isometric-cover bounds, independence of general position sets of size >= 3 in connected bipartite graphs, and L1 distance additivity in Cartesian products. (38 declarations; Manuel & Klavžar 2018; Anand, Ullas Chandran, Changat et al. 2019; Klavžar, Patkós, Rus & Yero 2021)

**Sources**: [Anand, Ullas Chandran, Changat et al. 2019](https://doi.org/10.1016/j.amc.2019.04.064), *Characterization of general position sets and its applications to cographs and bipartite graphs*; [Manuel & Klavžar 2018](https://doi.org/10.1017/s0004972718000473), *A general position problem in graph theory*; [Klavžar, Patkós, Rus & Yero 2021](https://doi.org/10.1007/s00025-021-01438-x), *On General Position Sets in Cartesian Products*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### General Position and Lower General Position Numbers of Kneser Graphs $K(n, 2)$

`PaperLib.Combinatorics.GeneralPosition.KneserLowerNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/KneserLowerNumber.lean) · 31 public theorems · 2 definitions · 1,081 lines

This module characterizes shortest-path distances, general position sets, maximal general position sets, the lower general position number $\mathrm{gp}^{-}(K(n, 2))$, and the general position number $\mathrm{gp}(K(n, 2))$ for Kneser graphs `kneserGraph V 2` on finite types $V$ with $|V| \ge 3$:

1. **Canonical general position families (`SimpleGraph.kneserGraphTwoStar`, `SimpleGraph.kneserGraphTwoFourSubset`)**: star families $\{s \mid x \in s\}$ of cardinality $|V| - 1$ and $4$-subset families $\{s \mid s \subseteq F\}$ ($|F| = 4$) of cardinality $6$.
2. **Distances and small-$|V|$ degeneracy**: for $|V| = 3$, `kneserGraph V 2 = ⊥`; for $|V| = 4$, every connected component of `kneserGraph V 2` has at most $2$ vertices (no path has length $\ge 2$), so every vertex subset is a general position set; for $|V| \ge 5$, distinct vertices $s \ne t$ lie at distance $1$ when disjoint and $2$ otherwise.
3. **Classification of general position and maximal general position sets (`5 ≤ Fintype.card V`)**: a subset $S$ is a general position set of `kneserGraph V 2` iff it is a clique (pairwise disjoint $2$-subsets), contained in a star `kneserGraphTwoStar x`, or contained in a $4$-subset family `kneserGraphTwoFourSubset F` ($|F| = 4$); maximal general position sets are exactly maximum cliques of size $\lfloor |V|/2 \rfloor$ (when $|V| \ge 6$), full stars, and full $4$-subset families.
4. **Exact formulas (`3 ≤ Fintype.card V`)**: exact piecewise values of `(kneserGraph V 2).lowerGeneralPositionNumber` (Di Stefano et al., *Discuss. Math. Graph Theory* 44, 2024, Thm. 13) and `(kneserGraph V 2).generalPositionNumber` (including Ghorbani et al., 2021, for $|V| \ge 7$).
5. **Concrete witnesses**: explicit evaluations on `Fin 3`, `Fin 4`, `Fin 5`, `Fin 6`, `Fin 7`, `Fin 8`, and `Fin 12`, together with a maximal general position star witness separating $\mathrm{gp}^{-}$ from $\mathrm{gp}$ on `kneserGraph (Fin 5) 2`.

**Main declarations**

- **Families**: `SimpleGraph.kneserGraphTwoStar`, `SimpleGraph.kneserGraphTwoStar_def`, `SimpleGraph.mem_kneserGraphTwoStar`, `SimpleGraph.ncard_kneserGraphTwoStar`, `SimpleGraph.kneserGraphTwoFourSubset`, `SimpleGraph.kneserGraphTwoFourSubset_def`, `SimpleGraph.mem_kneserGraphTwoFourSubset`, `SimpleGraph.ncard_kneserGraphTwoFourSubset`.
- **Distances & degeneracy**: `SimpleGraph.kneserGraph.reachable_two_iff_eq_or_adj`, `SimpleGraph.kneserGraph.isGeneralPositionSet_two_of_card_eq_three`, `SimpleGraph.kneserGraph.isGeneralPositionSet_two_of_card_eq_four`, `SimpleGraph.kneserGraph.edist_eq_two_of_not_disjoint`, `SimpleGraph.kneserGraph.edist_eq_one_or_two`, `SimpleGraph.kneserGraph.dist_eq_one_or_two`.
- **Classifications**: `SimpleGraph.kneserGraph.isGeneralPositionSet_two_iff`, `SimpleGraph.kneserGraph.isMaximalGeneralPositionSet_two_iff`.
- **Exact formulas**: `SimpleGraph.lowerGeneralPositionNumber_kneserGraph_two`, `SimpleGraph.generalPositionNumber_kneserGraph_two`.
- **Witnesses**: `SimpleGraph.lowerGeneralPositionNumber_kneserGraph_fin_three_two`, `SimpleGraph.generalPositionNumber_kneserGraph_fin_three_two`, `SimpleGraph.lowerGeneralPositionNumber_kneserGraph_fin_four_two`, `SimpleGraph.generalPositionNumber_kneserGraph_fin_four_two`, `SimpleGraph.lowerGeneralPositionNumber_kneserGraph_fin_five_two`, `SimpleGraph.generalPositionNumber_kneserGraph_fin_five_two`, `SimpleGraph.isMaximalGeneralPositionSet_kneserGraphTwoStar_fin_five`, `SimpleGraph.lowerGeneralPositionNumber_kneserGraph_fin_six_two`, `SimpleGraph.generalPositionNumber_kneserGraph_fin_six_two`, `SimpleGraph.lowerGeneralPositionNumber_kneserGraph_fin_seven_two`, `SimpleGraph.generalPositionNumber_kneserGraph_fin_seven_two`, `SimpleGraph.lowerGeneralPositionNumber_kneserGraph_fin_eight_two`, `SimpleGraph.generalPositionNumber_kneserGraph_fin_eight_two`, `SimpleGraph.lowerGeneralPositionNumber_kneserGraph_fin_twelve_two`, `SimpleGraph.generalPositionNumber_kneserGraph_fin_twelve_two`.

**Literature-linked results**

- *theorem, close match* — Diameter-2 distance dichotomy in K(n, 2), classification of general position and maximal general position sets, and exact formulas for gp(K(n, 2)) and gp^-(K(n, 2)). (31 declarations; Patkós 2020; Ghorbani, Klavžar, Maimani et al. 2021; Di Stefano, Klavžar, Krishnakumar et al. 2024)

**Sources**: [Patkós 2020](https://doi.org/10.26493/1855-3974.1957.a0f), *On the general position problem on Kneser graphs*; [Ghorbani, Klavžar, Maimani et al. 2021](https://doi.org/10.7151/dmgt.2269), *The General Position Problem on Kneser Graphs and on Some Graph Operations*; [Di Stefano, Klavžar, Krishnakumar et al. 2024](https://doi.org/10.7151/dmgt.2542), *Lower general position sets in graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Maximal General Position Sets, Lower General Position Number, Trees, and Multipartite Graphs

`PaperLib.Combinatorics.GeneralPosition.LowerNumber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/LowerNumber.lean) · 29 public theorems · 2 definitions · 628 lines

Flags: 1 formalization caveat

This module develops maximal general position sets, the *lower general position number* $\mathrm{gp}^{-}(G)$, and exact general position and lower general position formulas for trees and complete multipartite graphs:

1. **Maximal general position sets (`SimpleGraph.IsMaximalGeneralPositionSet`)**: equivalence with non-extendability by a single vertex, finite extension of any general position set to a maximal one, and graph isomorphism transport.
2. **Lower general position number (`SimpleGraph.lowerGeneralPositionNumber`)**: finite attainment by a maximal general position set, the sandwich inequalities $\mathrm{gp}^{-}(G) \le \mathrm{gp}(G) \le |V(G)|$, universal lower bound $2 \le \mathrm{gp}^{-}(G)$ whenever $|V(G)| \ge 2$, and isomorphism invariance.
3. **Exact formula on trees (Manuel--Klav\v{z}ar)**: equivalence `T.IsSimplicial v ↔ T.IsLeaf v` on any nontrivial tree, `T.simplicialVerts = T.leafSet`, and $\mathrm{gp}(T) = |L(T)|$ for every finite nontrivial tree $T$.
4. **Complete multipartite graphs (Klav\v{z}ar--Neethu--Chandran)**: exact shortest-path distances, classification of general position and maximal general position sets in `completeMultipartiteGraph V`, and exact formulas for $\mathrm{gp}(K_{r_1,\dots,r_t})$ and $\mathrm{gp}^{-}(K_{r_1,\dots,r_t})$.
5. **Concrete witnesses**: exact evaluations on `pathGraph 4` and `completeBipartiteGraph (Fin 2) (Fin 3)`.

**Main declarations**

- **Maximal general position sets**: `SimpleGraph.IsMaximalGeneralPositionSet`, `SimpleGraph.isMaximalGeneralPositionSet_def`, `SimpleGraph.isMaximalGeneralPositionSet_iff`, `SimpleGraph.isMaximalGeneralPositionSet_iff_not_insert`, `SimpleGraph.IsMaximalGeneralPositionSet.isGeneralPositionSet`, `SimpleGraph.IsGeneralPositionSet.exists_superset_isMaximalGeneralPositionSet`, `SimpleGraph.Iso.isMaximalGeneralPositionSet_image_iff`, `SimpleGraph.Iso.isMaximalGeneralPositionSet_preimage_iff`.
- **Lower general position number**: `SimpleGraph.lowerGeneralPositionNumber`, `SimpleGraph.lowerGeneralPositionNumber_def`, `SimpleGraph.IsMaximalGeneralPositionSet.lowerGeneralPositionNumber_le_card`, `SimpleGraph.IsMaximalGeneralPositionSet.lowerGeneralPositionNumber_le`, `SimpleGraph.exists_isMaximalGeneralPositionSet_ncard_eq`, `SimpleGraph.lowerGeneralPositionNumber_le_generalPositionNumber`, `SimpleGraph.lowerGeneralPositionNumber_le_card`, `SimpleGraph.two_le_lowerGeneralPositionNumber`, `SimpleGraph.Iso.lowerGeneralPositionNumber_eq`.
- **Trees**: `SimpleGraph.IsTree.isSimplicial_iff_isLeaf`, `SimpleGraph.IsTree.simplicialVerts_eq_leafSet`, `SimpleGraph.IsTree.generalPositionNumber_eq_ncard_leafSet`, `SimpleGraph.IsTree.generalPositionNumber_eq_card_leafFinset`.
- **Complete multipartite graphs**: `SimpleGraph.completeMultipartiteGraph.edist_eq_one_or_two`, `SimpleGraph.completeMultipartiteGraph.dist_eq_one_or_two`, `SimpleGraph.completeMultipartiteGraph.isGeneralPositionSet_iff`, `SimpleGraph.completeMultipartiteGraph.isMaximalGeneralPositionSet_iff`, `SimpleGraph.completeMultipartiteGraph.generalPositionNumber_eq`, `SimpleGraph.completeMultipartiteGraph.lowerGeneralPositionNumber_eq`.
- **Witnesses**: `SimpleGraph.lowerGeneralPositionNumber_pathGraph_four`, `SimpleGraph.isMaximalGeneralPositionSet_completeBipartiteGraph_left`.

**Literature-linked results**

- *theorem, close match* — Existence of maximal general position supersets on finite graphs, sharp inequalities 2 &lt;= gp^-(G) &lt;= gp(G), leaf formula for trees, and exact values of gp and gp^- on complete multipartite graphs. (29 declarations; Di Stefano, Klavžar, Krishnakumar et al. 2024; Manuel & Klavžar 2018; Anand, Ullas Chandran, Changat et al. 2019)

**Sources**: [Di Stefano, Klavžar, Krishnakumar et al. 2024](https://doi.org/10.7151/dmgt.2542), *Lower general position sets in graphs*; [Manuel & Klavžar 2018](https://doi.org/10.1017/s0004972718000473), *A general position problem in graph theory*; [Anand, Ullas Chandran, Changat et al. 2019](https://doi.org/10.1016/j.amc.2019.04.064), *Characterization of general position sets and its applications to cographs and bipartite graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Strong Resolving Graphs, Outer General Position, and Cartesian Products

`PaperLib.Combinatorics.GeneralPosition.StrongResolving` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/StrongResolving.lean) · 33 public theorems · 5 definitions · 575 lines

This module develops maximally distant vertex pairs, mutually maximally distant (MMD) pairs, and the strong resolving graph $G_{\mathrm{SR}}$ on canonical Mathlib `SimpleGraph` carriers under standard Lean axioms, establishes the exact tensor-product clique-number formula $\omega(G \times H) = \min(\omega(G), \omega(H))$, proves that the strong resolving graph of a Cartesian box product of connected nontrivial graphs factors as the tensor product $(G \mathbin{\Box} H)_{\mathrm{SR}} \simeq_g G_{\mathrm{SR}} \times H_{\mathrm{SR}}$, characterizes outer general position sets as cliques in $G_{\mathrm{SR}}$ (yielding $\mathrm{gp}_{\mathrm{o}}(G) = \omega(G_{\mathrm{SR}})$, the universal bound $2 \le \mathrm{gp}_{\mathrm{o}}(G)$ for finite connected nontrivial graphs, and the Cartesian product formula $\mathrm{gp}_{\mathrm{o}}(G \mathbin{\Box} H) = \min(\mathrm{gp}_{\mathrm{o}}(G), \mathrm{gp}_{\mathrm{o}}(H))$), and provides concrete finite witnesses.

**Main declarations**

- **Maximally distant pairs and strong resolving graphs**: `SimpleGraph.IsMaximallyDistant`, `SimpleGraph.isMaximallyDistant_def`, `SimpleGraph.isMaximallyDistant_iff`, `SimpleGraph.isMaximallyDistant_iff_dist`, `SimpleGraph.not_isMaximallyDistant_self_of_nonempty_neighborSet`, `SimpleGraph.isMaximallyDistant_of_edist_eq_ediam`, `SimpleGraph.isMaximallyDistant_of_dist_eq_diam`, `SimpleGraph.IsMutuallyMaximallyDistant`, `SimpleGraph.isMutuallyMaximallyDistant_def`, `SimpleGraph.isMutuallyMaximallyDistant_iff`, `SimpleGraph.IsMutuallyMaximallyDistant.symm`, `SimpleGraph.isMutuallyMaximallyDistant_of_edist_eq_ediam`, `SimpleGraph.isMutuallyMaximallyDistant_of_dist_eq_diam`, `SimpleGraph.strongResolvingGraph`, `SimpleGraph.strongResolvingGraph_def`, `SimpleGraph.strongResolvingGraph_adj`, `SimpleGraph.Connected.strongResolvingGraph_adj_iff`, `SimpleGraph.Iso.strongResolvingGraphIso`, `SimpleGraph.Iso.strongResolvingGraphIso_apply`, `SimpleGraph.Iso.strongResolvingGraphIso_symm_apply`.
- **Tensor product clique number and Cartesian product factorization**: `SimpleGraph.cliqueNum_tensorProd`, `SimpleGraph.Connected.isMaximallyDistant_boxProd_iff`, `SimpleGraph.Connected.isMutuallyMaximallyDistant_boxProd_iff`, `SimpleGraph.Connected.strongResolvingGraphBoxProdIso`, `SimpleGraph.Connected.cliqueNum_strongResolvingGraph_boxProd`.
- **Outer general position characterizations and Cartesian product formula**: `SimpleGraph.Connected.isOuterGeneralPositionSet_iff_isClique_strongResolvingGraph`, `SimpleGraph.Connected.isOuterGeneralPositionSet_iff_pairwise_isMutuallyMaximallyDistant`, `SimpleGraph.Connected.outerGeneralPositionNumber_eq_cliqueNum_strongResolvingGraph`, `SimpleGraph.Connected.two_le_outerGeneralPositionNumber`, `SimpleGraph.Connected.outerGeneralPositionNumber_boxProd`.
- **Concrete witnesses**: `SimpleGraph.strongResolvingGraph_pathGraph_four_adj`, `SimpleGraph.cliqueNum_tensorProd_completeGraph_fin_two_three`, `SimpleGraph.cliqueNum_strongResolvingGraph_boxProd_completeGraph_fin_two_three`, `SimpleGraph.outerGeneralPositionNumber_pathGraph_four`.

**Literature-linked results**

- *theorem, close match* — Isomorphism (G boxProd H)_SR ~= G_SR tensorProd H_SR, clique-number multiplicativity on tensor products, identification gp_o(G) = omega(G_SR), and multiplicativity gp_o(G boxProd H) = gp_o(G) * gp_o(H). (33 declarations; Oellermann & Peters-Fransen 2007; Rodríguez-Velázquez, Yero, Kuziak & Oellermann 2014; Klavžar & Yero 2019; Tian & Klavžar 2024)

**Sources**: [Oellermann & Peters-Fransen 2007](https://doi.org/10.1016/j.dam.2006.06.009), *The strong metric dimension of graphs and digraphs*; [Rodríguez-Velázquez, Yero, Kuziak & Oellermann 2014](https://doi.org/10.1016/j.disc.2014.06.023), *On the strong metric dimension of Cartesian and direct products of graphs*; [Klavžar & Yero 2019](https://doi.org/10.1515/math-2019-0088), *The general position problem and strong resolving graphs*; [Tian & Klavžar 2024](https://doi.org/10.1007/s40840-024-01788-z), *Variety of General Position Problems in Graphs*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*


### Metric Lines and Universal Lines in Simple Graphs

`PaperLib.Combinatorics.GeneralPosition.UniversalLine` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/GeneralPosition/UniversalLine.lean) · 24 public theorems · 2 definitions · 411 lines

Flags: 1 formalization caveat

This module develops *metric lines* and *universal lines* in simple graphs and proves their exact characterization via two-element maximal general position sets on connected graphs:

1. **Metric lines (`SimpleGraph.metricLine`)**: the collinearity set of vertices mutually reachable from `x` and `y` satisfying one of the three shortest-path collinearity equations `d(x, y) = d(x, z) + d(z, y)`, `d(x, z) = d(x, y) + d(y, z)`, or `d(y, z) = d(y, x) + d(x, z)`, guarded by reachability so that the totalized `G.dist = 0` convention on disconnected pairs does not falsely populate `G.metricLine`. Includes symmetry, endpoint membership under reachability, emptiness for unreachable endpoints, the signed absolute-difference form `d(x, y) = |d(x, z) - d(z, y)|` on connected graphs, and graph isomorphism transport.
2. **Universal lines (`SimpleGraph.IsUniversalLine`)**: distinct vertices `x ≠ y` with `G.metricLine x y = Set.univ`, symmetry, implied connectedness (`SimpleGraph.IsUniversalLine.connected`), graph isomorphism invariance, the equivalence `z ∈ G.metricLine x y ↔ ¬ G.IsGeneralPositionSet {x, y, z}` for distinct `x, y, z` in a connected graph, the characterization `G.IsUniversalLine x y ↔ x ≠ y ∧ G.IsMaximalGeneralPositionSet {x, y}` on connected graphs, and the corollary `G.lowerGeneralPositionNumber = 2` for finite graphs admitting a universal line.
3. **Concrete witnesses**: a positive universal line `(pathGraph 4).IsUniversalLine 0 3`, a connected non-universal pair on `cycleGraph 5`, and a connectedness-sharpness witness on `⊥ : SimpleGraph (Fin 2)` showing that `{0, 1}` is a maximal general position set yet not a universal line.

**Main declarations**

- **Metric lines**: `SimpleGraph.metricLine`, `SimpleGraph.metricLine_def`, `SimpleGraph.mem_metricLine_iff`, `SimpleGraph.metricLine_comm`, `SimpleGraph.left_mem_metricLine_of_reachable`, `SimpleGraph.right_mem_metricLine_of_reachable`, `SimpleGraph.metricLine_eq_empty_of_not_reachable`, `SimpleGraph.Connected.mem_metricLine_iff`, `SimpleGraph.Connected.mem_metricLine_iff_dist_abs`, `SimpleGraph.Iso.metricLine_image`.
- **Universal lines**: `SimpleGraph.IsUniversalLine`, `SimpleGraph.isUniversalLine_def`, `SimpleGraph.isUniversalLine_iff`, `SimpleGraph.IsUniversalLine.ne`, `SimpleGraph.IsUniversalLine.symm`, `SimpleGraph.IsUniversalLine.connected`, `SimpleGraph.Iso.isUniversalLine_iff`.
- **General position characterization**: `SimpleGraph.Connected.mem_metricLine_iff_not_isGeneralPositionSet`, `SimpleGraph.Connected.isUniversalLine_iff_isMaximalGeneralPositionSet_pair`, `SimpleGraph.Connected.isUniversalLine_iff_isMaximalGeneralPositionSet_of_ne`, `SimpleGraph.IsUniversalLine.isMaximalGeneralPositionSet_pair`, `SimpleGraph.IsUniversalLine.lowerGeneralPositionNumber_eq_two`.
- **Concrete witnesses**: `SimpleGraph.isUniversalLine_pathGraph_four`, `SimpleGraph.not_isUniversalLine_cycleGraph_five`, `SimpleGraph.isMaximalGeneralPositionSet_bot_fin_two`, `SimpleGraph.not_isUniversalLine_bot_fin_two`.

**Literature-linked results**

- *theorem, close match* — Symmetry and endpoint membership of metric lines, characterization of universal lines as 2-element maximal general position sets in connected graphs, and consequence gp^-(G) = 2. (24 declarations; Chen & Chvátal 2008; Rodríguez-Velázquez 2021; Di Stefano, Klavžar, Krishnakumar et al. 2024)

**Sources**: [Chen & Chvátal 2008](https://doi.org/10.1016/j.dam.2007.05.036), *Problems related to a de Bruijn-Erdős theorem*; [Rodríguez-Velázquez 2021](https://doi.org/10.2989/16073606.2021.1950862), *Universal lines in graphs*; [Di Stefano, Klavžar, Krishnakumar et al. 2024](https://doi.org/10.7151/dmgt.2542), *Lower general position sets in graphs*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*


