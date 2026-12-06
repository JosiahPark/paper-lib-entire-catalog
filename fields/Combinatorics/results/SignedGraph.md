# Signed Graph

Area `PaperLib.Combinatorics.SignedGraph` of DeepMind's PaperLib: 25 modules, 1,758 public theorems, 423 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 71 | Signed Multigraphs, Davis's Clustering Theorem, and the Inclusterability Index |
| `BiasMatroid` | 35 | Switching–Balance, Signed Pseudo-Forests, and Bias Matroid Foundations |
| `BiasMatroidRank` | 10 | Spanning Sets, Rank Formula, Incidence Matrix Rank, and Coloops of Bias Matroids |
| `Bipartite` | 106 | Bipartite Signed Graphs, Edge Elimination, and Non-Separable Canonical Orderings |
| `BoxProduct` | 67 | Cartesian Products of Multigraphs and Signed Multigraphs |
| `Cactus` | 59 | Multigraph Circles, Bridge-Forest Subgraphs, and Cactus Graphs |
| `Chordal` | 59 | Chordal Signed Graphs, Positive Cliques, and Digraph Bridges |
| `CircularColoring` | 132 | Circular Coloring of Graphs and Signed Multigraphs |
| `IncidenceRank` | 39 | Signed Incidence Matrices and Zaslavsky's Rank Formula |
| `Looped` | 104 | Signed Graphs, Balance, Antibalance, and Frustration |
| `MainEigenvalue` | 58 | Signed Simple Graph Switching, Main Eigenvalues, and Acyclic Signatures |
| `MatroidRank` | 12 | Matroid Independence, Bases, Dependence, and Signed Circuits of Signed Bidirected Graphs |
| `Minors` | 82 | Signed Graph Minors, Odd Clique Minors, and the Odd Hadwiger Number |
| `NepsProduct` | 45 | Non-Complete Extended `p`-Sum (NEPS) and Cartesian Products of Signed Simple Graphs |
| `PseudoForest` | 8 | Determinantal and Minor-GCD Identities for Signed Pseudo-Forests |
| `RootedProduct` | 54 | Rooted Products of Simple and Signed Graphs, Godsil–McKay Determinant, and Schwenk's Formula |
| `SignedGraphicMatroid` | 67 | Signed Bidirected Graphs, Vertex Switching, Biorientations, and Multigraph Bridges |
| `SignedIncidence` | 111 | Unbalanced Cycles, Signed OCP-Treewidth, Signed Minors, and Signed Incidence Matrices |
| `SignedSimple` | 185 | Signed Simple Graphs and Edge-Colored Templates |
| `Simple` | 130 | Signed Simple Graphs, Vertex Switching, Sign-Symmetry, and Adjacency Spectra |
| `SimpleSwitching` | 94 | Signed Simple Graphs on Fixed Ground Graphs, Vertex Switching, and Edge-Cut Equivalence |
| `Spectrum` | 50 | Spectral Theory, Switching Invariants, and Spectral Symmetry of Signed Simple Graphs |
| `Switching` | 123 | Switching Equivalence, Walk Signs, Harary's Balance Theorem, and Digon Graphs |
| `SwitchingAction` | 51 | Signed Graph Isomorphisms, Automorphisms, and Switching-Class Orbits |
| `TightCycle` | 6 | Tight Cycles, Attainment, and Rationality of Signed Circular Chromatic Number |

### Signed Multigraphs, Davis's Clustering Theorem, and the Inclusterability Index

`PaperLib.Combinatorics.SignedGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Basic.lean) · 71 public theorems · 19 definitions · 952 lines

Flags: 3 formalization caveats

This module develops the theory of signed multigraphs `SignedGraph α β` on Mathlib's `Graph α β`, equipped with edge signs `Graph.Sign` (`.pos` or `.neg`), vertex partitions `Partition V(Sg.graph)`, Davis's clustering theorem, and quantitative correlation-clustering invariants.

**Main declarations**

- **Edge signs and signed multigraphs**: `Graph.Sign`, `Graph.Sign.pos_ne_neg`, `Graph.Sign.neg_ne_pos`, `Graph.Sign.eq_pos_iff_ne_neg`, `Graph.Sign.eq_neg_iff_ne_pos`, `SignedGraph`, `SignedGraph.posEdgeSet`, `SignedGraph.negEdgeSet`, `SignedGraph.posGraph`, `SignedGraph.deleteEdges`, and their `@[simp]`/`_def` APIs.
- **All-positive and weakly negative circles**: `SignedGraph.IsAllPosCircle`, `SignedGraph.isAllPosCircle_iff_posGraph_isCircle`, `SignedGraph.IsWeaklyNegCircle`, `SignedGraph.isWeaklyNegCircle_iff_ncard`, `SignedGraph.isWeaklyNegCircle_deleteEdges_iff`, `SignedGraph.isWeaklyNegCircle_iff_exists_posGraph_isPath`.
- **Partitions, clusterability, and Davis's clustering theorem**: `SignedGraph.Disagrees`, `SignedGraph.disagrees_of_isLink`, `SignedGraph.disagreeSet`, `SignedGraph.IsClustering`, `SignedGraph.IsClusterable`, `SignedGraph.posComponentPartition`, `SignedGraph.posComponentPartition_rel_iff`, `SignedGraph.posComponentPartition_disagreeSet_eq`, `SignedGraph.IsWeaklyNegCircle.exists_mem_disagreeSet`, `SignedGraph.davis_isClusterable_iff`, `SignedGraph.isClusterable_iff_isClustering_posComponentPartition`, `SignedGraph.isClusterable_deleteEdges_iff`, `SignedGraph.exists_partition_disagreeSet_subset_of_forall_not_disjoint`.
- **Inclusterability index, packing number, and sandwich inequality**: `SignedGraph.inclusterabilityIndex`, `SignedGraph.weaklyNegPackingNum`, `SignedGraph.weaklyNegCircleCount`, `SignedGraph.finite_weaklyNegCircleSet`, `SignedGraph.bddAbove_weaklyNegPackingNum`, `SignedGraph.inclusterabilityIndex_le_ncard_disagreeSet`, `SignedGraph.exists_optimal_clustering`, `SignedGraph.card_le_weaklyNegPackingNum`, `SignedGraph.exists_maximal_weaklyNegPacking`, `SignedGraph.weaklyNegPackingNum_le_inclusterabilityIndex`, `SignedGraph.inclusterabilityIndex_le_weaklyNegCircleCount`, `SignedGraph.weaklyNegPackingNum_le_weaklyNegCircleCount`, `SignedGraph.isClusterable_iff_inclusterabilityIndex_eq_zero`, `SignedGraph.isClusterable_iff_weaklyNegCircleCount_eq_zero`, `SignedGraph.isClusterable_iff_weaklyNegPackingNum_eq_zero`, `SignedGraph.inclusterabilityIndex_le_ncard_negEdgeSet`, `SignedGraph.inclusterabilityIndex_le_ncard_posEdgeSet`, `SignedGraph.inclusterabilityIndex_le_ncard_of_isClusterable_deleteEdges`.
- **Concrete witnesses**: `SignedGraph.balancedTriangle`, `SignedGraph.isClusterable_balancedTriangle`, `SignedGraph.balancedTriangle_invariants`, `SignedGraph.weaklyNegTriangle`, `SignedGraph.not_isClusterable_weaklyNegTriangle`, `SignedGraph.weaklyNegTriangle_invariants`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*


### Switching–Balance, Signed Pseudo-Forests, and Bias Matroid Foundations

`PaperLib.Combinatorics.SignedGraph.BiasMatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/BiasMatroid.lean) · 35 public theorems · 30 definitions · 1,436 lines

Flags: 5 formalization caveats

This module develops Zaslavsky's structural and matroidal foundations for signed bidirected graphs `SignedBidirectedGraph V E` under standard Lean axioms:

1. **Block-diagonal and reindexed minor gcds (`namespace Matrix`)**: equivalence invariance (`Matrix.minorGcd_submatrix_equiv`), two-block multiplicativity (`Matrix.minorGcd_fromBlocks_zero`), and arbitrary finite indexed block-diagonal multiplicativity (`Matrix.minorGcd_sigma_block`) for rectangular matrices over normalized GCD domains and `ℤ`.
2. **Balance and the switching–balance theorem (`namespace SignedGraph.SignedBidirectedGraph`)**: halfedges, negative loops, balanced and unbalanced circles, balance, and Harary–Zaslavsky's characterization identifying balance with vertex-switching equivalence to all-positive links (with no finiteness or connectedness hypotheses).
3. **Connected components, signed pseudo-forests, and signed circuits**: component induction (`SignedGraph.SignedBidirectedGraph.induceComponent`), the four pseudo-tree component classes (`IsSignedTree`, `IsHalfedgeTree`, `IsLoopTree`, `IsSignedPseudoTree`), signed pseudo-forests, component counts and edge-counting identities (`card_eq_sub_treeCompCount`), signed spanning sets (`IsSignedSpanning`), and signed circuits (`IsSignedCircuit`) alongside balanced circles and handcuffs (`IsHandcuff`).
4. **Zaslavsky's bias matroid and invariance**: `biasMatroid` and biorientation-independent `signedMatroid`, together with invariance under biorientation changes (`biasMatroid_eq_of_orient`) and vertex switching (`biasMatroid_switchVertices`).

**Main declarations**

- **Block minor gcds**: `Matrix.minorGcd_submatrix_equiv_left`, `Matrix.minorGcd_submatrix_equiv_right`, `Matrix.minorGcd_submatrix_equiv`, `Matrix.minorGcd_fromBlocks_zero`, `Matrix.natAbs_minorGcd_fromBlocks_zero`, `Matrix.minorGcd_sigma_block`, `Matrix.natAbs_minorGcd_sigma_block`.
- **Balance and switching**: `SignedGraph.SignedBidirectedGraph.HasHalfedge`, `SignedGraph.SignedBidirectedGraph.HasNegLoop`, `SignedGraph.SignedBidirectedGraph.IsBalancedCircle`, `SignedGraph.SignedBidirectedGraph.IsUnbalancedCircle`, `SignedGraph.SignedBidirectedGraph.IsBalanced`, `SignedGraph.SignedBidirectedGraph.isBalancedEdgeSet`, `SignedGraph.SignedBidirectedGraph.isBalanced_iff_exists_switchVertices_not_isNegLink`, `SignedGraph.SignedBidirectedGraph.isBalanced_iff_exists_switchVertices_isPosLink`, `SignedGraph.SignedBidirectedGraph.isBalanced_iff_not_exists_isUnbalancedCircle`.
- **Pseudo-forests and signed circuits**: `SignedGraph.SignedBidirectedGraph.compEdges`, `SignedGraph.SignedBidirectedGraph.compEdgeSigmaEquiv`, `SignedGraph.SignedBidirectedGraph.compVertexSigmaEquiv`, `SignedGraph.SignedBidirectedGraph.induceComponent`, `SignedGraph.SignedBidirectedGraph.IsSignedTree`, `SignedGraph.SignedBidirectedGraph.IsHalfedgeTree`, `SignedGraph.SignedBidirectedGraph.IsLoopTree`, `SignedGraph.SignedBidirectedGraph.IsSignedPseudoTree`, `SignedGraph.SignedBidirectedGraph.isSignedPseudoTree_iff_exists_circle_deleteEdges_isTree`, `SignedGraph.SignedBidirectedGraph.IsSignedPseudoForest`, `SignedGraph.SignedBidirectedGraph.treeCompCount`, `SignedGraph.SignedBidirectedGraph.halfedgeTreeCompCount`, `SignedGraph.SignedBidirectedGraph.loopTreeCompCount`, `SignedGraph.SignedBidirectedGraph.pseudoTreeCompCount`, `SignedGraph.SignedBidirectedGraph.balancedCompCount`, `SignedGraph.SignedBidirectedGraph.card_eq_sub_treeCompCount`, `SignedGraph.SignedBidirectedGraph.IsSignedSpanning`, `SignedGraph.SignedBidirectedGraph.figureVertexSet`, `SignedGraph.SignedBidirectedGraph.IsUnbalancedFigure`, `SignedGraph.SignedBidirectedGraph.IsHandcuff`, `SignedGraph.SignedBidirectedGraph.IsSignedCircuit`.
- **Bias matroid and invariance**: `SignedGraph.SignedBidirectedGraph.biasMatroid`, `SignedGraph.SignedBidirectedGraph.signedMatroid`, `SignedGraph.SignedBidirectedGraph.biasMatroid_eq_of_orient`, `SignedGraph.SignedBidirectedGraph.biasMatroid_eq_signedMatroid`, `SignedGraph.SignedBidirectedGraph.biasMatroid_switchVertices`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*


### Spanning Sets, Rank Formula, Incidence Matrix Rank, and Coloops of Bias Matroids

