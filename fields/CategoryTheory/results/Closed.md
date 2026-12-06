# Closed

Area `PaperLib.CategoryTheory.Closed` of DeepMind's PaperLib: 8 modules, 459 public theorems, 104 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `InternalHomCalculus` | 65 | Internal-Hom Calculus, Exponential Arithmetic, and Tensorial Strength |
| `LocallyCartesianClosed/BeckChevalley` | 43 | Left and Right Beck–Chevalley Transformations and Pullback Criteria |
| `LocallyCartesianClosed/Mates` | 29 | Adjoint Triples, Mate Identity Squares, and Mate–Counit Interchange |
| `LocallyCartesianClosed/Over` | 40 | Slice Adjoint Triples, Locally Cartesian Closed Categories, and Lattice Characterizations |
| `LocallyCartesianClosed/Presheaf` | 24 | Local Cartesian Closure and Universal Colimits in Presheaf Categories and Simplicial Sets |
| `MonoidalClosedQuotient` | 64 | Closed Structures on Monoidal Ideal Quotients and Whiskering Congruence |
| `PointedSmashClosed` | 104 | Pointed Smash, Tensor, Internal Hom, and Currying Interoperability Bridge |
| `RigidClosedBridge` | 90 | Rigid Duality, Closed Internal Hom, and Right-Tensor Adjunction Bridges |

### Internal-Hom Calculus, Exponential Arithmetic, and Tensorial Strength

`PaperLib.CategoryTheory.Closed.InternalHomCalculus` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Closed/InternalHomCalculus.lean) · 65 public theorems · 24 definitions · 1,388 lines

This module develops the closed-category internal-Hom calculus, limit preservation, exponential arithmetic isomorphisms, and the canonical tensorial strength on self-enriched endofunctors and monads, using only standard Lean axioms:

1. **Internal identity and internal composition** (`internalId`, `internalComp`, `internalId_comp`, `comp_internalId`, `internalComp_assoc`): categorical-order internal composition on a braided monoidal closed category via the currying-evaluation adjunction, with left/right unitality, associativity, naturality, dinaturality, and comparison with `MonoidalClosed.comp`.
2. **Symmetric transposition and currying** (`symmTranspose`, `symmTransposeIso`): transposition of iterated internal Homs `(ihom X).obj ((ihom Y).obj Z) ≅ (ihom Y).obj ((ihom X).obj Z)` under `[SymmetricCategory C]`, its involution law, naturality, and comparison with `MonoidalClosed.ihomCurryIso`.
3. **Limit preservation and exponential arithmetic**: universe-polymorphic limit preservation of `ihom X`, `MonoidalClosed.internalHom.obj`, and `MonoidalClosed.internalHom.flip.obj`, together with currying, unit, terminal, right-product, and left-coproduct exponential isomorphisms (`exponentialIsoProdCurrying`, `exponentialIsoBinaryProdCurrying`, `exponentialIsoUnit`, `exponentialIsoTerminal`, `exponentialIsoProdRight`, `exponentialIsoBinaryProdRight`, `exponentialIsoCoprodLeft`, `exponentialIsoCoprodLeftCartesian`).
4. **Self-enriched monads and tensorial strength** (`enrichedRightStrength`, `enrichedTensorialStrength`, `SelfEnrichedMonad`, `rightStrengthOfMonoidalClosed`, `strongMonadOfSymmetricMonoidalClosed`): canonical right and left tensorial strengths on self-enriched endofunctors and monads, proving all naturality, unitor, associator, unit, and multiplication coherence laws.
5. **Concrete witnesses on `Type u`, `Bool`, and `Fin 2`**: `writerSelfEnrichedMonad` (`X ↦ M × X`) whose induced strength evaluates to `(x, (m, y)) ↦ (m, (x, y))`, concrete exponential evaluations on `Bool` and `Fin 2`, and negative sharpness witnesses (non-commutativity of `internalComp`, failure of `ihom Bool` to preserve binary coproducts, and non-commutativity of `writerSelfEnrichedMonad (FreeMonoid Bool)`).

**Main declarations**

