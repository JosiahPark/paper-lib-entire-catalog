# Kan Extension

Area `PaperLib.CategoryTheory.KanExtension` of DeepMind's PaperLib: 11 modules, 384 public theorems, 211 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `DGHomotopyPullbackLoopInterop/LoopPullbackBridge` | 14 | DG Homotopy Pullback Cocone Fibers and Double-Loop Homology Coherence |
| `DensityComonad` | 22 | Density Comonads, Coalgebra Triangles, and Adjunction Composition |
| `GermComonad` | 10 | Pointwise Left Kan Extensions via Powers and Germ Comonads in `Type u` |
| `GradedObject/KanExtension` | 47 | Left Kan Extensions, Reindexing Coherence, and Shift-Invariant Totalization |
| `GradedObject/ProductPushforward` | 49 | Covariant Product Pushforward and Right Kan Extensions of Graded Objects |
| `LocalKanPreorder/TriangleAdjunction` | 36 | Triangle Adjunction Characterizations, Weak Local Kan Extensions, and Monoidal Preorders |
| `NuclearTraceClassInterop/PivotalDualNuclearTraceClassBridge` | 52 | Pivotal Dualities, Nuclearity, and Trace-Class Interoperability |
| `OppositePresheafLan` | 14 | Pointwise Left Kan Extensions of Presheaves and Finite-Limit Preservation |
| `PointwiseColimit` | 50 | Pointwise Colimit Presentation and Subfunctor Saturation for Left Kan Extensions |
| `PointwiseCore/EndsCoendsCodensity` | 50 | Pointwise Kan Extensions, Ends, Coends, and Codensity Monads |
| `RelAdjKanUnitInterop/RelativeUnitKan` | 40 | Relative Adjunction Unit Transpositions, Kan-Extension Bridges, and Monoidal Quotient Descent |

### DG Homotopy Pullback Cocone Fibers and Double-Loop Homology Coherence

`PaperLib.CategoryTheory.KanExtension.DGHomotopyPullbackLoopInterop.LoopPullbackBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/DGHomotopyPullbackLoopInterop/LoopPullbackBridge.lean) · 14 public theorems · 5 definitions · 824 lines

Flags: 1 formalization caveat

This module connects enriched DG homotopy pullbacks (`CategoryTheory.EnrichedFunctor.homotopyPullbackDGMap`, `homotopyPullbackDGFst`, `homotopyPullbackDGSnd`, and `pathDG`) with shifted hom-complex fibers, zero-augmentation single-object DG categories (`DGSingleObj`), and double-loop singular/cubical homology Hurewicz isomorphisms.

**Main Results**

- `homotopyPullbackDGMap_projection_natural`: naturality of `homotopyPullbackDGFst` and `homotopyPullbackDGSnd` with `homotopyPullbackDGMap` on objects, homotopy categories, and quasi-equivalence homology isomorphisms.
- `homotopyPullbackCoconeFiber`: shifted hom-complex kernel of `(fst, snd)` inside `homotopyPullbackHomComplex`, together with its shift-degree cohomology equivalence `coconeFiberHomologyLinearEquiv : (homotopyPullbackCoconeFiber F₁ F₂ X Y).homology n ≃ₗ[R] DGCohomology R (n - 1) (F₁.obj X.fst) (F₂.obj Y.snd)`.
- `homotopyPullbackDGMap_pathSpace_fiber`: specialization of `homotopyPullbackDGMap` to `pathDG` and homotopy fibers over zero-augmentation single-object DG categories, commuting with projections and shift-degree homology on `homotopyPullbackCoconeFiber`.
- `doubleLoop_homologyAddEquiv_coherence`: unified coherence diagram across `TauCeti.doubleLoopSpaceHomologyAddEquiv`, `TauCeti.MooreLoopSpace.doubleHomologyAddEquiv`, `TauCeti.MooreLoopSpace.doubleCubicalHomologyAddEquiv`, `doubleFirstHomologyAddEquiv`, `doubleFirstCubicalHomologyAddEquiv`, and `CochainComplex` / `DGCohomology` via `ComplexShape.embeddingDownNat`.
- All results are proved under standard Lean axioms.

**Sources**: [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Keller 2006](https://doi.org/10.4171/022-2/8), *On differential graded categories*


### Density Comonads, Coalgebra Triangles, and Adjunction Composition

`PaperLib.CategoryTheory.KanExtension.DensityComonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/DensityComonad.lean) · 22 public theorems · 28 definitions · 1,464 lines

Develops the general 2-categorical theory of density comonads, Street's correspondence between comonad morphisms and coalgebra functors over the base category, Mac Lane's uniqueness of the Eilenberg–Moore comonad comparison functor, Dubuc's universal property of the canonical coalgebra lift of a diagram into its density comonad coalgebras, dense functors without fullness assumptions, and composition of left Kan extensions and density comonads with adjunctions (together with a finite-poset sharpness counterexample).

**Main declarations**

