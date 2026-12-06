# Adjunction

Area `PaperLib.CategoryTheory.Adjunction` of DeepMind's PaperLib: 15 modules, 742 public theorems, 269 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `Codiscrete` | 80 | Codiscrete Categories, Lawvere's Quadruple Adjunction, and Exponential Ideals |
| `ColaxAdjPrecompEvalInterop/ColaxWhiskeringBridge` | 54 | Whiskering Coherence and Transport for Colax Adjunctions |
| `Frobenius` | 26 | Frobenius Functors and Frobenius Diagram Shapes |
| `FrobeniusShapes` | 27 | Monoid, Strongly Connected, Coproduct-Small, and Discrete Frobenius Shapes |
| `Idempotent` | 102 | Idempotent Endofunctors, Essential-Image Localizations, and Idempotent Adjunctions |
| `KleisliCartesianCompSilo/KleisliComparisonCartesianNatTransUnification` | 48 | Kleisli Comparison, Cartesian Natural Transformations, and Cartesian Monads |
| `MateMorphism` | 18 | Morphisms of Adjunctions and Mate Characterizations |
| `Mates` | 22 | Conjugate Commutation Mates and Adjoint Transport Across Equivalences |
| `MultiAdjoint` | 53 | Multi-Adjoints, Local Right Adjoints, and Multi-(Co)limits |
| `OverAdjunction` | 38 | Fullness, Faithfulness, and Units of Slice and Coslice Adjunctions |
| `PartOrd` | 33 | Poset Reflections, Thin Skeletal Categories, and Two-Cycle Separation |
| `Preorder` | 55 | Arrow-Reachability Preorders, Preorder Reflections, and Thin Categories |
| `RelativeAdjunction` | 25 | Relative Adjunctions, Absolute Left Lifting Diagrams, and LARI Adjunctions |
| `Retract` | 44 | Semi-Split Adjunctions, Retract Partners, Object Properties, and Discrete Pullbacks |
| `UniversalArrow` | 117 | Universal and Couniversal Arrows, Comma Initiality, and Induced Adjunctions |

### Codiscrete Categories, Lawvere's Quadruple Adjunction, and Exponential Ideals

`PaperLib.CategoryTheory.Adjunction.Codiscrete` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/Codiscrete.lean) · 80 public theorems · 18 definitions · 1,016 lines

Universe-polymorphic codiscrete categories `ULiftHom.{v} (Codiscrete X)`, the full and faithful embedding `Cat.codiscrete : Type u ⥤ Cat.{v, u}`, Lawvere's quadruple adjunction `Cat.connectedComponents ⊣ typeToCat ⊣ Cat.objects ⊣ Cat.codiscrete`, equivalent characterizations of codiscrete categories via unique hom-sets, the exponential ideal property of codiscrete categories, and connectedness and nontrivial separation from discrete categories. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main declarations**

