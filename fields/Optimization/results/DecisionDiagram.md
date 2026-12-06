# Decision Diagram

Area `PaperLib.Optimization.DecisionDiagram` of DeepMind's PaperLib: 13 modules, 995 public theorems, 280 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 128 | Multivalued Decision Diagrams: Foundations, Width Bounds, and Primal-Dual Bounds |
| `BinaryDiagram` | 95 | Layered Binary Decision Diagrams and Bottom-Up Reduction |
| `Branching` | 58 | Decision Diagram Branch-and-Bound: Queue Invariants, Bounds, and Termination |
| `CapacitatedFlow` | 78 | Capacitated Decision Diagrams, Unit Network Flows, and Benders Cut Hierarchy |
| `KnapsackMerging` | 23 | Greedy Threshold Partitions and Knapsack Decision Diagram Merging |
| `Layered` | 102 | Layered Decision Diagrams, Acyclic Shortest Paths, and Exact Optimization |
| `NetworkFlow` | 65 | Decision Diagram Network Flow Polytopes and Convex-Hull Projection |
| `Peeling` | 123 | Decision Diagram Subgraph Peeling, Dead-Node Pruning, and State-Aligned Relaxations |
| `Refinement` | 43 | Multivalued Decision Diagrams: Separation Refinement Loop and Static Split Order |
| `Restriction` | 37 | Multivalued Decision Diagrams: Greedy Layer Pruning and Restricted Construction |
| `Separation` | 82 | Multivalued Decision Diagrams: Label Domains, Exact Cutsets, Node Splitting, and Arc Filtering |
| `StateTransition` | 58 | Dynamic-Programming State-Transition Compilation and State Merging |
| `TopDown` | 103 | Staged Dynamic Programming and Top-Down Decision Diagram Compilation |

### Multivalued Decision Diagrams: Foundations, Width Bounds, and Primal-Dual Bounds

`PaperLib.Optimization.DecisionDiagram.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/Basic.lean) · 128 public theorems · 35 definitions · 1,369 lines

Reusable infrastructure for multivalued decision diagrams (`MDD`) over arbitrary label and weight types, bridging `MDD` directly to `Quiver`, `Optimization.Bilevel.LayeredDAG`, and `Quiver.shortestPathDist` from `PaperLib.Optimization.Combinatorial.ShortestPath`.

**Main declarations**

- `Optimization.DecisionDiagram.MDArc`, `Optimization.DecisionDiagram.MDD`, `Optimization.DecisionDiagram.MDD.IsWellFormed`, `Optimization.DecisionDiagram.MDD.IsFull`.
- `Optimization.DecisionDiagram.MDD.vertexFinset`, `Optimization.DecisionDiagram.MDD.Vertex`, `Optimization.DecisionDiagram.MDD.rootNode`, `Optimization.DecisionDiagram.MDD.termNode`, `Optimization.DecisionDiagram.MDD.Arrow`, `Optimization.DecisionDiagram.MDD.instQuiverVertex`, `Optimization.DecisionDiagram.MDD.arcWeight`, `Optimization.DecisionDiagram.MDD.toLayeredDAG`, `Optimization.DecisionDiagram.MDD.isConservativeWeight`.
- `Optimization.DecisionDiagram.MDD.layerWidth`, `Optimization.DecisionDiagram.MDD.width`, `Optimization.DecisionDiagram.MDD.totalNodes`, `Optimization.DecisionDiagram.MDD.totalNodes_le_of_isWellFormed`, `Optimization.DecisionDiagram.MDD.totalNodes_le_of_isFull`.
- `Optimization.DecisionDiagram.MDD.pathLabels`, `Optimization.DecisionDiagram.MDD.Sol`, `Optimization.DecisionDiagram.MDD.pathAssign`, `Optimization.DecisionDiagram.MDD.SolFn`, `Optimization.DecisionDiagram.MDD.shortestDist`, `Optimization.DecisionDiagram.MDD.shortestValue`, `Optimization.DecisionDiagram.probOptVal`, `Optimization.DecisionDiagram.MDD.IsRestricted`, `Optimization.DecisionDiagram.MDD.IsRelaxed`, `Optimization.DecisionDiagram.MDD.IsExact`.
- `Optimization.DecisionDiagram.MDD.IsRestricted.probOptVal_le_shortestValue`, `Optimization.DecisionDiagram.MDD.IsRelaxed.shortestValue_le_probOptVal`, `Optimization.DecisionDiagram.MDD.IsExact.shortestValue_eq_probOptVal`.
- `Optimization.DecisionDiagram.sampleExactMDD`, `Optimization.DecisionDiagram.sampleRelaxedMDD`, `Optimization.DecisionDiagram.sampleRestrictedMDD`, `Optimization.DecisionDiagram.exists_nontrivial_sampleMDD_separation`, `Optimization.DecisionDiagram.sampleBadMDD_not_isWellFormed`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*; [Tjandraatmadja & van Hoeve 2019](https://doi.org/10.1287/ijoc.2018.0830), *Target Cuts from Relaxed Decision Diagrams*


### Layered Binary Decision Diagrams and Bottom-Up Reduction

`PaperLib.Optimization.DecisionDiagram.BinaryDiagram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/BinaryDiagram.lean) · 95 public theorems · 50 definitions · 1,247 lines

Combinatorial and polyhedral foundations for layered binary decision diagrams over `{0, 1}^n ⊆ ℝ^n`: finite layered directed acyclic multigraphs with singleton root and terminal layers, zero- and one-labeled stage arcs, layer and diagram widths, root-to-terminal directed paths and their binary solution encodings, exact, restricted, and relaxed set representations with convex-hull sandwich bounds, and stagewise/iterated bottom-up node reduction preserving the encoded solution set without increasing layer widths.

**Main declarations**