- `internalId`, `internalComp`, `internalId_comp`, `comp_internalId`, `internalComp_assoc`, `symmTranspose`, `symmTransposeIso`, `internalHom_preservesLimits_right`, `internalHom_flip_preservesLimits`, `internalHomColimitIsoLimit`, `exponentialIsoProdCurrying`, `exponentialIsoBinaryProdCurrying`, `exponentialIsoUnit`, `exponentialIsoTerminal`, `exponentialIsoProdRight`, `exponentialIsoBinaryProdRight`, `exponentialIsoCoprodLeft`, `exponentialIsoCoprodLeftCartesian`, `SelfEnrichedEndofunctor`, `enrichedRightStrength`, `enrichedTensorialStrength`, `SelfEnrichedMonad`, `rightStrengthOfMonoidalClosed`, `strongMonadOfSymmetricMonoidalClosed`, and `writerSelfEnrichedMonad` (all in `namespace PaperLib.CategoryTheory.Closed.InternalHom`).

**Sources**: [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Eilenberg & Kelly 1966](https://doi.org/10.1007/978-3-642-99902-4_22), *Closed categories*; [Kock 1970](https://doi.org/10.1007/bf01220868), *Monads on symmetric monoidal closed categories*; [Kock 1972](https://doi.org/10.1007/bf01304852), *Strong functors and monoidal monads*


### Left and Right Beck–Chevalley Transformations and Pullback Criteria

`PaperLib.CategoryTheory.Closed.LocallyCartesianClosed.BeckChevalley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Closed/LocallyCartesianClosed/BeckChevalley.lean) · 43 public theorems · 16 definitions · 1,031 lines

For a commutative square `sq : CommSq q s p x` in a category `C`, we construct the postcomposition 2-square on slice categories, its vertical mate `CommSq.leftBeckChevalley sq`, the conjugate pullback-commutation isomorphism `CommSq.pullbackCommIso sq`, the right (pushforward) Beck–Chevalley 2-square `CommSq.rightBeckChevalley sq` for exponentiable vertical morphisms, and the conjugate pushforward-commutation isomorphism `CommSq.pushforwardCommIso sq`. We establish rectangle pasting coherence, prove that both the left and right Beck–Chevalley transformations are natural isomorphisms if and only if `sq` is a pullback square, derive pushforward–counit interchange identities and section–retraction formulas, and provide positive and nontrivial negative invertibility witnesses on `ULift Bool`.

**Main definitions**

- `PaperLib.CategoryTheory.CommSq.overMapIso`, `PaperLib.CategoryTheory.CommSq.overMapTwoSquare`, `PaperLib.CategoryTheory.CommSq.leftBeckChevalley`, `PaperLib.CategoryTheory.CommSq.pullbackCommIso`, `PaperLib.CategoryTheory.CommSq.pullbackCommTwoSquare`, `PaperLib.CategoryTheory.CommSq.rightBeckChevalley`, `PaperLib.CategoryTheory.CommSq.pushforwardCommIso`: Beck–Chevalley 2-squares and commutation isomorphisms.
- `PaperLib.CategoryTheory.IsPullback.leftBeckChevalleyNatIso`, `PaperLib.CategoryTheory.IsPullback.rightBeckChevalleyNatIso`: left and right Beck–Chevalley natural isomorphisms on a pullback square.
- `PaperLib.CategoryTheory.IsPullback.leftBeckChevalleySection`, `PaperLib.CategoryTheory.IsPullback.rightBeckChevalleyRetraction`: Beck–Chevalley section and retraction induced by a pullback section.

**Main results**

- `PaperLib.CategoryTheory.ChosenPullbacksAlong.isPullback_obj`: chosen pullback square for `U : Over X`.
- `PaperLib.CategoryTheory.CommSq.pullbackCommTwoSquare_eq_hom`, `PaperLib.CategoryTheory.CommSq.conjugateEquiv_leftBeckChevalley`: unconditional invertibility of `pullbackCommTwoSquare` and conjugacy of left and right Beck–Chevalley transformations.
- `PaperLib.CategoryTheory.CommSq.leftBeckChevalley_vComp`, `PaperLib.CategoryTheory.CommSq.pullbackCommTwoSquare_hComp`, `PaperLib.CategoryTheory.CommSq.rightBeckChevalley_hComp`: rectangle pasting coherence.
- `PaperLib.CategoryTheory.CommSq.isIso_leftBeckChevalley_iff`, `PaperLib.CategoryTheory.CommSq.isIso_rightBeckChevalley_iff`: sharp pullback criteria for left and right Beck–Chevalley invertibility.
- `PaperLib.CategoryTheory.CommSq.map_pushforwardCommIso_hom_comp_counit_app`, `PaperLib.CategoryTheory.CommSq.map_pushforwardCommIso_inv_comp_rightBeckChevalley_comp_counit_app`, and `PaperLib.CategoryTheory.IsPullback.rightBeckChevalleyNatIso_inv_comp_pushforwardCommIso_counit_app` (pushforward–counit interchange and counit factorizations).
- `PaperLib.CategoryTheory.IsPullback.leftBeckChevalleySection_comp`, `PaperLib.CategoryTheory.IsPullback.rightBeckChevalley_comp_retraction`: section and retraction identities induced by a pullback section.
- `PaperLib.CategoryTheory.not_isIso_leftBeckChevalley_of_eq_comp`, `PaperLib.CategoryTheory.not_isIso_rightBeckChevalley_of_eq_comp`, `PaperLib.CategoryTheory.isIso_leftBeckChevalley_id_uliftBool`, `PaperLib.CategoryTheory.isIso_rightBeckChevalley_id_uliftBool`, `PaperLib.CategoryTheory.exists_uliftBool_commSq_not_isIso_leftBeckChevalley`, `PaperLib.CategoryTheory.exists_uliftBool_commSq_not_isIso_rightBeckChevalley`: positive and nontrivial negative Beck–Chevalley invertibility witnesses.

**Literature-linked results**

- *theorem, exact match* — Invertibility of both the existential (Σ) and universal (Π) Beck-Chevalley natural transformations over pullback squares in a locally cartesian closed category, related as conjugate mates. (6 declarations; Seely 1984)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Seely 1984](https://doi.org/10.1017/s0305004100061284), *Locally cartesian closed categories and type theory*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Adjoint Triples, Mate Identity Squares, and Mate–Counit Interchange

`PaperLib.CategoryTheory.Closed.LocallyCartesianClosed.Mates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Closed/LocallyCartesianClosed/Mates.lean) · 29 public theorems · 2 definitions · 408 lines

