# Distance Regular

Area `PaperLib.Combinatorics.DistanceRegular` of DeepMind's PaperLib: 9 modules, 385 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Defs` | 70 | Distance Spheres, Distance-Regular Graphs, and Antipodal Graphs |
| `EdgeRegular` | 113 | Edge-Regular Graphs, Regular Cliques, and Clique Spreads |
| `EigenspaceEmbedding` | 80 | Spherical Eigenspace Embeddings and Shifted Integral Gram Lattices of Strongly Regular Graphs |
| `LocallyLinear` | 17 | Locally Linear 4-Regular Graphs and the Krausz Triangle Graph |
| `LocallyLinearClassification` | 13 | Classification of Locally Linear 4-Regular Graphs of Orders 9 and 12 |
| `LocallyPentagonal` | 8 | Locally Pentagonal Graphs and Characterization of the Icosahedron |
| `RegularCliqueBound` | 9 | Regular Clique Order Lower Bound in Non-Strongly-Regular Edge-Regular Graphs |
| `SquareGrid` | 28 | Square Grid Graphs, Strong Regularity, and Regular Clique Spreads |
| `TaylorGraph` | 47 | Taylor Graphs, Parity of Common Neighbors, and Concrete Realizations |

### Distance Spheres, Distance-Regular Graphs, and Antipodal Graphs

`PaperLib.Combinatorics.DistanceRegular.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/Defs.lean) · 70 public theorems · 9 definitions · 804 lines

Foundational definitions, isomorphism-invariance and projection APIs, diameter-$3$ antipodal structural lemmas, and concrete `[Nontrivial]` witnesses for distance spheres, distance-regular graphs, and $a$-antipodal graphs of diameter $d$ on Mathlib's `SimpleGraph`.

**Main declarations**

- `SimpleGraph.distSphereFinset`, `SimpleGraph.IsDistanceRegularGraph`, `SimpleGraph.IsDistanceRegularOfDiam`: distance spheres, distance-regularity via constant intersection numbers `p_{i,j}^d`, and regularity / common-neighbor constancy.
- `SimpleGraph.antipodalRelAt`, `SimpleGraph.antipodalFibre`, `SimpleGraph.antipodalFibreClasses`, `SimpleGraph.canonicalAntipodalFibreMap`, `SimpleGraph.IsAntipodalWith`: antipodal relation `x = y ∨ G.edist x y = d`, fibre classes, canonical quotient projection, and $a$-antipodality of diameter $d > 0$.
- `SimpleGraph.IsAntipodalWith.card_neighborFinset_inter_antipodalFibre_eq_one`, `SimpleGraph.IsAntipodalWith.card_eq_mul_add_one_of_isRegularOfDegree`, `SimpleGraph.IsAntipodalWith.card_distSphereFinset_two_eq`: structural and counting identities for diameter-$3$ antipodal distance-regular graphs.
- Concrete `[Nontrivial]` positive and negative witnesses on `⊤ : SimpleGraph Bool`, `⊤ : SimpleGraph (Fin 3)`, `cycleGraph 6`, and `pathGraph 3`.

**Literature-linked results**

- *theorem, close match* — Isomorphism invariance, intersection-number identities, diameter-3 antipodal structural lemmas, and concrete nontrivial witnesses. (70 declarations; Van Dam, Koolen & Tanaka 2016; Godsil & Hensel 1992; Fiol 1997)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Van Dam, Koolen & Tanaka 2016](https://doi.org/10.37236/4925), *Distance-Regular Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6_12), *Distance-Regular Graphs*; [Biggs 1974](https://doi.org/10.1017/cbo9780511608704), *Algebraic Graph Theory*; [Godsil & Hensel 1992](https://doi.org/10.1016/0095-8956(92)90019-t), *Distance regular covers of the complete graph*; [Fiol 1997](https://doi.org/10.37236/1315), *An Eigenvalue Characterization of Antipodal Distance-Regular Graphs*


### Edge-Regular Graphs, Regular Cliques, and Clique Spreads

`PaperLib.Combinatorics.DistanceRegular.EdgeRegular` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/EdgeRegular.lean) · 113 public theorems · 8 definitions · 893 lines

Finite edge-regular graphs, `SimpleGraph.IsSRGWith` bridges, $e$-regular cliques, clique spreads, regular-clique double counting, and nontrivial separation witnesses on `SimpleGraph V`.

**Main declarations**

- `SimpleGraph.card_neighborFinset_inter_eq_card_commonNeighbors`: common-neighbor finset bridge.
- `SimpleGraph.IsEdgeRegularWith`, `SimpleGraph.IsEdgeRegular`, `SimpleGraph.IsStronglyRegular`: edge-regularity, strong regularity, `IsSRGWith` bridges, non-completeness, and `Iso` laws.
- `SimpleGraph.IsERegularClique`, `SimpleGraph.IsRegularCliqueWith`, `SimpleGraph.IsRegularClique`, `SimpleGraph.IsCliqueSpread`, `SimpleGraph.IsRegularCliqueSpreadWith`: $e$-regular cliques, clique spreads, and `Iso` laws.
- `SimpleGraph.IsRegularCliqueWith` double-counting and $e = 1$ identities (`card_edgesBetween_compl_eq`, `sub_two_le_edge_common`, `sub_one_mul_edge_common_eq`, `verts_eq_of_eq_one`, `edge_common_eq_of_eq_one_of_ne_top`).
- Concrete nontrivial witnesses on `Fin 3`, `Fin 4`, and `Fin 6`.

**Literature-linked results**

- *theorem, close match* — Common-neighbor finset bridges, double-counting parameter identities for regular cliques and clique spreads, isomorphism invariance, and separation witnesses. (113 declarations; Van Dam, Koolen & Tanaka 2016; Brouwer & Haemers 2011; Brouwer & Haemers 2011)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Brouwer & Van Maldeghem 2022](https://doi.org/10.1017/9781009057226), *Strongly Regular Graphs*; [Van Dam, Koolen & Tanaka 2016](https://doi.org/10.37236/4925), *Distance-Regular Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6_12), *Distance-Regular Graphs*


### Spherical Eigenspace Embeddings and Shifted Integral Gram Lattices of Strongly Regular Graphs

`PaperLib.Combinatorics.DistanceRegular.EigenspaceEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/EigenspaceEmbedding.lean) · 80 public theorems · 4 definitions · 1,157 lines

