# Recursive Tree

Area `PaperLib.Combinatorics.RecursiveTree` of DeepMind's PaperLib: 19 modules, 1,059 public theorems, 181 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinaryTubing` | 21 | Binary Tubings of Plane Rooted Trees and Laminar Cardinality Characterization |
| `BinaryTubingGrafting` | 46 | Relabeling Transport and Recursive Grafting Decomposition of Binary Tubings |
| `Decomposition` | 74 | Subtree Lookup, Root-Child Splitting, and Uniform PORT Probability |
| `DeweyAddress` | 43 | Dewey Addresses, Multiset Labels, and Subtree Lookup on Ordered Trees |
| `Grafting` | 74 | Subtree Contour Grafting, Pre-Order Indexing, and Plane Rooted Tree Enumeration |
| `InducedSubtree` | 33 | Tubes, Canonical Tube Roots, and Induced Ordered Subtrees |
| `LeafHeight` | 61 | Leaf Counts, Height, Root-to-Leaf Paths, and LIFO Traversal of Ordered Trees |
| `LeafRank` | 79 | Leaf-Distance Rank, Path-Type Subtrees, and Unique Path PORTs |
| `LeafTubing` | 36 | Leaf Tubings, Increasing Labelings, and Bijection with Plane Oriented Recursive Trees |
| `LevelStructure` | 87 | Label Functoriality, Maximum Out-Degree, Level Slices, and Level-Regular Ordered Trees |
| `OrderedForest` | 99 | Ordered Rooted Forests, Child-Sorted Contractions, and Augmented Nearly Increasing Trees |
| `OrderedTree` | 77 | Polymorphic Rooted Ordered Trees, Depth-First Contour Insertion, and Heap Ordering |
| `PlaneBinaryTubing` | 42 | Unlabeled Plane Binary Tubings, Grafting Equivalence, Quadratic Recurrence, and ODE |
| `PlaneTreeEnumeration` | 88 | Unlabeled Plane Tree Rotation, Marked Internal Vertices, and Full Binary Spine Segments |
| `Port` | 38 | Plane Oriented Recursive Trees and Hwang's Bijection with Trapezoidal Words |
| `RootFiber` | 27 | Edge–Bipartition Bijection, Upper/Lower Tubes, and Nested Root Fibers |
| `RootedSubtree` | 41 | Catalan Enumeration of Planar Trees, Rooted Subtrees, and Antichains |
| `TrapezoidalWord` | 37 | Trapezoidal Words and Double-Factorial Enumeration |
| `Weighted` | 56 | Weighted Ordered Trees, Multiplicative Vertex Products, and List-Indexed Finset Products |

### Binary Tubings of Plane Rooted Trees and Laminar Cardinality Characterization

`PaperLib.Combinatorics.RecursiveTree.BinaryTubing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/BinaryTubing.lean) · 21 public theorems · 7 definitions · 922 lines

Builds on `PaperLib.Combinatorics.RecursiveTree.InducedSubtree` (`OrderedTree.IsTube`, `OrderedTree.tubeRoot`, `OrderedTree.inducedSubtree`) to formalize laminar subset families (`OrderedTree.IsLaminar`) and binary tubings (`OrderedTree.IsBinaryTubing`, `OrderedTree.BinaryTubing`, `OrderedTree.planeBinaryTubings`).

**Main declarations**

- `OrderedTree.IsLaminar`, `OrderedTree.IsBinaryTubing`, `OrderedTree.BinaryTubing`, `OrderedTree.planeBinaryTubings`: laminar families and bundled finite binary tubings.
- `OrderedTree.bipartition_unique`, `OrderedTree.singleton_mem_of_isBinaryTubing`, `OrderedTree.restrictTubing`, `OrderedTree.restrict_isBinaryTubing`: uniqueness of bipartitions, singleton tubes, and restriction to induced subtrees.
- `OrderedTree.card_laminar_le`, `OrderedTree.card_eq_of_isBinaryTubing`, `OrderedTree.isBinaryTubing_iff_laminar_card`, `OrderedTree.isBinaryTubing_iff_maximal_laminar`, `OrderedTree.corollaThree`, `OrderedTree.corollaAllTubes`, `OrderedTree.corollaWitness_not_isLaminar`: laminar cardinality bound, maximal laminar characterization, and 3-vertex corolla counterexample.

**Literature-linked results**

- *theorem, close match* — Proves laminar subset closure, unique binary bipartition properties of non-singleton tubes, and cardinality formulas on small corollas. (21 declarations; Carr & Devadoss 2005; Postnikov 2009)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Carr & Devadoss 2005](https://doi.org/10.1016/j.topol.2005.08.010), *Coxeter complexes and graph-associahedra*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*


### Relabeling Transport and Recursive Grafting Decomposition of Binary Tubings

`PaperLib.Combinatorics.RecursiveTree.BinaryTubingGrafting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/BinaryTubingGrafting.lean) · 46 public theorems · 4 definitions · 1,282 lines

Extends `PaperLib.Combinatorics.RecursiveTree.RootFiber` with:

1. **Pre-order relabeling and map transport**: given trees `t` and `s` of the same unlabeled shape with `t.IsDistinctLabels`, constructs the canonical pre-order label bijection `OrderedTree.preOrderRelabel t s`, characterizes `t.map f = s` via pre-order label lists, and establishes transport along injective-on-vertices maps for `directedEdges`, `edgeFinset`, `vertexFinset`, `inducedEdgeFinset`, `IsTube`, `IsDistinctLabels`, `OrderedTree.mapTubing`, `IsLaminar`, `IsBinaryTubing`, `tubeRoot`, `rootFiber`, `rootMultiplicity`, `upperPart`, `lowerPart`, and `upperTubes`.
2. **Grafting decomposition of binary tubings (`OrderedTree.graftTubing`)**: grafting two disjoint distinct-label binary-tubed trees `(t₁, τ₁)` and `(t₂, τ₂)` at a contour slot `pos` of `t₂` yields a binary tubing of `t₂.graftAtSlot pos t₁` with upper part `t₂.vertexFinset` and lower part `t₁.vertexFinset`; conversely, every binary tubing on at least `2` vertices decomposes uniquely via `OrderedTree.extractSubtree` at `t.tubeRoot (t.lowerPart τ t.vertexFinset)`. Also establishes exact grafting formulas for `rootFiber`, `rootMultiplicity`, `upperPart`, `lowerPart`, and `upperTubes`.

**Main declarations**

- `OrderedTree.eqOn_of_map_eq_map`, `OrderedTree.preOrderRelabel`, `OrderedTree.preOrderRelabel_def`, `OrderedTree.map_eq_iff_preOrderLabels_map_eq`, `OrderedTree.map_preOrderRelabel`, `OrderedTree.injOn_vertexFinset_of_map_eq`, `OrderedTree.isDistinctLabels_map_of_injOn`, `OrderedTree.directedEdges_map`, `OrderedTree.edgeFinset_map`, `OrderedTree.vertexFinset_map`, `OrderedTree.inducedEdgeFinset_map_image`, `OrderedTree.isTube_map_image_iff`, `OrderedTree.mapTubing`, `OrderedTree.isLaminar_mapTubing`, `OrderedTree.isBinaryTubing_mapTubing`, `OrderedTree.indexPreOrder_map_add`, `OrderedTree.tubeRoot_map_image`, `OrderedTree.rootFiber_map_image`, `OrderedTree.rootMultiplicity_map_image`, `OrderedTree.upperPart_map_image`, `OrderedTree.lowerPart_map_image`, `OrderedTree.upperTubes_map_image`.
- `OrderedTree.graftTubing`, `OrderedTree.isDistinctLabels_graftAtSlot_of_disjoint`, `OrderedTree.isBinaryTubing_graftAtSlot`, `OrderedTree.exists_extractSubtree_lowerPart_root`, `OrderedTree.of_extractSubtree_lowerPart_root`, `OrderedTree.extractSubtree_eq_of_graftAtSlot_graftTubing`, `OrderedTree.graftAtSlot_binaryTubing_unique`, `OrderedTree.rootMultiplicity_graftTubing_of_mem_left`, `OrderedTree.rootMultiplicity_graftTubing_of_mem_right_ne_label`, `OrderedTree.rootMultiplicity_graftTubing_label`, `OrderedTree.upperPart_graftTubing_of_mem_left`, `OrderedTree.lowerPart_graftTubing_of_mem_left`, `OrderedTree.upperPart_graftTubing_of_mem_right`, `OrderedTree.lowerPart_graftTubing_of_mem_right`, `OrderedTree.upperTubes_graftTubing`.

**Literature-linked results**

