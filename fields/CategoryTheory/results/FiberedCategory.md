# Fibered Category

Area `PaperLib.CategoryTheory.FiberedCategory` of DeepMind's PaperLib: 30 modules, 1,414 public theorems, 569 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `ArrowFibrations` | 72 | Arrow Projections, Slice Discrete (Op)fibrations, Pullback Stability, and CoGrothendieck Lifts |
| `BeckChevalley` | 47 | Beck–Chevalley Base-Change Transformations for Slice and Coslice Categories |
| `Bivariant/Basic` | 118 | Fulton–MacPherson Bivariant Theories |
| `Bivariant/Cooperational` | 31 | Co-Operational and Operational Bivariant Theories |
| `Bivariant/Derived` | 50 | Cohomology Operations, Sectional Maps, and Quillen Duality |
| `Bivariant/SectionalBivariant` | 59 | Sectional and Derived Co-Operational Bivariant Theories |
| `CartesianArrow` | 26 | Cartesian Arrow and Composable-Arrow Categories |
| `Cleavage` | 22 | Cleavages, Split Cleavages, Based Equivalences, and Indexed Bundle Reconstruction |
| `CodomainCartesian` | 14 | Codomain Cartesian Morphisms and Opfibration Pushforward Transport |
| `ComprehensiveFactorization` | 67 | Comma Projections, the Chevalley Criterion, and Comprehensive Factorization |
| `DiscreteBifibration` | 84 | Two-Sided Discrete Fibrations and Profunctors |
| `DiscreteFibration` | 61 | Discrete Fibrations, Strict Functor Pullbacks, and Cartesian Subcategories |
| `DisplayedCategory` | 22 | Displayed Categories, Total Categories, and Displayed Functors |
| `DisplayedUnivalence` | 22 | Rigid Skeletal Categories and Fiberwise Rigid Skeletal Displayed Categories |
| `Externalization` | 35 | Externalization of Internal Categories |
| `FamilyFibration` | 55 | The Family Fibration and Products via Reindexing Adjoints |
| `FibredStructure` | 29 | Fibred Notions of Structure and Right Lifting Algebras |
| `GeneralizedLens` | 14 | Pointwise Opposite Indexed Categories and Generalized Lenses |
| `IndexedBundle` | 48 | Categories of Contravariant Indexed Bundles |
| `InternalBicategory` | 56 | Strict 2-Categories of Internal Categories and Internal Groupoids |
| `InternalCategory/Basic` | 48 | The Category of Internal Categories, Degeneracies, Adjunctions, and Base Change |
| `InternalCategory/CrossedModule` | 62 | Internal Categories in `GrpCat` and the Brown--Spencer / Mac Lane Equivalence |
| `InternalCategory/Delooping` | 29 | Internal Delooping of Group Objects, Single-Object Realization, and Lifting Properties |
| `InternalCategory/Retrofunctor` | 47 | Internal Retrofunctors, Core Equivalence, Base Change, and Small-Category Realization |
| `InternalDiscreteFibration` | 39 | Covariant Discrete Opfibrations, Internal Categories, and Internal Discrete Opfibrations |
| `KleisliBundle` | 35 | Co-Kleisli and Bi-Kleisli Indexed Bundle Categories |
| `MonoidalGrothendieck` | 100 | Monoidal, Symmetric, and Strict Monoidal Grothendieck Opfibrations |
| `Opfibration` | 50 | Grothendieck Opfibrations and Poset Opfibrations |
| `PresheafEquivalence` | 59 | Contravariant Categories of Elements and the Discrete Fibration–Presheaf Equivalence |
| `SmallFibration` | 13 | Small Fibrations and Bénabou's Characterization |

### Arrow Projections, Slice Discrete (Op)fibrations, Pullback Stability, and CoGrothendieck Lifts

`PaperLib.CategoryTheory.FiberedCategory.ArrowFibrations` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/ArrowFibrations.lean) · 72 public theorems · 4 definitions · 1,390 lines

This module develops four complementary aspects of 1-categorical Grothendieck fibrations and opfibrations:

1. **Arrow-category projections (`Arrow.leftFunc` and `Arrow.rightFunc`)**:
- The domain functor `Arrow.leftFunc : Arrow C ⥤ C` is a split Grothendieck fibration for every category `C` via precomposition (`Arrow.leftFuncLiftObj`, `Arrow.leftFuncLiftHom`), whose (strongly) cartesian morphisms are precisely the squares with invertible right leg (`Arrow.isStronglyCartesian_leftFunc_iff_isIso_right`, `Arrow.isCartesian_leftFunc_iff_isIso_right`).
- Dually, a morphism in `Arrow C` is strongly `Arrow.leftFunc`-cocartesian iff its underlying square is a pushout square (`Arrow.isStronglyCocartesian_leftFunc_iff_isPushout`), making `Arrow.leftFunc` a Grothendieck opfibration whenever `C` has pushouts (`Arrow.instIsOpfiberedLeftFunc`).
- Complementing the codomain fibration in `CartesianArrow.lean`, the codomain functor `Arrow.rightFunc : Arrow C ⥤ C` is a split Grothendieck opfibration for every category `C` via postcomposition (`Arrow.rightFuncPushforwardObj`, `Arrow.rightFuncPushforwardMap`), whose (strongly) cocartesian morphisms are the squares with invertible left leg (`Arrow.isStronglyCocartesian_rightFunc_iff_isIso_left`).
2. **Slice and coslice discrete (op)fibrations**: `Over.forget S` is a discrete fibration and `Over.map f` is a cartesian functor; dually, `Under.forget S` is a discrete opfibration and `Under.map f` (`Under T ⥤ Under S`) is a cocartesian functor.
3. **Pullback stability and strict-lift criteria**: General Grothendieck (op)fibrations are stable under strict categorical pullback (`Functor.PullbackCat.isFibered_snd`, `Functor.PullbackCat.isOpfibered_snd`), with cartesian (resp. cocartesian) first projections, accompanied by strict-lift criteria (`Functor.IsCartesianFunctor.of_strict_lift`, `Functor.IsCocartesianFunctor.of_strict_lift`).
4. **CoGrothendieck fiber-lift characterization and nontrivial witnesses**: Every morphism in `∫ᶜ F` factors canonically through `cartesianLift` via the fiber inclusion (`Pseudofunctor.CoGrothendieck.ι_map_fiber_comp_cartesianLift`), is (strongly) `forget F`-cartesian iff its fiber component is an isomorphism (`Pseudofunctor.CoGrothendieck.isStronglyCartesian_iff_isIso_fiber`), and nontrivial positive and negative witnesses are verified on `Fin 2`, `Type 0`, and `CoGrothendieck`.

**Main declarations**

- `CategoryTheory.Arrow.leftFuncLiftObj`, `CategoryTheory.Arrow.leftFuncLiftHom`, `CategoryTheory.Arrow.isStronglyCartesian_leftFunc_iff_isIso_right`, `CategoryTheory.Arrow.instIsFiberedLeftFunc`, `CategoryTheory.Arrow.isCartesian_leftFunc_iff_isIso_right`, `CategoryTheory.Arrow.isStronglyCocartesian_leftFunc_iff_isPushout`, `CategoryTheory.Arrow.instIsOpfiberedLeftFunc`, `CategoryTheory.Arrow.isCocartesian_leftFunc_iff_isPushout`
- `CategoryTheory.Arrow.rightFuncPushforwardObj`, `CategoryTheory.Arrow.rightFuncPushforwardMap`, `CategoryTheory.Arrow.isStronglyCocartesian_rightFunc_iff_isIso_left`, `CategoryTheory.Arrow.instIsOpfiberedRightFunc`, `CategoryTheory.Arrow.isCocartesian_rightFunc_iff_isIso_left`
- `CategoryTheory.Over.isDiscreteFibration_forget`, `CategoryTheory.Over.instIsDiscreteFibrationForget`, `CategoryTheory.Over.isCartesianFunctor_map`, `CategoryTheory.Under.isDiscreteOpfibration_forget`, `CategoryTheory.Under.instIsDiscreteOpfibrationForget`, `CategoryTheory.Under.isCocartesianFunctor_map`
- `CategoryTheory.Functor.IsStronglyCartesian.pullback`, `CategoryTheory.Functor.PullbackCat.isFibered_snd`, `CategoryTheory.Functor.PullbackCat.isCartesianFunctor_fstFunctor`, `CategoryTheory.Functor.IsStronglyCocartesian.pullback`, `CategoryTheory.Functor.PullbackCat.isOpfibered_snd`, `CategoryTheory.Functor.IsCartesianFunctor.of_strict_lift`, `CategoryTheory.Functor.IsCocartesianFunctor.of_strict_lift`
- `CategoryTheory.Pseudofunctor.CoGrothendieck.fiber_hom_lift_eq`, `CategoryTheory.Pseudofunctor.CoGrothendieck.isStronglyCartesian_iff_isIso_fiber`, `CategoryTheory.Pseudofunctor.CoGrothendieck.isCartesian_iff_isIso_fiber`

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Loregian & Riehl 2020](https://doi.org/10.1016/j.exmath.2019.02.004), *Categorical notions of fibration*


### Beck–Chevalley Base-Change Transformations for Slice and Coslice Categories

`PaperLib.CategoryTheory.FiberedCategory.BeckChevalley` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/BeckChevalley.lean) · 47 public theorems · 6 definitions · 893 lines

Given a commutative square `h : CommSq t l r b` (`t ≫ r = l ≫ b`) in a category `C`, postcomposition on slice categories defines an invertible covariant 2-square `PaperLib.CategoryTheory.Over.mapTwoSquare h : Over.map l ⋙ Over.map b ⟶ Over.map t ⋙ Over.map r`. When pullbacks along `t` and `b` exist, passing to the mate across the adjunctions `Over.mapPullbackAdj t` (`Over.map t ⊣ Over.pullback t`) and `Over.mapPullbackAdj b` (`Over.map b ⊣ Over.pullback b`) yields the Beck–Chevalley base-change natural transformation `PaperLib.CategoryTheory.Over.beckChevalley h : Over.pullback t ⋙ Over.map l ⟶` `Over.map r ⋙ Over.pullback b`.

**Main definitions**

- `PaperLib.CategoryTheory.Over.mapTwoSquare`, `PaperLib.CategoryTheory.Over.mapTwoSquare_def`, `PaperLib.CategoryTheory.Over.mapTwoSquare_app_left`, `PaperLib.CategoryTheory.Over.instIsIsoMapTwoSquare`: invertible covariant 2-square on slice categories induced by a commutative square.
- `PaperLib.CategoryTheory.Over.beckChevalley`, `PaperLib.CategoryTheory.Over.beckChevalley_def`, `PaperLib.CategoryTheory.Over.beckChevalley_app_left_fst`, `PaperLib.CategoryTheory.Over.beckChevalley_app_left_snd`, `PaperLib.CategoryTheory.Over.beckChevalley_app_left`: slice Beck–Chevalley base-change transformation and its pullback projection formulas.
- `PaperLib.CategoryTheory.Over.beckChevalleyNatIso`, `PaperLib.CategoryTheory.Over.beckChevalleyNatIso_hom`, `PaperLib.CategoryTheory.Over.beckChevalleyNatIso_inv_app_left_fst`, `PaperLib.CategoryTheory.Over.beckChevalleyNatIso_inv_app_left_snd_comp`: slice Beck–Chevalley natural isomorphism associated to a pullback square and its inverse projection formulas.
- `PaperLib.CategoryTheory.Under.mapTwoSquare`, `PaperLib.CategoryTheory.Under.mapTwoSquare_def`, `PaperLib.CategoryTheory.Under.mapTwoSquare_app_right`, `PaperLib.CategoryTheory.Under.instIsIsoMapTwoSquare`, `PaperLib.CategoryTheory.Under.beckChevalley`, `PaperLib.CategoryTheory.Under.beckChevalley_def`, `PaperLib.CategoryTheory.Under.inl_beckChevalley_app_right`, `PaperLib.CategoryTheory.Under.inl_beckChevalley_app_right_assoc`, `PaperLib.CategoryTheory.Under.inr_beckChevalley_app_right`, `PaperLib.CategoryTheory.Under.inr_beckChevalley_app_right_assoc`, `PaperLib.CategoryTheory.Under.beckChevalley_app_right`, `PaperLib.CategoryTheory.Under.beckChevalleyNatIso`, `PaperLib.CategoryTheory.Under.beckChevalleyNatIso_hom`: dual coslice 2-square, Beck–Chevalley cobase-change transformation, pushout injection formulas, and natural isomorphism.

**Main results**

