# Plactic

Area `PaperLib.Combinatorics.Plactic` of DeepMind's PaperLib: 8 modules, 365 public theorems, 63 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 30 | Plactic Bridge: Column Insertion, Left-Right Commutativity, and Trace Dominance |
| `Centralizer` | 47 | Plactic Monoid Centralizers and Stability |
| `ColumnInsertion` | 68 | Schensted Column Insertion and Row-Count Dominance |
| `DecreasingCentralizer` | 10 | Plactic Centralizers of Decreasing Words and Row-Bound Conditions |
| `Greene` | 30 | Greene's Theorem and Shape Preservation under Order Reversal |
| `Knuth` | 81 | Knuth Equivalence, the Plactic Monoid, Reversal Symmetry, and Longest Subsequences |
| `PPartition` | 37 | Labeled $(P, \omega)$-Partitions, Polynomiality, and Semistandard Young Tableaux |
| `TableauEquiv` | 62 | Row-List Equivalences for Semistandard Tableaux and the Word RSK Correspondence |

### Plactic Bridge: Column Insertion, Left-Right Commutativity, and Trace Dominance

`PaperLib.Combinatorics.Plactic.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Plactic/Basic.lean) · 30 public theorems · 1 definitions · 581 lines

This module bridges `PaperLib.Combinatorics.Plactic.Knuth` and `PaperLib.Combinatorics.Plactic.ColumnInsertion` over any `[LinearOrder α]`, proving the fundamental identities relating Schensted column insertion, row insertion, Knuth equivalence, and exact row-multiplicity tracking along bumping paths.

**Main declarations**

- **Column bumping and Knuth equivalence**: `Plactic.knuthEquiv_cons_reverse_colBump`, `Plactic.knuthEquiv_cons_colReadingWord_colInsertCols`, `Plactic.knuthEquiv_colReadingWord_rowReadingWord`.
- **Left insertion and commutativity**: `Plactic.insertionTableau_cons`, `Plactic.insertionTableau_append_left`, `Plactic.knuthEquiv_rowReadingWord_colInsert`, `Plactic.rowInsert_colInsert_comm`.
- **Word-level dominance**: `Plactic.sum_count_insertionTableau_append_singleton_le`, `Plactic.sum_count_insertionTableau_cons_ge`, `Plactic.sum_count_insertionTableau_append_right_le`, `Plactic.sum_count_insertionTableau_append_left_ge`, `Plactic.count_getD_insertionTableau_eq_of_knuthEquiv_comm`.
- **Row-insertion trace and exact bump detection**: `Plactic.rowInsertTrace`, `Plactic.rowInsertTrace_zero`, `Plactic.rowInsertTrace_succ_cons`, `Plactic.rowInsertTrace_succ`, `Plactic.rowInsertTrace_strictMono`, `Plactic.sum_count_rowInsert_lt_of_rowInsertTrace_succ`, `Plactic.le_of_mem_getD_of_rowInsertTrace_eq_some_of_no_bump`, `Plactic.rowInsertTrace_succ_eq_some_of_mem`, `Plactic.rowInsert_lt_row_of_count_eq`, `Plactic.foldl_rowInsert_lt_row_of_sum_count_eq`.
- **Concrete witnesses**: `Plactic.insertionTableau_cons_two_one_three_two`, `Plactic.rowInsert_two_colInsert_one_comm_witness`, `Plactic.rowInsertTrace_one_two_three_witness`.

**Literature-linked results**

- *theorem, close match* — Proves Knuth equivalence of row and column reading words, commutativity of row and column insertion, and shape-duality identities for insertion tableaux. (30 declarations; Knuth 1970; Schensted 1961; Greene 1974)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Greene 1974](https://doi.org/10.1016/0001-8708(74)90031-0), *An extension of Schensted's theorem*


### Plactic Monoid Centralizers and Stability

`PaperLib.Combinatorics.Plactic.Centralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Plactic/Centralizer.lean) · 47 public theorems · 12 definitions · 1,243 lines

Flags: 1 formalization caveat · states conjecture(s)

This module defines word powers, plactic centralizers, stability (`K`-stability, stability, strong stability), packed words over `ℕ+`, centralizer enumeration invariants, and the three associated open conjectures, together with foundational characterizations from Sagan--Wilson (2025):

