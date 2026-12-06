# Yoneda

Area `PaperLib.CategoryTheory.Yoneda` of DeepMind's PaperLib: 6 modules, 259 public theorems, 94 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `HomCounting` | 40 | Locally Finite Categories and Categorical Hom-Counting |
| `HomEquivIso` | 18 | Yoneda Criterion for Natural Isomorphisms from Hom-Set Equivalences |
| `HomotopyCatYonedaInterop/ClassicalHomotopyCategoryRepresentableBridge` | 34 | Yoneda Representability and Invariant Factorization on `TopCat.HomotopyCat` |
| `MonoidalActionEnrichedInterop/PseudofunctorEnrichedBridge` | 64 | Monoidal Action Pseudofunctor and Enriched Monoidal Interoperability Bridge |
| `MorphismIdealRadicalInterop/JacobsonRadicalMorphismIdealQuotientBridge` | 50 | Jacobson Radical and Morphism-Ideal Quotient Bridge |
| `YonedaExtKanInterop/YonedaBaerKan` | 53 | Yoneda `Ext¹`, Baer Sums, Derived `Ext`, and Pointwise Left Kan Extensions |

### Locally Finite Categories and Categorical Hom-Counting

`PaperLib.CategoryTheory.Yoneda.HomCounting` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Yoneda/HomCounting.lean) · 40 public theorems · 9 definitions · 1,122 lines

This module develops locally finite categories (`PaperLib.CategoryTheory.IsLocallyFinite`), Lovász's mutual monomorphism and mutual epimorphism lemma, combinatorial categories (`PaperLib.CategoryTheory.IsCombinatorial`), Lovász's direct-product cancellation law, Pultr's hom-set fiber decomposition and combinatoriality theorems via categorical images and Pultr quotient morphisms (`PaperLib.CategoryTheory.IsPultrQuotient`), finite epimorphic sieve inclusion–exclusion via wide pushouts, and the combinatoriality theorems of Dawar–Jakl–Reggio and Reggio for categories equipped with proper factorization systems. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.IsLocallyFinite`, `PaperLib.CategoryTheory.isLocallyFinite_iff`, `PaperLib.CategoryTheory.finite_iso`, `PaperLib.CategoryTheory.finite_aut`: locally finite categories and finiteness of isomorphism and automorphism types.
- `PaperLib.CategoryTheory.IsCombinatorial`, `PaperLib.CategoryTheory.isCombinatorial_iff`: combinatorial categories in which incoming hom-set cardinalities determine objects up to isomorphism.
- `PaperLib.CategoryTheory.IsPultrQuotient`, `PaperLib.CategoryTheory.isPultrQuotient_iff`: Pultr quotient morphisms `e : X ⟶ Y` characterized by `(Y, 𝟙 Y, e)` being a categorical image.

**Main results**

