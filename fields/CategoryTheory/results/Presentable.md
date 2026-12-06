# Presentable

Area `PaperLib.CategoryTheory.Presentable` of DeepMind's PaperLib: 21 modules, 624 public theorems, 316 definitions.

[← All areas](../RESULTS.md) · snapshot of [`google-deepmind/formal-papers`](https://github.com/google-deepmind/formal-papers) at [`91adefe`](https://github.com/google-deepmind/formal-papers/tree/91adefe6461210c45db016e24d90cbff62062886) · AI-generated formalizations — statements may diverge from the cited literature.

| Module | Public theorems | Title |
|---|---:|---|
| `AccessibleCoalgebra` | 17 | Accessible and Locally Presentable Categories of Comonad Coalgebras |
| `AdamekOmegaChain` | 63 | Adámek's Initial Algebra Theorem via $\omega$-Chains |
| `Algebraic` | 21 | Locally Finitely Presentable Algebraic Categories |
| `CardinalPure` | 17 | Stability of `κ`-Pure Morphisms and Accessibility of the Pure Wide Subcategory |
| `Completeness` | 27 | Completeness, Strong Epi-Mono Factorizations, Adjoint Functors, and Limit Decomposition |
| `DiagramCategories` | 49 | Completeness, Adjoint Criteria, and Finite Diagram Categories for Presentable Categories |
| `Equifier` | 7 | Accessibility of Equifier Categories |
| `FinitelyGenerated` | 20 | Finitely Generated Objects and Filtered Colimits of Regular Monomorphisms |
| `Inserter` | 7 | Accessibility of Inserter and Lax-Equalizer Categories |
| `InserterColimits` | 3 | Colimit Creation and Presentable Objects in Inserter Categories |
| `ModuleCat` | 39 | Local Presentability of Module Categories, Flat Modules, and Epimorphisms |
| `OmegaCocontinuous` | 88 | $\omega$-Cocontinuous Functors, Closure Properties, and Filtered-Colimit Stability |
| `OmegaCocontinuousEvaluation` | 41 | Pointwise Filtered-Colimit Evaluation and Adámek Chain Stability |
| `OmegaCocontinuousHom` | 7 | Universe Smallness for $\omega$-Cocontinuous Natural Transformations |
| `Ordered` | 51 | Local Finite Presentability of Partial Orders and Boolean Algebras |
| `Presheaf` | 18 | Presentable Objects in Set-Valued Presheaf Categories and Smallness of Subobjects |
| `Product` | 27 | Accessibility and Presentability of Indexed Product Categories |
| `Pseudopullback` | 16 | Accessibility and Local Presentability of Categorical Pseudopullbacks |
| `Reflection` | 30 | Presheaf Reflection, Completeness, and Reflection Principles for Locally Presentable Categories |
| `Relational` | 64 | Local Finite Presentability of Relational Structures |
| `WellCopowered` | 12 | Well-Copoweredness, Completeness, and Exactness of Filtered Colimits |

### Accessible and Locally Presentable Categories of Comonad Coalgebras

`PaperLib.CategoryTheory.Presentable.AccessibleCoalgebra` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/AccessibleCoalgebra.lean) · 17 public theorems · 9 definitions · 771 lines

Develops the accessibility and local presentability theory of Eilenberg–Moore coalgebras of accessible comonads under standard Lean axioms, together with the special adjoint functor theorem for cocontinuous functors out of locally presentable categories:

1. **Cocomplete accessible categories and cocontinuous left adjoints**: Any `κ`-accessible category admitting `{w, w}`-small colimits is locally `κ`-presentable, and any `{w, w}`-colimit-preserving functor out of a locally presentable category into a locally `w`-small category admits a right adjoint (`PaperLib.CategoryTheory.Functor.isLeftAdjoint_of_preservesColimits_of_isLocallyPresentable`).
2. **Colimit creation and accessibility for `Comonad.forget`**: For any comonad `G` on `C`, `G.Coalgebra` inherits colimits and `κ`-filtered colimits from `C`, and `G.forget` is `κ`-accessible (in fact colimit-preserving).
3. **Constructive accessibility and local presentability of coalgebras**: We prove unconditionally under standard Lean axioms that `G.Coalgebra` is locally `u`-presentable (and `u`-accessible) for every accessible comonad on `Type u`, as well as for `Comonad.id` and `Comonad.prodComonad`, and verify sharpness via the partition comonad on `Type u` whose endofunctor fails accessibility and whose category of coalgebras fails to be accessible.

**Main definitions**

- `PaperLib.CategoryTheory.Comonad.partitionComonad`: the partition comonad on `Type u` sending `X` to pointed subsets `{(S, a) | a ∈ S ⊆ X}`.

**Main results**

- `isCardinalLocallyPresentable_of_isCardinalAccessibleCategory_of_hasColimitsOfSize` and `isLocallyPresentable_of_isAccessibleCategory_of_hasColimitsOfSize` (in `PaperLib.CategoryTheory`): a cocomplete accessible category is locally presentable.
- `PaperLib.CategoryTheory.Functor.isLeftAdjoint_of_preservesColimits_of_isLocallyPresentable`: every `{w, w}`-colimit-preserving functor from a locally `w`-presentable category to a locally `w`-small category is a left adjoint.
- `PaperLib.CategoryTheory.Comonad.hasColimitsOfSize_coalgebra`, `PaperLib.CategoryTheory.Comonad.hasCardinalFilteredColimits_coalgebra`, `PaperLib.CategoryTheory.Comonad.isCardinalAccessible_forget`, `PaperLib.CategoryTheory.Comonad.isAccessible_forget`: cocompleteness and forgetful accessibility for Eilenberg–Moore categories of coalgebras.
- `PaperLib.CategoryTheory.Comonad.isLocallyPresentable_coalgebra_types`, `PaperLib.CategoryTheory.Comonad.isAccessibleCategory_coalgebra_types`, `PaperLib.CategoryTheory.Comonad.isAccessibleCategory_id_coalgebra`, `PaperLib.CategoryTheory.Comonad.isLocallyPresentable_id_coalgebra`, `PaperLib.CategoryTheory.Comonad.isAccessibleCategory_prodComonad_coalgebra`: constructive accessibility and local presentability theorems for coalgebras.
- `PaperLib.CategoryTheory.Comonad.not_isAccessible_partitionComonad`, `PaperLib.CategoryTheory.Comonad.not_isAccessibleCategory_partitionComonad_coalgebra`: sharpness witnesses showing that accessibility of the comonad is necessary.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Positselski 2025](https://doi.org/10.1007/s10474-025-01538-y), *The categories of corings and coalgebras over a ring are locally countably presentable*


### Adámek's Initial Algebra Theorem via $\omega$-Chains

`PaperLib.CategoryTheory.Presentable.AdamekOmegaChain` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/AdamekOmegaChain.lean) · 63 public theorems · 30 definitions · 705 lines

We construct the initial $\omega$-chain `adamekOmegaChain F : ℕ ⥤ C` of an endofunctor `F : C ⥤ C` on a category `C` with an initial object `⊥_ C`, prove Adámek's initial algebra theorem when `C` has sequential colimits preserved by `F`, establish Lambek's lemma that the structure morphism of any initial `F`-algebra is an isomorphism, specialize to `OmegaCocontFunctor.{w', w} C C`, and exhibit concrete `Type u` witnesses for natural numbers (`1 + X`) and lists (`1 + A × X`).

**Main declarations**

- `CategoryTheory.adamekOmegaChainObj`, `adamekOmegaChainStep`, `adamekOmegaChainMap`, `adamekOmegaChain`: the initial $\omega$-chain $0 \to F(0) \to F^2(0) \to \cdots$.
- `CategoryTheory.adamekShiftNatTrans`, `adamekShiftCocone`, `adamekInitialCocone`, `isColimitAdamekInitialCocone`: the shifted chain and colimit cocone.
- `CategoryTheory.adamekAlgebra`, `isInitialAdamekAlgebra`: Adámek's initial algebra theorem.
- `CategoryTheory.lambekInv`, `isIso_str_of_isInitial`, `lambekIso`, `isIso_adamekAlgebra_str`, `adamekAlgebraIso`: Lambek's lemma and structure isomorphism.
- `CategoryTheory.OmegaCocontFunctor.adamekAlgebra`, `OmegaCocontFunctor.isInitialAdamekAlgebra`, `OmegaCocontFunctor.isIso_adamekAlgebra_str`, `OmegaCocontFunctor.adamekAlgebraIso`: specialization to $\omega$-cocontinuous endofunctors.
- `CategoryTheory.OmegaCocontFunctor.natStepFunctor`, `natStepAdamekAlgebra`, `uliftNatAlgebra`, `natStepAdamekAlgebraIsoULiftNat`, `listStepFunctor`, `listStepAdamekAlgebra`, `uliftListAlgebra`, `listStepAdamekAlgebraIsoULiftList`: concrete `Type u` witnesses.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*; [Lambek 1968](https://doi.org/10.1007/bf01110627), *A fixpoint theorem for complete categories*


### Locally Finitely Presentable Algebraic Categories

`PaperLib.CategoryTheory.Presentable.Algebraic` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Algebraic.lean) · 21 public theorems · 4 definitions · 759 lines

We establish local finite presentability, limit and filtered-colimit preservation along forgetful functors, morphism characterizations, and exact descriptions of finitely presentable objects across four foundational algebraic categories: pointed sets `Pointed.{u}`, monoid actions `Action (Type u) M`, left modules `ModuleCat.{u} R`, and left semimodules `SemimoduleCat.{u} S`, together with concrete `[Nontrivial]` separation checks. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main results**