- `PaperLib.CategoryTheory.Codiscrete.uliftHomIso`, `PaperLib.CategoryTheory.Codiscrete.uliftHomFunctor`, `PaperLib.CategoryTheory.Codiscrete.uliftHomFunctorOfFun`, `PaperLib.CategoryTheory.Codiscrete.functorToULiftHomEquiv`: universe-polymorphic codiscrete structure, functoriality, and natural hom-bijection `(C ⥤ ULiftHom.{v} (Codiscrete Y)) ≃ (C → Y)`.
- `PaperLib.CategoryTheory.Cat.codiscrete`, `PaperLib.CategoryTheory.Cat.objectsCodiscreteAdj`, `PaperLib.CategoryTheory.Cat.connectedComponentsObjectsTriple`, `PaperLib.CategoryTheory.Cat.typeToCatCodiscreteTriple`, `PaperLib.CategoryTheory.Cat.lawvere_quadruple_adjunction`, `PaperLib.CategoryTheory.Cat.isIso_objectsCodiscreteAdj_unit_app_iff_unique_hom`, `PaperLib.CategoryTheory.Cat.codiscrete_essImage_iff_unique_hom`, `PaperLib.CategoryTheory.Cat.isCodiscrete_tfae`: full/faithful codiscrete embedding, Lawvere's quadruple adjunction, reflectivity/coreflectivity, and codiscrete characterizations.
- `PaperLib.CategoryTheory.Codiscrete.functorCategoryEquivalence`, `PaperLib.CategoryTheory.Codiscrete.uliftHomFunctorCategoryEquivalence`: exponential ideal equivalences.
- `PaperLib.CategoryTheory.Codiscrete.instIsConnected`, `PaperLib.CategoryTheory.Codiscrete.instIsConnectedULiftHom`, `PaperLib.CategoryTheory.Codiscrete.uniqueConnectedComponents`, `PaperLib.CategoryTheory.Codiscrete.uniqueConnectedComponentsULiftHom`, `PaperLib.CategoryTheory.Codiscrete.isEmpty_discrete_equivalence_uliftHom`, `PaperLib.CategoryTheory.Cat.isEmpty_typeToCat_iso_codiscrete`: connectedness of nonempty codiscrete categories and separation from discrete categories for `[Nontrivial X]`.

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Lawvere 2007](https://doi.org/10.70930/tac/rwez60o2), *Axiomatic cohesion*


### Whiskering Coherence and Transport for Colax Adjunctions

`PaperLib.CategoryTheory.Adjunction.ColaxAdjPrecompEvalInterop.ColaxWhiskeringBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/ColaxAdjPrecompEvalInterop/ColaxWhiskeringBridge.lean) · 54 public theorems · 11 definitions · 1,072 lines

This module establishes whiskering, evaluation, postcomposition, precomposition, and identity coherence connecting colax natural transformations (`Oplax.OplaxTrans`), colax adjunctions (`CategoryTheory.Pseudofunctor.ColaxAdjunction`), functor bicategories (`PseudofunctorColaxCat`), pointwise evaluation (`TauCeti.CategoryTheory.Pseudofunctor.eval`), and precomposition (`CategoryTheory.Pseudofunctor.precomp`).

**Main declarations**

- `CategoryTheory.FunctorBicatColaxInterop.precompOplaxTrans_id_unitCoh`, `CategoryTheory.FunctorBicatColaxInterop.postcompOplaxTransIdIso`, `CategoryTheory.FunctorBicatColaxInterop.postcompOplaxTransCompIso`, `CategoryTheory.FunctorBicatColaxInterop.precompOplaxTrans_postcompOplaxTrans_assoc`, `CategoryTheory.FunctorBicatColaxInterop.postcompOplaxTrans_eval_whisker_simp`: unit, composition, middle-four associativity, and pointwise evaluation coherence for `precompOplaxTrans` and `postcompOplaxTrans`.
- `CategoryTheory.FunctorBicatColaxInterop.postcompColaxPseudofunctor`, `CategoryTheory.FunctorBicatColaxInterop.colaxAdjunctionPostcompUnit`, `CategoryTheory.FunctorBicatColaxInterop.colaxAdjunctionPostcompCounit`, `CategoryTheory.FunctorBicatColaxInterop.colaxAdjunctionPostcomp`, `CategoryTheory.FunctorBicatColaxInterop.colaxAdjunction_pointwiseAdjunction_atObj`: postcomposition transport of colax adjunctions `F ⊣_c U` to `postcompColaxPseudofunctor I F ⊣_c postcompColaxPseudofunctor I U` and objectwise agreement of the induced hom-category adjunctions.
- `CategoryTheory.FunctorBicatColaxInterop.precompColaxPseudofunctor`, `CategoryTheory.FunctorBicatColaxInterop.colaxAdjunction_precomp_transport`, `CategoryTheory.FunctorBicatColaxInterop.postcompOplaxTrans_precomp_eval_app`, `CategoryTheory.FunctorBicatColaxInterop.postcompOplaxTrans_precomp_eval_naturality`, `CategoryTheory.FunctorBicatColaxInterop.identityColaxAdjunction`, `CategoryTheory.FunctorBicatColaxInterop.identityColaxAdjunction_bicat_witness`: precomposition on `PseudofunctorColaxCat`, precomposition transport of postcomposed colax adjunctions, intertwining of `postcompOplaxTrans` with `precomp` and `eval`, the identity colax adjunction, and a concrete non-vacuity witness on nontrivial bicategories.

**Literature-linked results**

- *theorem, exact match* — Postcomposition pseudofunctoriality and induced unit/counit oplax transformations for colax adjunctions. (5 declarations; Bénabou 1967; Kelly & Street 1974; Leinster 2004)
- *theorem, exact match* — Naturality coherence for precomposition and postcomposition whiskering of oplax transformations. (2 declarations; Kelly & Street 1974; Leinster 2004)

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*


### Frobenius Functors and Frobenius Diagram Shapes

`PaperLib.CategoryTheory.Adjunction.Frobenius` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/Frobenius.lean) · 26 public theorems · 21 definitions · 857 lines

A functor `F : C ⥤ D` is a *Frobenius functor* (`CategoryTheory.Functor.IsFrobenius`) if it admits a single functor `G : D ⥤ C` that is simultaneously left and right adjoint to `F` (`G ⊣ F` and `F ⊣ G`), or equivalently if its left and right adjoints exist and are naturally isomorphic. Specializing to `Functor.const I : C ⥤ (I ⥤ C)` defines *Frobenius diagram shapes* (`CategoryTheory.IsFrobeniusCategory C I`), characterized under `(co)limit` existence by `Nonempty ((lim : (I ⥤ C) ⥤ C) ≅ colim)` and decomposed across connected components when `C` is complete, cocomplete, and pointed.

**Main declarations**

- `CategoryTheory.Functor.IsFrobenius`, `CategoryTheory.Functor.isFrobenius_iff`, `CategoryTheory.Functor.isFrobenius_iff_nonempty_iso`, `CategoryTheory.Functor.isFrobenius_iff_nonempty_iso'`, `CategoryTheory.Functor.isFrobenius_id`, `CategoryTheory.Functor.IsFrobenius.comp`, `CategoryTheory.Functor.isFrobenius_comp`, `CategoryTheory.Functor.isFrobenius_of_isEquivalence`, `CategoryTheory.Functor.isFrobenius_of_iso`, `CategoryTheory.NatIso.isFrobenius_iff`, `CategoryTheory.Equivalence.isFrobenius_comp_left_iff`, `CategoryTheory.Equivalence.isFrobenius_comp_right_iff`: Frobenius functors, adjoint instances, uniqueness criterion, and closure properties.
- `CategoryTheory.IsFrobeniusCategory`, `CategoryTheory.isFrobeniusCategory_iff`, `CategoryTheory.instIsFrobeniusConst`, `CategoryTheory.IsFrobeniusCategory.hasLimitsOfShape`, `CategoryTheory.IsFrobeniusCategory.hasColimitsOfShape`, `CategoryTheory.isFrobeniusCategory_iff_nonempty_lim_iso_colim`, `CategoryTheory.isFrobeniusCategory_iff_nonempty_colim_iso_lim`, `CategoryTheory.Equivalence.isFrobeniusCategory_congr_right`, `CategoryTheory.Equivalence.isFrobeniusCategory_congr_left`, `CategoryTheory.isFrobeniusCategory_of_isEmpty_iff_hasZeroObject`: Frobenius diagram shapes, `lim ≅ colim` criterion, equivalence invariance, and empty shapes.
- `CategoryTheory.ConnectedComponents.extendByZeroAt`, `CategoryTheory.ConnectedComponents.extendByZeroObj`, `CategoryTheory.ConnectedComponents.extendByZero`, `CategoryTheory.IsFrobeniusCategory.of_connectedComponents`, `CategoryTheory.IsFrobeniusCategory.discrete_connectedComponents`, `CategoryTheory.IsFrobeniusCategory.component_of_hasZeroObject`, `CategoryTheory.isFrobeniusCategory_iff_connectedComponents`: connected-component decomposition of Frobenius diagram shapes.

**Literature-linked results**

- *theorem, exact match* — Frobenius functor predicate (G -| F -| G), Frobenius diagram shape predicate, and extension-by-zero functor on connected components. (3 declarations; Morita 1965; Iglesias, Gómez-Torrecillas & N[acaron]st[acaron]sescu 1999; Caenepeel, Militaru & Zhu 2002)
- *theorem, exact match* — Equivalence of Frobenius functors with isomorphism of left and right adjoints, lim ~= colim characterization of Frobenius shapes, and reduction to connected components. (5 declarations; Morita 1965; Iglesias, Gómez-Torrecillas & N[acaron]st[acaron]sescu 1999; Caenepeel, Militaru & Zhu 2002)

**Sources**: [Caenepeel, Militaru & Zhu 2002](https://doi.org/10.1007/b83849), *Frobenius and Separable Functors for Generalized Module Categories and Nonlinear Equations*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Morita 1965](https://openalex.org/W1530207798), *Adjoint pairs of functors and Frobenius extensions*; [Iglesias, Gómez-Torrecillas & N[acaron]st[acaron]sescu 1999](https://doi.org/10.1080/00927879908826735), *Frobenius functors: applications*


### Monoid, Strongly Connected, Coproduct-Small, and Discrete Frobenius Shapes

`PaperLib.CategoryTheory.Adjunction.FrobeniusShapes` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/FrobeniusShapes.lean) · 27 public theorems · 19 definitions · 948 lines

Specializing Frobenius diagram shapes (`CategoryTheory.IsFrobeniusCategory C I`) to concrete index categories links ambidextrous limits and colimits to monoids with adjoined units, strong connectivity of connected shapes, coproduct-smallness, and finite biproducts in preadditive categories.

**Main declarations**

- `isFrobeniusCategory_singleObj_of_unique`, `isFrobeniusCategory_singleObj_punit`, `isFrobeniusCategory_singleObj_withOne_of_unique`, `isFrobeniusCategory_singleObj_withOne_punit_of_hasLimitsOfShape`, `isFrobeniusCategory_singleObj_withOne_punit`, `isFrobeniusCategory_singleObj_withOne_of_group`: Frobenius single-object monoid shapes (`PUnit`, `WithOne M` for unique `M`, and `WithOne G`).
- `initialStepObj`, `initialStepDiagram`, `nonempty_hom_of_isFrobeniusCategory_of_exists_not_isInitial`: initial-object step diagrams and strong connectivity of small connected Frobenius shapes under non-initiality.
- `IsCoproductSmall`, `isCoproductSmall_iff`, `Retract.isCoproductSmall`, `IsCoproductSmall.of_iso`, `Iso.isCoproductSmall_iff`, `Equivalence.isCoproductSmall_iff`, `isCoproductSmall_of_isZero`, `Limits.coprodToProdMatrix`: coproduct-small objects, retract and equivalence permanence, and the canonical matrix morphism `∐ X ⟶ ∏ᶜ X`.
- `isFrobeniusCategory_discrete_of_finite`, `isIso_coprodToProdMatrix_of_isFrobeniusCategory`, `finite_of_isFrobeniusCategory_discrete`, `isFrobeniusCategory_discrete_iff_finite`, `isCoproductSmall_moduleCat_self`, `isFrobeniusCategory_moduleCat_discrete_iff_finite`: preadditive discrete finiteness theorem and module-category specialization.
- `isFrobeniusCategory_discrete_of_unique`, `isFrobeniusCategory_type_discrete_punit`, `not_isFrobeniusCategory_type_discrete_pempty`, `not_isFrobeniusCategory_type_discrete_bool`, `not_isFrobeniusCategory_type_walking_arrow`, `not_isFrobeniusCategory_moduleCat_int_discrete_nat`: `Type u` and `ModuleCat ℤ` witnesses.

**Literature-linked results**

- *theorem, exact match* — Coproduct-small object predicate, canonical matrix morphism from coproduct to product in a preadditive category, and finite discrete biproduct Frobenius instance. (3 declarations; Caenepeel, Militaru & Zhu 2002; Mac Lane 1998)
- *theorem, exact match* — Strong connectivity of Frobenius shapes and equivalence of discrete Frobenius shapes (coproduct ~= product) with finiteness for coproduct-small additive categories such as ModuleCat R. (5 declarations; Caenepeel, Militaru & Zhu 2002; Mac Lane 1998)

**Sources**: [Caenepeel, Militaru & Zhu 2002](https://doi.org/10.1007/b83849), *Frobenius and Separable Functors for Generalized Module Categories and Nonlinear Equations*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Idempotent Endofunctors, Essential-Image Localizations, and Idempotent Adjunctions

`PaperLib.CategoryTheory.Adjunction.Idempotent` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/Idempotent.lean) · 102 public theorems · 35 definitions · 1,105 lines

This module develops pointed and copointed endofunctors, their idempotent structures and costructures, unique promotion to idempotent monads and comonads, essential-image reflections and coreflections, the six-way characterization of idempotent adjunctions, the Applegate–Tierney fixed essential-image equivalence, and separating order-category witnesses on `ℕ` and `ℤ`.

**Main declarations**

- `CategoryTheory.PointedEndofunctor`, `CategoryTheory.PointedEndofunctor.IsLocal`, `CategoryTheory.PointedEndofunctor.IsIdempotent`, `CategoryTheory.Functor.HasIdempotentStructure`, `CategoryTheory.CopointedEndofunctor`, `CategoryTheory.CopointedEndofunctor.IsColocal`, `CategoryTheory.CopointedEndofunctor.IsIdempotent`, `CategoryTheory.Functor.HasIdempotentCostructure`, `CategoryTheory.Adjunction.IsIdempotent`: pointed and copointed endofunctors, local/colocal objects, idempotent (co)structures, and idempotent adjunctions.
- `CategoryTheory.PointedEndofunctor.map_unit_eq_unit_app`, `CategoryTheory.PointedEndofunctor.essImage_iff_isLocal`, `CategoryTheory.PointedEndofunctor.toMonad`, `CategoryTheory.PointedEndofunctor.monad_mul_unique`, `CategoryTheory.PointedEndofunctor.equivIdempotentMonad`, and dual `CategoryTheory.CopointedEndofunctor.map_counit_eq_counit_app`, `CategoryTheory.CopointedEndofunctor.essImage_iff_isColocal`, `CategoryTheory.CopointedEndofunctor.toComonad`, `CategoryTheory.CopointedEndofunctor.comonad_comul_unique`, `CategoryTheory.CopointedEndofunctor.equivIdempotentComonad`: coherence, essential-image identification, unique (co)monad promotion, and bijections with idempotent (co)monads.
- `CategoryTheory.Functor.essImageInclusion`, `CategoryTheory.PointedEndofunctor.essImageAdjunction`, `CategoryTheory.PointedEndofunctor.instReflectiveEssImageInclusion`, `CategoryTheory.PointedEndofunctor.ofEssImageAdjunction`, `CategoryTheory.Functor.hasIdempotentStructure_iff_nonempty_adjunction`, `CategoryTheory.PointedEndofunctor.ofReflective`, and dual `CategoryTheory.CopointedEndofunctor.essImageAdjunction`, `CategoryTheory.CopointedEndofunctor.instCoreflectiveEssImageInclusion`, `CategoryTheory.CopointedEndofunctor.ofEssImageAdjunction`, `CategoryTheory.Functor.hasIdempotentCostructure_iff_nonempty_adjunction`, `CategoryTheory.CopointedEndofunctor.ofCoreflective`, `CategoryTheory.Functor.equivEssImageOfCoreflective`: reflective/coreflective essential-image localizations and coreflective essential-image equivalence.
- `CategoryTheory.Adjunction.nonempty_reflective_iff_isIso_counit`, `CategoryTheory.Adjunction.nonempty_coreflective_iff_isIso_unit`, `CategoryTheory.Adjunction.isIdempotent_tfae`, `CategoryTheory.Adjunction.isIso_unit_app_iff_essImage`, `CategoryTheory.Adjunction.isIso_counit_app_iff_essImage`, `CategoryTheory.Adjunction.essImageEquivalence`: reflectivity/coreflectivity criteria, six-way `List.TFAE` characterization of idempotent adjunctions, and Applegate–Tierney equivalence.
- `CategoryTheory.maxOnePointedEndofunctor`, `CategoryTheory.minZeroCopointedEndofunctor`, `CategoryTheory.natSuccEndofunctor`: threshold, truncation, and successor endofunctors on `ℕ` and `ℤ` separating idempotent structures and costructures.

**Literature-linked results**

- *theorem, exact match* — Pointed and copointed endofunctors, local/colocal objects, and idempotence predicates. (7 declarations; Applegate & Tierney 1969; Gabriel & Zisman 1967; Borceux 1994)
- *theorem, exact match* — Identification of idempotent adjunctions with idempotent induced monads, unit coherence, essential-image localization equivalence, and non-idempotent separation witnesses. (5 declarations; Applegate & Tierney 1969; Gabriel & Zisman 1967; Borceux 1994)

**Sources**: [Gabriel & Zisman 1967](https://doi.org/10.1007/978-3-642-85844-4), *Calculus of Fractions and Homotopy Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Applegate & Tierney 1969](https://doi.org/10.1007/bfb0083086), *Categories with models*


### Kleisli Comparison, Cartesian Natural Transformations, and Cartesian Monads

`PaperLib.CategoryTheory.Adjunction.KleisliCartesianCompSilo.KleisliComparisonCartesianNatTransUnification` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/KleisliCartesianCompSilo/KleisliComparisonCartesianNatTransUnification.lean) · 48 public theorems · 5 definitions · 901 lines

This module unifies cartesian natural transformations, cartesian monads, cartesian monad morphisms, and the Kleisli / co-Kleisli adjunction-comparison constructions at arbitrary universe generality, verified under standard Lean axioms:

1. **Cartesianity along `Kleisli.adjToMonadIso` and `Cokleisli.adjToComonadIso`**: cartesianity of the induced comparison isomorphisms, invariance of `IsCartesianMonad`, `IsNullary`, `IsEssentiallyNullary`, unit cartesianity, and multiplication cartesianity across `Kleisli.Adjunction.adj`.
2. **Cartesian monad morphisms and Kleisli functoriality**: `IsCartesianMonadHom`, identity, composition, isomorphism invariance, pullback extraction, the natural transformation `fromKleisliNatTrans` accompanying `Kleisli.mapMonadHom`, its identity/composition/iso cartesianity, and converse cartesianity recovery via `Kleisli.Adjunction.toKleisli`.
3. **Kleisli comparison squares, cartesian adjunctions, and co-Kleisli duality**: pullback naturality squares along `Kleisli.comparison` and `Kleisli.toAlgebra`, equivalence descent along `Kleisli.comparison` when essentially surjective and along `Kleisli.equivOfIsoMonads`, preservation of cartesianity along `Kleisli.Adjunction.fromKleisli`, induced cartesian monads from cartesian adjunctions, and co-Kleisli duals.
4. **Exception/Maybe monads `coprodMonad B` on `Type u` and separating examples**: pullback preservation, cartesianity of unit and multiplication, nullarity, non-triviality against `Monad.id`, cartesianity of `Kleisli.collapseCoprodBoolHom`, and negative sharpness examples.

**Main definitions**

- All declarations live in `namespace PaperLib.CategoryTheory.Adjunction`:
- `IsCartesianMonadHom`: predicate asserting that a monad morphism has a cartesian underlying natural transformation.
- `fromKleisliNatTrans`: the canonical natural transformation `fromKleisli T₁ ⟶ mapMonadHom θ ⋙ fromKleisli T₂` induced by a monad morphism `θ : T₁ ⟶ T₂`.
- `idToConstPUnitMonadHom`: the unique monad morphism from `Monad.id (Type 0)` to `Monad.constPUnitMonad`.

**Main results**

- `kleisli_adjToMonadIso_isCartesian_simp`: `(Kleisli.Adjunction.adj T).toMonad` is cartesian iff `T` is cartesian.
- `isCartesianMonadHom_of_isCartesianNatTrans_fromKleisli`: cartesianity of `fromKleisliNatTrans θ` implies cartesianity of `θ`.
- `isCartesianNatTrans_whiskerLeft_kleisliComparison_iff_of_essSurj`: equivalence descent of cartesian natural transformations along `Kleisli.comparison`.
- `isCartesianMonad_adj_toMonad_of_cartesian_adj`: every cartesian adjunction induces a cartesian monad.
- `isCartesianMonad_coprodMonad_type`: every exception monad `coprodMonad B` on `Type u` is cartesian (and nullary).
- `not_nonempty_coprodMonad_iso_id`: for every nonempty `B : Type u`, `coprodMonad B` is not isomorphic to `Monad.id (Type u)`.
- `exists_isCartesianMonadHom_not_faithful_kleisli`: a cartesian monad morphism between cartesian monads need not induce a faithful Kleisli functor.

**Literature-linked results**

- *theorem, exact match* — Cartesian monad morphism predicate and natural transformation recovery from a Kleisli functor. (2 declarations; Kleisli 1965; Weber 2004; Leinster 2004)
- *theorem, exact match* — Cartesianity of Kleisli/co-Kleisli comparison squares, induced cartesian monads from cartesian adjunctions, and Maybe vs. constant-unit monad witnesses. (5 declarations; Weber 2004; Leinster 2004; Kleisli 1965)

**Sources**: [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kleisli 1965](https://doi.org/10.1090/s0002-9939-1965-0177024-4), *Every Standard Construction is Induced by a Pair of Adjoint Functors*; [Weber 2004](https://doi.org/10.70930/tac/p68r8xve), *Generic morphisms, parametric representationsand weakly cartesian monads*


### Morphisms of Adjunctions and Mate Characterizations

`PaperLib.CategoryTheory.Adjunction.MateMorphism` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/MateMorphism.lean) · 18 public theorems · 2 definitions · 405 lines

Given adjunctions `adj₁ : L₁ ⊣ R₁` (`C ⇄ D`) and `adj₂ : L₂ ⊣ R₂` (`E ⇄ F`) connected by functors `G : C ⥤ E` and `H : D ⥤ F`, two natural transformations `α : TwoSquare G L₁ L₂ H` (`G ⋙ L₂ ⟶ L₁ ⋙ H`) and `β : TwoSquare R₁ H G R₂` (`R₁ ⋙ G ⟶ H ⋙ R₂`) form a lax morphism of adjunctions when `β = mateEquiv adj₁ adj₂ α`. This module develops the predicate `PaperLib.CategoryTheory.Adjunction.AreMates`, proves its six-way characterization via units, counits, and hom-set adjunction transposes, establishes pasting and conjugate-whiskering closure, proves iso-preservation across equivalences of categories, and provides concrete `Bool`-preorder witnesses showing that neither `mateEquiv` nor `(mateEquiv ...).symm` preserves `IsIso` in general, all under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.Adjunction.AreMates`: predicate stating that `α` and `β` are mates across `adj₁` and `adj₂`.
- `PaperLib.CategoryTheory.Adjunction.boolBotTopAdj`: adjunction between the constant functors at `false` and `true` on the preorder `Bool`.

**Main results**

- `PaperLib.CategoryTheory.Adjunction.areMates_def`, `PaperLib.CategoryTheory.Adjunction.areMates_iff_eq_mateEquiv`, `PaperLib.CategoryTheory.Adjunction.areMates_iff_eq_mateEquiv_symm`, `PaperLib.CategoryTheory.Adjunction.areMates_mateEquiv`, `PaperLib.CategoryTheory.Adjunction.areMates_mateEquiv_symm`, `PaperLib.CategoryTheory.Adjunction.areMates_iff_unit`, `PaperLib.CategoryTheory.Adjunction.areMates_iff_counit`, `PaperLib.CategoryTheory.Adjunction.areMates_iff_homEquiv`, `PaperLib.CategoryTheory.Adjunction.areMates_iff_homEquiv_symm`, `PaperLib.CategoryTheory.Adjunction.areMates_tfae`: six-way characterization of mate pairs via forward/inverse mates, units, counits, and hom-set transposes.
- `PaperLib.CategoryTheory.Adjunction.AreMates.id_horiz`, `PaperLib.CategoryTheory.Adjunction.AreMates.vcomp`, `PaperLib.CategoryTheory.Adjunction.AreMates.hcomp`, `PaperLib.CategoryTheory.Adjunction.AreMates.whiskerLeft`, `PaperLib.CategoryTheory.Adjunction.AreMates.whiskerRight`, `PaperLib.CategoryTheory.Adjunction.isIso_mateEquiv_iff_of_isEquivalence`: identity, vertical/horizontal pasting, conjugate whiskering, and invertibility across equivalences of categories.
- `PaperLib.CategoryTheory.Adjunction.exists_isIso_not_isIso_mateEquiv`, `PaperLib.CategoryTheory.Adjunction.exists_isIso_not_isIso_mateEquiv_symm`: sharpness witnesses showing that neither `mateEquiv` nor its inverse preserves `IsIso` without equivalence hypotheses.

**Literature-linked results**

- *theorem, exact match* — Mate relation between natural transformations across a square connecting two adjunctions. (1 declaration; Kelly & Street 1974; Mac Lane 1998)
- *theorem, exact match* — Equivalent characterizations of conjugate/mate natural transformations (unit, counit, Hom-set transpose) and functoriality under vertical and horizontal pasting. (7 declarations; Kelly & Street 1974; Mac Lane 1998)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*


### Conjugate Commutation Mates and Adjoint Transport Across Equivalences

`PaperLib.CategoryTheory.Adjunction.Mates` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/Mates.lean) · 22 public theorems · 8 definitions · 443 lines

When four adjunctions form a square of categories, passing to composite adjunctions along the two routes of the square identifies left-adjoint commutation natural isomorphisms bijectively with right-adjoint commutation natural isomorphisms. Specializing one pair of sides to adjoint equivalences yields a two-sided conjugate dictionary for transporting adjoints and commutation data across equivalences of categories.

**Main declarations**

- `CategoryTheory.Adjunction.conjugateCommIsoEquiv`, `CategoryTheory.Adjunction.nonempty_commIso_iff`, `CategoryTheory.Adjunction.conjugateCommIsoEquiv_refl`, `CategoryTheory.Adjunction.conjugateCommIsoEquiv_hom_app`, `CategoryTheory.Adjunction.conjugateCommIsoEquiv_inv_app`, `CategoryTheory.Adjunction.conjugateCommIsoEquiv_symm_hom_app`, `CategoryTheory.Adjunction.conjugateCommIsoEquiv_symm_inv_app`: canonical bijection `(F₁ ⋙ L₂ ≅ L₁ ⋙ F₂) ≃ (G₂ ⋙ R₁ ≅ R₂ ⋙ G₁)` between left and right commutation natural isomorphisms across a square of adjunctions, identity preservation on endoadjunctions, and explicit unit–counit component formulas in all four directions.
- `CategoryTheory.Iso.symmEquiv`, `CategoryTheory.Adjunction.commEquivalenceIsoEquiv`, `CategoryTheory.Adjunction.nonempty_commEquivalenceIso_iff`, `CategoryTheory.Adjunction.ofRightCompEquivalence`, `CategoryTheory.Adjunction.leftAdjointCompEquivalenceIso`, `CategoryTheory.Adjunction.ofLeftCompEquivalence`, `CategoryTheory.Adjunction.rightAdjointCompEquivalenceIso`: canonical bijection `(L₁ ⋙ eD.functor ≅ eC.functor ⋙ L₂) ≃ (R₁ ⋙ eC.functor ≅ eD.functor ⋙ R₂)` intertwining adjoints across equivalences of categories, together with symmetric left- and right-adjoint transport and uniqueness natural isomorphisms.
- `CategoryTheory.prodSwapAssocIso`, `CategoryTheory.Types.conjugateCommIsoEquiv_prodSwapAssocIso_hom_app`, `CategoryTheory.Types.conjugateCommIsoEquiv_prodSwapAssocIso_nat_ne_refl`: outer-factor swap natural isomorphism on binary Cartesian products in `Type u`, explicit argument-swapping evaluation of its conjugate mate across `CategoryTheory.Types.tensorProductAdjunction`, and separation from the identity natural isomorphism on `ℕ`.

**Literature-linked results**

- *theorem, exact match* — Bijection between left-adjoint and right-adjoint commutation isomorphisms and adjoint transport along equivalences. (4 declarations; Kelly & Street 1974; Mac Lane 1998)
- *theorem, exact match* — Equivalence of commutation up to natural isomorphism for left and right adjoints in a square of adjunctions. (2 declarations; Kelly & Street 1974; Mac Lane 1998)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Kelly & Street 1974](https://doi.org/10.1007/bfb0063101), *Review of the elements of 2-categories*


### Multi-Adjoints, Local Right Adjoints, and Multi-(Co)limits

`PaperLib.CategoryTheory.Adjunction.MultiAdjoint` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/MultiAdjoint.lean) · 53 public theorems · 53 definitions · 1,420 lines

Foundational theory of multi-initial/multi-terminal families, multi-(co)limits, local right adjoints, right multi-adjoints, automatic Beck–Chevalley isomorphisms, Freyd-style multi-adjoint functor theorems, the co-nerve functor, and closure properties of multireflective subcategories. All results are proved under standard Lean axioms.

**Main declarations**

- `PaperLib.CategoryTheory.Limits.MultiInitialFamily`, `PaperLib.CategoryTheory.Limits.HasMultiInitialFamily`, `PaperLib.CategoryTheory.Limits.WeaklyInitialFamily`, `PaperLib.CategoryTheory.Limits.MultiTerminalFamily`, `PaperLib.CategoryTheory.Limits.HasMultiTerminalFamily`: small multi-initial, weakly initial, and multi-terminal families, with connected-component uniqueness.
- `PaperLib.CategoryTheory.Limits.MultiLimit`, `PaperLib.CategoryTheory.Limits.HasMultiLimit`, `PaperLib.CategoryTheory.Limits.IsMultiComplete`, `PaperLib.CategoryTheory.Limits.IsMulticontinuous`, `PaperLib.CategoryTheory.Limits.MultiColimit`, `PaperLib.CategoryTheory.Limits.HasMultiColimit`, `PaperLib.CategoryTheory.Limits.IsMultiCocomplete`, `PaperLib.CategoryTheory.Limits.IsMulticocontinuous`: multi-(co)limits, multi-(co)completeness, and multi-(co)continuity.
- `PaperLib.CategoryTheory.Limits.HasConnectedLimits`, `PaperLib.CategoryTheory.Limits.PreservesConnectedLimits`, `PaperLib.CategoryTheory.Limits.hasWidePullbacks_iff_forall_hasProducts_over`, `PaperLib.CategoryTheory.Limits.preservesWidePullback_iff_forall_preservesProducts_over`: connected-limit classes and wide pullbacks vs. slice products.
- `PaperLib.CategoryTheory.IsRightMultiAdjoint`, `PaperLib.CategoryTheory.IsLocalRightAdjoint`, `PaperLib.CategoryTheory.LocalAdjunction`, `PaperLib.CategoryTheory.LocalAdjunction.beckChevalleyMate`, `PaperLib.CategoryTheory.LocalAdjunction.isIso_beckChevalleyMate`, `PaperLib.CategoryTheory.LocalAdjunction.localUnitSelfIso`, `PaperLib.CategoryTheory.LocalAdjunction.isIso_of_localUnit_fac`, `PaperLib.CategoryTheory.LocalAdjunction.localUnit_iso_of_connected`, `PaperLib.CategoryTheory.LocalAdjunction.isInitialLocalUnitOver`: local right adjoints, automatic Beck–Chevalley, and local-unit properties.
- `PaperLib.CategoryTheory.isRightMultiAdjoint_of_isLocalRightAdjoint`, `PaperLib.CategoryTheory.isRightMultiAdjoint_of_isLocalRightAdjoint_of_preservesEqualizers`, `PaperLib.CategoryTheory.isRightMultiAdjoint_iff_solutionSetCondition_preservesConnectedLimits`: sharp multi-adjoint functor theorems.
- `PaperLib.CategoryTheory.coNerve`, `PaperLib.CategoryTheory.coNerveElementsEquivStructuredArrow`, `PaperLib.CategoryTheory.coNerveIsoCoprodCoyoneda`, `PaperLib.CategoryTheory.isRightMultiAdjoint_iff_coNerve_elements_connected_limit`, `PaperLib.CategoryTheory.isLocalRightAdjoint_iff_coNerve_elements_component_localInitial`: co-nerve decomposition into coproducts of corepresentables and componentwise limits.
- `PaperLib.CategoryTheory.hasMultiColimit_of_full_faithful_isRightMultiAdjoint`, `PaperLib.CategoryTheory.createsLimitsOfShapeOfIsRelativelyFullFaithful`, `PaperLib.CategoryTheory.closures_of_full_multireflective`: multireflective subcategory closure theorems.
- Concrete witnesses on `SingleObj (Multiplicative (ZMod 2)) ⥤ Discrete PUnit` and `Discrete Bool ⥤ Type 0`.

**Literature-linked results**

- *theorem, exact match* — Right multi-adjoints are local right adjoints satisfying Freyd's solution-set condition and preserving connected limits (and wide pullbacks). (4 declarations; Diers 1980; Adámek & Rosický 1994)

**Sources**: [Diers 1980](https://doi.org/10.1016/0022-4049(80)90081-x), *Multimonads and multimonadic categories*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Diers 1978](https://openalex.org/W420776796), *Familles universelles de morphismes*


### Fullness, Faithfulness, and Units of Slice and Coslice Adjunctions

`PaperLib.CategoryTheory.Adjunction.OverAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/OverAdjunction.lean) · 38 public theorems · 4 definitions · 677 lines