- `PaperLib.CategoryTheory.IsLocallyFinite.of_fullyFaithful`, `PaperLib.CategoryTheory.IsLocallyFinite.of_equivalence`, `PaperLib.CategoryTheory.isLocallyFinite_iff_of_equivalence`: closure of local finiteness under faithful functors, equivalences, opposites, binary products, and functor categories `J ⥤ D` from finite categories, with instances on finite categories, thin categories, `FintypeCat`, and `FiniteGrp`.
- `PaperLib.CategoryTheory.isIso_of_endo_mono`, `PaperLib.CategoryTheory.isIso_of_endo_epi`, `PaperLib.CategoryTheory.isIso_of_mono_of_mono`, `PaperLib.CategoryTheory.isIso_and_isIso_of_mono_of_mono`, `PaperLib.CategoryTheory.nonempty_iso_of_mono_of_mono`, `PaperLib.CategoryTheory.isIso_of_epi_of_epi`, `PaperLib.CategoryTheory.isIso_and_isIso_of_epi_of_epi`, `PaperLib.CategoryTheory.nonempty_iso_of_epi_of_epi`, `PaperLib.CategoryTheory.endo_mono_iff_isIso`, `PaperLib.CategoryTheory.endo_epi_iff_isIso`, `PaperLib.CategoryTheory.endo_extremalEpi_iff_isIso`: Lovász's mutual monomorphism and mutual epimorphism lemma and endomorphism characterizations.
- `PaperLib.CategoryTheory.natCard_hom_eq_of_iso`, `PaperLib.CategoryTheory.IsCombinatorial.nonempty_iso_iff_forall_natCard_hom_eq`, `PaperLib.CategoryTheory.IsCombinatorial.of_equivalence`, `PaperLib.CategoryTheory.isCombinatorial_iff_of_equivalence`, `PaperLib.CategoryTheory.IsCombinatorial.nonempty_iso_of_prod_iso'`, `PaperLib.CategoryTheory.IsCombinatorial.nonempty_iso_of_prod_iso`, `PaperLib.CategoryTheory.isCombinatorial_of_partialOrder`: equivalence invariance, Lovász's direct-product cancellation law, and thin/`FintypeCat` combinatoriality instances.
- `PaperLib.CategoryTheory.IsPultrQuotient.of_isImage`, `PaperLib.CategoryTheory.IsPultrQuotient.extremalEpi`, `PaperLib.CategoryTheory.finite_isomorphismClasses_extremalEpi_mono`, `PaperLib.CategoryTheory.pultr_natCard_hom_eq_sum`, `PaperLib.CategoryTheory.exists_extremalEpi_not_isIso_mono_natCard_ne`, `PaperLib.CategoryTheory.isCombinatorial_of_finite_subobject`, `PaperLib.CategoryTheory.isCombinatorial_of_pultrQuotient_epi`, `PaperLib.CategoryTheory.isCombinatorial_of_wellFoundedLT_quotientObject`, `PaperLib.CategoryTheory.isCombinatorial_of_pultrQuotient_epi_of_wellFoundedLT`: Pultr's hom-set fiber decomposition formula and combinatoriality theorems, instantiated on `FiniteGrp`.
- `PaperLib.CategoryTheory.natCard_hom_not_factors_eq_sum`, `PaperLib.CategoryTheory.natCard_hom_not_factors_eq`, `PaperLib.CategoryTheory.isCombinatorial_of_isProperFactorization_of_hasPushout_epi`, `PaperLib.CategoryTheory.isCombinatorial_of_isProperFactorization_of_hasPushouts`, `PaperLib.CategoryTheory.exists_mem_left_not_isIso_mem_right_natCard_ne`, `PaperLib.CategoryTheory.isCombinatorial_of_isProperFactorization_of_isQuotientWellFounded`, `PaperLib.CategoryTheory.isCombinatorial_fin2_via_reggio`: finite epimorphic sieve inclusion–exclusion, the Dawar–Jakl–Reggio and Reggio theorems, and `Fin 2` benchmark.

**Sources**: [Lovász 2012](https://doi.org/10.1090/coll/060), *Large Networks and Graph Limits*; Hell & Nešetřil 2004, *Graphs and Homomorphisms*; [Adámek, Herrlich & Strecker 1990](https://openalex.org/W1534787852), *Abstract and Concrete Categories: The Joy of Cats*; [Pultr 1973](https://zbmath.org/?q=an%3A0278.18001), *Isomorphism types of objects in categories determined by numbers of morphisms*; [Lovász 1967](https://doi.org/10.1007/bf02280291), *Operations with structures*; [Lovász 1972](https://zbmath.org/?q=an%3A0251.18004), *Direct product in locally finite categories*


### Yoneda Criterion for Natural Isomorphisms from Hom-Set Equivalences

`PaperLib.CategoryTheory.Yoneda.HomEquivIso` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Yoneda/HomEquivIso.lean) · 18 public theorems · 2 definitions · 406 lines

This module establishes the universe-polymorphic Yoneda criterion constructing a natural isomorphism between two functors `F G : C ⥤ D` from a family of hom-set bijections natural in both arguments, in both the covariant (second-variable) and contravariant (first-variable) forms, together with concrete non-vacuity witnesses on the constant `ULift Bool` functor. All results are proved unconditionally under standard Lean axioms.

**Main definitions**