- *theorem, close match* — Proves injectivity and edge preservation under pre-order relabeling together with binary-tubing closure and inverse splitting under contour subtree grafting. (46 declarations; Carr & Devadoss 2005; Postnikov 2009; Bergeron, Flajolet & Salvy 1992)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Carr & Devadoss 2005](https://doi.org/10.1016/j.topol.2005.08.010), *Coxeter complexes and graph-associahedra*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*


### Subtree Lookup, Root-Child Splitting, and Uniform PORT Probability

`PaperLib.Combinatorics.RecursiveTree.Decomposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/Decomposition.lean) · 74 public theorems · 10 definitions · 1,434 lines

Flags: 3 formalization caveats

Extends `OrderedTree`, `PlaneOrientedRecursiveTree`, and `Nat` with label-based subtree lookup, vertex rank, path-type checking, the root-child splitting bijection for PORTs, the uniform PORT probability distribution, and odd double-factorial / central-binomial arithmetic.

**Main declarations**

- `OrderedTree.subtreeAt?`, `OrderedTree.subtreeAt?_def`, `OrderedTree.subtreeAt?_label`, `OrderedTree.isSome_subtreeAt?_iff_mem_preOrderLabels`, `OrderedTree.subtreeAt?_eq_some_iff_of_isDistinctLabels`, `OrderedTree.subtreeAt?_map_of_injOn`, `OrderedTree.subtreeAt?_map_of_injective`
- `OrderedTree.rankAt`, `OrderedTree.rankAt_def`, `OrderedTree.rankAt_label`, `OrderedTree.rankAt_of_mem_subtrees`, `OrderedTree.rankAt_map_of_injective`, `OrderedTree.isPathTypeAt`, `OrderedTree.isPathTypeAt_def`, `OrderedTree.isPathTypeAt_label`, `OrderedTree.isPathTypeAt_eq_true_iff_of_isDistinctLabels`, `OrderedTree.isPathTypeAt_map_of_injective`
- `PlaneOrientedRecursiveTree.card_filter_rankAt_eq`, `PlaneOrientedRecursiveTree.card_filter_le_rankAt`, `PlaneOrientedRecursiveTree.card_filter_isPathTypeAt_rankAt_eq`
- `PlaneOrientedRecursiveTree.RootSplit`, `PlaneOrientedRecursiveTree.rootSplitEquiv`, `PlaneOrientedRecursiveTree.rank_rootSplitEquiv_zero`, `PlaneOrientedRecursiveTree.rank_rootSplitEquiv_of_pos`, `PlaneOrientedRecursiveTree.isPathType_iff_rootSplitEquiv`, `PlaneOrientedRecursiveTree.rankAt_rootSplitEquiv`, `PlaneOrientedRecursiveTree.isPathTypeAt_rootSplitEquiv`, `PlaneOrientedRecursiveTree.card_planeOrientedRecursiveTree_succ_eq_sum_posCompositions`
- `PlaneOrientedRecursiveTree.uniformPMF`, `PlaneOrientedRecursiveTree.uniformPMF_apply`, `PlaneOrientedRecursiveTree.uniformPMF_toMeasure_apply`, `PlaneOrientedRecursiveTree.uniformPMF_toMeasure_finset`
- `Nat.doubleFactorial_two_mul_add_one_mul`, `Nat.doubleFactorial_two_mul_sub_one_mul`, `Nat.doubleFactorial_two_mul_add_one_eq_mul`, `Nat.doubleFactorial_two_mul_sub_one_mul_two_pow`, `Nat.cast_doubleFactorial_two_mul_sub_one_eq_centralBinom`
- `PlaneOrientedRecursiveTree.exists_rootSplit_witness`, `PlaneOrientedRecursiveTree.exists_uniformPMF_witness`, `OrderedTree.exists_rankAt_isPathTypeAt_witness`

**Literature-linked results**

- *theorem, close match* — Establishes bijectivity of the root-splitting decomposition for plane-oriented recursive trees together with double-factorial enumeration and uniform root-degree laws. (67 declarations; Mahmoud 1992; Bergeron, Flajolet & Salvy 1992; Szymański 1987)

**Sources**: [Drmota 2009](https://doi.org/10.1007/978-3-211-75357-6), *Random Trees*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Mahmoud 1992](https://doi.org/10.1016/0377-0427(92)90252-s), *Distances in random plane-oriented recursive trees*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Szymański 1987](https://doi.org/10.1016/s0304-0208(08)73062-7), *On a Nonuniform Random Recursive Tree*


### Dewey Addresses, Multiset Labels, and Subtree Lookup on Ordered Trees

`PaperLib.Combinatorics.RecursiveTree.DeweyAddress` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/DeweyAddress.lean) · 43 public theorems · 6 definitions · 615 lines

Flags: 2 formalization caveats

This module develops under standard Lean axioms root relabeling (`OrderedTree.relabelRoot`), vertex-label multisets (`OrderedTree.labels`), pre-order Dewey address lists (`OrderedTree.positions`), partial and totalized address-indexed subtree lookup (`OrderedTree.subtreeAtPos?`, `OrderedTree.subtreeAtPos`), and address-indexed vertex labels (`OrderedTree.labelAtPos`) on `OrderedTree α`.

**Main declarations**

- `OrderedTree.relabelRoot`, `OrderedTree.relabelRoot_def`, `OrderedTree.relabelRoot_node`, `OrderedTree.label_relabelRoot`, `OrderedTree.children_relabelRoot`, `OrderedTree.relabelRoot_relabelRoot`, `OrderedTree.relabelRoot_label`, `OrderedTree.nodeCount_relabelRoot`: root relabeling and its structural invariants.
- `OrderedTree.labels`, `OrderedTree.labels_node`, `OrderedTree.labels_node_listSum`, `OrderedTree.labels_leaf`, `OrderedTree.label_mem_labels`, `OrderedTree.labels_relabelRoot`, `OrderedTree.erase_label_labels_node`, `OrderedTree.erase_labels_relabelRoot`, `OrderedTree.card_labels`: vertex-label multisets, root-erasure identities, and cardinality equality with `OrderedTree.nodeCount`.
- `OrderedTree.positions`, `OrderedTree.positions_node`, `OrderedTree.positions_leaf`, `OrderedTree.positions_relabelRoot`, `OrderedTree.nil_mem_positions`, `OrderedTree.cons_mem_positions_iff`, `OrderedTree.positions_nodup`, `OrderedTree.length_positions`, `OrderedTree.dropLast_mem_positions`, `OrderedTree.mem_positions_of_prefix`: pre-order lists of 0-indexed Dewey addresses from the root `[]`, duplicate-freeness, length equality with `OrderedTree.nodeCount`, and prefix closure.
- `OrderedTree.subtreeAtPos?`, `OrderedTree.subtreeAtPos?_nil`, `OrderedTree.subtreeAtPos?_cons`, `OrderedTree.subtreeAtPos`, `OrderedTree.subtreeAtPos_nil`, `OrderedTree.subtreeAtPos_cons_of_lt`, `OrderedTree.subtreeAtPos_relabelRoot_of_mem_of_ne_nil`, `OrderedTree.mem_positions_iff_isSome_subtreeAtPos?`, `OrderedTree.subtreeAtPos_append`, `OrderedTree.mem_positions_append_iff`, `OrderedTree.subtreeAtPos_mem_children_dropLast`: partial and totalized subtree lookup at Dewey addresses and path-concatenation laws.
- `OrderedTree.labelAtPos`, `OrderedTree.labelAtPos_def`, `OrderedTree.labelAtPos_nil`, `OrderedTree.labelAtPos_cons_of_lt`, `OrderedTree.labelAtPos_append`, `OrderedTree.multiset_map_labelAtPos_positions`, `OrderedTree.count_labels_eq_length_filter_positions`, `OrderedTree.mem_labels_iff_exists_mem_positions`, `OrderedTree.labelAtPos_mem_erase_label_of_ne_nil`, `OrderedTree.filter_positions_children`: address-indexed vertex labels, multiset reconstruction from `positions`, and direct-child address filtering.
- `OrderedTree.exists_deweyAddress_witness`: concrete non-vacuity and separation witness on `OrderedTree ℕ`.

**Literature-linked results**

- *theorem, close match* — Proves prefix closure, cardinality equalities, and recursive address-lookup identities for Dewey positions in rooted ordered trees. (41 declarations; Bergeron, Flajolet & Salvy 1992; Klazar 1997)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Klazar 1997](https://doi.org/10.1006/eujc.1995.0095), *Twelve Countings with Rooted Plane Trees*


### Subtree Contour Grafting, Pre-Order Indexing, and Plane Rooted Tree Enumeration

`PaperLib.Combinatorics.RecursiveTree.Grafting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/Grafting.lean) · 74 public theorems · 6 definitions · 881 lines

Flags: 2 formalization caveats