- `PaperLib.CategoryTheory.Over.isIso_beckChevalley_of_isPullback`, `PaperLib.CategoryTheory.Over.isPullback_of_isIso_beckChevalley_app_mk_id`, `PaperLib.CategoryTheory.Over.isIso_beckChevalley_iff_isPullback`, `PaperLib.CategoryTheory.Over.isIso_beckChevalley_app_mk_id_iff_isPullback`: sharp equivalence between cartesianness of the square and invertibility of `PaperLib.CategoryTheory.Over.beckChevalley` (globally or at `Over.mk (𝟙 X)`).
- `PaperLib.CategoryTheory.Over.isIso_beckChevalley_id_horiz`, `PaperLib.CategoryTheory.Over.beckChevalley_id_horiz_app_comp_pullbackId_hom`, `PaperLib.CategoryTheory.Over.beckChevalley_id_horiz_app`, `PaperLib.CategoryTheory.Over.isIso_beckChevalley_id_vert`, `PaperLib.CategoryTheory.Over.beckChevalley_id_vert_app_comp`, `PaperLib.CategoryTheory.Over.beckChevalley_id_vert_app`, `PaperLib.CategoryTheory.Over.beckChevalley_id_vert_app_left`, `PaperLib.CategoryTheory.Over.beckChevalley_vert_comp_app_comp`, `PaperLib.CategoryTheory.Over.beckChevalley_vert_comp_app`, `PaperLib.CategoryTheory.Over.beckChevalley_horiz_comp_app_comp`, `PaperLib.CategoryTheory.Over.beckChevalley_horiz_comp_app`: identity and pasting coherence laws for slice Beck–Chevalley transformations.
- `PaperLib.CategoryTheory.Under.isIso_beckChevalley_of_isPushout`, `PaperLib.CategoryTheory.Under.isPushout_of_isIso_beckChevalley_app_mk_id`, `PaperLib.CategoryTheory.Under.isIso_beckChevalley_iff_isPushout`, `PaperLib.CategoryTheory.Under.isIso_beckChevalley_app_mk_id_iff_isPushout`: dual coslice Beck–Chevalley sharp pushout characterization.
- `PaperLib.CategoryTheory.Over.isPullback_bool_id`, `PaperLib.CategoryTheory.Over.isIso_beckChevalley_bool_id`, `PaperLib.CategoryTheory.Over.commSq_bool_const_false`, `PaperLib.CategoryTheory.Over.not_isPullback_bool_const_false`, `PaperLib.CategoryTheory.Over.not_isIso_beckChevalley_bool_const_false`, `PaperLib.CategoryTheory.Under.isPushout_bool_id`, `PaperLib.CategoryTheory.Under.isIso_beckChevalley_bool_id`, `PaperLib.CategoryTheory.Under.commSq_bool_const_false_left`, `PaperLib.CategoryTheory.Under.not_isPushout_bool_const_false_left`, `PaperLib.CategoryTheory.Under.not_isIso_beckChevalley_bool_const_false_left`: concrete positive and negative witnesses on `Bool` in `Type 0`.

**Literature-linked results**

- *theorem, exact match* — Characterization of pullback and pushout squares via invertibility of slice and coslice Beck–Chevalley transformations. (6 declarations; Johnstone 2002)

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; Riehl 2017, *Category theory in context*


### Fulton–MacPherson Bivariant Theories

`PaperLib.CategoryTheory.FiberedCategory.Bivariant.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/Bivariant/Basic.lean) · 118 public theorems · 49 definitions · 1,467 lines

This module develops the categorical foundation for Fulton–MacPherson bivariant theories on an arbitrary category `C` equipped with a class of independent squares (`PaperLib.CategoryTheory.IndependentSquares`) and a class of confined morphisms (`PaperLib.CategoryTheory.IsConfinedClass`). Both ungraded set-valued bivariant theories (`PaperLib.CategoryTheory.BivariantSetTheory`) and `ℤ`-graded abelian-group-valued bivariant theories (`PaperLib.CategoryTheory.BivariantTheory`) are formulated with explicit composition and degree-addition witnesses so that all compatibility and unit axioms hold with strictly identical types and zero dependent-type casts.

**Main definitions**

- `PaperLib.CategoryTheory.IndependentSquares`, `PaperLib.CategoryTheory.IndependentSquares.allPullbacks`, `PaperLib.CategoryTheory.IndependentSquares.allCommSq`, `PaperLib.CategoryTheory.IndependentSquares.pullbacksTopIsoOrRightMono`: classes of independent squares.
- `PaperLib.CategoryTheory.IsConfinedClass`: morphism properties containing identities and closed under composition and base change across independent squares.
- `PaperLib.CategoryTheory.BivariantSetTheory`, `PaperLib.CategoryTheory.BivariantTheory`, `PaperLib.CategoryTheory.BivariantTheory.degreeZero`, `PaperLib.CategoryTheory.BivariantTheory.toSigmaSetTheory`: ungraded set-valued and `ℤ`-graded abelian-group-valued Fulton–MacPherson bivariant theories.
- `PaperLib.CategoryTheory.BivariantSetTheory.cohomologyFunctor`, `PaperLib.CategoryTheory.BivariantTheory.cohomologyFunctor`, `PaperLib.CategoryTheory.BivariantSetTheory.homologyMap`, `PaperLib.CategoryTheory.BivariantTheory.homologyMap`, `PaperLib.CategoryTheory.BivariantSetTheory.pushforwardImage`, `PaperLib.CategoryTheory.BivariantTheory.pushforwardImage`: associated contravariant cohomology functors, covariant homology maps over a terminal object, and pushforward images into `B(𝟙 Y)`.
- `PaperLib.CategoryTheory.GrothendieckSetTrans`, `PaperLib.CategoryTheory.GrothendieckTrans`, `PaperLib.CategoryTheory.GrothendieckSetTrans.toNatTrans`, `PaperLib.CategoryTheory.GrothendieckTrans.toCohomologyNatTrans`: Grothendieck transformations and induced natural transformations on associated cohomology and homology.
- `PaperLib.CategoryTheory.BivariantSetSubtheory`, `PaperLib.CategoryTheory.BivariantSubtheory`, `PaperLib.CategoryTheory.BivariantSetSubtheory.toBivariantSetTheory`, `PaperLib.CategoryTheory.BivariantSubtheory.toBivariantTheory`, `PaperLib.CategoryTheory.BivariantTheory.constantCommRing`, `PaperLib.CategoryTheory.BivariantTheory.constantInt`: bivariant subtheories, induced bivariant theories, injective Grothendieck inclusions, and concrete nontrivial constant degree-zero bivariant theories.

**Main results**

- `PaperLib.CategoryTheory.IndependentSquares.exists_indep_not_transpose`: concrete witness on `Type` of an independent pullback square whose transpose is not independent.
- `PaperLib.CategoryTheory.isConfinedClass_iff`, `PaperLib.CategoryTheory.isConfinedClass_allPullbacks_isomorphisms`, `PaperLib.CategoryTheory.isConfinedClass_allPullbacks_monomorphisms`: characterizations and canonical examples of confined morphism classes.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Fulton & MacPherson 1981](https://doi.org/10.1090/memo/0243), *Categorical framework for the study of singular spaces*


### Co-Operational and Operational Bivariant Theories

`PaperLib.CategoryTheory.FiberedCategory.Bivariant.Cooperational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/Bivariant/Cooperational.lean) · 31 public theorems · 40 definitions · 1,486 lines

Fulton–MacPherson's co-operational and operational bivariant theories on a category with pullbacks, relative `T`-compatible subtheories for `T : ∀ m, F m ⟶ G m`, and nontrivial witnesses on `Type`.

**Main definitions**

- `PaperLib.CategoryTheory.CooperationalElem`, `PaperLib.CategoryTheory.CooperationalSetElem`, `PaperLib.CategoryTheory.cooperationalBivariantSetTheory`, `PaperLib.CategoryTheory.cooperationalSingleBivariantSetTheory`
- `PaperLib.CategoryTheory.CooperationalHomElem`, `PaperLib.CategoryTheory.cooperationalHomBivariantTheory`, `PaperLib.CategoryTheory.BivariantTheory.prodTheory`, `PaperLib.CategoryTheory.CooperationalCompat`, `PaperLib.CategoryTheory.cooperationalCompatSubtheory`, `PaperLib.CategoryTheory.cooperationalCompatGrothendieckTrans`, `PaperLib.CategoryTheory.cooperationalCompatGrothendieckTransOfSurjective`
- `PaperLib.CategoryTheory.OperationalElem`, `PaperLib.CategoryTheory.operationalBivariantTheory`

**Main results**

- `PaperLib.CategoryTheory.CooperationalElem.app_of_iso`, `PaperLib.CategoryTheory.CooperationalElem.app_eq_of_isPullback`, `PaperLib.CategoryTheory.CooperationalElem.map_app_id_horiz`
- `PaperLib.CategoryTheory.injective_cooperationalCompatFstTrans_of_surjective`, `PaperLib.CategoryTheory.preservesUnits_cooperationalCompatGrothendieckTransOfSurjective`
- `PaperLib.CategoryTheory.cooperationalHom_unit_ne_zero`, `PaperLib.CategoryTheory.operational_unit_ne_zero`

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Fulton & MacPherson 1981](https://doi.org/10.1090/memo/0243), *Categorical framework for the study of singular spaces*


### Cohomology Operations, Sectional Maps, and Quillen Duality

`PaperLib.CategoryTheory.FiberedCategory.Bivariant.Derived` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/Bivariant/Derived.lean) · 50 public theorems · 19 definitions · 621 lines

This module develops unstable and generalized cohomology operations on a contravariant functor `F : Cᵒᵖ ⥤ Type w` over an arbitrary category `C`, together with sectional morphisms, pullback stability of sections across Cartesian squares, sectional generalized operations, and Quillen's section–projection duality for binary product projections.

**Main definitions**

- `PaperLib.CategoryTheory.CohomologyOp`, `PaperLib.CategoryTheory.CohomologyOp.instMonoid`, `PaperLib.CategoryTheory.CohomologyOp.ofGrothendieckSetTrans`: unstable cohomology operations (natural endomorphisms `F ⟶ F`), their composition monoid structure, and operations induced by endomorphism Grothendieck transformations.
- `PaperLib.CategoryTheory.PointedCohomologyOp`, `PaperLib.CategoryTheory.PointedCohomologyOp.instMonoid`, `PaperLib.CategoryTheory.PointedCohomologyOp.toSubmonoid`, `PaperLib.CategoryTheory.PointedCohomologyOp.equivSubmonoid`, `PaperLib.CategoryTheory.PointedCohomologyOp.zero`: basepoint-preserving cohomology operations, their submonoid inside `CohomologyOp F`, and the constant zero operation.
- `PaperLib.CategoryTheory.GeneralizedCohomologyOp`, `PaperLib.CategoryTheory.GeneralizedCohomologyOp.toCohomologyOp`: generalized cohomology operations commuting with pullbacks across all Cartesian squares and their restriction along identities.
- `PaperLib.CategoryTheory.IsSectional`, `PaperLib.CategoryTheory.pullbackSection`, `PaperLib.CategoryTheory.CohomologyOp.sectionalMap`: sectional morphisms, canonical base change of sections across Cartesian squares, and sectional maps associated to a cohomology operation.
- `PaperLib.CategoryTheory.prodProj`, `PaperLib.CategoryTheory.prodSection`, `PaperLib.CategoryTheory.CohomologyOp.prodProjOp`, `PaperLib.CategoryTheory.CohomologyOp.prodSectionOp`: binary product projections, compatible sections, and Quillen's projection-pullback and sectional operations.

**Main results**

- `PaperLib.CategoryTheory.isSectional_id`, `PaperLib.CategoryTheory.IsSectional.comp`, `PaperLib.CategoryTheory.IsSectional.of_comp`, `PaperLib.CategoryTheory.existsUnique_pullbackSection`, `PaperLib.CategoryTheory.isPullback_pullbackSection`, `PaperLib.CategoryTheory.pullbackSection_paste_horiz`: closure of sectional morphisms under composition, right-factor inheritance, and Cartesian base change, together with Cartesian section squares and horizontal pasting.
- `PaperLib.CategoryTheory.CohomologyOp.sectionalMap_eq`, `PaperLib.CategoryTheory.CohomologyOp.sectionalMap_natural`: naturality and pullback compatibility of sectional maps across Cartesian squares.
- `PaperLib.CategoryTheory.isPullback_prodProj`, `PaperLib.CategoryTheory.pullbackSection_prodProj`, `PaperLib.CategoryTheory.isPullback_prodSection`, `PaperLib.CategoryTheory.CohomologyOp.prodProjOp_natural`, `PaperLib.CategoryTheory.CohomologyOp.prodSectionOp_natural`, `PaperLib.CategoryTheory.CohomologyOp.prodSectionOp_prodProjOp`: Quillen section–projection duality for binary product projections `B ⨯ X ⟶ X` and compatible sections `X ⟶ B ⨯ X`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Mac Lane 1971](https://doi.org/10.1007/978-1-4612-9839-7), *Categories for the Working Mathematician*; [Fulton & MacPherson 1981](https://doi.org/10.1090/memo/0243), *Categorical framework for the study of singular spaces*; [Quillen 1971](https://doi.org/10.1016/0001-8708(71)90041-7), *Elementary proofs of some results of cobordism theory using Steenrod operations*


### Sectional and Derived Co-Operational Bivariant Theories

`PaperLib.CategoryTheory.FiberedCategory.Bivariant.SectionalBivariant` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/Bivariant/SectionalBivariant.lean) · 59 public theorems · 22 definitions · 1,480 lines

This module constructs the naive derived co-operational bivariant subtheory $\delta\mathbb{B}^{\mathrm{coop}}F^*$ and the enlarged sectional co-operational bivariant subtheory $\Delta\mathbb{B}^{\mathrm{coop}}F^*$ inside the set-valued co-operational bivariant theory of a contravariant functor `F : Cᵒᵖ ⥤ Type w` equipped with a natural family of distinguished basepoints. It establishes the four subtheory closure laws, identifies the identity fibers and confined pushforward images, constructs the relative `T`-compatible subtheory and induced Grothendieck transformation, and proves via a slice-multiplication construction on `Type` that the inclusion $\delta\mathbb{B}^{\mathrm{coop}}F^* \le \Delta\mathbb{B}^{\mathrm{coop}}F^*$ is strict in general.

**Main definitions**

