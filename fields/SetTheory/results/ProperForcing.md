# Proper Forcing

Area `PaperLib.SetTheory.ProperForcing` of DeepMind's PaperLib: 7 modules, 399 public theorems, 84 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BooleanPosetCompletion` | 66 | Universal Boolean Completions, Isomorphism Transfer, and Forcing Fullness |
| `BooleanQuotientIteration` | 61 | Boolean Two-Step Iterations, Frobenius Projection Calculus, and Quotient Factoring |
| `GenericConditionClub/ProperPosetCCCsigmaClosedPreservation` | 88 | Proper Forcing Posets, Generic Conditions, CCC and $\sigma$-Closed Properness, and Preservation |
| `GenericConditionProper` | 45 | Generic Conditions, Club Equivalence on `[ω₁]^{≤ ℵ₀}`, and Properness Characterizations |
| `HeytingCohenForcingInterop/HeytingCohenBridge` | 65 | Heyting-Valued Boolean Quotients and Internal Cohen Forcing Bridges |
| `MartinsAxiomAxiomACountable/MartinsAxiom` | 47 | Baumgartner's Axiom A, Countable-Support Fusion, Knaster Products, and Martin's Axiom |
| `ProperIterationComposition` | 27 | Properness Transfer, `ω₁`-Preservation, and Two-Step Proper Composition |

### Universal Boolean Completions, Isomorphism Transfer, and Forcing Fullness

`PaperLib.SetTheory.ProperForcing.BooleanPosetCompletion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ProperForcing/BooleanPosetCompletion.lean) · 66 public theorems · 11 definitions · 1,067 lines

This module develops the universal theory of complete Boolean completions of forcing preorders, order-isomorphism transfer for Boolean-valued set semantics, and the Mixing Lemma and Maximum Principle (fullness) for forcing names. Every theorem is proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Forcing.IsBooleanCompletion`: Universal characterization of a dense completion map `e : P → B` from a preorder `P` into a complete Boolean algebra `B`
- `PaperLib.Forcing.IsBooleanCompletion.toNonzero`: Corestriction of a Boolean completion to `{b : B // b ≠ ⊥}`
- `PaperLib.Forcing.IsBooleanCompletion.toRegularOpenIso`, `PaperLib.Forcing.IsBooleanCompletion.toRegularOpenHom`: Canonical isomorphism and complete lattice homomorphism between any Boolean completion and `RegularOpenAlgebra P`
- `PaperLib.Forcing.IsBooleanCompletion.orderIsoOfCompletions`: Canonical isomorphism between any two Boolean completions of the same preorder
- `PaperLib.Forcing.IsCompleteEmbedding.liftCompletionHom`, `PaperLib.Forcing.IsDenseEmbedding.liftCompletionIso`: Universal lifting of complete and dense embeddings to injective complete homomorphisms and isomorphisms between Boolean completions
- `PaperLib.Forcing.BVSet.mapHom`: Recursive weight transport for Boolean-valued set names

**Main results**

- `PaperLib.Forcing.isBooleanCompletion_toRegularOpen`: Canonical completion `toRegularOpen` into `RegularOpenAlgebra P`
- `PaperLib.Forcing.isBooleanCompletion_iff_isDenseEmbedding_nonzero`: Equivalence between `IsBooleanCompletion e` and `IsDenseEmbedding` into `{b : B // b ≠ ⊥}`
- `PaperLib.Forcing.IsBooleanCompletion.orderIso_eq_toRegularOpenIso`, `PaperLib.Forcing.IsBooleanCompletion.orderIso_eq_orderIsoOfCompletions`: Uniqueness of the completion isomorphisms
- `PaperLib.Forcing.BVSet.bvEq_mapHom_orderIso`, `PaperLib.Forcing.BVSet.bvMem_mapHom_orderIso`, `PaperLib.Forcing.BVSet.bvVal_mapHom_orderIso`, `PaperLib.Forcing.bvTruth_eq_of_orderIso`: Order-isomorphism transfer for $V^{(B)}$ and first-order Boolean truth values
- `PaperLib.Forcing.IsDenseEmbedding.forcesSentence_iff`: Invariance of sentence forcing under dense embeddings
- `PaperLib.Forcing.BVSet.le_bvEq_mix_unique`, `PaperLib.Forcing.BVSet.le_bvEq_mix_antichain`, `PaperLib.Forcing.BVSet.bvEq_mix_maxAntichain_eq_top`: Uniqueness of disjoint Boolean mixing and antichain mixing in `RegularOpenAlgebra P`
- `PaperLib.Forcing.Forces.exists_pname_of_forces_ex`, `PaperLib.Forcing.Forces.forces_ex_iff_exists_pname`: Existential fullness (Maximum Principle) for `PName`s and the forcing relation `Forces`

