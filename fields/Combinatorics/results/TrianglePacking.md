# Triangle Packing

Area `PaperLib.Combinatorics.TrianglePacking` of DeepMind's PaperLib: 8 modules, 436 public theorems, 46 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 70 | Triangle Packing, Vertex Clique Counts, and Non-Augmentable Matchings |
| `CliqueDecomposition` | 46 | Edge-Disjoint Clique Decompositions, Turán Bounds, and Non-Augmentable Matchings |
| `Fractional` | 98 | Fractional Triangle Packing, Covering, and LP Duality |
| `HallMatching` | 27 | Hall Non-Edge Matchings Between Disjoint Cliques |
| `Hitting` | 54 | Triangle Hitting Sets, Tuza's Conjecture, and the Nordhaus--Stewart--Bollobás Bound |
| `Multipartite` | 49 | Complete Multipartite Graphs and Edge--Triangle Polynomial Identities |
| `Transversal` | 41 | Triangle Transversals and Packing--Covering Duality |
| `ZykovSymmetrization` | 51 | Zykov Twin-Class Symmetrization and Clique-Linear Objectives |

### Triangle Packing, Vertex Clique Counts, and Non-Augmentable Matchings

`PaperLib.Combinatorics.TrianglePacking.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TrianglePacking/Basic.lean) · 70 public theorems · 7 definitions · 964 lines

Foundational triangle counting, edge-disjoint triangle packing, modular pigeonhole packing bounds, and triangle-free matching inequalities on canonical `Mathlib` carriers (`SimpleGraph`, `SimpleGraph.cliqueFinset`, `SimpleGraph.EdgeDisjointTriangles`, `SimpleGraph.Subgraph.IsMatching`).

**Main declarations**

- `SimpleGraph.triangleCount` (`_bot`, `_mono`, `_map`, `_congr`) and `SimpleGraph.vertexCliqueCount` (`SimpleGraph.vertexCliqueCount_three_eq_card_edgeFinset_induce`, `SimpleGraph.sum_vertexCliqueCount_eq_mul_card_cliqueFinset`).
- `SimpleGraph.IsEdgeDisjointTriangleFamily` (bridging to `SimpleGraph.EdgeDisjointTriangles` via `SimpleGraph.isEdgeDisjointTriangleFamily_cliqueFinset_iff`), `SimpleGraph.edgeDisjointTriangleFamilies`, and `SimpleGraph.maxEdgeDisjointTriangles` (`t_e(G)`).
- `SimpleGraph.exists_isEdgeDisjointTriangleFamily_filter_sum_mod_eq` and `SimpleGraph.triangleCount_le_mul_maxEdgeDisjointTriangles_of_color`.
- `SimpleGraph.degree_add_degree_le_card_of_cliqueFree_three`, `SimpleGraph.card_edgeFinset_le_card_sub_one_add_induce_sdiff_of_cliqueFree_three`, `SimpleGraph.unmatchedVertices`, `SimpleGraph.IsNonAugmentableMatching`, and `SimpleGraph.Subgraph.IsMatching.card_unmatchedVertices_add_two_mul_card_edgeFinset`.

**Literature-linked results**

- *theorem, close match* — Proves edge-packing bounds, modular coloring triangle bounds, and matching identities in triangle-free graphs. (70 declarations; Tuza 1990; Haxell 1999; Krivelevich 1995; Hassin & Rubinstein 2005)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Tuza 1990](https://doi.org/10.1007/bf01787705), *A conjecture on triangles of graphs*; [Tuza 1990](https://doi.org/10.1016/0012-365x(90)90354-k), *Covering all cliques of a graph*; [Erdős, Goodman & Pósa 1966](https://doi.org/10.4153/cjm-1966-014-3), *The Representation of a Graph by Set Intersections*; [Haxell 1999](https://doi.org/10.1016/s0012-365x(98)00183-6), *Packing and covering triangles in graphs*; [Krivelevich 1995](https://doi.org/10.1016/0012-365x(93)00228-w), *On a conjecture of Tuza about packing and covering of triangles*; [Hassin & Rubinstein 2005](https://doi.org/10.1016/j.dam.2005.11.003), *An approximation algorithm for maximum triangle packing*


### Edge-Disjoint Clique Decompositions, Turán Bounds, and Non-Augmentable Matchings

`PaperLib.Combinatorics.TrianglePacking.CliqueDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TrianglePacking/CliqueDecomposition.lean) · 46 public theorems · 6 definitions · 942 lines

This module develops edge-disjoint clique decompositions of simple graphs, the Győri--Kostochka--Chung weight `p(G)` and Erdős--Győri weight `p*(G)`, their exact duality with the triangle packing number `t_e(G)` on `K₄`-free graphs, colorability-to-clique-freeness bounds, the Mantel and `K₄`-free Turán edge inequalities, and the inductive edge bound along non-augmentable matchings in triangle-free graphs.