Flags: 3 formalization caveats

Bose–Mesner quadratic algebra, primitivity and connectedness criteria, closed-form orthogonal spectral projectors, normalized spherical eigenspace embeddings, induced subgraph Gram matrices, and shifted integral Gram lattices of strongly regular graphs.

**Main declarations**

- `SimpleGraph.IsSRGWith.adjMatrix_sq_eq`, `SimpleGraph.IsSRGWith.adjMatrix_mul_ones`, `SimpleGraph.IsSRGWith.ones_mul_adjMatrix`, `SimpleGraph.IsSRGWith.ones_mul_ones`: Bose–Mesner algebra identities.
- `SimpleGraph.IsSRGWith.connected_of_pos`, `SimpleGraph.IsSRGWith.connected_compl_of_pos`: primitivity and connectedness criteria for a strongly regular graph and its complement.
- `SimpleGraph.IsSRGWith.spectralProj_eq`, `SimpleGraph.IsSRGWith.spectralProj_diag`, `SimpleGraph.IsSRGWith.finrank_adjEuclideanEigenspace_eq`: closed-form spectral projector and eigenspace multiplicity formula.
- `SimpleGraph.srgSphericalVec`, `SimpleGraph.IsSRGWith.inner_srgSphericalVec`, `SimpleGraph.IsSRGWith.inner_srgSphericalVec_eq_ratio`, `SimpleGraph.gram_srgSphericalVec_comp_embedding`, `SimpleGraph.finrank_orthogonal_span_srgSphericalVec_of_posDef`: normalized spherical embedding and induced subgraph Gram matrix theory.
- `SimpleGraph.srgShiftedGramInt`, `SimpleGraph.srgIntegralVec`, `SimpleGraph.srgIntegralCentroid`, `SimpleGraph.IsSRGWith.inner_srgIntegralVec`, `SimpleGraph.IsSRGWith.sum_sq_srgShiftedGramInt_mulVec`, `SimpleGraph.even_srgShiftedQuadForm_sub_sum`, `SimpleGraph.IsSRGWith.sum_mul_sub_one_srgShiftedGramInt_mulVec_eq`: shifted integral Gram lattice, moment identities, parity congruence, and integrality gap.

**Literature-linked results**