`PaperLib.Combinatorics.SignedGraph.BiasMatroidRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/BiasMatroidRank.lean) · 10 public theorems · 6 definitions · 1,330 lines

This module establishes Zaslavsky's spanning-set, rank, incidence-matrix rank, and coloop theorems for the bias matroid `Γ.biasMatroid τ` and signed graphic matroid `Γ.signedMatroid` of a loopless-links `SignedBidirectedGraph V E` under standard Lean axioms:

1. **Spanning sets**: `signedMatroid_spanning_iff_isSignedSpanning` and `biasMatroid_spanning_iff_isSignedSpanning` characterize spanning sets of `Γ.signedMatroid` and `Γ.biasMatroid τ` via `Γ.IsSignedSpanning` without finiteness assumptions.
2. **Matroid and incidence-matrix rank**: `instRankFiniteSignedMatroid`, `instRankFiniteBiasMatroid`, `signedMatroid_rank_eq`, `rank_incidenceMatrix_rat_eq_card_sub_balancedCompCount`, `rank_incidenceMatrix_eq_card_sub_balancedCompCount`, `rank_incidenceMatrix_eq_card_sub_one_of_isBalanced`, and `rank_incidenceMatrix_eq_card_iff` establish `rank M(Γ) = rank B(Γ, τ) = |V| - b(Γ)` over both `ℚ` and `ℝ`.
3. **Coloops**: `signedMatroid_coloop_iff_balancedCompCount`, `signedMatroid_coloop_iff`, and `biasMatroid_coloop_iff` characterize coloops of `Γ.signedMatroid` and `Γ.biasMatroid τ` via balanced-component increase and graph-theoretic bridge/balance conditions.

**Public declarations** (extracted from source; the module docstring lists none)

`signedMatroid_spanning_iff_isSignedSpanning`, `biasMatroid_spanning_iff_isSignedSpanning`, `signedMatroid_rank_eq`, `rank_incidenceMatrix_rat_eq_card_sub_balancedCompCount`, `rank_incidenceMatrix_eq_card_sub_balancedCompCount`, `rank_incidenceMatrix_eq_card_sub_one_of_isBalanced`, `rank_incidenceMatrix_eq_card_iff`, `signedMatroid_coloop_iff_balancedCompCount`, `signedMatroid_coloop_iff`, `biasMatroid_coloop_iff`

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*


### Bipartite Signed Graphs, Edge Elimination, and Non-Separable Canonical Orderings

`PaperLib.Combinatorics.SignedGraph.Bipartite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Bipartite.lean) · 106 public theorems · 18 definitions · 1,247 lines

Reusable theory of unsigned bipartite simplicial edges, non-separable (`2K₂`-free) bipartite canonical orderings, signed bigraphs, signed simplicial edges, chordal signed bigraphs, hereditary closure, signed forests, complete signed bigraphs, and sign-monotonicity.

**Main declarations**

- `SimpleGraph`: `edgeNeighborhood`, `IsSimplicialAdj`, `IsSimplicialEdge`, `IsEdgeElimination`, `HasEdgeElimination`, `IsSeparableBigraph`, `IsNonSeparableBigraph`, `isNonSeparableBigraph_iff_isChainGraph`, `IsCanonicalOrdering`, `tfae_isNonSeparableBigraph_of_bipartiteWith`, `IsNonSeparableBigraph.exists_isCanonicalOrdering`, `IsCanonicalOrdering.neighborSet_zero_eq`, `IsCanonicalOrdering.neighborSet_last_eq`, `IsCanonicalOrdering.neighborSet_eq_of_adj_zero`, `IsCanonicalOrdering.isSimplicialAdj_of_adj_zero`, `IsCanonicalOrdering.isSimplicialAdj_zero_zero`, `IsNonSeparableBigraph.deleteEdges_singleton_of_isSimplicialEdge`, `IsNonSeparableBigraph.hasEdgeElimination`, `IsCanonicalOrdering.exists_nonadj_of_not_isSimplicialAdj`.
- `SimpleGraph.SignedSimpleGraph`: `IsSignedBigraph`, `IsSignedBigraphWith`, `IsSignedBigraph.exists_bipartition`, `IsPositiveBiclique`, `IsSignedSimplicialAdj`, `isSignedSimplicialAdj_iff_isPositiveBiclique`, `IsSignedSimplicialEdge`, `IsSignedEdgeElimination`, `IsChordalSignedBigraph`, `IsSeparableBigraph`, `IsNonSeparableBigraph`, `IsChordalSignedBigraph.of_deleteEdges_singleton`, `IsChordalSignedBigraph.exists_isSignedSimplicialEdge`, `Iso.isSignedSimplicialAdj_iff`, `Iso.isSignedSimplicialEdge_iff`, `Embedding.isChordalSignedBigraph`, `Iso.isChordalSignedBigraph_iff`, `IsChordalSignedBigraph.induce`, `IsChordalSignedBigraph.exists_isSignedSimplicialEdge_induce`, `isSignedSimplicialAdj_of_neighborSet_subsingleton`, `isSignedSimplicialAdj_of_degree_eq_one`, `isChordalSignedBigraph_of_isAcyclic`, `isChordalSignedBigraph_of_isCompleteBetween_of_exists_isSignedSimplicialEdge`, `isChordalSignedBigraph_of_toSimpleGraph_eq_completeBipartiteGraph`, `not_isSignedSimplicialEdge_allNeg_completeBipartite_fin2`, `not_isChordalSignedBigraph_allNeg_completeBipartite_fin2`, `SignLE.isSignedSimplicialAdj`, `SignLE.isSignedSimplicialEdge`, `SignLE.isSignedEdgeElimination`, `SignLE.isChordalSignedBigraph`, `IsChordalSignedBigraph.hasEdgeElimination`, `IsChordalSignedBigraph.isEmpty_cycleGraph_even`, `isChordalSignedBigraph_allPos_iff`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*; [Naserasr, Rollová & Sopena 2014](https://doi.org/10.1002/jgt.21817), *Homomorphisms of Signed Graphs*


### Cartesian Products of Multigraphs and Signed Multigraphs

`PaperLib.Combinatorics.SignedGraph.BoxProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/BoxProduct.lean) · 67 public theorems · 19 definitions · 1,228 lines

This module develops the Cartesian (box) product `Graph.boxProd` on arbitrary undirected multigraphs `G : Graph α₁ β₁` and `H : Graph α₂ β₂` (preserving edge multiplicity and loops in every fiber), establishes its structural properties (looplessness, simplicity, finiteness, subgraph monotonicity, empty-factor collapse), constructs factor layer homomorphisms, induced layer isomorphisms, coordinate-swap commutativity, functoriality on morphisms and isomorphisms, and compatibility with `SimpleGraph.boxProd`.

**Main declarations**

- **Multigraph Cartesian product**: `Graph.boxProd`, `Graph.boxProd_def`, `Graph.vertexSet_boxProd`, `Graph.edgeSet_boxProd`, `Graph.mem_edgeSet_boxProd_inl`, `Graph.mem_edgeSet_boxProd_inr`, `Graph.boxProd_isLink_inl`, `Graph.boxProd_isLink_inr`, `Graph.boxProd_isLink_iff`.
- **Structural properties of multigraph Cartesian products**: `Graph.boxProd_loopless`, `Graph.boxProd_simple`, `Graph.boxProd_finite_vertexSet`, `Graph.boxProd_finite_edgeSet`, `Graph.boxProd_mono_left`, `Graph.boxProd_mono_right`, `Graph.boxProd_mono`, `Graph.boxProd_eq_bot_of_left_vertexSet_eq_empty`, `Graph.boxProd_eq_bot_of_right_vertexSet_eq_empty`.
- **Layers, commutativity, functoriality, and simple-graph compatibility**: `Graph.boxProdLayerLeftHom`, `Graph.boxProdLayerRightHom`, `Graph.boxProdLayerLeftIso`, `Graph.boxProdLayerRightIso`, `Graph.boxProdCommIso`, `Graph.Hom.boxProd`, `Graph.Iso.boxProd`, `Graph.ofSimpleGraphBoxProdIso`.
- **Induced signed multigraphs and Type 1 signed Cartesian products**: `SignedGraph.induce`, `SignedGraph.induce_isSignedSubgraph`, `SignedGraph.boxProd`, `SignedGraph.posGraph_boxProd`, `SignedGraph.neg_boxProd`, `SignedGraph.allPos_boxProd`, `SignedGraph.allNeg_boxProd`, `SignedGraph.IsSignedSubgraph.boxProd`, `SignedGraph.boxProdLayerLeftHom`, `SignedGraph.boxProdLayerRightHom`, `SignedGraph.boxProdLayerLeftIso`, `SignedGraph.boxProdLayerRightIso`, `SignedGraph.boxProdCommIso`, `SignedGraph.Hom.boxProd`, `SignedGraph.Iso.boxProd`.
- **Signed digon-graph Cartesian product isomorphism**: `SignedGraph.digonGraphBoxProdIso`, `SignedGraph.digonGraphBoxProdIso_comp_homDigonGraph_map_sign`, `SignedGraph.digonGraphBoxProd_switch_iso`.
- **Germina--Zaslavsky balance theorem, clusterability, and witnesses**: `SignedGraph.Hom.isBalanced`, `SignedGraph.IsBalanced.induce`, `SignedGraph.IsBalanced.boxProd`, `SignedGraph.isBalanced_boxProd_iff`, `SignedGraph.IsClusterable.boxProd`, `SignedGraph.isBalanced_boxProd_of_left_vertexSet_eq_empty`, `SignedGraph.isBalanced_boxProd_of_right_vertexSet_eq_empty`, `SignedGraph.isBalanced_allPos_boxProd`, `SignedGraph.isBalanced_balancedTriangle_boxProd`, `SignedGraph.not_isBalanced_balancedTriangle_boxProd_weaklyNeg`, `SignedGraph.not_isBalanced_weaklyNegTriangle_boxProd_balanced`, `SignedGraph.isClusterable_allNegTriangle_boxProd`.

**Sources**: [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Germina, Hameed K & Zaslavsky 2011](https://doi.org/10.1016/j.laa.2010.10.026), *On products and line graphs of signed graphs, their eigenvalues and energy*; [Cáceres, Hernando, Mora et al. 2007](https://doi.org/10.1137/050641867), *On the Metric Dimension of Cartesian Products of Graphs*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*


### Multigraph Circles, Bridge-Forest Subgraphs, and Cactus Graphs

`PaperLib.Combinatorics.SignedGraph.Cactus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Cactus.lean) · 59 public theorems · 8 definitions · 1,441 lines

This module develops foundational theory of multigraph circles (`Graph.IsCircle`, `Graph.circleVertexSet`), the bridge-forest spanning subgraph (`Graph.bridgeSubgraph`), subgraph blocks (`Graph.IsBlockSubgraph`), and multigraph cactus graphs (`Graph.IsCactus`) on arbitrary multigraphs `G : Graph α β` without finiteness assumptions.

**Main declarations**

