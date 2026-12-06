# Unrooted Phylogeny

Area `PaperLib.Combinatorics.UnrootedPhylogeny` of DeepMind's PaperLib: 7 modules, 173 public theorems, 44 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `CharacterThreshold` | 23 | Semidyadic Closure, Edge-Cut Separation, and Character Thresholds |
| `Defs` | 60 | Unrooted Phylogenetic X-Trees, Convex Characters, and Edge-Cut Partitions |
| `LinkedQuartet` | 14 | Linked Edge-Quartet Certificates and the Huber–Moulton–Steel Theorem |
| `Quartet` | 23 | Unrooted Quartets, Quartet Display, and Distinguished Internal Edges |
| `QuartetDefinitiveness` | 4 | Quartet Definitiveness for Binary Phylogenetic X-Trees |
| `QuartetSplits` | 13 | Quartet Definability, Semidyadic Inference, and Edge-Split Characterization |
| `SempleSteel` | 36 | The Semple–Steel Lower Bound via Nearest-Neighbor Interchange |

### Semidyadic Closure, Edge-Cut Separation, and Character Thresholds

`PaperLib.Combinatorics.UnrootedPhylogeny.CharacterThreshold` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/UnrootedPhylogeny/CharacterThreshold.lean) · 23 public theorems · 9 definitions · 1,260 lines

Flags: 3 formalization caveats · states conjecture(s)

This module develops character-threshold and semidyadic-closure foundations on top of `PaperLib.Combinatorics.UnrootedPhylogeny.LinkedQuartet`:

1. **Semidyadic quartet closure (`SimpleGraph.SemidyadicClosure`)**: the inductive closure of a quartet set `Q : Set (Quartet X)` under fixed-anchor quartet transitivity and five-taxon semidyadic inference, together with soundness under quartet display (`SimpleGraph.displaysQuartet_semidyadicClosure`) and quartet definability from closure equality (`SimpleGraph.definesByQuartets_of_semidyadicClosure`).
2. **Matching property and distinctness of edge-cut characters**: branch presence at any non-leaf vertex in a convex part's subtree hull, forcing separated internal edges in a binary phylogenetic tree to form a matching (`SimpleGraph.IsConvexCharacter.separatedInternalEdges_disjoint_endpoints`), and distinctness of `edgeCutCharacter` on any two disjoint edge sets `B₁, B₂` where `(B₁ ∩ T.edgeSet)` or `(B₂ ∩ T.edgeSet)` is nonempty (`SimpleGraph.edgeCutCharacter_ne_of_disjoint_nonempty`).
3. **Optimal `r`-state character counts and the Semple–Steel threshold**: `SimpleGraph.DefinesByRStateCharacters`, `SimpleGraph.minDefiningCharacters`, `SimpleGraph.extremalDefiningCharacters` ($d_r(n)$), `SimpleGraph.sempleSteelThreshold` ($n_r$), the Semple–Steel lower bound on $d_r(n)$, and exact values at `n = 4, r = 2`.
4. **Open problems in character-threshold theory**: `SimpleGraph.LinearCharacterThresholdConjecture`, `SimpleGraph.BoundedConflictDegreeQuestion`, and `SimpleGraph.SemidyadicBlockPartitionQuestion`.

**Main declarations**

