# Array

Area `PaperLib.Data.Array` of DeepMind's PaperLib: 5 modules, 365 public theorems, 106 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `MultiIndexBoustroInterop/BoustrophedonRankBridge` | 56 | Interoperability Bridge: Colex Graded Multi-Index Arrays and Boustrophedon Diagonal Ranks |
| `OrderStatSpacingArrayInterop/TupleSpacingBridge` | 67 | Order Statistics, Sorted Arrays, and Tuple Spacings |
| `PersistentSliceKMP/BorderZPatience` | 78 | KMP Prefix Borders, Gusfield Z-Arrays, and Patience Sorting on Arrays |
| `SuffixArrayKasaiCartesian/SuffixKasaiCartesian` | 51 | Suffix Arrays, Kasai's Linear-Time LCP, Substring Counting, and Cartesian Tree RMQ |
| `TreeLayoutBridge` | 113 | Spatial $k$-$d$ Tree and Signed Ternary Tree Count-Layout Bridge |

### Interoperability Bridge: Colex Graded Multi-Index Arrays and Boustrophedon Diagonal Ranks

`PaperLib.Data.Array.MultiIndexBoustroInterop.BoustrophedonRankBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Array/MultiIndexBoustroInterop/BoustrophedonRankBridge.lean) · 56 public theorems · 7 definitions · 864 lines

This module unifies homogeneous exact-degree multi-index strata (`MultiIndex.DegreeEqIndex`, `MultiIndex.card_degreeEqIndex`, `MultiIndex.colexEqSimplexFinset`, `MultiIndex.colexEqRank`, `MultiIndex.gradedDegreeLeRank` from `PaperLib.Data.Fin.GradedMultiIndex`) with boustrophedon diagonal shell enumeration (`Nat.boustrophedonPair`, `Nat.boustrophedonUnpair`, `Nat.cantorDiag_boustrophedonPair` from `PaperLib.Data.Nat.BoustrophedonPairing`) via concrete `Array` layouts and cumulative hockey-stick offsets.

**Main results**

- **Stars-and-bars slice decomposition and recurrence**: `PaperLib.Data.MultiIndexTaylorSiloInterop.degreeEqFinset_succ_succ_eq_union` and `PaperLib.Data.MultiIndexTaylorSiloInterop.degreeEqFinset_starsBars_recurrence` decompose `MultiIndex.degreeEqFinset (d + 1) (k + 1)` into zero-extended degree-`(k + 1)` multi-indices and last-coordinate incremented degree-`k` multi-indices, recovering the Pascal-type recurrence for exact-degree strata.
- **Homogeneous graded multi-index arrays and hockey-stick jet offsets**: `PaperLib.Data.MultiIndexTaylorSiloInterop.gradedJetOffset` computes the cumulative offset $\sum_{i < k} \binom{d + i - 1}{i}$ (equal to $0$ at $k = 0$, $\binom{k - 1 + d}{d}$ for $k \ge 1$, and $\binom{k + 1}{2}$ for $d = 2$), `PaperLib.Data.MultiIndexTaylorSiloInterop.colexEqSimplexArray` and `PaperLib.Data.MultiIndexTaylorSiloInterop.gradedDegreeLeArray` store exact-degree and bounded-degree multi-index strata in `Array` form with `@[simp]` size identity `PaperLib.Data.MultiIndexTaylorSiloInterop.colexEqSimplex_degreeEqIndex_card_simp` and prefix truncation compatibility.
- **Bivariate shell bijection and degree-bound equivalence**: `PaperLib.Data.MultiIndexTaylorSiloInterop.bivariateDegreeEqBoustrophedonShellEquiv` establishes the canonical bijection between `MultiIndex.DegreeEqIndex 2 d` and the triangular shell interval `Finset.Ico ((d + 1).choose 2) ((d + 2).choose 2)`, complemented by the degree-bound `@[simp]` characterization `PaperLib.Data.MultiIndexTaylorSiloInterop.boustrophedonPair_unpair_degreeBound_simp` and the bounded-degree bijection `PaperLib.Data.MultiIndexTaylorSiloInterop.bivariateDegreeLeBoustrophedonEquiv`.
- **Alternating parity reversal and Chebyshev step continuity**: Proves that `Nat.boustrophedonPair` agrees identically with `MultiIndex.colexEqRank` (and `MultiIndex.gradedDegreeLeRank`) on even degree shells `d % 2 = 0` and reverses colexicographical order on odd degree shells `d % 2 = 1`, expressed both elementwise and at the `Array` level via `boustrophedonShellArray_even_eq_colexEqSimplexArray` and `boustrophedonShellArray_odd_eq_reverse_colexEqSimplexArray`, along with unit-Chebyshev step continuity on `bivariateDegreeLeBoustroArray` and concrete even/odd/Cantor-contrast witnesses.
- All results in this module are proved under standard Lean axioms.

**Sources**: Stanley 2012, *Enumerative Combinatorics, Volume 1*; Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*


### Order Statistics, Sorted Arrays, and Tuple Spacings

`PaperLib.Data.Array.OrderStatSpacingArrayInterop.TupleSpacingBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Array/OrderStatSpacingArrayInterop/TupleSpacingBridge.lean) · 67 public theorems · 11 definitions · 1,109 lines