General 2-categorical calculus of mates and conjugates for adjunctions, uniqueness of adjoints, and adjoint triples, providing foundational adjunction infrastructure for Beck–Chevalley transformations and dependent pushforwards in locally Cartesian closed categories.

**Main definitions**

- `PaperLib.CategoryTheory.TwoSquare.unitSquare`, `PaperLib.CategoryTheory.TwoSquare.counitSquare`: unit and counit 2-squares as mates of identity 2-squares.

**Main results**

- `PaperLib.CategoryTheory.TwoSquare.mateEquiv_hId`, `PaperLib.CategoryTheory.TwoSquare.mateEquiv_symm_vId`: mates of horizontal and vertical identity 2-squares across `(adj, adj)`.
- `PaperLib.CategoryTheory.TwoSquare.unitSquare_vComp_counitSquare_eq_mateEquiv`, `PaperLib.CategoryTheory.TwoSquare.unitSquare_vComp_counitSquare`, `PaperLib.CategoryTheory.TwoSquare.counitSquare_hComp_unitSquare`: recovery of both triangle identities via mate pasting.
- `PaperLib.CategoryTheory.conjugateEquiv_eq_id_iff`, `PaperLib.CategoryTheory.conjugateEquiv_symm_eq_id_iff`: self-conjugate fixed-point criteria for natural endomorphisms of left and right adjoints.
- `PaperLib.CategoryTheory.TwoSquare.isIso_unitSquare_id`, `PaperLib.CategoryTheory.TwoSquare.not_isIso_unitSquare_tensorProductAdjunction_ulift_bool`: positive and nontrivial negative invertibility witnesses for mates of identity 2-squares.
- `PaperLib.CategoryTheory.Adjunction.rightAdjointUniq_ofNatIsoLeft`, `PaperLib.CategoryTheory.Adjunction.leftAdjointUniq_ofNatIsoRight`: identification of uniqueness isomorphisms of transported adjunctions with `CategoryTheory.conjugateIsoEquiv`.
- `PaperLib.CategoryTheory.Adjunction.conjugateEquiv_id_comp_counit`, `PaperLib.CategoryTheory.Adjunction.conjugateEquiv_comp_id_unit`, `PaperLib.CategoryTheory.Adjunction.Triple.conjugateEquiv_counit`, `PaperLib.CategoryTheory.Adjunction.Triple.conjugateEquiv_unit`: conjugate unit and counit relations in an adjoint triple.
- `PaperLib.CategoryTheory.Adjunction.map_conjugateEquiv_comp_counit_app`, `PaperLib.CategoryTheory.Adjunction.whiskerRight_conjugateEquiv_comp_counit`, `PaperLib.CategoryTheory.Adjunction.map_conjugateIsoEquiv_inv_comp_mateEquiv_comp_counit_app`, `PaperLib.CategoryTheory.Adjunction.inv_mateEquiv_comp_map_conjugateEquiv_comp_counit_app`: mate–counit interchange identities and isomorphism factorizations.

