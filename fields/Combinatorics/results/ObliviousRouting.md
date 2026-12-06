# Oblivious Routing

Area `PaperLib.Combinatorics.ObliviousRouting` of DeepMind's PaperLib: 8 modules, 420 public theorems, 118 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Decomposition` | 96 | Binary Hierarchical Partition Trees and Haar Orthogonal Demands |
| `HopClustering` | 65 | Hop-Constrained Complete Metrics and Hop-Shift Padded Clustering |
| `HopConstrained` | 53 | Hop-Constrained Oblivious Routing and Tree-Based Congestion Transfer |
| `HopPaddedTree` | 35 | Hop-Shift Padded Cluster Hierarchy and Partial Tree Embeddings |
| `HopTreeEmbedding` | 10 | Haeupler–Hershkowitz–Zuzic Hop-Constrained Partial Tree Embedding Theorem |
| `PartialTreeEmbedding` | 53 | Partial Tree Embeddings and Hop-Constrained Tree Distributions |
| `RackeConstructions` | 28 | Explicit Räcke Decompositions and Witnesses (under standard Lean axioms) |
| `RackeTree` | 80 | Oblivious Multicommodity Routing and Räcke Decomposition Trees |

### Binary Hierarchical Partition Trees and Haar Orthogonal Demands