- `Comonad.coalgebraFunctorOfComonadHom_faithful`, `Comonad.coalgebraFunctorOfComonadHom_full`, `Comonad.comonadHomOfCoalgebraFunctorOver`, `Comonad.comonadHomEquivCoalgebraFunctorOver`, `Comonad.comparison_forget_eq`, `Comonad.comparison_unique`: faithfulness and monic fullness of coalgebra pushforwards, Street's bijection over the base, and uniqueness of `Comonad.comparison`.
- `Functor.densityCounit`, `Functor.densityComul`, `Functor.densityComonad`, `Functor.densityComonadCongrIso`: the density comonad `Lan_P P` and its isomorphism invariance.
- `Functor.instIsDenseId`, `Functor.isDense_of_fullyFaithful_restrictedYoneda`, `Functor.isDense_iff_fullyFaithful_restrictedYoneda_general`, `Functor.isDense_iff_pointwise_densityComonad_iso_id`: Mac Lane's nerve and density-comonad characterizations of dense functors without fullness assumptions.
- `Functor.isLeftKanExtension_comp_adjunctions`, `Functor.hasLeftKanExtension_comp_adjunctions`, `Functor.leftKanExtensionCompAdjunctionsIso`, `Functor.sandwichComonad`, `Functor.densityComonadCompLeftAdjointIso`, `Functor.densityComonadCompOfIsDenseIso`, `Adjunction.hasLeftKanExtension_left`, `Adjunction.densityComonadIsoToComonad`, `Functor.hasLeftKanExtension_of_restrictedShrinkYoneda`, `Functor.densityComonadIsoRestrictedShrinkYoneda`, `Functor.FiveElemNonJoinPoset`, `Functor.not_hasLeftKanExtension_of_comp_adjunctions`: left Kan extensions and density comonads composed with adjunctions and presheaf nerves, plus a 5-element poset converse counterexample.
- `Functor.densityLift`, `Functor.densityComonadHomOfLift`, `Functor.comonadHomEquivDensityLift`, `Functor.coalgebraFunctorEquivDensityLift`, `Functor.hasTerminal_densityCoalgebra_iff_hasColimit`, `Functor.densityTerminalCoalgebraIsoColimit`: Dubuc's universal coalgebra lift and terminal coalgebra / colimit correspondence.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Dubuc 1970](https://doi.org/10.1007/bfb0060485), *Kan extensions in Enriched Category Theory*; Riehl 2017, *Category theory in context*; [Street 1972](https://doi.org/10.1016/0022-4049(72)90019-9), *The formal theory of monads*


### Pointwise Left Kan Extensions via Powers and Germ Comonads in `Type u`

`PaperLib.CategoryTheory.KanExtension.GermComonad` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/GermComonad.lean) · 10 public theorems · 14 definitions · 417 lines

