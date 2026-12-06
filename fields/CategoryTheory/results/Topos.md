# Topos

Area `PaperLib.CategoryTheory.Topos` of DeepMind's PaperLib: 3 modules, 216 public theorems, 58 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `EtaleOverSiteToposInterop/EtaleLocalizationTopos` | 57 | Étale Over-Site Localization, Topos Adjunctions, and Contraction Base Change |
| `LawvereTierneySheafify/LawvereTierneyBooleanization` | 46 | Lawvere–Tierney Nuclei on Heyting Algebras and Topos Double-Negation Booleanization |
| `SubobjectClassifier/ElementaryToposLawvereTierney` | 113 | Elementary Toposes, Internal Heyting Algebras, and Lawvere–Tierney Topologies |

### Étale Over-Site Localization, Topos Adjunctions, and Contraction Base Change

`PaperLib.CategoryTheory.Topos.EtaleOverSiteToposInterop.EtaleLocalizationTopos` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Topos/EtaleOverSiteToposInterop/EtaleLocalizationTopos.lean) · 57 public theorems · 17 definitions · 1,157 lines

This module bridges the over-site localization of the small étale site (`TauCeti.AlgebraicGeometry.Sites.Etale.Localization`), small étale sheaf functoriality (`PaperLib.AlgebraicGeometry.Sites.SmallFunctoriality`), and scheme contraction morphisms (`PaperLib.AlgebraicGeometry.Descent.Contraction`).

**Main definitions**

- `PaperLib.CategoryTheory.Topos.Etale.overBackwardForget`: the composite site functor `U.left.Etale ⥤ S.Etale` (`Scheme.Etale.overBackward U ⋙ CategoryTheory.Over.forget U`).
- `PaperLib.CategoryTheory.Topos.Etale.overBackwardForgetAdjunction`: the site-level adjunction `overBackwardForget U ⊣ U.hom.smallEtaleBaseChange`.
- `PaperLib.CategoryTheory.Topos.Etale.overStarCompOverForwardIsoBaseChange`, `PaperLib.CategoryTheory.Topos.Etale.smallEtaleBaseChangeCompOverBackwardIsoOverStar`, `PaperLib.CategoryTheory.Topos.Etale.overForwardIsoEtaleLocalizationInverse`, `PaperLib.CategoryTheory.Topos.Etale.overBackwardIsoEtaleLocalizationFunctor`: site-level compatibilities connecting `Scheme.Etale.overForward`, `Scheme.Etale.overBackward`, `CategoryTheory.Over.star`, `U.hom.smallEtaleBaseChange`, and `etaleLocalizationEquiv`.
- `PaperLib.CategoryTheory.Topos.Etale.sheafRestrictIsoPushforwardOverBackwardForget`, `PaperLib.CategoryTheory.Topos.Etale.sheafEquivOverFunctorIsoEtaleSliceSheafEquivInverse`, `PaperLib.CategoryTheory.Topos.Etale.sheafEquivOverInverseIsoEtaleSliceSheafEquivFunctor`, `PaperLib.CategoryTheory.Topos.Etale.sheafRestrictIsoEtaleSliceInverseOverPullback`: topos-level natural isomorphisms comparing `Scheme.Etale.sheafRestrict`, `Scheme.Etale.sheafEquivOver`, `overBackwardForget.sheafPushforwardContinuous`, and `etaleSliceSheafEquiv`.
- `PaperLib.CategoryTheory.Topos.Etale.sheafRestrictAdjunction`, `PaperLib.CategoryTheory.Topos.Etale.sheafRestrictIsoSmallEtalePullback`: the adjunction `Scheme.Etale.sheafRestrict U A ⊣ U.hom.smallEtalePushforward A` for arbitrary coefficient categories `A` and its identification with `U.hom.smallEtalePullback A`.

**Main results**