- **Multigraph circles and circle splitting**: `Graph.IsCircle`, `Graph.isCircle_def`, `Graph.isCircle_iff_exists_isCycle`, `Graph.IsCircle.subset_edgeSet`, `Graph.IsCircle.finite`, `Graph.IsCircle.nonempty`, `Graph.IsCircle.two_le_ncard`, `Graph.IsCircle.nontrivial`, `Graph.IsCircle.mono`, `Graph.IsCircle.of_subset_edgeSet`, `Graph.IsCircle.eq_of_subset`, `Graph.IsCircle.not_isBridge_mem`, `Graph.IsCircle.not_isLoopAt_of_nontrivial`, `Graph.IsCircle.not_isLoopAt`, `Graph.circleVertexSet`, `Graph.mem_circleVertexSet_iff`, `Graph.circleVertexSet_subset_vertexSet`, `Graph.circleVertexSet_eq_support_of_isCycle`, `Graph.IsCircle.exists_isCycle_of_mem_circleVertexSet`, `Graph.IsCircle.exists_isPath_split_of_mem`, `Graph.IsCircle.exists_two_isPath_split`, `Graph.Walk.IsPath.disjoint_edges_of_two_le_length`, `Graph.IsCircle.exists_theta_circles_of_chord`, `Graph.IsCircle.exists_two_isCircle_of_isPath_chord`.
- **Bridge-forest spanning subgraph**: `Graph.bridgeSubgraph`, `Graph.vertexSet_bridgeSubgraph`, `Graph.edgeSet_bridgeSubgraph`, `Graph.bridgeSubgraph_isLink`, `Graph.bridgeSubgraph_le`, `Graph.isForest_bridgeSubgraph`, `Graph.ConnectedComponent.isTree_of_isForest`, `Graph.bridgeSubgraph_reachable_iff_unique_isPath`, `Graph.Walk.edges_subset_bridgeSubgraph_of_isPath`, `Graph.Walk.support_subset_bridgeSubgraph_of_isPath`, `Graph.bridgeSubgraph_connectedComponent_le_of_mem`.
- **Subgraph blocks and multigraph cactus graphs**: `Graph.IsBlockSubgraph`, `Graph.isBlockSubgraph_def`, `Graph.IsBlockSubgraph.le`, `Graph.IsBlockSubgraph.connected`, `Graph.IsBlockSubgraph.not_isCutVertex`, `Graph.IsBlockSubgraph.isInducedSubgraph`, `Graph.isBlockSubgraph_iff_exists_isBlock`, `Graph.exists_isBlockSubgraph_superset`, `Graph.IsBlockSubgraph.inter_vertexSet_subsingleton`, `Graph.IsBlockSubgraph.disjoint_edgeSet`, `Graph.IsIsthmusSubgraph`, `Graph.isIsthmusSubgraph_def`, `Graph.isIsthmusSubgraph_banana_singleton`, `Graph.IsCircleSubgraph`, `Graph.isCircleSubgraph_def`, `Graph.IsCircleSubgraph.connected`, `Graph.IsCircleSubgraph.isCircle`, `Graph.IsCircleSubgraph.not_isCutVertex`, `Graph.IsCircleSubgraph.not_isBridge`, `Graph.IsCactus`, `Graph.isCactus_def`, `Graph.isCactus_iff_connected_and_pairwise_disjoint_isCircle`, `Graph.IsTree.isCactus`, `Graph.IsCircleSubgraph.isCactus`, `Graph.isCircle_eq_insert_edges_of_tree_addEdges_disjoint_paths`, `Graph.isCactus_of_tree_addEdges_disjoint_paths`.
- **Concrete witnesses**: `Graph.isCactus_noEdge_singleton`, `Graph.isCircleSubgraph_banana_two`, `Graph.isCactus_banana_two`, `Graph.not_isCactus_banana_three`, `Graph.not_isCactus_ofSimpleGraph_completeGraph_four`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*


### Chordal Signed Graphs, Positive Cliques, and Digraph Bridges

`PaperLib.Combinatorics.SignedGraph.Chordal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Chordal.lean) · 59 public theorems · 7 definitions · 672 lines

Theory of positive cliques, signed simplicial vertices, signed perfect elimination orderings, and chordal signed graphs on `SignedSimpleGraph V`, building on `PaperLib.Combinatorics.SignedGraph.SignedSimple` and reusing classical chordality and elimination orderings from `PaperLib.Combinatorics.SimpleGraph.Chordal`:

1. **Positive cliques, signed simpliciality, and signed elimination**: `SimpleGraph.SignedSimpleGraph.IsPositiveClique`, `SimpleGraph.SignedSimpleGraph.IsSignedSimplicial`, `SimpleGraph.SignedSimpleGraph.IsSignedPerfectElimination`, and `SimpleGraph.SignedSimpleGraph.IsChordalSigned`, with pairwise characterizations, tail-subgraph simpliciality equivalence, vacuous simpliciality at degree `≤ 1`, isomorphism invariance, and `SimpleGraph` projections.
2. **Vertex elimination and structural properties**: the three-way `List.TFAE` equivalence (`SimpleGraph.SignedSimpleGraph.tfae_isChordalSigned`, `SimpleGraph.SignedSimpleGraph.isChordalSigned_iff_exists_isSignedPerfectElimination`, and `[Fintype V]` variant), hereditary closure, sign-monotone strengthening along `SimpleGraph.SignedSimpleGraph.SignLE`, classical chordality and induced-cycle exclusion, `(allPos H).IsChordalSigned ↔ H.IsChordal` on finite vertex types, and sharpness witnesses on `Fin 3`.
3. **Correspondence with strict chordal digraphs**: `SimpleGraph.SignedSimpleGraph.ofDigraph` associating a signed graph to an irreflexive binary relation `r : V → V → Prop`, identifying signed simplicial vertices with `SimpleGraph.SignedSimpleGraph.IsStrictSimplicialVertex` and chordal signed graphs with `SimpleGraph.SignedSimpleGraph.IsStrictChordalDigraph`.

**Main declarations**

- `SimpleGraph.SignedSimpleGraph.IsPositiveClique`, `SimpleGraph.SignedSimpleGraph.IsPositiveClique.isClique`, `SimpleGraph.SignedSimpleGraph.IsSignedSimplicial`, `SimpleGraph.SignedSimpleGraph.isSignedSimplicial_iff_forall`, `SimpleGraph.SignedSimpleGraph.IsSignedSimplicial.isSimplicial`, `SimpleGraph.SignedSimpleGraph.IsSignedSimplicial.of_degree_le_one`, `SimpleGraph.SignedSimpleGraph.IsSignedPerfectElimination`, `SimpleGraph.SignedSimpleGraph.isSignedPerfectElimination_iff_forall_isSignedSimplicial_induce`, `SimpleGraph.SignedSimpleGraph.IsSignedPerfectElimination.isPerfectElimination`, `SimpleGraph.SignedSimpleGraph.IsChordalSigned`, `SimpleGraph.SignedSimpleGraph.IsChordalSigned.exists_isSignedSimplicial`.
- `SimpleGraph.SignedSimpleGraph.tfae_isChordalSigned`, `SimpleGraph.SignedSimpleGraph.isChordalSigned_iff_exists_isSignedPerfectElimination`, `SimpleGraph.SignedSimpleGraph.isChordalSigned_iff_exists_isSignedPerfectElimination_fintype`, `SimpleGraph.SignedSimpleGraph.Embedding.isChordalSigned`, `SimpleGraph.SignedSimpleGraph.IsChordalSigned.induce`, `SimpleGraph.SignedSimpleGraph.Iso.isChordalSigned_iff`, `SimpleGraph.SignedSimpleGraph.SignLE.isSignedSimplicial`, `SimpleGraph.SignedSimpleGraph.SignLE.isSignedPerfectElimination`, `SimpleGraph.SignedSimpleGraph.SignLE.isChordalSigned`, `SimpleGraph.SignedSimpleGraph.IsChordalSigned.isChordal`, `SimpleGraph.SignedSimpleGraph.IsChordalSigned.isEmpty_cycleGraph_embedding`, `SimpleGraph.SignedSimpleGraph.isChordalSigned_allPos_iff`, `SimpleGraph.SignedSimpleGraph.allNeg_top_fin3_isChordal_not_isChordalSigned`, `SimpleGraph.SignedSimpleGraph.mixedTriangle_isChordalSigned_not_isPositive`.
- `SimpleGraph.SignedSimpleGraph.ofDigraph`, `SimpleGraph.SignedSimpleGraph.IsStrictSimplicialVertex`, `SimpleGraph.SignedSimpleGraph.IsStrictChordalDigraph`, `SimpleGraph.SignedSimpleGraph.isSignedSimplicial_ofDigraph_iff`, `SimpleGraph.SignedSimpleGraph.isChordalSigned_ofDigraph_iff`, `SimpleGraph.SignedSimpleGraph.not_isStrictChordalDigraph_directedCycle_fin3`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*; [Naserasr, Rollová & Sopena 2014](https://doi.org/10.1002/jgt.21817), *Homomorphisms of Signed Graphs*


### Circular Coloring of Graphs and Signed Multigraphs

`PaperLib.Combinatorics.SignedGraph.CircularColoring` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/CircularColoring.lean) · 132 public theorems · 16 definitions · 1,394 lines

Flags: 3 formalization caveats

This module develops circular geometry on `AddCircle p`, circular `r`-colorings and the circular chromatic number `circChromaticNum` for multigraphs (`Graph`), simple graphs (`SimpleGraph`), and signed multigraphs (`SignedGraph`), switching invariance, universal `2 * χ_c(G)` upper bounds, the exact signed digon theorem `χ_c(D(G)) = 2 * χ_c(G)`, and concrete `K₃` triangle witnesses.

**Main declarations**

- **Circular geometry on `AddCircle`**: `AddCircle.antipode`, `AddCircle.scale`, `AddCircle.halfQuot`, `AddCircle.repIco`, `AddCircle.dist_antipode_right`, `AddCircle.dist_antipode_left`, `AddCircle.dist_scale`, `AddCircle.norm_halfQuot`, `AddCircle.dist_halfQuot`, `AddCircle.dist_coe_repIco_double`, `AddCircle.two_mul_le_of_pairwise_dist`.
- **Circular coloring on `Graph` and `SimpleGraph`**: `Graph.IsCircularColoring`, `Graph.HasCircularColoring`, `Graph.IsCircularColorable`, `Graph.circChromaticNum`, `Graph.Hom.circChromaticNum_le`, `Graph.Iso.circChromaticNum_eq`, `Graph.circChromaticNum_toSimpleGraph`, `SimpleGraph.IsCircularColoring`, `SimpleGraph.HasCircularColoring`, `SimpleGraph.IsCircularColorable`, `SimpleGraph.circChromaticNum`, `SimpleGraph.Colorable.hasCircularColoring`, `SimpleGraph.Colorable.circChromaticNum_le`, `SimpleGraph.circChromaticNum_eq_two_of_colorable_two`, `SimpleGraph.circChromaticNum_le_chromaticNumber`, `SimpleGraph.completeGraph_circChromaticNum`.
- **Circular coloring on `SignedGraph`, switching invariance, and the digon theorem**: `SignedGraph.IsCircularColoring`, `SignedGraph.HasCircularColoring`, `SignedGraph.IsCircularColorable`, `SignedGraph.circChromaticNum`, `SignedGraph.circChromaticNum_allPos`, `SignedGraph.circChromaticNum_allNeg`, `SignedGraph.Hom.circChromaticNum_le`, `SignedGraph.IsSignedSubgraph.circChromaticNum_le`, `SignedGraph.Iso.circChromaticNum_eq`, `SignedGraph.IsCircularColoring.switch`, `SignedGraph.circChromaticNum_switch`, `SignedGraph.SwitchingEquiv.circChromaticNum_eq`, `SignedGraph.IsBalanced.circChromaticNum_eq_graph`, `SignedGraph.isCircularColorable_of_finite_loopless`, `SignedGraph.circChromaticNum_le_two_mul_card`, `SignedGraph.circChromaticNum_le_two_mul`, `SignedGraph.circChromaticNum_digonGraph_le`, `SignedGraph.circChromaticNum_digonGraph`, and concrete `K₃` witnesses.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Zhu 2001](https://doi.org/10.1016/s0012-365x(00)00217-x), *Circular chromatic number*; [Vince 1988](https://doi.org/10.1002/jgt.3190120411), *Star chromatic number*; [Kang & Steffen 2017](https://doi.org/10.1002/jgt.22147), *Circular coloring of signed graphs*; [Zaslavsky 1982](https://doi.org/10.1016/0012-365x(82)90144-3), *Signed graph coloring*


### Signed Incidence Matrices and Zaslavsky's Rank Formula

`PaperLib.Combinatorics.SignedGraph.IncidenceRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/IncidenceRank.lean) · 39 public theorems · 18 definitions · 1,382 lines

This module extends `PaperLib.Combinatorics.SignedGraph.Switching` with signed (bidirected) incidence matrices of signed multigraphs `SignedGraph α β`, Harary's field-valued vertex switching potential characterization on connected components, and Zaslavsky's matrix-rank theorem for both loopless signed multigraphs and signed multigraphs with half-edges over any field `K` of characteristic zero.

**Main declarations**

