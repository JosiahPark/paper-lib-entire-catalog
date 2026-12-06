# Phylogenetic Tree

Area `PaperLib.Combinatorics.PhylogeneticTree` of DeepMind's PaperLib: 19 modules, 1,330 public theorems, 383 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CladeHierarchy` | 19 | Ultrametric Clade Hierarchies, Rooted-Triple Uniqueness, and Equidistant Tree Bijection |
| `Cladogram` | 107 | Unrooted Cladograms, Leaf-Fixing Rigidity, and Leaf-Edge Surgery |
| `CoalescentHistory` | 101 | Coalescent Histories, Extended Histories, and Caterpillar Enumeration |
| `Enumeration` | 12 | Stanley's Bijection and Double-Factorial Enumeration of Phylogenetic Trees |
| `Equidistant` | 109 | Equidistant Phylogenetic Trees, Ultrametrics, and Coarse Types |
| `FourLeafInference` | 38 | Finite-Parent Phylogenetic Trees, Canonical Four-Leaf Trees, and Four-Leaf Inference Rules |
| `FringePattern` | 57 | Rankability, Ranked Tree-Child Networks, and General Fringe Patterns |
| `LabeledHistory` | 77 | Labeled Histories and Tie-Permitting Histories on Rooted Phylogenetic Trees |
| `PathDistance` | 51 | Leaf Depth, Path Distance, and Path-Difference Metric on Phylogenetic Trees |
| `PauplinLength` | 31 | Unrooted Binary Trees, Topological Kraft Identities, and Pauplin's Tree-Length Formula |
| `PlantedTree` | 78 | General Rooted-Tree LCA, Extended Vertex-Edge Poset, and Planted Phylogenetic Trees |
| `RankedTree` | 68 | Ranked Binary Trees and Time-Sliced Unary-Binary Trees |
| `RankedTreeChild` | 58 | Rooted Binary Phylogenetic Networks and Ranked Tree-Child Forward Histories |
| `RootedTriple` | 70 | Rooted Triples, Fan Triples, and Phylogenetic Tree Restrictions |
| `Shape` | 87 | Binary Tree Shapes, Canonical Nonplanar Representatives, and Phylogenetic Trees |
| `StanleyCoding` | 56 | Stanley's Bottom-Up Cherry-Contraction Coding of Phylogenetic Trees |
| `UltrametricSpace` | 98 | Ultrametric Dissimilarity Spaces, Equidistant Phylogenetic Trees, and Tropical Convexity |
| `UnaryBinaryTree` | 153 | Unary-Binary Ordered Rooted Trees |
| `YuleModel` | 60 | The Yule (Equal-Rate Markov) Distribution, Sackin Index, and Path-Distance Expectations |

### Ultrametric Clade Hierarchies, Rooted-Triple Uniqueness, and Equidistant Tree Bijection

`PaperLib.Combinatorics.PhylogeneticTree.CladeHierarchy` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/CladeHierarchy.lean) · 19 public theorems · 14 definitions · 703 lines

This module establishes the correspondence between projective/tropical three-point ultrametrics on a finite taxon type `ι` and equidistant rooted phylogenetic `ι`-trees with strictly positive internal branch lengths and arbitrary real pendant leaf lengths under standard Lean axioms:

1. **Off-diagonal ultrametric balls (`PhylogeneticTree.ultraBall`)**: center invariance and the laminar inclusion-or-disjointness hierarchy for arbitrary real radii `r ∈ ℝ`.
2. **Clade and rooted-triple reconstruction (`PhylogeneticTreeGraph.isoOfCladeRangeEq`, `EquidistantTree.nonempty_iso_of_hasRootedTriple_iff`, `EquidistantTree.iso_and_height_eq_of_treeDist_eq`)**: topological and metric uniqueness.
3. **Existence and characterization (`PhylogeneticTree.isThreePointUltrametric_iff_exists_equidistantTree`, `PhylogeneticTree.isUltrametricDissimilarity_iff_exists_equidistantTree`)**: laminar clade construction, classical nonnegative characterization, and a negative-distance `Fin 3` witness.

**Public declarations** (extracted from source; the module docstring lists none)

`ultraBall`, `ultraBall_def`, `mem_ultraBall_iff`, `self_mem_ultraBall`, `ultraBall_eq_of_mem`, `ultraBall_subset_or_disjoint`, `exists_ne_lca_eq_of_notMem_range_leaf`, `Iso.cladeOf_graphIso`, `Iso.lca_graphIso`, `isoOfCladeRangeEq`, `cladeOf_isoOfCladeRangeEq`, `nonempty_iso_iff_range_cladeOf_eq`, `mem_cladeOf_lca_iff_not_hasRootedTriple`, `nonempty_iso_of_hasRootedTriple_iff`, `iso_and_height_eq_of_treeDist_eq`, `nonempty_iso_of_mem_intrinsicInterior_affine`, `exists_equidistantTree_of_isThreePointUltrametric`, `isThreePointUltrametric_iff_exists_equidistantTree`, `exists_equidistantTree_nonneg_of_isUltrametricDissimilarity`, `isUltrametricDissimilarity_iff_exists_equidistantTree`, `exists_nonclassical_threePointUltrametric_equidistantTree_fin_three`

**Literature-linked results**

- *theorem, exact match* — Center invariance and laminarity of ultrametric balls, rooted-triple uniqueness, and the bijection between projective three-point ultrametrics and equidistant rooted phylogenetic trees. (19 declarations; Ardila & Klivans 2005; Hughes 2004; Böcker & Dress 1998; Speyer & Sturmfels 2004)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*; [Ardila & Klivans 2005](https://doi.org/10.1016/j.jctb.2005.06.004), *The Bergman complex of a matroid and phylogenetic trees*; [Hughes 2004](https://doi.org/10.1016/j.aim.2003.11.008), *Trees and ultrametric spaces: a categorical equivalence*; [Böcker & Dress 1998](https://doi.org/10.1006/aima.1998.1743), *Recovering Symbolically Dated, Rooted Trees from Symbolic Ultrametrics*; [Speyer & Sturmfels 2004](https://doi.org/10.1515/advg.2004.023), *The tropical Grassmannian*


### Unrooted Cladograms, Leaf-Fixing Rigidity, and Leaf-Edge Surgery

`PaperLib.Combinatorics.PhylogeneticTree.Cladogram` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/Cladogram.lean) · 107 public theorems · 36 definitions · 1,465 lines

Unrooted leaf-labelled binary trees (`Cladogram L`) over an arbitrary finite leaf set `L : Finset α`, represented as leaf-fixing isomorphism classes of concrete degree-`(1, 3)` trees on `CladogramVert L := {a : α // a ∈ L} ⊕ Fin (#L - 2)`.

**Main declarations**

- `CladogramVert`, `cladogramVertCast`, `card_cladogramVert`, `IsCladogramGraph`, `isCladogramGraph_def`, `isCladogramGraph_iff`, `IsCladogramGraph.card_verts`, `IsCladogramGraph.card_edgeFinset`, `IsCladogramGraph.natCard_edgeSet`, `IsCladogramGraph.existsUnique_adj_inl`, `IsCladogramGraph.not_adj_inl_inl`, `IsCladogramGraph.existsUnique_adj_inl_inr`, `IsCladogramGraph.isTree_induce_range_inr`.
- `LeafFixingIso`, `LeafFixingIso.mapEdge`, `LeafFixingIso.eq_refl`, `LeafFixingIso.subsingleton`, `SameCladogram`, `sameCladogramSetoid`, `Cladogram`, `Cladogram.mk`, `Cladogram.reprGraph`, `Cladogram.cast`, `Cladogram.Edge`, `Cladogram.edgeEquivOfMk`, `Cladogram.card_edge`, `Cladogram.castEdge`.
- `insertLeafOldVert`, `insertLeafNewLeaf`, `insertLeafNewInternal`, `insertLeafVertEquiv`, `insertLeafGraph`, `isCladogramGraph_insertLeafGraph`, `removeLeafVertEmb`, `removeLeafVertEquiv`, `removeLeafGraph`, `removedEdgeGraph`, `isCladogramGraph_removeLeafGraph`, `Cladogram.removeLeaf`, `Cladogram.removedEdge`, `Cladogram.insertLeaf`, `Cladogram.reinsertLeaf`, `Cladogram.equivSigmaEdge`.
- `Cladogram.isEmpty_of_card_lt_two`, `Cladogram.nonempty_of_two_le_card`, `Cladogram.subsingleton_of_card_le_three`, `Cladogram.unique_of_card_eq_two`, `Cladogram.unique_of_card_eq_three`, `Cladogram.card_eq_doubleFactorial`, `Cladogram.card_eq_two_mul_sub_five_doubleFactorial`, `Cladogram.card_icc_one_three`, `Cladogram.card_icc_one_four`, `Cladogram.instNontrivialIccOneFour`.

**Literature-linked results**