- **Pointed sets (`Pointed.{u}`)**:
- `Pointed.instPreservesLimitsOfSizeForget`, `Pointed.instPreservesFilteredColimitsOfSizeForget`, `Pointed.instReflectsIsomorphismsForget`: preservation of small limits and filtered colimits, and reflection of isomorphisms, by `forget Pointed.{u}`.
- `Pointed.mono_iff_injective`, `Pointed.epi_iff_surjective`, `Pointed.instPreservesMonomorphismsForget`: monomorphisms, epimorphisms, and preservation of monomorphisms by `forget Pointed.{u}`.
- `Pointed.isFinitelyPresentable_uliftBool`, `Pointed.isStrongGenerator_uliftBool`, `Pointed.instIsLocallyFinitelyPresentable`, `Pointed.isFinitelyPresentable_iff_finite`: local finite presentability of `Pointed.{u}` via `{Pointed.of (ULift.up false : ULift.{u} Bool)}` and finite-carrier characterization of finitely presentable pointed sets.
- **Monoid actions (`Action (Type u) M`)**:
- `CategoryTheory.Action.instPreservesMonomorphismsForgetType`, `CategoryTheory.Action.instIsLocallyFinitelyPresentableType`, `CategoryTheory.Action.isFinitelyPresentable_iff_finite`: preservation of monomorphisms by `Action.forget (Type u) M`, local finite presentability of `Action (Type u) M`, and finite-carrier characterization of finitely presentable `M`-sets when `[Finite M]`.
- **Modules over a ring (`ModuleCat.{u} R`)**:
- `ModuleCat.isStrongGenerator_self`, `ModuleCat.instIsLocallyFinitelyPresentable`, `ModuleCat.isFinitelyPresentable_iff_finite`: strong generation by `ModuleCat.of R R`, local finite presentability of `ModuleCat.{u} R`, and finite-dimensionality characterization of finitely presentable vector spaces over `[Field K]`.
- **Semimodules over a semiring (`SemimoduleCat.{u} S`)**:
- `SemimoduleCat.strongEpi_iff_surjective`, `SemimoduleCat.isSeparator_self`, `SemimoduleCat.isStrongGenerator_self`, `SemimoduleCat.instIsLocallyFinitelyPresentable`, `SemimoduleCat.isFinitelyPresentable_iff_finite`: characterization of strong epimorphisms as surjective linear maps, local finite presentability of `SemimoduleCat.{u} S`, and finite-carrier characterization of finitely presentable `S`-semimodules when `[Finite S]`.
- **Concrete `[Nontrivial]` separation checks**:
- `Pointed.instNontrivial`, `Pointed.exists_nontrivial_isFinitelyPresentable_and_not`, `CategoryTheory.Action.instNontrivialType`, `CategoryTheory.Action.exists_nontrivial_isFinitelyPresentable_and_not_of_finite`, `CategoryTheory.Action.exists_nontrivial_isFinitelyPresentable_and_not`, `ModuleCat.instNontrivialOfNontrivial`, `ModuleCat.not_isFinitelyPresentable_finsupp_nat`, `ModuleCat.exists_nontrivial_isFinitelyPresentable_and_not`, `ModuleCat.exists_nontrivial_isFinitelyPresentable_and_not_rat`, `SemimoduleCat.instNontrivialOfNontrivial`, `SemimoduleCat.not_isFinitelyPresentable_finsupp_nat`, `SemimoduleCat.exists_nontrivial_isFinitelyPresentable_and_not`, `SemimoduleCat.exists_nontrivial_isFinitelyPresentable_and_not_boolSemifield`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Stability of `κ`-Pure Morphisms and Accessibility of the Pure Wide Subcategory

`PaperLib.CategoryTheory.Presentable.CardinalPure` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/CardinalPure.lean) · 17 public theorems · 6 definitions · 969 lines

This module extends `Mathlib.CategoryTheory.Presentable.CardinalPure` with the stability properties of `κ`-pure morphisms, the wide subcategory `CardinalPureSubcategory C κ` of `κ`-pure morphisms (and its finitary specialization `PureSubcategory.{w} C` at `κ = ℵ₀`), creation and preservation of `κ`-filtered colimits by the forgetful inclusion `cardinalPureInclusion C κ`, and the theorem of Adámek and Rosický that `CardinalPureSubcategory C κ` is an accessible category whenever `C` is `κ`-accessible.

**Main declarations**

- `CategoryTheory.instFactIsRegularAleph0`: global `Fact` instance recording regularity of `ℵ₀`.
- `CategoryTheory.CardinalPureSubcategory`, `CategoryTheory.cardinalPureInclusion`: the wide subcategory of `κ`-pure morphisms in `C` and its faithful inclusion functor into `C`.
- `CategoryTheory.PureSubcategory`, `CategoryTheory.pureInclusion`: the `ℵ₀`-pure wide subcategory and its inclusion functor.
- `CategoryTheory.CardinalPureSubcategory.isIso_iff`: a morphism in `CardinalPureSubcategory C κ` is an isomorphism if and only if its underlying morphism in `C` is an isomorphism.
- `CategoryTheory.instIsStableUnderRetractsIsCardinalPure`: `κ`-pure morphisms are stable under retracts in `Arrow C`.
- `CategoryTheory.instIsStableUnderCobaseChangeIsCardinalPure`: in a `κ`-accessible category with pushouts, `κ`-pure morphisms are stable under cobase change.
- `CategoryTheory.instIsStableUnderFiniteCoproductsIsCardinalPure`, `CategoryTheory.instIsStableUnderCoproductsIsCardinalPureAleph0`: stability of `κ`-pure morphisms under finite coproducts and of `ℵ₀`-pure morphisms under `w`-small coproducts.
- `CategoryTheory.instIsStableUnderFilteredColimitsIsCardinalPureAleph0`, `CategoryTheory.instIsStableUnderTransfiniteCompositionIsCardinalPureAleph0`: stability of `ℵ₀`-pure morphisms under `w`-small filtered colimits and transfinite compositions.
- `CategoryTheory.isCardinalPure_ι_app_of_isColimit`, `CategoryTheory.isCardinalPure_desc_of_isColimit`: `κ`-filtered colimit coprojections and induced mediating morphisms out of diagrams of `κ`-pure morphisms are `κ`-pure.
- `CategoryTheory.instHasColimitsOfShapeCardinalPureSubcategory`, `CategoryTheory.instPreservesColimitsOfShapeCardinalPureInclusion`, `CategoryTheory.instReflectsColimitsOfShapeCardinalPureInclusion`, `CategoryTheory.instHasCardinalFilteredColimitsCardinalPureSubcategory`, `CategoryTheory.instIsCardinalAccessibleCardinalPureInclusion`: `κ`-filtered colimits in `CardinalPureSubcategory C κ` and `κ`-accessibility of `cardinalPureInclusion C κ`.
- `CategoryTheory.isCardinalPresentable_of_cardinalPureSubcategory`: any `μ`-presentable object of `C` (`κ ≤ μ`) remains `μ`-presentable in `CardinalPureSubcategory C κ`.
- `CategoryTheory.instIsAccessibleCategoryCardinalPureSubcategory`, `CategoryTheory.isAccessibleCategory_cardinalPureSubcategory`, `CategoryTheory.instIsAccessibleCardinalPureInclusion`: when `C` is `κ`-accessible, `CardinalPureSubcategory C κ` is an accessible category and `cardinalPureInclusion C κ` is an accessible functor.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Adámek & Rosický 1993](https://doi.org/10.1090/s0002-9947-1993-1085935-2), *On Injectivity in Locally Presentable Categories*


### Completeness, Strong Epi-Mono Factorizations, Adjoint Functors, and Limit Decomposition

`PaperLib.CategoryTheory.Presentable.Completeness` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Completeness.lean) · 27 public theorems · 18 definitions · 932 lines

We establish the completeness and factorization theory of locally presentable categories together with the Adámek–Rosický adjoint functor theorem and the countably codirected limit decomposition:

1. **Completeness of locally presentable categories**: Using density of the small full subcategory of `κ`-presentable objects, the restricted Yoneda embedding is reflective into a presheaf category `Aᵒᵖ ⥤ Type w`, yielding all `w`-small limits in `C`.
2. **Strong epimorphism–monomorphism factorizations**: Any complete, well-powered category admits strong epi-mono factorizations by taking the infimum in `Subobject Y` of all subobjects through which `f : X ⟶ Y` factors; in particular, every locally presentable category has strong epi-mono factorizations.
3. **Adámek–Rosický Adjoint Functor Theorem**: Between locally presentable categories, a functor `F : C ⥤ D` is a right adjoint if and only if it is accessible and preserves `w`-small limits.
4. **Countably codirected posets and countable-subcategory limit decomposition**: We define `CategoryTheory.IsCountablyCodirected`, relate it to `(Order.succ ℵ₀)`-filteredness of the opposite poset, prove cofinality/initiality criteria for countable unions and downward-initial subsets, prove that a functor preserving countable limits and countably codirected poset limits preserves all small limits, and prove that preservation of equalizers and countable products implies preservation of all countable-category limits.
5. **Concrete nontrivial witnesses**: Explicit verification on `Type u`, `Discrete (ULift.{u} PUnit.{1}) ⥤ Type u`, and `{ o : Ordinal // o < Ordinal.omega 1 }ᵒᵈ`.

**Main declarations**

- `CategoryTheory.hasLimitsOfSize_of_isCardinalLocallyPresentable`, `CategoryTheory.hasLimitsOfSize_of_isLocallyPresentable`: completeness of locally `κ`-presentable and locally presentable categories.
- `CategoryTheory.Subobject.sInf_factors`: characterization of factorization through an arbitrary infimum of subobjects.
- `CategoryTheory.hasStrongEpiMonoFactorisations_of_hasLimits_of_wellPowered`, `CategoryTheory.hasStrongEpiMonoFactorisations_of_isCardinalLocallyPresentable`, `CategoryTheory.hasStrongEpiMonoFactorisations_of_isLocallyPresentable`: existence of strong epi-mono factorizations in complete well-powered and locally presentable categories.
- `CategoryTheory.Functor.isAccessible_of_isRightAdjoint`, `CategoryTheory.Functor.isRightAdjoint_of_isAccessible_of_preservesLimits`, `CategoryTheory.Functor.isRightAdjoint_iff_isAccessible_and_preservesLimits`: the Adámek–Rosický Adjoint Functor Theorem for locally presentable categories.
- `CategoryTheory.instFactIsRegularSuccAleph0`, `CategoryTheory.IsCountablyCodirected`, `CategoryTheory.isCountablyCodirected_iff`, `CategoryTheory.isCountablyCodirected_iff_of_orderIso`, `CategoryTheory.IsCountablyCodirected.nonempty`, `CategoryTheory.IsCountablyCodirected.isCofiltered`, `CategoryTheory.IsCountablyCodirected.iff_isCardinalFiltered_op_succ_aleph0`, `CategoryTheory.IsCountablyCodirected.exists_initial_of_iUnion_eq_univ`, `CategoryTheory.initial_incl_of_isInitial`, `CategoryTheory.isCofiltered_subtype_of_isInitial`, `CategoryTheory.isCountablyCodirected_subtype_of_isInitial`: countably codirected posets, countable union initiality, and initiality of downward-initial subposets.
- `CategoryTheory.preservesLimitsOfSize_of_preserves_countable_and_countablyCodirected`, `preservesLimitsOfShape_of_countableCategory_of_preservesEqualizers_and_countableProducts`: decomposition of arbitrary small limits into countable limits and countably codirected poset limits, and equalizer–countable-product reduction for countable-category limits.
- `CategoryTheory.hasLimitsOfSize_type`, `CategoryTheory.hasStrongEpiMonoFactorisations_type`, `CategoryTheory.hasLimitsOfSize_discretePUnitFunctorType`, `CategoryTheory.hasStrongEpiMonoFactorisations_discretePUnitFunctorType`, `CategoryTheory.isRightAdjoint_coyoneda_ulift_bool`, `CategoryTheory.isRightAdjoint_evaluation_discretePUnitFunctorType`, `CategoryTheory.not_isRightAdjoint_const_pempty`, `CategoryTheory.isCountablyCodirected_omegaOneDual`: concrete nontrivial witnesses.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*