- `PaperLib.CategoryTheory.CohomologyOp.toCooperationalSetElem`, `PaperLib.CategoryTheory.cohomologyOpIdSet`, `PaperLib.CategoryTheory.pointedCohomologyOpIdSet`, `PaperLib.CategoryTheory.CohomologyOp.toSectionalCooperationalSetElem`: co-operational elements on identities and sectional morphisms induced by unstable cohomology operations.
- `PaperLib.CategoryTheory.zeroCooperationalSetElem`, `PaperLib.CategoryTheory.pointedCooperationalSubtheory`, `PaperLib.CategoryTheory.pointedCooperationalTheory`: basepoint-preserving subtheory $\mathbb{B}^{\mathrm{coop}}_0 F^*$.
- `PaperLib.CategoryTheory.naiveDerivedSubtheory`, `PaperLib.CategoryTheory.naiveDerivedTheory`, `PaperLib.CategoryTheory.naiveDerivedCompatSubtheory`, `PaperLib.CategoryTheory.naiveDerivedGrothendieckTrans`, `PaperLib.CategoryTheory.naiveDerivedDescendableSubtheory`, `PaperLib.CategoryTheory.naiveDerivedDescendableGrothendieckTrans`: naive derived subtheory $\delta\mathbb{B}^{\mathrm{coop}}F^*$ and relative `T`-compatibility.
- `PaperLib.CategoryTheory.CooperationalSetElem.toSectional`, `PaperLib.CategoryTheory.enlargedSectionalSubtheory`, `PaperLib.CategoryTheory.enlargedSectionalTheory`, `PaperLib.CategoryTheory.sliceMulCooperationalSetElem`: enlarged sectional subtheory $\Delta\mathbb{B}^{\mathrm{coop}}F^*$ and slice-multiplication elements.

**Main results**

- `PaperLib.CategoryTheory.naiveDerived_id_eq`, `PaperLib.CategoryTheory.pushforwardImage_naiveDerivedTheory`, `PaperLib.CategoryTheory.enlargedSectional_id_eq`, `PaperLib.CategoryTheory.naiveDerived_le_enlargedSectional`, `PaperLib.CategoryTheory.exists_naiveDerivedSubtheory_ne_enlargedSectionalSubtheory`: identity fibers, pushforward images, inclusion, and explicit strict-separation witness on `Type`.

**Sources**: [Fulton 1998](https://doi.org/10.1007/978-1-4612-1700-8), *Intersection Theory*; [Fulton & MacPherson 1981](https://doi.org/10.1090/memo/0243), *Categorical framework for the study of singular spaces*


### Cartesian Arrow and Composable-Arrow Categories

`PaperLib.CategoryTheory.FiberedCategory.CartesianArrow` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/CartesianArrow.lean) · 26 public theorems · 19 definitions · 579 lines

This module develops the wide subcategories of pullback squares in arrow categories (`CategoryTheory.ArrowCart`) and equifibered natural transformations in composable-arrow categories (`CategoryTheory.ComposableArrowsCart`), built on Mathlib's `CategoryTheory.WideSubcategory`, proves the pullback characterization of strongly cartesian and cartesian morphisms for the codomain functor `Arrow.rightFunc : Arrow C ⥤ C` (yielding its Grothendieck fibration structure when `C` has pullbacks), characterizes equifibered transformations by adjacent pullback squares, constructs face and evaluation functors on `ComposableArrowsCart`, and establishes the equivalence `ComposableArrowsCart C 1 ≌ ArrowCart C`, together with `[Nontrivial]` positive and negative witnesses for `Arrow.pullbackMorphismProperty`.

**Main declarations**

- `CategoryTheory.Arrow.pullbackMorphismProperty`, `CategoryTheory.ArrowCart`: the multiplicative morphism property of pullback squares on `Arrow C` and the resulting wide subcategory `ArrowCart C`, with faithful inclusion `ArrowCart.inclusion` and projections `ArrowCart.dom`, `ArrowCart.cod`.
- `CategoryTheory.Arrow.isStronglyCartesian_rightFunc_iff_isPullback`, `CategoryTheory.Arrow.instIsFiberedRightFunc`, `CategoryTheory.Arrow.isCartesian_rightFunc_iff_isPullback`: pullback characterization of (strongly) `Arrow.rightFunc`-cartesian morphisms and Grothendieck fibration instance on `Arrow.rightFunc` when `C` has pullbacks.
- `CategoryTheory.ComposableArrows.equifibered_iff_adjacent_isPullback`, `CategoryTheory.ComposableArrows.equifiberedMorphismProperty`, `CategoryTheory.ComposableArrowsCart`, `CategoryTheory.ComposableArrowsCart.arrowCartEquiv`: adjacent-square criterion for `NatTrans.Equifibered`, the multiplicative morphism property of equifibered transformations and its wide subcategory `ComposableArrowsCart C n`, monotone reindexing (`whiskerLeftFunctor`, `δ₀Functor`, `δlastFunctor`), arrow extraction (`arrowFunctor`), and equivalence `ComposableArrowsCart C 1 ≌ ArrowCart C`.

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Bénabou 1985](https://doi.org/10.2307/2273784), *Fibered categories and the foundations of naive category theory*


### Cleavages, Split Cleavages, Based Equivalences, and Indexed Bundle Reconstruction

`PaperLib.CategoryTheory.FiberedCategory.Cleavage` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/Cleavage.lean) · 22 public theorems · 27 definitions · 1,357 lines

This module develops cleavages and split cleavages on Grothendieck fibrations (`CategoryTheory.Functor.Cleavage`, `CategoryTheory.Functor.Cleavage.IsSplitCleavage`), constructs the associated strict contravariant indexed category `CategoryTheory.Functor.Cleavage.toIndexedCat`, introduces equivalences of categories over a fixed base (`CategoryTheory.BasedEquivalence`) and establishes their invariance of fiber categories, hom-lifts, (strongly) cartesian morphisms, and fiberedness, proves the equivalence over the base between any split fibration and the indexed bundle of its reindexing presheaf (`CategoryTheory.Functor.Cleavage.IsSplitCleavage.indexedBundleEquiv`), and constructs the canonical split cleavage on `CategoryTheory.IndexedBundle` (`CategoryTheory.IndexedBundle.canonicalCleavage`) together with nontrivial witnesses.

**Main declarations**

- `CategoryTheory.Functor.Cleavage`, `CategoryTheory.Functor.IsFibered.cleavage`, `CategoryTheory.Functor.Cleavage.reindexObj`, `CategoryTheory.Functor.Cleavage.reindexLift`, `CategoryTheory.Functor.Cleavage.reindexFunctor`: chosen strongly cartesian lifts and fiberwise reindexing functors.
- `CategoryTheory.Functor.Cleavage.IsSplitCleavage`, `CategoryTheory.Functor.Cleavage.IsSplitCleavage.reindexFunctor_id`, `CategoryTheory.Functor.Cleavage.IsSplitCleavage.reindexFunctor_comp`, `CategoryTheory.Functor.Cleavage.toIndexedCat`: split cleavages and induced strict indexed categories `𝒮ᵒᵖ ⥤ Cat`.
- `CategoryTheory.BasedEquivalence`, `CategoryTheory.BasedEquivalence.basedRefl`, `CategoryTheory.BasedEquivalence.basedSymm`, `CategoryTheory.BasedEquivalence.basedTrans`, `CategoryTheory.BasedEquivalence.basedFiberEquiv`, `CategoryTheory.BasedEquivalence.homLiftEquiv`, `CategoryTheory.BasedEquivalence.preserves_isStronglyCartesian`, `CategoryTheory.BasedEquivalence.preserves_isCartesian`, `CategoryTheory.BasedEquivalence.isStronglyCartesian_map_iff`, `CategoryTheory.BasedEquivalence.isCartesian_map_iff`, `CategoryTheory.BasedEquivalence.isFibered_iff`: equivalences of categories over a fixed base and invariance of cartesianness and fiberedness.
- `CategoryTheory.Functor.Cleavage.IsSplitCleavage.toTotal`, `CategoryTheory.Functor.Cleavage.IsSplitCleavage.fromTotal`, `CategoryTheory.Functor.Cleavage.IsSplitCleavage.indexedBundleEquiv`, `CategoryTheory.IndexedBundle.canonicalCleavage`, `CategoryTheory.IndexedBundle.instIsSplitCleavageCanonicalCleavage`: split reconstruction via `IndexedBundle` and canonical split cleavage on `IndexedBundle.forget`.

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; Vistoli 2005, *Notes on Grothendieck topologies, fibered categories and descent theory*


### Codomain Cartesian Morphisms and Opfibration Pushforward Transport

`PaperLib.CategoryTheory.FiberedCategory.CodomainCartesian` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/CodomainCartesian.lean) · 14 public theorems · 2 definitions · 395 lines

This module characterizes cartesian morphisms of the codomain functor `Arrow.rightFunc` without assuming global pullbacks, identifies cartesian natural transformations with arrow-valued functors landing in cartesian squares, constructs Beck–Chevalley pushforward comparison isomorphisms along naturality squares in Grothendieck opfibrations, and proves reflection of pre-opfibrations and opfibrations along object-injective equivalences under standard Lean axioms.

**Main declarations**

- **Arrow functors and codomain cartesian morphisms**: `natTransToArrow`, `arrowRightFunc_isCartesian_iff_isPullback`, `isCartesianNatTrans_iff_arrowRightFunc_isCartesian`, `isCocartesianFunctor_mapArrow_rightFunc`, `mapArrow_arrowRightFunc_isCocartesian_iff_of_equivalence`, and `mapArrow_arrowRightFunc_isCartesian_iff_of_equivalence`.
- **Opfibration pushforwards and equivalence reflection**: `isPreOpfibered_pushforward_cartesianTrans`, `pushforwardCartesianSquareIso`, `pushforwardCartesianSquareIso_isHomLift`, `isCocartesian_comp_injObj_iff`, `isPreOpfibered_comp_equiv_of_injective`, and `isOpfibered_comp_equiv_of_injective`.

**Literature-linked results**

- *theorem, close match* — Proved theorems and structural properties for codomain Cartesian lifts in arrow categories, pre-opfibered pushforward comparisons, and opfibration equivalence transport. (14 declarations; Vistoli 2004; Leinster 2004; Artin, Grothendieck & Verdier 1972)

**Sources**: [Vistoli 2004](https://doi.org/10.48550/arxiv.math/0412512), *Notes on Grothendieck topologies, fibered categories and descent theory*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Leinster 2004](https://doi.org/10.1017/cbo9780511525896), *Higher Operads, Higher Categories*


### Comma Projections, the Chevalley Criterion, and Comprehensive Factorization

`PaperLib.CategoryTheory.FiberedCategory.ComprehensiveFactorization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/ComprehensiveFactorization.lean) · 67 public theorems · 16 definitions · 1,108 lines

This module establishes three foundational results in 1-categorical fibered category theory. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Comma.liftFst`, `CategoryTheory.Comma.liftSnd`: canonical cartesian and cocartesian lifts along the comma projections `Comma.fst` and `Comma.snd`.
- `CategoryTheory.Arrow.toCommaRight`, `CategoryTheory.Arrow.toCommaLeft`, `CategoryTheory.Comma.IsBaseTargetAligned`: Chevalley comparison functors from `Arrow E` and the strict base-target alignment predicate on adjunction counits.
- `CategoryTheory.Functor.comprehensiveOpfibPresheaf`, `CategoryTheory.Functor.comprehensiveOpfibUnit`, `CategoryTheory.Functor.toComprehensiveOpfib`, `CategoryTheory.Functor.comprehensiveOpfibProj`, `CategoryTheory.Functor.costructuredArrowToComprehensiveOpfibEquiv`: Street–Walters copresheaf, Kan-extension unit, initial + discrete-opfibration factorization, and slice component equivalence.
- `CategoryTheory.Functor.comprehensiveFibPresheaf`, `CategoryTheory.Functor.toComprehensiveFib`, `CategoryTheory.Functor.comprehensiveFibProj`, `CategoryTheory.Functor.structuredArrowToComprehensiveFibEquiv`: dual presheaf, final + discrete-fibration factorization, and coslice component equivalence.

**Main results**

- `CategoryTheory.Comma.isStronglyCartesian_liftFst`, `CategoryTheory.Comma.instIsFiberedFst`, `CategoryTheory.Comma.isDiscreteFibration_fst_of_eqToHom`, `CategoryTheory.Comma.instIsDiscreteFibrationFstDiscrete`, `CategoryTheory.CostructuredArrow.instIsDiscreteFibrationProj`, `CategoryTheory.Comma.isStronglyCocartesian_liftSnd`, `CategoryTheory.Comma.instIsOpfiberedSnd`, `CategoryTheory.Comma.isDiscreteOpfibration_snd_of_eqToHom`, `CategoryTheory.Comma.instIsDiscreteOpfibrationSndDiscrete`, `CategoryTheory.StructuredArrow.instIsDiscreteOpfibrationProj`: Grothendieck and discrete (op)fibration structures on comma and (co)structured-arrow projections.
- `CategoryTheory.Comma.IsBaseTargetAligned.isIso`, `CategoryTheory.Functor.isFibered_of_isBaseTargetAligned`, `CategoryTheory.Functor.isFibered_iff_adjunction_toCommaRight`, `CategoryTheory.exists_isDiscreteFibration_not_adjunction_toCommaLeft`, `CategoryTheory.exists_equivalence_toCommaRight_not_isPreFibered`: Chevalley's comma-adjunction characterization of Grothendieck fibrations and its orientation/alignment sharpness witnesses.
- `CategoryTheory.Functor.isDiscreteFibration_op_iff_isDiscreteOpfibration`, `CategoryTheory.Functor.isDiscreteOpfibration_op_iff_isDiscreteFibration`, `CategoryTheory.Functor.isDiscreteFibration_leftOp_iff_isDiscreteOpfibration`, `CategoryTheory.Functor.isDiscreteOpfibration_leftOp_iff_isDiscreteFibration`, `CategoryTheory.Functor.isDiscreteFibration_rightOp_iff_isDiscreteOpfibration`, `CategoryTheory.Functor.isDiscreteOpfibration_rightOp_iff_isDiscreteFibration`: opposite-duality swaps between discrete fibrations and discrete opfibrations.
- `CategoryTheory.Functor.instIsLeftKanExtensionComprehensiveOpfibPresheaf`, `CategoryTheory.Functor.toComprehensiveOpfib_comp_proj`, `CategoryTheory.Functor.instInitialToComprehensiveOpfib`, `CategoryTheory.Functor.exists_comprehensive_opfibration_factorization`, `CategoryTheory.Functor.toComprehensiveFib_comp_proj`, `CategoryTheory.Functor.instFinalToComprehensiveFib`, `CategoryTheory.Functor.exists_comprehensive_fibration_factorization`: left Kan extension universal property and both Street–Walters comprehensive factorization theorems.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; Riehl 2017, *Category theory in context*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Two-Sided Discrete Fibrations and Profunctors

`PaperLib.CategoryTheory.FiberedCategory.DiscreteBifibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/DiscreteBifibration.lean) · 84 public theorems · 34 definitions · 1,239 lines

Bénabou's theory of two-sided discrete fibrations and the equivalence of categories between profunctors `Profunctor.{max u₁ u₂ w} C D` and two-sided discrete fibrations `TwoSidedDiscreteFibration.{w} C D` (Bénabou 2000; Loregian--Riehl 2020):

1. **Two-sided discrete fibration spans (`CategoryTheory.IsTwoSidedDiscreteFibration`)**: unique `right`-vertical left-lifts, unique `left`-vertical right-lifts, and canonical factorization, yielding chosen lifts, joint faithfulness, discrete fibers (`Fiber`), covariant/contravariant transport (`pushLeft`, `pullRight`), interchange, and the induced profunctor `toProfunctor`.
2. **Category of sections (`CategoryTheory.Profunctor.Sections`)**: elements `(c, d, x ∈ P(c, d))`, projections `leftProj`/`rightProj`, `IsTwoSidedDiscreteFibration` instance, `map`, `liftSpan`, and `functor_ext`.
3. **Equivalence of categories (`CategoryTheory.TwoSidedDiscreteFibration`)**: bundled category with strict projection-commuting functors, `ofProfunctor`, `toProfunctor`, `unitIso`, `counitIso`, and `equivProfunctor`.
4. **Examples and independence results**: arrow-category realization `ofId`, nontriviality over `ULift (Fin 2)`, non-uniqueness on `Type u`, and a five-object poset showing independence of the factorization axiom from both unique-lifting axioms.

**Main declarations**

- `CategoryTheory.IsTwoSidedDiscreteFibration`, `isTwoSidedDiscreteFibration_iff`, `IsTwoSidedDiscreteFibration.of_exists_unique`, `leftLiftObj`, `leftLiftHom`, `rightLiftObj`, `rightLiftHom`, `leftLiftObj_map_eq_rightLiftObj_map`, `leftLiftHom_comp_rightLiftHom`, `hom_ext_of_map_eq`, `Fiber`, `pushLeft`, `pullRight`, `pushLeft_pullRight`, `toProfunctor`.
- `CategoryTheory.Profunctor.Sections`, `leftProj`, `rightProj`, `instIsTwoSidedDiscreteFibration`, `map`, `liftSpan`, `functor_ext`.
- `CategoryTheory.TwoSidedDiscreteFibration`, `Hom`, `Hom.ext_obj`, `ofProfunctor`, `toProfunctor`, `unitIso`, `counitIso`, `equivProfunctor`, `ofId`, `exists_nontrivial_ofId`.
- `CategoryTheory.IsTwoSidedDiscreteFibration.not_of_const_type`, `CategoryTheory.IsTwoSidedDiscreteFibration.exists_uniqueLifts_not_isTwoSidedDiscreteFibration`.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Street 1974](https://doi.org/10.1007/bfb0063102), *Fibrations and Yoneda's lemma in a 2-category*; [Street 1980](https://openalex.org/W823132808), *Fibrations in bicategories*; [Loregian & Riehl 2020](https://doi.org/10.1016/j.exmath.2019.02.004), *Categorical notions of fibration*; [Bénabou 2000](https://openalex.org/W2739617554), *Distributors at Work*


### Discrete Fibrations, Strict Functor Pullbacks, and Cartesian Subcategories

`PaperLib.CategoryTheory.FiberedCategory.DiscreteFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/DiscreteFibration.lean) · 61 public theorems · 17 definitions · 872 lines