Proves that any existing left Kan extension into a category with small powers indexed by hom-sets of a locally small target category is automatically pointwise (in particular for `Type u`-valued diagrams), constructs the explicit germ coend quotient `KanGerm F P c` and its isomorphism with the category-of-elements colimit `colimit ((Elements.π P).op ⋙ F.op ⋙ yoneda.obj c)`, and establishes the canonical comonad isomorphism `P.densityComonad ≅ P.germComonad` for small diagrams `P : B ⥤ Type u`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Functor.isPointwiseLeftKanExtensionOfHasProducts`, `CategoryTheory.Functor.isPointwiseLeftKanExtensionTypes`: automatic pointwiseness of existing left Kan extensions into categories admitting powers (in particular `Type u`).
- `CategoryTheory.Functor.KanGermRel`, `CategoryTheory.Functor.KanGerm`, `CategoryTheory.Functor.KanGerm.mk`, `CategoryTheory.Functor.KanGerm.map`, `CategoryTheory.Functor.kanGermFunctor`, `CategoryTheory.Functor.kanGermUnit`, `CategoryTheory.Functor.isPointwiseLeftKanExtensionKanGerm`, `CategoryTheory.Functor.kanGermObjIsoElementsColimit`: the explicit germ coend presentation of `(Lan_F P)(c)` in `Type u` and its category-of-elements colimit isomorphism.
- `CategoryTheory.Functor.germCounit`, `CategoryTheory.Functor.germComul`, `CategoryTheory.Functor.germComonad`, `CategoryTheory.Functor.densityComonadIsoGermComonad`: the explicit germ comonad on `Type u` with counit `[f]_x ↦ f(x)` and comultiplication `[f]_x ↦ [y ↦ [f]_y]_x`, and its canonical isomorphism with `P.densityComonad`.

**Main results**

- `CategoryTheory.Functor.KanGerm.mk_step`, `CategoryTheory.Functor.KanGerm.map_mk`, `CategoryTheory.Functor.KanGerm.map_id`, `CategoryTheory.Functor.KanGerm.map_comp`: restriction equivalence and functoriality laws for germ representatives.
- `CategoryTheory.Functor.kanGermFunctor_obj`, `CategoryTheory.Functor.kanGermFunctor_map_apply`, `CategoryTheory.Functor.kanGermUnit_app_apply`: evaluation lemmas for the germ Kan extension functor and its canonical unit.
- `CategoryTheory.Functor.germComonad_ε_app_mk`, `CategoryTheory.Functor.germComonad_δ_app_mk`, `CategoryTheory.Functor.hasLeftKanExtension_self_types`: evaluation of the germ comonad counit and comultiplication, and existence of the self-extension `Lan_P P` for `P : B ⥤ Type u`.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Dubuc 1970](https://doi.org/10.1007/bfb0060485), *Kan extensions in Enriched Category Theory*


### Left Kan Extensions, Reindexing Coherence, and Shift-Invariant Totalization

`PaperLib.CategoryTheory.KanExtension.GradedObject.KanExtension` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/GradedObject/KanExtension.lean) · 47 public theorems · 26 definitions · 985 lines

Viewing an `I`-graded object in `C` as a discrete diagram `I → C`, contravariant pullback `CategoryTheory.GradedObject.comap C p` along an index map `p : I → J` admits a left Kan extension given by the fiberwise coproduct pushforward `CategoryTheory.GradedObject.map C p`.

**Main definitions**

- `PaperLib.CategoryTheory.GradedObject.mapHomEquiv`, `PaperLib.CategoryTheory.GradedObject.mapComapAdjunction`, `PaperLib.CategoryTheory.GradedObject.mapAdditive`, `PaperLib.CategoryTheory.GradedObject.mapLinear`: objectwise left Kan extension Hom equivalence, the global adjunction `map C p ⊣ comap C p`, and additive/`R`-linear functor instances.
- `PaperLib.CategoryTheory.GradedObject.cofanMapObjEquiv`, `PaperLib.CategoryTheory.GradedObject.cofanMapObjEquivIsColimit`, `PaperLib.CategoryTheory.GradedObject.hasMap_equiv`, `PaperLib.CategoryTheory.GradedObject.mapObjEquivIso`, `PaperLib.CategoryTheory.GradedObject.mapEquivIsoComapSymm`, `PaperLib.CategoryTheory.GradedObject.mapObjIdIso`, `PaperLib.CategoryTheory.GradedObject.mapIdIso`, `PaperLib.CategoryTheory.GradedObject.mapObjCompIso`, `PaperLib.CategoryTheory.GradedObject.mapCompIso`: bijection collapse without global coproduct assumptions, identity and composition coherences.
- `PaperLib.CategoryTheory.GradedObject.cofanSingleMapObjInj`, `PaperLib.CategoryTheory.GradedObject.cofanSingleMapObjDesc`, `PaperLib.CategoryTheory.GradedObject.cofanSingleMapObj`, `PaperLib.CategoryTheory.GradedObject.cofanSingleMapObjIsColimit`, `PaperLib.CategoryTheory.GradedObject.hasMap_singleObj`, `PaperLib.CategoryTheory.GradedObject.singleMapObjIso`, `PaperLib.CategoryTheory.GradedObject.singleCompMapIso`: single-degree pushforward without global coproduct assumptions.
- `PaperLib.CategoryTheory.GradedObject.fullyFaithfulMapOfInjective`: full faithfulness of `map C p` along an injective reindexing map `p`.
- `PaperLib.CategoryTheory.GradedObject.mapObjTotalIso`, `PaperLib.CategoryTheory.GradedObject.mapCompTotalIso`, `PaperLib.CategoryTheory.GradedObject.comapEquivObjTotalIso`, `PaperLib.CategoryTheory.GradedObject.comapEquivTotalIso`, `PaperLib.CategoryTheory.GradedObject.shiftTranslateEquiv`, `PaperLib.CategoryTheory.GradedObject.shiftCompTotalIso`: Fubini totalization isomorphisms and `ℤ`-shift invariance of `total`.

**Main results**

- `PaperLib.CategoryTheory.GradedObject.hasColimitsOfShape_fiber_comp`: closure of fiberwise discrete colimits under composition of index maps.
- `PaperLib.CategoryTheory.GradedObject.hasColimitsOfShape_fiber_of_injective`, `PaperLib.CategoryTheory.GradedObject.isIso_mapComapAdjunction_unit_of_injective`, `PaperLib.CategoryTheory.GradedObject.full_map_of_injective`, `PaperLib.CategoryTheory.GradedObject.faithful_map_of_injective`: invertibility of the adjunction unit and full faithfulness along injective reindexing maps.
- `PaperLib.CategoryTheory.GradedObject.full_map_fin_one_to_fin_two`, `PaperLib.CategoryTheory.GradedObject.not_full_map_fin_two_to_fin_one`: positive and sharp `[Nontrivial]` failure witnesses on `ModuleCat R`.
- `PaperLib.CategoryTheory.GradedObject.shiftCompTotalIso_zero`, `PaperLib.CategoryTheory.GradedObject.shiftCompTotalIso_add`: zero-shift and shift-addition coherence for `shiftCompTotalIso`.

**Literature-linked results**

- *theorem, exact match* — Proves unit invertibility and full faithfulness of map p when p is injective (with a non-injective Fin 2 → Fin 1 sharpness witness) and additivity of shift-totalization isomorphisms. (5 declarations; Mac Lane 1998)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Covariant Product Pushforward and Right Kan Extensions of Graded Objects

`PaperLib.CategoryTheory.KanExtension.GradedObject.ProductPushforward` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/GradedObject/ProductPushforward.lean) · 49 public theorems · 35 definitions · 1,029 lines

Flags: 1 formalization caveat

Viewing an `I`-graded object in `C` as a discrete diagram `I → C`, contravariant pullback `CategoryTheory.GradedObject.comap C p` along an index map `p : I → J` admits a right Kan extension given by the fiberwise categorical product pushforward `PaperLib.CategoryTheory.GradedObject.piMap C p`.

**Main definitions**

- `PaperLib.CategoryTheory.GradedObject.HasPiMap`, `PaperLib.CategoryTheory.GradedObject.piMapObj`, `PaperLib.CategoryTheory.GradedObject.πPiMapObj`, `PaperLib.CategoryTheory.GradedObject.FanMapObjFun`, `PaperLib.CategoryTheory.GradedObject.fanPiMapObj`, `PaperLib.CategoryTheory.GradedObject.isLimitFanPiMapObj`, `PaperLib.CategoryTheory.GradedObject.liftPiMapObj`, `PaperLib.CategoryTheory.GradedObject.piMapMap`, `PaperLib.CategoryTheory.GradedObject.piMapIso`, `PaperLib.CategoryTheory.GradedObject.piMap`, `PaperLib.CategoryTheory.GradedObject.πPiMapObjOrZero`: fiberwise product pushforward of graded objects along `p : I → J` and its universal limit fan API.
- `PaperLib.CategoryTheory.GradedObject.homPiMapEquiv`, `PaperLib.CategoryTheory.GradedObject.comapPiMapAdjunction`, `PaperLib.CategoryTheory.GradedObject.piMapAdditive`, `PaperLib.CategoryTheory.GradedObject.piMapLinear`: objectwise right Kan extension Hom equivalence, the global adjunction `comap C p ⊣ piMap C p`, and additive/`R`-linear functor instances.
- `PaperLib.CategoryTheory.GradedObject.fanPiMapObjEquiv`, `PaperLib.CategoryTheory.GradedObject.fanPiMapObjEquivIsLimit`, `PaperLib.CategoryTheory.GradedObject.hasPiMap_equiv`, `PaperLib.CategoryTheory.GradedObject.piMapObjEquivIso`, `PaperLib.CategoryTheory.GradedObject.piMapEquivIsoComapSymm`, `PaperLib.CategoryTheory.GradedObject.piMapObjIdIso`, `PaperLib.CategoryTheory.GradedObject.piMapIdIso`, `PaperLib.CategoryTheory.GradedObject.piMapObjCompIso`, `PaperLib.CategoryTheory.GradedObject.piMapCompIso`: bijection collapse without global product assumptions, identity and composition coherences.
- `PaperLib.CategoryTheory.GradedObject.fanCosinglePiMapObjProj`, `PaperLib.CategoryTheory.GradedObject.fanCosinglePiMapObjLift`, `PaperLib.CategoryTheory.GradedObject.fanCosinglePiMapObj`, `PaperLib.CategoryTheory.GradedObject.fanCosinglePiMapObjIsLimit`, `PaperLib.CategoryTheory.GradedObject.hasPiMap_cosingleObj`, `PaperLib.CategoryTheory.GradedObject.cosinglePiMapObjIso`, `PaperLib.CategoryTheory.GradedObject.cosingleCompPiMapIso`: cosingle-degree pushforward without global product assumptions.
- `PaperLib.CategoryTheory.GradedObject.fullyFaithfulPiMapOfInjective`: full faithfulness of `piMap C p` along an injective reindexing map `p`.

**Main results**

- `PaperLib.CategoryTheory.GradedObject.hasPiMap_of_iso`, `PaperLib.CategoryTheory.GradedObject.hasPiMap_comp`, `PaperLib.CategoryTheory.GradedObject.hasLimitsOfShape_fiber_comp`: isomorphism invariance and composition closure of fiberwise discrete limits.
- `PaperLib.CategoryTheory.GradedObject.hasLimitsOfShape_fiber_of_injective`, `PaperLib.CategoryTheory.GradedObject.isIso_πPiMapObj_of_injective`, `PaperLib.CategoryTheory.GradedObject.isIso_comapPiMapAdjunction_counit_of_injective`, `PaperLib.CategoryTheory.GradedObject.full_piMap_of_injective`, `PaperLib.CategoryTheory.GradedObject.faithful_piMap_of_injective`: invertibility of the adjunction counit and full faithfulness along injective reindexing maps.
- `PaperLib.CategoryTheory.GradedObject.full_piMap_fin_one_to_fin_two`, `PaperLib.CategoryTheory.GradedObject.not_full_piMap_fin_two_to_fin_one`: positive and sharp `[Nontrivial]` failure witnesses on `ModuleCat R`.

**Literature-linked results**

- *theorem, exact match* — Proves counit invertibility and full faithfulness of the product pushforward piMap when p is injective, together with a non-injective Fin 2 → Fin 1 failure witness. (4 declarations; Mac Lane 1998)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Triangle Adjunction Characterizations, Weak Local Kan Extensions, and Monoidal Preorders

`PaperLib.CategoryTheory.KanExtension.LocalKanPreorder.TriangleAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/LocalKanPreorder/TriangleAdjunction.lean) · 36 public theorems · 11 definitions · 580 lines