- *theorem, exact match* — Vertex and edge counts (2|L| - 2 and 2|L| - 3), leaf-fixing automorphism rigidity, and functoriality of leaf-removal surgery on unrooted cladograms. (107 declarations; Aldous 2000; Aldous 1996; Robinson & Foulds 1981; Diaconis & Holmes 1998)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Aldous 2000](https://doi.org/10.1017/s096354830000417x), *Mixing Time for a Markov Chain on Cladograms*; [Aldous 1996](https://doi.org/10.1007/978-1-4612-0719-1_1), *Probability Distributions on Cladograms*; [Robinson & Foulds 1981](https://doi.org/10.1016/0025-5564(81)90043-2), *Comparison of phylogenetic trees*; [Diaconis & Holmes 1998](https://doi.org/10.1073/pnas.95.25.14600), *Matchings and phylogenetic trees*


### Coalescent Histories, Extended Histories, and Caterpillar Enumeration

`PaperLib.Combinatorics.PhylogeneticTree.CoalescentHistory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/CoalescentHistory.lean) · 101 public theorems · 36 definitions · 1,197 lines

Path-indexed internal branch vertices and ancestry on `BinaryTreeShape α`, partial coalescent histories (`PartialCoalescentHistory`), Rosenberg's `r`-extended and `m`-rooted coalescent histories (`ExtendedCoalescentHistory`, `RootedCoalescentHistory`), and caterpillar trees (`IsCaterpillar`, `caterpillarOf`, `caterpillarNat`) with Degnan's Catalan enumeration.

**Public declarations** (extracted from source; the module docstring lists none)

`validBranchPath`, `validBranchPath_leaf`, `validBranchPath_branch_nil`, `validBranchPath_branch_cons_false`, `validBranchPath_branch_cons_true`, `validBranchPath_branch_cons`, `allBranchPaths`, `allBranchPaths_leaf`, `allBranchPaths_branch`, `length_allBranchPaths`, `mem_allBranchPaths_iff`, `nodup_allBranchPaths`, `BranchNode`, `ext`, `subtree`, `subtree_nil`, `numBranches_subtree_pos`, `leafLabels`, `leafLabels_def`, `leafLabels_ne_nil`, `leafLabels_subset`, `root`, `root_val`, `subtree_root`, `leafLabels_root`, `IsAncestor`, `isAncestor_def`, `isAncestor_iff`, `IsProperAncestor`, `isProperAncestor_def`, `isProperAncestor_iff`, `isAncestor_refl`, `isAncestor_trans`, `isAncestor_antisymm`, `root_isAncestor`, `leafLabels_subset_of_isAncestor`, `isAncestor_or_isAncestor_of_mem_leafLabels`, `liftLeft`, `liftRight`, `liftLeft_val` …

**Literature-linked results**

- *theorem, exact match* — Structural embedding properties, recursive decompositions for extended/rooted histories, and Degnan's Catalan enumeration of coalescent histories on matching caterpillar trees. (101 declarations; Degnan & Salter 2005; Rosenberg 2007; Rosenberg & Degnan 2010; Disanto & Rosenberg 2015)

**Sources**: [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Degnan & Salter 2005](https://doi.org/10.1111/j.0014-3820.2005.tb00891.x), *Gene tree distributions under the coalescent process*; [Rosenberg 2007](https://doi.org/10.1089/cmb.2006.0109), *Counting Coalescent Histories*; [Rosenberg & Degnan 2010](https://doi.org/10.1016/j.tpb.2009.12.004), *Coalescent histories for discordant gene trees and species trees*; [Disanto & Rosenberg 2015](https://doi.org/10.1089/cmb.2015.0015), *Coalescent Histories for Lodgepole Species Trees*


### Stanley's Bijection and Double-Factorial Enumeration of Phylogenetic Trees

`PaperLib.Combinatorics.PhylogeneticTree.Enumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/Enumeration.lean) · 12 public theorems · 1 definitions · 602 lines

This module completes the proof of Stanley's bijection between canonical nonplanar rooted binary phylogenetic trees `PhylogeneticTree n` on `n + 1` leaves `{1, ..., n + 1}` and pair partitions `Finpartition.IccPairing n` of `{1, ..., 2 * n}`, yielding the closed-form enumeration `Fintype.card (PhylogeneticTree n) = (2 * n - 1)‼`.

**Main declarations**

- `BinaryTreeShape.stanleyRun_inj`: injectivity of `BinaryTreeShape.stanleyRun m k` on canonical duplicate-free binary tree shapes sharing the same leaf-label set below `m`.
- `BinaryTreeShape.exists_stanleyRun_eq`: surjectivity of `BinaryTreeShape.stanleyRun m k` onto valid pair partitions of `S ∪ [m, m + k - 1)`.
- `PhylogeneticTree.stanleyToPairing_injective`, `PhylogeneticTree.stanleyToPairing_surjective`, `PhylogeneticTree.stanleyToPairing_bijective`: bijectivity of `PhylogeneticTree.stanleyToPairing`.
- `PhylogeneticTree.stanleyEquiv`, `PhylogeneticTree.stanleyEquiv_apply`, `PhylogeneticTree.stanleyEquiv_symm_apply_stanleyToPairing`, `PhylogeneticTree.stanleyToPairing_stanleyEquiv_symm`: the canonical equivalence `PhylogeneticTree n ≃ Finpartition.IccPairing n` and its simp/evaluation API.
- `PhylogeneticTree.card_eq_doubleFactorial`, `PhylogeneticTree.card_succ`, `PhylogeneticTree.card_two`, `PhylogeneticTree.card_three`: exact double-factorial enumeration `(2 * n - 1)‼`, recurrence `(2 * n + 1) * card (PhylogeneticTree n)`, and concrete evaluations.

**Literature-linked results**