- `SimpleGraph.SemidyadicClosure`, `SimpleGraph.SemidyadicClosure.subset`, `SimpleGraph.SemidyadicClosure.mono`, `SimpleGraph.semidyadicClosure_semidyadicClosure`, `SimpleGraph.displaysQuartet_semidyadicClosure`, `SimpleGraph.definesByQuartets_of_semidyadicClosure`
- `SimpleGraph.IsConvexCharacter.exists_adj_mem_hull_of_separated`, `SimpleGraph.IsConvexCharacter.separatedInternalEdges_disjoint_endpoints`, `SimpleGraph.edgeCutCharacter_ne_of_disjoint_nonempty`
- `SimpleGraph.DefinesByRStateCharacters`, `SimpleGraph.definesByRStateCharacters_def`, `SimpleGraph.minDefiningCharacters`, `SimpleGraph.extremalDefiningCharacters`, `SimpleGraph.sempleSteelThreshold`, `SimpleGraph.semple_steel_lower_bound_minDefiningCharacters`, `SimpleGraph.semple_steel_lower_bound_extremalDefiningCharacters`, `SimpleGraph.minDefiningCharacters_quartetTree_two`
- `SimpleGraph.LinearCharacterThresholdConjecture`, `SimpleGraph.linearCharacterThresholdConjecture_def`, `SimpleGraph.BoundedConflictDegreeQuestion`, `SimpleGraph.boundedConflictDegreeQuestion_def`, `SimpleGraph.SemidyadicBlockPartitionQuestion`, `SimpleGraph.semidyadicBlockPartitionQuestion_def`

**Literature-linked results**

- *conjecture, close match* — States the open linear character threshold conjecture asserting an upper bound N(r) &lt;= O(r) on the binary phylogenetic tree size above which extremal r-state defining character complexity stabilizes. (1 declaration; Steel 1992; Grünewald, Steel & Swenson 2007; Steel & Sanderson 2010)
- *conjecture, close match* — Formulates the open bounded conflict-degree question on minimal r-state character collections defining binary phylogenetic X-trees. (1 declaration; Steel 1992; Grünewald, Steel & Swenson 2007; Dress, Huber & Moulton 1997)
- *conjecture, close match* — Formulates the open semidyadic block-partition question regarding whether extremal character-defined phylogenetic trees admit bounded-conflict semidyadic closures. (1 declaration; Steel 1992; Grünewald, Steel & Swenson 2007; Dress, Hendy, Huber & Moulton 1997)
- *theorem, close match* — Proves idempotence and soundness of semidyadic closure, lower bounds on extremal defining character complexity, small-tree exact evaluations, and equivalence reformulations of the threshold questions. (23 declarations; Steel 1992; Grünewald, Steel & Swenson 2007; Steel & Sanderson 2010)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Steel 1992](https://doi.org/10.1007/bf02618470), *The complexity of reconstructing trees from qualitative characters and subtrees*; [Grünewald, Steel & Swenson 2007](https://doi.org/10.1016/j.mbs.2006.11.005), *Closure operations in phylogenetics*; [Steel & Sanderson 2010](https://doi.org/10.1016/j.aml.2009.08.009), *Characterizing phylogenetically decisive taxon coverage*; [Dress, Huber & Moulton 1997](https://doi.org/10.1007/bf02558485), *Some variations on a theme by Buneman*; [Dress, Hendy, Huber & Moulton 1997](https://doi.org/10.1007/bf02558484), *On the number of vertices and edges of the Buneman graph*


### Unrooted Phylogenetic X-Trees, Convex Characters, and Edge-Cut Partitions

`PaperLib.Combinatorics.UnrootedPhylogeny.Defs` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/UnrootedPhylogeny/Defs.lean) · 60 public theorems · 14 definitions · 1,037 lines

This module develops foundational definitions and structural APIs for unrooted phylogenetic `X`-trees, convex characters, and edge-cut partitions on canonical `SimpleGraph V` trees with a leaf-labeling embedding `leaf : X ↪ V`:

1. **Unrooted phylogenetic `X`-trees (`SimpleGraph.IsPhylogeneticXTree`, `SimpleGraph.IsBinaryPhylogeneticXTree`, `SimpleGraph.XTreeIso`)**: trees whose terminal (unique-neighbor) vertices coincide with `Set.range leaf` and whose internal vertices all have degree at least `3` (respectively equal to `3` in the binary case), together with label-preserving graph isomorphisms `XTreeIso`, internal vertex/tree/edge sets (`SimpleGraph.internalVertices`, `SimpleGraph.internalTree`, `SimpleGraph.internalEdgeSet`), leaf reachability in every split branch (`IsPhylogeneticXTree.exists_leaf_mem_splitSide`), and binary vertex and internal-edge counting identities.
2. **Convex characters and edge-cut partitions (`SimpleGraph.IsConvexCharacter`, `SimpleGraph.edgeCutCharacter`, `SimpleGraph.DefinesByCharacters`)**: partitions `χ : Finpartition (Finset.univ : Finset X)` whose parts have vertex-disjoint subtree hulls, their characterization via connected vertex colorings (`isConvexCharacter_iff_exists_connected_extension`), edge-cut partitions induced by deleting an edge subset `B`, and character-definability up to `XTreeIso`.
3. **Concrete witnesses**: `clawGraph 3` as a binary phylogenetic `Fin 3`-tree and `clawGraph 4` as a non-binary phylogenetic `Fin 4`-tree.

