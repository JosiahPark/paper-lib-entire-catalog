# Accessible

Area `PaperLib.CategoryTheory.Accessible` of DeepMind's PaperLib: 13 modules, 593 public theorems, 238 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AdamekRosickyFiltered/PresentableOrthogonalityReflection` | 29 | Kappa-Presentability Extensions, Orthogonality Classes, and Small-Object Reflection |
| `AdamekRosickyOrthogonal/OrthogonalSmallInjectivity` | 59 | `κ`-Accessible Categories, Rank-Raising, Small Orthogonality & Injectivity |
| `BinaryRelation` | 137 | The Category of Heterogeneous Binary Relations |
| `CompactObjects/FilteredColimitPresentable` | 38 | Compact Objects and Filtered Colimit Presentations |
| `GabrielUlmerOrthogonal/GabrielUlmerDuality` | 37 | Gabriel–Ulmer Duality, Orthogonality Reflection, and Accessible Adjoints |
| `LinearFunctorComoduleInterop/AdjunctionComoduleBridge` | 84 | Left-Linear Adjunctions and Hopf Comodule Action Bridge |
| `MonoidalModColimitInterop/BimoduleStrengthColimits` | 52 | Internal Bimodules, Lax Monoidal Module Strengths, Colimits, and Delooping |
| `Multipresentable/Diagonal` | 49 | Diagonally Universal Morphisms, Relatively Full and Faithful Functors, and Orthogonality Lemmas |
| `PointLikeConvolutionSilo/PontryaginPointConvolution` | 43 | Bondal–Orlov Point-Like Objects and Pontryagin Integral-Transform Convolution Unification |
| `Pro/Basic` | 12 | Stage Morphisms, Cone Equivalences, and Functoriality for Pro-Categories |
| `Pro/Expansion` | 21 | Mardešić–Segal Expansions, Dense Functors, and the Abstract Shape Category |
| `Pro/Inclusion` | 15 | The Covariant Presheaf Inclusion and Universal Hom Formulas for Pro-Categories |
| `Pro/Movable` | 17 | Movable and Uniformly Movable Inverse Systems in Pro-Categories |

### Kappa-Presentability Extensions, Orthogonality Classes, and Small-Object Reflection

`PaperLib.CategoryTheory.Accessible.AdamekRosickyFiltered.PresentableOrthogonalityReflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/AdamekRosickyFiltered/PresentableOrthogonalityReflection.lean) · 29 public theorems · 15 definitions · 839 lines

We develop the Adámek–Rosický theory of `κ`-presentable objects and orthogonality reflection on top of Mathlib's `IsCardinalPresentable` and `IsFinitelyPresentable`:

1. Regular-cardinal monotonicity (`CategoryTheory.isCardinalPresentable_mono`, `CategoryTheory.isCardinalPresentable_of_isFinitelyPresentable`), `κ`-presentability of pushouts (`CategoryTheory.isCardinalPresentable_pushout`), closure under idempotent splittings (`CategoryTheory.isCardinalPresentable_of_idempotent_splitting`, `CategoryTheory.isFinitelyPresentable_of_idempotent_splitting`), and reflection of `κ`-presentability by fully faithful `κ`-accessible functors (`CategoryTheory.isCardinalPresentable_of_fullyFaithful_isCardinalAccessible`).
2. Orthogonality (`CategoryTheory.IsOrthogonalTo`, `CategoryTheory.IsOrthogonalToFamily`, `CategoryTheory.orthogonalClass`), closure under isomorphisms, retracts, and arbitrary limits, and the codiagonal characterization (`CategoryTheory.codiagHom`, `CategoryTheory.isOrthogonalTo_iff_exists_and_codiag`).
3. The countable Adámek–Rosický transfinite pushout chain reflection onto orthogonality classes defined by morphisms between finitely presentable objects (`CategoryTheory.orthogReflector`, `CategoryTheory.orthogReflectorAdj`, `CategoryTheory.smallObject_finiteOrthogonality_reflection`).
4. Concrete examples in `Type`.

**Public declarations** (extracted from source; the module docstring lists none)

`isCardinalPresentable_mono`, `isCardinalPresentable_of_isFinitelyPresentable`, `isCardinalPresentable_of_isColimit_pushout`, `isCardinalPresentable_pushout`, `isCardinalPresentable_of_idempotent_splitting`, `isFinitelyPresentable_of_idempotent_splitting`, `isCardinalPresentable_of_fullyFaithful_isCardinalAccessible`, `IsOrthogonalTo`, `isOrthogonalTo_def`, `isOrthogonalTo_iff`, `isOrthogonalTo_iff_inj_surj`, `IsOrthogonalToFamily`, `isOrthogonalToFamily_def`, `isOrthogonalToFamily_iff`, `orthogonalClass`, `orthogonalClass_iff`, `isOrthogonalTo_iff_of_iso`, `isOrthogonalTo_of_retract`, `isOrthogonalTo_of_isLimit`, `isOrthogonalTo_product`, `isOrthogonalTo_equalizer`, `orthogonalClass_closed_iso_retract_limits`, `codiagHom`, `pushout_inl_codiagHom`, `pushout_inr_codiagHom`, `isOrthogonalTo_iff_exists_and_codiag`, `isOrthogonalTo_codiagHom`, `orthogReflectObj`, `orthogReflectUnit`, `isOrthogonalTo_orthogReflectUnit`, `orthogReflectObj_mem_orthogonalClass`, `orthogReflector`, `orthogReflectorAdj`, `smallObject_finiteOrthogonality_reflection`, `isOrthogonalTo_boolToPUnit_iff_subsingleton`, `witness_smallObject_reflection_type`, `witness_idempotentSplitting_bool`

**Literature-linked results**

- *theorem, exact match* — Orthogonality predicate, orthogonality class, and small-object transfinite pushout reflector adjunction. (6 declarations; Adámek & Rosický 1994; Gabriel & Ulmer 1971)
- *theorem, exact match* — Closure of kappa-presentable objects under pushouts and retracts, limit closure of orthogonality classes, and the Adamek-Rosicky orthogonality reflection theorem. (6 declarations; Adámek & Rosický 1994; Gabriel & Ulmer 1971)

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*


### `κ`-Accessible Categories, Rank-Raising, Small Orthogonality & Injectivity

`PaperLib.CategoryTheory.Accessible.AdamekRosickyOrthogonal.OrthogonalSmallInjectivity` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/AdamekRosickyOrthogonal/OrthogonalSmallInjectivity.lean) · 59 public theorems · 18 definitions · 1,201 lines

This module develops Adámek–Rosický theory for `κ`-directed colimits, `κ`-presentable objects, rank-raising (`κ ◁ λ`), small-orthogonality-class reflections (`M.isLocal`), and small injectivity classes (`M^{inj}`) with their transfinite weak reflections under standard Lean axioms.

**Main declarations**

- `IsCardinalDirectedPoset`, `isCardinalPresentable_iff_preservesCardinalDirectedColimits`, `kappaPresentable_finiteColimit_retract_closed`: characterization of `κ`-presentable objects via `κ`-directed posets and closure under retracts, `κ`-small/finite/countable colimits, and left adjoints with `κ`-accessible right adjoints.
- `exists_sharplyLT`, `exists_cardinalPresentable_of_isSmall`: rank-raising (`κ ◁ λ`) and common presentability ranks for small morphism classes in locally presentable categories.
- `isLocal_iff_forall_isOrthogonalTo`, `isLocal_ofHoms_eq_orthogonalClass`, `orthogonalReflector`, `toOrthogonalReflector`, `smallOrthogonalityClass_isReflectiveSubcat`: bridges between Mathlib's `M.isLocal` and `CategoryTheory.IsOrthogonalTo` / `CategoryTheory.orthogonalClass`, plus fixed-`κ` and rank-raised reflective localization onto `M.isLocal`.
- `IsInjectiveAgainst`, `isLocal_single_iff_isInjectiveAgainst`, `weakInjSuccStruct`, `weakInjectiveObj`, `exists_weakInjectiveObj_of_isCardinalLocallyPresentable`, `smallInjectivityClass_separation_witness`: small injectivity classes, codiagonal reduction, transfinite pushout weak reflections, and sharp `Type u` separation witnesses.

**Literature-linked results**

- *theorem, exact match* — Kappa-directed posets, orthogonal reflector, and transfinite weak-injective envelope construction. (4 declarations; Adámek & Rosický 1994; Makkai & Paré 1989; Bagaria, Casacuberta, Mathias & Rosický 2015)
- *theorem, exact match* — Characterization of kappa-presentability via kappa-directed colimits, weak reflectivity of small injectivity classes, and non-reflectivity separation witness. (6 declarations; Adámek & Rosický 1994; Bagaria, Casacuberta, Mathias & Rosický 2015)

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Bagaria, Casacuberta, Mathias & Rosický 2015](https://doi.org/10.4171/jems/511), *Definable orthogonality classes in accessible categories are small*


### The Category of Heterogeneous Binary Relations

`PaperLib.CategoryTheory.Accessible.BinaryRelation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/BinaryRelation.lean) · 137 public theorems · 59 definitions · 1,181 lines