- *theorem, exact match* — Injectivity, surjectivity, and the closed-form double-factorial cardinality formula |PhylogeneticTree n| = (2n - 1)!!. (12 declarations; Diaconis & Holmes 1998; Semple & Steel 2003; Harding 1971)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Diaconis & Holmes 1998](https://doi.org/10.1073/pnas.95.25.14600), *Matchings and phylogenetic trees*; [Semple & Steel 2003](https://doi.org/10.1016/s0196-8858(03)00098-8), *Cyclic permutations and evolutionary trees*; [Harding 1971](https://doi.org/10.1017/s0001867800037587), *The probabilities of rooted tree-shapes generated by random bifurcation*


### Equidistant Phylogenetic Trees, Ultrametrics, and Coarse Types

`PaperLib.Combinatorics.PhylogeneticTree.Equidistant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/Equidistant.lean) · 109 public theorems · 28 definitions · 1,298 lines

Flags: 3 formalization caveats

Equidistant phylogenetic trees on a finite taxon type `X` via laminar clade hierarchies, internal node depths, and leaf height (`PhylogeneticTree.CladeEquidistantTree X`), the three-point condition (`PhylogeneticTree.IsThreePoint`), the Semple–Steel correspondence, internal depth extrema (`PhylogeneticTree.CladeEquidistantTree.minInnerDepth`, `PhylogeneticTree.CladeEquidistantTree.maxInnerDepth`), and the coarse type partition (`PhylogeneticTree.CladeEquidistantTree.coarseType`). External edges may be negative while internal edges are strictly positive (`depth_strict_mono`).

**Main declarations**

- `PhylogeneticTree.IsThreePoint`, `PhylogeneticTree.isThreePoint_iff_max_le`, `PhylogeneticTree.shiftDist`, `PhylogeneticTree.IsThreePoint.shiftDist`, `PhylogeneticTree.isThreePoint_iff_ultrametric_of_nonneg`, `PhylogeneticTree.IsThreePoint.toPseudoMetricSpace`, `PhylogeneticTree.IsThreePoint.toMetricSpace`, `PhylogeneticTree.IsThreePoint.toIsUltrametricDist`, `PhylogeneticTree.isThreePoint_dist`.
- `PhylogeneticTree.CladeEquidistantTree`, `PhylogeneticTree.CladeEquidistantTree.lca`, `PhylogeneticTree.CladeEquidistantTree.treeDist`, `PhylogeneticTree.CladeEquidistantTree.treeDist_isThreePoint`, `PhylogeneticTree.CladeEquidistantTree.maxProperSubclades`, `PhylogeneticTree.CladeEquidistantTree.maxProperSubcladesPartition`, `PhylogeneticTree.CladeEquidistantTree.IsBinary`, `PhylogeneticTree.CladeEquidistantTree.shiftHeight`, `PhylogeneticTree.CladeEquidistantTree.ofThreePoint`, `PhylogeneticTree.CladeEquidistantTree.equivThreePoint`, `PhylogeneticTree.CladeEquidistantTree.shiftSetoid`, `PhylogeneticTree.CladeEquidistantTree.distShiftSetoid`, `PhylogeneticTree.CladeEquidistantTree.shiftQuotEquiv`.
- `PhylogeneticTree.CladeEquidistantTree.nonRootInnerClades`, `PhylogeneticTree.CladeEquidistantTree.innerClades`, `PhylogeneticTree.CladeEquidistantTree.minInnerDepth`, `PhylogeneticTree.CladeEquidistantTree.maxInnerDepth`, `PhylogeneticTree.CladeEquidistantTree.coarseType`, `PhylogeneticTree.CladeEquidistantTree.coarseTypePartition`, `PhylogeneticTree.CladeEquidistantTree.le_coarseTypePartition`, `PhylogeneticTree.CladeEquidistantTree.eq_coarseType_of_treeDist_split`, `PhylogeneticTree.CladeEquidistantTree.parts_eq_coarseType_iff`.
- `PhylogeneticTree.CladeEquidistantTree.caterpillarFourTree`, `PhylogeneticTree.CladeEquidistantTree.caterpillarFourTree_height`, `PhylogeneticTree.CladeEquidistantTree.starTreeThree`, `PhylogeneticTree.CladeEquidistantTree.not_isThreePoint_pathThree`, `PhylogeneticTree.CladeEquidistantTree.exists_isThreePoint_neg_offDiag`.

**Literature-linked results**

- *theorem, exact match* — The Semple-Steel correspondence between three-point ultrametrics and clade equidistant trees, shift-invariance properties, and coarse-type classification. (109 declarations; Gavryushkin & Drummond 2016; Ardila & Klivans 2005; Hughes 2004; Böcker & Dress 1998)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*; [Gavryushkin & Drummond 2016](https://doi.org/10.1016/j.jtbi.2016.05.001), *The space of ultrametric phylogenetic trees*; [Ardila & Klivans 2005](https://doi.org/10.1016/j.jctb.2005.06.004), *The Bergman complex of a matroid and phylogenetic trees*; [Hughes 2004](https://doi.org/10.1016/j.aim.2003.11.008), *Trees and ultrametric spaces: a categorical equivalence*; [Böcker & Dress 1998](https://doi.org/10.1006/aima.1998.1743), *Recovering Symbolically Dated, Rooted Trees from Symbolic Ultrametrics*


### Finite-Parent Phylogenetic Trees, Canonical Four-Leaf Trees, and Four-Leaf Inference Rules

`PaperLib.Combinatorics.PhylogeneticTree.FourLeafInference` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/FourLeafInference.lean) · 38 public theorems · 11 definitions · 1,204 lines

This module constructs rooted phylogenetic trees from finite parent maps equipped with a strict level function (`PhylogeneticTree.treeOfFinParent`), defines the five canonical four-leaf Newick tree topologies (`fourStarTree`, `cherryTwoLeavesTree`, `doubleCherryTree`, `fanOverLeafTree`, `caterpillarFourTree`) together with their clade, triple, and fan characterizations, and proves the complete Dekker–Bryant four-leaf inference rules `(i)–(vi)` (`PhylogeneticTree.fourLeaf_inference_i` through `PhylogeneticTree.fourLeaf_inference_vi`).

**Main declarations**

- **Finite parent tree construction**: `PhylogeneticTree.treeOfFinParent`, `PhylogeneticTree.reachParBool`, `PhylogeneticTree.treeOfFinParent_isAncestor_iff`, `PhylogeneticTree.treeOfFinParent_cladeOf_eq`, `PhylogeneticTree.treeOfFinParent_lca_eq`.
- **Canonical four-leaf Newick trees**: `PhylogeneticTree.fourStarTree`, `PhylogeneticTree.cherryTwoLeavesTree`, `PhylogeneticTree.doubleCherryTree`, `PhylogeneticTree.fanOverLeafTree`, `PhylogeneticTree.caterpillarFourTree`.
- **Four-leaf inference rules**: `PhylogeneticTree.fourLeaf_inference_i`, `PhylogeneticTree.fourLeaf_inference_ii`, `PhylogeneticTree.fourLeaf_inference_iii`, `PhylogeneticTree.fourLeaf_inference_iv`, `PhylogeneticTree.fourLeaf_inference_v`, `PhylogeneticTree.fourLeaf_inference_vi`.

**Literature-linked results**

- *theorem, exact match* — Clade, rooted-triple, and fan-triple characterizations of the five four-leaf topologies and soundness of the four-leaf rooted-triple inference rules. (37 declarations; Böcker & Dress 1998; Buneman 1974; Day 1987)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Böcker & Dress 1998](https://doi.org/10.1006/aima.1998.1743), *Recovering Symbolically Dated, Rooted Trees from Symbolic Ultrametrics*; [Buneman 1974](https://doi.org/10.1016/0095-8956(74)90047-1), *A note on the metric properties of trees*; [Day 1987](https://doi.org/10.1007/bf02458863), *Computational complexity of inferring phylogenies from dissimilarity matrices*


### Rankability, Ranked Tree-Child Networks, and General Fringe Patterns

`PaperLib.Combinatorics.PhylogeneticTree.FringePattern` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/FringePattern.lean) · 57 public theorems · 36 definitions · 1,478 lines

Flags: states conjecture(s)

Leaf-labeled rankability of rooted binary phylogenetic networks, ranked tree-child networks via orientation-flip equivalence of forward histories, the Bienvenu–Lambert–Steel equidistribution theorem (Bienvenu, Lambert, and Steel, *Random Structures & Algorithms* 60(4):653–689, 2022), and general fringe patterns with graph-theoretic occurrences and the limit law conjecture of Fuchs, Liu, and Yu (*Random Structures & Algorithms* 64(2):305–325, 2024).

**Main declarations**

- `PhylogeneticTree.ForwardHistory.toLabeledNetwork`, `PhylogeneticTree.PhylogeneticNetwork.IsRankable`: leaf-labeled realizations and rankability.
- `PhylogeneticTree.ForwardHistory.vertexEventRank`, `PhylogeneticTree.RankedNetworkIso`, `PhylogeneticTree.RankedTreeChildNetwork`, `PhylogeneticTree.ForwardHistory.flipHistory`, `PhylogeneticTree.flipAction`, `PhylogeneticTree.card_rankedTreeChildNetwork`: ranked tree-child networks and flip orbits.
- `PhylogeneticTree.rtcMeasure`, `PhylogeneticTree.RankedTreeChildNetwork.liftFlipInvariant`, `PhylogeneticTree.map_rtcMeasure_liftFlipInvariant`: uniform measure and equidistribution.
- `PhylogeneticTree.FringePattern`, `PhylogeneticTree.PhylogeneticNetwork.fringeOccurrenceCount`, `PhylogeneticTree.FringePatternLimitConjecture`: fringe patterns and limit law conjecture.

**Literature-linked results**

- *theorem, exact match* — Equidistribution of flip-invariant statistics between forward histories and uniform ranked tree-child networks, plus structural identities for fringe pattern occurrence counts. (57 declarations; Fuchs, Liu & Yu 2023; Fuchs, Yu & Zhang 2020; Caraceni, Fuchs & Yu 2022)
- *conjecture, exact match* — Fuchs-Liu-Yu asymptotic limit-law trichotomy conjecture (degenerate, Poisson, or Gaussian regime) for general fringe pattern occurrence counts in uniform ranked tree-child networks. (1 declaration; Fuchs, Liu & Yu 2023; Fuchs, Yu & Zhang 2020; Caraceni, Fuchs & Yu 2022)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Alon & Spencer 2008](https://doi.org/10.1002/9780470277331), *The Probabilistic Method*; [Fuchs, Liu & Yu 2023](https://doi.org/10.1002/rsa.21177), *Limit theorems for patterns in ranked tree-child networks*; [Fuchs, Yu & Zhang 2020](https://doi.org/10.1016/j.ejc.2020.103278), *On the asymptotic growth of the number of tree-child networks*; [Caraceni, Fuchs & Yu 2022](https://doi.org/10.1016/j.disc.2022.112944), *Bijections for ranked tree-child networks*


### Labeled Histories and Tie-Permitting Histories on Rooted Phylogenetic Trees

`PaperLib.Combinatorics.PhylogeneticTree.LabeledHistory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/LabeledHistory.lean) · 77 public theorems · 21 definitions · 1,141 lines

Flags: states conjecture(s)

This module develops the combinatorial theory of non-simultaneous and tie-permitting (simultaneous) labeled histories on rooted phylogenetic tree topologies represented by `TauCeti.ReducedPlanarTree`, together with canonical unlabeled shape invariance in `SimpleGraph.CanonTree`, the Hammersley--Grimmett tree shapes, and open extremal conjectures for simultaneous bifurcating trees. All proved results hold under standard Lean axioms.

**Main declarations**

- `PhylogeneticTree.treeHeight`, `PhylogeneticTree.IsStrictlyRFurcating`, `PhylogeneticTree.IsStrictlyBifurcating`, `PhylogeneticTree.binaryNode`: tree height, strict $r$-furcation, strict bifurcation, and binary branching on `TauCeti.ReducedPlanarTree`.
- `PhylogeneticTree.toCanonTree`, `PhylogeneticTree.canonTreeNumLeaves`, `PhylogeneticTree.childEquivOfToCanonTreeEq`: canonical unordered unlabeled tree shape in `SimpleGraph.CanonTree` and shape invariance of leaf count, internal-node count, height, and strict $r$-furcation.
- `PhylogeneticTree.InternalNode`, `PhylogeneticTree.IsAncestor`, `PhylogeneticTree.subtreeAt`, `PhylogeneticTree.internalNodeOrderIsoOfToCanonTreeEq`: finite ancestor poset of internal nodes and its isomorphism under unlabeled shape equality.
- `PhylogeneticTree.LabeledHistory`, `PhylogeneticTree.numLabeledHistories`, `PhylogeneticTree.TiePermittingHistory`, `PhylogeneticTree.eventHistoriesCount`, `PhylogeneticTree.TiePermittingHistoryTotal`, `PhylogeneticTree.numTiePermittingHistories`: non-simultaneous labeled histories, event-stratified tie-permitting histories, height and internal-node bounds, and bijection at maximum event count.
- `PhylogeneticTree.hammersleySplit`, `PhylogeneticTree.hammersleyTree`, `PhylogeneticTree.SimultaneousBifurcatingMaxTotalConjecture`, `PhylogeneticTree.SimultaneousBifurcatingMaxEventConjecture`: Hammersley--Grimmett bifurcating tree shapes and canonical open conjectures on maximizing tie-permitting labeled histories.