- *theorem, exact match* — Bose-Mesner quadratic identities, primitivity and connectedness criteria, orthogonal projector formulas, induced subgraph Gram matrices, and integrality of shifted Gram lattices. (80 declarations; Bose & Mesner 1959; Delsarte, Goethals & Seidel 1977; Brouwer & Haemers 2011)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Brouwer & Van Maldeghem 2022](https://doi.org/10.1017/9781009057226), *Strongly Regular Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Bose & Mesner 1959](https://doi.org/10.1214/aoms/1177706356), *On Linear Associative Algebras Corresponding to Association Schemes of Partially Balanced Designs*; [Delsarte, Goethals & Seidel 1977](https://doi.org/10.1007/bf03187604), *Spherical codes and designs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Locally Linear 4-Regular Graphs and the Krausz Triangle Graph

`PaperLib.Combinatorics.DistanceRegular.LocallyLinear` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/LocallyLinear.lean) · 17 public theorems · 4 definitions · 711 lines

This module develops structural properties of finite locally linear simple graphs and finite locally linear `4`-regular simple graphs (in particular `(v, 4, 1)`-edge-regular graphs):

1. **Locally linear neighborhood and clique decomposition**: every `(v, k, 1)`-edge-regular graph is `SimpleGraph.LocallyLinear` (`locallyLinear_iff_card_commonNeighbors_eq_one`, `IsEdgeRegularWith.locallyLinear`), every edge lies in a unique `3`-clique (`existsUnique_mem_cliqueFinset_three_of_adj`), distinct `3`-cliques share at most one vertex (`card_inter_le_one_of_mem_cliqueFinset_three`), and open neighborhoods induce `1`-regular subgraphs (`isRegularOfDegree_induce_neighborSet_one`).
2. **Structure at degree `4` and lower bound `v ≥ 9`**: when `G` is `4`-regular and locally linear, every open neighborhood induces `K₂ ⊕g K₂` (`nonempty_induce_neighborSet_iso_top_sum_top`), every vertex lies in `2` edge-disjoint triangles (`card_cliqueFinset_three_filter_mem_eq_two`), `3 * (G.cliqueFinset 3).card = 2 * Fintype.card V` (`three_mul_card_cliqueFinset_three_eq`), `3 ∣ v` (`three_dvd_card_of_isEdgeRegularWith_four_one`), and `9 ≤ v` (`nine_le_card_of_isEdgeRegularWith_four_one`).
3. **Krausz triangle intersection graph**: `SimpleGraph.krauszTriangleGraph G` on the `3`-cliques of `G` is `3`-regular (`isRegularOfDegree_krauszTriangleGraph`), triangle-free (`cliqueFree_three_krauszTriangleGraph`), satisfies `3 * |V(K)| = 2 * |V(G)|` (`three_mul_card_krauszTriangleGraph_eq`), and yields `Nonempty (G ≃g G.krauszTriangleGraph.lineGraph)` (`nonempty_iso_lineGraph_krauszTriangleGraph`).

**Main declarations**

- `SimpleGraph.locallyLinear_iff_card_commonNeighbors_eq_one`, `SimpleGraph.IsEdgeRegularWith.locallyLinear`, `SimpleGraph.existsUnique_mem_cliqueFinset_three_of_adj`, `SimpleGraph.card_inter_le_one_of_mem_cliqueFinset_three`
- `SimpleGraph.isRegularOfDegree_induce_neighborSet_one`, `SimpleGraph.nonempty_induce_neighborSet_iso_top_sum_top`, `SimpleGraph.IsEdgeRegularWith.nonempty_induce_neighborSet_iso_top_sum_top`, `SimpleGraph.card_cliqueFinset_three_filter_mem_eq_two`, `SimpleGraph.three_mul_card_cliqueFinset_three_eq`, `SimpleGraph.three_dvd_card_of_isEdgeRegularWith_four_one`, `SimpleGraph.nine_le_card_of_isEdgeRegularWith_four_one`
- `SimpleGraph.krauszTriangleGraph`, `SimpleGraph.krauszTriangleGraph_def`, `SimpleGraph.krauszTriangleGraph_adj`, `SimpleGraph.instDecidableRelKrauszTriangleGraphAdj`, `SimpleGraph.three_mul_card_krauszTriangleGraph_eq`, `SimpleGraph.isRegularOfDegree_krauszTriangleGraph`, `SimpleGraph.cliqueFree_three_krauszTriangleGraph`, `SimpleGraph.nonempty_iso_lineGraph_krauszTriangleGraph`

