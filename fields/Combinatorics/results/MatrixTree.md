# Matrix Tree

Area `PaperLib.Combinatorics.MatrixTree` of DeepMind's PaperLib: 19 modules, 805 public theorems, 224 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Best` | 45 | Root-Independent Spanning Trees on Balanced Digraphs and the BEST Theorem |
| `CayleyBound` | 13 | Cayley's Formula and the Spanning-Tree Upper Bound |
| `ConeGraph` | 70 | Spanning Trees, Symmetric Edge Weights, and Cone-Graph Rooted Forest Decomposition |
| `Directed` | 54 | Directed Multigraphs and In-Arborescences |
| `DirectedBest` | 58 | The BEST Theorem and Determinantal Eulerian Circuit Enumeration |
| `DirectedForest` | 69 | Spanning In-Forests and the Chebotarev–Shamis Directed Matrix-Forest Theorem |
| `DirectedLaplacian` | 30 | Directed Outgoing Laplacians and Tutte's Directed Matrix-Tree Theorem |
| `Eulerian` | 33 | Balanced Directed Multigraphs, Eulerian Tours, and the BEST Bijection |
| `EulerianTour` | 54 | Balanced Directed Multigraphs, Out-Arborescences, and Eulerian Tours |
| `EulerianTrails` | 81 | Directed Eulerian Multigraphs, Subdivision Reduction, and Cyclic Rotation Orbits |
| `ForestCharpoly` | 23 | Spanning k-Component Forests and Weighted Laplacian Characteristic Polynomial |
| `IncidenceFactorization` | 10 | Directed Incidence-Weight Factorization and Out-Arborescence Reachability |
| `Laplacian` | 51 | Weighted Grounded Laplacians, Kirchhoff's Matrix-Tree Theorem, and Single-Cofactor Identity |
| `LaplacianGroupInverse` | 37 | Group Invertibility and Chebotarev–Agaev Forest Representation of Directed Laplacians |
| `Multigraph` | 40 | Multigraph Weighted Laplacians, Kirchhoff's Matrix–Tree Theorem, and Vertex Contraction |
| `OutArborescence` | 60 | Directed Multigraph Out-Arborescences and Column-Zero-Sum Directed Matrix-Tree Theorem |
| `SpectralKirchhoff` | 24 | Spectral Kirchhoff Matrix–Tree Theorem and Cartesian Box-Product Factorization |
| `SubsetRooted` | 8 | Subset-Rooted Directed Matrix-Tree Theorem |
| `TreeGradient` | 45 | Rooted Tree Gradient Equivalences, Measure Preservation, and Tree Integrals |

### Root-Independent Spanning Trees on Balanced Digraphs and the BEST Theorem

`PaperLib.Combinatorics.MatrixTree.Best` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/Best.lean) · 45 public theorems · 21 definitions · 1,451 lines

Develops root-independent arborescence counts (`arborescenceCount`, `spanningTreeCount`) on degree-balanced directed multigraphs (`DirectedMultigraph.IsBalanced`), arc multiplicities (`arcMult`, `arcMultFactorialProd`), canonical multiplicity-specified directed multigraphs (`ofArcMult`), labeled-arc Eulerian tours (`EulerianEdgeTour`), and vertex-sequence multi-arc Eulerian walks (`MultiEulerianWalk`, `multiArcWalkCount`) on finite directed multigraphs permitting both parallel arcs and self-loops, culminating in the fiber-counting identity (`card_eulerianEdgeTour_eq_mul_arcMultFactorialProd`) and the de Bruijn–van Aardenne-Ehrenfest–Smith–Tutte (BEST) Theorem (`IsBalanced.card_eulerianEdgeTour_eq`, `IsBalanced.card_multiEulerianWalk_mul_arcMultFactorialProd_eq`, `IsBalanced.card_multiEulerianWalk_cast_eq`).

**Main declarations**

- `DirectedMultigraph.arborescenceCount`, `DirectedMultigraph.arborescenceCount_cast_int_eq_arborescenceWeightSum`, `DirectedMultigraph.arborescenceCount_cast_eq_arborescenceWeightSum`, `DirectedMultigraph.det_submatrix_outLaplacianMatrix_one_eq_arborescenceCount`, `DirectedMultigraph.IsBalanced.sum_col_outLaplacianMatrix_one`, `DirectedMultigraph.IsBalanced.arborescenceCount_eq`, `DirectedMultigraph.spanningTreeCount`, `DirectedMultigraph.IsBalanced.spanningTreeCount_eq_arborescenceCount`, `DirectedMultigraph.IsBalanced.spanningTreeCount_cast_eq_det_submatrix_outLaplacianMatrix`
- `DirectedMultigraph.arcMult`, `DirectedMultigraph.arcMultFactorialProd`, `DirectedMultigraph.arcMultFactorialProd_pos`, `DirectedMultigraph.ofArcMult`, `DirectedMultigraph.arcMult_ofArcMult`, `DirectedMultigraph.outdeg_ofArcMult`, `DirectedMultigraph.indeg_ofArcMult`, `DirectedMultigraph.card_edge_ofArcMult`, `DirectedMultigraph.arcMultFactorialProd_ofArcMult`, `DirectedMultigraph.outLaplacianMatrix_ofArcMult`
- `DirectedMultigraph.EulerianEdgeTour`, `DirectedMultigraph.MultiEulerianWalk`, `DirectedMultigraph.multiArcWalkCount`, `DirectedMultigraph.multiArcWalkCount_eq_zero_of_sum_eq_zero`, `DirectedMultigraph.multiArcWalkCount_eq_card_of_pos`, `DirectedMultigraph.card_eulerianEdgeTour_eq_mul_arcMultFactorialProd`, `DirectedMultigraph.IsBalanced.card_eulerianEdgeTour_eq`, `DirectedMultigraph.IsBalanced.card_multiEulerianWalk_mul_arcMultFactorialProd_eq`, `DirectedMultigraph.IsBalanced.card_multiEulerianWalk_cast_eq`, and `IsBalanced.arcMultFactorialProd_div_prod_outdeg_factorial_mul_card_multiEulerianWalk`
- Concrete non-vacuity and sharpness witnesses (`witness_bidirected_two_cycle_best`, `witness_double_two_cycle_best`, `witness_two_cycle_self_loop_best`, `witness_double_three_cycle_best`, `witness_unbalanced_root_dependence`, `witness_isolated_vertex_best_sharpness`)

**Sources**: [van Aardenne-Ehrenfest & de Bruijn 2009](https://doi.org/10.1007/978-0-8176-4842-8_12), *Circuits and Trees in Oriented Linear Graphs*; [Smith & Tutte 1941](https://doi.org/10.1080/00029890.1941.11991103), *On Unicursal Paths in a Network of Degree 4*; [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*


### Cayley's Formula and the Spanning-Tree Upper Bound

`PaperLib.Combinatorics.MatrixTree.CayleyBound` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/CayleyBound.lean) · 13 public theorems · 0 definitions · 180 lines

Establishes monotonicity of the unweighted spanning-tree count `SimpleGraph.spanningTreeCount` under subgraph inclusion on finite vertex types, proves Cayley's exact formula `(⊤ : SimpleGraph (Fin k)).spanningTreeCount = k ^ (k - 2)` for `2 ≤ k` (together with the degenerate cases `k = 0` and `k = 1`) via Temperley's rank-one perturbation determinant `SimpleGraph.det_lapMatrix_add_const`, and deduces Cayley's upper bound `G.spanningTreeCount ≤ (Fintype.card V) ^ (Fintype.card V - 2)` for every finite simple graph on at least two vertices.