### Completeness, Adjoint Criteria, and Finite Diagram Categories for Presentable Categories

`PaperLib.CategoryTheory.Presentable.DiagramCategories` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/DiagramCategories.lean) · 49 public theorems · 14 definitions · 1,018 lines

We develop the global limit, colimit, adjoint, and diagram-category theory of accessible and locally presentable categories following Gabriel–Ulmer and Adámek–Rosický:

1. **Restricted Yoneda embedding**: for `[IsCardinalAccessibleCategory.{w} C κ]`, the `w`-small dense model `PresentableSmallModel C κ` with inclusion `presentableSmallInclusion C κ` yields a fully faithful, limit-preserving, `κ`-accessible functor `presentableRestrictedYoneda C κ`.
2. **Testing `κ`-filtered colimits**: a cocone over an essentially `w`-small `κ`-filtered diagram in `C` is colimiting iff `coyoneda.obj (op K)` maps it to a colimit cocone for every `κ`-presentable `K : C` (with `ℵ₀` specialization).
3. **Adjoint criterion**: for `adj : F ⊣ G` out of a `κ`-accessible category `C`, `F.PreservesCardinalPresentable κ ↔ G.IsCardinalAccessible κ`.
4. **Completeness, cocompleteness, and adjoint functor theorem**: locally `κ`-presentable categories have `{w, w}`-limits, finite limits, and pullbacks; `{w, w}`-complete `κ`-accessible categories are locally `κ`-presentable; and `{w, w}`-limit-preserving accessible functors from locally presentable categories to accessible categories admit left adjoints.
5. **Functor, arrow, and finite diagram categories**: unconditional local presentability of `J ⥤ B`, `Jᵒᵖ ⥤ B`, `Arrow B`, and `D ⥤ B`, plus objectwise presentability criteria and categorical equivalences `(D ⥤ B)_κ ≌ (D ⥤ B_κ)`, `(D ⥤ B)_{ℵ₀} ≌ (D ⥤ B_{ℵ₀})`, `(Arrow B)_κ ≌ Arrow (B_κ)`, and `(Arrow B)_{ℵ₀} ≌ Arrow (B_{ℵ₀})`.
6. **Concrete witnesses**: `[Nontrivial (Arrow (Type 0))]`, `Arrow.mk ↾Bool.not`, and `Arrow.mk ↾Nat.succ`.

**Main declarations**

- `CategoryTheory.PresentableSmallModel`, `CategoryTheory.presentableSmallInclusion`, `CategoryTheory.presentableRestrictedYoneda`: `w`-small dense subcategory of `κ`-presentable representatives and fully faithful `κ`-accessible limit-preserving restricted Yoneda functor.
- `CategoryTheory.isColimit_iff_forall_isCardinalPresentable`, `CategoryTheory.isColimit_iff_forall_isFinitelyPresentable`, `CategoryTheory.isColimit_iff_forall_isFinitelyPresentable_of_small`: testing `κ`-filtered and filtered colimits via `coyoneda.obj (op K)`.
- `CategoryTheory.Functor.PreservesFinitelyPresentable`, `CategoryTheory.Adjunction.preservesCardinalPresentable_iff_isCardinalAccessible`, `CategoryTheory.Adjunction.preservesFinitelyPresentable_iff_isFinitelyAccessible`, `CategoryTheory.Adjunction.preservesFinitelyPresentable_iff_preservesFilteredColimitsOfSize`: adjoint criterion for `κ`-accessible and finitely accessible functors.
- `CategoryTheory.IsCardinalLocallyPresentable.hasLimitsOfSize`, `CategoryTheory.IsLocallyPresentable.hasLimitsOfSize`, `CategoryTheory.hasLimitsOfSize_of_isLocallyFinitelyPresentable`, `CategoryTheory.hasFiniteLimits_of_isCardinalLocallyPresentable`, `CategoryTheory.hasFiniteLimits_of_isLocallyPresentable`, `CategoryTheory.hasFiniteLimits_of_isLocallyFinitelyPresentable`, `CategoryTheory.hasPullbacks_of_isCardinalLocallyPresentable`, `CategoryTheory.hasPullbacks_of_isLocallyPresentable`, `CategoryTheory.hasPullbacks_of_isLocallyFinitelyPresentable`, `CategoryTheory.hasLimits_of_isLocallyFinitelyPresentable`: completeness of locally presentable categories.
- `CategoryTheory.isRightAdjoint_of_hasLimitsOfSize_of_isAccessible`, `CategoryTheory.hasColimitsOfSize_of_isCardinalAccessibleCategory_of_hasLimitsOfSize`, `CategoryTheory.isCardinalLocallyPresentable_of_hasLimitsOfSize`, `CategoryTheory.isLocallyFinitelyPresentable_of_hasLimitsOfSize`, `CategoryTheory.isLocallyPresentable_of_hasLimitsOfSize`, `CategoryTheory.isRightAdjoint_of_isCardinalAccessible`, `CategoryTheory.isRightAdjoint_of_isAccessible`, `CategoryTheory.isRightAdjoint_of_isFinitelyAccessible`, `CategoryTheory.preservesCardinalPresentable_leftAdjoint_of_isCardinalAccessible`: cocompleteness of complete accessible categories and accessible adjoint functor theorems.
- `CategoryTheory.isCardinalLocallyPresentable_presheaf_of_small`, `CategoryTheory.isCardinalLocallyPresentable_functor_of_small`, `CategoryTheory.isLocallyPresentable_functor_of_small`, `CategoryTheory.isLocallyFinitelyPresentable_functor_of_small`, `CategoryTheory.isCardinalLocallyPresentable_functor_of_essentiallySmall`, `CategoryTheory.isLocallyFinitelyPresentable_functor_of_essentiallySmall`, `CategoryTheory.isCardinalLocallyPresentable_arrow`, `CategoryTheory.isLocallyFinitelyPresentable_arrow`, `CategoryTheory.isLocallyPresentable_arrow`, `CategoryTheory.isLocallyFinitelyPresentable_functor_of_finCategory`: unconditional local presentability of functor, presheaf, arrow, and finite-diagram categories.
- `CategoryTheory.Arrow.isCardinalPresentable_iff`, `CategoryTheory.Arrow.isFinitelyPresentable_iff`, `CategoryTheory.isCardinalPresentableArrowEquiv`, `CategoryTheory.isFinitelyPresentableArrowEquiv`, `CategoryTheory.isCardinalPresentable_functor_iff_of_hasCardinalLT_arrow`, `CategoryTheory.isFinitelyPresentable_functor_iff`, `CategoryTheory.isCardinalPresentableFunctorEquiv`, `CategoryTheory.isFinitelyPresentableFunctorEquiv`: objectwise presentability and equivalences.
- `CategoryTheory.nontrivial_arrow_type`, `CategoryTheory.isFinitelyPresentable_arrow_bool_not`, `CategoryTheory.not_isFinitelyPresentable_arrow_nat_succ`, `CategoryTheory.exists_isFinitelyPresentable_and_not_isFinitelyPresentable_arrow_type`: concrete witnesses on `Arrow (Type 0)`, proved under standard Lean axioms.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Makkai & Pitts 1987](https://doi.org/10.1090/s0002-9947-1987-0869216-2), *Some Results on Locally Finitely Presentable Categories*


### Accessibility of Equifier Categories

`PaperLib.CategoryTheory.Presentable.Equifier` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Equifier.lean) · 7 public theorems · 10 definitions · 1,052 lines

Given a parallel pair of functors `F G : K ⥤ L` and a parallel pair of natural transformations `φ ψ : F ⟶ G`, the **equifier** `CategoryTheory.Equifier φ ψ` is the full subcategory of `K` spanned by objects `X` at which `φ.app X = ψ.app X` (`CategoryTheory.ObjectProperty.equifier φ ψ`).

**Main declarations**

- `CategoryTheory.ObjectProperty.equifier`, `CategoryTheory.Equifier`, `CategoryTheory.Equifier.forget`: the equifier property, full subcategory, and forgetful functor.
- `CategoryTheory.ObjectProperty.isClosedUnderColimitsOfShape_equifier`, `CategoryTheory.Equifier.instHasColimitsOfShape`, `CategoryTheory.Equifier.instHasCardinalFilteredColimits`: colimit closure and existence in `Equifier φ ψ` when `F` preserves colimits of shape `J` (resp. is `κ`-accessible).
- `CategoryTheory.Equifier.isCardinalPresentable_of_obj`: an object `E : Equifier φ ψ` with `κ`-presentable underlying object `E.obj` is `κ`-presentable in `Equifier φ ψ`.
- `CategoryTheory.Equifier.isCardinalAccessibleCategory`, `CategoryTheory.Equifier.isCardinalPresentable_iff`: the asymmetric Equifier Accessibility Theorem (`κ`-accessibility of `Equifier φ ψ` and exact characterization of its `κ`-presentable objects).
- `CategoryTheory.Equifier.nat_isCardinalAccessible_and_presentable_witness`, `CategoryTheory.Equifier.not_isClosedUnderColimits_when_F_fails`: a concrete accessibility example and a sharpness counterexample on `Type 0`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Positselski 2023](https://doi.org/10.48550/arxiv.2310.16773), *Notes on limits of accessible categories*; [Positselski 2025](https://doi.org/10.1007/s10474-025-01538-y), *The categories of corings and coalgebras over a ring are locally countably presentable*


### Finitely Generated Objects and Filtered Colimits of Regular Monomorphisms

`PaperLib.CategoryTheory.Presentable.FinitelyGenerated` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/FinitelyGenerated.lean) · 20 public theorems · 11 definitions · 940 lines