**Literature-linked results**

- *theorem, close match* — Unique-triangle edge decomposition of (v, k, 1)-edge-regular graphs, line-graph isomorphism via the Krausz triangle graph, and order divisibility bounds for locally linear 4-regular graphs. (17 declarations; Beineke 1970; Whitney 1932; Van Dam, Koolen & Tanaka 2016)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Beineke & Bagga 2021](https://doi.org/10.1007/978-3-030-81386-4), *Line Graphs and Line Digraphs*; [Cvetkovic, Rowlinson & Simic 2004](https://doi.org/10.1017/cbo9780511751752), *Spectral Generalizations of Line Graphs*; [Beineke 1970](https://doi.org/10.1016/s0021-9800(70)80019-9), *Characterizations of derived graphs*; [Whitney 1932](https://doi.org/10.2307/2371086), *Congruent Graphs and the Connectivity of Graphs*; [Van Dam, Koolen & Tanaka 2016](https://doi.org/10.37236/4925), *Distance-Regular Graphs*


### Classification of Locally Linear 4-Regular Graphs of Orders 9 and 12

`PaperLib.Combinatorics.DistanceRegular.LocallyLinearClassification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/LocallyLinearClassification.lean) · 13 public theorems · 1 definitions · 829 lines

This module establishes the exact isomorphism classifications of `(v, 4, 1)`-edge-regular (equivalently, finite locally linear `4`-regular) simple graphs at orders `9` and `12`:

1. **Order `9` uniqueness**: `(⊤ : SimpleGraph (Fin 3)) □ (⊤ : SimpleGraph (Fin 3))` is connected, has diameter `2`, and is `(9, 4, 1)`-edge-regular; conversely, every `(9, 4, 1)`-edge-regular simple graph is isomorphic to `(⊤ : SimpleGraph (Fin 3)) □ (⊤ : SimpleGraph (Fin 3))` (`nonempty_iso_top_boxProd_top_of_isEdgeRegularWith_nine_four_one`, `isEdgeRegularWith_nine_four_one_iff`).
2. **Order `12` line-graph realizations**: the line graph of any `8`-vertex `3`-regular triangle-free simple graph is `(12, 4, 1)`-edge-regular (`isEdgeRegularWith_lineGraph_of_cubic_cliqueFree`); in particular, `(hypercubeGraph 3).lineGraph` and `(mobiusLadderGraph 4).lineGraph` are connected, non-isomorphic, and `(12, 4, 1)`-edge-regular.
3. **Order `12` classification**: every `(12, 4, 1)`-edge-regular simple graph is isomorphic either to the cuboctahedral graph `(hypercubeGraph 3).lineGraph` or to `(mobiusLadderGraph 4).lineGraph` (`nonempty_iso_lineGraph_twelve_four_one`, `isEdgeRegularWith_twelve_four_one_iff`).

**Main declarations**

- `SimpleGraph.isEdgeRegularWith_top_boxProd_top_fin_three`, `SimpleGraph.connected_top_boxProd_top_fin_three`, `SimpleGraph.diam_top_boxProd_top_fin_three`, `SimpleGraph.nonempty_iso_top_boxProd_top_of_isEdgeRegularWith_nine_four_one`, `SimpleGraph.isEdgeRegularWith_nine_four_one_iff`
- `SimpleGraph.isEdgeRegularWith_lineGraph_of_cubic_cliqueFree`, `SimpleGraph.isEdgeRegularWith_lineGraph_hypercubeGraph_three`, `SimpleGraph.instDecidableRelLineGraphMobiusLadderGraphAdj`, `SimpleGraph.isEdgeRegularWith_lineGraph_mobiusLadderGraph_four`, `SimpleGraph.connected_lineGraph_hypercubeGraph_three`, `SimpleGraph.connected_lineGraph_mobiusLadderGraph_four`, `SimpleGraph.not_nonempty_iso_lineGraph_hypercubeGraph_three_mobiusLadderGraph_four`
- `SimpleGraph.nonempty_iso_lineGraph_twelve_four_one`, `SimpleGraph.isEdgeRegularWith_twelve_four_one_iff`

**Literature-linked results**

- *theorem, exact match* — Exact isomorphism classifications of finite (v, 4, 1)-edge-regular (locally linear 4-regular) simple graphs of orders 9 and 12. (13 declarations; Shrikhande 1959; Whitney 1932; Beineke 1970)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Beineke & Bagga 2021](https://doi.org/10.1007/978-3-030-81386-4), *Line Graphs and Line Digraphs*; [Shrikhande 1959](https://doi.org/10.1214/aoms/1177706207), *The Uniqueness of the L₂ Association Scheme*; [Whitney 1932](https://doi.org/10.2307/2371086), *Congruent Graphs and the Connectivity of Graphs*; [Beineke 1970](https://doi.org/10.1016/s0021-9800(70)80019-9), *Characterizations of derived graphs*


### Locally Pentagonal Graphs and Characterization of the Icosahedron

`PaperLib.Combinatorics.DistanceRegular.LocallyPentagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/LocallyPentagonal.lean) · 8 public theorems · 4 definitions · 963 lines

