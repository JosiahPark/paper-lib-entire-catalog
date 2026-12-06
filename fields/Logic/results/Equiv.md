# Equiv

Area `PaperLib.Logic.Equiv` of DeepMind's PaperLib: 7 modules, 185 public theorems, 20 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Basic` | 13 | Commuting Subtype Restrictions and Order-Normalized Transpositions |
| `Fin` | 41 | Reversed Finite-Block Inverse Indexing and Euclidean Block Permutations |
| `Option` | 22 | Pointed Extensions of Punctured Bijections and Multi-Point Pinning Counts |
| `PartialEquiv` | 11 | Preimage Transport, Triple Transition Cocycles, and Atlas Images for Partial Equivalences |
| `PointedWedge` | 64 | Pointed Coproducts and Universal Property of the Pointed Wedge Sum |
| `Set` | 10 | Set-Stabilizing Equivalences and Finite-Set Rigidity |
| `Sum` | 24 | Punctured Disjoint Unions on Left and Right Summands |

### Commuting Subtype Restrictions and Order-Normalized Transpositions

`PaperLib.Logic.Equiv.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Equiv/Basic.lean) · 13 public theorems · 0 definitions · 161 lines

This module complements `TauCeti.Logic.Equiv.Basic` with algebraic, functorial, and order-theoretic laws for `Equiv.subtypeSubtypeComm` and `Equiv.swap`, proved under standard Lean axioms.

**Main results**

- `PaperLib.Equiv.coe_subtypeSubtypeComm_apply`, `PaperLib.Equiv.coe_subtypeSubtypeComm_symm_apply`: evaluation of `Equiv.subtypeSubtypeComm` and its inverse in the intermediate subtype.
- `PaperLib.Equiv.subtypeSubtypeComm_symm`, `PaperLib.Equiv.subtypeSubtypeComm_refl`, `PaperLib.Equiv.subtypeSubtypeComm_trans_subtypeSubtypeComm`, `PaperLib.Equiv.subtypeSubtypeComm_apply_subtypeSubtypeComm`: involution and reflexivity laws for `Equiv.subtypeSubtypeComm`.
- `PaperLib.Equiv.subtypeSubtypeComm_naturality`: naturality of `Equiv.subtypeSubtypeComm` along an equivalence `f : E ≃ F` intertwining predicates and their subtype restrictions.
- `PaperLib.Equiv.swap_max_min`, `PaperLib.Equiv.swap_apply_min`, `PaperLib.Equiv.swap_apply_max`, `PaperLib.Equiv.swap_apply_of_ne_min_of_ne_max`, `PaperLib.Equiv.min_lt_swap_apply_min_of_ne`, `PaperLib.Equiv.swap_apply_max_lt_max_of_ne`: evaluation and strict order-reversal laws of `Equiv.swap` on a linear order.

**Sources**: Enderton 1977, *Elements of Set Theory*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Reversed Finite-Block Inverse Indexing and Euclidean Block Permutations

`PaperLib.Logic.Equiv.Fin` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Equiv/Fin.lean) · 41 public theorems · 3 definitions · 542 lines

This module completes the inverse evaluation and general block-swap reversal API for `TauCeti.finSumFinRevEquiv` (`Fin p ⊕ Fin q ≃ Fin n` for `p + q = n`, keeping the first block in order and reversing the second), establishes the injective monoid homomorphism structure and quotient-remainder image characterization for Euclidean block permutations `Nat.blockPerm` on `ℕ`, and develops the parallel Euclidean block-permutation API `PaperLib.Int.blockPerm` and `PaperLib.Int.blockPermHom` on `ℤ`. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `PaperLib.Nat.blockPermHom`: the monoid homomorphism `Equiv.Perm ℕ →* Equiv.Perm ℕ` induced by `Nat.blockPerm`.
- `PaperLib.Int.blockPerm`: the width-`m` Euclidean block permutation on `ℤ` induced by a block-index permutation `τ : Equiv.Perm ℤ`.
- `PaperLib.Int.blockPermHom`: the monoid homomorphism `Equiv.Perm ℤ →* Equiv.Perm ℤ` induced by `PaperLib.Int.blockPerm`.

**Main results**

- `PaperLib.Equiv.finSumFinRevEquiv_symm_apply_of_lt`, `PaperLib.Equiv.finSumFinRevEquiv_symm_apply_of_ge`, `PaperLib.Equiv.finSumFinRevEquiv_symm_castAdd`, `PaperLib.Equiv.finSumFinRevEquiv_symm_natAdd`: inverse evaluation of `TauCeti.finSumFinRevEquiv` on lower and upper index ranges and block inclusions.
- `PaperLib.Equiv.finSumFinRevEquiv_swap_general`: swapping the two summands of `Fin p ⊕ Fin q` reverses the concatenated order on `Fin n` without requiring `p = q`.
- `PaperLib.Nat.blockPerm_one`, `PaperLib.Nat.blockPerm_refl`, `PaperLib.Nat.blockPerm_mul`, `PaperLib.Nat.blockPerm_inv`, `PaperLib.Nat.blockPerm_symm`, `PaperLib.Nat.blockPermHom_def`, `PaperLib.Nat.blockPermHom_apply`: identity, product, and inverse laws for `Nat.blockPerm` and `PaperLib.Nat.blockPermHom`.
- `PaperLib.Nat.blockPerm_div`, `PaperLib.Nat.blockPerm_mod`, `PaperLib.Nat.blockPerm_injective`, `PaperLib.Nat.blockPermHom_injective`, `PaperLib.Nat.mem_range_blockPermHom_iff`, `PaperLib.Nat.swap_zero_one_notMem_range_blockPermHom`, `PaperLib.Nat.not_surjective_blockPermHom`, `PaperLib.Nat.blockPerm_swap_zero_one_ne_one`, `PaperLib.Nat.swap_zero_one_notMem_range_blockPermHom_two`, `PaperLib.Nat.blockPerm_two_swap_zero_one_ne_one`: quotient and remainder formulas, injectivity, exact image characterization of `PaperLib.Nat.blockPermHom`, non-surjectivity for `m > 1`, and nontriviality for all nonzero `m` (with `m = 2` corollaries).
- `PaperLib.Int.blockPerm_def`, `PaperLib.Int.blockPerm_mul_add`, `PaperLib.Int.blockPerm_one`, `PaperLib.Int.blockPerm_refl`, `PaperLib.Int.blockPerm_mul`, `PaperLib.Int.blockPerm_inv`, `PaperLib.Int.blockPerm_symm`, `PaperLib.Int.blockPermHom_def`, `PaperLib.Int.blockPermHom_apply`, `PaperLib.Int.blockPerm_ediv`, `PaperLib.Int.blockPerm_emod`, `PaperLib.Int.blockPerm_injective`, `PaperLib.Int.blockPermHom_injective`, `PaperLib.Int.mem_range_blockPermHom_iff`, `PaperLib.Int.swap_zero_one_notMem_range_blockPermHom`, `PaperLib.Int.not_surjective_blockPermHom`, `PaperLib.Int.blockPerm_swap_zero_one_ne_one`, `PaperLib.Int.swap_zero_one_notMem_range_blockPermHom_two`, `PaperLib.Int.blockPerm_two_swap_zero_one_ne_one`: block-action, group-homomorphism, Euclidean quotient/remainder, injectivity, image characterization, non-surjectivity for `m > 1`, and nontriviality for all nonzero `m` on `ℤ`.

**Sources**: Enderton 1977, *Elements of Set Theory*; Knuth 1997, *The art of computer programming. Vol. 1: Fundamental algorithms*; [Lang 2002](https://doi.org/10.1007/978-1-4613-0041-0), *Algebra*


### Pointed Extensions of Punctured Bijections and Multi-Point Pinning Counts

`PaperLib.Logic.Equiv.Option` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Equiv/Option.lean) · 22 public theorems · 2 definitions · 322 lines

This module complements `Mathlib.Logic.Equiv.Option` and `TauCeti.Logic.Equiv.Option` with the explicit pointed extension `PaperLib.Equiv.extendSubtypeNe` of an equivalence between punctured complements `{x : α // x ≠ a}` and `{y : β // y ≠ b}`, the pointed-bijection restriction equivalence `PaperLib.Equiv.subtypeEquivSubtypeNe`, their functoriality and relational lifting characterizations, and exact `Nat.card` counting formulas (together with degenerate zero-count cases) for bijections between finite types pinned at two points, proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Equiv.extendSubtypeNe`: extends `e : {x : α // x ≠ a} ≃ {y : β // y ≠ b}` to `α ≃ β` sending `a` to `b`.
- `PaperLib.Equiv.subtypeEquivSubtypeNe`: canonical equivalence `{g : α ≃ β // g a = b} ≃ ({x : α // x ≠ a} ≃ {y : β // y ≠ b})`.

**Main results**

- `PaperLib.Equiv.extendSubtypeNe_def`, `PaperLib.Equiv.extendSubtypeNe_apply`, `PaperLib.Equiv.extendSubtypeNe_self`, `PaperLib.Equiv.extendSubtypeNe_of_ne`, `PaperLib.Equiv.extendSubtypeNe_ne_of_ne`: defining formula and pointwise evaluation laws for `PaperLib.Equiv.extendSubtypeNe`.
- `PaperLib.Equiv.subtypeEquivSubtypeNe_def`, `PaperLib.Equiv.coe_subtypeEquivSubtypeNe_apply`, `PaperLib.Equiv.coe_subtypeEquivSubtypeNe_apply_symm_apply`, `PaperLib.Equiv.coe_subtypeEquivSubtypeNe_symm_apply`, `PaperLib.Equiv.subtypeEquivSubtypeNe_extendSubtypeNe`, `PaperLib.Equiv.extendSubtypeNe_subtypeEquivSubtypeNe`: evaluation and mutual-inverse laws for `PaperLib.Equiv.subtypeEquivSubtypeNe` and `PaperLib.Equiv.extendSubtypeNe`.
- `PaperLib.Equiv.extendSubtypeNe_refl`, `PaperLib.Equiv.extendSubtypeNe_symm`, `PaperLib.Equiv.extendSubtypeNe_trans`: identity, inverse, and composition laws for `PaperLib.Equiv.extendSubtypeNe`.
- `PaperLib.Equiv.forall_extendSubtypeNe_iff`, `PaperLib.Equiv.exists_equiv_apply_eq_and_forall_iff`: relational lifting equivalences across `PaperLib.Equiv.extendSubtypeNe` and pointed bijections.
- `PaperLib.Equiv.isEmpty_subtype_equiv_apply_eq_of_ne_left`, `PaperLib.Equiv.isEmpty_subtype_equiv_apply_eq_of_ne_right`, `PaperLib.Nat.two_le_card_of_ne`, `PaperLib.Nat.card_subtype_equiv_apply_eq_of_ne`, `PaperLib.Nat.card_subtype_equiv_apply_eq_eq_zero_of_ne_left`, `PaperLib.Nat.card_subtype_equiv_apply_eq_eq_zero_of_ne_right`: non-degeneracy bound `2 ≤ Nat.card α`, `(Nat.card α - 2)!` counting formula, and degenerate emptiness/zero-cardinality theorems for two-point-pinned bijections.

**Sources**: Enderton 1977, *Elements of Set Theory*


### Preimage Transport, Triple Transition Cocycles, and Atlas Images for Partial Equivalences

`PaperLib.Logic.Equiv.PartialEquiv` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Equiv/PartialEquiv.lean) · 11 public theorems · 0 definitions · 193 lines