Extends `OrderedTree α` (building on `LevelStructure.lean`'s functorial `OrderedTree.map`) with general subtree contour grafting and parent-slot lookup (`OrderedTree.graftAtSlot`, `OrderedTree.parentAtSlot`), inverse subtree extraction (`OrderedTree.extractSubtree`), canonical pre-order vertex indexing (`OrderedTree.indexFrom`, `OrderedTree.indexPreOrder`), Catalan enumeration of unlabeled plane rooted trees (`OrderedTree.planeTreesOfSize`), and ladders and corollas (`OrderedTree.IsLadder`, `OrderedTree.IsCorolla`, `OrderedTree.ladderTree`, `OrderedTree.corollaTree`).

**Main declarations**

- `OrderedTree.graftAtSlot`, `OrderedTree.graftInChildren`, `OrderedTree.graftAtSlot_leaf_eq_insertAtSlot`, `OrderedTree.nodeCount_graftAtSlot`, `OrderedTree.slotCount_graftAtSlot`, `OrderedTree.map_graftAtSlot`, `OrderedTree.preOrderLabels_graftAtSlot_perm`, `OrderedTree.vertexFinset_graftAtSlot`, `OrderedTree.isDistinctLabels_graftAtSlot_iff`, `OrderedTree.parentAtSlot`, `OrderedTree.parentAtSlot_mem_preOrderLabels`, `OrderedTree.directedEdges_graftAtSlot_perm`, `OrderedTree.edgeFinset_graftAtSlot`.
- `OrderedTree.extractSubtree`, `OrderedTree.extractSubtreeInChildren`, `OrderedTree.graftAtSlot_of_extractSubtree`, `OrderedTree.extractSubtree_graftAtSlot`, `OrderedTree.exists_extractSubtree_of_mem_directedEdges`.
- `OrderedTree.indexFrom`, `OrderedTree.indexPreOrder`, `OrderedTree.preOrderLabels_indexFrom`, `OrderedTree.isDistinctLabels_indexFrom`, `OrderedTree.vertexFinset_indexFrom`, `OrderedTree.map_unit_indexFrom`, `OrderedTree.indexPreOrder_injective`.
- `OrderedTree.planeTreesOfSize`, `OrderedTree.mem_planeTreesOfSize_iff`, `OrderedTree.card_planeTreesOfSize_succ`, `OrderedTree.IsLadder`, `OrderedTree.IsCorolla`, `OrderedTree.ladderTree`, `OrderedTree.corollaTree`, `OrderedTree.filter_isLadder_planeTreesOfSize`, `OrderedTree.filter_isCorolla_planeTreesOfSize`, `OrderedTree.ladderTree_two_ne_corollaTree_two`.

**Literature-linked results**

- *theorem, close match* — Establishes node-count, slot-count, vertex-set, and round-trip inversion theorems for contour grafting and depth-first subtree extraction on rooted ordered trees. (74 declarations; Bergeron, Flajolet & Salvy 1992; Szymański 1987; Mahmoud 1992)

**Sources**: [Drmota 2009](https://doi.org/10.1007/978-3-211-75357-6), *Random Trees*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Szymański 1987](https://doi.org/10.1016/s0304-0208(08)73062-7), *On a Nonuniform Random Recursive Tree*; [Mahmoud 1992](https://doi.org/10.1016/0377-0427(92)90252-s), *Distances in random plane-oriented recursive trees*


### Tubes, Canonical Tube Roots, and Induced Ordered Subtrees

`PaperLib.Combinatorics.RecursiveTree.InducedSubtree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/InducedSubtree.lean) · 33 public theorems · 5 definitions · 1,107 lines

Flags: 2 formalization caveats

Extends distinct-label rooted ordered trees `OrderedTree α` with induced directed-edge finsets (`OrderedTree.inducedEdgeFinset`), connected vertex subsets (`OrderedTree.IsTube`), canonical tube roots (`OrderedTree.tubeRoot`), and induced rooted ordered subtrees (`OrderedTree.inducedSubtree`).

**Main declarations**

- `OrderedTree.inducedEdgeFinset`, `OrderedTree.IsTube`, `OrderedTree.isTube_def`, `OrderedTree.instDecidableIsTube`: induced directed edges and connected vertex subsets (tubes).
- `OrderedTree.isTube_iff_exists_unique_root`, `OrderedTree.tubeRoot`, `OrderedTree.tubeRoot_def`, `OrderedTree.tubeRoot_mem`, `OrderedTree.tubeRoot_notMem_parent`, `OrderedTree.eq_tubeRoot_of_notMem_parent`, `OrderedTree.reflTransGen_tubeRoot`, `OrderedTree.parent_mem_of_isTube_of_ne_tubeRoot`: unique-root reachability characterization and canonical tube-root API.
- `OrderedTree.inducedSubtree`, `OrderedTree.isDistinctLabels_inducedSubtree`, `OrderedTree.vertexFinset_inducedSubtree`, `OrderedTree.edgeFinset_inducedSubtree`, `OrderedTree.label_inducedSubtree`, `OrderedTree.tubeRoot_inducedSubtree`, `OrderedTree.isTube_inducedSubtree_iff`: induced ordered subtree `T|_U` and subtube transfer.

**Literature-linked results**

- *theorem, close match* — Proves edge-cardinality characterizations of tubes, uniqueness of tube roots on distinct-label trees, and vertex and edge preservation for induced ordered subtrees. (33 declarations; Carr & Devadoss 2005; Postnikov 2009; Ruskey 1981)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Carr & Devadoss 2005](https://doi.org/10.1016/j.topol.2005.08.010), *Coxeter complexes and graph-associahedra*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Ruskey 1981](https://doi.org/10.1137/0210011), *Listing and Counting Subtrees of a Tree*


### Leaf Counts, Height, Root-to-Leaf Paths, and LIFO Traversal of Ordered Trees

`PaperLib.Combinatorics.RecursiveTree.LeafHeight` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/LeafHeight.lean) · 61 public theorems · 4 definitions · 769 lines

Flags: 1 formalization caveat

This module extends `OrderedTree α` with leaf and internal-vertex counts (`OrderedTree.numLeaves`, `OrderedTree.numNonleaves`), edge-length height (`OrderedTree.height`), leaf and internal-vertex label lists (`OrderedTree.leafLabels`, `OrderedTree.nonleafLabels`), root-to-leaf label paths (`OrderedTree.leafPaths`), sharp upper bounds on internal vertices in terms of leaves and height with extremal spider trees (`OrderedTree.chainTree`, `OrderedTree.spiderTree`), and a depth-first LIFO stack traversal (`OrderedTree.lifoTraverse`) whose step count equals the total vertex count.

**Main declarations**

- `OrderedTree.IsLeaf`, `OrderedTree.isLeaf_def`, `OrderedTree.isLeaf_node`, `OrderedTree.instDecidablePredIsLeaf`, `OrderedTree.isLeaf_iff_nodeCount_eq_one`: leaf predicate.
- `OrderedTree.numLeaves`, `OrderedTree.numNonleaves`, `OrderedTree.one_le_numLeaves`, `OrderedTree.numLeaves_pos`, `OrderedTree.numLeaves_le_nodeCount`, `OrderedTree.nodeCount_eq_numLeaves_add_numNonleaves`, `OrderedTree.numNonleaves_eq_zero_iff_isLeaf`, `OrderedTree.height`, `OrderedTree.heightList`, `OrderedTree.height_eq_zero_iff_isLeaf`, `OrderedTree.height_child_lt_of_mem`, `OrderedTree.height_le_numNonleaves`: counts and edge-length height.
- `OrderedTree.leafLabels`, `OrderedTree.length_leafLabels`, `OrderedTree.leafLabels_ne_nil`, `OrderedTree.mem_leafLabels_imp_mem_preOrderLabels`, `OrderedTree.nonleafLabels`, `OrderedTree.length_nonleafLabels`, `OrderedTree.preOrderLabels_perm_leafLabels_append_nonleafLabels`, `OrderedTree.leafPaths`, `OrderedTree.length_leafPaths`, `OrderedTree.mem_leafPaths_length_sub_one_le_height`, `OrderedTree.exists_mem_leafPaths_length_eq_height_add_one`: label partitions and paths.
- `OrderedTree.numNonleaves_le_numLeaves_mul_height`, `OrderedTree.numNonleaves_le_numLeaves_mul_height_sub_one_add_one`, `OrderedTree.chainTree`, `OrderedTree.spiderTree`, `OrderedTree.numLeaves_spiderTree`, `OrderedTree.height_spiderTree`, `OrderedTree.numNonleaves_spiderTree`: sharp internal-vertex bounds and extremal spider trees.
- `OrderedTree.lifoTraverse`, `OrderedTree.lifoTraverse_fst`, `OrderedTree.lifoTraverse_snd`, `OrderedTree.lifoTraverse_singleton`, `OrderedTree.lifoTraverse_singleton_snd_eq`, `OrderedTree.lifoTraverse_singleton_snd_le_add_one`, `OrderedTree.lifoTraverse_singleton_snd_le`: depth-first LIFO stack traversal and leaf-height step bounds.
- `OrderedTree.exists_isLeaf`, `OrderedTree.exists_not_isLeaf`, `OrderedTree.spiderTree_four_four_spec`, `OrderedTree.exists_numNonleaves_eq_bound`, `OrderedTree.exists_numNonleaves_lt_bound`: non-vacuity and sharpness/separation witnesses.

**Literature-linked results**

- *theorem, close match* — Establishes leaf-plus-nonleaf decompositions, height-versus-size extremal bounds attained by chains and spiders, root-to-leaf path bijections, and LIFO traversal equivalence with pre-order. (61 declarations; Bergeron, Flajolet & Salvy 1992; Mahmoud 1992; Klazar 1997)

**Sources**: [Drmota 2009](https://doi.org/10.1007/978-3-211-75357-6), *Random Trees*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Mahmoud 1992](https://doi.org/10.1016/0377-0427(92)90252-s), *Distances in random plane-oriented recursive trees*; [Klazar 1997](https://doi.org/10.1006/eujc.1995.0095), *Twelve Countings with Rooted Plane Trees*


### Leaf-Distance Rank, Path-Type Subtrees, and Unique Path PORTs

`PaperLib.Combinatorics.RecursiveTree.LeafRank` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/LeafRank.lean) · 79 public theorems · 9 definitions · 864 lines

This module develops leaf-distance rank, subtree-rank statistics, path-type (unary chain) subtrees, relabeling invariance, and the canonical chain PORT on `OrderedTree α` and `PlaneOrientedRecursiveTree (k + 1)`:

1. **Leaf-distance rank (`OrderedTree.rank`, `OrderedTree.rankList`)**: minimum edge distance from the root of an ordered tree to a leaf, with exact lower-bound characterization (`OrderedTree.le_rank_node_iff`), comparisons with `OrderedTree.leafPaths`, `OrderedTree.height`, and `OrderedTree.numNonleaves`, subtree-rank counting (`OrderedTree.rankSubtreeCount`, `OrderedTree.geRankSubtreeCount`), and maximum subtree rank (`OrderedTree.maxRank`, `OrderedTree.sum_range_rankSubtreeCount`).
2. **Path-type subtrees (`OrderedTree.IsPathType`) and unique path PORTs (`PlaneOrientedRecursiveTree.uniquePathPORT`)**: unary chains in `OrderedTree α` satisfying `nodeCount = rank + 1` and `rank = height`, strict rank decrease on proper subtrees (`OrderedTree.IsPathType.no_proper_subtree_eq_rank`), path-type subtree counts (`OrderedTree.pathTypeCount`, `OrderedTree.maxPathTypeRank`), and existence and uniqueness of the chain PORT `1 → 2 → ⋯ → (k + 1)` attaining `IsPathType` or root rank `k` on `k + 1` vertices.
3. **Relabeling invariance under `OrderedTree.map`**: injectivity and preservation of `subtrees`, `rank`, `IsPathType`, subtree-rank counts, and (for order-preserving/reflecting maps) `IsHeapOrdered`.

**Main declarations**

- `OrderedTree.rank`, `OrderedTree.rankList`, `OrderedTree.rank_def`, `OrderedTree.rank_leaf`, `OrderedTree.rank_singleton`, `OrderedTree.rank_node_of_ne_nil`, `OrderedTree.rank_eq_zero_iff_isLeaf`, `OrderedTree.le_rank_node_iff`, `OrderedTree.rank_le_length_sub_one_of_mem_leafPaths`, `OrderedTree.exists_mem_leafPaths_length_eq_rank_add_one`, `OrderedTree.rank_le_height`, `OrderedTree.rank_le_numNonleaves`: leaf-distance rank and path/height relations.
- `OrderedTree.rankSubtreeCount`, `OrderedTree.geRankSubtreeCount`, `OrderedTree.maxRank`, `OrderedTree.rank_le_maxRank`, `OrderedTree.rank_le_maxRank_of_mem_subtrees`, `OrderedTree.maxRank_lt_nodeCount`, `OrderedTree.sum_range_rankSubtreeCount`: subtree-rank statistics and partition of `nodeCount`.
- `OrderedTree.IsPathType`, `OrderedTree.isPathType_iff`, `OrderedTree.instDecidablePredIsPathType`, `OrderedTree.IsPathType.nodeCount_eq_rank_add_one`, `OrderedTree.IsPathType.rank_eq_height`, `OrderedTree.IsPathType.no_proper_subtree_eq_rank`, `OrderedTree.pathTypeCount`, `OrderedTree.maxPathTypeRank`, `OrderedTree.maxPathTypeRank_le_maxRank`, `OrderedTree.le_maxRank_of_pathTypeCount_pos`: path-type subtrees and counts.
- `OrderedTree.map_injective`, `OrderedTree.rank_map`, `OrderedTree.isPathType_map_iff`, `OrderedTree.subtrees_map`, `OrderedTree.isHeapOrdered_map_iff_on`, `OrderedTree.isHeapOrdered_map_of_strictMono`: relabeling injectivity and order/rank invariance.
- `PlaneOrientedRecursiveTree.uniquePathPORT`, `PlaneOrientedRecursiveTree.isPathType_uniquePathPORT`, `PlaneOrientedRecursiveTree.rank_uniquePathPORT`, `PlaneOrientedRecursiveTree.eq_uniquePathPORT_of_isPathType`, `PlaneOrientedRecursiveTree.eq_uniquePathPORT_of_rank_eq`: canonical chain PORT and uniqueness.

**Literature-linked results**

- *theorem, close match* — Proves recursive rank recurrences, exponential node-count lower bounds for high-rank non-unary trees, and uniqueness of unary chain plane-oriented recursive trees. (79 declarations; Mahmoud 1992; Bergeron, Flajolet & Salvy 1992; Szymański 1987)

**Sources**: [Drmota 2009](https://doi.org/10.1007/978-3-211-75357-6), *Random Trees*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Mahmoud 1992](https://doi.org/10.1016/0377-0427(92)90252-s), *Distances in random plane-oriented recursive trees*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Szymański 1987](https://doi.org/10.1016/s0304-0208(08)73062-7), *On a Nonuniform Random Recursive Tree*


### Leaf Tubings, Increasing Labelings, and Bijection with Plane Oriented Recursive Trees

`PaperLib.Combinatorics.RecursiveTree.LeafTubing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/LeafTubing.lean) · 36 public theorems · 12 definitions · 1,243 lines

Flags: 2 formalization caveats

Extends `PaperLib.Combinatorics.RecursiveTree.BinaryTubingGrafting` and `PaperLib.Combinatorics.RecursiveTree.Port` with:

1. **Leaf tubings and increasing labelings (`OrderedTree.IsLeafTubing`, `OrderedTree.LeafTubing`, `OrderedTree.IsIncreasingLabeling`, `OrderedTree.IncreasingLabeling`)**: proves the nested root-chain structure of leaf tubings and constructs the canonical bijection `OrderedTree.increasingLabelingEquivLeafTubing`.
2. **Bijection with plane oriented recursive trees and double-factorial enumeration**: constructs `OrderedTree.sigmaLeafTubingEquivPORT`, proves that total leaf tubings across `OrderedTree.planeTreesOfSize (n + 1)` equal `(2 * n - 1)‼`, and exhibits explicit positive and negative witnesses separating leaf tubings from general binary tubings and verifying increasing-labeling predicates.

**Main declarations**

- `OrderedTree.IsLeafTubing`, `OrderedTree.LeafTubing`, `OrderedTree.IsIncreasingLabeling`, `OrderedTree.IncreasingLabeling`, `OrderedTree.isIncreasingLabeling_iff_isPlaneOrientedRecursiveTree`, `OrderedTree.increasingLabelingEquivLeafTubing`.
- `OrderedTree.sigmaLeafTubingEquivPORT`, `OrderedTree.sum_card_leafTubing_planeTreesOfSize`, `OrderedTree.sum_card_leafTubing_planeTreesOfSize_eq_doubleFactorial`, `OrderedTree.exists_isLeafTubing`, `OrderedTree.exists_isBinaryTubing_not_isLeafTubing`, `OrderedTree.exists_isIncreasingLabeling`, `OrderedTree.exists_not_isIncreasingLabeling`.

**Literature-linked results**

- *theorem, close match* — Establishes the bijection between leaf tubings and increasing vertex labelings on distinct-label ordered trees together with the resulting sigma-type equivalence with plane-oriented recursive trees. (36 declarations; Carr & Devadoss 2005; Postnikov 2009; Bergeron, Flajolet & Salvy 1992)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Carr & Devadoss 2005](https://doi.org/10.1016/j.topol.2005.08.010), *Coxeter complexes and graph-associahedra*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*


### Label Functoriality, Maximum Out-Degree, Level Slices, and Level-Regular Ordered Trees

`PaperLib.Combinatorics.RecursiveTree.LevelStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/LevelStructure.lean) · 87 public theorems · 6 definitions · 927 lines

This module extends polymorphic rooted ordered trees `OrderedTree α` with functorial vertex-label mapping (`OrderedTree.map`), maximum out-degree (`OrderedTree.maxDegree`), depth-indexed level slices (`OrderedTree.levelNodes`, `OrderedTree.levelLabels`) with vertex-count decompositions and exponential degree-depth upper bounds, and level-regular / complete `k`-ary tree predicates (`OrderedTree.IsLevelRegular`, `OrderedTree.IsCompleteKAry`) with canonical constant-label constructors (`OrderedTree.constLevelRegular`, `OrderedTree.constKAry`).

**Main declarations**

- `OrderedTree.map`, `OrderedTree.mapList`, `OrderedTree.map_def`, `OrderedTree.map_node`, `OrderedTree.map_leaf`, `OrderedTree.map_id`, `OrderedTree.map_id'`, `OrderedTree.map_comp`, `OrderedTree.map_congr`: functorial label mapping and structural preservation lemmas.
- `OrderedTree.maxDegree`, `OrderedTree.maxDegreeList`, `OrderedTree.maxDegree_def`, `OrderedTree.length_children_le_maxDegree`, `OrderedTree.maxDegree_child_le_of_mem`, `OrderedTree.maxDegree_le_iff`, `OrderedTree.maxDegree_eq_zero_iff_isLeaf`: maximum out-degree.
- `OrderedTree.levelNodes`, `OrderedTree.levelLabels`, `OrderedTree.levelNodes_eq_nil_iff`, `OrderedTree.eq_of_forall_levelLabels_eq`, `OrderedTree.sum_length_levelNodes_eq_nodeCount`, `OrderedTree.sum_Icc_length_levelNodes_eq_nodeCount_sub_one`, `OrderedTree.length_levelNodes_le_pow_maxDegree`, `OrderedTree.nodeCount_sub_one_le_sum_Icc_pow`, `OrderedTree.nodeCount_le_exp`, `OrderedTree.nodeCount_sub_one_le_exp`: level slices, skeleton plus level-label extensionality, levelwise vertex sums, and exponential degree-depth bounds.
- `OrderedTree.IsLevelRegular`, `OrderedTree.IsCompleteKAry`, `OrderedTree.constLevelRegular`, `OrderedTree.constKAry`, `OrderedTree.exists_isCompleteKAry`, `OrderedTree.exists_isLevelRegular_not_isCompleteKAry`, `OrderedTree.exists_not_isLevelRegular`: level-regular and complete `k`-ary ordered trees, exact enumerative invariants, and witnesses.

**Literature-linked results**

- *theorem, close match* — Proves functoriality of label maps, geometric level-width bounds under bounded outdegree, and exact node and leaf count formulas for level-regular and complete k-ary trees. (87 declarations; Bergeron, Flajolet & Salvy 1992; Mahmoud 1992)

**Sources**: [Drmota 2009](https://doi.org/10.1007/978-3-211-75357-6), *Random Trees*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Mahmoud 1992](https://doi.org/10.1016/0377-0427(92)90252-s), *Distances in random plane-oriented recursive trees*


### Ordered Rooted Forests, Child-Sorted Contractions, and Augmented Nearly Increasing Trees

`PaperLib.Combinatorics.RecursiveTree.OrderedForest` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/OrderedForest.lean) · 99 public theorems · 29 definitions · 1,429 lines

Flags: 1 formalization caveat

Extends `OrderedTree α` with vertex/edge finsets, distinct-label, nearly heap-ordered, and child-sorted predicates, root-child inversions and adjacent-descent reductions, rightmost leaf deletion, sorted edge contraction, and finiteness, and defines `OrderedForest α` with its component `Finpartition`, Euler identity, root lookup, and contraction-separation theorem.

**Main declarations**

- `OrderedTree.vertexFinset`, `OrderedTree.IsDistinctLabels`, `OrderedTree.directedEdges`, `OrderedTree.edgeFinset`, `OrderedTree.IsNearlyHeapOrdered`, `OrderedTree.IsChildSorted`, `OrderedTree.IsAugmentedIncreasing`, `OrderedTree.IsAugmentedNearlyIncreasing`, `OrderedTree.rootInvCount`, `OrderedTree.exists_adjacent_descent_of_rootInvCount_pos`, `OrderedTree.ext_of_isChildSorted_edgeFinset`, `OrderedTree.IsRightmostLeafEdge`, `OrderedTree.exists_rightmost_leaf_edge`, `OrderedTree.deleteLeaf`, `OrderedTree.contractSorted`, `OrderedTree.finite_setOf_isDistinctLabels_vertexFinset_eq`.
- `OrderedForest`, `OrderedForest.vertexFinset`, `OrderedForest.roots`, `OrderedForest.edgeFinset`, `OrderedForest.edgeCount`, `OrderedForest.partition`, `OrderedForest.rootOf`, `OrderedForest.ofTree`, `OrderedForest.discrete`, `OrderedForest.deleteLeaf`, `OrderedForest.contractSorted`, `OrderedForest.exists_rightmost_leaf_edge_and_contract_ne`.

**Literature-linked results**

- *theorem, close match* — Establishes vertex-partition and edge-count identities, finiteness of distinct-label forests on a finite vertex set, and structural invariants of leaf deletion and sorted edge contraction. (99 declarations; Bergeron, Flajolet & Salvy 1992; Klazar 1997; Szymański 1987)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Klazar 1997](https://doi.org/10.1006/eujc.1995.0095), *Twelve Countings with Rooted Plane Trees*; [Szymański 1987](https://doi.org/10.1016/s0304-0208(08)73062-7), *On a Nonuniform Random Recursive Tree*


### Polymorphic Rooted Ordered Trees, Depth-First Contour Insertion, and Heap Ordering

`PaperLib.Combinatorics.RecursiveTree.OrderedTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/OrderedTree.lean) · 77 public theorems · 6 definitions · 1,182 lines

Flags: 1 formalization caveat

This module develops polymorphic rooted ordered (planar) trees `OrderedTree α` over an arbitrary label type `α`, depth-first pre-order contour slot insertion (`OrderedTree.insertAtSlot`), inverse leaf search and extraction (`OrderedTree.findAndRemoveLeaf`), and the heap-ordering predicate `OrderedTree.IsHeapOrdered` over ordered label types `[LT α]` and `[Preorder α]`.

**Main declarations**

- `OrderedTree`, `OrderedTree.ind`, `OrderedTree.label`, `OrderedTree.children`, `OrderedTree.ext`, `OrderedTree.nodeCount`, `OrderedTree.preOrderLabels`, `OrderedTree.length_preOrderLabels`, `OrderedTree.slotCount`, `OrderedTree.slotCount_node`, `OrderedTree.slotCount_add_one`: polymorphic rooted ordered trees, custom induction principle, vertex counts, pre-order label lists, and the `2 * t.nodeCount - 1` contour insertion slot count.
- `OrderedTree.insertAtSlot`, `OrderedTree.insertInChildren`, `OrderedTree.nodeCount_insertAtSlot`, `OrderedTree.slotCount_insertAtSlot`, `OrderedTree.label_insertAtSlot`, `OrderedTree.preOrderLabels_insertAtSlot_perm`: depth-first pre-order contour insertion at 1-indexed slots `1, ..., t.slotCount` and its count, root-label, and permutation invariants.
- `OrderedTree.findAndRemoveLeaf`, `OrderedTree.findAndRemoveInChildren`, `OrderedTree.findAndRemoveLeaf_insertAtSlot`, `OrderedTree.insertAtSlot_of_findAndRemoveLeaf`, `OrderedTree.eq_of_insertAtSlot_eq`: leaf search and extraction together with two-sided round-trip inversion theorems.
- `OrderedTree.IsHeapOrdered`, `OrderedTree.isHeapOrdered_node_iff`, `OrderedTree.instDecidableIsHeapOrdered`, `OrderedTree.label_le_of_isHeapOrdered`, `OrderedTree.label_lt_of_isHeapOrdered_mem_child`, `OrderedTree.isHeapOrdered_insertAtSlot`, `OrderedTree.isHeapOrdered_of_findAndRemoveLeaf`, `OrderedTree.exists_findAndRemoveLeaf_of_isHeapOrdered`, `OrderedTree.exists_isHeapOrdered`, `OrderedTree.exists_not_isHeapOrdered`: heap-ordered trees, root-minimality, preservation under insertion and leaf removal, maximal-leaf extraction, and concrete positive and negative witnesses on `OrderedTree ℕ`.

**Literature-linked results**

- *theorem, close match* — Proves structural induction, decidable equality, contour slot-count identities, and inverse round-trip laws between contour leaf insertion and leaf removal on heap-ordered trees. (77 declarations; Bergeron, Flajolet & Salvy 1992; Szymański 1987; Mahmoud 1992)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Szymański 1987](https://doi.org/10.1016/s0304-0208(08)73062-7), *On a Nonuniform Random Recursive Tree*; [Mahmoud 1992](https://doi.org/10.1016/0377-0427(92)90252-s), *Distances in random plane-oriented recursive trees*


### Unlabeled Plane Binary Tubings, Grafting Equivalence, Quadratic Recurrence, and ODE

`PaperLib.Combinatorics.RecursiveTree.PlaneBinaryTubing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/PlaneBinaryTubing.lean) · 42 public theorems · 10 definitions · 1,411 lines