`PaperLib.Combinatorics.ObliviousRouting.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ObliviousRouting/Decomposition.lean) · 96 public theorems · 32 definitions · 1,448 lines

Flags: 2 formalization caveats

Combinatorial and discrete harmonic-analysis infrastructure for hierarchical partitions of finite sets: rooted and binary partition trees, weight-balanced binarization, subset-average telescoping, and Haar orthogonal tree demands with geometric ancestor-sum bounds.

**Main declarations**

- **Partition trees**: `Finset.RootedPartitionTree`, `Finset.BinaryPartitionTree`, `Finset.BinaryPartitionTree.IsPartition`, `Finset.BinaryPartitionTree.subtrees`, `Finset.BinaryPartitionTree.internals`, `Finset.BinaryPartitionTree.clusters`, `Finset.BinaryPartitionTree.IsPartition.card_internals_add_one`, `Finset.BinaryPartitionTree.IsPartition.mem_subtrees_iff_support_subset`, `Finset.BinaryPartitionTree.ancestorChain`, `Finset.BinaryPartitionTree.lca`, `Finset.BinaryPartitionTree.IsPartition.card_separating_internals_le_one`, `Finset.BinaryPartitionTree.IsPartition.card_incident_internals_le`.
- **Weight-balanced binarization**: `Finset.BinaryPartitionTree.IsRootBalanced`, `Finset.BinaryPartitionTree.IsTwoStepBalanced`, `Finset.BinaryPartitionTree.IsTwoStepBalanced.card_support_le_pow`, `Finset.BinaryPartitionTree.IsTwoStepBalanced.depth_le_clog`, `Finset.BinaryPartitionTree.ofFinset`, `Finset.RootedPartitionTree.binarize`, `Finset.RootedPartitionTree.isTwoStepBalanced_binarize`, `Finset.RootedPartitionTree.clusters_subset_binarize`.
- **Subset averages & telescoping**: `Finset.subsetAvg`, `Finset.abs_subsetAvg_sub_union_left_le`, `Finset.BinaryPartitionTree.maxSiblingDiff`, `Finset.BinaryPartitionTree.IsPartition.abs_sub_subsetAvg_le_depth_mul`, `Finset.BinaryPartitionTree.IsPartition.abs_sub_le_two_mul_depth_mul`.
- **Haar orthogonal demands**: `Finset.BinaryPartitionTree.haarPairDemand`, `Finset.BinaryPartitionTree.haarDemand`, `Finset.BinaryPartitionTree.sum_haarPairDemand_net_eq_haarDemand`, `Finset.BinaryPartitionTree.IsPartition.haarDemand_orthogonal`, `Finset.BinaryPartitionTree.IsPartition.haarDemand_self`, `Finset.BinaryPartitionTree.IsTwoStepBalanced.sum_abs_sum_haarDemand_le`, `Finset.BinaryPartitionTree.IsTwoStepBalanced.sum_cut_haarPairDemand_le`.
- **Witnesses**: `Finset.exists_nontrivial_rootedPartitionTree`, `Finset.exists_nontrivial_not_rootedPartitionTree_isPartition`, `Finset.exists_nontrivial_not_rootedPartitionTree_isWellBalanced`, `Finset.exists_nontrivial_binaryPartitionTree`, `Finset.exists_nontrivial_not_binaryPartitionTree_isPartition`, `Finset.exists_nontrivial_not_isRootBalanced`, `Finset.exists_nontrivial_not_isTwoStepBalanced`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Binary Hierarchical Partition Trees and Haar Orthogonal Demands. (25 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gupta, Newman, Rabinovich & Sinclair 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Binary Hierarchical Partition Trees and Haar Orthogonal Demands. (25 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gupta, Newman, Rabinovich & Sinclair 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Binary Hierarchical Partition Trees and Haar Orthogonal Demands. (25 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gupta, Newman, Rabinovich & Sinclair 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Binary Hierarchical Partition Trees and Haar Orthogonal Demands. (21 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gupta, Newman, Rabinovich & Sinclair 2004)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*; [Charikar, Chekuri, Goel et al. 2002](https://doi.org/10.1109/sfcs.1998.743488), *Approximating a finite metric by a small number of tree metrics*; [Gupta, Newman, Rabinovich & Sinclair 2004](https://doi.org/10.1007/s00493-004-0015-x), *Cuts, Trees and ℓ1-Embeddings of Graphs*


### Hop-Constrained Complete Metrics and Hop-Shift Padded Clustering

`PaperLib.Combinatorics.ObliviousRouting.HopClustering` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ObliviousRouting/HopClustering.lean) · 65 public theorems · 14 definitions · 1,205 lines

Flags: 1 formalization caveat

This module provides reusable standard-Lean-axiom infrastructure for hop-constrained weighted distances on complete graphs and finite hop-shift padded decompositions:

1. **Real-valued bounded-hop distances (`SimpleGraph.completeHopDist`)**: finite-valued `hopWeightedDist` on `completeGraph V` for hop budgets `s ≥ 1`, triangle inequality, monotonicity in `s`, polynomial upper and lower bounds under `HasPolyBoundedWeights`, and shortest-path attainment.
2. **Finite uniform distributions and permutation minimizer bounds**: `PMF.uniformFintype`, exact uniform-map expectation formulas (`toReal_tsum_indicator_uniformFintype_map`, `summable_and_tsum_uniformFintype_map`), permutation minimizer `finArgmin` with exact `Equiv.swap` probability identities, discrete harmonic-series chain telescoping, and clamped Dyadic-scale interval counting bounds.
3. **Hop-shift padded clustering (`SimpleGraph.clusterCenter`, `SimpleGraph.isClusterActive`, `SimpleGraph.survivingSet`)**: geometrically separated ball-carving across `L = O_C(log n)` distance scales and `T = O_C(log^2 n / ε)` hop shifts, boundary scale stabilization, and the vertex-exclusion bound `card_filter_not_mem_survivingSet_le`.

**Public declarations** (extracted from source; the module docstring lists none)

`completeHopDist`, `hopWeightedDist_completeGraph_ne_top`, `coe_completeHopDist`, `completeHopDist_eq_of_eq_coe`, `completeHopDist_nonneg`, `completeHopDist_self`, `completeHopDist_symm`, `completeHopDist_anti`, `completeHopDist_triangle`, `completeHopDist_le_weight`, `completeHopDist_le_of_poly`, `rpow_neg_le_completeHopDist`, `exists_isPath_completeHopDist`, `uniformFintype`, `toReal_tsum_indicator_uniformFintype_map`, `summable_and_tsum_uniformFintype_map`, `finArgmin`, `card_filter_finArgmin_eq_mul`, `card_filter_finArgmin_notMem_mul`, `sum_clamped_sub_le`, `card_filter_scale_interval_mul_le`, `scaleExp`, `numScales`, `numScaleShifts`, `numHopShifts`, `scaleRadius`, `smallHops`, `largeHops`, `hopBall`, `clusterCenter`, `isClusterActive`, `survivingSet`, `card_filter_not_isClusterActive_le`, `card_filter_not_mem_survivingSet_le`

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Hop-Constrained Complete Metrics and Hop-Shift Padded Clustering. (25 declarations; Bartal 1998; Botton, Fortz, Gouveia & Poss 2011; Gouveia, Simonetti & Uchoa 2009)
- *theorem, related* — Supporting lemmas for Hop-Constrained Complete Metrics and Hop-Shift Padded Clustering. (20 declarations; Bartal 1998; Botton, Fortz, Gouveia & Poss 2011; Gouveia, Simonetti & Uchoa 2009)
- *theorem, related* — Theorems proved under standard Lean axioms in Hop-Constrained Complete Metrics and Hop-Shift Padded Clustering. (20 declarations; Bartal 1998; Botton, Fortz, Gouveia & Poss 2011; Gouveia, Simonetti & Uchoa 2009)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*; [Botton, Fortz, Gouveia & Poss 2011](https://doi.org/10.1287/ijoc.1110.0472), *Benders Decomposition for the Hop-Constrained Survivable Network Design Problem*; [Gouveia, Simonetti & Uchoa 2009](https://doi.org/10.1007/s10107-009-0297-2), *Modeling hop-constrained and diameter-constrained minimum spanning tree problems as Steiner tree problems over layered graphs*


### Hop-Constrained Oblivious Routing and Tree-Based Congestion Transfer

`PaperLib.Combinatorics.ObliviousRouting.HopConstrained` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ObliviousRouting/HopConstrained.lean) · 53 public theorems · 12 definitions · 1,454 lines

This module develops infrastructure (under standard Lean axioms) for hop-constrained oblivious routing on finite graphs:

1. **Routing schemes, expected edge flow, and congestion**: `SimpleGraph.HopRoutingScheme`, `SimpleGraph.PartialHopRoutingScheme`, `SimpleGraph.walkExpectedEdgeCount`, `SimpleGraph.hopFlowENN`, `SimpleGraph.hopCongestionENN`, cycle simplification via `SimpleGraph.bypassScheme`, guarded hop-constrained optimal congestion `SimpleGraph.optHopCongestion`, `SimpleGraph.IsHopObliviousRouting`, and `SimpleGraph.IsPartialHopObliviousRouting`.
2. **Unit-capacity demand $\mathcal{D}^{(1)}$ and tree-based routing reduction**: `SimpleGraph.d1Demand`, `SimpleGraph.optHopCongestion_d1Demand_le_two`, `SimpleGraph.treeBasedRouting`, and the standard Lean axioms transfer theorems `SimpleGraph.hopCongestionENN_treeBasedRouting_le_half_mul_of_d1Demand` and `SimpleGraph.hopCongestionENN_treeBasedRouting_le_of_d1Demand`.
3. **Polynomial weight bounds and logarithmic positivity**: `SimpleGraph.HasPolyBoundedWeights`, `SimpleGraph.one_lt_log_card_add_two`, and `SimpleGraph.one_lt_log_log_card_add_two_div`.
4. **Nontrivial positive and negative witnesses**: an optimal `(β = 1, α = 1)` 1-hop oblivious routing on `completeGraph (Fin 2)` and impossibility / `⊤`-congestion witnesses on `⊥ : SimpleGraph (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`HopRoutingScheme`, `PartialHopRoutingScheme`, `HopRoutingScheme.connected`, `walkExpectedEdgeCount`, `walkExpectedEdgeCount_bypass_le`, `walkExpectedEdgeCount_le_of_length_le`, `walkExpectedEdgeCount_eq_ofReal_of_length_le`, `hopFlowENN`, `hopFlowENN_mono_demand`, `hopFlowENN_add`, `hopFlowENN_smul`, `hopCongestionENN`, `hopCongestionENN_le_iff`, `hopCongestionENN_add_le`, `hopCongestionENN_smul`, `bypassScheme`, `bypassScheme_isPath`, `bypassScheme_length_le`, `walkExpectedEdgeCount_bypassScheme_le`, `hopFlowENN_bypassScheme_le`, `hopCongestionENN_bypassScheme_le`, `optHopCongestion`, `optHopCongestion_eq_top_of_lt_edist`, `optHopCongestion_le_of_hopRoutingScheme`, `optHopCongestion_le_of_walks`, `optHopCongestion_anti_hop`, `optHopCongestion_eq_min_card`, `optHopCongestion_mono_graph`, `optHopCongestion_mono_demand`, `sum_offDiag_le_optHopCongestion`, `IsHopObliviousRouting`, `IsPartialHopObliviousRouting`, `IsPartialHopObliviousRouting.exists_hopRoutingScheme`, `d1Demand`, `two_mul_sum_edgeFinset_eq_sum_adj`, `optHopCongestion_d1Demand_le_two`, `treeBasedRouting`, `hopCongestionENN_treeBasedRouting_le_half_mul_of_d1Demand`, `hopCongestionENN_treeBasedRouting_le_of_d1Demand`, `HasPolyBoundedWeights` …

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Hop-Constrained Oblivious Routing and Tree-Based Congestion Transfer. (19 declarations; Botton, Fortz, Gouveia & Poss 2011; Gouveia, Simonetti & Uchoa 2009; Huygens, Mahjoub & Pesneau 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Hop-Constrained Oblivious Routing and Tree-Based Congestion Transfer. (25 declarations; Botton, Fortz, Gouveia & Poss 2011; Gouveia, Simonetti & Uchoa 2009; Huygens, Mahjoub & Pesneau 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Hop-Constrained Oblivious Routing and Tree-Based Congestion Transfer. (9 declarations; Botton, Fortz, Gouveia & Poss 2011; Gouveia, Simonetti & Uchoa 2009; Huygens, Mahjoub & Pesneau 2004)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Botton, Fortz, Gouveia & Poss 2011](https://doi.org/10.1287/ijoc.1110.0472), *Benders Decomposition for the Hop-Constrained Survivable Network Design Problem*; [Gouveia, Simonetti & Uchoa 2009](https://doi.org/10.1007/s10107-009-0297-2), *Modeling hop-constrained and diameter-constrained minimum spanning tree problems as Steiner tree problems over layered graphs*; [Huygens, Mahjoub & Pesneau 2004](https://doi.org/10.1137/s0895480102419445), *Two Edge-Disjoint Hop-Constrained Paths and Polyhedra*


### Hop-Shift Padded Cluster Hierarchy and Partial Tree Embeddings

`PaperLib.Combinatorics.ObliviousRouting.HopPaddedTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ObliviousRouting/HopPaddedTree.lean) · 35 public theorems · 8 definitions · 1,024 lines

Flags: 1 formalization caveat

This module assembles the hop-shift padded cluster hierarchy of `PaperLib.Combinatorics.ObliviousRouting.HopClustering` into rooted dominating partial tree embeddings (`SimpleGraph.WeightedPartialTreeEmbedding`):

1. **Hierarchical clusters, parent pointers, and tree acyclicity**: `SimpleGraph.sameCluster`, `SimpleGraph.clusterRep`, `SimpleGraph.jumpLevel`, `SimpleGraph.treeParent`, `SimpleGraph.paddedTree`, and `SimpleGraph.paddedTree_isTree`.
2. **Dominating partial tree embedding (`SimpleGraph.paddedWeightedEmbedding`)**: edge paths of bounded hop length `O(h * L * T)`, geometric tree weights `2 * scaleRadius K M i m`, walk-length bound `paddedWeightedEmbedding_walk_length_le`, domination `paddedWeightedEmbedding_isDominating`, and distance-stretch upper bound `treeDist_le_of_sameCluster` for points merged at level `i`.

**Public declarations** (extracted from source; the module docstring lists none)

`sameCluster`, `clusterRep`, `jumpLevel`, `treeParent`, `paddedTree`, `paddedTree_isTree`, `paddedEdgeWalk`, `paddedEdgeWeight`, `paddedWeightedEmbedding`, `paddedWeightedEmbedding_isDominating`, `paddedWeightedEmbedding_walk_length_le`, `treeDist_le_of_sameCluster`

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Hop-Shift Padded Cluster Hierarchy and Partial Tree Embeddings. (25 declarations; Bartal 1998; Gouveia, Simonetti & Uchoa 2009; Huygens, Mahjoub & Pesneau 2004)
- *theorem, related* — Supporting lemmas for Hop-Shift Padded Cluster Hierarchy and Partial Tree Embeddings. (6 declarations; Bartal 1998; Gouveia, Simonetti & Uchoa 2009; Huygens, Mahjoub & Pesneau 2004)
- *theorem, related* — Theorems proved under standard Lean axioms in Hop-Shift Padded Cluster Hierarchy and Partial Tree Embeddings. (4 declarations; Bartal 1998; Gouveia, Simonetti & Uchoa 2009; Huygens, Mahjoub & Pesneau 2004)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*; [Gouveia, Simonetti & Uchoa 2009](https://doi.org/10.1007/s10107-009-0297-2), *Modeling hop-constrained and diameter-constrained minimum spanning tree problems as Steiner tree problems over layered graphs*; [Huygens, Mahjoub & Pesneau 2004](https://doi.org/10.1137/s0895480102419445), *Two Edge-Disjoint Hop-Constrained Paths and Polyhedra*


### Haeupler–Hershkowitz–Zuzic Hop-Constrained Partial Tree Embedding Theorem

`PaperLib.Combinatorics.ObliviousRouting.HopTreeEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ObliviousRouting/HopTreeEmbedding.lean) · 10 public theorems · 3 definitions · 1,445 lines

This module provides base cases, hypothesis-sharpness counterexamples, an unconditional proof under standard Lean axioms of the Haeupler–Hershkowitz–Zuzic hop-constrained partial tree embedding theorem (`SimpleGraph.haeuplerHershkowitzZuzic_partialEmbeddingDistrib`), and its standard specializations:

**Main declarations**

- Base cases: `SimpleGraph.exists_pure_hopPartialEmbeddingDistrib_completeGraph_fin_two`, `SimpleGraph.exists_pure_hopPartialEmbeddingDistrib_completeGraph_unit`.
- Hypothesis-sharpness counterexamples and `K_3` threshold: `SimpleGraph.not_exists_hopPartialEmbeddingDistrib_bot_fin_two`, `SimpleGraph.not_exists_hopPartialEmbeddingDistrib_top_fin_three_eps_zero_beta_lt_two`, `SimpleGraph.exists_pure_hopPartialEmbeddingDistrib_top_fin_three_beta_one`.
- Main theorem (under standard Lean axioms): `SimpleGraph.haeuplerHershkowitzZuzic_partialEmbeddingDistrib`.
- Specializations: `SimpleGraph.haeuplerHershkowitzZuzic_partialEmbeddingDistrib_one`, `SimpleGraph.haeuplerHershkowitzZuzic_partialEmbeddingDistrib_expected_walk_weight`, `SimpleGraph.haeuplerHershkowitzZuzic_partialTreeEmbedding_expected_walk_weight`, `SimpleGraph.haeuplerHershkowitzZuzic_partialEmbeddingDistrib_unit`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Haeupler–Hershkowitz–Zuzic Hop-Constrained Partial Tree Embedding Theorem. (10 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gouveia, Simonetti & Uchoa 2009)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*; [Charikar, Chekuri, Goel et al. 2002](https://doi.org/10.1109/sfcs.1998.743488), *Approximating a finite metric by a small number of tree metrics*; [Gouveia, Simonetti & Uchoa 2009](https://doi.org/10.1007/s10107-009-0297-2), *Modeling hop-constrained and diameter-constrained minimum spanning tree problems as Steiner tree problems over layered graphs*


### Partial Tree Embeddings and Hop-Constrained Tree Distributions

`PaperLib.Combinatorics.ObliviousRouting.PartialTreeEmbedding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ObliviousRouting/PartialTreeEmbedding.lean) · 53 public theorems · 15 definitions · 807 lines

Flags: 3 formalization caveats

This module develops standard Lean axioms foundational infrastructure for partial tree embeddings and $h$-hop partial embedding distributions on simple graphs `SimpleGraph V`:

1. **Bounded-hop walk finiteness and edge-transfer helper**: `SimpleGraph.Walk.edgeCount_transfer` and `SimpleGraph.Walk.finite_length_le` proving finiteness of length-bounded walk spaces on finite vertex types.
2. **Partial tree embeddings (`SimpleGraph.PartialTreeEmbedding`)**: tree embeddings `(T, T^G)` on vertex subsets `vertices : Set V` mapping tree edges to `G`-walks, canonical tree-geodesic walks `PartialTreeEmbedding.walk`, edge-multiplicity triangle inequality (`PartialTreeEmbedding.edgeCount_walk_triangle`), walk-decomposition inequalities (`PartialTreeEmbedding.partialWalkEdgeCount_le_sum`, `PartialTreeEmbedding.edgeCount_walk_le_sum_partialWalkEdgeCount`), supergraph transport (`PartialTreeEmbedding.mapOfLE`), spanning-tree constructors (`PartialTreeEmbedding.ofSpanningTree`), and finiteness under uniform hop bounds (`PartialTreeEmbedding.finite_walk_length_le`).
3. **Weighted partial tree embeddings and domination (`SimpleGraph.WeightedPartialTreeEmbedding`)**: nonnegative tree edge weights `treeWeight`, weighted tree distances `treeDist` and totalized pair distances `pairDist`, agreement with `SimpleGraph.weightedDist`, domination `IsDominating`, and the walk-weight bound `IsDominating.weight_walk_le_treeDist`.
4. **$h$-hop partial embedding distributions (`SimpleGraph.IsHopPartialEmbeddingDistrib`)**: hop stretch, exclusion probability, and expected distance stretch guarantees, monotonicity in `(β, ε, α)`, and expected `G`-walk weight bounds.
5. **Nontrivial positive and negative witnesses**: a complete bounded-hop dominating embedding of `completeGraph (Fin 3)` via `pathGraph 3`, and nonexistence of complete partial tree embeddings on `⊥ : SimpleGraph (Fin 2)`.

**Public declarations** (extracted from source; the module docstring lists none)

`Walk.finite_length_le`, `PartialTreeEmbedding`, `IsComplete`, `glueWalk`, `walk`, `walk_reverse`, `walk_adj`, `edgeCount_glueWalk_bypass_le`, `edgeCount_walk_triangle`, `partialWalkEdgeCount`, `partialWalkEdgeCount_le_sum`, `edgeCount_walk_le_sum_partialWalkEdgeCount`, `mapOfLE`, `ofSpanningTree`, `finite_walk_length_le`, `WeightedPartialTreeEmbedding`, `treeDist`, `treeDist_nonneg`, `treeDist_symm`, `treeDist_adj`, `treeDist_triangle`, `treeDist_eq_weightedDist`, `pairDist`, `pairDist_nonneg`, `pairDist_symm`, `IsDominating`, `IsDominating.weight_walk_le_treeDist`, `ofWeightedSpanningTree`, `ofWeightedSpanningTree_isDominating`, `IsHopPartialEmbeddingDistrib`, `IsHopPartialEmbeddingDistrib.mono`, `WeightedPartialTreeEmbedding.pairWalkWeight`, `IsHopPartialEmbeddingDistrib.expected_walk_weight_le`, `exists_nontrivial_partialTreeEmbedding_top_fin_three`, `not_exists_complete_partialTreeEmbedding_bot_fin_two`

**Literature-linked results**

- *theorem, related* — Supporting lemmas for Partial Tree Embeddings and Hop-Constrained Tree Distributions. (25 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Dahl 1999)
- *theorem, related* — Supporting lemmas for Partial Tree Embeddings and Hop-Constrained Tree Distributions. (7 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Dahl 1999)
- *theorem, related* — Theorems proved under standard Lean axioms in Partial Tree Embeddings and Hop-Constrained Tree Distributions. (21 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Dahl 1999)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*; [Charikar, Chekuri, Goel et al. 2002](https://doi.org/10.1109/sfcs.1998.743488), *Approximating a finite metric by a small number of tree metrics*; [Dahl 1999](https://doi.org/10.1016/s0167-6377(99)00025-5), *Notes on polyhedra associated with hop-constrained paths*


### Explicit Räcke Decompositions and Witnesses (under standard Lean axioms)

`PaperLib.Combinatorics.ObliviousRouting.RackeConstructions` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ObliviousRouting/RackeConstructions.lean) · 28 public theorems · 13 definitions · 920 lines

Unconditional (under standard Lean axioms) Räcke decompositions on complete graphs (`⊤`, height `1`, congestion `2`), general finite trees (`G.IsTree`, exact congestion `1`), and dyadic path/cycle graphs (`pathGraph n`, `cycleGraph n`, height `≤ ⌈log₂ n⌉`, congestion `2 ⌈log₂ n⌉`), plus concrete `[Nontrivial]` positive (`K_4`, `cycleGraph 4`) and negative (`⊥ : SimpleGraph (Fin 2)`) witnesses.

**Main declarations**

- Complete graphs: `completeGraphRouting`, `completeGraphRackeDecomposition`, `completeGraphRackeDecomposition_{height, isRatioBalanced, isLCALocal, hasHubFlowDecomposition}`, `hasRackeDecomposition_top`, `admitsHHRRackeRouting_top`.
- Trees: `IsTree.treePath`, `IsTree.treeSubtree`, `IsTree.treeRouting`, `IsTree.treeRackeDecomposition`, `IsTree.exists_rackeDecomposition_congestion_one`.
- Paths & cycles: `SimpleGraph.finInterval`, `SimpleGraph.dyadicIntervals`, `SimpleGraph.pathHubFlow`, `SimpleGraph.pathRouting`, `SimpleGraph.dyadicRackeDecomposition`, `SimpleGraph.pathGraphRackeDecomposition`, `SimpleGraph.cycleGraphRackeDecomposition`, `SimpleGraph.hasRackeDecomposition_pathGraph`, `SimpleGraph.hasRackeDecomposition_cycleGraph`, `SimpleGraph.admitsHHRRackeRouting_pathGraph`, `SimpleGraph.admitsHHRRackeRouting_cycleGraph`.
- Witnesses: `SimpleGraph.hasRackeDecomposition_top_fin_four`, `SimpleGraph.admitsHHRRackeRouting_top_fin_four`, `SimpleGraph.hasRackeDecomposition_cycleGraph_four`, `SimpleGraph.admitsHHRRackeRouting_cycleGraph_four`, `SimpleGraph.not_hasRackeDecomposition_bot_fin_two`, `SimpleGraph.not_admitsHHRRackeRouting_bot_fin_two`.

**Literature-linked results**

- *theorem, related* — Theorems proved under standard Lean axioms in Explicit Räcke Decompositions and Witnesses. (25 declarations; Bartal 1998; Gupta, Newman, Rabinovich & Sinclair 2004; Madry 2010)
- *theorem, related* — Theorems proved under standard Lean axioms in Explicit Räcke Decompositions and Witnesses. (3 declarations; Bartal 1998; Gupta, Newman, Rabinovich & Sinclair 2004; Madry 2010)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*; [Gupta, Newman, Rabinovich & Sinclair 2004](https://doi.org/10.1007/s00493-004-0015-x), *Cuts, Trees and ℓ1-Embeddings of Graphs*; [Madry 2010](https://doi.org/10.1145/1806689.1806708), *Faster approximation schemes for fractional multicommodity flow problems via dynamic graph algorithms*


### Oblivious Multicommodity Routing and Räcke Decomposition Trees

`PaperLib.Combinatorics.ObliviousRouting.RackeTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/ObliviousRouting/RackeTree.lean) · 80 public theorems · 21 definitions · 799 lines

Theory of skew-symmetric graph flows, oblivious multicommodity routing templates, cut demand, and Räcke hierarchical cut-based decomposition trees on finite simple graphs `SimpleGraph V`. Unconditional constructions under standard Lean axioms on complete graphs, finite trees, paths, and cycles live in `PaperLib.Combinatorics.ObliviousRouting.RackeConstructions`.

**Main declarations**

- Flows: `SimpleGraph.IsGraphFlow`, `SimpleGraph.flowDiv`, `SimpleGraph.sum_flowDiv_eq_zero`, `SimpleGraph.sum_flowDiv_subset`, `SimpleGraph.abs_sum_flowDiv_subset_le`, `SimpleGraph.IsUnitFlow`, `SimpleGraph.edgeUnitFlow`, `SimpleGraph.Walk.toUnitFlow`, `SimpleGraph.Walk.isUnitFlow_toUnitFlow`, `SimpleGraph.Walk.IsTrail.abs_toUnitFlow_eq_ite`, `SimpleGraph.Walk.IsTrail.abs_toUnitFlow_le_one`.
- Oblivious routing & cuts: `SimpleGraph.ObliviousRouting`, `ObliviousRouting.routeMatrix`, `ObliviousRouting.routeDemand`, `ObliviousRouting.edgeLoad`, `SimpleGraph.cutDemand`, `SimpleGraph.cutDemand_biUnion_le`, `ObliviousRouting.cutDemand_le_card_edgeBoundaryFinset_mul`, `ObliviousRouting.connected`, `ObliviousRouting.HasCutCongestion`.
- Räcke decompositions: `SimpleGraph.RackeDecomposition`, `RackeDecomposition.clusterDepth`, `RackeDecomposition.height`, `RackeDecomposition.hasCutCongestion`, `RackeDecomposition.edgeLoad_le_of_isEdgeConnected`, `RackeDecomposition.IsRatioBalanced`, `RackeDecomposition.lca`, `RackeDecomposition.IsLCALocal`, `RackeDecomposition.HasHubFlowDecomposition`, `SimpleGraph.HasRackeDecomposition`, `SimpleGraph.AdmitsHHRRackeRouting`.

**Literature-linked results**

- *theorem, close match* — Theorems proved under standard Lean axioms in Oblivious Multicommodity Routing and Räcke Decomposition Trees. (25 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gupta, Newman, Rabinovich & Sinclair 2004)
- *theorem, close match* — Theorems proved under standard Lean axioms in Oblivious Multicommodity Routing and Räcke Decomposition Trees. (25 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gupta, Newman, Rabinovich & Sinclair 2004)
- *theorem, close match* — Theorems proved under standard Lean axioms in Oblivious Multicommodity Routing and Räcke Decomposition Trees. (25 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gupta, Newman, Rabinovich & Sinclair 2004)
- *theorem, close match* — Theorems proved under standard Lean axioms in Oblivious Multicommodity Routing and Räcke Decomposition Trees. (5 declarations; Bartal 1998; Charikar, Chekuri, Goel et al. 2002; Gupta, Newman, Rabinovich & Sinclair 2004)

**Sources**: [Korte & Vygen 2012](https://doi.org/10.1007/978-3-642-24488-9), *Combinatorial Optimization*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Bartal 1998](https://doi.org/10.1145/276698.276725), *On approximating arbitrary metrices by tree metrics*; [Charikar, Chekuri, Goel et al. 2002](https://doi.org/10.1109/sfcs.1998.743488), *Approximating a finite metric by a small number of tree metrics*; [Gupta, Newman, Rabinovich & Sinclair 2004](https://doi.org/10.1007/s00493-004-0015-x), *Cuts, Trees and ℓ1-Embeddings of Graphs*