Foundational categorical results connecting adjunction characterizations, weak (local) left Kan extensions in locally thin bicategories, and monoidal preorders viewed as single-object bicategories, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Triangle adjunctions**: characterization of adjoint functors `L ⊣ R` via unique factoring adjuncts `L.map f ≫ ε.app d` and `η.app c ≫ R.map g`, together with equivalence to the standard left and right triangle identities (`CategoryTheory.IsTriangleAdjunction`).
2. **Weak (local) left Kan extensions**: left extensions in a bicategory admitting mediating 2-morphisms without requiring uniqueness (`CategoryTheory.Bicategory.LeftExtension.IsWeakKan`), and equivalence with standard `IsKan` when the target hom-category is thin.
3. **Monoidal preorders as single-object bicategories**: the 2-morphism preorder `CategoryTheory.Bicategory.HomLe` on 1-morphisms of a single-object bicategory, bottom-identity conditions (`CategoryTheory.Bicategory.IsBottomIdentity`), and composition monotonicity for lax functors out of locally discrete categories (`CategoryTheory.LaxFunctor.homLe_mapComp`).
4. **Preordered monoids as single-object strict locally thin bicategories**: delooping a preordered monoid with monotone left and right multiplication to a strict locally thin single-object bicategory (`CategoryTheory.OrderedMonoidSingleObj`).

**Main definitions**

- `CategoryTheory.IsTriangleAdjunction`: characterization of an adjunction `(L, R, η, ε)` via the unique factoring adjuncts `L.map f ≫ ε.app d` and `η.app c ≫ R.map g`.
- `CategoryTheory.Adjunction.mkOfTriangle`: constructs an adjunction `L ⊣ R` from a witness of `IsTriangleAdjunction L R η ε`.
- `CategoryTheory.intCastFunctor`, `CategoryTheory.intFloorFunctor`, `CategoryTheory.intCastAdjunction`: concrete Galois-connection adjunction between `ℤ` and `ℝ`.
- `CategoryTheory.Bicategory.LeftExtension.IsWeakKan`: existence of a mediating 2-morphism out of a left extension without requiring uniqueness.
- `CategoryTheory.Bicategory.HomLe`, `CategoryTheory.Bicategory.isoOfHomLe`, `CategoryTheory.Bicategory.IsBottomIdentity`: 2-morphism preorder on 1-morphisms of a single-object bicategory and bottom-identity typeclass.
- `CategoryTheory.OrderedMonoidSingleObj`, `CategoryTheory.OrderedMonoidSingleObj.homOfLE`: single-object strict locally thin bicategory associated to a preordered monoid.