- **Centralizers and powers**: `Plactic.wordPow`, `Plactic.centralizer`, `Plactic.mem_centralizer_iff_placticMonoid`, `Plactic.centralizer_subset_wordPow`.
- **Stability and packed words**: `Plactic.IsKStable`, `Plactic.IsStable`, `Plactic.IsStronglyStable`, `Plactic.IsPacked`, `Plactic.centralizerCard`, `Plactic.packedCentralizerOneCard`.
- **Open conjectures**: `Plactic.SaganWilsonStabilityConjecture`, `Plactic.MPackedStableConjecture`, `Plactic.LogConcavePackedCentralizerConjecture`.
- **Sagan--Wilson (2025) singleton characterizations**: `Plactic.mem_centralizer_wordPow_singleton_iff`, `Plactic.mem_centralizer_singleton_iff_forall_col`, `Plactic.stronglyStable_singleton`, `Plactic.greeneIncEnding`, `Plactic.mem_centralizer_one_iff_forall_row0`, `Plactic.mem_centralizer_one_iff_greeneInc`.

**Public declarations** (extracted from source; the module docstring lists none)

`wordPow`, `wordPow_def`, `wordPow_zero`, `wordPow_succ`, `wordPow_one`, `wordPow_succ_right`, `wordPow_add`, `wordPow_mul`, `length_wordPow`, `mem_wordPow`, `wordPow_singleton`, `count_wordPow`, `wordPow_map`, `placticMonoid_mk_wordPow`, `centralizer`, `centralizer_def`, `mem_centralizer_iff`, `mem_centralizer_iff_insertionTableau`, `mem_centralizer_iff_placticMonoid`, `centralizer_eq_of_knuthEquiv`, `mem_centralizer_self`, `mem_centralizer_wordPow_self`, `centralizer_subset_wordPow`, `IsKStable`, `isKStable_def`, `isKStable_iff`, `IsStable`, `isStable_def`, `isStable_iff`, `IsStronglyStable`, `isStronglyStable_def`, `isStronglyStable_iff`, `IsStronglyStable.isKStable`, `IsStronglyStable.isStable`, `IsKStable.isStable`, `IsPacked`, `isPacked_def`, `isPacked_iff`, `centralizerCard`, `centralizerCard_def` …

**Literature-linked results**