**Main declarations**

- **Edge-disjoint clique decompositions**: `SimpleGraph.IsEdgeDisjointCliqueDecomp`, `SimpleGraph.instDecidableIsEdgeDisjointCliqueDecomp`, `SimpleGraph.isEdgeDisjointCliqueDecomp_def`, `SimpleGraph.isEdgeDisjointCliqueDecomp_iff_mem_edgeFinset`, `SimpleGraph.isEdgeDisjointCliqueDecomp_bot_iff`, `SimpleGraph.IsEdgeDisjointCliqueDecomp.isClique`, `SimpleGraph.IsEdgeDisjointCliqueDecomp.two_le_card`, `SimpleGraph.IsEdgeDisjointCliqueDecomp.card_inter_le_one`, `SimpleGraph.IsEdgeDisjointCliqueDecomp.unique_mem_of_adj`, `SimpleGraph.IsEdgeDisjointCliqueDecomp.card_edgeFinset_eq_sum_choose_two`, `SimpleGraph.singleEdgeCliqueDecomp`, `SimpleGraph.isEdgeDisjointCliqueDecomp_singleEdgeCliqueDecomp`, `SimpleGraph.card_singleEdgeCliqueDecomp`, `SimpleGraph.sum_card_singleEdgeCliqueDecomp`, `SimpleGraph.sum_card_sub_one_singleEdgeCliqueDecomp`.
- **Decomposition weights `p(G)` and `p*(G)`**: `SimpleGraph.edgeDisjointCliqueDecomps`, `SimpleGraph.mem_edgeDisjointCliqueDecomps_iff`, `SimpleGraph.edgeDisjointCliqueDecomps_nonempty`, `SimpleGraph.cliqueDecompWeightP`, `SimpleGraph.cliqueDecompWeightP_def`, `SimpleGraph.cliqueDecompWeightP_le_sum`, `SimpleGraph.exists_cliqueDecompWeightP_eq`, `SimpleGraph.cliqueDecompWeightPStar`, `SimpleGraph.cliqueDecompWeightPStar_def`, `SimpleGraph.cliqueDecompWeightPStar_le_sum`, `SimpleGraph.exists_cliqueDecompWeightPStar_eq`, `SimpleGraph.cliqueDecompWeightP_bot`, `SimpleGraph.cliqueDecompWeightPStar_bot`, `SimpleGraph.cliqueDecompWeightPStar_le_card_edgeFinset`, `SimpleGraph.cliqueDecompWeightP_le_two_mul_card_edgeFinset`, `SimpleGraph.cliqueDecompWeightPStar_le_cliqueDecompWeightP`.
- **`K₄`-free duality**: `SimpleGraph.extendTriangleFamily`, `SimpleGraph.isEdgeDisjointCliqueDecomp_extendTriangleFamily`, `SimpleGraph.IsEdgeDisjointCliqueDecomp.isEdgeDisjointTriangleFamily_filter_three`, `SimpleGraph.IsEdgeDisjointCliqueDecomp.card_filter_three_le_maxEdgeDisjointTriangles`, `SimpleGraph.cliqueDecompWeightPStar_add_maxEdgeDisjointTriangles_of_cliqueFree_four`, `SimpleGraph.cliqueDecompWeightPStar_eq_of_cliqueFree_four`, `SimpleGraph.cliqueDecompWeightP_add_three_mul_maxEdgeDisjointTriangles_of_cliqueFree_four`, `SimpleGraph.cliqueDecompWeightP_eq_of_cliqueFree_four`, `SimpleGraph.cliqueDecompWeightPStar_le_turanNumber_two_iff_card_edgeFinset_le`, `SimpleGraph.cliqueDecompWeightPStar_le_turanNumber_two_iff_le_maxEdgeDisjointTriangles`.
- **Turán, Mantel, and non-augmentable matching bounds**: `SimpleGraph.four_mul_card_edgeFinset_le_sq_of_cliqueFree_three`, `SimpleGraph.three_mul_card_edgeFinset_le_sq_of_cliqueFree_four`, `SimpleGraph.card_edgeFinset_sub_div_four_le_div_twelve_of_cliqueFree_four`, `SimpleGraph.IsNonAugmentableMatching.card_edgeFinset_le_of_cliqueFree_three`, `SimpleGraph.IsNonAugmentableMatching.card_edgeFinset_le_mul_sub_of_cliqueFree_three`.
- **Non-vacuity and sharpness witnesses**: `SimpleGraph.cliqueDecomp_top_fin_three_witness`, `SimpleGraph.not_isEdgeDisjointCliqueDecomp_top_fin_three_empty_witness`, `SimpleGraph.cliqueDecomp_turanGraph_four_two_witness`, `SimpleGraph.cliqueDecomp_top_fin_four_sharpness_witness`.