- **Signed incidence matrices**: `SignedGraph.IsSignedIncidence`, `SignedGraph.isSignedIncidence_def`, `SignedGraph.IsSignedIncidence.of_isLink`, `SignedGraph.incidenceMatrix`, `SignedGraph.incidenceMatrix_def`, `SignedGraph.incidenceMatrix_apply`, `SignedGraph.incidenceMatrix_apply_of_mem`, `SignedGraph.incidenceMatrix_apply_of_notMem`, `SignedGraph.isSignedIncidence_incidenceMatrix`, `SignedGraph.exists_isSignedIncidence`.
- **Balanced connected components and switching potentials**: `SignedGraph.IsBalancedComponent`, `SignedGraph.isBalancedComponent_def`, `SignedGraph.balancedComponentCount`, `SignedGraph.balancedComponentCount_def`, `SignedGraph.balancedComponentCount_eq_fintype_card`, `SignedGraph.isBalanced_iff_forall_isBalancedComponent`, `SignedGraph.isBalancedComponent_iff_exists_potential`, `SignedGraph.isBalanced_iff_exists_potential`, `SignedGraph.balancedComponentCount_le_componentCount`, `SignedGraph.balancedComponentCount_eq_componentCount_of_isBalanced`.
- **Zaslavsky's rank theorem for signed multigraphs**: `SignedGraph.rank_eq_ncard_vertexSet_sub_balancedComponentCount`, `SignedGraph.rank_eq_card_sub_balancedComponentCount`, `SignedGraph.rank_incidenceMatrix_eq_ncard_vertexSet_sub_balancedComponentCount`, `SignedGraph.rank_incidenceMatrix_eq_card_sub_balancedComponentCount`, `SignedGraph.rank_eq_ncard_vertexSet_sub_componentCount_of_isBalanced`, `SignedGraph.rank_eq_card_sub_componentCount_of_isBalanced`.
- **Signed multigraphs with half-edges**: `SignedGraph.IsHalfEdgeIncidence`, `SignedGraph.isHalfEdgeIncidence_def`, `SignedGraph.IsSignedHalfIncidence`, `SignedGraph.isSignedHalfIncidence_def`, `SignedGraph.isSignedHalfIncidence_fromCols_iff`, `SignedGraph.halfEdgeMatrix`, `SignedGraph.halfEdgeMatrix_def`, `SignedGraph.halfEdgeMatrix_apply`, `SignedGraph.isHalfEdgeIncidence_halfEdgeMatrix`, `SignedGraph.IsBalancedHalfFreeComponent`, `SignedGraph.isBalancedHalfFreeComponent_def`, `SignedGraph.balancedHalfFreeComponentCount`, `SignedGraph.balancedHalfFreeComponentCount_def`, `SignedGraph.balancedHalfFreeComponentCount_eq_fintype_card`, `SignedGraph.rank_eq_ncard_union_sub_balancedHalfFreeComponentCount`, `SignedGraph.rank_eq_ncard_vertexSet_sub_balancedHalfFreeComponentCount`, `SignedGraph.rank_eq_card_sub_balancedHalfFreeComponentCount`, `SignedGraph.rank_fromCols_eq_ncard_union_sub_balancedHalfFreeComponentCount`, `SignedGraph.rank_fromCols_eq_card_sub_balancedHalfFreeComponentCount`.
- **Concrete witnesses**: `SignedGraph.triangleTail`, `SignedGraph.triangleHead`, `SignedGraph.balancedTriangleIncidence`, `SignedGraph.weaklyNegTriangleIncidence`, `SignedGraph.rank_balancedTriangleIncidence`, `SignedGraph.rank_weaklyNegTriangleIncidence`, `SignedGraph.balancedTriangleHalfIncidence`, `SignedGraph.rank_balancedTriangleHalfIncidence`.

**Sources**: [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*


### Signed Graphs, Balance, Antibalance, and Frustration

`PaperLib.Combinatorics.SignedGraph.Looped` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Looped.lean) · 104 public theorems · 28 definitions · 1,353 lines

This module develops looped signed simple graphs on an arbitrary vertex type `V`, modeled via `SimpleGraph.LoopedSignedGraph V` as unordered-pair assignments `weight : Sym2 V → Option ℤˣ` allowing positive/negative edges and loops. It establishes the interaction-matrix interface, sign negation, edge deletion, induced subgraphs, finite loop and edge counts, walk signs, balance/antibalance duality, Harary's balance and antibalance characterizations on arbitrary vertex types, the frustration and antibalancing indices, the quadratic antibalancing objective `antibalancePhi`, and concrete finite witnesses on `Fin 3` and `Fin 4`.

**Main declarations**

- `SimpleGraph.LoopedSignedGraph`, `SimpleGraph.LoopedSignedGraph.weightInt`, `SimpleGraph.LoopedSignedGraph.toSimpleGraph`, `SimpleGraph.LoopedSignedGraph.edgeSign`, `SimpleGraph.LoopedSignedGraph.matrixWeight`, `SimpleGraph.LoopedSignedGraph.interactionMatrix`, `SimpleGraph.LoopedSignedGraph.loopWeight`, `SimpleGraph.LoopedSignedGraph.loopWeight_mem`, `SimpleGraph.LoopedSignedGraph.ofSimpleGraph`, `SimpleGraph.LoopedSignedGraph.ofMatrix`, `SimpleGraph.LoopedSignedGraph.interactionMatrix_ofMatrix`, `SimpleGraph.LoopedSignedGraph.ofMatrix_interactionMatrix`: signed graph carrier, projections to simple graphs and `{-1, 0, 1}` interaction matrices, and canonical constructors.
- `SimpleGraph.LoopedSignedGraph.instNeg`, `SimpleGraph.LoopedSignedGraph.deleteEdges`, `SimpleGraph.LoopedSignedGraph.induce`, `SimpleGraph.LoopedSignedGraph.toSimpleGraph_neg`, `SimpleGraph.LoopedSignedGraph.neg_neg`, `SimpleGraph.LoopedSignedGraph.loopWeight_neg`, `SimpleGraph.LoopedSignedGraph.matrixWeight_neg_of_ne`, `SimpleGraph.LoopedSignedGraph.toSimpleGraph_deleteEdges`, `SimpleGraph.LoopedSignedGraph.loopWeight_deleteEdges`, `SimpleGraph.LoopedSignedGraph.toSimpleGraph_induce`, `SimpleGraph.LoopedSignedGraph.matrixWeight_induce`, `SimpleGraph.LoopedSignedGraph.loopWeight_induce`: sign negation, edge deletion, induced signed subgraphs, and preservation laws.
- `SimpleGraph.LoopedSignedGraph.dPos`, `SimpleGraph.LoopedSignedGraph.dNeg`, `SimpleGraph.LoopedSignedGraph.numEdges`, `SimpleGraph.LoopedSignedGraph.sum_diag_interactionMatrix_eq`, `SimpleGraph.LoopedSignedGraph.dPos_neg`, `SimpleGraph.LoopedSignedGraph.dNeg_neg`, `SimpleGraph.LoopedSignedGraph.numEdges_neg`: finite loop/edge counts and the interaction-matrix trace formula.
- `SimpleGraph.LoopedSignedGraph.walkSign`, `SimpleGraph.LoopedSignedGraph.walkSign_nil`, `SimpleGraph.LoopedSignedGraph.walkSign_cons`, `SimpleGraph.LoopedSignedGraph.walkSign_append`, `SimpleGraph.LoopedSignedGraph.walkSign_reverse`, `SimpleGraph.LoopedSignedGraph.walkSign_neg`, `SimpleGraph.LoopedSignedGraph.IsBalanced`, `SimpleGraph.LoopedSignedGraph.IsAntibalanced`, `SimpleGraph.LoopedSignedGraph.isAntibalanced_iff_neg_isBalanced`, `SimpleGraph.LoopedSignedGraph.isBalanced_iff_exists_coloring`, `SimpleGraph.LoopedSignedGraph.isAntibalanced_iff_exists_coloring`: walk signs, balance/antibalance duality, and Harary's theorems on arbitrary vertex types.
- `SimpleGraph.LoopedSignedGraph.frustrationIndex`, `SimpleGraph.LoopedSignedGraph.antibalanceIndex`, `SimpleGraph.LoopedSignedGraph.antibalanceIndex_eq_frustrationIndex_neg`, `SimpleGraph.LoopedSignedGraph.antibalanceFrustratedEdges`, `SimpleGraph.LoopedSignedGraph.antibalanceIndex_le_card_frustrated`, `SimpleGraph.LoopedSignedGraph.exists_coloring_card_frustrated_eq_antibalanceIndex`, `SimpleGraph.LoopedSignedGraph.antibalancePhi`, `SimpleGraph.LoopedSignedGraph.two_mul_antibalancePhi_eq_sum`, `SimpleGraph.LoopedSignedGraph.antibalancePhi_eq_numEdges_sub_two_mul_card`, `SimpleGraph.LoopedSignedGraph.antibalancePhi_le`, `SimpleGraph.LoopedSignedGraph.exists_coloring_antibalancePhi_eq`: frustration/antibalancing indices and quadratic optimization equivalence.
- Concrete witnesses on `Fin 3` and `Fin 4`: `SimpleGraph.LoopedSignedGraph.posTriangle`, `SimpleGraph.LoopedSignedGraph.posFourCycle`, `SimpleGraph.LoopedSignedGraph.posCompleteFour`, `SimpleGraph.LoopedSignedGraph.frustratedFourCycle`, `SimpleGraph.LoopedSignedGraph.antibalancedTriangle`, and `SimpleGraph.LoopedSignedGraph.mixedLoopMatrixGraph`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Hou, Li & Pan 2003](https://doi.org/10.1080/0308108031000053611), *On the Laplacian Eigenvalues of Signed Graphs*


### Signed Simple Graph Switching, Main Eigenvalues, and Acyclic Signatures

`PaperLib.Combinatorics.SignedGraph.MainEigenvalue` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/MainEigenvalue.lean) · 58 public theorems · 12 definitions · 946 lines

This module extends `PaperLib.Combinatorics.SignedGraph.Simple` and `PaperLib.Combinatorics.SignedGraph.Spectrum` with Rademacher switching vectors, diagonal switching conjugation, signed adjacency eigenspaces, main eigenvalues, orthonormal main-eigenvector bases, Zaslavsky's acyclic switching lemma, and concrete witnesses on `pathGraph 2` and `pathGraph 5`.

**Main declarations**

- **Rademacher vectors & signed switchings**: `SimpleGraph.SignedGraph.rademacherVec`, `SimpleGraph.SignedGraph.subsetSwitching`, `SimpleGraph.SignedGraph.vertexSwitching`, `SimpleGraph.SignedGraph.pairSwitching`, `SimpleGraph.signedSwitch`, `SimpleGraph.SignedGraph.spectrumMultiset_switchBy`, `SimpleGraph.SignedGraph.eigenvalueMultiplicity_toAllPos`, `SimpleGraph.SignedGraph.eigenvalueMultiplicity_switchBy`, `SimpleGraph.spectrumMultiset_signedSwitch`, `SimpleGraph.eigenvalueMultiplicity_signedSwitch`.
- **Diagonal switching matrices & conjugation**: `SimpleGraph.SignedGraph.switchDiag`, `SimpleGraph.SignedGraph.adjMatrix_switchBy_eq_switchDiag`, `SimpleGraph.SignedGraph.mulVec_adjMatrix_switchBy_iff`.
- **Eigenspaces, distinct spectrum, main eigenvalues & main eigenbases**: `SimpleGraph.SignedGraph.eigenspace`, `SimpleGraph.SignedGraph.euclideanEigenspace`, `SimpleGraph.SignedGraph.eigenspaceEquivEuclideanEigenspace`, `SimpleGraph.SignedGraph.spec`, `SimpleGraph.SignedGraph.spec_toAllPos`, `SimpleGraph.spec_signedSwitch`, `SimpleGraph.SignedGraph.sum_eigenvalueMultiplicity_spec`, `SimpleGraph.SignedGraph.finrank_eigenspace_eq_eigenvalueMultiplicity`, `SimpleGraph.SignedGraph.mem_spec_iff_eigenspace_ne_bot`, `SimpleGraph.SignedGraph.exists_nonzero_eigenvector_of_mem_spec`, `SimpleGraph.SignedGraph.IsMainEigenvalue`, `SimpleGraph.SignedGraph.mainEigenvalues`, `SimpleGraph.SignedGraph.isMainEigenvalue_toAllPos_iff`, `SimpleGraph.SignedGraph.isMainEigenvalue_switchBy_iff`, `SimpleGraph.SignedGraph.isMainEigenvalue_signedSwitch_iff`, `SimpleGraph.SignedGraph.exists_orthonormalBasis_eigenspace_isMainVec`, `SimpleGraph.SignedGraph.forall_isMainEigenvalue_iff_exists_orthonormalEigenbasis_isMainVec`.
- **Acyclic signed simple graphs (Zaslavsky)**: `SimpleGraph.SignedGraph.IsAcyclic.exists_switchBy_toAllPos_eq`, `SimpleGraph.IsAcyclic.exists_signedSwitch_eq`.
- **Concrete witnesses**: `SimpleGraph.SignedGraph.not_forall_isMainEigenvalue_signedSwitch_pathGraph_two`, `SimpleGraph.SignedGraph.forall_isMainEigenvalue_signedSwitch_pathGraph_five`.

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Belardo, Cioabă, Koolen & Wang 2019](https://doi.org/10.26493/2590-9770.1286.d7b), *Open problems in the spectral theory of signed graphs*; [Germina, Hameed K & Zaslavsky 2011](https://doi.org/10.1016/j.laa.2010.10.026), *On products and line graphs of signed graphs, their eigenvalues and energy*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*


### Matroid Independence, Bases, Dependence, and Signed Circuits of Signed Bidirected Graphs

`PaperLib.Combinatorics.SignedGraph.MatroidRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/MatroidRank.lean) · 12 public theorems · 3 definitions · 1,431 lines

This module establishes Zaslavsky's matroidal characterization of independence, bases, dependence, and circuits in the bias matroid `Γ.biasMatroid τ` and signed graphic matroid `Γ.signedMatroid` of a loopless-links signed bidirected graph `SignedBidirectedGraph V E` under standard Lean axioms:

1. **Independence, bases, and dependence**: `signedMatroid_indep_iff`, `biasMatroid_indep_iff`, `linearIndependent_incidenceCol_rat_iff`, `linearIndependent_incidenceCol_real_iff`, `signedMatroid_isBase_iff`, `biasMatroid_isBase_iff`, `signedMatroid_dep_iff`, and `biasMatroid_dep_iff`.
2. **Signed circuits, balanced circles, and handcuffs**: `signedMatroid_isCircuit_iff`, `biasMatroid_isCircuit_iff`, `isSignedCircuit_iff_isBalancedCircle_or_isHandcuff`, and `signedMatroid_dep_iff_exists_isSignedCircuit`.

**Public declarations** (extracted from source; the module docstring lists none)

`signedMatroid_indep_iff`, `biasMatroid_indep_iff`, `linearIndependent_incidenceCol_rat_iff`, `linearIndependent_incidenceCol_real_iff`, `signedMatroid_isBase_iff`, `biasMatroid_isBase_iff`, `signedMatroid_dep_iff`, `biasMatroid_dep_iff`, `signedMatroid_isCircuit_iff`, `biasMatroid_isCircuit_iff`, `isSignedCircuit_iff_isBalancedCircle_or_isHandcuff`, `signedMatroid_dep_iff_exists_isSignedCircuit`

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*


### Signed Graph Minors, Odd Clique Minors, and the Odd Hadwiger Number

`PaperLib.Combinatorics.SignedGraph.Minors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Minors.lean) · 82 public theorems · 6 definitions · 914 lines