- **Core diagram, nodes, arcs, and widths**: `Optimization.DecisionDiagram`, `Optimization.DecisionDiagram.root`, `Optimization.DecisionDiagram.terminal`, `Optimization.DecisionDiagram.Node`, `Optimization.DecisionDiagram.rootNode`, `Optimization.DecisionDiagram.terminalNode`, `Optimization.DecisionDiagram.rootNode_ne_terminalNode`, `Optimization.DecisionDiagram.Arc`, `Optimization.DecisionDiagram.arcSrc`, `Optimization.DecisionDiagram.arcDst`, `Optimization.DecisionDiagram.arcSrc_ne_arcDst`, `Optimization.DecisionDiagram.zeroArcs`, `Optimization.DecisionDiagram.oneArcs`, `Optimization.DecisionDiagram.disjoint_zeroArcs_oneArcs`, `Optimization.DecisionDiagram.zeroArcs_union_oneArcs`, `Optimization.DecisionDiagram.layerWidth`, `Optimization.DecisionDiagram.width`, `Optimization.DecisionDiagram.layerWidth_le_width`, `Optimization.DecisionDiagram.width_le_iff`.
- **Paths, binary encoding, solution sets, and polyhedral sandwich bounds**: `Optimization.DecisionDiagram.Path`, `Optimization.DecisionDiagram.Path.toBinaryVec`, `Optimization.DecisionDiagram.solutionSet`, `Optimization.DecisionDiagram.IsExactFor`, `Optimization.DecisionDiagram.IsRestrictedFor`, `Optimization.DecisionDiagram.IsRelaxedFor`, `Optimization.DecisionDiagram.isBinaryVec_toBinaryVec`, `Optimization.DecisionDiagram.isBinaryVec_of_mem_solutionSet`, `Optimization.DecisionDiagram.isUnitIntervalVec_of_mem_solutionSet`, `Optimization.DecisionDiagram.finite_solutionSet`, `Optimization.DecisionDiagram.isExactFor_iff_isRestrictedFor_and_isRelaxedFor`, `Optimization.DecisionDiagram.convexHull_solutionSet_subset_of_isRestrictedFor`, `Optimization.DecisionDiagram.convexHull_subset_convexHull_solutionSet_of_isRelaxedFor`, `Optimization.DecisionDiagram.convexHull_solutionSet_eq_of_isExactFor`.
- **Bottom-up node reduction and benchmark witness**: `Optimization.DecisionDiagram.outgoingSig`, `Optimization.DecisionDiagram.sigSetoid`, `Optimization.DecisionDiagram.SigQuot`, `Optimization.DecisionDiagram.reduceLayer`, `Optimization.DecisionDiagram.reduce`, `Optimization.DecisionDiagram.solutionSet_reduceLayer`, `Optimization.DecisionDiagram.layerWidth_reduceLayer_le`, `Optimization.DecisionDiagram.solutionSet_reduce`, `Optimization.DecisionDiagram.layerWidth_reduce_le`, `Optimization.DecisionDiagram.width_reduce_le`, `Optimization.DecisionDiagram.unreducedTwinBDD`, `Optimization.DecisionDiagram.layerWidth_reduce_unreducedTwinBDD_lt`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*; [Tjandraatmadja & van Hoeve 2019](https://doi.org/10.1287/ijoc.2018.0830), *Target Cuts from Relaxed Decision Diagrams*


### Decision Diagram Branch-and-Bound: Queue Invariants, Bounds, and Termination

`PaperLib.Optimization.DecisionDiagram.Branching` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/Branching.lean) · 58 public theorems · 15 definitions · 1,147 lines

Reusable theory for multivalued decision diagram (`MDD`) branch-and-bound, formalizing queued subdiagrams (`QueuedSubdiagram`), queue coverage invariants (`QueueInv`), incumbent updates and dual-bound pruning, primal–dual sandwich bounds, empty-queue optimality, exact-cutset child expansion (`bnbChildren`), and well-founded termination via Dershowitz--Manna multiset induction.

**Main declarations**