For any morphism `f : X ⟶ Y` in a category `C`, post-composing structure arrows with `f` defines the covariant slice functor `Over.map f : Over X ⥤ Over Y`, while pre-composing costructure arrows with `f` defines the contravariant coslice functor `Under.map f : Under Y ⥤ Under X`.

**Main definitions**

- `PaperLib.CategoryTheory.Over.fullyFaithfulMapOfMono`, `PaperLib.CategoryTheory.Over.fullyFaithfulMapOfMono_preimage`, `PaperLib.CategoryTheory.Over.fullyFaithfulMapOfMono_preimage_left`: canonical `FullyFaithful` witness for `Over.map f` when `f` is a monomorphism.
- `PaperLib.CategoryTheory.Over.splitMonoMapPullbackAdjUnitAppLeft`, `PaperLib.CategoryTheory.Over.splitMonoMapPullbackAdjUnitAppLeft_def`, `PaperLib.CategoryTheory.Over.splitMonoMapPullbackAdjUnitAppLeft_retraction`, `PaperLib.CategoryTheory.Over.isSplitMono_mapPullbackAdj_unit_app_left`: split-monomorphism witness and retraction formula for the underlying morphism of the unit of `Over.mapPullbackAdj f`.
- `PaperLib.CategoryTheory.Under.fullyFaithfulMapOfEpi`, `PaperLib.CategoryTheory.Under.fullyFaithfulMapOfEpi_preimage`, `PaperLib.CategoryTheory.Under.fullyFaithfulMapOfEpi_preimage_right`: canonical `FullyFaithful` witness for `Under.map f` when `f` is an epimorphism.
- `PaperLib.CategoryTheory.Under.splitEpiMapPushoutAdjCounitAppRight`, `PaperLib.CategoryTheory.Under.splitEpiMapPushoutAdjCounitAppRight_def`, `PaperLib.CategoryTheory.Under.splitEpiMapPushoutAdjCounitAppRight_section`, `PaperLib.CategoryTheory.Under.isSplitEpi_mapPushoutAdj_counit_app_right`: split-epimorphism witness and section formula for the underlying morphism of the counit of `Under.mapPushoutAdj f`.