This module bridges order statistics of finite tuples (`TauCeti.orderStatistic`), monotone and antitone tuple bijections with symmetric powers (`Tuple.monotoneEquivSym`, `Tuple.antitoneEquivMonotone`, `Tuple.antitoneEquivSym`), array-backed sorted sequences (`Array.ofFn`, `List.SortedLE`), and consecutive tuple spacings (`TauCeti.tupleSpacings`) over linearly ordered additive commutative groups.

**Main Results**

- **Order-statistic fixed points and symmetries**: `monotone_orderStatistic`, `orderStatistic_eq_self_iff_monotone`, `orderStatistic_orderStatistic`, `orderStatistic_eq_iff_exists_perm`, `orderStatistic_eq_iff_list_perm`, `orderStatistic_eq_iff_multiset_eq`, `orderStatistic_monotoneEquivSym_fixed_simp`, `orderStatistic_antitoneEquivMonotone_rev`, and monotone-map covariance theorems.
- **Array-backed sorted-multiset bijections**: `arrayOfTupleEquiv`, `monotoneEquivSortedArray`, `sortedArrayEquivSym`, `card_sortedArray_eq_choose`, and `orderStatisticArray` together with permutation invariance, monotone-map functoriality, and multiset sorting characterizations.
- **Non-negative tuple spacings and difference-encoding inversions**: `tupleSpacings_nonneg_iff`, `tupleSpacings_nonneg_telescope_simp`, `add_sum_Iic_tupleSpacings_castSucc`, `sum_Ioc_tupleSpacings_castSucc`, `tupleFromSpacings`, `monotoneIntervalEquivNonnegSpacings`, `strictMonoIntervalEquivPosSpacings`, `sortedArrayIntervalEquivNonnegSpacings`, and `symIntervalEquivNonnegSpacings`.
- **Concrete witnesses**: private non-vacuity and sharpness witnesses on `Fin 3 → ℤ`.
- All proofs use only standard Lean axioms.

**Sources**: Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


### KMP Prefix Borders, Gusfield Z-Arrays, and Patience Sorting on Arrays

`PaperLib.Data.Array.PersistentSliceKMP.BorderZPatience` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Array/PersistentSliceKMP/BorderZPatience.lean) · 78 public theorems · 35 definitions · 1,387 lines

This module formalizes functional correctness and sharp amortized comparison bounds for three canonical linear-order and discrete-alphabet array algorithms: Knuth–Morris–Pratt (KMP) prefix borders and linear-time pattern matching, Gusfield's `Z`-array and minimal period characterization, and Schensted patience sorting for longest strictly increasing subsequences and the Erdős–Szekeres theorem.

**Main declarations**

- **Knuth–Morris–Pratt (KMP) Maximal Proper Borders & Linear-Time Matching**: `PaperLib.Array.IsPrefixSuffixMatch`, `PaperLib.Array.IsBorder`, `PaperLib.Array.maxBorderLen`, `PaperLib.Array.kmpPrefixFunction`, `PaperLib.Array.kmpPrefixComparisons`, `PaperLib.Array.kmpPrefixFunction_borderMaximal`, `PaperLib.Array.kmpMatchPositions`, `PaperLib.Array.kmpSearchComparisons`, `PaperLib.Array.kmpMatchPositions_sound_complete`, and `PaperLib.Array.kmpComparisonCount_le_two_mul`.
- **Gusfield's `Z`-Array & Minimal Period Characterization**: `PaperLib.Array.arrayLcp`, `PaperLib.Array.zFunctionArray`, `PaperLib.Array.zFunctionComparisons`, `PaperLib.Array.zFunctionArray_eq_lcp`, `PaperLib.Array.zFunctionComparisons_le`, `PaperLib.Array.IsArrayPeriod`, `PaperLib.Array.minimalArrayPeriod`, `PaperLib.Array.zMinimalPeriod`, `PaperLib.Array.minimalPeriod_eq_of_zFunction`, and `PaperLib.Array.minimalArrayPeriod_eq_listMinimalPeriod`.
- **Schensted Patience Sorting, Longest Strictly Increasing Subsequence & Erdős–Szekeres**: `PaperLib.Array.IsStrictlyIncreasingSubseq`, `PaperLib.Array.IsWeaklyDecreasingSubseq`, `PaperLib.Array.longestIncreasingLen`, `PaperLib.Array.patiencePiles`, `PaperLib.Array.patienceIncreasingSubseq`, `PaperLib.Array.patienceSorting_eq_longestIncreasingLen`, and `PaperLib.Array.erdosSzekeres_monotoneSubseq`.

