# Implication Closed Ideals

Area `PaperLib.Algebra.ImplicationClosedIdeals` of DeepMind's PaperLib: 4 modules, 169 public theorems, 18 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `BooleanRing` | 37 | Algebraic Detachment in Unital Rings and the Boole–Stone Ideal Isomorphism |
| `ColonClosure` | 26 | Colon Residuation, Scalar Implication Closure, and Submodule Nuclei |
| `Deductive` | 60 | Deductive Detachment, Co-Implication Ideals, and the Algebraic Deduction Theorem |
| `HornClosure` | 46 | Conditional Horn Implication Closure and Algebraic Compactness of Submodules |

### Algebraic Detachment in Unital Rings and the Boole–Stone Ideal Isomorphism

`PaperLib.Algebra.ImplicationClosedIdeals.BooleanRing` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ImplicationClosedIdeals/BooleanRing.lean) · 37 public theorems · 3 definitions · 464 lines

Every associative unital ring `R` carries a polynomial co-implication analog `x * (1 - y)`, linking `x`, `y`, and `x * (1 - y)` via the linear identity `x = x * (1 - y) + x * y`. This module studies subsets of `R` closed under implication detachment (`y ∈ s` and `x * (1 - y) ∈ s` imply `x ∈ s`) and establishes the full Boole–Stone dictionary between ring ideals of a Boolean ring `R` and order ideals of its associated Boolean algebra `AsBoolAlg R`:

- Implication-detachment closure (`Ring.IsImpDetachmentClosed`) in associative unital rings, its stability under intersections, directed unions, and unital ring homomorphic preimages, universal necessity for left ideals (`Ideal.isImpDetachmentClosed`), unit collapse at `1`, and multiplicative absorption for idempotent-like pairs `x * y = x`.
- The explicit non-Boolean counterexample `{(0 : ℤ), 3} ⊆ ℤ`, which contains `0` and is closed under implication detachment yet fails additive and scalar closure and hence is not the underlying set of any ideal of `ℤ` (`Ring.exists_zero_mem_isImpDetachmentClosed_not_ideal_int`).
- Equivalence of implication-detachment closure in a Boolean ring `R` with co-implication detachment closure in `AsBoolAlg R` (`BooleanRing.isCoimpClosed_preimage_ofBoolAlg_iff`, `BooleanRing.isImpDetachmentClosed_preimage_toBoolAlg_iff`), together with the characterization and explicit constructor of ideals in `R` from `0`-membership and implication-detachment closure (`BooleanRing.idealOfImpDetachmentClosed`, `BooleanRing.exists_ideal_coe_eq_iff`).
- The explicit Boole–Stone order isomorphism `BooleanRing.idealOrderIso R : Ideal R ≃o Order.Ideal (AsBoolAlg R)` preserving lattice bounds, meets, joins, principal ideals, properness, primality, and maximality, the equivalence of prime and maximal ideals in Boolean rings (`BooleanRing.isPrime_iff_isMaximal`), the negation dichotomy `I ⊔ Ideal.span {a} = ⊤ ↔ 1 - a ∈ I` (`BooleanRing.sup_span_singleton_eq_top_iff`), and a nontrivial separation witness on `Bool × Bool` (`BooleanRing.exists_proper_prime_and_nonprime_ideal_boolProd`).

**Main declarations**

- `Ring.IsImpDetachmentClosed`: detachment closure predicate `y ∈ s → x * (1 - y) ∈ s → x ∈ s` on subsets of an associative unital ring.
- `Ideal.isImpDetachmentClosed`, `Ring.IsImpDetachmentClosed.eq_univ_of_zero_mem_of_one_mem`, `Ring.IsImpDetachmentClosed.mem_of_mul_eq_self`: universal necessity for left ideals, unit collapse, and absorption under `x * y = x`.
- `Ring.isImpDetachmentClosed_zero_three_int`, `Ring.not_exists_ideal_int_coe_eq_zero_three`, `Ring.exists_zero_mem_isImpDetachmentClosed_not_ideal_int`: arithmetic counterexample over `ℤ`.
- `BooleanRing.isCoimpClosed_preimage_ofBoolAlg_iff`, `BooleanRing.isImpDetachmentClosed_preimage_toBoolAlg_iff`, `BooleanRing.idealOfImpDetachmentClosed`, `BooleanRing.exists_ideal_coe_eq_iff`: detachment characterization and constructor for ideals in Boolean rings.
- `BooleanRing.idealOrderIso`, `BooleanRing.idealOrderIso_span_singleton`, `BooleanRing.idealOrderIso_isProper_iff`, `BooleanRing.idealOrderIso_isPrime_iff`, `BooleanRing.idealOrderIso_isMaximal_iff`, `BooleanRing.isPrime_iff_isMaximal`, `BooleanRing.sup_span_singleton_eq_top_iff`: Boole–Stone ideal order isomorphism, prime-maximal dictionary, and negation dichotomy.
- `Prod.instBooleanRing`, `BooleanRing.isPrime_span_true_false_boolProd`, `BooleanRing.not_isPrime_bot_boolProd`, `BooleanRing.exists_proper_prime_and_nonprime_ideal_boolProd`: product `BooleanRing` instance and concrete separation witnesses on `Bool × Bool`.