This file extends `TauCeti.Logic.Equiv.PartialEquiv` (`PartialEquiv.image_trans_source_inter`, `PartialEquiv.preimage_eq_iUnion_symm_image`) with target-restricted inverse image and source-restricted preimage formulas for compositions and restrictions of partial equivalences, the triple chart-transition cocycle law for coordinate transitions `eᵢ.symm.trans eⱼ` on a common base, and indexed atlas image decompositions.

**Main declarations**

- `PartialEquiv.symm_image_trans_target_inter`: pushing `(e.trans e').target ∩ t` backward along `(e.trans e').symm` pulls `e'.target ∩ t` through `e'.symm` and then its `e.target`-trace through `e.symm`.
- `PartialEquiv.source_inter_trans_preimage`: `(e.trans e').source ∩ (e.trans e') ⁻¹' t = e.source ∩ e ⁻¹' (e'.source ∩ e' ⁻¹' t)`.
- `PartialEquiv.source_inter_restr_preimage`: `(e.restr u).source ∩ (e.restr u) ⁻¹' v = u ∩ (e.source ∩ e ⁻¹' v)`.
- `PartialEquiv.symm_trans_trans_symm_trans_source`, `PartialEquiv.restr_symm_trans_image_source_inter_eq`, `PartialEquiv.symm_trans_trans_symm_trans_eqOnSource_preimage`, `PartialEquiv.symm_trans_trans_symm_trans_eqOnSource_image`, `PartialEquiv.symm_trans_trans_symm_trans_eqOnSource_of_inter_subset`, `PartialEquiv.not_eqOnSource_triple_ofSet_int`: source formula, source-equivalence cocycle identities, overlap-inclusion criterion, and sharpness witness on `ℤ` for triple chart transitions `(e₁.symm.trans e₂).trans (e₂.symm.trans e₃)`.
- `PartialEquiv.image_inter_iUnion_source_eq_iUnion_comp_symm_image`, `PartialEquiv.image_eq_iUnion_comp_symm_image`: decomposition of the image `f '' s` across a family of partial equivalences covering `s`.