**Literature-linked results**

- *theorem, close match* — Proves K4-free clique-decomposition duality with triangle packing, Mantel/Turan edge inequalities, and inductive non-augmentable matching bounds. (46 declarations; Erdős, Goodman & Pósa 1966; Chung 1981; Tuza 1990; Bollobás 1976)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Lovász 1993](https://doi.org/10.1016/c2009-0-09109-0), *Combinatorial Problems and Exercises*; [Erdős, Goodman & Pósa 1966](https://doi.org/10.4153/cjm-1966-014-3), *The Representation of a Graph by Set Intersections*; [Chung 1981](https://doi.org/10.1137/0602001), *On the Decomposition of Graphs*; [Tuza 1990](https://doi.org/10.1016/0012-365x(90)90354-k), *Covering all cliques of a graph*; [Bollobás 1976](https://doi.org/10.1017/s0305004100052063), *On complete subgraphs of different orders*


### Fractional Triangle Packing, Covering, and LP Duality

`PaperLib.Combinatorics.TrianglePacking.Fractional` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TrianglePacking/Fractional.lean) · 98 public theorems · 14 definitions · 1,414 lines

Flags: 3 formalization caveats

Weighted fractional and integral triangle packings and triangle covers on finite simple graphs, together with unconditional strong LP duality (`ν*_w(G) = τ*_w(G)`), integral-to-fractional sandwich inequalities for both integer-weighted and real-weighted covers, unweighted bridges to `SimpleGraph.maxEdgeDisjointTriangles` (`τ(G) ≤ 3 ν(G)`), and the `K₄` fractional gap witness.

**Main declarations**

- **Weights and totals**: `SimpleGraph.totalEdgeWeight_one`, `SimpleGraph.triPackingTotal`, `SimpleGraph.triCoverWeight`.
- **Fractional and integral packing/covering predicates**: `SimpleGraph.IsFracTriPacking`, `SimpleGraph.IsIntTriPacking`, `SimpleGraph.IsFracTriCover`, `SimpleGraph.IsIntTriCover`, together with `_def`/`_iff`/projection/monotonicity/coercion APIs.
- **Optimal packing and covering numbers**: `SimpleGraph.weightedTriPackingNum` (`ν_w(G)`), `SimpleGraph.weightedTriCoverNum` (`τ_w(G)`), `SimpleGraph.weightedRealTriCoverNum` (real-weighted `τ_w(G)`), `SimpleGraph.fracTriPackingNum` (`ν*_w(G)`), `SimpleGraph.fracTriCoverNum` (`τ*_w(G)`), and attainment theorems.
- **LP duality and integral bounds**: `SimpleGraph.triPackingTotal_le_triCoverWeight`, `SimpleGraph.exists_optimal_isFracTriPacking`, `SimpleGraph.exists_optimal_isFracTriCover`, `SimpleGraph.fracTriPackingNum_eq_fracTriCoverNum`, `SimpleGraph.weightedTriPackingNum_le_fracTriPackingNum`, `SimpleGraph.fracTriCoverNum_le_weightedRealTriCoverNum`, `SimpleGraph.weightedTriCoverNum_cast_eq_weightedRealTriCoverNum`, `SimpleGraph.fracTriCoverNum_le_weightedTriCoverNum`, `SimpleGraph.weightedTriPackingNum_le_weightedTriCoverNum`.
- **Unweighted bridges and `K₄` gap witnesses**: `SimpleGraph.maxEdgeDisjointTriangles_eq_weightedTriPackingNum_one`, `SimpleGraph.weightedTriCoverNum_one_le_three_mul_maxEdgeDisjointTriangles`, `SimpleGraph.top_fin_four_fractional_gap_witness`, `SimpleGraph.top_fin_four_negative_witnesses`.

**Literature-linked results**

- *theorem, close match* — Proves strong LP duality nu*_w(G) = tau*_w(G), integral-fractional sandwich inequalities, tau(G) &lt;= 3 nu(G), and the K4 gap witness. (98 declarations; Haxell & Rödl 2001; Krivelevich 1995; Tuza 1990; Caprara & Rizzi 2002)