- `PaperLib.CategoryTheory.Topos.Etale.instIsContinuousOverBackwardForget`, `PaperLib.CategoryTheory.Topos.Etale.instIsCocontinuousOverBackwardForget`, `PaperLib.CategoryTheory.Topos.Etale.overBackwardForget_coverPreserving`, `PaperLib.CategoryTheory.Topos.Etale.overBackwardForgetAdjunction_isIso_unit_of_mono`: site continuity, cocontinuity, cover preservation, and unit invertibility when `U.hom` is mono.
- `PaperLib.CategoryTheory.Topos.Etale.isLeftAdjoint_sheafRestrict`, `PaperLib.CategoryTheory.Topos.Etale.preservesColimitsOfSize_sheafRestrict`, `PaperLib.CategoryTheory.Topos.Etale.preservesFiniteColimits_sheafRestrict`, `PaperLib.CategoryTheory.Topos.Etale.preservesLimitsOfShape_sheafRestrict`, `PaperLib.CategoryTheory.Topos.Etale.preservesFiniteLimits_sheafRestrict`, `PaperLib.CategoryTheory.Topos.Etale.preservesFiniteLimits_smallEtalePullback_of_etale`, `PaperLib.CategoryTheory.Topos.Etale.preservesFiniteColimits_smallEtalePullback_of_etale`, `PaperLib.CategoryTheory.Topos.Etale.overForward_overBackward_adjunction_compat`: exactness of étale sheaf restriction and pullback, and full adjunction compatibility across site and topos.
- `PaperLib.CategoryTheory.Topos.Etale.contraction_etaleCover_baseChange_simp`, `PaperLib.CategoryTheory.Topos.Etale.contraction_comp_etaleCover_baseChange_simp`, `PaperLib.CategoryTheory.Topos.Etale.isIso_iff_forall_isIso_sheafRestrict_baseChange`, `PaperLib.CategoryTheory.Topos.Etale.instIsContractionPullbackFstOfEtale`, `PaperLib.CategoryTheory.Topos.Etale.contraction_etaleCover_lift`, `PaperLib.CategoryTheory.Topos.Etale.contraction_over_transitivity_coversTop`, `PaperLib.CategoryTheory.Topos.Etale.sepClosed_contraction_etaleCover_splits`: preservation and reflection of étale covers along contractions, descent, pullback contraction lifting, cover transitivity, and separably closed splitting, plus non-vacuity and sharpness examples over `ℚ`.
- See also `PaperLib.CategoryTheory.Topos.Etale.mem_smallEtaleTopology_iff_functorPushforward_of_isContraction` for covering-sieve preservation and reflection along contractions.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*


### Lawvere–Tierney Nuclei on Heyting Algebras and Topos Double-Negation Booleanization