- `Optimization.DecisionDiagram.QueuedSubdiagram`, `Optimization.DecisionDiagram.QueuedSubdiagram.IsAligned`, `Optimization.DecisionDiagram.QueuedSubdiagram.lb`, `Optimization.DecisionDiagram.QueuedSubdiagram.Covers`, `Optimization.DecisionDiagram.QueuedSubdiagram.residualDepth`, `Optimization.DecisionDiagram.QueuedSubdiagram.init`.
- `Optimization.DecisionDiagram.ValidIncumbent`, `Optimization.DecisionDiagram.MDD.IsRestricted.validIncumbent_shortestValue`, `Optimization.DecisionDiagram.QueueInv`, `Optimization.DecisionDiagram.initQueue`, `Optimization.DecisionDiagram.MDD.IsRelaxed.initQueue_queueInv`.
- `Optimization.DecisionDiagram.QueuedSubdiagram.lb_le_of_covers`, `Optimization.DecisionDiagram.QueueInv.filter_lt_incumbent`, `Optimization.DecisionDiagram.QueueInv.update_incumbent`, `Optimization.DecisionDiagram.QueueInv.incumbent_update`, `Optimization.DecisionDiagram.QueueInv.incumbent_update_restricted`, `Optimization.DecisionDiagram.QueueInv.sandwich_bound`, `Optimization.DecisionDiagram.QueueInv.opt_eq_of_empty`.
- `Optimization.DecisionDiagram.IsBnBExpansion`, `Optimization.DecisionDiagram.cutsetChild`, `Optimization.DecisionDiagram.bnbChildren`, `Optimization.DecisionDiagram.bnbChildren_isBnBExpansion`, `Optimization.DecisionDiagram.BnBStep`, `Optimization.DecisionDiagram.BnBStep.preserves_queueInv`, `Optimization.DecisionDiagram.BnBStep.dershowitzManna_lt`, `Optimization.DecisionDiagram.BnBNext`, `Optimization.DecisionDiagram.bnbNext_wellFounded`, `Optimization.DecisionDiagram.QueueInv.exists_step_of_nonempty`, `Optimization.DecisionDiagram.bnb_terminates_optimal`.
- `Optimization.DecisionDiagram.sampleInitQueue`, `Optimization.DecisionDiagram.exists_nontrivial_bnb_witness`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*; [Barnhart, Johnson, Nemhauser et al. 1998](https://doi.org/10.1287/opre.46.3.316), *Branch-and-Price: Column Generation for Solving Huge Integer Programs*


### Capacitated Decision Diagrams, Unit Network Flows, and Benders Cut Hierarchy

`PaperLib.Optimization.DecisionDiagram.CapacitatedFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/CapacitatedFlow.lean) · 78 public theorems · 20 definitions · 1,375 lines

Flags: 1 formalization caveat

Foundational theory of capacitated layered decision diagrams in two-stage discrete optimization following Lozano and Smith (2018): incoming-layer path-slice uniqueness (`ArcLayeredDD.pairwise_layer_arcIn_lt_of_isArcPath`, `ArcLayeredDD.eq_of_mem_isArcPath_of_layer_arcOut_eq`, `ArcLayeredDD.eq_of_mem_isArcPath_of_layer_arcIn_eq`), single-class capacitated decision diagram carriers (`CapacitatedDD`), compatible root-to-terminal paths (`CapacitatedDD.IsCapCompatiblePath`), primal unit network flows and path-to-flow equivalence (`IsUnitDDNetworkFlow`, `ddFlowCost`, `pathUnitFlow`), the LP dual network flow problem and weak duality (`IsDualDDNetworkFlow`, `dualDDNetworkFlowObj`, `dualDDNetworkFlowObj_le_ddFlowCost`), the Lozano–Smith two-stage epigraph Benders optimality cut hierarchy (`basicEpigraphCutLHS`, `strategy1EpigraphCutLHS`, `strategy2EpigraphCutLHS`) over path-disjoint arc partitions (`IsPathDisjointArcPartition`), cut dominance, global epigraph validity (`basic ≤ strat1 ≤ strat2 ≤ pathCost c p`), and a 4-node diamond strict-dominance benchmark.

**Main declarations**

- **Incoming-layer monotonicity & slice uniqueness**: `ArcLayeredDD.pairwise_layer_arcIn_lt_of_isArcPath`, `ArcLayeredDD.eq_of_mem_isArcPath_of_layer_arcOut_eq`, `ArcLayeredDD.eq_of_mem_isArcPath_of_layer_arcIn_eq`.
- **Capacitated diagrams & primal flows**: `CapacitatedDD`, `CapacitatedDD.IsCapCompatiblePath`, `CapacitatedDD.IsCapCompatiblePath.nodup`, `IsUnitDDNetworkFlow`, `ddFlowCost`, `pathUnitFlow`, `isBinaryVec_pathUnitFlow`, `ddFlowCost_pathUnitFlow_of_nodup`, `ddFlowCost_pathUnitFlow_of_isRootTerminalPath`, `isUnitDDNetworkFlow_pathUnitFlow_of_nonneg`, `isUnitDDNetworkFlow_pathUnitFlow_of_isUnitIntervalVec`, `isUnitDDNetworkFlow_pathUnitFlow`.
- **Dual network flow LP & weak duality**: `IsDualDDNetworkFlow`, `dualDDNetworkFlowObj`, `dualDDNetworkFlowObj_le_ddFlowCost`, `dualDDNetworkFlowObj_le_pathCost_of_nonneg`, `dualDDNetworkFlowObj_le_pathCost_of_isUnitIntervalVec`, `dualDDNetworkFlowObj_le_pathCost`.
- **Epigraph Benders cut hierarchy, dominance & validity**: `IsPathDisjointArcPartition`, `CapacitatedDD.outLayerCapArcs`, `card_filter_le_one_of_arcIn_eq_terminal`, `isPathDisjointArcPartition_outLayerCapArcs`, `basicEpigraphCutLHS`, `basicEpigraphCutLHS_eq_dualDDNetworkFlowObj`, `minArcDualCoeff`, `minArcDualCoeff_empty`, `minArcDualCoeff_nonpos`, `minArcDualCoeff_le_of_mem`, `sum_filter_le_minArcDualCoeff`, `minArcDualCoeff_mono_coeff`, `strategy1EpigraphCutLHS`, `liftedArcDualCoeff`, `le_liftedArcDualCoeff`, `liftedArcDualCoeff_nonpos`, `liftedArcDualCoeff_le_sub_of_lt`, `strategy2EpigraphCutLHS`, `basicEpigraphCutLHS_le_strategy1EpigraphCutLHS`, `strategy1EpigraphCutLHS_le_strategy2EpigraphCutLHS`, `epigraphCut_dominance`, `strategy2EpigraphCutLHS_le_pi_sub_pi`, `strategy2EpigraphCutLHS_le_pathCost_of_nonneg`, `strategy2EpigraphCutLHS_le_pathCost`, `strategy1EpigraphCutLHS_le_pathCost_of_nonneg`, `strategy1EpigraphCutLHS_le_pathCost`, `basicEpigraphCutLHS_le_pathCost_of_nonneg`, `basicEpigraphCutLHS_le_pathCost`, `epigraphCut_dominance_and_validity_of_nonneg`, `epigraphCut_dominance_and_validity`.
- **Strict dominance benchmark**: `strictDominanceDD`, `instIsUniformLayeredDDStrictDominanceDD`, `strictDominanceCapDD`, `instIsUniformLayeredDDStrictDominanceCapDD`, `strictDominanceCost`, `strictDominancePi`, `strictDominancePsi`, `strictDominanceLB`, `strictDominance_basic_eval`, `strictDominance_strat1_eval`, `strictDominance_strat2_eval`, `strictDominance_cut_hierarchy_witness`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*; [Tjandraatmadja & van Hoeve 2019](https://doi.org/10.1287/ijoc.2018.0830), *Target Cuts from Relaxed Decision Diagrams*


### Greedy Threshold Partitions and Knapsack Decision Diagram Merging

`PaperLib.Optimization.DecisionDiagram.KnapsackMerging` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/KnapsackMerging.lean) · 23 public theorems · 5 definitions · 500 lines

Flags: 2 formalization caveats

Greedy left-to-right sorted threshold partitions on `ℝ` and cumulative-weight dynamic-programming compilation for `0`–`1` knapsack inequalities `g ⬝ᵥ y ≤ h`:

1. **Greedy sorted real threshold partition**: `Optimization.greedyDistancePartition` and `Optimization.isMaximalBoundedPartition_greedyDistancePartition`, establishing intra-cell diameter `≤ Q` and inter-cell witness separation `> Q` for any finite subset of `ℝ` and `0 ≤ Q`.
2. **Cumulative-weight knapsack formulation and state-merging polarity**: `Optimization.knapsackRecursiveFormulation`, `Optimization.minStateMerge`, `Optimization.maxStateMerge`, exact encoding of `{y : Fin n → ℝ | IsBinaryVec y ∧ g ⬝ᵥ y ≤ h}` under nonnegative item weights `0 ≤ g`, relaxedness of minimum-value merging (`minStateMerge`) under both width-bounded and greedy `Q`-distance-partitioned compilation, restrictedness of maximum-value merging (`maxStateMerge`), and sharp polarity counterexamples on `n = 2`, `g = ![2, 2]`, `h = 3`.

**Main declarations**

- **Greedy sorted real threshold partition**: `Optimization.greedyDistancePartition`, `Optimization.isMaximalBoundedPartition_greedyDistancePartition`.
- **Knapsack cumulative-weight formulation and merging polarity**: `Optimization.knapsackRecursiveFormulation`, `Optimization.minStateMerge`, `Optimization.maxStateMerge`, `Optimization.minStateMerge_le`, `Optimization.le_maxStateMerge`, `Optimization.stateAt_knapsackRecursiveFormulation`, `Optimization.stateAt_last_knapsackRecursiveFormulation`, `Optimization.solutionSet_knapsackRecursiveFormulation`, `Optimization.isCompletionRelaxingMerge_minStateMerge`, `Optimization.isCompletionRestrictingMerge_maxStateMerge`, `Optimization.isRelaxedFor_compileWidthMerged_knapsack`, `Optimization.isRelaxedFor_compileDistanceMerged_greedy_knapsack`, `Optimization.isRestrictedFor_compileWidthMerged_knapsack`, `Optimization.isRestrictedFor_compileDistanceMerged_greedy_knapsack`, `Optimization.not_isRestrictedFor_minMerged_knapsack_two`, `Optimization.not_isRelaxedFor_maxMerged_knapsack_two`.

**Sources**: [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*


### Layered Decision Diagrams, Acyclic Shortest Paths, and Exact Optimization

`PaperLib.Optimization.DecisionDiagram.Layered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/Layered.lean) · 102 public theorems · 20 definitions · 1,343 lines