**Literature-linked results**

- *theorem, exact match* — Invariance of labeled-history and tie-permitting history counts under canonical unordered tree-shape equivalence and structural formulas for Hammersley-Grimmett shapes. (77 declarations; Harding 1971; Mathur & Rosenberg 2023; Batty & Rogers 1982; Steel & McKenzie 2001)
- *conjecture, close match* — Open conjecture asserting that the Hammersley-Grimmett tree shape uniquely maximizes the total number of tie-permitting labeled histories among strictly bifurcating n-leaf rooted trees. (1 declaration; Harding 1971; Mathur & Rosenberg 2023; Batty & Rogers 1982)
- *conjecture, close match* — Open conjecture asserting that the Hammersley-Grimmett tree shape maximizes the count of z-event tie-permitting labeled histories for every ceil(log_2 n) &lt;= z &lt;= n - 1. (1 declaration; Harding 1971; Mathur & Rosenberg 2023; Batty & Rogers 1982)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Harding 1971](https://doi.org/10.1017/s0001867800037587), *The probabilities of rooted tree-shapes generated by random bifurcation*; [Mathur & Rosenberg 2023](https://doi.org/10.1186/s13015-023-00224-4), *All galls are divided into three or more parts: recursive enumeration of labeled histories for galled trees*; [Batty & Rogers 1982](https://doi.org/10.1137/0603038), *Some Maximal Solutions of the Generalized Subadditive Inequality*; [Steel & McKenzie 2001](https://doi.org/10.1016/s0025-5564(00)00061-4), *Properties of phylogenetic trees generated by Yule-type speciation models*


### Leaf Depth, Path Distance, and Path-Difference Metric on Phylogenetic Trees

`PaperLib.Combinatorics.PhylogeneticTree.PathDistance` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/PathDistance.lean) · 51 public theorems · 6 definitions · 700 lines

Flags: 4 formalization caveats

This module defines the root-to-leaf depth $\delta_t(a)$ and the combinatorial path distance $d_t(a, b)$ on polymorphic binary tree shapes `BinaryTreeShape α` and phylogenetic trees `PhylogeneticTree n`, establishes their invariance under nonplanar child swaps (`SameNonplanarTree`) and canonicalization (`canonicalize`), proves structural bounds and the triangle inequality on duplicate-free trees, and defines the Euclidean path-difference distance $d_\nu(T_1, T_2)$ on `PhylogeneticTree n`.

**Main declarations**

- `BinaryTreeShape.leafDepth`, `BinaryTreeShape.leafDepth_leaf`, `BinaryTreeShape.leafDepth_branch`, `BinaryTreeShape.leafDepth_branch_of_mem_left`, `BinaryTreeShape.leafDepth_branch_of_notMem_left`, `BinaryTreeShape.leafDepth_branch_of_mem_right`, `BinaryTreeShape.leafDepth_le_numBranches`, `BinaryTreeShape.SameNonplanarTree.leafDepth_eq`, `BinaryTreeShape.leafDepth_symmBranch_of_mem_left`, `BinaryTreeShape.leafDepth_symmBranch_of_mem_right`, `BinaryTreeShape.leafDepth_canonicalize`: root-to-leaf depth on binary tree shapes and its invariance under nonplanar swaps.
- `BinaryTreeShape.leafDist`, `BinaryTreeShape.leafDist_leaf`, `BinaryTreeShape.leafDist_branch`, `BinaryTreeShape.leafDist_self`, `BinaryTreeShape.leafDist_branch_left_left`, `BinaryTreeShape.leafDist_branch_right_right`, `BinaryTreeShape.leafDist_branch_left_right`, `BinaryTreeShape.leafDist_branch_right_left`, `BinaryTreeShape.leafDist_comm`, `BinaryTreeShape.leafDist_le_leafDepth_add_leafDepth`, `BinaryTreeShape.leafDist_le_two_mul_numBranches`, `BinaryTreeShape.leafDist_triangle`, `BinaryTreeShape.SameNonplanarTree.leafDist_eq`, `BinaryTreeShape.leafDist_symmBranch_left_left`, `BinaryTreeShape.leafDist_symmBranch_right_right`, `BinaryTreeShape.leafDist_symmBranch_left_right`, `BinaryTreeShape.leafDist_symmBranch_right_left`, `BinaryTreeShape.leafDist_canonicalize`: combinatorial leaf-to-leaf path distance, metric properties, and nonplanar invariance.
- `PhylogeneticTree.leafDepth`, `PhylogeneticTree.leafDist`, `PhylogeneticTree.pathDiffSq`, `PhylogeneticTree.pathDiffDist`, `PhylogeneticTree.pathDiffSq_nonneg`, `PhylogeneticTree.pathDiffSq_self`, `PhylogeneticTree.pathDiffSq_comm`, `PhylogeneticTree.pathDiffSq_eq_zero_iff`, `PhylogeneticTree.pathDiffDist_nonneg`, `PhylogeneticTree.pathDiffDist_self`, `PhylogeneticTree.pathDiffDist_comm`, `PhylogeneticTree.pathDiffDist_sq`, `PhylogeneticTree.pathDiffDist_eq_zero_iff`, `PhylogeneticTree.pathDiffDist_triangle`, `PhylogeneticTree.pathDiffDist_zero`, `PhylogeneticTree.pathDiffDist_one`, `PhylogeneticTree.exists_pathDiffDist_two_eq_sqrt_two`: leaf depth, path distance, and the Euclidean path-difference distance on phylogenetic trees of order `n`.

**Literature-linked results**

- *theorem, exact match* — Nonplanar swap invariance, canonicalization invariance, structural depth bounds, triangle inequality on duplicate-free trees, and metric axioms for the path-difference distance. (51 declarations; Steel & McKenzie 2001; Robinson & Foulds 1981; Buneman 1974)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Steel & McKenzie 2001](https://doi.org/10.1016/s0025-5564(00)00061-4), *Properties of phylogenetic trees generated by Yule-type speciation models*; [Robinson & Foulds 1981](https://doi.org/10.1016/0025-5564(81)90043-2), *Comparison of phylogenetic trees*; [Buneman 1974](https://doi.org/10.1016/0095-8956(74)90047-1), *A note on the metric properties of trees*


### Unrooted Binary Trees, Topological Kraft Identities, and Pauplin's Tree-Length Formula

`PaperLib.Combinatorics.PhylogeneticTree.PauplinLength` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/PauplinLength.lean) · 31 public theorems · 2 definitions · 670 lines

This module develops unrooted binary (trivalent internal) trees on `SimpleGraph V`, their topological dyadic Kraft identities on rooted sectors and leaf pairs, and Pauplin's balanced minimum evolution (BME) tree-length formula:

1. **Unrooted binary trees and degree-leaf counting**: trees in which every vertex has open-neighborhood cardinality `1` or `3`, satisfying `|V| + 2 = 2 * |G.leafFinset|`, `|E| + 3 = 2 * |G.leafFinset|`, and `2 ≤ |G.leafFinset|` on finite vertex types.
2. **Binary-sector and leaf-pair Kraft identities**: dyadic leaf weights `2 ^ (-dist u l)` sum to `1` on any binary rooted sector, `1 / 2` from any fixed leaf to all other leaves of a finite unrooted binary tree, and `|G.leafFinset| / 2` over all ordered distinct leaf pairs (Parker and Ram 1999; Pauplin 2000).
3. **Balanced minimum evolution estimator and Pauplin's formula**: `G.bmeTreeLength D` is linear in `D`, transforms under affine shifts `a + b * D i j` on unrooted binary trees, and recovers `∑ e ∈ G.edgeFinset, Sym2.lift ⟨w, hw⟩ e` on geodesic path weights (Pauplin 2000).
4. **Benchmarks**: positive witnesses on `pathGraph 2` and `doubleStar 2 2`, and a negative sharpness benchmark on `starGraph (none : Option (Fin 4))` with single-leaf Kraft sum `3 / 4`.

**Main declarations**

- `SimpleGraph.IsUnrootedBinaryTree`, `SimpleGraph.isUnrootedBinaryTree_iff_degree`, `SimpleGraph.Iso.isUnrootedBinaryTree_iff`, `SimpleGraph.IsUnrootedBinaryTree.card_verts_add_two_eq_two_mul_card_leafFinset`, `SimpleGraph.IsUnrootedBinaryTree.card_edgeFinset_add_three_eq_two_mul_card_leafFinset`, `SimpleGraph.IsUnrootedBinaryTree.two_le_card_leafFinset`
- `SimpleGraph.IsTree.sum_two_zpow_neg_dist_sector_leaves`, `SimpleGraph.IsUnrootedBinaryTree.sum_two_zpow_neg_dist_sector_of_adj`, `SimpleGraph.IsUnrootedBinaryTree.sum_two_zpow_neg_dist_erase_eq_half`, `SimpleGraph.IsUnrootedBinaryTree.sum_two_zpow_neg_dist_offDiag_eq_half_card`
- `SimpleGraph.bmeTreeLength`, `SimpleGraph.bmeTreeLength_const_of_isUnrootedBinaryTree`, `SimpleGraph.bmeTreeLength_affine_of_isUnrootedBinaryTree`, `SimpleGraph.IsTree.mem_uniquePath_edges_iff`, `SimpleGraph.IsUnrootedBinaryTree.bmeTreeLength_uniquePath_weight`
- `SimpleGraph.isUnrootedBinaryTree_pathGraph_two`, `SimpleGraph.isUnrootedBinaryTree_doubleStar_two_two`, `SimpleGraph.card_leafFinset_doubleStar_two_two`, `SimpleGraph.not_isUnrootedBinaryTree_starGraph_fin_four`, `SimpleGraph.sum_two_zpow_neg_dist_erase_starGraph_fin_four`