**Main results**

- `PaperLib.CategoryTheory.Under.isIso_right`: the underlying morphism of an isomorphism in `Under X` is an isomorphism in the ambient category.
- `PaperLib.CategoryTheory.Over.faithful_map`, `PaperLib.CategoryTheory.Over.reflectsIsomorphisms_map`, `PaperLib.CategoryTheory.Under.faithful_map`, `PaperLib.CategoryTheory.Under.reflectsIsomorphisms_map`: `Over.map f` and `Under.map f` are always faithful and reflect isomorphisms.
- `PaperLib.CategoryTheory.Under.isPushout_pushout_map_right`: cobase change `Under.pushout f` sends any coslice morphism to a pushout square along the first pushout injections.
- `PaperLib.CategoryTheory.Over.full_map_of_mono`, `PaperLib.CategoryTheory.Over.mono_of_full_map`, `PaperLib.CategoryTheory.Over.full_map_iff_mono`, `PaperLib.CategoryTheory.Over.nonempty_full_map_iff_mono`, `PaperLib.CategoryTheory.Over.nonempty_fullyFaithful_map_iff_mono`, `PaperLib.CategoryTheory.Over.tfae_mono_full_map`: pullback-free equivalence between `Mono f`, fullness of `Over.map f`, and full faithfulness of `Over.map f` (and dual `Under` characterizations for `Epi f`: `PaperLib.CategoryTheory.Under.full_map_of_epi`, `PaperLib.CategoryTheory.Under.epi_of_full_map`, `PaperLib.CategoryTheory.Under.full_map_iff_epi`, `PaperLib.CategoryTheory.Under.nonempty_full_map_iff_epi`, `PaperLib.CategoryTheory.Under.nonempty_fullyFaithful_map_iff_epi`, `PaperLib.CategoryTheory.Under.tfae_epi_full_map`).
- `PaperLib.CategoryTheory.Over.mapPullbackAdj_unit_app_left_fst`, `PaperLib.CategoryTheory.Over.mapPullbackAdj_unit_app_left_snd`, `PaperLib.CategoryTheory.Over.mono_of_isIso_mapPullbackAdj_unit_app_mk_id`, `PaperLib.CategoryTheory.Over.isIso_mapPullbackAdj_unit_iff_mono`, `PaperLib.CategoryTheory.Over.isIso_mapPullbackAdj_unit_app_mk_id_iff_mono`, `PaperLib.CategoryTheory.Over.tfae_mono_mapPullbackAdj_unit`: projection laws and monomorphism characterizations for the unit of `Over.mapPullbackAdj f` (and dual `Under` counit characterizations for `Under.mapPushoutAdj f`: `PaperLib.CategoryTheory.Under.inl_mapPushoutAdj_counit_app_right`, `PaperLib.CategoryTheory.Under.inr_mapPushoutAdj_counit_app_right`, `PaperLib.CategoryTheory.Under.epi_of_isIso_mapPushoutAdj_counit_app_mk_id`, `PaperLib.CategoryTheory.Under.isIso_mapPushoutAdj_counit_iff_epi`, `PaperLib.CategoryTheory.Under.isIso_mapPushoutAdj_counit_app_mk_id_iff_epi`, `PaperLib.CategoryTheory.Under.tfae_epi_mapPushoutAdj_counit`).
- `PaperLib.CategoryTheory.Over.mono_ofHom_int_mul_two`, `PaperLib.CategoryTheory.Over.nonempty_fullyFaithful_map_ofHom_int_mul_two`, `PaperLib.CategoryTheory.Over.isIso_mapPullbackAdj_unit_ofHom_int_mul_two`, `PaperLib.CategoryTheory.Over.not_mono_ofHom_int_zero`, `PaperLib.CategoryTheory.Over.not_full_map_ofHom_int_zero`, `PaperLib.CategoryTheory.Over.not_nonempty_full_map_ofHom_int_zero`, `PaperLib.CategoryTheory.Over.not_isIso_mapPullbackAdj_unit_ofHom_int_zero`: positive and negative monomorphism witnesses on integer slices in `Type 0`.