Foundational theory of arc-based layered decision diagrams (`ArcLayeredDD`) in combinatorial optimization: pure-data diagram carriers (`Optimization.DecisionDiagram.ArcLayeredDD`), well-formedness and uniformity typeclasses (`Optimization.DecisionDiagram.IsLayeredDD`, `Optimization.DecisionDiagram.IsUniformLayeredDD`), finite layer and incidence finsets (`layerNodes`, `outArcs`, `inArcs`), directed arc paths, path labels and label-determinism, additive path costs, acyclic dynamic-programming shortest node distances in `WithTop ℝ` (`ddNodeDist`), explicit bridges to `Optimization.Bilevel.LayeredDAG` and `Optimization.DecisionDiagram.MDD`, exact discrete optimization representations (`Optimization.DecisionDiagram.IsExactDDFor`), and a concrete 2-layer 4-node diamond benchmark.

**Main declarations**

- **Carriers and axioms**: `Optimization.DecisionDiagram.ArcLayeredDD`, `Optimization.DecisionDiagram.IsLayeredDD`, `Optimization.DecisionDiagram.IsUniformLayeredDD`, `ArcLayeredDD.root_ne_terminal`, `ArcLayeredDD.arcOut_ne_terminal`, `ArcLayeredDD.arcIn_ne_root`, `ArcLayeredDD.arcOut_ne_arcIn`.
- **Layers and incidence**: `ArcLayeredDD.layerNodes`, `ArcLayeredDD.outArcs`, `ArcLayeredDD.inArcs`, `ArcLayeredDD.layerNodes_zero`, `ArcLayeredDD.layerNodes_last`, `ArcLayeredDD.disjoint_layerNodes`, `ArcLayeredDD.sum_card_layerNodes`, `ArcLayeredDD.inArcs_root`, `ArcLayeredDD.outArcs_terminal`, `ArcLayeredDD.sum_card_outArcs`, `ArcLayeredDD.sum_card_inArcs`.
- **Directed paths, labels, and costs**: `ArcLayeredDD.IsArcPath`, `ArcLayeredDD.IsRootTerminalPath`, `ArcLayeredDD.pathVals`, `Optimization.DecisionDiagram.pathCost`, `ArcLayeredDD.isArcPath_self_iff_nil`, `ArcLayeredDD.length_eq_layer_sub_of_isArcPath`, `ArcLayeredDD.nodup_of_isArcPath`, `ArcLayeredDD.eq_of_isArcPath_of_pathVals_eq`, `ArcLayeredDD.finite_isArcPath`.
- **Acyclic DP shortest paths and exact optimization**: `ArcLayeredDD.ddNodeDist`, `ArcLayeredDD.ddNodeDist_le_pathCost`, `ArcLayeredDD.exists_isArcPath_of_ddNodeDist_eq_coe`, `ArcLayeredDD.ddNodeDist_terminal_le_iff`, `ArcLayeredDD.isGLB_ddNodeDist`, `Optimization.DecisionDiagram.IsExactDDFor`, `IsExactDDFor.pathEquivOfInjective`, `IsExactDDFor.coe_f_eq_ddNodeDist_iff_isMinOn`, `IsExactDDFor.exists_isMinOn_of_nonempty`.
- **Upstream bridges & benchmark**: `ArcLayeredDD.Hom`, `ArcLayeredDD.toLayeredDAG`, `Optimization.DecisionDiagram.MDD.Arc`, `Optimization.DecisionDiagram.MDD.toArcLayeredDD`, `Optimization.DecisionDiagram.MDD.isUniformLayeredDD_toArcLayeredDD`, `Optimization.DecisionDiagram.diamondDD`, `Optimization.DecisionDiagram.diamondCost`, `Optimization.DecisionDiagram.diamondDD_ddNodeDist_nodes`, `Optimization.DecisionDiagram.diamondDD_shortestPath_witness`.