This module formalizes Brouwer, Cohen, and Neumaier's local-to-global characterization of the regular icosahedral graph (*Distance-Regular Graphs*, Springer, 1989, Proposition 1.1.4): every finite connected `5`-regular simple graph in which every adjacent pair of vertices has exactly `2` common neighbors is locally pentagonal (every open neighborhood induces `SimpleGraph.cycleGraph 5`) and is isomorphic to `SimpleGraph.icosahedronGraph`.

**Main declarations**

- `SimpleGraph.nonempty_iso_cycleGraph_five_of_isRegularOfDegree_two`
- `SimpleGraph.nonempty_induce_neighborSet_iso_cycleGraph_five`
- `SimpleGraph.IsEdgeRegularWith.nonempty_induce_neighborSet_iso_cycleGraph_five`
- `SimpleGraph.nonempty_iso_icosahedronGraph_of_connected_of_isRegularOfDegree_five`
- `SimpleGraph.card_eq_twelve_of_connected_of_isRegularOfDegree_five`
- `SimpleGraph.nonempty_iso_icosahedronGraph_of_isEdgeRegularWith`
- `SimpleGraph.nonempty_iso_icosahedronGraph_iff`
- `SimpleGraph.nonempty_iso_icosahedronGraph_iff_isEdgeRegularWith`

**Literature-linked results**

- *theorem, exact match* — Proof of Brouwer, Cohen, and Neumaier's characterization of the regular icosahedral graph as the unique finite connected locally pentagonal 5-regular graph. (8 declarations; Hall 1980; Van Dam, Koolen & Tanaka 2016; Brouwer & Haemers 2011)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*; [Hall 1980](https://doi.org/10.1002/jgt.3190040206), *Locally petersen graphs*; [Van Dam, Koolen & Tanaka 2016](https://doi.org/10.37236/4925), *Distance-Regular Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6_12), *Distance-Regular Graphs*


### Regular Clique Order Lower Bound in Non-Strongly-Regular Edge-Regular Graphs