**Literature-linked results**

- *theorem, exact match* — Characterizations of monomorphisms and epimorphisms via fullness of slice/coslice composition and invertibility of base-change unit/counit. (8 declarations; Borceux 1994; Johnstone 2002)

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Poset Reflections, Thin Skeletal Categories, and Two-Cycle Separation

`PaperLib.CategoryTheory.Adjunction.PartOrd` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/PartOrd.lean) · 33 public theorems · 11 definitions · 563 lines

Composing the arrow-reachability preorder reflection `Cat.toPreord` with antisymmetrization `preordToPartOrd` defines the universal poset reflection `Cat.toPartOrd : Cat.{v, u} ⥤ PartOrd.{u}`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.Cat.toPartOrd`, `PaperLib.CategoryTheory.Cat.toPartOrdAdj`, `PaperLib.CategoryTheory.instReflectivePartOrdToCat`
- `PaperLib.CategoryTheory.HomPreorder.isomorphismClassesToAntisymmetrization`, `PaperLib.CategoryTheory.HomPreorder.isomorphismClassesEquivAntisymmetrization`, `PaperLib.CategoryTheory.HomPreorder.thinSkeletonOrderIsoAntisymmetrization`, `PaperLib.CategoryTheory.HomPreorder.skeletonEquivalenceAntisymmetrization`, `PaperLib.CategoryTheory.HomPreorder.skeletonHomPreorderOrderIsoAntisymmetrization`
- `PaperLib.CategoryTheory.TwoCycleQuiver`, `PaperLib.CategoryTheory.TwoCycleQuiver.pathLenOne`, `PaperLib.CategoryTheory.TwoCycleQuiver.pathLenThree`

**Main results**

- `PaperLib.CategoryTheory.partOrdToCat_skeletal`, `PaperLib.CategoryTheory.partOrdToCat_essImage_iff_isThin_and_skeletal`, `PaperLib.CategoryTheory.isIso_toPartOrdAdj_unit_app_iff_isThin_and_skeletal`
- `PaperLib.CategoryTheory.HomPreorder.isomorphismClassesToAntisymmetrization_surjective`, `PaperLib.CategoryTheory.HomPreorder.isIsomorphic_iff_antisymmRel_of_isThin`, `PaperLib.CategoryTheory.HomPreorder.isomorphismClassesToAntisymmetrization_bijective`
- `PaperLib.CategoryTheory.TwoCycleQuiver.isEmpty_self_hom`, `PaperLib.CategoryTheory.TwoCycleQuiver.pathLenOne_ne_pathLenThree`, `PaperLib.CategoryTheory.TwoCycleQuiver.not_isThin_paths`, `PaperLib.CategoryTheory.TwoCycleQuiver.antisymmetrization_false_eq_true`, `PaperLib.CategoryTheory.TwoCycleQuiver.isEmpty_iso_false_true`, `PaperLib.CategoryTheory.TwoCycleQuiver.not_injective_isomorphismClassesToAntisymmetrization`
- `PaperLib.CategoryTheory.partOrdToCat_essImage_fin_two`, `PaperLib.CategoryTheory.preordToCat_essImage_and_not_partOrdToCat_essImage_codiscrete_bool`

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Arrow-Reachability Preorders, Preorder Reflections, and Thin Categories

`PaperLib.CategoryTheory.Adjunction.Preorder` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/Preorder.lean) · 55 public theorems · 14 definitions · 714 lines

Every preordered type `(P, ≤)` carries a canonical small thin category structure (`Preorder.smallCategory`) in which a morphism `x ⟶ y` exists if and only if `x ≤ y`, and functors between preorders correspond bijectively to monotone maps (`OrderHom.equivFunctor`). Conversely, any category `C` admits a universal reflection onto its arrow-reachability preorder `HomPreorder C`. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.HomPreorder`, `PaperLib.CategoryTheory.HomPreorder.equiv`, `PaperLib.CategoryTheory.HomPreorder.instPreorder`, `PaperLib.CategoryTheory.toHomPreorder`
- `PaperLib.CategoryTheory.HomPreorder.liftOrderHom`, `PaperLib.CategoryTheory.HomPreorder.orderHomEquivFunctor`, `PaperLib.CategoryTheory.HomPreorder.orderHomEquivalenceFunctor`, `PaperLib.CategoryTheory.Functor.mapHomPreorder`, `PaperLib.CategoryTheory.Cat.toPreord`, `PaperLib.CategoryTheory.Cat.toPreordAdj`, `PaperLib.CategoryTheory.instReflectivePreordToCat`, `PaperLib.CategoryTheory.HomPreorder.orderIsoSelf`
- `PaperLib.CategoryTheory.HomPreorder.opOrderIso`, `PaperLib.CategoryTheory.HomPreorder.prodOrderIso`, `PaperLib.CategoryTheory.HomPreorder.connectedComponentsEquiv`, `PaperLib.CategoryTheory.Cat.toPreordConnectedComponentsIso`