**Main declarations**

- `SimpleGraph.IsPhylogeneticXTree`, `SimpleGraph.isPhylogeneticXTree_def`, `SimpleGraph.IsPhylogeneticXTree.isTerminalVertex_leaf`, `SimpleGraph.IsPhylogeneticXTree.not_isTerminalVertex_of_three_le`, `SimpleGraph.IsPhylogeneticXTree.leaf_not_adj_leaf`
- `SimpleGraph.IsBinaryPhylogeneticXTree`, `SimpleGraph.isBinaryPhylogeneticXTree_def`, `SimpleGraph.XTreeIso`, `SimpleGraph.XTreeIso.refl`, `SimpleGraph.XTreeIso.symm`, `SimpleGraph.XTreeIso.trans`
- `SimpleGraph.internalVertices`, `SimpleGraph.internalTree`, `SimpleGraph.internalEdgeSet`, `SimpleGraph.internalEdgeSetEquivInternalTreeEdgeSet`, `SimpleGraph.IsPhylogeneticXTree.exists_leaf_mem_splitSide`, `SimpleGraph.IsPhylogeneticXTree.nonempty_internalVertices`, `SimpleGraph.IsPhylogeneticXTree.isTree_internalTree`, `SimpleGraph.IsBinaryPhylogeneticXTree.ncard_internalVertices_add_two`, `SimpleGraph.IsBinaryPhylogeneticXTree.ncard_internalEdgeSet_add_three`, `SimpleGraph.IsBinaryPhylogeneticXTree.ncard_edgeSet_internalTree_add_three`
- `SimpleGraph.IsConvexCharacter`, `SimpleGraph.isConvexCharacter_def`, `SimpleGraph.isConvexCharacter_iff_exists_connected_extension`, `SimpleGraph.edgeCutCharacter`, `SimpleGraph.isConvexCharacter_edgeCutCharacter`, `SimpleGraph.card_parts_edgeCutCharacter_le`, `SimpleGraph.DefinesByCharacters`, `SimpleGraph.XTreeIso.definesByCharacters_iff`
- `SimpleGraph.clawLeaf`, `SimpleGraph.isBinaryPhylogeneticXTree_clawGraph_three`, `SimpleGraph.isPhylogeneticXTree_clawGraph_four`, `SimpleGraph.not_isBinaryPhylogeneticXTree_clawGraph_four`

**Literature-linked results**