This module develops functor-level discrete fibrations (`CategoryTheory.Functor.IsDiscreteFibration`) in the contravariant Grothendieck fibration convention where lifts have prescribed codomain, strict categorical pullbacks of functors (`CategoryTheory.Functor.PullbackCat`), cartesian functors (`CategoryTheory.Functor.IsCartesianFunctor`), and wide subcategories of strongly cartesian morphisms (`CategoryTheory.Functor.CartesianSubcat`), with `[Nontrivial]` witnesses.

**Main declarations**

- `CategoryTheory.Functor.IsDiscreteFibration`: functor-level discrete fibrations (`∃!` lifted domain object and morphism over any base morphism with prescribed codomain), with chosen lifts `IsDiscreteFibration.liftObj` and `IsDiscreteFibration.liftHom`.
- `CategoryTheory.Functor.IsDiscreteFibration.instFaithful`, `CategoryTheory.Functor.IsDiscreteFibration.fiber_isIso`, `CategoryTheory.Functor.IsDiscreteFibration.fiber_hom_eq_eqToHom`, `CategoryTheory.Functor.IsDiscreteFibration.instIsStronglyCartesian`, `CategoryTheory.Functor.IsDiscreteFibration.instReflectsIsomorphisms`, `CategoryTheory.Functor.IsDiscreteFibration.instIsFibered`, `CategoryTheory.Functor.isDiscreteFibration_iff_isFibered_and_vertical_eq`, `CategoryTheory.Functor.isDiscreteFibration_iff_isPreFibered_and_fiber_hom_eq`: faithfulness, fiber discreteness, strong cartesianness, isomorphism reflection, and Grothendieck and prefibered-discrete characterizations.
- `CategoryTheory.Functor.PullbackCat`: strict categorical pullback of `p : 𝒳 ⥤ 𝒮` along `F : 𝒯 ⥤ 𝒮`, projections, universal lift, functor equivalence `PullbackCat.functorEquiv`, functoriality, and pullback stability of `CategoryTheory.Functor.IsDiscreteFibration`.
- `CategoryTheory.Functor.IsCartesianFunctor`, `CategoryTheory.Functor.CartesianSubcat`: cartesian functors and the wide subcategory of strongly `p`-cartesian morphisms, with functoriality.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Displayed Categories, Total Categories, and Displayed Functors

`PaperLib.CategoryTheory.FiberedCategory.DisplayedCategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/DisplayedCategory.lean) · 22 public theorems · 12 definitions · 421 lines

This module formalizes displayed categories, total categories, full displayed subcategories, and displayed functors in the sense of Ahrens and Lumsdaine (*Displayed Categories*, LMCS 2019).

**Main declarations**

- `CategoryTheory.DisplayedCategory`: displayed categories over a base category `C`.
- `CategoryTheory.DisplayedCategory.TotalCategory`, `CategoryTheory.DisplayedCategory.TotalHom`, `CategoryTheory.DisplayedCategory.instCategoryTotalCategory`, `CategoryTheory.DisplayedCategory.totalForget`: total category `∫ D`, its category structure, and its forgetful projection functor `∫ D ⥤ C`.
- `CategoryTheory.DisplayedCategory.FullSub`, `CategoryTheory.DisplayedCategory.fullSubOverBase`: full displayed subcategories cut out by predicates on displayed objects or base objects.
- `CategoryTheory.DisplayedFunctor`, `CategoryTheory.DisplayedFunctor.id`, `CategoryTheory.DisplayedFunctor.comp`, `CategoryTheory.DisplayedFunctor.totalFunctor`: displayed functors over a base functor `F : C₁ ⥤ C₂` and their induced total functors.
- `CategoryTheory.DisplayedCategory.displayedPointed`, `CategoryTheory.DisplayedCategory.instNontrivialTotalCategoryDisplayedPointed`, `CategoryTheory.DisplayedCategory.instNontrivialTotalCategoryFullSubOverBaseNonempty`: non-degenerate witnesses over `Type u`.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Ahrens & Lumsdaine 2019](https://doi.org/10.23638/lmcs-15(1:20)2019), *Displayed Categories*


### Rigid Skeletal Categories and Fiberwise Rigid Skeletal Displayed Categories

`PaperLib.CategoryTheory.FiberedCategory.DisplayedUnivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/DisplayedUnivalence.lean) · 22 public theorems · 10 definitions · 470 lines

This module develops *rigid skeletal* (also called *gaunt*) categories and *fiberwise rigid skeletal* displayed categories in Lean 4, together with displayed isomorphisms (`IsoDisp`), the decomposition equivalence for isomorphisms in total categories (`totalIsoEquiv`), the total-category criterion, a displayed Structure Identity Principle (`isRigidSkeletalDisp_of_sip`), and preservation under full displayed subcategories. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `PaperLib.CategoryTheory.IsRigidSkeletal`: rigid skeletal (gaunt) categories, where `eqToIso : (x = y) → (x ≅ y)` is bijective for all objects `x, y : C`.
- `PaperLib.CategoryTheory.DisplayedCategory.IsoDisp`, `PaperLib.CategoryTheory.DisplayedCategory.IsoDisp.refl`, `PaperLib.CategoryTheory.DisplayedCategory.IsoDisp.symm`, `PaperLib.CategoryTheory.DisplayedCategory.IsoDisp.trans`: displayed isomorphisms over a base isomorphism together with their identity, inverse, and composition.
- `PaperLib.CategoryTheory.DisplayedCategory.idToIsoDisp`, `PaperLib.CategoryTheory.DisplayedCategory.IsRigidSkeletalDisp`: transport of fiber equalities to displayed isomorphisms over `Iso.refl x` and fiberwise rigid skeletality for displayed categories.
- `PaperLib.CategoryTheory.DisplayedCategory.totalIsoToSigma`, `PaperLib.CategoryTheory.DisplayedCategory.sigmaToTotalIso`, `PaperLib.CategoryTheory.DisplayedCategory.totalIsoEquiv`: canonical equivalence decomposing total isomorphisms `X ≅ Y` in `D.TotalCategory` into base and displayed isomorphisms.

**Main results**

- `PaperLib.CategoryTheory.IsRigidSkeletal.eq_of_iso`, `PaperLib.CategoryTheory.IsRigidSkeletal.subsingleton_iso`, `PaperLib.CategoryTheory.IsRigidSkeletal.skeletal`, `PaperLib.CategoryTheory.isRigidSkeletal_iff_skeletal_and_subsingleton_iso`, `PaperLib.CategoryTheory.isRigidSkeletal_iff_of_thin`, `PaperLib.CategoryTheory.isRigidSkeletal_of_partialOrder`: characterization of rigid skeletal categories as skeletal categories with subsingleton isomorphism types, specialization to thin categories, and rigid skeletality of partial orders.
- `PaperLib.CategoryTheory.DisplayedCategory.isRigidSkeletal_totalCategory`, `PaperLib.CategoryTheory.DisplayedCategory.isRigidSkeletalDisp_of_isRigidSkeletal_totalCategory`: rigid skeletality of `D.TotalCategory` from rigid skeletality of `C` and fiberwise rigid skeletality of `D`, and the converse implication for `D`.
- `PaperLib.CategoryTheory.DisplayedCategory.isRigidSkeletalDisp_of_sip`, `PaperLib.CategoryTheory.DisplayedCategory.isRigidSkeletalDisp_fullSub`, `PaperLib.CategoryTheory.DisplayedCategory.isRigidSkeletalDisp_fullSubOverBase`, `PaperLib.CategoryTheory.DisplayedCategory.isRigidSkeletal_totalCategory_fullSubOverBase`: the fiberwise rigid skeletal Structure Identity Principle and preservation under full displayed subcategories.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Riehl & Verity 2022](https://doi.org/10.1017/9781108936880), *Elements of $\infty$-Category Theory*; [Ahrens & Lumsdaine 2019](https://doi.org/10.23638/lmcs-15(1:20)2019), *Displayed Categories*; [Ahrens, Kapulkin & Shulman 2015](https://doi.org/10.1017/s0960129514000486), *Univalent categories and the Rezk completion*


### Externalization of Internal Categories

`PaperLib.CategoryTheory.FiberedCategory.Externalization` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/Externalization.lean) · 35 public theorems · 15 definitions · 776 lines