**Sources**: [Grötschel, Lovász & Schrijver 1993](https://doi.org/10.1007/978-3-642-78240-4), *Geometric Algorithms and Combinatorial Optimization*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Haxell & Rödl 2001](https://doi.org/10.1007/s004930170003), *Integer and Fractional Packings in Dense Graphs*; [Krivelevich 1995](https://doi.org/10.1016/0012-365x(93)00228-w), *On a conjecture of Tuza about packing and covering of triangles*; [Tuza 1990](https://doi.org/10.1007/bf01787705), *A conjecture on triangles of graphs*; [Caprara & Rizzi 2002](https://doi.org/10.1016/s0020-0190(02)00274-0), *Packing triangles in bounded degree graphs*


### Hall Non-Edge Matchings Between Disjoint Cliques

`PaperLib.Combinatorics.TrianglePacking.HallMatching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TrianglePacking/HallMatching.lean) · 27 public theorems · 1 definitions · 614 lines

Given two disjoint cliques `A` and `B` in a simple graph `G` such that `G` (or `G` induced on `A ∪ B`) is `K_{B.card + 1}`-free, Hall's marriage theorem applied to the bipartite complement yields an injective map from `A` into `B` along non-edges of `G`. Equivalently, `Gᶜ` contains a matching between `A` and `B` covering `A`.

**Main declarations**

- `SimpleGraph.card_lt_of_isClique_of_cliqueFreeOn`, `SimpleGraph.card_lt_of_isClique_of_cliqueFree`: clique cardinality bounds from `CliqueFreeOn` and `CliqueFree`.
- `SimpleGraph.exists_injective_not_adj_of_isClique_of_cliqueFreeOn`, `SimpleGraph.exists_injective_not_adj_of_isClique`: subtype injection `A → B` along non-edges.
- `SimpleGraph.exists_injOn_not_adj_of_isClique_of_cliqueFreeOn`, `SimpleGraph.exists_injOn_not_adj_of_isClique`: `Set.InjOn` map `V → V` sending `A` into `B` along non-edges.
- `SimpleGraph.exists_isMatching_compl_of_isClique_of_cliqueFreeOn`, `SimpleGraph.exists_isMatching_compl_of_isClique`: `Subgraph Gᶜ` matching covering `A` inside `A ∪ B`.
- `SimpleGraph.card_bipartiteEdges_add_le_mul_of_isClique_of_cliqueFreeOn`, `SimpleGraph.card_bipartiteEdges_add_le_mul_of_isClique`, `SimpleGraph.card_bipartiteEdges_le_mul_sub_one_of_isClique_of_cliqueFreeOn`, `SimpleGraph.card_bipartiteEdges_le_mul_sub_one_of_isClique`, `SimpleGraph.card_bipartiteEdges_add_min_le_mul_of_isClique_of_cliqueFreeOn`, `SimpleGraph.card_bipartiteEdges_add_min_le_mul_of_isClique`: ordered bipartite edge upper bounds between disjoint cliques.
- `SimpleGraph.card_sym2_bipartiteEdges_eq`, `SimpleGraph.card_sym2Edges_add_le_mul_of_isClique_of_cliqueFreeOn`, `SimpleGraph.card_sym2Edges_add_le_mul_of_isClique`, `SimpleGraph.card_sym2Edges_le_mul_sub_one_of_isClique`, `SimpleGraph.card_sym2Edges_add_min_le_mul_of_isClique`: unordered `Sym2` bipartite edge bounds in `G.edgeFinset`.
- `SimpleGraph.cycleGraph_four_cliqueFree_three`, `SimpleGraph.cycleGraph_four_nonEdge_matching_and_tight_edges`, `SimpleGraph.not_cliqueFree_completeGraph_four_three`, `SimpleGraph.not_exists_injOn_not_adj_completeGraph_four`, `SimpleGraph.not_exists_isMatching_compl_completeGraph_four`, `SimpleGraph.card_bipartiteEdges_completeGraph_four`, `SimpleGraph.star_four_not_exists_injOn_not_adj`, `SimpleGraph.not_exists_isMatching_compl_completeGraph_two`: non-vacuity and sharpness witnesses on `Fin 4` and `Fin 2`.

**Literature-linked results**

- *theorem, close match* — Applies Hall's marriage theorem to bipartite complements between disjoint cliques to bound inter-clique edges. (27 declarations; Hall 1935; Bollobás 1976; Bollobás, Erdős & Szemerédi 1975)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Hall 1935](https://doi.org/10.1112/jlms/s1-10.37.26), *On Representatives of Subsets*; [Bollobás 1976](https://doi.org/10.1017/s0305004100052063), *On complete subgraphs of different orders*; [Bollobás, Erdős & Szemerédi 1975](https://doi.org/10.1016/0012-365x(75)90011-4), *On complete subgraphs of r-chromatic graphs*


### Triangle Hitting Sets, Tuza's Conjecture, and the Nordhaus--Stewart--Bollobás Bound

`PaperLib.Combinatorics.TrianglePacking.Hitting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TrianglePacking/Hitting.lean) · 54 public theorems · 6 definitions · 1,117 lines

