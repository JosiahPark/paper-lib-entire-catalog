# Network

Area `PaperLib.Combinatorics.Network` of DeepMind's PaperLib: 39 modules, 2,014 public theorems, 401 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ApproxMinCut` | 31 | Approximate Global Minimum Cuts, Karger's Cut-Counting Bound, and Multigraph Edge Connectivity |
| `ArborescencePacking/Defs` | 18 | Certified Arborescence-Packing Encodings, Base Cases, and Cell-Probe Lower Bounds |
| `ArborescencePacking/GabowAlgorithm` | 9 | Gabow's Round-Robin Arborescence-Packing Theorem and Algorithmic Corollaries |
| `AssortmentFlow` | 48 | Two-Assortment Robust Evaluation via Minimum-Cost Network Flows |
| `BalancedWeighting` | 58 | Balanced Weightings, Crossed Squares, and Flow Feasibility |
| `BipartiteCoupling` | 32 | Bipartite Edge-Supported Couplings and Weighted Hall Duality |
| `BondReliability` | 58 | Bond Percolation, Network Reliability, Deletion-Contraction, and Bernstein Forms |
| `Branching` | 68 | Branchings, Arborescences, and Vertex-Set Contraction Graphic Matroids |
| `CutSubmodularity` | 29 | Cut Counts, Posimodularity, Submodularity, and Single-Step Splitting Off |
| `DirectedImmersion` | 150 | Directed Immersions, Trails, Walk Splitting, Arrow Reversal, and Cut-Size Menger Duality |
| `DirectedLaplacian` | 90 | Oriented Incidence Matrices, Directed Multigraph Laplacians, and Spectral Norm Bounds |
| `EdgeNodeCut` | 64 | Minimum Adjacent Node Cuts via Vertex Triplication |
| `EdmondsArborescence` | 13 | Edmonds' Disjoint Arborescences Theorem and Lovász's Counterexample |
| `Flame` | 62 | Flames, Lovász's Flame Theorem, Joó's Flame Greedoid, and Local Edge-Gammoids |
| `FlameDecomposition` | 6 | Szeszlér's Flame Branching Decomposition Theorem |
| `FlowExpansion` | 95 | Multicommodity Flow Congestion, Edge Expansion, and Multi-Way Flows |
| `GesselViennot` | 62 | The Lindström–Gessel–Viennot Lemma and Subset-Determinant Expansions |
| `GlobalMinCut` | 80 | Global Minimum Cuts, Queyranne's Pendent-Pair Theorem, and Stoer--Wagner Orderings |
| `InArborescence` | 51 | Converse Arc Duality, Tail-Sets, and In-Arborescences |
| `IntegerMaxFlow` | 36 | Integer Maximum Flows and Minimum Cuts on Directed Multigraphs |
| `IntegralConvexHull` | 18 | Integral Convex Hull of Single-Commodity Flow Polytopes |
| `LaminarRounding` | 13 | Nash-Williams' Two-Laminar-Family Rounding Lemma |
| `LayeredFlow` | 18 | Layered Flows and Path Decomposition |
| `LocalConnectivity` | 162 | Local Rooted Edge-Connectivity, Tight Sets, and Uncrossing on Arrow Families |
| `MatrixRounding` | 25 | Near-Equality in Ordered Floor Rings, Peeling Arithmetic, and Rational Matrix Rounding |
| `MinCostFlow` | 57 | Minimum-Cost Flows, Klein's Cycle Criterion, and Complementary Slackness |
| `MultiCommodity` | 82 | Multi-Commodity Flows, Path–Arc Equivalence, and Shortest-Path Completion |
| `NeumannInvertible` | 94 | Acyclic Digraph Neumann Series, Transfer Matrices, and Symbolic LGV Nonvanishing |
| `ParametricCut` | 81 | Parametric Minimum Cuts and Picard's Maximum-Weight Closure Duality |
| `PartitionFlow` | 44 | Vertex Partitions, Cut-Crossing Parity, and Interflow–Interdemand Bounds |
| `Potential` | 99 | Arrow Cost Pairings, Coboundary Potentials, Tensions, and Minty's Painting Lemma |
| `PymLinking` | 49 | Pym's Linking Theorem for Directed Walks and Directed Multigraphs |
| `SeriesParallel` | 102 | Series–Parallel Digraphs and SP-Tree Decompositions |
| `SeriesParallelSplit` | 12 | Vertex Splitting of Series–Parallel Decompositions |
| `SeriesParallelWalk` | 23 | Walks, Acyclicity, Cut Localization, and Excess Identities in SP-Digraphs |
| `SpanningArborescence` | 21 | Unique Directed Walks and Spanning Arborescence Extraction |
| `SplittingOff` | 17 | Lovász's Splitting-Off Theorem and Refined Splitting Off in Even Multigraphs |
| `TreePackingCuts` | 34 | Karger's Tree-Packing Bound for Approximate Minimum Cuts |
| `Unsplittable` | 3 | Unsplittable Multiflows, Digraph Acyclicity, and Single-Source Routing Conjectures |

### Approximate Global Minimum Cuts, Karger's Cut-Counting Bound, and Multigraph Edge Connectivity

`PaperLib.Combinatorics.Network.ApproxMinCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/ApproxMinCut.lean) · 31 public theorems · 5 definitions · 849 lines

This module develops bounded and approximate global minimum cuts for symmetric set functions and undirected pair-cut capacities, proves Karger's deterministic contraction double-counting bound on the number of bounded global cuts, transfers the bound to weighted multigraphs, and bridges multigraph global edge connectivity with unit-capacity global minimum cuts.

**Main declarations**

- `TauCeti.boundedGlobalCuts`, `TauCeti.boundedGlobalCuts_def`, `TauCeti.mem_boundedGlobalCuts_iff`, `TauCeti.boundedGlobalCuts_mono`, `TauCeti.mem_boundedGlobalCuts_compl_iff`, `TauCeti.boundedGlobalCuts_compl`, `TauCeti.card_boundedGlobalCuts_le_two_pow_sub_two`: the finset of global cuts bounded by a threshold `B` and its basic API.
- `TauCeti.IsApproxGlobalMinCut`, `TauCeti.isApproxGlobalMinCut_def`, `TauCeti.isApproxGlobalMinCut_iff`, `TauCeti.approxGlobalMinCuts`, `TauCeti.approxGlobalMinCuts_def`, `TauCeti.mem_approxGlobalMinCuts_iff`, `TauCeti.mem_approxGlobalMinCuts_iff_isApproxGlobalMinCut`: `α`-approximate global minimum cuts and their finset.
- `TauCeti.totalNonDiagPairWeight`, `TauCeti.totalNonDiagPairWeight_def`, `TauCeti.sum_pairCutCapacity_singleton`, `TauCeti.card_nsmul_globalMinimumValue_pairCutCapacity_le`, `TauCeti.globalMinimumValue_pairCutCapacity_le_contractPairWeight`: handshaking identity, minimum-cut vs total-weight inequality, and contraction monotonicity.
- `TauCeti.card_boundedGlobalCuts_pairCutCapacity_le_choose`, `TauCeti.card_boundedGlobalCuts_pairCutCapacity_le_pow`, `TauCeti.card_boundedGlobalCuts_pairCutCapacity_real_le`, `TauCeti.card_approxGlobalMinCuts_le_pow`: Karger's deterministic cut-counting theorems for pair-cut capacities over ordered rings and `ℝ`.
- `Graph.card_boundedGlobalCuts_edgeCutCapacity_le_choose`, `Graph.card_boundedGlobalCuts_edgeCutCapacity_le_pow`, `Graph.card_boundedGlobalCuts_edgeCutCapacity_real_le`: weighted multigraph cut-counting bounds via parallel-edge aggregation.
- `Graph.isEdgeConnected_iff_le_globalMinimumValue`, `Graph.edgeConnectivity_eq_globalMinimumValue`, `Graph.isEdgeConnected_iff_forall_globalCut`, `Graph.isEdgeConnected_deleteEdges_iff_forall_globalCut`: global edge connectivity characterized via global minimum cuts and edge deletions.
- `TauCeti.exists_isApproxGlobalMinCut_and_not_fin_three`, `TauCeti.card_boundedGlobalCuts_zero_fin_five_gt`, `Graph.isEdgeConnected_two_complete_fin_three`, `Graph.not_isEdgeConnected_three_complete_fin_three`, `Graph.not_isEdgeConnected_two_deleteEdge_complete_fin_three`: nontrivial positive, negative, and hypothesis-sharpness witnesses.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Nagamochi & Ibaraki 1992](https://doi.org/10.1137/0405004), *Computing Edge-Connectivity in Multigraphs and Capacitated Graphs*; [Queyranne 1998](https://doi.org/10.1007/bf01585863), *Minimizing symmetric submodular functions*


### Certified Arborescence-Packing Encodings, Base Cases, and Cell-Probe Lower Bounds

`PaperLib.Combinatorics.Network.ArborescencePacking.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/ArborescencePacking/Defs.lean) · 18 public theorems · 7 definitions · 649 lines

This module develops flat word-list digraph problem encodings, primal--dual output certificate decoders, certificate soundness and dichotomy theorems, an unconditional constant-step `k = 0` Word-RAM solver, concrete finite boundary witnesses, and unconditional cell-probe `Ω(m)` and threshold sharpness lower bounds for rooted arborescence packing and minimum cut certification. All declarations are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Combinatorics.Network.gabowWordBound`: polynomial word-size bound `(n + m + k + 8) ^ 4`.
- `PaperLib.Combinatorics.Network.encodeDigraphProblem`, `PaperLib.Combinatorics.Network.digraphOutBase`: flat word-list encoding `[n, m, r, k, ...]` and output base address `4 + 2 * m`.
- `PaperLib.Combinatorics.Network.decodedCutSet`, `PaperLib.Combinatorics.Network.decodedArborescence`: decoded vertex cut and color-class subgraphs from an output memory function `outMem : ℕ → ℕ`.
- `PaperLib.Combinatorics.Network.DecodesCertifiedArborescenceOrCut`: primal--dual certificate predicate for certified arborescence packing or cut obstacle output.
- `PaperLib.Combinatorics.Network.zeroPackingProgram`: explicit 3-register, 7-instruction Word-RAM program solving the `k = 0` base case in constant steps.

**Main results**

- `PaperLib.Combinatorics.Network.gabowWordBound_mono`, `PaperLib.Combinatorics.Network.length_encodeDigraphProblem`, `PaperLib.Combinatorics.Network.encodeDigraphProblem_lt_gabowWordBound`, `PaperLib.Combinatorics.Network.digraphOutBase_lt_gabowWordBound`, `PaperLib.Combinatorics.Network.digraphOutBase_le_gabowWordBound`: encoding length and word-bound bounds.
- `PaperLib.Combinatorics.Network.mem_decodedCutSet_iff`, `PaperLib.Combinatorics.Network.mem_decodedArborescence_iff`, `PaperLib.Combinatorics.Network.decodedArborescence_subset`, `PaperLib.Combinatorics.Network.pairwise_disjoint_decodedArborescence`: membership, containment, and color-disjointness of decoded subgraphs.
- `DecodesCertifiedArborescenceOrCut.le_rootedEdgeConnectivity_of_eq_one`, `DecodesCertifiedArborescenceOrCut.soundness_of_eq_zero`, `DecodesCertifiedArborescenceOrCut.eq_one_iff_le_rootedEdgeConnectivity`, `DecodesCertifiedArborescenceOrCut.eq_zero_iff_rootedEdgeConnectivity_lt`: primal--dual soundness and status-flag characterizations against `rootedEdgeConnectivity`.
- `PaperLib.Combinatorics.Network.zeroPackingProgram_outputsWithin`: constructive constant-time `k = 0` Word-RAM certification.
- `PaperLib.Combinatorics.Network.not_exists_sublinear_arc_wordRAM`, `PaperLib.Combinatorics.Network.not_outputsWithin_zero_empty_arcs`, `PaperLib.Combinatorics.Network.one_le_steps_of_decodes_empty_arcs`, `PaperLib.Combinatorics.Network.not_exists_isGlobalCut_fin_one`: `Ω(m)` cell-probe, positive step-floor (`m = 0`), and `n ≥ 2` vertex-count sharpness lower bounds.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Gabow & Westermann 1992](https://doi.org/10.1007/bf01758774), *Forests, frames, and games: Algorithms for matroid sums and applications*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*


### Gabow's Round-Robin Arborescence-Packing Theorem and Algorithmic Corollaries

`PaperLib.Combinatorics.Network.ArborescencePacking.GabowAlgorithm` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/ArborescencePacking/GabowAlgorithm.lean) · 9 public theorems · 0 definitions · 376 lines

Flags: **1 megatheorem** (stated, not proved) · 6 results depend on megatheorems

Canonical megatheorem leaf formalizing H. N. Gabow's deterministic round-robin matroid-intersection algorithm for rooted arborescence packing and minimum cut certification on a bounded-word random access machine (Gabow, STOC 1991; *J. Comput. System Sci.* 50(2), 1995, pp. 259–273), together with its proved standard Lean axioms step-bound helpers and `@[megatheorem_corollary]` consequences:

1. **Logarithmic and cut-cardinality bounds (under standard Lean axioms)**:
- `clog_div_sq_add_two_le_three_mul_clog`: for `2 ≤ n`, `Nat.clog 2 (n ^ 2 / max 1 m + 2) ≤ 3 * Nat.clog 2 n`.
- `clog_div_sq_two_mul_le`: monotonicity of `Nat.clog 2 (n ^ 2 / max 1 m + 2)` under edge doubling `m ↦ 2 * m`.
- `globalMinimumValue_undirectedListCutSize_le_length`: on `Fin n` (`2 ≤ n`), the global minimum cut value of an `m`-edge undirected multigraph never exceeds `m`.
2. **Canonical megatheorem**:
- `TauCeti.ArrowSubgraph.gabow_roundRobin_arborescencePacking`: existence of a concrete universal Word-RAM program `P` and constant `C ≥ 1` solving every directed multigraph instance `(n, arcs, r, k)` (`2 ≤ n`) with a primal--dual certified output within `C * (n + m * (min k λ + 1) * Nat.clog 2 n)` steps under any word bound `W ≥ gabowWordBound (n + C) m k = (n + C + m + k + 8) ^ 4`.
3. **Proved `@[megatheorem_corollary]` consequences**:
- `gabow_arborescencePacking_parameter_steps`: parameter-only `C * (n + m * (k + 1) * Nat.clog 2 n)` step bound.
- `gabow_arborescencePacking_connectivity_steps`: connectivity-only `C * (n + m * (λ + 1) * Nat.clog 2 n)` step bound uniform in `k`.
- `gabow_certified_packing_or_cut_dichotomy`: full primal--dual Word-RAM dichotomy extracting either `k` pairwise arrow-disjoint spanning `r`-arborescences or a minimum `r`-avoiding cut together with `λ` pairwise arrow-disjoint spanning `r`-arborescences.
- `gabow_directed_rootedEdgeConnectivity_wordRAM`: exact directed rooted edge connectivity, minimum `r`-cut, and maximum arborescence packing at `k = m + 1`.
- `gabow_undirected_threshold_wordRAM`: thresholded deterministic undirected multigraph cut certification via `bidirectEdges` for arbitrary target `k` in `2 * C * (n + m * (min k λ_glob + 1) * Nat.clog 2 n)` steps.
- `gabow_undirected_globalMinCut_wordRAM`: exact deterministic undirected multigraph global minimum cut value and `TauCeti.IsGlobalMinimum` cut witness via `bidirectEdges` in `2 * C * (n + m * (λ_glob + 1) * Nat.clog 2 n)` steps.

**Megatheorems (literature results taken as axioms)**

- `gabow_roundRobin_arborescencePacking` — Gabow's Deterministic Round-Robin Arborescence-Packing Theorem [Gabow & Westermann 1992; Lovász 1976]

**Main declarations**

- `TauCeti.ArrowSubgraph.clog_div_sq_add_two_le_three_mul_clog`, `TauCeti.ArrowSubgraph.clog_div_sq_two_mul_le`, `TauCeti.ArrowSubgraph.globalMinimumValue_undirectedListCutSize_le_length`
- `TauCeti.ArrowSubgraph.gabow_roundRobin_arborescencePacking`
- `TauCeti.ArrowSubgraph.gabow_arborescencePacking_parameter_steps`, `TauCeti.ArrowSubgraph.gabow_arborescencePacking_connectivity_steps`, `TauCeti.ArrowSubgraph.gabow_certified_packing_or_cut_dichotomy`, `TauCeti.ArrowSubgraph.gabow_directed_rootedEdgeConnectivity_wordRAM`, `TauCeti.ArrowSubgraph.gabow_undirected_threshold_wordRAM`, `TauCeti.ArrowSubgraph.gabow_undirected_globalMinCut_wordRAM`

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Gabow & Westermann 1992](https://doi.org/10.1007/bf01758774), *Forests, frames, and games: Algorithms for matroid sums and applications*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*


### Two-Assortment Robust Evaluation via Minimum-Cost Network Flows

`PaperLib.Combinatorics.Network.AssortmentFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/AssortmentFlow.lean) · 48 public theorems · 17 definitions · 1,475 lines

