# Ancestral Graph

Area `PaperLib.Probability.AncestralGraph` of DeepMind's PaperLib: 9 modules, 351 public theorems, 89 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 107 | Directed Mixed Graphs, Ancestral Graphs, $m$-Separation, and Maximal Ancestral Graphs |
| `Defs` | 67 | Markov Equivalence, Ordered Stability, and Ancestral Independence Model Definitions |
| `Marginalization` | 26 | Marginalization of Ancestral Graphs, Inducing Paths, and Maximality |
| `MarginalizationSep` | 11 | Marginalization Separation, Faithfulness, and the Latent Common-Cause Fork |
| `MarkovEquiv` | 14 | Markov Equivalence of Maximal Ancestral Graphs and Directed Acyclic Graphs |
| `MinimalCollider` | 11 | Minimal Collider Paths, Discriminating Paths, and Necessary Equivalence Invariants |
| `OrderedLocalMarkov` | 61 | Districts, Markov Blankets, and the Ordered Local Markov Property |
| `OrderedStability` | 30 | Ordered Stability and Graphical Faithfulness |
| `ProbCondIndep` | 24 | Measure-Theoretic Conditional Independence Bridges and Semi-Graphoid Calculus |

### Directed Mixed Graphs, Ancestral Graphs, $m$-Separation, and Maximal Ancestral Graphs

