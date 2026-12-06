# Tree

Area `PaperLib.Data.Tree` of DeepMind's PaperLib: 8 modules, 574 public theorems, 207 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BinomialHeap` | 90 | Binomial Trees, Binomial Heaps, and Amortized Insertion |
| `CatalanDyckRaneyBijection/RaneyCatalanRotation` | 69 | Raney's Cycle Lemma, Catalan Bijections, and Binary Tree Rotation Distance |
| `FingerTree` | 67 | 2-3 Finger Trees and Amortized Deque and Concatenation Complexity |
| `FullTree` | 59 | Infinite Full Trees, Branches, Moore Regularity, and Descriptive-Tree Bridges |
| `KDTree` | 18 | Spatial $k$-$d$ Trees and Hyperplane-Pruning Range Search |
| `SignedTernaryTree` | 138 | Signed Ternary Trees, Couples, and Abelian-Group Decorations |
| `TwoThreeSplit` | 28 | Monotone Prefix Search and $O(\log n)$ Structural Split for Augmented 2-3 Trees |
| `TwoThreeTree` | 105 | Balanced 2-3 Trees with Cached Summaries, Spine Access, and Height-Matched Join |

### Binomial Trees, Binomial Heaps, and Amortized Insertion

`PaperLib.Data.Tree.BinomialHeap` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Tree/BinomialHeap.lean) · 90 public theorems · 44 definitions · 1,129 lines

This module formalizes purely functional binomial trees and sparse-binary binomial forests (binomial heaps), together with their structural rank, cardinality, and min-heap invariants, logarithmic worst-case insertion cost, constant amortized insertion cost via the root-count potential function, and rank- and binary-indexed correct-by-construction variants. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.BinomialTree`: rose-tree representation of binomial trees, with `root`, `children`, `singleton`, `toList`, `toMultiset`, `size`, `merge`, `IsRank`, `IsDescRanks`, and `IsMinHeap`.
- `PaperLib.BinomialForest`: sparse little-endian binary forest of binomial trees (`fEnd`, `f0`, `f1`), with `insertTree`, `insert`, `treeCount`, `insertTreeCost`, `toMultiset`, `size`, `IsValidFrom`, `IsMinHeap`, `insertMany`, and `insertManyCost`.
- `PaperLib.BinomialBinary`: little-endian binary representation (`b0`, `b1`, `bEnd`) with successor `inc`, numerical evaluation `toNat`, and one-bit count `ones`.
- `PaperLib.DecrList`: rank-decreasing heterogeneous list indexed by natural-number rank.
- `PaperLib.IndexedBinomialTree` and `PaperLib.IndexedBinomialChildren`: dependently rank-indexed binomial trees and descending child lists, with `merge` and erasure `toBinomialTree`.
- `PaperLib.IndexedBinomialForest` and `PaperLib.IndexedBinomialHeap`: dependently rank- and binary-indexed binomial forests and heaps, with `insertTree`, `insertTreeCost`, `treeCount`, and erasure `toBinomialForest`.

**Main results**

- `PaperLib.BinomialTree.IsRank.merge`, `PaperLib.BinomialTree.IsRank.size_eq`, `PaperLib.BinomialTree.IsMinHeap.merge`, `PaperLib.BinomialTree.IsMinHeap.root_le_of_mem`: linking two rank-`k` min-heap binomial trees yields a rank-`(k + 1)` min-heap binomial tree, and every rank-`k` binomial tree contains exactly `2 ^ k` elements with minimum at its root.
- `PaperLib.BinomialForest.IsValidFrom.insertTree`, `PaperLib.BinomialForest.IsMinHeap.insertTree`, `PaperLib.BinomialForest.insertTreeCost_le_log`: insertion preserves rank validity, min-heap order, and element multiset, with worst-case cost bounded by `Nat.log 2 (f.size + 1) + 1`.
- `PaperLib.BinomialForest.insertTreeCost_add_treeCount`, `PaperLib.BinomialForest.insertTree_amortized_eq`, `PaperLib.BinomialForest.insertTree_amortized_le`, `PaperLib.BinomialForest.insertManyCost_fEnd_le`: inserting a tree has exact amortized cost `2` with respect to the root-count potential `treeCount`, so any sequence of `m` insertions into the empty heap takes at most `2 * m` steps.
- `PaperLib.IndexedBinomialForest.toBinomialForest_insertTree`, `PaperLib.IndexedBinomialForest.size_toBinomialForest`, `PaperLib.IndexedBinomialForest.insertTree_amortized_le`: indexed insertion commutes with erasure to `BinomialForest`, enforces exact cardinality `2 ^ k * b.toNat`, and satisfies the constant amortized cost bound `2`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for Binomial Trees, Binomial Heaps, and Amortized Insertion. (90 declarations; Cormen, Leiserson, Rivest & Stein 2009; Tarjan 1985)

**Sources**: Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*; [Tarjan 1985](https://doi.org/10.1137/0606031), *Amortized Computational Complexity*


### Raney's Cycle Lemma, Catalan Bijections, and Binary Tree Rotation Distance

`PaperLib.Data.Tree.CatalanDyckRaneyBijection.RaneyCatalanRotation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Tree/CatalanDyckRaneyBijection/RaneyCatalanRotation.lean) · 69 public theorems · 33 definitions · 1,331 lines