**Sources**: [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*; [Tjandraatmadja & van Hoeve 2019](https://doi.org/10.1287/ijoc.2018.0830), *Target Cuts from Relaxed Decision Diagrams*


### Decision Diagram Network Flow Polytopes and Convex-Hull Projection

`PaperLib.Optimization.DecisionDiagram.NetworkFlow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/NetworkFlow.lean) · 65 public theorems · 13 definitions · 994 lines

Polyhedral and network-flow theory for layered binary decision diagrams over `{0, 1}^n ⊆ ℝ^n`: node-arc incidence matrices, unit root-to-terminal supply-demand vectors, unit path flows, network flow polytopes `NF(D)` and their coordinate projections `Proj_y(NF(D))`, node and scaled layer flow conservation, positive-support path extraction, bottleneck path-peeling flow decomposition, the fundamental polyhedral identity `Proj_y(NF(D)) = conv(Sol(D))`, invariance under bottom-up node reduction, compactness and extreme-point binarity, inner/outer sandwich bounds, multi-diagram intersection relaxations, and strict polyhedral incomparability with continuous linear relaxations.

**Main declarations**

- **Node-arc incidence formulation and network flow polytope**: `Optimization.DecisionDiagram.incidenceMatrix`, `Optimization.DecisionDiagram.flowRhs`, `Optimization.DecisionDiagram.incidenceMatrix_arcSrc`, `Optimization.DecisionDiagram.incidenceMatrix_arcDst`, `Optimization.DecisionDiagram.incidenceMatrix_of_ne`, `Optimization.DecisionDiagram.incidenceMatrix_mem_entries`, `Optimization.DecisionDiagram.flowRhs_rootNode`, `Optimization.DecisionDiagram.flowRhs_terminalNode`, `Optimization.DecisionDiagram.flowRhs_of_ne`, `Optimization.DecisionDiagram.flowRhs_zero`, `Optimization.DecisionDiagram.Path.unitFlow`, `Optimization.DecisionDiagram.networkFlowSet`, `Optimization.DecisionDiagram.flowProjection`.
- **Node balance, layer flow conservation, and positive-support path extraction**: `Optimization.DecisionDiagram.inflow`, `Optimization.DecisionDiagram.outflow`, `Optimization.DecisionDiagram.incidenceMatrix_mulVec_apply`, `Optimization.DecisionDiagram.inflow_mk_zero`, `Optimization.DecisionDiagram.inflow_mk_succ`, `Optimization.DecisionDiagram.outflow_mk_last`, `Optimization.DecisionDiagram.outflow_mk_castSucc`, `Optimization.DecisionDiagram.sum_arcAt_eq_of_mulVec_eq_smul`, `Optimization.DecisionDiagram.nonneg_of_nonneg_of_mulVec_eq_smul`, `Optimization.DecisionDiagram.eq_zero_of_nonneg_of_mulVec_eq_zero`, `Optimization.DecisionDiagram.incidenceMatrix_mulVec_unitFlow`, `Optimization.DecisionDiagram.toBinaryVec_unitFlow_mem_networkFlowSet`, `Optimization.DecisionDiagram.exists_pos_path_of_mulVec_eq_smul`.
- **Bottleneck path decomposition and fundamental polyhedral projection**: `Optimization.DecisionDiagram.exists_path_weights_of_mulVec_eq_smul`, `Optimization.DecisionDiagram.exists_path_weights_of_mem_networkFlowSet`, `Optimization.DecisionDiagram.convex_networkFlowSet`, `Optimization.DecisionDiagram.convex_flowProjection`, `Optimization.DecisionDiagram.flowProjection_eq_convexHull_solutionSet`, `Optimization.DecisionDiagram.flowProjection_reduceLayer`, `Optimization.DecisionDiagram.flowProjection_reduce`, `Optimization.DecisionDiagram.isCompact_flowProjection`, `Optimization.DecisionDiagram.extremePoints_flowProjection_subset_solutionSet`, `Optimization.DecisionDiagram.isBinaryVec_of_mem_extremePoints_flowProjection`.
- **Approximate sandwich bounds, multi-diagram intersections, and LP incomparability**: `Optimization.DecisionDiagram.flowProjection_subset_convexHull_of_isRestrictedFor`, `Optimization.DecisionDiagram.convexHull_subset_flowProjection_of_isRelaxedFor`, `Optimization.DecisionDiagram.flowProjection_eq_convexHull_of_isExactFor`, `Optimization.DecisionDiagram.convexHull_subset_inter_iInter_flowProjection`, `Optimization.DecisionDiagram.incompMatrix`, `Optimization.DecisionDiagram.incompRhs`, `Optimization.DecisionDiagram.incompBinarySet`, `Optimization.DecisionDiagram.incompLPRelaxSet`, `Optimization.DecisionDiagram.incompRelaxedBDD`, `Optimization.DecisionDiagram.isRelaxedFor_incompRelaxedBDD`, `Optimization.DecisionDiagram.not_incompLPRelaxSet_subset_flowProjection`, `Optimization.DecisionDiagram.not_flowProjection_subset_incompLPRelaxSet`, `Optimization.DecisionDiagram.exists_relaxed_flowProjection_incomparable_lpRelax`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Tjandraatmadja & van Hoeve 2019](https://doi.org/10.1287/ijoc.2018.0830), *Target Cuts from Relaxed Decision Diagrams*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*


### Decision Diagram Subgraph Peeling, Dead-Node Pruning, and State-Aligned Relaxations

`PaperLib.Optimization.DecisionDiagram.Peeling` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/Peeling.lean) · 123 public theorems · 23 definitions · 1,465 lines

Reusable theory for top-down subgraph peeling (`peel`), iterative dead-node pruning (`pruneDeadNodes`), exact path-space partitioning, dual bound monotonicity, optimal-path exact-node selection heuristics (last exact parent vs. frontier exact node), and state-aligned width-bounded initial multivalued decision diagrams (`stateAlignedInitMDD`) with exact arc-value preservation.

**Main declarations**

- `Optimization.DecisionDiagram.MDD.inArcs`, `Optimization.DecisionDiagram.MDD.outArcs`, `Optimization.DecisionDiagram.MDD.prefixSol`, `Optimization.DecisionDiagram.MDD.completedSol`.
- `Optimization.DecisionDiagram.MDD.peelNodes`, `Optimization.DecisionDiagram.MDD.backwardReachNodes`, `Optimization.DecisionDiagram.MDD.hasNoDeadNodes`, `Optimization.DecisionDiagram.MDD.pruneDeadNodes`, `Optimization.DecisionDiagram.MDD.IsWellFormed.pruneDeadNodes_sol`, `Optimization.DecisionDiagram.MDD.IsWellFormed.pruneDeadNodes_shortestValue`.
- `Optimization.DecisionDiagram.MDD.peeledSubdiagram`, `Optimization.DecisionDiagram.MDD.rawRemainder`, `Optimization.DecisionDiagram.MDD.peeledRemainder`, `Optimization.DecisionDiagram.MDD.peel`.
- `Optimization.DecisionDiagram.MDD.peeledSubdiagram_totalNodes_le`, `Optimization.DecisionDiagram.MDD.IsWellFormed.sol_eq_peeledRemainder_union_completed`, `Optimization.DecisionDiagram.MDD.shortestValue_le_peeledRemainder`, `Optimization.DecisionDiagram.MDD.IsWellFormed.shortestValue_eq_min_peel`, `Optimization.DecisionDiagram.MDD.IsWellFormed.shortestValue_lt_peeledRemainder`.
- `Optimization.DecisionDiagram.MDD.isFrontierExactOnPath`, `Optimization.DecisionDiagram.MDD.isLastExactParentOnPath`, `Optimization.DecisionDiagram.MDD.exists_unique_frontierExactOnPath`, `Optimization.DecisionDiagram.MDD.exists_unique_lastExactParentOnPath`, `Optimization.DecisionDiagram.MDD.lastExact_layer_le_frontier_layer`.
- `Optimization.DecisionDiagram.MDD.IsIncomingLabelUniform`, `Optimization.DecisionDiagram.MDD.IsPairwiseArcSimple`, `Optimization.DecisionDiagram.MDD.card_inArcs_le_width_of_isPairwiseArcSimple`, `Optimization.DecisionDiagram.stateAlignedInitMDD`, `Optimization.DecisionDiagram.peelLayerOneSharpnessMDD`, `Optimization.DecisionDiagram.exists_nontrivial_peel_witness`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Tjandraatmadja & van Hoeve 2019](https://doi.org/10.1287/ijoc.2018.0830), *Target Cuts from Relaxed Decision Diagrams*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*


### Multivalued Decision Diagrams: Separation Refinement Loop and Static Split Order

`PaperLib.Optimization.DecisionDiagram.Refinement` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/Refinement.lean) · 43 public theorems · 13 definitions · 1,138 lines

Reusable theory for separation-based refinement of multivalued decision diagrams (`MDD`): the assignment-separation refinement loop (`assignSplitPred`, `splitAssignStep`, `refineStepWithFilter`, `refineLayerNodes`, `refineLayer`, `refineBySeparation`) with duplicate-label sequencing filtering (`dupLabelArcFilter`), the static split-order subgraph commutation and label-domain equivalence properties on peeled subdiagrams, and a concrete `[Nontrivial]` (`n = 3`) separation-refinement witness.

**Main declarations**

- `Optimization.DecisionDiagram.MDD.assignSplitPred`, `Optimization.DecisionDiagram.MDD.splitAssignStep`, `Optimization.DecisionDiagram.MDD.refineStepWithFilter`, `Optimization.DecisionDiagram.MDD.splitAssignStep_mem_allDown_pos`, `Optimization.DecisionDiagram.MDD.refineStepWithFilter_isFull`, `Optimization.DecisionDiagram.MDD.refineStepWithFilter_width_le`, `Optimization.DecisionDiagram.MDD.refineStepWithFilter_mem_allDown_pos`, `Optimization.DecisionDiagram.MDD.shortestValue_le_refineStepWithFilter`, `Optimization.DecisionDiagram.MDD.refineStepWithFilter_isRelaxed`.
- `Optimization.DecisionDiagram.MDD.selectSplitNodeIds`, `Optimization.DecisionDiagram.MDD.refineLayerNodes`, `Optimization.DecisionDiagram.MDD.refineLayer`, `Optimization.DecisionDiagram.MDD.refineBySeparation`, `Optimization.DecisionDiagram.MDD.refineBySeparation_isWellFormed`, `Optimization.DecisionDiagram.MDD.refineBySeparation_isFull`, `Optimization.DecisionDiagram.MDD.refineBySeparation_width_le`, `Optimization.DecisionDiagram.MDD.refineBySeparation_shortestValue_le`, `Optimization.DecisionDiagram.MDD.refineBySeparation_isRelaxed`, `Optimization.DecisionDiagram.MDD.dupLabelArcFilter`, `Optimization.DecisionDiagram.MDD.dupLabelArcFilter_isSoundArcFilter`, `Optimization.DecisionDiagram.MDD.refineBySeparation_dupLabel_isRelaxed`.
- `Optimization.DecisionDiagram.MDD.splitNode_filterArcs_comm`, `Optimization.DecisionDiagram.MDD.peeledSubdiagram_splitNode_sol`, `Optimization.DecisionDiagram.MDD.peeledSubdiagram_splitNode_shortestValue`, `Optimization.DecisionDiagram.MDD.peeledSubdiagram_mem_allDown_of_exact`, `Optimization.DecisionDiagram.MDD.peeledSubdiagram_someDown_iff`, `Optimization.DecisionDiagram.MDD.peeledSubdiagram_allDown_iff`, `Optimization.DecisionDiagram.MDD.peeledSubdiagram_selectSplitNodes_iff`, `Optimization.DecisionDiagram.MDD.peeledSubdiagram_assignSplitPred_eq`.
- `Optimization.DecisionDiagram.sampleRefinedBySepMDD`, `Optimization.DecisionDiagram.exists_nontrivial_refineBySeparation_witness`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*; [Tjandraatmadja & van Hoeve 2019](https://doi.org/10.1287/ijoc.2018.0830), *Target Cuts from Relaxed Decision Diagrams*


### Multivalued Decision Diagrams: Greedy Layer Pruning and Restricted Construction

`PaperLib.Optimization.DecisionDiagram.Restriction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/Restriction.lean) · 37 public theorems · 12 definitions · 764 lines

Reusable theory for width-bounded restricted multivalued decision diagram (`MDD`) construction: layer node removal (`dropNodes`), shortest-prefix layer truncation (`layerShortestDist`, `restrictLayerKeep`, `pruneNodesToWidth`, `pruneLayersToWidth`), top-down width-bounded greedy restricted MDD construction (`TransitionFeasible`, `greedyRestrictedMDD`), soundness of primal bounds, and a concrete `[Nontrivial]` (`n = 3`) restricted witness.

**Main declarations**

- `Optimization.DecisionDiagram.MDD.dropNodes`, `Optimization.DecisionDiagram.MDD.dropNodes_isWellFormed`, `Optimization.DecisionDiagram.MDD.dropNodes_isFull`, `Optimization.DecisionDiagram.MDD.dropNodes_layerWidth_of_ne`, `Optimization.DecisionDiagram.MDD.dropNodes_layerWidth_le`, `Optimization.DecisionDiagram.MDD.dropNodes_sol_subset`, `Optimization.DecisionDiagram.MDD.shortestValue_le_dropNodes`, `Optimization.DecisionDiagram.MDD.IsRestricted.dropNodes`.
- `Optimization.DecisionDiagram.MDD.layerShortestDist`, `Optimization.DecisionDiagram.MDD.restrictLayerKeep`, `Optimization.DecisionDiagram.MDD.restrictLayerKeep_greedy_le`, `Optimization.DecisionDiagram.MDD.pruneNodesToWidth`, `Optimization.DecisionDiagram.MDD.pruneLayersToWidth`, `Optimization.DecisionDiagram.MDD.pruneLayersToWidth_isFull`, `Optimization.DecisionDiagram.MDD.pruneLayersToWidth_width_le`, `Optimization.DecisionDiagram.MDD.IsRestricted.pruneLayersToWidth`.
- `Optimization.DecisionDiagram.TransitionFeasible`, `Optimization.DecisionDiagram.greedyRestrictedMDD`, `Optimization.DecisionDiagram.greedyRestrictedMDD_isFull`, `Optimization.DecisionDiagram.greedyRestrictedMDD_width_le`, `Optimization.DecisionDiagram.greedyRestrictedMDD_isRestricted`.
- `Optimization.DecisionDiagram.sampleGreedyRestrictedMDD`, `Optimization.DecisionDiagram.exists_nontrivial_greedyRestricted_witness`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*


### Multivalued Decision Diagrams: Label Domains, Exact Cutsets, Node Splitting, and Arc Filtering

`PaperLib.Optimization.DecisionDiagram.Separation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/Separation.lean) · 82 public theorems · 22 definitions · 1,449 lines

Reusable separation and refinement infrastructure for multivalued decision diagrams (`MDD`): top-down and bottom-up variable-label domains (`someDown`, `allDown`, `someUp`, `allUp`), sequencing-exact nodes and exact cutsets, cutset solution and shortest-path decompositions, unfiltered node splitting with exact path/weight invariance, and sound arc filtering.

**Main declarations**

- `Optimization.DecisionDiagram.MDD.someDown`, `Optimization.DecisionDiagram.MDD.allDown`, `Optimization.DecisionDiagram.MDD.someUp`, `Optimization.DecisionDiagram.MDD.allUp`.
- `Optimization.DecisionDiagram.MDD.IsSeqExactNode`, `Optimization.DecisionDiagram.MDD.isSeqExactNode_iff`, `Optimization.DecisionDiagram.MDD.isSeqExactNode_iff_forall_ancestors`, `Optimization.DecisionDiagram.MDD.selectSplitNodes`.
- `Optimization.DecisionDiagram.MDD.IsCutset`, `Optimization.DecisionDiagram.MDD.IsExactCutset`, `Optimization.DecisionDiagram.MDD.isExactCutset_singleton_rootNode`, `Optimization.DecisionDiagram.MDD.IsCutset.sol_eq_biUnion`, `Optimization.DecisionDiagram.MDD.IsCutset.shortestValue_eq_inf`.
- `Optimization.DecisionDiagram.MDD.freshId1`, `Optimization.DecisionDiagram.MDD.freshId2`, `Optimization.DecisionDiagram.MDD.splitNode`, `Optimization.DecisionDiagram.MDD.splitNode_isWellFormed`, `Optimization.DecisionDiagram.MDD.splitNode_exists_path_iff`, `Optimization.DecisionDiagram.MDD.splitNode_sol`, `Optimization.DecisionDiagram.MDD.splitNode_solFn`, `Optimization.DecisionDiagram.MDD.splitNode_shortestValue`, `Optimization.DecisionDiagram.MDD.splitNode_isRelaxed`, `Optimization.DecisionDiagram.MDD.splitNode_isExact`, `Optimization.DecisionDiagram.MDD.splitNode_mem_allDown_pos`.
- `Optimization.DecisionDiagram.MDD.filterArcs`, `Optimization.DecisionDiagram.MDD.PathKept`, `Optimization.DecisionDiagram.MDD.IsSoundArcFilter`, `Optimization.DecisionDiagram.MDD.filterArcs_isWellFormed`, `Optimization.DecisionDiagram.MDD.filterArcs_sol_subset`, `Optimization.DecisionDiagram.MDD.shortestValue_le_filterArcs`, `Optimization.DecisionDiagram.MDD.IsSoundArcFilter.filterArcs_isRelaxed`.
- `Optimization.DecisionDiagram.sampleSplitMDD`, `Optimization.DecisionDiagram.sampleRefinedMDD`, `Optimization.DecisionDiagram.exists_nontrivial_split_filter_strengthening`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Tjandraatmadja & van Hoeve 2019](https://doi.org/10.1287/ijoc.2018.0830), *Target Cuts from Relaxed Decision Diagrams*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*


### Dynamic-Programming State-Transition Compilation and State Merging

`PaperLib.Optimization.DecisionDiagram.StateTransition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/StateTransition.lean) · 58 public theorems · 27 definitions · 1,170 lines

