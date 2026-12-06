# Set

Area `PaperLib.Data.Set` of DeepMind's PaperLib: 4 modules, 155 public theorems, 15 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BirthIndex` | 38 | First-Appearance Birth Levels and Disjointification of Set Sequences |
| `DoubleCounting` | 24 | Fiber Decompositions, Bipartite Double Counting, and Level-Set Sums |
| `SoftSet` | 30 | Soft Sets and Extended Operations |
| `TransfiniteLimit` | 63 | Transfinite Set Limits and Monotone-Antitone Convergence |

### First-Appearance Birth Levels and Disjointification of Set Sequences

`PaperLib.Data.Set.BirthIndex` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Set/BirthIndex.lean) · 38 public theorems · 2 definitions · 369 lines

Given a sequence of sets `S : ℕ → Set α`, every element `x` of the countable union `⋃ k, S k` possesses a unique earliest index at which it enters the sequence. Stratifying `⋃ k, S k` by this first-appearance stage decomposes the union into the pairwise disjoint layers `{x | PaperLib.Set.IsBornAt S n x} = disjointed S n` while preserving all finite partial unions `⋃ n ≤ N, S n`.

**Main definitions**

- `PaperLib.Set.IsBornAt`: predicate stating that `x` first appears in a set sequence `S : ℕ → Set α` at index `n`.
- `PaperLib.Set.birthIndex`: least index `k : ℕ` with `x ∈ S k` when `x ∈ ⋃ k, S k`, and `0` otherwise.

**Main results**

- `PaperLib.Set.IsBornAt.eq_of_isBornAt`, `PaperLib.Set.isBornAt_birthIndex`, `PaperLib.Set.isBornAt_birthIndex_of_mem_iUnion`, `PaperLib.Set.birthIndex_le`, `PaperLib.Set.notMem_of_lt_birthIndex`, `PaperLib.Set.IsBornAt.birthIndex_eq`, `PaperLib.Set.existsUnique_isBornAt_iff_mem_iUnion`: uniqueness, existence, and minimality of the birth level.
- `PaperLib.Set.isBornAt_iff_mem_iUnion_and_birthIndex_eq`, `PaperLib.Set.birthIndex_eq_iff_of_ne_zero`, `PaperLib.Set.birthIndex_eq_zero_iff`, `PaperLib.Set.birthIndex_le_birthIndex_of_subset`, `PaperLib.Set.exists_subset_birthIndex_lt`: exact value characterizations, antitonicity, and sharpness witness for the union-membership guard of `PaperLib.Set.birthIndex`.
- `PaperLib.Set.setOf_isBornAt_eq_disjointed`, `PaperLib.Set.isBornAt_succ_iff_of_monotone`, `PaperLib.Set.pairwiseDisjoint_setOf_isBornAt`, `PaperLib.Set.biUnion_le_setOf_isBornAt`, `PaperLib.Set.iUnion_setOf_isBornAt`, `PaperLib.Set.eq_setOf_isBornAt_of_pairwiseDisjoint_biUnion_le`: identification with `disjointed`, layer decompositions of finite and countable unions, and uniqueness of the disjointification sequence.

