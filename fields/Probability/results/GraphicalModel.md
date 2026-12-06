# Graphical Model

Area `PaperLib.Probability.GraphicalModel` of DeepMind's PaperLib: 29 modules, 1,474 public theorems, 340 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BayesianNetwork` | 60 | Bayesian Networks, Chain-Rule Factorization, and Lauritzen–Verma–Pearl Equivalence |
| `BeliefPropagation` | 77 | Exact Sum-Product Message Passing on Trees and the Chow–Liu Decomposition |
| `ClusterTreeExactness` | 20 | Junction-Tree Sum-Product Stabilization and Exact Cluster Marginals |
| `ColliderWalk` | 18 | Collider Distance, Minimal-Score Trails, and Descending Collider Walks |
| `DSeparation` | 67 | Ancestral Subsets, Moral Graphs, Active Trails, and d-Separation |
| `DsepCompleteness` | 1 | Completeness of d-Separation for Discrete Bayesian Networks |
| `EssentialGraph` | 45 | Pattern Graphs, Essential Graphs (CPDAGs), and Meek–AMP Characterization |
| `FactorGraph` | 76 | Clustered Factor Graphs and Discounted Belief Propagation |
| `FactorGraph/Basic` | 53 | Factor Graphs, Gibbs Factorizations, Tanh Belief Propagation, and Girth Characterization |
| `FactorGraph/BetheFreeEnergy` | 32 | Bethe Free Energy, Paramagnetic Fixed Point, and Acyclic Exactness |
| `FactorGraph/BucketElimination` | 19 | Bucket Elimination and Mini-Bucket Upper Bounds on Binary Factor Potentials |
| `Faithfulness` | 30 | Almost-Everywhere Faithfulness of Bayesian Networks |
| `Gaussian` | 47 | Gaussian Graphical Models: Precision Zeros, Conditional Independence, and Cones |
| `Graphoid` | 120 | Graphoids, Vertex Separation, and Measure-Theoretic Conditional Independence |
| `HammersleyClifford` | 58 | Gibbs Clique Potentials, Canonical Möbius Inversion, and the Hammersley–Clifford Theorem |
| `HilbertContraction` | 62 | Hilbert's Projective Metric, Birkhoff–Bushell Contraction, and Perron–Frobenius Fixed Points |
| `HueslerReissExceedance` | 12 | Uniform Marginal Exceedance Probabilities and Second-Order Regular Variation for Hüsler–Reiss Laws |
| `HueslerReissMatrix` | 44 | Hüsler–Reiss Variogram Matrices, Centering Projections, and Precision Matrices |
| `HueslerReissPareto` | 65 | Hüsler–Reiss Multivariate Pareto Distributions and Extremal Graphical Models |
| `JunctionFactorization` | 50 | Junction-Tree Factorization for Chordal and Distance-Chordal Markov Fields |
| `MarkovEquivalence` | 47 | Markov Equivalence, Covered-Arc Reversal, and the Verma–Pearl–Chickering Theorem |
| `MarkovRandomField` | 69 | Undirected Markov Properties, Pearl–Paz Equivalence, and Tree-Decomposition Separators |
| `MeekRules` | 66 | Meek's Orientation Rules and Chain-Graph DAG Extensions |
| `MinSum` | 47 | Discrete Factor Graphs and Exact Min-Sum Belief Propagation on Forests |
| `PartiallyDirectedGraph` | 37 | Partially Directed Acyclic Graphs, Chain Graphs, and Consistent DAG Extensions |
| `RecursiveBasis` | 6 | Recursive Basis and Three-Way Completeness of d-Separation |
| `SemiGraphoidClosure` | 38 | Weak Transitivity, Finite Semi-Graphoids, and Recursive Basis Soundness |
| `TreeBroadcasting` | 122 | Symmetric Binary Broadcasting on Regular Trees and Belief Propagation Exactness |
| `VariableElimination/Factors` | 86 | Scoped Factors, Commutative Monoid Structure, and Variable Elimination Carriers |

### Bayesian Networks, Chain-Rule Factorization, and Lauritzen–Verma–Pearl Equivalence

`PaperLib.Probability.GraphicalModel.BayesianNetwork` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/BayesianNetwork.lean) · 60 public theorems · 11 definitions · 1,021 lines

Discrete Bayesian networks over finite acyclic directed graphs (`Digraph V`), uniting topological orderings, conditional probability tables, directed Markov properties, ancestral marginalization, moralization, Lauritzen–Verma–Pearl 4-way equivalence, and Bernstein's XOR collider activation.

**Main declarations**

- `Digraph.IsTopologicalOrdering`, `Digraph.IsLoopless.isTopologicalOrdering_iff_adj_imp_lt`, `Digraph.isAcyclic_iff_isLoopless_and_exists_isTopologicalOrdering`, `Digraph.IsAcyclic.exists_isTopologicalOrdering`, `Digraph.IsTopologicalOrdering.isAncestral_prefix`, `Digraph.IsTopologicalOrdering.inNeighborSet_subset_prefix`, `Digraph.IsTopologicalOrdering.prefix_subset_nonDescendants`
- `ProbabilityTheory.IsCondProbTableFamily`, `ProbabilityTheory.bayesianJointDist`, `ProbabilityTheory.HasBayesianFactorization`, `ProbabilityTheory.IsDirectedGlobalMarkov`, `ProbabilityTheory.IsDirectedLocalMarkov`, `ProbabilityTheory.IsOrderedMarkov`, `ProbabilityTheory.isDirectedGlobalMarkov_blockCondIndep_iff_forall_dSeparated`, `ProbabilityTheory.isDirectedGlobalMarkov_configCondIndep_iff_forall_dSeparated`
- `ProbabilityTheory.cylinderMarginal_bayesianJointDist_of_isAncestral`, `ProbabilityTheory.isProbDist_bayesianJointDist`, `ProbabilityTheory.hasNonnegCliqueFactorization_moralGraph_bayesianJointDist`, `ProbabilityTheory.tfae_lauritzen_verma_pearl`, `ProbabilityTheory.hasBayesianFactorization_iff_isDirectedGlobalMarkov`, `ProbabilityTheory.hasBayesianFactorization_colliderDigraph_bernsteinXor`, `ProbabilityTheory.configCondIndep_colliderDigraph_bernsteinXor_empty`, `ProbabilityTheory.not_configCondIndep_colliderDigraph_bernsteinXor_singleton`, `ProbabilityTheory.exists_nontrivial_bayesianNetwork_witnesses`

**Literature-linked results**

- *theorem, close match* — Topological-ordering acyclicity equivalences, ancestral marginalization, moral-graph clique factorization, Lauritzen-Verma-Pearl equivalence of Bayesian factorization and directed global/local/ordered Markov properties, and collider separation witnesses. (60 declarations; Lauritzen, Dawid, Larsen & Leimer 1990; Lauritzen & Spiegelhalter 1988)

**Sources**: [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Lauritzen & Spiegelhalter 1988](https://doi.org/10.1111/j.2517-6161.1988.tb01721.x), *Local Computations with Probabilities on Graphical Structures and Their Application to Expert Systems*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Exact Sum-Product Message Passing on Trees and the Chow–Liu Decomposition

`PaperLib.Probability.GraphicalModel.BeliefPropagation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/BeliefPropagation.lean) · 77 public theorems · 23 definitions · 1,097 lines

Synchronous sum-product (belief propagation) message passing on finite undirected graphical models with node and symmetric pairwise potentials: $|V|$-step convergence on finite acyclic graphs, exact single-node and edge beliefs on finite trees, a loopy three-cycle counterexample, and marginal consistency and the Kullback–Leibler decomposition of Chow–Liu tree projections.

**Main declarations**

- `ProbabilityTheory.IsSymmPairPotential`, `ProbabilityTheory.edgePotential`, `ProbabilityTheory.pairwiseWeight`: symmetric pairwise potentials and graphical weights.
- `ProbabilityTheory.sumProductStep`, `ProbabilityTheory.nodeBelief`, `ProbabilityTheory.edgeBelief`, `ProbabilityTheory.subtreeSet`, `ProbabilityTheory.subtreeMessage`, `ProbabilityTheory.sumProductFixedPoint`: sum-product operator, beliefs, walk-avoiding subtrees, exact subtree messages, and $|V|$-step fixed point.
- `ProbabilityTheory.sumProductStep_iterate_card_eq_of_isAcyclic`, `ProbabilityTheory.existsUnique_sumProductStep_eq`, `ProbabilityTheory.nodeBelief_sumProductFixedPoint_eq_sum`, `ProbabilityTheory.edgeBelief_sumProductFixedPoint_eq_sum`: acyclic convergence and exactness.
- `ProbabilityTheory.loopyUnitMsg`, `ProbabilityTheory.sumProductStep_loopyUnitMsg`, `ProbabilityTheory.not_exists_mul_edgeBelief_loopyUnitMsg_eq`: loopy three-cycle counterexample.
- `ProbabilityTheory.nodeMarginal`, `ProbabilityTheory.pairMarginal`, `ProbabilityTheory.edgeRatio`, `ProbabilityTheory.treeProjection`, `ProbabilityTheory.isProbDist_treeProjection`, `ProbabilityTheory.nodeMarginal_treeProjection`, `ProbabilityTheory.pairMarginal_treeProjection`, `ProbabilityTheory.discreteMultiInfo`, `ProbabilityTheory.discreteMultiInfo_eq_discreteKLDiv`, `ProbabilityTheory.edgeMutualInfo`, `ProbabilityTheory.discreteKLDiv_treeProjection`: Chow–Liu tree projection and Kullback–Leibler identity via `InformationTheory.discreteKLDiv`.

**Literature-linked results**

- *theorem, close match* — Finite-step convergence and uniqueness of synchronous sum-product message passing on acyclic graphs, exact node and edge marginal recovery on trees, and loopy belief propagation inaccuracy on cycles. (47 declarations; Lauritzen & Spiegelhalter 1988; Wainwright & Jordan 2008)
- *theorem, close match* — Exact node and pair marginal matching for tree projections and the Chow-Liu Kullback-Leibler decomposition via multi-information minus spanning-tree edge mutual information. (30 declarations; Chow & Liu 1968; Wainwright & Jordan 2008)

**Sources**: [Lauritzen & Spiegelhalter 1988](https://doi.org/10.1111/j.2517-6161.1988.tb01721.x), *Local Computations with Probabilities on Graphical Structures and Their Application to Expert Systems*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Chow & Liu 1968](https://doi.org/10.1109/tit.1968.1054142), *Approximating discrete probability distributions with dependence trees*; [Wainwright & Jordan 2008](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*


### Junction-Tree Sum-Product Stabilization and Exact Cluster Marginals

`PaperLib.Probability.GraphicalModel.ClusterTreeExactness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/ClusterTreeExactness.lean) · 20 public theorems · 7 definitions · 1,410 lines