This module constructs the indexed-category externalization `CategoryTheory.InternalCategory.Externalization` of an internal category `E : InternalCategory 𝒮` in an ambient category `𝒮`, establishes its canonical split cleavage, characterizes strongly cartesian morphisms, constructs its generic object `Externalization.genericObj E` admitting a strongly cartesian lift from every object, and establishes a `BasedEquivalence` over `Type u` between `Externalization.extProj (InternalCategory.ofSmallCategory C)` and `Fam.famProj.{u} C`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.InternalCategory.InternalFiber`, `CategoryTheory.InternalCategory.InternalFiber.InternalFiberHom`, `CategoryTheory.InternalCategory.InternalFiber.instCategory`: fiber categories over `I : 𝒮` of generalized objects `I ⟶ E.obj` and generalized morphisms `I ⟶ E.mor`.
- `CategoryTheory.InternalCategory.InternalFiber.internalIsoMk`, `CategoryTheory.InternalCategory.InternalFiber.internalReindex`: isomorphism constructor and precomposition reindexing functors `InternalFiber E I ⥤ InternalFiber E J`.
- `CategoryTheory.InternalCategory.extIndexedCat`: strict contravariant indexed category `𝒮ᵒᵖ ⥤ Cat.{v, v}` associated to `E`.
- `CategoryTheory.InternalCategory.Externalization`, `CategoryTheory.InternalCategory.Externalization.extProj`, `CategoryTheory.InternalCategory.Externalization.extCanonicalCleavage`: externalization total category `IndexedBundle E.extIndexedCat`, forgetful projection, and canonical split cleavage.
- `CategoryTheory.InternalCategory.Externalization.genericObj`, `CategoryTheory.InternalCategory.Externalization.genericLift`: generic object `⟨E.obj, ⟨𝟙 E.obj⟩⟩` and canonical lift from any object in `Externalization E`.
- `CategoryTheory.InternalCategory.Externalization.famEquivFunctor`, `CategoryTheory.InternalCategory.Externalization.famEquivInverse`, `CategoryTheory.InternalCategory.Externalization.famEquiv`: based equivalence over `Type u` between `Externalization.extProj (InternalCategory.ofSmallCategory C)` and `Fam.famProj.{u} C`.

**Main results**

- `CategoryTheory.InternalCategory.InternalFiber.internalReindex_id`, `CategoryTheory.InternalCategory.InternalFiber.internalReindex_comp`: strict contravariant functoriality of fiberwise reindexing.
- `CategoryTheory.InternalCategory.Externalization.instIsSplitCleavageExtCanonicalCleavage`, `CategoryTheory.InternalCategory.Externalization.instIsFiberedExtProj`: split cleavage and Grothendieck fibration instances for `Externalization.extProj E`.
- `CategoryTheory.InternalCategory.Externalization.id_fiber_val`, `CategoryTheory.InternalCategory.Externalization.fiber_tgt_eq`, `CategoryTheory.InternalCategory.Externalization.comp_fiber_val`, `CategoryTheory.InternalCategory.Externalization.comp_cartesianLift_fiber_val`: coordinate formulas for identity, target compatibility, composition, and cartesian lifts in `Externalization E`.
- `CategoryTheory.InternalCategory.Externalization.isStronglyCartesian_iff`: characterization of strongly `extProj E`-cartesian morphisms as hom-lifts with invertible fiber component.
- `CategoryTheory.InternalCategory.Externalization.genericLift_isStronglyCartesian`: every object of `Externalization E` admits a strongly cartesian lift into `Externalization.genericObj E`.
- `CategoryTheory.InternalCategory.Externalization.famEquiv_functor`, `CategoryTheory.InternalCategory.Externalization.famEquiv_inverse`: functorial components of the based equivalence with the family fibration `Fam.famProj.{u} C`.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Bénabou 1985](https://doi.org/10.2307/2273784), *Fibered categories and the foundations of naive category theory*


### The Family Fibration and Products via Reindexing Adjoints

`PaperLib.CategoryTheory.FiberedCategory.FamilyFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/FamilyFibration.lean) · 55 public theorems · 21 definitions · 1,334 lines

This module constructs the category of indexed families `CategoryTheory.Fam C` ($\mathbf{Fam}(\mathscr{C})$) over a category `C` together with its base projection `CategoryTheory.Fam.famProj : Fam.{w} C ⥤ Type w`, identifies its fiber categories both with functor categories `I → C` (`CategoryTheory.Fam.famFiberEquiv`) and with strict functor pullbacks along `Functor.fromPUnit` (`CategoryTheory.Fam.fiberEquivPullbackCat`), develops fiber reindexing (`CategoryTheory.Fam.famReindex`, `CategoryTheory.Fam.famFiberReindex`), characterizes strongly cartesian and cartesian morphisms in `Fam C` as families whose fiber components are isomorphisms (`CategoryTheory.Fam.isStronglyCartesian_iff`, `CategoryTheory.Fam.isCartesian_iff`) to establish `CategoryTheory.Fam.instIsFiberedFamProj`, characterizes the existence of `w`-indexed products in `C` via right adjoints to `Fam.famReindex C Prod.fst` satisfying the Beck–Chevalley condition (`CategoryTheory.Fam.hasProducts_iff_isLeftAdjoint_and_beckChevalley`, `CategoryTheory.Fam.hasProducts_iff_exists_rightAdjoint_and_beckChevalley`), proves the converse to the codomain fibration theorem for `Arrow.rightFunc` (`CategoryTheory.Arrow.isPreFibered_rightFunc_iff_hasPullbacks`, `CategoryTheory.Arrow.isFibered_rightFunc_iff_hasPullbacks`), and provides `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `CategoryTheory.Fam`, `CategoryTheory.Fam.FamHom`, `CategoryTheory.Fam.instCategoryFam`, `CategoryTheory.Fam.famProj`: the category of `Type w`-indexed families of objects of `C` and its base projection to `Type w`.
- `CategoryTheory.Fam.famFiberEquiv`, `CategoryTheory.Fam.fiberEquivPullbackCat`, `CategoryTheory.Fam.famReindex`, `CategoryTheory.Fam.famFiberReindex`: fiber equivalences with `I → C` and `Functor.PullbackCat (Fam.famProj C) (Functor.fromPUnit I)`, and reindexing functors.
- `CategoryTheory.Fam.isStronglyCartesian_iff`, `CategoryTheory.Fam.instIsFiberedFamProj`, `CategoryTheory.Fam.isCartesian_iff`: characterization of (strongly) cartesian morphisms in `Fam C` by pointwise invertibility of fiber components, and Grothendieck fibration structure on `Fam.famProj C`.
- `CategoryTheory.Fam.famBeckChevalleyMate`, `CategoryTheory.Fam.hasProducts_iff_isLeftAdjoint_and_beckChevalley`, `CategoryTheory.Fam.hasProducts_iff_exists_rightAdjoint_and_beckChevalley`: canonical Beck–Chevalley mate and equivalence between `Limits.HasProducts.{w} C` and right adjoints to projection reindexing satisfying Beck–Chevalley.
- `CategoryTheory.Arrow.isPreFibered_rightFunc_iff_hasPullbacks`, `CategoryTheory.Arrow.isFibered_rightFunc_iff_hasPullbacks`, `CategoryTheory.IsPullback.yoneda_iff`, `CategoryTheory.IsPullback.iff_forall_coyoneda`, `CategoryTheory.IsPullback.presheaf_iff_app`: equivalence between `(Arrow.rightFunc : Arrow C ⥤ C)` being (pre)fibered and `C` having all pullbacks, together with Yoneda and pointwise presheaf pullback characterizations.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Bénabou 1985](https://doi.org/10.2307/2273784), *Fibered categories and the foundations of naive category theory*


### Fibred Notions of Structure and Right Lifting Algebras

`PaperLib.CategoryTheory.FiberedCategory.FibredStructure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/FibredStructure.lean) · 29 public theorems · 11 definitions · 704 lines

This module develops Swan–Shulman fibred notions of structure over arrow categories (`CategoryTheory.FibredStructure.CreatesCartesianLifts`, `CategoryTheory.FibredStructure.IsFibredNotionOfStructure`), characterizes creation of cartesian lifts via discrete fibrations over `CategoryTheory.ArrowCart` (categories of stably structured fibrations), and constructs the canonical fibred notion of structure arising from categories of right lifting algebras (`CategoryTheory.Arrow.RightLiftingAlgebra`) against an indexed family of arrows, together with `[Nontrivial]` positive and negative witnesses.

**Main declarations**

- `CategoryTheory.FibredStructure.CreatesCartesianLifts`, `CategoryTheory.FibredStructure.IsFibredNotionOfStructure`: creation of strongly cartesian lifts over pullback squares in `Arrow C` and Swan's fibred notions of structure over `Arrow C`.
- `CategoryTheory.FibredStructure.restrictToArrowCart`, `CategoryTheory.FibredStructure.isDiscreteFibration_restrictToArrowCart_iff`, `CategoryTheory.FibredStructure.isFibredNotionOfStructure_iff_restrictToArrowCart`, `FibredStructure.IsFibredNotionOfStructure.isDiscreteFibration_restrictToArrowCart`: restriction of a cartesian functor `u : ℱ ⥤ Arrow C` to `CartesianSubcat (u ⋙ Arrow.rightFunc)` landing in `ArrowCart C`, and equivalence between creation of cartesian lifts and being a discrete fibration over `ArrowCart C`.
- `CategoryTheory.Arrow.RightLiftingAlgebra`, `CategoryTheory.Arrow.RightLiftingAlgebra.forget`, `CategoryTheory.Arrow.RightLiftingAlgebra.isCartesian_forget_iff_isPullback`, `CategoryTheory.Arrow.RightLiftingAlgebra.isFibredNotionOfStructure_forget`: category of structured right lifting data (algebraic `I`-injectives) against `I : ι → Arrow C`, pullback characterization of cartesian morphisms, and proof that `forget I` is a fibred notion of structure when `C` has pullbacks.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Quillen 1967](https://doi.org/10.1007/bfb0097438), *Homotopical Algebra*; [Garner 2009](https://doi.org/10.1007/s10485-008-9137-4), *Understanding the Small Object Argument*; [Bourke & Garner 2016](https://doi.org/10.1016/j.jpaa.2015.06.002), *Algebraic weak factorisation systems I: Accessible AWFS*; [Bénabou 1985](https://doi.org/10.2307/2273784), *Fibered categories and the foundations of naive category theory*


### Pointwise Opposite Indexed Categories and Generalized Lenses

`PaperLib.CategoryTheory.FiberedCategory.GeneralizedLens` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/GeneralizedLens.lean) · 14 public theorems · 9 definitions · 362 lines

For a strict contravariant indexed category `Bun : Cᵒᵖ ⥤ Cat`, this module defines the pointwise opposite indexed category `Functor.pointwiseOp Bun` via `CategoryTheory.Cat.opFunctor`, establishes double-opposite involutivity (`PaperLib.CategoryTheory.Functor.pointwiseOpPointwiseOpIso`) and compatibility with pointwise products (`PaperLib.CategoryTheory.indexedCatProdPointwiseOpIso`), constructs Spivak's category `PaperLib.CategoryTheory.GeneralizedLens Bun` of generalized `Bun`-lenses with its forward projection `PaperLib.CategoryTheory.GeneralizedLens.forget`, and proves its canonical equivalence over `C` with `PaperLib.CategoryTheory.IndexedBundle` applied to `Functor.pointwiseOp Bun`, together with nontrivial lens existence witnesses.

**Main definitions**

- `PaperLib.CategoryTheory.Functor.pointwiseOp`: pointwise opposite indexed category $\mathsf{Bun}^{\mathrm{op}} := \mathsf{Bun} \gg (-)^{\mathrm{op}}$.
- `PaperLib.CategoryTheory.Functor.pointwiseOpPointwiseOpIso`, `PaperLib.CategoryTheory.indexedCatProdPointwiseOpIso`: double-opposite natural isomorphism $(\mathsf{Bun}^{\mathrm{op}})^{\mathrm{op}} \cong \mathsf{Bun}$ and product compatibility $(\mathsf{Bun}_1 \times \mathsf{Bun}_2)^{\mathrm{op}} \cong \mathsf{Bun}_1^{\mathrm{op}} \times \mathsf{Bun}_2^{\mathrm{op}}$.
- `PaperLib.CategoryTheory.GeneralizedLens`, `PaperLib.CategoryTheory.GeneralizedLens.Hom`, `PaperLib.CategoryTheory.GeneralizedLens.instCategoryStruct`, `PaperLib.CategoryTheory.GeneralizedLens.instCategory`, `PaperLib.CategoryTheory.GeneralizedLens.forget`: category $\mathbf{Lens}_{\mathsf{Bun}}$ of generalized $\mathsf{Bun}$-lenses and its forward projection functor to `C`.
- `PaperLib.CategoryTheory.GeneralizedLens.toBundleOp`, `PaperLib.CategoryTheory.GeneralizedLens.fromBundleOp`, `PaperLib.CategoryTheory.GeneralizedLens.bundleOpEquiv`: canonical equivalence of categories $\mathbf{Lens}_{\mathsf{Bun}} \simeq \int \mathsf{Bun}^{\mathrm{op}}$.

**Main results**

- `PaperLib.CategoryTheory.GeneralizedLens.hom_ext`, `PaperLib.CategoryTheory.GeneralizedLens.hom_passback_eq_of_eq`, `PaperLib.CategoryTheory.GeneralizedLens.hom_ext_iff`: extensionality and morphism equality characterizations in `PaperLib.CategoryTheory.GeneralizedLens`.
- `PaperLib.CategoryTheory.GeneralizedLens.toBundleOp_comp_fromBundleOp`, `PaperLib.CategoryTheory.GeneralizedLens.fromBundleOp_comp_toBundleOp`, `PaperLib.CategoryTheory.GeneralizedLens.toBundleOp_comp_forget`, `PaperLib.CategoryTheory.GeneralizedLens.fromBundleOp_comp_forget`: strict mutual-inverse identities and commutativity with base projections to `C`.
- `PaperLib.CategoryTheory.GeneralizedLens.exists_nontrivial_distinct_passback_and_nonid_base`: existence of distinct parallel lenses sharing a common forward pass as well as lenses with non-identity forward passes.

**Sources**: [Kashiwara & Schapira 2006](https://doi.org/10.1007/3-540-27950-4), *Categories and Sheaves*; [Ahrens & Lumsdaine 2019](https://doi.org/10.23638/lmcs-15(1:20)2019), *Displayed Categories*


### Categories of Contravariant Indexed Bundles

`PaperLib.CategoryTheory.FiberedCategory.IndexedBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/IndexedBundle.lean) · 48 public theorems · 20 definitions · 956 lines

For a strict contravariant indexed category `Bun : Cᵒᵖ ⥤ Cat`, this module constructs the total bundle category `CategoryTheory.IndexedBundle Bun` ($\int \mathsf{Bun}$) and its base projection `CategoryTheory.IndexedBundle.forget`, proves its equivalence over `C` with `CategoryTheory.Pseudofunctor.CoGrothendieck Bun.toPseudofunctor'`, develops strict and dependent sections together with pointwise products (`CategoryTheory.indexedCatProd`), and establishes the Grothendieck fibration structure, vertical/cartesian factorization, and pullback criteria in `IndexedBundle Bun`.

**Main declarations**

- `CategoryTheory.IndexedBundle`, `CategoryTheory.IndexedBundle.forget`, `CategoryTheory.IndexedBundle.coGrothendieckEquiv`: total category $\int \mathsf{Bun}$, base projection to `C`, and equivalence with `Pseudofunctor.CoGrothendieck Bun.toPseudofunctor'`.
- `CategoryTheory.IndexedBundle.IsSection`, `CategoryTheory.IndexedBundle.DepSection`, `CategoryTheory.Cat.prodFunctor`, `CategoryTheory.indexedCatProd`, `CategoryTheory.IndexedBundle.prodFst`, `CategoryTheory.IndexedBundle.prodSnd`, `CategoryTheory.IndexedBundle.DepSection.prod`, `CategoryTheory.IndexedBundle.sectionProd`: strict sections, dependent sections, pointwise products, projections, and section pairing.
- `CategoryTheory.IndexedBundle.IsVertical`, `CategoryTheory.IndexedBundle.IsCartesianHom`, `CategoryTheory.IndexedBundle.verticalHom`, `CategoryTheory.IndexedBundle.cartesianLift`, `CategoryTheory.IndexedBundle.factorize_vertical_cartesian`, `CategoryTheory.IndexedBundle.instIsFiberedForget`: vertical/cartesian morphisms, canonical factorization, Grothendieck fibration structure, and pullback squares.

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Strict 2-Categories of Internal Categories and Internal Groupoids

`PaperLib.CategoryTheory.FiberedCategory.InternalBicategory` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/InternalBicategory.lean) · 56 public theorems · 21 definitions · 1,433 lines