- `CategoryTheory.Functor.natIsoOfHomEquiv`: natural isomorphism `G ≅ F` induced by natural covariant hom-set equivalences `(F.obj X ⟶ Y) ≃ (G.obj X ⟶ Y)`.
- `CategoryTheory.Functor.natIsoOfHomEquivLeft`: natural isomorphism `F ≅ G` induced by natural contravariant hom-set equivalences `(Y ⟶ F.obj X) ≃ (Y ⟶ G.obj X)`.

**Main results**

- `CategoryTheory.Functor.natIsoOfHomEquiv_symm_left`, `CategoryTheory.Functor.natIsoOfHomEquiv_symm_right`: naturality of the inverse family `ψ.symm` in the covariant hom-equivalence criterion.
- `CategoryTheory.Functor.natIsoOfHomEquiv_hom_app`, `CategoryTheory.Functor.natIsoOfHomEquiv_inv_app`: explicit component formulas for the forward and inverse natural transformations of `CategoryTheory.Functor.natIsoOfHomEquiv`.
- `CategoryTheory.Functor.natIsoOfHomEquiv_apply`, `CategoryTheory.Functor.natIsoOfHomEquiv_symm_apply`: Yoneda recovery expressing `ψ` and `ψ.symm` as precomposition with the induced natural isomorphism.
- `CategoryTheory.Functor.natIsoOfHomEquiv_eq_of_hom_apply`, `CategoryTheory.Functor.natIsoOfHomEquiv_of_iso`: uniqueness and round-trip recovery of a natural isomorphism `G ≅ F` from its induced hom-equivalences.
- `CategoryTheory.Functor.natIsoOfHomEquivLeft_symm_left`, `CategoryTheory.Functor.natIsoOfHomEquivLeft_symm_right`: naturality of the inverse family `ψ.symm` in the contravariant hom-equivalence criterion.
- `CategoryTheory.Functor.natIsoOfHomEquivLeft_hom_app`, `CategoryTheory.Functor.natIsoOfHomEquivLeft_inv_app`: explicit component formulas for `CategoryTheory.Functor.natIsoOfHomEquivLeft`.
- `CategoryTheory.Functor.natIsoOfHomEquivLeft_apply`, `CategoryTheory.Functor.natIsoOfHomEquivLeft_symm_apply`: Yoneda recovery expressing `ψ` and `ψ.symm` as postcomposition with the induced natural isomorphism.
- `CategoryTheory.Functor.natIsoOfHomEquivLeft_eq_of_hom_apply`, `CategoryTheory.Functor.natIsoOfHomEquivLeft_of_iso`: uniqueness and round-trip recovery of a natural isomorphism `F ≅ G` from its induced hom-equivalences.
- `CategoryTheory.Functor.natIsoOfHomEquiv_const_uliftBool_hom_app_true`, `CategoryTheory.Functor.natIsoOfHomEquivLeft_const_uliftBool_hom_app_true`: concrete non-identity witnesses for both criteria on the constant `ULift Bool` functor.

**Literature-linked results**

- *theorem, exact match* — Construction of natural isomorphisms F ≅ G between functors from natural bijections Hom(X, F A) ≃ Hom(X, G A) and contravariant dual Hom(F A, X) ≃ Hom(G A, X) via Yoneda. (2 declarations; Mac Lane 1971; Riehl 2017)
- *theorem, close match* — Componentwise evaluation, invertibility, and round-trip formulas for Yoneda-induced natural isomorphisms. (6 declarations; Mac Lane 1971; Riehl 2017)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*


### Yoneda Representability and Invariant Factorization on `TopCat.HomotopyCat`