**Sources**: Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*; [Aldous & Diaconis 1999](https://doi.org/10.1090/s0273-0979-99-00796-x), *Longest increasing subsequences: from patience sorting to the Baik-Deift-Johansson theorem*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Erdős & Szekeres 2009](https://doi.org/10.1007/978-0-8176-4842-8_3), *A Combinatorial Problem in Geometry*


### Suffix Arrays, Kasai's Linear-Time LCP, Substring Counting, and Cartesian Tree RMQ

`PaperLib.Data.Array.SuffixArrayKasaiCartesian.SuffixKasaiCartesian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Array/SuffixArrayKasaiCartesian/SuffixKasaiCartesian.lean) · 51 public theorems · 27 definitions · 1,295 lines

This module formalizes four interconnected algorithmic and combinatorial theorems for finite arrays `a : Array α` over a linearly ordered alphabet `α : Type u` (`[LinearOrder α]`), under standard Lean axioms:

1. **Sorted Suffix Array and LCP Array (`suffixArray`, `suffixRank`, `suffixLCP`, `lcpArray`)**: Constructs the unique lexicographically sorted suffix permutation `suffixArray a` on `Fin a.size`, its inverse `suffixRank a`, the pairwise suffix longest common prefix `suffixLCP`, the adjacent sorted LCP array `lcpArray`, and proves the interval-minimum identity `suffixLCP a (suffixArray a i) (suffixArray a j) = min_{i < k ≤ j} lcpArray a k`.
2. **Kasai's Algorithm Height Invariant and Linear-Time Bound (`kasaiLCP_adjacentLowerBound_linearTime`)**: Proves Kasai's height decrement invariant `kasaiHeight a p - 1 ≤ kasaiHeight a (p + 1)` together with the telescoping linear-time bounds `∑ p, kasaiStepAdvances a p ≤ 2 * a.size` and `kasaiTotalComparisons a ≤ 3 * a.size` (as well as sharp `≤ a.size` and `≤ 2 * a.size`).
3. **Distinct Nonempty Substring Formula (`distinctSubstrings_eq_totalMinusSumLCP`)**: Defines `distinctSubstrings a` as the finite set of all nonempty contiguous substrings of `a` and proves `(distinctSubstrings a).card = a.size * (a.size + 1) / 2 - ∑ k, lcpArray a k`.
4. **Vuillemin's Cartesian Min-Heap Tree and RMQ = LCA Reduction (`cartesianTree_inorderHeap_uniqueBijection`)**: Defines `CartesianTree β` with `inorder`, `size`, `mem`, and `lca`, characterizes leftmost-min Cartesian min-heaps (`IsCartesianMinHeap`), constructs `buildCartesianTree a` and `rangeMinIdx`, and proves `∃! t, IsCartesianMinHeap a t` together with the reduction `(buildCartesianTree a).lca i j = some (rangeMinIdx a i j hij)` for all `i ≤ j`.

**Main declarations**

- `PaperLib.Data.SuffixCarrylessPost.suffixArray`
- `PaperLib.Data.SuffixCarrylessPost.kasaiLCP_adjacentLowerBound_linearTime`
- `PaperLib.Data.SuffixCarrylessPost.distinctSubstrings_eq_totalMinusSumLCP`
- `PaperLib.Data.SuffixCarrylessPost.cartesianTree_inorderHeap_uniqueBijection`

**Sources**: [Vuillemin 1980](https://doi.org/10.1145/358841.358852), *A unifying look at data structures*; Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*


### Spatial $k$-$d$ Tree and Signed Ternary Tree Count-Layout Bridge

`PaperLib.Data.Array.TreeLayoutBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Array/TreeLayoutBridge.lean) · 113 public theorems · 26 definitions · 1,164 lines

Combinatorial count identities, `BinaryTree` structural bridges, Knuth left-child right-sibling (LCRS) encodings, and $d$-ary Eytzinger flat-array layouts connecting `Data.SpatialKDTree` and `SignedTernaryTree.TernaryTree` under standard Lean axioms.

**Main Results**

- **Ternary counts**: `ternaryTree_leafEqTwoNodeAddOne_simp`, `ternaryTree_threeMulLeafCount_eq`, `ternaryTree_leafCount_eq_card_leafNode`, `ternaryTree_nodeCount_eq_card_node`, `ternaryTree_leafCount_pos`, `ternaryTree_leafCount_odd`.
- **Spatial $k$-$d$ tree counts & balance**: `kdSplitCount`, `kdLeafCount`, `kdNodeCount`, `IsLeafBounded`, `BinaryTree` transport, and `spatialKDTree_heightBalance_indexCard`.
- **Knuth LCRS bijection**: `ternaryToBinaryLeftChild`, `IsTernaryLCRS`, `binaryToTernary?`, `ternaryLCRSEquiv`, and `ternaryToBinaryLeftChild_sizePreserving`.
- **$d$-ary Eytzinger layout**: `eytzingerEquiv`, `eytzingerPathEquiv`, `kdTree_heapArrayIndex_parentChild_simp`, `kdTreeHeapSubtree`, and `ternaryNodeHeapIndex`.
- **Non-vacuity**: verified via a private joint non-vacuity witness.

**Sources**: Knuth 1997, *The Art of Computer Programming. Vol. 1: Fundamental Algorithms*; Cormen, Leiserson, Rivest & Stein 2009, *Introduction to Algorithms*