**Main results**

- `CategoryTheory.isTriangleAdjunction_iff_triangle_identities`, `CategoryTheory.Adjunction.isTriangleAdjunction`: equivalence between `IsTriangleAdjunction` and the triangle identities.
- `CategoryTheory.intCastAdjunction_isTriangleAdjunction`, `CategoryTheory.intCastAdjunction_nontrivial_counit`: triangle adjunction instance and nontrivial non-isomorphic counit witness at `(3 / 2 : ℝ)`.
- `CategoryTheory.Bicategory.LeftExtension.IsKan.isWeakKan`, `CategoryTheory.Bicategory.LeftExtension.isKan_iff_isWeakKan_of_isThin`: every left Kan extension is weakly Kan, and the two notions coincide when `b ⟶ c` is thin.
- `CategoryTheory.Bicategory.homLe_refl`, `CategoryTheory.Bicategory.homLe_trans`, `CategoryTheory.Bicategory.homLe_whiskerLeft`, `CategoryTheory.Bicategory.homLe_whiskerRight`, `CategoryTheory.Bicategory.homLe_comp`, `CategoryTheory.LaxFunctor.homLe_mapComp`: preorder, whiskering, horizontal composition, and lax-functor monotonicity for `HomLe`.
- `CategoryTheory.OrderedMonoidSingleObj.homLe_iff_le`, `CategoryTheory.OrderedMonoidSingleObj.isBottomIdentity_iff_one_le`, `CategoryTheory.OrderedMonoidSingleObj.map_comp_mul_le`: reduction of `HomLe`, `IsBottomIdentity`, and lax-functor composition monotonicity to `≤` and `1 ≤ m` in `M`.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Pivotal Dualities, Nuclearity, and Trace-Class Interoperability