Flags: states conjecture(s)

This module develops minimum triangle hitting sets (`τ₃(G)`), packing--hitting duality bounds against `maxEdgeDisjointTriangles` (`t_e(G)`), the canonical statement of **Tuza's conjecture** together with its unconditional proof on graphs of order at most `4`, the complete-multipartite Zykov maximization theorem for arbitrary clique-linear objectives, and the universal **Nordhaus--Stewart--Bollobás triangle lower bound** on canonical `Mathlib` `SimpleGraph` carriers.

**Main declarations**

- **Triangle hitting sets and `minTriangleHitting`**: `SimpleGraph.IsTriangleHitting` (`isTriangleHitting_def`, `isTriangleHitting_iff`, `IsTriangleHitting.subset_edgeSet`, `IsTriangleHitting.cliqueFree_deleteEdges`, `isTriangleHitting_edgeSet`, `isTriangleHitting_empty_iff`, `isTriangleHitting_coe_iff`), `SimpleGraph.triangleHittingFinsets` (`triangleHittingFinsets_def`, `mem_triangleHittingFinsets_iff`, `triangleHittingFinsets_nonempty`), `SimpleGraph.minTriangleHitting` (`minTriangleHitting_def`, `IsTriangleHitting.minTriangleHitting_le_card`, `minTriangleHitting_le_card_inter_edgeFinset_of_cliqueFree_deleteEdges`, `minTriangleHitting_le_card_of_cliqueFree_deleteEdges`, `exists_isTriangleHitting_card_eq_minTriangleHitting`, `minTriangleHitting_bot`, `minTriangleHitting_eq_zero_iff`, `minTriangleHitting_pos_iff`, `minTriangleHitting_mono`, `minTriangleHitting_map`, `minTriangleHitting_congr`).
- **Packing--hitting duality inequalities**: `SimpleGraph.maxEdgeDisjointTriangles_le_minTriangleHitting`, `SimpleGraph.minTriangleHitting_le_three_mul_maxEdgeDisjointTriangles`, `SimpleGraph.minTriangleHitting_eq_maxEdgeDisjointTriangles_of_edgeDisjointTriangles`, `SimpleGraph.minTriangleHitting_le_card_of_cliqueFree_sdiff`, `SimpleGraph.minTriangleHitting_le_card_sdiff_of_isBipartite`.
- **Tuza's conjecture and small-order theorem**: `SimpleGraph.SatisfiesTuzaBound` (`satisfiesTuzaBound_def`, `satisfiesTuzaBound_iff`, `Iso.satisfiesTuzaBound_iff`), `SimpleGraph.TuzaConjecture` (`tuzaConjecture_def`, `tuzaConjecture_iff`, `TuzaConjecture.minTriangleHitting_le`), `SimpleGraph.maxEdgeDisjointTriangles_le_one_of_card_le_four`, `SimpleGraph.minTriangleHitting_le_two_of_card_le_four`, `SimpleGraph.satisfiesTuzaBound_of_card_le_four`.
- **Zykov multipartite maximization and Nordhaus--Stewart--Bollobás triangle bound**: `SimpleGraph.isCompleteMultipartite_iff_exists_comap_top`, `SimpleGraph.exists_comap_top_cliqueLinearObjective_le`, `SimpleGraph.exists_isCompleteMultipartite_cliqueLinearObjective_le`, `SimpleGraph.nordhaus_stewart_bollobas_int`, `SimpleGraph.nordhaus_stewart_bollobas_nat`, `SimpleGraph.nordhaus_stewart_bollobas`.
- **Concrete `[Nontrivial]` witnesses and tightness**: `SimpleGraph.minTriangleHitting_top_fin_three`, `SimpleGraph.maxEdgeDisjointTriangles_top_fin_three`, `SimpleGraph.nordhaus_stewart_bollobas_top_fin_three_eq`, `SimpleGraph.minTriangleHitting_top_fin_four`, `SimpleGraph.maxEdgeDisjointTriangles_top_fin_four`, `SimpleGraph.minTriangleHitting_top_fin_four_eq_two_mul`.

**Literature-linked results**

- *conjecture, exact match* — Formalizes Tuza's conjecture asserting tau_3(G) &lt;= 2 * t_e(G) for every finite simple graph G. (1 declaration; Tuza 1990; Haxell 1999; Krivelevich 1995)
- *theorem, close match* — Proves duality bounds t_e &lt;= tau_3 &lt;= 3 t_e, Tuza's bound for |V| &lt;= 4, Zykov multipartite optimality, and the Nordhaus-Stewart-Bollobas bound. (54 declarations; Tuza 1990; Haxell 1999; Nordhaus & Stewart 1963; Bollobás 1976)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Tuza 1990](https://doi.org/10.1007/bf01787705), *A conjecture on triangles of graphs*; [Haxell 1999](https://doi.org/10.1016/s0012-365x(98)00183-6), *Packing and covering triangles in graphs*; [Krivelevich 1995](https://doi.org/10.1016/0012-365x(93)00228-w), *On a conjecture of Tuza about packing and covering of triangles*; [Nordhaus & Stewart 1963](https://doi.org/10.4153/cjm-1963-004-7), *Triangles in an Ordinary Graph*; [Bollobás 1976](https://doi.org/10.1017/s0305004100052063), *On complete subgraphs of different orders*