**Main results**

- `PaperLib.CategoryTheory.HomPreorder.le_iff`, `PaperLib.CategoryTheory.NatTrans.mapHomPreorder_le`
- `PaperLib.CategoryTheory.Equivalence.isThin_iff`, `PaperLib.CategoryTheory.toHomPreorder_faithful_iff_isThin`, `PaperLib.CategoryTheory.toHomPreorder_isEquivalence_iff_isThin`, `PaperLib.CategoryTheory.isIso_toPreordAdj_unit_app_iff_isThin`, `PaperLib.CategoryTheory.preordToCat_essImage_iff_isThin`, `PaperLib.CategoryTheory.isThin_tfae`
- `PaperLib.CategoryTheory.preordToCat_essImage_fin_two`, `PaperLib.CategoryTheory.not_isThin_walkingParallelPair`, `PaperLib.CategoryTheory.not_preordToCat_essImage_walkingParallelPair`

**Sources**: [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Relative Adjunctions, Absolute Left Lifting Diagrams, and LARI Adjunctions

`PaperLib.CategoryTheory.Adjunction.RelativeAdjunction` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/RelativeAdjunction.lean) · 25 public theorems · 20 definitions · 670 lines

This module develops Ulmer's theory of relative left adjunctions for cospans of functors, bicategorical absolute left lifting diagrams, and left-adjoint-right-inverse (LARI) adjunctions in arbitrary bicategories. All results are proved under standard Lean axioms.