**Literature-linked results**

- *theorem, exact match* — Proves detachment closure characterizations of ideals and the Boole–Stone order isomorphism between ring ideals of a Boolean ring and order ideals of its Boolean algebra. (37 declarations; Stone 1936; Blok & Pigozzi 1989)

**Sources**: [Grätzer 1978](https://doi.org/10.1007/978-3-0348-7633-9), *General Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Jacobson 1974](https://openalex.org/W3021045375), *Basic Algebra. I*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable logics*


### Colon Residuation, Scalar Implication Closure, and Submodule Nuclei

`PaperLib.Algebra.ImplicationClosedIdeals.ColonClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ImplicationClosedIdeals/ColonClosure.lean) · 26 public theorems · 3 definitions · 404 lines

Given a subset `S : Set R` of scalars in a semiring `R` and an `R`-submodule `N : Submodule R M`, `N` is scalar implication-closed with respect to `S` (`Submodule.IsColonClosed S N`) if backward scalar division by elements of `S` leaves `N` invariant: whenever `s ∈ S` and `s • m ∈ N`, one has `m ∈ N`. Because scalar implication closure holds for `⊤` and is preserved under arbitrary infima, it induces a canonical closure operator `Submodule.colonClosure S : ClosureOperator (Submodule R M)`.

**Main declarations**

- `Submodule.IsColonClosed`: predicate asserting that `N : Submodule R M` is closed under backward scalar implication `s • m ∈ N → m ∈ N` for all `s ∈ S`.
- `Submodule.colonClosure`: closure operator on `Submodule R M` generated by `Submodule.IsColonClosed S`.
- `Submodule.isColonClosed_submonoidClosure_iff`, `Submodule.colonClosure_submonoidClosure_eq`: invariance of scalar implication closure and `Submodule.colonClosure` under `Submonoid.closure`.
- `Ideal.isColonClosed_iff_colon_le`, `Ideal.isColonClosed_iff_colon_eq`, `Ideal.isColonClosed_iff_disjoint_of_isPrime`: colon-ideal fixed-point and prime-disjointness characterizations over commutative semirings.
- `Submodule.mem_colonClosure_iff`, `Submodule.colonClosure_inf`, `Submodule.colonNucleus`: constructive submonoid-multiplier membership formula, meet preservation, and bundled nucleus on `Submodule R M`.
- `Ideal.colonClosure_eq_iSup_colon`, `Ideal.colonClosure_eq_top_iff`: representation of ideal colon closure as a supremum of singleton colon ideals and non-properness criterion.
- `Ideal.isColonClosed_span_two_three`, `Ideal.not_isColonClosed_span_six_three`, `Ideal.colonClosure_span_six_three`, `Ideal.exists_isColonClosed_and_not_isColonClosed_int`: concrete nontrivial separation witnesses in `Ideal ℤ`.

**Literature-linked results**

- *theorem, close match* — Proves stability under arbitrary infima, saturation/colon-residual characterizations, and frame nucleus properties on submodule lattices. (35 declarations; Eisenbud 1995; Lam 1999)

**Sources**: [Eisenbud 1995](https://doi.org/10.1007/978-1-4612-5350-1), *Commutative algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*


### Deductive Detachment, Co-Implication Ideals, and the Algebraic Deduction Theorem

`PaperLib.Algebra.ImplicationClosedIdeals.Deductive` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ImplicationClosedIdeals/Deductive.lean) · 60 public theorems · 5 definitions · 611 lines

This module develops detachment closure predicates on sets equipped with Heyting implication (`⇨`) or co-Heyting difference (`\`), deductive characterizations of order ideals and order filters, and the algebraic deduction theorem and congruence theory of order ideals in generalized co-Heyting algebras:

- Modus ponens closure (`Set.IsModusPonensClosed`) and co-implication detachment closure (`Set.IsCoimpClosed`), stability under intersections, directed unions, and homomorphic preimages, and bare-operation polarity-reversal duality on `αᵒᵈ` (`OrderDual.instSDiff`, `OrderDual.instHImp`, `Set.isCoimpClosed_preimage_ofDual_iff`, `Set.isModusPonensClosed_preimage_ofDual_iff`).
- Co-Heyting difference bounds for binary joins, binary meets, and nested differences (`sup_sdiff_sup_le`, `inf_sdiff_inf_le`, `sdiff_sdiff_sdiff_le_sup`), deductive characterizations of `Order.IsIdeal` in generalized co-Heyting algebras via `⊥`-membership and `Set.IsCoimpClosed` (`Order.isIdeal_iff_bot_mem_and_isCoimpClosed`, `Order.Ideal.ofCoimpClosed`), and dually of `Order.IsPFilter` in generalized Heyting algebras via `⊤`-membership and `Set.IsModusPonensClosed` (`Order.isPFilter_iff_top_mem_and_isModusPonensClosed`, `Order.PFilter.ofModusPonensClosed`).
- Compatibility of `Order.Ideal.principal` with binary and finite joins (`Order.Ideal.principal_sup`, `Order.Ideal.principal_finsetSup`), the algebraic deduction theorem for principal and finite-join ideal extensions (`Order.Ideal.mem_sup_principal_iff_sdiff_mem`, `Order.Ideal.mem_sup_finsetSup_principal_iff`, `Order.Ideal.mem_sup_finsetSup_principal_apply_iff`, `Order.Ideal.sup_principal_eq_top_iff_hnot_mem`), and the symmetric co-implication congruence `Order.Ideal.sdiffSetoid` compatible with `⊔`, `⊓`, and `\` whose `⊥`-class recovers the ideal.
- Concrete singleton closure (`Set.isCoimpClosed_singleton_bot`, `Set.isModusPonensClosed_singleton_top`) and nontrivial positive, proper, `⊥`-excluding, and lower-set non-closure separation witnesses (`exists_nontrivial_proper_isCoimpClosed`, `exists_nontrivial_isCoimpClosed_bot_notMem`, `not_isCoimpClosed_lowerSet_boolProd`, `exists_bot_mem_isLowerSet_not_isCoimpClosed`).

**Main declarations**

- `Set.IsModusPonensClosed`, `Set.IsCoimpClosed`: detachment closure under `⇨` and `\`.
- `OrderDual.instSDiff`, `OrderDual.instHImp`, `OrderDual.ofDual_sdiff`, `OrderDual.ofDual_himp`, `Set.isCoimpClosed_preimage_ofDual_iff`, `Set.isModusPonensClosed_preimage_ofDual_iff`: bare-operation polarity reversal between `⇨` and `\` on `αᵒᵈ`.
- `sup_sdiff_sup_le`, `inf_sdiff_inf_le`, `sdiff_sdiff_sdiff_le_sup`: co-Heyting difference bounds for `⊔`, `⊓`, and `\`.
- `Order.isIdeal_iff_bot_mem_and_isCoimpClosed`, `Order.Ideal.ofCoimpClosed`: deductive characterization and constructor for order ideals in generalized co-Heyting algebras.
- `Order.isPFilter_iff_top_mem_and_isModusPonensClosed`, `Order.PFilter.ofModusPonensClosed`: deductive characterization and constructor for order filters in generalized Heyting algebras.
- `Order.Ideal.principal_sup`, `Order.Ideal.principal_finsetSup`, `Order.Ideal.mem_sup_principal_iff_sdiff_mem`, `Order.Ideal.mem_sup_finsetSup_principal_iff`, `Order.Ideal.mem_sup_finsetSup_principal_apply_iff`, `Order.Ideal.sup_principal_eq_top_iff_hnot_mem`: principal join homomorphisms and co-Heyting algebraic deduction theorems.
- `Order.Ideal.sdiffSetoid`, `Order.Ideal.sdiffSetoid_sup`, `Order.Ideal.sdiffSetoid_inf`, `Order.Ideal.sdiffSetoid_sdiff`, `Order.Ideal.setOf_sdiffSetoid_bot_eq`: ideal congruence and zero-class recovery.
- `Set.isCoimpClosed_singleton_bot`, `Set.isModusPonensClosed_singleton_top`, `exists_nontrivial_proper_isCoimpClosed`, `exists_nontrivial_isCoimpClosed_bot_notMem`, `not_isCoimpClosed_lowerSet_boolProd`, `exists_bot_mem_isLowerSet_not_isCoimpClosed`: singleton closure and nontrivial separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Proves order-dual polarity between Heyting filters and co-Heyting ideals, deductive characterizations, and the algebraic deduction theorem. (60 declarations; Rauszer 1974; Blok & Pigozzi 1989)

**Sources**: [Grätzer 1978](https://doi.org/10.1007/978-3-0348-7633-9), *General Lattice Theory*; [Grätzer 2011](https://doi.org/10.1007/978-3-0348-0018-1), *Lattice Theory: Foundation*; [Rauszer 1974](https://doi.org/10.4064/fm-83-3-219-249), *Semi-Boolean algebras and their applications to intuitionistic logic with dual operations*; [Blok & Pigozzi 1989](https://doi.org/10.1090/memo/0396), *Algebraizable logics*


### Conditional Horn Implication Closure and Algebraic Compactness of Submodules

`PaperLib.Algebra.ImplicationClosedIdeals.HornClosure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/Algebra/ImplicationClosedIdeals/HornClosure.lean) · 46 public theorems · 7 definitions · 516 lines