### Complete Multipartite Graphs and Edge--Triangle Polynomial Identities

`PaperLib.Combinatorics.TrianglePacking.Multipartite` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TrianglePacking/Multipartite.lean) · 49 public theorems · 2 definitions · 980 lines

This module develops vertex-fiber combinatorics, clique/edge/triangle counting formulas, clique bounds and extension properties, and the exact edge--triangle polynomial identity for complete multipartite simple graphs modeled canonically as `SimpleGraph.comap p (⊤ : SimpleGraph ι)` for an arbitrary part assignment `p : V → ι`.

**Main declarations**

- **Pure `Finset` symmetric-sum identities**: `Finset.sum_powersetCard_succ_insert_multipartite`, `Finset.sum_powersetCard_two_eq_sum_lt`, `Finset.sum_powersetCard_three_eq_sum_lt`, `Finset.powersetCard_poly_identity`.
- **Fiber finsets and cardinalities**: `SimpleGraph.fiberFinset`, `SimpleGraph.fiberFinset_def`, `SimpleGraph.mem_fiberFinset_iff`, `SimpleGraph.fiberCard`, `SimpleGraph.fiberCard_def`, `SimpleGraph.fiberCard_pos_iff`, `SimpleGraph.disjoint_fiberFinset`, `SimpleGraph.biUnion_fiberFinset`, `SimpleGraph.sum_fiberCard_eq`, `SimpleGraph.exists_max_fiberCard`.
- **Cliques, edges, triangles, and bounds on `SimpleGraph.comap p ⊤`**: `SimpleGraph.isCompleteMultipartite_comap_top`, `SimpleGraph.neighborFinset_comap_top`, `SimpleGraph.degree_comap_top`, `SimpleGraph.isClique_comap_top_iff`, `SimpleGraph.isNClique_comap_top_iff`, `SimpleGraph.mem_cliqueFinset_comap_top_iff`, `SimpleGraph.comap_top_cliqueFinset_eq`, `SimpleGraph.card_cliqueFinset_comap_top`, `SimpleGraph.card_edgeFinset_eq_card_cliqueFinset_two`, `SimpleGraph.card_edgeFinset_comap_top`, `SimpleGraph.card_edgeFinset_comap_top_eq_sum_lt`, `SimpleGraph.two_mul_card_edgeFinset_add_sum_sq_fiberCard`, `SimpleGraph.two_mul_card_edgeFinset_comap_top`, `SimpleGraph.two_mul_card_edgeFinset_comap_top_int`, `SimpleGraph.card_cliqueFinset_three_comap_top`, `SimpleGraph.card_cliqueFinset_three_comap_top_eq_sum_lt`, `SimpleGraph.IsClique.card_le_card_nonempty_fibers`, `SimpleGraph.exists_isNClique_comap_top_of_subset`, `SimpleGraph.IsNClique.exists_superset_isNClique_of_le`, `SimpleGraph.cliqueFree_comap_top_iff`, `SimpleGraph.cliqueFree_comap_top_of_card_nonempty_fibers_le`, `SimpleGraph.cliqueFree_comap_top_of_card_le`.
- **Complete multipartite edge--triangle polynomial identity**: `SimpleGraph.comap_top_poly_eq`, `SimpleGraph.comap_top_poly_nonpos`, `SimpleGraph.comap_top_poly_le`, `SimpleGraph.comap_top_poly_eq_zero_iff`, `SimpleGraph.comap_top_poly_eq_zero_of_card_le_three`, `SimpleGraph.comap_top_poly_eq_zero_of_card_nonempty_fibers_le_two`, `SimpleGraph.comap_top_poly_eq_zero_of_card_nonempty_fibers_le_three_of_pos`, `SimpleGraph.comap_top_poly_eq_zero_of_card_nonempty_fibers_le_three`, together with concrete `[Nontrivial]` equality and strict-inequality witnesses on `Fin 3` and `Fin 4`.

**Literature-linked results**

