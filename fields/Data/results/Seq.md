# Seq

Area `PaperLib.Data.Seq` of DeepMind's PaperLib: 4 modules, 267 public theorems, 52 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DelayWeakBisim` | 117 | Capretta's Delay Monad, Weak Bisimilarity, and Elgot–Goncharov Guarded Iteration |
| `LazySeqMetric` | 58 | Prefix Domain and Baire Ultrametric on Potentially Infinite Sequences |
| `SeqFairMerge` | 49 | Guarded Fixed Points, Fair Interleaving, and Metric-vs-Scott Duality on `Stream'.Seq` |
| `SeqPrefixDomain` | 43 | Prefix Algebraic `ω`-CPO, Guarded Unfold, and Fair Diagonal Merge on Partial Sequences |

### Capretta's Delay Monad, Weak Bisimilarity, and Elgot–Goncharov Guarded Iteration

`PaperLib.Data.Seq.DelayWeakBisim` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Seq/DelayWeakBisim.lean) · 117 public theorems · 32 definitions · 1,292 lines

This module develops Capretta's coinductive delay monad `DelayComputation` directly as Mathlib's `Computation`, establishes its equivalence with `Option`-stepped `Stream'.Seq` sequences, connects strong bisimilarity (`Computation.IsBisimulation`) to equality, develops operational termination-sensitive weak bisimilarity (`WeakDelayBisim`), proves it coincides with `Computation.Equiv` (`~`) as an equivalence and bind congruence, and constructs Elgot–Goncharov guarded iteration (`guardedFeedback`) with unfolding, strong uniqueness, naturality, and sharpness witnesses under standard Lean axioms.

**Main declarations**

- `PaperLib.Data.Seq.DelayWeakBisim.DelayComputation`, `now`, `later`, `laterN`, `never`, `step`, `corec`, `map`, `bind`, `delayComputationEquivSum`: delay operations and coalgebraic isomorphism directly over `Computation`.
- `PaperLib.Data.Seq.DelayWeakBisim.IsDelaySeq`, `DelaySeq`, `delayComputationEquivSeq`: isomorphism between `Computation` and `Option`-stepped `Stream'.Seq` sequences.
- `PaperLib.Data.Seq.DelayWeakBisim.IsStrongDelayBisim`, `StrongDelayBisim`, `strongDelayBisim_iff_eq`: coinductive strong bisimilarity via `Computation.IsBisimulation` and strong monad laws.
- `PaperLib.Data.Seq.DelayWeakBisim.ConvergesTo`, `IsWeakDelayBisim`, `WeakDelayBisim`, `weakDelayBisim_iff_convergesTo`, `weakDelayBisim_iff_equiv`, `weakDelayBisim_isEquivalence_bindCongr`: termination-sensitive weak bisimilarity, coincidence with `Computation.Equiv`, equivalence, and Kleisli-bind congruence.
- `PaperLib.Data.Seq.DelayWeakBisim.IsGuardedStep`, `guardedFeedback`, `guardedFeedback_unfold`, `guardedFeedback_uniqueUpToStrongBisim`, `guardedFeedback_map`, `guardedFeedback_bind`, `guardedFeedback_uniform`, `guardedFeedback_weakDelayBisim_congr`: Elgot–Goncharov guarded iteration, naturality, and weak-bisimilarity congruence.

**Sources**: [Capretta 2005](https://doi.org/10.2168/lmcs-1(2:1)2005), *General Recursion via Coinductive Types*; [Altenkirch, Danielsson & Kraus 2016](https://doi.org/10.48550/arxiv.1610.09254), *Partiality, Revisited: The Partiality Monad as a Quotient Inductive-Inductive Type*; [Goncharov, Schröder, Rauch & Jakob 2018](https://doi.org/10.23638/lmcs-14(3:10)2018), *Unguarded Recursion on Coinductive Resumptions*; [Bloom & Ésik 1993](https://doi.org/10.1007/978-3-642-78034-9), *Iteration Theories*


### Prefix Domain and Baire Ultrametric on Potentially Infinite Sequences

`PaperLib.Data.Seq.LazySeqMetric` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Seq/LazySeqMetric.lean) · 58 public theorems · 11 definitions · 1,070 lines