This module develops the theory of finitely generated objects and filtered colimits of regular monomorphisms in locally finitely presentable categories following Adámek and Rosický, proved unconditionally under standard Lean axioms:

1. **Finitely generated objects**: objects `X : C` whose covariant hom-functor `coyoneda.obj (op X)` preserves small filtered colimits of diagrams of monomorphisms. Every finitely presentable object is finitely generated, and finitely generated objects are closed under isomorphism.
2. **Extremal quotients and subobject colimits**: in any locally finitely presentable category `C`, filtered colimits of monomorphisms have monomorphic coprojections and monomorphic mediating morphisms into monomorphic cocones; finitely generated objects are closed under extremal quotients and coincide with extremal quotients of finitely presentable objects; and every object `X : C` is the filtered colimit of its directed poset of finitely generated subobjects.
3. **Filtered colimits of regular monomorphisms**: in any locally finitely presentable category `C`, filtered colimits of regular monomorphisms have regular monomorphic colimit coprojections, and mediating morphisms into cocones of regular monomorphisms are regular monomorphisms.
4. **Concrete witnesses in `Type u`**: `Type u` is locally finitely presentable, `X : Type u` is finitely generated if and only if `Finite X`, `ULift.{u} (Fin n)` is finitely generated, and `ULift.{u} ℕ` is not finitely generated.

**Main definitions**

- `PaperLib.CategoryTheory.IsFinitelyGenerated`: objects whose covariant hom-functor preserves small filtered colimits of monomorphisms.
- `PaperLib.CategoryTheory.finitelyGeneratedSubobjectDiagram`, `PaperLib.CategoryTheory.finitelyGeneratedSubobjectCocone`, `PaperLib.CategoryTheory.isColimitFinitelyGeneratedSubobjectCocone`: canonical filtered diagram and colimit cocone of finitely generated subobjects of an object.

**Main results**

- `PaperLib.CategoryTheory.IsFinitelyGenerated.ofJointlySurjectiveAndInjective`, `PaperLib.CategoryTheory.IsFinitelyGenerated.exists_hom_of_isColimit`, `PaperLib.CategoryTheory.IsFinitelyGenerated.exists_eq_of_isColimit`, `PaperLib.CategoryTheory.isFinitelyGenerated_of_iso`, `PaperLib.CategoryTheory.isFinitelyGenerated_iff_of_iso`, `PaperLib.CategoryTheory.instIsFinitelyGeneratedOfIsFinitelyPresentable`: factorization, local injectivity, isomorphism invariance, and inclusion of finitely presentable objects.
- `PaperLib.CategoryTheory.mono_iota_of_isFiltered_mono`, `PaperLib.CategoryTheory.mono_desc_of_isColimit`, `PaperLib.CategoryTheory.isFinitelyGenerated_of_extremalEpi`, `PaperLib.CategoryTheory.isFinitelyGenerated_iff_exists_extremalEpi`: monomorphic filtered colimit legs and mediating maps, closure under extremal epimorphisms, and characterization as extremal quotients of finitely presentable objects.
- `PaperLib.CategoryTheory.instIsFilteredFinitelyGeneratedSubobject`, `PaperLib.CategoryTheory.exists_isColimit_finitelyGenerated_subobjects`: directedness and colimit presentation of every object by its finitely generated subobjects.
- `PaperLib.CategoryTheory.isRegularMono_iota_of_isColimit`, `PaperLib.CategoryTheory.isRegularMono_desc_of_isColimit`: stability of regular monomorphisms under filtered colimits.
- `PaperLib.CategoryTheory.isLocallyFinitelyPresentable_type`, `PaperLib.CategoryTheory.finite_iff_isFinitelyGenerated_type`, `PaperLib.CategoryTheory.isFinitelyGenerated_ulift_fin`, `PaperLib.CategoryTheory.not_isFinitelyGenerated_ulift_nat`: concrete witnesses in `Type u`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Makkai & Pitts 1987](https://doi.org/10.1090/s0002-9947-1987-0869216-2), *Some Results on Locally Finitely Presentable Categories*


### Accessibility of Inserter and Lax-Equalizer Categories

`PaperLib.CategoryTheory.Presentable.Inserter` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Inserter.lean) · 7 public theorems · 12 definitions · 1,407 lines

Given a parallel pair of functors `F G : K ⥤ L`, Mathlib's `CategoryTheory.Inserter F G` (equivalently `CategoryTheory.LaxEqualizer F G` via `LaxEqualizer.equivInserter`) has objects `(X, φ)` with `X : K` and `φ : F.obj X ⟶ G.obj X`, and morphisms `f : X ⟶ Y` in `K` satisfying `F.map f ≫ ψ = φ ≫ G.map f`.

**Main declarations**

- `CategoryTheory.Inserter.locallySmall`: local `w`-smallness of `Inserter F G` whenever `K` is locally `w`-small.
- `CategoryTheory.Inserter.isCardinalAccessibleCategory`, `CategoryTheory.Inserter.isCardinalPresentable_iff`: Positselski's asymmetric Inserter Accessibility Theorem on `Inserter F G`.
- `CategoryTheory.LaxEqualizer.isCardinalAccessibleCategory`, `CategoryTheory.LaxEqualizer.isCardinalPresentable_iff`: transferred statements for `LaxEqualizer F G`.
- `CategoryTheory.Inserter.nat_succ_isCardinalAccessible_and_presentable_witness`, `CategoryTheory.Inserter.not_unique_coproduct_lift_when_F_fails`: concrete `[Nontrivial]` positive and sharpness witnesses on `Type 0`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Positselski 2023](https://doi.org/10.48550/arxiv.2310.16773), *Notes on limits of accessible categories*; [Positselski 2025](https://doi.org/10.1007/s10474-025-01538-y), *The categories of corings and coalgebras over a ring are locally countably presentable*


### Colimit Creation and Presentable Objects in Inserter Categories

`PaperLib.CategoryTheory.Presentable.InserterColimits` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/InserterColimits.lean) · 3 public theorems · 2 definitions · 135 lines

Given a parallel pair of functors `F G : K ⥤ L`, the forgetful projection `Inserter.proj F G : Inserter F G ⥤ K` creates colimits of every shape `J` preserved by `F` (with no colimit-preservation hypothesis on `G`). Building on `Mathlib.CategoryTheory.Inserter.Limits` (which supplies `coconeOfPreserves`, `isColimitCoconeOfPreserves`, `hasColimitsOfShape`, and `preservesColimitsOfShape_proj`), when `K` has `κ`-filtered colimits and `F` is `κ`-accessible, `Inserter F G` has `κ`-filtered colimits and `Inserter.proj F G` is `κ`-accessible. Moreover, if `G` is also `κ`-accessible, any object `E : Inserter F G` whose underlying object `E.obj` and `F.obj E.obj` are `κ`-presentable is `κ`-presentable in `Inserter F G`.

**Main declarations**

- `CategoryTheory.Inserter.createsColimitProj`, `CategoryTheory.Inserter.createsColimitsOfShapeProj`: creation of `J`-shaped colimits by `Inserter.proj F G` when `F` preserves them.
- `CategoryTheory.Inserter.hasCardinalFilteredColimits`, `CategoryTheory.Inserter.isCardinalAccessible_proj`: `κ`-filtered colimits in `Inserter F G` and `κ`-accessibility of `Inserter.proj F G`.
- `CategoryTheory.Inserter.isCardinalPresentable_of_obj`: sufficient condition for `κ`-presentability in `Inserter F G`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Positselski 2023](https://doi.org/10.48550/arxiv.2310.16773), *Notes on limits of accessible categories*


### Local Presentability of Module Categories, Flat Modules, and Epimorphisms

`PaperLib.CategoryTheory.Presentable.ModuleCat` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/ModuleCat.lean) · 39 public theorems · 14 definitions · 1,432 lines

Over an arbitrary associative unital ring `R : Type u`, this module develops the local presentability and accessibility theory of module categories, flat modules, module morphisms, and module epimorphisms (building on `ModuleCat.instIsLocallyFinitelyPresentable` from `PaperLib.CategoryTheory.Presentable.Algebraic`):

1. **Local `κ`-presentability of `ModuleCat.{u} R`**: using `ModuleCat.instIsLocallyFinitelyPresentable`, `ModuleCat.{u} R` is locally `κ`-presentable for every regular cardinal `κ : Cardinal.{u}`. An object `M : ModuleCat.{u} R` is `κ`-presentable in `ModuleCat.{u} R` if and only if `Module.IsCardinalPresentable R M κ` (and finitely presentable iff `Module.FinitePresentation R M`). When `#R < κ`, `IsCardinalPresentable.{u} M κ` is equivalent both to `Module.IsCardinalGenerated R M κ` and to `#M < κ`.
2. **`κ`-accessibility of `FlatModuleCat R`**: the full subcategory `FlatModuleCat R` of left `R`-modules satisfying `Module.IsFlat R` is closed under `u`-small filtered colimits in `ModuleCat.{u} R`. Generalizing `TauCeti.FiniteFreeOver` to `[Ring R]` and `Module.IsFlat R M` shows `FlatModuleCat R` is finitely accessible, hence `κ`-accessible for every regular cardinal `κ : Cardinal.{u}` via `Cardinal.SharplyLT.aleph0_of_lt`, with `κ`-presentable objects precisely those flat modules that are `κ`-presentable in `ModuleCat.{u} R`.
3. **Local `κ`-presentability of `Arrow (ModuleCat.{u} S)` and `ModuleCat.EpiArrow S`**: for an arbitrary ring `S : Type u` and regular cardinal `κ : Cardinal.{u}`, `Arrow (ModuleCat.{u} S)` and its full subcategory `ModuleCat.EpiArrow S` of epimorphisms are locally `κ`-presentable, and in both categories an object is `κ`-presentable if and only if both domain and codomain are `κ`-presentable left `S`-modules.
4. **Concrete `[Nontrivial]` witnesses**: positive and negative witnesses on `ModuleCat.{0} (ZMod 2)`, `FlatModuleCat ℤ` (showing `ℚ` is `ℵ₁`-presentable but not `ℵ₀`-presentable), and `ModuleCat.EpiArrow ℤ`.