**Literature-linked results**

- *theorem, exact match* — Degree-leaf counting formula |V| + 2 = 2|L|, rooted-sector dyadic Kraft identities, and Pauplin's balanced minimum evolution tree-length theorem. (31 declarations; Catanzaro, Labbé, Pesenti & Salazar-González 2011; Haws, Hodge & Yoshida 2011; Fiorini & Joret 2011; Buneman 1974)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Catanzaro, Labbé, Pesenti & Salazar-González 2011](https://doi.org/10.1287/ijoc.1110.0455), *The Balanced Minimum Evolution Problem*; [Haws, Hodge & Yoshida 2011](https://doi.org/10.1007/s11538-011-9640-x), *Optimality of the Neighbor Joining Algorithm and Faces of the Balanced Minimum Evolution Polytope*; [Fiorini & Joret 2011](https://doi.org/10.1016/j.orl.2011.10.003), *Approximating the balanced minimum evolution problem*; [Buneman 1974](https://doi.org/10.1016/0095-8956(74)90047-1), *A note on the metric properties of trees*


### General Rooted-Tree LCA, Extended Vertex-Edge Poset, and Planted Phylogenetic Trees

`PaperLib.Combinatorics.PhylogeneticTree.PlantedTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/PlantedTree.lean) · 78 public theorems · 17 definitions · 1,096 lines

This module provides three foundational building blocks on `SimpleGraph.IsTree` and `PhylogeneticTreeGraph`:

1. **General rooted-tree LCA (`SimpleGraph.IsTree.lca`, `SimpleGraph.IsTree.lcaFinset`)**: binary and finite-set least common ancestors on arbitrary (not necessarily finite or degree-restricted) rooted trees, unifying with `PhylogeneticTreeGraph.lca`.
2. **Extended vertex-edge partial order (`SimpleGraph.IsTree.ExtLe`, `ExtLt`, `ExtIncomparable`)**: orientation `(edgeUpper, edgeLower)` of tree edges and the partial order on `V ⊕ G.edgeSet` placing the root `o` at the top and subdividing each edge `uv` strictly between `v` and `u`.
3. **Planted phylogenetic trees (`PhylogeneticTree.PlantedPhyloTree`)**: rooted phylogenetic trees with a degree-1 planted root `0_T` above the stem root `ρ_T`, bridging bidirectionally with `PhylogeneticTreeGraph` via `ofPhylogeneticTreeGraph` and `toPhylogeneticTreeGraph`.

**Public declarations** (extracted from source; the module docstring lists none)

`isAncestor_linear`, `lcaFinset`, `isAncestor_lcaFinset_iff`, `lcaFinset_isAncestor`, `lca`, `isAncestor_lca_iff`, `lca_eq_of_forall_isAncestor`, `lca_comm`, `lca_self`, `lca_isAncestor_left`, `lca_isAncestor_right`, `lca_eq_left_iff`, `lca_eq_right_iff`, `lca_assoc`, `edgeLower`, `edgeUpper`, `edgeUpper_def`, `edgeLower_ne_root`, `coe_edge_eq`, `isChild_edgeUpper_edgeLower`, `edgeLower_injective`, `edgeOfChild`, `edgeLower_edgeOfChild`, `edgeUpper_edgeOfChild`, `edgeOfChild_coe`, `edgeOfChild_def`, `edgeLower_eq_of_isChild`, `edgeUpper_eq_of_isChild`, `extLowerVert`, `extUpperVert`, `extLowerVert_inl`, `extLowerVert_inr`, `extUpperVert_inl`, `extUpperVert_inr`, `ExtLe`, `extLe_def`, `extLe_inl_inl`, `extLe_inl_inr`, `extLe_inr_inl`, `extLe_inr_inr` …

**Literature-linked results**

- *theorem, exact match* — Order-theoretic LCA laws, extended vertex-edge poset properties, and conversion theorems between planted and unplanted phylogenetic tree graphs. (78 declarations; Böcker & Dress 1998; Buneman 1974; Hughes 2004)

**Sources**: [Serre 1980](https://doi.org/10.1007/978-3-642-61856-7), *Trees*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Böcker & Dress 1998](https://doi.org/10.1006/aima.1998.1743), *Recovering Symbolically Dated, Rooted Trees from Symbolic Ultrametrics*; [Buneman 1974](https://doi.org/10.1016/0095-8956(74)90047-1), *A note on the metric properties of trees*; [Hughes 2004](https://doi.org/10.1016/j.aim.2003.11.008), *Trees and ultrametric spaces: a categorical equivalence*


### Ranked Binary Trees and Time-Sliced Unary-Binary Trees

`PaperLib.Combinatorics.PhylogeneticTree.RankedTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/RankedTree.lean) · 68 public theorems · 15 definitions · 1,194 lines

This module develops rankings on ordered rooted binary trees (`BinaryTree.Ranking`), the canonical time-sliced unary-binary tree `BinaryTree.Ranking.slicedTree` obtained by subdividing edges across time slices, the resulting time-slice partition of vertices and leaf-indexed ancestor paths, and time-slice incomparability finsets.

**Main declarations**

- `UnaryBinaryTree.IsChild`: immediate parent-child relation on `UnaryBinaryTree.Node`, with exact characterization by `unaryChild`, `leftChild`, and `rightChild`.
- `UnaryBinaryTree.leafEquivFin`: canonical left-to-right DFS equivalence between `UnaryBinaryTree.LeafNode t` and `Fin t.numLeaves`.
- `BinaryTree.Ranking`: structure of a ranking `π : V(t) → {1, ..., n}` on a binary tree `t` with `n = t.numLeaves` leaves, together with `rank_lt_of_isBinary`, `existsUnique_internal_with_rank`, `rank_root`, and concrete witnesses `caterpillarRanking`, `completeTwoRanking`, and `completeTwoRankingAlt`.
- `BinaryTree.Ranking.slicedSubtree`, `BinaryTree.Ranking.slicedTree`: recursive edge-subdivision construction of the time-sliced unary-binary tree `T_π`, with `numLeaves_slicedTree`, `depth_lt_numLeaves`, `isLeaf_slicedTree_iff`, `sliceFinset`, `card_sliceFinset`, `existsUnique_isBinary_in_slice`, `two_mul_totalNodes_slicedTree`, and `totalNodes_slicedTree`.
- `BinaryTree.Ranking.nodeAtSlice`, `BinaryTree.Ranking.leafEquivFin`, `BinaryTree.Ranking.nodeAtSliceByFin`: time-slice ancestor selection for leaves, with uniqueness (`eq_nodeAtSlice_of_isAncestor`), endpoint values (`nodeAtSlice_one`, `nodeAtSlice_numLeaves`), and single-step child transitions (`nodeAtSlice_succ_child`).
- `BinaryTree.Ranking.sliceIncompFinset`: same-slice incomparability finset, with `mem_sliceIncompFinset_iff`, `card_sliceIncompFinset`, `incomparable_of_mem_sliceIncompFinset`, `three_mul_sum_card_sliceIncompFinset`, and `sum_card_sliceIncompFinset_le`.

**Literature-linked results**

- *theorem, close match* — Correctness of time-sliced edge subdivision, vertex partition by temporal slice, leaf-indexed ancestor path structure, and incomparability identities. (68 declarations; Harding 1971; Gavryushkin & Drummond 2016; Caraceni, Fuchs & Yu 2022)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Harding 1971](https://doi.org/10.1017/s0001867800037587), *The probabilities of rooted tree-shapes generated by random bifurcation*; [Gavryushkin & Drummond 2016](https://doi.org/10.1016/j.jtbi.2016.05.001), *The space of ultrametric phylogenetic trees*; [Caraceni, Fuchs & Yu 2022](https://doi.org/10.1016/j.disc.2022.112944), *Bijections for ranked tree-child networks*


### Rooted Binary Phylogenetic Networks and Ranked Tree-Child Forward Histories

`PaperLib.Combinatorics.PhylogeneticTree.RankedTreeChild` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/RankedTreeChild.lean) · 58 public theorems · 32 definitions · 1,215 lines

Flags: 1 formalization caveat

This module develops the combinatorial and probabilistic foundations of rooted binary phylogenetic networks on finite acyclic directed graphs, the tree-child condition, and the forward evolutionary construction of ranked tree-child networks (Bienvenu, Lambert, and Steel, *Random Structures & Algorithms* 60(4):653–689, 2022), culminating in the canonical realization of every forward history as a genuine rooted binary tree-child phylogenetic network under standard Lean axioms.