**Sources**: [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*; Enderton 1977, *Elements of Set Theory*


### Fiber Decompositions, Bipartite Double Counting, and Level-Set Sums

`PaperLib.Data.Set.DoubleCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Set/DoubleCounting.lean) · 24 public theorems · 0 definitions · 393 lines

This module develops domain-agnostic fiber cardinality decompositions, uniform fiber bounds with equality rigidity, bipartite incidence double-counting identities and degree inequalities, and level-set cardinality and `AddCommMonoid`-weighted sum decompositions for finite sets via `Set.ncard`, `Finset.sum`, and `finsum` (`∑ᶠ`).

**Main results**

- `PaperLib.Set.ncard_eq_sum_ncard_fiber`, `PaperLib.Set.ncard_eq_finsum_ncard_fiber`, `PaperLib.Set.ncard_eq_mul_of_ncard_fiber_eq`, `PaperLib.Set.mul_le_ncard_of_le_ncard_fiber`, `PaperLib.Set.ncard_eq_mul_iff_ncard_fiber_eq_of_ge`, `PaperLib.Set.ncard_le_mul_of_ncard_fiber_le`, `PaperLib.Set.ncard_eq_mul_iff_ncard_fiber_eq_of_le`: fiber-sum decompositions of `Set.ncard`, uniform lower and upper fiber bounds, and equality characterizations.
- `PaperLib.Set.finsum_finsum_rel_eq`, `PaperLib.Set.sum_ncard_rel_eq_sum_ncard_rel`, `PaperLib.Set.finsum_ncard_rel_eq_finsum_ncard_rel`, `PaperLib.Set.ncard_mul_le_ncard_mul_of_rel`, `PaperLib.Set.ncard_mul_lt_ncard_mul_of_lt_of_le_rel`, `PaperLib.Set.ncard_mul_eq_ncard_mul_of_rel`, `PaperLib.Set.ncard_mul_not_lt_of_empty_rel`: weighted and unweighted bipartite double counting, degree bounds, and sharpness.
- `PaperLib.Set.sum_fiber_eq_ncard_nsmul`, `PaperLib.Set.sum_fiber_eq_ncard_mul`, `PaperLib.Set.sum_eq_sum_ncard_fiber_nsmul`, `PaperLib.Set.sum_eq_sum_ncard_fiber_mul`, `PaperLib.Set.ncard_add_ncard_of_dichotomy`, `PaperLib.Set.sum_eq_nsmul_add_nsmul_of_dichotomy`, `PaperLib.Set.sum_eq_of_dichotomy`, `PaperLib.Set.ncard_add_ncard_add_ncard_of_trichotomy`, `PaperLib.Set.sum_eq_nsmul_add_nsmul_add_nsmul_of_trichotomy`, `PaperLib.Set.sum_eq_of_trichotomy`: level-set cardinality and weighted-sum decompositions, including dichotomy and trichotomy specializations.

**Sources**: Aigner & Ziegler 1998, *Proofs from THE BOOK*; [Jukna 2011](https://doi.org/10.1007/978-3-642-17364-6), *Extremal Combinatorics: With Applications in Computer Science*; [Aigner 1997](https://doi.org/10.1007/978-3-642-59101-3), *Combinatorial theory*


### Soft Sets and Extended Operations

`PaperLib.Data.Set.SoftSet` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Set/SoftSet.lean) · 30 public theorems · 8 definitions · 380 lines

This module defines Molodtsov's soft sets (`PaperLib.Set.SoftSet U E`) over a universe `U` and parameter carrier `E` as pairs consisting of a parameter subset `domain : Set E` and an approximation map `approx : domain → Set U`, together with evaluation (`PaperLib.Set.SoftSet.eval`), the null soft set (`PaperLib.Set.SoftSet.null`), the absolute soft set (`PaperLib.Set.SoftSet.absolute`), domain restriction (`PaperLib.Set.SoftSet.restrict`), and the extended intersection (`PaperLib.Set.SoftSet.extInter`) of Ali–Feng–Liu–Min–Shabir. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Set.SoftSet`: a soft set `(F, A)` over universe `U : Type u` with parameter subset `domain : Set E` (`E : Type v`) and mapping `approx : domain → Set U`.
- `PaperLib.Set.SoftSet.eval`: parameterwise evaluation of a soft set.
- `PaperLib.Set.SoftSet.null`, `PaperLib.Set.SoftSet.IsNull`: the null soft set `(∅, A)` assigning `∅` to every parameter `e ∈ A`, and its characterizing predicate.
- `PaperLib.Set.SoftSet.absolute`, `PaperLib.Set.SoftSet.IsAbsolute`: the absolute soft set `(U, A)` assigning `Set.univ` to every `e ∈ A`, and its characterizing predicate.
- `PaperLib.Set.SoftSet.restrict`: projection/restriction `(F, A)^{\downarrow B}` to a subset `B ⊆ A`.
- `PaperLib.Set.SoftSet.extInter`: extended intersection `(F, A) \sqcap_\varepsilon (G, B)` on `A ∪ B`.

**Main results**

- `PaperLib.Set.SoftSet.ext`, `PaperLib.Set.SoftSet.eq_iff`: extensionality and equality characterization for soft sets.
- `PaperLib.Set.SoftSet.isNull_iff`, `PaperLib.Set.SoftSet.isAbsolute_iff`: characterizations of null and absolute soft sets.
- `PaperLib.Set.SoftSet.restrict_self`, `PaperLib.Set.SoftSet.restrict_restrict`, `PaperLib.Set.SoftSet.restrict_absolute`: functoriality and invariance of restriction.
- `PaperLib.Set.SoftSet.extInter_comm`, `PaperLib.Set.SoftSet.extInter_assoc`, `PaperLib.Set.SoftSet.absolute_extInter`, `PaperLib.Set.SoftSet.extInter_absolute`: commutativity, associativity, and neutral elements for extended intersection.
- `PaperLib.Set.SoftSet.restrict_extInter`, `PaperLib.Set.SoftSet.restrict_extInter_left`, `PaperLib.Set.SoftSet.extInter_restrict`: distributivity and idempotency relating restriction and extended intersection.

**Sources**: [Molodtsov 1999](https://doi.org/10.1016/s0898-1221(99)00056-5), *Soft set theory—First results*; [Ali, Feng, Liu et al. 2009](https://doi.org/10.1016/j.camwa.2008.11.009), *On some new operations in soft set theory*


### Transfinite Set Limits and Monotone-Antitone Convergence

`PaperLib.Data.Set.TransfiniteLimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Data/Set/TransfiniteLimit.lean) · 63 public theorems · 5 definitions · 793 lines

This module develops lower and upper transfinite set limits (`PaperLib.Set.transfiniteLimInf`, `PaperLib.Set.transfiniteLimSup`), transfinite set convergence (`PaperLib.Set.IsTransfiniteLimit`, `PaperLib.Set.HasTransfiniteLimit`, `PaperLib.Set.transfiniteLimit`), minimal-index boundary behavior, immediate predecessor (`CovBy`) successor limits, Boolean algebra closure, convergence of families decomposing into an increasing part and a decreasing part, finite-subset stabilization, concrete convergence and parity-alternating non-convergence examples on `WithTop ℕ`, and compatibility with `Filter.liminf` and `Filter.limsup` along `Filter.atTop`.

**Main definitions**

- `PaperLib.Set.transfiniteLimInf`: lower transfinite set limit `⋃ b < a, ⋂ c ∈ Set.Ico b a, E c` over a preordered index type.
- `PaperLib.Set.transfiniteLimSup`: upper transfinite set limit `⋂ b < a, ⋃ c ∈ Set.Ico b a, E c` over a preordered index type.
- `PaperLib.Set.IsTransfiniteLimit`: pointwise tail convergence predicate of a family `E` to `L` below `a`.
- `PaperLib.Set.HasTransfiniteLimit`: existence predicate for a transfinite set limit of `E` at `a`.
- `PaperLib.Set.transfiniteLimit`: canonical transfinite set limit operator (defined as `PaperLib.Set.transfiniteLimInf`).

**Main results**

- `PaperLib.Set.transfiniteLimInf_eq_iUnion_biInter_Ioo`, `PaperLib.Set.transfiniteLimSup_eq_iInter_biUnion_Ioo`, `PaperLib.Set.isTransfiniteLimit_iff_subset_limInf_and_limSup_subset`, `PaperLib.Set.transfiniteLimInf_subset_transfiniteLimSup`, `PaperLib.Set.isTransfiniteLimit_iff_eq_limInf_and_limSup`, `PaperLib.Set.IsTransfiniteLimit.unique`: order-theoretic characterizations and uniqueness.
- `PaperLib.Set.transfiniteLimInf_eq_empty_of_forall_not_lt`, `PaperLib.Set.transfiniteLimSup_eq_univ_of_forall_not_lt`, `PaperLib.Set.not_hasTransfiniteLimit_of_forall_not_lt`: minimal-index boundary guards.
- `PaperLib.Set.transfiniteLimInf_eq_of_covBy`, `PaperLib.Set.transfiniteLimSup_eq_of_covBy`, `PaperLib.Set.isTransfiniteLimit_of_covBy`, `PaperLib.Set.transfiniteLimit_eq_of_covBy`: immediate-predecessor successor limits.
- `PaperLib.Set.IsTransfiniteLimit.compl`, `PaperLib.Set.IsTransfiniteLimit.union`, `PaperLib.Set.IsTransfiniteLimit.inter`, `PaperLib.Set.IsTransfiniteLimit.sdiff`: Boolean algebra closure of transfinite set limits.
- `PaperLib.Set.isTransfiniteLimit_union_iUnion_iInter_of_monotone_antitone`, `PaperLib.Set.hasTransfiniteLimit_of_monotone_antitone`, `PaperLib.Set.transfiniteLimit_eq_union_iUnion_iInter_of_monotone_antitone`, `PaperLib.Set.isTransfiniteLimit_iUnion_of_monotone`, `PaperLib.Set.isTransfiniteLimit_iInter_of_antitone`: convergence of decomposed increasing and decreasing families.
- `PaperLib.Set.IsTransfiniteLimit.eventually_subset_of_finite`, `PaperLib.Set.IsTransfiniteLimit.eventually_disjoint_of_finite`: finite-subset stabilization.
- `PaperLib.Set.transfiniteLimInf_withTop_eq_liminf_atTop`, `PaperLib.Set.transfiniteLimSup_withTop_eq_limsup_atTop`, `PaperLib.Set.iUnion_biInter_Ioi_eq_liminf_atTop`, `PaperLib.Set.iInter_biUnion_Ioi_eq_limsup_atTop`, `PaperLib.Set.transfiniteLimInf_eq_liminf_atTop_Iio`, `PaperLib.Set.transfiniteLimSup_eq_limsup_atTop_Iio`: bridges to `Filter.liminf` and `Filter.limsup` along `Filter.atTop`.

**Sources**: [Halmos 1950](https://doi.org/10.1007/978-1-4684-9440-2), *Measure Theory*