Flags: 1 formalization caveat

This module develops signed graph minors for the canonical simple signed graph carrier `SimpleGraph.SignedGraph V` (`PaperLib.Combinatorics.SignedGraph.Simple`), establishes their preorder calculus, switching invariance, and isomorphism invariance, proves the exact equivalence between `SimpleGraph.IsOddMinor H G` and signed minor containment `H.toAllNeg.IsMinor G.toAllNeg`, and develops the odd Hadwiger number `SimpleGraph.oddHadwigerNumber` alongside `SimpleGraph.OddHadwigerConjecture` and `PaperLib.SimpleGraph.hadwigerNumber`:

1. **Positive spanning subgraph and subset switching** (`SimpleGraph.SignedGraph.posGraph`, `SimpleGraph.SignedGraph.switchSet`, `SimpleGraph.SignedGraph.switchBy_eq_switchSet`, `SimpleGraph.SignedGraph.posGraph_switchSet_toAllNeg`): `S.posGraph` retains edges of sign `1` in `S.ground`; `S.switchSet U` switches `S` by the indicator potential `-1` on `U` and `1` outside `U`, identifying `(G.toAllNeg.switchSet U).posGraph` with `G.between U Uᶜ` (and `G.cutSubgraph c` for `U = {v | c v = true}`).
2. **Signed graph minors** (`SimpleGraph.SignedGraph.IsDirectMinorModel`, `SimpleGraph.SignedGraph.IsMinor`, `SimpleGraph.SignedGraph.IsMinor.refl`, `SimpleGraph.SignedGraph.IsMinor.trans`, `SimpleGraph.SignedGraph.IsSwitchingEquiv.isMinor_congr`, `SimpleGraph.SignedGraph.SignedIso.isMinor_congr`, `SimpleGraph.SignedGraph.IsSwitchingIso.isMinor_congr`, `SimpleGraph.SignedGraph.IsMinor.isMinor_ground`): a signed graph `H` is a signed minor of `G` when a potential switching of `G` admits a direct signed minor model of `H` (Bags nonempty, pairwise disjoint, connected in `posGraph`, with matching-sign inter-bag edges).
3. **Odd minors and the odd Hadwiger number** (`SimpleGraph.isMinor_iff_isMinor_toAllPos`, `SimpleGraph.isOddMinorModel_iff_isDirectMinorModel_toAllNeg`, `SimpleGraph.isOddMinor_iff_isMinor_toAllNeg`, `SimpleGraph.hasOddCliqueMinor_iff_isMinor_toAllNeg`, `SimpleGraph.oddHadwigerNumber`, `SimpleGraph.oddHadwigerNumber_le_hadwigerNumber`, `SimpleGraph.oddHadwigerConjecture_iff_le_oddHadwigerNumber`, `SimpleGraph.IsBipartite.oddHadwigerNumber_le_two_and_chromaticNumber_le`, `SimpleGraph.oddHadwigerNumber_lt_hadwigerNumber_cycleGraph_four`): connects `SimpleGraph.IsOddMinor` and `SimpleGraph.HasOddCliqueMinor` with signed minors of `toAllNeg`, defines `SimpleGraph.oddHadwigerNumber` parallel to `PaperLib.SimpleGraph.hadwigerNumber`, establishes `χ(G) ≤ h_o(G) ≤ h(G)` on bipartite graphs, and separates `h_o(C_4) = 2 < 3 = h(C_4)`.

**Main declarations**

- `SimpleGraph.SignedGraph.posGraph`, `SimpleGraph.SignedGraph.switchSet`, `SimpleGraph.SignedGraph.switchBy_eq_switchSet`, `SimpleGraph.SignedGraph.isSwitchingEquiv_switchSet`.
- `SimpleGraph.SignedGraph.IsDirectMinorModel`, `SimpleGraph.SignedGraph.IsMinor`, `SimpleGraph.SignedGraph.isMinor_iff_exists_switchSet`, `SimpleGraph.SignedGraph.isMinor_iff_exists_isSwitchingEquiv`, `SimpleGraph.SignedGraph.IsMinor.refl`, `SimpleGraph.SignedGraph.IsMinor.trans`, `SimpleGraph.SignedGraph.IsSwitchingEquiv.isMinor_congr`, `SimpleGraph.SignedGraph.SignedIso.toAllNeg`, `SimpleGraph.SignedGraph.SignedIso.isMinor_congr`, `SimpleGraph.SignedGraph.IsSwitchingIso.isMinor_congr`, `SimpleGraph.SignedGraph.IsMinor.isMinor_ground`.
- `SimpleGraph.isMinor_iff_isMinor_toAllPos`, `SimpleGraph.isOddMinorModel_iff_isDirectMinorModel_toAllNeg`, `SimpleGraph.isOddMinor_iff_isMinor_toAllNeg`, `SimpleGraph.hasOddCliqueMinor_iff_isMinor_toAllNeg`, `SimpleGraph.hasOddCliqueMinor_iff_exists_switchSet`.
- `SimpleGraph.oddHadwigerNumber`, `SimpleGraph.le_oddHadwigerNumber_iff`, `SimpleGraph.oddHadwigerNumber_le_hadwigerNumber`, `SimpleGraph.chromaticNumber_toNat_le_oddHadwigerNumber_iff`, `SimpleGraph.oddHadwigerConjecture_iff_le_oddHadwigerNumber`, `SimpleGraph.oddHadwigerConjecture_iff_minorFree`, `SimpleGraph.IsBipartite.oddHadwigerNumber_le_two_and_chromaticNumber_le`, `SimpleGraph.oddHadwigerNumber_bot_of_isEmpty`, `SimpleGraph.oddHadwigerNumber_bot_of_nonempty`, `SimpleGraph.oddHadwigerNumber_top`, `SimpleGraph.oddHadwigerNumber_lt_hadwigerNumber_cycleGraph_four`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Reed 1999](https://doi.org/10.1007/s004930050056), *Mangoes and Blueberries*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Naserasr, Rollová & Sopena 2014](https://doi.org/10.1002/jgt.21817), *Homomorphisms of Signed Graphs*


### Non-Complete Extended `p`-Sum (NEPS) and Cartesian Products of Signed Simple Graphs

`PaperLib.Combinatorics.SignedGraph.NepsProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/NepsProduct.lean) · 45 public theorems · 13 definitions · 718 lines

This module formalizes the Cvetković non-complete extended `p`-sum (NEPS) of unsigned simple graphs and its signed generalization due to Germina, Hameed, and Zaslavsky (2011), together with the signed Cartesian (box) product and the real adjacency spectral formulas for both products.

**Main declarations**

- **Unsigned NEPS**: `SimpleGraph.nepsSingle`, `SimpleGraph.nepsSingle_adj_unique`, `SimpleGraph.neps`, `SimpleGraph.neps_eq_biSup`, `SimpleGraph.finTwoFamily`, `SimpleGraph.nepsPairBoxIso`.
- **Signed NEPS & box product**: `SimpleGraph.SignedGraph.nepsSingle`, `SimpleGraph.SignedGraph.neps`, `SimpleGraph.SignedGraph.edgeSign_neps_of_nepsSingle`, `SimpleGraph.SignedGraph.boxProd`, `SimpleGraph.SignedGraph.nepsPairBoxSignedIso`, `SimpleGraph.SignedGraph.nepsVecPairBoxSignedIso`.
- **Spectral formulas**: `SimpleGraph.SignedGraph.adjMatrix_neps_apply`, `SimpleGraph.SignedGraph.charpoly_neps_eq_prod`, `SimpleGraph.SignedGraph.spectrumMultiset_neps_of_map_eq`, `SimpleGraph.SignedGraph.spectrumMultiset_neps_eq_map_eigenvalues₀`, `SimpleGraph.SignedGraph.AreCospectral.neps`, `SimpleGraph.SignedGraph.spectrumMultiset_boxProd`, `SimpleGraph.SignedGraph.HasSymmetricSpectrum.boxProd`.

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Germina, Hameed K & Zaslavsky 2011](https://doi.org/10.1016/j.laa.2010.10.026), *On products and line graphs of signed graphs, their eigenvalues and energy*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*


### Determinantal and Minor-GCD Identities for Signed Pseudo-Forests

`PaperLib.Combinatorics.SignedGraph.PseudoForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/PseudoForest.lean) · 8 public theorems · 4 definitions · 1,090 lines

This module establishes Zaslavsky's maximal-minor determinant and rectangular minor-GCD formulas for finite signed trees, halfedge trees, loop trees, signed pseudo-trees, and general finite signed pseudo-forests of a signed bidirected graph `SignedBidirectedGraph V E` under standard Lean axioms:

1. **Tree, halfedge-tree, and loop-tree determinants and minor GCDs**: maximal minor determinants and transpose minor GCDs for halfedge trees (`isHalfedgeTree_natAbs_det`, `isHalfedgeTree_minorGcd_transpose`), signed trees (`isSignedTree_minorGcd_transpose`), and loop trees (`isLoopTree_natAbs_det`, `isLoopTree_minorGcd_transpose`).
2. **Signed pseudo-tree determinants and minor GCDs**: vertex-switching reduction of an unbalanced unicyclic component to a single negative link over a positive spanning tree, showing every square reindexing of its incidence matrix has determinant `±2` (`isSignedPseudoTree_natAbs_det`) and transpose minor GCD `±2` (`isSignedPseudoTree_minorGcd_transpose`).
3. **General signed pseudo-forest minor-GCD formula**: block-diagonal factorization over connected components proving `|(B(Γ|_F, τ))ᵀ.minorGcd| = 2 ^ (pseudoTreeCompCount + loopTreeCompCount)` and linear independence over `ℚ` and `ℝ` (`pseudoForest_minorGcd_natAbs`).

**Main declarations**

- **Component determinants and minor GCDs**: `SignedGraph.SignedBidirectedGraph.isHalfedgeTree_natAbs_det`, `SignedGraph.SignedBidirectedGraph.isHalfedgeTree_minorGcd_transpose`, `SignedGraph.SignedBidirectedGraph.isSignedTree_minorGcd_transpose`, `SignedGraph.SignedBidirectedGraph.isLoopTree_natAbs_det`, `SignedGraph.SignedBidirectedGraph.isLoopTree_minorGcd_transpose`, `SignedGraph.SignedBidirectedGraph.isSignedPseudoTree_natAbs_det`, `SignedGraph.SignedBidirectedGraph.isSignedPseudoTree_minorGcd_transpose`.
- **Signed pseudo-forest minor GCD and column independence**: `SignedGraph.SignedBidirectedGraph.pseudoForest_minorGcd_natAbs`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Horn & Johnson 2012](https://doi.org/10.1017/cbo9781139020411), *Matrix Analysis*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*


### Rooted Products of Simple and Signed Graphs, Godsil–McKay Determinant, and Schwenk's Formula

`PaperLib.Combinatorics.SignedGraph.RootedProduct` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/RootedProduct.lean) · 54 public theorems · 17 definitions · 840 lines

Heterogeneous and uniform rooted products of unsigned (`SimpleGraph V`) and signed (`SimpleGraph.SignedGraph V`) simple graphs, connectedness and bipartite-fiber clique localization, the signed and unsigned Godsil–McKay determinant formula (1978), and Schwenk's rational and pointwise characteristic polynomial formulas (1974), under standard Lean axioms.