- *theorem, close match* — Proves symmetric Finset identities, clique-freeness criteria, and the complete multipartite edge-triangle polynomial identity. (49 declarations; Motzkin & Straus 1965; Bollobás, Erdős & Szemerédi 1975; Bollobás 1976; Nordhaus & Stewart 1963)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Motzkin & Straus 1965](https://doi.org/10.4153/cjm-1965-053-6), *Maxima for Graphs and a New Proof of a Theorem of Turán*; [Bollobás, Erdős & Szemerédi 1975](https://doi.org/10.1016/0012-365x(75)90011-4), *On complete subgraphs of r-chromatic graphs*; [Nordhaus & Stewart 1963](https://doi.org/10.4153/cjm-1963-004-7), *Triangles in an Ordinary Graph*; [Bollobás 1976](https://doi.org/10.1017/s0305004100052063), *On complete subgraphs of different orders*


### Triangle Transversals and Packing--Covering Duality

`PaperLib.Combinatorics.TrianglePacking.Transversal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TrianglePacking/Transversal.lean) · 41 public theorems · 3 definitions · 650 lines

This module develops triangle transversals (edge sets meeting every `3`-clique), the finite triangle transversal finset `SimpleGraph.triangleTransversals`, the minimum triangle transversal number `SimpleGraph.minTriangleTransversal` (`τ_△(G)`), the fundamental packing--transversal duality inequalities `t_e(G) ≤ τ_△(G) ≤ 3 * t_e(G)`, and sharp witnesses on `K₃` and `K₄`.

**Main declarations**

- `SimpleGraph.IsTriangleTransversal`, `SimpleGraph.isTriangleTransversal_def`, `SimpleGraph.isTriangleTransversal_iff`, `SimpleGraph.isTriangleTransversal_iff_exists_sym2`, `SimpleGraph.isTriangleTransversal_iff_cliqueFinset`, `SimpleGraph.isTriangleTransversal_iff_cliqueFree_deleteEdges`, `SimpleGraph.instDecidableIsTriangleTransversal`, `SimpleGraph.isTriangleTransversal_edgeFinset`, `SimpleGraph.isTriangleTransversal_empty_iff_cliqueFree`, `SimpleGraph.IsTriangleTransversal.subset_right`, `SimpleGraph.IsTriangleTransversal.anti_graph`, `SimpleGraph.isTriangleTransversal_map_iff`, `SimpleGraph.isTriangleTransversal_congr`.
- `SimpleGraph.triangleTransversals`, `SimpleGraph.mem_triangleTransversals_iff`, `SimpleGraph.triangleTransversals_nonempty`.
- `SimpleGraph.minTriangleTransversal`, `SimpleGraph.minTriangleTransversal_def`, `SimpleGraph.IsTriangleTransversal.minTriangleTransversal_le`, `SimpleGraph.exists_isTriangleTransversal_card_eq_minTriangleTransversal`, `SimpleGraph.minTriangleTransversal_le_card_edgeFinset`, `SimpleGraph.minTriangleTransversal_bot`, `SimpleGraph.minTriangleTransversal_eq_zero_iff`, `SimpleGraph.minTriangleTransversal_mono`, `SimpleGraph.minTriangleTransversal_map`, `SimpleGraph.minTriangleTransversal_eq_of_iso`.
- `SimpleGraph.maxEdgeDisjointTriangles_le_minTriangleTransversal`, `SimpleGraph.minTriangleTransversal_le_three_mul_maxEdgeDisjointTriangles`.
- Concrete positive and negative witnesses on `Fin 3` (`K₃`) and `Fin 4` (`K₄`).

**Literature-linked results**

- *theorem, close match* — Proves packing-transversal bounds t_e(G) &lt;= tau_triangle(G) &lt;= 3 t_e(G) and sharp K3/K4 witnesses. (41 declarations; Tuza 1990; Haxell 1999; Krivelevich 1995)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Tuza 1990](https://doi.org/10.1007/bf01787705), *A conjecture on triangles of graphs*; [Haxell 1999](https://doi.org/10.1016/s0012-365x(98)00183-6), *Packing and covering triangles in graphs*; [Tuza 1990](https://doi.org/10.1016/0012-365x(90)90354-k), *Covering all cliques of a graph*; [Krivelevich 1995](https://doi.org/10.1016/0012-365x(93)00228-w), *On a conjecture of Tuza about packing and covering of triangles*


### Zykov Twin-Class Symmetrization and Clique-Linear Objectives

`PaperLib.Combinatorics.TrianglePacking.ZykovSymmetrization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/TrianglePacking/ZykovSymmetrization.lean) · 51 public theorems · 7 definitions · 955 lines