This module builds the strict 2-categorical infrastructure for internal categories and internal groupoids in an ambient category `S`: internal natural transformations with vertical composition, whiskering, and interchange; the strict `Bicategory` instances on `InternalCategory S` and `InternalGroupoid S` together with `LocallySmall`/`EssentiallySmall` hom-categories when `S` is locally small; invertibility of all 2-morphisms between internal groupoids; strict pullbacks in `InternalCategory S` and `InternalGroupoid S` preserving representable full faithfulness; singleton pretopologies on `S` and the induced cover classes; and concrete nontrivial witnesses in `Type`.

**Main declarations**

- `CategoryTheory.InternalNatTrans`, `CategoryTheory.InternalNatTrans.id`, `CategoryTheory.InternalNatTrans.vcomp`, `CategoryTheory.InternalNatTrans.whiskerLeft`, `CategoryTheory.InternalNatTrans.whiskerRight`: internal natural transformations between internal functors, vertical composition, left/right whiskering, and interchange laws.
- `CategoryTheory.instBicategoryInternalCategory`, `CategoryTheory.instStrictBicategoryInternalCategory`, `CategoryTheory.small_internalFunctor`, `CategoryTheory.small_internalNatTrans`, `CategoryTheory.locallySmall_hom_internalCategory`, `CategoryTheory.essentiallySmall_hom_internalCategory`: the strict 2-category of internal categories and smallness of its hom-categories when the ambient category is locally small.
- `CategoryTheory.InternalGroupoid`, `CategoryTheory.instBicategoryInternalGroupoid`, `CategoryTheory.instStrictBicategoryInternalGroupoid`, `CategoryTheory.isIso_internalNatTrans_groupoid`, `CategoryTheory.locallySmall_hom_internalGroupoid`, `CategoryTheory.essentiallySmall_hom_internalGroupoid`: internal groupoids, their strict (2,1)-category structure, and smallness of hom-categories.
- `CategoryTheory.InternalCategory.pullback`, `CategoryTheory.InternalCategory.pullbackFst`, `CategoryTheory.InternalCategory.pullbackSnd`, `CategoryTheory.InternalCategory.pullback_condition`, `CategoryTheory.InternalCategory.pullbackSnd_postcomp_fullyFaithful`, and the corresponding `CategoryTheory.InternalGroupoid.pullback*` declarations: strict pullbacks of internal categories and internal groupoids and pullback stability of representably fully faithful 1-morphisms.
- `CategoryTheory.IsSingletonPretopology`, `CategoryTheory.internalCover`, `CategoryTheory.internalGroupoidCover`: singleton pretopologies on a 1-category and closure of the induced internal cover classes under identities, composition, and strict pullbacks.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Street 1980](https://doi.org/10.1090/s0002-9947-1980-0558176-3), *Cosmoi of Internal Categories*


### The Category of Internal Categories, Degeneracies, Adjunctions, and Base Change

`PaperLib.CategoryTheory.FiberedCategory.InternalCategory.Basic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/InternalCategory/Basic.lean) · 48 public theorems · 14 definitions · 917 lines

This module organizes internal categories and internal functors in an ambient category `C` into a category `InternalCategory C`, develops the functorial action on composable pairs and the `2`-truncated simplicial degeneracy structure, characterizes categorical isomorphisms in `InternalCategory C`, establishes the discrete--object adjunction, constructs pushforward functors along pullback-preserving functors, and separates non-discrete internal categories from discrete ones.

**Main definitions**

- `PaperLib.CategoryTheory.InternalCategory.instCategory`: category instance on `InternalCategory C` with `InternalFunctor` morphisms.
- `PaperLib.CategoryTheory.InternalFunctor.map₂`: induced composable-pair morphism `E.compDom ⟶ B.compDom`.
- `PaperLib.CategoryTheory.InternalCategory.degenZero`, `PaperLib.CategoryTheory.InternalCategory.degenOne`: degree-`1` simplicial degeneracies $s^1_0, s^1_1 : E_1 \to E_2$.
- `PaperLib.CategoryTheory.InternalCategory.isoMk`, `PaperLib.CategoryTheory.InternalCategory.isoOfComponents`: constructors for categorical isomorphisms in `InternalCategory C`.
- `PaperLib.CategoryTheory.InternalCategory.objFunctor`, `PaperLib.CategoryTheory.InternalCategory.morFunctor`, `PaperLib.CategoryTheory.InternalCategory.compDomFunctor`, `PaperLib.CategoryTheory.InternalCategory.discreteFunctor`, `PaperLib.CategoryTheory.InternalCategory.discreteFunctorFullyFaithful`, `PaperLib.CategoryTheory.InternalCategory.discreteObjAdj`: forgetful functors, full and faithful discrete embedding, and the adjunction `discreteFunctor C ⊣ objFunctor C`.
- `PaperLib.CategoryTheory.Functor.mapInternalCategoryObj`, `PaperLib.CategoryTheory.Functor.mapInternalFunctor`, `PaperLib.CategoryTheory.Functor.mapInternalCategory`: pushforward of internal categories and internal functors along pullback-preserving functors.

**Main results**

- `PaperLib.CategoryTheory.InternalCategory.hom_ext`, `PaperLib.CategoryTheory.InternalFunctor.map₂_compMor`, `PaperLib.CategoryTheory.InternalFunctor.map₂_id`, `PaperLib.CategoryTheory.InternalFunctor.map₂_comp`: extensionality and functoriality on composable pairs.
- `PaperLib.CategoryTheory.InternalCategory.degenZero_compMor`, `PaperLib.CategoryTheory.InternalCategory.degenOne_compMor`, `PaperLib.CategoryTheory.InternalCategory.idMor_degenZero_eq_idMor_degenOne`, `PaperLib.CategoryTheory.InternalCategory.map_degenZero`, `PaperLib.CategoryTheory.InternalCategory.map_degenOne`: `2`-truncated simplicial identities and naturality of degree-`1` degeneracies.
- `PaperLib.CategoryTheory.InternalCategory.isIso_iff`, `PaperLib.CategoryTheory.InternalCategory.instIsIsoObj`, `PaperLib.CategoryTheory.InternalCategory.instIsIsoMap`, `PaperLib.CategoryTheory.InternalCategory.instIsIsoMap₂`: componentwise characterization of categorical isomorphisms in `InternalCategory C`.
- `PaperLib.CategoryTheory.InternalCategory.instFullDiscreteFunctor`, `PaperLib.CategoryTheory.InternalCategory.instFaithfulDiscreteFunctor`, `PaperLib.CategoryTheory.Functor.instFaithfulMapInternalCategory`: fullness and faithfulness results.
- `PaperLib.CategoryTheory.InternalCategory.src_eq_tgt_of_iso_discrete`, `PaperLib.CategoryTheory.exists_nontrivial_nonDiscrete_internalCategory_type`: separation of non-discrete internal categories from discrete ones.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Street 1980](https://doi.org/10.1090/s0002-9947-1980-0558176-3), *Cosmoi of Internal Categories*; [Verity 2011](https://openalex.org/W2344528088), *Enriched Categories, Internal Categories and Change of Base*


### Internal Categories in `GrpCat` and the Brown--Spencer / Mac Lane Equivalence

`PaperLib.CategoryTheory.FiberedCategory.InternalCategory.CrossedModule` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/InternalCategory/CrossedModule.lean) · 62 public theorems · 25 definitions · 1,123 lines

This module establishes the classical equivalence of categories between Whitehead's crossed modules of groups (`PaperLib.CategoryTheory.CrossedModuleCat.{u}`) and internal categories in the category of groups (`PaperLib.CategoryTheory.InternalCategory GrpCat.{u}`), due to Brown and Spencer (1976; see also Loday 1982, Porter 1987, Borceux 1994, and Mac Lane 1998, Section XII.8), together with concrete non-abelian witnesses over the symmetric group $S_3$.

**Main definitions**

- `PaperLib.CategoryTheory.CrossedModuleCat.compDomActHom`, `PaperLib.CategoryTheory.CrossedModuleCat.CompDom`, `PaperLib.CategoryTheory.CrossedModuleCat.compDomFst`, `PaperLib.CategoryTheory.CrossedModuleCat.compDomSnd`, `PaperLib.CategoryTheory.CrossedModuleCat.compDomMul`: composable-pair semidirect group $T \rtimes_{t_X} (T \rtimes G)$, its pullback projections, and reversed-displacement internal composition $m_X(t_2, (t_1, x_1)) = (t_2 t_1, x_1)$.
- `PaperLib.CategoryTheory.CrossedModuleCat.toInternalCategoryObj`, `PaperLib.CategoryTheory.CrossedModuleCat.toInternalFunctor`, `PaperLib.CategoryTheory.CrossedModuleCat.toInternalCategory`: the semidirect-product realization functor $\mathcal{I} : \mathsf{XMod} \to \mathsf{Cat}(\mathsf{Grp})$.
- `PaperLib.CategoryTheory.InternalCategory.grpInvHom`, `PaperLib.CategoryTheory.InternalCategory.grpInv`: automatic internal groupoid inversion on any internal category in `GrpCat.{u}`.
- `PaperLib.CategoryTheory.InternalCategory.toCrossedModuleCatObj`, `PaperLib.CategoryTheory.InternalCategory.toCatOneGroupHom`, `PaperLib.CategoryTheory.InternalCategory.toCrossedModuleHom`, `PaperLib.CategoryTheory.InternalCategory.toCrossedModuleCat`: the source-kernel extraction functor $\mathcal{K} : \mathsf{Cat}(\mathsf{Grp}) \to \mathsf{XMod}$.
- `PaperLib.CategoryTheory.CrossedModuleCat.internalCategoryUnitAppIso`, `PaperLib.CategoryTheory.CrossedModuleCat.internalCategoryUnitIso`, `PaperLib.CategoryTheory.CrossedModuleCat.internalCategoryCounitAppIso`, `PaperLib.CategoryTheory.CrossedModuleCat.internalCategoryCounitIso`, `PaperLib.CategoryTheory.CrossedModuleCat.internalCategoryEquivalence`: the Brown--Spencer / Mac Lane adjoint equivalence `CrossedModuleCat.{u} ≌ InternalCategory GrpCat.{u}`.
- `PaperLib.CategoryTheory.CrossedModuleCat.conjPermFin3InternalCategory`, `PaperLib.CategoryTheory.CrossedModuleCat.altPermFin3CrossedModule`, `PaperLib.CategoryTheory.CrossedModuleCat.altPermFin3InternalCategory`: concrete non-abelian internal categories in `GrpCat.{0}` over $S_3$ of morphism orders $36$ and $18$.

**Main results**

- `PaperLib.CategoryTheory.CrossedModuleCat.isPullback_compDom`: pullback witness for the composable-pair semidirect group $C_2(X) = T \rtimes_{t_X} (T \rtimes G)$.
- `PaperLib.CategoryTheory.InternalCategory.compDom_ext`, `PaperLib.CategoryTheory.InternalCategory.existsUnique_compDom`: joint injectivity and composable-pair surjectivity on abstract pullbacks in `GrpCat.{u}`.
- `PaperLib.CategoryTheory.InternalCategory.compMor_eq_fst_mul_inv_idMor_tgt_mul_snd`, `PaperLib.CategoryTheory.InternalCategory.compMor_eq_snd_mul_inv_idMor_tgt_mul_fst`: both Eckmann--Hilton formulas for internal composition in `GrpCat.{u}`.
- `PaperLib.CategoryTheory.InternalCategory.instIsCatOneGroup`, `PaperLib.CategoryTheory.InternalCategory.commute_ker_src_tgt`, `PaperLib.CategoryTheory.InternalCategory.existsUnique_ker_src_mul_idMor`, `PaperLib.CategoryTheory.InternalCategory.compGeneralized_self_grpInv`, `PaperLib.CategoryTheory.InternalCategory.compGeneralized_grpInv_self`: Loday $\mathrm{cat}^1$- group structure, kernel commutation $[\ker(s), \ker(t)] = \bot$, and two-sided internal inverse laws.
- `PaperLib.CategoryTheory.CrossedModuleCat.toInternalCategory_unit_comp_counit`, `PaperLib.CategoryTheory.CrossedModuleCat.unit_comp_toCrossedModuleCat_counit`, `PaperLib.CategoryTheory.CrossedModuleCat.instIsEquivalenceToInternalCategory`, `PaperLib.CategoryTheory.InternalCategory.instIsEquivalenceToCrossedModuleCat`: triangle identities and equivalence instances for $\mathcal{I}$ and $\mathcal{K}$.
- `PaperLib.CategoryTheory.CrossedModuleCat.isEmpty_iso_alt_conj_perm_fin3`, `PaperLib.CategoryTheory.CrossedModuleCat.not_exists_internalCategory_grp_one_perm_fin3`: non-isomorphism of the $S_3$ separation witnesses and the Peiffer obstruction for $1 : S_3 \to S_3$ under the trivial action.

**Sources**: [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Brown & Spencer 1976](https://doi.org/10.1016/1385-7258(76)90068-8), *G-groupoids, crossed modules and the fundamental groupoid of a topological group*; [Loday 1982](https://doi.org/10.1016/0022-4049(82)90014-7), *Spaces with finitely many non-trivial homotopy groups*; [Porter 1987](https://doi.org/10.1017/s0013091500026766), *Extensions, crossed modules and internal categories in categories of groups with operations*


### Internal Delooping of Group Objects, Single-Object Realization, and Lifting Properties

`PaperLib.CategoryTheory.FiberedCategory.InternalCategory.Delooping` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/InternalCategory/Delooping.lean) · 29 public theorems · 12 definitions · 758 lines

This module constructs the internal delooping `InternalCategory.delooping G` of an internal group object `G` in any Cartesian monoidal category `C`, establishes two-sided generalized inversion and uniqueness of inverses, proves that delooping assembles into a full and faithful functor `Grp.deloopingFunctor : Grp C ⥤ InternalCategory C`, identifies the delooping of any group in `Type` with `InternalCategory.ofSmallCategory` on `SingleObj`, characterizes the right lifting property of `toUnit G : G ⟶ 𝟙_ C` against arbitrary morphisms, proves that every group object in `Type u` has the right lifting property against all monomorphisms, and exhibits a concrete group object in the Sierpiński arrow category `Fin 2 ⥤ Type` failing the right lifting property against a monomorphism.

**Main definitions**

- `PaperLib.CategoryTheory.InternalCategory.delooping`, `PaperLib.CategoryTheory.InternalCategory.deloopingMap`: internal delooping of a group object `[GrpObj G]` and its functorial action on monoid-object morphisms.
- `PaperLib.CategoryTheory.Grp.deloopingFunctor`, `PaperLib.CategoryTheory.Grp.deloopingFunctorFullyFaithful`: full and faithful delooping functor `Grp C ⥤ InternalCategory C`.
- `PaperLib.CategoryTheory.Grp.ofTypeGroup`, `PaperLib.CategoryTheory.InternalCategory.deloopingOfTypeGroupIsoAsSmallSingleObj`, `PaperLib.CategoryTheory.InternalCategory.deloopingOfTypeGroupIsoSingleObj`, `PaperLib.CategoryTheory.InternalCategory.deloopingTypeIsoSingleObj`: canonical isomorphisms between internal deloopings in `Type` and `InternalCategory.ofSmallCategory` on `SingleObj`.
- `PaperLib.CategoryTheory.InternalCategory.sierpinskiGrpFunctor`, `PaperLib.CategoryTheory.InternalCategory.sierpinskiSubterminal`, `PaperLib.CategoryTheory.InternalCategory.sierpinskiMono`, `PaperLib.CategoryTheory.InternalCategory.sierpinskiWitnessMap`: concrete group object and monomorphism counterexample in the Sierpiński arrow topos `Fin 2 ⥤ Type`.

**Main results**

- `PaperLib.CategoryTheory.isPullback_fst_snd_toUnit`, `PaperLib.CategoryTheory.isPullback_fst_snd_toUnit_lift`: binary products in a Cartesian monoidal category as pullbacks over the terminal tensor unit `𝟙_ C`.
- `PaperLib.CategoryTheory.InternalCategory.delooping_compGeneralized`, `PaperLib.CategoryTheory.InternalCategory.delooping_compGeneralized_inv_right`, `PaperLib.CategoryTheory.InternalCategory.delooping_compGeneralized_inv_left`, `PaperLib.CategoryTheory.InternalCategory.delooping_compGeneralized_eq_id_iff_right`, `PaperLib.CategoryTheory.InternalCategory.delooping_compGeneralized_eq_id_iff_left`: two-sided generalized groupoid inversion and uniqueness of inverses in `delooping G`.
- `PaperLib.CategoryTheory.InternalCategory.isMonHom_of_deloopingHom`, `PaperLib.CategoryTheory.Grp.instFullDeloopingFunctor`, `PaperLib.CategoryTheory.Grp.instFaithfulDeloopingFunctor`, `PaperLib.CategoryTheory.InternalCategory.isIso_toUnit_iff_nonempty_iso_discrete`: fullness and faithfulness of `Grp.deloopingFunctor` and discrete-degeneracy criterion.
- `PaperLib.CategoryTheory.InternalCategory.not_exists_iso_discrete_delooping_ofTypeGroup`: non-discreteness of the internal delooping of a nontrivial group in `Type u`.
- `PaperLib.CategoryTheory.InternalCategory.hasLiftingProperty_toUnit_iff`, `PaperLib.CategoryTheory.InternalCategory.hasLiftingProperty_delooping_src_iff`, `PaperLib.CategoryTheory.InternalCategory.hasLiftingProperty_mono_delooping_src_type`, `PaperLib.CategoryTheory.InternalCategory.not_hasLiftingProperty_sierpinskiGrpFunctor`, `PaperLib.CategoryTheory.InternalCategory.exists_grpObj_mono_not_hasLiftingProperty_functor_fin2`: characterization of the right lifting property of `toUnit G`, unconditional lifting against monomorphisms in `Type u`, and counterexample in `Fin 2 ⥤ Type`.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*


### Internal Retrofunctors, Core Equivalence, Base Change, and Small-Category Realization

`PaperLib.CategoryTheory.FiberedCategory.InternalCategory.Retrofunctor` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/InternalCategory/Retrofunctor.lean) · 47 public theorems · 24 definitions · 1,453 lines

This module develops internal retrofunctors (also called internal cofunctors) between internal categories in an ambient category `C` with pullbacks, organizes internal categories and internal retrofunctors into `InternalRetroCat C`, proves that the isomorphism core of `InternalRetroCat C` is canonically equivalent to the isomorphism core of `InternalCategory C`, establishes pushforward along pullback-preserving functors and the full and faithful discrete embedding, and bridges small-category retrofunctors with internal retrofunctors in `Type u` under standard Lean axioms.

**Main definitions**

- `PaperLib.CategoryTheory.InternalRetrofunctor`, `PaperLib.CategoryTheory.InternalRetrofunctor.liftGeneralized`, `PaperLib.CategoryTheory.InternalRetrofunctor.mkOfIsPullback`: internal retrofunctors, generalized-element backward lifting, and custom-pullback constructor.
- `PaperLib.CategoryTheory.InternalRetrofunctor.id`, `PaperLib.CategoryTheory.InternalRetrofunctor.comp`, `PaperLib.CategoryTheory.InternalRetroCat`, `PaperLib.CategoryTheory.InternalRetroCat.instCategory`: identity, composition, and the category of internal categories with internal retrofunctors as morphisms.
- `PaperLib.CategoryTheory.InternalRetrofunctor.toInternalFunctorOfIsIso`, `PaperLib.CategoryTheory.InternalRetroCat.isoOfInternalCategoryIso`, `PaperLib.CategoryTheory.InternalRetroCat.internalCategoryIsoOfIso`, `PaperLib.CategoryTheory.InternalRetroCat.isoEquivInternalCategoryIso`: bidirectional translation between retrofunctorial and functorial isomorphisms.
- `PaperLib.CategoryTheory.Functor.mapInternalCategoryObjOfPreservesLimit`, `PaperLib.CategoryTheory.InternalRetrofunctor.mapOfPreservesLimit`, `PaperLib.CategoryTheory.InternalRetrofunctor.map`, `PaperLib.CategoryTheory.Functor.mapInternalRetroCat`, `PaperLib.CategoryTheory.InternalRetroCat.objFunctor`, `PaperLib.CategoryTheory.InternalRetroCat.discreteFunctor`, `PaperLib.CategoryTheory.InternalRetroCat.discreteFunctorFullyFaithful`: base change along pullback-preserving functors, object forgetful functor, and discrete embedding.
- `PaperLib.CategoryTheory.Retrofunctor`, `PaperLib.CategoryTheory.Retrofunctor.toInternalRetrofunctor`, `PaperLib.CategoryTheory.InternalRetrofunctor.toRetrofunctor`, `PaperLib.CategoryTheory.Retrofunctor.equivInternalRetrofunctor`: small-category retrofunctors and their equivalence with internal retrofunctors in `Type u`.

**Main results**

- `PaperLib.CategoryTheory.InternalRetrofunctor.ext`, `PaperLib.CategoryTheory.InternalRetrofunctor.comp_lift_iff_pullback_diagram`: extensionality and pullback-diagram characterization of retrofunctorial composition.
- `PaperLib.CategoryTheory.InternalRetroCat.nonempty_iso_iff`, `PaperLib.CategoryTheory.InternalRetroCat.isIso_iff`: isomorphism core equivalence and componentwise characterization of isomorphisms in `InternalRetroCat C`.
- `PaperLib.CategoryTheory.InternalRetroCat.instFullDiscreteFunctor`, `PaperLib.CategoryTheory.InternalRetroCat.instFaithfulDiscreteFunctor`: fullness and faithfulness of the discrete internal-category embedding.
- `PaperLib.CategoryTheory.exists_internalRetrofunctor_not_underlying_internalFunctor`, `PaperLib.CategoryTheory.exists_internalFunctor_not_underlying_internalRetrofunctor`: separation witnesses showing internal retrofunctors and internal functors are non-dual.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Clarke 2020](https://doi.org/10.4204/eptcs.323.13), *Internal lenses as functors and cofunctors*; [Ahman & Uustalu 2016](https://doi.org/10.4204/eptcs.207.5), *Directed Containers as Categories*


### Covariant Discrete Opfibrations, Internal Categories, and Internal Discrete Opfibrations

`PaperLib.CategoryTheory.FiberedCategory.InternalDiscreteFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/InternalDiscreteFibration.lean) · 39 public theorems · 12 definitions · 912 lines