**Main declarations**

- **Subgraph monotonicity and isomorphism transport**: `SimpleGraph.spanningTreeCount_mono`, `SimpleGraph.spanningTreeCount_le_top`.
- **Cayley's formula on complete graphs**: `SimpleGraph.spanningTreeCount_top_zero`, `SimpleGraph.spanningTreeCount_top_one`, `SimpleGraph.spanningTreeCount_top`, `SimpleGraph.spanningTreeCount_top_eq`, `SimpleGraph.spanningTreeCount_top_card`, `SimpleGraph.spanningTreeCount_le_card_pow`.
- **Concrete witnesses**: `SimpleGraph.spanningTreeCount_top_fin_two`, `SimpleGraph.spanningTreeCount_top_fin_four`, `SimpleGraph.spanningTreeCount_bot_fin_three`, `SimpleGraph.spanningTreeCount_bot_lt_top_fin_three`, `SimpleGraph.spanningTreeCount_le_fin_three`.

**Sources**: [Cayley 2009](https://doi.org/10.1017/cbo9780511703799.010), *A theorem on trees*; [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Spanning Trees, Symmetric Edge Weights, and Cone-Graph Rooted Forest Decomposition

`PaperLib.Combinatorics.MatrixTree.ConeGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/ConeGraph.lean) · 70 public theorems · 18 definitions · 781 lines

Provides the bundled spanning-tree type `SimpleGraph.SpanningTree`, symmetric `Sym2`-indexed edge weights `SimpleGraph.sym2Weight`, `SimpleGraph.someEquivNeNone`, and the rooted spanning-forest decomposition of spanning trees of `SimpleGraph.coneGraph G` (reused from `PaperLib.Combinatorics.EdgeConnectivity.RainbowExtremal`).

**Main declarations**

- `SpanningTree`, `spanningTreeEquivSubtype`, `Connected.nonempty_spanningTree`, `card_edgeFinset_spanningTree`, `someEquivNeNone`
- `sym2Weight`, `sym2Weight_def`, `sym2Weight_mk_of_symm`, `sym2Weight_nonneg`, `sym2Weight_pos`, `sym2Weight_map_of_symm`, `sym2Weight_map_some`
- `coneForest`, `coneForest_adj`, `coneForest_le`, `isAcyclic_coneForest`, `coneRootSet`, `coneRoots`, `coneRoots_nonempty`, `existsUnique_mem_coneRootSet_reachable`, `existsUnique_mem_coneRoots_reachable`, `coneRoot`
- `edgeSet_coneTree_eq_union`, `disjoint_image_coneForest_coneRootSet`, `edgeFinset_coneTree_eq_image_union`, `disjoint_image_coneForest_coneRoots`, `card_coneForest_edgeFinset_add_card_coneRoots`, `prod_edgeFinset_coneTree_eq`
- `extendAtRoot`, `isAcyclic_extendAtRoot`, `isTree_extendAtRoot`, `coneSingleRootEquivSpanningTree`
- `IsForestConnected`, `isForestConnected_iff_exists_walk_notMem_none`, `isForestConnected_iff_same_coneRoot`, `forestConnectedRootTrees`, `disjoint_forestConnectedRootTrees`, `disjoint_forestConnectedRootTrees_swap`, `disjiUnion_forestConnectedRootTrees`, `biUnion_forestConnectedRootTrees`, `forestConnectedRootTrees_eq_empty_of_not_reachable`, `nonempty_forestConnectedRootTrees_iff`, `nonempty_forestConnectedRootTrees_of_connected`
- `coneGraph_mono`, `isTree_coneGraph_bot`, `coneStarSpanningTree`, `topSpanningTreeFinTwo`, `witness_coneGraph_fin_two`

**Sources**: [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Directed Multigraphs and In-Arborescences

`PaperLib.Combinatorics.MatrixTree.Directed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/Directed.lean) · 54 public theorems · 18 definitions · 969 lines

Develops directed multigraphs (`DirectedMultigraph`), loop and degree APIs (`IsLoop`, `IsLoopless`, `outEdges`, `inEdges`, `outdeg`, `indeg`), edge deletion (`deleteEdge`), vertex contraction (`contractVertex`), underlying undirected multigraphs (`toGraph`, `restrictGraph`), directed reachability (`ReachesIn`), and in-arborescences (`IsInArborescence`) together with their characterizations via out-degree counts, reachability, cycle absence, acyclic outgoing edge choices (`IsAcyclicChoice`, `inArborescenceEquivAcyclicChoice`), and `Graph.IsTree`.

**Main declarations**

- `DirectedMultigraph`, `DirectedMultigraph.IsLoop`, `DirectedMultigraph.IsLoopless`, `DirectedMultigraph.outEdges`, `DirectedMultigraph.inEdges`, `DirectedMultigraph.outdeg`, `DirectedMultigraph.indeg`, `DirectedMultigraph.sum_outdeg_eq_card`, `DirectedMultigraph.sum_indeg_eq_card`, `DirectedMultigraph.exists_indeg_le_outdeg`, `DirectedMultigraph.exists_outdeg_le_indeg`, `DirectedMultigraph.exists_indeg_lt_outdeg_of_lt`, `DirectedMultigraph.exists_outdeg_lt_indeg_of_lt`, `DirectedMultigraph.exists_outdeg_pos_and_indeg_le_outdeg`, `DirectedMultigraph.deleteEdge`, `DirectedMultigraph.contractVertex`, `DirectedMultigraph.toGraph`, `DirectedMultigraph.restrictGraph`
- `DirectedMultigraph.ReachesIn`, `DirectedMultigraph.DirectedWalk`, `DirectedMultigraph.reachesIn_iff_nonempty_directedWalk`, `DirectedMultigraph.IsInArborescence`, `DirectedMultigraph.IsAcyclicChoice`, `DirectedMultigraph.isInArborescence_iff_card`, `DirectedMultigraph.IsInArborescence.card_eq_card_sub_one`, `DirectedMultigraph.isInArborescence_iff_card_and_reaches`, `DirectedMultigraph.isInArborescence_iff_no_cycle`, `DirectedMultigraph.inArborescenceEquivAcyclicChoice`, `DirectedMultigraph.isInArborescence_iff_isTree_and_outdeg`, `DirectedMultigraph.isInArborescence_iff_unique_directedWalk`, `DirectedMultigraph.isInArborescence_iff_isTree_and_reaches`, `DirectedMultigraph.exists_indeg_eq_zero_of_isInArborescence`