`PaperLib.CategoryTheory.Yoneda.HomotopyCatYonedaInterop.ClassicalHomotopyCategoryRepresentableBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Yoneda/HomotopyCatYonedaInterop/ClassicalHomotopyCategoryRepresentableBridge.lean) · 34 public theorems · 25 definitions · 1,080 lines

This module bridges the classical homotopy category `TopCat.HomotopyCat` with Yoneda representability, homotopy-invariant contravariant functors (including singular cohomology), and Seifert--van Kampen witnesses on compact contractible spaces under standard Lean axioms.

**Main declarations**

- `homotopyCatFactorOp`, `homotopyCatFactorOp_comp`, `homotopyCatFactorOp_unique`, `homotopyCatFactorOpNatTrans`: universal factorization of homotopy-invariant contravariant functors `TopCatᵒᵖ ⥤ D` and natural transformations through `TopCat.HomotopyCat.quotient.op`.
- `homotopyCat_quotient_yoneda_invariance`: Yoneda naturality and homotopy invariance across `TopCat.HomotopyCat.quotient` for `yoneda` and `uliftYoneda`.
- `homotopyCatRepresentableNatIsoMapSSetPiZero`: natural isomorphism identifying `TopCat.HomotopyCat.quotient.op ⋙ yoneda.obj (TopCat.HomotopyCat.quotient.obj Z)` with the functor `X ↦ SSet.π₀ (TopCat.mapSSet X Z)`.
- `homotopyCatSingularCohomologyFunctor`, `homotopyCat_singularCohomology_factor`: factorization of `TauCeti.singularCohomologyFunctor` through `TopCat.HomotopyCat`, homotopy-equivalence isomorphisms, and evaluation at the terminal object `PUnit`.
- `isIso_homotopyCat_quotient_of_contractibleSpace`: every contractible space is terminal in `TopCat.HomotopyCat`, so every functor factoring through `TopCat.HomotopyCat` identifies it with `PUnit`.
- `compactContractible_vanKampen_witness`: concrete compact Hausdorff nontrivial contractible witness on `ULift unitInterval` exhibiting open-cover van Kampen simple connectedness, terminal status in `TopCat.HomotopyCat`, and vanishing of positive-degree singular cohomology, together with an `H⁰` separation witness for `PUnit → Bool`.

**Literature-linked results**

- *theorem, close match* — Universal factorization of contravariant homotopy-invariant functors through Ho(Top)^op, Yoneda representability via pi_0(Sing X), singular cohomology factorization, and contractible-space Van Kampen bridge. (5 declarations; Quillen 1967; Strøm 1972; Goerss & Jardine 1999)
- *theorem, close match* — Uniqueness of Ho(Top)^op factorizations, homotopy-equivalence isomorphism invariance, singular cohomology descent, and non-homotopy-equivalent PUnit vs Bool separation via H^0. (7 declarations; Quillen 1967; Strøm 1972; Goerss & Jardine 1999)

**Sources**: [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*; [Goerss & Jardine 1999](https://doi.org/10.1007/978-3-0348-8707-6), *Simplicial Homotopy Theory*; [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Strøm 1972](https://doi.org/10.1007/bf01304912), *The homotopy category is a homotopy category*


### Monoidal Action Pseudofunctor and Enriched Monoidal Interoperability Bridge

`PaperLib.CategoryTheory.Yoneda.MonoidalActionEnrichedInterop.PseudofunctorEnrichedBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Yoneda/MonoidalActionEnrichedInterop/PseudofunctorEnrichedBridge.lean) · 64 public theorems · 31 definitions · 1,488 lines

Interoperability bridge between categorical monoid actions (`MonoidalLeftAction (Discrete M) C`), their pseudofunctorial realization (`LocallyDiscrete (SingleObj M) ⥤ᵖ Cat`) with strong transformations and modifications, and `V`-enriched (symmetric) monoidal categories (`EnrichedMonoidalCategory V C`, `EnrichedSymmetricMonoidalCategory V C`). All proofs rely only on standard Lean axioms.

**Public declarations** (extracted from source; the module docstring lists none)