- *conjecture, close match* — Formulates the open plactic-centralizer stability conjecture asserting that every finite word over the positive integers stabilizes under sufficiently high word powers in the plactic monoid. (1 declaration; Knuth 1970; Cain, Gray & Malheiro 2014; Novelli 2000)
- *conjecture, close match* — Formulates the open packed-word stability conjecture asserting that every m-packed word over the positive integers is m-stable with respect to plactic centralizers. (1 declaration; Knuth 1970; Cain, Gray & Malheiro 2014; Novelli 2000)
- *conjecture, close match* — Formulates the open log-concavity conjecture for the enumerative sequence counting length-n k-packed words in the plactic centralizer of a single-letter word. (1 declaration; Knuth 1970; Cain, Gray & Malheiro 2014; Novelli 2000)
- *theorem, close match* — Proves basic algebraic closure, power containment, packed-word properties, and tableau-shape constraints for plactic centralizers. (47 declarations; Knuth 1970; Cain, Gray & Malheiro 2014; Greene 1974)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Cain, Gray & Malheiro 2014](https://doi.org/10.1016/j.jalgebra.2014.09.037), *Finite Gröbner–Shirshov bases for Plactic algebras and biautomatic structures for Plactic monoids*; [Greene 1974](https://doi.org/10.1016/0001-8708(74)90031-0), *An extension of Schensted's theorem*; [Novelli 2000](https://doi.org/10.1016/s0012-365x(99)00270-8), *On the hypoplactic monoid*


### Schensted Column Insertion and Row-Count Dominance

`PaperLib.Combinatorics.Plactic.ColumnInsertion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Plactic/ColumnInsertion.lean) · 68 public theorems · 7 definitions · 1,423 lines

This module develops Schensted column insertion (left insertion `x → T`) on semistandard Young tableaux together with the transpose bridge between row-list and column-list tableau encodings, the column reading word identity, and partial-sum dominance inequalities for letter multiplicities across rows under both row insertion and column insertion.

**Main declarations**

- `Plactic.colBump`: local column-bumping step replacing the first entry weakly greater than `x` in a column (or appending `x` when all entries are strictly smaller).
- `List.IsColLeft`, `List.IsTableauCols`: column-list encoding of a semistandard tableau (nonempty strictly increasing columns with weakly decreasing lengths and weakly increasing rows).
- `Plactic.transposeTableau`: matrix transpose of Ferrers-shaped lists of rows or columns, giving mutual inverses between `List.IsTableauRows` and `List.IsTableauCols`.
- `Plactic.colInsertCols`, `Plactic.colInsert`: Schensted column insertion on column lists and on row-list tableaux, preserving semistandardness and letter content.
- `Plactic.colReadingWord`, `Plactic.robinsonSchensted_fst_colReadingWord`: bottom-to-top, left-to-right column reading word and proof that its Robinson--Schensted insertion tableau recovers `transposeTableau cols`.
- `Plactic.sum_count_rowInsert_le`, `Plactic.sum_count_colInsert_ge`: for any `b ≠ a` and cutoff `k`, row insertion `rowInsert a T` weakly decreases the count of `b` in the top `k` rows, whereas column insertion `colInsert a T` weakly increases it.

**Literature-linked results**

- *theorem, close match* — Proves well-formedness, shape preservation under transposition, reading-word properties, and bumping invariants for column insertion on semistandard tableaux. (68 declarations; Schensted 1961; Knuth 1970)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Plactic Centralizers of Decreasing Words and Row-Bound Conditions

`PaperLib.Combinatorics.Plactic.DecreasingCentralizer` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Plactic/DecreasingCentralizer.lean) · 10 public theorems · 4 definitions · 1,280 lines

This module proves the remaining two Sagan--Wilson (2025) plactic centralizer foundations needed for studying permutation powers and staircase words:

- **Row-bound condition** (`[SW:cpm, Lemma 3.3]`): `Plactic.forall_mem_row_le_of_mem_centralizer_of_sublist` and `Plactic.forall_mem_row_le_of_mem_centralizer_of_decreasingWord`, showing that if `w ∈ C(u)` and `u` has maximum `≤ m` and contains a consecutive decreasing subsequence `m, m - 1, …, m - k + 1`, then the first `k` rows of `P(w)` contain only entries `≤ m`.
- **Staircase centralizer** (`[SW:cpm, Theorem 5.3]`): `Plactic.decreasingWord` (`δ_m = [m, …, 1]`) and `Plactic.mem_centralizer_decreasingWord_iff`, proving `w ∈ C(δ_m)` iff the first `m` rows of `P(w)` contain only entries `≤ m`.

**Public declarations** (extracted from source; the module docstring lists none)

`forall_mem_row_le_of_mem_centralizer_of_sublist`, `decreasingWord`, `decreasingWord_def`, `decreasingWord_zero`, `decreasingWord_succ`, `length_decreasingWord`, `mem_decreasingWord_iff`, `forall_mem_row_le_of_mem_centralizer_of_decreasingWord`, `knuthEquiv_cons_decreasingWord`, `mem_centralizer_decreasingWord_iff`, `decreasingWord_centralizer_witness`

**Literature-linked results**

- *theorem, close match* — Proves row-entry upper bounds for words in the plactic centralizer of words containing consecutive decreasing subwords and characterizes the plactic centralizer of staircase decreasing words. (10 declarations; Knuth 1970; Schensted 1961; Cain, Gray & Malheiro 2014)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Cain, Gray & Malheiro 2014](https://doi.org/10.1016/j.jalgebra.2014.09.037), *Finite Gröbner–Shirshov bases for Plactic algebras and biautomatic structures for Plactic monoids*


### Greene's Theorem and Shape Preservation under Order Reversal

`PaperLib.Combinatorics.Plactic.Greene` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Plactic/Greene.lean) · 30 public theorems · 4 definitions · 977 lines

This module formalizes **Greene's theorem (1974)** on $k$-increasing subwords of finite words and the shape of the Robinson--Schensted insertion tableau, together with Knuth invariance of Greene's invariant and shape preservation under simultaneous word reversal and order reversal.

**Main declarations**

- `Plactic.IsKIncreasingSubword`, `Plactic.isKIncreasingSubword_def`, `Plactic.isKIncreasingSubword_iff`, `Plactic.isKIncreasingSubword_empty`, `Plactic.isKIncreasingSubword_zero_iff`: $k$-increasing subwords of a word.
- `Plactic.greeneInc`, `Plactic.greeneInc_def`, `Plactic.le_greeneInc_iff`, `Plactic.greeneInc_le_iff`, `Plactic.greeneInc_zero`, `Plactic.greeneInc_nil`: Greene's $k$-increasing invariant and its extremal characterization.
- `Plactic.greeneInc_knuth_acb`, `Plactic.greeneInc_knuth_bac`: Knuth invariance of `greeneInc`.
- `Plactic.greeneInc_rowBump`, `Plactic.greeneInc_rowInsert`, `Plactic.greeneInc_eq_greeneInc_robinsonSchensted`, `Plactic.greeneInc_tableauReadingWord`: reduction to the insertion-tableau reading word and exact tableau evaluation.
- `Plactic.greeneInc_eq_sum_rowLen`: **Greene's theorem**.
- `Plactic.greeneInc_one`, `Plactic.greeneInc_reverse_map_of_strictAntiOn`, `Plactic.length_getD_robinsonSchensted_reverse_map`, `Plactic.map_length_robinsonSchensted_reverse_map`, `Plactic.greeneInc_map_of_strictMonoOn`: Schensted's $k = 1$ theorem, shape preservation under simultaneous word and order reversal, and order-preserving map invariance.
- `Plactic.robinsonSchensted_fst_three_one_two_one_four`, `Plactic.greeneInc_three_one_two_one_four_one`, `Plactic.greeneInc_three_one_two_one_four_two`, `Plactic.map_length_robinsonSchensted_reverse_complement_witness`: concrete witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves Knuth invariance of Greene's k-increasing subword invariant, Greene's theorem equating it to the partial row-length sums of the Schensted insertion tableau, and reversal duality. (30 declarations; Greene 1974; Schensted 1961; Knuth 1970)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Greene 1974](https://doi.org/10.1016/0001-8708(74)90031-0), *An extension of Schensted's theorem*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*


### Knuth Equivalence, the Plactic Monoid, Reversal Symmetry, and Longest Subsequences

`PaperLib.Combinatorics.Plactic.Knuth` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Plactic/Knuth.lean) · 81 public theorems · 12 definitions · 1,423 lines

This module develops Knuth equivalence over an arbitrary `[LinearOrder α]`, the plactic monoid `Plactic.PlacticMonoid α`, row reading words of semistandard tableaux, **Knuth's theorem** (two words are Knuth-equivalent iff they have the same Schensted insertion tableau), word-reversal transposition symmetry, Schensted's row/column insertion commutation theorem, and Schensted's longest increasing and decreasing subsequence theorems.

**Main declarations**

- `Plactic.rowReadingWord`, `rowReadingWord_def`, `rowReadingWord_nil`, `rowReadingWord_cons`, `rowReadingWord_perm_flatten`, `mem_rowReadingWord_iff`, `count_rowReadingWord`.
- `Plactic.KnuthStep`, `Plactic.KnuthEquiv`, `KnuthStep.knuthEquiv`, `knuthEquiv_refl`, `knuthEquiv_symm`, `knuthEquiv_trans`, `KnuthEquiv.symm`, `KnuthEquiv.trans`, `knuthEquiv_equivalence`, `KnuthEquiv.append_left`, `KnuthEquiv.append_right`, `KnuthEquiv.append`, `KnuthEquiv.perm`, `KnuthEquiv.length_eq`, `KnuthEquiv.mem_iff`, `KnuthEquiv.count_eq`, `knuthStep_reverse`, `KnuthEquiv.reverse`.
- `Plactic.knuthSetoid`, `Plactic.PlacticMonoid`, `PlacticMonoid.instMonoid`, `PlacticMonoid.mk`, `PlacticMonoid.mk_nil`, `PlacticMonoid.mk_append`, `PlacticMonoid.mk_eq_mk_iff`.
- `Plactic.insertionTableau`, `insertionTableau_def`, `insertionTableau_nil`, `insertionTableau_append_singleton`, `insertionTableau_append`, `isTableauRows_insertionTableau`, `flatten_insertionTableau_perm`.
- `Plactic.rowBump_knuthEquiv`, `Plactic.knuthEquiv_rowReadingWord_rowInsert`, `Plactic.knuthEquiv_rowReadingWord_insertionTableau`, `Plactic.foldl_rowInsert_eq_cons_of_isRowAbove`, `Plactic.insertionTableau_rowReadingWord`.
- `Plactic.knuthEquiv_imp_insertionTableau_eq`, `Plactic.knuthEquiv_iff_insertionTableau_eq`, `Plactic.PlacticMonoid.toInsertionTableau`, `Plactic.PlacticMonoid.equivTableauRows`.
- `Plactic.insertionTableau_map_of_strictMono`, `Plactic.knuthEquiv_map_iff_of_strictMono`, `Plactic.PlacticMonoid.map`, `Plactic.knuthEquiv_one_three_two`, `Plactic.not_knuthEquiv_one_two_two_one`.
- `Plactic.insertionTableau_reverse_rowReadingWord`, `Plactic.insertionTableau_reverse`: reversal of row reading words and duplicate-free words transposes the insertion tableau.
- `RobinsonSchensted.robinsonSchensted_reverse_fst`, `RobinsonSchensted.robinsonSchensted_cons_fst`, `RobinsonSchensted.rowInsert_colInsert_comm`, `RobinsonSchensted.exists_sortedGT_sublist_length_iff`, `Equiv.Perm.exists_sortedLT_sublist_length_iff_le_rowLen_zero_rsk`, `Equiv.Perm.exists_sortedGT_sublist_length_iff_le_colLen_zero_rsk`: word-reversal transposition, column-insertion prefixing, Schensted row/column commutation, and longest monotone subsequence theorems.

**Literature-linked results**

- *theorem, exact match* — Proves congruence and reversal laws for Knuth equivalence, reading-word insertion inversion and transposition, Knuth's theorem classifying plactic equivalence classes, Schensted row/column insertion commutation, and longest monotone subsequence characterizations. (81 declarations; Knuth 1970; Schensted 1961)

**Sources**: [Lothaire 2002](https://doi.org/10.1017/cbo9781107326019), *Algebraic Combinatorics on Words*; [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Sagan 2001](https://doi.org/10.1007/978-1-4757-6804-6), *The Symmetric Group*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


### Labeled $(P, \omega)$-Partitions, Polynomiality, and Semistandard Young Tableaux

`PaperLib.Combinatorics.Plactic.PPartition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Plactic/PPartition.lean) · 37 public theorems · 13 definitions · 980 lines