**Literature-linked results**

- *theorem, exact match* — Boolean completions, isomorphism with RegularOpen(P), lifting of complete/dense embeddings, and Boolean-valued name transport. (6 declarations; Kunen 1980; Jech 2003)
- *theorem, exact match* — Existence and uniqueness of Boolean completions, truth-lemma equivalence, maximal-antichain mixing lemma, and fullness for existential forcing statements. (6 declarations; Kunen 1980; Jech 2003; Han & Doorn 2019)

**Sources**: [Halmos 1974](https://doi.org/10.1007/978-1-4612-9855-7), *Lectures on Boolean Algebras*; [Handbook of Boolean Algebras 1989](https://openalex.org/W1496446432), *Handbook of Boolean Algebras*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Han & Doorn 2019](https://doi.org/10.4230/lipics.itp.2019.19), *A Formalization of Forcing and the Unprovability of the Continuum Hypothesis*


### Boolean Two-Step Iterations, Frobenius Projection Calculus, and Quotient Factoring

`PaperLib.SetTheory.ProperForcing.BooleanQuotientIteration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ProperForcing/BooleanQuotientIteration.lean) · 61 public theorems · 18 definitions · 1,085 lines

This module develops the complete Boolean algebra theory of two-step iterated forcing, following standard expositions in Jech (2003, Ch. 16), Kunen (2011, Ch. V), Solovay–Tennenbaum (1971), and Baumgartner (1984). Every result is proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Forcing.TwoStep.regularOpenInl`: Canonical complete Boolean algebra embedding `RO(P) → RO(P * Q)` induced by `P ↪ P * Q`.
- `PaperLib.Forcing.FiberedForcing.sliceAt`, `PaperLib.Forcing.FiberedForcing.comp`, `PaperLib.Forcing.TwoStep.assocOrderIso`, `PaperLib.Forcing.TwoStep.assocRegularOpenIso`: Fiber slices, composition, and associativity of two-step iterated forcing.
- `PaperLib.Forcing.orderIsoRegularOpenNonzero`, `PaperLib.Forcing.pfilterEquivOfOrderIso`, `PaperLib.Forcing.BooleanTwoStep`, `PaperLib.Forcing.BooleanTwoStep.inlHom`: Nonzero Boolean completion and Boolean two-step iteration.
- `PaperLib.CompleteLatticeHom.QuotientFiber`, `PaperLib.CompleteLatticeHom.quotientFiber`, `PaperLib.CompleteLatticeHom.twoStepQuotientFiberOrderIso`, `PaperLib.CompleteLatticeHom.booleanTwoStepQuotientIso`, `PaperLib.CompleteLatticeHom.pfilterEquivTwoStep`, `PaperLib.CompleteLatticeHom.QuotientPoset`, `PaperLib.CompleteLatticeHom.QuotientPoset.toGenericFiber`, `PaperLib.CompleteLatticeHom.QuotientPoset.regularOpenOrderIso`: Exact quotient factoring and concrete quotient poset `B₂ / G`.

**Main results**

- `PaperLib.CompleteLatticeHom.proj_mono`, `PaperLib.CompleteLatticeHom.proj_bot`, `PaperLib.CompleteLatticeHom.proj_sup`, `PaperLib.CompleteLatticeHom.proj_sSup`, `PaperLib.CompleteLatticeHom.proj_iSup`, `PaperLib.CompleteLatticeHom.proj_apply_map`, `PaperLib.CompleteLatticeHom.proj_inf_map`, `PaperLib.CompleteLatticeHom.proj_eq_bot_iff`, `PaperLib.CompleteLatticeHom.proj_top`: Galois projection calculus and Frobenius reciprocity.
- `PaperLib.Forcing.TwoStep.injective_regularOpenInl`, `PaperLib.Forcing.TwoStep.regularOpenInl_toRegularOpen`, `PaperLib.Forcing.TwoStep.proj_regularOpenInl_toRegularOpen`: Properties of the Boolean completion of `P ↪ P * Q`.
- `PaperLib.Forcing.TwoStep.assocOrderIso_inl`, `PaperLib.Forcing.TwoStep.assocRegularOpenIso_comp_regularOpenInl`: Intertwining laws for two-step associativity.
- `PaperLib.Forcing.isBooleanCompletion_nonzero_val`, `PaperLib.Forcing.BooleanTwoStep.injective_inlHom`, `PaperLib.Forcing.BooleanTwoStep.proj_inlHom_toRegularOpen`: Properties of the Boolean two-step base embedding.
- `PaperLib.CompleteLatticeHom.hasAntichainMixing_quotientFiber`, `PaperLib.CompleteLatticeHom.booleanTwoStepQuotientIso_inlHom`, `PaperLib.CompleteLatticeHom.mem_pfilterEquivTwoStep_fst_iff`, `PaperLib.CompleteLatticeHom.QuotientPoset.toGenericFiber_surjective`, `PaperLib.CompleteLatticeHom.QuotientPoset.toGenericFiber_le_iff`, `PaperLib.CompleteLatticeHom.QuotientPoset.isDenseEmbedding_toGenericFiber`: Antichain mixing, exact quotient factoring compatibility, and quotient poset equivalence.

**Literature-linked results**

- *theorem, exact match* — Canonical two-step embeddings, three-stage associativity isomorphism, quotient-forcing posets/fibers induced by complete Boolean homomorphisms, and two-step quotient factorization isomorphisms. (12 declarations; Solovay & Tennenbaum 1971; Baumgartner 1983; Cummings 2010)
- *theorem, exact match* — Complete projection equations for two-step regular-open embeddings, three-stage associativity commutativity, antichain mixing, and dense quotient-fiber embedding. (4 declarations; Solovay & Tennenbaum 1971; Baumgartner 1983; Cummings 2010)

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Solovay & Tennenbaum 1971](https://doi.org/10.2307/1970860), *Iterated Cohen Extensions and Souslin's Problem*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*; [Cummings 2010](https://doi.org/10.1007/978-1-4020-5764-9_13), *Iterated Forcing and Elementary Embeddings*


### Proper Forcing Posets, Generic Conditions, CCC and $\sigma$-Closed Properness, and Preservation

`PaperLib.SetTheory.ProperForcing.GenericConditionClub.ProperPosetCCCsigmaClosedPreservation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ProperForcing/GenericConditionClub/ProperPosetCCCsigmaClosedPreservation.lean) · 88 public theorems · 12 definitions · 1,100 lines

This module develops Shelah's theory of proper forcing preorders $(P, \le)$ (with the forcing convention that $q \le p$ means $q$ extends $p$) over generalized clubs and stationary sets in $[X]^{\le \aleph_0}$ (`Set.CountableSubset X`), proved unconditionally under standard Lean axioms:

1. **Generalized clubs, normality, Jech's Fodor lemma, and Kueker's Skolem characterization**: `IsCountableClub`, `countableClubFilter`, `IsCountableStationary`, `countableDiagInter`, `IsCountableRegressiveOn`, countable intersection closure, diagonal-intersection normality, Jech's pressing-down lemma, and Kueker's Skolem-hull characterization.
2. **Generic master conditions and proper forcing posets**: `IsDenseSet`, `IsDenseBelowCond`, `IsPredenseBelowCond`, `IsGenericCondition`, filter-level generic meeting characterizations, `IsProperForcingPoset`, and Shelah's four-way equivalence with `Forcing.IsProper`, winning strategies in the properness game, and Boolean-club stationary preservation.
3. **CCC and $\sigma$-closed posets are proper**: direct maximal-antichain and $\omega$-closed fusion master-condition lemmas, ccc and $\sigma$-closed properness, and invariance under complete embeddings, dense embeddings, separative quotients, and regular-open completions.
4. **Two-step composition stability**: two-step properness, base descent, maximal-antichain-name properness, and $\omega_1$-stationary preservation.
5. **Preservation of $\omega_1$ and stationary sets**: countable ground covering, $\omega_1$-preservation (no new cofinal $\omega$-sequences and no collapse of $\omega_1$), and preservation of stationary subsets of $\omega_1$ and $[X]^{\le \aleph_0}$.
6. **Concrete separating and negative examples**: Cohen binary-tree forcing (`ccc`, non-$\sigma$-closed, proper), countably closed Cohen forcing `Add(ℵ₁, Set ℕ, Bool)` ($\sigma$-closed, non-`ccc`, proper), Shelah's separating two-step poset (proper, neither `ccc` nor $\sigma$-closed), and non-proper collapses `LevyCollapse` and `FinPartialFun ℕ ω₁`.

**Main definitions**

- `PaperLib.SetTheory.ProperForcing.IsCountableClub`, `PaperLib.SetTheory.ProperForcing.countableClubFilter`, `PaperLib.SetTheory.ProperForcing.IsCountableStationary`, `PaperLib.SetTheory.ProperForcing.countableDiagInter`, `PaperLib.SetTheory.ProperForcing.IsCountableRegressiveOn`: generalized clubs, club filter, stationary sets, diagonal intersections, and choice-regressive maps on $[X]^{\le \aleph_0}$.
- `PaperLib.SetTheory.ProperForcing.IsDenseSet`, `PaperLib.SetTheory.ProperForcing.IsDenseBelowCond`, `PaperLib.SetTheory.ProperForcing.IsPredenseBelowCond`, `PaperLib.SetTheory.ProperForcing.IsGenericCondition`, `PaperLib.SetTheory.ProperForcing.IsProperForcingPoset`: density, predensity below a condition, generic master conditions, and Shelah's proper forcing posets.

**Main results**

- `PaperLib.SetTheory.ProperForcing.countableInter_isCountableClub`, `PaperLib.SetTheory.ProperForcing.isCountableClub_countableDiagInter`, `PaperLib.SetTheory.ProperForcing.jech_fodor_countableSubset`, `PaperLib.SetTheory.ProperForcing.mem_countableClubFilter_iff_skolem`: countable completeness, normality, Jech's Fodor lemma, and Kueker's Skolem characterization.
- `PaperLib.SetTheory.ProperForcing.isProperForcingPoset_iff_forcingIsProper`, `PaperLib.SetTheory.ProperForcing.isProperForcingPoset_iff_winningStrategy`, `PaperLib.SetTheory.ProperForcing.isProperForcingPoset_tfae`: Shelah's four-way equivalence.
- `PaperLib.SetTheory.ProperForcing.hasCCC_isProperForcingPoset`, `PaperLib.SetTheory.ProperForcing.isCountablyClosed_isProperForcingPoset`, `PaperLib.SetTheory.ProperForcing.ccc_and_countablyClosed_isProper`, `PaperLib.SetTheory.ProperForcing.isProperForcingPoset_of_completeEmbedding`, `PaperLib.SetTheory.ProperForcing.isProperForcingPoset_iff_of_denseEmbedding`, `PaperLib.SetTheory.ProperForcing.isProperForcingPoset_separativeQuotient_iff`: ccc and $\sigma$-closed properness and embedding invariance.
- `PaperLib.SetTheory.ProperForcing.twoStep_isProperForcingPoset`, `PaperLib.SetTheory.ProperForcing.isProperForcingPoset_base_of_twoStep`, `PaperLib.SetTheory.ProperForcing.twoStep_maxAntichainName_isProperForcingPoset`: two-step composition stability.
- `PaperLib.SetTheory.ProperForcing.properPoset_preserves_omegaOne`, `PaperLib.SetTheory.ProperForcing.properPoset_omegaOne_bounded_of_seq`, `PaperLib.SetTheory.ProperForcing.properPoset_not_collapses_omegaOne`, `PaperLib.SetTheory.ProperForcing.properPoset_preserves_omegaOne_stationary`, `PaperLib.SetTheory.ProperForcing.properPoset_preserves_countableStationary`: preservation of $\omega_1$ and stationary subsets of $\omega_1$ and $[X]^{\le \aleph_0}$.
- `PaperLib.SetTheory.ProperForcing.nontrivial_isProper_cohenBinaryTree`, `PaperLib.SetTheory.ProperForcing.nontrivial_isProper_addPoset_alephOne`, `PaperLib.SetTheory.ProperForcing.nontrivial_isProper_separating_twoStep`, `PaperLib.SetTheory.ProperForcing.not_isProper_levyCollapse`, `PaperLib.SetTheory.ProperForcing.not_preserves_omegaOne_stationary_finPartialFun`: concrete separating and non-proper examples.

**Sources**: [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*


### Generic Conditions, Club Equivalence on `[ω₁]^{≤ ℵ₀}`, and Properness Characterizations

`PaperLib.SetTheory.ProperForcing.GenericConditionProper` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ProperForcing/GenericConditionProper.lean) · 45 public theorems · 7 definitions · 822 lines

This module extends the canonical theory of countable-subset clubs (`Set.CountableSubset.IsClub`), ordinal club filters (`IsClub`), and proper forcing (`Forcing.IsProper`) under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`), following Baumgartner (1984), Shelah (1998, Ch. I–III), and Jech (2003, Ch. 8 & 31).