**Main definitions**

- `CategoryTheory.RelativeAdjunction`, `CategoryTheory.RelativeAdjunction.unit`: transposing relative left adjunctions `L : C ⥤ B` of `F : B ⥤ A` relative to `G : C ⥤ A` and their relative unit `G ⟶ L ⋙ F`.
- `CategoryTheory.relativeUnitTranspose`, `CategoryTheory.IsRelativeUnit`: unit transposition map and the bijectivity predicate characterizing relative units.
- `CategoryTheory.RelativeAdjunction.ofIsRelativeUnit`, `CategoryTheory.relativeAdjunctionEquivUnit`: construction of a relative adjunction from a relative unit and the resulting equivalence.
- `CategoryTheory.RelativeAdjunction.commaFunctor`, `CategoryTheory.RelativeAdjunction.commaInverse`, `CategoryTheory.RelativeAdjunction.commaEquivalence`: induced equivalence of comma categories `Comma L (𝟭 B) ≌ Comma G F`.
- `CategoryTheory.RelativeAdjunction.leftAdjointUniqIso`: canonical isomorphism between any two `G`-relative left adjoints of `F`.
- `CategoryTheory.RelativeAdjunction.ofAdjunction`, `CategoryTheory.RelativeAdjunction.toAdjunction`: identification of `(𝟭 A)`-relative left adjunctions with ordinary adjunctions `L₀ ⊣ F₀`.
- `CategoryTheory.Bicategory.pasteLeftLifting`, `CategoryTheory.Bicategory.IsAbsoluteLeftLifting`, `CategoryTheory.Bicategory.IsAbsoluteLeftLifting.homEquiv`, `CategoryTheory.Bicategory.IsAbsoluteLeftLifting.baseEquiv`, `CategoryTheory.Bicategory.IsAbsoluteLeftLifting.uniqueIso`: bicategorical left-lifting pasting map, absolute left lifting diagrams, induced equivalences, and uniqueness up to canonical `2`-isomorphism.
- `CategoryTheory.Bicategory.Adjunction.IsLARI`, `CategoryTheory.Bicategory.HasLARIAdjoint`: internal adjunctions with invertible unit (LARI) and morphisms admitting a LARI adjoint.

**Main results**

- `CategoryTheory.RelativeAdjunction.homEquiv_apply_eq`, `CategoryTheory.RelativeAdjunction.isRelativeUnit_unit`, `CategoryTheory.RelativeAdjunction.unit_comp_leftAdjointUniqIso_hom`: factorization of transposition through the relative unit, unit characterization, and compatibility of canonical uniqueness isomorphisms with relative units.
- `CategoryTheory.Bicategory.IsAbsoluteLeftLifting.paste_uniqueIso_hom`, `CategoryTheory.Bicategory.IsAbsoluteLeftLifting.eq_uniqueIso_hom`: pasting and uniqueness identities for the canonical `2`-isomorphism between absolute left liftings.
- `CategoryTheory.Bicategory.Adjunction.isAbsoluteLeftLifting_unit`, `CategoryTheory.isAbsoluteLeftLifting_cat_iff_isRelativeUnit`: every internal adjunction gives an absolute left lifting diagram of the identity, and in `Cat` absolute left liftings coincide with Ulmer relative units.
- `CategoryTheory.Bicategory.Adjunction.isLARI_id`, `CategoryTheory.Bicategory.Adjunction.isLARI_comp`, `CategoryTheory.Bicategory.hasLARIAdjoint_id`, `CategoryTheory.Bicategory.HasLARIAdjoint.comp`: closure of LARI adjunctions and LARI-admitting morphisms under identity and composition.
- `CategoryTheory.exists_nontrivial_relativeAdjunction_without_leftAdjoint`: nontrivial witness showing that relative left adjunctions strictly generalize global left adjunctions.

**Literature-linked results**

- *theorem, exact match* — Ulmer relative adjunctions, relative unit universal property, comma-category equivalence, absolute left lifting diagrams, and LARI adjunctions in bicategories. (7 declarations; Ulmer 1968; Street 1972; Riehl & Verity 2022)
- *theorem, exact match* — Equivalence between absolute left liftings in Cat and Ulmer relative units, plus witness of a relative left adjoint without an ordinary left adjoint. (4 declarations; Ulmer 1968; Street 1972; Riehl & Verity 2022)

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Ulmer 1968](https://doi.org/10.1016/0021-8693(68)90036-7), *Properties of dense and relative adjoint functors*; [Street 1972](https://doi.org/10.1016/0022-4049(72)90019-9), *The formal theory of monads*


### Semi-Split Adjunctions, Retract Partners, Object Properties, and Discrete Pullbacks

`PaperLib.CategoryTheory.Adjunction.Retract` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/Retract.lean) · 44 public theorems · 7 definitions · 658 lines