Exact combinatorial and network-flow reduction for worst-case revenue evaluation over ranking-based discrete choice models with two historical assortments `S₁, S₂`:

1. **Consistent choice pairs (`Optimization.twoAssortmentPairs`)**: acyclicity characterization, exact cardinality, and quadratic upper bounds.
2. **Dominance-closed assortments (`Optimization.twoAssortmentClosedAssortment`, `Optimization.twoAssortmentClosedFamily`)**: quadratic parametrization of all dominance-closed assortments containing the least alternative `a₀`.
3. **Twelve-case minimum consistent revenue (`Optimization.finsetMinOr`, `Optimization.twoAssortmentMinRev`)**: closed-form reachability evaluation of `ProbabilityTheory.minConsistentRevenue` for `M = 2` and range bounds.
4. **Canonical bipartite minimum-cost flow and tripartite comparison (`Optimization.TwoAssortmentVertex`, `Optimization.TwoAssortmentArc`, `Optimization.twoAssortmentTupleDistEquivExcessFlow`, `Optimization.exists_isMinCost_twoAssortmentFlow`, `Optimization.sInf_twoAssortmentRepairedTripartite_eq_sInf_excessFlow`, `Optimization.twoAssortmentLiteralTripartite_strictly_less_witness`)**: exact bijection with `TauCeti.ExcessFlow`, attainment and complementary-slack strong duality, equivalence with the repaired tripartite formulation, and a `Fin 4` strict-relaxation witness for the literal one.

**Public declarations** (extracted from source; the module docstring lists none)

`twoAssortmentPairs`, `twoAssortmentPairs_def`, `mem_twoAssortmentPairs`, `mem_twoAssortmentPairs_iff`, `mem_consistentChoiceTuples_two_iff`, `card_twoAssortmentPairs`, `card_twoAssortmentPairs_le`, `card_twoAssortmentPairs_le_sq`, `twoAssortmentClosedAssortment`, `twoAssortmentClosedAssortment_def`, `mem_twoAssortmentClosedAssortment`, `twoAssortmentClosedFamily`, `twoAssortmentClosedFamily_def`, `mem_twoAssortmentClosedFamily`, `mem_twoAssortmentClosedFamily_iff_isDominanceClosed`, `card_twoAssortmentClosedFamily_le`, `card_twoAssortmentClosedFamily_le_sq`, `finsetMinOr`, `finsetMinOr_def`, `finsetMinOr_eq_min_of_nonempty`, `finsetMinOr_empty`, `finsetMinOr_eq_of_empty`, `twoAssortmentMinRev`, `twoAssortmentMinRev_def`, `minConsistentRevenue_two_eq_twoAssortmentMinRev`, `twoAssortmentMinRev_nonneg`, `twoAssortmentMinRev_le_top`, `TwoAssortmentVertex`, `card_twoAssortmentVertex`, `card_twoAssortmentVertex_le`, `TwoAssortmentArc`, `TwoAssortmentArc_inl_inr`, `card_twoAssortmentArc_total`, `twoAssortmentFlowLower`, `twoAssortmentFlowLower_def`, `twoAssortmentFlowLower_apply`, `twoAssortmentFlowUpper`, `twoAssortmentFlowUpper_def`, `twoAssortmentFlowUpper_apply`, `twoAssortmentFlowDemand` …

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Orlin 1993](https://doi.org/10.1287/opre.41.2.338), *A Faster Strongly Polynomial Minimum Cost Flow Algorithm*; [Klein 1967](https://doi.org/10.1287/mnsc.14.3.205), *A Primal Method for Minimal Cost Flows with Applications to the Assignment and Transportation Problems*


### Balanced Weightings, Crossed Squares, and Flow Feasibility

`PaperLib.Combinatorics.Network.BalancedWeighting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/BalancedWeighting.lean) · 58 public theorems · 12 definitions · 936 lines

Given a binary relation `R : P → Q → Prop` between finite types `P` and `Q`, a *balanced weighting* with positive constants `a, b > 0` is a nonnegative matrix `w : P → Q → ℝ` supported on `R` whose row sums equal `a` and column sums equal `b`. Double counting forces `a * |P| = b * |Q|`, so when `P` and `Q` are nonempty any balanced weighting normalizes to constants `|Q|` and `|P|`.

**Main declarations**

- `Relation.crossedSquare`, `Relation.leftImage` API (`_def`, `_iff`, `_symm`, `symmetric_crossedSquare`).
- `Relation.IsBalancedWeighting`, `Relation.HasBalancedWeighting` API (`card_mul_eq`, `smul`, `smul_div`, `flip`, `isBalancedWeighting_iff_isEdgeSupportedCoupling`, `congr`).
- `Matrix.exists_eq_sum_perm_pos_of_mem_doublyStochastic`, `Matrix.exists_perm_subset_of_mem_doublyStochastic`, `Relation.exists_perm_of_doublyStochastic`: strictly positive Birkhoff decomposition and permutation support extraction.
- `Relation.exists_perm_crossedSquare_of_isBalancedWeighting`, `Relation.fiberWeight` API, `Relation.isBalancedWeighting_fiberWeight`, `Relation.hasBalancedWeighting_iff_exists_perm_crossedSquare`: equivalence between balanced weightings and crossed-square permutations.
- `TauCeti.WeightingVertex`, `TauCeti.WeightingArrow`, `TauCeti.weightingCap`, `TauCeti.weightingCap_isBalancedWeighting_of_flow`, `TauCeti.weightingFlow_of_isBalancedWeighting`, `TauCeti.card_mul_le_arrowSum_weightingCap`, `Relation.hasBalancedWeighting_iff_forall_card_le`, `Relation.hasBalancedWeighting_iff_exists_isEdgeSupportedCoupling`, `Relation.exists_isEdgeSupportedCoupling_card_iff_forall_card_le`: four-layer flow network and Hall-type criterion.
- `Relation.exFailRel`, `Relation.exFailRel_rows_nonempty`, `Relation.exFailRel_cols_nonempty`, `Relation.exFailRel_crossedSquare_nonempty`, `Relation.not_hasBalancedWeighting_exFailRel`, `Relation.not_exists_perm_crossedSquare_exFailRel`, `Relation.exPassRel`, `Relation.exPassWeight`, `Relation.isBalancedWeighting_exPassRel`, `Relation.exists_perm_crossedSquare_exPassRel`: concrete negative and positive benchmark witnesses.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*; [Sinkhorn & Knopp 1967](https://doi.org/10.2140/pjm.1967.21.343), *Concerning nonnegative matrices and doubly stochastic matrices*


### Bipartite Edge-Supported Couplings and Weighted Hall Duality

`PaperLib.Combinatorics.Network.BipartiteCoupling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/BipartiteCoupling.lean) · 32 public theorems · 4 definitions · 629 lines

This module develops nonnegative edge-supported couplings between weighted finite sets along a binary relation `R : α → β → Prop` and establishes the weighted Hall / supply--demand feasibility duality theorem with additive-subgroup integrality over arbitrary linearly ordered additive commutative groups, by reducing directly to Hoffman's prescribed-excess feasibility theorem (`TauCeti.ExcessFlow.exists_mem_of_forall_cut_zero`). It also provides the equal-marginal specialization for finite `SimpleGraph`s together with nontrivial positive and negative witnesses.

**Main declarations**

- `TauCeti.IsEdgeSupportedCoupling`, `TauCeti.isEdgeSupportedCoupling_def`, `TauCeti.isEdgeSupportedCoupling_iff`: nonnegative couplings supported on a binary relation `R` with prescribed left and right marginals.
- `TauCeti.IsEdgeSupportedCoupling.sum_left_eq_sum_right`, `TauCeti.IsEdgeSupportedCoupling.symm`, `TauCeti.IsEdgeSupportedCoupling.congr`, `TauCeti.IsEdgeSupportedCoupling.smul`, `TauCeti.IsEdgeSupportedCoupling.mul_left`, `TauCeti.IsEdgeSupportedCoupling.map`, `TauCeti.IsEdgeSupportedCoupling.sum_le_of_closed`: total-mass balance, transpose, equivalence transport, scaling, monotone homomorphism transport, and weak Hall duality.
- `TauCeti.exists_isEdgeSupportedCoupling_mem_iff`, `TauCeti.exists_isEdgeSupportedCoupling_iff`, `TauCeti.not_exists_isEdgeSupportedCoupling_iff`: weighted Hall / supply--demand coupling duality with additive-subgroup integrality and strict obstruction certificates.
- `SimpleGraph.exists_isEdgeSupportedCoupling_mem_iff`, `SimpleGraph.exists_isEdgeSupportedCoupling_iff`, `SimpleGraph.not_exists_isEdgeSupportedCoupling_iff`, `SimpleGraph.exists_isEdgeSupportedCoupling_iff_forall_biUnion_neighborFinset`: equal-marginal coupling characterizations on finite simple graphs.
- `TauCeti.exists_nontrivial_isEdgeSupportedCoupling_and_not`, `SimpleGraph.exists_isEdgeSupportedCoupling_top_fin_two`, `SimpleGraph.not_exists_isEdgeSupportedCoupling_path_fin_three`: nontrivial positive and negative witnesses on `Fin 2` and `Fin 3` over `ℤ`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*


### Bond Percolation, Network Reliability, Deletion-Contraction, and Bernstein Forms

`PaperLib.Combinatorics.Network.BondReliability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/BondReliability.lean) · 58 public theorems · 12 definitions · 1,063 lines

Finite-graph bond percolation reliability on arbitrary multigraphs `G : Graph α β`:

1. **Working subgraph & Bernoulli model**: `Graph.workingSubgraph`, `Graph.bernoulliEdgeMeasure`, `Graph.eventProb`, `Graph.bernoulliEdgeMeasure_real_eq_eventProb`, and probability rules.
2. **Reliability functionals & deletion-contraction**: `Graph.connProb`, `Graph.disconnProb`, `Graph.allTerminalRel`, `Graph.allTerminalUnrel`, `Graph.pairwiseUnrel`, `Graph.homEdgeProb`, and factoring over `G.deleteEdges {e₀.1}` and `G.contractEdges {e₀.1}`.
3. **Bernstein forms**: `Graph.bernsteinForm`, power-basis conversions, near-zero/near-one/global comparisons, and homogeneous reliability representations.
4. **Non-vacuity witnesses**: `K₂`, `B₂`, and crossing Bernstein forms.

**Public declarations** (extracted from source; the module docstring lists none)

`workingSubgraph`, `workingSubgraph_def`, `vertexSet_workingSubgraph`, `edgeSet_workingSubgraph`, `workingSubgraph_isLink`, `IsLink.workingSubgraph_isLink_iff`, `workingSubgraph_le`, `workingSubgraph_isSpanningSubgraph`, `workingSubgraph_mono`, `workingSubgraph_true`, `workingSubgraph_false`, `workingSubgraph_eq_deleteEdges`, `bernoulliEdgeMeasure`, `bernoulliEdgeMeasure_def`, `eventProb`, `eventProb_def`, `eventProb_eq_sum`, `eventProb_eq_tsum`, `bernoulliEdgeMeasure_real_eq_eventProb`, `eventProb_empty`, `eventProb_univ`, `eventProb_compl`, `eventProb_add_eventProb_compl`, `eventProb_union_disjoint`, `eventProb_nonneg`, `eventProb_le_one`, `eventProb_mono`, `connProb`, `connProb_def`, `disconnProb`, `disconnProb_def`, `disconnProb_eq_eventProb`, `allTerminalRel`, `allTerminalRel_def`, `allTerminalUnrel`, `allTerminalUnrel_def`, `allTerminalUnrel_eq_eventProb`, `pairwiseUnrel`, `pairwiseUnrel_def`, `homEdgeProb` …

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Bollobás 2001](https://doi.org/10.1017/cbo9780511814068), *Random Graphs*; [Provan & Ball 1983](https://doi.org/10.1137/0212053), *The Complexity of Counting Cuts and of Computing the Probability that a Graph is Connected*; [Boesch 1986](https://doi.org/10.1002/jgt.3190100311), *On unreliability polynomials and graph connectivity in reliable network synthesis*


### Branchings, Arborescences, and Vertex-Set Contraction Graphic Matroids

`PaperLib.Combinatorics.Network.Branching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/Branching.lean) · 68 public theorems · 11 definitions · 916 lines

This module develops directed branchings, head-sets, root-sets, arborescences, and vertex-subset contraction graphic matroids for finite arrow subsets `F : Finset (Σ u v, Q u v)` of an explicit directed arrow family `Q : V → V → Type*` (supporting parallel arrows, antiparallel arrows, and self-loops without losing arrow identities).

**Main declarations**