`PaperLib.Combinatorics.DistanceRegular.RegularCliqueBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/RegularCliqueBound.lean) · 9 public theorems · 1 definitions · 846 lines

Lower bound `4 ≤ c` on the order `c` of any regular clique in an edge-regular graph that is not strongly regular, proved by eliminating `(c, e) ∈ {(1, 1), (2, 1), (2, 2), (3, 1), (3, 2), (3, 3)}` via edge-counting and strong-regularity characterization theorems, together with sharpness witnesses for `(c, e) = (2, 1)` and `(c, e) = (3, 2)`.

**Main declarations**

- `SimpleGraph.IsRegularCliqueWith.lt_card_of_ne_top`: `e < c` whenever `G ≠ ⊤`.
- `SimpleGraph.IsRegularCliqueWith.isSRGWith_of_card_eq_two`: a `(2, 1)`-regular clique in a non-complete edge-regular graph forces `G.IsSRGWith v k l k` (`K_{k, k}`).
- `SimpleGraph.IsRegularCliqueWith.isSRGWith_of_card_eq_three_of_nexus_eq_two`: a `(3, 2)`-regular clique in a non-complete edge-regular graph forces `G.IsSRGWith v k l k` (`K_{l, l, l}`).
- `SimpleGraph.IsRegularCliqueWith.even_deg_of_card_eq_three_of_nexus_eq_one`: a `(3, 1)`-regular clique in a non-complete edge-regular graph forces the degree `k` to be even.
- `SimpleGraph.IsRegularCliqueWith.isSRGWith_of_card_eq_three_of_nexus_eq_one`: a `(3, 1)`-regular clique in a non-complete edge-regular graph forces `G.IsSRGWith v k l (k / 2)`.
- `SimpleGraph.IsRegularCliqueWith.four_le_of_not_isStronglyRegular`: `4 ≤ c` for any regular clique of order `c` in a non-strongly-regular edge-regular graph.
- `SimpleGraph.IsRegularClique.four_le_card_of_not_isStronglyRegular`: parameter-free `4 ≤ C.card`.
- `SimpleGraph.exists_isRegularCliqueWith_two_one_and_isSRGWith`, `SimpleGraph.exists_isRegularCliqueWith_three_two_and_isSRGWith`: sharpness witnesses on `cycleGraph 4` and `K_{2, 2, 2}`.

**Literature-linked results**

- *theorem, close match* — Proof that every regular clique in a non-strongly-regular edge-regular graph has order at least 4, with sharpness witnesses for small strongly regular parameters. (9 declarations; Van Dam, Koolen & Tanaka 2016; Brouwer & Haemers 2011; Godsil & Royle 2001)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Brouwer & Van Maldeghem 2022](https://doi.org/10.1017/9781009057226), *Strongly Regular Graphs*; [Van Dam, Koolen & Tanaka 2016](https://doi.org/10.37236/4925), *Distance-Regular Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Godsil & Royle 2001](https://doi.org/10.1007/978-1-4613-0163-9), *Algebraic Graph Theory*


### Square Grid Graphs, Strong Regularity, and Regular Clique Spreads

`PaperLib.Combinatorics.DistanceRegular.SquareGrid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/SquareGrid.lean) · 28 public theorems · 6 definitions · 383 lines

Square grid graphs `(⊤ : SimpleGraph α) □ (⊤ : SimpleGraph α)`, their regularity, edge-regularity, strong regularity (`IsSRGWith`), canonical row and column `(Fintype.card α, 1)`-regular cliques and clique spreads, and concrete `[Nontrivial]` witnesses on `Fin 2` and `Fin 3`.

**Main declarations**

- `SimpleGraph.squareGridGraph`, `SimpleGraph.instDecidableRelSquareGridGraphAdj`, `SimpleGraph.squareGridGraph_def`, `SimpleGraph.squareGridGraph_adj`: definition, canonical decidable adjacency, and adjacency characterization of the square grid graph on `α × α`.
- `SimpleGraph.isRegularOfDegree_squareGridGraph`, `SimpleGraph.isEdgeRegularWith_squareGridGraph`, `SimpleGraph.isSRGWith_squareGridGraph`, `SimpleGraph.isSRGWith_squareGridGraph_of_card_eq_one`, `SimpleGraph.isStronglyRegular_squareGridGraph`: regularity, edge-regularity, and strong regularity of `squareGridGraph α`.
- `SimpleGraph.squareGridRowClique`, `SimpleGraph.squareGridColClique`, `SimpleGraph.squareGridRowSpread`, `SimpleGraph.squareGridColSpread`: canonical row and column cliques and clique spreads on `α × α`.
- `SimpleGraph.isRegularCliqueWith_squareGridRowClique`, `SimpleGraph.isRegularCliqueWith_squareGridColClique`, `SimpleGraph.isRegularCliqueSpreadWith_squareGridRowSpread`, `SimpleGraph.isRegularCliqueSpreadWith_squareGridColSpread`: regularity and spread theorems for row and column cliques.
- Concrete `[Nontrivial]` witnesses on `Fin 2` and `Fin 3` (`isSRGWith_squareGridGraph_fin_two`, `isSRGWith_squareGridGraph_fin_three`, `isRegularCliqueSpreadWith_squareGridRowSpread_fin_three`, `squareGridGraph_ne_top`, `squareGridGraph_fin_two_ne_top`).

**Literature-linked results**