Top-down dynamic-programming compilation and state-merging theory for layered binary decision diagrams over `{0, 1}^n ⊆ ℝ^n`: deterministic stagewise recursive formulations, trajectory states and suffix feasibility, exact top-down decision diagram compilation, completion-relaxing and completion-restricting state-merging operators with preorder antitone criteria, width-bounded merging and discarding compilations (including exactness when layer widths do not exceed `W`), and distance-partitioned compilation under maximal `Q`-bounded partitions.

**Main declarations**

- **Deterministic recursive formulations and exact compilation**: `Optimization.bitsToRealVec`, `Optimization.isBinaryVec_bitsToRealVec`, `Optimization.bitsToRealVec_injective`, `Optimization.RecursiveFormulation`, `Optimization.RecursiveFormulation.stateAt`, `Optimization.RecursiveFormulation.IsSuffixFeasibleFrom`, `Optimization.RecursiveFormulation.IsFeasibleBits`, `Optimization.RecursiveFormulation.isFeasibleBits_iff_forall`, `Optimization.RecursiveFormulation.solutionSet`, `Optimization.RecursiveFormulation.toExactBDD`, `Optimization.RecursiveFormulation.solutionSet_toExactBDD`, `Optimization.RecursiveFormulation.isExactFor_toExactBDD`, `Optimization.RecursiveFormulation.isExactFor_reduce_toExactBDD`.
- **State-merging operators and approximate top-down compilations**: `Optimization.IsCompletionRelaxingMerge`, `Optimization.IsCompletionRestrictingMerge`, `Optimization.RecursiveFormulation.isSuffixFeasibleFrom_of_le`, `Optimization.isCompletionRelaxingMerge_of_antitone`, `Optimization.isCompletionRestrictingMerge_of_antitone`, `Optimization.IsMaximalBoundedPartition`, `Optimization.RecursiveFormulation.compileWithLayerMap`, `Optimization.RecursiveFormulation.compileWidthMerged`, `Optimization.RecursiveFormulation.width_compileWidthMerged_le`, `Optimization.RecursiveFormulation.isRelaxedFor_compileWidthMerged`, `Optimization.RecursiveFormulation.isRestrictedFor_compileWidthMerged`, `Optimization.RecursiveFormulation.isExactFor_compileWidthMerged_of_card_le`, `Optimization.RecursiveFormulation.compileWidthDiscarded`, `Optimization.RecursiveFormulation.width_compileWidthDiscarded_le`, `Optimization.RecursiveFormulation.isRestrictedFor_compileWidthDiscarded`, `Optimization.RecursiveFormulation.compileDistanceMerged`, `Optimization.RecursiveFormulation.isRelaxedFor_compileDistanceMerged`, `Optimization.RecursiveFormulation.isRestrictedFor_compileDistanceMerged`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Nemhauser & Wolsey 1988](https://doi.org/10.1002/9781118627372), *Integer and Combinatorial Optimization*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*


### Staged Dynamic Programming and Top-Down Decision Diagram Compilation

`PaperLib.Optimization.DecisionDiagram.TopDown` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Optimization/DecisionDiagram/TopDown.lean) · 103 public theorems · 25 definitions · 1,437 lines