- `TauCeti.underlyingMultigraph`, `TauCeti.underlyingMultigraph_restrict`: canonical undirected multigraph on `Graph V (Σ u v, Q u v)` preserving parallel/antiparallel arrows and self-loops.
- `TauCeti.contractSetMap`, `TauCeti.contractVertexSet`, `TauCeti.contractedCycleMatroid`: vertex-subset contraction multigraph and its canonical graphic cycle matroid.
- `TauCeti.headSet`, `TauCeti.rootSet`, `TauCeti.IsBranching`, `TauCeti.IsArborescence`, `TauCeti.IsRootedArborescence`: branching and arborescence predicates and root/head invariants.
- `TauCeti.not_inc_of_notMem_headSet_of_notMem_rootSet`, `TauCeti.IsBranching.insert_of_mem_sdiff`: isolated-vertex characterization and branching augmentation preserving `Disjoint (rootSet B) U`.
- `TauCeti.IsBranching.exists_directed_walk_from_notMem_headSet`, `TauCeti.isRootedArborescence_iff_inDegree_and_reachable`, `TauCeti.isRootedArborescence_iff_inDegree_and_cut`: directed reachability in branchings and characterizations of rooted arborescences on finite vertex sets.
- `TauCeti.IsBranching.isTree_contractVertexSet`, `TauCeti.IsBranching.isSpanningTree_contractVertexSet`, `TauCeti.IsBranching.isBase_contractedCycleMatroid`: contracting `Finset.univ \ headSet B` turns any branching `B ⊆ F` into a spanning tree of `contractVertexSet F (univ \ headSet B)` and a base of `contractedCycleMatroid F (univ \ headSet B)`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Edmonds 1967](https://doi.org/10.6028/jres.071b.032), *Optimum branchings*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*


### Cut Counts, Posimodularity, Submodularity, and Single-Step Splitting Off

`PaperLib.Combinatorics.Network.CutSubmodularity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/CutSubmodularity.lean) · 29 public theorems · 3 definitions · 612 lines

This module defines multigraph cut counts (`Graph.cutCount`) and between-set edge counts (`Graph.betweenCount`), proves parity of cut counts in finite even multigraphs, establishes the posimodularity identity, posimodularity inequality, and submodularity inequality for `cutCount`, and introduces single-step loopless splitting off (`Graph.looplessSplitOff`) together with its vertex-set, looplessness, evenness, cut-count, induced-subgraph, and between-count invariants.

**Main declarations**

- `Graph.cutCount`, `Graph.cutCount_def`, `Graph.cutCount_empty`, `Graph.cutCount_vertexSet`, `Graph.cutCount_inter_vertexSet`, `Graph.cutCount_compl`, `Graph.cutCount_eq_edgeCutCapacity_one`, `Graph.even_cutCount_of_isEven`: cardinalities of multigraph edge cuts and their parity in finite even multigraphs.
- `Graph.betweenCount`, `Graph.betweenCount_def`, `Graph.betweenCount_comm`, `Graph.betweenCount_empty_left`, `Graph.betweenCount_empty_right`, `Graph.betweenCount_mono_left`, `Graph.betweenCount_mono_right`, `Graph.betweenCount_union_left`, `Graph.cutCount_eq_betweenCount`: between-set edge counts and their relation to cut counts.
- `Graph.cutCount_add_cutCount_eq_sdiff`, `Graph.cutCount_sdiff_add_cutCount_sdiff_le`, `Graph.cutCount_inter_add_cutCount_union_le`: posimodularity identity, posimodularity inequality, and submodularity of `cutCount`.
- `Graph.looplessSplitOff`, `Graph.looplessSplitOff_vertexSet`, `Graph.looplessSplitOff_loopless`, `Graph.looplessSplitOff_isEven`, `Graph.looplessSplitOff_cutCount_of_subset`, `Graph.looplessSplitOff_cutCount_le`, `Graph.looplessSplitOff_induce_eq`, `Graph.looplessSplitOff_betweenCount_ge`: single-step loopless splitting off and its structural and cut-counting properties.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*; [Frank 1992](https://doi.org/10.1137/0405003), *Augmenting Graphs to Meet Edge-Connectivity Requirements*


### Directed Immersions, Trails, Walk Splitting, Arrow Reversal, and Cut-Size Menger Duality

`PaperLib.Combinatorics.Network.DirectedImmersion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/DirectedImmersion.lean) · 150 public theorems · 25 definitions · 1,435 lines

Reusable directed-network infrastructure on arrow families `Q : V → V → Type*` (multidigraphs supporting parallel arcs, antiparallel arcs, and loops):

1. **Looplessness, trails, path incidence, arc order, and canonical splitting**: `IsLoopless`, `ArrowWalk.arrows_injective`, `ArrowWalk.IsTrail`, simple-path incidence lemmas, strict arc traversal order `ArrowWalk.ArcLt` (a strict total order on trail arcs with unique minima and maxima on nonempty finite subsets), and canonical walk splitting/trimming (`prefixBefore`, `prefixThrough`, `suffixAfter`, `suffixFrom`, `subwalkBetween`).
2. **Full arrow reversal (`ReverseHom`)**: `ReverseHom`, `reverseArrow`, `ArrowWalk.reverse`, and `arrowWalkReverseEquiv`.
3. **Directed immersions (`IsDirectedImmersion`, `HasDirectedImmersion`)**: walk substitution `ArrowWalk.subst`, trail/path/walk equivalences, reflexivity, transitivity, reversal duality, vertex-cardinality bounds, and out-degree and in-degree embeddings for loopless patterns.
4. **Arc-disjoint path connectivity and cut-size Menger duality**: `HasArcDisjointPaths`, `cutSize`, and `maxArcDisjointPaths`, with weak duality, cut-size Menger attainment, submodularity, reversal symmetry, immersion monotonicity, and nontrivial witnesses on `Fin 2` and `Fin 3`.

**Main declarations**

- `TauCeti.IsLoopless`, `TauCeti.ArrowWalk.arrows_injective`, `TauCeti.ArrowWalk.IsTrail`, `TauCeti.ArrowWalk.ArcLt`, `TauCeti.ArrowWalk.prefixBefore`, `TauCeti.ArrowWalk.prefixThrough`, `TauCeti.ArrowWalk.suffixAfter`, `TauCeti.ArrowWalk.suffixFrom`, `TauCeti.ArrowWalk.subwalkBetween`, `TauCeti.ArrowWalk.IsTrail.existsUnique_min_arcLt`, `TauCeti.ArrowWalk.IsTrail.existsUnique_max_arcLt`.
- `TauCeti.ReverseHom`, `TauCeti.reverseArrow`, `TauCeti.ArrowWalk.reverse`, `TauCeti.arrowWalkReverseEquiv`, `TauCeti.isLoopless_reverseHom_iff`.
- `TauCeti.ArrowWalk.subst`, `TauCeti.IsDirectedImmersion`, `TauCeti.HasDirectedImmersion`, `TauCeti.isDirectedImmersion_iff_exists_isPath`, `TauCeti.isDirectedImmersion_iff_exists_arrowWalk`, `TauCeti.hasDirectedImmersion_refl`, `TauCeti.HasDirectedImmersion.trans`, `TauCeti.hasDirectedImmersion_reverse_iff`, `TauCeti.IsDirectedImmersion.outArrowEmbedding`, `TauCeti.IsDirectedImmersion.inArrowEmbedding`.
- `TauCeti.HasArcDisjointPaths`, `TauCeti.cutSize`, `TauCeti.maxArcDisjointPaths`, `TauCeti.le_maxArcDisjointPaths_iff`, `TauCeti.maxArcDisjointPaths_le_cutSize`, `TauCeti.exists_cut_cutSize_eq_maxArcDisjointPaths`, `TauCeti.le_maxArcDisjointPaths_iff_forall_cutSize`, `TauCeti.maxArcDisjointPaths_reverse`.

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*; [Nash-Williams 1961](https://doi.org/10.1112/jlms/s1-36.1.445), *Edge-Disjoint Spanning Trees of Finite Graphs*


### Oriented Incidence Matrices, Directed Multigraph Laplacians, and Spectral Norm Bounds

`PaperLib.Combinatorics.Network.DirectedLaplacian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/DirectedLaplacian.lean) · 90 public theorems · 15 definitions · 873 lines

Flags: 1 formalization caveat

This module develops the matrix-analytic and combinatorial theory of finite directed multigraphs `(src tgt : E → V)` (allowing parallel arcs, antiparallel arcs, and self-loops unless excluded):

1. **Oriented incidence & scatter–gather**: `DirectedGraph.directedIncMatrix`, column/flow conservation, scatter–gather laws, and `SimpleGraph.blockIncidence` bridges.
2. **Degrees & Laplacians**: `DirectedGraph.directedInDegree`, `DirectedGraph.directedOutDegree`, `DirectedGraph.directedDegree`, `DirectedGraph.directedMaxDegree`, `DirectedGraph.directedPairEdgeCount`, and `DirectedGraph.directedLapMatrix` ($L = A A^\top$), with loopless entries and $2 d_{\max}$ bounds.
3. **Spectral & $\ell_2$ operator norms**: `DirectedGraph.directedMaxLapEigenvalue`, $\|A\|^2 = \|A A^\top\| = \lambda_{\max}(A A^\top) \le 2 d_{\max}$, $\|A\| \le \sqrt{2 d_{\max}}$, and Frobenius contraction for $F A^\top$.
4. **Quiver paths & unit flows**: `DirectedGraph.DirectedEdgeQuiver`, `DirectedGraph.unitPathFlow`, nonnegativity, length mass bounds, and telescoping divergence.
5. **Nontrivial & sharpness witnesses**: bidirected $2$-node multigraph ($\lambda_{\max} = 4$, $\|A\| = 2$), self-loop diagonal witness, and strongly connected directed $3$-cycle.

**Main declarations**

- `DirectedGraph.directedIncMatrix`, `DirectedGraph.directedInDegree`, `DirectedGraph.directedOutDegree`, `DirectedGraph.directedDegree`, `DirectedGraph.directedMaxDegree`, `DirectedGraph.directedPairEdgeCount`, `DirectedGraph.directedLapMatrix`, `DirectedGraph.directedMaxLapEigenvalue`, `DirectedGraph.l2_opNorm_directedIncMatrix_sq_eq_maxEigenvalue`, `DirectedGraph.l2_opNorm_directedIncMatrix_le`, `DirectedGraph.sum_sq_mul_directedIncMatrix_transpose_le_opNorm_sq`, `DirectedGraph.DirectedEdgeQuiver`, `DirectedGraph.unitPathFlow`, `DirectedGraph.directedIncMatrix_mulVec_unitPathFlow`, `DirectedGraph.directedMaxLapEigenvalue_bidirectedTwo`, `DirectedGraph.cycleThree_stronglyConnected`.

**Sources**: [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Chung 2005](https://doi.org/10.1007/s00026-005-0237-z), *Laplacians and the Cheeger Inequality for Directed Graphs*


### Minimum Adjacent Node Cuts via Vertex Triplication

`PaperLib.Combinatorics.Network.EdgeNodeCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/EdgeNodeCut.lean) · 64 public theorems · 19 definitions · 1,435 lines

This module develops the triplicated-vertex network reduction of minimum-cardinality adjacent edge-node cut pairs in finite directed graphs (`Digraph V` with `[Fintype V] [DecidableEq V]`) to minimum terminal cuts and maximum flows in `TauCeti`:

1. **In-boundary, out-boundary, and adjacent node-cut pairs (`namespace Digraph`)**:
- `Digraph.inBoundary`, `Digraph.outBoundary`: the inner and outer vertex boundaries of a subset `W : Finset V`, with membership, disjointness (`Digraph.disjoint_inBoundary_outBoundary`), converse complement dualities (`Digraph.inBoundary_compl_reverse`, `Digraph.outBoundary_compl_reverse`), and cardinality bounds.
- `Digraph.IsSeparatingBoundaryPair`: boundary-pair separation between `D` and `T` via `W`.
- `Digraph.IsAdjacentNodeCut`: adjacent edge-node cut pairs `(B, C)` hitting every directed walk from `D` to `T` at an arc `(u, v)` with `u ∈ C` and `v ∈ B`, together with the characterization `Digraph.isAdjacentNodeCut_iff_exists_isSeparatingBoundaryPair`, the minimum-cardinality predicate `Digraph.IsMinAdjacentNodeCut`, and automatic disjointness `Digraph.IsMinAdjacentNodeCut.disjoint`.
2. **Triplicated-vertex extended network (`Digraph.TriplicatedVertex`, `Digraph.TriplicatedHom`)**:
- `Digraph.TriplicatedVertex`: five-sector vertex space (`orig`, `outCopy`, `inCopy`, `source`, `sink`) of cardinality `3 * Fintype.card V + 2` (`Digraph.card_triplicatedVertex`, `Digraph.triplicatedVertexFinEquiv`).
- `Digraph.TriplicatedHom`: split input/output arcs, forward/backward structural arcs, and terminal arcs, with total arc count `Digraph.card_triplicatedHom` and 2-coloring walk parity (`Digraph.even_length_triplicatedHom_walk`, `Digraph.odd_length_vertices_triplicatedHom_walk`).
3. **Cut correspondence and max-flow / min-cut reduction**:
- `Digraph.triplicatedCap` (`ℕ`-valued, `1` on split arcs and `M` on structural arcs) and `Digraph.triplicatedECap` (`ℕ∞`-valued, `1` on split arcs and `⊤` on structural arcs), plus cut-extraction operators `Digraph.triplicatedCutOut` and `Digraph.triplicatedCutIn`.
- Exact cut-capacity decomposition (`Digraph.arrowSum_triplicatedWeight`), sub-threshold cut characterizations (`Digraph.isAdjacentNodeCut_of_arrowSum_triplicatedCap_lt`, `Digraph.isAdjacentNodeCut_of_arrowSum_triplicatedECap_lt_top`), converse cut construction (`Digraph.triplicatedCutOfSet`), minimum-cut reduction theorems (`Digraph.isMinAdjacentNodeCut_of_isMinimum_triplicatedCap`, `Digraph.isMinAdjacentNodeCut_of_isMinimum_triplicatedECap`), max-flow/min-cut attainment (`Digraph.exists_isMinAdjacentNodeCut_via_maxFlow`), and explicit witnesses on `Fin 3` and `Fin 4`.

**Main declarations**

- `Digraph.inBoundary`, `Digraph.outBoundary`, `Digraph.mem_inBoundary_iff`, `Digraph.mem_outBoundary_iff`, `Digraph.disjoint_inBoundary_outBoundary`, `Digraph.inBoundary_compl_reverse`, `Digraph.outBoundary_compl_reverse`
- `Digraph.IsSeparatingBoundaryPair`, `Digraph.IsAdjacentNodeCut`, `Digraph.isAdjacentNodeCut_iff_exists_isSeparatingBoundaryPair`, `Digraph.IsMinAdjacentNodeCut`, `Digraph.IsMinAdjacentNodeCut.disjoint`
- `Digraph.TriplicatedVertex`, `Digraph.card_triplicatedVertex`, `Digraph.triplicatedVertexFinEquiv`, `Digraph.TriplicatedHom`, `Digraph.card_triplicatedHom`, `Digraph.even_length_triplicatedHom_walk`, `Digraph.odd_length_vertices_triplicatedHom_walk`
- `Digraph.triplicatedCap`, `Digraph.triplicatedECap`, `Digraph.triplicatedCutOut`, `Digraph.triplicatedCutIn`, `Digraph.triplicatedCutOfSet`, `Digraph.isAdjacentNodeCut_of_arrowSum_triplicatedCap_lt`, `Digraph.isAdjacentNodeCut_of_arrowSum_triplicatedECap_lt_top`, `Digraph.isMinAdjacentNodeCut_of_isMinimum_triplicatedCap`, `Digraph.isMinAdjacentNodeCut_of_isMinimum_triplicatedECap`, `Digraph.exists_isMinAdjacentNodeCut_via_maxFlow`

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*


### Edmonds' Disjoint Arborescences Theorem and Lovász's Counterexample