We develop `PaperLib.CategoryTheory.BinaryRel.{u}` of pairs `(fst, snd)` in `Type u` equipped with `rel : SetRel fst snd` (distinct from homogeneous `CategoryTheory.BinRelCat` and morphism-relation `CategoryTheory.RelCat`), establishing adjunctions with `Type u`, algebraic constructions, completeness, cocompleteness, local finite presentability under standard Lean axioms, and separation witnesses.

**Main definitions**

- `PaperLib.CategoryTheory.BinaryRel`, `PaperLib.CategoryTheory.BinaryRel.Hom`, `PaperLib.CategoryTheory.BinaryRel.instCategory`, `PaperLib.CategoryTheory.BinaryRel.isoMk`: category of heterogeneous binary relations and relation-preserving pairs of maps.
- `PaperLib.CategoryTheory.BinaryRel.pi₁`, `PaperLib.CategoryTheory.BinaryRel.pi₂`, `PaperLib.CategoryTheory.BinaryRel.left₁`, `PaperLib.CategoryTheory.BinaryRel.right₁`, `PaperLib.CategoryTheory.BinaryRel.left₂`, `PaperLib.CategoryTheory.BinaryRel.right₂`, `PaperLib.CategoryTheory.BinaryRel.left₁AdjPi₁`, `PaperLib.CategoryTheory.BinaryRel.pi₁AdjRight₁`, `PaperLib.CategoryTheory.BinaryRel.left₂AdjPi₂`, `PaperLib.CategoryTheory.BinaryRel.pi₂AdjRight₂`: carrier projections and their discrete and codiscrete adjoints.
- `PaperLib.CategoryTheory.BinaryRel.eqRel`, `PaperLib.CategoryTheory.BinaryRel.eqFunctor`, `PaperLib.CategoryTheory.BinaryRel.relFunctor`, `PaperLib.CategoryTheory.BinaryRel.eqAdjunction`, `PaperLib.CategoryTheory.BinaryRel.graphRel`, `PaperLib.CategoryTheory.BinaryRel.graphFunctor`: equality and graph embeddings from `Type u` and `Arrow (Type u)`.
- `PaperLib.CategoryTheory.BinaryRel.initial`, `PaperLib.CategoryTheory.BinaryRel.terminal`, `PaperLib.CategoryTheory.BinaryRel.sum`, `PaperLib.CategoryTheory.BinaryRel.prod`, `PaperLib.CategoryTheory.BinaryRel.exp`, `PaperLib.CategoryTheory.BinaryRel.prodExpHomEquiv`: extremal objects, coproducts, products, and cartesian closed exponential structure.
- `PaperLib.CategoryTheory.BinaryRel.colimitCocone`, `PaperLib.CategoryTheory.BinaryRel.limitCone`, `PaperLib.CategoryTheory.BinaryRel.ptL`, `PaperLib.CategoryTheory.BinaryRel.ptR`, `PaperLib.CategoryTheory.BinaryRel.edge`, `PaperLib.CategoryTheory.BinaryRel.generatorProp`: explicit colimits, explicit limits, and the three-object strong generator `{ptL, ptR, edge}`.

**Main results**

- `PaperLib.CategoryTheory.BinaryRel.isIso_iff_bijective`, `PaperLib.CategoryTheory.BinaryRel.mono_iff_injective`, `PaperLib.CategoryTheory.BinaryRel.epi_iff_surjective`: characterizations of isomorphisms, monomorphisms, and epimorphisms.
- `PaperLib.CategoryTheory.BinaryRel.instFullEqFunctor`, `PaperLib.CategoryTheory.BinaryRel.instFaithfulEqFunctor`, `PaperLib.CategoryTheory.BinaryRel.instFullGraphFunctor`, `PaperLib.CategoryTheory.BinaryRel.instFaithfulGraphFunctor`: full faithfulness of the equality and graph embeddings.
- `PaperLib.CategoryTheory.BinaryRel.instHasColimitsOfSize`, `PaperLib.CategoryTheory.BinaryRel.instHasLimitsOfSize`, `PaperLib.CategoryTheory.BinaryRel.rel_of_isColimit`, `PaperLib.CategoryTheory.BinaryRel.rel_of_isLimit`: completeness, cocompleteness, and explicit relation characterizations for colimits and limits.
- `PaperLib.CategoryTheory.BinaryRel.isFinitelyPresentable_iff`, `PaperLib.CategoryTheory.BinaryRel.isStrongGenerator_generatorProp`, `PaperLib.CategoryTheory.BinaryRel.instIsLocallyFinitelyPresentable`: finite presentability of objects with finite carriers and local finite presentability of `BinaryRel.{u}`.
- `PaperLib.CategoryTheory.BinaryRel.instNontrivial`, `PaperLib.CategoryTheory.BinaryRel.not_isFinitelyPresentable_eqRel_nat`, `PaperLib.CategoryTheory.BinaryRel.exists_isFinitelyPresentable_and_not`: nontriviality and separation witnesses.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Compact Objects and Filtered Colimit Presentations