**Main declarations**

- `PhylogeneticTree.PhylogeneticNetwork`, `PhylogeneticTree.PhylogeneticNetwork.IsLeaf`, `PhylogeneticTree.PhylogeneticNetwork.IsTreeNode`, `PhylogeneticTree.PhylogeneticNetwork.IsReticNode`, `PhylogeneticTree.PhylogeneticNetwork.IsTreeChild`, `PhylogeneticTree.PhylogeneticNetwork.adj_irrefl`: rooted binary phylogenetic networks on `Digraph V` with `Digraph.IsAcyclic` and the tree-child property.
- `PhylogeneticTree.LineageSlot`, `PhylogeneticTree.Lineage`, `PhylogeneticTree.EventRecord`, `PhylogeneticTree.ForwardHistory`, `PhylogeneticTree.ForwardHistory.card_forwardHistory`, `PhylogeneticTree.ForwardHistory.extLineages`, `PhylogeneticTree.ForwardHistory.events`: forward-construction evolutionary histories, cardinality `((n - 1)!)^2`, and structural invariants.
- `PhylogeneticTree.ForwardHistory.RawVertex`, `PhylogeneticTree.ForwardHistory.isValidVertex`, `PhylogeneticTree.ForwardHistory.ForwardVertex`, `PhylogeneticTree.ForwardHistory.srcRaw`, `PhylogeneticTree.ForwardHistory.rawEdge`, `PhylogeneticTree.ForwardHistory.consumes`, `PhylogeneticTree.ForwardHistory.lineage_unique_consumer`, `PhylogeneticTree.ForwardHistory.rawVertexRank`, `PhylogeneticTree.ForwardHistory.rawEdge_rank_lt`, `PhylogeneticTree.ForwardHistory.toPhylogeneticNetwork`, `PhylogeneticTree.ForwardHistory.toPhylogeneticNetwork_isTreeChild`: canonical DAG realization of a forward history as a rooted binary tree-child phylogenetic network.
- `PhylogeneticTree.forwardMeasure`, `PhylogeneticTree.instIsProbabilityMeasureForwardMeasure`, `PhylogeneticTree.integral_forwardMeasure_eq_sum`: uniform probability measure on `ForwardHistory n.1` for `2 ≤ n.1`.

**Literature-linked results**

- *theorem, exact match* — Acyclicity, degree invariants, tree-child satisfaction, and canonical realization of every forward evolutionary history as a genuine rooted binary tree-child network. (58 declarations; Cardona, Rossello & Valiente 2009; Cardona & Zhang 2020; Fuchs, Yu & Zhang 2020; Caraceni, Fuchs & Yu 2022)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Chartrand, Lesniak & Zhang 2015](https://doi.org/10.1201/b19731), *Graphs & Digraphs*; [Cardona, Rossello & Valiente 2009](https://doi.org/10.1109/tcbb.2007.70270), *Comparison of Tree-Child Phylogenetic Networks*; [Cardona & Zhang 2020](https://doi.org/10.1016/j.jcss.2020.06.001), *Counting and enumerating tree-child networks and their subclasses*; [Fuchs, Yu & Zhang 2020](https://doi.org/10.1016/j.ejc.2020.103278), *On the asymptotic growth of the number of tree-child networks*; [Caraceni, Fuchs & Yu 2022](https://doi.org/10.1016/j.disc.2022.112944), *Bijections for ranked tree-child networks*


### Rooted Triples, Fan Triples, and Phylogenetic Tree Restrictions

`PaperLib.Combinatorics.PhylogeneticTree.RootedTriple` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/RootedTriple.lean) · 70 public theorems · 29 definitions · 1,312 lines

This module develops combinatorial rooted triples (`ab|c`) and fan triples (`a|b|c`) on an arbitrary taxon type `ι`, their display predicates and consistency for rooted and planted phylogenetic trees, the three-leaf classification and equidistant ultrametric bridge, and the canonical tree restriction `T|_{L'}` obtained by suppressing non-root degree-2 vertices on the minimal connecting subtree.

**Main declarations**

- **Triples and consistency**: `PhylogeneticTree.RootedTriple`, `PhylogeneticTree.FanTriple`, `PhylogeneticTree.PhylogeneticTreeGraph.DisplaysTriple`, `PhylogeneticTree.PhylogeneticTreeGraph.DisplaysFan`, `PhylogeneticTree.PhylogeneticTreeGraph.AgreesWith`, `PhylogeneticTree.ConsistentTripleSet`, `PhylogeneticTree.ConsistentTriplePair`, `PhylogeneticTree.PlantedPhyloTree.DisplaysTriple`, `PhylogeneticTree.PlantedPhyloTree.DisplaysFan`.
- **Three-leaf classification and ultrametric bridge**: `PhylogeneticTree.PhylogeneticTreeGraph.displaysTriple_or_displaysFan`, `PhylogeneticTree.EquidistantTree.displaysTriple_iff_hasRootedTriple`.
- **Tree restriction and display**: `PhylogeneticTree.RestrictVert`, `PhylogeneticTree.PhylogeneticTreeGraph.restrict`, `PhylogeneticTree.PhylogeneticTreeGraph.restrictSet`, `PhylogeneticTree.PhylogeneticTreeGraph.relabelTaxa`, `PhylogeneticTree.PhylogeneticTreeGraph.DisplaysTree`, `PhylogeneticTree.PhylogeneticTreeGraph.restrict_isAncestor_iff`, `PhylogeneticTree.PhylogeneticTreeGraph.restrict_lca`, `PhylogeneticTree.PhylogeneticTreeGraph.restrict_displaysTriple_iff`, `PhylogeneticTree.PhylogeneticTreeGraph.restrict_displaysFan_iff`, `PhylogeneticTree.PhylogeneticTreeGraph.fin4Emb`, `PhylogeneticTree.PlantedPhyloTree.DisplaysTree`.

**Literature-linked results**

- *theorem, exact match* — Three-leaf trichotomy, equivalence between rooted-triple display and equidistant ultrametric inequalities, and display preservation under canonical phylogenetic tree restriction. (70 declarations; Böcker & Dress 1998; Buneman 1974; Ardila & Klivans 2005)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*; [Böcker & Dress 1998](https://doi.org/10.1006/aima.1998.1743), *Recovering Symbolically Dated, Rooted Trees from Symbolic Ultrametrics*; [Buneman 1974](https://doi.org/10.1016/0095-8956(74)90047-1), *A note on the metric properties of trees*; [Ardila & Klivans 2005](https://doi.org/10.1016/j.jctb.2005.06.004), *The Bergman complex of a matroid and phylogenetic trees*


### Binary Tree Shapes, Canonical Nonplanar Representatives, and Phylogenetic Trees

`PaperLib.Combinatorics.PhylogeneticTree.Shape` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/Shape.lean) · 87 public theorems · 15 definitions · 948 lines

This module develops polymorphic leaf-labelled binary tree shapes `BinaryTreeShape α` over an arbitrary label type `α`, nonplanar equivalence modulo left/right child swaps (`SameNonplanarTree`), canonical representatives with ordered sibling subtrees (`IsCanonical`, `symmBranch`, `canonicalize`, and the quotient bijection `nonplanarQuotientEquivCanonical`), leaf substitution (`substLeaves`) and cherry extraction (`cherries`), bounded-fuel shape enumeration (`treesOfFuel`), and the finite type `PhylogeneticTree n` of canonical nonplanar binary trees with `n + 1` leaves labelled `1, ..., n + 1`.

**Main declarations**

- `BinaryTreeShape`, `BinaryTreeShape.leafLabels`, `BinaryTreeShape.numBranches`, `BinaryTreeShape.length_leafLabels_eq_numBranches_add_one`, `BinaryTreeShape.leafLabels_ne_nil`, `BinaryTreeShape.numBranches_eq_zero_iff`, `BinaryTreeShape.minLabel`, `BinaryTreeShape.minLabel_mem_leafLabels`, `BinaryTreeShape.minLabel_le_of_mem_leafLabels`: polymorphic leaf-labelled binary tree shapes and basic structural invariants.
- `BinaryTreeShape.SameNonplanarTree`, `BinaryTreeShape.sameNonplanarTreeSetoid`, `BinaryTreeShape.IsCanonical`, `BinaryTreeShape.symmBranch`, `BinaryTreeShape.canonicalize`, `BinaryTreeShape.eq_of_sameNonplanarTree_of_isCanonical`, `BinaryTreeShape.existsUnique_isCanonical_of_nodup`, `BinaryTreeShape.nonplanarQuotientEquivCanonical`, `BinaryTreeShape.exists_isCanonical`, `BinaryTreeShape.exists_not_isCanonical`: nonplanar swap equivalence, canonical representatives, and the quotient-to-canonical equivalence on duplicate-free leaf-labelled trees.
- `BinaryTreeShape.substLeaves`, `BinaryTreeShape.cherries`, `BinaryTreeShape.cherries_symmBranch`, `BinaryTreeShape.treesOfFuel`: leaf substitution, cherry sets, and bounded-fuel enumeration.
- `IsPhylogeneticTree`, `PhylogeneticTree`, `PhylogeneticTree.ext`, `PhylogeneticTree.instFintype`, `PhylogeneticTree.instUniqueZero`, `PhylogeneticTree.instUniqueOne`, `PhylogeneticTree.instNontrivialTwo`: phylogenetic trees on `n + 1` leaves `1, ..., n + 1`.