`PaperLib.CategoryTheory.KanExtension.NuclearTraceClassInterop.PivotalDualNuclearTraceClassBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/NuclearTraceClassInterop/PivotalDualNuclearTraceClassBridge.lean) · 52 public theorems · 6 definitions · 892 lines

This module bridges pivotal and spherical categorical trace theory (`TauCeti.CategoryTheory.Monoidal.Pivotal`) with internal-Hom duality, trace-class morphisms, and nuclear objects in monoidal closed categories (`PaperLib.CategoryTheory.Monoidal.TraceClass`). All results are proved under standard Lean axioms without additional axioms or megatheorems.

**Main declarations**

- ### 1. Left/right dual isomorphisms and pivotal traces
- `CategoryTheory.SphericalTracedInterop.leftDualIsoRightDual_leftTrace_formula`, `CategoryTheory.SphericalTracedInterop.leftDualIsoRightDual_rightTrace_formula`: expressions for `TauCeti.leftTrace` and `TauCeti.rightTrace` in terms of `TauCeti.leftDualIsoRightDual`.
- `CategoryTheory.SphericalTracedInterop.leftDualIsoRightDual_trace_eq`: left and right pivotal traces swap under the left adjoint mate `ᘁf`.
- `CategoryTheory.SphericalTracedInterop.leftDim_leftDual_eq_rightDim`, `CategoryTheory.SphericalTracedInterop.rightDim_leftDual_eq_leftDim`, `CategoryTheory.SphericalTracedInterop.sphericalTrace_leftAdjointMate`, `CategoryTheory.SphericalTracedInterop.quantumDim_leftDual`: dimension and spherical trace identities for left duals.
- `CategoryTheory.SphericalTracedInterop.dualFunctorIso_conjugates_mates`, `CategoryTheory.SphericalTracedInterop.dualFunctorIso_trace_eq`: conjugation of left and right adjoint mates and trace swap along `TauCeti.dualFunctorIso`.
- ### 2. Canonical internal-dual comparisons and double-dual compatibility
- `CategoryTheory.SphericalTracedInterop.internalDualIsoLeftDual`, `CategoryTheory.SphericalTracedInterop.internalDualIsoLeftDual_naturality`: canonical isomorphism `MonoidalClosed.internalDual X ≅ ᘁX` and its naturality with respect to `MonoidalClosed.pre` and `ᘁf`.
- `CategoryTheory.SphericalTracedInterop.internalDualIsoRightDual`, `CategoryTheory.SphericalTracedInterop.internalDualIsoRightDual_eq_ihomUnitIso_pivotal`, `CategoryTheory.SphericalTracedInterop.internalDualIsoRightDual_naturality`, `CategoryTheory.SphericalTracedInterop.internalDualIsoRightDual_comp_dualFunctorIso`: canonical isomorphism `MonoidalClosed.internalDual X ≅ Xᘁ` in any pivotal monoidal closed category, agreeing with `TauCeti.ihomUnitIso` for `TauCeti.pivotalExactPairing`.
- `CategoryTheory.SphericalTracedInterop.toDoubleDual_drinfeldIso_compat`: compatibility of `MonoidalClosed.toDoubleDual` with `TauCeti.drinfeldIso` in any braided right-rigid monoidal closed category.
- `CategoryTheory.SphericalTracedInterop.toDoubleDual_pivotalIso_compat`, `CategoryTheory.SphericalTracedInterop.toDoubleDual_eq_pivotalIso_conj`, `CategoryTheory.SphericalTracedInterop.isIso_toDoubleDual_of_rigid`, `CategoryTheory.SphericalTracedInterop.toDoubleDual_pivotalIso_naturality`: compatibility of `MonoidalClosed.toDoubleDual` with `TauCeti.pivotalIsoApp` in symmetric rigid monoidal closed categories.
- ### 3. Rigidity, nuclearity, trace-class classifiers, and closed trace
- `CategoryTheory.SphericalTracedInterop.exactPairing_isNuclear_and_isTraceClass`, `CategoryTheory.SphericalTracedInterop.rigidObj_isNuclear_and_isTraceClass`: every dualizable or rigid object is nuclear and basic nuclear, and every morphism out of it is trace-class.
- `CategoryTheory.SphericalTracedInterop.pivotalClassifier`, `CategoryTheory.SphericalTracedInterop.isTraceClassClassifier_pivotalClassifier`, `CategoryTheory.SphericalTracedInterop.isTraceClassClassifier_unique_of_exactPairing`, `CategoryTheory.SphericalTracedInterop.isTraceClassClassifier_eq_pivotalClassifier`: canonical and unique trace-class classifier in pivotal monoidal closed categories.
- `CategoryTheory.SphericalTracedInterop.closedTraceOfClassifier`, `CategoryTheory.SphericalTracedInterop.closedTraceOfClassifier_cyclicity`, `CategoryTheory.SphericalTracedInterop.closedTraceOfClassifier_eq_rightTrace`, `CategoryTheory.SphericalTracedInterop.closedTraceOfClassifier_eq_leftTrace`, `CategoryTheory.SphericalTracedInterop.closedTraceOfClassifier_eq_sphericalTrace`, `CategoryTheory.SphericalTracedInterop.closedTraceOfClassifier_id_eq_quantumDim`: abstract closed trace of a trace-class classifier, its general cyclicity in symmetric monoidal closed categories, and its identification with `TauCeti.rightTrace`, `TauCeti.leftTrace`, `TauCeti.trace`, and `TauCeti.quantumDim`.
- `CategoryTheory.SphericalTracedInterop.pivotalClosedTraceOfClassifier`, `CategoryTheory.SphericalTracedInterop.pivotalClosedTraceOfClassifier_eq_leftTrace`, `CategoryTheory.SphericalTracedInterop.closedTraceOfClassifier_eq_pivotalClosedTraceOfClassifier`: non-braided pivotal closed trace recovering `TauCeti.leftTrace` and coinciding with the braided closed trace in the symmetric setting.
- ### 4. Concrete non-vacuity and sharpness witnesses
- `CategoryTheory.SphericalTracedInterop.fgModuleCatRat_nuclear_and_isTraceClass`, `CategoryTheory.SphericalTracedInterop.fgModuleCatRat_nuclear_closedTrace_eq_rightTrace`, `CategoryTheory.SphericalTracedInterop.fgModuleCatRat_nuclear_closedTrace_eval_one`, `CategoryTheory.SphericalTracedInterop.fgModuleCatRat_nuclear_toDoubleDual_pivotalIso_compat`: concrete evaluation on the 2-dimensional `ℚ`-vector space `Fin 2 → ℚ` in `FGModuleCat ℚ`, yielding trace value `2 ≠ 0`.
- `CategoryTheory.SphericalTracedInterop.bool_not_isTraceClass_contrast`: sharpness witness `¬ MonoidalClosed.IsTraceClass (𝟙 Bool)` in `Type 0`.

**Sources**: [Etingof, Gelaki, Nikshych & Ostrik 2015](https://doi.org/10.1090/surv/205), *Tensor Categories*; [Abramsky, Blute & Panangaden 1999](https://doi.org/10.1016/s0022-4049(98)00106-6), *Nuclear and trace ideals in tensored ∗-categories*; [Kelly & Laplaza 1980](https://doi.org/10.1016/0022-4049(80)90101-2), *Coherence for compact closed categories*; [Barrett & Westbury 1999](https://doi.org/10.1006/aima.1998.1800), *Spherical Categories*


### Pointwise Left Kan Extensions of Presheaves and Finite-Limit Preservation

`PaperLib.CategoryTheory.KanExtension.OppositePresheafLan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/OppositePresheafLan.lean) · 14 public theorems · 4 definitions · 373 lines

This module develops reusable infrastructure for the left Kan extension functor `F.op.lan : (Cᵒᵖ ⥤ Type w) ⥤ (Dᵒᵖ ⥤ Type w)` along `F.op` for a functor `F : C ⥤ D` between categories in arbitrary universes, under pointwise smallness and cofilteredness hypotheses on the coslice categories `StructuredArrow d F`.

**Main declarations**

- `PaperLib.CategoryTheory.small_costructuredArrow_op_of_structuredArrow`, `PaperLib.CategoryTheory.small_costructuredArrow_op_iff`: transfer of `w`-smallness between `StructuredArrow d F` and `CostructuredArrow F.op (op d)` via `structuredArrowOpEquivalence F d`.
- `PaperLib.CategoryTheory.isFiltered_costructuredArrow_op_of_isCofiltered`, `PaperLib.CategoryTheory.isFiltered_costructuredArrow_op_iff`: transfer between cofilteredness of `StructuredArrow d F` and filteredness of `CostructuredArrow F.op (op d)`.
- `PaperLib.CategoryTheory.hasPointwiseLeftKanExtension_op_of_small`, `PaperLib.CategoryTheory.hasLeftKanExtension_op_of_small`, `PaperLib.CategoryTheory.isPointwiseLeftKanExtensionLanOp`: existence and pointwiseness of left Kan extensions `F.op.lan.obj P` when each `StructuredArrow d F` is `w`-small.
- `PaperLib.CategoryTheory.lanOpCompEvaluationIso`: natural isomorphism identifying evaluation of `F.op.lan` at `op d` with `CostructuredArrow.proj F.op (op d)` precomposition followed by `Limits.colim`.
- `PaperLib.CategoryTheory.preservesFiniteLimits_lan_op`, `PaperLib.CategoryTheory.isTerminalLanOpMapTerminal`, `PaperLib.CategoryTheory.isPullback_lan_op_map`: preservation of finite limits, terminal presheaves, and pullback squares by `F.op.lan` when each `StructuredArrow d F` is `w`-small and cofiltered.
- `PaperLib.CategoryTheory.Presheaf.compYonedaIsoYonedaCompLan`: natural isomorphism `F ⋙ yoneda ≅ yoneda ⋙ F.op.lan` for categories with morphisms in `Type v`.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Voevodsky 2015](https://doi.org/10.70930/tac/a8860iyd), *A C-system defined by a universe category*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*


### Pointwise Colimit Presentation and Subfunctor Saturation for Left Kan Extensions

`PaperLib.CategoryTheory.KanExtension.PointwiseColimit` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/PointwiseColimit.lean) · 50 public theorems · 10 definitions · 997 lines