**Main declarations**

- `Cardinal.SharplyLT.aleph0_of_lt`: every regular cardinal `κ > ℵ₀` satisfies `Cardinal.SharplyLT ℵ₀ κ`.
- `CategoryTheory.ObjectProperty.isCardinalPresentable_of_isClosedUnderCardinalFilteredColimits`: any object in an accessibly embedded full subcategory whose underlying object is `κ`-presentable remains `κ`-presentable.
- `ModuleCat.isCardinalLocallyPresentable`, `ModuleCat.isLocallyPresentable`: local `κ`-presentability and local presentability of `ModuleCat.{u} R`.
- `ModuleCat.isCardinalPresentable_finsupp`, `ModuleCat.isCardinalPresentable_iff_moduleIsCardinalPresentable`, `ModuleCat.isFinitelyPresentable_iff_finitePresentation`, `ModuleCat.isCardinalPresentable_iff_isCardinalGenerated_of_card_lt`, `ModuleCat.isCardinalPresentable_iff_card_lt`: exact algebraic and cardinality characterizations of `κ`-presentable objects in `ModuleCat.{u} R`.
- `ModuleCat.isFlat`, `FlatModuleCat`: the flat-module full subcategory of `ModuleCat.{u} R`.
- `FlatModuleCat.instIsFinitelyAccessibleCategory`, `FlatModuleCat.instIsCardinalAccessibleCategory`, `FlatModuleCat.instIsAccessibleCategory`, `FlatModuleCat.isCardinalPresentable_iff`, `FlatModuleCat.isCardinalPresentable_iff_moduleIsCardinalPresentable`, `FlatModuleCat.isFinitelyPresentable_iff_finite_projective`: accessibility and presentable-object characterizations for `FlatModuleCat R`.
- `ModuleCat.Arrow.isCardinalLocallyPresentable`, `ModuleCat.Arrow.isCardinalPresentable_iff`, `ModuleCat.epiArrowProperty`, `ModuleCat.EpiArrow`, `ModuleCat.EpiArrow.instIsCardinalLocallyPresentable`, `ModuleCat.EpiArrow.isCardinalPresentable_iff`: local `κ`-presentability and `κ`-presentable characterizations for `Arrow (ModuleCat.{u} S)` and `ModuleCat.EpiArrow S`.
- `ModuleCat.isFinitelyPresentable_zmod_two`, `ModuleCat.not_isFinitelyPresentable_finsupp_zmod_two`, `ModuleCat.isCardinalPresentable_finsupp_zmod_two_aleph_one`, `FlatModuleCat.not_isFinitelyPresentable_rat`, `FlatModuleCat.isCardinalPresentable_rat_aleph_one`, `ModuleCat.EpiArrow.isFinitelyPresentable_id_int`, `ModuleCat.EpiArrow.not_isFinitelyPresentable_id_rat`, `ModuleCat.EpiArrow.isCardinalPresentable_id_rat_aleph_one`: concrete `[Nontrivial]` witnesses.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Stenström 1975](https://doi.org/10.1007/978-3-642-66066-5), *Rings of quotients*; [Lazard 1969](https://doi.org/10.24033/bsmf.1675), *Autour de la platitude*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*


### $\omega$-Cocontinuous Functors, Closure Properties, and Filtered-Colimit Stability

`PaperLib.CategoryTheory.Presentable.OmegaCocontinuous` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/OmegaCocontinuous.lean) · 88 public theorems · 39 definitions · 1,053 lines

We develop the category `OmegaCocontFunctor.{w', w} C D` of functors `C ⥤ D` preserving `{w', w}`-small filtered colimits (`ω`-cocontinuous functors), parameterized explicitly by `{w', w}` so `Type u`-valued functors operate canonically at `{u, u}`.

**Main declarations**

- `CategoryTheory.OmegaCocontFunctor`, `instCategory`, `inclusion`, `fullyFaithfulInclusion`, `isoMk`: full subcategory of `{w', w}`-filtered-colimit preserving functors `C ⥤ D`.
- `CategoryTheory.Limits.preservesColimitsOfShape_of_preservesFilteredColimitsOfSize`, `preservesColimitsOfShape_nat_of_preservesFilteredColimitsOfSize`, `shrink`, `shrinkFunctor`, `preservesColimitsOfShape_nat`: universe shrinking and sequential (`ℕ`) colimit preservation.
- `CategoryTheory.Limits.preservesFilteredColimitsOfSize_{const,prod',prod,piEval,pi'}`, `preservesColimitsOfSize_{prodFst,prodSnd}`, `preservesFilteredColimitsOfSize_{uncurry_binaryProductFunctor,sumFunctor}`: preservation laws.
- `CategoryTheory.OmegaCocontFunctor.{id,comp,const,constFunctor,piEval,piFan}`, `{zeroType,oneType,sumType,prodType,evalFunctor}`: closure constructors and `@[simp]`/`_def` API.
- `CategoryTheory.OmegaCocontFunctor.{preservesFilteredColimitsOfSize_colimit,colimitCocone}`, `isColimitColimitCocone`, `instHasColimitsOfShape`, `instPreservesColimitsOfShapeInclusion`, `instPreservesColimitsOfShapeEvalFunctor`: pointwise colimits in `OmegaCocontFunctor`.
- `CategoryTheory.Functor.hasFiniteSupport_of_preservesFilteredColimitsOfSize`, `CategoryTheory.Functor.preservesFilteredColimitsOfSize_iff_hasFiniteSupport`, `not_preservesFilteredColimitsOfSize_powersetFunctor`, `idTypeWitness`, `sumIdTypeWitness`, `prodIdTypeWitness`: finite-support equivalence and `Type u` witnesses.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525865), *Handbook of Categorical Algebra: Volume 2, Categories and Structures*


### Pointwise Filtered-Colimit Evaluation and Adámek Chain Stability

`PaperLib.CategoryTheory.Presentable.OmegaCocontinuousEvaluation` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/OmegaCocontinuousEvaluation.lean) · 41 public theorems · 9 definitions · 822 lines

We establish pointwise filtered-colimit evaluation for diagrams of $\omega$-cocontinuous functors and prove filtered-colimit stability of Adámek's initial $\omega$-chains and initial algebra carriers.

**Main declarations**

- `CategoryTheory.OmegaCocontFunctor.evalFunctorComp`: pointwise evaluation functor `P ⥤ D` sending `p ↦ (H.obj p).obj (X.obj p)` for `H : P ⥤ OmegaCocontFunctor.{w', w} C D` and `X : P ⥤ C`.
- `CategoryTheory.OmegaCocontFunctor.preservesColimitsOfShape_evalFunctorComp`, `CategoryTheory.OmegaCocontFunctor.preservesFilteredColimitsOfSize_evalFunctorComp`: filtered-colimit preservation of `evalFunctorComp H X` via diagonal finality and Fubini interchange.
- `CategoryTheory.OmegaCocontFunctor.adamekChainObjMap`, `CategoryTheory.OmegaCocontFunctor.adamekChainObjFunctor`, `CategoryTheory.OmegaCocontFunctor.preservesColimitsOfShape_adamekChainObjFunctor`, `CategoryTheory.OmegaCocontFunctor.preservesFilteredColimitsOfSize_adamekChainObjFunctor`: functoriality and inductive filtered-colimit preservation of stage `n : ℕ` of Adámek's initial $\omega$-chain.
- `CategoryTheory.OmegaCocontFunctor.adamekChainFunctor`, `CategoryTheory.OmegaCocontFunctor.adamekAlgebraCarrierFunctor`, `CategoryTheory.OmegaCocontFunctor.preservesColimitsOfShape_adamekAlgebraCarrierFunctor`, `CategoryTheory.OmegaCocontFunctor.preservesFilteredColimitsOfSize_adamekAlgebraCarrierFunctor`: functoriality and filtered-colimit preservation of Adámek initial algebra carriers via Fubini interchange for sequential and filtered colimits.
- `CategoryTheory.OmegaCocontFunctor.preservesColimitsOfShape_constFunctor`, `CategoryTheory.OmegaCocontFunctor.preservesFilteredColimitsOfSize_constFunctor`: colimit preservation of the constant-functor embedding `constFunctor`.
- `CategoryTheory.OmegaCocontFunctor.constEvalTypeFunctor`, `CategoryTheory.OmegaCocontFunctor.preservesFilteredColimitsOfSize_constEvalTypeFunctor`, `CategoryTheory.OmegaCocontFunctor.constNatStepChainObjFunctor`, `CategoryTheory.OmegaCocontFunctor.constNatStepAlgebraCarrierFunctor`, `CategoryTheory.OmegaCocontFunctor.preservesFilteredColimitsOfSize_constNatStepAlgebraCarrier`, `CategoryTheory.OmegaCocontFunctor.constNatStepAlgebraCarrierIsoULiftNat`: concrete `Type u` instantiations.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Universe Smallness for $\omega$-Cocontinuous Natural Transformations

`PaperLib.CategoryTheory.Presentable.OmegaCocontinuousHom` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/OmegaCocontinuousHom.lean) · 7 public theorems · 6 definitions · 260 lines

We prove, unconditionally under standard Lean axioms, that every natural transformation `α : F ⟶ G` between `k`-ary $\omega$-cocontinuous functors `F, G : CategoryTheory.OmegaCocontFunctor.{u, u} (Fin k → Type u) (Type u)` is uniquely determined by its components at finite-cardinal tuples `fun i ↦ ULift.{u} (Fin (n i))` (`hom_ext_fin`), and deduce that the morphism type `F ⟶ G` is `u`-small (`instSmallHom`, `instSmallHomUnary`).