**Sources**: [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*


### The BEST Theorem and Determinantal Eulerian Circuit Enumeration

`PaperLib.Combinatorics.MatrixTree.DirectedBest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/DirectedBest.lean) · 58 public theorems · 18 definitions · 1,392 lines

Bridges walk-based Eulerian trails and unrooted circuits (`DirectedMultigraph.EulerianTrail`, `DirectedMultigraph.EdgeRootedEulerianCircuit`, `DirectedMultigraph.EulerianCircuit`) to the permutation-based BEST bijection and counting formulas in `PaperLib.Combinatorics.MatrixTree.Eulerian` (`DirectedMultigraph.IsEulerianCycle`, `DirectedMultigraph.RootedEulerianTour`, `DirectedMultigraph.bestTourEquivLastExitArborescence`, `DirectedMultigraph.card_eulerianCycle`), combines them with Tutte's directed matrix-tree theorem (`PaperLib.Combinatorics.MatrixTree.DirectedLaplacian`) and Cayley's in-forest formula (`PaperLib.Combinatorics.MatrixTree.DirectedForest`), and evaluates the resulting formulas on canonical benchmark families alongside hypothesis-sharpness witnesses.

**Main declarations**

- `DirectedMultigraph.instDecidableReachesIn`, `DirectedMultigraph.instDecidableIsInArborescence`, `DirectedMultigraph.IsInArborescence.outEdge`, `DirectedMultigraph.IsInArborescence.eq_of_outEdge_eq`
- `DirectedMultigraph.freeOutEdges`, `DirectedMultigraph.card_freeOutEdges`, `DirectedMultigraph.LocalExitSystem`, `DirectedMultigraph.card_localExitSystem`
- `DirectedMultigraph.edgeRootedEulerianCircuitEquivEulerianCycle`, `DirectedMultigraph.edgeRootedEulerianCircuitEquivRootedEulerianTour`, `DirectedMultigraph.eulerianCircuitEquivEulerianCycle`, `DirectedMultigraph.closedEulerianTrailEquivRootedEulerianTour`, `DirectedMultigraph.bestEquivEdgeRooted`
- `DirectedMultigraph.card_edgeRootedEulerianCircuit_eq`, `DirectedMultigraph.card_eulerianCircuit_eq_best`, `DirectedMultigraph.card_eulerianTrail_self_eq_best`, `DirectedMultigraph.card_isInArborescence_eq_of_isBalanced`
- `DirectedMultigraph.natCast_card_isInArborescence_eq_det_outLaplacianMatrix`, `DirectedMultigraph.det_submatrix_outLaplacianMatrix_one_eq_of_isBalanced`, `DirectedMultigraph.natCast_card_eulerianCircuit_eq_det_mul`, `DirectedMultigraph.natCast_card_eulerianTrail_self_eq_det_mul`
- `DirectedMultigraph.witness_best_unbalanced_sharpness`, `DirectedMultigraph.bidirectedCycle`, `DirectedMultigraph.card_isInArborescence_bidirectedCycle`, `DirectedMultigraph.card_eulerianCircuit_bidirectedCycle`, `DirectedMultigraph.card_eulerianTrail_self_bidirectedCycle`, `DirectedMultigraph.bidirectedStar`, `DirectedMultigraph.card_isInArborescence_bidirectedStar`, `DirectedMultigraph.card_eulerianCircuit_bidirectedStar`, `DirectedMultigraph.card_eulerianTrail_self_bidirectedStar_center`, `DirectedMultigraph.card_eulerianTrail_self_bidirectedStar_leaf`, `DirectedMultigraph.card_isInArborescence_completeLooplessDigraph`, `DirectedMultigraph.det_submatrix_outLaplacianMatrix_completeLooplessDigraph`, `DirectedMultigraph.card_eulerianCircuit_completeLooplessDigraph`, `DirectedMultigraph.card_eulerianTrail_self_completeLooplessDigraph`

**Sources**: [van Aardenne-Ehrenfest & de Bruijn 2009](https://doi.org/10.1007/978-0-8176-4842-8_12), *Circuits and Trees in Oriented Linear Graphs*; [Smith & Tutte 1941](https://doi.org/10.1080/00029890.1941.11991103), *On Unicursal Paths in a Network of Degree 4*; [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*


### Spanning In-Forests and the Chebotarev–Shamis Directed Matrix-Forest Theorem

`PaperLib.Combinatorics.MatrixTree.DirectedForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/DirectedForest.lean) · 69 public theorems · 15 definitions · 1,331 lines

Develops spanning converging forests (`IsInForest`), forest roots (`IsInForestRoot`, `inForestRoots`, `inForestRoot`), rooted and separated in-forest predicates (`IsRootedInForestAt`, `IsSeparatedInForestAt`), size-graded forest weight enumerators (`inForestWeightSum`, `rootedInForestWeightSum`, `separatedInForestWeightSum`), forest dimension (`inForestDim`), and the Chebotarev–Shamis Directed Matrix-Forest Theorem (`det_one_add_smul_outLaplacianMatrix`, `adjugate_one_add_smul_outLaplacianMatrix`, `inv_one_add_smul_outLaplacianMatrix_apply`) over arbitrary commutative rings and over `ℝ` under standard Lean axioms, together with the Cayley spanning in-forest enumerator on complete loopless digraphs (`completeLooplessDigraph`).

**Main declarations**

- `DirectedMultigraph.IsInForest`, `DirectedMultigraph.inForestRoots`, `DirectedMultigraph.inForestRoot`, `DirectedMultigraph.IsInForest.card_add_card_inForestRoots`, `DirectedMultigraph.isInArborescence_iff_isInForest_and_inForestRoots_eq_singleton`
- `DirectedMultigraph.inForestWeightSum`, `DirectedMultigraph.rootedInForestWeightSum`, `DirectedMultigraph.separatedInForestWeightSum`, `DirectedMultigraph.sum_rootedInForestWeightSum`, `DirectedMultigraph.sum_separatedInForestWeightSum_sub_two`
- `DirectedMultigraph.inForestDim`, `DirectedMultigraph.exists_isInArborescence_iff_inForestDim_eq_one`
- `DirectedMultigraph.det_one_add_smul_outLaplacianMatrix`, `DirectedMultigraph.adjugate_one_add_smul_outLaplacianMatrix`, `DirectedMultigraph.inv_one_add_smul_outLaplacianMatrix_apply`
- `DirectedMultigraph.completeLooplessDigraph`, `DirectedMultigraph.inForestWeightSum_completeLooplessDigraph_one`, `DirectedMultigraph.inForestWeightSum_completeLooplessDigraph_sub_two`