`PaperLib.CategoryTheory.Accessible.CompactObjects.FilteredColimitPresentable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/CompactObjects/FilteredColimitPresentable.lean) · 38 public theorems · 6 definitions · 631 lines

This module develops the theory of finitely presentable (compact) objects (`IsFinitelyPresentable` from `Mathlib.CategoryTheory.Presentable.Finite`) in arbitrary categories and their canonical filtered colimit presentations over comma categories, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. **Factorization Criterion and Hom--Colimit Bijection**: Characterization of `IsFinitelyPresentable.{w} X` via factorization and local equalization over `w`-small filtered cocones (`PaperLib.CategoryTheory.Accessible.isFinitelyPresentable_iff_factorization`) and the canonical hom--colimit bijection (`PaperLib.CategoryTheory.Accessible.homColimitEquiv`).
2. **Closure Under Split Epimorphisms and Finite Colimits**: Stability of finitely presentable objects under isomorphism equivalences, split epimorphisms, arbitrary finite colimits (`PaperLib.CategoryTheory.Accessible.finitelyPresentable_closed_finiteColimits`), and concrete finite colimit shapes (initial objects, binary and finite coproducts, coequalizers, and pushouts).
3. **Adjunctions and Reflection**: Preservation by left adjoints whose right adjoint preserves `w`-small filtered colimits, and reflection by fully faithful functors preserving `w`-small filtered colimits.
4. **Canonical Comma-Category Filtered Presentations**: Definition of `PaperLib.CategoryTheory.Accessible.canonicalCommaDiagram` and `PaperLib.CategoryTheory.Accessible.canonicalCommaCocone` over `CostructuredArrow ι Y`, equivalence between density of `ι` and colimiting canonical cocones, filteredness of `CostructuredArrow P.ι Y` for finite-colimit-closed subcategories `P`, and recognition criteria for finitely accessible and locally finitely presentable categories.
5. **Concrete Type-Theoretic Characterizations**: Equivalence between `IsFinitelyPresentable.{u} X` and `Finite X` in `Type u`, concrete positive and negative results (`PUnit`, `ULift Bool`, `ULift (Fin n)`, `ULift ℕ`), and the canonical filtered colimit presentation in `Type u`.

**Main definitions**

- `PaperLib.CategoryTheory.Accessible.homColimitEquiv`: canonical bijection between `X ⟶ c.pt` and `colimit (D ⋙ coyoneda.obj (op X))` when `X` is finitely presentable and `c` is a filtered colimit cocone.
- `PaperLib.CategoryTheory.Accessible.canonicalCommaDiagram`: diagram `CostructuredArrow ι Y ⥤ C` sending `(X, f : ι.obj X ⟶ Y)` to `ι.obj X`.
- `PaperLib.CategoryTheory.Accessible.canonicalCommaCocone`: canonical cocone over `canonicalCommaDiagram ι Y` with vertex `Y` and leg `f.hom` at `f`.
- `PaperLib.CategoryTheory.Accessible.isColimitCanonicalCommaCoconeOfIsDense`: colimit witness for `canonicalCommaCocone ι Y` when `ι` is dense.
- `PaperLib.CategoryTheory.Accessible.canonicalCommaCoconeIsColimitOfIsFinitelyAccessible`: colimit witness for `canonicalCommaCocone` over finitely presentable objects in a finitely accessible category.
- `PaperLib.CategoryTheory.Accessible.isColimitCanonicalCommaCoconeType`: canonical colimit presentation of any `X : Type u` by finite types mapping into `X`.

**Main results**

- `PaperLib.CategoryTheory.Accessible.isFinitelyPresentable_iff_factorization`: factorization and local-equalization characterization of `IsFinitelyPresentable.{w}`.
- `PaperLib.CategoryTheory.Accessible.finitelyPresentable_iff_of_iso`, `PaperLib.CategoryTheory.Accessible.finitelyPresentable_of_splitEpi`, `PaperLib.CategoryTheory.Accessible.finitelyPresentable_closed_finiteColimits`, `PaperLib.CategoryTheory.Accessible.instIsClosedUnderFiniteColimitsIsFinitelyPresentable`: invariance under isomorphism, split epimorphisms, and finite colimits.
- `PaperLib.CategoryTheory.Accessible.finitelyPresentable_leftAdjoint_obj`, `PaperLib.CategoryTheory.Accessible.finitelyPresentable_of_isLeftAdjoint`, `PaperLib.CategoryTheory.Accessible.finitelyPresentable_of_fullyFaithful_preservesFiltered`: preservation by left adjoints and reflection by fully faithful filtered-colimit-preserving functors.
- `PaperLib.CategoryTheory.Accessible.isDense_iff_nonempty_isColimit_canonicalCommaCocone`, `PaperLib.CategoryTheory.Accessible.isFiltered_costructuredArrow_of_closed_finiteColimits`, `PaperLib.CategoryTheory.Accessible.canonical_filtered_presentation_of_dense_finitelyPresentable`, `PaperLib.CategoryTheory.Accessible.isFinitelyAccessibleCategory_of_dense_finitelyPresentable`, `PaperLib.CategoryTheory.Accessible.isLocallyFinitelyPresentable_of_dense_finitelyPresentable`: comma-category filtered presentations and recognition of finitely accessible and locally finitely presentable categories.
- `PaperLib.CategoryTheory.Accessible.isFinitelyPresentable_type_iff_finite`: characterization of finitely presentable objects in `Type u` as finite types.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Gabriel–Ulmer Duality, Orthogonality Reflection, and Accessible Adjoints

`PaperLib.CategoryTheory.Accessible.GabrielUlmerOrthogonal.GabrielUlmerDuality` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/GabrielUlmerOrthogonal/GabrielUlmerDuality.lean) · 37 public theorems · 22 definitions · 1,442 lines

Foundations of Gabriel–Ulmer duality and Adámek–Rosický orthogonality theory under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`):

1. `PaperLib.CategoryTheory.Accessible.LexFunctor`, `PaperLib.CategoryTheory.Accessible.LexPresheaf`, closure under `{w, w}`-limits and filtered colimits, and `PaperLib.CategoryTheory.Accessible.lexShrinkYoneda : D ⥤ LexPresheaf.{w} D`.
2. Codiagonal augmentation `PaperLib.CategoryTheory.Accessible.withCodiagonals`, lifting characterization, smallness/presentability, and Adámek–Rosický reflection `PaperLib.CategoryTheory.Accessible.smallOrthogonalityClass_reflective`.
3. Gabriel–Ulmer duality `PaperLib.CategoryTheory.Accessible.gabrielUlmer_lexPresheaf_locallyFPEquiv`, `PaperLib.CategoryTheory.Accessible.gabrielUlmerLexEquiv`, and identification of compact objects in `LexPresheaf.{w} D`.
4. Accessible Adjoint Functor Theorem `PaperLib.CategoryTheory.Accessible.accessibleFunctor_adjointFunctorTheorem`.

**Main definitions**

- `PaperLib.CategoryTheory.Accessible.LexFunctor`: full subcategory of finite-limit-preserving functors `K ⥤ Type w`.
- `PaperLib.CategoryTheory.Accessible.LexPresheaf`: full subcategory of finite-limit-preserving presheaves `Dᵒᵖ ⥤ Type w`.
- `PaperLib.CategoryTheory.Accessible.lexShrinkYoneda`: restricted shrunk Yoneda embedding `D ⥤ LexPresheaf.{w} D`.
- `PaperLib.CategoryTheory.Accessible.orthogonalClass`, `PaperLib.CategoryTheory.Accessible.withCodiagonals`: orthogonality class of `W` and its codiagonal augmentation.
- `PaperLib.CategoryTheory.Accessible.gabrielUlmerLexEquiv`: Gabriel–Ulmer equivalence `A ≌ LexPresheaf.{w} (PresentableSmallModel A ℵ₀)` for any locally finitely presentable `A`.

**Main results**

- `PaperLib.CategoryTheory.Accessible.smallOrthogonalityClass_reflective`: Adámek–Rosický reflection theorem for small orthogonality classes between `μ`-presentable objects.
- `PaperLib.CategoryTheory.Accessible.gabrielUlmer_lexPresheaf_locallyFPEquiv`: Gabriel–Ulmer duality relating locally finitely presentable categories and `LexPresheaf.{w} D`.
- `PaperLib.CategoryTheory.Accessible.accessibleFunctor_adjointFunctorTheorem`: accessible left and right adjoint functor theorems for locally presentable categories.

**Literature-linked results**

- *theorem, exact match* — Left-exact functors and presheaves and the Gabriel-Ulmer equivalence between a locally finitely presentable category and Lex(C_fp^op, Set). (4 declarations; Gabriel & Ulmer 1971; Adámek & Rosický 1994; Lack & Power 2009)
- *theorem, exact match* — Gabriel-Ulmer duality equivalence and the Adamek-Rosicky accessible adjoint functor theorems. (6 declarations; Gabriel & Ulmer 1971; Adámek & Rosický 1994)

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Lack & Power 2009](https://doi.org/10.1017/s0956796809007254), *Gabriel–Ulmer duality and Lawvere theories enriched over a general base*


### Left-Linear Adjunctions and Hopf Comodule Action Bridge

`PaperLib.CategoryTheory.Accessible.LinearFunctorComoduleInterop.AdjunctionComoduleBridge` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/LinearFunctorComoduleInterop/AdjunctionComoduleBridge.lean) · 84 public theorems · 17 definitions · 1,292 lines

This module establishes the interoperability bridge between left-linear functors, doctrinal adjunctions, and internal right comodule categories over a comonoid object in a monoidal category, proved entirely under standard Lean axioms:

1. **Left-linear natural transformations and `ofLaxLeftLinear` API**: characterizations `isLeftLinear_iff` and `isLeftLinear_iff_δₗ`, commutation formulas for vertical/horizontal composition and whiskering (`isLeftLinear_comp_whisker_simp`), and lineator recovery for `Functor.LeftLinear.ofLaxLeftLinear`.
2. **Projection morphism and doctrinal uniqueness**: for `adj : F ⊣ G` with `[Functor.OplaxLeftLinear F C]`, `projectionMorph adj C c d'` equals `(adj.rightAdjointLaxLeftLinear C).μₗ c d'`, satisfies mate and unit/counit factorizations, naturality, associativity, unitality, adjunction-composition compatibility, doctrinal uniqueness via counit or unit linearity, and strong-linearity promotion (`rightAdjointLeftLinearOfIsoProjection`, `rightAdjointLaxLinear_projectionMorph`).
3. **Left `V`-action on `RightComod V H` and cofree adjunction transport**: left tensoring `leftTensorComodObj` equips `RightComod V H` with `rightComodMonoidalLeftAction`, making `RightComod.forget H` strictly left-linear (`rightComodForgetLeftLinear`). The forgetful-cofree adjunction `rightComodForgetCofreeAdj H : RightComod.forget H ⊣ cofreeRightComod H` induces projection morphisms with underlying maps `(α_ X Y H).inv`, yielding strong left-linearity `cofreeRightComodLeftLinear`, unit/counit linearity, and regular-comodule specialization (`rightComodObj_regular_actionLinear`).
4. **Isomorphism transport and cotensor-action natural isomorphism**: corestriction `RightComod.comap` is strictly left-linear (`comapLeftLinear`) and induces `comapEquiv` for comonoid isomorphisms. Transport along `RightComodObj.ofIso e₁ e₂` gives a left-`V`-linear natural isomorphism `cotensorActionOfIso e₁ e₂` packaged with its underlying `V`-endofunctor and regular-comodule comparisons in `rightComodObj_cotensorAction_iso`.
5. **Concrete non-degenerate witnesses**: diagonal comonoid `boolComonObj` on `Bool : Type 0`, involution automorphism `boolNotIso`, projection witness `cofreeRightComod_bool_projection_witness`, and cotensor transport witness `rightComodObj_bool_not_cotensor_witness`.

**Main declarations**

- All public declarations live in `namespace CategoryTheory.MonoidalActionEnrichedInterop`:
- `isLeftLinear_iff`, `isLeftLinear_iff_δₗ`, `isLeftLinear_comp_whisker_simp`, `ofLaxLeftLinear_μₗ_eq`, `ofLaxLeftLinear_δₗ_eq`, `ofLaxLeftLinear_μₗIso_hom`, `ofLaxLeftLinear_μₗIso_inv`, `isLeftLinear_ofLaxLeftLinear_iff`.
- `projectionMorph`, `projectionMorph_mate`, `rightAdjointLaxLeftLinear_eq_iff_isLeftLinear_counit`, `rightAdjointLaxLeftLinear_eq_iff_isLeftLinear_unit`, `rightAdjointLaxLeftLinear_comp`, `rightAdjointLeftLinearOfIsoProjection`, `rightAdjointLaxLinear_projectionMorph`.
- `leftTensorComodObj`, `rightComodMonoidalLeftAction`, `rightComodForgetLeftLinear`, `cofreeRightComod`, `rightComodForgetCofreeAdj`, `cofreeRightComodLeftLinear`, `tensorComodObjFunctor`, `tensorComodObjFunctorLeftLinear`, `rightComodObj_regular_actionLinear`.
- `comapLeftLinear`, `comapEquiv`, `cotensorActionOfIso`, `rightComodObj_cotensorAction_iso`.
- `boolComonObj`, `boolNotIso`, `cofreeRightComod_bool_projection_witness`, `rightComodObj_bool_not_cotensor_witness`.

**Literature-linked results**