**Literature-linked results**

- *theorem, exact match* — Kelly-Street pasting calculus for mates and conjugate natural transformations across adjunctions and adjoint triples. (7 declarations; Kelly & Street 1974)

**Sources**: [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*; [Riehl 2014](https://doi.org/10.1017/cbo9781107261457), *Categorical Homotopy Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Slice Adjoint Triples, Locally Cartesian Closed Categories, and Lattice Characterizations

`PaperLib.CategoryTheory.Closed.LocallyCartesianClosed.Over` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Closed/LocallyCartesianClosed/Over.lean) · 40 public theorems · 17 definitions · 797 lines

Conjugate characterizations of pullback and pushforward composition isomorphisms, slice adjoint triples `Over.map p ⊣ pullback p ⊣ pushforward p`, the equivalence between exponentiability of morphisms into `X` and Cartesian closure (`MonoidalClosed`) of slice categories `Over X`, conjugacy of slice product and exponential natural transformations, and order-theoretic characterizations and witnesses on Heyting algebras and lattices.

**Main definitions**

- `PaperLib.CategoryTheory.IsLocallyCartesianClosed`: locally Cartesian closed predicate on a category with chosen pullbacks.
- `PaperLib.CategoryTheory.ChosenPullbacksAlong.sliceAdjointTriple`, `PaperLib.CategoryTheory.ChosenPullbacksAlong.sliceProd`, `PaperLib.CategoryTheory.ChosenPullbacksAlong.sliceExp`, `PaperLib.CategoryTheory.ChosenPullbacksAlong.sliceProdExpAdj`: slice adjoint triples, slice binary product and exponential endofunctors, and their adjunction.
- `PaperLib.CategoryTheory.ChosenPullbacksAlong.closedOver`, `PaperLib.CategoryTheory.ChosenPullbacksAlong.monoidalClosedOver`, `PaperLib.CategoryTheory.ChosenPullbacksAlong.exponentiableMorphismOfClosed`: explicit constructions between exponentiable morphisms and slice `Closed` / `MonoidalClosed` structures.
- `PaperLib.CategoryTheory.ChosenPullbacksAlong.sliceProdMap`, `PaperLib.CategoryTheory.ChosenPullbacksAlong.sliceExpMap`: induced slice product and exponential natural transformations.
- `PaperLib.CategoryTheory.SemilatticeInf.chosenPullbacksAlong`, `PaperLib.CategoryTheory.SemilatticeInf.chosenPullbacks`, `PaperLib.CategoryTheory.HeytingAlgebra.exponentiableMorphism`, `PaperLib.CategoryTheory.DiamondLattice`: poset chosen pullbacks, Heyting pushforwards, and the five-element diamond lattice $M_3$.

**Main results**

- `PaperLib.CategoryTheory.ChosenPullbacksAlong.pullbackId_eq_conjugateIsoEquiv`, `PaperLib.CategoryTheory.ChosenPullbacksAlong.pullbackComp_eq_conjugateIsoEquiv`, `PaperLib.CategoryTheory.ExponentiableMorphism.pushforwardId_eq_conjugateIsoEquiv`, `PaperLib.CategoryTheory.ExponentiableMorphism.pushforwardComp_eq_conjugateIsoEquiv`: pullback and pushforward identity and composition isomorphisms as `CategoryTheory.conjugateIsoEquiv`.
- `PaperLib.CategoryTheory.ChosenPullbacksAlong.isExponentiable_iff_nonempty_closed`, `PaperLib.CategoryTheory.isLocallyCartesianClosed_iff_forall_nonempty_monoidalClosed_over`, and `ChosenPullbacksAlong.forall_isExponentiable_over_iff_nonempty_monoidalClosed`: equivalence between exponentiability and slice `Closed` / `MonoidalClosed` structure.
- `PaperLib.CategoryTheory.ChosenPullbacksAlong.conjugateEquiv_sliceProdMap`: conjugacy of induced slice product and exponential natural transformations.
- `PaperLib.CategoryTheory.HeytingAlgebra.isLocallyCartesianClosed`, `PaperLib.CategoryTheory.Lattice.inf_sup_left_of_isLocallyCartesianClosed`, `PaperLib.CategoryTheory.isLocallyCartesianClosed_bool`, `PaperLib.CategoryTheory.not_isLocallyCartesianClosed_diamondLattice`: local Cartesian closure of Heyting algebras, lattice distributivity from local Cartesian closure, and nontrivial positive and negative witnesses.

**Literature-linked results**

- *theorem, exact match* — Equivalence between exponentiability of all morphisms and cartesian closedness of all slice categories, together with the characterization on posets via Heyting algebras and failure on the non-distributive diamond lattice M_3. (6 declarations; Johnstone 2002)
- *theorem, close match* — Pseudofunctoriality and conjugate coherence of pullback and dependent-product functors between slice categories. (3 declarations; Carboni & Rosolini 2000)

**Sources**: [Seely 1984](https://doi.org/10.1017/s0305004100061284), *Locally cartesian closed categories and type theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Carboni & Rosolini 2000](https://doi.org/10.1016/s0022-4049(99)00192-9), *Locally cartesian closed exact completions*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Local Cartesian Closure and Universal Colimits in Presheaf Categories and Simplicial Sets

`PaperLib.CategoryTheory.Closed.LocallyCartesianClosed.Presheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Closed/LocallyCartesianClosed/Presheaf.lean) · 24 public theorems · 10 definitions · 739 lines

This module establishes that every locally Cartesian closed category has pullback-preserving slice base-change functors `Over.pullback f` and universal colimits of every existing shape, constructs an explicit dependent-product slice pushforward `overPushforward f` right adjoint to `Over.pullback f` in any functor-to-types category `D ⥤ Type (max w v u)` (including all presheaf categories `Cᵒᵖ ⥤ Type (max w v u)`), and specializes local Cartesian closure and universal colimits to simplicial sets `SSet.{u}` with concrete nontrivial witnesses.

**Main definitions**

- **Slice pushforward for `D ⥤ Type (max w v u)` (`PaperLib.CategoryTheory.FunctorToTypes`)**:
- `PaperLib.CategoryTheory.FunctorToTypes.chosenPullbacks`, `PaperLib.CategoryTheory.FunctorToTypes.OverPushforwardObj`, `PaperLib.CategoryTheory.FunctorToTypes.overPushforwardObjFunctor`, `PaperLib.CategoryTheory.FunctorToTypes.overPushforward`, `PaperLib.CategoryTheory.FunctorToTypes.overPullbackPushforwardAdj`.
- **Simplicial sets (`PaperLib.SSet`)**:
- `PaperLib.SSet.chosenPullbacks`.

**Main results**

- **Universal colimits from local Cartesian closure (`PaperLib.CategoryTheory`)**:
- `PaperLib.CategoryTheory.IsLocallyCartesianClosed.isLeftAdjoint_pullback`, `PaperLib.CategoryTheory.IsLocallyCartesianClosed.preservesColimitsOfSize_pullback`, `PaperLib.CategoryTheory.IsLocallyCartesianClosed.preservesFiniteColimits_pullback`, `PaperLib.CategoryTheory.IsLocallyCartesianClosed.hasUniversalColimitsOfShape`.
- **Local Cartesian closure and universal colimits for `D ⥤ Type (max w v u)`**:
- `PaperLib.CategoryTheory.FunctorToTypes.isLocallyCartesianClosed`, `PaperLib.CategoryTheory.FunctorToTypes.preservesColimitsOfSize_pullback`, `PaperLib.CategoryTheory.FunctorToTypes.preservesFiniteColimits_pullback`, `PaperLib.CategoryTheory.FunctorToTypes.hasUniversalColimitsOfShape`.
- **Simplicial sets (`PaperLib.SSet`)**:
- `PaperLib.SSet.isLocallyCartesianClosed`, `PaperLib.SSet.preservesColimitsOfSize_pullback`, `PaperLib.SSet.preservesFiniteColimits_pullback`, `PaperLib.SSet.hasUniversalColimitsOfShape`.

**Literature-linked results**

- *theorem, exact match* — Local cartesian closedness and universality of colimits under pullback in presheaf categories (including simplicial sets). (5 declarations; Mac Lane & Moerdijk 1992)

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Closed Structures on Monoidal Ideal Quotients and Whiskering Congruence

`PaperLib.CategoryTheory.Closed.MonoidalClosedQuotient` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Closed/MonoidalClosedQuotient.lean) · 64 public theorems · 10 definitions · 1,109 lines

This module develops the bridge between tensor ideals (`TauCeti.MonoidalIdeal`) in a monoidal preadditive closed category `C` and internal Hom structures on the quotient category `TauCeti.MonoidalQuotient I`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.Closed.monoidalIdealBot`, `PaperLib.CategoryTheory.Closed.monoidalIdealTop`, `PaperLib.CategoryTheory.Closed.monoidalIdealInf`, the `scoped` partial order and bounded order instances on `TauCeti.MonoidalIdeal C`, and inclusion characterization `PaperLib.CategoryTheory.Closed.monoidalIdeal_le_iff`.
- `PaperLib.CategoryTheory.Closed.IsClosedCompatible`: predicate requiring `(ihom A).map` to preserve membership in `I` for every `A : C`.
- `PaperLib.CategoryTheory.Closed.quotientIhom`, `PaperLib.CategoryTheory.Closed.quotientIhomAdjunction`, `PaperLib.CategoryTheory.Closed.monoidalClosedOfClosedCompatible`: descent of `(ihom A)`, the tensor-Hom adjunction, and the `MonoidalClosed` structure to `TauCeti.MonoidalQuotient I`.
- `PaperLib.CategoryTheory.Closed.scalarTorsionIdeal`, `PaperLib.CategoryTheory.Closed.monoidalIdealOfTensorLeftKernel`: scalar torsion tensor ideals and tensor-left kernel ideals in braided monoidal preadditive categories.

**Main results**

- **Whiskering and tensor congruence**: `PaperLib.CategoryTheory.Closed.monoidalIdeal_whisker_congruence_simp`, `PaperLib.CategoryTheory.Closed.monoidalIdeal_whiskerRight_congruence_simp`, `PaperLib.CategoryTheory.Closed.monoidalIdeal_tensorHom_congruence`, `PaperLib.CategoryTheory.Closed.toMonoidalQuotient_map_tensorHom_eq_zero_of_left`, and `PaperLib.CategoryTheory.Closed.toMonoidalQuotient_map_tensorHom_eq_zero_of_right`.
- **Additivity and linearity of closed operations**: preservation of `0`, `+`, negation, subtraction, and scalar multiplication under `MonoidalClosed.uncurry`, `MonoidalClosed.curry`, `(ihom A).map`, and `(MonoidalClosed.pre f).app`, together with `scoped` additive and linear instances `PaperLib.CategoryTheory.Closed.instAdditiveIhom` and `PaperLib.CategoryTheory.Closed.instLinearIhom`.
- **Closed-compatible tensor ideals**: currying characterizations (`PaperLib.CategoryTheory.Closed.isClosedCompatible_iff_curry_mem`, `PaperLib.CategoryTheory.Closed.isClosedCompatible_iff_rel_curry`), precomposition stability (`PaperLib.CategoryTheory.Closed.IsClosedCompatible.pre_app_mem`), and closure under `⊥`, `⊤`, and `monoidalIdealInf`.
- **Descent of the monoidal closed structure**: uniqueness (`PaperLib.CategoryTheory.Closed.quotientIhom_unique`), compatibility of `ihom.ev`, `ihom.coev`, `curry`, `uncurry`, and `pre` with `TauCeti.toMonoidalQuotient I`, and the exact characterization `PaperLib.CategoryTheory.Closed.isClosedCompatible_iff_quotient_preserves_eval_curry`.
- **Canonical classes**: left rigid categories (`PaperLib.CategoryTheory.Closed.isClosedCompatible_of_leftRigid`, `PaperLib.CategoryTheory.Closed.quotientLeftRigidIhomIsoTensorLeft`, `PaperLib.CategoryTheory.Closed.quotientLeftRigidIhomIsoTensorLeft_hom_app`, and `PaperLib.CategoryTheory.Closed.quotientLeftRigidIhomIsoTensorLeft_inv_app`) and scalar torsion ideals (`PaperLib.CategoryTheory.Closed.isClosedCompatible_scalarTorsionIdeal`).

**Sources**: [Day 1972](https://doi.org/10.1016/0022-4049(72)90021-7), *A reflection theorem for closed categories*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*


### Pointed Smash, Tensor, Internal Hom, and Currying Interoperability Bridge

`PaperLib.CategoryTheory.Closed.PointedSmashClosed` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Closed/PointedSmashClosed.lean) · 104 public theorems · 12 definitions · 1,320 lines

This module develops an explicit interoperability bridge between the smash-product monoidal closed structure on `Pointed` (`TauCeti.CategoryTheory.Category.Pointed.Closed`), Mathlib's general `MonoidalClosed` and `EnrichedOrdinaryCategory` APIs, and pointwise bilinear maps on products collapsing the wedge.

**Main results**

- **Basepoint-collapse and zero-morphism API**: `pointedZeroHom` (the constant basepoint morphism), composition absorption laws, pointwise basepoint-collapse identities for `Pointed.tensorHomEquiv`, `ihom.ev`, `ihom.coev`, `MonoidalClosed.curry`, and `MonoidalClosed.uncurry`, together with the `@[simp]` evaluation identity `pointedTensorHomEquiv_evaluation_simp`, the dual coevaluation identity `pointedTensorHomEquiv_coevaluation_simp`, and whisker naturality lemmas.
- **Product-domain bilinear pointed maps and currying symmetry**: `pointedSmashHomEquivProdMaps` identifying `X ⊗ Y ⟶ Z` with functions `X × Y → Z` vanishing on the wedge `(X × {Y.point}) ∪ ({X.point} × Y)`, and the symmetry equivalence `pointedCurrySymmEquiv` compatible with `Pointed.tensorHomEquiv` and `(β_ X Y)`.
- **Enriched evaluation, coevaluation, internal identity, precomposition, and composition**: Explicit pointwise `@[simp]` formulas for `MonoidalClosed.id`, `MonoidalClosed.pre`, `MonoidalClosed.compTranspose`, `MonoidalClosed.comp`, `MonoidalClosed.curry'`, and `MonoidalClosed.uncurry'`, internal associativity and unitality, and exact identification with `eId`, `eComp`, `eHomWhiskerLeft`, `eHomWhiskerRight`, and `eHomEquiv` (`pointedEnriched_eId_eq`, `pointedEnriched_eComp_eq`, `pointedEnriched_eHomWhiskerLeft_eq`, `pointedEnriched_eHomWhiskerRight_eq`, `pointedEnriched_eHomEquiv_eq`, `pointedEnriched_eHomEquiv_symm_eq`, `pointedEnriched_eHomEquiv_comp`).
- **Iterated exponential and unit exponential laws**: `pointedIhomExpRightIso`, `pointedIhomSwapIso`, the associative currying isomorphism `pointedIhomSmashAssocExponentialIso` and theorem `pointedIhom_smashAssoc_exponentialIso` (`[X ∧ Y, Z]_* ≅ [X, [Y, Z]_*]_*`) with naturality, compatibility with `MonoidalClosed.ihomCurryIso`, and associativity pentagon coherence, as well as `pointedUnitIhomIso` matching `MonoidalClosed.unitIsoSelf`.
- **Private non-vacuity and sharpness checks**: Private finite checks on `Pointed.of false` and `Pointed.of (0 : Fin 3)` separating non-basepoint morphisms, witnessing non-trivial and non-commutative internal composition and exponential currying, together with private universe-polymorphic sharpness checks.
- All results in this module are proved under standard Lean axioms.

**Literature-linked results**

- *theorem, close match* — Tensor-hom currying adjunction (X ∧ Y →* Z) ≃ (X →* Y →* Z), internal hom composition, Kelly self-enrichment axioms, and exponential associativity isomorphism. (7 declarations; Kelly 2005; May 1972; Riehl 2017)

**Sources**: [Kelly 2005](http://www.tac.mta.ca/tac/reprints/articles/10/tr10abs.html), *Basic concepts of enriched category theory*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; Hatcher 2002, *Algebraic topology*; [May 1972](https://doi.org/10.1007/bfb0067491), *The Geometry of Iterated Loop Spaces*


### Rigid Duality, Closed Internal Hom, and Right-Tensor Adjunction Bridges

`PaperLib.CategoryTheory.Closed.RigidClosedBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Closed/RigidClosedBridge.lean) · 90 public theorems · 13 definitions · 1,405 lines

Unifies rigid duality, closed internal homs, right-tensor adjunctions, dual Hopf structures, dual equivalences, and strong monoidal functor comparisons:

1. Exact pairings, closed internal homs (`exactPairingClosedInternalHomIso`), and `exactPairingTensorRightAdjunction`.
2. Preservation of adjunctions, evaluations, and unit hom isomorphisms under strong monoidal functors.
3. Unit duals, `dualOne`, and `dualHopfObj` compatibility with `rightDualEquivalence` (`rightDualEquivalenceDualOneIso`) and monoidal functors.
4. Coherence of `rightDualEquivalence`, `leftDualEquivalence`, `doubleRightDualEquivalence`, and `(leftDualEquivalence C).trans (rightDualEquivalence C).symm`.
5. Double dual commutation for strong monoidal functors (`mapHasDualDoubleDualCommIso`).

**Public declarations** (extracted from source; the module docstring lists none)

`exactPairingClosedInternalHomIso`, `exactPairingClosedInternalHomIso_def`, `exactPairingClosedInternalHomIso_hom`, `exactPairingClosedInternalHomIso_inv`, `whiskerLeft_exactPairingClosedInternalHomIso_inv_comp_ev`, `whiskerLeft_exactPairingClosedInternalHomIso_hom_comp_evaluation`, `exactPairingClosedInternalHomIso_unit`, `braidedClosedInternalHomAdjunction`, `braidedClosedInternalHomAdjunction_def`, `braidedClosedInternalHomAdjunction_unit_app`, `braidedClosedInternalHomAdjunction_counit_app`, `braidedClosedInternalHomAdjunction_homEquiv`, `braidedExactPairingClosedInternalHomIso`, `braidedExactPairingClosedInternalHomIso_eq_rightAdjointUniq`, `braidedExactPairingClosedInternalHomIso_hom`, `braidedExactPairingClosedInternalHomIso_inv`, `whiskerLeft_braidedExactPairingClosedInternalHomIso_inv_comp_ev`, `braidedHasRightDualClosedInternalHomIso`, `braidedHasRightDualClosedInternalHomIso_def`, `braidedHasRightDualClosedInternalHomIso_hom`, `braidedHasRightDualClosedInternalHomIso_inv`, `exactPairingTensorRightAdjunction_unit_compat`, `exactPairingTensorRightAdjunction_counit_compat`, `exactPairing_iff_tensorRightAdjunction`, `exactPairingOfTensorRightAdjunction_exactPairingTensorRightAdjunction`, `exactPairingTensorRightAdjunction_exactPairingOfTensorRightAdjunction`, `dualTensorIhom_isIso_iff_app_isIso`, `closed_hasLeftDual_iff_dualTensorIhom_isIso`, `exactPairing_dualTensorIhom_factorization`, `mapExactPairing_tensorAdjunction_unit`, `mapExactPairing_tensorAdjunction_counit`, `mapExactPairing_tensorAdjunction_homEquiv`, `mapExactPairing_tensorAdjunction_homEquiv_symm`, `mapExactPairing_tensorAdjunction_natural`, `mapExactPairing_ihomComparison_app`, `mapExactPairing_closedEvaluation_preservation_left`, `mapExactPairing_closedEvaluation_preservation_right`, `mapExactPairing_closedEvaluation_preservation`, `mapExactPairing_closedCoevaluation_preservation`, `mapExactPairing_ofTensorRightAdjunction_compat` …

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Kassel 1995](https://doi.org/10.1007/978-1-4612-0783-2), *Quantum Groups*; [Kelly & Laplaza 1980](https://doi.org/10.1016/0022-4049(80)90101-2), *Coherence for compact closed categories*; [Day 1970](https://doi.org/10.1007/bfb0060438), *On closed categories of functors*