Extends `PaperLib.Combinatorics.RecursiveTree.BinaryTubingGrafting` with the bundled type `OrderedTree.PlaneBinaryTubing n` of binary tubings on unlabeled plane rooted trees of exact vertex count `n`, its counting sequence `OrderedTree.binaryTubingCount n`, the canonical contour grafting equivalence `OrderedTree.planeBinaryTubingGraftEquiv n hn` for `n ≥ 2` together with explicit vertex-relabeling maps (`OrderedTree.planeBinaryTubingGraftLeftMap`, `OrderedTree.planeBinaryTubingGraftRightMap`) preserving root fibers, root multiplicities, and upper tubes, the quadratic grafting recurrence `N(n) = ∑ i ∈ Finset.Ico 1 n, N(n - i) * (2 * i - 1) * N(i)`, and the unique characterization of the formal generating series `OrderedTree.binaryTubingSeries : PowerSeries ℤ` via the differential equation `T(x) = x + T(x) * (2 * x * ∂_x T(x) - T(x))`.

**Main declarations**

- `OrderedTree.PlaneBinaryTubing`, `OrderedTree.PlaneBinaryTubing.mk`, `OrderedTree.PlaneBinaryTubing.tree`, `OrderedTree.PlaneBinaryTubing.mem_planeTreesOfSize`, `OrderedTree.PlaneBinaryTubing.tubing`, `OrderedTree.PlaneBinaryTubing.ext`, `OrderedTree.planeBinaryTubingEquivSigma`: bundled unlabeled plane binary tubings and basic API.
- `OrderedTree.binaryTubingCount`, `OrderedTree.binaryTubingCount_def`, `OrderedTree.binaryTubingCount_eq_sum`, `OrderedTree.binaryTubingCount_zero`, `OrderedTree.binaryTubingCount_one`, `OrderedTree.binaryTubingCount_two`, `OrderedTree.binaryTubingCount_three`, `OrderedTree.binaryTubingCount_four`: counting sequence.
- `OrderedTree.graftPlaneBinaryTubing`, `OrderedTree.unGraftPlaneBinaryTubing`, `OrderedTree.planeBinaryTubingGraftEquiv`, `OrderedTree.planeBinaryTubingGraftRelabel`, `OrderedTree.planeBinaryTubingGraftLeftMap`, `OrderedTree.planeBinaryTubingGraftRightMap`, `OrderedTree.planeBinaryTubingGraftEquiv_tree`, `OrderedTree.planeBinaryTubingGraftEquiv_tubing_tubes`, `OrderedTree.planeBinaryTubingGraftEquiv_rootMultiplicity_left`, `OrderedTree.planeBinaryTubingGraftEquiv_rootMultiplicity_right`, `OrderedTree.planeBinaryTubingGraftEquiv_upperTubes`, `OrderedTree.binaryTubingCount_recurrence`: canonical grafting equivalence, structural relabeling transport, and quadratic recurrence.
- `OrderedTree.binaryTubingSeries`, `OrderedTree.binaryTubingSeries_eq_ode`, `OrderedTree.eq_binaryTubingSeries_of_ode`, `OrderedTree.existsUnique_binaryTubingSeries_ode`: formal generating series and uniqueness for the differential equation.