- *theorem, exact match* — Projection formula morphism, doctrinal left-linearity of right adjoints, monoidal left action on right comodules, and cofree right comodule adjunction. (5 declarations; Kelly 1982; Mac Lane 1998)
- *theorem, exact match* — Equivariant left-linearity characterizations and naturality of cotensor and cofree comodule actions. (3 declarations; Kelly 1982; Mac Lane 1998)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kelly 1982](https://openalex.org/W1507692549), *Basic Concepts of Enriched Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Internal Bimodules, Lax Monoidal Module Strengths, Colimits, and Delooping

`PaperLib.CategoryTheory.Accessible.MonoidalModColimitInterop.BimoduleStrengthColimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/MonoidalModColimitInterop/BimoduleStrengthColimits.lean) · 52 public theorems · 31 definitions · 1,326 lines

This module develops interoperability bridges between internal left modules (`Mod C A`), internal bimodules (`Bimod A B`), lax monoidal endofunctor modules (`Functor.LaxMonoidalModule`), colimit creation and preservation (including filtered and sifted colimits), presentability of free and tensored modules, and the bicategorical delooping of `Bimod R R`. All proofs use only standard Lean axioms.

**Main definitions and results**

- **Braided bimodule tensoring and compatibility with `Mod.toBimod`**:
- `bimodTensorLeft`: right tensoring `K ↦ P ⊗ K` on `Bimod A B` in a braided monoidal category, equipped with the braided right action.
- `modToBimod_tensorLeft_compat`: canonical natural isomorphism `Mod.tensorLeft M ⋙ Mod.toBimod ≅ bimodTensorLeft (Mod.toBimod.obj M)`.
- `bimodTensorLeftToLeftModIso`: canonical natural isomorphism `bimodTensorLeft P ⋙ Bimod.toLeftMod A B ≅ Mod.tensorLeft ((Bimod.toLeftMod A B).obj P)`.
- `modToBimod_reflectsIsomorphisms` and `modToBimod_isIso_of_map`: isomorphism reflection along `Mod.toBimod` via `Mod.fullyFaithfulToBimod`.
- **Colimit creation and preservation across `Mod` and `Bimod`**:
- `bimodIsColimitOfForget`: a cocone in `Bimod A B` is colimiting when its underlying cocone in `C` is colimiting and preserved by `tensorLeft A.X` and `tensorRight B.X`.
- `bimodCreatesColimitsOfShapeForget`: explicit `CreatesColimitsOfShape J (Bimod.forget A)` structure, with induced existence, preservation, and reflection of `J`-colimits.
- `bimodToLeftMod_preserves_colimits`, `bimodToLeftMod_preservesFilteredColimits`, `bimodToLeftMod_preservesSiftedColimits`: preservation of colimits (and filtered/sifted specializations) by `Bimod.toLeftMod A B`.
- `modToBimod_preservesColimitsOfShape`: preservation of colimits by `Mod.toBimod`.
- **Tensorial strengths and `LaxMonoidalModule` bridges**:
- `tensorLeftMod_laxMonoidalModule`: braided left strength on `Mod.tensorLeft M ⋙ Mod.forget A` built via `Functor.LaxMonoidalModule.ofLeftStrength`.
- `tensorLeftRegularLaxMonoidal` and `tensorLeftModLaxMonoidalModuleOverRegular`: the lax monoidal structure on `Mod.tensorLeft (Mod.regular A) ⋙ Mod.forget A` and the left module action on `Mod.tensorLeft M ⋙ Mod.forget A` over it.
- `LaxMonoidalModuleIso` and `ofLeftStrength_comp_assoc_iso`: isomorphisms of lax monoidal endofunctor modules and associativity of iterated `compStrength` compositions.
- **Filtered colimits and presentability in `Mod C A`**:
- `tensorLeftRegularIsoFreeMod` and `tensorLeftRegularAdjunction`: comparison with `TauCeti.freeMod` and `TauCeti.freeModAdjunction`.
- `modCategory_hasFilteredColimitsOfSize` and `modForget_preservesFilteredColimitsOfSize`.
- `modCategory_cardinalFiltered_presentable`, `modCategory_filteredColimit_presentable`, `modTensorLeft_isCardinalPresentable_of_ihom`, and `modTensorLeft_isFinitelyPresentable_of_ihom`.
- **Bimodule bicategory delooping**:
- `bimoduleBicategory_delooping_monoidal`: monoidal equivalence `EndMonoidal (MonoidalSingleObj.star (Bimod R R)) ≌ Bimod R R`.
- `bimoduleDeloopingPseudofunctor`: strict embedding pseudofunctor `MonoidalSingleObj (Bimod R R) ⥤ᵖ Mon C` into `Bimod.monBicategory`.
- **Concrete non-vacuity witnesses in `Type u`**:
- Instantiations over the two-element commutative monoid `(ULift.{u} Bool, true, &&)` in `Type u`, witnessing every major bridge in the module.

**Literature-linked results**

- *theorem, exact match* — Braided bimodule tensoring, colimit creation by the forgetful functor on internal bimodules, and bicategorical delooping pseudofunctor. (4 declarations; Bénabou 1967; Mac Lane 1998; Adámek & Rosický 1994)
- *theorem, exact match* — Coherence equations for the bimodule monoidal delooping and filtered-colimit presentability witness. (4 declarations; Bénabou 1967; Mac Lane 1998)

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Bénabou 1967](https://doi.org/10.1007/bfb0074299), *Introduction to bicategories*


### Diagonally Universal Morphisms, Relatively Full and Faithful Functors, and Orthogonality Lemmas

`PaperLib.CategoryTheory.Accessible.Multipresentable.Diagonal` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/Multipresentable/Diagonal.lean) · 49 public theorems · 5 definitions · 884 lines

This module develops the theory of diagonally universal morphisms with respect to an arbitrary functor `U : C ⥤ D` (`PaperLib.CategoryTheory.MorphismProperty.isDiagonallyUniversal`), the notion of relatively full and faithful functors (`PaperLib.CategoryTheory.Functor.IsRelativelyFullFaithful`), and general categorical lemmas for unique diagonal lifting and orthogonal factorization classes.

**Main declarations (in `namespace PaperLib.CategoryTheory`)**

- `Functor.arrowRange`, `Functor.arrowRange_def`, `Functor.mem_arrowRange_iff`, `Functor.map_mem_arrowRange`: the strict arrow range `(⊤ : MorphismProperty C).strictMap U` of a functor `U : C ⥤ D`.
- `MorphismProperty.isDiagonallyUniversal`, `MorphismProperty.isDiagonallyUniversal_def`, `MorphismProperty.mem_isDiagonallyUniversal_iff`, `MorphismProperty.isDiagonallyUniversal_eq_ullp`: the class of morphisms in `D` left orthogonal to every morphism `U.map u`, identified with `(Functor.arrowRange U).ullp`.
- `MorphismProperty.ullp_isStableUnderColimitsOfShape`, `MorphismProperty.urlp_isStableUnderLimitsOfShape`, `MorphismProperty.isClosedUnderColimitsOfShape_ullp_arrowObj`, `MorphismProperty.isClosedUnderLimitsOfShape_urlp_arrowObj`, `MorphismProperty.IsOrthogonalFactorization.isStableUnderColimitsOfShape_left`, `MorphismProperty.IsOrthogonalFactorization.isStableUnderLimitsOfShape_right`: closure of unique left lifting classes under colimits of arbitrary shape (both via `MorphismProperty.IsStableUnderColimitsOfShape` and in `Arrow D`) and dual closure of unique right lifting classes under limits of arbitrary shape.
- `MorphismProperty.isomorphisms_le_isDiagonallyUniversal`, `MorphismProperty.isDiagonallyUniversal_isMultiplicative`, `MorphismProperty.isDiagonallyUniversal_hasOfPrecompProperty`, `MorphismProperty.isDiagonallyUniversal_isStableUnderRetracts`, `MorphismProperty.isDiagonallyUniversal_isStableUnderCobaseChange`, `MorphismProperty.isDiagonallyUniversal_isStableUnderColimitsOfShape`, `MorphismProperty.isClosedUnderColimitsOfShape_isDiagonallyUniversal_arrowObj`: full closure properties of diagonally universal morphisms (isomorphisms, composition, right cancellation, retracts, pushouts, and colimits in `Arrow D`).
- `Functor.IsRelativelyFullFaithful`, `Functor.IsRelativelyFullFaithful.of_fullyFaithful`, `Functor.IsRelativelyFullFaithful.comp_eq_of_map_eq`, `Functor.IsRelativelyFullFaithful.reflectsIsomorphisms`, `MorphismProperty.isDiagonallyUniversal_map_iff_isIso_map`, `MorphismProperty.isDiagonallyUniversal_map_iff_isIso`, `MorphismProperty.isIso_of_isDiagonallyUniversal_map`: relatively full and faithful functors, automatic triangle commutativity and conservativity, and the characterization of diagonally universal morphisms of the form `U.map u`.
- `HasUniqueLiftingProperty.isSplitMono_of_comp_eq`, `HasUniqueLiftingProperty.isSplitEpi_of_comp_eq`, `MorphismProperty.isSplitMono_of_mem_left_of_fac_right`, `MorphismProperty.isSplitEpi_of_mem_right_of_fac_left`, `HasUniqueLiftingProperty.coequalizer_pi`, `HasUniqueLiftingProperty.equalizer_ι`, `MorphismProperty.coequalizer_pi_mem_ullp`, `MorphismProperty.equalizer_ι_mem_urlp`, `HasUniqueLiftingProperty.eq_of_equalizes_of_coequalizes`, `MorphismProperty.eq_of_equalizes_of_coequalizes`, `MorphismProperty.IsOrthogonalFactorization.isSplitMono_of_comp_eq`, `MorphismProperty.IsOrthogonalFactorization.isSplitEpi_of_comp_eq`, `MorphismProperty.IsOrthogonalFactorization.coequalizer_pi_mem_left`, `MorphismProperty.IsOrthogonalFactorization.equalizer_ι_mem_right`, `MorphismProperty.IsOrthogonalFactorization.eq_of_equalizes_of_coequalizes`: split mono/epi constraints on cross-factorizations, Diers's coequalizer/equalizer lifting lemmas, and equality of parallel morphisms simultaneously equalized on the left and coequalized on the right.
- `MorphismProperty.isDiagonallyUniversal_wideSubcategoryInclusion_monomorphisms_type`, `MorphismProperty.exists_nontrivial_isDiagonallyUniversal`, `MorphismProperty.exists_nontrivial_isRelativelyFullFaithful`: concrete nontrivial witnesses in `Type u`.

**Literature-linked results**

- *theorem, close match* — Colimit/limit stability of unique left and right lifting classes in orthogonal factorization systems and diagonal universality. (5 declarations; Freyd & Kelly 1972; Diers 1978; Borceux 1994)

**Sources**: [Diers 1978](https://openalex.org/W420776796), *Familles universelles de morphismes*; [Freyd & Kelly 1972](https://doi.org/10.1016/0022-4049(72)90001-1), *Categories of continuous functors, I*; [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Bondal–Orlov Point-Like Objects and Pontryagin Integral-Transform Convolution Unification

`PaperLib.CategoryTheory.Accessible.PointLikeConvolutionSilo.PontryaginPointConvolution` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/PointLikeConvolutionSilo/PontryaginPointConvolution.lean) · 43 public theorems · 8 definitions · 903 lines

Under standard Lean axioms, this module bridges Bondal–Orlov point-like objects (`CategoryTheory.IsPointLike`, `CategoryTheory.IsBondalOrlovPoint`) with categorical Pontryagin integral-transform convolutions (`AlgebraicGeometry.pontryaginConvolution`, `AlgebraicGeometry.pontryaginConvolutionMap`, `AlgebraicGeometry.integralTransformFunctor`) inside `PaperLib.CategoryTheory.Accessible`.

**Main definitions**

- `PaperLib.CategoryTheory.Accessible.pontryaginConvolutionUnitLeftIso` and `PaperLib.CategoryTheory.Accessible.pontryaginConvolutionUnitRightIso`: left and right unitality of identity-functor Pontryagin convolution at `𝟙_ C`.
- `PaperLib.CategoryTheory.Accessible.pointLikeTranslationFunctor`, `PaperLib.CategoryTheory.Accessible.pointLikeTranslationFunctorMap`, and `PaperLib.CategoryTheory.Accessible.pointLikeTranslationFunctorIso`: translation endofunctor associated to a Fourier–Mukai kernel `P` and its functoriality in `P`.
- `PaperLib.CategoryTheory.Accessible.pointLikeTranslationIsoIntegralTransform`: braided intertwining isomorphism between translation and `integralTransformFunctor`.
- `PaperLib.CategoryTheory.Accessible.pointLikeTranslationSkyscraperIsoSelf` and `PaperLib.CategoryTheory.Accessible.pontryaginConvolutionAffinePointSkyscraperSelfIso`: unit skyscraper translation identity on `ModuleCat k` and self-convolution isomorphism of `ModuleCat.affinePointSkyscraper x`.

**Main results**

- **Bondal–Orlov point-object rigidity & codimension uniqueness**: `isBondalOrlovPoint_toPointLike_nonzero`, `isBondalOrlovPoint_of_iso`, `isBondalOrlovPoint_iff_of_iso`, `isBondalOrlovPoint_iff_of_natIso`, `isBondalOrlovPoint_id_zero_iff`, `isBondalOrlovPoint_shiftFunctor_iff`, `isBondalOrlovPoint_shift_iff_of_commShift`, `isBondalOrlovPoint_shift_iff`, `isBondalOrlovPoint_comp_serre`, `isBondalOrlovPoint_hom_serre_shift_eq_zero`, `isBondalOrlovPoint_serre_isPointLike`, `isBondalOrlovPoint_indecomposable_and_serre`, `isBondalOrlovPoint_codim_unique_of_heart`.
- **Pontryagin convolution functoriality**: `pontryaginConvolutionMap_id_comp_simp`, `pontryaginConvolution_naturality_comp`, `pontryaginConvolutionMap_naturality_left`, `pontryaginConvolutionMap_naturality_right`, `pontryaginConvolutionIso_refl`, `pontryaginConvolutionIso_symm`, `pontryaginConvolutionIso_trans`.
- **Translation-action intertwining & preservation**: `pointLikeTranslationMapIsoIntegralTransformMap`, `isPointLike_pointLikeTranslation_iff`, `isBondalOrlovPoint_pointLikeTranslation_iff`.
- **Skyscraper Pontryagin naturality, scalar action & vanishing**: `pontryaginConvolution_skyscraper_natural`, `pontryaginConvolution_skyscraper_scalar_comp`, `pontryaginConvolution_affinePointSkyscraper_isZero_of_ne`.

**Literature-linked results**

- *theorem, exact match* — Unit isomorphisms for Pontryagin convolution and translation autoequivalences induced by point-like objects. (4 declarations; Bondal & Orlov 2001; Bondal & Van den Bergh 2003; Huybrechts 2006)
- *theorem, exact match* — Shift invariance and translation invariance of Bondal-Orlov point objects and skyscraper convolution orthogonality. (5 declarations; Bondal & Orlov 2001; Huybrechts 2006)

**Sources**: [Huybrechts 2006](https://doi.org/10.1093/acprof:oso/9780199296866.001.0001), *Fourier-Mukai Transforms in Algebraic Geometry*; [Verdier 1996](https://zbmath.org/?q=an%3A0882.18010), *Des catégories dérivées des catégories abéliennes*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Bondal & Orlov 2001](https://doi.org/10.1023/a:1002470302976), *Reconstruction of a Variety from the Derived Category and Groups of Autoequivalences*; [Bondal & Van den Bergh 2003](https://doi.org/10.17323/1609-4514-2003-3-1-1-36), *Generators and representability of functors in commutative and noncommutative geometry*


### Stage Morphisms, Cone Equivalences, and Functoriality for Pro-Categories

`PaperLib.CategoryTheory.Accessible.Pro.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/Pro/Basic.lean) · 12 public theorems · 17 definitions · 713 lines