Even when an adjunction `F ⊣ U : D ⥤ C` is neither an equivalence nor idempotent, one-sided splittings of its counit or unit control conservativity and retract generation: if every counit component `ε_Y : F(U(Y)) ⟶ Y` is a split epimorphism, then `U` is both faithful and conservative (reflects isomorphisms) while `F` exhibits every object of `D` as a retract of an image object `F(U(Y))`. Dually, if every unit component `η_X : X ⟶ U(F(X))` is a split monomorphism, then `F` is faithful and reflects isomorphisms while `U` admits `F` as a split partner. All results are proved under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.Functor.HasSplitPartner`: predicate expressing that a functor `F : C ⥤ D` admits a functor `G : D ⥤ C` realizing every object `V : D` as a retract of `F.obj (G.obj V)`.
- `PaperLib.CategoryTheory.ObjectProperty.Preserves`: functorial preservation predicate between object properties `P_C : ObjectProperty C` and `P_D : ObjectProperty D`.
- `PaperLib.CategoryTheory.Discrete.pullback`, `PaperLib.CategoryTheory.Discrete.postcompEquivalence`: contravariant precomposition pullbacks on discrete functor categories and postcomposition equivalences.
- `PaperLib.CategoryTheory.Adjunction.retractRightObj`, `PaperLib.CategoryTheory.Adjunction.retractLeftObj`: canonical image retracts of any adjunction coming from the right and left triangle identities.

**Main results**

- `PaperLib.CategoryTheory.Adjunction.faithful_right_of_isSplitEpi_counit`, `PaperLib.CategoryTheory.Adjunction.reflectsIsomorphisms_right_of_isSplitEpi_counit`, `PaperLib.CategoryTheory.Adjunction.hasSplitPartner_left_of_isSplitEpi_counit`, `PaperLib.CategoryTheory.Adjunction.faithful_left_of_isSplitMono_unit`, `PaperLib.CategoryTheory.Adjunction.reflectsIsomorphisms_left_of_isSplitMono_unit`, `PaperLib.CategoryTheory.Adjunction.hasSplitPartner_right_of_isSplitMono_unit`: faithfulness, isomorphism reflection, and split retract partner existence for semi-split counits and units.
- `PaperLib.CategoryTheory.Functor.hasSplitPartner_id`, `PaperLib.CategoryTheory.Equivalence.hasSplitPartner_functor`, `PaperLib.CategoryTheory.Equivalence.hasSplitPartner_inverse`, `PaperLib.CategoryTheory.hasSplitPartner_reflector`, `PaperLib.CategoryTheory.hasSplitPartner_coreflector`, `PaperLib.CategoryTheory.Functor.HasSplitPartner.comp`, `PaperLib.CategoryTheory.Functor.HasSplitPartner.of_iso`, `PaperLib.CategoryTheory.Functor.hasSplitPartner_iff_of_iso`, `PaperLib.CategoryTheory.Functor.HasSplitPartner.forall_of_isStableUnderRetracts`, `PaperLib.CategoryTheory.Functor.HasSplitPartner.eq_top_of_isStableUnderRetracts`, `PaperLib.CategoryTheory.Functor.not_hasSplitPartner_const_of_isEmpty_retract`, `PaperLib.CategoryTheory.Functor.not_hasSplitPartner_const_zero`: closure rules, retract-stable object-property generation, and constant-functor obstructions for `Functor.HasSplitPartner`.
- `PaperLib.CategoryTheory.ObjectProperty.preserves_iff_le_inverseImage`, `PaperLib.CategoryTheory.ObjectProperty.preserves_iff_map_le`, `PaperLib.CategoryTheory.ObjectProperty.preserves_id`, `PaperLib.CategoryTheory.ObjectProperty.Preserves.mono_left`, `PaperLib.CategoryTheory.ObjectProperty.Preserves.mono_right`, `PaperLib.CategoryTheory.ObjectProperty.Preserves.mono`, `PaperLib.CategoryTheory.ObjectProperty.Preserves.comp`, `PaperLib.CategoryTheory.ObjectProperty.Preserves.of_iso`, `PaperLib.CategoryTheory.ObjectProperty.preserves_iff_of_iso`, `PaperLib.CategoryTheory.ObjectProperty.Preserves.of_iso_comp`, `PaperLib.CategoryTheory.ObjectProperty.not_preserves_const`: order, composition, natural-isomorphism, and constant-functor calculus of `ObjectProperty.Preserves`.
- `PaperLib.CategoryTheory.Discrete.pullbackCompIso`, `PaperLib.CategoryTheory.Discrete.hasSplitPartner_pullback_of_leftInverse`, `PaperLib.CategoryTheory.Discrete.reflectsIsomorphisms_pullback_of_surjective`, `PaperLib.CategoryTheory.Discrete.surjective_of_reflectsIsomorphisms_pullback`, `PaperLib.CategoryTheory.Discrete.reflectsIsomorphisms_pullback_iff_surjective`, `PaperLib.CategoryTheory.Discrete.not_reflectsIsomorphisms_pullback_of_not_surjective`: composition coherence, left-invertible split partners, and exact surjective conservativity criterion for discrete pullbacks.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Universal and Couniversal Arrows, Comma Initiality, and Induced Adjunctions

`PaperLib.CategoryTheory.Adjunction.UniversalArrow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Adjunction/UniversalArrow.lean) · 117 public theorems · 41 definitions · 1,024 lines

This module develops Mac Lane's pointwise theory of universal arrows from `X : C` to `U : D ⥤ C` and dual couniversal arrows from `F : C ⥤ D` to `Y : D`, bridging them with `StructuredArrow.IsUniversal`, `CostructuredArrow.IsUniversal`, induced adjoints, monads, comonads, Eilenberg–Moore comparisons, five-way adjoint characterizations, and pointed-set examples.

**Main declarations**

- `CategoryTheory.UniversalArrow`, `CategoryTheory.CouniversalArrow`: universal and couniversal arrows with `@[ext]`, `toStructuredArrow` / `toCostructuredArrow`, `homEquiv`, mediating calculus, and `uniqueIso`.
- `CategoryTheory.StructuredArrow.nonempty_isUniversal_iff`, `CategoryTheory.StructuredArrow.IsUniversal.ofIso`, `CategoryTheory.StructuredArrow.isUniversal_iff_of_iso`, `CategoryTheory.UniversalArrow.equivStructuredArrowUniversal`, `CategoryTheory.UniversalArrow.nonempty_iff_hasInitial`, and dual `CostructuredArrow` / `CouniversalArrow` equivalences.
- `CategoryTheory.UniversalArrow.leftAdjoint`, `CategoryTheory.UniversalArrow.leftAdjointIso`, `CategoryTheory.UniversalArrow.adjunction`, `CategoryTheory.UniversalArrow.monad`, `CategoryTheory.UniversalArrow.comparison`, `CategoryTheory.Adjunction.universalArrow`, and dual `CategoryTheory.CouniversalArrow.rightAdjoint`, `CategoryTheory.CouniversalArrow.rightAdjointIso`, `CategoryTheory.CouniversalArrow.adjunction`, `CategoryTheory.CouniversalArrow.comonad`, `CategoryTheory.Adjunction.couniversalArrow`, with round-trip identities and five-way `List.TFAE` adjoint characterizations (`isRightAdjoint_tfae`, `isLeftAdjoint_tfae`).
- `Pointed.freeUniversalArrow`, `Pointed.constBasepointStructuredArrow`, `Pointed.forgetCouniversalArrow`, `Pointed.constBasepointCostructuredArrow`: free pointed-set universal arrows over `Type u`, strict recovery of `typeToPointed`, non-identity mediating lift on `ℕ`, non-universality of constant-basepoint structured arrows on nonempty types and `ℕ`, and dual couniversal and non-universal constant-basepoint costructured arrows on nontrivial pointed sets and `Option ℕ`.

**Literature-linked results**

- *theorem, exact match* — Universal and couniversal arrows and their correspondence with initial/terminal objects in structured/costructured arrow categories. (4 declarations; Mac Lane 1998; Riehl 2017; Eilenberg & Moore 1965)
- *theorem, exact match* — Comma-category universal characterizations and concrete pointed-set universal arrow existence/non-existence witnesses. (4 declarations; Mac Lane 1998; Riehl 2017)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Eilenberg & Moore 1965](https://doi.org/10.1215/ijm/1256068141), *Adjoint functors and triples*