**Main definitions**

- `PaperLib.Set.CountableSubset.diagInterList`: finite-tuple diagonal intersection of a list-indexed family of subsets of `[X]^{≤ ℵ₀}`.
- `PaperLib.Set.CountableSubset.ordIio`: initial-segment embedding `α ↦ {β < α}` from `ω₁` into `[ω₁]^{≤ ℵ₀}`.
- `PaperLib.Forcing.IsProperPoset`: canonical properness predicate extending `Forcing.IsProper`.
- `PaperLib.Forcing.IsMasterForFamily`: master condition predicate for an indexed family of subsets of a forcing preorder.
- `PaperLib.Forcing.CollapseOmegaOne` and `PaperLib.Forcing.collapseTotalCoverClub`: the Lévy collapse `Col(ω, ω₁)` and its total-cover Boolean club in `RegularOpenAlgebra CollapseOmegaOne`.

**Main results**

- **Finite-tuple diagonal intersection and club/stationary equivalence between `ω₁` and `[ω₁]^{≤ ℵ₀}` (`PaperLib.Set.CountableSubset`)**:
- `PaperLib.Set.CountableSubset.IsClub.diagInterList` and `PaperLib.Set.CountableSubset.diagInterList_mem_clubFilter`: diagonal intersection indexed by finite lists preserves clubs and club-filter membership on `[X]^{≤ ℵ₀}`.
- `PaperLib.Set.CountableSubset.isClub_range_ordIio` (Jech, Lemma 8.21): the initial-segment embedding `α ↦ {β < α}` embeds `ω₁` into `[ω₁]^{≤ ℵ₀}` with club range.
- `PaperLib.Set.CountableSubset.isClub_preimage_ordIio`, `PaperLib.Set.CountableSubset.isClub_image_ordIio_of_isClub`, `PaperLib.Set.CountableSubset.isStationary_image_ordIio_iff`, and `PaperLib.Set.CountableSubset.isStationary_preimage_ordIio_iff`: exact equivalence of club and stationary subsets between `ω₁` and `[ω₁]^{≤ ℵ₀}`.
- **Master generic conditions and Baumgartner–Shelah properness equivalences (`PaperLib.Forcing`)**:
- `PaperLib.Forcing.isMasterForFamily_iff_toRegularOpen_le`: Boolean-algebra characterization of indexed master conditions in `RegularOpenAlgebra P`.
- `PaperLib.Forcing.isProperPoset_iff_forall_dense_master`, `PaperLib.Forcing.isProperPoset_iff_forall_predense_master`, `PaperLib.Forcing.isProperPoset_iff_forall_maxAntichain_master`, and `PaperLib.Forcing.isProperPoset_iff_skolem_master`: characterizations via clubs of master conditions for arbitrary dense families, predense families, maximal antichains, and Skolem closures.
- `PaperLib.Forcing.isProperPoset_tfae`: five-way equivalence unifying `IsProperPoset`, dense-family master clubs, maximal-antichain master clubs, Shelah's properness game (`HasWinningProperStrategy`), and stationary preservation against Boolean clubs.
- **Explicit stationary destruction by the Lévy collapse `Col(ω, ω₁)` (`PaperLib.Forcing`)**:
- `PaperLib.Forcing.isBooleanCountable_const_top_collapseOmegaOne` and `PaperLib.Forcing.isBooleanClub_collapseTotalCoverClub`: the constant-`⊤` Boolean subset of `ω₁` is Boolean-countable in `Col(ω, ω₁)`, making `collapseTotalCoverClub` a Boolean club.
- `PaperLib.Forcing.collapseOmegaOne_destroys_stationary_countableSubset` and `PaperLib.Forcing.nontrivial_and_not_isProperPoset_collapseOmegaOne`: `Col(ω, ω₁)` destroys every stationary subset of `[ω₁]^{≤ ℵ₀}` and is therefore nontrivial and non-proper.