**Main definitions**

- `PaperLib.CategoryTheory.OmegaCocontFunctor.finRestrict`: restriction of a natural transformation `α : F ⟶ G` to finite-cardinal tuples `fun i ↦ ULift.{u} (Fin (n i))`.

**Main results**

- `PaperLib.CategoryTheory.OmegaCocontFunctor.exists_fin_factorization`: every element `x : F.obj A` factors through some finite-cardinal tuple `fun i ↦ ULift.{u} (Fin (n i))`.
- `PaperLib.CategoryTheory.OmegaCocontFunctor.finRestrict_def`, `PaperLib.CategoryTheory.OmegaCocontFunctor.finRestrict_id`, `PaperLib.CategoryTheory.OmegaCocontFunctor.finRestrict_comp`, `PaperLib.CategoryTheory.OmegaCocontFunctor.finRestrict_eq_iff`: unfolding, identity, composition, and equality lemmas for `finRestrict`.
- `PaperLib.CategoryTheory.OmegaCocontFunctor.hom_ext_fin`: finite-cardinal extensionality for morphisms `α, β : F ⟶ G`.
- `PaperLib.CategoryTheory.OmegaCocontFunctor.finRestrict_injective`: injectivity of `finRestrict`.
- `PaperLib.CategoryTheory.OmegaCocontFunctor.instSmallHom`, `PaperLib.CategoryTheory.OmegaCocontFunctor.instSmallHomUnary`: `Small.{u} (F ⟶ G)` instances for `k`-ary and unary $\omega$-cocontinuous functors on `Type u`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*


### Local Finite Presentability of Partial Orders and Boolean Algebras

`PaperLib.CategoryTheory.Presentable.Ordered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Ordered.lean) · 51 public theorems · 41 definitions · 1,366 lines

Completeness, cocompleteness, forgetful limit and filtered-colimit preservation, morphism characterizations, local finite presentability via single-object strong generators, and the finite presentability classification (`Finite`) for `PartOrd.{u}` and `BoolAlg.{u}`, with concrete `[Nontrivial]` witnesses.

**Main declarations**

- `PartOrd.Sections`, `PartOrd.sectionsCone`, `PartOrd.isLimitSectionsCone`, `PartOrd.isLimitForgetSectionsCone`, `PartOrd.instHasLimitsOfSize`, `PartOrd.instPreservesLimitsOfSizeForget`: sections limits and forgetful limit preservation.
- `PartOrd.ColimitStep`, `PartOrd.ColimitPreorder`, `PartOrd.ColimitCarrier`, `PartOrd.colimitCocone`, `PartOrd.isColimitColimitCocone`, `PartOrd.instHasColimitsOfSize`: explicit colimits via antisymmetrization of reflexive-transitive closure.
- `PartOrd.FilteredColimits.Carrier`, `PartOrd.FilteredColimits.mk`, `PartOrd.FilteredColimits.mk_le_mk_iff`, `PartOrd.FilteredColimits.colimitCocone`, `PartOrd.FilteredColimits.colimitCoconeIsColimit`, `PartOrd.instPreservesFilteredColimitsOfSize`, `PartOrd.isColimit_le_iff_exists`, `PartOrd.isColimit_le_iff_exists'`: filtered colimits.
- `PartOrd.mono_iff_injective`, `PartOrd.instPreservesMonomorphismsForget`, `PartOrd.epi_iff_surjective`, `PartOrd.instPreservesEpimorphismsForget`, `PartOrd.strongEpi_iff_surjective_and_reflTransGen`, `PartOrd.isFinitelyPresentable_of_finite`, `PartOrd.isStrongGenerator_uliftFinTwo`, `PartOrd.instIsLocallyFinitelyPresentable`, `PartOrd.isFinitelyPresentable_iff_finite`: morphisms and local finite presentability.
- `BoolAlg.orderIsoOfBijective`, `BoolAlg.instReflectsIsomorphismsForget`, `BoolAlg.isIso_iff_bijective`, `BoolAlg.sectionsSubalgebra`, `BoolAlg.sectionsLimitCone`, `BoolAlg.instPreservesLimitsOfSizeForget`: isomorphism reflection and limits in `BoolAlg.{u}`.
- `BoolAlg.FilteredColimits.Carrier`, `BoolAlg.FilteredColimits.mk`, `BoolAlg.FilteredColimits.liftBinOp`, `BoolAlg.FilteredColimits.colimitCocone`, `BoolAlg.FilteredColimits.colimitCoconeIsColimit`, `BoolAlg.instPreservesFilteredColimitsOfSize`, `BoolAlg.instReflectsFilteredColimitsOfSize`: Boolean algebra structure on filtered colimits.
- `BoolAlg.forgetIsoCoyoneda`, `BoolAlg.instPreservesMonomorphismsForget`, `BoolAlg.mono_iff_injective`, `BoolAlg.strongEpi_iff_surjective`, `BoolAlg.isFinitelyPresentable_freePUnit`, `BoolAlg.isStrongGenerator_freePUnit`, `BoolAlg.instIsLocallyFinitelyPresentable`, `BoolAlg.isFinitelyPresentable_of_finite`, `BoolAlg.isFinitelyPresentable_iff_finite`: morphisms and local finite presentability.
- `PartOrd.instNontrivial`, `PartOrd.isFinitelyPresentable_uliftFinTwo`, `PartOrd.not_isFinitelyPresentable_uliftNat`, `PartOrd.DiscreteFinTwo`, `PartOrd.epi_and_not_strongEpi_discreteToFinTwo`, `BoolAlg.instNontrivial`, `BoolAlg.isFinitelyPresentable_freePUnit_nontrivial`, `BoolAlg.not_isFinitelyPresentable_freeNat`: concrete `[Nontrivial]` witnesses.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Davey & Priestley 2002](https://doi.org/10.1017/cbo9780511809088), *Introduction to Lattices and Order*; [Johnstone 2002](https://doi.org/10.1093/oso/9780198515982.001.0001), *Sketches of an Elephant: A Topos Theory Compendium*; [Stone 1936](https://doi.org/10.1090/s0002-9947-1936-1501865-8), *The theory of representations for Boolean algebras*


### Presentable Objects in Set-Valued Presheaf Categories and Smallness of Subobjects

`PaperLib.CategoryTheory.Presentable.Presheaf` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Presheaf.lean) · 18 public theorems · 6 definitions · 463 lines

We establish local `κ`-presentability and local finite presentability for covariant and contravariant `Type u`-valued functor categories on small categories, prove finite presentability of corepresentable and representable functors, characterize `κ`-presentable functors `F : C ⥤ Type u` and presheaves `F : Cᵒᵖ ⥤ Type u` via the cardinality of their categories of elements (`#(Σ X, F.obj X) < κ` when `#C < κ` and `#(Arrow C) < κ`), and prove that every locally presentable category has small subobject posets (`WellPowered`).

**Main declarations**

- `CategoryTheory.instIsCardinalLocallyPresentableFunctorType`, `CategoryTheory.instIsLocallyPresentableFunctorType`, `CategoryTheory.instIsLocallyFinitelyPresentableFunctorType`, `CategoryTheory.instIsLocallyFinitelyPresentablePresheafType`, `CategoryTheory.isLocallyFinitelyPresentable_functor_type`, `CategoryTheory.isLocallyFinitelyPresentable_presheaf_type`: local `κ`-presentability and local finite presentability of `C ⥤ Type u` and `Cᵒᵖ ⥤ Type u`.
- `CategoryTheory.instIsCardinalPresentableCoyonedaObj`, `CategoryTheory.instIsFinitelyPresentableCoyonedaObj`, `CategoryTheory.instIsCardinalPresentableYonedaObj`, `CategoryTheory.instIsFinitelyPresentableYonedaObj`: `κ`-presentability and finite presentability of `coyoneda.obj (op X)` and `yoneda.obj X`.
- `CategoryTheory.Functor.Elements.coyonedaCocone`, `CategoryTheory.Functor.Elements.coyonedaCocone_def`, `CategoryTheory.Functor.Elements.isColimitCoyonedaCocone`: canonical colimit presentation of a covariant functor `F : C ⥤ Type v` by corepresentables indexed by `F.Elementsᵒᵖ`.
- `CategoryTheory.hasCardinalLT_arrow_elements`, `CategoryTheory.isCardinalPresentable_functor_type_iff`, `CategoryTheory.isCardinalPresentable_functor_type_iff_of_hasCardinalLT_arrow`, `CategoryTheory.isFinitelyPresentable_functor_type_iff`, `CategoryTheory.isCardinalPresentable_presheaf_type_iff`, `CategoryTheory.isCardinalPresentable_presheaf_type_iff_of_hasCardinalLT_arrow`, `CategoryTheory.isFinitelyPresentable_presheaf_type_iff`: Adámek–Rosický cardinal presentability criterion for covariant and contravariant `Type u`-valued functors.
- `CategoryTheory.small_subobject_of_hasCardinalFilteredGenerator`, `CategoryTheory.small_subobject_of_isCardinalLocallyPresentable`, `CategoryTheory.small_subobject_of_isLocallyPresentable`, `CategoryTheory.wellPowered_of_isCardinalLocallyPresentable`, `CategoryTheory.wellPowered_of_isLocallyPresentable`: smallness of `Subobject B` and well-poweredness of locally presentable categories without pullback assumptions.
- `CategoryTheory.instNontrivialDiscretePUnitFunctorType`, `CategoryTheory.isFinitelyPresentable_const_ulift_bool`, `CategoryTheory.not_isFinitelyPresentable_const_ulift_nat`, `CategoryTheory.exists_isFinitelyPresentable_and_not_isFinitelyPresentable`: concrete `[Nontrivial]` positive and negative finite-presentability witnesses on `Discrete (ULift.{u} PUnit) ⥤ Type u`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Artin, Grothendieck & Verdier 1972](https://doi.org/10.1007/bfb0081551), *Théorie des topos et cohomologie étale des schémas (SGA 4), Tome 1: Théorie des topos (Exposés I à IV)*; [Mac Lane 1998](https://doi.org/10.1007/978-1-4757-4721-8), *Categories for the Working Mathematician*


### Accessibility and Presentability of Indexed Product Categories

`PaperLib.CategoryTheory.Presentable.Product` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Product.lean) · 27 public theorems · 12 definitions · 907 lines