Develops the pointwise colimit API for left Kan extensions, subfunctor and subobject saturation criteria for `Type u`-valued left Kan extensions, colimit restriction along dense and finitely presentable subcategories for filtered-colimit-preserving functors, and concrete positive and negative witnesses in `Type u` and `BinaryRel.{u}`. All declarations are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Functor.lanCoconeIn`, `CategoryTheory.Functor.lanMap`, `CategoryTheory.Functor.lanCocone`, `CategoryTheory.Functor.isColimitLanCocone`, `CategoryTheory.Functor.lanDesc`: pointwise colimit cocone injections, functorial action on natural transformations, and universal mediating morphism out of `(L.leftKanExtension F).obj Y`.
- `CategoryTheory.Functor.isPointwiseLeftKanExtensionRestrictOfIsDense`, `CategoryTheory.Functor.natTransExtendOfIsDense`: natural transformation extension and pointwise left Kan extension recovery along a dense functor with filtered, essentially small comma categories.
- `CategoryTheory.Functor.lanRestrictComparison`, `CategoryTheory.Functor.lanRestrictFinitelyPresentableIso`, `CategoryTheory.Functor.lanObjIsoColimitFinitelyPresentable`: restriction comparison and pointwise colimit isomorphism for left Kan extensions along finitely presentable objects.

**Main results**

- `CategoryTheory.Functor.hasPointwiseLeftKanExtensionAt_of_essentiallySmall`, `CategoryTheory.Functor.hasPointwiseLeftKanExtension_of_essentiallySmall`, `CategoryTheory.Functor.hasLeftKanExtension_of_essentiallySmall`: existence of pointwise left Kan extensions out of essentially `w`-small categories into `{w, w}`-cocomplete targets.
- `CategoryTheory.Functor.exists_lanCoconeIn_eq`, `CategoryTheory.Functor.lanCoconeIn_eq_iff_of_isFiltered`, `CategoryTheory.Functor.subfunctor_eq_top_of_leftKanExtension`, `CategoryTheory.Functor.eq_top_of_closed_under_leftKanExtension`, `CategoryTheory.Functor.subfunctor_eq_top_of_leftKanExtension_finitelyPresentable`: joint surjectivity, filtered equality criterion, and full-subfunctor saturation in `Type u`.
- `CategoryTheory.Functor.isIso_lanRestrictComparison_of_isDense`, `CategoryTheory.Functor.hasPointwiseLeftKanExtension_of_finitelyPresentable`, `CategoryTheory.Functor.lan_eq_lan_restrict_finitelyPresentable`, `CategoryTheory.Functor.lan_comp_lan_restrict_iso_of_preservesFilteredColimits`: existence and restriction invariance of left Kan extensions for filtered-colimit-preserving functors on finitely accessible categories.
- `CategoryTheory.Functor.not_lan_comp_pi₁_iso`: failure of `BinaryRel.pi₁` to commute with left Kan extensions despite being a left adjoint.

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; Riehl 2017, *Category theory in context*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Pointwise Kan Extensions, Ends, Coends, and Codensity Monads

`PaperLib.CategoryTheory.KanExtension.PointwiseCore.EndsCoendsCodensity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/PointwiseCore/EndsCoendsCodensity.lean) · 50 public theorems · 53 definitions · 1,487 lines

Core theory of ends, coends, pointwise Kan extensions, and codensity monads under standard Lean axioms: wedges/cowedges, twisted-arrow limits/colimits, natural transformations as ends, Fubini theorems, ninja Yoneda reductions, pointwise coend/end formulas, preservation by adjoints, Mac Lane's fully faithful theorem, codensity monads, and realization of limits, colimits, and adjunctions as Kan extensions.

**Public declarations** (extracted from source; the module docstring lists none)