**Literature-linked results**

- *theorem, exact match* — Quotient bijection between nonplanar equivalence classes and canonical representatives, leaf-substitution functoriality, and cherry-extraction properties. (87 declarations; Diaconis & Holmes 1998; Harding 1971; Semple & Steel 2003)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Diaconis & Holmes 1998](https://doi.org/10.1073/pnas.95.25.14600), *Matchings and phylogenetic trees*; [Harding 1971](https://doi.org/10.1017/s0001867800037587), *The probabilities of rooted tree-shapes generated by random bifurcation*; [Semple & Steel 2003](https://doi.org/10.1016/s0196-8858(03)00098-8), *Cyclic permutations and evolutionary trees*


### Stanley's Bottom-Up Cherry-Contraction Coding of Phylogenetic Trees

`PaperLib.Combinatorics.PhylogeneticTree.StanleyCoding` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/StanleyCoding.lean) · 56 public theorems · 5 definitions · 1,096 lines

Flags: 2 formalization caveats

This module formalizes Stanley's bottom-up cherry-contraction coding of leaf-labelled binary tree shapes (`BinaryTreeShape`) and phylogenetic trees (`PhylogeneticTree n`) into pair partitions (`Finpartition.IccPairing n`).

**Main declarations**

- `BinaryTreeShape.minCherryMin`, `BinaryTreeShape.minCherryMin_branch_of_not_leaves`, `BinaryTreeShape.minCherryMin_symmBranch`, `BinaryTreeShape.minCherryMin_lt_top_iff`, `BinaryTreeShape.minCherryMin_eq_top_iff`, `BinaryTreeShape.minCherryMin_le_min_of_mem_cherries`, `BinaryTreeShape.minCherryMin_eq_inf_cherries`, `BinaryTreeShape.pairwiseDisjoint_cherries`, `BinaryTreeShape.card_of_mem_cherries`, `BinaryTreeShape.numBranches_eq_one_iff`: minimum cherry label, cherry disjointness, and structural characterizations.
- `BinaryTreeShape.stanleyStep`, `BinaryTreeShape.stanleyStep_branch_of_not_leaves`, `BinaryTreeShape.fst_stanleyStep_mem_cherries`, `BinaryTreeShape.fst_stanleyStep_subset`, `BinaryTreeShape.card_fst_stanleyStep`, `BinaryTreeShape.min_fst_stanleyStep`, `BinaryTreeShape.fst_stanleyStep_eq_of_mem_cherries_of_min_eq`, `BinaryTreeShape.numBranches_snd_stanleyStep`, `BinaryTreeShape.toFinset_leafLabels_snd_stanleyStep`, `BinaryTreeShape.nodup_leafLabels_snd_stanleyStep`, `BinaryTreeShape.isCanonical_snd_stanleyStep`, `BinaryTreeShape.mem_or_mem_cherries_of_mem_cherries_snd_stanleyStep`, `BinaryTreeShape.mem_cherries_snd_stanleyStep_of_ne`, `BinaryTreeShape.substLeaves_snd_stanleyStep`, `BinaryTreeShape.minCherryMin_and_stanleyStep_substLeaves_cherry`: single cherry-contraction step, preservation of duplicate-freeness and canonicity, cherry evolution, and substitution bridges.
- `BinaryTreeShape.stanleyRun`, `BinaryTreeShape.snd_stanleyRun_eq_leaf`, `BinaryTreeShape.biUnion_fst_stanleyRun`, `BinaryTreeShape.card_of_mem_fst_stanleyRun`, `BinaryTreeShape.disjoint_fst_stanleyStep_of_mem_fst_stanleyRun`, `BinaryTreeShape.notMem_fst_stanleyRun_of_stanleyStep`, `BinaryTreeShape.pairwiseDisjoint_fst_stanleyRun`, `BinaryTreeShape.card_fst_stanleyRun`, `BinaryTreeShape.cherries_subset_fst_stanleyRun`, `BinaryTreeShape.mem_cherries_of_mem_fst_stanleyRun_of_lt`, `BinaryTreeShape.filter_lt_fst_stanleyRun_eq_cherries`, `BinaryTreeShape.min_fst_stanleyStep_lt_of_mem_fst_stanleyRun`: iterated cherry contraction and multi-step partition and cherry-eligibility invariants.
- `PhylogeneticTree.stanleyBlocks`, `PhylogeneticTree.stanleyToPairing`, `PhylogeneticTree.stanleyToPairing_parts`, `PhylogeneticTree.stanleyToPairing_zero`, `PhylogeneticTree.stanleyToPairing_one`: Stanley's coding from `PhylogeneticTree n` into `Finpartition.IccPairing n`, base cases, and concrete order-`2` evaluations.

**Literature-linked results**

- *theorem, exact match* — Uniqueness of the minimum-labeled cherry, leaf-set and canonicality preservation under single-step contraction, and well-definedness of Stanley's pair-partition coding. (56 declarations; Diaconis & Holmes 1998; Semple & Steel 2003; Harding 1971)

**Sources**: [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Diaconis & Holmes 1998](https://doi.org/10.1073/pnas.95.25.14600), *Matchings and phylogenetic trees*; [Semple & Steel 2003](https://doi.org/10.1016/s0196-8858(03)00098-8), *Cyclic permutations and evolutionary trees*; [Harding 1971](https://doi.org/10.1017/s0001867800037587), *The probabilities of rooted tree-shapes generated by random bifurcation*


### Ultrametric Dissimilarity Spaces, Equidistant Phylogenetic Trees, and Tropical Convexity

`PaperLib.Combinatorics.PhylogeneticTree.UltrametricSpace` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/UltrametricSpace.lean) · 98 public theorems · 17 definitions · 1,425 lines

Flags: 1 formalization caveat

This module develops real-valued dissimilarity maps, projective/tropical three-point ultrametrics on distinct triples, classical nonnegative ultrametric dissimilarities, tropical convexity and Pareto/co-Pareto preservation of rooted triples, intrinsic-interior constancy of rooted triples, rooted unweighted phylogenetic trees, and equidistant phylogenetic trees with arbitrary real pendant leaf lengths and strictly positive internal branch lengths.

**Main declarations**

- `PhylogeneticTree.IsDissimilarityMap`, `PhylogeneticTree.IsThreePointUltrametric`, `PhylogeneticTree.isThreePointUltrametric_iff_three_point`, `PhylogeneticTree.isThreePointUltrametric_add_offDiag`, `PhylogeneticTree.isThreePointUltrametric_tropSup'`, `PhylogeneticTree.isThreePointUltrametric_tropMinNeg'`
- `PhylogeneticTree.IsUltrametricDissimilarity`, `PhylogeneticTree.isUltrametricDissimilarity_iff_isThreePointUltrametric_and_nonneg`, `PhylogeneticTree.IsUltrametricDissimilarity.toPseudoMetricSpace`, `PhylogeneticTree.IsUltrametricDissimilarity.toMetricSpace`
- `PhylogeneticTree.HasRootedTriple`, `PhylogeneticTree.hasRootedTriple_of_offDiag_eq_tropSup'_of_forall`, `PhylogeneticTree.exists_hasRootedTriple_of_offDiag_eq_tropSup'`, `PhylogeneticTree.hasRootedTriple_iff_of_open_segment_ultrametric`, `PhylogeneticTree.hasRootedTriple_iff_of_mem_intrinsicInterior`
- `PhylogeneticTree.PhylogeneticTreeGraph`, `PhylogeneticTree.PhylogeneticTreeGraph.Iso`, `PhylogeneticTree.PhylogeneticTreeGraph.lca`, `PhylogeneticTree.PhylogeneticTreeGraph.cladeOf`
- `PhylogeneticTree.EquidistantTree`, `PhylogeneticTree.EquidistantTree.branchLength`, `PhylogeneticTree.EquidistantTree.sum_branchLength_root_leaf_of_isPath`, `PhylogeneticTree.EquidistantTree.treeDist`, `PhylogeneticTree.EquidistantTree.treeDist_eq_sum_edges_of_isPath`, `PhylogeneticTree.EquidistantTree.isThreePointUltrametric_treeDist`, `PhylogeneticTree.EquidistantTree.hasRootedTriple_treeDist_iff`, `PhylogeneticTree.EquidistantTree.shiftInternalHeight`

**Literature-linked results**

- *theorem, exact match* — Bridges between classical and projective ultrametrics, Pareto/co-Pareto preservation of rooted triples under tropical convex combinations, and intrinsic-interior constancy theorems. (98 declarations; Speyer & Sturmfels 2004; Ardila & Klivans 2005; Hughes 2004; Gavryushkin & Drummond 2016)