`EquivariantFunctor`, `Hom`, `mkIso`, `forget`, `idObj`, `compObj`, `modificationEquiv_id_vcomp_simp`, `modificationEquiv_whiskerLeft_compat`, `modificationEquiv_whiskerRight_compat`, `modificationEquiv_hcomp_compat`, `equivariantFunctorEquivStrongTrans`, `pseudofunctorEquivModification2Equiv`, `pseudofunctorEquiv_modification_2equiv`, `pullbackMonoidalLeftAction`, `pullbackLeftLinear`, `enrichedPullbackMonoidalLeftAction`, `selfAction_enrichedTensorProd_compat`, `enrichedNatTransYonedaTensorProd`, `enrichedConstLeftForgetIsoActionLeft`, `enrichedConstRightForgetIsoTensorRight`, `enrichedConstRightLeftLinear`, `enrichedConstRightMap`, `enrichedConstLeftMap`, `enrichedConstRightUnitIso`, `enrichedConstLeftUnitIso`, `enrichedConstRightPullbackLeftLinear`, `enrichedConstRightModification`, `enrichedConstLeftLeftLinear`, `enrichedConstLeftIsoRight`, `enrichedConstLeftRight_leftLinear`, `boolProdFunctor`, `boolProdFunctorLeftLinear`, `boolFlipNatTrans`, `boolFlipNatTrans_involutive`, `modificationEquiv_boolFlip_ne_id`, `typeForgetFun`, `typeTensorEnrichedFunctor`, `typeEnrichedSymmetricMonoidalCategory`, `typeConstRight_δₗ_eval`, `typeConstRight_μₗ_eval` …

**Literature-linked results**