Flags: 1 formalization caveat

This module develops **Stanley's general labeled $(P, \omega)$-partition theorem** for an arbitrary partial order `P` and arbitrary bijection `ω : P ≃ Fin n` (without assuming `ω` is a natural labeling), proves rationality of its generating series and explicit polynomiality of the count, and applies the theory to semistandard Young tableaux of bounded alphabet.

**Main declarations**

- `Order.IsPPartition`, `Order.BoundedPPartition`, `Order.pPartitionCount`, `Order.pPartitionSeries`: labeled $(P, \omega)$-partitions, bounded counts $\Omega_{P, \omega}(m)$, and generating series $\sum_{m \ge 0} \Omega_{P, \omega}(m) X^m$.
- `Order.boundedPPartitionEquivSigmaCompatible`, `Order.pPartitionCount_eq_sum_choose`, `Order.one_sub_X_pow_mul_pPartitionSeries_eq_posetEulerianPoly`: Stanley's bijection onto $\sigma$-compatible pairs over $\sigma \in \mathcal{L}(P, \omega)$, binomial formula, and Eulerian identity $(1 - X)^{n + 1} \sum_{m \ge 0} \Omega_{P, \omega}(m) X^m = W_{P, \omega}(X)$.
- `Order.jordanHolderSet_nonempty`, `Order.pPartitionPoly`, `Order.pPartitionPoly_eval_nat`, `Order.natDegree_pPartitionPoly`, `Order.leadingCoeff_pPartitionPoly`, `Order.leadingCoeff_pPartitionPoly_pos`: nonemptiness of $\mathcal{L}(P, \omega)$ and the explicit degree-$n$ rational polynomial `Order.pPartitionPoly P ω`.
- `YoungDiagram.rowRightToLeftLabeling`, `YoungDiagram.boundedSSYTEquivBoundedPPartition`, `YoungDiagram.card_boundedSSYT_eq_pPartitionCount`, `YoungDiagram.card_boundedSSYT_eq_pPartitionPoly`, `YoungDiagram.shiftedSSYTEquivBoundedSSYT`, `YoungDiagram.card_boundedSSYT_ofPartition_ones`: right-to-left row labeling of Young diagrams, bijection with `TauCeti.BoundedSSYT (m + 1) μ`, shifted-alphabet bijection, and single-column count $\binom{m}{k}$.
- `Order.pPartitionCount_fin_two_swap`, `YoungDiagram.pPartitionCount_two_one`: concrete witnesses on `Fin 2` with `Equiv.swap 0 1` and on the `(2, 1)` Young diagram.