**Literature-linked results**

- *theorem, close match* — Target-restricted inverse-image and source-restricted preimage composition and restriction identities for partial bijections. (3 declarations; Lawson 1998)
- *theorem, close match* — Triple chart-transition cocycle identities on triple overlaps, sharpness when triple overlap inclusion fails, and atlas image decomposition. (5 declarations; Lee 2012)

**Sources**: Enderton 1977, *Elements of Set Theory*; [Lee 2012](https://doi.org/10.1007/978-1-4419-9982-5), *Introduction to Smooth Manifolds*; [Lawson 1998](https://doi.org/10.1142/3645), *Inverse Semigroups: The Theory of Partial Symmetries*


### Pointed Coproducts and Universal Property of the Pointed Wedge Sum

`PaperLib.Logic.Equiv.PointedWedge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Equiv/PointedWedge.lean) · 64 public theorems · 12 definitions · 788 lines

This module constructs the pointed coproduct (wedge sum) $\bigvee_{i \in I} X_i$ of an indexed family of pointed types $(X_i, 0)$, realized as the subtype of dependent tuples with at most one nonzero coordinate, equipped with `DFunLike` coordinate evaluation, canonical summand inclusions bridged to `Pi.single`, unique summand decomposition and induction, universal property equivalence for basepoint-preserving maps, canonical equivalence with the `Option` of the punctured `Sigma` sum $\sum_{i \in I} \{x \in X_i \mid x \ne 0\}$, and functoriality along familywise basepoint-preserving maps, equivalences, and index bijections. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Equiv.IsPointedWedgeTuple`: predicate asserting that a dependent tuple $w : \prod_{i \in I} X_i$ has at most one nonzero coordinate.
- `PaperLib.Equiv.PointedWedge`: the pointed coproduct $\bigvee_{i \in I} X_i$ of pointed types, with coordinate projection `PaperLib.Equiv.PointedWedge.val`, `DFunLike` coercion, basepoint `PaperLib.Equiv.PointedWedge.zero`, and summand inclusion `PaperLib.Equiv.PointedWedge.single`.
- `PaperLib.Equiv.PointedWedge.desc`, `PaperLib.Equiv.PointedWedge.pointedMapEquiv`: induced coproduct map and universal property equivalence for basepoint-preserving maps.
- `PaperLib.Equiv.PointedWedge.equivOptionSigma`: canonical bijection between `PaperLib.Equiv.PointedWedge I X` and `Option (Σ i : I, {x : X i // x ≠ 0})`.
- `PaperLib.Equiv.PointedWedge.map`, `PaperLib.Equiv.PointedWedge.mapEquiv`, `PaperLib.Equiv.PointedWedge.reindexCoord`, `PaperLib.Equiv.PointedWedge.reindex`: functoriality along basepoint-preserving families of maps, pointed equivalences, and index equivalences.

**Main results**

- `PaperLib.Equiv.isPointedWedgeTuple_iff`, `PaperLib.Equiv.isPointedWedgeTuple_zero`, `PaperLib.Equiv.isPointedWedgeTuple_single`, `PaperLib.Equiv.exists_isPointedWedgeTuple`, `PaperLib.Equiv.exists_not_isPointedWedgeTuple`: characterization, basepoint/inclusion closure, and general existence/separation results for `IsPointedWedgeTuple`.
- `PaperLib.Equiv.PointedWedge.ext`, `PaperLib.Equiv.PointedWedge.prop`, `PaperLib.Equiv.PointedWedge.eq_of_ne_zero`, `PaperLib.Equiv.PointedWedge.single_injective`, `PaperLib.Equiv.PointedWedge.single_eq_zero_iff`, `PaperLib.Equiv.PointedWedge.eq_zero_or_exists_eq_single`, `PaperLib.Equiv.PointedWedge.eq_zero_or_existsUnique_eq_single`, `PaperLib.Equiv.PointedWedge.ind`: extensionality, single-inclusion API, unique summand decomposition, and induction principle.
- `PaperLib.Equiv.PointedWedge.desc_zero`, `PaperLib.Equiv.PointedWedge.desc_apply_of_ne_zero`, `PaperLib.Equiv.PointedWedge.desc_single`, `PaperLib.Equiv.PointedWedge.eq_desc_of_comp_single`: evaluation and uniqueness laws for the coproduct map.
- `PaperLib.Equiv.PointedWedge.equivOptionSigma_zero`, `PaperLib.Equiv.PointedWedge.equivOptionSigma_apply_of_ne_zero`, `PaperLib.Equiv.PointedWedge.equivOptionSigma_single`, `PaperLib.Equiv.PointedWedge.equivOptionSigma_symm_none`, `PaperLib.Equiv.PointedWedge.equivOptionSigma_symm_some`, `PaperLib.Equiv.PointedWedge.equivOptionSigma_symm_apply`: forward and inverse formulas for the punctured-sum representation.
- `PaperLib.Equiv.PointedWedge.map_id`, `PaperLib.Equiv.PointedWedge.map_comp`, `PaperLib.Equiv.PointedWedge.mapEquiv_refl`, `PaperLib.Equiv.PointedWedge.mapEquiv_trans`, `PaperLib.Equiv.PointedWedge.reindex_refl`, `PaperLib.Equiv.PointedWedge.reindex_trans`: functoriality of `map`, `mapEquiv`, and `reindex`.

**Sources**: Enderton 1977, *Elements of Set Theory*; [Hatcher 2002](https://openalex.org/W3040586665), *Algebraic Topology*; Riehl 2017, *Category Theory in Context*


### Set-Stabilizing Equivalences and Finite-Set Rigidity

`PaperLib.Logic.Equiv.Set` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Equiv/Set.lean) · 10 public theorems · 0 definitions · 160 lines

This module complements `Mathlib.Logic.Equiv.Set` and `TauCeti.Logic.Equiv.Set` with set-transport characterizations for equivalences `e : α ≃ β` and finite-set rigidity for permutations `e : Equiv.Perm α`, proved under standard Lean axioms.

**Main results**

- `PaperLib.Equiv.mapsTo_and_mapsTo_symm_iff_image_eq`, `PaperLib.Equiv.mapsTo_and_mapsTo_symm_iff_preimage_eq`, `PaperLib.Equiv.bijOn_iff_mapsTo_and_mapsTo_symm`, `PaperLib.Equiv.bijOn_iff_preimage_eq`, `PaperLib.Equiv.bijOn_iff_forall_apply_mem_iff`, `PaperLib.Equiv.bijOn_compl_iff`: characterizations of two-sided `Set.MapsTo`, image/preimage equalities, `Set.BijOn`, pointwise membership transport, and complement preservation under an equivalence `e : α ≃ β`.
- `PaperLib.Equiv.forall_coe_eq_iff_eq_bijOn_equiv`: uniqueness characterization converse to `Equiv.bijOn_of_coe_eq` for the subtype equivalence `hg.equiv` induced by `hg : Set.BijOn g s t`.
- `PaperLib.Equiv.Perm.bijOn_of_mapsTo_of_finite`, `PaperLib.Equiv.Perm.mapsTo_symm_of_mapsTo_of_finite`, `PaperLib.Equiv.Perm.image_eq_self_of_mapsTo_of_finite`: finite-set rigidity for permutations mapping a finite set into itself.

**Sources**: Enderton 1977, *Elements of Set Theory*


### Punctured Disjoint Unions on Left and Right Summands

`PaperLib.Logic.Equiv.Sum` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Logic/Equiv/Sum.lean) · 24 public theorems · 3 definitions · 315 lines