- *theorem, close match* — Establishes degree and internal-edge count formulas for unrooted phylogenetic X-trees, equivalence-relation properties of tree isomorphisms, convexity of edge-cut characters, and small claw verifications. (60 declarations; Steel 1992; Dress, Hendy, Huber & Moulton 1997; Dress, Huber & Moulton 1997)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Steel 1992](https://doi.org/10.1007/bf02618470), *The complexity of reconstructing trees from qualitative characters and subtrees*; [Dress, Hendy, Huber & Moulton 1997](https://doi.org/10.1007/bf02558484), *On the number of vertices and edges of the Buneman graph*; [Grünewald, Steel & Swenson 2007](https://doi.org/10.1016/j.mbs.2006.11.005), *Closure operations in phylogenetics*; [Dress, Huber & Moulton 1997](https://doi.org/10.1007/bf02558485), *Some variations on a theme by Buneman*


### Linked Edge-Quartet Certificates and the Huber–Moulton–Steel Theorem

`PaperLib.Combinatorics.UnrootedPhylogeny.LinkedQuartet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/UnrootedPhylogeny/LinkedQuartet.lean) · 14 public theorems · 7 definitions · 1,468 lines

This module formalizes linked edge-quartet certificates and the Huber–Moulton–Steel definitiveness theorem for finite binary unrooted phylogenetic `X`-trees over `SimpleGraph`:

1. **Adjacent edges (`SimpleGraph.AreAdjacentEdges`)**: distinct edges sharing a common vertex.
2. **Linked edge-quartet certificates (`SimpleGraph.IsLinkedQuartetCertificate`)**: collections `{q_e : e ∈ E⁰(T)}` where each `q_e` distinguishes `e` and adjacent internal edges `e, f` share `3` labels and exclusively distinguish `e` and `f` respectively (`q_e` does not distinguish `f`, and `q_f` does not distinguish `e`).
3. **Linked-system definitiveness (`SimpleGraph.IsLinkedQuartetCertificate.definesByQuartets`)**: every finite binary phylogenetic `X`-tree is defined among *all* finite phylogenetic `X`-trees by the range of any linked edge-quartet certificate (`thm:linked-definitive` repaired with the exclusivity condition), proved by induction on subtree size via semidyadic inference and `SimpleGraph.IsBinaryPhylogeneticXTree.nonempty_xTreeIso_of_forall_displaysQuartet`.
4. **Concrete 5-leaf witnesses**: a finite binary phylogenetic `Fin 5`-tree (`SimpleGraph.fiveLeafTree`) equipped with both a positive linked edge-quartet certificate witness and a negative non-exclusive witness showing why exclusivity (`not_distinguishes_adj`) is essential.

**Main declarations**

- `SimpleGraph.AreAdjacentEdges`, `SimpleGraph.areAdjacentEdges_def`, `SimpleGraph.areAdjacentEdges_iff`, `SimpleGraph.AreAdjacentEdges.symm`
- `SimpleGraph.IsLinkedQuartetCertificate`, `SimpleGraph.isLinkedQuartetCertificate_def`, `SimpleGraph.IsLinkedQuartetCertificate.displaysQuartet_of_displaysQuartet`, `SimpleGraph.IsLinkedQuartetCertificate.definesByQuartets`, `SimpleGraph.IsLinkedQuartetCertificate.nonempty_xTreeIso`
- `SimpleGraph.fiveLeafTree`, `SimpleGraph.fiveLeafEmb`, `SimpleGraph.isBinaryPhylogeneticXTree_fiveLeafTree`, `SimpleGraph.fiveLeafGoodCert`, `SimpleGraph.isLinkedQuartetCertificate_fiveLeafGoodCert`, `SimpleGraph.fiveLeafBadCert`, `SimpleGraph.not_isLinkedQuartetCertificate_fiveLeafBadCert`, `SimpleGraph.not_definesByQuartets_range_fiveLeafBadCert`

**Literature-linked results**

- *theorem, close match* — Proves the linked-quartet definitiveness criterion for unrooted binary phylogenetic X-trees together with concrete five-leaf valid and invalid certificate separations. (14 declarations; Steel 1992; Dress, Hendy, Huber & Moulton 1997; Steel & Sanderson 2010)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Steel 1992](https://doi.org/10.1007/bf02618470), *The complexity of reconstructing trees from qualitative characters and subtrees*; [Dress, Hendy, Huber & Moulton 1997](https://doi.org/10.1007/bf02558484), *On the number of vertices and edges of the Buneman graph*; [Steel & Sanderson 2010](https://doi.org/10.1016/j.aml.2009.08.009), *Characterizing phylogenetically decisive taxon coverage*


### Unrooted Quartets, Quartet Display, and Distinguished Internal Edges

`PaperLib.Combinatorics.UnrootedPhylogeny.Quartet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/UnrootedPhylogeny/Quartet.lean) · 23 public theorems · 6 definitions · 716 lines