Building on `TauCeti.Pro`, which realizes the pro-category `Pro C` of a category `C` in the same morphism universe as `(Ind Cᵒᵖ)ᵒᵖ`, this module develops the stage-morphism calculus, cone-family characterization, presentation existence, and covariant functoriality of `Pro C`:

1. **Stage morphisms into constant pro-objects**: Every morphism `Pro.mk F ⟶ Pro.const.obj Y` out of a small cofiltered presentation `F : I ⥤ C` factors as `Pro.π F i ≫ Pro.const.map f` for some stage `i : I` and arrow `f : F.obj i ⟶ Y`, and two such composites agree if and only if they become equal after pulling back along a common roof `k ⟶ i₁`, `k ⟶ i₂` in `I` (or a single arrow `k ⟶ i` when `i₁ = i₂`).
2. **Cone families out of constant pro-objects**: Morphisms `Pro.const.obj X ⟶ Pro.mk F` correspond via `PaperLib.CategoryTheory.Pro.constHomMkEquiv` to compatible cone families `{ c : ∀ i, X ⟶ F.obj i // ... }` in `C`.
3. **Covariant functoriality**: Every functor `G : C ⥤ D` between categories sharing the morphism universe `v` induces `PaperLib.CategoryTheory.Pro.map G : Pro C ⥤ Pro D` via opposite pointwise Kan extension, equipped with natural isomorphisms `constCompMapIso G : Pro.const ⋙ map G ≅ G ⋙ Pro.const` and `limCompMapIso G I : Pro.lim ⋙ map G ≅ (whiskeringRight I C D).obj G ⋙ Pro.lim` compatible with stage projections `Pro.π`, and preserving faithfulness and full faithfulness.
4. **Concrete benchmarks**: Using the Cantor prefix diagram on `AsSmall.{v} ℕᵒᵖ ⥤ Type v`, we establish `[Nontrivial]` witnesses for incoming cone morphisms, outgoing stage morphisms, and `Pro (Type v)`, and prove that `Pro.mk cantorPrefixDiagram` is not isomorphic to `Pro.const.obj (ULift.{v} Bool)`.

**Main definitions**

- `PaperLib.CategoryTheory.Pro.constHomMkEquiv`: equivalence between `Pro.const.obj X ⟶ Pro.mk F` and compatible cone families `(c i : X ⟶ F.obj i)` in `C`.
- `PaperLib.CategoryTheory.Pro.map`: covariant functor `Pro C ⥤ Pro D` induced by `G : C ⥤ D`.
- `PaperLib.CategoryTheory.Pro.constCompMapIso`: natural isomorphism `Pro.const ⋙ PaperLib.CategoryTheory.Pro.map G ≅ G ⋙ Pro.const`.
- `PaperLib.CategoryTheory.Pro.limCompMapIso`: natural isomorphism `Pro.lim ⋙ PaperLib.CategoryTheory.Pro.map G ≅ (whiskeringRight I C D).obj G ⋙ Pro.lim`.
- `PaperLib.CategoryTheory.Functor.FullyFaithful.proMap`: preservation of full faithfulness by `PaperLib.CategoryTheory.Pro.map`.
- `PaperLib.CategoryTheory.Pro.cantorPrefixDiagram`: concrete Cantor finite-prefix inverse system on `AsSmall.{v} ℕᵒᵖ ⥤ Type v`.

**Main results**