This module develops four parts of Catalan combinatorics on binary trees, Dyck words, ballot paths, and noncrossing partitions:

1. **Raney's Combinatorial Cycle Lemma** (`raneyCycleLemma_uniquePositivePrefixShift`): for every `m > 0` and integer sequence `x : Fin m → ℤ` with `∑ i, x i = 1`, there exists a unique cyclic shift `k : Fin m` all of whose nonempty prefix sums are strictly positive, characterized as the rightmost global minimizer of the prefix-sum profile of `x`.
2. **Raney Catalan Enumeration & Explicit Bijections**:
- Cyclic orbit counting (`raneyOrbitEquiv`) proves that `raneyBallotPaths n` has cardinality `(2 * n).choose n / (n + 1)`.
- Explicit bijections connect `raneyBallotPaths n` to `{p : DyckWord // p.semilength = n}` (`raneyBallotPathsEquivDyckWord`) and `BinaryTree.treesOfNumNodesEq n` (`raneyBallotPathsEquivBinaryTree`), yielding `binaryTreesSizeN_card_eq_catalan`.
- An explicit recursive bijection `binaryTreeEquivNoncrossingPartition` identifies `BinaryTree.treesOfNumNodesEq n` with `TauCeti.NoncrossingPartition (Finset.univ : Finset (Fin n))` via the decomposition at `x = max (P.1.part 0)` on `Fin (n + 1)`.
3. **Tree Rotations, Tamari Partial Order, and Rotation Diameter**:
- Single right-rotation (`RightRotStep`), left-rotation (`LeftRotStep`), undirected adjacency (`RotationAdj`), and `k`-step rotation reachability (`RotDistLe`) on `BinaryTree Unit`.
- Strict decrease of `leftSubtreePotential` yields well-foundedness, acyclicity, and antisymmetry of the Tamari order `TamariLe`.
- Right-spine canonicalization (`rightRotDistLe_rightSpine`) yields the Sleator–Tarjan–Thurston diameter bound `sleatorTarjanThurston_rotationDiameter_le_twoN` (`≤ 2 * n - 2`).
4. **Small-Size Examples**: Concrete calculations for `n = 3` (`catalan 3 = 5`), a length-`5` Raney shift, the 5-vertex Tamari rotation pentagon, and `binaryTreeEquivNoncrossingPartition` on `rightSpine`.

**Public declarations** (extracted from source; the module docstring lists none)