`PaperLib.CategoryTheory.Topos.LawvereTierneySheafify.LawvereTierneyBooleanization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Topos/LawvereTierneySheafify/LawvereTierneyBooleanization.lean) · 46 public theorems · 15 definitions · 785 lines

This module develops Lawvere–Tierney modal operators directly on Mathlib's `Nucleus`, `Heyting.Regular`, `Sublocale`, and `CategoryTheory.Subobject.LawvereTierneyModality` carriers, extending `PaperLib.Order.Frame.Nucleus` from frames to arbitrary Heyting algebras and bridging internal topos modalities to `Nucleus (Subobject X)` and frame-level sheafification under standard Lean axioms.

**Main definitions**

- `PaperLib.Nucleus.giRange`, `PaperLib.Nucleus.rangeHeytingAlgebra`, and `PaperLib.Nucleus.toRangeBoundedLatticeHom`: Galois insertion and induced `HeytingAlgebra` on `Set.range j` for any `j : Nucleus Ω` on a `HeytingAlgebra Ω`, together with the surjective left-adjoint `BoundedLatticeHom` reflection.
- `PaperLib.Nucleus.doubleNeg`, `PaperLib.Nucleus.rangeDoubleNegBooleanAlgebra`, and `PaperLib.Nucleus.rangeDoubleNegOrderIsoRegular`: the double-negation nucleus `p ↦ pᶜᶜ` on any `HeytingAlgebra Ω`, Glivenko's `BooleanAlgebra` structure on `Set.range (doubleNeg Ω)`, and its order isomorphism with `Heyting.Regular Ω`.
- Internal modality bridge (`PaperLib.CategoryTheory.Subobject.LawvereTierneyModality`): `toNucleus`, `doubleNegSubobjectOrderIsoRegular`, `doubleNegCompleteBooleanSubobjectLattice`, `doubleNegSheafifyFrameHom`, `typesSubobjectFrame`, and `typesDoubleNegCompleteBooleanSubobjectLattice`: bridge from internal Lawvere–Tierney modalities to `Nucleus (Subobject X)`, complete Boolean algebra on `¬¬`-closed subobjects, surjective `FrameHom` sheafification whenever `Subobject X` carries a compatible `Order.Frame`, and the explicit compatible frame structure on `Subobject X` in `Type u`.
- `PaperLib.Nucleus.finThreeHeytingAlgebra`: computable Heyting algebra structure on `Fin 3`.

**Main results**

- `PaperLib.Nucleus.le_apply_iff`, `PaperLib.Nucleus.le_iff_comp_eq`, `PaperLib.Nucleus.map_sup_apply_left`, `PaperLib.Nucleus.map_sup_apply_right`, `PaperLib.Nucleus.map_sup_apply`, `PaperLib.Nucleus.map_himp_le_heyting`, `PaperLib.Nucleus.map_himp_apply_heyting`, `PaperLib.Nucleus.map_himp_le_himp`, `PaperLib.Nucleus.himp_apply_eq`, `PaperLib.Nucleus.map_himp_apply_left`, `PaperLib.Nucleus.map_compl_le_himp_bot`, `PaperLib.Nucleus.map_compl_eq_of_map_bot`, `PaperLib.Nucleus.compl_apply_eq_of_map_bot`, and `PaperLib.Nucleus.map_compl_eq_compl_apply_of_map_bot`: Heyting-algebra calculus for `Nucleus Ω` without completeness.
- `PaperLib.Nucleus.doubleNeg_sup`, `PaperLib.Nucleus.doubleNeg_himp`, `PaperLib.Nucleus.doubleNeg_sup_compl`, `PaperLib.Nucleus.doubleNeg_dense_iff`, and `PaperLib.Nucleus.doubleNeg_eq_max_dense`: Glivenko identities and maximality of `doubleNeg Ω` among dense nuclei.
- Internal modality results (`PaperLib.CategoryTheory.Subobject.LawvereTierneyModality`): `pullback_toNucleus`, `toNucleus_doubleNeg`, `doubleNegCompleteBooleanSubobjectLattice_le_iff`, `doubleNegSheafifyFrameHom_surjective`, and `typesDoubleNegSheafifyFrameHom_surjective`: pullback naturality, double-negation coincidence, order compatibility, and surjective frame sheafification.
- `PaperLib.Nucleus.finThree_doubleNeg_ne_bot`, `PaperLib.Nucleus.finThree_rangeDoubleNeg_nontrivial`, and `PaperLib.Nucleus.finThree_rangeDoubleNeg_eq_bot_or_top`: non-triviality and Booleanization of the three-element Heyting chain `Fin 3`.

**Sources**: [Picado & Pultr 2012](https://doi.org/10.1007/978-3-0348-0154-6), *Frames and Locales: Topology without points*


### Elementary Toposes, Internal Heyting Algebras, and Lawvere–Tierney Topologies

`PaperLib.CategoryTheory.Topos.SubobjectClassifier.ElementaryToposLawvereTierney` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Topos/SubobjectClassifier/ElementaryToposLawvereTierney.lean) · 113 public theorems · 26 definitions · 1,487 lines

This module develops the foundational categorical logic of subobject classifiers, regular monomorphisms, Cartesian closure, impredicative internal Heyting algebras on the subobject classifier `Ω`, and Lawvere–Tierney topologies in elementary toposes, built directly on canonical `Mathlib` and `PaperLib` interfaces under standard Lean axioms:

1. **Subobject classifiers and subobject classification**: `SubobjectClassifier`, `characteristicMorphism_unique`, `characteristicMorphism_iff_isPullback`, `characteristicMorphism_eq_iff_subobject_eq`, the classification bijection `subobjectEquivHomOmega : Subobject X ≃ (X ⟶ 𝒞.Ω)`, and canonical uniqueness up to isomorphism `subobjectClassifierUniqueUpToIso`.
2. **Regular monomorphisms and balancedness**: `monoIsEqualizerCharacteristic` (exhibiting every monomorphism `m` as the equalizer of `𝒞.χ m` and `𝒞.trueConst X`), `isRegularMono_of_mono_of_hasSubobjectClassifier`, `balanced_of_hasSubobjectClassifier`, `topos_mono_isRegular_balanced`, and `isIso_of_mono_epi_of_topos`.
3. **Elementary toposes, Cartesian closure, and power objects**: `isElementaryTopos_of_cartesianClosed_classifier`, `powerObjectOfClassifier`, `powerObjectObjIsoExp : (𝒞.powerObject X).obj ≅ (X ⟹ 𝒞.Ω)`, `expOmegaRelEquiv : (A ⟶ (B ⟹ 𝒞.Ω)) ≃ Subobject (B ⊗ A)`, and `powerObjectUniqueUpToIso`.
4. **Impredicative internal Heyting algebra on `Ω`**: coproduct-free impredicative bottom `impredicativeBot` and join `impredicativeSup` in any elementary topos, the value-coupled structure `InternalHeytingAlgebra 𝒞`, the canonical instance `internalHeytingAlgebra_on_omega`, induced Heyting algebra structures `H.heytingAlgebraSubobject` and `H.heytingAlgebraHomOmega`, order isomorphism `H.subobjectEquivHomOmegaOrderIso`, pullback/precomposition Heyting homomorphisms `H.pullbackHeytingHom` and `H.precompHeytingHom`, and internal algebraic laws on `Ω`.
5. **Lawvere–Tierney topologies and universal closure operators**: `LawvereTierneyTopology`, `UniversalClosureOperator`, the canonical order isomorphism `lawvereTierney_universalClosure_bijection`, `LawvereTierneyTopology.IsDenseSubobject`, `LawvereTierneyTopology.IsClosedSubobject`, and `doubleNegTopology`.
6. **Non-vacuity and sharpness witnesses**: explicit realizations in `Type u` and the Sierpiński presheaf topos `(Fin 2)ᵒᵖ ⥤ Type 0` (including failure of excluded middle), non-topology endomorphisms of `Ω`, and failure of both balancedness and subobject classification in `Fin 2`.

**Public declarations** (extracted from source; the module docstring lists none)

`SubobjectClassifier`, `characteristicMorphism_unique`, `characteristicMorphism_iff_isPullback`, `χ_truth`, `characteristicMorphism_eq_iff_subobject_eq`, `subobjectEquivHomOmega`, `subobjectEquivHomOmega_def`, `subobjectEquivHomOmega_apply`, `subobjectEquivHomOmega_symm_apply`, `subobjectEquivHomOmega_mk`, `subobjectEquivHomOmega_top`, `subobjectEquivHomOmega_pullback`, `subobjectEquivHomOmega_symm_comp`, `subobjectEquivHomOmega_symm_truth`, `subobjectEquivHomOmega_symm_trueConst`, `subobjectEquivHomOmega_symm_id`, `subobjectClassifierUniqueUpToIso`, `subobjectClassifierUniqueUpToIso_def`, `subobjectClassifierUniqueUpToIso_hom`, `subobjectClassifierUniqueUpToIso_inv`, `χ_comp_subobjectClassifierUniqueUpToIso_hom`, `truth_comp_subobjectClassifierUniqueUpToIso_hom`, `subobjectClassifierUniqueUpToIso_unique`, `comp_χ_eq_comp_trueConst`, `isLimitForkCharacteristic`, `monoIsEqualizerCharacteristic`, `isRegularMono_of_mono_of_hasSubobjectClassifier`, `isIso_of_regularMono_of_epi`, `balanced_of_hasSubobjectClassifier`, `topos_mono_isRegular_balanced`, `elementaryTopos_mono_isRegular_balanced`, `isIso_of_mono_epi_of_topos`, `isElementaryTopos_of_cartesianClosed_classifier`, `powerObjectOfClassifier`, `powerObjectOfClassifier_def`, `powerObjectOfClassifier_obj`, `powerObjectObjIsoExp`, `expOmegaRelEquiv`, `expOmegaRelEquiv_def`, `expOmegaRelEquiv_apply` …

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; Johnstone 1977, *Topos Theory*; [McLarty 1992](https://doi.org/10.1093/oso/9780198533924.001.0001), *Elementary Categories, Elementary Toposes*; [Lawvere 1971](https://zbmath.org/?q=an%3A0261.18010), *Quantifiers and sheaves*