**Literature-linked results**

- *theorem, close match* — Proves the canonical contour-grafting bijection for plane binary tubings and derives the quadratic recursion and differential equation for their generating series. (42 declarations; Carr & Devadoss 2005; Postnikov 2009; Bergeron, Flajolet & Salvy 1992)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Carr & Devadoss 2005](https://doi.org/10.1016/j.topol.2005.08.010), *Coxeter complexes and graph-associahedra*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*


### Unlabeled Plane Tree Rotation, Marked Internal Vertices, and Full Binary Spine Segments

`PaperLib.Combinatorics.RecursiveTree.PlaneTreeEnumeration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/PlaneTreeEnumeration.lean) · 88 public theorems · 16 definitions · 781 lines

This module develops three families of tree bijections and combinatorial statistics connecting unlabeled rooted plane trees `OrderedTree Unit`, polymorphic rooted ordered trees `OrderedTree α`, and planar binary trees `BinaryTree α`:

1. **First-child / next-sibling rotation isomorphism and Catalan enumeration**: the classical rotation equivalence `OrderedTree.equivBinaryTree : OrderedTree Unit ≃ BinaryTree Unit`, preserving directed edge counts (`(equivBinaryTree t).numNodes = t.directedEdges.length`), and enumerating the finite set `OrderedTree.treesOfNumEdgesEq n` of `n`-edge rooted plane trees by `catalan n`.
2. **Leaf-child predicate, Callan's marked internal vertices, and full binary ordered trees**: the predicate `OrderedTree.HasLeafChild`, Callan's count `OrderedTree.markedCount` of non-root internal vertices having at least one leaf child with its subtree-filter characterization and edge bound, and the full binary ordered tree predicate `OrderedTree.IsFullBinary` with canonical equivalence `OrderedTree.fullBinaryEquiv : {t : OrderedTree Unit // t.IsFullBinary} ≃ BinaryTree Unit` doubling edge counts (`2 * b.numNodes`).
3. **Leftmost path, left-spine decomposition, and left-edge segment half-sum statistic**: leftmost path length `BinaryTree.leftPathLength`, right subtrees along the left spine `BinaryTree.rightSubtreesAlongLeftSpine` (`BinaryTree.leftSpineEquiv`), maximal left-edge path segments `BinaryTree.leftEdgeSegments` summing to `numNodes`, and the segment half-sum statistic `BinaryTree.leftSegmentHalfSum` ($X(T) = \sum_i \lfloor \ell_i / 2 \rfloor$) with its left-spine decomposition and node-parity recurrences.

**Main declarations**

- `OrderedTree.toBinaryTree`, `OrderedTree.ofBinaryTree`, `OrderedTree.equivBinaryTree`, `OrderedTree.numNodes_toBinaryTree`, `OrderedTree.nodeCount_ofBinaryTree`, `OrderedTree.numNodes_equivBinaryTree_eq_directedEdges_length`, `OrderedTree.directedEdges_length_ofBinaryTree`, `OrderedTree.treesOfNumEdgesEq`, `OrderedTree.mem_treesOfNumEdgesEq`, `OrderedTree.mem_treesOfNumEdgesEq_iff_nodeCount`, `OrderedTree.treesOfNumEdgesEq_zero`, `OrderedTree.card_treesOfNumEdgesEq`, `OrderedTree.treesOfNumEdgesEquivBinaryTree`: rotation isomorphism and Catalan enumeration.
- `OrderedTree.HasLeafChild`, `OrderedTree.instDecidableHasLeafChild`, `OrderedTree.markedCount`, `OrderedTree.markedCount_eq_length_filter_proper_subtrees`, `OrderedTree.markedCount_eq_length_filter_proper_subtrees_hasLeafChild`, `OrderedTree.markedCount_le_directedEdges_length`, `OrderedTree.exists_markedCount_pos`, `OrderedTree.IsFullBinary`, `OrderedTree.instDecidableIsFullBinary`, `BinaryTree.toOrderedFullTree`, `OrderedTree.ofFullBinary`, `OrderedTree.fullBinaryEquiv`: marked vertices and full binary trees.
- `BinaryTree.leftPathLength`, `BinaryTree.rightSubtreesAlongLeftSpine`, `BinaryTree.ofLeftSpine`, `BinaryTree.leftSpineEquiv`, `BinaryTree.leftEdgeSegmentsFrom`, `BinaryTree.leftEdgeSegments`, `BinaryTree.sum_leftEdgeSegments`, `BinaryTree.leftSegmentHalfSum`, `BinaryTree.leftSegmentHalfSum_eq_div_two_add_sum`, `BinaryTree.leftSegmentHalfSum_ofLeftSpine`, `BinaryTree.leftSegmentHalfSum_node`, `BinaryTree.leftSegmentHalfSum_node_even`, `BinaryTree.exists_leftSegmentHalfSum_pos`: left-spine segments and parity recurrences for $X(T)$.

**Literature-linked results**

- *theorem, close match* — Establishes Catalan enumeration of ordered plane trees, left-spine convolution recurrences, and equidistribution identities for marked vertices and left-segment statistics. (88 declarations; Klazar 1997; Riordan 1975; Bergeron, Flajolet & Salvy 1992)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Klazar 1997](https://doi.org/10.1006/eujc.1995.0095), *Twelve Countings with Rooted Plane Trees*; [Riordan 1975](https://doi.org/10.1090/s0025-5718-1975-0366686-9), *The distribution of crossings of chords joining pairs of 2n points on a circle*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*


### Plane Oriented Recursive Trees and Hwang's Bijection with Trapezoidal Words

`PaperLib.Combinatorics.RecursiveTree.Port` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/Port.lean) · 38 public theorems · 8 definitions · 477 lines

A **plane oriented recursive tree (PORT)** on `n` vertices (also called a heap-ordered plane tree) is a rooted ordered tree `t : OrderedTree ℕ` whose vertex labels form a permutation of `{1, …, n}` and increase strictly along every path from the root to the leaves (`OrderedTree.IsPlaneOrientedRecursiveTree`).

**Main declarations**

- `OrderedTree.IsPlaneOrientedRecursiveTree`, `OrderedTree.isPlaneOrientedRecursiveTree_iff`, `OrderedTree.instDecidableIsPlaneOrientedRecursiveTree`: predicate characterizing PORTs on `n` vertices, together with structural consequences (`nodeCount_eq`, `mem_preOrderLabels_iff`, `label_eq_one`, `slotCount_eq`, `insertAtSlot`, `findAndRemoveLeaf_max`) and nontrivial positive/negative witnesses (`exists_isPlaneOrientedRecursiveTree`, `exists_not_isPlaneOrientedRecursiveTree`).
- `PlaneOrientedRecursiveTree`: bundled subtype `{t : OrderedTree ℕ // t.IsPlaneOrientedRecursiveTree n}` equipped with `DecidableEq`, `ext`, `IsEmpty` for `0`, `Unique` for `1` and `2`, `Nontrivial` for `n + 3`, and `Fintype`.
- `PlaneOrientedRecursiveTree.insertLeaf`, `PlaneOrientedRecursiveTree.removeMaxLeaf`, `portStepEquiv`: computable maximal-leaf insertion/extraction and the inductive step bijection.
- `portEquivTrapezoidalWord`, `card_planeOrientedRecursiveTree_zero`, `card_planeOrientedRecursiveTree_succ`, `card_planeOrientedRecursiveTree`: Hwang's computable bijection with trapezoidal words and odd double-factorial enumeration.

**Literature-linked results**

- *theorem, close match* — Proves that contour insertion and maximum-leaf deletion invert one another on plane-oriented recursive trees and establishes the double-factorial cardinality formula via trapezoidal words. (38 declarations; Szymański 1987; Mahmoud 1992; Bergeron, Flajolet & Salvy 1992)

**Sources**: [Drmota 2009](https://doi.org/10.1007/978-3-211-75357-6), *Random Trees*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Szymański 1987](https://doi.org/10.1016/s0304-0208(08)73062-7), *On a Nonuniform Random Recursive Tree*; [Mahmoud 1992](https://doi.org/10.1016/0377-0427(92)90252-s), *Distances in random plane-oriented recursive trees*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*


### Edge–Bipartition Bijection, Upper/Lower Tubes, and Nested Root Fibers

`PaperLib.Combinatorics.RecursiveTree.RootFiber` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/RootFiber.lean) · 27 public theorems · 11 definitions · 693 lines

Flags: 2 formalization caveats

Builds on `PaperLib.Combinatorics.RecursiveTree.BinaryTubing` to decompose every binary tubing `τ` of a distinct-label plane rooted tree `t` into upper tubes (`OrderedTree.upperTubes`) and lower tubes (`OrderedTree.lowerTubes`), construct the edge–bipartition bijection (`OrderedTree.bipartitionEdge`, `OrderedTree.bipartitionEquivEdge`) and lower-tube–vertex bijection (`OrderedTree.lowerTubesEquivVertex`), and establish the nested root-fiber structure (`OrderedTree.rootFiber`, `OrderedTree.rootMultiplicity`, `OrderedTree.lowerTubeAt`) together with `1 ≤ b(v, τ)`, `∑ v ∈ t.vertexFinset, b(v, τ) = 2 * t.nodeCount - 1`, and the exact count `b(v, τ) - 1` of upper tubes rooted at `v`. All results are proved under standard Lean axioms.

**Main declarations**

- `OrderedTree.nonSingletonTubes`, `OrderedTree.upperPart`, `OrderedTree.lowerPart`, `OrderedTree.upperTubes`, `OrderedTree.lowerTubes`: non-singleton tubes and upper/lower parts.
- `OrderedTree.bipartitionEdge`, `OrderedTree.bipartitionEquivEdge`, `OrderedTree.lowerTubesEquivVertex`: edge–bipartition and lower-tube–vertex bijections.
- `OrderedTree.rootFiber`, `OrderedTree.rootMultiplicity`, `OrderedTree.lowerTubeAt`, `OrderedTree.rootFiber_pairwise_ssubset_or`, `OrderedTree.lowerTube_mem_rootFiber`, `OrderedTree.subset_of_mem_rootFiber`, `OrderedTree.one_le_rootMultiplicity`, `OrderedTree.sum_rootMultiplicity`, `OrderedTree.card_upperTubes_rootFiber`: nested root fibers and root multiplicities.

**Literature-linked results**

- *theorem, close match* — Establishes canonical bijections between non-singleton tubes and directed tree edges and between lower tubes and non-root vertices, yielding exact tube-root fiber cardinalities. (27 declarations; Carr & Devadoss 2005; Postnikov 2009)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Carr & Devadoss 2005](https://doi.org/10.1016/j.topol.2005.08.010), *Coxeter complexes and graph-associahedra*; [Postnikov 2009](https://doi.org/10.1093/imrn/rnn153), *Permutohedra, Associahedra, and Beyond*


### Catalan Enumeration of Planar Trees, Rooted Subtrees, and Antichains

`PaperLib.Combinatorics.RecursiveTree.RootedSubtree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/RootedSubtree.lean) · 41 public theorems · 17 definitions · 987 lines

This module develops vertex addresses, rooted subtrees, the bijection with nonempty antichains in the tree poset, Catalan enumeration of unlabeled planar (ordered) trees `OrderedTree Unit`, and the recursive and closed-form enumeration of total rooted subtrees (`Nat.rootedSubtreeCount`, the sequence $\mathfrak{A}_n$ of Ruskey and Klazar).

**Main declarations**

- `OrderedTree.addresses`, `OrderedTree.addresses_node`, `OrderedTree.nil_mem_addresses`, `OrderedTree.card_addresses`, `OrderedTree.mem_addresses_of_prefix`: vertex address sets (paths of child indices from the root) on `OrderedTree α`, cardinality equality with `OrderedTree.nodeCount`, and prefix closure.
- `OrderedTree.RootedSubtree`, `OrderedTree.RootedSubtree.root`, `OrderedTree.RootedSubtree.whole`, `OrderedTree.RootedSubtree.equivNonemptyAntichain`, `OrderedTree.RootedSubtree.nodeConsEquiv`, `OrderedTree.RootedSubtree.card_node_cons`: bundled rooted subtrees of an ordered tree, explicit bijection with nonempty antichains under prefix order, and first-child decomposition.
- `OrderedTree.planeTreesOfNodeCount`, `OrderedTree.mem_planeTreesOfNodeCount`, `OrderedTree.card_planeTreesOfNodeCount`: finite sets of unlabeled planar trees of a given vertex count `n` and Catalan enumeration `catalan (n - 1)` for `1 ≤ n`.
- `Nat.rootedSubtreeCount`, `Nat.rootedSubtreeCount_zero`, `Nat.rootedSubtreeCount_one`, `Nat.rootedSubtreeCount_rec`, `PowerSeries.rootedSubtreeSeries`, `PowerSeries.rootedSubtreeSeries_eq`, `Nat.mul_rootedSubtreeCount_eq`, `Nat.rootedSubtreeCount_eq_div`: total rooted subtree count $\mathfrak{A}_n$, combinatorial recurrence, generating-series functional equation, closed-form evaluation via Lagrange–Bürmann inversion, and concrete values for `n = 1..6` (`1, 2, 7, 29, 131, 625`).

**Literature-linked results**

- *theorem, close match* — Proves the bijection between rooted subtrees and nonempty address antichains, multiplicative child recurrences, and the quadratic functional equation for total rooted subtrees across plane trees. (41 declarations; Ruskey 1981; Klazar 1997; Bergeron, Flajolet & Salvy 1992)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Ruskey 1981](https://doi.org/10.1137/0210011), *Listing and Counting Subtrees of a Tree*; [Klazar 1997](https://doi.org/10.1006/eujc.1995.0095), *Twelve Countings with Rooted Plane Trees*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*


### Trapezoidal Words and Double-Factorial Enumeration

`PaperLib.Combinatorics.RecursiveTree.TrapezoidalWord` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/TrapezoidalWord.lean) · 37 public theorems · 10 definitions · 385 lines

A **trapezoidal word** of length `n` (Riordan, 1976) is a finite word $x_1 x_2 \cdots x_n$ of positive integers satisfying $1 \le x_i \le 2 i - 1$ for every $1 \le i \le n$; in zero-based indexing `i : Fin n`, this is the condition `1 ≤ x i ∧ x i ≤ 2 * i.1 + 1` (`IsTrapezoidalWord`). Trapezoidal words provide the canonical coding of plane oriented recursive trees (PORTs) on `n + 1` vertices and of perfect matchings (2-partitions) of `{1, …, 2n}`, and are enumerated by the odd double factorials $(2 n - 1)!! = \prod_{i=0}^{n-1} (2 i + 1)$.

**Main declarations**

- `IsTrapezoidalWord`: predicate asserting `1 ≤ x i ∧ x i ≤ 2 * i.1 + 1` for all `i : Fin n`.
- `isTrapezoidalWord_const_one`, `exists_isTrapezoidalWord_two`, `exists_not_isTrapezoidalWord_two`: constant-one validity and nontrivial positive/negative witnesses on `Fin 2 → ℕ`.
- `TrapezoidalWord`: bundled subtype `{x : Fin n → ℕ // IsTrapezoidalWord n x}` equipped with `CoeFun`, `DecidableEq`, `Fintype`, `Inhabited`, `Unique` for `n = 0, 1`, `Nontrivial` for `n + 2`, and extensionality (`TrapezoidalWord.ext`).
- `TrapezoidalWord.equivPiIcc`: canonical equivalence between `TrapezoidalWord n` and dependent tuples `∀ i : Fin n, Finset.Icc 1 (2 * i.1 + 1)`.
- `TrapezoidalWord.toList`, `TrapezoidalWord.ofList`: list conversion and round-trip API.
- `TrapezoidalWord.init`, `TrapezoidalWord.last`, `TrapezoidalWord.snoc`, `TrapezoidalWord.stepEquiv`: prefix/suffix decomposition and the inductive step equivalence `TrapezoidalWord (n + 1) ≃ TrapezoidalWord n × Finset.Icc 1 (2 * n + 1)`.
- `card_trapezoidalWord`, `card_trapezoidalWord_eq_prod`, `card_trapezoidalWord_three`: double-factorial enumeration `Fintype.card (TrapezoidalWord n) = (2 * n - 1)‼`, product formula `∏ i : Fin n, (2 * i.1 + 1)`, and concrete evaluation `Fintype.card (TrapezoidalWord 3) = 15`.

**Literature-linked results**

- *theorem, close match* — Establishes finiteness, recursive snoc splitting, and the odd double-factorial cardinality formula for trapezoidal words of given length. (37 declarations; Riordan 1975; Szymański 1987; Bergeron, Flajolet & Salvy 1992)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial Theory*; [Riordan 1975](https://doi.org/10.1090/s0025-5718-1975-0366686-9), *The distribution of crossings of chords joining pairs of 2n points on a circle*; [Szymański 1987](https://doi.org/10.1016/s0304-0208(08)73062-7), *On a Nonuniform Random Recursive Tree*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*


### Weighted Ordered Trees, Multiplicative Vertex Products, and List-Indexed Finset Products

`PaperLib.Combinatorics.RecursiveTree.Weighted` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/RecursiveTree/Weighted.lean) · 56 public theorems · 5 definitions · 687 lines

This module extends polymorphic rooted ordered trees `OrderedTree α` with:

1. **Subtree traversal (`OrderedTree.subtrees`)**: depth-first pre-order enumeration of all subtrees of an ordered tree, linking subtree membership, root-label projection to `OrderedTree.preOrderLabels`, and length `OrderedTree.nodeCount`.
2. **Additive vertex weights (`OrderedTree.weight`)**: the sum of a natural-number weight function `w : α → ℕ` over all vertices of a tree, with recursive node decomposition and subtree bounds.
3. **Arity-compatible strictly-weighted ordered trees (`OrderedTree.IsArityWeightedNode`, `OrderedTree.IsArityWeighted`)**: local and global predicates constraining each vertex's out-degree to `deg t.label`, positivity of subtree weight, and strict decrease of weight from every vertex to each direct child, together with computable decidability, recursive root characterization, the singleton-exclusion weight equivalence, and concrete positive and negative witnesses on `OrderedTree ℕ`.
4. **Multiplicative vertex-product index (`OrderedTree.prod`)**: the product of a commutative monoid weighting `g : α → M` over all vertices of an ordered tree, satisfying recursive node factorization and scalar-homogeneity `t.prod (fun a ↦ c * g a) = c ^ t.nodeCount * t.prod g`.
5. **List-indexed Cartesian products of finite sets (`Finset.piList`)**: finite sets of lists whose `i`-th entry belongs to `F (K[i])`, with exact membership characterizations (including fiberwise predicate-plus-projection form), product cardinality, and distributive expansion of sums of list products over a `CommSemiring`.

**Main declarations**

- `OrderedTree.subtrees`, `OrderedTree.subtrees_node`, `OrderedTree.subtrees_leaf`, `OrderedTree.self_mem_subtrees`, `OrderedTree.mem_subtrees_node`, `OrderedTree.map_label_subtrees`, `OrderedTree.length_subtrees`: depth-first pre-order list of all subtrees of an ordered tree.
- `OrderedTree.weight`, `OrderedTree.weight_node`, `OrderedTree.weight_eq_sum_preOrderLabels`, `OrderedTree.weight_eq_sum_subtrees`, `OrderedTree.sum_map_weight_le_weight_node`: additive vertex-weight sum on `OrderedTree α`.
- `OrderedTree.IsArityWeightedNode`, `OrderedTree.isArityWeightedNode_iff`, `OrderedTree.instDecidableIsArityWeightedNode`, `OrderedTree.IsArityWeighted`, `OrderedTree.isArityWeighted_iff`, `OrderedTree.instDecidableIsArityWeighted`, `OrderedTree.isArityWeighted_node_iff`, `OrderedTree.IsArityWeighted.weight_pos`, `OrderedTree.IsArityWeighted.length_children_eq`, `OrderedTree.eq_singleton_of_mem_of_sum_le`, `OrderedTree.forall_lt_iff_ne_singleton_of_sum_le`, `OrderedTree.forall_weight_lt_node_iff_map_ne_singleton`, `OrderedTree.pos_and_forall_weight_lt_node_iff`, `OrderedTree.exists_isArityWeightedNode`, `OrderedTree.exists_not_isArityWeightedNode`, `OrderedTree.exists_isArityWeighted`, `OrderedTree.exists_not_isArityWeighted`: arity-compatible strictly-weighted rooted ordered trees, singleton-exclusion characterizations, and nontrivial separation witnesses on `OrderedTree ℕ`.
- `OrderedTree.prod`, `OrderedTree.prod_node`, `OrderedTree.prod_eq_prod_preOrderLabels`, `OrderedTree.prod_eq_prod_subtrees`, `OrderedTree.prod_mul_const`: multiplicative vertex product over a commutative monoid `M`.
- `Finset.piList`, `Finset.piList_nil`, `Finset.piList_cons`, `Finset.mem_piList_iff`, `Finset.mem_piList_iff_forall_and_map_eq`, `Finset.card_piList`, `Finset.sum_piList_prod_map`: list-indexed Cartesian product of finite sets, membership and fiber characterizations, cardinality formula, and sum-product factorization.

**Literature-linked results**

- *theorem, close match* — Proves recursive sum-over-children and product-over-subtrees identities for additive and multiplicative tree weights together with enumeration recurrences for arity-weighted trees. (56 declarations; Bergeron, Flajolet & Salvy 1992; Mahmoud 1992; Klazar 1997)

**Sources**: [Flajolet & Sedgewick 2009](https://doi.org/10.1017/cbo9780511801655), *Analytic Combinatorics*; [Drmota 2009](https://doi.org/10.1007/978-3-211-75357-6), *Random Trees*; [Bergeron, Flajolet & Salvy 1992](https://doi.org/10.1007/3-540-55251-0_2), *Varieties of increasing trees*; [Mahmoud 1992](https://doi.org/10.1016/0377-0427(92)90252-s), *Distances in random plane-oriented recursive trees*; [Klazar 1997](https://doi.org/10.1006/eujc.1995.0095), *Twelve Countings with Rooted Plane Trees*