This module develops the general neighborhood vertex-clique counting identity, independent twin sets, Zykov twin-class symmetrization (cloning an outside vertex onto an independent twin set), the bridge to Mathlib's `SimpleGraph.replaceVertex`, exact linear shifts of all `k`-clique counts, and monotone improvement for arbitrary clique-linear objectives on canonical `Mathlib` carriers (`SimpleGraph`, `SimpleGraph.cliqueFinset`, `SimpleGraph.IsIndepSet`, `SimpleGraph.CliqueFree`).

**Main declarations**

- **Neighborhood vertex-clique count identity**: `SimpleGraph.vertexCliqueCount_succ_eq_card_cliqueFinset_induce`, `SimpleGraph.vertexCliqueCount_eq_card_cliqueFinset_induce`.
- **Independent twin sets**: `SimpleGraph.IsIndepTwinSet`, `SimpleGraph.isIndepTwinSet_def`, `SimpleGraph.isIndepTwinSet_iff`, `SimpleGraph.IsIndepTwinSet.nonempty`, `SimpleGraph.IsIndepTwinSet.mem`, `SimpleGraph.IsIndepTwinSet.neighborSet_eq`, `SimpleGraph.IsIndepTwinSet.adj_iff`, `SimpleGraph.IsIndepTwinSet.isIndepSet`, `SimpleGraph.IsIndepTwinSet.not_adj`, `SimpleGraph.IsIndepTwinSet.card_inter_isClique_le_one`, `SimpleGraph.IsIndepTwinSet.of_mem`, `SimpleGraph.isIndepTwinSet_singleton`, `SimpleGraph.IsIndepTwinSet.subset`, `SimpleGraph.IsIndepTwinSet.vertexCliqueCount_eq`.
- **Zykov collapse and symmetrization**: `SimpleGraph.zykovCollapse` (`_def`, `_of_mem`, `_of_notMem`, `_eq_self`), `SimpleGraph.zykovSymmetrize` (`_def`, `_adj`), `SimpleGraph.instDecidableRelZykovSymmetrizeAdj`, `SimpleGraph.zykovSymmetrize_singleton_eq_replaceVertex`, `SimpleGraph.zykovSymmetrize_adj_of_notMem`, `SimpleGraph.not_adj_of_mem_zykovSymmetrize`, `SimpleGraph.neighborSet_zykovSymmetrize_of_mem`, `SimpleGraph.CliqueFree.zykovSymmetrize`, `SimpleGraph.card_le_of_isClique_zykovSymmetrize`, `SimpleGraph.isIndepTwinSet_union_zykovSymmetrize`, `SimpleGraph.isIndepTwinSet_zykovSymmetrize_of_disjoint`.
- **Exact linear clique-count shift and clique-linear objectives**: `SimpleGraph.card_cliqueFinset_eq_card_disjoint_add_sum_vertexCliqueCount`, `SimpleGraph.card_cliqueFinset_zykovSymmetrize_sub_eq`, `SimpleGraph.cliqueLinearObjective` (`_def`, `_zero`, `_congr`), `SimpleGraph.vertexCliqueLinearWeight` (`_def`, `_zero`, `_congr`), `SimpleGraph.cliqueLinearObjective_zykovSymmetrize_sub_eq`, `SimpleGraph.le_zykovSymmetrize_cliqueLinearObjective_of_le`, `SimpleGraph.symmetrizeTwinPair` (`_def`, `_of_le`, `_of_lt`, `instDecidableRelSymmetrizeTwinPairAdj`, `cliqueLinearObjective_le_symmetrizeTwinPair`, `CliqueFree.symmetrizeTwinPair`, `card_le_of_isClique_symmetrizeTwinPair`, `symmetrizeTwinPair_adj_of_notMem`, `isIndepTwinSet_union_symmetrizeTwinPair`, `isIndepTwinSet_symmetrizeTwinPair_of_disjoint`).
- **Non-vacuity and sharpness witnesses**: `SimpleGraph.zykovSymmetrize_fin_four_positive_witness`, `SimpleGraph.zykovSymmetrize_fin_four_adj_sharpness_witness`, `SimpleGraph.not_isIndepTwinSet_fin_four_witness`.

**Literature-linked results**

- *theorem, close match* — Proves CliqueFree preservation, exact linear k-clique count shift formulas, and monotone improvement of clique-linear objectives under Zykov symmetrization. (51 declarations; Motzkin & Straus 1965; Bollobás 1976; Bollobás, Erdős & Szemerédi 1975)

**Sources**: [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Motzkin & Straus 1965](https://doi.org/10.4153/cjm-1965-053-6), *Maxima for Graphs and a New Proof of a Theorem of Turán*; [Bollobás 1976](https://doi.org/10.1017/s0305004100052063), *On complete subgraphs of different orders*; [Bollobás, Erdős & Szemerédi 1975](https://doi.org/10.1016/0012-365x(75)90011-4), *On complete subgraphs of r-chromatic graphs*