Exact subtree factor-to-variable messages, finite-step stabilization in $\lfloor(\mathrm{diam} + 1) / 2\rfloor$ synchronous rounds, exact unnormalized and normalized cluster marginal recovery on finite factor-graph trees satisfying the running intersection property, and concrete overlapping-scope and running-intersection-failure benchmark witnesses, following F. R. Kschischang, B. J. Frey, and H.-A. Loeliger, *IEEE Trans. Inf. Theory* 47(2):498–519 (2001), and S. M. Aji and R. J. McEliece, *IEEE Trans. Inf. Theory* 46(2):325–343 (2000), under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.subtreeFactorMessage`: exact subtree factor-to-variable message summing the product of factor potentials over internal subtree coordinates.
- `ProbabilityTheory.rawSumProductFactorStep_subtreeFactorMessage_of_adj`, `ProbabilityTheory.iterate_rawSumProductFactorStep_eq_of_diam_le`, `ProbabilityTheory.iterate_rawSumProductFactorStep_eq_of_diam`, `ProbabilityTheory.iterate_rawSumProductFactorStep_eq_of_card_le`: fixed-point identity and finite-step stabilization of unnormalized sum-product updates on factor-graph trees.
- `ProbabilityTheory.rawClusterBelief_subtreeFactorMessage_eq_subtype_sum`, `ProbabilityTheory.rawClusterBelief_subtreeFactorMessage_eq_sum_ite`, `ProbabilityTheory.exists_pos_smul_iterate_sumProductFactorStep`, `ProbabilityTheory.sum_rawSumProductFactorStep_iterate_pos`, `ProbabilityTheory.iterate_sumProductFactorStep_eq_normalizeTable_subtreeFactorMessage`, `ProbabilityTheory.clusterBelief_iterate_sumProductFactorStep_eq`, `ProbabilityTheory.clusterBelief_iterate_sumProductFactorStep_eq_of_diam`, `ProbabilityTheory.isProbDist_clusterBelief_iterate_sumProductFactorStep`: exact unnormalized and normalized cluster marginal recovery and probability distribution validity.
- `ProbabilityTheory.overlapTreeGraph`, `ProbabilityTheory.brokenRipTreeGraph`: concrete benchmark witnesses for exactness with overlapping neighbor scopes and failure without running intersection.

**Literature-linked results**

- *theorem, close match* — Finite-round stabilization of unnormalized and normalized sum-product message passing on clustered trees, exact cluster marginal recovery under the running-intersection property, and failure of exactness without running intersection. (20 declarations; Lauritzen & Spiegelhalter 1988; Wainwright & Jordan 2008)

**Sources**: [Lauritzen & Spiegelhalter 1988](https://doi.org/10.1111/j.2517-6161.1988.tb01721.x), *Local Computations with Probabilities on Graphical Structures and Their Application to Expert Systems*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Collider Distance, Minimal-Score Trails, and Descending Collider Walks

`PaperLib.Probability.GraphicalModel.ColliderWalk` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/ColliderWalk.lean) · 18 public theorems · 5 definitions · 950 lines

Flags: 1 formalization caveat

Directed descending walks in acyclic digraphs (`Digraph.IsDirWalk`), shortest directed paths to a conditioning set (`Digraph.colliderDist`, `Digraph.IsAcyclic.exists_shortest_dirWalk_to_C`), collider index sets (`Digraph.colliderIndices`), lexicographic trail scores (`Digraph.trailScore`, `Digraph.exists_min_trailScore`), and the disjointness and start-intersection theorems for shortest descending collider walks along a minimum-score active trail (`Digraph.IsAcyclic.minTrail_dirWalk_inter_eq_start`, `Digraph.IsAcyclic.minTrail_dirWalk_disjoint_of_lt`).

**Main declarations**

- `Digraph.isActiveWalk_append_of_interior`
- `Digraph.IsDirWalk`, `Digraph.isDirWalk_def`, `Digraph.isDirWalk_apply`, `Digraph.IsDirWalk.take`, `Digraph.IsDirWalk.drop`, `Digraph.IsDirWalk.reflTransGen`, `Digraph.IsDirWalk.isPath`, `Digraph.IsAcyclic.exists_isDirWalk_of_reflTransGen`
- `Digraph.colliderDist`, `Digraph.colliderDist_def`, `Digraph.colliderDist_le_of_dirWalk`, `Digraph.IsAcyclic.exists_shortest_dirWalk_to_C`
- `Digraph.colliderIndices`, `Digraph.colliderIndices_def`, `Digraph.mem_colliderIndices_iff`
- `Digraph.sumColliderDist`, `Digraph.sumColliderDist_def`, `Digraph.trailScore`, `Digraph.trailScore_def`, `Digraph.exists_min_trailScore`
- `Digraph.IsAcyclic.minTrail_dirWalk_inter_eq_start`, `Digraph.IsAcyclic.minTrail_dirWalk_disjoint_of_lt`

**Literature-linked results**

- *theorem, close match* — Shortest descending walks from colliders into conditioning sets, existence of minimal-score active walks, and vertex-disjointness properties of descending collider paths in acyclic digraphs. (18 declarations; Lauritzen, Dawid, Larsen & Leimer 1990; Andersson, Madigan & Perlman 1997)

**Sources**: [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Spirtes, Glymour & Scheines 2000](https://doi.org/10.7551/mitpress/1754.001.0001), *Causation, Prediction, and Search*


### Ancestral Subsets, Moral Graphs, Active Trails, and d-Separation

`PaperLib.Probability.GraphicalModel.DSeparation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/DSeparation.lean) · 67 public theorems · 13 definitions · 1,064 lines

Combinatorial and graphoid theory of Pearl's d-separation and Lauritzen–Dawid–Larsen–Leimer ancestral moralization on directed graphs (`Digraph V`) over arbitrary vertex types `V : Type*`, reusing `D.inNeighborSet v`, `D.outNeighborSet v`, and `D.toSimpleGraphInclusive`.

**Main declarations**

- `Digraph.ancestralClosure`, `Digraph.IsAncestral`, `Digraph.isAncestral_iff_ancestralClosure_eq`, `Digraph.nonDescendants`, `Digraph.IsAcyclic.inNeighborSet_subset_nonDescendants`, `Digraph.IsAcyclic.isAncestral_insert_nonDescendants`, `Digraph.IsAcyclic.isSink_induce_insert_nonDescendants`
- `Digraph.moralGraph`, `Digraph.IsImmorality`, `Digraph.isClique_moralGraph_insert_inNeighborSet`, `Digraph.moralGraph_eq_toSimpleGraphInclusive_iff`
- `Digraph.IsActiveWalk`, `Digraph.IsActiveTrail`, `Digraph.DSeparated`, `Digraph.IsAcyclic.exists_isActiveWalk_iff_exists_isActiveTrail`, `Digraph.IsAcyclic.dSeparated_iff_forall_not_isActiveWalk`
- `Digraph.IsAcyclic.dSeparated_iff_separates_moralGraph_induce_ancestralClosure`, `Digraph.IsAcyclic.isCompositionalGraphoid_dSeparated`, `Digraph.IsAcyclic.isGraphoid_dSeparated`, `Digraph.IsAcyclic.isSemiGraphoid_dSeparated`, `Digraph.dSeparated_of_subset_left`, `Digraph.dSeparated_of_subset_right`, `Digraph.IsAcyclic.dSeparated_singleton_nonDescendants`
- `Digraph.colliderDigraph`, `Digraph.colliderTrail`, `Digraph.dSeparated_colliderDigraph_empty`, `Digraph.not_dSeparated_colliderDigraph_singleton`

**Literature-linked results**

- *theorem, close match* — Equivalence between active walks, active simple trails, and moral-graph vertex separation on ancestral subgraphs, compositional graphoid axioms for d-separation, and collider activation examples. (67 declarations; Lauritzen, Dawid, Larsen & Leimer 1990; Andersson, Madigan & Perlman 1997)