This module complements `TauCeti.Logic.Equiv.Sum` (`Equiv.sumSubtypeNe`) with summand-wise forward and inverse evaluation lemmas for `Equiv.sumSubtypeNe`, the symmetric right-punctured sum equivalence `PaperLib.Equiv.sumSubtypeNeInr` with its conjugation bridge to `Equiv.sumSubtypeNe`, and the pointed `Option` recovery equivalences `PaperLib.Equiv.optionSumSubtypeNe` (requiring only `[DecidableEq α]`) and `PaperLib.Equiv.optionSumSubtypeNeInr` (requiring only `[DecidableEq β]`), proved under standard Lean axioms.

**Main definitions**

- `PaperLib.Equiv.sumSubtypeNeInr`: canonical equivalence `(α ⊕ {y : β // y ≠ b}) ≃ {j : α ⊕ β // j ≠ Sum.inr b}`.
- `PaperLib.Equiv.optionSumSubtypeNe`: pointed recovery equivalence `Option ({x : α // x ≠ a} ⊕ β) ≃ α ⊕ β` sending `none` to `Sum.inl a`.
- `PaperLib.Equiv.optionSumSubtypeNeInr`: pointed recovery equivalence `Option (α ⊕ {y : β // y ≠ b}) ≃ α ⊕ β` sending `none` to `Sum.inr b`.