`Wedge`, `Cowedge`, `mk`, `mk_ι`, `condition`, `hom_ext`, `lift`, `lift_def`, `lift_ι`, `mk`, `mk_π`, `condition`, `hom_ext`, `desc`, `desc_def`, `π_desc`, `hasEnd_types`, `hasCoend_types`, `endIsoTypesEnd`, `endIsoTypesEnd_hom_apply`, `endIsoTypesEnd_inv_π_apply`, `coendIsoTypesCoend`, `coendIsoTypesCoend_hom_ι_apply`, `coendIsoTypesCoend_inv_quot`, `twistedArrowEndDiagram`, `twistedArrowEndDiagram_obj`, `twistedArrowEndDiagram_map`, `wedgeEquivTwistedArrowCone`, `wedgeEquivTwistedArrowCone_pt`, `wedgeEquivTwistedArrowCone_symm_pt`, `wedgeEquivTwistedArrowCone_π_app`, `wedgeEquivTwistedArrowCone_symm_ι`, `wedgeIsLimitEquivTwistedArrowCone`, `hasEnd_iff_hasLimit_twistedArrow`, `endIsoTwistedArrowLimit`, `endIsoTwistedArrowLimit_hom_π`, `endIsoTwistedArrowLimit_inv_π`, `twistedArrowCoendDiagram`, `twistedArrowCoendDiagram_obj`, `twistedArrowCoendDiagram_map` …

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Loregian 2021](https://doi.org/10.1017/9781108778657), *(Co)end Calculus*; Riehl 2017, *Category theory in context*; [Leinster 2013](https://doi.org/10.70930/tac/zpkjwf4q), *Codensity and the ultrafilter monad*


### Relative Adjunction Unit Transpositions, Kan-Extension Bridges, and Monoidal Quotient Descent

`PaperLib.CategoryTheory.KanExtension.RelAdjKanUnitInterop.RelativeUnitKan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/KanExtension/RelAdjKanUnitInterop/RelativeUnitKan.lean) · 40 public theorems · 19 definitions · 1,310 lines

This module extends the core theory of `CategoryTheory.RelativeAdjunction` and `CategoryTheory.IsRelativeUnit` across four parts:

1. **Naturality, structured-arrow initiality, and pasting operations**: bifunctorial naturality of `relativeUnitTranspose`, initiality of `StructuredArrow.mk (η.app c)` (`isRelativeUnit_iff_isInitial_structuredArrow`), universal factorization `structuredArrowDescOfIsRelativeUnit`, precomposition (`relativeAdjunctionPrecomp`), and pasting with ordinary adjunctions (`relativeAdjunctionCompRightAdj`, `relativeUnitCompAdj`, `relativeAdjunctionCompLeftAdjEquiv`).
2. **Yoneda presheaf bridges and Ulmer's Kan-extension globalization**: natural presheaf isomorphism `relativeAdjunctionYonedaNatIso` and Ulmer's criterion (`relativeAdjunctionToAdjunctionOfDenseKan`) showing that a pointwise left Kan extension of a `G`-relative left adjoint along a dense functor `G` is a global left adjoint.
3. **Descent across `TauCeti.MonoidalQuotient`**: codomain quotient descent (`monoidalQuotientDescFunctor`, `monoidalQuotientDescNatTrans`, `isRelativeUnit_monoidalQuotient_desc_iff`, `isRelativeUnit_monoidalQuotient_desc`, `relativeAdjunctionMonoidalQuotientDesc`, `structuredArrowDesc_monoidalQuotient_map`) governed by ideal reflection, together with domain quotient descent across `I : TauCeti.MonoidalIdeal C` (`isRelativeUnit_monoidalQuotient_domain_iff`, `relativeAdjunctionMonoidalQuotientDomainDesc`, `structuredArrowDesc_monoidalQuotient_domain`).
4. **Concrete finite-module witnesses**: a positive nontrivial witness over `ZMod 8 →+* ZMod 4` with strictly intermediate `2`-torsion monoidal ideals (`exists_nontrivial_relativeUnit_monoidalQuotient_witness`) and a negative sharpness witness over `ZMod 4 →+* ZMod 2` showing descent fails when ideal reflection fails (`exists_relativeUnit_monoidalQuotient_desc_failure_witness`).

**Public declarations** (extracted from source; the module docstring lists none)

`relativeUnitTranspose_naturality_left`, `relativeUnitTranspose_naturality_right`, `relativeUnitTranspose_naturality`, `relativeAdjunction_unitTranspose_naturality`, `relativeAdjunction_unitTranspose_eq_homEquiv`, `relativeAdjunction_homEquiv_symm_naturality`, `isInitialStructuredArrowOfIsRelativeUnit`, `isRelativeUnit_iff_isInitial_structuredArrow`, `structuredArrowDescOfIsRelativeUnit`, `structuredArrowDescOfIsRelativeUnit_def`, `structuredArrowDescOfIsRelativeUnit_fac`, `structuredArrow_hom_ext_of_isRelativeUnit`, `relativeAdjunctionPrecomp`, `relativeAdjunctionPrecomp_homEquiv_apply`, `relativeAdjunctionPrecomp_unit_app`, `isRelativeUnit_whiskerLeft`, `relativeAdjunctionCompRightAdj`, `relativeAdjunctionCompRightAdj_homEquiv_apply`, `relativeUnitCompAdj`, `relativeUnitCompAdj_app`, `isRelativeUnit_comp_adjunction`, `relativeAdjunctionCompLeftAdjEquiv`, `relativeAdjunctionCompLeftAdjEquiv_unit_app`, `relativeAdjunctionCompLeftAdjEquiv_unit_eq_mateEquiv`, `relativeAdjunctionOpCompYonedaIso`, `relativeAdjunctionOpCompYonedaIso_hom_app`, `relativeAdjunctionOpCompYonedaIso_inv_app`, `relativeAdjunctionOpCompYonedaIso_naturality`, `relativeAdjunctionYonedaNatIso`, `relativeAdjunctionToAdjunctionOfDenseKan`, `relativeAdjunctionToAdjunctionOfDenseKan_unit_app`, `relativeAdjunctionToAdjunctionOfDenseKan_whiskerLeft_unit`, `relativeAdjunctionLeftKanToAdjunction`, `relativeAdjunctionToAdjunctionLeftAdjointUniq`, `monoidalQuotientDescFunctor`, `monoidalQuotientDescFunctor_obj`, `monoidalQuotientDescFunctor_map`, `monoidalQuotientDescFunctor_comp`, `monoidalQuotientDescNatTrans`, `monoidalQuotientDescNatTrans_app` …

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; Riehl 2017, *Category theory in context*; [Ulmer 1968](https://doi.org/10.1016/0021-8693(68)90036-7), *Properties of dense and relative adjoint functors*; [Altenkirch, Chapman & Uustalu 2015](https://doi.org/10.2168/lmcs-11(1:3)2015), *Monads need not be endofunctors*