`PaperLib.Combinatorics.Network.EdmondsArborescence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/EdmondsArborescence.lean) · 13 public theorems · 1 definitions · 578 lines

This module proves Lovász's (1976) rooted arborescence extraction step, Edmonds' (1973) Disjoint Arborescences Theorem in both local-connectivity and cut-in-degree forms (plus a three-way `List.TFAE`), the uniform-in-degree flame decomposition corollary, and Lovász's (1973) five-vertex flame counterexample refuting Robertson's conjecture on partial rooted branchings.

**Main declarations**

- `TauCeti.ArrowSubgraph.exists_mem_sdiff_and_mem_of_cutInDegree_lt`: if a subset `B ⊆ A` has strictly larger cut in-degree than `A`, some arrow leaves `A \ B` and enters `B`.
- `TauCeti.ArrowSubgraph.cutInDegree_sdiff_eq_of_disjoint_headSet`: removing a branching `B` preserves `cutInDegree` on every vertex set disjoint from `headSet B`.
- `TauCeti.ArrowSubgraph.isRootedArborescence_of_isBranching_headSet_eq_erase`: a branching on a finite vertex type whose head-set is `Finset.univ.erase r` is an arborescence rooted at `r`.
- `TauCeti.ArrowSubgraph.exists_isRootedArborescence_forall_le_localEdgeConn_sdiff`: Lovász's (1976) rooted arborescence extraction step reducing the uniform connectivity threshold `k ≥ 1` by `1`.
- `TauCeti.ArrowSubgraph.tfae_edmonds_disjoint_arborescences`, `TauCeti.ArrowSubgraph.exists_disjoint_isRootedArborescence_iff_forall_le_localEdgeConn`, `TauCeti.ArrowSubgraph.exists_disjoint_isRootedArborescence_iff_forall_le_cutInDegree`: Edmonds' Disjoint Arborescences Theorem in three-way `List.TFAE`, local-connectivity, and cut-in-degree forms.
- `TauCeti.ArrowSubgraph.exists_disjoint_isRootedArborescence_biUnion_eq`: uniform-in-degree flame decomposition corollary.
- `TauCeti.ArrowSubgraph.lovaszCounterexampleArcs`, `TauCeti.ArrowSubgraph.localEdgeConn_lovaszCounterexampleArcs`, `TauCeti.ArrowSubgraph.lovaszCounterexampleArcs_eq_inDegree`, `TauCeti.ArrowSubgraph.not_exists_robertson_branchings_lovaszCounterexampleArcs`: Lovász's five-vertex simple flame counterexample refuting Robertson's conjecture.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*; [Lovász 1973](https://doi.org/10.1016/0095-8956(73)90018-x), *Connectivity in digraphs*


### Flames, Lovász's Flame Theorem, Joó's Flame Greedoid, and Local Edge-Gammoids

`PaperLib.Combinatorics.Network.Flame` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/Flame.lean) · 62 public theorems · 7 definitions · 999 lines

This module develops directed flames, Lovász's flame theorem, Joó's flame greedoid theorem, and local edge-gammoids with their direct sum matroid on finite spanning arrow subsets `F : Finset (Σ u v, Q u v)` of an ambient arrow family `Q : V → V → Type*` (allowing parallel arcs, antiparallel arcs, and self-loops), extending `LocalConnectivity.lean` over `TauCeti.ArrowSubgraph`, `PaperLib.Greedoid.IsGreedoid`, and Mathlib `Matroid` / `Matroid.disjointSigma`.

**Main declarations**

- `IsFlame`, `IsMaximalFlame`, root-arc invariance (`localEdgeConn_sdiff_inArcs_root`, `IsFlame.sdiff_inArcs_root`, `IsMaximalFlame.union_subset_inArcs_root`), and cardinality identities (`card_eq_sum_erase_localEdgeConn_iff_isMaximalFlame_and_inDegree_root`).
- `IsFlame.insert_of_mem_maxTightSet`, `exists_insert_isFlame_of_localEdgeConn_lt`, `IsFlame.exists_superset_isMaximalFlame`, `exists_isMaximalFlame` (Lovász's flame theorem).
- `flameFamily`, `rootZeroFlameFamily`, `isGreedoid_flameFamily`, `isGreedoid_rootZeroFlameFamily`, base characterizations, and `not_hereditary_flameFamily` / `not_hereditary_rootZeroFlameFamily`.
- `lastArrow`, `localGammoid`, `localGammoid_indep_coe_iff_exists_paths`, `localGammoid_rank_eq`, `flameDirectSumMatroid`, `flameDirectSumMatroid_rank_eq`, `IsMaximalFlame.isBase_flameDirectSumMatroid`, `parallelTwoArcs_flame_and_gammoid_witness`.

**Sources**: [Korte, Lovász & Schrader 1991](https://doi.org/10.1007/978-3-642-58191-5), *Greedoids*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Lovász 1973](https://doi.org/10.1016/0095-8956(73)90018-x), *Connectivity in digraphs*; [Korte & Lovász 1983](https://doi.org/10.1007/bf02579192), *Structural properties of greedoids*


### Szeszlér's Flame Branching Decomposition Theorem

`PaperLib.Combinatorics.Network.FlameDecomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/FlameDecomposition.lean) · 6 public theorems · 1 definitions · 674 lines

This module proves Szeszlér's (2025) Flame Branching Decomposition Theorem on finite spanning arrow subsets `F : Finset (Σ u v, Q u v)` of an ambient directed arrow family `Q : V → V → Type*` (allowing parallel arcs, antiparallel arcs, and self-loops).

**Main declarations**

- `Combinatorics.Network.exists_isBranching_sdiff_isFlame`: Szeszlér's single-layer branching extraction step preserving flames and truncating local connectivity at `k`.
- `Combinatorics.Network.exists_chain_isBranching_sdiff_of_isFlame`: monotone flame chain and branching-difference decomposition of any root-zero flame.
- `Combinatorics.Network.exists_chain_isFlame_isBranching_sdiff`: Szeszlér's branching decomposition theorem for arbitrary finite arrow subsets `E` via a root-zero maximal flame.
- `Combinatorics.Network.exists_disjoint_isBranching_biUnion_eq_of_isFlame`: pairwise arrow-disjoint branching partition form for any root-zero flame.
- `Combinatorics.Network.lovaszCounterexampleArcs_szeszler_witness`, `Combinatorics.Network.parallelTwoArcs_szeszler_witness`: concrete decompositions on `lovaszCounterexampleArcs` (`Fin 5`, `m = 2`) and `parallelTwoArcs` (`Fin 2`, `m = 2`).

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Korte, Lovász & Schrader 1991](https://doi.org/10.1007/978-3-642-58191-5), *Greedoids*; [Lovász 1973](https://doi.org/10.1016/0095-8956(73)90018-x), *Connectivity in digraphs*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*


### Multicommodity Flow Congestion, Edge Expansion, and Multi-Way Flows

`PaperLib.Combinatorics.Network.FlowExpansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/FlowExpansion.lean) · 95 public theorems · 19 definitions · 1,470 lines

Flags: 2 formalization caveats

This module develops (under standard Lean axioms) multicommodity flow congestion and edge-isoperimetric lower bounds on finite simple graphs, together with a calculus of multi-way single-commodity flow (`MSF`) problems on explicit finite arrow families (`TauCeti.Assignment`):

1. **Multicommodity flows and the flow–expansion inequality**: unit-demand all-pairs multicommodity flows `SimpleGraph.IsMulticommodityFlow` on `G.toDigraph.AdjHom`, per-arc load `SimpleGraph.multicommodityArcLoad`, guarded maximum arc load `SimpleGraph.multicommodityMaxArcLoad`, normalized congestion `SimpleGraph.multicommodityCongestion`, and the flow–expansion inequality `SimpleGraph.one_div_two_mul_le_edgeIsoperimetric_of_isMulticommodityFlow` (`0 < ρ` and `1 / (2 * ρ) ≤ G.edgeIsoperimetric`).
2. **Multi-way single-commodity flows (`NetworkFlow.MSFProblem`, `NetworkFlow.IsMSF`)**: multi-way supply/demand problems `NetworkFlow.MSFProblem` with feasibility predicate `NetworkFlow.IsMSF`, four-region excess characterization `NetworkFlow.isMSF_iff_cases`, global surplus–demand balance `NetworkFlow.IsMSF.sum_surplus_eq_sum_demand`, sequential composition `NetworkFlow.MSFProblem.comp` / `NetworkFlow.IsMSF.add_of_comp`, finite superposition `NetworkFlow.MSFProblem.add` / `NetworkFlow.MSFProblem.finsetSum` / `NetworkFlow.IsMSF.add` / `NetworkFlow.IsMSF.sum`, net-supply/demand equivalence `NetworkFlow.MSFProblem.SameNet`, and mirror-image reversal `TauCeti.Assignment.symmRev` / `NetworkFlow.IsMSF.symmRev`.
3. **Matching transmission, embedding pushforward, and MSF-to-multicommodity decomposition**: uniform matching routing `NetworkFlow.matchingFlow` / `NetworkFlow.isMSF_matchingFlow`, simple-graph embedding pushforward `TauCeti.Assignment.pushforward` / `NetworkFlow.IsMSF.pushforward`, and path–cycle decomposition of a single-source unit-demand MSF into point-to-point commodity flows `NetworkFlow.IsMSF.exists_pointToPoint_le`, illustrated by explicit `Fin 3` and `Fin 4` witnesses.

**Main declarations**

- `SimpleGraph.IsMulticommodityFlow`, `SimpleGraph.multicommodityArcLoad`, `SimpleGraph.maxArcLoad`, `SimpleGraph.multicommodityMaxArcLoad`, `SimpleGraph.multicommodityCongestion`, `SimpleGraph.one_div_two_mul_le_edgeIsoperimetric_of_isMulticommodityFlow`
- `NetworkFlow.MSFProblem`, `NetworkFlow.IsMSF`, `NetworkFlow.isMSF_iff_cases`, `NetworkFlow.IsMSF.sum_surplus_eq_sum_demand`, `NetworkFlow.MSFProblem.comp`, `NetworkFlow.IsMSF.add_of_comp`, `NetworkFlow.MSFProblem.add`, `NetworkFlow.MSFProblem.finsetSum`, `NetworkFlow.IsMSF.add`, `NetworkFlow.IsMSF.sum`, `NetworkFlow.MSFProblem.SameNet`, `NetworkFlow.IsMSF.congr_sameNet`
- `SimpleGraph.adjHomSymmEquiv`, `TauCeti.Assignment.symmRev`, `NetworkFlow.MSFProblem.rev`, `NetworkFlow.IsMSF.symmRev`, `SimpleGraph.maxArcLoad_symmRev`, `SimpleGraph.multicommodityMaxArcLoad_symmRev`
- `NetworkFlow.matchingFlow`, `NetworkFlow.isMSF_matchingFlow`, `TauCeti.Assignment.pushforward`, `NetworkFlow.MSFProblem.map`, `NetworkFlow.IsMSF.pushforward`, `SimpleGraph.maxArcLoad_pushforward_le`, `SimpleGraph.sum_pushforward_apply_le`, `NetworkFlow.IsMSF.exists_pointToPoint_le`
- `SimpleGraph.exists_isMulticommodityFlow_complete_fin_three`, `NetworkFlow.exists_msf_comp_witness_fin_four`

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Linial, London & Rabinovich 1995](https://doi.org/10.1007/bf01200757), *The geometry of graphs and some of its algorithmic applications*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*


### The Lindström–Gessel–Viennot Lemma and Subset-Determinant Expansions

`PaperLib.Combinatorics.Network.GesselViennot` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/GesselViennot.lean) · 62 public theorems · 18 definitions · 1,223 lines

This module formalizes the weighted **Lindström–Gessel–Viennot (LGV) Lemma** on finite directed acyclic networks (`TauCeti.ArrowWalk` over `@TauCeti.Quiver.IsAcyclic V ⟨Q⟩`, with specializations to `Digraph.IsAcyclic` via `Digraph.AdjHom`) together with the principal-minor expansion of `det (1 + M)`:

1. Multiplicative path weights (`TauCeti.pathWeight`), walk finiteness (`TauCeti.arrowWalkFinset`), total path weights (`TauCeti.totalPathWeight`), and unique vertex splitting (`TauCeti.splitPrefix`, `TauCeti.splitSuffix`, `TauCeti.arrowWalk_comp_inj_of_isAcyclic`).
2. Vertex-disjoint path tuples (`TauCeti.PathTuple`, `TauCeti.IsNonIntersecting`), unique first collisions (`TauCeti.IsFirstCollision`), and the sign-reversing weight-preserving involution `TauCeti.lgvInvolution` (`TauCeti.lgvInvolution_involutive`).
3. The Lindström–Gessel–Viennot determinant formula (`TauCeti.det_totalPathWeight_eq_sum_nonIntersecting`, `_id`, `Digraph` bridges), the subset determinant expansion `Matrix.det_one_add_eq_sum_submatrix` and its subset LGV corollaries, and concrete `Fin 4` diamond and bottleneck witnesses.

**Main declarations**

- `TauCeti.pathWeight`, `TauCeti.arrowWalkFinset`, `TauCeti.totalPathWeight`, `TauCeti.pathWeightMatrix`, `TauCeti.AreVertexDisjoint`, `TauCeti.PathTuple`, `TauCeti.pathTupleWeight`, `TauCeti.IsNonIntersecting`, `TauCeti.nonIntersectingFinset`
- `TauCeti.swapPathTails`, `TauCeti.IsFirstCollision`, `TauCeti.lgvInvolution`, `TauCeti.lgvInvolution_involutive`, `TauCeti.pathTupleWeight_lgvInvolution`, `TauCeti.sign_lgvInvolution_of_not_isNonIntersecting`
- `TauCeti.det_totalPathWeight_eq_sum_nonIntersecting`, `TauCeti.det_totalPathWeight_eq_sum_nonIntersecting_id`, `Matrix.det_one_add_eq_sum_submatrix`, `Matrix.det_add_one_eq_sum_submatrix`, `TauCeti.det_one_add_totalPathWeight_eq_sum_subset_nonIntersecting`, `TauCeti.det_one_add_totalPathWeight_eq_sum_subset_nonIntersecting_id`, `Digraph.IsAcyclic.det_totalPathWeight_eq_sum_nonIntersecting`, `Digraph.IsAcyclic.det_totalPathWeight_eq_sum_nonIntersecting_id`

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*; [Lindström 1973](https://doi.org/10.1112/blms/5.1.85), *On the Vector Representations of Induced Matroids*


### Global Minimum Cuts, Queyranne's Pendent-Pair Theorem, and Stoer--Wagner Orderings

`PaperLib.Combinatorics.Network.GlobalMinCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/GlobalMinCut.lean) · 80 public theorems · 14 definitions · 1,020 lines

Global minimum cuts for set functions and undirected pair-cut capacities on finite vertex sets, extending `TauCeti.Order.Lattice.Submodular`, `TauCeti.Combinatorics.SimpleGraph.Connectivity.PairCutCapacity`, and `TauCeti.Combinatorics.Network.MinimumCut`.

**Main declarations**