This module develops both the order-theoretic (Scott domain) and metric-topological (complete Baire ultrametric) structures on `Stream'.Seq α`, the type of finite or countably infinite sequences over an arbitrary alphabet `α : Type u`, formalized under standard Lean axioms.

**Main results**

- **Prefix partial order, directed completeness, and algebraicity**:
- `PaperLib.Data.Seq.SeqPrefixLE` and `PaperLib.Data.Seq.seqPrefixOrder`: the explicit prefix partial order on `Stream'.Seq α` (`s ⊑ t` iff every defined entry of `s` is preserved at the same index in `t`).
- `PaperLib.Data.Seq.seqDirectedSup`, `PaperLib.Data.Seq.seqPrefixOrder_dcpo`, `PaperLib.Data.Seq.seqPrefixOrderOmegaCPO`, and `PaperLib.Data.Seq.get_ωSup_seqPrefixOrderOmegaCPO_eq_some_iff`: directed completeness (every nonempty directed family has an explicit least upper bound) and the induced `ω`-cpo structure with its entrywise `ωSup` characterization.
- `PaperLib.Data.Seq.seqTrunc`, `PaperLib.Data.Seq.isLUB_range_seqTrunc`, and `PaperLib.Data.Seq.isCompactElement_seqPrefixOrder_iff_terminates`: every sequence is the directed supremum of its finite truncations, and the domain-theoretic compact elements are precisely the terminating (finite) sequences `Stream'.Seq.ofList l`.
- **First-disagreement `2⁻ⁿ` Baire ultrametric, diagonal limit, and compactness**:
- `PaperLib.Data.Seq.seqFirstDiffDist` and `PaperLib.Data.Seq.seqFirstDiffMetricSpace`: the `2⁻ⁿ` Baire ultrametric measuring the least index of disagreement between two sequences.
- `PaperLib.Data.Seq.seqCauchyDiagonalLimit`, `PaperLib.Data.Seq.tendsto_seqCauchyDiagonalLimit`, and `PaperLib.Data.Seq.seqFirstDiff_completeUltrametric`: explicit diagonal-limit construction proving that `seqFirstDiffMetricSpace α` is a complete ultrametric space.
- `PaperLib.Data.Seq.seqFirstDiff_compactSpace_of_finite` and `PaperLib.Data.Seq.seqFirstDiff_exists_subseq_tendsto_of_finite`: total boundedness via length-bounded finite truncations yields compactness and a sequential-compactness (König-type) extraction theorem whenever `[Finite α]`.
- **Guarded sequence transformers and Banach fixed points**:
- `PaperLib.Data.Seq.IsGuardedSeqMap`, `PaperLib.Data.Seq.isGuardedSeqMap_contractingWith`, and `PaperLib.Data.Seq.exists_unique_fixedPoint_of_isGuardedSeqMap`: every `k`-guarded map (`k ≥ 1`) is a `2⁻ᵏ`-contraction and hence admits a unique fixed point to which all orbit iterates converge.
- **Non-vacuity witnesses**:
- `Stream'.Seq.cons a` is `1`-guarded with unique fixed point `Stream'.Seq.ofStream (Stream'.const a)`.
- `Stream'.Seq.ofList [a]` is compact, whereas `Stream'.Seq.ofStream (Stream'.const a)` is non-compact and strictly above every finite truncation.
- All order and metric structures are provided as explicit definitions rather than global instances on `Stream'.Seq α`, avoiding global instance pollution.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical descriptive set theory*; [America & Rutten 1989](https://doi.org/10.1016/0022-0000(89)90027-5), *Solving reflexive domain equations in a category of complete metric spaces*; [Matthews 1994](https://doi.org/10.1111/j.1749-6632.1994.tb44144.x), *Partial Metric Topology*


### Guarded Fixed Points, Fair Interleaving, and Metric-vs-Scott Duality on `Stream'.Seq`

`PaperLib.Data.Seq.SeqFairMerge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Seq/SeqFairMerge.lean) · 49 public theorems · 6 definitions · 1,124 lines

This module develops guarded productivity, coinductive fair interleaving, coinductive filtering, and the metric-versus-Scott continuity duality on potentially infinite lazy sequences `Stream'.Seq α`, extending `PaperLib.Data.Seq.seqFirstDiffMetricSpace` and `PaperLib.Data.Seq.seqPrefixOrderOmegaCPO` from `PaperLib.Data.Seq.LazySeqMetric` under standard Lean axioms.

**Main definitions**

- `PaperLib.Data.Seq.guardedSeqMapFix`: the unique Banach fixed point of a `1`-guarded self-map on `Stream'.Seq α`.
- `PaperLib.Data.Seq.fairInterleave`: coinductive fair interleaving of two lazy sequences via `Stream'.Seq.corec`.
- `PaperLib.Data.Seq.seqFilter`: coinductive filtering of a lazy sequence by a boolean predicate.
- `PaperLib.Data.Seq.seqPrefixTakeChain`: the `ω`-chain of finite truncations approximating a sequence in the prefix order.

**Main results**

- **Prefix-ball characterization, spherical completeness, and compactness**: `PaperLib.Data.Seq.take_eq_take_iff_forall_get`, `PaperLib.Data.Seq.seqFirstDiffDist_le_pow_iff_take`, `PaperLib.Data.Seq.seqFirstDiffMetricSpace_sphericallyCompleteSpace`, `PaperLib.Data.Seq.seqFirstDiffMetricSpace_nested_closedBall_nonempty`, `PaperLib.Data.Seq.seqFirstDiffMetricSpace_seqCompactSpace`, `PaperLib.Data.Seq.lazySeq_prefixMetric_completeBounded`, and the infinite-alphabet sharpness result `PaperLib.Data.Seq.not_compactSpace_seq_nat`.
- **1-guarded productivity and Banach fixed points**: `PaperLib.Data.Seq.isGuardedSeqMap_one_iff_take`, `PaperLib.Data.Seq.isGuardedSeqMap_one_iff_contractingWith`, `PaperLib.Data.Seq.guardedSeqMapFix_eq`, `PaperLib.Data.Seq.guardedSeqMapFix_unique`, `PaperLib.Data.Seq.seqFirstDiffDist_iterate_guardedSeqMapFix_le`, `PaperLib.Data.Seq.take_iterate_guardedSeqMapFix`, `PaperLib.Data.Seq.tendsto_iterate_guardedSeqMapFix`, `PaperLib.Data.Seq.guardedContraction_banachUniqueSeqFix`, `PaperLib.Data.Seq.guardedSeqMapFix_cons`, `PaperLib.Data.Seq.not_isGuardedSeqMap_tail`, and `PaperLib.Data.Seq.tail_exists_two_fixedPoints`.
- **Coinductive fair interleaving**: `PaperLib.Data.Seq.fairInterleave_nil_nil`, `PaperLib.Data.Seq.fairInterleave_nil_cons`, `PaperLib.Data.Seq.fairInterleave_get_left`, `PaperLib.Data.Seq.fairInterleave_get_right`, `PaperLib.Data.Seq.mem_fairInterleave_iff`, `PaperLib.Data.Seq.terminates_fairInterleave_iff`, `PaperLib.Data.Seq.toList_fairInterleave_perm`, `PaperLib.Data.Seq.length_fairInterleave`, `PaperLib.Data.Seq.length'_fairInterleave`, `PaperLib.Data.Seq.count_toList_fairInterleave`, and `PaperLib.Data.Seq.fairInterleave_preservesMembership_count`.
- **Coinductive filtering, chain compactness, and metric-vs-Scott duality**: `PaperLib.Data.Seq.mem_seqFilter_iff`, `PaperLib.Data.Seq.terminates_seqFilter_iff`, `PaperLib.Data.Seq.toList_seqFilter`, `PaperLib.Data.Seq.seq_eq_omegaSup_seqPrefixTakeChain`, `PaperLib.Data.Seq.isCompactElement_seqPrefixOrder_iff_forall_chain`, `PaperLib.Data.Seq.omegaScottContinuous_seqFilter`, `PaperLib.Data.Seq.not_continuousAt_seqFilter_const_false`, `PaperLib.Data.Seq.lipschitzWith_one_fairInterleave_left`, `PaperLib.Data.Seq.continuous_fairInterleave_left`, `PaperLib.Data.Seq.omegaScottContinuous_fairInterleave_nil`, and `PaperLib.Data.Seq.not_omegaScottContinuous_fairInterleave_left`.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Matthews 1994](https://doi.org/10.1111/j.1749-6632.1994.tb44144.x), *Partial Metric Topology*; [America & Rutten 1989](https://doi.org/10.1016/0022-0000(89)90027-5), *Solving reflexive domain equations in a category of complete metric spaces*; [Kechris 1995](https://doi.org/10.1007/978-1-4612-4190-4), *Classical descriptive set theory*


### Prefix Algebraic `ω`-CPO, Guarded Unfold, and Fair Diagonal Merge on Partial Sequences

`PaperLib.Data.Seq.SeqPrefixDomain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Seq/SeqPrefixDomain.lean) · 43 public theorems · 3 definitions · 820 lines

This module extends the canonical prefix domain structures `PaperLib.Data.Seq.{SeqPrefixLE, seqPrefixOrder, seqDirectedSup, seqPrefixOrderOmegaCPO, seqTrunc}` from `PaperLib.Data.Seq.LazySeqMetric` on `Stream'.Seq α` (potentially infinite lazy sequences). It develops concatenation indexing and suffix-extension characterizations of `SeqPrefixLE`, bridges the prefix domain to `Order.IsDirectedComplete`, `Order.IsOmegaCpo`, and `Order.IsAlgebraicPreorder` using the upstream `IsCompactElement` characterization, proves Scott and `ω`-Scott continuity of `map`, right-argument `append`, finite prefix truncation `seqTrunc`, and guarded corecursive unfolds (with Kleene least and unique fixed-point semantics for `Stream'.Seq.corec`), and constructs the countable Cantor fair diagonalization merge. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.Data.Seq.seqPrefixLE_tail`, `seqPrefixLE_drop`, `get?_append_ofList`, `get?_append_of_terminates`, `seqPrefixLE_append_right`, `append_eq_left_of_not_terminates`, `seqPrefixLE_iff_exists_append`, `seqPrefixLE_ofList_left_iff_forall_get?`, `seqPrefixLE_ofList_left_iff_take`, `take_prefix_take_of_seqPrefixLE`: suffix-extension, concatenation indexing, and finite-prefix characterizations extending `SeqPrefixLE`.
- `PaperLib.Data.Seq.isBot_nil_seqPrefixOrder`, `isMax_seqPrefixOrder_iff_not_terminates`, `isDirectedComplete_seqPrefixOrder`, `isOmegaCpo_seqPrefixOrder`: bottom/maximal characterization and `Order.IsDirectedComplete`/`Order.IsOmegaCpo` bridge on `seqPrefixOrder`.
- `PaperLib.Data.Seq.isAlgebraicPreorder_seqPrefixOrder`, `seq_prefixOrder_algebraicOmegaCpo_compact`: algebraicity and bundled domain-theoretic characterization building on the upstream `IsCompactElement` API.
- `PaperLib.Data.Seq.scottContinuous_seqMap`, `scottContinuous_seqAppend_right`, `not_monotone_seqAppend_left`, `scottContinuous_seqTrunc`: Scott and `ω`-Scott continuity of `map`, right-argument `append`, and `seqTrunc n`, plus non-monotonicity of left `append`.
- `PaperLib.Data.Seq.seqCorecStepF`, `seqCorecStepF_of_none`, `seqCorecStepF_of_some`, `scottContinuous_seqCorecStepF`, `iterate_seqCorecStepF_nil_eq_seqTrunc`, `isLeast_and_unique_fixedPt_seqCorecStepF`: Scott-continuous guarded unfold operator and Kleene least/unique fixed-point theorem for `corec`.
- `PaperLib.Data.Seq.seqFairDiagonalMerge`, `mem_seqFairDiagonalMerge_iff`, `terminates_seqFairDiagonalMerge_iff`, `seq_fairDiagonalMerge_cantorCompleteness`: countable Cantor fair diagonalization merge packing all defined entries without premature `none` holes.

**Sources**: [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; Handbook of logic in computer science. V 1994, *Handbook of logic in computer science. Vol. 3: Semantic structures*