**Main declarations**

- `SimpleGraph.rootedProduct`, `SimpleGraph.uniformRootedProduct`, `SimpleGraph.uniformRootedProductIso`, `SimpleGraph.Connected.uniformRootedProduct`, `SimpleGraph.IsNClique.snd_eq_of_uniformRootedProduct`, `SimpleGraph.isNClique_top_uniformRootedProduct_iff`.
- `SimpleGraph.SignedGraph.rootedProduct`, `SimpleGraph.SignedGraph.uniformRootedProduct`, `SimpleGraph.SignedGraph.uniformRootedProductSignedIso`, `SimpleGraph.SignedGraph.uniformRootedProductRootSignedIso`.
- `SimpleGraph.SignedGraph.godsilMcKayMatrix`, `SimpleGraph.godsilMcKayMatrix`, `SimpleGraph.SignedGraph.charpoly_rootedProduct`, `SimpleGraph.charpoly_rootedProduct`, `SimpleGraph.SignedGraph.algebraMap_charpoly_uniformRootedProduct`, `SimpleGraph.SignedGraph.eval_charpoly_uniformRootedProduct`.

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Godsil & McKay 1978](https://doi.org/10.1017/s0004972700007760), *A new graph product and its spectrum*; [Germina, Hameed K & Zaslavsky 2011](https://doi.org/10.1016/j.laa.2010.10.026), *On products and line graphs of signed graphs, their eigenvalues and energy*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*


### Signed Bidirected Graphs, Vertex Switching, Biorientations, and Multigraph Bridges

`PaperLib.Combinatorics.SignedGraph.SignedGraphicMatroid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/SignedGraphicMatroid.lean) · 67 public theorems · 32 definitions · 1,412 lines

General signed bidirected graphs `SignedBidirectedGraph V E`, biorientations `τ : E → Bool`, integer incidence matrices, vertex switching and diagonal sign conjugation, canonical bridges with `SignedGraph` and `Graph`, sources and sinks, bidirected cycles, acyclic biorientations via vertex potentials, and totally cyclic biorientations via positive flows in Lean 4 with standard axioms.

**Main declarations**

- **Signed bidirected graphs**: `SignedGraph.SignedEdgeSpec`, `SignedGraph.SignedBidirectedGraph`, `SignedGraph.IsLooplessLinks`, `SignedGraph.SignedBidirectedGraph.restrictEdges`.
- **Incidence matrices and vertex switching**: `SignedGraph.SignedBidirectedGraph.orientSign`, `SignedGraph.SignedBidirectedGraph.incidenceCol`, `SignedGraph.SignedBidirectedGraph.incidenceMatrix`, `SignedGraph.SignedBidirectedGraph.flipOrient`, `SignedGraph.SignedBidirectedGraph.switchVertices`, `SignedGraph.SignedBidirectedGraph.diagSign`, `SignedGraph.SignedBidirectedGraph.switchOrient`, `SignedGraph.SignedBidirectedGraph.diagSignUnit`, `SignedGraph.SignedBidirectedGraph.incidenceMatrix_switchVertices`.
- **Biorientations, potentials, and flows**: `SignedGraph.SignedBidirectedGraph.IsSource`, `SignedGraph.SignedBidirectedGraph.IsSink`, `SignedGraph.SignedBidirectedGraph.stepEntry`, `SignedGraph.SignedBidirectedGraph.stepExit`, `SignedGraph.SignedBidirectedGraph.StepMatch`, `SignedGraph.SignedBidirectedGraph.IsBidirectedCycle`, `SignedGraph.SignedBidirectedGraph.IsAcyclic`, `SignedGraph.SignedBidirectedGraph.IsTotallyCyclic`, `SignedGraph.SignedBidirectedGraph.bidirectedCycle_sum_incidenceCol_eq_zero`, `SignedGraph.SignedBidirectedGraph.exists_isSource_or_isSink_of_isAcyclic`, `SignedGraph.SignedBidirectedGraph.isAcyclic_iff_exists_potential`, `SignedGraph.SignedBidirectedGraph.isTotallyCyclic_iff_exists_pos_flow`.
- **Canonical multigraph and signed-graph bridges**: `SignedGraph.SignedBidirectedGraph.toLinkGraph`, `SignedGraph.toSignedBidirectedGraph`, and their `_def`/`@[simp]` incidence, switching, restriction, and connectedness APIs.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*; [Zaslavsky 1991](https://doi.org/10.1016/0095-8956(91)90005-5), *Biased graphs. II. The three matroids*


### Unbalanced Cycles, Signed OCP-Treewidth, Signed Minors, and Signed Incidence Matrices

`PaperLib.Combinatorics.SignedGraph.SignedIncidence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/SignedIncidence.lean) · 111 public theorems · 22 definitions · 1,464 lines

Flags: 3 formalization caveats

Structural invariants, minor operations, and vertex-edge incidence matrices for signed multigraphs `SignedGraph α β` on arbitrary vertex and edge types (proved under standard Lean axioms):

1. **Unbalanced circles (`SignedGraph.IsUnbalancedCircle`)**: circles with an odd number of negative edges, walk-sign characterization, and switching invariance.
2. **Unbalanced cycle packings (`SignedGraph.HasUnbalancedCyclePacking`, `SignedGraph.unbalancedCyclePackingNum`)**: vertex-disjoint unbalanced simple cycles, switching and isomorphism invariance, attainment, and `Sg.IsBalanced ↔ Sg.unbalancedCyclePackingNum = 0`.
3. **Signed OCP-treewidth (`SignedGraph.IsSignedOCPTreeDecomposition`, `SignedGraph.IsSignedOCPTreeDecompositionOfWidthLe`, `SignedGraph.HasSignedOCPTreewidthLe`, `SignedGraph.signedOCPTreewidth`)**: apex-bag tree decompositions, subgraph monotonicity, switching invariance, and `Sg.IsBalanced ↔ Sg.signedOCPTreewidth = 0`.
4. **Signed minors (`SignedGraph.contractEdge`, `SignedGraph.IsSignedStepMinor`, `SignedGraph.IsSignedMinor`)**: even non-loop edge contraction, universe-polymorphic signed minors, and balance preservation.
5. **Signed incidence matrices (`SignedGraph.IsSignedVertexEdgeIncidence`, `SignedGraph.IsSignedEdgeVertexIncidence`, `SignedGraph.switchMatrix`, `SignedGraph.canonicalIncidence`)**: integer incidence matrices, switching covariance, existence.
6. **Concrete witnesses**: positive and negative witnesses on `K₃` signed triangles.

**Public declarations** (extracted from source; the module docstring lists none)

`IsUnbalancedCircle`, `isUnbalancedCircle_def`, `isUnbalancedCircle_iff`, `IsUnbalancedCircle.isCircle`, `IsUnbalancedCircle.subset_edgeSet`, `IsUnbalancedCircle.finite`, `isUnbalancedCircle_iff_isCircle_and_not_isBalancedCircle`, `isUnbalancedCircle_iff_not_isBalancedCircle_of_finite`, `isUnbalancedCircle_iff_not_isBalancedCircle_of_isCircle`, `isUnbalancedCircle_iff_walkSign_eq_neg`, `IsWeaklyNegCircle.isUnbalancedCircle`, `isUnbalancedCircle_switch_iff`, `SwitchingEquiv.isUnbalancedCircle_iff`, `isBalanced_iff_forall_not_isUnbalancedCircle`, `HasUnbalancedCyclePacking`, `hasUnbalancedCyclePacking_def`, `hasUnbalancedCyclePacking_iff`, `HasUnbalancedCyclePacking.zero`, `HasUnbalancedCyclePacking.mono`, `HasUnbalancedCyclePacking.one_iff_not_isBalanced`, `HasUnbalancedCyclePacking.of_isSignedSubgraph`, `hasUnbalancedCyclePacking_switch_iff`, `Iso.hasUnbalancedCyclePacking_iff`, `SwitchingEquiv.hasUnbalancedCyclePacking_iff`, `HasUnbalancedCyclePacking.card_le`, `bddAbove_hasUnbalancedCyclePacking`, `unbalancedCyclePackingNum`, `unbalancedCyclePackingNum_def`, `hasUnbalancedCyclePacking_unbalancedCyclePackingNum`, `le_unbalancedCyclePackingNum`, `unbalancedCyclePackingNum_le`, `le_unbalancedCyclePackingNum_iff`, `unbalancedCyclePackingNum_le_card`, `IsSignedSubgraph.unbalancedCyclePackingNum_le`, `unbalancedCyclePackingNum_switch`, `SwitchingEquiv.unbalancedCyclePackingNum_eq`, `Iso.unbalancedCyclePackingNum_eq`, `isBalanced_iff_unbalancedCyclePackingNum_eq_zero`, `unbalancedCyclePackingNum_pos_iff`, `vertexSet_induce` …

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Reed 1999](https://doi.org/10.1007/s004930050056), *Mangoes and Blueberries*; [Zaslavsky 1989](https://doi.org/10.1016/0095-8956(89)90063-4), *Biased graphs. I. Bias, balance, and gains*


### Signed Simple Graphs and Edge-Colored Templates

`PaperLib.Combinatorics.SignedGraph.SignedSimple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/SignedSimple.lean) · 185 public theorems · 40 definitions · 1,046 lines

Foundational theory of signed simple graphs (`SignedSimpleGraph V`) on Mathlib's `SimpleGraph V`, with induced signed embeddings, signed graph isomorphisms, local edge operations, and three-valued edge-colored templates (`SimpleGraph.SignedSimpleGraph.Template W`) for forbidden induced signed-subgraph theory.

**Main declarations**

- `SimpleGraph.SignedSimpleGraph`, `SimpleGraph.SignedSimpleGraph.negGraph`, `SimpleGraph.SignedSimpleGraph.Adj`, `SimpleGraph.SignedSimpleGraph.PosAdj`, `SimpleGraph.SignedSimpleGraph.NegAdj`, `SimpleGraph.SignedSimpleGraph.edgeSet`, `SimpleGraph.SignedSimpleGraph.neighborSet`.
- `SimpleGraph.SignedSimpleGraph.IsPositive`, `SimpleGraph.SignedSimpleGraph.IsNegative`, `SimpleGraph.SignedSimpleGraph.allPos`, `SimpleGraph.SignedSimpleGraph.allNeg`, `SimpleGraph.SignedSimpleGraph.bot`, `SimpleGraph.SignedSimpleGraph.IsNontrivial`.
- `SimpleGraph.SignedSimpleGraph.induce`, `SimpleGraph.SignedSimpleGraph.deleteEdges`, `SimpleGraph.SignedSimpleGraph.makePositiveOn`, `SimpleGraph.SignedSimpleGraph.withEdge`, `SimpleGraph.SignedSimpleGraph.induce_deleteEdges`, `SimpleGraph.SignedSimpleGraph.SignLE`.
- `SimpleGraph.SignedSimpleGraph.Embedding` (`H ↪sg G`), `SimpleGraph.SignedSimpleGraph.Embedding.isoInduceRange`, `SimpleGraph.SignedSimpleGraph.Iso` (`H ≃sg G`), `SimpleGraph.SignedSimpleGraph.induceInduceIso`, `SimpleGraph.SignedSimpleGraph.IsInducedSubgraph`.
- `SimpleGraph.SignedSimpleGraph.Template`, `SimpleGraph.SignedSimpleGraph.Template.blkGraph`, `SimpleGraph.SignedSimpleGraph.Realizes`, `SimpleGraph.SignedSimpleGraph.Template.minPos`, `SimpleGraph.SignedSimpleGraph.Template.maxPos`, `SimpleGraph.SignedSimpleGraph.realizes_iff_signLE`, `SimpleGraph.SignedSimpleGraph.MatchesTemplate`, `SimpleGraph.SignedSimpleGraph.MatchesTemplate.pullback`, `SimpleGraph.SignedSimpleGraph.matchesTemplate_iff_existsUnique_realizes`, `SimpleGraph.SignedSimpleGraph.ContainsTemplate`, `SimpleGraph.SignedSimpleGraph.containsTemplate_iff`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*; [Naserasr, Rollová & Sopena 2014](https://doi.org/10.1002/jgt.21817), *Homomorphisms of Signed Graphs*


### Signed Simple Graphs, Vertex Switching, Sign-Symmetry, and Adjacency Spectra

`PaperLib.Combinatorics.SignedGraph.Simple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Simple.lean) · 130 public theorems · 29 definitions · 984 lines

This module develops the foundational theory of signed simple graphs `SimpleGraph.SignedGraph V`, attaching a multiplicative sign in `ℤˣ` (`1` or `-1`) to every edge of an underlying simple graph `G : SimpleGraph V`. Working inside `namespace SimpleGraph`, the carrier `SimpleGraph.SignedGraph V` complements the multigraph carrier `SignedGraph α β` on `Graph α β` without name collisions.