`cyclicShift`, `cyclicShift_def`, `cyclicShift_apply`, `cyclicShift_zero`, `cyclicShift_cyclicShift`, `sum_cyclicShift`, `prefixSum`, `prefixSum_def`, `prefixSum_zero`, `prefixSum_full`, `prefixSum_succ`, `prefixSum_cyclicShift_of_le`, `prefixSum_cyclicShift_of_gt`, `HasPositivePrefixSums`, `hasPositivePrefixSums_iff`, `hasPositivePrefixSums_iff_lt`, `raneyCycleLemma_uniquePositivePrefixShift`, `raneyCycleLemma_hasPositivePrefixSums_unique`, `IsUnitStepSeq`, `isUnitStepSeq_iff`, `stepSeqOfFinset`, `stepSeqOfFinset_apply`, `ballotSeqs`, `mem_ballotSeqs`, `card_ballotSeqs`, `raneyBallotPaths`, `mem_raneyBallotPaths`, `raneyOrbitEquiv`, `raneyBallotPaths_card_mul`, `raneyBallotPaths_card_mul_succ`, `raneyBallotPaths_card_eq_choose_div`, `raneyBallotPathsEquivDyckWord`, `raneyBallotPathsEquivBinaryTree`, `binaryTreesSizeN_card_eq_catalan`, `binaryTreeSplitEquiv`, `ncpSplitEquiv`, `binaryTreeEquivNoncrossingPartition`, `binaryTreeEquivNoncrossingPartition_zero`, `binaryTreeEquivNoncrossingPartition_node`, `card_noncrossingPartition_eq_binaryTrees_card` …

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Raney 1960](https://doi.org/10.1090/s0002-9947-1960-0114765-9), *Functional Composition Patterns and Power Series Reversion*; [Dvoretzky & Motzkin 1947](https://doi.org/10.1215/s0012-7094-47-01423-3), *A problem of arrangements*; [Stanley 2015](https://doi.org/10.1017/cbo9781139871495), *Catalan Numbers*; [Kreweras 1972](https://doi.org/10.1016/0012-365x(72)90041-6), *Sur les partitions non croisées d'un cycle*; [Sleator, Tarjan & Thurston 1988](https://doi.org/10.1090/s0894-0347-1988-0928904-4), *Rotation distance, triangulations, and hyperbolic geometry*; [Associahedra, Tamari Lattices and Relate 2012](https://doi.org/10.1007/978-3-0348-0405-9), *Associahedra, Tamari Lattices and Related Structures: Tamari Memorial Festschrift*


### 2-3 Finger Trees and Amortized Deque and Concatenation Complexity

`PaperLib.Data.Tree.FingerTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Tree/FingerTree.lean) · 67 public theorems · 27 definitions · 860 lines

This module formalizes purely functional 2-3 finger trees (Hinze and Paterson 2006, in Claessen's simplified formulation 2020) via polymorphic recursion in Lean 4, proves their list model specifications for `cons`, `snoc`, `glue`, and `append`, and establishes constant amortized time for `cons` and `snoc` together with logarithmic amortized time for `glue` and `append` using the digit-danger potential function. All theorems are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.FingerDigit`: prefix/suffix buffer holding one, two, or three elements, with `toList` and `danger` (`0` for safe two-element digits, `1` for one- or three-element digits).
- `PaperLib.FingerNode`: internal 2-3 branch node (`pair` or `triple`), with `toList`, `listToList`, and `ofList` grouping lists of length `≠ 1` into 2-3 nodes (with alias `ofListAux`).
- `PaperLib.FingerTree`: polymorphically recursive 2-3 finger tree (`nil`, `unit`, `more`), with list model `toList`, size `size`, potential `potential`, end insertions `cons` and `snoc`, concatenation `glue` and `append`, and recursive step-cost functions `consCost`, `snocCost`, `foldrCost`, `foldlCost`, `glueCost`, and `appendCost`.
- `PaperLib.FingerTree.DequeOp`: insertion-only double-ended queue operation (`cons` or `snoc`; deletion operations are not included), with execution `applyDequeOps` and total step cost `dequeOpsCost`.

**Main results**

- `PaperLib.FingerNode.length_ofList_eq`, `PaperLib.FingerNode.length_ofList_cases`, `PaperLib.FingerNode.listToList_ofList_of_ne_one`: grouping `n ≠ 1` elements yields exactly `⌊(n + 2) / 3⌋` nodes (in particular `1` to `3` nodes for `2 ≤ n ≤ 9`) and flattens back to the original list.
- `PaperLib.FingerTree.toList_cons`, `PaperLib.FingerTree.toList_snoc`, `PaperLib.FingerTree.toList_glue`, `PaperLib.FingerTree.toList_append`: functional correctness of `cons`, `snoc`, `glue`, and `append` with respect to list semantics.
- `PaperLib.FingerTree.cons_amortized_le`, `PaperLib.FingerTree.snoc_amortized_le`, `PaperLib.FingerTree.foldrCost_cons_amortized_le`, `PaperLib.FingerTree.foldlCost_snoc_amortized_le`, `PaperLib.FingerTree.dequeOpsCost_nil_le`: `cons` and `snoc` each have amortized cost at most `3`, so any sequence of `m` end insertions starting from `nil` runs in at most `3 * m` steps.
- `PaperLib.FingerTree.glue_amortized_le_min`, `PaperLib.FingerTree.glue_amortized_le`, `PaperLib.FingerTree.append_amortized_le_min`, `PaperLib.FingerTree.append_amortized_le`: concatenating finger trees `q₁` and `q₂` (with up to `3` middle elements) has amortized cost at most `Nat.log 2 (max (min |q₁| |q₂|) 1) + 14`, and in particular at most `Nat.log 2 (max (|q₁| + |q₂|) 2) + 14`.

**Literature-linked results**

- *theorem, close match* — Theorems and structural identities for 2-3 Finger Trees and Amortized Deque and Concatenation Complexity. (67 declarations; Tarjan 1985; Cormen, Leiserson, Rivest & Stein 2009)

**Sources**: Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*; [Tarjan 1985](https://doi.org/10.1137/0606031), *Amortized Computational Complexity*


### Infinite Full Trees, Branches, Moore Regularity, and Descriptive-Tree Bridges

`PaperLib.Data.Tree.FullTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Tree/FullTree.lean) · 59 public theorems · 15 definitions · 615 lines

This module develops foundational theory for infinite `D`-ary trees over an alphabet `α : Type u`, together with a bridge to Mathlib's `Descriptive.tree`:

- **Infinite branches and finite prefixes (`Data.Branch`, `Data.Branch.prefix`, `Data.Branch.prepend`)**: infinite sequences `ℕ → Fin D` with initial segments `List.ofFn (fun i : Fin n ↦ π i)`, prefix-take, monotonicity, and finite-word prepending APIs.
- **Full trees, subtrees, and infinitely often occurring labels (`Data.FullTree`, `Data.FullTree.subtree`, `Data.FullTree.infOften`)**: total `List (Fin D) → α` trees, subtree shifts `u ↦ fun v ↦ t (u ++ v)`, and the set of labels visited infinitely often along a branch, including pigeonhole nonemptiness over finite alphabets (`Data.FullTree.infOften_nonempty_of_finite`).
- **Regular trees and Moore-machine equivalence (`Data.FullTree.IsRegular`, `Data.FullTree.isRegular_iff_exists_moore`)**: characterization of trees with finitely many distinct subtrees via finite-state Moore machines, plus an explicit non-vacuity separation witness on `Data.FullTree 2 Bool` (`Data.FullTree.exists_regular_and_not_regular`).
- **Descriptive-tree domain bridge (`Descriptive.Tree.IsSiblingClosed`, `Descriptive.Tree.IsTotal`, `Data.InfiniteTree`)**: total and sibling-closed `Descriptive.tree (Fin D)` domains, labeled infinite trees `Data.InfiniteTree D α`, embeddings from `Data.FullTree`, and branch existence.

**Main declarations**

- `Data.Branch`, `Data.Branch.prefix`, `Data.Branch.prepend`: infinite `D`-ary branches, prefixes, and prepending.
- `Data.FullTree`, `Data.FullTree.subtree`, `Data.FullTree.infOften`, `Data.FullTree.infOften_nonempty_of_finite`: full `D`-ary trees, subtrees, and infinitely often occurring branch labels.
- `Data.FullTree.IsRegular`, `Data.FullTree.isRegular_iff_exists_moore`, `Data.FullTree.exists_regular_and_not_regular`: regular infinite trees, Moore-machine equivalence, and regular/non-regular separation witness.
- `Descriptive.Tree.IsSiblingClosed`, `Descriptive.Tree.IsTotal`, `Data.InfiniteTree`, `Data.InfiniteTree.ofFullTree`, `Data.InfiniteTree.IsBranch`, `Data.InfiniteTree.exists_isBranch`: `Descriptive.tree` domain conditions and labeled infinite trees.

**Sources**: [Rabin 1969](https://doi.org/10.1090/s0002-9947-1969-0246760-1), *Decidability of second-order theories and automata on infinite trees*; [Thomas 1990](https://doi.org/10.1016/b978-0-444-88074-1.50009-3), *Automata on Infinite Objects*; [Rabin 1972](https://doi.org/10.1090/cbms/013), *Automata on Infinite Objects and Church's Problem*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical descriptive set theory*


### Spatial $k$-$d$ Trees and Hyperplane-Pruning Range Search

`PaperLib.Data.Tree.KDTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Tree/KDTree.lean) · 18 public theorems · 8 definitions · 494 lines

This module develops universe-polymorphic spatial $k$-$d$ trees (`Data.SpatialKDTree`) over arbitrary index types `α : Type u` with point coordinates in `EuclideanSpace ℝ (Fin m)`:

- **Carrier and `BinaryTree` embedding**: `Data.SpatialKDTree`, `Data.SpatialKDTree.toBinaryTree`, `Data.SpatialKDTree.toBinaryTree_injective`, `Data.SpatialKDTree.indices`, and `Data.SpatialKDTree.height`.
- **Spatial partition invariant and range search**: `Data.SpatialKDTree.IsValid`, `Data.kdRangeSearch`, and exact hyperplane-pruning correctness (`Data.mem_kdRangeSearch_iff`).
- **Balanced recursive median-split construction**: `Data.buildKDTree`, permutation invariance (`Data.buildKDTree_perm`, `Data.mem_buildKDTree_indices`), partition validity (`Data.buildKDTree_isValid`), and the logarithmic height bound `(buildKDTree pts idxs).height ≤ Nat.clog 2 idxs.length` (`Data.buildKDTree_height_le`).
- **Non-vacuity witness**: `Data.spatialKDTree_nonvacuous` on four distinct points in `ℝ^2`.

**Public declarations** (extracted from source; the module docstring lists none)

`SpatialKDTree`, `SpatialKDTree.toBinaryTree`, `SpatialKDTree.toBinaryTree_leaf`, `SpatialKDTree.toBinaryTree_split`, `SpatialKDTree.toBinaryTree_injective`, `SpatialKDTree.indices`, `SpatialKDTree.indices_leaf`, `SpatialKDTree.indices_split`, `SpatialKDTree.height`, `SpatialKDTree.height_def`, `SpatialKDTree.height_leaf`, `SpatialKDTree.height_split`, `SpatialKDTree.IsValid`, `SpatialKDTree.isValid_leaf`, `SpatialKDTree.isValid_split`, `kdRangeSearch`, `kdRangeSearch_leaf`, `kdRangeSearch_split`, `mem_kdRangeSearch_iff`, `buildKDTree`, `buildKDTree_perm`, `mem_buildKDTree_indices`, `buildKDTree_isValid`, `buildKDTree_height_le`, `spatialKDTree_nonvacuous`

**Sources**: [Friedman, Bentley & Finkel 1977](https://doi.org/10.1145/355744.355745), *An Algorithm for Finding Best Matches in Logarithmic Expected Time*; [de Berg, van Kreveld, Overmars & Schwarzkopf 2000](https://openalex.org/W180909918), *Computational Geometry: Algorithms and Applications*


### Signed Ternary Trees, Couples, and Abelian-Group Decorations

`PaperLib.Data.Tree.SignedTernaryTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Tree/SignedTernaryTree.lean) · 138 public theorems · 42 definitions · 1,451 lines

Combinatorics and algebraic decoration theory of rooted signed ternary trees, couples of opposite-sign ternary trees equipped with opposite-sign leaf pairings, paired and saturated trees, and wave-vector (abelian-group) decorations. Every result is proved under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`) with universe-polymorphic decoration values in an arbitrary additive commutative group `{A : Type*} [AddCommGroup A]`.

**Main declarations**

- `SignedTernaryTree.TernaryTree`, `TernaryTree.order`, `TernaryTree.leafCount`, `TernaryTree.nodeCount`, `TernaryTree.leafCount_eq`, `TernaryTree.nodeCount_eq`, `TernaryTree.nodeCount_eq_order_add_leafCount`: rooted ternary trees and count identities.
- `SignedTernaryTree.BranchNode`, `SignedTernaryTree.LeafNode`, `SignedTernaryTree.Node`, `card_branchNode`, `card_leafNode`, `card_node`, `rootNode`, `leftChild`, `midChild`, `rightChild`, `IsChild`, `IsDescendant`: concrete finite node families and child structure.
- `SignedTernaryTree.SignedTree`, `SignedTree.conj`, `branchSign`, `leafSign`, `nodeSign`, `nodeSign_leftChild`, `nodeSign_midChild`, `nodeSign_rightChild`, `signedLeafBalance`, `signFactor`, `signFactor_conj`: sign propagation, leaf balance, and complex phase factors.
- `SignedTernaryTree.Couple`, `coupleLeafSign`, `Couple.order`, `Couple.diag`, `Couple.trivial`, `Couple.conj`, `Couple.signFactor`, `Couple.card_parts`, `Couple.signFactor_conj`, `SignedTernaryTree.PairedTree`, `PairedTree.IsSaturated`: couples and paired/saturated trees.
- `SignedTernaryTree.evalTreeDecoration`, `IsTreeDecoration`, `isTreeDecoration_iff_eq_evalTreeDecoration`, `treeDecorationEquivLeafVal`, `rootVal_eq_signed_sum_leaves`, `IsCoupleDecoration`, `IsCoupleDecoration.root_eq`: abelian-group decorations and root equality on couples.
- `SignedTernaryTree.orderOneTree`, `miniCouple11`, `exists_nonzero_decoration_miniCouple11`, `saturatedOrderOneTree`, `saturatedOrderOneTree_isSaturated`, `not_exists_pairing_single_tree`: positive and negative witnesses.

**Sources**: [Deng & Hani 2021](https://doi.org/10.1017/fmp.2021.6), *On the derivation of the wave kinetic equation for NLS*; [Deng & Hani 2023](https://doi.org/10.1007/s00222-023-01189-2), *Full derivation of the wave kinetic equation*


### Monotone Prefix Search and $O(\log n)$ Structural Split for Augmented 2-3 Trees

`PaperLib.Data.Tree.TwoThreeSplit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Tree/TwoThreeSplit.lean) · 28 public theorems · 7 definitions · 957 lines

This module builds on `PaperLib.Data.Tree.TwoThreeTree` to formalize $O(\log n)$ worst-case monotone prefix search, suffix-discarding prefix extraction, and full structural two-way splitting over any monoid-augmented balanced 2-3 tree (`Data.TwoThreeTree`). All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `Data.TwoThreeTree.findPrefixIdx`, `Data.TwoThreeTree.searchPrefixWithVisits`, `Data.TwoThreeTree.searchPrefix`: specification index and $O(\log n)$ spine search for monotone prefix summaries.
- `Data.TwoThreeTree.takePrefixWithVisits`, `Data.TwoThreeTree.takePrefix`: $O(\log n)$ structural prefix extraction discarding dominated suffixes without traversal.
- `Data.TwoThreeTree.splitWithVisits`, `Data.TwoThreeTree.split`: $O(\log n)$ structural two-way split.

**Main results**

- `Data.TwoThreeTree.findPrefixIdx_nil`, `Data.TwoThreeTree.findPrefixIdx_cons`, `Data.TwoThreeTree.findPrefixIdx_le_length`: basic properties of the specification prefix index.
- `Data.TwoThreeTree.searchPrefixWithVisits_fst_eq`, `Data.TwoThreeTree.searchPrefixWithVisits_visits_le`, `Data.TwoThreeTree.searchPrefixWithVisits_visits_le_clog`, `PaperLib.Data.TwoThreeTree.searchPrefix_eq_findPrefixIdx`: exactness and $O(\log n)$ visit bounds for prefix boundary search.
- `Data.TwoThreeTree.takePrefixWithVisits_spec`, `Data.TwoThreeTree.takePrefixWithVisits_toList`, `Data.TwoThreeTree.takePrefixWithVisits_isBalanced`, `Data.TwoThreeTree.takePrefixWithVisits_isValidCache`, `Data.TwoThreeTree.takePrefixWithVisits_visits_le`, `Data.TwoThreeTree.takePrefixWithVisits_visits_le_clog`, `PaperLib.Data.TwoThreeTree.takePrefix_toList`, `PaperLib.Data.TwoThreeTree.takePrefix_isBalanced`, `PaperLib.Data.TwoThreeTree.takePrefix_isValidCache`: correctness, balance, cache preservation, and $O(\log n)$ visit bounds for prefix extraction.
- `Data.TwoThreeTree.splitWithVisits_spec`, `Data.TwoThreeTree.splitWithVisits_fst_toList`, `Data.TwoThreeTree.splitWithVisits_snd_toList`, `Data.TwoThreeTree.splitWithVisits_isBalanced`, `Data.TwoThreeTree.splitWithVisits_isValidCache`, `Data.TwoThreeTree.splitWithVisits_visits_le`, `Data.TwoThreeTree.splitWithVisits_visits_le_clog`, `PaperLib.Data.TwoThreeTree.split_fst_toList`, `PaperLib.Data.TwoThreeTree.split_snd_toList`, `PaperLib.Data.TwoThreeTree.split_isBalanced`, `PaperLib.Data.TwoThreeTree.split_isValidCache`: correctness, balance, cache preservation, and $O(\log n)$ visit bounds for structural two-way splitting.
- `Data.TwoThreeTree.split_heightTwo_witness`: non-degenerate height-2 `Multiplicative ℕ` witness.

**Sources**: [Huddleston & Mehlhorn 1982](https://doi.org/10.1007/bf00288968), *A new data structure for representing sorted lists*; [Tarjan 1985](https://doi.org/10.1137/0606031), *Amortized Computational Complexity*


### Balanced 2-3 Trees with Cached Summaries, Spine Access, and Height-Matched Join

`PaperLib.Data.Tree.TwoThreeTree` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Tree/TwoThreeTree.lean) · 105 public theorems · 31 definitions · 1,360 lines

This module develops balanced 2-3 trees (`Data.TwoThreeTree`) over arbitrary leaf types `α : Type u` augmented with cached subtree sizes, heights, and monoid measures `μ : Type v` (`Data.TwoThreeTree.IsBalancedAt`, `Data.TwoThreeTree.IsBalanced`, `Data.TwoThreeTree.IsValidCache`), together with logarithmic structural operations:

- **Uniform height balance & space bounds**: `2 ^ h ≤ t.size`, `t.height ≤ Nat.log2 t.size`, and `t.nodeCount ≤ 2 * t.size` (`nodeCount_le_two_mul`).
- **$O(\log n)$ spine access & update**: `headLeafWithVisits`, `lastLeafWithVisits`, and `replaceLastWithVisits` descend one root-to-leaf spine in at most `t.height + 1` node visits while preserving uniform balance and cached monoid products.
- **Height-matched join & append (`joinWithVisits`, `snocWithVisits`)**: joins balanced trees in `≤ (max t₁.rank t₂.rank - min t₁.rank t₂.rank) + 2` node visits, bounds `snocWithVisits` at `≤ t.height + 2` worst-case visits, proves an amortized `O(1)` split-potential bound `splits + t'.node3Count ≤ t.node3Count + 2` (`snocWithSplits_amortized_potential`), and constructs balanced trees from lists (`ofList`).

**Main declarations**

- `Data.TwoThreeTree`, `Data.TwoThreeTree.PushResult`: augmented 2-3 tree carrier and insertion split result.
- `Data.TwoThreeTree.IsBalancedAt`, `Data.TwoThreeTree.IsBalanced`, `Data.TwoThreeTree.IsValidCache`: uniform depth-balance and cached-measure invariants.
- `Data.TwoThreeTree.IsBalanced.height_le_log2`, `Data.TwoThreeTree.IsBalanced.height_le_clog`, `Data.TwoThreeTree.IsBalanced.nodeCount_le_two_mul`: logarithmic height and linear space bounds.
- `Data.TwoThreeTree.headLeafWithVisits`, `Data.TwoThreeTree.lastLeafWithVisits`, `Data.TwoThreeTree.replaceLastWithVisits`: spine endpoints and rightmost-leaf update.
- `Data.TwoThreeTree.joinWithVisits`, `Data.TwoThreeTree.snocWithVisits`, `Data.TwoThreeTree.snocWithSplits`, `Data.TwoThreeTree.ofList`: height-matched join, append, and amortized split-potential bound.

**Sources**: [Huddleston & Mehlhorn 1982](https://doi.org/10.1007/bf00288968), *A new data structure for representing sorted lists*; [Tarjan 1985](https://doi.org/10.1137/0606031), *Amortized Computational Complexity*