Theory of finite-horizon staged dynamic programming (DP) models and their canonical top-down state-merging compilation into exact uniformly layered decision diagrams, following Bergman, Cire, van Hoeve, and Hooker (2016) and Cire and van Hoeve (2013).

**Main declarations**

- **Staged dynamic programming**: `Optimization.DecisionDiagram.StagedDP`, `Optimization.DecisionDiagram.StagedDP.dpStateFrom`, `Optimization.DecisionDiagram.StagedDP.dpStateAt`, `Optimization.DecisionDiagram.StagedDP.IsDPPrefixFrom`, `Optimization.DecisionDiagram.StagedDP.IsDPPrefix`, `Optimization.DecisionDiagram.StagedDP.IsDPFeasibleFrom`, `Optimization.DecisionDiagram.StagedDP.IsDPFeasibleSeq`, `Optimization.DecisionDiagram.StagedDP.length_eq_of_isDPFeasibleSeq`, `Optimization.DecisionDiagram.StagedDP.seqCostFrom`, `Optimization.DecisionDiagram.StagedDP.seqCost`, `Optimization.DecisionDiagram.StagedDP.seqCost_eq_sum_fin`.
- **Reachable states & top-down compilation**: `Optimization.DecisionDiagram.StagedDP.reachableStates`, `Optimization.DecisionDiagram.StagedDP.mem_reachableStates_iff`, `Optimization.DecisionDiagram.TopDownNode`, `Optimization.DecisionDiagram.TopDownNode.nodeState?`, `Optimization.DecisionDiagram.TopDownNode.ofReachable`, `Optimization.DecisionDiagram.topDownNodeEquiv`, `Optimization.DecisionDiagram.instFintypeTopDownNode`, `Optimization.DecisionDiagram.StagedDP.card_topDownNode`, `Optimization.DecisionDiagram.TopDownArc`, `Optimization.DecisionDiagram.topDownArcEquiv`, `Optimization.DecisionDiagram.instFintypeTopDownArc`, `Optimization.DecisionDiagram.StagedDP.card_topDownArc`, `Optimization.DecisionDiagram.StagedDP.topDownDD`.
- **Exactness, state uniqueness & bijections**: `Optimization.DecisionDiagram.instIsUniformLayeredDDTopDownDD`, `Optimization.DecisionDiagram.StagedDP.eq_of_layer_eq_of_nodeState?_eq`, `Optimization.DecisionDiagram.StagedDP.eq_of_mem_layerNodes_of_nodeState?_eq`, `Optimization.DecisionDiagram.StagedDP.layerNodesCastSuccEquiv`, `Optimization.DecisionDiagram.StagedDP.card_layerNodes_zero`, `Optimization.DecisionDiagram.StagedDP.card_layerNodes_last`, `Optimization.DecisionDiagram.StagedDP.card_layerNodes_castSucc`, `Optimization.DecisionDiagram.StagedDP.isDPFeasibleSeq_pathVals_of_isRootTerminalPath`, `Optimization.DecisionDiagram.StagedDP.pathCost_eq_seqCost_of_isRootTerminalPath`, `Optimization.DecisionDiagram.StagedDP.dpFeasibleSeqToPath`, `Optimization.DecisionDiagram.StagedDP.existsUnique_isRootTerminalPath_of_isDPFeasibleSeq`, `Optimization.DecisionDiagram.StagedDP.topDownPathEquiv`, `Optimization.DecisionDiagram.StagedDP.topDownArcCost`, `Optimization.DecisionDiagram.StagedDP.isExactDDFor_topDownDD`.
- **State coarsening & width reduction**: `Optimization.DecisionDiagram.IsDPCoarsening`, `Optimization.DecisionDiagram.IsDPCoarsening.isDPFeasibleSeq_iff`, `Optimization.DecisionDiagram.IsDPCoarsening.isDPPrefix_iff`, `Optimization.DecisionDiagram.IsDPCoarsening.mem_reachableStates_iff_exists`, `Optimization.DecisionDiagram.IsDPCoarsening.reachableStates_eq_image`, `Optimization.DecisionDiagram.IsDPCoarsening.card_reachableStates_le`, `Optimization.DecisionDiagram.IsDPCoarsening.card_reachableStates_lt_of_merge`, `Optimization.DecisionDiagram.IsDPCoarsening.card_layerNodes_le`, `Optimization.DecisionDiagram.IsDPCoarsening.card_layerNodes_lt_of_merge`, `Optimization.DecisionDiagram.IsDPCoarsening.card_topDownNode_le`, `Optimization.DecisionDiagram.IsDPCoarsening.card_topDownNode_lt_of_merge`.
- **3-stage strict-reduction witness**: `Optimization.DecisionDiagram.knapsackTreeDP`, `Optimization.DecisionDiagram.knapsackWeightDP`, `Optimization.DecisionDiagram.isDPCoarsening_knapsack`, `Optimization.DecisionDiagram.knapsack_coarsening_strict_reduction`.

**Sources**: [Conforti, Cornuéjols & Zambelli 2014](https://doi.org/10.1007/978-3-319-11008-0), *Integer Programming*; [Diestel 2025](https://doi.org/10.1007/978-3-662-70107-2), *Graph Theory*; [Bergman, Cire, van Hoeve & Hooker 2016](https://doi.org/10.1287/ijoc.2015.0648), *Discrete Optimization with Decision Diagrams*