This module develops covariant discrete opfibrations of functors and their characterization via cocartesian lifts and discrete fibers, internal categories and internal functors in an arbitrary ambient category, internal discrete opfibrations via source-pullback squares, the exact bridge between small-category functors and internal functors in `Type u`, and concrete non-tautology witnesses.

**Main declarations**

- `CategoryTheory.Functor.IsDiscreteOpfibration`, `CategoryTheory.Functor.isDiscreteOpfibration_iff`, `CategoryTheory.Functor.IsDiscreteOpfibration.liftObj`, `CategoryTheory.Functor.IsDiscreteOpfibration.liftHom`: covariant discrete opfibrations on functors and their canonical chosen lifting operations.
- `CategoryTheory.Functor.IsDiscreteOpfibration.faithful`, `CategoryTheory.Functor.IsDiscreteOpfibration.vertical_eq_eqToHom`, `CategoryTheory.Functor.IsDiscreteOpfibration.isStronglyCocartesian`, `CategoryTheory.Functor.isDiscreteOpfibration_iff_cocartesian_and_vertical_eq`: faithfulness, discrete vertical fibers, strong cocartesianness of lifts, and cocartesian characterization.
- `CategoryTheory.InternalCategory`, `CategoryTheory.InternalCategory.compGeneralized`, `CategoryTheory.InternalCategory.discrete`, `CategoryTheory.InternalFunctor`, `CategoryTheory.InternalFunctor.IsDiscreteOpfibration`: internal categories, internal functors, and pullback-defined internal discrete opfibrations in an arbitrary category.
- `CategoryTheory.InternalCategory.ofSmallCategory`, `CategoryTheory.InternalFunctor.ofFunctor`, `CategoryTheory.InternalFunctor.isDiscreteOpfibration_ofFunctor_iff`: small-category realization in `Type u` and exact equivalence between internal and functorial discrete opfibrations.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Street 1974](https://doi.org/10.1007/bfb0063102), *Fibrations and Yoneda's lemma in a 2-category*; [Loregian & Riehl 2020](https://doi.org/10.1016/j.exmath.2019.02.004), *Categorical notions of fibration*


### Co-Kleisli and Bi-Kleisli Indexed Bundle Categories

`PaperLib.CategoryTheory.FiberedCategory.KleisliBundle` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/KleisliBundle.lean) · 35 public theorems · 21 definitions · 678 lines

This module develops deterministic co-Kleisli and monadic bi-Kleisli contravariant indexed categories over `Type u`, their canonical identity sections, tensorial strengths and Kock commutative monads (`CategoryTheory.CommMonad`) on `Type u`, equivalences with `CommApplicative`, `CategoryTheory.Cokleisli`, and `CategoryTheory.Kleisli`, and concrete commutative monad instances for `Id`, powersets (`Set`, `SetM`), discrete probability mass functions (`PMF`), and additive-monoid writer transformers (`CategoryTheory.AddWriterT`, `CategoryTheory.AddWriter`, and `AddWriterT R PMF`).

**Main definitions**

- `CategoryTheory.CommMonad`: Kock commutative monad mixin on `LawfulMonad M` via Kleisli bind interchange.
- `CategoryTheory.AddWriterT`, `CategoryTheory.AddWriter`: additive-monoid writer monad transformer and pure additive writer monad via `Multiplicative R`.
- `CategoryTheory.typesProdComonad`, `CategoryTheory.typesProdComonadReindex`, `CategoryTheory.coKleisliIndexedCat`: cartesian context comonad $X \mapsto C \times X$, co-Kleisli reindexing, and contravariant indexed category $\mathrm{co\text{-}Kl} : (\mathrm{Type}\;u)^{\mathrm{op}} \to \mathbf{Cat}$.
- `CategoryTheory.coKleisliIdSection`, `CategoryTheory.coKleisliIdSectionFunctor`: canonical dependent identity section and strict section functor for `coKleisliIndexedCat`.
- `CategoryTheory.monadStrength`, `CategoryTheory.monadCostrength`, `CategoryTheory.monadStrengthNatTrans`: right tensorial strength, left tensorial costrength, and naturality transformation $X \times M(-) \Rightarrow M(X \times -)$ on `Type u`.
- `CategoryTheory.BiKleisliObj`, `CategoryTheory.BiKleisliObj.instCategory`, `CategoryTheory.BiKleisliObj.toKleisliReaderT`, `CategoryTheory.BiKleisliObj.fromKleisliReaderT`, `CategoryTheory.BiKleisliObj.equivKleisliReaderT`, `CategoryTheory.BiKleisliObj.reindex`: bi-Kleisli fiber categories, currying equivalence with `Kleisli (ofTypeMonad (ReaderT C M))`, and reindexing functors.
- `CategoryTheory.biKleisliIndexedCat`, `CategoryTheory.biKleisliSection`, `CategoryTheory.biKleisliSectionFunctor`, `CategoryTheory.coKleisliIsoBiKleisliId`: monadic bi-Kleisli indexed category, canonical identity section, and natural isomorphism $\mathrm{co\text{-}Kl} \cong \mathrm{bi\text{-}Kl}_{\mathrm{Id}}$.

