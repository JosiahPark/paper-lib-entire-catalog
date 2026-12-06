# Special Matching

Area `PaperLib.Order.SpecialMatching` of DeepMind's PaperLib: 2 modules, 131 public theorems, 24 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 95 | Special Matchings, Thin Posets, and Max-Flipclasses |
| `Extension` | 36 | Extensions of Bounded Graded Posets by Maximal Partial Special Matchings |

### Special Matchings, Thin Posets, and Max-Flipclasses

`PaperLib.Order.SpecialMatching.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/SpecialMatching/Basic.lean) · 95 public theorems · 11 definitions · 1,003 lines

This module develops foundational order-theoretic infrastructure for special matchings of partially ordered sets, partial and maximal partial special matchings on upper sets, thin graded posets, and flip equivalence of maximal chains.

**Main declarations**

- `Order.reflTransGen_covBy_of_le_of_locallyFinite`, `Order.reflTransGen_covBy_of_le_of_gradeOrder`: every order relation `x ≤ y` in a locally finite or `ℕ`-graded poset is connected by a finite covering chain.
- `Order.IsSaturatedChain`, `Order.IsMaximalChain`: saturated covering chains between two endpoints and maximal chains from `⊥` to `⊤`.
- `Order.IsSpecialMatching`: involutive covering matchings satisfying `x ⋖ y → M x ≠ y → M x ≤ M y`, with transport along `OrderIso`, `OrderDual` duality, and graded cover-preservation lemmas.
- `Order.IsSpecialMatching.map_le_of_reflTransGen_covBy`, `Order.IsSpecialMatching.le_map_of_reflTransGen_covBy`, `Order.IsSpecialMatching.restrict_Ici`, `Order.IsSpecialMatching.restrict_Iic`, `Order.IsSpecialMatching.restrict_Icc`, `Order.IsSpecialMatching.isUpperSet_inter_preimage`: lifting and restriction lemmas for special matchings.
- `Order.IsPartialSpecialMatching`, `Order.IsMaximalPartialSpecialMatching`: partial special matchings defined on upper sets and their maximality.
- `Order.IsThinPoset`: graded posets in which every rank-two interval has cardinality `4`.
- `Order.ChainFlipStep`, `Order.ChainFlipEquiv`, `Order.HasUniqueMaxFlipClass`, `Order.HasUniqueIntervalMaxFlipClass`: flip steps on saturated chains and unique max-flipclasses.
- Concrete nontrivial witnesses on `Bool`, `Bool × Bool`, and `Fin 3`.

**Literature-linked results**

- *theorem, exact match* — Restriction of special matchings to closed intervals, unique complement intervals in thin posets, and Bool x Bool witnesses. (6 declarations; Brenti, Caselli & Marietti 2005; Brenti 2004)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter groups*; [Brenti 2004](https://doi.org/10.1016/j.ejc.2003.10.011), *The intersection cohomology of Schubert varieties is a combinatorial invariant*; [Brenti, Caselli & Marietti 2005](https://doi.org/10.1016/j.aim.2005.01.011), *Special matchings and Kazhdan–Lusztig polynomials*


### Extensions of Bounded Graded Posets by Maximal Partial Special Matchings

`PaperLib.Order.SpecialMatching.Extension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Order/SpecialMatching/Extension.lean) · 36 public theorems · 13 definitions · 1,433 lines

This module constructs and characterizes extensions of a bounded `ℕ`-graded poset `P` by a maximal partial special matching `(F, M)` defined on an upper set `F` of `P`.

**Main declarations**

- `Order.IsSpecialMatchingExtension`: definition of a minimal bounded `ℕ`-graded extension `(P', M', ι)` of `(P, F, M)` containing `P` as an order-embedded upper set.
- `Order.SpecialMatchingExt`: explicit carrier (`ofP x | dup x`, equivalent to `P ⊕ {x : P // x ∉ F}`) for the canonical extension, equipped with canonical `PartialOrder`, `BoundedOrder`, `LocallyFiniteOrder`, and `GradeOrder ℕ` instances (plus `GradeMinOrder ℕ` when `⊥ ∉ F`).
- `Order.SpecialMatchingExt.incl`, `Order.SpecialMatchingExt.matching`, `Order.SpecialMatchingExt.isSpecialMatching_matching`: canonical embedding and extended special matching.
- `Order.SpecialMatchingExt.covBy_ofP_ofP_iff`, `Order.SpecialMatchingExt.covBy_dup_dup_iff`, `Order.SpecialMatchingExt.covBy_dup_ofP_iff`, `Order.SpecialMatchingExt.not_covBy_ofP_dup`: exact five-case characterization of covering relations in `SpecialMatchingExt P F M hM`.
- `Order.SpecialMatchingExt.isSpecialMatchingExtension`, `Order.SpecialMatchingExt.orderIsoOfExtension`, `Order.SpecialMatchingExt.orderIsoOfExtension_unique`: existence and uniqueness of extensions.
- `Order.orderIsoSpecialMatchingExtOfCovByBot`: abstract graded poset corollary identifying any bounded `ℕ`-graded poset `Q` with `⊥ ⋖ u` and a special matching extending a maximal partial special matching on `Set.Ici u` with `SpecialMatchingExt (Set.Ici u) F M hM`.
- `Order.SpecialMatchingExt.isThinPoset`: thinness preservation under special matching extension.
- `Order.SpecialMatchingExt.hasUniqueMaxFlipClass`: preservation of unique max-flipclasses when every closed interval of `P` has a unique max-flipclass.

**Literature-linked results**

- *theorem, exact match* — Existence, structure, uniqueness up to isomorphism, thinness, and unique max-flip-class preservation for special matching extensions. (6 declarations; Brenti, Caselli & Marietti 2005)

**Sources**: [Björner & Brenti 2005](https://doi.org/10.1007/3-540-27596-7), *Combinatorics of Coxeter groups*; [Brenti, Caselli & Marietti 2005](https://doi.org/10.1016/j.aim.2005.01.011), *Special matchings and Kazhdan–Lusztig polynomials*