**Literature-linked results**

- *theorem, close match* — Proves Stanley's Jordan–Hölder linear-extension decomposition for arbitrary poset labelings, rationality of the (P, omega)-partition series, and tableau enumerative specializations. (37 declarations; Stanley 1972; Serrano 2010)

**Sources**: [Stanley 1997](https://doi.org/10.1017/cbo9780511805967), *Enumerative Combinatorics*; [Stanley & Fomin 1999](https://doi.org/10.1017/cbo9780511609589), *Enumerative Combinatorics*; [Stanley 1972](https://doi.org/10.1090/memo/0119), *Ordered structures and partitions*; [Serrano 2010](https://doi.org/10.1007/s00209-009-0573-0), *The shifted plactic monoid*


### Row-List Equivalences for Semistandard Tableaux and the Word RSK Correspondence

`PaperLib.Combinatorics.Plactic.TableauEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Combinatorics/Plactic/TableauEquiv.lean) · 62 public theorems · 10 definitions · 975 lines

Flags: 2 formalization caveats

This module establishes the canonical equivalence between Mathlib's cell-function representation `SemistandardYoungTableau μ` and `TauCeti`'s row-list representation `{rows : List (List ℕ) // rows.IsTableauRows}`, combining it with `Plactic.robinsonSchenstedEquiv` and `Plactic.StandardYoungTableau.latticeWordEquiv` to package the Robinson--Schensted--Knuth correspondence on words `List ℕ` as a bijection onto pairs of a semistandard insertion tableau and a standard recording tableau of common shape.

**Main declarations**

- `SemistandardYoungTableau.toRows`: enumerates the entries of a semistandard Young tableau row by row from top to bottom and left to right, together with length, cell-lookup, row-count, content, and flattening-membership lemmas (`length_toRows`, `map_length_toRows`, `getElem_toRows`, `length_getD_toRows`, `getElem?_getD_toRows`, `isTableauRows_toRows`, `toRows_injective`, `countP_lt_getD_toRows`, `count_getD_toRows`, `count_flatten_toRows`, `mem_flatten_toRows_iff`, `forall_mem_flatten_toRows_iff`).
- `SemistandardYoungTableau.ofRowsOfShape`, `SemistandardYoungTableau.ofRows`: decode a valid row list into a `SemistandardYoungTableau` of prescribed or inferred Young diagram shape.
- `SemistandardYoungTableau.rowsEquiv`, `SemistandardYoungTableau.sigmaRowsEquiv`: fixed-shape and shape-summed equivalences between `SemistandardYoungTableau` and `List.IsTableauRows` row lists.
- `SemistandardYoungTableau.finite_of_bounded`, `SemistandardYoungTableau.finite_cells_forall`: finiteness of semistandard tableaux whose cell entries satisfy a bounded or finite predicate on `ℕ`, deduced from `Plactic.finite_boundedSSYT`.
- `Plactic.wordRSKEquiv`, `Plactic.wordRSKLengthEquiv`: canonical bijections from words `List ℕ` (respectively words of fixed length `n`) to `(μ, SemistandardYoungTableau μ, StandardYoungTableau μ)` (respectively indexed by `μ : n.Partition`), preserving insertion rows, recording row words, content, and entry predicates.
- `Plactic.wordRSKPredEquiv`, `Plactic.card_words_of_tableau_pred`, `Plactic.card_words_Icc_of_tableau_pred`, `Plactic.card_words_lt_of_tableau_pred`, `Plactic.card_words_mem_finset_of_tableau_pred`: RSK enumeration identities decomposing the count of length-`n` words over a bounded alphabet whose insertion tableau satisfies a predicate `Φ` as `∑ μ : n.Partition, Nat.card {P // ... ∧ Φ μ P} * standardCount (YoungDiagram.ofPartition μ)`.
- `Plactic.robinsonSchensted_two_one_two`, `Plactic.wordRSKEquiv_two_one_two`: concrete RSK evaluation and non-vacuity witnesses on `w = [2, 1, 2]`.

**Literature-linked results**

- *theorem, close match* — Proves row-length, content, cell-lookup, and bijection laws packaging the Robinson–Schensted–Knuth correspondence between finite words and pairs of semistandard and standard Young tableaux. (59 declarations; Knuth 1970; Schensted 1961)

**Sources**: [Fulton 1996](https://doi.org/10.1017/cbo9780511626241), *Young Tableaux*; [Macdonald 1995](https://doi.org/10.1093/oso/9780198534891.001.0001), *Symmetric Functions and Hall Polynomials*; [Knuth 1970](https://doi.org/10.2140/pjm.1970.34.709), *Permutations, matrices, and generalized Young tableaux*; [Schensted 1961](https://doi.org/10.4153/cjm-1961-015-3), *Longest Increasing and Decreasing Subsequences*