- `TauCeti.IsGlobalCut`, `TauCeti.IsGlobalMinimum`, `TauCeti.globalMinimumValue`, `TauCeti.exists_ne_anchor_pairMinimumValue_eq_globalMinimumValue`, `TauCeti.TerminalCut.IsCutTree.exists_edgeSide_isGlobalMinimum`
- `TauCeti.expandContracted`, `TauCeti.restrictContracted`, `TauCeti.expandContractedOrderIso`, `TauCeti.contractSet`, `TauCeti.contractPairWeight`, `TauCeti.pairCutCapacity_contractPairWeight`, `TauCeti.globalMinimumValue_eq_min_pairMinimumValue_contractSet`
- `TauCeti.orderingPrefix`, `TauCeti.IsQueyranneOrdering`, `TauCeti.exists_isQueyranneOrdering`, `TauCeti.IsMaxAdjacencyOrdering`, `TauCeti.exists_isMaxAdjacencyOrdering`, `TauCeti.IsQueyranneOrdering.prefix_add_singleton_le`, `TauCeti.IsQueyranneOrdering.isMinimum_singleton_last`, `TauCeti.isQueyranneOrdering_pairCutCapacity_iff_isMaxAdjacencyOrdering`, `TauCeti.IsMaxAdjacencyOrdering.globalMinimumValue_pairCutCapacity_eq_min`

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Queyranne 1998](https://doi.org/10.1007/bf01585863), *Minimizing symmetric submodular functions*; [Nagamochi & Ibaraki 1992](https://doi.org/10.1137/0405004), *Computing Edge-Connectivity in Multigraphs and Capacitated Graphs*


### Converse Arc Duality, Tail-Sets, and In-Arborescences

`PaperLib.Combinatorics.Network.InArborescence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/InArborescence.lean) · 51 public theorems · 12 definitions · 713 lines

This module develops converse arrow-family duality (`Combinatorics.Network.ReverseHom`, `Combinatorics.Network.reverseArc`, `Combinatorics.Network.reverseArcs`), vertex tail-sets (`Combinatorics.Network.tailSet`), walk reversal (`Combinatorics.Network.reverseRestrictedWalk`, `Combinatorics.Network.reverseRestrictedWalkEquiv`), underlying-multigraph isomorphism under arc reversal (`Combinatorics.Network.underlyingMultigraphReverseIso`), and directed in-branchings and in-arborescences (`Combinatorics.Network.IsInBranching`, `Combinatorics.Network.IsInArborescence`, `Combinatorics.Network.IsRootedInArborescence`) for finite arrow subsets `B : Finset (Σ u v, Q u v)` of an explicit arrow family `Q : V → V → Type v`.

**Main declarations**

- `Combinatorics.Network.ReverseHom`, `Combinatorics.Network.reverseArc`, `Combinatorics.Network.reverseArcs`, `Combinatorics.Network.tailSet`: converse arrow family, involutive arc reversal, finite subset reversal without `[DecidableEq]`, and vertex tail-sets.
- `Combinatorics.Network.inDegree_reverseArcs_eq_outDegree`, `Combinatorics.Network.outDegree_reverseArcs_eq_inDegree`, `Combinatorics.Network.headSet_reverseArcs`, `Combinatorics.Network.tailSet_reverseArcs`: reversal laws swapping in-degrees with out-degrees and head-sets with tail-sets.
- `Combinatorics.Network.reverseRestrictedWalk`, `Combinatorics.Network.unreverseRestrictedWalk`, `Combinatorics.Network.reverseRestrictedWalkEquiv`, `Combinatorics.Network.directedReachable_iff_nonempty_restrictWalk`, `Combinatorics.Network.directedReachable_reverseArcs_iff`: length-preserving walk reversal and directed reachability duality.
- `Combinatorics.Network.underlyingMultigraphReverseIso`, `Combinatorics.Network.isForest_underlyingMultigraph_reverseArcs_iff`, `Combinatorics.Network.connected_underlyingMultigraph_reverseArcs_iff`, `Combinatorics.Network.isTree_underlyingMultigraph_reverseArcs_iff`, `Combinatorics.Network.isTree_underlyingMultigraph_of_isArborescence`: multigraph isomorphism under arc reversal, forest/connectedness/tree invariance, and tree property of arborescences.
- `Combinatorics.Network.IsInBranching`, `Combinatorics.Network.IsInArborescence`, `Combinatorics.Network.IsRootedInArborescence`, `Combinatorics.Network.isRootedInArborescence_iff_outDegree_and_reachable`: in-branching, in-arborescence, and rooted in-arborescence predicates with converse equivalences and out-degree characterizations.
- `Combinatorics.Network.exists_nontrivial_inArborescence_witness`: concrete `[Nontrivial]` positive and negative witnesses on `Fin 3` with parallel arcs (`Fin 2`).

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Edmonds 1967](https://doi.org/10.6028/jres.071b.032), *Optimum branchings*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*


### Integer Maximum Flows and Minimum Cuts on Directed Multigraphs

`PaperLib.Combinatorics.Network.IntegerMaxFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/IntegerMaxFlow.lean) · 36 public theorems · 16 definitions · 727 lines

Flags: 1 formalization caveat

This module develops integer-valued $s$-$t$ network flows on finite `DirectedMultigraph`s with natural-number arc capacities, bridging the concrete multigraph interface of `DirectedMultigraphBridge` with the quiver-flow theory of `TauCeti.Combinatorics.Network`.

**Main definitions**

- `DirectedMultigraph.cutArcs`: the finset of arcs from a vertex set `P` to a vertex set `Q`.
- `DirectedMultigraph.cutWeightSum`: total arc weight across `D.cutArcs P Q`.
- `DirectedMultigraph.inflow`, `DirectedMultigraph.outflow`: total incoming and outgoing arc weights at a vertex.
- `DirectedMultigraph.IsIntFlow`: integer-valued $s$-$t$ flow predicate (`f e ≤ cap e` and flow conservation at every vertex `v ≠ s, t`).
- `DirectedMultigraph.intFlowValue`: net flow leaving the source `s`.
- `DirectedMultigraph.ResidualEdge`, `DirectedMultigraph.residualMultidigraph`: the residual directed multigraph of an integer flow `f` with respect to capacities `cap`.
- `DirectedMultigraph.IsIntFlow.toBoundedFlow`, `DirectedMultigraph.ofBoundedFlow`: value-preserving conversions between `IsIntFlow` and `TauCeti.BoundedFlow` over `ℤ`.

**Main results**

- `DirectedMultigraph.IsIntFlow.value_eq_sink`: net flow leaving `s` equals net flow entering `t`.
- `DirectedMultigraph.cutWeightSum_sub_rev`: cut divergence identity over any vertex set `S`.
- `DirectedMultigraph.IsIntFlow.value_eq_cut_sub`: flow value equals forward minus backward flow across any $s$-$t$ cut.
- `DirectedMultigraph.IsIntFlow.value_le_cutCapacity`: weak max-flow min-cut duality.
- `DirectedMultigraph.IsIntFlow.value_eq_cutCapacity_iff`: complementary slackness at an $s$-$t$ cut.
- `DirectedMultigraph.residualMultidigraph_reaches_iff_positiveReachable`: reachability in `D.residualMultidigraph cap f` coincides with `TauCeti.PositiveReachable` on the residual capacity assignment.
- `DirectedMultigraph.IsIntFlow.exists_strictly_larger_of_residual_reaches`, `DirectedMultigraph.IsIntFlow.isMax_and_exists_cut_of_not_residual_reaches`, `DirectedMultigraph.IsIntFlow.tfae_isMaximum`: augmenting-path characterization of maximum integer flows.
- `DirectedMultigraph.exists_intFlow_eq_cutCapacity`, `DirectedMultigraph.maxFlow_eq_minCut`: integral max-flow min-cut theorem on finite directed multigraphs (proved under standard Lean axioms).

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*


### Integral Convex Hull of Single-Commodity Flow Polytopes

`PaperLib.Combinatorics.Network.IntegralConvexHull` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/IntegralConvexHull.lean) · 18 public theorems · 7 definitions · 1,135 lines

Given an explicit finite directed multigraph `Q : V → V → Type v` on a finite vertex type `V`, a real arrow assignment `x : TauCeti.Assignment Q ℝ`, and an integer excess vector `b : V → ℤ`, consider the set `Combinatorics.Network.integralRoundingSet x b` of integer-valued assignments `y : TauCeti.Assignment Q ℝ` having the same excess `b` and lying arrowwise between `⌊x e⌋` and `⌈x e⌉`. Its real convex hull `Combinatorics.Network.integralRoundingHull x b` is the integral rounding polytope anchored at `x`.

**Main declarations**

- `Combinatorics.Network.integralRoundingSet`, `Combinatorics.Network.integralRoundingSet_def`, `Combinatorics.Network.mem_integralRoundingSet_iff`, `Combinatorics.Network.integralRoundingSet_mono`: the set of bounded integer roundings of `x` with excess `b`, its characterization, and monotonicity under nested floor-ceiling intervals.
- `Combinatorics.Network.nonneg_of_mem_integralRoundingSet`, `Combinatorics.Network.mem_Icc_of_mem_integralRoundingSet`: preservation of nonnegativity and integer interval bounds on integral roundings.
- `Combinatorics.Network.integralRoundingHull`, `Combinatorics.Network.integralRoundingHull_def`, `Combinatorics.Network.mem_integralRoundingHull_iff`, `Combinatorics.Network.integralRoundingSet_subset_integralRoundingHull`, `Combinatorics.Network.convex_integralRoundingHull`, `Combinatorics.Network.excessAt_eq_of_mem_integralRoundingHull`: the real convex hull of bounded integral roundings and its basic properties.
- `Combinatorics.Network.mem_convexHull_int_rounding_of_excessAt_eq`, `Combinatorics.Network.mem_integralRoundingHull_self_iff`, `Combinatorics.Network.exists_convex_comb_int_rounding_of_excessAt_eq`: membership of any real assignment with integer excess in its integral rounding hull and explicit finite convex combination decomposition into integer assignments.
- `Combinatorics.Network.mem_convexHull_int_rounding_of_nonneg`, `Combinatorics.Network.exists_convex_comb_int_rounding_of_nonneg`, `Combinatorics.Network.exists_convex_comb_int_rounding_mem_Icc`: nonnegative and integer-interval-bounded specializations for flow polytopes.
- `Combinatorics.Network.exists_nontrivial_integralRoundingHull`, `Combinatorics.Network.exists_not_mem_integralRoundingHull_nonint_excess`: nontrivial positive and negative witnesses on `Fin 2`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Grünbaum 2003](https://doi.org/10.1007/978-1-4613-0019-9), *Convex Polytopes*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*


### Nash-Williams' Two-Laminar-Family Rounding Lemma

`PaperLib.Combinatorics.Network.LaminarRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/LaminarRounding.lean) · 13 public theorems · 9 definitions · 784 lines

Given a finite ground set `S` and two finite laminar families `𝒜` and `ℬ` of subsets of `S`, Nash-Williams' laminar rounding principle guarantees for every positive integer divisor `n > 0` a subset `U ⊆ S` whose intersection size `(U ∩ W).card` lies between `⌊|W| / n⌋` and `⌈|W| / n⌉` for every `W ∈ 𝒜 ∪ ℬ`. Although `𝒜 ∪ ℬ` need not be laminar, each normalized laminar family forms a rooted inclusion hierarchy whose parent-child and leaf-element partitions turn the uniform fractional assignment `1 / n` into a rational circulation on `𝒜' ⊕ ℬ'`; applying integer circulation rounding (`TauCeti.exists_integerRounding_isCirculation`) yields the desired subset `U`.

**Main declarations**

- `Finset.IsLaminar`, `Finset.isLaminar_def`, `Finset.isLaminar_iff`, `Finset.IsLaminar.mono`, `Finset.isLaminar_empty`, `Finset.isLaminar_singleton`, `Finset.IsLaminar.insert_superset`, `Finset.IsLaminar.erase`: laminar families of finite sets and their basic closure properties.
- `Finset.exists_subset_floor_le_card_inter_le_ceil`, `Finset.exists_subset_approx_div_real_of_isLaminar`, `Finset.exists_subset_div_le_card_inter_le_ceil_nat_of_isLaminar`: Nash-Williams' two-laminar-family rounding theorem in rational floor-ceiling, real floor-ceiling, and natural integer-division forms.
- `Finset.exists_card_inter_eq_one_two_laminar_fin_four`, `Finset.not_exists_subset_three_laminar_fin_three`, `Finset.not_exists_subset_floor_ceil_three_laminar_fin_three`: positive `2 × 2` grid witness on `Fin 4` (where `𝒜 ∪ ℬ` is non-laminar) and sharpness witnesses on `Fin 3` showing that simultaneous rounding fails for three laminar families.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Nash-Williams 1961](https://doi.org/10.1112/jlms/s1-36.1.445), *Edge-Disjoint Spanning Trees of Finite Graphs*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*


### Layered Flows and Path Decomposition

`PaperLib.Combinatorics.Network.LayeredFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/LayeredFlow.lean) · 18 public theorems · 4 definitions · 562 lines

A *layered flow* of depth `k` on a finite vertex type `α` is a step-indexed nonnegative real edge-weight function `w : Fin k → α → α → ℝ` satisfying flow conservation at every intermediate layer: for each step `j : Fin k` with `j.val + 1 < k` and every vertex `v : α`, the total incoming weight `∑ u, w j u v` equals the total outgoing weight `∑ x, w ⟨j.val + 1, hj⟩ v x`.

**Main declarations**

- `Combinatorics.Network.IsLayeredFlow`, `Combinatorics.Network.isLayeredFlow_def`, `Combinatorics.Network.isLayeredFlow_iff`, `Combinatorics.Network.IsLayeredFlow.nonneg`, `Combinatorics.Network.IsLayeredFlow.balance`, `Combinatorics.Network.isLayeredFlow_zero`: the layered flow predicate and its basic API.
- `Combinatorics.Network.layeredFlowTotal`, `Combinatorics.Network.layeredFlowTotal_def`, `Combinatorics.Network.IsLayeredFlow.layeredFlowTotal_eq`, `Combinatorics.Network.IsLayeredFlow.layeredFlowTotal_nonneg`, `Combinatorics.Network.IsLayeredFlow.eq_zero_of_layeredFlowTotal_eq_zero`: layer totals, layer invariance, nonnegativity, and vanishing characterization.
- `Combinatorics.Network.IsLayeredFlow.exists_pos_path`: existence of a positive-support path when the total flow is strictly positive.
- `Combinatorics.Network.IsLayeredFlow.exists_path_decomposition`: exact finite path decomposition of any layered flow of positive depth into positively weighted positive-support paths.
- `Combinatorics.Network.sum_mul_pathLength_eq_sum_mul_weight`, `Combinatorics.Network.IsLayeredFlow.exists_pos_path_length_le`, `Combinatorics.Network.IsLayeredFlow.exists_pos_path_length_le_of_total_eq_one`: weighted path-length identity and averaging corollaries.
- `Combinatorics.Network.exists_nontrivial_isLayeredFlow`, `Combinatorics.Network.exists_not_isLayeredFlow_balance`, `Combinatorics.Network.exists_not_isLayeredFlow_nonneg`: nontrivial positive and negative witnesses on `Fin 2`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*


### Local Rooted Edge-Connectivity, Tight Sets, and Uncrossing on Arrow Families

`PaperLib.Combinatorics.Network.LocalConnectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/LocalConnectivity.lean) · 162 public theorems · 21 definitions · 1,377 lines

This module develops local rooted edge-connectivity, tight vertex sets, extremal tight sets, Lovász's uncrossing lemmas, arc-deletion and arc-insertion criteria, sink deletion, and acyclicity for finite spanning arrow subsets `F : Finset (Σ u v, Q u v)` of an arbitrary ambient arrow family `Q : V → V → Type*` (allowing parallel arcs, antiparallel arcs, and self-loops).

**Main declarations**

- `restrictHom`, `finite_restrictHom`, `arrowIncl`, `mapWalkOfSubset`: restricted arrow family and walk transport along arrow subset inclusion.
- `inArcs`, `outArcs`, `inDegree`, `outDegree`, `cutInArcs`, `cutInDegree`: incoming, outgoing, and entering-cut arc sets and degrees, with `cutInDegree_eq_arrowSum`, `cutInDegree_eq_arrowSum_int`, and `isSubmodular_cutInDegree`.
- `localEdgeConn`: local rooted edge-connectivity `λ_F(r, v)`, defined via `TauCeti.TerminalCut.pairMinimumValue (cutInDegree F) v r`, with Menger characterizations (`card_le_localEdgeConn_of_paths`, `exists_paths_eq_localEdgeConn`, `le_localEdgeConn_iff_exists_paths`) and unit-capacity flow characterizations (`val_le_localEdgeConn`, `exists_flow_val_eq_localEdgeConn`, `isMaximum_iff_val_eq_localEdgeConn`, `val_lt_localEdgeConn_iff_positiveReachable`).
- `IsTightSet`, `minTightSet`, `maxTightSet`: `v`-tight vertex sets and their unique smallest and largest members `T^F_v` and `M^F_v`, with Lovász's uncrossing lemmas (`IsTightSet.inter_of_mem`, `IsTightSet.union_of_mem`, `maxTightSet_subset_of_mem`, `minTightSet_subset_of_mem`).
- `notMem_cutInArcs_minTightSet_iff`, `mem_minTightSet_iff_forall_isTightSet_notMem_cutInArcs`, `localEdgeConn_erase_eq_iff_forall_isTightSet`, `mem_minTightSet_iff_forall_localEdgeConn_erase_eq`, `tfae_mem_minTightSet`, `localEdgeConn_insert_eq_add_one_iff`, `localEdgeConn_insert_eq_add_one_of_mem_maxTightSet`: arc-deletion and arc-insertion criteria.
- `deleteVertex`, `IsSink`, `IsAcyclic`, `IsSink.localEdgeConn_deleteVertex_eq`, `IsAcyclic.exists_isSink`, `IsAcyclic.exists_isSink_ne_or_isSink_root`, `IsAcyclic.exists_isSink_mem_or_isSink_root`: sink deletion and acyclicity.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*; [Lovász 1973](https://doi.org/10.1016/0095-8956(73)90018-x), *Connectivity in digraphs*


### Near-Equality in Ordered Floor Rings, Peeling Arithmetic, and Rational Matrix Rounding

`PaperLib.Combinatorics.Network.MatrixRounding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/MatrixRounding.lean) · 25 public theorems · 5 definitions · 663 lines