`PaperLib.Probability.AncestralGraph.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/Basic.lean) · 107 public theorems · 31 definitions · 1,462 lines

Combinatorial and graphoid foundations of directed mixed graphs and directed ancestral graphs (ancestral graphs without undirected lines) over arbitrary vertex types `V : Type*`, establishing partial and topological orderings, Richardson–Spirtes $m$-separation, ancestral augmentation (moralization), compositional graphoid and singleton-transitivity laws, ordered upward and downward conditioning stability, inducing paths, maximal ancestral graphs, and DAG specialization.

**Main declarations**

- `ProbabilityTheory.DirectedMixedGraph`, `ProbabilityTheory.DirectedMixedGraph.toDigraph`, `ProbabilityTheory.DirectedMixedGraph.skeleton`, `ProbabilityTheory.DirectedMixedGraph.HasHead`, `ProbabilityTheory.DirectedMixedGraph.IsCollider`, `ProbabilityTheory.DirectedMixedGraph.parents`, `ProbabilityTheory.DirectedMixedGraph.children`, `ProbabilityTheory.DirectedMixedGraph.ancestors`, `ProbabilityTheory.DirectedMixedGraph.ancestorsSet`, `ProbabilityTheory.DirectedMixedGraph.ancestralHull`, `ProbabilityTheory.DirectedMixedGraph.ancestorsPair`, `ProbabilityTheory.DirectedMixedGraph.IsAncestralSet`, `ProbabilityTheory.DirectedMixedGraph.induce`, `ProbabilityTheory.DirectedMixedGraph.IsAcyclic`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral`, `ProbabilityTheory.DirectedMixedGraph.IsDAG`
- `ProbabilityTheory.DirectedMixedGraph.minimalOrder`, `ProbabilityTheory.DirectedMixedGraph.IsCompatibleOrder`, `ProbabilityTheory.DirectedMixedGraph.IsTopologicalOrder`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isCompatibleOrder_minimalOrder`, `ProbabilityTheory.DirectedMixedGraph.IsAcyclic.exists_isTopologicalOrder`
- `ProbabilityTheory.DirectedMixedGraph.IsConnectingWalk`, `ProbabilityTheory.DirectedMixedGraph.IsConnectingPath`, `ProbabilityTheory.DirectedMixedGraph.MSeparated`, `ProbabilityTheory.DirectedMixedGraph.IsColliderWalk`, `ProbabilityTheory.DirectedMixedGraph.IsColliderPath`, `ProbabilityTheory.DirectedMixedGraph.augmentedGraph`, `IsAncestral.exists_isConnectingPath_iff_exists_isConnectingWalk`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.mSeparated_iff_separates_augmented_induce`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isCompositionalGraphoid_mSeparated`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isSingletonTransitive_mSeparated`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.mSeparated_insert_of_ancestor`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.mSeparated_erase_of_not_ancestor`
- `ProbabilityTheory.DirectedMixedGraph.IsInducingPath`, `ProbabilityTheory.DirectedMixedGraph.IsMaximal`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isMaximal_iff_mSeparated_ancestorsPair`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isMaximal_iff_no_inducingPath`, `ProbabilityTheory.DirectedMixedGraph.IsDAG.isMaximal`, `ProbabilityTheory.DirectedMixedGraph.IsDAG.mSeparated_iff_dSeparated`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*; [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*


### Markov Equivalence, Ordered Stability, and Ancestral Independence Model Definitions

`PaperLib.Probability.AncestralGraph.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/Defs.lean) · 67 public theorems · 23 definitions · 728 lines

Foundational definitions and basic APIs for Markov equivalence, V-configurations, unshielded colliders, minimal collider paths, discriminating paths, disjoint-subset graphoid calculi, singleton-transitivity, ordered upward- and downward-stability, independence-model skeletons, directed skeletons, compatible partial orders, and ancestral Markov / faithfulness predicates.

**Main declarations**

- `ProbabilityTheory.DirectedMixedGraph.MarkovEquiv`, `ProbabilityTheory.DirectedMixedGraph.IsVConfig`, `ProbabilityTheory.DirectedMixedGraph.IsUnshieldedCollider`, `ProbabilityTheory.DirectedMixedGraph.interiorVerts`, `ProbabilityTheory.DirectedMixedGraph.IsMinimalColliderPath`, `ProbabilityTheory.DirectedMixedGraph.HasMinimalColliderSupport`, `ProbabilityTheory.DirectedMixedGraph.IsDiscriminatingPath`
- `ProbabilityTheory.IsDisjointSemiGraphoid`, `ProbabilityTheory.IsDisjointGraphoid`, `ProbabilityTheory.IsDisjointCompositionalGraphoid`, `ProbabilityTheory.sdiffIndep`, `ProbabilityTheory.isSemiGraphoid_sdiffIndep_iff`, `ProbabilityTheory.isGraphoid_sdiffIndep_iff`, `ProbabilityTheory.isCompositionalGraphoid_sdiffIndep_iff`
- `ProbabilityTheory.IsSingletonTransitive`, `ProbabilityTheory.IsOrderedUpwardStable`, `ProbabilityTheory.IsOrderedDownwardStable`, `ProbabilityTheory.IsOrderedStable`, `ProbabilityTheory.indepSkeleton`, `ProbabilityTheory.directedSkeleton`, `ProbabilityTheory.isAncestral_directedSkeleton`, `ProbabilityTheory.IsIndepCompatibleOrder`
- `ProbabilityTheory.DirectedMixedGraph.IsAncestralMarkov`, `ProbabilityTheory.DirectedMixedGraph.IsMinimallyMarkov`, `ProbabilityTheory.DirectedMixedGraph.IsConversePairwiseMarkov`, `ProbabilityTheory.DirectedMixedGraph.IsFaithful`, `ProbabilityTheory.IsGraphicalIndepModel`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*; [Ali, Richardson & Spirtes 2009](https://doi.org/10.1214/08-aos626), *Markov equivalence for ancestral graphs*


### Marginalization of Ancestral Graphs, Inducing Paths, and Maximality

`PaperLib.Probability.AncestralGraph.Marginalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/Marginalization.lean) · 26 public theorems · 4 definitions · 888 lines

Theory of latent-variable marginalization for directed ancestral graphs and ternary conditional independence models over arbitrary vertex types `V : Type*`, establishing graphoid closure of marginalized independence relations, inducing paths relative to a marginalized set `M`, preservation of strict ancestry and ancestrality under marginalization, loop-erasure and concatenation of relative inducing paths, and automatic maximality of marginalized ancestral graphs.