**Main declarations**

- **Signed simple graphs & switching**: `SimpleGraph.SignedGraph`, `SimpleGraph.SignedGraph.edgeSign`, `SimpleGraph.SignedGraph.ext_edgeSign`, `SimpleGraph.SignedGraph.posEdgeSet`, `SimpleGraph.SignedGraph.negEdgeSet`, `SimpleGraph.toAllPos`, `SimpleGraph.toAllNeg`, `SimpleGraph.SignedGraph.switchBy`, `SimpleGraph.SignedGraph.resign`, `SimpleGraph.SignedGraph.IsSwitchingEquiv`, `SimpleGraph.SignedGraph.isSwitchingEquiv_iff_exists_potential`.
- **Operations, signed isomorphisms & sign-symmetry**: `SimpleGraph.SignedGraph.induce`, `SimpleGraph.SignedGraph.deleteVertex`, `SimpleGraph.SignedGraph.sum`, `SimpleGraph.SignedGraph.SignedIso`, `SimpleGraph.SignedGraph.IsSignedIso`, `SimpleGraph.SignedGraph.IsSwitchingIso`, `SimpleGraph.SignedGraph.IsSignSymmetric`, `SimpleGraph.SignedGraph.IsSwitchingIso.isSignSymmetric_iff`.
- **Adjacency matrices, characteristic polynomials, spectra & witnesses**: `SimpleGraph.SignedGraph.adjMatrix`, `SimpleGraph.SignedGraph.isHermitian_adjMatrix_real`, `SimpleGraph.SignedGraph.adjMatrix_switchBy`, `SimpleGraph.SignedGraph.charpolyRing`, `SimpleGraph.SignedGraph.charpoly`, `SimpleGraph.SignedGraph.spectrumMultiset`, `SimpleGraph.SignedGraph.eigenvalueMultiplicity`, `SimpleGraph.SignedGraph.AreCospectral`, `SimpleGraph.SignedGraph.HasSymmetricSpectrum`, `SimpleGraph.SignedGraph.hasSymmetricSpectrum_iff_map_neg`, `SimpleGraph.SignedGraph.isSignSymmetric_toAllPos_top_fin_two`, `SimpleGraph.SignedGraph.not_isSignSymmetric_toAllPos_top_fin_three`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*; [Hou, Li & Pan 2003](https://doi.org/10.1080/0308108031000053611), *On the Laplacian Eigenvalues of Signed Graphs*


### Signed Simple Graphs on Fixed Ground Graphs, Vertex Switching, and Edge-Cut Equivalence

`PaperLib.Combinatorics.SignedGraph.SimpleSwitching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/SimpleSwitching.lean) · 94 public theorems · 23 definitions · 1,054 lines

This module develops the theory of signed simple graphs with a fixed underlying simple graph `Γ` (`SimpleGraph.SignedOn`), vertex switching, switching equivalence classes, exact switching-class enumeration on finite graphs, Zaslavsky's symmetric-difference edge-cut characterization, and the canonical bridges to both `SimpleGraph.SignedGraph V` and the signed multigraph carrier `SignedGraph V (Sym2 V)`:

1. **Signed graphs on `Γ` and canonical bridges**: `SimpleGraph.SignedOn`, `SimpleGraph.SignedOn.allPos`, positive/negative edge sets (`posEdgeSet`, `negEdgeSet`), positive and negative spanning subgraphs (`posGraph`, `negGraph`), constructors from negative subgraphs or edge finsets (`ofNegGraph`, `ofNegFinset`), the canonical embedding `SimpleGraph.SignedOn.toSimpleSignedGraph` into `SimpleGraph.SignedGraph V`, and the canonical embedding `SimpleGraph.SignedOn.toSignedGraph` into `SignedGraph V (Sym2 V)`.
2. **Signed adjacency matrix and vertex switching**: `SimpleGraph.SignedOn.signedAdjMatrix`, `SimpleGraph.SignedOn.switch`, single-vertex switching `SimpleGraph.vertexSwitch`, sequential switching `SimpleGraph.SignedOn.switchList`, diagonal switching matrices `SimpleGraph.switchingDiagMatrix`, the conjugation identity `SimpleGraph.SignedOn.signedAdjMatrix_switch`, and bridge identities `SimpleGraph.SignedOn.toSimpleSignedGraph_switch` and `SimpleGraph.SignedOn.toSimpleSignedGraph_adjMatrix`.
3. **Switching equivalence, counting, and Zaslavsky's edge-cut characterization**: `SimpleGraph.SignedOn.IsSwitchingEquiv`, `SimpleGraph.switchingSetoid`, `SimpleGraph.SwitchingClass`, exact switching-class counts `SimpleGraph.card_switchingClass_of_connected` and `SimpleGraph.card_switchingClass`, the finite equivalence `SimpleGraph.SignedOn.isSwitchingEquiv_iff_simple`, and Zaslavsky's edge-cut characterization `SimpleGraph.SignedOn.isSwitchingEquiv_iff_isEdgeCut`.

**Main declarations**

- `SimpleGraph.SignedOn`, `SimpleGraph.SignedOn.equivFun`, `SimpleGraph.SignedOn.allPos`, `SimpleGraph.SignedOn.toSimpleSignedGraph`, `SimpleGraph.SignedOn.signedOnEquivSimpleSubtype`, `SimpleGraph.SignedOn.posEdgeSet`, `SimpleGraph.SignedOn.negEdgeSet`, `SimpleGraph.SignedOn.posGraph`, `SimpleGraph.SignedOn.negGraph`, `SimpleGraph.SignedOn.ofNegGraph`, `SimpleGraph.SignedOn.ofNegFinset`, `SimpleGraph.signUnitsEquiv`, `SimpleGraph.SignedOn.toSignedGraph`, `SimpleGraph.SignedOn.toSignedGraph_sign_of_mem`.
- `SimpleGraph.SignedOn.signedAdjMatrix`, `SimpleGraph.SignedOn.toSimpleSignedGraph_adjMatrix`, `SimpleGraph.SignedOn.switch`, `SimpleGraph.SignedOn.toSimpleSignedGraph_switch`, `SimpleGraph.vertexSwitch`, `SimpleGraph.SignedOn.switchList`, `SimpleGraph.switchingDiagMatrix`, `SimpleGraph.SignedOn.signedAdjMatrix_switch`, `SimpleGraph.SignedOn.isSwitchingEquiv_iff_exists_matrix_conj`.
- `SimpleGraph.SignedOn.IsSwitchingEquiv`, `SimpleGraph.SignedOn.isSwitchingEquiv_iff_exists_switchList`, `SimpleGraph.SignedOn.isSwitchingEquiv_iff_simple`, `SimpleGraph.switchingSetoid`, `SimpleGraph.SwitchingClass`, `SimpleGraph.card_signedOn`, `SimpleGraph.SignedOn.switch_eq_switch_iff_of_connected`, `SimpleGraph.card_switchingClass_of_connected`, `SimpleGraph.card_switchingClass`, `SimpleGraph.SignedOn.negEdgeSet_symmDiff_switch`, `SimpleGraph.SignedOn.isSwitchingEquiv_iff_isEdgeCut`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Cameron & Seidel 1973](https://doi.org/10.1016/1385-7258(73)90014-0), *Quadratic forms over GF(2)*; [Stanley 1985](https://doi.org/10.1016/0095-8956(85)90078-4), *Reconstruction from vertex-switching*


### Spectral Theory, Switching Invariants, and Spectral Symmetry of Signed Simple Graphs

`PaperLib.Combinatorics.SignedGraph.Spectrum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Spectrum.lean) · 50 public theorems · 2 definitions · 707 lines

This module develops the real adjacency spectral theory, switching-isomorphism invariants, negation identities, parity characterizations of spectral symmetry, bipartite sign-symmetry, and disjoint-sum spectra of finite signed simple graphs `SimpleGraph.SignedGraph V`, following the classical framework of Harary (1954), Zaslavsky (1982), and Brouwer–Haemers (2012).

**Main declarations**

- **Real spectral splitting & eigenvalues**: `SimpleGraph.SignedGraph.splits_charpoly`, `SimpleGraph.SignedGraph.spectrumMultiset_eq_eigenvalues₀`, `SimpleGraph.SignedGraph.charpoly_eq_prod_spectrumMultiset`, `SimpleGraph.SignedGraph.card_spectrumMultiset`.
- **Cospectrality characterizations**: `SimpleGraph.SignedGraph.AreCospectral.refl`, `SimpleGraph.SignedGraph.AreCospectral.symm`, `SimpleGraph.SignedGraph.AreCospectral.trans`, `SimpleGraph.SignedGraph.AreCospectral.card_eq`, `SimpleGraph.SignedGraph.areCospectral_iff_charpoly_eq`, `SimpleGraph.SignedGraph.areCospectral_iff_charpolyRing_int`, `SimpleGraph.SignedGraph.areCospectral_toAllPos_iff`.
- **Switching invariance, induced restriction & negative-triangle degrees**: `SimpleGraph.SignedGraph.SignedIso.charpolyRing_eq`, `SimpleGraph.SignedGraph.SignedIso.charpoly_eq`, `SimpleGraph.SignedGraph.SignedIso.areCospectral`, `SimpleGraph.SignedGraph.IsSignedIso.charpoly_eq`, `SimpleGraph.SignedGraph.IsSignedIso.areCospectral`, `SimpleGraph.SignedGraph.charpolyRing_switchBy`, `SimpleGraph.SignedGraph.charpoly_switchBy`, `SimpleGraph.SignedGraph.IsSwitchingEquiv.charpoly_eq`, `SimpleGraph.SignedGraph.IsSwitchingEquiv.areCospectral`, `SimpleGraph.SignedGraph.IsSwitchingIso.charpoly_eq`, `SimpleGraph.SignedGraph.IsSwitchingIso.areCospectral`, `SimpleGraph.SignedGraph.IsSwitchingIso.spectrumMultiset_eq`, `SimpleGraph.SignedGraph.IsSwitchingIso.hasSymmetricSpectrum_iff`, `SimpleGraph.SignedGraph.SignedIso.induce`, `SimpleGraph.SignedGraph.IsSwitchingIso.exists_iso_and_induce`, `SimpleGraph.SignedGraph.negTriangleDegree`, `SimpleGraph.SignedGraph.SignedIso.negTriangleDegree_eq`, `SimpleGraph.SignedGraph.negTriangleDegree_switchBy`, `SimpleGraph.SignedGraph.IsSwitchingEquiv.negTriangleDegree_eq`, `SimpleGraph.SignedGraph.IsSwitchingIso.exists_equiv_negTriangleDegree_eq`.
- **Negation, polynomial parity, sign-symmetry, bipartiteness & disjoint sums**: `SimpleGraph.SignedGraph.charpoly_neg`, `SimpleGraph.SignedGraph.spectrumMultiset_neg`, `SimpleGraph.SignedGraph.hasSymmetricSpectrum_iff_areCospectral_neg`, `SimpleGraph.SignedGraph.hasSymmetricSpectrum_iff_charpoly_comp_neg`, `SimpleGraph.SignedGraph.hasSymmetricSpectrum_iff_coeff_eq_zero`, `SimpleGraph.SignedGraph.IsSignSymmetric.hasSymmetricSpectrum`, `SimpleGraph.SignedGraph.isSwitchingEquiv_neg_of_isBipartite`, `SimpleGraph.SignedGraph.isSignSymmetric_of_isBipartite`, `SimpleGraph.SignedGraph.hasSymmetricSpectrum_of_isBipartite`, `SimpleGraph.SignedGraph.hasSymmetricSpectrum_toAllPos_iff_isBipartite`, `SimpleGraph.SignedGraph.charpoly_sum`, `SimpleGraph.SignedGraph.spectrumMultiset_sum`, `SimpleGraph.SignedGraph.hasSymmetricSpectrum_toAllPos_cycleGraph_four`, `SimpleGraph.SignedGraph.not_hasSymmetricSpectrum_toAllPos_top_fin_three`.