**Sources**: [Chebotarev & Agaev 2002](https://doi.org/10.1016/s0024-3795(02)00388-9), *Forest matrices around the Laplacian matrix*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*


### Directed Outgoing Laplacians and Tutte's Directed Matrix-Tree Theorem

`PaperLib.Combinatorics.MatrixTree.DirectedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/DirectedLaplacian.lean) · 30 public theorems · 5 definitions · 941 lines

Develops weighted outgoing Laplacians (`outLaplacianMatrix`, `outLaplacianLin`) of a finite directed multigraph over an arbitrary commutative ring `R`, Tutte / Chaiken–Kleitman's Directed Matrix-Tree Theorem in principal-minor (`det_submatrix_outLaplacianMatrix_eq_arborescenceWeightSum`), adjugate (`adjugate_outLaplacianMatrix`), and signed order-preserving deleted-minor (`det_submatrix_eraseOrderEmb_outLaplacianMatrix`) forms, the linear coefficient of the Laplacian characteristic polynomial (`coeff_one_det_X_smul_one_add_outLaplacianMatrix`, `coeff_one_charpoly_outLaplacianMatrix`, `coeff_one_det_X_smul_one_add_outLaplacianMatrix_one`), and the universal arborescence generating polynomial (`arborescencePoly`).

**Main declarations**

- `DirectedMultigraph.outLaplacianMatrix`, `DirectedMultigraph.outLaplacianLin`, `DirectedMultigraph.toLin'_outLaplacianMatrix`, `DirectedMultigraph.sum_row_outLaplacianMatrix`, `DirectedMultigraph.outLaplacianLin_const`, `DirectedMultigraph.det_outLaplacianMatrix_eq_zero`, `DirectedMultigraph.outLaplacianMatrix_map`, `DirectedMultigraph.outLaplacianMatrix_update_loop`
- `DirectedMultigraph.arborescenceWeightSum`, `DirectedMultigraph.arborescenceWeightSum_def`, `DirectedMultigraph.arborescenceWeightSum_map`, `DirectedMultigraph.arborescenceWeightSum_one`, `DirectedMultigraph.det_submatrix_outLaplacianMatrix_eq_arborescenceWeightSum`, `DirectedMultigraph.adjugate_outLaplacianMatrix`, `DirectedMultigraph.det_submatrix_eraseOrderEmb_outLaplacianMatrix`
- `DirectedMultigraph.monic_det_X_smul_one_add_outLaplacianMatrix`, `DirectedMultigraph.natDegree_det_X_smul_one_add_outLaplacianMatrix`, `DirectedMultigraph.coeff_zero_det_X_smul_one_add_outLaplacianMatrix`, `DirectedMultigraph.coeff_one_det_X_smul_one_add_outLaplacianMatrix`, `DirectedMultigraph.coeff_one_charpoly_outLaplacianMatrix`, `DirectedMultigraph.coeff_one_det_X_smul_one_add_outLaplacianMatrix_one`
- `DirectedMultigraph.arborescencePoly`, `DirectedMultigraph.arborescencePoly_def`, `DirectedMultigraph.arborescencePoly_map`, `DirectedMultigraph.eval₂_arborescencePoly`, `DirectedMultigraph.coeff_arborescencePoly_eq_ite`, `DirectedMultigraph.coeff_arborescencePoly_nonneg`, `DirectedMultigraph.arborescencePoly_ne_zero_iff`
- Non-vacuity and sharpness witnesses on `Fin 2` (`witness_two_cycle_arborescence`, `witness_edgeless_no_arborescence`, `witness_loop_parallel_arborescence`)

**Sources**: [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*


### Balanced Directed Multigraphs, Eulerian Tours, and the BEST Bijection

`PaperLib.Combinatorics.MatrixTree.Eulerian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/Eulerian.lean) · 33 public theorems · 20 definitions · 1,465 lines

This module develops balanced directed multigraphs (`DirectedMultigraph.IsBalanced`), Eulerian cycle permutations and rooted Eulerian tours (`DirectedMultigraph.IsEulerianCycle`, `DirectedMultigraph.RootedEulerianTour`), vertex wirings (`DirectedMultigraph.Wiring`, `DirectedMultigraph.wiringEquivEulerianCycle`), exit orderings and last-exit edge sets (`DirectedMultigraph.ExitOrdering`, `DirectedMultigraph.lastExit`, `DirectedMultigraph.lastExits`), and the explicit BEST bijection (`DirectedMultigraph.bestTourEquivLastExitArborescence`) together with the BEST counting formulas (`DirectedMultigraph.card_rootedEulerianTour`, `DirectedMultigraph.card_eulerianCycle`).

**Main declarations**

- `DirectedMultigraph.IsBalanced`, `DirectedMultigraph.isBalanced_def`, `DirectedMultigraph.isBalanced_iff`: balancedness predicate `∀ v, G.indeg v = G.outdeg v`.
- `DirectedMultigraph.IsEulerianCycle`, `DirectedMultigraph.isEulerianCycle_def`, `DirectedMultigraph.isEulerianCycle_iff`, `DirectedMultigraph.IsEulerianCycle.isBalanced`, `DirectedMultigraph.RootedEulerianTour`, `DirectedMultigraph.tourEdgeEquiv`: Eulerian cycle permutations, rooted Eulerian tours, and cyclic edge-traversal indexing.
- `DirectedMultigraph.Wiring`, `DirectedMultigraph.permOfWiring`, `DirectedMultigraph.wiringEquivEulerianCycle`: local in-edge to out-edge pairings at each vertex and bijection with Eulerian cycle permutations.
- `DirectedMultigraph.ExitOrdering`, `DirectedMultigraph.lastExit`, `DirectedMultigraph.lastExits`, `DirectedMultigraph.bestTourEquivLastExitArborescence`: exit orderings, last-exit edge sets, and the explicit BEST bijection with last-exit spanning in-arborescences.
- `DirectedMultigraph.card_rootedEulerianTour`, `DirectedMultigraph.card_eulerianCycle`: BEST enumeration formulas for rooted Eulerian tours and Eulerian cycle permutations.
- `DirectedMultigraph.witness_two_cycle_best`, `DirectedMultigraph.witness_isolated_no_arborescence`: non-vacuity witness and positive-out-degree sharpness witness on `Fin 2`.

**Sources**: [van Aardenne-Ehrenfest & de Bruijn 2009](https://doi.org/10.1007/978-0-8176-4842-8_12), *Circuits and Trees in Oriented Linear Graphs*; [Smith & Tutte 1941](https://doi.org/10.1080/00029890.1941.11991103), *On Unicursal Paths in a Network of Degree 4*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*


### Balanced Directed Multigraphs, Out-Arborescences, and Eulerian Tours

`PaperLib.Combinatorics.MatrixTree.EulerianTour` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/EulerianTour.lean) · 54 public theorems · 12 definitions · 865 lines

Develops arc reversal (`DirectedMultigraph.op`), rooted out-arborescences (`DirectedMultigraph.IsOutTree`) and their duality and tree characterizations, balanced directed multigraphs (`DirectedMultigraph.IsTGraph`), anchored Eulerian tours (`DirectedMultigraph.IsAnchoredEulerianTour`), tour arrival and departure lists (`DirectedMultigraph.tourArrivalList`, `DirectedMultigraph.tourDepartureList`), local arrival assignments (`DirectedMultigraph.IsArrivalAssignment`), first-arrival edge sets (`DirectedMultigraph.firstArrivalTreeEdges`), and the van Aardenne-Ehrenfest–de Bruijn correspondence between anchored Eulerian tours and rooted out-arborescences equipped with local arrival orderings (`DirectedMultigraph.isOutTree_firstArrivalTreeEdges_of_tour`, `DirectedMultigraph.existsUnique_anchoredEulerianTour_of_isOutTree`, `DirectedMultigraph.exists_anchoredEulerianTour_arrivalList_iff`).

**Main declarations**

- `DirectedMultigraph.op`, `DirectedMultigraph.inEdges_op`, `DirectedMultigraph.outEdges_op`, `DirectedMultigraph.indeg_op`, `DirectedMultigraph.outdeg_op`, `DirectedMultigraph.restrictGraph_op`, `DirectedMultigraph.reachesIn_op`
- `DirectedMultigraph.IsOutTree`, `DirectedMultigraph.isOutTree_iff_op`, `DirectedMultigraph.isOutTree_iff_isTree_and_indeg`, `DirectedMultigraph.isOutTree_iff_isTree_and_reaches`, `DirectedMultigraph.isOutTree_iff_no_cycle`, `DirectedMultigraph.isOutTree_iff_card_and_reaches`, `DirectedMultigraph.IsOutTree.card_eq_card_sub_one`
- `DirectedMultigraph.IsTGraph`, `DirectedMultigraph.isTGraph_iff_indeg_eq_outdeg`, `DirectedMultigraph.IsAnchoredEulerianTour`, `DirectedMultigraph.IsAnchoredEulerianTour.isTGraph`, `DirectedMultigraph.tourArrivalList`, `DirectedMultigraph.tourDepartureList`, `DirectedMultigraph.IsAnchoredEulerianTour.eq_of_tourArrivalList_eq`
- `DirectedMultigraph.IsArrivalAssignment`, `DirectedMultigraph.firstArrivalTreeEdges`, `DirectedMultigraph.mem_firstArrivalTreeEdges`, `DirectedMultigraph.isOutTree_firstArrivalTreeEdges_of_tour`, `DirectedMultigraph.existsUnique_anchoredEulerianTour_of_isOutTree`, `DirectedMultigraph.isOutTree_firstArrivalTreeEdges_iff_isTree`, `DirectedMultigraph.exists_anchoredEulerianTour_arrivalList_iff`, `DirectedMultigraph.exists_anchoredEulerianTour_arrivalList_iff_isTree`

**Sources**: [van Aardenne-Ehrenfest & de Bruijn 2009](https://doi.org/10.1007/978-0-8176-4842-8_12), *Circuits and Trees in Oriented Linear Graphs*; [Smith & Tutte 1941](https://doi.org/10.1080/00029890.1941.11991103), *On Unicursal Paths in a Network of Degree 4*; [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*


### Directed Eulerian Multigraphs, Subdivision Reduction, and Cyclic Rotation Orbits

`PaperLib.Combinatorics.MatrixTree.EulerianTrails` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/EulerianTrails.lean) · 81 public theorems · 36 definitions · 1,414 lines

Develops directed walks, chained edge sequences, Eulerian trails, Clark's barycentric arc-subdivision reduction to simple digraphs, the Euler–Hierholzer closed and open trail characterizations, balanced reachability symmetry, edge-rooted Eulerian circuits, and cyclic rotation orbit counting on directed multigraphs (`DirectedMultigraph V E`, parallel edges and self-loops permitted), reusing `DirectedMultigraph.Arrow` and `DirectedMultigraph.totalArrowEquiv` from `PaperLib.Combinatorics.Digraph.DirectedMultigraphBridge`.

**Main declarations**

- `DirectedMultigraph.Walk`, `DirectedMultigraph.Walk.edgeList`, `DirectedMultigraph.Walk.edgeList_injective`, `DirectedMultigraph.IsWalkEdgeList`, `DirectedMultigraph.walkEquivEdgeList`, `DirectedMultigraph.reachesIn_univ_iff_nonempty_walk`
- `DirectedMultigraph.IsActive`, `DirectedMultigraph.isActive_iff_outdeg_add_indeg_pos`, `DirectedMultigraph.IsBalanced.indeg_eq_outdeg`, `DirectedMultigraph.IsEulerianTrail`, `DirectedMultigraph.IsEulerianTrail.length_eq_card`, `DirectedMultigraph.IsEulerianTrail.outdeg_add_ite_eq`, `DirectedMultigraph.EulerianTrail`
- `DirectedMultigraph.subdivide`, `DirectedMultigraph.subdivideArrowEquiv`, `DirectedMultigraph.subdivide_outDegree_inl`, `DirectedMultigraph.subdivide_inDegree_inl`, `DirectedMultigraph.subdivide_outDegree_inr`, `DirectedMultigraph.subdivide_inDegree_inr`, `DirectedMultigraph.subdivide_reachable_inl_iff`, `DirectedMultigraph.Walk.subdivideEquiv`, `DirectedMultigraph.eulerianTrailEquivSubdivide`
- `DirectedMultigraph.exists_closed_isEulerianTrail_iff`, `DirectedMultigraph.IsBalanced.reaches_iff_toGraph_reachable`, `DirectedMultigraph.IsBalanced.equivalence_nonempty_walk`, `DirectedMultigraph.exists_open_isEulerianTrail_iff`
- `DirectedMultigraph.EdgeRootedEulerianCircuit`, `DirectedMultigraph.ClosedEulerianTrail`, `DirectedMultigraph.closedEulerianTrailSetoid`, `DirectedMultigraph.EulerianCircuit`, `DirectedMultigraph.eulerianCircuitEquivEdgeRooted`, `DirectedMultigraph.eulerianTrailEquivSigmaOutEdges`, `DirectedMultigraph.card_eulerianTrail_eq_outdeg_mul`, `DirectedMultigraph.sum_card_eulerianTrail_eq_card_mul`, `DirectedMultigraph.closedEulerianTrailEquivCircuitProdFin`

**Sources**: [van Aardenne-Ehrenfest & de Bruijn 2009](https://doi.org/10.1007/978-0-8176-4842-8_12), *Circuits and Trees in Oriented Linear Graphs*; [Smith & Tutte 1941](https://doi.org/10.1080/00029890.1941.11991103), *On Unicursal Paths in a Network of Degree 4*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*


### Spanning k-Component Forests and Weighted Laplacian Characteristic Polynomial

`PaperLib.Combinatorics.MatrixTree.ForestCharpoly` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/ForestCharpoly.lean) · 23 public theorems · 6 definitions · 960 lines

Over an arbitrary commutative ring `R` and finite vertex type `V`, this module defines bundled spanning `k`-component forests `SimpleGraph.SpanningForest G k`, their component-size product `SimpleGraph.SpanningForest.componentSizeProd`, and proves the all-minors / characteristic-polynomial expansion for `SimpleGraph.weightedLapMatrix G w` (`charpoly_weightedLapMatrix_eq`, `coeff_charpoly_weightedLapMatrix`, `coeff_one_charpoly_weightedLapMatrix`) by specializing Kirchhoff's rooted-forest Matrix-Tree Theorem (`det_groundedLapMatrix_eq_sum_spanningTree`) over `R[X]` and constructing the explicit bijection between cone-graph spanning trees with base forest `H` and choices of one root per connected component of `H`.

**Main declarations**

- `SimpleGraph.SpanningForest` (`instFintypeSpanningForest`, `spanningForestOneEquivSpanningTree`, `spanningForestOneEquivSpanningTree_apply`, `spanningForestOneEquivSpanningTree_symm_apply`, `spanningForest_zero_isEmpty`, `spanningForest_isEmpty_of_card_lt`)
- `SimpleGraph.SpanningForest.componentSizeProd` (`_def`, `_one`, `_card`)
- `SimpleGraph.extendByRoots` (`_def`, `_adj_none_none`, `_adj_none_some`, `_adj_some_none`, `_adj_some_some`, `extendByRoots_le_coneGraph`, `connected_extendByRoots`, `ncard_edgeSet_extendByRoots`, `isTree_extendByRoots`)
- `SimpleGraph.coneRootsEquivConnectedComponent`, `SimpleGraph.card_coneRoots_eq_card_connectedComponent`, `SimpleGraph.coneForestEquivChoiceRoots`
- `SimpleGraph.charpoly_weightedLapMatrix_eq`, `SimpleGraph.coeff_charpoly_weightedLapMatrix`, `SimpleGraph.coeff_one_charpoly_weightedLapMatrix`, `SimpleGraph.coeff_zero_charpoly_weightedLapMatrix`
- Concrete non-vacuity witnesses on `Fin 2` (`witness_charpoly_weightedLapMatrix_fin_two`) and `Fin 3` (`witness_charpoly_weightedLapMatrix_fin_three_path`)

**Sources**: [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Chebotarev & Agaev 2002](https://doi.org/10.1016/s0024-3795(02)00388-9), *Forest matrices around the Laplacian matrix*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*


### Directed Incidence-Weight Factorization and Out-Arborescence Reachability

`PaperLib.Combinatorics.MatrixTree.IncidenceFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/IncidenceFactorization.lean) · 10 public theorems · 2 definitions · 234 lines

Extends `PaperLib.Combinatorics.MatrixTree.OutArborescence` with the vertex-edge directed incidence matrix (`DirectedMultigraph.incidenceMatrix`), target-weighted edge-vertex matrix (`DirectedMultigraph.targetWeightMatrix`), the factorization `G.incidenceMatrix R * G.targetWeightMatrix w = G.inLaplacianMatrix w`, simplified diagonal and off-diagonal entry formulas for `inLaplacianMatrix`, the tree-and-reachability characterization of out-arborescences (`isOutArborescence_iff_isTree_and_reaches`), and arc-endpoint mutual reachability (`mutuallyReachable_src_tgt_iff_reaches_tgt_src`), all proved under standard Lean axioms.

**Main declarations**

- `DirectedMultigraph.inLaplacianMatrix_apply_self_of_isLoopless`, `DirectedMultigraph.inLaplacianMatrix_apply_of_ne`: diagonal formula for loopless graphs and off-diagonal entry formula for `inLaplacianMatrix`.
- `DirectedMultigraph.incidenceMatrix`, `DirectedMultigraph.incidenceMatrix_def`, `DirectedMultigraph.incidenceMatrix_apply`, `DirectedMultigraph.targetWeightMatrix`, `DirectedMultigraph.targetWeightMatrix_def`, `DirectedMultigraph.targetWeightMatrix_apply`, `DirectedMultigraph.incidenceMatrix_mul_targetWeightMatrix`: directed incidence matrix `M`, target-weighted matrix `W`, and the factorization `M * W = L^in`.
- `DirectedMultigraph.isOutArborescence_iff_isTree_and_reaches`: characterization of `r`-rooted out-arborescences via underlying undirected trees and reachability from `r`.
- `DirectedMultigraph.mutuallyReachable_src_tgt_iff_reaches_tgt_src`: an arc's endpoints are mutually reachable if and only if its target reaches its source.
- `DirectedMultigraph.witness_fin_three_incidenceFactorization`: non-vacuity witness on `Fin 3`.

**Sources**: [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*


### Weighted Grounded Laplacians, Kirchhoff's Matrix-Tree Theorem, and Single-Cofactor Identity

`PaperLib.Combinatorics.MatrixTree.Laplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/Laplacian.lean) · 51 public theorems · 12 definitions · 1,471 lines

Over an arbitrary commutative ring `R`, this module develops `SimpleGraph.weightedLapMatrix`, `SimpleGraph.groundedLapMatrix`, `SimpleGraph.coneWeight`, and `SimpleGraph.edgeFinsetClassical`, proving via Cauchy–Binet (`TauCeti.LinearAlgebra.Matrix.Divisibility`) and integer unimodularity:

1. Weighted & grounded Laplacians: entrywise API, symmetry, column/row sums, `eq_groundedLapMatrix_of_support`, `submatrix_weightedLapMatrix_coneGraph_some`.
2. Kirchhoff's Weighted Matrix-Tree Theorem (`det_groundedLapMatrix_eq_sum_spanningTree_cone`, `det_groundedLapMatrix_eq_sum_spanningTree`, `det_eq_sum_spanningTree_of_isSymm`) and the unpinned cofactor corollary `adjugate_weightedLapMatrix_eq_sum_spanningTree`.
3. Chaiken–Abdesselam Single-Cofactor Identity over `forestConnectedRootTrees G x y` / `G y x`.
4. Order-preserving deleted minor signs (`ordRank`, `eraseOrderEmb`) and concrete witnesses on `Fin 2` (`⊤`, `⊥`) and `Fin 3` ($P_3$, `⊤`) over `ℤ` and `ℝ`.

**Main declarations**

- `edgeFinsetClassical` (`_def`, `mem_edgeFinsetClassical`, `coe_edgeFinsetClassical`, `edgeFinsetClassical_eq_edgeFinset`, `card_edgeFinsetClassical_spanningTree`)
- `coneWeight` (`_none_none`, `_none_some`, `_some_none`, `_some_some`, `_symm`)
- `weightedLapMatrix` (`_def`, `_apply_same`, `_apply_of_ne`, `_apply_of_adj`, `_apply_of_not_adj`, `isSymm_weightedLapMatrix`, `sum_col_weightedLapMatrix_eq_zero`, `sum_row_weightedLapMatrix_eq_zero`, `det_weightedLapMatrix_eq_zero`)
- `groundedLapMatrix` (`_def`, `_apply_same_eq`, `_apply_same`, `_apply_of_ne`, `isSymm_groundedLapMatrix`, `sum_col_groundedLapMatrix_eq`, `sum_row_groundedLapMatrix_eq`, `eq_groundedLapMatrix_of_support`, `submatrix_weightedLapMatrix_coneGraph_some`)
- `det_groundedLapMatrix_eq_sum_spanningTree_cone`, `det_groundedLapMatrix_eq_sum_spanningTree`, `det_eq_sum_spanningTree_of_isSymm`, `adjugate_weightedLapMatrix_eq_sum_spanningTree`
- `adjugate_groundedLapMatrix_eq_sum_forestConnectedRootTrees` (`_swap`), `adjugate_eq_sum_forestConnectedRootTrees` (`_swap`)
- `ordRank` (`_def`, `_lt_card`, `_fin`, `_eq_orderIsoFin`), `eraseOrderEmb` (`_def`, `_ne`, `image_eraseOrderEmb`), `det_submatrix_eraseOrderEmb_eq_sign_mul_adjugate`, `det_submatrix_eraseOrderEmb_symm` (`_swap`)
- `witness_laplacian_fin_two_int`, `witness_laplacian_fin_two_bot_int`, `witness_laplacian_fin_two_real`, `witness_laplacian_fin_three_path_int`, `witness_laplacian_fin_three_top_real`

**Sources**: [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Group Invertibility and Chebotarev–Agaev Forest Representation of Directed Laplacians

`PaperLib.Combinatorics.MatrixTree.LaplacianGroupInverse` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/LaplacianGroupInverse.lean) · 37 public theorems · 2 definitions · 888 lines

Establishes group invertibility (`IsGroupInvertible`, `drazinIndex ≤ 1`), resolvent expansions and large-parameter asymptotics, and the Chebotarev–Agaev graphical forest representation of the group inverse (`drazinInverse`) of a weighted outgoing Laplacian `G.outLaplacianMatrix w` of a finite directed multigraph under standard Lean axioms.

**Main declarations**

- `Matrix.isDrazinInverseOf_neg_iff`, `Matrix.isGroupInvertible_neg_iff`, `Matrix.drazinIndex_neg`, `Matrix.drazinInverse_neg`: negation symmetries of Drazin and group inverses of square matrices over rings.
- `DirectedMultigraph.inForestWeightSumInt`, `DirectedMultigraph.rootedInForestWeightSumInt`: integer-indexed forest weight enumerators vanishing on negative indices.
- `DirectedMultigraph.isMarkovGenerator_neg_outLaplacianMatrix`, `DirectedMultigraph.isGroupInvertible_outLaplacianMatrix`, `DirectedMultigraph.drazinIndex_outLaplacianMatrix_le_one`: Markov generator bridge and universal group invertibility of nonnegative-weighted outgoing Laplacians.
- `DirectedMultigraph.inv_one_add_smul_outLaplacianMatrix_sub_proj`, `DirectedMultigraph.tendsto_inv_one_add_smul_outLaplacianMatrix_atTop`, `DirectedMultigraph.tendsto_smul_inv_one_add_smul_outLaplacianMatrix_sub_atTop`: exact resolvent decomposition and asymptotic limits as `α → +∞`.
- `DirectedMultigraph.one_sub_outLaplacianMatrix_mul_drazinInverse_apply`, `DirectedMultigraph.drazinInverse_outLaplacianMatrix_apply_int`, `DirectedMultigraph.drazinInverse_outLaplacianMatrix_apply`, `DirectedMultigraph.drazinInverse_outLaplacianMatrix_apply_of_inForestDim_eq_one`, `DirectedMultigraph.drazinInverse_outLaplacianMatrix_diag_sub_apply_of_inForestDim_eq_one`: Chebotarev–Agaev forest formulas for the spectral projector at zero and the group inverse.

**Sources**: [Chebotarev & Agaev 2002](https://doi.org/10.1016/s0024-3795(02)00388-9), *Forest matrices around the Laplacian matrix*; [Bapat 1997](https://doi.org/10.1137/s0895479896298713), *Distances in Weighted Trees and Group Inverse of Laplacian Matrices*; [Bu, Sun, Zhou & Wei 2012](https://doi.org/10.13001/1081-3810.1562), *A note on block representations of the group inverse of Laplacian matrices*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Brualdi & Ryser 1991](https://doi.org/10.1017/cbo9781107325708), *Combinatorial Matrix Theory*


### Multigraph Weighted Laplacians, Kirchhoff's Matrix–Tree Theorem, and Vertex Contraction

`PaperLib.Combinatorics.MatrixTree.Multigraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/Multigraph.lean) · 40 public theorems · 12 definitions · 1,446 lines

Over an arbitrary commutative ring `R`, this module develops the weighted Laplacian `Graph.weightedLapMatrix` of a finite multigraph `G : Graph α β` (allowing parallel edges and loops, which contribute zero to `weightedLapMatrix`), proves the oriented incidence factorization `Graph.Orientation.incidenceMatrix_mul_diagonal_mul_transpose`, builds the finite spanning-tree collection `Graph.spanningTreeFinset` and generating sum `Graph.spanningTreeSum`, proves Kirchhoff's Multigraph Matrix–Tree Theorem via Cauchy–Binet (`TauCeti.LinearAlgebra.Matrix.Divisibility`) and reduced-incidence unimodularity (`PaperLib.Combinatorics.Graph.TreePacking`), and establishes the general minor–contraction theorem for vertex-subset contraction `Graph.contractVerts`.

**Main declarations**

- `Graph.weightedLapMatrix`: weighted combinatorial Laplacian of a finite multigraph over `[CommRing R]`.
- `Graph.Orientation.incidenceMatrix_mul_diagonal_mul_transpose`: factorization `B * D(x) * Bᵀ = G.weightedLapMatrix x`.
- `Graph.finite_isSpanningTree`, `Graph.spanningTreeFinset`, `Graph.spanningTreeSum`: finite spanning-tree collection and weighted spanning-tree generating sum, with loop and isomorphism invariance (`Graph.spanningTreeSum_eq_of_nonloop_eq`, `Graph.spanningTreeSum_iso`).
- `Graph.det_submatrix_ne_weightedLapMatrix_eq_spanningTreeSum`, `Graph.principalMinor_compl_singleton_weightedLapMatrix_eq_spanningTreeSum`: Kirchhoff's Weighted Matrix–Tree Theorem for multigraphs over `[CommRing R]`.
- `Graph.contractVerts`, `Graph.principalMinor_compl_weightedLapMatrix_eq_spanningTreeSum_contractVerts`: vertex-subset contraction `G / W` and the principal-minor contraction theorem.
- `Graph.witness_banana_loop_matrixTree_int`, `Graph.witness_banana_loop_matrixTree_zmod3`, `Graph.witness_triangle_parallel_loop_matrixTree_int`, `Graph.witness_triangle_parallel_loop_matrixTree_zmod3`: concrete multigraph witnesses over `ℤ` and `ZMod 3`.

**Sources**: [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*


### Directed Multigraph Out-Arborescences and Column-Zero-Sum Directed Matrix-Tree Theorem

`PaperLib.Combinatorics.MatrixTree.OutArborescence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/OutArborescence.lean) · 60 public theorems · 10 definitions · 701 lines

Develops arc reversal (`DirectedMultigraph.reverse`), underlying digraphs (`DirectedMultigraph.toDigraph`), mutual reachability (`DirectedMultigraph.Reaches`, `DirectedMultigraph.MutuallyReachable`), out-arborescences (`DirectedMultigraph.IsOutArborescence`) together with their characterizations dual to `DirectedMultigraph.IsInArborescence`, weighted out-arborescence sums (`DirectedMultigraph.outArborescenceWeightSum`, `DirectedMultigraph.outArborescencePoly`), and the column-zero-sum incoming Laplacian (`DirectedMultigraph.inLaplacianMatrix`) with Tutte's Directed Matrix-Tree Theorem in principal-minor, adjugate, and signed deleted-minor forms, all proved under standard Lean axioms.

**Main declarations**

- `DirectedMultigraph.reverse`, `DirectedMultigraph.reverse_src`, `DirectedMultigraph.reverse_tgt`, `DirectedMultigraph.reverse_reverse`, `DirectedMultigraph.outEdges_reverse`, `DirectedMultigraph.inEdges_reverse`, `DirectedMultigraph.outdeg_reverse`, `DirectedMultigraph.indeg_reverse`, `DirectedMultigraph.reachesIn_reverse_iff`, `DirectedMultigraph.toGraph_reverse`, `DirectedMultigraph.restrictGraph_reverse`
- `DirectedMultigraph.toDigraph`, `DirectedMultigraph.toDigraph_adj`, `DirectedMultigraph.toDigraph_reverse`, `DirectedMultigraph.Reaches`, `DirectedMultigraph.MutuallyReachable`, `DirectedMultigraph.mutuallyReachable_iff_toSCC_eq`, `DirectedMultigraph.reachesIn_univ_iff_reaches`
- `DirectedMultigraph.IsOutArborescence`, `DirectedMultigraph.isOutArborescence_iff_reverse`, `DirectedMultigraph.isOutArborescence_iff_card`, `DirectedMultigraph.IsOutArborescence.card_eq_card_sub_one`, `DirectedMultigraph.isOutArborescence_iff_card_and_reaches`, `DirectedMultigraph.isOutArborescence_iff_no_cycle`, `DirectedMultigraph.isOutArborescence_iff_isTree_and_indeg`, `DirectedMultigraph.isOutArborescence_iff_unique_directedWalk`, `DirectedMultigraph.exists_outdeg_eq_zero_of_isOutArborescence`
- `DirectedMultigraph.outArborescenceWeightSum`, `DirectedMultigraph.outArborescenceWeightSum_eq_reverse`, `DirectedMultigraph.outArborescenceWeightSum_map`, `DirectedMultigraph.outArborescenceWeightSum_one`, `DirectedMultigraph.outArborescencePoly`, `DirectedMultigraph.outArborescencePoly_eq_reverse`
- `DirectedMultigraph.inLaplacianMatrix`, `DirectedMultigraph.inLaplacianMatrix_eq_transpose_reverse`, `DirectedMultigraph.sum_col_inLaplacianMatrix`, `DirectedMultigraph.det_inLaplacianMatrix_eq_zero`, `DirectedMultigraph.inLaplacianMatrix_map`, `DirectedMultigraph.inLaplacianMatrix_update_loop`, `DirectedMultigraph.det_submatrix_inLaplacianMatrix_eq_outArborescenceWeightSum`, `DirectedMultigraph.adjugate_inLaplacianMatrix`, `DirectedMultigraph.det_submatrix_eraseOrderEmb_inLaplacianMatrix`
- Non-vacuity and sharpness witnesses on `Fin 2` (`witness_two_cycle_outArborescence`, `witness_loop_parallel_outArborescence`)

**Sources**: [Tutte 1948](https://doi.org/10.1017/s030500410002449x), *The dissection of equilateral triangles into equilateral triangles*; [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*


### Spectral Kirchhoff Matrix–Tree Theorem and Cartesian Box-Product Factorization

`PaperLib.Combinatorics.MatrixTree.SpectralKirchhoff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/SpectralKirchhoff.lean) · 24 public theorems · 5 definitions · 704 lines

Develops the unweighted spanning-tree enumerator `SimpleGraph.spanningTreeCount`, proves the unweighted cofactor and Temperley rank-one perturbation determinant formulas over arbitrary commutative rings, deduces the real spectral Kirchhoff Matrix–Tree Theorem in an arbitrary orthonormal Laplacian eigenbasis, and establishes the tensor orthonormal eigenbasis and exact double-product spanning-tree formula for Cartesian box products `G₁.boxProd G₂`.

**Main declarations**

- **Unweighted spanning-tree enumeration**: `SimpleGraph.spanningTreeCount`, `SimpleGraph.spanningTreeCount_def`, `SimpleGraph.spanningTreeCount_eq_fintype_card`, `SimpleGraph.Iso.spanningTreeEquiv`, `SimpleGraph.Iso.spanningTreeEquiv_def`, `SimpleGraph.Iso.spanningTreeEquiv_apply`, `SimpleGraph.Iso.spanningTreeEquiv_symm_apply`, `SimpleGraph.Iso.spanningTreeCount_eq`, `SimpleGraph.spanningTreeCount_of_isEmpty`, `SimpleGraph.spanningTreeCount_of_not_connected`, `SimpleGraph.Connected.spanningTreeCount_pos`, `SimpleGraph.IsTree.spanningTreeCount_eq_one`, `SimpleGraph.isTree_pathGraph_of_one_le`, `SimpleGraph.spanningTreeCount_pathGraph`.
- **Unweighted Kirchhoff cofactor, Temperley identity, and spectral Kirchhoff theorem**: `SimpleGraph.weightedLapMatrix_one_eq_lapMatrix`, `SimpleGraph.adjugate_lapMatrix_eq_spanningTreeCount`, `SimpleGraph.det_lapMatrix_add_const`, `SimpleGraph.det_lapMatrix_add_const_inv_card`, `SimpleGraph.mul_spanningTreeCount_eq_prod_eigenvalues`.
- **Cartesian box-product eigenbasis and spanning-tree formula**: `SimpleGraph.boxProdOrthonormalBasis`, `SimpleGraph.boxProdOrthonormalBasis_def`, `SimpleGraph.boxProdOrthonormalBasis_apply`, `SimpleGraph.lapMatrix_mulVec_boxProdOrthonormalBasis`, `SimpleGraph.spanningTreeCount_boxProd_eq_mul_prod`.
- **Concrete witnesses**: `SimpleGraph.spanningTreeCount_bot_fin_two`, `SimpleGraph.spanningTreeCount_top_fin_three`, `SimpleGraph.spanningTreeCount_boxProd_pathGraph_two`.

**Sources**: [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Cayley 2009](https://doi.org/10.1017/cbo9780511703799.010), *A theorem on trees*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*


### Subset-Rooted Directed Matrix-Tree Theorem

`PaperLib.Combinatorics.MatrixTree.SubsetRooted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/SubsetRooted.lean) · 8 public theorems · 3 definitions · 488 lines

Develops weight sums of spanning in-forests (converging forests) of a finite directed multigraph whose root set equals a prescribed vertex subset `U` (`subsetInForestWeightSum`), proves basic decomposition and specialization identities (`subsetInForestWeightSum_singleton`, `subsetInForestWeightSum_univ`, `subsetInForestWeightSum_empty`, `inForestWeightSum_eq_sum_subsetInForestWeightSum`), and establishes the Chaiken–Kleitman subset-rooted Directed Matrix-Tree Theorem (`det_submatrix_outLaplacianMatrix_eq_subsetInForestWeightSum`) identifying `det ((G.outLaplacianMatrix w).submatrix compl compl)` with `G.subsetInForestWeightSum w U` over any commutative ring `R`.

**Main declarations**

- `DirectedMultigraph.subsetInForestWeightSum`, `DirectedMultigraph.subsetInForestWeightSum_def`, `DirectedMultigraph.subsetInForestWeightSum_map`, `DirectedMultigraph.subsetInForestWeightSum_singleton`, `DirectedMultigraph.subsetInForestWeightSum_univ`, `DirectedMultigraph.subsetInForestWeightSum_empty`, `DirectedMultigraph.inForestWeightSum_eq_sum_subsetInForestWeightSum`
- `DirectedMultigraph.det_submatrix_outLaplacianMatrix_eq_subsetInForestWeightSum`
- `DirectedMultigraph.witness_subsetInForestWeightSum_fin_three`

**Sources**: [Chaiken 1982](https://doi.org/10.1137/0603033), *A Combinatorial Proof of the All Minors Matrix Tree Theorem*; [Chebotarev & Agaev 2002](https://doi.org/10.1016/s0024-3795(02)00388-9), *Forest matrices around the Laplacian matrix*; [Chaiken & Kleitman 1978](https://doi.org/10.1016/0097-3165(78)90067-5), *Matrix Tree Theorems*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*


### Rooted Tree Gradient Equivalences, Measure Preservation, and Tree Integrals

`PaperLib.Combinatorics.MatrixTree.TreeGradient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/MatrixTree/TreeGradient.lean) · 45 public theorems · 9 definitions · 739 lines

Given `T : SimpleGraph V` with `hT : T.IsTree` and root `x : V`, this module develops the rooted oriented edge bijection, anchor-shift and tree-gradient linear equivalences, unit-determinant Lebesgue measure preservation, multivariate Gaussian integration along `T`, and superexponential hyperbolic-cosine / double-exponential integrability results.

**Main declarations**

- `SimpleGraph.treeEdgeEquivNeRoot`: bijection `{v : V // v ≠ x} ≃ {e : Sym2 V // e ∈ T.edgeSet}`.
- `SimpleGraph.extendZeroAt`, `SimpleGraph.treePathSum`: zero extension at `x` and path summation.
- `SimpleGraph.anchorShiftLinearEquiv`, `SimpleGraph.measurePreserving_anchorShiftLinearEquiv`: anchor-shift equivalence and Lebesgue measure preservation.
- `SimpleGraph.treeGradientLinearEquiv`, `SimpleGraph.measurePreserving_treeGradientLinearEquiv`: tree-gradient equivalence and Lebesgue measure preservation.
- `SimpleGraph.anchoredTreeGradientEquiv`, `SimpleGraph.det_anchoredTreeGradientEquiv`, `SimpleGraph.measurePreserving_anchoredTreeGradientEquiv`: anchored equivalence (`det = 1`).
- `SimpleGraph.integrable_exp_mul_exp_neg_cosh`, `SimpleGraph.integrable_exp_mul_exp_neg_exp_neg`, `SimpleGraph.integral_exp_mul_exp_neg_exp_neg_pos`: 1D `cosh` and double-exponential lemmas.
- `SimpleGraph.integrable_exp_neg_half_tree_quad`, `SimpleGraph.integral_exp_neg_half_tree_quad`, `SimpleGraph.lintegral_ofReal_exp_neg_half_tree_quad`, `SimpleGraph.integrable_exp_linear_mul_prod_exp_neg_cosh_tree`: multivariate tree integrals.
- Non-vacuity witnesses on `pathGraph 2` (`Fin 2`).

**Sources**: [Abdesselam & Rivasseau 2008](https://doi.org/10.1007/3-540-59190-7_20), *Trees, forests and jungles: A botanical garden for cluster expansions*; [Penrose 1963](https://doi.org/10.1063/1.1703929), *The Remainder in Mayer's Fugacity Series*; [Lyons & Peres 2016](https://doi.org/10.1017/9781316672815), *Probability on Trees and Networks*; [Bapat 2010](https://doi.org/10.1007/978-1-4471-6569-9), *Graphs and Matrices*