**Literature-linked results**

- *theorem, exact match* — Diagonal intersection and omega_1 club/stationary bridge in [X]^omega, master conditions, proper posets, and Levy collapse of omega_1. (5 declarations; Shelah 1998; Shelah 1982; Baumgartner 1984)
- *theorem, exact match* — Club-filter closure under diagonal intersection, equivalence of master-condition formulations of properness (dense/predense/maximal antichain/Skolem), and non-properness of CollapseOmegaOne. (5 declarations; Shelah 1998; Shelah 1982; Baumgartner 1984)

**Sources**: [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Shelah 1982](https://doi.org/10.1007/978-3-662-21543-2), *Proper Forcing*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1984](https://doi.org/10.1016/b978-0-444-86580-9.50024-0), *Applications of the Proper Forcing Axiom*


### Heyting-Valued Boolean Quotients and Internal Cohen Forcing Bridges

`PaperLib.SetTheory.ProperForcing.HeytingCohenForcingInterop.HeytingCohenBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ProperForcing/HeytingCohenForcingInterop/HeytingCohenBridge.lean) · 65 public theorems · 22 definitions · 1,486 lines

This module builds mathematical bridges across three forcing-semantics formalizations under standard Lean axioms:

1. **Glivenko double-negation factorization for Heyting-valued sets**: Any complete Heyting homomorphism `f : Order.CompleteHeytingHom A B` from a frame `A` into a complete Boolean algebra `B` factors through the Glivenko Booleanization `Heyting.Regular A` via `glivenkoFactor f` (and equivalently through `Sublocale.booleanization` via `Sublocale.booleanizationOrderIsoRegular`). Lifting `Heyting.Regular.toRegular` recursively to `doubleNegMap` on `Forcing.BVSet` yields exact Boolean retraction identities for `hvMap` and `hvEq`, exemplified on the non-Boolean 3-element frame `Fin 3`.
2. **Internal Cohen forcing poset bridge (`CohenForcingCond`)**: Equips `{p : ZFSet.{u} // p ∈ M.cohenForcingPoset I}` with reverse-inclusion `PartialOrder`, `cohenTop`, `OrderTop` (under `[Fact M.IsZFModel]`), `mem_le_iff`, the `Set.univ` order isomorphism to `Forcing.AddPoset ℵ₀ {x : ZFSet.{u} // x ∈ I} Bool`, and (via Shanin's finite-support Δ-system theorem `Forcing.exists_uncountable_sunflower_agree_on_core_of_ext`) `Forcing.IsKnaster`, `Forcing.HasCCC`, `Forcing.IsProper`, and `Order.HasKnasterCondition` for every `ZF`-model class `M` and set `I`.
3. **New and pairwise distinct Cohen generic subsets (`cohenGeneric_addsNewSubset_distinct`)**: Constructs internal bit-decision and avoidance dense sets inside `M`, proves strict extension `M ⊂ M.genericExtension G` via `cohenGenericSubset G`, constructs pairwise distinct generic slices `cohenGenericSlice G i ≠ cohenGenericSlice G j` outside `M`, and identifies slices over `J × ω` with `Forcing.evalPName G (Forcing.cohenRealName i)`.
4. **Trivial-poset unification and sharpness witnesses**: Establishes the zero-axiom trivial-poset equivalence (`atomicPoset_trivialGeneric_silo_witness`) together with negative witnesses (`Fin 3` non-Boolean, `¬ Subsingleton (RegularOpenAlgebra PUnit)`, empty filter failure, non-`ω`-closure of Cohen forcing, and countable Cohen extension existence).

**Main declarations**

- `SetTheory.ForcingSemanticsSiloInterop.glivenkoFactor`, `SetTheory.ForcingSemanticsSiloInterop.doubleNegMap`, `SetTheory.ForcingSemanticsSiloInterop.completeHeytingHom_boolDoubleNeg_retract`.
- `SetTheory.ForcingSemanticsSiloInterop.CohenForcingCond`, `SetTheory.ForcingSemanticsSiloInterop.cohenForcingCondUnivOrderIso`, `SetTheory.ForcingSemanticsSiloInterop.cohenForcingPoset_countableCCC_knaster`.
- `SetTheory.ForcingSemanticsSiloInterop.cohenBitDenseSet`, `SetTheory.ForcingSemanticsSiloInterop.cohenGenericSubset`, `SetTheory.ForcingSemanticsSiloInterop.cohenGenericSlice`, `SetTheory.ForcingSemanticsSiloInterop.cohenAvoidSubsetSet`, `SetTheory.ForcingSemanticsSiloInterop.cohenGeneric_addsNewSubset_distinct`.
- `SetTheory.ForcingSemanticsSiloInterop.atomicPoset_trivialGeneric_silo_witness`, `SetTheory.ForcingSemanticsSiloInterop.silo_sharpness_witnesses`.

**Sources**: [Bell 2005](https://doi.org/10.1093/acprof:oso/9780198568520.001.0001), *Set Theory: Boolean-Valued Models and Independence Proofs*; [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Cohen 1963](https://doi.org/10.1073/pnas.50.6.1143), *The Independence of the Continuum Hypothesis*; [Comfort & Negrepontis 1982](https://doi.org/10.1017/cbo9780511897337), *Chain Conditions in Topology*


### Baumgartner's Axiom A, Countable-Support Fusion, Knaster Products, and Martin's Axiom

`PaperLib.SetTheory.ProperForcing.MartinsAxiomAxiomACountable.MartinsAxiom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ProperForcing/MartinsAxiomAxiomACountable/MartinsAxiom.lean) · 47 public theorems · 8 definitions · 1,295 lines

This module develops four central pillars of proper forcing, chain conditions, and Martin's Axiom under standard Lean axioms:

1. **Baumgartner's Axiom A (`SetTheory.BaumgartnerMillikenDef.SatisfiesBaumgartnerAxiomA`)**:
- The `BaumgartnerAxiomAStructure P` fusion-relation structure with `leAt`, transitivity, monotonicity, strong fusion, and dense-open countable predense refinement, together with equivalence to the antichain and maximal-antichain compatibility formulations.
- Unification of `ccc` (`Forcing.HasCCC`) and `ω`-closed (`Forcing.IsOmegaClosed`) forcing preorders under Axiom A.
- The Fusion Lemma (`fusion_countable_refinement`), closure under countable-support fusion (`exists_countableSupport_fusion_lowerBound`), countable-factor products (`satisfiesBaumgartnerAxiomA_prod_of_countable`), and two-step properness (`twoStep_isProper_of_satisfiesBaumgartnerAxiomA`).
- Nontrivial positive and negative witnesses on `Forcing.BinaryTreeCond`, `Forcing.AddPoset (Cardinal.aleph 1) (Set ℕ) Bool`, their product, and `Forcing.LevyCollapse (Set ℕ)`.
2. **Properness and `ω₁`-Preservation (`axiomAPoset_isProper_preservesOmega1`)**:
- Explicit Player II winning strategy in Shelah's properness game from an Axiom A structure, yielding `Forcing.IsProper P`, countable trapping of ordinal names, and non-collapse of `ω₁`.
3. **Shanin's Δ-System Lemma and Arbitrary Finite-Support Knaster Products (`knasterPoset_finiteProduct_isCCC`)**:
- Generalizes countable-factor results to arbitrary families `P : I → Type v` of Knaster posets with `OrderTop`, proving both `Forcing.IsKnaster` and `Forcing.HasCCC` for `Forcing.FinSupportProd P`.
4. **Rasiowa–Sikorski, `addMeager`, Booth's Lemma, Bounding Number, and Continuum Cardinality (`martinsAxiom_meagerUnion_and_bounding`)**:
- Unconditional `MA(ℵ₀)`, the meager ideal additivity cardinal `addMeager`, Booth's Lemma (`κ < PaperLib.Cardinal.pseudointersectionNumber`), meager union additivity under `MA(κ)` (`κ < addMeager`), `κ < Cardinal.boundingNumber`, and `(2 : Cardinal.{0}) ^ lam = 𝔠` for `ℵ₀ ≤ lam ≤ κ`.

**Public declarations** (extracted from source; the module docstring lists none)

`BaumgartnerAxiomAStructure`, `BaumgartnerAxiomAStructure.leAt`, `BaumgartnerAxiomAStructure.leAt_iff`, `SatisfiesBaumgartnerAxiomA`, `satisfiesBaumgartnerAxiomA_def`, `satisfiesBaumgartnerAxiomA_iff`, `BaumgartnerAxiomAStructure.le_of_leAt_zero`, `BaumgartnerAxiomAStructure.exists_leAt_countable_compat_antichain`, `satisfiesBaumgartnerAxiomA_iff_antichain`, `satisfiesBaumgartnerAxiomA_iff_maxAntichain`, `satisfiesBaumgartnerAxiomA_of_hasCCC`, `satisfiesBaumgartnerAxiomA_of_isOmegaClosed`, `BaumgartnerAxiomAStructure.fusion_countable_refinement`, `fusion_countable_refinement`, `exists_countableSupport_fusion_lowerBound`, `exists_boundedSupportProd_fusion_lowerBound`, `satisfiesBaumgartnerAxiomA_prod_of_countable`, `hasWinningProperStrategy_of_satisfiesBaumgartnerAxiomA`, `isProper_of_satisfiesBaumgartnerAxiomA`, `twoStep_isProper_of_satisfiesBaumgartnerAxiomA`, `BaumgartnerAxiomAStructure.exists_leAt_countable_ordinal_trapping`, `countable_ordinal_trapping_of_satisfiesBaumgartnerAxiomA`, `preserves_omegaOne_of_satisfiesBaumgartnerAxiomA`, `axiomAPoset_isProper_preservesOmega1`, `nontrivial_satisfiesBaumgartnerAxiomA_binaryTreeCond`, `nontrivial_satisfiesBaumgartnerAxiomA_addPoset_aleph_one`, `nontrivial_satisfiesBaumgartnerAxiomA_not_ccc_not_omegaClosed`, `nontrivial_not_satisfiesBaumgartnerAxiomA_levyCollapse`, `shanin_deltaSystem_finset`, `finSupportProd_isKnaster`, `finSupportProd_hasCCC`, `knasterPoset_finiteProduct_isCCC`, `nontrivial_uncountable_knaster_finSupportProd_addPoset`, `exists_generic_of_countable`, `martinsAxiom_aleph0_unconditional`, `addMeager`, `addMeager_def`, `addMeager_le_of_not_isMeagre_sUnion`, `lt_addMeager_iff`, `aleph_one_le_addMeager` …

**Sources**: [Kunen 1980](https://doi.org/10.1016/s0049-237x(08)x7037-5), *Set Theory An Introduction to Independence Proofs*; [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Bartoszyński & Judah 1995](https://doi.org/10.1201/9781439863466), *Set Theory: On the Structure of the Real Line*; [Fremlin 1984](https://doi.org/10.1017/cbo9780511896972), *Consequences of Martin's Axiom*; [Baumgartner 1984](https://doi.org/10.1016/b978-0-444-86580-9.50024-0), *Applications of the Proper Forcing Axiom*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Comfort & Negrepontis 1982](https://doi.org/10.1017/cbo9780511897337), *Chain Conditions in Topology*; [Martin & Solovay 1970](https://doi.org/10.1016/0003-4843(70)90009-4), *Internal cohen extensions*


### Properness Transfer, `ω₁`-Preservation, and Two-Step Proper Composition

`PaperLib.SetTheory.ProperForcing.ProperIterationComposition` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/SetTheory/ProperForcing/ProperIterationComposition.lean) · 27 public theorems · 6 definitions · 995 lines

This module develops properness transfer, stationary and `ω₁`-preservation, and closure of proper forcing under two-step poset, Boolean, and Easton-style product iterations under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.Forcing.PreservesOmegaOne`: Boolean-valued `ω₁`-preservation predicate.
- `PaperLib.Forcing.CohenThenOmegaClosed`, `PaperLib.Forcing.OmegaClosedThenCohenName`: separating two-step forcing posets combining `ccc` and `ω`-closed stages.

**Main results**

- **Properness of `ccc`, countably closed, and Boolean-equivalent posets**:
- `PaperLib.Forcing.IsProperPoset.of_hasCCC`, `PaperLib.Forcing.IsProperPoset.of_isOmegaClosed`
- `PaperLib.Forcing.IsCompleteEmbedding.isProperPoset`, `PaperLib.Forcing.IsDenseEmbedding.isProperPoset_iff`, `PaperLib.Forcing.IsBooleanCompletion.isProperPoset_iff`, `PaperLib.Forcing.isProperPoset_of_injective_completeLatticeHom`, `PaperLib.Forcing.isProperPoset_nonzeroRegularOpen_iff`
- **Stationary preservation on `ω₁` and `ω₁`-non-collapse (`PreservesOmegaOne`)**:
- `PaperLib.Forcing.IsProperPoset.preservesStationaryOmegaOne`, `PaperLib.Forcing.IsProperPoset.preserves_stationary_ordIio`
- `PaperLib.Forcing.IsProperPoset.exists_omegaOne_bound`, `PaperLib.Forcing.IsProperPoset.preservesOmegaOne`, `PaperLib.Forcing.HasCCC.preservesOmegaOne`, `PaperLib.Forcing.IsOmegaClosed.preservesOmegaOne`
- `PaperLib.Forcing.not_preservesOmegaOne_collapseOmegaOne`, `PaperLib.Forcing.not_preservesStationaryOmegaOne_collapseOmegaOne`
- **Closure of properness under two-step poset, Boolean, and Easton-style product iterations**:
- `PaperLib.Forcing.FiberedForcing.hasProperFiber_of_hasOmegaChainBounds`
- `PaperLib.Forcing.TwoStep.isProperPoset`, `PaperLib.Forcing.TwoStep.isProperPoset_of_hasOmegaChainBounds`, `PaperLib.Forcing.TwoStep.preservesOmegaOne`
- `PaperLib.Forcing.BooleanTwoStep.isProperPoset`, `PaperLib.Forcing.BooleanTwoStep.isProperPoset_of_hasOmegaChainBounds`
- `PaperLib.Forcing.exists_countable_predense_prod_of_hasCCC_isOmegaClosed`, `PaperLib.Forcing.IsProperPoset.prod_of_hasCCC_isOmegaClosed`, `PaperLib.Forcing.TwoStep.isProperPoset_const_of_hasCCC_isOmegaClosed`
- `PaperLib.Forcing.not_hasCCC_addPoset_aleph_one_nat_bool`

**Literature-linked results**

- *theorem, exact match* — Properness of CCC and omega-closed forcing, invariance under dense embeddings/Boolean completions, preservation of omega_1 and stationary subsets of omega_1, and collapse counterexample. (7 declarations; Shelah 1998; Shelah 1982; Baumgartner 1984)
- *theorem, exact match* — Shelah's two-step composition theorem for proper forcing iterations and CCC x omega-closed products. (5 declarations; Shelah 1998; Shelah 1982; Baumgartner 1983)

**Sources**: [Shelah 1998](https://doi.org/10.1007/978-3-662-12831-2), *Proper and Improper Forcing*; [Shelah 1982](https://doi.org/10.1007/978-3-662-21543-2), *Proper Forcing*; [Jech 2003](https://doi.org/10.1007/3-540-44761-x), *Set Theory*; [Baumgartner 1984](https://doi.org/10.1016/b978-0-444-86580-9.50024-0), *Applications of the Proper Forcing Axiom*; [Baumgartner 1983](https://doi.org/10.1017/cbo9780511758867.002), *Iterated Forcing*