This module develops unrooted quartets (`SimpleGraph.Quartet`), quartet display on phylogenetic `X`-trees (`SimpleGraph.DisplaysQuartet`), and quartet-edge separation (`SimpleGraph.DistinguishesEdge`) on top of `PaperLib.Combinatorics.UnrootedPhylogeny.Defs`:

1. **Quartets (`SimpleGraph.Quartet`)**: 4-taxon splits `ab | cd` represented as unordered pairs of disjoint non-diagonal pairs in `Sym2 (Sym2 X)`, with `Quartet.ofFour`, symmetry identities (`ofFour_swap_left`, `ofFour_swap_right`, `ofFour_symm`), and the 4-element taxon finset `Quartet.labels`.
2. **Quartet display (`SimpleGraph.DisplaysQuartet`)**: disjointness of subtree hulls of opposite quartet pairs, `XTreeIso` invariance, equivalence with edge-disjoint leaf paths in binary phylogenetic `X`-trees (`displaysQuartet_iff_edgeDisjoint_of_isBinary`), and display from separating convex characters (`displaysQuartet_of_isConvexCharacter`).
3. **Distinguished internal edges (`SimpleGraph.DistinguishesEdge`)**: edges whose deletion preserves same-side reachability and separates opposite sides of a quartet, implying quartet display (`DistinguishesEdge.displaysQuartet`), internal-edge membership (`DistinguishesEdge.mem_internalEdgeSet`), and quartet display via `edgeCutCharacter` (`displaysQuartet_of_isConvexCharacter_edgeCutCharacter`).
4. **Concrete quartet witnesses**: `quartetTree` as a binary phylogenetic `Fin 4`-tree displaying `01 | 23` and not displaying `02 | 13`.

**Main declarations**

- `SimpleGraph.Quartet`, `SimpleGraph.Quartet.ofFour`, `SimpleGraph.Quartet.toSym2_ofFour`, `SimpleGraph.Quartet.ofFour_swap_left`, `SimpleGraph.Quartet.ofFour_swap_right`, `SimpleGraph.Quartet.ofFour_symm`, `SimpleGraph.Quartet.exists_ofFour`, `SimpleGraph.Quartet.labels`, `SimpleGraph.Quartet.mem_labels_iff`, `SimpleGraph.Quartet.labels_ofFour`, `SimpleGraph.Quartet.card_labels`
- `SimpleGraph.DisplaysQuartet`, `SimpleGraph.displaysQuartet_def`, `SimpleGraph.XTreeIso.displaysQuartet_iff`, `SimpleGraph.displaysQuartet_iff_edgeDisjoint_of_isBinary`, `SimpleGraph.displaysQuartet_of_isConvexCharacter`
- `SimpleGraph.DistinguishesEdge`, `SimpleGraph.distinguishesEdge_def`, `SimpleGraph.XTreeIso.distinguishesEdge_iff`, `SimpleGraph.DistinguishesEdge.displaysQuartet`, `SimpleGraph.DistinguishesEdge.mem_internalEdgeSet`, `SimpleGraph.part_edgeCutCharacter_of_distinguishesEdge`, `SimpleGraph.displaysQuartet_of_isConvexCharacter_edgeCutCharacter`
- `SimpleGraph.quartetLeaf`, `SimpleGraph.isBinaryPhylogeneticXTree_quartetTree`, `SimpleGraph.displaysQuartet_quartetTree`, `SimpleGraph.not_displaysQuartet_quartetTree`

**Literature-linked results**