We establish universe-polymorphic colimits in indexed product categories `∀ i : ι, C i`, show that every evaluation projection `Pi.eval C i` preserves existing componentwise colimits, and prove that when `ι` has cardinality strictly smaller than a regular cardinal `κ`:

1. An object `X : ∀ i, C i` is `κ`-presentable if and only if each coordinate `X i` is `κ`-presentable (assuming `HasCardinalFilteredColimits.{w} (C i) κ` for every `i`).
2. The indexed product `∀ i, C i` of `κ`-accessible categories is `κ`-accessible, and the indexed product of locally `κ`-presentable categories is locally `κ`-presentable.
3. Binary products `C₁ × C₂` of `κ`-accessible (resp. locally `κ`-presentable) categories are `κ`-accessible (resp. locally `κ`-presentable), with `(X₁, X₂)` being `κ`-presentable iff both `X₁` and `X₂` are `κ`-presentable.

**Main declarations**

- `CategoryTheory.Pi.coconeOfEval`, `CategoryTheory.Pi.isColimitCoconeOfEval`, `CategoryTheory.Pi.hasColimitsOfShape`, `CategoryTheory.Pi.preservesColimitsOfShape_eval`: universe-polymorphic colimits in `∀ i, C i` and preservation by `Pi.eval C i`.
- `CategoryTheory.Pi.hasCardinalFilteredColimits`: existence of `κ`-filtered colimits in `∀ i, C i` when each `C i` has `κ`-filtered colimits.
- `CategoryTheory.Pi.locallySmall_of_hasCardinalLT`: local `w`-smallness of `∀ i, C i` when `HasCardinalLT ι κ` and each `C i` is locally `w`-small.
- `CategoryTheory.Pi.isCardinalPresentable_of_forall`, `CategoryTheory.Pi.isCardinalPresentable_apply`, `CategoryTheory.Pi.isCardinalPresentable_iff`: exact coordinatewise characterization of `κ`-presentable objects in `∀ i, C i` for `HasCardinalLT ι κ`.
- `CategoryTheory.Pi.isCardinalAccessibleCategory`, `CategoryTheory.Pi.isCardinalLocallyPresentable`: `κ`-accessibility and local `κ`-presentability of `∀ i, C i` for `HasCardinalLT ι κ`.
- `CategoryTheory.Prod.isCardinalPresentable_iff`, `CategoryTheory.Prod.isCardinalAccessibleCategory`, `CategoryTheory.Prod.isCardinalLocallyPresentable`: binary product specializations.
- `CategoryTheory.Pi.isFinitelyPresentable_fin_bool`, `CategoryTheory.Pi.not_isFinitelyPresentable_nat_punit`: concrete examples showing that a finite product of finite types is finitely presentable, together with a sharpness counterexample for `HasCardinalLT ι κ` showing that in `ℕ → Type 0` the constant singleton `fun _ ↦ PUnit` is not finitely presentable.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


### Accessibility and Local Presentability of Categorical Pseudopullbacks

`PaperLib.CategoryTheory.Presentable.Pseudopullback` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Pseudopullback.lean) · 16 public theorems · 23 definitions · 1,076 lines

Given functors `F₁ : K₁ ⥤ L` and `F₂ : K₂ ⥤ L`, Mathlib's `CategoricalPullback F₁ F₂` (notation `F₁ ⊡ F₂`) is the categorical pseudopullback whose objects are triples `(X₁, X₂, θ : F₁ X₁ ≅ F₂ X₂)` and whose morphisms are compatible pairs `(f₁, f₂)`. All results are proved unconditionally under standard Lean axioms (`propext`, `Classical.choice`, `Quot.sound`).

**Main definitions**

- `CategoryTheory.Limits.CategoricalPullback.projProd`, `CategoryTheory.Limits.CategoricalPullback.projProdCompFst`, `CategoryTheory.Limits.CategoricalPullback.projProdCompSnd`: forgetful projection to `K₁ × K₂` and coordinate projection identifications.
- `CategoryTheory.Limits.CategoricalPullback.iteratedInserterOne`, `CategoryTheory.Limits.CategoricalPullback.iteratedInserterTwo`, `CategoryTheory.Limits.CategoricalPullback.iteratedEquifierTarget`, `CategoryTheory.Limits.CategoricalPullback.iteratedEquifierLeft`, `CategoryTheory.Limits.CategoricalPullback.iteratedEquifierRight`, `CategoryTheory.Limits.CategoricalPullback.iteratedEquifierProj`, `CategoryTheory.Limits.CategoricalPullback.toIteratedEquifier`, `CategoryTheory.Limits.CategoricalPullback.fromIteratedEquifier`, `CategoryTheory.Limits.CategoricalPullback.equivIteratedInserterEquifier`, `CategoryTheory.Limits.CategoricalPullback.equivIteratedInserterEquifierCompProj`, `CategoryTheory.Limits.CategoricalPullback.equivIteratedInserterEquifierInvCompProj`: realization of `CategoricalPullback F₁ F₂` as an equifier on two iterated inserters over `K₁ × K₂`.
- `CategoryTheory.Limits.CategoricalPullback.prodFstLiftCocone`, `CategoryTheory.Limits.CategoricalPullback.prodSndLiftCocone`, `CategoryTheory.Limits.CategoricalPullback.isColimitMapCoconeProdFst`, `CategoryTheory.Limits.CategoricalPullback.isColimitMapCoconeProdSnd`, `CategoryTheory.Limits.CategoricalPullback.colimitAuxCoconeFst`, `CategoryTheory.Limits.CategoricalPullback.colimitAuxCoconeSnd`, `CategoryTheory.Limits.CategoricalPullback.isoOfPreserves`, `CategoryTheory.Limits.CategoricalPullback.coconeOfPreserves`, `CategoryTheory.Limits.CategoricalPullback.isColimitCoconeOfPreserves`: cocone lifting and colimit witnessing for `CategoricalPullback F₁ F₂`.

**Main results**

- `CategoryTheory.Limits.CategoricalPullback.projProd_def`, `CategoryTheory.Limits.CategoricalPullback.instFaithfulProjProd`, `CategoryTheory.Limits.CategoricalPullback.instReflectsIsomorphismsProjProd`, `CategoryTheory.Limits.CategoricalPullback.locallySmall`: faithfulness, isomorphism reflection, and local smallness of `CategoricalPullback F₁ F₂`.
- `CategoryTheory.Limits.CategoricalPullback.map_ι_comp_coconeOfPreserves_pt_iso_hom`, `CategoryTheory.Limits.CategoricalPullback.map_ι_comp_coconeOfPreserves_pt_iso_inv`, `CategoryTheory.Limits.CategoricalPullback.instCreatesColimitProjProd`, `CategoryTheory.Limits.CategoricalPullback.instCreatesColimitsOfShapeProjProd`, `CategoryTheory.Limits.CategoricalPullback.hasColimitsOfShape`, `CategoryTheory.Limits.CategoricalPullback.instPreservesColimitsOfShapeProjProd`, `CategoryTheory.Limits.CategoricalPullback.preservesColimitsOfShape_pi₁`, `CategoryTheory.Limits.CategoricalPullback.preservesColimitsOfShape_pi₂`, `CategoryTheory.Limits.CategoricalPullback.hasCardinalFilteredColimits`, `CategoryTheory.Limits.CategoricalPullback.instIsCardinalAccessibleProjProd`, `CategoryTheory.Limits.CategoricalPullback.isCardinalAccessible_pi₁`, `CategoryTheory.Limits.CategoricalPullback.isCardinalAccessible_pi₂`, `CategoryTheory.Limits.CategoricalPullback.isCardinalPresentable_of_components`: colimit creation, filtered colimits, and sufficient presentability criterion.
- `CategoryTheory.Limits.CategoricalPullback.isCardinalAccessibleCategory`, `CategoryTheory.Limits.CategoricalPullback.isCardinalPresentable_iff`, `CategoryTheory.Limits.CategoricalPullback.isCardinalLocallyPresentable`: the Accessible Pseudopullback Theorem and local presentability specialization.
- `CategoryTheory.Limits.CategoricalPullback.natRefl_isCardinalLocallyPresentable_witness`, `CategoryTheory.Limits.CategoricalPullback.not_createsColimit_binaryCoproduct_when_F₁_fails`: concrete `[Nontrivial]` positive and sharpness witnesses on `Type 0`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Positselski 2023](https://doi.org/10.48550/arxiv.2310.16773), *Notes on limits of accessible categories*


### Presheaf Reflection, Completeness, and Reflection Principles for Locally Presentable Categories

`PaperLib.CategoryTheory.Presentable.Reflection` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Reflection.lean) · 30 public theorems · 25 definitions · 953 lines

We establish the Gabriel–Ulmer reflective presheaf embedding and small completeness of locally presentable categories, characterize `κ`-accessibility of right adjoints via preservation of `κ`-presentable objects by their left adjoints, develop small-limit closure and `κ`-pure subobject closure for object properties, prove accessibility and reflectivity of pure-subobject-closed full subcategories, formulate Vopěnka's Principle and Weak Vopěnka's Principle, prove `VP → WVP` and reflectivity of arbitrary small-limit-closed full subcategories under `WVP`, and give concrete separation and sharpness benchmarks on `Type u`.

**Main declarations**