**Main results**

- `CategoryTheory.commMonad_iff`, `CategoryTheory.CommMonad.toCommApplicative`, `CategoryTheory.commMonad_of_commApplicative`, `CategoryTheory.commMonad_iff_commApplicative`: characterizations equating `CommMonad` on `Type u` with `CommApplicative`.
- `CategoryTheory.monadStrength_pure`, `CategoryTheory.monadStrength_unit`, `CategoryTheory.monadStrength_assoc`, `CategoryTheory.double_monadStrength_eq`: unit, associativity, and Kock double-strength coincidence for tensorial strength.
- `CategoryTheory.instIsSectionCoKleisliIdSectionFunctor`, `CategoryTheory.instIsSectionBiKleisliSectionFunctor`: strict section properties of the co-Kleisli and bi-Kleisli identity sections.
- `CategoryTheory.CommMonad.instId`, `CategoryTheory.commMonad_set`, `CategoryTheory.CommMonad.instSetM`, `CategoryTheory.CommMonad.instPMF`, `CategoryTheory.CommMonad.instWriterT`, `CategoryTheory.lawfulMonad_addWriterT`, `CategoryTheory.commMonad_addWriterT`, `CategoryTheory.lawfulMonad_addWriter`, `CategoryTheory.commMonad_addWriter`, `CategoryTheory.lawfulMonad_addWriterTPMF`, `CategoryTheory.commMonad_addWriterTPMF`: lawful and commutative monad instances for `Id`, `Set`, `SetM`, `PMF`, `WriterT ω M`, `AddWriterT`, `AddWriter`, and `AddWriterT R PMF`.
- `CategoryTheory.exists_nontrivial_commMonad`, `CategoryTheory.exists_nontrivial_lawfulMonad_not_commMonad`, `CategoryTheory.exists_nontrivial_not_lawfulMonad`: nontrivial separation witnesses on `ℕ`.

**Sources**: [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*; [Kock 1970](https://doi.org/10.1007/bf01220868), *Monads on symmetric monoidal closed categories*; [Kock 1972](https://doi.org/10.1007/bf01304852), *Strong functors and monoidal monads*


### Monoidal, Symmetric, and Strict Monoidal Grothendieck Opfibrations

`PaperLib.CategoryTheory.FiberedCategory.MonoidalGrothendieck` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/MonoidalGrothendieck.lean) · 100 public theorems · 18 definitions · 1,472 lines

For any functor `F : C ⥤ Cat.{v₂, u₂}`, the Grothendieck construction `Grothendieck F` projects to `C` via a canonical Grothendieck opfibration `Grothendieck.forget F` whose transport morphisms `x.toTransport t` are strongly cocartesian and whose cocartesian morphisms are characterized by having isomorphism fiber components.

**Main declarations**

- `CategoryTheory.Grothendieck.instIsStronglyCocartesianToTransport`, `CategoryTheory.Grothendieck.instIsOpfiberedForget`, `CategoryTheory.Grothendieck.isCocartesian_iff_isIso_fiber`: opfibration on `forget F`.
- `CategoryTheory.Grothendieck.instMonoidalCategoryStruct`, `CategoryTheory.Grothendieck.instMonoidalCategory`, `CategoryTheory.Grothendieck.instBraidedCategory`, `CategoryTheory.Grothendieck.instSymmetricCategory`, `CategoryTheory.Grothendieck.instStrictMonoidalCategory`: monoidal structures on `Grothendieck F`.
- `CategoryTheory.Grothendieck.instMonoidalForget`, `CategoryTheory.Grothendieck.instBraidedForget`, `CategoryTheory.Grothendieck.instStrictMonoidalForget`: monoidal structures on `forget F`.
- `CategoryTheory.Grothendieck.instMonoidalMap`, `CategoryTheory.Grothendieck.instStrictMonoidalMap`, `CategoryTheory.Grothendieck.instBraidedMap`, `CategoryTheory.Grothendieck.instLaxMonoidalPre`, `CategoryTheory.Grothendieck.instMonoidalPre`, `CategoryTheory.Grothendieck.instStrictMonoidalPre`, `CategoryTheory.Grothendieck.instLaxBraidedPre`, `CategoryTheory.Grothendieck.instBraidedPre`: monoidal functoriality of `Grothendieck.map` and `Grothendieck.pre`.
- `CategoryTheory.Grothendieck.constDiscreteBool`, `CategoryTheory.Grothendieck.nontrivial_braiding_constDiscreteBool`: non-degenerate witness.

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Moeller & Vasilakopoulou 2020](https://doi.org/10.70930/tac/4tsjzc1o), *Monoidal Grothendieck Construction*


### Grothendieck Opfibrations and Poset Opfibrations

`PaperLib.CategoryTheory.FiberedCategory.Opfibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/Opfibration.lean) · 50 public theorems · 9 definitions · 736 lines

This module develops Grothendieck opfibrations (cocartesian fibrations) on Mathlib's `Functor.IsCocartesian` and `Functor.IsStronglyCocartesian`, mirroring `Mathlib.CategoryTheory.FiberedCategory.Fibered`, together with opposite-category duality, cocartesian functors, the bridge from discrete opfibrations, and the order-theoretic theory of opfibrations between preorders and posets.

**Main declarations**

- `CategoryTheory.Functor.IsPreOpfibered`, `CategoryTheory.Functor.IsPreOpfibered.pushforwardObj`, `CategoryTheory.Functor.IsPreOpfibered.pushforwardMap`: pre-opfibered functors and chosen cocartesian pushforwards.
- `CategoryTheory.Functor.IsOpfibered`, `CategoryTheory.Functor.IsOpfibered.isStronglyCocartesian_of_isCocartesian`, `CategoryTheory.Functor.IsOpfibered.of_exists_isStronglyCocartesian`, `CategoryTheory.Functor.IsOpfibered.of_isDiscreteOpfibration`, `CategoryTheory.Functor.IsOpfibered.instIsOpfiberedId`, `CategoryTheory.Functor.IsOpfibered.instIsOpfiberedComp`: Grothendieck opfibrations, equivalence of cocartesian and strongly cocartesian morphisms, closure under identities and composition, and bridge from discrete opfibrations.
- `CategoryTheory.Functor.isOpfibered_iff_isFibered_op`, `CategoryTheory.Functor.IsCocartesianFunctor`: duality with Grothendieck fibrations and cocartesian functors.
- `OrderHom.IsOpfibration`, `OrderHom.IsOpfibration.lift`, `OrderHom.isOpfibration_iff_isOpfibered_functor`, `OrderHom.isOpfibration_iff_reflects_le_and_isUpperSet_range`, `OrderHom.isOpfibration_orderEmbedding_iff`, `OrderHom.IsOpfibration.image_Ici_eq`, `OrderHom.IsOpfibration.restrictPreimage`, `OrderHom.IsOpfibration.subtype_preimage`, `OrderHom.IsOpfibration.of_comp_injective`: preorder/poset opfibrations, exact bridge to categorical opfibrations, cosieve/upper-set characterizations, restriction to preimages, and factorization through injective monotone maps.

**Sources**: [Grothendieck 1971](https://doi.org/10.1007/bfb0058656), *Revêtements Etales et Groupe Fondamental*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*


### Contravariant Categories of Elements and the Discrete Fibration–Presheaf Equivalence

`PaperLib.CategoryTheory.FiberedCategory.PresheafEquivalence` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/PresheafEquivalence.lean) · 59 public theorems · 27 definitions · 898 lines

This module develops the contravariant category of elements (`Functor.CoElements`) of a presheaf `W : Cᵒᵖ ⥤ Type w`, the contravariant fiber presheaf (`Functor.fiberPresheaf`) of a discrete fibration `p : E ⥤ C`, strict mutual inverses between any discrete fibration and the contravariant category of elements of its fiber presheaf, the equivalence `DiscreteFibrationOver C ≌ (Cᵒᵖ ⥤ Type u)` with the Grothendieck slice embedding `(Cᵒᵖ ⥤ Type u) ⥤ Over (Cat.of C)`, and strict trivialization of discrete fibrations over codiscrete groupoids.

**Main declarations**

- `CategoryTheory.Functor.CoElements`, `CategoryTheory.Functor.CoElements.π`, `CategoryTheory.NatTrans.mapCoElements`: contravariant category of elements `∫_C W`, projection `π W : W.CoElements ⥤ C`, and strict slice functoriality in `W`.
- `CategoryTheory.Functor.fiberPresheaf`, `CategoryTheory.Functor.fiberEquivFiberPresheafObj`, `CategoryTheory.Functor.fiberPresheafEquiv`, `CategoryTheory.Functor.fiberPresheafMap`: contravariant fiber presheaf `∇ p : Cᵒᵖ ⥤ Type u₂`, fiber bijections, and slice functoriality.
- `CategoryTheory.Functor.CoElements.instIsDiscreteFibrationπ`, `CategoryTheory.Functor.CoElements.equivElementsOp`, `CategoryTheory.Functor.CoElements.fiberPresheafπIso`, `CategoryTheory.Functor.toCoElementsFiberPresheaf`, `CategoryTheory.Functor.fromCoElementsFiberPresheaf`, `CategoryTheory.Functor.isDiscreteFibration_iff_exists_iso_coElements`: discrete fibration property of `π W`, equivalence with `W.Elementsᵒᵖ`, natural isomorphism `(π W).fiberPresheaf ≅ W`, strict mutual inverses over `C`, and discrete-fibration criterion.
- `CategoryTheory.DiscreteFibrationOver`, `CategoryTheory.DiscreteFibrationOver.toOver`, `CategoryTheory.discreteFibrationOverEquivalence`, `CategoryTheory.coElementsOverFunctor`, `CategoryTheory.essImage_coElementsOverFunctor_iff`: full subcategory `DFib/C` of `Over (Cat.of C)`, equivalence `DiscreteFibrationOver C ≌ (Cᵒᵖ ⥤ Type u)`, and full/faithful slice embedding with essential image equal to discrete fibrations.
- `CategoryTheory.instIsDiscreteFibrationProdSndDiscrete`, `CategoryTheory.codiscreteFiberEquiv`, `CategoryTheory.cardinal_mk_codiscrete_fiber_eq`, `CategoryTheory.exists_strict_iso_discrete_prod_codiscrete`: discrete fibration structure of `Prod.snd (Discrete X) C`, fiber transport, equicardinality, and strict trivialization over `Codiscrete A` and `ULiftHom.{w} (Codiscrete A)`, with `[Nontrivial]` witnesses.

**Sources**: [Mac Lane & Moerdijk 1992](https://doi.org/10.1007/978-1-4612-0927-0), *Sheaves in Geometry and Logic: A First Introduction to Topos Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Loregian & Riehl 2020](https://doi.org/10.1016/j.exmath.2019.02.004), *Categorical notions of fibration*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*


### Small Fibrations and Bénabou's Characterization

`PaperLib.CategoryTheory.FiberedCategory.SmallFibration` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/FiberedCategory/SmallFibration.lean) · 13 public theorems · 33 definitions · 1,487 lines

This module introduces globally small and locally small functors (`Functor.GloballySmall` and `Functor.LocallySmall`), establishes their invariance under `BasedEquivalence`, verifies both properties for `InternalCategory.Externalization.extProj`, proves Bénabou's small-fibration characterization (`Functor.IsFibered.small_iff_globallySmall_and_locallySmall`) over any finitely complete base category, and constructs a finite-groupoid counterexample showing that `Limits.HasPullbacks 𝒮` alone does not suffice for an externalization to be locally small.

**Main declarations**

- `CategoryTheory.Functor.GloballySmall`, `CategoryTheory.Functor.globallySmall_def`, `CategoryTheory.Functor.globallySmall_iff`: existence of a generic object `T` receiving a strongly cartesian morphism from every object.
- `CategoryTheory.Functor.LocallySmall`, `CategoryTheory.Functor.locallySmall_def`, `CategoryTheory.Functor.locallySmall_iff`: terminal-span condition for pairs of objects in each fiber.
- `CategoryTheory.BasedEquivalence.globallySmall_iff`, `CategoryTheory.BasedEquivalence.locallySmall_iff`, `CategoryTheory.InternalCategory.Externalization.globallySmall`, `CategoryTheory.InternalCategory.Externalization.locallySmall`: invariance under based equivalence and verification for externalizations.
- `CategoryTheory.Functor.IsFibered.small_iff_globallySmall_and_locallySmall`: characterization of Grothendieck fibrations over a finitely complete base equivalent over `𝒮` to the externalization of an internal category in `𝒮`.
- `CategoryTheory.Limits.hasPullbacks_of_groupoid`, `CategoryTheory.InternalCategory.exists_hasPullbacks_globallySmall_not_locallySmall`, `CategoryTheory.InternalCategory.exists_nontrivial_externalization_small`, `CategoryTheory.Functor.exists_nontrivial_isFibered_not_globallySmall`: groupoid pullbacks, failure of local smallness over `SingleObj (Multiplicative (ZMod 2))`, and nontrivial witnesses.

**Sources**: [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Bénabou 1985](https://doi.org/10.2307/2273784), *Fibered categories and the foundations of naive category theory*