**Sources**: [Cvetković, Rowlinson & Simić 2009](https://doi.org/10.1017/cbo9780511801518), *An Introduction to the Theory of Graph Spectra*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Belardo, Cioabă, Koolen & Wang 2019](https://doi.org/10.26493/2590-9770.1286.d7b), *Open problems in the spectral theory of signed graphs*; [Hou, Li & Pan 2003](https://doi.org/10.1080/0308108031000053611), *On the Laplacian Eigenvalues of Signed Graphs*; [Germina, Hameed K & Zaslavsky 2011](https://doi.org/10.1016/j.laa.2010.10.026), *On products and line graphs of signed graphs, their eigenvalues and energy*


### Switching Equivalence, Walk Signs, Harary's Balance Theorem, and Digon Graphs

`PaperLib.Combinatorics.SignedGraph.Switching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/Switching.lean) · 123 public theorems · 29 definitions · 1,157 lines

This module equips `Graph.Sign` with its multiplicative `CommGroup` (`ℤ/2ℤ`) and `InvolutiveNeg` structure, defines `SignedGraph.allPos`, `SignedGraph.allNeg`, `SignedGraph.neg`, `SignedGraph.IsSignedSubgraph`, `SignedGraph.Hom`, and `SignedGraph.Iso`, develops vertex-subset switching (`SignedGraph.switch`, `SignedGraph.SwitchingEquiv`), walk signs (`SignedGraph.walkSign`), and balance (`SignedGraph.IsBalancedCircle`, `SignedGraph.IsBalanced`), proves **Harary's balance theorem** on arbitrary multigraphs without finiteness assumptions, and constructs the signed digon graph (`SignedGraph.digonGraph`).

**Main declarations**

- `Graph.Sign.mul`, `Graph.Sign.instCommGroup`, `Graph.Sign.instInvolutiveNeg`, `Graph.Sign.one_eq_pos`, `Graph.Sign.inv_eq_self`, `Graph.Sign.mul_self_eq_pos`, `Graph.Sign.neg_pos`, `Graph.Sign.neg_neg`, `Graph.Sign.neg_eq_neg_mul`, `Graph.Sign.mul_neg`, `Graph.Sign.neg_mul`: algebraic `ℤ/2ℤ` and sign-flip API on `Graph.Sign`.
- `SignedGraph.allPos`, `SignedGraph.allNeg`, `SignedGraph.neg`, `SignedGraph.IsSignedSubgraph`, `SignedGraph.Hom`, `SignedGraph.Iso`: signed constructions, subgraphs, and morphisms.
- `SignedGraph.switch`, `Graph.edgeCut_singleton_eq_incidenceSet`, `SignedGraph.sign_switch_singleton_of_loopless`, `SignedGraph.SwitchingEquiv`: switching and switching equivalence.
- `SignedGraph.walkSign`, `SignedGraph.IsBalancedCircle`, `SignedGraph.IsBalanced`, `SignedGraph.isBalanced_switch_iff`, `SignedGraph.isBalanced_iff_switchingEquiv_allPos`, `SignedGraph.isBalanced_iff_exists_bipartition`, `SignedGraph.IsBalanced.isClusterable`: walk signs, balance, and Harary's theorem.
- `SignedGraph.digonGraph`, `SignedGraph.homDigonGraph`, `SignedGraph.digonGraphSwitchIso`, `SignedGraph.digonGraphIsoOfGraphIso`: signed digon graph and invariance results.
- `SignedGraph.isBalanced_balancedTriangle`, `SignedGraph.not_isBalanced_weaklyNegTriangle`, `SignedGraph.allNegTriangle`, `SignedGraph.not_isBalanced_allNegTriangle`, `SignedGraph.isClusterable_allNegTriangle`: concrete witnesses on `K₃`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Harary 1953](https://doi.org/10.1307/mmj/1028989917), *On the notion of balance of a signed graph.*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Cameron & Seidel 1973](https://doi.org/10.1016/1385-7258(73)90014-0), *Quadratic forms over GF(2)*


### Signed Graph Isomorphisms, Automorphisms, and Switching-Class Orbits

`PaperLib.Combinatorics.SignedGraph.SwitchingAction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/SwitchingAction.lean) · 51 public theorems · 16 definitions · 802 lines

This module develops signed graph isomorphisms and switching-isomorphism equivalence relations on `SimpleGraph.SignedOn` (bridging to `SimpleGraph.SignedGraph.IsSignedIso` and `SimpleGraph.SignedGraph.IsSwitchingIso`), signed automorphism groups, the left action of `Aut(Γ)` on signed graphs and switching classes `Ω_s(Γ)`, signed vertex degrees, and the minimum negative-edge invariant `μ[Γ, σ]`:

1. **Signed graph isomorphisms, automorphism action on `S(Γ)`, and switching isomorphisms**: `SimpleGraph.SignedOn.IsIso`, `SimpleGraph.SignedOn.isIso_iff_isSignedIso`, `SimpleGraph.SignedOn.instSMulIso`, `SimpleGraph.SignedOn.instMulActionIso`, `SimpleGraph.SignedOn.switch_smul_comp_symm`, `SimpleGraph.SignedOn.isIso_iff_exists_smul`, `SimpleGraph.SignedOn.negGraphSmulIso`, `SimpleGraph.SignedOn.posGraphSmulIso`, `SimpleGraph.SignedOn.IsSwitchingIso`, `SimpleGraph.SignedOn.isSwitchingIso_iff_isSwitchingIso`, `SimpleGraph.switchingIsoSetoid`, `SimpleGraph.SwitchingIsoClass`, and `SimpleGraph.switchingIsoCount`.
2. **Automorphism subgroups and Zaslavsky's intersection identities**: `SimpleGraph.permAutSubgroup`, `SimpleGraph.permAutSubgroupMulEquiv`, `SimpleGraph.SignedOn.autSubgroup`, `SimpleGraph.SignedOn.autPermSubgroup`, `SimpleGraph.SignedOn.autPermSubgroupMulEquiv`, `SimpleGraph.SignedOn.autPermSubgroup_eq_inf_posGraph`, `SimpleGraph.SignedOn.inf_posGraph_autPermSubgroup_eq_inf_negGraph`, and `SimpleGraph.SignedOn.inf_negGraph_autPermSubgroup_eq_posGraph_inf_negGraph`.
3. **Action of `Aut(Γ)` on `Ω_s(Γ)` and orbit characterization**: `SimpleGraph.instSMulIsoSwitchingClass`, `SimpleGraph.instMulActionIsoSwitchingClass`, `SimpleGraph.isSwitchingIso_iff_orbitRel`, `SimpleGraph.switchingIsoClassEquivOrbitQuotient`, and `SimpleGraph.switchingIsoCount_eq_card_orbitQuotient`.
4. **Signed degrees, minimum negative edges, and `K_3` witnesses**: `SimpleGraph.SignedOn.posDegree`, `SimpleGraph.SignedOn.negDegree`, `SimpleGraph.SignedOn.posDegree_add_negDegree`, `SimpleGraph.minNegEdges`, `SimpleGraph.exists_minNegEdges`, `SimpleGraph.minNegEdges_smul`, `SimpleGraph.card_switchingClass_completeGraph_fin_three`, and `SimpleGraph.switchingIsoCount_completeGraph_fin_three`.

**Main declarations**

- `SimpleGraph.SignedOn.IsIso`, `SimpleGraph.SignedOn.isIso_iff_isSignedIso`, `SimpleGraph.SignedOn.isIso_symm`, `SimpleGraph.SignedOn.isIso_trans`, `SimpleGraph.SignedOn.IsSwitchingIso`, `SimpleGraph.SignedOn.isSwitchingIso_symm`, `SimpleGraph.SignedOn.isSwitchingIso_trans`, `SimpleGraph.SignedOn.isSwitchingIso_iff_isSwitchingIso`, `SimpleGraph.switchingIsoSetoid`, `SimpleGraph.SwitchingIsoClass`, `SimpleGraph.switchingIsoCount`.
- `SimpleGraph.SignedOn.instSMulIso`, `SimpleGraph.SignedOn.instMulActionIso`, `SimpleGraph.SignedOn.switch_smul_comp_symm`, `SimpleGraph.SignedOn.isSwitchingEquiv_smul`, `SimpleGraph.SignedOn.isIso_iff_exists_smul`, `SimpleGraph.SignedOn.negGraphSmulIso`, `SimpleGraph.SignedOn.posGraphSmulIso`.
- `SimpleGraph.permAutSubgroup`, `SimpleGraph.permAutSubgroupMulEquiv`, `SimpleGraph.SignedOn.autSubgroup`, `SimpleGraph.SignedOn.autPermSubgroup`, `SimpleGraph.SignedOn.autPermSubgroupMulEquiv`, `SimpleGraph.SignedOn.autPermSubgroup_eq_inf_posGraph`, `SimpleGraph.SignedOn.inf_posGraph_autPermSubgroup_eq_inf_negGraph`, `SimpleGraph.SignedOn.inf_negGraph_autPermSubgroup_eq_posGraph_inf_negGraph`.
- `SimpleGraph.instSMulIsoSwitchingClass`, `SimpleGraph.instMulActionIsoSwitchingClass`, `SimpleGraph.isSwitchingIso_iff_orbitRel`, `SimpleGraph.switchingIsoClassEquivOrbitQuotient`, `SimpleGraph.switchingIsoCount_eq_card_orbitQuotient`.
- `SimpleGraph.SignedOn.posDegree`, `SimpleGraph.SignedOn.negDegree`, `SimpleGraph.SignedOn.posDegree_eq_degree`, `SimpleGraph.SignedOn.negDegree_eq_degree`, `SimpleGraph.SignedOn.posDegree_add_negDegree`, `SimpleGraph.minNegEdges`, `SimpleGraph.minNegEdges_le`, `SimpleGraph.exists_minNegEdges`, `SimpleGraph.minNegEdges_smul`, `SimpleGraph.card_switchingClass_completeGraph_fin_three`, `SimpleGraph.switchingIsoCount_completeGraph_fin_three`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Zaslavsky 1982](https://doi.org/10.1016/0166-218x(82)90033-6), *Signed graphs*; [Cameron & Seidel 1973](https://doi.org/10.1016/1385-7258(73)90014-0), *Quadratic forms over GF(2)*; [Stanley 1985](https://doi.org/10.1016/0095-8956(85)90078-4), *Reconstruction from vertex-switching*


### Tight Cycles, Attainment, and Rationality of Signed Circular Chromatic Number

`PaperLib.Combinatorics.SignedGraph.TightCycle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/SignedGraph/TightCycle.lean) · 6 public theorems · 6 definitions · 1,396 lines

This module establishes compactness attainment of the circular chromatic number `circChromaticNum` on finite-vertex loopless signed multigraphs (and underlying multigraphs and simple graphs), introduces tight arcs and tight cycles with respect to a circular `r`-coloring, proves the tight-cycle characterization `χ_c(Σ) = r` for `2 < r` via topological potential perturbation on an acyclic tight-arc digraph, deduces rationality `χ_c(Σ) ∈ ℚ`, and determines the exact circular chromatic numbers of signed forests, all-positive odd cycles, unbalanced even cycles, and unbalanced odd cycles.

**Main declarations**

- **Compactness attainment**: `SignedGraph.exists_isCircularColoring_circChromaticNum`, `SignedGraph.hasCircularColoring_circChromaticNum`, `Graph.exists_isCircularColoring_circChromaticNum`, `Graph.hasCircularColoring_circChromaticNum`, `SimpleGraph.exists_isCircularColoring_circChromaticNum`, `SimpleGraph.hasCircularColoring_circChromaticNum`.
- **Tight arcs and tight cycles**: `SignedGraph.IsTightArc`, `SignedGraph.isTightArc_def`, `SignedGraph.IsTightWalk`, `SignedGraph.isTightWalk_nil`, `SignedGraph.isTightWalk_cons`, `SignedGraph.isTightWalk_append`, `SignedGraph.IsTightWalk.sub_eq_coe`, `SignedGraph.IsTightCycle`, `SignedGraph.isTightCycle_def`, `SignedGraph.HasTightCycle`, `SignedGraph.hasTightCycle_def`, `SignedGraph.HasTightCycle.exists_ne_nil_isTightWalk`, `SignedGraph.hasTightCycle_of_exists_ne_nil_isTightWalk`, `SignedGraph.not_hasTightCycle_of_isForest`.
- **Tight-cycle characterization for `2 < r` and rationality**: `SignedGraph.circChromaticNum_lt_of_not_hasTightCycle`, `SignedGraph.circChromaticNum_eq_iff_forall_hasTightCycle`, `SignedGraph.exists_ratCast_eq_circChromaticNum`.
- **Exact circular chromatic numbers of signed cycles and signed forests**: `Graph.hasCircularColoring_two_of_isForest`, `Graph.circChromaticNum_of_isForest`, `SignedGraph.circChromaticNum_of_isForest`, `SignedGraph.circChromaticNum_allPos_cycleGraph_odd`, `SignedGraph.circChromaticNum_unbalanced_cycleGraph_even`, `SignedGraph.circChromaticNum_unbalanced_cycleGraph_odd`.

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Matoušek 2002](https://doi.org/10.1007/978-1-4613-0039-7), *Lectures on Discrete Geometry*; [Zhu 2001](https://doi.org/10.1016/s0012-365x(00)00217-x), *Circular chromatic number*; [Kang & Steffen 2017](https://doi.org/10.1002/jgt.22147), *Circular coloring of signed graphs*; [Naserasr, Rollová & Sopena 2014](https://doi.org/10.1002/jgt.21817), *Homomorphisms of Signed Graphs*