- *theorem, close match* — G-equivariant functors, 2-equivalence between equivariant functors/modifications and strong 2-natural transformations/modifications, and Janelidze-Kelly V-enriched actegory bridges. (6 declarations; Janelidze & Kelly 2001; Kelly 2005)
- *theorem, close match* — Horizontal/vertical pasting coherence of the 2-equivalence between equivariant functors and pseudofunctor transformations, compatibility with V-enriched self-actions and tensor products, and involutive Bool-flip witness. (7 declarations; Janelidze & Kelly 2001; Kelly 2005)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Janelidze & Kelly 2001](https://doi.org/10.70930/tac/raeo06rq), *A Note on Actions of a Monoidal Category*; [Kelly 2005](http://www.tac.mta.ca/tac/reprints/articles/10/tr10abs.html), *Basic concepts of enriched category theory*


### Jacobson Radical and Morphism-Ideal Quotient Bridge

`PaperLib.CategoryTheory.Yoneda.MorphismIdealRadicalInterop.JacobsonRadicalMorphismIdealQuotientBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Yoneda/MorphismIdealRadicalInterop/JacobsonRadicalMorphismIdealQuotientBridge.lean) · 50 public theorems · 7 definitions · 879 lines

This module develops the bridge between the categorical Jacobson radical `TauCeti.jacobsonRadical` / `TauCeti.jacobsonRadicalIdeal` and two-sided morphism-ideal quotients `TauCeti.MorphismIdeal.Quotient` for preadditive and `k`-linear categories.

**Main declarations**

- Radical powers and congruence/vanishing normal forms: `jacobsonRadicalSq_le_radicalIdeal_simp`, `jacobsonRadicalIdeal_pow_succ_le`, `jacobsonRadicalIdeal_pow_antitone`, `jacobsonRadicalIdeal_pow_le_self`, `jacobsonRadicalSq_hom_le_radical_hom`, `jacobsonRadicalIdeal_rel_iff`, `jacobsonRadicalSqIdeal_rel_iff`, `jacobsonRadicalIdeal_quotientFunctor_map_eq_iff`, `jacobsonRadicalSqIdeal_quotientFunctor_map_eq_iff`, `jacobsonRadicalIdeal_quotientFunctor_map_eq_zero_iff`, `jacobsonRadicalSqIdeal_quotientFunctor_map_eq_zero_iff`.
- Isomorphism and zero-object reflection across quotients by sub-radical ideals: `isIso_quotientFunctor_map_iff_of_le_radical`, `reflectsIsomorphisms_quotientFunctor_of_le_radical`, `isZero_quotientFunctor_obj_iff_of_le_radical`, `isIso_radicalQuotientFunctor_map_iff`, `reflectsIsomorphisms_radicalQuotientFunctor`, `id_mem_jacobsonRadical_iff_isZero`, `isZero_radicalQuotientFunctor_obj_iff`, `isIso_radicalSqQuotientFunctor_map_iff`, `reflectsIsomorphisms_radicalSqQuotientFunctor`, `id_mem_jacobsonRadicalSq_iff_isZero`, `isZero_radicalSqQuotientFunctor_obj_iff`.
- Radical pullback, radical-freeness of `C / rad(C)`, square-zero radical of `C / rad²(C)`, and preservation by full additive functors: `quotientFunctor_map_mem_jacobsonRadical_iff_of_le_radical`, `jacobsonRadicalIdeal_quotient_comap_of_le_radical`, `jacobsonRadical_quotient_radFree`, `jacobsonRadical_quotient_hom_eq_bot`, `jacobsonRadicalSq_quotient_sq_eq_bot`, `jacobsonRadicalSq_quotient_sq_hom_eq_bot`, `map_mem_jacobsonRadical_of_full`, `jacobsonRadicalIdeal_le_comap_of_full`, `jacobsonRadicalIdeal_le_kerIdeal_of_full_of_radFree`.
- Universal lift equivalence and kernel factorization: `kerIdeal_contains_radical_iff_factors`, `exists_radicalQuotient_factor_of_full_of_radFree`, `morphismIdealQuotient_lift_unique`, `morphismIdealQuotient_universalLift_equiv` (`_apply_obj`, `_symm_obj`), `radicalQuotientUniversalLiftEquiv` (`_apply_obj`, `_symm_obj`), `morphismIdealQuotient_lift_faithful_iff`, `morphismIdealQuotient_lift_full_iff`, `morphismIdealQuotient_lift_isEquivalence_iff`.
- `k`-linear bridges for `rad / rad²` and `Hom / rad`: `radicalQuotientSqRadicalSubmoduleEquiv` (`_mk`, `_symm_map`, `_congr`, `_congr_apply`), `radicalQuotientHomLinearEquiv` (`_mk`, `_symm_map`).
- Concrete examples on dual numbers over `ℚ`: `exists_strict_radicalSq_lt_radical_and_radFree_quotient`, `exists_nontrivial_radicalQuotientSq_irreducibleEquiv`, `exists_faithful_radicalQuotient_factorization`.

**Literature-linked results**

- *theorem, close match* — Universal lift equivalences for morphism-ideal and Kelly Jacobson-radical quotients, and explicit Hom/radical-module identifications on C / J(C)^2 and C / J(C). (4 declarations; Kelly 1964; Jacobson 1956)
- *theorem, exact match* — Nakayama/Kelly isomorphism reflection along quotients by ideals inside J(C), radical-freeness of C / J(C), and universal factorization through C / J(C) for radical-free targets. (7 declarations; Kelly 1964; Jacobson 1956; Krause 2021)

**Sources**: [Jacobson 1956](https://zbmath.org/?q=an%3A0073.02002), *Structure of rings*; [Happel 1988](https://doi.org/10.1017/cbo9780511629228), *Triangulated Categories in the Representation of Finite Dimensional Algebras*; [Krause 2021](https://doi.org/10.1017/9781108979108), *Homological Theory of Representations*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Kelly 1964](https://doi.org/10.1017/s1446788700024071), *On the radical of a category*


### Yoneda `Ext¹`, Baer Sums, Derived `Ext`, and Pointwise Left Kan Extensions

`PaperLib.CategoryTheory.Yoneda.YonedaExtKanInterop.YonedaBaerKan` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Yoneda/YonedaExtKanInterop/YonedaBaerKan.lean) · 53 public theorems · 20 definitions · 1,008 lines

This module bridges Quillen exact-category Yoneda `Ext¹` (`TauCeti.ExactStructure.Ext1`) with Mathlib's derived `Ext¹` (building on `PaperLib.CategoryTheory.Exact.ConflationK0Interop.ExactExtriangulatedBridge`) and the pointwise left Kan extension framework (`PaperLib.CategoryTheory.KanExtension.OppositePresheafLan`). All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.YonedaExtKanInterop.splittingOfRelTrivial`: explicit splitting of the underlying short complex induced by a Yoneda equivalence with the trivial extension.
- `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1Presheaf`, `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1Copresheaf`, `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1PresheafPushout`, `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1Bifunctor`: Yoneda `Ext¹` presheaves, copresheaves, pushout natural transformations, and the `Ext¹` bifunctor.
- `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1PresheafMapOfConflationExact`: natural transformation on `Ext¹` presheaves induced by an additive conflation-exact functor.
- `PaperLib.CategoryTheory.YonedaExtKanInterop.derivedExt1Presheaf`, `PaperLib.CategoryTheory.YonedaExtKanInterop.derivedExt1PresheafPushout`, `PaperLib.CategoryTheory.YonedaExtKanInterop.toExtPresheafHom`, `PaperLib.CategoryTheory.YonedaExtKanInterop.abelianExt1PresheafIso`: derived `Ext¹` presheaf, comparison morphism, and natural isomorphism in an abelian category with enough projectives.
- `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1PresheafIsPointwiseLeftKanExtension`, `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1LanOpDescOfConflationExact`, `PaperLib.CategoryTheory.YonedaExtKanInterop.yonedaOfExt1`: pointwise left Kan extension, universal conflation-exact comparison morphism, and Yoneda classification of `Ext¹` classes.

**Main results**

- `PaperLib.CategoryTheory.YonedaExtKanInterop.splitExtension_eq_zero_in_ext1_iff`, `PaperLib.CategoryTheory.YonedaExtKanInterop.splitExtension_tfae`, `PaperLib.CategoryTheory.YonedaExtKanInterop.splitExtension_pullback_iff`, `PaperLib.CategoryTheory.YonedaExtKanInterop.splitExtension_pushout_iff`, `PaperLib.CategoryTheory.YonedaExtKanInterop.splitExtension_of_splitExactStructure`: splitting characterizations of zero in Yoneda `Ext¹`.
- `PaperLib.CategoryTheory.YonedaExtKanInterop.baerSum_pushoutPullback_comm_bifunctor`, `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1_biprod_pushout_map`, `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1_biprod_pullback_map`, `PaperLib.CategoryTheory.YonedaExtKanInterop.pullbackLinearMap_comp_pushoutLinearMap`: Baer-sum bifunctoriality, external biproduct functoriality, and linear-map compatibility.
- `PaperLib.CategoryTheory.YonedaExtKanInterop.toExt_biprod`, `PaperLib.CategoryTheory.YonedaExtKanInterop.abelianEquiv_preserves_baerAdd_simp`, `PaperLib.CategoryTheory.YonedaExtKanInterop.abelianEquiv_symm_add`, `PaperLib.CategoryTheory.YonedaExtKanInterop.abelianExt1PresheafIso_naturality`: additive compatibility with derived `Ext¹` and naturality of the presheaf isomorphism.
- `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1_presheaf_lanOp_compatibility`, `PaperLib.CategoryTheory.YonedaExtKanInterop.ext1LanOpDescOfConflationExact_colimit_iota`, `PaperLib.CategoryTheory.YonedaExtKanInterop.yonedaEquiv_compYonedaIsoYonedaCompLan_ext1`, `PaperLib.CategoryTheory.YonedaExtKanInterop.yonedaEquiv_compYonedaIsoYonedaCompLan_ext1_desc`: pointwise left Kan extension compatibility and Yoneda representability bridge.

**Literature-linked results**

- *theorem, exact match* — Contravariant/covariant Ext^1 functors and bifunctor, derived vs Yoneda Ext^1 natural isomorphism, and pointwise left Kan extension compatibility with Yoneda. (8 declarations; Mac Lane 1963; Bühler 2010; Mac Lane 1971)
- *theorem, exact match* — Characterization of the zero element of Ext^1 as split extensions, pushout-pullback bifunctoriality of Baer sum, agreement of Yoneda and Abelian Ext^1, and pointwise Lan_op compatibility. (7 declarations; Mac Lane 1963; Bühler 2010; Mac Lane 1971)

**Sources**: [Mac Lane 1963](https://doi.org/10.1007/978-3-642-62029-4), *Homology*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Cartan & Eilenberg 1956, *Homological algebra*; [Weibel 1994](https://doi.org/10.1017/cbo9781139644136), *An Introduction to Homological Algebra*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bühler 2010](https://doi.org/10.1016/j.exmath.2009.04.004), *Exact categories*