**Main declarations**

- `ProbabilityTheory.marginalizeIndep`, `ProbabilityTheory.IsSemiGraphoid.marginalizeIndep`, `ProbabilityTheory.IsGraphoid.marginalizeIndep`, `ProbabilityTheory.IsCompositionalGraphoid.marginalizeIndep`, `ProbabilityTheory.IsDisjointSemiGraphoid.marginalizeIndep`, `ProbabilityTheory.IsDisjointGraphoid.marginalizeIndep`, `ProbabilityTheory.IsDisjointCompositionalGraphoid.marginalizeIndep`, `ProbabilityTheory.IsSingletonTransitive.marginalizeIndep`
- `ProbabilityTheory.DirectedMixedGraph.IsInducingPathRel`, `ProbabilityTheory.DirectedMixedGraph.IsInducingPathRel.reverse`, `ProbabilityTheory.DirectedMixedGraph.isInducingPathRel_empty_iff`, `ProbabilityTheory.DirectedMixedGraph.isInducingPathRel_toWalk`, `ProbabilityTheory.DirectedMixedGraph.marginalize`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.marginalize_skeleton_adj`, `ProbabilityTheory.DirectedMixedGraph.marginalize_hasHead_iff`
- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.ancestors_marginalize_iff`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isAncestral_marginalize`
- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.hasHead_start_of_isInducingPathRel`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.hasHead_end_of_isInducingPathRel`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.exists_isInducingPathRel_of_interior_mem`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.exists_isInducingPathRel_of_append`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isMaximal_marginalize`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*; [Ali, Richardson & Spirtes 2009](https://doi.org/10.1214/08-aos626), *Markov equivalence for ancestral graphs*


### Marginalization Separation, Faithfulness, and the Latent Common-Cause Fork

`PaperLib.Probability.AncestralGraph.MarginalizationSep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/MarginalizationSep.lean) · 11 public theorems · 5 definitions · 1,264 lines

Richardson–Spirtes marginalization separation theorem for directed ancestral graphs over arbitrary vertex types `V : Type*`, establishing equivalence between $m$-separation in `G.marginalize M` and $m$-separation in `G` among subsets of `↥Mᶜ`, closure of global ancestral Markovianity, faithfulness, and graphical independence models under marginalization, and the three-vertex latent common-cause fork witness showing that DAGs are not closed under marginalization while maximal ancestral graphs are.

**Main declarations**

- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.mem_ancestralHull_marginalize_iff`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.mSeparated_marginalize_iff`
- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isAncestralMarkov_marginalize`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isFaithful_marginalize`, `ProbabilityTheory.IsGraphicalIndepModel.marginalizeIndep`
- `ProbabilityTheory.latentForkDAG`, `ProbabilityTheory.isDAG_latentForkDAG`, `ProbabilityTheory.latentForkDAG_marginalize_arc`, `ProbabilityTheory.not_isDAG_marginalize_latentForkDAG`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*; [Dawid 1979](https://doi.org/10.1111/j.2517-6161.1979.tb01052.x), *Conditional Independence in Statistical Theory*


### Markov Equivalence of Maximal Ancestral Graphs and Directed Acyclic Graphs

`PaperLib.Probability.AncestralGraph.MarkovEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/MarkovEquiv.lean) · 14 public theorems · 8 definitions · 1,386 lines

Sufficiency of the Zhao–Zheng–Liu minimal-collider-path criterion (`IsAncestral.markovEquiv_iff_minimalColliderSupport`) and Spirtes–Richardson discriminating-path criterion (`IsAncestral.markovEquiv_iff_discriminatingPath`) for Markov equivalence (`MarkovEquiv`) of finite maximal directed ancestral graphs, together with the DAG collider-walk bound (`IsDAG.length_le_two_of_isColliderWalk`), Verma–Pearl DAG Markov equivalence criterion (`IsDAG.markovEquiv_iff_skeleton_and_unshieldedCollider`), and the three-vertex DAG witnesses (`vermaPearlChainDAG`, `vermaPearlForkDAG`, `vermaPearlColliderDAG`, `vermaPearl_threeVertex_witness`).