- *theorem, exact match* — Regularity, edge-regularity, strong-regularity parameters, canonical (|α|, 1)-regular clique spreads, and concrete witnesses for square grid graphs. (28 declarations; Shrikhande 1959; Van Dam, Koolen & Tanaka 2016; Brouwer & Haemers 2011)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Brouwer & Van Maldeghem 2022](https://doi.org/10.1017/9781009057226), *Strongly Regular Graphs*; [Hammack, Imrich & Klavžar 2011](https://doi.org/10.1201/b10959), *Handbook of Product Graphs*; [Shrikhande 1959](https://doi.org/10.1214/aoms/1177706207), *The Uniqueness of the L₂ Association Scheme*; [Van Dam, Koolen & Tanaka 2016](https://doi.org/10.37236/4925), *Distance-Regular Graphs*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*


### Taylor Graphs, Parity of Common Neighbors, and Concrete Realizations

`PaperLib.Combinatorics.DistanceRegular.TaylorGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/DistanceRegular/TaylorGraph.lean) · 47 public theorems · 15 definitions · 703 lines

Theory of Taylor graphs ($2$-antipodal distance-regular graphs of diameter $3$), their canonical antipodal involution automorphism, Brouwer--Cohen--Neumaier Theorem 1.5.3 on the parity of adjacent common-neighbor counts $\lambda$, bridges to edge-regularity and non-strong-regularity, and concrete realizations on the $3$-cube $Q_3$ (`SimpleGraph.hypercubeGraph 3`) and regular icosahedron (`SimpleGraph.icosahedronGraph`).

**Main declarations**

- `SimpleGraph.IsDistanceRegularGraph.exists_isEdgeRegularWith`, `SimpleGraph.IsDistanceRegularGraph.isEdgeRegular`, `SimpleGraph.IsDistanceRegularOfDiam.isEdgeRegular`, `SimpleGraph.IsAntipodalWith.not_isSRGWith`, `SimpleGraph.IsAntipodalWith.not_isStronglyRegular`: bridges to edge-regular and strongly regular graphs.
- `SimpleGraph.IsTaylorGraph`, `SimpleGraph.isTaylorGraph_def`, `SimpleGraph.isTaylorGraph_iff`, `SimpleGraph.Iso.isTaylorGraph_iff`, `SimpleGraph.IsTaylorGraph.card_verts_eq`, `SimpleGraph.IsTaylorGraph.existsUnique_edist_eq_three`, `SimpleGraph.IsTaylorGraph.antipode`, `SimpleGraph.IsTaylorGraph.antipodeIso`: Taylor-graph predicate, API, and antipodal automorphism.
- `SimpleGraph.IsTaylorGraph.add_card_commonNeighbors_eq_of_edist_eq_two`, `SimpleGraph.IsTaylorGraph.even_of_isEdgeRegularWith`, `SimpleGraph.IsTaylorGraph.two_dvd_add_two_of_isEdgeRegularWith`: Brouwer--Cohen--Neumaier Theorem 1.5.3 (`Even l` and `2 ∣ l + 2`).
- `hypercubeGraph 3` and `icosahedronGraph` realizations, `SimpleGraph.icosahedronAntipode`, `SimpleGraph.icosahedronGraph_antipodalRel_iff`, `SimpleGraph.instDecidableRelAntipodalRelIcosahedronGraph`, `SimpleGraph.not_isTaylorGraph_top_bool`, `SimpleGraph.exists_isTaylorGraph`, `SimpleGraph.exists_not_isTaylorGraph`: concrete realizations and `[Nontrivial]` witnesses.

**Literature-linked results**

- *theorem, exact match* — Parity theorem for the common-neighbor parameter λ of Taylor graphs, edge-regularity and non-strong-regularity bridges, and concrete realizations on Q₃ and the icosahedron. (47 declarations; Taylor 1977; Seidel 1991; Godsil & Hensel 1992)

**Sources**: [Brouwer, Cohen & Neumaier 1989](https://doi.org/10.1007/978-3-642-74341-2), *Distance-Regular Graphs*; [Brouwer & Van Maldeghem 2022](https://doi.org/10.1017/9781009057226), *Strongly Regular Graphs*; [Taylor 1977](https://doi.org/10.1112/plms/s3-35.2.257), *Regular 2-Graphs*; [Seidel 1991](https://doi.org/10.1016/b978-0-12-189420-7.50018-9), *A Survey of Two-Graphs*; [Godsil & Hensel 1992](https://doi.org/10.1016/0095-8956(92)90019-t), *Distance regular covers of the complete graph*