- *theorem, close match* — Establishes quartet symmetry properties, path-disjointness characterizations of quartet display, convex character agreement, and quartet-tree realizations. (23 declarations; Steel 1992; Dress, Hendy, Huber & Moulton 1997; Dress, Huber & Moulton 1997)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Bollobás 1998](https://doi.org/10.1007/978-1-4612-0619-4), *Modern Graph Theory*; [Steel 1992](https://doi.org/10.1007/bf02618470), *The complexity of reconstructing trees from qualitative characters and subtrees*; [Dress, Hendy, Huber & Moulton 1997](https://doi.org/10.1007/bf02558484), *On the number of vertices and edges of the Buneman graph*; [Dress, Huber & Moulton 1997](https://doi.org/10.1007/bf02558485), *Some variations on a theme by Buneman*


### Quartet Definitiveness for Binary Phylogenetic X-Trees

`PaperLib.Combinatorics.UnrootedPhylogeny.QuartetDefinitiveness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/UnrootedPhylogeny/QuartetDefinitiveness.lean) · 4 public theorems · 1 definitions · 1,202 lines

This module proves quartet definitiveness for finite binary unrooted phylogenetic `X`-trees on top of `PaperLib.Combinatorics.UnrootedPhylogeny.QuartetSplits`:

1. **Small-leaf and cherry-pruning structure**: uniqueness for `|X| ≤ 3`, existence of a binary cherry for `|X| ≥ 4`, transfer of cherries to any phylogenetic `X`-tree displaying the same quartets, and induced cherry pruning on `S = V \ {leaf a, leaf b}`.
2. **Quartet definitiveness**: every finite binary phylogenetic `X`-tree `(T, leaf)` is uniquely determined up to `XTreeIso` among *all* finite phylogenetic `X`-trees by the set of quartets it displays (`SimpleGraph.IsBinaryPhylogeneticXTree.nonempty_xTreeIso_of_forall_displaysQuartet` and `SimpleGraph.IsBinaryPhylogeneticXTree.definesByAllQuartets`).
3. **Concrete quartet witnesses**: `{01 | 23}` defines `quartetTree` (`SimpleGraph.definesByQuartets_quartetTree`), whereas `∅` does not (`SimpleGraph.not_definesByQuartets_empty_quartetTree`).

**Main declarations**

- `SimpleGraph.IsBinaryPhylogeneticXTree.nonempty_xTreeIso_of_forall_displaysQuartet`
- `SimpleGraph.IsBinaryPhylogeneticXTree.definesByAllQuartets`
- `SimpleGraph.definesByQuartets_quartetTree`, `SimpleGraph.not_definesByQuartets_empty_quartetTree`

**Literature-linked results**

- *theorem, close match* — Proves quartet definitiveness showing that a binary unrooted phylogenetic X-tree is uniquely determined up to X-tree isomorphism by the full set of quartets it displays. (4 declarations; Steel 1992; Dress, Hendy, Huber & Moulton 1997; Steel & Sanderson 2010)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Harary & Palmer 1973](https://doi.org/10.1016/c2013-0-10826-4), *Graphical Enumeration*; [Steel 1992](https://doi.org/10.1007/bf02618470), *The complexity of reconstructing trees from qualitative characters and subtrees*; [Dress, Hendy, Huber & Moulton 1997](https://doi.org/10.1007/bf02558484), *On the number of vertices and edges of the Buneman graph*; [Steel & Sanderson 2010](https://doi.org/10.1016/j.aml.2009.08.009), *Characterizing phylogenetically decisive taxon coverage*


### Quartet Definability, Semidyadic Inference, and Edge-Split Characterization

`PaperLib.Combinatorics.UnrootedPhylogeny.QuartetSplits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/UnrootedPhylogeny/QuartetSplits.lean) · 13 public theorems · 1 definitions · 538 lines

This module develops foundational quartet inference and edge-split APIs for finite unrooted phylogenetic `X`-trees on top of `PaperLib.Combinatorics.UnrootedPhylogeny.SempleSteel`:

1. **Universe-polymorphic definability transfers and `DefinesByQuartets`**: elimination lemmas `SimpleGraph.DefinesByCharacters.nonempty_xTreeIso` and `SimpleGraph.DefinesByBinaryCharacters.nonempty_xTreeIso`, together with quartet definability `SimpleGraph.DefinesByQuartets` and its `XTreeIso` invariance.
2. **Path subgraphs, fixed-anchor transitivity, and semidyadic inference**: path-subgraph disjointness characterization (`SimpleGraph.displaysQuartet_ofFour_iff_disjoint_pathSubgraph`), fixed-anchor quartet transitivity (`SimpleGraph.DisplaysQuartet.trans_ofFour`), and the five-taxon semidyadic inference rule (`SimpleGraph.DisplaysQuartet.semidyadic_ofFour`).
3. **Edge-split characterization of `DistinguishesEdge`**: single-edge deletion reachability (`SimpleGraph.IsTree.reachable_deleteEdges_singleton_iff_mem_splitSide`), split-side characterization of `DistinguishesEdge` (`SimpleGraph.IsTree.distinguishesEdge_ofFour_iff_mem_splitSide`), degree-3 branch partitioning (`SimpleGraph.IsTree.splitSide_three_partition`), and existence of an internal edge distinguished by any displayed quartet (`SimpleGraph.exists_distinguishesEdge_of_displaysQuartet`).

**Main declarations**

- `SimpleGraph.DefinesByCharacters.nonempty_xTreeIso`, `SimpleGraph.DefinesByBinaryCharacters.nonempty_xTreeIso`
- `SimpleGraph.DefinesByQuartets`, `SimpleGraph.definesByQuartets_def`, `SimpleGraph.XTreeIso.definesByQuartets_iff`, `SimpleGraph.DefinesByQuartets.nonempty_xTreeIso`
- `SimpleGraph.displaysQuartet_ofFour_iff_disjoint_pathSubgraph`, `SimpleGraph.DisplaysQuartet.trans_ofFour`, `SimpleGraph.DisplaysQuartet.semidyadic_ofFour`
- `SimpleGraph.IsTree.reachable_deleteEdges_singleton_iff_mem_splitSide`, `SimpleGraph.IsTree.distinguishesEdge_ofFour_of_mem_splitSide`, `SimpleGraph.IsTree.distinguishesEdge_ofFour_iff_mem_splitSide`, `SimpleGraph.IsTree.splitSide_three_partition`, `SimpleGraph.exists_distinguishesEdge_of_displaysQuartet`

**Literature-linked results**

- *theorem, close match* — Proves equivalence between character definability, binary-character definability, semidyadic inference closure, and internal edge-split separation in phylogenetic trees. (13 declarations; Steel 1992; Dress, Huber & Moulton 1997; Grünewald, Steel & Swenson 2007)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Bondy & Murty 2007](https://doi.org/10.1007/978-1-84628-970-5), *Graph Theory*; [Steel 1992](https://doi.org/10.1007/bf02618470), *The complexity of reconstructing trees from qualitative characters and subtrees*; [Dress, Huber & Moulton 1997](https://doi.org/10.1007/bf02558485), *Some variations on a theme by Buneman*; [Grünewald, Steel & Swenson 2007](https://doi.org/10.1016/j.mbs.2006.11.005), *Closure operations in phylogenetics*


### The Semple–Steel Lower Bound via Nearest-Neighbor Interchange

`PaperLib.Combinatorics.UnrootedPhylogeny.SempleSteel` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/UnrootedPhylogeny/SempleSteel.lean) · 36 public theorems · 6 definitions · 1,374 lines

This module establishes the Semple–Steel lower bound on the number of convex characters needed to define a binary unrooted phylogenetic `X`-tree:

1. **Binary-only character definability (`SimpleGraph.DefinesByBinaryCharacters`)**: uniqueness up to `XTreeIso` across finite binary phylogenetic `X`-trees, `XTreeIso` invariance, and implication from full phylogenetic character definability (`DefinesByCharacters.definesByBinaryCharacters`).
2. **Nearest-neighbor interchange (`SimpleGraph.nniSwap`)**: edge swap across an internal edge `s(u, v)` replacing `s(u, a₂), s(v, b₁)` by `s(v, a₂), s(u, b₁)`, preserving tree structure (`isTree_nniSwap`) and binary phylogenetic `X`-tree structure (`isBinaryPhylogeneticXTree_nniSwap`), breaking `XTreeIso` equivalence via incompatible quartet display (`not_nonempty_xTreeIso_nniSwap`), and preserving convexity of any `T`-convex character that does not separate `u` and `v` (`isConvexCharacter_nniSwap_of_not_separated`).
3. **Separated-edge quotient forest and Semple–Steel lower bound**: the acyclic quotient graph `SimpleGraph.characterQuotientGraph` on `χ.parts` bounding `SimpleGraph.separatedInternalEdges` by `χ.parts.card - 1`, summed over a defining collection `C` (`SimpleGraph.semple_steel_lower_bound_sum`), yielding `SimpleGraph.semple_steel_lower_bound` and its multiplicative and integer-division variants for both binary-only and general character definability.
4. **Concrete witnesses on `quartetTree`**: tightness at `n = 4, r = 2` via the single 2-state character `{{0, 1}, {2, 3}}`, and refutation of definability by `∅`.