**Main declarations**

- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.markovEquiv_iff_minimalColliderSupport`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.markovEquiv_iff_discriminatingPath`
- `ProbabilityTheory.DirectedMixedGraph.IsDAG.length_le_two_of_isColliderWalk`, `ProbabilityTheory.DirectedMixedGraph.IsDAG.markovEquiv_iff_skeleton_and_unshieldedCollider`
- `ProbabilityTheory.DirectedMixedGraph.vermaPearlChainDAG`, `ProbabilityTheory.DirectedMixedGraph.vermaPearlForkDAG`, `ProbabilityTheory.DirectedMixedGraph.vermaPearlColliderDAG`, `ProbabilityTheory.DirectedMixedGraph.vermaPearl_threeVertex_witness`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Ali, Richardson & Spirtes 2009](https://doi.org/10.1214/08-aos626), *Markov equivalence for ancestral graphs*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*; [Andersson, Madigan & Perlman 1997](https://doi.org/10.1214/aos/1031833662), *A characterization of Markov equivalence classes for acyclic digraphs*


### Minimal Collider Paths, Discriminating Paths, and Necessary Equivalence Invariants

`PaperLib.Probability.AncestralGraph.MinimalCollider` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/MinimalCollider.lean) · 11 public theorems · 5 definitions · 1,462 lines

Combinatorial invariants of Markov equivalence (`MarkovEquiv`) for maximal directed ancestral graphs:

- necessity of shared undirected skeletons (`IsAncestral.skeleton_eq_of_markovEquiv`), unshielded colliders (`IsAncestral.isUnshieldedCollider_iff_of_markovEquiv`), and collider status along common discriminating paths (`IsAncestral.discriminatingPath_isCollider_iff_of_markovEquiv`);
- equivalence between Zhao–Zheng–Liu minimal-collider-path agreement (`HasMinimalColliderSupport`) and Spirtes–Richardson unshielded-collider plus discriminating-path agreement (`IsAncestral.minimalColliderSupport_iff_discriminatingPath`);
- concrete 4-vertex maximal ancestral graph witness (`discriminatingColliderMAG`, `discriminatingNonColliderMAG`, `discriminatingPath_fourVertex_witness`) sharing skeletons and unshielded colliders while separated by a common discriminating path.

**Main declarations**

- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.skeleton_eq_of_markovEquiv`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isUnshieldedCollider_iff_of_markovEquiv`, `DirectedMixedGraph.IsAncestral.discriminatingPath_isCollider_iff_of_markovEquiv`
- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.minimalColliderSupport_iff_discriminatingPath`
- `ProbabilityTheory.DirectedMixedGraph.discriminatingColliderMAG`, `ProbabilityTheory.DirectedMixedGraph.discriminatingNonColliderMAG`, `ProbabilityTheory.DirectedMixedGraph.discriminatingPath_fourVertex_witness`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Ali, Richardson & Spirtes 2009](https://doi.org/10.1214/08-aos626), *Markov equivalence for ancestral graphs*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*


### Districts, Markov Blankets, and the Ordered Local Markov Property

`PaperLib.Probability.AncestralGraph.OrderedLocalMarkov` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/OrderedLocalMarkov.lean) · 61 public theorems · 10 definitions · 1,289 lines

Districts (bidirected connected components), induced districts, set-level parent operators, ancestral Markov blankets, topological predecessor sets, and Richardson's ordered local Markov equivalence for directed ancestral graphs under disjoint-subset semi-graphoid axioms, together with the Pearl–Verma single-blanket specialization on directed acyclic graphs and the four-vertex bidirected collider chain witness demonstrating sharpness of quantifying over all ancestral subsets.

**Main declarations**

- `ProbabilityTheory.DirectedMixedGraph.district`, `ProbabilityTheory.DirectedMixedGraph.districtIn`, `ProbabilityTheory.DirectedMixedGraph.parentsSet`, `ProbabilityTheory.DirectedMixedGraph.markovBlanket`
- `ProbabilityTheory.pastSet`, `ProbabilityTheory.DirectedMixedGraph.IsOrderedLocalMarkov`
- `ProbabilityTheory.DirectedMixedGraph.mem_district_self`, `ProbabilityTheory.DirectedMixedGraph.districtIn_subset`, `ProbabilityTheory.DirectedMixedGraph.markovBlanket_subset`, `ProbabilityTheory.DirectedMixedGraph.notMem_markovBlanket`, `ProbabilityTheory.DirectedMixedGraph.augmentedGraph_adj_iff_mem_markovBlanket`, `ProbabilityTheory.DirectedMixedGraph.augmentedGraph_isClique_markovBlanket`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.mSeparated_markovBlanket`
- `ProbabilityTheory.DirectedMixedGraph.IsAncestralMarkov.isOrderedLocalMarkov`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isOrderedLocalMarkov_iff_isAncestralMarkov`, `DirectedMixedGraph.IsAncestral.isOrderedLocalMarkov_iff_isAncestralMarkov_of_isSemiGraphoid`
- `ProbabilityTheory.DirectedMixedGraph.IsDAG.isOrderedLocalMarkov_iff_forall_pastSet`, `ProbabilityTheory.DirectedMixedGraph.IsDAG.isAncestralMarkov_iff_forall_pastSet`
- `ProbabilityTheory.bidirectedChainGraph`, `ProbabilityTheory.bidirectedChainOrder`, `ProbabilityTheory.bidirectedChainExtraGraph`, `ProbabilityTheory.bidirectedChainGraph_orderedLocalMarkov_witness`, `ProbabilityTheory.bidirectedChainGraph_pastSet_only_sharpness`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*; [Dawid 1979](https://doi.org/10.1111/j.2517-6161.1979.tb01052.x), *Conditional Independence in Statistical Theory*


### Ordered Stability and Graphical Faithfulness

`PaperLib.Probability.AncestralGraph.OrderedStability` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/OrderedStability.lean) · 30 public theorems · 3 definitions · 1,200 lines

Axiomatic independence-model theory of ordered upward- and downward-stability, directed skeletons, compatible partial orders, global and minimal ancestral Markovianity via moralization and the Pearl–Paz theorem, Sadeghi's graphical faithfulness characterization for maximal directed ancestral graphs, and the 4-vertex non-maximal sharpness counterexample.

**Main declarations**

- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isDisjointCompositionalGraphoid_mSeparated`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isOrderedUpwardStable_mSeparated`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isOrderedDownwardStable_mSeparated`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.isOrderedStable_mSeparated`
- `ProbabilityTheory.IsOrderedDownwardStable.sdiff_ancestorsPair`, `ProbabilityTheory.IsOrderedUpwardStable.union_of_subset_ancestorsPair`, `ProbabilityTheory.IsOrderedStable.ancestorsPair_of_indep`
- `ProbabilityTheory.DirectedMixedGraph.IsAncestral.indepSkeleton_mSeparated_of_isMaximal`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.directedSkeleton_minimalOrder_of_skeleton`, `ProbabilityTheory.DirectedMixedGraph.IsAncestral.directedSkeleton_mSeparated_minimalOrder`, `ProbabilityTheory.DirectedMixedGraph.IsFaithful.indepSkeleton_eq_skeleton`, `ProbabilityTheory.DirectedMixedGraph.IsFaithful.directedSkeleton_minimalOrder_eq`, `ProbabilityTheory.DirectedMixedGraph.IsFaithful.isMinimallyMarkov`, `ProbabilityTheory.DirectedMixedGraph.IsFaithful.isOrderedStable_minimalOrder`, `ProbabilityTheory.DirectedMixedGraph.IsFaithful.isDisjointCompositionalGraphoid`, `ProbabilityTheory.DirectedMixedGraph.IsFaithful.isSingletonTransitive`
- `ProbabilityTheory.isAncestralMarkov_directedSkeleton`, `ProbabilityTheory.isMinimallyMarkov_directedSkeleton`, `ProbabilityTheory.isFaithful_directedSkeleton`, `ProbabilityTheory.isGraphicalIndepModel_iff_exists_compatibleOrder`
- `ProbabilityTheory.nonMaximalCounterexampleDAG`, `ProbabilityTheory.nonMaximalCounterexampleGraph`, `ProbabilityTheory.isDAG_nonMaximalCounterexampleDAG`, `ProbabilityTheory.isAncestral_nonMaximalCounterexampleGraph`, `ProbabilityTheory.not_isMaximal_nonMaximalCounterexampleGraph`, `ProbabilityTheory.nonMaximalCounterexample_sharpness`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*; [Dawid 1979](https://doi.org/10.1111/j.2517-6161.1979.tb01052.x), *Conditional Independence in Statistical Theory*


### Measure-Theoretic Conditional Independence Bridges and Semi-Graphoid Calculus

`PaperLib.Probability.AncestralGraph.ProbCondIndep` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Probability/AncestralGraph/ProbCondIndep.lean) · 24 public theorems · 0 definitions · 288 lines