Given a semiring `R`, a left `R`-module `M`, and a set `ℋ : Set (Set M × M)` of conditional Horn implications `(P, c)` with premise set `P ⊆ M` and conclusion `c : M`, a submodule `N : Submodule R M` is `ℋ`-Horn-closed (`Submodule.IsHornClosed ℋ N`) if `P ⊆ (N : Set M)` implies `c ∈ N` for every `(P, c) ∈ ℋ`. Because `ℋ`-Horn closure holds unconditionally for `⊤` and is preserved under arbitrary intersections, it induces a canonical closure operator `Submodule.hornClosure ℋ : ClosureOperator (Submodule R M)`.

**Main declarations**

- `Submodule.IsHornClosed`: predicate asserting that `N : Submodule R M` satisfies `P ⊆ N → c ∈ N` for every `(P, c) ∈ ℋ`.
- `Submodule.hornClosure`: closure operator on `Submodule R M` generated by `Submodule.IsHornClosed ℋ`.
- `Submodule.spanPremiseRules`, `Submodule.isHornClosed_spanPremiseRules_iff`, `Submodule.hornClosure_spanPremiseRules_eq`: invariance of Horn closure under replacing premise sets by their `R`-linear spans.
- `Submodule.scalarHornRules`, `Submodule.isColonClosed_iff_isHornClosed`, `Submodule.colonClosure_eq_hornClosure`: reduction of scalar colon closure to singleton-premise Horn closure.
- `Submodule.isHornClosed_iSup_of_directed`, `Submodule.isColonClosed_iSup_of_directed`: algebraic compactness of finitary Horn closure and scalar colon closure under nonempty directed suprema.
- `Submodule.infinitaryHornPremise`, `Submodule.infinitaryHornRuleSet`, `Submodule.infinitaryHornChain`, `Submodule.exists_monotone_isHornClosed_not_isHornClosed_iSup`: explicit counterexample in `ℕ →₀ ℚ` showing failure of directed-supremum stability for infinitary Horn rules.
- `Submodule.not_isHornClosed_bot_singleton_empty`, `Submodule.exists_pempty_finitary_not_isHornClosed_iSup`: sharpness of `[Nonempty ι]` for finitary constant Horn rules `(∅, c)` on nontrivial modules.

**Literature-linked results**

- *theorem, close match* — Proves linear-span invariance of premises, reduction of scalar colon closure to Horn closure, and directed-union compactness under finite premises. (46 declarations; Prest 2009; Burris & Sankappanavar 1981)

**Sources**: [Prest 2009](https://doi.org/10.1017/cbo9781139644242), *Purity, Spectra and Localisation*; [Burris & Sankappanavar 1981](https://doi.org/10.1007/978-1-4613-8130-3), *A Course in Universal Algebra*; [Lam 1999](https://doi.org/10.1007/978-1-4612-0525-8), *Lectures on Modules and Rings*


