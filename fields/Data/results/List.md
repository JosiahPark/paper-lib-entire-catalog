# List

Area `PaperLib.Data.List` of DeepMind's PaperLib: 3 modules, 113 public theorems, 12 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `IndexShuffleBridge` | 67 | Bridge Between Index Shuffling, Order Statistics, and Interval Spacings |
| `LexOrder` | 24 | Common-Prefix Lexicographical Comparison and Big-Endian Radix Evaluation |
| `Shuffle` | 22 | Index-Based Word and Tuple Shuffling |

### Bridge Between Index Shuffling, Order Statistics, and Interval Spacings

`PaperLib.Data.List.IndexShuffleBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/List/IndexShuffleBridge.lean) · 67 public theorems · 6 definitions · 1,056 lines

This module bridges `PaperLib.List.indexShuffleAux` and `PaperLib.List.indexShuffle` (`PaperLib.Data.List.Shuffle`) with `TauCeti.orderStatistic` (`TauCeti.Data.Fin.Tuple.OrderStatistic`) and `TauCeti.tupleSpacings` / `TauCeti.sum_Iic_tupleSpacings` / `TauCeti.sum_tupleSpacings` (`TauCeti.Data.Fin.Tuple.Spacing`), using only standard Lean axioms.

**Main Declarations**

- `PaperLib.Data.List.indexShuffleAuxTuple`, `PaperLib.Data.List.indexShuffleTuple`: tuple-level lifts of index shuffles.
- `PaperLib.Data.List.mergeShuffleIndicesAux`, `PaperLib.Data.List.mergeShuffleIndices`: canonical sorted-merge index set.
- `PaperLib.Data.List.orderStatisticSpacings`: order-statistic spacings within `[lo, hi]`.
- `PaperLib.Data.List.indexShuffle_sortedLists_orderStatistic`: sorted-list order statistics of `(PaperLib.List.indexShuffle I a b).get` equal entries of `a.merge b (· ≤ ·)`.
- `PaperLib.Data.List.indexShuffle_permInvariant_spacingSum`: shuffle-permutation invariance of order-statistic spacings and prefix/full telescoping range sums.

**Sources**: [David & Nagaraja 2003](https://doi.org/10.1002/0471722162), *Order Statistics*; Knuth 1997, *The Art of Computer Programming, Volume 1: Fundamental Algorithms*


### Common-Prefix Lexicographical Comparison and Big-Endian Radix Evaluation

`PaperLib.Data.List.LexOrder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/List/LexOrder.lean) · 24 public theorems · 3 definitions · 491 lines

This module develops strict common-prefix lexicographical comparison on arbitrary lists (`PaperLib.Data.List.lexLtBy`), its fast computable specialization to lists of natural numbers (`PaperLib.Data.List.lexLt`), and big-endian positional radix-`b` evaluation on `List ℕ` (`PaperLib.Data.List.radixValBE`).

**Main definitions**

- `PaperLib.Data.List.lexLtBy`: strict common-prefix lexicographical comparison parameterized by Boolean strict-order and equality predicates.
- `PaperLib.Data.List.lexLt`: direct computable specialization for `List ℕ`.
- `PaperLib.Data.List.radixValBE`: big-endian positional radix-`b` evaluation on `List ℕ`.

**Main results**

- `PaperLib.Data.List.lexLtBy_nil_left`, `PaperLib.Data.List.lexLtBy_nil_right`, `PaperLib.Data.List.lexLtBy_cons_cons`: defining equations for `lexLtBy`.
- `PaperLib.Data.List.lexLtBy_of_take`, `PaperLib.Data.List.lexLtBy_of_first_diff`, `PaperLib.Data.List.lexLtBy_iff_exists_first_diff`: prefix monotonicity, first-difference sufficiency, and first-difference characterization up to `min a.length b.length`.
- `PaperLib.Data.List.lexLtBy_irrefl`, `PaperLib.Data.List.lexLtBy_asymm`, `PaperLib.Data.List.lexLtBy_trans`: strict partial order laws for `lexLtBy`.
- `PaperLib.Data.List.lexLt_nil_left`, `PaperLib.Data.List.lexLt_nil_right`, `PaperLib.Data.List.lexLt_cons_cons`, `PaperLib.Data.List.lexLt_eq_lexLtBy`: defining equations for `lexLt` and equivalence with `lexLtBy`.
- `PaperLib.Data.List.lexLt_of_take`, `PaperLib.Data.List.lexLt_of_first_diff`, `PaperLib.Data.List.lexLt_iff_exists_first_diff`: prefix monotonicity, first-difference sufficiency, and first-difference characterization for `lexLt`.
- `PaperLib.Data.List.lexLt_irrefl`, `PaperLib.Data.List.lexLt_asymm`, `PaperLib.Data.List.lexLt_trans`: strict partial order laws for `lexLt`.
- `PaperLib.Data.List.radixValBE_nil`, `PaperLib.Data.List.radixValBE_cons`, `PaperLib.Data.List.radixValBE_append`, `PaperLib.Data.List.radixValBE_lt`, `PaperLib.Data.List.lexLt_iff_radixValBE_lt`: positional range bound `< b ^ xs.length` and order equivalence between `lexLt` and `radixValBE`.

**Sources**: Graham, Knuth & Patashnik 1994, *Concrete Mathematics: A Foundation for Computer Science*; [Lothaire 1997](https://doi.org/10.1017/cbo9780511566097), *Combinatorics on Words*


### Index-Based Word and Tuple Shuffling

`PaperLib.Data.List.Shuffle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/List/Shuffle.lean) · 22 public theorems · 3 definitions · 736 lines

This module defines the $I$-shuffling operation `PaperLib.List.indexShuffle` on finite lists (representing finite tuples) and its lift `PaperLib.Set.indexShuffle` to sets of tuples. Given two lists `a, b : List α` of lengths `n` and `m` and a finite subset `I : Finset ℕ` of 1-based output positions (`I ⊆ Finset.Icc 1 (n + m)` with `I.card = n`), `PaperLib.List.indexShuffle I a b` produces the merged list of length `n + m` whose `(k + 1)`-st element (`k < n + m`) is drawn in order from `a` if `k + 1 ∈ I` and from `b` if `k + 1 ∉ I`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.List.indexShuffleAux`, `PaperLib.List.indexShuffle`: computable 1-based index-guided shuffling of two lists.
- `PaperLib.Set.indexShuffle`: pointwise lift of `I`-shuffling to sets of tuples.

**Main results**

- `PaperLib.List.length_indexShuffle`, `PaperLib.List.indexShuffle_perm_append`, `PaperLib.List.mem_indexShuffle_iff`, `PaperLib.List.indexShuffle_map`, `PaperLib.List.indexShuffle_inj`: unconditional length, permutation, membership, `List.map` naturality, and fixed-length injectivity properties.
- `PaperLib.List.getElem_indexShuffle_of_mem`, `PaperLib.List.getElem_indexShuffle_of_notMem`, `PaperLib.List.getElem_indexShuffle`, `PaperLib.List.card_Icc_succ_inter_sub_one`, `PaperLib.List.card_Icc_succ_sdiff_sub_one`: exact 0-based and 1-based positional characterizations under `I ⊆ Finset.Icc 1 (a.length + b.length)` and `I.card = a.length`.
- `PaperLib.Set.mem_indexShuffle_iff`: membership characterization for `PaperLib.Set.indexShuffle`.

**Sources**: [Lothaire 1997](https://doi.org/10.1017/cbo9780511566097), *Combinatorics on Words*; Stanley 2012, *Enumerative Combinatorics, Volume 1*