- All declarations below lie in `namespace CategoryTheory`:
- `presentableSmallModel`, `gabrielUlmerEmbedding`, `instReflectiveGabrielUlmerEmbedding`, `exists_reflective_isCardinalAccessible_presheaf_embedding` (with small completeness proved in `PaperLib.CategoryTheory.Presentable.Completeness`).
- `Adjunction.preservesCardinalPresentable_leftAdjoint`, `Adjunction.isCardinalAccessible_rightAdjoint_of_preservesCardinalPresentable`, `Adjunction.isCardinalAccessible_rightAdjoint_iff_preservesCardinalPresentable`.
- `IsCardinalPure.of_le`, `ObjectProperty.IsClosedUnderLimitsOfSize`, `ObjectProperty.IsClosedUnderLimits`, `ObjectProperty.IsClosedUnderCardinalPure`, `ObjectProperty.isAccessibleCategory_of_isClosedUnderCardinalPure`, `Functor.isRightAdjoint_of_preservesLimits_of_isAccessible`.
- `ObjectProperty.reflectiveOfIsClosedUnderLimitsOfIsAccessibleCategory`, `ObjectProperty.isCardinalLocallyPresentable_of_isClosedUnderLimits_of_isAccessibleCategory`, `ObjectProperty.reflectiveOfIsClosedUnderLimitsOfIsClosedUnderCardinalPure`, `ObjectProperty.isCardinalLocallyPresentable_of_isClosedUnderLimits_of_isClosedUnderCardinalPure`, `ObjectProperty.reflectiveOfIsClosedUnderLimitsOfIsClosedUnderSubobjects`, `ObjectProperty.isCardinalLocallyPresentable_of_isClosedUnderLimits_of_isClosedUnderSubobjects`, `ObjectProperty.reflectiveOfIsClosedUnderLimitsOfMono`, `ObjectProperty.isCardinalLocallyPresentable_of_isClosedUnderLimits_of_mono`.
- `VopenkaPrinciple`, `WeakVopenkaPrinciple`, `WeakVopenkaPrinciple.of_vopenkaPrinciple`, `ObjectProperty.reflectiveOfWeakVopenkaPrinciple`, `ObjectProperty.isCardinalLocallyPresentable_of_weakVopenkaPrinciple`, `ObjectProperty.reflectiveOfVopenkaPrinciple`, `ObjectProperty.isCardinalLocallyPresentable_of_vopenkaPrinciple`.
- `subsingletonObjectProperty`, `nonemptyObjectProperty`, `reflectiveSubsingletonObjectProperty`, `isLocallyFinitelyPresentable_subsingletonObjectProperty`, `isAccessibleCategory_nonemptyObjectProperty`, `not_isClosedUnderSubobjects_nonemptyObjectProperty`, `not_isClosedUnderEqualizers_nonemptyObjectProperty`, `not_isClosedUnderLimits_nonemptyObjectProperty`, `not_isRightAdjoint_nonemptyObjectProperty_ι`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Makkai & Paré 1989](https://doi.org/10.1090/conm/104), *Accessible Categories: The Foundations of Categorical Model Theory*; [Adámek & Rosický 1993](https://doi.org/10.1090/s0002-9947-1993-1085935-2), *On Injectivity in Locally Presentable Categories*


### Local Finite Presentability of Relational Structures

`PaperLib.CategoryTheory.Presentable.Relational` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/Relational.lean) · 64 public theorems · 25 definitions · 1,035 lines

Under standard Lean axioms, we develop the category `FirstOrder.Language.RelStructureCat.{u, v} Ω` of relational structures over the purely relational first-order language `FirstOrder.Language.relational Ω` (with no function symbols and `n`-ary relations indexed by `Ω n : Type v`). Using `AlgStructCat` for limits, explicit pushforward-relation colimits over `colimit (F ⋙ forget _)`, and the adjunction chain `discrete ⊣ forget ⊣ indiscrete`, we establish limit and colimit preservation for `forget`, characterize monomorphisms, epimorphisms, and strong epimorphisms, prove local finite presentability via the point and single-tuple generators `pointObj` and `relGenObj`, characterize finitely presentable relational structures as finite carriers with finitely many true relation tuples, and provide concrete `[Nontrivial]` witnesses on directed graphs and unary predicates.

**Main definitions**

- `FirstOrder.Language.relational`: purely relational first-order language on `Ω : ℕ → Type v`.
- `FirstOrder.Language.RelStructureCat`: category of relational `Ω`-structures in `Type u`, defined as `AlgStructCat.{0, v, u} (relational Ω)` with its `ConcreteCategory` instance.
- `FirstOrder.Language.RelStructureCat.ofRel`, `FirstOrder.Language.RelStructureCat.mkHom`: object and morphism constructors for `RelStructureCat`.
- `FirstOrder.Language.RelStructureCat.discrete`, `FirstOrder.Language.RelStructureCat.indiscrete`, `FirstOrder.Language.RelStructureCat.discreteAdjunction`, `FirstOrder.Language.RelStructureCat.indiscreteAdjunction`: discrete and indiscrete structure functors providing left and right adjoints to `forget`.
- `FirstOrder.Language.RelStructureCat.colimitCocone`: explicit pushforward-relation colimit cocone built on `colimit (F ⋙ forget _)`.
- `FirstOrder.Language.RelStructureCat.pointObj`, `FirstOrder.Language.RelStructureCat.relGenObj`, `FirstOrder.Language.RelStructureCat.generatorProp`: singleton and single-tuple generators forming the canonical generator class.
- `FirstOrder.Language.RelStructureCat.directedGraphSig`, `FirstOrder.Language.RelStructureCat.natUnarySig`, `FirstOrder.Language.RelStructureCat.allTrueUnary`: concrete directed-graph and unary-predicate signatures and structures.

**Main results**

- `FirstOrder.Language.RelStructureCat.instPreservesLimitsOfSizeForget`, `FirstOrder.Language.RelStructureCat.instPreservesColimitsOfSizeForget`, `FirstOrder.Language.RelStructureCat.preservesFilteredColimitsOfSize_forget`: `forget` preserves all small limits, colimits, and filtered colimits.
- `FirstOrder.Language.RelStructureCat.instHasColimitsOfSize`, `FirstOrder.Language.RelStructureCat.relMap_of_isColimit`, `FirstOrder.Language.RelStructureCat.relMap_colimit_iff`: cocompleteness and pushforward characterization of relations in colimits.
- `FirstOrder.Language.RelStructureCat.mono_iff_injective`, `FirstOrder.Language.RelStructureCat.epi_iff_surjective`, `FirstOrder.Language.RelStructureCat.strongEpi_iff_surjective_and_relMap`: characterizations of monomorphisms, epimorphisms, and strong epimorphisms.
- `FirstOrder.Language.RelStructureCat.instIsFinitelyPresentablePointObj`, `FirstOrder.Language.RelStructureCat.instIsFinitelyPresentableRelGenObj`, `FirstOrder.Language.RelStructureCat.isStrongGenerator_generatorProp`, `FirstOrder.Language.RelStructureCat.instIsLocallyFinitelyPresentable`: strong generation and local finite presentability of `RelStructureCat.{u, v} Ω`.
- `FirstOrder.Language.RelStructureCat.isFinitelyPresentable_of_finite`, `FirstOrder.Language.RelStructureCat.finite_of_isFinitelyPresentable`, `FirstOrder.Language.RelStructureCat.finite_relTuples_of_isFinitelyPresentable`, `FirstOrder.Language.RelStructureCat.isFinitelyPresentable_iff_finite`: characterization of finitely presentable relational structures via finite carrier and finitely many true tuples.
- `FirstOrder.Language.RelStructureCat.instNontrivialDirectedGraph`, `FirstOrder.Language.RelStructureCat.edgelessTwoToSingleEdge_mono_epi_not_strongEpi`, `FirstOrder.Language.RelStructureCat.foldTwoEdgesToSingle_strongEpi_not_mono`, `FirstOrder.Language.RelStructureCat.finite_and_not_isFinitelyPresentable_allTrueUnary`: `[Nontrivial]` witness, `Epi` vs. `StrongEpi` separation, and finite non-finitely-presentable example.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*


### Well-Copoweredness, Completeness, and Exactness of Filtered Colimits

`PaperLib.CategoryTheory.Presentable.WellCopowered` · [source](https://github.com/google-deepmind/formal-papers/blob/91adefe6461210c45db016e24d90cbff62062886/PaperLib/CategoryTheory/Presentable/WellCopowered.lean) · 12 public theorems · 0 definitions · 864 lines

This module establishes three foundational structural theorems of Adámek and Rosický for locally presentable and locally finitely presentable categories under standard Lean axioms:

1. **Well-copoweredness**: in any locally `κ`-presentable category `C` (`κ : Cardinal.{w}` regular), the opposite subobject poset `Subobject X` of every object `X : Cᵒᵖ` is `w`-small. Consequently, every locally presentable category is well-copowered (`WellPowered.{v} Cᵒᵖ`).
2. **Completeness**: every locally `κ`-presentable category, every locally presentable category, and every locally finitely presentable category admits all small limits (`HasLimitsOfSize.{v, v} C`), obtained by combining cocompleteness, well-copoweredness, and a small strong generator with the Special Adjoint Functor Theorem.
3. **Exactness of filtered colimits**: in every locally finitely presentable category `C`, the colimit functor `colim : (J ⥤ C) ⥤ C` indexed by any small filtered category `J` preserves all finite limits.

**Main declarations**

- `CategoryTheory.small_subobject_op_of_isCardinalLocallyPresentable`, `CategoryTheory.small_subobject_op_of_isLocallyPresentable`, `CategoryTheory.wellCopowered_of_isCardinalLocallyPresentable`, `CategoryTheory.wellCopowered_of_isLocallyPresentable`: smallness of opposite subobject posets and well-copoweredness of locally presentable categories.
- `CategoryTheory.hasLimits_of_isCardinalLocallyPresentable`, `CategoryTheory.hasLimits_of_isLocallyPresentable`, `CategoryTheory.hasLimits_of_isLocallyFinitelyPresentable`: completeness of locally presentable and locally finitely presentable categories.
- `CategoryTheory.preservesFiniteLimits_colim_of_isLocallyFinitelyPresentable`: filtered colimits commute with finite limits in locally finitely presentable categories.
- `CategoryTheory.wellCopowered_type`, `CategoryTheory.nontrivial_subobject_op_ulift_bool`, `CategoryTheory.wellCopowered_discrete_bool_functor_type`, `CategoryTheory.preservesFiniteLimits_colim_discrete_bool_functor_type`: concrete witnesses on `Type u` and `Discrete (ULift.{u} Bool) ⥤ Type u`.

**Sources**: [Adámek & Rosický 1994](https://doi.org/10.1017/cbo9780511600579), *Locally presentable and accessible categories*; [Gabriel & Ulmer 1971](https://doi.org/10.1007/bfb0059396), *Lokal präsentierbare Kategorien*; [Borceux 1994](https://doi.org/10.1017/cbo9780511525858), *Handbook of Categorical Algebra: Volume 1, Basic Category Theory*