This module formalizes the asymmetric near-equality relation `a ≈ b` (`⌊b⌋ ≤ a ≤ ⌈b⌉`) on linearly ordered floor rings (`FloorRing.ApproxEq`), its algebraic, order, scaling, and field-cast properties, the single-element linear and quadratic peeling lemmas governing inductive vertex detachments, and the simultaneous entry, row-sum, column-sum, and total-sum integer-rounding theorem for finite rational matrices via circulation rounding on a four-layer directed network.

**Main declarations**

- Near-equality & basic API: `FloorRing.ApproxEq`, `FloorRing.approxEq_def`, `FloorRing.approxEq_iff`, `FloorRing.approxEq_self`, `FloorRing.intCast_approxEq_iff`, `FloorRing.approxEq_intCast_iff`, `FloorRing.approxEq_intCast_self`, `FloorRing.intCast_approxEq_intCast_iff`, `FloorRing.ApproxEq.trans`, `FloorRing.le_of_intCast_le_of_approxEq`, `FloorRing.le_of_approxEq_of_le_intCast`.
- Non-symmetry, field casts & positive-integer scaling: `FloorRing.approxEq_one_one_half_rat_and_not_symm`, `FloorRing.approxEq_one_one_half_real_and_not_symm`, `FloorRing.approxEq_ratCast_iff`, `FloorRing.ApproxEq.div_natCast`, `FloorRing.intCast_approxEq_div_iff`.
- Single-element peeling arithmetic: `FloorRing.approxEq_peel_step`, `FloorRing.approxEq_pair_peel_cross`, `FloorRing.approxEq_pair_peel_rem`, `FloorRing.eq_of_approxEq_pair_peel_one`.
- Rational matrix integer rounding & `Fin 2 × Fin 3` benchmark: `Matrix.exists_int_approxEq_row_col_sum`, `Matrix.exists_nat_le_approxEq_row_col_sum`, `Matrix.exists_fin_two_three_rounding_benchmark`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Bacharach 1966](https://doi.org/10.1287/mnsc.12.9.732), *Matrix Rounding Problems*; [Gale 1957](https://doi.org/10.2140/pjm.1957.7.1073), *A theorem on flows in networks*


### Minimum-Cost Flows, Klein's Cycle Criterion, and Complementary Slackness

`PaperLib.Combinatorics.Network.MinCostFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/MinCostFlow.lean) · 57 public theorems · 15 definitions · 1,025 lines

Optimality, LP strong duality, cyclic-subgroup integrality, successive shortest-path augmentation, and value-profile slope convexity for minimum-cost prescribed-excess assignments, circulations, and terminal flows (`TauCeti.Assignment`, `TauCeti.ExcessFlow`, `TauCeti.BoundedFlow`, `TauCeti.Flow`).

**Main declarations**

- `TauCeti.ExcessFlow.IsMinCost`, `TauCeti.IsMinCostCirculation`, `TauCeti.BoundedFlow.IsMinCost`, `TauCeti.Flow.IsMinCost`, `TauCeti.ExcessFlow.klein_isMinCost_tfae`.
- `TauCeti.IsComplementarySlack`, `TauCeti.ExcessFlow.tfae_isMinCost`, `TauCeti.minCostDualObjective`, `TauCeti.minCostDualObjective_eq_assignmentCost_iff_isComplementarySlack`.
- `TauCeti.ExcessFlow.exists_isMinCost_mem_zmultiples`, `TauCeti.ExcessFlow.exists_int_isMinCost`, `TauCeti.BoundedFlow.isComplementarySlack_update_walkAssignment`, `TauCeti.BoundedFlow.exists_shortest_augmenting_path_potential`, `TauCeti.BoundedFlow.slope_mono_of_isMinCost`, `TauCeti.Flow.slope_mono_of_isMinCost`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Klein 1967](https://doi.org/10.1287/mnsc.14.3.205), *A Primal Method for Minimal Cost Flows with Applications to the Assignment and Transportation Problems*; [Orlin 1993](https://doi.org/10.1287/opre.41.2.338), *A Faster Strongly Polynomial Minimum Cost Flow Algorithm*


### Multi-Commodity Flows, Path–Arc Equivalence, and Shortest-Path Completion

`PaperLib.Combinatorics.Network.MultiCommodity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/MultiCommodity.lean) · 82 public theorems · 15 definitions · 967 lines

Flags: 1 formalization caveat

This module develops multi-commodity flow infrastructure on explicit arrow families (`TauCeti.Assignment`, `TauCeti.ArrowWalk`), connecting simple directed paths, vertex inflow and outflow calculus, multi-commodity path-to-arc projection and arc-to-path decomposition, and shortest-path completion of weighted arrow families via `Quiver.shortestPathDist`.

**Main declarations**

- `TauCeti.SimplePath`, `TauCeti.SimplePath.nil`, `TauCeti.SimplePath.single`, `TauCeti.finite_simplePath`, `TauCeti.instFiniteSimplePath`, `TauCeti.simplePathFinset`.
- `TauCeti.inflowAt`, `TauCeti.outflowAt`, `TauCeti.excessAt_eq_inflowAt_sub_outflowAt`, `TauCeti.inflowAt_walkAssignment_of_isPath`, `TauCeti.inflowAt_walkAssignment_source_of_isPath`, `TauCeti.outflowAt_walkAssignment_of_isPath`, `TauCeti.outflowAt_walkAssignment_target_of_isPath`.
- `TauCeti.totalArcFlow`, `TauCeti.transshipmentLoad`, `TauCeti.pathFlowToArc`, `TauCeti.pathTransshipmentLoad`, `TauCeti.transshipmentLoad_pathFlowToArc`, `TauCeti.assignmentCost_pathFlowToArc`, `TauCeti.sum_nodeCost_inflowAt_pathFlowToArc`, `TauCeti.exists_pathFlow_of_arcFlow`, `TauCeti.exists_pathFlow_of_arcFlow_le_totalArcFlow_and_transshipmentLoad`.
- `TauCeti.shortestPathCompletion`, `TauCeti.shortestPathCompletion_triangle`, `TauCeti.shortestPathCost`, `TauCeti.coe_shortestPathCost_of_nonempty`, `TauCeti.shortestPathCost_triangle`, `TauCeti.shortestPathCost_le_walkCost`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*; [Linial, London & Rabinovich 1995](https://doi.org/10.1007/bf01200757), *The geometry of graphs and some of its algorithmic applications*


### Acyclic Digraph Neumann Series, Transfer Matrices, and Symbolic LGV Nonvanishing

`PaperLib.Combinatorics.Network.NeumannInvertible` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/NeumannInvertible.lean) · 94 public theorems · 9 definitions · 1,455 lines

This module develops the finite Neumann series, transfer-matrix path expansion, and symbolic Lindström–Gessel–Viennot (LGV) nonvanishing and generic rank theory on finite directed acyclic graphs (`Digraph V` with `Digraph.IsAcyclic`):

1. **Matrix support and weighted adjacency matrices (`Digraph.IsSupportedOn`, `Digraph.weightedAdjMatrix`)**: support closure under matrix operations, transposition (`D.reverse`), monotonicity, and maps; exact length-`k` walk-weight expansion of `J ^ k` over semirings (`Digraph.pow_apply_eq_sum_finsetWalkLength`) and its reversed-arc transpose counterpart.
2. **Acyclic nilpotency and finite Neumann series (`Digraph.IsAcyclic`)**: vanishing of `J ^ k` for `k ≥ Fintype.card V` (`pow_card_eq_zero_of_isSupportedOn`), nilpotency, finite Neumann series `(1 - J) * ∑ k ∈ Finset.range (Fintype.card V), J ^ k = 1`, unit determinant `(1 - J).det = 1`, explicit matrix inverse `(1 - J)⁻¹`, and entrywise equality with `TauCeti.totalPathWeight` in forward and reversed-arc conventions.
3. **Symbolic transfer matrices and symbolic LGV nonvanishing**: symbolic arc-weight matrix `Digraph.symbolicAdj D R` over `MvPolynomial (V × V) R`, transfer inverse `Digraph.symbolicTransfer D R := (1 - D.symbolicAdj R)⁻¹`, monomial uniqueness (`Digraph.eq_of_pathTupleMonomial_eq`), coefficient extraction, symbolic LGV nonvanishing (`det_submatrix_symbolicTransfer_ne_zero_iff`), maximal generic rank over `FractionRing (MvPolynomial (V × V) K)`, valuation nonvanishing (`MvPolynomial.exists_eval_ne_zero` and positive real realizations), and specialization to `Matrix.edmondsMatrix`.
4. **Non-vacuity and sharpness witnesses**: `Fin 4` diamond witness, `Fin 4` bottleneck obstruction, and `Fin 3` cyclic sharpness witness.

**Main declarations**

- `Digraph.IsSupportedOn`, `Digraph.weightedAdjMatrix`, `Digraph.pow_apply_eq_sum_finsetWalkLength`, `Digraph.pow_apply_eq_sum_finsetWalkLength_of_reverse`
- `Digraph.IsAcyclic.pow_card_eq_zero_of_isSupportedOn`, `Digraph.IsAcyclic.isNilpotent_of_isSupportedOn`, `Digraph.IsAcyclic.det_one_sub_eq_one`, `Digraph.IsAcyclic.inv_one_sub_eq_sum_pow`, `Digraph.IsAcyclic.inv_one_sub_apply_eq_totalPathWeight`, `Digraph.IsAcyclic.inv_one_sub_apply_eq_totalPathWeight_of_reverse`
- `Digraph.symbolicAdj`, `Digraph.symbolicTransfer`, `Digraph.arrowWalkMonomial`, `Digraph.pathTupleMonomial`, `Digraph.eq_of_pathTupleMonomial_eq`, `Digraph.IsAcyclic.coeff_det_submatrix_symbolicTransfer_of_isNonIntersecting`, `Digraph.IsAcyclic.det_submatrix_symbolicTransfer_ne_zero_iff`, `Digraph.IsAcyclic.det_submatrix_inv_one_sub_transpose_symbolicAdj_ne_zero_iff`
- `MvPolynomial.exists_eval_ne_zero`, `MvPolynomial.exists_eval_ne_zero_mem_pi`, `Matrix.rank_eq_card_rows_of_submatrix_det_ne_zero`, `Matrix.exists_submatrix_col_det_ne_zero_of_rank_eq_card_rows`, `Digraph.IsAcyclic.rank_submatrix_symbolicTransfer_eq_iff`, `Digraph.IsAcyclic.exists_pos_weightedAdjMatrix_det_submatrix_ne_zero_real`, `Digraph.bipartiteDigraph`, `Digraph.submatrix_bipartiteDigraph_symbolicTransfer_map_eq_edmondsMatrix`

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Brouwer & Haemers 2011](https://doi.org/10.1007/978-1-4614-1939-6), *Spectra of Graphs*; [Gessel & Viennot 1985](https://doi.org/10.1016/0001-8708(85)90121-5), *Binomial determinants, paths, and hook length formulae*; [Lindström 1973](https://doi.org/10.1112/blms/5.1.85), *On the Vector Representations of Induced Matroids*


### Parametric Minimum Cuts and Picard's Maximum-Weight Closure Duality

`PaperLib.Combinatorics.Network.ParametricCut` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/ParametricCut.lean) · 81 public theorems · 13 definitions · 994 lines

Topkis submodular dominance and cross-parameter uncrossing for terminal-cut families, Gallo–Grigoriadis–Tarjan (GGT) monotone parametric networks, concavity of affine-parametric minimum-cut value functions, and Picard's reduction of maximum-weight closures to minimum cuts.

**Main declarations**