**Main declarations**

- `SimpleGraph.DefinesByBinaryCharacters`, `SimpleGraph.definesByBinaryCharacters_def`, `SimpleGraph.XTreeIso.definesByBinaryCharacters_iff`, `SimpleGraph.DefinesByCharacters.definesByBinaryCharacters`
- `SimpleGraph.nniSwap`, `SimpleGraph.nniSwap_def`, `SimpleGraph.nniSwap_adj`, `SimpleGraph.isTree_nniSwap`, `SimpleGraph.isBinaryPhylogeneticXTree_nniSwap`, `SimpleGraph.not_nonempty_xTreeIso_nniSwap`, `SimpleGraph.isConvexCharacter_nniSwap_of_not_separated`
- `SimpleGraph.separatedInternalEdges`, `SimpleGraph.separatedInternalEdges_def`, `SimpleGraph.mem_separatedInternalEdges_iff`, `SimpleGraph.characterQuotientGraph`, `SimpleGraph.characterQuotientGraph_def`, `SimpleGraph.characterQuotientGraph_adj`, `SimpleGraph.isAcyclic_characterQuotientGraph`, `SimpleGraph.ncard_separatedInternalEdges_le`, `SimpleGraph.exists_mem_separatedInternalEdges_of_definesByBinaryCharacters`, `SimpleGraph.semple_steel_lower_bound_sum`, `SimpleGraph.semple_steel_lower_bound_sum_of_definesByCharacters`, `SimpleGraph.semple_steel_lower_bound_mul`, `SimpleGraph.semple_steel_lower_bound_mul_of_definesByCharacters`, `SimpleGraph.semple_steel_lower_bound_div`, `SimpleGraph.semple_steel_lower_bound_div_of_definesByCharacters`, `SimpleGraph.semple_steel_lower_bound`, `SimpleGraph.semple_steel_lower_bound_of_definesByCharacters`
- `SimpleGraph.quartetWitnessCharacter`, `SimpleGraph.definesByCharacters_quartetTree`, `SimpleGraph.definesByBinaryCharacters_quartetTree`, `SimpleGraph.quartetTree_semple_steel_tightness`, `SimpleGraph.not_definesByBinaryCharacters_empty_of_four_le`, `SimpleGraph.not_definesByCharacters_empty_of_four_le`, `SimpleGraph.not_definesByBinaryCharacters_empty_quartetTree`

**Literature-linked results**

- *theorem, close match* — Proves Semple-Steel type lower bounds via nearest-neighbor interchange distances, establishes quotient-graph bounds on separated internal edges, and verifies tightness on four-leaf quartet trees. (36 declarations; Day 1983; Křivánek 1986; Steel 1992)

**Sources**: [Dress, Huber, Koolen et al. 2011](https://doi.org/10.1017/cbo9781139019767), *Basic Phylogenetic Combinatorics*; [Diestel 2017](https://doi.org/10.1007/978-3-662-53622-3), *Graph Theory*; [Day 1983](https://doi.org/10.1016/0022-5193(83)90341-7), *Properties of the nearest neighbor interchange metric for trees of small size*; [Křivánek 1986](https://doi.org/10.1007/bf01896811), *Computing the nearest neighbor interchange metric for unlabeled binary trees is NP-complete*; [Steel 1992](https://doi.org/10.1007/bf02618470), *The complexity of reconstructing trees from qualitative characters and subtrees*