- `PaperLib.CategoryTheory.Pro.exists_iso_mk`: every object of `Pro C` is isomorphic to `Pro.mk F` for some small cofiltered diagram `F : I ⥤ C`.
- `PaperLib.CategoryTheory.Pro.hom_const_exists_eq_π_comp_const_map`: stage factorization of morphisms `Pro.mk F ⟶ Pro.const.obj Y`.
- `PaperLib.CategoryTheory.Pro.π_comp_const_map_eq_iff`, `PaperLib.CategoryTheory.Pro.π_comp_const_map_eq_iff'`: roof and single-arrow equality criteria for stage morphisms into `Pro.const.obj Y`.
- `PaperLib.CategoryTheory.Pro.map_π_comp_constCompMapIso_hom`, `PaperLib.CategoryTheory.Pro.limCompMapIso_inv_app_comp_map_π`, `PaperLib.CategoryTheory.Pro.map_const_map_comp_constCompMapIso_hom`: compatibility of `PaperLib.CategoryTheory.Pro.map` with `Pro.π` and `Pro.const.map`.
- `PaperLib.CategoryTheory.Pro.instFaithfulMap`, `PaperLib.CategoryTheory.Pro.instFullMap`: preservation of faithfulness and fullness by `PaperLib.CategoryTheory.Pro.map`.
- `PaperLib.CategoryTheory.Pro.isEmpty_iso_cantorPrefixDiagram_const_bool`: concrete `[Nontrivial]` and non-constancy benchmarks in `Pro (Type v)`.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory - The Inverse System Approach*; [Isaksen 2002](https://doi.org/10.4064/fm175-2-7), *Calculating limits and colimits in pro-categories*


### Mardešić–Segal Expansions, Dense Functors, and the Abstract Shape Category

`PaperLib.CategoryTheory.Accessible.Pro.Expansion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/Pro/Expansion.lean) · 21 public theorems · 19 definitions · 763 lines

Building on `PaperLib.CategoryTheory.Accessible.Pro.Basic`, this module develops the categorical theory of $\mathcal{P}$-expansions and abstract shape categories in the sense of Mardešić and Segal (*Shape Theory*, North-Holland, 1982, Chapter I, §§ 2.1, 2.3, and 4.1):

1. **Cone lifts and induced pro-morphisms**: Given a functor `I : P ⥤ T` between categories sharing morphism universe `v`, any compatible cone `p : (Functor.const J).obj X ⟶ F ⋙ I` over a small cofiltered diagram `F : J ⥤ P` lifts to `coneToPro I X F p : Pro.const.obj X ⟶ Pro.mk (F ⋙ I)`, while any pro-morphism `f : Pro.mk F ⟶ Pro.mk G` induces `mapPresented I F G f : Pro.mk (F ⋙ I) ⟶ Pro.mk (G ⋙ I)` via `limCompMapIso`.
2. **$\mathcal{P}$-expansions and the Mardešić–Segal approximation criterion**: `(F, p)` is an `I`-expansion of `X` (`IsExpansion I X F p`) if postcomposition with `mapPresented I F G` identifies `Pro.mk F ⟶ Pro.mk G` bijectively with `Pro.const.obj X ⟶ Pro.mk (G ⋙ I)` for every small cofiltered diagram `G : K ⥤ P`. Theorem `isExpansion_iff_approx` proves that this universal property holds if and only if `(F, p)` satisfies Mardešić–Segal's approximation conditions `(AE1)` (`HasApproxProperty1`) and `(AE2)` (`HasApproxProperty2`).
3. **Essential uniqueness and rudimentary expansions**: Any two `I`-expansions of `X` are connected by a unique compatible isomorphism `IsExpansion.uniqueIso` in `Pro P` obeying the identity and transitivity cocycle laws (`uniqueIso_self`, `uniqueIso_trans`). When `I` is full and faithful, every object `I.obj P₀` admits the rudimentary single-stage expansion `IsExpansion.rudimentary`.
4. **Pro-dense functors and the abstract shape category**: When every object of `T` admits an `I`-expansion (`IsDenseFunctor I`), the shape category `ShapeCategory hI` is constructed on objects `ShapeCategory.of X` with hom-sets canonically identified via `shapeHomEquiv` with `Pro.mk F_X ⟶ Pro.mk F_Y` for arbitrary `I`-expansions of `X` and `Y`. The shape functor `shapeFunctor hI : T ⥤ ShapeCategory hI` satisfies `shapeFunctorCompFullyFaithful` whenever `I` is full and faithful.

**Main definitions**

- `PaperLib.CategoryTheory.Pro.coneToPro`: canonical morphism `Pro.const.obj X ⟶ Pro.mk (F ⋙ I)` induced by a cone `p : (Functor.const J).obj X ⟶ F ⋙ I`.
- `PaperLib.CategoryTheory.Pro.mapPresented`: induced morphism `Pro.mk (F ⋙ I) ⟶ Pro.mk (G ⋙ I)` on cofiltered presentations.
- `PaperLib.CategoryTheory.Pro.IsExpansion`, `PaperLib.CategoryTheory.Pro.HasApproxProperty1`, `PaperLib.CategoryTheory.Pro.HasApproxProperty2`: Mardešić–Segal `I`-expansions and approximation properties `(AE1)` and `(AE2)`.
- `PaperLib.CategoryTheory.Pro.IsExpansion.uniqueIso`: canonical comparison isomorphism between two `I`-expansions of the same object.
- `PaperLib.CategoryTheory.Pro.rudimentaryCone`: identity cone over the single-stage constant diagram at `P₀`.
- `PaperLib.CategoryTheory.Pro.IsDenseFunctor`, `PaperLib.CategoryTheory.Pro.ShapeCategory`, `PaperLib.CategoryTheory.Pro.shapeFunctor`, `PaperLib.CategoryTheory.Pro.shapeHomEquiv`, `PaperLib.CategoryTheory.Pro.shapeFunctorCompFullyFaithful`: Mardešić–Segal dense functors, the abstract shape category, and full faithfulness of `I ⋙ shapeFunctor hI`.

**Main results**

- `PaperLib.CategoryTheory.Pro.coneToPro_comp_π`, `PaperLib.CategoryTheory.Pro.const_map_comp_coneToPro`: projection compatibility and naturality of `coneToPro`.
- `PaperLib.CategoryTheory.Pro.mapPresented_id`, `PaperLib.CategoryTheory.Pro.mapPresented_comp`, `PaperLib.CategoryTheory.Pro.mapPresented_comp_π`: functoriality and stage compatibility of `mapPresented`.
- `PaperLib.CategoryTheory.Pro.isExpansion_iff_approx`: equivalence between `IsExpansion` and `HasApproxProperty1 ∧ HasApproxProperty2`.
- `PaperLib.CategoryTheory.Pro.IsExpansion.existsUnique`, `PaperLib.CategoryTheory.Pro.IsExpansion.hom_ext`: universal existence/uniqueness and cancellation for `I`-expansions.
- `PaperLib.CategoryTheory.Pro.IsExpansion.uniqueIso_self`, `PaperLib.CategoryTheory.Pro.IsExpansion.uniqueIso_trans`: identity and transitivity cocycle laws for `IsExpansion.uniqueIso`.
- `PaperLib.CategoryTheory.Pro.IsExpansion.rudimentary`: single-stage expansion of `I.obj P₀` when `I` is full and faithful.
- `PaperLib.CategoryTheory.Pro.shapeHomEquiv_id`, `PaperLib.CategoryTheory.Pro.shapeHomEquiv_comp`, `PaperLib.CategoryTheory.Pro.shapeHomEquiv_shapeFunctor_map`: functoriality and compatibility of `shapeHomEquiv`.

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory - The Inverse System Approach*; [Dydak & Segal 1978](https://doi.org/10.1007/bfb0067572), *Shape Theory*


### The Covariant Presheaf Inclusion and Universal Hom Formulas for Pro-Categories

`PaperLib.CategoryTheory.Accessible.Pro.Inclusion` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/Pro/Inclusion.lean) · 15 public theorems · 14 definitions · 485 lines

Building on `TauCeti.Pro` (`TauCeti.CategoryTheory.Pro.Basic`), which realizes the pro-category `Pro C` as `(Ind Cᵒᵖ)ᵒᵖ` with constant embedding `Pro.const : C ⥤ Pro C` and cofiltered limit functor `Pro.lim : (I ⥤ C) ⥤ Pro C`, this module develops the presheaf-inclusion characterization and universal Hom bijections for pro-objects, proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.IsProObject`: predicate characterizing covariant functors `C ⥤ Type v` whose composition with `(opOpEquivalence C).functor` is an ind-object of `Cᵒᵖ`.
- `PaperLib.CategoryTheory.Pro.inclusion`: full and faithful canonical embedding `Pro C ⥤ (C ⥤ Type v)ᵒᵖ` induced by `Ind.inclusion Cᵒᵖ`.
- `PaperLib.CategoryTheory.Pro.inclusion.fullyFaithful`: full-faithfulness witness for `PaperLib.CategoryTheory.Pro.inclusion C`.
- `PaperLib.CategoryTheory.Pro.constCompInclusion`: natural isomorphism `Pro.const ⋙ PaperLib.CategoryTheory.Pro.inclusion C ≅ coyoneda.rightOp`.
- `PaperLib.CategoryTheory.Pro.homConstEquiv`: universal Hom bijection identifying `Pro.mk F ⟶ Pro.const.obj Y` with `colimit (F.op ⋙ yoneda.obj Y)`.
- `PaperLib.CategoryTheory.Pro.homLimEquiv`: universal Hom bijection identifying `X ⟶ Pro.mk G` with `limit (G ⋙ ((PaperLib.CategoryTheory.Pro.inclusion C).obj X).unop)`.
- `PaperLib.CategoryTheory.Pro.constInclusionId`: canonical element of `((PaperLib.CategoryTheory.Pro.inclusion C).obj (Pro.const.obj Y)).unop.obj Y` corresponding to `𝟙 Y` under `PaperLib.CategoryTheory.Pro.constCompInclusion`.

**Main results**

- `PaperLib.CategoryTheory.isProObject_iff_preservesFiniteLimits`: characterization of pro-objects over a small finitely complete category as finite-limit-preserving functors `C ⥤ Type u`.
- `PaperLib.CategoryTheory.Pro.isProObject_inclusion` and `PaperLib.CategoryTheory.isProObject_coyoneda`: every object in the image of `PaperLib.CategoryTheory.Pro.inclusion C` and every co-representable functor `coyoneda.obj (op X)` gives a pro-object functor.
- `PaperLib.CategoryTheory.Pro.preservesColimits_const` and `PaperLib.CategoryTheory.Pro.preservesFiniteLimits_const`: exactness of `Pro.const`.
- `PaperLib.CategoryTheory.Pro.homConstEquiv_π_comp_map`, `PaperLib.CategoryTheory.Pro.homConstEquiv_symm_ι_apply`, `PaperLib.CategoryTheory.Pro.homConstEquiv_comp_const_map`, `PaperLib.CategoryTheory.Pro.homConstEquiv_lim_map_comp`, and `PaperLib.CategoryTheory.Pro.homLimEquiv_π_apply`: evaluation and naturality identities for the universal Hom bijections.
- `PaperLib.CategoryTheory.Pro.not_isIso_const_map_ulift_fin_one_two`: universe-polymorphic separation witness showing `Pro.const` reflects non-isomorphisms on finite sets.

**Sources**: [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Isaksen 2002](https://doi.org/10.4064/fm175-2-7), *Calculating limits and colimits in pro-categories*


### Movable and Uniformly Movable Inverse Systems in Pro-Categories

`PaperLib.CategoryTheory.Accessible.Pro.Movable` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Accessible/Pro/Movable.lean) · 17 public theorems · 7 definitions · 644 lines

Building on `TauCeti.Pro` and the stage-morphism and cone-family calculus in `PaperLib.CategoryTheory.Accessible.Pro.Basic`, this module develops movability and uniform movability for cofiltered inverse systems (Mardešić and Segal, *Shape Theory — The Inverse System Approach*, North-Holland, 1982, Chapter II, §§ 6–7, pp. 159–173 and p. 255):

1. **Movability and uniform movability**: Definitions of `IsMovableSystem` and `IsUniformlyMovableSystem` for arbitrary small cofiltered diagrams `F : J ⥤ C`, cone-family characterization `isUniformlyMovableSystem_iff_cone` via `PaperLib.CategoryTheory.Pro.constHomMkEquiv`, the implication `IsUniformlyMovableSystem.isMovableSystem`, and specializations `isMovableSystem_op_iff` and `isUniformlyMovableSystem_op_iff` to nonempty directed preorders `F : Λᵒᵖ ⥤ C`.
2. **Invariance under pro-isomorphism**: Proofs (`isMovableSystem_of_iso`, `isMovableSystem_iff_of_iso`, `isUniformlyMovableSystem_of_iso`, `isUniformlyMovableSystem_iff_of_iso`) that both movability and uniform movability depend only on the isomorphism class of `Pro.mk F` in `Pro C`.
3. **Sequential equivalence**: Mardešić and Segal's theorem (`isUniformlyMovableSystem_asSmallNatOp_iff` in arbitrary morphism universe `v` and `isUniformlyMovableSystem_natOp_iff` in `Category.{0}`) showing that for inverse sequences indexed by `ℕᵒᵖ`, movability and uniform movability coincide.
4. **Waterhouse's counterexample**: Explicit construction `waterhouseSystem Ω : (Finset Ω)ᵒᵖ ⥤ Type v` of finite-domain injections into `ULift.{v} ℕ` with surjective restriction maps, proving that `waterhouseSystem Ω` is always movable (`isMovableSystem_waterhouseSystem`) but fails to be uniformly movable whenever `¬ Countable Ω` (`not_isUniformlyMovableSystem_waterhouseSystem`), yielding the existential separation `exists_isMovableSystem_not_isUniformlyMovableSystem`.

**Main definitions**

- `PaperLib.CategoryTheory.Pro.IsMovableSystem`: movability predicate for a small cofiltered diagram `F : J ⥤ C`.
- `PaperLib.CategoryTheory.Pro.IsUniformlyMovableSystem`: uniform movability predicate for `F : J ⥤ C`.
- `PaperLib.CategoryTheory.Pro.waterhouseSystem`: Waterhouse's inverse system of finite-domain injections into `ULift.{v} ℕ` over `(Finset Ω)ᵒᵖ`.

**Main results**

- `PaperLib.CategoryTheory.Pro.isUniformlyMovableSystem_iff_cone`: characterization of uniform movability via compatible cone families in `C`.
- `PaperLib.CategoryTheory.Pro.IsUniformlyMovableSystem.isMovableSystem`: every uniformly movable inverse system is movable.
- `PaperLib.CategoryTheory.Pro.isMovableSystem_op_iff`, `PaperLib.CategoryTheory.Pro.isUniformlyMovableSystem_op_iff`: specializations to diagrams `F : Λᵒᵖ ⥤ C` indexed by nonempty directed preorders.
- `PaperLib.CategoryTheory.Pro.isMovableSystem_of_iso`, `PaperLib.CategoryTheory.Pro.isMovableSystem_iff_of_iso`, `PaperLib.CategoryTheory.Pro.isUniformlyMovableSystem_of_iso`, `PaperLib.CategoryTheory.Pro.isUniformlyMovableSystem_iff_of_iso`: invariance of movability and uniform movability under isomorphism in `Pro C`.
- `PaperLib.CategoryTheory.Pro.isUniformlyMovableSystem_asSmallNatOp_iff`, `PaperLib.CategoryTheory.Pro.isUniformlyMovableSystem_natOp_iff`: equivalence of uniform movability and movability for inverse sequences.
- `PaperLib.CategoryTheory.Pro.waterhouseSystem_obj`, `PaperLib.CategoryTheory.Pro.waterhouseSystem_map_apply`, `PaperLib.CategoryTheory.Pro.isMovableSystem_waterhouseSystem`, `PaperLib.CategoryTheory.Pro.not_isUniformlyMovableSystem_waterhouseSystem`, `PaperLib.CategoryTheory.Pro.exists_isMovableSystem_not_isUniformlyMovableSystem`: Waterhouse's movable but non-uniformly-movable inverse system over finite subsets of an uncountable set.

**Sources**: [Mardešić & Segal 1982](https://doi.org/10.1016/c2009-0-07328-0), *Shape Theory - The Inverse System Approach*; [Dydak & Segal 1978](https://doi.org/10.1007/bfb0067572), *Shape Theory*; [Waterhouse 1972](https://doi.org/10.1090/s0002-9939-1972-0309047-x), *An empty inverse limit*