Bridge lemmas connecting `TauCeti.Probability.blockSigma`, `PaperLib.Probability.GraphicalModel.Graphoid` (`ProbabilityTheory.blockCondIndep`), and Mathlib's `ProbabilityTheory.CondIndep` to the disjoint-subset semi-graphoid framework used for ancestral graphical models (Dawid 1979, Pearl 1988, Lauritzen 1996).

**Main declarations**

- `ProbabilityTheory.blockSigma_singleton`, `ProbabilityTheory.blockSigma_insert`, `ProbabilityTheory.blockSigma_iUnion`
- `ProbabilityTheory.condIndep_of_le_left`, `ProbabilityTheory.condIndep_of_le_right`, `ProbabilityTheory.CondIndep.weak_union_sup`, `ProbabilityTheory.condIndep_bot_iff`
- `ProbabilityTheory.blockCondIndep_iff_condExp_inter`, `ProbabilityTheory.isDisjointSemiGraphoid_blockCondIndep`, `ProbabilityTheory.blockCondIndep_empty_right`, `ProbabilityTheory.blockCondIndep_empty_left`, `ProbabilityTheory.blockCondIndep_symm`, `ProbabilityTheory.blockCondIndep_comm`, `ProbabilityTheory.blockCondIndep_mono_left`, `ProbabilityTheory.blockCondIndep_mono_right`, `ProbabilityTheory.blockCondIndep_weak_union`, `ProbabilityTheory.blockCondIndep_contraction`, `ProbabilityTheory.blockCondIndep_sdiff_iff`
- `ProbabilityTheory.condIndep_comap_blockSigma_of_measurable_left`, `ProbabilityTheory.condIndep_comap_blockSigma_of_measurable_right`, `ProbabilityTheory.blockCondIndep_of_measurable_left`, `ProbabilityTheory.blockCondIndep_of_measurable_right`, `ProbabilityTheory.blockCondIndep_empty_iff_indep`, `ProbabilityTheory.blockCondIndep_empty_of_iIndepFun`

**Sources**: [Lauritzen 1996](https://doi.org/10.1093/oso/9780198522195.001.0001), *Graphical Models*; [Kallenberg 2021](https://doi.org/10.1007/978-3-030-61871-1), *Foundations of Modern Probability*; [Dawid 1979](https://doi.org/10.1111/j.2517-6161.1979.tb01052.x), *Conditional Independence in Statistical Theory*; [Richardson & Spirtes 2002](https://doi.org/10.1214/aos/1031689015), *Ancestral graph Markov models*