**Main results**

- `PaperLib.Equiv.sumSubtypeNe_inl`, `PaperLib.Equiv.sumSubtypeNe_inr`, `PaperLib.Equiv.sumSubtypeNe_symm_inl`, `PaperLib.Equiv.sumSubtypeNe_symm_inr`: forward and inverse summand evaluation for `Equiv.sumSubtypeNe`.
- `PaperLib.Equiv.coe_sumSubtypeNeInr_apply`, `PaperLib.Equiv.sumSubtypeNeInr_inl`, `PaperLib.Equiv.sumSubtypeNeInr_inr`, `PaperLib.Equiv.sumSubtypeNeInr_symm_inl`, `PaperLib.Equiv.sumSubtypeNeInr_symm_inr`, `PaperLib.Equiv.sumSubtypeNeInr_eq_sumComm_trans`: coercion, summand evaluation, inverse, and conjugation laws for `PaperLib.Equiv.sumSubtypeNeInr`.
- `PaperLib.Equiv.optionSumSubtypeNe_none`, `PaperLib.Equiv.optionSumSubtypeNe_some_inl`, `PaperLib.Equiv.optionSumSubtypeNe_some_inr`, `PaperLib.Equiv.optionSumSubtypeNe_symm_inl_self`, `PaperLib.Equiv.optionSumSubtypeNe_symm_inl_of_ne`, `PaperLib.Equiv.optionSumSubtypeNe_symm_inr`, `PaperLib.Equiv.optionSumSubtypeNe_eq_optionCongr_trans`: `Option` evaluation, inverse, and `Equiv.optionSubtypeNe` bridge for `PaperLib.Equiv.optionSumSubtypeNe`.
- `PaperLib.Equiv.optionSumSubtypeNeInr_none`, `PaperLib.Equiv.optionSumSubtypeNeInr_some_inl`, `PaperLib.Equiv.optionSumSubtypeNeInr_some_inr`, `PaperLib.Equiv.optionSumSubtypeNeInr_symm_inl`, `PaperLib.Equiv.optionSumSubtypeNeInr_symm_inr_self`, `PaperLib.Equiv.optionSumSubtypeNeInr_symm_inr_of_ne`, `PaperLib.Equiv.optionSumSubtypeNeInr_eq_optionCongr_trans`: `Option` evaluation, inverse, and `Equiv.optionSubtypeNe` bridge for `PaperLib.Equiv.optionSumSubtypeNeInr`.

**Sources**: Enderton 1977, *Elements of Set Theory*