**Sources**: [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Completeness of d-Separation for Discrete Bayesian Networks

`PaperLib.Probability.GraphicalModel.DsepCompleteness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/DsepCompleteness.lean) · 1 public theorems · 8 definitions · 1,484 lines

Constructive existence of a conditional probability table family witnessing any failure of d-separation (`Digraph.DSeparated {a} {b} C`) in a finite acyclic digraph `D`, proved under standard Lean axioms via an edge-minimal spanning subdigraph `D' ≤ D` (Geiger–Pearl 1990; Koller–Friedman 2009).

**Main declarations**

- `ProbabilityTheory.exists_isCondProbTableFamily_not_configCondIndep_of_not_dSeparated`

**Literature-linked results**

- *theorem, close match* — Completeness of d-separation for discrete Bayesian networks via explicit conditional probability table families witnessing conditional dependence whenever d-separation fails. (1 declaration; Lauritzen, Dawid, Larsen & Leimer 1990; Darwiche 2003)

**Sources**: [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Darwiche 2003](https://doi.org/10.1145/765568.765570), *A differential approach to inference in Bayesian networks*; [Spirtes, Glymour & Scheines 2000](https://doi.org/10.7551/mitpress/1754.001.0001), *Causation, Prediction, and Search*


### Pattern Graphs, Essential Graphs (CPDAGs), and Meek–AMP Characterization

`PaperLib.Probability.GraphicalModel.EssentialGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/EssentialGraph.lean) · 45 public theorems · 4 definitions · 1,036 lines

This module defines the pattern graph `Digraph.patternGraph` (directing only immoralities), the essential graph / completed PDAG `Digraph.essentialGraph` (directing compelled arcs invariant across the Markov equivalence class), and the class predicate `MixedGraph.IsCPDAG`:

1. **Pattern graphs (`def:gm-pattern-graph`)**:
- `Digraph.patternGraph`: `arc u v` iff `D.Adj u v ∧ ¬ D.Adj v u` and `(u, v)` belongs to an immorality `D.IsImmorality u v w`.
- `Digraph.IsAcyclic.patternGraph_represents_iff` and `Digraph.IsAcyclic.patternGraph_represents_iff_markovEquiv`: consistent DAG extensions of `D.patternGraph` are precisely the DAGs Markov equivalent to `D`.
2. **Essential graphs / CPDAGs (`def:gm-essential-graph`)**:
- `Digraph.essentialGraph` and `MixedGraph.IsCPDAG`.
- `Digraph.IsAcyclic.essentialGraph_arc_iff`, `Digraph.IsAcyclic.essentialGraph_digon_adj_iff`, `Digraph.IsAcyclic.essentialGraph_represents_iff`, and `Digraph.IsAcyclic.essentialGraph_eq_of_markovEquiv`.
3. **Meek–Andersson–Madigan–Perlman characterization (`thm:gm-essential-graph`)**:
- `Digraph.IsAcyclic.not_hasPartiallyDirectedCycle_of_meek13Reach_isMeek13Closed`, `Digraph.IsAcyclic.eq_essentialGraph_of_meek13Reach_patternGraph`, and `Digraph.IsAcyclic.exists_meek13Reach_patternGraph_eq_essentialGraph`: for every finite acyclic digraph `D`, `D.essentialGraph` is the unique Meek 1–3 closure of `D.patternGraph`.
- `Digraph.IsAcyclic.isMeekClosed_essentialGraph`, `Digraph.IsAcyclic.isChainGraph_essentialGraph`, and `Digraph.IsAcyclic.isChordal_digon_essentialGraph`.
4. **Canonical finite witnesses (`rem:gm-essential-graph-witnesses`)**:
- `Digraph.essentialGraph_chainDigraph_eq_ofSimpleGraph`, `Digraph.essentialGraph_midColliderDigraph_arc`, and `MixedGraph.not_isPDAG_directedTriangle`.

**Main declarations**

- `Digraph.patternGraph`, `Digraph.IsAcyclic.patternGraph_represents_self`, `Digraph.IsAcyclic.patternGraph_represents_iff`, `Digraph.IsAcyclic.patternGraph_represents_iff_markovEquiv`
- `Digraph.essentialGraph`, `Digraph.IsAcyclic.essentialGraph_arc_iff`, `Digraph.IsAcyclic.essentialGraph_digon_adj_iff`, `Digraph.IsAcyclic.essentialGraph_represents_self`, `Digraph.IsAcyclic.essentialGraph_represents_iff`, `Digraph.IsAcyclic.essentialGraph_eq_of_markovEquiv`
- `Digraph.IsAcyclic.not_hasPartiallyDirectedCycle_of_meek13Reach_isMeek13Closed`, `Digraph.IsAcyclic.eq_essentialGraph_of_meek13Reach_patternGraph`, `Digraph.IsAcyclic.exists_meek13Reach_patternGraph_eq_essentialGraph`, `Digraph.IsAcyclic.isMeekClosed_essentialGraph`, `Digraph.IsAcyclic.isChainGraph_essentialGraph`, `Digraph.IsAcyclic.isChordal_digon_essentialGraph`
- `MixedGraph.IsCPDAG`, `MixedGraph.IsCPDAG.isChainGraph`, `MixedGraph.IsCPDAG.isChordal_digon`, `MixedGraph.IsCPDAG.isMeekClosed`, `MixedGraph.IsCPDAG.represents_iff_markovEquiv`, `MixedGraph.IsCPDAG.eq_essentialGraph_of_represents`
- `Digraph.essentialGraph_chainDigraph_eq_ofSimpleGraph`, `Digraph.essentialGraph_midColliderDigraph_arc`, `MixedGraph.not_isPDAG_directedTriangle`

**Literature-linked results**

- *theorem, close match* — Andersson-Madigan-Perlman characterization of essential graphs as chain graphs with chordal undirected components closed under Meek orientation rules, and canonical Markov equivalence class representation. (45 declarations; Andersson, Madigan & Perlman 1997; Andersson, Madigan & Perlman 2001)

**Sources**: [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Andersson, Madigan & Perlman 2001](https://doi.org/10.1111/1467-9469.00224), *Alternative Markov Properties for Chain Graphs*; [Spirtes, Glymour & Scheines 2000](https://doi.org/10.7551/mitpress/1754.001.0001), *Causation, Prediction, and Search*


### Clustered Factor Graphs and Discounted Belief Propagation

`PaperLib.Probability.GraphicalModel.FactorGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/FactorGraph.lean) · 76 public theorems · 32 definitions · 873 lines

Flags: 1 formalization caveat

Scoped product configurations, clustered (inflated) bipartite factor graphs, two-stage and lazy sum-product message passing, discounted belief propagation with exponent $\eta \in \mathbb{R}$, and variable-cluster beliefs, following F. R. Kschischang, B. J. Frey, and H.-A. Loeliger, *IEEE Trans. Inf. Theory* 47(2):498–519 (2001), and S. M. Aji and R. J. McEliece, *IEEE Trans. Inf. Theory* 46(2):325–343 (2000), under standard Lean axioms.

**Main declarations**

- `ProbabilityTheory.ScopedCfg`, `ProbabilityTheory.restrictCfg`, `ProbabilityTheory.subRestrictCfg`, `ProbabilityTheory.glueCfg`, `ProbabilityTheory.scopedCfgSplitEquiv`, `ProbabilityTheory.IsSupportedOn`, `ProbabilityTheory.liftSupported`: scoped configurations, restriction/gluing, and scope lifts.
- `ProbabilityTheory.ClusterFactorGraph`, `ProbabilityTheory.ClusterFactorGraph.factorScope`, `ProbabilityTheory.ClusterFactorGraph.nodeScope`, `ProbabilityTheory.ClusterFactorGraph.toSimpleGraph`, `ProbabilityTheory.ClusterFactorGraph.HasRunningIntersection`, `ProbabilityTheory.ClusterFactorGraph.HasDisjointFactorNeighbors`: clustered factor graphs.
- `ProbabilityTheory.globalFactorWeight`, `ProbabilityTheory.normalizeTable`, `ProbabilityTheory.rawDiscountedBPStep`, `ProbabilityTheory.discountedBPStep`, `ProbabilityTheory.rawSumProductFactorStep`, `ProbabilityTheory.sumProductFactorStep`, `ProbabilityTheory.rawVarToFactorMsg`, `ProbabilityTheory.varToFactorMsg`, `ProbabilityTheory.rawTwoStageFactorStep`, `ProbabilityTheory.twoStageFactorStep`, `ProbabilityTheory.rawClusterBelief`, `ProbabilityTheory.clusterBelief`: factor weights, discounted and undiscounted message updates, two-stage equivalence, and cluster beliefs.
- `ProbabilityTheory.chainFactorGraph`, `ProbabilityTheory.hasDisjointFactorNeighbors_chainFactorGraph`, `ProbabilityTheory.discountedBPStep_iterate_two_zero_ne_one_chainFactorGraph`: concrete disjoint-neighbor factor chain and discounting-exponent sensitivity witness.

**Literature-linked results**

- *theorem, close match* — Configuration restriction and gluing identities, bipartite incidence properties of clustered factor graphs, scaling invariance of normalized belief propagation updates, equivalence of two-stage and synchronous sum-product updates, and discounted BP exponent sensitivity. (76 declarations; Wainwright & Jordan 2008; Lauritzen & Spiegelhalter 1988)

**Sources**: [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Lauritzen & Spiegelhalter 1988](https://doi.org/10.1111/j.2517-6161.1988.tb01721.x), *Local Computations with Probabilities on Graphical Structures and Their Application to Expert Systems*; [Wainwright & Jordan 2008](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*


### Factor Graphs, Gibbs Factorizations, Tanh Belief Propagation, and Girth Characterization

`PaperLib.Probability.GraphicalModel.FactorGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/FactorGraph/Basic.lean) · 53 public theorems · 17 definitions · 1,047 lines

Bipartite factor graphs `ProbabilityTheory.FactorGraph`, primal interaction and bipartite Levi graphs, factor-product Gibbs distributions and their Hammersley–Clifford global Markov bridge, binary parity-check factor graphs, exact equivalence of binary sum-product message passing with the hyperbolic-tangent belief propagation equations, $C_4$-freeness / girth $\ge 6$ characterizations, and concrete finite factor graph witnesses.

**Main declarations**

- `ProbabilityTheory.FactorGraph`, `ProbabilityTheory.FactorGraph.primalGraph`, `ProbabilityTheory.FactorGraph.leviGraph`, `ProbabilityTheory.FactorGraph.isClique_factorNbrs`, `ProbabilityTheory.FactorGraph.leviGraph_isBipartite`, `ProbabilityTheory.FactorGraph.sum_card_varNbrs_eq_sum_card_factorNbrs`.
- `ProbabilityTheory.factorPartition`, `ProbabilityTheory.factorPartition_eq_sum_exp`, `ProbabilityTheory.factorGibbs`, `ProbabilityTheory.isProbDist_factorGibbs`, `ProbabilityTheory.hasPosCliqueFactorization_factorGibbs`, `ProbabilityTheory.isGlobalMarkov_factorGibbs`.
- `ProbabilityTheory.parityFactor`, `ProbabilityTheory.tanhCoupling`, `ProbabilityTheory.tanhFactorToVar`, `ProbabilityTheory.tanhVarToFactor`, `ProbabilityTheory.sumProductFactorToVar`, `ProbabilityTheory.sumProductFactorToVar_diff_div_sum`, `ProbabilityTheory.sumProductVarToFactor`, `ProbabilityTheory.prod_add_sub_div_add_eq_tanhVarToFactor`, `ProbabilityTheory.sumProductVarToFactor_diff_div_sum`.
- `ProbabilityTheory.FactorGraph.c4Free_tfae`, `ProbabilityTheory.FactorGraph.leviGraph_egirth_ge_six_iff_card_inter_le_one`, `ProbabilityTheory.FactorGraph.not_exists_fourCycle_leviGraph_iff`.
- Nontrivial concrete witnesses (`ProbabilityTheory.treeParityFactorGraph`, `ProbabilityTheory.cycleParityFactorGraph`, `ProbabilityTheory.unaryCheckFactorGraph`, `ProbabilityTheory.fourCycleFactorGraph`).

**Literature-linked results**

- *theorem, close match* — Bipartite Levi graph degree identities, positivity and global Markov property of factor Gibbs distributions, equivalence of binary sum-product and tanh message passing, and Levi girth-six characterization of C4-free factor graphs. (53 declarations; Wainwright & Jordan 2008; Besag 1974)

**Sources**: [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Besag 1974](https://doi.org/10.1111/j.2517-6161.1974.tb00999.x), *Spatial Interaction and the Statistical Analysis of Lattice Systems*; [Wainwright & Jordan 2008](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*


### Bethe Free Energy, Paramagnetic Fixed Point, and Acyclic Exactness

`PaperLib.Probability.GraphicalModel.FactorGraph.BetheFreeEnergy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/FactorGraph/BetheFreeEnergy.lean) · 32 public theorems · 12 definitions · 1,493 lines

Message-difference Bethe free energy theory for binary spin factor graphs with arbitrary variable biases $\theta : V \to \mathbb{R}$ and multi-body factor couplings $\tau : F \to \mathbb{R}$ (in hyperbolic-tangent coordinates), together with its specialization to binary parity-check factor graphs $(r : F \to \mathrm{ZMod}\ 2,\, w : \mathbb{R})$, proved entirely under standard Lean axioms.

**Main definitions**

- `PaperLib.ProbabilityTheory.zmodSpin`: $\{+1, -1\}$-valued spin map on `ZMod 2`.
- `PaperLib.ProbabilityTheory.tauTanhFactorToVar`, `PaperLib.ProbabilityTheory.tauTanhVarToFactor`: hyperbolic-tangent belief propagation message updates for arbitrary factor couplings `τ` and variable biases `θ`.
- `PaperLib.ProbabilityTheory.factorBethePartition`, `PaperLib.ProbabilityTheory.varBethePartition`, `PaperLib.ProbabilityTheory.edgeBethePartition`, `PaperLib.ProbabilityTheory.betheFreeEnergy`: local factor, variable, and edge Bethe partition contributions and the message-difference Bethe free energy functional for `(θ, τ)` spin factor graphs.
- `PaperLib.ProbabilityTheory.tauPartition`: normalized spin factor-graph partition function $Z_\tau(G, \theta, \tau)$.
- `PaperLib.ProbabilityTheory.parityFactorBethePartition`, `PaperLib.ProbabilityTheory.parityBetheFreeEnergy`: binary parity-check specialization for syndrome `r : F → ZMod 2` and penalty weight `w : ℝ`.

**Main results**

- `PaperLib.ProbabilityTheory.tauTanhVarToFactor_tauTanhFactorToVar_zero`, `PaperLib.ProbabilityTheory.betheFreeEnergy_zero`: paramagnetic zero-message fixed point and coupling-independent Bethe free energy at `θ = 0` whenever every factor has degree `≥ 2`.
- `PaperLib.ProbabilityTheory.tauTanhVarToFactor_tauTanhFactorToVar_zero_eq`, `PaperLib.ProbabilityTheory.not_tauFixedPoint_zero_of_factorNbrs_card_eq_one`: instability of the paramagnetic zero configuration in the presence of a nonzero degree-1 factor.
- `PaperLib.ProbabilityTheory.tauPartition_pos`, `PaperLib.ProbabilityTheory.tauPartition_mul_prod_edge_eq_of_isAcyclic`, `PaperLib.ProbabilityTheory.neg_betheFreeEnergy_eq_log_tauPartition_of_isAcyclic`, `PaperLib.ProbabilityTheory.exists_tauBPFixedPoint_of_isAcyclic`: positivity, multiplicative Bethe factorization, logarithmic exactness $-F_{\mathrm{Bethe}} = \log Z_\tau$, and existence of belief propagation fixed points on finite acyclic factor graphs for all `|θ v| < 1`, `|τ a| < 1`.
- `PaperLib.ProbabilityTheory.tanhVarToFactor_tanhFactorToVar_zero`, `PaperLib.ProbabilityTheory.parityBetheFreeEnergy_zero`, `PaperLib.ProbabilityTheory.exists_tanhVarToFactor_tanhFactorToVar_zero_ne_zero`, `PaperLib.ProbabilityTheory.not_fixedPoint_zero_of_factorNbrs_card_eq_one`, `PaperLib.ProbabilityTheory.neg_parityBetheFreeEnergy_eq_log_factorPartition_of_isAcyclic`, `PaperLib.ProbabilityTheory.exists_bpFixedPoint_of_isAcyclic`: parity-check specialization corollaries.

**Literature-linked results**

- *theorem, close match* — Paramagnetic zero-message fixed-point properties, degree-one factor instability, multiplicative Bethe factorization, exact equality of negative Bethe free energy with log-partition function, and BP fixed-point existence on acyclic factor graphs for general (theta, tau) spin models and binary parity-check specializations. (32 declarations; Wainwright & Jordan 2008)

**Sources**: [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*


### Bucket Elimination and Mini-Bucket Upper Bounds on Binary Factor Potentials

`PaperLib.Probability.GraphicalModel.FactorGraph.BucketElimination` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/FactorGraph/BucketElimination.lean) · 19 public theorems · 10 definitions · 822 lines

Exact variable elimination (bucket elimination) and mini-bucket relaxation for lists of scoped binary potentials over `V → ZMod 2`, together with the sum-product-to-sum-max algebraic inequality, the mini-bucket partition-function upper bound, a bridge to `FactorGraph`, and concrete `[Nontrivial]` witnesses on `Fin 3`.

**Main declarations**

- `ProbabilityTheory.potentialsPartition`, `ProbabilityTheory.potentialsPartition_def`.
- `ProbabilityTheory.bucketElimStep`, `ProbabilityTheory.bucketElim`, `ProbabilityTheory.bucketElim_nil`, `ProbabilityTheory.bucketElim_cons`, `ProbabilityTheory.potentialsPartition_bucketElimStep`, `ProbabilityTheory.potentialsPartition_bucketElim`.
- `ProbabilityTheory.miniBucketElimStep`, `ProbabilityTheory.miniBucketElim`, `ProbabilityTheory.miniBucketElim_nil`, `ProbabilityTheory.miniBucketElim_cons`, `ProbabilityTheory.sum_prod_le_sum_mul_prod_max`, `ProbabilityTheory.potentialsPartition_le_miniBucketElimStep`, `ProbabilityTheory.potentialsPartition_le_miniBucketElim`, `ProbabilityTheory.singletonMiniBuckets`, `ProbabilityTheory.singletonMiniBuckets_apply`.
- `ProbabilityTheory.factorGraphPotentials`, `ProbabilityTheory.factorGraphPotentials_def`, `ProbabilityTheory.potentialsPartition_factorGraphPotentials`, and concrete `Fin 3` witnesses `ProbabilityTheory.finThreeChainPotentials`, `ProbabilityTheory.finThreeTrianglePotentials`.

**Literature-linked results**

- *theorem, close match* — Scope elimination and partition-function invariance under exact bucket elimination together with upper-bound soundness of mini-bucket relaxations via sum-product-to-sum-max inequalities. (19 declarations; Darwiche 2003; Wainwright & Jordan 2008)

**Sources**: [Darwiche 2003](https://doi.org/10.1145/765568.765570), *A differential approach to inference in Bayesian networks*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Wainwright & Jordan 2008](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*


### Almost-Everywhere Faithfulness of Bayesian Networks

`PaperLib.Probability.GraphicalModel.Faithfulness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/Faithfulness.lean) · 30 public theorems · 8 definitions · 587 lines

Parameterization of discrete Bayesian networks over finite acyclic directed graphs (`Digraph V`) via products of open probability simplices: the set of CPT parameter vectors yielding an unfaithful Bayesian network distribution has Lebesgue measure zero, so almost every CPT parameterization (both in `ℝ^N` and in the open product of simplices) is faithful (Meek 1995; Koller–Friedman 2009).

**Main declarations**

- `ProbabilityTheory.cptParamIdx`, `ProbabilityTheory.cptOfParam`, `ProbabilityTheory.isOpenSimplexProd`, `ProbabilityTheory.isOpen_isOpenSimplexProd`, `ProbabilityTheory.nonempty_isOpenSimplexProd`, `ProbabilityTheory.volume_isOpenSimplexProd_pos`, `ProbabilityTheory.mem_isOpenSimplexProd_imp_isCondProbTableFamily`, `ProbabilityTheory.bayesianJointDist_pos_of_mem_isOpenSimplexProd`
- `ProbabilityTheory.IsFaithfulBayesianNetwork`
- `ProbabilityTheory.cptEntryPoly`, `ProbabilityTheory.jointDistPoly`, `ProbabilityTheory.cylinderMarginalPoly`, `ProbabilityTheory.condIndepPoly`, `ProbabilityTheory.condIndepPoly_ne_zero_of_not_dSeparated`
- `ProbabilityTheory.volume_not_isFaithfulBayesianNetwork_eq_zero`, `ProbabilityTheory.ae_isFaithful_cptOfParam`, `ProbabilityTheory.exists_isFaithfulBayesianNetwork`

**Literature-linked results**

- *theorem, close match* — Open-simplex positivity, nonvanishing of conditional-independence polynomials when d-separation fails, and Lebesgue almost-everywhere faithfulness of parameterized discrete Bayesian networks. (30 declarations; Andersson, Madigan & Perlman 1997; Lauritzen, Dawid, Larsen & Leimer 1990)

**Sources**: [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Spirtes, Glymour & Scheines 2000](https://doi.org/10.7551/mitpress/1754.001.0001), *Causation, Prediction, and Search*


### Gaussian Graphical Models: Precision Zeros, Conditional Independence, and Cones

`PaperLib.Probability.GraphicalModel.Gaussian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/Gaussian.lean) · 47 public theorems · 8 definitions · 963 lines

Quadratic-form completion of squares, positive-definite diagonal perturbations, empirical scatter trace identities for `TauCeti.Probability.multivariateGaussianPDFReal`, marginal independence via covariance zeros, the genuine measure-theoretic `ProbabilityTheory.CondIndepFun` characterization of precision zeros for nondegenerate multivariate Gaussian laws, density-factorization equivalence, graphical positive-definite precision cones, pairwise Markov equivalence, and three-vertex chain separation witnesses.

**Main declarations**

- `Matrix.posDef_add_diagonal`, `Matrix.posDef_smul_inv_add_diagonal_inv`, `Matrix.posDef_inv_smul_add_diagonal_inv`
- `ProbabilityTheory.gaussian_completion_of_square_add`, `ProbabilityTheory.gaussian_completion_of_square_sub`, `ProbabilityTheory.multivariateGaussianPDFReal_eq_exp_completed_square`, `ProbabilityTheory.sum_inner_toEuclideanLin_eq_trace_mul_scatter`, `ProbabilityTheory.prod_multivariateGaussianPDFReal_zero_eq_exp_trace`
- `ProbabilityTheory.indepFun_eval_multivariateGaussian_iff_cov_eq_zero`, `ProbabilityTheory.indepFun_eval_of_hasLaw_multivariateGaussian_iff`
- `ProbabilityTheory.restCoords`, `ProbabilityTheory.condIndepFun_eval_multivariateGaussian_iff_prec_eq_zero`, `ProbabilityTheory.condIndepFun_eval_of_hasLaw_multivariateGaussian_iff`, `ProbabilityTheory.blockCondIndep_multivariateGaussian_pair_iff_prec_eq_zero`, `ProbabilityTheory.condIndepFun_multivariateGaussian_iff_density_factorizes`
- `ProbabilityTheory.graphPosDefCone`, `ProbabilityTheory.symmGraphPosDefCone`, `ProbabilityTheory.convex_graphPosDefCone`, `ProbabilityTheory.convex_symmGraphPosDefCone`, `ProbabilityTheory.measurableSet_graphPosDefCone`, `ProbabilityTheory.isPairwiseMarkov_multivariateGaussian_iff_inv_mem_graphPosDefCone`, `ProbabilityTheory.condIndepFun_pairwiseMarkov_multivariateGaussian_iff`
- `ProbabilityTheory.pathThreeGraph`, `ProbabilityTheory.pathThreePrecision`, `ProbabilityTheory.posDef_pathThreePrecision`, `ProbabilityTheory.condIndepFun_pathThree_zero_two`, `ProbabilityTheory.not_indepFun_pathThree_zero_two`, `ProbabilityTheory.exists_nontrivial_gaussianGraphicalModel_witnesses`

**Literature-linked results**

- *theorem, close match* — Gaussian square completion, scatter-matrix trace density factorizations, equivalence between pairwise conditional independence and zero precision-matrix entries, convexity of graphical positive-definite cones, and path-graph covariance selection witnesses. (47 declarations; Dempster 1972)

**Sources**: [Dempster 1972](https://doi.org/10.2307/2528966), *Covariance Selection*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Graphoids, Vertex Separation, and Measure-Theoretic Conditional Independence

`PaperLib.Probability.GraphicalModel.Graphoid` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/Graphoid.lean) · 120 public theorems · 14 definitions · 1,164 lines

Axiomatic, combinatorial, measure-theoretic, and discrete-algebraic foundations of conditional independence for probabilistic graphical models.

**Main declarations**

- `ProbabilityTheory.IsSemiGraphoid`, `ProbabilityTheory.IsGraphoid`, `SimpleGraph.SetSeparates`, `ProbabilityTheory.IsCompositionalGraphoid`, `SimpleGraph.isCompositionalGraphoid_separates`, `SimpleGraph.separates_singleton_iff_not_reachable_induce_compl`
- `ProbabilityTheory.SubsigmaCondIndep`, `ProbabilityTheory.subsigmaCondIndep_iff_condIndep`, `ProbabilityTheory.subsigmaCondIndep_iff_condExp_indicator_eq`, `ProbabilityTheory.SubsigmaCondIndep.sup_right`, `ProbabilityTheory.CondIndep.sup_right`, `ProbabilityTheory.blockCondIndep`, `ProbabilityTheory.isSemiGraphoid_blockCondIndep`
- `ProbabilityTheory.patchConfig`, `DependsOn.inter`, `ProbabilityTheory.cylinderMarginal`, `ProbabilityTheory.dependsOn_cylinderMarginal`, `ProbabilityTheory.configMeasure`, `ProbabilityTheory.configCondIndep`, `ProbabilityTheory.configCondIndep_iff_cylinderMarginal`, `ProbabilityTheory.isGraphoid_configCondIndep_of_pos`, `ProbabilityTheory.diagTripleDist`, `ProbabilityTheory.boolParitySign`, `ProbabilityTheory.noisyXorTripleDist`

**Literature-linked results**

- *theorem, close match* — Axiomatic implications among semi-graphoid, graphoid, and compositional graphoid laws, compositional graphoid structure of undirected graph separation, positivity criterion for intersection, and counterexamples separating semi-graphoids, graphoids, and compositional graphoids. (120 declarations; Lauritzen, Dawid, Larsen & Leimer 1990; Besag 1974)

**Sources**: [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Besag 1974](https://doi.org/10.1111/j.2517-6161.1974.tb00999.x), *Spatial Interaction and the Statistical Analysis of Lattice Systems*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Gibbs Clique Potentials, Canonical Möbius Inversion, and the Hammersley–Clifford Theorem

`PaperLib.Probability.GraphicalModel.HammersleyClifford` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/HammersleyClifford.lean) · 58 public theorems · 6 definitions · 1,025 lines

Undirected clique factorizations, vacuum-gauge log-potential decompositions, subset Möbius reconstruction and uniqueness, unconditional factorization-to-Markov soundness, the Hammersley–Clifford equivalence theorem for strictly positive discrete distributions, and Moussouris's four-cycle counterexample without strict positivity.

**Main declarations**

- `HasNonnegCliqueFactorization`, `HasNonnegCliqueFactorization.of_prod_cliques`, `HasPosCliqueFactorization`, `IsVacuumPotentialFamily`, `canonicalMobiusPotential`
- `isVacuumPotentialFamily_canonicalMobiusPotential`, `sum_powerset_canonicalMobiusPotential_eq_log_patchConfig`, `sum_canonicalMobiusPotential_eq_log`, `prod_exp_canonicalMobiusPotential_eq`, `eq_canonicalMobiusPotential_of_isVacuumPotentialFamily`
- `HasNonnegCliqueFactorization.isGlobalMarkov`, `canonicalMobiusPotential_eq_zero_of_not_isClique`, `IsPairwiseMarkov.hasPosCliqueFactorization`, `tfae_hammersley_clifford`, `hasPosCliqueFactorization_iff_isGlobalMarkov`, `hasPosCliqueFactorization_iff_isPairwiseMarkov`
- `moussourisDist`, `isProbDist_moussourisDist`, `isGlobalMarkov_moussourisDist`, `not_hasNonnegCliqueFactorization_moussourisDist`, `exists_nontrivial_hammersleyClifford_witnesses`

**Literature-linked results**

- *theorem, close match* — Mobius inversion uniqueness of vacuum potentials, unconditional Markov soundness of clique factorizations, the Hammersley-Clifford equivalence for strictly positive distributions, and Moussouris's counterexample without positivity. (58 declarations; Besag 1974; Grimmett 1973; Moussouris 1974)

**Sources**: [Besag 1974](https://doi.org/10.1111/j.2517-6161.1974.tb00999.x), *Spatial Interaction and the Statistical Analysis of Lattice Systems*; [Grimmett 1973](https://doi.org/10.1112/blms/5.1.81), *A Theorem about Random Fields*; [Moussouris 1974](https://doi.org/10.1007/bf01011714), *Gibbs and Markov random systems with constraints*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Hilbert's Projective Metric, Birkhoff–Bushell Contraction, and Perron–Frobenius Fixed Points

`PaperLib.Probability.GraphicalModel.HilbertContraction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/HilbertContraction.lean) · 62 public theorems · 6 definitions · 1,333 lines

Flags: 1 formalization caveat

This module develops finite-domain formulas, algebraic stability laws, and simplex metricity for Hilbert's projective pseudometric `TauCeti.hilbertProjectiveDist`, Birkhoff's algebraic contraction coefficient `ProbabilityTheory.birkhoffCoeff` (together with its exact identification with `Real.tanh (K.projectiveDiameter / 4)` on strictly positive matrices and extension of the Birkhoff–Bushell contraction theorem to nonnegative row-positive kernels with zeros), off-diagonal sum-kernel marginalization stability and both column-swapped and row-swapped multi-input telescoping contraction bounds for graphical-model message updates, vector-valued subcritical Perron–Frobenius global contraction to a unique strictly positive probability fixed point under standard Lean axioms, and concrete two-state strict-contraction and sharpness witnesses.

**Main declarations**

- `ProbabilityTheory.IsPosProbDist`, `ProbabilityTheory.hilbertProjectiveDist_eq_sup_sub_inf`, `ProbabilityTheory.hilbertProjectiveDist_le_iff_of_pos`: interior probability simplex predicate and finite supremum-minus-infimum characterization of `TauCeti.hilbertProjectiveDist`.
- `ProbabilityTheory.hilbertProjectiveDist_normalize`, `ProbabilityTheory.hilbertProjectiveDist_rpow`, `ProbabilityTheory.hilbertProjectiveDist_mul_le`, `ProbabilityTheory.hilbertProjectiveDist_prod_le`, `ProbabilityTheory.hilbertProjectiveDist_pullback_le`, `ProbabilityTheory.abs_log_sub_le_hilbertProjectiveDist`, `ProbabilityTheory.hilbertProjectiveDist_eq_zero_iff_eq_of_isPosProbDist`: simplex normalization, power scaling, Hadamard product subadditivity, pullback monotonicity, and metric definiteness on strictly positive probability distributions.
- `ProbabilityTheory.birkhoffPairRatio`, `ProbabilityTheory.birkhoffCoeff`, `ProbabilityTheory.birkhoffCoeff_eq_sup_ne`, `ProbabilityTheory.birkhoffCoeff_lt_one_of_pos`, `ProbabilityTheory.birkhoffCoeff_eq_tanh_projectiveDiameter_div_four`: pairwise cross-ratio strength, Birkhoff contraction coefficient, off-diagonal formula, and bridge to `Matrix.projectiveDiameter`.
- `ProbabilityTheory.birkhoffCoeff_sum_mul_le`, `ProbabilityTheory.birkhoffCoeff_sum_mul_le_swap`, `ProbabilityTheory.hilbertProjectiveDist_mulVec_le_birkhoffCoeff`, `ProbabilityTheory.hilbertProjectiveDist_multilinear_le`, `ProbabilityTheory.hilbertProjectiveDist_multilinear_le_rowSwap`: off-diagonal marginalization stability, Birkhoff–Bushell projective contraction for row-positive kernels, and column-swapped and row-swapped multi-input telescoping message bounds.
- `ProbabilityTheory.IsPosProbFamily`, `ProbabilityTheory.continuousOn_of_hilbertProjectiveDist_matrix_le`, `ProbabilityTheory.tendsto_iterate_of_isPosProbFamily`, `ProbabilityTheory.existsUnique_isPosProbFamily_fixedPoint`, `ProbabilityTheory.tendsto_iterate_of_pos`: automatic simplex continuity, unique positive fixed point, and global geometric convergence when `Matrix.perronRoot B < 1`.
- `ProbabilityTheory.ferroKernel`, `ProbabilityTheory.birkhoffCoeff_ferroKernel`, `ProbabilityTheory.hilbertProjectiveDist_mulVec_ferroKernel_lt`, `ProbabilityTheory.idKernel`, `ProbabilityTheory.birkhoffCoeff_idKernel`, `ProbabilityTheory.hilbertProjectiveDist_mulVec_idKernel_eq`: two-state strict contraction and non-contraction sharpness witnesses.

**Literature-linked results**

- *theorem, close match* — Simplex metricity of Hilbert's projective distance, hyperbolic-tangent formula for Birkhoff's contraction coefficient, strict contraction of positive linear and multilinear message operators, and unique Perron-Frobenius fixed-point convergence. (62 declarations; Birkhoff 1957; Bushell 1973; Mooij & Kappen 2007)

**Sources**: [Birkhoff 1957](https://doi.org/10.1090/s0002-9947-1957-0087058-6), *Extensions of Jentzsch's Theorem*; [Bushell 1973](https://doi.org/10.1007/bf00247467), *Hilbert's metric and positive contraction mappings in a Banach space*; [Mooij & Kappen 2007](https://doi.org/10.1109/tit.2007.909166), *Sufficient Conditions for Convergence of the Sum-Product Algorithm*; [Georgii 2011](https://doi.org/10.1515/9783110250329), *Gibbs Measures and Phase Transitions*


### Uniform Marginal Exceedance Probabilities and Second-Order Regular Variation for Hüsler–Reiss Laws

`PaperLib.Probability.GraphicalModel.HueslerReissExceedance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/HueslerReissExceedance.lean) · 12 public theorems · 1 definitions · 1,361 lines

This module derives the symmetry and tail-asymptotic consequences of the `1 / |V|` canonical mean normalization for Hüsler–Reiss multivariate Pareto distributions:

1. **Root-independence of conditional Gaussian parameters and slice constants**:
- `ProbabilityTheory.hueslerReissCondMean_apply`: `hueslerReissCondMean Γ m j = -(1 / 2) * Γ j.1 m`.
- `ProbabilityTheory.card_mul_det_submatrix_compl_hueslerReissPrecision`: `|V| * det(Θ_{-m,-m}) = det(Θ + |V|⁻¹ • 1)`, so `(hueslerReissCondCov Γ m).det` is independent of the root `m`.
- `ProbabilityTheory.hueslerReissSliceConst_exponent_eq` and `hueslerReissSliceConst_eq`: the slice constant `hueslerReissSliceConst Γ m` is independent of `m`.
2. **Marginal exceedance symmetry and square-integrability**:
- `ProbabilityTheory.hueslerReissExpMeasure_exceedance_eq`: `(hueslerReissExpMeasure Γ).real {y | 1 < y i} =` `(hueslerReissExpMeasure Γ).real {y | 1 < y j}`.
- `ProbabilityTheory.hueslerReissExpMeasure_exceedance_pos`, `ProbabilityTheory.ae_pos_hueslerReissExpMeasure`, and `ProbabilityTheory.memLp_log_sub_hueslerReissExpMeasure`.
3. **Second-order regular variation**:
- `ProbabilityTheory.continuous_cdf_hueslerReissExpMeasure`: continuity of every marginal CDF.
- `ProbabilityTheory.isSecondOrderRegularVariation_hueslerReissExpMeasure` and `ProbabilityTheory.exists_iid_isSecondOrderRegularVariation_hueslerReissExpMeasure`: every Hüsler–Reiss multivariate Pareto law and its i.i.d. sample process satisfy
- `PaperLib.Statistics.IsSecondOrderRegularVariation` with `ξ = 1`.

**Main declarations**

- `ProbabilityTheory.hueslerReissCondMean_apply`
- `ProbabilityTheory.card_mul_det_submatrix_compl_hueslerReissPrecision`
- `ProbabilityTheory.det_hueslerReissCondCov_eq`
- `ProbabilityTheory.hueslerReissSliceConst_exponent_eq`
- `ProbabilityTheory.hueslerReissSliceConst_eq`
- `ProbabilityTheory.hueslerReissExpMeasure_exceedance_eq`
- `ProbabilityTheory.hueslerReissExpMeasure_exceedance_pos`
- `ProbabilityTheory.ae_pos_hueslerReissExpMeasure`
- `ProbabilityTheory.memLp_log_sub_hueslerReissExpMeasure`
- `ProbabilityTheory.continuous_cdf_hueslerReissExpMeasure`
- `ProbabilityTheory.isSecondOrderRegularVariation_hueslerReissExpMeasure`
- `ProbabilityTheory.exists_iid_isSecondOrderRegularVariation_hueslerReissExpMeasure`

**Literature-linked results**

- *theorem, close match* — Determinant and slice-constant identities under canonical mean normalization, uniform marginal exceedance probabilities, and second-order regular variation for Husler-Reiss multivariate Pareto and exponent laws. (12 declarations; Hüsler & Reiss 1989; Engelke & Hitz 2020)

**Sources**: [Hüsler & Reiss 1989](https://doi.org/10.1016/0167-7152(89)90106-5), *Maxima of normal random vectors: Between independence and complete dependence*; [Engelke & Hitz 2020](https://doi.org/10.1111/rssb.12355), *Graphical Models for Extremes*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*


### Hüsler–Reiss Variogram Matrices, Centering Projections, and Precision Matrices

`PaperLib.Probability.GraphicalModel.HueslerReissMatrix` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/HueslerReissMatrix.lean) · 44 public theorems · 4 definitions · 895 lines

Textbook matrix-algebraic foundations for Hüsler–Reiss variogram matrices and precision matrices on arbitrary finite vertex types `V : Type*` (following Engelke and Hitz 2020 and Hentschel, Engelke, and Segers 2024):

1. **Centering projection spectral and basis properties**: positive semidefiniteness, kernel and fixed-point characterizations, self-pseudoinverse law, rank `|V| - 1`, and existence of an orthonormal basis matrix `U : Matrix V (Fin (|V| - 1)) ℝ` of the zero-sum subspace (`Uᵀ * U = 1`, `U * Uᵀ = centeringProj V`, `Uᵀ *ᵥ 1 = 0`) for `Matrix.centeringProj V`.
2. **Conditionally negative definite variogram matrices (`Matrix.IsCondNegDef`)**: nonnegative symmetric zero-diagonal real matrices `Γ` satisfying `v ⬝ᵥ (Γ *ᵥ v) < 0` on nonzero mean-zero vectors, positivity of off-diagonal entries (`0 < Γ i j` for `i ≠ j`), positive scalar invariance, and closure under injective principal submatrices.
3. **Hüsler–Reiss precision and mean matrices**: `ProbabilityTheory.hueslerReissPrecision` defined as `(Π * (-(1 / 2) • Γ) * Π).pinv` (and identified with `.hermitianPseudoInverse`), together with `ProbabilityTheory.hueslerReissMean`.
4. **Main structural theorems for Hüsler–Reiss variograms**: positive semidefiniteness and kernel `span {1}` of `Π * (-(1 / 2) • Γ) * Π` and `Θ := hueslerReissPrecision Γ`, symmetry and rank `|V| - 1` of `Θ`, the pseudoinverse identity `Θ * (Π * (-(1 / 2) • Γ) * Π) = Π`, recovery of variogram entries via `(e_i - e_j) ⬝ᵥ (Θ.pinv *ᵥ (e_i - e_j)) = Γ i j`, strict positive definiteness of every proper principal submatrix of `Θ`, and exact inverse and quadratic-form formulas for the single-vertex-deleted submatrix `Θ_{-m,-m}⁻¹`.
5. **Three-vertex Markov chain witnesses**: explicit `Fin 3` path variogram witness verifying `IsCondNegDef`, the zero precision entry `Θ 0 2 = 0`, positive definiteness of a proper `2 × 2` submatrix, and a negative witness showing the zero matrix fails `IsCondNegDef`.

**Main declarations**

- **Centering projection API**: `Matrix.posSemidef_centeringProj`, `Matrix.centeringProj_mulVec_eq_self_iff`, `Matrix.centeringProj_mulVec_eq_zero_iff`, `Matrix.ker_centeringProj`, `Matrix.centeringProj_pinv`, `Matrix.rank_centeringProj`, `Matrix.exists_orthonormalBasisMatrix_centeringProj`.
- **Variogram predicate**: `Matrix.IsCondNegDef`, `Matrix.isCondNegDef_def`, `Matrix.isCondNegDef_iff`, `Matrix.IsCondNegDef.nonneg`, `Matrix.IsCondNegDef.symm`, `Matrix.IsCondNegDef.isHermitian`, `Matrix.IsCondNegDef.diag_eq_zero`, `Matrix.IsCondNegDef.neg_quad_of_sum_zero_ne_zero`, `Matrix.IsCondNegDef.offDiag_pos`, `Matrix.IsCondNegDef.submatrix`, `Matrix.IsCondNegDef.smul`.
- **Hüsler–Reiss precision and mean**: `ProbabilityTheory.hueslerReissPrecision`, `ProbabilityTheory.hueslerReissPrecision_def`, `ProbabilityTheory.hueslerReissPrecision_eq_hermitianPseudoInverse`, `ProbabilityTheory.hueslerReissMean`, `ProbabilityTheory.hueslerReissMean_def`, `ProbabilityTheory.hueslerReissMean_apply`, `ProbabilityTheory.sum_hueslerReissMean`, `ProbabilityTheory.centeringProj_mulVec_hueslerReissMean`.
- **Precision matrix theory**: `ProbabilityTheory.posSemidef_centeringProj_neg_half_mul`, `ProbabilityTheory.ker_centeringProj_neg_half_mul`, `ProbabilityTheory.posSemidef_hueslerReissPrecision`, `ProbabilityTheory.isSymm_hueslerReissPrecision`, `ProbabilityTheory.isHermitian_hueslerReissPrecision`, `ProbabilityTheory.hueslerReissPrecision_mulVec_ones`, `ProbabilityTheory.ker_hueslerReissPrecision`, `ProbabilityTheory.rank_hueslerReissPrecision`, `ProbabilityTheory.hueslerReissPrecision_pinv_eq`, `ProbabilityTheory.hueslerReissPrecision_mul_neg_half_eq_centeringProj`, `ProbabilityTheory.dotProduct_sub_basis_hueslerReissPrecision_pinv`, `ProbabilityTheory.posDef_submatrix_hueslerReissPrecision`, `ProbabilityTheory.posDef_submatrix_finset_hueslerReissPrecision`, `ProbabilityTheory.submatrix_compl_inv_apply`, `ProbabilityTheory.submatrix_compl_inv_quadratic_eq_variogram`.
- **Witnesses**: `ProbabilityTheory.finThreePathVariogram`, `ProbabilityTheory.hueslerReissPrecision_finThreePathVariogram`, `ProbabilityTheory.exists_isCondNegDef_finThree_witness`, `ProbabilityTheory.not_isCondNegDef_zero_finThree_witness`.

**Literature-linked results**

- *theorem, close match* — Spectral and Moore-Penrose properties of centering projections, positive definiteness of principal submatrices of Husler-Reiss precision matrices, variogram reconstruction from inverse submatrices, and path-tree precision sparsity. (44 declarations; Engelke & Hitz 2020; Hüsler & Reiss 1989)

**Sources**: [Engelke & Hitz 2020](https://doi.org/10.1111/rssb.12355), *Graphical Models for Extremes*; [Hüsler & Reiss 1989](https://doi.org/10.1016/0167-7152(89)90106-5), *Maxima of normal random vectors: Between independence and complete dependence*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Hüsler–Reiss Multivariate Pareto Distributions and Extremal Graphical Models

`PaperLib.Probability.GraphicalModel.HueslerReissPareto` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/HueslerReissPareto.lean) · 65 public theorems · 17 definitions · 1,478 lines

Probability-theoretic foundations for log-scale Hüsler–Reiss multivariate Pareto distributions on `EuclideanSpace ℝ V`:

1. **Multivariate Pareto support**: `ProbabilityTheory.multivariateParetoSupport`, union decomposition, openness, and Borel measurability.
2. **Coordinate-shift transformation and density factorization**: the volume-preserving equivalence `ProbabilityTheory.hueslerReissShiftEquiv` sending `y` to `(y m, (y j - y m)_{j ≠ m})`, factoring `ProbabilityTheory.hueslerReissUnnormDensity` on `{y | 0 < y m}` into `exp (-y m)` times a Gaussian density with covariance `ProbabilityTheory.hueslerReissCondCov Γ m`, yielding integrability and positivity of `ProbabilityTheory.hueslerReissNormConst`.
3. **Normalized law**: `ProbabilityTheory.hueslerReissMeasure`, `IsProbabilityMeasure`, `ProbabilityTheory.hueslerReissPDF`, topological support, and `HasPDF`.
4. **Exceedance conditioning and rooted variogram recovery**: `hueslerReissShiftEquiv` pushes `(hueslerReissMeasure Γ)[| {y | c < y m}]` to an exponential-Gaussian product for `c ≥ 0`, recovering `ProbabilityTheory.rootedExtremalVariogram (hueslerReissMeasure Γ) m = Γ` and `PaperLib.Statistics.extremalVariogramRooted` / `extremalVariogram` on `hueslerReissExpMeasure`.
5. **Extremal conditional independence**: `ProbabilityTheory.ExtremalCondIndep`, characterization of `{i} ⊥_e {j} | Set.univ \ {i, j}` via `hueslerReissPrecision Γ i j = 0` for `3 ≤ |V|` and `i ≠ j`, and `Fin 3` path separation witnesses.

**Public declarations** (extracted from source; the module docstring lists none)

`multivariateParetoSupport`, `isOpen_multivariateParetoSupport`, `measurableSet_multivariateParetoSupport`, `hueslerReissShiftEquiv`, `volume_preserving_hueslerReissShiftEquiv`, `hueslerReissCondCov`, `posDef_hueslerReissCondCov`, `hueslerReissCondMean`, `hueslerReissSliceConst`, `hueslerReissSliceConst_pos`, `hueslerReissUnnormDensity`, `hueslerReissUnnormDensity_nonneg`, `hueslerReissUnnormDensity_pos_of_mem`, `hueslerReissUnnormDensity_of_not_mem`, `measurable_hueslerReissUnnormDensity`, `integrableOn_hueslerReissUnnormDensity_halfspace`, `integrable_hueslerReissUnnormDensity`, `lintegral_hueslerReissUnnormDensity_pos`, `hueslerReissNormConst`, `hueslerReissNormConst_pos`, `hueslerReissPDFReal`, `hueslerReissPDFReal_nonneg`, `hueslerReissPDFReal_pos_of_mem`, `hueslerReissPDFReal_of_not_mem`, `measurable_hueslerReissPDFReal`, `hueslerReissPDF`, `measurable_hueslerReissPDF`, `toReal_hueslerReissPDF`, `lintegral_hueslerReissPDF_eq_one`, `hueslerReissMeasure`, `isProbabilityMeasure_hueslerReissMeasure`, `hueslerReissMeasure_compl_support_eq_zero`, `support_hueslerReissMeasure`, `hasPDF_id_hueslerReissMeasure`, `pdf_id_hueslerReissMeasure`, `exceedanceCondMeasure`, `rootedExtremalVariogram`, `rootedExtremalVariogram_comm`, `rootedExtremalVariogram_symm`, `rootedExtremalVariogram_diag` …

**Literature-linked results**

- *theorem, close match* — Normalization and support properties of Husler-Reiss multivariate Pareto laws, Gaussian conditional increment representations, variogram recovery, and equivalence of extremal conditional independence with zero precision entries. (65 declarations; Engelke & Hitz 2020; Hüsler & Reiss 1989)

**Sources**: [Engelke & Hitz 2020](https://doi.org/10.1111/rssb.12355), *Graphical Models for Extremes*; [Hüsler & Reiss 1989](https://doi.org/10.1016/0167-7152(89)90106-5), *Maxima of normal random vectors: Between independence and complete dependence*; [de Haan & Ferreira 2006](https://doi.org/10.1007/0-387-34471-3), *Extreme Value Theory: An Introduction*


### Junction-Tree Factorization for Chordal and Distance-Chordal Markov Fields

`PaperLib.Probability.GraphicalModel.JunctionFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/JunctionFactorization.lean) · 50 public theorems · 7 definitions · 1,043 lines

This module develops decomposable joint-distribution factorizations over junction trees of chordal and distance-chordal undirected Markov fields on discrete product spaces:

1. **Edge-bag separators and `d`-chordality (`SimpleGraph.edgeBagSep`, `SimpleGraph.IsDistChordal`)**: lifting unordered tree edges `s(i, j)` to bag intersections `bag i ∩ bag j`, and defining `d`-chordality of `G : SimpleGraph V` as chordality of the `d`-th distance power `G.graphPower d`.
2. **Rooted sector separation and tree edge bijection**: arbitrary-root sector-crossing characterization `SimpleGraph.IsTree.eq_of_adj_sector_notMem_root`, tree-decomposition sector separation `SimpleGraph.IsTreeDecomposition.separates_biUnion_sector`, and the rooted child-edge bijection `SimpleGraph.IsTree.prod_edgeFinset_eq_prod_erase_treeParent`.
3. **Unconditional and rooted junction-tree factorizations**: proving `(∏ e ∈ T.edgeFinset, cylinderMarginal p (edgeBagSep bag e) x) * p x =` `∏ i, cylinderMarginal p (bag i) x` for every global Markov distribution `p` on a finite tree decomposition `(T, bag)` without strict positivity, together with quotient factorizations under nonzero separator marginals or strict positivity, and specialization to maximal-clique junction trees of chordal and `d`-chordal graphs.
4. **Concrete non-vacuity and sharpness witnesses**: distance-chordality separations on `cycleGraph 4` and `cycleGraph 8`, positive Markov factorizations on `pathGraph 3` and `diamondGraph`, and the non-chordal `cycleGraph 4` ring distribution `ProbabilityTheory.c4RingDist` failing every single-vertex separator tree factorization despite strict positivity and the global Markov property.

**Main declarations**

- `SimpleGraph.edgeBagSep`, `SimpleGraph.edgeBagSep_mk`, `SimpleGraph.mem_edgeBagSep_iff`, `SimpleGraph.edgeBagSep_subset_of_mem`
- `SimpleGraph.IsDistChordal`, `SimpleGraph.isDistChordal_one_iff`, `SimpleGraph.isDistChordal_zero`, `SimpleGraph.isDistChordal_bot`, `SimpleGraph.isDistChordal_top`, `SimpleGraph.Iso.isDistChordal_iff`, `SimpleGraph.IsDistChordal.exists_isJunctionTree_on_maximalCliques`, `SimpleGraph.IsDistChordal.exists_isJunctionTree`
- `SimpleGraph.IsTree.eq_of_adj_sector_notMem_root`, `SimpleGraph.IsTree.separates_sector_compl`, `SimpleGraph.IsTreeDecomposition.biUnion_sector_inter_compl`, `SimpleGraph.IsTreeDecomposition.separates_biUnion_sector`, `SimpleGraph.IsTreeDecomposition.separates_bag_erase`, `SimpleGraph.IsTree.prod_edgeFinset_eq_prod_erase_treeParent`
- `ProbabilityTheory.cylinderMarginal_pos_of_pos`, `ProbabilityTheory.IsGlobalMarkov.prod_edgeBagSep_mul_eq_prod_bag_of_isTreeDecomposition`, `ProbabilityTheory.IsGlobalMarkov.prod_erase_treeParent_mul_eq_prod_bag_of_isTreeDecomposition`, `ProbabilityTheory.IsGlobalMarkov.eq_prod_bag_div_prod_edgeBagSep_of_isTreeDecomposition`, `ProbabilityTheory.IsGlobalMarkov.eq_prod_bag_div_prod_edgeBagSep_of_isTreeDecomposition_of_pos`, `ProbabilityTheory.IsGlobalMarkov.eq_mul_prod_div_treeParent_of_isTreeDecomposition`, `ProbabilityTheory.IsGlobalMarkov.eq_mul_prod_div_treeParent_of_isTreeDecomposition_of_pos`, `ProbabilityTheory.IsGlobalMarkov.exists_junctionTree_factorization_of_isChordal`, `ProbabilityTheory.IsGlobalMarkov.exists_junctionTree_div_factorization_of_isChordal`, `ProbabilityTheory.IsPairwiseMarkov.exists_junctionTree_factorization_of_isChordal_of_pos`, `ProbabilityTheory.HasPosCliqueFactorization.exists_junctionTree_factorization_of_isChordal`, `ProbabilityTheory.IsGlobalMarkov.exists_distChordal_junctionTree_factorization`, `ProbabilityTheory.IsGlobalMarkov.exists_distChordal_junctionTree_div_factorization`
- `ProbabilityTheory.pathThreeChainDist`, `ProbabilityTheory.diamondMarkovDist`, `ProbabilityTheory.c4RingDist`, `ProbabilityTheory.not_exists_tree_singleton_factorization_c4RingDist`

**Literature-linked results**

- *theorem, close match* — Tree-decomposition separator properties, exact clique-marginal over separator-marginal junction-tree factorizations for chordal and distance-chordal global Markov fields, and non-factorizability on four-cycles. (50 declarations; Lauritzen & Spiegelhalter 1988; Wainwright & Jordan 2008)

**Sources**: [Lauritzen & Spiegelhalter 1988](https://doi.org/10.1111/j.2517-6161.1988.tb01721.x), *Local Computations with Probabilities on Graphical Structures and Their Application to Expert Systems*; [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Markov Equivalence, Covered-Arc Reversal, and the Verma–Pearl–Chickering Theorem

`PaperLib.Probability.GraphicalModel.MarkovEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/MarkovEquivalence.lean) · 47 public theorems · 7 definitions · 1,208 lines

This module develops the structural and transformational theory of Markov equivalence for acyclic directed graphs (`Digraph V`), establishing the Verma–Pearl graphical characterization (same skeleton and same immoralities) and Chickering's transformational theorem (reachability via covered-arc reversals):

1. **Markov equivalence and covered arcs (`Digraph.MarkovEquiv`, `Digraph.IsCoveredArc`, `Digraph.IsCoveredReversalStep`)**: equivalence of d-separation relations across all vertex-subset triples, invariance of directed global Markov properties and finite Bayesian network factorizability, and local covered-arc reversal steps built on `Digraph.reverseArc`.
2. **Verma–Pearl necessity over arbitrary vertex types**: in any acyclic digraph (without finiteness assumptions), non-adjacent distinct vertices are d-separated by one endpoint's parent set while avoiding every common child, forcing Markov-equivalent acyclic digraphs to share identical skeletons, immoralities, and moral graphs.
3. **Covered-arc reversal invariance over arbitrary vertex types**: reversing a covered arc preserves acyclicity, coveredness of the reversed arc, immoralities, induced moral graphs `(D.induce W).moralGraph` on all subsets `W`, and full d-separation (`D.MarkovEquiv (D.reverseArc x y)`) via simplicial vertex elimination on ancestral closures.
4. **Chickering's covered-arc existence lemma and the Verma–Pearl–Chickering equivalences**: for finite acyclic digraphs sharing skeleton and immoralities, extremal topological selection produces a covered disagreed arc, yielding finite-step covered-arc connectivity and the three-way equivalence between Markov equivalence, shared skeleton and immoralities, and covered-arc transformability, accompanied by explicit positive and negative witnesses on `Fin 3`.

**Main declarations**

- `Digraph.MarkovEquiv`, `Digraph.equivalence_markovEquiv`, `Digraph.MarkovEquiv.isDirectedGlobalMarkov_iff`, `Digraph.IsAcyclic.hasBayesianFactorization_iff_of_markovEquiv`
- `Digraph.IsCoveredArc`, `Digraph.IsCoveredReversalStep`
- `Digraph.not_dSeparated_singleton_of_adj_toSimpleGraphInclusive`, `Digraph.IsAcyclic.exists_dSeparated_singleton_of_not_adj_toSimpleGraphInclusive`, `Digraph.IsAcyclic.toSimpleGraphInclusive_eq_of_markovEquiv`, `Digraph.IsAcyclic.isImmorality_iff_of_markovEquiv`, `Digraph.IsAcyclic.moralGraph_eq_of_markovEquiv`
- `Digraph.IsAcyclic.isCoveredArc_reverseArc`, `Digraph.IsAcyclic.reverseArc_of_isCoveredArc`, `Digraph.IsAcyclic.isImmorality_reverseArc_iff`, `Digraph.IsAcyclic.moralGraph_induce_reverseArc_eq`, `Digraph.IsAcyclic.moralGraph_reverseArc_eq`, `Digraph.IsAcyclic.markovEquiv_reverseArc_of_isCoveredArc`, `Digraph.IsAcyclic.markovEquiv_of_reflTransGen_isCoveredReversalStep`
- `Digraph.IsAcyclic.exists_isCoveredArc_of_skeleton_eq_of_immorality_iff`, `Digraph.IsAcyclic.reflTransGen_isCoveredReversalStep_of_skeleton_eq_of_immorality_iff`, `Digraph.IsAcyclic.markovEquiv_iff`, `Digraph.IsAcyclic.markovEquiv_iff_reflTransGen_isCoveredReversalStep`, `Digraph.IsAcyclic.tfae_markovEquiv`
- `Digraph.chainDigraph`, `Digraph.forkDigraph`, `Digraph.midColliderDigraph`, `Digraph.markovEquiv_chainDigraph_forkDigraph_and_not_midColliderDigraph`

**Literature-linked results**

- *theorem, close match* — Invariance of skeleton, immoralities, and moral graphs under Markov equivalence, acyclicity and equivalence preservation under covered-arc reversals, and characterization of Markov equivalence by skeleton, immoralities, and covered-arc reversal sequences. (47 declarations; Andersson, Madigan & Perlman 1997; Lauritzen, Dawid, Larsen & Leimer 1990)

**Sources**: [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Spirtes, Glymour & Scheines 2000](https://doi.org/10.7551/mitpress/1754.001.0001), *Causation, Prediction, and Search*


### Undirected Markov Properties, Pearl–Paz Equivalence, and Tree-Decomposition Separators

`PaperLib.Probability.GraphicalModel.MarkovRandomField` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/MarkovRandomField.lean) · 69 public theorems · 4 definitions · 935 lines

Undirected Markov theory of ternary independence relations, measure-theoretic block conditional independence, and discrete probability distributions with respect to `G : SimpleGraph V`, together with tree-decomposition separator lifting and non-positivity sharpness witnesses.

**Main declarations**

- `SimpleGraph.SetSeparates.anti`, `SimpleGraph.Iso.separates_preimage_iff`, `SimpleGraph.SetSeparates.union_singleton_left_or_right`
- `SimpleGraph.IsTreeDecomposition.separates_biUnion`, `SimpleGraph.IsTreeDecomposition.separates_bag`
- `ProbabilityTheory.IsGlobalMarkov`, `ProbabilityTheory.IsLocalMarkov`, `ProbabilityTheory.IsPairwiseMarkov`
- `ProbabilityTheory.IsGlobalMarkov.isLocalMarkov`, `ProbabilityTheory.IsLocalMarkov.isPairwiseMarkov`, `ProbabilityTheory.IsGlobalMarkov.isPairwiseMarkov`
- `ProbabilityTheory.isGlobalMarkov_blockCondIndep_iff_forall_separates`, `ProbabilityTheory.isGlobalMarkov_configCondIndep_iff_forall_separates`
- `ProbabilityTheory.IsPairwiseMarkov.isGlobalMarkov_of_isGraphoid`, `ProbabilityTheory.isGlobalMarkov_iff_isLocalMarkov_of_isGraphoid`, `ProbabilityTheory.isLocalMarkov_iff_isPairwiseMarkov_of_isGraphoid`, `ProbabilityTheory.isGlobalMarkov_iff_isPairwiseMarkov_of_isGraphoid`, `ProbabilityTheory.tfae_markov_of_isGraphoid`, `ProbabilityTheory.isGlobalMarkov_configCondIndep_iff_isPairwiseMarkov_of_pos`, `ProbabilityTheory.tfae_markov_configCondIndep_of_pos`
- `ProbabilityTheory.IsGlobalMarkov.of_treeDecomposition_separates`, `ProbabilityTheory.IsGlobalMarkov.sdiff_of_treeDecomposition_separates`, `ProbabilityTheory.IsGlobalMarkov.blockCondIndep_of_treeDecomposition_separates`, `ProbabilityTheory.IsGlobalMarkov.configCondIndep_of_treeDecomposition_separates`
- `ProbabilityTheory.diagTripleGraph`, `ProbabilityTheory.isPairwiseMarkov_diagTripleDist`, `ProbabilityTheory.not_isLocalMarkov_diagTripleDist`, `ProbabilityTheory.not_isGlobalMarkov_diagTripleDist`, `ProbabilityTheory.exists_nontrivial_markov_witnesses`

**Literature-linked results**

- *theorem, close match* — Hierarchy among global, local, and pairwise undirected Markov properties, Pearl-Paz equivalence under the graphoid intersection axiom and for strictly positive discrete laws, tree-decomposition bag separation, and zero-probability separation counterexamples. (69 declarations; Besag 1974; Lauritzen, Dawid, Larsen & Leimer 1990)

**Sources**: [Besag 1974](https://doi.org/10.1111/j.2517-6161.1974.tb00999.x), *Spatial Interaction and the Statistical Analysis of Lattice Systems*; [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Meek's Orientation Rules and Chain-Graph DAG Extensions

`PaperLib.Probability.GraphicalModel.MeekRules` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/MeekRules.lean) · 66 public theorems · 16 definitions · 662 lines

This module formalizes Meek's four orientation rules (`MixedGraph.MeekRule1`–`MeekRule4`) on `MixedGraph V`, proves their soundness against consistent DAG extensions (`MixedGraph.Represents`), defines single-step and multi-step closure relations (`Meek1Step`, `Meek13Step`, `MeekStep`, `Meek1Reach`, `Meek13Reach`, `MeekReach`), proves finite termination, and connects Meek-1 closure of chain graphs with chordal undirected components to consistent DAG extensions via moral orientations:

1. **Meek's rules 1–4 and closure predicates (`def:gm-meek-rules`)**:
- `MixedGraph.MeekRule1`, `MixedGraph.MeekRule2`, `MixedGraph.MeekRule3`, `MixedGraph.MeekRule4`.
- `MixedGraph.IsMeek1Closed`–`MixedGraph.IsMeek4Closed`, `MixedGraph.IsMeek13Closed`, `MixedGraph.IsMeekClosed`, and `MixedGraph.isMeek4Closed_iff_underlyingGraph_of_isMeek2Closed`.
2. **Soundness, reachability, and termination (`lem:gm-meek-reachability`)**:
- `MixedGraph.Represents.adj_of_meekRule1`–`adj_of_meekRule4` and `MixedGraph.Represents.adj_of_meekRule4_underlying`.
- `MixedGraph.Meek1Step`, `MixedGraph.Meek13Step`, `MixedGraph.MeekStep`, `MixedGraph.Meek1Reach`, `MixedGraph.Meek13Reach`, `MixedGraph.MeekReach`.
- `MixedGraph.exists_meek1Reach_isMeek1Closed`, `MixedGraph.exists_meek13Reach_isMeek13Closed`, `MixedGraph.exists_meekReach_isMeekClosed`.
3. **Chain-graph DAG extension (`thm:gm-meek-chain-extension`)**:
- `MixedGraph.IsChainGraph.represents_of_isMoralOrientation_of_isMeek1Closed`.
- `MixedGraph.IsChainGraph.exists_dagExtension_of_isChordal_isMeek1Closed`, `MixedGraph.IsChainGraph.exists_dagExtension_adj_of_isChordal_isMeek1Closed`, `MixedGraph.IsChainGraph.exists_dagExtension_inNeighborSet_eq_of_isChordal_isMeek1Closed`.

**Main declarations**

- `MixedGraph.MeekRule1`, `MixedGraph.MeekRule2`, `MixedGraph.MeekRule3`, `MixedGraph.MeekRule4`
- `MixedGraph.IsMeek1Closed`, `MixedGraph.IsMeek2Closed`, `MixedGraph.IsMeek3Closed`, `MixedGraph.IsMeek4Closed`, `MixedGraph.IsMeek13Closed`, `MixedGraph.IsMeekClosed`, `MixedGraph.isMeek4Closed_iff_underlyingGraph_of_isMeek2Closed`
- `MixedGraph.Represents.adj_of_meekRule1`, `MixedGraph.Represents.adj_of_meekRule2`, `MixedGraph.Represents.adj_of_meekRule3`, `MixedGraph.Represents.adj_of_meekRule4`, `MixedGraph.Represents.adj_of_meekRule4_underlying`
- `MixedGraph.Meek1Step`, `MixedGraph.Meek13Step`, `MixedGraph.MeekStep`, `MixedGraph.Meek1Reach`, `MixedGraph.Meek13Reach`, `MixedGraph.MeekReach`
- `MixedGraph.exists_meek1Reach_isMeek1Closed`, `MixedGraph.exists_meek13Reach_isMeek13Closed`, `MixedGraph.exists_meekReach_isMeekClosed`
- `MixedGraph.IsChainGraph.represents_of_isMoralOrientation_of_isMeek1Closed`, `MixedGraph.IsChainGraph.exists_dagExtension_of_isChordal_isMeek1Closed`, `MixedGraph.IsChainGraph.exists_dagExtension_adj_of_isChordal_isMeek1Closed`, `MixedGraph.IsChainGraph.exists_dagExtension_inNeighborSet_eq_of_isChordal_isMeek1Closed`

**Literature-linked results**

- *theorem, close match* — Soundness of Meek's four orientation rules with respect to consistent DAG extensions, finite termination to Meek-closed mixed graphs, and existence of consistent DAG extensions for chordal Meek-closed chain graphs. (66 declarations; Andersson, Madigan & Perlman 1997; Andersson, Madigan & Perlman 2001)

**Sources**: [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Andersson, Madigan & Perlman 2001](https://doi.org/10.1111/1467-9469.00224), *Alternative Markov Properties for Chain Graphs*; [Spirtes, Glymour & Scheines 2000](https://doi.org/10.7551/mitpress/1754.001.0001), *Causation, Prediction, and Search*


### Discrete Factor Graphs and Exact Min-Sum Belief Propagation on Forests

`PaperLib.Probability.GraphicalModel.MinSum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/MinSum.lean) · 47 public theorems · 22 definitions · 1,326 lines

Discrete factor graphs with extended-real (`WithTop ℝ`) unary and local factor energy functions, their bipartite incidence graphs, minimum-energy marginals, directed subtree decompositions on acyclic factor graphs, exact min-sum message-passing fixed-point equations on forests, exactness of min-sum beliefs on trees, global MAP optimality under unique energy minimizers, and explicit chain and four-cycle witnesses.

**Main declarations**

- `ProbabilityTheory.DiscreteFactorGraph`, `ProbabilityTheory.DiscreteFactorGraph.bipartiteGraph`, `ProbabilityTheory.DiscreteFactorGraph.IsAcyclic`, `ProbabilityTheory.DiscreteFactorGraph.IsTree`: discrete factor graphs and bipartite incidence.
- `ProbabilityTheory.DiscreteFactorGraph.energy`, `ProbabilityTheory.DiscreteFactorGraph.minEnergy`, `ProbabilityTheory.DiscreteFactorGraph.configFiber`, `ProbabilityTheory.DiscreteFactorGraph.minMarginal`, `ProbabilityTheory.DiscreteFactorGraph.minMarginal_le_energy`, `ProbabilityTheory.DiscreteFactorGraph.minEnergy_eq_inf_minMarginal`, `ProbabilityTheory.DiscreteFactorGraph.eq_of_isMin_energy_of_unique`: global energy and min-marginals.
- `ProbabilityTheory.subtreeVerts`, `ProbabilityTheory.DiscreteFactorGraph.regionEnergy`, `ProbabilityTheory.DiscreteFactorGraph.directedSubtreeEnergy`, `ProbabilityTheory.DiscreteFactorGraph.varToFactorMsg`, `ProbabilityTheory.DiscreteFactorGraph.factorToVarMsg`, `ProbabilityTheory.DiscreteFactorGraph.minSumBelief`: directed subtree energies and min-sum messages.
- `ProbabilityTheory.DiscreteFactorGraph.varToFactorMsg_eq`, `ProbabilityTheory.DiscreteFactorGraph.factorToVarMsg_eq`, `ProbabilityTheory.DiscreteFactorGraph.minMarginal_eq_minSumBelief_add_offComponent`, `ProbabilityTheory.DiscreteFactorGraph.minSumBelief_eq_minMarginal`, `ProbabilityTheory.DiscreteFactorGraph.minSumBelief_lt_of_unique_isMin`: min-sum recursion, exactness on trees, and global MAP optimality on forests.
- `ProbabilityTheory.chainParityFG`, `ProbabilityTheory.chainParityMinConfig`, `ProbabilityTheory.isAcyclic_chainParityFG`, `ProbabilityTheory.minSumBelief_chainParityFG_lt`, `ProbabilityTheory.fourCycleFG`, `ProbabilityTheory.not_isAcyclic_fourCycleFG`: concrete chain and four-cycle witnesses.

**Literature-linked results**

- *theorem, close match* — Directed subtree decomposition on acyclic bipartite incidence graphs, exact agreement between min-sum beliefs and global min-marginals on tree factor graphs, and unique-minimizer recovery. (47 declarations; Wainwright & Jordan 2008)

**Sources**: [Wainwright & Jordan 2008](https://doi.org/10.1561/2200000001), *Graphical Models, Exponential Families, and Variational Inference*; [Wainwright & Jordan 2008](https://doi.org/10.1561/9781601981851), *Graphical Models, Exponential Families, and Variational Inference*


### Partially Directed Acyclic Graphs, Chain Graphs, and Consistent DAG Extensions

`PaperLib.Probability.GraphicalModel.PartiallyDirectedGraph` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/PartiallyDirectedGraph.lean) · 37 public theorems · 7 definitions · 434 lines

This module develops the structural theory of partially directed acyclic graphs (PDAGs), Lauritzen–Wermuth–Frydenberg chain graphs, consistent DAG extensions (`MixedGraph.Represents`), and edge orientation on `MixedGraph V`:

1. **PDAGs, partially directed cycles, and chain graphs (`def:gm-pdag-chain`)**:
- `MixedGraph.directedDigraph`, `MixedGraph.IsPDAG`, `MixedGraph.HasPartiallyDirectedCycle`, and `MixedGraph.IsChainGraph` (`G.IsPDAG ∧ ¬ G.HasPartiallyDirectedCycle`).
- `MixedGraph.IsPDAG.of_not_hasPartiallyDirectedCycle`, `MixedGraph.IsChainGraph.not_arc_of_digon_reachable`.
2. **Consistent DAG extensions and arc orientation (`def:gm-pdag-represents`)**:
- `MixedGraph.IsVStructure`, `MixedGraph.Represents`, and `MixedGraph.orientArc`.
- `MixedGraph.Represents.isImmorality_iff`, `MixedGraph.Represents.orientArc`.
3. **Chordality of chain-graph components (`lem:gm-pdag-chordal`)**:
- `MixedGraph.IsChainGraph.digon_isChordal_of_forall_isImmorality`: absence of partially directed cycles forces `G.digon.IsChordal` whenever a consistent DAG extension directs every immorality in `G`.

**Main declarations**

- `MixedGraph.directedDigraph`, `MixedGraph.IsPDAG`, `MixedGraph.HasPartiallyDirectedCycle`, `MixedGraph.IsChainGraph`, `MixedGraph.IsPDAG.of_not_hasPartiallyDirectedCycle`, `MixedGraph.IsChainGraph.not_arc_of_digon_reachable`
- `MixedGraph.IsVStructure`, `MixedGraph.Represents`, `MixedGraph.Represents.isImmorality_iff`, `MixedGraph.orientArc`, `MixedGraph.Represents.orientArc`
- `MixedGraph.IsChainGraph.digon_isChordal_of_forall_isImmorality`

**Literature-linked results**

- *theorem, close match* — Characterization of chain graphs via absence of partially directed cycles, chordality of undirected chain components under immorality constraints, and preservation of skeleton and v-structures under consistent DAG extensions. (37 declarations; Lauritzen & Richardson 2002; Andersson, Madigan & Perlman 2001; Andersson, Madigan & Perlman 1997)

**Sources**: [Lauritzen & Richardson 2002](https://doi.org/10.1111/1467-9868.00340), *Chain Graph Models and their Causal Interpretations*; [Andersson, Madigan & Perlman 2001](https://doi.org/10.1111/1467-9469.00224), *Alternative Markov Properties for Chain Graphs*; [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Recursive Basis and Three-Way Completeness of d-Separation

`PaperLib.Probability.GraphicalModel.RecursiveBasis` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/RecursiveBasis.lean) · 6 public theorems · 2 definitions · 956 lines

Linear-algebraic polymatroid completeness of d-separation via directed-path basis vectors over `ℚ` and Geiger–Verma–Pearl's three-way equivalence between d-separation, semi-graphoid derivability from the recursive basis, and polymatroid conditional mutual information vanishing, together with a non-trivial collider-descendant witness on `Fin 4`.

**Main declarations**

- `ProbabilityTheory.not_dSeparated_imp_exists_polymatroidRank_condMutualInfo_ne_zero`
- `ProbabilityTheory.tfae_recursiveBasis_dSeparated`
- `ProbabilityTheory.dSeparated_iff_semiGraphoidClosure_recursiveBasis`
- `ProbabilityTheory.dSeparated_iff_forall_isPolymatroidRank_condMutualInfo_eq_zero`
- `ProbabilityTheory.semiGraphoidClosure_recursiveBasis_iff_forall_isPolymatroidRank`
- `ProbabilityTheory.exists_nontrivial_recursiveBasis_witnesses`

**Literature-linked results**

- *theorem, close match* — Polymatroid conditional-mutual-information witness construction when d-separation fails and three-way equivalence among d-separation, semi-graphoid derivability from a topological recursive basis, and polymatroid conditional independence. (6 declarations; Lauritzen, Dawid, Larsen & Leimer 1990; Andersson, Madigan & Perlman 1997)

**Sources**: [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Csiszár & Shields 2004](https://doi.org/10.1561/9781933019543), *Information Theory and Statistics: A Tutorial*


### Weak Transitivity, Finite Semi-Graphoids, and Recursive Basis Soundness

`PaperLib.Probability.GraphicalModel.SemiGraphoidClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/SemiGraphoidClosure.lean) · 38 public theorems · 6 definitions · 835 lines

Pearl's weak transitivity law for d-separation on directed acyclic graphs, finite semi-graphoid closures, Geiger–Verma–Pearl recursive bases induced by topological orderings, polymatroid conditional mutual information soundness, and semi-graphoid derivability completeness of d-separation.

**Main declarations**

- `Digraph.IsAcyclic.dSeparated_weak_transitivity`, `Digraph.IsSink.dSeparated_erase_of_dSeparated`
- `ProbabilityTheory.IsFinsetSemiGraphoid`, `ProbabilityTheory.SemiGraphoidClosure`, `ProbabilityTheory.SemiGraphoidClosure.mono`, `ProbabilityTheory.SemiGraphoidClosure.map_embedding`
- `Digraph.parentFinset`, `Digraph.prefixFinset`, `Digraph.recursiveTriple`, `Digraph.recursiveBasis`, `Digraph.dSeparated_of_mem_recursiveBasis`, `Digraph.dSeparated_of_semiGraphoidClosure_recursiveBasis`
- `InformationTheory.IsPolymatroidRank.isFinsetSemiGraphoid_condMutualInfo_eq_zero`, `InformationTheory.IsPolymatroidRank.condMutualInfo_eq_zero_of_semiGraphoidClosure`
- `ProbabilityTheory.dSeparated_imp_semiGraphoidClosure_recursiveBasis`

**Literature-linked results**

- *theorem, close match* — Weak transitivity of d-separation on acyclic digraphs, soundness of semi-graphoid closure for d-separation and polymatroid conditional mutual information, and inductive derivability of all d-separations from a topological recursive basis. (38 declarations; Lauritzen, Dawid, Larsen & Leimer 1990; Andersson, Madigan & Perlman 1997)

**Sources**: [Lauritzen, Dawid, Larsen & Leimer 1990](https://doi.org/10.1002/net.3230200503), *Independence properties of directed Markov fields*; [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


### Symmetric Binary Broadcasting on Regular Trees and Belief Propagation Exactness

`PaperLib.Probability.GraphicalModel.TreeBroadcasting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/TreeBroadcasting.lean) · 122 public theorems · 39 definitions · 1,377 lines

Discrete laws, subtree Markov restrictions, exact BP recursions, Nishimori moment identities, Bayes optimality, and leaf spin-sum moments on finite regular trees indexed by `ι`.

**Public declarations** (extracted from source; the module docstring lists none)

`TreeNode`, `root`, `root_def`, `root_fst`, `root_snd`, `leaf`, `leaf_def`, `leaf_fst`, `leaf_snd`, `leaf_elim0`, `child`, `child_def`, `child_fst`, `child_snd`, `child_leaf`, `child_ne_root`, `consEquiv`, `consEquiv_symm_root`, `consEquiv_symm_child`, `childLeafSlice`, `childLeafSlice_def`, `childLeafSlice_apply`, `leafConsEquiv`, `leafConsEquiv_apply`, `leafConsEquiv_symm_apply`, `childLeafSlice_leafConsEquiv_symm`, `subtreeLeaves`, `subtreeLeaves_def`, `subtreeLeaves_apply`, `edgeKeepProb`, `edgeKeepProb_def`, `edgeKeepProb_coe`, `edgeKeepProb_coe_of_mem_Icc`, `edgeKeepProb_zero`, `one_sub_edgeKeepProb_coe`, `biasPMF`, `biasPMF_apply_true`, `biasPMF_apply_false`, `biasPMF_zero_apply`, `map_not_biasPMF` …

**Literature-linked results**

- *theorem, close match* — Subtree conditional independence of tree broadcasting, exact agreement of recursive belief propagation with the Bayes root posterior, Nishimori conditional expectation and second-moment identities, Bayes optimality of BP reconstruction, and leaf spin-sum variance formulas. (122 declarations; Evans, Kenyon, Peres & Schulman 2000; Janson & Mossel 2004; Mossel, Neeman & Sly 2016)

**Sources**: [Evans, Kenyon, Peres & Schulman 2000](https://doi.org/10.1214/aoap/1019487349), *Broadcasting on trees and the Ising model*; [Janson & Mossel 2004](https://doi.org/10.1214/009117904000000153), *Robust reconstruction on trees is determined by the second eigenvalue*; [Mossel, Neeman & Sly 2016](https://doi.org/10.1214/15-aap1145), *Belief propagation, robust reconstruction and optimal recovery of block models*; [Levin & Peres 2017](https://doi.org/10.1090/mbk/107), *Markov Chains and Mixing Times*


### Scoped Factors, Commutative Monoid Structure, and Variable Elimination Carriers

`PaperLib.Probability.GraphicalModel.VariableElimination.Factors` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/GraphicalModel/VariableElimination/Factors.lean) · 86 public theorems · 24 definitions · 957 lines

This module defines finite-scope assignments (`ProbabilityTheory.ScopeWeb`), scoped factors (`ProbabilityTheory.Factor`) with values in a type `R` over arbitrary variable index sets `V` (without `[Fintype V]`), the factor product commutative monoid (`Factor.prod`, `unitFactor`, `instCommMonoidFactor`), variable marginalization (`Factor.sumOut`), factor degree and alphabet base bounds (`Factor.degree`, `Factor.base`), factor collections (`ProbabilityTheory.FactorCollection`), variable elimination (`ProbabilityTheory.varElimStep`, `ProbabilityTheory.varElim`), and concrete positive and negative carrier witnesses.

**Main declarations**

- `ProbabilityTheory.ScopeWeb`, `ProbabilityTheory.ScopeWeb.restrict`, `ProbabilityTheory.ScopeWeb.glue`, `ProbabilityTheory.ScopeWeb.cast`, `ProbabilityTheory.ScopeWeb.prodEquivOfDisjoint`, `ProbabilityTheory.ScopeWeb.emptyEquiv`.
- `ProbabilityTheory.Factor`, `ProbabilityTheory.Factor.ext`, `ProbabilityTheory.unitFactor`, `ProbabilityTheory.Factor.prod`, `ProbabilityTheory.instCommMonoidFactor`, `ProbabilityTheory.Factor.prod_assoc`, `ProbabilityTheory.Factor.prod_comm`, `ProbabilityTheory.Factor.one_prod`, `ProbabilityTheory.Factor.prod_one`.
- `ProbabilityTheory.Factor.sumOut`, `ProbabilityTheory.Factor.degree`, `ProbabilityTheory.Factor.base`, `ProbabilityTheory.Factor.card_scopeWeb_le_base_pow_degree`.
- `ProbabilityTheory.FactorCollection`, `ProbabilityTheory.FactorCollection.vars`, `ProbabilityTheory.FactorCollection.withVar`, `ProbabilityTheory.FactorCollection.withoutVar`, `ProbabilityTheory.FactorCollection.withVars`, `ProbabilityTheory.FactorCollection.withoutVars`, `ProbabilityTheory.FactorCollection.degree`, `ProbabilityTheory.FactorCollection.base`, `ProbabilityTheory.FactorCollection.card_scopeWeb_le_base_pow_degree_of_mem`.
- `ProbabilityTheory.varElimStep`, `ProbabilityTheory.varElim`, and concrete `Bool`/`Fin` carrier witnesses.

**Literature-linked results**

- *theorem, close match* — Commutative-monoid algebra of scoped factor multiplication, scope laws for variable marginalization, factor-collection partitioning by variable occurrence, and scope-size degree bounds along variable elimination. (86 declarations; Darwiche 2003; Lauritzen & Spiegelhalter 1988)

**Sources**: [Darwiche 2003](https://doi.org/10.1145/765568.765570), *A differential approach to inference in Bayesian networks*; [Lauritzen & Spiegelhalter 1988](https://doi.org/10.1111/j.2517-6161.1988.tb01721.x), *Local Computations with Probabilities on Graphical Structures and Their Application to Expert Systems*; [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*