- `TauCeti.TerminalCut.HasSubmodularDominance`, `TauCeti.TerminalCut.HasStrictSubmodularDominance`, `TauCeti.TerminalCut.IsMinimum.uncross_of_hasSubmodularDominance`, `TauCeti.TerminalCut.smallest_subset_of_hasSubmodularDominance`, `TauCeti.TerminalCut.largest_subset_of_hasSubmodularDominance`, `TauCeti.TerminalCut.IsMinimum.subset_of_hasStrictSubmodularDominance`, `TauCeti.TerminalCut.ncard_range_smallest_le`, `TauCeti.TerminalCut.minimumValue_affine_concave`: dominance, uncrossing, monotone extremal cuts, chain bounds, and affine value concavity.
- `TauCeti.IsGGTParametricCapacity`, `TauCeti.IsGGTParametricCapacity.isSubmodular_arrowSum`, `TauCeti.IsGGTParametricCapacity.hasSubmodularDominance`, `TauCeti.IsGGTParametricCapacity.smallest_subset`, `TauCeti.IsGGTParametricCapacity.largest_subset`, `TauCeti.IsGGTParametricCapacity.ncard_range_smallest_le`: GGT parametric capacity families.
- `TauCeti.IsClosedSet`, `TauCeti.closureWeight`, `TauCeti.posWeightSum`, `TauCeti.maxClosureWeight`, `TauCeti.picardCapacity`, `TauCeti.arrowSum_picardCapacity`, `TauCeti.isClosedSet_toLeft_of_isMinimum_picardCapacity`, `TauCeti.closureWeight_le_toLeft_of_isMinimum_picardCapacity`, `TauCeti.isMinimum_picardCapacity_insert_inr_false`, `TauCeti.maxClosureWeight_eq_posWeightSum_sub_minimumValue`: Picard closure–minimum-cut duality.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Topkis 1978](https://doi.org/10.1287/opre.26.2.305), *Minimizing a Submodular Function on a Lattice*; [Picard & Queyranne 1982](https://doi.org/10.1007/bf01581031), *On the structure of all minimum cuts in a network and applications*


### Vertex Partitions, Cut-Crossing Parity, and Interflow–Interdemand Bounds

`PaperLib.Combinatorics.Network.PartitionFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/PartitionFlow.lean) · 44 public theorems · 6 definitions · 1,059 lines

This module develops cut-crossing counts for directed walks (`TauCeti.ArrowWalk`), two-partition parity and single-crossing characterizations, partition cut flows (`Combinatorics.Network.cutFlow`), and inter-partition multi-commodity demands (`Combinatorics.Network.interPartitionDemand`) on explicit arrow families `Q : V → V → Type*` (`TauCeti.Assignment`, `TauCeti.SimplePath`, `TauCeti.pathFlowToArc`, `TauCeti.totalArcFlow`).

**Main declarations**

- `Combinatorics.Network.cutCrossings`, `Combinatorics.Network.cutCrossings_def`, `Combinatorics.Network.cutCrossings_nil`, `Combinatorics.Network.cutCrossings_cons`, `Combinatorics.Network.cutCrossings_comp`, `Combinatorics.Network.cutCrossings_eq_zero_iff`, `Combinatorics.Network.cutCrossings_ge_ite`, `Combinatorics.Network.cutCrossings_eq_one_iff`.
- `Combinatorics.Network.twoPartition_cutCrossings_mod_two`, `Combinatorics.Network.twoPartition_even_cutCrossings_sub`, `Combinatorics.Network.twoPartition_cutCrossings_eq_one_iff`, `Combinatorics.Network.twoPartition_cutCrossings_eq_ite_iff`, `Combinatorics.Network.exists_sublist_three_vertices_iff_exists_comp`.
- `Combinatorics.Network.cutFlow`, `Combinatorics.Network.cutFlow_def`, `Combinatorics.Network.cutFlow_zero`, `Combinatorics.Network.cutFlow_add`, `Combinatorics.Network.cutFlow_sum`, `Combinatorics.Network.cutFlow_nonneg`, `Combinatorics.Network.cutFlow_mono`, `Combinatorics.Network.cutFlow_single`, `Combinatorics.Network.cutFlow_walkAssignment`, `Combinatorics.Network.cutFlow_totalArcFlow`, `Combinatorics.Network.cutFlow_pathFlowToArc_single`, `Combinatorics.Network.cutFlow_pathFlowToArc`, `Combinatorics.Network.cutFlow_pathFlowToArc_mul`.
- `Combinatorics.Network.interPartitionDemand`, `Combinatorics.Network.interPartitionDemand_def`, `Combinatorics.Network.interPartitionDemand_eq_sum_ite`, `Combinatorics.Network.interPartitionDemand_zero`, `Combinatorics.Network.interPartitionDemand_add`, `Combinatorics.Network.interPartitionDemand_nonneg`, `Combinatorics.Network.interPartitionDemand_mono`.
- `Combinatorics.Network.interPartitionDemand_le_cutFlow_pathFlowToArc`, `Combinatorics.Network.interPartitionDemand_le_cutFlow_totalArcFlow`, `Combinatorics.Network.cutFlow_pathFlowToArc_sub_interPartitionDemand_eq`, `Combinatorics.Network.cutFlow_pathFlowToArc_sub_interPartitionDemand_eq_mul`, `Combinatorics.Network.twoPartition_cutFlow_pathFlowToArc_sub_interPartitionDemand_eq_two_smul`, `Combinatorics.Network.cutFlow_pathFlowToArc_eq_interPartitionDemand_iff`, `Combinatorics.Network.twoPartition_cutFlow_pathFlowToArc_eq_interPartitionDemand_iff`.
- `Combinatorics.Network.exists_nontrivial_twoPartition_equal_fin4`, `Combinatorics.Network.exists_nontrivial_twoPartition_reentry_fin4`, `Combinatorics.Network.exists_nontrivial_threePartition_fin3`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Linial, London & Rabinovich 1995](https://doi.org/10.1007/bf01200757), *The geometry of graphs and some of its algorithmic applications*; [Ford & Fulkerson 1956](https://doi.org/10.4153/cjm-1956-045-5), *Maximal Flow Through a Network*


### Arrow Cost Pairings, Coboundary Potentials, Tensions, and Minty's Painting Lemma

`PaperLib.Combinatorics.Network.Potential` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/Potential.lean) · 99 public theorems · 19 definitions · 990 lines

This module develops bilinear module cost pairings between arrow assignments and arrow costs, walk and residual cost calculus, node potentials, coboundary differences, reduced costs, the discrete Stokes coboundary--excess identity, the exact zero-cycle characterization of tensions on residual walks, and Minty's three-color arc-painting dichotomy on explicit arrow families (`TauCeti.Assignment`, `TauCeti.ResidualHom`, `TauCeti.ArrowWalk`).

**Main declarations**

- `TauCeti.assignmentCost`, `TauCeti.walkCost`, `TauCeti.residualCost`, `TauCeti.assignmentCost_walkAssignment`, `TauCeti.assignmentCost_residualNet`, `TauCeti.assignmentCost_residualUpdate`.
- `TauCeti.potentialDiff`, `TauCeti.Assignment.reducedCost`, `TauCeti.assignmentCost_potentialDiff`, `TauCeti.assignmentCost_reducedCost`, `TauCeti.isCirculation_iff_forall_assignmentCost_potentialDiff_eq_zero`.
- `TauCeti.IsTension`, `TauCeti.ResidualHom.symm`, `TauCeti.ArrowWalk.reverseResidual`, `TauCeti.ArrowWalk.exists_closed_split_of_not_isPath`, `TauCeti.isTension_iff_forall_closed_residual_walkCost_eq_zero`, `TauCeti.isTension_tfae`.
- `TauCeti.MintyColor`, `TauCeti.IsMintyCompatibleStep`, `TauCeti.MintyCompatibleHom`, `TauCeti.HasMintyCycle`, `TauCeti.IsMintyCut`, `TauCeti.HasMintyCut`, `TauCeti.hasMintyCycle_xor_hasMintyCut`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Minty 1960](https://doi.org/10.1098/rspa.1960.0144), *Monotone networks*; [Klein 1967](https://doi.org/10.1287/mnsc.14.3.205), *A Primal Method for Minimal Cost Flows with Applications to the Assignment and Transportation Problems*


### Pym's Linking Theorem for Directed Walks and Directed Multigraphs

`PaperLib.Combinatorics.Network.PymLinking` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/PymLinking.lean) · 49 public theorems · 15 definitions · 1,441 lines

This module establishes **Pym's Linking Theorem (1969)** on arbitrary (possibly infinite or uncountable) vertex types and arrow families without finiteness assumptions:

1. **Set-paths, prefix–suffix splitting, and gluing on `TauCeti.ArrowWalk`**: `ArrowWalk.IsSetPath A B p` formalizes directed `A`–`B` paths with no internal vertices in `A ∪ B`, together with constructive prefix–suffix decomposition (`ArrowWalk.prefixAt`, `ArrowWalk.suffixAt`, `ArrowWalk.exists_eq_comp_at`) and gluing theorems (`ArrowWalk.IsPath.comp_of_inter_eq`, `ArrowWalk.IsSetPath.comp_of_inter_eq`, `ArrowWalk.IsSetPath.prefixAt_comp_suffixAt`).
2. **Vertex-disjoint linking (`Combinatorics.Network.exists_pym_linking`)**: given two families of pairwise vertex-disjoint `A`–`B` set-paths `P₁` and `P₂` with `Disjoint A B`, Knaster–Tarski's least fixed point `OrderHom.lfp` on the complete lattice of prefix/suffix cutpoint tuples constructs a pairwise vertex-disjoint family `R` of `A`–`B` set-paths covering all initial vertices of `P₁` and all terminal vertices of `P₂` while drawing endpoints only from those of `P₁` and `P₂`. An unrestricted `IsPath`-only variant `Combinatorics.Network.exists_pym_linking_isPath` is also provided.
3. **Edge-disjoint rooted linking (`DirectedMultigraph.exists_edgeDisjoint_pym_linking`)**: separating direct `r`–`v` edges from non-direct edges and passing to the line digraph on non-direct edges yields the edge-disjoint `r`–`v` linking theorem for any `r`-rooted `DirectedMultigraph V E`.
4. **Non-vacuity, separation, and sharpness witnesses**: an infinite `ℕ`-shift graph producing a perfect matching `ℕ ≃ ℕ`, a strict separation witness where `Set.range a` strictly exceeds `Set.range a₁`, and a negative witness showing `IsSetPath` cannot be dropped when internal `A`-vertices are allowed.

**Main declarations**

- `TauCeti.ArrowWalk.IsSetPath`, `TauCeti.ArrowWalk.isSetPath_def`, `TauCeti.ArrowWalk.isSetPath_iff`, `TauCeti.ArrowWalk.IsSetPath.eq_start_of_mem_left`, `TauCeti.ArrowWalk.IsSetPath.eq_end_of_mem_right`, `TauCeti.ArrowWalk.IsSetPath.start_ne_end`
- `TauCeti.ArrowWalk.castStart`, `TauCeti.ArrowWalk.prefixAt`, `TauCeti.ArrowWalk.suffixAt`, `TauCeti.ArrowWalk.exists_eq_comp_at`, `TauCeti.ArrowWalk.IsPath.comp_of_inter_eq`, `TauCeti.ArrowWalk.IsSetPath.comp_of_inter_eq`, `TauCeti.ArrowWalk.IsSetPath.prefixAt_comp_suffixAt`
- `Combinatorics.Network.exists_pym_linking_isPath`, `Combinatorics.Network.exists_pym_linking`
- `DirectedMultigraph.IsRooted`, `DirectedMultigraph.isRooted_def`, `DirectedMultigraph.isRooted_iff`, `DirectedMultigraph.ArrowHom`, `DirectedMultigraph.walkEdges`, `DirectedMultigraph.exists_edgeDisjoint_pym_linking`
- `Combinatorics.Network.exists_bijection_nat_shift_pym_linking`, `Combinatorics.Network.exists_range_ssubset_pym_linking`, `Combinatorics.Network.not_exists_isSetPath_linking_of_mem_A_interior`

**Sources**: [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Pym 1969](https://doi.org/10.1112/jlms/s1-44.1.542), *The Linking of Sets in Graphs*


### Series–Parallel Digraphs and SP-Tree Decompositions

`PaperLib.Combinatorics.Network.SeriesParallel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/SeriesParallel.lean) · 102 public theorems · 20 definitions · 985 lines

Flags: 1 formalization caveat

Edge-version two-terminal series–parallel directed multigraphs represented over an explicit arrow family `Q : V → V → Type v` via binary decomposition trees (`SPTree`). Every well-formed `sp`-tree encodes an acyclic two-terminal subdigraph `(V_ω, E_ω)` with distinct start and end terminals `(u_ω, v_ω)`, inner vertices `V_ω^\circ = V_ω \ {u_ω, v_ω}`, disjoint arrow decompositions across sibling subtrees, and binary position addressing (`IsPos`, `node`, `allPos`).

**Main declarations**

- `Combinatorics.Network.SPNodeKind`, `Combinatorics.Network.SPTree`: inductive `sp`-tree nodes (`leaf` / `q`, `series` / `s`, `parallel` / `p`), terminals (`startNode`, `endNode`), vertex sets, inner vertices, arrow sets, and restriction of `TauCeti.Assignment`.
- `Combinatorics.Network.SPTree.IsWellFormed`, `Combinatorics.Network.SPTree.IsSPDecompFor`, `Combinatorics.Network.IsSeriesParallelDigraph`: well-formed `sp`-decompositions and edge-version series–parallel digraph predicate.
- `Combinatorics.Network.SPTree.IsPos`, `Combinatorics.Network.SPTree.node`, `Combinatorics.Network.SPTree.allPos`, `Combinatorics.Network.SPTree.nodeFinset`: binary tree positions (`List Bool`), subtree addressing, boundary isolation, and incomparable-subtree disjointness.
- `Combinatorics.Network.exists_nontrivial_isSeriesParallelDigraph`: nontrivial diamond witness.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Duffin 1965](https://doi.org/10.1016/0022-247x(65)90125-3), *Topology of series-parallel networks*; [Monma & Sidney 1979](https://doi.org/10.1287/moor.4.3.215), *Sequencing with Series-Parallel Precedence Constraints*


### Vertex Splitting of Series–Parallel Decompositions

`PaperLib.Combinatorics.Network.SeriesParallelSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/SeriesParallelSplit.lean) · 12 public theorems · 2 definitions · 491 lines

Lifting an `sp`-tree decomposition `t` over `(V, Q)` to a well-formed `sp`-tree `t.split` and full split tree `t.splitFull` over `(V × Bool, TauCeti.SplitHom Q)` by inserting entrance, exit, and internal series-junction split arcs `(m, false) → (m, true)`.

**Main declarations**

- `Combinatorics.Network.SPTree.split`: subtree-level vertex-splitting lift replacing leaves by `original` arcs and inserting split arcs at series junctions.
- `Combinatorics.Network.SPTree.splitFull`: full vertex-split `sp`-tree wrapping `t.split` with the entrance and exit terminal split arcs.
- `Combinatorics.Network.SPTree.IsWellFormed.split`, `Combinatorics.Network.SPTree.IsWellFormed.splitFull`, `Combinatorics.Network.SPTree.IsSPDecompFor.splitFull`: preservation of well-formedness and full series–parallel decompositions under vertex splitting.
- `Combinatorics.Network.SPTree.exists_pos_split_of_isPos`, `Combinatorics.Network.SPTree.exists_pos_splitFull_of_isPos`: subtree correspondence inside `t.split` and `t.splitFull`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Duffin 1965](https://doi.org/10.1016/0022-247x(65)90125-3), *Topology of series-parallel networks*; [Monma & Sidney 1979](https://doi.org/10.1287/moor.4.3.215), *Sequencing with Series-Parallel Precedence Constraints*


### Walks, Acyclicity, Cut Localization, and Excess Identities in SP-Digraphs

`PaperLib.Combinatorics.Network.SeriesParallelWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/SeriesParallelWalk.lean) · 23 public theorems · 3 definitions · 623 lines

Directed walk localization (`WalkIn`), acyclicity, terminal reachability, minimal-depth terminal cut properties for walks crossing a subtree boundary, finite inner-vertex excess conservation, and the negative `2`-cycle witness for `SPTree` decompositions.

**Main declarations**