**Sources**: [Maclagan & Sturmfels 2015](https://doi.org/10.1090/gsm/161), *Introduction to Tropical Geometry*; [Deza & Laurent 1997](https://doi.org/10.1007/978-3-642-04295-9), *Geometry of Cuts and Metrics*; [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Speyer & Sturmfels 2004](https://doi.org/10.1515/advg.2004.023), *The tropical Grassmannian*; [Ardila & Klivans 2005](https://doi.org/10.1016/j.jctb.2005.06.004), *The Bergman complex of a matroid and phylogenetic trees*; [Hughes 2004](https://doi.org/10.1016/j.aim.2003.11.008), *Trees and ultrametric spaces: a categorical equivalence*; [Gavryushkin & Drummond 2016](https://doi.org/10.1016/j.jtbi.2016.05.001), *The space of ultrametric phylogenetic trees*


### Unary-Binary Ordered Rooted Trees

`PaperLib.Combinatorics.PhylogeneticTree.UnaryBinaryTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/UnaryBinaryTree.lean) · 153 public theorems · 51 definitions · 1,161 lines

This module develops ordered rooted unary-binary trees (`UnaryBinaryTree`), their structural measures, path-addressed vertex sets (`UnaryBinaryTree.Node`, `UnaryBinaryTree.LeafNode`), ancestor partial order and incomparability finsets, left-to-right leaf listings and leftmost leaves, subtree embeddings, the canonical equivalence between Mathlib's `BinaryTree Unit` and binary `UnaryBinaryTree`s, special binary tree families (`caterpillar`, `complete`, `IsBalanced`), and the Boustrophedon minimum-split logarithmic upper bound.

**Main declarations**

- `UnaryBinaryTree`: inductive type of ordered rooted trees whose internal vertices have out-degree `1` (`unary`) or `2` (`binary`), with leaves `leaf`.
- `UnaryBinaryTree.numLeaves`, `UnaryBinaryTree.numUnary`, `UnaryBinaryTree.numBinary`, `UnaryBinaryTree.numInternal`, `UnaryBinaryTree.totalNodes`, `UnaryBinaryTree.height`, `UnaryBinaryTree.IsBinary`: structural invariants and their arithmetic identities (`numLeaves_eq_numBinary_add_one`, `totalNodes_eq_two_mul_numLeaves_sub_one_add_numUnary`).
- `UnaryBinaryTree.Step`, `UnaryBinaryTree.validPath`, `UnaryBinaryTree.Node`, `UnaryBinaryTree.LeafNode`: path-indexed vertex and leaf sets with constructive `Fintype` instances and exact cardinalities (`card_node`, `card_leafNode`).
- `UnaryBinaryTree.Node.root`, `UnaryBinaryTree.Node.subtree`, `UnaryBinaryTree.Node.isLeaf`, `UnaryBinaryTree.Node.isUnary`, `UnaryBinaryTree.Node.isBinary`, `UnaryBinaryTree.Node.unaryChild`, `UnaryBinaryTree.Node.leftChild`, `UnaryBinaryTree.Node.rightChild`, `UnaryBinaryTree.Node.parent?`: local tree navigation.
- `UnaryBinaryTree.IsAncestor`, `UnaryBinaryTree.IsProperAncestor`, `UnaryBinaryTree.Incomparable`, `UnaryBinaryTree.incompFinset`: prefix ancestor partial order and incomparability finsets.
- `UnaryBinaryTree.Node.leafList`, `UnaryBinaryTree.Node.leftmostLeaf`, `UnaryBinaryTree.Node.ofSubtree`: left-to-right DFS leaf listings, leftmost leaves, and subtree vertex embeddings.
- `BinaryTree.toUnaryBinaryTree`, `BinaryTree.equivBinaryUnaryBinary`: canonical embedding and equivalence identifying `BinaryTree Unit` with `{ t : UnaryBinaryTree // t.IsBinary }`.
- `BinaryTree.caterpillar`, `BinaryTree.complete`, `BinaryTree.IsBalanced`, `BinaryTree.eq_complete_of_isBalanced_of_numLeaves_eq_two_pow`: caterpillar and complete binary trees, leaf-balanced trees, and uniqueness of balanced trees of power-of-two size.
- `BinaryTree.minSplitSum`, `BinaryTree.minSplitSum_le_numLeaves_mul_logb`: sum of smaller subtree leaf counts over internal vertices and its `n log₂ n` upper bound.

**Literature-linked results**

- *theorem, close match* — Inductive counting identities, leaf enumeration, equivalence between Mathlib binary trees and binary unary-binary trees, and ancestor/incomparability lemmas. (149 declarations; Harding 1971; Steel & McKenzie 2001; Caraceni, Fuchs & Yu 2022)

**Sources**: [Stanley 2011](https://doi.org/10.1017/cbo9781139058520), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Harding 1971](https://doi.org/10.1017/s0001867800037587), *The probabilities of rooted tree-shapes generated by random bifurcation*; [Steel & McKenzie 2001](https://doi.org/10.1016/s0025-5564(00)00061-4), *Properties of phylogenetic trees generated by Yule-type speciation models*; [Caraceni, Fuchs & Yu 2022](https://doi.org/10.1016/j.disc.2022.112944), *Bijections for ranked tree-child networks*


### The Yule (Equal-Rate Markov) Distribution, Sackin Index, and Path-Distance Expectations

`PaperLib.Combinatorics.PhylogeneticTree.YuleModel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/PhylogeneticTree/YuleModel.lean) · 60 public theorems · 11 definitions · 1,425 lines

Flags: 2 formalization caveats

This module develops the Yule (Equal-Rate Markov) probability distribution $P_Y$ on canonical nonplanar phylogenetic trees `PhylogeneticTree n` with $N = n + 1$ leaves labelled $1, \dots, n + 1$, together with the Sackin imbalance index $S(T)$ and total pairwise path distance $D(T)$. It establishes invariance under nonplanar child swaps and relabellings, proves the cherry-split factorization and master expectation recurrence, proves normalization $\sum_{T \in \mathcal{P}_n} P_Y(T) = 1$ and leaf-pair exchangeability of expected path distance, and evaluates the closed-form Yule expectations $\mathbb{E}_Y[S] = 2 N (H_N - 1)$ and $\mathbb{E}_Y[D] = 2 N (N + 1) H_N - 4 N^2$.

**Main declarations**

- `BinaryTreeShape.yuleInternalProd`, `BinaryTreeShape.yuleInternalProd_pos`, `BinaryTreeShape.SameNonplanarTree.yuleInternalProd_eq`, `BinaryTreeShape.yuleInternalProd_symmBranch`, `BinaryTreeShape.yuleInternalProd_canonicalize`: product of subtree leaf counts over internal branch vertices and its nonplanar invariance.
- `BinaryTreeShape.sackinIndex`, `BinaryTreeShape.sackinIndex_branch`, `BinaryTreeShape.SameNonplanarTree.sackinIndex_eq`, `BinaryTreeShape.sackinIndex_symmBranch`, `BinaryTreeShape.sackinIndex_canonicalize`: Sackin imbalance index and its branch recurrence.
- `BinaryTreeShape.totalLeafDist`, `BinaryTreeShape.totalLeafDist_branch`, `BinaryTreeShape.SameNonplanarTree.totalLeafDist_eq`, `BinaryTreeShape.totalLeafDist_symmBranch`, `BinaryTreeShape.totalLeafDist_canonicalize`: total pairwise leaf-to-leaf path distance and its branch decomposition.
- `BinaryTreeShape.mapLabels`, `BinaryTreeShape.leafDepth_mapLabels`, `BinaryTreeShape.leafDist_mapLabels`, `BinaryTreeShape.IsCanonical.mapLabels`, `BinaryTreeShape.mapLabels_symmBranch`: leaf relabelling functoriality and order preservation.
- `PhylogeneticTree.SubPhylogeneticTree`, `PhylogeneticTree.relabelToSub`, `PhylogeneticTree.yuleProb`, `PhylogeneticTree.yuleProb_symmBranch_sub`, `PhylogeneticTree.two_mul_sum_succ`, `PhylogeneticTree.sum_yuleProb_mul_split`: subset-labelled canonical trees, Yule probabilities, and the cherry-split expectation formula.
- `PhylogeneticTree.sum_yuleProb_eq_one`, `PhylogeneticTree.sum_leafDist_yuleProb_eq`, `PhylogeneticTree.sackinIndex`, `PhylogeneticTree.expectedSackinIndex`, `PhylogeneticTree.totalLeafDist`, `PhylogeneticTree.expectedTotalLeafDist`: Yule normalization, leaf-pair symmetry, and expected Sackin and total path-distance formulas.

**Literature-linked results**

- *theorem, exact match* — Swap and relabeling invariance, cherry-split factorization of Yule probabilities, probability normalization, and exact expectation formulas for the Sackin index and total path distance. (60 declarations; Aldous 2001; Steel & McKenzie 2001; Sackin 1972; Blum & François 2005)

**Sources**: [Garamszegi 2014](https://doi.org/10.1007/978-3-662-43550-2), *Modern Phylogenetic Comparative Methods and Their Application in Evolutionary Biology*; [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Aldous 2001](https://doi.org/10.1214/ss/998929474), *Stochastic models and descriptive statistics for phylogenetic trees, from Yule to today*; [Steel & McKenzie 2001](https://doi.org/10.1016/s0025-5564(00)00061-4), *Properties of phylogenetic trees generated by Yule-type speciation models*; [Sackin 1972](https://doi.org/10.1093/sysbio/21.2.225), *"Good" and "Bad" Phenograms*; [Blum & François 2005](https://doi.org/10.1016/j.mbs.2005.03.003), *On statistical tests of phylogenetic tree imbalance: The Sackin and other indices revisited*