- `Combinatorics.Network.SPTree.WalkIn`: predicate stating that every arrow of a `TauCeti.ArrowWalk` belongs to an arrow set `S`.
- `Combinatorics.Network.SPTree.IsWellFormed.no_cycle_walkIn`, `Combinatorics.Network.SPTree.IsSPDecompFor.no_cycle`: every closed walk in a well-formed `sp`-tree has length `0`, and every series–parallel digraph is acyclic.
- `Combinatorics.Network.SPTree.IsWellFormed.reachable_from_startNode`, `Combinatorics.Network.SPTree.IsWellFormed.reachable_to_endNode`: terminal reachability within any well-formed `sp`-subtree.
- `Combinatorics.Network.SPTree.IsWellFormed.exists_mem_vertices_of_min_startNode`, `Combinatorics.Network.SPTree.IsWellFormed.exists_mem_vertices_of_min_endNode`: minimal-depth terminal cut localization for walks entering or leaving a subtree vertex set.
- `Combinatorics.Network.SPTree.innerFinset`, `Combinatorics.Network.SPTree.IsWellFormed.excessAt_restrict_of_mem_innerVertices`, `Combinatorics.Network.SPTree.IsWellFormed.outflowAt_sub_inflowAt_eq_sum_innerFinset`: inner-vertex excess conservation on finite series–parallel digraphs.
- `Combinatorics.Network.exists_not_isSeriesParallelDigraph_cycle`: directed `2`-cycle negative witness.

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Duffin 1965](https://doi.org/10.1016/0022-247x(65)90125-3), *Topology of series-parallel networks*; [Monma & Sidney 1979](https://doi.org/10.1287/moor.4.3.215), *Sequencing with Series-Parallel Precedence Constraints*


### Unique Directed Walks and Spanning Arborescence Extraction

`PaperLib.Combinatorics.Network.SpanningArborescence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/SpanningArborescence.lean) · 21 public theorems · 4 definitions · 511 lines

This module proves directed acyclicity, walk simplicity, and walk uniqueness for branchings and in-branchings on arbitrary (not necessarily a priori finite) vertex types `V : Type u`, obtains unique simple directed walk characterizations of rooted arborescences and rooted in-arborescences (`Combinatorics.Network.isRootedArborescence_iff_forall_unique_walk`, `Combinatorics.Network.isRootedInArborescence_iff_forall_unique_walk`), and derives automatic vertex finiteness and spanning arborescence / in-arborescence extraction from reachability hypotheses (`Combinatorics.Network.exists_subset_isRootedArborescence_of_forall_directedReachable`, `Combinatorics.Network.exists_subset_isRootedInArborescence_of_forall_directedReachable`).

**Main declarations**

- `Combinatorics.Network.isAcyclic_of_isBranching`, `Combinatorics.Network.IsInBranching.isAcyclic`, `Combinatorics.Network.isPath_of_isBranching`, `Combinatorics.Network.IsInBranching.isPath`, `Combinatorics.Network.restrictedWalk_eq_of_isBranching`, `Combinatorics.Network.IsInBranching.restrictedWalk_eq`: directed acyclicity, walk simplicity, and walk uniqueness in branchings and in-branchings without finiteness assumptions on `V`.
- `Combinatorics.Network.unique_walk_of_isRootedArborescence`, `Combinatorics.Network.rootedArborescenceWalk`, `Combinatorics.Network.rootedArborescenceWalk_eq`, `Combinatorics.Network.rootedArborescenceWalk_root`, `Combinatorics.Network.isPath_rootedArborescenceWalk`, `Combinatorics.Network.isRootedArborescence_iff_forall_unique_walk`: canonical unique simple directed walks and unique-walk characterization of rooted arborescences.
- `Combinatorics.Network.IsRootedInArborescence.unique_walk`, `Combinatorics.Network.IsRootedInArborescence.walk`, `Combinatorics.Network.IsRootedInArborescence.walk_eq`, `Combinatorics.Network.IsRootedInArborescence.walk_root`, `Combinatorics.Network.IsRootedInArborescence.isPath_walk`, `Combinatorics.Network.isRootedInArborescence_iff_forall_unique_walk`: dual unique simple directed walks and unique-walk characterization of rooted in-arborescences.
- `Combinatorics.Network.finite_of_forall_directedReachable_from`, `Combinatorics.Network.finite_of_forall_directedReachable_to`, `Combinatorics.Network.exists_subset_isRootedArborescence_of_forall_directedReachable`, `Combinatorics.Network.exists_subset_isRootedInArborescence_of_forall_directedReachable`: automatic vertex finiteness and spanning arborescence / in-arborescence extraction.
- `Combinatorics.Network.exists_nontrivial_spanningArborescence_witness`: concrete `[Nontrivial]` extraction, unique-walk, and non-extraction witness on `Fin 3` with parallel arcs (`Fin 2`).

**Sources**: [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Edmonds 1967](https://doi.org/10.6028/jres.071b.032), *Optimum branchings*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*


### Lovász's Splitting-Off Theorem and Refined Splitting Off in Even Multigraphs

`PaperLib.Combinatorics.Network.SplittingOff` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/SplittingOff.lean) · 17 public theorems · 2 definitions · 1,450 lines

Flags: 1 formalization caveat

This module develops local minimum cut values (`Graph.localMinCut`) for finite multigraphs, proves Lovász's admissible splitting-off pair theorem via submodularity and strict posimodularity of `x`-tight vertex subsets (`Graph.IsXTight`), and establishes the refined splitting-off theorem (`Graph.exists_refinedSplitOff` and `Graph.exists_refinedSplitOff_connected`) eliminating a vertex `x` in a finite loopless even multigraph while preserving all pairwise local minimum cuts, pairwise local edge reachabilities, global connectivity, global minimum cut value, and the induced subgraph on a vertex subset `S ⊆ V(G) \ {x}` satisfying `2 * G.betweenCount {x} S < G.cutCount {x}`.

**Main declarations**

- `Graph.localMinCut`, `Graph.localMinCut_def`, `Graph.localMinCut_self`, `Graph.localMinCut_comm`, `Graph.localMinCut_le_cutCount`, `Graph.exists_cut_eq_localMinCut`, `Graph.even_localMinCut_of_isEven`, `Graph.localMinCut_eq_edgeReachability`, `Graph.minCutValue_le_localMinCut`, `Graph.connected_iff_forall_one_le_localMinCut`: unit-capacity local minimum cut values and their bridge to `Graph.edgeReachability` and `Graph.minCutValue`.
- `Graph.IsXTight`, `Graph.isXTight_def`, `Graph.IsXTight.two_mul_betweenCount_le`, `Graph.IsXTight.union_of_mem`, `Graph.looplessSplitOff_localMinCut_le`, `Graph.looplessSplitOff_cutCount_singleton_self`, `Graph.looplessSplitOff_betweenCount_singleton_self`, `Graph.looplessSplitOff_betweenCount_singleton_zero`, `Graph.exists_looplessSplitOff_localMinCut_eq`, `Graph.exists_looplessSplitOff_outside_localMinCut_eq`: `x`-tight sets, uncrossing, single-step cut invariants, and Lovász's admissible pair theorem.
- `Graph.exists_refinedSplitOff`, `Graph.exists_completeSplitOff_empty`, `Graph.exists_refinedSplitOff_connected`: complete vertex elimination by iterated loopless splitting off preserving pairwise local minimum cuts, pairwise edge reachability, global minimum cut lower bounds, and `G.induce S`.
- `Graph.complete_fin_five_refinedSplitOff_witness`, `Graph.banana_fin_two_sharpness`, `Graph.complete_fin_four_not_isEven_sharpness`, `Graph.complete_fin_five_betweenCount_sharpness`: positive witness on `K_5` and sharpness witnesses on a 2-vertex banana, `K_4`, and `K_5`.

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Lovász 1976](https://doi.org/10.1016/0095-8956(76)90049-6), *On two minimax theorems in graph*; [Frank 1992](https://doi.org/10.1137/0405003), *Augmenting Graphs to Meet Edge-Connectivity Requirements*


### Karger's Tree-Packing Bound for Approximate Minimum Cuts

`PaperLib.Combinatorics.Network.TreePackingCuts` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/TreePackingCuts.lean) · 34 public theorems · 4 definitions · 1,197 lines

Flags: 1 formalization caveat

This module establishes Karger's tree-packing polynomial bound on the number of `α`-approximate global minimum cuts in a finite connected multigraph `G : Graph α β`:

1. **Multigraph Edge Doubling (`Graph.doubleEdges`)**: duplicating every edge of `G` into two parallel copies `(e, false)` and `(e, true)` preserves the vertex set and connectedness while multiplying every edge cut cardinality and cross-partition edge count by `2`.
2. **Global Minimum Cut Value & Nash–Williams–Tutte Partition Condition**: defining the unit-capacity global minimum cut value `G.minCutValue` (`λ`), showing `1 ≤ λ` whenever `G` is connected, and proving that for every `Fin r`-indexed vertex partition `P` of `G.doubleEdges`, `λ * (r - 1) ≤ ((G.doubleEdges).crossPartitionEdgeSet (Set.range P)).ncard`. By `Graph.exists_pairwiseDisjoint_isSpanningTree_iff_fin`, `G.doubleEdges` admits `λ` pairwise edge-disjoint spanning trees.
3. **Karger's Tree-Packing Cut-Counting Theorem**: proving that for any spanning tree `T` of a finite connected multigraph `H`, the cut map `A ↦ T.edgeCut A` on subsets `A ⊆ V(H)` is at most `2`-to-`1` (`A = B` or `A = V(H) \ B`) and `E(T).ncard = V(H).ncard - 1`, so at most `2 * k * V(H).ncard ^ k` global cuts cross `T` in at most `k ≥ 1` edges. Averaging over the `λ` edge-disjoint spanning trees in `G.doubleEdges` yields Karger's bound `|(G.approxMinCutFinset αr)| ≤ C(αr) * |V(G)| ^ ⌊2 * αr⌋` for all real `αr ≥ 1` with `C(αr) = 2 * ⌊2 * αr⌋ ^ 2 / (1 - (2 * αr - ⌊2 * αr⌋))`, together with the `Asymptotics.IsBigO` bound `maxApproxMinCutCount αr n = O(n ^ ⌊2 * αr⌋)` as `n → ∞`.
4. **Positive and Sharpness Witnesses**: on `K_3` (`Graph.ofSimpleGraph (⊤ : SimpleGraph (Fin 3))`), `minCutValue = 2` and `|(K_3).approxMinCutFinset 1| = 6 ≤ 3 ^ 2`; on the edgeless graph on `Fin 4`, `minCutValue = 0` and `|approxMinCutFinset 1| = 14 > 0`, demonstrating that connectivity (`0 < minCutValue`) is essential.

**Main declarations**

- `Graph.doubleEdges`, `Graph.doubleEdges_vertexSet`, `Graph.doubleEdges_edgeSet`, `Graph.doubleEdges_isLink`, `Graph.instFiniteVertexSetDoubleEdges`, `Graph.instFiniteEdgeSetDoubleEdges`, `Graph.doubleEdges_edgeCut`, `Graph.doubleEdges_ncard_edgeCut`, `Graph.doubleEdges_crossPartitionEdgeSet`, `Graph.doubleEdges_ncard_crossPartitionEdgeSet`, `Graph.doubleEdges_connected`: 2-blowup edge duplication on multigraphs and its cut and connectivity API.
- `Graph.minCutValue`, `Graph.minCutValue_def`, `Graph.minCutValue_le`, `Graph.minCutValue_le_of_subset`, `Graph.exists_cut_eq_minCutValue`, `Graph.one_le_minCutValue_of_connected`, `Graph.two_mul_ncard_crossPartitionEdgeSet_eq_sum_ncard_edgeCut`, `Graph.minCutValue_mul_sub_one_le_doubleEdges_crossPartitionEdgeSet`, `Graph.exists_minCutValue_disjoint_isSpanningTree_doubleEdges`: unit-capacity global minimum cut value and packing `λ` spanning trees in `G.doubleEdges`.
- `Graph.approxMinCutFinset`, `Graph.approxMinCutFinset_def`, `Graph.mem_approxMinCutFinset_iff`, `Graph.IsSpanningTree.eq_or_eq_vertexSet_diff_of_edgeCut_eq`, `Graph.IsSpanningTree.ncard_edgeSet_eq_ncard_vertexSet_sub_one`, `Graph.IsSpanningTree.card_globalCut_edgeCut_ncard_le`, `Graph.card_approxMinCuts_le_mul_pow`, `Graph.exists_const_card_approxMinCutFinset_le`, `Graph.maxApproxMinCutCount`, `Graph.maxApproxMinCutCount_def`, `Graph.card_approxMinCutFinset_le_maxApproxMinCutCount`, `Graph.maxApproxMinCutCount_le`, `Graph.isBigO_maxApproxMinCutCount`: spanning-tree cut fibers and Karger's tree-packing polynomial cut-counting theorem.
- `Graph.minCutValue_complete_fin_three`, `Graph.card_approxMinCutFinset_complete_fin_three`, `Graph.complete_fin_three_approxMinCut_witness`, `Graph.not_connected_noEdge_fin_four`, `Graph.minCutValue_noEdge_fin_four`, `Graph.card_approxMinCutFinset_noEdge_fin_four`, `Graph.noEdge_fin_four_approxMinCut_sharpness`: positive witness on `K_3` and disconnected sharpness witness on `Fin 4`.

**Sources**: [Oxley 2011](https://doi.org/10.1093/acprof:oso/9780198566946.001.0001), *Matroid Theory*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Nash-Williams 1961](https://doi.org/10.1112/jlms/s1-36.1.445), *Edge-Disjoint Spanning Trees of Finite Graphs*; [Tutte 1961](https://doi.org/10.1112/jlms/s1-36.1.221), *On the Problem of Decomposing a Graph into n Connected Factors*; [Palmer 2001](https://doi.org/10.1016/s0012-365x(00)00066-2), *On the spanning tree packing number of a graph: a survey*


### Unsplittable Multiflows, Digraph Acyclicity, and Single-Source Routing Conjectures

`PaperLib.Combinatorics.Network.Unsplittable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Network/Unsplittable.lean) · 3 public theorems · 10 definitions · 851 lines

Flags: states conjecture(s)

This module introduces directed-graph acyclicity, real-valued multi-commodity flows, unsplittable commodity and multi-commodity flows along simple directed paths, maximum demand bounds, and the single-source unsplittable flow conjectures of Dinitz–Garg–Goemans (1999) / Goemans (1999) and Morell–Skutella (2021) on finite directed networks (`TauCeti.Assignment`, `TauCeti.SimplePath`, `TauCeti.totalArcFlow`).

**Main declarations**

- `Combinatorics.Network.IsAcyclicDigraph`, `Combinatorics.Network.isAcyclicDigraph_def`, `Combinatorics.Network.isAcyclicDigraph_iff`, `Combinatorics.Network.isAcyclicDigraph_iff_const_one`, `Combinatorics.Network.IsAcyclicDigraph.assignment_isAcyclic`, `Combinatorics.Network.IsAcyclicDigraph.eq_zero_of_isCirculation`: acyclic arrow families and vanishing of nonnegative circulations.
- `Combinatorics.Network.IsMultiflow`, `Combinatorics.Network.isMultiflow_def`, `Combinatorics.Network.isMultiflow_iff`, `Combinatorics.Network.IsMultiflow.nonneg`, `Combinatorics.Network.IsMultiflow.excessAt_eq`, `Combinatorics.Network.IsMultiflow.totalArcFlow_nonneg`, `Combinatorics.Network.IsMultiflow.convex_comb`, `Combinatorics.Network.IsMultiflow.convex_finset`: real multi-commodity arc flows and convex-combination closure.
- `Combinatorics.Network.IsUnsplittableCommodity`, `Combinatorics.Network.isUnsplittableCommodity_def`, `Combinatorics.Network.isUnsplittableCommodity_iff`, `Combinatorics.Network.IsUnsplittableCommodity.apply_eq_zero_or_eq`, `Combinatorics.Network.IsUnsplittableCommodity.nonneg`, `Combinatorics.Network.IsUnsplittableCommodity.excessAt_eq`, `Combinatorics.Network.isUnsplittableCommodity_of_mem_pair`, `Combinatorics.Network.IsUnsplittableMultiflow`, `Combinatorics.Network.isUnsplittableMultiflow_def`, `Combinatorics.Network.isUnsplittableMultiflow_iff`, `Combinatorics.Network.IsUnsplittableMultiflow.nonneg`, `Combinatorics.Network.IsUnsplittableMultiflow.isMultiflow`: unsplittable single-path flows and their `{0, d}` characterization on finite acyclic digraphs.
- `Combinatorics.Network.maxDemand`, `Combinatorics.Network.maxDemand_def`, `Combinatorics.Network.le_maxDemand`, `Combinatorics.Network.maxDemand_pos`, `Combinatorics.Network.maxDemand_nonneg`, `Combinatorics.Network.maxDemand_eq_of_subsingleton`: maximum commodity demand.
- `Combinatorics.Network.GoemansUnsplittableConjecture`, `Combinatorics.Network.goemansUnsplittableConjecture_def`, `Combinatorics.Network.goemansUnsplittableConjecture_iff`, `Combinatorics.Network.MorellSkutellaConjecture`, `Combinatorics.Network.morellSkutellaConjecture_def`, `Combinatorics.Network.morellSkutellaConjecture_iff`, `Combinatorics.Network.morellSkutella_implies_goemans_acyclic`, `Combinatorics.Network.single_commodity_morellSkutella`: open single-source routing conjectures, the acyclic cost-congestion deduction, and the unconditional single-commodity theorem on finite acyclic digraphs.
- `Combinatorics.Network.exists_nontrivial_isAcyclicDigraph_and_not`, `Combinatorics.Network.exists_nontrivial_isUnsplittableMultiflow_and_not`: nontrivial positive and negative witnesses on `Fin 2` and `Fin 3`.

**Literature-linked results**

- *conjecture, exact match* — Formalizes Goemans' single-source unsplittable min-cost flow conjecture bounding per-arc congestion excess by maxDemand d while preserving total arc cost. (1 declaration; Dinitz, Garg & Goemans 1999; Skutella 2002)
- *conjecture, close match* — Formalizes the Morell-Skutella acyclic convex-hull conjecture expressing any single-source multiflow as a convex combination of two-sided maxDemand-bounded unsplittable multiflows. (1 declaration; Dinitz, Garg & Goemans 1999; Skutella 2002)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Dinitz, Garg & Goemans 1999](https://doi.org/10.1007/s004930050043), *On the Single-Source Unsplittable Flow Problem*; [Skutella 2002](https://doi.org/10.1007/s101070100260), *Approximating the single source unsplittable min-cost flow problem*


